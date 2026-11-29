"""E3 slip-asymptote (d) grid fix trial (step 1; 11 Nov 2026): a finer or continuous, bounded profile of E3's
slip asymptote d, and a robust gap-pass line search, each judged on the G6 version-2 worlds (A12.2 (d)-(e), clauses
exactly as drafted) of spent half A, bridge06 and assist17, and (for a variant that passes) on the recovery worlds;
plus a diagnosis of bridge06's plain-type near miss (+.002512 against .0025) from the committed fits.

Prior, variants, pass rules, order and stops, committed alone before any run: out/ledger/prior-e3-dfix.json.
Write-up: out/audit/e3-dfix-trial-2026-11-11.md; aggregates: out/audit/e3-dfix-trial-2026-11-11.json.

Why: estimator.calibrate profiles one (c, d) per item format by likelihood over GRID_D = (.90, .93, .95, .97,
.99, 1.0); on half A the real-strength item-frequency worlds profile d at the floor .90 and their fits clip past C7's
.10 cap. A gap-term pass that stops on an L-BFGS-B line-search flag ('ABNORMAL') also makes a fit C7-invalid although
the next pass converges.

The variants (each wraps the pinned code in this process only; no pinned file is edited; all off calls
preflight2.run_e3 unchanged):
  d1  estimator.GRID_D -> (.80, .81, ..., 1.00) during calibrate (21 points; contains every old point).
  d2  estimator._profile_cd -> a continuous profile: for each c of the unchanged c grid, d maximised on
      [max(.80, c + 1e-6), 1.00] by bounded Brent (xatol 1e-5) with both endpoints also evaluated; best (c, d) over c.
  g1  estimator.fit_gap: a pass returning success False with 'ABNORMAL' in its message is re-run from its last iterate
      (same objective, bounds, options) up to 2 more times; `converged` is the last attempt's (C7 unchanged).
  Combined labels: g1 (registered d grid + g1), d1g1, d2g1. A profile over a group with no rows (no MC items) goes to
  the pinned _profile_cd unchanged. skip_rivals (speed only, every G6 null fit here): estimator.fit_bkt and
  fit_elo_c (E1/E2 parameters, read by neither run_filter nor run_e3 with arms False) return stubs.
  Reuse (d1 only): D1 contains the old grid, so when both stage-1-2 rounds pick, for every non-empty group, the same
  (c, d) on D1 as on the old grid, the fit is the registered fit (same inputs, same code): the job stops after the
  profile and is marked `reused`, and the scorer reads the committed fit (if that fit had no non-converged gap pass).

Modes (positional):
  id                                  identity: assist17 plain null-a f0, all off + skip_rivals, against the cached fit
  fit CORPUS FAM NAME FOLD VAR        one fit -> <scratch>/dfix/<corpus>/<var>/<fam>-<name>-f<fold>.{json,npz}
  pool JOBFILE WORKERS                run 'CORPUS FAM NAME FOLD VAR' lines; scores each world when its 5 folds are in
  scoreworld CORPUS VAR FAM NAME      per-world statistics (all rows and U) -> .../world-<fam>-<name>.json
  score CORPUS VAR                    A12.2 (e) clauses over the 35 worlds -> <scratch>/dfix/score-<corpus>-<var>.json
  scan                                every committed G6/screen integrity record: any non-converged gap pass
  b06diag                             bridge06 plain-type near-miss diagnosis (committed fits, no refit)
  report                              aggregates -> out/audit/e3-dfix-trial-2026-11-11.json

DATA: spent algebra0607 half A (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution) through the
re-flight's half-A cache; spent bridge06 (`kddcup2010-bridge06`, DataShop terms) through flight 1's cache; spent
ASSISTments 2017 (`assistments-2017`, analysis only) through flight 2's assist17 cache: each bound through
diag/g6_v2_screen.setup and flight2.g6_cache (its refusals apply: nothing under half B's folder). Only planted
outcomes are fitted and read; the real outcome column is never read. Per-row predictions stay in <scratch>/dfix and
are deleted once their world is scored; out/ gets aggregates only. Nice 19, one thread per process, at most 2
processes. No new environment variable.
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "diag"))
import g6_v2_screen as GV  # noqa: E402  (nice 19, one thread, FLIGHT2_SCRATCH, the screen's planted worlds/clauses)

import numpy as np  # noqa: E402

SP = GV.SP
WORK = SP / "dfix"
DATE = "2026-11-11"
OUTJ = HERE / "out" / "audit" / f"e3-dfix-trial-{DATE}.json"
FOLDS = range(5)
D_FLOOR, D_TOP = 0.80, 1.00
D1_GRID = tuple(round(D_FLOOR + 0.01 * i, 2) for i in range(21))
OLD_GRID_D = (0.90, 0.93, 0.95, 0.97, 0.99, 1.0)
VARIANTS = ("none", "g1", "g2", "d1g1", "d2g1", "d1g2", "d2g2", "gapoff")   # gapoff: B8 diagnostic only, never judged
STATE: dict = {"calls": [], "gap": [], "reuse_possible": None}


class Reused(Exception):
    """d1: both rounds picked the registered grid's (c, d): the fit is the registered fit."""


