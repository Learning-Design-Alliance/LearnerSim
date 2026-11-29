"""Aggregate traces/p8_amend2_pcheck.py's per-run files into out/spacing-p8/amend2/practice-check.json (Amendment 2,
change (3) (a)). Usage: p8_amend2_pcheck_sum.py <run dir> <world.py sha256> <out.json>"""
import json, sys
import numpy as np
D, sha, out = sys.argv[1], sys.argv[2], sys.argv[3]
L = lambda a, s: json.load(open(f"{D}/{a}-{s}.json"))  # noqa: E731
rv, rr, rq, r_l, per = [], [], [], [], []
for s in range(10):
    a, b = L("full_q0", s), L("space_off_q0y", s)
    v = b["maths_y2_mean"] / a["maths_y2_mean"] - 1
    run = (b["maths_y1_mean"] + b["maths_y2_mean"]) / (a["maths_y1_mean"] + a["maths_y2_mean"]) - 1
    qa, qb = a["maths_y2_quit_share"], b["maths_y2_quit_share"]
    q = (qb / qa - 1) if qa > 0 else (0.0 if qb == 0 else float("inf"))
    asg = [bb / aa - 1 for aa, bb in zip(a["assigned_all"], b["assigned_all"])]
    rv.append(v); rr.append(run); rq.append(q)
    r_l.append(float(np.corrcoef(a["maths_y2_per_learner"], b["maths_y2_per_learner"])[0, 1]))
    per.append({"seed": s, "rel_volume_y2": v, "rel_volume_run": run, "quit_share_ref": qa, "quit_share_cmp": qb,
                "rel_assigned_run_by_taught_domain": asg, "per_learner_r_y2": r_l[-1]})
res = {"date": "2026-11-12", "by": "P8 Amendment 2 agent", "change": "(3) (a), pre-stated in rival_spacing_p8_amend2.py section 4 (committed) before this re-measure",
       "script": "traces/p8_amend2_pcheck.py (one main-stream world per arm and seed; read-only counter on world.attempt; the amendment's yoke; no test scored, no P8 value computed)",
       "world_py_sha256": sha, "N": 1500, "seeds": list(range(10)), "pair": "space_off_q0y (SPACE_RULE none, Q0 -50, assignment yoked to full_q0) vs full_q0 (Q0 -50)",
       "rule": "FAILS if |rel. year-2 maths attempts per learner| > .02 or |rel. maths quit share| > .10",
       "rel_volume_y2_mean": float(np.mean(rv)), "rel_volume_y2_range": [float(min(rv)), float(max(rv))],
       "rel_volume_run_mean": float(np.mean(rr)), "rel_quit_mean": float(np.mean(rq)),
       "per_learner_r_y2_mean": float(np.mean(r_l)), "per_seed": per,
       "for_comparison": "unyoked, same protocol (Amendment 1, amendment1-practice-check.json): -4.63% [-4.90%, -4.43%]"}
res["check"] = "FAILS" if abs(res["rel_volume_y2_mean"]) > .02 or abs(res["rel_quit_mean"]) > .10 else "PASSES"
res["every_seed_within_volume_rule"] = all(abs(x["rel_volume_y2"]) <= .02 for x in per)
json.dump(res, open(out, "w"), indent=1)
print(res["check"], res["rel_volume_y2_mean"], res["rel_volume_y2_range"], res["rel_quit_mean"])
