"""G1a realism check (G1; QUEUE EFFICIENCY PLAN 4, the rehearsal bank's first step): do the simulator's practice
logs, as E3 reads them, look like real practice logs on the statistics an evaluator learns from? Spent corpora only.
Brief: a working copy's briefs/realism-check.md. Report only: world.py and estimator.py are imported, never
edited, and no constant is changed in them (the report-only arms below set module attributes for one run).

DATA (raw rows stay in a working copy; only aggregates are written, to realism/out/):
  bridge06   KDD Cup 2010 Bridge to Algebra 2006-07 (`kddcup2010-bridge06`; DataShop terms, research use, no
             redistribution). SPENT by flight 1. Flight 1's row cache (flight1/rows-main.npz, all 1,130 learners).
  algebraA   KDD Cup 2010 Algebra I 2006-07 half A (`kddcup2010-algebra0607`; same terms). Half A is SPENT.
             The re-flight's half-A run cache (reflight/algebra0607-A/cache/rows-main.npz). Half B is SEALED: this file
             refuses any path naming algebra0607-B, sealed, or assist2012, and never opens one.
  assist17   ASSISTments 2017 (`assist-longitudinal`; provider terms, research use, no redistribution). SPENT.
             Flight 2's flight-1-format cache (flight2/assist17/cache/rows-main.npz).
  Columns read from each cache: user_id, item_id, combo (the KC combination), ts (seconds), cfa (correct first
  attempt), hints, Q (item x KC). All cache rows are used (the rows the flight harness and E3 read).
SIMULATOR: world.py at its defaults (every switch at its constants.yaml default), N_LEARNERS set to the corpus's
  learner count (bridge06 1,130; algebraA 635; assist17 1,708: "corpus-shaped sizes", the learner counts of the
  rehearsal caches), SIM_DAYS = 180 school days (the first school year, the estimator recovery test's LAST_DAY),
  spent seeds 0, 1, 2 (holdout.yaml: 0-31 spent). The log is turned into E3's input by estimator.observe (composites
  kept; the order within a school day spread over 0.95 of the calendar day, as every E3 recovery run does), with
  estimator_recovery.build_cache's item metadata. skill = the component for a short item, K + hyperedge for a
  composite (the simulator's KC combination); hint = logged help code > 0; multi = the item has 2+ components.

THE FINGERPRINTS (defined 12 Nov 2026 before any real-log statistic was computed; computed by one function, `prep` +
`fingerprints`, on real and simulated tables alike). Within a (learner, skill) pair rows are taken in time order
(stable on the log order); opp = earlier rows of that learner on that skill; gap = seconds since the previous row on
the skill ("repeat" = a row with opp >= 1). A session is a maximal run of a learner's rows with every gap between
consecutive rows (any skill) <= 30 minutes.
   #  name                         estimand (unit)                                                   E3 component that reads it
   1  item_share_lt10              share of items present with < 10 rows (share of items)            stage 1/3 item calibration; the EB pool (MIN_AB 30)
   2  rows_share_items_lt30        share of rows on items with < 30 rows (share of rows)              the same (the G6 clipping statistic)
   3  learner_median_rows          median rows per learner (rows)                                      population prior / g, u_lk; filter length
   4  gap_share_lt1h               share of repeats with gap < 1 h (share of repeats)                  the filter's decay chain (fstep lazy decay)
   5  gap_share_1to7d              share of repeats with 1 d <= gap < 7 d (share)                      decay chain; gap term (step + dose)
   6  gap_share_ge7d               share of repeats with gap >= 7 d (share)                            decay chain; gap term dose at long gaps
   7  session_median_rows          median rows per session (rows; sessions pooled)                     gap term's day-return rows; decay
   8  sessions_per_learner_median  median sessions per learner (sessions)                              gap term; decay
   9  p_correct_opp0               P(correct | opp = 0) (probability)                                  mu_k and item b (first-encounter level)
  10  curve_rise                   P(correct | 5 <= opp <= 9) - P(correct | opp = 0) (probability)     beta log(1 + attempts) (learning slope)
  11  slip_after_run3              P(incorrect | the previous 3 rows on the skill were correct) (prob.) 4PL upper asymptote d (slip); clipping
  12  hint_share                   share of rows with hints > 0 / help code > 0 (share of rows)        the logged help code E3 reads
  13  multi_skill_share            share of rows on items with 2+ KCs/components (share of rows)       item_components (S); composite handling
  14  drop_1to7d                   P(correct | repeat, 1 d <= gap < 7 d, 1 <= opp <= 29)               gap term (step, dose): the session-start drop
                                   - P(correct | repeat, gap < 1 h, 1 <= opp <= 29) (probability; negative = a drop)
  15  drop_ge7d                    the same with gap >= 7 d (probability; negative = a drop)           gap term dose at long gaps; decay
Groups (for the prior's "worst miss" events): item frequency {1, 2}; gap structure {4, 5, 6}; session structure {7, 8};
volume {3}; learning curve {9, 10}; slip {11}; help {12}; task mix {13}; gap drop {14, 15}.

INTERVALS: per-learner bootstrap (B = 200, learners drawn with replacement as multinomial weights; every statistic is
recomputed from the weighted per-learner, per-session or per-item counts; item counts are summed over the drawn
learners). 95% percentile intervals.

THE COMPARISON RULE (pre-registered): for each fingerprint, the real range is [min over the three corpora of the
interval's lower end, max over them of the upper end]. The simulator's value for a corpus shape is the mean over seeds
0-2 (the seed range is reported). A fingerprint is INSIDE when the simulator's value for every one of the three corpus
shapes lies within the real range. A miss is signed: sim - upper end when above, sim - lower end when below (positive =
the simulator is higher than every corpus). The worst miss is the fingerprint with the largest normalised distance,
(g(sim) - g(edge)) / max(g(hi) - g(lo), w), over the three shapes, with g = logit (shares and probabilities, clipped to
[1e-4, 1 - 1e-4]; w = .25), log (counts; w = .25), identity (differences 10, 14, 15; w = .05); its sign is reported.
VERDICT (one of): REALISM READ (<k> of 15 fingerprints inside the real corpora's range on all three corpora; worst:
<name>) | REALISM READ EXCEPT (<what was not judged and why>) | STOPPED (<reason>). A fingerprint that is undefined on
a corpus or the simulator is "not judged" and turns the verdict into REALISM READ EXCEPT.

DETECTION FLOOR (step 3, run before the real logs are read): on the simulator's bridge06-shaped seed-0 log, plant
  D1 halve gaps: each learner's timestamps t -> t0 + (t - t0) / 2 (t0 the learner's first row). Predicted: gap_share_ge7d
     falls and gap_share_lt1h rises.
  D2 double item repetition: merge each component's items in pairs (item -> the pair's first id), on the default log and
     on the SPARSE_ITEMS arm's log (whose item frequencies are in a real-like range). Predicted: item_share_lt10 and
     rows_share_items_lt30 fall on the sparse log; on the default log they are already at 0, so D2 is expected to be
     INVISIBLE there (reported as such, not as a pass).
  A planted change is FLAGGED when the distorted value lies outside the undistorted log's 95% bootstrap interval in the
  predicted direction. A predicted fingerprint that is not flagged is reported as a floor failure for that fingerprint.

REPORT-ONLY ARMS (step 5, PLAYBOOK §1 one level down; no verdict reads them): `sparse` (SPARSE_ITEMS 1), `gapobs`
(GAP_DROP_OBS 1), at every shape and seed; `maths` (the default log restricted to the maths domain: the corpora are single
-subject tutors) and `packed` (the default log with each learner's rows on a school day placed in one sitting, 30 s
apart, starting at 16:00: estimator.observe's spread of a day's rows over 0.95 day is a harness mapping, not a world
mechanism) as post-hoc mappings of the default log.

AMENDMENT 1 (12 Nov 2026, about 18:50 UTC; before any real-log statistic is computed). The coordinator changed the
brief after the prior and the definitions above were committed: the check serves the E3 trials and the
rival benchmark, whose needs arrived as working copy/coord/e3-needs.md (E3 trial 4 worker) and coord/benchmark-needs.md
(benchmark plan 2 worker). Already run before this amendment (simulator only): the 27 simulator records of the arms
above and the floor (out/floor.json: D1 flagged on both, D2 flagged on the sparse log and invisible on the default log,
as predicted). Changes:
(1) Tags. Each fingerprint names the E3 components and the rival families that read it (TAGS below).
(2) Six fingerprints join the judged set (the verdict's n becomes 21; the original 15's count is reported beside it):
  16 same_day_share_of_returns  among repeats with gap >= 1 h, the share with gap < 12 h (share)      E3 gap term (LG2 51%)
  17 slip_rare_minus_frequent   P(incorrect | run3, item < 30 rows) - P(incorrect | run3, item >= 30) (item rows counted
                                on the whole table, fixed across the bootstrap; probability)          d3 / s30h1 / k30h1
  18 freq_difficulty_gradient   row-weighted OLS slope, over items with >= 5 rows, of logit((correct + .5) / (rows + 1))
                                on the row-weighted standardised log row count (logit per SD; positive = frequent items
                                easier; SPARSE_GRAD's quantity)                                        EB pool, item b, d3
  19 learner_kc_median_rows     median rows per (learner, skill) pair (rows)                           u_lk; PFA, BKT, Best-LR
  20 drop_next_after_return     P(correct | the next row on the skill after a return of gap >= 1 d, itself within 12 h)
                                - P(correct | repeat, gap < 1 h, 1 <= opp <= 29) (probability; about 0 = a transient
                                drop gone by the next answer)                                          gap term (transient?)
  21 learner_rows_p10           10th percentile of rows per learner (rows; the sparse-history end)     filter; data regimes
  Scales: 16 logit; 19, 21 log; 17, 18, 20 identity (w .05; 18 in logit units).
(3) Benchmark slices, report only. On fold 0 of the benchmark's own split (bench_score.split_fold(users, 0, 7100000),
  kt_check.folds), the TEST learners' rows by its strata: item-support-low / -high (< 30 / >= 30 rows of the item among
  the fold's FIT learners), cold-start (opp < 5), multi-skill, after-help (the learner's previous row had a hint),
  delayed-day (gap on the skill 1-7 d), delayed-week (>= 7 d), all: per stratum the share of test rows and P(correct),
  learner bootstrap. The real tables are the benchmark's admitted caches (bridge06 and half A md5s equal
  bench_admitted.yaml's); the benchmark reads no assist17 rows yet, so assist17 stays flight 2's cache.
(4) Worlds, report only, each judged by the same rule: the E3 trial worlds (e3_dfix3.WT) gapdrop_h5 (GAP_DROP 1,
  GAP_STEP .17, GAP_DOSE .2), lg1 (GAP_DROP 1), slopehet (SLOPE_HET 1), obs2pl (OBS_2PL 1, plain's OBS 1 twin), beside
  sparse (= sparseitems) and gapobs (= lg2), at every shape, seeds 0-2; e3size (plain at the E3 recovery size, N 4000,
  seeds 0-2, through estimator.observe as the trials read it); bench_sim (the benchmark's q3c structure:
  bench_simworld.structure's mapping copied here and checked equal to it on seed 0: short items only, n 300, 60 school
  days, 60 s per earlier answer that day; spent seeds 0-2, never its reserved 97-101; the benchmark plants its own
  outcomes, so only the structure fingerprints are read on it: BENCH_STRUCT).
Not covered, and why: E3's (c, d) by item format (the real caches carry no format column); whether non-practice answers
interleave on a component (tests and probes are not in any real log; the simulator's observe log holds practice only).

AMENDMENT 2 (12 Nov 2026, realism fix 1 worker; recorded before the fix-1 comparison, realism/fix1.py). The
per-learner bootstrap biased the statistics built on item counts: a learner drawn twice doubles the counts of every item
they saw, so an item's class (< 10, < 30 rows) moved with the draw and the interval could exclude the point value. Fix:
item classes are held at the point (whole-table) counts, and each statistic is resampled on the unit it is a share of.
  item_share_lt10            a share of ITEMS: the items are resampled (multinomial over the table's items, one draw per
                             replicate from the same generator), each item's class fixed at its whole-table count.
  rows_share_items_lt30      a share of ROWS: learners resampled as before; a row's class (its item has < 30 rows in the
                             whole table) is fixed, so the statistic is sum_l w_l rare_rows_l / sum_l w_l rows_l.
  freq_difficulty_gradient   learners resampled; each item's x (standardised log row count) uses its whole-table count,
                             while its accuracy and its regression weight use the drawn learners' rows (items with
                             >= 5 whole-table rows and >= 1 drawn row).
  slip_rare_minus_frequent   already used whole-table classes (Amendment 1); unchanged.
Point values are unchanged (w = 1 reproduces every statistic exactly; checked against real.json by --check-a2). Only
real CIs move; simulator point values (the means over seeds) do not. The amended real fingerprints are written to
out/real-v2.json; out/real.json and out/result.json stay as the G1a record.

    python3 realism.py --sim [--workers 2]    # simulator fingerprints, all shapes x seeds x arms -> scratch json
    python3 realism.py --floor                # the detection floor -> out/floor.json
    python3 realism.py --real                 # the three spent corpora -> out/real.json (after the prior is committed)
    python3 realism.py --report               # out/result.json, the table and the verdict string
Paths: shared/paths.scratch_root() ($LDA_SCRATCH_DIR, a working copy): SCR for simulator records, CACHES for
the three spent caches. One thread per process, nice 15.
"""
from __future__ import annotations

