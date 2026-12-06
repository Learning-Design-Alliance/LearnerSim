"""
Single-mechanism test of ATTRIBUTION-PERSISTENCE (mechanisms.yaml: attribution-persistence) against its held-out target
AT4_r, with a refitted REVERSE-CAUSATION rival. PRE-REGISTRATION (written 11 Nov 2026 on branch
a working branch). Only the identity checks and the detection floor (section 8) have run, on spent seeds.
No counted job has run, and no value of AT4_r for any model has been computed, read or printed by this study.
The counted run waits for the main session's registration (section 11): `run` refuses without it.

Three questions, each with a verdict fixed below (section 7):
  Q1 Reproduction. Does the full model's AT4_r fall inside AT4_r's band, by the approved uncertainty design?
  Q2 Necessity. Does switching the attribution path off move AT4_r out of the band, downwards (signed)?
  Q3 Rival. Does a reverse-causation rival, refitted on TUNED targets only, reproduce AT4_r equally well?

Disclosures (before anything else).
  - Seen while writing (no AT4_r value): mechanisms.yaml lists AT4_r among attribution-persistence's passing targets
    (pass/fail only, an older base); targets.yaml records discriminating_staged "no_attribution -5.3" (a z, from
    discrimination_v2); an old a working note not in this repository line (1 Nov, an older base and the old band) says AT4 then sat "near its .05
    floor". None of these sets any number here, and none is a value under the current base and the re-derived band.
  - AT4_r has been used as a harm gate: earlier candidates (v8f r5; study pd points) were not adopted partly because
    they harmed AT4. The current base therefore carries a selection on AT4 (under its old band). A Q1 pass is
    consistency with a target that has influenced which model was kept, not an untouched prediction.
  - AT5_d independence (the mechanism dossier's open item, out/audit/mechanism-dossier-2026-11-11.md). AT5_d cites the
    same paper (Sisk et al. 2018, its meta-analysis 2, with Yeager et al. 2019); AT4_r cites meta-analysis [sealed] Checked:
    AT5_d is role held-out, "used in no fit record" (targets.yaml), and all 22 attribution constants are judgement
    constants with no fit record (constants.yaml; mechanisms.yaml support: sourced 0, fitted 0). So no constant was
    fitted to the shared paper and AT4_r stays held-out evidence. Two limits: AT5_d has also served as a harm gate
    (score.py's AT5 harm rule), the same selection caveat as above; and by UNCERTAINTY-DESIGN 7.1.6, AT4_r and AT5_d
    share a source and count as one source if both are ever put in the validation core.

Sources named here (cited for what each account is, never for a number in this design; read level as recorded):
  Sisk, Burgoyne, Sun, Butler & Macnamara (2018), Psychological Science 29(4), 549-571, doi 10.1177/0956797617739704
    (AT4_r's source; SECONDARY via K4 and the blind graders' FULL read).
  Claro, Paunesku & Dweck (2016), PNAS 113(31), 8664-8668, doi 10.1073/pnas.1608207113 (mindset varies with family
    income; the home common-cause rival R2; NOT READ in this session).
  Yeager et al. (2019), Nature 573, 364-369, doi 10.1038/s41586-019-1466-y (an intervention design: the direction test
    this study cannot do; AT5_d's source).


1. The mechanism, the statistic and the harness
-----------------------------------------------
Model (the full model): world.py defaults at the registered commit, OVERRIDE "patterns.HARNESS_1101=1,
patterns.HARNESS_1101B=1" (STATUS.md's current base), N 1,500.
Mechanism: after each outcome on self-directed practice, attribute() draws ability / effort-strategy / external from a
softmax whose ability logit carries -MS_W x mindset and whose effort logit carries +MS_W/2 x mindset (MS_W .6). A
failure put down to ability lowers self-concept (AB_BETA), raises performance-avoidance (AB_PAV) and helplessness
(HELP_TAU, lowering effort); effort-strategy lowers helplessness (EFF_TAU); external lowers value (EXT_VAL); the last
attribution feeds the quit logit through Q_AB (ability) beside the error run (Q_RUN).
Facts that shape the test (code read, world.py at writing):
  (a) w.mindset is drawn N(0, 1) at build, independent of prior attainment, and never updated.
  (b) attribute() is its ONLY consumer in world.py. So cutting MS_W, or every consequence of attribution, makes
      mindset inert, and AT4_r is then 0 in expectation by construction. The identity checks (section 8, FL0) verify
      this on worlds, not only by reading.
  (c) attribute() draws the same number of random numbers whatever mindset is, so under MS_W 0 any mindset vector gives
      a bit-identical world. One rival world per seed therefore serves every rival grid point (section 6).
Statistic: AT4_r = patterns.v6b_end's corr(w.mindset, post_maths): post_maths is patterns.py's main-stream maths test at
the end of the run (school day 360, two school years with the summer at 180). The counted value is the 10-seed mean.

Is the statistic direction-capable? NO. AT4_r is one concurrent Pearson correlation. It is symmetric in its two
variables and carries no time order, and its source (Sisk MA1) pools mostly concurrent correlations with no prior
control. The full model makes mindset independent of prior attainment by assumption (fact (a)); that assumption is not
observed. A world in which achievement forms mindset yields the same r at a matched loading. So this test CAN conclude:
(Q1) whether the full model's magnitude matches the band; (Q2) whether that magnitude depends, in the model, on the
attribution path (a model property, not evidence about children); (Q3) whether a rival in which mindset has no effect,
fitted without AT4_r, can produce the same magnitude (equifinality). It CANNOT conclude which way causation runs in
children. Section 8's FL2 reports, on planted worlds, which statistics could: an intervention on mindset (AT5-type), the
association of entry mindset with entry achievement, and achievement-predicted change in mindset; a prior-controlled
prospective correlation is not clean (FL2 result).


2. What would void the test (decided now)
-----------------------------------------
  V1 Any pinned file changes between the registration and the run: world.py, patterns.py, target_uncertainty.py,
     targets.yaml, this file (registration.json carries their sha256; `gate` checks before every phase), or the frozen
     helper rival_coupling_cc.py.
  V2 The identity checks fail at the registered commit (a new consumer of mindset, a hook that draws, a narrow switch
     that moves another constant).
  V3 Any held-out row read during the refit: refit job files may hold only TUNED keys (the job keeps no other key and
     deletes patterns.py's output); the auditor checks every refit file's keys.
  V4 Any AT4_r value of any arm computed or read before fit.json is written (the rival is chosen first), or by anyone
     before the registration.
  V5 A seed outside its set (asserted in every job), or any of 92-147 touched.
  V6 AT4_r's record (its band, clause grades or form in target_uncertainty --staged) changes after the freeze: the
     study is re-frozen before any run.
  V7 A phase incomplete (require_complete): no decision, no verdict.


3. The band and its grade
-------------------------
Record: target_uncertainty.py --staged (UNCERTAINTY-DESIGN.md 7, approved): AT4_r is an INTERVAL target, centre [sealed],
sd .01786 (the re-derived band [.16, .23], Sisk MA1 children r .19 [.16, .23], read as a 95% interval; the band_task
was written blind). The dir clause is graded FIRM (both blind graders; override recorded); band adequacy on the
LIVE band [0, inf) is admits-null, which is why the live record is direction-only. Tier: core-candidate. Age: ON.
Implausibility I = |mean - .195| / sqrt(.01786^2 + s^2/10), s = between-seed SD of the arm; cut 3 (UNCERTAINTY-DESIGN
7, item 3). With s about .025 the accepted region is about [.14, .25].
The registration must ADOPT the staged record (it applies "from the next registration"). If it does not, Q1 is the live
sign check only, and Q3 is uninformative (any rival loading above 0 passes a sign check): the main session must then
say so in the registration, and the verdicts carry "(live sign check only)".
Declared mismatch, printed not deciding: the model's mindset is latent; the source's scales have reliability about
.70-.80. Q1 is also printed with the model's r multiplied by sqrt(.70) and sqrt(.80). The registration may choose the
attenuated form as primary, BEFORE the run, by amendment; otherwise the unattenuated record decides.


4. Thresholds (all fixed now)
-----------------------------
  In band: I <= 3. Out of band: I > 3, with its side from the sign of (mean - .195).
  A move (Q2): paired z >= 3 on the 10 counted seeds, z = mean(full - arm) / (SD(full - arm) / sqrt 10), signed.
  Tuned-row match (Q3 refit): for every tuned row, I_rival <= max(3, I_base + 1) on the same seeds (section 6).


5. Arms (Q1 and Q2), all on counted seeds 148-157, paired (same seed, same code)
--------------------------------------------------------------------------------
  full       the full model (Q1).
  path_quit  Q_AB 0: an ability attribution no longer raises quitting. The narrowest switch for "attribution ->
             persistence", the mechanism's named path. PRIMARY for Q2.
  path_sc    AB_BETA, AB_PAV, HELP_TAU, EFF_TAU 0: attribution no longer moves self-concept, avoidance or effort.
  path_val   EXT_VAL 0: an external attribution no longer lowers value.
  bundle     consolidate.ABLATIONS no_attribution (the registered null_model): the six above plus Q_RUN (error-run
             quitting, which is not attribution at all). Its verdict always carries "bundle of seven constants, not
             specific to attribution-persistence" (the coordinator's point, 11 Nov).
  msw0       MS_W 0: mindset no longer enters attributions (attributions and all their consequences kept). Mindset's own
             input; reported. When the rival needs no refit (stage A GO) this arm IS the rival world, read with the
             original mindset (key AT4_r_inert_mindset), so no separate run is made.
Each narrow switch is installed in-process from this file (module constants; world.py is not edited) and checked to
change exactly its named constants and nothing else (check_narrow; selftest result below).
Predicted directions (written now): every arm lowers AT4_r (full - arm > 0). bundle and msw0 make mindset inert, so
their expected AT4_r is 0 (fact (b)); the three path arms split the full effect, and nothing here predicts how. A
path arm whose AT4_r stays in band says the mechanism carries AT4_r by another path, which is informative.


6. The rivals and the refit (Q3)
--------------------------------
R1 REVERSE CAUSATION (primary; decided by the main session, out/audit/core-candidates-2026-11-10.md, "Decision on
AT4_r's rival": "mindset is formed from their own success history (prior achievement and error runs feed mindset) and
has no causal effect on attributions or persistence"). Its state had not been implemented anywhere at writing (no
commit, no switch; checked: git log, a working note not in this repository, work queue*.md, mechanisms.yaml), so it is designed here and installed
from this file. THE MAIN SESSION SHOULD CONFIRM THAT THIS MATCHES WHAT IT INTENDED before registering.
  - MS_W = 0: mindset has no causal effect (fact (b): then nothing reads it).
  - A formation index S per learner: S_0 = z(latent maths level at day 0, mean theta / L over maths components); on each
    day with attributed maths outcomes, S += lambda (z(day's success share) - S), lambda = 1 - 2^(-1/H). Error runs
    enter through the success share. The recorder draws nothing and lives on the world object (branches copy it).
  - Measured mindset m = rho z(S) + sqrt(1 - rho^2) z(e), e = the world's own original mindset draw (inert under MS_W 0,
    so no new random number is drawn and the rival world equals the msw0 world at the same constants).
  - H in {inf, 180, 60, 20} attributed school days. H = inf freezes S at entry attainment: that is the COMMON-CAUSE /
    SELECTION version (mindset formed by prior attainment, nothing after), nested in R1.
R2 HOME COMMON CAUSE (secondary): m = rho z(h) + sqrt(1 - rho^2) z(e), static, MS_W 0. Why add it: the literature's
other main account of a mindset-achievement correlation is a third variable, family resources (Claro et al. 2016).
In this model h raises both entry level and growth (k_tilde, theta0), so R2, unlike R1 at H = inf, also produces a
prospective, prior-controlled correlation: it is the stronger rival for any future longitudinal test. Error-run-only
quitting (the decision's secondary comparison) keeps mindset inert, so for AT4_r it is a null, the same as the bundle
arm; it is not run separately.

The loading rho is NOT identified by any tuned target: no tuned row reads mindset (AT1-AT5 are all held-out; AT2_r is
diagnostic), and under MS_W 0 nothing in the world does. So rho cannot be refitted; the refit concerns only what MS_W 0
does to the tuned rows. Q3 therefore reports the REPRODUCTION SET: the grid points (rho in 0, .05, ..., 1; H as above;
R2 over rho) at which I <= 3. The set is reported, never used to pick a rival, and no rival is adopted from it. The
full model has no constant fitted to AT4_r either (MS_W is a judgement constant), but its value is a prediction at
fixed constants, while the rival's is a choice of an unidentified loading: the verdict says so.

Refit on TUNED rows only. Rows: the 19 tuned keys patterns.py computes that target_uncertainty --staged scores as
interval or direction (TUNED in the code). 12 tuned rows come from other harnesses (BF1_context, BF2_ratio, DC2_far,
DC2_gap, DC3_far_ratio, DC3_near_ratio, DC4_near_minus_far, DV1_r_maths_verbal, P2-SC, RE1, RE2, RE4_r) and are not
checked: disclosed, not claimed. Six contested tuned rows are not scored (target_uncertainty).
Match rule: per row, I_rival <= max(3, I_base + 1), seed means on the same seeds. A row the full model itself misses
cannot be held against the rival beyond the full model's own miss plus one unit; a row it meets the rival must meet
inside the cut. GO = every computable row matches.
  Stage A: the rival at base constants (MS_W 0, nothing else changed), full size, spent seeds 0-4, beside the full
    model on 0-4 (this harness, fresh runs). GO -> the rival is fitted at base constants (expected: MS_W 0 removes
    between-learner variance from the attribution logits and little else).
  Stage B (only if A fails): constants that can compensate for the lost attribution heterogeneity, box
    AB0 [-2, 0] (base -1; +-1 logit), EF0 [-1, 1] (base 0; +-1 logit), STYLE_GEN [.10, .95] (base .30; lower bound
    .30/3, the programme's box convention; upper bound sqrt(.3^2 + (1.5 x .6)^2) = .95, the style SD that would replace
    all the ability-minus-effort logit variance mindset carried: a definitional limit, not a fit).
    Round 1 (N 500, seed 0): maximin LHD of 24 points (generator 20261148) plus 6 held-out (20261149); the full model at
      N 500 on seeds 0-2. Ridge-quadratic emulators per row (rival_coupling_cc.emulate, imported, hash-checked), trusted
      at held-out R^2 >= .7. N 500 predictions are shifted by the full model's (full size - N 500) mean per row, and the
      N 500 seed variance is added to the emulator error (the size shift is not shown to transfer: decisions are taken
      at full size only). Excess = max over trusted interval rows of I_pred - max(3, I_base + 1). Pool: points with
      excess <= 0 (>= 8 needed), else the 200 least implausible; 8 maximin points (generator 20261150).
    Round 2 (full size, seeds 0-2): ranked by number of failing rows, then worst excess.
    Confirmation (full size, seeds 0-4): the best 2. GO as stage A. The chosen rival is the GO point with the smallest
      worst I_rival. Nothing held-out is read at any step (V3).
  No GO: "GO NOT FOUND UNDER THIS SEARCH (rival R1; tuned rows missed: ...)". It is a bounded-search result: 24 + 8 + 2
  points in a three-dimensional box cannot show that no rival fits. R2 shares R1's world and so its fit.
  fit.json (constants, rows, choice) is written BEFORE any counted job runs (V4).


7. Verdicts (exact strings; the code's q1_verdict, q2_verdict, q3_verdict, study_verdict; the selftest reaches each)
---------------------------------------------------------------------------------------------------------------------
Q1  REPRODUCED: AT4_r in band (full model; I = x)
    NOT REPRODUCED: AT4_r below band (full model; I = x)  |  NOT REPRODUCED: AT4_r above band (full model; I = x)
    Printed beside: the live sign check, and the attenuated sensitivity (section 3).
Q2  (one per arm; PRIMARY path_quit; the tag names the arm, the shift, z and I)
    NECESSARY (...)                       z >= 3, arm out of band below
    MOVED BUT IN BAND (...)               z >= 3, arm still in band
    MOVED PAST THE BAND (...)             z >= 3, out of band but above it (only if the full model sits above the band)
    OUT OF BAND WITHOUT A SIGNED SHIFT    |z| < 3 and out of band (the full model was out of band already)
    WRONG SIGN (...)                      z <= -3 (the arm raises AT4_r)
    NOT MOVED (...)                       |z| < 3, in band
    The bundle's tag always ends "bundle of seven constants, not specific to attribution-persistence".
Q3  (one each for R1 and R2)
    RIVAL REPRODUCES AT4_r EQUALLY WELL (<rival>; tuned rows matched; I <= 3 at k of n grid points; loading not
      identified by tuned rows)
    RIVAL DOES NOT REPRODUCE AT4_r (<rival>; tuned rows matched; min I over the grid x at <point>, <side> band)
    GO NOT FOUND UNDER THIS SEARCH (rival <rival>; tuned rows missed: ...)
Study:
    AT4_r DOES NOT SEPARATE attribution-persistence FROM reverse causation        (Q1 reproduced, R1 reproduces)
    AT4_r FAVOURS attribution-persistence OVER reverse causation ON THE PRE-STATED GRID (Q1 reproduced, R1 cannot)
    NO COMPARISON (full model not reproduced)
    NO COMPARISON (reverse-causation rival not fitted under this search)
A further outcome, INSTRUMENT FAILED (FL<n>), is reported instead of any verdict if a floor fails (section 8).
Stop (section 10) is a stop, not a verdict.
Priors (written now): Q1 REPRODUCED .55; Q2 path_quit NECESSARY .30, MOVED BUT IN BAND .45; bundle and msw0 NECESSARY
.90 given Q1 (by construction); Q3 R1 stage-A GO .75, GO NOT FOUND .10; R1 REPRODUCES given fitted .90 (r grows with rho
from 0; FL2 shows the target size is reachable in planted worlds, finite H only); R2 DOES NOT REPRODUCE .80 (FL2); study "DOES NOT SEPARATE" .50.


8. Detection floor and identity checks (spent seeds only; results in section 8b)
--------------------------------------------------------------------------------
FL0 Identity (N 500, spent seed 20, 30 school days; fresh process per case): (i) the recorder is read-only (full model
    with and without it: identical arrays); (ii) under msw0, under the rival install and under the bundle, permuting
    mindset leaves every world array identical (the bundle: except attr_counts and last_attr, bookkeeping read only
    through Q_AB, 0 there, and by patterns.py's AT1/AT2 readout); (iii) positive control: in the full model, permuting
    mindset changes the world. Plus check_narrow (each switch moves only its constants).
FL1 Can the design see an effect of the target's size, and fail to see one when it is absent? In the full model
    (N 1,500, the counted shape), plant a trait u (stream [seed, 4801]) that multiplies the learning rate by
    exp(gamma u - gamma^2/2), and a null trait u0 (stream [seed, 4802]) that does nothing. gamma* is set from a pilot
    (gamma .15 and .30, seeds 20-21) so that corr(u, post) is about .195; then seeds 22-27 at gamma*. The decision
    rule is applied at the counted size by resampling 10 of the 6 seeds (4,000 times).
    WHY NOT PLANT THROUGH ATTRIBUTIONS: a planted trait entering the attribution softmax with mindset's form is MS_W by
    another name, and calibrating it to r [sealed] would read off the full model's AT4_r, which this study must not read
    before its counted run. The instrument question (does r on this test at N 1,500 and 10 seeds land in the band when
    the true effect is band-sized, and fall below it when there is none) does not depend on the channel.
    Pass: planted mean within one target sd of .195; P(I <= 3) >= .80 for the planted trait; P(I > 3 and below) >= .95
    for the null trait (the "attribution off" reading); P(paired z >= 3) >= .95. Else INSTRUMENT FAILED (FL1).
FL2 Direction (post hoc in the FL1 worlds; no world feedback). Reverse plants with R1's form (every H) and R2's form,
    noise e from stream [seed, 4803] (never w.mindset). Reported: (i) the rho at which each reverse plant matches the
    forward plant's mean r, and the paired difference there (the statistic cannot tell them apart if it is about 0);
    (ii) whether each family can reach the target size at all (rho <= 1); (iii) direction diagnostics on latent
    readings: D1 = corr(trait at day 0, day-0 test); D2 = corr(day-180 test, trait change 180 -> 360) (0 exactly for a
    static trait); D3 = partial corr(trait at 180, day-360 test | day-180 test).
    FL2 decides nothing; it says what a direction-capable data test would have to measure. It fails (INSTRUMENT FAILED
    (FL2)) only if R1 cannot reach the target size at any rho for every H, in which case Q3's DOES NOT REPRODUCE
    would be an artefact of the formation index, not evidence.
FL3 The verdict machinery on synthetic inputs (selftest): every string, the reproduction set on a known curve, and an
    unreachable target.

8b. Results of the checks run before review (11 Nov 2026; spent seeds only; out/rival-attribution-rc/floor.json)
-------------------------------------------------------------------------------------------------------------------
FL0 PASS (selftest). Recorder read-only: 0 differing arrays. Mindset inert under msw0 and the rival install: 0; under
    the bundle: only attr_counts and last_attr (bookkeeping, as stated). Positive control: permuting mindset in the full
    model changes 35 arrays in 30 days. check_narrow: path_quit moves only Q_AB; path_sc only AB_BETA, AB_PAV, EFF_TAU,
    HELP_TAU; path_val only EXT_VAL; msw0 only MS_W; bundle exactly its seven.
FL1 PASS. Pilot slope 1.15 r per unit gamma; gamma* .169. Seeds 22-27: planted trait mean r .180 (per-seed SD .027),
    within one target sd of .195; at 10 seeds P(I <= 3) 1.00. Null trait mean r -.024 (SD .025): P(out of band, below)
    1.00. P(paired z >= 3) 1.00. The instrument sees an effect of the target's size and rejects its absence, signed.
    The per-seed SD (about .025) is what section 3's accepted region assumed.
FL2 (decides nothing; FL2 did not fail):
    - The forward plant reads D1 -.003, D2 0 (static), D3 .075.
    - R1 with H = inf (entry common cause) CANNOT reach the target size: max mean r .100 at rho 1. R2 (home) cannot
      either: max .100. So in this model a static formation from entry attainment or from home is too weakly related
      to the day-360 test to mimic r .195; only a mindset that keeps tracking success can.
    - R1 with updating reaches it: H 180 at rho .23 (paired difference from the forward plant +.014, z +0.9), H 60 at
      rho [sealed] ([sealed], z [sealed]), H 20 at rho [sealed] ([sealed], z [sealed]). At a matched loading the AT4_r-shaped statistic does not
      tell forward from reverse: confirmed, as section 1 states.
    - Direction diagnostics at the matched loadings: D1 (entry association) .14 / .11 / .11 for H 180 / 60 / 20 against
      about 0 forward; but the forward model's 0 is its own assumption (fact (a)). D2 (achievement -> later mindset
      change) +.57 at H 180 but -.02 at H 60 and -.10 at H 20 (regression to the mean in a short-memory index): not a
      clean signature. D3 (prior-controlled prospective) .007 / .037 / .048 against .075 forward: it shrinks under
      reverse causation but does not vanish, so it is not clean either.
    - Consequence for Q3 (written before any counted value): R1's reproduction set, if not empty, will consist of
      updating formations (finite H); R2 is expected not to reproduce. A direction-capable real-data test needs an
      intervention on mindset (AT5-type, Yeager 2019), not any of the correlational diagnostics above.
Lean floor world: about 42 s at N 1,500 (no harness). Seed scan for 148-177: 0 out/ file names, 0 "seed" fields, 0
reservations in QUEUE, NOW, PREREGISTRATION, work queue*.md (STATUS and TRIAGE-LOG matches were values, not seeds).


9. Seeds
--------
  148-157   counted: every arm and the rival world, paired (10 seeds). Reserved by this registration.
  158-177   reserved for this study; unused. Usable only to re-run a voided or incomplete counted phase, by a recorded
            decision of the main session, never to add seeds after a result is seen.
  0-4       refit (stage A; base; round 2 on 0-2; confirmation) and the stage-B N 500 base (0-2), screen (0). Spent.
  20-27     identity (20), floor pilot (20-21), floor (22-27). Spent.
  92-147    never touched (other studies). Every job asserts its seed set.
Checked at writing: 148-177 appear in no out/ file name (-sNN / seedNN) and in no QUEUE, NOW, STATUS, TRIAGE-LOG,
work queue*.md or PREREGISTRATION.md seed reservation (section 8b records the check).


10. Compute budget and stop rule
--------------------------------
Measured unit costs on this machine (nice 15, one core each): full-size patterns.py job about 6 core-min (340 s in
discrimination_v2's base runs); N 500 about 2.5; lean floor world: section 8b.
  stage A: 10 full                                        60 core-min
  stage B (only if A fails): 30 N 500 + 3 N 500 base      85
                             24 full (round 2)           144
                             4 full (confirmation 3-4)    24
  counted: 5 arms x 10 + rival 10 (+ msw0 10 if refit)   360-420
  total about 420 core-min (stage A GO) to 730 (stage B), 3.5-6.1 h on 2 workers.
HARD STOP: 7 h of wall time from the first job (markers/start, written once, read on every resume). At the stop live
jobs are killed and the study reports no verdict; a further run needs the main session's recorded decision. Jobs are
resume-safe (a finished job's .json is never re-run); each phase must be complete before its decision (V7).
Workers: 2, nice 15, OMP threads 1. Raw run files in out/rival-attribution-rc/runs/ (gitignored); aggregates only
(fit.json, RESULT.json, floor.json, gate-*.json) are committed.


11. Registration (the main session) and what it must confirm
-------------------------------------------------------------
The counted run starts only when out/rival-attribution-rc/registration.json exists, written by the main session, with
"sha256" for each of world.py, patterns.py, target_uncertainty.py, targets.yaml and rival_attribution_rc.py at the
registered commit, and its decisions on:
  (a) R1 matches the reverse-causation rival it intended (section 6), or an amendment that changes it;
  (b) the staged AT4_r record is adopted (section 3), and the unattenuated form is primary;
  (c) seeds 148-177 recorded in a working note not in this repository's seed line;
  (d) the selftest re-run at the registered commit passes (identity checks on the then-current world.py).
Outputs: aggregates in out/rival-attribution-rc/, a README section, a entry. No corpus is read,
nothing unpublished is read, and no construct is coded by a model.
"""
AMENDMENT_1 = """
AMENDMENT 1 (11 Nov 2026; before the freeze; no counted job run). From reviews/2026-11-11-adversary-rival-attribution-rc.md
(cross-family). Wherever it conflicts with the docstring, this wins. Taken:
(1) Necessity only after reproduction. q2_verdict's NECESSARY now needs Q1 REPRODUCED; otherwise the same reading is
    "MOVED, FULL MODEL NOT REPRODUCED (...)". (The review: NECESSARY could print when the full model missed.)
(2) msw0 and the bundle are wiring checks. Both make mindset inert by construction (fact (b)), so their verdict tags end
    "mindset inert by construction: a wiring check, not evidence". The evidential Q2 arms are the three path switches,
    path_quit primary. The bundle also keeps "bundle of seven constants, not specific to attribution-persistence".
(3) Q3's wording. "RIVAL REPRODUCES AT4_r EQUALLY WELL" becomes "RIVAL REPRODUCES AT4_r EQUALLY WELL AT SOME LOADING
    (...; a reproduction set, not a prediction: the loading is not identified by tuned rows)". A reproduction set read
    against AT4_r is not an out-of-sample rival prediction; it shows only that AT4_r does not separate the rivals, which
    is all the study verdict "AT4_r DOES NOT SEPARATE ..." claims. No rival is estimated or adopted from it.
(4) FL1's resampling. Ten seeds resampled from six understate seed-to-seed variability. Analytic check from FL1's own
    per-seed SDs, at the counted 10 seeds: planted SE .027/sqrt 10 = .0087, so a true mean at .180 gives I about
    .015 / sqrt(.0179^2 + .0087^2) = .75 and needs a 3.4-SE excursion of the seed mean to fail; the null (SE .0078) sits
    at I about (.195 + .024) / .0195 = 11. The margins do not depend on the resampling. FL1 plants through the
    learning rate, not through attributions, for the reason stated in section 8 (calibrating an attribution-channel
    plant would read the full model's AT4_r); the power of the path arms is that of the paired-z rule FL1 checks.
(5) Scope, stated. R1's measured mindset is a linear, non-negative loading (rho 0-1) on one exponentially weighted
    success index with four half-lives; it is not a learned response to single outcomes and it acts on nothing. R2 is
    limited to the model's home variable h: its failure does not exclude other family, school or selection causes.
    At rho 0, R1 and R2 are the same null (the inert original mindset).
(6) Not taken, recorded: "make a prospective intervention the primary discriminator". AT4_r is this study's assigned
    target, and section 1 already states the test cannot decide direction. The recommendation stands for the main
    session: a direction test needs a registered intervention statistic (AT5-type, do(mindset)) with each rival's
    prediction pre-stated (R1 and R2 predict 0 by construction; the full model a positive effect through the path arms),
    at the real sample size and with realistic measurement error, on data no fit has touched. AT5_d is held-out and is
    not read here.
Priors unchanged.
"""

