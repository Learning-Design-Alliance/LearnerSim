# Retention floor on the logit scale (David's math-review question, 3 Nov; exploration on spent seed 0, no counted statistic).
# floor = max(theta0, FLOOR_FRAC * peak) is a fraction of a LOGIT, not of the gain, so it depends on where 0 sits:
# for peak < 0, FLOOR_FRAC * peak lies above peak, and a component whose theta is at or below the floor cannot decay at
# all. Reads, at the start of the summer, every practised component: the share whose current theta is at or below its
# floor (cannot forget), the floor's height as a share of the gain (floor - theta0) / (peak - theta0), and the share
# with peak < 0. Arm via OVERRIDE as usual.
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W
seed = int(os.environ.get("SEED", "0"))
w = W.build(seed)
for day in range(W.SUMMER_AT):
    W.school_day(w)
used = w.last_prac >= 0
th, t0, pk = w.theta[used], w.theta0[used], w.peak[used]
floor = np.maximum(t0, W.FLOOR_FRAC * pk)
gain = pk - t0
keep = np.where(gain > 1e-9, (floor - t0) / np.maximum(gain, 1e-9), np.nan)
out = {"components_used": int(used.sum()), "share_peak_below_0": round(float((pk < 0).mean()), 3),
       "share_cannot_forget": round(float((th <= floor).mean()), 3),
       "share_cannot_forget_given_gain": round(float((th[gain > .05] <= floor[gain > .05]).mean()), 3),
       "kept_share_of_gain_quartiles": [round(float(x), 3) for x in np.nanpercentile(keep, [25, 50, 75])],
       "theta0_quartiles": [round(float(x), 2) for x in np.percentile(t0, [25, 50, 75])],
       "peak_quartiles": [round(float(x), 2) for x in np.percentile(pk, [25, 50, 75])]}
print(json.dumps(out), flush=True)
