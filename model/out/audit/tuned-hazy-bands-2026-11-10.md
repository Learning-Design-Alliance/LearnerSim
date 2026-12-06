# Tuned targets with no firm or soft clause: how the fits use their bands (audit, 10 Nov 2026)

Code-and-records audit. No simulation was run. Blind to model values: no ledger model map, no discrimination file, no
PREREGISTRATION result section, no `traces/` output, no run output carrying a model value for a target was opened, and
numbers in the constants' fit notes were redacted on read. This file records no model value and no pass or miss.

Question: the 19 tuned targets below have no firm or soft clause in force (every in-force clause hazy or contested;
checked with `target_grades.in_force` on `targets.yaml`, 19 of 19 match). Which constants were fitted to them, on what
band, before or after the grades, and does any current code use those bands as fit constraints?

## 1. Summary

- **Every fit to these rows used the target's own band, copied or read from `targets.py`, and ran 31 Oct to 5 Nov.
  The tuned rows were graded on 6 Nov** (round 2, `out/audit/blind-grades-2026-11-06-reconciled.md`; every grade record
  on these 19 is dated 2026-11-06). No fit used a grade-derived fit band; none could have.
- **No fitting or scoring path reads the grades for a calibration row today.** `target_grades.key_role` is read only for
  counted held-out tests (`score.py:1296-1308`), readiness (`flight_readiness.py:125-126`) and the headline
  (`status.py:120-132`). The calibration gate (`score.py:283-294`, `score.py:1456`: `adopt` needs every calibration row
  in band), history matching (`history.py:66`, `T.bands()`), the v8f emulator (`hm_v8f.py:30-34`, hard-coded copies of
  the bands) and the refit scripts (below) all treat a hazy band as a hard constraint.
- **`target_uncertainty.py` (built 10 Nov; imported by no fit yet) drops only contested rows.** Six of the 19 are
  contested on `dir` and become `form: contested`, not scored (`target_uncertainty.py:97-101`). The other 13 are hazy and
  become full `interval` targets with the band read as a 95% interval (`:115-120`). No term widens for a hazy code
  (N, ID, FORK, AGE), and the off-age direction-only rule applies to held-out rows only (`:111`), so the 9 off-age hazy
  tuned rows enter as intervals as tight as the band.
- **Against PLAYBOOK 4.4 this is inconsistent.** 4.4 maps hazy to report-only ("never counts, blocks or credits") and
  gives a fit band only to firm and soft clauses; a hazy calibration row that blocks adoption, or constrains history
  matching, is used as a fit band. UNCERTAINTY-DESIGN.md section 2 and 7.6 would instead keep hazy rows in calibration
  with their uncertainty ("the grade ... is summarised by V_k"), but `target_uncertainty.py` does not yet put the haze
  into V_k, and adoption is David's decision. Neither rule is what the code does.
- **Most affected constants are judgement constants in all but name.** Of 21 constants, 9 (all on the current stacks)
  were fitted only to report-only or carry-both evidence (a), 4 are also held by a firm or soft row (b), and 8 were not
  really fitted or are off every current stack (c). Section 4.

## 2. Per target: constant, band used, when

Band columns: *registry* is the `targets.yaml` band (the band the graders graded); *fit band* is the band the fit read.
"Same" means the fit read `targets.py`'s copy of the registry band. Dates are the fit's registration or script commit.
Role is `target_grades.key_role`.

