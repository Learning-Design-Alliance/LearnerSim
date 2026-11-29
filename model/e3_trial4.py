"""E3 trial 4 (next step; 12-13 Nov 2026): set E3's slip asymptote d by how often an item is seen, so that d3's
cure on frequently seen items is kept without lifting rarely seen items to the frequent items' asymptote; and,
report only, diagnose why E3 reads the session-start drop low at every gap on GAP_DROP_OBS world.

Records (each committed before what it governs):
  step 0 expectation  out/ledger/prior-e3-trial4-step0.json (before the step-0 runs)
  step 0 result       out/audit/e3-trial4-step0-2026-11-12.json (before the variants are designed)
  prior and design    out/ledger/prior-e3-trial4.json (alone, before any variant fit or long-gap run)
  write-up            out/audit/e3-trial4-2026-11-12.md; aggregates out/audit/e3-trial4-2026-11-12.json

Step 0 (diagnosis, SPARSE_ITEMS only): d3 alone and h1 alone (each with g2, e3_dfix2.install unchanged), seeds 0, 1,
39, 40 x OBS 0, 1, read against the committed flown Part M cells (out/estimator/recovery-partm-2026-11-10.json) and
trial 3's d3+h1 cells (out/audit/e3-dfix3-trial-2026-11-11.json), with trial 3's H5 reading unchanged.

Step 0 result (committed ebedacdb before this design): the harm is d3's. d3 alone raises |bias| over flown by more
than .02 in all 8 high-count cells and equals trial 3's d3+h1 to .0003; h1 alone equals flown to .0003 (bias), .0006
(cov80) and passes. The registered CR d there is .95-.97 and d3 lifts it to .99.

THE VARIANTS (design, fixed before any variant fit; prior out/ledger/prior-e3-trial4.json):
  common  estimator.calibrate's own source compiled into estimator's namespace with one line changed (hooked_calibrate):
          after each round's (c, d) profile the per-item d passes through a hook; with the identity hook it is the
          pinned calibrate bitwise (calcheck, on a recovery world: a, b, c, d, beta, gap theta, meta). c and the
          registered d are profiled exactly as pinned; d_freq is d3's d (e3_dfix2._d_at at that c over GRID_D on the
          format group's rows whose item has >= 30 stage 1-2 calibration rows; under 200 such rows, the registered d).
          Then e3_dfix2.install('h1') on top: h1 and g2 as d3+h1 ran (h1 is kept: step 0 shows it inert in the
          sparse-item world, and it is half of the pair whose corpus results the variants try to keep).
  s30h1   items with n_i >= 30 rows take d_freq; items with fewer (or none) keep the registered d.
  k30h1   d_i = d_reg + (d_freq - d_reg) n_i / (n_i + 30).
  30      not tuned on any G6 outcome: estimator.calibrate's own pooling line (< 30 rows -> component centre in stage 3),
          the line SPARSE_ITEMS was designed and reported against (world.py: share of rows on variants under 30
          calibration rows), and d3's registered threshold. The shrinkage constant is the same 30.
  Where d_freq equals the registered d in every call (assist17; Part L, GAP_DROP and SLOPE_HET in trial 3), both
  variants are h1's fit and so d3+h1's: same inputs, same code.

Modes:
  job WT SEED OBS ARM[,ARM...]   one recovery world (estimator_recovery.build_cache; world tags as e3_dfix3.WT) and
                                 each arm through estimator_recovery.run_partj with the flown options (item_pool eb 1,
                                 gap_term step+dose@all); per arm a compact record -> out/e3-trial4/runs/
                                 <wt>-<arm>-seed<S>-obs<O>.json.gz: the job json (model, diagnostics, gap fit), the
                                 profile calls and gap passes, and per world (W0, W1off, W2) and answer-count bin the
                                 per-learner sums the Part L/M cells are made of (count, 50/80/95% coverage hits,
                                 summed error; per learner at 16-31 and 32+),
                                 with the all-claims false-mastery counts. No per-claim row leaves the
                                 job. Run on a rented pool worker (`rent.py submit`) or locally.
  smoke                          EST_SMOKE world, arms flown and d3: the compact reader against
                                 estimator_recovery_flown.cells on the same rows (equal to 1e-12, intervals exactly)
  score-step0                    the step-0 reading -> out/audit/e3-trial4-step0-2026-11-12.json
  calcheck                       the hooked calibrate (identity hook) against the pinned one, bitwise (EST_SMOKE world)
  cfit CORPUS FAM NAME FOLD VAR  one G6 v2 corpus fit with a variant (e3_dfix2.fit's procedure; records in
                                 e3_dfix2.vdir(CORPUS, VAR), read by e3_dfix2.scoreworld / score unchanged)
  cpool JOBFILE [WORKERS]        local queue of cfit lines with scoring, futility and memory/disk waits
  d2 scoreworld|score ...        e3_dfix2's scorers, unchanged
  score-rec                      H5 SPARSE_ITEMS per variant, the reuse check and the long-gap diagnosis ->
                                 out/audit/e3-trial4-rec-2026-11-12.json

Arms: also s30h1, k30h1 (the variants) and flownlg (flown E3 unchanged, with the long-gap spies of install_lgdiag).

Arms: flown (nothing patched), d3, h1, d3h1 (e3_dfix2.install with the rival stubs taken back out: the recovery
harness evaluates E1/E2 beside E3, as e3_dfix3.job_rec).

DATA: the recovery jobs read no corpus: the simulator's worlds only. The corpus fits (cfit, cpool) read spent half A,
bridge06 and assist17 through e3_dfix2 / e3_dfix (diag/g6_v2_screen.setup, flight2.g6_cache; their docstrings name the
terms: DataShop research use, no redistribution; ASSISTments 2017 analysis only; their refusals apply, nothing under
half B), planted outcomes only, locally only (never on a rented machine). Per-row predictions stay in the working copy
and are deleted once scored; out/ gets aggregates only. Nice 15 locally, one thread per process.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
DATE = "2026-11-12"
RUNS = HERE / "out" / "e3-trial4" / "runs"
WORK = Path(os.environ.get("E3T4_WORK", "/tmp/e3t4"))
os.environ["DFIX3_REC"] = str(WORK)
FLOWN_TAG = "-pooleb1-gapstepdose-all"
WORLDS3 = ("W0", "W1off", "W2")
VARIANTS = ("s30h1", "k30h1")
HI = ("16-31", "32+")


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ---------------------------------------------------------------- arms
def install_arm(arm):
    """Patch estimator for `arm`; returns a restore function. flown: nothing."""
    import estimator as ES
    import e3_dfix2 as D2
    if arm == "flown":
        return lambda: None
    if arm == "flownlg":
        return install_lgdiag()
    assert arm in ("d3", "h1", "d3h1") or arm[:3] in ("s30", "k30"), arm
    rivals = (ES.fit_bkt, ES.fit_elo_c)
    restore = install_variant(arm) if arm[:3] in ("s30", "k30") else D2.install(arm)
    ES.fit_bkt, ES.fit_elo_c = rivals              # the rival stubs out: the harness evaluates E1/E2 too
    return restore


# ---------------------------------------------------------------- d by item frequency (the variants; design in the prior)
FREQ_N = 30          # calibration rows: estimator's item_pool line (< 30 rows -> component centre) and d3's threshold
SHRINK_K = 30        # k30: an item's weight on the frequent-item d is n / (n + 30)
CAL_TARGET = ("        c = np.where(mc, cm, cc)\n        d = np.where(mc, dm, dc)\n")
CAL_HOOKED = ("        c = np.where(mc, cm, cc)\n        d = _T4_HOOK(np.where(mc, dm, dc), mc, at, eta, rd, cm, dm, cc, dc)\n")
T4STATE: dict = {}


def hooked_calibrate(ES):
    """estimator.calibrate's own source with one line changed: after each round's (c, d) profile, d passes through
    estimator._T4_HOOK (identity unless a variant sets it). Compiled into estimator's namespace, so every other name
    resolves as the pinned function's does (including patches e3_dfix2.install makes)."""
    import __future__
    import inspect
    src = inspect.getsource(ES.calibrate)
    assert src.count(CAL_TARGET) == 1, "calibrate's d line not found exactly once"
    code = compile(src.replace(CAL_TARGET, CAL_HOOKED), ES.__file__, "exec",
                   flags=__future__.annotations.compiler_flag, dont_inherit=True)
    ns: dict = {}
    exec(code, ES.__dict__, ns)
    return ns["calibrate"]


