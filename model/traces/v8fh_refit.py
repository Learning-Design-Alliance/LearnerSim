# V8F_H re-fit read (traces/v8fh_refit.md; rule written before the runs). Spent seeds 0-4; exploration, not counted.
# Runs: a working note not in this repository v8fh (H 15-30) and c2-gh2-gb-6.25 (H 42). Harm: the gated rule against the base arm
# at H 42 and against the reference c2 run, as traces/value_pre_screen.py.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
seeds = [0, 1, 2, 3, 4]
TARGET = .559
REF = S.load_harm_reference(S.HARM_REFERENCE)
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
base = S.load("c2-gh2-gb-6.25", seeds)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
se = lambda v: float(np.std(v, ddof=1) / np.sqrt(len(v)))
res = {}
for h in (15, 20, 25, 30, 42):
    a = base if h == 42 else S.load(f"c2-gb625-h{h:.1f}", seeds)
    col = lambda k: [a[s][0][k] for s in seeds]
    m = {k: (float(np.mean(col(k))), se(col(k))) for k in T.V8F_CALIB}
    m["G2_share"] = (float(np.mean(col("G2_share"))), se(col("G2_share")))
    m["G2_partial"] = (float(np.mean(col("G2_partial"))), se(col("G2_partial")))
    sc = [json.load(open(os.path.join(OUT, f"explore-selfconcept-c2gb625-h{h:.1f}-seed{s}.json"))) for s in seeds]
    for k in T.V8F_RE_ROWS:
        v = [S._get(d, f"reciprocal_latent.{k}") for d in sc]
        m[k] = (float(np.mean(v)), se(v))
    cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= m[k][0] <= b[1]]
    re_out = [k for k, b in T.V8F_RE_ROWS.items() if not b[0] <= m[k][0] <= b[1]]
    edge = [k for k, b in T.V8F_CALIB.items() if k not in cal_out and min(m[k][0] - b[0], b[1] - m[k][0]) < m[k][1]]
    h_base = [] if h == 42 else S.harmed_of(S.judge(base, a, pids, seeds, mode="gated", ref=REF))
    h_ref = S.harmed_of(S.judge(ref, a, pids, seeds, mode="gated", ref=REF))
    g2 = sum(a[s][1]["G2"] for s in seeds)
    ok = not cal_out and not h_base and not h_ref
    res[h] = (m, ok, edge)
    f = lambda k: f"{m[k][0]:.3f} ({m[k][1]:.3f})"
    print(f"H {h}: lag1 V8E_stab_value {f('V8E_stab_value')}; lag2 n/a (two-year run); r_value_pre {f('V8E_r_value_pre')};"
          f" ach_to_value {f('V8E_ach_to_value')}; VS6 {f('V8E6_VS6_within_ar')}; EY4 {f('V8F_EY4_within_r')};"
          f" RE1 {f('RE1')} RE4_coef {f('RE4_coef')} RE4_r {f('RE4_r')} (RE out {re_out or 'none'});"
          f" G2 {g2}/5 share {f('G2_share')} partial {f('G2_partial')}; calibration out {cal_out or 'none'};"
          f" harmed vs H42 {h_base or 'none'}; harmed vs ref c2 {h_ref or 'none'}; within 1 SE of an edge {edge or 'none'};"
          f" qualifies {ok}")
vals = [round(r[0]["V8E_stab_value"][0], 6) for r in res.values()]
assert len(set(vals)) > 1, "INERT GRID"
q = {h: r for h, r in res.items() if r[1]}
pick = min(q, key=lambda h: abs(q[h][0]["V8E_stab_value"][0] - TARGET)) if q else None
if pick is None:
    print("CHOICE: none qualifies -> no change (H stays 42)")
else:
    print(f"CHOICE: H {pick}" + (" (grid end: extend before taking it)" if pick in (15, 42) else "")
          + (f"; edge-fit on {q[pick][2]}" if q[pick][2] else "; not edge-fit"))
print("nearest .559 ignoring the gates:", min(res, key=lambda h: abs(res[h][0]["V8E_stab_value"][0] - TARGET)))
