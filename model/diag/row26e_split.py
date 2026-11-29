"""
work queue row 26, part 5: split and the base. Row 26d (diag/row26d_gamma.py, README "Row 26 part 4")
found that (rows 55/188 H2-THR: R188_RED 2, R188_KNOWN 1, R188_TAU .25, R188_RED_C 4) moves E6 and E7 toward the
worked arm by .05-.11 SD at 3 SE, the opposite of the prior, and turns E7 at GAMMA_R .5 from REFERENCE AHEAD into NO
MATERIAL DIFFERENCE (g +.014 [I3 -.016, +.044]). Its suspected cause, removal of the 0.5 halving of an assisted
attempt's gain, was not separated from the redundancy load. Since then main put row 401's clock and C3-ND sleep form into
world.py and release_base.REL (WD_CLOCK 1, R401_CS 1, R401_T 13.649, R401_SIGMA 1, R401_RHO 0,
R401_TS 1.896, R401_IOTA 0, R401_TAU 0, R401_BRANCH 0). DEVELOPMENT EVIDENCE ON SPENT SEEDS: report-only
readings. Nothing here fits, adopts or changes a constant: constants.yaml, release_base.py and every pinned file
(world.py, patterns.py, the simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml,
target_registry.py) are untouched; constants are set per job on a clone (runtime overrides only), and the captures are
row 26c's runtime wrappers in the job's own process. No corpus is opened; spent seeds only (the same 31 as rows 26c and
26d; clone_lab asserts it in every job). This docstring is the pre-registration; the file is committed alone, before any
run of it.

HELD-OUT CHECK: as rows 26c and 26d (the same readouts, imported). No readout computes IAFM_theta (held out), P4, T1, P10
or any patterns.py statistic; holdout.yaml and shared/holdout.py are not opened. E10 is reproduction-only and held out of
the advice: printed beside, never read for a label or a split.

CODE: rows 26c and 26d's, imported, not copied: the advice jobs call row26c_gamma_pk_reads:adv_readout (row 403b's
rb_readout with GAMMA_R recorded at every design-world install); the parent reuses row 26c's adv_level, place, pk_rule,
plant_gaps, gap_readout, _Capture, _comp, _kept, _run and row 26b's agg. The one job function here, world_readout, is row
26d's with the base check widened to the two bases named below. Verdict lines built by row 26c's helpers carry its head
"ROW 26c"; they are printed with "ROW 26e" in its place (a text substitution, nothing else). Clone: lab/clone_lab.py
frozen at this commit, run from a git worktree at it (another session commits in the checkout), edit/ = HEAD +
diag/row115_slot_tau.patch (inert at default), as rows 403b, 26b, 26c, 26d. If main moves mid-run, the run finishes on this
commit and the README says so.

THE BASES (each GAMMA_R .5 unless a spec says otherwise).
  REL  = release_base.REL as committed (in).
  RD   = REL with two switches at world.py's defaults (WD_CLOCK 0, R401_CS 0; the other seven keys already
         equal world.py's defaults and are unused with the switches off): row 26d's current REL ('s
         release_base.REL, present, row 401 keys absent).
  N0   = REL with four keys at world.py's defaults (R188_RED 0, R188_KNOWN 0, R188_TAU 0.0, R188_RED_C 0.0):
         the current base without.
  H    = REL with R188_RED_C 0.0 only: removal of the halving with no redundancy load.

READING world.py (attempt, before writing this): has two code paths, both gated by R188_RED.
  (i) THE REDUNDANCY LOAD: `if R188_RED:` computes red = R188_RED_C x kstep x assist (kstep the known steps, counted by
      R188_KNOWN/R188_TAU), and `R188_RED == 2` adds red to the overload after capacity, which GAMMA_R multiplies.
  (ii) THE REMOVED HALVING: the short branch's `if R188_RED or R188_GAIN:` skips gain x 0.5 on every assisted short
      attempt, and the composite branch's `(not (R188_RED or R188_GAIN))` skips x 0.5 on an assisted attempt's
      automated components.
  So (ii) alone is expressible as a runtime override: H (R188_RED 2 with R188_RED_C 0) makes red = 0 x kstep x assist,
  exactly 0 (no draw in that block), so the overload is unchanged bit for bit while the halving is gone. (i) alone, the
  load WITH the halving kept, is NOT expressible: every value of R188_RED that turns the load on also removes the halving
  (both read its truth value); R188_GAIN's multiplier (1 - R188_RHO x clip(theta / L)) is not a constant 0.5 and also
  removes the halving; R55_WE/R55_GAIN's branch is not reached while R188_RED is on. A stateful object for R188_RED whose
  truth value changes between the two reads would be an edit of attempt()'s logic in disguise and is not used. It would
  need a clone edit of world.py (a pinned file), so it is not run. The split is therefore SEQUENTIAL:
    total  T = REL - N0 (whole effect on this base), per seed, paired;
    halving h = H - N0  (removing the halving, no load);
    load    l = REL - H (the redundancy load, given the halving already removed);
  T = h + l exactly, per seed (telescoping). The load's effect WITH the halving kept, and so any interaction between the
  parts, cannot be read; additivity cannot be tested, only the telescoping identity. That is reported, not assumed away.

PART A, THE ADVICE ON THE CURRENT REL (row 26c's A1 on this base). Specs REL, G14, G20, G27 (GAMMA_R .5, 1.4, 2.0, 2.7),
each on all 31 spent seeds, readouts "g26e-e19" (designs a (base, no_quitting), b, c; E1-E9) and "g26e-e10" (design d;
E10). Rule: row 108's (row 26c's adv_level, unchanged: g in learner SD, I3 = g +- 3 SE, margin .05 SD; .02 and .10
beside, deciding nothing; K 3); advice changes by row 403b's definitions (REL SETTLED and the level SETTLED in another
class, or REL OPEN and the level reverses its sign). Comparisons E1, E2, E3, E6, E7, E8, E9; E10 beside.
  A1 AGAINST REL AT .5: per level "ROW 26e: GAMMA_R <v> <c> UNCHANGED (<label>)" or "ROW 26e: GAMMA_R <v> <c> CHANGED
  (<REL's label> -> <X's label>) [tag]"; per level "ROW 26e GAMMA_R <v> (against REL): NO RECOMMENDATION CHANGES ON E1-E9
  | RECOMMENDATION CHANGES AT <c (old -> new)>; ..." with "; OTHER LABEL CHANGES AT ..", "; SIGN REVERSES AT ..", "; MOVES
  AT 3 SE: .."; advice line "ROW 26e ADVICE: NO ADVICE LABEL CHANGES" or "ROW 26e ADVICE: <c> CHANGES AT GAMMA_R <v>,
  ...; ..."; E10 beside "ROW 26e GAMMA_R <v> E10 (HELD OUT OF THE ADVICE): <label> (g <g>, shift <s>)".
  A2 AGAINST ROW 26d (effect at each GAMMA_R): at each level (.5, 1.4, 2.0, 2.7) row 26c's adv_level with this
  row's records as the level and row 26d's kept records at the same GAMMA_R (its REL, G14, G20, G27) as the reference,
  paired by seed: per comparison the shift, its SE, moves at 3 SE, whether reaches it (per-seed d bit-identical = DOES
  NOT REACH), and the label change. Lines "ROW 26e AGAINST ROW 26d AT GAMMA_R <v>: NO LABEL CHANGES ON E1-E9" or "ROW 26e
  AGAINST ROW 26d AT GAMMA_R <v>: <c> (<26d label> -> <26e label>)[ ADVICE CHANGE], ..." (with "; MOVES AT 3 SE:
  .."); then "ROW 26e AGAINST ROW 26d: NO ADVICE LABEL CHANGES" or "ROW 26e AGAINST ROW 26d: ADVICE LABEL CHANGES AT <c>
  (GAMMA_R <v>, ...); ..." (advice change as above, row 26d's label at that level in REL's place). E10 against row 26d
  beside.
  E7 AT .5 (reported only; no disclosure changes): "ROW 26e E7 ON THE CURRENT REL AT GAMMA_R .5: <label> (g <g> [I3 <lo>,
  <hi>]); ROW 26d'S BASE: <label>; ROW 26c'S BASE: SETTLED FOR ADVICE: REFERENCE AHEAD; DISCLOSES: OPEN, SIGN CLEAR".

PART B, THE SPLIT ON THE CURRENT REL AT GAMMA_R .5. Specs N0 and H on "g26e-e19", 31 seeds (REL's records from
part A). For E6 and E7 (the comparisons moved on row 26d), per seed g: T = g_REL - g_N0, h = g_H - g_N0, l = g_REL -
g_H; each part's mean, SE (SD / sqrt 31), I3 = +- 3 SE, and DIRECTION: "TOWARD THE WORKED ARM" if mean >= 3 SE (positive g
= the arm, worked-then-faded, ahead of problem solving), "AWAY FROM THE WORKED ARM" if mean <= -3 SE, else "NOT MOVED AT 3
SE". E1-E3, E8, E9 beside (shift and reach only).
  DECISION RULE, per comparison, applied in this order:
    1. |mean T| < 3 SE(T): "DOES NOT MOVE <c> AT 3 SE ON THIS BASE (SPLIT NOT READ)".
    2. h and l both move at 3 SE with opposite signs: "THE PARTS OPPOSE (<THE REMOVED HALVING | THE REDUNDANCY LOAD>
       LARGER)", larger by |mean|.
    3. D = sign(mean T) x (h - l) per seed (h - l = 2h - T: the halving's share of T beyond one half, x 2); mean D >= 3 SE(D):
       "THE REMOVED HALVING CARRIES MORE THAN HALF"; mean D <= -3 SE(D): "THE REDUNDANCY LOAD CARRIES MORE THAN HALF";
       else "NEITHER PART SHOWN TO CARRY MORE THAN HALF".
  VERDICT STRINGS: per comparison "ROW 26e SPLIT <c> AT GAMMA_R .5: <rule string> (TOTAL <T> [I3 lo, hi] <dir>;
  REMOVED HALVING <h> [I3] <dir>; REDUNDANCY LOAD GIVEN NO HALVING <l> [I3] <dir>; HALVING SHARE <h/T>)"; overall "ROW 26e
  SPLIT: E6 <rule string>; E7 <rule string>". Beside, deciding nothing: total on this base against row 26d's
  shift at .5 (on the base before: E6 +.061, E7 +.114), and each spec's labels by row 108's rule.

PART C, DOES REACH ROW 26c's WORLD READOUTS (the per-element cost, A2 of rows 26c/26d; the discovery gap, Read 2)?
World jobs "g26e-world" (W.build(seed), N 1500, the first 180 school days, row 26c's capture) WREL (REL, GAMMA_R .5) and
WRD (RD, GAMMA_R .5), 31 seeds each. REACH: WREL's digests against row 26d's kept WREL digests (the same GAMMA_R on the base
before). Line "ROW 26e REACHES THE WORLD READOUT: NO (digests equal to row 26d's at <n>/<n> jobs): THE
PER-ELEMENT COST AND THE DISCOVERY GAP STAND AS ROW 26d READ THEM" or "ROW 26e REACHES THE WORLD READOUT: YES (<k> of
<n> differ): RE-READ". Only if YES, the go() stage 3 runs WG14, WG20, WG27 (31 seeds), WG0 (seeds 0-7) and the no-wrapper
control (WREL seeds 0, 1) on REL, and the report reads them by row 26c's rules (head "ROW 26e"): per level "ROW 26e GAMMA_R
<v>: ACCURACY DROP PER ELEMENT OF OVERLOAD ...", "ROW 26e GAMMA_R DROP (against Halford et al. 2005 1.4-2.7 logits): ...",
and the gap rule "ROW 26e PK0: ..." on WREL with levels beside; each also against row 26d's reading (difference of seed
means, beside). If NO, nothing further runs and A2 / Read 2 are not re-read.

FLOOR (centres written before any run). A failure of an advice check (FG*) withholds A; of a split check (FB*) withholds
B; of a world check (FW*) withholds C's re-read (the reach line is still printed); of a gap check (FP*) withholds Read 2.
A failure is fixed only by a dated amendment committed before the read it affects; the registered verdict is reported
beside the amended one.
  FG0 REPRODUCTION ON ROW 26d's BASE AT GAMMA_R .5: spec RD on "g26e-e19" equals row 26d's kept "g26d-e19" REL records by
      digest and comps E1-E9 on all 31 seeds; on "g26e-e10" equals row 26d's kept "g26d-e10" REL records by digest and comp
      E10 on all 31; world spec WRD on "g26e-world" equals row 26d's kept "g26d-world" WREL records by digest and by the
      readout's accuracy and gap statistics (JSON text, sort_keys) on all 31. Every RD record took WD_CLOCK 0, R401_CS 0,
      every other REL key at REL's value, GAMMA_R .5. Centre: identical (the clock and sleep code is bit-identical off).
  FG0b THE CENTRE: release_base.REL carries nine keys at the values above and four; every REL, G14, G20,
      G27, INF advice record's rel_took (at every design-world install) and every REL world record's took carries them.
      Centre: all.
  FG1 BASE AND TOOK (rows 26c/26d's): every advice record on REL, G14, G20, G27, INF has rel_took = REL, base_kind "rel",
      and the GAMMA_R recorded at every install is the spec's.
  FG2 PLANTS on REL's own "g26e-e19" records (rows 26c/26d's): each SETTLED ARM or REFERENCE AHEAD comparison negated reads
      the opposite class tagged [RECOMMENDATION CHANGES]; +-.10 SD on E6 and E9 where NO MATERIAL DIFFERENCE read ARM AHEAD
      and REFERENCE AHEAD; E7's g minus .30 reads REFERENCE AHEAD and its negation ARM AHEAD; the verdict machinery names a
      planted E6 +.10 among the advice changes where REL's E6 is NO MATERIAL DIFFERENCE and gives REL against itself no
      change and no move; the against-26d machinery on row 26d's REL records against themselves gives no change, shift 0,
      reaches False.
  FG3 INERT, FAMILY-MATCHED: INF (FACT_G_STAB 30, fact path only) on "g26e-e19", seeds 0-7: E1-E9 comps bit-identical to
      REL's. Centre exactly 0.
  FB1 THE OVERRIDES TOOK: every N0 record's rel_took has four keys at world defaults and every other key at REL's
      value; every H record's has R188_RED_C 0.0 and every other key at REL's value; GAMMA_R .5 for both.
  FB2 EACH PART REACHES (a readout that moves): per-seed d differs between N0 and H at some seed on E6 or E7 (the halving
      took), and between H and REL (the load took). Centre: both reach.
  FB3 TELESCOPING: per seed |T - (h + l)| <= 1e-12 on E6 and E7.
  FB4 THE DECISION RULE, PLANTED (parent side, on the real N0 and REL records): with H's g replaced by N0 + f x (REL - N0)
      per seed, f = 1 reads HALVING MORE THAN HALF, f = 0 LOAD MORE THAN HALF, f = .5 NEITHER (where rule 1 lets the split
      be read; on a comparison where it does not, a planted total of +.10 SD per seed is added to REL first); and with
      h = +2T, l = -T planted, THE PARTS OPPOSE (THE REMOVED HALVING LARGER).
  FW1 THE CAPTURE IS INERT (only if stage 3 runs): "g26e-world-nowrap" equals the captured run by digest, WREL seeds 0, 1.
  FW2 max |recomputed P - recorded P| <= 1e-12 in every world job. FW3 on composite overloaded attempts the logit change
      equals +GAMMA_R x overload to 1e-6, at least one such attempt a job. FW4 on WREL seeds 0-7 the realized regression
      recovers planted b 0, .5, 1.4, 2.7 within .05. FW5 (only if stage 3 runs) at GAMMA_R 0 the drop is exactly 0. FW6
      every REL world record ran on REL with the spec's GAMMA_R, PK0 .10, SIT_SCHED 0, and has an overloaded attempt.
  FP2 PLANTED GAPS (row 26c's, parent side) at s 0, .2, .8, 1 and the rule at .2/.8; FP3 pK before every found next
      attempt equals PK0; FP4 every WREL seed has a discovery event.
  VERDICT: "ROW 26e: FLOOR PASS" or "ROW 26e: FLOOR FAIL: NOT READ (<checks>)" with "; A WITHHELD", "; B WITHHELD", "; C
  WITHHELD", "; READ 2 WITHHELD" as they apply.

PRIORS (before any run). A: re-times item and fact memory (the clock, and a sleep step whose share fades over about
1.9 days), so it may reach every comparison, most likely the spaced-retrieval ones (E1-E3) and E9; size unknown; no advice
change expected. B: row 26d's suspicion, the removed halving moves E6 and E7 toward the worked arm (h > 0) and the load
away from it (l <= 0), so the halving carries more than half; that is the expectation, not a certainty (the load is after
capacity, times GAMMA_R .5, on worked steps already known). C: reaches the world readout (school_day runs on the
clock and the fact engine's fast term changes); the per-element cost is mechanical (GAMMA_R x overload) and should stay
near .36 observed / .48 production at .5; the same-day share near .30.

COMPUTE AND PLACEMENT (section 11; local only, no rented machine). Measured on the
current REL by a timing smoke run before this commit (one job each, seed 0, a throwaway lab; seconds and memory only, no
readout looked at; disclosed): world 34.8 s, 703 MB; e19 60.2 s; e10 0.5 s.
  | job                                    | n           | measured s/job | peak memory               | source                              | device                    | limit                 |
  | g26e-world (180 days, N 1500, capture)  | 62 (+101)   | 34.8           | 703 MB                    | timing smoke (this row, pre-commit) | local, 4 workers, nice 10 | bash cgroup 13,674 MB |
  | g26e-world-nowrap                       | (2)         | 30.2           | 190 MB                    | diag/out/row26c/timing.json         | same                      | same                  |
  | g26e-e19 (designs a, a, b, c)           | 225         | 60.2           | about 140 MB (row 403b's) | timing smoke (this row, pre-commit) | same                      | same                  |
  | g26e-e10 (design d)                     | 155         | 0.5            | about 140 MB (row 403b's) | timing smoke (this row, pre-commit) | same                      | same                  |
  (parentheses: stage 3, only if reaches the world.) Projected wall: (62 x 34.8 + 225 x 60.2 + 155 x 0.5) / 4 =
  about 66 min, plus stage 3 (101 x 34.8 + 2 x 30.2) / 4 = about 15 min; x1.2: about 97 min in all. Peak 4 x 703 MB =
  2.8 GB against 13,674 MB. Local is the only measured device and fits with a wide margin; a CPU-bound numpy job gains
  nothing from a GPU. Stages: (1) world WREL, WRD; (2) advice; (3) world rest, if reaches. Launched detached with a
  tracked watcher (pgrep loop, sleep 120, timeout 7200000, restarted at its limit until done), resumable (per-job records
  are the checkpoint). Per-seed records stay in the scratch; aggregates only in diag/out/row26e/ (report.json, report.md,
  timing.json).

  Seen before this commit: rows 26c and 26d's committed reports; world.py's attempt() (the R188 paths) and the R401 and
  WD_CLOCK defaults; release_base.REL; the timing smoke's seconds and memory. No job of this script has run.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row26e_split.py setup | go [hours] | report | timing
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
import row403b_open_cells as R403B  # noqa: E402
import row26b_constant_reads as R26B  # noqa: E402
import row26c_gamma_pk_reads as R26C  # noqa: E402  (row 26c's readouts and reading code, reused)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row26e" / "lab"
KEEP = _paths.scratch_root() / "row26e" / "records"
KEEP26D = _paths.scratch_root() / "row26d" / "records"
OUT = HERE / "out" / "row26e"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31 and SEEDS == R26C.SEEDS
S8 = SEEDS[:8]
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
ADV = R26C.ADV
DAYS = R26C.DAYS
BASE_D0011 = {"R188_RED": 2, "R188_KNOWN": 1, "R188_TAU": 0.25, "R188_RED_C": 4.0}
BASE_D0011_OFF = {"R188_RED": 0, "R188_KNOWN": 0, "R188_TAU": 0.0, "R188_RED_C": 0.0}
BASE_D0012 = {"WD_CLOCK": 1, "R401_CS": 1, "R401_T": 13.649, "R401_SIGMA": 1.0, "R401_RHO": 0.0, "R401_TS": 1.896,
         "R401_IOTA": 0.0, "R401_TAU": 0.0, "R401_BRANCH": 0}
BASE_D0012_OFF = {"WD_CLOCK": 0, "R401_CS": 0}  # the other seven equal world.py's defaults (release_base.differs_from_world)
H_SET = {"R188_RED_C": 0.0}
SPLIT = ["E6", "E7"]
E19 = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e19"}, name="g26e-e19")
E10R = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e10", "e10": True}, name="g26e-e10")
WORLD = Readout.custom("row26e_split:world_readout", {"days": DAYS}, name="g26e-world")
NOWRAP = Readout.custom("row26e_split:world_readout", {"days": DAYS, "nowrap": True}, name="g26e-world-nowrap")
GLV = R26C.GLV
WLV = R26C.WLV
LEV = {"REL": 0.5, **GLV}
W26D = {"REL": "WREL", **{x: x for x in WLV}}


# ------------------------------------------------------------------------------------------------ job side
def world_readout(root, spec, seed, params):
    """Row 26d's world_readout with the base check widened: the current REL (assert_module) or row 26d's base (RD)."""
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
    if R403B.base_kind(sets) == "rel":
        RB.assert_module(W)
    else:
        want = {**REL, **BASE_D0012_OFF}
        bad = {k: getattr(W, k) for k, v in want.items() if getattr(W, k) != v}
        assert not bad, ("neither the release base nor row 26d's base", bad)
    assert W.N_LEARNERS == 1500 and W.SIT_SCHED == 0 and W.RESP_PERSIST == 0 and W.COMPOSITE_CR == 1
    days = int(params["days"])
    w = W.build(seed)
    cap = None if params.get("nowrap") else R26C._Capture(W, w)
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
    assert all(REL.get(k) == v for k, v in {**BASE_D0011, **BASE_D0012}.items()), "release_base.REL is not "
    wd = RB.world_defaults()
    assert all(wd[k] == v for k, v in BASE_D0012_OFF.items()) and all(wd[k] == REL[k] for k in BASE_D0012 if k not in BASE_D0012_OFF)
    assert all(wd[k] == v for k, v in BASE_D0011_OFF.items())
    sp = {"REL": on({}), "INF": on({"set": {"FACT_G_STAB": 30.0}}),
          "RD": {"set": {**REL, **BASE_D0012_OFF}, "harness": dict(HARNESS)},
          "N0": {"set": {**REL, **BASE_D0011_OFF}, "harness": dict(HARNESS)},
          "H": {"set": {**REL, **H_SET}, "harness": dict(HARNESS)},
          "WRD": {"set": {**REL, **BASE_D0012_OFF, "GAMMA_R": 0.5}}}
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


def _kept26d(ro, spec, s):
    return R26C._kept(KEEP26D, ro, spec, s)


def world_reaches(L) -> tuple[int, int]:
    """(number of WREL seeds whose digest differs from row 26d's kept WREL, number compared)."""
    recs = L.load(WORLD, "edit", "WREL", SEEDS, strict=True)
    assert len(recs) == len(SEEDS)
    diff = sum(r["digest"] != _kept26d("g26d-world", "WREL", r["seed"])["digest"] for r in recs)
    return diff, len(recs)


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        lambda: [j(WORLD, x, s) for x in ("WREL", "WRD") for s in SEEDS],
        lambda: ([j(E19, x, s) for x in ["REL", "RD", "N0", "H"] + list(GLV) for s in SEEDS] + [j(E19, "INF", s) for s in S8]
                 + [j(E10R, x, s) for x in ["REL", "RD"] + list(GLV) for s in SEEDS]),
        lambda: ([j(WORLD, x, s) for x in ("WG14", "WG20", "WG27") for s in SEEDS] + [j(WORLD, "WG0", s) for s in S8]
                 + [j(NOWRAP, "WREL", s) for s in (0, 1)]) if world_reaches(L)[0] else [],
    ]
    for i, mk in enumerate(stages):
        t0 = time.time()
        jobs = mk()
        if not jobs:
            print(f"stage {i + 1}: nothing to run (does not reach the world readout)", flush=True)
            continue
        if not R26C._run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    print("all runs done; run report", flush=True)


