#!/usr/bin/env python3
"""Replays for the whole-model connection audit (formal/AUDIT.md), on LearnerSim's public functions only.

Each replay is a synthetic fixture that exercises one connection in the path from learner state to a mastery claim:

  1. state -> observation: two retention worlds whose repeated-item history laws are exactly equal (enumerated
     with fractions), and E3-A12 and BKT forecasts on the paired histories (`estimator.calibrate`, `run_filter`,
     `run_bkt`); and the claim-time cutoff: flipping the answers logged at the claim's timestamp leaves the filter's
     forecasts at that timestamp and `estimator.sites_at` unchanged.
  2. context and time -> target performance: a fresh, unaided, uncued attempt read from a restored world snapshot
     (`world.build`, `decay_to`, `attempt`) now, after 30 idle days, and on items 0.3 farther away.
  3. task domain: the practice-item sampler (`world.short_item`) with PRAC_SEL at its default (0) and switched on (1).
  4. uncertainty -> decision: `estimator.conjunctive` with a shared versus independent learner factor at equal
     marginal masses, and `estimator.compensatory` against `conjunctive` on a state with one failed component.

Nothing here reads data: every input is generated. Nothing reads or writes outside the LearnerSim checkout given
on the command line and the output file. The fixtures were drafted with OpenAI's ChatGPT and ported to the public
functions, rerun and checked by Claude Code; the parts of the original that needed a research-side claim reader are
not here (formal/AUDIT.md, "What is not replayed").

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 formal/replay/replay_public.py --learnersim . \
        --output formal/replay/results.json
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import subprocess
import sys
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

import numpy as np
from scipy.special import ndtri
from scipy.stats import norm

SEED = 20261207
REPEAT_OCCASIONS = 4
CALIBRATION_PAIRS = 2048
EVALUATION_PAIRS = 4096
# E3-A12's calibration options, as the estimator's registered arm names them.
A12 = {"decay_read": True, "engine": "own", "first_encounter": 3, "ref_cr_only": True, "d_freq_n": 30,
       "gap_dose_free": True, "gap_refit_ftol": 1e-10, "item_pool": ("eb", 1.0), "gap_term": "step+dose@all"}
MODULES = ("estimator.py", "e3_core.py", "e3_forgetting_laws.py", "flights/flown_forgetting.py", "world.py")


# ---------------------------------------------------------------- 1. state -> observation

def repeat_probabilities(rates):
    """P(correct) on the t-th repeat of one item: an equal mixture of a durable rate and an item-trace rate."""
    return tuple((rates[0] ** t + rates[1] ** t) / 4 for t in range(REPEAT_OCCASIONS))


def exact_repeat_law():
    """Both worlds' law over all 16 repeat histories, in exact arithmetic."""
    rates = (Fraction(3, 4), Fraction(1, 4))
    worlds = tuple(repeat_probabilities(r) for r in (rates, rates[::-1]))
    masses = [[math.prod(p if y else 1 - p for y, p in zip(h, w, strict=True))
               for h in itertools.product((0, 1), repeat=REPEAT_OCCASIONS)] for w in worlds]
    return worlds[0], {
        "world_order": ["durable_persists", "item_trace_persists"],
        "histories_enumerated": len(masses[0]),
        "mass_sums": [str(sum(m)) for m in masses],
        "exact_history_laws_equal": masses[0] == masses[1],
        "repeat_probabilities": [[str(p) for p in w] for w in worlds],
    }


def observations(est, answers, items, times):
    n, width = answers.shape
    return est.Obs(np.repeat(np.arange(n), width), np.tile(items, n), np.zeros(n * width, dtype=np.int64),
                   answers.astype(float).ravel(), np.tile(times, n), np.zeros(n * width, dtype=bool),
                   np.zeros(n * width, dtype=np.int8))


def fit(est, obs, n_items):
    return est.calibrate(obs, np.zeros(n_items, dtype=np.int64), np.zeros(n_items, dtype=bool), 1,
                         log=lambda *_: None, **A12)


def scores(y, p):
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return {"log_loss_nats": float(-(y * np.log(p) + (1 - y) * np.log1p(-p)).mean()),
            "brier": float(np.square(y - p).mean())}


