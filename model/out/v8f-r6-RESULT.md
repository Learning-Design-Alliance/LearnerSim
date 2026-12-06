# v8f-r6 result

Carried (base re-run on 37–41, deciding harnesses): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8f-r6 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| AT5 | 3 | 3 |  |
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 3 | 5 |  | G2_share edge-sitting, shift toward edge -1.3 SD;
| G3 | 5 | 5 |  |
| IL3 | 4 | 4 |  |
| KP-b | 5 | 3 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 4 | 5 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 5 | 5 |  |
| NW-i | 4 | 5 |  |
| P1 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| P5 | 5 | 5 |  |
| PH | 5 | 5 |  |
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 37–41): V8E_r_value_beta 0.643; V8E_stab_value 0.601; V8E_C2_class_support 0.351; V8E_r_P_value_within_a70 0.254; V8F_EY4_within_r 0.363; V8E6_VS6_within_ar 0.197; V8E_ach_to_value 0.124; V8E2_r_sc_pre 0.381; V8E_r_value_pre 0.269; V8E5_effort_on_value_given_sc 0.267; V8E_r_effort_pre 0.263; V8F_TE1_r_effort_score 0.076; V8F_TE3_effort_given_sc 0.073; V8E4_PF2_value_direct 0.018; DV1_r_maths_verbal +0.203; BF1_context -0.180; BF2_ratio -0.445; RE1 0.121; RE4_coef 0.545; RE4_r 0.614; RE2 0.061; P2-SC +0.244
Matched arms (no-harm outcome must equal v8f-r6's): h30: harmed ['AT5', 'G2'] (DIFFERS), calibration flips none; h78: harmed ['AT5'] (DIFFERS), calibration flips ['V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.

Harmed (registered / pre-review): none / none.
**Verdict: NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 37–41. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8f-r6 | v8f-r6 shift (SD) | v8f-r6 verdict | v8e5-null-r6h | v8e5-null-r6h shift (SD) | v8e5-null-r6h verdict | v8f-r6-msoff | v8f-r6-msoff shift (SD) | v8f-r6-msoff verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_beta [sealed] | ok | 0/5 | AT3_quit [sealed] (large move: reviewer looks; report only) | **harmed (count+other statistic)** |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok | 4/5 | AT4_r [sealed] | ok | 2/5 | AT4_r [sealed] | **harmed (count+other statistic)** |
| AT5 | 3/5 | — | 3/5 | AT5_d [sealed] | ok | 1/5 | AT5_d [sealed] | **harmed (count)** | 1/5 | AT5_d [sealed] | **harmed (count)** |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +12.0 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +11.5 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +12.5 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +8.0 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +7.7 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +7.7 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 3/5 | G2_share@0.06 | 5/5 | G2_share -1.3 (edge) | ok | 5/5 | G2_share -1.4 (edge) | ok | 5/5 | G2_share -1.2 (edge) | ok |
| G3 | 5/5 | — | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok |
| IL3 | 4/5 | — | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 3/5 | KPbT_weak_n [sealed] | ok | 4/5 | KPbT_weak_n [sealed] | ok | 4/5 | KPbT_weak_n [sealed] | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_high +0.1 | ok | 5/5 | N1_high +0.0 | ok | 5/5 | N1_low +0.6 | ok |
| N2 | 4/5 | N2_bottom@[sealed] | 5/5 | N2_bottom [sealed] (edge) | ok | 3/5 | N2_bottom [sealed] (edge) | ok | 2/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| NW-i | 4/5 | — | 5/5 | NWi_wicked -0.6 | ok | 4/5 | NWi_wicked -0.9 | ok | 5/5 | NWi_wicked -1.0 | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -4.4 | ok | 5/5 | P13_summer_loss -3.0 | ok | 5/5 | P13_summer_loss -3.4 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 5/5 | — | 5/5 | P5_item_repeat +3.1 | ok | 5/5 | P5_item_repeat +2.6 | ok | 5/5 | P5_item_repeat +3.4 | ok |
| PH | 5/5 | — | 5/5 | PH_supportive -1.7 | ok | 5/5 | PH_supportive -0.8 | ok | 5/5 | PH_intrusive -1.5 | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters +0.1 | ok | 5/5 | S1_harvesters -0.1 | ok | 5/5 | S1_harvesters -0.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio +0.9 | ok | 5/5 | TG_ratio +0.6 | ok | 5/5 | TG_ratio +0.5 | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): none; compared by verdict.

Report-only (pooled means; not counted):

| Statistic | base-r6h | v8f-r6 | v8e5-null-r6h | v8f-r6-msoff |
|---|---|---|---|---|
| V8E2_r_sc_pre_within | +0.719 | +0.383 | +0.425 | +0.391 |
| V8E5_EV1_sc_value_r | +0.780 | +0.523 | +0.321 | +0.524 |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value | -0.331 | -0.213 | -0.171 | -0.219 |
| C4S_bottom | +0.363 | +0.509 | +0.503 | +0.516 |
| C4S_gap | +0.225 | +0.091 | +0.091 | +0.083 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.173 | +0.256 | +0.231 | +0.237 |
| P13r_loss_over_gain | +0.155 | +0.172 | +0.167 | +0.171 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.011 | +0.008 | +0.012 | +0.009 |
| NWh_wicked_late | -0.011 | -0.010 | -0.008 | -0.011 |
| NWh_flat_late | -0.000 | -0.000 | -0.000 | +0.000 |
| PH_style_intrusive_r | -0.035 | -0.118 | -0.100 | -0.124 |
| LC_rho_cr_mid | +0.174 | +0.180 | +0.180 | +0.170 |

## Self-concept DC rows (report-only; David 4 Nov, option 1)

| Row | pooled | per seed | old band | in old band | re-stated band (blind review) | in re-stated |
|---|---|---|---|---|---|---|
| DC1_near | +0.059 | +0.037 +0.036 +0.100 +0.060 +0.063 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | -0.060 | -0.039 -0.057 -0.062 -0.066 -0.078 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | +0.119 | +0.076 +0.094 +0.161 +0.125 +0.141 | +0.04 to +0.22 | True | report-only | — |
| DC3_near_ratio | +0.141 | +0.088 +0.092 +0.247 +0.143 +0.133 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | -0.129 | -0.086 -0.119 -0.149 -0.134 -0.157 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | +0.236 | +0.233 +0.227 +0.219 +0.253 +0.247 | +0.15 to +0.55 | True | -0.05 to +0.15 | False |

**Counterfactual with the DC rows at their old bands (review B1):** Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.

## AT4 against both rules (report-only)

| Arm | AT4_r per seed | > 0 | in old band [sealed]-[sealed] |
|---|---|---|---|
| base | +0.078 +0.095 +0.035 +0.075 +0.093 | 5/5 | 4/5 |
| v8f-r6 | +0.072 +0.035 +0.003 +0.012 +0.071 | 5/5 | 2/5 |
| h30 | +0.056 +0.035 +0.014 +0.035 +0.074 | 5/5 | 2/5 |
| h78 | +0.060 +0.016 -0.000 +0.028 +0.058 | 4/5 | 2/5 |
| mindset off | +0.046 +0.005 -0.053 -0.003 -0.010 | 2/5 | 0/5 |
