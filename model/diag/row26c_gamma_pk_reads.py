"""
work queue row 26, part 3: the two report-only reads David decided on 22 Nov (GAMMA_R, PK0; sourcing in
diag/README.md "Row 26, part 2" and diag/SOURCE-CHECKS.md "Row 26, part 2"). DEVELOPMENT EVIDENCE ON SPENT SEEDS:
readings on the release base, report-only. Nothing here fits, adopts or changes a constant: constants.yaml and every
pinned file (world.py, patterns.py, the simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml,
targets.yaml, target_registry.py) are untouched; constants are set per job on a clone, and every capture below is a
runtime wrapper installed in the job's own process. No corpus is opened; spent seeds only (clone_lab asserts it in every
job). This docstring is the pre-registration; the file is committed alone, before any run of it.

HELD-OUT CHECK (made before choosing the readouts, from targets.yaml's statistic names and the patterns.py functions;
holdout.yaml itself is not opened). IAFM_theta (staged held out) is first-practice accuracy after a lesson: not computed
here. Read 1's accuracy readout is a per-attempt quantity of the response function and a regression of every practice
attempt's correctness on its overload; it is not IAFM_theta, not P4 (expertise reversal: gains of novices and experts
under designs), and not any patterns.py statistic, none of which is called. Read 2 reads no correctness at all: it times
the attempts after a discovery. patterns.py's T1 (accuracy dip after discovery) and P10 (accuracy spurt around chunking)
compare correctness around those events; neither is computed. E1-E9 are evaluator advice comparisons, not targets; E10 is
held out of the advice and is printed beside only.

THE BASE: release_base.py, imported (REL, HARNESS). Advice jobs use row403b_open_cells.rb_readout (which asserts the base
on every design world it installs and records what it found), wrapped here only to record GAMMA_R as installed. World jobs
set REL plus the variant on the clone's world module and call release_base.assert_module before building. Clone:
lab/clone_lab.py frozen at HEAD, edit/ = HEAD + diag/row115_slot_tau.patch (inert at default), the same tree as rows 403b
and 26b (no file the clone copies has changed since row 403b's in an earlier commit), so FG0 can compare records across labs.

READ 1: GAMMA_R. world.py's response logit subtracts GAMMA_R x overload, overload = max(0, unautomated + .3
automated - capacity) (attempt's p_of). Halford, Baker, McCredden & Bain 2005 (Table 1 p. 74, Exp. 2 p. 75; SOURCE-CHECKS
"Row 26, part 2") bound the accuracy cost per variable beyond about three at about 1.4-2.7 logits (raw 1.41 and 2.02,
corrected for guessing 2.04 and 2.72; the 4-way to 5-way step, 0.44 raw and 1.46 corrected, is floored at chance and a
lower bound). Today's .5 is about x0.2-0.35 of that.
  PART A1, THE ADVICE. Specs G14, G20, G27 = REL with GAMMA_R 1.4, 2.0, 2.7, and REL itself (GAMMA_R .5), each on all 31
  spent seeds, readouts "g26c-e19" (row 403b's "rb-e19": designs a (base, no_quitting), b, c; E1-E9) and "g26c-e10" (row
  403b's "rb-e10": design d only; E10). Rule: row 108's, imported (summarise on each spec's own 31 seeds; g in learner SD;
  I3 = g +- 3 SE; margin .05 SD a judgement, .02 and .10 printed beside, deciding nothing; K 3); beside: the paired shift
  against REL with its SE and whether it moves at 3 SE, and whether GAMMA_R reaches the comparison (per-seed d
  bit-identical to REL's at every seed = DOES NOT REACH). Comparisons: the advice comparisons E1, E2, E3, E6, E7, E8, E9
  (E8, leaderboard on curriculum attempts, is in the advice and was not read by row 26b; E4, E5 and E11-E13 are single-arm
  outputs, not comparisons); E10 beside, held out of the advice.
  PART A2, THE MODEL'S ACCURACY COST PER ELEMENT OF OVERLOAD. World jobs ("g26c-world", W.build(seed), N 1500, release
  base plus the variant, the first 180 school days, as row 26b's world readout) at GAMMA_R 0 (WG0, seeds 0-7, a floor
  control only), .5 (WREL), 1.4, 2.0, 2.7 (WG14, WG20, WG27), 31 seeds each but WG0. A runtime capture records, for every
  practice attempt made by world.school_day (every call of world.attempt, nested calls excepted), the response function's
  second evaluation (the one whose probability answers the attempt): the overload (by replacing world.GAMMA_R with a float
  subclass equal to it whose product with the overload array is numpy's own product and also records its operand), the
  logit eta (world.logistic_resp), the known-state weight (world.respond), and the production probability q and observed
  probability P (response.observed), all from wrappers that pass every value through unchanged and draw nothing.
  Counterfactual, per attempt: eta0 = eta + GAMMA_R x overload (the same attempt with no overload), then q0 and P0 through
  the clone's own logistic_resp, respond (same known-state weight), the attempt's noticing factor (q / respond's output)
  and response.observed (same format and recognition factors).
    PRIMARY (A, "drop per element"): per seed, the mean over overloaded practice attempts (overload > 0) of
    (logit P0 - logit P) / overload on the OBSERVED scale ("raw": what a correct/incorrect record shows, guessing and
    recognition included; set beside Halford's raw 1.41-2.02) and of (logit q0 - logit q) / overload on the PRODUCTION
    scale (before multiple-choice guessing and recognition: the model's analogue of Halford's correction for guessing,
    2.04-2.72). Positive = correctness falls with overload. Probabilities clipped to [1e-9, 1 - 1e-9] before the logit.
    The reading is the mean of the 31 seeds' values, SE = SD / sqrt(31), I3 = +- 3 SE.
    BESIDE, deciding nothing: the overload-weighted form (sum of logit changes / sum of overload); composite and short
    items apart; the share of practice attempts overloaded and their mean overload; and (B) the REALIZED slope: a
    logistic regression of each practice attempt's recorded correctness (attempt's return) on its overload, with an
    intercept and offset logit P0, over attempts not guessed and with no goal-driven behaviour (log guess False, behav 0);
    drop = minus the overload coefficient. (B) includes what (A) leaves out (copied answers, confusions, misconception
    readouts replace the response probability and carry no overload cost), so it should read at or below (A).
  VERDICT STRINGS, A2, per level v: "ROW 26c GAMMA_R <v>: ACCURACY DROP PER ELEMENT OF OVERLOAD <raw> LOGITS OBSERVED
    [I3 <lo>, <hi>], <prod> ON PRODUCTION [I3 <lo>, <hi>]: OBSERVED <BELOW | INSIDE | ABOVE> HALFORD'S 1.4-2.7; PRODUCTION
    <BELOW | INSIDE | ABOVE> HALFORD'S 1.4-2.7" (by the point estimates; "(I3 OVERLAPS)" or "(I3 CLEAR)" after each).
    Summary: "ROW 26c GAMMA_R DROP (against Halford et al. 2005 1.4-2.7 logits): OBSERVED <INSIDE AT ..; BELOW AT ..;
    ABOVE AT ..>; PRODUCTION <...>" (empty groups left out).
  VERDICT STRINGS, A1. For each level X (G14, G20, G27) and comparison c, against REL: "ROW 26c: GAMMA_R <v> <c>
    UNCHANGED (<label>)" or "ROW 26c: GAMMA_R <v> <c> CHANGED (<REL's label> -> <X's label>) [tag]", tags as row 403's
    change_line (RECOMMENDATION CHANGES, NOW OPEN, NOW SETTLED, OPEN, OTHER KIND). Per level: "ROW 26c GAMMA_R <v>
    (against REL): NO RECOMMENDATION CHANGES ON E1-E9" or "ROW 26c GAMMA_R <v> (against REL): RECOMMENDATION CHANGES AT
    <c (old -> new)>; ...", then, where any, "; OTHER LABEL CHANGES AT <c>, ..." (lines containing " CHANGED (" and not
    tagged RECOMMENDATION CHANGES: row 26b's Amendment 1 form), "; SIGN REVERSES AT <c>" (an OPEN REL comparison whose
    sign the level reverses: row 403b's reverses()) and "; MOVES AT 3 SE: <c shift>, ...".
    Advice line: "ROW 26c ADVICE: NO ADVICE LABEL CHANGES" or "ROW 26c ADVICE: <c> CHANGES AT GAMMA_R <v>, ...; ...",
    where an advice label changes at a level if REL's label is SETTLED and the level's is SETTLED in another class, or
    REL's is OPEN and the level reverses its sign (row 403b's definitions). The advice in force: E1, E2 ARM AHEAD; E3
    REFERENCE AHEAD; E6, E9 NO MATERIAL DIFFERENCE; E7 open, sign clear; E8 as REL reads it.
    E10, beside: "ROW 26c GAMMA_R <v> E10 (HELD OUT OF THE ADVICE): <label> (g <g>, shift <s>)".

READ 2: PK0 and the gap from discovery to the next chance. world.attempt discovers a learner's chunked route on
a hyperedge at a composite attempt (pK set to PK0 .10, prof PROF0), and the route can first be used at the learner's next
composite attempt on that hyperedge. Siegler & Stern 1998 read about 0-.13 at the start of the next session and .73-.80 on
the next trials of the same session. On the release base SIT_SCHED is 0: each taught domain has one practice block a
school day, and a hyperedge belongs to one domain, so the same school day is the same session (asserted in the job).
  THE READOUT (same world jobs as A2; WREL is the primary, the GAMMA_R levels beside). For every composite practice
  attempt the capture records learner, hyperedge, school day, an attempt-call counter (the order), pK before the attempt,
  and whether the attempt discovered the route (w.disc false before the call, true after). Per discovery event, the
  learner's next composite attempt on that hyperedge (the next row with the same learner and hyperedge and a later
  counter): same day or a later one; the gap in school days and in calendar days (world.calendar); censored if there is
  none by day 180 (a censored event is NOT the same day: the day is complete). Per seed: the SAME-DAY SHARE (same-day
  next attempts / all discovery events); the censored share; the gap in school days binned 0, 1, 2-3, 4-7, 8-14, 15-30,
  31+, censored (shares of all events); quartiles and 90th percentile of the gap in school and calendar days among
  uncensored events. Beside, deciding nothing: the same-day share for EVERY composite attempt's next attempt on its
  hyperedge (the family-matched reference: is discovery timed differently from any attempt?), and the mean number of
  further composite attempts on the hyperedge the same day after the discovery. The reading is the mean of the 31 seeds'
  same-day shares, SE = SD / sqrt(31), I3 = +- 3 SE.
  DECISION RULE (fixed here; report-only, no verdict on PK0 beyond it):
    I3 entirely below .5: "ROW 26c PK0: MOST NEXT CHANCES FALL ON A LATER DAY (same-day share <s> [I3 <lo>, <hi>]); THE
      NEXT-SESSION MAPPING STANDS (PK0 .10 against Siegler & Stern's 0-.13)";
    I3 entirely above .5: "ROW 26c PK0: MOST NEXT CHANCES FALL ON THE SAME DAY (same-day share <s> [I3 <lo>, <hi>]); THE
      SAME-SESSION READING APPLIES TO THEM (PK0 .10 against .73-.80)";
    else: "ROW 26c PK0: SAME-DAY SHARE <s> [I3 <lo>, <hi>] NOT SEPARATED FROM ONE HALF AT 31 SEEDS".

FLOOR (centres written before any run). A failure of an advice check (FG*) withholds A1; of a world check (FW*) withholds
A2; of a gap check (FP*) withholds Read 2. A failure is fixed only by a dated amendment committed before the read it
affects, and the registered verdict is reported beside the amended one.
  FG0 REPRODUCTION AT GAMMA_R .5: REL's "g26c-e19" records equal row 26b's kept "rb-e19" REL records by digest and comps
      E1-E9 on all 31 seeds, and E6, E7, E9 equal row 403b's kept "rb-bc" REL records on all 31; REL's "g26c-e10" records
      equal row 403b's kept "rb-e10" REL records by digest and comp E10 on all 31. Centre: identical.
  FG1 BASE AND TOOK: every advice record's rel_took is release_base.REL and base_kind "rel", and the GAMMA_R it recorded
      at every design-world install is the spec's (.5 for REL and INF, 1.4, 2.0, 2.7).
  FG2 PLANTS on REL's own "g26c-e19" records (31 seeds): each SETTLED ARM or REFERENCE AHEAD comparison negated reads the
      opposite class, tagged [RECOMMENDATION CHANGES]; +.10 and -.10 SD added to E6's and E9's g (where NO MATERIAL
      DIFFERENCE) read ARM AHEAD and REFERENCE AHEAD; E7's g minus .30 reads REFERENCE AHEAD and its negation ARM AHEAD;
      and the verdict code, given a planted level PLANT (REL's records with E6 +.10) and SAME (REL's records unchanged),
      names PLANT among the advice changes (E6) and gives SAME no change and no move.
  FG3 INERT, FAMILY-MATCHED: INF (FACT_G_STAB 30, fact path only) on "g26c-e19", seeds 0-7: E1-E9 comps bit-identical to
      REL's. Centre exactly 0.
  Reported beside FG (deciding nothing): whether GAMMA_R reaches each comparison.
  FW1 THE CAPTURE IS INERT: "g26c-world-nowrap" (no wrapper, plain GAMMA_R) equals the captured run by the digest of its
      final theta, skipped, assigned, disc, pK and logged correctness, WREL seeds 0 and 1.
  FW2 RECONSTRUCTION: in every world job, P recomputed from the recorded eta, known-state weight, noticing factor, format
      and recognition factors through the clone's own functions equals the recorded P: max |difference| <= 1e-12.
  FW3 KNOWN ANSWER AND DIRECTION: on composite overloaded attempts (constructed response, known-state weight 0, noticing
      1, so P = logistic(eta)) with P and P0 in [1e-6, 1 - 1e-6], the per-attempt logit change logit P0 - logit P equals
      +GAMMA_R x overload (positive: correctness falls; so the drop per element is GAMMA_R) to 1e-6, at every level and
      seed, with at least one such attempt per job at GAMMA_R > 0.
  FW4 PLANTED REALIZED SLOPE: on WREL seeds 0-7, the (B) regression applied to correctness redrawn as Bernoulli(logistic
      (logit P0 - b x overload)) (own stream [seed, 2631, j]) over the same attempts recovers b in 0, .5, 1.4, 2.7: mean
      over the 8 seeds within .05 of b, and positive for b > 0.
  FW5 INERT IN THE WORLD: at GAMMA_R 0 (WG0, seeds 0-7) the primary (A) drop is exactly 0 on every overloaded attempt,
      both scales.
  FW6 TOOK: every world record ran on REL (assert_module) with GAMMA_R the spec's, PK0 .10, SIT_SCHED 0, and recorded at
      least one overloaded practice attempt.
  FP1 = FW1 (the same capture records both reads).
  FP2 PLANTED GAPS (parent side, no world): synthetic attempt logs with known structure (4,000 discovery events a
      "seed": filler attempts before the discovery, some on its day; the next attempt on the same day with probability s,
      else 1 + Geometric(.3) school days later, censored past day 179; filler after) are read by the same function as the
      real ones: its per-event same-day flags, gaps and censoring equal the generator's truth exactly, for s in 0, .2,
      .8, 1; the share is within .03 of s; and the decision rule applied to 31 synthetic seeds reads "LATER DAY" at s .2
      and "SAME DAY" at s .8 (direction).
  FP3 THE NEXT ATTEMPT IS THE NEXT CHANCE: at every uncensored discovery event, in every world job, pK before the found
      next attempt equals PK0 exactly (no attempt in between moved it).
  FP4 EVENTS EXIST: every WREL seed has at least one discovery event.

PRIORS (before any run). A1: GAMMA_R raises the cost of overload in the response only (the gain's overload term is
GAMMA_L); assisted attempts drop two unautomated elements, so worked examples (E6, E7) may move toward the worked arm, and
failures cost retrievals, so E1 and E3 may move a little; size unknown. A2: on composites the drop is GAMMA_R exactly; on
short items the known-state weight (SLIP), noticing and multiple-choice guessing dilute it, so the observed drop should
be below GAMMA_R (perhaps half to three quarters), the production drop between; at .5 both are far below Halford, at 2.7
the production drop may reach the band's lower half. Read 2: a learner has several practice slots a domain a day, a
composite is chosen 30% of the time among several hyperedges, and a discovery is likelier after a failure, so a same-day
next chance is plausible but not most likely; the next-session mapping is expected to stand, not known.

COMPUTE AND PLACEMENT (section 11; local only, no rented machine):
  | job                                   | n   | measured s/job             | peak memory   | source                           | device                     | limit |
  | g26c-e19 (designs a, a, b, c)          | 132 | about 59 (row 403b's)      | about 140 MB  | diag/out/row403b/timing.json     | local, 4 workers, nice 10 | bash cgroup 13,674 MB |
  | g26c-e10 (design d)                    | 124 | about 3                    | about 140 MB  | diag/out/row403b/timing.json     | same                       | same |
  | g26c-world (180 days, N 1500, capture) | 132 | 33.5 (seed 0, smoke)       | 651 MB        | diag/out/row26c/timing.json    | same                       | same |
  | g26c-world-nowrap                      | 2   | about 32 (row 26b's)       | about 181 MB  | diag/out/row403b/timing.json     | same                       | same |
  Projected wall: (132 x 34 + 2 x 28 + 132 x 59 + 124 x 3) / 4 = about 53 min (x1.2: 64 min); peak 4 x 651 MB = 2.6 GB
  against 13,674 MB. Local is the only measured device and fits with a wide margin; a CPU-bound numpy job gains nothing
  from a GPU. Stages: (1) the world jobs, (2) the advice jobs. Launched detached with a tracked watcher (pgrep loop, sleep 120, timeout 7200000,
  restarted at its limit), resumable (per-job records are the checkpoint). Per-seed records stay in the scratch;
  aggregates only in diag/out/row26c/ (report.json, report.md, timing.json).

  Disclosed: before this commit, on a separate smoke scratch (deleted), the code was run to check that it runs: the
  pure functions on toy data; the FP2 synthetic plant (it printed only whether the per-event flags, gaps and censoring
  equal the generator's truth: they did, at all four s); one captured world job (WREL seed 0: only its seconds, peak
  memory and record counts were printed: 33.5 s, 651 MB, 3,571,723 practice attempts, 822,923 composite); one
  "g26c-e10" job (G27 seed 0) and one "g26c-world-nowrap" job (WREL seed 0), of which only ok and the stats' key names
  were printed. No statistic, comparison or floor value of the world or the advice was seen.

AMENDMENT 1 (23 Nov 2026, Denver; after the registered report printed FLOOR FAIL (FG0), committed before the jobs it adds
are run and before the report is rerun). FG0 failed on its E1-E9 parts at every seed (E10's part passed). Cause, found from
the labs' settings and the code, without reading any comparison: release_base.REL gained G9_R102_AS .0625 and G9_T1
1.7435548 (row 267 S16T2) in an earlier commit, after rows 403b and 26b had run on the base without them (world defaults .5
and 3.4871096). FG0's centre (REL now identical to their REL) was therefore wrong as registered: the current REL is a
different base. The amended FG0 reproduces their records on a spec R0OLD = REL with G9_R102_AS .5 and G9_T1 3.4871095983843814
(their base; off the current base on purpose, like row 403b's R0), "g26c-e19", all 31 seeds, with the same comparisons and
centre (identical by digest and comps E1-E9 against row 26b; E6, E7, E9 against row 403b's "rb-bc"); E10's part is
unchanged (REL against row 403b's "rb-e10"). FG1 accepts R0OLD's two keys at those values and every other REL key, GAMMA_R
.5. Reported beside, deciding nothing: whether reaches each comparison (REL against R0OLD). Nothing else changes: no
rule, threshold, verdict string, other floor check or reading. The A1 readings stay on the current REL (the release base
as it now stands). Seen before this amendment: the floor booleans, FG0's per-seed failures, and the registered A2 and Read 2
lines (their floors passed as registered and the registered code printed them); no A1 value was printed (A1 was withheld).
The registered FG0 is kept beside in report.json (amendment_1_registered_FG0). Extra compute: 31 jobs x about 59 s / 4.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row26c_gamma_pk_reads.py setup | go [hours] | report
    LDA_SCRATCH_DIR=<smoke scratch> python3 diag/row26c_gamma_pk_reads.py timing   (seconds and memory only)
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402  (the release base, defined once:)
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import row108_advice as R108  # noqa: E402
import row115_eval_defaults as R115  # noqa: E402
import row403b_open_cells as R403B  # noqa: E402  (the narrowed advice readouts and their base checks)
import row26b_constant_reads as R26B  # noqa: E402  (its kept records and its interval helper)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row26c" / "lab"
KEEP = _paths.scratch_root() / "row26c" / "records"
OUT = HERE / "out" / "row26c"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
S8 = SEEDS[:8]
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
ADV = ["E1", "E2", "E3", "E6", "E7", "E8", "E9"]
DAYS = 180
E19 = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e19"}, name="g26c-e19")
E10R = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e10", "e10": True}, name="g26c-e10")
WORLD = Readout.custom("row26c_gamma_pk_reads:world_readout", {"days": DAYS}, name="g26c-world")
NOWRAP = Readout.custom("row26c_gamma_pk_reads:world_readout", {"days": DAYS, "nowrap": True}, name="g26c-world-nowrap")
GLV = {"G14": 1.4, "G20": 2.0, "G27": 2.7}
WLV = {"WG0": 0.0, "WREL": 0.5, "WG14": 1.4, "WG20": 2.0, "WG27": 2.7}
HALFORD = (1.4, 2.7)
HALFORD_RAW = (1.41, 2.02)
HALFORD_CORR = (1.46, 2.72)
B_PLANTS = [0.0, 0.5, 1.4, 2.7]
R0OLD_SET = {"G9_R102_AS": 0.5, "G9_T1": 3.4871095983843814}  # Amendment 1: rows 403b and 26b's base (before)
S_PLANTS = [0.0, 0.2, 0.8, 1.0]
PCLIP = 1e-9
BINS = [("0", 0, 0), ("1", 1, 1), ("2-3", 2, 3), ("4-7", 4, 7), ("8-14", 8, 14), ("15-30", 15, 30), ("31+", 31, 10 ** 9)]


# ------------------------------------------------------------------------------------------------ job side: advice
def adv_readout(root, spec, seed, params):
    """row 403b's rb_readout, recording GAMMA_R at every design-world install (stats.gamma_took)."""
    import quit_curve as QC
    took = []
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        took.append(float(W_.GAMMA_R))

    QC._set_world = set_world  # rb_readout wraps this one in turn
    r = R403B.rb_readout(root, spec, seed, params)
    assert took, "no world was installed"
    r["stats"]["gamma_took"] = sorted(set(took))
    return r


