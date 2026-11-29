"""Flight 2's Best-LR retention floor of record (registration s4.3a, G9) and the report-only long-gap planted line L
(Amendment 1 A1.3), on half B's STRUCTURE-ONLY cache, before RUN-OPEN. Registration:
reviews/<date>-flight2-registration.md (the draft is reviews/2026-11-07-flight2-registration-DRAFT.md; A1.12 lists this
file). Writes out/flight2-floor.json (aggregates only) with the line `Retention floor: PASS at <commit>` or
`Retention floor: FAIL at <commit>: <clauses>`.

DATA:
  algebra0607 half B   KDD Cup 2010 Algebra I 2006-07 train (`kddcup2010-algebra0607`, $KDD_ALGEBRA0607; DataShop ds4524
                       terms, research use, no redistribution). HELD OUT, flight 2's corpus. This module reads
                       ONLY the structure-only cache flight2_loader.py writes from the six guarded non-outcome fields
                       (A1.10 m9): `guard_cache` refuses any cache holding an outcome array or a load record
                       whose fields include an outcome column. Fitting the 26 Best-LR worlds reads planted outcomes only.
                       The half-B run (`--fit`, `--score`) refuses until the independent code check (G2) is committed
                       with its pins equal to the files (flight2.pins()); nothing here has been run on half B.
  algebra0607 half A   SPENT. The self-test reads the re-flight's run cache (its outcome arrays are dropped
                       before the frame is built) and the stored v3 worlds in a working copy.
Per-row worlds stay in $FLIGHT2_SCRATCH/algebra0607-B/floor/ (scratch); only aggregates go to out/.

WORLDS (s4.3a; the rehearsal's seeds and constructions, unchanged):
  plain     null-a/b/c: flight1_bridge06.planted_world (phi 0, seeds 101-103); s1001-s1007:
            reflight_floor_v3_rehearsal.truth(df, "plain", seed) (the same construction and draw order)
  slopes    truth(df, "slopes", 2001-2005);  itemfreq  truth(df, "itemfreq", 3001-3005)
  phi       planted_world phi0.15 / phi0.3 / phi0.6 (seeds 201, 301, 401)
  L line    long_world(df, 5001-5003): planted_world's body with phi .3 applied only where the gap on the KC combination
            is >= 28 days (A1.3). Report only: it enters no clause and no string.
  FIT       every world as the real data: kt_check.encode / folds, Best-LR, C 1, max_iter 1000, out of fold
            (copied from reflight_floor_v3_rehearsal.py:job, whose paths and frame are hard-coded).
STATISTIC: the judged one, flight1_bridge06.stat(2, ...) on reflight_floor_v3_longbins.contexts(df)["all-returns"], all
rows; the clauses are reflight_floor_v3_longbins.judge's (N-centring, N-calibration, family, S, K).

    python3 flight2_floor.py --fit [--workers 2]   # half B (after G2): the 26 worlds on the structure-only cache
    python3 flight2_floor.py --score               # half B (after G2): out/flight2-floor.json, the floor string
    python3 flight2_floor.py --rehearse-fit        # G5: the same worlds on spent half A's rehearsal structure cache
    python3 flight2_floor.py --selftest            # spent half A and fixtures only (see selftest())
Env: $FLIGHT2_SCRATCH (scratch root, default /tmp/flight2). One core per process (OMP/BLAS threads 1), nice 19.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE)
SCR2 = Path(os.environ.get("FLIGHT2_SCRATCH", "/tmp/flight2"))
B_ROOT = SCR2 / "algebra0607-B"
STRUCT_CACHE = B_ROOT / "structure"                  # flight2_loader.py --structure writes here
FLOOR_DIR = B_ROOT / "floor"
OUT = HERE / "out" / "flight2-floor.json"
SCRATCH_ROOT = Path(layout.scratch(''))
HALF_A_CACHE = SCRATCH_ROOT / "reflight" / "algebra0607-A" / "cache"     # spent: self-test only
PREP = HERE / "out" / "audit" / "flight2-retention-prep-2026-11-07.json"

PLAIN_SEEDS = list(range(1001, 1008))
SLOPE_SEEDS = list(range(2001, 2006))
ITEM_SEEDS = list(range(3001, 3006))
PHIS = ("phi0.15", "phi0.3", "phi0.6")
L_SEEDS = (5001, 5002, 5003)
L_NAMES = ("long-a", "long-b", "long-c")
L_PHI, L_THRESHOLD = 0.3, 28.0
OUTCOME_ARRAYS = {"cfa", "inc", "hints", "correct"}
SIX_FIELDS = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time", "KC(Default)"]
# Amendment 5 (A5.2): the structure-only cache also carries two non-outcome fields (Problem Hierarchy, Step Start
# Time); the eight are read in the file's column order. The guard accepts exactly this list.
FIELDS_READ = ["Anon Student Id", "Problem Hierarchy", "Problem Name", "Problem View", "Step Name", "Step Start Time",
               "First Transaction Time", "KC(Default)"]
STRUCT_ARRAYS = ("user_id", "item_id", "combo", "ts", "view1", "first_try", "first_step", "opp", "gap_days", "Q")
CLAUSES = ("N-centring", "N-calibration", "family", "S", "K")
_RULE_KEY = {"N-centring": "N_centring", "N-calibration": "N_calibration", "family": "family_systematic", "S": "S",
             "K": "K"}

_L = {}


def libs(cache=None):
    """flight1_bridge06 (F), reflight_floor_v3_rehearsal (R), reflight_floor_v3_longbins (LB), kt_check (KT). F binds
    $FLIGHT1_SCRATCH at import, so it is pointed at `cache` (or the structure cache) first; R and LB read sys.argv for
    `--corpus` at import, so this module never takes a `--corpus` argument."""
    if not _L:
        assert "--corpus" not in sys.argv, "flight2_floor takes no --corpus (reflight_floor_v3_rehearsal reads it)"
        if "flight1_bridge06" not in sys.modules:      # a job process has already bound it to its run cache
            os.environ["FLIGHT1_SCRATCH"] = str(cache or STRUCT_CACHE)
        sys.path.insert(0, str(HERE))
        LB = layout.need("reflight_floor_v3_longbins", "the re-flight floor's long-bin worlds")
        R = LB.R
        _L.update(F=R.F, R=R, LB=LB, KT=R.F.kt())
    return _L["F"], _L["R"], _L["LB"], _L["KT"]


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ---------------------------------------------------------------- the structure-only frame (no outcome)
def guard_cache(cache: Path):
    """The floor reads no outcome: the cache's arrays and its load record are checked before anything is built."""
    z = np.load(cache / "rows-main.npz")
    bad = OUTCOME_ARRAYS.intersection(z.files)
    assert not bad, f"REFUSED: the structure cache holds outcome arrays {sorted(bad)}"
    rec = json.loads((cache / "structure.json").read_text())
    fr = rec.get("fields_read")
    assert fr == FIELDS_READ, f"REFUSED: the structure cache was not read from the eight guarded fields: {fr}"
    assert rec.get("guard") == "asserted", "REFUSED: the structure read did not record its outcome guard"
    return z