AMENDMENT_2 = """
AMENDMENT 2 (11 Nov 2026; before the freeze; a code fix found by a smoke run, no counted job run). patterns.py's main()
needs the AT keys for its own band printout, so a non-counted job cannot drop v6b_end's output (the first smoke run
raised KeyError 'AT2_r'). Outside the counted phase, v6b_end now runs on an independent noise mindset (stream
[seed, 4999]) swapped in at the end of the run and restored after, so the model's AT4_r is never computed before fit.json
exists (V4). patterns.py's own harness also computes AT5_d (held-out) inside every job; it is discarded unread with the
output file (V3: job files keep TUNED keys, plus AT4_r and the grid in the counted phase only). A "smoke" phase runs the
counted code path on a spent seed with the outcome replaced by noise. Smoke run (N 500, spent seed 0, rival arm, 94 s):
stash complete (w, post, pre, start), 105 grid points built, 19 tuned keys kept, no other key, patterns.py's file deleted.
Also fixed: a tuned row the full model cannot compute on every seed is excluded and listed in fit.json (it used to fail
every rival, which would have turned a harness gap into GO NOT FOUND); a row the full model computes and the rival
cannot is a failure.
"""

AMENDMENT_3 = """
AMENDMENT 3 (11 Nov 2026; code fixes from the freeze check, reviews/2026-11-11-freeze-rival-attribution-rc.md, first
pass NOT FROZEN; no counted job run). Each fix makes the code do what the text already says; no threshold, verdict or
seed changes.
(1) A counted job, however invoked, calls the registration gate and refuses without fit.json (V4). The gate refuses a
    registration that lacks any PINNED_AT_RUN hash or any of decisions (a)-(d). The unlisted Q3 string
    "GO NOT FOUND (screen coverage failed)" is removed (no coverage plants are registered here). paired_z with zero
    variance returns z 0 for a zero difference and a signed infinity otherwise, so "NOT MOVED" means |z| < 3.
(2) Amendment 2's row exclusions are carried through stage B (emulators, screen, ranking, GO choice) and recorded in
    fit.json as excluded_rows.
(3) msw0 always gets its Q2 verdict: it runs as its own counted arm unless the rival is fitted at base constants, when
    the rival world is the msw0 world (section 5).
(4) Before any decision: the identity checks are re-run at the registered commit, and floor.json must show FL1 pass and
    FL2 not failed (FL2_fail: no finite-or-infinite H of R1 reaches the target size), else the outcome is
    "INSTRUMENT FAILED (FL<n>)" with no verdict. Every phase is gated (start, each stage-B phase, counted, each counted
    job). A run file counts only if its spec matches (phase, seed, arm, N, cfg) and it holds its results. A resume after
    the 7-h stop gives no verdict even if every file exists.
"""

