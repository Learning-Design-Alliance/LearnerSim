"""R401_SDF off is byte-identical to the code before the switch (row 401, same-day failure rule).

The reference is code without the switch: a world.py with the two `if R401_SDF:` steps taken out of its text, loaded as
another module. The commit that added the switch predates this repository's history (1.0.0, its first commit, already has
it), so the code before it cannot be read here.
  HISTORY  the review sequence on both item-memory paths, from one shared world, by 1.0.0's code without the switch
           (git show) and by the current code at R401_SDF 0: every array the same byte for byte. Forms 1 and 2 are the
           same as 1.0.0's own. One shared world, so a default changed since 1.0.0 outside these paths cannot matter.
  WHOLE    the same build, three school days and the review sequence by the current code without the switch and by the
           current code at R401_SDF 0: the same byte for byte, on world.py's defaults.
Sanity legs: forms 1, 2 and 3 each change something in both, so the comparisons can fail; form 3 is not form 2; without
the answer shown forms 2 and 3 are off (D0082).
    python3 checks/test_r401sdf_identity.py
"""
import importlib.util
import os
import re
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
import patterns as P  # noqa: E402
import world as W  # noqa: E402

sys.path.insert(0, str(ROOT / "checks"))
from earlier_defaults import set_before_d0085  # noqa: E402

FIRST = "f95eea9c9273cd1f43048bd72b66fe2c353238ef"  # LearnerSim 1.0.0, this repository's first commit
N = 300
# the switch's step in update_stability and fact_update_stability: the test and its one assignment
STEP = re.compile(r"^ +if R401_SDF:.*\n +new = _r401_sdf\(.*\)\n", re.M)


def without_switch(src):
    out, n = STEP.subn("", src)
    assert n == 2, f"expected the switch's step in two functions, found {n}"
    assert "= _r401_sdf(" not in out and "if R401_SDF:" not in out, "a use of the switch is left"
    return out


def load(name, src):
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    m.N_LEARNERS = N
    return m


def days(M, seed=0):
    M.N_LEARNERS = N
    w = M.build(seed)
    for _ in range(3):
        M.school_day(w)
    return w


def arrays(w):
    return {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and v.dtype != object}


def reviews(M, w, facts, seed=0):
    """The graded sequence on copies of w, by M's two update functions."""
    c = W.calendar(w.day)
    k = W.comp(W.MATHS, 0)
    ev, it = facts
    out = {}
    g = np.random.default_rng([seed, 4017])
    for fn, idx, item in (("update_stability", np.arange(N), np.full(N, k * W.ITEMS_PER_COMP + 3)),
                          ("fact_update_stability", ev, it)):
        for fb in (False, True):
            b = W.branch(w)
            for study, day in [(True, c), (False, c), (False, c), (True, c), (False, c), (False, c + 1), (False, c + 1)]:
                p = g.uniform(0.3, 0.95, len(idx))
                y = g.random(len(idx)) < p
                getattr(M, fn)(b, idx, item, None if study else y, np.zeros(len(idx)) if study else p, day,
                               study=study, feedback=(fb and not study))
            out[f"{fn}_fb{int(fb)}"] = arrays(b)
    return out


def whole(M, facts):
    w = days(M)
    return arrays(w), reviews(M, w, facts)


def main():
    cur = (MODEL / "world.py").read_text()
    first = subprocess.check_output(["git", "show", f"{FIRST}:model/world.py"], cwd=ROOT, text=True)
    pre, v1, bare = load("world_pre", without_switch(first)), load("world_v1_0_0", first), load(
        "world_bare", without_switch(cur))
    for m in (W, bare):
        set_before_d0085(m)  # D0085: 1.0.0 has the six base values before their move
    default = W.R401_SDF
    try:
        W.R401_SDF = 0
        w = days(W)
        facts = P._facts(W.branch(w), W.comp(W.TYPING, 3), 2.0, 7701)[:2]
        off = reviews(W, w, facts)
        assert off == reviews(pre, w, facts), "R401_SDF 0 differs from 1.0.0's code without the switch"
        off_whole = whole(W, facts)
        assert off_whole == whole(bare, facts), "R401_SDF 0 differs from the current code without the switch"
        got = {}
        for mode in (1, 2, 3):
            W.R401_SDF = mode
            got[mode] = reviews(W, w, facts)
            for fn in ("update_stability", "fact_update_stability"):
                assert got[mode][f"{fn}_fb1"] != off[f"{fn}_fb1"], f"R401_SDF {mode} changed nothing on {fn}"
                assert (got[mode][f"{fn}_fb0"] == off[f"{fn}_fb0"]) == (mode != 1), f"{fn}, form {mode}, answer not shown"
            assert whole(W, facts) != off_whole, f"R401_SDF {mode} changed nothing in the whole run"
            if mode < 3:  # 1.0.0 has forms 1 and 2
                v1.R401_SDF = mode
                assert got[mode] == reviews(v1, w, facts), f"R401_SDF {mode} differs from 1.0.0's"
        assert got[3] != got[2], "form 3 is form 2: its floor changed nothing"
    finally:
        W.R401_SDF = default
    print("R401_SDF IDENTITY: PASS (off = the code without the switch, 1.0.0's and the current one's, on both paths and "
          "both feedback sequences; forms 1 and 2 = 1.0.0's; forms 1, 2, 3 differ from off)")


if __name__ == "__main__":
    main()
