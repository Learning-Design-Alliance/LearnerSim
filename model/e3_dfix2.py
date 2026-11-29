"""E3 d-grid fix trial 2 (next step; 11 Nov 2026): two variants of E3, each run WITH g2 (the adopted gap-pass
fix of the first trial), judged alone and together on the G6 version-2 worlds (A12.2 (d)-(e), clauses exactly as
drafted) of spent half A, bridge06 and assist17, and (for what passes) on the recovery worlds:

  d3  E3's slip asymptote d profiled on items with 30 or more calibration rows only, then applied to every item;
  h1  E3's gap-term dose allowed to fit no forgetting in a null world (its nine increments unbounded).

Prior, variants, pass rules, order and stops, committed alone before any run: out/ledger/prior-e3-dfix2.json.
Write-up: out/audit/e3-dfix2-trial-2026-11-11.md; aggregates: out/audit/e3-dfix2-trial-2026-11-11.json.

The variants (each wraps the pinned code in this process only; no pinned file is edited; with every variant off the
fit is preflight2.run_e3 unchanged; every variant label below runs with g2 on and skip_rivals, as e3_dfix.py's):
  d3  estimator._profile_cd wrapped: the pinned joint (c, d) profile runs unchanged on all the group's rows and gives c;
      d is then re-profiled at that c over the registered GRID_D (d > c; pinned log likelihood, clipping and tie
      order) on the group's rows whose item has >= 30 rows among the calibration call's stage 1-2 rows (calibrate's
      own `at`: Att(ob.single()) when composites exist). Fewer than 200 such rows: the registered (c, d). The item
      row counts come from a wrapper on estimator.calibrate that builds `at` exactly as calibrate does. Report only:
      the d the rule picks at thresholds 20 and 50, and the continuous optimum on the frequent rows.
  h1  estimator.fit_gap replaced by a copy (`fit_gap_copy`) with all 10 parameters unbounded (pinned: the 9 dose
      increments bounded at >= 0); objective, gradient, prior, start and options unchanged; g2's refit with the same
      free bounds. With bounds at 0 the copy is checked bitwise equal to the pinned function (`gapcheck`).
  Labels: d3, h1, d3h1 (both). "none" = everything off (identity check only). "reg" = the registered E3 with g2: its
  fits are the committed G6/screen fits, and its world statistics the first trial's g2 world records.
  Reuse (prior, d3 reuse): a d3h1 fold whose d3 profile equals the registered one in every call is h1's fit of that
  fold (same inputs, same code), and d3's fit of it is the registered fit. One matched fold is also fitted as h1
  directly and compared byte for byte (`reusecheck`).

Modes (positional):
  gapcheck                         the fit_gap copy with bounds at 0 against the pinned fit_gap, bitwise
  id                               identity: assist17 plain null-a f0, everything off + skip_rivals, vs the cached fit
  fit CORPUS FAM NAME FOLD VAR     one fit -> <scratch>/dfix2/<corpus>/<var>/<fam>-<name>-f<fold>.{json,npz}
  pool JOBFILE WORKERS             a dynamic queue of 'CORPUS FAM NAME FOLD VAR' lines (or '!MODE ARGS'); a world is
                                   scored for each variant as soon as its 5 folds can be read
  scoreworld CORPUS VAR FAM NAME   per-world statistics (all rows and U) -> .../world-<fam>-<name>.json
  score CORPUS VAR                 A12.2 (e) clauses over the 30 judged worlds (partial while incomplete)
  reusecheck CORPUS FAM NAME FOLD  h1 fitted directly on a matched d3h1 fold, compared byte for byte
  report                           aggregates -> out/audit/e3-dfix2-trial-2026-11-11.json

DATA: spent algebra0607 half A (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution) through the
re-flight's half-A cache; spent bridge06 (`kddcup2010-bridge06`, DataShop terms) through flight 1's cache; spent
ASSISTments 2017 (`assistments-2017`, analysis only) through flight 2's assist17 cache: each bound through
diag/g6_v2_screen.setup and flight2.g6_cache (its refusals apply: nothing under half B's folder). Only planted outcomes
are fitted and read; the real outcome column is never read. Per-row predictions stay in <scratch>/dfix2 and are
deleted once every variant reading them is scored; out/ gets aggregates only. Nice 19, one thread per process, at
most 2 processes. No new environment variable.
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import e3_dfix as D  # noqa: E402  (nice 19, one thread; the first trial's worlds, cached paths, g2, scorer pieces)

import numpy as np  # noqa: E402

GV = D.GV
SP = D.SP
WORK = SP / "dfix2"
DATE = "2026-11-11"
OUTJ = HERE / "out" / "audit" / f"e3-dfix2-trial-{DATE}.json"
FOLDS = range(5)
THRESH, SENS, MIN_FREQ_ROWS = 30, (20, 50), 200
VARIANTS = ("none", "d3", "h1", "d3h1")
STATE: dict = {}


# ---------------------------------------------------------------- the variants
def fit_gap_copy(ES, free):
    """estimator.fit_gap's body (pinned), with the dose increments' bounds at 0 (free False: the pinned problem) or
    unbounded (free True: h1); g2's ABNORMAL refit from theta0 at ftol 1e-10 with the same bounds; every pass's theta
    recorded in STATE['gap']."""
    from scipy.optimize import minimize

    def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0):
        sel = np.flatnonzero(np.asarray(w, bool) & (B.any(1)))
        ai, bi, ci, di = a[it[sel]], b[it[sel]], c[it[sel]], d[it[sel]]
        kk = ai / np.sqrt(1 + math.pi * ai * ai * np.maximum(v[sel], 0) / 8)
        z0 = m[sel] + beta * x[sel] - bi
        Bs, ys = B[sel], y[sel]

        def f(th):
            L = ES.sigmoid(kk * (z0 - Bs @ th))
            P = np.clip(ci + (di - ci) * L, 1e-9, 1 - 1e-9)
            nll = -float(np.sum(ys * np.log(P) + (1 - ys) * np.log(1 - P))) + 0.5 * float(th @ th) / ES.GAP_PRIOR_SD ** 2
            dP = (di - ci) * L * (1 - L) * kk
            r = (ys / P - (1 - ys) / (1 - P)) * dP
            return nll, Bs.T @ r + th / ES.GAP_PRIOR_SD ** 2
        bounds = [(None, None)] + [((None, None) if free else (0.0, None))] * (B.shape[1] - 1)
        r = minimize(f, np.asarray(theta0, float), jac=True, method="L-BFGS-B", bounds=bounds,
                     options={"maxiter": 1000, "gtol": 1e-5, "ftol": 1e-14})
        g0 = np.abs(f(np.asarray(theta0, float))[1]).max()
        info = {"converged": bool(r.success), "nit": int(r.nit), "nll": float(r.fun), "rows": int(len(sel)),
                "grad0_max": float(g0), "message": str(r.message)}
        th = r.x
        if STATE.get("g2", True) and not info["converged"] and "ABNORMAL" in info["message"]:
            r2 = minimize(f, np.asarray(theta0, float), jac=True, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 1000, "gtol": 1e-5, "ftol": D.G2_FTOL})
            info = {**info, "converged": bool(r2.success), "nit": int(r2.nit), "nll": float(r2.fun),
                    "message": str(r2.message), "g2": {"abnormal": {"nit": int(r.nit), "nll": float(r.fun)},
                                                       "dtheta_vs_abnormal_max": float(np.abs(r2.x - r.x).max())}}
            th = r2.x
        STATE.setdefault("gap", []).append({**{k: info.get(k) for k in ("converged", "nit", "nll", "message", "g2")},
                                            "theta": [float(t) for t in th]})
        return th, info
    return fit_gap


def _d_at(eta_L, y, sel, c, grid_d):
    """The pinned profile's d at fixed c on rows `sel` (same log likelihood, clipping and tie order)."""
    best, arg = -np.inf, None
    for d in grid_d:
        if d <= c:
            continue
        P = np.clip(c + (d - c) * eta_L, 1e-9, 1 - 1e-9)
        ll = float((y * np.log(P) + (1 - y) * np.log(1 - P))[sel].sum())
        if ll > best:
            best, arg = ll, d
    return arg


