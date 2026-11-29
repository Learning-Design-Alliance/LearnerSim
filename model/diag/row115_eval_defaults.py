"""
Fix-queue row 115 (21 Nov 2026): the evaluator's convenience defaults, screened for advice. The sink audit
(out/audit/sink-audit-2026-11-16.md, line 29; judgement_screen.py's docstring) classed 44 evaluator, curriculum-policy and
spec defaults as "convenience default: the designs run it as given" (out/audit/judgement-parameters-2026-11-12.json,
rationale_class), so their effect on advice was never measured. This row sweeps the 18 evaluator default records (the 15
"convenience default" ones and the 3 "scale choice" brackets, the 18 of judgement_screen.py's docstring) and choose()'s
two shares (row 113, now world constants CHOOSE_NEWEST, CHOOSE_COMPOSITE), one at a time, on the advice comparisons
E1, E2, E3, E6, E7, E9 and E10 (rows 108 and 109's set; E4, E5, E11-E13 have no reference arm, E8 is a count of
curriculum attempts). A default whose alternatives change no recommendation is SETTLED FOR ADVICE; one that changes a
recommendation becomes a design input the designer must state. DEVELOPMENT EVIDENCE ON SPENT SEEDS: a reading on
the release base, not a fit, a registration or a flight. No pinned file is edited (world.py, patterns.py, the simulator
statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py). No corpus is opened,
nothing unpublished is read, ASSISTments 2012 and sealed data are not touched (spent seeds only, asserted by
clone_lab in every job). This docstring is the pre-registration; the file is committed alone, before any run of it
(no smoke run was made: before committing, an import check and a compile-only check of the wrappers and of FL5's
`took` on every alternative, with the readout replaced by plain compile calls; no simulation ran, no outcome was
computed).

OUT OF SCOPE, with the reason. The 26 spec default categories (a working note not in this repository) are intake categories for the
spec checker; the evaluator does not read that file (its population defaults are levers.yaml's, swept below).
practice_game(days=40) (PG_DAYS) is a patterns.py harness window; no evaluator design calls it.

BASE (REL, the release base), set at runtime exactly as row 109: Vbc + G9_R102 1 + OCC_SD .32 = {G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD 0.32}, HEAD's other defaults (QUIT_CURVE 0; ELIM_NO_CORRECT 1; the
rows 72/73 switches live only in diag/row72_73_lab.patch, which is not applied, so they are off), evaluator harness
evaluate.R58_DESIGN_FIX True. G_STAB is at its default (3.0) throughout: row 109 found E10 reverses at G_STAB 6 (the top
of the screen range), so every E10 reading here is conditional on G_STAB 3 and is reported so.

THE CLONE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + diag/row115_slot_tau.patch, which lifts evaluate.py's
in-session fatigue literal (0.05 per practice slot, three sites: _restudy_fixed, the R30 restudy branch, _practice_body)
to the module constant SLOT_TAU = 0.05 (evaluator/, not pinned; staged as a patch and applied to the clone only; the
default equals the literal, so it is bit-identical at default, FL0). Every other knob is set without editing a file:
  - world constants (CHOOSE_NEWEST, CHOOSE_COMPOSITE) through the spec's `set`;
  - evaluate.py module attributes (SLOT_TAU, FACT_DIFF) through the spec's `harness` (row 108's eva_readout sets and
    asserts them);
  - levers.yaml and compile.py defaults through the spec's `plan: {row115: ...}`, applied in the job's own process by
    this file's readout (adv_readout), which wraps compile.load_levers (catalogue_defaults and the population fields'
    `default`), compile.compile_arm (a phase that does not state order / hints / feedback / attempts_per_skill gets the
    alternative; lesson phases untouched; this is exactly where compile_arm's literal defaults apply) and
    compile.compile_design (the above-grade factor, where compile set it to its literal .6). The readout records each
    compiled plan's settings (`stats.plans`), so FL5 can check every alternative took.
Readouts: row 108's eva_readout (N 400; each design's arms on branches of one warm world), imported, through adv_readout
("adv-n400"); and row 109's e10_readout (design (d) and E10 only), imported, through adv_readout ("adv-e10-n400").

THE 18 RECORDS AND CHOOSE()'S TWO SHARES: what each reaches, and its range. Reach is read from the code before
registering (evaluate.py run_facts / _practice_body, compile.py compile_design / compile_arm / expand_catalogue).
"Judgement" means no published value was read for this row; a lead is named where one exists and is NOT READ.
  RUN, E10 only (catalogue pattern "Game-Based Mastery Learning" in design (d) expands to mastery-learning,
  retrieval-practice, spacing, competition-leaderboards, feedback-timing; the fact engine reads its session days and the
  mastery block's criterion and max_attempts, nothing else). 31 seeds each.
    1  catalogue_defaults.spacing.sessions [0, 1, 3, 7, 14] (expanding). A discrete design choice; alternatives, by
       judgement, same 14-day window: EQUAL [0, 3, 7, 10, 14] (same count and span, equal gaps; the expanding-vs-equal
       contrast of Landauer & Bjork 1978 and Karpicke & Roediger 2007 is a lead, not read), SHORT [0, 1, 2, 3, 4] (same
       count, compressed), FEW [0, 7, 14] (three sessions), MANY [0, 1, 2, 4, 7, 10, 14] (seven sessions).
    2  catalogue_defaults.mastery-learning.criterion .8 ("conventional 80%", no source recorded). Judgement: odds x0.5 and
       x2 (judgement_screen.py's rule for probabilities): 2/3 and 8/9. (Mastery-learning programmes' 80-90% criteria,
       e.g. the Kulik, Kulik & Bangert-Drowns 1990 meta-analysis, are a lead, not read.)
    3  catalogue_defaults.mastery-learning.max_attempts 12 (no source). Judgement: x0.5 and x2, 6 and 24.
    4  evaluate.FACT_DIFF 2.0 (the fact paradigm's difficulty mean, a logit intercept; as p9_testing). Judgement:
       -1 and +1 logit (judgement_screen.py's rule for logit intercepts), 1.0 and 3.0.
  RUN, full readout (E1-E10). 16 seeds each (SEEDS[:16]).
    5  evaluate session fatigue, 0.05 per slot (SLOT_TAU; "as world.py school_day", whose own literal is unchanged, so
       only the designs' sessions move). Judgement: x0.5 and x2, .025 and .10.
    6  compile above_factor .6 (content above grade; design (c), so E9). Range: .4 and .8, the evaluator's own bracket
       (levers.yaml worlds above_severe / above_mild, record 11 below; a judgement bracket, no source).
    7  compile_arm's phase defaults (the substantive half of compile.DEFAULT_LEVER_VALUES): order "blocked" and hints
       "on" for a practice phase that states neither. Discrete; alternatives ORDER interleaved, HINTS off. (feedback is
       record 7's third field: inert, below.)
    8  levers.yaml population defaults for ages 6-11 (design (a) leaves prior_spread unknown; (c) leaves
       prior_attainment and prior_spread unknown). Discrete; alternatives SPREAD narrow (outputs on the middle half),
       ATTAIN novice (bottom third), ATTAIN advanced (top third). content_vs_grade's default reaches no comparison: inert.
    9  choose()'s newest_share CHOOSE_NEWEST .7 and composite_share CHOOSE_COMPOSITE .3 (row 113; curriculum policy, no
       source). Judgement: odds x0.5 and x2: newest 7/13 (.538) and 14/17 (.824), composite 3/17 (.176) and 6/13 (.462).
  RUN AS INERT, full readout, seeds 0-3 each, one at a time (code reading says each reaches no comparison):
    W  (mastery.window) catalogue_defaults.mastery-learning.window 4 -> 8: run_facts never reads window; design (b)'s mastery check
       states its own.
    F  (fading.assist_share) catalogue_defaults.fading.assist_share [1, .5, 0] -> [1, 0]: Game-Based Mastery has no fading principle; (b)
       states its own.
    C  (catalogue.categorical) the categorical catalogue defaults (retrieval-practice activity -> restudy; competition-leaderboards -> no board,
       no features; feedback-timing -> delayed; worked-examples activity -> retrieval; interleaving order -> blocked): the
       fact engine reads no activity, board or feedback, and (d) uses no worked-examples or interleaving principle.
    B  (phase.feedback) feedback default immediate_correct -> explanation, delayed: _practice_body passes no feedback type to attempt();
       only "refutation" is read (record 7's third field).
    A  (phase.attempts_per_skill) attempts_per_skill default 6 -> 12: every practice phase in (a)-(d) states it except (b)'s mastery check, where the
       mastery block's max_attempts governs.
    G  (pop.content_vs_grade) population default content_vs_grade "at" -> "above": every design (a)-(c) states it; (d) is adult (no default
       applies) and the fact engine refuses population settings.
  NOT RUN: unreachable by construction (each stated, with its reason).
    compile below_factor 1.5: no design states content below grade, so the branch never runs.
    compile.DEFAULT_LEVER_VALUES as a dict, and the format default: the dict is read only to list levers_active in the
       plan report (compile.py l. 560); every design states content.format.
    levers.yaml worlds above_mild / above_severe, kc_half_short / long, sp_g2_low / high, g_stab_low / high (the 3 "scale
       choice" records and record 11): read only by the ensemble's named worlds, never by the base world these
       comparisons run in (G_STAB and KC_HALF themselves are rows 109 and 110).
    evaluate report tolerance max(2 SE, .002), robustness .75, imm-d30 .01: verdict words in aggregate_design and
       report.py, computed after the E values; they reach no E value.
    the narrative population defaults (ell_share, motivation_orientation, anxiety, self_efficacy "unknown"): no
       simulator setting reads them ("no check run when unknown").

THE RULE (row 108's, imported from diag/row108_advice.py: classify, summarise, M, M_SENS, K; and row 109's paired end,
imported from diag/row109_dropped_inputs.py: b_end). Per comparison c and alternative a, paired with REL on its seeds:
Delta_s = g_a,s - g_REL,s; shift = mean Delta, SE_D its paired SE; MOVES when |shift| >= 3 SE_D. The alternative's
g_a = g-bar_REL(31) + shift, SE_a = sqrt(SE_REL(31)^2 + SE_D^2), classified by row 108's classify at m = .05 SD (I3 =
g +- 3 SE: ARM AHEAD (I3 >= +m), NO MATERIAL DIFFERENCE (inside (-m, +m)), REFERENCE AHEAD (<= -m), else OPEN). .02 and
.10 printed beside, deciding nothing. DOES NOT REACH c when c's per-seed raw difference d is bit-identical to REL's on
every seed. The margin is a judgement (row 233, David's to set).

VERDICTS (strings fixed here). Per default K (its alternatives together), over the comparisons it reaches:
  "ROW 115 <K>: DOES NOT REACH E1-E10 (bit-identical on seeds <s>)" if no comparison is reached at any alternative;
  "ROW 115 <K>: BASE OPEN AT <c>" if a reached comparison's REL label is OPEN (shifts reported only);
  "ROW 115 <K>: A DESIGN INPUT: THE RECOMMENDATION CHANGES AT <c alt (label)>; ..." if any reached comparison at any
      alternative is SETTLED in a class other than REL's;
  "ROW 115 <K>: NOT RESOLVED AT <n> SEEDS AT <c alt>, ..." if any is OPEN (none changes);
  "ROW 115 <K>: SETTLED FOR ADVICE (no recommendation changes on <comparisons reached>; largest shift <v> SD at <c alt>)".
  Inert defaults (W, F, C, B, A, G): "ROW 115 <K>: DOES NOT REACH E1-E10 (bit-identical on seeds 0-3)" if every
      comparison's d is bit-identical, else "ROW 115 <K>: REACHES <comparisons>: NOT READ AT 4 SEEDS (next: 16 seeds)".
  OVERALL: "ROW 115: SETTLED FOR ADVICE: <defaults>; DESIGN INPUTS: <defaults>; NOT RESOLVED: <defaults>; DO NOT REACH:
      <defaults>". Recommendation (to David; no decision is made here): a SETTLED default may stay a convenience default
      with its measured shifts disclosed; a DESIGN INPUT default is asked of the designer (an intake question, no silent
      default) or given a sourced value before its comparison is reported.

FLOOR (nothing is read unless FL0-FL5 pass, else "ROW 115: FLOOR FAIL: NOT READ (<checks>)"; a failure is fixed only by
a dated amendment committed before the read it affects). Control centres computed before registering:
  FL0  NULL: the base spec (every flag off) on edit/ equals head/ by digest, full readout, seed 0 (the patch is a no-op at
       SLOT_TAU .05). Centre: identical.
  FL0b EXPLICIT DEFAULTS (C2X): REL with every knob set explicitly to its default through the same plumbing (CHOOSE_* .7,
       .3; SLOT_TAU .05; FACT_DIFF 2.0; catalogue_defaults as levers.yaml has them; phase defaults order blocked, hints
       on, feedback immediate_correct / immediate, attempts_per_skill 6; population defaults mixed, at, wide; above
       factor .6) equals REL by digest, full readout, seed 0. Centre: identical (the wrappers change nothing at default).
  FL1  REPRODUCTION: REL on this clone equals row 109's kept REL records (diag/out/row109/records/evs-n400/edit/REL, and
       e10-n400/edit/REL for the E10-only readout) in digest, E and comp, on all 31 seeds. Expected exact: no simulator
       or evaluator file changed between row 109's clone and HEAD, and FL0 shows the patch is inert at
       default. If not exact: "BASE DIFFERS" with the per-seed differences.
  FL2  PLANTS (parent side; resolution shown before anything is read). The flip goes on the base's own records
       (row 109's Amendment 1: a plant on a real point can coincide with that point's own reading).
       a  A flip of E10: a synthetic alternative made of REL's own E10 records, every seed's g and d negated, read through
          this row's per-default verdict: it must read SETTLED FOR ADVICE: REFERENCE AHEAD and be listed as a change.
       b  Shifts of +.10 and -.10 SD (two margins) added to E9's per-seed g on the mirror's records (M32, below; true
          shift 0 in distribution, so the paired noise is real). E9's REL label is expected NO MATERIAL DIFFERENCE (row
          109: +.005, SE .006 at 31); +.10 must read ARM AHEAD and -.10 REFERENCE AHEAD (the direction, not only the
          size), each listed as a change. If REL's E9 is not NO MATERIAL DIFFERENCE, the plants go on E6 instead.
  FL3  INERT (E10): NOTICE_0 x2 (2.0 -> 4.0; read only in attempt() and a sitting's response, neither on the fact path)
       on the E10-only readout, seeds 0-7: E10 digest equal to REL's on every seed. Centre exactly 0 by code reading.
  FL4  MIRROR: M32 = REL with OCC_SD -.32, full readout, seeds 0-15, paired with REL (row 239's argument: the occasion
       draw z is N(0, 1) from its own stream, so -.32 z and +.32 z have the same joint law; a control the size of a
       treatment). Pass: at most 1 of E1, E2, E3, E6, E7, E9 moves at 3 paired SE (t with 15 df: P(|t| >= 3) = .009
       each, so 2 or more of 6 by chance has probability about .0013), and E10 is bit-identical.
  FL5  TOOK: every alternative's compiled plan (`stats.plans`) shows the alternative where it applies and REL's shows
       the default (e.g. design (d)'s game_based_mastery session days, its mastery block, (c)'s above factor, (a)'s
       analysis subset, the phase orders and hints, (c)'s subset); world and evaluate settings are asserted in the job.

PRIORS (before any run). E10 moves with the schedule and the mastery block (more sessions and a stricter or longer
mastery block mean more retrieval in the arm), and with FACT_DIFF (harder facts, lower recall in both arms); E10 is
+1.59 g at G_STAB 3 with SE .011, so a change of label would need a shift of about -1.5 g: SHORT (all sessions in days
0-4) is the likeliest to shrink it most. Among the full-readout knobs: hints off and interleaved order change both arms
of every component comparison and could move E1-E3 by a few hundredths; the population subsets (narrow, novice,
advanced) change which learners are read, and E9 (+.005) and E6 (-.026) sit near the margin, so they are the likeliest
to be NOT RESOLVED or to cross it; SLOT_TAU and the choose() shares should move nothing beyond a few hundredths.

COMPUTE AND PLACEMENT (section 11; local only). Measured on row 109's kept records
(diag/out/row109/records, the same readouts on the same tree): full readout median 69.9 s a job, max 76.7 s; E10-only
0.4 s. Peak memory about .4 GB a worker (row 109's placement); the limit is the bash cgroup's 13,674 MB
(memory.limit_in_bytes), so 4 workers fit with room. Device: this container's CPU, 4 workers (nproc 4), nice 10, one
BLAS thread each. Jobs: full 2 (FL0) + 1 (C2X) + 31 (REL) + 16 (M32) + 24 (inert) + 13 x 16 (full knobs) = 282, about
282 x 70 x 1.2 / 4 = 99 min; E10-only 31 + 8 + 10 x 31 = 349, about 3 min. Stages in order: (1) floor jobs (FL0, C2X,
REL full 31, REL E10 31, N0X2), (2) the E10-only knobs, (3) M32 and the inert defaults, (4) the full-readout knobs.
Registered fallback: if after stage 3 the elapsed time plus stage 4's projection (its jobs x the measured mean seconds of
stages 1-3's full jobs x 1.2 / 4) exceeds 2 h 30 min, stage 4 runs on seeds 0-7 and the report says so. Launched
detached (setsid) with a tracked watcher beside it (CLAUDE.md); resumable (a finished record is never re-run); checkpoint
= the per-job record files. Scratch under shared.paths.scratch_root() (LDA_SCRATCH_DIR = a working copy's
row115/), deleted at the end; records kept in diag/out/row115/records/ (about 2 MB).

    LDA_SCRATCH_DIR=<scratch>/row115 python3 diag/row115_eval_defaults.py setup
    LDA_SCRATCH_DIR=<scratch>/row115 python3 diag/row115_eval_defaults.py go [hours] [seeds_full]
    LDA_SCRATCH_DIR=<scratch>/row115 python3 diag/row115_eval_defaults.py report
"""
from __future__ import annotations

