# DC4 driver (v8f r7 follow-up; exploration on spent seeds 0-2, no counted statistic). The self-concept rows
# under the r7 stack with the broad-group residual share V8E2_PSI at 0, .10, .20, .30 (r7 is .30). Reads
# out/explore-selfconcept-dcpsi<psi>-seed<s>.json written by explore_selfconcept.py with OVERRIDE "<r7 stack>,V8E2_PSI=<psi>".
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import targets as T
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
RESTATED = {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}
rows = [(k, f"year1.observed.{k}", RESTATED.get(k, b)) for k, b in T.V8F_SC_ROWS.items()
        if k in ("DC1_near", "DC4_near_minus_far", "DV1_r_maths_verbal", "BF1_context", "BF2_ratio")]
rows += [(k, f"reciprocal_latent.{k}", b) for k, b in T.V8F_RE_ROWS.items()]
rows += [("RE2", "RE2_observed", T.V8F_RE2), ("P2-SC", "year2.latent.DV1_r_maths_verbal", T.V8F_P2_SC),
         ("SC_r_near", "year1.observed.SC_r_near", None), ("SC_r_far", "year1.observed.SC_r_far", None)]
def get(d, path):
    for p in path.split("."):
        d = d[p]
    return d
res = {}
for psi in ("0.0", "0.10", "0.20", "0.30"):
    fs = [os.path.join(OUT, f"explore-selfconcept-dcpsi{psi}-seed{s}.json") for s in (0, 1, 2)]
    ds = [json.load(open(f)) for f in fs if os.path.exists(f)]
    res[psi] = {k: (float(np.mean([get(d, p) for d in ds])), b) for k, p, b in rows}
print("row".ljust(20) + "".join(f"psi {p:>6}" for p in res) + "   band")
for k, _, b in rows:
    cells = []
    for p in res:
        v, _ = res[p][k]
        flag = "" if b is None or b[0] <= v <= b[1] else "*"
        cells.append(f"{v:+.3f}{flag:1}".rjust(10))
    print(k.ljust(20) + "".join(cells) + f"   {b}")
print("* outside band (DC1, DC4 on the re-stated bands); means over spent seeds 0-2")