# ---------------------------------------------------------------- the variants
def _ll(Lg, yg, c, d):
    P = np.clip(c + (d - c) * Lg, 1e-9, 1 - 1e-9)
    return float((yg * np.log(P) + (1 - yg) * np.log(1 - P)).sum())


def _cont_d(Lg, yg, c, lo, hi):
    from scipy.optimize import minimize_scalar
    lo = max(lo, c + 1e-6)
    r = minimize_scalar(lambda d: -_ll(Lg, yg, c, d), bounds=(lo, hi), method="bounded", options={"xatol": 1e-5})
    cands = [(float(r.x), -float(r.fun)), (lo, _ll(Lg, yg, c, lo)), (hi, _ll(Lg, yg, c, hi))]
    return max(cands, key=lambda t: t[1])


def _report_only_split(eta, y, grp_rows, c, nrows_item, it):
    """Continuous d optimum at the chosen c on rows of items with >= 30 rows in this call, and on the rest."""
    out = {}
    L = 1 / (1 + np.exp(-eta))
    freq = nrows_item[it] >= 30
    for nm, sel in (("items_30plus", grp_rows & freq), ("items_under_30", grp_rows & ~freq)):
        if sel.sum() < 50:
            out[nm] = None
            continue
        d, _ = _cont_d(L[sel], y[sel], c, D_FLOOR, D_TOP)
        out[nm] = {"d": d, "rows": int(sel.sum())}
    return out


G2_FTOL = 1e-10


def _fit_gap_g2(ES):
    """g2 (registered in prior addendum 2): estimator.fit_gap unchanged; when its pass stops with success False and
    'ABNORMAL', the same penalised fit is re-run from the pass's own starting point theta0 with ftol 1e-10 (instead of
    1e-14; gtol, maxiter, bounds, objective and gradient unchanged, copied from estimator.fit_gap) and `converged` is
    that run's success. The projected gradient at the ABNORMAL point is recorded."""
    orig = ES.fit_gap

    def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0):
        th, info = orig(m, v, x, it, y, w, a, b, c, d, beta, B, theta0)
        if info["converged"] or "ABNORMAL" not in info.get("message", ""):
            STATE["gap"].append({k: info.get(k) for k in ("converged", "nit", "nll", "message")})
            return th, info
        from scipy.optimize import minimize
        sel = np.flatnonzero(np.asarray(w, bool) & (B.any(1)))
        ai, bi, ci, di = a[it[sel]], b[it[sel]], c[it[sel]], d[it[sel]]
        kk = ai / np.sqrt(1 + math.pi * ai * ai * np.maximum(v[sel], 0) / 8)
        z0 = m[sel] + beta * x[sel] - bi
        Bs, ys = B[sel], y[sel]

        def f(t):
            L = ES.sigmoid(kk * (z0 - Bs @ t))
            P = np.clip(ci + (di - ci) * L, 1e-9, 1 - 1e-9)
            nll = -float(np.sum(ys * np.log(P) + (1 - ys) * np.log(1 - P))) + 0.5 * float(t @ t) / ES.GAP_PRIOR_SD ** 2
            dP = (di - ci) * L * (1 - L) * kk
            r = (ys / P - (1 - ys) / (1 - P)) * dP
            return nll, Bs.T @ r + t / ES.GAP_PRIOR_SD ** 2
        bounds = [(None, None)] + [(0.0, None)] * (B.shape[1] - 1)
        g_ab = f(np.asarray(th, float))[1]
        lo = np.array([-np.inf] + [0.0] * (B.shape[1] - 1))
        pg = float(np.abs(np.where((th <= lo + 1e-12) & (g_ab > 0), 0.0, g_ab)).max())
        r = minimize(f, np.asarray(theta0, float), jac=True, method="L-BFGS-B", bounds=bounds,
                     options={"maxiter": 1000, "gtol": 1e-5, "ftol": G2_FTOL})
        info2 = {**info, "converged": bool(r.success), "nit": int(r.nit), "nll": float(r.fun), "message": str(r.message),
                 "g2": {"abnormal": {k: info.get(k) for k in ("nit", "nll", "message")}, "abnormal_proj_grad_max": pg,
                        "dtheta_vs_abnormal_max": float(np.abs(r.x - th).max())}}
        STATE["gap"].append({k: info2.get(k) for k in ("converged", "nit", "nll", "message", "g2")})
        return r.x, info2
    return fit_gap