import copy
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
sys.path.insert(0, str(HERE))
import row108_advice as R108  # noqa: E402  (row 108's rule and readout; imported, not copied)
import row109_dropped_inputs as R109  # noqa: E402  (row 109's paired end, E10-only readout and base; imported)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT, paired_sign  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "lab"
OUT = HERE / "out" / "row115"
KEEP = OUT / "records"
R109_KEEP = HERE / "out" / "row109" / "records"
PATCH = HERE / "row115_slot_tau.patch"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
S16, S8, S4 = SEEDS[:16], SEEDS[:8], SEEDS[:4]
DF = dict(R109.DF)
REL_SET = dict(R109.REL_SET)
COMPS = list(R109.B_COMPS)  # E1, E2, E3, E6, E7, E9, E10
MIRROR_COMPS = list(R109.MIRROR_COMPS)
FULL = Readout.custom("row115_eval_defaults:adv_readout", {}, name="adv-n400")
E10R = Readout.custom("row115_eval_defaults:adv_readout", {"e10": True}, name="adv-e10-n400")
GBM = "game_based_mastery"

CAT_DEFAULT = {"spacing": {"sessions": [0, 1, 3, 7, 14]},
               "mastery-learning": {"mastery": {"criterion": 0.8, "window": 4, "max_attempts": 12}},
               "fading": {"assist_share": [1.0, 0.5, 0.0]},
               "retrieval-practice": {"activity": "retrieval"},
               "competition-leaderboards": {"social": {"leaderboard": True}, "features": ["public_ranking",
                                                                                         "points_for_completion"]},
               "feedback-timing": {"feedback": {"type": "immediate_correct", "timing": "immediate"}},
               "worked-examples": {"activity": "worked_example"},
               "interleaving": {"order": "interleaved"}}
