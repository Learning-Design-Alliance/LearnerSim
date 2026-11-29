"""E3 fix trial (10 Nov 2026): registered variants of the E3 that flies in flight 2 (preflight2.run_e3 = accept-+
item_pool ("eb", 1) + gap_term "step+dose@all"), one or two per known miss, for Amendment 12.

Prior, pass rules and predictions, committed alone before any run: out/ledger/prior-e3-fix-trial.json.
Write-up: out/audit/e3-fix-trial-2026-11-10.md; aggregates: out/e3-fix-trial-2026-11-10.json.

The misses (decision log):
  (a) sparse-item placement: E3's item model has no term for how often an item is seen, so an item with
      few or no calibration rows sits at its component centre, wrong for one end of a frequency gradient.
  (b) combination-slope underfit: one practice slope beta for every KC combination; the slopes family's offset
      comes from combination (item x learner) slope heterogeneity.
  (c) over-confidence: 80% coverage .54-.73 and false mastery .13-.30 in recovery worlds W1 (term off), W2.

The variants (each wraps the pinned code in this process only; no pinned file is edited, and with no variant the
pinned path runs unchanged: `install(None)` patches nothing):
  a1  frequency-centred item prior. Every place the pinned code centres an item's difficulty on its component's mean
      (stage 1 calibrate.fit_ab_once, stage 3 gstate.fit_items_filter: the centre an item with < 30 rows is set to,
      and the EB prior's mean) becomes the centre plus gamma (f_i - fbar_g): f_i = log(max(n_i, 1)), n_i the item's
      row count in the whole frame E3 is run on (structure only: no outcome; in the recovery harness, the world's
      whole observed log), fbar_g the mean f over the component's items with >= 30 rows, gamma the within-component
      least-squares slope of those items' fitted b on f, re-estimated at every call. Implemented as an offset: the
      pinned fit runs on theta - o[item] (or m - o[item]) and o is added back to b, so the likelihood is unchanged and
      only the centre moves.
  a2  as a1 with n_i the item's rows in the calibration call itself (what calibration alone sees).
  b1  per-combination practice slope, pooled. Before calibration, a stage-1 JML (gstate.static_items, as calibrate's
      first call) on the calibration rows; per component k a multiplier exp(l_k) on beta x by Newton (Fisher scoring)
      with the JML held; DerSimonian-Laird between-component variance over components with >= 100 rows; l_k shrunk to
      the weighted mean by tau^2 / (tau^2 + se_k^2) (no rows: the mean). E3 then runs everywhere (calibration and
      filter) on x' = exp(l_k - lbar) x, so beta x becomes beta_k x.
  b2  as b1, unshrunk (l_k for components with >= 200 rows, clipped to +-1.5; others at the mean).
  c1  tempered sites. After calibration, every filter site is weighted by w (fstep.step's g and J both times w: the
      site's value m + g / J unchanged, its precision w J); w from (1, .7, .5, .35, .25) by the mean next-answer log
      loss of the filter's predictive P on half the calibration learners (fixed draw); ties to the larger w.
  c2  evidence drift. After calibration, the evidence decay gstate.retention(dt) gains a factor exp(-dt / T); T from
      (inf, 180, 60, 20, 7) days by the same calibration log loss; ties to the larger T.

Jobs (one per process: flight1_bridge06 binds its cache at import), nice 19, one thread:
  python3 e3_variants.py --job g6:CORPUS:FAM:WORLD:FOLD:FIX     E3 on a G6 null world of a spent corpus (FAM plain,
          itemfreq, slopes, or none = the slopes seed's shared-slope twin) -> $E3FIX_SCRATCH/g6/...
  python3 e3_variants.py --job id:CORPUS:FAM:WORLD:FOLD         no variant; compared array for array with the cached fit
  python3 e3_variants.py --job cache:SEED:OBS                   recovery world cache (estimator_recovery.build_cache)
  python3 e3_variants.py --job rec:SEED:OBS:FIX                 recovery job (estimator_recovery.run_partj, the flown
          options on, plus FIX; FIX none = the flown arm, compared with Part L's rows)
  python3 e3_variants.py --pool JOBFILE WORKERS                 run a job list
  python3 e3_variants.py --score-g6 CORPUS                      per-world statistics -> $E3FIX_SCRATCH/score-CORPUS.json
  python3 e3_variants.py --score-rec                            recovery cells -> $E3FIX_SCRATCH/score-rec.json
  python3 e3_variants.py --report                               rules -> out/e3-fix-trial-2026-11-10.json

DATA: spent algebra0607 half A (`kddcup2010-algebra0607`, DataShop terms) through the re-flight's half-A row cache,
spent Bridge to Algebra 2006-07 (`kddcup2010-bridge06`) through flight 1's cache, spent ASSISTments 2017
(`assistments-2017`, analysis only) through flight 2's assist17 cache: every cache resolved by flight2.g6_cache (its
refusals apply). Planted outcomes only (the G6 null worlds and the shared-slope twins); no real outcome is read.
Never half B, anything sealed or reserved. The recovery worlds read no corpus. Per-row outputs stay in $E3FIX_SCRATCH
(default /dev/shm/e3fix, RAM-backed, regenerable); out/ gets aggregates only. The cached G6 fits and twins are
read from shared.paths.scratch_root() (set LDA_SCRATCH_DIR to a working copy).
"""
from __future__ import annotations

import contextlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

sys.path.insert(0, str(layout.repo(HERE)))
from shared.paths import scratch_root  # noqa: E402
SP = scratch_root()      # a working copy holding flight2/g6-* and g6slopes (set LDA_SCRATCH_DIR to it)
os.environ.setdefault("FLIGHT2_SCRATCH", str(SP / "flight2"))
WORK = Path(os.environ.get("E3FIX_SCRATCH", "/dev/shm/e3fix"))
OUTF = HERE / "out" / "e3-fix-trial-2026-11-10.json"
FIXES = ("a1", "a2", "b1", "b2", "c1", "c2")
G6DIR = {c: SP / "flight2" / f"g6-{c}" for c in ("A", "bridge06", "assist17")}
NONE_DIR = SP / "g6slopes"                       # shared-slope twins (half A: refit-none-*, assist17: r17-none-*)
REC_BASE = Path("/dev/shm/flownrecovery")         # Part L's flown rows
TEMPER_GRID = (1.0, 0.7, 0.5, 0.35, 0.25)
DRIFT_GRID = (math.inf, 180.0, 60.0, 20.0, 7.0)
STATE = {"fix": None, "item_f": None, "sk": None, "o": None, "info": {}}


