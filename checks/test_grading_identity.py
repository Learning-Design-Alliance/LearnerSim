"""Row 424's switches at their defaults are byte-identical to the code before them.

  E3     e3_core.step at the defaults (GRADE_EPS0 0, GRADE_EPS1 0, GRADE_VAR 0), and after set_grading() with no
         arguments, gives the same bytes as the pre-build e3_core.step (git show of the commit before the one that added
         GRADE_VAR; HEAD until it is first committed), on 200,000 random rows, both steps (moment matching and Laplace),
         binary answers. Fractional answers are compared on the moment-matching step only (the pre-build Laplace step
         reads y == 1, so a fraction is not an input it was written for).
  OBS    grading.grade_log at SCHEME "off" returns the same dict object, and the caller's stream is not drawn from.
Sanity legs: a non-default weight changes the step; the variance weight never raises the information (sign); the
channel at eps0 = eps1 = e equals the pre-build step with c, d mapped by hand; bad settings raise ValueError.
    python3 checks/test_grading_identity.py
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
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import e3_core as G  # noqa: E402
import grading  # noqa: E402


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "GRADE_VAR = 0.0", "--format=%H", "--", "model/e3_core.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/e3_core.py"], cwd=ROOT, text=True)
    assert "GRADE_VAR" not in src, "the pre-build reference already has the switch"
    tmp = MODEL / "_e3_core_pre_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("e3_core_pre", tmp)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def inputs(seed=0, n=200_000, frac=False):
    r = np.random.default_rng(seed)
    a = np.exp(r.normal(0, 0.5, n))
    b = r.normal(0, 1, n)
    c = r.choice([0.0, 0.02, 0.25], n)
    d = r.choice([0.9, 0.97, 1.0], n)
    S = r.normal(0, 1.5, n)
    v = np.abs(r.normal(0.5, 0.4, n))
    y = r.random(n) if frac else (r.random(n) < 0.6).astype(float)
    return a, b, c, d, S, v, y


def same(x, y):
    return all(np.asarray(p).tobytes() == np.asarray(q).tobytes() for p, q in zip(x, y))


def main():
    pre = load_pre()
    fails = []
    for adf in (True, False):
        X = inputs(1)
        if not same(G.step(*X, adf), pre.step(*X, adf)):
            fails.append(f"E3 step adf={adf} binary differs at defaults")
        G.set_grading()
        if not same(G.step(*X, adf), pre.step(*X, adf)):
            fails.append(f"E3 step adf={adf} binary differs after set_grading()")
    Xf = inputs(2, frac=True)
    if not same(G.step(*Xf, True), pre.step(*Xf, True)):
        fails.append("E3 step adf=True fractional differs at defaults")

    log = {"correct": np.array([1, 0, 1], bool), "item": np.array([3, 4, 5])}
    rng = np.random.default_rng(7)
    st = repr(rng.bit_generator.state)
    if grading.grade_log(log, rng) is not log or repr(rng.bit_generator.state) != st:
        fails.append("OBS grade_log at SCHEME off is not the identity (object or stream)")

    # sanity: non-default moves; the variance weight lowers J; the channel equals mapped c, d
    X = inputs(3)
    J0 = G.step(*X, True)[1]
    G.set_grading(var=0.05)
    J1 = G.step(*X, True)[1]
    if np.array_equal(J0, J1) or not np.all(J1 <= J0 * (1 + 1e-9)):
        fails.append("GRADE_VAR does not lower the information everywhere")
    G.set_grading(eps0=0.1, eps1=0.1)
    a, b, c, d, S, v, y = X
    ref = pre.step(a, b, 0.1 + 0.8 * c, 0.1 + 0.8 * d, S, v, y, True)
    got = G.step(*X, True)
    if not all(np.allclose(p, q, rtol=1e-12, atol=1e-15) for p, q in zip(ref, got)):
        fails.append("the channel is not the pre-build step at mapped c, d")
    G.set_grading()
    for bad in ({"eps0": 0.6}, {"var": -1.0}):
        try:
            G.set_grading(**bad)
            fails.append(f"set_grading accepted {bad}")
        except ValueError:
            pass
    G.set_grading()
    grading.SCHEME = "nonsense"
    try:
        grading.grade_log(log, rng)
        fails.append("grade_log accepted an unknown scheme")
    except ValueError:
        pass
    grading.SCHEME = "off"
    if fails:
        print("FAIL:\n  " + "\n  ".join(fails))
        return 1
    print("PASS: row 424 switches byte-identical at defaults; sanity legs pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