def install(var):
    """Patch estimator in this process for `var` (none | d3 | h1 | d3h1); returns a restore function."""
    import estimator as ES
    restore_d = D.install(None)                 # skip_rivals stubs only (fit_bkt, fit_elo_c)
    saved = []

    def patch(name, new):
        saved.append((name, getattr(ES, name)))
        setattr(ES, name, new)
    STATE.update(calls=[], gap=[], it=None, g2=var != "none")
    if var == "none":
        def restore0():
            restore_d()
        return restore0
    orig_cal, orig_profile = ES.calibrate, ES._profile_cd

    def calibrate(ob, *a, **kw):
        at_all = ES.Att(ob)
        at = ES.Att(ob.single()) if (at_all.nS > 1).any() else at_all
        STATE["it"] = np.asarray(at.i).copy()
        del at_all, at
        return orig_cal(ob, *a, **kw)
    patch("calibrate", calibrate)
    if "d3" in var:
        def profile(eta, y, grp_rows, grid_c, grid_d):
            old = orig_profile(eta, y, grp_rows, grid_c, grid_d)
            g = np.asarray(grp_rows, bool)
            if not g.any():
                return old
            it = STATE["it"]
            assert it is not None and len(it) == len(eta) == len(y), (None if it is None else len(it), len(eta))
            n_i = np.bincount(it)
            L = ES.sigmoid(eta)
            c = old[0]
            rec = {"rows": int(g.sum()), "old": [float(old[0]), float(old[1])]}

            def pick(thr):
                sel = g & (n_i[it] >= thr)
                return (None if sel.sum() < MIN_FREQ_ROWS else _d_at(L, y, sel, c, grid_d)), int(sel.sum())
            d_new, rec["freq_rows"] = pick(THRESH)
            new = old if (d_new is None or d_new == old[1]) else (c, d_new)
            rec["new"] = [float(new[0]), float(new[1])]
            rec["fallback"] = d_new is None
            rec["sensitivity"] = {str(t): pick(t)[0] for t in SENS}
            try:                                                     # report only
                sel = g & (n_i[it] >= THRESH)
                rec["cont_d_freq"] = D._cont_d(L[sel], y[sel], c, 0.80, 1.00)[0] if sel.sum() >= 50 else None
            except Exception as e:  # noqa: BLE001
                rec["cont_d_freq"] = repr(e)
            STATE["calls"].append(rec)
            return new
        patch("_profile_cd", profile)
    if "h1" in var:
        patch("fit_gap", fit_gap_copy(ES, free=True))
    else:
        g2 = D._fit_gap_g2(ES)

        def fit_gap(*a):
            n0 = len(D.STATE["gap"])
            th, info = g2(*a)
            STATE["gap"].append({**D.STATE["gap"][n0], "theta": [float(t) for t in th]})
            return th, info
        patch("fit_gap", fit_gap)

    def restore():
        for name, f in reversed(saved):
            setattr(ES, name, f)
        restore_d()
    return restore