def timing():
    """timing.json: per readout and spec, n, mean and max seconds and peak memory, from the records."""
    import numpy as np
    L = lab()
    out = {}
    for ro, sps in ((WORLD, list(WLV) + ["WRD"]), (NOWRAP, ["WREL"]), (E19, ["REL", "RD", "N0", "H", "INF"] + list(GLV)),
                    (E10R, ["REL", "RD"] + list(GLV))):
        for sp in sps:
            rs = L.load(ro, "edit", sp, SEEDS)
            if not rs:
                continue
            sec = [r["seconds"] for r in rs]
            mem = [r["stats"].get("maxrss_mb") for r in rs if r["stats"].get("maxrss_mb") is not None]
            out[f"{ro.name}/{sp}"] = {"n": len(rs), "mean_s": round(float(np.mean(sec)), 1), "max_s": round(max(sec), 1),
                                      "peak_mb": round(max(mem)) if mem else None}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "timing.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


# ------------------------------------------------------------------------------------------------ reading
def _load(L, ro, spec, seeds):
    return R26C._load(L, ro, spec, seeds)


def _js(x):
    return json.dumps(x, sort_keys=True, default=str)


def _e(s):
    return s.replace("ROW 26c", "ROW 26e")


def _short(lb):
    return lb.replace("SETTLED FOR ADVICE: ", "").replace("OPEN: SIGN CLEAR, SIZE NOT SETTLED", "open, sign clear")