import argparse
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
import scipy.sparse as sp
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
OUT = HERE / "out"
sys.path.insert(0, str(layout.repo(WM)))
from shared.paths import scratch_root  # noqa: E402

SCRATCH_ROOT = scratch_root()
SCR = SCRATCH_ROOT / "realism"
CACHES = {"bridge06": SCRATCH_ROOT / "flight1",
          "algebraA": SCRATCH_ROOT / "reflight" / "algebra0607-A" / "cache",
          "assist17": SCRATCH_ROOT / "flight2" / "assist17" / "cache"}
SHAPES = {"bridge06": 1130, "algebraA": 635, "assist17": 1708}
SEEDS = (0, 1, 2)
SIM_DAYS = 180
B = 200
SESSION_GAP = 1800.0
H, D = 3600.0, 86400.0
FORBIDDEN = ("algebra0607-B", "sealed", "assist2012")
NAMES = ("item_share_lt10", "rows_share_items_lt30", "learner_median_rows", "gap_share_lt1h", "gap_share_1to7d",
         "gap_share_ge7d", "session_median_rows", "sessions_per_learner_median", "p_correct_opp0", "curve_rise",
         "slip_after_run3", "hint_share", "multi_skill_share", "drop_1to7d", "drop_ge7d")
SCALE = {n: "logit" for n in NAMES}
SCALE.update({"learner_median_rows": "log", "session_median_rows": "log", "sessions_per_learner_median": "log",
              "curve_rise": "id", "drop_1to7d": "id", "drop_ge7d": "id"})
