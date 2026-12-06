"""
Heavy batch 1, group H1 "memory and retrieval" (out/audit/advice-impact-ranking-2026-11-16.md, list (b)): fix-queue rows
58, 10, 11, 50 (with 134 and 27), 18, 55 and 56 assembled as patches against HEAD, built and checked on a CLONE, for the
main session to apply after flight 2 (approved week-1 work, David). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT
TARGETS, not a flight result. This docstring is the pre-registration of the validation the main session will
repeat; it was committed alone, before any run. Pinned files (world.py, patterns.py, the simulator-statistic files,
flight2_*) are not edited: everything is a patch file in diag/.

WHAT EXISTS AND WHAT IS NEW. In the apply order (H1's internal order; all on top of H3, before H2):
  1. g9_f1_timescale.patch   (row 58; world.py, workarounds.py): the G9 level, form F1, the three F1 variant flags.
                             G9 0 = off. Unchanged.
  2. known_answers_fix.patch (rows 30 and 18; evaluate.py, workarounds.py, world.py): row 30's flags and R18_FB.
                             Unchanged.
  3. g9_f1_design_fix.patch  (row 58; evaluate.py): R58_DESIGN_FIX, restudy's design fix. Applies only after 2. Unchanged.
  4. vbc_55.patch            (row 55; world.py): R55_WE 0/1/2. Unchanged.
  5. h1_row56_pot.patch      (row 56): vbc_56.patch with the comment on R56_POT's value updated to row 83's x1.317
                             (diag/SOURCE-CHECKS.md: Richland, Kornell & Kao 2009, Exps 1-5; range 0-.429).
                             R56_POT stays 0.0 (off = HEAD); .317 is the value the flag is turned on at. vbc_56.patch
                             is the study's record and is kept as it is.
  6. h1_row10_restudy_item.patch (NEW, row 10; world.py, workarounds.py), EDITS_10.
  7. h1_row11_lesson_path.patch  (NEW, row 11; world.py, workarounds.py), EDITS_11.
  8. h1_row50_splits.patch       (NEW, rows 50, 134, 27; world.py), EDITS_50.
  Each new patch is the diff between consecutive stages of one tree built in this order, so each applies after the one
  before it. 1-4 were checked by hand (17 Nov, before this file) to apply to HEAD in this order and to parse.

THE NEW EDITS (every default reproduces HEAD bit for bit; checked by the floor):
  Row 10  R10_RESTUDY_ITEM 0. On (1): restudy() also studies one practice item per learner, after the component gain and
          every wrapper (G9, R56, MEM): short_item(w, k) as practice draws it, update_stability(study=True), last_seen,
          and restudy returns the items. This is evaluator/workarounds.restudy moved into world.py; which item, and one
          item per restudy, are that workaround's APPROXIMATION (p9_testing's pairing), not a sourced rule, and stay
          labelled so. workarounds.restudy defers to world.py when the flag is on (so the evaluator never studies the
          item twice); off, it is unchanged.
  Row 11  lessons()'s body becomes _lesson_on_direct(w, idx, ks, span_add=None), called by lessons() for every learner
          on the curriculum's components (one lesson path). lesson_on(w, idx, ks): the same path targeted, with the
          wrappers lessons() has, in its order (XFER, then MEM, R56, G9). workarounds.lesson calls W.lesson_on; its old
          body is kept as workarounds._lesson_reference, for the floor. R11_CASE_PATH 0. On (1): case_lesson(w, idx, k,
          kind) is that path on [k] with the kind's span widening in place of SPAN_CASE (tell SPAN_CASE, separate
          2 SPAN_CASE, compare SPAN_CMP, invent SPAN_INV), so it encodes from anchors and sets the attachment half-life;
          off, HEAD's case_lesson. case_lesson keeps its own wrappers (MEM, R56, G9; it never had XFER).
  Row 50  (with 134 and 27) constants, each < 0 meaning "the shared constant" (default -1.0, bit-identical):
            KT_FAIL_CREDIT  a failed short attempt's gain factor (row 134: the PFA rival's failure credit, kt_mechanisms.yaml
                            K3; RIVAL C response/pfa-success-failure);
            REC_LEARN       a success through recognition alone;
            RESTUDY_LEARN   restudy()'s gain and a studied worked example's (row 55's R55_WE 2);
                            all three default to FAIL_LEARN, which keeps its value and meaning;
            MIS_PASS_HELP   a friend passing a fragment while helping; MIS_PASS_DISC a discussion partner's wrong answer
                            adopted (both default to MIS_PASS);
            ANSWER_P_AI, ANSWER_P_FRIEND, ANSWER_P_PARENT  a handed answer's chance of being right by source (row 27; all
                            default to ANSWER_AI_P). A friend's answer is an ANSWER_AI support on a learner who asked
                            (self_help); a parent's is the intrusive-parent homework of school_day, which marks it on the
                            world (w.ans_parent) for the next attempt only while a split is set; any other imposed
                            ANSWER_AI is the AI. Off (all < 0), attempt() runs HEAD's line;
            GOAL_SCALE_GB   the goal-behaviour links alone: effort, skip, optional practice, careless, harvest (default
                            GOAL_SCALE). GOAL_SCALE_GB 0 is the narrow no-goals arm (ablation-specs-2026-11-11.md s2,
                            fix-queue row 6). Help propensity, gaming onset, quitting's Q_MAP and the board keep
                            GOAL_SCALE: the help and quitting lines are H2's hunks, so splitting them here would stop H2
                            applying; that part is opened as a fix-queue row for after H2.
  All are judgement, as the constants they split. None is a new mechanism.

CLONE. lab/clone_lab.py at HEAD; edit/ = HEAD + patches 1-8 (the stack above), every flag off. Scratch
shared/paths scratch_root()/h1-memory. One worker, nice 10 (the driver is launched with `nice -n 10`; clone_lab runs each
job at nice 10), one BLAS thread. Spent seeds only. Every per-seed record kept in diag/out/h1-memory/records/.

READOUTS.
  TGT   the 33 C2 targets (Readout.targets, N 1500), seeds 0-3.
  KA    the known-answer battery B1-B9 (Readout.ka, N 400), seeds 0-5, scored by clone_lab.ka_table with
        known_answers.PUBLISHED (the corrected, primary-checked sizes: B1 g .69, B2 d .617; diag/SOURCE-CHECKS.md).
        Z = sum |z| over B1-B5; W = sum (1 - P(expected)) over B1-B5, B6_novice, B6_reversal, B7, B8 (g9_memory's).
  R30   row 30's readout (design a, RK and A schedules, N 400), seeds 0-5, scored by row30_restudy.readout (its sign
        pattern verdict).
  EVA   E1-E13 (quit_curve.evals_readout, imported unchanged; this file's evals_readout sets the evaluator harness flags
        a spec names, then calls it with the world constants), seeds 0-7.
  MAIN  patterns.main at C2, N 1500 (main_reads_103_104.main_readout, imported unchanged): the report-only callers of
        row 104 (LE_d, TF_*, TG_*, IL1_*, RF1_d, SP1_*) and P4, seeds 0-[sealed]
  UNIT  custom (unit_readout below), edit tree, seed 0, N 300: the row 10, 11 and 50 floors and effect checks, each by
        setting and restoring module constants in one process (listed under FLOOR and EFFECTS).
  Lab.side_effects_preflight is run for every spec before its first target run and saved (preflight-<spec>.json).

SPECS (world constants by "set"; the evaluator flag by "harness"; the TGT and MAIN readouts take the world part only,
under the same name with a T prefix).
  base     every flag off.
  Vbc      G9 1, G9_F1_SESS 4, G9_F1_RTRACE True; evaluate.R58_DESIGN_FIX True (row 58's recommendation).
  Vbc10    Vbc + R10_RESTUDY_ITEM 1.        Vbc11  Vbc + R11_CASE_PATH 1.
  Vbc18    Vbc + R18_FB True, SP_FAIL 1.0 (row 18).
  Vbc55    Vbc + R55_WE 2 (row 55, the fix).   Vbc56  Vbc + R56_POT .317 (row 56 at row 83's value).
  TVbcK<v> Vbc + KC_HALF v, v in {300, 450, 700} (the re-tune grid; TGT only); VbcKs the selected value (below).

FLOOR (nothing below it is read unless every check passes; else "FLOOR FAIL: NOT READ", and the failing check names the
defect, fixed as a dated amendment before anything is read).
  N0  Every flag off: edit/ equals head/ bit for bit (clone_lab digest) on TGT, KA, R30, EVA and MAIN, seeds 0 and 1.
  N1  Row 10, UNIT, on the seed-0 world at day 60 with G9 off and with Vbc's G9 constants, with scale None and a scale
      array: W.restudy with R10_RESTUDY_ITEM 1 equals workarounds.restudy with the flag off (HEAD's workaround path) bit
      for bit: theta, half, fam, fam_peak, span, last_prac, stab, last_seen, rev_day, the G9 arrays where present, the
      rng state and the returned items. And the workaround test's assertions hold for W.restudy with the flag on: stab
      changes on at most one item per learner, on the returned item, and theta equals W.restudy's with the flag off.
  N2  Row 11, UNIT: W.lesson_on equals workarounds._lesson_reference (the old workarounds.lesson body) bit for bit (the
      same state and the rng) on the curriculum's lesson day for every learner and on half the learners for two
      components at day 60, with G9 off and with Vbc's G9 constants; and W.lessons equals
      workarounds._lesson_reference on the lesson day (the workaround's own test). With R11_CASE_PATH 1 and XFER 0,
      W.case_lesson(idx, k, "tell") equals W.lesson_on(idx, [k]) bit for bit, and its half-life differs from the build
      value (HEAD's defect gone).
  N3  evaluator/test_workarounds.py passes on a copy of the edit tree (flags at default).
  N4  Vbc on the stack reproduces row 58's committed Vbc (out/g9-f1/report.json): every battery contrast's per-seed D
      and row 30's RK D at every delay, largest difference <= 1e-12; and TVbc's MAIN reproduces main-103-104's kept Vbc
      records (diag/out/main-103-104/records, every statistic, seeds 0-3) exactly.

EFFECTS (UNIT, edit tree; each written before any run; a constant that fails reads "<NAME>: DOES NOT MOVE ITS READOUT",
which is OPEN: the constant is IS THE BASE on that readout or the readout is wrong; next action: read the call chain,
fix-queue row).
  KT_FAIL_CREDIT 0    20 attempts on maths component 1 (fmt cr) on two branches of one world: the mean component gain is
                      lower than at default.
  REC_LEARN 0         the same with fmt mc: the mean gain is lower than at default.
  RESTUDY_LEARN 0     W.restudy leaves theta unchanged on its learners (G9 off); at default it raises it.
  MIS_PASS_HELP 1     30 attempts with help on maths component 1: the summed fragment priorities rise above the
                      default's (two-sided read: a change in either direction is a move; the direction is reported).
  MIS_PASS_DISC 1     _discussion_learning with every learner moving from right to wrong on a trap item: the fragment
                      priority rises by MIS_PASS_DISC x (1 - cur), larger than at default.
  ANSWER_P_AI .2      every learner handed the answer (support ANSWER_AI): accuracy within .06 of .2 (default near .95).
  ANSWER_P_PARENT .2  the same with w.ans_parent set for every learner: within .06 of .2, and ANSWER_P_PARENT alone leaves
                      the AI's accuracy at its default draw-for-draw.
  ANSWER_P_FRIEND 0   30 attempts with help: total correct lower than at default; and ANSWER_P_AI .2 alone leaves the
                      same run bit-identical (no imposed support: only friends hand answers there).
  GOAL_SCALE_GB 0     effort() on two branches differs from default; quit_chance() and the help propensity's
                      inputs do not (quit_chance equal bit for bit).
  R11_CASE_PATH 1     covered by N2.

READS AND VERDICTS (PLAYBOOK 12.0: each verdict settles with its evidence or names its next action and fix-queue row).
  Vbc against head base (the stage-2 read on the stack):
    KA     per contrast g, P, z, verdict, and the paired change in D (clone_lab.ka_compare, 2 SE as known_answers);
           b1_verdict (g9_f1_timescale's): "B1 SIGN AND SIZE" (|z| <= 1), "B1 SIGN, SIZE SHORT", "B1 SIGN, SIZE OVER",
           "B1 SIGN NOT REACHED" (g's 95% interval reaches 0); next action for any but the first: row 102 (G9 mapping
           constants fitted to B1 and B2 at their primary sizes). Z and W against head base: "NARROWS THE GAP" (both
           fall), "WIDENS THE GAP" (both rise), "MIXED".
    R30    row30_restudy's verdict; "ROW 30 SIGN PATTERN MET" or "ROW 30 SIGN PATTERN NOT MET (<which delay>)".
    TGT    clone_lab.side_effects (head base, TVbc): every key moved beyond one head seed SD, named with its sign and
           band direction; "TARGETS: <n> MOVED, <m> AWAY FROM BAND (<keys>)". A key away from its band is OPEN with the
           re-tune below as its next action (P13_summer_loss expected from row 58: .25 -> .37 against edge .35).
    EVA    E1-E13: paired change Vbc - base per comparison (seeds 0-7), "MOVES AT 3 SE" (clone_lab.paired_sign k 3) or
           "NO CLEAR MOVE (3 SE)", with the sign of each comparison before and after at 3 SE; "E<n> SIGN FLIPS" where a
           sign called at 3 SE reverses (next action: the advice row for that comparison, a fix-queue row).
    MAIN   every report-only key (row 104's list) at 3 SE, with the banded keys' band direction; "NO BANDED KEY AWAY" or
           "<key> AWAY". IL1's delay clause is read against row 190 (opened 17 Nov: moves away under Vbc).
  P13_summer_loss RE-TUNE (a calibration; disclosed as one wherever it is used). Constant: KC_HALF, the one constants.yaml
    names for P13 (role fitted, flag should-be-fitted, fit plan target rows P13_summer_loss, SU1, SU5_true_r, "re-fit
    nearest band centres", not yet fitted; its Tatel & Ackerman 6.5 months is the wrong quantity). Why KC_HALF and not a
    G9 constant: G9's T1, A_R/A_S and the session cap come from Roediger & Karpicke's rule and carry B1, B7 and row 30;
    KC_HALF is the durable component's half-life, which summer loss reads and which has no fitted value yet. Grid: TGT
    under TVbcK300, TVbcK450, TVbcK700 beside TVbc (KC_HALF 195), seeds 0-3, N 1500. Rule: the value at which P13's
    seed-mean equals head base's P13 on this clone (the level the 33 were tuned at), by linear interpolation in P13
    between the bracketing grid points, rounded to the nearest 5 days: "P13 RE-TUNE: KC_HALF <v> (CALIBRATION: one
    target, spent seeds, interpolated)". Beside it, the smallest grid value whose P13 is inside the band [.05, .35]
    (reported, not chosen). If no grid point reaches HEAD's level: "P13 RE-TUNE NOT REACHED IN GRID (<largest>)"; next
    action: the joint KC_HALF and SP_G2 fit constants.yaml plans (a fix-queue row). The chosen value is then run as
    VbcKs on TGT (seeds 0-3), KA (0-5) and R30 (0-5), and every move against Vbc is reported: B1, B7 and row 30 must
    not move away at 2 SE, or the verdict reads "P13 RE-TUNE COSTS <contrast>" (next action: carry the value as a
    candidate only; the joint fit decides).
  Each further flag alone on top of Vbc (as rows 55-56 did): Vbc10, Vbc11, Vbc18, Vbc55, Vbc56 against Vbc, paired by
    seed, on KA, R30, EVA (seeds 0-7), TGT (0-3) and MAIN (0-3):
    per KA contrast the paired change at 2 SE and its direction toward or away from the expected sign (nulls: toward
    if |g| falls), B1 and B7 named in every flag's line; per target key moved beyond one seed SD with band direction;
    per E key at 3 SE; per MAIN key at 3 SE.
    "<FLAG> ON VBC: RECOMMEND ON" if no KA contrast moves away at 2 SE, no target moves away from its band beyond one
    seed SD and no banded MAIN key moves away at 3 SE; else "<FLAG> ON VBC: CARRY OFF (<what moved away>)", OPEN with
    its next action named per flag (18: re-tune the moved targets, the goals rows; 55: F1's A_S for a studied solution
    and a known-answer size at a delay; 56: an age or task moderator with a source, B8; 10 and 11: the moved key's
    source read, a fix-queue row). Rows 10 and 11 also read "<FLAG> ON VBC: EVALUATOR BIT-IDENTICAL" when KA, R30 and
    EVA digests equal Vbc's (the evaluator already ran these paths through its workarounds; expected for both).
  Patch: "PATCH READY FOR MAIN SESSION" if the floor passes, patches 1-8 apply in order to HEAD with `git apply` (no
    fuzz) and the tree equals the clone's edit/ byte for byte, the stack H3 (h3_plumbing.patch, if present) -> H1
    (1-8) -> H2 (h2_quit_curve.patch, h2_quit_curve_evaluator_after_h1.patch, h2_help_ok.patch) applies, every patched
    .py file compiles, and world, patterns and evaluate import from the stacked tree; else "PATCH NOT READY: <reason>".
  Constants: every new constant is a judgement-screen candidate (fix-queue row) with judgement_screen.py's range rule.

    nice -n 10 python3 diag/h1_memory.py build | setup | floor | vbc | retune | flags | confirm | stack | report

AMENDMENT 1, THE PORT RE-RUN (19 Nov 2026, branch post-flight2-fixes; written and committed before any run it governs).
The first run (->) is the record of H1 on its clone; its outputs in diag/out/h1-memory/ (floor,
report, stack, preflights and every kept per-seed record) are left exactly as they are. On the branch H1's edits are
applied and committed, but onto main's own forms of rows 10 and 11 (landed 12 Nov; world.py's comment above
LESSON_ONE_PATH), so two of H1's names do not exist there:
  R10_RESTUDY_ITEM  -> restudy(w, idx, k, item_memory=True): a call keyword, not a module switch. No world constant
                       turns it on for every caller, so the flag arm Vbc10 has nothing to set and is dropped
                       ("R10: NO WORLD SWITCH ON THE PORT"); N1 checks the keyword path against the evaluator's
                       workaround exactly as before (the evaluator's restudy workaround is still the one in use).
  R11_CASE_PATH     -> LESSON_ONE_PATH (case_lesson through the curriculum's attachment path, _lesson_targeted, with
                       its kind's span widening). lesson_on(w, idx, ks) -> lessons(w, idx, ks) (the same targeted
                       path with lessons()'s wrappers: XFER, MEM, R56, G9); workarounds._lesson_reference ->
                       workarounds.lesson (main's workaround: XFER, MEM, R56 and G9, unedited). Flag 11 is
                       {"LESSON_ONE_PATH": 1}; its readouts, rule and verdict strings are unchanged.
  GOAL_SCALE_GB is main's multiplier on GOAL_SCALE (default 1.0, not -1 "shared"); 0 is still the narrow no-goals arm
  and its effect check is unchanged (quitting reads GOAL_SCALE_Q, so quit_chance must stay bit-identical).
Route: setup takes clone_lab.Lab.freeze_applied (head/ = main at the merge base, edit/ = the branch at
HEAD, no edits), so N0 reads "port = main" at every flag off. stack: the patch files are not applied (their edits are
on HEAD); it records that, and checks that the edit tree's patched files compile and that world, patterns and evaluate
import with the port's names (G9, LESSON_ONE_PATH, KT_FAIL_CREDIT, GOAL_SCALE_GB, R56_POT, QUIT_CURVE, SPILL); the
patch verdict reads "PORT: APPLIED AND COMMITTED" when the floor passes and that check passes. Outputs go to a new
versioned directory, diag/out/h1-memory-v2/ (records in its records/), scratch h1-memory-v2. Workers: H1_WORKERS
(default 1; each job is its own process and seed, so the records do not depend on it). Seeds, readouts, floors,
effects, reads, rules and verdict strings are otherwise as registered above. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND
SPENT TARGETS.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import (Lab, Readout, paired_sign, side_effects, ka_table, ka_compare, fit_config_bands,  # noqa: E402
                       row30_schedules, WMREL, DEFAULT_FILES)
import clone_lab as CL  # noqa: E402  (applied_on_head, main_base: the pre-applied route)
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
PORT = CL.applied_on_head("\nG9 = 0\n")  # Amendment 1: the branch carries the edits (main's rows 10 and 11)
SCR = _paths.scratch_root() / ("h1-memory-v2" if PORT else "h1-memory")
OUT = HERE / "out" / ("h1-memory-v2" if PORT else "h1-memory")  # v1 (diag/out/h1-memory) is kept as it is
KEEP = OUT / "records"
WORKERS = int(os.environ.get("H1_WORKERS", "1"))
PYPATH = [str(HERE), str(WM / "lab")]
FLOOR_SEEDS = [0, 1]
KA_SEEDS = [0, 1, 2, 3, 4, 5]
R30_SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
EVA_SEEDS = [0, 1, 2, 3, 4, 5, 6, 7]
MAIN_SEEDS = [0, 1, 2, 3]
K3 = 3.0

# ------------------------------------------------------------------------------------------------ the existing patches
EXISTING = ["g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch", "vbc_55.patch"]
NEW = ["h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch", "h1_row50_splits.patch"]
H1 = EXISTING + NEW  # the apply order

# Row 56 at row 83's value: vbc_56.patch with its comment updated (R56_POT stays 0.0 = off)
EDITS_56 = [("world.py",
             "R56_POT = 0.0  # the study's gain x (1 + R56_POT); rule 0.331 from the two studies' recall ratios\n",
             "R56_POT = 0.0  # the study's gain x (1 + R56_POT); on at 0.317 (row 83,: the mean of Richland, Kornell &\n"
             "# Kao 2009 Exps 1-5, equal time; diag/SOURCE-CHECKS.md), range 0-0.429; the first rule's 0.331 mixed in a\n"
             "# Kornell et al. 2009 experiment whose test trials had more time\n")]

# ------------------------------------------------------------------------------------------------ row 10
EDITS_10 = [
    ("world.py",
     "GOAL_SCALE = 0.3  # v5b2: one scale on every motivation-to-behaviour link, calibrated on G1 (see README)\n",
     "GOAL_SCALE = 0.3  # v5b2: one scale on every motivation-to-behaviour link, calibrated on G1 (see README)\n"
     "# Heavy batch H1 (diag/h1_memory.py; NOT REGISTERED; 0 reproduces HEAD bit for bit). R10_RESTUDY_ITEM 1 (fix-queue\n"
     "# row 10): restudy() also writes item memory, as evaluator/workarounds.restudy did from outside (see _r10_wrap).\n"
     "R10_RESTUDY_ITEM = 0\n"),
    ("world.py",
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)  # noqa: F811 (3: a restudy pass)\n",
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)  # noqa: F811 (3: a restudy pass)\n"
     "\n"
     "\n"
     "def _r10_wrap(fn):\n"
     "    \"\"\"Row 10 (R10_RESTUDY_ITEM): after the restudy and every wrapper above, one practice item per learner on k is\n"
     "    studied (short_item, as practice draws it): study stability and last_seen; returns the items. Which item, and one\n"
     "    item per restudy, are the evaluator workaround's APPROXIMATION (p9_testing's pairing), not a sourced rule.\"\"\"\n"
     "    def wrapped(w: World, idx, k, *a, **kw):\n"
     "        r = fn(w, idx, k, *a, **kw)\n"
     "        if not R10_RESTUDY_ITEM:\n"
     "            return r\n"
     "        idx = np.asarray(idx)\n"
     "        cal = calendar(w.day)\n"
     "        item = short_item(w, np.full(len(idx), k))\n"
     "        update_stability(w, idx, item, None, np.zeros(len(idx)), cal, study=True)\n"
     "        w.last_seen[idx, item] = cal\n"
     "        return item\n"
     "    wrapped.__name__, wrapped.__doc__ = fn.__name__, fn.__doc__\n"
     "    return wrapped\n"
     "\n"
     "\n"
     "restudy = _r10_wrap(restudy)  # noqa: F811 (outermost: the workaround ran after W.restudy and its wrappers)\n"),
    ("evaluator/workarounds.py",
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION).\"\"\"\n"
     "    idx = np.asarray(idx)\n",
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION). Under\n"
     "    world.py's R10_RESTUDY_ITEM (fix-queue row 10) W.restudy does both itself, bit for bit as below.\"\"\"\n"
     "    idx = np.asarray(idx)\n"
     "    if getattr(W, \"R10_RESTUDY_ITEM\", 0):\n"
     "        return W.restudy(w, idx, k) if scale is None else W.restudy(w, idx, k, scale=scale)\n"),
]

# ------------------------------------------------------------------------------------------------ row 11
_LESSONS_HEAD = (
    "def lessons(w: World):\n"
    "    if w.day % DAYS_PER_COMP or w.day // DAYS_PER_COMP >= PER_DOMAIN:\n"
    "        return\n"
    "    q = w.day // DAYS_PER_COMP\n"
    "    L = w.limit()\n"
    "    ks = [comp(d, q) for d in TAUGHT]\n"
    "    prep = L[:, ks] / L[:, ks].mean(0)\n"
    "    A = anchor_strength(w, ks, L)\n"
    "    encoded = w.rng.random(A.shape) < ENC_FLOOR + (1 - ENC_FLOOR) / (1 + np.exp(-ENC_K * (A - ENC_MID)))\n"
    "    if CURRIC_LESSON:  # K21 stage 1: toward the curriculum target at the common rate\n"
    "        gain = G_LESSON * rate(w).mean() * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks].mean(0))\n"
    "    else:\n"
    "        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])\n"
    "    gain = np.where(encoded, gain, G_UNANCHORED * gain)\n"
    "    every = np.arange(N_LEARNERS)\n"
    "    mu = np.column_stack([mis_get(w, every, k, 0) for k in ks])\n"
    "    hybrid = (mu > A) & (w.rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))\n"
    "    for c, k in enumerate(ks):\n"
    "        h = every[hybrid[:, c]]\n"
    "        mis_set(w, h, k, 0, mu[hybrid[:, c], c] + MIS_GROW * (1 - mu[hybrid[:, c], c]))\n"
    "    w.theta[:, ks] += np.where(hybrid, 0.5 * gain, gain)\n"
    "    w.half[:, ks] = KC_HALF * np.exp(BETA_LAMBDA * (A - ENC_MID))\n"
    "    w.last_prac[:, ks] = calendar(w.day)\n"
    "    w.fam[:, ks] += FAM_LESSON * (1 - w.fam[:, ks])\n"
    "    w.fam_peak[:, ks] = np.maximum(w.fam_peak[:, ks], w.fam[:, ks])\n"
    "    w.span[:, ks] += SPAN_CASE * (1 - w.span[:, ks])\n")
_LESSONS_NEW = (
    "def lessons(w: World):\n"
    "    if w.day % DAYS_PER_COMP or w.day // DAYS_PER_COMP >= PER_DOMAIN:\n"
    "        return\n"
    "    q = w.day // DAYS_PER_COMP\n"
    "    _lesson_on_direct(w, np.arange(N_LEARNERS), [comp(d, q) for d in TAUGHT])\n"
    "\n"
    "\n"
    "def _lesson_on_direct(w: World, idx, ks, span_add=None):\n"
    "    \"\"\"The curriculum's lesson on components ks for learners idx: the one lesson path (fix-queue row 11). lessons()\n"
    "    is it for every learner on the curriculum's components; lesson_on() is it targeted; case_lesson() under\n"
    "    R11_CASE_PATH. Encoding from anchors, G_UNANCHORED of the gain to an unencoded lesson, hybrid misconceptions, the\n"
    "    attachment half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)). Preparation and the curriculum target are relative to\n"
    "    the whole cohort. span_add: the span widening (default SPAN_CASE).\"\"\"\n"
    "    idx = np.asarray(idx)\n"
    "    ks = list(ks)\n"
    "    L = w.limit()\n"
    "    prep = (L[:, ks] / L[:, ks].mean(0))[idx]\n"
    "    A = anchor_strength(w, ks, L)[idx]\n"
    "    encoded = w.rng.random(A.shape) < ENC_FLOOR + (1 - ENC_FLOOR) / (1 + np.exp(-ENC_K * (A - ENC_MID)))\n"
    "    th, Li = w.theta[np.ix_(idx, ks)], L[np.ix_(idx, ks)]\n"
    "    if CURRIC_LESSON:  # K21 stage 1: toward the curriculum target at the common rate\n"
    "        gain = G_LESSON * rate(w).mean() * np.maximum(0, 1 - th / L[:, ks].mean(0))\n"
    "    else:\n"
    "        gain = G_LESSON * rate(w)[idx][:, None] * prep * np.maximum(0, 1 - th / Li)\n"
    "    gain = np.where(encoded, gain, G_UNANCHORED * gain)\n"
    "    mu = np.column_stack([mis_get(w, idx, k, 0) for k in ks])\n"
    "    hybrid = (mu > A) & (w.rng.random(A.shape) < 1 / (1 + np.exp(-6 * (mu - A))))\n"
    "    for c, k in enumerate(ks):\n"
    "        h = idx[hybrid[:, c]]\n"
    "        mis_set(w, h, k, 0, mu[hybrid[:, c], c] + MIS_GROW * (1 - mu[hybrid[:, c], c]))\n"
    "    ix = np.ix_(idx, ks)\n"
    "    w.theta[ix] += np.where(hybrid, 0.5 * gain, gain)\n"
    "    w.half[ix] = KC_HALF * np.exp(BETA_LAMBDA * (A - ENC_MID))\n"
    "    w.last_prac[ix] = calendar(w.day)\n"
    "    w.fam[ix] += FAM_LESSON * (1 - w.fam[ix])\n"
    "    w.fam_peak[ix] = np.maximum(w.fam_peak[ix], w.fam[ix])\n"
    "    w.span[ix] += (SPAN_CASE if span_add is None else span_add) * (1 - w.span[ix])\n")
EDITS_11 = [
    ("world.py", "R10_RESTUDY_ITEM = 0\n",
     "R10_RESTUDY_ITEM = 0\n"
     "# R11_CASE_PATH 1 (fix-queue row 11): case_lesson() takes the curriculum's lesson path (_lesson_on_direct: anchors,\n"
     "# encoding, the attachment half-life) with its kind's span widening; 0: HEAD's case_lesson (build-time half-life).\n"
     "R11_CASE_PATH = 0\n"),
    ("world.py", _LESSONS_HEAD, _LESSONS_NEW),
    ("world.py",
     "    The same knowledge gain; they differ in how far they widen the span.\"\"\"\n"
     "    L = w.limit()\n"
     "    w.theta[idx, k] += G_LESSON * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n"
     "    add = {\"tell\": SPAN_CASE, \"separate\": 2 * SPAN_CASE, \"compare\": SPAN_CMP, \"invent\": SPAN_INV}[kind]\n",
     "    The same knowledge gain; they differ in how far they widen the span. Under R11_CASE_PATH (row 11) the gain,\n"
     "    encoding and half-life are the curriculum lesson's (_lesson_on_direct), with this kind's widening.\"\"\"\n"
     "    add = {\"tell\": SPAN_CASE, \"separate\": 2 * SPAN_CASE, \"compare\": SPAN_CMP, \"invent\": SPAN_INV}[kind]\n"
     "    if R11_CASE_PATH:\n"
     "        _lesson_on_direct(w, idx, [k], span_add=add)\n"
     "        return\n"
     "    L = w.limit()\n"
     "    w.theta[idx, k] += G_LESSON * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n"),
    ("world.py",
     "def lessons(w: World):  # noqa: F811\n"
     "    if not XFER:\n"
     "        return _lessons_direct(w)\n"
     "    th0 = w.theta.copy()\n"
     "    r = _lessons_direct(w)\n"
     "    _xfer(w, th0)\n"
     "    return r\n",
     "def lessons(w: World):  # noqa: F811\n"
     "    if not XFER:\n"
     "        return _lessons_direct(w)\n"
     "    th0 = w.theta.copy()\n"
     "    r = _lessons_direct(w)\n"
     "    _xfer(w, th0)\n"
     "    return r\n"
     "\n"
     "\n"
     "def lesson_on(w: World, idx, ks):\n"
     "    \"\"\"Row 11: the curriculum's lesson on components ks for learners idx (lessons()'s path, targeted), with the\n"
     "    wrappers lessons() has, in its order (XFER here; MEM, R56 and G9 below).\"\"\"\n"
     "    if not XFER:\n"
     "        return _lesson_on_direct(w, idx, ks)\n"
     "    th0 = w.theta.copy()\n"
     "    r = _lesson_on_direct(w, idx, ks)\n"
     "    _xfer(w, th0)\n"
     "    return r\n"),
    ("world.py",
     "restudy = _r10_wrap(restudy)  # noqa: F811 (outermost: the workaround ran after W.restudy and its wrappers)\n",
     "restudy = _r10_wrap(restudy)  # noqa: F811 (outermost: the workaround ran after W.restudy and its wrappers)\n"
     "lesson_on = _g9_wrap(_r56_wrap(_mem_wrap(lesson_on)))  # noqa: F811 (row 11: lessons()'s wrappers, in its order)\n"),
    ("evaluator/workarounds.py",
     "def lesson(W, w, idx, ks):\n"
     "    \"\"\"The curriculum's lesson on components ks for learners idx, with world.py's XFER and MEM_SAV/MEM_INTF wrappers.\"\"\"\n",
     "def lesson(W, w, idx, ks):\n"
     "    \"\"\"The curriculum's lesson on components ks for learners idx: world.py's lesson_on (fix-queue row 11: one lesson\n"
     "    path), which is _lesson_reference below bit for bit; the reference is used where world.py has no lesson_on.\"\"\"\n"
     "    if hasattr(W, \"lesson_on\"):\n"
     "        return W.lesson_on(w, idx, ks)\n"
     "    return _lesson_reference(W, w, idx, ks)\n"
     "\n"
     "\n"
     "def _lesson_reference(W, w, idx, ks):\n"
     "    \"\"\"The curriculum's lesson on components ks for learners idx, with world.py's XFER and MEM_SAV/MEM_INTF wrappers.\"\"\"\n"),
]

# ------------------------------------------------------------------------------------------------ row 50 (134, 27)
EDITS_50 = [
    ("world.py", "ANSWER_AI_P = 0.95\n",
     "ANSWER_AI_P = 0.95\n"
     "# Fix-queue rows 27 and 50 (heavy batch H1, diag/h1_memory.py; judgement as ANSWER_AI_P): the handed answer's chance\n"
     "# of being right by source, the answer AI, a friend, an intrusive parent; < 0 = ANSWER_AI_P (bit-identical).\n"
     "ANSWER_P_AI, ANSWER_P_FRIEND, ANSWER_P_PARENT = -1.0, -1.0, -1.0\n"),
    ("world.py", "N_FRIENDS, PEER_SHARE, TEACHER_KNOWS, EXPLAIN_GAIN, MIS_PASS = 4, 0.4, 0.5, 0.3, 0.10\n",
     "N_FRIENDS, PEER_SHARE, TEACHER_KNOWS, EXPLAIN_GAIN, MIS_PASS = 4, 0.4, 0.5, 0.3, 0.10\n"
     "# Fix-queue row 50: MIS_PASS's two jobs, a friend passing a fragment while helping and a discussion partner's wrong\n"
     "# answer adopted; < 0 = MIS_PASS (bit-identical). MIS_PASS_HELP 0 is the selection-only-peers rival's setting.\n"
     "MIS_PASS_HELP, MIS_PASS_DISC = -1.0, -1.0\n"),
    ("world.py", "FAM_G, FAM_LESSON, FAM_REC, FAM_HALF_X, FAIL_LEARN = 0.15, 0.3, 0.6, 3.0, 0.5\n",
     "FAM_G, FAM_LESSON, FAM_REC, FAM_HALF_X, FAIL_LEARN = 0.15, 0.3, 0.6, 3.0, 0.5\n"
     "# Fix-queue rows 50 and 134: FAIL_LEARN's three jobs, each < 0 = FAIL_LEARN (bit-identical). KT_FAIL_CREDIT: a failed\n"
     "# short attempt's gain factor (the PFA rival's failure credit, kt_mechanisms.yaml K3); REC_LEARN: a success through\n"
     "# recognition alone; RESTUDY_LEARN: restudy()'s gain and a studied worked example's (R55_WE 2). Judgement.\n"
     "KT_FAIL_CREDIT, REC_LEARN, RESTUDY_LEARN = -1.0, -1.0, -1.0\n"),
    ("world.py", "R11_CASE_PATH = 0\n",
     "R11_CASE_PATH = 0\n"
     "# GOAL_SCALE_GB (fix-queue rows 50 and 6): the goal-behaviour links alone (effort, skip, optional practice, careless,\n"
     "# harvest); < 0 = GOAL_SCALE (bit-identical). GOAL_SCALE_GB 0 is the narrow no-goals arm (ablation-specs s2); help,\n"
     "# gaming onset, quitting's Q_MAP and the board keep GOAL_SCALE.\n"
     "GOAL_SCALE_GB = -1.0\n"
     "\n"
     "\n"
     "def _part(v, shared):\n"
     "    \"\"\"A split constant (rows 27, 50, 134): v, or the shared constant where v < 0.\"\"\"\n"
     "    return shared if v < 0 else v\n"),
    ("world.py",
     "           + GOAL_SCALE * (0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])\n",
     "           + _part(GOAL_SCALE_GB, GOAL_SCALE) * (0.2 * g[:, MAP] + 0.1 * g[:, PAP] - 0.15 * g[:, WA] - 0.05 * g[:, PAV])\n"),
    ("world.py",
     "            cur = mis_get(w, ai[passes], ak[passes], ctx_p[passes])\n"
     "            mis_set(w, ai[passes], ak[passes], ctx_p[passes], cur + MIS_PASS * (1 - cur))\n",
     "            cur = mis_get(w, ai[passes], ak[passes], ctx_p[passes])\n"
     "            mis_set(w, ai[passes], ak[passes], ctx_p[passes], cur + _part(MIS_PASS_HELP, MIS_PASS) * (1 - cur))\n"),
    ("world.py",
     "    p = np.where(support == ANSWER_AI, ANSWER_AI_P, p)\n",
     "    if ANSWER_P_AI >= 0 or ANSWER_P_FRIEND >= 0 or ANSWER_P_PARENT >= 0:  # rows 27, 50: by source\n"
     "        par = getattr(w, \"ans_parent\", None)  # school_day's intrusive-parent answers, for this attempt only\n"
     "        w.ans_parent = None\n"
     "        p_src = np.where(self_help, _part(ANSWER_P_FRIEND, ANSWER_AI_P), _part(ANSWER_P_AI, ANSWER_AI_P))\n"
     "        if par is not None:\n"
     "            p_src = np.where(~self_help & par, _part(ANSWER_P_PARENT, ANSWER_AI_P), p_src)\n"
     "        p = np.where(support == ANSWER_AI, p_src, p)\n"
     "    else:\n"
     "        p = np.where(support == ANSWER_AI, ANSWER_AI_P, p)\n"),
    ("world.py",
     "        careless = ~on & automated & (w.rng.random(n) < CARELESS * np.exp(GOAL_SCALE * CARELESS_PAP * g[:, PAP]))\n"
     "        harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE + w.harv_disp[idx] + GOAL_SCALE * (HARV_WA * g[:, WA]\n",
     "        careless = ~on & automated & (w.rng.random(n) < CARELESS * np.exp(_part(GOAL_SCALE_GB, GOAL_SCALE) * CARELESS_PAP * g[:, PAP]))\n"
     "        harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE + w.harv_disp[idx] + _part(GOAL_SCALE_GB, GOAL_SCALE) * (HARV_WA * g[:, WA]\n"),
    ("world.py",
     "        retrieved = np.where(is_short, np.where(via_recall, effort_bonus, FAIL_LEARN), 1.0)\n"
     "        if R55_WE >= 2:  # row 55: a worked example is studied: the gain of seeing the answer, no retrieval bonus\n"
     "            retrieved = np.where(is_short & assist, FAIL_LEARN, retrieved)\n",
     "        if KT_FAIL_CREDIT < 0 and REC_LEARN < 0:\n"
     "            not_recalled = FAIL_LEARN\n"
     "        else:  # rows 50, 134: a failure and a recognition-only success apart\n"
     "            not_recalled = np.where(y, _part(REC_LEARN, FAIL_LEARN), _part(KT_FAIL_CREDIT, FAIL_LEARN))\n"
     "        retrieved = np.where(is_short, np.where(via_recall, effort_bonus, not_recalled), 1.0)\n"
     "        if R55_WE >= 2:  # row 55: a worked example is studied: the gain of seeing the answer, no retrieval bonus\n"
     "            retrieved = np.where(is_short & assist, _part(RESTUDY_LEARN, FAIL_LEARN), retrieved)\n"),
    ("world.py",
     "        skip_logit = (SKIP_BASE + GOAL_SCALE * (SKIP_WA * g[:, WA]",
     "        skip_logit = (SKIP_BASE + _part(GOAL_SCALE_GB, GOAL_SCALE) * (SKIP_WA * g[:, WA]"),
    ("world.py",
     "        opt_logit = GOAL_SCALE * (0.4 * g[:, MAP] - 0.4 * g[:, WA])\n",
     "        opt_logit = _part(GOAL_SCALE_GB, GOAL_SCALE) * (0.4 * g[:, MAP] - 0.4 * g[:, WA])\n"),
    ("world.py",
     "            sup = np.where(homework, np.where(w.parent[idx] == 2, ANSWER_AI, HINT_AI), -1)\n",
     "            sup = np.where(homework, np.where(w.parent[idx] == 2, ANSWER_AI, HINT_AI), -1)\n"
     "            if ANSWER_P_AI >= 0 or ANSWER_P_FRIEND >= 0 or ANSWER_P_PARENT >= 0:  # rows 27, 50: the parent's answers\n"
     "                w.ans_parent = homework & (w.parent[idx] == 2)\n"),
    ("world.py",
     "        mis_set(w, down, k, c, cur + MIS_PASS * (1 - cur))\n",
     "        mis_set(w, down, k, c, cur + _part(MIS_PASS_DISC, MIS_PASS) * (1 - cur))\n"),
    ("world.py",
     "    gain = FAIL_LEARN * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n",
     "    gain = _part(RESTUDY_LEARN, FAIL_LEARN) * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n"),
]

STAGES = [("h1_row56_pot.patch", EDITS_56), ("h1_row10_restudy_item.patch", EDITS_10),
          ("h1_row11_lesson_path.patch", EDITS_11), ("h1_row50_splits.patch", EDITS_50)]
NEW_CONSTANTS = (["LESSON_ONE_PATH"] if PORT else ["R10_RESTUDY_ITEM", "R11_CASE_PATH"]) + ["KT_FAIL_CREDIT", "REC_LEARN", "RESTUDY_LEARN", "MIS_PASS_HELP",
                 "MIS_PASS_DISC", "ANSWER_P_AI", "ANSWER_P_FRIEND", "ANSWER_P_PARENT", "GOAL_SCALE_GB"]

# ------------------------------------------------------------------------------------------------ specs
VBC_W = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True}
DF = {"evaluate.R58_DESIGN_FIX": True}
FLAGS = {"10": {"R10_RESTUDY_ITEM": 1}, "11": {"R11_CASE_PATH": 1}, "18": {"R18_FB": True, "SP_FAIL": 1.0},
         "55": {"R55_WE": 2}, "56": {"R56_POT": 0.317}}
if PORT:  # Amendment 1: row 10 is a call keyword (no arm); row 11 is main's LESSON_ONE_PATH
    del FLAGS["10"]
    FLAGS["11"] = {"LESSON_ONE_PATH": 1}
R10_PORT_NOTE = ("R10: NO WORLD SWITCH ON THE PORT (restudy(item_memory=True) is a call keyword; N1 checks it equals the "
                 "evaluator's workaround, which is the path the evaluator uses)")
GRID = [300, 450, 700]
SPECS = {"Vbc": {"set": dict(VBC_W), "harness": dict(DF)}, "TVbc": {"set": dict(VBC_W)}}
for _f, _s in FLAGS.items():
    SPECS[f"Vbc{_f}"] = {"set": {**VBC_W, **_s}, "harness": dict(DF)}
    SPECS[f"TVbc{_f}"] = {"set": {**VBC_W, **_s}}
for _v in GRID:
    SPECS[f"TVbcK{_v}"] = {"set": {**VBC_W, "KC_HALF": float(_v)}}

# ------------------------------------------------------------------------------------------------ readouts
RD_TGT = Readout.targets()
RD_R30 = Readout.design("a-spaced-retrieval", n=400, schedules=row30_schedules(), name="row30-n400")
RD_EVA = Readout.custom("h1_memory:evals_readout", {}, name="evals-e1-e13-h1")
RD_MAIN = Readout.custom("main_reads_103_104:main_readout", {"n": 1500}, name="main-c2-n1500")
RD_UNIT = Readout.custom("h1_memory:unit_readout", {"n": 300, "day": 60}, name="unit-n300")
_RD_KA = None


def rd_ka():
    global _RD_KA
    if _RD_KA is None:
        _RD_KA = Readout.ka()  # imports diag/known_answers (SPECS), which a job process need not load
    return _RD_KA


def wspec(name):
    """The world-side spec name the TGT and MAIN readouts take for a spec."""
    return name if name == "base" or name.startswith("T") else f"T{name}"


def evals_readout(root, spec, seed, params):
    """EVA: quit_curve.evals_readout with the spec's evaluator harness flags set first (it takes world constants only)."""
    import evaluate as E
    import quit_curve as QC
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        assert mod == "evaluate" and hasattr(E, att), k
        setattr(E, att, v)
    assert set(spec) <= {"set", "harness"}, spec
    return QC.evals_readout(root, {"set": dict(spec.get("set", {}))}, seed, params)


