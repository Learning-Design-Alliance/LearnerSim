# Mechanism dossier: which simulator mechanisms are nearest a defensible single-mechanism claim (11 Nov 2026)

Written for David ("say something researched about individual mechanisms, not the whole model"). Read-only audit: no model was run, and nothing under the programme's private research folder was opened. Every fact cites a committed file and key. Paths are relative to `model/` unless they start with `data/`.

## 0. How this was built, and its limits

- **Mechanisms**: the 29 records of `mechanisms.yaml` (`mechanisms[].id`, `status`, `claim`, `certainty`, `rivals`, `tests_run`). Statuses: 9 proposed, 1 screened, 19 adopted (none registered or rejected).
- **Ablation to mechanism**: `certainty.inputs.ablations` of each record (the map `mechanisms_registry.py` uses), with `no_coupling` replaced by discrimination v2's two tested switches `no_growth_coupling` and `no_anchor_encoding` (discrimination_v2.py `arms()`; consolidate.ABLATIONS keeps `no_coupling` at C_COUPLING .05). The overrides are consolidate.ABLATIONS'.
- **Moves**: out/discrimination-v2/result.json (`moved`, `z`, `held_out`): 20 ablations, ablation seeds 0-4 paired with the base, base SD over seeds 0-9, moved = |z| >= 3, sign kept (ablation minus base). The planted-shift floor passes on all 44 held-out keys; a 4-SD shift is detected at 80% in both signs, 0 false positives at 0 (`floor_summary`). So a move between 3 and 4 SD is borderline, and a *non*-move under 4 SD is not proof of no effect: "alone" means no other arm reached |z| 3, not that no other arm has an effect.
- **Target fields** from targets.yaml via target_registry.py: `role`; `age_status` (live) and `age_match_staged.age_status_when_adopted` (staged); staged `age_match_staged.grades_reconciled` (dir, size) or, where absent, the live in-force clauses (grade/role); `construct_uncertainty.level`; `discriminating_staged.value`; **test-capable** = `target_registry.test_capable` applied to the single key (no construct uncertainty, and every staged reconciled dir/size clause firm or soft, else every live band clause acceptance or fit-band). Fitted constants per tuned row from `target_registry.tuned_by` (targets.yaml `fitted_by`); mechanism constants from `certainty.support.constant_names`.
- **Not used**: no held-out model value, no band comparison and no pass/miss record is used. Disclosure: while listing the fields of the spacing record, this audit printed its `certainty.performance` (which names passing and missing targets) once; out/ledger/model-map.json was not read. Nothing below depends on that print, but the author is not blind to spacing's pass/miss status. z is an ablation shift in base-SD units; it says what an arm changes, not whether the model fits. Where a cited file quotes model values (e.g. out/audit/c2-ablations.txt) only its verdicts are used.
- **On-age** means ages 8-11 (out/audit/age-match-rule-2026-11-09.md); "on-age (live or staged)" counts a staged ON that a registration has not adopted yet.
- **Data feasibility: the data-expert agent was not consulted.** This session had no tool to launch a sub-agent, so the one data-expert request the brief asked for could not be made. The per-mechanism "On-age data we hold" lines are this audit's own reading of data/ATLAS.md (sections 1, 3 C1-C29, 4, 5) and data/data-sources.json ids, **provisional until the data-expert answers**. The question to send it is in section 4.

## 1. Ranked table: distance to a defensible single-mechanism claim

A defensible single-mechanism claim needs, in order: an ablation that switches the mechanism off and nothing else; a held-out target that only that ablation moves (a fingerprint); the target on-age and test-capable (firm or soft grades, no construct uncertainty); a credible rival implemented, refitted and separated on that target (out/audit/core-candidates-2026-11-10.md, revisions: moving under an ablation is sensitivity, not separation). **No mechanism has the last step.** Rank follows how many steps are in place, then the firmness of what is.

| rank | mechanism | status | ablation | fingerprint (held-out, alone) | test-capable + on-age fingerprint | what is missing first |
|---|---|---|---|---|---|---|
| 1 | attribution-persistence | adopted | no_attribution | AT3_beta, AT3_quit, AT4_r, Z3_increase | AT4_r | implement the decided reverse-causation rival; narrower switch than the bundle |
| 2 | spacing | adopted | space_v7f, space_off | P8_pre_post | P8_pre_post | refitted v7f rival; exclusivity borderline (two near misses at [sealed]) |
| 3 | belonging-identity | adopted | no_belonging | B1_test | - | adopt staged age; firmer size (hazy) or direction-only; a rival |
| 4 | discrimination | adopted | no_discrimination | IL1_d1 | - | firmer grades (both hazy); borderline z; a rival |
| 5 | effort-state | proposed | no_state, no_rapid | P7_level_ratio | - | target is descriptive and hazy; mechanism proposed; rivals |
| 6 | goals-behaviour | adopted | no_goals | G4_map, G4_wa | - | firmer sizes; separate from help-seeking (shared arm); a rival |
| 7 | transfer-span | adopted | no_span | TF_ratio | - | an on-age source; grades |
| 8 | misconceptions | adopted | no_misconceptions, no_teacher_refute | D1_trap, TK_trap | - | human reference for D1 coding, or an on-age corpus |
| 9 | peer-help-networks | adopted | no_peers | M4_density | - | an on-age source (gap); a target only it moves on-age |
| 10 | help-seeking-gaming | adopted | no_goals (shared) | G4_map, G4_wa | - | its own ablation |
| 11 | familiarity-recognition | adopted | no_familiarity | - | - | a target only it moves |
| 12 | memory-forgetting | proposed | no_forgetting | - | - | a target separating it from spacing; rival switches |
| 13 | coupling | proposed | no_growth_coupling, no_anchor_encoding | - | - | a separating statistic with refitted rivals; trial data at 8-11 |
| 14 | option-elimination | adopted | no_elimination | - | - | a target only it moves (TIMSS G4 option dispersion) |
| 15 | parental-help | adopted | no_parents | - | - | a separating, on-age target |
| 16 | known-state | adopted | no_known | - | - | any held-out target |
| 17 | task-class-rich-tasks | adopted | no_task_class | - | - | evidence it does anything |
| 18 | value-achievement | screened | **none** | - | - | an ablation; a held-out row |
| 19 | observation-measurement | proposed | **none** | - | - | an ablation; TIMSS G4 item-response study |
| 20 | self-concept-comparison | proposed | **none** | - | - | an ablation; a held-out row (TIMSS G4 I/E) |
| 21 | state-estimation | proposed | **none** | - | - | recovery (W1, W2) first |
| 22 | lesson-attachment | adopted | **none** | - | - | an ablation; a held-out r(pre, gain) row |
| 23 | chunking | adopted | trace only | - | - | the arm in the set; dense per-KC data |
| 24 | response-and-within-task-learning | proposed | **none** | - | - | an ablation; rivals; xes3g5m study |
| 25 | summer-break | adopted | **none** | - | - | a switch; an on-age summer source |
| 26 | item-memory | adopted | **none** | - | - | an ablation; data (none open) |
| 27 | cognitive-load | proposed | **none** | - | - | an ablation; a human-coded reference |
| 28 | discussion-persuasion | adopted | **none** | - | - | an ablation; school-age data |
| 29 | age-development | proposed | **none** | - | - | everything; run at the sources' ages first |

Tiers: **1-2** have an on-age, test-capable fingerprint and lack only the rival step (plus a cleaner switch for 1 and a firmer exclusivity for 2). **3-6** have an on-age fingerprint (staged) that is not test-capable (hazy grades or a descriptive target). **7-10** have a fingerprint that is off-age, construct-uncertain, or shared through one arm. **11-15** move held-out targets but none alone. **16-17** have an ablation that moves no held-out target. **18-29** have no ablation in the discrimination set at all.