def frame_from_arrays(d: dict):
    """flight1_bridge06.rows()'s frame (copied from flight1_bridge06.py:rows), with the outcome columns left out:
    `correct` and `help` need the outcome and the floor never reads them."""
    import pandas as pd
    d = {k: d[k] for k in STRUCT_ARRAYS}
    Q = d.pop("Q")
    df = pd.DataFrame(d)
    df["timestamp"] = df.ts
    df["skill_id"] = df.combo
    df["kc"] = df.combo
    df["t"] = df.ts.astype(np.float64)
    df["original"] = df.first_step.astype(np.int8)
    df["mc"] = False
    return df, Q


def structure_frame(cache: Path = STRUCT_CACHE):
    z = guard_cache(cache)
    return frame_from_arrays({k: z[k] for k in z.files})


# ---------------------------------------------------------------- worlds
def world_list():
    w = [("plain", n, None) for n in ("null-a", "null-b", "null-c")] + [("plain", f"s{s}", s) for s in PLAIN_SEEDS]
    w += [("slopes", f"s{s}", s) for s in SLOPE_SEEDS] + [("itemfreq", f"s{s}", s) for s in ITEM_SEEDS]
    return w


def long_world(df, seed, threshold=L_THRESHOLD, phi=L_PHI):
    """NEW (A1.3): flight1_bridge06.planted_world's body (draws alpha, delta, then y, in its order), with phi applied
    only where the gap on the KC combination is >= `threshold` days:
        logit = alpha_u - delta_i + 0.3 log(1 + opp) - phi log(1 + gap) [gap >= threshold].
    With threshold 0 and seed 301 it is planted_world's phi0.3 world bit for bit (selftest). Returns y, p_true,
    p_noforget."""
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    gap = np.nan_to_num(df.gap_days.values, nan=0.0)
    base = alpha[df.user_id.values] - delta[df.item_id.values] + 0.3 * np.log1p(df.opp.values)
    on = gap >= threshold
    logit = base - phi * np.where(on, np.log1p(np.maximum(gap, 0)), 0.0)
    y = (rng.random(len(df)) < 1 / (1 + np.exp(-logit))).astype(np.int32)
    return y, 1 / (1 + np.exp(-logit)), 1 / (1 + np.exp(-base))


