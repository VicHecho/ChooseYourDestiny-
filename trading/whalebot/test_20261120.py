import csv, os, sys, json, time, math, importlib, tempfile, subprocess
import mock_20261120 as M

S, srv, BASE = M.start()
os.environ["WHALEBOT_TG_BASE"] = BASE + "/tg"
os.environ["WHALEBOT_DEX_BASE"] = BASE + "/dex"
os.environ["WHALEBOT_CB_BASE"] = BASE + "/cb"
tmp = tempfile.mkdtemp()
os.environ["WHALEBOT_REPORTS"] = os.path.join(tmp, "reports")
W = importlib.import_module("whalebot_20261120")

WSOL, USDC = W.WSOL, W.USDC
WHALE = "WHALE1111111111111111111111111111111111111"
TR = [f"TRADER{i:02d}11111111111111111111111111111111"[:43] for i in range(12)]
A = "AAAAmint11111111111111111111111111111111pump"
B = "BBBBmint11111111111111111111111111111111pump"
Cm = "CCCCmint11111111111111111111111111111111pump"
D = "DDDDmint11111111111111111111111111111111pump"
E = "EEEEmint11111111111111111111111111111111pump"
DEV = "DEVWALLET111111111111111111111111111111111"
ok = 0


def check(cond, msg):
    global ok
    if not cond:
        raise AssertionError(msg)
    ok += 1


# ---------------- Part A: parsing ----------------
ch = M.Chain()
s1 = ch.swap(1000, WHALE, A, "buy", 10000, 1e-5)          # pays 0.1 SOL
d = W.wallet_deltas(ch.by_sig[s1], WHALE)
t = W.classify(d)
check(t[0]["kind"] == "buy" and abs(t[0]["sol"] - (0.1 + 5000 / 1e9)) < 1e-9 and abs(t[0]["tokens"] - 10000) < 1e-9, f"buy parse {t}")
s2 = ch.swap(1100, WHALE, A, "sell", 4000, 2e-5)
t = W.classify(W.wallet_deltas(ch.by_sig[s2], WHALE))
check(t[0]["kind"] == "sell" and abs(t[0]["pre"] - 10000) < 1e-9 and abs(t[0]["post"] - 6000) < 1e-9, f"sell parse {t}")
# buy paid with WSOL token account (native only pays fee)
ch.tok[(WHALE, WSOL)] = 2 * 10 ** 9; ch.dec[WSOL] = 9
s3 = ch.add(1200, WHALE, {}, {(WHALE, WSOL): -10 ** 9, (WHALE, B): 5_000_000})
t = W.classify(W.wallet_deltas(ch.by_sig[s3], WHALE))
check(t[0]["kind"] == "buy" and abs(t[0]["sol"] - 1.000005) < 1e-9, f"wsol buy {t}")
s4 = ch.transfer_tokens(1300, DEV, WHALE, D, 500)
t = W.classify(W.wallet_deltas(ch.by_sig[s4], WHALE))
check(t[0]["kind"] == "recv", f"recv {t}")
t = W.classify(W.wallet_deltas(ch.by_sig[s4], DEV))
check(t[0]["kind"] == "send", f"send {t}")
s5 = ch.add(1400, WHALE, {}, {(WHALE, A): -1000, (WHALE, E): 777})
check(W.classify(W.wallet_deltas(ch.by_sig[s5], WHALE))[0]["kind"] == "skip", "token-token skip")
ch.tok[(WHALE, USDC)] = 500 * 10 ** 6
s6 = ch.add(1500, WHALE, {}, {(WHALE, USDC): -100 * 10 ** 6, (WHALE, E): 1000})
check(W.classify(W.wallet_deltas(ch.by_sig[s6], WHALE))[0]["kind"] == "skip", "usdc skip")
cu = W.classify(W.wallet_deltas(ch.by_sig[s6], WHALE), usd_sol=lambda ts: 100.0)[0]
check(cu["kind"] == "buy" and abs(cu["sol"] - 1.0) < 1e-9 and cu.get("paid") == "USD", f"usdc buy converted {cu}")
s7 = ch.add(1600, WHALE, {WHALE: -10 ** 9}, {(WHALE, A): 5}, err={"InstructionError": [0, "x"]})
check(W.wallet_deltas(ch.by_sig[s7], WHALE) is None, "failed tx ignored")
print("Part A parsing ok")

# ---------------- Part B: audit on a synthetic market ----------------
C = S.chain
C.sol[WHALE] = 1000 * M.LAMPORTS
T0 = int(time.time()) - 10 * 86400


def path_A(dt):  # price in SOL per token, dt seconds after launch
    return 1e-5 * (1 + 0.004 * dt) if dt <= 300 else 1e-5 * (1 + 0.004 * 300) * (1 - 0.002 * (dt - 300))


Q = []   # (time, order, action) — executed in time order so slots increase with time, like a real chain


def market(mint, L, dur, path, step=3, start=0):
    for i, dt in enumerate(range(start, dur, step)):
        Q.append((L + dt, 0, ("mkt", mint, i, path(dt))))


def whale(tm, mint, side, tokens, price):
    Q.append((tm, 1, ("swap", WHALE, mint, side, tokens, price)))


# Token A: normal winning trade
L = T0
market(A, L, 600, path_A)
whale(L + 100, A, "buy", 100000, path_A(100))
whale(L + 250, A, "sell", 100000, path_A(250))
# Token B: launch snipe + quick flip
LB = T0 + 3600
whale(LB + 2, B, "buy", 50000, 1e-5)
market(B, LB, 120, lambda dt: 1e-5 * (1 + 0.01 * dt), start=3)
whale(LB + 20, B, "sell", 50000, 1.15e-5)
# Token C: bought, never sold, now dead
LC = T0 + 7200
market(Cm, LC, 200, lambda dt: 2e-5 * (1 - 0.004 * dt))
whale(LC + 50, Cm, "buy", 20000, 2e-5 * 0.8)
# Token D: received free from dev wallet, then sold
LD = T0 + 9000
C.tok[(DEV, D)] = 10 ** 12
Q.append((LD, 1, ("xfer", DEV, WHALE, D, 100000)))
market(D, LD, 200, lambda dt: 3e-5)
whale(LD + 100, D, "sell", 100000, 3e-5)
# Token E: losing trade
LE = T0 + 12000
market(E, LE, 300, lambda dt: 4e-5 * (1 - 0.001 * dt))
whale(LE + 30, E, "buy", 25000, 4e-5 * 0.97)
whale(LE + 130, E, "sell", 25000, 4e-5 * 0.87)

counters = {}
for tm, order, act in sorted(Q, key=lambda q: (q[0], q[1])):
    if act[0] == "mkt":
        _, mint, i, price = act
        k = counters.get(mint, 0); counters[mint] = k + 1
        side = "buy" if k % 2 == 0 else "sell"
        trader = TR[k % len(TR)]
        if side == "sell" and C.tok.get((trader, mint), 0) <= 0:
            side = "buy"
        C.swap(tm, trader, mint, side, 1000, price)
    elif act[0] == "swap":
        C.swap(tm, *act[1:])
    else:
        C.transfer_tokens(tm, *act[1:])

now_ms = lambda t: t * 1000
S.dex[WSOL] = [M.pair(WSOL, "SOL", 1.0, quote=USDC)]
S.dex[A] = [M.pair(A, "AAA", 1.5e-5, created_ms=now_ms(L))]
S.dex[B] = [M.pair(B, "BBB", 1.0e-5, created_ms=now_ms(LB))]
S.dex[Cm] = []                                    # dead token: no pairs
S.dex[D] = [M.pair(D, "DDD", 3e-5, created_ms=now_ms(LD - 86400))]
S.dex[E] = [M.pair(E, "EEE", 3e-5, created_ms=now_ms(LE - 86400))]


