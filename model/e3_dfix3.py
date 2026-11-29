"""E3 trial 3 (next step; 11-12 Nov 2026): finish judging d3+h1 (d3 + h1 + g2, as e3_dfix2.py registered them)
under trial 2's pass rules, unchanged, and read it on the long-gap simulator worlds (report only).

Prior, order, identity checks and the long-gap reading, committed alone before any run: out/ledger/prior-e3-dfix3.json
(trial 2's rules: out/ledger/prior-e3-dfix2.json). Write-up: out/audit/e3-dfix3-trial-2026-11-11.md; aggregates:
out/audit/e3-dfix3-trial-2026-11-11.json.

Corpus fits are e3_dfix2.py's, unchanged (`e3_dfix2.py fit CORPUS FAM NAME FOLD d3h1`, its scoreworld and score), in
trial 2's scratch folder so its 168 fold records stand. This file adds:
  pool JOBFILE                    a dynamic queue with trial 3's limits: 2 workers while any bench_drive.py runs from
                                  /dev/shm/wt-optionA, else 3; every unit waits for 4.5 GB available memory and 300 MB
                                  free on /. Lines: 'fit CORPUS FAM NAME FOLD' (a d3h1 corpus fit, then the world is
                                  scored once its 5 folds are in and its per-row predictions deleted), 'cache WT SEED
                                  OBS' and 'rec WT SEED OBS ARM' (recovery; a rec line waits for its cache). STOP in the
                                  work folder ends the pool after the running units.
  cache WT SEED OBS               a recovery world (estimator_recovery.build_cache) for world tag WT
  rec WT SEED OBS ARM             estimator_recovery.run_partj with the flown options (item_pool eb 1, gap_term
                                  step+dose@all), ARM flown (nothing patched: identity R1 and LG2's reference) or d3h1
                                  (e3_dfix2.install('d3h1') with the rival stubs taken back out: the recovery harness
                                  evaluates E1/E2 beside E3); rows slimmed to E3's arrays in WORKR, job json in WORKR
  r1                              identity R1: the flown arm's seed 0 OBS 0 job json against Part L's committed one
  score-rec                       H4, H5 and the long-gap reading -> WORKR/score-rec.json
  report                          aggregates -> out/audit/e3-dfix3-trial-2026-11-11.json

World tags (WT): plain (H4, Part L's world); gapdrop (Part M's GAP_DROP at its sizes .17/.2, now an override since
world.py's defaults are .15/1.45); sparseitems; slopehet; lg1 (GAP_DROP at the defaults .15/1.45); lg2 (GAP_DROP_OBS alone). Each sets OVERRIDE before world is imported.

DATA: the corpus fits read spent half A, bridge06 and assist17 through e3_dfix2.py (its docstring names the terms and
refusals). The recovery jobs read no corpus: the simulator's worlds only. Per-row outputs stay in scratch (/dev/shm,
deleted once scored); out/ gets aggregates only. Nice 19, one thread per process.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
HERE = Path(__file__).resolve().parent
DATE = "2026-11-11"
OUTJ = HERE / "out" / "audit" / f"e3-dfix3-trial-{DATE}.json"
WORKR = Path(os.environ.get("DFIX3_REC", "/dev/shm/dfix3"))
MEM_GB, DISK_MB = 4.5, 300
REC_MEM_GB = 6.5     # a recovery unit peaks at 4.5-7 GB (gapresize run record): it waits for more
STOP_UTC = "2026-11-12T19:20:00Z"
WT = {"plain": "", "gapdrop": "GAP_DROP=1,GAP_STEP=0.17,GAP_DOSE=0.2", "sparseitems": "SPARSE_ITEMS=1",
      "slopehet": "SLOPE_HET=1", "lg1": "GAP_DROP=1", "lg2": "GAP_DROP_OBS=1"}
PARTM_TAG = {"gapdrop": "-wgapdrop", "sparseitems": "-wsparseitems", "slopehet": "-wslopehet",
             "lg1": "-wgapdrop-step0.15"}
FLOWN_TAG = "-pooleb1-gapstepdose-all"
KEEP = ("day", "l", "k", "n", "s_star", "tau", "crit30", "oracle30", "mc_share", "rep_share", "any_help", "E3_mean",
        "E3_lo50", "E3_hi50", "E3_lo80", "E3_hi80", "E3_lo95", "E3_hi95", "E3_P")


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ---------------------------------------------------------------- limits
def mem_avail_gb():
    for l in open("/proc/meminfo"):
        if l.startswith("MemAvailable:"):
            return int(l.split()[1]) / 2 ** 20
    return 0.0


def disk_free_mb():
    return shutil.disk_usage("/").free / 2 ** 20


def bench_running():
    r = subprocess.run(["pgrep", "-f", "bench_drive.py"], capture_output=True, text=True).stdout.split()
    for p in r:
        try:
            if os.readlink(f"/proc/{p}/cwd").startswith("/dev/shm/wt-optionA"):
                return True
        except OSError:
            pass
    return False


def max_workers():
    return 2 if bench_running() else 3


# ---------------------------------------------------------------- recovery
def rec_setup(wt):
    os.environ["OVERRIDE"] = WT[wt]
    os.environ["W1_INDEP_SITTING"] = "1"
    os.environ["EST_SCRATCH"] = str(WORKR)
    import estimator_recovery as ER
    ER.SCRATCH = WORKR
    ER.OUT = WORKR / "out" / wt
    ER.OUT.mkdir(parents=True, exist_ok=True)
    cf = ER.OUT / "cutoff.json"                       # frozen_cut reads OUT/cutoff.json: the committed cut-off
    if not cf.exists():
        cf.write_text((HERE / "out" / "estimator" / "cutoff.json").read_text())
    ER.cache_path = lambda seed, obs, probe: WORKR / "worlds" / f"world-{wt}-seed{seed}-obs{obs}.pkl"
    (WORKR / "worlds").mkdir(parents=True, exist_ok=True)
    return ER


def cache_file(wt, seed, obs):
    return WORKR / "worlds" / f"world-{wt}-seed{seed}-obs{obs}.pkl"


def rows_file(wt, seed, obs, arm):
    return WORKR / "rows" / f"rows-{wt}-{arm}-seed{seed}-obs{obs}.npz"


def job_file(wt, seed, obs, arm):
    return WORKR / "jobs" / f"job-{wt}-{arm}-seed{seed}-obs{obs}.json"


def job_cache(wt, seed, obs):
    ER = rec_setup(wt)
    if cache_file(wt, seed, obs).exists():
        log("present", cache_file(wt, seed, obs))
        return 0
    ER.build_cache(int(seed), int(obs))
    return 0


def job_rec(wt, seed, obs, arm):
    import numpy as np
    seed, obs = int(seed), int(obs)
    ER = rec_setup(wt)
    if job_file(wt, seed, obs, arm).exists():
        log("present", job_file(wt, seed, obs, arm))
        return 0
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all")
    base_tag = ER._flown_tag
    ER._flown_tag = lambda: base_tag() + f"-dfix3{arm}"   # arms of one world never share an intermediate file
    import estimator as ES
    import e3_dfix2 as D2
    t0 = time.time()
    restore = None
    if arm == "d3h1":
        rivals = (ES.fit_bkt, ES.fit_elo_c)
        restore = D2.install("d3h1")
        ES.fit_bkt, ES.fit_elo_c = rivals                 # the rival stubs out: the harness evaluates E1/E2 too
    else:
        assert arm == "flown", arm
    try:
        ER.run_partj(seed, obs)
    finally:
        if restore is not None:
            restore()
    wtag = ER.world_tag()
    tg = ER._flown_tag()
    src_rows = WORKR / f"rows-partj{tg}{wtag}-seed{seed}-obs{obs}.npz"
    jdir = ER.OUT / ("partm" if wtag else "partl")
    src_job = jdir / f"job{tg}{wtag}-seed{seed}-obs{obs}.json"
    z = np.load(src_rows)
    keep = {k: z[k] for k in z.files if k.split("_", 1)[1] in KEEP}
    rows_file(wt, seed, obs, arm).parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(rows_file(wt, seed, obs, arm), **keep)
    del z
    src_rows.unlink()
    j = json.loads(src_job.read_text())
    gb = None
    if wt in ("lg1", "lg2"):
        import pickle
        with open(cache_file(wt, seed, obs), "rb") as f:
            gaps = return_gaps(pickle.load(f))
        gb = g_by_bin(j["model"]["gap_fit"]["theta"], gaps)
        write_gaphist(wt, seed, obs, gaps)
    j["dfix3"] = {"g_by_bin": gb, "arm": arm, "world": wt, "override": WT[wt], "seconds": round(time.time() - t0),
                  "profile_calls": D2.STATE.get("calls", []) if arm == "d3h1" else None,
                  "gap_passes": D2.STATE.get("gap", []) if arm == "d3h1" else None}
    job_file(wt, seed, obs, arm).parent.mkdir(parents=True, exist_ok=True)
    job_file(wt, seed, obs, arm).write_text(json.dumps(j, indent=1, default=float))
    src_job.unlink()
    log("done", wt, seed, obs, arm, round(time.time() - t0), "s")
    return 0


def r1():
    """Identity R1: the flown arm through this driver, plain seed 0 OBS 0, against Part L's committed job json."""
    a = json.loads(job_file("plain", 0, 0, "flown").read_text())
    a.pop("dfix3")
    b = json.loads((HERE / "out" / "estimator" / "partl" / f"job{FLOWN_TAG}-seed0-obs0.json").read_text())
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    res = {"identical": not diff, "keys_differing": diff}
    (WORKR / "identity-r1.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0 if not diff else 3


# ---------------------------------------------------------------- the long-gap drop by bin
LG_BINS = ((1, 1), (2, 3), (4, 7), (8, 10 ** 6))
LG_NAMES = ("1", "2-3", "4-7", "8+")


def return_gaps(C):
    """Day returns from a cache's log: the first answer of a learner on a component on a school day after an earlier
    school day with an answer on it; gap in calendar days (cal[d] - cal[d_prev]). Returns the gaps (float array)."""
    import numpy as np
    lg, cal = C["log"], np.asarray(C["cal"])
    l, d, k = np.asarray(lg["learner"]), np.asarray(lg["day"]), np.asarray(lg["comp"])
    ok = k >= 0
    l, d, k = l[ok], d[ok], k[ok]
    o = np.lexsort((d, k, l))
    l, d, k = l[o], d[o], k[o]
    first = np.r_[True, (l[1:] != l[:-1]) | (k[1:] != k[:-1]) | (d[1:] != d[:-1])]
    l, d, k = l[first], d[first], k[first]                       # one row per (learner, component, day)
    prev_same = np.r_[False, (l[1:] == l[:-1]) & (k[1:] == k[:-1])]
    dprev = np.r_[-1, d[:-1]]
    sel = prev_same & (dprev < d)
    return (cal[d[sel]] - cal[dprev[sel]]).astype(float)


def g_by_bin(theta, gaps):
    import numpy as np
    import estimator as ES
    out = {}
    for nm, (lo, hi) in zip(LG_NAMES, LG_BINS):
        g = gaps[(gaps >= lo) & (gaps <= hi)]
        out[nm] = {"returns": int(len(g)), "g_mean": float(ES.gap_offset(theta, g).mean()) if len(g) else None,
                   "gap_median": float(np.median(g)) if len(g) else None}
    return out


# ---------------------------------------------------------------- recovery scoring (H4, H5, long gap)
WORLDS3 = ("W0", "W1off", "W2")


def _rows(wt, arm, seeds, obs, wn):
    import numpy as np
    Z = [np.load(rows_file(wt, s, obs, arm)) for s in seeds]
    keys = [k for k in Z[0].files if k.startswith(wn + "_")]
    D = {k[len(wn) + 1:]: np.concatenate([z[k] for z in Z]) for k in keys}
    D["seedkey"] = np.concatenate([np.full(len(z[f"{wn}_k"]), s) for z, s in zip(Z, seeds)]) * 10 ** 6 + D["l"]
    return D


def _jobs(wt, arm, seeds):
    return {(s, o): json.loads(job_file(wt, s, o, arm).read_text()) for s in seeds for o in (0, 1)}


def _have(wt, arm, seeds):
    if (WORKR / "reads" / f"{wt}-{arm}-{'-'.join(map(str, seeds))}.json").exists():
        return True
    return all(rows_file(wt, s, o, arm).exists() and job_file(wt, s, o, arm).exists() for s in seeds for o in (0, 1))


def reduce(wt, arm, seeds):
    """Compute and cache _read for one world set and arm, then delete its rows (memory: /dev/shm is RAM)."""
    seeds = tuple(int(x) for x in seeds.split(","))
    assert all(rows_file(wt, s, o, arm).exists() for s in seeds for o in (0, 1)), "rows missing"
    R = _read(wt, arm, seeds)
    cp = WORKR / "reads" / f"{wt}-{arm}-{'-'.join(map(str, seeds))}.json"
    cp.parent.mkdir(parents=True, exist_ok=True)
    cp.write_text(json.dumps(R, default=float))
    for s in seeds:
        for o in (0, 1):
            rows_file(wt, s, o, arm).unlink()
    print("reduced", cp)
    return 0


def _clip(j):
    return {wn: j[wn]["diag"]["sites_clipped"]["E3"] / j[wn]["diag"]["answers"] for wn in WORLDS3}


def _read(wt, arm, seeds):
    """Cells (estimator_recovery_flown.cells), all-claims false mastery and validity of one arm on one world set.
    Cached in WORKR/reads once computed (`reduce`), so the rows can be deleted under memory pressure."""
    cp = WORKR / "reads" / f"{wt}-{arm}-{'-'.join(map(str, seeds))}.json"
    if cp.exists():
        return json.loads(cp.read_text())
    import estimator_recovery_flown as F
    cuts = json.loads((HERE / "out" / "estimator" / "cutoff.json").read_text())
    J = _jobs(wt, arm, seeds)
    out = {"jobs": {f"seed {s} obs {o}": {"clip": _clip(j), "gap_converged": all(p_["converged"] for p_ in
                                                                                  j["model"]["gap_fit"]["passes"]),
                                          "gap_theta": j["model"]["gap_fit"]["theta"],
                                          "cd": [j["model"][k] for k in ("mc_c", "mc_d", "cr_c", "cr_d")],
                                          "profile_matched": (None if not (j.get("dfix3") or {}).get("profile_calls")
                                                              else all(c["old"] == c["new"] for c in
                                                                       j["dfix3"]["profile_calls"] if c["rows"] > 0)),
                                          "g_by_bin": (j.get("dfix3") or {}).get("g_by_bin"),
                                          "seconds": (j.get("dfix3") or {}).get("seconds")}
                    for (s, o), j in J.items()}, "cells": {}}
    for o in (0, 1):
        for wn in WORLDS3:
            D = _rows(wt, arm, seeds, o, wn)
            r = {"bins": F.cells(D, cuts[str(o)]["c"])}
            if wn != "W0":
                r["false_mastery_all"] = F.fm(D, "E3", np.ones(len(D["n"]), bool))["false_mastery"]
            out["cells"][f"{wn} / OBS {o}"] = r
            del D
    return out


def _identity_partm(wt, seeds):
    """R2: world-only fields of each d3h1 job against the committed Part M flown job json."""
    bad = []
    for s in seeds:
        for o in (0, 1):
            a = json.loads(job_file(wt, s, o, "d3h1").read_text())
            b = json.loads((HERE / "out" / "estimator" / "partm" / f"job{FLOWN_TAG}{PARTM_TAG[wt]}-seed{s}-obs{o}.json")
                           .read_text())
            for k in ("gap_drop", "sparse"):
                if (k in a or k in b) and a.get(k) != b.get(k):
                    bad.append(f"seed {s} obs {o}: {k}")
            if a["model"]["n_cal_answers"] != b["model"]["n_cal_answers"]:
                bad.append(f"seed {s} obs {o}: n_cal_answers")
            for wn in ("W1", "W1off", "W2"):
                if a[wn]["diag"]["answers"] != b[wn]["diag"]["answers"] or a[wn]["n_claims"] != b[wn]["n_claims"]:
                    bad.append(f"seed {s} obs {o}: {wn} answers/claims")
    return bad


def score_h4():
    seeds = (0, 1)
    if not _have("plain", "d3h1", seeds):
        return {"complete": False}
    R = _read("plain", "d3h1", seeds)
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
                rows.append({"cell": f"{key} {b}", "cov80": cb[b]["cov80"], "cov80_ref": rb[b]["cov80"], "d": dc,
                             "cov80_ci": cb[b].get("cov80_ci")})
                if dc < -0.02:
                    fails.append(f"cov80 {key} {b} {cb[b]['cov80']:.3f} vs {rb[b]['cov80']:.3f}")
                if b in ("16-31", "32+"):
                    da = abs(cb[b]["bias"]) - abs(rb[b]["bias"])
                    rows[-1].update(bias=cb[b]["bias"], bias_ref=rb[b]["bias"], d_absbias=da, bias_ci=cb[b].get("bias_ci"))
                    if da > 0.02:
                        fails.append(f"|bias| {key} {b} {cb[b]['bias']:+.3f} vs {rb[b]['bias']:+.3f}")
            fr = ref[key]["false_mastery_all"]
            fr = fr["false_mastery"] if isinstance(fr, dict) else fr      # Part L stores the fm() record
            dfm = R["cells"][key]["false_mastery_all"] - fr
            rows.append({"cell": f"{key} false mastery", "fm": R["cells"][key]["false_mastery_all"],
                         "fm_ref": fr, "d": dfm})
            if dfm > 0.02:
                fails.append(f"false mastery {key} up {dfm:+.3f}")
        w0 = R["cells"][f"W0 / OBS {o}"]["bins"]
        below = [b for b, c in w0.items() if not b.startswith("_") and 80 in (c.get("coverage_below") or [])]
        if below:
            fails.append(f"W0 OBS {o} below band at 80% in {below}")
    for s in seeds:
        for o in (0, 1):
            jr = json.loads((HERE / "out" / "estimator" / "partl" / f"job{FLOWN_TAG}-seed{s}-obs{o}.json").read_text())
            cr, cv = _clip(jr), R["jobs"][f"seed {s} obs {o}"]["clip"]
            fails += [f"clipped seed {s} obs {o} {wn} {cv[wn]:.3f}" for wn in WORLDS3 if cv[wn] > 0.10 >= cr[wn]]
            if not R["jobs"][f"seed {s} obs {o}"]["gap_converged"]:
                fails.append(f"gap pass not converged seed {s} obs {o}")
    return {"complete": True, "pass": not fails, "fails": fails, "rows": rows, "jobs": R["jobs"],
            "note": "registered reading: d3h1 seeds 0-1 against Part L's flown arm pooled over seeds 0, 1, 39, 40"}


def _partm_string(R, ref):
    """estimator_recovery_partm.feature's miss clauses on d3h1's cells, with Part L's values taken from the committed
    Part M json (hi cells carry cov80_partl, bias_partl; worlds carry false_mastery_all_partl). (a)'s 'interval of the
    difference below 0' is read as d3h1's own cov80 interval wholly below Part L's point (Part L's rows are gone)."""
    miss = []
    for key, r in ref["worlds"].items():
        if key.startswith("W0"):
            continue
        cb = R["cells"][key]["bins"]
        for nm in ("16-31", "32+"):
            h = r["hi"][nm]
            c = cb[nm]
            if c["cov80"] - h["cov80_partl"] < -0.03 and c["cov80_ci"][1] < h["cov80_partl"]:
                miss.append("coverage")
            if abs(c["bias"]) > 0.10 and abs(c["bias"]) - abs(h["bias_partl"]) > 0.05:
                miss.append("bias")
        if R["cells"][key]["false_mastery_all"] - r["false_mastery_all_partl"] > 0.03:
            miss.append("false-mastery")
    if any(v[wn] > 0.10 for v in (j["clip"] for j in R["jobs"].values()) for wn in WORLDS3):
        miss.append("clipping")
    return sorted(set(miss))


def score_h5():
    seeds = (0, 1, 39, 40)
    refj = json.loads((HERE / "out" / "estimator" / "recovery-partm-2026-11-10.json").read_text())["features"]
    out, allfail, complete = {}, [], True
    for wt, feat in (("gapdrop", "GAP_DROP"), ("sparseitems", "SPARSE_ITEMS"), ("slopehet", "SLOPE_HET")):
        if not _have(wt, "d3h1", seeds):
            out[feat] = {"complete": False}
            complete = False
            continue
        bad = _identity_partm(wt, seeds)
        if bad:
            out[feat] = {"complete": True, "not_comparable": bad}
            allfail.append(f"{feat}: NOT COMPARABLE")
            continue
        R = _read(wt, "d3h1", seeds)
        ref = refj[feat]
        fails, rows = [], []
        for key, r in ref["worlds"].items():
            cb = R["cells"][key]["bins"]
            for nm in ("16-31", "32+"):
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
        kinds = _partm_string(R, ref)
        code = {"(a)": "coverage", "(b)": "bias", "(c)": "false-mastery", "(d)": "clipping"}
        fk = sorted({code[m[:3]] for m in ref.get("miss_clauses", []) if m[:3] in code})
        if len(kinds) > len(fk) or not set(kinds) <= set(fk):
            fails.append(f"verdict worse: d3h1 misses {kinds} vs flown {fk}")
        out[feat] = {"complete": True, "pass": not fails, "fails": fails, "rows": rows, "jobs": R["jobs"],
                     "miss_kinds_d3h1": kinds, "miss_kinds_flown": fk, "flown_verdict": ref["verdict"]}
        allfail += [f"{feat}: {f}" for f in fails]
    return {"complete": complete, "pass": complete and not allfail, "fails": allfail, "features": out}


def _truth(wt):
    """The realised answer drop per bin: per world from the committed answer checks, pooled from their aggregate."""
    import numpy as np
    if wt == "lg1":
        d = json.loads((HERE / "out" / "estimator" / "recovery-gapresize-2026-11-11.json").read_text())["answer_check"]
    else:
        d = json.loads((HERE / "out" / "estimator" / "gapobs-check.json").read_text())
    pw = d["per_world"]
    return {nm: {"pooled": d["pooled_by_bin"][nm]["drop"], "per_world_range": [float(np.min([w[nm] for w in pw])),
                                                                              float(np.max([w[nm] for w in pw]))],
                 "worlds": len(pw)} for nm in LG_NAMES}


def score_lg():
    import numpy as np
    from scipy import stats
    out = {}
    for wt, seeds, arms in (("lg1", (0, 1, 39, 40), ("d3h1",)), ("lg2", (0, 1), ("flown", "d3h1"))):
        T = _truth(wt)
        res = {"truth": T}
        for arm in arms:
            if not _have(wt, arm, seeds):
                res[arm] = {"complete": False}
                continue
            R = _read(wt, arm, seeds)
            hi = {key: {nm: {k: R["cells"][key]["bins"][nm].get(k) for k in ("cov80", "cov80_ci", "bias", "bias_ci", "n")}
                        for nm in ("16-31", "32+")} | {"false_mastery_all": R["cells"][key].get("false_mastery_all")}
                  for key in R["cells"]}
            gb = {}
            per_job = {}
            for (s_, o_) in [(s, o) for s in seeds for o in (0, 1)]:
                jj = R["jobs"][f"seed {s_} obs {o_}"]
                hp = WORKR / "gaphist" / f"{wt}-seed{s_}-obs{o_}.json"
                per_job[(s_, o_)] = (g_hist(jj["gap_theta"], wt, s_, o_) if hp.exists()
                                     else {nm: jj["g_by_bin"][nm]["g_mean"] for nm in LG_NAMES})
            for nm in LG_NAMES:
                v = np.array([per_job[k][nm] for k in per_job], float)
                m, se = float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v)))
                h = float(stats.t.ppf(0.975, len(v) - 1)) * se
                gb[nm] = {"g_mean": m, "g_ci": [m - h, m + h], "jobs": len(v), "truth": T[nm]["pooled"],
                          "bias": m - T[nm]["pooled"], "bias_ci": [m - h - T[nm]["pooled"], m + h - T[nm]["pooled"]],
                          "returns_per_job": int(np.mean([j["g_by_bin"][nm]["returns"] for j in R["jobs"].values()]))}
            res[arm] = {"complete": True, "hi": hi, "g_by_bin": gb, "jobs": R["jobs"],
                        "w0_s39_obs1_clip": R["jobs"].get("seed 39 obs 1", {}).get("clip", {}).get("W0")}
        if wt == "lg1":
            fj = HERE / "out" / "estimator" / "partm"
            th = [json.loads((fj / f"job{FLOWN_TAG}-wgapdrop-step0.15-seed{s}-obs{o}.json").read_text())["model"]
                  ["gap_fit"]["theta"] for s in seeds for o in (0, 1)]
            res["flown_committed_theta"] = th
            fg = [g_hist(t, wt, s, o) for t, (s, o) in zip(th, [(s, o) for s in seeds for o in (0, 1)])
                  if (WORKR / "gaphist" / f"{wt}-seed{s}-obs{o}.json").exists()]
            if len(fg) == len(th):
                res["flown_committed_g_by_bin"] = {}
                for nm in LG_NAMES:
                    v = np.array([x[nm] for x in fg], float)
                    m, se = float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v)))
                    h = float(stats.t.ppf(0.975, len(v) - 1)) * se
                    res["flown_committed_g_by_bin"][nm] = {"g_mean": m, "g_ci": [m - h, m + h], "truth": T[nm]["pooled"],
                                                           "bias": m - T[nm]["pooled"],
                                                           "bias_ci": [m - h - T[nm]["pooled"], m + h - T[nm]["pooled"]]}
            res["flown_committed_hi"] = {k: {nm: {kk: v["hi"][nm].get(kk) for kk in ("cov80", "bias")}
                                             for nm in ("16-31", "32+")}
                                         for k, v in json.loads((HERE / "out" / "estimator" /
                                                                 "recovery-gapresize-2026-11-11.json").read_text())
                                         ["feature"]["worlds"].items()}
        out[wt] = res
    return out


