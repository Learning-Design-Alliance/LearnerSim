#!/usr/bin/env python3
"""clean_switches' no_board arm (LearnerSim #472; formal/supports/README.md §25).

    python3 checks/test_no_board_arm.py

The leaderboard (`w.board`) is read only in `school_day`'s optional-practice factor
`exp(-VIS_COST hide on_board + VIS_PAP GOAL_SCALE GOAL_SCALE_VIS g_PAP (1 - on_board))`. The arm sets both terms to 0.
Checked here: the arm installs and its `on` form is the world.py default (so the release base is unchanged); under the
arm the board-on and board-off branches of one world are identical after three school days (N2's two arms); at the
defaults they differ (the arm removes something). Small worlds (N 300); no statistic is computed.
"""
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

MODEL = Path(__file__).resolve().parents[1] / "model"
os.environ["OVERRIDE"] = "N_LEARNERS=300"
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import clean_switches as C
import world as W

DEFAULTS = {k: getattr(W, k) for k in C.SWITCHES["no_board"]["set"]}
_BUILT = {}


def arms(seed):
    if seed not in _BUILT:
        w = W.build(seed)
        while w.day < 30:
            W.school_day(w)
        _BUILT[seed] = w
    out = {}
    for on in (False, True):
        b = W.branch(_BUILT[seed])
        b.board = on
        for _ in range(3):
            W.school_day(b)
        out[on] = b.opt_correct.copy()
    return out


def restore():
    for k, v in DEFAULTS.items():
        setattr(W, k, v)


@settings(max_examples=3, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(seed=st.integers(0, 3))
def check_arm_nulls_the_board(seed):
    C.install("no_board", W)
    try:
        r = arms(seed)
        assert np.array_equal(r[False], r[True]), "no_board: the board still changes optional practice"
    finally:
        restore()


def main():
    assert DEFAULTS == {"VIS_COST": 1.0, "VIS_PAP": 0.3}, DEFAULTS
    assert C.scope_problems("no_board") == []
    C.install("no_board", W, on=True)
    assert {k: getattr(W, k) for k in DEFAULTS} == DEFAULTS
    C.install("no_board", W)
    assert W.VIS_COST == 0.0 and W.VIS_PAP == 0.0
    restore()
    r = arms(0)
    assert not np.array_equal(r[False], r[True]), "at the defaults the board should change optional practice"
    check_arm_nulls_the_board()
    print("NO_BOARD ARM: PASS (installs, off at the defaults, board arms identical under it, different without it)")


if __name__ == "__main__":
    main()