def planted(df, family, name, seed):
    """(y, p_true, p_noforget or None) for any floor world."""
    F, R, _, _ = libs()
    if name in F.FLOOR_WORLDS:
        y, pt, pn, _ = F.planted_world(df, name)
        return y, pt, (pn if name in PHIS else None)
    if family == "long":
        return long_world(df, seed)
    y, pt = R.truth(df, family, seed)
    return y, pt, None


def fit_world(df, Q, y):
    """Best-LR out of fold, as the real data: copied from reflight_floor_v3_rehearsal.py:job (its fit lines)."""
    from sklearn.linear_model import LogisticRegression
    import warnings
    _, _, _, KT = libs()
    sim = df[["user_id", "item_id", "timestamp", "skill_id"]].copy()
    sim["correct"] = y
    X = KT.encode(sim, Q, True)
    pred = np.zeros(len(sim))
    users = sim.user_id.values
    iters = []
    for tu in KT.folds(np.unique(users)):
        tem = np.isin(users, tu)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = LogisticRegression(solver="lbfgs", max_iter=1000, C=1.0).fit(X[~tem], y[~tem])
        iters.append(int(m.n_iter_[0]))
        pred[tem] = m.predict_proba(X[tem])[:, 1]
    return pred, iters


def all_worlds():
    """Every world fitted before RUN-OPEN: the 20 nulls, the three phi worlds, the three L worlds."""
    w = [(f, n, s) for f, n, s in world_list()] + [("phi", n, None) for n in PHIS]
    return w + [("long", n, s) for n, s in zip(L_NAMES, L_SEEDS)]


def world_file(fam, name, d=FLOOR_DIR):
    return d / f"world-{fam}-{name}.npz"


def job(fam, name, seed, cache=str(STRUCT_CACHE), d=str(FLOOR_DIR)):
    fp = world_file(fam, name, Path(d))
    if fp.exists():
        return str(fp), "present (runs once)"
    os.nice(19)
    t0 = time.time()
    df, Q = structure_frame(Path(cache))
    y, pt, pn = planted(df, fam, name, seed)
    pred, iters = fit_world(df, Q, y)
    Path(d).mkdir(parents=True, exist_ok=True)
    tmp = fp.with_suffix(".tmp.npz")
    extra = {} if pn is None else {"p_noforget": pn}
    np.savez_compressed(tmp, y=y, pred=pred, p_true=pt, iters=np.array(iters), **extra)
    tmp.rename(fp)
    return str(fp), f"{time.time() - t0:.0f}s iters {iters}"


def world_hashes(d=FLOOR_DIR) -> dict:
    """G2 M1: sha256 of every pre-RUN-OPEN world file, recorded in the floor of record and checked by the
    scorer's integrity() against the files E3's null rule, the U floor and the bias correction read."""
    return {f"{fam}:{name}": (hashlib.sha256(world_file(fam, name, d).read_bytes()).hexdigest()
                              if world_file(fam, name, d).exists() else None) for fam, name, _ in all_worlds()}


