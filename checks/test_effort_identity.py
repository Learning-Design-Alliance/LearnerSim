"""EFF_HALF 10 and ENG_EPISODE 1 are byte-identical to the code before the switches.

Loads the pre-build world.py (git show of the commit before the one that added the switches, as another module; HEAD
until they are first committed) and the current world.py at the defaults; builds a world, runs twelve school days (two
Fridays, so the weekly engagement update runs) and a targeted lesson, and compares every array of the world and the main
stream's state byte for byte (a stray draw would shift the stream). Sanity legs: non-default EFF_HALF (.444 and .274, a
carry-over of .21 and .08 a day) and ENG_EPISODE 0 change the output and differ from each other; the day state's
stationary SD stays STATE_SD at any half-life and, with the engagement episode off, is sqrt(STATE_SD^2 + ENGAGE_SD^2)
with the engagement series zero; bad inputs raise ValueError at build.
    python3 checks/test_effort_identity.py
"""
import importlib.util
import math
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
    add = subprocess.check_output(["git", "log", "-S", "ENG_EPISODE = 1", "--format=%H", "--", "model/world.py"],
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


def run(M, seed=0, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(days):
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
    assert W.EFF_HALF == 10 and W.ENG_EPISODE == 1
    assert run(W) == ref, "defaults differ from the pre-build code"
    outs = {}
    for name, val in (("EFF_HALF", math.log(.5) / math.log(.21)), ("EFF_HALF", math.log(.5) / math.log(.08)),
                      ("EFF_HALF", 20.0), ("ENG_EPISODE", 0)):
        setattr(W, name, val)
        try:
            outs[(name, val)] = run(W)
            assert outs[(name, val)] != ref, f"{name} {val} changed nothing: the comparison cannot fail"
        finally:
            setattr(W, name, 10.0 if name == "EFF_HALF" else 1)
    vals = list(outs.values())
    assert all(vals[i] != vals[j] for i in range(len(vals)) for j in range(i)), "two settings gave one output"
    # the stationary SD is held at any half-life; engagement off holds tau's variance in the day state
    for eff, eng, sd_want, eng_zero in ((.444, 1, W.STATE_SD, False), (.274, 1, W.STATE_SD, False),
                                        (.444, 0, math.hypot(W.STATE_SD, W.ENGAGE_SD), True)):
        W.EFF_HALF, W.ENG_EPISODE, W.N_LEARNERS = eff, eng, 4000
        w = W.build(1)
        for _ in range(8):
            W.school_day(w)
        W.EFF_HALF, W.ENG_EPISODE = 10.0, 1
        assert abs(w.state.std() - sd_want) < .02, (eff, eng, w.state.std(), sd_want)
        assert (w.engage == 0).all() == eng_zero
    W.N_LEARNERS = 50
    for name, val in (("EFF_HALF", 0.0), ("EFF_HALF", -1.0), ("ENG_EPISODE", 2), ("ENG_EPISODE", -1)):
        setattr(W, name, val)
        try:
            W.build(0)
        except ValueError:
            pass
        else:
            raise AssertionError(f"{name} {val} was accepted")
        finally:
            setattr(W, name, 10.0 if name == "EFF_HALF" else 1)
    W.EFF_HALF, W.STATE_HL_SHORT = 5.0, 0.3
    try:
        W.build(0)
    except ValueError:
        pass
    else:
        raise AssertionError("EFF_HALF and STATE_HL_SHORT together were accepted")
    finally:
        W.EFF_HALF, W.STATE_HL_SHORT = 10.0, 0.0
    print("EFFORT-STATE IDENTITY: PASS (EFF_HALF 10 and ENG_EPISODE 1 = pre-build bytes, arrays and stream state; "
          "non-default values differ from it and each other; the stationary SD is held; out-of-range values raise)")


if __name__ == "__main__":
    main()