**Mechanisms with no ablation** (consolidate.ABLATIONS / discrimination v2): self-concept-comparison, cognitive-load, response-and-within-task-learning, observation-measurement, state-estimation, value-achievement, item-memory, lesson-attachment, chunking (only the trace out/NOCHUNKS-R5.txt), discussion-persuasion, summer-break, age-development (12). help-seeking-gaming has no ablation of its own (it shares `no_goals` with goals-behaviour). Two arms move no held-out key: `no_known` (known-state) and `no_task_class` (task-class-rich-tasks, moves nothing at all); `no_rapid` (effort-state's second arm) and `no_anchor_encoding` (coupling's second switch) move none either (result.json `moved`).

**Arms that are not clean single-mechanism switches**: `no_attribution` removes seven constants (help, effort, external value, quitting) at once; `no_belonging` also zeroes IDC, an effort-state constant; `no_goals` is the only arm for two mechanisms; the spacing arms replace (`space_v7f`) or freeze (`space_off`) a rule that interacts with forgetting (consolidate.ABLATIONS; mechanisms.yaml `certainty.support.constant_names`).

## 2. Separation matrix summary

A pair is separated by a held-out key when one mechanism's arms move it and the other's do not, or both move it with opposite signs (result.json `moved`, `z`). 17 mechanisms have arms; the 12 without an arm are unseparated from every other by construction.

- **On all 44 held-out keys**, only two pairs are wholly unseparated: **goals-behaviour / help-seeking-gaming** (one arm, identical rows: G4_map, G4_skip, G4_wa) and **known-state / task-class-rich-tasks** (neither moves a held-out key). Ten more pairs are separated by a single key, each off-age or hazy (effort-state, transfer-span, discrimination, option-elimination and parental-help against known-state and task-class, by P7_level_ratio, TF_ratio, IL1_d1, KPa_intuitive and H1_top_1101b).
- **On the 13 test-capable held-out keys**, only five mechanisms move anything (memory-forgetting, spacing, familiarity-recognition, attribution-persistence, peer-help-networks); the other 12 armed mechanisms are pairwise unseparated (66 pairs).
- **On test-capable *and* on-age keys** (AT4_r, P8_pre_post; plus AT1_d, P1_gain_1101b, P1_share_1101b once staged, which no arm moves), only attribution-persistence (AT4_r) and spacing (P8_pre_post) can be told from anything. Every other pair of armed mechanisms is unseparated there.

Worst unseparated (most shared held-out keys, fewest separators):

| pair | held-out keys both move | separated by | test-capable separators |
|---|---|---|---|
| goals-behaviour / help-seeking-gaming | G4_map, G4_skip, G4_wa (all) | nothing: same arm | none |
| memory-forgetting / spacing | 8 (D1_interactivity, G4_skip, H1_top_1101b, KPg_gap, LA_diff, LF_rt, NWa_r, P4_expert) | H1_bottom_1101b, KPa_intuitive, P8_pre_post | P8_pre_post only (spacing alone; exclusivity borderline) |
| coupling (growth) / memory-forgetting | 5 (every coupling key) | G4_skip, H1_top_1101b, LA_diff; LF_rt by sign | LA_diff (PART, memory only) |
| coupling (growth) / spacing | 5 (every coupling key) | G4_skip, H1_bottom_1101b, H1_top_1101b, KPa_intuitive, LA_diff, P8_pre_post (spacing only); LF_rt by sign | LA_diff, P8_pre_post |
| familiarity-recognition / peer-help-networks | 5 (H1_bottom_1101b and the four IAFM keys) | IAFM_delta, IAFM_delta_positive by sign only; D1_interactivity, KPa_intuitive, LA_diff, LC_rho (familiarity only); H1_top_1101b, M4_density (peers only) | IAFM_delta, IAFM_delta_positive (sign), LA_diff; none on-age |
| misconceptions / option-elimination | KPa_intuitive | D1_trap, KPg_gap, LC_rho, TK_trap (misconceptions only) | none; out/PARSIMONY.md also records them as not separable |

Coupling's only own move is through growth coupling; everything it moves, forgetting or spacing also moves (D1_interactivity, KPg_gap, LF_rt, NWa_r, P4_expert). Without a refitted-rival statistic (fade-out persistence, direct tutoring size: out/audit/core-candidates-2026-11-10.md, last section) the held-out set cannot attribute anything to coupling.

## 3. Dossier, one section per mechanism (in rank order)

### 1. attribution-persistence (adopted)