PHASE_DEFAULT = {"order": "blocked", "hints": "on", "feedback": {"type": "immediate_correct", "timing": "immediate"},
                 "attempts_per_skill": 6}
POP_DEFAULT = {"prior_attainment": "mixed", "content_vs_grade": "at", "prior_spread": "wide"}


def _mast(**kw):
    return {"mastery-learning": {"mastery": {"criterion": 0.8, "window": 4, "max_attempts": 12, **kw}}}


# default -> (record, readout, {alternative: spec delta}); a spec delta is {"set", "harness", "plan"} pieces
KNOBS = {
    "spacing.sessions": ("catalogue_defaults.spacing.sessions", "e10", {
        "EQUAL": {"plan": {"catalogue": {"spacing": {"sessions": [0, 3, 7, 10, 14]}}}},
        "SHORT": {"plan": {"catalogue": {"spacing": {"sessions": [0, 1, 2, 3, 4]}}}},
        "FEW": {"plan": {"catalogue": {"spacing": {"sessions": [0, 7, 14]}}}},
        "MANY": {"plan": {"catalogue": {"spacing": {"sessions": [0, 1, 2, 4, 7, 10, 14]}}}}}),
    "mastery.criterion": ("catalogue_defaults.mastery-learning.criterion", "e10", {
        "lo": {"plan": {"catalogue": _mast(criterion=2 / 3)}}, "hi": {"plan": {"catalogue": _mast(criterion=8 / 9)}}}),
    "mastery.max_attempts": ("catalogue_defaults.mastery-learning.max_attempts", "e10", {
        "lo": {"plan": {"catalogue": _mast(max_attempts=6)}}, "hi": {"plan": {"catalogue": _mast(max_attempts=24)}}}),
    "FACT_DIFF": ("evaluate.FACT_DIFF", "e10", {
        "lo": {"harness": {"evaluate.FACT_DIFF": 1.0}}, "hi": {"harness": {"evaluate.FACT_DIFF": 3.0}}}),
    "SLOT_TAU": ("evaluate session fatigue tau - 0.05 per slot", "full", {
        "lo": {"harness": {"evaluate.SLOT_TAU": 0.025}}, "hi": {"harness": {"evaluate.SLOT_TAU": 0.10}}}),
    "above_factor": ("compile above_factor (content above grade)", "full", {
        "lo": {"plan": {"above_factor": 0.4}}, "hi": {"plan": {"above_factor": 0.8}}}),
    "phase.order": ("compile.DEFAULT_LEVER_VALUES (order)", "full", {
        "interleaved": {"plan": {"phase_defaults": {"order": "interleaved"}}}}),
    "phase.hints": ("compile.DEFAULT_LEVER_VALUES (hints)", "full", {
        "off": {"plan": {"phase_defaults": {"hints": "off"}}}}),
    "pop.prior_spread": ("levers.yaml population defaults (prior_spread)", "full", {
        "narrow": {"plan": {"population_defaults": {"prior_spread": "narrow"}}}}),
    "pop.prior_attainment": ("levers.yaml population defaults (prior_attainment)", "full", {
        "novice": {"plan": {"population_defaults": {"prior_attainment": "novice"}}},
        "advanced": {"plan": {"population_defaults": {"prior_attainment": "advanced"}}}}),
    "CHOOSE_NEWEST": ("choose(newest_share=0.7)", "full", {
        "lo": {"set": {"CHOOSE_NEWEST": 7 / 13}}, "hi": {"set": {"CHOOSE_NEWEST": 14 / 17}}}),
    "CHOOSE_COMPOSITE": ("choose(composite_share=0.3)", "full", {
        "lo": {"set": {"CHOOSE_COMPOSITE": 3 / 17}}, "hi": {"set": {"CHOOSE_COMPOSITE": 6 / 13}}}),
}
INERT = {
    "mastery.window": ("catalogue_defaults.mastery-learning.window", {"plan": {"catalogue": _mast(window=8)}}),
    "fading.assist_share": ("catalogue_defaults.fading.assist_share",
                            {"plan": {"catalogue": {"fading": {"assist_share": [1.0, 0.0]}}}}),
    "catalogue.categorical": ("catalogue_defaults (retrieval, leaderboards, feedback-timing, worked-examples, interleaving)",
                              {"plan": {"catalogue": {
                                  "retrieval-practice": {"activity": "restudy"},
                                  "competition-leaderboards": {"social": {"leaderboard": False}, "features": []},
                                  "feedback-timing": {"feedback": {"type": "immediate_correct", "timing": "delayed"}},
                                  "worked-examples": {"activity": "retrieval"},
                                  "interleaving": {"order": "blocked"}}}}),
    "phase.feedback": ("compile.DEFAULT_LEVER_VALUES (feedback)",
                       {"plan": {"phase_defaults": {"feedback": {"type": "explanation", "timing": "delayed"}}}}),
    "phase.attempts_per_skill": ("compile attempts_per_skill default", {"plan": {"phase_defaults": {"attempts_per_skill": 12}}}),
    "pop.content_vs_grade": ("levers.yaml population defaults (content_vs_grade)",
                             {"plan": {"population_defaults": {"content_vs_grade": "above"}}}),
}
NOT_RUN = {
    "compile below_factor (content below grade)": "no design states content below grade; the branch never runs",
    "compile.DEFAULT_LEVER_VALUES (the dict; format)": "the dict only lists levers_active in the plan report (compile.py "
                                                       "l. 560); every design states content.format",
    "worlds.above_mild / above_severe": "read only by the ensemble's named worlds, not the base world",
    "worlds.kc_half_short / kc_half_long": "read only by the ensemble's named worlds (KC_HALF itself: row 110)",
    "worlds.sp_g2_low / sp_g2_high": "read only by the ensemble's named worlds",
    "worlds.g_stab_low / g_stab_high": "read only by the ensemble's named worlds (G_STAB itself: row 109)",
    "evaluate report tolerance max(2 SE, .002); robustness .75; imm-d30 .01": "verdict words computed after the E values",
    "levers.yaml population defaults (narrative: ell_share, motivation, anxiety, self_efficacy)": "no simulator setting "
                                                                                                  "reads them",
}


