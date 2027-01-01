#!/usr/bin/env python3
"""
whalebot_20261120.py — Solana whale checker + Telegram PAPER-copy bot.

WHAT IT DOES
  check   Audits a wallet honestly: real win rate (unsold losers included), launch snipes,
          tokens sold that were never bought, profit concentration. Then simulates what a
          COPIER would have earned entering 5 / 30 / 60 seconds later at the prices other
          traders actually got on-chain, after bot fees.
  run     Telegram bot. Watches your whale list, alerts on every buy and sell, paper-trades
          them with live prices, keeps a ledger, and tags each trade with astro conditions
          (moon phase, planetary hour, Moon–Mars, retrogrades) so they can be tested later.
  chatid  Helper: send any message to your bot, then run this to see your chat ID.

SAFETY
  * Never asks for, reads or stores a private key or seed phrase. Places NO real trades.
  * Buttons only open public web pages (chart, Jupiter, Solscan).
  * Only answers the single Telegram chat ID you configure.

ONE-TIME SETUP
  1. Telegram: message @BotFather, send /newbot, copy the token it gives you.
  2. Helius (free plan is enough): https://dashboard.helius.dev → copy your API key.
  3. Give Hermes these environment variables:
       TELEGRAM_BOT_TOKEN=123456:ABC...
       SOLANA_RPC_URL=https://mainnet.helius-rpc.com/?api-key=YOUR_KEY
  4. Send any message to your new bot in Telegram, then run:
       python3 whalebot_20261120.py chatid
     and add the number it prints as TELEGRAM_CHAT_ID.
  5. Start the bot (keep it running):  python3 whalebot_20261120.py run
     In Telegram: /add <wallet> <name>   /check <wallet>   /help

COMMAND LINE CHECK (no Telegram needed)
  python3 whalebot_20261120.py check <WALLET> --days 30 --size 0.5 --delays 5,30,60

Requires Python 3.9+. No extra packages. Not financial advice.
"""
import argparse, csv, html, json, math, os, re, sys, threading, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import date, datetime, timedelta, timezone
try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

VERSION = "2026-11-20"
UA = "whalebot/1.0"
WSOL = "So11111111111111111111111111111111111111112"
USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
USDT = "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB"
USD1 = "USD1ttGY1N17NEEHLmELoaybftRBUSErhqYiQzvEmuB"
PYUSD = "2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo"
JUPUSD = "JuprjznTrTSp2UFa3ZBUFgwdAmtZCq4MQCwysN55USD"
STABLES = {USDC, USDT, USD1, PYUSD, JUPUSD}     # dollar coins: a trade paid in these is converted to SOL
QUOTES = {WSOL} | STABLES
LAMPORTS = 1_000_000_000

TG_BASE = os.environ.get("WHALEBOT_TG_BASE", "https://api.telegram.org")
DEX_BASE = os.environ.get("WHALEBOT_DEX_BASE", "https://api.dexscreener.com")
CB_BASE = os.environ.get("WHALEBOT_CB_BASE", "https://api.exchange.coinbase.com")
STATE_FILE = os.environ.get("WHALEBOT_STATE", "whalebot_state.json")
REPORT_DIR = os.environ.get("WHALEBOT_REPORTS", "whale_reports")

DEFAULTS = {
    "paper_size_sol": 0.5,      # paper position size per copied buy
    "bot_fee_pct": 1.0,         # typical Telegram trading-bot fee, each way
    "priority_fee_sol": 0.0005, # network priority fee / tip per transaction
    "poll_seconds": 30,         # how often to check each wallet (Helius free plan: keep ≥ 20)
    "auto_paper": True,         # paper-copy every whale buy automatically (unbiased record)
    "notify_sells": True,
    "min_liquidity_usd": 10000, # flag tokens below this
    "max_new_tx_per_poll": 15,  # skip the rest for hyperactive wallets (likely bots)
    "astro_lat": 40.7069, "astro_lon": -74.0113, "astro_tz": "America/New_York",
    "trend_signal": True,       # post the daily BTC/SOL trend signal (paper only)
    "trend_hour": 9,            # local hour (astro_tz) to post it
    "trend_days": 50,           # BTC average length for the signal
    "trend_fee_pct": 0.5,       # paper fee per switch (exchange spot fee)
    "dca_usd": 100,             # weekly-buying baseline: paper $ per coin each Monday
    "own_exits": True,          # paper "twins" of every copy that exit by our own rules (EXIT_RULES)
    "twin_check_seconds": 60,   # how often twins check live prices
    "momo": True,               # momentum paper desk: crypto setups that passed the Dec 2026 tests (MOMO_RULES)
    "momo_usd": 100,            # paper $ per momentum trade
    "momo_minute": 15,          # minutes after the 00:00 UTC daily close to run the desk
    "real_follow": "SOL-USD|bull_flag|5",   # the desk record Vic mirrors with real money ("" = off); bot never trades
    "swing_pct": 5.0,           # a daily close-to-close move at least this big (%) counts as a big swing
    "holiday_window": 3,        # days either side of a holiday that count as its window
}


# ======================================================================================
# HTTP + Solana RPC
# ======================================================================================
class HTTPFail(Exception):
    def __init__(self, code, detail):
        super().__init__(f"HTTP {code}: {detail}")
        self.code, self.detail = code, detail


class RPCError(Exception):
    def __init__(self, code, message):
        super().__init__(f"RPC error {code}: {message}")
        self.code, self.message = code, message


def http(url, data=None, headers=None, timeout=30, tries=5, raw_body=None, content_type=None):
    h = {"User-Agent": UA, "Accept": "application/json"}
    body = None
    if raw_body is not None:
        body = raw_body
        h["Content-Type"] = content_type
    elif data is not None:
        body = json.dumps(data).encode()
        h["Content-Type"] = "application/json"
    h.update(headers or {})
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=h, method="POST" if body is not None else "GET")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                txt = r.read().decode()
                return json.loads(txt) if txt else None
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 429 or e.code >= 500:
                time.sleep(min(30, 1.5 * 2 ** attempt))
                continue
            try:
                detail = e.read().decode()[:400]
            except Exception:
                detail = ""
            raise HTTPFail(e.code, detail)
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last = e
            time.sleep(min(30, 1.5 * 2 ** attempt))
    raise HTTPFail(0, f"network error after {tries} tries: {last}")


class RPC:
    """Plain Solana JSON-RPC (any provider) + Helius getTransactionsForAddress when available."""

    def __init__(self, url, min_gap=0.12):
        if not url:
            raise SystemExit("Set SOLANA_RPC_URL (e.g. https://mainnet.helius-rpc.com/?api-key=YOUR_KEY).")
        self.url, self.gap, self.t, self.calls = url, min_gap, 0.0, 0
        self.gtfa_ok = None          # None = untested, True/False after first try
        self.gtfa_reason = ""
        self.lock = threading.Lock()

    def call(self, method, params):
        with self.lock:
            wait = self.gap - (time.time() - self.t)
            if wait > 0:
                time.sleep(wait)
            self.t = time.time()
            self.calls += 1
        r = http(self.url, {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=60)
        if not isinstance(r, dict):
            raise RPCError(0, "empty response")
        if r.get("error"):
            e = r["error"]
            raise RPCError(e.get("code"), e.get("message"))
        return r.get("result")

    def signatures(self, address, before=None, until=None, limit=1000):
        opts = {"limit": limit, "commitment": "confirmed"}
        if before:
            opts["before"] = before
        if until:
            opts["until"] = until
        return self.call("getSignaturesForAddress", [address, opts]) or []

    def tx(self, sig):
        try:
            return self._tx(sig)
        except RPCError as e:
            if e.code == -32015:      # newer tx version than we asked for: skip it, don't crash
                return None
            raise

    def _tx(self, sig):
        opts = {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1, "commitment": "confirmed"}
        try:
            return self.call("getTransaction", [sig, opts])
        except RPCError as e:
            if e.code != -32602:      # invalid params: this RPC doesn't accept version 1 yet, fall back to 0
                raise
            opts["maxSupportedTransactionVersion"] = 0
            return self.call("getTransaction", [sig, opts])

    def history(self, address, filters, order="asc", limit=100, token=None):
        """One page of Helius getTransactionsForAddress (full, jsonParsed). Returns (items, next_token)."""
        opts = {"transactionDetails": "full", "sortOrder": order, "limit": limit, "encoding": "jsonParsed",
                "maxSupportedTransactionVersion": 1, "commitment": "confirmed", "filters": filters}
        if token:
            opts["paginationToken"] = token
        try:
            res = self.call("getTransactionsForAddress", [address, opts]) or {}
        except RPCError as e:
            if e.code != -32602:      # invalid params: fall back to version 0
                raise
            opts["maxSupportedTransactionVersion"] = 0
            res = self.call("getTransactionsForAddress", [address, opts]) or {}
        return res.get("data") or [], res.get("paginationToken")


# ======================================================================================
# Turning transactions into trades
# ======================================================================================
def account_keys(tx):
    msg = ((tx or {}).get("transaction") or {}).get("message") or {}
    keys = [k["pubkey"] if isinstance(k, dict) else k for k in msg.get("accountKeys", [])]
    meta = (tx or {}).get("meta") or {}
    loaded = meta.get("loadedAddresses") or {}
    if len(keys) < len(meta.get("preBalances") or []):
        keys += list(loaded.get("writable") or []) + list(loaded.get("readonly") or [])
    return keys


def wallet_deltas(tx, owner):
    """SOL and token balance changes for one owner in one transaction (None if failed)."""
    if not tx:
        return None
    meta = tx.get("meta") or {}
    if meta.get("err") is not None:
        return None
    keys = account_keys(tx)
    sol = 0.0
    if owner in keys:
        i = keys.index(owner)
        pre, post = meta.get("preBalances") or [], meta.get("postBalances") or []
        if i < len(pre) and i < len(post):
            sol += (post[i] - pre[i]) / LAMPORTS
    toks = {}
    for field, slot in (("preTokenBalances", 0), ("postTokenBalances", 1)):
        for b in meta.get(field) or []:
            if b.get("owner") != owner:
                continue
            amt = b.get("uiTokenAmount") or {}
            try:
                v = int(amt.get("amount", "0")) / (10 ** int(amt.get("decimals", 0)))
            except (TypeError, ValueError):
                continue
            toks.setdefault(b.get("mint"), [0.0, 0.0])[slot] += v
    w = toks.pop(WSOL, None)
    if w:
        sol += w[1] - w[0]
    tokens = {m: (v[1] - v[0], v[0], v[1]) for m, v in toks.items() if abs(v[1] - v[0]) > 1e-12}
    sigs = ((tx.get("transaction") or {}).get("signatures") or [None])
    return {"sig": sigs[0], "time": tx.get("blockTime"), "slot": tx.get("slot"), "sol": sol, "tokens": tokens,
            "payer": keys[0] if keys else None}


def classify(d, min_sol=0.003, usd_sol=None):
    """One wallet's view of one transaction → list of trade events.
    usd_sol(ts) -> SOL price in USD; when given, trades paid in dollar coins (USDC, USDT, …) are converted to SOL
    so app traders who pay in USDC can be audited too. Without it they are skipped as before."""
    if not d:
        return []
    others = {m: v for m, v in d["tokens"].items() if m not in QUOTES}
    if not others:
        return []
    base = {"time": d["time"], "sig": d["sig"], "slot": d["slot"]}
    if len(others) > 1:
        return [dict(base, kind="skip", why="token-to-token swap", mint=None)]
    mint, (delta, pre, post) = next(iter(others.items()))
    base.update(mint=mint, tokens=abs(delta), pre=pre, post=post)
    sol = d["sol"]
    stable = sum(v[0] for m, v in d["tokens"].items() if m in STABLES)
    if delta > 0 and sol < -min_sol:
        return [dict(base, kind="buy", sol=-sol)]
    if delta < 0 and sol > min_sol:
        return [dict(base, kind="sell", sol=sol)]
    if (delta > 0 and stable < -0.5) or (delta < 0 and stable > 0.5):
        px = usd_sol(d["time"]) if (usd_sol and d.get("time")) else None
        if px:
            amt = abs(stable) / px
            return [dict(base, kind="buy" if delta > 0 else "sell", sol=amt, paid="USD")]
        return [dict(base, kind="skip", why="paid in a dollar coin")]
    return [dict(base, kind="recv" if delta > 0 else "send", sol=0.0)]


def trade_at_payer(tx, mint):
    """For market-price sampling: what the fee payer of this tx did with `mint`."""
    keys = account_keys(tx)
    if not keys:
        return None
    payer = keys[0]
    for t in classify(wallet_deltas(tx, payer), usd_sol=sol_usd_at):
        if t.get("mint") == mint and t["kind"] in ("buy", "sell") and t["tokens"] > 0:
            return {"time": t["time"], "slot": t["slot"], "side": t["kind"], "price": t["sol"] / t["tokens"],
                    "payer": payer, "sig": t["sig"]}
    return None


# ======================================================================================
# Prices (DexScreener, free, no key)
# ======================================================================================
_dex_cache = {}


def dex_info(mints, max_age=60):
    """Best (most liquid) pair per mint: price in USD and SOL, liquidity, FDV, launch time."""
    now = time.time()
    out, need = {}, []
    for m in dict.fromkeys(mints):
        c = _dex_cache.get(m)
        if c and now - c["_t"] < max_age:
            out[m] = c
        else:
            need.append(m)
    for i in range(0, len(need), 30):
        chunk = need[i:i + 30]
        try:
            res = http(f"{DEX_BASE}/tokens/v1/solana/{','.join(chunk)}", timeout=20, tries=3)
        except HTTPFail:
            continue
        pairs = res.get("pairs") if isinstance(res, dict) else res
        for p in pairs or []:
            m = (p.get("baseToken") or {}).get("address")
            if m not in chunk:
                continue
            liq = float(((p.get("liquidity") or {}).get("usd")) or 0)
            cur = out.get(m)
            if cur is None:
                cur = out[m] = {"_t": now, "liq": -1.0, "created": None, "price_usd": None, "price_native": None,
                                "quote": None, "url": None, "fdv": None, "symbol": "?", "name": "?"}
            created = p.get("pairCreatedAt")
            cur.setdefault("_created_ms", [])
            if created:
                cur["_created_ms"].append(created)   # earliest pair ≈ token launch
            if liq > cur["liq"]:
                bt = p.get("baseToken") or {}
                cur.update(liq=liq, url=p.get("url"), fdv=p.get("fdv") or p.get("marketCap"),
                           symbol=bt.get("symbol") or "?", name=bt.get("name") or "?",
                           quote=(p.get("quoteToken") or {}).get("address"))
                try:
                    cur["price_usd"] = float(p.get("priceUsd")) if p.get("priceUsd") else None
                except ValueError:
                    cur["price_usd"] = None
                try:
                    cur["price_native"] = float(p.get("priceNative")) if p.get("priceNative") else None
                except ValueError:
                    cur["price_native"] = None
        for m in chunk:
            if m in out:
                ms = out[m].pop("_created_ms", [])
                out[m]["created"] = min(ms) / 1000.0 if ms else None
                _dex_cache[m] = out[m]
        time.sleep(0.25)
    return out


_btc_cache = {"t": 0.0, "v": None}


def btc_mood(max_age=3600):
    """Bitcoin market mood: 'up' if BTC is above its 50-day average, 'down' if below (None if unavailable).
    Over 2015-2026, BTC's next 7 days averaged +2.3% when above vs about 0% when below
    (trading/research/BTC_SPIKE_STUDY_20261207.md)."""
    now = time.time()
    if now - _btc_cache["t"] < max_age:
        return _btc_cache["v"]
    v = None
    try:
        res = http(f"{CB_BASE}/products/BTC-USD/candles?granularity=86400", timeout=20, tries=2)
        closes = [float(c[4]) for c in sorted(res or [], key=lambda c: c[0])][-50:]   # [time, low, high, open, close, vol]
        if len(closes) == 50:
            sma = sum(closes) / 50
            v = {"btc_mood": "up" if closes[-1] > sma else "down", "btc_vs_sma": closes[-1] / sma - 1,
                 "btc": closes[-1]}
    except (HTTPFail, ValueError, TypeError, IndexError):
        v = None
    _btc_cache.update(t=now, v=v)
    return v


def cb_daily_closes(product, n=300):
    """Completed daily closes [(utc_date, close)] oldest first, from Coinbase (today's partial candle dropped)."""
    res = http(f"{CB_BASE}/products/{product}/candles?granularity=86400", timeout=20, tries=2)
    today = datetime.now(timezone.utc).date()
    out = []
    for c in sorted(res or [], key=lambda c: c[0]):
        d = datetime.fromtimestamp(c[0], timezone.utc).date()
        if d < today:
            out.append((d.isoformat(), float(c[4])))
    return out[-n:]


def trend_snapshot(days=50):
    """BTC vs its `days`-day average from completed closes, plus the latest BTC and SOL closes."""
    btc, sol = cb_daily_closes("BTC-USD"), cb_daily_closes("SOL-USD")
    if len(btc) < days or not sol:
        return None
    closes = [c for _, c in btc]
    avg = sum(closes[-days:]) / days
    return {"date": btc[-1][0], "btc": closes[-1], "avg": avg, "sol": sol[-1][1], "sol_date": sol[-1][0],
            "hold": closes[-1] > avg}


def mood_label(m):
    return {"up": "BTC uptrend (above 50-day avg)", "down": "BTC downtrend (below 50-day avg)"}.get(m, "BTC mood unknown")


# ======================================================================================
# Momentum paper desk (Dec 29 2026): the crypto setups that passed every test
# ======================================================================================
# Rules exactly as tested in trading/stockdesk/swing_backtest_20261220.py and crypto_momentum_check_20261220.py
# (results: trading/research/results/crypto_momentum_check_20261229.txt):
#   signal at a daily close (UTC day) -> buy the next day's open + 0.25 % -> sell the close `hold` days later
#   (entry day counts as day 1) - 0.25 %. No stop. One trade at a time per coin, setup and holding period;
#   a signal on or before the previous trade's exit day is skipped.
MOMO_SYMBOLS = ("BTC-USD", "ETH-USD", "SOL-USD")
MOMO_RULES = (("breakout_20d", 5), ("breakout_20d", 10), ("breakout_20d", 20), ("bull_flag", 5))
MOMO_NAMES = {"breakout_20d": "20-day breakout", "bull_flag": "Bull flag"}
MOMO_SLIP = 0.0025
MOMO_LOOKBACK = 63
# backtest average per trade from 2023 on, same costs (trading/research/swing_backtest_20261220.txt)
MOMO_REF = {("breakout_20d", 5): 0.0180, ("breakout_20d", 10): 0.0319, ("breakout_20d", 20): 0.0525,
            ("bull_flag", 5): 0.0304}


def momo_setups(closes):
    """The two passing setups, same formulas as the day-trader-skill pack's find_setups (closes oldest first)."""
    c = closes
    if len(c) < 21:
        return []
    tags = []
    if c[-1] > max(c[-21:-1]):
        tags.append("breakout_20d")
    run = c[-6] / c[-16] - 1
    rng5 = (max(c[-5:]) - min(c[-5:])) / c[-1]
    if run > 0.10 and rng5 < 0.05:
        tags.append("bull_flag")
    return tags


def cb_daily_bars(product, today=None):
    """Coinbase daily candles as [(utc_date, open, close)] oldest first. Today's unfinished candle is kept with
    close None (its open is final once the day has started)."""
    res = http(f"{CB_BASE}/products/{product}/candles?granularity=86400", timeout=20, tries=2)
    today = today or datetime.now(timezone.utc).date()
    out = []
    for c in sorted(res or [], key=lambda c: c[0]):      # [time, low, high, open, close, volume]
        d = datetime.fromtimestamp(c[0], timezone.utc).date()
        if d < today:
            out.append((d.isoformat(), float(c[3]), float(c[4])))
        elif d == today:
            out.append((d.isoformat(), float(c[3]), None))
    return out


def _day_ts(d):
    return datetime.fromisoformat(d + "T00:00:00+00:00").timestamp()


def _add_days(d, n):
    return (date.fromisoformat(d) + timedelta(days=n)).isoformat()


def momo_advance(mo, sym, bars, usd=100.0, astro=None, mood=None):
    """Move one coin's paper record forward through every completed day not yet processed.
    Returns events: ("open", pos) when a buy fills, ("close", pos) when a trade ends. Pure apart from `mo`."""
    done = [b for b in bars if b[2] is not None]
    if not done:
        return []
    last = mo["last"].get(sym)
    if last is None:                       # first run: start with the latest close, no backfill
        last = done[-2][0] if len(done) > 1 else ""
    events = []
    for i, (d, o, c) in enumerate(done):
        if d <= last:
            continue
        for p in mo["open"]:               # fill buys at this day's open
            if p["sym"] == sym and p["entry"] is None and p["entry_date"] <= d:
                p["entry"], p["entry_date"] = o * (1 + MOMO_SLIP), d
                events.append(("open", p))
        for p in list(mo["open"]):         # sell at this day's close
            if p["sym"] == sym and p["entry"] is not None and p["exit_date"] <= d:
                p["exit"], p["exit_date"] = c * (1 - MOMO_SLIP), d
                p["ret"] = p["exit"] / p["entry"] - 1
                p["pnl"] = p["usd"] * p["ret"]
                mo["open"].remove(p)
                mo["closed"].append(p)
                events.append(("close", p))
        closes = [b[2] for b in done[max(0, i - MOMO_LOOKBACK + 1):i + 1]]
        tags = momo_setups(closes)
        for setup, hold in MOMO_RULES:
            key = f"{sym}|{setup}|{hold}"
            if setup not in tags or (mo["busy"].get(key) and d <= mo["busy"][key]):
                continue
            mo["busy"][key] = _add_days(d, hold)
            mo["counter"] += 1
            nxt = _add_days(d, 1)
            mo["open"].append({"id": mo["counter"], "sym": sym, "setup": setup, "hold": hold, "signal_date": d,
                               "signal_close": c, "entry_date": nxt, "exit_date": _add_days(d, hold), "entry": None,
                               "usd": usd, "astro": dict(astro(_day_ts(nxt)) if astro else {}, btc_mood=mood,
                                                         **dict(zip(("holiday", "holiday_day"), holiday_tag(nxt))))})
        mo["last"][sym] = d
    today = bars[-1] if bars[-1][2] is None else None
    if today:                              # today's open is already known: fill new buys now
        for p in mo["open"]:
            if p["sym"] == sym and p["entry"] is None and p["entry_date"] <= today[0]:
                p["entry"], p["entry_date"] = today[1] * (1 + MOMO_SLIP), today[0]
                events.append(("open", p))
    return events


def swing_update(sw, sym, bars, pct=5.0, window=3, backfill=False):
    """Log every completed day's close-to-close move for one coin. Returns the big moves (>= pct %) that fall in a
    holiday window, except while backfilling history on the first run."""
    done = [b for b in bars if b[2] is not None]
    last = sw["last"].get(sym)
    alerts = []
    for i in range(1, len(done)):
        d = done[i][0]
        if last is not None and d <= last:
            continue
        if last is None and not backfill and i < len(done) - 1:
            continue
        chg = done[i][2] / done[i - 1][2] - 1
        name, off = holiday_tag(d, window)
        row = {"d": d, "sym": sym, "chg": chg, "hol": name, "off": off, "big": abs(chg) * 100 >= pct}
        sw["days"].append(row)
        if row["big"] and name and not backfill:
            alerts.append(row)
    if done:
        sw["last"][sym] = done[-1][0]
    return alerts


def usd_signed(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.2f}"


def momo_label(p):
    return f"{MOMO_NAMES[p['setup']]}, {p['hold']} days"


MOMO_FIELDS = ["id", "coin", "setup", "hold_days", "signal_date", "entry_date", "exit_date", "usd", "entry", "exit",
               "ret_pct", "pnl_usd", "moon_phase", "moon_sign", "day_ruler", "mercury_rx", "venus_rx", "btc_mood",
               "holiday", "holiday_day"]


def export_momo_csv(state, out_dir=None):
    """Write closed momentum paper trades to whale_reports/momentum_paper_<YYYYMMDD>.csv."""
    out_dir = out_dir or REPORT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"momentum_paper_{time.strftime('%Y%m%d', time.gmtime())}.csv")
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(MOMO_FIELDS)
        for p in (state.get("momo") or {}).get("closed", []):
            a = p.get("astro") or {}
            w.writerow([p["id"], p["sym"].split("-")[0], p["setup"], p["hold"], p["signal_date"], p["entry_date"],
                        p["exit_date"], p["usd"], round(p["entry"], 6), round(p["exit"], 6),
                        f"{p['ret'] * 100:+.3f}", f"{p['pnl']:+.2f}", a.get("moon_phase"), a.get("moon_sign"),
                        a.get("day_ruler"), a.get("mercury_rx"), a.get("venus_rx"), a.get("btc_mood"),
                        a.get("holiday"), a.get("holiday_day")])
    return path


