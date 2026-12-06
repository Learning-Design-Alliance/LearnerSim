"""
Fix-queue rows 55, 56 and 57 on top of row 58's Vbc, on a CLONE of the simulator. DEVELOPMENT EVIDENCE ON SPENT SEEDS
AND SPENT TARGETS: nothing here is a flight result, a registration or a calibration, and no constant is adopted.
This docstring is the pre-registration; it was committed on its own before any run.

THE QUESTION. Row 58 recommended Vbc (G9 = 1, G9_F1_SESS = 4, G9_F1_RTRACE = True, with the evaluator's
R58_DESIGN_FIX). It puts B1 (the testing effect) at the right sign at 7 days, at g +.08 against a published .5. Three
other known-answer failures have their own rows: worked examples run as assisted attempts with the gain halved (row 55,
B6), nothing lets a failed attempt potentiate the study that follows (row 56, B7), and the word-list scorer ignores
`order` (row 57, B9). With Vbc as the base, what does fixing each do to the battery and to the 33 targets, one at a time
and together, and do the fixes interact with Vbc or with each other? Row 57 changes a reading, not the world, so it is
fixed first and the battery re-baselined on it.

PINNED FILES ARE NOT EDITED. The machinery is lab/clone_lab.py. `setup` builds row 58's clone exactly (freeze at HEAD;
diag/known_answers_fix.patch; g9_memory.form_edits([1]); g9_f1_timescale.WORLD_EDITS and DF_EDITS; all flags off), then
applies this script's edits (EDITS_57, EDITS_55, EDITS_56 below), each an exact-anchor replacement behind a flag that is
off by default. Scratch: $VBC55_SCRATCH (default shared/paths scratch_root()/vbc55); per-job records are deleted after
collation. One worker at nice 10, one BLAS thread. Seeds: spent only (0-5 for design readouts, 0-3 for targets and P4).

ROW 57, THE SCORER (compile.py flag R57_FACT_ORDER_HOLE, default False). The fact engine (evaluate.run_facts, patterns
_facts) runs every item of the list in each round at one calendar day; it never reads a phase's `order`, and compile.py
logs the order lever only for the component engine, so B9's two arms are the same run and read "exactly 0, FAIL" with no
hole recorded. The fix: compile logs the hole `order-not-read-by-fact-engine` (UNMAPPED LEVER, importance 3) when a
fact-engine design sets an order other than blocked, and the battery reads a contrast whose arms differ only in a lever
its plan records as unread as "NOT EXPRESSIBLE": no sign, no P, no z, and it leaves the totals. No order mechanism is
added: Brunmair & Richter 2019 (10.1037/bul0000209; words g -.39) compare category-blocked with category-interleaved
lists, and the fact engine has no categories and no time within a day, so any mechanism would be a world change with no
sourced form (left open; fix-queue row 100). APPLIED 16 Nov: evaluator/compile.py carries the fix, ON by default, so a
clone frozen after that has it in head/ and edit/ alike (setup skips EDITS_57) and its "base" B9 spec must set
compile.R57_FACT_ORDER_HOLE False for P57's flag-off check. RE-BASELINE: the battery is B1-B8 plus B9 as not expressible. Z (B1-B5) and W (the nine
judged contrasts B1-B8) never included B9 (G9 and row 58 excluded it), so they do not change; the known-answer failure
count does.

ROW 55, WORKED EXAMPLES (world.py R55_WE, default 0). Sources: Sweller & Cooper 1985 (10.1207/s1532690xci0201_3:
studying worked algebra examples beats solving the same problems for novices); Kalyuga, Chandler, Tuovinen & Sweller
2001 (10.1037/0022-0663.93.3.579) and Kalyuga, Ayres, Chandler & Sweller 2003 (10.1207/S15326985EP3801_4): the
advantage reverses as learners gain expertise, because studying a solution the learner can already produce is
redundant; Barbieri, Clerjuste & Chawla 2023 (10.1007/s10648-023-09745-1), a meta-analysis of the effect in mathematics
(its pooled size was not re-read here, so it is not used). The form takes cognitive load theory's two claims and the
evaluator's own hole remedy (levers.yaml worked-example-is-assisted-attempt: "a study-a-solution activity, gain with no
retrieval credit") and adds no new constant:
  level 1 (55a, the code fix): an assisted short attempt's gain is halved only on a component the learner has
    automated (theta / L > auto_at(ROLE_AUTO_LOAD)), as world.py's own module docstring states the rule and as its
    composite branch already applies it; HEAD halves it on every short attempt;
  level 2 (55, the fix): also, an assisted attempt is a study of the solution, not a retrieval: its gain multiplier is
    FAIL_LEARN (the world's gain from seeing an answer, restudy's rule) instead of the retrieval bonus; it earns no
    spacing credit (space() is not called for it); item memory is updated as a study (update_stability study=True);
    under G9 it is a study event (kind 3). The answer, its logging and the quitting hazard are unchanged (the learner
    still completes the step a worked example leaves). Load relief (two unautomated elements removed) is unchanged.
R55_GAIN (default 1.0) multiplies an assisted short attempt's gain; it is used only by the floor's plant.

ROW 56, PRETEST POTENTIATION (world.py R56_POT, default 0.0). Sources: Kornell, Hays & Bjork 2009 (10.1037/a0015729:
an unsuccessful retrieval attempt followed by the answer beats studying for the same time); Richland, Kornell & Kao
2009 (10.1037/a0016496: a pretest at floor before reading beats extra reading time); Pan & Carpenter 2023
(10.1007/s10648-023-09814-5, review: the benefit needs a chance to study the answers afterwards). Form: a failed,
unassisted retrieval attempt on a component (not guessed, gamed or copied) marks that learner and component for the
calendar day; the next study of it that day (a lesson, the evaluator's lesson path, case_lesson or restudy) gains
(1 + R56_POT) times its own gain (capped at the limit), and the mark is used up. The extra gain enters G9's trace with
the study's own gain. Same day: judgement (the sources study within one session). Short items only (a composite
attempt does not say which component failed: judgement). RULE FOR R56_POT, written before any run: the published ratio
of later recall after a failed attempt plus study to study alone, read as the ratio of the study's gain (judgement in
the mapping; the numbers are as the learning-wiki claim page `pretesting-enhances-learning` gives them, which a model
wrote, not re-read from the articles): KHB 2009 Exp 1 .41 / .31 = 1.323; Richland 2009 Exp 1 .75 / .56 = 1.339;
R56_POT = their mean - 1 = 0.331. A judgement candidate with a wide prior; bracket 56hi R56_POT = 1.0 (reported, not
judged). The rival form (B), potentiating the answer shown inside every failed attempt, is not run: it rewrites every
failed attempt in the school world.

CIRCULARITY GUARD. 55 has no fitted constant; its form comes from the sources behind B6, so B6 is its target, NOT held
out. R56_POT's rule uses Richland 2009, B7's own source: B7 is NOT held out for 56. HELD OUT (each fix vs Vbc): for 55,
P4_novice and P4_expert (patterns.py's worked-problem expertise reversal on composites in the school world, bands
(.20, .90) and (-.80, -.10)), and row 30's RK D at 7 and 30 days; for 56, B8 (productive failure at ages 8-11: a
failed attempt before the lesson, Sinha & Kapur 2021 10.3102/00346543211019105, expected "-" or 0; 56 predicts it rises,
so it can fail) and row 30's RK D at 7 and 30 days. B1-B5 are side readouts (neither fix is meant to move them).

CONFIGURATIONS (battery and, where marked, row 30; seeds 0-5, N 400). DF = R58_DESIGN_FIX alone (no G9); Vbc = row 58's
recommendation; DF55, DF56 (each fix without G9, for the interaction with Vbc); Vbc55a (55 level 1, a decomposition,
exploratory); Vbc55, Vbc56, Vbc5556 (all three: 57 is a reading and rides on every row); Vbc56hi (bracket); PL55 and PL56
(the plants). Row 30: Vbc, Vbc55, Vbc56, Vbc5556. B9 (fact engine): base flags off, V57 (the scorer fix), Vbc57 (the fix
on Vbc's world constants). Targets (33 C2 keys, N 1500, seeds 0-3, world constants only): head base, TVbc, TVbc55,
TVbc56, TVbc5556. P4 (patterns.p4_assistance at day 270, the targets' C2 config, N 1500, seeds 0-3): head base, T55
(55 without G9), TVbc, TVbc55, TVbc5556.

FLOORS (no fix's number is read unless all pass):
  N0  every flag off: edit/ reproduces head/ bit for bit (clone_lab digest) on the battery, row 30, the 33 targets, the
      B9 readout and the P4 readout, seed 0.
  N1  Vbc reproduces diag/out/g9-f1/report.json: every battery contrast's per-seed D and row 30's RK D at every delay,
      to 1e-12.
  P55 PL55 (R55_WE 2, R55_GAIN 3 on Vbc): B6_novice reads "+" at 2 seed SE, and its paired change against Vbc is at least
      twice its SE (clone_lab.plant_visible).
  P56 PL56 (R56_POT 3 on Vbc): B7's paired change against Vbc is "+" and at least twice its SE.
  P57 with the flag on, B9's plan carries the hole and no component design of the battery (B1-B8 compiled with the flag
      on) does; with the flag off, B9's plan does not; B9's arm records are bit-identical with the flag on and off.
  Otherwise "FLOOR FAIL: NOT READ" for the fix whose floor failed (N0 and N1 stop everything).

READOUTS AND REPORTING (PLAYBOOK 12.5: uncertainties carried, graded). Per configuration and contrast: D and g with 95%
intervals (t over seeds), P(expected sign) (for a null P(|g| <= .2)), z from the published size (known_answers.
PUBLISHED; B1-B5 and B9), known_answers' verdict beside them; B6 passes only if both parts pass. Totals: Z = sum |z| over
B1-B5; W = sum (1 - P) over B1, B2, B3, B4, B5, B6_novice, B6_reversal, B7, B8 (row 58's). Moves against a reference
(each fix vs Vbc; DF55, DF56 vs DF): paired change per contrast with its seed SE and DIRECTION "toward" / "away" / "no
clear move" at 2 SE (row 58's rule). Row 30: R.readout's verdict and the paired change in RK D at 7 and 30 days.
Verdicts (fixed here):
  57: "B9 NOT EXPRESSIBLE" if the hole is present and the arms are identical; else "B9 READ".
  55: "B6 MET" if B6_novice and B6_reversal both pass, else "B6 NOT MET: <part>"; B6_novice P beside it.
  56: B7's verdict and P, and its change against Vbc with direction.
  Held out (each fix vs Vbc, 2 paired SE): P4_novice and P4_expert toward or away from their band when they move by
    more than 2 paired SE (band distance as side_effects reads it; P4 for Vbc5556 from TVbc5556), B8 and row 30's RK D
    at 7 and 30 days by direction; "HELD OUT: ALL CLEAR" if none moves away, else "HELD OUT: <list> AWAY".
  Gap: "NARROWS THE GAP" if Z and W both fall against Vbc, "WIDENS THE GAP" if both rise, else "MIXED".
  INTERACTION WITH VBC, per fix f and judged contrast c: I = (Vbc+f - Vbc) - (DF+f - DF), paired per seed; "INTERACTS"
    if |I| > 3 seed SE (k = 3: 18 comparisons judged at once, fix-queue row 37). INTERACTION BETWEEN 55 AND 56, per c:
    I = Vbc5556 - Vbc55 - Vbc56 + Vbc, "INTERACTS" at 3 SE. 57 with anything: B9's records under Vbc57 must equal V57's
    bit for bit (the fact engine calls neither attempt() nor any study function), so "NO INTERACTION (by construction,
    checked)" or "INTERACTS".
  RECOMMENDATION RULE: among Vbc, Vbc55, Vbc56 and Vbc5556 (57 rides on each when P57 passes), drop any whose included
    fixes have a held-out check moving away (2 SE); recommend the lowest W among the rest, Z beside it; if every fixed
    configuration is dropped, recommend Vbc and say so. Side effects on the 33 targets are reported beside it as the
    re-tuning implied, not a gate.
SIDE EFFECTS: per fix, the 33 targets against TVbc (the fix's own effect) and against head (the stack's), each key moved
beyond one seed SD named with its sign and band direction (clone_lab.side_effects). Callers outside the 33: 55 edits
attempt() (every assisted attempt: patterns.p4_assistance is the only world caller passing assist, read here as P4);
56 edits attempt(), lessons(), case_lesson(), restudy() and the evaluator lesson path (school_day runs lessons() before
the day's attempts, so the curriculum lesson is not potentiated; refutation_lesson's case_lesson after a failed attempt
the same day is); listed by a search of the callers.

RUNNER FIX (after the battery was read, before the targets or P4 were read): report()'s recommendation pool left out
Vbc, which the rule above names; the code now follows the rule as written.

Before this was committed, `setup` was run and each readout was run once at N 60-120 on seed 0 to check that it runs
(status only; no value was read; those records were deleted).

SOURCE AMENDMENT FOR ROW 83 (16 Nov 2026; fix-queue row 83, with rows 82 and 85 in diag/known_answers.py's docstring;
brief: the advice-impact ranking's week-1 clone queue, approved by David 16 Nov). Written and committed before the arm
below was run and before any committed result was re-read. diag/SOURCE-CHECKS.md read both papers: KHB and RKK above
match them exactly (Kornell, Hays & Bjork 2009 Exp 1, p. 991; Richland, Kornell & Kao 2009 Exp 1, p. 246), but Kornell
et al.'s Exp 1 gave test trials 13 s against 5 s for reading, so it does not hold time equal. RULE (replaces the one
above for any later use of row 56): R56_POT = the mean of Richland et al.'s five equal-time ratios (pretest vs extended
study, the design B7 copies) minus 1, computed from the printed percentages (RKK5 below): Exp 1 75/56 (p. 246), Exp 2
71/54 (p. 247), Exp 3 82/64 (p. 248), Exp 4 55/45 (one-week delay, p. 249), Exp 5 90/63 (p. 251): x1.317, R56_POT .317.
Its uncertainty is the full equal-time range across both papers, x1.00 (Kornell et al. Exp 2, .32 vs .32, p. 992) to
x1.43 (Richland et al. Exp 5): R56_POT in [0, .429]. The lower end is Vbc itself (no potentiation; nothing to run).
The mapping (a recall ratio read as the ratio of the study's gain) and the same-day window stay judgement.
THE RERUN (`python3 diag/vbc_55_57.py amend83`; one worker, nice 10; spent seeds 0-5, N 400, the battery readout
ka-battery-n400; the clone `setup` built as above. RUNNER NOTE, before the run: the clone the committed run used was
still in scratch, frozen at an earlier commit on 16 Nov 08:33 with every edit above; it is used, and its records were cleaned, so
Vbc and Vbc56 are rerun on it; A1 and A2 then check it). Specs: Vbc56b (R56_POT .317 on Vbc) and Vbc56up
(.429 on Vbc); Vbc and Vbc56 (.331) are rerun only as floors.
  FLOORS. A1: Vbc's per-seed D for every battery contrast reproduces out/vbc-55-57/report.json's to 1e-12 (the clone is
  the one the committed results came from). A2: Vbc56 at .331 reproduces report.json's Vbc56 per-seed D to 1e-12 (the
  arm is the committed arm, so only the constant differs). Either failing: "FLOOR FAIL: NOT READ", nothing below read.
  Row 30 (held out for 56): if report.json records Vbc56's row-30 records as bit-identical to Vbc's, potentiation never
  fires in row 30's design, so row 30 is checked at the new constant on seed 0 only (digest equal to Vbc's: "RK7, RK30:
  bit-identical, no move"); otherwise Vbc and Vbc56b run row 30 on seeds 0-5 and RK7 and RK30 are judged as above.
  READOUT for Vbc56b and Vbc56up against Vbc, by the rules above (unchanged): every judged contrast's D, g with its
  95% interval, P(expected), z from known_answers.PUBLISHED (the amended sizes), the paired change against Vbc with
  its SE and DIRECTION at 2 SE; Z and W, and the gap verdict against Vbc; row 56's verdict (B7's verdict and P, its
  change and direction); HELD OUT (B8, RK7, RK30): "HELD OUT: ALL CLEAR" or "HELD OUT: <list> AWAY"; and whether the
  recommendation rule would now admit Vbc56b to the pool (its held-out checks clear). Vbc56up is the range's upper end,
  reported, not judged. Every verdict compared with the committed Vbc56 verdict, and each change reported with its sign,
  size and SE. Vbc5556 and DF56 are not rerun at the new constant: 55 x 56 read exactly 0 and the DF56 interaction is a
  decomposition; both are left as next actions if 56's verdict changes. The 33 targets are not rerun: report.json reads
  TVbc56 bit-identical to TVbc (the school day runs its lessons before its attempts, so no school-world study is
  potentiated whatever the constant). Output out/vbc-55-57/amend83.json; per-seed records kept (clone_lab KEEP).

    python3 diag/vbc_55_57.py amend83   # row 83: floors A1, A2, then Vbc56b and Vbc56up -> out/vbc-55-57/amend83.json
    python3 diag/vbc_55_57.py setup     # freeze the clone (row 58's) and apply EDITS_57, EDITS_55, EDITS_56
    python3 diag/vbc_55_57.py floor     # N0, N1, P55, P56, P57 -> out/vbc-55-57/floor.json
    python3 diag/vbc_55_57.py run       # battery, row 30, B9
    python3 diag/vbc_55_57.py targets   # 33 targets and P4
    python3 diag/vbc_55_57.py report    # out/vbc-55-57/report.json
    python3 diag/vbc_55_57.py patch     # diag/vbc_55.patch, vbc_56.patch, vbc_57.patch, each checked to apply
    python3 diag/vbc_55_57.py clean     # delete per-job records after collation
"""
from __future__ import annotations

import importlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(HERE))
import g9_memory as GM  # noqa: E402
import g9_f1_timescale as T  # noqa: E402
from clone_lab import Lab, Readout, WMREL, side_effects, plant_visible, fit_config_bands  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("VBC55_SCRATCH") or (_paths.scratch_root() / "vbc55"))
OUT = HERE / "out" / "vbc-55-57"
SEEDS = [0, 1, 2, 3, 4, 5]
TSEEDS = [0, 1, 2, 3]
WORKERS = 1
PYPATH = GM.PYPATH

# ------------------------------------------------------------------------------------------------ the rules
KHB = (0.41, 0.31)  # Kornell, Hays & Bjork 2009 Exp 1, p. 991: checked against the paper 16 Nov (diag/SOURCE-CHECKS.md)
RKK = (0.75, 0.56)  # Richland, Kornell & Kao 2009 Exp 1, p. 246: checked against the paper 16 Nov (diag/SOURCE-CHECKS.md)
POT = (KHB[0] / KHB[1] + RKK[0] / RKK[1]) / 2 - 1  # 0.331: the rule the committed run used (F56, Vbc56)
POT_HI = 1.0
# Row 83's amendment (docstring): Richland, Kornell & Kao 2009's five equal-time experiments, pretest vs extended study,
# percent correct as printed (checked against the paper 16 Nov, diag/SOURCE-CHECKS.md).
RKK5 = {"Exp1 p.246": (75, 56), "Exp2 p.247": (71, 54), "Exp3 p.248": (82, 64), "Exp4 p.249": (55, 45),
        "Exp5 p.251": (90, 63)}
