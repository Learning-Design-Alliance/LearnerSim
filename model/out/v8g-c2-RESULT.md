# v8g-c2 result

Carried (base re-run on 52–56, deciding harnesses): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8g-c2 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| AT5 | 3 | 2 | **yes** |
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 4 | 4 |  |
| G3 | 3 | 5 |  | G3_value edge-sitting, shift toward edge -2.9 SD;
| IL3 | 5 | 5 |  |
| KP-b | 5 | 4 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| NW-h | 5 | 5 |  |
| NW-i | 4 | 5 |  | NWi_wicked edge-sitting, shift toward edge -0.0 SD;
| P1 | 5 | 5 |  |
| P11 | 4 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| P5 | 4 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 4 | 5 |  |
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 52–56): V8E_r_value_beta 0.658; V8E_stab_value 0.635; V8E_C2_class_support 0.497; V8E_r_P_value_within_a70 0.262; V8F_EY4_within_r 0.378; V8E6_VS6_within_ar 0.206; V8E_ach_to_value 0.104; V8E2_r_sc_pre 0.364; V8E_r_value_pre 0.291; V8E5_effort_on_value_given_sc 0.275; V8E_r_effort_pre 0.275; V8F_TE1_r_effort_score 0.113; V8F_TE3_effort_given_sc 0.115; V8E4_PF2_value_direct 0.034; DV1_r_maths_verbal +0.181; BF1_context -0.191; BF2_ratio -0.471; DC1_near +0.007; DC4_near_minus_far +0.034; RE1 0.118; RE4_coef 0.542; RE4_r 0.610; RE2 0.062; P2-SC +0.244
Zero arms' harmed sets: {'psi .05': ['AT5']} (same verdict as v8g-c2: True).
Matched arms (no-harm outcome must equal v8g-c2's): h30: harmed ['AT5'] (same), calibration flips none; h78: harmed none (same; gated: [{'pattern': 'AT5', 'counts': False, 'stat': 'AT5_d', 'shift_sd': [sealed]}]), calibration flips ['V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed AT5, C4 → **NOT ADOPTED**.

Harmed (registered / pre-review): AT5 / none.
**Standing scorer's verdict (criteria 1-3 and the near-null patterns comparison; not the registered verdict): NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 52–56. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8g-c2 | v8g-c2 shift (SD) | v8g-c2 verdict | v8g-c2-psi05 | v8g-c2-psi05 shift (SD) | v8g-c2-psi05 verdict | v8e5-null-c2h | v8e5-null-c2h shift (SD) | v8e5-null-c2h verdict | v8g-c2-msoff | v8g-c2-msoff shift (SD) | v8g-c2-msoff verdict | v8g-c2-psi30 | v8g-c2-psi30 shift (SD) | v8g-c2-psi30 verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_beta [sealed] | ok | 4/5 | AT3_beta [sealed] | ok | 0/5 | AT3_beta [sealed] | **harmed (count+other statistic)** | 5/5 | AT3_beta [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 2/5 | AT4_r [sealed] | **harmed (count+other statistic)** | 5/5 | AT4_r [sealed] | ok |
| AT5 | 3/5 | — | 2/5 | AT5_d [sealed] | **harmed (count)** | 2/5 | AT5_d [sealed] | **harmed (count)** | 3/5 | AT5_d [sealed] | ok | 3/5 | AT5_d [sealed] | ok | 4/5 | AT5_d [sealed] | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +18.4 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +19.0 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +17.6 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +19.9 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +19.3 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +3.6 | ok | 5/5 | EE1_top_over_bottom +4.3 | ok | 5/5 | EE1_top_over_bottom +4.1 | ok | 5/5 | EE1_top_over_bottom +3.9 | ok | 5/5 | EE1_top_over_bottom +3.9 | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 4/5 | — | 4/5 | G2_partial [sealed] | ok | 3/5 | G2_partial [sealed] | ok | 4/5 | G2_partial [sealed] | ok | 4/5 | G2_partial [sealed] | ok | 5/5 | G2_partial [sealed] | ok |
| G3 | 3/5 | G3_value@-0.35 | 5/5 | G3_value -2.9 (edge) | ok | 5/5 | G3_value -3.0 (edge) | ok | 5/5 | G3_value -4.1 (edge) | ok | 5/5 | G3_value -2.7 (edge) | ok | 4/5 | G3_value -3.5 (edge) | ok |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 4/5 | KPbT_weak_e +2.2 | ok | 4/5 | KPbT_weak_e +2.2 | ok | 4/5 | KPbT_weak_e +2.1 | ok | 4/5 | KPbT_weak_e +2.3 | ok | 4/5 | KPbT_weak_e +2.3 | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.1 | ok | 5/5 | N1_low +0.0 | ok | 5/5 | N1_high +0.2 | ok | 5/5 | N1_low +0.1 | ok | 5/5 | N1_low +0.0 | ok |
| NW-h | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok |
| NW-i | 4/5 | NWi_wicked@1 | 5/5 | NWi_wicked -0.0 (edge) | ok | 5/5 | NWi_wicked -0.2 (edge) | ok | 4/5 | NWi_wicked +0.2 (edge) | ok | 5/5 | NWi_wicked +0.1 (edge) | ok | 4/5 | NWi_wicked -0.2 (edge) | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 4/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 4/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -3.7 | ok | 5/5 | P13_summer_loss -4.0 | ok | 5/5 | P13_summer_loss -2.7 | ok | 5/5 | P13_summer_loss -3.9 | ok | 5/5 | P13_summer_loss -3.2 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 4/5 | P5_rich_pt@[sealed] | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok |
| PH | 4/5 | — | 5/5 | PH_supportive -1.1 | ok | 5/5 | PH_supportive -0.7 | ok | 5/5 | PH_supportive -0.7 | ok | 5/5 | PH_supportive -0.8 | ok | 5/5 | PH_supportive -1.0 | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters +0.2 | ok | 5/5 | S1_harvesters -0.3 | ok | 5/5 | S1_harvesters -0.3 | ok | 5/5 | S1_harvesters -0.4 | ok | 5/5 | S1_harvesters -0.5 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): psi .05: no-harm same, harmed set same, counted same, deciding falsifiers same; compared by verdict+calibration.

