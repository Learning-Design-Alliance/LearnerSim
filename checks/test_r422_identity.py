"""START_RHO 1 and LESSON_PREP 1 are byte-identical to the code before the switches (row 422, from row 411 K10 and K11).

Loads the pre-build world.py (git show of the commit before the one that added the switches, as another module) and the
current world.py at the defaults; builds a world, runs three school days and a targeted lesson, and compares every array
of the world and the main stream's state byte for byte (so a stray draw, which would shift a stream, shows). Sanity legs
show non-default START_RHO and LESSON_PREP change the output, that START_RHO 0.5 differs from 0, and that bad inputs
raise ValueError.
    python3 checks/test_r422_identity.py
"""
import importlib.util
import os
import subprocess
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
from earlier_defaults import set_earlier  # noqa: E402


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "LESSON_PREP = 1", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the switches are first committed
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_pre_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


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
    pre = load_pre()
    ref = run(pre)
    set_earlier(W)  # the pass's other defaults back at their earlier values (checks/earlier_defaults.py)
    assert W.START_RHO == 1 and W.LESSON_PREP == 1
    assert run(W) == ref, "defaults differ from the pre-build code"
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
    print("ROW 422 IDENTITY: PASS (START_RHO 1 and LESSON_PREP 1 = pre-build bytes, arrays and stream state; "
          "non-default values differ; out-of-range values raise)")


if __name__ == "__main__":
    main()
