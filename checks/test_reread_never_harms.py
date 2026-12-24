#!/usr/bin/env python3
"""Rereading a skill, and doing nothing else, never leaves a learner below where they began.

A skill nobody has practised is reread five times, all on one day or on five days, is never recalled, and is then left for
200 days. Each learner's level is compared with their level before the first reread. This is run with every forgetting
switch alone and with every pair of them, each on the default memory rule and on the one-store rule (G9 0). A combination
that the simulator refuses is counted, not skipped in silence.

    python3 checks/test_reread_never_harms.py      # exit 1 if any check fails; about half a minute

OPEN FAILURE, listed by name in OPEN: R30_LAB_DAYS with G9 0. The claim it falls short of is the first line above. It takes
the reread gain away on its own clock while the ordinary slow forgetting takes part of the same gain, so the lowest learner
ends .001 to .022 below the start, after a gain of about .10, and up to .063 below it with a DUR_FORM, whose forgetting is
faster at first. Beside G9 it lost .10 to .20, and is refused. Awaiting a decision to refuse the switch everywhere. The test
fails if any other combination falls below the start, if a listed one stops doing so, or if one grows past SIZE.
"""
from __future__ import annotations

import itertools
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ["OVERRIDE"] = "N_LEARNERS=60"
sys.path.insert(0, str(ROOT / "model"))
os.chdir(ROOT / "model")
import numpy as np  # noqa: E402
import world as W  # noqa: E402

# Every switch that changes how a skill's gain is stored or fades, with a value that turns it on.
ON = {"R30_LAB_DAYS 1": {"R30_LAB_DAYS": 1.0}, "R30_LAB_DAYS 7": {"R30_LAB_DAYS": 7.0}, "R30_LAB_DAYS 30": {"R30_LAB_DAYS": 30.0},
      "R30_FLOOR_GAIN": {"R30_FLOOR_GAIN": 1}, "R30_RET_HALF": {"R30_RET_HALF": 2.0}, "DUR_FORM 1": {"DUR_FORM": 1},
      "DUR_FORM 2": {"DUR_FORM": 2}, "MEM_FLOOR 2": {"MEM_FLOOR": 2}, "MEM_SAV": {"MEM_SAV": 1}, "MEM_INTF": {"MEM_INTF": 1},
      "TWO_STORE": {"TWO_STORE": True}, "G9 1": {"G9": 1}, "G9_GFIX 0": {"G9_GFIX": 0}, "G9_GFIX 2": {"G9_GFIX": 2},
      "G9_GFIX 3": {"G9_GFIX": 3}, "G9_TT 1": {"G9_TT": 1, "G9_TT_MU": .02}, "G9_TT 2": {"G9_TT": 2, "G9_TT_RHO": .3},
      "G9_DL": {"G9_DL": 1, "G9_DL_PHI": .3}, "G9_CONS 1": {"G9_CONS": 1, "G9_CONS_K": .1},
      "G9_CONS 2": {"G9_CONS": 2, "G9_CONS_K": .3}, "G9_CONS 3": {"G9_CONS": 3, "G9_CONS_K": .5},
      "G9_CONS 4": {"G9_CONS": 4, "G9_CONS_K": .02}}
RULES = {"default": {}, "one store": {"G9": 0}}
DEFAULTS = {k: getattr(W, k) for v in [*ON.values(), *RULES.values()] for k in v}
LEAVES = ("G9_GFIX 0", "G9_GFIX 2", "G9_GFIX 3", "R30_FLOOR_GAIN", "R30_RET_HALF", "DUR_FORM 1", "DUR_FORM 2", "MEM_SAV", "TWO_STORE")
DAYS = [*range(1, 31), *range(40, 201, 10)]
ROUND = 1e-9                                                  # below this a difference is rounding


def switched(rule, names):
    for k, v in DEFAULTS.items():
        setattr(W, k, v)
    for part in (RULES[rule], *(ON[n] for n in names)):
        for k, v in part.items():
            setattr(W, k, v)