- **Claim** (mechanisms.yaml `attribution-persistence.claim`): Outcomes are explained by ability, effort or external causes; ability attributions of failure lower self-concept and effort; quitting after errors (v6b, v7j).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_attribution` (one switch for the whole record: AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, Q_RUN, Q_AB; consolidate.ABLATIONS; every one is this mechanism's constant, `certainty.support.constant_names`, but the arm removes help, effort and external-value consequences together).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | AT3_beta | `no_attribution` [sealed] | **alone** | PART -> ON staged | staged dir soft, size hazy | none | no | yes |
  | AT3_quit | `no_attribution` [sealed] | **alone** | PART | live dir soft/fit-band, size soft/fit-band | none | yes | yes |
  | AT4_r | `no_attribution` [sealed] | **alone** | ON | live dir firm/fit-band | none | yes | yes |
  | G4_skip | `no_attribution` [sealed] | no: no_belonging, no_forgetting, no_goals, space_off, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | Z3_increase | `no_attribution` [sealed] | **alone** | OFF | live dir soft/fit-band, size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): AT3_beta, AT3_quit, AT4_r, Z3_increase; test-capable and on-age (live or staged): **AT4_r**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): G1R_pav (`no_attribution` +6.6; fitted by GOAL_SCALE); H1_bottom (`no_attribution` +3.4; fitted by GOAL_SCALE); P13_summer_loss (`no_attribution` +3.9; fitted by KC_HALF, US_G, US_RATE); P2_self_concept (`no_attribution` +3.4; fitted by V8E2_PHI); V8E6_VS6_within_ar (`no_attribution` -3.1; fitted by V8F_H, V8F_PHI_S); V8E_r_effort_pre (`no_attribution` -3.6; fitted by V8F_AV); V8E_r_value_beta (`no_attribution` -3.0; fitted by V8F_CS, V8F_WT); V8E_r_value_pre (`no_attribution` -3.9; fitted by V8F_CA, V8F_CA95); V8E_stab_value (`no_attribution` -4.3; fitted by V8E2_PHI_I, V8E_PHI_I, V8F_H, V8F_HS); V8F_EY4_within_r (`no_attribution` -3.7; fitted by V8F_CS); V8F_TE3_effort_given_sc (`no_attribution` -5.3; fitted by V8F_BI, V8F_BV).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: 11 (C4S_bottom, C4S_gap, G1_pav, KPbT_strong, KPbT_weak_e, KPbT_weak_n, LB_ratio, P5_item_repeat, PS1_spin (alone), PS2_quit (alone), PS2_share (alone)). Unregistered statistics moved: 48.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Rival **decided**, not implemented: reverse causation / common cause (mindset formed from success history, no causal effect on persistence); error-run-only quitting kept as secondary (out/audit/core-candidates-2026-11-10.md, "Decision on AT4_r's rival"; a working note not in this repository s3). mindset-mediator named (mechanisms.yaml `rivals`).
- **On-age data we hold** (section 0 caveat): (has an on-age fingerprint target; not asked)
- **Distance to a claim**: Nearest. AT4_r is on-age (live ON), firm direction, test-capable and moved by `no_attribution` alone; AT3_beta, AT3_quit and Z3_increase are also alone. Missing: the decided rival (reverse causation / common cause) implemented in world.py and separated from the current form after refitting; a narrower switch than `no_attribution` (which also removes help, effort and external-value consequences) so the claim is about attribution-driven persistence, not the bundle; the AT5_d same-paper independence check.

### 2. spacing (adopted)

- **Claim** (mechanisms.yaml `spacing.claim`): A new day's first retrieval of a component lengthens its half-life more the less was retained (v7h); a failed one shrinks it (SP_FAIL).
- **Status**: adopted (`status`); integrated rung none (`certainty.rung`); constant support tier insufficient (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `space_v7f`, `space_off`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | D1_interactivity | `space_v7f` [sealed], `space_off` [sealed] | no: no_familiarity, no_forgetting, no_growth_coupling | ON | live dir hazy/report-only, size hazy/report-only | high | no | yes |
  | G4_skip | `space_v7f` [sealed], `space_off` [sealed] | no: no_attribution, no_belonging, no_forgetting, no_goals | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | H1_bottom_1101b | `space_v7f` [sealed] | no: no_familiarity, no_peers | OFF | live ordering hazy/report-only, size hazy/report-only | none | no | yes |
  | H1_top_1101b | `space_v7f` [sealed] | no: no_forgetting, no_parents, no_peers | OFF | live size hazy/report-only | none | no | yes |
  | KPa_intuitive | `space_v7f` [sealed], `space_off` [sealed] | no: no_elimination, no_familiarity, no_misconceptions, no_teacher_refute | OFF | live size hazy/report-only | none | no | yes |
  | KPg_gap | `space_v7f` [sealed], `space_off` [sealed] | no: no_forgetting, no_growth_coupling, no_misconceptions, no_teacher_refute | PART | live size hazy/report-only | none | no | yes |
  | LA_diff | `space_v7f` [sealed], `space_off` [sealed] | no: no_familiarity, no_forgetting | PART | live dir soft/fit-band, size soft/fit-band | none | yes | yes |
  | LF_rt | `space_v7f` [sealed] | no: no_forgetting, no_growth_coupling | PART -> ON staged | staged dir contested, size hazy | none | no | yes |
  | NWa_r | `space_v7f` [sealed] | no: no_forgetting, no_growth_coupling | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | P4_expert | `space_v7f` [sealed], `space_off` [sealed] | no: no_forgetting, no_growth_coupling | PART -> ON staged | staged dir hazy, size hazy | none | no | yes |
  | P8_pre_post | `space_v7f` [sealed], `space_off` [sealed] | **alone** | ON | live size firm/acceptance | none | yes | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): P8_pre_post; test-capable and on-age (live or staged): **P8_pre_post**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): G1R_map (`space_v7f` +6.6, `space_off` +4.4; fitted by GOAL_SCALE); G1R_pav (`space_v7f` -4.1; fitted by GOAL_SCALE); H1_bottom (`space_v7f` -6.2, `space_off` -3.8; fitted by GOAL_SCALE); H1_top (`space_v7f` -3.9; fitted by GOAL_SCALE); P13_summer_loss (`space_v7f` -15.8, `space_off` +11.6; fitted by KC_HALF, US_G, US_RATE); P2_self_concept (`space_v7f` -4.0; fitted by V8E2_PHI); V8E6_VS6_within_ar (`space_v7f` +3.2; fitted by V8F_H, V8F_PHI_S); V8E_r_effort_pre (`space_v7f` +3.6, `space_off` +3.1; fitted by V8F_AV); V8F_EY4_within_r (`space_v7f` +5.6, `space_off` +3.9; fitted by V8F_CS).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: 25 (C4S_bottom, G1_map (alone), G1_pav, KPa_diff, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_strong, KPb_weak_e, KPb_weak_n, KPc_l1, KPc_ratio, LB_ratio, LB_ratio_k, M1_asymmetry, M1_switch_rw, M2_ratio, M3_pairs, M3_right_hub, M3_wrong_hub, P2_achievement (alone), P5_item_repeat, P5_rich_pt, P6_support, T1_pass_share). Unregistered statistics moved: [sealed]
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: v7f (gap-only lengthening): compared on equal seeds, sign test p = .118, not separated (mechanisms.yaml spacing `rivals[0].discriminating_prediction`; reviews/2026-10-31-spacing-comparison.md). M1F named only. The v7f arm is in discrimination v2 as `space_v7f`, so the rival is implemented as a switch but has not been refitted.
- **On-age data we hold** (section 0 caveat): (has an on-age fingerprint target; not asked)
- **Distance to a claim**: P8_pre_post is on-age (live ON), size firm (acceptance), test-capable and moved by the two spacing arms alone. Missing: a refitted v7f rival (the `space_v7f` move is sensitivity, not separation, and the 31 Oct equal-seed comparison did not separate them); the exclusivity is fragile, with `no_growth_coupling` and `no_attribution` at -2.73 each, under the 4-SD shift the floor detects reliably; constants unsourced (tier insufficient, rung none).

### 3. belonging-identity (adopted)

- **Claim** (mechanisms.yaml `belonging-identity.claim`): Belonging = affordance x sigmoid(appraisal); identity moves toward belonging and standing; agency moves teacher support (v5d, v7g).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_belonging` (the arm also zeroes IDC, which mechanisms.yaml lists under effort-state's constants; consolidate.ABLATIONS).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | B1_test | `no_belonging` [sealed] | **alone** | OFF -> ON staged | staged dir soft, size hazy | none | no | yes |
  | G4_skip | `no_belonging` [sealed] | no: no_attribution, no_forgetting, no_goals, space_off, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): B1_test; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): V8E_r_P_value_within_a70 (`no_belonging` -3.5; fitted by V8E2_WPU, V8E_WP, V8F_CP).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: none. Unregistered statistics moved: 7.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: standing-only named; no-belonging is the ablation (out/PARSIMONY.md). No verdict.
- **On-age data we hold** (section 0 caveat): No on-age source held (PISA is age 15; ECLS-K:2011 G5 belonging is a candidate, ATLAS C15).
- **Distance to a claim**: B1_test moved alone by `no_belonging` at [sealed], on-age once staged evidence is adopted. Missing: adoption of the staged age match; a firmer size clause (staged size hazy) or a direction-only claim (staged direction soft); the standing-only rival implemented; a switch that leaves effort-state's IDC on.

### 4. discrimination (adopted)

- **Claim** (mechanisms.yaml `discrimination.claim`): When an item does not announce its component, the learner may pick a similar neighbour and answer wrong; discrimination grows when the choice is made (v6a).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_discrimination`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | IL1_d1 | `no_discrimination` [sealed] | **alone** | OFF -> ON staged | staged dir hazy, size hazy | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): IL1_d1; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: none. Unregistered statistics moved: 2.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: no-discrimination is the ablation (out/PARSIMONY.md); spacing-only (interleaving pays through spacing) named, not implemented.
- **On-age data we hold** (section 0 caveat): Partly. `kremer-bbs0sh` (interleaved vs blocked, Nigerian primary, cluster RCT, CC0) is on-age, but its fade test was below floor (power .53; ATLAS 1a). `osf-pfeg4` is G7.
- **Distance to a claim**: IL1_d1 moved alone, on-age once staged. Missing: firmer grades (staged direction and size both hazy); a stronger arm effect (-3.4 is borderline, a working note not in this repository s7); the spacing-only rival implemented.

### 5. effort-state (proposed)

- **Claim** (mechanisms.yaml `effort-state.claim`): One scalar per attempt (tau) carries effort and focus and drives accuracy, rapid guessing, response time and learning (world.effort; attempt; test sittings with stamina).
- **Status**: proposed (`status`); integrated rung none (`certainty.rung`); constant support tier insufficient (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_state`, `no_rapid` (`no_state` = STATE_SD, ENGAGE_SD; `no_rapid` = RG0 -50).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | P7_level_ratio | `no_state` [sealed] | **alone** | PART -> ON staged | staged size hazy | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): P7_level_ratio; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): V8E_r_effort_pre (`no_state` +3.2; fitted by V8F_AV; **calibrated on its own constant V8F_AV**); V8E_stab_value (`no_state` +3.6; fitted by V8E2_PHI_I, V8E_PHI_I, V8F_H, V8F_HS).
  Calibrated against them: **yes**, through its own V8F_AV.