# ------------------------------------------------------------------------------------------------ UNIT
_STATE = ("theta", "half", "fam", "fam_peak", "span", "last_prac", "stab", "last_seen", "rev_day", "prim",
          "g9_G", "g9_ret", "g9_ss", "g9_tev", "g9_clk", "g9_cday", "g9_seen", "g9_nday", "g9_dday", "r30_lab")


def _same(a, b):
    import numpy as np
    for k in _STATE:
        x, y = getattr(a, k, None), getattr(b, k, None)
        if (x is None) != (y is None):
            return False, k
        if x is not None and not np.array_equal(x, y):
            return False, k
    if repr(a.rng.bit_generator.state) != repr(b.rng.bit_generator.state):
        return False, "rng"
    return True, None


def unit_readout(root, spec, seed, params):
    """UNIT (docstring): the floors N1-N2 and the effect checks, edit tree only, by setting and restoring constants."""
    import numpy as np
    os.environ["OVERRIDE"] = ""
    import clone_lab as CL
    import world as W
    import workarounds as WA
    CL._assert_tree(root)
    assert not spec, "UNIT runs under base only"
    W.N_LEARNERS = n = int(params["n"])
    WA.install_hints_switch(W)
    defaults = {k: getattr(W, k) for k in NEW_CONSTANTS + list(VBC_W) + ["XFER"]}

    def setc(**kw):
        for k, v in kw.items():
            setattr(W, k, type(defaults.get(k, getattr(W, k)))(v))

    def reset():
        for k, v in defaults.items():
            setattr(W, k, v)

    worlds = {}

    def warm(day, vbc=False):
        key = (day, vbc)
        if key not in worlds:
            reset()
            if vbc:
                setc(**VBC_W)
            w = W.build(seed)
            while w.day < day:
                W.school_day(w)
            worlds[key] = w
            reset()
        return W.branch(worlds[key])

    if PORT:  # Amendment 1: main's names for row 11
        lesson_on, lesson_ref = (lambda w_, i_, k_: W.lessons(w_, i_, k_)), WA.lesson
    else:
        lesson_on, lesson_ref = W.lesson_on, WA._lesson_reference
    N1, N2, EFF = {}, {}, {}
    day = int(params["day"])
    k2 = W.comp(W.MATHS, 2)
    # ---- N1: row 10
    for vbc in (False, True):
        for scaled in (False, True):
            a, b = warm(day, vbc), warm(day, vbc)
            idx = np.arange(0, n, 1 if not scaled else 2)
            sc = None if not scaled else np.linspace(.3, .9, len(idx))
            if vbc:
                setc(**VBC_W)
            s0 = a.stab.copy()
            th_off = W.branch(a)
            W.restudy(th_off, idx, k2) if sc is None else W.restudy(th_off, idx, k2, scale=sc)
            if PORT:
                ia = W.restudy(a, idx, k2, item_memory=True, scale=sc)
            else:
                setc(R10_RESTUDY_ITEM=1)
                ia = W.restudy(a, idx, k2) if sc is None else W.restudy(a, idx, k2, scale=sc)
                setc(R10_RESTUDY_ITEM=0)
            ib = WA.restudy(W, b, idx, k2, scale=sc)
            reset()
            eq, where = _same(a, b)
            d = a.stab != s0
            N1[f"vbc{int(vbc)}|scale{int(scaled)}"] = {
                "equals_workaround": bool(eq and np.array_equal(ia, ib)), "first_difference": where,
                "one_item_per_learner": bool((d.sum(1) <= 1).all()), "on_returned_item": bool(d[idx, ia].all()),
                "theta_is_restudys": bool(np.array_equal(a.theta, th_off.theta))}
    # ---- N2: row 11
    for vbc in (False, True):
        for case, (dd, idx, ks) in {
                "lesson_day_all": (45, None, None),
                "day60_half_two": (60, np.arange(0, n, 2), [W.comp(W.MATHS, 2), W.comp(W.MATHS, 3)])}.items():
            a, b = warm(dd, vbc), warm(dd, vbc)
            if idx is None:
                assert a.day % W.DAYS_PER_COMP == 0
                idx_, ks_ = np.arange(n), [W.comp(d_, a.day // W.DAYS_PER_COMP) for d_ in W.TAUGHT]
            else:
                idx_, ks_ = idx, ks
            if vbc:
                setc(**VBC_W)
            lesson_on(a, idx_, ks_)
            lesson_ref(W, b, idx_, ks_)
            eq, where = _same(a, b)
            N2[f"lesson_on|vbc{int(vbc)}|{case}"] = {"equal": bool(eq), "first_difference": where}
            if idx is None:
                c, e = warm(dd, vbc), warm(dd, vbc)
                W.lessons(c)
                lesson_ref(W, e, idx_, ks_)
                eq, where = _same(c, e)
                N2[f"lessons|vbc{int(vbc)}"] = {"equal": bool(eq), "first_difference": where}
            reset()
    for vbc in (False, True):
        a, b = warm(day, vbc), warm(day, vbc)
        k3 = W.comp(W.MATHS, 3)
        h0 = a.half[:, k3].copy()
        if vbc:
            setc(**VBC_W)
        setc(**{("LESSON_ONE_PATH" if PORT else "R11_CASE_PATH"): 1, "XFER": 0})
        W.case_lesson(a, np.arange(n), k3, "tell")
        lesson_on(b, np.arange(n), [k3])
        reset()
        eq, where = _same(a, b)
        N2[f"case_path_tell_equals_lesson_on|vbc{int(vbc)}"] = {"equal": bool(eq), "first_difference": where}
        N2[f"case_path_sets_half_life|vbc{int(vbc)}"] = {"equal": bool(not np.array_equal(a.half[:, k3], h0))}
    # ---- effects (row 50)
    k1 = W.comp(W.MATHS, 1)
    every = np.arange(n)

    def practise(w, reps, **kw):
        th0 = w.theta[:, k1].copy()
        ys = 0
        for _ in range(reps):
            ys += int(W.attempt(w, every, W.MATHS, np.full(n, k1), np.full(n, -1), **kw).sum())
        return float((w.theta[:, k1] - th0).mean()), ys

    for name, val, fmt in (("KT_FAIL_CREDIT", 0.0, "cr"), ("REC_LEARN", 0.0, "mc")):
        a, b = warm(day), warm(day)
        ga, _ = practise(a, 20, fmt=fmt)
        setc(**{name: val})
        gb, _ = practise(b, 20, fmt=fmt)
        reset()
        EFF[f"{name} {val}"] = {"moves": gb < ga, "what": f"mean gain on maths 1 over 20 attempts ({fmt}) {ga:.5f} -> {gb:.5f}"}
    a, b = warm(day), warm(day)
    W.restudy(a, every, k2)
    setc(RESTUDY_LEARN=0.0)
    th0 = b.theta[:, k2].copy()
    W.restudy(b, every, k2)
    reset()
    ga = float((a.theta[:, k2] - warm(day).theta[:, k2]).mean())
    EFF["RESTUDY_LEARN 0.0"] = {"moves": bool(np.array_equal(b.theta[:, k2], th0) and ga > 0),
                                "what": f"restudy's mean gain {ga:.5f} at default, {float((b.theta[:, k2] - th0).mean()):.5f} at 0"}
    a, b = warm(day), warm(day)
    practise(a, 30)
    setc(MIS_PASS_HELP=1.0)
    practise(b, 30)
    reset()
    pa, pb = float(a.prim.sum()), float(b.prim.sum())
    EFF["MIS_PASS_HELP 1.0"] = {"moves": pa != pb, "what": f"summed fragment priorities after 30 helped attempts {pa:.4f} -> {pb:.4f}"}
    a, b = warm(day), warm(day)
    kk = next(k for k in range(W.K) if a.prim_of[k] >= 0 and a.item_trap[k * W.ITEMS_PER_COMP:(k + 1) * W.ITEMS_PER_COMP].any())
    it = kk * W.ITEMS_PER_COMP + int(np.flatnonzero(a.item_trap[kk * W.ITEMS_PER_COMP:(kk + 1) * W.ITEMS_PER_COMP])[0])
    c = int(a.item_ctx[it])
    before, after = np.ones(n, bool), np.zeros(n, bool)
    m0 = W.mis_get(a, every, kk, c).copy()
    W._discussion_learning(a, every, kk, it, before, after)
    setc(MIS_PASS_DISC=1.0)
    W._discussion_learning(b, every, kk, it, before, after)
    reset()
    da, db = float((W.mis_get(a, every, kk, c) - m0).mean()), float((W.mis_get(b, every, kk, c) - m0).mean())
    EFF["MIS_PASS_DISC 1.0"] = {"moves": db > da, "what": f"fragment priority rise after a wrong discussion answer {da:.4f} -> {db:.4f}"}
    hand = np.full(n, W.ANSWER_AI)
    a, b, c_ = warm(day), warm(day), warm(day)
    ya = W.attempt(a, every, W.MATHS, np.full(n, k1), np.full(n, -1), support=hand.copy()).mean()
    setc(ANSWER_P_AI=0.2)
    yb = W.attempt(b, every, W.MATHS, np.full(n, k1), np.full(n, -1), support=hand.copy()).mean()
    reset()
    EFF["ANSWER_P_AI 0.2"] = {"moves": abs(yb - 0.2) <= 0.06, "what": f"accuracy handed an AI answer {ya:.3f} -> {yb:.3f}"}
    setc(ANSWER_P_PARENT=0.2)
    c_.ans_parent = np.ones(n, bool)
    yc = W.attempt(c_, every, W.MATHS, np.full(n, k1), np.full(n, -1), support=hand.copy()).mean()
    d_ = warm(day)
    yd = W.attempt(d_, every, W.MATHS, np.full(n, k1), np.full(n, -1), support=hand.copy()).mean()
    reset()
    EFF["ANSWER_P_PARENT 0.2"] = {"moves": abs(yc - 0.2) <= 0.06 and yd == ya,
                                  "what": f"accuracy handed a parent's answer {yc:.3f}; the AI's under the same setting {yd:.3f} (default {ya:.3f})"}
    a, b, c_ = warm(day), warm(day), warm(day)
    _, ca = practise(a, 30)
    setc(ANSWER_P_FRIEND=0.0)
    _, cb = practise(b, 30)
    reset()
    setc(ANSWER_P_AI=0.2)
    _, cc = practise(c_, 30)
    reset()
    EFF["ANSWER_P_FRIEND 0.0"] = {"moves": cb < ca and _same(a, c_)[0],
                                  "what": f"correct answers over 30 helped attempts {ca} -> {cb}; ANSWER_P_AI .2 alone: "
                                          f"{cc} ({'bit-identical' if _same(a, c_)[0] else 'differs'})"}
    a, b = warm(day), warm(day)
    ea = W.effort(a, every, W.MATHS)
    qa = W.quit_chance(a, every, W.MATHS)
    setc(GOAL_SCALE_GB=0.0)
    eb = W.effort(b, every, W.MATHS)
    qb = W.quit_chance(b, every, W.MATHS)
    reset()
    EFF["GOAL_SCALE_GB 0.0"] = {"moves": (not np.array_equal(ea, eb)) and np.array_equal(qa, qb),
                                "what": f"effort mean {ea.mean():+.4f} -> {eb.mean():+.4f}; quit_chance "
                                        f"{'bit-identical' if np.array_equal(qa, qb) else 'differs'}"}
    CL._assert_tree(root)
    S = {"N1": N1, "N2": N2, "effects": EFF}
    return {"stats": S, "digest": CL.digest(json.dumps(S, sort_keys=True, default=str))}


# ------------------------------------------------------------------------------------------------ build (patch files)
def _git_head_tree(td, files):
    for f in files:
        p = Path(td) / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))


