"""
Why the iAFM fit (iafm.fit_iafm) moved beyond a relative 1e-9 on a CPU without AVX-512, and whether the fix holds
(traces/iafm_determinism.md states the rule for success, written before the check).

Reads no corpus and nothing unpublished. Reads the attempt logs the iAFM harness receives (`--dump` saves them; a
log is model output and stays in the working copy) and the stored flight-1 runs in out/.

    # 1. save the attempt log of one stored flight-1 run (the simulator unchanged; stops at the iAFM call, writes no out/)
    DUMP_TO=<dir>/f1occ-seed0.npz OVERRIDE="<the ov1rep line's OVERRIDE>" TAG=iafmdet OMP_NUM_THREADS=1 \
        python3 traces/iafm_determinism.py --dump --seed 0
    # 2. the harness keys from a saved log, with the fit as committed now, or the fit at OLD_COMMIT (before the fix)
    OMP_NUM_THREADS=1 [<AVX2 env>] python3 traces/iafm_determinism.py --stats <log.npz> --fit new|old --out <json>
    # 3. why: the old fit's stopping point, gradient error, objective noise and conditioning on one domain
    OMP_NUM_THREADS=1 python3 traces/iafm_determinism.py --diagnose <log.npz> --domain 0
    # 4. the rule: R1 (env agreement) and R2 (against the stored runs and the old between-machine spread)
    python3 traces/iafm_determinism.py --compare <dir with stats-*.json>
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

WM = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WM))
import iafm  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
OLD_COMMIT = layout.history('an earlier commit')  # iafm.py as the stored flight-1 and overlay-1 runs used it
ARMS = {"f1occ": "ov1rep", "base-f1": "ov1rep-base"}  # stored tag -> the rented re-run of it (I2)
FIELDS = ("domain", "comp", "learner", "correct", "help")


def old_module():
    src = subprocess.run(["git", "show", f"{OLD_COMMIT}:{layout.MODEL_REL}/iafm.py"], cwd=WM,
                         capture_output=True, text=True, check=True).stdout
    spec = importlib.util.spec_from_loader("iafm_old", loader=None)
    mod = importlib.util.module_from_spec(spec)
    mod.__file__ = str(WM / "iafm.py")
    exec(compile(src, "iafm_old.py", "exec"), mod.__dict__)
    return mod


def near(a, b):
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)):
        return a == b
    return abs(a - b) <= 1e-9 * max(abs(a), abs(b)) + 1e-12


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-300) if isinstance(a, float) else 0.0


def dump(seed: int):
    dest = os.environ["DUMP_TO"]

    def save(lg, **kw):
        np.savez_compressed(dest, **{f: np.asarray(lg[f]) for f in FIELDS})
        print("saved", dest, flush=True)
        raise SystemExit(0)

    iafm.stats_from_log = save
    os.chdir(WM)
    sys.argv = ["patterns.py", "--seed", str(seed)]
    import runpy
    runpy.run_path(str(WM / "patterns.py"), run_name="__main__")


def stats(log: str, which: str, out: str):
    mod = old_module() if which == "old" else iafm  # new: exact=True; off: the committed default (exact False)
    lg = dict(np.load(log))
    t0 = time.time()
    fits = []
    orig = mod.fit_iafm

    def rec(*a, **kw):
        r = orig(*a, **kw)
        fits.append({k: v for k, v in r.items()})
        return r

    mod.fit_iafm = rec
    st = mod.stats_from_log(lg, exact=True) if which == "new" else mod.stats_from_log(lg)
    env = {k: os.environ.get(k) for k in ("OPENBLAS_CORETYPE", "NPY_DISABLE_CPU_FEATURES", "OMP_NUM_THREADS")}
    Path(out).write_text(json.dumps({"log": log, "fit": which, "env": env, "seconds": round(time.time() - t0, 1),
                                     "stats": st, "fits": fits}, indent=1, default=float) + "\n")
    print(out, round(time.time() - t0, 1), "s")


def diagnose(log: str, domain: int):
    """The old fit on one domain: where L-BFGS-B stopped and why, the finite-difference gradient against the exact one,
    the objective's own noise, and the conditioning of the outer (covariance) and inner (mode) problems."""
    from scipy.optimize import minimize
    old = old_module()
    rows = iafm.prepare(dict(np.load(log)), domain)
    captured = {}

    real_min = minimize

    def spy(fun, x0, **kw):  # the old fit's own objective and result, captured
        r = real_min(fun, x0, **kw)
        captured.update(fun=fun, res=r)
        return r

    import scipy.optimize as so
    so.minimize = spy
    try:
        t0 = time.time()
        fo = old.fit_iafm(*rows)
        t_old = time.time() - t0
    finally:
        so.minimize = real_min
    res, f_old = captured["res"], captured["fun"]
    out = {"domain": domain, "n_obs": fo["n_obs"], "n_learners": fo["n_learners"], "n_kc": fo["n_kc"],
           "old": {"message": str(res.message), "nit": int(res.nit), "nfev": int(res.nfev), "x": res.x.tolist(),
                   "fun": float(res.fun), "seconds": round(t_old, 1),
                   "estimates": {k: fo[k] for k in ("theta", "delta", "sd_theta_i", "sd_delta_i")}}}
    # the exact gradient at the old stopping point (the new code's objective is the same function of x)
    t0 = time.time()
    real_opt = iafm._exact_optimum

    def spy_opt(nl, x0, bounds, mz):  # the objective in fit_iafm's log-Cholesky x, and the exact optimum
        r = real_opt(nl, x0, bounds, mz)
        captured.update(fun=nl, res=r)
        return r

    iafm._exact_optimum = spy_opt
    try:
        fn = iafm.fit_iafm(*rows, exact=True)
    finally:
        iafm._exact_optimum = real_opt
    t_new = time.time() - t0
    f_new = captured["fun"]
    fx, g_exact = f_new(np.asarray(res.x))
    # objective noise: the same x from two different warm starts (the inner mode carries state between calls)
    f_again = f_new(np.asarray(res.x) + 1e-3)[0], f_new(np.asarray(res.x))[0]
    g_fd = np.zeros(6)
    for j in range(6):  # scipy's 2-point rule with eps 1e-5, as the old fit used
        xp = np.asarray(res.x).copy()
        xp[j] += 1e-5
        g_fd[j] = (f_new(xp, grad=False) - fx) / 1e-5
    g_c = np.zeros(6)
    for j in range(6):  # central differences, to check the exact gradient itself
        xp, xm = np.asarray(res.x).copy(), np.asarray(res.x).copy()
        xp[j] += 1e-4
        xm[j] -= 1e-4
        g_c[j] = (f_new(xp, grad=False) - f_new(xm, grad=False)) / 2e-4
    # outer Hessian at the new optimum, central differences of the exact gradient
    xs = captured["res"].x
    Hx = np.zeros((6, 6))
    for j in range(6):
        xp, xm = xs.copy(), xs.copy()
        xp[j] += 1e-4
        xm[j] -= 1e-4
        Hx[:, j] = (f_new(xp)[1] - f_new(xm)[1]) / 2e-4
    Hx = 0.5 * (Hx + Hx.T)
    ev = np.linalg.eigvalsh(Hx)
    Dg = np.array([0, 2, 3, 5])
    J = np.ones(6)
    J[Dg] = np.exp(xs[Dg])  # dl/dx on the diagonal entries
    gs_ = f_new(xs)[1]
    Hy = (Hx - np.diag(np.where(np.isin(np.arange(6), Dg), gs_, 0.0))) / np.outer(J, J)  # d2 f / dl2 = (f_xx - f_x) / l^2
    at_bound = np.isclose(xs, np.log(1e-4)) & np.isin(np.arange(6), Dg)
    fr = ~at_bound
    evy = np.linalg.eigvalsh(0.5 * (Hy + Hy.T)[np.ix_(fr, fr)])
    out.update({
        "new": {"seconds": round(t_new, 1), "x": xs.tolist(), "fun": float(captured["res"].fun),
                "message": str(captured["res"].message),
                "estimates": {k: fn[k] for k in ("theta", "delta", "sd_theta_i", "sd_delta_i")}},
        "objective_at_old_x": float(fx), "objective_repeat_spread": float(abs(f_again[1] - fx)),
        "exact_gradient_at_old_x": g_exact.tolist(), "fd_gradient_eps1e-5_at_old_x": g_fd.tolist(),
        "central_fd_gradient_at_old_x": g_c.tolist(),
        "old_gradient_error": (g_fd - g_exact).tolist(),
        "exact_vs_central_max_abs": float(np.abs(g_c - g_exact).max()),
        "outer_hessian_eigenvalues": ev.tolist(), "outer_condition": float(ev.max() / ev.min()) if ev.min() > 0 else None,
        "outer_hessian_diag": np.diag(Hx).tolist(),
        "at_lower_bound": at_bound.tolist(),
        "cholesky_scale_hessian_eigenvalues_free": evy.tolist(),
        "cholesky_scale_condition_free": float(evy.max() / evy.min()) if evy.min() > 0 else None,
        "old_minus_new_x": (np.asarray(res.x) - xs).tolist(),
        "predicted_x_error_from_gradient_error": np.linalg.solve(Hx, g_fd - g_exact).tolist(),
        "parameters": ["log sd theta_i", "chol(theta_i, delta_i)", "log chol delta_i", "log sd beta_k",
                       "chol(beta_k, gamma_k)", "log chol gamma_k"]})
    print(json.dumps(out, indent=1))