- **Diagnostic targets moved**: none. Unregistered statistics moved: 7.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): RE2 (V8E2_AS); V8E4_PF2_value_direct (V8F_BV); V8E5_effort_on_value_given_sc (V8E4_AV, V8F_AV); V8E_r_effort_pre (V8F_AV); V8F_TE1_r_effort_score (V8F_BI, V8F_BV); V8F_TE3_effort_given_sc (V8F_BI, V8F_BV).
- **Rivals tested and verdicts**: Two rivals named (effort and attention as two states; task-level value), not implemented; `tests_run` empty. Data check `a separate study` (quop-l2, week scale) failed its floor (data/ATLAS.md C27 item 2).
- **On-age data we hold** (section 0 caveat): Partly. eTIMSS 2019 G4 screen times (registered route, age ~10; ATLAS C8, 6.0 rank 3) for test-taking effort; `quop-l2` (G2, ages 7-8) failed its week-scale floor (C27); `assist2012` day lags are G6-8 (off-age).
- **Distance to a claim**: P7_level_ratio moved alone by `no_state`, on-age once staged. Missing: the target is descriptive (a working note not in this repository s3: its instrument must be recomputed on simulated logs), size hazy; mechanism still proposed with unsourced constants; rivals not implemented. On-age data: eTIMSS 2019 G4 screen times.

### 6. goals-behaviour (adopted)

- **Claim** (mechanisms.yaml `goals-behaviour.claim`): Four goals (trait + weekly state) move effort, skipping, careless errors and harvesting; every link scaled by GOAL_SCALE .3 (v5b, v5b2).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_goals`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | G4_map | `no_goals` [sealed] | **alone** | PART -> ON staged | staged dir hazy, size hazy | none | no | yes |
  | G4_skip | `no_goals` [sealed] | no: no_attribution, no_belonging, no_forgetting, space_off, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | G4_wa | `no_goals` [sealed] | **alone** | PART | live dir hazy/report-only, size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): G4_map, G4_wa; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): G1R_map (`no_goals` -4.2; fitted by GOAL_SCALE; **calibrated on its own constant GOAL_SCALE**); G2_share (`no_goals` -9.7; fitted by GAME_BASE, GOAL_SCALE; **calibrated on its own constant GOAL_SCALE**); H1_bottom (`no_goals` +12.8; fitted by GOAL_SCALE; **calibrated on its own constant GOAL_SCALE**).
  Calibrated against them: **yes**, through its own GOAL_SCALE.
- **Diagnostic targets moved**: 2 (G2_heavy (alone), G3_value (alone)). Unregistered statistics moved: 5.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): G1R_map (GOAL_SCALE); G1R_pap (GOAL_SCALE); G1R_pav (GOAL_SCALE); G2_share (GOAL_SCALE); H1_bottom (GOAL_SCALE); H1_top (GOAL_SCALE); S1_harvesters (GOAL_SCALE).
- **Rivals tested and verdicts**: no-goal-harvest-link **tested** (traces/goal_harvest_ablation.md, out/audit/goal-harvest-ablation.txt; `tests_run`): no gated harm; carries G4_map and G4_wa only. value-common-cause named, not a switch (out/audit/core-candidates-2026-11-10.md, G4_skip column).
- **On-age data we hold** (section 0 caveat): No on-age source held: goals and mindset data are PISA (15) or candidates (ATLAS C15); G3 is a gap.
- **Distance to a claim**: G4_map (staged ON) and G4_wa (PART) moved alone by `no_goals`, both hazy; the goal-harvest test shows both are carried by the goal-to-harvesting link. Missing: firmer sizes; an arm that separates goals from help-seeking-gaming (they share `no_goals`); the value-common-cause rival; G4_skip's band decision is David's (reviews/2026-11-11-g4-skip-decision.yaml).

### 7. transfer-span (adopted)

- **Claim** (mechanisms.yaml `transfer-span.claim`): Beyond the taught context a learner must notice that a component applies; span widens with success at distance and with compared or invented cases (v6a, v6a2).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_span`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | TF_ratio | `no_span` [sealed] | **alone** | OFF | live dir hazy/report-only, size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): TF_ratio; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: 1 (TG_ratio (alone)). Unregistered statistics moved: 7.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: no-span is the ablation (out/PARSIMONY.md: needed); tap (transfer-appropriate processing) named, not implemented.
- **On-age data we hold** (section 0 caveat): No held on-age source. The Gilbert item-level RCT collection (candidate, ATLAS C18) is the route.
- **Distance to a claim**: TF_ratio moved alone at [sealed] but off-age (OFF) with hazy grades. Missing: an on-age source (none held); firmer grades; the tap rival.

### 8. misconceptions (adopted)

- **Claim** (mechanisms.yaml `misconceptions.claim`): Fragments cued by components answer trap items when their priority beats the schema's cue; correction, teachers and refutation raise the cue (v5a, v6c, v7c).
- **Status**: adopted (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_misconceptions`, `no_teacher_refute` (`no_teacher_refute` = REFUTE, SC_REF: teachers' work on misconceptions).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | D1_trap | `no_misconceptions` [sealed] | **alone** | ON | staged dir hazy, size hazy | high | no | yes |
  | KPa_intuitive | `no_misconceptions` [sealed], `no_teacher_refute` [sealed] | no: no_elimination, no_familiarity, space_off, space_v7f | OFF | live size hazy/report-only | none | no | yes |
  | KPg_gap | `no_misconceptions` [sealed], `no_teacher_refute` [sealed] | no: no_forgetting, no_growth_coupling, space_off, space_v7f | PART | live size hazy/report-only | none | no | yes |
  | LC_rho | `no_misconceptions` [sealed] | no: no_familiarity | OFF -> ON staged | live no-effect hazy/report-only | none | no | yes |
  | TK_trap | `no_misconceptions` [sealed], `no_teacher_refute` [sealed] | **alone** | OFF | live dir hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): D1_trap, TK_trap; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: 14 (C4S_bottom, C4S_top, KPa_diff, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_before, KPb_strong, KPb_weak_e, KPb_weak_n, KPc_l1, KPc_ratio, M3_pairs, M3_wrong_hub). Unregistered statistics moved: [sealed]
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: coherent-theory, coherent-rule and no-misconceptions carry written falsification signatures on existing targets (KPg_gap, KPa_diff; out/audit/c1-drafts-2026-11-06/misconceptions.md); none run.
- **On-age data we hold** (section 0 caveat): No held source with learner-level misconception tags over time at 8-11; `eedi-neurips2020` is spent (ATLAS C9, C29 item 2). TIMSS 2019 G4 ASA gives the option chosen (untagged).
- **Distance to a claim**: TK_trap (OFF, hazy) and D1_trap (ON, construct uncertainty high) are alone. Missing: a human reference for D1's item coding (impossible on Chinese items now) or an on-age misconception corpus (none held); running the written falsification signatures.

### 9. peer-help-networks (adopted)

- **Claim** (mechanisms.yaml `peer-help-networks.claim`): Mutual friendships by similarity; help to a friend chosen by skill; friends pass misconceptions, explain or answer; practices spread (v5c, v5c2, v5d).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_peers`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | H1_bottom_1101b | `no_peers` [sealed] | no: no_familiarity, space_v7f | OFF | live ordering hazy/report-only, size hazy/report-only | none | no | yes |
  | H1_top_1101b | `no_peers` [sealed] | no: no_forgetting, no_parents, space_v7f | OFF | live size hazy/report-only | none | no | yes |
  | IAFM_delta | `no_peers` [sealed] | no: no_familiarity | PART | live size soft/fit-band | none | yes | yes |
  | IAFM_delta_positive | `no_peers` [sealed] | no: no_familiarity | PART | live dir firm/acceptance | none | yes | yes |
  | IAFM_theta | `no_peers` [sealed] | no: no_familiarity | PART | live size soft/fit-band | none | yes | yes |
  | IAFM_theta_below_mastery | `no_peers` [sealed] | no: no_familiarity | PART | live dir firm/acceptance | none | yes | yes |
  | M4_density | `no_peers` [sealed] | **alone** | OFF | live size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): M4_density; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): H1_bottom (`no_peers` +7.6; fitted by GOAL_SCALE).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: 2 (M4_isolates (alone), P5_item_repeat). Unregistered statistics moved: 23.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: teacher-only and nominations named; no verdict.