# ------------------------------------------------------------------------------------------------ job side: world
def _logit(p):
    import numpy as np
    p = np.clip(np.asarray(p, float), PCLIP, 1 - PCLIP)
    return np.log(p / (1 - p))


def fit_offset_logit(y, x, off, iters=50):
    """Logistic regression y ~ a + b x + offset(off) by Newton's method; returns (a, b)."""
    import numpy as np
    y, x, off = np.asarray(y, float), np.asarray(x, float), np.asarray(off, float)
    a = b = 0.0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(off + a + b * x)))
        wt = p * (1 - p)
        r = y - p
        g = np.array([r.sum(), (r * x).sum()])
        H = np.array([[wt.sum(), (wt * x).sum()], [(wt * x).sum(), (wt * x * x).sum()]])
        st = np.linalg.solve(H, g)
        a, b = a + float(st[0]), b + float(st[1])
        if np.abs(st).max() < 1e-12:
            break
    return a, b


def gap_readout(L, E, D, Q, NEW, PKB, CAL, pk0, horizon):
    """Read 2's readout, the one function for the world and the synthetic plants. Rows are composite attempts: learner,
    hyperedge, school day, order counter, discovered-here flag, pK before, calendar day. Per discovery event: the next
    row with the same learner and hyperedge and a later counter."""
    import numpy as np
    L, E, D, Q = (np.asarray(a, np.int64) for a in (L, E, D, Q))
    NEW, PKB, CAL = np.asarray(NEW, bool), np.asarray(PKB, float), np.asarray(CAL, np.int64)
    o = np.lexsort((Q, E, L))
    same_key = np.r_[(L[o][1:] == L[o][:-1]) & (E[o][1:] == E[o][:-1]), False]
    nxt = np.full(len(L), -1, np.int64)
    nxt[o[:-1][same_key[:-1]]] = o[1:][same_key[:-1]]
    ev = np.flatnonzero(NEW)
    nx = nxt[ev]
    cens = nx < 0
    gap = np.where(cens, -1, D[np.maximum(nx, 0)] - D[ev])
    cgap = np.where(cens, -1, CAL[np.maximum(nx, 0)] - CAL[ev])
    same = ~cens & (gap == 0)
    allnx = nxt >= 0
    ref_same = float(np.mean(allnx & (D[np.maximum(nxt, 0)] == D))) if len(L) else float("nan")
    after_today = []
    for k in ev:  # further composite attempts on the hyperedge the same day after the discovery
        c, m = 0, nxt[k]
        while m >= 0 and D[m] == D[k]:
            c, m = c + 1, nxt[m]
        after_today.append(c)
    n = len(ev)
    out = {"n_events": int(n), "same_day_share": float(same.mean()) if n else float("nan"),
           "censored_share": float(cens.mean()) if n else float("nan"),
           "bins": {lab: float(((gap >= lo) & (gap <= hi) & ~cens).mean()) if n else float("nan") for lab, lo, hi in BINS},
           "ref_same_day_share_all_attempts": ref_same,
           "mean_more_same_day_after_discovery": float(np.mean(after_today)) if n else float("nan"),
           "pk_at_next_is_pk0": bool(np.all(PKB[nx[~cens]] == pk0)) if (~cens).any() else True,
           "n_uncensored": int((~cens).sum())}
    for name, gg in (("school", gap), ("calendar", cgap)):
        u = gg[~cens]
        out[f"gap_{name}_q"] = ({q: float(np.percentile(u, q)) for q in (25, 50, 75, 90)} if len(u) else None)
        out[f"gap_{name}_mean"] = float(u.mean()) if len(u) else float("nan")
    out["_per_event"] = {"same": same, "gap": gap, "cens": cens}
    return out