# ---------------------------------------------------------------- the variants (in-process wrappers)
def _offset(b, ok, group, f):
    """gamma (within-component LS slope of b on f over ok items) and the per-item offset gamma (f - fbar_g)."""
    G = int(group.max()) + 1
    okf = ok.astype(float)
    nG = np.bincount(group, okf, G)
    fbar = np.where(nG > 0, np.bincount(group, okf * f, G) / np.maximum(nG, 1), np.nan)
    bbar = np.where(nG > 0, np.bincount(group, okf * b, G) / np.maximum(nG, 1), np.nan)
    fall = float(f[ok].mean()) if ok.any() else 0.0
    fbar = np.where(np.isfinite(fbar), fbar, fall)
    df_, db_ = (f - fbar[group])[ok], (b - np.nan_to_num(bbar)[group])[ok]
    den = float((df_ * df_).sum())
    gamma = float((df_ * db_).sum() / den) if den > 0 else 0.0
    return gamma, gamma * (f - fbar[group])


def _item_f(n):
    if STATE["fix"] == "a2" or STATE["item_f"] is None:
        return np.log(np.maximum(np.asarray(n, float), 1.0))
    return STATE["item_f"]


@contextlib.contextmanager
def install(fix):
    """Patch the pinned modules for `fix` in this process; None patches nothing."""
    if fix is None:
        yield
        return
    assert fix in FIXES, fix
    import estimator as ES
    import e3_core as GS
    import e3_core as C
    import e3_core as F
    saved = []

    def patch(mod, name, new):
        saved.append((mod, name, getattr(mod, name)))
        setattr(mod, name, new)
    STATE["fix"] = fix
    STATE["info"] = {"fix": fix}
    if fix in ("a1", "a2"):
        orig_ab, orig_fif = C.fit_ab_once, GS.fit_items_filter
        gam = STATE["info"].setdefault("gamma", {"stage1": [], "stage3": []})

        def fit_ab_once(theta, it, y, wt, c, d, group, I, w0=None, solver=None):
            n = np.bincount(it, wt, I)
            ok = n >= C.MIN_AB
            f = _item_f(n)
            if w0 is None:
                bprev = orig_ab(theta, it, y, wt, c, d, group, I, None, solver)[0]
                w_start = None
            else:
                bprev = w0[:I] + (STATE["o"] if STATE["o"] is not None else 0.0)
            g_, o = _offset(bprev, ok, np.asarray(group), f)
            if w0 is not None:
                w_start = np.asarray(w0, float).copy()
                w_start[:I] = bprev - o
            b, a, ok2, n2, cent, w = orig_ab(theta - o[it], it, y, wt, c, d, group, I, w_start, solver)
            STATE["o"] = o
            gam["stage1"].append(round(g_, 5))
            return b + o, a, ok2, n2, cent, w

        def fit_items_filter(m, v, x, it, y, wt, c, d, group, I, a0, b0, beta, **kw):
            n = np.bincount(it, wt, I)
            ok = n >= C.MIN_AB
            g_, o = _offset(np.asarray(b0, float), ok, np.asarray(group), _item_f(n))
            a, b, beta2, ok2 = orig_fif(m - o[it], v, x, it, y, wt, c, d, group, I, a0, np.asarray(b0, float) - o,
                                        beta, **kw)
            for att in ("last_pool", "last_post"):
                if hasattr(orig_fif, att):
                    setattr(fit_items_filter, att, getattr(orig_fif, att))
            gam["stage3"].append(round(g_, 5))
            return a, b + o, beta2, ok2
        patch(C, "fit_ab_once", fit_ab_once)
        patch(GS, "fit_items_filter", fit_items_filter)
    if fix in ("b1", "b2"):
        AttO = ES.Att

        class AttS(AttO):
            def __init__(self, ob):
                super().__init__(ob)
                if STATE["sk"] is not None:
                    sk = STATE["sk"]
                    self.x = (np.log1p(self.Rs) * self.M * sk[np.maximum(self.S, 0)]).sum(1) / self.nS
        orig_cal = ES.calibrate

        def calibrate(ob, item_comp, item_mc, K, *args, **kw):
            STATE["sk"] = None
            STATE["sk"], STATE["info"]["slopes"] = combo_slopes(ob, item_comp, item_mc, K, shrink=(fix == "b1"))
            return orig_cal(ob, item_comp, item_mc, K, *args, **kw)
        patch(ES, "Att", AttS)
        patch(ES, "calibrate", calibrate)
    if fix == "c2":
        layout.elsewhere("fix c2 (a drift factor on the earlier forgetting law, gstate.retention)")
    if fix in ("c1", "c2"):
        orig_cal = ES.calibrate
        orig_step, orig_ret = F.step, None

        def calibrate(ob, item_comp, item_mc, K, *args, **kw):
            m = orig_cal(ob, item_comp, item_mc, K, *args, **kw)
            STATE["info"]["grid"] = choose(ES, F, GS, ob, m, fix, orig_step, orig_ret)
            return m
        patch(ES, "calibrate", calibrate)
        saved.append((F, "step", orig_step))
    try:
        yield
    finally:
        for mod, name, old in reversed(saved):
            setattr(mod, name, old)
        STATE.update(fix=None, item_f=None, sk=None, o=None)


def combo_slopes(ob, item_comp, item_mc, K, shrink=True):
    """b1/b2: per-component multipliers on the practice term from a stage-1 JML on the calibration rows."""
    import estimator as ES
    import e3_core as GS
    at = ES.Att(ob.single())
    I = len(item_comp)
    group = np.where(item_comp >= 0, item_comp, K)
    mc = np.asarray(item_mc).astype(bool)
    c = np.where(mc, 0.20, 0.0)
    d = np.full(I, 0.99)
    a, b, th, beta = GS.static_items(at, c, d, group, I, rounds=4, log=lambda *_: None)
    it, k, y = at.i, at.k, at.y
    base = a[it] * (th[at.l] - b[it])
    ax = a[it] * beta * at.x
    ci, span = c[it], d[it] - c[it]
    lam = np.zeros(K)
    h = np.zeros(K)
    for _ in range(25):
        z = base + np.exp(lam[k]) * ax
        L = 1 / (1 + np.exp(-z))
        P = np.clip(ci + span * L, 1e-9, 1 - 1e-9)
        dz = span * L * (1 - L) * np.exp(lam[k]) * ax
        g = np.bincount(k, (y - P) / (P * (1 - P)) * dz, K)
        h = np.bincount(k, dz * dz / (P * (1 - P)), K)
        step = np.where(h > 1e-9, np.clip(g / np.maximum(h, 1e-9), -0.5, 0.5), 0.0)
        lam = np.clip(lam + step, -2.0, 2.0)
        if np.abs(step).max() < 1e-6:
            break
    nk = np.bincount(k, None, K)
    se = np.where(h > 1e-9, 1 / np.sqrt(np.maximum(h, 1e-12)), np.inf)
    use = (nk >= (100 if shrink else 200)) & np.isfinite(se)
    info = {"beta_jml": float(beta), "components_used": int(use.sum()), "components": int(K)}
    if not use.any():
        return np.ones(K), info
    w = 1 / se[use] ** 2
    lbar = float((w * lam[use]).sum() / w.sum())
    if shrink:
        Q = float((w * (lam[use] - lbar) ** 2).sum())
        tau2 = max(0.0, (Q - (use.sum() - 1)) / max(w.sum() - (w * w).sum() / w.sum(), 1e-12))
        post = np.full(K, lbar)
        post[use] = lbar + (lam[use] - lbar) * tau2 / (tau2 + se[use] ** 2)
        info["tau"] = math.sqrt(tau2)
    else:
        post = np.full(K, lbar)
        post[use] = np.clip(lam[use], lbar - 1.5, lbar + 1.5)
    sk = np.exp(post - lbar)
    info.update(lbar=lbar, sk_sd_log=float(np.log(sk[use]).std()), sk_range=[float(sk[use].min()), float(sk[use].max())])
    return sk, info