- **On-age data we hold** (section 0 caveat): No: help nominations at 8-11 are a listed gap (ATLAS C16, s4 gap 4).
- **Distance to a claim**: M4_density alone but off-age and hazy; the four IAFM keys it moves are test-capable but shared with familiarity. Missing: an on-age help-network source (a listed gap); a rival switch.

### 10. help-seeking-gaming (adopted)

- **Claim** (mechanisms.yaml `help-seeking-gaming.claim`): Learners ask for hints when success looks unlikely (monitoring), ask friends or the teacher; gaming comes in bursts started by low value, frustration and low prior level, more on hard items (v5a-v5c, GAME_HARD).
- **Status**: adopted (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_goals` (**shared** with goals-behaviour; `certainty.inputs.ablations` lists `no_goals` for both; no own switch).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | G4_map | `no_goals` [sealed] | **alone** | PART -> ON staged | staged dir hazy, size hazy | none | no | yes |
  | G4_skip | `no_goals` [sealed] | no: no_attribution, no_belonging, no_forgetting, space_off, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | G4_wa | `no_goals` [sealed] | **alone** | PART | live dir hazy/report-only, size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): G4_map, G4_wa; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): G1R_map (`no_goals` -4.2; fitted by GOAL_SCALE); G2_share (`no_goals` -9.7; fitted by GAME_BASE, GOAL_SCALE; **calibrated on its own constant GAME_BASE**); H1_bottom (`no_goals` +12.8; fitted by GOAL_SCALE).
  Calibrated against them: **yes**, through its own GAME_BASE.
- **Diagnostic targets moved**: 2 (G2_heavy (alone), G3_value (alone)). Unregistered statistics moved: 5.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): G2_share (GAME_BASE).
- **Rivals tested and verdicts**: Five rivals with falsification signatures in out/audit/c1-drafts-2026-11-06/help-seeking-gaming.md (hard-item, content-placed, boredom-onset, competence-threat, error-triggered help); none run. Gaming detectors for real logs reviewed in reviews/2026-11-07-gaming-detectors.md (data, not a rival verdict).
- **On-age data we hold** (section 0 caveat): Off-age only: `assist2012`, `edmcup2023` (G6-8) and KDD Cup tutor logs (~G9) (ATLAS C6, C28).
- **Distance to a claim**: No own ablation: it shares `no_goals`, so its fingerprint cannot be told from goals-behaviour's. Missing: its own switch (GAME_*, help monitoring); then the five signature tests, which need on-age logs (only G6-9 held).

### 11. familiarity-recognition (adopted)

- **Claim** (mechanisms.yaml `familiarity-recognition.claim`): Exposure raises familiarity; on MC a learner who fails to recall may recognise the answer against weak lures (v6a, v6a2).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_familiarity`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | D1_interactivity | `no_familiarity` [sealed] | no: no_forgetting, no_growth_coupling, space_off, space_v7f | ON | live dir hazy/report-only, size hazy/report-only | high | no | yes |
  | H1_bottom_1101b | `no_familiarity` [sealed] | no: no_peers, space_v7f | OFF | live ordering hazy/report-only, size hazy/report-only | none | no | yes |
  | IAFM_delta | `no_familiarity` [sealed] | no: no_peers | PART | live size soft/fit-band | none | yes | yes |
  | IAFM_delta_positive | `no_familiarity` [sealed] | no: no_peers | PART | live dir firm/acceptance | none | yes | yes |
  | IAFM_theta | `no_familiarity` [sealed] | no: no_peers | PART | live size soft/fit-band | none | yes | yes |
  | IAFM_theta_below_mastery | `no_familiarity` [sealed] | no: no_peers | PART | live dir firm/acceptance | none | yes | yes |
  | KPa_intuitive | `no_familiarity` [sealed] | no: no_elimination, no_misconceptions, no_teacher_refute, space_off, space_v7f | OFF | live size hazy/report-only | none | no | yes |
  | LA_diff | `no_familiarity` [sealed] | no: no_forgetting, space_off, space_v7f | PART | live dir soft/fit-band, size soft/fit-band | none | yes | yes |
  | LC_rho | `no_familiarity` [sealed] | no: no_misconceptions | OFF -> ON staged | live no-effect hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): none; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: 9 (KPa_diff, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_strong, KPb_weak_e, LB_ratio, LB_ratio_k, M1_switch_rw). Unregistered statistics moved: 23.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: single-process named; no-familiarity is the ablation (out/PARSIMONY.md).
- **On-age data we hold** (section 0 caveat): Weak. `xes3g5m` has MC and fill-in but not stem-equivalent (ATLAS C11); no stem-equivalent pairs after a delay are open.
- **Distance to a claim**: Moves five test-capable keys (four IAFM, LA_diff; all PART) but none alone. Missing: a target only it moves (IAFM keys also move with `no_peers`, opposite sign on IAFM_delta); an on-age recall/recognition contrast.

### 12. memory-forgetting (proposed)

