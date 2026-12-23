"""
Rival screen (PLAYBOOK 12.2 stage 2): every class-A rival of the rival audit (RIVAL-AUDIT.md, rival_audit.yaml; 42
rivals, the constant switches buildable now) set on a CLONE at the default model and read on three readouts: the
evaluator comparisons E1-E10, the known-answer battery B1-B8, and the 33 targets. A screen, not an ensemble.
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a
calibration, and no constant is adopted. This docstring is the pre-registration; it was committed before any run.

THE CLONE. lab/clone_lab.py: head/ and edit/ frozen at HEAD (world.py and the readouts' files, hashes checked at every
launch). Two floor edits on edit/ only, each behind a constant that defaults off (off = the HEAD code path):
  PLANT_RESTUDY (world.py restudy(), default 0.0): restudy's component gain is multiplied by 1 - PLANT_RESTUDY.
  PLANT_DRAW (world.py build(), default 0): one extra draw from the world's generator at the start of build(), so the
      whole population and every later draw differ, with no mechanism changed (the noise null; discriminate_v1's
      inert switch).
No repository file is edited; no pinned file (world.py, patterns.py, simulator-statistic files, flight2_*, rival_*,
mechanisms.yaml, targets.yaml, target_registry.py) is touched. Raw records stay in scratch and are deleted after
collation; aggregates go to diag/out/rival-screen/.

THE RIVALS AND THEIR SETTINGS (rival_audit.yaml `parameters`; where the audit names a constant without a value, the
rule in brackets). All other constants stay at their world.py defaults.
  coupling/no-intrinsic-growth       R_INTRINSIC 0
  effort/no-rate-drift               DRIFT_SD 0
  effort/short-day-state             STATE_HL_SHORT 0.3 [no value in the audit: the value traces/effort_state_rig.md's
                                     rig 1 put in band (own half-life 1 failed that rig)]
  load/extraneous-design             EXT_ALL_ROUTES 1
  memory/power-no-floor              MEM_FLOOR 2, MEM_C 1.0 [world.py default exponent; never fitted]
  memory/storage-retrieval           MEM_SAV 1, SAV_K 1.0 [world.py default]
  memory/interference                MEM_INTF 1, INTF_WG 1.0 [world.py default]
  spacing/v7f-deficient-processing   SPACE_RULE v7f, SP_G 0.15, SP_T 10 [world.py defaults, v7f's own values]
  spacing/m1f-failure-as-study       M1F 1, EPS_F 0.15 [world.py default]
  spacing/forgetting-only            SPACE_RULE none, at default KC_HALF, FLOOR_FRAC and BETA_LAMBDA [the audit says
                                     "refitted"; a screen does not refit: the form at the current constants, stated
                                     as a limit]
  item-memory/none                   MEM_FAST 0, MEM_DUR 0 (= clean switch no_item_memory)
  response/common-rate               RATE_COMMON 1
  observation/2pl-items              OBS_2PL 1
  value/R1-slow-consolidation        V8F_AF 2, V8F_HA 36 [world.py default, judgement]
  value/R3-realism-rises             V8F_AF 4, V8F_SIG_NU 0.036 [world.py default, from TIMSS 2019]
  lesson/curriculum-ceiling          CURRIC_LESSON 1
  chunking/none                      DISC_H0 0 (= clean switch no_chunks)
  transfer/no-span                   NOTICE_0 50 [audit: "large"; rule: the noticing factor sigmoid(NOTICE_K x
                                     (span - distance) + NOTICE_0) is above .999 for every span - distance >= -5]
  discrimination/spacing-only        DISC_G 0
  discrimination/none                SIM_MAX 0
  known-state/logistic-only          USE_KNOWN 0
  familiarity/none                   FAM_REC 0
  options/misconception-only         USE_ELIM 0
  goals/no-harvest-link              HARV_WA 0, HARV_PAP 0, HARV_MAP 0
  gaming/hard-item                   GAME_HARD 1.0 [magnitude unsourced (world.py): one logit of onset per unit of
                                     1 - p0, a judgement; the sign is sourced]
  attribution/error-run-quitting     Q_AB 0, Q_RUN 0.161 [near the measured odds ratio per error
                                     (1.20, Disclosure 15)]
  belonging/standing-only            BS_TEACH 0, BS_PEER 0, BS_STEREO 0
  belonging/none                     BEL_SKIP 0, PROT_K 0
  peers/teacher-only                 PEER_SHARE 0
  discussion/confidence-only         ARG 0
  parental/none                      PARENT_HELP 0
  summer/use                         SUMMER_USE 1, US_RATE 4.0, US_G 0.05 [world.py defaults]
NOT RUN, each with its reason (42 = 32 run + 2 the base + 8 not a world setting):
  value/R0-status-quo (V8F_AF 0) and attribution/mindset-mediator (no parameters; "this is the current form"): ARE
      THE BASE; every readout equals the base by construction.
  self-concept/suppression-artefact, value/R4-reliability, peers/nominations-not-help, summer/measurement-artefact
      (readings of a simulator statistic) and estimation/low-dimensional-state, estimation/per-learner-dynamics,
      estimation/nonlinear-link, estimation/class-prior (estimator rivals; "the world needs nothing new"): NOT A WORLD
      SETTING; no world constant to set, so a world screen cannot see them. Recorded as NOT SCREENED, not as PARK.
      [Amendment 3 corrects this: each of the 8 lacked a switch (a reading of a statistic, a world edge or an
      estimator form), which is a discovery, not an exclusion. They are built and run under Amendment 3.]

THE READOUTS (seeds 0-3, spent; the same seeds for the base and every rival, paired by seed).
  EVA  the evaluator comparisons, as run 4's evaluator job (emulator_v4.job_eva) at the centre: config R5 (the C2 world
      constants, emulator_v2.R5), the rival on top, each levers.yaml world's own settings on top of that (they win:
      no_quitting), N 400, evaluate.run_component / run_facts per design. Comparisons E1, E2, E3, E6, E7, E8, E9, E10
      (emulator.EVAL_KEYS; levels E4, E5, E11-E13 reported only).
  KA   the known-answer battery of diag/known_answers.py, configuration C0 (HEAD at default constants, no R5), its
      SPECS B1-B8 (B9 is the fact engine, which reads no world constant; left out), N 400, one warm world per seed
      (year 2, school day 181), every arm on a branch (known_answers.battery_job, run through clone_lab). Contrasts
      B1, B2, B3, B4, B5, B6_novice, B6_reversal, B7, B8 (known_answers.CONTRASTS; B1_0d reported only).
  TGT  the 33 C2 targets (clone_lab Readout.targets, N 1500), head/ base against edit/ rival, clone_lab.side_effects.
Time plan: about 55 s (EVA), 60 s (KA) and 90 s (TGT) per job, 4 seeds, 32 rivals plus the floor: about 8
worker-hours, 4 h at 2 workers (nice 10). CUT RULE (fixed here): if the base and floor jobs project the whole screen
past 4 h 15 min of wall time, TGT drops to seeds 0-2 for the rivals (the base keeps 0-3); EVA and KA keep 0-3.

STATISTICS PER READOUT (n = 4 paired seeds; t with n - 1 df; graded first, PLAYBOOK 12.5, verdicts beside).
  EVA, per comparison c: base and rival mean over seeds; the paired change D = rival - base per seed, its mean, SE and
      95% interval; the sign probability P(+) = P_t(mean > 0) from the per-seed values, for the base and the rival.
      FLAG "ADVICE c" when |P_rival(+) - P_base(+)| >= .5 AND the paired change is clear at k = 3 SE
      (clone_lab.paired_sign(k=3)) in the direction that moves P(+) that way. A size-only change (same sign, |D| at
      3 SE, ratio reported) is "SIZE c", reported, not a flag (run 4's E10).
  KA, per contrast b: base and rival g (known_answers.contrast: D over the pooled learner SD, per seed); paired change
      in g with SE and 95% interval; P(expected sign) for base and rival (known_answers.unc); and where the source
      prints a size (B1, B2, B3, B4, B5; known_answers.PUBLISHED) z = (g - g_pub) / sqrt(spread^2 + widen^2 + se_g^2).
      FLAG "KA-TOWARD b" when |z| falls by >= .5, or (no published size: B6, B7, B8) P(expected) rises by >= .5; in
      either case with the paired change in g clear at 3 SE. "KA-AWAY b" the same with |z| rising or P(expected)
      falling. The verdict string (PASS / FAIL ...) of known_answers is printed beside, base and rival.
  TGT, per key (clone_lab.side_effects, bands from emulator/fit-config.json's last registration): change, head seed
      SD, paired SE. "MOVED k" when |change| > head seed SD AND |change| >= 3 paired SE. "IN k" when also the head mean
      is outside the band and the rival mean inside it. "AWAY k" when MOVED and further from the band. clone_lab's
      own looser count (beyond one seed SD, no SE condition) is reported beside; its chance rate when a rival
      reshuffles the draws is about .16 per key (mean of 4 paired differences, SD .71 x seed SD), so it is not a flag.

CLASSES (fixed here; a rival may carry both of the first two):
  ENSEMBLE        any ADVICE flag: the rival changes design advice; pair it with a discriminating-design search.
  CANDIDATE FIX   any KA-TOWARD or IN flag: it narrows a known-answer gap or brings a target into its band.
  PARK            neither. Subclass: PARK (equifinal) when nothing is MOVED, KA-AWAY or SIZE; PARK (moves only
                  away or sideways) otherwise, with what it moves listed (a rival that moves targets or known answers
                  away from the published side is disfavoured on what we can see, not excluded).
RANKING: by the largest |P_rival(+) - P_base(+)| over E, then the largest |z| reduction (or P(expected) rise) over B,
then the number of IN and MOVED keys.

FLOORS (no rival is read unless F0-F3 pass; each failing floor's readout is reported NOT READ):
  F0  null: every flag off, edit/ equals head/ bit for bit (full-output digest) on EVA, KA and TGT, seed 0; and the spec
      DEFNULL (every rival constant set to its own world.py default, through the same set path) equals edit/ base bit
      for bit on all three, seed 0.
  F1  planted rival with a known effect, PLANT_RESTUDY 1 (restudy keeps familiarity and loses its component gain):
      must read ADVICE E3 (restudy minus practice at 30 days loses its + sign) and KA-TOWARD B1 (retrieval minus
      restudy moves toward the published +.5). Its size against the instrument: |D(E3)| >= 2 x the base's seed SD of
      E3 (clone_lab.plant_visible), else PLANT TOO SMALL: NOT READ. Row 30 found restudy unused by the curriculum, so
      TGT is predicted bit-identical (reported; a difference is investigated, not a floor fail).
  F2  planted target effect, KC_HALF 97.5 (half of 195; faster forgetting), TGT only: must read MOVED P13_summer_loss
      with a + change (more summer loss, P13 = (before - after) / SD).
  F3  inert rival, PLANT_DRAW 1 (a reshuffled world, nothing changed): flagged by nothing on any readout (no ADVICE,
      KA-TOWARD, KA-AWAY or IN; MOVED reported as the empirical noise count). A flag on it is FLOOR FAIL for that
      readout's flag type: that flag type is then reported for every rival but not used to classify.
Floor verdicts: FLOOR PASS / FLOOR FAIL: NOT READ / PLANT TOO SMALL: NOT READ (clone_lab.planted_floor's strings).

AMENDMENT 1 (16 Nov, after the floor's first run and before any rival job ran or was read). F0, F1 and F3 passed. F2
FAILED: KC_HALF 97.5 moved P13_summer_loss by -.012 (paired SE .009, seed SD .021), not "+": the summer decay in
decay_to() stops at the floor max(theta0, FLOOR_FRAC x peak), and the gain above it is small at the break, so the
half-life barely shows in P13 (the plant's mechanism was misread, not the instrument). The B9 contrast was also dropped
from the KA comparison code (the docstring already excluded it; a KeyError, no number read). The F2 plant is replaced,
rule and prediction fixed here: PLANT_FLOOR, FLOOR_FRAC 0.1 (from 0.5): the decay floor falls, so the same break
removes more of each gain; it must read MOVED P13_summer_loss (+). If it fails too, the IN flag is NOT READ for every
rival (MOVED still reported). KC_HALF 97.5 stays in floor.json as the failed first plant.

AMENDMENT 2 (16 Nov, after the run, before the report was written; no threshold or rule changed). The KA jobs of
value/R1-slow-consolidation and value/R3-realism-rises failed by design: KA runs at C0, where V8F is off, and world.py
refuses V8F_AF != 0 without it (the value forms do not exist there). Their KA readout is NOT APPLICABLE; they are
classed on EVA and TGT, which run under R5 (V8F on). The 2-hour background limit stopped the run once; it resumed from
its finished records (clone_lab is resumable; the two interrupted jobs were rerun).

AMENDMENT 3 (16 Nov, after the screen's report; written and committed before any of its runs; code in
diag/missing_switches.py). David, 16 Nov: (1) the 8 rivals left "not a world setting" are discoveries of missing
switches, to be built and tested, not exclusions; (2) "we tested that rival and it failed" is allowed only when the
rival's switch, as built, can produce the effect its own literature reports, so a failure is not our implementation's
failure read against the rival; (3) verdicts are graded, not gates (PLAYBOOK 12.5). The flag rules above are
unchanged; this amendment adds a floor per rival, the 8 switches and the final classes.
A3.1 CLASSES (the final reading of all 42; a rival carries one, with its strength beside it):
  IS THE BASE            bit-identical to the base on every readout, or the switch is inert at HEAD.
  ENSEMBLE, CANDIDATE FIX  as above, from the flags, with the floor verdict beside. A candidate whose floor fails reads
                         "NOT YET EXPRESSIBLE (screen: CANDIDATE FIX)": its move does not come through its own effect.
  TESTED: DISFAVOURED    floor EXPRESSIBLE, no ENSEMBLE or CANDIDATE flag, and at least one KA-AWAY or target AWAY at
                         the rules above. Its strength is reported, not thresholded: each readout moved away, base ->
                         rival, paired change and SE, the distance to the band or |z| from the published value, and the
                         source; and the floor's level (sign and size above sign only). Disfavoured, never deleted.
  PARK (equifinal)       floor EXPRESSIBLE and nothing MOVED, KA-AWAY or SIZE; PARK (sideways): MOVED or SIZE, nothing away.
  NOT YET EXPRESSIBLE    the floor fails: the switch as built does not produce its rival's own effect (no change clear at
                         3 SE, or the wrong direction). Its screen moves are reported as evidence about our switch, not
                         the rival. Queued as a fix to the switch (a fix-queue row).
  SIGNATURE UNRESOLVED   the floor cannot be judged: no readout of the rival's effect exists, the base already sits at
                         the rival's value on it (within 3 base seed SE), the statistic is undefined on a seed, or the
                         instrument's own floor failed. Queued as a readout or target (a fix-queue row).
  MISSING SWITCH         no world, reading or estimator setting existed. The 8 were this until this amendment; each now
                         takes one of the classes above. A rival that cannot be built stays MISSING SWITCH, queued.
A3.2 THE EXPRESSIBILITY FLOOR (all 40 non-base rivals). Each rival names one signature statistic, its readout and the
  direction its literature predicts against the base form: missing_switches.FLOOR, with the source of each (a
  single-reader mapping by one AI session, not validated: a lead, carried with that status). PASS (EXPRESSIBLE) when the
  paired change rival - base over the seeds is clear at 3 paired SE (clone_lab.paired_sign(k=3)) in that direction;
  where the source prints a size on the statistic (B2 only: .80, spread .30, widening .25), "sign and size" when the
  rival's |z| from it is <= 3, else "sign; size short". A direction "toward v0" wants the sign of v0 - base, and is
  SIGNATURE UNRESOLVED when the base is within 3 base seed SE of v0. For a reading the change is the alternative
  reading minus the standard one on the same worlds; for an estimator form, the held-out log-loss gain over E3 on the
  world named. One-sided false rate of a 3-SE call: about .029 at n 4 (t, 3 df), .048 at n 3. Data: a signature that is
  one of the screen's readouts (a TGT key, a KA contrast, an E comparison) is read from screen.json's paired change and
  SE (the records were deleted; nothing reruns); the others from the SIG readout.
A3.3 READOUTS (missing_switches.py; one job per spec and seed through clone_lab; edit/ adds START_SCALE, START_H = 0.12,
  0.2 to world.py, the literal 0.12 k_tilde exp(0.2 h) as two constants, fix-queue row 26; bit-identical at default):
  SIG   patterns.main at C2 (R5 + H) with patterns.HARNESS_IAFM 1, N 500: every statistic, plus readings from the run's
        own log and world, no draws (X_day_carry, X_item_rest_sd, X_game_item_r, X_master_err_diff_r, the M4 rows on
        nominations).
  TGTX  clone_lab's 33-target job (N 1500, C2) with branch-only hooks (the summer test dates, the value readings at two
        waves, a randomised maths manipulation) and explore_selfconcept's far path (DC2_far).
  E3F   a C0 world, N 800, 120 school days; E3 (estimator.calibrate, pinned, imported) calibrated on learners < 400,
        run on the rest through filter_x, a copy of estimator.run_filter's own engine with four default-off forms;
        held-out log loss over all answers, each learner's first 20, and each learner's second half.
  EVA, KA as above (rival_screen.readout_eva, readout_ka).
A3.4 THE 8 SWITCHES (each a discovery; what was missing, then the switch):
  self-concept/suppression-artefact: the audit coded it "a reading, no world change", but the rival is a world without a
      causal comparison edge, read through the same regression. Switch SUPPRESSION: V8E2_A, V8E2_C, KAPPA_SELF,
      KAPPA_NEAR, SC_A, SC_C = 0 (every self-concept path). Floor: in that world the regression's far path
      X_DC2_far_latent is < 0 at 3 SE (the artefact appears). Screen: EVA, KA, TGTX against head base, as the 32.
      Reported: X_exp_cross_verbal, the causal cross path a randomised manipulation reads (the DCT experiments' design).
  value/R4-reliability: switch = r(value, maths) read per age at the instrument's reliability and disattenuated on the
      value side (TIMSS's r_latent = r / sqrt(alpha)); the world is the base (V8F_AF 0, constant coupling). Floor: with
      a planted reliability rising with age (.70 at the end of year 1, .93 at the end of year 2), observed minus
      corrected slope > 0 at 3 SE. Readout: the corrected within-class slope a school year against the published latent
      within-class slope +.020 a year (TIMSS 2019 G4 -> G8; the value-age-trend study, which
      gives the Methods ch. 16 page locators): z <= -3 is TESTED: DISFAVOURED with its z, else PARK. The base shares
      this reading (same world) and is reported beside it. Reported: V8E_r_value_pre's expected reading at TIMSS's
      alpha .93 against the harness's .80.
  peers/nominations-not-help: switch = the M4 rows read on nominations (patterns.m4_nominations, the source's question)
      instead of any help event. Floor: nominations' reciprocity minus help events' < 0 at 3 SE (SIG base). Readout:
      M4_reciprocity [[sealed], [sealed]] and M4_density [[sealed], [sealed]] (not among the 33): inside its band CANDIDATE FIX (reading),
      toward it PARK, away TESTED: DISFAVOURED.
  summer/measurement-artefact: switch = P13 read test-dated: form 1301 30 school days before the break against form
      1301 30 school days after it (form 1302 after it reported), over the spring SD. Floor: dated minus immediate > 0
      at 3 SE (the rival's effect: measured loss exceeds one form given at the break). Readout: P13 [.05, .35]:
      further out TESTED: DISFAVOURED, into it CANDIDATE FIX, otherwise PARK.
  estimation/class-prior (CP: g's prior mean = the class mean of the calibration cohort's g, empirical Bayes),
  estimation/per-learner-dynamics (PL: a practice-slope multiplier per learner from {.5, .75, 1, 1.33, 2}, chosen on
      its first half, penalty 2 (ln s)^2, scored on its second half), estimation/nonlinear-link (NL: s -> s + k s^3, k
      on the calibration cohort from {-.02 ... .04}), estimation/low-dimensional-state (LD: the rival is E3's own form;
      the challenger adds a day state, w x the mean residual earlier that day, w from {0, .5, 1, 2}). The audit's "the
      world needs nothing new" is tested, not assumed: the floor worlds plant the structure each form assumes (WP_CP
      START_H .6, classes then differ in starting level; WP_PL RATE_B .75; the base for NL, whose response is a
      known-state mixture; WP_LD DAILY_SD .9), and the base world's ICC of starting level by class, SD of log rate and
      class variance of g are reported. Floor: the form's gain clear at 3 SE on its floor world (LL_cold for CP,
      LL_late for PL, LL_all for NL and LD). Then on the base world: a clear gain CANDIDATE FIX (E3 form), a clear
      loss TESTED: DISFAVOURED (on the E3 feed), neither PARK; for LD a clear gain of the challenger is TESTED:
      DISFAVOURED for the rival. EVA, KA and the 33 cannot see an estimator form: no readout reads E3, because the
      simulated platform does not act on the estimate; no evaluator design advice depends on it. Advice that
      would (mastery claims, the next item) needs the loop closed. WN_NL (USE_KNOWN 0) is reported beside.
  By-construction claims (EVA and KA never call the reading statistics; nothing in the evaluator, the known-answer
  battery, patterns.py or explore_selfconcept.py imports the estimator) are checked by search and reported.
A3.5 FLOORS OF THE INSTRUMENTS, before any rival is read: null edit = head (digest, seed 0) on SIG, TGTX, E3F, EVA, KA;
  filter_x off equals estimator.run_filter in P, m and v (every E3F job); SIG plant FLOOR_FRAC .1 must read
  P13_summer_loss + at 3 SE; SIG inert PLANT_DRAW flags at most 3 of the SIG signature keys at 3 SE (chance about 1.3
  of 22). A failing SIG floor makes every SIG floor SIGNATURE UNRESOLVED (NOT READ).
A3.6 RUN PLAN: spent seeds 0-3; one worker at nice 10 (another agent holds one; the cap is 3). Timing probes and smoke
  runs before this was committed: patterns.main at N 600 took 150 s; smoke runs at N 400 (SIG), 300 (TGTX) and 200
  (E3F) on seed 0 checked the code paths (filter_x off identical) and printed seed-0 base values of the X_ readings,
  one of them the nominations-minus-help reciprocity (-.32 at N 400); no rival was run and no rule here changed after.
  Estimate: SIG about 140 s x 92 jobs, TGTX about 3 min x 8, EVA and KA 10 jobs, E3F about 45 s x 21: about 4.5 h.
  CUT RULE: after the floor stage, if the measured times project the rest past 5 h, the SIG rival jobs drop to seeds
  0-2 (the base and the plants keep 0-3).
A3a (16 Nov, after the floor stage started and before any report or rival floor was read). CLAUDE.md's wiki rule:
  B2's printed size (.80; known_answers.PUBLISHED) came from learning-wiki pages (evaluator/TEST-CASES-CANDIDATES.md:
  Rohrer & Taylor 2007, 10.1007/s11251-007-9015-8, 74% vs 49%; Cepeda et al. 2008, d 1.1). Neither primary could be
  read from this session (the hosts holding the full texts are outside its network allowance). The size is therefore
  marked "wiki-sourced, unverified" and its spread doubled (sqrt(.30^2 + .25^2) x 2 = .78) in the size check; the sign
  rule is unchanged. B5's and B7's sources (Taylor & Rohrer 2010; Kornell, Hays & Bjork 2009) enter only as directions.
A3.7 OUTPUT: out/rival-screen/amend3.json (every floor, the 8 switches' readouts, the classes of all 42) and table.md,
  regenerated by `missing_switches.py report` from screen.json and amend3.json. Fix-queue rows are added for each switch
  built here, each NOT YET EXPRESSIBLE switch and each SIGNATURE UNRESOLVED readout.

OUTPUT: diag/out/rival-screen/screen.json (every number above, per rival), floor.json, table.md (the ranked table:
rival, what it moves, sign probability change on advice, known-answer movement, target movement, class).

    python3 diag/rival_screen.py setup     # freeze the clone and apply the floor edits
    python3 diag/rival_screen.py floor     # F0-F3 -> out/rival-screen/floor.json
    python3 diag/rival_screen.py run       # every rival, every readout (resumable)
    python3 diag/rival_screen.py report    # screen.json, table.md
Scratch: $RSCREEN_SCRATCH (required). At most 2 worker processes at nice 10, one BLAS thread each.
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
OUT = HERE / "out" / "rival-screen"
SEEDS = (0, 1, 2, 3)
WORKERS = 2
N_EVA = 400
K = 3.0

RIVALS = {
    "coupling/no-intrinsic-growth": {"set": {"R_INTRINSIC": 0.0}},
    "effort/no-rate-drift": {"set": {"DRIFT_SD": 0.0}},
    "effort/short-day-state": {"set": {"STATE_HL_SHORT": 0.3}},
    "load/extraneous-design": {"set": {"EXT_ALL_ROUTES": 1}},
    "memory/power-no-floor": {"set": {"MEM_FLOOR": 2, "MEM_C": 1.0}},
    "memory/storage-retrieval": {"set": {"MEM_SAV": 1, "SAV_K": 1.0}},
    "memory/interference": {"set": {"MEM_INTF": 1, "INTF_WG": 1.0}},
    "spacing/v7f-deficient-processing": {"set": {"SP_G": 0.15, "SP_T": 10.0}, "override": ["SPACE_RULE=v7f"]},
    "spacing/m1f-failure-as-study": {"set": {"M1F": 1, "EPS_F": 0.15}},
    "spacing/forgetting-only": {"override": ["SPACE_RULE=none"]},
    "item-memory/none": {"set": {"MEM_FAST": 0.0, "MEM_DUR": 0.0}},
    "response/common-rate": {"set": {"RATE_COMMON": 1}},
    "observation/2pl-items": {"set": {"OBS_2PL": 1}},
    "value/R1-slow-consolidation": {"set": {"V8F_AF": 2, "V8F_HA": 36.0}},
    "value/R3-realism-rises": {"set": {"V8F_AF": 4, "V8F_SIG_NU": 0.036}},
    "lesson/curriculum-ceiling": {"set": {"CURRIC_LESSON": 1}},
    "chunking/none": {"set": {"DISC_H0": 0.0}},
    "transfer/no-span": {"set": {"NOTICE_0": 50.0}},
    "discrimination/spacing-only": {"set": {"DISC_G": 0.0}},  # the 1.0 form (IL_D1 0) only; on the D0063 base see emulator/ensemble_switches.py SWITCHES_D1
    "discrimination/none": {"set": {"SIM_MAX": 0.0}},
    "known-state/logistic-only": {"set": {"USE_KNOWN": 0}},
    "familiarity/none": {"set": {"FAM_REC": 0.0}},
    "options/misconception-only": {"set": {"USE_ELIM": 0}},
    "goals/no-harvest-link": {"set": {"HARV_WA": 0.0, "HARV_PAP": 0.0, "HARV_MAP": 0.0}},
    "gaming/hard-item": {"set": {"GAME_HARD": 1.0}},
    "attribution/error-run-quitting": {"set": {"Q_AB": 0.0, "Q_RUN": round(math.log(1.175), 3)}},
    "belonging/standing-only": {"set": {"BS_TEACH": 0.0, "BS_PEER": 0.0, "BS_STEREO": 0.0}},
    "belonging/none": {"set": {"BEL_SKIP": 0.0, "PROT_K": 0.0}},
    "peers/teacher-only": {"set": {"PEER_SHARE": 0.0}},
    "discussion/confidence-only": {"set": {"ARG": 0.0}},
    "parental/none": {"set": {"PARENT_HELP": 0.0}},
    "summer/use": {"set": {"SUMMER_USE": 1, "US_RATE": 4.0, "US_G": 0.05}},
}
IS_BASE = {"value/R0-status-quo": "V8F_AF 0 is the world.py default",
           "attribution/mindset-mediator": "no parameters; the audit: this is the current form"}
# Amendment 3: these 8 lacked a switch (a discovery, not an exclusion); built and run in missing_switches.py.
NOT_WORLD = {k: "missing reading switch (an alternative reading of a simulator statistic); built under Amendment 3" for k in (
    "self-concept/suppression-artefact", "value/R4-reliability", "peers/nominations-not-help",
    "summer/measurement-artefact")}
NOT_WORLD.update({k: "missing estimator form (a clone of E3's filter) and an untested claim that the world holds its "
                     "structure; built under Amendment 3" for k in (
    "estimation/low-dimensional-state", "estimation/per-learner-dynamics", "estimation/nonlinear-link",
    "estimation/class-prior")})
PLANTS = {"PLANT_RESTUDY": {"set": {"PLANT_RESTUDY": 1.0}}, "PLANT_KC": {"set": {"KC_HALF": 97.5}}, "PLANT_FLOOR": {"set": {"FLOOR_FRAC": 0.1}},
          "PLANT_DRAW": {"set": {"PLANT_DRAW": 1}}}
EDITS = [
    ("world.py", "GAME_HARD = 0.0\n",
     "GAME_HARD = 0.0\n# Rival-screen floor plants (diag/rival_screen.py; 0 = off = HEAD): PLANT_RESTUDY scales restudy's "
     "component gain by 1 - PLANT_RESTUDY;\n# PLANT_DRAW 1 takes one extra draw at the start of build() (a reshuffled "
     "world, no mechanism changed).\nPLANT_RESTUDY, PLANT_DRAW = 0.0, 0\n"),
    ("world.py", "    w.theta[idx, k] += FAIL_LEARN * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - "
                 "w.theta[idx, k] / L[idx, k])\n",
     "    w.theta[idx, k] += FAIL_LEARN * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - "
     "w.theta[idx, k] / L[idx, k]) * (1 - PLANT_RESTUDY)\n"),
    ("world.py", "    rng = np.random.default_rng(seed)\n    n = N_LEARNERS\n",
     "    rng = np.random.default_rng(seed)\n    if PLANT_DRAW:\n        rng.random()\n    n = N_LEARNERS\n"),
]


def defnull_spec():
    """Every rival constant at its own world.py default, through the same set path (F0)."""
    import ast
    src = (WM / "world.py").read_text()
    tree = ast.parse(src)
    vals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                names = [t] if isinstance(t, ast.Name) else (list(t.elts) if isinstance(t, ast.Tuple) else [])
                vs = [node.value] if isinstance(t, ast.Name) else (list(node.value.elts) if isinstance(node.value, ast.Tuple) else [])
                for n_, v_ in zip(names, vs):
                    if isinstance(n_, ast.Name):
                        try:
                            vals[n_.id] = ast.literal_eval(v_)
                        except Exception:
                            pass
    env_defaults = {"MEM_FLOOR": 0, "MEM_C": 1.0, "MEM_SAV": 0, "SAV_K": 1.0, "MEM_INTF": 0, "INTF_WG": 1.0}
    vals.update(env_defaults)
    s, ov = {}, []
    for r in RIVALS.values():
        for k in r.get("set", {}):
            s[k] = vals[k]
        for o in r.get("override", []):
            name = o.split("=")[0]
            ov.append(f"{name}={vals[name]}")
    return {"set": s, "override": sorted(set(ov))}


# ------------------------------------------------------------------------------------------------ job side
def _install_spec(W, spec):
    for k, v in spec.get("set", {}).items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    for o in spec.get("override", []):
        k, v = o.split("=")
        assert getattr(W, k) == type(getattr(W, k))(v), f"override {k} did not take"


def readout_eva(root, spec, seed, params):
    """Run 4's evaluator job at the centre: R5, then the rival (OVERRIDE at import, set after), each levers world on top."""
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    os.environ["OVERRIDE"] = ",".join([V2.R5] + list(spec.get("override", [])))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    import emulator as V1
    _install_spec(W, spec)
    levers = C.load_levers()
    n = int(params.get("n", N_EVA))
    restore = {}

    def install(world_name, n_, levers_, product_safe=False, seed_=None):
        ws = levers_["worlds"][world_name]
        assert not ws.get("coupling_switch") and not ws.get("switch") and not product_safe, world_name
        for k, v in (ws.get("set") or {}).items():
            restore.setdefault(k, getattr(W, k))
            setattr(W, k, type(getattr(W, k))(v))
            assert getattr(W, k) == type(getattr(W, k))(v), k
        W.N_LEARNERS = n
        WA.install_hints_switch(W)
        return W

    E.install = install
    raw, out = {}, {}
    for design_, world_name in V1.RUNS_NEEDED:
        plan_ = C.compile_design(C.load_spec(root / "evaluator" / "designs" / f"{design_}.yaml"), levers)
        r = (E.run_facts if plan_["engine"] == "facts" else E.run_component)(plan_, world_name, seed, levers)
        raw[f"{design_}|{world_name}"] = r
        with np.errstate(all="ignore"):
            out[f"{design_}|{world_name}"] = V1._summarise(r)
        for k, v in restore.items():
            setattr(W, k, v)
        restore.clear()
    return {"stats": V1._eval_vector(out), "digest": _digest(raw)}


