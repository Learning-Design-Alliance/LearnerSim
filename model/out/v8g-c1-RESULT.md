# v8g-c1 result

Carried (base re-run on 47–51, deciding harnesses): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LC, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8g-c1 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| AT5 | 3 | 0 |  | AT5_d edge-sitting, shift toward edge [sealed] SD;
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 4 | 4 |  |
| G3 | 5 | 5 |  |
| IL3 | 4 | 5 |  |
| KP-b | 5 | 4 |  |
| KP-g | 5 | 5 |  |
| LC | 3 | 3 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 3 | 0 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 5 | 5 |  |
| NW-i | 5 | 4 |  |
| P1 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| P5 | 3 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 3 | 5 |  | PH_intrusive edge-sitting, shift toward edge -0.9 SD;
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 47–51): V8E_r_value_beta 0.658; V8E_stab_value 0.635; V8E_C2_class_support 0.378; V8E_r_P_value_within_a70 0.260; V8F_EY4_within_r 0.379; V8E6_VS6_within_ar 0.208; V8E_ach_to_value 0.104; V8E2_r_sc_pre 0.390; V8E_r_value_pre 0.305; V8E5_effort_on_value_given_sc 0.283; V8E_r_effort_pre 0.299; V8F_TE1_r_effort_score 0.045 OUT; V8F_TE3_effort_given_sc 0.051; V8E4_PF2_value_direct 0.038; DV1_r_maths_verbal +0.188; BF1_context -0.161; BF2_ratio -0.396; DC1_near -0.009; DC4_near_minus_far +0.031; RE1 0.127; RE4_coef 0.538; RE4_r 0.612; RE2 0.068; P2-SC +0.247
Zero arms' harmed sets: {'psi .05': []} (same verdict as v8g-c1: True).
Matched arms (no-harm outcome must equal v8g-c1's): h30: harmed none (same), calibration flips none; h78: harmed none (same), calibration flips ['V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4, NW-h → **NOT ADOPTED**.

Harmed (registered / pre-review): none / none.
**Standing scorer's verdict (criteria 1-3 and the near-null patterns comparison; not the registered verdict): NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 47–51. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8g-c1 | v8g-c1 shift (SD) | v8g-c1 verdict | v8g-c1-psi05 | v8g-c1-psi05 shift (SD) | v8g-c1-psi05 verdict | v8e5-null-c1h | v8e5-null-c1h shift (SD) | v8e5-null-c1h verdict | v8g-c1-msoff | v8g-c1-msoff shift (SD) | v8g-c1-msoff verdict | v8g-c1-psi30 | v8g-c1-psi30 shift (SD) | v8g-c1-psi30 verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_quit [sealed] | ok | 5/5 | AT3_quit [sealed] | ok | 5/5 | AT3_quit [sealed] | ok | 0/5 | AT3_quit [sealed] (large move: reviewer looks; report only) | **harmed (count+other statistic)** | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 2/5 | AT4_r [sealed] (large move: reviewer looks; report only) | **harmed (count+other statistic)** | 5/5 | AT4_r [sealed] | ok |
| AT5 | 3/5 | AT5_d@[sealed] | 0/5 | AT5_d [sealed] (edge) | ok | 3/5 | AT5_d [sealed] (edge) | ok | 3/5 | AT5_d [sealed] (edge) | ok | 2/5 | AT5_d [sealed] (edge) | ok | 4/5 | AT5_d [sealed] (edge) | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +11.3 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +11.7 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +11.0 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +12.2 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto | 0/5 | C4S_bottom +11.7 (large move: reviewer looks; report only) | harmed (count+other statistic); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +4.2 | ok | 5/5 | EE1_top_over_bottom +4.9 | ok | 5/5 | EE1_top_over_bottom +5.1 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +5.1 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +5.4 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 4/5 | — | 4/5 | G2_partial [sealed] | ok | 4/5 | G2_partial [sealed] | ok | 5/5 | G2_partial [sealed] | ok | 3/5 | G2_partial [sealed] | ok | 5/5 | G2_partial [sealed] | ok |
| G3 | 5/5 | — | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok | 5/5 | G3_pap [sealed] | ok |
| IL3 | 4/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok | 4/5 | KPbT_weak_n [sealed] (large move: reviewer looks; report only) | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LC | 3/5 | — | 3/5 | LC_rho [sealed] | ok | 4/5 | LC_rho [sealed] | ok | 3/5 | LC_rho [sealed] | ok | 3/5 | LC_rho [sealed] | ok | 3/5 | LC_rho [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_high +0.3 | ok | 5/5 | N1_low -0.2 | ok | 5/5 | N1_high +0.7 | ok | 5/5 | N1_high +0.3 | ok | 5/5 | N1_high -0.2 | ok |
| N2 | 3/5 | N2_bottom@[sealed] | 0/5 | N2_bottom [sealed] (edge) | ok | 3/5 | N2_bottom [sealed] (edge) | ok | 3/5 | N2_bottom [sealed] (edge) | ok | 2/5 | N2_bottom [sealed] (edge) | ok | 3/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| NW-i | 5/5 | — | 4/5 | NWi_wicked -0.2 | ok | 4/5 | NWi_wicked +0.5 | ok | 5/5 | NWi_wicked -0.0 | ok | 4/5 | NWi_wicked +0.3 | ok | 4/5 | NWi_wicked +0.5 | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -6.2 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -6.4 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -4.8 | ok | 5/5 | P13_summer_loss -6.4 (large move: reviewer looks; report only) | ok | 5/5 | P13_summer_loss -6.4 (large move: reviewer looks; report only) | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 3/5 | P5_rich_pt@[sealed] | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok |
| PH | 3/5 | PH_intrusive@-1e-09 | 5/5 | PH_intrusive -0.9 (edge) | ok | 5/5 | PH_intrusive -0.7 (edge) | ok | 5/5 | PH_intrusive -0.5 (edge) | ok | 5/5 | PH_intrusive -0.6 (edge) | ok | 5/5 | PH_intrusive -0.8 (edge) | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.0 | ok | 5/5 | S1_harvesters -0.3 | ok | 5/5 | S1_harvesters -0.1 | ok | 5/5 | S1_harvesters +0.1 | ok | 5/5 | S1_harvesters -0.2 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): psi .05: no-harm same, harmed set same, counted same, deciding falsifiers same; compared by verdict+calibration.

Report-only (pooled means; not counted):

| Statistic | base-c1h | v8g-c1 | v8g-c1-psi05 | v8e5-null-c1h | v8g-c1-msoff | v8g-c1-psi30 |
|---|---|---|---|---|---|---|
| V8E2_r_sc_pre_within | +0.722 | +0.394 | +0.399 | +0.421 | +0.383 | +0.390 |
| V8E5_EV1_sc_value_r | +0.784 | +0.552 | +0.555 | +0.335 | +0.552 | +0.537 |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value | -0.331 | -0.221 | -0.221 | -0.178 | -0.224 | -0.204 |
| C4S_bottom | +0.360 | +0.499 | +0.503 | +0.494 | +0.509 | +0.503 |
| C4S_gap | +0.249 | +0.102 | +0.104 | +0.106 | +0.096 | +0.097 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.178 | +0.246 | +0.248 | +0.231 | +0.248 | +0.249 |
| P13r_loss_over_gain | +0.155 | +0.171 | +0.172 | +0.167 | +0.172 | +0.171 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.007 | +0.011 | +0.009 | +0.010 | +0.008 | +0.008 |
| NWh_wicked_late | -0.010 | -0.010 | -0.010 | -0.007 | -0.011 | -0.011 |
| NWh_flat_late | +0.000 | -0.000 | +0.000 | +0.000 | +0.000 | +0.001 |
| PH_style_intrusive_r | -0.040 | -0.114 | -0.080 | -0.087 | -0.087 | -0.097 |
| LC_rho_cr_mid | +0.196 | +0.178 | +0.174 | +0.174 | +0.180 | +0.184 |

## Near-null arm (psi .05): self-concept rows on its own runs (decides): all in band

DV1_r_maths_verbal +0.180; BF1_context -0.149; BF2_ratio -0.371; DC1_near +0.016; DC4_near_minus_far +0.071; RE1 +0.129; RE4_coef +0.538; RE4_r +0.611; RE2 +0.062; P2-SC +0.243

## Self-concept DC rows (DC1, DC4 decide on the latent readout; the rest report-only)

Old bands were set on the observed readout; on latent rows the "in old" column is information only.

| Row | readout | pooled | per seed | old band | in old | re-stated band | in re-stated |
|---|---|---|---|---|---|---|---|
| DC1_near | latent | -0.009 | +0.027 -0.016 -0.001 -0.053 -0.003 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC1_near | observed | -0.008 | +0.010 -0.017 +0.016 -0.039 -0.012 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | latent | -0.042 | -0.037 -0.048 -0.082 -0.014 -0.028 | -0.15 to -0.03 | True | report-only | — |
| DC2_far | observed | -0.039 | -0.033 -0.040 -0.087 -0.020 -0.016 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | latent | +0.033 | +0.064 +0.032 +0.081 -0.038 +0.025 | +0.04 to +0.22 | False | report-only | — |
| DC2_gap | observed | +0.031 | +0.043 +0.023 +0.103 -0.019 +0.004 | +0.04 to +0.22 | False | report-only | — |
| DC3_near_ratio | latent | -0.017 | +0.058 -0.027 -0.001 -0.106 -0.006 | -0.05 to +0.15 | True | report-only | — |
| DC3_near_ratio | observed | -0.016 | +0.027 -0.033 +0.032 -0.083 -0.023 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | latent | -0.080 | -0.078 -0.093 -0.148 -0.027 -0.056 | -0.25 to -0.05 | True | report-only | — |
| DC3_far_ratio | observed | -0.081 | -0.075 -0.083 -0.169 -0.041 -0.034 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | latent | +0.031 | +0.059 +0.020 +0.032 +0.020 +0.023 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |
| DC4_near_minus_far | observed | +0.030 | +0.071 +0.024 +0.030 +0.013 +0.010 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |

## AT4 against both rules (report-only)

| Arm | AT4_r per seed | > 0 | in old band [sealed]-[sealed] |
|---|---|---|---|
| base | +0.080 +0.098 +0.082 +0.082 +0.058 | 5/5 | 5/5 |
| v8g-c1 | +0.054 +0.065 +0.077 +0.045 +0.020 | 5/5 | 3/5 |
| h30 | +0.054 +0.044 +0.049 +0.029 +0.027 | 5/5 | 1/5 |
| h78 | +0.008 +0.060 +0.066 +0.065 +0.031 | 5/5 | 3/5 |
| mindset off | +0.016 -0.004 +0.034 -0.012 -0.017 | 2/5 | 0/5 |
| r7 stack (psi .30) | +0.053 +0.039 +0.067 +0.041 +0.042 | 5/5 | 2/5 |

## Counterfactuals (report-only; pre-stated before c1 was read)

- #3 undone (all six DC rows calibrated on their old bands): **Verdict: NOT ADOPTED.**
- #4 undone (AT4 on its old band .05-.20): **Verdict: NOT ADOPTED.**
- #5 undone (H arms by the outcome match): **Verdict: NOT ADOPTED.**
- #3, #4 and #5 all undone: **Verdict: NOT ADOPTED.**
- DC1 and DC4 on the observed readout: **Verdict: NOT ADOPTED.**
- shift-gated match at k 1.5 (superseded): **Verdict: NOT ADOPTED.**
- the r7 stack (psi .30) under this rubric, criteria 1-2 only (no H arms at psi .30): **Verdict: NOT ADOPTED.**

**Registered verdict (standing scorer and the near-null arm's self-concept rows): NOT ADOPTED.**