def score_rec():
    res = {"H4": score_h4(), "H5": score_h5(), "long_gap": score_lg()}
    r1p = WORKR / "identity-r1.json"
    res["R1"] = json.loads(r1p.read_text()) if r1p.exists() else None
    (WORKR / "score-rec.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps({"H4": {k: res["H4"].get(k) for k in ("complete", "pass", "fails")},
                      "H5": {k: res["H5"].get(k) for k in ("complete", "pass", "fails")}}, default=float))
    return 0


def smoke():
    """A small run of every recovery path (EST_SMOKE: 400 learners, 50 days); its output is never reported."""
    env = {**os.environ, "EST_SMOKE": "1", "DFIX3_REC": "/dev/shm/dfix3-smoke"}
    steps = [["cache", "plain", "0", "0"], ["rec", "plain", "0", "0", "flown"], ["rec", "plain", "0", "0", "d3h1"]]
    for o in ("0", "1"):
        steps += [["cache", "lg2", "0", o], ["rec", "lg2", "0", o, "flown"], ["rec", "lg2", "0", o, "d3h1"]]
    for st in steps:
        p = subprocess.run([sys.executable, __file__, *st], env=env, capture_output=True, text=True)
        log("smoke", st, "exit", p.returncode, (p.stdout + p.stderr)[-800:] if p.returncode else p.stdout[-200:])
        if p.returncode:
            return 3
    code = ("import sys; sys.argv=['x']; import e3_dfix3 as T; import json; "
            "r=T._read('lg2','d3h1',(0,)); print(json.dumps(r['jobs'],default=float)[:1500]); "
            "print(sorted(r['cells']))")
    p = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, cwd=str(HERE))
    log("smoke read", p.returncode, (p.stdout + p.stderr)[-2500:])
    return p.returncode