def _part(x):
    import numpy as np
    x = np.asarray(x, float)
    m, se = float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))
    k = R108.K
    d = ("TOWARD THE WORKED ARM" if se > 0 and m >= k * se else "AWAY FROM THE WORKED ARM" if se > 0 and m <= -k * se
         else "NOT MOVED AT 3 SE")
    return {"mean": m, "se": se, "I3": [m - k * se, m + k * se], "dir": d, "moves": d != "NOT MOVED AT 3 SE"}


def split_rule(c, gN, gH, gR):
    """Part B's registered decision rule on per-seed g arrays for N0, H, REL."""
    import numpy as np
    gN, gH, gR = (np.asarray(a, float) for a in (gN, gH, gR))
    T, h, l = gR - gN, gH - gN, gR - gH
    pT, ph, pl = _part(T), _part(h), _part(l)
    k = R108.K
    D = np.sign(pT["mean"]) * (h - l)
    pD = {"mean": float(D.mean()), "se": float(D.std(ddof=1) / math.sqrt(len(D)))}
    if not pT["moves"]:
        rule = f"DOES NOT MOVE {c} AT 3 SE ON THIS BASE (SPLIT NOT READ)"
    elif ph["moves"] and pl["moves"] and np.sign(ph["mean"]) != np.sign(pl["mean"]):
        rule = ("THE PARTS OPPOSE (" + ("THE REMOVED HALVING" if abs(ph["mean"]) >= abs(pl["mean"]) else "THE REDUNDANCY LOAD")
                + " LARGER)")
    elif pD["se"] > 0 and pD["mean"] >= k * pD["se"]:
        rule = "THE REMOVED HALVING CARRIES MORE THAN HALF"
    elif pD["se"] > 0 and pD["mean"] <= -k * pD["se"]:
        rule = "THE REDUNDANCY LOAD CARRIES MORE THAN HALF"
    else:
        rule = "NEITHER PART SHOWN TO CARRY MORE THAN HALF"
    share = ph["mean"] / pT["mean"] if pT["mean"] != 0 else float("nan")
    f = lambda p: f"{p['mean']:+.3f} [I3 {p['I3'][0]:+.3f}, {p['I3'][1]:+.3f}] {p['dir']}"  # noqa: E731
    line = (f"ROW 26e SPLIT {c} AT GAMMA_R .5: {rule} (TOTAL {f(pT)}; REMOVED HALVING {f(ph)}; REDUNDANCY LOAD GIVEN "
            f"NO HALVING {f(pl)}; HALVING SHARE {share:.2f})")
    return {"rule": rule, "T": pT, "h": ph, "l": pl, "D": pD, "share": share, "line": line,
            "telescoping_max": float(np.abs(T - (h + l)).max())}