def choose(ES, F, GS, ob, m, fix, orig_step, orig_ret):
    """c1/c2: the grid value with the lowest mean next-answer log loss of E3's predictive on half the calibration
    learners; then leave the patch in place for the rest of the process (the claims and the test filter)."""
    learners = np.unique(ob.l)
    pick = np.random.default_rng(20261110).permutation(len(learners))[: max(1, len(learners) // 2)]
    sub = ob.subset(np.isin(ob.l, learners[pick]))
    at = ES.Att(sub)
    grid = TEMPER_GRID if fix == "c1" else DRIFT_GRID
    res = []
    for gv in grid:
        _set(F, GS, fix, gv, orig_step, orig_ret)
        o = ES.run_filter(at, m, adf=True, decay_read=m.meta.get("decay_read"), engine="own")
        P = np.clip(o["P"], 1e-9, 1 - 1e-9)
        ll = float(-(at.y * np.log(P) + (1 - at.y) * np.log(1 - P)).mean())
        res.append(ll)
    best = int(np.argmin(np.round(res, 9)))         # ties: the first (grids run from the pinned value outwards)
    _set(F, GS, fix, grid[best], orig_step, orig_ret)
    return {"grid": [None if not np.isfinite(g) else g for g in grid], "logloss": res,
            "chosen": None if not np.isfinite(grid[best]) else grid[best], "rows": int(at.n)}


def _set(F, GS, fix, gv, orig_step, orig_ret):
    if fix == "c1":
        if gv == 1.0:
            F.step = orig_step
        else:
            def step(*a, _w=gv):
                g, J = orig_step(*a)
                return _w * g, _w * J
            F.step = step
    else:
        if not np.isfinite(gv):
            GS.retention = orig_ret
        else:
            day = GS.DAY

            def retention(dt, _T=gv):
                dd = np.nan_to_num(np.asarray(dt, float), nan=0.0)
                return orig_ret(dt) * np.exp(-np.maximum(dd, 0.0) / (_T * day))
            GS.retention = retention


# ---------------------------------------------------------------- G6 null worlds of the spent corpora
_C = {}


def setup(corpus):
    if _C:
        assert _C["corpus"] == corpus
        return _C
    import flight2 as F2
    cache = F2.g6_cache(corpus)                           # the gate's refusals (half B, wrong corpus) apply
    os.environ["FLIGHT1_SCRATCH"] = str(cache)
    import preflight2 as PF
    FB = PF.flight1()
    assert Path(FB.SCR).resolve() == Path(cache).resolve()
    import flight2_floor as FL
    Fm, R, LB, KT = FL.libs()
    assert Fm is FB
    df, _ = FB.rows("main")
    users = df.user_id.values
    folds = KT.folds(np.unique(users))
    _C.update(corpus=corpus, F2=F2, PF=PF, FB=FB, FL=FL, R=R, LB=LB, df=df, folds=folds, users=users)
    return _C


def world(fam, name):
    """(y, p_true) of a G6 null world (flight2._null_y) or of a slopes seed's shared-slope twin ('none')."""
    C = _C
    df = C["df"]
    if fam == "none":
        seed = int(name[1:])
        rng = np.random.default_rng(seed)                 # g6_slopes_offset.draws: alpha, delta, Lu, Mc, U in order
        nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
        alpha = rng.normal(0, 1, nl)
        delta = rng.normal(0, 1, I)
        rng.normal(0, 0.5, nl)
        rng.normal(0, 0.5, int(df.combo.values.max()) + 1)
        U = rng.random(len(df))
        pt = 1 / (1 + np.exp(-(alpha[df.user_id.values] - delta[df.item_id.values] + 0.3 * np.log1p(df.opp.values))))
        return (U < pt).astype(np.int32), pt
    seed = dict((n, s) for f, n, s in C["FL"].all_worlds())[name]
    y, pt, _ = C["FL"].planted(df, fam, name, seed)
    return y, pt


def te_mask(fold):
    C = _C
    return np.isin(C["users"], C["folds"][fold])


def out_stem(corpus, fam, name, fold, fix):
    return WORK / "g6" / corpus / (fix or "none") / f"{fam}-{name}-f{fold}"


def baseline_path(corpus, fam, name, fold):
    if fam == "none":
        pre = "refit" if corpus == "A" else "r17"
        return NONE_DIR / f"{pre}-none-{name}-f{fold}.npz", NONE_DIR / f"{pre}-none-{name}-f{fold}.json"
    return (G6DIR[corpus] / "sealed" / f"e3null-{fam}-{name}-f{fold}.npz",
            G6DIR[corpus] / "integrity" / f"e3null-{fam}-{name}-f{fold}.json")


def job_g6(corpus, fam, name, fold, fix):
    C = setup(corpus)
    stem = out_stem(corpus, fam, name, fold, fix)
    if stem.with_suffix(".json").exists():
        print("present", stem)
        return 0
    stem.parent.mkdir(parents=True, exist_ok=True)
    y, _ = world(fam, name)
    df = C["df"]
    if fix == "a1":
        STATE["item_f"] = None
    t0 = time.time()
    with install(fix):
        if fix == "a1":
            STATE["item_f"] = np.log(np.maximum(np.bincount(df.item_id.values, minlength=int(df.item_id.max()) + 1), 1)
                                     .astype(float))
        out, fitted, integ = C["PF"].run_e3(df, y, te_mask(fold), C["F2"].GAP_FORM, arms=False, variant="cur")
        info = json.loads(json.dumps(STATE["info"], default=float))
    rec = {"corpus": corpus, "fam": fam, "world": name, "fold": fold, "fix": fix, "seconds": round(time.time() - t0),
           **{k: integ.get(k) for k in ("clipped_share", "valid", "gap_converged", "error", "all_finite")},
           "beta": fitted.get("beta"), "gap_theta": (fitted.get("gap_fit") or {}).get("theta"),
           "item_pool": {k: v for k, v in (fitted.get("item_pool") or {}).items() if k != "trace"}, "variant_info": info}
    if out is not None:
        np.savez_compressed(stem.with_suffix(".npz"), rows=out["rows"], E3=out["E3"])
    stem.with_suffix(".json").write_text(json.dumps(rec, default=float))
    print(json.dumps({k: v for k, v in rec.items() if k not in ("gap_theta", "item_pool")}, default=float), flush=True)
    return 0


def job_identity(corpus, fam, name, fold):
    """No variant through this module's job path, against the cached fit: rows and E3 equal array for array (and as
    bytes), clipped share equal."""
    job_g6(corpus, fam, name, fold, None)
    stem = out_stem(corpus, fam, name, fold, None)
    bz, bj = baseline_path(corpus, fam, name, fold)
    a, b = np.load(stem.with_suffix(".npz")), np.load(bz)
    rec = json.loads(stem.with_suffix(".json").read_text())
    brec = json.loads(bj.read_text())
    res = {"job": f"{corpus}:{fam}:{name}:f{fold}", "baseline": str(bz),
           "rows_equal": bool(np.array_equal(a["rows"], b["rows"])),
           "E3_bytes_equal": bool(a["E3"].dtype == b["E3"].dtype and a["E3"].tobytes() == b["E3"].tobytes()),
           "max_abs_dP": float(np.max(np.abs(a["E3"] - b["E3"]))) if a["E3"].shape == b["E3"].shape else None,
           "clipped_equal": rec["clipped_share"] == brec["clipped_share"],
           "npz_file_bytes_equal": stem.with_suffix(".npz").read_bytes() == bz.read_bytes()}
    res["identical"] = bool(res["rows_equal"] and res["E3_bytes_equal"] and res["clipped_equal"])
    (WORK / "identity-g6.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0 if res["identical"] else 3


# ---------------------------------------------------------------- recovery (simulator; no corpus)
REC = WORK / "recovery"


def rec_setup():
    os.environ["EST_SCRATCH"] = str(REC)
    os.environ["W1_INDEP_SITTING"] = "1"
    import estimator_recovery as ER
    (REC / "out").mkdir(parents=True, exist_ok=True)
    cf = REC / "out" / "cutoff.json"
    if not cf.exists():
        cf.write_text((HERE / "out" / "estimator" / "cutoff.json").read_text())
    ER.SCRATCH = REC
    ER.OUT = REC / "out"
    ER.cache_path = lambda seed, obs, probe: REC / "worlds" / f"world-{probe or 'full'}-w1indep-seed{seed}-obs{obs}.pkl"
    (REC / "worlds").mkdir(parents=True, exist_ok=True)
    return ER


def job_cache(seed, obs):
    ER = rec_setup()
    if ER.cache_path(seed, obs, None).exists():
        print("present cache", seed, obs)
        return 0
    ER.build_cache(seed, obs)
    return 0


def rec_tag(fix):
    return f"-pooleb1-gapstepdose-all-e3fix-{fix or 'none'}"


KEEP = ("day", "l", "k", "n", "s_star", "tau", "crit30", "oracle30", "mc_share", "rep_share", "any_help", "E3_mean",
        "E3_lo50", "E3_hi50", "E3_lo80", "E3_hi80", "E3_lo95", "E3_hi95", "E3_P")


def slim(fp):
    """Keep the arrays the scorer reads (Part L's slimmed set): about 33 MB a job instead of 390 MB of RAM."""
    z = np.load(fp)
    keep = {k: z[k] for k in z.files if k.split("_", 1)[1] in KEEP}
    tmp = fp.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, **keep)
    tmp.rename(fp)


def job_rec(seed, obs, fix):
    ER = rec_setup()
    fp = REC / f"rows-partj{rec_tag(fix)}-seed{seed}-obs{obs}.npz"
    if fp.exists():
        print("present", fp)
        return 0
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all")
    base_tag = ER._flown_tag
    ER._flown_tag = lambda: base_tag() + f"-e3fix-{fix or 'none'}"
    import estimator as ES
    t0 = time.time()
    with install(fix):
        if fix == "a1":
            orig_obs = ES.observe

            def observe(log, item_comps, *a, **kw):
                o = orig_obs(log, item_comps, *a, **kw)
                STATE["item_f"] = np.log(np.maximum(np.bincount(o.i, minlength=len(item_comps)), 1).astype(float))
                return o
            ES.observe = observe
        try:
            ER.run_partj(seed, obs)
        finally:
            if fix == "a1":
                ES.observe = orig_obs
        info = json.loads(json.dumps(STATE["info"], default=float))
    slim(fp)
    (REC / f"info{rec_tag(fix)}-seed{seed}-obs{obs}.json").write_text(json.dumps(
        {"seconds": round(time.time() - t0), "variant_info": info}, default=float))
    if fix is None:                                     # the flown arm must reproduce Part L's rows
        a, b = np.load(fp), np.load(REC_BASE / f"rows-partj-pooleb1-gapstepdose-all-seed{seed}-obs{obs}.npz")
        # Part L kept slimmed rows (the arrays its scorer reads): every array it kept must match byte for byte
        same = set(b.files) <= set(a.files) and all(a[k].tobytes() == b[k].tobytes() for k in b.files)
        (WORK / f"identity-rec-seed{seed}-obs{obs}.json").write_text(json.dumps(
            {"identical": bool(same), "arrays_compared": len(b.files), "arrays_here": len(a.files),
             "note": "Part L's rows are slimmed to the arrays its scorer reads; compared on those"}))
        print("recovery flown arm identical to Part L:", same)
        return 0 if same else 3
    return 0


# ---------------------------------------------------------------- the pool
def job_done(j):
    k = j.split(":")
    if k[0] == "g6":
        return out_stem(k[1], k[2], k[3], int(k[4]), None if k[5] == "none" else k[5]).with_suffix(".json").exists()
    if k[0] == "id":
        return (WORK / "identity-g6.json").exists()
    if k[0] == "cache":
        return (REC / "worlds" / f"world-full-w1indep-seed{k[1]}-obs{k[2]}.pkl").exists()
    if k[0] == "rec":
        fx = None if k[3] == "none" else k[3]
        return (REC / f"rows-partj{rec_tag(fx)}-seed{k[1]}-obs{k[2]}.npz").exists()
    raise SystemExit(f"unknown job {j}")


def _running_elsewhere(mine):
    r = subprocess.run(["pgrep", "-af", "e3_variants.py --job"], capture_output=True, text=True).stdout.splitlines()
    jobs = [l.split("--job", 1)[1].strip() for l in r if "--job" in l and "pgrep" not in l]
    return [j for j in jobs if j not in mine]


def pool(jobfile, workers):
    jobs = [l.strip() for l in Path(jobfile).read_text().splitlines() if l.strip() and not l.startswith("#")]
    (WORK / "logs").mkdir(parents=True, exist_ok=True)
    todo = [j for j in jobs if not job_done(j)]
    procs, t0 = [], time.time()
    while todo or procs:
        for j, p, ts in procs:
            if p.poll() is not None:
                print(time.strftime("%H:%M:%S"), "finished" if p.returncode == 0 else f"FAILED ({p.returncode})", j,
                      f"{time.time() - ts:.0f}s", flush=True)
        procs = [(j, p, ts) for j, p, ts in procs if p.poll() is None]

        def ready(j):                                   # a recovery job needs its world cache first
            k = j.split(":")
            return k[0] != "rec" or ((REC / "worlds" / f"world-full-w1indep-seed{k[1]}-obs{k[2]}.pkl").exists()
                                     and not any(q == f"cache:{k[1]}:{k[2]}" for q, _, _ in procs))
        ext = _running_elsewhere([j for j, _, _ in procs])   # jobs left running by an earlier pool (re-ordered queue)
        if not procs and not ext and todo and not any(ready(q) for q in todo):
            print("stuck: nothing ready", todo, flush=True)
            break
        for j in [q for q in todo if ready(q) and q not in ext]:
            if len(procs) + len(ext) >= workers:
                break
            todo.remove(j)
            with open(WORK / "logs" / (j.replace(":", "-") + ".log"), "a") as lf:
                procs.append((j, subprocess.Popen(["nice", "-n", "19", sys.executable, str(Path(__file__)), "--job", j],
                                                  stdout=lf, stderr=subprocess.STDOUT), time.time()))
            print(time.strftime("%H:%M:%S"), "start", j, f"({len(todo)} queued)", flush=True)
        time.sleep(5)
    print(f"pool done in {time.time() - t0:.0f}s; not done: {[j for j in jobs if not job_done(j)]}", flush=True)


# ---------------------------------------------------------------- scoring
def _pred(npz_path, n):
    p = np.full(n, np.nan)
    e = np.load(npz_path)
    p[e["rows"]] = e["E3"]
    return p, e["rows"]


def score_g6(corpus):
    """Every variant fit present for `corpus`, with its baseline on the same rows: the systematic part T(p_true - E3)
    and T(y - E3) with its CI (score_flight2.e3_null_rule's arithmetic), on the rows of the folds fitted, per world."""
    import copy
    C = setup(corpus)
    df, FB, R, LB = C["df"], C["FB"], C["R"], C["LB"]
    n = len(df)
    base_ctx = LB.contexts(df)["all-returns"]
    groups = {}
    for fixdir in sorted((WORK / "g6" / corpus).glob("*")):
        for js in fixdir.glob("*.json"):
            r = json.loads(js.read_text())
            groups.setdefault((r["fam"], r["world"]), {}).setdefault(r["fix"] or "none", {})[r["fold"]] = r
    out = []
    cache_w = {}
    for (fam, name), byfix in sorted(groups.items()):
        if (fam, name) not in cache_w:
            cache_w = {(fam, name): world(fam, name)}
        y, pt = cache_w[(fam, name)]
        for fix, folds in sorted(byfix.items()):
            fl = sorted(folds)
            mask = np.zeros(n, bool)
            for k in fl:
                mask |= te_mask(k)
            ctx = copy.copy(base_ctx)
            ctx.gap_rows, ctx.same_rows = ctx.gap_rows & mask, ctx.same_rows & mask
            row = {"fam": fam, "world": name, "fix": fix, "folds": fl,
                   "clipped": [folds[k]["clipped_share"] for k in fl], "valid": [folds[k]["valid"] for k in fl],
                   "variant_info": [folds[k].get("variant_info") for k in fl]}
            arms = {"variant": [out_stem(corpus, fam, name, k, None if fix == "none" else fix).with_suffix(".npz")
                                for k in fl],
                    "baseline": [baseline_path(corpus, fam, name, k)[0] for k in fl]}
            for arm, paths in arms.items():
                if not all(p.exists() for p in paths):
                    row[arm] = None
                    continue
                p = np.zeros(n)
                for pth in paths:
                    e = np.load(pth)
                    p[e["rows"]] = e["E3"]
                rr = R.summ(*FB.stat(2, ctx, (y - p) * mask))
                sy = float(FB.stat(2, ctx, (pt - p) * mask)[0].mean())
                row[arm] = {"T": rr["T"], "ci": rr["ci"], "covers0": rr["covers0"], "systematic": sy}
            row["baseline_clipped"] = [json.loads(baseline_path(corpus, fam, name, k)[1].read_text())["clipped_share"]
                                       for k in fl]
            out.append(row)
    fp = WORK / f"score-{corpus}.json"
    fp.write_text(json.dumps(out, indent=1, default=float))
    print(f"{corpus}: {len(out)} rows -> {fp}")
    return 0


def score_rec():
    import estimator_recovery_flown as ERF
    ER = ERF.R
    cuts = json.loads((HERE / "out" / "estimator" / "cutoff.json").read_text())
    res = {}

    def load(fix, seeds, obs, wn, base=False):
        Z = []
        for s in seeds:
            fp = (REC_BASE / f"rows-partj-pooleb1-gapstepdose-all-seed{s}-obs{obs}.npz" if base else
                  REC / f"rows-partj{rec_tag(fix)}-seed{s}-obs{obs}.npz")
            if not fp.exists():
                return None
            Z.append(np.load(fp))
        keys = [k for k in Z[0].files if k.startswith(wn + "_")]
        D = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in keys}
        D["seedkey"] = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)]) * 10 ** 6 + D["l"]
        return D
    for fix in FIXES:
        for seeds in ((0, 1, 39, 40), (0, 1)):
            key = f"{fix} seeds {','.join(map(str, seeds))}"
            A = {}
            for obs in (0, 1):
                cut = cuts[str(obs)]["c"]
                for wn in ("W0", "W1off", "W2"):
                    D = load(fix, seeds, obs, wn)
                    if D is None:
                        A = None
                        break
                    Db = load(None, seeds, obs, wn, base=True) if wn != "W0" else None
                    if Db is not None:
                        assert all(np.array_equal(D[k], Db[k]) for k in ("l", "k", "day", "s_star")), "claims differ"
                    r = {"bins": ERF.cells(D, cut, Db)}
                    if wn != "W0":
                        st = {nm: ERF.fm(D, "E3", sel) for nm, sel in ERF.strata(D).items()}
                        stb = {nm: ERF.fm(Db, "E3", sel) for nm, sel in ERF.strata(Db).items()}
                        r["false_mastery_all"] = st["all"]["false_mastery"]
                        r["base_false_mastery_all"] = stb["all"]["false_mastery"]
                        r["fm_worst"] = max([s["false_mastery"] for s in st.values() if not s["too_few"]
                                             and s["false_mastery"] is not None] or [0.0])
                        r["fm_fail_strata"] = {nm: s["false_mastery"] for nm, s in st.items() if not s["too_few"]
                                               and s["false_mastery"] is not None and s["false_mastery"] > 0.07}
                        r["base_bins"] = ERF.cells(Db, cut)
                    A[f"{wn} / OBS {obs}"] = r
                if A is None:
                    break
            if A is not None:
                A["info"] = [json.loads((REC / f"info{rec_tag(fix)}-seed{s}-obs{o}.json").read_text())
                             for s in seeds for o in (0, 1)]
                A["validity"] = []
                for s in seeds:
                    for o in (0, 1):
                        j = json.loads((REC / "out" / "partl" / f"job{rec_tag(fix)}-seed{s}-obs{o}.json").read_text())
                        gf = j["model"].get("gap_fit")
                        if gf is None or not all(p_["converged"] for p_ in gf["passes"]):
                            A["validity"].append(f"seed {s} obs {o}: gap pass not converged")
                        for wn in ("W0", "W1off", "W2"):
                            dg = j[wn]["diag"]
                            if dg["sites_clipped"]["E3"] > 0.10 * dg["answers"]:
                                A["validity"].append(f"seed {s} obs {o} {wn}: clipped")
                res[key] = A
    fp = WORK / "score-rec.json"
    fp.write_text(json.dumps(res, indent=1, default=float))
    print("recovery:", list(res), "->", fp)
    return 0