| target | grades in force (dir / size / other) | key role | age | constant(s) fitted (fit record) | band the fit used | fit date (vs grades 6 Nov) |
|---|---|---|---|---|---|---|
| DC1_near | contested / hazy / no-effect hazy | carry-both | OFF | V8E2_A | v8e2: `targets.py:130` V8F_SC_ROWS (same); A refit 3 Nov on restated band `score_v8h.py:39` DC_ROWS_RESTATED, which differs from the registry band | 1 Nov (v8e2), 3 Nov (A refit, [PREREGISTRATION.md](../../PREREGISTRATION.md):4327 stub): before |
| DC2_far | hazy / hazy | report-only | OFF | V8E2_A | `targets.py:130` (same); A refit rule "every v8f self-concept row in band" | 1 Nov, 3 Nov: before |
| DC2_gap | hazy / hazy | report-only | OFF | V8E2_A | same | 1 Nov, 3 Nov: before |
| DC3_near_ratio | hazy / hazy | report-only | OFF | V8E2_A (fit record `<= .150` edge); V8F_BV lists it in `drives` | same | 1 Nov, 3 Nov: before |
| DC4_near_minus_far | hazy / hazy / ordering hazy | report-only | OFF | V8E2_PSI | v8e2: `targets.py:130` (same); v8g c1 (3 Nov) on restated band `score_v8h.py:39`, not the registry band | 1 Nov, 3 Nov: before |
| G2_share | hazy / hazy | report-only | OFF | GAME_BASE; GOAL_SCALE (goal refit) | `traces/goal_refit.py:8,17` reads `T.bands` and minimises summed distance to band centres in half-widths; GAME_BASE refit per FIT_RECORDS `target_registry.py:109` | 4 Nov (goal_refit; 4 Nov): before |
| H1_bottom | hazy / hazy | report-only | OFF | GOAL_SCALE | `traces/goal_refit.py:8,17` (registry band, centre distance) | 4 Nov; v8h refit 5 Nov (`traces/v8h_refit.py`): before |
| H1_top | hazy / hazy / ordering hazy | report-only | OFF | GOAL_SCALE | same | 4 Nov, 5 Nov: before |
| RE4_coef | contested / hazy | carry-both | OFF | V8E2_SIGMA, V8E2_TAU | v8e2 pre-check "every row in band"; `traces/sigtau_refit.py:9,16-17` reads `score_v8g_c2` calibration bands (`targets.py:133`, same), objective RE1 + RE4_coef + 0.5 RE4_r centre distance | 1 Nov; 4 Nov: before |
| S1_harvesters | hazy / hazy | report-only | OFF | GOAL_SCALE | `traces/goal_refit.py:8,17` | 4 Nov: before |
| V8E2_r_sc_pre | contested / hazy | carry-both | ON | V8E2_SIGMA, V8E2_TAU, V8E4_ES | v8e2: a band since superseded (constants.yaml V8E2_SIGMA note: "the fit was made to the superseded band"); v8e4 ES: zero arm | 1 Nov (v8e2, v8e4): before |
| V8E4_PF2_value_direct | hazy / no-effect hazy | report-only | PART | V8F_BV | `hm_v8f.py:34` hard-coded (same as registry); HM r4 rule "every row in band" | 1-2 Nov: before |
| V8E5_effort_on_value_given_sc | hazy / hazy | report-only | OFF | V8E4_AV (off-stack), V8F_AV | `hm_v8f.py:33` hard-coded (same); v8h refit 5 Nov made it report-only by decision (`traces/v8h_refit.py:27-29`) | 1 Nov; 5 Nov: before |
| V8E6_VS6_within_ar | contested / hazy | carry-both | ON | V8F_PHI_S; V8F_H (recorded fitted, held at 42) | `hm_v8f.py:31` (same); `traces/v8fh_refit.py:21,28` reads `T.V8F_CALIB` | 1-2 Nov; 4 Nov: before |
| V8E_C2_class_support | hazy / hazy | report-only | ON | V8E2_WPC (off-stack), V8F_WC | `hm_v8f.py:30` (same) | 1-2 Nov: before |
| V8E_ach_to_value | hazy / hazy | report-only | PART | V8E_WB, V8E2_WB (off-stack/inert), V8F_CA | `hm_v8f.py:32`; `traces/ca_refit.py:19-20` (`T.V8F_CALIB`, `targets.py:126`, band edited 4 Nov); v8h refit in band only (`traces/v8h_refit.py:30`) | 31 Oct to 5 Nov: before |
| V8E_r_P_value_within_a70 | hazy / hazy | report-only | ON | V8E_WP, V8E2_WPU (off-stack), V8F_CP | `hm_v8f.py:31` (same); v8h refit | 31 Oct to 5 Nov: before |
| V8F_TE1_r_effort_score | contested / hazy | carry-both | OFF | V8F_BV, V8F_BI | `hm_v8f.py:34`; `traces/bi_refit.py:18-19` (`T.V8F_CALIB`, centre distance in half-widths) | 1-4 Nov: before |
| V8F_TE3_effort_given_sc | contested / hazy | carry-both | OFF | V8F_BV, V8F_BI | same | 1-4 Nov: before |