# ------------------------------------------------------------------------------------------------ job side
def _fingerprint(plan) -> dict:
    arms = {}
    for a in plan["arms"]:
        ops = []
        for s in a["sessions"]:
            for op in s["ops"]:
                if op.get("op") == "practice":
                    ops.append([s["day"], op.get("activity"), op.get("attempts_per_skill"), op.get("order"),
                                op.get("hints"), op.get("feedback"), op.get("mastery"), bool(op.get("leaderboard"))])
        arms[a["name"]] = {"days": [s["day"] for s in a["sessions"]], "practice": ops}
    return {"population_settings": plan["population_settings"], "arms": arms}


def adv_readout(root, spec, seed, params):
    """row 108's eva_readout (or row 109's e10_readout), with spec['plan']['row115'] applied to the evaluator's compile
    defaults in this job's process; records each compiled plan's settings in stats.plans."""
    import compile as C
    knobs = (spec.get("plan") or {}).get("row115") or {}
    assert set(knobs) <= {"catalogue", "phase_defaults", "population_defaults", "above_factor"}, knobs
    inner = {k: v for k, v in spec.items() if k != "plan"}
    seen = {}
    _ll, _ca, _cd = C.load_levers, C.compile_arm, C.compile_design

    def load_levers(*a, **k):
        lv = _ll(*a, **k)
        for pid, kv in (knobs.get("catalogue") or {}).items():
            for kk, vv in kv.items():
                assert kk in lv["catalogue_defaults"][pid], (pid, kk)  # replaces an existing default only
                lv["catalogue_defaults"][pid][kk] = copy.deepcopy(vv)
        for f, v in (knobs.get("population_defaults") or {}).items():
            assert lv["population"][f]["default"]["child_6_11"] == POP_DEFAULT[f], f
            lv["population"][f]["default"]["child_6_11"] = v
        return lv

    def compile_arm(arm, *a, **k):
        pd = knobs.get("phase_defaults") or {}
        if pd:
            arm = copy.deepcopy(arm)
            for ph in arm["phases"]:
                if ph.get("activity", "retrieval") == "lesson":
                    continue
                for kk, vv in pd.items():
                    if kk not in ph:
                        ph[kk] = copy.deepcopy(vv)
        return _ca(arm, *a, **k)

    def compile_design(spec_, *a, **k):
        plan = _cd(spec_, *a, **k)
        af = knobs.get("above_factor")
        if af is not None and plan["population_settings"]["above_factor"] is not None:
            assert plan["population_settings"]["above_factor"] == 0.6, plan["population_settings"]
            plan["population_settings"]["above_factor"] = float(af)
        seen[plan["design"]] = _fingerprint(plan)
        return plan

    C.load_levers, C.compile_arm, C.compile_design = load_levers, compile_arm, compile_design
    r = (R109.e10_readout if params.get("e10") else R108.eva_readout)(root, inner, seed, params)
    r["stats"]["plans"] = seen
    return r


