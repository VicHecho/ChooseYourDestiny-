"""Mock Solana RPC + DexScreener + Telegram for testing whalebot (local only)."""
import json, threading, itertools
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LAMPORTS = 1_000_000_000


class Chain:
    """Tiny fake ledger that produces jsonParsed-shaped transactions."""

    def __init__(self):
        self.txs = []                  # list of tx dicts (getTransaction shape)
        self.by_sig = {}
        self.sol = {}                  # owner -> lamports
        self.tok = {}                  # (owner, mint) -> raw amount
        self.dec = {}
        self.slot = 1000
        self._n = itertools.count(1)

    def _key_index(self, keys, k):
        if k not in keys:
            keys.append(k)
        return keys.index(k)

    def add(self, t, signer, sol_moves, tok_moves, mint_accounts=(), fee=5000, err=None):
        """sol_moves: {owner: delta_lamports}; tok_moves: {(owner, mint): delta_raw}"""
        sig = f"SIG{next(self._n):06d}x" + "1" * 70
        self.slot += 3
        keys = [signer]
        for o in sol_moves:
            self._key_index(keys, o)
        token_accts = {}
        for (o, m) in tok_moves:
            self._key_index(keys, o)
            ta = f"TA_{o[:6]}_{m[:6]}"
            token_accts[(o, m)] = self._key_index(keys, ta)
        for m in mint_accounts:
            self._key_index(keys, m)
        for (o, m) in tok_moves:
            self._key_index(keys, m)
        pre = [self.sol.get(k, 100 * LAMPORTS) for k in keys]
        post = list(pre)
        for o, d in sol_moves.items():
            post[keys.index(o)] += d
        post[0] -= fee
        pre_tb, post_tb = [], []
        for (o, m), d in tok_moves.items():
            before = self.tok.get((o, m), 0)
            after = before + d
            dec = self.dec.get(m, 6)
            idx = token_accts[(o, m)]
            if before or True:
                pre_tb.append({"accountIndex": idx, "mint": m, "owner": o, "programId": "Tokenkeg",
                               "uiTokenAmount": {"amount": str(before), "decimals": dec}})
            post_tb.append({"accountIndex": idx, "mint": m, "owner": o, "programId": "Tokenkeg",
                            "uiTokenAmount": {"amount": str(after), "decimals": dec}})
            if err is None:
                self.tok[(o, m)] = after
        if err is None:
            for i, k in enumerate(keys):
                self.sol[k] = post[i]
        tx = {"blockTime": int(t), "slot": self.slot, "version": 0,
              "meta": {"err": err, "fee": fee, "preBalances": pre, "postBalances": post,
                       "preTokenBalances": pre_tb, "postTokenBalances": post_tb},
              "transaction": {"signatures": [sig],
                              "message": {"accountKeys": [{"pubkey": k, "signer": i == 0, "writable": True,
                                                           "source": "transaction"} for i, k in enumerate(keys)]}}}
        self.txs.append(tx)
        self.by_sig[sig] = tx
        return sig

    # convenience
    def swap(self, t, trader, mint, side, tokens, price_sol):
        dec = self.dec.get(mint, 6)
        raw = int(round(tokens * 10 ** dec))
        lam = int(round(tokens * price_sol * LAMPORTS))
        if side == "buy":
            return self.add(t, trader, {trader: -lam}, {(trader, mint): raw})
        return self.add(t, trader, {trader: lam}, {(trader, mint): -raw})

    def transfer_tokens(self, t, frm, to, mint, tokens):
        raw = int(round(tokens * 10 ** self.dec.get(mint, 6)))
        return self.add(t, frm, {}, {(frm, mint): -raw, (to, mint): raw})

    def involves(self, tx, address):
        keys = [k["pubkey"] for k in tx["transaction"]["message"]["accountKeys"]]
        return address in keys


class State:
    def __init__(self):
        self.chain = Chain()
        self.gtfa = True
        self.dex = {}          # mint -> list of pair dicts
        self.tg_sent = []      # (method, payload)
        self.tg_queue = []
        self.rpc_calls = {}
        self.fail_once = set()
        self.btc = []          # Coinbase daily candles [time, low, high, open, close, vol]
        self.sol = []
        self.eth = []