# ---------------------------------------------------------------- fits
def vdir(corpus, var):
    return WORK / corpus / var


def seed_of(name):
    return dict((n, s) for f, n, s in D.world_list())[name]


def rec_path(corpus, var, fam, name, fold):
    return vdir(corpus, var) / f"{fam}-{name}-f{int(fold)}.json"


def matched(corpus, fam, name, fold):
    """The d3h1 record of this fold says d3's profile equalled the registered one in every call (None: not fitted)."""
    p = rec_path(corpus, "d3h1", fam, name, fold)
    if not p.exists():
        return None
    r = json.loads(p.read_text())
    return bool(r.get("profile_matched"))


def fit(corpus, fam, name, fold, var, force=False, tag=None):
    C = D.bind(corpus)
    fold = int(fold)
    out_var = tag or var
    stem = vdir(corpus, out_var) / f"{fam}-{name}-f{fold}"
    if stem.with_suffix(".json").exists():
        print("present", stem)
        return 0
    stem.parent.mkdir(parents=True, exist_ok=True)
    if not force and var in ("h1", "d3"):
        mt = matched(corpus, fam, name, fold)
        if mt:                                           # prior: reuse (h1 <- d3h1's fit; d3 <- the registered fit)
            rec = {"corpus": corpus, "world": [fam, name], "fold": fold, "var": var,
                   "via": "d3h1" if var == "h1" else "reg"}
            stem.with_suffix(".json").write_text(json.dumps(rec))
            print(json.dumps(rec))
            return 0
    seed = seed_of(name)
    df, PF, F2 = C["df"], C["PF"], C["F2"]
    y, pt = D.planted(fam, name, seed)
    te = np.isin(C["users"], C["folds"][fold])
    code0 = F2.code_hashes()
    t0 = time.time()
    restore = install(var)
    try:
        out, fitted, integ = PF.run_e3(df, y, te, F2.GAP_FORM, arms=False, variant="cur")
    finally:
        restore()
    rec = {"corpus": corpus, "world": [fam, name], "seed": seed, "fold": fold, "var": var, "tag": tag,
           "seconds": round(time.time() - t0), "world_sha256": GV.world_sha(y, pt),
           "code_sha256": code0, "code_sha256_end": F2.code_hashes(), "profile_calls": STATE.get("calls", []),
           "gap_passes": STATE.get("gap", []),
           "maxrss_mb": round(__import__("resource").getrusage(__import__("resource").RUSAGE_SELF).ru_maxrss / 1024)}
    rec.update({k: integ.get(k) for k in ("clipped_share", "valid", "gap_converged", "gap_iterations", "all_finite",
                                          "error", "n_test_rows")})
    calls = [c for c in rec["profile_calls"] if c["rows"] > 0]
    rec["profile_matched"] = bool(calls) and all(c["old"] == c["new"] for c in calls) if "d3" in var else None
    gf = fitted.get("gap_fit") or {}
    rec["gap_theta"] = gf.get("theta")
    if out is not None:
        assert np.array_equal(out["rows"], np.flatnonzero(te))
        np.savez_compressed(stem.with_suffix(".npz"), E3=out["E3"])
    stem.with_suffix(".json").write_text(json.dumps(rec, default=float))
    print(json.dumps({k: rec.get(k) for k in ("world", "fold", "var", "seconds", "clipped_share", "valid",
                                              "gap_converged", "profile_matched")}
                     | {"cd": [(c["old"], c["new"]) for c in calls]}, default=float), flush=True)
    return 0