AMENDMENT_4 = """
AMENDMENT 4 (11 Nov 2026; second freeze-check pass, NOT FROZEN; code made to match the text, plus one vocabulary line;
no counted job run).
(1) The registration's decisions (a)-(d) must each be recorded as true; a declined decision refuses. fit.json carries
    the sha256 of registration.json; a fit.json not bound to the registration in force voids the run, and no counted
    job runs without a bound fit.json.
(2) A tuned row the full model cannot compute on every N 500 base seed is also excluded and listed (stage B). If no
    tuned row is left to score, the refit stops with no decision and no verdict.
(3) Each job records which tuned rows patterns.py did not produce (absent_tuned); a run file counts only if every tuned
    row is either kept or recorded absent, and a counted file only with its full grid (4 H x 21 rho, R2 21) or its
    AT4_r and D1-D3.
(4) The 7-h stop is checked before every decision, including one taken from cached files on a resume.
(5) FL2 fails only if no H of R1 reaches the TARGET SIZE .195 at any rho (it previously compared with the forward
    plant's mean). Recomputed from the same floor runs: R1 max mean r at rho 1 is .100 (H inf), .789 (H 180),
    .937 (H 60), .912 (H 20): FL2 does not fail.
Vocabulary (section 7): when more than one instrument check fails, the outcome lists them,
    "INSTRUMENT FAILED (FL<n>, FL<m>, ...)", in the order FL0, FL1, FL2.
"""