# ---------------------------------------------------------------- the registered rules (out/ledger/prior-e3-fix-trial.json)
FAM_EDGE, A_WORLDS, B_SEEDS_17, B_SEEDS_A = 0.0025, ("s3001", "s3002", "s3003", "s3004", "s3005"), \
    ("s2001", "s2002", "s2003", "s2004", "s2005"), ("s2001", "s2002", "s2003")


def _rows(corpus):
    fp = WORK / f"score-{corpus}.json"
    return json.loads(fp.read_text()) if fp.exists() else []


def _get(R, fam, world, fix, folds):
    for r in R:
        if r["fam"] == fam and r["world"] == world and r["fix"] == fix and r["folds"] == list(folds):
            return r
    return None


def _valid(r):
    return r is not None and r["variant"] is not None and all(r["valid"])


def _bvalid(corpus, fam, world, folds):
    return [bool(json.loads(baseline_path(corpus, fam, world, k)[1].read_text()).get("valid", True)) for k in folds]


def fam_block(corpus, fam, worlds, fix, folds):
    """Family mean systematic, CIs excluding 0, validity and clipping, variant and baseline, same rows."""
    R = _rows(corpus)
    rs = [_get(R, fam, w, fix, folds) for w in worlds]
    if any(r is None for r in rs):
        return {"complete": False, "missing": [w for w, r in zip(worlds, rs) if r is None]}
    out = {"complete": True, "worlds": list(worlds), "folds": list(folds)}
    for arm in ("variant", "baseline"):
        ok = [r[arm] is not None for r in rs]
        out[arm] = {"F": float(np.mean([r[arm]["systematic"] for r in rs])) if all(ok) else None,
                    "n_ex": sum(not r[arm]["covers0"] for r in rs) if all(ok) else None,
                    "per_world": [None if r[arm] is None else round(r[arm]["systematic"], 5) for r in rs]}
    out["variant"]["valid"] = all(all(r["valid"]) and r["variant"] is not None for r in rs)
    out["baseline"]["valid"] = all(all(_bvalid(corpus, fam, w, folds)) for w in worlds)
    out["variant"]["clipped"] = float(np.mean([np.mean(r["clipped"]) for r in rs]))
    out["baseline"]["clipped"] = float(np.mean([np.mean(r["baseline_clipped"]) for r in rs]))
    out["new_invalid"] = [w for w, r in zip(worlds, rs) if not (all(r["valid"]) and r["variant"] is not None)
                          and all(_bvalid(corpus, fam, w, folds))]
    return out