# ------------------------------------------------------------------------------------------------ parent side
def _spec(delta: dict) -> dict:
    s = {"set": {**REL_SET, **delta.get("set", {})}, "harness": {**DF, **delta.get("harness", {})}}
    if delta.get("plan"):
        s["plan"] = {"row115": copy.deepcopy(delta["plan"])}
    return s


def specs() -> dict:
    sp = {"REL": _spec({}),
          "M32": {"set": {**REL_SET, "OCC_SD": -0.32}, "harness": dict(DF)},
          "N0X2": {"set": {**REL_SET, "NOTICE_0": 4.0}, "harness": dict(DF)},
          "C2X": _spec({"set": {"CHOOSE_NEWEST": 0.7, "CHOOSE_COMPOSITE": 0.3},
                        "harness": {"evaluate.SLOT_TAU": 0.05, "evaluate.FACT_DIFF": 2.0},
                        "plan": {"catalogue": copy.deepcopy(CAT_DEFAULT), "phase_defaults": copy.deepcopy(PHASE_DEFAULT),
                                 "population_defaults": dict(POP_DEFAULT), "above_factor": 0.6}})}
    for k, (_, _, alts) in KNOBS.items():
        for a, d in alts.items():
            sp[f"K_{k}_{a}"] = _spec(d)
    for k, (_, d) in INERT.items():
        sp[f"I_{k}"] = _spec(d)
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(PATCH, label="row115_slot_tau.patch (SLOT_TAU = .05, the literal)")
    sys.path.insert(0, str(L.dir / "edit" / layout.MODEL_REL))
    import world as W
    assert W.CHOOSE_NEWEST == 0.7 and W.CHOOSE_COMPOSITE == 0.3 and W.NOTICE_0 == 2.0 and W.G_STAB == 3.0
    assert W.QUIT_CURVE == 0 and W.ELIM_NO_CORRECT == 1 and W.OCC_SD == 0.0
    assert not any(hasattr(W, f) for f in ("R72_V7F_LAB", "R73_M1F_LAB")), "rows 72/73 switches present"
    sys.path.insert(0, str(L.dir / "edit" / layout.MODEL_REL / "evaluator"))
    import compile as C
    import evaluate as E
    assert E.SLOT_TAU == 0.05 and E.FACT_DIFF == 2.0
    lv = C.load_levers()
    for pid, kv in CAT_DEFAULT.items():
        assert lv["catalogue_defaults"][pid] == kv, (pid, lv["catalogue_defaults"][pid])
    for f, v in POP_DEFAULT.items():
        assert lv["population"][f]["default"] == {"child_6_11": v}, f
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _full_seconds(L):
    t = []
    for p in (L.dir / "runs" / FULL.name / "edit").glob("*/seed*.json"):
        t.append(json.loads(p.read_text()).get("seconds", 0))
    return sum(t) / len(t) if t else 70.0


