"""README §23 run: the self-concept regressions (BF, DC, RE), the value rows (V8E) and the goal rows (G) on one short run
of the real code. Usage: sc_value_goal_run.py SPEC SEED [N]. SPEC names a set of constants (SPECS below), set through
OVERRIDE before world is imported; a SPEC ending in "+i400" also reads every test on 400 items instead of 40.

Each statistic is computed as its harness computes it (explore_selfconcept.stats and its RE block; patterns.v8e_stats,
v8e2_stats, v8e5_stats and v8e6_stats's formulas; patterns.v5b_patterns, g1_reported), with the same snapshot days:
value at day 0, perceived support at day 5 before that day's events, the year-1 wave and value at day 180 before the
summer decay, the pre-test, goals, value, self-concept and effort just after it, the value waves at days 85, 170, 255
and 340, and the year-2 wave, the post-test and the logs after day 359. Every test sitting is taken on a branch, so a
harness read never draws from the main world's stream and the runs of two SPECs differ only by their constants.
Development seeds only. Prints one JSON line of statistics; reads no band."""
import json
import os
import sys
from pathlib import Path

SPECS = {
    "base": "",
    # self-concept-comparison: far comparison, class-relative standing, near comparison (0 already), residual
    "A0": "V8E2_A=0.0",
    "lam0": "V8E2_LAM=0.0",
    "sc_off": "V8E2_A=0.0,V8E2_LAM=0.0,AB_BETA=0.0",
    "sig0": "V8E2_SIGMA=0.0",
    "ab0": "AB_BETA=0.0",
    # the test-only effort motive (world.test_score: V8F_BI x f_m, a fixed test-importance trait), shared by the four tests
    "bi0": "V8F_BI=0.0",
    "sc_off_bi0": "V8E2_A=0.0,V8E2_LAM=0.0,AB_BETA=0.0,V8F_BI=0.0",
    # value-achievement and effort
    "av0": "V8F_AV=0.0",
    "eff_off": "V8F_AV=0.0,IDC=0.0,HELP_TAU=0.0,EFF_TAU=0.0,GOAL_SCALE=0.0",
    "ca0": "V8F_CA=0.0",
    "ca0_ab0": "V8F_CA=0.0,AB_BETA=0.0",
    "ca0_ab0_av0": "V8F_CA=0.0,AB_BETA=0.0,V8F_AV=0.0",
    # DC4 with far comparison off: the family-aligned parts of the world outside self-concept
    "A0_apt": "V8E2_A=0.0,APT_S=0.5",
    "A0_coup": "V8E2_A=0.0,C_COUPLING=0.3",
    "wc0": "V8F_WC=0.0",
    "phis5": "V8F_PHI_S=0.5",
    "phiu5": "V8E_PHI_U=0.5",
    # goals
    "gs0": "GOAL_SCALE=0.0",
    "goals_off": "GOAL_SCALE=0.0,EXPLAIN_GOAL_SCALE=0.0,AE_GOAL_SCALE=0.0",
    "hsg0": "GOAL_SCALE_HSG=0.0",
    "nogame": "GAME_BASE=-50.0",
    "gb0": "GOAL_SCALE_GB=0.0",
}
spec, seed = sys.argv[1], int(sys.argv[2])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
base_spec, items = (spec[:-5], 400) if spec.endswith("+i400") else (spec, 40)
if SPECS[base_spec]:
    os.environ["OVERRIDE"] = SPECS[base_spec]
M = str(Path(__file__).resolve().parents[3] / "model")
sys.path.insert(0, M)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
import explore_selfconcept as X  # noqa: E402
import patterns as P  # noqa: E402

W.N_LEARNERS = n
T = list(W.TAUGHT)
w = W.build(seed)
assert not w.adol
corr = lambda a, b: float(np.corrcoef(a, b)[0, 1])


def test(d):
    return W.test_score(W.branch(w), d, n_items=items)


def wave():
    tests = X.z(np.column_stack([test(d) for d in T]))
    return tests, w.beta[:, T].copy(), w.cls.copy()


v8 = {"value_day0": w.value[:, W.MATHS].copy(), "vs6": [], "cls": w.cls.copy()}
waves = []
for day in range(W.SCHOOL_DAYS):
    if day in P.VS6_DAYS:
        v8["vs6"].append(w.value[:, W.MATHS].copy())
    if day == 5:
        v8["P_week1"] = W.perceived_support(w).copy()
    if day == W.SUMMER_AT:
        waves.append(wave())
        v8["value_y1"] = w.value[:, W.MATHS].copy()
        W.decay_to(w, W.calendar(day))
        pre = test(W.MATHS)
        goals_y2 = W.goals(w, np.arange(n), W.MATHS).copy()
        v8.update(value_y2=w.value[:, W.MATHS].copy(), beta_y2=w.beta[:, W.MATHS].copy(),
                  effort_y2=W.effort(W.branch(w), np.arange(n), W.MATHS))
    W.school_day(w)
