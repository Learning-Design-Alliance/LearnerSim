"""
Chunking's open spurt-size check (traces/chunking_B07_audit.md, finding 3). Simulator only, spent seed 0,
N = 1,500 (the size P10 is read at), base defaults; reads no corpus.

The audit's closed form says logit(pK) rises by TAKEOVER = .12 per composite attempt, so across a formation crossing
the chunked-route share should rise by about .03 (n + 1) for n attempts per window, and the spurt by g x that, g the
chunked-versus-worked accuracy gap (assumed .42 from an older trace): about .025 at n = 1. The base reads .004-.013.
This trace measures, on exactly P10's events and windows (patterns.p10_chunks), the per-window attempt count n, the
route share before and after (r_b, r_a), and the accuracy by route, and decomposes the observed spurt exactly:

    spurt = (r_a - r_b) x g_a  +  [before-window terms]        (pooled over events, see `decompose`)

Rule and verdicts: README.md, section "Chunking flies flagged", written before this ran.

    OMP_NUM_THREADS=1 python3 traces/chunk_spurt_trace.py [seed] > out/audit/chunk-spurt-trace-s0.json
"""
from __future__ import annotations

import json
import os
import sys
import time

STUDY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, STUDY)
import numpy as np  # noqa: E402
import world as W  # noqa: E402

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
assert seed in (0, 1, 2), "spent seeds only"
import patterns as P  # noqa: E402

t0 = time.time()
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    W.school_day(w)
lg = W.logs(w)
p10 = P.p10_chunks(lg, w)

m = lg["hyper"] >= 0
i, e, day = lg["learner"][m].astype(int), lg["hyper"][m].astype(int), lg["day"][m].astype(int)
y, ro = lg["correct"][m].astype(float), lg["route"][m].astype(bool)
order = np.lexsort((day, e, i))
i, e, day, y, ro = i[order], e[order], day[order], y[order], ro[order]
key = i * 64 + e
starts = np.searchsorted(key, np.arange(W.N_LEARNERS * 64))
ev = []
for li, ei in zip(*np.nonzero(w.chunk_day >= 30)):
    cd = w.chunk_day[li, ei]
    k = li * 64 + ei
    s, t = starts[k], starts[k + 1] if k + 1 < len(starts) else len(key)
    dd, yy, rr = day[s:t], y[s:t], ro[s:t]
    b, a = (dd >= cd - 10) & (dd < cd), (dd > cd) & (dd <= cd + 10)
    if b.any() and a.any():
        ev.append(dict(nb=int(b.sum()), na=int(a.sum()), rb=float(rr[b].mean()), ra=float(rr[a].mean()),
                       yb=float(yy[b].mean()), ya=float(yy[a].mean()),
                       y_b_route=yy[b & rr].tolist(), y_b_alg=yy[b & ~rr].tolist(),
                       y_a_route=yy[a & rr].tolist(), y_a_alg=yy[a & ~rr].tolist()))
spurt = float(np.mean([x["ya"] - x["yb"] for x in ev]))
assert abs(spurt - p10["P10_spurt"]) < 1e-12, (spurt, p10["P10_spurt"])
pool = lambda f: [v for x in ev for v in x[f]]
acc = {f: float(np.mean(pool(f))) if pool(f) else float("nan") for f in ("y_b_route", "y_b_alg", "y_a_route", "y_a_alg")}
g_b, g_a = acc["y_b_route"] - acc["y_b_alg"], acc["y_a_route"] - acc["y_a_alg"]
g = float(np.mean(pool("y_a_route") + pool("y_b_route")) - np.mean(pool("y_a_alg") + pool("y_b_alg")))
nb, na = np.array([x["nb"] for x in ev]), np.array([x["na"] for x in ev])
dr = float(np.mean([x["ra"] - x["rb"] for x in ev]))
n_bar = float(np.mean((nb + na) / 2))
cf_dr = 0.03 * (n_bar + 1)
# exact per-event identity: ya - yb = (ra - rb) g_a,ev + [rb (gap change) + worked-route change], approximated pooled:
within = spurt - dr * g
rep = {
    "seed": seed, "n_learners": W.N_LEARNERS, "events": len(ev), "P10_spurt": p10["P10_spurt"],
    "P10_var_ratio": p10["P10_var_ratio"], "P10_spurt_trace_equal": True,
    "n_before_mean": float(nb.mean()), "n_after_mean": float(na.mean()), "n_before_median": float(np.median(nb)),
    "n_after_median": float(np.median(na)), "n_bar": n_bar,
    "route_share_before": float(np.mean([x["rb"] for x in ev])), "route_share_after": float(np.mean([x["ra"] for x in ev])),
    "delta_route_share": dr, "closed_form_delta_route_share": cf_dr,
    "acc": acc, "g_before": g_b, "g_after": g_a, "g_pooled": g,
    "route_term": dr * g, "remainder": within,
    "closed_form_spurt_at_g042": 0.42 * cf_dr, "closed_form_spurt_at_g_obs": g * cf_dr,
    "secs": round(time.time() - t0),
}
G_SMALL = g <= 0.25
DR_SHORT = dr < 0.5 * cf_dr
DECOMP = abs(spurt - dr * g) <= 0.005
rep["checks"] = {"g_small (g <= .25)": bool(G_SMALL), "dr_short (dr < .5 x .03(n+1))": bool(DR_SHORT),
                 "decomposition_holds (|spurt - dr g| <= .005)": bool(DECOMP)}
verdicts = []
if G_SMALL:
    verdicts.append("G SMALLER THAN ASSUMED")
if DR_SHORT:
    verdicts.append("ROUTE SHARE MOVES LESS THAN CLOSED FORM")
if not verdicts:
    verdicts.append("NEITHER: SIZE UNEXPLAINED")
if not DECOMP:
    verdicts.append("ROUTE TERM DOES NOT CARRY THE SPURT")
rep["verdict"] = "; ".join(verdicts)
print(json.dumps(rep, indent=1))