def lowest(apart):
    """The lowest any learner gets, less their level before the first reread (0 if never below), under the switches set now."""
    w = W.build(0)
    k = W.PER_DOMAIN - 1                                      # the last skill of the first domain
    assert w.last_prac[:, k].max() < 0, "the skill was already practised"
    idx, start = np.arange(len(w.theta)), w.theta[:, k].copy()
    low = 0.0
    for _ in range(5):  # settles: five rereads, a fixed schedule; nothing is iterated to convergence
        before = w.theta[:, k].copy()
        W.restudy(w, idx, k)
        assert (w.theta[:, k] > before).all(), "a reread taught nothing: the check would pass for no reason"
        if apart:
            w.day += 5
            W.decay_to(w, W.calendar(w.day))
            low = min(low, float((w.theta[:, k] - start).min()))
    now = W.calendar(w.day)
    for d in DAYS:
        W.decay_to(w, now + d)
        low = min(low, float((w.theta[:, k] - start).min()))
    return low


def combinations():
    for names in [(), *((n,) for n in ON), *itertools.combinations(ON, 2)]:
        used = [k for n in names for k in ON[n]]
        if len(used) == len(set(used)):                       # not two values of one switch
            yield from ((rule, names) for rule in RULES)


def test_rereading_never_harms():
    refused, held, below = 0, 0, {}
    for rule, names in combinations():
        switched(rule, names)
        try:
            low = min(lowest(False), lowest(True))
        except (W.ConfigError, NotImplementedError):          # at the build, or a pair of memory rivals at its first fading
            refused += 1
            continue
        if low < -ROUND:
            below[rule, names] = low
        else:
            held += 1
    print(f"        {held} combinations hold, {len(below)} are the open failure, {refused} are refused by the simulator")
    extra, gone = set(below) - OPEN, OPEN - set(below)
    assert not extra, f"rereading left a learner below the start: {sorted((k, round(below[k], 4)) for k in extra)}"
    assert not gone, f"listed as an open failure, but it holds or is refused now; take it off the list: {sorted(gone)}"
    grew = {k: round(-v, 4) for k, v in below.items() if -v > SIZE[any("DUR_FORM" in n for n in k[1])]}
    assert not grew, f"the open failure grew: {grew} below the start"
    assert held > 150, f"only {held} combinations were tried"


# R30_LAB_DAYS on the one-store rule: alone, and with each switch that leaves that rule's slow forgetting at work.
OPEN = {("one store", (r,)) for r in list(ON)[:3]} | {("one store", (r, n)) for r in list(ON)[:3] for n in LEAVES}
SIZE = {False: .023, True: .064}                              # the most a learner may end below the start: without and with a DUR_FORM


def test_refused_beside_the_default_rule():
    for value, rule in itertools.product((.05, 1.0, 30.0), (1, 5)):
        switched("default", ())
        W.R30_LAB_DAYS, W.G9 = value, rule
        try:
            W.build(0)
        except W.ConfigError as e:
            assert "R30_LAB_DAYS" in str(e) and "twice" in str(e), str(e)
        else:
            raise AssertionError(f"R30_LAB_DAYS {value} with G9 {rule} was built")
    switched("default", ())
    W.build(0)


def test_the_check_can_fail():
    """Without the refusal, the default rule beside the switch loses far more than the open failure does."""
    switched("default", ("R30_LAB_DAYS 7",))
    real, W._check_memory_config = W._check_memory_config, lambda: None
    try:
        assert lowest(False) < -.05, "the planted double fade was not seen"
    finally:
        W._check_memory_config = real


TESTS = [test_refused_beside_the_default_rule, test_the_check_can_fail, test_rereading_never_harms]


def main() -> int:
    bad = 0
    for t in TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {t.__name__}: {e}")
    switched("default", ())
    print(f"REREAD NEVER HARMS {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