PATCHED = [f"{WMREL}/{f}" for f in ("world.py", "patterns.py", "evaluator/evaluate.py", "evaluator/workarounds.py",
                                    "evaluator/compile.py")]


def _edit(td, edits):
    for rel, old, new in edits:
        p = Path(td) / WMREL / rel
        s = p.read_text()
        assert s.count(old) == 1, f"anchor not unique in {rel}: {old[:70]!r} ({s.count(old)})"
        p.write_text(s.replace(old, new))


def _diff(a, b, files):
    out = []
    for f in files:
        r = subprocess.run(["diff", "-u", f"{a}/{f}", f"{b}/{f}"], capture_output=True, text=True)
        assert r.returncode in (0, 1), r.stderr
        if r.returncode == 1:
            out.append(r.stdout.replace(f"--- {a}/{f}", f"--- a/{f}", 1).replace(f"+++ {b}/{f}", f"+++ b/{f}", 1))
    return "".join(out)


def build():
    """Write the four NEW patch files: each the diff between consecutive stages (HEAD + EXISTING, then each stage)."""
    with tempfile.TemporaryDirectory(dir=SCR.parent if SCR.parent.exists() else None) as td:
        cur = Path(td) / "cur"
        _git_head_tree(cur, PATCHED)
        for pf in EXISTING:
            subprocess.run(["git", "apply", str(HERE / pf)], cwd=cur, check=True)
        for name, edits in STAGES:
            prev = Path(td) / f"prev-{name}"
            shutil.copytree(cur, prev)
            if name == "h1_row56_pot.patch":  # vbc_56.patch, then its comment at row 83's value
                subprocess.run(["git", "apply", str(HERE / "vbc_56.patch")], cwd=cur, check=True)
            _edit(cur, edits)
            (HERE / name).write_text(_diff(prev, cur, PATCHED))
            print("wrote", name, len((HERE / name).read_text().splitlines()), "lines")