GROUP = {"item_share_lt10": "item frequency", "rows_share_items_lt30": "item frequency",
         "learner_median_rows": "volume", "gap_share_lt1h": "gap structure", "gap_share_1to7d": "gap structure",
         "gap_share_ge7d": "gap structure", "session_median_rows": "session structure",
         "sessions_per_learner_median": "session structure", "p_correct_opp0": "learning curve",
         "curve_rise": "learning curve", "slip_after_run3": "slip", "hint_share": "help",
         "multi_skill_share": "task mix", "drop_1to7d": "gap drop", "drop_ge7d": "gap drop"}
ARMS = {"default": {}, "sparse": {"SPARSE_ITEMS": 1}, "gapobs": {"GAP_DROP_OBS": 1}}
# ---- Amendment 1
NAMES15 = NAMES
NAMES = NAMES15 + ("same_day_share_of_returns", "slip_rare_minus_frequent", "freq_difficulty_gradient",
                   "learner_kc_median_rows", "drop_next_after_return", "learner_rows_p10")
SCALE.update({"same_day_share_of_returns": "logit", "slip_rare_minus_frequent": "id", "freq_difficulty_gradient": "id",
              "learner_kc_median_rows": "log", "drop_next_after_return": "id", "learner_rows_p10": "log"})
GROUP.update({"same_day_share_of_returns": "gap structure", "slip_rare_minus_frequent": "slip",
              "freq_difficulty_gradient": "item frequency", "learner_kc_median_rows": "volume",
              "drop_next_after_return": "gap drop", "learner_rows_p10": "volume"})
TAGS = {  # (E3 components, rival families) that read each fingerprint (coord/e3-needs.md, coord/benchmark-needs.md)
    "item_share_lt10": ("stage 1-3 item calibration; EB pool (< 30 -> centre); d3/s30h1/k30h1 n_i",
                        "IRT, Best-LR, DKT, AKT, simpleKT, IEKT (item ids); item-support stratum"),
    "rows_share_items_lt30": ("EB pool; d3 threshold; G6 clipping", "item-support-low stratum; AKT/simpleKT/IEKT item embeddings"),
    "learner_median_rows": ("population prior (g, u_lk); filter length", "Best-LR total attempts; deep windows (200)"),
    "gap_share_lt1h": ("filter decay chain; gap term step (gap >= 1 h)", "HawkesKT, LPKT interval"),
    "gap_share_1to7d": ("gap term dose (knots 1-7 d)", "HawkesKT, LPKT; delayed-day stratum"),
    "gap_share_ge7d": ("gap term dose (7-365 d knots); decay", "HawkesKT, LPKT; delayed-week stratum"),
    "session_median_rows": ("gap term day returns", "HawkesKT, LPKT; deep windows"),
    "sessions_per_learner_median": ("gap term day returns; decay", "HawkesKT, LPKT"),
    "p_correct_opp0": ("mu_k, item b", "IRT, BKT P(L0), PFA intercepts; cold-start stratum"),
    "curve_rise": ("beta log(1 + attempts)", "PFA, Best-LR (success/failure counts), BKT P(T), DKT"),
    "slip_after_run3": ("4PL d (slip), clipping", "BKT P(S); IRT has no slip"),
    "hint_share": ("logged help code", "after-help stratum; U row sets"),
    "multi_skill_share": ("item_components S (composites)", "multi-skill stratum; PFA/Best-LR KC sums; kc_combination"),
    "drop_1to7d": ("gap term (step + dose)", "HawkesKT, LPKT; delayed-day stratum"),
    "drop_ge7d": ("gap term dose; decay", "HawkesKT, LPKT; delayed-week stratum"),
    "same_day_share_of_returns": ("gap term: returns under 12 h (LG2 51%)", "HawkesKT, LPKT"),
    "slip_rare_minus_frequent": ("d3 / s30h1 / k30h1; clipping on rare items", "item-support stratum (AKT Rasch b)"),
    "freq_difficulty_gradient": ("EB pool centre (frequent items set it); item b", "IRT, AKT item difficulty; item-support"),
    "learner_kc_median_rows": ("u_lk; beta", "PFA, BKT, Best-LR KC history"),
    "drop_next_after_return": ("gap term: is the drop transient (world: state unchanged)", "HawkesKT"),
    "learner_rows_p10": ("filter on short histories", "data regimes (2-25%, history cuts 20, 50)"),
}
BENCH_STRUCT = ("item_share_lt10", "rows_share_items_lt30", "learner_median_rows", "gap_share_lt1h", "gap_share_1to7d",
                "gap_share_ge7d", "session_median_rows", "sessions_per_learner_median", "multi_skill_share",
                "same_day_share_of_returns", "learner_kc_median_rows", "learner_rows_p10")
ARMS.update({"gapdrop_h5": {"GAP_DROP": 1, "GAP_STEP": 0.17, "GAP_DOSE": 0.2}, "lg1": {"GAP_DROP": 1},
             "slopehet": {"SLOPE_HET": 1}, "obs2pl": {"OBS_2PL": 1}})
AMEND1_ARMS = ("gapdrop_h5", "lg1", "slopehet", "obs2pl")
STRATA = ("all", "item-support-low", "item-support-high", "cold-start", "multi-skill", "after-help", "delayed-day",
          "delayed-week")
BENCH_SPLIT_SEED = 7100000


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def guard(p: Path) -> Path:
    s = str(p)
    if any(f in s for f in FORBIDDEN):
        raise SystemExit(f"REFUSED: {p.name}: a sealed or reserved path")
    return p


# ---------------------------------------------------------------- tables