def planted_mismatches(df, worlds) -> list:
    """G2 M1: each world's y and p_true equal planted(df, family, name, seed) on `df`, bit for bit (the draw is
    seeded, so a world file built on another frame, or edited, is caught). `worlds`: [(family, name, arrays)]."""
    seeds = {n: sd for _, n, sd in all_worlds()}
    bad = []
    for fam, name, z in worlds:
        y, pt, _ = planted(df, fam, name, seeds[name])
        if not (np.array_equal(np.asarray(z["y"]), y) and np.array_equal(np.asarray(z["p_true"]), pt)):
            bad.append(f"{fam}:{name}")
    return bad


def require_code_check():
    """The half-B floor runs only after G2 (the brief: 'it needs the code check first')."""
    sys.path.insert(0, str(HERE))
    import flight2
    ok, why, _ = flight2.pins()
    if not ok:
        raise SystemExit(f"refused: the half-B floor runs after the independent code check (G2): {why}")
    return why


REHEARSE_STRUCT = SCR2 / "rehearse-algebra0607-A" / "structure"   # spent half A (flight2_loader.py --structure --half A)
REHEARSE_FLOOR = SCR2 / "rehearse-algebra0607-A" / "floor"


def fit_all(workers, rehearse=False):
    """The 26 worlds on half B's structure cache (after G2), or, with rehearse, on spent half A's rehearsal structure
    cache (G5's full path needs them; scratch only, no gate)."""
    from concurrent.futures import ProcessPoolExecutor
    cache, d = (REHEARSE_STRUCT, REHEARSE_FLOOR) if rehearse else (STRUCT_CACHE, FLOOR_DIR)
    if not rehearse:
        require_code_check()
    structure_frame(cache)                         # guard first
    todo = [w for w in all_worlds() if not world_file(w[0], w[1], d).exists()]
    log("todo", len(todo))
    n = len(todo)
    with ProcessPoolExecutor(max_workers=min(2, workers)) as ex:
        for r in ex.map(job, *zip(*todo), [str(cache)] * n, [str(d)] * n):
            log("world", *r)


# ---------------------------------------------------------------- the clauses, the string, the L line
def ctx_28plus(df):
    """NEW (A1.3): gap rows of 28 days or more, same rows the all-returns same rows (reflight_floor_v3_longbins.contexts'
    construction for its two long bins, joined)."""
    _, _, LB, _ = libs()
    cs = LB.contexts(df)
    c = copy.copy(cs["all-returns"])
    g = np.nan_to_num(df.gap_days.values, nan=-1.0)
    c.gap_rows = g >= 28
    c.same_rows = cs["all-returns"].same_rows
    return c


def floor_string(rule: dict, commit: str) -> str:
    """`Retention floor: PASS at <commit>` or `... FAIL at <commit>: <failed clauses, in registered order>`."""
    failed = [c for c in CLAUSES if not rule[_RULE_KEY[c]]]
    return f"Retention floor: PASS at {commit}" if not failed else f"Retention floor: FAIL at {commit}: {', '.join(failed)}"


def l_line(df, ctx, lworlds: dict, null_median_se: float, valid: bool):
    """A1.3's report: per world and pooled, T on the judged statistic and its CI, the truth T(p_true - p_noforget), the
    share recovered, D28 (the truth inside gaps >= 28 d), s = T / D28, and m50 = 1.96 x SE / s with SE the median
    within-world bootstrap SE of the 20 Best-LR nulls. Report only."""
    F, R, _, _ = libs()
    if not valid or len(lworlds) != len(L_NAMES):
        return {"line": "L LINE: NOT COMPUTED", "reason": "a fit failed C7's tests or a world is missing"}
    c28 = ctx_28plus(df)
    per = {}
    for name, z in lworlds.items():
        r = R.summ(*F.stat(2, ctx, z["y"] - z["pred"]))
        tr = float(F.stat(2, ctx, z["p_true"] - z["p_noforget"])[0].mean())
        d28 = float(F.stat(2, c28, z["p_true"] - z["p_noforget"])[0].mean())
        per[name] = {"T": r["T"], "ci": r["ci"], "boot_se": r["boot_se"], "truth": tr,
                     "recovered": r["T"] / tr if tr else None, "D28": d28, "s": r["T"] / d28 if d28 else None}
    P = R.pooled([v["T"] for v in per.values()])
    d28m = float(np.mean([v["D28"] for v in per.values()]))
    s = P["mean"] / d28m if d28m else None
    m50 = 1.96 * null_median_se / s if s else None
    return {"line": "L LINE: COMPUTED", "worlds": per, "pooled": P, "pooled_ci_wholly_below_0": bool(P["ci"][1] < 0),
            "D28_mean": d28m, "s_pooled": s, "null_median_boot_se": null_median_se,
            "m50": m50, "m50_signed_as_T": (-m50 if m50 is not None else None),
            "m50_note": ("m50 = 1.96 x SE / s (A1.3), a magnitude; m50_signed_as_T is the same miss in T's sign "
                         "(negative = forgetting missed). Report only: no clause, no string.")}