KHB_EQ = {"Exp2 p.992": (0.32, 0.32), "Exp4 p.994": (0.67, 0.55), "Exp5 p.995": (0.47, 0.35), "Exp6 p.995": (0.69, 0.60)}
POT_A83 = sum(a / b for a, b in RKK5.values()) / len(RKK5) - 1  # 0.317
_EQ = [a / b for a, b in list(RKK5.values()) + list(KHB_EQ.values())]
POT_A83_RANGE = (min(_EQ) - 1, max(_EQ) - 1)  # (0.0, 0.429): the equal-time range across both papers
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
P4_BANDS = _SB.restore("model/diag/vbc_55_57.py:P4_BANDS", {})  # patterns.py BANDS

# ------------------------------------------------------------------------------------------------ the clone edits
EDITS_57 = [
    ("evaluator/compile.py",
     "FACT_CONTENT = (\"word_lists\", \"verbal_facts\")\n",
     "FACT_CONTENT = (\"word_lists\", \"verbal_facts\")\n"
     "R57_FACT_ORDER_HOLE = False  # diag/vbc_55_57.py row 57: log the order lever the fact engine never reads (off = HEAD)\n"),
    ("evaluator/compile.py",
     "                  \"spaced-repetition log (e.g. Duolingo half-life regression data) at the target ages\", 2)\n",
     "                  \"spaced-repetition log (e.g. Duolingo half-life regression data) at the target ages\", 2)\n"
     "        orders = sorted({ph.get(\"order\", \"blocked\") for a in (arms_in or []) for ph in (a.get(\"phases\") or [])}\n"
     "                        - {\"blocked\"}) if R57_FACT_ORDER_HOLE else []\n"
     "        if orders:  # row 57: evaluate.run_facts never reads a phase's order\n"
     "            holes.add(\"order-not-read-by-fact-engine\", \"UNMAPPED LEVER\",\n"
     "                      f\"order {orders} set on a fact-engine design: run_facts runs every item in each round at one \"\n"
     "                      \"calendar day and never reads a phase's order, so arms that differ only in order are the same run\",\n"
     "                      \"evaluator/evaluate.py run_facts; patterns.py _facts\", \"arms.phases.order\", \"code fix\",\n"
     "                      \"a contrast that differs only in order is not expressible here; an order lever needs a category \"\n"
     "                      \"structure and time within a day in the fact paradigm, from a sourced mechanism\", 3)\n"),
]

R55_CONST = (
    "# Rows 55 (diag/vbc_55_57.py; NOT REGISTERED, 0 = off = HEAD): a worked example. 1: an assisted short attempt's gain\n"
    "# is halved only on an automated component (this module's docstring rule; the composite branch already does it).\n"
    "# 2: also a study of the solution, not a retrieval: FAIL_LEARN gain, no spacing credit, item study, G9 study event.\n"
    "R55_WE = 0\n"
    "R55_GAIN = 1.0  # floor plant only: multiplies an assisted short attempt's gain\n")

EDITS_55 = [
    ("world.py", "GOAL_SCALE = 0.3  # v5b2", R55_CONST + "GOAL_SCALE = 0.3  # v5b2"),
    ("world.py",
     "        retrieved = np.where(is_short, np.where(via_recall, effort_bonus, FAIL_LEARN), 1.0)\n",
     "        retrieved = np.where(is_short, np.where(via_recall, effort_bonus, FAIL_LEARN), 1.0)\n"
     "        if R55_WE >= 2:  # row 55: a worked example is studied: the gain of seeing the answer, no retrieval bonus\n"
     "            retrieved = np.where(is_short & assist, FAIL_LEARN, retrieved)\n"),
    ("world.py",
     "            g = gain[is_short] * np.where(assist[is_short], 0.5, 1.0)\n",
     "            if R55_WE:  # row 55: halved only where automated (redundant study), as the composite branch does\n"
     "                g = gain[is_short] * np.where(assist[is_short], R55_GAIN, 1.0) * np.where(\n"
     "                    assist[is_short] & (w.theta[i, k] / L[i, k] > auto_at(ROLE_AUTO_LOAD)), 0.5, 1.0)\n"
     "            else:\n"
     "                g = gain[is_short] * np.where(assist[is_short], 0.5, 1.0)\n"),
    ("world.py",
     "            space(w, ir, kr, cal, yr, g[r])\n",
     "            if R55_WE >= 2:  # row 55: a studied worked example earns no spacing credit\n"
     "                sp_ = ~assist[is_short][r]\n"
     "                space(w, ir[sp_], kr[sp_], cal, yr[sp_], g[r][sp_])\n"
     "            else:\n"
     "                space(w, ir, kr, cal, yr, g[r])\n"),
    ("world.py",
     "                _g9_event(w, i[ev], k[ev], via_recall[is_short][ev].astype(int), p[is_short][ev], cal)\n",
     "                g9_kind = via_recall[is_short][ev].astype(int)\n"
     "                if R55_WE >= 2:  # row 55: a studied worked example is a study event (kind 3)\n"
     "                    g9_kind = np.where(assist[is_short][ev], 3, g9_kind)\n"
     "                _g9_event(w, i[ev], k[ev], g9_kind, p[is_short][ev], cal)\n"),
    ("world.py",
     "            for c_ in comps:\n"
     "                space(w, ir, np.full(len(ir), c_), cal, y[m][retr[m]], gain[m][retr[m]])\n",
     "            sp_m = retr[m] & ~(assist[m] & (R55_WE >= 2))  # row 55: a studied worked example earns no spacing credit\n"
     "            for c_ in comps:\n"
     "                space(w, i[sp_m], np.full(int(sp_m.sum()), c_), cal, y[m][sp_m], gain[m][sp_m])\n"),
    ("world.py",
     "                    _g9_event(w, i[ev], np.full(ev.sum(), kc), y[m][ev].astype(int), p[m][ev], cal)\n",
     "                    g9_kind = y[m][ev].astype(int)\n"
     "                    if R55_WE >= 2:  # row 55: a studied worked example is a study event (kind 3)\n"
     "                        g9_kind = np.where(assist[m][ev], 3, g9_kind)\n"
     "                    _g9_event(w, i[ev], np.full(ev.sum(), kc), g9_kind, p[m][ev], cal)\n"),
    ("world.py",
     "        update_stability(w, idx[keep], item[keep], y[keep], p[keep], cal, feedback=bool(R18_FB))\n",
     "        if R55_WE >= 2:  # row 55: a studied worked example updates item memory as a study\n"
     "            st_ = keep & assist\n"
     "            keep = keep & ~assist\n"
     "            update_stability(w, idx[st_], item[st_], None, np.zeros(int(st_.sum())), cal, study=True)\n"
     "        update_stability(w, idx[keep], item[keep], y[keep], p[keep], cal, feedback=bool(R18_FB))\n"),
]