def real_table(name: str) -> dict:
    d = guard(CACHES[name])
    z = np.load(guard(d / "rows-main.npz"))
    item = z["item_id"].astype(np.int64)
    nk = (z["Q"] > 0).sum(1)
    return {"l": z["user_id"].astype(np.int64), "i": item, "k": z["combo"].astype(np.int64),
            "t": z["ts"].astype(np.float64), "y": z["cfa"].astype(np.int8), "hint": z["hints"] > 0,
            "multi": nk[item] > 1, "domain": None}


def sim_table(seed: int, n: int, arm: str = "default", days: int = SIM_DAYS) -> dict:
    import world as W
    import estimator as E
    W.N_LEARNERS = n
    saved = {k_: getattr(W, k_) for k_ in ARMS[arm]}
    for k_, v_ in ARMS[arm].items():
        setattr(W, k_, v_)
    w = W.build(seed)
    for _ in range(days):
        W.school_day(w)
    n_short = W.K * W.ITEMS_PER_COMP
    item_comp = np.r_[np.arange(n_short) // W.ITEMS_PER_COMP, np.full(len(w.delta_item) - n_short, -1)]
    comp_items = {n_short + e * W.COMPOSITE_ITEMS + j: list(c) for e, (_, c) in enumerate(w.hyper)
                  for j in range(W.COMPOSITE_ITEMS)}
    item_mc = w.item_mc.copy()
    if W.SPARSE_ITEMS:
        tabs = W.logged_items(w)
        item_comp = tabs["item_comp"]
        comp_items = {i + tabs["shift"]: c for i, c in comp_items.items()}
        item_mc = tabs["item_mc"]
    lg = W.logs(w)
    item_comps = E.item_components(item_comp, comp_items)
    item_mc = item_mc & (item_comp >= 0)
    ob = E.observe(lg, item_comps, item_mc, lambda d_: int(W.calendar(d_)), composites=True)
    hyper_of = np.full(len(item_comp), -1, np.int64)
    for it in comp_items:
        hyper_of[it] = (it - (tabs["shift"] if W.SPARSE_ITEMS else 0) - n_short) // W.COMPOSITE_ITEMS
    multi = (ob.S >= 0).sum(1) > 1
    skill = np.where(multi, W.K + hyper_of[ob.i], ob.k)
    # observe() keeps every logged row here (each item has >= 1 component), so the log's domain/day align with ob
    assert len(ob.l) == len(lg["learner"])
    for k_, v_ in saved.items():
        setattr(W, k_, v_)
    return {"l": ob.l, "i": ob.i, "k": skill, "t": ob.t, "y": ob.y.astype(np.int8), "hint": ob.help > 0,
            "multi": multi, "domain": lg["domain"].astype(np.int8), "day": lg["day"].astype(np.int64),
            "cal": np.array([W.calendar(d_) for d_ in range(days + 1)]), "item_comp": item_comp}


def subset(T: dict, m) -> dict:
    return {k: (v[m] if isinstance(v, np.ndarray) and v.shape[:1] == T["l"].shape else v) for k, v in T.items()}


def packed(T: dict) -> dict:
    """Report-only mapping: each learner's rows on a school day in one sitting, 30 s apart, from 16:00."""
    o = np.lexsort((np.arange(len(T["l"])), T["day"], T["l"]))
    l, day = T["l"][o], T["day"][o]
    st = np.r_[True, (l[1:] != l[:-1]) | (day[1:] != day[:-1])]
    pos = np.arange(len(o)) - np.maximum.accumulate(np.where(st, np.arange(len(o)), 0))
    t = np.empty(len(o))
    t[o] = T["cal"][day] * D + 16 * H + 30.0 * pos
    U = dict(T)
    U["t"] = t
    return U


# ---------------------------------------------------------------- statistics

def prep(T: dict) -> dict:
    """Per-learner, per-session and per-item counts from which every fingerprint (and its bootstrap) is computed."""
    l, k, t, y = T["l"], T["k"], T["t"], T["y"].astype(np.int64)
    n = len(l)
    users, li = np.unique(l, return_inverse=True)
    L = len(users)
    # (learner, skill) order
    o = np.lexsort((np.arange(n), t, k, li))
    lo, ko, to, yo = li[o], k[o], t[o], y[o]
    st = np.r_[True, (lo[1:] != lo[:-1]) | (ko[1:] != ko[:-1])]
    pos = np.arange(n)
    opp = pos - np.maximum.accumulate(np.where(st, pos, 0))
    gap = np.r_[np.nan, np.diff(to)]
    gap[st] = np.nan
    run3 = np.zeros(n, bool)
    if n > 3:
        prev_ok = np.ones(n, bool)
        for j in (1, 2, 3):
            pj = np.r_[np.zeros(j, bool), yo[:-j] == 1]
            prev_ok &= pj
        run3 = prev_ok & (opp >= 3)
    rep = opp >= 1
    mid = rep & (opp <= 29)
    # Amendment 1: item support on the whole table (fixed), the next row after a day return
    items_all, ii_all = np.unique(T["i"], return_inverse=True)
    n_item = np.bincount(ii_all)
    rare_o = (n_item[ii_all] < 30)[o]
    rare_l = np.bincount(li, weights=(n_item[ii_all] < 30).astype(float), minlength=L)  # Amendment 2
    ret = rep & (gap >= D)
    nxt = np.zeros(n, bool)
    nxt[1:] = ret[:-1] & ~st[1:] & (gap[1:] < 12 * H)

    def per_l(mask, val=None):
        return np.bincount(lo[mask], weights=None if val is None else val[mask], minlength=L)

    cols = {
        "rep": per_l(rep), "lt1h": per_l(rep & (gap < H)), "d1to7": per_l(rep & (gap >= D) & (gap < 7 * D)),
        "ge7": per_l(rep & (gap >= 7 * D)),
        "o0": per_l(opp == 0), "o0y": per_l(opp == 0, yo), "o59": per_l((opp >= 5) & (opp <= 9)),
        "o59y": per_l((opp >= 5) & (opp <= 9), yo),
        "r3": per_l(run3), "r3n": per_l(run3, 1 - yo),
        "m_lt1h": per_l(mid & (gap < H)), "m_lt1hy": per_l(mid & (gap < H), yo),
        "m_d17": per_l(mid & (gap >= D) & (gap < 7 * D)), "m_d17y": per_l(mid & (gap >= D) & (gap < 7 * D), yo),
        "m_ge7": per_l(mid & (gap >= 7 * D)), "m_ge7y": per_l(mid & (gap >= 7 * D), yo),
    }
    cols.update({"ge1h": per_l(rep & (gap >= H)), "ge1h_lt12": per_l(rep & (gap >= H) & (gap < 12 * H)),
                 "r3_rare": per_l(run3 & rare_o), "r3n_rare": per_l(run3 & rare_o, 1 - yo),
                 "r3_freq": per_l(run3 & ~rare_o), "r3n_freq": per_l(run3 & ~rare_o, 1 - yo),
                 "nx": per_l(nxt), "nxy": per_l(nxt, yo)})
    pair_len = np.bincount(np.cumsum(st) - 1).astype(float)
    pair_l = lo[st]
    cols["rows"] = np.bincount(li, minlength=L).astype(float)
    cols["hint"] = np.bincount(li, weights=T["hint"].astype(float), minlength=L)
    cols["multi"] = np.bincount(li, weights=T["multi"].astype(float), minlength=L)
    # sessions, in (learner, time) order
    o2 = np.lexsort((np.arange(n), t, li))
    l2, t2 = li[o2], t[o2]
    new = np.r_[True, (l2[1:] != l2[:-1]) | (np.diff(t2) > SESSION_GAP)]
    sid = np.cumsum(new) - 1
    sess_len = np.bincount(sid).astype(float)
    sess_l = l2[new]
    cols["sessions"] = np.bincount(sess_l, minlength=L).astype(float)
    # items
    items, ii = np.unique(T["i"], return_inverse=True)
    C = sp.csr_matrix((np.ones(n), (li, ii)), shape=(L, len(items)))
    C.sum_duplicates()
    Cy = sp.csr_matrix((y.astype(float), (li, ii)), shape=(L, len(items)))
    Cy.sum_duplicates()
    cols["rare30"] = rare_l
    return {"L": L, "cols": cols, "sess_len": sess_len, "sess_l": sess_l, "C": C, "Cy": Cy,
            "pair_len": pair_len, "pair_l": pair_l, "n_item": np.asarray(C.sum(0)).ravel()}


def wquantile(v, w, q):
    m = w > 0
    v, w = v[m], w[m]
    if not len(v):
        return float("nan")
    o = np.argsort(v, kind="stable")
    c = np.cumsum(w[o])
    return float(v[o][np.searchsorted(c, q * c[-1])])


def freq_gradient(cnt, cy, n_fixed=None):
    """n_fixed (Amendment 2): the whole-table counts that set each item's x and its >= 5 class; None: the drawn counts."""
    if n_fixed is None:
        m = cnt >= 5
        xs = cnt
    else:
        m = (n_fixed >= 5) & (cnt > 0)
        xs = n_fixed
    if m.sum() < 10:
        return float("nan")
    n_, c_ = cnt[m], cy[m]
    x = np.log(xs[m])
    xm = np.average(x, weights=n_)
    sd = np.sqrt(np.average((x - xm) ** 2, weights=n_))
    if sd <= 0:
        return float("nan")
    x = (x - xm) / sd
    z = np.log((c_ + 0.5) / (n_ - c_ + 0.5))
    zm = np.average(z, weights=n_)
    return float(np.sum(n_ * x * (z - zm)) / np.sum(n_ * x * x))


def wmedian(v, w):
    m = w > 0
    v, w = v[m], w[m]
    if not len(v):
        return float("nan")
    o = np.argsort(v, kind="stable")
    c = np.cumsum(w[o])
    return float(v[o][np.searchsorted(c, 0.5 * c[-1])])


def _ratio(a, b):
    return float(a / b) if b > 0 else float("nan")


BOOT_A2 = True  # Amendment 2: item classes at the whole-table counts (False reproduces the G1a run's intervals)


def fp_values(P: dict, w: np.ndarray, wi: np.ndarray | None = None) -> dict:
    """w: learner weights; wi (Amendment 2): item weights for the item-unit share (None: every item once)."""
    c = {k: float(w @ v) for k, v in P["cols"].items()}
    cnt = np.asarray(P["C"].T @ w).ravel()
    seen = cnt > 0
    tot = cnt.sum()
    if BOOT_A2:
        nI = P["n_item"]
        wi_ = np.ones(len(nI)) if wi is None else wi
        item_share = _ratio(float(wi_ @ (nI < 10)), float(wi_.sum()))
        rows_lt30 = _ratio(c["rare30"], c["rows"])
        grad = freq_gradient(cnt, np.asarray(P["Cy"].T @ w).ravel(), nI)
    else:
        item_share = _ratio(((cnt < 10) & seen).sum(), seen.sum())
        rows_lt30 = _ratio(cnt[seen & (cnt < 30)].sum(), tot)
        grad = freq_gradient(cnt, np.asarray(P["Cy"].T @ w).ravel())
    return {
        "item_share_lt10": item_share,
        "rows_share_items_lt30": rows_lt30,
        "learner_median_rows": wmedian(P["cols"]["rows"], w),
        "gap_share_lt1h": _ratio(c["lt1h"], c["rep"]),
        "gap_share_1to7d": _ratio(c["d1to7"], c["rep"]),
        "gap_share_ge7d": _ratio(c["ge7"], c["rep"]),
        "session_median_rows": wmedian(P["sess_len"], w[P["sess_l"]]),
        "sessions_per_learner_median": wmedian(P["cols"]["sessions"], w),
        "p_correct_opp0": _ratio(c["o0y"], c["o0"]),
        "curve_rise": _ratio(c["o59y"], c["o59"]) - _ratio(c["o0y"], c["o0"]),
        "slip_after_run3": _ratio(c["r3n"], c["r3"]),
        "hint_share": _ratio(c["hint"], c["rows"]),
        "multi_skill_share": _ratio(c["multi"], c["rows"]),
        "drop_1to7d": _ratio(c["m_d17y"], c["m_d17"]) - _ratio(c["m_lt1hy"], c["m_lt1h"]),
        "drop_ge7d": _ratio(c["m_ge7y"], c["m_ge7"]) - _ratio(c["m_lt1hy"], c["m_lt1h"]),
        "same_day_share_of_returns": _ratio(c["ge1h_lt12"], c["ge1h"]),
        "slip_rare_minus_frequent": _ratio(c["r3n_rare"], c["r3_rare"]) - _ratio(c["r3n_freq"], c["r3_freq"]),
        "freq_difficulty_gradient": grad,
        "learner_kc_median_rows": wmedian(P["pair_len"], w[P["pair_l"]]),
        "drop_next_after_return": _ratio(c["nxy"], c["nx"]) - _ratio(c["m_lt1hy"], c["m_lt1h"]),
        "learner_rows_p10": wquantile(P["cols"]["rows"], w, 0.10),
    }


def fingerprints(T: dict, b: int = B, seed: int = 0) -> dict:
    P = prep(T)
    L = P["L"]
    point = fp_values(P, np.ones(L))
    rng = np.random.default_rng([seed, 4242])
    draws = {k: [] for k in NAMES}
    nI = P["C"].shape[1]
    for _ in range(b):
        w = rng.multinomial(L, np.full(L, 1 / L)).astype(float)
        wi = rng.multinomial(nI, np.full(nI, 1 / nI)).astype(float) if BOOT_A2 else None
        for k_, v_ in fp_values(P, w, wi).items():
            draws[k_].append(v_)
    out = {}
    for k_ in NAMES:
        a = np.asarray(draws[k_], float)
        a = a[np.isfinite(a)]
        ci = [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))] if len(a) >= 0.9 * b else [None, None]
        out[k_] = {"value": point[k_], "ci": ci}
    return {"fp": out, "rows": int(len(T["l"])), "learners": int(L), "items": int(P["C"].shape[1]),
            "support": {"repeats": int(P["cols"]["rep"].sum()), "run3": int(P["cols"]["r3"].sum()),
                        "m_lt1h": int(P["cols"]["m_lt1h"].sum()), "m_d17": int(P["cols"]["m_d17"].sum()),
                        "m_ge7": int(P["cols"]["m_ge7"].sum()), "sessions": int(len(P["sess_len"])),
                        "r3_rare": int(P["cols"]["r3_rare"].sum()), "nx": int(P["cols"]["nx"].sum()),
                        "ge1h": int(P["cols"]["ge1h"].sum())}}