AMENDMENT_5 = """
AMENDMENT 5 (11 Nov 2026; third freeze-check pass, NOT FROZEN; code only; no counted job run).
(1) A counted job refuses unless the study clock (markers/start, written once by run) exists and the 7-h stop has not
    passed; run checks the stop before the instrument gate, so no outcome of any kind is written after the stop.
(2) A counted run file counts only with the exact registered grid keys (H inf, 180, 60, 20; rho 0-1 by .05; R2 rho
    0-1) and finite values for every r, AT4_r and D1-D3; otherwise the phase is incomplete (V7).
(3) floor.json reports, per family, reaches_target_size (max mean r >= .195, section 8 (ii)) beside
    reaches_forward_mean (the matching in (i)). Recomputed from the same runs.
"""

AMENDMENT_6 = """
AMENDMENT 6 (11 Nov 2026; fourth freeze-check pass; code only). A counted rival file counts only if every grid point
has finite r, D1, D2 and D3 (Amendment 5 (2) as written). The 7-h stop is re-checked after the identity checks and
before any instrument outcome is written.
"""

# ======================================================================================================================
# Implementation. Nothing here runs a counted job without out/rival-attribution-rc/registration.json (the main session's
# registration, section 11). Commands:
#   python3 rival_attribution_rc.py selftest           identity checks (N 500, spent seed 20), narrow switches, verdicts
#   python3 rival_attribution_rc.py floor              the detection floor (spent seeds 20-27; section 8)
#   python3 rival_attribution_rc.py run                the registered order (refuses without the registration)
#   python3 rival_attribution_rc.py job '<json>'       one patterns.py job (used by run)
#   python3 rival_attribution_rc.py lean '<json>'      one lean floor world (used by floor)
# ======================================================================================================================
import contextlib  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE / "out" / "rival-attribution-rc"
RUNS = OUT / "runs"
REGISTRATION = OUT / "registration.json"

# frozen helper module (pure functions reused by import: maximin_lhd, features, emulate)
FROZEN_DEPS = {"rival_coupling_cc.py": "6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab"}
PINNED_AT_RUN = ("world.py", "patterns.py", "target_uncertainty.py", "rival_attribution_rc.py",
                 *sorted(t.name for t in Path(__file__).resolve().parent.glob("targets-*.yaml")), "targets.yaml")  # every registry part

# ---- seeds (section 9) ----
SEEDS_COUNTED = tuple(range(148, 158))       # counted runs, every arm, paired
SEEDS_RESERVE = tuple(range(158, 178))       # reserved for this study; unused unless a recorded decision re-runs a voided run
SEEDS_REFIT = (0, 1, 2, 3, 4)                # spent calibration seeds: refit stage A, base, round 2 (0-2), confirmation
SEED_SCREEN = 0                              # stage B round 1 (N 500)
SEEDS_PILOT = (20, 21)                       # floor pilot (spent)
SEEDS_FLOOR = (22, 23, 24, 25, 26, 27)       # floor (spent)
SEED_IDENT = 20                              # identity checks (spent)
NEVER = frozenset(range(92, 148))            # other studies' seeds: never touched here
SPENT_OK = frozenset(range(0, 32))

PATTERNS_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1"  # STATUS.md current base harnesses
# consolidate.ABLATIONS["no_attribution"], copied verbatim; the selftest asserts it equals consolidate.py's text
NO_ATTR_OV = "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_RUN=0.0,Q_AB=0.0"

# Arms (section 5). "set" constants are module globals read at call time; the narrow switches are checked to change
# nothing else (check_narrow).
ARMS = {
    "full": {},
    "bundle": {"ov": NO_ATTR_OV},                                                   # registered null_model, 7 constants
    "path_quit": {"set": {"Q_AB": 0.0}},                                            # ability attribution -> quitting
    "path_sc": {"set": {"AB_BETA": 0.0, "AB_PAV": 0.0, "HELP_TAU": 0.0, "EFF_TAU": 0.0}},  # -> self-concept, avoidance, effort
    "path_val": {"set": {"EXT_VAL": 0.0}},                                          # external attribution -> value
    "msw0": {"set": {"MS_W": 0.0}},                                                 # mindset's input to attributions cut
    "rival": {"set": {"MS_W": 0.0}, "hooks": True},                                 # + refit constants (section 6)
}
NARROW = ("path_quit", "path_sc", "path_val", "msw0")

TUNED = ("G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "P13_summer_loss", "P2_self_concept",
         "S1_harvesters", "V8E4_PF2_value_direct", "V8E5_effort_on_value_given_sc", "V8E_C2_class_support",
         "V8E_ach_to_value", "V8E_r_P_value_within_a70", "V8E_r_effort_pre", "V8E_r_value_beta", "V8E_r_value_pre",
         "V8E_stab_value", "V8F_EY4_within_r")
HELD_OUT_READ = ("AT4_r",)  # the only held-out key ever kept, and only in counted jobs (phase "counted")

RHO = tuple(round(0.05 * i, 2) for i in range(21))  # loading grid 0 .. 1
H_GRID = (math.inf, 180.0, 60.0, 20.0)                 # formation half-lives, school days with attributed maths outcomes
BOX_B = {"AB0": (-2.0, 0.0), "EF0": (-1.0, 1.0), "STYLE_GEN": (0.10, 0.95)}  # stage B box (section 6)
BASE_B = {"AB0": -1.0, "EF0": 0.0, "STYLE_GEN": 0.3}
CUT, SLACK = 3.0, 1.0
STOP_H = 7.0
SEED_LHD, SEED_HO, SEED_SEL = 20261148, 20261149, 20261150
REL_MS = (0.70, 0.80)   # source mindset-scale reliability range (targets.yaml AT4_r estimand), for the printed sensitivity
FLOOR_TARGET_R = 0.195  # the staged record's centre: the floor plants an effect of this size


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- model installation (one config per process)
def install(arm, cfg=None, plant=None, N=1500):
    """Set OVERRIDE before world is imported, then module constants; returns the world module."""
    spec = ARMS[arm]
    ov = PATTERNS_OV + ("," + spec["ov"] if spec.get("ov") else "")
    os.environ["OVERRIDE"] = ov
    import world as W
    W.apply_overrides(vars(W))  # idempotent; applies the arm's OVERRIDE even if world was imported earlier
    W.N_LEARNERS = int(N)
    for k, v in {**spec.get("set", {}), **(cfg or {})}.items():
        assert hasattr(W, k), k
        setattr(W, k, type(getattr(W, k))(v))
    if spec.get("hooks") or plant is not None:
        hooks(W, plant)
    return W


def constants(W):
    return {k: v for k, v in vars(W).items() if k.isupper() and isinstance(v, (int, float)) and not isinstance(v, bool)}


def check_narrow():
    """Each narrow switch changes exactly its named constants and nothing else (a fresh interpreter per arm)."""
    out = {}
    for arm in NARROW + ("bundle",):
        code = ("import json,sys;sys.path.insert(0,%r);import rival_attribution_rc as R;import world as W;"
                "a=R.constants(W);R.install(%r);b=R.constants(W);"
                "print(json.dumps(sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))))") % (str(HERE), arm)
        env = {**os.environ, "OVERRIDE": PATTERNS_OV}
        res = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, cwd=HERE)
        changed = json.loads(res.stdout.strip().splitlines()[-1])
        want = sorted(ARMS[arm].get("set", {}) or [p.split("=")[0] for p in NO_ATTR_OV.split(",")])
        out[arm] = {"changed": changed, "want": want, "ok": changed == want}
    return out


def hooks(W, plant=None):
    """Read-only success-history recorder (the rival's formation index) and, for floors only, a planted rate trait.
    No hook draws from any world stream; state lives on the world object, so branches carry their own copies."""
    _build, _attr, _day, _rate = W.build, W.attribute, W.school_day, W.rate
    lam = {H: (0.0 if math.isinf(H) else 1.0 - 2.0 ** (-1.0 / H)) for H in H_GRID}
    mcomp = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)

    def z(x):
        return (x - x.mean()) / (x.std() + 1e-12)

    def build(seed=0):
        w = _build(seed)
        n = W.N_LEARNERS
        s0 = z((w.theta / w.limit())[:, mcomp].mean(1))
        w._rc_n, w._rc_s = np.zeros(n), np.zeros(n)
        w._rc_S = {H: s0.copy() for H in H_GRID}
        w._rc_snap = {"day0": {H: s0.copy() for H in H_GRID}}
        if plant is not None:
            w._rc_u = np.random.default_rng([int(seed), 4801]).standard_normal(n)
            w._rc_u0 = np.random.default_rng([int(seed), 4802]).standard_normal(n)
            g = float(plant)
            w._rc_gfac = np.exp(g * w._rc_u - g * g / 2)
        return w

    def attribute(w, idx, d, y, conf, p):
        if d == W.MATHS and hasattr(w, "_rc_n"):
            np.add.at(w._rc_n, idx, 1.0)
            np.add.at(w._rc_s, idx, np.asarray(y, float))
        return _attr(w, idx, d, y, conf, p)

    def school_day(w, extra=None):
        out = _day(w, extra=extra) if extra is not None else _day(w)
        if hasattr(w, "_rc_n"):
            m = w._rc_n > 0
            if m.sum() > 1:
                a = w._rc_s[m] / w._rc_n[m]
                za = (a - a.mean()) / (a.std() + 1e-12)
                for H in H_GRID:
                    if lam[H]:
                        w._rc_S[H][m] += lam[H] * (za - w._rc_S[H][m])
            w._rc_n[:] = 0
            w._rc_s[:] = 0
            if w.day == W.SUMMER_AT:
                w._rc_snap["mid"] = {H: v.copy() for H, v in w._rc_S.items()}
            if w.day == W.SCHOOL_DAYS:
                w._rc_snap["end"] = {H: v.copy() for H, v in w._rc_S.items()}
        return out

    W.build, W.attribute, W.school_day = build, attribute, school_day
    if plant is not None:
        def rate(w, idx=None):
            r = _rate(w) * w._rc_gfac
            return r if idx is None else r[idx]
        W.rate = rate
    return W