def readout_ka(root, spec, seed, params):
    """known_answers.battery_job at C0 with the rival on top: one warm world, every B1-B8 arm on a branch. The battery
    procedure and its summary are clone_lab's (ka_component_battery, known_answers.summarise_battery; fix-queue row 165:
    this was a second copy); the rival's install and this readout's record shape (stats = the summary, digest over
    {masks, res}) are kept, so the screen's records read as before."""
    import numpy as np
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL = _clone_lab()
    _install_spec(W, spec)
    levers = C.load_levers()
    W.N_LEARNERS = int(params.get("n", N_EVA))
    WA.install_hints_switch(W)
    plans = {k: C.compile_design(v, levers) for k, v in params["specs"].items()}
    masks, res = CL.ka_component_battery(W, E, plans, seed)
    summ = CL.known_answers_module().summarise_battery({"masks": masks, "res": res})
    return {"stats": summ, "digest": _digest({"masks": {k: np.asarray(v) for k, v in masks.items()}, "res": res})}


def _clone_lab():
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.pop(0)
    return CL


def _digest(obj):
    return _clone_lab().digest(obj)


# ------------------------------------------------------------------------------------------------ parent side
def _lab():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("RSCREEN_SCRATCH")
    assert scr, "set RSCREEN_SCRATCH"
    return Lab(Path(scr) / "lab"), Readout