# ---------------------------------------------------------------- Amendment 1: benchmark slices

def bench_split(users):
    for q in (layout.outside('state-estimator-benchmark/code'), layout.outside('kt-pipeline-check')):
        if str(layout.repo(WM) / q) not in sys.path:
            sys.path.insert(0, str(layout.repo(WM) / q))
    bench_score = layout.need("bench_score", "the state-estimator benchmark's scorer")
    return bench_score.split_fold(np.asarray(users), 0, BENCH_SPLIT_SEED)


def slice_table(T: dict, b: int = B, seed: int = 0) -> dict:
    """Fold 0's test rows by the benchmark's strata: share of test rows and P(correct), learner bootstrap."""
    sp_ = bench_split(np.unique(T["l"]))
    l, i, k, t, y = T["l"], T["i"], T["k"], T["t"], T["y"].astype(float)
    fit = np.isin(l, sp_["fit"])
    test = np.isin(l, sp_["test"])
    items, ii = np.unique(i, return_inverse=True)
    sup = np.bincount(ii[fit], minlength=len(items))[ii]
    n = len(l)
    o = np.lexsort((np.arange(n), t, k, l))
    st = np.r_[True, (l[o][1:] != l[o][:-1]) | (k[o][1:] != k[o][:-1])]
    pos = np.arange(n)
    opp, gap = np.empty(n), np.empty(n)
    opp[o] = pos - np.maximum.accumulate(np.where(st, pos, 0))
    g_ = np.r_[np.nan, np.diff(t[o])]
    g_[st] = np.nan
    gap[o] = g_
    o2 = np.lexsort((np.arange(n), t, l))
    prev_hint = np.zeros(n, bool)
    same = np.r_[False, l[o2][1:] == l[o2][:-1]]
    prev_hint[o2] = same & np.r_[False, T["hint"][o2][:-1]]
    masks = {"all": np.ones(n, bool), "item-support-low": sup < 30, "item-support-high": sup >= 30,
             "cold-start": opp < 5, "multi-skill": T["multi"], "after-help": prev_hint,
             "delayed-day": (gap >= D) & (gap < 7 * D), "delayed-week": gap >= 7 * D}
    users, li = np.unique(l[test], return_inverse=True)
    L = len(users)
    yt = y[test]
    num = {s_: np.bincount(li, weights=masks[s_][test].astype(float), minlength=L) for s_ in STRATA}
    cor = {s_: np.bincount(li, weights=(masks[s_][test] * yt), minlength=L) for s_ in STRATA}
    def vals(w):
        tot = w @ num["all"]
        return {s_: {"share": float(w @ num[s_] / tot), "p_correct": _ratio(w @ cor[s_], w @ num[s_])} for s_ in STRATA}
    point = vals(np.ones(L))
    rng = np.random.default_rng([seed, 4343])
    dr = [vals(rng.multinomial(L, np.full(L, 1 / L)).astype(float)) for _ in range(b)]
    out = {}
    for s_ in STRATA:
        out[s_] = {}
        for m_ in ("share", "p_correct"):
            a = np.array([d_[s_][m_] for d_ in dr], float)
            a = a[np.isfinite(a)]
            out[s_][m_] = {"value": point[s_][m_],
                           "ci": [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))] if len(a) else [None, None]}
    return {"strata": out, "test_learners": int(L), "test_rows": int(test.sum())}