def report():
    """Aggregates (no per-row value): the d3h1 clause scores per corpus (e3_dfix2.py score), the fold table of every
    d3h1 fit (trial 2's and this trial's), the world statistics, and the recovery and long-gap scores."""
    import e3_dfix2 as D2
    out = {"what": "E3 trial 3: d3+h1 (with g2) judged under trial 2's registered rules; recovery H4/H5; long-gap "
                   "reading (report only)", "prior": "out/ledger/prior-e3-dfix3.json",
           "rules": "out/ledger/prior-e3-dfix2.json", "scripts": ["e3_dfix2.py", "e3_dfix3.py"], "scores": {},
           "folds": {}, "worlds": {}}
    for corpus in ("A", "bridge06", "assist17"):
        sp = D2.WORK / f"score-{corpus}-d3h1.json"
        if sp.exists():
            sc = json.loads(sp.read_text())
            for st in sc.get("sets", {}).values():
                st["worlds"] = [{k: w.get(k) for k in ("family", "world", "valid", "T", "ci", "covers0", "systematic")}
                                for w in st["worlds"]]
            out["scores"][corpus] = sc
        if D2.vdir(corpus, "d3h1").exists():
            out["folds"][corpus] = D2.fold_table(corpus, "d3h1")
            out["worlds"][corpus] = [{k: w.get(k) for k in ("family", "world", "valid", "sets")}
                                     for w in (json.loads(p.read_text())
                                               for p in sorted(D2.vdir(corpus, "d3h1").glob("world-*.json")))]
    for nm in ("score-rec.json", "identity-r1.json"):
        if (WORKR / nm).exists():
            out[nm[:-5]] = json.loads((WORKR / nm).read_text())
    OUTJ.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("wrote", OUTJ)
    return 0