def _ka_specs():
    os.environ.setdefault("KA_SCRATCH", os.environ["RSCREEN_SCRATCH"] + "/ka-unused")
    sys.path.insert(0, str(HERE))
    import known_answers as KA
    sys.path.pop(0)
    return KA


def readouts():
    lab, Readout = _lab()
    KA = _ka_specs()
    specs = {k: v for k, v in KA.SPECS.items() if k != "B9"}
    return {"EVA": Readout.custom("rival_screen:readout_eva", {"n": N_EVA}, name="eva-n400"),
            "KA": Readout.custom("rival_screen:readout_ka", {"n": N_EVA, "specs": specs}, name="ka-c0-n400"),
            "TGT": Readout.targets(1500)}


def spec_name(rid):
    return rid.replace("/", "__")


def setup():
    lab, _ = _lab()
    lab.freeze()
    lab.apply_edits(EDITS, label="rival-screen floor plants")
    for rid, s in RIVALS.items():
        lab.add_spec(spec_name(rid), s)
    for p, s in PLANTS.items():
        lab.add_spec(p, s)
    lab.add_spec("DEFNULL", defnull_spec())
    print("frozen at", lab.meta["commit"])


def jobs(lab, rd, tree, name, seeds):
    return [lab.job(rd, tree, name, s, pythonpath=[str(HERE)]) for s in seeds]