def install(var, skip_rivals=True):
    """Patch estimator in this process for `var`; returns a restore function."""
    import estimator as ES
    saved = []

    def patch(name, new):
        saved.append((name, getattr(ES, name)))
        setattr(ES, name, new)
    if skip_rivals:
        patch("fit_bkt", lambda at, K, **kw: np.zeros((K, 4)))
        patch("fit_elo_c", lambda at, m, **kw: 1.0)
    orig_profile = ES._profile_cd
    dv = var[:2] if var and var[:2] in ("d1", "d2") else None
    gv = var[-2:] if var and var[-2:] in ("g1", "g2") else None
    if dv:
        def profile(eta, y, grp_rows, grid_c, grid_d):
            assert tuple(grid_d) == OLD_GRID_D, grid_d          # calibrate passes the module's GRID_D (restored below)
            if not np.asarray(grp_rows).any():
                return orig_profile(eta, y, grp_rows, grid_c, grid_d)
            old = orig_profile(eta, y, grp_rows, grid_c, OLD_GRID_D)
            if dv == "d1":
                new = orig_profile(eta, y, grp_rows, grid_c, D1_GRID)
            else:
                L = 1 / (1 + np.exp(-eta))
                Lg, yg = L[grp_rows], y[grp_rows]
                best = None
                for c in grid_c:
                    d, ll = _cont_d(Lg, yg, c, D_FLOOR, D_TOP)
                    if best is None or ll > best[2]:
                        best = (float(c), d, ll)
                new = (best[0], best[1])
            rec = {"rows": int(np.asarray(grp_rows).sum()), "old": [float(old[0]), float(old[1])],
                   "new": [float(new[0]), float(new[1])]}
            if STATE.get("nrows_item") is not None:
                try:
                    rec["report_only_split"] = _report_only_split(eta, y, np.asarray(grp_rows), new[0],
                                                                  STATE["nrows_item"], STATE["it"])
                except Exception as e:  # noqa: BLE001 - report only
                    rec["report_only_split"] = repr(e)
            STATE["calls"].append(rec)
            if (dv == "d1" and STATE.get("allow_reuse") and len(STATE["calls"]) >= 1
                    and STATE.get("expect_calls") and len(STATE["calls"]) == STATE["expect_calls"]
                    and all(tuple(r["old"]) == tuple(r["new"]) for r in STATE["calls"])):
                raise Reused()
            return new
        patch("_profile_cd", profile)
    if gv == "g2":
        patch("fit_gap", _fit_gap_g2(ES))
    if gv == "g1":
        orig_gap = ES.fit_gap

        def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0):
            th, info = orig_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0)
            tries = []
            while not info["converged"] and "ABNORMAL" in info.get("message", "") and len(tries) < 2:
                tries.append({k: info.get(k) for k in ("nit", "nll", "message")})
                th, info = orig_gap(m, v, x, it, y, w, a, b, c, d, beta, B, th)
            if tries:
                info = {**info, "g1_retries": tries}
            STATE["gap"].append({k: info.get(k) for k in ("converged", "nit", "nll", "message", "g1_retries")})
            return th, info
        patch("fit_gap", fit_gap)

    def restore():
        for name, f in reversed(saved):
            setattr(ES, name, f)
    return restore


# ---------------------------------------------------------------- worlds and fits
def world_list():
    """[(family, name, seed)] for the 35 worlds: flight2_floor's 20, then the 15 E3-only (screen order)."""
    C = GV.setup(_CORPUS[0])
    FL = C["FL"]
    seeds = {n: s for _, n, s in FL.all_worlds()}
    return [(f, n, seeds[n]) for f, n in [(f, n) for f, n, _ in FL.world_list()]] + list(GV.E3_ONLY)


_CORPUS = [None]


def bind(corpus):
    _CORPUS[0] = corpus
    return GV.setup(corpus)


def planted(fam, name, seed):
    C = GV.setup(_CORPUS[0])
    if fam in ("slopes_twin", "itemfreq_twin", "itemfreq_real"):
        return GV.planted(C["df"], fam, seed, C["R"])
    y, pt, _ = C["FL"].planted(C["df"], fam, name, seed)
    return y, pt


def cached_paths(corpus, fam, name, fold):
    """The registered E3's committed fit of this world and fold: (npz, integrity json)."""
    if fam in ("slopes_twin", "itemfreq_twin", "itemfreq_real"):
        d = GV.wdir(corpus)
        return d / f"e3null-{fam}-{name}-f{fold}.npz", d / f"e3null-{fam}-{name}-f{fold}.json"
    C = GV.setup(corpus)
    P = C["F2"].paths(f"g6-{corpus}")
    return P["sealed"] / f"e3null-{fam}-{name}-f{fold}.npz", P["integ"] / f"e3null-{fam}-{name}-f{fold}.json"


def vdir(corpus, var):
    return WORK / corpus / var


