# M1 stage-2 diagnosis (spent seeds, N 500; exploration, no counted statistic): why do memory-core changes that move
# LA_diff / P2_achievement toward their bands push G3_value (corr(gaming, value), band [sealed]..-.12) toward -.35?
# Gaming's start logit = base + disposition + GOAL_SCALE*(-GAME_VALUE*value + GAME_FRUST*(1 - yesterday's accuracy)
# - GAME_PRIOR*prior_z). Per learner (maths, year 2, as G3 reads it): gaming rate, accuracy on non-gaming attempts,
# value, end-of-year prior_z; their correlations, SDs and a joint OLS of gaming on the three drivers.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
arm, seed = sys.argv[1], int(sys.argv[2])
W.N_LEARNERS = 500
for kv in filter(None, arm.split("+")):
    if kv != "base":
        k, v = kv.split("="); setattr(W, k, type(getattr(W, k))(float(v)))
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    W.school_day(w)
lg = W.logs(w)
m = (lg["domain"] == W.MATHS) & (lg["day"] >= W.SUMMER_AT)
i = lg["learner"][m].astype(int); beh = lg["behav"][m]; y = lg["correct"][m]
N = W.N_LEARNERS
n = np.bincount(i, minlength=N).astype(float)
gam = np.bincount(i, weights=beh == 1, minlength=N) / np.maximum(n, 1)
ng = beh != 1
acc = np.bincount(i[ng], weights=y[ng], minlength=N) / np.maximum(np.bincount(i[ng], minlength=N), 1)
val = w.value[:, W.MATHS]
pz = W.prior_z(w, np.arange(N), W.MATHS)
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
Z = lambda x: (x - x.mean()) / x.std()
A = np.c_[np.ones(N), acc, pz]
res = lambda v: v - A @ np.linalg.lstsq(A, v, rcond=None)[0]
X = np.c_[np.ones(N), Z(val), Z(1 - acc), Z(pz)]
b = np.linalg.lstsq(X, Z(gam), rcond=None)[0][1:]
out = {"G3_value": round(c(gam, val), 3), "gaming_mean": round(float(gam.mean()), 4), "acc_mean": round(float(acc.mean()), 3),
       "acc_sd": round(float(acc.std()), 3), "val_sd": round(float(val.std()), 3),
       "r_gam_frust": round(c(gam, 1 - acc), 3), "r_gam_prior": round(c(gam, pz), 3),
       "r_val_acc": round(c(val, acc), 3), "r_val_prior": round(c(val, pz), 3), "r_acc_prior": round(c(acc, pz), 3),
       "partial_gam_val_given_acc_prior": round(c(res(gam), res(val)), 3), "r_gam_acc": round(c(gam, acc), 3),
       "r_val_prior_target_band": [0.06, 0.32],
       "beta_value_frust_prior": [round(float(x), 3) for x in b]}
print(arm, seed, json.dumps(out), flush=True)