def runall(lab, js, label):
    t0 = time.time()
    r = lab.run(js, workers=WORKERS, nice=10, quiet=True)
    print(f"{label}: {r['done']} done, {len(r['failed'])} failed in {time.time() - t0:.0f} s", flush=True)
    for f in r["failed"]:
        print("  FAILED", f, flush=True)
    return r


# ----- statistics
def tprob_pos(vals):
    import numpy as np
    from scipy import stats
    v = np.asarray(vals, float)
    v = v[np.isfinite(v)]
    if len(v) < 2:
        return float("nan")
    se = v.std(ddof=1) / math.sqrt(len(v))
    if se == 0:
        return 1.0 if v.mean() > 0 else (0.0 if v.mean() < 0 else 0.5)
    return float(1 - stats.t(df=len(v) - 1, loc=v.mean(), scale=se).cdf(0))


def interval(vals):
    import numpy as np
    from scipy import stats
    v = np.asarray(vals, float)
    m = float(v.mean())
    se = float(v.std(ddof=1) / math.sqrt(len(v)))
    q = float(stats.t.ppf(.975, len(v) - 1))
    return {"mean": m, "se": se, "ci95": [m - q * se, m + q * se]}


def clear(vals, k=K):
    if str(WM) not in sys.path:
        sys.path.insert(0, str(WM))
    from lab.clone_lab import paired_sign
    return paired_sign(vals, k=k)["sign"]


