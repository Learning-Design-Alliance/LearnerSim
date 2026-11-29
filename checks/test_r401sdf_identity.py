"""R401_SDF off is byte-identical to the code before the switch (row 401, same-day failure rule).

Runs the same build, three school days and a graded sequence on both item-memory paths with the pre-build world.py
(git show of the commit before the one that added the switch, loaded as another module) and the current world.py at R401_SDF 0, and compares every array of
the world byte for byte. A sanity leg shows R401_SDF 1 and 2 do change something, so the comparison could fail.
    python3 checks/test_r401sdf_identity.py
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
import patterns as P  # noqa: E402
import world as W  # noqa: E402
sys.path.insert(0, str(ROOT / "checks"))
from earlier_defaults import set_earlier  # noqa: E402


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "R401_SDF = 0", "--format=%H", "--", "model/world.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"  # HEAD: before the switch is first committed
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


def FACTS(n, M):
    W.N_LEARNERS = n
    w0 = W.build(0)
    for _ in range(3):
        W.school_day(w0)
    ev, it, _, _ = P._facts(W.branch(w0), W.comp(W.TYPING, 3), 2.0, 7701)
    return ev, it


def run(M, seed=0, n=300):
    M.N_LEARNERS = n
    w = M.build(seed)
    for _ in range(3):
        M.school_day(w)
    c = M.calendar(w.day)
    out = {}
    k = M.comp(M.MATHS, 0)
    ev, it = FACTS(n, M)
    g = np.random.default_rng([seed, 4017])
    for fn, idx, item in (("update_stability", np.arange(n), np.full(n, k * M.ITEMS_PER_COMP + 3)),
                          ("fact_update_stability", ev, it)):
        for fb in (False, True):
            b = M.branch(w)
            for study, day in [(True, c), (False, c), (False, c), (True, c), (False, c), (False, c + 1), (False, c + 1)]:
                p = g.uniform(0.3, 0.95, len(idx))
                y = g.random(len(idx)) < p
                getattr(M, fn)(b, idx, item, None if study else y, np.zeros(len(idx)) if study else p, day,
                               study=study, feedback=(fb and not study))
            out[f"{fn}_fb{int(fb)}"] = {a: getattr(b, a).tobytes() for a in ("stab", "rev_day", "last_seen")}
    return out


def main():
    pre = load_pre()
    ref = run(pre)
    set_earlier(W)  # the pass's other defaults back at their earlier values (checks/earlier_defaults.py)
    assert W.R401_SDF == 0
    assert run(W) == ref, "R401_SDF 0 differs from the pre-build code"
    for mode in (1, 2):
        W.R401_SDF = mode
        try:
            assert run(W) != ref, f"R401_SDF {mode} changed nothing: the comparison cannot fail"
        finally:
            W.R401_SDF = 0
    print("R401_SDF IDENTITY: PASS (off = pre-build bytes on both paths, both feedback sequences; modes 1, 2 differ)")


if __name__ == "__main__":
    main()