def fit(corpus, fam, name, fold, var):
    C = bind(corpus)
    fold = int(fold)
    seed = dict((n, s) for f, n, s in world_list())[name]
    stem = vdir(corpus, var) / f"{fam}-{name}-f{fold}"
    if stem.with_suffix(".json").exists():
        print("present", stem)
        return 0
    stem.parent.mkdir(parents=True, exist_ok=True)
    df, PF, F2 = C["df"], C["PF"], C["F2"]
    y, pt = planted(fam, name, seed)
    te = np.isin(C["users"], C["folds"][fold])
    _, cj = cached_paths(corpus, fam, name, fold)
    crec = json.loads(cj.read_text())
    STATE.update(calls=[], gap=[], allow_reuse=(var[:2] == "d1" and all(crec.get("gap_converged") or [False])),
                 expect_calls=None, nrows_item=None, it=None)
    import estimator as ES
    # the number of non-empty profile calls in stages 1-2: 2 rounds x (MC if any MC rows, CR if any CR rows); the
    # calibration rows' single-component answers are what calibrate profiles on, so count on them
    FB = C["FB"]
    I, K, item_comp, item_mc = FB.item_meta(df)
    ob = FB.obs_from(df, y).subset(~te)
    at = ES.Att(ob.single()) if (ES.Att(ob).nS > 1).any() else ES.Att(ob)
    mcr = item_mc.astype(bool)[at.i]
    STATE["expect_calls"] = 2 * (int(mcr.any()) + int((~mcr).any()))
    STATE["nrows_item"], STATE["it"] = np.bincount(at.i, minlength=I), at.i
    del ob, at, mcr
    code0 = F2.code_hashes()
    t0 = time.time()
    restore = install(None if var in ("none", "gapoff") else var)
    reused = False
    try:
        out, fitted, integ = PF.run_e3(df, y, te, None if var == "gapoff" else F2.GAP_FORM, arms=False,
                                       variant="cur")
    except Reused:
        reused, out, fitted, integ = True, None, {}, {}
    finally:
        restore()
    if not reused and integ.get("error") and "Reused" in str(integ.get("error")):
        reused = True          # run_e3 records an exception from calibrate as C7 'error'; Reused is ours
    rec = {"corpus": corpus, "world": [fam, name], "seed": seed, "fold": fold, "var": var,
           "seconds": round(time.time() - t0), "world_sha256": GV.world_sha(y, pt), "reused": reused,
           "code_sha256": code0, "code_sha256_end": F2.code_hashes(), "profile_calls": STATE["calls"],
           "gap_passes": STATE["gap"],
           "maxrss_mb": round(__import__("resource").getrusage(__import__("resource").RUSAGE_SELF).ru_maxrss / 1024)}
    if reused:
        rec.update({"reused_from": str(cj), **{k: crec.get(k) for k in ("clipped_share", "valid", "gap_converged",
                                                                          "all_finite", "error", "n_test_rows")}})
    else:
        rec.update({k: integ.get(k) for k in ("clipped_share", "valid", "gap_converged", "gap_iterations",
                                              "all_finite", "error", "n_test_rows")})
        gf = fitted.get("gap_fit") or {}
        rec["gap_theta"] = gf.get("theta")
        rec["c_d_chosen"] = [r["new"] for r in STATE["calls"]]
        if out is not None:
            assert np.array_equal(out["rows"], np.flatnonzero(te))
            np.savez_compressed(stem.with_suffix(".npz"), E3=out["E3"])
    stem.with_suffix(".json").write_text(json.dumps(rec, default=float))
    print(json.dumps({k: rec.get(k) for k in ("world", "fold", "var", "seconds", "reused", "clipped_share", "valid",
                                              "gap_converged")} | {"cd": [r["new"] for r in STATE["calls"]]},
                     default=float), flush=True)
    return 0


def identity():
    """All off + skip_rivals through this module, against the cached G6 fit (assist17 plain null-a f0)."""
    corpus, fam, name, fold = "assist17", "plain", "null-a", 0
    fit(corpus, fam, name, fold, "none")
    a = np.load(vdir(corpus, "none") / f"{fam}-{name}-f{fold}.npz")
    bz, bj = cached_paths(corpus, fam, name, fold)
    b = np.load(bz)
    rec = json.loads((vdir(corpus, "none") / f"{fam}-{name}-f{fold}.json").read_text())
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


# ---------------------------------------------------------------- scoring
def fold_pred(corpus, var, fam, name, fold):
    """(P on the fold's test rows, record): the variant's own fit, or the committed registered fit when reused or when
    the variant cannot change it (g1 on a fit whose passes all converged)."""
    jp = vdir(corpus, var) / f"{fam}-{name}-f{fold}.json"
    bz, bj = cached_paths(corpus, fam, name, fold)
    if var == "none" or not jp.exists():
        if var in ("none", "g1", "g2"):
            brec = json.loads(bj.read_text())
            if var in ("g1", "g2") and not all(brec.get("gap_converged") or [False]):
                return None, None              # g1 must refit this one
            return np.load(bz)["E3"], {**brec, "source": "registered"}
        return None, None
    rec = json.loads(jp.read_text())
    if rec.get("reused"):
        return np.load(bz)["E3"], {**rec, "source": "registered (reused)"}
    z = vdir(corpus, var) / f"{fam}-{name}-f{fold}.npz"
    if not z.exists():
        return None, rec
    return np.load(z)["E3"], {**rec, "source": "variant"}


_SF = {}


def sf(corpus):
    if not _SF:
        C = GV.setup(corpus)
        import score_flight2 as SF
        SF.setup(C["cache"])
        S = C["FB"].sets(C["df"])[0]
        _SF.update(SF=SF, ctx={"all": SF.ctx_judged(C["df"], None), "U": SF.ctx_judged(C["df"], S["U"])})
    return _SF