Two record defects found on the way:
- **DC1_near and DC4_near_minus_far are graded on one band and scored on another.** `targets.yaml` carries the
  `V8F_SC_ROWS` bands (`targets.py:130`), but every scorer since (3 Nov) reads the restated latent-readout bands
  (`score_v8h.py:39`, `score_flight1.py:67`), and the A refit and v8g c1 fitted to those. The restated DC4 band admits
  the null, the registry band does not; the recorded `band_adequacy` is for the registry band.
- **Some hazy bands are narrower than the source.** The graders' bases say V8E_ach_to_value's band is exactly two point
  estimates, V8E_r_P_value_within_a70's its two printed correlations, and V8E5's printed interval is wider than its band.
  As interval targets in `target_uncertainty.py` they would be over-tight.

## 3. Current code paths

| path | uses these bands? | grade read? | file:line |
|---|---|---|---|
| Calibration gate in every registered scorer | yes: each `CalibRow` must be in band for `adopt` | no | `score.py:283-294`, `score.py:1456`; rows from `score_v8h.py:114-119`, `score_v8g_c3.py:60-65` |
| Flight 1 pre-flight | yes for V8E4_PF2_value_direct, V8F_TE1, V8F_TE3 (gated by cone ownership); the other DC/RE/value rows of the 19 are printed report-only by ownership, not by grade | no | `score_flight1.py:103-136`, `:240-259` (frozen set `out/flight1-gated-rows.json`, names only read) |
| History matching (general) | yes for G2_share, H1_bottom, H1_top, S1_harvesters (in `T.bands()`) | no; only `HM_SPLIT` test rows are dropped | `history.py:59-66`, `sensitivity.py:88` |
| v8f emulator / HM | yes, bands hard-coded | no | `hm_v8f.py:30-34` |
| Refit scripts (goal, sigma/tau, c_A, b_I, H, v8h) | yes, the target's band | no | `traces/goal_refit.py:8,17`; `traces/sigtau_refit.py:9,16`; `traces/ca_refit.py:19-20`; `traces/bi_refit.py:18-19`; `traces/v8fh_refit.py:21,28`; `traces/v8h_refit.py:22-31` |
| `target_uncertainty.py` (not yet imported by any fit) | contested dir rows dropped (6); hazy rows kept as full intervals (13) | yes, contested only | `target_uncertainty.py:97-101`, `:111`, `:115-120` |
| `target_grades` fit-band role | a label: no fit reads it; hazy and contested tuned rows get no `band_task` | n/a | `target_grades.py:83-86`, `:246-257`, `:305` |
| refusal | protects counted tests from rows tuned by the change's constants; says nothing about which bands a fit may use | no | `target_registry.py:900-923`, `score.py:1285-1292` |

Consistency with PLAYBOOK 4.4: the score.py calibration gate, history matching and the refits use hazy bands as fit
constraints, which 4.4 reserves for firm and soft clauses ("hazy: report-only"). The 6 contested rows are dropped only
by `target_uncertainty.py`; 4.4's "carry both readings" is not implemented anywhere for calibration (a single band is
carried). 4.4 does not say in so many words whether "report-only" applies to a tuned row's use in a fit; the code reads
it as applying to counted tests only.

## 4. Constants

Category: **(a)** fitted only to report-only or carry-both evidence, so effectively a judgement constant; **(b)** also
constrained by a registered firm or soft row; **(c)** not fitted in practice (held, natural-zero arm) or off every
current stack. "Joint side-condition" means the HM r4 rule required every v8f calibration row in band, which includes
the three fit-band rows V8E_r_value_beta, V8F_EY4_within_r and V8E_r_value_pre, but none of them is the constant's
registered row. Held-out targets: from `mechanisms.yaml` (mechanisms whose `support.constant_names` list the constant,
their `performance.held_out_targets`; names only) and `constants.yaml` `drives`.

