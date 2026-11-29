"""Flight 2 Amendment 12, recovery H1-H5 at the final pins (A12.3 (f); 14 Nov 2026).

What it asks: the E3 that flies under Amendment 12 (preflight2.CAL_KW_A12's three options on top of the flown E3:
item_pool eb 1, gap_term step+dose@all, d_freq_n 30, gap_dose_free, gap_refit_ftol 1e-10), run through the PINNED
estimator.calibrate (no hook, no patch), on the recovery worlds:
  H1-H3  W0, W1 (off) and W2 on Part L's plain world, seeds 0, 1, 39, 40 x OBS 0, 1 (reading: 80% coverage and
         all-claims false mastery), and the Part M worlds (gapdrop, sparseitems, slopehet; same seeds), each read with
         trial 3's H5 rule against the committed flown Part M cells.
  H4     trial 3's H4 rule (e3_trial4.h4_read) on plain seeds 0-1 against Part L's committed flown arm.
  H5     trial 3's H5 rule (e3_trial4.h5_feature) on SPARSE_ITEMS (and GAP_DROP, SLOPE_HET) against Part M's cells.
  equal  every compact record compared with trial 4's s30h1 record of the same world, seed and OBS (out/e3-trial4/runs):
         A12.3 (f) requires H4 and H5 to equal trial 4's s30h1 cells to float noise (trial 4 ran s30h1 through an
         unpinned hook; part 1's equivalence test showed the pinned options bit-equal to it on one world).
Prior: out/ledger/prior-flight2-a12-part2.json (committed before any job). The string, written before the run:
  E3 RECOVERY A12: H4 <PASS|FAIL>, H5 <PASS|FAIL>; <REPRODUCES TRIAL 4|DIFFERS FROM TRIAL 4 (<n> cells)>;
  W1 cov80 <lo>-<hi>, W2 cov80 <lo>-<hi>, false mastery <lo>-<hi>
"REPRODUCES" means every count equal and every summed error and coverage sum within 1e-6 relative (float noise).
The coverage and false-mastery ranges are what A12.3 (e)'s pass_wording prints in place of numbers.

DATA: reads no corpus: the simulator's worlds only (estimator_recovery.build_cache through e3_dfix3.rec_setup). Per-row
outputs stay in $A12REC_WORK (default /dev/shm/a12rec) and are deleted once compacted; out/flight2-a12-recovery/ gets the
compact records (per-bin sums, no per-claim row) and the aggregate. Local only, nice 19, one thread per process.

    python3 flight2_a12_recovery.py queue          # every job not yet done, one process each, in order
    python3 flight2_a12_recovery.py job WT SEED OBS
    python3 flight2_a12_recovery.py score          # -> out/flight2-a12-recovery/recovery-a12-2026-11-14.json
"""
from __future__ import annotations

import gzip
import json
import os
import subprocess
import sys
import time
from pathlib import Path
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

WORK = Path(os.environ.get("A12REC_WORK", "/dev/shm/a12rec"))
os.environ["E3T4_WORK"] = str(WORK)          # e3_trial4 sets DFIX3_REC from it, so e3_dfix3's WORKR is ours
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUTD = HERE / "out" / "flight2-a12-recovery"
RUNS = OUTD / "runs"
T4RUNS = HERE / "out" / "e3-trial4" / "runs"
ARM = "a12"
CODE = ((layout.MODEL_REL + '/estimator.py'), (layout.MODEL_REL + '/preflight2.py'),
        (layout.MODEL_REL + '/estimator_recovery.py'), (layout.MODEL_REL + '/e3_trial4.py'),
        (layout.MODEL_REL + '/e3_dfix3.py'),
        (layout.MODEL_REL + '/world.py'),
        (layout.MODEL_REL + '/flight2_a12_recovery.py'))   # the runner hashes itself too


def code_sha256() -> dict:
    """sha256 of the E3 path, the recovery machinery, the simulator and this runner (recorded per job and in the
    aggregate; score_flight2.recovery_ranges counts a job record only while every file of its RECOVERY_CODE, this
    runner included, is as recorded:)."""
    import hashlib
    root = layout.repo(HERE)
    return {f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in CODE}
SEEDS4 = (0, 1, 39, 40)
JOBS = ([("plain", s, o) for s in (0, 1) for o in (0, 1)] + [("sparseitems", s, o) for s in SEEDS4 for o in (0, 1)]
        + [("plain", s, o) for s in (39, 40) for o in (0, 1)]
        + [(wt, s, o) for wt in ("gapdrop", "slopehet") for s in SEEDS4 for o in (0, 1)])


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def run_file(wt, seed, obs):
    return RUNS / f"{wt}-{ARM}-seed{seed}-obs{obs}.json.gz"


