#!/usr/bin/env python3
"""Offline checks for orb_backtest_20261219.py, on the pack's own TSLA fixture (60 days to Oct 19 2026)."""
import datetime
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orb_backtest_20261219 as OB  # noqa: E402

FIX = os.path.join(OB.PACK, "tests", "fixtures", "trader-timemachine")
NOW = datetime.datetime(2026, 10, 19, 14, 20)       # 10:20 AM ET, as in the pack's example
BEFORE = "2026-10-19"


class ORB(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ss = OB.load_sessions("TSLA", FIX, None, NOW, BEFORE)

    def test_sessions(self):
        self.assertEqual(len(self.ss), 59)

    def test_pack_version_matches_the_pack(self):
        # the pack's README: fired 33 times, 13 hit the target, 15 the stop, 5 neither
        ours = [OB.trade_on_day(D, OB.PACK_VERSION, real=False) for _, D in self.ss]
        ours = [t for t in ours if t]
        rule = {"setup": "orb", "or_minutes": 15, "stop_rule": "or_mid", "target_r": 1.0}
        theirs = OB.TM.history_replay(self.ss, rule, OB.FLAT_BAR)
        self.assertEqual((len(ours), theirs["triggered"]), (33, 33))
        self.assertEqual([t["outcome"] for t in ours], [t["outcome"] for t in theirs["trades"]])
        self.assertEqual(sum(t["outcome"] == "target" for t in ours), 13)
        self.assertEqual(sum(t["outcome"] == "stop" for t in ours), 15)
        for a, b in zip(ours, theirs["trades"]):
            self.assertAlmostEqual(a["R"], b["R"], places=2)

    def test_real_fills_cost_more(self):
        v = dict(OB.PACK_VERSION, cutoff="15:30")
        pack = [OB.trade_on_day(D, OB.PACK_VERSION, real=False) for _, D in self.ss]
        real = [OB.trade_on_day(D, v, real=True) for _, D in self.ss]
        pairs = [(p, r) for p, r in zip(pack, real) if p and r]
        self.assertTrue(len(pairs) >= 25)
        self.assertLess(sum(r["R"] for _, r in pairs), sum(p["R"] for p, _ in pairs))

    def test_gap_through_stop_fills_at_open(self):
        bar = lambda o, h, l, c: {"o": o, "h": h, "l": l, "c": c}
        D = [bar(100, 101, 99, 100.5)] * 3 + [bar(100.5, 102, 100.4, 101.6)] + [bar(101.7, 101.8, 101.2, 101.5)] + \
            [bar(98.0, 98.5, 97.5, 98.2)] + [bar(98, 98, 98, 98)] * 72
        t = OB.trade_on_day(D, {"stop": "or_mid", "target_r": 1.0, "cutoff": "15:30"})
        self.assertEqual(t["outcome"], "stop")
        e = 101.7 * (1 + OB.SLIP)
        self.assertAlmostEqual(t["R"], (98.0 * (1 - OB.SLIP) - e) / (e - 100.0), places=9)
        self.assertLess(t["R"], -1.0)       # a gap loses more than 1R

    def test_full_run_and_report(self):
        doc = OB.run(["TSLA"], offline=FIX, now_utc=NOW, before=BEFORE, log=lambda *a: None)
        self.assertEqual(doc["days"], 59)
        self.assertEqual(len(doc["results"]), len(OB.VARIANTS) + 1)
        r0 = doc["results"][0]["groups"]["stocks"]
        self.assertGreater(r0["all"]["n"], 10)
        self.assertIn("control_R", r0["all"])
        self.assertFalse(r0["passes"])      # one stock can't reach 100 trades per half
        txt = OB.report(doc)
        self.assertIn("Pack's own version", txt)
        self.assertIn("random-day control", txt)


if __name__ == "__main__":
    unittest.main(verbosity=1)