def paired_block(corpus, seeds, fix, folds):
    R = _rows(corpus)
    per = []
    for s in seeds:
        f_, n_ = _get(R, "slopes", s, fix, folds), _get(R, "none", s, fix, folds)
        if f_ is None or n_ is None or f_["variant"] is None or n_["variant"] is None:
            return {"complete": False, "missing": s}
        per.append({"seed": s, "H_v": f_["variant"]["systematic"] - n_["variant"]["systematic"],
                    "H_b": f_["baseline"]["systematic"] - n_["baseline"]["systematic"],
                    "slopes_v": f_["variant"]["systematic"], "slopes_b": f_["baseline"]["systematic"],
                    "valid": all(f_["valid"]) and all(n_["valid"])})
    d = np.array([p["H_v"] - p["H_b"] for p in per])
    sd = float(d.std(ddof=1)) if len(d) > 1 else float("nan")
    return {"complete": True, "folds": list(folds), "per_seed": per,
            "H_v": float(np.mean([p["H_v"] for p in per])), "H_b": float(np.mean([p["H_b"] for p in per])),
            "H_v_se": float(np.std([p["H_v"] for p in per], ddof=1) / np.sqrt(len(per))),
            "H_b_se": float(np.std([p["H_b"] for p in per], ddof=1) / np.sqrt(len(per))),
            "d_mean": float(d.mean()), "d_se": sd / np.sqrt(len(d)), "t": float(d.mean() / (sd / np.sqrt(len(d))))
            if sd > 0 else float("nan"),
            "slopes_F_v": float(np.mean([p["slopes_v"] for p in per])),
            "slopes_F_b": float(np.mean([p["slopes_b"] for p in per])), "valid": all(p["valid"] for p in per)}


