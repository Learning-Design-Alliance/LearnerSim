"""Row 427's switches at their defaults are byte-identical to the code before them.

  E3     e3_core.step at the defaults (GRADE_LIK "off"), and after set_grading_lik() with no arguments, gives the same
         bytes as the pre-build e3_core.step (git show of the commit before the one that added GRADE_LIK; HEAD until it
         is first committed) on 200,000 random rows, both steps, binary answers, and fractional answers on the
         moment-matching step.
  OBS    grading.grade (the anchored mode, row 424) gives the same bytes as the pre-build grading.grade for the binary,
         categorical and partial schemes on the same stream; grade_log at SCHEME "off" is the identity and draws nothing.
Sanity legs: the binary likelihood's quadrature step with no noise gives the posterior mean of a brute-force grid
(6,001 points) within 1e-3 on 300 rows (today's closed-form step approximates the same posterior and is not the
reference: it clips in the tails); row 424's weight and a scheme likelihood cannot both be set; unknown schemes raise.
    python3 checks/test_grading_lik_identity.py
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


def load_pre(path, token, name):
    add = subprocess.check_output(["git", "log", "-S", token, "--format=%H", "--", f"model/{path}"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/{path}"], cwd=ROOT, text=True)
    assert token not in src, f"the pre-build {path} already has {token}"
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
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
    pre = load_pre("e3_core.py", 'GRADE_LIK = "off"', "e3_core_pre427")
    gpre = load_pre("grading.py", 'GRADE_MODEL = "anchored"', "grading_pre427")
    fails = []
    for adf in (True, False):
        X = inputs(1)
        if not same(G.step(*X, adf), pre.step(*X, adf)):
            fails.append(f"E3 step adf={adf} differs at defaults")
        G.set_grading_lik()
        if not same(G.step(*X, adf), pre.step(*X, adf)):
            fails.append(f"E3 step adf={adf} differs after set_grading_lik()")
    Xf = inputs(2, frac=True)
    if not same(G.step(*Xf, True), pre.step(*Xf, True)):
        fails.append("E3 step fractional differs at defaults")

    r0 = np.random.default_rng(5)
    y = r0.random(5000) < 0.6
    eta = r0.standard_normal(5000)
    for scheme in ("binary", "categorical", "partial"):
        for mod in (grading, gpre):
            mod.GRADER_REL, mod.ASSESS_REL = 0.8, 0.9
        a = grading.grade(y, np.random.default_rng(9), eta=eta, scheme=scheme)[0]
        b = gpre.grade(y, np.random.default_rng(9), eta=eta, scheme=scheme)[0]
        if a.tobytes() != b.tobytes():
            fails.append(f"OBS anchored grade differs from pre-build ({scheme})")
    for mod in (grading, gpre):
        mod.GRADER_REL, mod.ASSESS_REL = 1.0, 1.0
    log = {"correct": np.array([1, 0, 1], bool)}
    rng = np.random.default_rng(7)
    st = repr(rng.bit_generator.state)
    if grading.grade_log(log, rng) is not log or repr(rng.bit_generator.state) != st:
        fails.append("OBS grade_log at SCHEME off is not the identity")

    # the binary likelihood with no noise against a brute-force posterior on a fine grid (300 rows)
    a_, b_, c_, d_, S_, v_, y_ = inputs(3, n=300)
    c_, d_ = np.zeros_like(c_), np.ones_like(d_)
    G.set_grading_lik("binary")
    g1, J1 = G.step(a_, b_, c_, d_, S_, v_, y_, True)
    G.set_grading_lik()
    m1 = S_ + g1 / (1 / v_ + J1)
    grid = np.linspace(-15, 15, 6001)
    mb = np.empty(len(S_))
    for i in range(len(S_)):
        P = 1 / (1 + np.exp(-a_[i] * (grid - b_[i])))
        w = np.exp(-0.5 * (grid - S_[i]) ** 2 / v_[i]) * (P if y_[i] else 1 - P)
        mb[i] = (w * grid).sum() / w.sum()
    dm = float(np.abs(m1 - mb).max())
    if dm > 1e-3:
        fails.append(f"binary likelihood at no noise vs brute force: max |dm| {dm:.5f}")
    G.set_grading(eps0=0.1)
    try:
        G.set_grading_lik("binary")
        fails.append("both weights could be set")
    except ValueError:
        pass
    G.set_grading()
    try:
        G.set_grading_lik("nonsense")
        fails.append("unknown scheme accepted")
    except ValueError:
        pass
    G.set_grading_lik()
    if fails:
        print("FAIL:\n  " + "\n  ".join(fails))
        return 1
    print("PASS: row 427 switches byte-identical at defaults; sanity legs pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