waves.append(wave())
post = test(W.MATHS)
v8["value_end"] = w.value[:, W.MATHS].copy()
lg = W.logs(w)
out = {"spec": spec, "seed": seed, "n": n, "items": items}

# self-concept rows (explore_selfconcept.main: latent = z(beta), observed = readout at .85 on stream 9910 + seed)
rng = np.random.default_rng(9910 + seed)
(t1, s1, c1), (t2, s2, _) = waves
lat, obs = X.stats(t1, X.z(s1), c1), X.stats(t1, X.observed(s1, rng), c1)
for k in ("BF1_context", "BF2_ratio", "BF_ind", "DC_match", "DC1_near", "DC2_far", "DC2_gap", "DC3_near_ratio",
          "DC3_far_ratio", "DC4_near_minus_far"):
    out[k + "@lat"], out[k + "@obs"] = lat[k], obs[k]
re = {"RE1": [], "RE2": [], "RE4_coef": [], "RE4_r": []}
for j in range(len(T)):
    a1, a2, b1, b2 = t1[:, j], t2[:, j], X.z(s1[:, j]), X.z(s2[:, j])
    re["RE1"].append(X.ols(b2, np.column_stack([b1, a1]))[1])
    re["RE2"].append(X.ols(a2, np.column_stack([a1, b1]))[1])
    re["RE4_coef"].append(X.ols(b2, np.column_stack([b1, a1, a2]))[0])
    re["RE4_r"].append(np.corrcoef(b1, b2)[0, 1])
out.update({k: float(np.mean(v)) for k, v in re.items()})

# value rows: patterns.v8e2_stats (stream seed + 7790: value readout first), v8e5_stats (seed + 7791), v8e6_stats, v8e_stats
s = lambda x: (x - x.mean()) / (x.std() + 1e-12)


def coef(y, *xs):
    Xm = np.column_stack([np.ones(len(y))] + [s(x) for x in xs])
    return np.linalg.lstsq(Xm, s(y), rcond=None)[0][1:]


r2 = np.random.default_rng(seed + 7790)
_val, sc = P.readout(v8["value_y2"], 0.80, r2), P.readout(v8["beta_y2"], 0.85, r2)
out["V8E2_r_sc_pre"] = corr(sc, pre)
r5 = np.random.default_rng(seed + 7791)
vr, sr = s(P.readout(v8["value_y2"], 0.80, r5)), s(P.readout(v8["beta_y2"], 0.85, r5))
er = s(P.readout(v8["effort_y2"], 0.80, r5))
out["V8E5_effort_on_value_given_sc"] = float(np.linalg.lstsq(np.column_stack([np.ones(n), vr, sr]), er, rcond=None)[0][1])
out["V8E5_latent"] = float(coef(v8["effort_y2"], v8["value_y2"], v8["beta_y2"])[0])
V = np.array(v8["vs6"])[1:]
D = np.diff(V, axis=0)
D = D - D.mean(1, keepdims=True)
out["V8E6_VS6_within_ar"] = float(1 + 2 * np.mean([np.mean(D[t] * D[t + 1]) for t in range(len(D) - 1)]) / np.mean(D ** 2))
cls = v8["cls"]
cm = lambda x: np.bincount(cls, weights=x) / np.bincount(cls)
v0, v1, p1 = cm(v8["value_day0"]), cm(v8["value_y1"]), cm(v8["P_week1"])
out["V8E_C2_class_support"] = float(coef(v1 - v0, p1, v0)[0])
out["V8E_ach_to_value"] = float(coef(v8["value_end"], v8["value_y2"], pre)[1])

# goal rows: patterns.v5b_patterns and g1_reported, on the run's own log
g = P.v5b_patterns(lg, w, pre, post)
out.update({k: g[k] for k in ("G1_pap", "G1_map", "G3_pap", "G4_wa", "G2_share")})
out.update(P.g1_reported(goals_y2, post))
m = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
out.update(P.g2_time_sampled(lg, m))
print(json.dumps({k: (round(v, 5) if isinstance(v, float) else v) for k, v in out.items()}))