def freq_hook(rule):
    """Per format group (MC rows, CR rows): c and the registered d as profiled; d_freq = the pinned profile's d at that
    c on the group's rows whose item has >= FREQ_N stage 1-2 rows (e3_dfix2._d_at, GRID_D, d > c; fewer than 200 such
    rows: d_freq = registered d, as d3). Items of the group get s30: d_freq if n_i >= FREQ_N else the registered d;
    k30: d_reg + (d_freq - d_reg) n_i / (n_i + SHRINK_K). Every call recorded in T4STATE['calls'] in e3_dfix2's
    profile-call shape (rows, old = registered (c, d), new = (c, d_freq)) plus the item-weighted mean d."""
    import estimator as ES
    import e3_dfix2 as D2

    def hook(dvec, mc, at, eta, rd, cm, dm, cc, dc):
        I = len(dvec)
        n_i = np.bincount(at.i, None, I)
        L = ES.sigmoid(eta)
        rows_mc = mc[at.i]
        d = np.asarray(dvec, float).copy()
        for grp, items, cg, dg in ((rows_mc, mc, cm, dm), (~rows_mc, ~mc, cc, dc)):
            if not grp.any():
                continue
            sel = grp & (n_i[at.i] >= FREQ_N)
            d_freq = D2._d_at(L, at.y, sel, cg, ES.GRID_D) if sel.sum() >= D2.MIN_FREQ_ROWS else None
            rec = {"round": int(rd), "group": "MC" if items is mc else "CR", "rows": int(grp.sum()),
                   "freq_rows": int(sel.sum()), "old": [float(cg), float(dg)],
                   "new": [float(cg), float(dg if d_freq is None else d_freq)], "fallback": d_freq is None}
            if d_freq is not None and d_freq != dg:
                if rule == "s30":
                    di = np.where(n_i >= FREQ_N, d_freq, dg)
                else:
                    di = dg + (d_freq - dg) * n_i / (n_i + SHRINK_K)
                d = np.where(items, di, d)
            w = grp
            rec["row_mean_d"] = float(d[at.i[w]].mean())
            rec["rows_at_freq_d"] = float((np.abs(d[at.i[w]] - rec["new"][1]) < 1e-12).mean())
            T4STATE.setdefault("calls", []).append(rec)
        return d
    return hook


def install_variant(arm):
    """s30, k30, s30h1, k30h1: the hooked calibrate with the frequency rule, then e3_dfix2.install('h1') (h1 + g2)
    or install('g2') (g2 only: no d3, no h1) on top, so its calibrate wrapper (the item index d3 needs) and gap
    patches wrap this one. Returns the restore function."""
    import estimator as ES
    import e3_dfix2 as D2
    rule, h1 = arm[:3], arm.endswith("h1")
    assert rule in ("s30", "k30") and arm in (rule, rule + "h1"), arm
    T4STATE.clear()
    orig = ES.calibrate
    ES._T4_HOOK = freq_hook(rule)
    ES.calibrate = hooked_calibrate(ES)
    restore_d2 = D2.install("h1" if h1 else "g2")

    def restore():
        restore_d2()
        ES.calibrate = orig
        del ES._T4_HOOK
    return restore


def calcheck():
    """The hooked calibrate with the identity hook against the pinned calibrate on the smoke world (EST_SMOKE):
    every array of the model bitwise equal."""
    import e3_dfix3 as T3
    import estimator as ES
    ER = T3.rec_setup("sparseitems")
    if not T3.cache_file("sparseitems", 0, 0).exists():
        ER.build_cache(0, 0)
    res, captured = {}, {}
    orig = ES.calibrate

    def spy(*a, **k):
        captured["args"], captured["kw"] = a, k
        return orig(*a, **k)
    ES.calibrate = spy
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all")
    try:
        ER.run_partj(0, 0)
    finally:
        ES.calibrate = orig
    a, k = captured["args"], dict(captured["kw"])
    k["log"] = lambda *_: None
    m1 = orig(*a, **k)
    ES._T4_HOOK = lambda dvec, *r: dvec
    m2 = hooked_calibrate(ES)(*a, **k)
    del ES._T4_HOOK
    for f in ("a", "b", "c", "d"):
        res[f] = np.asarray(getattr(m1, f)).tobytes() == np.asarray(getattr(m2, f)).tobytes()
    res["beta"] = m1.beta == m2.beta
    res["gap_theta"] = list(m1.meta["gap"]) == list(m2.meta["gap"])
    res["meta_cd"] = all(m1.meta[x] == m2.meta[x] for x in ("mc_c", "mc_d", "cr_c", "cr_d"))
    res["identical"] = all(res.values())
    print(json.dumps(res))
    return 0 if res["identical"] else 3


# ---------------------------------------------------------------- long-gap diagnosis (report only)
LGD_EDGES = ((1 / 24, 0.5, "same day (1 h-12 h)"), (0.5, 1.5, "1"), (1.5, 3.5, "2-3"), (3.5, 7.5, "4-7"),
             (7.5, 1e9, "8+"))