def bench_sim_table(seed: int, n: int = 300, days: int = 60) -> dict:
    """bench_simworld.structure's mapping (short items only; t = calendar day + 60 s per earlier answer that day),
    copied, with the simulator's own answers kept for the record (the benchmark plants its own)."""
    import world as W
    saved = W.N_LEARNERS
    W.N_LEARNERS = n
    try:
        w = W.build(seed)
        for _ in range(days):
            W.school_day(w)
        lg = W.logs(w)
    finally:
        W.N_LEARNERS = saved
    keep = lg["comp"] >= 0
    user = lg["learner"][keep].astype(np.int64)
    item = lg["item"][keep].astype(np.int64)
    comp = lg["comp"][keep].astype(np.int64)
    day = lg["day"][keep].astype(np.int64)
    corr = lg["correct"][keep].astype(np.int8)
    hint = lg["help"][keep] > 0
    cal = np.array([W.calendar(int(d_)) for d_ in range(days + 1)])[day]
    o = np.lexsort((np.arange(len(user)), day, user))
    user, item, comp, day, corr, cal, hint = user[o], item[o], comp[o], day[o], corr[o], cal[o], hint[o]
    key = user * (int(day.max()) + 1) + day
    start = np.r_[0, np.flatnonzero(key[1:] != key[:-1]) + 1]
    within = np.arange(len(key)) - np.repeat(start, np.diff(np.r_[start, len(key)]))
    t = cal * D + within * 60.0
    return {"l": user, "i": item, "k": comp, "t": t, "y": corr, "hint": hint, "multi": np.zeros(len(user), bool)}


def bench_sim_check():
    """The copy above against bench_simworld.structure on seed 0 (users, items up to relabelling, components, times)."""
    q = layout.repo(WM) / layout.outside('state-estimator-benchmark/code')
    sys.path.insert(0, str(q))
    sys.path.insert(0, str(layout.repo(WM) / "shared"))
    bench_simworld = layout.need("bench_simworld", "the state-estimator benchmark's simulated world")
    tpl, _ = bench_simworld.structure(0, 300, 60)
    T = bench_sim_table(0)
    _, item = np.unique(T["i"], return_inverse=True)
    names = {a: getattr(tpl, a, None) for a in dir(tpl) if not a.startswith("_")}
    arrs = {a: np.asarray(v) for a, v in names.items() if isinstance(v, np.ndarray) and len(v) == len(T["l"])}
    found = {}
    for nm, ref in (("l", T["l"]), ("i", item), ("k", T["k"]), ("t", T["t"])):
        found[nm] = [a for a, v in arrs.items() if v.shape == ref.shape and np.array_equal(v.astype(float), ref.astype(float))]
    return {"rows": len(T["l"]), "template_arrays": sorted(arrs), "equal_to": found,
            "pass": all(found[x] for x in found)}


# ---------------------------------------------------------------- jobs