def h1(fix):
    sets = ({"A": ("null-a",), "bridge06": ("null-a",), "assist17": ("null-a", "s1001")} if fix in ("c1", "c2")
            else {c: ("null-a", "s1001") for c in ("A", "bridge06", "assist17")})
    res, ok = {}, True
    for c, ws in sets.items():
        b = fam_block(c, "plain", ws, fix, (0,))
        if not b["complete"]:
            res[c] = {"pass": None, **b}
            ok = None if ok is not False else False
            continue
        Fv, Fb = b["variant"]["F"], b["baseline"]["F"]
        p = (Fv is not None and abs(Fv - Fb) <= 0.0010 and (abs(Fb) > FAM_EDGE or abs(Fv) <= FAM_EDGE)
             and not b["new_invalid"] and b["variant"]["clipped"] <= b["baseline"]["clipped"] + 0.01)
        res[c] = {"pass": bool(p), **b}
        ok = ok and p if ok is not None else ok
    return {"pass": ok, "corpora": res}


def h2(fix):
    sets = {"A": ("s3001", "s3002"), "bridge06": ("s3001",)}
    res, ok = {}, True
    for c, ws in sets.items():
        b = fam_block(c, "itemfreq", ws, fix, (0,))
        if not b["complete"]:
            res[c] = {"pass": None, **b}
            ok = None if ok is not False else False
            continue
        Fv, Fb = b["variant"]["F"], b["baseline"]["F"]
        p = (Fv is not None and abs(Fv) <= abs(Fb) + 0.0010 and not b["new_invalid"]
             and b["variant"]["clipped"] <= b["baseline"]["clipped"] + 0.01)
        res[c] = {"pass": bool(p), **b}
        ok = ok and p if ok is not None else ok
    return {"pass": ok, "corpora": res}