# ------------------------------------------------------------------------------------------------ driver
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    # 18 Nov 2026 (post-flight-2 port): on a tree where these edits are already applied and committed, the
    # clone's head/ is main (clone_lab.main_base) and edit/ is HEAD, unedited; the floor then reads port = main.
    L = lab()
    if CL.applied_on_head("\nG9 = 0\n"):
        sha = L.freeze_applied()
    else:
        sha = L.freeze()
        for pf in H1:
            L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs):
    r = L.run(jobs, workers=WORKERS)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def _preflight(L, spec):
    p = OUT / f"preflight-{spec}.json"
    if not p.exists():
        OUT.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(L.side_effects_preflight(spec), indent=1, default=str) + "\n")


def floor():
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    _preflight(L, "base")
    rds = (rd_ka(), RD_R30, RD_EVA, RD_TGT, RD_MAIN)
    _run(L, [L.job(RD_UNIT, "edit", "base", 0, pythonpath=PYPATH)]
         + [L.job(rd, t, "base", s, pythonpath=PYPATH) for s in FLOOR_SEEDS for rd in rds for t in ("head", "edit")])
    N0 = {f"{rd.name}|s{s}": _rec(L, rd, "head", "base", s)["digest"] == _rec(L, rd, "edit", "base", s)["digest"]
          for rd in rds for s in FLOOR_SEEDS}
    U = _rec(L, RD_UNIT, "edit", "base", 0)["stats"]
    N1 = {k: all(v[x] for x in ("equals_workaround", "one_item_per_learner", "on_returned_item", "theta_is_restudys"))
          for k, v in U["N1"].items()}
    N2 = {k: v["equal"] for k, v in U["N2"].items()}
    with tempfile.TemporaryDirectory() as td:
        cp = Path(td) / "wm"
        shutil.copytree(L.dir / "edit" / WMREL, cp)
        (cp / "evaluator" / "test_workarounds.py").write_bytes(subprocess.check_output(
            ["git", "show", f"{L.meta['commit']}:{WMREL}/evaluator/test_workarounds.py"], cwd=REPO))
        t = subprocess.run([sys.executable, "-m", "unittest", "test_workarounds"], cwd=cp / "evaluator",
                           capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "OVERRIDE": ""})
    N3 = {"test_workarounds": t.returncode == 0}
    # N4: Vbc reproduces row 58's committed Vbc (battery, row 30) and main-103-104's kept Vbc records
    _run(L, [L.job(rd_ka(), "edit", "Vbc", s, pythonpath=PYPATH) for s in KA_SEEDS]
         + [L.job(RD_R30, "edit", "Vbc", s, pythonpath=PYPATH) for s in R30_SEEDS]
         + [L.job(RD_MAIN, "edit", "TVbc", s, pythonpath=PYPATH) for s in MAIN_SEEDS])
    KA, R = _ka()
    g9 = json.loads((HERE / "out" / "g9-f1" / "report.json").read_text())
    kt = ka_table(L.load(rd_ka(), "edit", "Vbc", KA_SEEDS, strict=True))
    worst = 0.0
    for cid, ref in g9["battery"]["Vbc"].items():
        mine = kt["contrasts"].get(cid, {}).get("per_seed")
        if mine is None:
            continue
        worst = max(worst, max(abs(a - b) for a, b in zip(mine, ref["per_seed"])))
    rd = R.readout(_r30(L, "Vbc"))
    for k in ("immediate", "delayed_2", "delayed_7", "delayed_30"):
        worst = max(worst, abs(rd["RK"][k]["D"] - g9["row30"]["Vbc"]["readout"]["RK"][k]["D"]))
    mref = HERE / "out" / "main-103-104" / "records" / "main-c2-n1500" / "edit" / "Vbc"
    mdiff = []
    for s in MAIN_SEEDS:
        a = json.loads((mref / f"seed{s}.json").read_text())["stats"]
        b = _rec(L, RD_MAIN, "edit", "TVbc", s)["stats"]
        if json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True):
            mdiff.append(s)
    N4 = {"row58_vbc_max_abs_diff": worst, "row58_vbc_reproduces": worst <= 1e-12, "main104_vbc_reproduces": not mdiff,
          "main104_seeds_differing": mdiff}
    ok = all(N0.values()) and all(N1.values()) and all(N2.values()) and all(N3.values()) and \
        N4["row58_vbc_reproduces"] and N4["main104_vbc_reproduces"]
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "N0": N0, "N1": N1, "N1_detail": U["N1"], "N2": N2, "N2_detail": U["N2"], "N3": N3,
           "workaround_tests": t.stderr[-1500:], "N4": N4, "effects": U["effects"],
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in ("N0", "N1", "N2", "N3", "N4", "verdict")}, indent=1, default=str))


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


