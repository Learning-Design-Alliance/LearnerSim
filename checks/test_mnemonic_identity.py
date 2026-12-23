"""MNEMONIC 0 (the default) is byte-identical to the code before the switch; on with no mnemonic given it is too.

Loads the pre-switch world.py (git show of the parent of the commit that added `MNEMONIC = 0`, as another module; HEAD
until it is first committed) and the current world.py at the defaults; builds a world of 300 learners, runs twelve
school days and a targeted lesson, and compares every array of the world and the main stream's state byte for byte (a
stray draw would shift the stream). Legs: MNEMONIC 1 with no w.mn_given set gives the same bytes (the switch acts only
through a given mnemonic); MNEMONIC 1 with a mnemonic given on every component changes the output (the comparison can
fail), and leaves the main stream's state and theta, half and last_prac after the lessons alone unchanged in a run of
lessons only (it draws from its own stream and writes only its own trace).
    python3 checks/test_mnemonic_identity.py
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
from earlier_defaults import set_before_d0076, set_before_d0085, take_d0087  # noqa: E402

set_before_d0076(W)  # D0076: the pre-switch code reads V8E_PHI_U .975
set_before_d0085(W)  # D0085: and the six base values before their move


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "MNEMONIC = 0", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the switch is first committed
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_pre_mn_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_mn", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_mn"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    return m


def run(M, seed=0, n=300, days=12, given=False):
    M.N_LEARNERS = n
    w = M.build(seed)
    if given:
        w.mn_given = np.ones(w.theta.shape, bool)
    for _ in range(days):
        M.school_day(w)
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("mn_")}
    w2 = M.build(seed)
    if given:
        w2.mn_given = np.ones(w2.theta.shape, bool)
    M._lesson_targeted(w2, np.arange(0, n, 2), [M.comp(d, 0) for d in M.TAUGHT])
    out["targeted"] = w2.theta.tobytes()
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def lessons_only(given, seed=0, n=300):
    W.N_LEARNERS = n
    w = W.build(seed)
    if given:
        w.mn_given = np.ones(w.theta.shape, bool)
    for day in (0, W.DAYS_PER_COMP):
        w.day = day
        W.decay_to(w, W.calendar(day))
        W.lessons(w)
    return {f: getattr(w, f).tobytes() for f in ("theta", "half", "last_prac", "fam", "span")}, \
        repr(w.rng.bit_generator.state), getattr(w, "mn_s", None)


def main():
    pre = load_pre()
    ref = run(pre)
    assert W.MNEMONIC == 0
    assert run(W) == ref, "MNEMONIC 0 differs from the pre-switch code"
    W.MNEMONIC = 1
    try:
        assert run(W) == ref, "MNEMONIC 1 with no mnemonic given differs from the pre-switch code"
        assert run(W, given=True) != ref, "a given mnemonic changed nothing: the comparison cannot fail"
        off, rng_off, _ = lessons_only(False)
        on, rng_on, mn_s = lessons_only(True)
        assert on == off and rng_on == rng_off, "a given mnemonic changed the map or the main stream in lessons alone"
        assert mn_s is not None and (mn_s > 0).any(), "no item was rescued"
    finally:
        W.MNEMONIC = 0
    print("MNEMONIC IDENTITY: PASS (MNEMONIC 0, and 1 with no mnemonic given, = pre-switch bytes, arrays and stream "
          "state; a given mnemonic changes the run, and in lessons alone writes only its own trace)")


if __name__ == "__main__":
    main()
