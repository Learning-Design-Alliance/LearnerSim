"""
Fix-queue row 230 (DECIDED 18 Nov, David: the B5/IL1 conflict is part source uncertainty and part model uncertainty;
test what is best; no single fix), with row 231's rival form and IL1's delay clause on a spaced design (row 231 (b)),
on the release base. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: a reading and a decomposition, not
a fit, a registration or a flight. This docstring is the pre-registration; the file was committed alone, before any
run. No pinned file is edited (world.py, patterns.py and the evaluator change only on the clone, and leave as patches
for the main session); mechanisms.yaml, targets.yaml and target_registry.py are not touched; no sealed or reserved data
(spent seeds only, asserted by clone_lab in every job). Nothing is chosen between the two forms.

THE CONFLICT (rows 101, 227). On the release base B5 (Taylor & Rohrer 2010, d 1.21) reads g about +.16 (z about -2.2),
and every SIM_MAX x DISC_G setting that raises B5 raises IL1_d1 (band [[sealed], [sealed]], resting on Rohrer, Dedrick & Stershic
2015's d .42) about 2.5 times as fast, so no dial setting meets both. Row 227 found: the IL1 harness has Taylor &
Rohrer's DESIGN (one session, cued blocked vs uncued interleaved, test next day) and Rohrer 2015's BAND; B5's design (two
sessions a week apart, 4 per skill) does not match its own source's dose; both rest on single studies inside a maths
distribution with tau about .48 (Brunmair & Richter 2019, maths tau^2 .23, p. 1041); and the model's B5 effect is the
blocked arm falling, not the interleaved arm rising (row 231's rival).

THE PARTS (David's plan, 18 Nov), each a switch in the decomposition below:
  (a) SOURCE, B5's design. B5 re-specified to Taylor & Rohrer 2010's own dose and design: lesson day 0, ONE practice
      session on day 0 with 11 attempts per skill (8 partial + 3 full in the source; the model has no partial
      problems), blocked vs interleaved, check the next day (end_day 1), delayed 7 kept. Three skills, confusable (the
      source had four kinds; four do not fit ahead of the curriculum at B5's start, compile.py's skills check). Spacing
      inside the session is equal by construction (the model has no sub-day time axis; the source equated it with
      fillers). This is row 227's V2. It is written into diag/known_answers.py as a DATED AMENDMENT (SOURCE AMENDMENT
      3, committed after this file and before any run): SPECS["B5"] becomes the new design; the registered design stays
      readable as B5_A0 (and SPECS_A0, the battery as registered), and every entry script whose records were made under
      the old design (listed there by name, as A0_READERS is for PUBLISHED_A0) keeps reading SPECS_A0, so no committed
      record changes meaning. PUBLISHED["B5"] (size 1.21, spread .45, widening .15) is unchanged: the size was always
      this design's.
  (b) SOURCE, IL1's band. The IL1 harness copies Taylor & Rohrer's design (row 227, read from patterns.il_interleaving:
      one session, 4 components x 6 attempts, cued blocked vs uncued interleaved, test one day later, no day-scale
      spacing contrast), so its source is re-assigned to Taylor & Rohrer 2010: size 1.21, spread .45 (B5's), widening
      .25 (JUDGEMENT: the harness is chess and typing at 4 x 6 attempts in the model's whole class, not fourth-grade
      maths at 4 x 11). Under A0 it answers to Rohrer 2015: size .42, spread .179 (the claim's SE from its 95% CI),
      widening .25 (JUDGEMENT: a 3-month classroom package against a one-session harness). The re-sourcing changes
      targets.yaml's band, which is not edited here: it is a proposal for the main session and David (APPLY note).
  (b') SOURCE, the other route David named: IL1's DESIGN re-specified to Rohrer et al. 2015/2020's multi-session
      classroom design, the band kept on Rohrer 2015 (.42, .179, widening .25). A new report-only harness IL1R
      (patterns.il_rohrer, behind HARNESS_IL1R, default off; a patch for the main session, read here on the clone),
      called on day 300 right after il_interleaving, on its own branch: IL1's arm assignment (arms(b, 6112)), its eight
      components (chess and typing, 4 each), lessons ("tell") on every component first; then six weekly sessions (the
      branch's day advanced 5 school days, i.e. 7 calendar days, and decay_to run, between sessions): the INTERLEAVED
      arm does one uncued attempt of every component per session (order shuffled, numpy default_rng(6118)), 6 per
      component in all; the BLOCKED arm does component q's six attempts, cued, in session q (q = 0-3; sessions 4-5
      none). A week after the sixth session both arms do a REVIEW (one uncued attempt per component, shuffled), as the
      source's review assignment. Tests 1 and 30 calendar days after the review (40 items, forms 6116 and 6117, as
      IL1's 6114/6115), IL1R_d1 and IL1R_d30 by IL1's formula. Interleaving here carries spacing, as in the source.
      (b') is reported as an alternative to (b), in a second decomposition with (b') in (b)'s place; it is the route
      for row 231 (b).
  (c) SOURCE, the between-study spread. tau = sqrt(.23) (unrounded, .4796) added in quadrature to B5's spread and to
      IL1's (whichever source it answers to). Disclosed as such: a one-study size inside a heterogeneous maths
      distribution carries that distribution's spread.
  (2) MODEL, row 231's rival form, built on the clone as a default-off switch R231 (world.py, and the evaluator's copy
      of test_score's selection in evaluator/workarounds.py._score): "learned choice". In the current form, choosing an
      uncued item's component fails with chance sim(pair) x sigmoid(-discrim(pair)) for each neighbour, and discrim(pair)
      grows by DISC_G on every uncued choice, (1 + DISC_ERR) times more after a wrong one, whatever the learner knows:
      novices who err most gain most discrimination, and interleaving can only stop the blocked arm's confusion. Under
      R231 1:
        - the choice skill belongs to the item's own component, per learner (w.r231_choice, n x K, zero at build and
          at a curriculum reset): each side's confusion chance is sim(pair) x sigmoid(R231_C0 - choice(k));
        - it grows only on a CORRECT uncued choice where a confusable neighbour exists (has_l or has_r), by R231_G x
          known(theta_k / L_k), the learner's known-state probability before the attempt: a choice is learned only
          when the chosen procedure is one the learner can run (the prior-knowledge condition, Rau, Aleven & Rummel
          2010: interleaving helps less, or hurts, at low prior knowledge); no gain from a confusion (DISC_ERR unused);
        - the discriminable-categories condition (Kang & Pashler 2012: interleaving teaches by discriminative contrast,
          so it needs categories with a contrast to learn; Rau et al.: interleaving representations of ONE concept
          does not help) enters through sim: with no confusable neighbour there is no choice to fail or learn.
      Defaults R231_G .08 (= DISC_G) and R231_C0 0 (JUDGEMENT; at choice 0 each side's chance equals the current
      form's at discrim 0). R231 0 leaves every path bit-identical (floor F0).

THE CLONE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + row 108's STACK (h3_plumbing, the eight H1 patches,
h1_row102_g9_mapping, h2_quit_curve, h2_quit_curve_evaluator_after_h1; every flag off) + this study's two clone edits
(R231 in world.py and evaluator/workarounds.py; HARNESS_IL1R and il_rohrer in patterns.py; every new flag off).
h1_row101_discrimination.patch is not applied (it ships off; off equals the row 102 base). The release base RBQ =
G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, QUIT_CURVE 2 (row 108), with the evaluator harness flag
evaluate.R58_DESIGN_FIX for evaluator readouts (the patterns and target readouts take world constants only, so their
specs, prefixed T, carry no harness flag). One worker, launched with `nice -n 10` (clone_lab runs each job at nice 10),
one BLAS thread, chunks time-limited by Lab.run(deadline=), every per-seed record kept in diag/out/row230-decomp/records.

THE TWO FORMS AND THEIR GRIDS (row 101's levels).
  Current form (prefix b): RBQ with SIM_MAX in {.3, .6, 1.0, 1.4, 2.0} x DISC_G in {.02, .08, .32, 1.28}; reference
    b_s060_g0080 = RBQ itself (SIM_MAX .6, DISC_G .08).
  Rival form (prefix r): RBQ + R231 1, R231_C0 0, with SIM_MAX in the same five levels x R231_G in {.02, .08, .32,
    1.28}; reference r_s060_g0080 (R231_G .08). DISC_G stays .08 and is unread under R231 (only the base increments
    read it).
  20 points per form, 40 in all.

READOUTS.
  B5R (custom, N 400, seeds 0-5): the known-answer battery's component procedure (clone_lab.readout_ka's: one warm world
    to the shared start, each arm on a branch, summarised by known_answers.summarise_battery) on two designs only:
    B5_A0 (as registered) and B5_TR (part (a)). Per design: g (known_answers.contrast's rule: interleaved minus blocked
    on `immediate`, over the pooled SD, per seed), and per arm immediate and practice accuracy, overall and in the
    prior terciles t1 and t3.
  ILR (custom, N 1500, config C2 as main_reads_103_104.main_readout sets it): patterns.main run until il_interleaving
    returns on day 300, then IL1R on its own branch of the same world, then stopped. Every other harness function main
    calls on days 0-300 (kp_term_end, p3_far_transfer, kp_before, w1_belonging_intervention, at5_mindset,
    p4_assistance, z1_ai_arms, z1_gptbase, z1_src, n2_board, ld_practice, le_transfer, tf_tg, parallel_rel,
    occ_retest) is replaced by a stub returning {} (mode "stub"), to save time. Floor F2 checks that this leaves IL1's
    numbers bit-identical; if it fails, every ILR job runs in mode "stop" (no stubs, stopped after IL1R; IL1 is then
    exact by construction). Read: IL1_d1, IL1_d30, IL1R_d1, IL1R_d30 and each arm's 1- and 30-day means (row 227's
    il_arms rule), IL1_prac_blocked, IL1_prac_interleaved.
    Grid seeds 0-1 at every point of both forms; seeds 2-3 added at every point that any configuration below selects
    (CONFIRMATION) and at both references.
  KA (clone_lab Readout.ka(): diag/known_answers.SPECS after SOURCE AMENDMENT 3, so B5 is B5_TR; N 400, seeds 0-5)
    and TARGETS (Readout.targets(1500), the 33 C2 targets, seeds 0-3), on four worlds: each form's reference and each
    form's ALL-PARTS point (the point minimising Gamma below for the configuration {a, b, c} on the current form and
    {a, b, c, 2} on the rival form). If a form's all-parts point is its reference, that form has one world.

THE GAP, IN z UNITS (row 101's z: known_answers.unc's z_from_published, (g - size) / sqrt(spread^2 + widening^2 +
se^2), with tau^2 added under (c)). For a configuration S, a subset of the parts {a, b, c, 2}:
  - form: rival if 2 is in S, else current; its 20 grid points P.
  - zB5(P) = (gbar - 1.21) / sqrt(.45^2 + .15^2 + tau_S^2 + se_g^2), gbar and se_g over the six seeds, on B5_TR if a is
    in S else B5_A0;
  - zIL(P) = (Ibar - m) / sqrt(s^2 + [sealed]^2 + tau_S^2 + se_I^2), Ibar and se_I over the IL seeds of IL1_d1, with
    (m, s) = (1.21, .45) if b is in S, else (.42, .179);
  - tau_S = .4796 if c is in S, else 0.
  GAP: Gamma(S) = min over P of max(|zB5(P)|, |zIL(P)|), the smallest z at which one setting of the form's dials meets
  both; its argmin is S's SELECTED POINT. Beside it, untuned: Gamma_ref(S) = max(|zB5|, |zIL|) at the form's reference.
  Grid values use IL seeds 0-1; Gamma(S) is then re-read at the selected point with IL seeds 0-3 (CONFIRMED if it moves
  by less than .25; otherwise both are reported and the 4-seed value stands).
  DECOMPOSITION: the four parts' Shapley values over all 16 subsets, phi_i = sum over S without i of |S|! (3 - |S|)! / 4!
  x (Gamma(S) - Gamma(S + i)), so phi_a + phi_b + phi_c + phi_2 = Gamma(none) - Gamma(all): each part's share of the
  closing with interactions shared out. Beside them: each part ALONE (Gamma(none) - Gamma({i})) and TOGETHER
  (Gamma(none) - Gamma(all)), and the same for the three source parts {a, b, c} together. A second decomposition with
  (b') in (b)'s place: zIL reads IL1R_d1 against ([sealed], [sealed], widening [sealed]) when b' is in S, IL1_d1 against ([sealed], [sealed],
  .25) otherwise. Both decompositions also for Gamma_ref.
  Intervals: a seed bootstrap (4000 draws, numpy default_rng(230); the six B5R seeds and the two grid IL seeds resampled
  independently, the minimum re-taken in every draw) for Gamma(S), each phi_i and each alone/together closure, from the
  grid seeds. The point values reported are the grid's; the confirmation is reported beside.

VERDICT STRINGS (PLAYBOOK 12.0: each settles with its evidence or names its next action; thresholds report, they do not
discard).
  TOGETHER (configuration {a, b, c, 2}; and, beside it, {a, b, c} on the current form):
    "B5 AND IL1 MET AT ONE SETTING" if Gamma <= 1. Next: the main session applies the source parts (APPLY note) and
      row 31 carries the selected point's dials as that world's centre.
    "GAP NARROWED, NOT CLOSED" if Gamma < Gamma(none) - .25 and Gamma > 1. Next: a fix-queue row naming the residual
      (which of zB5, zIL binds at the selected point, and its sign).
    "GAP NOT NARROWED" otherwise. Next: a fix-queue row for the form question, with the arm readings.
  PER PART (Shapley value phi_i, z units): "MAIN PART" for the largest positive phi; "CONTRIBUTES" if phi >= .10;
    "NO MATERIAL PART" if |phi| < .10; "WIDENS THE GAP" if phi <= -.10. The .10 is a judgement (a tenth of a z), a
    reporting line only. Each part's next action is fixed: (a) known_answers SOURCE AMENDMENT 3 (done here, dated);
    (b) and (b') the main session and David (targets.yaml band / patterns.py harness: APPLY note); (c) a claims.yaml
    known-answer widening for B5 and a band widening for IL1 (David: proposal in the APPLY note); (2) row 31's
    ensemble carries the rival as a world with the weight below.
  Row 230's state is the TOGETHER label with the four labels; row 231's is the rival's floor label and fit (below).

THE RIVAL'S EXPRESSIBILITY FLOOR (PLAYBOOK 12.2 step 2a; read before any fit is read against the rival). Its literature
reports: interleaving with spacing equal beats blocked through choosing (Taylor & Rohrer 2010; Kang & Pashler 2012,
d > .78); interleaving helps more at higher prior knowledge (Rau et al. 2010: blocked better at low prior knowledge;
no d printed, direction only); and, row 231's own signature, interleaving raises the interleaved arm's test accuracy.
  X1 IS NOT THE BASE: B5R digest at r_s060_g0080 differs from b_s060_g0080's on every seed 0-5.
  X2 ITS EFFECT: B5_TR g at r_s060_g0080 > 0 at 3 seed SE.
  X3 THROUGH CHOICE: at SIM_MAX 0 (plant r_s000) B5_TR g is within 3 seed SE of 0.
  X4 PRIOR KNOWLEDGE: at r_s060_g0080, B5_TR's g in t3 minus g in t1 > 0 at 3 paired seed SE.
  X5 THE INTERLEAVED ARM RISES: B5_TR's interleaved immediate accuracy at r_s060_g1280 minus r_s060_g0020 > 0 at 3
     paired SE, and the blocked arm's change within 3 paired SE of 0.
  All five: "RIVAL EXPRESSIBLE"; else "RIVAL NOT YET EXPRESSIBLE: <the failing checks>" (its fit is reported and not
  read against it; next: a switch-fix row). X4 and X5 are read on the current form too (b_s060_g0080; DISC_G .02 to
  1.28), reported beside: whether the current form already shows the rival's signatures is itself a result.

EACH FORM'S FIT, WEIGHT-READY FOR ROW 31 (no choice is made between them). On each of the four worlds:
  F_KA  sum of z^2 over the sized known answers B1, B2, B3, B4, B5 (B5_TR), B6_novice, B6_reversal (clone_lab.ka_table
        with PUBLISHED), and the sign verdicts of B1-B8 (B9 NOT EXPRESSIBLE) beside; and F_KA_tau with tau added to B5.
  F_IL  zIL^2 for IL1_d1 under A0 (Rohrer 2015) and under (b)+(c) (Taylor & Rohrer with tau), and for IL1R_d1 under
        (b')+(c); from ILR seeds 0-3.
  F_T   sum over the 33 targets of I_k^2, I_k = |m_k - centre_k| / sqrt(se_k^2 + (hw_k/2)^2 + (.25 hw_k)^2) (run 4's
        implausibility with the simulator's seed SE in the emulator's variance and DISC .25; bands from the clone's
        fit-config.json), with max I_k and the count above 3; and side effects against b_s060_g0080 (clone_lab
        side_effects: every key moved beyond one seed SD, toward or away from its band).
  LOG-WEIGHT  l = -(F_KA + F_IL + F_T) / 2 under two scorings: A0 (B5_TR, IL1_d1 against Rohrer 2015, no tau) and
        ALL-SOURCE (B5_TR and IL1_d1 against Taylor & Rohrer, tau on both). Reported per world with its parts; the
        difference between the forms at their reference and at their all-parts point is reported; nothing is chosen.
  Each form's state: "CARRIED AS A WORLD: OPEN: NEEDS A JOINT FIT (row 31)" with its log-weights (for the rival only if
  RIVAL EXPRESSIBLE; otherwise "RIVAL NOT YET EXPRESSIBLE" as above).

IL1's DELAY CLAUSE (row 231 (b); a reading under each form at its reference, ILR seeds 0-3). Per harness (IL1 and IL1R):
d30 - d1 with its paired seed SE, each arm's 1-to-30-day loss, and z against Rohrer 2015's printed difference +.37 (SE
.257). Labels per harness and form: "ADVANTAGE SHRINKS" if d30 - d1 < 0 at 3 SE; "ADVANTAGE GROWS" if > 0 at 3 SE;
"NO CLEAR CHANGE" otherwise. Row 231 (b)'s rule: if IL1R (the design that carries the source's spacing) also reads
ADVANTAGE SHRINKS on the current form, "G9 FORM QUESTION OPENS" (next: a new fix-queue row on the labile memory
level's forgetting of interleaved gains); otherwise "CLAUSE READ ON ITS OWN DESIGN: <label>", disclosed against the
source's non-significant +.37 (no G9 question opens).

FLOOR (nothing below is read unless F0, F1 and F4 pass; else "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0 Null: edit/ with every flag off (spec base = {}) equals head/ bit for bit on B5R, ILR (mode stub) and KA, seed 0.
  F1 Reproduction: B5R's B5_A0 summary on spec RB101 (row 101's BASE: row101_disc_fit.BASE_SET with R58_DESIGN_FIX)
     equals row 101's kept KA records' B5 summary (diag/out/row101-discfit/records/ka-n400/edit/BASE), every key,
     seeds 0 and 1. This shows B5R is the battery's B5 and that H2's flags off change nothing.
  F2 Stub: on Tb_s060_g0080 and Tr_s060_g0080, seed 0, ILR in mode stub equals ILR in mode full (patterns.main run to
     its end, il_rohrer called after il_interleaving on its own branch) on IL1_d1, IL1_d30, IL1R_d1, IL1R_d30 exactly.
     Pass: mode stub for every ILR job; fail: mode stop (pre-registered fallback, not a floor failure).
  F3 Through discrimination: plant b_s000 (SIM_MAX 0 on RBQ): both designs' g within 3 seed SE of 0 (reported; a design
     failing it is disclosed, as row 227's V1 and V4 were).
  F4 Scoring plant (no simulation): for each form, a configuration whose sources are set to the model's own reference
     values (m_B5 := gbar, m_IL := Ibar at the reference, any spreads) gives Gamma_ref = 0 to 1e-12, and the Shapley
     values sum to Gamma(none) - Gamma(all) to 1e-9 for both decompositions.
  F5 R231 and HARNESS_IL1R take: R231 1 is asserted in every rival job; IL1R_d1 differs from IL1_d1 on every ILR record.

    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row230_il_b5_decomp.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row230_il_b5_decomp.py go [hours]   # floor, grids, worlds; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row230_il_b5_decomp.py report                  # out/row230-decomp/report.json
"""
from __future__ import annotations

