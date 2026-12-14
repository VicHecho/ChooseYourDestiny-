import json, statistics as st, random, importlib.util, sys
G = json.load(open("candle_grid_20261213.json")); B = G["bench"]; R = G["grid"]
bt, bte = B["train"]["sharpe"], B["test"]["sharpe"]
print(f"Benchmark Sharpe train {bt:.2f} / test {bte:.2f}\n")
print("== Summary per setup and framing (108 grid cells each)")
print("setup   frame | median entries train/test | cells beating benchmark Sharpe: train / test / both | median Sharpe train/test | median worst drop train/test")
for kind in ("engulf", "pin", "inside"):
    for fr in ("B", "A"):
        g = [r for r in R if r["kind"] == kind and r["framing"] == fr]
        ok = [r for r in g if r["n_tr"] >= 30]
        both = sum(r["tr_sh"] > bt and r["te_sh"] > bte for r in g)
        print(f"{kind:7s} {fr}     | {st.median(r['n_tr'] for r in g):4.0f} / {st.median(r['n_te'] for r in g):3.0f}"
              f"  (cells with 30+ train entries: {len(ok)}) | {sum(r['tr_sh']>bt for r in g):3d} / {sum(r['te_sh']>bte for r in g):3d} / {both:3d}"
              f" | {st.median(r['tr_sh'] for r in g):.2f} / {st.median(r['te_sh'] for r in g):.2f}"
              f" | {st.median(r['tr_mdd'] for r in g):.0%} / {st.median(r['te_mdd'] for r in g):.0%}")
print("\n== Walk-forward: best cell chosen on TRAIN Sharpe (30+ train entries), then its TEST result")
order = {"N": (3, 5, 10), "tol": ("1%", "2%", "3%", "0.5xATR", "1.0xATR", "2.0xATR")}
for kind in ("engulf", "pin", "inside"):
    for fr in ("B", "A"):
        g = [r for r in R if r["kind"] == kind and r["framing"] == fr and r["n_tr"] >= 30]
        if not g: print(f"{kind} {fr}: no cell has 30+ train entries"); continue
        b = max(g, key=lambda r: r["tr_sh"])
        # neighbours: one step in N, tolerance (within same type), threshold; same volume flag
        def step(lst, v, d):
            i = lst.index(v) + d; return lst[i] if 0 <= i < len(lst) else None
        ths = sorted({r["th"] for r in R if r["kind"] == kind})
        tols = [t for t in order["tol"] if t.endswith("%") == b["tol"].endswith("%")]
        nb = []
        for key, lst in (("N", list(order["N"])), ("tol", tols), ("th", ths)):
            for d in (-1, 1):
                v = step(lst, b[key], d)
                if v is None: continue
                m = [r for r in R if r["kind"] == kind and r["framing"] == fr and r["vol"] == b["vol"]
                     and all(r[k] == (v if k == key else b[k]) for k in ("N", "tol", "th"))]
                nb += m
        worst_nb = min(r["tr_sh"] for r in nb)
        collapse = worst_nb < bt or worst_nb < 0.5 * b["tr_sh"]
        print(f"{kind:7s} {fr}: N={b['N']} tol={b['tol']} th={b['th']} vol={b['vol']} | train Sharpe {b['tr_sh']:.2f} ({b['n_tr']} entries) "
              f"-> TEST Sharpe {b['te_sh']:.2f} CAGR {b['te_cagr']:+.0%} MDD {b['te_mdd']:.0%} ({b['n_te']} entries) | "
              f"neighbour train Sharpe {min(r['tr_sh'] for r in nb):.2f}..{max(r['tr_sh'] for r in nb):.2f}{'  ⚠ COLLAPSES' if collapse else ''}")