def expected_copy_A(delay, size=0.5, fee=0.01, prio=0.0005):
    # first other-trader buy at >= 100+delay; first other-trader sell at >= 250+delay
    mk = sorted(dt for dt in range(0, 600, 3))
    buys, sells, k = [], [], 0
    hold = {}
    for dt in mk:
        side = "buy" if k % 2 == 0 else "sell"
        trader = TR[k % len(TR)]
        if side == "sell" and hold.get(trader, 0) <= 0:
            side = "buy"
        hold[trader] = hold.get(trader, 0) + (1 if side == "buy" else -1)
        (buys if side == "buy" else sells).append((dt, path_A(dt) + 5000 / 1e9 / 1000 * (1 if side == "buy" else -1)))
        k += 1
    e = next(p for dt, p in buys if dt >= 100 + delay)
    x = next(p for dt, p in sells if dt >= 250 + delay)
    x = min(x, path_A(250) - 5000 / 1e9 / 100000)     # conservative: never sell higher than the whale did
    e = max(e, path_A(100) + 5000 / 1e9 / 100000)      # ...or buy cheaper than the whale did
    tokens = (size * (1 - fee) - prio) / e
    return tokens * x * (1 - fee) - prio - size


for mode in ("history-api", "fallback"):
    S.gtfa = (mode == "history-api")
    rpc = W.RPC(BASE + "/rpc", min_gap=0)
    W._dex_cache.clear()
    r = W.audit(rpc, WHALE, days=30, delays=(5, 30, 60), size=0.5, log=lambda *a: None)
    rows = {x["mint"]: x for x in r["rows"]}
    check(rows[A]["type"] == "normal" and rows[A]["closed"] and rows[A]["pnl"] > 0, f"{mode} A {rows[A]['type']} {rows[A]['pnl']}")
    check(rows[B]["snipe"] and rows[B]["hold_s"] == 18, f"{mode} B snipe/flip")
    check(rows[Cm]["type"] == "normal" and not rows[Cm]["closed"] and rows[Cm]["dead"] and rows[Cm]["pnl"] < 0, f"{mode} C unsold dead")
    check(rows[D]["type"] == "free" and r["free_count"] == 1 and abs(r["free_sol"] - 3.0) < 0.01, f"{mode} D free {rows[D]['type']} {r['free_sol']}")
    check(rows[E]["closed"] and rows[E]["pnl"] < 0, f"{mode} E loss")
    check(r["normal"] == 4 and r["closed"] == 3 and r["tracker_wins"] == 2 and r["honest_wins"] == 2,
          f"{mode} counts n={r['normal']} closed={r['closed']} tw={r['tracker_wins']} hw={r['honest_wins']}")
    check(r["snipes"] == 1 and r["flips"] == 1 and r["unsold_losers"] == 1, f"{mode} flags")
    for dly in (5, 30, 60):
        got, exp = rows[A][f"copy_{dly}s"], expected_copy_A(dly)
        check(got is not None and abs(got - exp) < 1e-6, f"{mode} copy A @{dly}s got {got} exp {exp}")
    check(rows[Cm]["copy_30s"] is not None and rows[Cm]["copy_30s"] < -0.49, f"{mode} copy on dead token ≈ -size")
    rtxt = W.report_text(r, html_mode=False)
    if mode == "history-api":
        check(r["own_exits"] and r["own_exits"]["n"] >= 1 and "our own exits" in rtxt and "Trailing stop 30%" in rtxt,
              f"own exits in report {r.get('own_exits')}")
    else:
        check(r["own_exits_skipped"] and "Own-exit test skipped" in rtxt, "own exits skipped without history api")
    txt = W.report_text(r, html_mode=False)
    check("Honest win rate" in txt and "launch snipes" in txt and "never bought" in txt, "report text")
    path = W.save_report_csv(r)
    check(os.path.exists(path) and "_20" in os.path.basename(path), "csv saved with date")
    print(f"Part B audit ok ({mode}): tracker {r['tracker_wins']}/{r['closed']}, honest {r['honest_wins']}/{r['normal']}, "
          f"copy A @5/30/60 = {rows[A]['copy_5s']:+.4f}/{rows[A]['copy_30s']:+.4f}/{rows[A]['copy_60s']:+.4f} SOL, "
          f"rpc calls {r['rpc_calls']}, verdict {r['verdict'][0]}")
print(W.report_text(r, html_mode=False))

# ---------------- Part B2: spam-flooded wallet, cut-short window, stricter verdict ----------------
SPAMMER = "SPAMWALLET1111111111111111111111111111111"
SPAMDEV = "SPAMDEV11111111111111111111111111111111111"
X = "XXXXmint11111111111111111111111111111111pump"
JUNK = [f"JUNK{i:02d}mint111111111111111111111111111pump"[:44] for i in range(40)]
C.sol[SPAMMER] = 100 * M.LAMPORTS
tb = int(time.time()) - 5 * 86400
for i in range(5):                                   # old junk, before the trades
    C.tok[(SPAMDEV, JUNK[i])] = 10 ** 12
    C.transfer_tokens(tb - 3000 + i, SPAMDEV, SPAMMER, JUNK[i], 1000)
C.swap(tb, SPAMMER, X, "buy", 1000, 1e-3)
C.swap(tb + 100, SPAMMER, X, "sell", 1000, 2e-3)
for i in range(5, 35):                               # newer airdrop spam on top
    C.tok[(SPAMDEV, JUNK[i])] = 10 ** 12
    C.transfer_tokens(tb + 1000 + i, SPAMDEV, SPAMMER, JUNK[i], 1000)
S.gtfa = True
rpc = W.RPC(BASE + "/rpc", min_gap=0)
info = {}
ev, ntx, _ = W.fetch_wallet_trades(rpc, SPAMMER, 30, max_tx=2, page_limit=5, info=info, log=lambda *a: None)
kinds = [e["kind"] for e in ev if e.get("mint") == X]
check(kinds == ["buy", "sell"] and info["spam"] >= 30, f"trades found under spam {kinds} {info}")
info = {}
ev, ntx, _ = W.fetch_wallet_trades(rpc, SPAMMER, 30, max_tx=1, page_limit=5, info=info, log=lambda *a: None)
check(info["covered_from"] is not None, f"window cut short flagged {info}")
info = {}
ev, ntx, _ = W.fetch_wallet_trades(rpc, SPAMMER, 30, max_tx=50, page_limit=5, max_pages=3, info=info, log=lambda *a: None)
check(ntx == 15 and info["covered_from"] is not None and not [e for e in ev if e["kind"] in ("buy", "sell")],
      f"page cap stops and flags {ntx} {info}")
base_r = {"normal": 25, "delays": [5, 30, 60], "snipes": 0, "free_sol": 0.0, "unclear_sol": 0.0, "total_pnl": 10.0,
          "covered_from": None}
v_few = W.verdict(dict(base_r, copy={30: {"filled": 4, "pnl": 2.0}}))
v_many = W.verdict(dict(base_r, copy={30: {"filled": 12, "pnl": 2.0}}))
check(v_few[0] == "⚠️" and "only 4" in v_few[1] and v_many[0] == "✅", f"verdict needs 10 fills {v_few} {v_many}")
r2 = dict(r, covered_from=time.time() - 3 * 86400, stable_trades=7, spam=120)
txt2 = W.report_text(r2, html_mode=False)
check("Window cut short" in txt2 and "3 days" in txt2 and "dollar coin" in txt2 and "120 junk" in txt2, f"report notes {txt2[:300]}")
print("Part B2 spam/coverage/verdict ok")

# ---------------- Part C: Telegram bot end to end ----------------
S.gtfa = True
W._dex_cache.clear()
state_path = os.path.join(tmp, "state.json")
rpc = W.RPC(BASE + "/rpc", min_gap=0)
tg = W.TG("TESTTOKEN", "777")
bot = W.Bot(rpc, tg, state_path=state_path, log=lambda *a: None)
bot.cfg["poll_seconds"] = 0


def sent(method="sendMessage"):
    return [p for m, p in S.tg_sent if m == method]


def upd(text, chat=777, uid=[100]):
    uid[0] += 1
    S.tg_queue.append({"update_id": uid[0], "message": {"message_id": uid[0], "chat": {"id": chat}, "text": text}})