def compare(d: str):
    D = Path(d)
    S = {}
    for f in sorted(D.glob("stats-*.json")):  # stats-<arm>-seed<s>-<fit>-<env>.json
        arm, seed, fit, env = f.stem[len("stats-"):].rsplit("-", 3)
        S[(arm, int(seed[4:]), fit, env)] = json.loads(f.read_text())["stats"]
    import consolidate as C
    lines, ok_r1, ok_r2 = [], {}, True
    for fit in ("old", "new"):
        bad, seen = [], 0
        for (arm, s, ft, env), st in S.items():
            if ft != fit or env == "native":
                continue
            ref = S.get((arm, s, fit, "native"))
            if ref is None:
                continue
            diff = [k for k in ref if not near(ref[k], st.get(k))]
            mx = max(((rel(ref[k], st.get(k)), k) for k in ref), default=(0, ""))
            lines.append(f"R1 {fit} {arm} seed {s} native vs {env}: {len(diff)} of {len(ref)} keys differ; "
                         f"largest rel {mx[0]:.2e} ({mx[1]})")
            bad += diff
            seen += 1
        ok_r1[fit] = None if not seen else not bad
    for (arm, s, ft, env), st in sorted(S.items()):
        if env != "native":
            continue
        stored = json.loads(C.out_path(arm, s).read_text())["stats"]
        rented = json.loads(C.out_path(ARMS[arm], s).read_text())["stats"]
        ks = [k for k in stored if k.startswith("IAFM") and isinstance(stored[k], float)]
        same = all(near(stored[k], st[k]) for k in ks)
        lines.append(f"{ft} fit, native, {arm} seed {s} vs stored: " + ("identical to 1e-9" if same else "differs"))
        if ft != "new":
            continue
        for k in ks:
            spread = abs(stored[k] - rented[k])
            dv = abs(st[k] - stored[k])
            flag = ""
            if k in ("IAFM_theta", "IAFM_delta") and dv > spread:
                flag, ok_r2 = "  STOP: beyond the old between-machine spread", False
            lines.append(f"   {k:26s} new {st[k]: .10f} stored {stored[k]: .10f} |new-stored| {dv:.2e} "
                         f"(old spread {spread:.2e}, ratio {dv / spread if spread else float('inf'):.2f}){flag}")
    word = lambda v: "not run" if v is None else ("PASS" if v else "FAIL")
    lines.append(f"R1 old fit: {word(ok_r1.get('old'))} (must fail: the check can see the fragility)")
    lines.append(f"R1 new fit: {word(ok_r1.get('new'))}")
    lines.append(f"R2 stop rule (C1 theta, C2 delta within the old spread): {'not fired' if ok_r2 else 'FIRED'}")
    print("\n".join(lines))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--stats")
    ap.add_argument("--fit", choices=("new", "old", "off"), default="new")
    ap.add_argument("--out")
    ap.add_argument("--diagnose")
    ap.add_argument("--domain", type=int, default=0)
    ap.add_argument("--compare")
    a = ap.parse_args(argv)
    if a.dump:
        dump(a.seed)
    elif a.stats:
        stats(a.stats, a.fit, a.out)
    elif a.diagnose:
        diagnose(a.diagnose, a.domain)
    elif a.compare:
        compare(a.compare)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