def gapcheck():
    """fit_gap_copy(free=False) against the pinned estimator.fit_gap on a synthetic problem shaped like a calibration
    call (rows with returns at many gaps, MC and CR asymptotes), bitwise on theta and on every info field."""
    import estimator as ES
    rng = np.random.default_rng(20261111)
    n, I = 20000, 300
    it = rng.integers(0, I, n)
    a, b = rng.lognormal(0, .3, I), rng.normal(0, 1, I)
    c, d = np.where(rng.random(I) < .3, .2, 0.0), np.full(I, .97)
    m, v, x = rng.normal(0, 1, n), rng.uniform(0, .5, n), rng.poisson(3, n).astype(float)
    gap = np.where(rng.random(n) < .3, np.nan, np.exp(rng.uniform(np.log(1 / 48), np.log(400), n)))
    B = ES.gap_basis(gap)
    h_true = B @ np.r_[-0.05, 0, 0, .05, .05, .05, .1, .1, .05, 0]
    L = ES.sigmoid(a[it] * (m + .1 * x - h_true - b[it]))
    y = (rng.random(n) < c[it] + (d[it] - c[it]) * L).astype(float)
    w = rng.random(n) < .9
    res = {}
    for nm, th0 in (("zero_start", np.zeros(ES.GAP_NP)), ("warm_start", np.r_[0.1, np.full(ES.GAP_NP - 1, .02)])):
        t1, i1 = ES.fit_gap(m, v, x, it, y, w, a, b, c, d, .1, B, th0)
        STATE.update(gap=[], g2=True)
        t2, i2 = fit_gap_copy(ES, free=False)(m, v, x, it, y, w, a, b, c, d, .1, B, th0)
        STATE.update(gap=[])
        t3, i3 = fit_gap_copy(ES, free=True)(m, v, x, it, y, w, a, b, c, d, .1, B, th0)
        res[nm] = {"theta_bitwise": t1.tobytes() == t2.tobytes(), "info_equal": i1 == i2, "pinned": i1,
                   "pinned_theta": t1.tolist(), "free_theta": t3.tolist(), "free_info": i3}
    res["pass"] = all(r["theta_bitwise"] and r["info_equal"] for r in res.values() if isinstance(r, dict))
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "gapcheck.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps({k: (v if not isinstance(v, dict) else {kk: v[kk] for kk in ("theta_bitwise", "info_equal")})
                      for k, v in res.items()}))
    return 0 if res["pass"] else 3