upd("/add " + WHALE + " Big Fish")
bot.step()
check(any("Watching <b>Big Fish</b>" in p["text"] for p in sent()), "add wallet reply")
bot.next_poll = 0; bot.step()
check(bot.state["wallets"][0]["last_sig"] is not None, "baseline set (no backfill)")
n0 = len(sent())
# new whale buy of token F at price 5e-5
F = "FFFFmint11111111111111111111111111111111pump"
S.dex[F] = [M.pair(F, "FISH", 5.5e-5, created_ms=int(time.time() * 1000) - 3600_000)]
C.swap(time.time(), WHALE, F, "buy", 40000, 5e-5)            # 2 SOL
bot.next_poll = 0; bot.step()
msgs = sent()[n0:]
check(len(msgs) == 1 and "Big Fish</b> bought <b>$FISH</b> · 2.00 SOL" in msgs[0]["text"], f"buy alert {msgs}")
check("Paper-copied 0.5 SOL" in msgs[0]["text"] and "+10.0% vs whale's price" in msgs[0]["text"], "auto paper + slippage gap")
kb = msgs[0]["reply_markup"]["inline_keyboard"]
check(kb[0][0]["callback_data"].startswith("U|") and kb[2][1]["url"].endswith(F), "buttons")
check(kb[2][0]["url"] == "https://phantom.app/ul/v1/swap/?buy=solana%3A101%2Faddress%3A" + F + "&sell=", f"phantom link {kb[2][0]['url']}")
check("🔮" in msgs[0]["text"] and "hour" in msgs[0]["text"], "astro tag line")
pos = bot.state["open"][0]
pos_tokens = pos["tokens"]
check(abs(pos_tokens - (0.5 * 0.99 - 0.0005) / 5.5e-5) < 1e-6, "paper tokens")
# whale sells half; price now 8e-5
S.dex[F] = [M.pair(F, "FISH", 8e-5, created_ms=int(time.time() * 1000) - 3600_000)]
W._dex_cache.clear()
C.swap(time.time(), WHALE, F, "sell", 20000, 8e-5)
bot.next_poll = 0; bot.step()
check("sold 50% of $FISH" in sent()[-1]["text"], f"half sell {sent()[-1]['text']}")
check(abs(bot.state["open"][0]["tokens"] - pos_tokens / 2) < 1e-6, "half closed")
# whale sells rest at 6e-5
S.dex[F] = [M.pair(F, "FISH", 6e-5, created_ms=int(time.time() * 1000) - 3600_000)]
W._dex_cache.clear()
C.swap(time.time(), WHALE, F, "sell", 20000, 6e-5)
bot.next_poll = 0; bot.step()
last = sent()[-1]["text"]
tok = (0.5 * 0.99 - 0.0005) / 5.5e-5
exp_pnl = (tok / 2 * 8e-5 * 0.99 - 0.0005) + (tok / 2 * 6e-5 * 0.99 - 0.0005) - 0.5
check(not bot.state["open"] and abs(bot.state["closed"][0]["pnl"] - exp_pnl) < 1e-9, f"closed pnl {bot.state['closed'][0]['pnl']} vs {exp_pnl}")
check("Paper copy closed" in last and "whale made +40%" in last, f"close msg {last}")
# commands
for cmd in ("/pnl", "/open", "/astro", "/wallets", "/help", "/size 0.25", "/auto off"):
    upd(cmd)
upd("/pnl", chat=999)          # stranger: must be ignored
n1 = len(sent())
bot.step()
replies = [p for p in sent()[n1:]]
check(len(replies) == 7 and all(str(p["chat_id"]) == "777" for p in replies), f"commands answered only to owner ({len(replies)})")
check("1/1 wins" in replies[0]["text"] and "whale avg +40%" in replies[0]["text"], f"pnl text {replies[0]['text']}")
check("Moon phase" in replies[2]["text"], "astro text")
check(bot.cfg["paper_size_sol"] == 0.25 and not bot.cfg["auto_paper"], "settings")
# manual mode: buy alert has Paper copy button; press it
G = "GGGGmint11111111111111111111111111111111pump"
S.dex[G] = [M.pair(G, "GOO", 1e-4, liq=3000, created_ms=int(time.time() * 1000) - 120_000)]
C.swap(time.time(), WHALE, G, "buy", 10000, 1e-4)
bot.next_poll = 0; bot.step()
alert = sent()[-1]
check("low liquidity" in alert["text"] and "brand-new token" in alert["text"], "risk flags")
cb = alert["reply_markup"]["inline_keyboard"][0][0]["callback_data"]
check(cb.startswith("P|") and len(cb.encode()) <= 64, "paper button")
S.tg_queue.append({"update_id": 999, "callback_query": {"id": "cb1", "data": cb,
                                                       "message": {"message_id": 5, "chat": {"id": 777}}}})
bot.step()
check(len(bot.state["open"]) == 1 and bot.state["open"][0]["size"] == 0.25, "manual paper copy")
check(any(m == "answerCallbackQuery" for m, _ in S.tg_sent) and any(m == "editMessageReplyMarkup" for m, _ in S.tg_sent), "callback acked")
# state survives restart
bot2 = W.Bot(rpc, tg, state_path=state_path, log=lambda *a: None)
check(len(bot2.state["open"]) == 1 and bot2.cfg["paper_size_sol"] == 0.25, "state persisted")
# hyperactive wallet guard
for i in range(20):
    C.swap(time.time(), WHALE, G, "buy", 10, 1e-4)
n2 = len(sent())
bot.cfg["auto_paper"] = True
bot.next_poll = 0; bot.step()
check(any("bot-speed trading" in p["text"] for p in sent()[n2:]), "hyperactive warning")
# bad HTML falls back to plain text
tg.send("<bad> text")
check(sent()[-1].get("parse_mode") is None, "plain-text fallback")
print("Part C bot ok")
# conservative P&L: DexScreener lags so paper looks better than the whale; conservative line must not
check(abs(bot.state["closed"][0]["pnl_cons"] - bot.state["closed"][0]["pnl"]) < 1e-4, "cons ≈ normal when paper was worse than whale")
H = "HHHHmint11111111111111111111111111111111pump"
S.dex[H] = [M.pair(H, "HUSH", 4.5e-5, created_ms=int(time.time() * 1000) - 3600_000)]   # stale, cheaper than whale
W._dex_cache.clear()
bot.cfg["paper_size_sol"] = 0.5
C.swap(time.time(), WHALE, H, "buy", 40000, 5e-5)
bot.next_poll = 0; bot.step()
ph = [p for p in bot.state["open"] if p["mint"] == H][0]
check(abs(ph["entry"] - 4.5e-5) < 1e-12 and abs(ph["entry_cons"] / 5e-5 - 1) < 1e-3, f"cons entry {ph['entry']} {ph['entry_cons']}")
S.dex[H] = [M.pair(H, "HUSH", 7e-5, created_ms=int(time.time() * 1000) - 3600_000)]     # stale, higher than whale's exit
W._dex_cache.clear()
C.swap(time.time(), WHALE, H, "sell", 40000, 6e-5)
bot.next_poll = 0; bot.step()
ch = [p for p in bot.state["closed"] if p["mint"] == H][0]
net = 0.5 * 0.99 - 0.0005
check(abs(ch["pnl"] - (net / 4.5e-5 * 7e-5 * 0.99 - 0.0005 - 0.5)) < 1e-9, f"normal pnl {ch['pnl']}")
check(abs(ch["pnl_cons"] - (net / 5e-5 * 6e-5 * 0.99 - 0.0005 - 0.5)) < 1e-3, f"cons pnl {ch['pnl_cons']}")
check(ch["pnl_cons"] < ch["pnl"], "cons below normal")
check("conservative" in sent()[-1]["text"], f"close msg shows cons {sent()[-1]['text']}")
# legacy trade (no stored conservative fields) gets an estimate that is never better than the stored one
leg = dict(ch); [leg.pop(k) for k in ("pnl_cons", "entry_cons", "tokens_cons", "proceeds_cons")]
est = W.cons_pnl(leg, bot.cfg)
check(est < leg["pnl"] and abs(est - ch["pnl_cons"]) < 0.01, f"legacy estimate {est} vs {ch['pnl_cons']}")
upd("/pnl"); upd("/astro")
n3 = len(sent()); bot.step()
txt = sent()[n3]["text"]
check("conservative:" in txt and "Conservative:" in txt and "Judge go-live" in txt, f"pnl cons text {txt}")
check("conservative P&L" in sent()[n3 + 1]["text"], "astro uses cons")
path = W.export_paper_csv(bot.state, bot.cfg, out_dir=tmp)
rows = list(csv.DictReader(open(path)))
check(len(rows) == len(bot.state["closed"]) and rows[-1]["symbol"] == "HUSH" and rows[-1]["cons_exact"] == "True", "export csv")
check("TESTTOKEN" not in open(path).read(), "no token in export")
# Bitcoin mood: no candles -> unknown; rising candles -> uptrend tag on new trades
check(W.btc_mood() is None, "btc mood unavailable without data")
day0 = int(time.time()) - 60 * 86400
S.btc = [[day0 + i * 86400, 0, 0, 0, 100 + i, 1] for i in range(60)][::-1]
W._btc_cache.update(t=0.0, v=None)
bm = W.btc_mood()
check(bm and bm["btc_mood"] == "up" and bm["btc"] == 159, f"btc mood up {bm}")
J = "JJJJmint11111111111111111111111111111111pump"
S.dex[J] = [M.pair(J, "JAY", 5e-5, created_ms=int(time.time() * 1000) - 3600_000)]
W._dex_cache.clear()
C.swap(time.time(), WHALE, J, "buy", 40000, 5e-5)
bot.next_poll = 0; bot.step()
check("BTC uptrend" in sent()[-1]["text"], f"alert shows mood {sent()[-1]['text']}")
check([p for p in bot.state["open"] if p["mint"] == J][0]["astro"]["btc_mood"] == "up", "trade tagged up")
S.dex[J] = [M.pair(J, "JAY", 6e-5, created_ms=int(time.time() * 1000) - 3600_000)]
W._dex_cache.clear()
C.swap(time.time(), WHALE, J, "sell", 40000, 6e-5)
bot.next_poll = 0; bot.step()
upd("/pnl"); upd("/astro")
n4 = len(sent()); bot.step()
check("By Bitcoin mood" in sent()[n4]["text"] and "BTC uptrend (above 50-day avg): 1 trades" in sent()[n4]["text"], f"pnl mood {sent()[n4]['text']}")
check("Bitcoin mood" in sent()[n4 + 1]["text"], "astro mood group")
S.btc = [[day0 + i * 86400, 0, 0, 0, 200 - i, 1] for i in range(60)][::-1]
W._btc_cache.update(t=0.0, v=None)
check(W.btc_mood()["btc_mood"] == "down", "btc mood down")
print("Part C2 conservative ok")
# copy simulator ignores junk fills far from the whale's own price
class FakeMarket:
    def __init__(self, buy_px, sell_px): self.b, self.s = buy_px, sell_px
    def window(self, mint, t0, t1, sig): return []
    def first(self, w, t, side): return {"price": self.b if side == "buy" else self.s, "time": t}