def write_gaphist(wt, seed, obs, gaps):
    """The day-return gap distribution (counts per calendar-day gap), so any fitted theta can be averaged over it."""
    u, n = np.unique(gaps, return_counts=True)
    p = WORKR / "gaphist" / f"{wt}-seed{seed}-obs{obs}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"gap": u.tolist(), "n": n.tolist()}))


def gaphist(wt, seed, obs):
    """Rebuild a world if its cache is gone, write its gap histogram, delete what it built."""
    import pickle
    ER = rec_setup(wt)
    built = not cache_file(wt, seed, obs).exists()
    if built:
        ER.build_cache(int(seed), int(obs))
    with open(cache_file(wt, seed, obs), "rb") as f:
        write_gaphist(wt, int(seed), int(obs), return_gaps(pickle.load(f)))
    if built:
        cache_file(wt, seed, obs).unlink()
    return 0


def g_hist(theta, wt, seed, obs):
    import estimator as ES
    h = json.loads((WORKR / "gaphist" / f"{wt}-seed{seed}-obs{obs}.json").read_text())
    g, n = np.asarray(h["gap"]), np.asarray(h["n"], float)
    off = ES.gap_offset(theta, g)
    out = {}
    for nm, (lo, hi) in zip(LG_NAMES, LG_BINS):
        s = (g >= lo) & (g <= hi)
        out[nm] = float((off[s] * n[s]).sum() / n[s].sum()) if n[s].sum() else None
    return out


