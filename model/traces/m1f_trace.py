# Memory-audit feasibility trace (rule 8b of the audit; spent seeds only, N 500; exploration, no counted statistic).
# Arms: r5 stack; + SP_FAIL=1; + M1F (a failed new-day retrieval followed by the answer multiplies the half-life by
# 1 + SP_G2*EPS_F*(1 - R), a study's worth, in place of SP_FAIL). world.py is not edited: space() is replaced here.
# Reads only calibration/feasibility rows: P2_achievement (end of year 2), P13_summer_loss (as patterns.py), the
# effective half-life of maths components at the summer (review B5), the share at HALF_MAX (N5), and the share of
# new-day retrievals that fail. Counted tests of the stub (DF1, SU5, P13r) are NOT computed.
import os, sys, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WM = str(layout.MODEL)
sys.path.insert(0, WM); os.chdir(WM)
import numpy as np
import world as W
arm, seed = sys.argv[1], int(sys.argv[2])
W.N_LEARNERS = 500
STACK = dict(V8E2=1, V8E4=1, VALUE_UNITS=1, V8E5=1, V8F=1, V8F_BV=0.0, V8F_BI=0.25)
for k, v in STACK.items():
    setattr(W, k, type(getattr(W, k))(v))
EPS_F = 0.15  # (1 + pi*rho)/eps_r = 1.35/9: MCM eps_r = 9 (K7 4.4), pi = .35, rho = 1 (v7l, K7 U4)
cnt = {"new": 0, "fail": 0}
if arm == "spfail1":
    W.SP_FAIL = 1.0
orig = W.space
def space_m1f(w, i, k, cal, y):
    last = w.last_prac[i, k]; gap = cal - last; new = (last >= 0) & (gap >= 1)
    if new.any():
        ii, kk, ok = i[new], k[new], y[new]
        cnt["new"] += int(new.sum()); cnt["fail"] += int((~ok).sum())
        R = 1 / (1 + gap[new] / w.half[ii, kk])
        mult = np.where(ok, 1 + W.SP_G2 * (1 - R), 1 + W.SP_G2 * EPS_F * (1 - R)) if arm == "m1f" else \
               np.where(ok, 1 + W.SP_G2 * (1 - R), W.SP_FAIL)
        w.half[ii, kk] = np.minimum(W.HALF_MAX, w.half[ii, kk] * mult)
W.space = space_m1f
w = W.build(seed)
out = {}
mc = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        h = w.half[:, mc][w.last_prac[:, mc] >= 0]
        out.update(half_median_days=round(float(np.median(h)), 1), half_p10=round(float(np.percentile(h, 10)), 1),
                   half_p90=round(float(np.percentile(h, 90)), 1), share_at_cap=round(float((h >= W.HALF_MAX - 1e-6).mean()), 4),
                   share_below_KC_HALF=round(float((h < W.KC_HALF).mean()), 3))
        before = W.test_score(w, W.MATHS, form=1301)
        W.decay_to(w, W.calendar(day))
        after = W.test_score(w, W.MATHS, form=1301)
        out["P13_summer_loss"] = round(float((before.mean() - after.mean()) / before.std(ddof=1)), 3)
    W.school_day(w)
pm, pv = W.test_score(w, W.MATHS), W.test_score(w, W.VERBAL)
out["P2_achievement"] = round(float(np.corrcoef(pm, pv)[0, 1]), 3)
out["fail_share_new_day"] = round(cnt["fail"] / max(cnt["new"], 1), 3)
print(arm, seed, json.dumps(out), flush=True)