def paired_repeat(est):
    """The two worlds share common random numbers, so their sampled histories are equal row for row."""
    repeat_p, law = exact_repeat_law()
    p = np.array(repeat_p, dtype=float)
    rng = np.random.default_rng(SEED)
    calibration = rng.random((CALIBRATION_PAIRS, REPEAT_OCCASIONS)) < p
    evaluation = rng.random((EVALUATION_PAIRS, REPEAT_OCCASIONS)) < p
    worlds = (evaluation, evaluation.copy())
    items, times = np.zeros(REPEAT_OCCASIONS, dtype=np.int64), est.DAY * np.arange(REPEAT_OCCASIONS)
    fitted = fit(est, observations(est, calibration, items, times), 1)
    preds = []
    for y in worlds:
        at = est.Att(observations(est, y, items, times))
        e3 = est.run_filter(at, fitted, adf=True, decay_read=True, engine="own")
        preds.append({"E3-A12": e3["P"], "BKT": est.run_bkt(at, fitted)["P"]})
    return {
        "exact_law": law,
        "sampled_histories_equal": bool(np.array_equal(*worlds)),
        "calibration_learners": CALIBRATION_PAIRS,
        "evaluation_learners_per_world": EVALUATION_PAIRS,
        "forecasts_identical_across_worlds": {m: bool(np.array_equal(v, preds[1][m])) for m, v in preds[0].items()},
        "scores_world_0": {m: scores(evaluation.ravel(), v) for m, v in preds[0].items()}
        | {"exact_repeat_oracle": scores(evaluation, p)},
    }