def _lgd_table(m, v, x, it, y, w, a, b, c, d, beta, B, gd, theta):
    """On the gap pass's rows, per bin of E3's own elapsed gap (days): rows, mean answer, E3's mean P with its fitted
    gap offset (P_on) and without it (P_off), the offset g in state units, the attenuated slope a kappa, and three
    answer-logit drops: implied = logit(mean P_off) - logit(mean P_on) (what E3's term predicts, the scale of the
    world's realised drop), needed = logit(mean P_off) - logit(mean y) (what the answers ask of E3's baseline), and
    residual = logit(mean P_on) - logit(mean y). Rows without a return (zero basis row) as one more line."""
    import math
    import estimator as ES
    lg = lambda p: math.log(p / (1 - p))
    W = np.asarray(w, bool)
    ret = B.any(1)
    out = {}
    for lo, hi, nm in LGD_EDGES + ((None, None, "no return"),):
        sel = np.flatnonzero(W & ~ret) if lo is None else np.flatnonzero(W & ret & (gd >= lo) & (gd < hi))
        if len(sel) == 0:
            out[nm] = {"rows": 0}
            continue
        ai = a[it[sel]]
        kk = ai / np.sqrt(1 + math.pi * ai * ai * np.maximum(v[sel], 0) / 8)
        z0 = m[sel] + beta * x[sel] - b[it[sel]]
        h = B[sel] @ np.asarray(theta, float)
        ci, di = c[it[sel]], d[it[sel]]
        Pon = ci + (di - ci) * ES.sigmoid(kk * (z0 - h))
        Poff = ci + (di - ci) * ES.sigmoid(kk * z0)
        my, mon, moff = float(y[sel].mean()), float(Pon.mean()), float(Poff.mean())
        out[nm] = {"rows": int(len(sel)), "gap_median": float(np.median(gd[sel])), "mean_y": my, "mean_P_on": mon,
                   "mean_P_off": moff, "g_mean": float(h.mean()), "a_kappa_mean": float(kk.mean()),
                   "dP_ddrop_mean": float(((di - ci) * ES.sigmoid(kk * z0) * (1 - ES.sigmoid(kk * z0)) * kk).mean()),
                   "implied": lg(moff) - lg(mon), "needed": lg(moff) - lg(my), "residual": lg(mon) - lg(my)}
    return out


def install_lgdiag():
    """flown E3 with two spies: estimator.gap_basis keeps its last input (calibrate's gap days, computed just before
    each gap pass), and estimator.fit_gap (pinned, unchanged) is followed, on every pass, by the bin table above at
    the pass's theta, and (report only) by the same table at the theta the pinned fit_gap returns with GAP_PRIOR_SD 10
    instead of 1. Nothing the fit uses is changed: the pass returns the pinned theta and info."""
    import estimator as ES
    og, of = ES.gap_basis, ES.fit_gap
    T4STATE.clear()
    T4STATE["lgd"] = []

    def gap_basis(g):
        T4STATE["gd"] = np.asarray(g, float)
        return og(g)

    def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0):
        th, info = of(m, v, x, it, y, w, a, b, c, d, beta, B, theta0)
        gd = np.nan_to_num(T4STATE["gd"], nan=-1.0)
        assert len(gd) == len(y)
        rec = {"theta": [float(t) for t in th], "table": _lgd_table(m, v, x, it, y, w, a, b, c, d, beta, B, gd, th)}
        sd0 = ES.GAP_PRIOR_SD
        try:
            ES.GAP_PRIOR_SD = 10.0
            th10, i10 = of(m, v, x, it, y, w, a, b, c, d, beta, B, theta0)
        finally:
            ES.GAP_PRIOR_SD = sd0
        rec["prior_sd10"] = {"theta": [float(t) for t in th10], "converged": i10["converged"],
                             "table": _lgd_table(m, v, x, it, y, w, a, b, c, d, beta, B, gd, th10)}
        hist, edges = np.histogram(np.log10(np.maximum(gd[gd > 0], 1e-4)), bins=np.arange(-4, 3.01, 0.125))
        rec["gap_log10_hist"] = {"edges": edges.tolist(), "n": hist.tolist()}
        T4STATE["lgd"].append(rec)
        return th, info
    ES.gap_basis, ES.fit_gap = gap_basis, fit_gap

    def restore():
        ES.gap_basis, ES.fit_gap = og, of
    return restore


# ---------------------------------------------------------------- compact per-learner sums
def compact_world(z, wn):
    """Per answer-count bin (1..6 of estimator_recovery.BINS): learners and their count, coverage hits, summed error;
    and the all-claims false-mastery counts (estimator_recovery_flown.fm on E3)."""
    import estimator_recovery as R
    g = lambda k: z[f"{wn}_{k}"]
    n, s, l = g("n"), g("s_star"), g("l")
    b = R.bin_of(n)
    err = g("E3_mean") - s
    cov = {lv: ((g(f"E3_lo{lv}") <= s) & (s <= g(f"E3_hi{lv}"))).astype(float) for lv in (50, 80, 95)}
    out = {"bins": {}}
    for j in range(1, len(R.BINS)):
        sel = b == j
        nm = R.BIN_NAMES[j]
        rec = {"tot": {"cnt": int(sel.sum()), "err": float(err[sel].sum()),
                       **{f"c{lv}": float(cov[lv][sel].sum()) for lv in (50, 80, 95)}}}
        if nm in HI:                           # per learner, for the learner bootstrap
            u, inv = np.unique(l[sel], return_inverse=True)
            rec.update({"l": u.tolist(), "cnt": np.bincount(inv, None, len(u)).tolist(),
                        "err": np.bincount(inv, err[sel], len(u)).tolist(),
                        "c80": np.bincount(inv, cov[80][sel], len(u)).tolist()})
        out["bins"][nm] = rec
    if wn != "W0":
        y, P = g("crit30"), g("E3_P")
        ok = ~np.isnan(y)
        hi = P[ok] >= 0.95
        out["fm"] = {"n": int(ok.sum()), "n_hi": int(hi.sum()), "n_hi_wrong": int((y[ok][hi] == 0).sum())}
    return out


def pooled_cells(recs, seeds):
    """Cells of one (world set, arm, OBS, world) from compact records {seed: world-record}: per bin n, cov50/80/95,
    bias, coverage_below/above; at 16-31 and 32+ the learner-bootstrap 95% intervals of cov80 and bias exactly as
    estimator_recovery_flown.boot draws them (same groups, same seed, same B); all-claims false mastery."""
    import estimator_recovery as R
    import estimator_recovery_flown as F
    out = {"bins": {}}
    for j in range(1, len(R.BINS)):
        nm = R.BIN_NAMES[j]
        T = {k: sum(recs[s]["bins"][nm]["tot"][k] for s in seeds) for k in ("cnt", "err", "c50", "c80", "c95")}
        N = T["cnt"]
        if N < 2:
            out["bins"][nm] = {"n": int(N)}
            continue
        c = {"n": int(N), "bias": float(T["err"] / N)}
        for lv in (50, 80, 95):
            c[f"cov{lv}"] = float(T[f"c{lv}"] / N)
        c["coverage_below"] = [lv for lv in (50, 80, 95) if c[f"cov{lv}"] < R.COVER[lv][0]]
        c["coverage_above"] = [lv for lv in (50, 80, 95) if c[f"cov{lv}"] > R.COVER[lv][1]]
        if nm in HI:
            keys = np.array([s * 10 ** 6 + x for s in seeds for x in recs[s]["bins"][nm]["l"]], float)
            cat = lambda k: np.array([x for s in seeds for x in recs[s]["bins"][nm][k]], float)
            Dk, al = {"seedkey": keys}, np.ones(len(keys), bool)
            c["cov80_ci"] = F.boot(Dk, al, cat("c80"), cat("cnt"), j)
            c["bias_ci"] = F.boot(Dk, al, cat("err"), cat("cnt"), j)
        out["bins"][nm] = c
    if all("fm" in recs[s] for s in seeds):
        hi = sum(recs[s]["fm"]["n_hi"] for s in seeds)
        wr = sum(recs[s]["fm"]["n_hi_wrong"] for s in seeds)
        out["false_mastery_all"] = wr / hi if hi else None
    return out