def identity():
    """Everything off + skip_rivals through this module, against the cached G6 fit (assist17 plain null-a f0)."""
    corpus, fam, name, fold = "assist17", "plain", "null-a", 0
    fit(corpus, fam, name, fold, "none")
    a = np.load(vdir(corpus, "none") / f"{fam}-{name}-f{fold}.npz")
    bz, bj = D.cached_paths(corpus, fam, name, fold)
    b = np.load(bz)
    rec = json.loads(rec_path(corpus, "none", fam, name, fold).read_text())
    brec = json.loads(bj.read_text())
    C = GV.setup(corpus)
    te = np.isin(C["users"], C["folds"][fold])
    res = {"job": f"{corpus}:{fam}:{name}:f{fold}", "baseline": str(bz),
           "rows_equal": bool(np.array_equal(np.flatnonzero(te), b["rows"])),
           "E3_bytes_equal": bool(a["E3"].dtype == b["E3"].dtype and a["E3"].tobytes() == b["E3"].tobytes()),
           "clipped_equal": rec["clipped_share"] == brec["clipped_share"],
           "gap_converged_equal": rec["gap_converged"] == brec.get("gap_converged")}
    res["identical"] = all(res[k] for k in ("rows_equal", "E3_bytes_equal", "clipped_equal", "gap_converged_equal"))
    (WORK / "identity.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0 if res["identical"] else 3


def reusecheck(corpus, fam, name, fold):
    """h1 fitted directly on a fold whose d3h1 profile matched, against d3h1's fit, byte for byte."""
    assert matched(corpus, fam, name, fold), "not a matched fold"
    fit(corpus, fam, name, fold, "h1", force=True, tag="h1check")
    a = np.load(vdir(corpus, "h1check") / f"{fam}-{name}-f{int(fold)}.npz")["E3"]
    b = np.load(vdir(corpus, "d3h1") / f"{fam}-{name}-f{int(fold)}.npz")["E3"]
    ra = json.loads(rec_path(corpus, "h1check", fam, name, fold).read_text())
    rb = json.loads(rec_path(corpus, "d3h1", fam, name, fold).read_text())
    res = {"job": f"{corpus}:{fam}:{name}:f{fold}", "E3_bytes_equal": a.tobytes() == b.tobytes(),
           "max_abs": float(np.abs(a - b).max()), "clipped_equal": ra["clipped_share"] == rb["clipped_share"],
           "gap_theta_equal": ra.get("gap_theta") == rb.get("gap_theta")}
    res["identical"] = bool(res["E3_bytes_equal"] and res["clipped_equal"] and res["gap_theta_equal"])
    (WORK / f"reusecheck-{corpus}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0 if res["identical"] else 3


# ---------------------------------------------------------------- reading a fold, scoring
def fold_pred(corpus, var, fam, name, fold):
    """(E3 on the fold's test rows or None, record or None). None record: not available yet."""
    bz, bj = D.cached_paths(corpus, fam, name, fold)
    if var == "reg":
        brec = json.loads(bj.read_text())
        if not all(brec.get("gap_converged") or [False]):     # g2's refit (first trial) is needed
            g = D.vdir(corpus, "g2") / f"{fam}-{name}-f{fold}"
            if g.with_suffix(".npz").exists():
                return np.load(g.with_suffix(".npz"))["E3"], {**json.loads(g.with_suffix(".json").read_text()),
                                                              "source": "g2 (first trial)"}
            g = vdir(corpus, "reg") / f"{fam}-{name}-f{fold}"
            if g.with_suffix(".npz").exists():
                return np.load(g.with_suffix(".npz"))["E3"], {**json.loads(g.with_suffix(".json").read_text()),
                                                              "source": "g2 (refit here)"}
            return None, None
        return np.load(bz)["E3"], {**brec, "source": "registered"}
    jp = rec_path(corpus, var, fam, name, fold)
    if not jp.exists():
        if var in ("h1", "d3") and matched(corpus, fam, name, fold):
            return fold_pred(corpus, "d3h1" if var == "h1" else "reg", fam, name, fold)
        return None, None
    rec = json.loads(jp.read_text())
    if rec.get("via"):
        e, r = fold_pred(corpus, rec["via"], fam, name, fold)
        return e, (None if r is None else {**r, "source": f"via {rec['via']}"})
    z = jp.with_suffix(".npz")
    if not z.exists():
        return None, {**rec, "source": "variant (no prediction)"}
    return np.load(z)["E3"], {**rec, "source": "variant"}


def judged_worlds():
    return [(f, n, s) for f, n, s in D.world_list() if f in GV.JUDGED]


def scoreworld(corpus, var, fam, name):
    C = D.bind(corpus)
    out_p = vdir(corpus, var) / f"world-{fam}-{name}.json"
    if var == "reg":
        src = D.vdir(corpus, "g2") / f"world-{fam}-{name}.json"
        out_p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out_p)
        return 0
    df = C["df"]
    y, pt = D.planted(fam, name, seed_of(name))
    p = np.full(len(df), np.nan)
    recs = []
    for k in FOLDS:
        e, r = fold_pred(corpus, var, fam, name, k)
        if r is None:
            return 1
        recs.append(r)
        if e is not None:
            p[np.isin(C["users"], C["folds"][k])] = e
    S = D.sf(corpus)
    SF, FB = S["SF"], C["FB"]
    valid = all(SF.SP2._c7(r) for r in recs)
    res = {"corpus": corpus, "var": var, "family": fam, "world": name, "valid": valid,
           "folds": [{k: r.get(k) for k in ("clipped_share", "valid", "gap_converged", "source", "profile_matched",
                                             "seconds", "world_sha256")}
                     | {"cd": [(c["old"], c["new"], c.get("sensitivity"), c.get("cont_d_freq"), c.get("freq_rows"))
                               for c in r.get("profile_calls", []) if c["rows"] > 0],
                        "theta_last": (r.get("gap_passes") or [{}])[-1].get("theta")} for r in recs],
           "world_sha_ok": all(r.get("world_sha256") in (None, GV.world_sha(y, pt)) for r in recs), "sets": {}}
    if np.isfinite(p).all():
        for sname in ("all", "U"):
            r = SF.RR.summ(*FB.stat(2, S["ctx"][sname], y - p))
            sy = float(FB.stat(2, S["ctx"][sname], pt - p)[0].mean())
            res["sets"][sname] = {"T": r["T"], "ci": r["ci"], "boot_se": r["boot_se"], "covers0": r["covers0"],
                                  "systematic": sy}
    else:
        res["note"] = "fit missing (no prediction)"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(res, default=float))
    print("scored", corpus, var, fam, name, "valid", valid,
          {s: round(v["systematic"], 5) for s, v in res["sets"].items()}, flush=True)
    return 0