def scoreworld(corpus, var, fam, name, delete=True):
    C = bind(corpus)
    seed = dict((n, s) for f, n, s in world_list())[name]
    out_p = vdir(corpus, var) / f"world-{fam}-{name}.json"
    df = C["df"]
    y, pt = planted(fam, name, seed)
    p = np.full(len(df), np.nan)
    recs = []
    for k in FOLDS:
        e, r = fold_pred(corpus, var, fam, name, k)
        if r is None:
            print("missing", corpus, var, fam, name, k)
            return 1
        recs.append(r)
        if e is not None:
            p[np.isin(C["users"], C["folds"][k])] = e
    S = sf(corpus)
    SF, FB = S["SF"], C["FB"]
    valid = all(SF.SP2._c7(r) for r in recs)
    res = {"corpus": corpus, "var": var, "family": fam, "world": name, "valid": valid,
           "folds": [{k: r.get(k) for k in ("clipped_share", "valid", "gap_converged", "reused", "source",
                                             "c_d_chosen", "gap_passes", "seconds", "world_sha256")} for r in recs],
           "world_sha_ok": all(r.get("world_sha256") in (None, GV.world_sha(y, pt)) for r in recs), "sets": {}}
    if np.isfinite(p).all():
        for sname in ("all", "U"):
            r = SF.RR.summ(*FB.stat(2, S["ctx"][sname], y - p))
            sy = float(FB.stat(2, S["ctx"][sname], pt - p)[0].mean())
            res["sets"][sname] = {"T": r["T"], "ci": r["ci"], "boot_se": r["boot_se"], "covers0": r["covers0"],
                                  "systematic": sy}
    else:
        res["note"] = "fit missing (no prediction)"
    out_p.write_text(json.dumps(res, default=float))
    if delete and var not in ("none", "gapoff") and res["sets"]:
        for k in FOLDS:
            z = vdir(corpus, var) / f"{fam}-{name}-f{k}.npz"
            if z.exists():
                z.unlink()
    print("scored", corpus, var, fam, name, "valid", valid,
          {s: round(v["systematic"], 5) for s, v in res["sets"].items()}, flush=True)
    return 0


def score(corpus, var):
    bind(corpus)
    W = {"all": [], "U": []}
    valid, folds = {}, {}
    missing = []
    for fam, name, _ in world_list():
        wp = vdir(corpus, var) / f"world-{fam}-{name}.json"
        if not wp.exists():
            missing.append(f"{fam}:{name}")
            continue
        w = json.loads(wp.read_text())
        valid[(fam, name)] = w["valid"]
        folds[f"{fam}:{name}"] = w["folds"]
        for s in ("all", "U"):
            if w["sets"]:
                W[s].append({"family": fam, "world": name, "valid": w["valid"], **w["sets"][s]})
            else:
                W[s].append({"family": fam, "world": name, "valid": False, "note": "fit missing"})
    out = {"corpus": corpus, "var": var, "missing_worlds": missing, "sets": {}}
    nj = [f"{f}:{n}" for (f, n), v in valid.items() if not v and f in GV.JUDGED]
    out["validity"] = {"invalid_judged_worlds": len(nj), "invalid_judged": nj, "pass": len(nj) <= GV.MAX_INVALID,
                       "invalid_all": [f"{f}:{n}" for (f, n), v in valid.items() if not v]}
    if missing:
        out["verdict"] = f"INCOMPLETE ({len(missing)} worlds missing)"
        out["folds"] = folds
        (WORK / f"score-{corpus}-{var}.json").write_text(json.dumps(out, indent=1, default=float))
        print(corpus, var, out["verdict"], out["validity"])
        return 0
    for s in ("all", "U"):
        out["sets"][s] = GV.clauses_v2(W[s], valid) | {"worlds": W[s]}
    A, U = out["sets"]["all"], out["sets"]["U"]
    fails = [nm for nm, ok in (("validity", out["validity"]["pass"]),
                               ("N-centring all rows", A["N_centring"]), ("N-centring U", U["N_centring"]),
                               ("N-calibration all rows", A["N_calibration"]), ("N-calibration U", U["N_calibration"]),
                               ("plain-type family", A["plain_type_pass"]), ("slopes paired", A["slopes_paired_pass"]),
                               ("item frequency (real strength) paired", A["itemfreq_real_paired_pass"])) if not ok]
    out["clauses_failed"] = fails
    out["verdict"] = "E3 NULL RULE V2: PASS" if not fails else "E3 NULL RULE V2: FAIL: " + ", ".join(fails)
    out["folds"] = folds
    (WORK / f"score-{corpus}-{var}.json").write_text(json.dumps(out, indent=1, default=float))
    print(corpus, var, out["verdict"], "invalid:", nj)
    return 0