pos = {"mint": "X", "buys": [{"time": 1000, "sig": "b", "sol": 1.0, "tokens": 10000.0}],
       "sells": [{"time": 1100, "sig": "s", "sol": 1.2, "tokens": 10000.0, "pre": 10000.0}]}
ok_sim = W.simulate_copy(pos, FakeMarket(1.1e-4, 1.15e-4), 30, 0.5, 1.0, 0.0005, 0.0)
check(ok_sim["filled"] and abs(ok_sim["entry"] - 1.1e-4) < 1e-12, f"normal fill {ok_sim}")
junk_in = W.simulate_copy(pos, FakeMarket(1e-7, 1.15e-4), 30, 0.5, 1.0, 0.0005, 0.0)
check(not junk_in["filled"] and junk_in.get("glitch"), f"junk entry skipped {junk_in}")
junk_out = W.simulate_copy(pos, FakeMarket(1.1e-4, 0.5), 30, 0.5, 1.0, 0.0005, 0.0)
check(junk_out["filled"] and junk_out["ret"] < 0.2 and junk_out["fallback_sells"] == 1, f"junk exit replaced {junk_out}")
# conservative: a copy never buys cheaper (whale paid 1e-4) or sells higher (whale got 1.2e-4) than the whale
better = W.simulate_copy(pos, FakeMarket(5e-5, 2.4e-4), 30, 0.5, 1.0, 0.0005, 0.0)
check(better["filled"] and better["entry"] == 1e-4 and better["market_entry"] == 5e-5
      and abs(better["pnl"] - 0.086966) < 1e-5 and better["ret"] < 0.2, f"copy capped at the whale's prices {better}")
print("Part C3 glitch guard ok")

