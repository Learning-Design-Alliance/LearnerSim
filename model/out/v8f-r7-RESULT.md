# v8f-r7 result

Carried (base re-run on 42–46, deciding harnesses): AT3, AT4, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LC, LF, N1, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8f-r7 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 4 | 5 |  | G2_share edge-sitting, shift toward edge -2.2 SD;
| G3 | 3 | 5 |  | G3_value edge-sitting, shift toward edge -6.5 SD;
| IL3 | 5 | 5 |  |
| KP-b | 5 | 5 |  |
| KP-g | 5 | 5 |  |
| LC | 3 | 3 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| NW-h | 4 | 5 |  |
| NW-i | 4 | 3 |  | NWi_wicked edge-sitting, shift toward edge -0.1 SD;
| P1 | 5 | 4 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| P5 | 3 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 4 | 4 |  |
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 42–46): V8E_r_value_beta 0.642; V8E_stab_value 0.610; V8E_C2_class_support 0.382; V8E_r_P_value_within_a70 0.250; V8F_EY4_within_r 0.347; V8E6_VS6_within_ar 0.176; V8E_ach_to_value 0.093; V8E2_r_sc_pre 0.383; V8E_r_value_pre 0.269; V8E5_effort_on_value_given_sc 0.286; V8E_r_effort_pre 0.270; V8F_TE1_r_effort_score 0.063; V8F_TE3_effort_given_sc 0.065; V8E4_PF2_value_direct 0.035; DV1_r_maths_verbal +0.195; BF1_context -0.153; BF2_ratio -0.384; RE1 0.124; RE4_coef 0.531; RE4_r 0.601; RE2 0.059; P2-SC +0.248
Matched arms (no-harm outcome must equal v8f-r7's): h30: harmed none (same), calibration flips ['V8E_ach_to_value']; h78: harmed none (same), calibration flips ['V8E6_VS6_within_ar', 'V8E_ach_to_value', 'V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.

Harmed (registered / pre-review): none / none.
**Verdict: PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.md): ADOPTED (calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F at b_V 0, b_I .25; makes no claim about dimensional comparison: the DC rows are report-only by David's decision, corrections prompted by r5 serving its redraft (DC rows, AT4 sign check; PROCESS section 10 departures decided by the project lead); adoptable only under post-exploration corrections; counterfactual expected NOT ADOPTED: C4 harm on the screen, DC3 near over its old band); AT4 judged by a sign check (David 3 Nov); H arms judged by the shift-gated match (David 3 Nov); sensitive to h30, h78: V8E6_VS6_within_ar, V8E_ach_to_value, V8F_EY4_within_r.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 42–46. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8f-r7 | v8f-r7 shift (SD) | v8f-r7 verdict | v8e5-null-r7h | v8e5-null-r7h shift (SD) | v8e5-null-r7h verdict | v8f-r7-msoff | v8f-r7-msoff shift (SD) | v8f-r7-msoff verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_quit [sealed] | ok | 0/5 | AT3_quit [sealed] (large move: reviewer looks; report only) | **harmed (count+other statistic)** |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok | 4/5 | AT4_r [sealed] | ok | 0/5 | AT4_r [sealed] | **harmed (count+other statistic)** |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +11.1 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +10.5 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +11.1 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +6.3 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +7.4 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +6.9 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 4/5 | G2_share@0.06 | 5/5 | G2_share -2.2 (edge) | ok | 5/5 | G2_share -2.1 (edge) | ok | 3/5 | G2_share -2.2 (edge) | ok |
| G3 | 3/5 | G3_value@-0.35 | 5/5 | G3_value -6.5 (edge) | ok | 5/5 | G3_value -7.6 (edge) | ok | 5/5 | G3_value -6.8 (edge) | ok |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 5/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 5/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LC | 3/5 | — | 3/5 | LC_rho [sealed] | ok | 3/5 | LC_rho [sealed] | ok | 3/5 | LC_rho [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.9 | ok | 5/5 | N1_high +0.1 | ok | 5/5 | N1_high -0.2 | ok |
| NW-h | 4/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| NW-i | 4/5 | NWi_wicked@1 | 3/5 | NWi_wicked -0.1 (edge) | ok | 2/5 | NWi_wicked +0.3 (edge) | ok | 4/5 | NWi_wicked -0.7 (edge) | ok |
| P1 | 5/5 | — | 4/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -9.0 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -6.8 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -8.1 (large move: reviewer looks; report only) | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 3/5 | P5_rich_pt@[sealed] | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok |
| PH | 4/5 | — | 4/5 | PH_supportive -0.6 | ok | 5/5 | PH_intrusive -1.2 | ok | 5/5 | PH_supportive -0.7 | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters +0.6 | ok | 5/5 | S1_harvesters +0.8 | ok | 5/5 | S1_harvesters +0.7 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio -0.1 | ok | 5/5 | TG_ratio +0.4 | ok | 5/5 | TG_ratio +0.1 | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): none; compared by verdict.

Report-only (pooled means; not counted):

| Statistic | base-r7h | v8f-r7 | v8e5-null-r7h | v8f-r7-msoff |
|---|---|---|---|---|
| V8E2_r_sc_pre_within | +0.720 | +0.388 | +0.439 | +0.393 |
| V8E5_EV1_sc_value_r | +0.778 | +0.530 | +0.322 | +0.529 |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value | -0.346 | -0.207 | -0.182 | -0.199 |
| C4S_bottom | +0.380 | +0.518 | +0.511 | +0.518 |
| C4S_gap | +0.228 | +0.090 | +0.094 | +0.090 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.180 | +0.246 | +0.230 | +0.240 |
| P13r_loss_over_gain | +0.154 | +0.171 | +0.165 | +0.170 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.010 | +0.013 | +0.011 | +0.009 |
| NWh_wicked_late | -0.010 | -0.008 | -0.009 | -0.010 |
| NWh_flat_late | +0.000 | -0.000 | -0.000 | -0.001 |
| PH_style_intrusive_r | -0.054 | -0.092 | -0.104 | -0.112 |
| LC_rho_cr_mid | +0.195 | +0.196 | +0.191 | +0.190 |

## Self-concept DC rows (report-only; David 4 Nov, option 1)

| Row | pooled | per seed | old band | in old band | re-stated band (blind review) | in re-stated |
|---|---|---|---|---|---|---|
| DC1_near | +0.062 | +0.047 +0.089 +0.087 +0.036 +0.052 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | -0.071 | -0.051 -0.099 -0.084 -0.051 -0.069 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | +0.133 | +0.098 +0.188 +0.171 +0.087 +0.121 | +0.04 to +0.22 | True | report-only | — |
| DC3_near_ratio | +0.147 | +0.111 +0.209 +0.206 +0.087 +0.121 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | -0.157 | -0.117 -0.205 -0.192 -0.117 -0.153 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | +0.246 | +0.245 +0.263 +0.243 +0.252 +0.226 | +0.15 to +0.55 | True | -0.05 to +0.15 | False |

**Counterfactual with the DC rows at their old bands (review B1):** Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.

## AT4 against both rules (report-only)

| Arm | AT4_r per seed | > 0 | in old band [sealed]-[sealed] |
|---|---|---|---|
| base | +0.089 +0.030 +0.076 +0.049 +0.057 | 5/5 | 3/5 |
| v8f-r7 | +0.059 +0.015 +0.051 +0.034 +0.034 | 5/5 | 2/5 |
| h30 | +0.057 -0.004 +0.055 +0.028 +0.043 | 4/5 | 2/5 |
| h78 | +0.050 -0.028 +0.042 +0.020 +0.043 | 4/5 | 1/5 |
| mindset off | -0.003 -0.052 -0.023 -0.003 -0.020 | 0/5 | 0/5 |

## Verdicts with the candidate-prompted corrections undone (report-only; pre-stated before r7 was read)

- #3 undone (DC rows calibrated on their old bands): **Verdict: PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.m
- #4 undone (AT4 on its old band .05-.20): **Verdict: PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.m
- #5 undone (H arms by the outcome match): **Verdict: PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.m
- #3, #4 and #5 all undone: **Verdict: PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.m
- DC1 and DC4 on the blind review's re-stated bands: **Verdict: NOT ADOPTED.**