import contextlib
import itertools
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
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row230-decomp"
OUT = HERE / "out" / "row230-decomp"
KEEP = OUT / "records"
R101_KEEP = HERE / "out" / "row101-discfit" / "records"
PYPATH = [str(HERE), str(WM / "lab")]
STACK = ["h3_plumbing.patch", "g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch",
         "vbc_55.patch", "h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch",
         "h1_row50_splits.patch", "h1_row102_g9_mapping.patch", "h2_quit_curve.patch",
         "h2_quit_curve_evaluator_after_h1.patch"]  # row108_advice.STACK
DF = {"evaluate.R58_DESIGN_FIX": True}
RBQ_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "QUIT_CURVE": 2}
R101_BASE_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}  # row101_disc_fit.BASE_SET
SIM_L = [0.3, 0.6, 1.0, 1.4, 2.0]
G_L = [0.02, 0.08, 0.32, 1.28]
B5_SEEDS = [0, 1, 2, 3, 4, 5]
IL_GRID_SEEDS = [0, 1]
IL_SEEDS = [0, 1, 2, 3]
TGT_SEEDS = [0, 1, 2, 3]
TAU = 0.23 ** 0.5
B5_SRC = (1.21, 0.45, 0.15)          # PUBLISHED["B5"]
IL_TR = (1.21, 0.45, 0.25)           # part (b): Taylor & Rohrer 2010, widening .25 (judgement)
IL_RDS = (0.42, 0.179, 0.25)         # A0 and (b'): Rohrer, Dedrick & Stershic 2015, widening .25 (judgement)
PARTS = ["a", "b", "c", "2"]
DISC_T = 0.25                         # run 4's DISC
STUBS = ("kp_term_end", "p3_far_transfer", "kp_before", "w1_belonging_intervention", "at5_mindset", "p4_assistance",
         "z1_ai_arms", "z1_gptbase", "z1_src", "n2_board", "ld_practice", "le_transfer", "tf_tg", "parallel_rel",
         "occ_retest")


