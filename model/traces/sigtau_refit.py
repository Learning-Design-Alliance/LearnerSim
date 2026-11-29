# sigma x tau joint re-fit on the c2 stack (PREREGISTRATION "sigma, tau joint re-fit", rule written before the screen).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score_v8g_c2 as C
import score as S
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
rows = [r for r in C.SPEC.calibration if r.source == "selfconcept"]
band = {r.label: r.band for r in rows}
res = {}
for sg in ("1.5", "2.0", "2.5"):
    for t in ("24.0", "36.0", "52.0"):
        ds = [json.load(open(os.path.join(OUT, f"explore-selfconcept-st{sg}-{t}-seed{s}.json"))) for s in range(5)]
        m = {r.label: float(np.mean([S._get(d, r.path) for d in ds])) for r in rows}
        out_rows = [k for k in m if not band[k][0] <= m[k] <= band[k][1]]
        c = lambda k: abs(m[k] - sum(band[k]) / 2) / ((band[k][1] - band[k][0]) / 2)
        dist = c("RE1") + c("RE4_coef") + 0.5 * c("RE4_r")
        res[(sg, t)] = (dist, out_rows)
        print(f"sigma {sg} tau {t}: distance {dist:.2f}; RE1 {m['RE1']:.3f} RE4_coef {m['RE4_coef']:.3f} RE4_r {m['RE4_r']:.3f}; rows out {out_rows or 'none'}")
vals = [round(v[0], 6) for v in res.values()]
assert len(set(vals)) > 1, "INERT GRID"
ok = {k: v for k, v in res.items() if not v[1]}
pick = min(ok, key=lambda k: ok[k][0]) if ok else None
edge = pick and (pick[0] in ("1.5", "2.5") or pick[1] in ("24.0", "52.0"))
print("CHOICE:", pick or "none qualifies", "(grid edge: extend before taking it)" if edge else "")
