"""The V1 default-off switches (D0036 carry-over: COND_LEVEL, CARRY_KAPPA, CARRY_TAU; D0037 attendance: ABSENT_DAYS)
are byte-identical to the code before them at their defaults.

The switches are older than this repository, so the reference is the current world.py with their steps undone
(checks/without_switch.py), loaded as another module; on world.py's defaults (the release base) and on the release base's full override,
builds a world, runs 50 school days (two lesson days), then a targeted lesson, and compares every array of the world
and the main stream's state byte for byte (so a stray draw, which would shift a stream, shows). Sanity legs show each
switch on changes the output and that a bad ABSENT_DAYS raises ValueError. The whole-run comparison (patterns.py on
both codes, every statistic) is recorded in D0036.
    python3 checks/test_v1_switches_identity.py
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL / "evaluator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import world as W  # noqa: E402
import release_base  # noqa: E402
sys.path.insert(0, str(ROOT / "checks"))
from without_switch import without  # noqa: E402

SWITCHES = {"COND_LEVEL": 0.0, "CARRY_KAPPA": 0.0, "CARRY_TAU": 360.0, "ABSENT_DAYS": 0}


def configure(M, rel):
    for pair in release_base.REL_OVERRIDE if rel else ():
        k, v = pair.split("=")
        old = getattr(M, k)
        setattr(M, k, type(old)(v) if not isinstance(old, bool) else v in ("1", "True", "true"))


def run(M, seed=0, n=200, days=50, shift_at=None):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(days):
        if w.day == shift_at:  # a harness changing the learning-conditions level (D0036)
            w.cond = 0.0
        M.school_day(w)
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out["rng"] = repr(w.rng.bit_generator.state)
    w2 = M.build(seed)
    M._lesson_targeted(w2, np.arange(0, n, 2), [M.comp(d, 0) for d in M.TAUGHT])
    out["targeted"] = w2.theta.tobytes()
    return out


def main():
    pre = without("v1")
    for k, v in SWITCHES.items():
        assert getattr(W, k) == v, f"{k} is not at its off value"
    for rel in (False, True):
        configure(pre, rel)
        configure(W, rel)
        ref = run(pre)
        assert run(W) == ref, f"defaults differ from the code without the switches ({'release override' if rel else 'world defaults'})"
        assert run(pre, seed=1) == run(W, seed=1), "defaults differ from the code without the switches (seed 1)"
    for name, val in (("COND_LEVEL", -1.0), ("ABSENT_DAYS", 10)):
        setattr(W, name, val)
        try:
            assert run(W) != ref, f"{name} {val} changed nothing: the comparison cannot fail"
        finally:
            setattr(W, name, SWITCHES[name])
    W.CARRY_KAPPA = 0.5  # steady conditions: the record equals the level, so nothing changes (by design)
    try:
        assert run(W) == ref, "CARRY_KAPPA with steady conditions changed the output"
        W.COND_LEVEL = -1.0
        on = run(W, shift_at=20)
        W.CARRY_KAPPA = 0.0
        assert on != run(W, shift_at=20), "CARRY_KAPPA 0.5 changed nothing after a change of conditions"
    finally:
        W.CARRY_KAPPA, W.COND_LEVEL = 0.0, 0.0
    for val in (-1, 200, 2.5):
        W.ABSENT_DAYS = val
        try:
            W.N_LEARNERS = 50
            W.build(0)
        except ValueError:
            pass
        else:
            raise AssertionError(f"ABSENT_DAYS {val} was accepted")
        finally:
            W.ABSENT_DAYS = 0
    print("V1 SWITCHES IDENTITY: PASS (COND_LEVEL, CARRY_KAPPA, CARRY_TAU and ABSENT_DAYS at their defaults = "
          "the code without them, arrays and stream state, world defaults and the release override, seeds 0 and 1; "
          "COND_LEVEL and ABSENT_DAYS on differ; CARRY_KAPPA changes nothing under steady conditions and differs after a "
          "change; a bad ABSENT_DAYS raises)")


if __name__ == "__main__":
    main()