def sim_job(shape: str, seed: int, arm: str) -> dict:
    """Amendment 1: records in SCR/sim-a1 (the 21 fingerprints and the slices); the pre-amendment records in SCR/sim
    (15 fingerprints) are kept and not read by the report. arm 'e3size' runs plain at N 4000 (shape ignored), arm
    'bench_sim' the benchmark's q3c structure (n 300, 60 days)."""
    fp = SCR / "sim-a1" / f"{shape}-s{seed}-{arm}.json"
    if fp.exists():
        return json.loads(fp.read_text())
    os.nice(15)
    t0 = time.time()
    if arm == "bench_sim":
        T = bench_sim_table(seed)
        n_l, days = 300, 60
    elif arm == "e3size":
        T = sim_table(seed, 4000, "default")
        n_l, days = 4000, SIM_DAYS
    else:
        T = sim_table(seed, SHAPES[shape], arm)
        n_l, days = SHAPES[shape], SIM_DAYS
    rec = {"shape": shape, "seed": seed, "arm": arm, "n_learners": n_l, "days": days,
           "result": fingerprints(T, seed=seed), "slices": slice_table(T, seed=seed)}
    if arm == "default":
        rec["maths"] = fingerprints(subset(T, T["domain"] == 0), seed=seed)
        rec["packed"] = fingerprints(packed(T), seed=seed)
    rec["seconds"] = round(time.time() - t0)
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(json.dumps(rec, indent=1))
    log("sim", shape, seed, arm, rec["seconds"], "s")
    return rec


def sim_todo():
    todo = [(s, sd, a) for s in SHAPES for sd in SEEDS for a in ARMS]
    todo += [("e3", sd, "e3size") for sd in SEEDS] + [("bench", sd, "bench_sim") for sd in SEEDS]
    return todo


def run_sim(workers: int = 2):
    from concurrent.futures import ProcessPoolExecutor
    todo = sim_todo()
    with ProcessPoolExecutor(max_workers=min(2, workers)) as ex:
        list(ex.map(sim_job, *zip(*todo)))


def merge_pairs(T: dict) -> dict:
    """D2: each component's items merged in pairs (the logged id of a short item -> the pair's first id)."""
    U = dict(T)
    i = T["i"]
    short = T["item_comp"][i] >= 0
    U["i"] = np.where(short, i - (i % 2), i)
    return U


def halve_gaps(T: dict) -> dict:
    U = dict(T)
    users, li = np.unique(T["l"], return_inverse=True)
    t0 = np.full(len(users), np.inf)
    np.minimum.at(t0, li, T["t"])
    U["t"] = t0[li] + (T["t"] - t0[li]) / 2
    return U