R56_BLOCK = (
    "# ---- Row 56 (diag/vbc_55_57.py; NOT REGISTERED, 0.0 = off = HEAD): a failed retrieval attempt potentiates the\n"
    "# next study of that component the same day (Kornell, Hays & Bjork 2009; Richland, Kornell & Kao 2009).\n"
    f"R56_POT = 0.0  # the study's gain x (1 + R56_POT); rule {POT:.3f} from the two studies' recall ratios\n"
    "\n"
    "\n"
    "def _r56_mark(w: World, i, k, cal):\n"
    "    if getattr(w, 'r56_day', None) is None:\n"
    "        w.r56_day = np.full(w.theta.shape, -1)\n"
    "    w.r56_day[i, k] = cal\n"
    "\n"
    "\n"
    "def _r56_apply(w: World, th0):\n"
    "    \"\"\"After a study: a marked learner and component (a failed attempt today) gains R56_POT times the study's own\n"
    "    gain more (capped at the limit); the mark is used up.\"\"\"\n"
    "    if getattr(w, 'r56_day', None) is None:\n"
    "        return\n"
    "    pot = (w.r56_day == calendar(w.day)) & (w.theta > th0)\n"
    "    if not pot.any():\n"
    "        return\n"
    "    i, k = np.nonzero(pot)\n"
    "    th = w.theta[i, k]\n"
    "    w.theta[i, k] = np.minimum(th + R56_POT * (th - th0[i, k]), np.maximum(w.limit()[i, k], th))\n"
    "    w.r56_day[i, k] = -1\n"
    "\n"
    "\n"
    "def _r56_wrap(fn):\n"
    "    def wrapped(w: World, *a, **k):\n"
    "        if not R56_POT:\n"
    "            return fn(w, *a, **k)\n"
    "        th0 = w.theta.copy()\n"
    "        r = fn(w, *a, **k)\n"
    "        _r56_apply(w, th0)\n"
    "        return r\n"
    "    wrapped.__name__, wrapped.__doc__ = fn.__name__, fn.__doc__\n"
    "    return wrapped\n"
    "\n"
    "\n"
    "lessons, case_lesson, restudy = _r56_wrap(lessons), _r56_wrap(case_lesson), _r56_wrap(restudy)  # noqa: F811\n")

EDITS_56 = [
    ("world.py",
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)",
     R56_BLOCK + "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)"),
    ("world.py",
     "            w.fam[i, k] += FAM_G * (1 - w.fam[i, k])  # seeing the answer still builds familiarity\n"
     "            w.fam_peak[i, k] = np.maximum(w.fam_peak[i, k], w.fam[i, k])\n",
     "            w.fam[i, k] += FAM_G * (1 - w.fam[i, k])  # seeing the answer still builds familiarity\n"
     "            w.fam_peak[i, k] = np.maximum(w.fam_peak[i, k], w.fam[i, k])\n"
     "            if R56_POT:  # row 56: a failed, unassisted retrieval attempt marks the component for today\n"
     "                f_ = r & ~y[is_short] & ~guess[is_short] & ~assist[is_short]\n"
     "                _r56_mark(w, i[f_], k[f_], cal)\n"),
    ("evaluator/workarounds.py",
     "    if getattr(W, 'G9', 0):  # diag/g9_memory.py",
     "    if getattr(W, 'R56_POT', 0):  # diag/vbc_55_57.py row 56: a failed attempt today potentiates this lesson\n"
     "        W._r56_apply(w, th0)\n"
     "    if getattr(W, 'G9', 0):  # diag/g9_memory.py"),
]

# ------------------------------------------------------------------------------------------------ specs
DF = {"evaluate.R58_DESIGN_FIX": True}
VBC = dict(T.VARS["Vbc"])
VBC = {"G9": 1, **VBC}
F55, F55A, F56, F56HI = {"R55_WE": 2}, {"R55_WE": 1}, {"R56_POT": POT}, {"R56_POT": POT_HI}
BAT = {
    "DF": {"harness": dict(DF)},
    "DF55": {"set": dict(F55), "harness": dict(DF)},
    "DF56": {"set": dict(F56), "harness": dict(DF)},
    "Vbc": {"set": dict(VBC), "harness": dict(DF)},
    "Vbc55a": {"set": {**VBC, **F55A}, "harness": dict(DF)},
    "Vbc55": {"set": {**VBC, **F55}, "harness": dict(DF)},
    "Vbc56": {"set": {**VBC, **F56}, "harness": dict(DF)},
    "Vbc56hi": {"set": {**VBC, **F56HI}, "harness": dict(DF)},
    "Vbc5556": {"set": {**VBC, **F55, **F56}, "harness": dict(DF)},
    "PL55": {"set": {**VBC, "R55_WE": 2, "R55_GAIN": 3.0}, "harness": dict(DF)},
    "PL56": {"set": {**VBC, "R56_POT": 3.0}, "harness": dict(DF)},
    "Vbc56b": {"set": {**VBC, "R56_POT": POT_A83}, "harness": dict(DF)},  # row 83's amendment
    "Vbc56up": {"set": {**VBC, "R56_POT": POT_A83_RANGE[1]}, "harness": dict(DF)},
}
WORLD = {"TVbc": {"set": dict(VBC)}, "TVbc55": {"set": {**VBC, **F55}}, "TVbc56": {"set": {**VBC, **F56}},
         "TVbc5556": {"set": {**VBC, **F55, **F56}}, "T55": {"set": dict(F55)}}
B9S = {"V57": {"harness": {"compile.R57_FACT_ORDER_HOLE": True}},
       "Vbc57": {"set": dict(VBC), "harness": {"compile.R57_FACT_ORDER_HOLE": True}}}
SPECS = {**BAT, **WORLD, **B9S}
BAT_RUN = ["DF", "DF55", "DF56", "Vbc", "Vbc55a", "Vbc55", "Vbc56", "Vbc56hi", "Vbc5556"]
R30_RUN = ["Vbc", "Vbc55", "Vbc56", "Vbc5556"]
TGT_RUN = ["TVbc", "TVbc55", "TVbc56", "TVbc5556"]
P4_RUN = ["T55", "TVbc", "TVbc55", "TVbc5556"]
FIXED = {"Vbc55": ["55"], "Vbc56": ["56"], "Vbc5556": ["55", "56"]}
HELD = {"55": ["P4_novice", "P4_expert", "RK7", "RK30"], "56": ["B8", "RK7", "RK30"]}
RD_BAT, RD_R30, RD_TGT = GM.RD_BAT, GM.RD_R30, GM.RD_TGT
RD_B9 = Readout.custom("vbc_55_57:b9_readout", {"n": 400}, name="ka-b9-n400")
RD_P4 = Readout.custom("vbc_55_57:p4_readout", {"n": 1500}, name="p4-n1500")
JUDGED, SIZED = GM.JUDGED, GM.SIZED


def lab():
    return Lab(SCR / "lab")


# ------------------------------------------------------------------------------------------------ job side
def b9_readout(root, spec, seed, params):
    """B9 on the fact engine (known_answers.facts_job on the clone), with the plan's hole ids. World constants travel by
    OVERRIDE (run_facts installs the world itself); the compile flag is set before compiling."""
    import numpy as np
    import clone_lab as CL
    KA = importlib.import_module("known_answers")
    assert "world" not in sys.modules
    os.environ["OVERRIDE"] = ",".join(f"{k}={v}" for k, v in spec.get("set", {}).items())
    import compile as C
    import evaluate as E
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        assert mod == "compile" and hasattr(C, att), k
        setattr(C, att, v)
    levers = C.load_levers()
    sp = json.loads(json.dumps(KA.SPECS["B9"]))
    sp["run"]["n_learners"] = int(params.get("n", 400))
    plan = C.compile_design(sp, levers)
    assert plan["engine"] == "facts", plan["engine"]
    r = E.run_facts(plan, "base", seed, levers)
    W = sys.modules["world"]
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    rec = {"masks": {"subset": r["masks"]["subset"]}, "res": {"B9": r["arms"]}}
    st = KA.summarise_battery(rec)
    st["_holes"] = sorted(h["id"] for h in plan["holes"])
    return {"stats": st, "digest": CL.digest(rec["res"])}