def job(wt, seed, obs):
    import e3_trial4 as T4
    import e3_dfix3 as T3
    import preflight2 as PF
    seed, obs = int(seed), int(obs)
    if run_file(wt, seed, obs).exists():
        log("present", wt, seed, obs)
        return 0
    ER = T3.rec_setup(wt)
    RUNS.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    if not T3.cache_file(wt, seed, obs).exists():
        ER.build_cache(seed, obs)
    log("cache", wt, seed, obs, round(time.time() - t0), "s")
    ER.FLOWN.update(item_pool=("eb", 1.0), gap_term="step+dose@all", **PF.E3_A12)   # CAL_KW_A12's three options
    base_tag = ER._flown_tag
    ER._flown_tag = lambda: base_tag() + "-a12"                                  # never Part L's or trial 4's paths
    t1 = time.time()
    c0 = code_sha256()
    ER.run_partj(seed, obs)
    assert code_sha256() == c0, "the E3 path changed during the job"
    wtag, tg = ER.world_tag(), ER._flown_tag()
    src_rows = WORK / f"rows-partj{tg}{wtag}-seed{seed}-obs{obs}.npz"
    src_job = ER.OUT / ("partm" if wtag else "partl") / f"job{tg}{wtag}-seed{seed}-obs{obs}.json"
    import numpy as np
    z = np.load(src_rows)
    jj = json.loads(src_job.read_text())
    assert jj.get("flown", {}).get("d_freq_n") == 30 and jj["flown"].get("gap_dose_free") is True, jj.get("flown")
    rec = {"world": wt, "override": T3.WT[wt], "arm": ARM, "seed": seed, "obs": obs, "job": jj,
           "code_sha256": code_sha256(),
           "profile_calls": None, "gap_passes": None,
           "worlds": {wn: T4.compact_world(z, wn) for wn in T4.WORLDS3}, "seconds": round(time.time() - t1)}
    del z
    src_rows.unlink()
    src_job.unlink()
    run_file(wt, seed, obs).write_bytes(gzip.compress(json.dumps(rec, default=float).encode()))
    T3.cache_file(wt, seed, obs).unlink()
    log("done", wt, seed, obs, rec["seconds"], "s")
    return 0


def queue():
    for wt, s, o in JOBS:
        if run_file(wt, s, o).exists():
            continue
        if (WORK / "STOP").exists():
            log("STOP")
            return 0
        rc = subprocess.call(["nice", "-n", "19", sys.executable, __file__, "job", wt, str(s), str(o)])
        log("job", wt, s, o, "rc", rc)
    return 0