def sol_usd():
    info = dex_info([WSOL]).get(WSOL)
    return info["price_usd"] if info else None


_solhist = {"t": 0.0, "px": {}}


def sol_usd_at(ts):
    """SOL's USD price on the UTC day of `ts` (Coinbase daily closes, cached 6 h); today -> live price."""
    day = datetime.fromtimestamp(ts, timezone.utc).date().isoformat()
    if time.time() - _solhist["t"] > 6 * 3600:
        try:
            _solhist["px"] = dict(cb_daily_closes("SOL-USD", 300))
        except (HTTPFail, ValueError, TypeError, IndexError):
            _solhist["px"] = {}
        _solhist["t"] = time.time()
    px = _solhist["px"].get(day)
    if px:
        return px
    earlier = [d for d in _solhist["px"] if d <= day]
    if earlier and day < datetime.now(timezone.utc).date().isoformat():
        return _solhist["px"][max(earlier)]
    try:
        return sol_usd()
    except HTTPFail:
        return None


def price_in_sol(info, solusd):
    if not info:
        return None
    if info.get("quote") == WSOL and info.get("price_native"):
        return info["price_native"]
    if info.get("price_usd") and solusd:
        return info["price_usd"] / solusd
    return None


# ======================================================================================
# Wallet audit ("check")
# ======================================================================================
def fetch_wallet_trades(rpc, wallet, days, max_tx, log=print, max_pages=100, page_limit=100, info=None):
    """All trade events for `wallet` in the last `days`, newest first fetched, returned oldest first.
    max_tx limits real trades (buys/sells), not raw transactions, so spam airdrops and dust don't use up the budget;
    max_pages caps the RPC cost. `info` (dict) gets: covered_from (None = whole window), spam, stable_trades."""
    since = int(time.time() - days * 86400)
    events, txs, mode = [], 0, ""
    info = {} if info is None else info
    info.update(covered_from=None, spam=0, stable_trades=0)
    if rpc.gtfa_ok is not False:
        try:
            token, pages, useful, oldest = None, 0, 0, None
            while useful < max_tx and pages < max_pages:
                items, token = rpc.history(wallet, {"blockTime": {"gte": since}, "status": "succeeded",
                                                    "tokenAccounts": "balanceChanged"}, order="desc", token=token,
                                           limit=page_limit)
                rpc.gtfa_ok = True
                pages += 1
                for it in items:
                    txs += 1
                    if it.get("blockTime"):
                        oldest = it["blockTime"] if oldest is None else min(oldest, it["blockTime"])
                    evs = classify(wallet_deltas(it, wallet), usd_sol=sol_usd_at)
                    trades = [e for e in evs if e["kind"] in ("buy", "sell")]
                    useful += len(trades)
                    info["stable_trades"] += sum(1 for e in trades if e.get("paid") == "USD")
                    if not trades and not evs:
                        info["spam"] += 1         # no token position change at all (dust, wraps, other programs)
                    elif not trades and all(e["kind"] == "recv" for e in evs) and (it.get("transaction") or {}):
                        keys = account_keys(it)
                        if keys and keys[0] != wallet:
                            info["spam"] += 1     # tokens sent to the wallet by someone else (airdrop spam)
                    events += evs
                if not token or not items:
                    break
            if token and oldest and oldest > since + 3600:
                info["covered_from"] = oldest
            mode = "Helius full history"
        except RPCError as e:
            rpc.gtfa_ok, rpc.gtfa_reason = False, str(e)
            events, txs = [], 0
    if rpc.gtfa_ok is False:
        mode = "standard RPC (slower; incoming token transfers may be missed)"
        sigs, before = [], None
        while len(sigs) < max_tx:
            batch = rpc.signatures(wallet, before=before, limit=1000)
            if not batch:
                break
            for s in batch:
                if s.get("blockTime") and s["blockTime"] < since:
                    break
                if s.get("err") is None:
                    sigs.append(s["signature"])
            if len(batch) < 1000 or (batch[-1].get("blockTime") or 0) < since:
                break
            before = batch[-1]["signature"]
        if len(sigs) > max_tx:
            sigs = sigs[:max_tx]
            last = rpc.tx(sigs[-1])
            info["covered_from"] = (last or {}).get("blockTime")
        for i, sig in enumerate(sigs):
            if i and i % 200 == 0:
                log(f"  …{i}/{len(sigs)} transactions")
            evs = classify(wallet_deltas(rpc.tx(sig), wallet), usd_sol=sol_usd_at)
            info["stable_trades"] += sum(1 for e in evs if e.get("paid") == "USD")
            events += evs
            txs += 1
    events = [e for e in events if e.get("time")]
    events.sort(key=lambda e: (e["time"], e.get("slot") or 0))
    return events, txs, mode


def build_positions(events):
    pos = {}
    for e in events:
        if e["kind"] not in ("buy", "sell", "recv", "send"):
            continue
        p = pos.get(e["mint"])
        if p is None:
            p = pos[e["mint"]] = {"mint": e["mint"], "buys": [], "sells": [], "recv": 0.0, "sent": 0.0, "cost": 0.0,
                                  "proceeds": 0.0, "bought": 0.0, "sold": 0.0, "first": e["time"], "last": e["time"],
                                  "first_kind": e["kind"], "first_pre": e.get("pre", 0.0), "post": 0.0, "peak": 0.0}
        p["last"] = e["time"]
        p["post"] = e.get("post", 0.0)
        p["peak"] = max(p["peak"], e.get("post", 0.0), e.get("pre", 0.0))
        if e["kind"] == "buy":
            p["buys"].append(e); p["cost"] += e["sol"]; p["bought"] += e["tokens"]
        elif e["kind"] == "sell":
            p["sells"].append(e); p["proceeds"] += e["sol"]; p["sold"] += e["tokens"]
        elif e["kind"] == "recv":
            p["recv"] += e["tokens"]
        else:
            p["sent"] += e["tokens"]
    for p in pos.values():
        if p["buys"] and p["first_kind"] == "buy" and p["first_pre"] <= 0.01 * p["buys"][0]["tokens"]:
            p["type"] = "normal"
        elif not p["buys"] and p["recv"] > 0 and p["sells"]:
            p["type"] = "free"          # sold tokens that were received, never bought
        elif p["sells"] and not p["buys"]:
            p["type"] = "unclear"       # held before the window, or received invisibly
        elif p["buys"]:
            p["type"] = "partial"       # already held some before the first buy we can see
        else:
            p["type"] = "other"
    return pos