def _ka():
    sys.path.insert(0, str(HERE))
    import known_answers as KA
    import row30_restudy as R
    return KA, R


def _r30(L, spec, tree="edit", seeds=R30_SEEDS):
    return [{"seed": r["seed"], "summary": r["stats"]} for r in L.load(RD_R30, tree, spec, seeds, strict=True)]


def _jobs(L, spec, ref=None, tgt=True, main=True):
    """Every readout's jobs for a spec (and its reference, when not base on head)."""
    js = [L.job(rd_ka(), "edit", spec, s, pythonpath=PYPATH) for s in KA_SEEDS]
    js += [L.job(RD_R30, "edit", spec, s, pythonpath=PYPATH) for s in R30_SEEDS]
    js += [L.job(RD_EVA, "edit", spec, s, pythonpath=PYPATH) for s in EVA_SEEDS]
    if tgt:
        js += [L.job(RD_TGT, "edit", wspec(spec), s, pythonpath=PYPATH) for s in TGT_SEEDS]
    if main:
        js += [L.job(RD_MAIN, "edit", wspec(spec), s, pythonpath=PYPATH) for s in MAIN_SEEDS]
    return js


def _head_jobs(L):
    js = [L.job(rd_ka(), "head", "base", s, pythonpath=PYPATH) for s in KA_SEEDS]
    js += [L.job(RD_R30, "head", "base", s, pythonpath=PYPATH) for s in R30_SEEDS]
    js += [L.job(RD_EVA, "head", "base", s, pythonpath=PYPATH) for s in EVA_SEEDS]
    js += [L.job(RD_TGT, "head", "base", s, pythonpath=PYPATH) for s in TGT_SEEDS]
    js += [L.job(RD_MAIN, "head", "base", s, pythonpath=PYPATH) for s in MAIN_SEEDS]
    return js


