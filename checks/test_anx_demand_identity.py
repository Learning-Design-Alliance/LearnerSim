"""ANX_DEMAND 0 (the default) is byte-identical to the code before the switch; on with every strength at 0 it is too.

Loads the pre-switch world.py (git show of the parent of the commit that added `ANX_DEMAND = 0`, as another module; HEAD
until it is first committed) and the current world.py at the defaults; builds a world of 300 learners, runs twelve
school days, then four test sittings (fresh items, a fixed form given twice, the world's own item table, multiple
choice), and compares every array of the world, every sitting's responses and the main stream's state byte for byte (a
stray draw would shift the stream). Legs: ANX_DEMAND 1 with ANX_DC, ANX_DC2 and ANX_OMIT_P at 0 gives the same bytes
(the switch acts only through its strengths); ANX_DEMAND 1 at its placeholder strengths with an omission rate changes
the sittings (the comparison can fail) and still leaves the main stream's state and every world array unchanged (it
draws only from its own stream and writes only its own attributes).
    python3 checks/test_anx_demand_identity.py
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
    add = subprocess.check_output(["git", "log", "-S", "ANX_DEMAND = 0", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the switch is first committed
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    tmp = MODEL / "_world_pre_anx_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_anx", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_anx"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    return m


def run(M, seed=0, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(days):
        M.school_day(w)
    sits = [M.test_score(w, M.MATHS, raw=True)[0], M.test_score(w, M.MATHS, form=5, raw=True)[0],
            M.test_score(w, M.MATHS, form=5, raw=True)[0], M.test_score(w, M.SCIENCE, item_table=True, raw=True)[0],
            M.test_score(w, M.MATHS, fmt="mc", n_items=20)]
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("anx")}
    out["sittings"] = b"".join(np.asarray(s).tobytes() for s in sits)
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def main():
    pre = load_pre()
    ref = run(pre)
    assert W.ANX_DEMAND == 0
    assert run(W) == ref, "ANX_DEMAND 0 differs from the pre-switch code"
    old = {k: getattr(W, k) for k in ("ANX_DEMAND", "ANX_DC", "ANX_DC2", "ANX_OMIT_P")}
    try:
        W.ANX_DEMAND, W.ANX_DC, W.ANX_DC2, W.ANX_OMIT_P = 1, 0.0, 0.0, 0.0
        assert run(W) == ref, "ANX_DEMAND 1 with every strength at 0 differs from the pre-switch code"
        W.ANX_DC, W.ANX_DC2, W.ANX_OMIT_P = -0.3, 0.1, 0.05  # large, so a 300-learner sitting must move
        on = run(W)
        assert on["sittings"] != ref["sittings"], "the switch on changed no response: the comparison cannot fail"
        assert {k: v for k, v in on.items() if k != "sittings"} == {k: v for k, v in ref.items() if k != "sittings"}, \
            "the switch on changed the main stream or a world array"
    finally:
        for k, v in old.items():
            setattr(W, k, v)
    print("ANX_DEMAND IDENTITY: PASS (ANX_DEMAND 0, and 1 with every strength at 0, = pre-switch bytes, arrays, sittings "
          "and stream state; on, the sittings change and the main stream and world arrays do not)")


if __name__ == "__main__":
    main()