class Market:
    """Real prices other traders got on-chain right after a moment in time (for copy simulation)."""

    def __init__(self, rpc, whale, whale_sigs_by_time):
        self.rpc, self.whale, self.cache = rpc, whale, {}
        self.whale_sigs = whale_sigs_by_time      # sorted [(time, sig)] of the whale's own txs (fallback anchors)
        self.fallback_used = 0

    def window(self, mint, t_start, t_end, ref_sig, pages=6):
        key = (mint, int(t_start), int(t_end), pages)
        if key in self.cache:
            return self.cache[key]
        trades = None
        if self.rpc.gtfa_ok is not False:
            try:
                trades, token = [], None
                for _ in range(pages):
                    items, token = self.rpc.history(mint, {"blockTime": {"gte": int(t_start), "lte": int(t_end)},
                                                           "status": "succeeded"}, order="asc", token=token)
                    self.rpc.gtfa_ok = True
                    for it in items:
                        tr = trade_at_payer(it, mint)
                        if tr and tr["payer"] != self.whale:
                            trades.append(tr)
                    if not token or not items:
                        break
            except RPCError as e:
                self.rpc.gtfa_ok, self.rpc.gtfa_reason = False, str(e)
                trades = None
        if trades is None:
            trades = self._window_fallback(mint, t_start, t_end, ref_sig)
        if trades is not None:
            trades.sort(key=lambda x: (x["time"], x["slot"] or 0))
        self.cache[key] = trades
        return trades

    def _window_fallback(self, mint, t_start, t_end, ref_sig):
        anchor = next((s for t, s in self.whale_sigs if t > t_end), None)
        found, before, reached = [], anchor, False
        for _ in range(8):
            batch = self.rpc.signatures(mint, before=before, until=ref_sig, limit=1000)
            if not batch:
                reached = True
                break
            for s in batch:
                bt = s.get("blockTime") or 0
                if s.get("err") is None and t_start <= bt <= t_end:
                    found.append(s)
            if len(batch) < 1000 or (batch[-1].get("blockTime") or 0) < t_start:
                reached = True
                break
            before = batch[-1]["signature"]
        if not reached and not found:
            return None
        found.sort(key=lambda s: (s.get("blockTime") or 0, s.get("slot") or 0))
        trades = []
        for s in found[:30]:
            tr = trade_at_payer(self.rpc.tx(s["signature"]), mint)
            if tr and tr["payer"] != self.whale:
                trades.append(tr)
        return trades

    def first(self, trades, t_from, side):
        if not trades:
            return None
        for tr in trades:
            if tr["time"] >= t_from and tr["side"] == side:
                return tr
        return None


def sell_clusters(p, gap=120):
    """Group the whale's sells (within `gap` s) → [(time, fraction_of_holdings_sold, sig, whale_avg_price)]."""
    out, cur = [], None
    for s in p["sells"]:
        if cur and s["time"] - cur["t_last"] <= gap:
            cur["tokens"] += s["tokens"]; cur["sol"] += s["sol"]; cur["t_last"] = s["time"]
        else:
            cur = {"time": s["time"], "t_last": s["time"], "pre": s["pre"], "tokens": s["tokens"], "sol": s["sol"],
                   "sig": s["sig"]}
            out.append(cur)
    res = []
    for c in out:
        frac = min(1.0, c["tokens"] / c["pre"]) if c["pre"] > 0 else 1.0
        res.append((c["time"], frac, c["sig"], c["sol"] / c["tokens"] if c["tokens"] else None))
    return res


GLITCH_X = 5.0   # a copy fill more than 5x away from the whale's own fill price is treated as a data glitch


def simulate_copy(p, market, delay, size, fee_pct, prio, now_price_sol, window_extra=300):
    """Copy the whale's FIRST buy with `size` SOL, mirror each sell cluster proportionally, `delay` s late.
    Market lookups start at the copy time (whale time + delay): on a busy token the few hundred trades read
    per lookup can cover only seconds, so starting at the whale's own time often never reached the copy time."""
    b0 = p["buys"][0]
    t0 = b0["time"]
    w = market.window(p["mint"], t0 + delay, t0 + delay + window_extra, b0["sig"])
    entry = market.first(w, t0 + delay, "buy")
    if entry is None:
        return {"filled": False}
    # Price-glitch guard: a fill far from the whale's own price is almost always a junk/dust trade
    # (one such fill once showed a 0.5 SOL copy "making" +419 SOL). Skip those instead of trusting them.
    wp = b0["sol"] / b0["tokens"] if b0.get("tokens") else None
    if wp and not (wp / GLITCH_X <= entry["price"] <= wp * GLITCH_X):
        return {"filled": False, "glitch": True}
    # Conservative, same rule as the paper record (/pnl): a copier buys after the whale, so it never pays less
    # than the whale's own first-buy price, and (below) never sells for more than the whale's own sell price.
    entry_px = max(entry["price"], wp) if wp else entry["price"]
    fee = fee_pct / 100.0
    tokens = (size * (1 - fee) - prio) / entry_px
    proceeds, used_fallback = 0.0, 0
    for (ts, frac, sig, whale_px) in sell_clusters(p):
        if tokens <= 0:
            break
        ws = market.window(p["mint"], ts + delay, ts + delay + window_extra, sig)
        ex = market.first(ws, ts + delay, "sell")
        px = ex["price"] if ex else (whale_px * 0.95 if whale_px else None)
        if ex and whale_px and not (whale_px / GLITCH_X <= px <= whale_px * GLITCH_X):
            px, ex = whale_px * 0.95, None          # glitchy exit price: fall back to just under the whale's own
        if px is not None and whale_px:
            px = min(px, whale_px)                  # conservative: never sell higher than the whale did
        if px is None:
            continue
        if not ex:
            used_fallback += 1
        q = tokens * frac
        tokens -= q
        proceeds += q * px * (1 - fee) - prio
    open_value = tokens * now_price_sol if (now_price_sol and tokens > 0) else 0.0
    pnl = proceeds + open_value - size
    return {"filled": True, "entry": entry_px, "market_entry": entry["price"], "entry_lag": entry["time"] - t0, "pnl": pnl,
            "ret": pnl / size, "fallback_sells": used_fallback}


# ---------- our own exits: the whale picks the entry, a fixed rule picks the exit ----------
# Fixed in advance (Dec 14 2026) so they can't be tuned to one lucky trade. Used by /check and the live paper twins.
EXIT_RULES = {
    "stop": {"name": "Stop −30% / target +100% / 24 h", "stop": 0.30, "target": 1.00, "trail": None, "max_hold": 86400},
    "trail": {"name": "Trailing stop 30% / 3 days", "stop": None, "target": None, "trail": 0.30, "max_hold": 259200},
}
# /check samples the market price at these moments after the copy's entry (seconds)
OWN_EXIT_CHECKPOINTS = (60, 120, 300, 600, 900, 1800, 3600, 7200, 14400, 28800, 43200, 86400, 172800, 259200)


def exit_decision(rule, entry, peak, px, age):
    """One price observation → (sell?, fill price, reason). `peak` already includes px.
    A target is a limit order: it fills at the target, never above it. Stops fill at the observed price."""
    r = EXIT_RULES[rule]
    if r["target"] is not None and px >= entry * (1 + r["target"]):
        return True, entry * (1 + r["target"]), "target"
    if r["stop"] is not None and px <= entry * (1 - r["stop"]):
        return True, px, "stop"
    if r["trail"] is not None and px <= peak * (1 - r["trail"]):
        return True, px, "trail"
    if age >= r["max_hold"]:
        return True, px, "time"
    return False, None, None