Report-only (pooled means; not counted):

| Statistic | base-c2h | v8g-c2 | v8g-c2-psi05 | v8e5-null-c2h | v8g-c2-msoff | v8g-c2-psi30 |
|---|---|---|---|---|---|---|
| V8E2_r_sc_pre_within | +0.717 | +0.371 | +0.380 | +0.422 | +0.364 | +0.380 |
| V8E5_EV1_sc_value_r | +0.779 | +0.532 | +0.534 | +0.344 | +0.528 | +0.523 |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value | -0.332 | -0.223 | -0.221 | -0.177 | -0.230 | -0.202 |
| C4S_bottom | +0.345 | +0.490 | +0.495 | +0.483 | +0.502 | +0.497 |
| C4S_gap | +0.260 | +0.116 | +0.112 | +0.117 | +0.103 | +0.107 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.173 | +0.239 | +0.244 | +0.222 | +0.243 | +0.231 |
| P13r_loss_over_gain | +0.152 | +0.166 | +0.165 | +0.162 | +0.166 | +0.165 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.011 | +0.011 | +0.011 | +0.010 | +0.010 | +0.011 |
| NWh_wicked_late | -0.010 | -0.007 | -0.009 | -0.010 | -0.007 | -0.007 |
| NWh_flat_late | -0.000 | -0.000 | +0.001 | -0.000 | -0.000 | +0.001 |
| PH_style_intrusive_r | -0.024 | -0.107 | -0.095 | -0.111 | -0.074 | -0.115 |
| LC_rho_cr_mid | +0.187 | +0.171 | +0.171 | +0.174 | +0.171 | +0.172 |