# ---------------------------------------------------------------- pool
def pool(jobfile, workers):
    """A dynamic queue: each free worker re-reads JOBFILE and takes the first line not yet taken by this pool, so
    lines can be appended, reordered or removed while it runs. 'CORPUS FAM NAME FOLD VAR' is a fit; '!MODE ARGS' runs
    `e3_dfix.py MODE ARGS` (e.g. '!b06diag'). STOP ends the pool after the running jobs; STOP-<corpus>-<var> skips that
    corpus-variant's fits."""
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

    def run_line(l):
        if l.startswith("!"):
            p = subprocess.run([sys.executable, __file__, *l[1:].split()], capture_output=True, text=True)
            return l, (p.stdout.strip().splitlines() or [""])[-1][:300] + f" exit {p.returncode}" + (
                " " + p.stderr[-300:] if p.returncode else "")
        j = l.split()
        corpus, fam, name, fold, var = j
        if (WORK / f"STOP-{corpus}-{var}").exists():
            return l, "skipped (stop file)"
        if (vdir(corpus, var) / f"{fam}-{name}-f{fold}.json").exists():
            r = "present"
        else:
            p = subprocess.run([sys.executable, __file__, "fit", *j], capture_output=True, text=True)
            r = (p.stdout.strip().splitlines() or [""])[-1][:300] + f" exit {p.returncode}" + (
                " " + p.stderr[-300:] if p.returncode else "")
        with lock:
            done = all((vdir(corpus, var) / f"{fam}-{name}-f{k}.json").exists() for k in FOLDS)
            ws = vdir(corpus, var) / f"world-{fam}-{name}.json"
            if done and not ws.exists():
                q = subprocess.run([sys.executable, __file__, "scoreworld", corpus, var, fam, name],
                                   capture_output=True, text=True)
                r += " | " + (q.stdout.strip().splitlines() or [""])[-1][:200] + (
                    " " + q.stderr[-300:] if q.returncode else "")
        return l, r

    def worker():
        while not stopf.exists():
            l = next_job()
            if l is None:
                time.sleep(30)
                continue
            res = run_line(l)
            print(time.strftime("%H:%M:%S"), *res, flush=True)
    ts = [threading.Thread(target=worker) for _ in range(int(workers))]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


