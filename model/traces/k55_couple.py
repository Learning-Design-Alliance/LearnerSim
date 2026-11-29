# Feasibility trace (rule 8) for the coupling audit stub draft; spent seeds only, N 500. Monkeypatches world.py in
# memory (no file edited). MODE=level: theta += C * (M theta) * (1 - theta/L) each school day (K55's implied additive
# form). MODE=gain: each attempt's practice gain d passes TAU * (M d) * (1 - theta/L) to coupled components.
# Reads: K55-a, K55-b as in traces/k55_transfer.py (10 days x 6 extra attempts); an Erbeli-like yearly gamma
# (z maths-domain theta gain day 0->180 on z verbal level at day 0, controlling z maths level and the general factor);
# side effects: untaught maths q5 frac theta/L and mean taught theta at day 100.
import os, sys, json
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, str(layout.MODEL))
import numpy as np
import world as W
seed = int(os.environ.get("SEED", "0")); MODE = os.environ.get("MODE", "none")
C = float(os.environ.get("C", "0")); TAU = float(os.environ.get("TAU", "0"))
W.N_LEARNERS = int(os.environ.get("N", "500"))
_sd, _att = W.school_day, W.attempt
def school_day(w, extra=None):
    _sd(w, extra)
    if MODE == "level" and C:
        L = w.limit()
        w.theta += C * (w.theta @ w.M.T) * np.maximum(0, 1 - w.theta / L)
def attempt(w, *a, **k):
    if MODE != "gain" or not TAU:
        return _att(w, *a, **k)
    th0 = w.theta.copy()
    r = _att(w, *a, **k)
    d = np.maximum(w.theta - th0, 0)
    L = w.limit()
    w.theta += TAU * (d @ w.M.T) * np.maximum(0, 1 - w.theta / L)
    return r
_les = W.lessons
def build_S():
    S = np.zeros((W.K, W.K))
    for d in W.TAUGHT:
        for e in W.HYPER:
            for a in e:
                for b in e:
                    if a != b:
                        S[W.comp(d, a), W.comp(d, b)] = 1.0
    deg = S.sum(1, keepdims=True)
    return np.where(deg > 0, S / np.maximum(deg, 1), 0.0)  # share of A's hyperedge partners that B is
S = build_S()
def transfer(w, th0):
    d = np.maximum(w.theta - th0, 0)
    L = w.limit()
    w.theta += TAU * (d @ S.T) * np.maximum(0, 1 - w.theta / L)
def attempt_s(w, *a, **k):
    th0 = w.theta.copy(); r = _att(w, *a, **k); transfer(w, th0); return r
def lessons_s(w):
    th0 = w.theta.copy(); _les(w); transfer(w, th0)
W.school_day = school_day
if MODE == "share":
    W.attempt, W.lessons = attempt_s, lessons_s
else:
    W.attempt = attempt
w = W.build(seed)
N = W.N_LEARNERS; every = np.arange(N)
mi = [W.comp(W.MATHS, q) for q in range(8)]; vi = [W.comp(W.VERBAL, q) for q in range(8)]
th0 = w.theta.copy(); gen = 0.25 * w.b + 0.15 * w.h
for day in range(100):
    W.school_day(w)
A, B, A2 = W.comp(W.MATHS, 5), W.comp(W.MATHS, 4), W.comp(W.VERBAL, 5)
A3 = W.comp(W.MATHS, 7)  # same domain; shares hyperedge (5,6,7) with 5 but none with 4
def arm(k):
    b = W.branch(w)
    def unit(x):
        if k is None: return
        for _ in range(6):
            W.attempt(x, every, W.MATHS, np.full(N, k), np.full(N, -1), log=False)
    for _ in range(10):
        W.school_day(b, extra=unit)
    return {"A": float(W.test_score(b, W.MATHS, form=5501, comps=[A]).mean()),
            "A2": float(W.test_score(b, W.VERBAL, form=5502, comps=[A2]).mean()),
            "A3": float(W.test_score(b, W.MATHS, form=5503, comps=[A3]).mean()),
            "theta_A": float(b.theta[:, A].mean()), "theta_B": float(b.theta[:, B].mean())}
c, tb, ta = arm(None), arm(B), arm(A)
den = ta["A"] - c["A"]
side = {"frac_q5_day100": float((w.theta[:, A] / w.limit()[:, A]).mean()),
        "theta_taught_q0_2_day100": float(w.theta[:, [W.comp(d, q) for d in W.TAUGHT for q in (0, 1, 2)]].mean()),
        "theta_untaught_q5_7_day100": float(w.theta[:, [W.comp(d, q) for d in W.TAUGHT for q in (5, 6, 7)]].mean())}
for day in range(100, 180):
    W.school_day(w)
z = lambda v: (v - v.mean()) / v.std()
gm = z(w.theta[:, mi].mean(1) - th0[:, mi].mean(1)); X = np.column_stack([np.ones(N), z(th0[:, vi].mean(1)), z(th0[:, mi].mean(1)), z(gen)])
gam = np.linalg.lstsq(X, gm, rcond=None)[0]
# gamma in Erbeli's units: SD of maths change per SD verbal; report also against SD of maths level
dm = w.theta[:, mi].mean(1) - th0[:, mi].mean(1)
Xr = np.column_stack([np.ones(N), z(th0[:, vi].mean(1)), z(th0[:, mi].mean(1)), z(gen)])
g_lvl = np.linalg.lstsq(Xr, dm / th0[:, mi].mean(1).std(), rcond=None)[0]
out = {"mode": MODE, "C": C, "TAU": TAU, "control": c, "teach_B": tb, "teach_A": ta, **side,
       "K55a": (tb["A"] - c["A"]) / den, "K55b": (tb["A2"] - c["A2"]) / den, "K55b_within": (tb["A3"] - c["A3"]) / den,
       "theta_ratio": (tb["theta_A"] - c["theta_A"]) / (ta["theta_A"] - c["theta_A"]), "S_AB": float(S[A, B]),
       "gamma_std_change": float(gam[1]), "gamma_per_SD_level": float(g_lvl[1]),
       "theta_maths_day180": float(w.theta[:, mi].mean())}
print(seed, json.dumps(out), flush=True)