## Near-null arm (psi .05): self-concept rows on its own runs (decides): all in band

DV1_r_maths_verbal +0.185; BF1_context -0.200; BF2_ratio -0.492; DC1_near +0.025; DC4_near_minus_far +0.069; RE1 +0.118; RE4_coef +0.540; RE4_r +0.610; RE2 +0.065; P2-SC +0.244

## Self-concept DC rows (DC1, DC4 decide on the latent readout; the rest report-only)

Old bands were set on the observed readout; on latent rows the "in old" column is information only.

| Row | readout | pooled | per seed | old band | in old | re-stated band | in re-stated |
|---|---|---|---|---|---|---|---|
| DC1_near | latent | +0.007 | +0.004 +0.011 +0.046 -0.020 -0.004 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC1_near | observed | +0.005 | +0.010 -0.001 +0.051 -0.027 -0.006 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | latent | -0.053 | -0.038 -0.067 -0.055 -0.062 -0.042 | -0.15 to -0.03 | True | report-only | — |
| DC2_far | observed | -0.046 | -0.044 -0.052 -0.044 -0.052 -0.039 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | latent | +0.060 | +0.043 +0.078 +0.100 +0.043 +0.037 | +0.04 to +0.22 | True | report-only | — |
| DC2_gap | observed | +0.052 | +0.054 +0.051 +0.096 +0.025 +0.033 | +0.04 to +0.22 | True | report-only | — |
| DC3_near_ratio | latent | +0.017 | +0.012 +0.018 +0.094 -0.036 -0.006 | -0.05 to +0.15 | True | report-only | — |
| DC3_near_ratio | observed | +0.015 | +0.024 -0.006 +0.119 -0.052 -0.011 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | latent | -0.102 | -0.084 -0.122 -0.109 -0.110 -0.085 | -0.25 to -0.05 | True | report-only | — |
| DC3_far_ratio | observed | -0.098 | -0.101 -0.106 -0.099 -0.101 -0.083 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | latent | +0.034 | +0.027 +0.024 +0.063 +0.022 +0.036 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |
| DC4_near_minus_far | observed | +0.033 | +0.037 +0.010 +0.053 +0.022 +0.043 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |

## AT4 against both rules (report-only)

| Arm | AT4_r per seed | > 0 | in old band [sealed]-[sealed] |
|---|---|---|---|
| base | +0.136 +0.055 +0.054 +0.101 +0.071 | 5/5 | 5/5 |
| v8g-c2 | +0.107 +0.023 +0.010 +0.092 +0.032 | 5/5 | 2/5 |
| h30 | +0.113 +0.017 +0.004 +0.078 +0.051 | 5/5 | 3/5 |
| h78 | +0.107 +0.028 +0.033 +0.054 +0.039 | 5/5 | 2/5 |
| mindset off | +0.064 -0.017 -0.027 +0.035 -0.003 | 2/5 | 1/5 |
| r7 stack (psi .30) | +0.113 +0.004 +0.042 +0.066 +0.044 | 5/5 | 2/5 |

## Counterfactuals (report-only; pre-stated before c2 was read)

- #3 undone (all six DC rows calibrated on their old bands): **Verdict: NOT ADOPTED.**
- #4 undone (AT4 on its old band .05-.20): **Verdict: NOT ADOPTED.**
- #5 undone (H arms by the outcome match): **Verdict: NOT ADOPTED.**
- #3, #4 and #5 all undone: **Verdict: NOT ADOPTED.**
- DC1 and DC4 on the observed readout: **Verdict: NOT ADOPTED.**
- shift-gated match at k 1.5 (superseded): **Verdict: NOT ADOPTED.**
- the r7 stack (psi .30) under this rubric, criteria 1-2 only (no H arms at psi .30): **Verdict: NOT ADOPTED.**

**Registered verdict (standing scorer and the near-null arm's self-concept rows): NOT ADOPTED.**
