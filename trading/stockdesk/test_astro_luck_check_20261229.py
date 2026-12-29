#!/usr/bin/env python3
"""Tests for astro_luck_check_20261229.py (synthetic data only; the real run needs the VPS cache)."""
import datetime
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import astro_luck_check_20261229 as A  # noqa: E402
from test_crypto_momentum_check_20261220 import bars_for  # noqa: E402

DAYS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def fake_tagger(day):
    """Only the day ruler varies (by weekday); everything else is constant."""
    d = datetime.date.fromisoformat(day)
    return {"moon_phase": "Full Moon", "moon_sign": "Aries", "day_ruler": DAYS[d.toordinal() % 7],
            "mercury_rx": False, "venus_rx": False, "moon_mars": "", "moon_jupiter": "", "moon_venus": "",
            "holiday": "", "holiday_day": None}


def synth_trades(planted, seed=3):
    """Four rows of trades 2017-2026; when `planted`, trades entered on Mars days return +5 % more."""
    rng = random.Random(seed)
    out = {}
    for row in A.ROWS:
        rows = []
        d = datetime.date(2017, 1, 3)
        while d < datetime.date(2026, 12, 1):
            day = d.isoformat()
            ret = rng.gauss(0.01, 0.02)
            if planted and fake_tagger(day)["day_ruler"] == "Mars":
                ret += 0.05
            rows.append({"date": day, "entry": day, "ret": ret, "control": rng.gauss(0.005, 0.005),
                         "half": "early" if day < "2023-01-01" else "late"})
            d += datetime.timedelta(days=rng.choice((3, 4, 5)))
        out[row] = rows
    return out


class AstroLuckCheck(unittest.TestCase):
    def test_conditions_fixed(self):
        conds = A.conditions()
        n = 44 + 3 * A.HAS_HOLIDAYS                  # 8 phases, 12 signs, 7 day rulers, 2 retrogrades, 15 aspects, 3 holiday
        self.assertEqual(len(conds), n)
        self.assertEqual(len({c[0] for c in conds}), n)

    def test_shifts_avoid_slow_cycles(self):
        self.assertTrue(A.lines_up(730))              # 2 years: holidays line up
        self.assertTrue(A.lines_up(116))              # one Mercury retrograde cycle
        self.assertTrue(A.lines_up(584))              # one Venus retrograde cycle
        self.assertFalse(A.lines_up(200))
        self.assertGreater(sum(not A.lines_up(s) for s in range(30, 1501)), 100)

    def test_planted_slow_effect_found(self):
        """A retrograde-style effect (a long period every ~116 days) is found and survives the date shift."""
        def tagger(day):
            t = fake_tagger(day)
            t["day_ruler"] = "Sun"
            t["mercury_rx"] = (datetime.date.fromisoformat(day).toordinal() % 116) < 21
            return t
        rng = random.Random(9)
        trades = synth_trades(False)
        for rows in trades.values():
            for r in rows:
                if tagger(r["entry"])["mercury_rx"]:
                    r["ret"] += 0.05
        doc = A.run(trades, tagger=tagger, shifts=40, log=None)
        self.assertIn("breakout_20d|5|only|mercury_rx", doc["stand_out"])

    def test_planted_effect_found_and_stands_out(self):
        doc = A.run(synth_trades(True), tagger=fake_tagger, shifts=40, log=None)
        self.assertIn("breakout_20d|5|only|day_ruler=Mars", doc["passing"])
        self.assertTrue(doc["beats_luck"])
        self.assertIn("breakout_20d|5|only|day_ruler=Mars", doc["stand_out"])
        self.assertIn("VERDICT: real data beats 95%", A.report(doc, "synthetic"))

    def test_no_effect_is_luck(self):
        doc = A.run(synth_trades(False), tagger=fake_tagger, shifts=40, log=None)
        self.assertFalse(doc["stand_out"])
        self.assertIn("VERDICT", A.report(doc, "synthetic"))

    def test_real_tags_and_trades_on_synthetic_prices(self):
        data = {s: bars_for(i + 1) for i, s in enumerate(A.CM.COINS)}
        trades = A.collect(data)
        self.assertEqual(set(trades), set(A.ROWS))
        self.assertTrue(all(len(v) > 20 for v in trades.values()))
        t = trades[("breakout_20d", 5)][0]
        self.assertEqual(t["entry"], (datetime.date.fromisoformat(t["date"]) + datetime.timedelta(days=1)).isoformat())
        tags = A.tags_for("2026-12-25")
        if A.HAS_HOLIDAYS:
            self.assertEqual(tags["holiday"], "Christmas")
        self.assertIn(tags["moon_phase"], ("New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full Moon",
                                           "Waning Gibbous", "Last Quarter", "Waning Crescent"))
        doc = A.run(trades, shifts=5, log=None)
        self.assertEqual(doc["tests"], 8 * len(A.conditions()))
        self.assertEqual(len(doc["shift_counts"]), 5)

    def test_high_cost(self):
        self.assertAlmostEqual(A.high_cost(0.0), (1 - 0.006) / (1 - 0.0025) * 1.0025 / 1.006 - 1)
        self.assertLess(A.high_cost(0.02), 0.02)


if __name__ == "__main__":
    unittest.main(verbosity=1)