- **Claim** (mechanisms.yaml `memory-forgetting.claim`): A component's learned gain is forgotten while unused down to a floor that is a share f of the GAIN, with f set by the number and spacing of sessions (and separately for recall and recognition); the effective half-life under non-use matches the source's definition; a failure followed by the answer does not shorten the trace. Meant to produce: the Bahrick spacing-by-sessions retention table (probe), Tatel & Ackerman's effective half-life (probe, off-population check), layer-3 retention of a year's unrehearsed gain (RF-4, .6-.8 at 1 year), maintenance by later use (RF-3), P13r and SU5 on the seco...
- **Status**: proposed (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_forgetting`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | D1_interactivity | `no_forgetting` [sealed] | no: no_familiarity, no_growth_coupling, space_off, space_v7f | ON | live dir hazy/report-only, size hazy/report-only | high | no | yes |
  | G4_skip | `no_forgetting` [sealed] | no: no_attribution, no_belonging, no_goals, space_off, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | H1_top_1101b | `no_forgetting` [sealed] | no: no_parents, no_peers, space_v7f | OFF | live size hazy/report-only | none | no | yes |
  | KPg_gap | `no_forgetting` [sealed] | no: no_growth_coupling, no_misconceptions, no_teacher_refute, space_off, space_v7f | PART | live size hazy/report-only | none | no | yes |
  | LA_diff | `no_forgetting` [sealed] | no: no_familiarity, space_off, space_v7f | PART | live dir soft/fit-band, size soft/fit-band | none | yes | yes |
  | LF_rt | `no_forgetting` [sealed] | no: no_growth_coupling, space_v7f | PART -> ON staged | staged dir contested, size hazy | none | no | yes |
  | NWa_r | `no_forgetting` [sealed] | no: no_growth_coupling, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | P4_expert | `no_forgetting` [sealed] | no: no_growth_coupling, space_off, space_v7f | PART -> ON staged | staged dir hazy, size hazy | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): none; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): G1R_map (`no_forgetting` +3.5; fitted by GOAL_SCALE).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: 16 (G1_pav, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_strong, KPb_weak_e, KPb_weak_n, LB_ratio, LB_ratio_k, M1_asymmetry, M1_switch_rw, M2_ratio, M3_pairs, M3_right_hub, M3_wrong_hub, P5_rich_pt). Unregistered statistics moved: [sealed]
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): P13_summer_loss (KC_HALF).
- **Rivals tested and verdicts**: Four rivals with proposed switches (power-no-floor MEM_FLOOR/MEM_C, storage-retrieval MEM_SAV, interference MEM_INTF, forgetting-trait MEM_TRAIT; `rivals[].switch`); PROCESS 27 prune step kept R1-R3 (`prune_check`, traces/memory_ensemble.md s3); screen arms floor0/floor25/spfail1/mem25sp1 in `out/audit/c2-ablations.txt` (screen, not a verdict). The discriminators A/B/C1 need designed or unavailable data (data/ATLAS.md C26). Flight 2 (retention on KDD half B, rivals R1-R11 in `flight2_rivals.py`) is held at gate G7 (a working note not in this repository); it tests a forgetting term on real logs, not this mechanism's rivals inside the simulator.
- **On-age data we hold** (section 0 caveat): Partly. `xes3g5m` (primary maths, ms timestamps, ordered) can give same-KC retention by gap at primary age, with no record of feedback shown (ATLAS C29 item 1, C1 'Cannot'); `eedi-neurips2020` summer vs term at construct level, ages 8-11, positivity not done (C26 item 8), but the corpus is spent for misconceptions. The rival discriminators (A, B, C1) have no on-age source (ATLAS s4 gaps 1-2).
- **Distance to a claim**: Moves eight held-out keys, none alone (all shared with spacing); LA_diff is the only test-capable one. Missing: a target that separates forgetting from spacing; the rival switches built and refitted; discriminating data (A, B, C1) at 8-11.

### 13. coupling (proposed)

- **Claim** (mechanisms.yaml `coupling.claim`): Mutualism: components boost one another's growth, so (1) achievement correlates across components and subjects (P2_achievement, the general factor), (2) a gain on one component spreads to its neighbours (near transfer, K55-a, the intervention-response trace), (3) correlations emerge and grow with development (van der Maas 2006; no counted target), (4) a boost persists longer as coupling rises (EQUATION-AUDIT section 1 addendum 2).
- **Status**: proposed (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_growth_coupling`, `no_anchor_encoding` (consolidate.ABLATIONS `no_coupling` at C_COUPLING .05 replaced by these two tested switches; discrimination_v2.py `arms()`).
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | D1_interactivity | `no_growth_coupling` [sealed] | no: no_familiarity, no_forgetting, space_off, space_v7f | ON | live dir hazy/report-only, size hazy/report-only | high | no | yes |
  | KPg_gap | `no_growth_coupling` [sealed] | no: no_forgetting, no_misconceptions, no_teacher_refute, space_off, space_v7f | PART | live size hazy/report-only | none | no | yes |
  | LF_rt | `no_growth_coupling` [sealed] | no: no_forgetting, space_v7f | PART -> ON staged | staged dir contested, size hazy | none | no | yes |
  | NWa_r | `no_growth_coupling` [sealed] | no: no_forgetting, space_v7f | PART -> ON staged | staged dir firm, size hazy | none | no | yes |
  | P4_expert | `no_growth_coupling` [sealed] | no: no_forgetting, space_off, space_v7f | PART -> ON staged | staged dir hazy, size hazy | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): none; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): P13_summer_loss (`no_growth_coupling` +11.2; fitted by KC_HALF, US_G, US_RATE).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: 12 (C4S_top, C4_gap (alone), KPb_weak_e, KPb_weak_n, LB_ratio_k, M1_asymmetry, M1_switch_rw, M2_ratio, M3_pairs, P5_rich_pt, P6_support, T1_pass_share). Unregistered statistics moved: [sealed]
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Common cause (growth coupling off, anchor encoding kept): `rival_coupling_cc.py` factorial stopped by its own rule, growth coupling produces no near transfer to an untaught neighbour; `rival_coupling_fadeout.py` **RIVAL-NOT-FITTABLE** (`out/rival-coupling-fadeout/RESULT.json` `verdict`); `rival_coupling_widebox.py` **GO NOT FOUND (screen coverage failed)** (`out/rival-coupling-widebox/RESULT.json` `verdict`). Both are bounded searches on tuned rows, not exclusions (a working note not in this repository s1a). Older common-cause evidence (`traces/intervention_response.py` common_cause_only, `traces/c2_ablations.py` coup0, `out/audit/c2-ablations.txt`) comes from exact-zero arms that also switch off anchor encoding, so it is confounded (a working note not in this repository s1b). Directed, signed, conjunctive, shared-opportunity, overlap, motivation and measurement-overlap rivals have proposed switches only (mechanisms.yaml coupling `rivals[].switch`); data tests in `a separate study` bear on directed/conjunctive (`rivals[].repo_evidence`), and Eedi forward reinforcement read NOT LINK-SPECIFIC (`tests_run`). Refitted-rival separation is the open condition (out/audit/core-candidates-2026-11-10.md, revisions).
- **On-age data we hold** (section 0 caveat): Partly. `timss2023-longitudinal-g45` (G4->G5, ages ~9.5-11, maths and science PVs, registered, used) gives a two-wave cross-domain lag at the target age; two waves cannot carry an RI-CLPM, and rival_coupling_cc found observed-score cross-lags uninformative (a working note not in this repository s1a). `xes3g5m` (primary) already used for conjunctive/antisymmetry (ATLAS C21). The decisive statistics (fade-out persistence, size of a direct tutoring effect) need trial pre/post data at 8-11 we do not hold (ATLAS C12: ECLS-K:2011 candidate).
- **Distance to a claim**: Growth coupling moves five held-out keys, none alone; anchor encoding moves none; growth coupling produced no near transfer. Missing: a separating statistic (fade-out persistence or direct tutoring size) at the source's N with refitted rivals; trial data at 8-11; C_COUPLING and M0 never fitted.

### 14. option-elimination (adopted)

- **Claim** (mechanisms.yaml `option-elimination.claim`): A wrong MC answer on a trap item picks the misconception option with chance 1/3 + 2/3 share of limit (v7e).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_elimination`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | KPa_intuitive | `no_elimination` [sealed] | no: no_familiarity, no_misconceptions, no_teacher_refute, space_off, space_v7f | OFF | live size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): none; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: 7 (C4S_bottom, C4S_gap, C4S_top, KPbT_weak_n, KPb_before, KPb_weak_n, KPc_l1). Unregistered statistics moved: [sealed]
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: misconception-only: "none found: not separable from misconceptions" (`rivals[0]`, out/PARSIMONY.md); format (K51) named.
- **On-age data we hold** (section 0 caveat): Yes, likely. TIMSS 2019 G4 ASA MC responses with keys (age ~10; ATLAS C24 item 1): option dispersion by attainment, the format rival's prediction.
- **Distance to a claim**: KPa_intuitive only, shared with five arms; declared not separable from misconceptions (out/PARSIMONY.md). Missing: a target only it moves (TIMSS 2019 G4 option dispersion is a feasible on-age data study).

### 15. parental-help (adopted)

- **Claim** (mechanisms.yaml `parental-help.claim`): A parent helps with optional homework with probability rising with home resources; help is intrusive (answers) more for low prior level (v5c).
- **Status**: adopted (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_parents`.
- **Held-out targets moved at |z| >= 3** (out/discrimination-v2/result.json `moved`, `z`; z = paired shift in base SDs, sign as ablation minus base):

  | key | z (own ablation) | alone? (other movers) | age live -> staged | dir/size grades | construct unc. | test-capable | disc. staged |
  |---|---|---|---|---|---|---|---|
  | H1_top_1101b | `no_parents` [sealed] | no: no_forgetting, no_peers, space_v7f | OFF | live size hazy/report-only | none | no | yes |

- **Fingerprint** (moved by this mechanism's arm(s) and no other): none; test-capable and on-age (live or staged): **none**.
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): H1_top (`no_parents` -8.0; fitted by GOAL_SCALE).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: none. Unregistered statistics moved: 3.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: selection, frequency-harm, no-parents with signatures (out/audit/c1-drafts-2026-11-06/parental-help.md); none run.
- **On-age data we hold** (section 0 caveat): Unverified: TIMSS 2019 G4 home questionnaire (ASH) may carry parental help items; not checked.
- **Distance to a claim**: H1_top_1101b only, shared and off-age. Missing: a separating target, an on-age source (TIMSS ASH unverified), the C1 signatures run.

### 16. known-state (adopted)