# ---------------------------------------------------------------- statistics
def corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def pcorr(x, y, c):
    """Partial correlation of x and y given c (one covariate)."""
    rxy, rxc, ryc = corr(x, y), corr(x, c), corr(y, c)
    return float((rxy - rxc * ryc) / math.sqrt(max((1 - rxc ** 2) * (1 - ryc ** 2), 1e-12)))


def zs(x):
    x = np.asarray(x, float)
    return (x - x.mean()) / (x.std() + 1e-12)


def formed(S, e, rho):
    return rho * zs(S) + math.sqrt(max(1 - rho * rho, 0.0)) * zs(e)


def diagnostics(m0, mmid, mend, test0, pre, post):
    """Direction diagnostics (latent readings, descriptive): D1 entry association, D2 achievement -> later mindset
    change, D3 prior-controlled prospective association. A static trait has D2 = 0 exactly ('static')."""
    dm = np.asarray(mend) - np.asarray(mmid)
    d2 = 0.0 if np.allclose(dm, 0) else corr(pre, dm)
    return {"D1": corr(m0, test0), "D2": d2, "D2_static": bool(np.allclose(dm, 0)), "D3": pcorr(mmid, post, pre)}


def rival_grid(snap, e, h, test0, pre, post):
    """AT4_r-shaped r and diagnostics for every rival grid point (no world feedback: mindset is inert under MS_W 0)."""
    g = {"R1": {}, "R2": {}}
    for H in H_GRID:
        key = "inf" if math.isinf(H) else str(int(H))
        g["R1"][key] = {}
        for rho in RHO:
            m = {t: formed(snap[t][H], e, rho) for t in ("day0", "mid", "end")}
            g["R1"][key][str(rho)] = {"r": corr(m["end"], post), **diagnostics(m["day0"], m["mid"], m["end"], test0, pre, post)}
    for rho in RHO:
        m = formed(h, e, rho)
        g["R2"][str(rho)] = {"r": corr(m, post), **diagnostics(m, m, m, test0, pre, post)}
    return g


# ---------------------------------------------------------------- AT4_r record and decisions (sections 3-7)
def at4_record(staged=True):
    import target_uncertainty as TU
    return TU.build(staged)["AT4_r"]


def imp(rec, vals):
    """target_uncertainty.implausibility on a seed mean, model variance = between-seed variance / n."""
    import target_uncertainty as TU
    v = np.asarray(vals, float)
    return float(TU.implausibility(rec, float(v.mean()), float(v.var(ddof=1) / len(v)) if len(v) > 1 else 0.0))


def side(rec, mean):
    if rec.get("form") == "interval":
        lo = rec["centre"] - CUT * rec["sd"]
        return "below" if mean < rec["centre"] else "above"
    return "below" if mean <= rec.get("edge", 0.0) else "above"


def q1_verdict(rec, full):
    I, m = imp(rec, full), float(np.mean(full))
    if I <= CUT:
        return f"REPRODUCED: AT4_r in band (full model; I = {I:.2f})", I
    return f"NOT REPRODUCED: AT4_r {side(rec, m)} band (full model; I = {I:.2f})", I


def paired_z(a, b):
    d = np.asarray(a, float) - np.asarray(b, float)
    sd = d.std(ddof=1)
    if sd > 0:
        return float(d.mean()), float(d.mean() / (sd / math.sqrt(len(d))))
    return float(d.mean()), (0.0 if d.mean() == 0 else math.copysign(math.inf, d.mean()))  # Amendment 3 (1)


def q2_verdict(rec, full, arm_vals, arm, q1_ok=True):
    """Signed: the predicted direction is a FALL (full minus arm > 0) to below the band. Amendment 1 (1)-(2): NECESSARY
    needs Q1 reproduced; msw0 and the bundle carry the wiring-check tag."""
    shift, z = paired_z(full, arm_vals)
    I, m = imp(rec, arm_vals), float(np.mean(arm_vals))
    tag = f"{arm}: shift {shift:+.3f}, paired z {z:+.1f}, I {I:.2f}"
    if arm == "bundle":
        tag += "; bundle of seven constants, not specific to attribution-persistence"
    if arm in ("bundle", "msw0"):
        tag += "; mindset inert by construction: a wiring check, not evidence"
    if z <= -3:
        return f"WRONG SIGN ({tag})"
    if z >= 3 and I > CUT and side(rec, m) == "below":
        return f"NECESSARY ({tag})" if q1_ok else f"MOVED, FULL MODEL NOT REPRODUCED ({tag})"
    if z >= 3 and I <= CUT:
        return f"MOVED BUT IN BAND ({tag})"
    if abs(z) < 3 and I > CUT:
        return f"OUT OF BAND WITHOUT A SIGNED SHIFT ({tag})"
    if z >= 3 and I > CUT:
        return f"MOVED PAST THE BAND ({tag})"  # fell, but ended above the band (only if the full model sits above it)
    return f"NOT MOVED ({tag})"


def q3_verdict(rec, grid_runs, rival, fitted, missed=()):
    """grid_runs: list over seeds of rival_grid() output. Reproduction set = grid points with I <= CUT."""
    if fitted == "not-found":
        return f"GO NOT FOUND UNDER THIS SEARCH (rival {rival}; tuned rows missed: {', '.join(missed)})", []
    pts = []
    if rival == "R1":
        for H in grid_runs[0]["R1"]:
            for rho in RHO:
                pts.append((f"H {H}, rho {rho}", [g["R1"][H][str(rho)]["r"] for g in grid_runs]))
    else:
        pts = [(f"rho {rho}", [g["R2"][str(rho)]["r"] for g in grid_runs]) for rho in RHO]
    scored = [(imp(rec, v), name) for name, v in pts]
    ok = [name for I, name in scored if I <= CUT]
    best = min(scored)
    if ok:
        return (f"RIVAL REPRODUCES AT4_r EQUALLY WELL AT SOME LOADING ({rival}; tuned rows matched; I <= 3 at {len(ok)} of "
                f"{len(pts)} grid points; a reproduction set, not a prediction: the loading is not identified by tuned "
                f"rows)"), ok
    m = float(np.mean(dict(pts)[best[1]]))
    return (f"RIVAL DOES NOT REPRODUCE AT4_r ({rival}; tuned rows matched; min I over the grid {best[0]:.2f} at "
            f"{best[1]}, {side(rec, m)} band)"), ok


def study_verdict(q1, q3s):
    if not q1.startswith("REPRODUCED"):
        return "NO COMPARISON (full model not reproduced)"
    q = q3s.get("R1", "")
    if q.startswith("GO NOT FOUND"):
        return "NO COMPARISON (reverse-causation rival not fitted under this search)"
    if q.startswith("RIVAL REPRODUCES"):
        return "AT4_r DOES NOT SEPARATE attribution-persistence FROM reverse causation"
    return "AT4_r FAVOURS attribution-persistence OVER reverse causation ON THE PRE-STATED GRID"


# ---------------------------------------------------------------- tuned-row calibration rule (section 6)
def tuned_records():
    import target_uncertainty as TU
    R = TU.build(True)
    return {k: R[k] for k in TUNED if k in R and R[k].get("form") in ("interval", "direction")}


def tuned_pass(recs, base_runs, riv_runs):
    """Per tuned row: pass if I_rival <= max(CUT, I_base + SLACK); seed means over the same seeds."""
    rows = {}
    for k, rec in recs.items():
        b = [r[k] for r in base_runs if k in r and np.isfinite(r[k])]
        v = [r[k] for r in riv_runs if k in r and np.isfinite(r[k])]
        if len(b) < len(base_runs):  # Amendment 2: a row the full model cannot compute on every seed is excluded, listed
            rows[k] = {"computable": False, "excluded": True, "pass": True}
            continue
        if len(v) < len(riv_runs):  # computable for the full model, not for the rival: a failure
            rows[k] = {"computable": False, "pass": False}
            continue
        Ib, Ir = imp(rec, b), imp(rec, v)
        rows[k] = {"computable": True, "I_base": Ib, "I_rival": Ir, "pass": bool(Ir <= max(CUT, Ib + SLACK))}
    return rows


# ---------------------------------------------------------------- jobs
def job(spec):
    """One patterns.py run in-process on the installed arm. Keeps TUNED rows always; AT4_r and the rival grid only in
    phase 'counted'. patterns.py's output file is deleted unread beyond the kept keys."""
    seed = int(spec["seed"])
    counted = spec["phase"] == "counted"
    assert seed not in NEVER
    assert (seed in SEEDS_COUNTED) if counted else (seed in SPENT_OK), f"seed {seed} not allowed in {spec['phase']}"
    if counted:  # Amendment 3 (1): a counted job, however invoked, needs the registration and a written fit.json
        gate("job")
        assert fit_bound(), "counted job before a fit.json bound to this registration (V4)"
        mk = OUT / "markers" / "start"  # Amendment 5 (1): the clock must be running and not expired
        assert mk.exists(), "counted job before the study clock started (run starts it)"
        check_deadline(float(mk.read_text()) + STOP_H * 3600)
    os.environ["TAG"] = "arc-" + spec["name"]
    W = install(spec["arm"], spec.get("cfg"), N=spec.get("N", 1500))
    import patterns as P
    stash = {}
    _v6, _v8e = P.v6b_end, P.v8e_stats

    def v6b_end(w, post):
        stash.update(w=w, post=np.asarray(post).copy())
        if counted:
            return _v6(w, post)
        # outside the counted phase AT4_r is never computed on the model's mindset: patterns.py needs the AT keys for its
        # own band printout, so they are computed on independent noise (end of run; nothing reads mindset afterwards)
        saved = w.mindset
        w.mindset = np.random.default_rng([seed, 4999]).standard_normal(len(saved))
        try:
            return _v6(w, post)
        finally:
            w.mindset = saved

    def v8e_stats(v8, pre, post, start_full):
        stash.update(pre=np.asarray(pre).copy(), start=np.asarray(start_full).copy())
        return _v8e(v8, pre, post, start_full)
    P.v6b_end, P.v8e_stats = v6b_end, v8e_stats
    sys.argv = ["patterns.py", "--seed", str(seed)]
    t0 = time.time()
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    res = {k: float(stats[k]) for k in TUNED if k in stats and isinstance(stats[k], (int, float))}
    res["absent_tuned"] = sorted(k for k in TUNED if k not in res)  # Amendment 4 (3): recorded, never inferred
    if counted:
        w, post, pre, test0 = stash["w"], stash["post"], stash["pre"], stash["start"]
        res["AT4_r"] = float(stats["AT4_r"])  # full/narrow arms: the registered harness; rival: inert original mindset
        if spec["arm"] == "rival":
            res["AT4_r_inert_mindset"] = res.pop("AT4_r")
            res["grid"] = rival_grid(w._rc_snap, w.mindset, w.h, test0, pre, post)
        else:
            ms = w.mindset
            res["diag"] = diagnostics(ms, ms, ms, test0, pre, post)
    if spec["phase"] == "smoke":  # exercises the counted code path with the outcome replaced by noise (no AT4_r value)
        w = stash["w"]
        noise = np.random.default_rng(0).standard_normal(len(stash["post"]))
        g = rival_grid(w._rc_snap, w.mindset, w.h, stash["start"], stash["pre"], noise) if hasattr(w, "_rc_snap") else {}
        res["smoke"] = {"stash": sorted(stash), "grid_points": sum(len(v) for v in g.get("R1", {}).values()) + len(g.get("R2", {})),
                        "AT4_r_kept": "AT4_r" in res, "keys_outside_tuned": sorted(set(res) - set(TUNED))}
    res["spec"], res["seconds"] = spec, round(time.time() - t0, 1)
    out = RUNS / spec["phase"] / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=float) + "\n")