def score_worlds(df, worlds, phis, lworlds=None, l_valid=True):
    """judge() on the all-returns context, plus the L line. `worlds`: [(family, name, arrays)], `phis`: {name: arrays}."""
    _, _, LB, _ = libs()
    ctx = LB.contexts(df)["all-returns"]
    j = LB.judge(ctx, worlds, phis)
    out = {"judged": j}
    if lworlds is not None:
        out["long_gap_line"] = l_line(df, ctx, lworlds, j["median_boot_se"], l_valid)
    return out


def _git_head():
    r = subprocess.run(["git", "rev-parse", "--short=8", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip()


def score(force_cache=None):
    """Half B: out/flight2-floor.json, written once."""
    import flight2
    why = require_code_check()
    if OUT.exists():
        raise SystemExit(f"refused: {OUT.name} exists (the floor of record is written once)")
    df, _ = structure_frame()
    load = lambda p, keys: {k: np.load(p)[k] for k in keys if k in np.load(p).files}  # noqa: E731
    worlds = [(f, n, load(world_file(f, n), ("y", "pred", "p_true", "iters"))) for f, n, _ in world_list()]
    phis = {n: load(world_file("phi", n), ("y", "pred", "p_true", "p_noforget", "iters")) for n in PHIS}
    lw = {n: load(world_file("long", n), ("y", "pred", "p_true", "p_noforget", "iters")) for n in L_NAMES}
    l_valid = all((np.asarray(z["iters"]) < 1000).all() and np.isfinite(z["pred"]).all() for z in lw.values())
    res = score_worlds(df, worlds, phis, lw, l_valid)
    j = res["judged"]
    commit = _git_head()
    rec = {"rule": "flight 2 registration s4.3a (floor rule v3 with amendments) on the judged all-returns "
                   "statistic, all rows; A1.3 L line report only",
           "corpus": "algebra0607 half B, STRUCTURE-ONLY cache (six guarded non-outcome fields; planted outcomes only)",
           "structure_cache_md5": hashlib.md5((STRUCT_CACHE / "rows-main.npz").read_bytes()).hexdigest(),
           "world_sha256": world_hashes(FLOOR_DIR),
           "code_check": why, "code_sha256": flight2.code_hashes(),
           "worlds_converged": {f"{f}:{n}": bool((np.asarray(z["iters"]) < 1000).all()) for f, n, z in worlds},
           "pooled": j["pooled"], "sd_over_median_boot_se": j["sd_over_median_boot_se"],
           "median_boot_se": j["median_boot_se"], "ci_excluding_0": j["ci_excluding_0"], "families": j["families"],
           "phi": j["phi"], "rule_clauses": j["rule"], "worlds": [{k: v for k, v in w.items()} for w in j["worlds"]],
           "long_gap_line": res["long_gap_line"], "commit": commit,
           "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    rec["verdict"] = floor_string(j["rule"], commit)
    OUT.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(rec["verdict"])


# ---------------------------------------------------------------- G7: the rehearsal bank on spent assist17 (G2 M4)
G7_PRIOR_GLOB = "prior-flight2-blr-assist17-*.json"


def bank_job(fam, name, seed, cache, d):
    """job() on a SPENT corpus's flight-1-format cache: the frame is built from its non-outcome arrays only (the cache
    holds outcome arrays, so guard_cache does not apply; the outcomes are planted, never read)."""
    fp = world_file(fam, name, Path(d))
    if fp.exists():
        return str(fp), "present (runs once)"
    os.nice(19)
    t0 = time.time()
    z = np.load(Path(cache) / "rows-main.npz")
    df, Q = frame_from_arrays({k: z[k] for k in STRUCT_ARRAYS})
    y, pt, pn = planted(df, fam, name, seed)
    pred, iters = fit_world(df, Q, y)
    Path(d).mkdir(parents=True, exist_ok=True)
    tmp = fp.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, y=y, pred=pred, p_true=pt, iters=np.array(iters), **({} if pn is None else {"p_noforget": pn}))
    tmp.rename(fp)
    return str(fp), f"{time.time() - t0:.0f}s iters {iters}"


def rehearse_bank(workers=2):
    """G7 (registration s8; G2 M4): the judged statistic's Best-LR floor v3 on spent assist17, through this
    file's code: the 26 worlds planted on assist17's frame and fitted (bank_job), then score_worlds and floor_string,
    written once to out/flight2-blr-assist17-rehearsal.json with the sha256 of the code. Refuses without a committed
    prior, without the cache ($FLIGHT2_ASSIST17_CACHE, flight-1 format) or when the record exists."""
    import glob as _glob
    from concurrent.futures import ProcessPoolExecutor
    sys.path.insert(0, str(HERE))
    import flight2
    cache = flight2.g6_cache("assist17")               # G2 N1: refuses a cache that could be half B's
    if flight2.G7_FILE.exists():
        raise SystemExit(f"refused: {flight2.G7_FILE.name} exists")
    if not [q for q in _glob.glob(str(HERE / "out" / "ledger" / G7_PRIOR_GLOB)) if flight2.committed(Path(q))]:
        raise SystemExit(f"refused: no committed out/ledger/{G7_PRIOR_GLOB} (predictions first)")
    if not (cache / "rows-main.npz").exists():
        raise SystemExit(f"refused: no flight-1-format assist17 cache at {cache}")
    libs(cache)
    d = SCR2 / "assist17" / "floor"
    todo = [w for w in all_worlds() if not world_file(w[0], w[1], d).exists()]
    n = len(todo)
    if n:
        with ProcessPoolExecutor(max_workers=min(2, workers)) as ex:
            for r in ex.map(bank_job, *zip(*todo), [str(cache)] * n, [str(d)] * n):
                log("world", *r)
    z = np.load(cache / "rows-main.npz")
    df, _ = frame_from_arrays({k: z[k] for k in STRUCT_ARRAYS})
    ld = lambda f, n_, keys: {k: np.load(world_file(f, n_, d))[k] for k in keys  # noqa: E731
                              if k in np.load(world_file(f, n_, d)).files}
    worlds = [(f, n_, ld(f, n_, ("y", "pred", "p_true", "iters"))) for f, n_, _ in world_list()]
    phis = {n_: ld("phi", n_, ("y", "pred", "p_true", "p_noforget", "iters")) for n_ in PHIS}
    lw = {n_: ld("long", n_, ("y", "pred", "p_true", "p_noforget", "iters")) for n_ in L_NAMES}
    l_valid = all((np.asarray(w["iters"]) < 1000).all() and np.isfinite(w["pred"]).all() for w in lw.values())
    res = score_worlds(df, worlds, phis, lw, l_valid)
    j = res["judged"]
    commit = _git_head()
    rec = {"rule": "flight 2 registration s8 G7: floor rule v3 (s4.3a) on the judged all-returns statistic, spent "
                   "assist17, through flight2_floor.rehearse_bank", "corpus": "assist17 (spent)",
           "cache_md5": hashlib.md5((cache / "rows-main.npz").read_bytes()).hexdigest(),
           "world_sha256": world_hashes(d), "pooled": j["pooled"], "ci_excluding_0": j["ci_excluding_0"],
           "families": j["families"], "phi": j["phi"], "rule_clauses": j["rule"], "worlds": j["worlds"],
           "long_gap_line": res["long_gap_line"], "commit": commit, "code_sha256": flight2.code_hashes(),
           "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    rec["verdict"] = floor_string(j["rule"], commit)
    flight2.G7_FILE.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(rec["verdict"])
    return 0


# ---------------------------------------------------------------- self-test (spent half A and fixtures only)
def halfA_worlds():
    """The stored v3 worlds of spent half A (reflight_floor_v3_rehearsal.world_path with corpus A)."""
    jobs = HALF_A_CACHE / "jobs"
    out = []
    for fam, name, _ in world_list():
        if fam == "plain" and name.startswith("null"):
            p = jobs / f"floor-world-{name}.npz"
        elif fam == "plain":
            p = SCRATCH_ROOT / "floor-audit" / "worlds" / f"null-{name}-it1000.npz"
        else:
            p = SCRATCH_ROOT / "floor-v3" / "A" / f"null-{fam}-{name}.npz"
        out.append((fam, name, p))
    return out


def selftest():
    F, R, LB, _ = libs(HALF_A_CACHE)
    t0 = time.time()
    z = np.load(HALF_A_CACHE / "rows-main.npz")
    df, Q = frame_from_arrays({k: z[k] for k in STRUCT_ARRAYS})        # outcome arrays dropped before the frame
    assert not OUTCOME_ARRAYS.intersection(df.columns)
    chk = {}
    # (1) the rehearsal's all-returns floor record on spent half A, to 1e-12
    ld = lambda p, keys: (lambda zz: {k: zz[k] for k in keys})(np.load(p))  # noqa: E731
    worlds = [(f, n, ld(p, ("y", "pred", "p_true"))) for f, n, p in halfA_worlds()]
    phis = {n: ld(HALF_A_CACHE / "jobs" / f"floor-world-{n}.npz", ("y", "pred", "p_true", "p_noforget")) for n in PHIS}
    # L-line code path exercised with stand-ins (the real L worlds are fitted on half B at G9): the stored phi0.3 world
    stand = {n: phis["phi0.3"] for n in L_NAMES}
    res = score_worlds(df, worlds, phis, stand, True)
    j = res["judged"]
    rec = json.loads(PREP.read_text())["A"]["bins"]["all-returns"]
    d = max(abs(j["pooled"]["mean"] - rec["pooled"]["mean"]), abs(j["pooled"]["ci"][0] - rec["pooled"]["ci"][0]),
            abs(j["pooled"]["ci"][1] - rec["pooled"]["ci"][1]),
            abs(j["sd_over_median_boot_se"] - rec["sd_over_median_boot_se"]),
            abs(j["phi"]["phi0.3"]["T"] - rec["phi"]["phi0.3"]["T"]))
    chk["reproduces_halfA_all_returns_floor_1e-12"] = bool(d < 1e-12 and j["ci_excluding_0"] == rec["ci_excluding_0"]
                                                          and j["rule"] == rec["rule"] and j["pass"] == rec["pass"])
    chk["halfA_values"] = {"mean": j["pooled"]["mean"], "ci": j["pooled"]["ci"], "sd_se": j["sd_over_median_boot_se"],
                           "excl": j["ci_excluding_0"], "maxdiff": d, "pass": j["pass"]}
    # (2) long_world(df, 301, threshold=0) == planted_world phi0.3, bit for bit
    y0, pt0, pn0, _ = F.planted_world(df, "phi0.3")
    y1, pt1, pn1 = long_world(df, 301, threshold=0)
    chk["long_world_threshold0_equals_phi0.3_bitwise"] = bool(np.array_equal(y0, y1) and np.array_equal(pt0, pt1)
                                                              and np.array_equal(pn0, pn1))
    y2, _, _ = long_world(df, 5001)
    chk["long_world_threshold28_differs_from_threshold0"] = bool(not np.array_equal(y2, long_world(df, 5001, 0)[0]))
    # (3) ctx_28plus has as many gap rows as the 28-56 and 56+ contexts together
    cs = LB.contexts(df)
    c28 = ctx_28plus(df)
    chk["ctx_28plus_gap_rows_equal_28_56_plus_56plus"] = bool(
        int(c28.gap_rows.sum()) == int(cs["28-56"].gap_rows.sum()) + int(cs["56+"].gap_rows.sum())
        and np.array_equal(c28.same_rows, cs["all-returns"].same_rows))
    # (4) the guard refuses an outcome column (a mutated structure cache with cfa, and a load record with an outcome
    # field), and accepts a clean one
    import tempfile
    with tempfile.TemporaryDirectory(dir=str(SCRATCH_ROOT)) as td:
        td = Path(td)
        clean = {k: z[k] for k in STRUCT_ARRAYS}
        np.savez(td / "rows-main.npz", **clean)
        (td / "structure.json").write_text(json.dumps({"fields_read": FIELDS_READ, "guard": "asserted"}))
        try:
            guard_cache(td)
            chk["guard_accepts_clean"] = True
        except AssertionError:
            chk["guard_accepts_clean"] = False
        np.savez(td / "rows-main.npz", **clean, cfa=z["cfa"])
        try:
            guard_cache(td)
            chk["guard_refuses_outcome_array"] = False
        except AssertionError:
            chk["guard_refuses_outcome_array"] = True
        np.savez(td / "rows-main.npz", **clean)
        (td / "structure.json").write_text(json.dumps({"fields_read": FIELDS_READ + ["Correct First Attempt"],
                                                        "guard": "asserted"}))
        try:
            guard_cache(td)
            chk["guard_refuses_outcome_field_in_record"] = False
        except AssertionError:
            chk["guard_refuses_outcome_field_in_record"] = True
    # (4b) G2 M1: the stored half-A worlds equal planted() on half A's frame, and one flipped outcome is caught
    pm = planted_mismatches(df, worlds + [("phi", n, z_) for n, z_ in phis.items()])
    chk["halfA_worlds_equal_planted_bitwise"] = pm == []
    bent = dict(worlds[0][2])
    bent["y"] = np.array(bent["y"], copy=True)
    bent["y"][0] = 1 - bent["y"][0]
    chk["a_flipped_outcome_is_caught"] = planted_mismatches(df, [(worlds[0][0], worlds[0][1], bent)]) == [
        f"{worlds[0][0]}:{worlds[0][1]}"]
    with tempfile.TemporaryDirectory(dir=str(SCRATCH_ROOT)) as td:
        td = Path(td)
        np.savez(world_file("plain", "null-a", td), y=np.zeros(3))
        wh = world_hashes(td)
        chk["world_hashes_cover_all_worlds_and_mark_missing"] = (len(wh) == len(all_worlds()) and wh["plain:null-a"]
                                                                 and sum(v is None for v in wh.values()) == len(wh) - 1)
    # (5) the floor string is the same with and without the L worlds (report-only)
    s_with = floor_string(score_worlds(df, worlds, phis, stand, True)["judged"]["rule"], "0000000")
    s_without = floor_string(score_worlds(df, worlds, phis, None)["judged"]["rule"], "0000000")
    chk["floor_string_same_with_and_without_L"] = bool(s_with == s_without == "Retention floor: PASS at 0000000")
    chk["L_line_computed_on_stand_ins"] = res["long_gap_line"]["line"] == "L LINE: COMPUTED"
    chk["L_line_not_computed_when_invalid"] = l_line(df, cs["all-returns"], stand, 0.01, False)["line"] == \
        "L LINE: NOT COMPUTED"
    # (6) each clause mutated to fail gives `... FAIL at <commit>: <that clause>`
    mut = {}
    for c in CLAUSES:
        r2 = dict(j["rule"])
        r2[_RULE_KEY[c]] = False
        mut[c] = floor_string(r2, "0000000") == f"Retention floor: FAIL at 0000000: {c}"
    chk["each_clause_mutated_fails_naming_it"] = mut
    flat = [v for k, v in chk.items() if isinstance(v, bool)] + list(mut.values())
    rep = {"selftest": "PASS" if all(flat) else "FAIL", "checks": chk, "seconds": round(time.time() - t0),
           "data": "spent half A (re-flight cache, outcome arrays dropped; stored v3 worlds); fixtures in scratch"}
    print(json.dumps(rep, indent=1, default=float))
    return 0 if all(flat) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--rehearse-fit", action="store_true", help="the worlds on spent half A's rehearsal cache (G5)")
    ap.add_argument("--rehearse-bank", action="store_true", help="G7: the floor on spent assist17")
    a = ap.parse_args()
    if a.rehearse_bank:
        return rehearse_bank(a.workers)
    if a.rehearse_fit:
        fit_all(a.workers, rehearse=True)
        return 0
    if a.selftest:
        return selftest()
    if a.fit:
        fit_all(a.workers)
    if a.score:
        score()
    return 0


if __name__ == "__main__":
    sys.exit(main())