def report():
    import numpy as np
    agg = R26B.agg
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; report-only readings on the release base",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "RD_keys": BASE_D0012_OFF,
           "N0_keys": BASE_D0011_OFF, "H_keys": H_SET, "seeds": SEEDS}
    adv = {x: _load(L, E19, x, SEEDS) for x in ["REL", "RD", "N0", "H"] + list(GLV)}
    e10 = {x: _load(L, E10R, x, SEEDS) for x in ["REL", "RD"] + list(GLV)}
    inf = _load(L, E19, "INF", S8)
    wrel = _load(L, WORLD, "WREL", SEEDS)
    wrd = _load(L, WORLD, "WRD", SEEDS)
    ndiff, ncmp = world_reaches(L)
    reach_world = ndiff > 0
    world = {"WREL": wrel}
    if reach_world:
        for x in WLV:
            if x != "WREL":
                world[x] = _load(L, WORLD, x, SEEDS if x != "WG0" else S8)
    rel, rel_by = adv["REL"], {r["seed"]: r for r in adv["REL"]}
    rd_by = {r["seed"]: r for r in adv["RD"]}
    k26d = {x: [_kept26d("g26d-e19", x, s) for s in SEEDS] for x in LEV}
    k26d10 = {x: [_kept26d("g26d-e10", x, s) for s in SEEDS] for x in LEV}
    e19c = [f"E{i}" for i in (1, 2, 3, 6, 7, 8, 9)]
    acc_gap = lambda r: _js({"acc": r["stats"].get("acc"), "gap": r["stats"].get("gap")})  # noqa: E731
    # ---------------- FG0
    FG0 = {"e19_vs_26d": {s: rd_by[s]["digest"] == _kept26d("g26d-e19", "REL", s)["digest"]
                          and all(rd_by[s]["stats"]["comp"][c] == _kept26d("g26d-e19", "REL", s)["stats"]["comp"][c] for c in e19c)
                          for s in SEEDS},
           "e10_vs_26d": {r["seed"]: r["digest"] == _kept26d("g26d-e10", "REL", r["seed"])["digest"]
                          and r["stats"]["comp"]["E10"] == _kept26d("g26d-e10", "REL", r["seed"])["stats"]["comp"]["E10"]
                          for r in e10["RD"]},
           "world_vs_26d": {r["seed"]: r["digest"] == _kept26d("g26d-world", "WREL", r["seed"])["digest"]
                            and acc_gap(r) == acc_gap(_kept26d("g26d-world", "WREL", r["seed"])) for r in wrd}}
    want_rd = {**REL, **BASE_D0012_OFF}
    took_rd = []
    for r in adv["RD"] + e10["RD"]:
        if r["stats"]["gamma_took"] != [0.5] or any(t[k] != want_rd[k] for t in r["stats"]["rel_took"] for k in REL):
            took_rd.append(f"advice seed {r['seed']}")
    for r in wrd:
        t = r["stats"]["took"]
        if t["GAMMA_R"] != 0.5 or any(t[k] != want_rd[k] for k in REL):
            took_rd.append(f"world seed {r['seed']}")
    FG0["took_bad"] = took_rd
    FG0["pass"] = all(all(v.values()) for k, v in FG0.items() if k != "took_bad") and not took_rd
    # ---------------- FG0b (the centre: taken)
    cen = {**BASE_D0011, **BASE_D0012}
    b_bad = [] if all(REL.get(k) == v for k, v in cen.items()) else ["release_base.REL"]
    for x in ["REL", "INF"] + list(GLV):
        for r in (adv.get(x) or inf) + (e10.get(x) or []):
            if any(t.get(k) != v for t in r["stats"]["rel_took"] for k, v in cen.items()):
                b_bad.append(f"{x} seed {r['seed']}")
    for x, recs in world.items():
        for r in recs:
            if any(r["stats"]["took"].get(k) != v for k, v in cen.items()):
                b_bad.append(f"{x} seed {r['seed']}")
    FG0b = {"bad": b_bad, "pass": not b_bad}
    # ---------------- FG1
    bad = []
    want_g = {"REL": 0.5, "INF": 0.5, **GLV}
    for x, recs in [(x, adv[x]) for x in ["REL"] + list(GLV)] + [(f"{x} e10", e10[x]) for x in ["REL"] + list(GLV)] + [("INF", inf)]:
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
    # ---------------- FG2 (rows 26c/26d's plants, on this row's REL records)
    fl2 = {}
    for c in ADV:
        b = R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in R26C._comp(rel, c, "g")], [-x for x in R26C._comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 26e:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in R26C._comp(rel, c, "g")], R26C._comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    g7 = np.array(R26C._comp(rel, "E7", "g")) - 0.30
    p1 = R108.summarise(g7, R26C._comp(rel, "E7", "d"))["primary"]["label"]
    p2 = R108.summarise(-g7, [-x for x in R26C._comp(rel, "E7", "d")])["primary"]["label"]
    fl2["E7 -.30 and negated"] = {"label": [p1, p2], "pass": p1 == "SETTLED FOR ADVICE: REFERENCE AHEAD"
                                  and p2 == "SETTLED FOR ADVICE: ARM AHEAD"}
    import copy as _copy
    plant = _copy.deepcopy(rel)
    for r in plant:
        r["stats"]["comp"]["E6"]["g"] += 0.10
    pl = R26C.adv_level("PLANT", "PLANT", plant, rel, ADV)
    sm = R26C.adv_level("SAME", "SAME", rel, rel, ADV)
    e6_nmd = R108.summarise(R26C._comp(rel, "E6", "g"), R26C._comp(rel, "E6", "d"))["primary"]["label"].endswith("NO MATERIAL DIFFERENCE")
    fl2["verdict machinery"] = {"plant_changes": [c for c, v in pl["comparisons"].items() if v["advice_change"]],
                                "same_changes": [c for c, v in sm["comparisons"].items() if v["advice_change"]],
                                "pass": ((not e6_nmd) or pl["comparisons"]["E6"]["advice_change"])
                                and not any(v["advice_change"] or v["shift"] != 0 for v in sm["comparisons"].values())}
    s26 = R26C.adv_level("SAME26d", "SAME26d", k26d["REL"], k26d["REL"], ADV)
    fl2["against-26d machinery"] = {"pass": not any(v["advice_change"] or v["shift"] != 0 or v["reaches"]
                                                    or " CHANGED (" in v["line"] for v in s26["comparisons"].values())}
    FG2 = {"plants": fl2, "pass": all(v["pass"] for v in fl2.values())}
    FG3 = {r["seed"]: all(r["stats"]["comp"][c] == rel_by[r["seed"]]["stats"]["comp"][c] for c in ADV) for r in inf}
    FG3 = {"seeds": FG3, "pass": all(FG3.values())}
    # ---------------- FB (the split)
    fb1 = []
    for x, want in (("N0", {**REL, **BASE_D0011_OFF}), ("H", {**REL, **H_SET})):
        for r in adv[x]:
            if r["stats"]["gamma_took"] != [0.5] or any(t.get(k) != v for t in r["stats"]["rel_took"] for k, v in want.items()):
                fb1.append(f"{x} seed {r['seed']}")
    FB1 = {"bad": fb1, "pass": not fb1}
    d_of = lambda x, c: R26C._comp(adv[x], c, "d")  # noqa: E731
    FB2 = {"halving_reaches": {c: not np.array_equal(d_of("N0", c), d_of("H", c)) for c in SPLIT},
           "load_reaches": {c: not np.array_equal(d_of("H", c), d_of("REL", c)) for c in SPLIT}}
    FB2["pass"] = any(FB2["halving_reaches"].values()) and any(FB2["load_reaches"].values())
    gs = {x: {c: R26C._comp(adv[x], c, "g") for c in ADV} for x in ("N0", "H", "REL")}
    sp = {c: split_rule(c, gs["N0"][c], gs["H"][c], gs["REL"][c]) for c in SPLIT}
    FB3 = {"max": max(v["telescoping_max"] for v in sp.values())}
    FB3["pass"] = FB3["max"] <= 1e-12
    fb4 = {}
    for c in SPLIT:
        gN, gR = np.array(gs["N0"][c]), np.array(gs["REL"][c])
        if not sp[c]["T"]["moves"]:
            gR = gR + 0.10  # a planted total of +.10 SD per seed beyond own
        for f, want in ((1.0, "THE REMOVED HALVING CARRIES MORE THAN HALF"), (0.0, "THE REDUNDANCY LOAD CARRIES MORE THAN HALF"),
                        (0.5, "NEITHER PART SHOWN TO CARRY MORE THAN HALF")):
            r = split_rule(c, gN, gN + f * (gR - gN), gR)["rule"]
            fb4[f"{c} f={f}"] = {"rule": r, "pass": r == want}
        T = gR - gN
        r = split_rule(c, gN, gN + 2 * T, gN + T)["rule"]
        fb4[f"{c} oppose"] = {"rule": r, "pass": r == "THE PARTS OPPOSE (THE REMOVED HALVING LARGER)"}
    FB4 = {"plants": fb4, "pass": all(v["pass"] for v in fb4.values())}
    # ---------------- world floor (row 26c's), on what ran
    wby = {r["seed"]: r for r in wrel}
    allw = [r for recs in world.values() for r in recs]
    FW = {}
    if reach_world:
        nw = _load(L, NOWRAP, "WREL", [0, 1])
        FW["FW1"] = {"seeds": {r["seed"]: r["digest"] == wby[r["seed"]]["digest"] for r in nw}}
        FW["FW1"]["pass"] = all(FW["FW1"]["seeds"].values())
    FW["FW2"] = {"max_recon": max(r["stats"]["acc"]["max_recon"] for r in allw)}
    FW["FW2"]["pass"] = FW["FW2"]["max_recon"] <= 1e-12
    FW["FW3"] = {"min_n": min(r["stats"]["acc"]["ka_n"] for r in allw if r["stats"]["took"]["GAMMA_R"] > 0),
                 "max_dev": max(r["stats"]["acc"]["ka_max_dev"] for r in allw)}
    FW["FW3"]["pass"] = FW["FW3"]["min_n"] > 0 and FW["FW3"]["max_dev"] <= 1e-6
    fw4 = {}
    for bb in R26C.B_PLANTS:
        m = float(np.mean([r["stats"]["acc"]["realized_plants"][f"{bb:.2f}"] for r in wrel if r["seed"] in S8]))
        fw4[f"{bb:.2f}"] = {"mean_drop": m, "pass": abs(m - bb) <= 0.05 and (bb == 0 or m > 0)}
    FW["FW4"] = {"plants": fw4, "pass": all(v["pass"] for v in fw4.values())}
    if reach_world:
        g0 = [r["stats"]["acc"]["all"] for r in world["WG0"]]
        FW["FW5"] = {"max_abs_raw": max(a.get("max_abs_raw", 0.0) for a in g0),
                     "max_abs_prod": max(a.get("max_abs_prod", 0.0) for a in g0)}
        FW["FW5"]["pass"] = FW["FW5"]["max_abs_raw"] == 0 and FW["FW5"]["max_abs_prod"] == 0
    took_bad = []
    for x, recs in world.items():
        for r in recs:
            t = r["stats"]["took"]
            if any(t[kk] != vv for kk, vv in REL.items()) or t["GAMMA_R"] != WLV[x] or t["PK0"] != 0.10 or t["SIT_SCHED"] != 0:
                took_bad.append(f"{x} seed {r['seed']}: {t}")
            if r["stats"]["acc"]["all"]["n"] == 0:
                took_bad.append(f"{x} seed {r['seed']}: no overloaded attempt")
    FW["FW6"] = {"bad": took_bad, "pass": not took_bad}
    # ---------------- gap floor (row 26c's)
    fp2 = {}
    for s in R26C.S_PLANTS:
        inp, truth = R26C.plant_gaps(s, 0)
        gr = R26C.gap_readout(*inp, 0.10, DAYS)
        pe = gr["_per_event"]
        tr = np.array([t[0] for t in truth]), np.array([t[1] for t in truth]), np.array([t[2] for t in truth])
        exact = (np.array_equal(pe["same"], tr[0]) and np.array_equal(pe["gap"], tr[1]) and np.array_equal(pe["cens"], tr[2]))
        fp2[f"{s:.1f}"] = {"share": gr["same_day_share"], "exact": bool(exact),
                           "pass": bool(exact) and abs(gr["same_day_share"] - s) <= 0.03 and gr["pk_at_next_is_pk0"]}
    for s, want in ((0.2, "LATER DAY"), (0.8, "SAME DAY")):
        sh = [R26C.gap_readout(*R26C.plant_gaps(s, k)[0], 0.10, DAYS)["same_day_share"] for k in range(31)]
        fp2[f"rule at {s:.1f}"] = {"line": _e(R26C.pk_rule(agg(sh))), "pass": want in R26C.pk_rule(agg(sh))}
    FP2 = {"plants": fp2, "pass": all(v["pass"] for v in fp2.values())}
    FP3 = {"bad": [f"{x} seed {r['seed']}" for x, recs in world.items() for r in recs if not r["stats"]["gap"]["pk_at_next_is_pk0"]]}
    FP3["pass"] = not FP3["bad"]
    FP4 = {"events_min": min(r["stats"]["gap"]["n_events"] for r in wrel)}
    FP4["pass"] = FP4["events_min"] > 0
    checks = {"FG0": FG0["pass"], "FG0b": FG0b["pass"], "FG1": FG1["pass"], "FG2": FG2["pass"], "FG3": FG3["pass"],
              "FB1": FB1["pass"], "FB2": FB2["pass"], "FB3": FB3["pass"], "FB4": FB4["pass"],
              **{k: v["pass"] for k, v in FW.items()}, "FP2": FP2["pass"], "FP3": FP3["pass"], "FP4": FP4["pass"]}
    out["floor"] = {"FG0": FG0, "FG0b": FG0b, "FG1": FG1, "FG2": FG2, "FG3": FG3, "FB1": FB1, "FB2": FB2, "FB3": FB3,
                    "FB4": FB4, **FW, "FP2": FP2, "FP3": FP3, "FP4": FP4, "checks": checks}
    failed = [c for c, v in checks.items() if not v]
    a_ok = not any(c.startswith("FG") for c in failed)
    b_ok = a_ok and not any(c.startswith("FB") for c in failed)
    c_ok = not any(c.startswith("FW") for c in failed)
    r2_ok = c_ok and not any(c.startswith("FP") for c in failed)
    out["verdict"] = ("ROW 26e: FLOOR PASS" if not failed else f"ROW 26e: FLOOR FAIL: NOT READ ({', '.join(failed)})"
                      + ("; A WITHHELD" if not a_ok else "") + ("; B WITHHELD" if not b_ok else "")
                      + ("; C WITHHELD" if not c_ok else "") + ("; READ 2 WITHHELD" if not r2_ok else ""))
    out["world_reach_line"] = (f"ROW 26e REACHES THE WORLD READOUT: NO (digests equal to row 26d's at {ncmp}/{ncmp} jobs): "
                               "THE PER-ELEMENT COST AND THE DISCOVERY GAP STAND AS ROW 26d READ THEM" if not reach_world else
                               f"ROW 26e REACHES THE WORLD READOUT: YES ({ndiff} of {ncmp} differ): RE-READ")
    # ---------------- A
    if a_ok:
        a1 = {x: R26C.adv_level(x, GLV[x], adv[x], rel, ADV) for x in GLV}
        for x in a1:
            a1[x]["lines"] = [_e(s) for s in a1[x]["lines"]]
            a1[x]["verdict"] = _e(a1[x]["verdict"])
            for c in a1[x]["comparisons"].values():
                c["line"] = _e(c["line"])
        out["A1"] = a1
        out["A1_lines"] = [a1[x]["verdict"] for x in GLV]
        chg = {c: [str(GLV[x]) for x in GLV if a1[x]["comparisons"][c]["advice_change"]] for c in ADV}
        out["A1_advice_line"] = ("ROW 26e ADVICE: NO ADVICE LABEL CHANGES" if not any(chg.values()) else
                                 "ROW 26e ADVICE: " + "; ".join(f"{c} CHANGES AT GAMMA_R {', '.join(v)}" for c, v in chg.items() if v))
        base = {c: R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d")) for c in ADV}
        out["A1_base_REL"] = {c: {"g": base[c]["g"], "se": base[c]["se_g"], "I3": base[c]["primary"]["I3"],
                                  "label": base[c]["primary"]["label"]} for c in ADV}
        e10l = {}
        for x in GLV:
            blk = R26C.adv_level(x, GLV[x], e10[x], e10["REL"], ["E10"])["comparisons"]["E10"]
            e10l[x] = {**blk, "line": (f"ROW 26e GAMMA_R {GLV[x]} E10 (HELD OUT OF THE ADVICE): {blk['label']} "
                                       f"(g {blk['g']:+.4f}, shift {blk['shift']:+.4f})")}
        out["E10_beside"] = e10l
        b10 = R108.summarise(R26C._comp(e10["REL"], "E10", "g"), R26C._comp(e10["REL"], "E10", "d"))
        out["E10_REL"] = {"g": b10["g"], "label": b10["primary"]["label"]}
        ag, ag_adv, e10_26d = {}, {}, {}
        for x, v in LEV.items():
            blk = R26C.adv_level(x, v, adv[x], k26d[x], ADV)
            ch = [f"{c} ({_short(cc['base_label'])} -> {_short(cc['label'])}){' ADVICE CHANGE' if cc['advice_change'] else ''}"
                  for c, cc in blk["comparisons"].items() if cc["label"] != cc["base_label"]]
            for c, cc in blk["comparisons"].items():
                if cc["advice_change"]:
                    ag_adv.setdefault(c, []).append(str(v))
            mv = [f"{c} {cc['shift']:+.3f}" for c, cc in blk["comparisons"].items()
                  if cc["se_shift"] > 0 and abs(cc["shift"]) >= R108.K * cc["se_shift"]]
            ag[x] = {"comparisons": {c: {k: cc[k] for k in ("g", "base_g", "label", "base_label", "shift", "se_shift",
                                                             "reaches", "advice_change")} for c, cc in blk["comparisons"].items()},
                     "moves_3se": mv,
                     "line": (f"ROW 26e AGAINST ROW 26d AT GAMMA_R {v}: " + ("NO LABEL CHANGES ON E1-E9" if not ch else ", ".join(ch))
                              + (f"; MOVES AT 3 SE: {', '.join(mv)}" if mv else ""))}
            b = R26C.adv_level(x, v, e10[x], k26d10[x], ["E10"])["comparisons"]["E10"]
            e10_26d[x] = {k: b[k] for k in ("g", "base_g", "shift", "se_shift", "reaches", "label", "base_label")}
        out["against_26d"] = ag
        out["E10_against_26d_beside"] = e10_26d
        out["against_26d_line"] = ("ROW 26e AGAINST ROW 26d: NO ADVICE LABEL CHANGES" if not ag_adv else
                                   "ROW 26e AGAINST ROW 26d: ADVICE LABEL CHANGES AT "
                                   + "; ".join(f"{c} (GAMMA_R {', '.join(v)})" for c, v in ag_adv.items()))
        e7, e7o = out["A1_base_REL"]["E7"], ag["REL"]["comparisons"]["E7"]["base_label"]
        out["E7_line"] = (f"ROW 26e E7 ON THE CURRENT REL AT GAMMA_R .5: {e7['label']} (g {e7['g']:+.3f} [I3 {e7['I3'][0]:+.3f}, "
                          f"{e7['I3'][1]:+.3f}]); ROW 26d'S BASE: {e7o}; ROW 26c'S BASE: SETTLED FOR ADVICE: REFERENCE AHEAD; "
                          "DISCLOSES: OPEN, SIGN CLEAR")
    # ---------------- B
    if b_ok:
        out["B"] = sp
        out["B_line"] = "ROW 26e SPLIT: " + "; ".join(f"{c} {sp[c]['rule']}" for c in SPLIT)
        labels = {x: {c: R108.summarise(R26C._comp(adv[x], c, "g"), R26C._comp(adv[x], c, "d"))["primary"]["label"]
                      for c in ADV} for x in ("N0", "H", "REL")}
        bes = {}
        for c in ADV:
            T = np.array(gs["REL"][c]) - np.array(gs["N0"][c])
            bes[c] = {"total": _part(T), "halving_reaches": not np.array_equal(d_of("N0", c), d_of("H", c)),
                      "load_reaches": not np.array_equal(d_of("H", c), d_of("REL", c)),
                      "labels": {x: labels[x][c] for x in labels}}
        out["B_beside"] = bes
        out["B_vs_26d"] = {"E6": {"26d_shift_at_05": 0.061, "here": sp["E6"]["T"]["mean"]},
                           "E7": {"26d_shift_at_05": 0.114, "here": sp["E7"]["T"]["mean"]}}
    # ---------------- C (only if reaches the world)
    if reach_world and c_ok:
        a2 = {}
        for x in ("WREL", "WG14", "WG20", "WG27"):
            recs = world[x]
            ar = agg([r["stats"]["acc"]["all"]["raw"] for r in recs])
            ap = agg([r["stats"]["acc"]["all"]["prod"] for r in recs])
            pr, orr = R26C.place(ar["mean"], ar["I3"])
            pp, op = R26C.place(ap["mean"], ap["I3"])
            v = WLV[x]
            old = [_kept26d("g26d-world", x, s)["stats"]["acc"]["all"] for s in SEEDS]
            a2[x] = {"gamma_r": v, "raw": ar, "prod": ap, "place_raw": pr, "place_prod": pp,
                     "vs_26d": {"raw": ar["mean"] - float(np.mean([o["raw"] for o in old])),
                                "prod": ap["mean"] - float(np.mean([o["prod"] for o in old]))},
                     "share_overloaded": float(np.mean([r["stats"]["acc"]["share_overloaded"] for r in recs])),
                     "realized_drop": agg([r["stats"]["acc"]["realized"]["drop"] for r in recs]),
                     "line": (f"ROW 26e GAMMA_R {v}: ACCURACY DROP PER ELEMENT OF OVERLOAD {ar['mean']:.3f} LOGITS OBSERVED "
                              f"[I3 {ar['I3'][0]:.3f}, {ar['I3'][1]:.3f}], {ap['mean']:.3f} ON PRODUCTION [I3 {ap['I3'][0]:.3f}, "
                              f"{ap['I3'][1]:.3f}]: OBSERVED {pr} HALFORD'S 1.4-2.7 {orr}; PRODUCTION {pp} HALFORD'S 1.4-2.7 {op}")}
        out["C_A2"] = a2

        def grp(key):
            g = {k: [str(a2[x]["gamma_r"]) for x in a2 if a2[x][key] == k] for k in ("INSIDE", "BELOW", "ABOVE")}
            return "; ".join(f"{k} AT {', '.join(v)}" for k, v in g.items() if v)
        out["C_A2_summary"] = (f"ROW 26e GAMMA_R DROP (against Halford et al. 2005 1.4-2.7 logits): OBSERVED {grp('place_raw')}; "
                               f"PRODUCTION {grp('place_prod')}")
        if r2_ok:
            r2 = {}
            for x in ("WREL", "WG14", "WG20", "WG27"):
                a = agg([r["stats"]["gap"]["same_day_share"] for r in world[x]])
                old = float(np.mean([_kept26d("g26d-world", x, s)["stats"]["gap"]["same_day_share"] for s in SEEDS]))
                r2[x] = {"same_day": a, "vs_26d": a["mean"] - old,
                         "line": _e(R26C.pk_rule(a)) if x == "WREL" else f"beside, GAMMA_R {WLV[x]}: same-day share {a['mean']:.3f}"}
            out["C_R2"] = r2
            out["C_R2_line"] = r2["WREL"]["line"]
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    md = ["# Row 26e: split and the base", "", f"commit {out['commit']}", "", out["verdict"], "",
          "Floor: " + json.dumps(out["floor"]["checks"]), "", out["world_reach_line"], ""]
    if "A1" in out:
        md += out["A1_lines"] + ["", out["A1_advice_line"], ""]
        md += ["| GAMMA_R | " + " | ".join(ADV) + " | E10 (held out) |", "|---|" + "---|" * (len(ADV) + 1)]
        md.append("| 0.5 (REL) | " + " | ".join(f"{out['A1_base_REL'][c]['g']:+.3f} {_short(out['A1_base_REL'][c]['label'])}"
                                               for c in ADV) + f" | {out['E10_REL']['g']:+.4f} |")
        for x in GLV:
            cs = out["A1"][x]["comparisons"]
            md.append(f"| {GLV[x]} | " + " | ".join(f"{cs[c]['g']:+.3f} ({cs[c]['shift']:+.3f}) {_short(cs[c]['label'])}"
                                                     for c in ADV) + f" | {out['E10_beside'][x]['g']:+.4f} |")
        md += [""] + [out["E10_beside"][x]["line"] for x in GLV] + [""]
        md += [out["against_26d"][x]["line"] for x in LEV] + [out["against_26d_line"], "", out["E7_line"], ""]
    if "B" in out:
        md += [out["B"][c]["line"] for c in SPLIT] + [out["B_line"], ""]
    if "C_A2" in out:
        md += [v["line"] for v in out["C_A2"].values()] + [out["C_A2_summary"], ""]
    if "C_R2" in out:
        md += ["Read 2: " + out["C_R2_line"]] + [v["line"] for x, v in out["C_R2"].items() if x != "WREL"] + [""]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report, "timing": timing}[sys.argv[1]]()