def lean(spec):
    """One floor world (section 8): the full model with a planted rate trait u (gamma) and a null trait u0; tests on
    branches with their own streams (day 0 form 7101, day 180 after the break, day 360). w.mindset is never read."""
    seed = int(spec["seed"])
    assert seed in SEEDS_PILOT + SEEDS_FLOOR
    W = install("full", plant=spec["gamma"], N=spec.get("N", 1500))
    w = W.build(seed)

    def test(world, stream, **kw):
        b = W.branch(world)
        b.rng = np.random.default_rng([seed, 9100 + stream])
        return W.test_score(b, W.MATHS, **kw)
    t0 = time.time()
    test0 = test(w, 1, form=7101, upto=7)
    pre = None
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(day))
            pre = test(w, 2)
        W.school_day(w)
    post = test(w, 3)
    e = np.random.default_rng([seed, 4803]).standard_normal(W.N_LEARNERS)  # floor reverse-plant noise (not w.mindset)
    u, u0 = w._rc_u, w._rc_u0
    res = {"gamma": spec["gamma"], "seed": seed, "r_u": corr(u, post), "r_u0": corr(u0, post),
           "diag_u": diagnostics(u, u, u, test0, pre, post), "diag_u0": diagnostics(u0, u0, u0, test0, pre, post),
           "grid": rival_grid(w._rc_snap, e, w.h, test0, pre, post), "seconds": round(time.time() - t0, 1)}
    out = RUNS / "floor" / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=float) + "\n")


def run_jobs(specs, kind, workers=2, deadline=None):
    sub = "floor" if kind == "lean" else None
    todo = [s for s in specs if not (RUNS / (sub or s["phase"]) / f"{s['name']}.json").exists()]
    print(f"{len(specs)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        if deadline and time.time() >= deadline:
            for p, _ in live:
                p.kill()
            raise SystemExit("STOP: hard stop reached (no verdict)")
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = RUNS / (sub or s["phase"]) / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            live.append((subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, kind, json.dumps(s)],
                                          stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE), s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['name']}", flush=True)


def _valid(s):
    """Amendment 3 (4): a run file counts only if it is this spec's (phase, seed, arm, cfg) and holds its results."""
    f = RUNS / s["phase"] / f"{s['name']}.json"
    if not f.exists():
        return False
    r = json.loads(f.read_text())
    sp = r.get("spec", {})
    if any(sp.get(k) != s[k] for k in ("phase", "seed", "arm", "N", "cfg")):
        return False
    if set(k for k in TUNED if k in r) | set(r.get("absent_tuned", ["?"])) != set(TUNED):
        return False  # Amendment 4 (3): every tuned row is either kept or recorded absent by the job itself
    if s["phase"] == "counted":
        fin = lambda x: isinstance(x, (int, float)) and math.isfinite(x)  # noqa: E731  Amendment 5 (2)
        hk = {"inf" if math.isinf(H) else str(int(H)) for H in H_GRID}
        rk = {str(r_) for r_ in RHO}
        if s["arm"] == "rival":
            g = r.get("grid", {})
            return (fin(r.get("AT4_r_inert_mindset")) and set(g.get("R1", {})) == hk
                    and all(set(v) == rk and all(all(fin(x.get(d)) for d in ("r", "D1", "D2", "D3")) for x in v.values())
                            for v in g["R1"].values())
                    and set(g.get("R2", {})) == rk
                    and all(all(fin(x.get(d)) for d in ("r", "D1", "D2", "D3")) for x in g["R2"].values()))
        return fin(r.get("AT4_r")) and all(fin(r.get("diag", {}).get(d)) for d in ("D1", "D2", "D3"))
    return True


def require_complete(specs, phase):
    missing = [s["name"] for s in specs if not _valid(s)]
    if missing:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"INCOMPLETE-{phase}.json").write_text(json.dumps({"phase": phase, "missing": missing}, indent=1) + "\n")
        raise SystemExit(f"{phase} INCOMPLETE ({len(missing)} of {len(specs)} missing): no decision")


def load(phase):
    return {f.stem: json.loads(f.read_text()) for f in sorted((RUNS / phase).glob("*.json"))}


# ---------------------------------------------------------------- the detection floor (section 8)
def floor_specs(gammas):
    return [{"name": f"g{g:.3f}-s{s}", "gamma": g, "seed": s} for g, ss in gammas for s in ss]


def floor():
    """Pilot at gamma .15 and .30 (seeds 20, 21), then gamma* on seeds 22-27; analysis in floor_report()."""
    run_jobs(floor_specs([(0.15, SEEDS_PILOT), (0.30, SEEDS_PILOT)]), "lean")
    P = [r for r in load("floor").values() if r["seed"] in SEEDS_PILOT]
    slope = float(np.mean([r["r_u"] / r["gamma"] for r in P]))
    gstar = round(FLOOR_TARGET_R / slope, 3)
    (OUT / "floor-pilot.json").write_text(json.dumps({"slope_r_per_gamma": slope, "gamma_star": gstar,
                                                      "pilot": {k: v["r_u"] for k, v in load("floor").items()}}, indent=1) + "\n")
    run_jobs(floor_specs([(gstar, SEEDS_FLOOR)]), "lean")
    return floor_report(gstar)


def boot_means(vals, n=10, B=4000, seed=1):
    g = np.random.default_rng(seed)
    v = np.asarray(vals, float)
    idx = g.integers(len(v), size=(B, n))
    return v[idx]


