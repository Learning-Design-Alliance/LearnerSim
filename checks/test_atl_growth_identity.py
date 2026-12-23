"""ATL_GROWTH 0 (the default) is byte-identical to the code before the switch; on with ATL_G 0 it is too.

Loads the pre-switch world.py (git show of the parent of the commit that added `ATL_GROWTH = 0`, as another module; HEAD
until it is first committed) and the current world.py at the defaults; builds a world of 300 learners, runs twenty
school days and a test sitting, and compares every array of the world, the sitting and the main stream's state byte for
byte. Legs: ATL_GROWTH 1 with ATL_G 0 gives the same bytes; ATL_GROWTH 1 at ATL_G 0.3 changes the run (the comparison
can fail).
    python3 checks/test_atl_growth_identity.py
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL / "evaluator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from earlier_defaults import set_before_d0076, set_before_d0085, take_d0087  # noqa: E402

set_before_d0076(W)  # D0076: the pre-switch code reads V8E_PHI_U .975
set_before_d0085(W)  # D0085: and the six base values before their move


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "ATL_GROWTH = 0", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the switch is first committed
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_pre_atl_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_atl", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_atl"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    return m


def run(M, seed=0, n=300, days=20):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(days):
        M.school_day(w)
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out["sitting"] = np.asarray(M.test_score(w, M.MATHS, form=5)).tobytes()
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def main():
    pre = load_pre()
    ref = run(pre)
    assert W.ATL_GROWTH == 0
    assert run(W) == ref, "ATL_GROWTH 0 differs from the pre-switch code"
    old = W.ATL_GROWTH, W.ATL_G
    try:
        W.ATL_GROWTH, W.ATL_G = 1, 0.0
        assert run(W) == ref, "ATL_GROWTH 1 with ATL_G 0 differs from the pre-switch code"
        W.ATL_G = 0.3
        assert run(W) != ref, "ATL_G 0.3 changed nothing: the comparison cannot fail"
    finally:
        W.ATL_GROWTH, W.ATL_G = old
    print("ATL_GROWTH IDENTITY: PASS (ATL_GROWTH 0, and 1 with ATL_G 0, = pre-switch bytes, arrays, sitting and stream "
          "state; ATL_G 0.3 changes the run)")


if __name__ == "__main__":
    main()
