"""START_RHO 1 and LESSON_PREP 1 are byte-identical to the code before the switches (row 422, from row 411 K10 and K11).

The switches are older than this repository, so the reference is the current world.py with their steps undone
(checks/without_switch.py), loaded as another module, on world.py's own defaults. Builds a world, runs three school days and a targeted lesson, and compares every array
of the world and the main stream's state byte for byte (so a stray draw, which would shift a stream, shows). Sanity legs
show non-default START_RHO and LESSON_PREP change the output, that START_RHO 0.5 differs from 0, and that bad inputs
raise ValueError.
    python3 checks/test_r422_identity.py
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
sys.path.insert(0, str(ROOT / "checks"))
from without_switch import without  # noqa: E402


def run(M, seed=0, n=300):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(3):
        M.school_day(w)
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    w2 = M.build(seed)
    M._lesson_targeted(w2, np.arange(0, n, 2), [M.comp(d, 0) for d in M.TAUGHT])
    out["targeted"] = w2.theta.tobytes()
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def main():
    ref = run(without("r422"))
    assert W.START_RHO == 1 and W.LESSON_PREP == 1
    assert run(W) == ref, "defaults differ from the code without the switches"
    for name, val in (("START_RHO", 0.0), ("START_RHO", 0.5), ("LESSON_PREP", 0.0), ("LESSON_PREP", 2.0)):
        setattr(W, name, val)
        try:
            assert run(W) != ref, f"{name} {val} changed nothing: the comparison cannot fail"
        finally:
            setattr(W, name, 1.0)
    W.START_RHO = 0.0
    a = run(W)
    W.START_RHO = 0.5
    try:
        assert run(W) != a
    finally:
        W.START_RHO = 1.0
    for name, val in (("START_RHO", -0.1), ("START_RHO", 1.1), ("LESSON_PREP", -1.0)):
        setattr(W, name, val)
        try:
            W.N_LEARNERS = 50
            W.build(0)
        except ValueError:
            pass
        else:
            raise AssertionError(f"{name} {val} was accepted")
        finally:
            setattr(W, name, 1.0)
    print("ROW 422 IDENTITY: PASS (START_RHO 1 and LESSON_PREP 1 = the code without them, arrays and stream state; "
          "non-default values differ; out-of-range values raise)")


if __name__ == "__main__":
    main()