def floor_report(gstar):
    rec = at4_record(True)
    R = [r for r in load("floor").values() if r["seed"] in SEEDS_FLOOR and abs(r["gamma"] - gstar) < 1e-9]
    assert len(R) == len(SEEDS_FLOOR), "floor incomplete"
    rf, r0 = np.array([r["r_u"] for r in R]), np.array([r["r_u0"] for r in R])
    Bf, B0 = boot_means(rf), boot_means(r0)
    If = np.array([imp(rec, x) for x in Bf])
    I0 = np.array([imp(rec, x) for x in B0])
    below0 = np.array([x.mean() < rec["centre"] for x in B0])
    zsh = np.array([paired_z(a, b)[1] for a, b in zip(Bf, B0)])
    rep = {"gamma_star": gstar, "seeds": list(SEEDS_FLOOR),
           "planted": {"mean_r": float(rf.mean()), "per_seed_sd": float(rf.std(ddof=1)),
                       "P_in_band_at_10_seeds": float((If <= CUT).mean())},
           "null_trait": {"mean_r": float(r0.mean()), "per_seed_sd": float(r0.std(ddof=1)),
                          "P_out_below_at_10_seeds": float(((I0 > CUT) & below0).mean())},
           "P_paired_shift_z_ge_3": float((zsh >= 3).mean())}
    planted_ok = abs(rf.mean() - FLOOR_TARGET_R) <= rec["sd"]
    rep["FL1_pass"] = bool(planted_ok and rep["planted"]["P_in_band_at_10_seeds"] >= 0.80
                           and rep["null_trait"]["P_out_below_at_10_seeds"] >= 0.95 and rep["P_paired_shift_z_ge_3"] >= 0.95)
    rep["FL1_planted_at_target_size"] = bool(planted_ok)
    # FL2: symmetry and direction. Reverse plants matched to the forward plant's mean r by interpolation on the grid.
    sym = {}
    for fam, keys in (("R1", [("R1", H) for H in R[0]["grid"]["R1"]]), ("R2", [("R2", None)])):
        for _, H in keys:
            curve = np.array([[(r["grid"]["R1"][H] if H else r["grid"]["R2"])[str(rho)]["r"] for rho in RHO] for r in R])
            mc = curve.mean(0)
            label = f"{fam}" + (f" H {H}" if H else "")
            mono = bool(np.all(np.diff(mc) > -1e-3))
            if mc.max() < rf.mean():
                sym[label] = {"reaches_target_size": bool(mc.max() >= FLOOR_TARGET_R), "reaches_forward_mean": False,
                              "max_mean_r": float(mc.max()), "monotone": mono}
                continue
            j = int(np.argmax(mc >= rf.mean()))
            rho_star = float(np.interp(rf.mean(), mc[max(j - 1, 0):j + 1], RHO[max(j - 1, 0):j + 1])) if j else 0.0
            near = RHO[int(np.argmin(np.abs(np.array(RHO) - rho_star)))]
            dg = {d: float(np.mean([(r["grid"]["R1"][H] if H else r["grid"]["R2"])[str(near)][d] for r in R]))
                  for d in ("D1", "D2", "D3")}
            rr = np.array([(r["grid"]["R1"][H] if H else r["grid"]["R2"])[str(near)]["r"] for r in R])
            sym[label] = {"reaches_target_size": bool(mc.max() >= FLOOR_TARGET_R), "reaches_forward_mean": True,
                          "max_mean_r": float(mc.max()), "rho_star": rho_star, "rho_grid_used": near, "monotone": mono,
                          "mean_r_at_grid": float(rr.mean()), "r_minus_forward_paired": paired_z(rr, rf), "diag": dg}
    dF = {d: float(np.mean([r["diag_u"][d] for r in R])) for d in ("D1", "D2", "D3")}
    d0 = {d: float(np.mean([r["diag_u0"][d] for r in R])) for d in ("D1", "D2", "D3")}
    rep["FL2"] = {"forward_diag": dF, "null_diag": d0, "reverse": sym}
    # section 8, FL2 (Amendment 4 (5)): R1 must reach the TARGET SIZE .195 at some rho for some H
    reach = {}
    for H in R[0]["grid"]["R1"]:
        mc = np.array([[r["grid"]["R1"][H][str(rho)]["r"] for rho in RHO] for r in R]).mean(0)
        reach[H] = float(mc.max())
    rep["FL2_R1_max_mean_r"] = reach
    rep["FL2_fail"] = not any(v >= FLOOR_TARGET_R for v in reach.values())
    (OUT / "floor.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps(rep, indent=1, default=float))
    return rep


# ---------------------------------------------------------------- identity checks (section 8, FL0)
def _fields(w):
    return {k: v for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("_rc_")}


def _same(a, b):
    fa, fb = _fields(a), _fields(b)
    return [k for k in fa if not (k in fb and np.array_equal(fa[k], fb[k], equal_nan=True))]


def ident_case(case):
    """Runs in a fresh process: 30 school days at N 500 on spent seed 20; returns the differing ndarray fields."""
    days = 30
    if case == "hooks":            # hooks are read-only: full model with and without the recorder
        W = install("full", N=500)
        a = W.build(SEED_IDENT)
        hooks(W)
        b = W.build(SEED_IDENT)
    elif case in ("inert_msw0", "inert_rival", "inert_bundle"):  # mindset inert: original vs permuted mindset
        W = install({"inert_msw0": "msw0", "inert_rival": "rival", "inert_bundle": "bundle"}[case], N=500)
        a = W.build(SEED_IDENT)
        b = W.build(SEED_IDENT)
        b.mindset = np.random.default_rng(1).permutation(b.mindset)
    elif case == "live_full":      # positive control: in the full model, permuting mindset DOES change the world
        W = install("full", N=500)
        a = W.build(SEED_IDENT)
        b = W.build(SEED_IDENT)
        b.mindset = np.random.default_rng(1).permutation(b.mindset)
    else:
        raise ValueError(case)
    for _ in range(days):
        W.school_day(a)
        W.school_day(b)
    diff = _same(a, b)
    diff = [k for k in diff if k != "mindset"]
    print(json.dumps({"case": case, "differ": diff}))


def identity_checks():
    res = {}
    for case in ("hooks", "inert_msw0", "inert_rival", "inert_bundle", "live_full"):
        p = subprocess.run(["nice", "-n", "15", sys.executable, __file__, "ident", case], capture_output=True, text=True, cwd=HERE)
        res[case] = json.loads(p.stdout.strip().splitlines()[-1])["differ"] if p.returncode == 0 else f"ERROR {p.stderr[-400:]}"
    # under the bundle, mindset still sets the attribution categories, but they are bookkeeping only: last_attr is read
    # only through Q_AB (0 in the bundle) and attr_counts only by patterns.py's AT1/AT2 readout
    ok = (res["hooks"] == [] and res["inert_msw0"] == [] and res["inert_rival"] == []
          and isinstance(res["inert_bundle"], list) and set(res["inert_bundle"]) <= {"last_attr", "attr_counts"}
          and isinstance(res["live_full"], list) and len(res["live_full"]) > 0)
    return {"cases": res, "pass": ok}


# ---------------------------------------------------------------- the registered order (section 10)
def provenance():
    return {p: sha(HERE / p) for p in PINNED_AT_RUN} | {f"frozen:{k}": sha(HERE / k) for k in FROZEN_DEPS}


def gate(label):
    """Before every phase: the registration exists, the pinned hashes match it, the frozen helper matches."""
    if not REGISTRATION.exists():
        raise SystemExit("REFUSED: no registration (out/rival-attribution-rc/registration.json). The counted run waits "
                         "for the main session's registration (section 11).")
    reg = json.loads(REGISTRATION.read_text())
    now = provenance()
    missing = [k for k in PINNED_AT_RUN if k not in reg.get("sha256", {})]
    missing += [f"decision {d}" for d in "abcd" if reg.get("decisions", {}).get(d) is not True]  # Amendment 4 (1)
    if missing:
        raise SystemExit(f"REFUSED: registration incomplete ({missing}); Amendment 3 (1)")
    bad = [k for k, v in reg.get("sha256", {}).items() if now.get(k) != v]
    bad += [k for k, v in FROZEN_DEPS.items() if now[f"frozen:{k}"] != v]
    rec = {"check": label, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "now": now, "bad": bad}
    (OUT / f"gate-{label}.json").write_text(json.dumps(rec, indent=1) + "\n")
    if bad:
        raise SystemExit(f"VOID: pinned file changed since registration ({bad}); study stops")
    reg["_sha"] = sha(REGISTRATION)
    return reg


def fit_bound():
    """Amendment 4 (1): fit.json must carry the sha256 of the registration in force."""
    f = OUT / "fit.json"
    return f.exists() and json.loads(f.read_text()).get("registration_sha256") == sha(REGISTRATION)


def specs(phase, arm, seeds, N=1500, cfg=None, pid=None):
    return [{"phase": phase, "name": f"{pid or arm}-s{s}", "arm": arm, "seed": s, "N": N, "cfg": cfg or {}} for s in seeds]


def check_deadline(deadline):
    """Amendment 4 (4): checked before every decision, including one taken from cached files on a resume."""
    if time.time() >= deadline:
        raise SystemExit("STOP: hard stop reached (no decision, no verdict)")


def deadline_from(marker, hours):
    marker.parent.mkdir(parents=True, exist_ok=True)
    if not marker.exists():
        marker.write_text(str(time.time()))
    return float(marker.read_text()) + hours * 3600


def runs_of(phase, pid):
    return [r for k, r in sorted(load(phase).items()) if k.rsplit("-s", 1)[0] == pid]


def fit_rival(deadline):
    """Section 6: stage A at base constants; stage B (bounded search) only if A fails."""
    import rival_coupling_cc as RC
    recs = tuned_records()
    sA = specs("refit", "full", SEEDS_REFIT, pid="base") + specs("refit", "rival", SEEDS_REFIT, pid="rivalA")
    run_jobs(sA, "job", deadline=deadline)
    require_complete(sA, "stageA")
    base = runs_of("refit", "base")
    A = tuned_pass(recs, base, runs_of("refit", "rivalA"))
    out = {"stageA": A, "GO_A": all(r["pass"] for r in A.values()),
           "excluded_rows": sorted(k for k, r in A.items() if r.get("excluded"))}
    if all(r.get("excluded") for r in A.values()):
        raise SystemExit("REFIT: no tuned row is scored (all excluded): no decision, no verdict (Amendment 4 (2))")
    check_deadline(deadline)
    if out["GO_A"]:
        out.update(fitted="yes", cfg={})
        return out
    U = RC.maximin_lhd(24, 3, SEED_LHD)
    Hh = np.random.default_rng(SEED_HO).random((6, 3))
    to = lambda u: {k: float(lo + x * (hi - lo)) for x, (k, (lo, hi)) in zip(u, BOX_B.items())}  # noqa: E731
    pts = [(f"d{j:02d}", to(u)) for j, u in enumerate(U)] + [(f"h{j}", to(u)) for j, u in enumerate(Hh)]
    s1 = [sp for pid, c in pts for sp in specs("screen", "rival", (SEED_SCREEN,), N=500, cfg=c, pid=pid)]
    s1 += specs("screen", "full", (0, 1, 2), N=500, pid="base500")
    gate("stageB-screen")
    run_jobs(s1, "job", deadline=deadline)
    require_complete(s1, "stageB-screen")
    check_deadline(deadline)
    S = load("screen")
    b500 = runs_of("screen", "base500")
    excluded = sorted(k for k, r in A.items() if r.get("excluded"))  # Amendment 3 (2): carried through stage B
    excluded += sorted(k for k in recs if k not in excluded and not all(k in r and np.isfinite(r[k]) for r in b500))  # Amendment 4 (2)
    out["excluded_rows"] = excluded
    recs = {k: v for k, v in recs.items() if k not in excluded}
    if not recs:
        raise SystemExit("REFIT: no tuned row is scored (all excluded): no decision, no verdict (Amendment 4 (2))")
    em, shift = {}, {}
    for k in recs:
        try:
            Y = np.array([S[f"{p}-s0"][k] for p, _ in pts[:24]])
            Yh = np.array([S[f"{p}-s0"][k] for p, _ in pts[24:]])
        except KeyError:
            continue
        beta, r2, err = RC.emulate(U, Y, Hh, Yh)
        bf = np.array([r[k] for r in base])
        bn = np.array([r[k] for r in b500])
        shift[k] = float(bf.mean() - bn.mean())
        em[k] = {"beta": beta, "r2": r2, "err": err + float(bn.var(ddof=1)), "trusted": r2 >= 0.7}
    Ib = {k: imp(recs[k], [r[k] for r in base]) for k in recs}
    C = np.random.default_rng(7).random((50_000, 3))
    FC = RC.features(C)
    excess = np.zeros(len(C))
    for k, e in em.items():
        if not e["trusted"] or recs[k]["form"] != "interval":
            continue
        pred = FC @ e["beta"] + shift[k]
        I = np.abs(pred - recs[k]["centre"]) / np.sqrt(recs[k]["sd"] ** 2 + e["err"])
        excess = np.maximum(excess, I - max(CUT, Ib[k] + SLACK))
    ni = np.flatnonzero(excess <= 0)
    pool = C[ni] if len(ni) >= 8 else C[np.argsort(excess)[:200]]
    g = np.random.default_rng(SEED_SEL)
    sel = [pool[g.integers(len(pool))]]
    dmin = np.sqrt(((pool - sel[0]) ** 2).sum(1))
    while len(sel) < 8:
        j = int(np.argmax(dmin))
        sel.append(pool[j])
        dmin = np.minimum(dmin, np.sqrt(((pool - pool[j]) ** 2).sum(1)))
    out["screen"] = {"emulators": {k: {"r2": v["r2"], "trusted": v["trusted"]} for k, v in em.items()},
                     "ni_share": float(len(ni) / len(C)), "pool": "not-implausible" if len(ni) >= 8 else "least implausible 200"}
    r2pts = [(f"w{j}", to(u)) for j, u in enumerate(sel)]
    s2 = [sp for pid, c in r2pts for sp in specs("round2", "rival", (0, 1, 2), cfg=c, pid=pid)]
    gate("stageB-round2")
    run_jobs(s2, "job", deadline=deadline)
    require_complete(s2, "stageB-round2")
    check_deadline(deadline)
    base3 = [r for r in base if r["spec"]["seed"] in (0, 1, 2)]
    rank = []
    for pid, c in r2pts:
        T = tuned_pass(recs, base3, runs_of("round2", pid))
        nfail = sum(not r["pass"] for r in T.values())
        worst = max((r.get("I_rival", 99) - max(CUT, r.get("I_base", 0) + SLACK)) for r in T.values() if not r.get("excluded"))
        rank.append((nfail, worst, pid, c))
    rank.sort()
    out["round2"] = [{"pid": p, "fails": n, "worst_excess": w, "cfg": c} for n, w, p, c in rank]
    best2 = rank[:2]
    s3 = [sp for _, _, pid, c in best2 for sp in specs("confirm", "rival", SEEDS_REFIT, cfg=c, pid=pid)]
    gate("stageB-confirm")
    run_jobs(s3, "job", deadline=deadline)
    require_complete(s3, "stageB-confirm")
    check_deadline(deadline)
    gos = []
    for _, _, pid, c in best2:
        T = tuned_pass(recs, base, runs_of("confirm", pid))
        if all(r["pass"] for r in T.values()):
            gos.append((max(r["I_rival"] for r in T.values() if "I_rival" in r), pid, c))
    if gos:
        gos.sort()
        out.update(fitted="yes", cfg=gos[0][2], chosen=gos[0][1])
    else:
        T = tuned_pass(recs, base, runs_of("confirm", best2[0][2]))
        out.update(fitted="not-found", missed=sorted(k for k, r in T.items() if not r["pass"]))
    return out


def run_all():
    OUT.mkdir(parents=True, exist_ok=True)
    reg = gate("start")
    deadline = deadline_from(OUT / "markers" / "start", STOP_H)
    check_deadline(deadline)  # Amendment 5 (1): nothing, not even an instrument outcome, after the stop
    # Amendment 3 (4): the instrument must stand at the registered commit before anything is decided
    idc = identity_checks()
    fl = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else {}
    failed = ([] if idc["pass"] else ["FL0"]) + ([] if fl.get("FL1_pass") else ["FL1"]) + (["FL2"] if fl.get("FL2_fail", True) else [])
    check_deadline(deadline)  # Amendment 6: re-checked after the identity checks, before any outcome is written
    if failed:
        (OUT / "RESULT.json").write_text(json.dumps({"outcome": f"INSTRUMENT FAILED ({', '.join(failed)})", "identity": idc}, indent=1) + "\n")
        raise SystemExit(f"INSTRUMENT FAILED ({', '.join(failed)}): no verdict")
    fit_path = OUT / "fit.json"
    if fit_path.exists():
        if not fit_bound():
            raise SystemExit("VOID: fit.json is not bound to the registration in force (Amendment 4 (1))")
        fit = json.loads(fit_path.read_text())
    else:
        fit = fit_rival(deadline)
        fit["registration_sha256"] = reg["_sha"]
        fit_path.write_text(json.dumps(fit, indent=1, default=float) + "\n")  # recorded BEFORE any counted job
    gate("counted")
    arms = ["full", "bundle", "path_quit", "path_sc", "path_val"]
    sc = [sp for a in arms for sp in specs("counted", a, SEEDS_COUNTED)]
    if fit["fitted"] == "yes":
        sc += specs("counted", "rival", SEEDS_COUNTED, cfg=fit["cfg"])
    if fit["fitted"] != "yes" or fit["cfg"]:  # Amendment 3 (3): msw0 always gets its Q2 verdict
        sc += specs("counted", "msw0", SEEDS_COUNTED)
    run_jobs(sc, "job", deadline=deadline)
    require_complete(sc, "counted")
    check_deadline(deadline)  # Amendment 3 (4): a resume after the stop gives no verdict
    report(fit)


def report(fit):
    rec, rec_live = at4_record(True), at4_record(False)
    C = load("counted")
    val = lambda a: [C[f"{a}-s{s}"]["AT4_r"] for s in SEEDS_COUNTED]  # noqa: E731
    full = val("full")
    q1, I1 = q1_verdict(rec, full)
    res = {"Q1": q1, "Q1_live_sign": "positive" if np.mean(full) > 0 else "not positive",
           "Q1_sensitivity_attenuated": {str(rel): q1_verdict(rec, list(np.asarray(full) * math.sqrt(rel)))[0] for rel in REL_MS},
           "Q2": {a: q2_verdict(rec, full, val(a), a, q1.startswith("REPRODUCED"))
                  for a in ("path_quit", "path_sc", "path_val", "bundle")}}
    msw = val("msw0") if (fit["fitted"] != "yes" or fit["cfg"]) else [C[f"rival-s{s}"]["AT4_r_inert_mindset"] for s in SEEDS_COUNTED]
    res["Q2"]["msw0"] = q2_verdict(rec, full, msw, "msw0", q1.startswith("REPRODUCED"))
    if fit["fitted"] == "yes":
        grids = [C[f"rival-s{s}"]["grid"] for s in SEEDS_COUNTED]
        res["Q3"] = {rv: q3_verdict(rec, grids, rv, "yes")[0] for rv in ("R1", "R2")}
    else:
        res["Q3"] = {rv: q3_verdict(rec, [], rv, fit["fitted"], fit.get("missed", ()))[0] for rv in ("R1", "R2")}
    res["study"] = study_verdict(q1, res["Q3"])
    res["diag_full"] = {d: float(np.mean([C[f"full-s{s}"]["diag"][d] for s in SEEDS_COUNTED])) for d in ("D1", "D3")}
    (OUT / "RESULT.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps(res, indent=1, default=float))


# ---------------------------------------------------------------- selftest (no counted job; N 500 identity worlds only)
def selftest():
    for k, h in FROZEN_DEPS.items():
        assert sha(HERE / k) == h, f"frozen helper changed: {k}"
    txt = (HERE / "consolidate.py").read_text()
    m = re.search(r'"no_attribution":\s*\("[^"]*",\s*"([^"]+)"\)', txt)
    assert m and m.group(1) == NO_ATTR_OV, "NO_ATTR_OV differs from consolidate.ABLATIONS"
    assert not (set(SEEDS_COUNTED) | set(SEEDS_RESERVE)) & set(NEVER)
    assert not set(SEEDS_COUNTED) & SPENT_OK and set(SEEDS_FLOOR + SEEDS_PILOT + SEEDS_REFIT) <= SPENT_OK
    assert len(SEEDS_COUNTED) + len(SEEDS_RESERVE) == 30 and min(SEEDS_COUNTED) == 148 and max(SEEDS_RESERVE) == 177
    # verdict vocabulary on synthetic records (no model value)
    rec = {"form": "interval", "centre": 0.195, "sd": 0.0179}
    g = np.random.default_rng(0)
    full_in = 0.195 + 0.008 * g.standard_normal(10)
    assert q1_verdict(rec, full_in)[0].startswith("REPRODUCED")
    assert "below band" in q1_verdict(rec, full_in - 0.15)[0] and "above band" in q1_verdict(rec, full_in + 0.15)[0]
    zero = 0.008 * g.standard_normal(10)
    assert q2_verdict(rec, full_in, zero, "path_quit").startswith("NECESSARY")
    assert "bundle of seven" in q2_verdict(rec, full_in, zero, "bundle")
    assert "wiring check" in q2_verdict(rec, full_in, zero, "msw0") and "wiring check" in q2_verdict(rec, full_in, zero, "bundle")
    assert q2_verdict(rec, full_in, zero, "path_quit", q1_ok=False).startswith("MOVED, FULL MODEL NOT REPRODUCED")
    assert q2_verdict(rec, full_in, full_in + 0.001 * g.standard_normal(10), "path_quit").startswith("NOT MOVED")
    assert q2_verdict(rec, full_in, full_in + 0.10, "path_quit").startswith("WRONG SIGN")
    assert q2_verdict(rec, full_in, full_in - 0.03, "path_quit").startswith("MOVED BUT IN BAND")
    assert q2_verdict(rec, full_in - 0.15, zero - 0.15 + 0.15 * 0, "path_quit").startswith(("OUT OF BAND", "NOT MOVED", "NECESSARY"))
    assert paired_z([1.0] * 10, [1.0] * 10) == (0.0, 0.0)  # Amendment 3 (1): identical values read NOT MOVED with z 0
    assert q2_verdict(rec, full_in, full_in, "path_quit").startswith("NOT MOVED")
    assert paired_z([1.0] * 10, [0.0] * 10)[1] == math.inf
    # rival grid synthetic: r grows with rho; the reproduction set is found, and an unreachable target gives DOES NOT
    syn = [{"R1": {"inf": {str(r): {"r": 0.5 * r + 0.005 * g.standard_normal()} for r in RHO}},
            "R2": {str(r): {"r": 0.1 * r} for r in RHO}} for _ in range(10)]
    v, ok = q3_verdict(rec, syn, "R1", "yes")
    assert v.startswith("RIVAL REPRODUCES AT4_r EQUALLY WELL AT SOME LOADING") and _SB.lit("model/rival_attribution_rc.py@1291-1") in ok, (v, ok)
    assert q3_verdict(rec, syn, "R2", "yes")[0].startswith("RIVAL DOES NOT REPRODUCE")
    assert q3_verdict(rec, syn, "R1", "not-found", ["H1_top"])[0].startswith("GO NOT FOUND UNDER THIS SEARCH")
    assert study_verdict("REPRODUCED: x", {"R1": "RIVAL REPRODUCES x"}).startswith("AT4_r DOES NOT SEPARATE")
    assert study_verdict("REPRODUCED: x", {"R1": "RIVAL DOES NOT REPRODUCE x"}).startswith("AT4_r FAVOURS")
    assert study_verdict("NOT REPRODUCED: x", {"R1": "RIVAL REPRODUCES x"}).startswith("NO COMPARISON")
    assert study_verdict("REPRODUCED: x", {"R1": "GO NOT FOUND UNDER THIS SEARCH x"}).startswith("NO COMPARISON")
    # tuned-row rule
    recs = {"a": {"form": "interval", "centre": 0.0, "sd": 0.1}}
    b5 = [{"a": 0.5 + 0.01 * i} for i in range(5)]
    assert tuned_pass(recs, b5, [{"a": 0.55 + 0.01 * i} for i in range(5)])["a"]["pass"]       # base I ~5, rival ~5.5
    assert not tuned_pass(recs, b5, [{"a": 0.9 + 0.01 * i} for i in range(5)])["a"]["pass"]
    assert tuned_pass(recs, b5, [{"a": 0.1 + 0.01 * i} for i in range(5)])["a"]["pass"]
    assert tuned_pass(recs, b5[:4] + [{}], b5)["a"]["excluded"] and not tuned_pass(recs, b5, b5[:4] + [{}])["a"]["pass"]
    # formation: rho 0 returns the noise, rho 1 the index; diagnostics flag a static trait
    x, e = g.standard_normal(500), g.standard_normal(500)
    assert np.allclose(formed(x, e, 0.0), zs(e)) and np.allclose(formed(x, e, 1.0), zs(x))
    assert diagnostics(x, x, x, x, x, x)["D2_static"]
    # registration gate refuses without a registration
    if not REGISTRATION.exists():
        try:
            gate("selftest")
            raise AssertionError("gate did not refuse")
        except SystemExit as ex:
            assert "REFUSED" in str(ex)
    # narrow switches and identity checks (N 500, spent seed 20, 30 days)
    nar = check_narrow()
    assert all(v["ok"] for v in nar.values()), nar
    idc = identity_checks()
    assert idc["pass"], idc
    print("selftest PASS: helper hash, NO_ATTR_OV, seeds, every verdict string, tuned rule, formation, gate refusal; "
          f"narrow switches {json.dumps({k: v['changed'] for k, v in nar.items()})}; identity "
          f"{json.dumps({k: (v if isinstance(v, str) else len(v)) for k, v in idc['cases'].items()})} (differing fields)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "job":
        job(json.loads(sys.argv[2]))
    elif cmd == "lean":
        lean(json.loads(sys.argv[2]))
    elif cmd == "ident":
        ident_case(sys.argv[2])
    elif cmd == "selftest":
        selftest()
    elif cmd == "floor":
        floor()
    elif cmd == "floor-report":
        floor_report(json.loads((OUT / "floor-pilot.json").read_text())["gamma_star"])
    elif cmd == "run":
        run_all()
    else:
        raise SystemExit(f"unknown command {cmd!r}")
