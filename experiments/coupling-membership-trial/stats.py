"""The arithmetic of the membership trial (preregistration.md, section 6). No simulator import: plain arrays in,
numbers out, so it can be tested on toy arrays (test_stats.py).

  arm_gap(y, g)            T: mean of y where g == 0 minus mean where g == 1, and its standard error (unequal variances)
  profile_slope(d, y, g)   B: slope of y on d after each is centred within its group g, and a robust standard error
  pool(est, se)            the seeds pooled: the plain mean, the larger of two standard errors, a t interval
  paired(a, b)             the mean of a - b over seeds, its standard error from the seeds' spread, a t interval
  n80(t, se1, n1)          learners needed for 80% power, two-sided .05, when n1 learners gave standard error se1
  verdicts(...)            the fixed strings of section 7
"""
from __future__ import annotations

import numpy as np

# two-sided 95% points of Student's t, by degrees of freedom (seeds - 1); typed in from a t table
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
        11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131}
Z80 = 1.959964 + 0.841621  # z(.975) + z(.80)
FEASIBLE_N = 3000          # the largest trial counted as feasible (section 7)
CONTROL_SHARE = 0.25       # a common-cause reading counts against the statistic from this share of the coupled one
NONMEMBER_SHARE = 0.5


def arm_gap(y, g):
    y, g = np.asarray(y, float), np.asarray(g)
    a, b = y[g == 0], y[g == 1]
    return float(a.mean() - b.mean()), float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))


def profile_slope(d, y, g):
    d, y, g = np.asarray(d, float).copy(), np.asarray(y, float).copy(), np.asarray(g)
    for v in (0, 1):
        d[g == v] -= d[g == v].mean()
        y[g == v] -= y[g == v].mean()
    sxx = float((d * d).sum())
    b = float((d * y).sum() / sxx)
    e = y - b * d
    return b, float(np.sqrt((d * d * e * e).sum()) / sxx)


def pool(est, se):
    """Mean over seeds; SE the larger of the within-seed one, sqrt(sum se^2) / S, and the between-seed one, SD / sqrt(S);
    the interval uses t on S - 1 degrees of freedom either way."""
    est, se = np.asarray(est, float), np.asarray(se, float)
    s = len(est)
    within = float(np.sqrt((se ** 2).sum()) / s)
    between = float(est.std(ddof=1) / np.sqrt(s)) if s > 1 else float("nan")
    use = within if not between > within else between
    m, t = float(est.mean()), T975[s - 1] if s > 1 else float("nan")
    return {"value": m, "se": use, "se_within": within, "se_between": between, "lo": m - t * use, "hi": m + t * use,
            "seeds": s, "per_seed": [float(x) for x in est]}


def paired(a, b):
    d = np.asarray(a, float) - np.asarray(b, float)
    s = len(d)
    m, se = float(d.mean()), float(d.std(ddof=1) / np.sqrt(s))
    t = T975[s - 1]
    return {"value": m, "se": se, "lo": m - t * se, "hi": m + t * se, "seeds": s, "per_seed": [float(x) for x in d]}


def n80(t, se1, n1):
    """Total learners for 80% power at two-sided .05 against 0, two equal arms, from the standard error se1 that n1
    learners gave: n1 (Z80 se1 / t)^2. Infinite when t is 0."""
    return float("inf") if t == 0 else float(n1 * (Z80 * se1 / abs(t)) ** 2)


def excl0(r):
    return r["lo"] > 0 or r["hi"] < 0


def verdicts(coupled, matched, common, plant4_minus_matched, coupled_minus_matched, coupled_minus_anchor,
             nonmember_coupled, n80_coupled, manip_ok, trial=True):
    """The fixed strings, in the order of section 7. Each argument but the last three is a pool() or paired() result."""
    out = []
    if not manip_ok:
        return ["UNANSWERABLE: THE EXTRA PRACTICE DID NOT RAISE THE PRACTISED SUBJECT"]
    if not excl0(plant4_minus_matched):
        return ["FLOOR FAIL: A PLANTED LINK FOUR TIMES THE MODEL'S IS NOT SEEN"]
    for c in (matched, common):
        if excl0(c) and abs(c["value"]) > CONTROL_SHARE * abs(coupled["value"]):
            return ["DOES NOT SEPARATE: THE STATISTIC READS AN EFFECT IN A COMMON-CAUSE WORLD"]
    if coupled_minus_matched["lo"] > 0:
        out.append("SEPARATES: THE COUPLED WORLD READS HIGHER THAN THE MATCHED COMMON CAUSE")
    elif coupled_minus_matched["hi"] < 0:
        out.append("SEPARATES: THE COUPLED WORLD READS LOWER THAN THE MATCHED COMMON CAUSE")
    else:
        return ["DOES NOT SEPARATE AT THIS SIZE"]
    out.append("THE CEILING TERM IS SEEN ON ITS OWN" if excl0(coupled_minus_anchor)
               else "THE CEILING TERM IS NOT SEEN ON ITS OWN")
    out.append("NON-MEMBER CONTROL MOVES TOO" if excl0(nonmember_coupled)
               and abs(nonmember_coupled["value"]) >= NONMEMBER_SHARE * abs(coupled["value"])
               else "NON-MEMBER CONTROL CLEAN")
    if trial:
        out.append("FEASIBLE AS A TRIAL" if n80_coupled <= FEASIBLE_N else "NOT FEASIBLE AS A TRIAL AT THIS DOSE")
    return out