- **Claim** (mechanisms.yaml `known-state.claim`): Past the automation threshold a learner is in a known state answered right but for a slip (v7d).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_known`.
- **Held-out targets moved at |z| >= 3**: none (out/discrimination-v2/result.json `moved`).
- **Tuned targets moved** (cannot validate it; fitted constants from targets.yaml `fitted_by` via target_registry.tuned_by): P13_summer_loss (`no_known` -3.9; fitted by KC_HALF, US_G, US_RATE).
  Calibrated against them: no; none of these rows was fitted with one of its constants (`certainty.support.constant_names`).
- **Diagnostic targets moved**: none. Unregistered statistics moved: 7.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: logistic-only and bkt-slip named; no_known is the null arm. No verdict.
- **On-age data we hold** (section 0 caveat): Possibly. `xes3g5m`: whether errors after long correct runs are spread or slip-like (the logistic-only rival's prediction), primary age, ordered attempts.
- **Distance to a claim**: Ablation moves no held-out key (moves one tuned key, P13_summer_loss). Missing: any held-out target; `xes3g5m` slip-vs-spread is a possible data study.

### 17. task-class-rich-tasks (adopted)

- **Claim** (mechanisms.yaml `task-class-rich-tasks.claim`): A rich task's score reads components, the learner's familiarity with its setting, task-class knowledge (a chunked schema), overload, state and rater error (v2, v3, S1).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)** (discrimination v2, `certainty.inputs.ablations`): `no_task_class`.
- **Held-out targets moved at |z| >= 3**: none (out/discrimination-v2/result.json `moved`).
- **Tuned targets moved**: none.
- **Diagnostic targets moved**: none. Unregistered statistics moved: 0.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: exposure and no-task-class named; the ablation moves nothing at |z| >= 3.
- **On-age data we hold** (section 0 caveat): No held source identified.
- **Distance to a claim**: Ablation moves nothing at |z| >= 3. Missing: evidence the mechanism does anything in the current base; a target.

### 18. value-achievement (screened)

- **Claim** (mechanisms.yaml `value-achievement.claim`): Maths task value (V8F) takes a direct, between-person achievement input whose weight rises with age (P), so that r(value, maths) sits at the age-9.5 centre (.21, V8E_r_value_pre), rises with age as the latent reliability-corrected correlation does in TIMSS 2019 (+.020 a year within class), and value at the end of year 2 correlates with the year-old pre-test about as strongly as value did at the time of that test (the Q of the design note section 1, which ach_to_value .09-.14 needs). Self-concept -> value (beta_bar and the residual r) is unchanged.
- **Status**: screened (`status`); integrated rung C2 (`certainty.rung`); constant support tier direct (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): V8E6_VS6_within_ar (V8F_H, V8F_PHI_S); V8E_C2_class_support (V8F_WC); V8E_ach_to_value (V8F_CA); V8E_r_P_value_within_a70 (V8F_CP); V8E_r_value_beta (V8F_CS, V8F_WT); V8E_r_value_pre (V8F_CA, V8F_CA95); V8E_stab_value (V8F_H, V8F_HS); V8F_EY4_within_r (V8F_CS).
- **Rivals tested and verdicts**: R0-R4 run on spent seeds: R0, R1, R2 against; R3 not separated from the current form (P); R4 against on TIMSS reliabilities (`rivals[].repo_evidence`, traces/v8faf_fit.md, `tests_run`). Status screened.
- **On-age data we hold** (section 0 caveat): Partly, already used: `timss2023-longitudinal-g45` (floor failed, prior-value control needs a latent model; ATLAS C25 item 1) and `timss2019-idb-student`. A re-analysis with a latent model is feasible; TIMSS 2015/2023 IDBs would be an unspent replication (candidates, ATLAS C14 item 2).
- **Distance to a claim**: No ablation; its rivals R0-R4 were run on spent seeds against tuned rows (screened). Missing: an ablation in the discrimination set; a held-out target; the latent-model TIMSS 2023 Longitudinal re-analysis.

### 19. observation-measurement (proposed)

- **Claim** (mechanisms.yaml `observation-measurement.claim`): Observed scores are the response passed through the instrument: item difficulty, a persistent learner x item term, occasion noise on tests and rich-task ratings, multiple-choice guessing and recognition.
- **Status**: proposed (`status`); integrated rung C2 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Two rivals named (2PL items; many-facet raters). The 2PL form is partly in the model as a switch (OBS_2PL, used in the estimator tests, mechanisms.yaml state-estimation `tests_run`); no rival verdict recorded for this mechanism.
- **On-age data we hold** (section 0 caveat): Yes. TIMSS 2019 G4 item responses (ASA) and published IRT item parameters on the registered TIMSS route, age ~10, fetch only (ATLAS C24 item 1).
- **Distance to a claim**: No ablation; a prerequisite of every performance claim. Missing: a switch (1PL vs 2PL is partly there as OBS_2PL) in the discrimination set; the TIMSS 2019 G4 item-response study (feasible, fetch only).

### 20. self-concept-comparison (proposed)

- **Claim** (mechanisms.yaml `self-concept-comparison.claim`): Weekly self-concept follows class- and cohort-referenced standing in the domain and is lowered by better standing in far domains (dimensional comparison, I/E model), producing low cross-domain self-concept correlations despite correlated achievement (P2, DV1, DC rows, BF1/BF2).
- **Status**: proposed (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): BF1_context (V8E2_LAM); BF2_ratio (V8E2_LAM); DC1_near (V8E2_A); DC2_far (V8E2_A); DC2_gap (V8E2_A); DC3_far_ratio (V8E2_A); DC3_near_ratio (V8E2_A); DC4_near_minus_far (V8E2_PSI); DV1_r_maths_verbal (V8E2_PHI); P2_self_concept (V8E2_PHI); RE1 (V8E2_SIGMA, V8E2_TAU); RE4_coef (V8E2_SIGMA, V8E2_TAU); RE4_r (V8E2_SIGMA, V8E2_TAU); V8E2_r_sc_pre (V8E2_SIGMA, V8E2_TAU).
- **Rivals tested and verdicts**: Seven rivals named with discriminating predictions (mechanisms.yaml `rivals[].name`), none implemented or tested; `tests_run` empty.
- **On-age data we hold** (section 0 caveat): Yes, likely. `timss2019-idb-student` G4 (age ~10, maths and science confidence, class id; registered, ATLAS C13 item 4) supports an I/E cross-path at age 10; `timss2023-longitudinal-g45` carries confidence in both waves (ATLAS C25).
- **Distance to a claim**: No ablation; all its targets are tuned or diagnostic. Missing: an ablation; a held-out on-age row (TIMSS 2019 G4 I/E cross-path is feasible).

### 21. state-estimation (proposed)

- **Claim** (mechanisms.yaml `state-estimation.claim`): A learner's state is tracked by forecast-observe-update (filtering); claims are probabilities about domain levels.
- **Status**: proposed (`status`); integrated rung C1 (`certainty.rung`); constant support tier insufficient (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Two rivals named (lower-dimensional state; within-task process observations), not implemented. Its own recovery tests ran: W0 RECOVERED, W1/W2 NOT RECOVERED (`tests_run`, traces/estimator_recovery.md).
- **On-age data we hold** (section 0 caveat): Yes, as a forecast test: `xes3g5m` held-out forecasts at primary age (ATLAS C29 density note). Step-level updates (second rival) need step logs not held at 8-11.
- **Distance to a claim**: No ablation (an estimator, not a world mechanism); recovery W1/W2 not recovered. Missing: recovery first; then an xes3g5m forecast comparison against the lower-dimensional rival.

### 22. lesson-attachment (adopted)

- **Claim** (mechanisms.yaml `lesson-attachment.claim`): A lesson's gain scales with coupled prior knowledge (prep) and is encoded with a chance rising with anchor strength; anchored knowledge forgets more slowly (v1, v5a).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: curriculum-ceiling and rate-only compared in out/FAN-ABLATION.md on P8b (`rivals[].discriminating_prediction`): a trace on a diagnostic row, not a refitted rival.
- **On-age data we hold** (section 0 caveat): Possibly. `timss2023-longitudinal-g45` maths PVs at G4 and G5 give r(pre, gain) at the target age (the curriculum-ceiling vs rate-only prediction is on P8b), with the PV-imputation caveat in ATLAS C25 item 1.
- **Distance to a claim**: No ablation in the set (FAN-ABLATION arms only, on a diagnostic row). Missing: an ablation; a held-out r(pre, gain) row (TIMSS 2023 Longitudinal could supply one).

### 23. chunking (adopted)

- **Claim** (mechanisms.yaml `chunking.claim`): When a hyperedge's components are ready and practised together, a discovery event opens a chunked route that takes over logistically; a chunked item poses one automated element (v3, v5a).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set). Only a trace: out/NOCHUNKS-R5.txt.
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: no-chunks: out/NOCHUNKS-R5.txt (P10, T1 events vanish; no credited harm); relational-state named only.
- **On-age data we hold** (section 0 caveat): Possibly. `xes3g5m` step-vs-gradual per learner x KC at primary age, after a per-KC density check (ATLAS C29 item 1); the simulator's own observed-score detectors failed their floor at ~2 attempts a day (a working note not in this repository s6).
- **Distance to a claim**: Only a trace ablation (out/NOCHUNKS-R5.txt), not in discrimination v2; its P10 targets are not discriminating. Missing: the arm in the set; dense per-KC data (xes3g5m density check); the model cannot produce stage-like change (phase self-check).

### 24. response-and-within-task-learning (proposed)

- **Claim** (mechanisms.yaml `response-and-within-task-learning.claim`): One response per attempt from a half-conjunctive, half-compensatory combination of components, difficulty, a learner x item effect, overload and state; learning per attempt is a gain scaled by effort and overload, with a fixed share on failure.
- **Status**: proposed (`status`); integrated rung none (`certainty.rung`); constant support tier insufficient (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Two rivals named (task-specific combination rule; process model of an attempt), not implemented (out/audit/core-candidates-2026-11-10.md, P1_gain_1101b column, condition 4).
- **On-age data we hold** (section 0 caveat): Yes, as a data study. `xes3g5m` multi-KC items: conjunctive vs compensatory per task type (mechanisms.yaml `next_step`; triples already read, a separate study). Steps and repairs (the second rival) need step logs at 8-11: none held (ATLAS C23 lists DataShop, G6+).
- **Distance to a claim**: No ablation. Missing: rivals implemented; an ablation; the xes3g5m conjunctive-vs-compensatory data study (feasible).

### 25. summer-break (adopted)

- **Claim** (mechanisms.yaml `summer-break.claim`): A break of SUMMER_DAYS calendar days with no school input; components decay; optional out-of-school use (SUMMER_USE, off).
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): P13_summer_loss (US_G, US_RATE).
- **Rivals tested and verdicts**: summer-use (out/audit/summer-use.md) and measurement-artefact named; no switch in discrimination v2.
- **On-age data we hold** (section 0 caveat): Partly: `eedi-neurips2020` summer at construct level, ages 8-11 (ATLAS C26 item 8, not counted; corpus spent for misconceptions); ECLS-K:2011 is the open candidate (ATLAS C3, s5 rank 1).
- **Distance to a claim**: No ablation (summer loss is read through memory-forgetting arms). Missing: a switch; an on-age summer source (Eedi construct level, uncounted; ECLS-K:2011 not held).

### 26. item-memory (adopted)

- **Claim** (mechanisms.yaml `item-memory.claim`): Each item has a short boost (days) and an FSRS-form stability built by effortful success (v4, v7k); the durable store adds at most MEM_DUR logits.
- **Status**: adopted (`status`); integrated rung C0 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: multiscale and v7p5 named; no switch in discrimination v2, no verdict.
- **On-age data we hold** (section 0 caveat): No: the same item twice without feedback has no open source (ATLAS C4).
- **Distance to a claim**: No ablation; no on-age data (same item twice without feedback is a gap). Missing: everything above the claim.

### 27. cognitive-load (proposed)

- **Claim** (mechanisms.yaml `cognitive-load.claim`): Overload = unautomated elements + .3 x automated elements - capacity lowers accuracy and learning gain (exp(-GAMMA_L overload)); support, hints and chunks lower the count; this produces P4 (expertise reversal), split attention and overload patterns.
- **Status**: proposed (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: Three rivals named (relational complexity, extraneous load as design, context-dependent chunk retrieval), not implemented; `tests_run` empty; `next_step` asks for a no_load ablation first.
- **On-age data we hold** (section 0 caveat): No usable on-age source: element interactivity needs a human-coded feature, and the XES3G5M coding has no human reference (targets.yaml D1_interactivity `construct_uncertainty`).
- **Distance to a claim**: No ablation (`next_step` asks for no_load); its held-out target D1_interactivity carries high construct uncertainty. Missing: the ablation; a human-coded interactivity reference.

### 28. discussion-persuasion (adopted)

- **Claim** (mechanisms.yaml `discussion-persuasion.claim`): Partners who disagree end on one answer, moved by confidence and by reasons the listener can follow (v5c, v5c2, v5c3).
- **Status**: adopted (`status`); integrated rung C1 (`certainty.rung`); constant support tier inferred (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: confidence-only and truth-wins with falsification signatures (out/audit/c1-drafts-2026-11-06/discussion-persuasion.md); none run; no ablation exists.
- **On-age data we hold** (section 0 caveat): No: answers before and after peer discussion at school age is a gap (ATLAS C17).
- **Distance to a claim**: No ablation, no school-age data (gap). Missing: a switch and a source.

### 29. age-development (proposed)

- **Claim** (mechanisms.yaml `age-development.claim`): Capacity grows with age; under adolescence, puberty, stage-environment fit, peer weight and the middle-school move change motivation (v7b); age as an input.
- **Status**: proposed (`status`); integrated rung none (`certainty.rung`); constant support tier insufficient (`certainty.support.tier`).
- **Ablation(s)**: **none** in consolidate.ABLATIONS or discrimination_v2.py (`certainty.inputs.ablations` empty or not in the v2 set).
- **Tuned rows fitted with its own constants** (any, moved or not; targets.yaml `fitted_by`): none.
- **Rivals tested and verdicts**: grade-not-puberty and no-age-input named; no switch.
- **On-age data we hold** (section 0 caveat): Partly: TIMSS 2019 G4 vs G8 (different cohorts, done for value) and `timss2023-longitudinal-g45` G4->G5.
- **Distance to a claim**: No ablation, no targets read (`certainty.influence` 0), constants unsourced. Missing: everything; step 2 (run at the sources' ages) comes first.
## 4. Answered: the data-expert question (11 Nov 2026)

**Answered** in [mechanism-data-2026-11-11.md](mechanism-data-2026-11-11.md) (ranked data studies, one row per mechanism, corrections to section 3's provisional "On-age data we hold" lines in its section 4; atlas index C31). The question as asked: *For each mechanism below, which corpus we hold (data/data-sources.json) or could get (data/ATLAS.md) yields a new held-out target at ages 8-11 that the mechanism's ablation alone would move: the statistic, grain, verified fields, positivity, and the blocker. The 27 mechanisms without a test-capable on-age fingerprint target are: belonging-identity, discrimination, effort-state, goals-behaviour, transfer-span, misconceptions, peer-help-networks, help-seeking-gaming, familiarity-recognition, memory-forgetting, coupling, option-elimination, parental-help, known-state, task-class-rich-tasks, value-achievement, observation-measurement, self-concept-comparison, state-estimation, lesson-attachment, chunking, response-and-within-task-learning, summer-break, item-memory, cognitive-load, discussion-persuasion, age-development.*

This audit's provisional reading of the atlas (section 3, "On-age data we hold") finds the most promising held sources to be TIMSS 2019 G4 (registered route; item responses and IRT parameters for observation-measurement, option choice for option-elimination, maths/science confidence for self-concept-comparison, screen times for effort-state), `timss2023-longitudinal-g45` (G4->G5: r(pre, gain) for lesson-attachment, value-achievement re-analysis), `xes3g5m` (primary: conjunctive vs compensatory items, slip-vs-spread errors, per-KC step change, same-KC retention by gap) and `kremer-bbs0sh` (interleaving at primary age, underpowered). Gaps with no held source: help nominations, peer discussion, belonging and goals at 8-11, misconception tags over time, same item twice without feedback, summer vs term at component level (data/ATLAS.md section 4).