def run_floor():
    os.nice(15)
    base = sim_table(0, SHAPES["bridge06"], "default")
    sparse = sim_table(0, SHAPES["bridge06"], "sparse")
    cases = {"base": fingerprints(base), "D1_halve_gaps": fingerprints(halve_gaps(base)),
             "D2_merge_default": fingerprints(merge_pairs(base)), "sparse_base": fingerprints(sparse),
             "D2_merge_sparse": fingerprints(merge_pairs(sparse))}
    pred = [("D1_halve_gaps", "base", "gap_share_ge7d", -1), ("D1_halve_gaps", "base", "gap_share_lt1h", +1),
            ("D2_merge_sparse", "sparse_base", "item_share_lt10", -1),
            ("D2_merge_sparse", "sparse_base", "rows_share_items_lt30", -1),
            ("D2_merge_default", "base", "item_share_lt10", -1),
            ("D2_merge_default", "base", "rows_share_items_lt30", -1)]
    checks = []
    for case, ref, name, sign in pred:
        v, r = cases[case]["fp"][name]["value"], cases[ref]["fp"][name]
        lo_, hi_ = r["ci"]
        flagged = bool(v < lo_) if sign < 0 else bool(v > hi_)
        checks.append({"plant": case, "against": ref, "fingerprint": name, "predicted_sign": sign,
                       "base": r["value"], "base_ci": r["ci"], "planted": v, "shift": v - r["value"],
                       "flagged": flagged})
    rec = {"rule": "realism.py docstring, DETECTION FLOOR", "sim": "bridge06 shape (1,130 learners), seed 0, 180 days",
           "checks": checks, "cases": cases, "code_sha256": code_sha(), "commit": commit(),
           "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(rec, indent=1))
    for c in checks:
        log(c["plant"], c["fingerprint"], f"{c['base']:.4f} -> {c['planted']:.4f}", "FLAGGED" if c["flagged"] else "not flagged")


def run_real(out_name: str = "real.json"):
    commits = {}
    for f in ("prior-realism-check.json", "prior-realism-check-amend1.json"):
        prior = WM / "out" / "ledger" / f
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--", str(prior)], cwd=WM, capture_output=True, text=True)
        if not prior.exists() or not r.stdout.strip():
            raise SystemExit(f"REFUSED: out/ledger/{f} is not committed (prior first)")
        commits[f] = r.stdout.strip()
    os.nice(15)
    rec = {"prior_commits": commits, "corpora": {}, "slices": {}, "cache_md5": {}}
    for name in CACHES:
        t0 = time.time()
        rec["cache_md5"][name] = hashlib.md5((CACHES[name] / "rows-main.npz").read_bytes()).hexdigest()
        T = real_table(name)
        rec["corpora"][name] = fingerprints(T)
        rec["slices"][name] = slice_table(T)
        del T
        log("real", name, round(time.time() - t0), "s")
    rec.update({"code_sha256": code_sha(), "commit": commit(),
                "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    rec["bootstrap"] = "amendment-2" if BOOT_A2 else "g1a"
    (OUT / out_name).write_text(json.dumps(rec, indent=1))


# ---------------------------------------------------------------- the rule

def g(x, scale):
    if scale == "logit":
        x = min(max(x, 1e-4), 1 - 1e-4)
        return float(np.log(x / (1 - x)))
    if scale == "log":
        return float(np.log(max(x, 1e-9)))
    return float(x)


def judge(real: dict, sim: dict, names=None) -> dict:
    """real: corpus -> fingerprints(); sim: shape -> list over seeds of fingerprints(). Returns the per-fingerprint
    table and the verdict string."""
    names = NAMES if names is None else names
    rows, not_judged = {}, []
    for n in names:
        cis = [real[c]["fp"][n]["ci"] for c in real]
        if any(x is None for ci in cis for x in ci):
            not_judged.append(n)
            continue
        lo, hi = min(ci[0] for ci in cis), max(ci[1] for ci in cis)
        width = max(g(hi, SCALE[n]) - g(lo, SCALE[n]), 0.05 if SCALE[n] == "id" else 0.25)
        per, inside_all, worst_nm = {}, True, 0.0
        for s, lst in sim.items():
            vals = [x["fp"][n]["value"] for x in lst]
            if not all(np.isfinite(vals)):
                per[s] = {"value": None}
                inside_all = None
                continue
            v = float(np.mean(vals))
            miss = v - hi if v > hi else (v - lo if v < lo else 0.0)
            edge = hi if v > hi else lo
            nm = (g(v, SCALE[n]) - g(edge, SCALE[n])) / width if miss else 0.0
            per[s] = {"value": v, "seed_range": [min(vals), max(vals)], "inside": miss == 0.0, "signed_miss": miss,
                      "normalised_miss": nm}
            if inside_all is not None:
                inside_all = inside_all and miss == 0.0
            if abs(nm) > abs(worst_nm):
                worst_nm = nm
        if inside_all is None:
            not_judged.append(n)
        rows[n] = {"group": GROUP[n], "tags": TAGS[n], "real_range": [lo, hi],
                   "real": {c: {"value": real[c]["fp"][n]["value"], "ci": real[c]["fp"][n]["ci"]} for c in real},
                   "sim": per, "inside": inside_all, "worst_normalised_miss": worst_nm}
    judged = [n for n in rows if rows[n]["inside"] is not None]
    k = sum(bool(rows[n]["inside"]) for n in judged)
    worst = max(judged, key=lambda n: abs(rows[n]["worst_normalised_miss"])) if judged else None
    if not judged:
        verdict = "STOPPED (no fingerprint could be judged)"
    elif not_judged:
        verdict = (f"REALISM READ EXCEPT ({', '.join(not_judged)} not judged: undefined on a corpus or the simulator; "
                   f"{k} of {len(judged)} judged fingerprints inside on all three corpora; worst: {worst})")
    else:
        verdict = f"REALISM READ ({k} of {len(names)} fingerprints inside the real corpora's range on all three corpora; worst: {worst})"
    k15 = sum(bool(rows[n]["inside"]) for n in judged if n in NAMES15)
    w15 = max([n for n in judged if n in NAMES15], key=lambda n: abs(rows[n]["worst_normalised_miss"]), default=None)
    return {"rows": rows, "k_inside": k, "n_judged": len(judged), "not_judged": not_judged, "worst": worst,
            "original15": {"k_inside": k15, "worst": w15, "worst_group": GROUP.get(w15)},
            "worst_group": GROUP.get(worst), "verdict": verdict}


def report():
    R = json.loads((OUT / "real.json").read_text())
    real = R["corpora"]
    arms = list(ARMS) + ["maths", "packed"]
    sims = {a: {s: [] for s in SHAPES} for a in arms}
    sims["e3size"] = {"e3": []}
    sims["bench_sim"] = {"bench": []}
    sl = {a: {} for a in list(sims)}
    for shape, sd, a in sim_todo():
        rec = json.loads((SCR / "sim-a1" / f"{shape}-s{sd}-{a}.json").read_text())
        sims[a][shape].append(rec["result"])
        sl[a].setdefault(shape, []).append(rec["slices"])
        if a == "default":
            sims["maths"][shape].append(rec["maths"])
            sims["packed"][shape].append(rec["packed"])
    one = lambda a: {s: v for s, v in sims[a].items()}  # noqa: E731
    res = {"primary": judge(real, sims["default"]),
           "report_only_arms": {a: judge(real, one(a), BENCH_STRUCT if a == "bench_sim" else None)
                                for a in sims if a != "default"},
           "slices": {"real": R["slices"],
                      "sim": {a: {s: {st: {m: float(np.mean([x["strata"][st][m]["value"] for x in v]))
                                           for m in ("share", "p_correct")} for st in STRATA}
                                  for s, v in sl[a].items()} for a in sl if sl[a]}},
           "sim_support": {s: [x["support"] | {"rows": x["rows"], "learners": x["learners"], "items": x["items"]}
                               for x in sims["default"][s]] for s in SHAPES},
           "real_support": {c: real[c]["support"] | {"rows": real[c]["rows"], "learners": real[c]["learners"],
                                                     "items": real[c]["items"]} for c in real},
           "cache_md5": R.get("cache_md5"), "prior_commits": R.get("prior_commits"),
           "code_sha256": code_sha(), "commit": commit(),
           "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    for a, j in res["report_only_arms"].items():
        j["reading"] = j.pop("verdict")
    (OUT / "result.json").write_text(json.dumps(res, indent=1))
    p = res["primary"]
    for n, r in p["rows"].items():
        sv = " ".join(f"{s}={r['sim'][s]['value']:.4g}" if r['sim'][s].get('value') is not None else f"{s}=NA"
                      for s in SHAPES)
        rv = " ".join(f"{c}={r['real'][c]['value']:.4g}[{r['real'][c]['ci'][0]:.4g},{r['real'][c]['ci'][1]:.4g}]"
                      for c in r["real"])
        print(f"{n:28s} {'IN ' if r['inside'] else 'OUT'} nm={r['worst_normalised_miss']:+.2f} | sim {sv} | real {rv}")
    for a, j in res["report_only_arms"].items():
        print(f"arm {a:10s} {j['k_inside']}/{j['n_judged']} worst {j['worst']} | 15: {j['original15']['k_inside']}")
    print("original 15:", p["original15"])
    print(p["verdict"])


def code_sha():
    return {f: hashlib.sha256((WM / f).read_bytes()).hexdigest() for f in ("realism/realism.py", "world.py", "estimator.py")}


def commit():
    r = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=WM, capture_output=True, text=True)
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sim", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--real", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--real-v2", action="store_true", help="Amendment 2: the real fingerprints -> out/real-v2.json")
    ap.add_argument("--check-a2", action="store_true", help="Amendment 2: point values equal real.json's (one corpus)")
    ap.add_argument("--bench-check", action="store_true", help="bench_sim_table against bench_simworld.structure")
    ap.add_argument("--smoke", action="store_true", help="a small simulated table through every statistic")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    if a.smoke:
        T = sim_table(0, 200, "default", days=30)
        for k_, v_ in fingerprints(T, b=20)["fp"].items():
            print(k_, v_)
        print(fingerprints(packed(T), b=5)["fp"]["session_median_rows"])
    if a.bench_check:
        r = bench_sim_check()
        print(json.dumps(r))
        if not r["pass"]:
            raise SystemExit("bench_sim mapping differs from bench_simworld.structure")
    if a.sim:
        run_sim(a.workers)
    if a.floor:
        run_floor()
    if a.real:
        global BOOT_A2
        BOOT_A2 = False  # the G1a record's file keeps the G1a bootstrap
        run_real()
    if a.real_v2:
        run_real("real-v2.json")
    if a.check_a2:
        old_ = json.loads((OUT / "real.json").read_text())["corpora"]["algebraA"]["fp"]
        new_ = fingerprints(real_table("algebraA"), b=2)["fp"]
        bad = [k_ for k_ in NAMES if not (old_[k_]["value"] == new_[k_]["value"]
                                          or (np.isnan(old_[k_]["value"]) and np.isnan(new_[k_]["value"])))]
        print("Amendment 2 point values equal real.json on algebraA:", not bad, bad)
        if bad:
            raise SystemExit(1)
    if a.report:
        report()


if __name__ == "__main__":
    main()