def claim_time_cutoff(est):
    """Answers logged at the claim's own timestamp are not evidence for the claim."""
    rng = np.random.default_rng(SEED)
    a, b = np.linspace(1., 1.6, 6), np.linspace(-1.75, 0.5, 6)
    items = np.arange(6)
    latent = rng.normal(0.8, 1., (650, 1))
    calibration = rng.random((650, 6)) < est.sigmoid(a * (latent - b))
    model = fit(est, observations(est, calibration, items, np.arange(6) * 2. * est.DAY), len(items))
    cohort = np.vstack([np.ones((1, 6)), rng.random((40, 6)) < est.sigmoid(a * (3.3 - b))])
    cohort = np.tile(cohort, (1, 6))
    times = np.arange(cohort.shape[1], dtype=float) * est.DAY
    eval_items = np.resize(items, cohort.shape[1])
    t = times[-1]

    def run(answers):
        at = est.Att(observations(est, answers, eval_items, times))
        return est.run_filter(at, model, adf=True, decay_read=True, engine="own") | {"_at": at}

    base = run(cohort)
    flipped = cohort.copy()
    flipped[:, -1] = 1 - flipped[:, -1]
    edited = run(flipped)
    at_t = base["_at"].t == t
    learners, T = np.arange(len(cohort)), np.full(len(cohort), t)
    before, after = est.sites_at(base, learners, T, 1), est.sites_at(edited, learners, T, 1)
    return {
        "learners": len(cohort),
        "answers_per_learner": int(cohort.shape[1]),
        "answers_at_claim_time_per_learner": int(at_t.sum() // len(cohort)),
        "forecasts_at_claim_time_unchanged": bool(np.array_equal(base["P"][at_t], edited["P"][at_t])),
        "claim_sites_unchanged": all(bool(np.array_equal(x, y)) for x, y in zip(before, after)),
        "evidence_count_excludes_claim_time_answer": bool(np.all(before[2] == cohort.shape[1] - 1)),
    }


# ---------------------------------------------------------------- 2-3. context, time and task domain

def world_bridge(world):
    with patch.object(world, "N_LEARNERS", 40):
        state = world.build(seed=41027)
    learner = np.arange(40)
    comp, composite = np.zeros(40, dtype=int), np.full(40, -1)
    baseline = state.theta.copy()

    def replay(horizon=0, distance=0.0, initial=state):
        snapshot = deepcopy(initial)
        if horizon:
            world.decay_to(snapshot, world.calendar(snapshot.day) + horizon)
        snapshot.item_dist = snapshot.item_dist + distance
        results = []
        # Fresh: no item trace and no prior exposure to the item.
        with patch.object(world, "item_lag", lambda _, idx, it, cal: np.full(len(idx), np.inf)), \
             patch.object(world, "retrievability", lambda strength, age: np.zeros(np.shape(strength))):
            for seed in range(40):
                trial = deepcopy(snapshot)
                trial.rng = np.random.default_rng([41027, 818, seed])
                results.append(world.attempt(trial, learner, 0, comp, composite, learn=False, log=False,
                                             hints=False, cued=np.zeros(len(learner), dtype=bool)))
        return float(np.mean(results))

    scope = {"fresh_unaided_uncued_now": replay(), "fresh_unaided_uncued_day_30": replay(30),
             "fresh_unaided_uncued_farther_items": replay(distance=.3)}
    higher = deepcopy(state)
    higher.theta *= 1.6
    higher.peak = higher.theta.copy()
    higher.fam.fill(.8)
    higher.fam_peak = higher.fam.copy()
    higher.last_prac.fill(0)
    higher.decay_cal = 0
    scope["raised_state_now"] = replay(initial=higher)
    scope["raised_state_day_30"] = replay(horizon=30, initial=higher)
    unchanged = bool(np.array_equal(state.theta, baseline)) and replay() == scope["fresh_unaided_uncued_now"]

    sample = np.zeros(2400, dtype=int)
    pools = {}
    for mode in (0, 1):
        with patch.object(world, "PRAC_SEL", mode):
            sampler = deepcopy(state)
            sampler.rng = np.random.default_rng(944)
            chosen = world.short_item(sampler, sample, np.zeros(len(sample), dtype=int))
        counts = np.unique(chosen, return_counts=True)[1]
        pools[f"PRAC_SEL={mode}"] = {"distinct_items": int(len(counts)),
                                     "largest_item_share": float(counts.max() / len(chosen))}
    return {"learners": 40, "outcomes_per_condition": 1600, "world_scope": scope,
            "snapshot_unchanged_by_replays": unchanged, "practice_sampler": pools,
            "default_PRAC_SEL": int(world.PRAC_SEL)}


# ---------------------------------------------------------------- 4. uncertainty -> decision

def composites(est):
    m = np.full((1, 2), ndtri(.96))
    z, o = np.zeros((1, 2)), np.ones((1, 2))
    common = {"m": m, "mg": np.zeros(1), "vg": np.ones(1), "v": o}
    out = {"marginal_mass_each_component": .96}
    for label, load, resid, exact in (("shared_factor", o, z, .96), ("independent", z, o, .96 ** 2)):
        joint = float(est.conjunctive(common | {"load": load, "resid": resid}, z, (0, 1), np.zeros(2),
                                      draws=100000)[0])
        out[label] = {"joint_mass": joint, "exact": exact, "issues_at_95": joint >= .95}
    critical = common | {"m": np.array([[3., -1.]]), "load": z, "resid": o * .0001}
    mean, var = est.compensatory(critical, z, [.9, .1], [0, 1])
    out["one_failed_component"] = {
        "weighted_latent_mass": float(norm.sf(-mean[0] / np.sqrt(var[0]))),
        "all_components_mass": float(est.conjunctive(critical, z, (0, 1), np.zeros(2), draws=100000)[0]),
    }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--learnersim", type=Path, required=True, help="a LearnerSim checkout")
    ap.add_argument("--output", type=Path, required=True, help="the aggregate JSON to write")
    args = ap.parse_args()
    root = args.learnersim.resolve()
    sys.path.insert(0, str(root / "model"))
    import estimator
    import pandas
    import scipy
    import world
    from flights import flown_forgetting

    estimator.set_forgetting(flown_forgetting.law("cur"))
    repeat = paired_repeat(estimator)
    cutoff = claim_time_cutoff(estimator)
    result = {
        "learnersim_commit": subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip(),
        "module_sha256": {n: hashlib.sha256((root / "model" / n).read_bytes()).hexdigest() for n in MODULES},
        "runtime": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
                    "pandas": pandas.__version__},
        "e3_forgetting": estimator.FORGET.describe(),
        "1_state_to_observation": {"paired_repeat_worlds": repeat, "claim_time_cutoff": cutoff},
        "2_3_context_time_and_task_domain": world_bridge(world),
        "4_uncertainty_to_decision": composites(estimator),
    }
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
