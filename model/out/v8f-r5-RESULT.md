# v8f-r5 result

Carried (base re-run on 32–36, deciding harnesses): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8f-r5 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 3 |  |
| AT5 | 4 | 2 |  | AT5_d edge-sitting, shift toward edge [sealed] SD;
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 5 | 4 |  |
| IL3 | 4 | 4 |  |
| KP-b | 5 | 3 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 4 | 1 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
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

Calibration replication (pooled 32–36): V8E_r_value_beta 0.632; V8E_stab_value 0.600; V8E_C2_class_support 0.432; V8E_r_P_value_within_a70 0.251; V8F_EY4_within_r 0.362; V8E6_VS6_within_ar 0.191; V8E_ach_to_value 0.116; V8E2_r_sc_pre 0.379; V8E_r_value_pre 0.285; V8E5_effort_on_value_given_sc 0.270; V8E_r_effort_pre 0.285; V8F_TE1_r_effort_score 0.081; V8F_TE3_effort_given_sc 0.079; V8E4_PF2_value_direct 0.026; DV1_r_maths_verbal +0.218; BF1_context -0.196; BF2_ratio -0.464; RE1 0.118; RE4_coef 0.526; RE4_r 0.599; RE2 0.068; P2-SC +0.242
Matched arms (no-harm outcome must equal v8f-r5's): h30: harmed none (same), calibration flips ['V8E5_effort_on_value_given_sc']; h78: harmed ['AT4'] (DIFFERS), calibration flips ['V8E6_VS6_within_ar', 'V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.

Harmed (registered / pre-review): none / none.
**Verdict: NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 32–36. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8f-r5 | v8f-r5 shift (SD) | v8f-r5 verdict | v8e5-null-r5h | v8e5-null-r5h shift (SD) | v8e5-null-r5h verdict |
|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 3/5 | AT4_r [sealed] | ok | 2/5 | AT4_r [sealed] | **harmed (count+other statistic)** |
| AT5 | 4/5 | AT5_d@[sealed] | 2/5 | AT5_d [sealed] (edge) | ok | 4/5 | AT5_d [sealed] (edge) | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_gap +14.1 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_gap +13.9 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +6.2 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +5.2 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 5/5 | — | 4/5 | G2_partial [sealed] | ok | 4/5 | G2_partial [sealed] | ok |
| IL3 | 4/5 | — | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 3/5 | KPbT_weak_e +2.7 | ok | 2/5 | KPbT_weak_e +2.7 | harmed (count+other statistic); not credited: no veto |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.3 | ok | 5/5 | N1_high +0.1 | ok |
| N2 | 4/5 | N2_bottom@[sealed] | 1/5 | N2_bottom [sealed] (edge) | ok | 1/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| NW-i | 4/5 | — | 5/5 | NWi_wicked -0.1 | ok | 5/5 | NWi_wicked -0.4 | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -18.5 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -14.5 (large move: reviewer looks; report only) | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 5/5 | — | 5/5 | P5_item_repeat +3.0 | ok | 5/5 | P5_item_repeat +2.6 | ok |
| PH | 5/5 | — | 5/5 | PH_supportive -1.1 | ok | 5/5 | PH_supportive -1.7 | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.2 | ok | 5/5 | S1_harvesters +0.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): none; compared by verdict.

Report-only (pooled means; not counted):

| Statistic | base-r5h | v8f-r5 | v8e5-null-r5h |
|---|---|---|---|
| V8E2_r_sc_pre_within | +0.719 | +0.384 | +0.420 |
| V8E5_EV1_sc_value_r | +0.778 | +0.520 | +0.325 |
| AT3_beta | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] |
| G3_value | -0.344 | -0.199 | -0.189 |
| C4S_bottom | +0.359 | +0.500 | +0.493 |
| C4S_gap | +0.260 | +0.112 | +0.115 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.172 | +0.237 | +0.223 |
| P13r_loss_over_gain | +0.155 | +0.170 | +0.165 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.011 | +0.012 | +0.010 |
| NWh_wicked_late | -0.007 | -0.009 | -0.010 |
| NWh_flat_late | +0.001 | +0.001 | +0.001 |
| PH_style_intrusive_r | -0.046 | -0.112 | -0.112 |
| LC_rho_cr_mid | +0.172 | +0.170 | +0.165 |

## Self-concept DC rows (report-only; David 4 Nov, option 1)

| Row | pooled | per seed | old band | in old band | re-stated band (blind review) | in re-stated |
|---|---|---|---|---|---|---|
| DC1_near | +0.055 | +0.051 +0.037 +0.047 +0.056 +0.086 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | -0.046 | -0.048 -0.026 -0.036 -0.048 -0.073 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | +0.101 | +0.098 +0.063 +0.082 +0.104 +0.158 | +0.04 to +0.22 | True | report-only | — |
| DC3_near_ratio | +0.129 | +0.109 +0.088 +0.125 +0.128 +0.193 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | -0.103 | -0.104 -0.058 -0.080 -0.109 -0.163 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | +0.217 | +0.216 +0.217 +0.206 +0.228 +0.217 | +0.15 to +0.55 | True | -0.05 to +0.15 | False |

**Counterfactual with the DC rows at their old bands (review B1):** Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4 → **NOT ADOPTED**.