def pname(form, s, g):
    return f"{form}_s{int(round(s * 100)):03d}_g{int(round(g * 1000)):04d}"


def pset(form, s, g):
    if form == "b":
        return {**RBQ_SET, "SIM_MAX": float(s), "DISC_G": float(g)}
    return {**RBQ_SET, "SIM_MAX": float(s), "R231": 1, "R231_G": float(g), "R231_C0": 0.0}


GRID = {f: [(s, g) for s in SIM_L for g in G_L] for f in ("b", "r")}
REF = {"b": pname("b", 0.6, 0.08), "r": pname("r", 0.6, 0.08)}


# ------------------------------------------------------------------------------------------------ clone edits
_W_ATT_OLD = """    p_l = np.where(has_l, w.sim[kl] / (1 + np.exp(w.discrim[idx, kl])), 0.0)
    p_r = np.where(has_r, w.sim[k_c] / (1 + np.exp(w.discrim[idx, k_c])), 0.0)
    confused = w.rng.random(n) < 1 - (1 - p_l) * (1 - p_r)
    p = np.where(confused, RSP.floor(mc), p)
    inc = DISC_G * (1 + DISC_ERR * confused)
    if learn and not GUESS_NO_RETRIEVAL:  # with the switch the increments wait until gaming etc. are known (below)
        np.add.at(w.discrim, (idx[has_l], kl[has_l]), inc[has_l])
        np.add.at(w.discrim, (idx[has_r], k_c[has_r]), inc[has_r])
"""
_W_ATT_NEW = """    if R231:  # row 231 rival: choosing is the item's own component's choice, learned (diag/row230_il_b5_decomp.py)
        ch_c = 1 / (1 + np.exp(w.r231_choice[idx, k_c] - R231_C0))
        p_l = np.where(has_l, w.sim[kl] * ch_c, 0.0)
        p_r = np.where(has_r, w.sim[k_c] * ch_c, 0.0)
    else:
        p_l = np.where(has_l, w.sim[kl] / (1 + np.exp(w.discrim[idx, kl])), 0.0)
        p_r = np.where(has_r, w.sim[k_c] / (1 + np.exp(w.discrim[idx, k_c])), 0.0)
    confused = w.rng.random(n) < 1 - (1 - p_l) * (1 - p_r)
    p = np.where(confused, RSP.floor(mc), p)
    inc = DISC_G * (1 + DISC_ERR * confused)
    if R231:  # learned only from a correct choice, by the known state before the attempt (no gain from a confusion)
        inc = np.where(confused, 0.0, R231_G * kn)
    if learn and not GUESS_NO_RETRIEVAL:  # with the switch the increments wait until gaming etc. are known (below)
        if R231:
            ch_i = has_l | has_r
            np.add.at(w.r231_choice, (idx[ch_i], k_c[ch_i]), inc[ch_i])
        else:
            np.add.at(w.discrim, (idx[has_l], kl[has_l]), inc[has_l])
            np.add.at(w.discrim, (idx[has_r], k_c[has_r]), inc[has_r])
"""
_W_GNR_OLD = """        if learn:
            dl, dr = has_l & ~guess, has_r & ~guess
            np.add.at(w.discrim, (idx[dl], kl[dl]), inc[dl])
            np.add.at(w.discrim, (idx[dr], k_c[dr]), inc[dr])
"""
_W_GNR_NEW = """        if learn and R231:  # row 231: one increment to the item's own component's choice
            dc = (has_l | has_r) & ~guess
            np.add.at(w.r231_choice, (idx[dc], k_c[dc]), inc[dc])
        elif learn:
            dl, dr = has_l & ~guess, has_r & ~guess
            np.add.at(w.discrim, (idx[dl], kl[dl]), inc[dl])
            np.add.at(w.discrim, (idx[dr], k_c[dr]), inc[dr])
"""