def p4_readout(root, spec, seed, params):
    """patterns.p4_assistance at day 270 on the main trajectory (emulator_v2.narrow's calls up to then), config C2."""
    import clone_lab as CL
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    import world as W
    import patterns as P
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    w = W.build(seed)
    for day in range(271):
        if day == W.SUMMER_AT:
            W.test_score(w, W.MATHS, form=1301)
            W.decay_to(w, W.calendar(day))
            W.test_score(w, W.MATHS, form=1301)
            W.test_score(w, W.MATHS)
        if day == 270:
            out = {k: float(v) for k, v in P.p4_assistance(w).items()}
            break
        W.school_day(w)
    CL._assert_tree(root)
    return {"stats": out, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(HERE / "known_answers_fix.patch", label="known_answers_fix.patch (flags off)")
    L.apply_edits(GM.form_edits([1]), label="g9 shared + F1 (as committed)")
    L.apply_edits(T.WORLD_EDITS, label="row 58 F1 variants (flags off)")
    L.apply_edits(T.DF_EDITS, label="row 58 design fix (flag off)")
    if "R57_FACT_ORDER_HOLE" not in (L.dir / "edit" / WMREL / "evaluator" / "compile.py").read_text():
        L.apply_edits(EDITS_57, label="row 57 scorer (flag off)")  # HEAD carries it since 16 Nov (on by default)
    L.apply_edits(EDITS_55, label="row 55 worked examples (flag off)")
    L.apply_edits(EDITS_56, label="row 56 potentiation (flag off)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir, "POT", POT)


def recs(L, rd, cfg, seeds=SEEDS, tree="edit"):
    return [{"seed": r["seed"], "summary": r["stats"]} for r in L.load(rd, tree, cfg, seeds)]


def _job(L, rd, cfg, s, tree="edit"):
    return L.job(rd, tree, cfg, s, pythonpath=PYPATH)


def _compile_check():
    """P57's compile part, in this process on the clone's compile.py: holes with the flag on and off."""
    KA, _ = GM._ka()
    root = lab().dir / "edit" / WMREL
    sys.path[:0] = [str(root / "evaluator")]
    sys.modules.pop("compile", None)
    C = importlib.import_module("compile")
    assert Path(C.__file__).resolve().is_relative_to(root.resolve()), C.__file__
    levers = C.load_levers()
    out = {}
    for flag in (False, True):
        C.R57_FACT_ORDER_HOLE = flag
        hs = {k: sorted(h["id"] for h in C.compile_design(json.loads(json.dumps(v)), levers)["holes"])
              for k, v in KA.SPECS.items()}
        out[str(flag)] = {k: ("order-not-read-by-fact-engine" in v) for k, v in hs.items()}
        out[f"plans_{flag}"] = {k: C.compile_design(json.loads(json.dumps(v)), levers)["arms"] for k, v in KA.SPECS.items()
                                if k != "B9"}
    same = json.dumps(out.pop("plans_False"), sort_keys=True) == json.dumps(out.pop("plans_True"), sort_keys=True)
    C.R57_FACT_ORDER_HOLE = False
    sys.modules.pop("compile", None)
    sys.path.remove(str(root / "evaluator"))
    return {"hole_by_design": out, "component_plans_unchanged": same,
            "pass": out["True"]["B9"] and not out["False"]["B9"] and not any(v for k, v in out["True"].items() if k != "B9")}


def floor():
    KA, R = GM._ka()
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    out = {"N0": {}, "N1": {}}
    for rd in (RD_BAT, RD_R30, RD_TGT, RD_B9, RD_P4):
        L.run([_job(L, rd, "base", 0, t) for t in ("head", "edit")], workers=WORKERS)
        h, e = (L.load(rd, t, "base", [0]) for t in ("head", "edit"))
        assert h and e, f"null-check jobs failed: {rd.name}"
        out["N0"][rd.name] = {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}
    L.run([_job(L, rd, "Vbc", s) for rd in (RD_BAT, RD_R30) for s in SEEDS], workers=WORKERS)
    g9f1 = json.loads((HERE / "out" / "g9-f1" / "report.json").read_text())
    worst = 0.0
    rr = recs(L, RD_BAT, "Vbc")
    assert len(rr) == len(SEEDS)
    for ct in KA.CONTRASTS:
        if ct[1] == "B9":
            continue
        mine = KA.contrast(rr, ct)["per_seed"]
        worst = max(worst, max(abs(a - b) for a, b in zip(mine, g9f1["battery"]["Vbc"][ct[0]]["per_seed"])))
    rd = R.readout(recs(L, RD_R30, "Vbc"))
    for k in ("immediate", "delayed_2", "delayed_7", "delayed_30"):
        worst = max(worst, abs(rd["RK"][k]["D"] - g9f1["row30"]["Vbc"]["readout"]["RK"][k]["D"]))
    out["N1"] = {"max_abs_diff": worst, "reproduces": worst <= 1e-12}
    base_ok = all(v["identical"] for v in out["N0"].values()) and out["N1"]["reproduces"]
    out["base"] = "FLOOR PASS" if base_ok else "FLOOR FAIL: NOT READ"
    if base_ok:
        import numpy as np
        L.run([_job(L, RD_BAT, c, s) for c in ("PL55", "PL56") for s in SEEDS], workers=WORKERS)
        vb = recs(L, RD_BAT, "Vbc")
        for name, cfg, cid, need_sign in (("P55", "PL55", "B6_novice", True), ("P56", "PL56", "B7", False)):
            ct = next(c for c in KA.CONTRASTS if c[0] == cid)
            a, b = KA.contrast(recs(L, RD_BAT, cfg), ct), KA.contrast(vb, ct)
            d = np.array(a["per_seed"]) - np.array(b["per_seed"])
            ch, se = float(d.mean()), float(d.std(ddof=1) / np.sqrt(len(d)))
            ok = ch > 0 and plant_visible(ch, se) and (a["sign"] == "+" if need_sign else True)
            out[name] = {"contrast": cid, "plant_sign": a["sign"], "g": a["g"], "change_D": ch, "se": se,
                         "visible": plant_visible(ch, se), "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}
        L.run([_job(L, RD_B9, c, s) for c in ("base", "V57") for s in SEEDS], workers=WORKERS)
        b0 = {r["seed"]: r for r in L.load(RD_B9, "edit", "base", SEEDS)}
        b1 = {r["seed"]: r for r in L.load(RD_B9, "edit", "V57", SEEDS)}
        cc = _compile_check()
        same = all(b0[s]["digest"] == b1[s]["digest"] for s in SEEDS)
        hole_on = all("order-not-read-by-fact-engine" in b1[s]["stats"]["_holes"] for s in SEEDS)
        hole_off = not any("order-not-read-by-fact-engine" in b0[s]["stats"]["_holes"] for s in SEEDS)
        ok = cc["pass"] and cc["component_plans_unchanged"] and same and hole_on and hole_off
        out["P57"] = {**cc, "arms_identical_flag_on_off": same, "hole_on": hole_on, "hole_absent_off": hole_off,
                      "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v["identical"] for k, v in out["N0"].items()}), out["N1"], out["base"],
          {k: out[k]["verdict"] for k in ("P55", "P56", "P57") if k in out})


def _floor():
    f = json.loads((OUT / "floor.json").read_text())
    assert f["base"] == "FLOOR PASS", "N0/N1 did not pass: nothing is read"
    return f


def run():
    _floor()
    L = lab()
    L.run([_job(L, RD_BAT, c, s) for c in BAT_RUN for s in SEEDS]
          + [_job(L, RD_R30, c, s) for c in R30_RUN for s in SEEDS]
          + [_job(L, RD_B9, "Vbc57", s) for s in SEEDS], workers=WORKERS)


def targets():
    _floor()
    L = lab()
    L.run([_job(L, RD_TGT, "base", s, "head") for s in TSEEDS] + [_job(L, RD_TGT, c, s) for c in TGT_RUN for s in TSEEDS]
          + [_job(L, RD_P4, "base", s, "head") for s in TSEEDS] + [_job(L, RD_P4, c, s) for c in P4_RUN for s in TSEEDS],
          workers=WORKERS)


# ------------------------------------------------------------------------------------------------ report
def _paired(a, b):
    import numpy as np
    d = np.array(a) - np.array(b)
    return float(d.mean()), float(d.std(ddof=1) / np.sqrt(len(d))), d.tolist()


def report():
    import numpy as np
    KA, R = GM._ka()
    L = lab()
    fl = _floor()
    rep = {"label": "development evidence on spent seeds and targets; graded per PLAYBOOK 12.5",
           "floor": {k: (fl[k]["verdict"] if isinstance(fl.get(k), dict) and "verdict" in fl[k] else fl.get(k))
                     for k in ("base", "P55", "P56", "P57")},
           "rules": {"POT": POT, "POT_HI": POT_HI, "KHB": KHB, "RKK": RKK}, "battery": {}, "gap": {}, "moves": {},
           "verdicts": {}, "row30": {}, "b9": {}, "interaction": {}, "held_out": {}, "targets": {}, "p4": {}}
    tab = {}
    for cfg in BAT_RUN + ["PL55", "PL56"]:
        rr = recs(L, RD_BAT, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        tab[cfg] = {}
        for c in KA.CONTRASTS:
            if c[1] == "B9":
                continue
            r = KA.contrast(rr, c)
            u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED.get(c[0]))
            u.update({"verdict": r["verdict"], "sign": r["sign"], "per_seed": r["per_seed"]})
            tab[cfg][c[0]] = u
        nv, rv = tab[cfg]["B6_novice"]["verdict"], tab[cfg]["B6_reversal"]["verdict"]
        tab[cfg]["B6"] = {"verdict": "B6 MET" if nv == rv == "PASS" else
                          "B6 NOT MET: " + ", ".join(p for p, v in (("novice", nv), ("reversal", rv)) if v != "PASS")}
        tab[cfg]["B1"]["b1_verdict"] = T.b1_verdict(tab[cfg]["B1"])
    rep["battery"] = tab
    Zs = {c: sum(abs(tab[c][x]["z_from_published"]) for x in SIZED) for c in tab}
    Ws = {c: sum(1 - tab[c][x]["p_expected"] for x in JUDGED) for c in tab}
    refs = {"DF55": "DF", "DF56": "DF", "Vbc": "DF", "Vbc55a": "Vbc", "Vbc55": "Vbc", "Vbc56": "Vbc", "Vbc56hi": "Vbc",
            "Vbc5556": "Vbc"}
    for cfg, ref in refs.items():
        mv = {}
        for c in KA.CONTRASTS:
            cid, exp = c[0], c[6]
            if cid not in JUDGED:
                continue
            ch, se, _ = _paired(tab[cfg][cid]["per_seed"], tab[ref][cid]["per_seed"])
            mv[cid] = {"change_D": ch, "se": se, "g_ref": tab[ref][cid]["g"], "g": tab[cfg][cid]["g"],
                       "direction": T._direction(exp if exp != "-or0" else "-", ch, se, tab[cfg][cid]["g"], tab[ref][cid]["g"])}
        rep["moves"][cfg] = mv
        gv = ("NARROWS THE GAP" if Zs[cfg] < Zs[ref] and Ws[cfg] < Ws[ref] else
              "WIDENS THE GAP" if Zs[cfg] > Zs[ref] and Ws[cfg] > Ws[ref] else "MIXED")
        rep["gap"][cfg] = {"Z": Zs[cfg], "W": Ws[cfg], "ref": ref, "Z_ref": Zs[ref], "W_ref": Ws[ref], "verdict": gv}
        rep["verdicts"][cfg] = {"B6": tab[cfg]["B6"]["verdict"], "B7": tab[cfg]["B7"]["verdict"],
                                "B1": tab[cfg]["B1"]["b1_verdict"], "gap": gv}
    rep["gap"]["DF"] = {"Z": Zs["DF"], "W": Ws["DF"]}
    # interactions
    for f, (vf, df) in {"55": ("Vbc55", "DF55"), "56": ("Vbc56", "DF56")}.items():
        rows = {}
        for cid in JUDGED:
            a = np.array(tab[vf][cid]["per_seed"]) - np.array(tab["Vbc"][cid]["per_seed"])
            b = np.array(tab[df][cid]["per_seed"]) - np.array(tab["DF"][cid]["per_seed"])
            m, se, _ = _paired(a, b)
            rows[cid] = {"I": m, "se": se, "on_vbc": float(a.mean()), "on_df": float(b.mean()),
                         "verdict": "INTERACTS" if abs(m) > 3 * se else "no interaction at 3 SE"}
        rep["interaction"][f"{f}_x_Vbc"] = rows
    rows = {}
    for cid in JUDGED:
        x = {c: np.array(tab[c][cid]["per_seed"]) for c in ("Vbc5556", "Vbc55", "Vbc56", "Vbc")}
        i_ = x["Vbc5556"] - x["Vbc55"] - x["Vbc56"] + x["Vbc"]
        m, se = float(i_.mean()), float(i_.std(ddof=1) / np.sqrt(len(i_)))
        rows[cid] = {"I": m, "se": se, "verdict": "INTERACTS" if abs(m) > 3 * se else "no interaction at 3 SE"}
    rep["interaction"]["55_x_56"] = rows
    # B9 (row 57)
    for cfg in ("base", "V57", "Vbc57"):
        rr = L.load(RD_B9, "edit", cfg, SEEDS)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        ct = next(c for c in KA.CONTRASTS if c[0] == "B9")
        r = KA.contrast([{"seed": x["seed"], "summary": x["stats"]} for x in rr], ct)
        holes = rr[0]["stats"]["_holes"]
        expressible = "order-not-read-by-fact-engine" not in holes
        e = {"holes": holes, "digests": [x["digest"] for x in rr], "D": r["D"], "per_seed": r["per_seed"]}
        if expressible:
            e.update({"verdict": r["verdict"], "g": r["g"], "sign": r["sign"],
                      **{k: v for k, v in KA.unc(r["D"], r["se"], r["g"], r["se_g"], len(rr), "-", KA.PUBLISHED["B9"]).items()
                         if k in ("p_expected", "z_from_published")}})
        else:
            e["verdict"] = "B9 NOT EXPRESSIBLE" if all(v == 0 for v in r["per_seed"]) else "B9 READ (hole, arms differ)"
        rep["b9"][cfg] = e
    rep["b9"]["interaction_with_Vbc"] = ("NO INTERACTION (by construction, checked)"
                                         if rep["b9"]["Vbc57"]["digests"] == rep["b9"]["V57"]["digests"] else "INTERACTS")
    # row 30
    pub = KA.PUBLISHED["B1"]
    pubrk = (-pub[0], pub[1], pub[2], pub[3] + "; oriented restudy - retrieval")
    rr30 = {}
    for cfg in R30_RUN:
        rr = recs(L, RD_R30, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        rr30[cfg] = rr
        rd = R.readout(rr)
        e = {"readout": rd, "verdict": rd["verdict"],
             "digests": [r["digest"] for r in L.load(RD_R30, "edit", cfg, SEEDS)]}
        for k, lab_ in (("delayed_7", "RK7"), ("delayed_30", "RK30")):
            x = rd["RK"][k]
            se_g = abs(x["se"] * x["g"] / x["D"]) if x["D"] else float("nan")
            e[lab_] = KA.unc(x["D"], x["se"], x["g"], se_g, len(rr), "-", pubrk)
        if cfg != "Vbc":
            for k, lab_ in (("delayed_7", "RK7"), ("delayed_30", "RK30")):
                c = KA.paired(rr, rr30["Vbc"], "RK", "D", k)
                c["direction"] = ("toward" if c["change"] < -2 * c["se"] else "away" if c["change"] > 2 * c["se"]
                                  else "no clear move")
                e[f"change_{lab_}"] = c
            e["bit_identical_to_Vbc"] = e["digests"] == [r["digest"] for r in L.load(RD_R30, "edit", "Vbc", SEEDS)]
        rep["row30"][cfg] = e
    # targets and P4
    bands = fit_config_bands(lab().dir / "head" / WMREL)
    tg = {c: {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", c, TSEEDS)} for c in TGT_RUN}
    tg["head"] = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "head", "base", TSEEDS)}
    have_t = all(len(v) == len(TSEEDS) for v in tg.values())
    if have_t:
        for c in TGT_RUN:
            vh = side_effects(tg["head"], tg[c], bands=bands)
            rep["targets"][c] = {"vs_head": {k: vh[k] for k in ("moved_beyond_seed_sd", "moved_away_from_band",
                                                                   "identical_keys", "n_keys")}}
            if c != "TVbc":
                vv = side_effects(tg["TVbc"], tg[c], bands=bands)
                rep["targets"][c]["vs_TVbc"] = {k: vv[k] for k in ("moved_beyond_seed_sd", "moved_away_from_band",
                                                                     "identical_keys", "n_keys")}
                rep["targets"][c]["vs_TVbc_rows"] = {k: vv["rows"][k] for k in vv["rows"] if vv["rows"][k]["moved"]}
            (OUT / f"targets-{c}.json").write_text(json.dumps({"vs_head": vh, **({"vs_TVbc": vv} if c != "TVbc" else {}),
                                                               "label": "development evidence on spent targets"},
                                                              indent=1) + "\n")
    p4 = {c: {r["seed"]: r["stats"] for r in L.load(RD_P4, "edit", c, TSEEDS)} for c in P4_RUN}
    p4["head"] = {r["seed"]: r["stats"] for r in L.load(RD_P4, "head", "base", TSEEDS)}
    have_p = all(len(v) == len(TSEEDS) for v in p4.values())
    if have_p:
        for c in P4_RUN + ["head"]:
            rep["p4"][c] = {k: float(np.mean([p4[c][s][k] for s in TSEEDS])) for k in P4_BANDS}
        for c, ref in (("T55", "head"), ("TVbc", "head"), ("TVbc55", "TVbc"), ("TVbc5556", "TVbc")):
            se_ = side_effects(p4[ref], p4[c], keys=list(P4_BANDS), bands=P4_BANDS)
            rep["p4"][f"{c}_vs_{ref}"] = se_["rows"]
            for k, row in se_["rows"].items():  # 2 paired SE (the held-out rule), band direction as side_effects
                ch, se = row["change"], row["paired_se"]
                dh = max(P4_BANDS[k][0] - row["head"], 0.0, row["head"] - P4_BANDS[k][1])
                de = max(P4_BANDS[k][0] - row["edit"], 0.0, row["edit"] - P4_BANDS[k][1])
                row["held_out_direction"] = ("no clear move" if abs(ch) <= 2 * se else
                                             "toward" if de < dh else "away" if de > dh else "inside")
        for k in P4_BANDS:
            x = np.array([(p4["TVbc55"][s][k] - p4["TVbc"][s][k]) - (p4["T55"][s][k] - p4["head"][s][k]) for s in TSEEDS])
            rep["p4"].setdefault("55_x_Vbc", {})[k] = {"I": float(x.mean()), "se": float(x.std(ddof=1) / 2),
                                                       "verdict": "INTERACTS" if abs(x.mean()) > 3 * x.std(ddof=1) / 2
                                                       else "no interaction at 3 SE"}
    # held out and recommendation
    for cfg, fixes in FIXED.items():
        d = {}
        for f in fixes:
            for h in HELD[f]:
                if h in ("RK7", "RK30"):
                    d[h] = rep["row30"][cfg][f"change_{h}"]["direction"]
                elif h == "B8":
                    d[h] = rep["moves"][cfg]["B8"]["direction"]
                elif have_p:
                    d[h] = rep["p4"][f"T{cfg}_vs_TVbc"][h]["held_out_direction"]
                else:
                    d[h] = "not run"
        away = [h for h, v in d.items() if v == "away"]
        d["verdict"] = "HELD OUT: ALL CLEAR" if not away else f"HELD OUT: {', '.join(away)} AWAY"
        d["n_away"] = len(away)
        rep["held_out"][cfg] = d
    # the registered rule's pool includes Vbc itself (no fix, so no held-out check); the first draft of this code left it
    # out (corrected to the docstring before the targets or P4 were read; see the README section)
    pool = ["Vbc"] + [c for c in FIXED if rep["held_out"][c]["n_away"] == 0]
    best = min(pool, key=lambda c: (Ws[c], Zs[c]))
    note = ("lowest W among Vbc and the fixed configurations with no held-out check moving away"
            if len(pool) > 1 else "every fixed configuration has a held-out check moving away: Vbc")
    rep["recommended_pool"] = {c: {"W": Ws[c], "Z": Zs[c]} for c in pool}
    rep["recommended"] = {"config": best, "with_57": rep["floor"].get("P57") == "FLOOR PASS", "Z": Zs[best], "W": Ws[best],
                          "Z_Vbc": Zs["Vbc"], "W_Vbc": Ws["Vbc"], "note": note}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for cfg, t in tab.items():
        print(f"--- {cfg}  Z {Zs[cfg]:.2f} W {Ws[cfg]:.2f}  {rep['verdicts'].get(cfg, '')}")
        for cid, u in t.items():
            if "g" not in u:
                continue
            z = f" z {u['z_from_published']:+.2f}" if "z_from_published" in u else ""
            print(f"  {cid:12s} g {u['g']:+.3f} [{u['g_95'][0]:+.3f},{u['g_95'][1]:+.3f}] P {u['p_expected']:.2f}{z} {u['verdict']}")
    print(json.dumps({k: {c: v["verdict"] for c, v in r.items()} for k, r in rep["interaction"].items()}, indent=0))
    print(json.dumps(rep["b9"], default=str)[:1500])
    for cfg, e in rep["row30"].items():
        rk = e["readout"]["RK"]
        print(cfg, " ".join(f"{rk[c]['D']:+.4f}{rk[c]['sign']}" for c in ("immediate", "delayed_2", "delayed_7", "delayed_30")),
              f"g7 {e['RK7']['g']:+.3f} g30 {e['RK30']['g']:+.3f}", e["verdict"],
              {k: e[k]["direction"] for k in ("change_RK7", "change_RK30") if k in e}, e.get("bit_identical_to_Vbc"))
    print(json.dumps(rep["held_out"], indent=0), rep["recommended"])
    print(json.dumps(rep["p4"], indent=0, default=float)[:3000])
    print(json.dumps({c: v for c, v in rep["targets"].items()}, default=float)[:4000])


# ------------------------------------------------------------------------------------------------ row 83's amendment
def amend83():
    """Row 83 (docstring, SOURCE AMENDMENT FOR ROW 83): floors A1 and A2, then Vbc56b and Vbc56up against Vbc."""
    import numpy as np
    KA, R = GM._ka()
    L = lab()
    for k in ("Vbc56b", "Vbc56up"):  # runner: bind the amendment's specs on whichever clone setup froze
        L.add_spec(k, SPECS[k])
    old = json.loads((OUT / "report.json").read_text())
    out = {"label": "development evidence on spent seeds and targets; row 83's amendment (docstring)",
           "clone": {k: L.meta[k] for k in ("commit", "frozen_at")},
           "rule": {"POT_A83": POT_A83, "range": list(POT_A83_RANGE), "POT_committed": POT, "RKK5": RKK5,
                    "KHB_equal_time": KHB_EQ}, "floor": {}}
    L.run([_job(L, RD_BAT, c, s) for c in ("Vbc", "Vbc56") for s in SEEDS], workers=WORKERS)
    for name, cfg in (("A1", "Vbc"), ("A2", "Vbc56")):
        rr = recs(L, RD_BAT, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        worst = max(max(abs(a - b) for a, b in zip(KA.contrast(rr, ct)["per_seed"], old["battery"][cfg][ct[0]]["per_seed"]))
                    for ct in KA.CONTRASTS if ct[1] != "B9")
        out["floor"][name] = {"max_abs_diff": worst, "verdict": "FLOOR PASS" if worst <= 1e-12 else "FLOOR FAIL: NOT READ"}
    print("floors", json.dumps(out["floor"]), flush=True)
    if any(v["verdict"] != "FLOOR PASS" for v in out["floor"].values()):
        (OUT / "amend83.json").write_text(json.dumps(out, indent=1) + "\n")
        return
    L.run([_job(L, RD_BAT, c, s) for c in ("Vbc56b", "Vbc56up") for s in SEEDS], workers=WORKERS)
    r30_identical = bool(old["row30"]["Vbc56"].get("bit_identical_to_Vbc"))
    if r30_identical:
        L.run([_job(L, RD_R30, c, 0) for c in ("Vbc", "Vbc56b")], workers=WORKERS)
        dv, db = (L.load(RD_R30, "edit", c, [0])[0]["digest"] for c in ("Vbc", "Vbc56b"))
        out["row30"] = {"rule": "committed Vbc56 row 30 bit-identical to Vbc: seed 0 checked at the new constant",
                        "seed0_identical": dv == db}
        r30 = {"RK7": "no clear move" if dv == db else "NOT CHECKED (seed 0 differs: run row 30 on seeds 0-5)",
               "RK30": "no clear move" if dv == db else "NOT CHECKED (seed 0 differs: run row 30 on seeds 0-5)"}
    else:
        L.run([_job(L, RD_R30, c, s) for c in ("Vbc", "Vbc56b") for s in SEEDS], workers=WORKERS)
        rv, rb = recs(L, RD_R30, "Vbc"), recs(L, RD_R30, "Vbc56b")
        out["row30"], r30 = {}, {}
        for k, lab_ in (("delayed_7", "RK7"), ("delayed_30", "RK30")):
            c = KA.paired(rb, rv, "RK", "D", k)
            c["direction"] = ("toward" if c["change"] < -2 * c["se"] else "away" if c["change"] > 2 * c["se"]
                              else "no clear move")
            out["row30"][f"change_{lab_}"] = c
            r30[lab_] = c["direction"]
    tab = {}
    for cfg in ("Vbc", "Vbc56", "Vbc56b", "Vbc56up"):
        rr = recs(L, RD_BAT, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        tab[cfg] = {}
        for c in KA.CONTRASTS:
            if c[1] == "B9":
                continue
            r = KA.contrast(rr, c)
            u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED.get(c[0]))
            u.update({"verdict": r["verdict"], "sign": r["sign"], "per_seed": r["per_seed"], "se_g": r["se_g"]})
            tab[cfg][c[0]] = u
    out["battery"] = tab
    Zs = {c: sum(abs(tab[c][x]["z_from_published"]) for x in SIZED) for c in tab}
    Ws = {c: sum(1 - tab[c][x]["p_expected"] for x in JUDGED) for c in tab}
    out["moves"], out["gap"], out["verdicts"] = {}, {}, {}
    for cfg in ("Vbc56", "Vbc56b", "Vbc56up"):
        mv = {}
        for c in KA.CONTRASTS:
            cid, exp = c[0], c[6]
            if cid not in JUDGED:
                continue
            ch, se, d = _paired(tab[cfg][cid]["per_seed"], tab["Vbc"][cid]["per_seed"])
            mv[cid] = {"change_D": ch, "se": se, "g_ref": tab["Vbc"][cid]["g"], "g": tab[cfg][cid]["g"],
                       "direction": T._direction(exp if exp != "-or0" else "-", ch, se, tab[cfg][cid]["g"],
                                                 tab["Vbc"][cid]["g"])}
        out["moves"][cfg] = mv
        gv = ("NARROWS THE GAP" if Zs[cfg] < Zs["Vbc"] and Ws[cfg] < Ws["Vbc"] else
              "WIDENS THE GAP" if Zs[cfg] > Zs["Vbc"] and Ws[cfg] > Ws["Vbc"] else "MIXED")
        out["gap"][cfg] = {"Z": Zs[cfg], "W": Ws[cfg], "Z_ref": Zs["Vbc"], "W_ref": Ws["Vbc"], "verdict": gv}
        held = {"B8": mv["B8"]["direction"], **r30}
        away = [h for h, v in held.items() if v == "away"]
        out["verdicts"][cfg] = {"56": {"B7_verdict": tab[cfg]["B7"]["verdict"], "B7_P": tab[cfg]["B7"]["p_expected"],
                                       "B7_change": mv["B7"]},
                                "held_out": {**held, "verdict": "HELD OUT: ALL CLEAR" if not away else
                                             f"HELD OUT: {', '.join(away)} AWAY", "n_away": len(away)},
                                "B8_verdict": tab[cfg]["B8"]["verdict"], "B8_P": tab[cfg]["B8"]["p_expected"],
                                "gap": gv, "admitted_to_pool": not away}
    old_v = {"B7_verdict": old["battery"]["Vbc56"]["B7"]["verdict"], "B8_verdict": old["battery"]["Vbc56"]["B8"]["verdict"],
             "held_out": old["held_out"]["Vbc56"]["verdict"], "gap": old["gap"]["Vbc56"]["verdict"]}
    new_v = {"B7_verdict": out["verdicts"]["Vbc56b"]["56"]["B7_verdict"], "B8_verdict": out["verdicts"]["Vbc56b"]["B8_verdict"],
             "held_out": out["verdicts"]["Vbc56b"]["held_out"]["verdict"], "gap": out["verdicts"]["Vbc56b"]["gap"]}
    out["committed_vs_amended"] = {"committed_Vbc56": old_v, "amended_Vbc56b": new_v,
                                   "changed": {k: [old_v[k], new_v[k]] for k in old_v if old_v[k] != new_v[k]},
                                   "note": "the committed gap verdict used the pre-amendment sizes; Vbc56 at .331 is "
                                           "re-judged here with the amended sizes in out['gap']['Vbc56']"}
    (OUT / "amend83.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for cfg in ("Vbc56", "Vbc56b", "Vbc56up"):
        v = out["verdicts"][cfg]
        print(cfg, "B7", v["56"]["B7_verdict"], f"P {v['56']['B7_P']:.3f}", "B8", v["B8_verdict"], f"P {v['B8_P']:.3f}",
              v["held_out"]["verdict"], v["gap"], json.dumps({k: out["moves"][cfg][k] for k in ("B7", "B8")}, default=float))
    print(json.dumps(out["committed_vs_amended"], indent=0))


# ------------------------------------------------------------------------------------------------ patches
STACK = ["known_answers_fix.patch", "g9_f1_timescale.patch", "g9_f1_design_fix.patch"]
PFILES = [f"{WMREL}/{f}" for f in ("world.py", "evaluator/workarounds.py", "evaluator/evaluate.py", "evaluator/compile.py")]


def _stack_tree(td: Path) -> Path:
    """HEAD's files with the three committed patches applied in order (the base the fixes apply on)."""
    t = td / "stack"
    for f in PFILES:
        p = t / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))
    for pf in STACK:
        subprocess.run(["git", "apply", "--unsafe-paths", str(HERE / pf)], cwd=t, check=True)
    return t


def _diff(a: Path, b: Path, out: Path):
    chunks = []
    for f in PFILES:
        r = subprocess.run(["diff", "-u", str(a / f), str(b / f)], capture_output=True, text=True)
        if r.returncode == 1:
            lines = r.stdout.splitlines(keepends=True)
            lines[0], lines[1] = f"--- a/{f}\n", f"+++ b/{f}\n"
            chunks.append("".join(lines))
    out.write_text("".join(chunks))


def _edit_tree(src: Path, dst: Path, edits):
    shutil.copytree(src, dst)
    for rel, old, new in edits:
        p = dst / WMREL / rel
        s = p.read_text()
        assert s.count(old) == 1, (rel, old[:60])
        p.write_text(s.replace(old, new))


def _check(tree: Path, patches) -> dict:
    with __import__("tempfile").TemporaryDirectory(dir=SCR) as td2:
        t = Path(td2) / "t"
        shutil.copytree(tree, t)
        res = []
        for pf in patches:
            r = subprocess.run(["git", "apply", "--unsafe-paths", str(pf)], cwd=t, capture_output=True, text=True)
            res.append({"patch": pf.name, "applies": r.returncode == 0, "error": r.stderr.strip() or None})
            if r.returncode:
                break
        return {"sequence": [p.name for p in patches], "ok": all(x["applies"] for x in res), "steps": res}


def patch():
    import tempfile
    SCR.mkdir(parents=True, exist_ok=True)
    out = {"base_stack": ["HEAD"] + STACK}
    with tempfile.TemporaryDirectory(dir=SCR) as td:
        td = Path(td)
        st = _stack_tree(td)
        e57 = [] if "R57_FACT_ORDER_HOLE" in (st / WMREL / "evaluator" / "compile.py").read_text() else EDITS_57
        for name, edits in (("57", e57), ("55", EDITS_55), ("56", EDITS_56)):
            _edit_tree(st, td / f"e{name}", edits)
            _diff(st, td / f"e{name}", HERE / f"vbc_{name}.patch")
        P = {n: HERE / f"vbc_{n}.patch" for n in ("55", "56", "57")}
        out["checks"] = [_check(st, [P["55"]]), _check(st, [P["56"]]), _check(st, [P["57"]]),
                         _check(st, [P["57"], P["55"], P["56"]]), _check(st, [P["56"], P["55"]])]
        # 57 touches only compile.py: it also applies to HEAD alone
        h = td / "head"
        for f in PFILES:
            p = h / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{f}"], cwd=REPO))
        out["57_on_HEAD_alone"] = _check(h, [P["57"]])
        # the clone's edit tree equals the stack plus all three patches (for the patched files)
        full = td / "full"
        shutil.copytree(st, full)
        for n in ("57", "55", "56"):
            subprocess.run(["git", "apply", "--unsafe-paths", str(P[n])], cwd=full, check=True)
        ed = lab().dir / "edit"
        out["stack_plus_patches_equals_clone"] = {f: (full / f).read_bytes() == (ed / f).read_bytes() for f in PFILES}
    (OUT / "patches.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def clean():
    shutil.rmtree(SCR / "lab" / "runs", ignore_errors=True)
    shutil.rmtree(SCR / "lab" / "queue", ignore_errors=True)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    fn = {"setup": setup, "floor": floor, "run": run, "targets": targets, "report": report, "patch": patch, "clean": clean,
          "amend83": amend83}
    if cmd not in fn:
        raise SystemExit(__doc__)
    fn[cmd]()


if __name__ == "__main__":
    main()
