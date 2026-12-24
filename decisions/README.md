# Decision log

One file per decision, `D<nnnn>-<short-name>.md`, numbered in the order recorded. Each says what was set, why, on
what evidence (sources by author, year and locator), and who decided. Code and configuration cite these ids
(`D0003`), never anything outside this repository.

A decision is changed by a new record that names the one it replaces; an old record is not edited except to add a
line saying which record replaces it.

| id | decision |
|---|---|
| [D0001](D0001-decision-log.md) | How this log works |
| [D0002](D0002-release-base.md) | The release base: the settings every study reads its comparisons on |
| [D0003](D0003-rival-forms.md) | Where a mechanism has rival forms, the most probable is the default and the rest are disclosed |
| [D0004](D0004-unpublished-settings.md) | Settings from studies not yet published: a switch, with the reason added at publication |
| [D0005](D0005-component-memory.md) | Component memory: storage and retrieval strength (G9 family) |
| [D0006](D0006-storage-rates.md) | Storage rates of the component memory, calibrated (G9_R102, G9_R102_AS, G9_T1) |
| [D0007](D0007-occasion-state.md) | A test sitting's occasion state (OCC_SD) |
| [D0008](D0008-fact-memory.md) | Fact memory: first study, failure with the answer shown, learner term (FACT_FIX family) |
| [D0009](D0009-quitting-curve.md) | The quitting curve (QUIT_CURVE) |
| [D0010](D0010-pretesting.md) | Pretesting: a failed attempt potentiates the next study, scaled for age (R56_POT) |
| [D0011](D0011-worked-example-load.md) | Worked-example load counts only the steps a learner can execute (R188 family) |
| [D0012](D0012-clock-and-sleep.md) | A clock within the day, and the sleep form of item memory (WD_CLOCK, R401 family) |
| [D0013](D0013-unpublished-results-while-private.md) | Results of unpublished studies may sit here while the repository is private |
| [D0014](D0014-design-evaluator.md) | The design evaluator moves with V1 |
| [D0015](D0015-paths-and-earlier-history.md) | Paths outside the model folder come from one module; references to the earlier history are named |
| [D0016](D0016-e3-forgetting.md) | E3's forgetting term: ACT-R's law, chosen by rival comparison |
| [D0017](D0017-halving-switch.md) | A separate switch for the halving of an assisted attempt's gain (R188_NOHALF) |
| [D0018](D0018-new-shortcut-time-cost.md) | A switch where a newly found shortcut costs time, not accuracy (R407_NEW; off) |
| [D0019](D0019-provisional-rungs.md) | A rung judged against an unsettled target row is provisional (the mechanism registry's rule) |
| [D0020](D0020-scripts-that-use-e3.md) | The scripts that use E3: what runs here and what stops |
| [D0021](D0021-same-day-switch.md) | A switch for item memory's same-day rule, in FSRS-6's form (R401_SD; off) |
| [D0022](D0022-summer-sittings-occasions.md) | The two summer sittings are two occasions (a fix to the summer-loss readout) |
| [D0023](D0023-fast-targets-near-miss.md) | The fast tier's TARGETS check reads each miss against seed noise: more than 2 seed SDs fails, within 2 is a near miss confirmed at full size before adoption |
| [D0024](D0024-same-day-switch-graded-stamp.md) | The same-day switch reads the last graded review (R401_SD 3; off), and the fast tier guards the two plumbing checks P9_testing and P6_support |
| [D0025](D0025-same-day-rule-adopted.md) | The same-day rule joins the release base (R401_SD 3) |
| [D0026](D0026-world-defaults-are-release-base.md) | World.py's defaults are the release base (row 404) |
| [D0027](D0027-r5-in-release-base.md) | The motivation stack R5 joins the release base |
| [D0028](D0028-contributor-kit.md) | The contributor kit: no approval to start, a plan committed before its results, band edits labelled, checks named by role |
| [D0029](D0029-final-calibration-settled-changes.md) | The final calibration pass adopts its settled changes into the release base (R401_SDF 2, SKIP_PAV .53, Q_RUN .74, the skip form at SKIP_K 2 with SKIP_BASE -5.36, EFF_HALF .44414) |
| [D0030](D0030-p8-reliability-matched.md) | P8_pre_post is read on the reliability-matched form (HARNESS_P8REL 1, P8_pre_post_dis against [[sealed], [sealed]]) |
| [D0031](D0031-heldout-additions.md) | Held-out additions: a time-sampled gaming statistic (G2_heavy_ts), PS1_spin read alone and held out, TK_trap's source read in full |
| [D0032](D0032-d0030-diagnosis-corrected.md) | D0030's diagnosis is corrected: P8's drop is partly rank instability (about 40-45%), not reliability alone; D0030's decision stands |
| [D0033](D0033-v1-registry-fixes.md) | The V1 registries made whole: pinned-file fixes, the wiki-reference field on every sourced entry, four clauses graded blind (none now an acceptance test) |
| [D0034](D0034-cross-family-grades-on-full-text.md) | Two cross-family grades of D0033 re-read on the full text (the grading tool's trim fixed); the same grades |
| [D0035](D0035-name-learnersim.md) | The project is named LearnerSim; the repository keeps its name |
| [D0036](D0036-carry-over-switch.md) | A switch for carry-over of past learning conditions (COND_LEVEL, CARRY_KAPPA, CARRY_TAU; off) |
| [D0037](D0037-attendance-switch.md) | A switch for missed school days (ABSENT_DAYS; off) |
| [D0038](D0038-harness-1101-1104-default.md) | The reviewed harnesses HARNESS_1101 (C4S, LA, EE1) and HARNESS_1104 (LC, Z1) are the default |
| [D0039](D0039-nwi-pooled-n1-rounding.md) | NWi_wicked_pooled beside NWi_wicked; practice_game rounds half up |
| [D0040](D0040-band-review-label-by-author.md) | The pull request's author adds the band-review label once a band review is linked |
| [D0041](D0041-angle-excess-paired-keys.md) | Well-defined keys beside BF2_ratio, DC3_far_ratio, P7_item_ratio and LD_high (angles, a linear excess, a paired design) |
| [D0042](D0042-statistic-fix-keys.md) | Corrected and new statistic keys beside fourteen statistics that do not compute what their source measured (five behind switches, off; the rest report-only) |
| [D0043](D0043-help-engagement-readouts.md) | Report-only readouts for six rival families (help route, explanation, weekly engagement, value's lag, stopping after an error, perceived support) and a draw-free `ask` log column |
| [D0044](D0044-on-age-bands-existing-rows.md) | On-age bands for 39 existing target rows from a band review written from the sources (M3_right_hub a magnitude band; C4S from Eedi aggregates); grades stay as reconciled; ten sealed rows and P6_support held back |
| [D0045](D0045-further-bands-new-targets-roles.md) | Further bands from in-context sources (KPa_diff, PS2 from ASSISTments 2015 aggregates, M1_switch_rw, M3_pairs), new targets G2_share_time, SM_slope, M1_prevail_ratio and draft persistence_1y, roles recorded; three sealed rows, P6_support and the near misses held back |
| [D0046](D0046-bands-restricted-to-context.md) | Bands restricted to the simulator's context, union across contexts the rival: RE1, RE2, V8E_ach_to_value, V8E_stab_value, V8E_r_effort_pre, BF2_ratio; TG_ratio report-only |
| [D0047](D0047-held-out-statistics-out-of-fast-tier.md) | Held-out statistics out of the fast tier: the reference, seed SDs and fast targets hold none; a fitting plant; a CI check against new held-out values |
| [D0048](D0048-kpbt-weak-n-held-out.md) | KPbT_weak_n, a restatement of the held-out KPb_weak_n, joins the held-out set and leaves the fast tier |
| [D0049](D0049-quit-log-column.md) | A draw-free log column `quit` under the switch `QUIT_LOG` (off by default) that tells a sitting's quit from its forced end (the school-day budget) |
| [D0050](D0050-m3-qw-readout.md) | M3_qw: report-only keys beside M3_pairs reading q_w (mixed pairs settling on the wrong answer), p and c from the pairs' answers, no draw |
| [D0051](D0051-dc4-pair-readings.md) | DC4 once per reading of the pair map (verbal-history near, far or in neither): report-only keys beside DC4_near_minus_far, no draw |
| [D0052](D0052-m1-prevail-bounded.md) | M1_prevail_ratio without its pole: report-only M1_prevail_share (registered form) and M1_prevail_logratio (rival), no draw |
| [D0053](D0053-v8-lag-angle.md) | V8_lag_Q as an angle: report-only V8_lag_Q_angle = atan2(r1, r0) with r1 and r0 kept, beside V8_lag_Q, no draw |
| [D0054](D0054-n1-low-mean.md) | N1_low_mean: report-only mean of the low-C game shares over 27 games on their own streams, beside N1_low |
| [D0055](D0055-ps-rel.md) | PS_rel: report-only error-run quitting at the model-relative cut, mathematics only, forced ends out (QUIT_LOG 1), literal and all-domain readings beside |
| [D0056](D0056-design-contrast-wave.md) | Design contrasts at a run's own constants: the evaluator's paired-arm designs run beside a search unit, report-only, the interleaving contrast refused |
| [D0057](D0057-practice-item-targeting.md) | Targeted practice items (PRAC_SEL) and composite readiness (COMP_READY): switches, off |
| [D0058](D0058-proxy-block.md) | The `proxy:` block in the target registry, every field required; KPb_strong (read as KPbT_strong) the first proxy, its production checked against the code |
| [D0059](D0059-w5-blind-bands.md) | Wave-5 band records for M3_qw, the DC4 pair readings, V8_lag_Q_angle, N1_low_mean, the PS_rel rows and KPbT_strong (proxy), set by an unexposed reader; no registry edit |
| [D0060](D0060-g9-labile-decays-once.md) | G9's labile part decays once: the component decay also shrinks the stored labile gain (G9_GFIX), a defect fix, off |
| [D0061](D0061-fast-tier-on-shipped-base.md) | The fast tier reads the shipped base (R5 on): reference and seed SDs remade, P6_support's reviewed band applied, C4S_gap and C4S_bottom confirmed out (printed, not gated, bands kept) |
| [D0062](D0062-g9-m1-form.md) | G9 form 5, M1 multiplicative stability: the review-gap effect on G9_GFIX, S1 fitted to P13; off |
| [D0063](D0063-release-base-1-1-0.md) | The 1.1.0 release base: IL_D1 and IL_D2 (interleaving), G9_GFIX and G9 5 (M1) on by default, confirmed together on fresh seeds; fast-tier reference remade |
| [D0064](D0064-practice-observation-fit.md) | Practice accuracy: observation intercept (ATT_ETA0), C4S on its source's instrument (C4S_DIAG, C4_ETA0) and the help-ask shift (ASK_DT), fitted jointly with G_LESSON, G_PRACTICE and S1; confirmed on fresh seeds; adopted as the 1.1.0 default, fast-tier reference remade |
| [D0065](D0065-r422-diagnostics.md) | Report-only diagnostics for #422: belonging year to year (`bel_next_ach_beta`, `bel_resid_stability_1y`) and effort within a sitting (`sitting_rapid_acc_coupling`, NT10 with an NT30 variant and positivity counts) |
| [D0066](D0066-w5-statistic-precision.md) | N1_low_takeovers (the low-C games as a count) and a 4,500-learner sub-run for BF1_context; LD_high_paired and G1R_pap stay report-only; P7_item_excess band width requested; reference gains one key |
| [D0067](D0067-prediction-interval-bands.md) | Prediction intervals for fourteen rows (BF1_context, the G1 rows, LD, RE1, RE2, PH, P2_achievement, V8E_r_effort_pre): re-centred on their sources, LD_high report-only, PH from sign to scalar bands; direction clauses whose band admits zero become fit bands; fast-tier reference remade (two verdicts) |
| [D0068](D0068-held-out-bands-private.md) | Held-out bands, target values and registry records read from a private file (`LEARNERSIM_SEALED_BANDS`); without it a held-out check reads `sealed`; outputs masked; the bands' public period (29 Nov to 6 Dec 2026) disclosed |
| [D0069](D0069-held-out-z-private-il1-calibration.md) | Held-out statistics' ablation z read from the private file (`result-fixed.json` z map, `NOCHUNKS-R5.txt`); seven isolation blocks `SEALED` without it, `block_without_held_out` checked; IL1_d1 unsealed as a calibration target |
| [D0071](D0071-score-source-faithful-statistics.md) | Score the source-faithful statistics (the maintainer's option A): M4_isolates restated as M4N_isolates on its band, the M4 verdict reads it, confirmed out in the fast tier; the C4, KP-b and HARNESS_1101/1104 parts were already in effect |
| [D0072](D0072-gap-and-day-carry-rows.md) | Three fitting rows from one spent learner half of KDD Cup Bridge to Algebra 2008-09: MF_longgap_drop, MF_longgap_vs_short (maths attempts, gaps of 60+ and 1-6 calendar days) and ES_day_carry_r (item-centred day accuracy carried to the next practice day, net of a permutation baseline); role tuned, bands by the PS2 rule, age OFF; development targets, never confirmatory |
| [D0073](D0073-t2b-third-source.md) | T2b_item_value_lrr gains a third source, one spent learner half of KDD Cup Bridge to Algebra 2008-09 (+.2289 [+.2073, +.2506]), development evidence only; inside the hull of the first two, so the band [.087, .323] does not move |
| [D0074](D0074-version-1-1-0.md) | Version 1.1.0: the simulator commit, the 1.1.0 release base's digest (`c6e49e9e1f3fa037`), the reference and target-registry hashes, how the monthly-validation rule was met, and the base's three known limitations (long-gap forgetting, B2 and B8, the one-day-to-two-week fall), stated rather than repaired; `G9_CONS` and E3-A12+RE off by default |
| [D0075](D0075-lapse-rlc-default-claim-reader.md) | LAPSE-RLC is the default claim reader: a mastery claim is an unannounced claim by default; E3's claim stays available as an announced claim (a minor change, 1.2.0) |
| [D0077](D0077-e3-pool-k16p-defaults.md) | E3's calibration defaults: empirical-Bayes item pooling (`item_pool ("eb", 1)`) and K16's loadings at TAU .15 with b refitted on the pooled items; the earlier calibration kept as `E3_EARLIER`, which every stored result passes (a minor change, in a release) |
| [D0078](D0078-e3-k16-default-off.md) | E3's K16 loading fit is off by default again (replaces D0077's K16 default; D0077's item pooling stands); D0077's calibration stays reachable as `E3_POOL_K16P` (a minor change, in a release) |
| [D0079](D0079-evaluator-dayend.md) | A delayed check ends the day of the last practice (`world.end_of_day`, run by `evaluate.run_arm` and `patterns.il_interleaving` before `decay_to`): a code fix that moves five IL readings of the release base, no band (1.2.0) |
| [D0080](D0080-e3-nest-default.md) | E3's nested learner level (NEST) is on by default, its variances chosen per corpus by `select_nest` on selection learners (else `NEST_DEFAULT`), and claims add its shared level by default (`claim_level`, `CLAIM_LEVEL` "shared"); the earlier behaviour stays reachable byte for byte (`nest=None`, `E3_BEFORE_NEST`, `NEST_OFF`, `rule="component"`) (a minor change, in the release after 1.2.0) |
| [D0081](D0081-e3-claim-read-decays.md) | E3's claim read (`sites_at`) decays each component's evidence to the claim time by default (`CLAIM_READ` "decayed"), whatever the filter did between answers; the earlier read stays reachable byte for byte (`read="filter"`, `CLAIM_READ_EARLIER`) (a minor change, in the release after 1.2.0, with D0080) |
| [D0082](D0082-r401sdf-3-shown-floor.md) | The same-day failure rule's third form (`R401_SDF` 3): a same-day failure with the answer shown takes FSRS-6's Again rule floored at the failure without it, closing the evaluator hole `feedback-same-day-reversal`; no full-world statistic moves, the base digest does (a release-base change, in the release after 1.2.0) |
| [D0083](D0083-covar-term-default.md) | The COVAR-neighbourhood term is on by default in the cold-unit combiner (`COVAR_TERM` True, the default argument of `covar_design`); no `run_filter` forecast or claim moves; the earlier default stays reachable byte for byte (`COVAR_TERM_EARLIER`) (a minor change, in the release after 1.2.0, with D0080 and D0081) |
| [D0084](D0084-within-day-form-term.md) | The cold-unit combiner reads form within a day by default (`FORM_TERM` True: how the learner has just been doing, 0 on a day's first answer) and the COVAR-neighbourhood term is off again (`COVAR_TERM` False), since it could not be read on one of two corpora beside form; replaces D0083's default, which stays reachable byte for byte (`COMBINER_D0083`); no `run_filter` forecast or claim moves (a minor change, in the release after 1.2.0) |
| [D0085](D0085-six-base-values.md) | Six default values move to the nearest edge of their sources' ranges (`GAMMA_R` .7, `G_STAB` 9, `PROF0` .8, `TAKEOVER` .08, `SOC_SD` .5, `STATE_SD` .3) and join the release base; `ZETA`'s search range becomes .2 to 1.7 from a source (a release-base change, in the release after 1.2.0) |
| [D0086](D0086-kpc-second-ord.md) | `KPc_ratio` restated as `KPc_second_ord`: the second eigenvalue over the first, among learners with ordinary teaching, against the same band inverted; the earlier form is still computed (a target change, in the release after 1.2.0) |
| [D0087](D0087-familiarity-half-life-1.md) | Familiarity fades at the same speed as recall (`FAM_HALF_X` 3 to 1), the maintainer's decision, replacing two earlier ones to keep 3: the 3 had no source, and the source cited supports comparable forgetting up to about a week; the scored results do not tell the two apart; 3 stays as a labelled rival (a release-base change, in a release after 1.2.0) |
| [D0088](D0088-keep-right-readout.md) | A new report-only reading, `M3_keep_right`: how much being right helps a learner keep their answer when a pair disagrees, in the source's own mixed model; band 1.50 [.67, 2.33] in its review, age match OFF; no default, target or existing output moves (a patch, in a release after 1.2.0) |
| [D0089](D0089-short-lived-split-rivals.md) | Two rival rules for how a slow loss is split between the short-lived and the lasting part (`G9_GFIX` 2 and 3), both off: under the default the lasting part can rise while a learner is idle; the rivals stop or nearly stop it but come no nearer the published retention ranges, so `G9_GFIX` 1 stays (a patch, in a release after 1.2.0) |
| [D0090](D0090-e3-fading-read-and-level.md) | E3's default: the fading read when `calibrate` is given selection learners (`fade_select`; evidence fades before each forecast, the gap term, a rate chosen from `FADE_RATES`), the lazy read as before without them, and the nested learner level off (`E3_NEST` None; replaces D0080's default, which stays reachable byte for byte as `nest="on"`) (a minor change, in the release after 1.2.0) |
| [D0092](D0092-repeats-of-held-out-tests-not-scored.md) | Four tuned targets that repeat a held-out test (`G1R_map`, `H1_bottom`, `H1_top`, `P1_gain`) keep their role and are marked: not scored, and may not choose, size or refuse anything; three leave the fast tier; 1.2.0's count of tuned findings inside their bands, 26 of 32, is 23 of 29 without them |
| [D0094](D0094-week-kept-readout.md) | Two new report-only readings, `KW_change` and `KW_change_same`: what is left of a new skill weeks after practice, on new questions, for learners tested once and for the same learners tested twice; bands -1.00 [-2.44, .43] and .11 [-.79, 1.00] in their review; no registry entry |
