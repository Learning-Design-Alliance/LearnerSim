# Round 3 read (rules in traces/v8faf_fit.md, written before the runs): R1 with the bias-corrected start
# (V8F_AF 2, V8F_R1_INIT 1), c_S .35. Prints the joint frontier per c_A, the choice by r_value_pre nearest .21, its gates,
# and paired differences against P2 (afPk0.04-ca0.125) on the test rows. Spent seeds 0-4; exploration, not counted.
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import score as S  # noqa: E402
import targets as T  # noqa: E402
import v8faf_a2v as A2V  # noqa: E402
import json  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEDS = [0, 1, 2, 3, 4]
REF = S.load_harm_reference(S.HARM_REFERENCE)
base, ref = S.load("c2-gh2-gb-6.25", SEEDS), S.load("r7psi0-ca0.30-bi0.40", SEEDS)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
se = lambda v: float(np.std(v, ddof=1) / np.sqrt(len(v)))
TR = ("age_slope_latent", "v2a_85_255", "v2a_180_end")
ROWS = ["V8E_r_value_pre", "V8E_ach_to_value", "a2v_adopted", "age_slope_latent", "V8E_stab_value", "V8E6_VS6_within_ar",
        "V8F_EY4_within_r", "V8E_r_value_beta", "V8E5_effort_on_value_given_sc", "V8E_r_effort_pre", "v2a_85_255",
        "v2a_180_end"]


def cols(tag):
    a = S.load(f"c2-gb625-{tag}", SEEDS)
    tr = [json.load(open(os.path.join(HERE, "out", "v8faf", f"{tag}-seed{s}.json"))) for s in SEEDS]
    m = {k: [a[s][0][k] for s in SEEDS] for k in set(ROWS + list(T.V8F_CALIB)) - set(TR) - {"a2v_adopted"}}
    m.update({k: [d[k] for d in tr] for k in TR})
    m["a2v_adopted"] = A2V.read(tag)[1]
    return a, m


def done(tag):
    return all(os.path.exists(os.path.join(HERE, "out", "v8faf", f"{tag}-seed{s}.json")) for s in SEEDS)


tags = sorted({re.sub(r"-seed\d+\.json$", "", f) for f in os.listdir(os.path.join(HERE, "out", "v8faf"))
               if f.startswith("afR1i-ca")})
pts = {}
print("frontier (5-seed means):\nc_A | " + " | ".join(ROWS) + " | calibration out")
for t in tags:
    if not done(t):
        continue
    a, m = cols(t)
    mm = {k: float(np.mean(v)) for k, v in m.items()}
    out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= mm[k] <= b[1]]
    ca = float(t.split("-ca")[1])
    pts[ca] = (t, a, m, mm, out)
    print(f"{ca:.3f} | " + " | ".join(f"{mm[k]:.3f}" for k in ROWS) + f" | {out or 'none'}")
if pts:
    pick = min(pts, key=lambda c: (abs(pts[c][3]["V8E_r_value_pre"] - .21), c))
    xs = sorted(pts)
    br = [(x, y) for x, y in zip(xs, xs[1:]) if pts[x][3]["V8E_r_value_pre"] <= .21 <= pts[y][3]["V8E_r_value_pre"]]
    t, a, m, mm, out = pts[pick]
    print(f"\nCHOICE: c_A {pick:.3f} (bracket {br[0] if br else 'none'}"
          + (f"; refine: run the .025 points inside {br[0]}" if br and br[0][1] - br[0][0] > .0251 else "") + ")")
    edge = [k for k, b in T.V8F_CALIB.items() if k not in out and min(mm[k] - b[0], b[1] - mm[k]) < se(m[k])]
    hb = S.harmed_of(S.judge(base, a, pids, SEEDS, mode="gated", ref=REF))
    hr = S.harmed_of(S.judge(ref, a, pids, SEEDS, mode="gated", ref=REF))
    _, mb = cols("af0-base")
    guard = [k for k in ("v2a_85_255", "v2a_180_end") if abs(mm[k] - np.mean(mb[k])) > .02]
    g2 = sum(a[s][1]["G2"] for s in SEEDS)
    print(f"gates: calibration out {out or 'none'}; within 1 SE of an edge {edge or 'none'}; harmed vs base {hb or 'none'};"
          f" vs ref {hr or 'none'}; guard {'fails ' + str(guard) if guard else 'holds'}; G2 {g2}/5;"
          f" qualifies {not out and not hb and not hr and not guard}")
    _, mp = cols("afPk0.04-ca0.125")
    print("R1-init - P2 (paired): " + "; ".join(
        f"{k} {np.mean(np.array(m[k]) - mp[k]):+.3f} ({se(np.array(m[k]) - mp[k]):.3f})"
        for k in ("V8E_stab_value", "V8E6_VS6_within_ar", "V8F_EY4_within_r", "v2a_85_255", "v2a_180_end",
                  "age_slope_latent", "V8E_ach_to_value", "a2v_adopted")))