def _cmp(a, b, path=""):
    """Differences between two compact records beyond float noise (1e-6 relative, counts exact)."""
    out = []
    if isinstance(a, dict):
        for k in set(a) | set(b):
            if k not in a or k not in b:
                out.append(f"{path}/{k} missing")
            else:
                out += _cmp(a[k], b[k], f"{path}/{k}")
    elif isinstance(a, list):
        if len(a) != len(b):
            return [f"{path} length {len(a)} vs {len(b)}"]
        for i, (x, y) in enumerate(zip(a, b)):
            out += _cmp(x, y, f"{path}[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        if abs(a - b) > 1e-6 * max(1.0, abs(a), abs(b)):
            out.append(f"{path} {a!r} vs {b!r}")
    elif a != b:
        out.append(f"{path} {a!r} vs {b!r}")
    return out


def score():
    import e3_trial4 as T4
    ref = json.loads((HERE / "out" / "estimator" / "recovery-partm-2026-11-10.json").read_text())["features"]
    out = {"what": "flight 2 A12 recovery H1-H5 at the final pins (pinned estimator, CAL_KW_A12 options, no hook)",
           "prior": "out/ledger/prior-flight2-a12-part2.json", "jobs_done": sum(run_file(*j).exists() for j in JOBS),
           "jobs_total": len(JOBS)}
    eq = {}
    for wt, s, o in JOBS:
        a, b = run_file(wt, s, o), T4RUNS / f"{wt}-s30h1-seed{s}-obs{o}.json.gz"
        if a.exists() and b.exists():
            ra, rb = (json.loads(gzip.decompress(p.read_bytes())) for p in (a, b))
            eq[f"{wt} seed {s} obs {o}"] = _cmp(ra["worlds"], rb["worlds"])[:5]
    out["equal_trial4_s30h1"] = {"compared": len(eq), "differing": {k: v for k, v in eq.items() if v}}
    now = code_sha256()
    stale = [f"{wt} seed {s} obs {o}" for wt, s, o in JOBS if run_file(wt, s, o).exists() and
             json.loads(gzip.decompress(run_file(wt, s, o).read_bytes())).get("code_sha256") != now]
    out["code_sha256"], out["jobs_not_at_current_code"] = now, stale
    # report only (written after the prior, before any score): the size of the differences from trial 4's s30h1
    # cells, which ran on rented AMD droplets (trial 4's write-up: pod-against-local float noise, 1e-9 to 5e-5)
    dd = {}
    for wt, seeds in (("plain", (0, 1)), ("sparseitems", SEEDS4), ("gapdrop", SEEDS4), ("slopehet", SEEDS4)):
        A_, B_ = T4.read_set(wt, ARM, seeds, RUNS), T4.read_set(wt, "s30h1", seeds, T4RUNS)
        if A_ is None or B_ is None:
            continue
        dc, db, df_ = 0.0, 0.0, 0.0
        for key, ca in A_["cells"].items():
            cb = B_["cells"][key]
            for bn, x in ca["bins"].items():
                y = cb["bins"].get(bn, {})
                if "cov80" in x and "cov80" in y:
                    dc, db = max(dc, abs(x["cov80"] - y["cov80"])), max(db, abs(x["bias"] - y["bias"]))
            if ca.get("false_mastery_all") is not None and cb.get("false_mastery_all") is not None:
                df_ = max(df_, abs(ca["false_mastery_all"] - cb["false_mastery_all"]))
        dd[wt] = {"max_abs_d_cov80": dc, "max_abs_d_bias": db, "max_abs_d_false_mastery": df_}
    out["differences_from_trial4_report_only"] = dd
    R = T4.read_set("plain", ARM, (0, 1), RUNS)
    out["H4"] = {"complete": False} if R is None else {"complete": True, **T4.h4_read(R)}
    out["H5"] = {}
    for wt, feat in (("sparseitems", "SPARSE_ITEMS"), ("gapdrop", "GAP_DROP"), ("slopehet", "SLOPE_HET")):
        R = T4.read_set(wt, ARM, SEEDS4, RUNS)
        out["H5"][feat] = {"complete": False} if R is None else {"complete": True, **T4.h5_feature(R, ref[feat], ARM)}
    cells = {}
    for wt in ("plain", "gapdrop", "sparseitems", "slopehet"):
        R = T4.read_set(wt, ARM, SEEDS4, RUNS)
        if R is not None:
            cells[wt] = R["cells"]
    out["H1_H3_cells"] = cells
    rng = {}
    if "plain" in cells:
        for wn in ("W1off", "W2"):
            v = [c["cov80"] for o in (0, 1) for b, c in cells["plain"][f"{wn} / OBS {o}"]["bins"].items()
                 if "cov80" in c and b in ("2-3", "4-7", "8-15", "16-31", "32+")]
            rng[wn] = [min(v), max(v)] if v else None
        fm = [cells["plain"][f"{wn} / OBS {o}"].get("false_mastery_all") for wn in ("W1off", "W2") for o in (0, 1)]
        fm = [x for x in fm if x is not None]
        rng["false_mastery_all_claims"] = [min(fm), max(fm)] if fm else None
    out["ranges_plain"] = rng
    h5ok = all(x.get("pass") for x in out["H5"].values()) if all(x.get("complete") for x in out["H5"].values()) \
        else None
    if out["jobs_done"] == len(JOBS) and out["H4"].get("complete") and not stale:
        d = out["equal_trial4_s30h1"]["differing"]
        f = lambda r: f"{r[0]:.2f}-{r[1]:.2f}" if r else "n/a"  # noqa: E731
        out["string"] = (f"E3 RECOVERY A12: H4 {'PASS' if out['H4']['pass'] else 'FAIL'}, H5 "
                         f"{'PASS' if h5ok else 'FAIL'}; "
                         + ("REPRODUCES TRIAL 4" if not d else f"DIFFERS FROM TRIAL 4 ({len(d)} cells)")
                         + f"; W1 cov80 {f(rng.get('W1off'))}, W2 cov80 {f(rng.get('W2'))}, false mastery "
                           f"{f(rng.get('false_mastery_all_claims'))}")
    else:
        out["string"] = f"incomplete ({out['jobs_done']} of {len(JOBS)} jobs)"
    OUTD.mkdir(parents=True, exist_ok=True)
    (OUTD / "recovery-a12-2026-11-14.json").write_text(json.dumps(out, indent=1, default=float))
    print(out["string"])
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(queue() if a[:1] == ["queue"] else job(*a[1:4]) if a[:1] == ["job"] else score() if a[:1] == ["score"]
             else print(__doc__) or 2)