def readers_done(corpus, fam, name, fold):
    """Every variant that may read this fold's d3h1 prediction has scored the world."""
    need = ["d3h1"] + (["h1"] if matched(corpus, fam, name, fold) else [])
    return all((vdir(corpus, v) / f"world-{fam}-{name}.json").exists() for v in need)


def cleanup(corpus, fam, name):
    """Delete this world's per-row predictions once every variant that reads them has scored it."""
    for v in ("d3", "h1", "d3h1"):
        for k in FOLDS:
            z = vdir(corpus, v) / f"{fam}-{name}-f{k}.npz"
            if not z.exists():
                continue
            if v == "d3h1" and not readers_done(corpus, fam, name, k):
                continue
            if v != "d3h1" and not (vdir(corpus, v) / f"world-{fam}-{name}.json").exists():
                continue
            z.unlink()


def score(corpus, var):
    """A12.2 (e) over the 30 judged worlds; partial while incomplete (each clause computed only when its worlds are
    all scored; validity counts the invalid judged worlds scored so far)."""
    D.bind(corpus)
    W = {"all": [], "U": []}
    valid, missing = {}, []
    for fam, name, _ in judged_worlds():
        wp = vdir(corpus, var) / f"world-{fam}-{name}.json"
        if not wp.exists():
            missing.append(f"{fam}:{name}")
            continue
        w = json.loads(wp.read_text())
        valid[(fam, name)] = w["valid"]
        for s in ("all", "U"):
            W[s].append({"family": fam, "world": name, "valid": w["valid"], **(w["sets"].get(s) or {})})
    nj = [f"{f}:{n}" for (f, n), v in valid.items() if not v]
    out = {"corpus": corpus, "var": var, "missing_worlds": missing, "scored_worlds": len(valid),
           "validity": {"invalid_judged_worlds": len(nj), "invalid_judged": nj,
                        "pass": (len(nj) <= GV.MAX_INVALID) if (not missing or len(nj) > GV.MAX_INVALID) else None}}
    fams = {f: [n for ff, n, _ in judged_worlds() if ff == f] for f in GV.JUDGED}
    have = lambda fs: all((f, n) in valid for f in fs for n in fams[f])
    part = {}
    A = [w for w in W["all"] if valid.get((w["family"], w["world"]))]
    if have(GV.PLAIN_TYPE):
        pt = [w["systematic"] for w in A if w["family"] in GV.PLAIN_TYPE]
        part["plain_type"] = GV.mean_ci(pt) | {"pass": bool(abs(float(np.mean(pt))) <= GV.FAM_EDGE)}
    sysd = {(w["family"], w["world"]): w.get("systematic") for w in W["all"]}
    for fam, tw in (("itemfreq_real", "itemfreq_twin"), ("slopes", "slopes_twin")):
        if have((fam, tw)):
            use = [n for n in fams[fam] if valid[(fam, n)] and valid[(tw, n)]]
            d = [sysd[(fam, n)] - sysd[(tw, n)] for n in use]
            mc = GV.mean_ci(d)
            part[f"{fam}_paired"] = mc | {"pairs": use, "per_pair": dict(zip(use, d)),
                                           "pass": bool(mc["mean"] is not None and abs(mc["mean"]) <= GV.FAM_EDGE)}
    out["partial_clauses"] = part
    if not missing:
        vv = {(f, n): valid[(f, n)] for f, n, _ in judged_worlds()}
        for s in ("all", "U"):
            out.setdefault("sets", {})[s] = GV.clauses_v2(W[s], vv) | {"worlds": W[s]}
        A2, U2 = out["sets"]["all"], out["sets"]["U"]
        fails = [nm for nm, ok in (("validity", out["validity"]["pass"]),
                                   ("N-centring all rows", A2["N_centring"]), ("N-centring U", U2["N_centring"]),
                                   ("N-calibration all rows", A2["N_calibration"]),
                                   ("N-calibration U", U2["N_calibration"]),
                                   ("plain-type family", A2["plain_type_pass"]),
                                   ("slopes paired", A2["slopes_paired_pass"]),
                                   ("item frequency (real strength) paired", A2["itemfreq_real_paired_pass"]))
                 if not ok]
        out["clauses_failed"] = fails
        out["verdict"] = "E3 NULL RULE V2: PASS" if not fails else "E3 NULL RULE V2: FAIL: " + ", ".join(fails)
    else:
        fails = (["validity"] if out["validity"]["pass"] is False else []) + \
            [k for k, v in part.items() if not v["pass"]]
        out["clauses_failed_so_far"] = fails
        out["verdict"] = (f"INCOMPLETE ({len(missing)} judged worlds missing)" +
                          (f"; FAIL so far: {', '.join(fails)}" if fails else ""))
    (WORK / f"score-{corpus}-{var}.json").write_text(json.dumps(out, indent=1, default=float))
    print(corpus, var, out["verdict"], "invalid:", nj)
    return 0


