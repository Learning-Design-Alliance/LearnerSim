# v8g-c3 result

Carried (pooled harm reference harm-reference.json: base re-runs base-r5h 32–36, base-r6h 37–41, base-r7h 42–46, base-c1h 47–51, base-c2h 52–56, passes on >= 50% of 25 seeds; deciding harnesses): AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11, P13, P3, P5, PH, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8g-c3 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 5 |  |
| AT5 | 2 | 0 |  | AT5_d edge-sitting, shift toward edge [sealed] SD; AT5_bottom-AT5_top edge-sitting, shift toward edge +0.5 SD;
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 3 | 3 | **yes** |
| G3 | 4 | 5 |  | G3_value edge-sitting, shift toward edge -3.6 SD;
| IL3 | 5 | 5 |  |
| KP-b | 5 | 3 | **yes** |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 4 | 3 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 5 | 5 |  |
| NW-i | 5 | 5 |  | NWi_wicked edge-sitting, shift toward edge -0.6 SD;
| P1 | 5 | 5 |  |
| P11 | 4 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| P5 | 5 | 5 |  | P5_rich_pt edge-sitting, shift toward edge [sealed] SD;
| PH | 5 | 5 |  | PH_style_intrusive_r edge-sitting, shift toward edge -1.3 SD;
| PS4 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 57–61): V8E_r_value_beta 0.663; V8E_stab_value 0.633; V8E_C2_class_support 0.384; V8E_r_P_value_within_a70 0.248; V8F_EY4_within_r 0.373; V8E6_VS6_within_ar 0.193; V8E_ach_to_value 0.110; V8E2_r_sc_pre 0.382; V8E_r_value_pre 0.321 OUT; V8E5_effort_on_value_given_sc 0.296; V8E_r_effort_pre 0.284; V8F_TE1_r_effort_score 0.110; V8F_TE3_effort_given_sc 0.102; V8E4_PF2_value_direct 0.038; DV1_r_maths_verbal +0.205; BF1_context -0.169; BF2_ratio -0.413; DC1_near -0.001; DC4_near_minus_far +0.024; RE1 0.123; RE4_coef 0.531; RE4_r 0.603; RE2 0.065; P2-SC +0.236
Zero arms' harmed sets: {'psi .05': []} (same verdict as v8g-c3: False).
Matched arms (no-harm outcome must equal v8g-c3's): h30: harmed none (same; gated: [{'pattern': 'G2', 'counts': False, 'stat': 'G2_partial', 'shift_sd': [sealed]}]), calibration flips none; h78: harmed ['G2'] (same), calibration flips ['V8E_r_value_pre', 'V8F_EY4_within_r'].
Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed C4, G2, KP-b → **NOT ADOPTED**.

Harmed (registered / pre-review): G2 / none.
**Standing scorer's verdict (criteria 1-3 and the near-null patterns comparison; not the registered verdict): NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 57–61. Gated rule: harmed if, on any statistic its pass rule reads (bands, orderings and thresholds), the paired shift toward a finite band edge exceeds 1.5 SDs (max of the pooled reference base SD and the paired-difference SD) and the arm's pooled mean ends within 1 reference SD of that edge or past it (a statistic with reference SD 0: the arm's pooled mean past the edge); a pattern with no gate statistic (P11) is harmed by count (base > 2 and arm <= 2 of 5). Carried and edge-sitting (base) from the pooled reference. Shift: the largest shift toward any edge.

| Pattern | Base | Edge-sitting (base) | v8g-c3 | v8g-c3 shift (SD) | v8g-c3 verdict | v8g-c3-psi05 | v8g-c3-psi05 shift (SD) | v8g-c3-psi05 verdict | v8e5-null-c3h | v8e5-null-c3h shift (SD) | v8e5-null-c3h verdict | v8g-c3-msoff | v8g-c3-msoff shift (SD) | v8g-c3-msoff verdict | v8g-c3-psi30 | v8g-c3-psi30 shift (SD) | v8g-c3-psi30 verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_beta [sealed] | ok | 5/5 | AT3_beta [sealed] | ok | 0/5 | AT3_quit [sealed] (large move: reviewer looks; report only) | **harmed (gate)** | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 5/5 | AT4_r [sealed] | ok | 3/5 | AT4_r [sealed] | **harmed (gate)** | 5/5 | AT4_r [sealed] | ok |
| AT5 | 2/5 | AT5_d@[sealed], AT5_bottom-AT5_top@0 | 0/5 | AT5_bottom-AT5_top [sealed] (edge) | ok | 3/5 | AT5_bottom-AT5_top -0.0 (edge) | ok | 2/5 | AT5_bottom-AT5_top +0.1 (edge) | ok | 1/5 | AT5_bottom-AT5_top +0.3 (edge) | ok | 2/5 | AT5_bottom-AT5_top +0.0 (edge) | ok |
| B2r | 5/5 | — | 5/5 | B2r_peer +0.8 | ok | 5/5 | B2r_peer +0.8 | ok | 5/5 | B2r_peer +0.7 | ok | 5/5 | B2r_peer +0.6 | ok | 5/5 | B2r_peer +0.7 | ok |
| C4 | 5/5 | — | 0/5 | C4S_bottom +8.4 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto | 0/5 | C4S_bottom +8.3 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto | 0/5 | C4S_bottom +7.1 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto | 0/5 | C4S_bottom +8.3 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto | 0/5 | C4S_bottom +8.5 (large move: reviewer looks; report only) | harmed (gate); not credited: no veto |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +3.5 | ok | 5/5 | EE1_top_over_bottom +2.6 | ok | 5/5 | EE1_top_over_bottom +3.7 | ok | 5/5 | EE1_top_over_bottom +4.6 | ok | 5/5 | EE1_top_over_bottom +4.2 | ok |
| EE3 | 5/5 | — | 5/5 | EE3_popular-EE3_other +0.1 | ok | 5/5 | EE3_popular-EE3_other -0.3 | ok | 5/5 | EE3_popular-EE3_other -0.1 | ok | 5/5 | EE3_popular-EE3_other -0.1 | ok | 5/5 | EE3_popular-EE3_other +0.1 | ok |
| G2 | 3/5 | — | 3/5 | G2_share +2.4 | **harmed (gate)** | 4/5 | G2_share [sealed] | ok | 5/5 | G2_share [sealed] | ok | 4/5 | G2_share [sealed] | ok | 2/5 | G2_partial [sealed] | **harmed (gate)** |
| G3 | 4/5 | G3_value@-0.35 | 5/5 | G3_value -3.6 (edge) | ok | 5/5 | G3_value -3.1 (edge) | ok | 5/5 | G3_value -5.6 (edge) | ok | 5/5 | G3_value -2.8 (edge) | ok | 5/5 | G3_value -4.0 (edge) | ok |
| IL3 | 5/5 | — | 5/5 | IL3_high-IL3_low -0.2 | ok | 5/5 | IL3_high-IL3_low -0.3 | ok | 5/5 | IL3_high-IL3_low -0.2 | ok | 5/5 | IL3_high-IL3_low -0.1 | ok | 5/5 | IL3_high-IL3_low -0.2 | ok |
| KP-b | 5/5 | — | 3/5 | KPbT_weak_n [sealed] | harmed (gate); not credited: no veto | 3/5 | KPbT_weak_n [sealed] | harmed (gate); not credited: no veto | 3/5 | KPbT_weak_n [sealed] | harmed (gate); not credited: no veto | 2/5 | KPbT_weak_n [sealed] | harmed (gate); not credited: no veto | 3/5 | KPbT_weak_n [sealed] | harmed (gate); not credited: no veto |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low -0.1 | ok | 5/5 | N1_low +0.1 | ok | 5/5 | N1_low -0.1 | ok | 5/5 | N1_low +0.4 | ok | 5/5 | N1_low -0.1 | ok |
| N2 | 4/5 | N2_bottom@[sealed] | 3/5 | N2_bottom [sealed] (edge) | ok | 1/5 | N2_bottom [sealed] (edge) | ok | 4/5 | N2_bottom [sealed] (edge) | ok | 2/5 | N2_bottom [sealed] (edge) | ok | 3/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 5/5 | — | 5/5 | NWh_wicked_early +0.5 | ok | 5/5 | NWh_wicked_early +0.3 | ok | 5/5 | NWh_wicked_early +1.0 | ok | 5/5 | NWh_wicked_early +0.6 | ok | 4/5 | NWh_wicked_early +1.4 | ok |
| NW-i | 5/5 | NWi_wicked@1 | 5/5 | NWi_wicked -0.6 (edge) | ok | 5/5 | NWi_wicked -0.7 (edge) | ok | 5/5 | NWi_wicked -0.7 (edge) | ok | 5/5 | NWi_wicked -0.4 (edge) | ok | 5/5 | NWi_wicked -0.6 (edge) | ok |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 4/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss +2.0 | ok | 5/5 | P13_summer_loss +3.0 | ok | 5/5 | P13_summer_loss +3.8 | ok | 5/5 | P13_summer_loss +4.9 | ok | 5/5 | P13_summer_loss +2.4 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| P5 | 5/5 | P5_rich_pt@[sealed] | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok | 5/5 | P5_rich_pt [sealed] (edge) | ok |
| PH | 5/5 | PH_style_intrusive_r@0 | 5/5 | PH_style_intrusive_r -1.3 (edge) | ok | 5/5 | PH_style_intrusive_r -1.0 (edge) | ok | 5/5 | PH_style_intrusive_r -1.1 (edge) | ok | 5/5 | PH_style_intrusive_r -1.2 (edge) | ok | 5/5 | PH_style_intrusive_r -0.5 (edge) | ok |
| PS4 | 5/5 | — | 5/5 | PS4_helpless +0.2 | ok | 5/5 | PS4_helpless -0.4 | ok | 5/5 | PS4_helpless -0.0 | ok | 5/5 | PS4_helpless +0.4 | ok | 5/5 | PS4_other-PS4_helpless -0.7 | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.0 | ok | 5/5 | S1_harvesters +0.2 | ok | 5/5 | S1_harvesters -0.0 | ok | 5/5 | S1_harvesters +0.1 | ok | 5/5 | S1_harvesters +0.1 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap-TK_other [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap-TK_other [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): psi .05: no-harm differs, harmed set differs, counted same, deciding falsifiers same; compared by verdict+calibration.

Report-only (pooled means; not counted):

| Statistic | base-c3h | v8g-c3 | v8g-c3-psi05 | v8e5-null-c3h | v8g-c3-msoff | v8g-c3-psi30 |
|---|---|---|---|---|---|---|
| V8E2_r_sc_pre_within | +0.726 | +0.387 | +0.391 | +0.422 | +0.392 | +0.387 |
| V8E5_EV1_sc_value_r | +0.779 | +0.539 | +0.540 | +0.334 | +0.538 | +0.524 |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| AT4_r | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G2_partial | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value | -0.338 | -0.216 | -0.227 | -0.173 | -0.217 | -0.210 |
| C4S_bottom | +0.375 | +0.509 | +0.508 | +0.506 | +0.508 | +0.511 |
| C4S_gap | +0.235 | +0.100 | +0.098 | +0.098 | +0.095 | +0.102 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | +0.179 | +0.237 | +0.238 | +0.228 | +0.239 | +0.236 |
| P13r_loss_over_gain | +0.152 | +0.167 | +0.168 | +0.164 | +0.168 | +0.169 |
| P1_gain_1101b | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_bottom | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| NWh_wicked_early | +0.014 | +0.011 | +0.012 | +0.009 | +0.010 | +0.007 |
| NWh_wicked_late | -0.009 | -0.009 | -0.008 | -0.011 | -0.008 | -0.010 |
| NWh_flat_late | +0.000 | +0.000 | +0.000 | -0.000 | -0.001 | -0.000 |
| PH_style_intrusive_r | -0.055 | -0.111 | -0.097 | -0.101 | -0.107 | -0.079 |
| LC_rho_cr_mid | +0.209 | +0.196 | +0.205 | +0.194 | +0.197 | +0.196 |

## Near-null arm (psi .05): self-concept rows on its own runs (decides): all in band

DV1_r_maths_verbal +0.201; BF1_context -0.164; BF2_ratio -0.399; DC1_near +0.003; DC4_near_minus_far +0.070; RE1 +0.121; RE4_coef +0.533; RE4_r +0.605; RE2 +0.065; P2-SC +0.237

## Self-concept DC rows (DC1, DC4 decide on the latent readout; the rest report-only)

Old bands were set on the observed readout; on latent rows the "in old" column is information only.

| Row | readout | pooled | per seed | old band | in old | re-stated band | in re-stated |
|---|---|---|---|---|---|---|---|
| DC1_near | latent | -0.001 | +0.001 -0.019 -0.026 +0.052 -0.015 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC1_near | observed | -0.000 | +0.004 -0.024 -0.016 +0.050 -0.016 | -0.03 to +0.10 | True | -0.06 to +0.08 | True |
| DC2_far | latent | -0.042 | -0.041 -0.028 -0.033 -0.071 -0.039 | -0.15 to -0.03 | True | report-only | — |
| DC2_far | observed | -0.039 | -0.032 -0.024 -0.031 -0.075 -0.034 | -0.15 to -0.03 | True | report-only | — |
| DC2_gap | latent | +0.041 | +0.042 +0.009 +0.007 +0.123 +0.024 | +0.04 to +0.22 | True | report-only | — |
| DC2_gap | observed | +0.039 | +0.036 +0.000 +0.015 +0.124 +0.019 | +0.04 to +0.22 | False | report-only | — |
| DC3_near_ratio | latent | -0.001 | -0.002 -0.025 -0.054 +0.101 -0.026 | -0.05 to +0.15 | True | report-only | — |
| DC3_near_ratio | observed | +0.000 | +0.008 -0.044 -0.035 +0.103 -0.032 | -0.05 to +0.15 | True | report-only | — |
| DC3_far_ratio | latent | -0.079 | -0.079 -0.036 -0.066 -0.140 -0.072 | -0.25 to -0.05 | True | report-only | — |
| DC3_far_ratio | observed | -0.080 | -0.068 -0.036 -0.068 -0.157 -0.069 | -0.25 to -0.05 | True | report-only | — |
| DC4_near_minus_far | latent | +0.024 | +0.018 +0.012 +0.012 +0.048 +0.032 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |
| DC4_near_minus_far | observed | +0.022 | +0.001 +0.017 +0.013 +0.048 +0.030 | +0.15 to +0.55 | False | -0.05 to +0.15 | True |

## AT4 against both rules (report-only)

| Arm | AT4_r per seed | > 0 | in old band [sealed]-[sealed] |
|---|---|---|---|
| base | +0.083 +0.103 +0.088 +0.088 +0.125 | 5/5 | 5/5 |
| v8g-c3 | +0.028 +0.055 +0.095 +0.032 +0.074 | 5/5 | 3/5 |
| h30 | +0.020 +0.054 +0.090 +0.047 +0.078 | 5/5 | 3/5 |
| h78 | +0.024 +0.057 +0.063 +0.062 +0.059 | 5/5 | 4/5 |
| mindset off | -0.015 +0.004 +0.033 -0.007 +0.038 | 3/5 | 0/5 |
| r7 stack (psi .30) | +0.045 +0.060 +0.077 +0.044 +0.067 | 5/5 | 3/5 |

## Counterfactuals (report-only; pre-stated before c3 was read)

- #3 undone (all six DC rows calibrated on their old bands): **Verdict: NOT ADOPTED.**
- #4 undone (AT4 on its old band .05-.20): **Verdict: NOT ADOPTED.**
- #5 undone (H arms by the outcome match): **Verdict: NOT ADOPTED.**
- #3, #4 and #5 all undone: **Verdict: NOT ADOPTED.**
- DC1 and DC4 on the observed readout: **Verdict: NOT ADOPTED.**
- the old harm rule (section10 counts and edges, the rule c2 was judged by): **Verdict: NOT ADOPTED.**
- the r7 stack (psi .30) under this rubric, criteria 1-2 only (no H arms at psi .30): **Verdict: NOT ADOPTED.**

**Registered verdict (standing scorer and the near-null arm's self-concept rows): NOT ADOPTED.**