def _sel_edit(prefix):
    """test_score's selection (world.py) or its evaluator copy (workarounds._score; W. prefix)."""
    P = prefix
    pl = "p_l = np.where((pos > 0) & in_pool[kl], w.sim[kl] / (1 + np.exp(np.take_along_axis(w.discrim, kl, 1))), 0.0)\n"
    pr1 = f"p_r = np.where((pos < {P}PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)],\n"
    pr2 = "w.sim[k] / (1 + np.exp(np.take_along_axis(w.discrim, k, 1))), 0.0)\n"
    old = " " * 8 + pl + " " * 8 + pr1 + " " * 23 + pr2
    new = (f"        if {P}R231:  # row 231 rival (diag/row230_il_b5_decomp.py): the item's own component's learned choice\n"
           f"            ch_k = 1 / (1 + np.exp(np.take_along_axis(w.r231_choice, k, 1) - {P}R231_C0))\n"
           f"            p_l = np.where((pos > 0) & in_pool[kl], w.sim[kl] * ch_k, 0.0)\n"
           f"            p_r = np.where((pos < {P}PER_DOMAIN - 1) & in_pool[np.minimum(k + 1, K)], w.sim[k] * ch_k, 0.0)\n"
           f"        else:\n" + " " * 12 + pl + " " * 12 + pr1 + " " * 27 + pr2)
    return old, new


_IL1R_FUNC = '''IL1R_SESSIONS, IL1R_GAP = 6, 5  # row 230 (b'): weekly sessions (5 school days = 7 calendar days)


def il_rohrer(w):
    """Row 230 (b') and row 231 (b), report-only (HARNESS_IL1R; diag/row230_il_b5_decomp.py): IL1's components, arms
    and dose on Rohrer, Dedrick & Stershic 2015's classroom schedule. Lessons on every component first; six weekly
    sessions: the interleaved arm does one uncued attempt of every component per session (shuffled), the blocked arm a
    component's six cued attempts in one session (component q in session q); a mixed, uncued review for both arms a week
    after the last session; tests 1 and 30 days after the review. Interleaving carries spacing here, as in the source.
    Own branch: the main stream is untouched."""
    b = W.branch(w)
    a = arms(b, 6112)  # True: interleaved (IL1's assignment)
    rng = np.random.default_rng(6118)
    sets = [(W.CHESS, [W.comp(W.CHESS, q) for q in range(4)]), (W.TYPING, [W.comp(W.TYPING, q) for q in range(4)])]
    every = np.arange(W.N_LEARNERS)
    il, bl = np.flatnonzero(a), np.flatnonzero(~a)
    for d, ks in sets:
        for k in ks:
            W.case_lesson(b, every, k, "tell")
    day0 = b.day
    prac = {True: [], False: []}

    def go(who, d, k, cued):
        return W.attempt(b, who, d, np.full(len(who), k), np.full(len(who), -1), help_ok=False,
                         cued=np.full(len(who), cued), fmt="cr", sel_hi=3, log=False)
    for s in range(IL1R_SESSIONS + 1):
        if s:
            b.day = day0 + IL1R_GAP * s
            W.decay_to(b, W.calendar(b.day))
        for d, ks in sets:
            if s == IL1R_SESSIONS:  # the review: both arms, one uncued attempt per component
                for k in rng.permutation(ks):
                    go(every, d, k, False)
                continue
            for k in rng.permutation(ks):
                prac[True].append(go(il, d, k, False).mean())
            if s < len(ks):
                for _ in range(6):
                    prac[False].append(go(bl, d, ks[s], True).mean())
    out = {"IL1R_prac_blocked": float(np.mean(prac[False])), "IL1R_prac_interleaved": float(np.mean(prac[True]))}
    cal = W.calendar(b.day)
    for lag in (1, 30):
        c = W.branch(b)
        W.decay_to(c, cal + lag)
        s_ = np.mean([W.test_score(c, d, comps=ks, n_items=40, form=6116 + j) for j, (d, ks) in enumerate(sets)], 0)
        out[f"IL1R_d{lag}"] = float((s_[a].mean() - s_[~a].mean()) / s_.std(ddof=1))
        out[f"IL1R_interleaved_{lag}"], out[f"IL1R_blocked_{lag}"] = float(s_[a].mean()), float(s_[~a].mean())
    out["IL1R_d30_minus_d1"] = out["IL1R_d30"] - out["IL1R_d1"]
    return out


'''


def edits():
    wo, wn = _sel_edit("")
    ao, an = _sel_edit("W.")
    return [
        ("world.py", "SIM_MAX, DISC_G, DISC_ERR = 0.6, 0.08, 2.0\n",
         "SIM_MAX, DISC_G, DISC_ERR = 0.6, 0.08, 2.0\n"
         "# Row 231's rival form, 'learned choice' (default off; diag/row230_il_b5_decomp.py): the choice of an uncued item's\n"
         "# component is that component's own learned skill, gained only on a correct choice, by the known state.\n"
         "R231, R231_G, R231_C0 = 0, 0.08, 0.0\n"),
        ("world.py", "    w.discrim = np.zeros((n, K))  # pair (k, k + 1) within a domain, stored at k\n",
         "    w.discrim = np.zeros((n, K))  # pair (k, k + 1) within a domain, stored at k\n"
         "    w.r231_choice = np.zeros((n, K))  # row 231: each component's learned choice (read only under R231)\n"),
        ("world.py", "    w.discrim[:] = 0\n", "    w.discrim[:] = 0\n    w.r231_choice[:] = 0\n"),
        ("world.py", _W_ATT_OLD, _W_ATT_NEW),
        ("world.py", _W_GNR_OLD, _W_GNR_NEW),
        ("world.py", wo, wn),
        ("evaluator/workarounds.py", ao, an),
        ("patterns.py", "HARNESS_IL3Q = 0\n",
         "HARNESS_IL3Q = 0\n# Row 230 (b'): IL1's components on Rohrer, Dedrick & Stershic 2015's schedule (il_rohrer; report-only)\n"
         "HARNESS_IL1R = 0\n"),
        ("patterns.py", "# ---- v6b patterns ----\n", _IL1R_FUNC + "# ---- v6b patterns ----\n"),
        ("patterns.py", "            r.update(il_interleaving(w))\n",
         "            r.update(il_interleaving(w))\n            if HARNESS_IL1R:\n                r.update(il_rohrer(w))\n"),
    ]


# ------------------------------------------------------------------------------------------------ readouts (job side)
_RD = {}


def rd_b5():
    if "b5" not in _RD:
        sys.path.insert(0, str(WM / "lab"))
        from clone_lab import known_answers_module
        sys.path.remove(str(WM / "lab"))
        KA = known_answers_module()
        _RD["b5"] = Readout.custom("row230_il_b5_decomp:b5_readout", {"n": 400, "specs": {"A0": KA.B5_A0, "TR": KA.SPECS["B5"]}},
                                   name="b5r-n400")
    return _RD["b5"]


def rd_il(mode):
    return Readout.custom("row230_il_b5_decomp:il_readout", {"n": 1500, "mode": mode}, name=f"ilr-{mode}-c2-n1500")


def b5_readout(root, spec, seed, params):
    """readout_ka's component procedure on B5_A0 and B5_TR only (the battery's warm world, each arm on a branch)."""
    import clone_lab as CL
    KA = CL.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL._assert_tree(root)
    levers = C.load_levers()
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plans = {k: C.compile_design(v, levers) for k, v in params["specs"].items()}
    assert all(p["engine"] == "component" for p in plans.values())
    assert not any(p["population_settings"].get("below_factor") or p["population_settings"].get("above_factor")
                   for p in plans.values()), "population settings would be ignored (row 232)"
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    res = {}
    for key, plan in plans.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res[key] = {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}
    CL._assert_tree(root)
    raw = {"masks": masks, "res": res}
    took = {k: getattr(W, k) for k in spec.get("set", {})}
    return {"stats": {"summary": KA.summarise_battery(raw), "took": took}, "digest": CL.digest(raw)}