| constant | constants.yaml role (flags) | stacks | registered fit rows (key role) | category | held-out targets fed |
|---|---|---|---|---|---|
| V8E2_A | fitted (not-identified, off-age-band, fitted-to-restated-band) | v8f-r7, v8g-c1 | DC1_near (cb), DC2_far, DC2_gap, DC3_near_ratio, DC3_far_ratio (all report-only; DC3_far_ratio has a soft `dir` clause, sign only) | (a) | AT3_beta (self-concept-comparison); drives value via c_A |
| V8E2_PSI | fitted (edge-fit, off-age-band) | v8f-r7, v8g-c1 | DC4_near_minus_far (report-only) | (a) | AT3_beta; drives ach -> value |
| V8E2_SIGMA | fitted (first-in-band, fitted-to-restated-band) | v8f-r7, v8g-c1 | RE1 (fit-band), RE4_r (firm dir), RE4_coef (cb), V8E2_r_sc_pre (cb) | (b) | AT3_beta |
| V8E2_TAU | as V8E2_SIGMA | v8f-r7, v8g-c1 | as V8E2_SIGMA | (b) | AT3_beta |
| V8E4_ES | fitted (natural-zero, not-identified) | v8f-r7, v8g-c1 | V8E2_r_sc_pre (cb); fit is the zero arm | (c) | none via mechanisms |
| V8F_BV | fitted (natural-zero, edge-fit) | v8f-r7, v8g-c1, harness | V8F_TE1 (cb), V8F_TE3 (cb), V8E4_PF2_value_direct (report-only); joint side-condition | (a) | P7_level_ratio (effort-state) |
| V8F_BI | fitted (smallest-passing-value, edge-fit, off-age-band, load-bearing) | v8f-r7, v8g-c1, harness | V8F_TE1 (cb), V8F_TE3 (cb); refit also kept other V8F_CALIB rows in band | (a) | P7_level_ratio |
| V8F_AV | fitted (edge-fit, off-age-band) | v8f-r7, v8g-c1 | V8E5_effort_on_value_given_sc (report-only), V8E_r_effort_pre (report-only); joint side-condition | (a) | P7_level_ratio |
| V8F_PHI_S | fitted (edge-fit) | v8f-r7, v8g-c1 | V8E6_VS6_within_ar (cb); joint side-condition | (a) | none via mechanisms (value-achievement lists no held-out) |
| V8F_WC | fitted | v8f-r7, v8g-c1 | V8E_C2_class_support (report-only); joint side-condition | (a) | none via mechanisms |
| V8F_CP | fitted | v8f-r7, v8g-c1 | V8E_r_P_value_within_a70 (report-only); joint side-condition | (a) | none via mechanisms |
| GAME_BASE | judgement (unsourced) | base, v8f-r7, v8g-c1 | G2_share (report-only), | (a), already labelled judgement | G2_partial, G4_map, G4_skip, H1_bottom_1101b, H1_top_1101b, P1_gain_1101b, Z3_increase (help-seeking-gaming) |
| V8F_CA | fitted (edge-fit, added-after-hm-miss, load-bearing) | v8f-r7, v8g-c1 | V8E_ach_to_value (report-only), V8E_r_value_pre (fit-band) | (b) | none via mechanisms; drives the DC rows through value |
| GOAL_SCALE | judgement (should-be-judgement, not-fitted-to-stated-target) | base, v8f-r7, v8g-c1 | G1R_map, G1R_pap, G1R_pav (fit-band) plus G2_share, H1_bottom, H1_top, S1_harvesters (report-only), equal weight in `traces/goal_refit.py:17` | (b), already labelled judgement | G2_partial, G3_pap, G4_map, G4_skip, G4_wa, P1_gain_1101b (goals-behaviour); help-seeking-gaming also lists it |
| V8F_H | fitted (held-not-fitted, wrong-quantity, should-be-fitted) | v8f-r7, v8g-c1 | V8E6_VS6_within_ar (cb), V8E_stab_value (report-only); held at its converted value with a 30/78 judgement bracket | (c), recorded fitted | none via mechanisms; `drives` lists AT4 and AT5 (held-out AT4_r, AT5_d) as H-sensitive |
| V8E4_AV | fitted (off-stack) | none | V8E5 (report-only) | (c) off-stack | none |
| V8E2_WPC | fitted (off-stack) | none | V8E_C2_class_support (report-only) | (c) off-stack | none |
| V8E_WB | fitted (superseded, off-stack) | none | V8E_ach_to_value (report-only) | (c) off-stack | none |
| V8E2_WB | fitted (inert-on-stack, bound-moved-after-edge) | none | V8E_ach_to_value (report-only) | (c) inert | none |
| V8E_WP | fitted (superseded, off-stack) | none | V8E_r_P_value_within_a70 (report-only) | (c) off-stack | none |
| V8E2_WPU | fitted (off-stack) | none | V8E_r_P_value_within_a70 (report-only) | (c) off-stack | none |