def vbc():
    _floor_ok()
    L = lab()
    for s in ("Vbc", "TVbc"):
        _preflight(L, s)
    _run(L, _head_jobs(L) + _jobs(L, "Vbc"))


def retune():
    _floor_ok()
    L = lab()
    for v in GRID:
        _preflight(L, f"TVbcK{v}")
    _run(L, [L.job(RD_TGT, "edit", f"TVbcK{v}", s, pythonpath=PYPATH) for v in GRID for s in TGT_SEEDS])


def flags(which=None):
    _floor_ok()
    L = lab()
    for f in (which or FLAGS):
        _preflight(L, f"Vbc{f}")
        _preflight(L, f"TVbc{f}")
        _run(L, _jobs(L, f"Vbc{f}"))


def _retune_value(L):
    """The pre-registered rule: KC_HALF at which TVbc's P13 equals head base's, interpolated over the grid."""
    import numpy as np
    key = "P13_summer_loss"
    head = float(np.mean([_rec(L, RD_TGT, "head", "base", s)["stats"][key] for s in TGT_SEEDS]))
    pts = [(195.0, "TVbc")] + [(float(v), f"TVbcK{v}") for v in GRID]
    ys = [(x, float(np.mean([_rec(L, RD_TGT, "edit", sp, s)["stats"][key] for s in TGT_SEEDS]))) for x, sp in pts]
    val = None
    for (x0, y0), (x1, y1) in zip(ys, ys[1:]):
        if (y0 - head) * (y1 - head) <= 0 and y0 != y1:
            val = x0 + (head - y0) * (x1 - x0) / (y1 - y0)
            break
    inside = next((x for x, y in ys if 0.05 <= y <= 0.35), None)
    return {"head_P13": head, "grid": ys, "value_raw": val, "value": None if val is None else float(5 * round(val / 5)),
            "smallest_grid_inside_band": inside}


