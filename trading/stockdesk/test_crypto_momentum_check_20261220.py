#!/usr/bin/env python3
"""Offline checks for crypto_momentum_check_20261220.py on synthetic daily bars."""
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crypto_momentum_check_20261220 as CM  # noqa: E402
import swing_backtest_20261220 as SB  # noqa: E402
from test_swing_backtest_20261220 import wavy  # noqa: E402


def bars_for(seed, n=1500, start=2017):
    c = wavy(n, seed)
    o = [c[0]] + c[:-1]
    d0 = __import__("datetime").date(start, 1, 1)
    return [((d0 + __import__("datetime").timedelta(days=i)).isoformat(), o[i], c[i]) for i in range(n)]


DATA = {"BTC-USD": bars_for(1), "ETH-USD": bars_for(2), "SOL-USD": bars_for(3)}


class Check(unittest.TestCase):
    def test_default_settings_are_the_packs(self):
        c = [b[2] for b in DATA["ETH-USD"]]
        for t in range(SB.LOOKBACK - 1, len(c)):
            tags, _ = SB.SC.find_setups(c[t - SB.LOOKBACK + 1:t + 1])
            for s in CM.SETUPS:
                self.assertEqual(CM.fires(c, t, s, CM.DEFAULT[s]), s in tags, (s, t))

    def test_same_trades_as_the_swing_backtest(self):
        rows = SB.run_symbol("ETH-USD", DATA["ETH-USD"], random.Random(1))
        for s in CM.SETUPS:
            for h in CM.HOLDS:
                ours = CM.trades("ETH-USD", DATA["ETH-USD"], s, CM.DEFAULT[s], h, CM.BASE_SLIP, random.Random(2))
                theirs = [r for r in rows if r["setup"] == s and r["hold"] == h]
                self.assertEqual([(r["date"], round(r["ret"], 12)) for r in ours],
                                 [(r["date"], round(r["ret"], 12)) for r in theirs])

    def test_basket_groups_by_day(self):
        rows = [{"date": "2021-01-05", "ret": 0.1, "control": 0.0}, {"date": "2021-01-05", "ret": 0.3, "control": 0.1},
                {"date": "2021-01-09", "ret": -0.1, "control": 0.0}]
        b = CM.basket(rows)
        self.assertEqual([r["date"] for r in b], ["2021-01-05", "2021-01-09"])
        self.assertAlmostEqual(b[0]["ret"], 0.2)
        self.assertAlmostEqual(b[0]["control"], 0.05)

    def test_trend_days(self):
        btc = [("d%03d" % i, 1.0, 100.0 + i) for i in range(60)] + [("d%03d" % (60 + i), 1.0, 50.0) for i in range(5)]
        hd = CM.btc_hold_days(btc)
        self.assertTrue(hd["d059"])
        self.assertFalse(hd["d064"])
        self.assertNotIn("d048", hd)

    def test_full_check_and_report(self):
        table = CM.check(DATA)
        self.assertEqual(len(table), len(CM.SETUPS) * len(CM.HOLDS))
        for r in table:
            self.assertEqual(set(r["checks"]), {"one_decision_per_day", "higher_costs", "beyond_trend_rule",
                                                "not_fragile", "most_years"})
            self.assertEqual(r["ready_for_paper"], all(r["checks"].values()))
        txt = CM.report(table, {s: (b[0][0], b[-1][0], len(b)) for s, b in DATA.items()})
        self.assertIn("20-day breakout, 5 days", txt)
        self.assertIn("beyond the trend rule", txt)
        self.assertIn("Ready for paper:", txt)


if __name__ == "__main__":
    unittest.main(verbosity=1)
