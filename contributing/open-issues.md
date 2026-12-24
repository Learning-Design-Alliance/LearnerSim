# Open issues, generated from the model's registries

Written by `python3 tools/issue_list.py`; do not edit by hand. Every row is read off a registry the model keeps (the tool's docstring says which), so the list moves with the model. These are not GitHub issues yet: the maintainers open them. Anyone may take any row, or start a study no row names (CONTRIBUTING.md).

| kind | open | issue template |
|---|---:|---|
| [Help a mechanism climb a rung](#mechanism-rung) | 31 | per rung (`rung-c*.yml`) |
| [Source a constant](#unsourced-constant) | 194 | `add-source.yml` |
| [Fill a target's estimand (T1)](#target-estimand) | 31 | `add-source.yml` |
| [Give a target a fingerprint](#target-fingerprint) | 75 | `rung-c4-data-test.yml` |
| [Confirm a target's age match](#target-age) | 0 | `add-source.yml` |
| [Build or score a rival](#rival-unscored) | 57 | `propose-rival.yml` |
| [Run an experiment that separates a rival](#experiment) | 21 | `experiment.yml` |
| [Grouped work (several registry entries, one issue)](#group) | 2 | per member's kind |
| [Maintenance and release work](#maintenance) | 8 | none |

419 issues in all. Ids are stable (`<kind>/<entry>`); `open-issues.json` holds every field.

## Help a mechanism climb a rung

<a id="mechanism-rung"></a>

| mechanism | rung | next | focus | what blocks it | next step |
|---|---|---|---|---|---|
| state-estimation | C1 | C2 | 4100 | C2 integrated: no harness target reads the estimator (STATE_SOURCE switch not built). Isolated C3/C4: W1 NOT RECOVERED (over-confident, biased up +0.3 to +0.75 as answers grow; 80% of the 16+ bias is MC guessing and recognition read as competence, W3 probe; the over-confidence, slope 0.65, is no probed term), W2 NOT RECOVERED (pooled prior biased about +0.9; a first-encounter prior takes E0 to +0… | triage stopped (traces/estimator_recovery.md D.6): with every nuisance term and the known-state switch off, W1 coverage at 16+ is .25 (bias +0.04), so the over-confidence is not the state form. Next, a form/calibration diagnosis: W1-B scored with items and prior re-fitted on its own answers (oracle calibration). The known-state mixture form (pi_k(s)(1-slip) + (1-pi_k(s)) sigmoid(a(s-b))) is propo… |
| observation-measurement | C2 | C3 | 3075 | C3: on the default path IDIO_SD, the item SDs and the rater SD are judgement (OBS_2PL carries sourced item SDs, discrimination and MC asymptote; screened and flown from, but not the default path; IDIO_SD only bounded < .35); C5 needs validation for each task distribution and context a performance claim names | fit 1PL vs 2PL on a held corpus's item responses and size IDIO_SD and the item SDs by a pre-stated rule (C3) |
| memory-forgetting | C1 | C2 | 1656 | C2: the target form (MEM_FLOOR) is specified, not built; the current form's floor is known-wrong | flight 1 measures short-gap retention on real learners with the memory rivals carried as a flagged band (traces/memory_ensemble.md); P3 is retired, the discriminators need a designed study (COMMUNITY-STUDIES.md); the ASSISTments Longitudinal sign-up is lifted (obtained by the maintainer under the terms of the dataset) |
| spacing | C2 | C3 | 1056 | C3: 1 of 10 constants sourced; SP_G2 and SP_FAIL are judgement and SP_FAIL a suspected compensating constant. C4: S1-S3 (out/audit/c1-drafts-2026-11-24/spacing.md) need a review design with two post-review delays; no such school-maths data are held. C2 residual: the closed-form cases are in checks.py SpacingClosedForm (4 Dec 2026); the null space_off is an ablation, with no byte-identity run of i… | C3: a pre-stated fitting rule for SP_G2 and SP_FAIL on spent data (development only), or a source for their sizes; spacing still rides with the memory rivals' flagged band. Done 4 Dec: checks.py SpacingClosedForm (the success multiplier 1 + SP_G2 gap/(gap + h), capped at HALF_MAX, the failure multiplier SP_FAIL, no change within a day or before a first practice, at planted h and gap and at S1-S3'… |
| misconceptions | C1 | C2 | 700 | C2: checks.py covers the readout (c4e checks on fires, intuitive_fires, FRAG_H) but has no closed-form case for the change rule (correct_error priority and cue update, SPILL, refutation_lesson, weekly teacher cue); C4: S3 has no target or analysis (Eedi 2024 labels untried), S5 no sized source | checks.py closed-form cases for correct_error, SPILL and refutation_lesson on planted fragments; then a study of whether the Eedi 2024 misconception labels link questions (S3) and the item-level KP-a statistic |
| familiarity-recognition | C2 | C3 | 540 | C3: FAM_G, FAM_LESSON and FAM_REC are judgement, with no pre-stated fitting rule on spent data; C4: S2-exp needs an experiment, S3 stem-equivalent pairs at school age (none held); a strand must read state-trace analysis (Dunn 2008) before S1 is registered. C2 residual: the closed-form cases are in checks.py FamiliarityClosedForm (4 Dec 2026); the lesson gain FAM_LESSON (1 - f) has no closed-form… | the S2-exp world computation of D (the C1 signature's size, computed before any registration); C3 needs a pre-stated fitting rule for FAM_REC, FAM_G and FAM_LESSON on spent data. Done 4 Dec: checks.py FamiliarityClosedForm (observed() on MC and CR at planted q, f, lure; one attempt's familiarity gain FAM_G (1 - f) with gen 0 leaving theta; the familiarity floor .5 x peak and the half-life times F… |
| attribution-persistence | C1 | C2 | 460 | C2: no checks.py closed-form case for attribute() (the softmax probabilities, the helplessness increments HELP_TAU and -EFF_TAU, no success effect) or quit_chance; C4: S1 and S6 need the within-learner ASSISTments harness with a floor; S2 needs mindset beside logged practice (no dataset held); S4 needs NSLM access | checks.py closed-form cases: attribute() probabilities at planted inputs (P(ability \| fail) .155 / .28 / .08 at mindset 0 / -1 / +1), helpless += HELP_TAU and -= EFF_TAU, nothing moved by a success; quit_chance against its logit; then fix the AT5 dose (.33 SD) |
| peer-help-networks | C1 | C2 | 352 | C2: no checks.py closed-form case for make_friends (mutual below the cap), helper selection exp(HELP_SEL share) and the explain/answer/pass rule; C4: no help-nomination dataset is held or open (every network signature rests on published tables at ages 11-14), no corpus logs who explains | checks.py closed-form cases: make_friends mutual below F_MAX, the helper-choice weights exp(4 share), the explain gate on eligible events; then narrow the M4 band to the mean's uncertainty |
| coupling | C2 | C3 | 153 | C3: C_COUPLING, M0 and R_INTRINSIC are judgement (no pre-stated fitting rule, and no spent statistic identifies rho(M) apart from the common cause k_tilde; NWa_r suspected cause). C2 residual: no byte-identity run for an off switch (no_coupling is C_COUPLING .05, not 0; ABL_GROWTH_COUP 1 + ABL_ANCHOR 2 restates C_COUPLING 0 by the code comment, not by a run) | C3 needs a statistic that identifies the coupling strength apart from the common cause (a within-learner cross-component growth statistic on spent step data, rule written first); then the K55-a joint stub. Done 20 Nov: checks.py CouplingClosedForm (rho(M) = C_COUPLING, zero diagonal, symmetric, M proportional to Omega Omega^T + M0, L = k_tilde + M theta, rest point (I - M)^-1 k_tilde on one learn… |
| lesson-attachment | C1 | C2 | 128 | C2: no checks.py closed-form case for lessons() (the gain line, the encoding gate, the half-life set from A) or anchor_strength(); C4: no held corpus has an organiser or lesson-skip manipulation, and no lesson simulator statistic exists (isolation harness none); organiser=True is never called | checks.py closed-form cases for lessons() at planted theta, L, A (gain = G rate (L - theta)/mean L, the gate p(A), G_UNANCHORED, half-life KC_HALF e^(A - ENC_MID)) and anchor_strength(); then a lesson simulator statistic driving organiser=True |
| help-seeking-gaming | C2 | C3 | 72 | C3: GAME_HARD's size can only be fitted (S1 or GC4; calibrated 2, not registered), sign sourced; the other help and gaming constants are judgement. C2 residual: judged is checked by exact computation (checks.py HelpSeekingClosedForm), the ask probability and the onset logit by a code-token match of their lines (they sit inside attempt's draws); byte-identity with GAME_HARD 0 from g2-gaming. C4: S… | register GAME_HARD (calibrated 2) with S1 as its pre-stated fitting statistic, on spent data (development only); done 20 Nov: checks.py HelpSeekingClosedForm |
| cognitive-load | C1 | C2 | 64 | C2: the chunked route skipping item_ext is a likely defect (known_gaps; EXT_ALL_ROUTES off); no checks.py case | decide EXT_ALL_ROUTES as defect or design, and a single-learner closed-form check of overload; then a no_load ablation |
| goals-behaviour | C1 | C2 | 60 | C2: no checks.py closed-form case for the goal terms in effort, skipping, careless and harvest logits; C3: GOAL_SCALE fitted on G1 (goal-refit); C4: S1 needs goals, value and logged behaviour in one on-age sample, S3b two-wave goals (none held) | checks.py closed-form cases: the harvest logit and its latent r with each goal (-.19 MAP, +.253 WA at planted inputs), the skip and effort goal terms at GOAL_SCALE; then apply the G4 age correction |
| response-and-within-task-learning | C0 | C1 | 50 | C1: a falsification signature is not written. Carried to C3: FAIL_LEARN .5 sits at the lower edge of its sourced range (centre .9); the relative-rate form and the effort factor rest on analogues; the blend weight .5 and the log unit 1.6 are judgement | write the falsification signature (a gain per opportunity outside the sourced .02-.12 log odds, or failed recalls learning more than successes, counts against the form); the blend weight per task type, the log curve's scale and FAIL_LEARN against its range are C3 matters |
| belonging-identity | C1 | C2 | 32 | C2: no checks.py closed-form case for belonging() (afford x sigmoid), the weekly appraisal and identity updates, or engagement and teacher support; C4: every signature needs on-age data (none held with belonging beside standing); C5: B1 off-age (route: ECLS-K:2011 grade 5, TIMSS 2019 grade 4) | checks.py closed-form cases: belonging = afford sigmoid(app_trait + app_state) at planted inputs, one weekly appraisal step (RHO_APP toward BS_TEACH tsup + BS_PEER peer + BS_REC z - BS_STEREO stereo low), identity and teacher-support steps; later (C5) an on-age belonging-achievement band |
| option-elimination | C1 | C2 | 32 | C2: no checks.py closed-form case for lure_pick and the elimination draws; C4: S3 needs non-holders marked (a misconception-labelled response set or CR twins: an Eedi data request or an item design), S4 school-age stem-equivalent MC and CR, S2 coded items; S1 needs the Eedi T-or-S reading | checks.py closed-form cases: lure_pick(frac) = lures/n + (n - lures)/n frac at planted frac, and the share of a non-fragment wrong answer on the lure; then state Eedi's T-or-S reading and the target-option definition for S1 |
| chunking | C0 | C1 | 20 | C1: the specification (out/audit/c1-drafts-2026-11-06/chunking.md, revisions of 24 Nov) failed the cross-family check after three revisions: the null signature's size is now a function of the worked route's overload, but its subgroup bound (.044) does not follow from the subgroup as defined (over_w, m and eta_w are not held by the selection); the all-fail bound under history-dependent attempts is… | close the C1 gaps the third 24 Nov cross-family check left (out/audit/c1-drafts-2026-11-06/chunking.md, round 3) and re-run c1_crosscheck.py; the relational-state redesign stub stays the route past C4 |
| effort-state | C0 | C1 | 15 | C1: a falsification signature is not written. Carried to C3: four terms rest on analogues (class incentive, daily noise, rapid-guess rule; the goal weights' sizes are judgement); the model's +.1 on performance-approach against a unique effect of about 0 (Putwain et al. 2018); five terms (value motive, conscientiousness, identity x difficulty, helplessness, stamina) name sources whose read level i… | write the falsification signature (a lesson-level share of effort variance outside the sourced 17-41%, or rapid guesses above chance accuracy, counts against the form); read the five unspecified sources; a test of the engagement half-life against the sourced 3.5-9.5 weeks (the model's 8 is outside the 2016 value) |
| parental-help | C2 | C3 | 6 | C3: the .5 and -.8 slopes and PARENT_HELP .5 are judgement, with no pre-stated fitting rule on spent data. C2 residual: the assignment is checked against its expectation on the built world (4 SE) and by a code-token match, the optional-slot help line by a code-token match (checks.py ParentalHelpClosedForm). C4: Silinskas 2013 and Moroni 2015 unread (may sink F1 or F2), and no help on assigned wor… | read Silinskas 2013 and Moroni 2015 in full and check the ECLS-K:2011 homework-help items (weeks) before 3a and 3c are registered; PA1 stays report-only |
| age-development | C1 | C2 | 0 | C2: no checks.py closed-form case for capacity, puberty() or the weekly fit term. C3: 18 of 18 constants judgement, no target reads the mechanism (influence 0). C4: S1 needs surveys with a pubertal rating by school type, S2 self-concept at fixed standing across ages, S3 accuracy on overloaded items at matched knowledge across ages (out/audit/c1-drafts-2026-11-24/age-development.md); none register… | a checks.py closed-form case for capacity (3 + .8 b + .25 (age - 8.5)), puberty() and the weekly fit term (S1's -.144 and -.072 per year), then register adolescence.py rows in targets.yaml |
| attendance | C0 | C1 | 0 | C1: a falsification signature is not written. Carried from C0 to C3: the per-day cost check is UNRESOLVED (a calibration item); the fixed count per learner contradicts the sources' spread; chronic absence concentrated in some learners and classmates' absences are not modelled; the cost rises about fourfold from grade 3 to grade 5 in North Carolina (Aucejo & Romano Table 10), where the model has n… | write the falsification signature (a within-student cost a day outside .004-.010 SD, or one not linear in days missed, counts against the make-up form); then a per-learner distribution of absence and a registered check against the same band (C3) |
| carry-over | C0 | C1 | 0 | C1: a falsification signature is not written. Carried to C3: both routes rest on analogues; Carroll's interaction (poor conditions cost most for learners low in ability to understand instruction) is not modelled; CARRY_KAPPA and CARRY_TAU are to be fitted to Chetty, Friedman & Rockoff 2014b Appendix Table 10 t+1 to t+4 | write the falsification signature (a persistence profile at t+1 to t+4 outside Appendix Table 10's, or no fade toward about 25%, counts against the form); fit CARRY_KAPPA and CARRY_TAU to it (C3); a fresh held-out check; then switched on and validated in the next release |
| discrimination | C1 | C2 | 0 | C2: no checks.py closed-form case for P(confuse) and the disc update (no growth in blocked practice or in test sittings); C4: S1 needs the on-age harness and the confusion flag logged; S4 and S5 lean against the form on held data, weakly | checks.py closed-form cases: P(confuse) for a planted pair (sim, disc), disc growth by D1_G (1 + DISC_ERR) on an uncued confused choice that follows a different component the same day, no growth when cued, in a blocked run or in test_score |
| discussion-persuasion | C1 | C2 | 0 | C2: no checks.py closed-form case for the switch probability, forced agreement or co-construction rate (the rig-1 isolation harness, item discussion-persuasion-rig1, is an isolation test, not C2 integrated); signatures 3.2 and 3.3 wait on an item-stratified M1 and the re-specified M2 (Tudge 1986) being registered | checks.py closed-form cases for discuss_pairs/revise (switch probability on planted pairs, ARG 0 byte-identity, co-construction rate); register the stratified M1 and the Tudge 1986 M2; read Trouche et al. 2014 Exp. 4's rates (sizes 3.1 at school age) |
| item-memory | C1 | C2 | 0 | C2: no checks.py closed-form case for retrievability, update_stability and the mem line (the isolated C2 is provisional); C3: MEM_FAST_DAYS above the floor-corrected XES3G5M half-life; C4: 3.2 needs a new paired spacing design, TC1 a registration, and v7p5 implemented for the test | checks.py closed-form cases: retrievability (1 + F t/S)^-C, the success and failure stability updates, and the mem line at planted lags; then port v7p5 for TC1 |
| known-state | C1 | C2 | 0 | C2: the closed-form cases for known() and respond() are in checks.py KnownRespondClosedForm (3 Dec 2026, issue #28); the rung is not yet moved. C3: SLIP's spread (per skill, per learner) is a parameterisation question (S3, S3p); C4: no discriminating target yet (S1b, S3, S3p need registering on held logs, positivity first: tutors stop at mastery) | positivity counts for S1b and S3p on ASSISTments 2009-10; done 3 Dec: checks.py KnownRespondClosedForm (known(frac) = USE_KNOWN sigmoid(KN_K (frac - AUTOMATED)) and respond(q, kn) at planted values) |
| self-concept-comparison | C1 | C2 | 0 | C2: no closed-form check of the update's fixed point; C3: A fitted to rows now report-only, V8E2 edges (open_items) | an age-10 test-based far-contrast row (or a zero arm), then a closed-form check of the update |
| summer-break | C0 | C1 | 0 | C1 (stated reason it stays at C0, 24 Nov): its only target, P13_summer_loss, is the one its constants were tuned to, and no untuned registered target tests it (targets registry and the data atlas searched; SU5_true_r and SU1_sd_change_ratio are checks, not targets, and row 243 dials to them); disclosed, out/release/disclosures-draft.md section 34 | a held-out second-summer instrument (SU rows) |
| task-class-rich-tasks | C1 | C2 | 0 | C2: no checks.py closed-form case for rich_score (the psi scaling 2 sigmoid(-psi) of unautomated elements, the overload, the wrong-turn chance); C4 blocked on data (4b exposure logs beside rated rich tasks, 4c a crossed class x setting assessment); 4a registrable from Shavelson et al. 1993 once a two-occasion simulator statistic exists, and its published value already points against T1 | checks.py closed-form cases for rich_score at planted psi, x, level and state; then register 4a with a two-occasion statistic (diag/c1_rich_occasion.py is the development version) |
| transfer-span | C2 | C3 | 0 | C3: SPAN0, SPAN_G, SPAN_CASE, SPAN_CMP, SPAN_INV, NOTICE_K and NOTICE_0 are judgement; TF and TG are off-age and read sign-only, so no spent statistic fits them by a pre-stated rule. C2 residual: the notice gate and the far-success span growth are checked by a code-token match of the specified lines (checks.py TransferSpanClosedForm), case_lesson by an exact computation; no byte-identity run of n… | read Schwartz & Martin 2004 in full (arm means, SDs, n per test version) so S2 can be registered; apply the staged TF sign-only correction; C3 needs an on-age far-transfer statistic with a pre-stated fitting rule |
| value-achievement | C2 | C3 | 0 | C3: no P, R1 or R3 setting qualifies in three rounds; the binding rows rest on unaudited mappings; the TIMSS data test already separates P from R4, so C4 is near once C3 holds | level-1 triage after the stop rule: the estimand audit of V8E_ach_to_value and V8E_r_value_pre (item estimand-audit), then a form diagnosis; no fourth calibration round |

## Source a constant

<a id="unsourced-constant"></a>

| constant | role | load-bearing | drives | used as |
|---|---|---|---|---|
| RHO_SELF | judgement | yes | 13 | weekly relaxation rate of self-concept toward its target (base rule and the V8E2 rule, rho_S) |
| SP_FAIL | judgement | yes | 10 | failure shrink: a new day's first failed retrieval of a component multiplies its half-life by SP_FAIL |
| C_COUPLING | judgement | yes | 8 | spectral radius of the coupling matrix M = scale (Omega Omega^T + M0), zero diagonal set before normalising |
| FLOOR_FRAC | judgement | yes | 7 | forgetting floor of a component: max(theta0, FLOOR_FRAC * peak); familiarity's floor is min(FLOOR_FRAC * ROLE_FLOOR_FAM, 1) * fam_peak |
| SP_G2 | judgement | yes | 7 | spacing gain: a new day's first successful retrieval multiplies a component's half-life by 1 + SP_G2 (1 - R), R = 1 / (1 + gap / half) |
| ZETA | judgement | yes | 4 | weight of the daily state tau in the response logit (practice and tests) |
| BETA_LAMBDA | judgement | yes | 3 | slope of the half-life at teaching on anchor strength: half = KC_HALF exp(BETA_LAMBDA (A - ENC_MID)) |
| EFF_TAU | judgement | yes | 3 | effort gained after an effort or strategy attribution |
| HELP_TAU | judgement | yes | 3 | effort lost after an ability-attributed failure (helplessness), decaying by HELP_DECAY a day |
| M0 | judgement | yes | 2 | weak coupling added to every component pair before normalising (shared processes) |
| CHUNK_COUNT | judgement |  | 6 | joint practices of a hyperedge needed for readiness |
| CHUNK_LEVEL | judgement |  | 6 | share of limit every component of a hyperedge must pass before a chunk can form |
| DISC_H0 | judgement |  | 6 | base discovery hazard per composite attempt |
| DISC_K | judgement |  | 6 | slope of the discovery hazard on readiness |
| IMPASSE | judgement |  | 6 | discovery boost after a failure (impasse) |
| PK0 | judgement |  | 6 | chunked-route probability at discovery |
| PROF0 | judgement |  | 6 | starting proficiency of the chunked route |
| PROF_RATE | judgement |  | 6 | proficiency gain of the chunked route per use |
| RT_CHUNK | judgement |  | 6 | response time of the chunked route (s) |
| TAKEOVER | judgement |  | 6 | logistic takeover rate of the chunked route (pK += TAKEOVER pK (1 - pK)) |
| AB0 | judgement |  | 5 | attribution softmax weight AB0 (world.py v6b) |
| AB_BETA | judgement |  | 5 | attribution softmax weight AB_BETA (world.py v6b) |
| CLIM_W | judgement |  | 5 | attribution softmax weight CLIM_W (world.py v6b) |
| EX0 | judgement |  | 5 | attribution softmax weight EX0 (world.py v6b) |
| MS_W | judgement |  | 5 | attribution softmax weight MS_W (world.py v6b) |
| STAB_W | judgement |  | 5 | attribution softmax weight STAB_W (world.py v6b) |
| STYLE_DOM | judgement |  | 5 | attribution softmax weight STYLE_DOM (world.py v6b) |
| STYLE_GEN | judgement |  | 5 | attribution softmax weight STYLE_GEN (world.py v6b) |
| TASK_W | judgement |  | 5 | attribution softmax weight TASK_W (world.py v6b) |
| AUTOMATED | judgement |  | 4 | share of limit at which a component counts as automated (known state, load, behaviour) |
| ANSWER_AI_P | judgement |  | 3 | chance a handed answer is right (answer AI, a friend's answer, intrusive parent help) |
| G_PRACTICE | fitted |  | 3 | practice gain per attempt G * effort * exp(-GAMMA_L overload) (1 - theta / L) |
| RG0 | judgement |  | 3 | rapid-guess logit intercept, sigmoid(RG0 + RG_K (0.4 - judged chance)) |
| RG_K | judgement |  | 3 | rapid-guess logit intercept, sigmoid(RG0 + RG_K (0.4 - judged chance)) |
| ENC_MID | judgement |  | 1 | centre of the encoding sigmoid and of the anchored half-life exponent (A - ENC_MID) |
| R_INTRINSIC | judgement |  | 1 | intrinsic mutualism growth per school day r theta (1 - theta / L) |
| V8E2_SKIP | judgement |  | 1 | value -> skip logit per SD (kept under V8E5) |
| AB_PAV | judgement |  | 0 | world.py: - A failure put down to ability lowers self-concept (AB_BETA), raises performance-avoidance (AB_PAV) and lowers effort in the domain by HELP_TAU, decaying by HELP_DECAY a day (helplessness; |
| AB_SUCC | judgement |  | 0 | the lift a success gives the ability attribution, before SSB is added (attribute) |
| ACT_DAYS | judgement |  | 0 | world.py line 511 (v5a); no description beyond the code |
| AFF_MEAN | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| AFF_SD | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APPLY_SHARE | judgement |  | 0 | world.py: A share APPLY_SHARE of constructed short items are new instances away from the taught context (distance U(0.1, 0.5)); recall items sit at distance 0. |
| APP_MEAN | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APP_SD | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APT_S | judgement |  | 0 | world.py line 393 comment: share of the learner-level ceiling variance moved to broad aptitudes (quantitative, verbal); own stream |
| ARG | judgement |  | 0 | world.py: A partner's answer persuades through confidence and through the reason that comes with it: ARG * (s_other - s_self), where s is the share of limit on the component for a right answer (an un… |
| ASSIST_ETA | judgement |  | 0 | logits an assisted attempt adds to the chance of a right answer (attempt) |
| ASSIST_STEPS | judgement |  | 0 | how many unautomated elements an assisted attempt takes off the load (attempt) |
| BEL_SKIP | judgement |  | 0 | world.py line 536 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| BS_PEER | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_REC | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_STEREO | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_TEACH | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| CARELESS | judgement |  | 0 | world.py line 523 (v5b); no description beyond the code |
| CARELESS_PAP | judgement |  | 0 | world.py line 523 (v5b); no description beyond the code |
| CEIL_B | judgement |  | 0 | the ceiling's shared learner factor general = CEIL_B b + CEIL_H h, cross-topic correlation without coupling |
| CEIL_H | judgement |  | 0 | h's weight in the ceiling's shared factor |
| CHOOSE_COMPOSITE | judgement |  | 0 | choose(): share of composite items |
| CHOOSE_NEWEST | judgement |  | 0 | choose(): share of practice on the newest component |
| COPY_RIGHT | judgement |  | 0 | the chance that a copied answer is right |
| CO_CONSTRUCT | judgement |  | 0 | world.py: Partners who are both wrong reach the right answer together with probability CO_CONSTRUCT times their mean share of limit. |
| CUE_EVERY | judgement |  | 0 | world.py: A share EVERY_SHARE of each misconception component's trap items is framed in everyday terms, and everyday framing cues the correct schema less (its share of limit counts CUE_EVERY times). |
| D2_B | judgement |  | 0 | IL_D2: logits of execution per unit of commonality r x (1 - s) |
| D2_G | judgement |  | 0 | IL_D2: commonality gained per same-kind attempt, D2_G (1 - r) |
| DAILY_SD | judgement |  | 0 | world.py line 494 (v0, set before any run); no description beyond the code |
| DISC_ERR | judgement |  | 0 | world.py: Discrimination grows by DISC_G each time the choice is made, DISC_ERR times more after a wrong choice; it does not grow in blocked practice, where the block announces the component. |
| DISC_G | judgement |  | 0 | world.py: Discrimination grows by DISC_G each time the choice is made, DISC_ERR times more after a wrong choice; it does not grow in blocked practice, where the block announces the component. |
| DUR_PW_A | judgement |  | 0 | DUR_FORM 1: the power law's exponent |
| DUR_PW_C | judgement |  | 0 | DUR_FORM 1: the power law's time scale as a share of the component half-life h, k(t) = (1 + t/(C h))^-A |
| DUR_TR_HX | judgement |  | 0 | DUR_FORM 2: the slow part's half-life as a multiple of h |
| DUR_TR_PHI | judgement |  | 0 | DUR_FORM 2: the share of the above-floor durable gain in the fast part |
| DUR_TR_TAU | judgement |  | 0 | DUR_FORM 2: the fast part's e-folding in calendar days |
| EFF_HALF | judgement |  | 0 | world.py: Effort has a learner-level part that carries over from day to day with a half-life of EFF_HALF school days (fatigue, other priorities, threat last for days), beside the daily part (prompted… |
| ENC_FLOOR | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| ENC_K | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| ENGAGE_HALF_LIFE | judgement |  | 0 | world.py: A learner-level engagement state with a half-life of ENGAGE_HALF_LIFE weeks moves both effort and learning rate (prompted by P7b and P8: standing still did not drift). |
| ENGAGE_SD | judgement |  | 0 | world.py line 506 (v0, set before any run); no description beyond the code |
| EVERY_SHARE | judgement |  | 0 | world.py: A share EVERY_SHARE of each misconception component's trap items is framed in everyday terms, and everyday framing cues the correct schema less (its share of limit counts CUE_EVERY times). |
| EXPLAIN_GAIN | judgement |  | 0 | world.py line 529 (v5c); no description beyond the code |
| E_INNER | judgement |  | 0 | world.py: An unmastered component poses 1 + E_INNER * (1 - theta/L) elements, as in a separate study (prompted by P4: in v0 a novice was never overloaded). |
| FAIL_FRAC | judgement |  | 0 | world.py line 375 (v0, set before any run); no description beyond the code |
| FAIL_LEARN | judgement |  | 0 | world.py: An attempt's gain is multiplied by 1 for a success through recall and FAIL_LEARN for a failure (feedback still teaches) or a success through recognition alone. |
| FAM_G | judgement |  | 0 | world.py: Each learner and component has a familiarity f in [0, 1], raised by any exposure (FAM_G per attempt, FAM_LESSON per lesson, including being shown the answer) and forgetting while unused wit… |
| FAM_LESSON | judgement |  | 0 | world.py: Each learner and component has a familiarity f in [0, 1], raised by any exposure (FAM_G per attempt, FAM_LESSON per lesson, including being shown the answer) and forgetting while unused wit… |
| FAM_REC | judgement |  | 0 | world.py: A multiple-choice item is answered by recall q or, failing that, by recognition: P = 0.25 + 0.75 (q + (1 - q) FAM_REC f). |
| G9_M1_M | judgement |  | 0 | M1's stability multiplier for a success at R = e^-1 (G9 5) |
| GAME_BASE | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_BURST | judgement |  | 0 | world.py: - Goals act through behaviour: effort rises with mastery and falls with work avoidance; help requests rise with mastery and fall with performance-avoidance; gaming comes in bursts (mean GAM… |
| GAME_DISP_SD | judgement |  | 0 | world.py: Each learner has a stable propensity to game and to harvest answers, added to those behaviours' logits (spread GAME_DISP_SD, HARV_DISP_SD). |
| GAME_FRUST | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_PRIOR | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_VALUE | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAMMA_L | judgement |  | 0 | world.py: **Practice.** Each attempt trains the components the item needs, by G * effort * exp(-GAMMA_L * overload) * (1 - theta/L). |
| GAMMA_R | judgement |  | 0 | world.py: **Response.** eta = A(C) - delta + memory + idiosyncratic(learner, item) + ZETA * tau - GAMMA_R * overload + context familiarity (rich tasks) + support, with C = 0.5 min + 0.5 mean over the… |
| GOAL_CLIMATE | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_DECAY | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_DOMAIN_SD | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_FAIL | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_SHOCK_SHARE | judgement |  | 0 | the share of the weekly change's variance common to all subjects |
| G_LESSON | fitted |  | 0 | lesson gain G_LESSON * rate * (L_k / mean L_k) (1 - theta / L) |
| G_STAB | judgement |  | 0 | item stability gain multiplier (replaces FSRS's e^w8 (11 - D)) |
| G_TASK | judgement |  | 0 | world.py: Each learner knows how to do each of N_TASK_CLASSES kinds of whole task (the procedure, materials and how the parts fit): psi, standard normal at the start (experience outside school), fixe… |
| G_UNANCHORED | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| HARV_BASE | judgement |  | 0 | world.py line 525 (v5b); no description beyond the code |
| HARV_DISP_SD | judgement |  | 0 | world.py: Each learner has a stable propensity to game and to harvest answers, added to those behaviours' logits (spread GAME_DISP_SD, HARV_DISP_SD). |
| HARV_MAP | judgement |  | 0 | world.py line 525 (v5b); no description beyond the code |
| HARV_PAP | judgement |  | 0 | world.py line 525 (v5b); no description beyond the code |
| HARV_WA | judgement |  | 0 | world.py line 525 (v5b); no description beyond the code |
| HELP_DECAY | judgement |  | 0 | world.py: - A failure put down to ability lowers self-concept (AB_BETA), raises performance-avoidance (AB_PAV) and lowers effort in the domain by HELP_TAU, decaying by HELP_DECAY a day (helplessness; |
| HELP_MAP | judgement |  | 0 | world.py line 526 (v5b); no description beyond the code |
| HELP_PAV | judgement |  | 0 | world.py line 526 (v5b); no description beyond the code |
| HELP_PROP | judgement |  | 0 | world.py line 513 (v5a); no description beyond the code |
| HELP_SEL | judgement |  | 0 | world.py: Help goes to a friend chosen with weight exp(HELP_SEL * share of limit on the component), not always to the most able one, so help is exchanged across components; a learner with no friends… |
| HINT_BOOST | judgement |  | 0 | world.py: Before answering, a learner may ask for a hint when success looks unlikely; a hint removes two unautomated elements, supplies knowledge worth HINT_BOOST logits (v5a2: in v5a a hint only low… |
| HINT_GEN | judgement |  | 0 | world.py: Before answering, a learner may ask for a hint when success looks unlikely; a hint removes two unautomated elements, supplies knowledge worth HINT_BOOST logits (v5a2: in v5a a hint only low… |
| IDC | judgement |  | 0 | world.py: Effort gains IDC * identity * yesterday's difficulty: difficulty read as identity-congruent raises effort, incongruent lowers it (Oyserman et al. 2006). |
| IDIO_SD | judgement |  | 0 | world.py line 382 (v0, set before any run); no description beyond the code |
| ID_REC | judgement |  | 0 | world.py: - Identity with the domain's community moves slowly toward the belonging logit plus ID_REC * standing. |
| MC_SHARE | judgement |  | 0 | world.py line 512 (v5a); no description beyond the code |
| MEM_DUR | judgement |  | 0 | world.py: In skill items the durable store adds at most MEM_DUR logits: the lasting gain from practice lives in the component, not the item. |
| MIS_ARG | judgement |  | 0 | world.py: A partner's answer persuades through confidence and through the reason that comes with it: ARG * (s_other - s_self), where s is the share of limit on the component for a right answer (an un… |
| MIS_CORRECT | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| MIS_FLOOR | judgement |  | 0 | world.py: On a trap item the misconception answers instead of the correct schema with probability sigmoid(MIS_K (mu - share of limit)); feedback on a trap error weakens mu in proportion to the correc… |
| MIS_GROW | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| MIS_K | judgement |  | 0 | world.py: On a trap item the misconception answers instead of the correct schema with probability sigmoid(MIS_K (mu - share of limit)); feedback on a trap error weakens mu in proportion to the correc… |
| MIS_PASS | judgement |  | 0 | world.py line 529 (v5c); no description beyond the code |
| MIS_PREV | judgement |  | 0 | world.py: MIS_PER_DOMAIN components per taught domain carry an intuitive misconception, held by MIS_PREV of learners at a strength mu. |
| MN_A | judgement |  | 0 | how much anchor a mnemonic adds in the chance that a lesson item is rescued |
| NOTICE_0 | judgement |  | 0 | world.py: Beyond the taught context the learner must first notice that the component applies: success x sigmoid(NOTICE_K (span - distance) + NOTICE_0), replacing v6a's graded penalty. |
| NOTICE_K | judgement |  | 0 | world.py: Beyond the taught context the learner must first notice that the component applies: success x sigmoid(NOTICE_K (span - distance) + NOTICE_0), replacing v6a's graded penalty. |
| OMEGA_HIST_SCI | judgement |  | 0 | the argument components q6-7: history on science |
| OMEGA_HIST_VERB | judgement |  | 0 | build's coupling loading of history q0-2 on verbal |
| OMEGA_SCI_HIST | judgement |  | 0 | the argument components q6-7: science on history |
| OMEGA_SCI_MATHS | judgement |  | 0 | build's coupling loading of science q0-2 on maths (three science components also in maths) |
| PARENT_HELP | judgement |  | 0 | world.py line 530 (v5c); no description beyond the code |
| PEER_SHARE | judgement |  | 0 | world.py: A help request goes to the most able friend PEER_SHARE of the time. |
| PG_DAYS | judgement |  | 0 | days the class practice game runs (patterns n1_tipping) |
| PRAC_M | judgement |  | 0 | PRAC_SEL: the number of items nearest the target among which one is drawn (keeps item variety) |
| PRAC_NOISE | judgement |  | 0 | PRAC_SEL: SD (logit) of the teacher's error in estimating a learner's ability, own random stream |
| PREREQ_P2_MIN | judgement |  | 0 | the share of a component's largest prerequisite weight that a link needs to count as a direct prerequisite (form 2) |
| PREREQ_RHO | judgement |  | 0 | how fast a prerequisite's weight falls with each step back in the curriculum: W = PREREQ_RHO^(q-1-j) |
| PREREQ_SOFTMIN_K | judgement |  | 0 | how sharply the soft minimum follows the weakest prerequisite (form 2) |
| PROT_BASE | judgement |  | 0 | world.py: - Protest: on self-directed attempts, a deliberate wrong answer with logit PROT_BASE - PROT_K * belonging logit (behaviour code 4; teaches nothing). |
| PROT_K | judgement |  | 0 | world.py: - Protest: on self-directed attempts, a deliberate wrong answer with logit PROT_BASE - PROT_K * belonging logit (behaviour code 4; teaches nothing). |
| Q0 | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| QC_T0 | judgement |  | 0 | the slot (1-based) below which the position term is flat |
| Q_AB | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_CLIM | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_MAP | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_PI | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_RUN | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| R30_RET_HALF | judgement |  | 0 | a recalled success multiplies the component half-life by 1 + R30_RET_HALF (1 - p) on any day |
| RATE_B | judgement |  | 0 | world.py: - Learning rate. rate = exp(RATE_B * b + RATE_V * mean value) scales lesson and practice gains: capacity sets how fast expertise is gained (Stern 2017), and motivation, which follows self-c… |
| REFUTE | judgement |  | 0 | world.py line 530 (v5c); no description beyond the code |
| RE_C | judgement |  | 0 | world.py: A success through recall teaches more the less likely it was: gain x (1 + RE_C (1 - p)) / (1 + RE_C / 2), p being the item's chance of success in its format. |
| RHO_APP | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RHO_ID | judgement |  | 0 | world.py line 536 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RHO_TS | judgement |  | 0 | world.py line 537 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RT_BASE | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_HINT | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_PER_ELEM | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_SD | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_SPEED | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| S0 | judgement |  | 0 | world.py: A first successful retrieval sets S = S0; each later success multiplies S by 1 + G_STAB * S^-S_EXP * (exp(R_EFF * (1 - p)) - 1), p being the chance it would succeed, so easy repeats add lit… |
| SC_ERR | judgement |  | 0 | world.py: Correction after a trap error raises it in the error's framing (SC_ERR, SPILL to the other) and weakens the fragment; both scale with confidence before the error, 0.5 + confidence (hypercor… |
| SC_MAX | judgement |  | 0 | world.py: - A teacher who knows the misconception raises the cue weekly in both framings (SC_REF, toward SC_MAX). |
| SC_REF | judgement |  | 0 | world.py: - A teacher who knows the misconception raises the cue weekly in both framings (SC_REF, toward SC_MAX). |
| SIM_MAX | judgement |  | 0 | world.py: Neighbouring components in a domain have a similarity in [0, SIM_MAX]. |
| SKIP_BASE | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_MAP | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_PAV | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_WA | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SLIP | judgement |  | 0 | world.py: **v7d: a known state with a small slip** (PREREGISTRATION.md v7d): the response to a short item mixes a known state, kappa = sigmoid(KN_K (share of limit - AUTOMATED)), answered right but f… |
| SOC_SD | judgement |  | 0 | world.py: Each learner nominates Poisson(N_FRIENDS / 2, scaled by a sociability with spread SOC_SD) classmates by similarity; friends are those nominated either way. |
| SPAN0 | judgement |  | 0 | world.py: Each learner and component has a span (start SPAN0): how far from the taught context the learner sees that the component applies. |
| SPAN_CASE | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPAN_G | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPAN_INV | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPILL | judgement |  | 0 | world.py: - Correction after a trap error, peers and discussion change the priority in the framing where they happen, with SPILL of the change in the other framing; a hybrid formed in a lesson is in… |
| START_H | judgement |  | 0 | the starting level's dependence on h |
| START_SCALE | judgement |  | 0 | starting level theta = START_SCALE k_tilde exp(START_H h); theta0 is also the forgetting floor's lower bound |
| STATE_SD | judgement |  | 0 | world.py line 494 (v0, set before any run); no description beyond the code |
| STEREO_SHARE | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| SUMMER_DAYS | judgement |  | 0 | world.py: A summer break of SUMMER_DAYS calendar days separates the two school years. |
| SUPPORT | judgement |  | 0 | world.py line 489 (v0, set before any run); no description beyond the code |
| SWITCH_K | judgement |  | 0 | world.py: Partners who disagree end on one answer: each takes the other's with probability sigmoid(SWITCH_K (own judged chance - partner's)). |
| TEACHER_KNOWS | judgement |  | 0 | world.py: Each class's teacher knows each misconception with probability TEACHER_KNOWS and, for a taught component whose misconception they know, teaches against it weekly. |
| TRAP_SHARE | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| TS_AE | judgement |  | 0 | world.py: - Agency: agentic engagement each week (mastery goal plus belonging) moves the teacher's support for that learner toward the class teacher's warmth + TS_AE * last week's agentic engagement… |
| V8E5_OV | judgement |  | 0 | optional practice's logit per SD of value (V8E5; replaces V8E2_OPT) |
| VALUE_SD_D | judgement |  | 0 | the day-0 value draw's per-domain SD; see VALUE_SD_G |
| VALUE_SD_G | judgement |  | 0 | the day-0 value draw's shared SD (build; the v8e and v8e2 innovations take the same shape); V8E_SIG0 = hypot(VALUE_SD_G, VALUE_SD_D) |
| WA_SPREAD | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |

## Fill a target's estimand (T1)

<a id="target-estimand"></a>

| target | role | ladder | fields not established | source |
|---|---|---|---|---|
| AT4_r | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| D1_interactivity | held-out | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| D1_trap | held-out | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| G2_heavy_ts | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| G2_partial | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| G2_share_time | diagnostic | T0 | reliability | Ocumpaugh, J., Baker, R. S. J. d., Gaudino, S., Labrum, M. J., & Dezendorf, T. (2013). Field observations of engagement in Reasoning Mind. In Artificial Intell… |
| G4_map | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| G4_skip | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| G4_wa | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| IAFM_delta | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| IAFM_delta_positive | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| IAFM_theta | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| IAFM_theta_below_mastery | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| KPa_intuitive | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| KPc_second_ord | diagnostic | T0 | reliability, timing_lag | Steinle & Stacey 2003, Fig. 3 (grades 4-6, density reconstructed) |
| KPg_gap | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| LC_rho | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| M1_prevail_ratio | diagnostic | T0 | reliability | Levin, I., & Druyan, S. (1993). When sociocognitive transaction among peers fails: The case of misconceptions in science. Child Development, 64(5), 1571-1591.… |
| N2_bottom | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| NWa_r | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P1_gain_1101b | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P1_share_1101b | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P5_item_repeat | tuned | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| P7_level_ratio | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P8_pre_gain | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P8_pre_post | diagnostic | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| P8_pre_post_dis | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| SM_slope | tuned | T0 | reliability | TIMSS & PIRLS International Study Center (2020). Methods and Procedures: TIMSS 2019 Technical Report, chapter 10 (Exhibit 10.7, p. 10.15) and Appendix 10D (pp.… |
| TF_ratio | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| TK_trap | held-out | none | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent |  |
| persistence_1y | diagnostic | T0 | reliability | Chetty, R., Friedman, J. N., & Rockoff, J. E. (2014). Measuring the impacts of teachers II: Teacher value-added and student outcomes in adulthood. American Eco… |

## Give a target a fingerprint

<a id="target-fingerprint"></a>

| target | role | discriminating | basis |
|---|---|---|---|
| AT2_r | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| AT3_beta | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| AT4_r | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| AT5_d | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| BF1_context | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| BF2_ratio | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| C4_bottom | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| C4_gap | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| C4_top | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| DC1_near | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DC2_far | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DC2_gap | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DC3_far_ratio | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DC3_near_ratio | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DC4_near_minus_far | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| DV1_r_maths_verbal | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| ES_day_carry_r | tuned | unspecified | no ablation or rival test recorded here for this row |
| G1R_pap | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| G1_pap | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| G2_partial | held-out | unspecified | not computable: not a finite scalar on every run, or no between-seed variance in the base |
| G2_share_time | diagnostic | unspecified | out/discrimination.json not found |
| G3_pap | held-out | unspecified | not computable: not a finite scalar on every run, or no between-seed variance in the base |
| K55a_near_d | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| K55a_near_ratio_dm | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| KPc_second_ord | diagnostic | unspecified | not in out/discrimination.json (a D0086 key, computed after that run) |
| LA_r | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| LD_high | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| LD_low | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| LE_d | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| M1_neither_gain | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| M1_prevail_ratio | diagnostic | unspecified | out/discrimination.json not found |
| M4N_isolates | diagnostic | unspecified | not in out/discrimination.json (a D0042 key, computed after that run) |
| MF_longgap_drop | tuned | unspecified | no ablation or rival test recorded here for this row |
| MF_longgap_vs_short | tuned | unspecified | no ablation or rival test recorded here for this row |
| N1_high | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| N2_bottom | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| N2_overall | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P10_spurt | held-out | unspecified | not computable: not a finite scalar on every run, or no between-seed variance in the base |
| P10_var_ratio | held-out | unspecified | not computable: not a finite scalar on every run, or no between-seed variance in the base |
| P1_gain_1101b | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| P1_share | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P1_share_1101b | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| P3_d10 | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| P4_expert | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| P4_novice | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| P7_item_ratio | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P9_testing | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| PH_intrusive | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| PH_supportive | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| RE1 | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE2 | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE4_coef | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE4_r | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RF1_d | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| S1_harvesters | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| SL1_err | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| SM_slope | tuned | unspecified | out/discrimination.json not found |
| SS1_session_carry_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS2_momentary_lag1_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS3_item_stability_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS5_residual_dll_excess | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| T1_dip_share | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| T2b_item_value_lrr | diagnostic | no | row 35's readout: blind to no_item_memory (+0.095 +/- 0.058) and no_chunks (+0.085 +/- 0.075), seeds 0-2 |
| TG_routine | held-out | no | moved (\|z\| >= 3) by 0 of 29 ablations, discrimination_v2.py Amendment 5, out/discrimination-v2/result-v5.json (all arms on the current base, split over 10 machines; ablations on seeds 0-4, base SD on… |
| TREP0_same_day_repeat_adv | diagnostic | unspecified | row 35's readout: no_item_memory -0.092 +/- 0.001, no_chunks -0.001 +/- 0.006 |
| TREP1_same_day_repeat_adv | diagnostic | unspecified | not in out/discrimination.json; row 35's readout: no_item_memory moves it -0.121 +/- 0.006 (seeds 0-2), no_chunks -0.007 +/- 0.003 |
| V8E2_r_sc_pre | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8E5_effort_on_value_given_sc | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8E6_VS6_within_ar | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8E_C2_class_support | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8E_ach_to_value | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8E_r_effort_pre | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| V8F_TE1_r_effort_score | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| Z1_answer_test | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| persistence_1y | diagnostic | unspecified | no readout |

## Confirm a target's age match

<a id="target-age"></a>

None open.

## Build or score a rival

<a id="rival-unscored"></a>

| mechanism / rival | built | rival | what would tell it apart |
|---|---|---|---|
| self-concept-comparison/individual differences in comparison | not built | learners differ in whether and how strongly they make dimensional and social comparisons (a per-learner A and lambda) | heterogeneous cross-paths: the variance of individual I/E slopes > 0 in multilevel data; the current form predicts one slope |
| self-concept-comparison/learner-specific perceived similarity | not built | each learner holds their own map of which domains are alike (maths-music-poetry as near for one, art and maths as compatible for another); comparisons contrast across domains the learner sees as unlike and assimilate across those they see as alike (Helm et al. 2016; DCT, Moller & Marsh 2013) | cross-paths vary with each learner's rated similarity of the pair; the current form (one fixed FAMILY map) predicts no such moderation; needs data with similarity ratings or an experiment manipulating perceived similarity |
| self-concept-comparison/general self-concept anchor (top-down) | not built | a stable general academic self-concept (Marsh/Shavelson hierarchy, top) pulls every domain self-concept toward it, beyond relative performance; current form has only a small random general residual (phi .15, AR over 36 weeks), not a trait anchor with a top-down weight | domain self-concepts share a stable person factor that predicts later domain self-concept beyond achievement (top-down vs bottom-up cross-lagged models); a learner high in general SC keeps domain SC after a poor term |
| self-concept-comparison/feedback and reflected appraisal | not built | self-concept follows grades and teacher or parent feedback, not the learner's own comparison of accuracies | cross-paths larger on grades than tests at a fixed age (K53 reading 1 already shows this); a grades-fed self-concept reproduces the instrument contrast, the current form does not |
| effort-state/less effort on a test that does not count | switch built | learners try less on a test they know does not count: a few barely try and score at chance, and everybody else may ease off (Attali 2016) | the same learners score lower, and more spread out, on a test that does not count than on one that does, with some near chance; the form gives the two the same scores |
| effort-state/ten-day day state | not built | the earlier form: the day state keeps a half-life of 10 school days (EFF_HALF 10, the default before D0029) | day-to-day carry-over of about .93 against the sources' .21 (Vasalampi et al. 2021) and .07-.08 (Malmberg & Martin 2019); the short-lag form replaced it in the release base (D0029) |
| effort-state/effort and attention as two states | not built | effort (intensity, persistence; Brehm motivational intensity) and attention (sustained focus, lapses, mind-wandering; Smallwood & Schooler) vary separately: high effort with lapses, or focus with little effort | lapses widen both RT tails (McVay & Kane 2012: TUT r .304 with the slow tail, -.260 with the fastest responses) and give errors on easy items at normal or slow speed; low effort gives rapid guesses and giving up on hard items; motive moves the lapse rate (Seli 2015; Epstein 2011, children), so the… |
| effort-state/task-level value (situated expectancy-value) | not built | value and interest vary by task within a domain (situational interest triggered by task features; situated EVT, Eccles & Wigfield 2020); the domain value is a slow summary of task-level states (F3 5.1, Fryer et al. 2021) | within a child, task interest predicts that task's quiz score (beta .078-.100) while survey domain value predicts it at about zero; 46-55% of task-rated interest and utility varies between tasks within a child, Grades 3-5 (Rutherford et al. 2023, K58); the current form attributes all within-domain… |
| effort-state/momentary state enters the slip asymptote | not built | the day state lowers the ceiling d (more slips when tired or distracted) instead of shifting ability; one of three forms the system frame listed for the momentary term (additive, scaled by demand, in the asymptote; archived SYSTEM-MODEL.md section 7) | a low day state raises errors on easy items about as much as on hard ones (a ceiling effect), where the demand-scaled rival raises them mostly on hard items and the additive form shifts every item's logit alike; fit the three forms to within-sitting accuracy by item difficulty (ASSISTments 2012-13,… |
| cognitive-load/relational complexity | not built | load set by the number of variables that must be related at once (Halford, Wilson & Phillips 1998), not by the element count | at equal element counts, tasks with more interacting relations show more errors and longer times; the count model predicts no difference |
| cognitive-load/extraneous load as task design | not built | each task presentation carries its own extraneous elements (split attention, visual search, inconsistent notation), paid by every learner, larger for novices | same components, two presentations: the difference in accuracy and time shrinks with expertise but does not vanish; split-attention and redundancy effects as design contrasts (Sweller, Ayres & Kalyuga 2011) |
| cognitive-load/context-dependent chunk retrieval | not built | a chunk is cued by surface context; transfer to a new context needs recognition (encoding specificity; inert knowledge) | high-chunk learners fail the same procedure in an unfamiliar format; recovery with a hint naming the procedure |
| cognitive-load/significance moderates whether demand is productive | not built | task demand is not experienced load: experienced load is an interaction of demand, state, how the activity is organised, context and possibly how much the result matters to the learner. Bjork's desirable difficulty is desirable because it improves later retention and transfer; that significance sep… | with demand held equal and a manipulable framing or choice randomised (never do(S) directly), the cost of high element interactivity on later retention shrinks or reverses when measured significance is high; the current form predicts the same load cost whatever the framing. Untestable on held data:… |
| response-and-within-task-learning/task-specific combination rule | not built | each task has its own conjunctivity (min for essential steps, mean or max for alternatives), as in conjunctive vs compensatory knowledge-component models (AFM variants) | on multi-skill items, the weakest component predicts errors far more than the mean on conjunctive tasks and not on compensatory ones; fit both on step data and compare per task type |
| response-and-within-task-learning/process model of an attempt (steps and repairs) | not built | an attempt is a sequence of steps with impasses, partial solutions and repairs; learning accrues per step and from repairs, so a failed attempt can teach more than a fluent success (productive failure, Kapur; impasse-driven learning, VanLehn) | step-level logs: learning after failed attempts with many repairs exceeds learning after failed attempts without; final correctness predicts later performance less than the step trajectory does |
| observation-measurement/two-parameter items (difficulty and discrimination) | not built | items differ in how well they measure (slope), so a low-scoring item may be hard or noisy | an item's correlation with the rest score separates the two: a hard item keeps a high item-rest correlation, a poorly measuring one does not; fit 1PL vs 2PL on corpus item responses |
| state-estimation/lower-dimensional sufficient state | not built | a few states (domain level, a general factor, an engagement state) carry nearly all forecast information | adding self-belief or chunk estimates does not improve held-out forecasts; graph-state found one domain level carries nearly all of the coupling gain |
| state-estimation/within-task process observations | not built | steps, hints and repairs within an attempt are observed and update the state during the task | step-level updates forecast later performance better than end-of-attempt correctness (DataShop step logs) |
| state-estimation/learner-level dynamics learned per learner (hierarchical theta_l) | not built | the population prior borrows strength while a learner's evidence is sparse, and the learner's own trajectory then updates their own gain and forgetting parameters, extending the estimate from the state to the dynamics (archived SYSTEM-MODEL.md section 1). Holding g static is not neutral either: if… | held-out forecasts at the next answer, the next session and 30 days improve, with calibration kept, when per-learner gain and forgetting are estimated; grey-box M5 found them NOT JUSTIFIED (UNCALIBRATED, a separate study; findings.yaml F-greybox), and the learning-rate study found a common rate ade… |
| state-estimation/non-linear latent link | not built | the state maps to the response logit through a non-linear link rather than the linear one E3 uses (one of the candidate forms for theta_eff, archived SYSTEM-MODEL.md section 7) | held-out log loss at three horizons; grey-box S3 compared the two and the linear link won on all three corpora (a separate study), so this rival starts with evidence against it |
| state-estimation/class-informed cold-start prior | not built | a learner's starting general level is drawn from their class's distribution rather than the population's; the context holon sets the learner's initial state, and the learner's own answers then take over | on held-out learners the first 20 answers of a learner in a known class are forecast better (H-CTX C1: +0.00129 [+0.00123, +0.00135] nats per answer at the next answer, about 3% of what g adds; Eedi only, not replicated), and innovations of the flat filter cluster by class early and fade (H-INNOV:… |
| spacing/v7f | not built | gap-only lengthening, 1 + SP_G (1 - exp(-gap/SP_T)) (Cepeda 2008) | sign test on equal seeds p = .118: not separated (STATUS) |
| spacing/M1F | not built | a failure followed by the answer lengthens (EPS_F) or leaves the half-life (K7, K11) | P3 of the memory trio: non-rapid failure with the answer + |
| item-memory/multiscale | not built | a multiscale cascade of traces (MCM; K11) | Cepeda's ridgeline: optimal gap grows with the retention interval; a single stability cannot give it (K11) |
| item-memory/v7p5 | not built | persistent recall state validated standalone (STATUS modules) | TC1, J1, J2 on the facts harness |
| lesson-attachment/curriculum-ceiling | not built | lesson gain G r max(0, 1 - theta/T), T the component's mean limit; prep dropped (K21 stage 1) | P8b r(pre, gain): FAN-ABLATION's curric arm |
| lesson-attachment/rate-only | not built | the learner rate alone carries prior-level effects | FAN-ABLATION: the rate arm moves P8b +.362 to +.140; prep and anchor hardly |
| chunking/relational-state | not built | the relation among components is a learnable state inside each hyperedge (EQUATION-AUDIT section 2, adversary and the maintainer) | transfer to novel recombinations and order changes |
| transfer-span/tap | not built | transfer-appropriate processing (K3) | transfer depends on match of processing, not a span per component |
| discrimination/spacing-only | not built | interleaving pays through spacing, not discriminative contrast (L1) | interleaving benefit grows with similarity only under discriminative contrast (K49 2.1) |
| misconceptions/coherent-theory | not built | a framework theory (Vosniadou; Chi's ontological categories): one latent presupposition per learner x domain sets all its intuitive answers together; inconsistency is a transitional by-product of instruction (K1) | within-framing minus cross-framing agreement about 0 (the form predicts clearly positive, KP-g); strong cross-fragment association within a domain (the form predicts about 0 given attainment); change spreads domain-wide (C1 draft S2, S3, S5) |
| misconceptions/coherent-rule | not built | for bounded procedural maths, learners hold a rule (Steinle & Stacey's L and S decimal codes; Jansen & van der Maas's balance-scale rules; Tatsuoka's signed-number rules) applied consistently across items and framings of that component; transitions are rule switches (K1 section 2.4; K43 MV6) | high association within a component across items and framings, little across components that are different rules; agrees with coherent-theory on S2 (gap about 0) and parts from it on S3 (component-local, not domain-wide) (C1 draft S2, S3) |
| misconceptions/needs-some-knowledge | switch built | a wrong idea needs some knowledge before it can pull: its option is chosen more often with level, then less (Sadler 1998, Items 1 and 17: Grades 8 to 12 and older, astronomy) | on trap items the share choosing the wrong idea's option rises and then falls with level; the form only falls |
| known-state/logistic-only | not built | a logistic response with no known state | masters' errors are spread, not slips (K49) |
| known-state/bkt-slip | not built | a BKT slip fitted per skill | slip rates vary by skill |
| known-state/per-person-slip | not built | a known state whose slip differs by learner (Corbett & Anderson 1995 as recorded in SL1_err: slip varies persistently across students); specified with logit slip ~ N(logit SLIP, omega^2) independent of level, slip SD >= .02 (omega >= .43) (C1 revision, rounds 11-14) | a learner-specific slip |
| familiarity-recognition/single-process | not built | one strength signal for recall and recognition (K3), read through format-specific logistic response functions with their own slopes and thresholds (one-dimensional IRT), so logit P_MC = alpha + beta logit P_CR for every learner and time (C1 draft, out/audit/c1-drafts-2026-11-06/familiarity-recognit… | no recognition advantage beyond strength |
| option-elimination/ordered-partial-knowledge | not built | options ordered by level (naive -> partial -> correct; Sadler 1998, Herrmann-Abell & DeBoer 2011-16, K45 DC5, K51 verdict iii): on an item whose keyed misconception is partial-level, the bottom third's errors go mainly to an earlier, naive option (proposed in the C1 draft) | on most partial-key items the bottom third's modal wrong option is non-target; the form gives the lure the lead in every band |
| goals-behaviour/value-common-cause | not built | value drives both goals and behaviours (g2-gaming item) | goal-behaviour r vanishes given value |
| goals-behaviour/goal-drift | switch built | goals also change at random from week to week, whatever happens in school (Fryer & Elliot 2007, retests of achievement goals); the form moves a goal state only by failure, decay, class climate and the spread of work avoidance | retests of one goal, corrected for reliability, fall within a term to about .85 at 5 weeks and .76 at 10; the form keeps them near 1 |
| help-seeking-gaming/answer-copying | switch built | learners also copy answers from a person or the web, apart from harvesting them from the system: usually right, quick, teaching little, with a chance that differs by learner, school level and stakes (Palazzo et al. 2010) | practice accuracy exceeds what the same learners show on a supervised test of the same skills, most for those with many quick right answers; the form gives quick wrong answers only |
| help-seeking-gaming/boredom-onset | not built | moment to moment, boredom and low challenge precede gaming, not frustration (Baker, D'Mello et al. 2010) | within learner, onset rises after a run of 3 correct on easy items and not with yesterday's failure; the form predicts the reverse (C1 draft S3) |
| attribution-persistence/content-driven quitting | not built | learners quit because of the content in front of them, not mainly their attributions | multi-outcome: problem templates carry 23% of session ends and 36% of assignment exits; the quit rate should vary by template far more than the attribution term allows (findings.yaml F-multi-outcome) |
| attribution-persistence/mindset-direct | not built | mindset acts on goals, effort beliefs and strategy directly, in success as in failure (Burnette et al. 2013), or on nothing (Li & Bates 2019); not through attributions for failure (proposed in the C1 draft) | a mindset effect that does not depend on how much failure a learner meets |
| attribution-persistence/post-error-adjustment | not built | after an error children slow and the next answer is, at matched difficulty, more accurate (K50 RS1, RS2): errors bring control, not helplessness (proposed in the C1 draft) | post-error minus post-correct accuracy >= 0 at matched difficulty, on other items in cued practice (target PE_gap_other, experiments/post-error-split); on misconception-trap items the form also allows a positive gap (PE_gap_trap), so only the other-items sign separates them |
| attribution-persistence/quit-after-success | switch built | learners also stop assigned practice after a correct answer, not only after an error (#427) | some sittings end, with assigned work left, on a correct answer; the form ends none there |
| belonging-identity/standing-only | not built | belonging is standing in class | B1 given standing |
| belonging-identity/additive | not built | appraisal and affordance add rather than multiply (named in the sources; proposed in the C1 draft) | an appraisal intervention moves belonging equally at low- and high-affordance sites |
| peer-help-networks/nominations | not built | ties are nominations, not help events (M4N) | reciprocity of nominations |
| peer-help-networks/who-knows | switch built | some help goes to competent non-friends (K17 proposed mechanism 2; Kilday & Ryan 2022; Araya & Gormaz 2021; proposed in the C1 draft) | a share a in [.08, .15] of help arcs between non-friends |
| parental-help/selection | not built | parents help more when and because the child struggles; the negative frequency-achievement correlation is reverse causation (Barger et al. 2019, the authors' reading; Hill & Tyson 2009; Moroni et al. 2015; Silinskas et al. 2013, not read) | a negative lagged path prior achievement -> later help frequency, help at t1 controlled; the form predicts exactly 0 for the help rate (type and presence fixed at entry) and >= 0 for a count (C1 draft 3a). The cross-sectional r(help, achievement) < 0 is predicted by the form too (intrusive help fix… |
| parental-help/frequency-harm | not built | help harms in proportion to its amount, whatever its kind (dependence, less own retrieval) (Moroni et al. 2015; Patall et al. 2008 against) | a negative frequency coefficient with help quality and prior achievement held; the form predicts about 0, all harm running through the intrusive type (C1 draft 3c) |
| summer-break/summer-use | not built | out-of-school maths use by home (out/audit/summer-use.md) | spread of summer change and its SES link (K15) |
| age-development/grade-not-puberty | not built | grade and school change, not puberty (K5) | K-8 schools vs middle-school transition |
| age-development/no-age-input | switch built | no age dependence beyond capacity | age slopes of value and self-concept (TIMSS) |
| attendance/lost-lesson | not built | the missed lesson is never given (the screen's secondary variant) | a larger and more lasting cost per day than the made-up lesson |
| attendance/marker-of-circumstances | not built | absence marks the circumstances behind it, which cost learning on their own; the days themselves cost little | across districts chronic absence lines up with lower standing several times more than the lost days explain; within-student designs give the per-day cost |

## Run an experiment that separates a rival

<a id="experiment"></a>

| mechanism / rival | against | prediction to test in data | evidence already recorded |
|---|---|---|---|
| coupling/directed | current | Cross-lagged paths of skill estimates are asymmetric and their sign follows the prerequisite order (A_t -> dB large, B_t -> dA about 0); backward transfer (meeting B between attempts at A) is null. | {"for": ["a separate study: XES3G5M residual antisymmetric +0.266 (null -0.000) beside symmetric +0.295; EdNet +0.020. Its caveat: \"Directional is not prerequisite\"; curricular sequencing and expos… |
| coupling/directed | shared-opportunity | The asymmetry survives among learners who met the pair in the non-curricular order, and does not appear between pairs that are only taught in sequence. Curricular order alone (shared opportunity) predicts the asymmetry follows teaching order whatever the content. | {"for": ["a separate study: XES3G5M residual antisymmetric +0.266 (null -0.000) beside symmetric +0.295; EdNet +0.020. Its caveat: \"Directional is not prerequisite\"; curricular sequencing and expos… |
| coupling/directed | conjunctive | The gate is per prerequisite: one mastered prerequisite raises the dependent's rate in proportion, without needing the other. | {"for": ["a separate study: XES3G5M residual antisymmetric +0.266 (null -0.000) beside symmetric +0.295; EdNet +0.020. Its caveat: \"Directional is not prerequisite\"; curricular sequencing and expos… |
| coupling/signed | current | Negative cross-lagged paths between confusable skills; backward and sideways transfer slightly negative, larger for related than unrelated pairs. | {"for": ["a separate study and -related/: S slightly negative (-0.007 to -0.013), inside the 0.02 margin and at the floor's selection-bias scale, so no direction is claimed.", "out/PARSIMONY.md: no_d… |
| coupling/signed | common-cause | Under time competition, within a learner, a week with more practice on A goes with a smaller gain on B at fixed total time; a common rate factor gives a positive within-learner association. | {"for": ["a separate study and -related/: S slightly negative (-0.007 to -0.013), inside the 0.02 margin and at the floor's selection-bias scale, so no direction is claimed.", "out/PARSIMONY.md: no_d… |
| coupling/signed | measurement-overlap | The negative effect is lagged (appears on the next attempt at A after meeting B) and fades; measurement overlap acts within the same sitting and does not fade. | {"for": ["a separate study and -related/: S slightly negative (-0.007 to -0.013), inside the 0.02 margin and at the floor's selection-bias scale, so no direction is claimed.", "out/PARSIMONY.md: no_d… |
| coupling/conjunctive | current | Growth on C after practice depends on the product of A and B mastery (an interaction in gains, not only in responses). | {"for": ["a separate study: XES3G5M 2,425 of 11,203 triples SUPPORTED (21.6%; about 121 expected false at FDR .05), median interaction +0.100, 1,212 at or above +0.10; powered (median MDE +0.061).",… |
| coupling/conjunctive | directed | Single-prerequisite boosts help the dependent only conditional on the other prerequisite; a per-edge gate helps unconditionally. | {"for": ["a separate study: XES3G5M 2,425 of 11,203 triples SUPPORTED (21.6%; about 121 expected false at FDR .05), median interaction +0.100, 1,212 at or above +0.10; powered (median MDE +0.061).",… |
| coupling/common-cause | current | RI-CLPM: the random intercepts correlate highly and the within-person cross-lags are about 0 (Bailey 2020); mutualism leaves positive cross-lags after the intercepts are modelled. | {"for": ["Bailey 2020 and 2018 (K55 2.3-2.4); F1 1.1 and 1.6 (statistical equivalence with mutualism).", "out/EQUATION-AUDIT.md section 1 addendum 3, re-derived 10 Nov 2026 without the exact-zero con… |
| coupling/common-cause | shared-opportunity | The shared variance is within class as much as between classes, does not change at a school move, and runs on through the summer at the same rate as in term. | {"for": ["Bailey 2020 and 2018 (K55 2.3-2.4); F1 1.1 and 1.6 (statistical equivalence with mutualism).", "out/EQUATION-AUDIT.md section 1 addendum 3, re-derived 10 Nov 2026 without the exact-zero con… |
| coupling/shared-opportunity | common-cause | Cross-component gain correlations are mostly between classes and fall within class (class fixed effects); they change at a school or class move and weaken over the summer, when only home input runs. | {"for": ["a separate study (H-MOVE): the context effect falls from 0.166 to 0.057 [-0.036, +0.134] with a slope per month pair, \"a time effect, not a context effect\": calendar time is a shared inpu… |
| coupling/shared-opportunity | current | Cross-lags shrink to about 0 once per-window (calendar) slopes and class are modelled (the H-MOVE lesson: a slope per stratum). | {"for": ["a separate study (H-MOVE): the context effect falls from 0.166 to 0.057 [-0.036, +0.134] with a slope per month pair, \"a time effect, not a context effect\": calendar time is a shared inpu… |
| coupling/shared-opportunity | directed | Any asymmetry follows teaching order, not content: it appears for pairs merely taught in sequence and vanishes among learners who met them in the other order. | {"for": ["a separate study (H-MOVE): the context effect falls from 0.166 to 0.057 [-0.036, +0.134] with a slope per month pair, \"a time effect, not a context effect\": calendar time is a shared inpu… |
| coupling/overlap | measurement-overlap | Transfer shows on items that test A alone, not only on items that also need B. | {"for": ["out/audit/coupling.md, orchestrator section (traces/k55_xfer_seed{1..4}.json): XFER (S from HYPER, tau 1) gives K55-a .500-.524 on seeds 1-4, K55-b and K55-b' within \|.01\|, untaught compone… |
| coupling/motivation | common-cause | In logs, a success run on A is followed by more attempts and fewer rapid guesses on B; controlling the behaviour removes the gain. Across domains it is weaker, or negative where self-concepts compare (internal/external frame). | {"for": ["out/EQUATION-AUDIT.md section 1 addendum 3: partners gain +.065 with M = 0, \"most spillover runs through another route (motivation, or composite items practised together)\"; QUEUE \"Coupli… |
| coupling/measurement-overlap | overlap | In item-level corpora, the effect of practising B on A appears on items tagged with both A and B, not on items tagged with A alone. | {"for": ["The model already shares test effort across domains (V8F_BI * f_m in test_score(), world.py 2300-2330); K55 1.2 (Fuchs 2024 reading and word problems) is a case where the test of one skill… |
| coupling/measurement-overlap | common-cause | The shared variance is within-sitting (contemporaneous residual correlation in an RI-CLPM), not lagged, and falls when test effort (response time, rapid guesses) is controlled. | {"for": ["The model already shares test effort across domains (V8F_BI * f_m in test_score(), world.py 2300-2330); K55 1.2 (Fuchs 2024 reading and word problems) is a case where the test of one skill… |
| memory-forgetting/power-no-floor | current | Custers' pair (.67-.75 at 1 year, below .50 at 2) needs a tail steeper than the c = 1 hyperbola: with any floor f >= 0 the hyperbola's best case is .504 at 2 years at the band's edge (arithmetic, design note section 4); a power law with c > 1, or an exponential above a floor, reaches it. | {"for": ["H2 1.3 (power law best of six forms, group level); H2 1.2 (four long-tailed forms indistinguishable)."], "against": ["K57 1.1, 1.5: plateaus after 3-6 years (Bahrick 1984, cross-sectional)… |
| memory-forgetting/interference | current | Per-day loss of an unpractised component is slower over the summer (little new learning) than during term (much); time-based decay predicts equal per-day rates. Needs component-level assessments around a summer with term-time gaps of equal length (data gap: no such corpus registered; summer-use.md). | {"for": [{"H2 1.4 (Wixted 2004, abstract)": "sleep and benzodiazepines improve memory for a recent list."}], "against": [{"K57 1.1": "permastore \"unaffected by ordinary conditions of interference\"… |
| value-achievement/R3 | P | TIMSS 2019: confidence's within-class latent slope (+.013) is about two thirds of liking's (+.020), so R3 can explain part of the rise at most. | Withheld until the study it comes from is published; the setting stands as set. |
| value-achievement/R4 | P | the rise disappears in reliability-corrected correlations | against (TIMSS 2019 alpha ~.93 at both grades; the rise is in the corrected r) |

## Grouped work (several registry entries, one issue)

<a id="group"></a>

| issue | entries | note |
|---|---|---|
| Import the estimands and age matches established for 226 target-ladder entries | 72 | Each of these targets has had its estimand fields and its age match established from its source, recorded outside the registry so far. Import them into the target registry (a band review where a band would move), and these entries leave the list. |
| 78 unsourced constants move no fitting target (low priority) | 77 | A one-at-a-time screen moved each of these constants across a plausible range and no fitting target moved beyond the screen's threshold. A source for any of them is welcome but will not change the calibration, so they are one issue rather than one each. KN_K joined on 3 Dec 2026 (issue 140). Across 6 to 24 it moves the accuracy of a learner who knows the item by under .001. |

## Maintenance and release work

<a id="maintenance"></a>

| issue | note |
|---|---|
| Record a plausible range and its basis with every unsourced constant | Give each unsourced constant a range (low, high, scale) with its basis (an analogue source or a stated judgement), so its provenance shows how far the value is pinned without a source and calibration has a defined space to search. |
| Speed up world.py's hot loops without changing what they compute | A profile of one full run puts almost all of its time in world simulation, with world.limit (called from the general level's update) and the per-attempt loop in world.attempt the largest shares. Start there. Every statistic must stay byte-identical on fixed configurations and seeds; a difference is a bug, not a tolerance. |
| One world loop with observers instead of one world per readout | patterns.main and explore_selfconcept.main each build and simulate their own world. Move to one world per run, with each readout declaring the days it observes and recording on branches. Note: patterns.main gives its summer tests on the main world, which draws from w.rng, so readouts after the summer break are a different realisation from a fresh world (the same model). Statistics read before the first main-world draw must stay byte-identical; after it, no systematic difference over seeds. |
| patterns.kp_before crashes on a world with no trap item on a component | A world that draws no trap item on a component kp_before reads (possible at low TRAP_SHARE) crashes the whole pattern run (np.column_stack of nothing) and loses every other statistic. Skip such a component, as kp_end already does, and return NaN only when no domain has one. Unchanged wherever every domain has a trap item. |
| G2_share: compare gaming in the same unit as its source | The source reports gaming as a share of twenty-second observation windows; the simulator reads a share of attempts, so the band is probably too low. Derive an attempt-level band (state the actions-per-window assumption and widen the band), with a band review, then refit and re-check the targets. |
| Readouts for K55a_near_ratio_dm and SS5_residual_dll_excess | Both are fitting targets with a band but no code that computes them from a run, so no calibration can use them. Each readout passes an identity check (other statistics unchanged) and a sensitivity check (a planted change moves it beyond seed noise). |
| Target PE_gap_other: post-error minus post-correct accuracy on non-trap items in cued practice | Registered in experiments/post-error-split (replaces the pooled target of issue 458). Within a learner and a sitting, first-attempt accuracy on the next same-band item after an error minus after a correct answer, no hint on either, on items that are not misconception traps, where the item's component is announced (blocked practice). The current form gives at most zero there (effort fixed for the day; smaller gain on a failure); post-error-adjustment gives at least zero, so this is the cell whose sign separates them. UNANSWERABLE today, because no corpus held or open marks items as non-trap. Done looks like a corpus or a checked trap coder that makes the cell selectable, then the floor in the plan. |
| Target PE_gap_trap: post-error minus post-correct accuracy on misconception-trap items | Registered in experiments/post-error-split (replaces the pooled target of issue 458). The same statistic on misconception-trap items. The current form allows a positive gap there (correct_error can switch the fragment off for the rest of the sitting; formal/supports/LearnerSimSpec SchoolDay.postError_within_sitting_positive), so its sign cannot sink the form; it is report-only until a size band is sourced. UNANSWERABLE today, because no corpus held or open tags misconception-trap items within learner sequences (Eedi's distractor labels are question-level only). |