def h3(fix):
    b = paired_block("assist17", B_SEEDS_17, fix, (0,))
    if not b["complete"]:
        return {"pass": None, **b}
    return {"pass": bool(abs(b["H_v"]) <= abs(b["H_b"]) + 0.0010 and b["valid"]), **b}


def rec_cells(A):
    """cov80 per (world, setting, bin) for the variant and the base, false mastery per (world, setting)."""
    cov, fmv = {}, {}
    for key, r in A.items():
        if " / OBS " not in key or key.startswith("W0"):
            continue
        for bn, c in r["bins"].items():
            if bn.startswith("_") or "cov80" not in c:
                continue
            cb = r["base_bins"][bn]
            cov[f"{key} {bn}"] = (c["cov80"], cb["cov80"], c.get("bias"), cb.get("bias"), c)
        fmv[key] = (r["false_mastery_all"], r["base_false_mastery_all"], r["fm_worst"], r["fm_fail_strata"])
    return cov, fmv


def biased(cov):
    out = []
    for name, (_, _, bv, bb, _) in cov.items():
        j = BIN_NAMES.index(name.split(" ")[-1])
        if bv is None or bb is None:
            continue
        dab = abs(bv) - abs(bb)
        if j in (5, 6) and abs(bv) > 0.10 and dab > 0.05:
            out.append(f"{name}: bias {bv:+.3f} (base {bb:+.3f}) (a)")
        if j >= 3 and dab > 0.10:
            out.append(f"{name}: |bias| {abs(bv):.3f} vs base {abs(bb):.3f} (b)")
    return out


BIN_NAMES = ("0", "1", "2-3", "4-7", "8-15", "16-31", "32+")


def w0_check(A):
    bad = []
    for obs in (0, 1):
        for bn, c in A[f"W0 / OBS {obs}"]["bins"].items():
            if bn.startswith("_") or "cov80" not in c:
                continue
            if c["cov80"] < 0.75:
                bad.append(f"W0 OBS {obs} {bn}: cov80 {c['cov80']:.3f}")
            if c.get("bias") is not None and abs(c["bias"]) > 0.10:
                bad.append(f"W0 OBS {obs} {bn}: bias {c['bias']:+.3f}")
    return bad


def h4(fix, SR):
    A = SR.get(f"{fix} seeds 0,1")
    if A is None:
        return {"pass": None, "why": "incomplete"}
    cov, fmv = rec_cells(A)
    drops = [f"{n}: cov80 {v:.3f} vs {b:.3f}" for n, (v, b, *_r) in cov.items() if v < b - 0.02]
    fmup = [f"{n}: FM {v:.3f} vs {b:.3f}" for n, (v, b, *_r) in fmv.items() if v is not None and b is not None and v > b + 0.02]
    bia = biased(cov)
    w0 = w0_check(A) if fix not in ("b1", "b2") else []
    return {"pass": not (drops or fmup or bia or w0 or A["validity"]), "cov80_drops": drops, "fm_up": fmup,
            "biased": bia, "W0": w0 if fix not in ("b1", "b2") else "reported only (native_w0 uses the common slope)",
            "W0_report": w0_check(A), "validity": A["validity"]}


def verdict_a(fix):
    blocks = {c: fam_block(c, "itemfreq", A_WORLDS, fix, (0,)) for c in ("A", "bridge06")}
    if not all(b["complete"] for b in blocks.values()):
        return "NOT TESTED (incomplete)", blocks
    disc = {c: not (abs(b["baseline"]["F"]) <= FAM_EDGE and b["baseline"]["n_ex"] <= 1 and b["baseline"]["valid"])
            for c, b in blocks.items()}
    use = [c for c in blocks if disc[c]]
    if not use:
        return "NOT TESTED (subset does not show the miss)", blocks
    fixed = all(abs(blocks[c]["variant"]["F"]) <= FAM_EDGE and blocks[c]["variant"]["n_ex"] <= 1
                and blocks[c]["variant"]["valid"] for c in use)
    imp = all((abs(blocks[c]["variant"]["F"]) <= 0.5 * abs(blocks[c]["baseline"]["F"])
               or (blocks[c]["variant"]["clipped"] <= blocks[c]["baseline"]["clipped"] - 0.02
                   and abs(blocks[c]["variant"]["F"]) <= abs(blocks[c]["baseline"]["F"]))) for c in use) and \
        not any(abs(blocks[c]["variant"]["F"]) > abs(blocks[c]["baseline"]["F"]) + 0.0010 for c in use)
    for c in blocks:
        blocks[c]["discriminating"] = disc[c]
    return ("FIXED" if fixed else "IMPROVED" if imp else "NO HELP"), blocks