# ---------------------------------------------------------------- pool
def pool(jobfile):
    WORKR.mkdir(parents=True, exist_ok=True)
    stopf = WORKR / "STOP"
    lock = threading.Lock()
    taken, running = set(), []
    D2W = HERE / "e3_dfix2.py"

    def ready(l):
        k = l.split()
        if k[0] == "rec":
            return cache_file(k[1], k[2], k[3]).exists() and f"cache {k[1]} {k[2]} {k[3]}" not in running
        return True

    def next_job(mem):
        with lock:
            for l in Path(jobfile).read_text().splitlines():
                l = l.strip()
                if not l or l.startswith("#") or l in taken or not ready(l):
                    continue
                if l.split()[0] in ("cache", "rec") and mem < REC_MEM_GB:
                    continue
                taken.add(l)
                running.append(l)
                return l
        return None

    def run(args, logf=None):
        cmd = ["nice", "-n", "19", sys.executable, *args]
        if logf:
            with open(logf, "a") as f:
                p = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
            return f"exit {p.returncode}"
        p = subprocess.run(cmd, capture_output=True, text=True)
        return (p.stdout.strip().splitlines() or [""])[-1][:300] + f" exit {p.returncode}" + (
            " " + p.stderr[-600:] if p.returncode else "")

    def after_fit(corpus, fam, name):
        import e3_dfix2 as D2
        recs = [D2.rec_path(corpus, "d3h1", fam, name, k) for k in range(5)]
        wp = D2.vdir(corpus, "d3h1") / f"world-{fam}-{name}.json"
        if wp.exists() or not all(r.exists() for r in recs):
            return ""
        with lock:
            m = run([str(D2W), "scoreworld", corpus, "d3h1", fam, name])
        if wp.exists():
            for k in range(5):
                z = D2.vdir(corpus, "d3h1") / f"{fam}-{name}-f{k}.npz"
                if z.exists():
                    z.unlink()
        return "scored: " + m

    def worker(i):
        while not stopf.exists():
            if i >= max_workers():
                time.sleep(60)
                continue
            if disk_free_mb() < DISK_MB or mem_avail_gb() < MEM_GB:
                time.sleep(60)
                continue
            l = next_job(mem_avail_gb())
            if l is None:
                time.sleep(30)
                continue
            k = l.split()
            t0 = time.time()
            try:
                if k[0] == "fit":
                    r = run([str(D2W), "fit", *k[1:5], "d3h1"])
                    r += " || " + after_fit(*k[1:4])
                elif k[0] in ("cache", "rec"):
                    (WORKR / "logs").mkdir(parents=True, exist_ok=True)
                    r = run([__file__, *k], WORKR / "logs" / ("-".join(k) + ".log"))
                elif k[0] == "cmd":
                    r = run(k[1:])
                else:
                    r = "unknown line"
            finally:
                with lock:
                    running.remove(l)
            log(f"w{i}", l, f"{time.time() - t0:.0f}s", r)
            time.sleep(20)                            # let memory settle before the next start
    ts = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
    for t in ts:
        t.start()
        time.sleep(30)
    for t in ts:
        t.join()


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.path.insert(0, str(HERE))
    if a[0] == "pool":
        sys.exit(pool(a[1]))
    if a[0] == "cache":
        sys.exit(job_cache(*a[1:4]))
    if a[0] == "rec":
        sys.exit(job_rec(*a[1:5]))
    if a[0] == "gaphist":
        sys.exit(gaphist(*a[1:4]))
    if a[0] == "reduce":
        sys.exit(reduce(*a[1:4]))
    if a[0] == "report":
        sys.exit(report())
    if a[0] == "smoke":
        sys.exit(smoke())
    if a[0] == "r1":
        sys.exit(r1())
    if a[0] == "score-rec":
        sys.exit(score_rec())
    raise SystemExit(__doc__)