# ---------------------------------------------------------------- one world, its arms
def run_file(wt, arm, seed, obs):
    return RUNS / f"{wt}-{arm}-seed{seed}-obs{obs}.json.gz"


FIX1_ALLDOM = "SIT_TIME=1,SIT_SCHED=1,SIT_MASS=1,SIT_DOMS=4,SIT_LEN_MED=100.7"   # realism fix 1's alldom arm
EXTRA_WT = {"fx": FIX1_ALLDOM, "fxlg": FIX1_ALLDOM + ",GAP_DROP_OBS=1"}           # off and on worlds for the long gap


def job(wt, seed, obs, arms):
    import e3_dfix3 as T3
    T3.WT.update(EXTRA_WT)
    import estimator as ES
    import e3_dfix2 as D2
    seed, obs = int(seed), int(obs)
    arms = arms.split(",")
    ER = T3.rec_setup(wt)
    RUNS.mkdir(parents=True, exist_ok=True)
    todo = [a for a in arms if not run_file(wt, a, seed, obs).exists()]
    if not todo:
        log("all present")
        return 0
    t0 = time.time()
    if not T3.cache_file(wt, seed, obs).exists():
        ER.build_cache(seed, obs)
    log("cache", wt, seed, obs, round(time.time() - t0), "s")
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all")
    base_tag = ER._flown_tag
    for arm in todo:
        t1 = time.time()
        ER._flown_tag = lambda a=arm: base_tag() + f"-t4{a}"
        D2.STATE.clear()
        restore = install_arm(arm)
        try:
            ER.run_partj(seed, obs)
        finally:
            restore()
        wtag, tg = ER.world_tag(), ER._flown_tag()
        src_rows = WORK / f"rows-partj{tg}{wtag}-seed{seed}-obs{obs}.npz"
        src_job = ER.OUT / ("partm" if wtag else "partl") / f"job{tg}{wtag}-seed{seed}-obs{obs}.json"
        z = np.load(src_rows)
        calls = T4STATE.get("calls") if arm[:3] in ("s30", "k30") else D2.STATE.get("calls")
        rec = {"world": wt, "override": T3.WT[wt], "arm": arm, "seed": seed, "obs": obs,
               "job": json.loads(src_job.read_text()),
               "profile_calls": calls if arm != "flown" else None,
               "gap_passes": D2.STATE.get("gap") if arm != "flown" else None,
               "worlds": {wn: compact_world(z, wn) for wn in WORLDS3},
               "lg_diag": T4STATE.get("lgd") if arm == "flownlg" else None,
               "seconds": round(time.time() - t1)}
        del z
        src_rows.unlink()
        src_job.unlink()
        import gzip
        run_file(wt, arm, seed, obs).write_bytes(gzip.compress(json.dumps(rec, default=float).encode()))
        log("done", wt, arm, seed, obs, rec["seconds"], "s")
        ER._flown_tag = base_tag
    T3.cache_file(wt, seed, obs).unlink()
    return 0


# ---------------------------------------------------------------- corpus fits (G6 v2, A12.2 (e) unchanged)
def cfit(corpus, fam, name, fold, var):
    """One G6 v2 fit with a variant, exactly as e3_dfix2.fit (the same binding, planted outcome, fold, run_e3 call and
    record fields), with install_variant in place of e3_dfix2.install: the rival stubs stay in (skip_rivals, as every
    trial's corpus fits). Record and per-row E3 -> e3_dfix2.vdir(corpus, var), so e3_dfix2.scoreworld and score read
    it unchanged."""
    import e3_dfix as D
    import e3_dfix2 as D2
    C = D.bind(corpus)
    fold = int(fold)
    stem = D2.vdir(corpus, var) / f"{fam}-{name}-f{fold}"
    if stem.with_suffix(".json").exists():
        print("present", stem)
        return 0
    stem.parent.mkdir(parents=True, exist_ok=True)
    seed = D2.seed_of(name)
    df, PF, F2 = C["df"], C["PF"], C["F2"]
    y, pt = D.planted(fam, name, seed)
    te = np.isin(C["users"], C["folds"][fold])
    code0 = F2.code_hashes()
    t0 = time.time()
    restore = install_variant(var)
    try:
        out, fitted, integ = PF.run_e3(df, y, te, F2.GAP_FORM, arms=False, variant="cur")
    finally:
        restore()
    calls = T4STATE.get("calls", [])
    rec = {"corpus": corpus, "world": [fam, name], "seed": seed, "fold": fold, "var": var, "tag": None,
           "seconds": round(time.time() - t0), "world_sha256": D.GV.world_sha(y, pt),
           "code_sha256": code0, "code_sha256_end": F2.code_hashes(), "profile_calls": calls,
           "gap_passes": D2.STATE.get("gap", []),
           "maxrss_mb": round(__import__("resource").getrusage(__import__("resource").RUSAGE_SELF).ru_maxrss / 1024)}
    rec.update({k: integ.get(k) for k in ("clipped_share", "valid", "gap_converged", "gap_iterations", "all_finite",
                                          "error", "n_test_rows")})
    live = [c for c in calls if c["rows"] > 0]
    rec["profile_matched"] = bool(live) and all(c["old"] == c["new"] for c in live)
    rec["gap_theta"] = (fitted.get("gap_fit") or {}).get("theta")
    if out is not None:
        assert np.array_equal(out["rows"], np.flatnonzero(te))
        np.savez_compressed(stem.with_suffix(".npz"), E3=out["E3"])
    stem.with_suffix(".json").write_text(json.dumps(rec, default=float))
    print(json.dumps({k: rec.get(k) for k in ("world", "fold", "var", "seconds", "clipped_share", "valid",
                                              "gap_converged", "profile_matched")}
                     | {"cd": [(c["group"], c["old"], c["new"], round(c["row_mean_d"], 4)) for c in live]},
                     default=float), flush=True)
    return 0


