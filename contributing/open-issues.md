# Open issues, generated from the model's registries

Written by `python3 tools/issue_list.py`; do not edit by hand. Every row is read off a registry the model keeps (the tool's docstring says which), so the list moves with the model. These are not GitHub issues yet: the maintainers open them. Anyone may take any row, or start a study no row names (CONTRIBUTING.md).

| kind | open | issue template |
|---|---:|---|
| [Help a mechanism climb a rung](#mechanism-rung) | 31 | per rung (`rung-c*.yml`) |
| [Source a constant](#unsourced-constant) | 253 | `add-source.yml` |
| [Fill a target's estimand (T1)](#target-estimand) | 94 | `add-source.yml` |
| [Give a target a fingerprint](#target-fingerprint) | 71 | `rung-c4-data-test.yml` |
| [Confirm a target's age match](#target-age) | 138 | `add-source.yml` |
| [Build or score a rival](#rival-unscored) | 92 | `propose-rival.yml` |
| [Run an experiment that separates a rival](#experiment) | 21 | `experiment.yml` |

700 issues in all. Ids are stable (`<kind>/<entry>`); `open-issues.json` holds every field.

## Help a mechanism climb a rung

<a id="mechanism-rung"></a>

| mechanism | rung | next | focus | what blocks it | next step |
|---|---|---|---|---|---|
| state-estimation | C1 | C2 | 4264 | C2 integrated: no harness target reads the estimator (STATE_SOURCE switch not built). Isolated C3/C4: W1 NOT RECOVERED (over-confident, biased up +0.3 to +0.75 as answers grow; 80% of the 16+ bias is MC guessing and recognition read as competence, W3 probe; the over-confidence, slope 0.65, is no probed term), W2 NOT RECOVERED (pooled prior biased about +0.9; a first-encounter prior takes E0 to +0… | triage stopped (traces/estimator_recovery.md D.6): with every nuisance term and the known-state switch off, W1 coverage at 16+ is .25 (bias +0.04), so the over-confidence is not the state form. Next, a form/calibration diagnosis: W1-B scored with items and prior re-fitted on its own answers (oracle calibration). The known-state mixture form (pi_k(s)(1-slip) + (1-pi_k(s)) sigmoid(a(s-b))) is propo… |
| observation-measurement | C2 | C3 | 3198 | C3: on the default path IDIO_SD, the item SDs and the rater SD are judgement (OBS_2PL carries sourced item SDs, discrimination and MC asymptote; screened and flown from, but not the default path; IDIO_SD only bounded < .35); C5 needs validation for each task distribution and context a performance claim names | fit 1PL vs 2PL on a held corpus's item responses and size IDIO_SD and the item SDs by a pre-stated rule (C3) |
| memory-forgetting | C1 | C2 | 1656 | C2: the target form (MEM_FLOOR) is specified, not built; the current form's floor is known-wrong | flight 1 measures short-gap retention on real learners with the memory rivals carried as a flagged band (traces/memory_ensemble.md); P3 is retired, the discriminators need a designed study (COMMUNITY-STUDIES.md); the ASSISTments Longitudinal sign-up is lifted (David's Drive folder, ATLAS) |
| spacing | C1 | C2 | 1408 | C2: no checks.py closed-form case for space() (the success and failure multipliers and R at review at planted h and gap). C3: 1 of 10 constants sourced; SP_G2 and SP_FAIL are judgement and SP_FAIL a suspected compensating constant. C4: S1-S3 (out/audit/c1-drafts-2026-11-24/spacing.md) need a review design with two post-review delays; no such school-maths data are held | a checks.py closed-form case for space(): the success multiplier 1 + SP_G2 gap/(gap + h), the failure multiplier SP_FAIL and no change within a day, at planted h and gap (S1-S3's in-world values); spacing still rides with the memory rivals' flagged band |
| familiarity-recognition | C1 | C2 | 720 | C2: no checks.py closed-form case for response.observed on MC (c + (1 - c)(q + (1 - q) FAM_REC f (1 - lure))), the familiarity gains (FAM_G on every attempt, FAM_LESSON) and its slower forgetting (FAM_HALF_X); C4: S2-exp needs an experiment, S3 stem-equivalent pairs at school age (none held); a strand must read state-trace analysis (Dunn 2008) before S1 is registered | checks.py closed-form cases: observed() on MC and CR at planted q, f, lure; one attempt's familiarity gain FAM_G (1 - f) with gen 0 leaving theta; the familiarity floor .5 x peak and the 3x half-life; then the S2-exp world computation of D |
| misconceptions | C1 | C2 | 700 | C2: checks.py covers the readout (c4e checks on fires, intuitive_fires, FRAG_H) but has no closed-form case for the change rule (correct_error priority and cue update, SPILL, refutation_lesson, weekly teacher cue); C4: S3 has no target or analysis (Eedi 2024 labels untried), S5 no sized source | checks.py closed-form cases for correct_error, SPILL and refutation_lesson on planted fragments; then a study of whether the Eedi 2024 misconception labels link questions (S3) and the item-level KP-a statistic |
| attribution-persistence | C1 | C2 | 460 | C2: no checks.py closed-form case for attribute() (the softmax probabilities, the helplessness increments HELP_TAU and -EFF_TAU, no success effect) or quit_chance; C4: S1 and S6 need the within-learner ASSISTments harness with a floor; S2 needs mindset beside logged practice (no dataset held); S4 needs NSLM access | checks.py closed-form cases: attribute() probabilities at planted inputs (P(ability \| fail) .155 / .28 / .08 at mindset 0 / -1 / +1), helpless += HELP_TAU and -= EFF_TAU, nothing moved by a success; quit_chance against its logit; then fix the AT5 dose (.33 SD) |
| peer-help-networks | C1 | C2 | 352 | C2: no checks.py closed-form case for make_friends (mutual below the cap), helper selection exp(HELP_SEL share) and the explain/answer/pass rule; C4: no help-nomination dataset is held or open (every network signature rests on published tables at ages 11-14), no corpus logs who explains | checks.py closed-form cases: make_friends mutual below F_MAX, the helper-choice weights exp(4 share), the explain gate on eligible events; then narrow the M4 band to the mean's uncertainty |
| coupling | C2 | C3 | 153 | C3: C_COUPLING, M0 and R_INTRINSIC are judgement (no pre-stated fitting rule, and no spent statistic identifies rho(M) apart from the common cause k_tilde; NWa_r suspected cause). C2 residual: no byte-identity run for an off switch (no_coupling is C_COUPLING .05, not 0; ABL_GROWTH_COUP 1 + ABL_ANCHOR 2 restates C_COUPLING 0 by the code comment, not by a run) | C3 needs a statistic that identifies the coupling strength apart from the common cause (a within-learner cross-component growth statistic on spent step data, rule written first); then the K55-a joint stub. Done 20 Nov: checks.py CouplingClosedForm (rho(M) = C_COUPLING, zero diagonal, symmetric, M proportional to Omega Omega^T + M0, L = k_tilde + M theta, rest point (I - M)^-1 k_tilde on one learn… |
| lesson-attachment | C1 | C2 | 128 | C2: no checks.py closed-form case for lessons() (the gain line, the encoding gate, the half-life set from A) or anchor_strength(); C4: no held corpus has an organiser or lesson-skip manipulation, and no lesson simulator statistic exists (isolation harness none); organiser=True is never called | checks.py closed-form cases for lessons() at planted theta, L, A (gain = G rate (L - theta)/mean L, the gate p(A), G_UNANCHORED, half-life KC_HALF e^(A - ENC_MID)) and anchor_strength(); then a lesson simulator statistic driving organiser=True |
| help-seeking-gaming | C2 | C3 | 72 | C3: GAME_HARD's size can only be fitted (S1 or GC4; calibrated 2, not registered), sign sourced; the other help and gaming constants are judgement. C2 residual: judged is checked by exact computation (checks.py HelpSeekingClosedForm), the ask probability and the onset logit by a code-token match of their lines (they sit inside attempt's draws); byte-identity with GAME_HARD 0 from g2-gaming. C4: S… | register GAME_HARD (calibrated 2) with S1 as its pre-stated fitting statistic, on spent data (development only); done 20 Nov: checks.py HelpSeekingClosedForm |
| cognitive-load | C1 | C2 | 64 | C2: the chunked route skipping item_ext is a likely defect (known_gaps; EXT_ALL_ROUTES off); no checks.py case | decide EXT_ALL_ROUTES as defect or design, and a single-learner closed-form check of overload; then a no_load ablation |
| goals-behaviour | C1 | C2 | 60 | C2: no checks.py closed-form case for the goal terms in effort, skipping, careless and harvest logits; C3: GOAL_SCALE fitted on G1 (goal-refit); C4: S1 needs goals, value and logged behaviour in one on-age sample, S3b two-wave goals (none held) | checks.py closed-form cases: the harvest logit and its latent r with each goal (-.19 MAP, +.253 WA at planted inputs), the skip and effort goal terms at GOAL_SCALE; then apply the G4 age correction |
| response-and-within-task-learning | none | C0 | 60 | C0: the log ability scale A = 1.6 log(theta/.6) has no source (the world.py docstring says it was chosen because levels sit above K); the logistic response and the min-mean blend are sourced (20 Nov). AFM and PFA put learning linear in opportunities on the logit (row 133), so the log mapping of level is a structural assumption that needs a source or a data comparison of log against linear level o… | source the log ability scale, or compare log against linear level in the logit on spent step data (development only); the blend weight per task type (XES3G5M triples already read) is a C3 matter |
| belonging-identity | C1 | C2 | 32 | C2: no checks.py closed-form case for belonging() (afford x sigmoid), the weekly appraisal and identity updates, or engagement and teacher support; C4: every signature needs on-age data (none held with belonging beside standing); C5: B1 off-age (route: ECLS-K:2011 grade 5, TIMSS 2019 grade 4) | checks.py closed-form cases: belonging = afford sigmoid(app_trait + app_state) at planted inputs, one weekly appraisal step (RHO_APP toward BS_TEACH tsup + BS_PEER peer + BS_REC z - BS_STEREO stereo low), identity and teacher-support steps; later (C5) an on-age belonging-achievement band |
| option-elimination | C1 | C2 | 32 | C2: no checks.py closed-form case for lure_pick and the elimination draws; C4: S3 needs non-holders marked (a misconception-labelled response set or CR twins: an Eedi data request or an item design), S4 school-age stem-equivalent MC and CR, S2 coded items; S1 needs the Eedi T-or-S reading | checks.py closed-form cases: lure_pick(frac) = lures/n + (n - lures)/n frac at planted frac, and the share of a non-fragment wrong answer on the lure; then state Eedi's T-or-S reading and the target-option definition for S1 |
| chunking | C0 | C1 | 20 | C1: the specification (out/audit/c1-drafts-2026-11-06/chunking.md, revisions of 24 Nov) failed the cross-family check after three revisions: the null signature's size is now a function of the worked route's overload, but its subgroup bound (.044) does not follow from the subgroup as defined (over_w, m and eta_w are not held by the selection); the all-fail bound under history-dependent attempts is… | close the C1 gaps the third 24 Nov cross-family check left (out/audit/c1-drafts-2026-11-06/chunking.md, round 3) and re-run c1_crosscheck.py; the relational-state redesign stub stays the route past C4 |
| effort-state | none | C0 | 18 | C0: the persistent state and engagement terms have no source, and K50 argues against their persistence | source or remove the persistent state term: size day-level carry-over on a held corpus (ASSISTments 2012-13 response times, K58) after a planted-effect floor |
| parental-help | C2 | C3 | 6 | C3: the .5 and -.8 slopes and PARENT_HELP .5 are judgement, with no pre-stated fitting rule on spent data. C2 residual: the assignment is checked against its expectation on the built world (4 SE) and by a code-token match, the optional-slot help line by a code-token match (checks.py ParentalHelpClosedForm). C4: Silinskas 2013 and Moroni 2015 unread (may sink F1 or F2), and no help on assigned wor… | read Silinskas 2013 and Moroni 2015 in full and check the ECLS-K:2011 homework-help items (weeks) before 3a and 3c are registered; PA1 stays report-only |
| discrimination | C1 | C2 | 4 | C2: no checks.py closed-form case for P(confuse) and the disc update (no growth in blocked practice or in test sittings); C4: S1 needs the on-age harness and the confusion flag logged; S4 and S5 lean against the form on held data, weakly | checks.py closed-form cases: P(confuse) for a planted pair (sim, disc), disc growth by DISC_G (1 + DISC_ERR) on an uncued confused choice, no growth when cued or in test_score |
| age-development | C1 | C2 | 0 | C2: no checks.py closed-form case for capacity, puberty() or the weekly fit term. C3: 18 of 18 constants judgement, no target reads the mechanism (influence 0). C4: S1 needs surveys with a pubertal rating by school type, S2 self-concept at fixed standing across ages, S3 accuracy on overloaded items at matched knowledge across ages (out/audit/c1-drafts-2026-11-24/age-development.md); none register… | a checks.py closed-form case for capacity (3 + .8 b + .25 (age - 8.5)), puberty() and the weekly fit term (S1's -.144 and -.072 per year), then register adolescence.py rows in targets.yaml |
| attendance | none | C0 | 0 | C0: the per-day cost check is UNRESOLVED; chronic absence concentrated in some learners and classmates' absences are not modelled | a per-learner distribution of absence and, if needed, a per-day dose to reach the sourced cost; a registered check against the same band |
| carry-over | none | C0 | 0 | C0: no source for its constants; which events change the learning-conditions level is not decided | a multi-year design for CARRY_TAU (two- and three-year persistence), the design of what changes the level, and a fresh held-out check; then switched on and validated in the next release |
| discussion-persuasion | C1 | C2 | 0 | C2: no checks.py closed-form case for the switch probability, forced agreement or co-construction rate (the rig-1 isolation harness, item discussion-persuasion-rig1, is an isolation test, not C2 integrated); signatures 3.2 and 3.3 wait on an item-stratified M1 and the re-specified M2 (Tudge 1986) being registered | checks.py closed-form cases for discuss_pairs/revise (switch probability on planted pairs, ARG 0 byte-identity, co-construction rate); register the stratified M1 and the Tudge 1986 M2; read Trouche et al. 2014 Exp. 4's rates (sizes 3.1 at school age) |
| item-memory | C1 | C2 | 0 | C2: no checks.py closed-form case for retrievability, update_stability and the mem line (the isolated C2 is provisional); C3: MEM_FAST_DAYS above the floor-corrected XES3G5M half-life; C4: 3.2 needs a new paired spacing design, TC1 a registration, and v7p5 implemented for the test | checks.py closed-form cases: retrievability (1 + F t/S)^-C, the success and failure stability updates, and the mem line at planted lags; then port v7p5 for TC1 |
| known-state | C1 | C2 | 0 | C2: no checks.py closed-form case for known() and respond(); C3: SLIP's spread (per skill, per learner) is a parameterisation question (S3, S3p); C4: no discriminating target yet (S1b, S3, S3p need registering on held logs, positivity first: tutors stop at mastery) | checks.py closed-form cases: known(frac) = USE_KNOWN sigmoid(KN_K (frac - AUTOMATED)) and respond(q, kn) at planted values; then positivity counts for S1b and S3p on ASSISTments 2009-10 |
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
| EF0 | judgement |  | 5 | attribution softmax weight EF0 (world.py v6b) |
| EX0 | judgement |  | 5 | attribution softmax weight EX0 (world.py v6b) |
| MS_W | judgement |  | 5 | attribution softmax weight MS_W (world.py v6b) |
| STAB_W | judgement |  | 5 | attribution softmax weight STAB_W (world.py v6b) |
| STYLE_DOM | judgement |  | 5 | attribution softmax weight STYLE_DOM (world.py v6b) |
| STYLE_GEN | judgement |  | 5 | attribution softmax weight STYLE_GEN (world.py v6b) |
| TASK_W | judgement |  | 5 | attribution softmax weight TASK_W (world.py v6b) |
| AUTOMATED | judgement |  | 4 | share of limit at which a component counts as automated (known state, load, behaviour) |
| ANSWER_AI_P | judgement |  | 3 | chance a handed answer is right (answer AI, a friend's answer, intrusive parent help) |
| G_PRACTICE | judgement |  | 3 | practice gain per attempt G * effort * exp(-GAMMA_L overload) (1 - theta / L) |
| RG0 | judgement |  | 3 | rapid-guess logit intercept, sigmoid(RG0 + RG_K (0.4 - judged chance)) |
| RG_K | judgement |  | 3 | rapid-guess logit intercept, sigmoid(RG0 + RG_K (0.4 - judged chance)) |
| ENC_MID | judgement |  | 1 | centre of the encoding sigmoid and of the anchored half-life exponent (A - ENC_MID) |
| KAPPA_NEAR | judgement |  | 1 | base rule's near-domain assimilation weight (V8E2 off) |
| KAPPA_SELF | judgement |  | 1 | base rule's far-domain contrast weight (V8E2 off) |
| RHO_VALUE | judgement |  | 1 | weekly relaxation rate of value toward its target (base, v8e, v8e2 paths; V8F builds value from parts with no relaxation) |
| R_INTRINSIC | judgement |  | 1 | intrinsic mutualism growth per school day r theta (1 - theta / L) |
| V8E2_SKIP | judgement |  | 1 | value -> skip logit per SD (kept under V8E5) |
| AB_PAV | judgement |  | 0 | world.py: - A failure put down to ability lowers self-concept (AB_BETA), raises performance-avoidance (AB_PAV) and lowers effort in the domain by HELP_TAU, decaying by HELP_DECAY a day (helplessness; |
| ACT_DAYS | judgement |  | 0 | world.py line 511 (v5a); no description beyond the code |
| AFF_MEAN | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| AFF_SD | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APPLY_SHARE | judgement |  | 0 | world.py: A share APPLY_SHARE of constructed short items are new instances away from the taught context (distance U(0.1, 0.5)); recall items sit at distance 0. |
| APP_MEAN | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APP_SD | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| APT_S | judgement |  | 0 | world.py line 393 comment: share of the learner-level ceiling variance moved to broad aptitudes (quantitative, verbal); own stream |
| ARG | judgement |  | 0 | world.py: A partner's answer persuades through confidence and through the reason that comes with it: ARG * (s_other - s_self), where s is the share of limit on the component for a right answer (an un… |
| AUT_ELEM | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| AUT_MS | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| AUT_NEED0 | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| AUT_P | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| BEL_SKIP | judgement |  | 0 | world.py line 536 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| BS_PEER | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_REC | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_STEREO | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| BS_TEACH | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| CARELESS | judgement |  | 0 | world.py line 523 (v5b); no description beyond the code |
| CARELESS_PAP | judgement |  | 0 | world.py line 523 (v5b); no description beyond the code |
| CARRY | judgement |  | 0 | world.py: PREREGISTRATION.md v7b; on only when w.adol is set, by adolescence.py): - A cohort runs grades 3-8 as cycles of this two-grade year (new_cycle): motivation, beliefs, goals, belonging, ident… |
| CASCADE | judgement |  | 0 | world.py line 505 (v0, set before any run); no description beyond the code |
| CEIL_B | judgement |  | 0 | the ceiling's shared learner factor general = CEIL_B b + CEIL_H h, cross-topic correlation without coupling |
| CEIL_H | judgement |  | 0 | h's weight in the ceiling's shared factor |
| CHOOSE_COMPOSITE | judgement |  | 0 | choose(): share of composite items |
| CHOOSE_NEWEST | judgement |  | 0 | choose(): share of practice on the newest component |
| CLIM_SHIFT | judgement |  | 0 | world.py: - Entering a middle school (to_middle_school): classes re-formed by level (at random when MS_CLASSES=random, v7b2), friendships re-formed, teachers less warm (WARM_DROP) and offering less a… |
| CONS | judgement |  | 0 | world.py: **v7i: two stores per component** (complementary learning systems; on when TWO_STORE): gains from practice, lessons and experiments enter a labile store that forgets on the FSRS curve from… |
| CONTEXT_SD | judgement |  | 0 | world.py line 502 (v0, set before any run); no description beyond the code |
| CO_CONSTRUCT | judgement |  | 0 | world.py: Partners who are both wrong reach the right answer together with probability CO_CONSTRUCT times their mean share of limit. |
| CUE_EVERY | judgement |  | 0 | world.py: A share EVERY_SHARE of each misconception component's trap items is framed in everyday terms, and everyday framing cues the correct schema less (its share of limit counts CUE_EVERY times). |
| DAILY_SD | judgement |  | 0 | world.py line 494 (v0, set before any run); no description beyond the code |
| DISC_ERR | judgement |  | 0 | world.py: Discrimination grows by DISC_G each time the choice is made, DISC_ERR times more after a wrong choice; it does not grow in blocked practice, where the block announces the component. |
| DISC_G | judgement |  | 0 | world.py: Discrimination grows by DISC_G each time the choice is made, DISC_ERR times more after a wrong choice; it does not grow in blocked practice, where the block announces the component. |
| DRIFT_HALF | judgement |  | 0 | world.py: The learning rate drifts: an autoregressive term on the log rate (DRIFT_SD, half-life DRIFT_HALF days), unrelated to standing. |
| DRIFT_SD | judgement |  | 0 | world.py: The learning rate drifts: an autoregressive term on the log rate (DRIFT_SD, half-life DRIFT_HALF days), unrelated to standing. |
| EFF_HALF | judgement |  | 0 | world.py: Effort has a learner-level part that carries over from day to day with a half-life of EFF_HALF school days (fatigue, other priorities, threat last for days), beside the daily part (prompted… |
| ENC_FLOOR | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| ENC_K | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| ENGAGE_HALF_LIFE | judgement |  | 0 | world.py: A learner-level engagement state with a half-life of ENGAGE_HALF_LIFE weeks moves both effort and learning rate (prompted by P7b and P8: standing still did not drift). |
| ENGAGE_SD | judgement |  | 0 | world.py line 506 (v0, set before any run); no description beyond the code |
| EVERY_SHARE | judgement |  | 0 | world.py: A share EVERY_SHARE of each misconception component's trap items is framed in everyday terms, and everyday framing cues the correct schema less (its share of limit counts CUE_EVERY times). |
| EXPLAIN_GAIN | judgement |  | 0 | world.py line 529 (v5c); no description beyond the code |
| EXT_PROBS | judgement |  | 0 | world.py line 512 (v5a); no description beyond the code |
| EXT_RETAIN | judgement |  | 0 | EXT_TRANSIENT (off): share of an EXT_VAL hit kept each school day |
| EXT_VAL | judgement |  | 0 | world.py: An external cause lowers value by EXT_VAL. |
| E_INNER | judgement |  | 0 | world.py: An unmastered component poses 1 + E_INNER * (1 - theta/L) elements, as in a separate study (prompted by P4: in v0 a novice was never overloaded). |
| FAIL_FRAC | judgement |  | 0 | world.py line 375 (v0, set before any run); no description beyond the code |
| FAIL_LEARN | judgement |  | 0 | world.py: An attempt's gain is multiplied by 1 for a success through recall and FAIL_LEARN for a failure (feedback still teaches) or a success through recognition alone. |
| FAM_G | judgement |  | 0 | world.py: Each learner and component has a familiarity f in [0, 1], raised by any exposure (FAM_G per attempt, FAM_LESSON per lesson, including being shown the answer) and forgetting while unused wit… |
| FAM_LESSON | judgement |  | 0 | world.py: Each learner and component has a familiarity f in [0, 1], raised by any exposure (FAM_G per attempt, FAM_LESSON per lesson, including being shown the answer) and forgetting while unused wit… |
| FAM_REC | judgement |  | 0 | world.py: A multiple-choice item is answered by recall q or, failing that, by recognition: P = 0.25 + 0.75 (q + (1 - q) FAM_REC f). |
| FB_S | judgement |  | 0 | after feedback a failed item retrieval leaves stability of at least FB_S x S0 |
| FIT_G | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| FIT_V | judgement |  | 0 | world.py: - Stage-environment fit: the need for autonomy AUT_NEED0 + AUT_P x P, less what the class offers (AUT_ELEM in elementary classes, AUT_MS in a middle school), lowers value (FIT_V) and master… |
| FRAG_H | judgement |  | 0 | world.py line 600 (c4e (reviews/2026-11-01-c4-error-generation-design.md; stub), default 0: an effortful attempt at a short trap item is fragmentary with chance FRAG_H ...); no description beyond the… |
| FRIEND_V | judgement |  | 0 | world.py: - Peer weight (1 + P)(1 - RESIST_SLOPE x years past 14) multiplies classmates' work-avoidance pull and a pull of each learner's value toward their friends' (FRIEND_V). |
| G9_EV_S | judgement |  | 0 | F2 seconds per event |
| G9_NMAX | judgement |  | 0 | F2 presentations kept per component |
| GAME_BASE | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_BURST | judgement |  | 0 | world.py: - Goals act through behaviour: effort rises with mastery and falls with work avoidance; help requests rise with mastery and fall with performance-avoidance; gaming comes in bursts (mean GAM… |
| GAME_DISP_SD | judgement |  | 0 | world.py: Each learner has a stable propensity to game and to harvest answers, added to those behaviours' logits (spread GAME_DISP_SD, HARV_DISP_SD). |
| GAME_FRUST | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_PRIOR | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAME_VALUE | judgement |  | 0 | world.py line 522 (v5b); no description beyond the code |
| GAMMA_L | judgement |  | 0 | world.py: **Practice.** Each attempt trains the components the item needs, by G * effort * exp(-GAMMA_L * overload) * (1 - theta/L). |
| GAMMA_R | judgement |  | 0 | world.py: **Response.** eta = A(C) - delta + memory + idiosyncratic(learner, item) + ZETA * tau - GAMMA_R * overload + context familiarity (rich tasks) + support, with C = 0.5 min + 0.5 mean over the… |
| GOAL_CLIMATE | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_CORR | judgement |  | 0 | world.py line 520 (v5b); no description beyond the code |
| GOAL_DECAY | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_DOMAIN_SD | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| GOAL_FAIL | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| G_LESSON | judgement |  | 0 | lesson gain G_LESSON * rate * (L_k / mean L_k) (1 - theta / L) |
| G_STAB | judgement |  | 0 | item stability gain multiplier (replaces FSRS's e^w8 (11 - D)) |
| G_TASK | judgement |  | 0 | world.py: Each learner knows how to do each of N_TASK_CLASSES kinds of whole task (the procedure, materials and how the parts fit): psi, standard normal at the start (experience outside school), fixe… |
| G_UNANCHORED | judgement |  | 0 | world.py: The lesson is encoded with probability ENC_FLOOR + (1 - ENC_FLOOR) * sigmoid(ENC_K (A - ENC_MID)); an unencoded lesson gives G_UNANCHORED of the gain; anchored knowledge forgets more slowly… |
| HALF_MAX | judgement |  | 0 | cap on a component's half-life (days) under the spacing rules |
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
| INTF_WG | judgement |  | 0 | R3 (MEM_INTF, off): W x gbar, how much faster a mean-gain day ticks than a gain-free day (1: twice); read only under MEM_INTF |
| KN_K | judgement |  | 0 | world.py: **v7d: a known state with a small slip** (PREREGISTRATION.md v7d): the response to a short item mixes a known state, kappa = sigmoid(KN_K (share of limit - AUTOMATED)), answered right but f… |
| LAB_FAIL | judgement |  | 0 | world.py: A new day's first successful retrieval multiplies the labile stability by 1 + LAB_G (1 - R); a failed one by LAB_FAIL. |
| LAB_G | judgement |  | 0 | world.py: A new day's first successful retrieval multiplies the labile stability by 1 + LAB_G (1 - R); a failed one by LAB_FAIL. |
| LAB_S0 | judgement |  | 0 | world.py: **v7i: two stores per component** (complementary learning systems; on when TWO_STORE): gains from practice, lessons and experiments enter a labile store that forgets on the FSRS curve from… |
| LOW_W | judgement |  | 0 | world.py: - Teacher support feeds value (TV_W), more for learners below their class (LOW_W). |
| MC_SHARE | judgement |  | 0 | world.py line 512 (v5a); no description beyond the code |
| MEM_C | judgement |  | 0 | R1 (MEM_FLOOR 2, off): decay exponent c in ((1 + t_prev/h)/(1 + t_now/h))^c; 1 is the current hyperbola; read only under MEM_FLOOR 2 |
| MEM_DUR | judgement |  | 0 | world.py: In skill items the durable store adds at most MEM_DUR logits: the lasting gain from practice lives in the component, not the item. |
| MEM_FLOOR | judgement |  | 0 | memory rival switch: 0 the current decay; 2 R1, the gain above theta0 decays as a power law with no floor; 1 (the trio) refused, not built |
| MEM_INTF | judgement |  | 0 | memory rival switch R3 (interference clock): decay time per calendar day (1 + INTF_WG g/gbar_d)/m instead of 1 |
| MEM_SAV | judgement |  | 0 | memory rival switch R2 (storage/retrieval savings): gains below the old peak multiplied by 1 + SAV_K S/L, S the realised gains (never decays) |
| MIS_ARG | judgement |  | 0 | world.py: A partner's answer persuades through confidence and through the reason that comes with it: ARG * (s_other - s_self), where s is the share of limit on the component for a right answer (an un… |
| MIS_CORRECT | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| MIS_FLOOR | judgement |  | 0 | world.py: On a trap item the misconception answers instead of the correct schema with probability sigmoid(MIS_K (mu - share of limit)); feedback on a trap error weakens mu in proportion to the correc… |
| MIS_GROW | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| MIS_K | judgement |  | 0 | world.py: On a trap item the misconception answers instead of the correct schema with probability sigmoid(MIS_K (mu - share of limit)); feedback on a trap error weakens mu in proportion to the correc… |
| MIS_PASS | judgement |  | 0 | world.py line 529 (v5c); no description beyond the code |
| MIS_PREV | judgement |  | 0 | world.py: MIS_PER_DOMAIN components per taught domain carry an intuitive misconception, held by MIS_PREV of learners at a strength mu. |
| NOTICE_0 | judgement |  | 0 | world.py: Beyond the taught context the learner must first notice that the component applies: success x sigmoid(NOTICE_K (span - distance) + NOTICE_0), replacing v6a's graded penalty. |
| NOTICE_K | judgement |  | 0 | world.py: Beyond the taught context the learner must first notice that the component applies: success x sigmoid(NOTICE_K (span - distance) + NOTICE_0), replacing v6a's graded penalty. |
| OBS_COMP_SD | judgement |  | 0 | SD of the per-component difficulty offset under OBS_2PL; the same .3 the 1PL model writes inline (kept) |
| OMEGA_HIST_SCI | judgement |  | 0 | the argument components q6-7: history on science |
| OMEGA_HIST_VERB | judgement |  | 0 | build's coupling loading of history q0-2 on verbal |
| OMEGA_SCI_HIST | judgement |  | 0 | the argument components q6-7: science on history |
| OMEGA_SCI_MATHS | judgement |  | 0 | build's coupling loading of science q0-2 on maths (three science components also in maths) |
| ONSET_MEAN | judgement |  | 0 | world.py: Pubertal status P = sigmoid((age - onset) / P_WIDTH), onset normal (ONSET_MEAN, ONSET_SD). |
| ONSET_SD | judgement |  | 0 | world.py: Pubertal status P = sigmoid((age - onset) / P_WIDTH), onset normal (ONSET_MEAN, ONSET_SD). |
| OPT0 | judgement |  | 0 | adolescence: self-concept optimism at 8.5, fading by OPT_SLOPE a year |
| OPT_SLOPE | judgement |  | 0 | adolescence: self-concept optimism at 8.5, fading by OPT_SLOPE a year |
| PARENT_HELP | judgement |  | 0 | world.py line 530 (v5c); no description beyond the code |
| PEER_SHARE | judgement |  | 0 | world.py: A help request goes to the most able friend PEER_SHARE of the time. |
| PG_DAYS | judgement |  | 0 | days the class practice game runs (patterns n1_tipping) |
| PROT_BASE | judgement |  | 0 | world.py: - Protest: on self-directed attempts, a deliberate wrong answer with logit PROT_BASE - PROT_K * belonging logit (behaviour code 4; teaches nothing). |
| PROT_K | judgement |  | 0 | world.py: - Protest: on self-directed attempts, a deliberate wrong answer with logit PROT_BASE - PROT_K * belonging logit (behaviour code 4; teaches nothing). |
| P_WIDTH | judgement |  | 0 | world.py: Pubertal status P = sigmoid((age - onset) / P_WIDTH), onset normal (ONSET_MEAN, ONSET_SD). |
| Q0 | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| QC_T0 | judgement |  | 0 | the slot (1-based) below which the position term is flat |
| Q_AB | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_CLIM | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_MAP | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_PI | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| Q_RUN | judgement |  | 0 | world.py: After each error a learner stops that domain's practice for the day with chance sigmoid(Q0 + Q_RUN x error run + Q_AB x [ability attribution] - Q_PI x conscientiousness - Q_MAP x mastery go… |
| R231_C0 | judgement |  | 0 | learned-choice starting level |
| R231_G | judgement |  | 0 | learned-choice growth per correct choice |
| R30_KAPPA | judgement |  | 0 | the durable share of restudy's component gain |
| R30_LAB_DAYS | judgement |  | 0 | e-folding in calendar days of restudy's labile component gain, made durable by a later recalled success (retrieval vs storage strength) |
| R30_RET_HALF | judgement |  | 0 | a recalled success multiplies the component half-life by 1 + R30_RET_HALF (1 - p) on any day |
| RATE_B | judgement |  | 0 | world.py: - Learning rate. rate = exp(RATE_B * b + RATE_V * mean value) scales lesson and practice gains: capacity sets how fast expertise is gained (Stern 2017), and motivation, which follows self-c… |
| RATE_V | judgement |  | 0 | world.py: - Learning rate. rate = exp(RATE_B * b + RATE_V * mean value) scales lesson and practice gains: capacity sets how fast expertise is gained (Stern 2017), and motivation, which follows self-c… |
| REFUTE | judgement |  | 0 | world.py line 530 (v5c); no description beyond the code |
| RESIST_SLOPE | judgement |  | 0 | world.py: - Peer weight (1 + P)(1 - RESIST_SLOPE x years past 14) multiplies classmates' work-avoidance pull and a pull of each learner's value toward their friends' (FRIEND_V). |
| RESP_TAU | judgement |  | 0 | world.py line 387 (Response noise structure (switch, off by default): most of an answer's noise is a persistent learner-by-item state drifting over days, with fresh logistic no...); no description be… |
| RE_C | judgement |  | 0 | world.py: A success through recall teaches more the less likely it was: gain x (1 + RE_C (1 - p)) / (1 + RE_C / 2), p being the item's chance of success in its format. |
| RF_PRIM | judgement |  | 0 | world.py: - A refutation lesson (experiments) raises the cue in both framings by RF_SC and weakens the fragment by RF_PRIM, beside the ordinary lesson gain. |
| RF_SC | judgement |  | 0 | world.py: - A refutation lesson (experiments) raises the cue in both framings by RF_SC and weakens the fragment by RF_PRIM, beside the ordinary lesson gain. |
| RHO_APP | judgement |  | 0 | world.py line 534 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RHO_ID | judgement |  | 0 | world.py line 536 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RHO_TS | judgement |  | 0 | world.py line 537 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| RT_BASE | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_HINT | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_PER_ELEM | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_SD | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| RT_SPEED | judgement |  | 0 | world.py line 509 (v5a); no description beyond the code |
| S0 | judgement |  | 0 | world.py: A first successful retrieval sets S = S0; each later success multiplies S by 1 + G_STAB * S^-S_EXP * (exp(R_EFF * (1 - p)) - 1), p being the chance it would succeed, so easy repeats add lit… |
| SAV_K | judgement |  | 0 | R2 (MEM_SAV, off): size of savings per unit of stored gain relative to the limit; 1 is the primary value of memory_discriminators.md; read only under MEM_SAV |
| SC_ERR | judgement |  | 0 | world.py: Correction after a trap error raises it in the error's framing (SC_ERR, SPILL to the other) and weakens the fragment; both scale with confidence before the error, 0.5 + confidence (hypercor… |
| SC_LAMBDA | judgement |  | 0 | world.py line 391 (Self-concept formation, v7w (switch, off by default): standing mixes class- and cohort-referenced z (SC_LAMBDA on the class), comparison weights K = SC_A RHO...); no description be… |
| SC_MAX | judgement |  | 0 | world.py: - A teacher who knows the misconception raises the cue weekly in both framings (SC_REF, toward SC_MAX). |
| SC_PHI | judgement |  | 0 | world.py line 391 (Self-concept formation, v7w (switch, off by default): standing mixes class- and cohort-referenced z (SC_LAMBDA on the class), comparison weights K = SC_A RHO...); no description be… |
| SC_PSI | judgement |  | 0 | world.py line 394 comment: share of the residual at the broad-group level (Shavelson: maths/science, verbal/history) |
| SC_REF | judgement |  | 0 | world.py: - A teacher who knows the misconception raises the cue weekly in both framings (SC_REF, toward SC_MAX). |
| SC_RESID_TAU | judgement |  | 0 | world.py line 392 comment: weeks; 0 keeps the residual stable, > 0 lets it drift (AR(1) per weekly update) |
| SC_SCALE | judgement |  | 0 | world.py line 391 (Self-concept formation, v7w (switch, off by default): standing mixes class- and cohort-referenced z (SC_LAMBDA on the class), comparison weights K = SC_A RHO...); no description be… |
| SC_SIGMA | judgement |  | 0 | world.py line 391 (Self-concept formation, v7w (switch, off by default): standing mixes class- and cohort-referenced z (SC_LAMBDA on the class), comparison weights K = SC_A RHO...); no description be… |
| SIM_MAX | judgement |  | 0 | world.py: Neighbouring components in a domain have a similarity in [0, SIM_MAX]. |
| SKIP_BASE | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_MAP | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_PAV | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SKIP_WA | judgement |  | 0 | world.py line 524 (v5b); no description beyond the code |
| SLIP | judgement |  | 0 | world.py: **v7d: a known state with a small slip** (PREREGISTRATION.md v7d): the response to a short item mixes a known state, kappa = sigmoid(KN_K (share of limit - AUTOMATED)), answered right but f… |
| SOC_SD | judgement |  | 0 | world.py: Each learner nominates Poisson(N_FRIENDS / 2, scaled by a sociability with spread SOC_SD) classmates by similarity; friends are those nominated either way. |
| SPAN0 | judgement |  | 0 | world.py: Each learner and component has a span (start SPAN0): how far from the taught context the learner sees that the component applies. |
| SPAN_CASE | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPAN_CMP | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPAN_G | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPAN_INV | judgement |  | 0 | world.py: A success at distance widens the span (SPAN_G x distance); a lesson case adds SPAN_CASE; comparing cases adds SPAN_CMP; inventing with contrasting cases adds SPAN_INV. |
| SPILL | judgement |  | 0 | world.py: - Correction after a trap error, peers and discussion change the priority in the framing where they happen, with SPILL of the change in the other framing; a hybrid formed in a lesson is in… |
| SP_G | judgement |  | 0 | v7f spacing rule's gain per new-day practice (superseded by v7h; read only when SPACE_RULE = 'v7f') |
| SP_T | judgement |  | 0 | v7f spacing rule's gap scale (days) |
| START_H | judgement |  | 0 | the starting level's dependence on h |
| START_SCALE | judgement |  | 0 | starting level theta = START_SCALE k_tilde exp(START_H h); theta0 is also the forgetting floor's lower bound |
| STATE_SD | judgement |  | 0 | world.py line 494 (v0, set before any run); no description beyond the code |
| STEREO_SHARE | judgement |  | 0 | world.py: The appraisal has a stable part and a weekly part pulled toward BS_TEACH * the teacher's support for the learner + BS_PEER * help received from friends that week + BS_REC * standing in clas… |
| STUDY_FRAC | judgement |  | 0 | world.py line 375 (v0, set before any run); no description beyond the code |
| SUMMER_DAYS | judgement |  | 0 | world.py: A summer break of SUMMER_DAYS calendar days separates the two school years. |
| SUPPORT | judgement |  | 0 | world.py line 489 (v0, set before any run); no description beyond the code |
| SWITCH_K | judgement |  | 0 | world.py: Partners who disagree end on one answer: each takes the other's with probability sigmoid(SWITCH_K (own judged chance - partner's)). |
| S_RESP | judgement |  | 0 | world.py line 387 (Response noise structure (switch, off by default): most of an answer's noise is a persistent learner-by-item state drifting over days, with fresh logistic no...); no description be… |
| TEACHER_KNOWS | judgement |  | 0 | world.py: Each class's teacher knows each misconception with probability TEACHER_KNOWS and, for a taught component whose misconception they know, teaches against it weekly. |
| TEST_DIST | judgement |  | 0 | world.py: Test items sit at TEST_DIST from the taught context, so transfer spans enter tests. |
| TEST_SD | judgement |  | 0 | v7a rival A: test-sitting shock SD (read only when RIVAL contains A; RIVAL is unset in every run) |
| TRAP_SHARE | judgement |  | 0 | world.py line 510 (v5a); no description beyond the code |
| TR_COST | judgement |  | 0 | world.py: An item at distance beyond the span costs TR_COST logits per unit of excess. |
| TS_AE | judgement |  | 0 | world.py: - Agency: agentic engagement each week (mastery goal plus belonging) moves the teacher's support for that learner toward the class teacher's warmth + TS_AE * last week's agentic engagement… |
| TV_W | judgement |  | 0 | world.py: - Teacher support feeds value (TV_W), more for learners below their class (LOW_W). |
| US_RH | judgement |  | 0 | SUMMER_USE (off): correlation of the summer-use trait with home resources |
| US_SD | judgement |  | 0 | SUMMER_USE (off): log-normal spread of summer-use dose |
| V8E2_AV | judgement |  | 0 | value's practice-effort weight a_V per SD on the V8E2 path, a_S / 4 at calibration |
| V8E2_BV | judgement |  | 0 | test effort per SD of value on the V8E2 path (b_V; V8F replaces it with V8F_BV) |
| V8E2_OPT | judgement |  | 0 | value -> optional practice rate per SD (V8E2 path; replaced by V8E5_OV under V8E5) |
| V8E2_QUIT | judgement |  | 0 | value -> quit logit per SD (replaced by V8E5_QV under V8E5) |
| V8E5_OV | judgement |  | 0 | optional practice's logit per SD of value (V8E5; replaces V8E2_OPT) |
| VALUE_SD_D | judgement |  | 0 | the day-0 value draw's per-domain SD; see VALUE_SD_G |
| VALUE_SD_G | judgement |  | 0 | the day-0 value draw's shared SD (build; the v8e and v8e2 innovations take the same shape); V8E_SIG0 = hypot(VALUE_SD_G, VALUE_SD_D) |
| VIS_COST | judgement |  | 0 | world.py: When a board of the class's top answerers is shown, optional practice falls by exp(-VIS_COST * hide * chance of appearing on it) and rises with performance-approach for the rest (Bursztyn &… |
| VIS_PAP | judgement |  | 0 | world.py line 538 (v5d: belonging, identity, agency (set before any v5d run)); no description beyond the code |
| WARM_DROP | judgement |  | 0 | world.py: - Entering a middle school (to_middle_school): classes re-formed by level (at random when MS_CLASSES=random, v7b2), friendships re-formed, teachers less warm (WARM_DROP) and offering less a… |
| WA_SPREAD | judgement |  | 0 | world.py line 521 (v5b); no description beyond the code |
| XFER_TAU | judgement |  | 0 | XFER (NOT REGISTERED, off): share of a direct gain passed to hyperedge partners |

## Fill a target's estimand (T1)

<a id="target-estimand"></a>

| target | role | ladder | fields not established | source |
|---|---|---|---|---|
| AT1_d | held-out | T0 | timing_lag, controls | Mezulis, A. H., Abramson, L. Y., Hyde, J. S., & Hankin, B. L. (2004). Is there a universal positivity bias in attributions? A meta-analytic review of individua… |
| AT2_r | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Goetz, T., Frenzel, A. C., Pekrun, R., Hall, N. C., & Ludtke, O. (2007). Between- and within-domain relations of students' academic emotions. Journal of Educat… |
| AT3_beta | held-out | T0 | timing_lag | Burnette, J. L., O'Boyle, E. H., VanEpps, E. M., Pollack, J. M., & Finkel, E. J. (2013). Mind-sets matter: A meta-analytic review of implicit theories and self… |
| AT3_quit | held-out | T0 | timing_lag | Burnette, J. L., O'Boyle, E. H., VanEpps, E. M., Pollack, J. M., & Finkel, E. J. (2013). Mind-sets matter: A meta-analytic review of implicit theories and self… |
| AT5_d | held-out | T0 | reliability | Sisk, V. F., Burgoyne, A. P., Sun, J., Butler, J. L., & Macnamara, B. N. (2018). To what extent and under which circumstances are growth mind-sets important to… |
| B1_test | held-out | T0 | reliability | Korpershoek, H., Canrinus, E. T., Fokkens-Bruinsma, M., & de Boer, H. (2020). The relationships between school belonging and students' motivational, social-emo… |
| BF2_ratio | tuned | T0 | reliability | Derived from two sources: Fang, J., Huang, X., Zhang, M., Huang, F., Li, Z., & Yuan, Q. (2018). The big-fish-little-pond effect on academic self-concept: A met… |
| C4S_bottom | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| C4S_gap | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Internal, as C4S_bottom. |
| C4S_top | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Internal, as C4S_bottom. |
| C4_bottom | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| C4_gap | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Internal, as C4_bottom (Eedi M4). |
| C4_top | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| DV1_r_maths_verbal | tuned | T0 | reliability | Wan et al. 2021; Möller 2009, 2020 (Lit `K14…md:305`) |
| G1R_map | tuned | T0 | reliability, timing_lag | Van Yperen et al. 2014 meta (PR l.99, restated l.2064) |
| G1R_pap | tuned | T0 | reliability, timing_lag | Van Yperen et al. 2014 meta (PR l.99, restated l.2064) |
| G1R_pav | tuned | T0 | reliability, timing_lag | Van Yperen et al. 2014 meta (PR l.99, restated l.2064) |
| G1_map | diagnostic | T0 | reliability, timing_lag | Van Yperen, N. W., Blaga, M., & Postmes, T. (2014). A meta-analysis of self-reported achievement goals and nonself-report performance across three achievement… |
| G1_pap | diagnostic | T0 | reliability, timing_lag | Van Yperen, Blaga & Postmes 2014 (as G1_map). |
| G1_pav | diagnostic | T0 | reliability, timing_lag | Van Yperen, Blaga & Postmes 2014 (as G1_map). |
| G2_heavy_ts | held-out | T0 | reliability | Baker, R. S., Corbett, A. T., Koedinger, K. R., & Wagner, A. Z. (2004). Off-task behavior in the cognitive tutor classroom: When students "game the system". Pr… |
| G3_pap | held-out | T0 | reliability | Baker, R. S., Walonoski, J., Heffernan, N., Roll, I., Corbett, A., & Koedinger, K. (2008). Why students engage in 'gaming the system' behavior in interactive l… |
| G3_value | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Baker et al. 2008 (PR l.101) |
| H1_bottom | tuned | T0 | reliability | J2 1.5, Wood & Wood 1999 (PR l.103) |
| H1_bottom_1101b | held-out | T0 | reliability | Wood, H., & Wood, D. (1999). Help seeking, learning and contingent tutoring. Computers & Education, 33(2-3), 153-169. https://doi.org/10.1016/S0360-1315(99)000… |
| H1_top | tuned | T0 | reliability | J2 1.5, Wood & Wood 1999 (PR l.103) |
| H1_top_1101b | held-out | T0 | reliability | Wood, H., & Wood, D. (1999). Help seeking, learning and contingent tutoring. Computers & Education, 33(2-3), 153-169. https://doi.org/10.1016/S0360-1315(99)000… |
| IL1_d1 | held-out | T0 | reliability | Taylor, K., & Rohrer, D. (2010). The effects of interleaved practice. Applied Cognitive Psychology, 24(6), 837-848. https://doi.org/10.1002/acp.1598 (the dir a… |
| KPa_diff | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Steinberg, R. N., & Sabella, M. S. (1997). Performance on multiple-choice diagnostics and complementary exam problems. The Physics Teacher, 35(3), 150-155. The… |
| KPbT_strong | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.241, restated l.2080–2120) |
| KPbT_weak_e | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.241, restated l.2080–2120) |
| KPbT_weak_n | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.241, restated l.2080–2120) |
| KPb_before | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.241, restated l.2080–2120) |
| KPb_strong | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao, L., & Redish, E. F. (2006). Model analysis: Representing and assessing the dynamics of student learning. Physical Review Special Topics - Physics Educatio… |
| KPb_weak_e | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (as KPb_strong). |
| KPb_weak_n | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (as KPb_strong). |
| KPc_l1 | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.242) |
| KPc_ratio | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bao & Redish 2006 (PR l.242) |
| LA_diff | held-out | T0 | reliability | Breuer, S., Scherndl, T., & Ortner, T. M. (2023). Effects of response format on achievement and aptitude assessment results: multi-level random effects meta-an… |
| LA_r | held-out | T0 | timing_lag | Rodriguez, M. C. (2003). Construct equivalence of multiple-choice and constructed-response items: A random effects synthesis of correlations. Journal of Educat… |
| LB_ratio | diagnostic | T0 | reliability | Conway, M. A., Cohen, G., & Stanhope, N. (1991). On the very long-term retention of knowledge acquired through formal education: Twelve years of cognitive psyc… |
| LB_ratio_k | diagnostic | T0 | reliability | Conway et al. 1991 (PR l.181, l.2122) |
| LE_d | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Pan, S. C., & Rickard, T. C. (2018). Transfer of test-enhanced learning: Meta-analytic review and synthesis. Psychological Bulletin, 144(7), 710-756. |
| LF_rt | held-out | T0 | reliability | Koedinger, K. R., Corbett, A. T., & Perfetti, C. (2012). The Knowledge-Learning-Instruction framework: Bridging the science-practice chasm to enhance robust st… |
| M1_asymmetry | diagnostic | T0 | reliability | Crouch, C. H., & Mazur, E. (2001). Peer Instruction: Ten years of experience and results. American Journal of Physics, 69(9), 970-977. |
| M1_neither_gain | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Smith, M. K., Wood, W. B., Adams, W. K., Wieman, C., Knight, J. K., Guild, N., & Su, T. T. (2009). Why peer discussion improves student performance on in-class… |
| M1_switch_rw | diagnostic | T0 | reliability | Crouch & Mazur 2001 (as M1_asymmetry). |
| M2_ratio | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Tudge, J. R. H. (1992). Processes and consequences of peer collaboration: A Vygotskian analysis. Child Development, 63(6), 1364-1379. |
| M3_pairs | diagnostic | T0 | reliability | Becker, J., Brackbill, D., & Centola, D. (2017). Network dynamics of social influence in the wisdom of crowds. Proceedings of the National Academy of Sciences,… |
| M3_right_hub | diagnostic | T0 | reliability | Becker, Brackbill & Centola 2017 (as M3_pairs). |
| M3_wrong_hub | diagnostic | T0 | reliability | Becker, Brackbill & Centola 2017 (as M3_pairs). |
| M4_density | held-out | T0 | reliability | van Rijsewijk, L. G. M., Oldenburg, B., Snijders, T. A. B., Dijkstra, J. K., & Veenstra, R. (2018). A description of classroom help networks, individual networ… |
| M4_downhill | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | none: no source; the band is a modelling assumption, not a test. None for the size. Registered against van Rijsewijk, L., Dijkstra, J. K., Pattiselanno, K., St… |
| M4_isolates | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | van Rijsewijk et al. 2016, 2018 (PR l.123) |
| M4_reciprocity | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | van Rijsewijk, L., Dijkstra, J. K., Pattiselanno, K., Steglich, C., & Veenstra, R. (2016). Who helps whom? Investigating the development of adolescent prosocia… |
| N1_high | diagnostic | T0 | population_age, reliability | Centola et al. 2018 (PR l.147) |
| N1_low | diagnostic | T0 | reliability | Centola et al. 2018 (PR l.147) |
| N2_overall | diagnostic | T0 | reliability | Bursztyn & Jensen 2015 (PR l.148) |
| NWc_gap_sd | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bilalić et al. 2008 (PR l.272) |
| P10_spurt | held-out | T0 | unit, reliability, timing_lag, controls, estimator | van der Maas, H. L. J., & Molenaar, P. C. M. (1992). Stagewise cognitive development: An application of catastrophe theory. Psychological Review, 99(3), 395-41… |
| P10_var_ratio | held-out | T0 | unit, reliability, controls, estimator | van der Maas, H. L. J., & Molenaar, P. C. M. (1992). Stagewise cognitive development: An application of catastrophe theory. Psychological Review, 99(3), 395-41… |
| P1_gain | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Internal, as P1_share. |
| P1_share | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Internal: a separate study (gstate.py) and a separate study (filter_recheck.py), on XES3G5M (TAL Education, https://github.com/ai4ed/XES3G5M), ASSISTments 2012… |
| P2-SC | tuned | T0 | reliability | Möller 2009 (as P2_self_concept) |
| P2_achievement | diagnostic | T0 | reliability | Möller et al. 2009 meta (PR l.16) |
| P2_self_concept | tuned | T0 | reliability | Möller 2009 (PR l.16); calibration target (`targets.py` SETTLED_AS_CALIBRATION) |
| P3_d10 | held-out | T0 | reliability | Sala, G., & Gobet, F. (2017). Does far transfer exist? Negative evidence from chess, music, and working memory training. Current Directions in Psychological Sc… |
| P4_expert | held-out | T0 | reliability, timing_lag | Tetzlaff, L., Simonsmeier, B. A., Peters, T., & Brod, G. (2025). A cornerstone of adaptivity: A meta-analysis of the expertise reversal effect. Learning and In… |
| P4_novice | held-out | T0 | reliability, timing_lag | Tetzlaff, L., Simonsmeier, B. A., Peters, T., & Brod, G. (2025). A cornerstone of adaptivity: A meta-analysis of the expertise reversal effect. Learning and In… |
| P5_item_repeat | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| P5_rich_pt | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Shavelson et al. 1993 (PR l.19) |
| P7_item_ratio | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Withheld until the study it comes from is published; the setting stands as set. |
| PH_intrusive | diagnostic | T0 | reliability | Patall et al. 2008; Pomerantz et al. 2007 (PR l.125) |
| PH_supportive | diagnostic | T0 | reliability | Patall et al. 2008; Pomerantz et al. 2007 (PR l.125) |
| PS1_spin | held-out | T0 | reliability | Zhang, C., Huang, Y., Wang, J., Lu, D., Fang, W., Stamper, J., Fancsali, S., Holstein, K., & Aleven, V. (2019). Early detection of wheel spinning: Comparison a… |
| PS2_quit | diagnostic | T0 | reliability | Kai, Almeda, Baker, Heffernan & Heffernan 2018 (as PS1_spin). |
| PS2_share | diagnostic | T0 | reliability | Kai et al. 2018 (as PS1_spin). |
| RF1_d | held-out | T0 | reliability | Schroeder, N. L., & Kucera, A. C. (2022). Refutation text facilitates learning: A meta-analysis of between-subjects experiments. Educational Psychology Review,… |
| SL1_err | diagnostic | T0 | reliability | Corbett, A. T., & Anderson, J. R. (1995). Knowledge tracing: Modeling the acquisition of procedural knowledge (Technical Report CMU-CS-95-129). School of Compu… |
| SS1_session_carry_r | diagnostic | T0 | reliability | Withheld until the study it comes from is published; the setting stands as set. |
| SS2_momentary_lag1_r | diagnostic | T0 | reliability | Withheld until the study it comes from is published; the setting stands as set. |
| SS3_item_stability_r | diagnostic | T0 | reliability | Withheld until the study it comes from is published; the setting stands as set. |
| SS5_residual_dll_excess | diagnostic | T0 | reliability | Withheld until the study it comes from is published; the setting stands as set. |
| T1_dip_share | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Donner & Hardy 2015 (PR l.82) |
| T1_pass_share | diagnostic | T0 | population_age, unit, instrument, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Donner, Y., & Hardy, J. L. (2015). Piecewise power laws in individual learning curves. Psychonomic Bulletin & Review, 22(5), 1308-1319. |
| T2b_item_value_lrr | diagnostic | T0 | reliability | Internal: a separate study (PREREG.md check 2 follow-up; followup.py; in an earlier commit to), on kddcup2010-bridge06 and kddcup2010-algebra0607 half A |
| TG_ratio | diagnostic | T0 | reliability | Schwartz et al. 2011 (PR l.187) |
| TG_routine | held-out | T0 | reliability | Schwartz, D. L., Chase, C. C., Oppezzo, M. A., & Chin, D. B. (2011). Practicing versus inventing with contrasting cases: The effects of telling first on learni… |
| TREP0_same_day_repeat_adv | diagnostic | T0 | reliability | as TREP1_same_day_repeat_adv |
| TREP1_same_day_repeat_adv | diagnostic | T0 | reliability | Internal: diag/row28_data.py (fix-queue row 28, pre-registered an earlier commit, read 20 Nov 2026): the programme's own analysis of EdNet KT1 (Riiid; Choi et… |
| V8E_r_effort_pre | tuned | T0 | reliability, timing_lag | K25: Lei 2018 meta |
| Z1_answer_test | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bastani et al. 2025 (PR l.85) |
| Z1_hint_test | diagnostic | T0 | unit, reliability, timing_lag, contrast, controls, estimator, observed_or_latent | Bastani et al. 2025 (PR l.85) |
| Z3_increase | held-out | T0 | reliability | Feng, M., Heffernan, N., & Koedinger, K. (2009). Addressing the assessment challenge with an online system that tutors as it assesses. User Modeling and User-A… |

## Give a target a fingerprint

<a id="target-fingerprint"></a>

| target | role | discriminating | basis |
|---|---|---|---|
| AT1_d | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| AT2_r | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| AT5_d | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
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
| G1R_pap | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| G1_pap | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| G2_heavy_ts | held-out |  |  |
| G3_pap | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| G4_wa | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| IAFM_delta | held-out | unspecified | not in out/discrimination.json: no run has computed the key |
| IAFM_delta_positive | held-out | unspecified | not in out/discrimination.json: no run has computed the key |
| IAFM_theta | held-out | unspecified | not in out/discrimination.json: no run has computed the key |
| IAFM_theta_below_mastery | held-out | unspecified | not in out/discrimination.json: no run has computed the key |
| K55a_near_d | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| K55a_near_ratio_dm | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| LA_r | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| LD_high | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| LD_low | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| LE_d | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| M1_neither_gain | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| N1_high | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| N2_bottom | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| N2_overall | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P10_spurt | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P10_var_ratio | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P1_share | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P1_share_1101b | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P2-SC | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| P3_d10 | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P4_novice | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P7_item_ratio | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P8_pre_gain | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| P8_pre_post_dis | held-out |  |  |
| P9_testing | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| PH_intrusive | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| PH_supportive | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| RE1 | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE2 | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE4_coef | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RE4_r | tuned | unspecified | statistic not in out/discrimination.json (2 Nov base) |
| RF1_d | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| S1_harvesters | tuned | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| SL1_err | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| SS1_session_carry_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS2_momentary_lag1_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS3_item_stability_r | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| SS5_residual_dll_excess | diagnostic | unspecified | not in out/discrimination.json: no run has computed the key |
| T1_dip_share | diagnostic | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
| T2b_item_value_lrr | diagnostic | no | row 35's readout: blind to no_item_memory (+0.095 +/- 0.058) and no_chunks (+0.085 +/- 0.075), seeds 0-2 |
| TG_routine | held-out | no | moved (\|z\| >= 3) by 0 of 19 ablations, out/discrimination.json (2 Nov base, seeds 0-1) |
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

## Confirm a target's age match

<a id="target-age"></a>

| target | role | age | note |
|---|---|---|---|
| AT1_d | held-out | PART | all ages pooled (meta reports age differences) |
| AT2_r | diagnostic | unspecified | unspecified |
| AT3_beta | held-out | PART | pooled |
| AT3_quit | held-out | PART | pooled |
| AT5_d | held-out | PART | pooled; Yeager grade 9 |
| B1_test | held-out | OFF | secondary education |
| BF1_context | tuned | PART | pooled; Marsh & Hau age 15; "at primary age about 0.2" |
| BF2_ratio | tuned | PART | as BF1 |
| C4S_bottom | diagnostic | PART | English pupils, median age 13 |
| C4S_gap | diagnostic | PART | English pupils, median age 13 |
| C4S_top | diagnostic | PART | English pupils, median age 13 |
| C4_bottom | diagnostic | unspecified | unspecified |
| C4_gap | diagnostic | unspecified | unspecified |
| C4_top | diagnostic | unspecified | unspecified |
| DC1_near | tuned | OFF | ages 14–15 (Jansen: grade 9) |
| DC2_far | tuned | OFF | ages 14–15 |
| DC2_gap | tuned | OFF | ages 14–15 |
| DC3_far_ratio | tuned | OFF | ages 14–15 |
| DC3_near_ratio | tuned | OFF | ages 14–15 |
| DC4_near_minus_far | tuned | OFF | ages 14–15 |
| G1R_map | tuned | PART | pooled; reporting noise from PALS reliabilities, grades 3–9 |
| G1R_pap | tuned | PART | pooled; reporting noise from PALS reliabilities, grades 3–9 |
| G1R_pav | tuned | PART | pooled; reporting noise from PALS reliabilities, grades 3–9 |
| G1_map | diagnostic | unspecified | unspecified |
| G1_pap | diagnostic | unspecified | unspecified |
| G1_pav | diagnostic | unspecified | unspecified |
| G2_heavy | diagnostic | unspecified | unspecified |
| G2_heavy_ts | held-out | OFF | ages about 12 to 14 |
| G2_partial | held-out | OFF | N 70 middle-school students, one Cognitive Tutor lesson |
| G2_share | tuned | OFF | N 70 middle-school students, one Cognitive Tutor lesson |
| G3_pap | held-out | OFF | ages 12-14 |
| G3_value | diagnostic | OFF | ages 12-14 |
| G4_map | held-out | PART | not recorded |
| G4_skip | held-out | PART | pooled; the scales behind it are used at ages 9–16 |
| G4_wa | held-out | PART | not recorded |
| H1_bottom | tuned | OFF | 42 pupils aged 14–15, UK secondary |
| H1_bottom_1101b | held-out | OFF | aged 14–15 |
| H1_top | tuned | OFF | 42 pupils aged 14–15, UK secondary |
| H1_top_1101b | held-out | OFF | aged 14–15 |
| IAFM_delta | held-out | PART | 8 of 27 datasets upper elementary (grades 4-6); the rest middle school to college (SI Table S1) |
| IAFM_delta_positive | held-out | PART | 8 of 27 datasets upper elementary (grades 4-6); the rest middle school to college (SI Table S1) |
| IAFM_theta | held-out | PART | 8 of 27 datasets upper elementary (grades 4-6); the rest middle school to college (SI Table S1) |
| IAFM_theta_below_mastery | held-out | PART | 8 of 27 datasets upper elementary (grades 4-6); the rest middle school to college (SI Table S1) |
| IL1_d1 | held-out | OFF | age_status stays the age catalogue's (OFF) until the age-match step re-reads it. Taylor & Rohrer 2010: grade 4, ages 10-11 (M 10.5), overlapping the harness's 8.5-10.5 at its top; the interaction cla… |
| K55a_near_d | diagnostic | unspecified | grade 3 (about 8-9), selected for mathematics difficulty; not yet in the age catalogue |
| K55a_near_ratio_dm | diagnostic | unspecified | grade 2 (about 7-8), selected for difficulty in both domains; not yet in the age catalogue |
| KPa_diff | diagnostic | unspecified | unspecified |
| KPa_intuitive | held-out | OFF | university |
| KPbT_strong | diagnostic | OFF | introductory university physics (FCI) |
| KPbT_weak_e | diagnostic | OFF | introductory university physics (FCI) |
| KPbT_weak_n | diagnostic | OFF | introductory university physics (FCI) |
| KPb_before | diagnostic | OFF | introductory university physics (FCI) |
| KPb_strong | diagnostic | unspecified | unspecified |
| KPb_weak_e | diagnostic | unspecified | unspecified |
| KPb_weak_n | diagnostic | unspecified | unspecified |
| KPc_l1 | diagnostic | OFF | as KP-b |
| KPc_ratio | diagnostic | OFF | as KP-b |
| KPg_gap | held-out | PART | ages ~5-16 (diSessa et al. 2004) |
| LA_diff | held-out | PART | pooled; quantitative ages 6–10 −.46, 11–14 −.45, 15–17 −.70; band contains the age stratum |
| LA_r | held-out | PART | pooled |
| LB_ratio | diagnostic | unspecified | unspecified |
| LB_ratio_k | diagnostic | OFF | university cognitive-psychology course |
| LC_rho | held-out | OFF | upper-level undergraduates |
| LD_high | diagnostic | unspecified | unspecified |
| LD_low | diagnostic | unspecified | unspecified |
| LE_d | diagnostic | unspecified | unspecified |
| LF_rt | held-out | PART | not recorded in this search |
| M1_asymmetry | diagnostic | unspecified | unspecified |
| M1_neither_gain | diagnostic | unspecified | unspecified |
| M1_switch_rw | diagnostic | unspecified | unspecified |
| M2_ratio | diagnostic | unspecified | unspecified |
| M3_pairs | diagnostic | unspecified | unspecified |
| M3_right_hub | diagnostic | unspecified | unspecified |
| M3_wrong_hub | diagnostic | unspecified | unspecified |
| M4_density | held-out | OFF | Dutch 12–14-year-olds |
| M4_downhill | diagnostic | unspecified | unspecified |
| M4_isolates | diagnostic | OFF | Dutch 12–14-year-olds |
| M4_reciprocity | diagnostic | unspecified | unspecified |
| N1_high | diagnostic | OFF | online adults |
| N1_low | diagnostic | OFF | online adults |
| N2_bottom | held-out | OFF | US high-school students |
| N2_overall | diagnostic | OFF | US high-school students |
| NWa_r | held-out | PART | pooled |
| NWc_gap_sd | diagnostic | OFF | adult chess players |
| NWi_wicked | diagnostic | OFF | adults (undergraduates) |
| P10_spurt | held-out | PART | theory paper; data ages 4-8 |
| P10_var_ratio | held-out | PART | theory paper; data ages 4-8 |
| P1_gain | diagnostic | PART | XES3G5M Chinese primary maths; Eedi English pupils, median age 13; ASSISTments Massachusetts middle school |
| P1_gain_1101b | held-out | PART | corpora as P1 |
| P1_share | diagnostic | PART | XES3G5M Chinese primary maths; Eedi English pupils, median age 13; ASSISTments Massachusetts middle school |
| P1_share_1101b | held-out | PART | corpora as P1 |
| P2-SC | tuned | PART | pooled; DV1 is the age-matched replacement |
| P2_achievement | diagnostic | PART | pooled across ages |
| P2_self_concept | tuned | PART | pooled; below Year 7 ≈ .23–.27 |
| P3_d10 | held-out | PART | chess-instruction studies, school children |
| P4_expert | held-out | PART | pooled; mostly older learners |
| P4_novice | held-out | PART | pooled (Tetzlaff 2025: 2 of 60 studies primary; that stratum's novice d -0.29, against the band) |
| P5_item_repeat | diagnostic | PART | corpora as P1 |
| P5_rich_pt | diagnostic | PART | grades 5-6 (Shavelson 1993 CRESST TR 361) |
| P6_support | diagnostic | unspecified | unspecified |
| P7_item_ratio | diagnostic | unspecified | unspecified |
| P7_level_ratio | held-out | PART | corpora as P1 |
| P8_pre_gain | held-out | PART | pooled, mostly researcher-made tests |
| P9_testing | diagnostic | unspecified | unspecified |
| PH_intrusive | diagnostic | PART | pooled; grades 1–6 stratum +.06, middle school negative |
| PH_supportive | diagnostic | PART | pooled; grades 1–6 stratum +.06, middle school negative |
| PS1_spin | held-out | unspecified | unspecified |
| PS2_quit | diagnostic | unspecified | unspecified |
| PS2_share | diagnostic | unspecified | unspecified |
| RE1 | tuned | PART | pooled; Marsh 2024 ages 11–12 to 15–16 |
| RE2 | tuned | PART | pooled; Valentine age < 11 stratum .09–.11 |
| RE4_coef | tuned | OFF | ages 11–12 to 15–16 ("younger children are less stable, so the lower ends apply") |
| RE4_r | tuned | OFF | ages 11–12 to 15–16 ("younger children are less stable, so the lower ends apply") |
| RF1_d | held-out | PART | pooled |
| S1_harvesters | tuned | OFF | MOOC learners (adults) |
| SL1_err | diagnostic | unspecified | unspecified |
| SS1_session_carry_r | diagnostic | unspecified | XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue |
| SS2_momentary_lag1_r | diagnostic | unspecified | XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue |
| SS3_item_stability_r | diagnostic | unspecified | XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue |
| SS5_residual_dll_excess | diagnostic | unspecified | XES3G5M is a primary-school mathematics platform (TAL Education); learner ages are not in the corpus; not in the age catalogue |
| T1_dip_share | diagnostic | OFF | online brain-training users (adults); "transition rate fell with age" |
| T1_pass_share | diagnostic | unspecified | unspecified |
| T2b_item_value_lrr | diagnostic | unspecified | KDD Cup 2010 holds no ages; Cognitive Tutor algebra, US secondary |
| TF_ratio | held-out | OFF | undergraduates |
| TG_ratio | diagnostic | OFF | grade 8 |
| TG_routine | held-out | OFF | grade 8 |
| TK_trap | held-out | OFF | middle-school physical science |
| TREP0_same_day_repeat_adv | diagnostic | unspecified | as TREP1_same_day_repeat_adv |
| TREP1_same_day_repeat_adv | diagnostic | unspecified | EdNet KT1 holds no ages; Santa's users prepare for TOEIC (adults); not in the age catalogue |
| V8E4_PF2_value_direct | tuned | PART | England Year 6 (10–11); German Grade 9 |
| V8E5_effort_on_value_given_sc | tuned | OFF | Grade 9 (about 15) |
| V8E_ach_to_value | tuned | PART | Quebec grades 1–4 (about 7–10); Vu meta pooled |
| V8E_r_effort_pre | tuned | PART | pooled |
| V8F_TE1_r_effort_score | tuned | OFF | Sweden Gr 8; PISA age 15; US Gr 12 |
| V8F_TE3_effort_given_sc | tuned | OFF | German Gr 9; Sweden Gr 8 ("ages 14–18, disclosed") |
| Z1_answer_test | diagnostic | OFF | Turkish high school, grades 9–11 |
| Z1_hint_test | diagnostic | OFF | Turkish high school, grades 9–11 |
| Z3_increase | held-out | OFF | ASSISTments vs MCAS; grade 8 |

## Build or score a rival

<a id="rival-unscored"></a>

| mechanism / rival | built | rival | what would tell it apart |
|---|---|---|---|
| coupling/no intrinsic growth | not built | the general level does not grow on its own: R_INTRINSIC 0 (removal test) | grey-box S3 found the general level's dynamics NOT JUSTIFIED on held-out forecasts; if the held-out targets stay in band with R_INTRINSIC 0, the growth term is surplus (findings.yaml F-greybox) |
| self-concept-comparison/individual differences in comparison | not built | learners differ in whether and how strongly they make dimensional and social comparisons (a per-learner A and lambda) | heterogeneous cross-paths: the variance of individual I/E slopes > 0 in multilevel data; the current form predicts one slope |
| self-concept-comparison/learner-specific perceived similarity | not built | each learner holds their own map of which domains are alike (maths-music-poetry as near for one, art and maths as compatible for another); comparisons contrast across domains the learner sees as unlike and assimilate across those they see as alike (Helm et al. 2016; DCT, Moller & Marsh 2013) | cross-paths vary with each learner's rated similarity of the pair; the current form (one fixed FAMILY map) predicts no such moderation; needs data with similarity ratings or an experiment manipulating perceived similarity |
| self-concept-comparison/general self-concept anchor (top-down) | not built | a stable general academic self-concept (Marsh/Shavelson hierarchy, top) pulls every domain self-concept toward it, beyond relative performance; current form has only a small random general residual (phi .15, AR over 36 weeks), not a trait anchor with a top-down weight | domain self-concepts share a stable person factor that predicts later domain self-concept beyond achievement (top-down vs bottom-up cross-lagged models); a learner high in general SC keeps domain SC after a poor term |
| self-concept-comparison/feedback and reflected appraisal | not built | self-concept follows grades and teacher or parent feedback, not the learner's own comparison of accuracies | cross-paths larger on grades than tests at a fixed age (K53 reading 1 already shows this); a grades-fed self-concept reproduces the instrument contrast, the current form does not |
| self-concept-comparison/general factor plus noise (no comparison) | not built | self-concept = achievement + a general self-view + domain noise; low SC correlations from noise and a weak general factor | no negative cross-path conditional on achievement; Arens & Preckel 2018 and Guo 2018 report negative maths<->verbal cross-paths (against this rival) |
| self-concept-comparison/suppression artefact | not built | negative cross-paths arise from regressing on highly correlated achievements (Arens & Preckel 2018 p. 29; Shieh 2006) | cross-paths vanish under experimental manipulation of one domain's feedback; experimental DCT studies (Moller & Koller 2001 type) test it |
| self-concept-comparison/age-dependent comparison | not built | comparison processes develop through elementary school (Harter; Arens & Preckel 2018 discussion), so A rises with age | cross-path size increases from grade 2-3 to 5-6 (Ehm et al. 2014: contrast only at grade 3); part of the age-as-input item |
| effort-state/no rate drift | not built | the learning rate does not drift: DRIFT_SD 0 (removal test) | grey-box S3 found learner-level dynamics NOT JUSTIFIED; held-out targets in band with DRIFT_SD 0 make the drift surplus (findings.yaml F-greybox) |
| effort-state/short day state | not built | the day state carries little from one day to the next: STATE_HL_SHORT on | effort-persistence measured day-to-day carry .21 [.15, .27] against the model's .86; the flight bundle already sets it; a registration decides the simulator default (findings.yaml F-effort-persistence) |
| effort-state/state matters more on harder items | not built | Withheld until the study it comes from is published; the setting stands as set. | PISA: anxiety costs more on harder items (-0.022), self-efficacy helps more (+0.036); an additive term cannot produce a difficulty slope (findings.yaml F-pisa-affect; archived MODEL-OF-LEARNING.md P8) |
| effort-state/effort and attention as two states | not built | effort (intensity, persistence; Brehm motivational intensity) and attention (sustained focus, lapses, mind-wandering; Smallwood & Schooler) vary separately: high effort with lapses, or focus with little effort | lapses widen both RT tails (McVay & Kane 2012: TUT r .304 with the slow tail, -.260 with the fastest responses) and give errors on easy items at normal or slow speed; low effort gives rapid guesses and giving up on hard items; motive moves the lapse rate (Seli 2015; Epstein 2011, children), so the… |
| effort-state/task-level value (situated expectancy-value) | not built | value and interest vary by task within a domain (situational interest triggered by task features; situated EVT, Eccles & Wigfield 2020); the domain value is a slow summary of task-level states (F3 5.1, Fryer et al. 2021) | within a child, task interest predicts that task's quiz score (beta .078-.100) while survey domain value predicts it at about zero; 46-55% of task-rated interest and utility varies between tasks within a child, Grades 3-5 (Rutherford et al. 2023, K58); the current form attributes all within-domain… |
| effort-state/momentary state enters the slip asymptote | not built | the day state lowers the ceiling d (more slips when tired or distracted) instead of shifting ability; one of three forms the system frame listed for the momentary term (additive, scaled by demand, in the asymptote; archived SYSTEM-MODEL.md section 7) | a low day state raises errors on easy items about as much as on hard ones (a ceiling effect), where the demand-scaled rival raises them mostly on hard items and the additive form shifts every item's logit alike; fit the three forms to within-sitting accuracy by item difficulty (ASSISTments 2012-13,… |
| cognitive-load/relational complexity | not built | load set by the number of variables that must be related at once (Halford, Wilson & Phillips 1998), not by the element count | at equal element counts, tasks with more interacting relations show more errors and longer times; the count model predicts no difference |
| cognitive-load/extraneous load as task design | not built | each task presentation carries its own extraneous elements (split attention, visual search, inconsistent notation), paid by every learner, larger for novices | same components, two presentations: the difference in accuracy and time shrinks with expertise but does not vanish; split-attention and redundancy effects as design contrasts (Sweller, Ayres & Kalyuga 2011) |
| cognitive-load/context-dependent chunk retrieval | not built | a chunk is cued by surface context; transfer to a new context needs recognition (encoding specificity; inert knowledge) | high-chunk learners fail the same procedure in an unfamiliar format; recovery with a hint naming the procedure |
| cognitive-load/significance moderates whether demand is productive | not built | task demand is not experienced load: experienced load is an interaction of demand, state, how the activity is organised, context and possibly how much the result matters to the learner. Bjork's desirable difficulty is desirable because it improves later retention and transfer; that significance sep… | with demand held equal and a manipulable framing or choice randomised (never do(S) directly), the cost of high element interactivity on later retention shrinks or reverses when measured significance is high; the current form predicts the same load cost whatever the framing. Untestable on held data:… |
| response-and-within-task-learning/common learning rate | not built | every learner learns at one rate: RATE_COMMON 1 (removal of the per-learner rate RATE_B, RATE_V) | the learning-rate study read COMMON RATE ADEQUATE on ASSISTments 2012-13 and grey-box S3 found learner-level dynamics NOT JUSTIFIED; if the held-out targets stay in band with RATE_COMMON 1, the per-learner rate is surplus (findings.yaml F-learning-rate, F-greybox) |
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
| item-memory/no item memory beyond the component | not built | answers depend on the component state only; item traces add nothing (removal test) | grey-box S3 found item memory NOT JUSTIFIED (calibrated); if the held-out targets stay in band without item traces, the term is surplus (findings.yaml F-greybox) |
| item-memory/multiscale | not built | a multiscale cascade of traces (MCM; K11) | Cepeda's ridgeline: optimal gap grows with the retention interval; a single stability cannot give it (K11) |
| item-memory/v7p5 | not built | persistent recall state validated standalone (STATUS modules) | TC1, J1, J2 on the facts harness |
| lesson-attachment/curriculum-ceiling | not built | lesson gain G r max(0, 1 - theta/T), T the component's mean limit; prep dropped (K21 stage 1) | P8b r(pre, gain): FAN-ABLATION's curric arm |
| lesson-attachment/rate-only | not built | the learner rate alone carries prior-level effects | FAN-ABLATION: the rate arm moves P8b +.362 to +.140; prep and anchor hardly |
| chunking/relational-state | not built | the relation among components is a learnable state inside each hyperedge (EQUATION-AUDIT section 2, adversary and David) | transfer to novel recombinations and order changes |
| chunking/no-chunks | not built | no chunk formation | out/NOCHUNKS-R5.txt: P10, T1 events vanish; no credited harm |
| transfer-span/tap | not built | transfer-appropriate processing (K3) | transfer depends on match of processing, not a span per component |
| transfer-span/no-span | not built | no transfer barrier (no_span) | TF and TG ratios collapse (PARSIMONY: needed) |
| discrimination/spacing-only | not built | interleaving pays through spacing, not discriminative contrast (L1) | interleaving benefit grows with similarity only under discriminative contrast (K49 2.1) |
| discrimination/no-discrimination | not built | no confusion | IL3 harmed (PARSIMONY: needed) |
| misconceptions/coherent-theory | not built | a framework theory (Vosniadou; Chi's ontological categories): one latent presupposition per learner x domain sets all its intuitive answers together; inconsistency is a transitional by-product of instruction (K1) | within-framing minus cross-framing agreement about 0 (the form predicts clearly positive, KP-g); strong cross-fragment association within a domain (the form predicts about 0 given attainment); change spreads domain-wide (C1 draft S2, S3, S5) |
| misconceptions/coherent-rule | not built | for bounded procedural maths, learners hold a rule (Steinle & Stacey's L and S decimal codes; Jansen & van der Maas's balance-scale rules; Tatsuoka's signed-number rules) applied consistently across items and framings of that component; transitions are rule switches (K1 section 2.4; K43 MV6) | high association within a component across items and framings, little across components that are different rules; agrees with coherent-theory on S2 (gap about 0) and parts from it on S3 (component-local, not domain-wide) (C1 draft S2, S3) |
| misconceptions/no-misconceptions | not built | no fragments: trap errors are slips, guesses and elimination (the null) | framing difference about 0 and an intuitive share near elimination's 1/3 + 2/3 x share of limit (C1 draft S1) |
| known-state/logistic-only | not built | a logistic response with no known state | masters' errors are spread, not slips (K49) |
| known-state/bkt-slip | not built | a BKT slip fitted per skill | slip rates vary by skill |
| known-state/per-person-slip | not built | a known state whose slip differs by learner (Corbett & Anderson 1995 as recorded in SL1_err: slip varies persistently across students); specified with logit slip ~ N(logit SLIP, omega^2) independent of level, slip SD >= .02 (omega >= .43) (C1 revision, rounds 11-14) | a learner-specific slip |
| familiarity-recognition/single-process | not built | one strength signal for recall and recognition (K3), read through format-specific logistic response functions with their own slopes and thresholds (one-dimensional IRT), so logit P_MC = alpha + beta logit P_CR for every learner and time (C1 draft, out/audit/c1-drafts-2026-11-06/familiarity-recognit… | no recognition advantage beyond strength |
| familiarity-recognition/no-familiarity | not built | no recognition route | LA_diff and LB move (PARSIMONY) |
| option-elimination/misconception-only | not built | the misconception alone sets the option | none found: not separable from misconceptions (PARSIMONY) |
| option-elimination/format | not built | able learners re-solve when their answer is not offered (K51, Katz 1996) | option dispersion by attainment |
| option-elimination/ordered-partial-knowledge | not built | options ordered by level (naive -> partial -> correct; Sadler 1998, Herrmann-Abell & DeBoer 2011-16, K45 DC5, K51 verdict iii): on an item whose keyed misconception is partial-level, the bottom third's errors go mainly to an earlier, naive option (proposed in the C1 draft) | on most partial-key items the bottom third's modal wrong option is non-target; the form gives the lure the lead in every band |
| goals-behaviour/value-common-cause | not built | value drives both goals and behaviours (g2-gaming item) | goal-behaviour r vanishes given value |
| goals-behaviour/no-goals | not built | no goal effects | G3 harmed (PARSIMONY: needed) |
| goals-behaviour/goals-as-readout | not built | goals follow results (Senko & Harackiewicz 2005) and do not cause behaviour; goal-achievement r comes from failure -> goals (proposed in the C1 draft; the form contains this path, GOAL_FAIL, as well as the forward one) | only the backward lagged path (achievement -> later goal change) is non-zero |
| help-seeking-gaming/hard-item-gaming | not built | gaming concentrates on the least-known steps and the hardest problems (K59; GAME_HARD on) | r(problem's share of gamed attempts, problem accuracy) < 0; the item-blind form (GAME_HARD 0) predicts about 0 beyond composition (C1 draft S1) |
| help-seeking-gaming/content-placed-gaming | not built | which lesson, template or problem it is predicts gaming as much as or more than who the learner is (Baker 2007; G3; includes hard-item-gaming and adds content features such as item format, Vanacore 2024) | content variance share of gaming flags at least comparable to the learner share; the form puts nearly all non-residual variance in the learner (disp SD 1.2) (C1 draft S2) |
| help-seeking-gaming/boredom-onset | not built | moment to moment, boredom and low challenge precede gaming, not frustration (Baker, D'Mello et al. 2010) | within learner, onset rises after a run of 3 correct on easy items and not with yesterday's failure; the form predicts the reverse (C1 draft S3) |
| help-seeking-gaming/competence-threat-avoidance | not built | at equal knowledge and item, low self-efficacy or high perceived threat lowers help requests (Ryan & Shin 2011; Ryan & Pintrich 1997; K17). Restates help-avoidance, whose performance-avoidance term is already in the form (HELP_PAV) | a positive partial correlation of self-efficacy (or a negative one of perceived threat) with adaptive help seeking holding prior attainment; the form predicts about 0 (C1 draft S5) |
| help-seeking-gaming/error-triggered-help | not built | an error is the need signal; help on the next attempt rises after an error at equal predicted success (Nelson-Le Gall 1985; Wood & Wood 1999) | within learner x skill, OR(any hint on the next problem \| previous wrong vs right) clearly above 1 at matched predicted success (C1 draft S4) |
| attribution-persistence/content-driven quitting | not built | learners quit because of the content in front of them, not mainly their attributions | multi-outcome: problem templates carry 23% of session ends and 36% of assignment exits; the quit rate should vary by template far more than the attribution term allows (findings.yaml F-multi-outcome) |
| attribution-persistence/mindset-mediator | not built | mindset acts through attributions (K4). This restates the in-world form (mindset enters world.py only through attribute()); the rival signed against is mindset-direct (C1 draft, out/audit/c1-drafts-2026-11-06/attribution-persistence.md) | AT4 vanishes given attributions |
| attribution-persistence/mindset-direct | not built | mindset acts on goals, effort beliefs and strategy directly, in success as in failure (Burnette et al. 2013), or on nothing (Li & Bates 2019); not through attributions for failure (proposed in the C1 draft) | a mindset effect that does not depend on how much failure a learner meets |
| attribution-persistence/post-error-adjustment | not built | after an error children slow and the next answer is, at matched difficulty, more accurate (K50 RS1, RS2): errors bring control, not helplessness (proposed in the C1 draft) | post-error minus post-correct accuracy >= 0 at matched difficulty |
| attribution-persistence/error-run-quitting | not built | quitting set by error runs, not attributions (K50) | quitting by error run without attribution terms |
| belonging-identity/standing-only | not built | belonging is standing in class | B1 given standing |
| belonging-identity/no-belonging | not built | no belonging effects | B1, G4 move (PARSIMONY) |
| belonging-identity/additive | not built | appraisal and affordance add rather than multiply (named in the sources; proposed in the C1 draft) | an appraisal intervention moves belonging equally at low- and high-affordance sites |
| belonging-identity/ae-goal-at-source-size | switch built | (row 222): agentic engagement's goal link is real but small; the base slope 0.5 gives r(engagement, mastery) about .66 against the sources' .28 | r(engagement, mastery goal) about .28 rather than .66 (statistic r_ae_map); teacher support earned through engagement depends less on goals |
| belonging-identity/ae-goal-general | switch built | the goal link is not mastery-specific; performance-approach relates about as strongly | r(engagement, performance-approach) near its r with mastery (statistic r_ae_pap) |
| belonging-identity/ae-interest | switch built | interest or autonomous motivation drives agentic engagement, and measured mastery goals are partly interest (Hulleman et al. 2010, r .44, p. 438 Table 13) | r(engagement, value) rises toward .44 (statistic r_ae_val), and the goal correlation partly reflects value |
| belonging-identity/ae-efficacy | switch built | need satisfaction and academic efficacy drive agentic engagement (Reeve's agentic motivation) | r(engagement, self-concept) rises (statistic r_ae_beta) |
| belonging-identity/ae-autonomy-support | switch built | teacher autonomy support raises later agentic engagement directly (a weak path) | a lagged support -> engagement path beside engagement -> support (A1_partial); statistic r_ae_tsup rises |
| peer-help-networks/teacher-only | not built | help comes from the teacher | network density and reciprocity (M4) |
| peer-help-networks/nominations | not built | ties are nominations, not help events (M4N) | reciprocity of nominations |
| peer-help-networks/explain-goal-gate | switch built | (row 222): the current form, kept as a named rival: an automated friend explains only if her mastery goal > 0, at scale EXPLAIN_GOAL_SCALE x GOAL_SCALE_GB (1 at the base; below 1 mixed with the constant rate) | explaining concentrated on mastery-oriented helpers (statistic gap_map, 1 at the base) |
| peer-help-networks/explain-competence-rate | switch built | competence (the automated skill) sets the rate of explaining; performance-approach lowers it; mastery adds nothing (the briefing's recommendation) | the share of friends who explain unchanged; mastery-oriented helpers lose their explaining advantage (gap_map about 0); performance-approach helpers explain less (r_expl_pap negative) |
| peer-help-networks/who-knows | not built | some help goes to competent non-friends (K17 proposed mechanism 2; Kilday & Ryan 2022; Araya & Gormaz 2021; proposed in the C1 draft) | a share a in [.08, .15] of help arcs between non-friends |
| discussion-persuasion/confidence-only | not built | the more confident partner wins; reasons carry no weight (ARG = 0) (K6; v5c) | on disagreement trials OR(keep own answer \| own answer correct, both confidences controlled) = 1; the form predicts OR > 1, larger in more knowledgeable pairs (C1 draft 3.1) |
| discussion-persuasion/truth-wins | not built | demonstrability: whoever holds the right answer wins (Laughlin & Ellis 1986) | higher partners do not decline after a no-feedback discussion and discussion helps on consensually wrong items too; the form predicts regression on trap items with a coherent wrong rule (C1 draft 3.2, 3.3) |
| parental-help/selection | not built | parents help more when and because the child struggles; the negative frequency-achievement correlation is reverse causation (Barger et al. 2019, the authors' reading; Hill & Tyson 2009; Moroni et al. 2015; Silinskas et al. 2013, not read) | a negative lagged path prior achievement -> later help frequency, help at t1 controlled; the form predicts exactly 0 for the help rate (type and presence fixed at entry) and >= 0 for a count (C1 draft 3a). The cross-sectional r(help, achievement) < 0 is predicted by the form too (intrusive help fix… |
| parental-help/frequency-harm | not built | help harms in proportion to its amount, whatever its kind (dependence, less own retrieval) (Moroni et al. 2015; Patall et al. 2008 against) | a negative frequency coefficient with help quality and prior achievement held; the form predicts about 0, all harm running through the intrusive type (C1 draft 3c) |
| parental-help/no-parents | not built | no parental help (the null) | a parent-training trial raising supportive help has d about 0 on maths achievement; the form predicts d > 0 (C1 draft 3b) |
| task-class-rich-tasks/exposure | not built | learner-specific exposure to task classes (STATUS: the faithful redesign) | r(the learner's own task-class exposure, that learner's person x task residual on a rated rich task of the class) > 0 (C1 draft 4b; replaces "P5 person x task by exposure") |
| task-class-rich-tasks/no-task-class | not built | no task-class term | sigma^2(person x class) about 0 beyond person x setting (C1 draft 4c; replaces "P5_rich_pt moves") |
| task-class-rich-tasks/occasion-instability | not built | much of what a one-occasion G study calls p x t is p x t x occasion (Shavelson et al. 1993; Shavelson, Ruiz-Primo & Wiley 1999; Cronbach et al. 1997; proposed in the C1 draft). ABSORBED INTO THE FORM 20 Nov (row 263): the form now carries the term; on the head the ratio reads .472 (seeds 0-2, days… | sigma^2(p x t) / sigma^2(p x t x o, e) well below 1 (Shavelson et al. 1993 .51, CSE TR 361 Table 3, p. 12: pt .63 against pto 1.16 + prto,e .08; row 258 read) |
| summer-break/summer-use | not built | out-of-school maths use by home (out/audit/summer-use.md) | spread of summer change and its SES link (K15) |
| age-development/grade-not-puberty | not built | grade and school change, not puberty (K5) | K-8 schools vs middle-school transition |
| age-development/no-age-input | not built | no age dependence beyond capacity | age slopes of value and self-concept (TIMSS) |
| carry-over/readiness-from-knowledge | not built | a lesson's gain scales with the anchor strength of what is already known, against a fixed reference (screen candidate A2; A, against the cohort's own mean, could not carry a cohort's shared deficit) | persistence of a grade-3 gap on the grade-4 test inside .20-.60; failed the screen (.08-.19) |
| carry-over/ceiling-history | not built | a slow history of conditions raises or lowers the intrinsic ceiling (screen candidate B) | the same persistence band; failed the screen (new content starts near zero, where the ceiling barely binds) |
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