# copy price on a busy token: 650 trades in the first 25 s after the whale's buy (more than one lookup reads)
F = "FFFFmint11111111111111111111111111111111pump"
S.gtfa = True
tf = int(time.time()) - 2 * 86400
sig_b = C.swap(tf, WHALE, F, "buy", 100000, 1e-5)
for i in range(650):
    C.swap(tf + 1 + (i * 24) // 650, TR[i % len(TR)], F, "buy", 1000, 1e-5 * (1 + i / 6500))
C.swap(tf + 35, TR[0], F, "buy", 1000, 1.3e-5)
C.swap(tf + 70, TR[1], F, "buy", 1000, 1.6e-5)
sig_s = C.swap(tf + 400, WHALE, F, "sell", 100000, 2e-5)
C.swap(tf + 440, TR[2], F, "sell", 1000, 1.9e-5)
C.swap(tf + 470, TR[3], F, "sell", 1000, 1.8e-5)
posF = {"mint": F, "buys": [{"time": tf, "sig": sig_b, "sol": 1.0, "tokens": 100000.0}],
        "sells": [{"time": tf + 400, "sig": sig_s, "sol": 2.0, "tokens": 100000.0, "pre": 100000.0}]}
wsigs = [(tf, sig_b), (tf + 400, sig_s)]
rpcF = W.RPC(BASE + "/rpc", min_gap=0)
old_way = W.Market(rpcF, WHALE, wsigs)
check(old_way.first(old_way.window(F, tf, tf + 330, sig_b), tf + 30, "buy") is None,
      "reading from the whale's time can't reach the copy time on a busy token")
mk = W.Market(rpcF, WHALE, wsigs)
s30 = W.simulate_copy(posF, mk, 30, 0.5, 1.0, 0.0005, 0.0)
s60 = W.simulate_copy(posF, mk, 60, 0.5, 1.0, 0.0005, 0.0)
check(s30["filled"] and s30["entry_lag"] == 35 and abs(s30["entry"] / 1.3e-5 - 1) < 0.01
      and s30["fallback_sells"] == 0, f"30 s copy fills on a busy token {s30}")
check(s60["filled"] and s60["entry_lag"] == 70 and abs(s60["entry"] / 1.6e-5 - 1) < 0.01
      and s60["fallback_sells"] == 0 and s60["pnl"] < s30["pnl"], f"60 s copy uses its own window {s60}")
v_cut = W.verdict({"normal": 10, "covered_from": time.time() - 26 * 86400})
v_full = W.verdict({"normal": 10, "covered_from": None})
check("90" not in v_cut[1] and "paper-copy" in v_cut[1] and "90" in v_full[1], f"few-trades advice {v_cut} {v_full}")
print("Part C6 busy-token copy price ok")

# ---------------- Part C7: our own exits on past trades (/check) ----------------
check(W.exit_decision("stop", 1.0, 2.5, 2.5, 10) == (True, 2.0, "target"), "target fills at the target, not above")
check(W.exit_decision("stop", 1.0, 1.0, 0.65, 10) == (True, 0.65, "stop"), "stop loss")
check(W.exit_decision("stop", 1.0, 1.5, 1.2, 86400) == (True, 1.2, "time"), "stop rule sells after 24 h")
check(W.exit_decision("trail", 1.0, 3.0, 2.2, 10)[0] is False and W.exit_decision("trail", 1.0, 3.0, 2.0, 10) == (True, 2.0, "trail"),
      "trailing stop 30% below the peak")
check(W.exit_decision("trail", 1.0, 1.0, 0.69, 10)[2] == "trail" and W.exit_decision("trail", 1.0, 1.4, 1.3, 259200)[2] == "time",
      "trailing also covers -30% from entry and the 3-day limit")
K = "KKKKmint11111111111111111111111111111111pump"
tk = int(time.time()) - 4 * 86400
PATH = {60: 1.2, 120: 1.5, 300: 1.8, 600: 2.2, 900: 2.6, 1800: 3.0, 3600: 2.8, 7200: 2.4, 14400: 1.9, 28800: 1.6,
        43200: 1.2, 86400: 0.6, 172800: 0.4, 259200: 0.3}
sig_k = C.swap(tk, WHALE, K, "buy", 100000, 1e-5)
C.swap(tk + 31, TR[4], K, "buy", 1000, 1e-5)                 # the 30-s copy's entry
te_k = tk + 31
for c, m in sorted(PATH.items()):
    for j in range(3):
        C.swap(te_k + c + 1 + j, TR[5 + j], K, "buy", 1000, m * 1e-5)
posK = {"mint": K, "buys": [{"time": tk, "sig": sig_k, "sol": 1.0, "tokens": 100000.0}], "sells": []}
ek = (0.01 + 5e-6) / 1000                                    # market entry incl. network fee
tokk = (0.5 * 0.99 - 0.0005) / ek
own = W.simulate_own_exits(posK, W.Market(rpcF, WHALE, [(tk, sig_k)]), 30, 0.5, 1.0, 0.0005, 0.3e-5)
check(own["stop"]["why"] == "target" and own["stop"]["held"] == 600
      and abs(own["stop"]["pnl"] - (0.4945 * 2 * 0.99 - 0.5005)) < 1e-6, f"stop rule hits its target {own['stop']}")
exp_trail = tokk * (0.019 + 5e-6) / 1000 * 0.99 - 0.5005       # sold at the 4 h sample (1.9x), 30% under the 3x peak
check(own["trail"]["why"] == "trail" and own["trail"]["held"] == 14400 and abs(own["trail"]["pnl"] - exp_trail) < 1e-6,
      f"trailing stop sells after the peak {own['trail']} vs {exp_trail}")
own2 = W.simulate_own_exits(posK, W.Market(rpcF, WHALE, [(tk, sig_k)]), 30, 0.5, 1.0, 0.0005, 2.2e-5, now=te_k + 700)
check(own2["stop"]["why"] == "target" and own2["trail"]["open"]
      and abs(own2["trail"]["pnl"] - (tokk * 2.2e-5 - 0.5)) < 1e-9, f"recent trade still open {own2}")
print("Part C7 own exits (check) ok")

# ---------------- Part C8: live paper twins ----------------
L2 = "LLLLmint11111111111111111111111111111111pump"
L3 = "MMMMmint11111111111111111111111111111111pump"
bot3 = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state3.json"), log=lambda *a: None)
W._dex_cache.clear()
S.dex[L2] = [M.pair(L2, "LOOP", 1e-4)]
S.dex[L3] = [M.pair(L3, "MOP", 1e-4)]
def pend(pid, mint, sym):
    bot3.state["pending"][pid] = {"wallet": WHALE, "label": "Twin Fish", "mint": mint, "symbol": sym, "whale_sol": 1.0,
                                  "whale_tokens": 10000.0, "time": time.time() - 30, "sig": "x" + pid}
    return bot3.paper_open(pid)
pend("90", L2, "LOOP")
tw = [t for t in bot3.state["twins"] if t["pid"] == "90"]
check(len(tw) == 2 and {t["rule"] for t in tw} == set(W.EXIT_RULES) and all(t["entry"] == 1e-4 for t in tw), f"twins opened {tw}")
t0 = tw[0]["opened"]
S.dex[L2] = [M.pair(L2, "LOOP", 2.5e-4)]; W._dex_cache.clear()
bot3.check_twins(now=t0 + 600)
cl = bot3.state["twins_closed"]
check(len(cl) == 1 and cl[0]["rule"] == "stop" and cl[0]["why"] == "target" and abs(cl[0]["exit"] - 2e-4) < 1e-15
      and abs(cl[0]["pnl"] - (4945 * 2e-4 * 0.99 - 0.5005)) < 1e-9, f"stop twin sells at its target {cl}")
S.dex[L2] = [M.pair(L2, "LOOP", 1.7e-4)]; W._dex_cache.clear()   # 1.7 < 0.7 x 2.5 peak
bot3.check_twins(now=t0 + 1200)
check(not [t for t in bot3.state["twins"] if t["pid"] == "90"] and cl[1]["why"] == "trail"
      and abs(cl[1]["pnl"] - (4945 * 1.7e-4 * 0.99 - 0.5005)) < 1e-9, f"trailing twin sells {cl[1]}")
# whale sells at 1.5e-4: the mirror copy closes (conservative price capped at the whale's)
bot3.on_sell({"address": WHALE, "label": "Twin Fish"}, {"mint": L2, "tokens": 10000.0, "pre": 10000.0, "sol": 1.5})
ptxt = bot3.pnl_text()
check("Exit styles</b> (same 1 buys" in ptxt and "Mirror the whale: 1/1 wins · <b>+0.234 SOL" in ptxt
      and "Stop −30% / target +100% / 24 h: 1/1 wins · <b>+0.479 SOL" in ptxt
      and "Trailing stop 30% / 3 days: 1/1 wins · <b>+0.332 SOL" in ptxt, f"exit styles in /pnl {ptxt}")
# a token with no tradable price at the 24 h limit counts as worth 0; the 3-day twin keeps waiting
pend("92", L3, "MOP")
S.dex[L3] = []; W._dex_cache.clear()
t3 = [t for t in bot3.state["twins"] if t["pid"] == "92"][0]["opened"]
bot3.check_twins(now=t3 + 3600)
check(len([t for t in bot3.state["twins"] if t["pid"] == "92"]) == 2, "no price: wait")
bot3.check_twins(now=t3 + 86401)
dead = [t for t in bot3.state["twins_closed"] if t["pid"] == "92"]
check(len(dead) == 1 and dead[0]["why"] == "no price" and abs(dead[0]["pnl"] + 0.5005) < 1e-9
      and len([t for t in bot3.state["twins"] if t["pid"] == "92"]) == 1, f"dead token at the time limit {dead}")
# undo removes the twins too
S.dex[L2] = [M.pair(L2, "LOOP", 1e-4)]; W._dex_cache.clear()
pend("91", L2, "LOOP")
bot3.handle_update({"update_id": 5000, "callback_query": {"id": "cbu", "data": "U|91",
                                                          "message": {"message_id": 9, "chat": {"id": 777}}}})
check(not [t for t in bot3.state["twins"] if t["pid"] == "91"], "undo removes twins")
xp = W.export_twins_csv(bot3.state, out_dir=tmp)
with open(xp) as f:
    xr = list(csv.DictReader(f))
check(len(xr) == 3 and xr[0]["rule"] == "stop" and xr[0]["why"] == "target", f"twins csv {xr}")
bot3.save(); bot3b = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state3.json"), log=lambda *a: None)
check(len(bot3b.state["twins_closed"]) == 3 and len(bot3b.state["twins"]) == 1, "twins persist")
print("Part C8 live twins ok")
# daily trend signal: paper record follows BTC vs its 50-day average, completed candles only
from datetime import datetime as _dt, timezone as _tz
mid = int(_dt.now(_tz.utc).replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
def candles(closes):   # newest first like Coinbase; last element = today's partial candle (must be ignored)
    rows = [[mid - (len(closes) - 1 - i) * 86400, 0, 0, 0, c, 1] for i, c in enumerate(closes)]
    return rows[::-1]
S.btc = candles([100.0] * 49 + [150.0, 999.0])       # completed close 150 > avg(=101) -> HOLD; partial 999 ignored
S.sol = candles([10.0] * 50 + [77.0])
snap = W.trend_snapshot(50)
check(snap and snap["hold"] and snap["btc"] == 150.0 and snap["sol"] == 10.0, f"trend snapshot {snap}")
bot.state.pop("trend", None)
msg = bot.trend_update(snap)
tr = bot.state["trend"]
check("HOLD" in msg and "Signal changed today" in msg and tr["pos"] == 1 and abs(tr["eq_btc"] - 0.995) < 1e-12, f"first signal {msg} {tr}")
snap2 = dict(snap, date="2099-01-01", btc=165.0, sol=12.0, avg=170.0, hold=False)
msg2 = bot.trend_update(snap2)
check("CASH" in msg2 and abs(tr["eq_btc"] - 0.995 * 1.1 * 0.995) < 1e-9 and abs(tr["hold_sol"] - 1.2) < 1e-9 and tr["switches"] == 2, f"second signal {tr}")
snap3 = dict(snap2, date="2099-01-02", btc=120.0, sol=6.0)
bot.trend_update(snap3)
check(abs(tr["eq_btc"] - 0.995 * 1.1 * 0.995) < 1e-9 and abs(tr["hold_btc"] - 0.8) < 1e-9, f"cash ignores moves {tr}")
# scheduled post once per local day after trend_hour
bot.state["trend"]["last_post"] = None
n5 = len(sent())
late = _dt.now(W.ZoneInfo(bot.cfg["astro_tz"])).replace(hour=23, minute=0).timestamp()
early = _dt.now(W.ZoneInfo(bot.cfg["astro_tz"])).replace(hour=1, minute=0).timestamp()
bot.maybe_trend(early); check(len(sent()) == n5, "no post before trend_hour")
bot.maybe_trend(late); bot.maybe_trend(late)
check(len(sent()) == n5 + 1 and "Daily trend signal" in sent()[-1]["text"], "one post per day")
upd("/trend"); n6 = len(sent()); bot.step()
check("Trend signal" in sent()[n6]["text"] and "Paper since" in sent()[n6]["text"], f"/trend {sent()[n6]['text']}")
print("Part C4 trend signal ok")
# weekly-buying baseline + Venus-retrograde overlay record
bot.state.pop("trend", None)
mon = "2026-12-14"   # a Monday; Venus direct
s1 = {"date": "2026-12-13", "btc": 100.0, "sol": 10.0, "avg": 90.0, "hold": True, "sol_date": "2026-12-13"}
bot.trend_update(s1)
tr = bot.state["trend"]
check(tr["dca_in"] == 0 and tr["pos_v"] == 1, f"no buy on Sunday, venus rule follows trend {tr}")
bot.trend_update(dict(s1, date=mon, btc=110.0, sol=12.0))
check(tr["dca_in"] == 100 and abs(tr["dca_btc"] - 100 * 0.995 / 110) < 1e-12, f"Monday buy {tr}")
check(abs(tr["eq_btc_v"] - tr["eq_btc"]) < 1e-12, "venus record equals rule when direct")
bot.trend_update(dict(s1, date=mon, btc=110.0, sol=12.0))
check(tr["dca_in"] == 100, "no double buy same day")
check("Weekly buying" in bot.trend_record_line() and "Venus-retrograde" in bot.trend_record_line(), "record lines")
bot.state.pop("trend", None)
rx = {"date": "2026-10-10", "btc": 100.0, "sol": 10.0, "avg": 90.0, "hold": True, "sol_date": "2026-10-10"}   # Venus retrograde
m = bot.trend_update(rx)
tr = bot.state["trend"]
check(tr["pos"] == 1 and tr["pos_v"] == 0 and "Venus is retrograde" in m, f"venus overlay cash {tr}")
bot.trend_update(dict(rx, date="2026-10-11", btc=80.0, sol=8.0))
check(abs(tr["eq_btc_v"] - 1.0) < 1e-12 and tr["eq_btc"] < 0.81, f"overlay avoided the drop {tr}")
print("Part C5 baseline + venus ok")

# ---------------- Part C9: momentum paper desk = the backtest's rules, day by day ----------------
import importlib.util as _ilu, random as _rnd
_spec = _ilu.spec_from_file_location("swing_bt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                                                                "stockdesk", "swing_backtest_20261220.py"))
SB = _ilu.module_from_spec(_spec); _spec.loader.exec_module(SB)


def synth_bars(seed, n=420, start="2025-01-01", p0=100.0):
    """Made-up daily (date, open, close) with trends, surges and quiet flags so both setups fire."""
    r = _rnd.Random(seed)
    out, px, d = [], p0, W.date.fromisoformat(start)
    while len(out) < n:
        mode = r.choice(["walk", "walk", "surge_flag", "drop"])
        steps = ([(0.016, 0.01)] * 11 + [(0.0, 0.004)] * 6) if mode == "surge_flag" else \
                [(-0.01, 0.02)] * 8 if mode == "drop" else [(0.002, 0.03)] * 15
        for mu, sd in steps:
            o = px * (1 + r.gauss(0, 0.003))
            px = o * (1 + r.gauss(mu, sd))
            out.append((d.isoformat(), o, px))
            d += W.timedelta(days=1)
    return out[:n]


bars = synth_bars(5)
# 1. the bot's setup formulas give the pack scanner's answers on every day
for t in range(62, len(bars)):
    cl = [b[2] for b in bars[t - 62:t + 1]]
    want = [k for k in SB.SC.find_setups(cl)[0] if k in ("breakout_20d", "bull_flag")]
    if W.momo_setups(cl) != want:
        check(False, f"setup mismatch day {t}: {W.momo_setups(cl)} vs {want}")
        break
else:
    check(True, "")
# 2. running the desk once a day reproduces the backtest's exact trade list and returns
sig = SB.signals(bars)
expected = []
for setup, hold in W.MOMO_RULES:
    busy = -1
    for t in sorted(sig):
        if setup not in sig[t] or t + hold >= len(bars) or t <= busy:
            continue
        busy = t + hold
        expected.append((setup, hold, bars[t][0], round(SB.trade_return(bars, t, hold, SB.SLIP["crypto"]), 12)))
mo = {"last": {}, "open": [], "closed": [], "busy": {}, "counter": 0}
for k in range(62, len(bars)):
    vis = bars[:k + 1] + ([(bars[k + 1][0], bars[k + 1][1], None)] if k + 1 < len(bars) else [])
    W.momo_advance(mo, "BTC-USD", vis)
got = sorted((p["setup"], p["hold"], p["signal_date"], round(p["ret"], 12)) for p in mo["closed"])
check(got == sorted(expected) and len(got) > 20, f"desk trades = backtest trades ({len(got)} vs {len(expected)})")
check(any(s == "bull_flag" for s, *_ in got) and any(s == "breakout_20d" for s, *_ in got), "both setups traded")
p0 = mo["closed"][0]
i0 = [b[0] for b in bars].index(p0["signal_date"])
check(p0["entry_date"] == bars[i0 + 1][0] and abs(p0["entry"] - bars[i0 + 1][1] * 1.0025) < 1e-9
      and p0["exit_date"] == bars[i0 + p0["hold"]][0] and abs(p0["exit"] - bars[i0 + p0["hold"]][2] * 0.9975) < 1e-9,
      f"buy next open, sell close hold days later {p0}")
# 3. a bot that was offline for 9 days catches up to the same answer
mo2 = {"last": {}, "open": [], "closed": [], "busy": {}, "counter": 0}
for k in list(range(62, 200)) + list(range(209, len(bars))):
    vis = bars[:k + 1] + ([(bars[k + 1][0], bars[k + 1][1], None)] if k + 1 < len(bars) else [])
    W.momo_advance(mo2, "BTC-USD", vis)
check(sorted((p["setup"], p["hold"], p["signal_date"], round(p["ret"], 12)) for p in mo2["closed"]) == got,
      "catch-up after downtime")
print(f"Part C9 momentum rules match the backtest ok ({len(got)} trades)")

# ---------------- Part C10: momentum desk in the bot ----------------
coins = {"BTC-USD": synth_bars(5), "ETH-USD": synth_bars(6, p0=3000.0), "SOL-USD": synth_bars(7, p0=150.0)}
def cb_rows(b):   # Coinbase shape, newest first; a partial candle's close is just its latest price
    return [[int(W._day_ts(d)), 0, 0, o, (c if c is not None else o * 1.01), 1] for d, o, c in b][::-1]
def show_day(k, partial=True):   # Coinbase as seen just after day k closed
    for s, attr in (("BTC-USD", "btc"), ("ETH-USD", "eth"), ("SOL-USD", "sol")):
        b = coins[s][:k + 1] + ([(coins[s][k + 1][0], coins[s][k + 1][1], None)] if partial else [])
        setattr(S, attr, cb_rows(b))
def at(k, minute):  # UTC time on day k+1
    return W._day_ts(coins["BTC-USD"][k + 1][0]) + minute * 60
bm = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_momo.json"), log=lambda *a: None)
k0 = 100
show_day(k0)
n7 = len(sent())
bm.maybe_momo(at(k0, 5))
check(len(sent()) == n7 and "start" not in bm.momo_state(), "no run before 00:15 UTC")
bm.maybe_momo(at(k0, 20))
m0 = sent()[n7:]
check(len(m0) == 1 and "Momentum paper desk started" in m0[0]["text"], f"start message {m0}")
check(bm.state["momo"]["start"] == coins["BTC-USD"][k0][0] and bm.state["momo"]["checked"] == coins["BTC-USD"][k0 + 1][0],
      f"start/checked dates {bm.state['momo'].get('start')}")
bm.next_momo_try = 0; bm.maybe_momo(at(k0, 40))
check(len(sent()) == n7 + 1, "once per day")
# Coinbase late with yesterday's candle: no post, not marked done, tries again later
S.btc = cb_rows(coins["BTC-USD"][:k0 + 1])     # day k0+1 shown as finished? no: k0+1 missing entirely
bm.state["momo"]["checked"] = None
bm.next_momo_try = 0
bm.maybe_momo(at(k0 + 1, 20))
check(len(sent()) == n7 + 1 and bm.state["momo"]["checked"] is None and bm.next_momo_try > 0, "waits for the close")
bm.state["momo"]["checked"] = coins["BTC-USD"][k0 + 1][0]
for k in range(k0 + 1, k0 + 80):
    show_day(k)
    bm.next_momo_try = 0
    bm.maybe_momo(at(k, 20))
txt = "\n".join(p["text"] for p in sent()[n7 + 1:])
mo = bm.state["momo"]
check("🟢 Bought" in txt and ("✅ Sold" in txt or "🔻 Sold" in txt) and "Record:" in txt, f"trade messages {txt[:400]}")
check(len(mo["closed"]) >= 5 and all(p["usd"] == 100 for p in mo["closed"]), f"closed trades {len(mo['closed'])}")
check(all(p["astro"].get("moon_phase") and p["astro"].get("btc_mood") in ("up", "down") for p in mo["closed"]),
      "astro + BTC mood saved at each buy")
check({p["sym"] for p in mo["closed"] + mo["open"]} <= set(W.MOMO_SYMBOLS) and len({p["sym"] for p in mo["closed"]}) >= 2,
      "several coins traded")
check(all(abs(p["pnl"] - 100 * p["ret"]) < 1e-9 for p in mo["closed"]), "dollar P&L")
upd("/momo"); n8 = len(sent()); bm.step()
mt = sent()[n8]["text"]
check("Momentum paper desk</b> since" in mt and "backtest +1.80%" in mt and "Just holding since the start" in mt,
      f"/momo text {mt}")
upd("/momo csv"); n9 = len(S.tg_sent); bm.step()
check(any(m == "sendDocument" for m, _ in S.tg_sent[n9:]), "/momo csv sends the file")
mpath = W.export_momo_csv(bm.state, out_dir=tmp)
with open(mpath) as f:
    mr = list(csv.DictReader(f))
check(len(mr) == len(mo["closed"]) and mr[0]["coin"] in ("BTC", "ETH", "SOL") and mr[0]["moon_phase"], f"momo csv {mr[:1]}")
bm.save(); bm2 = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_momo.json"), log=lambda *a: None)
check(len(bm2.momo_state()["closed"]) == len(mo["closed"]) and bm2.momo_state()["busy"] == mo["busy"], "desk persists")
bm2.cfg["momo"] = False; nn = len(sent()); bm2.maybe_momo(at(k0 + 80, 20))
check(len(sent()) == nn, "off switch")
print(f"Part C10 momentum desk in the bot ok ({len(mo['closed'])} closed, {len(mo['open'])} open)")

# ---------------- Part C11: real-money log (/real) ----------------
rb = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_real.json"), log=lambda *a: None)
check(rb.cfg["real_follow"] == "SOL-USD|bull_flag|5" and rb.real_follow_key() == ("SOL-USD", "bull_flag", 5), "default follow")
st = rb.command("/real", [])
check("Real money log" in st and "Following: SOL · Bull flag, 5 days" in st and "no finished trades" in st, f"status {st}")
check("Usage" in rb.command("/real", ["buy", "20"]) and "No real trade is open" in rb.command("/real", ["sell", "1", "2"]),
      "usage and sell-without-buy")
mo = rb.momo_state()
mo["start"] = "2026-12-28"
paper = {"id": 7, "sym": "SOL-USD", "setup": "bull_flag", "hold": 5, "signal_date": "2026-12-29", "signal_close": 190.0,
         "entry_date": "2026-12-30", "exit_date": "2027-01-03", "entry": 200.0, "usd": 100, "astro": {}}
mo["open"].append(paper)
other = dict(paper, id=8, setup="breakout_20d", entry=150.0)
mo["open"].append(other)
r1 = rb.command("/real", ["buy", "$20", "0.0995"])
o = rb.state["real"]["open"]
check("Logged real buy" in r1 and o["paper_id"] == 7 and abs(o["usd_in"] - 20) < 1e-9 and "+0.50% vs paper" in r1,
      f"buy linked to the followed paper trade {r1}")
check("already have a real SOL trade open" in rb.command("/real", ["buy", "20", "0.1"]), "one real trade at a time")
paper.update(exit=210.0, ret=0.05, pnl=5.0); mo["open"].remove(paper); mo["closed"].append(paper)
r2 = rb.command("/real", ["sell", "0.0995", "20.80"])
c = rb.state["real"]["closed"][0]
check(abs(c["ret"] - 0.04) < 1e-9 and abs(c["pnl"] - 0.8) < 1e-9 and "+4.00%" in r2 and "paper: +5.00%" in r2
      and "Gap -1.00%" in r2 and rb.state["real"]["open"] is None, f"sell {r2}")
check("Removed the last real sale" in rb.command("/real", ["undo"]) and rb.state["real"]["open"]["paper_id"] == 7
      and not rb.state["real"]["closed"], "undo sale")
rb.command("/real", ["sell", "0.09", "18.9"])        # sold a bit less than bought: cost scales down
c = rb.state["real"]["closed"][0]
check(abs(c["cost"] - 20 * 0.09 / 0.0995) < 1e-9, f"partial cost basis {c['cost']}")
st2 = rb.command("/real", [])
check("Real record: 1 trade" in st2 and "paper +5.00%" in st2 and "Real minus paper" in st2, f"status after {st2}")
# desk messages nudge only for the followed record
ev_follow = rb.momo_events_text([("open", dict(paper, entry=200.0))])
ev_other = rb.momo_events_text([("open", other)])
check("Your real money" in ev_follow and "/real buy" in ev_follow and "Your real money" not in ev_other, "nudge on followed trade only")
ev_close = rb.momo_events_text([("close", paper)])
check("time to sell your SOL" in ev_close and "/real sell" in ev_close, "nudge on close")
rb.cfg["real_follow"] = ""
check(rb.real_follow_key() is None and "Your real money" not in rb.momo_events_text([("open", dict(paper, entry=200.0))]),
      "follow off")
rb.save(); rb2 = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_real.json"), log=lambda *a: None)
check(len(rb2.real_state()["closed"]) == 1 and rb2.cfg["real_follow"] == "", "real log persists")
upd("/real"); n10 = len(sent()); rb2.step()
check("Real money log" in sent()[n10]["text"], "/real over Telegram")
check("/real buy" in W.HELP, "help lists /real")
print("Part C11 real-money log ok")

# ---------------- Part C12: holidays + big swings ----------------
D = W.date
h25, h26 = W.holidays_for_year(2025), W.holidays_for_year(2026)
check(h25[D(2025, 4, 18)] == "Good Friday" and h25[D(2025, 11, 27)] == "Thanksgiving" and h25[D(2025, 5, 26)] == "Memorial Day"
      and h25[D(2025, 9, 1)] == "Labor Day" and h25[D(2025, 1, 29)] == "Lunar New Year", "2025 holidays")
check(h26[D(2026, 4, 3)] == "Good Friday" and h26[D(2026, 11, 26)] == "Thanksgiving" and h26[D(2026, 1, 19)] == "MLK Day"
      and h26[D(2026, 2, 16)] == "Presidents' Day" and W.holidays_for_year(2024)[D(2024, 3, 29)] == "Good Friday", "2026 holidays")
check(W.holiday_tag("2026-12-27") == ("Christmas", 2) and W.holiday_tag("2026-12-30") == ("New Year's Day", -2)
      and W.holiday_tag("2027-01-04") == ("New Year's Day", 3) and W.holiday_tag("2026-03-10") == ("", None)
      and W.holiday_tag("2026-12-25") == ("Christmas", 0), "holiday windows across the year end")
check(W.holiday_label("Christmas", 2) == "Christmas +2d" and W.holiday_label("Christmas", 0) == "Christmas"
      and W.holiday_label("", None) == "", "labels")
xmas_noon_et = W.datetime(2026, 12, 25, 17, 0, tzinfo=W.timezone.utc).timestamp()
tg_x = W.astro_tags(xmas_noon_et, 40.7069, -74.0113, "America/New_York")
check(tg_x["holiday"] == "Christmas" and tg_x["holiday_day"] == 0, f"astro tags carry the holiday {tg_x}")
# swing log: backfill quietly, then alert only big moves inside a holiday window
def day_bars(pairs):   # [(date, close)] -> (date, open, close)
    return [(d, c, c) for d, c in pairs]
hist = day_bars([("2026-12-08", 100.0), ("2026-12-09", 100.0), ("2026-12-10", 94.0), ("2026-12-11", 94.5),
                 ("2026-12-25", 95.0), ("2026-12-26", 103.0), ("2026-12-27", 103.5)])
sw = {"last": {}, "days": []}
check(W.swing_update(sw, "SOL-USD", hist, 5.0, 3, backfill=True) == [] and len(sw["days"]) == 6
      and sw["last"]["SOL-USD"] == "2026-12-27", "backfill logs without alerts")
big = [r for r in sw["days"] if r["big"]]
check([(r["d"], r["hol"]) for r in big] == [("2026-12-10", ""), ("2026-12-26", "Christmas")], f"big days {big}")
new_day = hist + [("2026-12-28", 103.5, 97.0), ("2026-12-29", 97.0, None)]
al = W.swing_update(sw, "SOL-USD", new_day, 5.0, 3)
check(len(al) == 1 and al[0]["d"] == "2026-12-28" and al[0]["off"] == 3 and al[0]["chg"] < -0.06 and len(sw["days"]) == 7,
      f"live holiday alert {al}")
check(W.swing_update(sw, "SOL-USD", new_day, 5.0, 3) == [] and len(sw["days"]) == 7, "no double logging")
check("Holiday swing" in bm.swing_alert_text(al) and "Christmas +3d" in bm.swing_alert_text(al), "alert text")
# the desk bot from Part C10 logged every day for every coin
per = {s_: len([r for r in bm.state["swings"]["days"] if r["sym"] == s_]) for s_ in W.MOMO_SYMBOLS}
check(set(per.values()) == {179}, f"swing rows per coin {per}")
check(all("holiday" in p["astro"] for p in bm.state["momo"]["closed"]), "desk trades tagged with holidays")
ht = bm.holidays_text()
check("Holiday swings" in ht and "BTC</b> holiday windows" in ht and "other days" in ht and "Desk paper trades bought" in ht,
      f"/holidays text {ht[:300]}")
check("Memorial Day" in ht or "Independence Day" in ht or "Good Friday" in ht or "Juneteenth" in ht or "big 0" in ht,
      "holiday names appear")
mpath2 = W.export_momo_csv(bm.state, out_dir=tmp)
with open(mpath2) as f:
    hdr = next(csv.reader(f))
check("holiday" in hdr and "holiday_day" in hdr, "csv has holiday columns")
rb3 = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_real3.json"), log=lambda *a: None)
rb3.command("/real", ["buy", "20", "0.1"])
check("holiday" in rb3.state["real"]["open"], "real trades tagged")
check("/holidays" in W.HELP and "Holiday window" in bot.astro_text(), "help + /astro holiday group")
print("Part C12 holidays + swings ok")

# ---------------- Part C13: moon phase view + astro on real trades ----------------
check(W.moon_phase_of(xmas_noon_et) == tg_x["moon_phase"], "moon_phase_of matches astro_tags")
rb4 = W.Bot(rpc, tg, state_path=os.path.join(tmp, "state_real4.json"), log=lambda *a: None)
rb4.command("/real", ["buy", "20", "0.1"])
o4 = rb4.state["real"]["open"]
check(o4["astro"]["moon_phase"] in W.PHASES8 and "moon_sign" in o4["astro"] and "holiday" in o4, f"real buy astro {o4}")
rb4.command("/real", ["sell", "0.1", "21"])
check(rb4.state["real"]["closed"][0]["astro"]["moon_phase"] in W.PHASES8, "astro kept on sale")
st4 = rb4.command("/real", [])
check(any(e in st4 for e in W.PHASE_EMOJI.values()), f"phase shown in /real {st4}")
rb4.command("/real", ["undo"])
check(rb4.state["real"]["open"]["astro"]["moon_phase"] in W.PHASES8, "undo keeps astro")
mt = bm.moon_text()
check("Moon phases" in mt and "<pre>" in mt and all(e in mt for e in W.PHASE_EMOJI.values()) and "Desk paper trades by moon phase" in mt,
      f"/moon text {mt[:400]}")
nrows = sum(int(line.split()[-1]) for line in mt.split("<pre>")[1].split("</pre>")[0].splitlines()[1:])
check(nrows == 179, f"every logged BTC day counted once ({nrows})")
check("No daily moves logged yet" in rb4.moon_text() and "Your real trades by moon phase" not in rb4.moon_text(),
      "empty /moon (undo reopened the trade)")
upd("/moon"); n11 = len(sent()); bm.step()
check("Moon phases" in sent()[n11]["text"], "/moon over Telegram")
check("/moon" in W.HELP, "help lists /moon")
print("Part C13 moon view ok")

# ---------------- Part D: astro matches Backtest Lab engine ----------------
ts_list = [1794000000, 1800000000, 1710000000]
py = [[W.longitude(n, ts) for n in ("Moon", "Sun", "Mars", "Venus", "Jupiter")] + [W.moon_angle(ts)] for ts in ts_list]
js = subprocess.run(["node", "-e", f"""
const BT=require('/home/claude/engine-20261107.js'),A=BT.astro;
console.log(JSON.stringify({json.dumps(ts_list)}.map(t=>['Moon','Sun','Mars','Venus','Jupiter'].map(n=>A.longitude(n,t*1000)).concat([A.moonAngle(t*1000)]))));
"""], capture_output=True, text=True).stdout
js = json.loads(js)
for a, b in zip(py, js):
    for x, y in zip(a, b):
        check(abs(((x - y + 180) % 360) - 180) < 1e-6, f"astro mismatch {x} {y}")
tags = W.astro_tags(1794000000, 40.7069, -74.0113, "America/New_York")
js_tags = subprocess.run(["node", "-e", """
const BT=require('/home/claude/engine-20261107.js'),A=BT.astro;
const ms=1794000000*1000; const a=A.moonAngle(ms);
const hrs=A.hoursFor(new Date(ms-5*3600e3).toISOString().slice(0,10),40.7069,-74.0113,'America/New_York');
const m=(ms-A.utcOfLocal(new Date(ms-5*3600e3).toISOString().slice(0,10),0,'America/New_York'))/60000;
const h=hrs[A.hourAt(hrs,m)];
console.log(JSON.stringify({phase:A.PHASES8[Math.floor(((a+22.5)%360)/45)],hour:h.ruler,mars:A.moonAspect('Mars',ms,'all',5,'both')}));
"""], capture_output=True, text=True).stdout
jt = json.loads(js_tags)
check(tags["moon_phase"] == jt["phase"] and tags["hour_ruler"] == jt["hour"], f"tags {tags} vs {jt}")
print("Part D astro ok:", tags)
print(f"\nALL {ok} CHECKS PASSED")
srv.shutdown()
