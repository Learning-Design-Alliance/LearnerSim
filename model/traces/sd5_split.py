"""PSTATE review B2: K44 SD5 split on spent seeds 0-4, report-only, both PSTATE arms on one end-of-year-2 state.
Low attainers = ES1's bottom 35% of pre_maths. Groups by their ES1 answers: 'misconception-modal' (kind 1 on at least
half their ES1 items; Braithwaite's perseverators) and 'no misconception answer' (kind 1 on none; the nearest model
analogue of Variable/other learners). Reported: share with >= 1 inconsistent pair, group sizes. Source (K44 SD5):
Whole Number perseverators 36%, Variable 78%, Correct 16%. Computes ES rows only."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import world as W, patterns as P

seed = int(sys.argv[1]); assert seed in (0, 1, 2, 3, 4)
w = W.build(seed)
for day in range(W.SCHOOL_DAYS):
    if day == W.SUMMER_AT:
        W.test_score(w, W.MATHS, form=1301); W.decay_to(w, W.calendar(day)); W.test_score(w, W.MATHS, form=1301)
        pre = W.test_score(w, W.MATHS)
    W.school_day(w)
low = P.es1_low(pre)
out = {}
for arm in (0, 1):
    W.PSTATE = arm
    W.new_sitting(w)
    K_ = P.es1_answers(W.branch(w))
    inc = (K_[:, :, 0] != K_[:, :, 1]).any(1)
    mis = (K_ == 1).mean((1, 2)); right = (K_ == 0).mean((1, 2))
    g = {"misconception_modal": low & (mis >= .5), "no_misconception": low & (mis == 0),
         "no_misconception_not_all_right": low & (mis == 0) & (right < 1), "all_right": low & (right == 1)}
    out[f"pstate{arm}"] = {k: {"n": int(m.sum()), "share_inconsistent": float(inc[m].mean()) if m.any() else None} for k, m in g.items()}
print(json.dumps({"seed": seed, **out}))