def verdict_b(fix):
    b17 = paired_block("assist17", B_SEEDS_17, fix, (0, 1))
    bA = paired_block("A", B_SEEDS_A, fix, (0,))
    blocks = {"assist17": b17, "A": bA}
    if not (b17["complete"] and bA["complete"]):
        return "NOT TESTED (incomplete)", blocks
    if abs(b17["H_b"]) < 0.0015:
        return "NOT TESTED (subset does not show the miss)", blocks
    a_ok = bA["H_v"] >= bA["H_b"] - 0.0010 if bA["H_b"] <= 0 else bA["H_v"] <= bA["H_b"] + 0.0010
    a_ok = abs(bA["H_v"]) <= abs(bA["H_b"]) + 0.0010
    fixed = (abs(b17["H_v"]) <= 0.0010 and abs(b17["H_v"]) <= abs(b17["H_b"]) / 3
             and abs(b17["slopes_F_v"]) <= FAM_EDGE and abs(bA["slopes_F_v"]) <= FAM_EDGE and a_ok)
    imp = (np.sign(b17["d_mean"]) == -np.sign(b17["H_b"]) and abs(b17["t"]) >= 2 and abs(b17["H_v"]) < abs(b17["H_b"])
           and a_ok)
    return ("FIXED" if fixed else "IMPROVED" if imp else "NO HELP"), blocks


def verdict_c(fix, SR):
    A = SR.get(f"{fix} seeds 0,1,39,40")
    if A is None:
        return "NOT TESTED (incomplete)", {}
    cov, fmv = rec_cells(A)
    blk = {"validity": A["validity"], "biased": biased(cov), "W0": w0_check(A),
           "chosen": [i["variant_info"].get("grid", {}).get("chosen") for i in A["info"]]}
    S_v = max(max(0.0, 0.75 - v) for v, *_ in cov.values())
    S_b = max(max(0.0, 0.75 - b) for _, b, *_r in cov.values())
    blk.update(S_v=S_v, S_b=S_b, fm={k: {"variant": v[0], "base": v[1], "worst_stratum": v[2],
                                          "fail_strata": v[3]} for k, v in fmv.items()},
               cov80={k: [round(v[0], 4), round(v[1], 4)] for k, v in cov.items()})
    band = all(all(c[4]["coverage_ok"] for c in cov.values()) for _ in [0])
    fm_ok = all(not v[3] for v in fmv.values())
    fixed = band and fm_ok and not blk["biased"] and not blk["validity"] and not blk["W0"]
    fm_down = all(v[0] is not None and v[1] is not None and v[0] <= v[1] - 0.03 for v in fmv.values())
    fm_worse = any(v[0] is not None and v[1] is not None and v[0] > v[1] + 0.01 for v in fmv.values())
    imp = ((S_v <= S_b - 0.05) or fm_down) and not (S_v > S_b + 0.01) and not fm_worse and not blk["biased"]
    blk["band_all"], blk["fm_all_ok"], blk["fm_down_all"] = band, fm_ok, fm_down
    return ("FIXED" if fixed else "IMPROVED" if imp else "NO HELP"), blk


def report():
    SR = json.loads((WORK / "score-rec.json").read_text()) if (WORK / "score-rec.json").exists() else {}
    ident = {"g6": json.loads((WORK / "identity-g6.json").read_text()) if (WORK / "identity-g6.json").exists() else None,
             "recovery": json.loads((WORK / "identity-rec-seed0-obs0.json").read_text())
             if (WORK / "identity-rec-seed0-obs0.json").exists() else None}
    res = {"prior": "out/ledger/prior-e3-fix-trial.json", "identity": ident, "misses": {}}
    harm_of = {"a": ("h1", "h3", "h4"), "b": ("h1", "h2", "h4"), "c": ("h1", "h2", "h3")}
    for miss, fixes, vf in (("a", ("a1", "a2"), verdict_a), ("b", ("b1", "b2"), verdict_b),
                            ("c", ("c1", "c2"), lambda f: verdict_c(f, SR))):
        per = {}
        for fx in fixes:
            v, blocks = vf(fx)
            if v.startswith("NOT TESTED") and not any(
                    (WORK / "g6" / c / fx).exists() for c in ("A", "bridge06", "assist17")) and f"{fx} seeds 0,1" not in SR:
                per[fx] = {"outcome": "NOT RUN"}
                continue
            harm = {h: (h1(fx) if h == "h1" else h2(fx) if h == "h2" else h3(fx) if h == "h3" else h4(fx, SR))
                    for h in harm_of[miss]}
            failed = [h for h, r in harm.items() if r["pass"] is False]
            unchecked = [h for h, r in harm.items() if r["pass"] is None]
            out = v
            if v == "FIXED" and (failed or unchecked):
                out = "IMPROVED"
            per[fx] = {"outcome": out, "judgement": v, "harm_failed": failed, "harm_unchecked": unchecked,
                       "blocks": blocks, "harm": harm}
        rank = {"FIXED": 3, "IMPROVED": 2, "NO HELP": 1}
        run = {k: p for k, p in per.items() if p["outcome"] in rank}
        if not run:
            nt = [p["outcome"] for p in per.values() if p["outcome"].startswith("NOT TESTED")]
            s = nt[0] if nt else "NOT TESTED (no variant run)"
        else:
            best = max(run, key=lambda k: rank[run[k]["outcome"]])
            o = run[best]["outcome"]
            if o == "FIXED":
                s = f"FIXED BY {best} (no harm elsewhere)"
            elif o == "IMPROVED":
                note = []
                if run[best]["harm_failed"]:
                    note.append("harm: " + ", ".join(run[best]["harm_failed"]))
                if run[best]["harm_unchecked"]:
                    note.append("harm not checked: " + ", ".join(run[best]["harm_unchecked"]))
                s = f"IMPROVED, NOT FIXED BY {best}" + (f" ({'; '.join(note)})" if note else "")
            else:
                s = "NO VARIANT HELPS"
        res["misses"][miss] = {"verdict": s, "variants": per}
    res["trial_line"] = "E3 FIX TRIAL: " + ", ".join(f"{m}={res['misses'][m]['verdict']}" for m in ("a", "b", "c"))
    OUTF.write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["trial_line"])
    return 0


def main():
    a = sys.argv[1:]
    if a[:1] == ["--job"]:
        k = a[1].split(":")
        if k[0] == "g6":
            return job_g6(k[1], k[2], k[3], int(k[4]), None if k[5] == "none" else k[5])
        if k[0] == "id":
            return job_identity(k[1], k[2], k[3], int(k[4]))
        if k[0] == "cache":
            return job_cache(int(k[1]), int(k[2]))
        if k[0] == "rec":
            return job_rec(int(k[1]), int(k[2]), None if k[3] == "none" else k[3])
        raise SystemExit(f"unknown job {a[1]}")
    if a[:1] == ["--pool"]:
        return pool(a[1], int(a[2]))
    if a[:1] == ["--score-g6"]:
        return score_g6(a[1])
    if a[:1] == ["--score-rec"]:
        return score_rec()
    if a[:1] == ["--report"]:
        return report()
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
