#!/usr/bin/env python3
"""
fetch_prices_20261107.py — download historical intraday bars as CSVs for Backtest Lab.

Run it on the machine where Hermes runs (it needs internet). Output columns:
  time (unix seconds UTC), open, high, low, close, volume
which Backtest Lab reads directly. Pick the right time zone + session in the lab (see bottom).

SOURCES (all have free options)
  coinbase  Crypto, no account needed. Years of 1m/5m/15m/1h bars.      e.g. BTC-USD, ETH-USD, SOL-USD
  yahoo     Stocks, ETFs, futures, forex. No account. Intraday history is SHORT:
            1m ≈ last 30 days, 5m/15m/30m ≈ last 60 days, 1h ≈ last 2 years.
            e.g. SPY, AAPL, GC=F (gold), CL=F (crude), SI=F (silver), NG=F (nat gas), ES=F (S&P futures), EURUSD=X
            needs:  pip install yfinance
  alpaca    US stocks/ETFs with YEARS of minute bars. Free account at alpaca.markets → paper trading API keys.
            set env ALPACA_KEY_ID and ALPACA_SECRET_KEY

EXAMPLES
  python3 fetch_prices_20261107.py BTC-USD --interval 5m --days 365
  python3 fetch_prices_20261107.py SPY --source alpaca --interval 5m --days 730
  python3 fetch_prices_20261107.py GC=F --interval 15m --days 59
  python3 fetch_prices_20261107.py SPY --interval 1d --days 12500        # daily since 1993, for the moon-phase test
  python3 fetch_prices_20261107.py SPY --interval 5m --days 59 --discord     # also upload the CSV to Discord

  --discord uploads the file through DISCORD_WEBHOOK_URL (same webhook as the astro signals).
  Discord's upload limit (often 10 MB for webhooks) fits about 100k bars; use a bigger interval or fewer days if it fails.
"""
import argparse, csv, json, os, sys, time, uuid, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

UA = "backtest-lab-fetcher/1.0"
INTERVAL_SEC = {"1m": 60, "5m": 300, "15m": 900, "30m": 1800, "1h": 3600, "1d": 86400}

def http_json(url, headers=None):
    h = {"User-Agent": UA, "Accept": "application/json"}
    h.update(headers or {})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** attempt); continue
            raise SystemExit(f"HTTP {e.code} from {url.split('?')[0]}: {e.read()[:300]!r}")
        except urllib.error.URLError:
            time.sleep(2 ** attempt)
    raise SystemExit("Network failed repeatedly; try again later.")

# ---------------- Coinbase (crypto) ----------------
def fetch_coinbase(symbol, interval, start, end):
    gran = INTERVAL_SEC[interval]
    if gran == 1800: raise SystemExit("Coinbase has no 30m bars; use 15m or 1h.")
    rows, t = {}, start
    step = timedelta(seconds=gran * 300)          # 300 candles per request max
    while t < end:
        t2 = min(t + step, end)
        q = urllib.parse.urlencode({"granularity": gran, "start": t.isoformat(), "end": t2.isoformat()})
        data = http_json(f"https://api.exchange.coinbase.com/products/{symbol}/candles?{q}")
        for ts, lo, hi, op, cl, vol in data:          # [time, low, high, open, close, volume]
            rows[int(ts)] = (int(ts), op, hi, lo, cl, vol)
        t = t2
        progress(t, start, end)
        time.sleep(0.15)
    return [rows[k] for k in sorted(rows)]

# ---------------- Yahoo (stocks, ETFs, futures, FX) ----------------
def fetch_yahoo(symbol, interval, start, end):
    try:
        import yfinance as yf
    except ImportError:
        raise SystemExit("Yahoo source needs:  pip install yfinance")
    if interval == "1d":                          # decades of daily history; adjusted for splits + dividends
        df = yf.Ticker(symbol).history(interval="1d", start=start, end=end, auto_adjust=True)
        if df.empty: raise SystemExit(f"Yahoo returned no daily data for {symbol}.")
        return [(int(idx.timestamp()), r["Open"], r["High"], r["Low"], r["Close"], r.get("Volume", 0)) for idx, r in df.iterrows()]
    limits = {"1m": 29, "5m": 59, "15m": 59, "30m": 59, "1h": 729}
    oldest = datetime.now(timezone.utc) - timedelta(days=limits[interval])
    if start < oldest:
        print(f"Note: Yahoo only keeps ~{limits[interval]} days of {interval} bars; starting {oldest:%Y-%m-%d}.", file=sys.stderr)
        start = oldest
    chunk = timedelta(days=7 if interval == "1m" else 59 if interval != "1h" else 729)
    rows, t, tk = {}, start, yf.Ticker(symbol)
    while t < end:
        t2 = min(t + chunk, end)
        df = tk.history(interval=interval, start=t, end=t2, prepost=False, auto_adjust=False)
        for idx, r in df.iterrows():
            ts = int(idx.timestamp())
            rows[ts] = (ts, r["Open"], r["High"], r["Low"], r["Close"], r.get("Volume", 0))
        t = t2
        progress(t, start, end)
    if not rows: raise SystemExit(f"Yahoo returned no data for {symbol}. Check the ticker (futures end in =F, forex in =X).")
    return [rows[k] for k in sorted(rows)]