def cpool(jobfile, workers=2):
    """Local queue of 'CORPUS FAM NAME FOLD VAR' lines, `workers` at nice 15, each waiting for 2.5 GB available (a fit peaks under 0.9 GB) and
    1 GB free on /; a world is scored (e3_dfix2.scoreworld) once its 5 folds are in, its per-row predictions then
    deleted, and the corpus's clauses re-scored (e3_dfix2.score). Futility (trial 2's rule, unchanged): once more than
    one judged world of a corpus and variant is invalid, its remaining lines are skipped. STOP in the work folder
    (WORK/STOP) ends the queue after the running units."""
    import shutil
    import subprocess
    import threading
    import e3_dfix2 as D2
    lock, taken = threading.Lock(), set()
    stopf = WORK / "STOP"
    WORK.mkdir(parents=True, exist_ok=True)

    def mem_gb():
        for l in open("/proc/meminfo"):
            if l.startswith("MemAvailable:"):
                return int(l.split()[1]) / 2 ** 20
        return 0.0

    def futile(corpus, var):
        """More than one invalid judged world on this corpus, or a blocking clause already failed for this variant on
        half A or bridge06 (the variant then FAILS; its remaining fits are dropped)."""
        bad = set()                     # a world is invalid once any of its folds fails C7 (score_preflight2._c7)
        for p in D2.vdir(corpus, var).glob("*-f[0-4].json"):
            r = json.loads(p.read_text())
            gc = r.get("gap_converged")
            if not (r.get("all_finite") and r.get("clipped_share", 1) <= 0.10 and not r.get("error")
                    and (gc is None or (len(gc) > 0 and all(gc)))):
                bad.add(tuple(r["world"]))
        if len(bad) > 1:
            return True
        for c in ("A", "bridge06"):
            sp = D2.WORK / f"score-{c}-{var}.json"
            if sp.exists() and "FAIL" in json.loads(sp.read_text()).get("verdict", ""):
                return True
        return False

    def nxt():
        with lock:
            for l in Path(jobfile).read_text().splitlines():
                l = l.strip()
                if not l or l.startswith("#") or l in taken:
                    continue
                k = l.split()
                if futile(k[0], k[4]):
                    continue
                taken.add(l)
                return k
        return None

    def run(args):
        p = subprocess.run(["nice", "-n", "15", sys.executable, __file__, *args], capture_output=True, text=True)
        return (p.stdout.strip().splitlines() or [""])[-1][:400] + f" exit {p.returncode}" + (
            " " + p.stderr[-500:] if p.returncode else "")

    def worker(i):
        while not stopf.exists():
            if shutil.disk_usage("/").free < 2 ** 30 or mem_gb() < 2.5:
                time.sleep(60)
                continue
            k = nxt()
            if k is None:
                return
            t0 = time.time()
            r = run(["cfit", *k])
            corpus, fam, name, fold, var = k
            done = all((D2.vdir(corpus, var) / f"{fam}-{name}-f{f}.json").exists() for f in range(5))
            wp = D2.vdir(corpus, var) / f"world-{fam}-{name}.json"
            if done and not wp.exists():
                with lock:
                    r += " || " + run(["d2", "scoreworld", corpus, var, fam, name])
                    if wp.exists():
                        for f in range(5):
                            z = D2.vdir(corpus, var) / f"{fam}-{name}-f{f}.npz"
                            if z.exists():
                                z.unlink()
                    r += " || " + run(["d2", "score", corpus, var])
            log(f"w{i}", " ".join(k), f"{time.time() - t0:.0f}s", r)
            time.sleep(20)
    ts = [threading.Thread(target=worker, args=(i,)) for i in range(int(workers))]
    for t in ts:
        t.start()
        time.sleep(30)
    for t in ts:
        t.join()
    return 0


# ---------------------------------------------------------------- reading
def _clip(j):
    return {wn: j[wn]["diag"]["sites_clipped"]["E3"] / j[wn]["diag"]["answers"] for wn in WORLDS3}


def read_set(wt, arm, seeds, runs=RUNS):
    """Per (world, OBS) pooled cells and per-job facts for one arm on one world set; None while incomplete."""
    recs = {}
    for s in seeds:
        for o in (0, 1):
            p = runs / f"{wt}-{arm}-seed{s}-obs{o}.json.gz"
            if not p.exists():
                return None
            import gzip
            recs[(s, o)] = json.loads(gzip.decompress(p.read_bytes()))
    out = {"jobs": {}, "cells": {}}
    for (s, o), r in recs.items():
        j = r["job"]
        calls = [c for c in (r.get("profile_calls") or []) if c["rows"] > 0]
        out["jobs"][f"seed {s} obs {o}"] = {
            "clip": _clip(j), "gap_converged": all(p_["converged"] for p_ in j["model"]["gap_fit"]["passes"]),
            "gap_theta": j["model"]["gap_fit"]["theta"], "cd": [j["model"][k] for k in ("mc_c", "mc_d", "cr_c", "cr_d")],
            "profile": [(c["old"], c["new"]) for c in calls] or None,
            "profile_matched": (all(c["old"] == c["new"] for c in calls) if calls else None),
            "seconds": r["seconds"]}
    for o in (0, 1):
        for wn in WORLDS3:
            out["cells"][f"{wn} / OBS {o}"] = pooled_cells({s: recs[(s, o)]["worlds"][wn] for s in seeds}, seeds)
    return out


def h5_feature(R, ref, label):
    """Trial 3's H5 clause reading (e3_dfix3.score_h5) for one feature: every (world, OBS, 16-31 / 32+) cell's cov80
    and |bias| change against the committed flown cell, all-claims false mastery, clipping, gap convergence, and the
    Part M miss string (e3_dfix3._partm_string) not worse."""
    import e3_dfix3 as T3
    fails, rows = [], []
    for key, r in ref["worlds"].items():
        cb = R["cells"][key]["bins"]
        for nm in HI:
            h, c = r["hi"][nm], cb[nm]
            dc, da = c["cov80"] - h["cov80"], abs(c["bias"]) - abs(h["bias"])
            rows.append({"cell": f"{key} {nm}", "cov80": c["cov80"], "cov80_flown": h["cov80"], "d_cov80": dc,
                         "cov80_ci": c.get("cov80_ci"), "bias": c["bias"], "bias_flown": h["bias"],
                         "d_absbias": da, "bias_ci": c.get("bias_ci")})
            if dc < -0.02:
                fails.append(f"cov80 {key} {nm} {c['cov80']:.3f} vs {h['cov80']:.3f}")
            if da > 0.02:
                fails.append(f"|bias| {key} {nm} {c['bias']:+.3f} vs {h['bias']:+.3f}")
        if not key.startswith("W0"):
            dfm = R["cells"][key]["false_mastery_all"] - r["false_mastery_all"]
            rows.append({"cell": f"{key} false mastery", "fm": R["cells"][key]["false_mastery_all"],
                         "fm_flown": r["false_mastery_all"], "d": dfm})
            if dfm > 0.02:
                fails.append(f"false mastery {key} up {dfm:+.3f}")
    flown_clip = set(ref.get("clipped_over_10pct") or [])
    for jk, v in R["jobs"].items():
        for wn in WORLDS3:
            if v["clip"][wn] > 0.10 and not any(c.startswith(f"{jk} {wn}:") for c in flown_clip):
                fails.append(f"clipped {jk} {wn} {v['clip'][wn]:.3f} (flown under .10)")
        if not v["gap_converged"]:
            fails.append(f"gap pass not converged {jk}")
    kinds = T3._partm_string(R, ref)
    code = {"(a)": "coverage", "(b)": "bias", "(c)": "false-mastery", "(d)": "clipping"}
    fk = sorted({code[m[:3]] for m in ref.get("miss_clauses", []) if m[:3] in code})
    if len(kinds) > len(fk) or not set(kinds) <= set(fk):
        fails.append(f"verdict worse: {label} misses {kinds} vs flown {fk}")
    return {"pass": not fails, "fails": fails, "rows": rows, "jobs": R["jobs"], "miss_kinds": kinds,
            "miss_kinds_flown": fk}