def sample_price(market, mint, t, ref_sig, span=120):
    """Market price around time t: median of the first few other-trader trades in [t, t+span] (one page)."""
    w = market.window(mint, t, t + span, ref_sig, pages=1)
    if not w:
        return None
    px = sorted(tr["price"] for tr in w[:5])
    return px[len(px) // 2]


def simulate_own_exits(p, market, delay, size, fee_pct, prio, now_price_sol, now=None):
    """Same entry as simulate_copy (conservative), then each EXIT_RULES rule decides the exit from prices
    sampled at OWN_EXIT_CHECKPOINTS. Stops are only checked at those moments, so this is a rough guide."""
    b0 = p["buys"][0]
    t0 = b0["time"]
    w = market.window(p["mint"], t0 + delay, t0 + delay + 300, b0["sig"])
    entry = market.first(w, t0 + delay, "buy")
    if entry is None:
        return None
    wp = b0["sol"] / b0["tokens"] if b0.get("tokens") else None
    if wp and not (wp / GLITCH_X <= entry["price"] <= wp * GLITCH_X):
        return None
    entry_px = max(entry["price"], wp) if wp else entry["price"]
    te, now = entry["time"], now or time.time()
    fee = fee_pct / 100.0
    tokens = (size * (1 - fee) - prio) / entry_px
    samples = []
    for c in OWN_EXIT_CHECKPOINTS:
        if te + c > now - 60:
            break
        samples.append((c, sample_price(market, p["mint"], te + c, b0["sig"])))
    out = {}
    for rule, r in EXIT_RULES.items():
        peak, res = entry_px, None
        for c, px in samples:
            if px is None:
                if c >= r["max_hold"]:            # no trades at the deadline: treat as illiquid, current price
                    res = (now_price_sol or 0.0, "time", c)
                    break
                continue
            peak = max(peak, px)
            sell, fill, why = exit_decision(rule, entry_px, peak, px, c)
            if sell:
                res = (fill, why, c)
                break
        if res:
            out[rule] = {"pnl": tokens * res[0] * (1 - fee) - prio - size, "why": res[1], "held": res[2], "open": False}
        else:                                      # still inside the rule's holding time: value at today's price
            out[rule] = {"pnl": tokens * (now_price_sol or 0.0) - size, "why": "open", "held": None, "open": True}
    return out


def audit(rpc, wallet, days=30, max_tx=3000, delays=(5, 30, 60), size=0.5, fee_pct=1.0, prio=0.0005,
          max_positions=100, own_exits=True, own_exit_max=40, log=print):
    t_start = time.time()
    log(f"Fetching trades for {wallet} (last {days} days)…")
    finfo = {}
    events, ntx, mode = fetch_wallet_trades(rpc, wallet, days, max_tx, log, info=finfo)
    pos = build_positions(events)
    skipped = sum(1 for e in events if e["kind"] == "skip")
    mints = [m for m in pos]
    log(f"  {ntx} transactions → {len(pos)} tokens. Getting current prices…")
    solusd = sol_usd()
    info = dex_info(mints) if mints else {}
    now = time.time()
    rows = []
    for m, p in pos.items():
        inf = info.get(m)
        px = price_in_sol(inf, solusd)
        dead = (not inf) or (inf.get("liq") or 0) < 1000
        hold = max(0.0, p["post"])
        open_val = 0.0 if dead or not px else hold * px
        closed = hold <= 0.01 * max(p["peak"], p["bought"] + p["recv"], 1e-12)
        pnl_closed = p["proceeds"] - p["cost"]
        pnl = p["proceeds"] + open_val - p["cost"]
        created = inf.get("created") if inf else None
        snipe = bool(created and p["buys"] and p["buys"][0]["time"] - created <= 60)
        hold_s = (p["sells"][-1]["time"] - p["buys"][0]["time"]) if (p["buys"] and p["sells"]) else None
        rows.append(dict(p, symbol=(inf or {}).get("symbol", "?"), price_sol=px, dead=dead, open_value=open_val,
                         closed=closed, pnl_closed=pnl_closed, pnl=pnl, snipe=snipe, hold_s=hold_s,
                         launch_lag=(p["buys"][0]["time"] - created) if (created and p["buys"]) else None))
    normal = [r for r in rows if r["type"] == "normal"]
    closed = [r for r in normal if r["closed"]]
    tracker_wins = sum(1 for r in closed if r["pnl_closed"] > 0)
    honest_wins = sum(1 for r in normal if r["pnl"] > 0)
    total = sum(r["pnl"] for r in normal)
    wins = [r["pnl"] for r in normal if r["pnl"] > 0]
    losses = [r["pnl"] for r in normal if r["pnl"] <= 0]
    top3 = sum(sorted(wins, reverse=True)[:3])
    free = [r for r in rows if r["type"] == "free"]
    unclear = [r for r in rows if r["type"] in ("unclear", "partial")]
    snipes = [r for r in normal if r["snipe"]]
    flips = [r for r in closed if r["hold_s"] is not None and r["hold_s"] <= 60]
    # copy simulation on the most recent positions
    whale_sigs = sorted((e["time"], e["sig"]) for e in events if e.get("sig"))
    market = Market(rpc, wallet, whale_sigs)
    sample = sorted(normal, key=lambda r: r["first"])[-max_positions:]
    sims = {d: [] for d in delays}
    log(f"  Simulating a copier on {len(sample)} positions at {', '.join(str(d) + 's' for d in delays)} delays…")
    for i, r in enumerate(sample):
        if i and i % 20 == 0:
            log(f"  …{i}/{len(sample)}")
        for d in delays:
            try:
                s = simulate_copy(r, market, d, size, fee_pct, prio, r["price_sol"] if not r["dead"] else 0.0)
            except (RPCError, HTTPFail) as e:
                s = {"filled": False, "error": str(e)}
            s["mint"] = r["mint"]
            sims[d].append(s)
            r[f"copy_{d}s"] = s.get("pnl")
    own = None
    if own_exits and rpc.gtfa_ok:
        od = 30 if 30 in delays else delays[len(delays) // 2]
        subset = [r for r in sample if r.get(f"copy_{od}s") is not None][-own_exit_max:]
        log(f"  Testing our own exits on {len(subset)} copies ({od} s behind)…")
        own = {"delay": od, "n": 0, "mirror": [], "open": 0, **{k: [] for k in EXIT_RULES}}
        for r in subset:
            try:
                o = simulate_own_exits(r, market, od, size, fee_pct, prio, r["price_sol"] if not r["dead"] else 0.0)
            except (RPCError, HTTPFail):
                o = None
            if not o:
                continue
            own["n"] += 1
            own["mirror"].append(r[f"copy_{od}s"])
            for k in EXIT_RULES:
                own[k].append(o[k]["pnl"])
                r[f"own_{k}"] = o[k]["pnl"]
            own["open"] += any(o[k]["open"] for k in EXIT_RULES)
    copy = {}
    for d in delays:
        filled = [s for s in sims[d] if s.get("filled")]
        copy[d] = {"filled": len(filled), "tried": len(sims[d]), "pnl": sum(s["pnl"] for s in filled),
                   "wins": sum(1 for s in filled if s["pnl"] > 0),
                   "fallbacks": sum(s.get("fallback_sells", 0) for s in filled),
                   "glitches": sum(1 for s in sims[d] if s.get("glitch"))}
    res = {
        "wallet": wallet, "days": days, "transactions": ntx, "mode": mode, "skipped": skipped, "tokens": len(pos),
        "normal": len(normal), "closed": len(closed), "tracker_wins": tracker_wins, "honest_wins": honest_wins,
        "total_pnl": total, "avg_win": (sum(wins) / len(wins)) if wins else 0.0,
        "avg_loss": (sum(losses) / len(losses)) if losses else 0.0,
        "pf": (sum(wins) / -sum(losses)) if losses and sum(losses) < 0 else float("inf") if wins else 0.0,
        "top3_share": (top3 / sum(wins)) if wins else 0.0,
        "free_count": len(free), "free_sol": sum(r["proceeds"] for r in free),
        "unclear_count": len(unclear), "unclear_sol": sum(r["proceeds"] for r in unclear),
        "snipes": len(snipes), "flips": len(flips), "unsold": len(normal) - len(closed),
        "unsold_losers": sum(1 for r in normal if not r["closed"] and r["pnl"] < 0),
        "copy": copy, "size": size, "fee_pct": fee_pct, "delays": list(delays), "rows": rows,
        "sol_usd": solusd, "seconds": time.time() - t_start, "rpc_calls": rpc.calls,
        "history_api": "yes" if rpc.gtfa_ok else f"no ({rpc.gtfa_reason[:80]})" if rpc.gtfa_reason else "no",
        "covered_from": finfo.get("covered_from"), "spam": finfo.get("spam", 0),
        "stable_trades": finfo.get("stable_trades", 0), "own_exits": own,
        "own_exits_skipped": bool(own_exits and not rpc.gtfa_ok),
    }
    res["verdict"] = verdict(res)
    return res


MIN_COPY_FILLS = 10   # a ✅ needs at least this many simulated copies at the middle delay


def verdict(r):
    n = r["normal"]
    if n < 20:
        if r.get("covered_from"):
            return ("❌", f"Only {n} complete trades could be read before the transaction limit, so more days won't help. "
                          "Too few to judge here: if its style looks right, paper-copy it to collect more trades.")
        return ("❌", f"Only {n} complete trades in this window. Too few to judge. Try --days 90.")
    mid = r["copy"].get(30) or r["copy"].get(r["delays"][len(r["delays"]) // 2])
    snipe_share = r["snipes"] / n
    free_share = (r["free_sol"] + r["unclear_sol"]) / max(1e-9, r["free_sol"] + r["unclear_sol"] + max(0.0, r["total_pnl"]))
    short = ""
    if r.get("covered_from"):
        short = f" Only the last {max(1, round((time.time() - r['covered_from']) / 86400))} days could be read."
    if mid and mid["filled"] and mid["pnl"] > 0 and snipe_share < 0.3 and free_share < 0.3:
        if mid["filled"] < MIN_COPY_FILLS:
            return ("⚠️", f"Promising but unproven: a copier 30 s late made money, but only {mid['filled']} of its trades "
                          f"could be simulated (need {MIN_COPY_FILLS}). Paper-copy it to collect more data." + short)
        return ("✅", "Worth paper-trading: a copier 30 s late would still have made money. Paper-copy it for a few weeks before anything real." + short)
    reasons = []
    if mid and mid["pnl"] <= 0:
        reasons.append("a copier 30 s late would have lost money")
    if snipe_share >= 0.3:
        reasons.append(f"{snipe_share:.0%} of its buys were launch snipes you can't match")
    if free_share >= 0.3:
        reasons.append("much of its profit came from tokens it never bought")
    return ("❌", "Not copyable: " + "; ".join(reasons or ["results don't hold up for a copier"]) + ".")


def report_text(r, html_mode=True):
    b = (lambda s: f"<b>{s}</b>") if html_mode else (lambda s: s)
    c = (lambda s: f"<code>{s}</code>") if html_mode else (lambda s: s)
    n, cl = r["normal"], r["closed"]
    usd = f" (≈${r['total_pnl'] * r['sol_usd']:,.0f})" if r.get("sol_usd") else ""
    pf = "∞" if r["pf"] == float("inf") else f"{r['pf']:.2f}"
    tracker = f"{r['tracker_wins'] / cl:.0%}" if cl else "—"
    honest = f"{r['honest_wins'] / n:.0%}" if n else "—"
    net = f"{r['total_pnl']:+.2f} SOL"
    lines = [
        f"🔎 {b('Whale check')} {c(r['wallet'][:6] + '…' + r['wallet'][-4:])} · last {r['days']} days · {r['transactions']} txs",
        *([f"⚠️ {b('Window cut short')}: only covered the last "
           f"{max(1, round((time.time() - r['covered_from']) / 86400))} days (transaction limit reached)"]
          if r.get("covered_from") else []),
        f"Complete trades analysed: {n}" + (f" (+{r['unclear_count']} excluded: held before the window)" if r["unclear_count"] else ""),
        "",
        f"Tracker-style win rate (sold trades only): {b(tracker)} ({r['tracker_wins']}/{cl})",
        f"Honest win rate (unsold trades valued now): {b(honest)} ({r['honest_wins']}/{n}) · {r['unsold']} still unsold, {r['unsold_losers']} of them losing",
        f"Net result: {b(net)}{usd} · avg win {r['avg_win']:+.2f} · avg loss {r['avg_loss']:+.2f} · profit factor {pf}",
        f"Top 3 tokens = {r['top3_share']:.0%} of all profit",
    ]
    warn = []
    if r["snipes"]:
        warn.append(f"⚠️ {r['snipes']} launch snipes (bought within 60 s of the token's launch); copiers can't get those prices")
    if r["free_count"]:
        warn.append(f"⚠️ {r['free_count']} tokens sold that were never bought (received by transfer): {r['free_sol']:+.2f} SOL; that profit can't be copied")
    if r["flips"]:
        warn.append(f"⚠️ {r['flips']} trades held under 60 s")
    if r.get("stable_trades"):
        warn.append(f"ℹ️ {r['stable_trades']} trades were paid in USDC or another dollar coin; converted to SOL at that day's price")
    if r.get("spam", 0) >= 50:
        warn.append(f"ℹ️ {r['spam']} junk transactions skipped (airdrop spam, dust or non-trades)")
    if warn:
        lines += [""] + warn
    lines += ["", b(f"If you had copied ({r['size']} SOL per trade, {r['fee_pct']:g}% bot fee each way, "
                    f"never at a better price than the whale):")]
    for d in r["delays"]:
        cp = r["copy"][d]
        wr = f"{cp['wins'] / cp['filled']:.0%}" if cp["filled"] else "—"
        lines.append(f"• {d} s behind: {cp['pnl']:+.2f} SOL · win rate {wr} · {cp['filled']}/{cp['tried']} trades filled"
                     + (f" · {cp['glitches']} skipped (price glitch)" if cp.get("glitches") else ""))
    own = r.get("own_exits")
    if own and own["n"]:
        lines += ["", b(f"Same buys, our own exits instead of the whale's ({own['delay']} s behind, {own['n']} trades):")]
        for name, vals in [("Mirror the whale", own["mirror"])] + [(EXIT_RULES[k]["name"], own[k]) for k in EXIT_RULES]:
            lines.append(f"• {name}: {sum(vals):+.2f} SOL · win rate {sum(1 for v in vals if v > 0) / len(vals):.0%}")
        lines.append("ℹ️ Own exits use prices sampled at 14 moments after each buy (1 min to 3 days), so treat them as rough"
                     + (f"; {own['open']} still inside their holding time, valued at today's price" if own["open"] else "") + ".")
    elif r.get("own_exits_skipped"):
        lines += ["", "ℹ️ Own-exit test skipped: it needs the Helius history API."]
    icon, text = r["verdict"]
    lines += ["", f"{icon} {b(text)}",
              f"\nData: Solana RPC ({r['mode']}), DexScreener prices now. {r['rpc_calls']} RPC calls, {r['seconds']:.0f} s."]
    return "\n".join(lines)


def save_report_csv(r):
    os.makedirs(REPORT_DIR, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d")
    path = os.path.join(REPORT_DIR, f"whalecheck_{r['wallet'][:8]}_{stamp}.csv")
    cols = ["mint", "symbol", "type", "first_buy_utc", "launch_lag_s", "cost_sol", "proceeds_sol", "open_value_sol",
            "pnl_sol", "closed", "dead", "hold_s"] + [f"copy_{d}s_pnl" for d in r["delays"]] + \
           [f"own_{k}_pnl" for k in EXIT_RULES]
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for x in sorted(r["rows"], key=lambda x: x["first"]):
            w.writerow([x["mint"], x["symbol"], x["type"],
                        datetime.fromtimestamp(x["buys"][0]["time"], timezone.utc).strftime("%Y-%m-%d %H:%M:%S") if x["buys"] else "",
                        f"{x['launch_lag']:.0f}" if x.get("launch_lag") is not None else "", f"{x['cost']:.4f}",
                        f"{x['proceeds']:.4f}", f"{x['open_value']:.4f}", f"{x['pnl']:.4f}", x["closed"], x["dead"],
                        x["hold_s"] if x["hold_s"] is not None else ""] +
                       [f"{x.get(f'copy_{d}s'):.4f}" if x.get(f"copy_{d}s") is not None else "" for d in r["delays"]] +
                       [f"{x.get(f'own_{k}'):.4f}" if x.get(f"own_{k}") is not None else "" for k in EXIT_RULES])
    return path


# ======================================================================================
# Astro tags (same math as Backtest Lab) — recorded on every paper trade
# ======================================================================================
RAD = math.pi / 180
PLANETS = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"]          # Chaldean order
DAY_RULER = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"]       # Python weekday Mon=0
PHASES8 = ["New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full Moon", "Waning Gibbous",
           "Last Quarter", "Waning Crescent"]
SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn",
         "Aquarius", "Pisces"]
_EL = {
    "Mercury": [0.38709927, 0.00000037, 0.20563593, 0.00001906, 7.00497902, -0.00594749, 252.25032350, 149472.67411175, 77.45779628, 0.16047689, 48.33076593, -0.12534081],
    "Venus": [0.72333566, 0.00000390, 0.00677672, -0.00004107, 3.39467605, -0.00078890, 181.97909950, 58517.81538729, 131.60246718, 0.00268329, 76.67984255, -0.27769418],
    "Earth": [1.00000261, 0.00000562, 0.01671123, -0.00004392, -0.00001531, -0.01294668, 100.46457166, 35999.37244981, 102.93768193, 0.32327364, 0, 0],
    "Mars": [1.52371034, 0.00001847, 0.09339410, 0.00007882, 1.84969142, -0.00813131, -4.55343205, 19140.30268499, -23.94362959, 0.44441088, 49.55953891, -0.29257343],
    "Jupiter": [5.20288700, -0.00011607, 0.04838624, -0.00013253, 1.30439695, -0.00183714, 34.39644051, 3034.74612775, 14.72847983, 0.21252668, 100.47390909, 0.20469106],
    "Saturn": [9.53667594, -0.00125060, 0.05386179, -0.00050991, 2.48599187, 0.00193609, 49.95424423, 1222.49362201, 92.59887831, -0.41897216, 113.66242448, -0.28867794],
}


def _s(x): return math.sin(x * RAD)
def _c(x): return math.cos(x * RAD)
def _n(x): return x % 360.0
def _jd(ts): return ts / 86400.0 + 2440587.5


def _helio(name, T):
    k = _EL[name]
    a, e = k[0] + k[1] * T, k[2] + k[3] * T
    I, L, wbar, Om = (k[4] + k[5] * T) * RAD, k[6] + k[7] * T, k[8] + k[9] * T, (k[10] + k[11] * T) * RAD
    w = wbar * RAD - Om
    M = _n(L - wbar)
    M = (M - 360 if M > 180 else M) * RAD
    E = M + e * math.sin(M)
    for _ in range(8):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    xp, yp = a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)
    cw, sw, cO, sO, cI = math.cos(w), math.sin(w), math.cos(Om), math.sin(Om), math.cos(I)
    return ((cw * cO - sw * sO * cI) * xp + (-sw * cO - cw * sO * cI) * yp,
            (cw * sO + sw * cO * cI) * xp + (-sw * sO + cw * cO * cI) * yp)


def longitude(name, ts):
    d = _jd(ts) - 2451545.0
    if name == "Moon":
        g = 357.528 + 0.9856003 * d
        Lm, Mm, D, F = 218.316 + 13.176396 * d, 134.963 + 13.064993 * d, 297.850 + 12.190749 * d, 93.272 + 13.229350 * d
        return _n(Lm + 6.289 * _s(Mm) + 1.274 * _s(2 * D - Mm) + 0.658 * _s(2 * D) + 0.214 * _s(2 * Mm)
                  - 0.186 * _s(g) - 0.114 * _s(2 * F))
    T = d / 36525
    e = _helio("Earth", T)
    p = (0.0, 0.0) if name == "Sun" else _helio(name, T)
    return _n(math.atan2(p[1] - e[1], p[0] - e[0]) / RAD + 1.3969713 * T)


def moon_angle(ts):
    d = _jd(ts) - 2451545.0
    g = _n(357.528 + 0.9856003 * d)
    ls = _n(280.460 + 0.9856474 * d) + 1.915 * _s(g) + 0.020 * _s(2 * g)
    return _n(longitude("Moon", ts) - ls)


def is_retro(name, ts):
    dl = longitude(name, ts + 43200) - longitude(name, ts - 43200)
    if dl > 180: dl -= 360
    if dl < -180: dl += 360
    return dl < 0


def moon_aspect(planet, ts, orb=5.0):
    d = _n(longitude("Moon", ts) - longitude(planet, ts))
    for name, ang in (("conjunction", 0), ("square", 90), ("opposition", 180), ("trine", 120), ("sextile", 60)):
        for target in ([ang] if ang in (0, 180) else [ang, 360 - ang]):
            ahead, past = _n(target - d), _n(d - target)
            if 0 < ahead <= orb:
                return f"{name} applying"
            if past <= orb:
                return f"{name} separating"
    return ""


def _sun_times(d, lat, lon):
    j0 = date(d.year, d.month, d.day)
    jd0 = _jd(datetime(j0.year, j0.month, j0.day, 12, tzinfo=timezone.utc).timestamp())
    n = round(jd0 - 2451545.0 + 0.0008)
    js = n - lon / 360
    M = _n(357.5291 + 0.98560028 * js)
    C = 1.9148 * _s(M) + 0.02 * _s(2 * M) + 0.0003 * _s(3 * M)
    L = _n(M + C + 180 + 102.9372)
    jt = 2451545.0 + js + 0.0053 * _s(M) - 0.0069 * _s(2 * L)
    sdec = _s(L) * _s(23.4397)
    cdec = math.cos(math.asin(sdec))
    cw = max(-1.0, min(1.0, (_s(-0.833) - _s(lat) * sdec) / (_c(lat) * cdec)))
    w = math.degrees(math.acos(cw))
    to_ts = lambda j: (j - 2440587.5) * 86400.0
    return to_ts(jt - w / 360), to_ts(jt + w / 360)


def planetary_hour(ts, lat, lon, tz):
    zone = ZoneInfo(tz) if ZoneInfo else timezone.utc
    d = datetime.fromtimestamp(ts, zone).date()
    rise, sset = _sun_times(d, lat, lon)
    if rise <= ts < sset:
        day, k = d, int((ts - rise) / ((sset - rise) / 12))
    elif ts >= sset:
        rise_n, _ = _sun_times(d + timedelta(days=1), lat, lon)
        day, k = d, 12 + int((ts - sset) / ((rise_n - sset) / 12))
    else:
        _, set_p = _sun_times(d - timedelta(days=1), lat, lon)
        day, k = d - timedelta(days=1), 12 + int((ts - set_p) / ((rise - set_p) / 12))
    dr = DAY_RULER[day.weekday()]
    return PLANETS[(PLANETS.index(dr) + min(k, 23)) % 7], dr


# ---------------- holidays (US market holidays + Christmas/New Year + Lunar New Year) ----------------
LUNAR_NEW_YEAR = {2015: (2, 19), 2016: (2, 8), 2017: (1, 28), 2018: (2, 16), 2019: (2, 5), 2020: (1, 25),
                  2021: (2, 12), 2022: (2, 1), 2023: (1, 22), 2024: (2, 10), 2025: (1, 29), 2026: (2, 17),
                  2027: (2, 6), 2028: (1, 26), 2029: (2, 13), 2030: (2, 3)}
_HOL_CACHE = {}


def _easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    return date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)


def _nth_weekday(y, month, weekday, n):
    """n-th weekday (Mon=0) of a month; n=-1 = the last one."""
    if n > 0:
        d = date(y, month, 1)
        d += timedelta(days=(weekday - d.weekday()) % 7)
        return d + timedelta(weeks=n - 1)
    d = date(y + (month == 12), month % 12 + 1, 1) - timedelta(days=1)
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def holidays_for_year(y):
    """{date: name} for one year."""
    if y not in _HOL_CACHE:
        h = {date(y, 1, 1): "New Year's Day", _nth_weekday(y, 1, 0, 3): "MLK Day",
             _nth_weekday(y, 2, 0, 3): "Presidents' Day", _easter(y) - timedelta(days=2): "Good Friday",
             _nth_weekday(y, 5, 0, -1): "Memorial Day", date(y, 6, 19): "Juneteenth", date(y, 7, 4): "Independence Day",
             _nth_weekday(y, 9, 0, 1): "Labor Day", _nth_weekday(y, 11, 3, 4): "Thanksgiving", date(y, 12, 25): "Christmas"}
        if y in LUNAR_NEW_YEAR:
            h[date(y, *LUNAR_NEW_YEAR[y])] = "Lunar New Year"
        _HOL_CACHE[y] = h
    return _HOL_CACHE[y]


def holiday_tag(d, window=3):
    """(holiday name, days from it) for the nearest holiday within `window` days of date d, else ("", None).
    Days are negative before the holiday (the run-up) and positive after it."""
    if isinstance(d, str):
        d = date.fromisoformat(d[:10])
    best = ("", None)
    for off in sorted(range(-window, window + 1), key=abs):
        name = holidays_for_year((d - timedelta(days=off)).year).get(d - timedelta(days=off))
        if name:
            return (name, off)
    return best


def holiday_label(name, off):
    if not name:
        return ""
    return name if off == 0 else f"{name} {off:+d}d"


def astro_tags(ts, lat, lon, tz):
    try:
        hr, dr = planetary_hour(ts, lat, lon, tz)
    except Exception:
        hr, dr = "?", "?"
    return {"moon_phase": PHASES8[int(((moon_angle(ts) + 22.5) % 360) // 45)],
            "moon_sign": SIGNS[int(longitude("Moon", ts) // 30)], "hour_ruler": hr, "day_ruler": dr,
            "mercury_rx": is_retro("Mercury", ts), "venus_rx": is_retro("Venus", ts),
            "moon_mars": moon_aspect("Mars", ts), "moon_jupiter": moon_aspect("Jupiter", ts),
            "moon_venus": moon_aspect("Venus", ts), **_holiday_fields(ts, tz)}


PHASE_EMOJI = dict(zip(PHASES8, "🌑🌒🌓🌔🌕🌖🌗🌘"))


def moon_phase_of(ts):
    """One of the 8 moon phases at a Unix time (same formula as astro_tags)."""
    return PHASES8[int(((moon_angle(ts) + 22.5) % 360) // 45)]


def _holiday_fields(ts, tz):
    zone = ZoneInfo(tz) if ZoneInfo else timezone.utc
    name, off = holiday_tag(datetime.fromtimestamp(ts, zone).date())
    return {"holiday": name, "holiday_day": off}


# ======================================================================================
# Telegram
# ======================================================================================
def esc(s):
    return html.escape(str(s), quote=False)


class TG:
    def __init__(self, token, chat_id=None):
        if not token:
            raise SystemExit("Set TELEGRAM_BOT_TOKEN (from @BotFather).")
        self.url = f"{TG_BASE}/bot{token}"
        self.chat = str(chat_id) if chat_id else None
        self.offset = None

    def api(self, method, payload, timeout=20):
        r = http(f"{self.url}/{method}", payload, timeout=timeout + 15, tries=3)
        if not r or not r.get("ok"):
            raise HTTPFail(0, f"telegram {method}: {r}")
        return r["result"]

    def send(self, text, buttons=None, chat=None):
        chat = chat or self.chat
        parts = [text[i:i + 3900] for i in range(0, len(text), 3900)] or [""]
        res = None
        for i, part in enumerate(parts):
            payload = {"chat_id": chat, "text": part, "parse_mode": "HTML", "disable_web_page_preview": True}
            if buttons and i == len(parts) - 1:
                payload["reply_markup"] = {"inline_keyboard": buttons}
            try:
                res = self.api("sendMessage", payload)
            except HTTPFail as e:
                if e.code == 400:   # formatting problem: resend as plain text
                    payload.pop("parse_mode", None)
                    payload["text"] = html.unescape(re.sub(r"</?(b|i|code)>", "", part))
                    res = self.api("sendMessage", payload)
                else:
                    raise
        return res

    def updates(self, timeout=0):
        payload = {"timeout": timeout, "allowed_updates": ["message", "callback_query"]}
        if self.offset is not None:
            payload["offset"] = self.offset
        res = self.api("getUpdates", payload, timeout=timeout)
        for u in res:
            self.offset = u["update_id"] + 1
        return res

    def answer(self, cb_id, text=""):
        try:
            self.api("answerCallbackQuery", {"callback_query_id": cb_id, "text": text[:190]})
        except HTTPFail:
            pass

    def clear_buttons(self, chat, msg_id):
        try:
            self.api("editMessageReplyMarkup", {"chat_id": chat, "message_id": msg_id,
                                                "reply_markup": {"inline_keyboard": []}})
        except HTTPFail:
            pass

    def send_file(self, path, caption=""):
        b = uuid.uuid4().hex
        fields = (f"--{b}\r\nContent-Disposition: form-data; name=\"chat_id\"\r\n\r\n{self.chat}\r\n"
                  f"--{b}\r\nContent-Disposition: form-data; name=\"caption\"\r\n\r\n{caption[:1000]}\r\n"
                  f"--{b}\r\nContent-Disposition: form-data; name=\"document\"; filename=\"{os.path.basename(path)}\"\r\n"
                  f"Content-Type: text/csv\r\n\r\n").encode()
        with open(path, "rb") as f:
            body = fields + f.read() + f"\r\n--{b}--\r\n".encode()
        try:
            http(f"{self.url}/sendDocument", raw_body=body, content_type=f"multipart/form-data; boundary={b}",
                 timeout=60, tries=2)
        except HTTPFail:
            pass


# ======================================================================================
# The bot
# ======================================================================================
HELP = """<b>Whale paper-copy bot</b> (paper only, no real trades)
/add &lt;wallet&gt; &lt;name&gt;  start watching a wallet
/remove &lt;wallet or name&gt;
/wallets  list watched wallets
/check &lt;wallet&gt; [days]  honest audit + copy simulation
/open  open paper positions (live value)
/pnl  results so far, per whale, plus our own exit styles
/astro  results by moon phase / planetary hour / aspects
/auto on|off  auto paper-copy every whale buy (now: {auto})
/size &lt;SOL&gt;  paper size per copy (now: {size})
/sells on|off  alerts when a whale sells
/trend  daily BTC/SOL trend signal and its paper record
/momo  momentum paper desk (crypto breakouts and bull flags); /momo csv for the file
/real  your own real trades, logged by you (the bot never trades):
  /real buy &lt;$ spent&gt; &lt;coins received&gt; · /real sell &lt;coins sold&gt; &lt;$ received&gt; · /real undo
/holidays  BTC/ETH/SOL moves around holidays vs other days, and trades made near holidays
/moon  BTC/ETH/SOL daily moves and our trades by moon phase
/pause  /resume
"""


def short(a):
    return f"{a[:4]}…{a[-4:]}" if a and len(a) > 10 else str(a)


def fmt_usd(x):
    if x is None:
        return "?"
    if x >= 1e6:
        return f"${x / 1e6:.1f}M"
    if x >= 1e3:
        return f"${x / 1e3:.0f}K"
    return f"${x:.0f}"


def fmt_age(sec):
    if sec is None:
        return "?"
    if sec < 3600:
        return f"{sec / 60:.0f} min"
    if sec < 86400:
        return f"{sec / 3600:.1f} h"
    return f"{sec / 86400:.0f} d"


def cons_pnl(p, cfg):
    """Conservative paper P&L: never buy cheaper or sell higher than the whale's own fills.
    Exact for trades opened by this version; estimated for older trades from their stored prices."""
    if "pnl_cons" in p:
        return p["pnl_cons"]
    we, wr = p.get("whale_entry"), p.get("whale_ret")
    if not we or wr is None or not p.get("tokens_start") or not p.get("entry"):
        return p["pnl"]
    fee = cfg.get("bot_fee_pct", 1.0) / 100
    tokens_c = p["tokens_start"] * p["entry"] / max(p["entry"], we)
    exit_c = min(p["proceeds"] / p["tokens_start"], (1 + wr) * we * (1 - fee))
    return tokens_c * exit_c - p["size"]


PAPER_FIELDS = ["pid", "label", "wallet", "symbol", "mint", "opened_utc", "closed_utc", "delay_s", "size_sol",
                "entry", "whale_entry", "entry_vs_whale", "pnl_sol", "pnl_pct", "pnl_cons_sol", "cons_exact",
                "whale_ret", "moon_phase", "moon_sign", "hour_ruler", "day_ruler", "moon_mars", "moon_jupiter",
                "moon_venus", "btc_mood", "holiday", "holiday_day"]


def export_paper_csv(state, cfg, out_dir=None):
    """Write closed paper trades to whale_reports/paper_closed_<YYYYMMDD>.csv (no keys, no tokens)."""
    out_dir = out_dir or REPORT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"paper_closed_{time.strftime('%Y%m%d', time.gmtime())}.csv")
    iso = lambda t: time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(t)) if t else ""
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(PAPER_FIELDS)
        for p in state.get("closed", []):
            a = p.get("astro") or {}
            we = p.get("whale_entry")
            w.writerow([p.get("pid"), p.get("label"), p.get("wallet"), p.get("symbol"), p.get("mint"),
                        iso(p.get("opened")), iso(p.get("closed")), round(p.get("delay_s") or 0, 1), p.get("size"),
                        p.get("entry"), we, f"{p['entry'] / we - 1:+.4f}" if we and p.get("entry") else "",
                        round(p["pnl"], 6), f"{p['pnl'] / p['size']:+.4f}", round(cons_pnl(p, cfg), 6),
                        "pnl_cons" in p, "" if p.get("whale_ret") is None else f"{p['whale_ret']:+.4f}",
                        a.get("moon_phase"), a.get("moon_sign"), a.get("hour_ruler"), a.get("day_ruler"),
                        a.get("moon_mars"), a.get("moon_jupiter"), a.get("moon_venus"), a.get("btc_mood"),
                        a.get("holiday"), a.get("holiday_day")])
    return path


TWIN_FIELDS = ["pid", "rule", "label", "wallet", "symbol", "mint", "opened_utc", "closed_utc", "size_sol", "entry",
               "peak", "exit", "why", "pnl_sol", "pnl_pct", "moon_phase", "moon_sign", "hour_ruler", "day_ruler",
               "btc_mood", "holiday", "holiday_day"]


def export_twins_csv(state, out_dir=None):
    """Write closed paper twins (own exit rules) to whale_reports/paper_twins_<YYYYMMDD>.csv."""
    out_dir = out_dir or REPORT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"paper_twins_{time.strftime('%Y%m%d', time.gmtime())}.csv")
    iso = lambda t: time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(t)) if t else ""
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(TWIN_FIELDS)
        for t in state.get("twins_closed", []):
            a = t.get("astro") or {}
            w.writerow([t["pid"], t["rule"], t.get("label"), t.get("wallet"), t.get("symbol"), t.get("mint"),
                        iso(t.get("opened")), iso(t.get("closed")), t["size"], t["entry"], t["peak"], t["exit"],
                        t["why"], round(t["pnl"], 6), f"{t['pnl'] / t['size']:+.4f}", a.get("moon_phase"),
                        a.get("moon_sign"), a.get("hour_ruler"), a.get("day_ruler"), a.get("btc_mood"),
                        a.get("holiday"), a.get("holiday_day")])
    return path


class Bot:
    def __init__(self, rpc, tg, state_path=STATE_FILE, log=print):
        self.rpc, self.tg, self.path, self.log = rpc, tg, state_path, log
        self.state = self._load()
        self.cfg = dict(DEFAULTS)
        self.cfg.update(self.state.get("settings", {}))
        self.next_poll = 0.0
        self.next_twin_check = 0.0
        self.next_momo_try = 0.0
        self.busy_check = False

    # ---------- state ----------
    def _load(self):
        return Bot._load_file(self.path)

    @staticmethod
    def _load_file(path):
        if os.path.exists(path):
            with open(path) as f:
                st = json.load(f)
        else:
            st = {}
        st.setdefault("wallets", [])
        st.setdefault("open", [])
        st.setdefault("closed", [])
        st.setdefault("pending", {})
        st.setdefault("settings", {})
        st.setdefault("paused", False)
        st.setdefault("counter", 0)
        st.setdefault("twins", [])          # open paper twins (own exit rules)
        st.setdefault("twins_closed", [])
        return st

    def save(self):
        self.state["settings"] = {k: self.cfg[k] for k in DEFAULTS}
        tmp = self.path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(self.state, f, indent=1)
        os.replace(tmp, self.path)

    def wallet(self, key):
        for w in self.state["wallets"]:
            if w["address"] == key or w["label"].lower() == str(key).lower():
                return w
        return None

    # ---------- main loop ----------
    def run(self):
        polls_month = len(self.state["wallets"]) * 86400 / max(5, self.cfg["poll_seconds"]) * 30
        self.log(f"Bot running. ~{polls_month:,.0f} RPC credits/month for polling ({len(self.state['wallets'])} wallets).")
        try:
            self.tg.api("deleteWebhook", {})   # getUpdates won't work while a webhook is set
        except HTTPFail:
            pass
        self.tg.send(f"🤖 Whale paper-copy bot online · {len(self.state['wallets'])} wallets · paper only. /help")
        while True:
            try:
                self.step(tg_timeout=10)
            except KeyboardInterrupt:
                self.save()
                raise
            except Exception as e:   # keep running through network hiccups
                self.log(f"[warn] {e}")
                time.sleep(5)

    def step(self, tg_timeout=0):
        for u in self.tg.updates(timeout=tg_timeout):
            self.handle_update(u)
        self.maybe_trend()
        self.maybe_momo()
        if self.state["twins"] and time.time() >= self.next_twin_check:
            self.next_twin_check = time.time() + self.cfg["twin_check_seconds"]
            try:
                self.check_twins()
            except HTTPFail as e:
                self.log(f"[warn] twins: {e}")
        if not self.state["paused"] and time.time() >= self.next_poll:
            self.next_poll = time.time() + self.cfg["poll_seconds"]
            for w in list(self.state["wallets"]):
                try:
                    self.poll_wallet(w)
                except (RPCError, HTTPFail) as e:
                    self.log(f"[warn] {w['label']}: {e}")
            self.save()

    # ---------- daily trend signal (paper) ----------
    def maybe_trend(self, now=None):
        if not self.cfg.get("trend_signal"):
            return
        now = now or time.time()
        zone = ZoneInfo(self.cfg["astro_tz"]) if ZoneInfo else timezone.utc
        local = datetime.fromtimestamp(now, zone)
        tr = self.state.setdefault("trend", {})
        if local.hour < self.cfg["trend_hour"] or tr.get("last_post") == local.date().isoformat():
            return
        try:
            snap = trend_snapshot(self.cfg["trend_days"])
        except HTTPFail as e:
            self.log(f"[warn] trend signal: {e}")
            return
        if not snap:
            return
        tr["last_post"] = local.date().isoformat()
        self.tg.send(self.trend_update(snap))
        self.save()

    def trend_update(self, snap):
        """Advance the paper record to the new completed close, then describe the signal."""
        tr = self.state.setdefault("trend", {})
        fee = self.cfg["trend_fee_pct"] / 100
        if "start" not in tr:
            tr.update(start=snap["date"], pos=0, eq_btc=1.0, eq_sol=1.0, hold_btc=1.0, hold_sol=1.0,
                      btc=snap["btc"], sol=snap["sol"], switches=0, date=snap["date"])
        new_day = snap["date"] != tr.get("date")
        tr.setdefault("pos_v", tr["pos"]); tr.setdefault("eq_btc_v", tr["eq_btc"]); tr.setdefault("eq_sol_v", tr["eq_sol"])
        for k in ("dca_in", "dca_btc", "dca_sol"):
            tr.setdefault(k, 0.0)
        if new_day and tr.get("btc"):
            rb, rs = snap["btc"] / tr["btc"], snap["sol"] / tr["sol"]
            tr["hold_btc"] *= rb
            tr["hold_sol"] *= rs
            if tr["pos"]:
                tr["eq_btc"] *= rb
                tr["eq_sol"] *= rs
            if tr["pos_v"]:
                tr["eq_btc_v"] *= rb
                tr["eq_sol_v"] *= rs
            tr.update(btc=snap["btc"], sol=snap["sol"], date=snap["date"])
        # weekly-buying baseline: buy dca_usd of each coin at the close of every Monday (UTC)
        if new_day and date.fromisoformat(snap["date"]).weekday() == 0 and tr.get("dca_last") != snap["date"]:
            usd = self.cfg["dca_usd"]
            tr["dca_in"] += usd
            tr["dca_btc"] += usd * (1 - fee) / snap["btc"]
            tr["dca_sol"] += usd * (1 - fee) / snap["sol"]
            tr["dca_last"] = snap["date"]
        new_pos = 1 if snap["hold"] else 0
        switched = new_pos != tr["pos"]
        if switched:
            tr["eq_btc"] *= 1 - fee
            tr["eq_sol"] *= 1 - fee
            tr["switches"] += 1
            tr["pos"] = new_pos
        # trend + Venus-retrograde overlay: cash whenever Venus is retrograde on the coming day
        nxt = datetime.fromisoformat(snap["date"] + "T12:00:00+00:00").timestamp() + 86400
        venus_rx = is_retro("Venus", nxt)
        pos_v = 1 if (snap["hold"] and not venus_rx) else 0
        if pos_v != tr["pos_v"]:
            tr["eq_btc_v"] *= 1 - fee
            tr["eq_sol_v"] *= 1 - fee
            tr["pos_v"] = pos_v
        gap = snap["btc"] / snap["avg"] - 1
        lines = [("📈" if new_pos else "📉") + f" <b>Daily trend signal</b> ({snap['date']} close)",
                 f"BTC ${snap['btc']:,.0f} vs {self.cfg['trend_days']}-day avg ${snap['avg']:,.0f} ({gap:+.1%})",
                 f"Signal: <b>{'HOLD' if new_pos else 'CASH'}</b> for BTC and SOL (SOL ${snap['sol']:,.2f})"]
        if venus_rx:
            lines.append("♀℞ Venus is retrograde: the Venus-rule record stays in cash.")
        if switched:
            lines.append("🔔 <b>Signal changed today.</b> Paper record switched" + (" into BTC and SOL." if new_pos else " to cash."))
        lines.append(self.trend_record_line())
        lines.append("<i>Paper only. Rule from trading/research/BTC_TREND_BACKTEST_20261208.md. Not financial advice.</i>")
        return "\n".join(lines)

    def trend_record_line(self):
        tr = self.state.get("trend") or {}
        if "start" not in tr:
            return "No paper record yet (starts with the first daily signal)."
        line = (f"Paper since {tr['start']}: rule BTC {tr['eq_btc'] - 1:+.1%} · SOL {tr['eq_sol'] - 1:+.1%} | "
                f"just holding BTC {tr['hold_btc'] - 1:+.1%} · SOL {tr['hold_sol'] - 1:+.1%} | {tr['switches']} switches")
        if "eq_btc_v" in tr:
            line += f"\nRule + Venus-retrograde cash: BTC {tr['eq_btc_v'] - 1:+.1%} · SOL {tr['eq_sol_v'] - 1:+.1%}"
        if tr.get("dca_in"):
            vb = tr["dca_btc"] * tr["btc"]; vs = tr["dca_sol"] * tr["sol"]
            line += (f"\nWeekly buying (${self.cfg['dca_usd']:,.0f}/coin each Monday, ${tr['dca_in']:,.0f} per coin so far): "
                     f"BTC worth ${vb:,.0f} ({vb / tr['dca_in'] - 1:+.1%}) · SOL worth ${vs:,.0f} ({vs / tr['dca_in'] - 1:+.1%})")
        return line

    # ---------- momentum paper desk ----------
    def momo_state(self):
        mo = self.state.setdefault("momo", {})
        for k, v in (("last", {}), ("open", []), ("closed", []), ("busy", {}), ("counter", 0), ("start_close", {})):
            mo.setdefault(k, v)
        return mo

    def maybe_momo(self, now=None):
        """Once per UTC day, `momo_minute` minutes after the 00:00 UTC daily close."""
        if not self.cfg.get("momo"):
            return
        now = now or time.time()
        utc = datetime.fromtimestamp(now, timezone.utc)
        mo = self.momo_state()
        if now < self.next_momo_try or mo.get("checked") == utc.date().isoformat():
            return
        if utc.hour * 60 + utc.minute < self.cfg["momo_minute"]:
            return
        self.next_momo_try = now + 600     # on any failure, try again in 10 minutes
        try:
            msg = self.momo_run(utc.date())
        except HTTPFail as e:
            self.log(f"[warn] momentum desk: {e}")
            return
        if msg is None:                     # yesterday's candle not out yet
            return
        mo["checked"] = utc.date().isoformat()
        if msg:
            self.tg.send(msg)
        self.save()

    def momo_run(self, today):
        """Fetch candles for every coin and advance the record. Returns the message ('' if nothing happened),
        or None if Coinbase doesn't have yesterday's close yet."""
        mo = self.momo_state()
        bars = {s: cb_daily_bars(s, today) for s in MOMO_SYMBOLS}
        yday = (today - timedelta(days=1)).isoformat()
        if any(not b or max(x[0] for x in b if x[2] is not None) < yday for b in bars.values()):
            return None
        btc = [x[2] for x in bars["BTC-USD"] if x[2] is not None]
        mood = ("up" if btc[-1] > sum(btc[-50:]) / 50 else "down") if len(btc) >= 50 else None
        astro = lambda ts: astro_tags(ts, self.cfg["astro_lat"], self.cfg["astro_lon"], self.cfg["astro_tz"])
        first = "start" not in mo
        events = []
        sw = self.swing_state()
        swings = []
        for s in MOMO_SYMBOLS:
            events += momo_advance(mo, s, bars[s], usd=self.cfg["momo_usd"], astro=astro, mood=mood)
            done = [x for x in bars[s] if x[2] is not None]
            mo["start_close"].setdefault(s, done[-1][2])
            mo.setdefault("now", {})[s] = done[-1][2]
            swings += swing_update(sw, s, bars[s], self.cfg["swing_pct"], self.cfg["holiday_window"],
                                   backfill=s not in sw["last"])
        swing_txt = self.swing_alert_text(swings)
        if first:
            mo["start"] = yday
            return ("📊 <b>Momentum paper desk started</b> (paper only)\n"
                    "Watching BTC, ETH and SOL daily closes for the setups that passed our tests: "
                    "20-day breakout (held 5, 10 or 20 days) and bull flag (held 5 days).\n"
                    + (self.momo_events_text(events) + "\n" if events else "No setup at the latest close.\n")
                    + "I post here only when a paper trade opens or closes. /momo for the record."
                    + ("\n" + swing_txt if swing_txt else ""))
        out = [self.momo_events_text(events)] if events else []
        if swing_txt:
            out.append(swing_txt)
        return "\n\n".join(out)

    def momo_events_text(self, events):
        lines = ["📊 <b>Momentum paper desk</b> (paper only, $%g a trade)" % self.cfg["momo_usd"]]
        buys = {}                           # one line per coin and setup; the holding periods are separate trades
        for kind, p in events:
            if kind == "open":
                buys.setdefault((p["sym"], p["setup"], p["entry"]), []).append(p)
        for (sym, setup, entry), ps in buys.items():
            ps.sort(key=lambda p: p["hold"])
            if len(ps) == 1:
                when = f"sells after {ps[0]['hold']} days, at the {ps[0]['exit_date']} daily close"
            else:
                when = (f"{len(ps)} paper trades, selling after "
                        + ", ".join(f"{p['hold']} days ({p['exit_date']})" for p in ps) + " at the daily close")
            lines.append(f"🟢 Bought <b>{sym.split('-')[0]}</b> at ${entry:,.2f} · {MOMO_NAMES[setup]} · {when}")
        for kind, p in events:
            if kind == "close":
                lines.append(f"{'✅' if p['ret'] > 0 else '🔻'} Sold <b>{p['sym'].split('-')[0]}</b> at "
                             f"${p['exit']:,.2f} · {momo_label(p)}: <b>{p['ret']:+.2%}</b> ({usd_signed(p['pnl'])})")
        fk = self.real_follow_key()
        for kind, p in events:
            if fk and (p["sym"], p["setup"], p["hold"]) == fk:
                coin = p["sym"].split("-")[0]
                if kind == "open":
                    lines.append(f"👉 <b>Your real money:</b> this is the trade you follow. Buy {coin} in your wallet now, "
                                 f"then send /real buy &lt;$ spent&gt; &lt;{coin} received&gt;")
                else:
                    lines.append(f"👉 <b>Your real money:</b> time to sell your {coin}. Then send "
                                 f"/real sell &lt;{coin} sold&gt; &lt;$ received&gt;")
        if any(k == "close" for k, _ in events):
            lines.append(self.momo_record_line())
        return "\n".join(lines)

    def momo_record_line(self):
        cl = self.momo_state()["closed"]
        if not cl:
            return "No finished trades yet."
        wins = sum(1 for p in cl if p["ret"] > 0)
        return (f"Record: {len(cl)} trade{'' if len(cl) == 1 else 's'} · {wins} winner{'' if wins == 1 else 's'} · avg {sum(p['ret'] for p in cl) / len(cl):+.2%} a trade · "
                f"total {usd_signed(sum(p['pnl'] for p in cl))}")

    def momo_text(self):
        mo = self.momo_state()
        if "start" not in mo:
            return ("📊 Momentum paper desk hasn't run yet. It runs daily "
                    f"{self.cfg['momo_minute']} min after the 00:00 UTC close." if self.cfg.get("momo")
                    else "📊 Momentum paper desk is off.")
        lines = [f"📊 <b>Momentum paper desk</b> since {mo['start']} (paper only, ${self.cfg['momo_usd']:g} a trade)"]
        for setup, hold in MOMO_RULES:
            ps = [p for p in mo["closed"] if p["setup"] == setup and p["hold"] == hold]
            ref = MOMO_REF[(setup, hold)]
            if ps:
                avg = sum(p["ret"] for p in ps) / len(ps)
                lines.append(f"• {MOMO_NAMES[setup]}, {hold} days: {len(ps)} trades · "
                             f"{sum(1 for p in ps if p['ret'] > 0)} won · avg {avg:+.2%} (backtest {ref:+.2%})")
            else:
                lines.append(f"• {MOMO_NAMES[setup]}, {hold} days: no finished trades yet (backtest {ref:+.2%})")
        lines.append(self.momo_record_line())
        if mo["open"]:
            lines.append("Open:")
            for p in mo["open"]:
                coin = p["sym"].split("-")[0]
                if p["entry"] is None:
                    lines.append(f"  {coin} {momo_label(p)}: buys at the {p['entry_date']} open")
                else:
                    last = mo.get("now", {}).get(p["sym"])
                    val = f" · now {last * (1 - MOMO_SLIP) / p['entry'] - 1:+.2%}" if last else ""
                    lines.append(f"  {coin} {momo_label(p)}: in at ${p['entry']:,.2f}{val} · sells {p['exit_date']}")
        held = [f"{s.split('-')[0]} {mo['now'][s] / mo['start_close'][s] - 1:+.1%}"
                for s in MOMO_SYMBOLS if mo.get("now", {}).get(s) and mo["start_close"].get(s)]
        if held:
            lines.append("Just holding since the start: " + " · ".join(held))
        lines.append("<i>Fewer than 30 trades per setup is mostly noise. Tests: trading/research/results/. "
                     "Not financial advice.</i>")
        return "\n".join(lines)

    # ---------- holiday swings (logged daily with the desk) ----------
    def swing_state(self):
        sw = self.state.setdefault("swings", {})
        sw.setdefault("last", {})
        sw.setdefault("days", [])
        return sw

    def swing_alert_text(self, rows):
        if not rows:
            return ""
        lines = ["🎄 <b>Holiday swing</b> (logged for study, not a trade signal)"]
        for r in rows:
            lines.append(f"{'📈' if r['chg'] > 0 else '📉'} {r['sym'].split('-')[0]} {r['chg']:+.1%} on {r['d']} "
                         f"({holiday_label(r['hol'], r['off'])})")
        return "\n".join(lines)

    def moon_text(self):
        """Daily BTC/ETH/SOL moves and trades grouped by moon phase. For watching only: the Dec 29 10-year check
        found no moon filter that beats luck on the momentum setups."""
        days = self.swing_state()["days"]
        lines = ["🌙 <b>Moon phases</b> (for watching; the 10-year check on Dec 29 found no moon rule that beats luck)"]
        if days:
            by = {}
            for r in days:
                ph = moon_phase_of(_day_ts(r["d"]) + 43200)        # phase at noon UTC of that day
                by.setdefault(ph, {}).setdefault(r["sym"], []).append(r["chg"])
            lines.append(f"Average daily move by phase, {days[0]['d']} to {days[-1]['d']}:")
            short = dict(zip(PHASES8, ("New", "Wax cres", "1st qtr", "Wax gib", "Full", "Wane gib", "Last qtr",
                                       "Wane cres")))
            rows = ["Phase          BTC     ETH     SOL  days"]
            for ph in PHASES8:
                cells = []
                for sym in MOMO_SYMBOLS:
                    xs = by.get(ph, {}).get(sym, [])
                    cells.append(f"{sum(xs) / len(xs):+6.2%}" if xs else "    - ")
                n = len(by.get(ph, {}).get("BTC-USD", []))
                rows.append(f"{PHASE_EMOJI[ph]} {short[ph]:<10}" + "  ".join(cells) + f"  {n:>4}")
            lines.append("<pre>" + "\n".join(rows) + "</pre>")
        else:
            lines.append("No daily moves logged yet (they start with the desk's next daily run).")
        for label, ps in (("Desk paper trades", self.momo_state()["closed"]),
                          ("Your real trades", self.real_state()["closed"])):
            grp = {}
            for p in ps:
                ph = (p.get("astro") or {}).get("moon_phase")
                if ph:
                    grp.setdefault(ph, []).append(p["ret"])
            if grp:
                lines.append(f"{label} by moon phase at the buy: " + " · ".join(
                    f"{PHASE_EMOJI[ph]} {len(grp[ph])} avg {sum(grp[ph]) / len(grp[ph]):+.1%}" for ph in PHASES8 if ph in grp))
        lines.append("Whale paper copies by phase: /astro. <i>About 37 days per phase a year, so this is noise "
                     "for a long time.</i>")
        return "\n".join(lines)

    def holidays_text(self):
        sw = self.swing_state()
        days = sw["days"]
        if not days:
            return "🎄 No price history logged yet. It starts with the desk's next daily run."
        pct, win = self.cfg["swing_pct"], self.cfg["holiday_window"]
        lines = [f"🎄 <b>Holiday swings</b> ({days[0]['d']} to {days[-1]['d']}; holiday window = {win} days either side; "
                 f"big = {pct:g}%+ in a day)"]
        for sym in MOMO_SYMBOLS:
            rows = [r for r in days if r["sym"] == sym]
            hol = [r for r in rows if r["hol"]]
            rest = [r for r in rows if not r["hol"]]
            if not rows:
                continue
            f = lambda rs: (f"{len(rs)} days · avg move {sum(abs(r['chg']) for r in rs) / len(rs):.1%} · "
                            f"big {sum(r['big'] for r in rs)} ({sum(r['big'] for r in rs) / len(rs):.0%}) · "
                            f"net {sum(r['chg'] for r in rs):+.1%}") if rs else "no days"
            lines.append(f"<b>{sym.split('-')[0]}</b> holiday windows: {f(hol)}\n   other days: {f(rest)}")
        big = [r for r in days if r["hol"] and r["big"]][-8:]
        if big:
            lines.append("Latest big holiday swings:")
            lines += [f"  {r['d']} {r['sym'].split('-')[0]} {r['chg']:+.1%} ({holiday_label(r['hol'], r['off'])})"
                      for r in big]
        cl = self.momo_state()["closed"]
        for label, ps in (("in holiday windows", [p for p in cl if (p.get("astro") or {}).get("holiday")]),
                          ("other days", [p for p in cl if not (p.get("astro") or {}).get("holiday")])):
            if ps:
                lines.append(f"Desk paper trades bought {label}: {len(ps)} · avg {sum(p['ret'] for p in ps) / len(ps):+.2%}")
        rc = self.real_state()["closed"]
        rh = [c for c in rc if c.get("holiday")]
        if rc:
            lines.append(f"Your real trades in holiday windows: {len(rh)} of {len(rc)}")
        lines.append("<i>A year has about 11 holidays, so this needs years of data before it means anything. "
                     "The 10-year history check is the faster test.</i>")
        return "\n".join(lines)

    # ---------- real-money log (Vic trades himself; the bot only records) ----------
    def real_state(self):
        rs = self.state.setdefault("real", {})
        rs.setdefault("open", None)
        rs.setdefault("closed", [])
        rs.setdefault("counter", 0)
        return rs

    def real_follow_key(self):
        try:
            sym, setup, hold = (self.cfg.get("real_follow") or "").split("|")
            return (sym, setup, int(hold)) if setup in MOMO_NAMES else None
        except ValueError:
            return None

    def _paper_by_id(self, pid):
        mo = self.momo_state()
        for p in mo["closed"] + mo["open"]:
            if p["id"] == pid:
                return p
        return None

    def real_cmd(self, args):
        rs = self.real_state()
        fk = self.real_follow_key()
        coin = fk[0].split("-")[0] if fk else "SOL"
        sub = args[0].lower() if args else ""
        nums = []
        for a in args[1:]:
            try:
                nums.append(float(a.replace("$", "").replace(",", "")))
            except ValueError:
                pass
        if sub == "buy":
            if rs["open"]:
                return (f"You already have a real {coin} trade open. Log the sale first: "
                        f"/real sell &lt;{coin} sold&gt; &lt;$ received&gt; (or /real undo).")
            if len(nums) < 2 or min(nums[:2]) <= 0:
                return f"Usage: /real buy &lt;$ spent&gt; &lt;{coin} received&gt;\nExample: /real buy 20 0.1093"
            usd, qty = nums[0], nums[1]
            paper = None
            if fk:
                cands = [p for p in self.momo_state()["open"] if (p["sym"], p["setup"], p["hold"]) == fk
                         and p["entry"] is not None]
                paper = max(cands, key=lambda p: p["id"]) if cands else None
            rs["counter"] += 1
            now = time.time()
            hf = _holiday_fields(now, self.cfg["astro_tz"])
            try:
                astro = astro_tags(now, self.cfg["astro_lat"], self.cfg["astro_lon"], self.cfg["astro_tz"])
            except Exception:                  # tags are a bonus; never block logging a real trade
                astro = {"moon_phase": moon_phase_of(now)}
            rs["open"] = {"id": rs["counter"], "coin": coin, "usd_in": usd, "qty": qty, "opened": now,
                          "paper_id": paper["id"] if paper else None, **hf, "astro": astro}
            msg = f"📝 Logged real buy: ${usd:,.2f} for {qty:g} {coin} (${usd / qty:,.2f} each, fees included)."
            if paper:
                msg += f"\nThe paper trade bought at ${paper['entry']:,.2f}: you paid {usd / qty / paper['entry'] - 1:+.2%} vs paper."
            else:
                msg += "\nNo matching paper trade is open right now, so this one has no paper twin to compare with."
            return msg + f"\nWhen you sell: /real sell &lt;{coin} sold&gt; &lt;$ received&gt;"
        if sub == "sell":
            o = rs["open"]
            if not o:
                return "No real trade is open. Log a buy first: /real buy &lt;$ spent&gt; &lt;coins received&gt;"
            if len(nums) < 2 or min(nums[:2]) <= 0:
                return f"Usage: /real sell &lt;{o['coin']} sold&gt; &lt;$ received&gt;\nExample: /real sell 0.1093 20.41"
            qty, usd = nums[0], nums[1]
            cost = o["usd_in"] * min(1.0, qty / o["qty"])     # dust left behind isn't counted as sold
            c = dict(o, qty_out=qty, usd_out=usd, cost=cost, closed=time.time(), ret=usd / cost - 1, pnl=usd - cost)
            rs["closed"].append(c)
            rs["open"] = None
            msg = (f"{'✅' if c['pnl'] >= 0 else '🔻'} Logged real sale: {qty:g} {o['coin']} for ${usd:,.2f} · "
                   f"<b>{c['ret']:+.2%}</b> ({usd_signed(c['pnl'])}), fees included.")
            p = self._paper_by_id(o["paper_id"]) if o.get("paper_id") else None
            if p and p.get("ret") is not None:
                msg += f"\nSame trade on paper: {p['ret']:+.2%}. Gap {c['ret'] - p['ret']:+.2%} (real fees and timing)."
            return msg + "\n" + self.real_record_line()
        if sub == "undo":
            if rs["open"]:
                rs["open"] = None
                return "Removed the last real buy. Log it again if needed."
            if rs["closed"]:
                c = rs["closed"].pop()
                rs["open"] = {k: c.get(k) for k in ("id", "coin", "usd_in", "qty", "opened", "paper_id", "holiday",
                                                     "holiday_day", "astro")}
                return "Removed the last real sale; the buy is open again."
            return "Nothing to undo."
        return self.real_text()

    def real_record_line(self):
        cl = self.real_state()["closed"]
        if not cl:
            return "Real record: no finished trades yet."
        wins = sum(1 for c in cl if c["pnl"] >= 0)
        return (f"Real record: {len(cl)} trade{'' if len(cl) == 1 else 's'} · {wins} won · "
                f"total {usd_signed(sum(c['pnl'] for c in cl))} on ${sum(c['cost'] for c in cl):,.2f} traded")

    def real_text(self):
        rs = self.real_state()
        fk = self.real_follow_key()
        lines = ["💵 <b>Real money log</b> (you trade in your own wallet; the bot only records)"]
        lines.append(f"Following: {fk[0].split('-')[0]} · {MOMO_NAMES[fk[1]]}, {fk[2]} days" if fk
                     else "Not following a desk record.")
        o = rs["open"]
        if o:
            now = self.momo_state().get("now", {}).get(f"{o['coin']}-USD")
            val = f" · worth about ${o['qty'] * now:,.2f} at the last close" if now else ""
            lines.append(f"Open: ${o['usd_in']:,.2f} for {o['qty']:g} {o['coin']} "
                         f"(${o['usd_in'] / o['qty']:,.2f} each){val}")
        lines.append(self.real_record_line())
        pairs = []
        for c in rs["closed"][-10:]:
            p = self._paper_by_id(c["paper_id"]) if c.get("paper_id") else None
            pr = p.get("ret") if p else None
            if pr is not None:
                pairs.append((c["ret"], pr))
            zone = ZoneInfo(self.cfg["astro_tz"]) if ZoneInfo else timezone.utc
            day = datetime.fromtimestamp(c["opened"], zone).strftime("%b %d")
            hol = holiday_label(c.get("holiday"), c.get("holiday_day"))
            ph = (c.get("astro") or {}).get("moon_phase")
            lines.append(f"  {day}: real {c['ret']:+.2%}" + (f" · paper {pr:+.2%}" if pr is not None else "")
                         + (f" · {PHASE_EMOJI.get(ph, '')} {ph}" if ph else "") + (f" · 🎄 {hol}" if hol else ""))
        if pairs:
            gap = sum(r - q for r, q in pairs) / len(pairs)
            lines.append(f"Real minus paper on the same trades: {gap:+.2%} a trade on average (fees and timing).")
        lines.append("Log: /real buy &lt;$ spent&gt; &lt;coins received&gt; · /real sell &lt;coins sold&gt; "
                     "&lt;$ received&gt; · /real undo\n<i>Not financial advice.</i>")
        return "\n".join(lines)

    # ---------- watching wallets ----------
    def poll_wallet(self, w):
        if not w.get("last_sig"):
            newest = self.rpc.signatures(w["address"], limit=1)
            w["last_sig"] = newest[0]["signature"] if newest else None
            return
        new = self.rpc.signatures(w["address"], until=w["last_sig"], limit=100)
        if not new:
            return
        w["last_sig"] = new[0]["signature"]
        ok = [s for s in reversed(new) if s.get("err") is None]
        cap = int(self.cfg["max_new_tx_per_poll"])
        if len(ok) > cap:
            self.tg.send(f"⚡ {esc(w['label'])} made {len(ok)} transactions in {self.cfg['poll_seconds']} s. "
                         f"That's bot-speed trading no copier can follow. Checking only the latest {cap}.")
            ok = ok[-cap:]
        for s in ok:
            tx = self.rpc.tx(s["signature"])
            for t in classify(wallet_deltas(tx, w["address"]), usd_sol=sol_usd_at):
                if t["kind"] == "buy":
                    self.on_buy(w, t)
                elif t["kind"] == "sell":
                    self.on_sell(w, t)

    def tags(self, ts=None):
        t = astro_tags(ts or time.time(), self.cfg["astro_lat"], self.cfg["astro_lon"], self.cfg["astro_tz"])
        m = btc_mood()
        t["btc_mood"] = m["btc_mood"] if m else ""
        return t

    def record(self, label):
        cl = [p for p in self.state["closed"] if p["label"] == label]
        if not cl:
            return "no paper history yet"
        wins = sum(1 for p in cl if p["pnl"] > 0)
        return f"paper record {wins}/{len(cl)} wins, {sum(p['pnl'] for p in cl):+.3f} SOL"

    def on_buy(self, w, t):
        info = dex_info([t["mint"]], max_age=15).get(t["mint"])
        solusd = sol_usd()
        sym = info["symbol"] if info else short(t["mint"])
        age = (time.time() - info["created"]) if info and info.get("created") else None
        flags = []
        if not info or (info.get("liq") or 0) < self.cfg["min_liquidity_usd"]:
            flags.append(f"low liquidity ({fmt_usd(info.get('liq') if info else None)})")
        if age is not None and age < 600:
            flags.append(f"brand-new token ({fmt_age(age)} old)")
        if info and info.get("created") and t["time"] - info["created"] <= 60:
            flags.append("launch snipe: bought within 60 s of launch, so you can't get that price")
        tg = self.tags(t["time"])
        lines = [f"🐋 <b>{esc(w['label'])}</b> bought <b>${esc(sym)}</b> · {t['sol']:.2f} SOL"
                 + (f" (≈${t['sol'] * solusd:,.0f})" if solusd else ""),
                 f"{esc(info['name']) if info else 'Unknown token'} · MC {fmt_usd(info.get('fdv') if info else None)} · "
                 f"liq {fmt_usd(info.get('liq') if info else None)} · age {fmt_age(age)}",
                 f"<i>{self.record(w['label'])}</i>",
                 f"🔮 {tg['moon_phase']} · Moon in {tg['moon_sign']} · {tg['hour_ruler']} hour"
                 + (f" · Moon–Mars {tg['moon_mars']}" if tg["moon_mars"] else "")]
        if tg.get("btc_mood"):
            lines.append(("📈 " if tg["btc_mood"] == "up" else "📉 ") + mood_label(tg["btc_mood"]))
        if flags:
            lines.append("⚠️ " + "; ".join(flags))
        self.state["counter"] += 1
        pid = str(self.state["counter"])
        self.state["pending"][pid] = {"wallet": w["address"], "label": w["label"], "mint": t["mint"], "symbol": sym,
                                      "whale_sol": t["sol"], "whale_tokens": t["tokens"], "time": t["time"],
                                      "sig": t["sig"]}
        if len(self.state["pending"]) > 300:
            for k in list(self.state["pending"])[:-300]:
                del self.state["pending"][k]
        caip = urllib.parse.quote(f"solana:101/address:{t['mint']}", safe="")
        info_links = [{"text": "📈 Chart", "url": (info or {}).get("url") or f"https://dexscreener.com/solana/{t['mint']}"},
                      {"text": "🧾 Whale's tx", "url": f"https://solscan.io/tx/{t['sig']}"}]
        trade_links = [{"text": "👻 Swap in Phantom", "url": f"https://phantom.app/ul/v1/swap/?buy={caip}&sell="},
                       {"text": "🪐 Jupiter", "url": f"https://jup.ag/swap/SOL-{t['mint']}"}]
        if self.cfg["auto_paper"]:
            msg = self.paper_open(pid)
            lines.append(msg)
            buttons = [[{"text": "↩️ Undo paper copy", "callback_data": f"U|{pid}"}], info_links, trade_links]
        else:
            buttons = [[{"text": f"📝 Paper copy {self.cfg['paper_size_sol']:g} SOL", "callback_data": f"P|{pid}"},
                        {"text": "🙈 Skip", "callback_data": f"S|{pid}"}], info_links, trade_links]
        self.tg.send("\n".join(lines), buttons)

    def paper_open(self, pid):
        pend = self.state["pending"].get(pid)
        if not pend:
            return "That alert is too old to copy."
        if any(p["pid"] == pid for p in self.state["open"]):
            return "Already paper-copied."
        info = dex_info([pend["mint"]], max_age=5).get(pend["mint"])
        px = price_in_sol(info, sol_usd())
        if not px:
            return "⚠️ No live price for this token, so it can't be paper-copied (often a sign of no real liquidity)."
        size, fee, prio = self.cfg["paper_size_sol"], self.cfg["bot_fee_pct"] / 100, self.cfg["priority_fee_sol"]
        tokens = (size * (1 - fee) - prio) / px
        whale_px = pend["whale_sol"] / pend["whale_tokens"] if pend["whale_tokens"] else None
        # Conservative fill: you buy after the whale, so you can't pay less than the whale's own price
        # (DexScreener's "last price" can lag the whale's buy and look cheaper than it really was).
        cons_px = max(px, whale_px) if whale_px else px
        now = time.time()
        pos = {"pid": pid, "wallet": pend["wallet"], "label": pend["label"], "mint": pend["mint"],
               "symbol": pend["symbol"], "size": size, "tokens": tokens, "tokens_start": tokens, "entry": px,
               "whale_entry": whale_px, "opened": now, "delay_s": now - pend["time"], "proceeds": 0.0,
               "whale_exit_value": 0.0, "whale_frac_sold": 0.0, "astro": self.tags(pend["time"]),
               "entry_cons": cons_px, "tokens_cons": (size * (1 - fee) - prio) / cons_px, "proceeds_cons": 0.0}
        self.state["open"].append(pos)
        if self.cfg.get("own_exits", True):
            # Same buy, our own exit rules instead of the whale's sells (conservative entry, like /pnl)
            for rule in EXIT_RULES:
                self.state["twins"].append({"pid": pid, "rule": rule, "wallet": pend["wallet"], "label": pend["label"],
                                            "mint": pend["mint"], "symbol": pend["symbol"], "size": size,
                                            "entry": cons_px, "peak": cons_px, "opened": now, "astro": pos["astro"],
                                            "tokens": (size * (1 - fee) - prio) / cons_px})
        gap = f" · {px / whale_px - 1:+.1%} vs whale's price" if whale_px else ""
        return f"📝 Paper-copied {size:g} SOL at {px:.3g} SOL/token, {pos['delay_s']:.0f} s after the whale{gap}"

    def on_sell(self, w, t):
        frac = min(1.0, t["tokens"] / t["pre"]) if t.get("pre") else 1.0
        mine = [p for p in self.state["open"] if p["wallet"] == w["address"] and p["mint"] == t["mint"]]
        whale_px = t["sol"] / t["tokens"] if t["tokens"] else None
        if not mine:
            if self.cfg["notify_sells"]:
                info = dex_info([t["mint"]], max_age=30).get(t["mint"])
                sym = info["symbol"] if info else short(t["mint"])
                self.tg.send(f"💸 {esc(w['label'])} sold {frac:.0%} of ${esc(sym)} for {t['sol']:.2f} SOL (no paper position)")
            return
        info = dex_info([t["mint"]], max_age=5).get(t["mint"])
        px = price_in_sol(info, sol_usd()) or (whale_px * 0.95 if whale_px else 0.0)
        fee, prio = self.cfg["bot_fee_pct"] / 100, self.cfg["priority_fee_sol"]
        for p in mine:
            q = p["tokens"] * frac
            p["tokens"] -= q
            got = q * px * (1 - fee) - prio
            p["proceeds"] += got
            if "tokens_cons" in p:
                # Conservative fill: you sell after the whale, so you can't get more than the whale's own price.
                cons_px = min(px, whale_px) if whale_px else px
                p["proceeds_cons"] += q * (p["tokens_cons"] / p["tokens_start"]) * cons_px * (1 - fee) - prio
            if whale_px and p.get("whale_entry"):
                p["whale_exit_value"] += (1 - p["whale_frac_sold"]) * frac * whale_px / p["whale_entry"]
                p["whale_frac_sold"] += (1 - p["whale_frac_sold"]) * frac
            done = p["tokens"] <= 0.01 * p["tokens_start"]
            if done:
                p["pnl"] = p["proceeds"] - p["size"]
                p["closed"] = time.time()
                p["whale_ret"] = (p["whale_exit_value"] / p["whale_frac_sold"] - 1) if p["whale_frac_sold"] else None
                if "proceeds_cons" in p:
                    p["pnl_cons"] = p["proceeds_cons"] - p["size"]
                self.state["open"].remove(p)
                self.state["closed"].append(p)
                wr = f" · whale made {p['whale_ret']:+.0%}" if p.get("whale_ret") is not None else ""
                icon = "✅" if p["pnl"] > 0 else "🔻"
                self.tg.send(f"{icon} {esc(p['label'])} sold ${esc(p['symbol'])}. Paper copy closed: "
                             f"<b>{p['pnl']:+.3f} SOL ({p['pnl'] / p['size']:+.0%})</b> · conservative {cons_pnl(p, self.cfg):+.3f} SOL{wr} · held {fmt_age(p['closed'] - p['opened'])}")
            else:
                self.tg.send(f"💸 {esc(p['label'])} sold {frac:.0%} of ${esc(p['symbol'])}. Paper copy sold the same share for {got:.3f} SOL")

    def check_twins(self, now=None):
        """Live paper twins: sell by our own exit rules using the current price. No liquidity → can't sell;
        at the rule's time limit a token with no tradable price counts as worth 0."""
        now = now or time.time()
        tw = self.state["twins"]
        if not tw:
            return
        info = dex_info(list({t["mint"] for t in tw}), max_age=30)
        solusd = sol_usd()
        fee, prio = self.cfg["bot_fee_pct"] / 100, self.cfg["priority_fee_sol"]
        for t in list(tw):
            inf = info.get(t["mint"])
            px = price_in_sol(inf, solusd) if inf and (inf.get("liq") or 0) >= 1000 else None
            age = now - t["opened"]
            if px is None:
                if age < EXIT_RULES[t["rule"]]["max_hold"]:
                    continue
                sell, fill, why = True, 0.0, "no price"
            else:
                t["peak"] = max(t["peak"], px)
                sell, fill, why = exit_decision(t["rule"], t["entry"], t["peak"], px, age)
            if sell:
                t.update(exit=fill, why=why, closed=now, pnl=t["tokens"] * fill * (1 - fee) - prio - t["size"])
                tw.remove(t)
                self.state["twins_closed"].append(t)

    def exit_styles_text(self):
        """Compare exit styles on the same buys: only buys closed under all of them."""
        closed = {}
        for t in self.state["twins_closed"]:
            closed.setdefault(t["pid"], {})[t["rule"]] = t
        mirror = {p["pid"]: p for p in self.state["closed"]}
        both = [pid for pid, d in closed.items() if pid in mirror and all(k in d for k in EXIT_RULES)]
        running = len({t["pid"] for t in self.state["twins"]})
        if not both:
            return (f"\n<b>Exit styles</b>: no buy closed under all three yet"
                    + (f" ({running} still running)." if running else ". Twins start with copies made after Dec 14."))
        lines = [f"\n<b>Exit styles</b> (same {len(both)} buys, conservative prices)"]
        styles = [("Mirror the whale", lambda pid: cons_pnl(mirror[pid], self.cfg))] + \
                 [(EXIT_RULES[k]["name"], lambda pid, k=k: closed[pid][k]["pnl"]) for k in EXIT_RULES]
        for name, f in styles:
            vals = [f(pid) for pid in both]
            lines.append(f"• {name}: {sum(1 for v in vals if v > 0)}/{len(vals)} wins · <b>{sum(vals):+.3f} SOL</b>")
        by = {}
        for pid in both:
            by.setdefault(mirror[pid]["label"], []).append(pid)
        if len(by) > 1:
            for label, pids in sorted(by.items()):
                lines.append(f"   ↳ {esc(label)} ({len(pids)}): " + " · ".join(
                    f"{sum(f(pid) for pid in pids):+.2f}" for _, f in styles) + " SOL")
        if running:
            lines.append(f"<i>{running} buys still running under at least one style.</i>")
        return "\n".join(lines)

    # ---------- Telegram input ----------
    def handle_update(self, u):
        if "callback_query" in u:
            cq = u["callback_query"]
            chat = str(((cq.get("message") or {}).get("chat") or {}).get("id"))
            if chat != self.tg.chat:
                return
            kind, _, pid = (cq.get("data") or "").partition("|")
            if kind == "P":
                text = self.paper_open(pid)
            elif kind == "U":
                before = len(self.state["open"])
                self.state["open"] = [p for p in self.state["open"] if p["pid"] != pid]
                self.state["twins"] = [t for t in self.state["twins"] if t["pid"] != pid]
                text = "Paper copy removed." if len(self.state["open"]) < before else "Nothing to undo (already closed?)."
            else:
                text = "Skipped."
            self.tg.answer(cq["id"], text)
            self.tg.clear_buttons(chat, (cq.get("message") or {}).get("message_id"))
            if kind in ("P", "U"):
                self.tg.send(text)
            self.save()
            return
        msg = u.get("message") or {}
        chat = str((msg.get("chat") or {}).get("id"))
        text = (msg.get("text") or "").strip()
        if chat != self.tg.chat:
            return
        if not text.startswith("/"):
            return
        cmd, *args = text.split()
        cmd = cmd.split("@")[0].lower()
        reply = self.command(cmd, args)
        if reply:
            self.tg.send(reply)
        self.save()

    def command(self, cmd, args):
        cfg = self.cfg
        if cmd in ("/start", "/help"):
            return HELP.format(auto="on" if cfg["auto_paper"] else "off", size=cfg["paper_size_sol"])
        if cmd == "/add":
            if not args or not (32 <= len(args[0]) <= 44):
                return "Usage: /add &lt;wallet address&gt; &lt;name&gt;"
            if self.wallet(args[0]):
                return "Already watching that wallet."
            label = " ".join(args[1:]) or short(args[0])
            self.state["wallets"].append({"address": args[0], "label": label, "last_sig": None})
            return (f"👀 Watching <b>{esc(label)}</b> ({short(args[0])}). New trades from now on will alert here.\n"
                    f"Tip: run /check {args[0]} to see if it's actually copyable.")
        if cmd == "/remove":
            w = self.wallet(" ".join(args)) if args else None
            if not w:
                return "Not found. /wallets shows the list."
            self.state["wallets"].remove(w)
            return f"Stopped watching {esc(w['label'])}."
        if cmd == "/wallets":
            if not self.state["wallets"]:
                return "No wallets yet. /add &lt;wallet&gt; &lt;name&gt;"
            return "\n".join(f"• <b>{esc(w['label'])}</b> <code>{w['address']}</code> · {self.record(w['label'])}"
                             for w in self.state["wallets"])
        if cmd == "/open":
            return self.open_text()
        if cmd == "/pnl":
            return self.pnl_text()
        if cmd == "/astro":
            return self.astro_text()
        if cmd == "/auto":
            if args and args[0].lower() in ("on", "off"):
                cfg["auto_paper"] = args[0].lower() == "on"
            return f"Auto paper-copy is {'on' if cfg['auto_paper'] else 'off'}."
        if cmd == "/sells":
            if args and args[0].lower() in ("on", "off"):
                cfg["notify_sells"] = args[0].lower() == "on"
            return f"Sell alerts are {'on' if cfg['notify_sells'] else 'off'}."
        if cmd == "/size":
            try:
                v = float(args[0])
                if not 0 < v <= 1000:
                    raise ValueError
                cfg["paper_size_sol"] = v
            except (IndexError, ValueError):
                return "Usage: /size 0.5"
            return f"Paper size set to {v:g} SOL."
        if cmd == "/pause":
            self.state["paused"] = True
            return "⏸ Paused. /resume to continue."
        if cmd == "/resume":
            self.state["paused"] = False
            for w in self.state["wallets"]:
                w["last_sig"] = None   # skip what happened while paused
            return "▶️ Watching again (trades made while paused are skipped)."
        if cmd == "/trend":
            try:
                snap = trend_snapshot(cfg["trend_days"])
            except HTTPFail as e:
                return f"Couldn't reach Coinbase for prices: {e}"
            if not snap:
                return "Not enough price data yet."
            state = "HOLD" if snap["hold"] else "CASH"
            return (f"📊 <b>Trend signal</b> ({snap['date']} close): <b>{state}</b> for BTC and SOL\n"
                    f"BTC ${snap['btc']:,.0f} vs {cfg['trend_days']}-day avg ${snap['avg']:,.0f} · SOL ${snap['sol']:,.2f}\n"
                    + self.trend_record_line() + f"\nDaily post at {cfg['trend_hour']}:00 ({cfg['astro_tz']}).")
        if cmd == "/real":
            return self.real_cmd(args)
        if cmd == "/holidays":
            return self.holidays_text()
        if cmd == "/moon":
            return self.moon_text()
        if cmd == "/momo":
            if args and args[0].lower() == "csv":
                if not self.momo_state()["closed"]:
                    return "No finished momentum trades yet."
                self.tg.send_file(export_momo_csv(self.state), "Momentum paper trades")
                return "Sent the momentum paper file."
            return self.momo_text()
        if cmd == "/check":
            if not args:
                return "Usage: /check &lt;wallet&gt; [days]"
            if self.busy_check:
                return "A check is already running; I'll post it when done."
            days = int(args[1]) if len(args) > 1 and args[1].isdigit() else 30
            threading.Thread(target=self._check_thread, args=(args[0], days), daemon=True).start()
            return f"🔎 Checking {short(args[0])} over {days} days… this can take a few minutes."
        return "Unknown command. /help"

    def _check_thread(self, wallet, days):
        self.busy_check = True
        try:
            rpc = RPC(self.rpc.url, self.rpc.gap)
            r = audit(rpc, wallet, days=days, size=self.cfg["paper_size_sol"], fee_pct=self.cfg["bot_fee_pct"],
                      prio=self.cfg["priority_fee_sol"], log=self.log)
            self.tg.send(report_text(r))
            path = save_report_csv(r)
            self.tg.send_file(path, "Per-token details")
        except Exception as e:
            self.tg.send(f"Check failed: {esc(e)}")
        finally:
            self.busy_check = False

    def open_text(self):
        if not self.state["open"]:
            return "No open paper positions."
        info = dex_info([p["mint"] for p in self.state["open"]], max_age=20)
        solusd = sol_usd()
        lines, tot = ["<b>Open paper positions</b>"], 0.0
        for p in self.state["open"]:
            px = price_in_sol(info.get(p["mint"]), solusd) or 0.0
            val = p["tokens"] * px + p["proceeds"]
            pnl = val - p["size"]
            tot += pnl
            lines.append(f"• ${esc(p['symbol'])} ({esc(p['label'])}) {pnl:+.3f} SOL ({pnl / p['size']:+.0%}) · "
                         f"{fmt_age(time.time() - p['opened'])}")
        lines.append(f"Total open: <b>{tot:+.3f} SOL</b>")
        return "\n".join(lines)

    def pnl_text(self):
        cl = self.state["closed"]
        if not cl:
            return "No closed paper trades yet."
        lines = ["<b>Paper results</b> (closed trades)"]
        by = {}
        for p in cl:
            by.setdefault(p["label"], []).append(p)
        for label, ps in sorted(by.items(), key=lambda kv: -sum(p["pnl"] for p in kv[1])):
            wins = sum(1 for p in ps if p["pnl"] > 0)
            wr = [p["whale_ret"] for p in ps if p.get("whale_ret") is not None]
            whale = f" · whale avg {sum(wr) / len(wr):+.0%}" if wr else ""
            mine = sum(p["pnl"] / p["size"] for p in ps) / len(ps)
            lines.append(f"• <b>{esc(label)}</b>: {wins}/{len(ps)} wins · {sum(p['pnl'] for p in ps):+.3f} SOL · "
                         f"your avg {mine:+.0%}{whale}")
            cs = [cons_pnl(p, self.cfg) for p in ps]
            cw = sum(1 for c in cs if c > 0)
            lines.append(f"   ↳ conservative: {cw}/{len(ps)} wins ({cw / len(ps):.0%}) · {sum(cs):+.3f} SOL · "
                         f"avg {sum(c / p['size'] for c, p in zip(cs, ps)) / len(ps):+.0%}")
        tot = sum(p["pnl"] for p in cl)
        wins = sum(1 for p in cl if p["pnl"] > 0)
        lines.append(f"\nAll: {wins}/{len(cl)} wins ({wins / len(cl):.0%}) · <b>{tot:+.3f} SOL</b>")
        cs = [cons_pnl(p, self.cfg) for p in cl]
        cw = sum(1 for c in cs if c > 0)
        lines.append(f"Conservative: {cw}/{len(cl)} wins ({cw / len(cl):.0%}) · <b>{sum(cs):+.3f} SOL</b>")
        mood = {}
        for p in cl:
            mood.setdefault((p.get("astro") or {}).get("btc_mood") or "unknown", []).append(p)
        if set(mood) != {"unknown"}:
            lines.append("\n<b>By Bitcoin mood</b> (conservative)")
            for m in ("up", "down", "unknown"):
                ps = mood.get(m)
                if not ps:
                    continue
                cs = [cons_pnl(p, self.cfg) for p in ps]
                lines.append(f"• {mood_label(m)}: {len(ps)} trades · {sum(1 for c in cs if c > 0) / len(ps):.0%} wins · "
                             f"{sum(cs):+.3f} SOL")
        lines.append("<i>Judge go-live on the conservative line: it never lets your paper copy buy cheaper or sell "
                     "higher than the whale did.</i>")
        if any("pnl_cons" not in p for p in cl):
            lines.append("<i>Trades closed before Dec 7 use an estimated conservative number.</i>")
        if len(cl) < 30:
            lines.append(f"<i>{len(cl)} trades is too few to judge. Aim for 30+ per whale.</i>")
        if self.cfg.get("own_exits", True):
            lines.append(self.exit_styles_text())
        return "\n".join(lines)

    def astro_text(self):
        cl = self.state["closed"]
        if not cl:
            return "No closed paper trades yet."
        lines = ["<b>Paper results by sky conditions</b> (closed trades, conservative P&L)"]
        for key, title in (("moon_phase", "Moon phase"), ("hour_ruler", "Planetary hour"),
                           ("moon_mars", "Moon–Mars"), ("moon_jupiter", "Moon–Jupiter"), ("btc_mood", "Bitcoin mood"),
                           ("holiday", "Holiday window")):
            groups = {}
            for p in cl:
                v = (p.get("astro") or {}).get(key) or "none"
                groups.setdefault(v, []).append(p)
            lines.append(f"\n<b>{title}</b>")
            for v, ps in sorted(groups.items(), key=lambda kv: -len(kv[1])):
                cs = [cons_pnl(p, self.cfg) for p in ps]
                wins = sum(1 for c in cs if c > 0)
                lines.append(f"• {esc(v)}: {len(ps)} trades · {wins / len(ps):.0%} wins · {sum(cs):+.3f} SOL")
        lines.append("\n<i>Groups under 20 trades are mostly noise. Treat this as a list of ideas to test, not results.</i>")
        return "\n".join(lines)


# ======================================================================================
# CLI
# ======================================================================================
def main(argv=None):
    ap = argparse.ArgumentParser(description="Solana whale checker + Telegram paper-copy bot (paper only).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="audit a wallet + copy simulation")
    c.add_argument("wallet")
    c.add_argument("--days", type=int, default=30)
    c.add_argument("--max-tx", type=int, default=3000)
    c.add_argument("--delays", default="5,30,60")
    c.add_argument("--size", type=float, default=0.5)
    c.add_argument("--fee", type=float, default=1.0, help="bot fee %% each way")
    c.add_argument("--positions", type=int, default=100, help="most recent positions to simulate")
    c.add_argument("--telegram", action="store_true", help="also post the report to Telegram")
    sub.add_parser("run", help="start the Telegram bot")
    sub.add_parser("chatid", help="show the chat ID of whoever messaged your bot")
    sub.add_parser("export", help="write closed paper trades (and own-exit twins) to whale_reports/*_<date>.csv")
    a = ap.parse_args(argv)
    if a.cmd == "export":
        st = Bot._load_file(STATE_FILE)
        cfg = dict(DEFAULTS)
        cfg.update(st.get("settings", {}))
        print(export_paper_csv(st, cfg))
        print(export_twins_csv(st))
        print(export_momo_csv(st))
        return
    rpc_url = os.environ.get("SOLANA_RPC_URL")
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if a.cmd == "chatid":
        tg = TG(token)
        ups = tg.api("getUpdates", {"timeout": 0})
        chats = {str((u.get("message") or {}).get("chat", {}).get("id")): (u.get("message") or {}).get("chat", {}).get("first_name", "")
                 for u in ups if u.get("message")}
        if not chats:
            print("No messages yet. Send any message to your bot in Telegram, then run this again.")
        for cid, name in chats.items():
            print(f"TELEGRAM_CHAT_ID={cid}   ({name})")
        return
    rpc = RPC(rpc_url)
    if a.cmd == "check":
        delays = tuple(int(x) for x in a.delays.split(",") if x.strip())
        r = audit(rpc, a.wallet, days=a.days, max_tx=a.max_tx, delays=delays, size=a.size, fee_pct=a.fee,
                  max_positions=a.positions)
        print()
        print(report_text(r, html_mode=False))
        path = save_report_csv(r)
        print(f"\nPer-token details: {path}")
        if a.telegram:
            tg = TG(token, chat)
            tg.send(report_text(r))
            tg.send_file(path, "Per-token details")
        return
    if a.cmd == "run":
        if not chat:
            raise SystemExit("Set TELEGRAM_CHAT_ID first (run: python3 whalebot_20261120.py chatid).")
        Bot(rpc, TG(token, chat)).run()


if __name__ == "__main__":
    main()