def eva_compare(base, riv):
    """base, riv: {seed: {E: value}}; returns per comparison graded numbers and flags."""
    seeds = sorted(set(base) & set(riv))
    out, flags, sizes = {}, [], []
    for c in ["E1", "E2", "E3", "E6", "E7", "E8", "E9", "E10", "E4", "E5", "E11", "E12", "E13"]:
        b = [base[s][c] for s in seeds]
        r = [riv[s][c] for s in seeds]
        d = [x - y for x, y in zip(r, b)]
        pb, pr = tprob_pos(b), tprob_pos(r)
        row = {"base": interval(b), "rival": interval(r), "change": interval(d) if any(d) else {"mean": 0.0, "se": 0.0,
               "ci95": [0.0, 0.0]}, "p_pos_base": pb, "p_pos_rival": pr, "identical": b == r}
        if c in ("E4", "E5", "E11", "E12", "E13"):
            row["level_only"] = True
        else:
            sg = clear(d) if any(d) else "0"
            row["change_sign_k3"] = sg
            dp = pr - pb
            if abs(dp) >= .5 and sg == ("+" if dp > 0 else "-"):
                flags.append(f"ADVICE {c}")
            elif sg != "0" and row["base"]["mean"] != 0:
                ratio = row["rival"]["mean"] / row["base"]["mean"]
                row["ratio"] = ratio
                sizes.append(f"SIZE {c} (x{ratio:.2f})")
        out[c] = row
    return out, flags, sizes


