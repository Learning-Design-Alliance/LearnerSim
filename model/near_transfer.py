"""How much of a gain passes to an untaught neighbour: the read-out of K55a_near_ratio_dm (#375).

    python3 near_transfer.py [--seed N]                       # one world: the ratio and its two gains
    OVERRIDE="C_COUPLING=0" python3 near_transfer.py          # the same with coupling off: what the tasks alone pass on

The source (Fuchs et al. 2024, https://doi.org/10.1037/edu0000911) taught second graders one of two areas in 45 lessons
over 15 weeks. The gain of the area that was not taught, over its gain when it was taught directly, is .25 to .78 over four
measures (abstract; Table 2).

near_ratio(w) does the nearest thing the simulator has. From one school day the world is branched into three arms that
live the same DAYS school days. Two arms add 48 sessions of 6 attempts, on 3 school days in 5: the transfer arm on maths
skill q4 (B), the direct arm on maths skill q5 (A); the control arm adds nothing. All three then answer the same ITEMS
tasks that need q4, q5 and q6 together, without help and without learning. The statistic is
    (transfer arm - control) / (direct arm - control)      in the share answered right.
Both arms have the same dose. B is a part of the task as well as a neighbour of A, so the ratio can be above 0 with no
coupling: read it beside the run with C_COUPLING 0. The registry entry lists the other mismatches with the source.

Each arm's extra attempts, and the final tasks, draw from streams of their own, the same in every arm, so that the arms
differ by what was practised. The world handed in is left as it was. Report-only; the pattern run does not call it.

  K55a_near_ratio_dm     the ratio; NaN where the direct arm gained nothing
  K55a_near_ratio_dm_se  its standard error over learners in this world (delta method; seeds vary more)
  K55a_transfer_gain, K55a_direct_gain   the numerator and denominator
"""
from __future__ import annotations

import argparse
import json

import numpy as np

import world as W

START = 100            # school day the arms branch from: before the curriculum reaches q4 or q5
DAYS = 80              # 16 school weeks
WEEK, ON, PER_SESSION = 5, 3, 6  # 3 sessions a week of 6 attempts: 48 sessions
ITEMS = 60
EDGE = (4, 5, 6)       # the maths tasks read; q4 is B, q5 is A
STREAM = 5511


def arm(w, taught=()):
    """Each learner's share right on the tasks after DAYS school days with extra practice on the maths skills in taught
    (positions in the domain, taken in turn over a session's attempts; none: the control arm). w is not changed."""
    b = W.branch(w)
    every, none = np.arange(W.N_LEARNERS), np.full(W.N_LEARNERS, -1)
    own = np.random.default_rng([int(w.seed), STREAM, 0])
    day = 0

    def practise(x):
        nonlocal day
        day += 1
        if not taught or (day - 1) % WEEK >= ON:
            return
        main, x.rng = x.rng, own
        for j in range(PER_SESSION):
            k = W.comp(W.MATHS, taught[j % len(taught)])
            W.attempt(x, every, W.MATHS, np.full(len(every), k), none, log=False)
        x.rng = main

    for _ in range(DAYS):
        W.school_day(b, extra=practise)
    W.new_sitting(b)
    b.rng = np.random.default_rng([int(w.seed), STREAM, 1])
    task = b.hyper.index((W.MATHS, tuple(W.comp(W.MATHS, q) for q in EDGE)))
    right = np.zeros(len(every))
    for _ in range(ITEMS):
        right += W.attempt(b, every, W.MATHS, none, np.full(len(every), task), learn=False, log=False, help_ok=False)
    return right / ITEMS


def ratio(control, transfer, direct):
    """The keys, from each learner's score in the three arms (the same learners in each)."""
    num, den = np.asarray(transfer) - control, np.asarray(direct) - control
    r = se = float("nan")
    if den.mean() > 0:
        r = float(num.mean() / den.mean())
        se = float((num - r * den).std(ddof=1) / len(num) ** .5 / den.mean())
    return {"K55a_near_ratio_dm": r, "K55a_near_ratio_dm_se": se,
            "K55a_transfer_gain": float(num.mean()), "K55a_direct_gain": float(den.mean())}


def near_ratio(w):
    return ratio(arm(w), arm(w, (EDGE[0],)), arm(w, (EDGE[1],)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    w = W.build(a.seed)
    for _ in range(START):
        W.school_day(w)
    print(json.dumps({"seed": a.seed, **near_ratio(w)}))


if __name__ == "__main__":
    main()