def go(hours, seeds_full=None):
    t_start = float(os.environ.get("ROW115_T0", time.time()))
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s, tree="edit": L.job(ro, tree, sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        [j(FULL, "base", 0, "head"), j(FULL, "base", 0), j(FULL, "C2X", 0)] + [j(FULL, "REL", s) for s in SEEDS]
        + [j(E10R, "REL", s) for s in SEEDS] + [j(E10R, "N0X2", s) for s in S8],
        [j(E10R, f"K_{k}_{a}", s) for k, (_, ro, alts) in KNOBS.items() if ro == "e10" for a in alts for s in SEEDS],
        [j(FULL, "M32", s) for s in S16] + [j(FULL, f"I_{k}", s) for k in INERT for s in S4],
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again")
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    fk = [(k, a) for k, (_, ro, alts) in KNOBS.items() if ro == "full" for a in alts]
    if seeds_full is None:
        sf = OUT / "stage4_seeds.json"
        if sf.exists():
            n4 = json.loads(sf.read_text())["n"]
        else:
            proj = (time.time() - t_start) + len(fk) * 16 * _full_seconds(L) * 1.2 / 4
            n4 = 16 if proj <= 2.5 * 3600 else 8
            OUT.mkdir(parents=True, exist_ok=True)
            sf.write_text(json.dumps({"n": n4, "projected_total_s": proj, "elapsed_s": time.time() - t_start}) + "\n")
            print(f"stage 4 on {n4} seeds (projected total {proj / 60:.0f} min)", flush=True)
    else:
        n4 = int(seeds_full)
    t0 = time.time()
    if not _run(L, [j(FULL, f"K_{k}_{a}", s) for k, a in fk for s in SEEDS[:n4]], deadline):
        return print("chunk ended; run go again")
    print(f"stage 4 done in {time.time() - t0:.0f} s; all runs done; run report", flush=True)


def _load(L, ro, spec, seeds):
    r = L.load(ro, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (ro.name, spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _comp(recs, c, f):
    return [r["stats"]["comp"][c][f] for r in recs]


def _cls(label):
    return label.split(": ", 1)[1] if label.startswith("SETTLED") else None


def read_alt(base_sum, base_recs, alt_recs, c, plant=0.0):
    """row 109's paired end for comparison c, plus whether c is reached (d bit-identical on every seed or not)."""
    e = R109.b_end(None, base_recs, alt_recs, c, base_sum, plant=plant)
    return e


def verdict_knob(K, base, ends, seeds):
    """ends: {(c, alt): b_end output}; base: {c: summarise output}."""
    reached = {k: v for k, v in ends.items() if v["reaches"]}
    if not reached:
        return f"ROW 115 {K}: DOES NOT REACH E1-E10 (bit-identical on seeds {seeds[0]}-{seeds[-1]})"
    open_base = sorted({c for c, _ in reached if not base[c]["primary"]["settled"]})
    if open_base:
        return f"ROW 115 {K}: BASE OPEN AT " + ", ".join(open_base)
    fmt = lambda k: f"{k[0]} {k[1]}"  # noqa: E731
    ch = [(k, v["primary"]["label"]) for k, v in reached.items()
          if v["primary"]["settled"] and _cls(v["primary"]["label"]) != _cls(base[k[0]]["primary"]["label"])]
    if ch:
        return f"ROW 115 {K}: A DESIGN INPUT: THE RECOMMENDATION CHANGES AT " + "; ".join(f"{fmt(k)} ({lb})" for k, lb in ch)
    op = [k for k, v in reached.items() if not v["primary"]["settled"]]
    if op:
        return f"ROW 115 {K}: NOT RESOLVED AT {len(seeds)} SEEDS AT " + ", ".join(fmt(k) for k in op)
    k = max(reached, key=lambda q: abs(reached[q]["shift"]))
    comps = sorted({c for c, _ in reached}, key=COMPS.index)
    return (f"ROW 115 {K}: SETTLED FOR ADVICE (no recommendation changes on {', '.join(comps)}; largest shift "
            f"{reached[k]['shift']:+.4f} SD at {fmt(k)})")


def _ops(fp, design, arm):
    return fp[design]["arms"][arm]["practice"]


def took(K, alt, fp, fp_rel):
    """FL5: the alternative shows in the compiled plan where it applies (world/evaluate settings are asserted in-job)."""
    D, A, B, Cd = "d-catalogue-adult-italian", "a-spaced-retrieval", "b-worked-examples-fading", "c-third-grade-leaderboard"
    if K == "spacing.sessions":
        days = KNOBS[K][2][alt]["plan"]["catalogue"]["spacing"]["sessions"]
        return fp[D]["arms"][GBM]["days"] == days and fp_rel[D]["arms"][GBM]["days"] == [0, 1, 3, 7, 14]
    if K in ("mastery.criterion", "mastery.max_attempts", "mastery.window"):
        want = (KNOBS[K][2][alt] if K in KNOBS else INERT[K][1])["plan"]["catalogue"]["mastery-learning"]["mastery"]
        return all(op[6] == want for op in _ops(fp, D, GBM)) and fp != fp_rel
    if K in ("FACT_DIFF", "SLOT_TAU", "CHOOSE_NEWEST", "CHOOSE_COMPOSITE"):
        return fp == fp_rel  # set in-job and asserted there; the plans must not move
    if K == "above_factor":
        v = KNOBS[K][2][alt]["plan"]["above_factor"]
        return (fp[Cd]["population_settings"]["above_factor"] == v
                and fp_rel[Cd]["population_settings"]["above_factor"] == 0.6)
    if K == "phase.order":
        o = [op[3] for d in (A, B, Cd) for a in fp[d]["arms"] for op in _ops(fp, d, a) if op[1] != "restudy"]
        return "interleaved" in o and all(x == "interleaved" for x in o)
    if K == "phase.hints":
        return all(op[4] == "off" for d in (A, B, Cd) for a in fp[d]["arms"] for op in _ops(fp, d, a))
    if K == "pop.prior_spread":
        return (fp[A]["population_settings"]["subset"] == "middle_half" and fp[Cd]["population_settings"]["subset"]
                == "middle_half" and fp_rel[A]["population_settings"]["subset"] == "all")
    if K == "pop.prior_attainment":
        want = {"novice": "bottom_third", "advanced": "top_third"}[alt]
        return fp[Cd]["population_settings"]["subset"] == want and fp[A]["population_settings"]["subset"] == "all"
    if K == "fading.assist_share":
        return fp == fp_rel  # no arm in (a)-(d) reads the fading default: the plan itself does not move
    if K == "catalogue.categorical":
        return all(op[1] == "restudy" and not op[7] for op in _ops(fp, D, GBM)) and fp != fp_rel
    if K == "phase.feedback":
        return any(op[5] == "explanation" for d in (A, B, Cd) for a in fp[d]["arms"] for op in _ops(fp, d, a))
    if K == "phase.attempts_per_skill":
        return any(op[2] == 12 and op[6] for a in fp[B]["arms"] for op in _ops(fp, B, a))
    if K == "pop.content_vs_grade":
        return fp == fp_rel  # every child design states it; the adult design has no default
    raise KeyError(K)


def report():
    import numpy as np
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a reading on the release base, not a fit",
           "commit": L.meta["commit"], "edits": L.meta["edits"], "base": {"set": REL_SET, "harness": DF},
           "G_STAB": "3.0 (default) throughout; row 109: E10 reverses at G_STAB 6", "margin": R108.M, "k": R108.K,
           "knobs": {k: {"record": r, "readout": ro, "alternatives": alts} for k, (r, ro, alts) in KNOBS.items()},
           "inert": {k: {"record": r, "alternative": d} for k, (r, d) in INERT.items()}, "not_run": NOT_RUN}
    sf = OUT / "stage4_seeds.json"
    n4 = json.loads(sf.read_text())["n"] if sf.exists() else 16
    S_FULL = SEEDS[:n4]
    out["full_knob_seeds"] = S_FULL
    # ---- floor
    h0, e0 = L.load(FULL, "head", "base", [0], strict=True), _load(L, FULL, "base", [0])
    FL0 = bool(h0 and h0[0]["digest"] == e0[0]["digest"])
    rel31 = _load(L, FULL, "REL", SEEDS)
    rel = {r["seed"]: r for r in rel31}
    FL0b = _load(L, FULL, "C2X", [0])[0]["digest"] == rel[0]["digest"]
    diffs = {}
    for ro_kept, recs in (("evs-n400", rel31), ("e10-n400", _load(L, E10R, "REL", SEEDS))):
        for r in recs:
            k = json.loads((R109_KEEP / ro_kept / "edit" / "REL" / f"seed{r['seed']}.json").read_text())
            same = r["digest"] == k["digest"] and r["stats"]["E"] == k["stats"]["E"] and r["stats"]["comp"] == k["stats"]["comp"]
            if not same:
                diffs.setdefault(ro_kept, []).append(r["seed"])
    FL1 = {"exact": not diffs, "differing_seeds": diffs}
    rel_e10 = _load(L, E10R, "REL", SEEDS)
    rel_e10_by = {r["seed"]: r for r in rel_e10}
    n0 = _load(L, E10R, "N0X2", S8)
    FL3 = all(r["digest"] == rel_e10_by[r["seed"]]["digest"] for r in n0)
    m32 = _load(L, FULL, "M32", S16)
    mir = {c: paired_sign([b["stats"]["comp"][c]["g"] - rel[b["seed"]]["stats"]["comp"][c]["g"] for b in m32], k=R108.K)
           for c in MIRROR_COMPS}
    n_moved = sum(v["sign"] != "0" for v in mir.values())
    e10_same = all(b["stats"]["comp"]["E10"] == rel[b["seed"]]["stats"]["comp"]["E10"] for b in m32)
    FL4 = {"per_comparison": mir, "n_moved": n_moved, "E10_bit_identical": e10_same, "pass": n_moved <= 1 and e10_same}
    base = {c: R108.summarise(_comp(rel31, c, "g"), _comp(rel31, c, "d")) for c in COMPS}
    # FL2a: flip of E10 on REL's own records (31 seeds)
    syn = [copy.deepcopy(r) for r in rel_e10]
    for r in syn:
        r["stats"]["comp"]["E10"]["g"] *= -1
        r["stats"]["comp"]["E10"]["d"] *= -1
    pa = read_alt(base["E10"], rel_e10, syn, "E10")
    va = verdict_knob("PLANT-FLIP", base, {("E10", "flipped"): pa}, SEEDS)
    FL2a = {"label": pa["primary"]["label"], "verdict": va,
            "pass": pa["primary"]["label"] == "SETTLED FOR ADVICE: REFERENCE AHEAD" and "CHANGES AT E10 flipped" in va}
    pc = "E9" if base["E9"]["primary"]["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE" else "E6"
    rel16 = [rel[s] for s in S16]
    FL2b = {"comparison": pc}
    for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
        pe = read_alt(base[pc], rel16, m32, pc, plant=sgn * 0.10)
        vb = verdict_knob("PLANT-SHIFT", base, {(pc, f"M32{sgn * 0.10:+.2f}"): pe}, S16)
        FL2b[f"{sgn * 0.10:+.2f}"] = {"label": pe["primary"]["label"], "g": pe["g"], "se": pe["se"], "verdict": vb,
                                      "pass": pe["primary"]["label"] == want and "CHANGES AT" in vb}
    FL2b["pass"] = FL2b["+0.10"]["pass"] and FL2b["-0.10"]["pass"]
    # FL5: every alternative took
    fp_rel_full, fp_rel_e10 = rel[0]["stats"]["plans"], rel_e10_by[0]["stats"]["plans"]
    recs = {}
    tk = {}
    for K, (_, ro, alts) in KNOBS.items():
        for a in alts:
            seeds = SEEDS if ro == "e10" else S_FULL
            rr = _load(L, E10R if ro == "e10" else FULL, f"K_{K}_{a}", seeds)
            recs[(K, a)] = rr
            tk[f"{K} {a}"] = all(took(K, a, r["stats"]["plans"], fp_rel_e10 if ro == "e10" else fp_rel_full) for r in rr)
    irecs = {}
    for K in INERT:
        rr = _load(L, FULL, f"I_{K}", S4)
        irecs[K] = rr
        tk[f"{K} (inert)"] = all(took(K, None, r["stats"]["plans"], fp_rel_full) for r in rr)
    FL5 = {"per_alternative": tk, "pass": all(tk.values())}
    checks = {"FL0": FL0, "FL0b": FL0b, "FL1": FL1["exact"], "FL2a": FL2a["pass"], "FL2b": FL2b["pass"], "FL3": FL3,
              "FL4": FL4["pass"], "FL5": FL5["pass"]}
    out["floor"] = {"FL0_null": FL0, "FL0b_explicit_defaults": FL0b, "FL1_reproduces_row109_REL": FL1,
                    "FL2a_flip_plant": FL2a, "FL2b_shift_plants": FL2b, "FL3_inert_NOTICE_0": FL3, "FL4_mirror": FL4,
                    "FL5_took": FL5, "checks": checks}
    failed = [k for k, v in checks.items() if not v]
    out["base"] = {c: base[c] for c in COMPS}
    if failed:
        out["verdict"] = f"ROW 115: FLOOR FAIL: NOT READ ({', '.join(failed)})"
        return _write(out)
    # ---- read
    res, verdicts = {}, {}
    for K, (_, ro, alts) in KNOBS.items():
        seeds = SEEDS if ro == "e10" else S_FULL
        bsrc = rel_e10 if ro == "e10" else [rel[s] for s in seeds]
        comps = ["E10"] if ro == "e10" else COMPS
        ends = {(c, a): read_alt(base[c], bsrc, recs[(K, a)], c) for a in alts for c in comps}
        res[K] = {f"{c} {a}": v for (c, a), v in ends.items()}
        verdicts[K] = verdict_knob(K, base, ends, seeds)
    ires = {}
    for K, rr in irecs.items():
        bs = [rel[s] for s in S4]
        dig = all(r["digest"] == b["digest"] for r, b in zip(rr, bs))
        reach = [c for c in COMPS if _comp(rr, c, "d") != _comp(bs, c, "d")]
        ires[K] = {"digest_identical": dig, "reaches": reach}
        verdicts[K] = (f"ROW 115 {K}: DOES NOT REACH E1-E10 (bit-identical on seeds 0-3)" if not reach else
                       f"ROW 115 {K}: REACHES {', '.join(reach)}: NOT READ AT 4 SEEDS (next: 16 seeds)")
    out["read"] = res
    out["inert_read"] = ires
    out["verdicts"] = verdicts
    groups = {"SETTLED FOR ADVICE": [], "DESIGN INPUTS": [], "NOT RESOLVED": [], "DO NOT REACH": [], "OTHER": []}
    for K, v in verdicts.items():
        g = ("DESIGN INPUTS" if "A DESIGN INPUT" in v else "SETTLED FOR ADVICE" if "SETTLED FOR ADVICE" in v else
             "NOT RESOLVED" if "NOT RESOLVED" in v else "DO NOT REACH" if "DOES NOT REACH" in v else "OTHER")
        groups[g].append(K)
    out["groups"] = groups
    out["verdict"] = "ROW 115: " + "; ".join(f"{g}: {', '.join(v) or 'none'}" for g, v in groups.items() if g != "OTHER" or v)
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(out.get("verdict"))
    print(json.dumps(out.get("floor", {}).get("checks"), default=str))
    if "verdicts" in out:
        print(json.dumps(out["verdicts"], indent=1))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9, a[1] if len(a) > 1 else None),
     "report": report}[sys.argv[1]]()
