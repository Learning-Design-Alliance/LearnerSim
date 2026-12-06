"""
Knowledge-tracing models as rival mechanisms (fix-queue row 86 parts (b)-(e); PLAYBOOK 12.2 step 5). PRE-REGISTRATION
ONLY: this docstring was committed alone, before any code here exists and before any switch is built or run.
DEVELOPMENT EVIDENCE ON SPENT SEEDS, SPENT TARGETS AND SPENT OR PUBLIC CORPORA: nothing here is a flight
result, a registration or a calibration; no constant is adopted and no component is discarded. A product estimator
choice rests on published methods, never on this.

WHAT IS ASKED. BKT, PFA, AFM/iAFM, DKVMN, AKT and HawkesKT are hypotheses about learning. Row 86 part (a)
(kt_mechanisms.yaml, the rival audit, single reader, not validated) split them into components K1-K11 and mapped each
onto world.py. This study asks of each component: (b) can a switch or dial on a clone produce the component's own
signature (the expressibility floor)? (c) what does each component do to the targets and the known answers, alone and
in combination with the others, and do they interact? (d) do worlds built from these components reproduce the models'
relative standing on public corpora, and which model recovers the truth in which world? (e) what did the deep models'
unstated parts learn? The question is never "model x or model y" (PLAYBOOK 12.2 step 5); no verdict comes from a
leaderboard ranking.

MACHINERY. lab/clone_lab.py throughout (freeze at HEAD, apply_edits behind default-off flags, null_check, planted_floor,
target_side_effects, export_patch). Pinned files (world.py, patterns.py, the simulator-statistic files, flight2_*) are
never edited: every build is a clone edit; its patch and fix-queue row (work queue rows 132-142) carry it to the main
session. rival_screen.py logic, mechanisms.yaml, targets.yaml and target_registry.py are read, never written.
Seeds: spent only (0-31 less 12, asserted per job, as known_answers.py). One or two workers at nice 10, one BLAS thread.

THE COMPONENTS AND THEIR SWITCHES (kt_mechanisms.yaml gives each one's source form, anchor and route). Off = HEAD.
  K1  discrete two-state mastery: KT_BKT_STATE (per learner x component boolean, P(L0) KT_PL0 .2, learn transition
      KT_PT .15 per retrieval attempt whatever its outcome, absorbing; respond() reads it in place of known()). Values
      are judgement placed inside Pavlik et al. 2009's fitting bounds (transition <= .3); they are dials, swept in C.
  K2  emission: SLIP .05 -> .10 (dial); KT_GUESS_CONST with KT_PG .2 (with K1 on, the unlearned state answers .2;
      inside the .3 bound Pavlik et al. 2009 section 2 attribute to Corbett).
  K3  credit for failures: KT_FAIL_CREDIT (a failure-only credit split from FAIL_LEARN; restudy and recognition keep
      FAIL_LEARN .5). Levels: 0 (success-only), .5 (= HEAD; bit-identical), 1 with RE_C 0 (BKT/AFM pole: success and
      failure teach alike).
  K4  logit-linear growth: KT_LOGIT_LINEAR (the response's ability term becomes ability(theta0) + KT_DELTA x rate x
      prac_n, KT_DELTA .10 log odds per opportunity: Koedinger et al. 2023's typical rate, abstract); theta still grows
      for every other reader. Dials RATE_COMMON 1 (AFM, no learner rate) and SLOPE_HET 1 (component rates).
  K5a clock forgetting at day grain: the no-forgetting setting (KC_HALF and HALF_MAX 1e9, FLOOR_FRAC 1, SP_FAIL 1;
      before use it must leave theta unchanged across a 30-day gap bit for bit, because fix-queue row 3 found the
      ablation no_forgetting does not stop forgetting); MEM_FLOOR 2 (HawkesKT's power law, no floor).
  K5b clock forgetting within a day: KT_SUBDAY_CLOCK (a within-day time stamp from attempt order and rt; the
      same-component boost decays as a power law in seconds, exponent KT_SUB_B .3, judgement).
  K6a forgetting by interactions elapsed: MEM_INTF 1 (dial).
  K6b similarity-weighted interference: KT_INTF_SIM (a per-component interference clock advanced by gains on other
      components weighted by sim; independent of MEM_INTF, so the two are crossed, not nested).
  K7  signed cross-effects: XFER 1 (positive, dial) and KT_CROSS_SIGNED (each gain moves sim-neighbours by -KT_XNEG
      x sim x gain, KT_XNEG .3, judgement).
  K8  soft item loading: KT_SOFT_Q (per short item a weight vector over its domain's components, Dirichlet with 80%
      mean mass on its own component; level and gain spread by the weights).
  K9  Rasch item difficulty and K10 recency: present in the base (IS THE BASE); OBS_2PL and no_item_memory are run in
      stage C only as references.
  K11 no learner term: not a world component; stage E (the recovery matrix) only.

READOUTS (each through clone_lab; measured costs from diag/README run-time notes at N as given):
  TGT  the 33 C2 targets (clone_lab targets readout, N 1500, about 90 s a job).
  KA   known answers B1-B8 (rival_screen.readout_ka, configuration C0, N 400, about 16 s a job) with the sizes in
       known_answers.PUBLISHED as the registered reference: B1 .50, B2 .80, B3 .10, B4 .034, B5 1.21; sign-only B6, B7,
       B8. Beside them, deciding nothing (SENSITIVITY, as joint_fit.py): the primary-checked values in
       diag/SOURCE-CHECKS.md, B1 .69 spread .06 (delay-matched, row 85) and B2 .62 spread .32 (row 82). B9 is NOT
       EXPRESSIBLE (the fact engine has no categories; row 100) and is reported so, with its row, in every table.
  EVA  the design comparisons E1-E10 (rival_screen.readout_eva, about 54 s a job): advice spread.
  SIG  patterns.main signatures with HARNESS_IAFM 1 (missing_switches.readout_sig, N 500, about 140 s a job): the
       banded signatures outside the 33 that these components move: SL1_err [[sealed], [sealed]], IAFM_theta [[sealed], [sealed]],
       IAFM_delta [[sealed], [sealed]], IAFM_delta_positive, P5_item_repeat [[sealed], [sealed]], SS3_item_stability_r, P10_spurt (report-
       only, hazy), LB_ratio_k, TG_ratio; X_master_err_diff_r and X_item_rest_sd.
  KTS  a custom readout built here (row 139), computed from the SIG run's own log, no extra draws: X_post_mastery_slope
       (K1), X_pfa_gap and X_after_fail (K3; a PFA and a BKT fit to the log), X_iafm_sd_ratio (K4), X_gap_slope (K5a),
       X_subday_gap_slope (K5b), X_cross_excite by tier (K7), X_item_crossload (K8). Definitions in kt_mechanisms.yaml.
  DINT a design readout built here (row 139): D-INTF, practise a component, then k = 0, 5, 20 attempts on other
       components (similar or dissimilar to it), then return, with the clock gap equal across arms; X_count_slope and
       its similarity contrast (K6a, K6b). N 400, seeds as KA.

STAGE A. NULL CHECKS. Every flag off on edit/ against head/, seed 0, on TGT, KA, SIG, KTS and DINT: digests equal.
  Verdict: "NULL PASS" or "NULL FAIL: <readout>: the clone edit leaks; fix the edit (no later stage reads that edit)".

STAGE B. EXPRESSIBILITY FLOOR, per component (PLAYBOOK 12.2 step 2a; missing_switches.judge_floor's rule, k = 3).
Each switch, at a planted setting chosen to make its own effect plain, must move its own signature in its model's
direction at 3 paired SE (seeds 0-3, widened once to 0-7 if only power fails), and within 3 z of a printed size where
the source prints one. Plants (written here, before any run):
  K1  KT_BKT_STATE 1, KT_PT .3                    -> X_post_mastery_slope toward 0 (size: none printed)
  K2  SLIP [sealed]                                    -> SL1_err +; X_master_err_diff_r toward 0
  K3  KT_FAIL_CREDIT 0 against 1 (RE_C 0)         -> X_pfa_gap + ; X_after_fail + under 1 (Pavlik et al. 2009 2.1, sign only)
  K4  KT_LOGIT_LINEAR 1 with RATE_COMMON 1 and SLOPE_HET 1 -> X_iafm_sd_ratio - ; size: the ratio .015 / .102 = .15
      (Koedinger et al. 2023, Results; a ratio of two medians across 27 datasets, judgement), spread .10 (judgement:
      the means .022 / .175 = .13 and the IQRs .018 / .132 = .14 bracket it)
  K5a no-forgetting setting                       -> X_gap_slope toward 0, P13_summer_loss toward 0; MEM_FLOOR 2 -> P13 +
  K5b KT_SUBDAY_CLOCK 1, KT_SUB_B .6              -> X_subday_gap_slope -
  K6a MEM_INTF 1                                  -> DINT X_count_slope -
  K6b KT_INTF_SIM 1 (x3 weight)                   -> DINT similarity contrast - (steeper for similar)
  K7  XFER 1; KT_CROSS_SIGNED 1, KT_XNEG .6       -> X_cross_excite + for partners; - for sim neighbours
  K8  KT_SOFT_Q 1 (50% own mass)                  -> X_item_crossload +
  An inert control per readout: a flag that draws and changes nothing (rival_screen's PLANT_DRAW form) must move at
  most the chance count of signatures at 3 SE. If it moves more, every floor on that readout is NOT READ.
  VERDICTS (each settles the floor or names its next action and row; PLAYBOOK 12.0):
    "EXPRESSIBLE (sign and size)" / "EXPRESSIBLE (sign; size short)" / "EXPRESSIBLE (sign; no printed size)": the
        component enters stages C and D.
    "NOT YET EXPRESSIBLE (no change clear at 3 SE | wrong direction)": the switch is fixed (its build row, 132-138);
        stages C-D still run it, and its moves are reported as NOT READ AGAINST THE MECHANISM.
    "SIGNATURE UNRESOLVED (statistic undefined | base already at the value)": the readout is fixed (row 139).
    "IS THE BASE" (K9, K10; a switch whose readout digests equal the base's): settled, with the digests attached.
    "FLOOR NOT READ (inert control moved)": the readout's draw control is fixed first (row 139).

STAGE C. EACH ALONE, AT DEFAULTS AND AT ITS DIALS. Base and every component at its model's setting (the stage B plant
softened to the stage-C level: K1 KT_PT .15, K2 SLIP .10, K3 credit 1 with RE_C 0, K4 KT_DELTA .10, K5b KT_SUB_B .3,
K6b x1 weight, K7 KT_XNEG .3, K8 80% own mass), seeds 0-3, readouts TGT, KA, EVA, SIG, KTS, DINT. Single-dial sweeps
(each three levels, seeds 0-3, KA and SIG only): KT_PT .05/.15/.3; FAIL_LEARN-split 0/.5/1; KT_DELTA .05/.10/.2;
KC_HALF 60/195/no forgetting; MEM_FLOOR 0/2.
  Plus the six PURE-MODEL WORLDS (kt_mechanisms.yaml models[*].world_config): BKT, PFA, iAFM, DKVMN, AKT, HawkesKT,
  each its components together, seeds 0-3, same readouts.
  Per readout: paired change against base, its SE, the move beyond one seed SD, toward or away from each band (as
  clone_lab.side_effects); KA: the sign verdicts of known_answers.py and z from the published size.
  JOINT SCORE, per world: joint_fit.py's measure exactly (L = -DQ/2 over the 33 targets and the known answers, the
  extended set of banded signatures reported beside), with its interval and its CAVEAT (the base was tuned on these
  spent targets and a component is read at the base's constants, not refitted: a lean to base is partly the tuning
  and is never TESTED: DISFAVOURED by itself).
  VERDICTS per component and per pure-model world:
    "TESTED: DISFAVOURED" only if EXPRESSIBLE at stage B AND the joint score leans to base with its 95% interval
        below 0 AND at least one known answer with a published sign moves to the wrong sign at 3 SE, or a band is left
        at 3 SE; printed with what moved, how far, the SE and the source. Kept as a weight, never deleted.
    "CANDIDATE FIX -> REFIT AND REGISTRATION": expressible, the joint score leans to the component, and no known answer
        moves to a wrong sign. Next: stage 3 of PLAYBOOK 12.3 (history matching with the component as a switch) and a
        registration on fresh seeds; its row is opened then.
    "OPEN: NEEDS A JOINT FIT": moves targets inside their bands only; next: carried into stage D and the next history
        match as a dial with a weight.
    "OPEN: NEEDS A DESIGN": changes the size of design advice (EVA, KA) but no sign; next: emulator/discriminate_v1
        pattern search on that comparison (a row opened when it is first issued).
    "OPEN: NEEDS A TARGET": moves nothing beyond seed SD on any readout; next: its own signature statistic (KTS, DINT)
        goes to the data-expert as a candidate target on a spent corpus (row 139 lists them), and it enters stage D as
        a dial.
    "IS THE BASE": its digests equal the base's on every readout (settled).

STAGE D. MIXED WORLDS (PLAYBOOK 12.2 step 5: combined, not only compared). Eleven two-level factors, each at HEAD or
at its stage-C setting: F1 K1(+K2 guess), F2 K2 slip, F3 K3 credit, F4 K4 logit-linear, F5 K5a no forgetting,
F6 K5b sub-day, F7 K6a MEM_INTF, F8 K6b, F9 K7 signed (XFER 1 + KT_CROSS_SIGNED), F10 K8 soft Q, F11 RATE_COMMON 1.
Design: the 2^(11-4) fractional factorial of resolution V (128 worlds), generators fixed here: F8 = F1 F2 F3 F4,
F9 = F1 F2 F5 F6, F10 = F1 F3 F5 F7, F11 = F2 F4 F6 F7 (the shortest word of the defining relation has length 5;
checked by enumeration before this was committed, and asserted again by the code before any job is queued). Main
effects and every two-factor interaction are clear of each other (two-factor interactions alias only three-factor and
higher ones). Seeds
0 and 1 per world (common random numbers across worlds). Readouts TGT, KA, SIG, KTS. EVA (advice spread) on the ten
mixed worlds chosen by a rule fixed here: the five highest and the five lowest by joint score L, ranked after TGT and
KA are scored, so advice spread is read where the weight lies and where it does not.
  Effects: per readout statistic, OLS on the +-1 coded factors with all main effects and two-factor interactions;
  seed as a block; SE from the residual over the 256 runs. Interactions are then read the way rows 55-56 were
  (diag/vbc_55_57.py): for each pair with a two-factor coefficient beyond 3 SE, the four corner worlds (both off, each
  alone, both on) at seeds 0-5, I = (AB - A) - (B - base) paired per seed, "INTERACTS" if |I| > 3 seed SE, else
  "no interaction at 3 SE".
  Joint score per world as in stage C; reported: its distribution over the 128 worlds, the factors that carry it (an
  OLS of L on the factors), and the best-scoring worlds with their intervals.
  VERDICTS (settled or with next action):
    per factor: "MAIN EFFECT <statistic> +/- at 3 SE" with its size, or "NO MAIN EFFECT CLEAR AT 3 SE: carried as a
        graded effect into the next history match" (never dropped).
    per pair: "INTERACTS (super- / sub-additive)" with I and SE; or "ADDITIVE WITHIN 3 SE: carried as graded"; or
        "ALIASED: the confirmation corners are run" (the four-corner check above is the next action).
    per mixed world: "LEANS TO MIXED WORLD over every pure-model world and the base" (its interval above theirs) ->
        next: a history match with the mixed world's switches (PLAYBOOK 12.3 stage 3; row opened when issued);
        "NO WORLD LEANS": all are carried with their weights into the ensemble (stage 4), OPEN: NEEDS A TARGET OR A
        DESIGN, with the discriminating-design search run on the top two.

STAGE E. THE BENCHMARK AS A TARGET AND AN INSTRUMENT (row 86 part (d); rows 141-142).
  E1 TARGET: the models' relative margins on spent corpora. Statistic: per corpus c and model m, AUC(m) - AUC(Best-LR)
     on learner-level held-out folds, with a 95% learner-bootstrap interval (1000 resamples of test learners, folds
     pooled). Corpora: bridge06, half A of algebra0607 and assist17 (all spent; never half B, assist2012, xes3g5m or an
     untouched corpus). Models: BKT, PFA, iAFM, Best-LR, E3 (local, the benchmark's code), DKVMN, AKT, HawkesKT (the
     benchmark's pinned pyKT tree; DKVMN needs adding to pykt_pin.json under a benchmark amendment first, row 142).
     What exists: stage b's pooled AUCs on bridge06 (IRT .743, PFA .757 HARNESS_FAIL, Best-LR .805, DKT .798) with no
     interval and no per-row predictions kept; so E1 is rebuilt with per-row predictions retained in scratch. Published
     margins (AKT Table 5, DKVMN Table 1, leap-kt via SOTA-SWEEP-2026-11.md) are context only, never the target: they
     are other corpora and other protocols.
     A WORLD REPRODUCES THE MARGINS when, with the same models fitted to that world's simulated log shaped like the
     corpus (learners, sequence lengths, item counts; the benchmark's q3c simulator adapter), each margin falls inside
     the corpus interval widened by the world's own seed SD (graded: z per margin, summed as in the joint score).
     VERDICTS: "MARGINS REPRODUCED BY <worlds>" (a target the worlds pass; enters the joint score as an extended term);
     "MARGIN <m> NOT REPRODUCED BY ANY WORLD: OPEN: a mechanism the worlds lack" -> next: residual check of that model
     against Best-LR on the corpus (PLAYBOOK 12.1, the residual channel), row opened when issued; "MARGIN UNCERTAIN
     (interval spans 0): NEEDS A DESIGN" -> next: more folds or a second spent corpus. A tie on accuracy is NEEDS A
     DESIGN, never "equivalent".
  E2 RECOVERY MATRIX: each model fitted to each world. Worlds: base, the stage-C single-component worlds and the six
     pure-model worlds (18), seeds 0-1, N 1500 C2 logs. Per cell: (i) the AUC margin over Best-LR (feeds E1);
     (ii) recovery of the planted component by the model's own parameter that names it: BKT P(T), P(S) against K1/K2;
     PFA gamma-hat - rho-hat against K3; iAFM SD(delta_i)/SD(gamma_k) against K4/RATE_COMMON; HawkesKT's decay beta
     (sign and size) against K5a/K5b and the sign of alpha on sim-neighbour pairs against K7; AKT's per-head theta
     against K6a; PFA with and without alpha (K11). DKVMN names no such parameter: its cells are read by the stage F
     probe. VERDICT per cell (k = 3 over the 2 seeds x 5 folds): "RECOVERS" (the planted direction at 3 SE where the
     component is on, null within 3 SE where off); "FOOLED" (reports the component where it is off, at 3 SE);
     "BLIND" (on, but null); FOOLED and BLIND cells are findings about the estimator and go, weighted, into the
     estimator decision below (row 141); "NOT FITTED: <reason>" -> next: retry (row 141). The matrix is reported whole; the
     platform's estimator is a decision across the worlds still plausible after stage D (weighted by their joint
     scores), never a single ranking, and is not made here.

STAGE F. THE LATENT REMAINDER (row 86 part (e); row 140). OPEN, not excluded (PLAYBOOK 12.0).
  F1 BEHAVIOURAL PROBE. DKVMN and AKT trained on each spent corpus (E1's fits) and on the base and no-forgetting worlds
     (E2's fits) are run on synthetic sequences built from the known-answer designs as a KT model can see them: B2
     (2 + 2 opportunities a week apart against 4 on day 7; checked 7 days later), B3 (4 against 2 massed), B4
     (expanding against uniform), B5 (blocked against interleaved over 3 confusable components). Clock time enters
     only HawkesKT; for AKT and DKVMN a "week" is the number of intervening interactions on other components drawn from
     the corpus's own median per day, stated per design. B1, B7 and B8 need restudy or a lesson, which no KT model
     observes: "PROBE NOT EXPRESSIBLE (no observation of restudy or instruction)" for every model, reported in the table.
     The statistic: the model's predicted P(correct) on a held-out check item at the check, arm minus arm, averaged
     over 200 synthetic learners whose prefixes are public-corpus prefixes (or world prefixes).
     PROBE FLOOR first: on the models fitted to world data, the probe must return that world's own known answer for
     the design (the world's KA sign at C0, from stage C) at 3 SE over prefixes. A design whose floor fails is "PROBE
     FLOOR FAIL: NOT READ" and its next action is a longer or denser synthetic sequence (row 140).
     VERDICTS on public-corpus models: "LEARNED THE PUBLISHED SIGN" / "LEARNED THE OPPOSITE SIGN" / "LEARNED NO EFFECT
     (within 3 SE)", each with the arm difference and SE; every one is followed by F2 (none settles the remainder).
  F2 GREY-BOX PROBE, only after a separate study Part 2's probe floor is rebuilt with its named
     controls (a counts-only probe for knowledge, a schedule-only probe for memory, a day-matched derangement for
     effort; that study's floor FAILED for all three). Hidden states of DKVMN (value matrix) and AKT (retriever output)
     trained on world data, probed against the simulator's theta, half-life and item stability. Verdicts follow that
     study's: "EXCESS OVER CONTROL at 3 SE" -> next: the same probe with the stated components' predictions (K1-K10 at
     the world's settings) as covariates; an excess that survives them is a mechanism the components lack, written as
     a new world spec in kt_mechanisms.yaml (back to part (a)); or "FLOOR FAILS: NOT READ" (the control that failed
     is the next build).

SINK CHECK (PLAYBOOK 12.0 item 5, done on this text before commit). Every verdict string above either settles with
its evidence attached (TESTED: DISFAVOURED, IS THE BASE, NULL PASS, a reproduced margin, RECOVERS) or names its next
action and the row that carries it. None reads PARK, "not buildable", "nothing to screen", "unscreenable" or a bare
"equifinal"; a tie on accuracy is NEEDS A DESIGN.

WHAT IS NOT A VERDICT. Nothing here adopts a component, changes world.py, or ranks the models. A lean to a component
on spent targets is development evidence for a later registration; a lean to base is partly the base's tuning.

COMPUTE ESTIMATE (local jobs from measured costs: TGT 90 s, KA 16 s, EVA 54 s, SIG 140 s; KTS and DINT estimated at
60 s and 30 s; deep fits from the benchmark's q3c pass, about 21 h wall for its simulator fits at up to two processes,
AKT 5-6 GB each):
  A  null checks: 6 jobs, about 10 min.
  B  floors: 11 components + inert controls, base shared, 4 seeds (8 if widened): about 60 jobs x 3.5 min = 3.5 h CPU.
  C  base + 11 components + 6 pure-model worlds, 4 seeds, about 6 min per world-seed: 18 x 4 x 6 min = 7.2 h CPU;
     sweeps 5 dials x 3 levels x 4 seeds x (KA + SIG) = 60 x 2.6 min = 2.6 h. About 10 h CPU.
  D  128 worlds x 2 seeds x about 5 min (TGT, KA, SIG, KTS) = 21 h CPU; EVA on 10 x 2 = 0.3 h; interaction corners
     (at most 20 pairs x 4 corners x 6 seeds x KA/SIG 2.6 min) up to 21 h, bounded by the number of pairs beyond 3 SE.
     About 22-43 h CPU.
  E  E1: 3 corpora x 5 folds x 3 deep models, 1-3 h each on CPU: about 45-135 pod-hours rented (about $15-45 at the
     measured $0.33 a pod-hour; spend is David's decision and is listed outside the benchmark's $400 sub-budget until
     he places it); cheap models local, about 6 h. E2: 18 worlds x 2 seeds x 8 models: cheap about 15 h local; deep
     108 fits x about 20 min = 36 h local at one process (memory-limited) or about $12 rented.
  F  F1: inference only, under 1 h. F2: about 1 core-hour per world and seed (latent-vs-mechanistic's estimate), after
     its floor rebuild.
  Total local about 90-130 CPU-hours (45-65 h wall at 2 workers); rented about 45-135 pod-hours. Stages A-C (about
  14 h CPU) answer (b) and the single-component half of (c) and can run on their own.

ORDER AND DEPENDENCIES. A, then B; C only for components whose B verdict is in (any verdict: a NOT YET EXPRESSIBLE
switch still runs, flagged); D after C; E1 can run in parallel with A-D (it needs only the benchmark); E2 after C
(it needs the single and pure-model worlds); F1 after E1 and E2's fits; F2 after the probe-floor rebuild.

WHAT REMAINS FOR LATER TASKS. Building the switches (rows 132-138) and the readouts (row 139) on a clone; the runs of
A-F; the benchmark amendment adding DKVMN and keeping per-row predictions (row 142); the probe-floor rebuild for F2;
a second, human or independent coder for kt_mechanisms.yaml's codes (it is single-reader); re-reading Corbett &
Anderson 1995 and reading Wang et al. 2021's paper and Cen et al. 2006 when a copy is reachable (kt_mechanisms.yaml
says which equations came from a card or from code). LPKT (SOTA-SWEEP's recommended addition, clock-time gates on
answer and interval time) is not in row 86's list; if it is added, it maps onto K5a/K5b and an answer-time edge.
"""
