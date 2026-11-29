"""G6 version-2 screen diagnosis (PROCESS 47 for; 10-11 Nov 2026): why half A's screen read
`E3 NULL RULE V2: FAIL: validity, item frequency (real strength) paired` (6 invalid judged worlds against an allowance of
1), and what four options for the item-frequency family and the validity clause would read on half A.

Prior, committed first and alone: out/ledger/prior-g6-v2-diagnosis.json.
Write-up: out/audit/g6-v2-diagnosis-2026-11-10.md; aggregates: out/audit/g6-v2-diagnosis-2026-11-10.json.

Reads (spent half A only, through diag/g6_v2_screen.py's own binding and refusals): the 100 committed G6 E3 null fits
(<scratch>/flight2/g6-A, read only), the screen's 75 E3-only fits (<scratch>/g6v2/A, read only), the planted worlds
(recomputed). It refits nothing that the screen scores. Mode `refit` re-runs ONE fold fit exactly as the screen's `fit`
does (preflight2.run_e3, flight2.GAP_FORM, arms False, variant cur), into <scratch>/g6diag only, to read the gap-term
optimiser's own message (the screen's records keep only `converged`), and checks the refit reproduces the saved P.

The clip flag is rebuilt from (P, y, c, d) by diag/g6_itemfreq_clipping.clip_proxy (section 1: checked there
against fstep.step's exact J and against every record; checked again here against every record read), (c, d) read off
the P range on estimator's grids.

Options (stated in the prior before any per-fit read):
  a  the validity cap as registered (C7: clipped <= .10, gap passes converged, finite, no error);
  b  a clip cap set per corpus from that corpus's 50 registered plain fold fits only: max(.10, mean + 4 SD);
  c  the item-frequency (real strength) pair judged on the rows not clipped in either member of the pair, its worlds'
     clip-cap failures not counted as invalid (every other criterion still applies); every other clause as registered;
  d  disclose only (A12.9 Q3): itemfreq_real dropped from the judged set (25 judged worlds); itemfreq_twin kept.
Plus, report only, the paired offset each item-frequency family carries on ALL rows with validity ignored (the fits
exist), and option c's row selection applied to the stress family whose positive offset is known, as the check of
whether c would hide a false PASS.

No pinned file is edited; E3 is not changed. Per-row values stay in <working copy>/g6diag. One process, nice 19.
DATA: spent algebra0607 half A (`kddcup2010-algebra0607`; DataShop terms, research use, no redistribution); only
planted outcomes are read. Modes (positional): refit FAMILY SEED FOLD | analyse | report
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "diag"))
import g6_v2_screen as GV  # noqa: E402  (sets nice 19, one thread, the scratch env, as the screen runs)

import numpy as np  # noqa: E402

SP = GV.SP
WORK = SP / "g6diag"
DATE = "2026-11-10"
OUTJ = HERE / "out" / "audit" / f"g6-v2-diagnosis-{DATE}.json"
OUTM = HERE / "out" / "audit" / f"g6-v2-diagnosis-{DATE}.md"
GRID_D = (0.90, 0.93, 0.95, 0.97, 0.99, 1.0)        # estimator.GRID_D (as g6_itemfreq_clipping)
CR_GRID_C = (0.0, 0.02, 0.05)
CAL_BINS = [(0, 0), (1, 2), (3, 9), (10, 29), (30, 99), (100, 10 ** 9)]
CORPUS = "A"


def cd_from_P(P):
    hi, lo = float(np.max(P)), float(np.min(P))
    return max(g for g in CR_GRID_C if g <= lo + 1e-12), min(g for g in GRID_D if g >= hi - 1e-12)


def clip_proxy(P, y, c, d):
    """diag/g6_itemfreq_clipping.clip_proxy, copied (importing it would rebind flight 1 to its own cache)."""
    L = np.clip((P - c) / (d - c), 0, 1)
    Pc = np.clip(P, 1e-9, 1 - 1e-9)
    q = (d - c) * L * (1 - L)
    br0 = q / (1 - Pc) + 1 - 2 * L
    br1 = q / Pc - (1 - 2 * L)
    return (np.where(y == 1, br1, br0) <= 0) | (q < 1e-10)


def worlds():
    """[(family, name, y, p_true, npz pattern, record pattern)] for the 35 worlds, as GV.score builds them."""
    C = GV.setup(CORPUS)
    df, FL, R = C["df"], C["FL"], C["R"]
    P = C["F2"].paths(f"g6-{CORPUS}")
    seeds = {n: s for _, n, s in FL.all_worlds()}
    W = []
    for fam, name in [(f, n) for f, n, _ in FL.world_list()]:
        y, pt, _ = FL.planted(df, fam, name, seeds[name])
        W.append((fam, name, y, pt, str(P["sealed"] / f"e3null-{fam}-{name}-f{{k}}.npz"),
                  str(P["integ"] / f"e3null-{fam}-{name}-f{{k}}.json")))
    for fam, name, seed in GV.E3_ONLY:
        y, pt = GV.planted(df, fam, seed, R)
        W.append((fam, name, y, pt, str(GV.wdir(CORPUS) / f"e3null-{fam}-{name}-f{{k}}.npz"),
                  str(GV.wdir(CORPUS) / f"e3null-{fam}-{name}-f{{k}}.json")))
    return W


# ---------------------------------------------------------------- one refit, to read the gap optimiser's message
def refit(fam, seed, fold):
    C = GV.setup(CORPUS)
    seed, fold = int(seed), int(fold)
    df, F2, PF = C["df"], C["F2"], C["PF"]
    y, pt = GV.planted(df, fam, seed, C["R"])
    te = np.isin(C["users"], C["folds"][fold])
    t0 = time.time()
    out, fitted, integ = PF.run_e3(df, y, te, F2.GAP_FORM, arms=False, variant="cur")
    saved = np.load(GV.wdir(CORPUS) / f"e3null-{fam}-s{seed}-f{fold}.npz")
    rec = json.loads((GV.wdir(CORPUS) / f"e3null-{fam}-s{seed}-f{fold}.json").read_text())
    res = {"world": f"{fam}:s{seed}", "fold": fold, "seconds": round(time.time() - t0),
           "reproduces_saved_P_max_abs": float(np.max(np.abs(out["E3"] - saved["E3"]))),
           "rows_equal": bool(np.array_equal(out["rows"], saved["rows"])),
           "clipped_share": integ["clipped_share"], "saved_clipped_share": rec["clipped_share"],
           "gap_converged": integ["gap_converged"], "saved_gap_converged": rec["gap_converged"],
           "gap_fit": fitted.get("gap_fit"), "beta": fitted.get("beta")}
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / f"refit-{fam}-s{seed}-f{fold}.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps({k: res[k] for k in ("world", "fold", "reproduces_saved_P_max_abs", "clipped_share",
                                          "gap_converged")}, default=float), flush=True)
    return 0


# ---------------------------------------------------------------- analysis
def analyse():
    C = GV.setup(CORPUS)
    import score_flight2 as SF
    SF.setup(C["cache"])
    FB, df = SF.FB, C["df"]
    it = df.item_id.values
    I = int(it.max()) + 1
    te = {k: np.isin(C["users"], C["folds"][k]) for k in GV.FOLDS}
    ncal = {k: np.bincount(it[~te[k]], minlength=I) for k in GV.FOLDS}
    W = worlds()
    fits, preds, clip = [], {}, {}
    proxy_diff = 0.0
    for fam, name, y, pt, fp, rp in W:
        p = np.full(len(df), np.nan)
        cl = np.zeros(len(df), bool)
        for k in GV.FOLDS:
            e = np.load(fp.format(k=k))
            r = json.loads(Path(rp.format(k=k)).read_text())
            rows, P = e["rows"], e["E3"]
            p[rows] = P
            c, d = cd_from_P(P)
            yy = y[rows]
            cf = clip_proxy(P, yy, c, d)
            cl[rows] = cf
            proxy_diff = max(proxy_diff, abs(float(cf.mean()) - r["clipped_share"]))
            nc = ncal[k][it[rows]]
            band = np.select([(nc >= a) & (nc <= b) for a, b in CAL_BINS], range(len(CAL_BINS)))
            fits.append({"family": fam, "world": name, "fold": k, "c": c, "d": d, "clipped_share": r["clipped_share"],
                         "proxy": float(cf.mean()), "c7_valid": bool(SF.SP2._c7(r)),
                         "fails": [x for x, bad in (("clip cap", r.get("clipped_share", 1) > FB.CLIP_MAX),
                                                    ("gap pass not converged", not all(r.get("gap_converged") or [True])),
                                                    ("non-finite", not r.get("all_finite")),
                                                    ("error", bool(r.get("error")))) if bad],
                         "gap_converged": r.get("gap_converged"), "gap_iterations": r.get("gap_iterations"),
                         "band_rows": [int((band == j).sum()) for j in range(len(CAL_BINS))],
                         "band_clipped": [int(cf[band == j].sum()) for j in range(len(CAL_BINS))],
                         "band_err": [float((P - pt[rows])[band == j].sum()) for j in range(len(CAL_BINS))],
                         "wrong_share_clipped": float((yy[cf] == 0).mean()) if cf.any() else None})
            # d counterfactual at fixed state: the clip share this fit would have at each grid d
            L = np.clip((P - c) / (d - c), 0, 1)
            fits[-1]["clip_at_d"] = {str(d2): float(clip_proxy(c + (d2 - c) * L, yy, c, d2).mean())
                                     for d2 in (0.90, 0.93, 0.95, 0.97)}
        preds[(fam, name)], clip[(fam, name)] = p, cl
    out = {"proxy_vs_record_max_abs": proxy_diff, "fits": fits, "cap": FB.CLIP_MAX}

    # ---- plain clip distribution and option b's cap (derivation in the prior)
    pl = np.array([f["clipped_share"] for f in fits if f["family"] == "plain"])
    capb = max(FB.CLIP_MAX, float(pl.mean() + 4 * pl.std(ddof=1)))
    out["plain_clip"] = {"n": int(len(pl)), "mean": float(pl.mean()), "sd": float(pl.std(ddof=1)),
                         "min": float(pl.min()), "max": float(pl.max()), "cap_b": capb,
                         "cap_minus_mean_in_sd": float((FB.CLIP_MAX - pl.mean()) / pl.std(ddof=1))}
    ptype = np.array([f["clipped_share"] for f in fits if f["family"] in GV.PLAIN_TYPE + ("slopes",)])
    out["plain_type_and_slopes_clip"] = {"n": int(len(ptype)), "mean": float(ptype.mean()),
                                         "sd": float(ptype.std(ddof=1)), "max": float(ptype.max()),
                                         "over_cap": int((ptype > FB.CLIP_MAX).sum())}

    # ---- the score, parameterised (GV.score's arithmetic; masks and validity per option)
    S = FB.sets(df)[0]
    recs = {(f, n, k): json.loads(Path(rp.format(k=k)).read_text()) for f, n, _, _, _, rp in W for k in GV.FOLDS}

    def c7(r, cap, gap_last=False):
        gc = r.get("gap_converged")
        if gap_last and gc:          # option e: only the last gap pass's flag (the pass whose theta is used)
            gc = gc[-1:]
        return bool(r.get("all_finite") and r.get("clipped_share", 1) <= cap and not r.get("error")
                    and (gc is None or (len(gc) > 0 and all(gc))))

    def run(cap=None, clip_exempt=(), mask_pairs=(), judged=GV.JUDGED, ignore_validity=False, gap_last=False):
        cap = FB.CLIP_MAX if cap is None else cap
        valid = {}
        for f, n, *_ in W:
            rr = [recs[(f, n, k)] for k in GV.FOLDS]
            if ignore_validity:
                valid[(f, n)] = True
            elif f in clip_exempt:
                valid[(f, n)] = all(c7(r, 1.0, gap_last) for r in rr)
            else:
                valid[(f, n)] = all(c7(r, cap, gap_last) for r in rr)
        old = GV.JUDGED
        GV.JUDGED = judged
        try:
            res = {}
            for sname, smask in (("all", None), ("U", S["U"])):
                ctx = SF.ctx_judged(df, smask)
                Wl, msys = [], {}
                for f, n, y, pt, _, _ in W:
                    p = preds[(f, n)]
                    cx = ctx
                    pair = next((pp for pp in mask_pairs if f == pp[0]), None)
                    if pair is not None:     # the world on rows clipped in neither member of its pair
                        keep = ~(clip[(pair[0], n)] | clip[(pair[1], n)])
                        cx = SF.ctx_judged(df, keep if smask is None else (keep & smask))
                        yt, ptt = next((w[2], w[3]) for w in W if w[0] == pair[1] and w[1] == n)
                        msys[(pair[0], n)] = (float(FB.stat(2, cx, pt - p)[0].mean()),
                                              float(FB.stat(2, cx, ptt - preds[(pair[1], n)])[0].mean()))
                    r = SF.RR.summ(*FB.stat(2, cx, y - p))
                    sy = float(FB.stat(2, cx, pt - p)[0].mean())
                    Wl.append({"family": f, "world": n, "valid": valid[(f, n)], "T": r["T"], "ci": r["ci"],
                               "boot_se": r["boot_se"], "covers0": r["covers0"], "systematic": sy})
                res[sname] = GV.clauses_v2(Wl, valid) | {"worlds": Wl}
                for fam0, tw0 in mask_pairs:   # the paired mean with BOTH members on the pair's unclipped rows
                    use = [n for (f, n) in msys if f == fam0 and valid[(fam0, n)] and valid[(tw0, n)]]
                    dd = [msys[(fam0, n)][0] - msys[(fam0, n)][1] for n in use]
                    key = "itemfreq_real_paired" if fam0 == "itemfreq_real" else "stress_paired_masked"
                    res[sname][key] = GV.mean_ci(dd) | {"pairs": use, "per_pair": dict(zip(use, dd)),
                                                        "masked_rows": True}
                    if fam0 == "itemfreq_real":
                        res[sname]["itemfreq_real_paired_pass"] = bool(dd and abs(float(np.mean(dd))) <= GV.FAM_EDGE)
        finally:
            GV.JUDGED = old
        nj = [f"{f}:{n}" for (f, n), v in valid.items() if not v and f in judged]
        A, U = res["all"], res["U"]
        fails = [nm for nm, ok in (("validity", len(nj) <= GV.MAX_INVALID),
                                   ("N-centring all rows", A["N_centring"]), ("N-centring U", U["N_centring"]),
                                   ("N-calibration all rows", A["N_calibration"]), ("N-calibration U", U["N_calibration"]),
                                   ("plain-type family", A["plain_type_pass"]), ("slopes paired", A["slopes_paired_pass"]),
                                   ("item frequency (real strength) paired",
                                    A["itemfreq_real_paired_pass"] if "itemfreq_real" in judged else True)) if not ok]
        verdict = "E3 NULL RULE V2: PASS" if not fails else "E3 NULL RULE V2: FAIL: " + ", ".join(fails)
        slim = lambda s: {k: s[k] for k in ("pooled", "ci_excluding_0", "judged_valid_worlds", "plain_type",
                                             "slopes_paired", "itemfreq_real_paired", "stress",
                                             "family_mean_systematic_report_only", "stress_paired_masked") if k in s}
        return {"verdict": verdict, "invalid_judged": nj, "cap": cap, "sets": {k: slim(v) for k, v in res.items()},
                "worlds_all": res["all"]["worlds"]}

    opts = {}
    opts["a"] = run()
    opts["b"] = run(cap=capb)
    opts["c"] = run(clip_exempt=("itemfreq_real",), mask_pairs=(("itemfreq_real", "itemfreq_twin"),))
    opts["d"] = run(judged=GV.PLAIN_TYPE + ("slopes",))
    # e (stated after the per-fit read, so post hoc): a gap pass's flag counts only on the last pass, whose theta the
    # fit uses; combined with a, c and d. A change to the G6 validity clause's reading of C7, not to E3 or the real run
    opts["a+e"] = run(gap_last=True)
    opts["c+e"] = run(clip_exempt=("itemfreq_real",), mask_pairs=(("itemfreq_real", "itemfreq_twin"),), gap_last=True)
    opts["d+e"] = run(judged=GV.PLAIN_TYPE + ("slopes",), gap_last=True)
    # report only: offsets with validity ignored (every fit exists), all rows; and c's selection on the stress family
    opts["all_rows_validity_ignored"] = run(ignore_validity=True)
    opts["stress_on_unclipped_rows"] = run(ignore_validity=True, mask_pairs=(("itemfreq", "itemfreq_twin"),))
    opts["real_on_unclipped_rows_validity_ignored"] = run(ignore_validity=True,
                                                          mask_pairs=(("itemfreq_real", "itemfreq_twin"),))
    out["options"] = opts
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "analyse-A.json").write_text(json.dumps(out, indent=1, default=float))
    print("proxy max abs", proxy_diff, "cap_b", capb)
    for k, v in opts.items():
        print(k, v["verdict"], v["invalid_judged"])
    return 0


def report():
    """Aggregates (per-fit clip shares, profiled d, per-world values and clause numbers; no per-row value) into out/audit."""
    an = json.loads((WORK / "analyse-A.json").read_text())
    rf = json.loads((WORK / "refit-itemfreq_twin-s3002-f1.json").read_text())
    prof = {c: json.loads((WORK / f"profiles-{c}.json").read_text()) for c in ("bridge06", "assist17")
            if (WORK / f"profiles-{c}.json").exists()}
    sc = {c: json.loads((GV.WORK / f"score-{c}.json").read_text()) for c in GV.CORPORA
          if (GV.WORK / f"score-{c}.json").exists()}
    F = an["fits"]
    ix = {(f["family"], f["world"], f["fold"]): f for f in F}
    fams = ("plain", "slopes", "itemfreq", "slopes_twin", "itemfreq_twin", "itemfreq_real")
    fam_tab = {}
    for fam in fams:
        L = [f for f in F if f["family"] == fam]
        cs = np.array([f["clipped_share"] for f in L])
        dd = {}
        for f in L:
            dd[str(f["d"])] = dd.get(str(f["d"]), 0) + 1
        ov = [f for f in L if not f["c7_valid"]]
        fam_tab[fam] = {"fits": len(L), "clip_mean": float(cs.mean()), "clip_sd": float(cs.std(ddof=1)),
                        "clip_min": float(cs.min()), "clip_max": float(cs.max()), "d_counts": dd,
                        "c_values": sorted({f["c"] for f in L}), "c7_invalid_fits": len(ov),
                        "over_cap_fits": sum("clip cap" in f["fails"] for f in L),
                        "over_cap_fits_at_d_.90": sum("clip cap" in f["fails"] and f["d"] == 0.9 for f in L),
                        "fits_at_d_.90": sum(f["d"] == 0.9 for f in L)}
    real = [f for f in F if f["family"] == "itemfreq_real"]
    by_d = {}
    for dv in (0.9, 0.93):
        L = [f for f in real if f["d"] == dv]
        R_ = np.sum([f["band_rows"] for f in L], 0)
        C_ = np.sum([f["band_clipped"] for f in L], 0)
        by_d[str(dv)] = {"fits": len(L), "clip": float(C_.sum() / R_.sum()), "valid": sum(f["c7_valid"] for f in L),
                         "clip_by_band": [float(x) for x in C_ / R_],
                         "clip_if_read_at_d_.93": [f["clip_at_d"]["0.93"] for f in L]}

    def bands(fam):
        L = [f for f in F if f["family"] == fam]
        R_, C_, E_ = (np.sum([f[k] for f in L], 0) for k in ("band_rows", "band_clipped", "band_err"))
        return {"clip": [float(x) for x in C_ / R_], "E3_minus_ptrue": [float(x) for x in E_ / R_],
                "clipped_rows": [int(x) for x in C_]}
    B = {fam: bands(fam) for fam in ("itemfreq_twin", "itemfreq_real", "itemfreq")}
    ex_r = np.array(B["itemfreq_real"]["clipped_rows"]) - np.array(B["itemfreq_twin"]["clipped_rows"])
    ex_s = np.array(B["itemfreq"]["clipped_rows"]) - np.array(B["itemfreq_twin"]["clipped_rows"])
    twin_at90 = [ix[("itemfreq_twin", f"s{s}", k)]["clip_at_d"]["0.9"] for s in GV.ITEM_SEEDS for k in GV.FOLDS]
    invalid_tab = []
    for fam, n in [("slopes_twin", "s2005"), ("itemfreq_twin", "s3002")] + [("itemfreq_real", f"s{s}") for s in
                                                                         (3002, 3003, 3004, 3005)]:
        for k in GV.FOLDS:
            f = ix[(fam, n, k)]
            if not f["c7_valid"]:
                invalid_tab.append({"world": f"{fam}:{n}", "fold": k, "fails": f["fails"],
                                    "clipped_share": f["clipped_share"], "cap": an["cap"], "d": f["d"], "c": f["c"],
                                    "gap_converged": f["gap_converged"], "gap_iterations": f["gap_iterations"],
                                    "clip_if_read_at_d_.93": f["clip_at_d"]["0.93"]})
    opt_keys = ("a", "b", "c", "d", "a+e", "c+e", "d+e", "all_rows_validity_ignored", "stress_on_unclipped_rows",
                "real_on_unclipped_rows_validity_ignored")
    opts = {}
    for k in opt_keys:
        v = an["options"][k]
        A, U = v["sets"]["all"], v["sets"]["U"]
        opts[k] = {"verdict": v["verdict"], "invalid_judged": v["invalid_judged"], "cap": v["cap"],
                   "pooled_all": A["pooled"], "pooled_U": U["pooled"], "ci_excl_all": A["ci_excluding_0"],
                   "ci_excl_U": U["ci_excluding_0"], "plain_type": A["plain_type"], "slopes_paired": A["slopes_paired"],
                   "itemfreq_real_paired": A["itemfreq_real_paired"], "stress_paired": A["stress"]["paired"],
                   "stress_paired_masked": A.get("stress_paired_masked"),
                   "family_means": A["family_mean_systematic_report_only"]}
    verdict = ("CAUSE FOUND (E3's profiled slip asymptote d falls to the floor of its grid, .90, in 19 of 25 "
               "real-strength item-frequency folds and in 1 of 125 plain-type and slopes folds; at d .90 the plain-type "
               "clip share rises to about the .10 cap and every such fold with a frequency gradient crosses it; the "
               "sixth world is a gap-term line-search flag on a non-final pass, not clipping)")
    rec = {"what": "G6 v2 screen diagnosis (PROCESS 47); spent half A; no E3 change, no pinned edit",
           "prior": "out/ledger/prior-g6-v2-diagnosis.json (committed first and alone)",
           "script": "diag/g6_v2_diagnosis.py", "verdict": verdict,
           "proxy_vs_record_max_abs": an["proxy_vs_record_max_abs"], "cap": an["cap"],
           "Q1_invalid_folds": invalid_tab, "refit_itemfreq_twin_s3002_f1": rf,
           "Q2": {"family_clip_and_d": fam_tab, "plain_clip": an["plain_clip"],
                  "plain_type_and_slopes_clip": an["plain_type_and_slopes_clip"],
                  "itemfreq_real_by_profiled_d": by_d, "bands": B, "band_labels": [f"{a}-{b}" for a, b in CAL_BINS],
                  "excess_share_by_band_real_minus_twin": [float(x) for x in ex_r / ex_r.sum()],
                  "excess_share_by_band_stress_minus_twin": [float(x) for x in ex_s / ex_s.sum()],
                  "twin_clip_if_read_at_d_.90": {"min": min(twin_at90), "max": max(twin_at90),
                                                 "mean": float(np.mean(twin_at90))}},
           "Q4_options_halfA": opts, "screen_profiles": prof,
           "screen_verdicts": {c: sc[c]["verdict"] for c in sc}}
    OUTJ.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print("wrote", OUTJ.name)
    return 0



def profiles(corpus):
    """Report only, for bridge06 and assist17 after the screen: every E3 null fit's profiled (c, d) and clipped share,
    by family (the 100 G6 fits and the screen's 75), read from the fits; nothing refitted."""
    C = GV.setup(corpus)
    df, FL, R = C["df"], C["FL"], C["R"]
    P = C["F2"].paths(f"g6-{corpus}")
    fams = [(f, n, str(P["sealed"] / f"e3null-{f}-{n}-f{{k}}.npz"), str(P["integ"] / f"e3null-{f}-{n}-f{{k}}.json"))
            for f, n, _ in FL.world_list()]
    fams += [(f, n, str(GV.wdir(corpus) / f"e3null-{f}-{n}-f{{k}}.npz"), str(GV.wdir(corpus) / f"e3null-{f}-{n}-f{{k}}.json"))
             for f, n, _ in GV.E3_ONLY]
    out = {}
    for f, n, fp, rp in fams:
        for k in GV.FOLDS:
            r = json.loads(Path(rp.format(k=k)).read_text())
            c, d = cd_from_P(np.load(fp.format(k=k))["E3"])
            o = out.setdefault(f, {"d": {}, "clip": [], "gap_not_converged": 0})
            o["d"][str(d)] = o["d"].get(str(d), 0) + 1
            o["clip"].append(r["clipped_share"])
            o["gap_not_converged"] += int(not all(r.get("gap_converged") or [True]))
    res = {f: {"d": o["d"], "clip_mean": float(np.mean(o["clip"])), "clip_min": float(np.min(o["clip"])),
               "clip_max": float(np.max(o["clip"])), "gap_not_converged": o["gap_not_converged"]} for f, o in out.items()}
    (WORK / f"profiles-{corpus}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "refit":
        sys.exit(refit(*a[1:4]))
    if a[0] == "analyse":
        sys.exit(analyse())
    if a[0] == "report":
        sys.exit(report())
    if a[0] == "profiles":
        sys.exit(profiles(a[1]))
    raise SystemExit(__doc__)
