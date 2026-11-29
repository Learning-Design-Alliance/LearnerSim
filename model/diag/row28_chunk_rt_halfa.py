"""
Fix-queue row 28, T-CHUNK-RT (decision, David, 21 Nov 2026 Denver: "register T-CHUNK-RT's ratio now, read
later"). THE PRE-REGISTRATION of T-CHUNK-RT's ratio on KDD Cup Algebra I 2006-07 half A. Written and committed ALONE,
before any ratio is computed: no corpus was fetched, opened or read to write it, and nothing that computes a
response-time ratio was run, on data or on the simulator. The read is refused (exit 3) until the conditions below hold.
Disclosure: before the commit, `gate` was run (it refuses), the floor's shape was tuned on the committed counts only
(the 233/646 knot and rho .8 below, to meet the shape check), and one smoke call of `floor` (1 replicate, B 250,
output to the working copy, stdout suppressed) checked that the code runs; its verdict and numbers were not looked at.

BASE: a data study. The ratio is read on the corpus only; no world is built here. The simulator side it is compared
with is a readout on the release base, which this script imports (release_base.REL): the read refuses until REL itself
carries row 401's switches, and a fresh simulator readout is accepted only if release_base.assert_settings passes on
its recorded settings.

WHAT IS ALREADY KNOWN (all committed before this file):
  - Simulator (diag/out/row28-35/row35-report.json, 20 Nov; spent seeds; development evidence): T-CHUNK-RT =
    1.487 (SE .013, seeds 0-5) on the then release base (Vbc with G9_R102; OCC_SD 0, which REL now sets to .32); with
    no_chunks 1.607 (seeds 0-2; paired +.105 +/- .002: SEES), with no_item_memory 1.521 (paired +.020 +/- .001).
    world.py's RT constants (RT_BASE, RT_PER_ELEM, RT_CHUNK, RT_SPEED, RT_SD) and E_INNER are judgement values: the
    level of the simulator's ratio is set by unfitted constants, so a band rules nothing out until they are pinned.
  - bridge06: UNANSWERABLE (160 learners against the rule of 200; chunk-bridge06.json).
  - Half A, structure only (diag/row28_chunk_halfa.py, pre-registered alone in an earlier commit;
    chunk-algebra0607-halfA-count.json): POSITIVITY PASS, 413 learners with >= 10 clean composite and >= 10 clean single
    steps; 646 learners with any clean step; 660,470 clean steps, 11,176 of them composite; KC(Default), the file's only
    KC model; multi-KC 2.3% of KC-tagged steps (1.7% of clean); durations 94.7% whole seconds, 5.3% carry milliseconds.
    No duration value, median or ratio of half A has been computed by anyone (its count fed chunk_rt an indicator).

READ CONDITIONS (both must hold; checked mechanically by `gate`, and again by `read` before the corpus is opened).
  (a) AN RT-SCALE TARGET PINS E_INNER. No target holds response time on a real time scale today, so the simulator's
      ratio is a ratio of unfitted constants. Checked in the registries, never by hand:
        constants.yaml's entry E_INNER has role `fitted` and a non-empty fit.target_rows; and at least one of those
        rows is a targets.yaml entry (key) that is not T-CHUNK-RT itself (no "CHUNK" in its key), is not provisional
        (provisional: false), and lists E_INNER under fitted_by.
      Today E_INNER is `judgement` with no fit block: REFUSED. Neither constants.yaml nor targets.yaml is edited here
      (both pinned). If the main session pins the RT scale another way (say RT_PER_ELEM fitted and E_INNER sourced), this
      test does not move by itself: an amendment, committed before the read, names the new test.
  (b) ROW 401 (TIME WITHIN A DAY) HAS LANDED. Read in mechanisms.yaml, mechanism memory-forgetting, planned change
      `within-day-time` (row 401): its status is `adopted`, every one of its `requires` pieces is at its kind's done
      status (mechanisms_registry.PLAN_DONE: built / adopted / read / disclosed), AND every switch it lists (today
      WD_CLOCK, WD_SHORT, WD_SLEEP) is in release_base.REL with a non-zero value, so the simulator readout compared with
      the data is taken with time within a day on. Today the change is `open` (clock built; short trace, sleep,
      short-lag sources, refused combinations, wait op and same-day limit open) and REL has none of the switches:
      REFUSED. mechanisms_registry.py --check already refuses `adopted` while a piece is open; this reads the same record.
  (c) THE FLOOR BELOW HAS PASSED on this exact file: out/row28-35/chunk-halfA-floor.json has verdict "T-CHUNK-RT FLOOR
      (synthetic, half-A shape): PASS" and records this file's sha256. Any edit to this file after the floor ran
      (an amendment) needs the floor re-run.
  (d) $KDD_ALGEBRA0607 points at the file (data/data-sources.json, kddcup2010-algebra0607), checked last.
  Refusal: exit 3 with "T-CHUNK-RT READ REFUSED: " and every failing condition named.

CORPUS (licence: data/data-sources.json, entry kddcup2010-algebra0607, read there only; raw file in the session
working copy, only the aggregate JSON is committed). HALF A ONLY, spent by the re-flight (holdout.yaml). Half B
is never touched: loaded exactly as diag/row28_chunk_halfa.py does (its HEADER, FIELDS, A_LEARNERS, A_ROWS imported;
reflight_split rule v1): pass 1 sees learner ids only and keeps half A's; pass 2's awk drops every other learner's row
before Python parses anything. Asserts 1,071,313 rows, 647 learners, the parsed set equal to the kept set.
Fields: Anon Student Id, Step Duration (sec), Correct First Attempt, Hints, KC(Default).

THE STATISTIC (fixed now).
  Rows: steps with a KC(Default) tag (KC count = number of "~~" + 1 when non-empty; untagged steps dropped). Clean =
  Correct First Attempt == 1 and Hints == 0, with Step Duration finite and > 0 (row28_data.chunk_rt's mask, unchanged).
  Composite = >= 2 KCs, single = exactly 1. Under KC(Default) "composite" means a step the tutor's default model tags
  with two or more KCs; it is not the SubSkills model bridge06 used, and it is not the simulator's hyperedge item. That
  is a declared mismatch, not converted (below).
  TIES (durations are whole seconds in 94.7% of rows, so a plain median is an integer or half-integer and a ratio of
  two such medians jumps between a few values; a bootstrap of it is lumpy). Rule, jitter-free and deterministic:
    1. harmonise the grain: s = floor(d + 0.5), whole seconds, for every clean row (the 5.3% with milliseconds too);
    2. the median of a set of whole-second values is the INTERPOLATED (grouped) median: whole second k stands for the
       interval [k - .5, k + .5) ([0, .5) for k = 0); with N values and F below the median's bin m holding f,
       median = lower(m) + (N/2 - F) / f x width(m). This estimates the median of the continuous duration when values
       spread evenly within a second. Why centred bins: a KDD step duration is the difference of two whole-second
       stamps (Step Start Time, Step End Time), so a true duration t is recorded as k with an error spread
       symmetrically over (-1, 1) around k (stated from the KDD format, not checked on half A, which is unread).
    Values of 600 s and above are counted in one top bin; the read asserts that no median lies there.
  T-CHUNK-RT (PRIMARY, pooled; O3/S11's form, the form the simulator reads): interpolated median of clean composite
    durations over interpolated median of clean single durations, all clean rows of all learners pooled.
  T-CHUNK-RT PER-LEARNER (SECONDARY): for each learner with >= 10 clean composite AND >= 10 clean single steps (the
    qualifying rule; chunk_rt's), the ratio of that learner's two interpolated medians; the statistic is their median
    (np.median) over qualifying learners. The read refuses unless exactly 413 learners qualify, 646 have a clean step,
    and the clean and clean-composite step counts equal the committed count (660,470 and 11,176): "T-CHUNK-RT HALF A:
    COUNT MISMATCH: NOT READ", exit 4. row28_data.chunk_rt (imported) is also run on the raw durations, and its rows,
    composite rows and learners_10_each must equal this script's, else exit 4.
  INTERVAL: a bootstrap over learners, B = 2000, numpy default_rng([2816, 0]) for the pooled statistic (resampling the
    646 learners with any clean step: multinomial counts over learners, their whole-second histograms summed) and
    default_rng([2816, 1]) for the per-learner one (resampling the 413 qualifying learners' ratios). 95% percentile
    interval (np.quantile at .025 and .975, default method). Learners are the unit: composite steps cluster in learners.

SENSITIVITIES (reported, never verdict-bearing): S1 bins [k, k + 1) with s = floor(d) (truncated-stamp convention);
  S2 row28_data.chunk_rt as written (np.median on raw durations, no tie rule: its pooled and per-learner values);
  S3 the primary on whole-second rows only (the 5.3% millisecond rows dropped); S4 concentration: the share of clean
  composite steps from the top 10% of learners by that count, and the primary with those learners left out.
  The low multi-KC share (1.7% of clean steps) costs precision and concentrates composite steps in fewer learners and
  problems; the interval is over learners for that reason, S4 shows how much a few learners carry, and a step-type
  breakdown (Problem Name / Step Name) is not read: those fields are outside this registration.

VERDICT STRINGS (fixed now; x, lo, hi to 3 decimals, each rounded once from the unrounded value):
  "T-CHUNK-RT = <x> [<lo>, <hi>] (algebra0607 half A)"                                       the primary
  "T-CHUNK-RT PER-LEARNER = <x> [<lo>, <hi>] (algebra0607 half A, <n> learners)"
  Comparisons, for each simulator value v (base; base + no_chunks; base + no_item_memory), against [lo, hi]:
    "SIM <config> <v>: IN the data interval"
    "SIM <config> <v>: OUT, BELOW the data interval by <lo - v>"   |   "... OUT, ABOVE the data interval by <v - hi>"
  For each switch sw in (no_chunks, no_item_memory), with delta = v_sw - v_base and gap = x - v_base:
    "<sw> MOVES THE SIMULATOR TOWARD THE DATA (<delta>; data minus base <gap>)"  when delta and gap have the same sign
    "<sw> MOVES THE SIMULATOR AWAY FROM THE DATA (<delta>; data minus base <gap>)" when they differ (the SIGNED values
      are compared: never abs())
    "THE BAND SEPARATES <sw> FROM THE BASE" when exactly one of v_base, v_sw is IN, or they are OUT on opposite sides;
    else "THE BAND DOES NOT SEPARATE <sw> FROM THE BASE (both IN)" | "(both OUT, BELOW)" | "(both OUT, ABOVE)".
  These comparisons are written twice:
    - against the RECORDED 20 Nov readout (base 1.48697, no_chunks 1.60705, no_item_memory 1.52119; constants
      below), prefixed "RECORDED 20 NOV READOUT (pre-clock base, OCC_SD 0, RT constants unfitted; report only): ".
      This is what the data says about the simulator's 1.487 and each switch as they stood when this was registered;
      it decides nothing, because that base predates conditions (a) and (b).
    - against a FRESH readout given with --sim <json> (the verdict-bearing comparison), prefixed "CURRENT BASE: ".
      The JSON must hold {"settings": {...}, "values": {"base", "no_chunks", "no_item_memory"}, "statistic": ...}:
      settings must pass release_base.assert_settings (so it is the base condition (b) checked), and the statistic
      must be row28_data.chunk_rt's pooled form on the simulator's continuous RT (row35_sim.lab_readout's T-CHUNK-RT:
      composite = hyperedge item, single = maths short item, clean = no help and not a guess). Continuous RTs have
      no ties, so its plain median and the data's interpolated median estimate the same quantity. Without --sim the
      read writes "CURRENT BASE: SIM COMPARISON NOT YET READ" and the band is not proposed for use.
  What the comparisons mean: a value IN is consistent with the data at the half-A level; OUT says which way the
  simulator misses. A switch the band SEPARATES from the base is one the target can rule in or out once the target is
  admitted; MOVES TOWARD / AWAY says whether switching it off would bring the simulator closer. The level depends on
  the RT constants, which is why (a) is a read condition, not a caveat.

HOW THE DATA BECOMES A BAND (proposed, never applied here; targets.yaml and targets.py are pinned):
  key T_CHUNK_RT_halfA, band [lo, hi] of the PRIMARY interval rounded outward to 3 decimals, no further widening; type
  constant; role diagnostic; provisional true; NOT blind (the drafter has read the simulator's values: 1.487 and the
  switches above). Declared mismatches (handling: declared, none converted): (1) composite = KC(Default) multi-KC tutor
  step vs the simulator's hyperedge item; (2) clean = correct first attempt and no hint vs no help and not a guess;
  (3) whole-second grain, handled by the interpolated median; (4) population: Algebra I, 2006-07, Cognitive Tutor
  classrooms, against the simulator's ages; (5) composite share 1.7% of clean steps vs about 53% of the simulator's
  clean rows. Whether it becomes a fit band (role tuned) or stays diagnostic is David's decision; the read only
  writes the proposal into its output as `band_proposal`.

DETECTION FLOOR (`floor`; SYNTHETIC ONLY, reads no corpus; may run before the read, after this file is committed).
  Shape (from the committed count only): 646 learners. Clean composite steps per learner from a piecewise-linear
  quantile function through (0, 0), (.10, 0), (.25, 3.25), (233/646, 9.5), (.50, 15), (.75, 25), (.90, 37), (1, CMAX)
  (the committed quantiles, plus the knot that puts exactly 413 learners at >= 10 composite, as counted), evaluated at
  (i + .5)/646, CMAX set by bisection so the total is 11,176; clean single steps per learner lognormal quantiles with
  sigma 1.676 and median 246.8 (solved for a mean of 1,005.1 = 649,294 / 646 and 628 of 646 learners at >= 10);
  composite and single counts paired by a Gaussian copula, rho .8, rng 2817. Shape check (else "T-CHUNK-RT FLOOR:
  SHAPE MISMATCH", exit 5): total composite within 2% of 11,176; total single within 5% of 649,294; learners with >= 10
  of each within 413 +/- 15; composite share of clean steps .0169 +/- .001.
  Durations: per learner a_l ~ N(0, .35) (log scale), per row log t = log(M) + a_l + e, e ~ N(0, .75), composite rows
  add log(R). Recorded as KDD would: a start offset u ~ U(0, 1), observed = floor(u + t) - floor(u) whole seconds, and
  in 5.3% of rows (chosen at random) observed = t rounded to the millisecond instead; rows observed as 0 are dropped
  by the instrument's own d > 0 mask, as in the data.
  Worlds: R in {1.00 (the inert control), 0.80, 1.25, 1.50} by M in {4 s, 10 s} (4 s is where ties bite hardest);
  20 replicates each, rng default_rng([2818, world, rep]); B = 2000 as registered (the same code path as the read).
  Known answer per world: the ratio of plain medians of the CONTINUOUS t (all rows, before recording and the 0 mask),
  pooled over the world's 20 replicates.
  FLOOR PASS when, for every world:
    F1 bias: the mean of the 20 primary estimates is within 5% (relative) of the known answer;
    F2 coverage: the known answer lies in the primary interval in >= 17 of 20 replicates;
    F3 DIRECTION: for R != 1, the point estimate is on the known side of 1 (sign(x - 1) == sign(R - 1)) in 20 of 20,
       and the interval excludes 1 on that side (lo > 1 for R > 1, hi < 1 for R < 1) in >= 19 of 20;
    F4 inert control (R = 1): the interval contains 1 in >= 17 of 20, and no more than 1 of 20 excludes it on either
       side; the mean estimate is within .03 of 1;
    F5 ordering: in every replicate pair (same M, same rep), the R = 1.50 estimate exceeds the R = 1.25 estimate,
       which exceeds R = 1.00's, which exceeds R = 0.80's;
    F6 per-learner, direction only: sign(x_pl - 1) == sign(R - 1) in >= 19 of 20 for R != 1, and the R = 1 interval
       contains 1 in >= 17 of 20.
  Reported, never decisive: the plain-median (chunk_rt) estimate's bias in each world, which is what the tie rule is
  for. Verdicts: "T-CHUNK-RT FLOOR (synthetic, half-A shape): PASS" | "T-CHUNK-RT FLOOR (synthetic, half-A shape):
  FAIL (<failed checks>)". A FAIL refuses the read (condition (c)); the remedy is an amendment, committed before any
  read, never a re-run with other seeds.

AMENDMENT 1 (David, 21 Nov 2026 Denver; committed before the floor was re-run). The registered floor (commit
run) read "T-CHUNK-RT FLOOR (synthetic, half-A shape): FAIL (F2 M4_R1.50)": coverage 16 of 20,
every other check passed. 20 replicates are too few to test a 95% interval (16 of 20 is about a 2% event at true 95%
coverage). Amended: FL_REPS = 200 per world, the same seed rule (default_rng([2818, world, rep])), so the registered 20
are replicates 0-19 of the 200; known answer pooled over the world's 200. Every count becomes the registered fraction
of the replicates (17/20 -> 85%, 19/20 -> 95%, 20/20 -> all, "no more than 1 of 20" -> at most 5%), except F2,
which becomes coverage >= 90% (stricter than 85%). F1, F3, F5, the estimator, B and the worlds are unchanged. The
registered verdict is reported beside the amended one (out key "registered_verdict").

AMENDMENT 2 (David, 21 Nov 2026 Denver; committed before the floor is re-run). Under Amendment 1 the floor read
"T-CHUNK-RT FLOOR (synthetic, half-A shape): FAIL (F2 M10_R1.00, F4 M10_R1.00)" (run): the pooled percentile
interval covered the known answer in 179-188 of 200 replicates in every world, against 95% nominal; bias within 1.3%,
direction and ordering right everywhere; at M 4 s, R 1.50 the misses fell 18 on one side and 1 on the other. Two causes
are plausible and each has its own remedy: too little variance (the learner bootstrap ignores step-level sampling;
clean single steps per learner are heavy-tailed, so a few learners carry much of the pooled histogram) and skew. So the
POOLED interval is computed four ways in every replicate and in the read, from the same learner draws:
  percentile     as registered (the learner multinomial from default_rng([2816, 0]), unchanged draw for draw);
  two_stage      learners as above, then steps within learners: each learner-by-second cell count h becomes
                 Poisson(w x h), w the learner's bootstrap multiplicity (the Poisson bootstrap at step level; a sum of w
                 independent Poisson(h) draws is Poisson(w x h), so the summed histograms are Poisson(W @ H)), drawn
                 from default_rng([2816, 2]);
  bca            the percentile bootstrap's draws with BCa endpoints: bias correction z0 = Phi^-1 of the share of draws
                 below the estimate (ties counted half), acceleration from the leave-one-learner-out jackknife over the
                 learners with any clean step;
  two_stage_bca  the two_stage draws with the same BCa correction (z0 from the two_stage draws, the same jackknife).
The floor evaluates F2, F3's interval part and F4's interval parts for each method (F1, F3's point part, F4's mean,
F5 and F6 do not depend on the method), and selects by this rule, fixed now: two_stage if the floor passes with it;
else bca if it passes; else two_stage_bca if it passes. The floor's verdict string is FLOOR_PASS when a method is
selected, with out key "interval_method" naming it; the read uses that method's interval for the primary verdict, the
comparisons and the band proposal, and reports the other three as sensitivity S5. Thresholds are Amendment 1's
(coverage >= 90%), not loosened. If no method passes, the verdict lists each method's failures and the floor records
"T-CHUNK-RT: INSTRUMENT CANNOT REACH NOMINAL COVERAGE AT THIS SIZE": the read stays refused and T-CHUNK-RT is reported
that way, not read as a test (David). The per-learner interval is unchanged (F6 passed under Amendment 1).
The registered and Amendment 1 verdicts are reported beside this one (out keys "registered_verdict",
"amendment1_verdict"; the percentile method's own result is recomputed in this run).
Disclosure: before the commit, one smoke call of stats() on one synthetic replicate from a world index outside the
floor's (99; R 1.25, M 4 s) checked that the four intervals are computed and finite (0.5 s a replicate); the intervals
were not looked at, and no floor world was run.

    python3 diag/row28_chunk_rt_halfa.py gate                    # conditions only; no corpus, no ratio
    python3 diag/row28_chunk_rt_halfa.py floor                   # synthetic only
    KDD_ALGEBRA0607=... python3 diag/row28_chunk_rt_halfa.py read [--sim <json>]
Outputs: diag/out/row28-35/chunk-halfA-floor.json, chunk-algebra0607-halfA-read.json. Two cores at most, nice 10.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
sys.path.insert(0, str(HERE))
import release_base as RB  # noqa: E402
from mechanisms_registry import PLAN_DONE  # noqa: E402

OUT = HERE / "out" / "row28-35"
FLOOR_FILE = OUT / "chunk-halfA-floor.json"
READ_FILE = OUT / "chunk-algebra0607-halfA-read.json"

B, BOOT_SEED, MIN_EACH, TOP = 2000, 2816, 10, 600
COUNT = {"learners_10_each": 413, "learners_any_clean": 646, "clean": 660_470, "clean_composite": 11_176}
RECORDED = {"base": 1.4869705254385985, "no_chunks": 1.6070526759569115, "no_item_memory": 1.5211872494025018}
SWITCHES = ("no_chunks", "no_item_memory")
FLOOR_PASS = "T-CHUNK-RT FLOOR (synthetic, half-A shape): PASS"


def script_sha():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


# ------------------------------------------------------------------------------------------------ the read conditions
def cond_rt_scale():
    C = yaml.safe_load((WM / "constants.yaml").read_text())
    C = C if isinstance(C, list) else C.get("entries", [])
    e = next((c for c in C if isinstance(c, dict) and c.get("name") == "E_INNER"), None)
    if e is None:
        return False, "constants.yaml has no E_INNER entry"
    rows = ((e.get("fit") or {}).get("target_rows")) or []
    if e.get("role") != "fitted" or not rows:
        return False, f"E_INNER is {e.get('role')!r} with fit.target_rows {rows!r} (needs role fitted on an RT-scale row)"
    T = {t["key"]: t for t in __import__("targets_files").load(WM)["entries"]}
    ok = [k for k in rows if k in T and "CHUNK" not in k.upper() and T[k].get("provisional") is False
          and any((f or {}).get("constant") == "E_INNER" for f in (T[k].get("fitted_by") or []))]
    if not ok:
        return False, f"none of E_INNER's target rows {rows!r} is a non-provisional, non-CHUNK targets.yaml row fitting it"
    return True, f"E_INNER fitted on {ok}"


def cond_row401():
    M = yaml.safe_load((WM / "mechanisms.yaml").read_text())["mechanisms"]
    ch = next((c for m in M if m["id"] == "memory-forgetting" for c in (m.get("planned_changes") or [])
               if c.get("id") == "within-day-time"), None)
    if ch is None:
        return False, "mechanisms.yaml has no memory-forgetting/within-day-time planned change"
    why = []
    if ch.get("status") != "adopted":
        why.append(f"within-day-time status is {ch.get('status')!r}, not 'adopted'")
    op = [r["id"] for r in ch.get("requires") or [] if r.get("status") != PLAN_DONE.get(r.get("kind"))]
    if op:
        why.append(f"open pieces: {', '.join(op)}")
    sw = ch.get("switches") or []
    off = [s for s in sw if not RB.REL.get(s)]
    if not sw or off:
        why.append(f"release_base.REL lacks {off or 'the switches'} (the simulator side would be read without the clock)")
    return (not why), ("; ".join(why) or f"row 401 adopted; REL carries {sw}")


def cond_floor():
    if not FLOOR_FILE.exists():
        return False, f"{FLOOR_FILE.name} does not exist (run `floor`)"
    f = json.loads(FLOOR_FILE.read_text())
    if f.get("verdict") != FLOOR_PASS:
        return False, f"floor verdict is {f.get('verdict')!r}"
    if f.get("script_sha256") != script_sha():
        return False, "the floor ran on a different version of this file (re-run it after an amendment)"
    if f.get("interval_method") not in METHODS:
        return False, f"the floor selected no interval method ({f.get('interval_method')!r})"
    return True, f"floor PASS on this file, interval {f['interval_method']}"


def gate(need_env=False):
    res = {"(a) RT-scale target": cond_rt_scale(), "(b) row 401 landed": cond_row401(), "(c) floor": cond_floor()}
    if need_env:
        p = os.environ.get("KDD_ALGEBRA0607")
        res["(d) corpus"] = (bool(p) and Path(p).exists(), f"KDD_ALGEBRA0607={'set' if p else 'unset'}")
    return res


def refuse_unless(res):
    bad = [f"{k}: {v[1]}" for k, v in res.items() if not v[0]]
    if bad:
        print("T-CHUNK-RT READ REFUSED: " + " | ".join(bad), file=sys.stderr)
        sys.exit(3)


# ------------------------------------------------------------------------------------------------ the statistic
def whole(d, edge=0.5):
    """Harmonise to whole seconds: floor(d + .5) for centred bins (edge .5), floor(d) for [k, k+1) bins (edge 0)."""
    return np.minimum(np.floor(d + edge), TOP).astype(np.int64)


def imed(H, edge=0.5):
    """Interpolated median of whole-second histograms H (..., TOP + 1); bin k is [k - edge, k + 1 - edge), cut at 0."""
    H = np.asarray(H, float)
    c = np.cumsum(H, -1)
    n = c[..., -1:]
    half = n / 2
    m = np.argmax(c >= half, -1)[..., None]
    f = np.take_along_axis(H, m, -1)
    F = np.take_along_axis(c, m, -1) - f
    lo = np.maximum(m - edge, 0.0)
    hi = m + 1 - edge
    out = (lo + (half - F) / np.where(f > 0, f, np.nan) * (hi - lo))[..., 0]
    if np.any(m[..., 0] >= TOP):
        raise AssertionError("a median lies in the >= 600 s top bin")
    return out


def hists(learner, s, comp, nl):
    """Per-learner whole-second histograms, composite and single: (nl, TOP + 1) each."""
    k = TOP + 1
    hc = np.bincount(learner[comp] * k + s[comp], minlength=nl * k).reshape(nl, k)
    hs = np.bincount(learner[~comp] * k + s[~comp], minlength=nl * k).reshape(nl, k)
    return hc, hs


def stats(learner, d, comp, edge=0.5, boot=True):
    """learner (0..L-1 over clean rows only), d (clean, > 0), comp. Primary pooled and per-learner, with intervals."""
    nl = int(learner.max()) + 1
    hc, hs = hists(learner, whole(d, edge), comp, nl)
    x = float(imed(hc.sum(0), edge) / imed(hs.sum(0), edge))
    nc, ns = hc.sum(1), hs.sum(1)
    q = (nc >= MIN_EACH) & (ns >= MIN_EACH)
    per = imed(hc[q], edge) / imed(hs[q], edge)
    out = {"pooled": x, "per_learner": float(np.median(per)), "learners_10_each": int(q.sum()),
           "learners_any_clean": int(((nc + ns) > 0).sum()), "clean": int(len(d)), "clean_composite": int(comp.sum())}
    if boot:
        anyc = np.flatnonzero((nc + ns) > 0)
        r0 = np.random.default_rng([BOOT_SEED, 0])
        r2 = np.random.default_rng([BOOT_SEED, 2])  # Amendment 2: the step-level stage
        bs, bs2 = [], []
        for _ in range(B // 250):
            Wt = r0.multinomial(len(anyc), np.full(len(anyc), 1 / len(anyc)), size=250).astype(float)
            Hc, Hs = Wt @ hc[anyc], Wt @ hs[anyc]
            bs.append(imed(Hc, edge) / imed(Hs, edge))
            bs2.append(imed(r2.poisson(Hc), edge) / imed(r2.poisson(Hs), edge))
        bs, bs2 = np.concatenate(bs), np.concatenate(bs2)
        r1 = np.random.default_rng([BOOT_SEED, 1])
        bp = np.median(per[r1.integers(0, len(per), (B, len(per)))], 1)
        out["pooled_ci"] = [float(v) for v in np.quantile(bs, [.025, .975])]
        out["pooled_ci_methods"] = pooled_ci_methods(x, bs, bs2, hc[anyc], hs[anyc], edge)
        out["per_learner_ci"] = [float(v) for v in np.quantile(bp, [.025, .975])]
    return out


METHODS = ("two_stage", "bca", "two_stage_bca")  # Amendment 2's selection order


def bca(x, draws, jack, alpha=.05):
    """BCa endpoints from bootstrap draws and leave-one-cluster-out jackknife estimates."""
    z0 = norm.ppf(np.mean(draws < x) + .5 * np.mean(draws == x))
    d = jack.mean() - jack
    a = (d ** 3).sum() / (6 * ((d ** 2).sum()) ** 1.5)
    z = norm.ppf([alpha / 2, 1 - alpha / 2])
    q = norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
    return [float(v) for v in np.quantile(draws, q)]


def pooled_ci_methods(x, bs, bs2, hc, hs, edge):
    """Amendment 2: the pooled interval four ways (hc, hs: histograms of the learners with any clean step)."""
    jack = imed(hc.sum(0) - hc, edge) / imed(hs.sum(0) - hs, edge)
    return {"percentile": [float(v) for v in np.quantile(bs, [.025, .975])],
            "two_stage": [float(v) for v in np.quantile(bs2, [.025, .975])],
            "bca": bca(x, bs, jack), "two_stage_bca": bca(x, bs2, jack)}


def place(v, lo, hi):
    if lo <= v <= hi:
        return "IN", "IN the data interval"
    if v < lo:
        return "BELOW", f"OUT, BELOW the data interval by {lo - v:.3f}"
    return "ABOVE", f"OUT, ABOVE the data interval by {v - hi:.3f}"


def compare(values, x, lo, hi, prefix):
    lines = [f"{prefix}SIM {k} {values[k]:.3f}: {place(values[k], lo, hi)[1]}" for k in ("base",) + SWITCHES]
    pb = place(values["base"], lo, hi)[0]
    for sw in SWITCHES:
        delta, gap = values[sw] - values["base"], x - values["base"]
        word = "TOWARD" if np.sign(delta) == np.sign(gap) and delta != 0 else "AWAY FROM"
        lines.append(f"{prefix}{sw} MOVES THE SIMULATOR {word} THE DATA ({delta:+.3f}; data minus base {gap:+.3f})")
        ps = place(values[sw], lo, hi)[0]
        if (pb == "IN") != (ps == "IN") or {pb, ps} == {"BELOW", "ABOVE"}:
            lines.append(f"{prefix}THE BAND SEPARATES {sw} FROM THE BASE")
        else:
            lines.append(f"{prefix}THE BAND DOES NOT SEPARATE {sw} FROM THE BASE "
                         f"({'both IN' if pb == 'IN' else 'both OUT, ' + pb})")
    return lines


# ------------------------------------------------------------------------------------------------ the read
def load_half_a():
    import reflight_split as RS
    from row28_chunk_halfa import HEADER, FIELDS, A_LEARNERS, A_ROWS
    path = Path(os.environ["KDD_ALGEBRA0607"])
    split = json.loads((WM / "out" / "reflight-split-structure.json").read_text())
    assert split["split_version"] == RS.VERSION == "1"
    assert split["halves"]["A"]["learners"] == A_LEARNERS and split["halves"]["A"]["rows"] == A_ROWS
    head = subprocess.run(["head", "-n", "1", str(path)], capture_output=True, check=True).stdout.decode(
        "utf-8").rstrip("\r\n").split("\t")
    assert head == HEADER, head
    q = shlex.quote(str(path))
    p1 = subprocess.run(f"tail -n +2 {q} | cut -f2 | LC_ALL=C sort -u", shell=True, capture_output=True, check=True)
    kept = sorted(x for x in p1.stdout.decode("utf-8").split("\n") if x and RS.half(x) == "A")
    assert len(kept) == A_LEARNERS, len(kept)
    from row28_data import SCR
    ids = SCR / "row28" / "halfA-ids.txt"
    ids.parent.mkdir(parents=True, exist_ok=True)
    ids.write_text("".join(x + "\n" for x in kept))
    cols = ",".join(str(head.index(c) + 1) for c in FIELDS)
    cmd = (f"awk -F'\\t' 'NR==FNR{{k[$0]=1;next}} FNR==1 || ($2 in k)' {shlex.quote(str(ids))} {q} "
           f"| cut -f {cols}")
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    d = pd.read_csv(io.TextIOWrapper(proc.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                    keep_default_na=False, na_values=[""])
    assert proc.wait() == 0 and list(d.columns) == FIELDS, list(d.columns)
    assert len(d) == A_ROWS, len(d)
    assert set(d["Anon Student Id"].unique()) == set(kept)
    return d


def read(sim_path):
    refuse_unless(gate(need_env=True))
    from row28_data import chunk_rt
    d = load_half_a()
    kc = d["KC(Default)"]
    nkc = kc.fillna("").str.count("~~") + kc.notna().astype(int)
    d, nkc = d[nkc >= 1], nkc[nkc >= 1]
    dur = pd.to_numeric(d["Step Duration (sec)"], errors="coerce").values.astype(float)
    clean = ((pd.to_numeric(d["Correct First Attempt"], errors="coerce") == 1)
             & (pd.to_numeric(d["Hints"], errors="coerce") == 0)).values
    comp_all = (nkc >= 2).values
    learner_all = pd.factorize(d["Anon Student Id"])[0]
    cr = chunk_rt(learner_all, dur, comp_all, clean, n_boot=0)                     # S2, and the mask check
    m = clean & np.isfinite(dur) & (dur > 0)
    learner = pd.factorize(learner_all[m])[0]
    D, C = dur[m], comp_all[m]
    prim = stats(learner, D, C)
    got = {k: prim[k] for k in COUNT}
    mask_ok = (cr["rows"] == prim["clean"] and cr["composite_rows"] == prim["clean_composite"]
               and cr["learners_10_each"] == prim["learners_10_each"])
    if got != COUNT or not mask_ok:
        print(f"T-CHUNK-RT HALF A: COUNT MISMATCH: NOT READ ({got} vs {COUNT}; chunk_rt mask {mask_ok})",
              file=sys.stderr)
        sys.exit(4)
    method = json.loads(FLOOR_FILE.read_text())["interval_method"]  # Amendment 2; cond_floor checked it
    x, (lo, hi) = prim["pooled"], prim["pooled_ci_methods"][method]
    xp, (plo, phi) = prim["per_learner"], prim["per_learner_ci"]
    out = {"corpus": "kddcup2010-algebra0607", "part": "A", "registration": "diag/row28_chunk_rt_halfa.py",
           "script_sha256": script_sha(), "gate": {k: v[1] for k, v in gate(need_env=True).items()},
           "interval_method": method, "primary": prim, "verdicts": [
               f"T-CHUNK-RT = {x:.3f} [{lo:.3f}, {hi:.3f}] (algebra0607 half A)",
               f"T-CHUNK-RT PER-LEARNER = {xp:.3f} [{plo:.3f}, {phi:.3f}] (algebra0607 half A, "
               f"{prim['learners_10_each']} learners)"]}
    out["verdicts"] += compare(RECORDED, x, lo, hi, "RECORDED 20 NOV READOUT (pre-clock base, OCC_SD 0, RT constants "
                                                    "unfitted; report only): ")
    if sim_path:
        sim = json.loads(Path(sim_path).read_text())
        RB.assert_settings(sim["settings"], f"--sim {sim_path}")
        out["sim_current"] = sim
        out["verdicts"] += compare(sim["values"], x, lo, hi, "CURRENT BASE: ")
    else:
        out["verdicts"].append("CURRENT BASE: SIM COMPARISON NOT YET READ")
    # sensitivities (never verdict-bearing)
    s1 = stats(learner, D, C, edge=0.0)
    w = np.abs(D - np.round(D)) < 1e-9
    s3 = stats(pd.factorize(learner[w])[0], D[w], C[w])
    ncomp = np.bincount(learner[C], minlength=learner.max() + 1)
    top = np.argsort(-ncomp, kind="stable")[: int(np.ceil(.1 * (learner.max() + 1)))]
    keep = ~np.isin(learner, top)
    s4 = stats(pd.factorize(learner[keep])[0], D[keep], C[keep])
    out["sensitivities"] = {
        "S1_bins_k_to_k+1": s1, "S2_chunk_rt_as_written": cr, "S3_whole_second_rows_only": s3,
        "S4_concentration": {"top10pct_share_of_clean_composite": float(ncomp[top].sum() / ncomp.sum()),
                             "without_top10pct": s4},
        "S5_other_interval_methods": {k: v for k, v in prim["pooled_ci_methods"].items() if k != method}}
    out["band_proposal"] = {
        "key": "T_CHUNK_RT_halfA", "band": [float(np.floor(lo * 1000) / 1000), float(np.ceil(hi * 1000) / 1000)],
        "type": "constant", "role": "diagnostic", "provisional": True, "blind": False,
        "usable": bool(sim_path),
        "declared_mismatches": ["composite: KC(Default) multi-KC tutor step vs the simulator's hyperedge item",
                                "clean: correct first attempt and no hint vs no help and not a guess",
                                "grain: whole seconds, handled by the interpolated median",
                                "population: Algebra I 2006-07 Cognitive Tutor classrooms vs the simulator's ages",
                                "composite share: 1.7% of clean steps vs about 53% of the simulator's"]}
    OUT.mkdir(parents=True, exist_ok=True)
    READ_FILE.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("\n".join(out["verdicts"]))


# ------------------------------------------------------------------------------------------------ the floor
FL_L, FL_COMP, FL_SINGLE = 646, 11_176, 649_294
FL_Q = [(0, 0), (.10, 0), (.25, 3.25), (233 / 646, 9.5), (.50, 15), (.75, 25), (.90, 37)]
FL_SIG, FL_MED, FL_RHO, FL_REPS = 1.676, 246.8, .8, 200  # Amendment 1: was 20
REGISTERED_FLOOR_VERDICT = "T-CHUNK-RT FLOOR (synthetic, half-A shape): FAIL (F2 M4_R1.50)"  # run 
AMENDMENT1_FLOOR_VERDICT = "T-CHUNK-RT FLOOR (synthetic, half-A shape): FAIL (F2 M10_R1.00, F4 M10_R1.00)"  # 
NO_METHOD = "T-CHUNK-RT: INSTRUMENT CANNOT REACH NOMINAL COVERAGE AT THIS SIZE"
FL_R, FL_M = (1.00, 0.80, 1.25, 1.50), (4.0, 10.0)
FL_A, FL_E, FL_MS = .35, .75, .053


def floor_shape():
    u = (np.arange(FL_L) + .5) / FL_L

    def comp_counts(cmax):
        xs, ys = zip(*(FL_Q + [(1.0, cmax)]))
        return np.round(np.interp(u, xs, ys)).astype(int)
    lo, hi = 37.0, 5000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if comp_counts(mid).sum() < FL_COMP else (lo, mid)
    c = np.sort(comp_counts(hi))
    s = np.sort(np.maximum(1, np.round(np.exp(np.log(FL_MED) + FL_SIG * norm.ppf(u)))).astype(int))
    z = np.random.default_rng(2817).multivariate_normal([0, 0], [[1, FL_RHO], [FL_RHO, 1]], FL_L)
    rc, rs = np.argsort(np.argsort(z[:, 0])), np.argsort(np.argsort(z[:, 1]))
    nc, ns = c[rc], s[rs]
    shape = {"total_composite": int(nc.sum()), "total_single": int(ns.sum()),
             "learners_10_each": int(((nc >= 10) & (ns >= 10)).sum()),
             "composite_share": float(nc.sum() / (nc.sum() + ns.sum()))}
    ok = (abs(shape["total_composite"] / FL_COMP - 1) <= .02 and abs(shape["total_single"] / FL_SINGLE - 1) <= .05
          and abs(shape["learners_10_each"] - COUNT["learners_10_each"]) <= 15
          and abs(shape["composite_share"] - .0169) <= .001)
    return nc, ns, shape, ok


def floor_world(nc, ns, R, M, wi, rep):
    rng = np.random.default_rng([2818, wi, rep])
    learner = np.concatenate([np.repeat(np.arange(FL_L), nc), np.repeat(np.arange(FL_L), ns)])
    comp = np.r_[np.ones(nc.sum(), bool), np.zeros(ns.sum(), bool)]
    a = rng.normal(0, FL_A, FL_L)
    t = np.exp(np.log(M) + a[learner] + rng.normal(0, FL_E, len(learner)) + np.where(comp, np.log(R), 0.0))
    u = rng.random(len(t))
    obs = np.floor(u + t) - np.floor(u)
    ms = rng.random(len(t)) < FL_MS
    obs[ms] = np.round(t[ms], 3)
    return learner, comp, t, obs


def floor():
    from row28_data import chunk_rt
    nc, ns, shape, ok = floor_shape()
    if not ok:
        print("T-CHUNK-RT FLOOR: SHAPE MISMATCH", shape, file=sys.stderr)
        sys.exit(5)
    worlds, est = {}, {}
    for wi, (M, R) in enumerate([(M, R) for M in FL_M for R in FL_R]):
        reps, cont_c, cont_s = [], [], []
        for rep in range(FL_REPS):
            learner, comp, t, obs = floor_world(nc, ns, R, M, wi, rep)
            cont_c.append(t[comp])
            cont_s.append(t[~comp])
            m = obs > 0
            st = stats(pd.factorize(learner[m])[0], obs[m], comp[m])
            cr = chunk_rt(learner, obs, comp, np.ones(len(obs), bool), n_boot=0)
            st["plain_median_pooled"] = cr["pooled"]
            reps.append(st)
        known = float(np.median(np.concatenate(cont_c)) / np.median(np.concatenate(cont_s)))
        worlds[f"M{M:g}_R{R:.2f}"] = {"M": M, "R": R, "known": known, "reps": reps}
        est[(M, R)] = [r["pooled"] for r in reps]
        print(f"world M {M:g} R {R:.2f} done", flush=True)
    fails = []                                                    # checks that do not depend on the interval
    mfails = {k: [] for k in ("percentile",) + METHODS}           # Amendment 2: interval checks, per method
    for name, w in worlds.items():
        R, kn, reps = w["R"], w["known"], w["reps"]
        x = np.array([r["pooled"] for r in reps])
        xp = np.array([r["per_learner"] for r in reps])
        cip = np.array([r["per_learner_ci"] for r in reps])
        cov = {k: int(sum(r["pooled_ci_methods"][k][0] <= kn <= r["pooled_ci_methods"][k][1] for r in reps))
               for k in mfails}
        w["summary"] = {"mean_pooled": float(x.mean()), "bias_rel": float(x.mean() / kn - 1),
                        "coverage": cov["percentile"], "coverage_by_method": cov,
                        "plain_median_bias_rel": float(np.mean([r["plain_median_pooled"] for r in reps]) / kn - 1)}
        if abs(x.mean() / kn - 1) > .05:
            fails.append(f"F1 {name}")
        if R != 1.0:
            sgn = np.sign(R - 1)
            if not np.all(np.sign(x - 1) == sgn):
                fails.append(f"F3 point {name}")
            if (np.sign(xp - 1) == sgn).sum() < .95 * FL_REPS:
                fails.append(f"F6 {name}")
        else:
            if abs(x.mean() - 1) > .03:
                fails.append(f"F4 mean {name}")
            if (((cip[:, 0] <= 1) & (1 <= cip[:, 1])).sum()) < .85 * FL_REPS:
                fails.append(f"F6 {name}")
        for k, mf in mfails.items():
            ci = np.array([r["pooled_ci_methods"][k] for r in reps])
            if cov[k] < .90 * FL_REPS:  # Amendment 1
                mf.append(f"F2 {name}")
            if R != 1.0:
                excl = (ci[:, 0] > 1) if R > 1 else (ci[:, 1] < 1)
                if excl.sum() < .95 * FL_REPS:
                    mf.append(f"F3 interval {name}")
            else:
                inside = (ci[:, 0] <= 1) & (1 <= ci[:, 1])
                if inside.sum() < .85 * FL_REPS or (ci[:, 0] > 1).sum() > .05 * FL_REPS or (ci[:, 1] < 1).sum() > .05 * FL_REPS:
                    mf.append(f"F4 {name}")
    for M in FL_M:
        e = np.array([est[(M, R)] for R in (0.80, 1.00, 1.25, 1.50)])
        if not np.all(np.diff(e, axis=0) > 0):
            fails.append(f"F5 M{M:g}")
    method = next((k for k in METHODS if not fails and not mfails[k]), None)
    if method:
        verdict = FLOOR_PASS
    else:
        verdict = FLOOR_PASS.replace("PASS", "FAIL (" + "; ".join(
            [", ".join(fails)] * bool(fails) + [f"{k}: {', '.join(mfails[k]) or 'none'}" for k in METHODS]) + ")")
    out = {"script_sha256": script_sha(), "shape": shape, "B": B, "reps": FL_REPS, "registered_verdict": REGISTERED_FLOOR_VERDICT,
           "amendment1_verdict": AMENDMENT1_FLOOR_VERDICT, "worlds": worlds, "failed": fails,
           "failed_by_method": mfails, "interval_method": method, "verdict": verdict,
           "consequence": None if method else NO_METHOD}
    OUT.mkdir(parents=True, exist_ok=True)
    FLOOR_FILE.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(verdict)
    print("interval method:", method or NO_METHOD)
    for name, w in worlds.items():
        print(name, json.dumps(w["summary"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["gate", "floor", "read"])
    ap.add_argument("--sim")
    a = ap.parse_args()
    if a.cmd == "gate":
        res = gate()
        for k, (ok, why) in res.items():
            print(f"{k}: {'MET' if ok else 'NOT MET'}: {why}")
        refuse_unless(res)
    elif a.cmd == "floor":
        floor()
    else:
        read(a.sim)
