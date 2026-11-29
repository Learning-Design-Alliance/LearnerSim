"""Part M scorer: the flown E3's recovery on simulator worlds with one of three new switches on (world.py GAP_DROP,
SPARSE_ITEMS, SLOPE_HET), against Part L's flown arm on the plain simulator. Rules, sizes and priors:
out/ledger/prior-sim-gap-sparse.json, committed alone before any run. Reads no corpus: the simulator's
worlds only (estimator_recovery.py --cache / --partj with OVERRIDE=<SWITCH>=1), per-claim rows in EST_SCRATCH, Part L's
flown and base rows in PARTL_ROWS (both RAM-backed scratch, never committed).

    EST_SCRATCH=<Part M rows> python3 estimator_recovery_partm.py [--partl-rows DIR]
        # -> out/estimator/recovery-partm-2026-11-10.json, prints one verdict per feature

Per feature, the flown arm (accept-+ item_pool eb 1 + gap_term step+dose@all) on seeds 0, 1, 39, 40, pooled per
OBS_2PL setting, worlds W1 (practice term off) and W2, against Part L's flown arm on the same seeds and settings. The
worlds are not paired claim for claim (a switch moves outcomes and, through learning, states), so a difference is
bootstrapped over learners in each arm independently. First rule that holds gives the string:
  NOT BUILT (<why>)          build check fails; a job missing; a gap pass not converged; a non-finite claim; W0 not RECOVERED
  BUILT, E3 MISSES (<how>)   (a) cov80 at 16-31 or 32+ down > .03 with the 95% interval of the difference below 0;
                             (b) |bias| at 16-31 or 32+ > .10 and > Part L's + .05; (c) overall false mastery up > .03;
                             (d) E3 clipped sites > 10% of a world's answers
  BUILT, E3 RECOVERS         otherwise: as well as on the plain simulator; Part L's over-confidence is reported beside
Report only: Part L.3's string per feature world (its rules 3-5: RECOVERS / STILL OVER-CONFIDENT); the fitted gap
term and pool widths; the GAP_DROP base arm (both options off, seeds 0-1) against Part L's base rows.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np

import estimator_recovery as R
import estimator_recovery_flown as F

HERE = Path(__file__).resolve().parent
SCR = Path(os.environ.get("EST_SCRATCH", "/tmp/estimator-recovery"))
OUTF = HERE / "out" / "estimator" / "recovery-partm-2026-11-10.json"
FLOWN = "-pooleb1-gapstepdose-all"
FEATURES = {"GAP_DROP": "-wgapdrop", "SPARSE_ITEMS": "-wsparseitems", "SLOPE_HET": "-wslopehet"}
SEEDS = (0, 1, 39, 40)
REAL_GAP_TAG = "-wgapdrop-step0.629"
BASE_SEEDS = (0, 1)
WORLDS = ("W0", "W1off", "W2")
B = 200


def rows(d, stem, seeds, obs, wn):
    Z = [np.load(d / f"rows-partj{stem}-seed{s}-obs{obs}.npz") for s in seeds]
    keys = [k for k in Z[0].files if k.startswith(wn + "_")]
    D = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in keys}
    D["seedkey"] = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)]) * 10 ** 6 + D["l"]
    return D


def job(stem, wt, seed, obs):
    d = R.OUT / ("partm" if wt else "partl" if stem else "partj")
    return json.loads((d / f"job{stem}{wt}-seed{seed}-obs{obs}.json").read_text())


def per_learner(D, sel, val):
    u, inv = np.unique(D["seedkey"][sel], return_inverse=True)
    return np.bincount(inv, val[sel], len(u)), np.bincount(inv, None, len(u))


def diff_ci(Da, Db, sel_a, sel_b, va, vb, seed):
    """95% interval of mean(va) - mean(vb), learners resampled in each arm independently."""
    na, ca = per_learner(Da, sel_a, va)
    nb, cb = per_learner(Db, sel_b, vb)
    rng = np.random.default_rng([seed, 9700])
    wa = rng.multinomial(len(na), np.full(len(na), 1 / len(na)), size=B)
    wb = rng.multinomial(len(nb), np.full(len(nb), 1 / len(nb)), size=B)
    d = (wa @ na) / (wa @ ca) - (wb @ nb) / (wb @ cb)
    return [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]


def hi_cells(D):
    b = R.bin_of(D["n"])
    s = D["s_star"]
    cov = ((D["E3_lo80"] <= s) & (s <= D["E3_hi80"])).astype(float)
    err = D["E3_mean"] - s
    return b, cov, err


def compare(Df, Dl, cut):
    """Feature world against Part L on one world/setting: per-bin cells for both, and at 16-31 and 32+ the differences."""
    cf, cl = F.cells(Df, cut), F.cells(Dl, cut)
    bf, covf, errf = hi_cells(Df)
    bl, covl, errl = hi_cells(Dl)
    hi = {}
    for j in F.HI_BINS:
        nm = R.BIN_NAMES[j]
        sf, sl = bf == j, bl == j
        hi[nm] = {"cov80": float(covf[sf].mean()), "cov80_partl": float(covl[sl].mean()),
                  "d_cov80": float(covf[sf].mean() - covl[sl].mean()),
                  "d_cov80_ci": diff_ci(Df, Dl, sf, sl, covf, covl, j),
                  "bias": float(errf[sf].mean()), "bias_partl": float(errl[sl].mean()),
                  "d_bias_ci": diff_ci(Df, Dl, sf, sl, errf, errl, 10 + j),
                  "n": int(sf.sum()), "n_partl": int(sl.sum())}
    return cf, cl, hi


def build_check(feat, jobs):
    if feat == "GAP_DROP":
        g = [j["gap_drop"] for j in jobs]
        share = float(np.mean([x["share"] for x in g]))
        return share >= 0.10, {"share_with_drop": share, "mean_drop_on_returns": float(np.mean([x["mean_drop_on_returns"] for x in g]))}
    if feat == "SPARSE_ITEMS":
        g = [j["sparse"] for j in jobs]
        r = {k: float(np.mean([x[k] for x in g])) for k in g[0]}
        return r["rows_share_lt30"] >= 0.10 and r["variants_1to9_of_seen"] >= 0.20, r
    import world as W  # SLOPE_HET: the realised SD of the log multiplier, regenerated from its own stream
    sds = []
    for j in jobs:
        rr = np.random.default_rng([j["seed"], 7910])
        lm = W.SLOPE_SD_C * rr.standard_normal(W.K)[None, :] + W.SLOPE_SD_LC * rr.standard_normal((R.N_TOTAL, W.K))
        sds.append(float(lm.std()))
    target = float(np.hypot(W.SLOPE_SD_C, W.SLOPE_SD_LC))
    # The prior states one realised SD, as the other two checks are pooled over seeds: the SD over every seed's
    # multipliers (equal sizes, so the root mean variance). The per-seed reading is reported beside (it was this
    # scorer's first reading, stricter than the prior's text; seed 1 draws a low component spread).
    pooled = float(np.sqrt(np.mean(np.square(sds))))
    return abs(pooled - target) <= 0.1 * target, {"sd_log_multiplier_pooled": pooled, "sd_log_multiplier_per_job": sds,
                                                  "per_seed_reading_pass": all(abs(s - target) <= 0.1 * target for s in sds),
                                                  "target": target}


def validity(stem, wt, seeds, obs):
    bad, clip = [], []
    for s in seeds:
        try:
            j = job(stem, wt, s, obs)
        except FileNotFoundError:
            bad.append(f"seed {s} obs {obs}: job missing")
            continue
        gf = j["model"].get("gap_fit")
        if stem and (gf is None or not all(p_["converged"] for p_ in gf["passes"])):
            bad.append(f"seed {s} obs {obs}: gap pass not converged or missing")
        for wn in WORLDS:
            dg = j[wn]["diag"]
            if dg["sites_clipped"]["E3"] > 0.10 * dg["answers"]:
                clip.append(f"seed {s} obs {obs} {wn}: clipped {dg['sites_clipped']['E3'] / dg['answers']:.3f}")
    return bad, clip


def gap_summary(m):
    import estimator as E
    th = (m.get("gap_fit") or {}).get("theta")
    if th is None:
        return None
    return {"step": th[0], **{f"g({d} d)": E.gap_at(th, d) for d in (1, 3, 7, 14, 28)}}


def l3_string(cells_by_world, fm_by_world):
    below, above, fmfail = [], [], []
    for key, bins in cells_by_world.items():
        for name, c in bins.items():
            if name.startswith("_") or "coverage_ok" not in c:
                continue
            below += [f"{key} {name}: cov{lv} {c[f'cov{lv}']:.3f}" for lv in c["coverage_below"]]
            above += [f"{key} {name}: cov{lv} {c[f'cov{lv}']:.3f}" for lv in c["coverage_above"]]
        fmfail += [f"{key} {n}: FM {v[0]:.3f}" for n, v in fm_by_world[key].items()]
    if not below and not above and not fmfail:
        return "FLOWN E3 RECOVERS (flag can lift)", []
    if below or fmfail:
        return "FLOWN E3 STILL OVER-CONFIDENT (flag holds)", (below + fmfail)[:12]
    return "NOT READ (under-confident only)", above[:12]


def feature(feat, wt, partl, cuts, seeds=SEEDS):
    SEEDS = seeds
    out = {"tag": wt, "seeds": list(SEEDS)}
    present = all((SCR / f"rows-partj{FLOWN}{wt}-seed{s}-obs{o}.npz").exists() for s in SEEDS for o in (0, 1))
    bad, clip = [], []
    for o in (0, 1):
        b_, c_ = validity(FLOWN, wt, SEEDS, o)
        bad += b_
        clip += c_
    out["present"], out["invalid"], out["clipped_over_10pct"] = present, bad, clip
    if not present or bad:
        return f"NOT BUILT (harness: {'; '.join(bad) or 'rows missing'})", out
    jobs = [job(FLOWN, wt, s, o) for s in SEEDS for o in (0, 1)]
    ok, bc = build_check(feat, jobs)
    out["build_check"] = {"pass": ok, **bc}
    out["clipped_share"] = {f"seed {j['seed']} obs {j['obs2pl']}": {wn: j[wn]["diag"]["sites_clipped"]["E3"] / j[wn]["diag"]["answers"]
                                                                   for wn in WORLDS} for j in jobs}
    out["model"] = {f"seed {j['seed']} obs {j['obs2pl']}": {"beta": j["model"]["beta"], "gap": gap_summary(j["model"]),
                                                           "tau_b": (j["model"].get("item_pool") or {}).get("tau_b"),
                                                           "tau_la": (j["model"].get("item_pool") or {}).get("tau_la")}
                    for j in jobs}
    if not ok:
        return f"NOT BUILT (build check: {bc})", out
    miss, w0bad, cells_w, fm_w = [], [], {}, {}
    out["worlds"] = {}
    for o in (0, 1):
        cut = cuts[str(o)]["c"]
        for wn in WORLDS:
            Df = rows(SCR, FLOWN + wt, SEEDS, o, wn)
            if not (np.all(np.isfinite(Df["E3_mean"])) and np.all(np.isfinite(Df["E3_P"]))):
                bad.append(f"obs {o} {wn}: non-finite E3 claims")
            Dl = rows(partl, FLOWN, SEEDS, o, wn)
            cf, cl, hi = compare(Df, Dl, cut)
            key = f"{wn} / OBS {o}"
            r = {"bins": cf, "partl_bins_cov80": {k: v.get("cov80") for k, v in cl.items() if not k.startswith("_")},
                 "hi": hi, "A4": cf["_verdict_A4"], "A4_partl": cl["_verdict_A4"]}
            if wn == "W0":
                if cf["_verdict_A4"] != "RECOVERED":
                    w0bad.append(f"W0 OBS {o}: {cf['_verdict_A4']}")
            else:
                st = {name: F.fm(Df, "E3", sel) for name, sel in F.strata(Df).items()}
                fl = F.fm(Dl, "E3", np.ones(len(Dl["n"]), bool))
                r["false_mastery_all"], r["false_mastery_all_partl"] = st["all"]["false_mastery"], fl["false_mastery"]
                r["false_mastery_fail_strata"] = {n: [s["false_mastery"], s["n_hi"]] for n, s in st.items()
                                                  if not s["too_few"] and s["false_mastery"] is not None
                                                  and s["false_mastery"] > 0.07}
                cells_w[key], fm_w[key] = cf, r["false_mastery_fail_strata"]
                for nm, h in hi.items():
                    if h["d_cov80"] < -0.03 and h["d_cov80_ci"][1] < 0:
                        miss.append(f"(a) coverage: {key} {nm} cov80 {h['cov80']:.3f} vs {h['cov80_partl']:.3f}")
                    if abs(h["bias"]) > 0.10 and abs(h["bias"]) - abs(h["bias_partl"]) > 0.05:
                        miss.append(f"(b) bias {'above' if h['bias'] > 0 else 'below'} truth: {key} {nm} "
                                    f"{h['bias']:+.3f} vs {h['bias_partl']:+.3f}")
                if st["all"]["false_mastery"] - fl["false_mastery"] > 0.03:
                    miss.append(f"(c) false mastery: {key} {st['all']['false_mastery']:.3f} vs {fl['false_mastery']:.3f}")
            out["worlds"][key] = r
            del Df, Dl
    out["L3_string"], out["L3_reasons"] = l3_string(cells_w, fm_w)
    miss += [f"(d) clipping: {c}" for c in clip]
    if bad or w0bad:
        return f"NOT BUILT (harness: {'; '.join(bad + w0bad)})", out
    out["miss_clauses"] = miss
    if miss:
        kinds = sorted({m.split(':')[0].split(') ')[1].split(' ')[0] for m in miss})
        return f"BUILT, E3 MISSES ({', '.join(kinds)}: {miss[0]}{'; +' + str(len(miss) - 1) + ' more' if len(miss) > 1 else ''})", out
    return "BUILT, E3 RECOVERS", out


def base_gap(partl, cuts):
    """Report only: GAP_DROP's base arm (both options off) against Part L's base rows, seeds 0-1."""
    wt = FEATURES["GAP_DROP"]
    if not all((SCR / f"rows-partj{wt}-seed{s}-obs{o}.npz").exists() for s in BASE_SEEDS for o in (0, 1)):
        return {"present": False}
    out = {"present": True}
    for o in (0, 1):
        for wn in ("W1off", "W2"):
            Df = rows(SCR, wt, BASE_SEEDS, o, wn)
            Dl = rows(partl, "", BASE_SEEDS, o, wn)
            _, _, hi = compare(Df, Dl, cuts[str(o)]["c"])
            out[f"{wn} / OBS {o}"] = hi
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--partl-rows", type=Path, default=Path("/dev/shm/flownrecovery"))
    a = ap.parse_args()
    cuts = json.loads((R.OUT / "cutoff.json").read_text())
    res = {"rules": "out/ledger/prior-sim-gap-sparse.json (Part M, committed before any run)", "features": {}}
    for feat, wt in FEATURES.items():
        v, d = feature(feat, wt, a.partl_rows, cuts)
        res["features"][feat] = {"verdict": v, **d}
        print(f"{feat}: {v}")
    res["gap_drop_base_arm"] = base_gap(a.partl_rows, cuts)
    # Report only, added after the smoke diagnostic (not in the prior): GAP_DROP at the eta scale (step .629, dose .74)
    # that reproduces the sourced observed-answer drop; read on the seeds that finished, decides nothing.
    rt = REAL_GAP_TAG
    done = [s_ for s_ in SEEDS if all((SCR / f"rows-partj{FLOWN}{rt}-seed{s_}-obs{o}.npz").exists() for o in (0, 1))]
    if done:
        v, d = feature("GAP_DROP", rt, a.partl_rows, cuts, seeds=tuple(done))
        res["gap_drop_real_size_report_only"] = {"string_by_the_feature_rule": v, **d}
        print(f"GAP_DROP real size (report only, seeds {done}): {v}")
    OUTF.write_text(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