def score_step0():
    seeds = (0, 1, 39, 40)
    ref = json.loads((HERE / "out" / "estimator" / "recovery-partm-2026-11-10.json").read_text())["features"]["SPARSE_ITEMS"]
    t3 = json.loads((HERE / "out" / "audit" / "e3-dfix3-trial-2026-11-11.json").read_text())["score-rec"]["H5"][
        "features"]["SPARSE_ITEMS"]
    t3rows = {r["cell"]: r for r in t3["rows"]}
    out = {"what": "E3 trial 4 step 0: d3 alone and h1 alone (each with g2) on SPARSE_ITEMS, seeds 0, 1, 39, 40 x OBS "
                   "0, 1, read with trial 3's H5 rule against the committed flown Part M cells; d3+h1 from trial 3",
           "expectation": "out/ledger/prior-e3-trial4-step0.json", "arms": {}}
    for arm in ("d3", "h1"):
        R = read_set("sparseitems", arm, seeds)
        if R is None:
            out["arms"][arm] = {"complete": False}
            continue
        res = h5_feature(R, ref, arm)
        for r in res["rows"]:
            t = t3rows.get(r["cell"], {})
            r["d3h1_trial3"] = t.get("bias", t.get("fm"))
        out["arms"][arm] = {"complete": True, **res}
    hi_cells = [r for r in (out["arms"].get("d3") or {}).get("rows", []) if "bias" in r and not r["cell"].startswith("W0")]
    hi_h1 = [r for r in (out["arms"].get("h1") or {}).get("rows", []) if "bias" in r and not r["cell"].startswith("W0")]
    if hi_cells and hi_h1:
        out["summary"] = {
            "d3_cells_absbias_up_over_.02": sum(r["d_absbias"] > 0.02 for r in hi_cells),
            "d3_minus_d3h1_bias_max_abs": max(abs(r["bias"] - r["d3h1_trial3"]) for r in hi_cells),
            "h1_minus_flown_bias_max_abs": max(abs(r["bias"] - r["bias_flown"]) for r in hi_h1),
            "h1_minus_flown_cov80_max_abs": max(abs(r["cov80"] - r["cov80_flown"]) for r in hi_h1),
            "cells": len(hi_cells)}
    p = HERE / "out" / "audit" / f"e3-trial4-step0-{DATE}.json"
    p.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out.get("summary"), indent=1), {a: (v.get("pass"), v.get("fails", [])[:3]) for a, v in out["arms"].items()})
    return 0


def h4_read(R):
    """Trial 3's H4 rule (e3_dfix3.score_h4) on one variant's plain seeds 0-1 cells: against Part L's committed flown
    arm, cov80 down by no more than .02 in any bin of W1-off or W2, |bias| at 16-31 / 32+ up by no more than .02,
    all-claims false mastery up by no more than .02, W0 not below band at 80%, no clipping over .10 where Part L's job
    was not, every gap pass converged."""
    ref = json.loads((HERE / "out" / "estimator" / "recovery-flown-2026-11-10.json").read_text())["arms"]["flown"]
    fails, rows = [], []
    for o in (0, 1):
        for wn in ("W1off", "W2"):
            key = f"{wn} / OBS {o}"
            cb, rb = R["cells"][key]["bins"], ref[key]["bins"]
            for b in ("1", "2-3", "4-7", "8-15", "16-31", "32+"):
                if "cov80" not in cb.get(b, {}) or "cov80" not in rb.get(b, {}):
                    continue
                dc = cb[b]["cov80"] - rb[b]["cov80"]
                row = {"cell": f"{key} {b}", "cov80": cb[b]["cov80"], "cov80_ref": rb[b]["cov80"], "d": dc}
                if dc < -0.02:
                    fails.append(f"cov80 {key} {b} {cb[b]['cov80']:.3f} vs {rb[b]['cov80']:.3f}")
                if b in HI:
                    da = abs(cb[b]["bias"]) - abs(rb[b]["bias"])
                    row.update(bias=cb[b]["bias"], bias_ref=rb[b]["bias"], d_absbias=da, bias_ci=cb[b].get("bias_ci"))
                    if da > 0.02:
                        fails.append(f"|bias| {key} {b} {cb[b]['bias']:+.3f} vs {rb[b]['bias']:+.3f}")
                rows.append(row)
            fr = ref[key]["false_mastery_all"]
            fr = fr["false_mastery"] if isinstance(fr, dict) else fr
            dfm = R["cells"][key]["false_mastery_all"] - fr
            rows.append({"cell": f"{key} false mastery", "fm": R["cells"][key]["false_mastery_all"], "fm_ref": fr, "d": dfm})
            if dfm > 0.02:
                fails.append(f"false mastery {key} up {dfm:+.3f}")
        w0 = R["cells"][f"W0 / OBS {o}"]["bins"]
        below = [b for b, c in w0.items() if 80 in (c.get("coverage_below") or [])]
        if below:
            fails.append(f"W0 OBS {o} below band at 80% in {below}")
    for s_ in (0, 1):
        for o in (0, 1):
            jr = json.loads((HERE / "out" / "estimator" / "partl" / f"job{FLOWN_TAG}-seed{s_}-obs{o}.json").read_text())
            cr, cv = _clip(jr), R["jobs"][f"seed {s_} obs {o}"]["clip"]
            fails += [f"clipped seed {s_} obs {o} {wn} {cv[wn]:.3f}" for wn in WORLDS3 if cv[wn] > 0.10 >= cr[wn]]
            if not R["jobs"][f"seed {s_} obs {o}"]["gap_converged"]:
                fails.append(f"gap pass not converged seed {s_} obs {o}")
    return {"pass": not fails, "fails": fails, "rows": rows, "jobs": R["jobs"]}