# ---------------------------------------------------------------- scan of committed records
def scan():
    out = {}
    for corpus in ("A", "bridge06", "assist17"):
        C = GV.setup(corpus) if False else None
        import flight2 as F2
        P = F2.paths(f"g6-{corpus}")
        recs = list(Path(P["integ"]).glob("e3null-*.json")) + list(GV.wdir(corpus).glob("e3null-*.json"))
        bad = []
        for rp in recs:
            r = json.loads(rp.read_text())
            gc = r.get("gap_converged")
            if gc is None or not all(gc):
                bad.append({"file": rp.name, "gap_converged": gc, "clipped_share": r.get("clipped_share")})
        out[corpus] = {"records": len(recs), "nonconverged": bad}
    (WORK / "scan.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    return 0


# ---------------------------------------------------------------- bridge06 plain-type near miss (prior B1-B8)
def _cd_from_P(P):
    """(c, d) off a fit's P range on the registered grids (g6_v2_diagnosis.cd_from_P)."""
    hi, lo = float(np.max(P)), float(np.min(P))
    return (max(g for g in (0.0, 0.02, 0.05) if g <= lo + 1e-12), min(g for g in OLD_GRID_D if g >= hi - 1e-12))


def b06diag(corpus="bridge06"):
    """B1-B7 on the corpus's committed plain-type fits (no refit), and B8's comparison when its refits exist."""
    C = bind(corpus)
    import copy
    import estimator as ES
    df, FB = C["df"], C["FB"]
    S = sf(corpus)
    ctx = S["ctx"]["all"]
    stat = lambda r: FB.stat(2, ctx, r)[0].mean()
    g = np.nan_to_num(df.gap_days.values, nan=-1.0)
    n_item_all = np.bincount(df.item_id.values)
    PT = [(f, n, s) for f, n, s in world_list() if f in GV.PLAIN_TYPE]
    res = {"corpus": corpus, "worlds": [], "folds": []}
    agg = {k: [] for k in ("sys", "sys_d1", "sys_c0", "sys_cd")}
    dec_contrib = np.zeros(10)
    cal_contrib = {"lt30": 0.0, "ge30": 0.0}
    gap_bins = [(1, 7), (7, 28), (28, 1e9)]
    gap_contrib = {f"{a}-{b if b < 1e9 else 'inf'}": 0.0 for a, b in gap_bins}
    same_part = 0.0
    for fam, name, seed in PT:
        y, pt = planted(fam, name, seed)
        P = np.full(len(df), np.nan)
        P1, P0, P10 = (np.full(len(df), np.nan) for _ in range(3))
        dec = np.full(len(df), -1)
        cal_lt30 = np.zeros(len(df), bool)
        for k in FOLDS:
            bz, _ = cached_paths(corpus, fam, name, k)
            e = np.load(bz)["E3"]
            te = np.isin(C["users"], C["folds"][k])
            c, d = _cd_from_P(e)
            L = np.clip((e - c) / (d - c), 0, 1)
            P[te], P1[te], P0[te], P10[te] = e, c + (1 - c) * L, d * L, L
            q = np.quantile(e, np.linspace(0, 1, 11)[1:-1])
            dec[te] = np.digitize(e, q)
            ncal = np.bincount(df.item_id.values[~te], minlength=len(n_item_all))
            cal_lt30[te] = ncal[df.item_id.values[te]] < 30
            cf = copy.copy(ctx)
            cf.gap_rows, cf.same_rows = ctx.gap_rows & te, ctx.same_rows & te
            pf = pt.copy()
            pf[te] = e
            fsys = float(FB.stat(2, cf, pt - pf)[0].mean())
            sj = bz.with_suffix(".json")
            th = None
            if sj.exists():
                th = (json.loads(sj.read_text()).get("gap_fit") or {}).get("theta")
            res["folds"].append({"family": fam, "world": name, "fold": k, "c": c, "d": d, "fold_systematic": fsys,
                                 "gap_term": None if th is None else {
                                     "step": th[0], "g1d": ES.gap_at(th, 1.0), "g7d": ES.gap_at(th, 7.0),
                                     "g28d": ES.gap_at(th, 28.0)}})
        r = pt - P
        w = {"family": fam, "world": name, "sys": float(stat(r)), "sys_d1": float(stat(pt - P1)),
             "sys_c0": float(stat(pt - P0)), "sys_cd": float(stat(pt - P10))}
        for kk in agg:
            agg[kk].append(w[kk])
        for j in range(10):
            dec_contrib[j] += stat(np.where(dec == j, r, 0.0)) / len(PT)
        cal_contrib["lt30"] += stat(np.where(cal_lt30, r, 0.0)) / len(PT)
        cal_contrib["ge30"] += stat(np.where(~cal_lt30, r, 0.0)) / len(PT)
        for (a, b), key in zip(gap_bins, gap_contrib):
            gap_contrib[key] += stat(np.where(ctx.gap_rows & (g >= a) & (g < b), r, 0.0)) / len(PT)
        same_part += stat(np.where(ctx.same_rows, r, 0.0)) / len(PT)
        res["worlds"].append(w)
    res["plain_type_mean"] = {k: float(np.mean(v)) for k, v in agg.items()}
    res["decile_contrib"] = dec_contrib.tolist()
    res["cal_rows_contrib"] = cal_contrib
    res["gap_len_contrib_gap_rows"] = gap_contrib
    res["same_rows_contrib"] = same_part
    res["gap_rows_by_len"] = {key: int((ctx.gap_rows & (g >= a) & (g < b)).sum()) for (a, b), key in zip(gap_bins, gap_contrib)}
    fd = [f for f in res["folds"]]
    ds = np.array([f["d"] for f in fd]); fs = np.array([f["fold_systematic"] for f in fd])
    res["fold_sys_vs_d"] = {"corr": float(np.corrcoef(ds, fs)[0, 1]) if ds.std() > 0 else None,
                            "by_d": {str(dv): {"n": int((ds == dv).sum()), "mean_fold_sys": float(fs[ds == dv].mean())}
                                     for dv in sorted(set(ds.tolist()))}}
    gt = [f["gap_term"] for f in fd if f["gap_term"]]
    if gt:
        res["gap_term_summary"] = {k: [float(np.min([x[k] for x in gt])), float(np.median([x[k] for x in gt])),
                                       float(np.max([x[k] for x in gt]))] for k in ("step", "g1d", "g7d", "g28d")}
        res["gap_term_g1d_positive_share"] = float(np.mean([x["g1d"] > 0 for x in gt]))
    # B8: the paired gap-term-off refits, when present
    b8 = {}
    for fam, name in (("plain", "null-a"), ("plain", "s1001")):
        if all((vdir(corpus, "gapoff") / f"{fam}-{name}-f{k}.json").exists() for k in FOLDS):
            seed = dict((n, s) for f, n, s in world_list())[name]
            y, pt = planted(fam, name, seed)
            P = np.full(len(df), np.nan)
            for k in FOLDS:
                P[np.isin(C["users"], C["folds"][k])] = np.load(vdir(corpus, "gapoff") / f"{fam}-{name}-f{k}.npz")["E3"]
            b8[f"{fam}:{name}"] = {"sys_term_off": float(stat(pt - P)),
                                   "sys_registered": [w["sys"] for w in res["worlds"] if w["world"] == name and w["family"] == fam][0]}
    res["B8"] = b8
    (WORK / f"b06diag-{corpus}.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps({k: res[k] for k in ("plain_type_mean", "same_rows_contrib", "gap_len_contrib_gap_rows",
                                          "cal_rows_contrib", "fold_sys_vs_d")}, default=float))
    print(json.dumps({"deciles": [round(x, 5) for x in res["decile_contrib"]], "gap_term": res.get("gap_term_summary"),
                      "B8": b8}, default=float))
    return 0


# ---------------------------------------------------------------- aggregates
def fold_table(corpus, var):
    """Per fold of every fitted world of a corpus-variant: CR d chosen in rounds 1-2, clip share, validity, reuse,
    gap passes; from the fit records (no per-row value)."""
    rows = []
    for jp in sorted(vdir(corpus, var).glob("*-f[0-4].json")):
        r = json.loads(jp.read_text())
        cr = [c for c in r.get("profile_calls", []) if c["rows"] > 0]
        rows.append({"world": r["world"], "fold": r["fold"], "reused": r.get("reused"),
                     "clipped_share": r.get("clipped_share"), "valid": r.get("valid"),
                     "gap_converged": r.get("gap_converged"), "seconds": r.get("seconds"),
                     "cd_old": [c["old"] for c in cr], "cd_new": [c["new"] for c in cr],
                     "split": [c.get("report_only_split") for c in cr],
                     "g": [x.get("g1_retries") or x.get("g2") for x in r.get("gap_passes", [])]})
    return rows