def screen(corpus, var, fams=None):
    """Addendum 1 (report only, never judged): per (world, fold) fitted, the fold's systematic part (e3_dfix.b06diag's
    fold statistic) of `var` and of the registered (g2) fit on the same rows; cached per fold in
    <scratch>/dfix2/screen-<corpus>-<var>.json; prints the paired change by family set."""
    import copy
    C = D.bind(corpus)
    df, FB = C["df"], C["FB"]
    S = D.sf(corpus)
    ctx = S["ctx"]["all"]
    cp = WORK / f"screen-{corpus}-{var}.json"
    cache = json.loads(cp.read_text()) if cp.exists() else {}
    fams = fams or GV.JUDGED
    for fam, name, seed in judged_worlds():
        if fam not in fams:
            continue
        pts = None
        for k in FOLDS:
            key = f"{fam}:{name}:{k}"
            if key in cache:
                continue
            e, r = fold_pred(corpus, var, fam, name, k)
            eb, rb = fold_pred(corpus, "reg", fam, name, k)
            if e is None or eb is None:
                continue
            if pts is None:
                y, pts = D.planted(fam, name, seed)
            te = np.isin(C["users"], C["folds"][k])
            cf = copy.copy(ctx)
            cf.gap_rows, cf.same_rows = ctx.gap_rows & te, ctx.same_rows & te
            out = {}
            for nm, ee in (("var", e), ("reg", eb)):
                pf = pts.copy()
                pf[te] = ee
                out[nm] = float(FB.stat(2, cf, pts - pf)[0].mean())
            out["valid_var"] = bool(D.sf(corpus)["SF"].SP2._c7(r))
            cache[key] = out
    cp.write_text(json.dumps(cache, indent=1))
    res = {}
    for label, fs in (("plain_type", GV.PLAIN_TYPE), ("all_judged", GV.JUDGED)):
        dd = [v["var"] - v["reg"] for kk, v in cache.items() if kk.split(":")[0] in fs]
        if dd:
            m = float(np.mean(dd))
            res[label] = {"cells": len(dd), "mean_fold_change": m,
                          "se": float(np.std(dd, ddof=1) / np.sqrt(len(dd))) if len(dd) > 1 else None}
    print(json.dumps(res))
    (WORK / f"screen-{corpus}-{var}-summary.json").write_text(json.dumps(res, indent=1))
    return 0


# ---------------------------------------------------------------- pool
def disk_free_mb():
    return shutil.disk_usage("/").free / 2 ** 20


def pool(jobfile, workers):
    """Dynamic queue (as e3_dfix.pool): each free worker re-reads JOBFILE and takes the first line it has not taken.
    'CORPUS FAM NAME FOLD VAR' is a fit; '!MODE ARGS' runs `e3_dfix2.py MODE ARGS`. STOP (in WORK) ends the pool after
    the running jobs; STOP-<corpus>-<var> skips that corpus-variant's fit lines. Under 300 MB free on / a worker waits.
    After each fit, every variant whose world can now be read is scored, and predictions no reader needs are deleted."""
    import threading
    stopf = WORK / "STOP"
    lock = threading.Lock()
    taken = set()

    def next_job():
        with lock:
            for l in Path(jobfile).read_text().splitlines():
                l = l.strip()
                if not l or l.startswith("#") or l in taken:
                    continue
                taken.add(l)
                return l
        return None

    def run(args):
        p = subprocess.run([sys.executable, __file__, *args], capture_output=True, text=True)
        return (p.stdout.strip().splitlines() or [""])[-1][:300] + f" exit {p.returncode}" + (
            " " + p.stderr[-400:] if p.returncode else "")

    def after(corpus, fam, name):
        msgs = []
        with lock:
            for v in ("d3h1", "h1", "d3"):
                if (vdir(corpus, v) / f"world-{fam}-{name}.json").exists():
                    continue
                if all(rec_path(corpus, v, fam, name, k).exists() or (v != "d3h1" and matched(corpus, fam, name, k))
                       for k in FOLDS):
                    msgs.append(f"{v}: " + run(["scoreworld", corpus, v, fam, name]))
            cleanup(corpus, fam, name)
        return " | ".join(msgs)

    def worker():
        while not stopf.exists():
            if disk_free_mb() < 300:
                print(time.strftime("%H:%M:%S"), "waiting: disk", round(disk_free_mb()), "MB free", flush=True)
                time.sleep(120)
                continue
            l = next_job()
            if l is None:
                time.sleep(30)
                continue
            if l.startswith("!"):
                print(time.strftime("%H:%M:%S"), l, run(l[1:].split()), flush=True)
                continue
            j = l.split()
            corpus, fam, name, fold, var = j
            if (WORK / f"STOP-{corpus}-{var}").exists():
                print(time.strftime("%H:%M:%S"), l, "skipped (stop file)", flush=True)
                continue
            r = "present" if rec_path(corpus, var, fam, name, fold).exists() else run(["fit", *j])
            print(time.strftime("%H:%M:%S"), l, r, "||", after(corpus, fam, name), flush=True)
    ts = [threading.Thread(target=worker) for _ in range(int(workers))]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