class _Capture:
    """Runtime wrappers on the clone's world module for one world job; every value passes through unchanged and
    nothing is drawn. Uninstalled before the job returns."""

    def __init__(self, W, w):
        import numpy as np
        self.np, self.W, self.w = np, W, w
        self.on, self.depth, self.ev, self.calls = False, 0, [], 0
        self.G = float(W.GAMMA_R)
        cap = self

        class _Rec(float):
            def __mul__(self, other):
                r = np.multiply(float(self), other)
                if cap.on:
                    cap.ev.append(("g", np.array(other, float)))
                return r
            __rmul__ = __mul__

        self.orig = {"GAMMA_R": W.GAMMA_R, "attempt": W.attempt, "logistic_resp": W.logistic_resp,
                     "respond": W.respond, "observed": W.RSP.observed}
        o = self.orig

        def lr(eta):
            r = o["logistic_resp"](eta)
            if cap.on:
                cap.ev.append(("l", np.array(eta, float), np.array(r, float)))
            return r

        def rs(q, kn):
            r = o["respond"](q, kn)
            if cap.on:
                cap.ev.append(("r", np.array(q, float), np.broadcast_to(np.asarray(kn, float), np.shape(r)).copy(),
                               np.array(r, float)))
            return r

        def ob(q, mc, *rec, **kw):
            r = o["observed"](q, mc, *rec, **kw)
            if cap.on:
                cap.ev.append(("o", np.array(q, float), np.array(mc), tuple(np.array(x) for x in rec), dict(kw),
                               np.array(r, float)))
            return r

        def att(w_, *a, **k):
            if cap.depth:
                return o["attempt"](w_, *a, **k)
            return cap.attempt(w_, a, k)

        self.acc = {k: [] for k in ("over", "draw", "dq", "off0", "y", "ok", "comp")}
        self.gap = {k: [] for k in ("L", "E", "D", "Q", "NEW", "PKB")}
        self.max_recon, self.max_comp_dev, self.n_comp_ka = 0.0, 0.0, 0
        W.GAMMA_R = _Rec(self.G)
        assert W.GAMMA_R == self.G
        W.attempt, W.logistic_resp, W.respond, W.RSP.observed = att, lr, rs, ob

    def uninstall(self):
        W, o = self.W, self.orig
        W.GAMMA_R, W.attempt, W.logistic_resp, W.respond, W.RSP.observed = (
            o["GAMMA_R"], o["attempt"], o["logistic_resp"], o["respond"], o["observed"])

    def attempt(self, w_, a, k):
        np, W, o = self.np, self.W, self.orig
        assert len(a) >= 4, "attempt called without positional idx, d, k_short, e_comp"
        idx, ec = np.asarray(a[0]), np.asarray(a[3])
        cm = ec >= 0
        il, el = idx[cm], ec[cm]
        disc0, pkb = w_.disc[il, el].copy(), w_.pK[il, el].copy()
        nlog = len(w_.log["guess"])
        day = int(w_.day)
        self.ev, self.on, self.depth = [], True, 1
        try:
            y = o["attempt"](w_, *a, **k)
        finally:
            self.on, self.depth = False, 0
        self.calls += 1
        kinds = "".join(e[0] for e in self.ev)
        assert kinds == "glro" * 2, f"unexpected response evaluations {kinds}"
        g_, l_, r_, ob_ = self.ev[4:]
        over, eta, s = g_[1], l_[1], l_[2]
        rq, kn, r = r_[1], r_[2], r_[3]
        q, mc, rec, kw, P = ob_[1], ob_[2], ob_[3], ob_[4], ob_[5]
        assert np.array_equal(rq, s) and over.shape == eta.shape == q.shape == P.shape == (len(idx),)
        if len(idx) == 0:
            return y
        notice = q / r
        Pre = o["observed"](notice * r, mc, *rec, **kw)
        self.max_recon = max(self.max_recon, float(np.abs(Pre - P).max()))
        s0 = o["logistic_resp"](eta + self.G * over)
        q0 = notice * o["respond"](s0, kn)
        P0 = o["observed"](q0, mc, *rec, **kw)
        draw = _logit(P0) - _logit(P)
        dq = _logit(q0) - _logit(q)
        ka = cm & (over > 0) & (np.minimum(P, P0) >= 1e-6) & (np.maximum(P, P0) <= 1 - 1e-6)
        if ka.any():
            self.n_comp_ka += int(ka.sum())
            self.max_comp_dev = max(self.max_comp_dev, float(np.abs(draw[ka] - self.G * over[ka]).max()))
        logged = len(w_.log["guess"]) == nlog + 1
        ok = (~w_.log["guess"][-1] & (w_.log["behav"][-1] == 0)) if logged else np.zeros(len(idx), bool)
        A = self.acc
        A["over"].append(over.astype(np.float32))
        A["draw"].append(draw.astype(np.float32))
        A["dq"].append(dq.astype(np.float32))
        A["off0"].append(_logit(P0).astype(np.float32))
        A["y"].append(np.asarray(y, bool).copy())
        A["ok"].append(ok)
        A["comp"].append(cm.copy())
        if cm.any():
            Gp = self.gap
            Gp["L"].append(il.astype(np.int32))
            Gp["E"].append(el.astype(np.int16))
            Gp["D"].append(np.full(len(il), day, np.int32))
            Gp["Q"].append(np.full(len(il), self.calls, np.int64))
            Gp["NEW"].append(w_.disc[il, el] & ~disc0)
            Gp["PKB"].append(pkb)
        return y

    def results(self, seed):
        np, W = self.np, self.W
        A = {k: np.concatenate(v) for k, v in self.acc.items()}
        over = A["over"].astype(float)
        ov = over > 0
        draw, dq = A["draw"].astype(float), A["dq"].astype(float)

        def drops(m):
            m = m & ov
            if not m.any():
                return {"n": 0}
            return {"n": int(m.sum()), "raw": float((draw[m] / over[m]).mean()), "prod": float((dq[m] / over[m]).mean()),
                    "raw_weighted": float(draw[m].sum() / over[m].sum()), "prod_weighted": float(dq[m].sum() / over[m].sum()),
                    "raw_median": float(np.median(draw[m] / over[m])), "mean_overload": float(over[m].mean()),
                    "max_abs_raw": float(np.abs(draw[m]).max()), "max_abs_prod": float(np.abs(dq[m]).max())}

        allm = np.ones(len(over), bool)
        acc = {"all": drops(allm), "composite": drops(A["comp"]), "short": drops(~A["comp"]),
               "n_attempts": int(len(over)), "share_overloaded": float(ov.mean()),
               "max_recon": self.max_recon, "ka_n": self.n_comp_ka, "ka_max_dev": self.max_comp_dev}
        ok = A["ok"]
        x, off, yy = over[ok], A["off0"][ok].astype(float), A["y"][ok]
        a, b = fit_offset_logit(yy, x, off)
        acc["realized"] = {"n": int(ok.sum()), "intercept": a, "drop": -b, "mean_y": float(yy.mean())}
        plants = {}
        for j, bb in enumerate(B_PLANTS):
            u = np.random.default_rng([int(seed), 2631, j]).random(len(x))
            ys = u < 1 / (1 + np.exp(-(off - bb * x)))
            plants[f"{bb:.2f}"] = -fit_offset_logit(ys, x, off)[1]
        acc["realized_plants"] = plants
        Gp = {k: np.concatenate(v) if v else np.array([]) for k, v in self.gap.items()}
        cal = np.array([W.calendar(int(dd)) for dd in Gp["D"]], np.int64)
        gr = gap_readout(Gp["L"], Gp["E"], Gp["D"], Gp["Q"], Gp["NEW"], Gp["PKB"], cal, float(W.PK0), DAYS)
        gr.pop("_per_event")
        gr["n_composite_attempts"] = int(len(Gp["L"]))
        return acc, gr