def report():
    out = {"what": "E3 d-grid fix trial (step 1): variants d1 (finer grid), d2 (continuous bounded d), g1/g2 "
                   "(gap-pass stop), on the G6 v2 worlds of spent corpora, A12.2 (e) clauses as drafted; bridge06 "
                   "plain-type near-miss diagnosis",
           "prior": ["out/ledger/prior-e3-dfix.json", "out/ledger/prior-e3-dfix-addendum.json",
                     "out/ledger/prior-e3-dfix-addendum2.json"],
           "script": "e3_dfix.py", "D1_GRID": D1_GRID, "D2_BOUNDS": [D_FLOOR, D_TOP], "G2_FTOL": G2_FTOL}
    for f in ("identity.json", "scan.json"):
        if (WORK / f).exists():
            out[f[:-5]] = json.loads((WORK / f).read_text())
    out["scores"], out["folds"] = {}, {}
    for corpus in ("A", "bridge06", "assist17"):
        for var in VARIANTS:
            sp = WORK / f"score-{corpus}-{var}.json"
            if sp.exists():
                sc = json.loads(sp.read_text())
                sc.pop("folds", None)
                for st in sc.get("sets", {}).values():
                    st["worlds"] = [{k: w.get(k) for k in ("family", "world", "valid", "T", "ci", "covers0",
                                                            "systematic")} for w in st["worlds"]]
                out["scores"][f"{corpus}:{var}"] = sc
            if vdir(corpus, var).exists() and var != "none":
                ft = fold_table(corpus, var)
                if ft:
                    out["folds"][f"{corpus}:{var}"] = ft
    for corpus in ("bridge06", "A", "assist17"):
        bp = WORK / f"b06diag-{corpus}.json"
        if bp.exists():
            out.setdefault("b06diag", {})[corpus] = json.loads(bp.read_text())
    gs = sorted(WORK.glob("gapdump-*-study.json"))
    out["gap_study"] = {p.name: json.loads(p.read_text()) for p in gs}
    OUTJ.parent.mkdir(parents=True, exist_ok=True)
    OUTJ.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("wrote", OUTJ)
    return 0


# ---------------------------------------------------------------- g1's failure: dump the failing gap problem
def gapdump(corpus, fam, name, fold):
    """Re-run one registered fit (no variant, skip_rivals) and save fit_gap's inputs on every non-converged pass to
    <scratch>/dfix/gapdump-<...>-p<i>.npz, to study why the retry from the last iterate also stops ABNORMAL."""
    C = bind(corpus)
    import estimator as ES
    fold = int(fold)
    seed = dict((n, s) for f, n, s in world_list())[name]
    y, pt = planted(fam, name, seed)
    te = np.isin(C["users"], C["folds"][fold])
    orig = ES.fit_gap
    k = [0]

    def fg(m, v, x, it, yy, w, a, b, c, d, beta, B, theta0):
        th, info = orig(m, v, x, it, yy, w, a, b, c, d, beta, B, theta0)
        k[0] += 1
        if not info["converged"]:
            sel = np.flatnonzero(np.asarray(w, bool) & (B.any(1)))
            np.savez_compressed(WORK / f"gapdump-{corpus}-{fam}-{name}-f{fold}-p{k[0]}.npz", m=m[sel], v=v[sel],
                                x=x[sel], y=yy[sel], a=a[it[sel]], b=b[it[sel]], c=c[it[sel]], d=d[it[sel]],
                                beta=beta, B=B[sel], theta0=np.asarray(theta0, float), theta=th)
        return th, info
    restore = install(None)
    ES.fit_gap = fg
    try:
        C["PF"].run_e3(C["df"], y, te, C["F2"].GAP_FORM, arms=False, variant="cur")
    finally:
        ES.fit_gap = orig
        restore()
    print("dumped", k[0], "passes")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    WORK.mkdir(parents=True, exist_ok=True)
    if a[0] == "id":
        sys.exit(identity())
    if a[0] == "fit":
        sys.exit(fit(*a[1:6]))
    if a[0] == "pool":
        sys.exit(pool(a[1], a[2]))
    if a[0] == "scoreworld":
        sys.exit(scoreworld(*a[1:5]))
    if a[0] == "scoreall":          # every world of a corpus-variant in one process (g1/g2: mostly registered fits)
        bind(a[1])
        for fam, name, _ in world_list():
            if not (vdir(a[1], a[2]) / f"world-{fam}-{name}.json").exists():
                vdir(a[1], a[2]).mkdir(parents=True, exist_ok=True)
                scoreworld(a[1], a[2], fam, name, delete=False)
        sys.exit(score(a[1], a[2]))
    if a[0] == "score":
        sys.exit(score(a[1], a[2]))
    if a[0] == "scan":
        sys.exit(scan())
    if a[0] == "script":            # a working copy analysis run inside the pool's process limit
        import runpy
        sys.argv = a[1:]
        runpy.run_path(a[1], run_name="__main__")
        sys.exit(0)
    if a[0] == "gapdump":
        sys.exit(gapdump(*a[1:5]))
    if a[0] == "report":
        sys.exit(report())
    if a[0] == "b06diag":
        sys.exit(b06diag(*(a[1:2] or ["bridge06"])))
    raise SystemExit(__doc__)