def confirm():
    """Run the selected re-tune value as VbcKs (KA, R30, TGT); the spec is bound on first call."""
    _floor_ok()
    L = lab()
    rt = _retune_value(L)
    if rt["value"] is None:
        print("P13 RE-TUNE NOT REACHED IN GRID", rt)
        return
    L.add_spec("VbcKs", {"set": {**VBC_W, "KC_HALF": rt["value"]}, "harness": dict(DF)})
    L.add_spec("TVbcKs", {"set": {**VBC_W, "KC_HALF": rt["value"]}})
    _preflight(L, "TVbcKs")
    _run(L, [L.job(rd_ka(), "edit", "VbcKs", s, pythonpath=PYPATH) for s in KA_SEEDS]
         + [L.job(RD_R30, "edit", "VbcKs", s, pythonpath=PYPATH) for s in R30_SEEDS]
         + [L.job(RD_TGT, "edit", "TVbcKs", s, pythonpath=PYPATH) for s in TGT_SEEDS])


# ------------------------------------------------------------------------------------------------ stack check
H2 = ["h2_quit_curve.patch", "h2_quit_curve_evaluator_after_h1.patch", "h2_help_ok.patch"]
H3 = ["h3_plumbing.patch"]


def _apply(td, pf):
    r = subprocess.run(["git", "apply", str(pf)], cwd=td, capture_output=True, text=True)
    return r.returncode == 0, r.stderr.strip()