def ka_compare(KA, base, riv):
    """base, riv: {seed: summary}; known_answers.contrast per seed set, then paired change in g."""
    seeds = sorted(set(base) & set(riv))
    out, flags, away = {}, [], []
    for c in [c for c in KA.CONTRASTS if c[1] != "B9"]:  # B9 is the fact engine, not run (docstring)
        cid, exp = c[0], c[6]
        rb = [{"summary": base[s]} for s in seeds]
        rr = [{"summary": riv[s]} for s in seeds]
        cb, cr = KA.contrast(rb, c), KA.contrast(rr, c)
        # per-seed g: D over the pooled SD, as known_answers.contrast computes it
        gsb = [_g1(KA, x, c) for x in rb]
        gsr = [_g1(KA, x, c) for x in rr]
        dg = [y - x for x, y in zip(gsb, gsr)]
        ub = KA.unc(cb["D"], cb["se"], cb["g"], cb["se_g"], len(seeds), exp, KA.PUBLISHED.get(cid))
        ur = KA.unc(cr["D"], cr["se"], cr["g"], cr["se_g"], len(seeds), exp, KA.PUBLISHED.get(cid))
        row = {"base": {k: cb[k] for k in ("D", "se", "g", "se_g", "sign", "verdict")},
               "rival": {k: cr[k] for k in ("D", "se", "g", "se_g", "sign", "verdict")},
               "change_g": interval(dg) if any(dg) else {"mean": 0.0, "se": 0.0, "ci95": [0.0, 0.0]},
               "p_expected_base": ub.get("p_expected"), "p_expected_rival": ur.get("p_expected"),
               "identical": gsb == gsr}
        sg = clear(dg) if any(dg) else "0"
        row["change_sign_k3"] = sg
        if cid in KA.REPORTED_ONLY:
            row["reported_only"] = True
            out[cid] = row
            continue
        if "z_from_published" in ub:
            zb, zr = ub["z_from_published"], ur["z_from_published"]
            row.update({"z_base": zb, "z_rival": zr})
            dz = abs(zr) - abs(zb)
            if sg != "0" and abs(dz) >= .5:
                (flags if dz < 0 else away).append(f"KA-{'TOWARD' if dz < 0 else 'AWAY'} {cid} (|z| {abs(zb):.2f} -> {abs(zr):.2f})")
        else:
            pb, pr = ub.get("p_expected"), ur.get("p_expected")
            if sg != "0" and pb is not None and pr is not None and abs(pr - pb) >= .5:
                (flags if pr > pb else away).append(f"KA-{'TOWARD' if pr > pb else 'AWAY'} {cid} (P(exp) {pb:.2f} -> {pr:.2f})")
        out[cid] = row
    return out, flags, away


def _g1(KA, rec, c):
    import numpy as np
    cid, d, x, y, key, grp, exp, band = c
    s = rec["summary"][d]

    def dd(g):
        return s[x][f"{key}|{g}"][0] - s[y][f"{key}|{g}"][0]

    def sd(g):
        return np.sqrt((s[x][f"{key}|{g}"][1] + s[y][f"{key}|{g}"][1]) / 2)
    if grp == "t3-t1":
        v, sdv = dd("t3") - dd("t1"), (sd("t3") + sd("t1")) / 2
    else:
        v, sdv = dd(grp), sd(grp)
    return float(v / sdv) if sdv > 0 else 0.0


def tgt_compare(lab, rd, name, seeds):
    if str(WM) not in sys.path:
        sys.path.insert(0, str(WM))
    from lab.clone_lab import side_effects, fit_config_bands, WMREL
    h = {r["seed"]: r["stats"] for r in lab.load(rd, "head", "base", SEEDS)}
    e = {r["seed"]: r["stats"] for r in lab.load(rd, "edit", name, seeds)}
    bands = fit_config_bands(lab.dir / "head" / WMREL)
    rep = side_effects(h, e, bands=bands)
    moved, inn, away = [], [], []

    def dist(x, b):
        return max(b[0] - x, 0.0, x - b[1])
    for k, r in rep["rows"].items():
        if r["identical"] or not math.isfinite(r["change"]):
            continue
        if abs(r["change"]) > r["head_seed_sd"] and abs(r["change"]) >= K * r["paired_se"]:
            moved.append(f"{k} ({r['sign']})")
            if k in bands:
                dh, de = dist(r["head"], bands[k]), dist(r["edit"], bands[k])
                if dh > 0 and de == 0:
                    inn.append(k)
                elif de > dh:
                    away.append(k)
    return {"side_effects": rep, "MOVED": moved, "IN": inn, "AWAY": away,
            "loose_moved_beyond_seed_sd": rep["moved_beyond_seed_sd"]}