def world_readout(root, spec, seed, params):
    import resource
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    sets = dict(spec.get("set", {}))
    for k, v in sets.items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, v)
        assert getattr(W, k) == v, k
    assert R403B.base_kind(sets) == "rel", "world readouts run on the release base only"
    RB.assert_module(W)
    assert W.N_LEARNERS == 1500 and W.SIT_SCHED == 0 and W.RESP_PERSIST == 0 and W.COMPOSITE_CR == 1
    days = int(params["days"])
    w = W.build(seed)
    cap = None if params.get("nowrap") else _Capture(W, w)
    try:
        for _ in range(days):
            W.school_day(w)
    finally:
        if cap is not None:
            cap.uninstall()
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned, "disc": w.disc, "pK": w.pK,
             "correct": np.concatenate(w.log["correct"])}
    stats = {"took": {**{k: getattr(W, k) for k in REL}, "GAMMA_R": float(W.GAMMA_R), "PK0": float(W.PK0),
                      "SIT_SCHED": int(W.SIT_SCHED)}, "days": days}
    if cap is not None:
        stats["acc"], stats["gap"] = cap.results(seed)
        stats["calls"] = cap.calls
    stats["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def specs() -> dict:
    on = R403B.on_base_spec
    sp = {"REL": on({}), "INF": on({"set": {"FACT_G_STAB": 30.0}}),
          "R0OLD": {"set": {**REL, **R0OLD_SET}, "harness": dict(HARNESS)}}  # Amendment 1
    for x, v in GLV.items():
        sp[x] = on({"set": {"GAMMA_R": v}})
    for x, v in WLV.items():
        sp[x] = {"set": {**REL, "GAMMA_R": v}}
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(R115.PATCH, label="row115_slot_tau.patch (SLOT_TAU = .05, the literal)")
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        [j(WORLD, x, s) for x in ("WREL", "WG14", "WG20", "WG27") for s in SEEDS] + [j(WORLD, "WG0", s) for s in S8]
        + [j(NOWRAP, "WREL", s) for s in (0, 1)],
        [j(E19, x, s) for x in ["REL"] + list(GLV) for s in SEEDS] + [j(E19, "INF", s) for s in S8]
        + [j(E10R, x, s) for x in ["REL"] + list(GLV) for s in SEEDS],
        [j(E19, "R0OLD", s) for s in SEEDS],  # Amendment 1
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    print("all runs done; run report", flush=True)


def timing():
    """Seconds and peak memory of one captured world job (seed 0, WREL); prints nothing else."""
    setup()
    L = lab()
    t0 = time.time()
    _run(L, [L.job(WORLD, "edit", "WREL", 0, pythonpath=PYPATH)], None)
    r = L.load(WORLD, "edit", "WREL", [0], strict=True)[0]
    print(json.dumps({"seconds": round(r["seconds"], 1), "wall": round(time.time() - t0, 1),
                      "maxrss_mb": round(r["stats"]["maxrss_mb"]), "n_attempts": r["stats"]["acc"]["n_attempts"],
                      "n_composite_attempts": r["stats"]["gap"]["n_composite_attempts"]}))


# ------------------------------------------------------------------------------------------------ reading
def _load(L, ro, spec, seeds):
    r = L.load(ro, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (ro.name, spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _comp(recs, c, f):
    return [r["stats"]["comp"][c][f] for r in recs]


def _kept(keep, ro, spec, s):
    return json.loads((keep / ro / "edit" / spec / f"seed{s}.json").read_text())


def adv_level(x, v, recs, base_recs, comps):
    """Read A1 for one level against REL: per comparison, the change line, shift and reach; the level's line."""
    import numpy as np
    out, rec_ch, other, rev, moves = {}, [], [], [], []
    for c in comps:
        s = R108.summarise(_comp(recs, c, "g"), _comp(recs, c, "d"))
        b = R108.summarise(_comp(base_recs, c, "g"), _comp(base_recs, c, "d"))
        D = np.array(_comp(recs, c, "g")) - np.array(_comp(base_recs, c, "g"))
        sh, se = float(D.mean()), float(D.std(ddof=1) / math.sqrt(len(D)))
        reach = not np.array_equal(_comp(recs, c, "d"), _comp(base_recs, c, "d"))
        ln = R403B.change_line(f"GAMMA_R {v} {c}", b["primary"]["label"], s["primary"]["label"], head="ROW 26c:")
        e = {"settled": s["primary"]["settled"], "label": s["primary"]["label"], "sign_k3": s["primary"]["sign_k3"]}
        bb = {"settled": b["primary"]["settled"], "label": b["primary"]["label"], "sign_k3": b["primary"]["sign_k3"]}
        if ln.endswith("[RECOMMENDATION CHANGES]"):
            rec_ch.append(f"{c} ({b['primary']['label']} -> {s['primary']['label']})")
        elif " CHANGED (" in ln:
            other.append(c)
        adv_change = (bb["settled"] and e["settled"] and R403B._cls(e["label"]) != R403B._cls(bb["label"])) or (
            not bb["settled"] and R403B.reverses(bb, e))
        if not bb["settled"] and R403B.reverses(bb, e):
            rev.append(c)
        if se > 0 and abs(sh) >= R108.K * se:
            moves.append(f"{c} {sh:+.3f}")
        out[c] = {"g": s["g"], "se": s["se_g"], "I3": s["primary"]["I3"], "label": s["primary"]["label"],
                  "sign_k3": s["primary"]["sign_k3"], "sensitivity": s["sensitivity"], "base_label": b["primary"]["label"],
                  "base_g": b["g"], "shift": sh, "se_shift": se, "reaches": reach, "line": ln, "advice_change": bool(adv_change)}
    line = (f"ROW 26c GAMMA_R {v} (against REL): " + ("NO RECOMMENDATION CHANGES ON E1-E9" if not rec_ch else
                                                       "RECOMMENDATION CHANGES AT " + "; ".join(rec_ch)))
    if other:
        line += "; OTHER LABEL CHANGES AT " + ", ".join(other)
    if rev:
        line += "; SIGN REVERSES AT " + ", ".join(rev)
    if moves:
        line += "; MOVES AT 3 SE: " + ", ".join(moves)
    return {"comparisons": out, "lines": [out[c]["line"] for c in comps], "verdict": line}


def place(m, I3, band=HALFORD):
    lo, hi = band
    p = "INSIDE" if lo <= m <= hi else "ABOVE" if m > hi else "BELOW"
    ov = "(I3 OVERLAPS)" if I3[1] >= lo and I3[0] <= hi else "(I3 CLEAR)"
    return p, ov


def pk_rule(a):
    lo, hi = a["I3"]
    s = f"same-day share {a['mean']:.3f} [I3 {lo:.3f}, {hi:.3f}]"
    if hi < 0.5:
        return (f"ROW 26c PK0: MOST NEXT CHANCES FALL ON A LATER DAY ({s}); THE NEXT-SESSION MAPPING STANDS (PK0 .10 "
                "against Siegler & Stern's 0-.13)")
    if lo > 0.5:
        return (f"ROW 26c PK0: MOST NEXT CHANCES FALL ON THE SAME DAY ({s}); THE SAME-SESSION READING APPLIES TO THEM "
                "(PK0 .10 against .73-.80)")
    return f"ROW 26c PK0: SAME-DAY SHARE {a['mean']:.3f} [I3 {lo:.3f}, {hi:.3f}] NOT SEPARATED FROM ONE HALF AT 31 SEEDS"


def plant_gaps(s, seed, n=4000, horizon=DAYS, pk0=0.10):
    """A synthetic composite-attempt log with known discovery-to-next gaps; returns the readout inputs and the truth."""
    import numpy as np
    rng = np.random.default_rng([2632, int(seed), int(round(s * 100))])
    L, E, D, SUB, NEW, PKB, truth = [], [], [], [], [], [], []
    for j in range(n):
        li, e = j // 6, j % 6
        t0 = int(rng.integers(0, horizon - 1))
        tsub = float(rng.uniform(0.3, 0.7))
        for dd in sorted(rng.integers(0, t0 + 1, size=int(rng.integers(0, 4)))):  # filler before (same day: earlier)
            L.append(li), E.append(e), D.append(int(dd)), SUB.append(float(rng.uniform(0, tsub)) if dd == t0 else 0.5)
            NEW.append(False), PKB.append(0.0)
        L.append(li), E.append(e), D.append(t0), SUB.append(tsub), NEW.append(True), PKB.append(0.0)
        if rng.random() < s:
            nd, nsub = t0, float(rng.uniform(tsub + 0.01, 0.99))
        else:
            nd, nsub = t0 + 1 + int(rng.geometric(0.3)) - 1, 0.5
        if nd >= horizon:
            truth.append((False, -1, True))
            continue
        truth.append((nd == t0, nd - t0, False))
        L.append(li), E.append(e), D.append(nd), SUB.append(nsub), NEW.append(False), PKB.append(pk0)
        for dd in sorted(rng.integers(nd + 1, horizon + 2, size=int(rng.integers(0, 3)))):  # filler after
            if dd < horizon:
                L.append(li), E.append(e), D.append(int(dd)), SUB.append(0.5), NEW.append(False), PKB.append(0.3)
    D, SUB = np.array(D), np.array(SUB)
    order = np.lexsort((SUB, D))
    Q = np.empty(len(D), np.int64)
    Q[order] = np.arange(len(D))
    cal = D + 2 * (D // 5)
    return (np.array(L), np.array(E), D, Q, np.array(NEW), np.array(PKB), cal), truth


def report():
    import numpy as np
    agg = R26B.agg
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; report-only readings on the release base",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "seeds": SEEDS,
           "halford": {"band": HALFORD, "raw": HALFORD_RAW, "corrected": HALFORD_CORR}}
    # ---------------- advice floor
    adv = {x: _load(L, E19, x, SEEDS) for x in ["REL"] + list(GLV)}
    e10 = {x: _load(L, E10R, x, SEEDS) for x in ["REL"] + list(GLV)}
    inf = _load(L, E19, "INF", S8)
    rel, rel_by = adv["REL"], {r["seed"]: r for r in adv["REL"]}
    k26, k403 = R26B.KEEP, R403B.KEEP
    e19c = [f"E{i}" for i in (1, 2, 3, 6, 7, 8, 9)]
    FG0 = {"vs_26b_e19": {s: rel_by[s]["digest"] == _kept(k26, "rb-e19", "REL", s)["digest"]
                          and all(rel_by[s]["stats"]["comp"][c] == _kept(k26, "rb-e19", "REL", s)["stats"]["comp"][c] for c in e19c)
                          for s in SEEDS},
           "vs_403b_bc": {s: all(rel_by[s]["stats"]["comp"][c] == _kept(k403, "rb-bc", "REL", s)["stats"]["comp"][c]
                                 for c in ("E6", "E7", "E9")) for s in SEEDS},
           "vs_403b_e10": {r["seed"]: r["digest"] == _kept(k403, "rb-e10", "REL", r["seed"])["digest"]
                           and r["stats"]["comp"]["E10"] == _kept(k403, "rb-e10", "REL", r["seed"])["stats"]["comp"]["E10"]
                           for r in e10["REL"]}}
    FG0["pass"] = all(all(v.values()) for v in FG0.values())
    out["amendment_1_registered_FG0"] = FG0
    old = _load(L, E19, "R0OLD", SEEDS)  # Amendment 1: FG0 on rows 403b and 26b's base
    old_by = {r["seed"]: r for r in old}
    FG0 = {"vs_26b_e19": {s: old_by[s]["digest"] == _kept(k26, "rb-e19", "REL", s)["digest"]
                          and all(old_by[s]["stats"]["comp"][c] == _kept(k26, "rb-e19", "REL", s)["stats"]["comp"][c] for c in e19c)
                          for s in SEEDS},
           "vs_403b_bc": {s: all(old_by[s]["stats"]["comp"][c] == _kept(k403, "rb-bc", "REL", s)["stats"]["comp"][c]
                                 for c in ("E6", "E7", "E9")) for s in SEEDS},
           "vs_403b_e10": FG0["vs_403b_e10"],
           "base_reaches_beside": {c: any(old_by[s]["stats"]["comp"][c]["d"] != rel_by[s]["stats"]["comp"][c]["d"] for s in SEEDS)
                                    for c in ADV}}
    FG0["pass"] = all(all(v.values()) for k, v in FG0.items() if k != "base_reaches_beside")
    for r in old:
        if r["stats"]["gamma_took"] != [0.5] or any(t[kk] != {**REL, **R0OLD_SET}[kk] for t in r["stats"]["rel_took"] for kk in REL):
            FG0["pass"] = False
            FG0.setdefault("bad_took", []).append(r["seed"])
    bad = []
    want_g = {"REL": 0.5, "INF": 0.5, **GLV}
    for x, recs in list(adv.items()) + [(f"{x} e10", v) for x, v in e10.items()] + [("INF", inf)]:
        xs = x.split()[0]
        for r in recs:
            if r["stats"]["base_kind"] != "rel":
                bad.append(f"{x} seed {r['seed']}: base_kind {r['stats']['base_kind']}")
            for t in r["stats"]["rel_took"]:
                if any(t[kk] != vv for kk, vv in REL.items()):
                    bad.append(f"{x} seed {r['seed']}: took {t}")
            if r["stats"]["gamma_took"] != [want_g[xs]]:
                bad.append(f"{x} seed {r['seed']}: GAMMA_R {r['stats']['gamma_took']}")
    FG1 = {"bad": bad, "pass": not bad}
    fl2 = {}
    for c in ADV:
        b = R108.summarise(_comp(rel, c, "g"), _comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in _comp(rel, c, "g")], [-x for x in _comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 26c:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in _comp(rel, c, "g")], _comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    g7 = np.array(_comp(rel, "E7", "g")) - 0.30
    p1 = R108.summarise(g7, _comp(rel, "E7", "d"))["primary"]["label"]
    p2 = R108.summarise(-g7, [-x for x in _comp(rel, "E7", "d")])["primary"]["label"]
    fl2["E7 -.30 and negated"] = {"label": [p1, p2], "pass": p1 == "SETTLED FOR ADVICE: REFERENCE AHEAD"
                                  and p2 == "SETTLED FOR ADVICE: ARM AHEAD"}
    import copy as _copy
    plant = _copy.deepcopy(rel)
    for r in plant:
        r["stats"]["comp"]["E6"]["g"] += 0.10
    pl = adv_level("PLANT", "PLANT", plant, rel, ADV)
    sm = adv_level("SAME", "SAME", rel, rel, ADV)
    e6_nmd = R108.summarise(_comp(rel, "E6", "g"), _comp(rel, "E6", "d"))["primary"]["label"].endswith("NO MATERIAL DIFFERENCE")
    fl2["verdict machinery"] = {"plant_changes": [c for c, v in pl["comparisons"].items() if v["advice_change"]],
                                "same_changes": [c for c, v in sm["comparisons"].items() if v["advice_change"]],
                                "pass": ((not e6_nmd) or pl["comparisons"]["E6"]["advice_change"])
                                and not any(v["advice_change"] or v["shift"] != 0 for v in sm["comparisons"].values())}
    FG2 = {"plants": fl2, "pass": all(v["pass"] for v in fl2.values())}
    FG3 = {r["seed"]: all(r["stats"]["comp"][c] == rel_by[r["seed"]]["stats"]["comp"][c] for c in ADV) for r in inf}
    FG3 = {"seeds": FG3, "pass": all(FG3.values())}
    # ---------------- world floor
    world = {x: _load(L, WORLD, x, SEEDS if x != "WG0" else S8) for x in WLV}
    wby = {r["seed"]: r for r in world["WREL"]}
    nw = _load(L, NOWRAP, "WREL", [0, 1])
    FW1 = {r["seed"]: r["digest"] == wby[r["seed"]]["digest"] for r in nw}
    FW1 = {"seeds": FW1, "pass": all(FW1.values())}
    allw = [r for recs in world.values() for r in recs]
    FW2 = {"max_recon": max(r["stats"]["acc"]["max_recon"] for r in allw)}
    FW2["pass"] = FW2["max_recon"] <= 1e-12
    FW3 = {"min_n": min(r["stats"]["acc"]["ka_n"] for r in allw if r["stats"]["took"]["GAMMA_R"] > 0),
           "max_dev": max(r["stats"]["acc"]["ka_max_dev"] for r in allw),
           "composite_drop_by_level": {x: float(np.mean([r["stats"]["acc"]["composite"].get("raw", float("nan")) for r in recs]))
                                       for x, recs in world.items()}}
    FW3["pass"] = FW3["min_n"] > 0 and FW3["max_dev"] <= 1e-6
    fw4 = {}
    for bb in B_PLANTS:
        m = float(np.mean([r["stats"]["acc"]["realized_plants"][f"{bb:.2f}"] for r in world["WREL"] if r["seed"] in S8]))
        fw4[f"{bb:.2f}"] = {"mean_drop": m, "pass": abs(m - bb) <= 0.05 and (bb == 0 or m > 0)}
    FW4 = {"plants": fw4, "pass": all(v["pass"] for v in fw4.values())}
    g0 = [r["stats"]["acc"]["all"] for r in world["WG0"]]
    FW5 = {"max_abs_raw": max(a.get("max_abs_raw", 0.0) for a in g0), "max_abs_prod": max(a.get("max_abs_prod", 0.0) for a in g0),
           "n_overloaded": [a["n"] for a in g0]}
    FW5["pass"] = FW5["max_abs_raw"] == 0 and FW5["max_abs_prod"] == 0
    took_bad = []
    for x, recs in world.items():
        for r in recs:
            t = r["stats"]["took"]
            if any(t[kk] != vv for kk, vv in REL.items()) or t["GAMMA_R"] != WLV[x] or t["PK0"] != 0.10 or t["SIT_SCHED"] != 0:
                took_bad.append(f"{x} seed {r['seed']}: {t}")
            if r["stats"]["acc"]["all"]["n"] == 0:
                took_bad.append(f"{x} seed {r['seed']}: no overloaded attempt")
    FW6 = {"bad": took_bad, "pass": not took_bad}
    # ---------------- gap floor
    fp2 = {}
    for s in S_PLANTS:
        inp, truth = plant_gaps(s, 0)
        gr = gap_readout(*inp, 0.10, DAYS)
        pe = gr["_per_event"]
        tr = np.array([t[0] for t in truth]), np.array([t[1] for t in truth]), np.array([t[2] for t in truth])
        exact = (np.array_equal(pe["same"], tr[0]) and np.array_equal(pe["gap"], tr[1]) and np.array_equal(pe["cens"], tr[2]))
        fp2[f"{s:.1f}"] = {"share": gr["same_day_share"], "exact": bool(exact), "pk_ok": gr["pk_at_next_is_pk0"],
                           "pass": bool(exact) and abs(gr["same_day_share"] - s) <= 0.03 and gr["pk_at_next_is_pk0"]}
    for s, want in ((0.2, "LATER DAY"), (0.8, "SAME DAY")):
        sh = [gap_readout(*plant_gaps(s, k)[0], 0.10, DAYS)["same_day_share"] for k in range(31)]
        ln = pk_rule(agg(sh))
        fp2[f"rule at {s:.1f}"] = {"line": ln, "pass": want in ln}
    FP2 = {"plants": fp2, "pass": all(v["pass"] for v in fp2.values())}
    FP3 = {"bad": [f"{x} seed {r['seed']}" for x, recs in world.items() for r in recs if not r["stats"]["gap"]["pk_at_next_is_pk0"]]}
    FP3["pass"] = not FP3["bad"]
    FP4 = {"events": [r["stats"]["gap"]["n_events"] for r in world["WREL"]]}
    FP4["pass"] = min(FP4["events"]) > 0
    checks = {"FG0": FG0["pass"], "FG1": FG1["pass"], "FG2": FG2["pass"], "FG3": FG3["pass"], "FW1": FW1["pass"],
              "FW2": FW2["pass"], "FW3": FW3["pass"], "FW4": FW4["pass"], "FW5": FW5["pass"], "FW6": FW6["pass"],
              "FP2": FP2["pass"], "FP3": FP3["pass"], "FP4": FP4["pass"]}
    out["floor"] = {"FG0": FG0, "FG1": FG1, "FG2": FG2, "FG3": FG3, "FW1_FP1": FW1, "FW2": FW2, "FW3": FW3, "FW4": FW4,
                    "FW5": FW5, "FW6": FW6, "FP2": FP2, "FP3": FP3, "FP4": FP4, "checks": checks}
    failed = [c for c, v in checks.items() if not v]
    a1_ok = not any(c.startswith("FG") for c in failed)
    a2_ok = not any(c.startswith("FW") for c in failed)
    r2_ok = not any(c.startswith("FP") for c in failed) and "FW1" not in failed
    out["verdict"] = ("ROW 26c: FLOOR PASS" if not failed else f"ROW 26c: FLOOR FAIL: NOT READ ({', '.join(failed)})"
                      + ("; A1 WITHHELD" if not a1_ok else "") + ("; A2 WITHHELD" if not a2_ok else "")
                      + ("; READ 2 WITHHELD" if not r2_ok else ""))
    # ---------------- A1
    if a1_ok:
        a1 = {x: adv_level(x, GLV[x], adv[x], rel, ADV) for x in GLV}
        out["A1"] = a1
        out["A1_lines"] = [a1[x]["verdict"] for x in GLV]
        chg = {c: [str(GLV[x]) for x in GLV if a1[x]["comparisons"][c]["advice_change"]] for c in ADV}
        out["A1_advice_line"] = ("ROW 26c ADVICE: NO ADVICE LABEL CHANGES" if not any(chg.values()) else
                                 "ROW 26c ADVICE: " + "; ".join(f"{c} CHANGES AT GAMMA_R {', '.join(v)}" for c, v in chg.items() if v))
        base = {c: R108.summarise(_comp(rel, c, "g"), _comp(rel, c, "d")) for c in ADV}
        out["A1_base_REL"] = {c: {"g": base[c]["g"], "I3": base[c]["primary"]["I3"], "label": base[c]["primary"]["label"]}
                              for c in ADV}
        e10l = {}
        for x in GLV:
            blk = adv_level(x, GLV[x], e10[x], e10["REL"], ["E10"])["comparisons"]["E10"]
            e10l[x] = {**blk, "line": (f"ROW 26c GAMMA_R {GLV[x]} E10 (HELD OUT OF THE ADVICE): {blk['label']} "
                                       f"(g {blk['g']:+.4f}, shift {blk['shift']:+.4f})")}
        out["E10_beside"] = e10l
        b10 = R108.summarise(_comp(e10["REL"], "E10", "g"), _comp(e10["REL"], "E10", "d"))
        out["E10_REL"] = {"g": b10["g"], "label": b10["primary"]["label"]}
    # ---------------- A2
    if a2_ok:
        a2 = {}
        for x in ("WREL", "WG14", "WG20", "WG27"):
            recs = world[x]
            ar = agg([r["stats"]["acc"]["all"]["raw"] for r in recs])
            ap = agg([r["stats"]["acc"]["all"]["prod"] for r in recs])
            pr, orr = place(ar["mean"], ar["I3"])
            pp, op = place(ap["mean"], ap["I3"])
            v = WLV[x]
            beside = {}
            for part in ("all", "composite", "short"):
                for f in ("raw", "prod", "raw_weighted", "prod_weighted", "raw_median", "mean_overload", "n"):
                    vals = [r["stats"]["acc"][part].get(f) for r in recs]
                    if all(q is not None for q in vals):
                        beside[f"{part}.{f}"] = float(np.mean(vals))
            beside["share_overloaded"] = float(np.mean([r["stats"]["acc"]["share_overloaded"] for r in recs]))
            beside["realized_drop"] = agg([r["stats"]["acc"]["realized"]["drop"] for r in recs])
            beside["realized_intercept"] = float(np.mean([r["stats"]["acc"]["realized"]["intercept"] for r in recs]))
            a2[x] = {"gamma_r": v, "raw": ar, "prod": ap, "place_raw": pr, "place_prod": pp, "beside": beside,
                     "line": (f"ROW 26c GAMMA_R {v}: ACCURACY DROP PER ELEMENT OF OVERLOAD {ar['mean']:.3f} LOGITS OBSERVED "
                              f"[I3 {ar['I3'][0]:.3f}, {ar['I3'][1]:.3f}], {ap['mean']:.3f} ON PRODUCTION [I3 {ap['I3'][0]:.3f}, "
                              f"{ap['I3'][1]:.3f}]: OBSERVED {pr} HALFORD'S 1.4-2.7 {orr}; PRODUCTION {pp} HALFORD'S 1.4-2.7 {op}")}
        out["A2"] = a2

        def grp(key):
            g = {k: [str(a2[x]["gamma_r"]) for x in a2 if a2[x][key] == k] for k in ("INSIDE", "BELOW", "ABOVE")}
            return "; ".join(f"{k} AT {', '.join(v)}" for k, v in g.items() if v)
        out["A2_summary"] = (f"ROW 26c GAMMA_R DROP (against Halford et al. 2005 1.4-2.7 logits): OBSERVED {grp('place_raw')}; "
                             f"PRODUCTION {grp('place_prod')}")
    # ---------------- Read 2
    if r2_ok:
        r2 = {}
        for x in ("WREL", "WG14", "WG20", "WG27"):
            recs = world[x]
            gg = [r["stats"]["gap"] for r in recs]
            a = agg([q["same_day_share"] for q in gg])
            blk = {"same_day": a, "censored_share": float(np.mean([q["censored_share"] for q in gg])),
                   "n_events_mean": float(np.mean([q["n_events"] for q in gg])),
                   "bins": {b: float(np.mean([q["bins"][b] for q in gg])) for b, _, _ in BINS},
                   "ref_same_day_all_attempts": float(np.mean([q["ref_same_day_share_all_attempts"] for q in gg])),
                   "more_same_day_after_discovery": float(np.mean([q["mean_more_same_day_after_discovery"] for q in gg])),
                   "gap_school_q": {str(k): float(np.mean([q["gap_school_q"][str(k)] for q in gg if q["gap_school_q"]]))
                                    for k in (25, 50, 75, 90)},
                   "gap_calendar_q": {str(k): float(np.mean([q["gap_calendar_q"][str(k)] for q in gg if q["gap_calendar_q"]]))
                                      for k in (25, 50, 75, 90)},
                   "gap_school_mean": float(np.mean([q["gap_school_mean"] for q in gg])),
                   "gap_calendar_mean": float(np.mean([q["gap_calendar_mean"] for q in gg]))}
            blk["line"] = pk_rule(a) if x == "WREL" else f"beside, GAMMA_R {WLV[x]}: same-day share {a['mean']:.3f}"
            r2[x] = blk
        out["R2"] = r2
        out["R2_line"] = r2["WREL"]["line"]
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    md = ["# Row 26c: GAMMA_R on the advice and per element of overload; the gap from discovery to the next chance", "",
          f"commit {out['commit']}", "", out["verdict"], "", "Floor: " + json.dumps(out["floor"]["checks"]), ""]
    if "A1" in out:
        md += out["A1_lines"] + ["", out["A1_advice_line"], ""]
        md += ["| GAMMA_R | " + " | ".join(ADV) + " | E10 (held out) |", "|---|" + "---|" * (len(ADV) + 1)]
        md.append("| 0.5 (REL) | " + " | ".join(f"{out['A1_base_REL'][c]['g']:+.3f} {out['A1_base_REL'][c]['label'].replace('SETTLED FOR ADVICE: ', '')}"
                                               for c in ADV) + f" | {out['E10_REL']['g']:+.4f} |")
        for x in GLV:
            cs = out["A1"][x]["comparisons"]
            md.append(f"| {GLV[x]} | " + " | ".join(f"{cs[c]['g']:+.3f} ({cs[c]['shift']:+.3f}) {cs[c]['label'].replace('SETTLED FOR ADVICE: ', '')}"
                                                     for c in ADV) + f" | {out['E10_beside'][x]['g']:+.4f} |")
        md += [""] + [out["E10_beside"][x]["line"] for x in GLV] + [""]
    if "A2" in out:
        md += [v["line"] for v in out["A2"].values()] + [out["A2_summary"], ""]
    if "R2" in out:
        md += [out["R2_line"]] + [v["line"] for x, v in out["R2"].items() if x != "WREL"] + [""]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report, "timing": timing}[sys.argv[1]]()