def stack_port():
    """Amendment 1: the edits are on HEAD; the patch files are not applied. The edit tree's patched files compile, and
    world, patterns and evaluate import with the port's names."""
    OUT.mkdir(parents=True, exist_ok=True)
    L = lab()
    wm = L.dir / "edit" / WMREL
    comp = {f: subprocess.run([sys.executable, "-m", "py_compile", str(L.dir / "edit" / f)],
                              capture_output=True).returncode == 0 for f in PATCHED}
    r = subprocess.run([sys.executable, "-c", "import world, patterns, evaluate; print(world.G9, world.LESSON_ONE_PATH, "
                        "world.KT_FAIL_CREDIT, world.GOAL_SCALE_GB, world.R56_POT, world.QUIT_CURVE, world.SPILL)"],
                       cwd=wm, capture_output=True, text=True,
                       env={**os.environ, "PYTHONPATH": f"{wm}:{wm / 'evaluator'}", "OVERRIDE": "",
                            "PYTHONDONTWRITEBYTECODE": "1"})
    res = {"port": True, "applied": f"edits on HEAD {L.meta['commit'][:9]} (head/ = main {L.meta.get('base', '')[:9]})",
           "compile": comp, "import": {"ok": r.returncode == 0, "out": r.stdout.strip(), "err": r.stderr.strip()[-800:]}}
    (OUT / "stack.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps(res, indent=1, default=str))


def stack():
    if PORT:
        return stack_port()
    OUT.mkdir(parents=True, exist_ok=True)
    L = lab()
    res = {}
    files = sorted(set(DEFAULT_FILES) | set(PATCHED))
    with tempfile.TemporaryDirectory() as td:  # H1 alone, in order, equals the clone's edit tree
        _git_head_tree(td, files)
        res["h1_in_order"] = {pf: _apply(td, HERE / pf) for pf in H1}
        res["h1_equals_clone"] = {f: (Path(td) / f).read_bytes() == (L.dir / "edit" / f).read_bytes()
                                  for f in L.meta["files"]}
    for order_name, order in (("H1 -> H2", H1 + H2), ("H3 -> H1 -> H2", H3 + H1 + H2)):
        if any(not (HERE / pf).exists() for pf in order):
            res[order_name] = {"missing": [pf for pf in order if not (HERE / pf).exists()]}
            continue
        with tempfile.TemporaryDirectory() as td:
            _git_head_tree(td, files)
            ap = {pf: _apply(td, HERE / pf) for pf in order}
            comp = {f: subprocess.run([sys.executable, "-m", "py_compile", f], cwd=td, capture_output=True).returncode == 0
                    for f in PATCHED}
            imp = None
            if all(ok for ok, _ in ap.values()) and all(comp.values()):
                wm = Path(td) / WMREL
                r = subprocess.run([sys.executable, "-c", "import world, patterns, evaluate; print(world.G9, world.R10_RESTUDY_ITEM, "
                                    "world.R11_CASE_PATH, world.KT_FAIL_CREDIT, world.GOAL_SCALE_GB, world.R56_POT, "
                                    "getattr(world, 'QUIT_CURVE', None), getattr(world, 'SPILL', None))"],
                                   cwd=wm, capture_output=True, text=True,
                                   env={**os.environ, "PYTHONPATH": f"{wm}:{wm / 'evaluator'}", "OVERRIDE": "",
                                        "PYTHONDONTWRITEBYTECODE": "1"})
                imp = {"ok": r.returncode == 0, "out": r.stdout.strip(), "err": r.stderr.strip()[-800:]}
            res[order_name] = {"order": order, "apply": ap, "compile": comp, "import": imp}
    (OUT / "stack.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps(res, indent=1, default=str))


# ------------------------------------------------------------------------------------------------ report
JUDGED = ["B1", "B2", "B3", "B4", "B5", "B6_novice", "B6_reversal", "B7", "B8"]
SIZED = ["B1", "B2", "B3", "B4", "B5"]
EXPECT = {"B1": "+", "B2": "+", "B3": "null", "B4": "null", "B5": "+", "B6_novice": "+", "B6_reversal": "-", "B7": "+",
          "B8": "-0"}


def b1_verdict(u):
    if u["g_95"][0] <= 0:
        return "B1 SIGN NOT REACHED"
    z = u["z_from_published"]
    return "B1 SIGN AND SIZE" if abs(z) <= 1 else ("B1 SIGN, SIZE SHORT" if z < -1 else "B1 SIGN, SIZE OVER")


def _dir(cid, ch, se, g_new, g_old):
    exp = EXPECT.get(cid)
    if abs(ch) <= 2 * se:
        return "no clear move"
    if exp == "null":
        return "toward" if abs(g_new) < abs(g_old) else "away"
    if exp == "-0":  # B8: the published reversal (- or 0)
        return "toward" if ch < 0 else "away"
    s = 1 if exp == "+" else -1
    return "toward" if s * ch > 0 else "away"


def _ka_block(L, spec, ref_tree, ref_spec):
    t_ref = ka_table(L.load(rd_ka(), ref_tree, ref_spec, KA_SEEDS, strict=True))
    t = ka_table(L.load(rd_ka(), "edit", spec, KA_SEEDS, strict=True))
    cmp = ka_compare(t_ref, t)
    rows = {}
    for cid in JUDGED + ["B9"]:
        u = t["contrasts"].get(cid)
        if u is None:
            continue
        if u.get("verdict") == "NOT EXPRESSIBLE":
            rows[cid] = {"verdict": "NOT EXPRESSIBLE"}
            continue
        chd = cmp["rows"].get(cid, {}).get("change_D")
        ch, se = (chd["mean"], chd["se"]) if isinstance(chd, dict) else (None, None)
        r = {"g": u["g"], "g_95": u.get("g_95"), "P": u.get("p_expected"), "z": u.get("z_from_published"),
             "verdict": u["verdict"], "g_ref": t_ref["contrasts"][cid]["g"], "change_D": ch, "se": se}
        if isinstance(ch, (int, float)) and isinstance(se, (int, float)):
            r["direction"] = _dir(cid, ch, se, u["g"], t_ref["contrasts"][cid]["g"])
        rows[cid] = r
    Z = {x: sum(abs(tb["contrasts"][c]["z_from_published"]) for c in SIZED) for x, tb in (("new", t), ("ref", t_ref))}
    Wv = {x: sum(1 - tb["contrasts"][c]["p_expected"] for c in JUDGED) for x, tb in (("new", t), ("ref", t_ref))}
    gap = ("NARROWS THE GAP" if Z["new"] < Z["ref"] and Wv["new"] < Wv["ref"] else
           "WIDENS THE GAP" if Z["new"] > Z["ref"] and Wv["new"] > Wv["ref"] else "MIXED")
    return {"contrasts": rows, "b1_verdict": b1_verdict(t["contrasts"]["B1"]), "Z": Z, "W": Wv, "gap": gap,
            "published": t["published"]}


def _paired(a_recs, b_recs, k=K3):
    """Per key of two record lists (same seeds): paired change at k SE, or bit-identical."""
    import numpy as np
    a = {r["seed"]: r["stats"] for r in a_recs}
    b = {r["seed"]: r["stats"] for r in b_recs}
    seeds = sorted(a)
    assert seeds == sorted(b), (seeds, sorted(b))
    out = {}
    for key in a[seeds[0]]:
        va, vb = [a[s].get(key) for s in seeds], [b[s].get(key) for s in seeds]
        if any(not isinstance(x, (int, float)) or x is None for x in va + vb):
            continue
        if all(x == y for x, y in zip(va, vb)):
            out[key] = {"identical": True}
            continue
        ps = paired_sign([y - x for x, y in zip(va, vb)], k=k)
        out[key] = {"before": float(np.mean(va)), "after": float(np.mean(vb)), "change": ps["mean"], "se": ps["se"],
                    "sign": ps["sign"], "moves_3se": ps["sign"] in ("+", "-")}
    return out


def _flatten_eva(recs):
    out = []
    for r in recs:
        st = r["stats"]
        flat = st.get("E") or st.get("evals") or st
        out.append({"seed": r["seed"], "stats": {k: v for k, v in flat.items() if isinstance(v, (int, float))}})
    return out


def _flatten_main(recs):
    out = []
    for r in recs:
        flat = {}

        def walk(x, pre=""):
            if isinstance(x, dict):
                for k, v in x.items():
                    walk(v, f"{pre}{k}" if not pre else f"{pre}.{k}")
            elif isinstance(x, (list, tuple)):
                for j, v in enumerate(x):
                    walk(v, f"{pre}[{j}]")
            elif isinstance(x, (int, float)) and not isinstance(x, bool):
                flat[pre] = float(x)
        walk(r["stats"]["all"])  # by_fn holds the same keys by caller
        out.append({"seed": r["seed"], "stats": flat})
    return out


def _read(L, spec, ref_tree, ref_spec):
    """Every readout of spec against its reference (head base for Vbc; Vbc for a flag)."""
    KA, R = _ka()
    rep = {"KA": _ka_block(L, spec, ref_tree, ref_spec)}
    rd = R.readout(_r30(L, spec))
    rr = R.readout(_r30(L, ref_spec, ref_tree))
    rep["R30"] = {"verdict": rd["verdict"], "RK": {k: {x: rd["RK"][k][x] for x in ("D", "se", "sign", "g")}
                                                   for k in ("immediate", "delayed_2", "delayed_7", "delayed_30")},
                  "A30": rd["A"]["delayed_30"]["D"], "ref_verdict": rr["verdict"],
                  "bit_identical_to_ref": all(a["digest"] == b["digest"] for a, b in zip(
                      L.load(RD_R30, "edit", spec, R30_SEEDS, strict=True), L.load(RD_R30, ref_tree, ref_spec, R30_SEEDS, strict=True)))}
    ea = L.load(RD_EVA, ref_tree, ref_spec, EVA_SEEDS, strict=True)
    eb = L.load(RD_EVA, "edit", spec, EVA_SEEDS, strict=True)
    rep["EVA"] = {"bit_identical_to_ref": all(a["digest"] == b["digest"] for a, b in zip(ea, eb)),
                  "keys": _paired(_flatten_eva(ea), _flatten_eva(eb))}
    rep["KA_bit_identical_to_ref"] = all(a["digest"] == b["digest"] for a, b in zip(
        L.load(rd_ka(), ref_tree, ref_spec, KA_SEEDS, strict=True), L.load(rd_ka(), "edit", spec, KA_SEEDS, strict=True)))
    wref = "base" if ref_tree == "head" else wspec(ref_spec)
    ta = {r["seed"]: r["stats"] for r in L.load(RD_TGT, ref_tree, wref, TGT_SEEDS, strict=True)}
    tb = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", wspec(spec), TGT_SEEDS, strict=True)}
    rep["TGT"] = side_effects(ta, tb, bands=fit_config_bands(L.dir / "head" / WMREL))
    ma = L.load(RD_MAIN, ref_tree, wref, MAIN_SEEDS, strict=True)
    mb = L.load(RD_MAIN, "edit", wspec(spec), MAIN_SEEDS, strict=True)
    rep["MAIN"] = {"bit_identical_to_ref": all(a["digest"] == b["digest"] for a, b in zip(ma, mb)),
                   "keys": {k: v for k, v in _paired(_flatten_main(ma), _flatten_main(mb)).items() if not v.get("identical")}}
    return rep


def _summary(name, rep, bands_main):
    ka_away = [c for c, r in rep["KA"]["contrasts"].items() if r.get("direction") == "away"]
    tg = rep["TGT"]
    t_away = tg.get("moved_away_from_band") or []
    m_away = []
    for k, v in rep["MAIN"]["keys"].items():
        b = bands_main.get(k.split(".")[-1])
        if b and v.get("moves_3se"):
            lo, hi = b
            d0 = 0 if lo <= v["before"] <= hi else min(abs(v["before"] - lo), abs(v["before"] - hi))
            d1 = 0 if lo <= v["after"] <= hi else min(abs(v["after"] - lo), abs(v["after"] - hi))
            if d1 > d0:
                m_away.append(k)
    away = ka_away + list(t_away) + m_away
    return {"ka_away": ka_away, "targets_away": t_away, "main_banded_away": m_away,
            "verdict": f"{name} ON VBC: RECOMMEND ON" if not away else f"{name} ON VBC: CARRY OFF ({', '.join(away)})"}


import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
MAIN_BANDS = _SB.restore("model/diag/h1_memory.py:MAIN_BANDS", {"TG_ratio": (1.8, float("inf")),
                                                                "IL1_d1": (0.20, 0.70),
})  # main_reads_103_104's banded keys (its docstring)
NEXT = {"18": "re-tune the moved targets (the goals rows) before adoption",
        "55": "F1's A_S for a studied solution, and a known-answer size for worked examples at a delay",
        "56": "an age or task moderator of potentiation with a source (B8)",
        "10": "read the moved key's source (LE_d: Pan & Rickard 2018); a fix-queue row",
        "11": "read the moved keys' sources (the case-lesson statistics); a fix-queue row"}


def report():
    _floor_ok()
    L = lab()
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": json.loads((OUT / "floor.json").read_text())["verdict"]}
    rep["Vbc"] = _read(L, "Vbc", "head", "base")
    rep["Vbc"]["R30"]["pattern"] = ("ROW 30 SIGN PATTERN MET" if rep["Vbc"]["R30"]["verdict"].startswith("SIGN PATTERN MET")
                                    else f"ROW 30 SIGN PATTERN NOT MET ({rep['Vbc']['R30']['verdict']})")
    try:
        rt = _retune_value(L)
        rt["verdict"] = (f"P13 RE-TUNE: KC_HALF {rt['value']:g} (CALIBRATION: one target, spent seeds, interpolated)"
                         if rt["value"] is not None else f"P13 RE-TUNE NOT REACHED IN GRID ({GRID[-1]})")
        if rt["value"] is not None and "VbcKs" in L.meta["specs"]:
            rk = _ka_block(L, "VbcKs", "edit", "Vbc")
            ta = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", "TVbc", TGT_SEEDS, strict=True)}
            tb = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", "TVbcKs", TGT_SEEDS, strict=True)}
            th = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "head", "base", TGT_SEEDS, strict=True)}
            bands = fit_config_bands(L.dir / "head" / WMREL)
            r30 = _paired([{"seed": r["seed"], "stats": {k: r["summary"]["RK"]["massed_restudy"][k][0]
                                                       - r["summary"]["RK"]["massed_practice"][k][0]
                                                       for k in ("delayed_7", "delayed_30")}} for r in _r30(L, "Vbc")],
                          [{"seed": r["seed"], "stats": {k: r["summary"]["RK"]["massed_restudy"][k][0]
                                                       - r["summary"]["RK"]["massed_practice"][k][0]
                                                       for k in ("delayed_7", "delayed_30")}} for r in _r30(L, "VbcKs")], k=2.0)
            costs = [c for c in ("B1", "B7") if rk["contrasts"][c].get("direction") == "away"]
            costs += [f"row 30 {k}" for k, v in r30.items() if v.get("sign") == "+"]
            rt["confirm"] = {"KA_vs_Vbc": rk, "row30_vs_Vbc": r30,
                             "targets_vs_TVbc": side_effects(ta, tb, bands=bands),
                             "targets_vs_head": side_effects(th, tb, bands=bands),
                             "verdict": "P13 RE-TUNE COSTS " + ", ".join(costs) if costs else "P13 RE-TUNE: NO KNOWN-ANSWER COST"}
        rep["retune"] = rt
    except AssertionError as e:
        rep["retune"] = {"missing": str(e)}
    rep["flags"] = {}
    for f in FLAGS:
        try:
            r = _read(L, f"Vbc{f}", "edit", "Vbc")
        except AssertionError as e:
            rep["flags"][f] = {"missing": str(e)}
            continue
        s = _summary(f"R{f}", r, MAIN_BANDS)
        if "CARRY OFF" in s["verdict"]:
            s["next_action"] = NEXT[f]
        if f in ("10", "11"):
            s["evaluator"] = (f"R{f} ON VBC: EVALUATOR BIT-IDENTICAL" if r["KA_bit_identical_to_ref"]
                              and r["R30"]["bit_identical_to_ref"] and r["EVA"]["bit_identical_to_ref"]
                              else f"R{f} ON VBC: EVALUATOR MOVES")
        r["summary"] = s
        rep["flags"][f] = r
    p = json.loads((OUT / "stack.json").read_text()) if (OUT / "stack.json").exists() else {}
    if PORT:  # Amendment 1
        ok = rep["floor"] == "FLOOR PASS" and p.get("port") and all(p["compile"].values()) and p["import"]["ok"]
        rep["patch"] = ("PORT: APPLIED AND COMMITTED" if ok else
                        f"PORT NOT READY: floor {rep['floor']}, stack {'checked' if p else 'not run'}")
        rep["R10"] = R10_PORT_NOTE
        p = {}
    ok_h1 = p and all(a for a, _ in p["h1_in_order"].values()) and all(p["h1_equals_clone"].values())
    st = {k: p.get(k, {}) for k in ("H1 -> H2", "H3 -> H1 -> H2")}
    ok_stack = all(v.get("apply") and all(a for a, _ in v["apply"].values()) and all(v["compile"].values())
                   and v["import"] and v["import"]["ok"] for v in st.values() if "missing" not in v)
    missing = [k for k, v in st.items() if "missing" in v]
    if not PORT:
        rep["patch"] = ("PATCH READY FOR MAIN SESSION" + (f" (not checked: {missing})" if missing else "")
                        if rep["floor"] == "FLOOR PASS" and ok_h1 and ok_stack else
                        f"PATCH NOT READY: floor {rep['floor']}, H1 in order {bool(ok_h1)}, stacks {ok_stack}")
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    v = rep["Vbc"]
    print("floor", rep["floor"], "| patch", rep["patch"])
    print("Vbc:", v["KA"]["b1_verdict"], v["KA"]["gap"], "Z", v["KA"]["Z"], "W", v["KA"]["W"], v["R30"]["pattern"])
    for c, r in v["KA"]["contrasts"].items():
        print(f"  {c:12s}", {k: r.get(k) for k in ("g", "P", "z", "verdict", "direction")})
    print("  targets moved:", v["TGT"].get("moved_beyond_seed_sd"), "away:", v["TGT"].get("moved_away_from_band"))
    print("retune:", {k: rep["retune"].get(k) for k in ("head_P13", "grid", "value", "smallest_grid_inside_band", "verdict")})
    for f, r in rep["flags"].items():
        if "summary" in r:
            print(f, r["summary"]["verdict"], "| B1", r["KA"]["contrasts"]["B1"].get("direction"), "B7",
                  r["KA"]["contrasts"]["B7"].get("direction"), r["summary"].get("evaluator", ""))


if __name__ == "__main__":
    {"build": build, "setup": setup, "floor": floor, "vbc": vbc, "retune": retune,
     "flags": lambda: flags(sys.argv[2:] or None), "confirm": confirm, "stack": stack,
     "report": report}[sys.argv[1]]()
