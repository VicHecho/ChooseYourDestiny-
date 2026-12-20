#!/usr/bin/env python3
"""Offline checks for swing_backtest_20261220.py on synthetic Yahoo-style daily data."""
import gzip
import json
import math
import os
import random
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import swing_backtest_20261220 as SB  # noqa: E402

DAY = 86400
T0 = 1609770600          # 2021-01-04 14:30 UTC = 9:30 AM New York


def yahoo_json(sym, opens, closes, t0=T0):
    ts = [t0 + i * DAY for i in range(len(closes))]
    return json.dumps({"chart": {"result": [{"meta": {"symbol": sym}, "timestamp": ts,
                                             "indicators": {"quote": [{"open": opens, "close": closes}]}}],
                                 "error": None}})


def wavy(n, seed):
    rng = random.Random(seed)
    c, out = 100.0, []
    for i in range(n):
        c *= math.exp(0.02 * math.sin(i / 9.0) + rng.gauss(0, 0.02))
        out.append(round(c, 4))
    return out


class Swing(unittest.TestCase):
    def test_parse_uses_new_york_day_and_drops_the_live_bar(self):
        bars = SB.parse_daily(yahoo_json("AAA", [10, 11, 12], [10.5, 11.5, 12.5]), "AAA")
        self.assertEqual([b[0] for b in bars], ["2021-01-04", "2021-01-05"])
        self.assertEqual(bars[0][1:], (10.0, 10.5))

    def test_trade_return(self):
        bars = [("d%d" % i, 100.0 + i, 100.5 + i) for i in range(30)]
        r = SB.trade_return(bars, 3, 5, 0.0005)
        self.assertAlmostEqual(r, (108.5 * 0.9995) / (104.0 * 1.0005) - 1, places=12)

    def test_signals_are_the_packs_setups(self):
        closes = [100.0] * 62 + [101.0]                 # last close above the 20 before it
        bars = [("d%d" % i, c, c) for i, c in enumerate(closes)]
        sig = SB.signals(bars)
        self.assertIn("breakout_20d", sig[62])
        self.assertEqual(sig[62], SB.SC.find_setups(closes[-SB.LOOKBACK:])[0])

    def test_one_trade_at_a_time(self):
        closes = [100 * 1.01 ** i for i in range(200)]   # a new 20-day high every day
        bars = [("2022-%03d" % i, c * 0.999, c) for i, c in enumerate(closes)]
        rows = [r for r in SB.run_symbol("AAA", bars, random.Random(1)) if r["setup"] == "breakout_20d"]
        for hold in SB.HOLDS:
            ds = [int(r["date"][5:]) for r in rows if r["hold"] == hold]
            self.assertTrue(ds and all(b - a > hold for a, b in zip(ds, ds[1:])), (hold, ds[:5]))

    def test_run_and_report_offline(self):
        tmp = tempfile.mkdtemp()
        for sym, seed in (("AAA", 1), ("BTC-USD", 2)):
            c = wavy(900, seed)
            o = [c[0]] + c[:-1]
            with gzip.open(os.path.join(tmp, "%s-10y1d.json.gz" % sym), "wt") as f:
                f.write(yahoo_json(sym, o, c))
        doc = SB.run(["AAA", "BTC-USD", "NOPE"], offline=tmp, log=lambda *a: None)
        self.assertIn("NOPE", doc["errors"])
        self.assertEqual(len(doc["table"]), 2 * len(SB.SETUPS) * len(SB.HOLDS))
        self.assertTrue(any(r["all"]["n"] for r in doc["table"] if r["group"] == "crypto"))
        self.assertFalse(any(r["passes"] for r in doc["table"]))      # far too few trades per half
        txt = SB.report(doc)
        self.assertIn("20-day closing-high breakout, 5 days", txt)
        self.assertIn("random days", txt)
        self.assertIn("Passing: none", txt)


if __name__ == "__main__":
    unittest.main(verbosity=1)