def _stats(lab, rd, tree, name, seeds):
    return {r["seed"]: r["stats"] for r in lab.load(rd, tree, name, seeds)}


def _dig(lab, rd, tree, name, seed):
    r = lab.load(rd, tree, name, [seed])
    return r[0]["digest"] if r else None


# ----- commands
def floor():
    lab, _ = _lab()
    KA = _ka_specs()
    R = readouts()
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    js = []
    for k, rd in R.items():
        js += jobs(lab, rd, "head", "base", SEEDS) + jobs(lab, rd, "edit", "base", [0]) + jobs(lab, rd, "edit", "DEFNULL", [0])
    runall(lab, js, "base + null")
    tbase = time.time() - t0
    js = []
    for k in ("EVA", "KA"):
        js += jobs(lab, R[k], "edit", "PLANT_RESTUDY", SEEDS) + jobs(lab, R[k], "edit", "PLANT_DRAW", SEEDS)
    js += jobs(lab, R["TGT"], "edit", "PLANT_RESTUDY", [0]) + jobs(lab, R["TGT"], "edit", "PLANT_KC", SEEDS) \
        + jobs(lab, R["TGT"], "edit", "PLANT_FLOOR", SEEDS) \
        + jobs(lab, R["TGT"], "edit", "PLANT_DRAW", SEEDS)
    runall(lab, js, "plants")
    rec = {"label": "development evidence on spent seeds and targets", "commit": lab.meta["commit"],
           "seconds_base": round(tbase), "seconds_total": round(time.time() - t0)}
    f0 = {}
    for k, rd in R.items():
        f0[k] = {"head_eq_edit": _dig(lab, rd, "head", "base", 0) == _dig(lab, rd, "edit", "base", 0),
                 "defnull_eq_base": _dig(lab, rd, "edit", "DEFNULL", 0) == _dig(lab, rd, "edit", "base", 0)}
    rec["F0"] = {"readouts": f0, "verdict": "FLOOR PASS" if all(all(v.values()) for v in f0.values())
                 else "FLOOR FAIL: NOT READ"}
    # F1
    be, pe = _stats(lab, R["EVA"], "head", "base", SEEDS), _stats(lab, R["EVA"], "edit", "PLANT_RESTUDY", SEEDS)
    bk, pk = _stats(lab, R["KA"], "head", "base", SEEDS), _stats(lab, R["KA"], "edit", "PLANT_RESTUDY", SEEDS)
    ev, ef, es = eva_compare(be, pe)
    kv, kf, ka = ka_compare(KA, bk, pk)
    import numpy as np
    base_sd = float(np.std([be[s]["E3"] for s in SEEDS], ddof=1))
    eff = ev["E3"]["change"]["mean"]
    sys.path.insert(0, str(WM))
    from lab.clone_lab import plant_visible
    visible = plant_visible(eff, base_sd)
    h0, p0 = _stats(lab, R["TGT"], "head", "base", [0])[0], _stats(lab, R["TGT"], "edit", "PLANT_RESTUDY", [0])[0]
    t1 = {"identical_keys": sum(h0[k] == p0.get(k) for k in h0), "n_keys": len(h0)}
    f1_ok = "ADVICE E3" in ef and any(f.startswith("KA-TOWARD B1 ") for f in kf)
    rec["F1"] = {"E3": ev["E3"], "B1": kv["B1"], "eva_flags": ef, "ka_flags": kf, "ka_away": ka,
                 "plant_effect": eff, "resolution_base_seed_sd": base_sd,
                 "tgt_identical_keys_seed0": t1["identical_keys"], "tgt_n_keys": t1["n_keys"],
                 "verdict": ("PLANT TOO SMALL: NOT READ" if not visible else ("FLOOR PASS" if f1_ok else "FLOOR FAIL: NOT READ"))}
    # F2
    t2 = tgt_compare(lab, R["TGT"], "PLANT_KC", SEEDS)
    t2b = tgt_compare(lab, R["TGT"], "PLANT_FLOOR", SEEDS)
    rec["F2_first_plant_KC_HALF_97.5"] = {"MOVED": t2["MOVED"], "P13": t2["side_effects"]["rows"].get("P13_summer_loss"),
                                         "verdict": "FLOOR FAIL: NOT READ" if "P13_summer_loss (+)" not in t2["MOVED"] else "FLOOR PASS"}
    rec["F2"] = {"plant": "FLOOR_FRAC 0.1 (Amendment 1)", "MOVED": t2b["MOVED"],
                 "P13": t2b["side_effects"]["rows"].get("P13_summer_loss"),
                 "verdict": "FLOOR PASS" if "P13_summer_loss (+)" in t2b["MOVED"] else "FLOOR FAIL: NOT READ"}
    # F3
    de, dk = _stats(lab, R["EVA"], "edit", "PLANT_DRAW", SEEDS), _stats(lab, R["KA"], "edit", "PLANT_DRAW", SEEDS)
    _, e3f, e3s = eva_compare(be, de)
    _, k3f, k3a = ka_compare(KA, bk, dk)
    t3 = tgt_compare(lab, R["TGT"], "PLANT_DRAW", SEEDS)
    rec["F3"] = {"eva_flags": e3f, "eva_size": e3s, "ka_toward": k3f, "ka_away": k3a, "tgt_IN": t3["IN"],
                 "tgt_MOVED_noise_count": len(t3["MOVED"]), "tgt_MOVED": t3["MOVED"],
                 "tgt_loose_noise_count": len(t3["loose_moved_beyond_seed_sd"]),
                 "verdict_by_flag": {"ADVICE": "FLOOR PASS" if not e3f else "FLOOR FAIL: NOT READ",
                                     "KA": "FLOOR PASS" if not (k3f or k3a) else "FLOOR FAIL: NOT READ",
                                     "IN": "FLOOR PASS" if not t3["IN"] else "FLOOR FAIL: NOT READ"}}
    (OUT / "floor.json").write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(json.dumps({k: (v.get("verdict") or v.get("verdict_by_flag")) for k, v in rec.items() if isinstance(v, dict) and k != "F0" or k == "F0"},
                     indent=1))
    print("F3 noise:", rec["F3"]["tgt_MOVED"], "loose", rec["F3"]["tgt_loose_noise_count"], "time", rec["seconds_total"])


def run(names=None, tgt_seeds=SEEDS):
    lab, _ = _lab()
    R = readouts()
    names = names or list(RIVALS)
    js = []
    for rid in names:
        n = spec_name(rid)
        js += jobs(lab, R["EVA"], "edit", n, SEEDS) + jobs(lab, R["KA"], "edit", n, SEEDS) \
            + jobs(lab, R["TGT"], "edit", n, tgt_seeds)
    runall(lab, js, f"{len(names)} rivals")


def classify(ef, kf, inn, moved, ka_away, sizes):
    cls = []
    if ef:
        cls.append("ENSEMBLE")
    if kf or inn:
        cls.append("CANDIDATE FIX")
    if not cls:
        cls.append("PARK (equifinal)" if not (moved or ka_away or sizes) else "PARK (moves only away or sideways)")
    return " + ".join(cls)


