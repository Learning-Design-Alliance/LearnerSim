"""G6 version-2 screen (Amendment 12 DRAFT, A12.5 item 1; 10 Nov 2026): E3's null rule version 2 (A12.2 (e)) read on
spent half A, bridge06 and assist17 BEFORE the pinned diff is applied or the review reads A12. Unpinned; imports pinned
code read-only and edits nothing pinned. It is a screen, not the G6 gate, and is never read as one (A12.5).

Prior and verdict rule, committed first and alone: out/ledger/prior-g6-v2-screen.json.
Write-up: out/audit/g6-v2-screen-2026-11-10.md; aggregates: out/audit/g6-v2-screen-2026-11-10.json.

Worlds (A12.2 (d)). The registered 20 (plain 10, slopes s2001-s2005, itemfreq s3001-s3005) are flight2_floor.planted's,
and their 100 E3 fits are the existing G6 fits (<scratch>/flight2/g6-<corpus>/sealed, read only, never refitted). The
15 E3-only worlds are planted by `planted` below, a verbatim copy of the proposed flight2_e3worlds.planted
(reviews/2026-11-10-flight2-amendment-12-code-DIFF.md section 1), on the corpus's G6 cache:
  slopes_twin   s2001-s2005  the slopes world's draws, Lu and Mc drawn and unused, one shared slope .3
  itemfreq_twin s3001-s3005  truth(df, "plain", seed)
  itemfreq_real s3001-s3005  truth's itemfreq construction at K = 0.110 (half A's measured gradient)
and fitted with preflight2.run_e3 exactly as flight2.job_e3 fits a null job (fold te from flight 1's kt folds, gap
term flight2.GAP_FORM, arms False, variant cur), 5 folds each: 75 fits per corpus.

Self-tests (--selftest, per corpus, before any fit; all must hold or the corpus reads INVALID):
  slopes_twin == diag/g6_slopes_offset.truth_variant(df, s, "none") bit for bit; the same draws with the per-learner and
  per-combination multipliers applied == R.truth(df, "slopes", s) bit for bit; itemfreq_twin == R.truth(df, "plain", s);
  the itemfreq construction at K = 0.5 == R.truth(df, "itemfreq", s) bit for bit (so the twin shares alpha, delta and
  the uniforms with the stress world) and at K = 0 == itemfreq_twin; the seeds equal flight2_floor's; `planted` is
  called on a frame with every outcome column removed.

Clauses (A12.2 (e)), on all rows and on U (flight 1's U set), from score_flight2's own pieces (ctx_judged, the stat,
summ, pooled, C7): validity (a world with any C7-invalid fold is invalid; at most 1 of the 30 judged invalid; invalid
worlds out of every clause and pairs with an invalid member out of their paired mean); N-centring (pooled t-CI at k - 1
df inside +-.005, all rows and U); N-calibration (at most 4 judged CIs exclude 0, each set); plain-type family (mean
systematic of the valid plain, slopes_twin and itemfreq_twin worlds inside +-.0025, all rows); slopes paired and item
frequency (real strength) paired (mean over valid pairs of systematic(world) - systematic(twin) inside +-.0025, all
rows; t-CI at pairs - 1 df printed, the point judged). The stress family (registered itemfreq) is disclosed only.
Reproduction checks: every reused fit's recomputed per-world T and systematic equals the committed G6 record's
(bridge06, assist17) or the committed slopes diagnosis's (half A, plain and slopes) to 1e-12; the fresh slopes_twin fits
on half A and assist17 against 'none' refits (<scratch>/g6slopes), max |P difference|.

Modes (positional; reflight_floor_v3_rehearsal reads --corpus from argv at import, so none is taken):
  selftest CORPUS | fit CORPUS FAMILY SEED FOLD | pool CORPUS[,CORPUS...] WORKERS | score CORPUS | report
CORPUS is A | bridge06 | assist17. Anything under half B's folder is refused by flight2.g6_cache.

DATA: spent algebra0607 half A (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution) through the
re-flight's half-A cache; spent bridge06 (`kddcup2010-bridge06`, DataShop terms) through flight 1's cache; spent
ASSISTments 2017 (`assistments-2017`, analysis only) through flight 2's assist17 cache. Only planted outcomes are fitted
and read (the real outcome column is never read here). Per-row fits stay in <working copy>/g6v2; out/ gets aggregates
only. Nice 19, one thread per process, at most 2 processes. No new environment variable.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

os.nice(19)
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import flight2_floor as _FL0  # noqa: E402  (pinned, read only: a working copy its own G6/G9 runs use)

SP = _FL0.SCRATCH_ROOT
os.environ["FLIGHT2_SCRATCH"] = str(SP / "flight2")
sys.path.insert(0, str(HERE / "diag"))

import numpy as np  # noqa: E402

WORK = SP / "g6v2"
DATE = "2026-11-10"
OUTJ = HERE / "out" / "audit" / f"g6-v2-screen-{DATE}.json"
OUTM = HERE / "out" / "audit" / f"g6-v2-screen-{DATE}.md"
CORPORA = ("A", "bridge06", "assist17")
FOLDS = range(5)

# ---------------------------------------------------------------- copied from the DIFF's flight2_e3worlds.py (section 1)
ITEMFREQ_REAL_K = 0.110
SLOPE_SEEDS = (2001, 2002, 2003, 2004, 2005)      # = flight2_floor.SLOPE_SEEDS (asserted in selftest)
ITEM_SEEDS = (3001, 3002, 3003, 3004, 3005)       # = flight2_floor.ITEM_SEEDS (asserted in selftest)
E3_ONLY = ([("slopes_twin", f"s{s}", s) for s in SLOPE_SEEDS] + [("itemfreq_twin", f"s{s}", s) for s in ITEM_SEEDS]
           + [("itemfreq_real", f"s{s}", s) for s in ITEM_SEEDS])
PLAIN_TYPE = ("plain", "slopes_twin", "itemfreq_twin")
JUDGED = PLAIN_TYPE + ("slopes", "itemfreq_real")
DISCLOSED = ("itemfreq",)
PAIRS = {"slopes": "slopes_twin", "itemfreq_real": "itemfreq_twin", "itemfreq": "itemfreq_twin"}
EDGE, FAM_EDGE, MAX_EXCL_30, MAX_INVALID = 0.005, 0.0025, 4, 1


def planted(df, family, seed, R):
    """(y, p_true) for an E3-only world. R = reflight_floor_v3_rehearsal, bound through flight2_floor.libs()."""
    if family == "itemfreq_twin":
        return R.truth(df, "plain", seed)
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    slope = 0.3
    if family == "slopes_twin":
        rng.normal(0, 0.5, nl)                                # Lu, drawn and not used (truth's order)
        rng.normal(0, 0.5, int(c.max()) + 1)                  # Mc, drawn and not used
    elif family == "itemfreq_real":
        lc = np.log(np.maximum(np.bincount(i, minlength=I), 1).astype(float))
        z = (lc - lc.mean()) / lc.std()
        delta = -ITEMFREQ_REAL_K * z + np.sqrt(1 - ITEMFREQ_REAL_K ** 2) * delta
    else:
        raise ValueError(family)
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + slope * np.log1p(df.opp.values))))
    y = (rng.random(len(df)) < pt).astype(np.int32)
    return y, pt


def world_sha(y, pt) -> str:
    import hashlib
    return hashlib.sha256(np.ascontiguousarray(y).tobytes() + np.ascontiguousarray(pt).tobytes()).hexdigest()
# ---------------------------------------------------------------- end of the copy


def _construct(df, seed, mode, K=None):
    """Self-test only: planted's draws with the slope multipliers applied (mode 'full') or the itemfreq construction at
    an arbitrary K (mode 'K'), to check the copy against R.truth bit for bit."""
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    slope = 0.3
    if mode == "full":
        Lu = np.exp(rng.normal(0, 0.5, nl))
        Mc = np.exp(rng.normal(0, 0.5, int(c.max()) + 1))
        slope = 0.3 * Lu[u] * Mc[c]
    else:
        lc = np.log(np.maximum(np.bincount(i, minlength=I), 1).astype(float))
        z = (lc - lc.mean()) / lc.std()
        delta = -K * z + np.sqrt(1 - K ** 2) * delta
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + slope * np.log1p(df.opp.values))))
    y = (rng.random(len(df)) < pt).astype(np.int32)
    return y, pt


_C = {}


def setup(corpus):
    """Bind flight 1's module to the corpus's G6 cache (through flight2.g6_cache and its refusals), as flight2.job_e3's
    process is bound (FLIGHT1_SCRATCH = the cache); df and the fold masks as job_e3 builds them."""
    if _C:
        assert _C["corpus"] == corpus
        return _C
    assert corpus in CORPORA, corpus
    import flight2 as F2
    cache = F2.g6_cache(corpus)                        # REFUSED for anything under half B's folder
    os.environ["FLIGHT1_SCRATCH"] = str(cache)
    import preflight2 as PF
    FB = PF.flight1()
    assert Path(FB.SCR).resolve() == Path(cache).resolve()
    import flight2_floor as FL
    F, R, LB, KT = FL.libs()
    assert F is FB
    df, Q = FB.rows("main")
    users = df.user_id.values
    folds = FB.kt().folds(np.unique(users))
    _C.update(corpus=corpus, F2=F2, PF=PF, FB=FB, FL=FL, R=R, LB=LB, df=df, users=users, folds=folds, cache=cache)
    return _C


def wdir(corpus):
    return WORK / corpus


# ---------------------------------------------------------------- self-test
def selftest(corpus):
    C = setup(corpus)
    df, R, FL = C["df"], C["R"], C["FL"]
    import g6_slopes_offset as GS
    res = {"corpus": corpus}
    res["seeds_equal_flight2_floor"] = (list(SLOPE_SEEDS) == list(FL.SLOPE_SEEDS)
                                        and list(ITEM_SEEDS) == list(FL.ITEM_SEEDS))
    no_out = df.drop(columns=[c for c in ("correct", "help", "cfa", "inc", "hints") if c in df.columns])
    eq = lambda a, b: bool(np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]))
    chk = {}
    for s in SLOPE_SEEDS:
        tw = planted(no_out, "slopes_twin", s, R)
        chk[f"slopes_twin s{s} == truth_variant none"] = eq(tw, GS.truth_variant(df, s, "none")[:2])
        chk[f"full construction s{s} == truth slopes"] = eq(_construct(df, s, "full"), R.truth(df, "slopes", s))
    for s in ITEM_SEEDS:
        tw = planted(no_out, "itemfreq_twin", s, R)
        chk[f"itemfreq_twin s{s} == truth plain"] = eq(tw, R.truth(df, "plain", s))
        chk[f"K=0.5 construction s{s} == truth itemfreq"] = eq(_construct(df, s, "K", 0.5), R.truth(df, "itemfreq", s))
        chk[f"K=0 construction s{s} == itemfreq_twin"] = eq(_construct(df, s, "K", 0.0), tw)
        chk[f"K=0.110 construction s{s} == itemfreq_real"] = eq(_construct(df, s, "K", ITEMFREQ_REAL_K),
                                                                planted(no_out, "itemfreq_real", s, R))
    res["checks"] = chk
    res["pass"] = bool(res["seeds_equal_flight2_floor"] and all(chk.values()))
    wdir(corpus).mkdir(parents=True, exist_ok=True)
    (wdir(corpus) / "selftest.json").write_text(json.dumps(res, indent=1))
    print(corpus, "SELFTEST", "PASS" if res["pass"] else "FAIL", [k for k, v in chk.items() if not v], flush=True)
    return 0 if res["pass"] else 1


# ---------------------------------------------------------------- one fit
def fit(corpus, fam, seed, fold):
    C = setup(corpus)
    seed, fold = int(seed), int(fold)
    assert (fam, f"s{seed}", seed) in E3_ONLY
    stem = f"e3null-{fam}-s{seed}-f{fold}"
    d = wdir(corpus)
    if (d / f"{stem}.json").exists():
        print("present", stem)
        return 0
    F2, PF, df = C["F2"], C["PF"], C["df"]
    y, pt = planted(df, fam, seed, C["R"])
    te = np.isin(C["users"], C["folds"][fold])
    code0 = F2.code_hashes()
    t0 = time.time()
    out, fitted, integ = PF.run_e3(df, y, te, F2.GAP_FORM, arms=False, variant="cur")
    d.mkdir(parents=True, exist_ok=True)
    if out is not None:
        np.savez_compressed(d / f"{stem}.npz", rows=out["rows"], E3=out["E3"])
    rec = {"job": stem, "corpus": corpus, "world": [fam, f"s{seed}"], "seed": seed, "fold": fold,
           "gap_term": F2.GAP_FORM, "seconds": round(time.time() - t0), "world_sha256": world_sha(y, pt),
           "code_sha256_start": code0, "code_sha256": F2.code_hashes(),
           "maxrss_mb": round(__import__("resource").getrusage(__import__("resource").RUSAGE_SELF).ru_maxrss / 1024), **integ}
    (d / f"{stem}.json").write_text(json.dumps(rec, indent=1, default=float))
    print(json.dumps({k: rec.get(k) for k in ("job", "seconds", "maxrss_mb", "clipped_share", "valid", "error")}, default=float),
          flush=True)
    return 0


def pool(corpora, workers):
    """Every missing fit of the listed corpora, `workers` subprocesses (one corpus binding per process)."""
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(c, fam, str(s), str(k)) for c in corpora.split(",") for fam, _, s in E3_ONLY for k in FOLDS
            if not (wdir(c) / f"e3null-{fam}-s{s}-f{k}.json").exists()]
    print(time.strftime("%H:%M:%S"), "jobs", len(jobs), flush=True)

    def run(j):
        r = subprocess.run([sys.executable, __file__, "fit", *j], capture_output=True, text=True)
        return " ".join(j), (r.stdout.strip().splitlines() or [""])[-1][:240], f"exit {r.returncode}", \
            (r.stderr[-400:] if r.returncode else "")
    with ThreadPoolExecutor(max_workers=int(workers)) as ex:
        for res in ex.map(run, jobs):
            print(time.strftime("%H:%M:%S"), *res, flush=True)


# ---------------------------------------------------------------- scoring
def tcrit(k):
    from scipy.stats import t
    return float(t.ppf(0.975, k - 1))


def mean_ci(v):
    v = np.asarray(v, float)
    if len(v) < 2:
        return {"n": int(len(v)), "mean": float(v.mean()) if len(v) else None, "se": None, "ci": None}
    m, se = float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v)))
    return {"n": int(len(v)), "mean": m, "se": se, "ci": [m - tcrit(len(v)) * se, m + tcrit(len(v)) * se]}


def clauses_v2(W, valid):
    """A12.2 (e) on one set. W: [{family, world, T, ci, covers0, boot_se, systematic}] for every world (invalid ones
    carry valid False and no numbers); valid: {(family, world): bool}. Every value unrounded."""
    VJ = [w for w in W if w["family"] in JUDGED and valid[(w["family"], w["world"])]]
    T = np.array([w["T"] for w in VJ])
    k = len(T)
    m, sd = float(T.mean()), float(T.std(ddof=1))
    h = tcrit(k) * sd / np.sqrt(k)
    pooled = {"k": k, "mean": m, "sd": sd, "se": sd / np.sqrt(k), "ci": [m - h, m + h], "t": tcrit(k)}
    n_ex = sum(not w["covers0"] for w in VJ)
    sysd = {(w["family"], w["world"]): w["systematic"] for w in W if "systematic" in w}
    pt = [w["systematic"] for w in VJ if w["family"] in PLAIN_TYPE]
    fam_means = {f: (float(np.mean([w["systematic"] for w in W if w["family"] == f and "systematic" in w]))
                     if any(w["family"] == f and "systematic" in w for w in W) else None)
                 for f in ("plain", "slopes_twin", "itemfreq_twin", "slopes", "itemfreq_real", "itemfreq")}

    def paired(fam):
        tw = PAIRS[fam]
        names = sorted({w["world"] for w in W if w["family"] == fam})
        use = [n for n in names if valid[(fam, n)] and valid[(tw, n)]]
        d = [sysd[(fam, n)] - sysd[(tw, n)] for n in use]
        return mean_ci(d) | {"pairs": use, "dropped": [n for n in names if n not in use],
                             "per_pair": dict(zip(use, d))}
    hs, hr, hf = paired("slopes"), paired("itemfreq_real"), None
    # the stress family: its systematic over every world with a computed fit (computed whether or not valid)
    tw = PAIRS["itemfreq"]
    st_names = sorted({w["world"] for w in W if w["family"] == "itemfreq"})
    st_use = [n for n in st_names if valid[(tw, n)] and ("itemfreq", n) in sysd]
    hf = mean_ci([sysd[("itemfreq", n)] - sysd[(tw, n)] for n in st_use]) | {"pairs": st_use}
    return {"pooled": pooled, "N_centring": bool(-EDGE <= pooled["ci"][0] and pooled["ci"][1] <= EDGE),
            "ci_excluding_0": n_ex, "judged_valid_worlds": k, "N_calibration": n_ex <= MAX_EXCL_30,
            "sd_over_median_boot_se_report_only": sd / float(np.median([w["boot_se"] for w in VJ])),
            "plain_type": mean_ci(pt), "plain_type_pass": bool(abs(float(np.mean(pt))) <= FAM_EDGE),
            "slopes_paired": hs, "slopes_paired_pass": bool(hs["mean"] is not None and abs(hs["mean"]) <= FAM_EDGE),
            "itemfreq_real_paired": hr,
            "itemfreq_real_paired_pass": bool(hr["mean"] is not None and abs(hr["mean"]) <= FAM_EDGE),
            "family_mean_systematic_report_only": fam_means,
            "stress": {"systematic_mean": fam_means["itemfreq"], "paired": hf,
                       "paired_read": len(st_use) == len(st_names)}}


def score(corpus):
    import copy
    C = setup(corpus)
    import score_flight2 as SF
    SF.setup(C["cache"])
    FB, FL, R, df = SF.FB, C["FL"], C["R"], C["df"]
    assert SF.FB is C["FB"]
    st = json.loads((wdir(corpus) / "selftest.json").read_text())
    S = FB.sets(df)[0]
    P = C["F2"].paths(f"g6-{corpus}")
    seeds = {n: s for _, n, s in FL.all_worlds()}
    worlds = []                                        # (family, name, y, p_true, fit loader, record)
    for fam, name, _ in FL.world_list():
        y, pt, _ = FL.planted(df, fam, name, seeds[name])
        worlds.append((fam, name, y, pt, P["sealed"] / f"e3null-{fam}-{name}-f{{k}}.npz",
                       P["integ"] / f"e3null-{fam}-{name}-f{{k}}.json"))
    sha_bad = []
    for fam, name, seed in E3_ONLY:
        y, pt = planted(df, fam, seed, R)
        worlds.append((fam, name, y, pt, wdir(corpus) / f"e3null-{fam}-{name}-f{{k}}.npz",
                       wdir(corpus) / f"e3null-{fam}-{name}-f{{k}}.json"))
        sh = world_sha(y, pt)
        sha_bad += [f"{fam}:{name}:f{k}" for k in FOLDS if Path(str(worlds[-1][5]).format(k=k)).exists()
                    and json.loads(Path(str(worlds[-1][5]).format(k=k)).read_text()).get("world_sha256") != sh]
    _rd = lambda fp: json.loads(fp.read_text()) if fp.exists() else {}
    recs = {(f, n, k): _rd(Path(str(rp).format(k=k))) for f, n, _, _, _, rp in worlds for k in FOLDS}
    valid = {(f, n): all(SF.SP2._c7(recs[(f, n, k)]) for k in FOLDS) for f, n, *_ in worlds}
    clipped = {f"{f}:{n}": [recs[(f, n, k)].get("clipped_share") for k in FOLDS] for f, n, *_ in worlds}
    out = {"corpus": corpus, "selftest": st["pass"], "world_sha_mismatch": sha_bad, "sets": {},
           "rows": int(len(df)), "validity": {}}
    preds = {}
    for f, n, y, pt, fp, _ in worlds:
        p = np.full(len(df), np.nan)
        for k in FOLDS:
            if Path(str(fp).format(k=k)).exists():
                e = np.load(str(fp).format(k=k))
                p[e["rows"]] = e["E3"]
        preds[(f, n)] = p
    for sname, mask in (("all", None), ("U", S["U"])):
        ctx = SF.ctx_judged(df, mask)
        W = []
        for f, n, y, pt, _, _ in worlds:
            p = preds[(f, n)]
            if not np.isfinite(p).all():
                W.append({"family": f, "world": n, "valid": False, "note": "fit missing (no prediction)"})
                valid[(f, n)] = False
                continue
            r = SF.RR.summ(*FB.stat(2, ctx, y - p))
            sy = float(FB.stat(2, ctx, pt - p)[0].mean())
            W.append({"family": f, "world": n, "valid": valid[(f, n)], "T": r["T"], "ci": r["ci"],
                      "boot_se": r["boot_se"], "covers0": r["covers0"], "systematic": sy})
        out["sets"][sname] = clauses_v2(W, valid) | {"worlds": W}
    nj = [f"{f}:{n}" for (f, n), v in valid.items() if not v and f in JUDGED]
    out["validity"] = {"invalid_judged_worlds": len(nj), "invalid_judged": nj, "pass": len(nj) <= MAX_INVALID,
                       "invalid_all": [f"{f}:{n}" for (f, n), v in valid.items() if not v],
                       "clipped_shares": clipped,
                       "stress_fits_over_cap": sum(1 for (f, n, k), r in recs.items()
                                                   if f == "itemfreq" and not SF.SP2._c7(r)),
                       "stress_clip_range": [min(x for f, n, *_ in worlds if f == "itemfreq" for x in clipped[f"{f}:{n}"]),
                                             max(x for f, n, *_ in worlds if f == "itemfreq" for x in clipped[f"{f}:{n}"])]}
    out["fit_seconds_median_new"] = float(np.median([recs[(f, n, k)].get("seconds", np.nan) for f, n, _ in E3_ONLY
                                                     for k in FOLDS]))
    out["new_fit_code_sha256_constant"] = len({json.dumps(recs[(f, n, k)].get("code_sha256"), sort_keys=True)
                                               for f, n, _ in E3_ONLY for k in FOLDS}) == 1
    # ---- reproduction checks
    rep = {}
    gr = HERE / "out" / f"flight2-e3null-rehearsal-{corpus}.json"
    a = {(w["family"], w["world"]): w for w in out["sets"]["all"]["worlds"]}
    u_ = {(w["family"], w["world"]): w for w in out["sets"]["U"]["worlds"]}
    if corpus in ("bridge06", "assist17"):
        g = json.loads(gr.read_text())["e3_null_rule"]["sets"]
        dif = []
        for sn, mine in (("all", a), ("U", u_)):
            for w in g[sn]["worlds"]:
                m = mine[(w["family"], w["world"])]
                dif += [abs(m["T"] - w["T"]), abs(m["systematic"] - w["systematic"])]
        rep["reused_vs_committed_G6_record_max_abs"] = float(max(dif))
        rep["reused_vs_committed_G6_record_n"] = len(dif)
    if corpus in ("A", "assist17"):
        dj = json.loads((HERE / "out" / "audit" / "g6-slopes-diagnosis-2026-11-10.json").read_text())
        if corpus == "A":
            dif = [abs(a[(r["family"], r["world"])]["systematic"] - r["T"]) for r in dj["decomp-A"]["e3_cached"]]
            rep["reused_vs_slopes_diagnosis_systematic_max_abs"] = float(max(dif))
            rep["reused_vs_slopes_diagnosis_n"] = len(dif)
        pre = "refit-none" if corpus == "A" else "r17-none"
        mx, n = 0.0, 0
        for s in SLOPE_SEEDS:
            for k in FOLDS:
                fo, fn = SP / "g6slopes" / f"{pre}-s{s}-f{k}.npz", wdir(corpus) / f"e3null-slopes_twin-s{s}-f{k}.npz"
                if fo.exists() and fn.exists():
                    eo, en = np.load(fo), np.load(fn)
                    assert np.array_equal(eo["rows"], en["rows"])
                    mx, n = max(mx, float(np.max(np.abs(eo["E3"] - en["E3"])))), n + 1
        rep["slopes_twin_vs_diagnosis_none_max_abs_P"] = mx
        rep["slopes_twin_vs_diagnosis_none_folds"] = n
    out["reproduction"] = rep
    # ---- verdict
    A, U = out["sets"]["all"], out["sets"]["U"]
    invalid_reason = None
    if not st["pass"]:
        invalid_reason = "world self-test failed"
    elif sha_bad:
        invalid_reason = f"planted world differs from its fit's ({len(sha_bad)})"
    elif any(w.get("note") for w in A["worlds"]):
        invalid_reason = "fit missing: " + ", ".join(f"{w['family']}:{w['world']}" for w in A["worlds"] if w.get("note"))
    elif any(v > 1e-12 for kk, v in rep.items() if kk.startswith("reused") and kk.endswith("max_abs")):
        invalid_reason = "reused fits do not reproduce their committed values"
    fails = [nm for nm, ok in (("validity", out["validity"]["pass"]),
                               ("N-centring all rows", A["N_centring"]), ("N-centring U", U["N_centring"]),
                               ("N-calibration all rows", A["N_calibration"]), ("N-calibration U", U["N_calibration"]),
                               ("plain-type family", A["plain_type_pass"]), ("slopes paired", A["slopes_paired_pass"]),
                               ("item frequency (real strength) paired", A["itemfreq_real_paired_pass"])) if not ok]
    out["clauses_failed"] = fails
    out["verdict"] = (f"INVALID ({invalid_reason})" if invalid_reason else
                      "E3 NULL RULE V2: PASS" if not fails else "E3 NULL RULE V2: FAIL: " + ", ".join(fails))
    out["screen_label"] = "SCREEN V2 (A12.5): " + out["verdict"].replace("E3 NULL RULE V2: ", "")
    hf = A["stress"]["paired"]
    out["stress_line"] = (f"ITEM-FREQUENCY STRESS FAMILY (report only): systematic {A['stress']['systematic_mean']:+.4f}, "
                          + (f"paired {hf['mean']:+.4f} [{hf['ci'][0]:+.4f}, {hf['ci'][1]:+.4f}]"
                             if A["stress"]["paired_read"] else "paired NOT READ (invalid twins)")
                          + f", {out['validity']['stress_fits_over_cap']} of 25 fits over the clip cap "
                          f"({out['validity']['stress_clip_range'][0]:.3f}-{out['validity']['stress_clip_range'][1]:.3f})")
    (WORK / f"score-{corpus}.json").write_text(json.dumps(out, indent=1, default=float))
    print(corpus, out["verdict"], "|", out["stress_line"], flush=True)
    return 0


def _f(v, d=4):
    return "n/a" if v is None else f"{v:+.{d}f}"


def report():
    """Aggregates into out/audit (per-world values and clause numbers only; no per-row value)."""
    prior = json.loads((HERE / "out" / "ledger" / "prior-g6-v2-screen.json").read_text())
    sc = {c: json.loads((WORK / f"score-{c}.json").read_text()) for c in CORPORA if (WORK / f"score-{c}.json").exists()}
    v = {c: sc[c]["verdict"] if c in sc else "INVALID (not scored)" for c in CORPORA}
    if any(v[c].startswith("INVALID") for c in ("A", "bridge06")):
        overall = "STOPPED (" + "; ".join(f"{c}: {v[c]}" for c in ("A", "bridge06") if v[c].startswith("INVALID")) + ")"
    elif all(v[c] == "E3 NULL RULE V2: PASS" for c in ("A", "bridge06")):
        overall = "SCREEN: GO (half A and bridge06 PASS)"
    else:
        overall = "SCREEN: NO GO (" + "; ".join(f"{'half A' if c == 'A' else c}: {', '.join(sc[c]['clauses_failed'])}"
                                              for c in ("A", "bridge06") if v[c] != "E3 NULL RULE V2: PASS") + ")"
    comp = {}
    for c in CORPORA:
        js = [json.loads(p.read_text()) for p in wdir(c).glob("e3null-*.json")]
        comp[c] = {"fits": len(js), "core_hours": round(sum(j["seconds"] for j in js) / 3600, 2),
                   "median_seconds": float(np.median([j["seconds"] for j in js])) if js else None,
                   "max_rss_mb": max((j.get("maxrss_mb") or 0) for j in js) if js else None,
                   "errors": [j["job"] for j in js if j.get("error")]}
    slim = {}
    for c, s in sc.items():
        slim[c] = {k: s[k] for k in ("verdict", "screen_label", "clauses_failed", "stress_line", "validity",
                                     "reproduction", "world_sha_mismatch", "selftest", "rows",
                                     "new_fit_code_sha256_constant")}
        slim[c]["sets"] = {sn: {k: x for k, x in st.items() if k != "worlds"}
                           | {"worlds": [{k: w.get(k) for k in ("family", "world", "valid", "T", "ci", "covers0",
                                                                  "systematic")} for w in st["worlds"]]}
                           for sn, st in s["sets"].items()}
    rec = {"what": "G6 version-2 screen (A12.5 item 1): E3's null rule version 2 (A12.2 (e)) on spent corpora; a screen, "
                   "not the G6 gate (never read as one)",
           "prior": "out/ledger/prior-g6-v2-screen.json (committed first and alone)",
           "script": "diag/g6_v2_screen.py", "overall": overall, "verdicts": v,
           "prior_p_pass": {c: prior["corpora"][c]["p_pass"] for c in CORPORA}, "corpora": slim, "compute": comp,
           "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    OUTJ.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    L = [f"# G6 version-2 screen ({DATE})", "",
         "Amendment 12 DRAFT A12.5 item 1: E3's null rule version 2 (A12.2 (e)) read on spent half A, bridge06 and "
         "assist17 before the pinned diff is applied. **A screen, not the G6 gate; never read as one.** Prior: "
         "`out/ledger/prior-g6-v2-screen.json` (committed first and alone). Script: `diag/g6_v2_screen.py` "
         ". The 100 existing G6 fits per corpus are reused; the 15 E3-only worlds per corpus (slopes_twin, "
         "itemfreq_twin, itemfreq_real at K = 0.110) were fitted fresh, 5 folds each, exactly as `flight2.job_e3` fits a "
         "null job. No pinned file edited; no half-B file, sealed output or untouched corpus read.", "",
         f"**{overall}**", ""]
    L += ["| corpus | verdict (A12.2 (e) strings) | prior P(PASS) |", "|---|---|---|"]
    L += [f"| {c} | `{v[c]}` | {prior['corpora'][c]['p_pass']:.2f} |" for c in CORPORA]
    L += ["", "## Clauses (all rows unless marked; limits: N-centring +-.005, families +-.0025, at most 4 of 30 CIs "
              "excluding 0, at most 1 invalid judged world)", "",
          "| clause | " + " | ".join(CORPORA) + " |", "|---|" + "---|" * len(CORPORA)]

    def row(name, fn):
        L.append(f"| {name} | " + " | ".join(fn(sc[c]) if c in sc else "n/a" for c in CORPORA) + " |")
    row("invalid judged worlds", lambda s: f"{s['validity']['invalid_judged_worlds']} ({', '.join(s['validity']['invalid_judged']) or 'none'})")
    for sn in ("all", "U"):
        row(f"N-centring {sn}: pooled T [t-CI] (k)", lambda s, sn=sn: (
            f"{_f(s['sets'][sn]['pooled']['mean'])} [{_f(s['sets'][sn]['pooled']['ci'][0])}, "
            f"{_f(s['sets'][sn]['pooled']['ci'][1])}] ({s['sets'][sn]['pooled']['k']})"))
        row(f"N-calibration {sn}: CIs excluding 0", lambda s, sn=sn: f"{s['sets'][sn]['ci_excluding_0']} of {s['sets'][sn]['judged_valid_worlds']}")
    row("plain-type family: mean (SE, n)", lambda s: (
        f"{_f(s['sets']['all']['plain_type']['mean'])} [{_f(s['sets']['all']['plain_type']['ci'][0])}, "
        f"{_f(s['sets']['all']['plain_type']['ci'][1])}] ({s['sets']['all']['plain_type']['n']})"))
    for key, nm in (("slopes_paired", "slopes paired H_s [t-CI] (pairs)"),
                    ("itemfreq_real_paired", "item frequency (real) paired H_r [t-CI] (pairs)")):
        row(nm, lambda s, key=key: (
            f"{_f(s['sets']['all'][key]['mean'])} "
            + (f"[{_f(s['sets']['all'][key]['ci'][0])}, {_f(s['sets']['all'][key]['ci'][1])}]"
               if s['sets']['all'][key]['ci'] else "[no CI: one pair]")
            + f" ({s['sets']['all'][key]['n']}; dropped {', '.join(s['sets']['all'][key]['dropped']) or 'none'})"))
    row("SD / median boot SE (report only)", lambda s: f"{s['sets']['all']['sd_over_median_boot_se_report_only']:.2f}")
    L += ["", "## Family means of the systematic part (report only, all rows)", "",
          "| family | " + " | ".join(CORPORA) + " |", "|---|" + "---|" * len(CORPORA)]
    for fam in ("plain", "slopes_twin", "itemfreq_twin", "slopes", "itemfreq_real", "itemfreq"):
        row(fam, lambda s, fam=fam: _f(s["sets"]["all"]["family_mean_systematic_report_only"][fam]))
    L += ["", "## Stress family (registered itemfreq, disclosed, never judged)", ""]
    L += [f"- {c}: `{sc[c]['stress_line']}`" for c in CORPORA if c in sc]
    L += ["", "## Reproduction and integrity checks", ""]
    for c in CORPORA:
        if c in sc:
            L.append(f"- {c}: world self-tests {'PASS' if sc[c]['selftest'] else 'FAIL'}; planted-world sha mismatches "
                     f"{len(sc[c]['world_sha_mismatch'])}; " + "; ".join(f"{k} {x}" for k, x in sc[c]["reproduction"].items())
                     + f"; new fits all at one code hash: {sc[c]['new_fit_code_sha256_constant']}")
    L += ["", "## Compute", ""]
    L += [f"- {c}: {comp[c]['fits']} new fits, {comp[c]['core_hours']} core-hours, median {comp[c]['median_seconds']} s, "
          f"max RSS {comp[c]['max_rss_mb']} MB, errors {comp[c]['errors'] or 'none'}" for c in CORPORA]
    L += ["", "Local, 2 processes, nice 19; nothing rented.", ""]
    OUTM.write_text("\n".join(L) + "\n")
    print(overall)
    for c in CORPORA:
        print(c, v[c])
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "selftest":
        sys.exit(selftest(a[1]))
    if a[0] == "fit":
        sys.exit(fit(*a[1:5]))
    if a[0] == "pool":
        sys.exit(pool(a[1], a[2]))
    if a[0] == "score":
        sys.exit(score(a[1]))
    if a[0] == "report":
        sys.exit(report())
    raise SystemExit(__doc__)
