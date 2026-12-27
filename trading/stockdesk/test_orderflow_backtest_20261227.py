#!/usr/bin/env python3
"""Offline checks for orderflow_backtest_20261227.py on synthetic Binance monthly kline files."""
import datetime
import io
import math
import os
import random
import sys
import tempfile
import unittest
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orderflow_backtest_20261227 as OF  # noqa: E402


def make_month(sym, y, m, rng, price, micro=False, header=False):
    rows = ["open_time,open,high,low,close,volume,close_time,qav,trades,taker_base,taker_quote,ignore"] if header else []
    d = datetime.date(y, m, 1)
    while d.month == m:
        t = int(datetime.datetime(d.year, d.month, d.day, tzinfo=datetime.timezone.utc).timestamp())
        ts = t * (10 ** 6 if micro else 10 ** 3)
        o = price
        price *= math.exp(rng.gauss(0.001, 0.03))
        v = rng.uniform(1000, 2000)
        tb = v * rng.uniform(0.4, 0.6)
        rows.append("%d,%.6f,%.6f,%.6f,%.6f,%.4f,%d,0,10,%.4f,0,0" % (ts, o, max(o, price), min(o, price), price, v,
                                                                     ts + 1, tb))
        d += datetime.timedelta(days=1)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("%s-1d-%04d-%02d.csv" % (sym, y, m), "\n".join(rows) + "\n")
    return buf.getvalue(), price


class OrderFlow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp()
        rng = random.Random(7)
        for sym, start in (("BTCUSDT", (2021, 1)), ("ETHUSDT", (2021, 1)), ("SOLUSDT", (2021, 6))):
            price, (y, m) = 100.0, start
            while (y, m) <= (2025, 3):
                blob, price = make_month(sym, y, m, rng, price, micro=(y >= 2025), header=(y, m) == (2022, 2))
                with open(os.path.join(cls.dir, "%s-1d-%04d-%02d.zip" % (sym, y, m)), "wb") as f:
                    f.write(blob)
                y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        cls.data = {s: OF.load(s, offline=cls.dir, until=(2025, 3)) for s in OF.COINS}

    def test_parse_both_time_units_and_header(self):
        btc = self.data["BTCUSDT"]
        dates = [b[0] for b in btc]
        self.assertEqual(dates[0], "2021-01-01")
        self.assertIn("2022-02-01", dates)            # the month with a header row
        self.assertIn("2025-01-01", dates)            # microsecond timestamps
        self.assertEqual(dates[-1], "2025-03-31")
        self.assertEqual(len(dates), len(set(dates)))
        self.assertTrue(all(0.39 < b[3] < 0.61 for b in btc))

    def test_months_and_last_complete_month(self):
        self.assertEqual(OF.last_complete_month(datetime.date(2026, 12, 27)), (2026, 11))
        self.assertEqual(OF.last_complete_month(datetime.date(2027, 1, 3)), (2026, 12))
        ms = list(OF.months((2017, 10)))
        self.assertEqual(ms, [(2017, 8), (2017, 9), (2017, 10)])

    def test_ranks(self):
        bars = [("d%03d" % i, 1.0, 1.0, i / 1000.0) for i in range(100)]   # rising buy pressure
        rk = OF.ranks(bars)
        self.assertIsNone(rk[OF.RANK_DAYS - 1])
        self.assertEqual(rk[OF.RANK_DAYS], 100.0)
        bars[95] = ("x", 1.0, 1.0, -1.0)
        self.assertEqual(OF.ranks(bars)[95], 0.0)

    def test_one_trade_at_a_time_and_controls(self):
        bars = self.data["BTCUSDT"]
        rows = OF.run_signal("BTCUSDT", bars, lambda t: True, 5, OF.SLIP, random.Random(1))
        idx = {b[0]: i for i, b in enumerate(bars)}
        gaps = [idx[b["date"]] - idx[a["date"]] for a, b in zip(rows, rows[1:])]
        self.assertTrue(gaps and min(gaps) == 6)
        self.assertTrue(all(r["control"] is not None for r in rows))

    def test_full_run_and_report(self):
        table = OF.run(self.data)
        self.assertEqual(len([r for r in table if r["test"] == "A"]), len(OF.SIGNALS_A) * len(OF.HOLDS))
        self.assertEqual(len([r for r in table if r["test"] == "B"]), len(OF.SETUPS_B) * len(OF.HOLDS))
        for r in table:
            if r["test"] == "B":
                self.assertLessEqual(r["buyers_in_control"]["trades"], r["every_time"]["trades"] + 5)
        spans = {s: (b[0][0], b[-1][0], len(b)) for s, b in self.data.items()}
        txt = OF.report(table, spans)
        self.assertIn("A. BUY PRESSURE ALONE", txt)
        self.assertIn("Strong buyers (rank 80+), 5 days", txt)
        self.assertIn("filter adds", txt)
        self.assertIn("Passing:", txt)

    def test_luck_check(self):
        luck = OF.luck_check(self.data, n=3)
        self.assertEqual(len(luck["passes_per_shuffle"]), 3)
        self.assertEqual(len(luck["row_pass_share"]), (len(OF.SIGNALS_A) + len(OF.SETUPS_B)) * len(OF.HOLDS))
        table = OF.run(self.data)
        txt = OF.report(table, {s: (b[0][0], b[-1][0], len(b)) for s, b in self.data.items()}, luck)
        self.assertIn("LUCK CHECK: with buy pressure shuffled at random 3 times", txt)
        self.assertIn("VERDICT:", txt)
        prices_before = [b[2] for b in self.data["BTCUSDT"]]
        OF.luck_check(self.data, n=1)
        self.assertEqual(prices_before, [b[2] for b in self.data["BTCUSDT"]])   # shuffling never touches the data


if __name__ == "__main__":
    unittest.main(verbosity=1)