# ---------------- Alpaca (US stocks, long history) ----------------
def fetch_alpaca(symbol, interval, start, end):
    kid, sec = os.environ.get("ALPACA_KEY_ID"), os.environ.get("ALPACA_SECRET_KEY")
    if not kid or not sec: raise SystemExit("Set ALPACA_KEY_ID and ALPACA_SECRET_KEY (free paper-trading keys from alpaca.markets).")
    tf = {"1m": "1Min", "5m": "5Min", "15m": "15Min", "30m": "30Min", "1h": "1Hour", "1d": "1Day"}[interval]
    end = min(end, datetime.now(timezone.utc) - timedelta(minutes=16))   # free feed: no last 15 min
    rows, token = [], None
    while True:
        q = {"timeframe": tf, "start": start.isoformat().replace("+00:00", "Z"), "end": end.isoformat().replace("+00:00", "Z"),
             "limit": 10000, "adjustment": "all", "feed": os.environ.get("ALPACA_FEED", "iex")}
        if token: q["page_token"] = token
        data = http_json(f"https://data.alpaca.markets/v2/stocks/{symbol}/bars?" + urllib.parse.urlencode(q),
                         {"APCA-API-KEY-ID": kid, "APCA-API-SECRET-KEY": sec})
        for b in data.get("bars") or []:
            ts = int(datetime.fromisoformat(b["t"].replace("Z", "+00:00")).timestamp())
            rows.append((ts, b["o"], b["h"], b["l"], b["c"], b["v"]))
        if rows: progress(datetime.fromtimestamp(rows[-1][0], timezone.utc), start, end)
        token = data.get("next_page_token")
        if not token: break
    return rows

# ---------------- helpers ----------------
def progress(t, start, end):
    span = (end - start).total_seconds() or 1
    pct = max(0, min(100, (t - start).total_seconds() / span * 100))
    print(f"\r  {pct:5.1f}%", end="", file=sys.stderr, flush=True)

def guess_source(symbol):
    if "=" in symbol or "^" in symbol: return "yahoo"
    if symbol.upper().endswith(("-USD", "-USDC", "-USDT", "-EUR", "-BTC")): return "coinbase"
    if os.environ.get("ALPACA_KEY_ID"): return "alpaca"
    return "yahoo"

def write_csv(path, rows, daily=False, tz="America/New_York"):
    zone = None
    if daily:
        from zoneinfo import ZoneInfo
        zone = ZoneInfo(tz)
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["date" if daily else "time", "open", "high", "low", "adj close" if daily else "close", "volume"])
        for ts, o, h, l, c, v in rows:
            stamp = datetime.fromtimestamp(ts, zone).strftime("%Y-%m-%d") if daily else ts
            w.writerow([stamp, f"{float(o):.6g}", f"{float(h):.6g}", f"{float(l):.6g}", f"{float(c):.6g}", f"{float(v or 0):.8g}"])

def discord_upload(path, note):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url: print("DISCORD_WEBHOOK_URL not set; skipped upload.", file=sys.stderr); return
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\nContent-Type: application/json\r\n\r\n"
            f"{json.dumps({'content': note})}\r\n--{b}\r\nContent-Disposition: form-data; name=\"files[0]\"; "
            f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: text/csv\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}", "User-Agent": UA})
    try:
        urllib.request.urlopen(req, timeout=60).read(); print("Uploaded to Discord.", file=sys.stderr)
    except urllib.error.HTTPError as e:
        print(f"Discord upload failed (HTTP {e.code}). The file may be too large; try a bigger interval or fewer days.", file=sys.stderr)

LAB_HINT = {
    "daily":    "Daily file: load it in Backtest Lab's 'Moon phase test on daily data' card (not the intraday loader).",
    "coinbase": "Crypto trades 24/7: in Backtest Lab set time zone UTC (or yours), session 00:00–23:59, flat 23:55.",
    "yahoo":    "Stocks/ETFs: New York, 09:30–16:00. Futures (=F): Chicago time zone; e.g. session 08:30–15:15 for the day session.",
    "alpaca":   "Stocks/ETFs: New York, 09:30–16:00 (pre/after-hours bars are outside the session and ignored).",
}

def main():
    ap = argparse.ArgumentParser(description="Download intraday bars for Backtest Lab.")
    ap.add_argument("symbol")
    ap.add_argument("--source", choices=["auto", "coinbase", "yahoo", "alpaca"], default="auto")
    ap.add_argument("--interval", choices=list(INTERVAL_SEC), default="5m")
    ap.add_argument("--days", type=int, default=180)
    ap.add_argument("--out", default="price_data")
    ap.add_argument("--discord", action="store_true")
    a = ap.parse_args()
    src = guess_source(a.symbol) if a.source == "auto" else a.source
    end = datetime.now(timezone.utc).replace(second=0, microsecond=0)
    start = end - timedelta(days=a.days)
    print(f"{a.symbol}: {a.interval} bars from {src}, {start:%Y-%m-%d} → {end:%Y-%m-%d}", file=sys.stderr)
    rows = {"coinbase": fetch_coinbase, "yahoo": fetch_yahoo, "alpaca": fetch_alpaca}[src](a.symbol, a.interval, start, end)
    print("", file=sys.stderr)
    if not rows: raise SystemExit("No bars returned.")
    os.makedirs(a.out, exist_ok=True)
    first = datetime.fromtimestamp(rows[0][0], timezone.utc); last = datetime.fromtimestamp(rows[-1][0], timezone.utc)
    safe = a.symbol.replace("=", "").replace("^", "").replace("/", "-")
    path = os.path.join(a.out, f"{safe}_{a.interval}_{first:%Y%m%d}-{last:%Y%m%d}.csv")
    write_csv(path, rows, daily=(a.interval == "1d"), tz="UTC" if src == "coinbase" else "America/New_York")
    hint = LAB_HINT["daily"] if a.interval == "1d" else LAB_HINT[src]
    print(f"Saved {len(rows):,} bars → {path}\n{hint}", file=sys.stderr)
    if a.discord:
        discord_upload(path, f"📈 {a.symbol} {a.interval} bars {first:%Y-%m-%d} → {last:%Y-%m-%d} ({len(rows):,} bars). {hint}")

if __name__ == "__main__":
    main()