def score_rec(runs=RUNS):
    """Variants on recovery: H5 SPARSE_ITEMS (trial 3's reading), the reuse check (plain seed 0 OBS 0: flown against
    Part L's committed job json, each variant's gap theta, clipped shares and (c, d) against trial 3's committed d3+h1
    job values), and the long-gap diagnosis on LG2 -> out/audit/e3-trial4-rec-2026-11-12.json."""
    import gzip
    from scipy import stats
    out = {"H5_SPARSE_ITEMS": {}, "reuse_check": {}, "long_gap": {}}
    ref = json.loads((HERE / "out" / "estimator" / "recovery-partm-2026-11-10.json").read_text())["features"]
    t3 = json.loads((HERE / "out" / "audit" / "e3-dfix3-trial-2026-11-11.json").read_text())["score-rec"]
    for v in VARIANTS:
        R = read_set("sparseitems", v, (0, 1, 39, 40), runs)
        out["H5_SPARSE_ITEMS"][v] = {"complete": False} if R is None else {"complete": True,
                                                                           **h5_feature(R, ref["SPARSE_ITEMS"], v)}
    out["H4"], out["H5_other"] = {}, {}
    for v in VARIANTS:
        R = read_set("plain", v, (0, 1), runs)
        out["H4"][v] = {"complete": False} if R is None else {"complete": True, **h4_read(R)}
        for wt, feat in (("gapdrop", "GAP_DROP"), ("slopehet", "SLOPE_HET")):
            R = read_set(wt, v, (0, 1, 39, 40), runs)
            out["H5_other"].setdefault(feat, {})[v] = ({"complete": False} if R is None else
                                                       {"complete": True, **h5_feature(R, ref[feat], v)})
    rp = lambda a: runs / f"plain-{a}-seed0-obs0.json.gz"
    if all(rp(a).exists() for a in ("flown",) + VARIANTS):
        J = {a: json.loads(gzip.decompress(rp(a).read_bytes())) for a in ("flown",) + VARIANTS}
        b = json.loads((HERE / "out" / "estimator" / "partl" / f"job{FLOWN_TAG}-seed0-obs0.json").read_text())
        a = J["flown"]["job"]
        diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        out["reuse_check"]["R1_flown_vs_partl"] = {"identical": not diff, "keys_differing": diff}
        t = t3["H4"]["jobs"]["seed 0 obs 0"]
        for v in VARIANTS:
            j = J[v]["job"]
            got = {"gap_theta": j["model"]["gap_fit"]["theta"], "clip": _clip(j),
                   "cd": [j["model"][k] for k in ("mc_c", "mc_d", "cr_c", "cr_d")],
                   "profile_unchanged": all(c["old"] == c["new"] for c in J[v]["profile_calls"] if c["rows"] > 0)}
            same = got["gap_theta"] == t["gap_theta"] and got["clip"] == t["clip"] and got["cd"] == t["cd"]
            out["reuse_check"][v] = {"identical_to_trial3_d3h1": bool(same and got["profile_unchanged"]), **got,
                                     "trial3": {k: t[k] for k in ("gap_theta", "clip", "cd")}}
    # long gap: LG2, flownlg
    seeds = (0, 1)
    paths = {(s_, o): runs / f"lg2-flownlg-seed{s_}-obs{o}.json.gz" for s_ in seeds for o in (0, 1)}
    if all(p_.exists() for p_ in paths.values()):
        L = {k: json.loads(gzip.decompress(p_.read_bytes())) for k, p_ in paths.items()}
        T = {nm: json.loads((HERE / "out" / "estimator" / "gapobs-check.json").read_text())["pooled_by_bin"][nm]["drop"]
             for nm in ("1", "2-3", "4-7", "8+")}
        lg3 = t3["long_gap"]["lg2"]["flown"]
        ident = {}
        for (s_, o), r in L.items():
            th3 = lg3["jobs"][f"seed {s_} obs {o}"]["gap_theta"]
            ident[f"seed {s_} obs {o}"] = r["job"]["model"]["gap_fit"]["theta"] == th3
        R = read_set("lg2", "flownlg", seeds, runs)
        w2 = {o: R["cells"][f"W2 / OBS {o}"]["bins"]["16-31"]["bias"] for o in (0, 1)}
        res = {"identity_gap_theta_vs_trial3_flown": ident,
               "W2_bias_16_31": w2, "W2_bias_16_31_trial3": {o: lg3["hi"][f"W2 / OBS {o}"]["16-31"]["bias"] for o in (0, 1)},
               "truth_calendar_bins": T, "bins": {}, "prior_sd10": {}, "gap_hist": {}}

        def agg(key, tab):
            for nm in [x[2] for x in LGD_EDGES] + ["no return"]:
                rows = [r["lg_diag"][-1][key]["table"][nm] if key else r["lg_diag"][-1]["table"][nm] for r in L.values()]
                rows = [x for x in rows if x.get("rows")]
                if not rows:
                    continue
                e = {"jobs": len(rows), "rows_per_job": int(np.mean([x["rows"] for x in rows])),
                     "gap_median": float(np.median([x["gap_median"] for x in rows]))}
                for f in ("g_mean", "a_kappa_mean", "dP_ddrop_mean", "mean_y", "mean_P_on", "mean_P_off", "implied",
                          "needed", "residual"):
                    v = np.array([x[f] for x in rows], float)
                    m = float(v.mean())
                    h = float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else None
                    e[f] = [m, None if h is None else [m - h, m + h]]
                cal = {"1": "1", "2-3": "2-3", "4-7": "4-7", "8+": "8+"}.get(nm)
                if cal:
                    e["truth"] = T[cal]
                    e["implied_minus_truth"] = e["implied"][0] - T[cal]
                    e["needed_minus_truth"] = e["needed"][0] - T[cal]
                    e["g_minus_truth_trial3_style"] = e["g_mean"][0] - T[cal]
                tab[nm] = e
        agg(None, res["bins"])
        agg("prior_sd10", res["prior_sd10"])
        res["theta_last"] = {f"seed {s_} obs {o}": r["lg_diag"][-1]["theta"] for (s_, o), r in L.items()}
        res["theta_prior_sd10"] = {f"seed {s_} obs {o}": r["lg_diag"][-1]["prior_sd10"]["theta"] for (s_, o), r in L.items()}
        hs = [np.array(r["lg_diag"][-1]["gap_log10_hist"]["n"], float) for r in L.values()]
        res["gap_hist"] = {"edges_log10_days": L[(0, 0)]["lg_diag"][-1]["gap_log10_hist"]["edges"],
                           "n_mean": (sum(hs) / len(hs)).tolist()}
        out["long_gap"] = res

    # the off-world control (report only): plain = LG2 with GAP_DROP_OBS off (it makes no draws), same seeds and OBS
    cp_ = {(s_, o): runs / f"plain-flownlg-seed{s_}-obs{o}.json.gz" for s_ in seeds for o in (0, 1)}
    if out["long_gap"] and all(p_.exists() for p_ in cp_.values()):
        import math
        lgt = lambda p: math.log(p / (1 - p))
        Pn = {k: json.loads(gzip.decompress(p_.read_bytes())) for k, p_ in cp_.items()}
        La = {k: json.loads(gzip.decompress(p_.read_bytes())) for k, p_ in paths.items()}
        ctl = {}
        for nm in [x[2] for x in LGD_EDGES] + ["no return"]:
            pairs = [(La[k]["lg_diag"][-1]["table"][nm], Pn[k]["lg_diag"][-1]["table"][nm]) for k in paths]
            pairs = [(a, b) for a, b in pairs if a.get("rows") and b.get("rows")]
            if not pairs:
                continue
            q = {"answer_drop_off_minus_on": [lgt(b["mean_y"]) - lgt(a["mean_y"]) for a, b in pairs],
                 "implied_on": [a["implied"] for a, b in pairs], "implied_off": [b["implied"] for a, b in pairs],
                 "baseline_lowered": [lgt(b["mean_P_on"]) - lgt(a["mean_P_off"]) for a, b in pairs],
                 "residual_on": [a["residual"] for a, b in pairs], "residual_off": [b["residual"] for a, b in pairs],
                 "g_on": [a["g_mean"] for a, b in pairs], "g_off": [b["g_mean"] for a, b in pairs]}
            e = {"pairs": len(pairs)}
            for f_, v in q.items():
                v = np.array(v, float)
                m = float(v.mean())
                h = float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))
                e[f_] = [m, [m - h, m + h]]
            ctl[nm] = e
        out["long_gap"]["off_world_control"] = {
            "what": "per E3 elapsed-gap bin, LG2 (on) against the plain world (off) with the same seeds and OBS: the "
                    "answers' paired logit drop, E3's implied drop in each world, how far E3's on-world baseline P_off "
                    "sits below the off world's prediction (baseline_lowered), residuals and g; t 95% over 4 pairs. "
                    "The worlds share their draws but diverge after the first drop (practice responds to answers), so "
                    "the pairing is by seed and OBS, not by row.", "bins": ctl}

    # realism fix 1's alldom world (addendum 2): fxlg (GAP_DROP_OBS on) against fx (off), seed 0 x OBS 0, 1
    fp = {(w, o): runs / f"{w}-flownlg-seed0-obs{o}.json.gz" for w in ("fxlg", "fx") for o in (0, 1)}
    if all(p_.exists() for p_ in fp.values()):
        import math
        lgt = lambda p: math.log(p / (1 - p))
        F = {k: json.loads(gzip.decompress(p_.read_bytes()))["lg_diag"][-1]["table"] for k, p_ in fp.items()}
        fx = {}
        for nm in [x[2] for x in LGD_EDGES] + ["no return"]:
            per = []
            for o in (0, 1):
                a, b = F[("fxlg", o)][nm], F[("fx", o)][nm]
                if not (a.get("rows") and b.get("rows")):
                    continue
                gr = sum(F[("fxlg", o)][k]["rows"] for k in F[("fxlg", o)] if k != "no return")
                per.append({"obs": o, "rows": a["rows"], "share_of_gap_rows": a["rows"] / gr if nm != "no return" else None,
                            "answer_drop_off_minus_on": lgt(b["mean_y"]) - lgt(a["mean_y"]), "implied_on": a["implied"],
                            "implied_off": b["implied"], "baseline_lowered": lgt(b["mean_P_on"]) - lgt(a["mean_P_off"]),
                            "residual_on": a["residual"], "residual_off": b["residual"], "g_on": a["g_mean"],
                            "g_off": b["g_mean"], "gap_median": a["gap_median"]})
            if per:
                fx[nm] = {"per_obs": per, "mean": {k: float(np.mean([q[k] for q in per])) for k in per[0]
                                                   if k not in ("obs",) and per[0][k] is not None}}
        out["long_gap"]["fix1_alldom"] = {"world": "SIT_TIME=1,SIT_SCHED=1,SIT_MASS=1,SIT_DOMS=4,SIT_LEN_MED=100.7 "
                                                   "(+ GAP_DROP_OBS=1 for the on world), seed 0 x OBS 0, 1",
                                          "bins": fx}
    p_ = HERE / "out" / "audit" / f"e3-trial4-rec-{DATE}.json"
    p_.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"H5": {v: (r.get("pass"), r.get("fails", [])[:4]) for v, r in out["H5_SPARSE_ITEMS"].items()},
                      "H4": {v: (r.get("pass"), r.get("fails", [])[:4]) for v, r in out["H4"].items()},
                      "H5_other": {f: {v: (r.get("pass"), r.get("fails", [])[:4]) for v, r in x.items()}
                                   for f, x in out["H5_other"].items()},
                      "reuse": {k: (v.get("identical") if "identical" in v else v.get("identical_to_trial3_d3h1"))
                                for k, v in out["reuse_check"].items()}}, default=float))
    return 0