# ---------------------------------------------------------------- aggregates
def fold_table(corpus, var):
    rows = []
    for jp in sorted(vdir(corpus, var).glob("*-f[0-4].json")):
        r = json.loads(jp.read_text())
        cr = [c for c in r.get("profile_calls", []) if c["rows"] > 0]
        th = [g.get("theta") for g in r.get("gap_passes", [])]
        rows.append({"world": r["world"], "fold": r["fold"], "via": r.get("via"),
                     "clipped_share": r.get("clipped_share"), "valid": r.get("valid"),
                     "gap_converged": r.get("gap_converged"), "seconds": r.get("seconds"),
                     "profile_matched": r.get("profile_matched"),
                     "cd": [{k: c.get(k) for k in ("old", "new", "freq_rows", "rows", "fallback", "sensitivity",
                                                     "cont_d_freq")} for c in cr],
                     "gap_theta_final": r.get("gap_theta"),
                     "neg_increments_final": (None if not r.get("gap_theta") else
                                              int(sum(t < 0 for t in r["gap_theta"][1:]))),
                     "g2_fired": [bool(g.get("g2")) for g in r.get("gap_passes", [])], "pass_thetas": th})
    return rows


def report():
    out = {"what": "E3 d-grid fix trial 2: d3 (d profiled on items with 30+ calibration rows) and h1 (gap-term dose "
                   "increments unbounded), each with g2, alone and together, on the G6 v2 judged worlds of spent "
                   "corpora, A12.2 (e) clauses as drafted",
           "prior": ["out/ledger/prior-e3-dfix2.json"], "script": "e3_dfix2.py", "threshold": THRESH,
           "sensitivity_thresholds": SENS, "min_freq_rows": MIN_FREQ_ROWS}
    for f in sorted(WORK.glob("*.json")):
        if f.name.startswith(("identity", "gapcheck", "reusecheck", "extra-", "screen-")):
            out[f.stem] = json.loads(f.read_text())
    out["scores"], out["folds"] = {}, {}
    for corpus in ("A", "bridge06", "assist17"):
        for var in ("reg", "d3", "h1", "d3h1"):
            sp = WORK / f"score-{corpus}-{var}.json"
            if sp.exists():
                sc = json.loads(sp.read_text())
                for st in sc.get("sets", {}).values():
                    st["worlds"] = [{k: w.get(k) for k in ("family", "world", "valid", "T", "ci", "covers0",
                                                            "systematic")} for w in st["worlds"]]
                out["scores"][f"{corpus}:{var}"] = sc
            if vdir(corpus, var).exists() and var != "reg":
                ft = fold_table(corpus, var)
                if ft:
                    out["folds"][f"{corpus}:{var}"] = ft
            ws = sorted(vdir(corpus, var).glob("world-*.json")) if vdir(corpus, var).exists() else []
            if ws:
                out.setdefault("worlds", {})[f"{corpus}:{var}"] = [
                    {k: w.get(k) for k in ("family", "world", "valid", "sets")}
                    for w in (json.loads(p.read_text()) for p in ws)]
    OUTJ.parent.mkdir(parents=True, exist_ok=True)
    OUTJ.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("wrote", OUTJ)
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    WORK.mkdir(parents=True, exist_ok=True)
    if a[0] == "gapcheck":
        sys.exit(gapcheck())
    if a[0] == "id":
        sys.exit(identity())
    if a[0] == "fit":
        sys.exit(fit(*a[1:6]))
    if a[0] == "pool":
        sys.exit(pool(a[1], a[2]))
    if a[0] == "scoreworld":
        sys.exit(scoreworld(*a[1:5]))
    if a[0] == "score":
        sys.exit(score(a[1], a[2]))
    if a[0] == "scoreall":
        D.bind(a[1])
        for fam, name, _ in judged_worlds():
            if not (vdir(a[1], a[2]) / f"world-{fam}-{name}.json").exists():
                scoreworld(a[1], a[2], fam, name)
        sys.exit(score(a[1], a[2]))
    if a[0] == "screen":
        sys.exit(screen(a[1], a[2], a[3].split(",") if len(a) > 3 else None))
    if a[0] == "reusecheck":
        sys.exit(reusecheck(*a[1:5]))
    if a[0] == "report":
        sys.exit(report())
    raise SystemExit(__doc__)