Shared-source leak: GOAL_SCALE and GAME_BASE are tuned on G2_share (Baker 2004) and H1_bottom/H1_top (Wood & Wood
1999). The held-out G2_partial and H1_bottom_1101b/H1_top_1101b, which those constants feed, cite the same papers. They
are report-only already, so nothing is credited today, but they are not independent of the fit.

## 5. Recommendations (nothing changed here)

1. **Rule clarification for David (first, because the rest depends on it).** Does "hazy: report-only" in PLAYBOOK 4.4
   apply to a tuned row's use in a fit? Two readable answers:
   - *Yes (4.4 as written):* a calibration gate, an HM implausibility or a refit objective may not use a hazy band; a
     contested row carries both readings or is dropped. Then implement it in one place: `score.calibration_rows` and
     `go_rows` skip graded rows whose `key_role` is report-only or carry-both (print them with their counterfactual, as
     counted tests are), `history.base_stats` drops them, and `hm_v8f.py` reads bands from the registry instead of its
     own copy.
   - *No (UNCERTAINTY-DESIGN 7.6, if adopted):* hazy rows stay in calibration, but with their haze in the variance.
     Then `target_uncertainty.record` needs the V_hetero, V_transport and V_construct terms for tuned rows (today a
     hazy, off-age, single-study row gets the same width as its band), the off-age direction-only rule must cover tuned
     rows, and no fit may read the bare band.
   Either way, write which one in 4.4 and make `target_registry.py --check` refuse a registered scorer whose
   calibration list holds a row the rule excludes.
2. **Re-label as judgement constants (no refit needed to be honest about them):** V8E2_A, V8E2_PSI, V8F_BV, V8F_BI,
   V8F_AV, V8F_PHI_S, V8F_WC, V8F_CP. Each was fitted only to evidence now graded report-only or carry-both, so its
   value carries no more evidential weight than a judgement. Keep the fit record as history; add a flag such as
   `fitted-to-hazy-evidence` and the 6 Nov grade reference. V8E2_A's own rederivation already recommends this
   (`not-identified`). V8F_H and V8E4_ES should not be called fitted at all.
3. **Re-grade, only through new evidence.** Grades are not raised by a fit (4.4, Upgrades). Where a constant is
   load-bearing (V8F_BI, V8E2_A, V8F_CA, GOAL_SCALE), name the source that could make a row firm or soft (an age-10
   test-based far row for V8E2_A, as its rederivation says; an on-age effort-score source for TE1/TE3) and queue it with
   the data expert.
4. **Refit only after 1 is decided,** on bands the rule allows: V8E2_SIGMA/TAU on RE1 and RE4_r alone; V8F_CA on
   V8E_r_value_pre alone; GOAL_SCALE on G1R_* alone (the goal refit's equal-weight centre distance over seven rows let
   four hazy rows outvote three soft ones). A constant whose allowed rows do not identify it stays judgement.
5. **Fix the two record defects now (no outcome needed):** give DC1_near and DC4_near_minus_far one band (the
   restated band in `targets.yaml`, or the scorers back on the registry band) and recompute `band_adequacy` for the
   band actually scored; and flag in `targets.yaml` the hazy bands narrower than their source's printed spread
   (V8E_ach_to_value, V8E_r_P_value_within_a70, V8E5_effort_on_value_given_sc) so `target_uncertainty.py` does not
   read them as 95% intervals.
[sealed] **Record the shared-source pairs** (G2_share/G2_partial, H1_bottom/H1_bottom_1101b, H1_top/H1_top_1101b) in the
   held-out entries, so they are never promoted to tests while GOAL_SCALE and GAME_BASE are tuned on their siblings.