def report():
    """Corpus aggregates (no per-row value): e3_dfix2.score per corpus and variant (worlds' statistics only), the fold
    table of every variant fit, and the queue state -> out/audit/e3-trial4-2026-11-12.json."""
    import e3_dfix2 as D2
    out = {"what": "E3 trial 4 corpus fits: G6 v2 (A12.2 (e), e3_dfix2.score unchanged) per corpus and variant",
           "prior": "out/ledger/prior-e3-trial4.json", "addenda": ["out/ledger/prior-e3-trial4-addendum1.json",
                                                                 "out/ledger/prior-e3-trial4-addendum2.json"],
           "recovery_and_long_gap": f"out/audit/e3-trial4-rec-{DATE}.json", "scores": {}, "folds": {}}
    for v in VARIANTS:
        for corpus in ("A", "bridge06"):
            sp = D2.WORK / f"score-{corpus}-{v}.json"
            if sp.exists():
                sc = json.loads(sp.read_text())
                for st in sc.get("sets", {}).values():
                    st["worlds"] = [{k: w.get(k) for k in ("family", "world", "valid", "T", "ci", "covers0", "systematic")}
                                    for w in st["worlds"]]
                out["scores"][f"{corpus} {v}"] = sc
            if D2.vdir(corpus, v).exists():
                out["folds"][f"{corpus} {v}"] = D2.fold_table(corpus, v)
    p_ = HERE / "out" / "audit" / f"e3-trial4-{DATE}.json"
    p_.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("wrote", p_, {k: v.get("verdict") for k, v in out["scores"].items()})
    return 0


# ---------------------------------------------------------------- smoke
def smoke():
    """EST_SMOKE: the compact reader against estimator_recovery_flown.cells on the same rows."""
    import subprocess
    env = {**os.environ, "EST_SMOKE": "1", "E3T4_WORK": "/dev/shm/e3t4-smoke", "E3T4_KEEP_ROWS": "1"}
    p = subprocess.run([sys.executable, __file__, "smokejob"], env=env, capture_output=True, text=True)
    print(p.stdout[-3000:], p.stderr[-3000:])
    return p.returncode


def smokejob():
    import e3_dfix3 as T3
    import estimator as ES  # noqa: F401
    import estimator_recovery_flown as F
    global RUNS
    RUNS = WORK / "runs"
    ER = T3.rec_setup("sparseitems")
    if not T3.cache_file("sparseitems", 0, 0).exists():
        ER.build_cache(0, 0)
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all")
    ER.run_partj(0, 0)
    tg, wtag = ER._flown_tag(), ER.world_tag()
    z = np.load(WORK / f"rows-partj{tg}{wtag}-seed0-obs0.npz")
    cuts = json.loads((HERE / "out" / "estimator" / "cutoff.json").read_text())
    worst = 0.0
    for wn in WORLDS3:
        D = {k[len(wn) + 1:]: z[k] for k in z.files if k.startswith(wn + "_")}
        D["seedkey"] = np.full(len(D["l"]), 0) * 10 ** 6 + D["l"]
        a = F.cells(D, cuts["0"]["c"])
        b = pooled_cells({0: compact_world(z, wn)}, (0,))
        for nm, c in b["bins"].items():
            for k in ("cov50", "cov80", "cov95", "bias"):
                if k in c:
                    worst = max(worst, abs(c[k] - a[nm][k]))
            for k in ("cov80_ci", "bias_ci"):
                if k in c:
                    worst = max(worst, max(abs(x - y) for x, y in zip(c[k], a[nm][k])))
            assert c.get("coverage_below", []) == a[nm].get("coverage_below", []), (wn, nm)
        if wn != "W0":
            fa = F.fm(D, "E3", np.ones(len(D["n"]), bool))["false_mastery"]
            worst = max(worst, abs((fa or 0) - (b.get("false_mastery_all") or 0)))
    print("smoke compact vs cells: worst abs difference", worst)
    assert worst < 1e-12, worst
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "job":
        sys.exit(job(*a[1:5]))
    if a[0] == "smoke":
        sys.exit(smoke())
    if a[0] == "smokejob":
        sys.exit(smokejob())
    if a[0] == "cfit":
        sys.exit(cfit(*a[1:6]))
    if a[0] == "cpool":
        sys.exit(cpool(*a[1:3]))
    if a[0] == "d2":                                   # e3_dfix2's scoreworld / score, unchanged
        import e3_dfix2 as D2
        sys.exit(D2.scoreworld(*a[2:6]) if a[1] == "scoreworld" else D2.score(*a[2:4]))
    if a[0] == "calcheck":
        sys.exit(calcheck())
    if a[0] == "report":
        sys.exit(report())
    if a[0] == "score-rec":
        sys.exit(score_rec())
    if a[0] == "score-step0":
        sys.exit(score_step0())
    raise SystemExit(__doc__)