class _StopIL(Exception):
    pass


def il_readout(root, spec, seed, params):
    """patterns.main at C2 up to il_interleaving on day 300 (mode stub: the other harnesses stubbed; stop: none stubbed;
    full: main run to its end), then il_rohrer on its own branch of the same world. IL1's arms as row 227's il_arms."""
    import numpy as np
    import clone_lab as CL
    assert set(spec) <= {"set"}, "world-side only"
    mode = params["mode"]
    assert mode in ("stub", "stop", "full"), mode
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"row230-{os.getpid()}-s{seed}"
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    cap = {"in": False, "y": []}
    o_ts, o_il = W.test_score, P.il_interleaving
    got = {}

    def test_score(*a, **kw):
        r = o_ts(*a, **kw)
        if cap["in"] and kw.get("form") in (6114, 6115):
            cap["y"].append(np.asarray(r[0], float).mean(1))
        return r

    def il(w):
        cap["in"] = True
        try:
            r = o_il(w)
        finally:
            cap["in"] = False
        got.update(r)
        if hasattr(P, "il_rohrer"):  # head/ has no IL1R (F0 compares IL1's part)
            got.update(P.il_rohrer(w))
        if mode != "full":
            raise _StopIL
        return r
    W.test_score, P.il_interleaving = test_score, il
    if mode == "stub":
        for name in STUBS:
            if hasattr(P, name):
                setattr(P, name, lambda *a, **kw: {})
    sys.argv = ["patterns.py", "--seed", str(seed)]
    try:
        with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
            P.main()
    except _StopIL:
        pass
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    CL._assert_tree(root)
    y = cap["y"]
    assert len(y) == 4, len(y)
    a = P.arms(None, 6112)
    out = {}
    for lag, (y0, y1) in ((1, y[0:2]), (30, y[2:4])):
        s = (y0 + y1) / 2
        out[f"d{lag}"] = float((s[a].mean() - s[~a].mean()) / s.std(ddof=1))
        out[f"IL1_interleaved_{lag}"], out[f"IL1_blocked_{lag}"] = float(s[a].mean()), float(s[~a].mean())
    for k in ("IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved"):
        out[k] = float(got[k])
    for k, v in got.items():
        if k.startswith("IL1R_"):
            out[k] = float(v)
    out["R231"] = int(getattr(W, "R231", 0))
    il1 = {k: v for k, v in out.items() if not k.startswith("IL1R_") and k != "R231"}
    return {"stats": {**out, "digest_il1": CL.digest(il1)}, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def specs():
    out = {"RB101": {"set": dict(R101_BASE_SET), "harness": dict(DF)},
           "b_s000": {"set": {**RBQ_SET, "SIM_MAX": 0.0}, "harness": dict(DF)},
           "r_s000": {"set": pset("r", 0.0, 0.08), "harness": dict(DF)}}
    for f in ("b", "r"):
        for s_, g in GRID[f]:
            nm = pname(f, s_, g)
            out[nm] = {"set": pset(f, s_, g), "harness": dict(DF)}
            out["T" + nm] = {"set": pset(f, s_, g)}
    return out


def setup():
    L = lab()
    sha = L.freeze()
    for pf in STACK:
        L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    pre = SCR / "prestack"  # the stacked files before this study's edits: the patches are diffs against these
    for rel in ("world.py", "patterns.py", "evaluator/workarounds.py"):
        q = pre / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_bytes((L.dir / "edit" / layout.MODEL_REL / rel).read_bytes())
    L.apply_edits(edits(), label="row 230: R231 (world.py, workarounds._score) and HARNESS_IL1R (patterns.py); flags off")
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=1, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _mode(L):
    """F2's outcome decides the ILR mode for every later job (pre-registered fallback: stop)."""
    f2 = floor_f2(L)
    return "stub" if f2["pass"] else "stop"


def floor_f2(L):
    res = {}
    keys = ("IL1_d1", "IL1_d30", "IL1R_d1", "IL1R_d30")
    for sp in ("T" + REF["b"], "T" + REF["r"]):
        a = L.load(rd_il("stub"), "edit", sp, [0], strict=True)
        b = L.load(rd_il("full"), "edit", sp, [0], strict=True)
        assert a and b, f"F2 records missing for {sp}"
        res[sp] = {k: [a[0]["stats"][k], b[0]["stats"][k]] for k in keys}
        res[sp]["equal"] = all(a[0]["stats"][k] == b[0]["stats"][k] for k in keys)
    res["pass"] = all(v["equal"] for k, v in res.items() if k != "pass")
    return res


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    rb, rk = rd_b5(), Readout.ka()
    # floor
    jobs = [L.job(rb, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
    jobs += [L.job(rd_il("stub"), t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
    jobs += [L.job(rk, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
    jobs += [L.job(rb, "edit", "RB101", s, pythonpath=PYPATH) for s in (0, 1)]
    jobs += [L.job(rd_il(m), "edit", "T" + REF[f], 0, pythonpath=PYPATH) for f in ("b", "r") for m in ("stub", "full")]
    if not _run(L, jobs, deadline):
        return print("chunk ended (floor); run go again")
    mode = _mode(L)
    print("ILR mode:", mode, flush=True)
    # B5R on both grids and the plants
    jobs = [L.job(rb, "edit", sp, s, pythonpath=PYPATH) for sp in [REF["b"], REF["r"], "b_s000", "r_s000"]
            + [pname(f, s_, g) for f in ("b", "r") for s_, g in GRID[f]] for s in B5_SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended (B5R); run go again")
    # ILR: references at four seeds, then the grids at two
    jobs = [L.job(rd_il(mode), "edit", "T" + REF[f], s, pythonpath=PYPATH) for f in ("b", "r") for s in IL_SEEDS]
    jobs += [L.job(rd_il(mode), "edit", "T" + pname(f, s_, g), s, pythonpath=PYPATH)
             for f in ("b", "r") for s_, g in GRID[f] for s in IL_GRID_SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended (ILR grid); run go again")
    # confirmation at every selected point, then KA and targets on the four worlds
    sel = selections(L, mode)
    jobs = [L.job(rd_il(mode), "edit", "T" + pt, s, pythonpath=PYPATH) for pt in sorted(sel["confirm"]) for s in IL_SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended (confirmation); run go again")
    worlds = sel["worlds"]
    jobs = [L.job(rk, "edit", w_, s, pythonpath=PYPATH) for w_ in worlds for s in B5_SEEDS]
    jobs += [L.job(Readout.targets(1500), "edit", "T" + w_, s, pythonpath=PYPATH) for w_ in worlds for s in TGT_SEEDS]
    jobs += [L.job(rd_il(mode), "edit", "T" + w_, s, pythonpath=PYPATH) for w_ in worlds for s in IL_SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended (worlds); run go again")
    print("all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ the statistic
def _g(summ, arm_x="interleaved", arm_y="blocked", key="immediate", grp="all"):
    x, y = summ[arm_x][f"{key}|{grp}"], summ[arm_y][f"{key}|{grp}"]
    return (x[0] - y[0]) / math.sqrt((x[1] + y[1]) / 2)


def b5_data(L, form):
    import numpy as np
    out = {}
    for s_, g in GRID[form]:
        nm = pname(form, s_, g)
        recs = sorted(L.load(rd_b5(), "edit", nm, B5_SEEDS, strict=True), key=lambda r: r["seed"])
        assert len(recs) == len(B5_SEEDS), (nm, len(recs))
        out[nm] = {d: np.array([_g(r["stats"]["summary"][d]) for r in recs]) for d in ("A0", "TR")}
    return out


def il_data(L, form, mode, seeds=IL_GRID_SEEDS, points=None):
    import numpy as np
    out = {}
    for nm in points or [pname(form, s_, g) for s_, g in GRID[form]]:
        recs = sorted(L.load(rd_il(mode), "edit", "T" + nm, seeds, strict=True), key=lambda r: r["seed"])
        assert len(recs) == len(seeds), (nm, len(recs))
        out[nm] = {k: np.array([r["stats"][k] for r in recs]) for k in ("IL1_d1", "IL1R_d1", "IL1_d30", "IL1R_d30")}
    return out


def zval(x, src, tau):
    import numpy as np
    x = np.asarray(x, float)
    m, sp, wd = src
    se = float(x.std(ddof=1) / math.sqrt(len(x)))
    return (float(x.mean()) - m) / math.sqrt(sp * sp + wd * wd + tau * tau + se * se)


def config(S, variant):
    """What configuration S (a subset of PARTS) means: form, B5 design, IL statistic and source, tau."""
    form = "r" if "2" in S else "b"
    b5d = "TR" if "a" in S else "A0"
    if variant == "b":
        ilk, src = "IL1_d1", (IL_TR if "b" in S else IL_RDS)
    else:  # b': IL1's design re-specified (IL1R), the band kept on Rohrer 2015
        ilk, src = ("IL1R_d1" if "b" in S else "IL1_d1"), IL_RDS
    return form, b5d, ilk, src, (TAU if "c" in S else 0.0)


def gamma(S, variant, B5, IL, points=None, src_override=None):
    form, b5d, ilk, src, tau = config(S, variant)
    best = None
    for nm in points or list(IL[form]):
        b5src = B5_SRC if not src_override else src_override[0]
        isrc = src if not src_override else src_override[1]
        zb = zval(B5[form][nm][b5d], b5src, tau)
        zi = zval(IL[form][nm][ilk], isrc, tau)
        v = max(abs(zb), abs(zi))
        if best is None or v < best[0]:
            best = (v, nm, zb, zi)
    return {"gamma": best[0], "point": best[1], "zB5": best[2], "zIL": best[3]}


def subsets():
    return [frozenset(c) for r in range(5) for c in itertools.combinations(PARTS, r)]


def shapley(G):
    """G: {frozenset: Gamma}. phi_i = sum over S without i of |S|!(3-|S|)!/4! (G(S) - G(S+i))."""
    phi = {}
    for i in PARTS:
        v = 0.0
        for S in subsets():
            if i in S:
                continue
            wgt = math.factorial(len(S)) * math.factorial(3 - len(S)) / math.factorial(4)
            v += wgt * (G[S] - G[S | {i}])
        phi[i] = v
    return phi


def selections(L, mode):
    B5 = {f: b5_data(L, f) for f in ("b", "r")}
    IL = {f: il_data(L, f, mode) for f in ("b", "r")}
    confirm, chosen = set(), {}
    for variant in ("b", "b'"):
        for S in subsets():
            r = gamma(S, variant, B5, IL)
            confirm.add(r["point"])
            chosen[(variant, "".join(sorted(S)))] = r["point"]
    worlds = [REF["b"], REF["r"], chosen[("b", "abc")], chosen[("b", "2abc")]]
    worlds = list(dict.fromkeys(worlds))
    confirm -= {REF["b"], REF["r"]}
    return {"confirm": confirm, "chosen": chosen, "worlds": worlds}



def _sign3(v):
    import numpy as np
    v = np.asarray(v, float)
    m, se = float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
    return {"mean": m, "se": se, "sign3": "+" if m > 3 * se else ("-" if m < -3 * se else "0")}


def _bootstrap(B5, ILg, draws=4000):
    """Seed bootstrap of Gamma(S), the Shapley values and the alone/together closures (grid seeds)."""
    import numpy as np
    rng = np.random.default_rng(230)
    nb = len(B5_SEEDS)
    ni = len(IL_GRID_SEEDS)
    res = {v: {"G": {S: [] for S in subsets()}, "phi": {i: [] for i in PARTS}, "alone": {i: [] for i in PARTS},
               "together": [], "source": []} for v in ("b", "b'")}
    for _ in range(draws):
        ib, ii = rng.integers(0, nb, nb), rng.integers(0, ni, ni)
        B = {f: {nm: {d: x[ib] for d, x in v.items()} for nm, v in B5[f].items()} for f in B5}
        I = {f: {nm: {k: x[ii] for k, x in v.items()} for nm, v in ILg[f].items()} for f in ILg}
        for var in ("b", "b'"):
            G = {S: gamma(S, var, B, I)["gamma"] for S in subsets()}
            for S in subsets():
                res[var]["G"][S].append(G[S])
            for i, x in shapley(G).items():
                res[var]["phi"][i].append(x)
            e = frozenset()
            for i in PARTS:
                res[var]["alone"][i].append(G[e] - G[frozenset([i])])
            res[var]["together"].append(G[e] - G[frozenset(PARTS)])
            res[var]["source"].append(G[e] - G[frozenset("abc")])
    pc = lambda x: [float(t) for t in np.percentile(np.asarray(x, float), [2.5, 97.5])]
    return {v: {"G": {"".join(sorted(S)) or "none": pc(x) for S, x in r["G"].items()},
                "phi": {i: pc(x) for i, x in r["phi"].items()}, "alone": {i: pc(x) for i, x in r["alone"].items()},
                "together": pc(r["together"]), "source": pc(r["source"])} for v, r in res.items()}


def _label_part(phi, largest):
    if phi <= -0.10:
        return "WIDENS THE GAP"
    if abs(phi) < 0.10:
        return "NO MATERIAL PART"
    return "MAIN PART" if largest else "CONTRIBUTES"


NEXT = {"a": "known_answers SOURCE AMENDMENT 3 (done, dated 18 Nov)",
        "b": "main session and David: re-source targets.yaml IL1_d1's band to Taylor & Rohrer 2010 (APPLY note)",
        "b'": "main session and David: diag/r230_il1_rohrer_design.patch (HARNESS_IL1R) and a band for IL1R (APPLY note)",
        "c": "David: tau .48 into claims.yaml's B5 known-answer widening and IL1's band (APPLY note)",
        "2": "row 31's ensemble carries R231 as a world with the log-weights below"}


def _together_label(G0, G1):
    if G1 <= 1:
        return "B5 AND IL1 MET AT ONE SETTING"
    if G1 < G0 - 0.25:
        return "GAP NARROWED, NOT CLOSED"
    return "GAP NOT NARROWED"


def report():
    import numpy as np
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.remove(str(WM / "lab"))
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS; a reading and a decomposition, not a fit",
           "commit": L.meta["commit"], "stack": STACK}
    rb, rk = rd_b5(), Readout.ka()
    # ---------------- floor
    F = {}
    h, e = L.load(rb, "head", "base", [0], strict=True), L.load(rb, "edit", "base", [0], strict=True)
    hi, ei = L.load(rd_il("stub"), "head", "base", [0], strict=True), L.load(rd_il("stub"), "edit", "base", [0], strict=True)
    hk, ek = L.load(rk, "head", "base", [0], strict=True), L.load(rk, "edit", "base", [0], strict=True)
    F["F0_null"] = {"B5R": h[0]["digest"] == e[0]["digest"], "ILR_il1_part": hi[0]["stats"]["digest_il1"] == ei[0]["stats"]["digest_il1"],
                    "KA": hk[0]["digest"] == ek[0]["digest"]}
    f1 = []
    for r in sorted(L.load(rb, "edit", "RB101", [0, 1], strict=True), key=lambda r: r["seed"]):
        kept = json.loads((R101_KEEP / "ka-n400" / "edit" / "BASE" / f"seed{r['seed']}.json").read_text())
        f1.append(r["stats"]["summary"]["A0"] == kept["stats"]["summary"]["B5"])
    F["F1_reproduction"] = f1
    F["F2_stub"] = floor_f2(L)
    mode = "stub" if F["F2_stub"]["pass"] else "stop"
    F3 = {}
    for sp in ("b_s000", "r_s000"):
        recs = L.load(rb, "edit", sp, B5_SEEDS, strict=True)
        F3[sp] = {d: {**_sign3([_g(r["stats"]["summary"][d]) for r in recs])} for d in ("A0", "TR")}
        for d in F3[sp]:
            F3[sp][d]["within_3se_of_0"] = F3[sp][d]["sign3"] == "0"
    F["F3_plant"] = F3
    B5 = {f: b5_data(L, f) for f in ("b", "r")}
    ILg = {f: il_data(L, f, mode) for f in ("b", "r")}
    # F4: scoring plant
    f4 = {}
    for f in ("b", "r"):
        ref = REF[f]
        so = ((float(B5[f][ref]["A0"].mean()), _SB.lit("model/diag/row230_il_b5_decomp.py@831-1"), _SB.lit("model/diag/row230_il_b5_decomp.py@831-2")), (float(ILg[f][ref]["IL1_d1"].mean()), _SB.lit("model/diag/row230_il_b5_decomp.py@831-3"), _SB.lit("model/diag/row230_il_b5_decomp.py@831-4")))
        g0 = gamma(frozenset("2") if f == "r" else frozenset(), "b", B5, ILg, points=[ref], src_override=so)["gamma"]
        f4[f] = {"gamma_ref_at_own_values": g0, "pass": abs(g0) < 1e-12}
    for var in ("b", "b'"):
        G = {S: gamma(S, var, B5, ILg)["gamma"] for S in subsets()}
        ph = shapley(G)
        f4[f"shapley_sum_{var}"] = abs(sum(ph.values()) - (G[frozenset()] - G[frozenset(PARTS)])) < 1e-9
    F["F4_scoring_plant"] = f4
    il_all = [r for f in ("b", "r") for nm in ILg[f] for r in L.load(rd_il(mode), "edit", "T" + nm, IL_GRID_SEEDS, strict=True)]
    F["F5_takes"] = {"R231_in_rival_ILR": all(r["stats"]["R231"] == 1 for r in il_all if r["spec_name"].startswith("Tr_")),
                     "R231_in_rival_B5R": all(L.load(rb, "edit", nm, [0], strict=True)[0]["stats"]["took"].get("R231") == 1
                                              for nm in B5["r"]),
                     "IL1R_differs": all(r["stats"]["IL1R_d1"] != r["stats"]["IL1_d1"] for r in il_all)}
    floor_ok = all(F["F0_null"].values()) and all(f1) and f4["b"]["pass"] and f4["r"]["pass"] and \
        f4["shapley_sum_b"] and f4["shapley_sum_b'"]
    F["verdict"] = "FLOOR PASS" if floor_ok else "FLOOR FAIL: NOT READ"
    F["ILR_mode"] = mode
    out["floor"] = F
    # ---------------- the decomposition
    sel = selections(L, mode)
    conf_pts = sorted(sel["confirm"] | {REF["b"], REF["r"]})
    IL4 = {f: il_data(L, f, mode, IL_SEEDS, [p for p in conf_pts if p.startswith(f + "_")]) for f in ("b", "r")}
    dec = {}
    for var in ("b", "b'"):
        G, Gr, rows = {}, {}, {}
        for S in subsets():
            r = gamma(S, var, B5, ILg)
            form = config(S, var)[0]
            rr = gamma(S, var, B5, ILg, points=[REF[form]])
            c4 = gamma(S, var, B5, IL4, points=[r["point"]])
            G[S], Gr[S] = r["gamma"], rr["gamma"]
            rows["".join(sorted(S)) or "none"] = {"gamma": r["gamma"], "point": r["point"], "zB5": r["zB5"], "zIL": r["zIL"],
                                                  "binds": "B5" if abs(r["zB5"]) >= abs(r["zIL"]) else "IL",
                                                  "gamma_ref": rr["gamma"], "zB5_ref": rr["zB5"], "zIL_ref": rr["zIL"],
                                                  "gamma_4seed": c4["gamma"], "confirmed": abs(c4["gamma"] - r["gamma"]) < 0.25}
        ph, phr = shapley(G), shapley(Gr)
        e, A = frozenset(), frozenset(PARTS)
        big = max(PARTS, key=lambda i: ph[i])
        dec[var] = {"configs": rows, "phi": ph, "phi_ref": phr,
                    "alone": {i: G[e] - G[frozenset([i])] for i in PARTS},
                    "alone_ref": {i: Gr[e] - Gr[frozenset([i])] for i in PARTS},
                    "together": G[e] - G[A], "together_ref": Gr[e] - Gr[A],
                    "source_together": G[e] - G[frozenset("abc")], "source_together_ref": Gr[e] - Gr[frozenset("abc")],
                    "labels": {i: {"label": _label_part(ph[i], i == big and ph[i] >= 0.10),
                                   "next": NEXT["b'" if (i == "b" and var == "b'") else i]} for i in PARTS},
                    "together_label": _together_label(G[e], G[A]),
                    "source_label": _together_label(G[e], G[frozenset("abc")])}
    boot = _bootstrap(B5, ILg)
    for var in dec:
        dec[var]["bootstrap_95"] = boot[var]
    out["decomposition"] = dec
    out["selected"] = {f"{k[0]}|{k[1] or 'none'}": v for k, v in sel["chosen"].items()}
    out["worlds"] = sel["worlds"]
    # ---------------- the rival's expressibility floor, and the same readings on the current form
    def rec(nm):
        return sorted(L.load(rb, "edit", nm, B5_SEEDS, strict=True), key=lambda r: r["seed"])
    X = {}
    for f in ("r", "b"):
        ref, lo, hi_ = REF[f], pname(f, 0.6, 0.02), pname(f, 0.6, 1.28)
        R0, Rl, Rh = rec(ref), rec(lo), rec(hi_)
        x = {}
        if f == "r":
            x["X1_not_the_base"] = all(a["digest"] != b["digest"] for a, b in zip(R0, rec(REF["b"])))
            x["X3_through_choice"] = F3["r_s000"]["TR"]
        x["X2_effect"] = _sign3([_g(r["stats"]["summary"]["TR"]) for r in R0])
        x["X4_prior_knowledge"] = _sign3([_g(r["stats"]["summary"]["TR"], grp="t3") - _g(r["stats"]["summary"]["TR"], grp="t1")
                                          for r in R0])
        x["X4_g_t1"] = float(np.mean([_g(r["stats"]["summary"]["TR"], grp="t1") for r in R0]))
        x["X4_g_t3"] = float(np.mean([_g(r["stats"]["summary"]["TR"], grp="t3") for r in R0]))
        arm = lambda rs, a: np.array([r["stats"]["summary"]["TR"][a]["immediate|all"][0] for r in rs])
        x["X5_interleaved_rise"] = _sign3(arm(Rh, "interleaved") - arm(Rl, "interleaved"))
        x["X5_blocked_change"] = _sign3(arm(Rh, "blocked") - arm(Rl, "blocked"))
        X[f] = x
    xr = X["r"]
    fails = [k for k, ok in (("X1", xr["X1_not_the_base"]), ("X2", xr["X2_effect"]["sign3"] == "+"),
                             ("X3", xr["X3_through_choice"]["sign3"] == "0"), ("X4", xr["X4_prior_knowledge"]["sign3"] == "+"),
                             ("X5", xr["X5_interleaved_rise"]["sign3"] == "+" and xr["X5_blocked_change"]["sign3"] == "0"))
             if not ok]
    out["rival_floor"] = {"rival": X["r"], "current_form_same_readings": X["b"],
                          "verdict": "RIVAL EXPRESSIBLE" if not fails else f"RIVAL NOT YET EXPRESSIBLE: {', '.join(fails)}"}
    # arms beside: B5_TR at each reference
    out["b5_arms_ref"] = {f: {a: {k: float(np.mean([r["stats"]["summary"]["TR"][a][f"{k}|all"][0] for r in rec(REF[f])]))
                                  for k in ("immediate", "practice_accuracy")} for a in ("blocked", "interleaved")}
                          for f in ("b", "r")}
    out["b5_g_ref"] = {f: {d: _sign3(B5[f][REF[f]][d]) for d in ("A0", "TR")} for f in ("b", "r")}
    out["il_ref"] = {f: {k: _sign3(IL4[f][REF[f]][k]) for k in ("IL1_d1", "IL1R_d1", "IL1_d30", "IL1R_d30")} for f in ("b", "r")}
    # ---------------- each world's fit, weight-ready
    bands = CL.fit_config_bands(L.dir / "head" / CL.WMREL)
    fc = json.loads((L.dir / "head" / CL.WMREL / "emulator" / "fit-config.json").read_text())["rows"]
    keys33 = sorted(k for k, r in fc.items() if r.get("config") == "C2")
    assert len(keys33) == 33, len(keys33)
    tg = {}
    for w_ in sel["worlds"]:
        recs = L.load(Readout.targets(1500), "edit", "T" + w_, TGT_SEEDS, strict=True)
        assert len(recs) == len(TGT_SEEDS), (w_, len(recs))
        tg[w_] = {r["seed"]: r["stats"] for r in recs}
    fits = {}
    for w_ in sel["worlds"]:
        kr = L.load(rk, "edit", w_, B5_SEEDS, strict=True)
        assert len(kr) == len(B5_SEEDS), (w_, len(kr))
        kt = CL.ka_table(kr)
        cs = kt["contrasts"]
        sized = [c for c in ("B1", "B2", "B3", "B4", "B5", "B6_novice", "B6_reversal") if "z_from_published" in cs.get(c, {})]
        zs = {c: cs[c]["z_from_published"] for c in sized}
        b5 = cs["B5"]
        z5t = (b5["g"] - B5_SRC[0]) / math.sqrt(B5_SRC[1] ** 2 + B5_SRC[2] ** 2 + TAU ** 2 + b5["se_g"] ** 2)
        F_KA = sum(z * z for z in zs.values())
        F_KA_tau = F_KA - zs["B5"] ** 2 + z5t ** 2
        il = sorted(L.load(rd_il(mode), "edit", "T" + w_, IL_SEEDS, strict=True), key=lambda r: r["seed"])
        I1, IR = [r["stats"]["IL1_d1"] for r in il], [r["stats"]["IL1R_d1"] for r in il]
        zA0, zTR, zR = zval(I1, IL_RDS, 0.0), zval(I1, IL_TR, TAU), zval(IR, IL_RDS, TAU)
        I = {}
        for k in keys33:
            v = np.array([tg[w_][s].get(k) for s in TGT_SEEDS], float)
            lo, hi2 = bands[k]
            hw = (hi2 - lo) / 2
            se = float(np.nanstd(v, ddof=1) / math.sqrt(np.sum(~np.isnan(v))))
            I[k] = abs(float(np.nanmean(v)) - (lo + hi2) / 2) / math.sqrt(se * se + (hw / 2) ** 2 + (DISC_T * hw) ** 2)
        F_T = sum(x * x for x in I.values())
        se_ = CL.side_effects(tg[REF["b"]], tg[w_], keys=keys33, bands=bands) if w_ != REF["b"] else None
        fits[w_] = {"form": w_[0], "ka_z": zs, "B5_z_tau": z5t, "F_KA": F_KA, "F_KA_tau": F_KA_tau,
                    "signs": {c: cs[c].get("verdict") for c in cs if c != "B6"}, "B6": cs.get("B6", {}).get("verdict"),
                    "IL": {"z_IL1_A0": zA0, "z_IL1_TR_tau": zTR, "z_IL1R_RDS_tau": zR},
                    "F_T": F_T, "I_max": max(I.values()), "I_max_key": max(I, key=I.get), "n_I_above_3": sum(x > 3 for x in I.values()),
                    "logw_A0": -(F_KA + zA0 ** 2 + F_T) / 2, "logw_all_source": -(F_KA_tau + zTR ** 2 + F_T) / 2,
                    "logw_all_source_IL1R": -(F_KA_tau + zR ** 2 + F_T) / 2,
                    "targets_vs_current_ref": None if se_ is None else {"moved": se_["moved_beyond_seed_sd"],
                                                                         "away": se_["moved_away_from_band"]},
                    "state": ("RIVAL NOT YET EXPRESSIBLE" if (w_[0] == "r" and fails) else
                              "CARRIED AS A WORLD: OPEN: NEEDS A JOINT FIT (row 31)")}
    out["fits"] = fits
    # ---------------- IL1's delay clause at each reference
    dl = {}
    for f in ("b", "r"):
        recs = sorted(L.load(rd_il(mode), "edit", "T" + REF[f], IL_SEEDS, strict=True), key=lambda r: r["seed"])
        x = {}
        for h_, pre in (("IL1", "IL1_"), ("IL1R", "IL1R_")):
            d = [r["stats"][f"{h_}_d30"] - r["stats"][f"{h_}_d1"] for r in recs]
            sg = _sign3(d)
            lab_ = {"-": "ADVANTAGE SHRINKS", "+": "ADVANTAGE GROWS", "0": "NO CLEAR CHANGE"}[sg["sign3"]]
            loss = {a: float(np.mean([r["stats"][f"{pre}{a}_1"] - r["stats"][f"{pre}{a}_30"] for r in recs]))
                    for a in ("interleaved", "blocked")}
            x[h_] = {**sg, "label": lab_, "loss": loss, "z_vs_source": (sg["mean"] - 0.37) / math.sqrt(0.257 ** 2 + sg["se"] ** 2)}
        dl[f] = x
    dl["row231b"] = ("G9 FORM QUESTION OPENS" if dl["b"]["IL1R"]["label"] == "ADVANTAGE SHRINKS"
                     else f"CLAUSE READ ON ITS OWN DESIGN: {dl['b']['IL1R']['label']}")
    out["delay_clause"] = dl
    if not floor_ok:
        out["verdict"] = "FLOOR FAIL: NOT READ"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({"floor": F["verdict"], "mode": mode, "rival": out["rival_floor"]["verdict"],
                      "together": {v: dec[v]["together_label"] for v in dec}}, indent=1))
    for var in dec:
        d = dec[var]
        print(f"--- variant {var}: Gamma(none) {d['configs']['none']['gamma']:.2f} -> all {d['configs']['2abc']['gamma']:.2f}"
              f" ({d['together_label']}); source {d['configs']['abc']['gamma']:.2f} ({d['source_label']})")
        for i in PARTS:
            print(f"   {i}: phi {d['phi'][i]:+.2f} {[round(t, 2) for t in d['bootstrap_95']['phi'][i]]} alone {d['alone'][i]:+.2f}"
                  f" phi_ref {d['phi_ref'][i]:+.2f} {d['labels'][i]['label']}")



APPLY_ORDER = STACK[:10] + ["h1_row101_discrimination.patch"] + STACK[10:] + ["h2_help_ok.patch",
              "h4_ablation_arms.patch", "h4_registry.patch", "h4_patterns_hc1.patch"]  # the main session's full order


def patches():
    """The two main-session patches, made for the main session's full APPLY order (H3, H1, row 102, row 101, H2, H4;
    APPLY_ORDER) and applied after it: HEAD's three files, that order applied, then this study's edits (with row 101's
    increment line, which its patch rewrites, kept in both anchor and replacement), diffed a/ b/ from the repository
    root; each checked with git apply --check on a fresh copy of that tree. The clone ran without row 101's patch, which
    ships off: off equals the row 102 base (diag/README "Row 101", patch check)."""
    import shutil
    import subprocess
    W_ = layout.MODEL_REL
    rels_all = ["world.py", "patterns.py", "evaluator/workarounds.py"]
    base = SCR / "apply-order"
    shutil.rmtree(base, ignore_errors=True)
    base.mkdir(parents=True)
    tar = subprocess.run(["git", "archive", "HEAD"] + [f"{W_}/{r}" for r in rels_all], cwd=REPO, capture_output=True, check=True)
    subprocess.run(["tar", "-x"], input=tar.stdout, cwd=base, check=True)
    subprocess.run(["git", "init", "-q", "."], cwd=base, check=True)
    inc = sum((["--include", f"{W_}/{r}"] for r in rels_all), [])
    for pf in APPLY_ORDER:
        subprocess.run(["git", "apply"] + inc + [str(HERE / pf)], cwd=base, check=True)
    pre = SCR / "apply-order-pre"
    shutil.rmtree(pre, ignore_errors=True)
    shutil.copytree(base, pre)
    i0, i1 = "    inc = DISC_G * (1 + DISC_ERR * confused)\n", "    inc = (R101_DISC_G if R101 else DISC_G) * (1 + DISC_ERR * confused)\n"
    for rel, old, new in edits():
        if i0 in old:
            old, new = old.replace(i0, i1), new.replace(i0, i1)
        q = base / W_ / rel
        t = q.read_text()
        assert t.count(old) == 1, (rel, old[:60], t.count(old))
        q.write_text(t.replace(old, new))
    res = {"order": APPLY_ORDER}
    for name, rels in (("r231_learned_choice.patch", ["world.py", "evaluator/workarounds.py"]),
                       ("r230_il1_rohrer_design.patch", ["patterns.py"])):
        text = ""
        for rel in rels:
            r = subprocess.run(["diff", "-u", str(pre / W_ / rel), str(base / W_ / rel)], capture_output=True, text=True)
            assert r.returncode == 1, r.stderr
            lines = r.stdout.splitlines(keepends=True)
            lines[0], lines[1] = f"--- a/{W_}/{rel}\n", f"+++ b/{W_}/{rel}\n"
            text += "".join(lines)
        (HERE / name).write_text(text)
        chk = SCR / "patchcheck"
        shutil.rmtree(chk, ignore_errors=True)
        shutil.copytree(pre, chk)
        r = subprocess.run(["git", "apply", "--check", str(HERE / name)], cwd=chk, capture_output=True, text=True)
        res[name] = {"applies_after_order": r.returncode == 0, "stderr": r.stderr.strip()}
    for rel in rels_all:
        r = subprocess.run([sys.executable, "-m", "py_compile", str(base / W_ / rel)], capture_output=True, text=True)
        res[f"compiles:{rel}"] = r.returncode == 0
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "patch-check.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 1.0),
     "report": lambda: report(), "patches": lambda: patches()}[sys.argv[1]]()
