import json, sys, numpy as np
from scipy.stats import t
D = "/dev/shm/p8amend2/diag"
Q = ["assigned", "extra_days", "skipped", "optional", "attempts", "days", "opt_days", "prac_days"]
DOM = ["maths", "science", "verbal", "history"]
def L(a, s):
    z = np.load(f"{D}/{a}-{s}.npz"); return z["S"], z["quit_days"], z["prac_days"], float(z["wall"])
def ci(x):
    x = np.asarray(x, float); m = x.mean()
    if len(x) < 2: return [m, m, m]
    h = t.ppf(.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)); return [float(m), float(m - h), float(m + h)]
def pair(ref, cmp, seeds, quit_on):
    per = {k: [] for k in ("rel_gap", "assign_extra", "skip", "optional", "quit_loss", "share_assign", "share_skip",
                            "share_optional", "share_quit", "ref_extra_day_rate", "cmp_extra_day_rate", "ref_opt_per_day",
                            "cmp_opt_per_day", "ref_skip_per_assigned", "cmp_skip_per_assigned", "ref_opt_day_share",
                            "cmp_opt_day_share", "learners_less_optional", "r_learner_attempts")}
    quint = []
    other = {d: [] for d in DOM}
    walls = []
    for s in seeds:
        A, qa, pa, wa = L(ref, s); B, qb, pb, wb = L(cmp, s); walls += [wa, wb]
        M = 0; y = 1
        a, b = A[y, :, :, M], B[y, :, :, M]  # [quantity, learner]
        ref_att = a[4].sum()
        gap = b[4].sum() - ref_att
        dA = (b[0] - a[0]).sum(); dS = (b[2] - a[2]).sum(); dO = (b[3] - a[3]).sum()
        dQ = gap - (dA - dS + dO)  # minus the change in quit loss (0 with quitting off)
        assert quit_on or abs(dQ) < 1e-6, dQ
        per["rel_gap"].append(gap / ref_att)
        per["assign_extra"].append(dA / ref_att); per["skip"].append(-dS / ref_att); per["optional"].append(dO / ref_att)
        per["quit_loss"].append(dQ / ref_att)
        for k, v in (("share_assign", dA), ("share_skip", -dS), ("share_optional", dO), ("share_quit", dQ)):
            per[k].append(v / gap)
        days = a[5].sum()
        per["ref_extra_day_rate"].append(a[1].sum() / days); per["cmp_extra_day_rate"].append(b[1].sum() / days)
        per["ref_opt_per_day"].append(a[3].sum() / days); per["cmp_opt_per_day"].append(b[3].sum() / days)
        per["ref_skip_per_assigned"].append(a[2].sum() / a[0].sum()); per["cmp_skip_per_assigned"].append(b[2].sum() / b[0].sum())
        per["ref_opt_day_share"].append(a[6].sum() / days); per["cmp_opt_day_share"].append(b[6].sum() / days)
        per["learners_less_optional"].append(float((b[3] < a[3]).mean()))
        per["r_learner_attempts"].append(float(np.corrcoef(a[4], b[4])[0, 1]))
        qq = np.digitize(a[4], np.quantile(a[4], [.2, .4, .6, .8]))
        quint.append([[float((b[4] - a[4])[qq == j].sum() / a[4][qq == j].sum()),
                       float((b[0] - a[0])[qq == j].sum() / a[4][qq == j].sum()),
                       float(-(b[2] - a[2])[qq == j].sum() / a[4][qq == j].sum()),
                       float((b[3] - a[3])[qq == j].sum() / a[4][qq == j].sum())] for j in range(5)])
        for j, dn in enumerate(DOM):
            other[dn].append(float(B[:, 4, :, j].sum() / A[:, 4, :, j].sum() - 1))
    out = {"seeds": list(seeds), "per_seed_mean_and_95ci": {k: ci(v) for k, v in per.items() if not (not quit_on and k in ("quit_loss", "share_quit"))},
           "range": {k: [float(min(v)), float(max(v))] for k, v in per.items() if k in ("rel_gap", "assign_extra", "skip", "optional", "share_optional", "share_assign")},
           "by_quintile_of_reference_y2_attempts": {f"Q{j+1}": dict(zip(["rel_gap", "assign_extra", "skip", "optional"],
                                                                         [ci([quint[s][j][c] for s in range(len(seeds))]) for c in range(4)])) for j in range(5)},
           "rel_volume_whole_run_by_domain": {d: ci(v) for d, v in other.items()}, "wall_s_mean": float(np.mean(walls))}
    return out
res = {"date": "2026-11-12", "by": "P8 Amendment 2 agent (STEP 1 diagnosis)",
       "script": "diag.py (agent working copy): read-only counters (a wrapper on world.attempt; per-day deltas of w.assigned, w.skipped, w.opt_n around school_day); no test scored, no P8 value computed",
       "world_py_sha256": sys.argv[1], "N": 1500, "window": "year 2 maths (school days 180-359, after the summer decay), as Amendment 1's check",
       "identity": "net year-2 attempts gap = assigned-extras term (2 x change in mastery-extra days) - change in skipped + change in optional - change in quit loss; shares are of the net gap (they sum to 1); contributions are relative to the reference arm's attempts",
       "intervals": "mean over seeds with a 95% t interval (seeds independent); range beside",
       "pairs": {"space_off_q0 vs full_q0 (Q0 -50 in both)": pair("full_q0", "space_off_q0", range(10), False),
                 "space_off vs full (frozen pair)": pair("full", "space_off", range(5), True)}}
print(json.dumps(res, indent=1))