def report(tgt_seeds=SEEDS):
    lab, _ = _lab()
    KA = _ka_specs()
    R = readouts()
    fl = json.loads((OUT / "floor.json").read_text())
    use = {"ADVICE": fl["F0"]["verdict"] == "FLOOR PASS" and fl["F1"]["verdict"] == "FLOOR PASS"
           and fl["F3"]["verdict_by_flag"]["ADVICE"] == "FLOOR PASS",
           "KA": fl["F0"]["verdict"] == "FLOOR PASS" and fl["F1"]["verdict"] == "FLOOR PASS"
           and fl["F3"]["verdict_by_flag"]["KA"] == "FLOOR PASS",
           "IN": fl["F0"]["verdict"] == "FLOOR PASS" and fl["F2"]["verdict"] == "FLOOR PASS"
           and fl["F3"]["verdict_by_flag"]["IN"] == "FLOOR PASS"}
    be, bk = _stats(lab, R["EVA"], "head", "base", SEEDS), _stats(lab, R["KA"], "head", "base", SEEDS)
    rows = {}
    for rid, s in RIVALS.items():
        n = spec_name(rid)
        re_, rk = _stats(lab, R["EVA"], "edit", n, SEEDS), _stats(lab, R["KA"], "edit", n, SEEDS)
        ka_na = "V8F_AF" in s.get("set", {})  # Amendment 2: the value forms exist only with V8F on (R5); KA runs at C0
        if len(re_) < len(SEEDS) or (len(rk) < len(SEEDS) and not ka_na):
            rows[rid] = {"spec": s, "missing": True}
            continue
        ev, ef, es = eva_compare(be, re_)
        kv, kf, ka = ka_compare(KA, bk, rk) if not ka_na else ({}, [], [])
        tg = tgt_compare(lab, R["TGT"], n, tgt_seeds)
        ef_c, kf_c, in_c = (ef if use["ADVICE"] else []), (kf if use["KA"] else []), (tg["IN"] if use["IN"] else [])
        dp = max(abs(v["p_pos_rival"] - v["p_pos_base"]) for c, v in ev.items() if not v.get("level_only"))
        dka = 0.0
        for c, v in kv.items():
            if v.get("reported_only"):
                continue
            if "z_base" in v:
                dka = max(dka, abs(v["z_base"]) - abs(v["z_rival"]))
            elif v["p_expected_base"] is not None and v["p_expected_rival"] is not None:
                dka = max(dka, v["p_expected_rival"] - v["p_expected_base"])
        rows[rid] = {"spec": s, "eva": ev, "ka": kv, "tgt": {k: tg[k] for k in ("MOVED", "IN", "AWAY", "loose_moved_beyond_seed_sd")},
                     "tgt_rows": {k: {x: r[x] for x in ("head", "edit", "change", "head_seed_sd", "paired_se", "identical")}
                                  for k, r in tg["side_effects"]["rows"].items()},
                     "flags": {"advice": ef, "size": es, "ka_toward": kf, "ka_away": ka, "tgt_in": tg["IN"],
                               "tgt_moved": tg["MOVED"], "tgt_away": tg["AWAY"]},
                     "max_dp_pos": dp, "max_ka_gain": dka,
                     "ka_note": "NOT APPLICABLE: V8F is off at C0, where world.py refuses V8F_AF != 0" if ka_na else None,
                     "class": classify(ef_c, kf_c, in_c, tg["MOVED"], ka, es)}
    def rank(r):
        x = rows[r]
        f = x.get("flags", {})
        return (-bool(f.get("advice")), -(x.get("max_dp_pos") or 0) if f.get("advice") else 0,
                -bool(f.get("ka_toward") or f.get("tgt_in")), -(x.get("max_ka_gain") or 0),
                -len(f.get("tgt_in", [])), -len(f.get("tgt_moved", [])))
    order = sorted(rows, key=rank)
    res = {"label": "development evidence on spent seeds and targets; a screen at the default model",
           "commit": lab.meta["commit"], "seeds": list(SEEDS), "tgt_seeds": list(tgt_seeds), "k": K, "floor_use": use,
           "is_base": IS_BASE, "not_world_setting": NOT_WORLD, "order": order, "rivals": rows}
    (OUT / "screen.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    write_table(res, fl)


def write_table(res, fl):
    L = ["# Rival screen: ranked table (development evidence, spent seeds and targets)", "",
         f"Seeds {res['seeds']} (targets {res['tgt_seeds']}), N 400 (EVA, KA) and 1500 (targets); flags at k = 3 paired SE. "
         f"Floor: F0 {fl['F0']['verdict']}, F1 {fl['F1']['verdict']}, F2 {fl['F2']['verdict']}, F3 {fl['F3']['verdict_by_flag']}.",
         "", "| # | rival | class | advice: largest change in P(+) [comparison, base -> rival] | known answers | targets (MOVED at 3 SE and > seed SD; IN band) |",
         "|---|---|---|---|---|---|"]
    for i, rid in enumerate(res["order"], 1):
        r = res["rivals"][rid]
        if r.get("missing"):
            L.append(f"| {i} | `{rid}` | MISSING RECORDS | | | |")
            continue
        ev = r["eva"]
        c = max((c for c in ev if not ev[c].get("level_only")), key=lambda c: abs(ev[c]["p_pos_rival"] - ev[c]["p_pos_base"]))
        adv = f"{ev[c]['p_pos_rival'] - ev[c]['p_pos_base']:+.2f} [{c}, {ev[c]['p_pos_base']:.2f} -> {ev[c]['p_pos_rival']:.2f}]"
        if r["flags"]["advice"]:
            adv += "; " + ", ".join(r["flags"]["advice"])
        if r["flags"]["size"]:
            adv += "; " + ", ".join(r["flags"]["size"])
        ka = ", ".join(r["flags"]["ka_toward"] + r["flags"]["ka_away"]) or (r.get("ka_note") or f"none (largest gain {r['max_ka_gain']:+.2f})")
        tg = r["tgt"]
        tgs = (", ".join(tg["MOVED"]) or "none") + (f"; IN: {', '.join(tg['IN'])}" if tg["IN"] else "") \
            + (f"; away: {', '.join(tg['AWAY'])}" if tg["AWAY"] else "")
        L.append(f"| {i} | `{rid}` | {r['class']} | {adv} | {ka} | {tgs} |")
    L += ["", "Not run: " + "; ".join(f"`{k}` (IS THE BASE: {v})" for k, v in res["is_base"].items()) + "; "
          + "; ".join(f"`{k}` (MISSING SWITCH: {v})" for k, v in res["not_world_setting"].items()) + "."]
    (OUT / "table.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else ""
    if cmd == "setup":
        setup()
    elif cmd == "floor":
        floor()
    elif cmd == "run":
        ts = tuple(int(x) for x in os.environ.get("RSCREEN_TGT_SEEDS", "0,1,2,3").split(","))
        run(a[1:] or None, tgt_seeds=ts)
    elif cmd == "report":
        ts = tuple(int(x) for x in os.environ.get("RSCREEN_TGT_SEEDS", "0,1,2,3").split(","))
        report(tgt_seeds=ts)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