def make_handler(S):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _json(self, obj, code=200):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path.startswith("/dex/tokens/v1/solana/"):
                addrs = self.path.rsplit("/", 1)[1].split(",")
                out = []
                for a in addrs:
                    out += S.dex.get(a, [])
                return self._json(out)
            if self.path.startswith("/cb/products/BTC-USD/candles"):
                return self._json(S.btc)
            if self.path.startswith("/cb/products/SOL-USD/candles"):
                return self._json(S.sol)
            if self.path.startswith("/cb/products/ETH-USD/candles"):
                return self._json(S.eth)
            self._json({"error": "nope"}, 404)

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(n)
            if self.path == "/rpc":
                req = json.loads(raw)
                m, p = req["method"], req["params"]
                S.rpc_calls[m] = S.rpc_calls.get(m, 0) + 1
                try:
                    res = self.rpc(m, p)
                except KeyError as e:
                    return self._json({"jsonrpc": "2.0", "id": 1, "error": {"code": -32601, "message": f"Method not found {e}"}})
                if isinstance(res, dict) and res.get("__error__"):
                    return self._json({"jsonrpc": "2.0", "id": 1, "error": res["__error__"]})
                return self._json({"jsonrpc": "2.0", "id": 1, "result": res})
            if self.path.startswith("/tg/bot"):
                method = self.path.rsplit("/", 1)[1]
                ctype = self.headers.get("Content-Type", "")
                payload = json.loads(raw) if ctype.startswith("application/json") else {"_multipart": len(raw)}
                S.tg_sent.append((method, payload))
                if method == "getUpdates":
                    ups, S.tg_queue = S.tg_queue, []
                    return self._json({"ok": True, "result": ups})
                if method == "sendMessage":
                    if "<bad>" in payload.get("text", "") and payload.get("parse_mode"):
                        return self._json({"ok": False, "description": "can't parse entities"}, 400)
                    return self._json({"ok": True, "result": {"message_id": len(S.tg_sent)}})
                return self._json({"ok": True, "result": True})
            self._json({"error": "nope"}, 404)

        def rpc(self, m, p):
            C = S.chain
            if m == "getTransaction":
                return C.by_sig.get(p[0])
            if m == "getSignaturesForAddress":
                addr, o = p[0], p[1] if len(p) > 1 else {}
                lst = [tx for tx in C.txs if C.involves(tx, addr)]
                lst.sort(key=lambda tx: tx["slot"], reverse=True)
                if o.get("before"):
                    b = C.by_sig[o["before"]]["slot"]
                    lst = [tx for tx in lst if tx["slot"] < b]
                if o.get("until"):
                    u = C.by_sig[o["until"]]["slot"]
                    lst = [tx for tx in lst if tx["slot"] > u]
                lst = lst[:o.get("limit", 1000)]
                return [{"signature": tx["transaction"]["signatures"][0], "slot": tx["slot"],
                         "blockTime": tx["blockTime"], "err": tx["meta"]["err"]} for tx in lst]
            if m == "getTransactionsForAddress":
                if not S.gtfa:
                    return {"__error__": {"code": -32601, "message": "Method not found"}}
                addr, o = p[0], p[1]
                f = o.get("filters", {})
                lst = [tx for tx in C.txs if C.involves(tx, addr)]
                bt = f.get("blockTime", {})
                if "gte" in bt: lst = [tx for tx in lst if tx["blockTime"] >= bt["gte"]]
                if "lte" in bt: lst = [tx for tx in lst if tx["blockTime"] <= bt["lte"]]
                if f.get("status") == "succeeded": lst = [tx for tx in lst if tx["meta"]["err"] is None]
                lst.sort(key=lambda tx: tx["slot"], reverse=(o.get("sortOrder", "desc") == "desc"))
                start = int(o.get("paginationToken") or 0)
                lim = o.get("limit", 1000)
                page = lst[start:start + lim]
                nxt = str(start + lim) if start + lim < len(lst) else None
                return {"data": page, "paginationToken": nxt}
            raise KeyError(m)
    return H


def start(state=None):
    S = state or State()
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(S))
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return S, srv, f"http://127.0.0.1:{srv.server_address[1]}"


def pair(mint, symbol, price_sol, sol_usd=150.0, liq=50000, created_ms=None, quote="So11111111111111111111111111111111111111112"):
    return {"chainId": "solana", "dexId": "raydium", "url": f"https://dexscreener.com/solana/{mint[:8]}",
            "pairAddress": "P" + mint[:10], "baseToken": {"address": mint, "name": symbol + " Token", "symbol": symbol},
            "quoteToken": {"address": quote, "symbol": "SOL"}, "priceNative": str(price_sol),
            "priceUsd": str(price_sol * sol_usd), "liquidity": {"usd": liq}, "fdv": 1_000_000, "pairCreatedAt": created_ms}
