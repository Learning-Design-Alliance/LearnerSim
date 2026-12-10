"""Stamina step 3: what each arm of the FATIGUE rival predicts for the discriminating readout.

The readout (the research programme's stamina methods review, "The discriminating test"): within a learner, is the
stamina slope in one subject tied to the slope in another once each subject's ability is held fixed? A trait-like
capacity says yes; expertise says each slope follows its own subject's ability and little else. A training term says
whether practice in one subject lowers the slope in another (general) or not (domain).

Every number here is a model pattern known in advance from the arm's construction (PROCESS rule 8): this script
shows the switch produces it at test length, so a data test can be planned against it. It reads no data.

Per arm, on one built world (seed given), each learner sits S independent tests of N items in maths and in science
(fresh items, every component). A learner's slope in a subject is the least-squares slope of item correctness on
centred position, averaged over sittings. Reported: the cross-subject correlation of slopes, raw and disattenuated
by the split-half (odd against even sittings) reliability of each subject's slope; the same with both subjects'
scores (and their squares) partialled out, because on the accuracy scale a slope depends on ability through the
response curve, so slopes correlate across subjects through shared ability even when no stamina is shared; the slope's correlation with its
own and the other subject's score; and, for the training arms, the science slope of learners given 60 days of maths
practice against those given none.

    OMP_NUM_THREADS=1 python3 model/diag/fatigue_rival.py --seed 0 [--sittings 40 --items 40]
"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import world as W  # noqa: E402

ARMS = {
    "base (STAMINA only)": {},
    "trait (FAT_SD .6, FAT_RHO .9)": {"FATIGUE": 1, "FAT_SD": .6, "FAT_RHO": .9},
    "unshared (FAT_SD .6, FAT_RHO 0)": {"FATIGUE": 1, "FAT_SD": .6, "FAT_RHO": 0.0},
    "expertise (FAT_EXP .6)": {"FATIGUE": 1, "FAT_EXP": .6},
    "training, general (FAT_TRAIN .3)": {"FATIGUE": 1, "FAT_TRAIN": .3, "FAT_TRAIN_SCOPE": "general"},
    "training, domain (FAT_TRAIN .3)": {"FATIGUE": 1, "FAT_TRAIN": .3, "FAT_TRAIN_SCOPE": "domain"},
}


def slopes(w, d, sittings, items):
    """Per learner and sitting: slope of correctness on centred position (per 10 items), and the score."""
    pos = (np.arange(items) - (items - 1) / 2.0) / 10.0
    out, score = [], []
    for _ in range(sittings):
        y, _ = W.test_score(w, d, n_items=items, upto=W.PER_DOMAIN - 1, raw=True)
        y = np.asarray(y, float)
        out.append((y * pos).sum(1) / (pos ** 2).sum())
        score.append(y.mean(1))
    return np.array(out).T, np.array(score).T


def corr(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def resid(y, *xs):
    """y less its least-squares fit on xs, their squares and a constant (ability held fixed, curve included)."""
    X = np.column_stack([np.ones(len(y))] + [c for x in xs for c in (x, x ** 2)])
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]


def read_arm(seed, over, sittings, items):
    saved = {k: getattr(W, k) for k in over}
    try:
        for k, v in over.items():
            setattr(W, k, v)
        w = W.build(seed)
        trained = np.zeros(W.N_LEARNERS, bool)
        if W.FATIGUE and W.FAT_TRAIN:
            trained = np.random.default_rng([seed, 77]).random(W.N_LEARNERS) < .5
            w.prac_days[trained, W.MATHS] = 60
        sm, am = slopes(w, W.MATHS, sittings, items)
        ss, as_ = slopes(w, W.SCIENCE, sittings, items)
        rel = {}
        for name, s in (("maths", sm), ("science", ss)):
            r = corr(s[:, ::2].mean(1), s[:, 1::2].mean(1))
            rel[name] = (2 * r / (1 + r)) if r > 0 else float("nan")
        mm, ms = sm.mean(1), ss.mean(1)
        raw = corr(mm, ms)
        ab_m, ab_s = am.mean(1), as_.mean(1)
        part = corr(resid(mm, ab_m, ab_s), resid(ms, ab_m, ab_s))
        rel_p = {}
        for name, s_ in (("maths", sm), ("science", ss)):
            r = corr(resid(s_[:, ::2].mean(1), ab_m, ab_s), resid(s_[:, 1::2].mean(1), ab_m, ab_s))
            rel_p[name] = (2 * r / (1 + r)) if r > 0 else float("nan")
        res = {"cross_subject_r": raw,
               "reliability": rel,
               "cross_subject_r_disattenuated": raw / np.sqrt(rel["maths"] * rel["science"]),
               "partial_r_given_both_scores": part,
               "partial_reliability": rel_p,
               "partial_r_disattenuated": part / np.sqrt(rel_p["maths"] * rel_p["science"]),
               "slope_vs_own_score": {"maths": corr(mm, am.mean(1)), "science": corr(ms, as_.mean(1))},
               "slope_vs_other_score": {"maths": corr(mm, as_.mean(1)), "science": corr(ms, am.mean(1))},
               "mean_slope": {"maths": float(mm.mean()), "science": float(ms.mean())}}
        if trained.any():
            res["science_slope_trained_minus_untrained"] = float(ms[trained].mean() - ms[~trained].mean())
            res["maths_slope_trained_minus_untrained"] = float(mm[trained].mean() - mm[~trained].mean())
        return res
    finally:
        for k, v in saved.items():
            setattr(W, k, v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--sittings", type=int, default=40)
    ap.add_argument("--items", type=int, default=40)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out = {"seed": a.seed, "sittings": a.sittings, "items": a.items, "learners": W.N_LEARNERS,
           "arms": {name: read_arm(a.seed, over, a.sittings, a.items) for name, over in ARMS.items()}}
    txt = json.dumps(out, indent=1)
    if a.out:
        with open(a.out, "w") as f:
            f.write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
