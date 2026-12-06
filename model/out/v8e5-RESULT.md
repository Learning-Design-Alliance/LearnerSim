# v8e5 result

Carried (base re-run on 23–27, deciding harnesses): AT3, AT4, AT5, B2r, EE1, EE3, IL3, KP-b, KP-c, KP-g, LF, N1, N2, NW-h, P1, P11, P13, P3, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8e5 passes | Harmed |
|---|---|---|---|
| AT3 | 5 | 5 |  |
| AT4 | 5 | 2 | **yes** |
| AT5 | 3 | 2 |  | AT5_d edge-sitting, shift toward edge [sealed] SD;
| B2r | 5 | 5 |  |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| IL3 | 4 | 4 |  |
| KP-b | 5 | 5 |  |
| KP-c | 5 | 5 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 3 | 2 |  | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| NW-h | 3 | 2 | **yes** |
| P1 | 5 | 4 |  |
| P11 | 4 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

Calibration replication (pooled 23–27): V8E2_r_sc_pre 0.425; V8E2_r_sc_pre_within 0.431; V8E_ach_to_value 0.126; V8E_stab_value 0.410; V8E_C2_class_support 0.417; V8E_r_P_value_within_a70 0.259; V8E_value_sd 0.586; V8E_r_effort_pre 0.346; V8E5_effort_on_value_given_sc 0.346; DC1_near +0.047; DC2_far -0.061; DC2_gap +0.108; DC3_near_ratio +0.097; DC3_far_ratio -0.120; DC4_near_minus_far +0.215; DV1_r_maths_verbal +0.224; BF1_context -0.167; BF2_ratio -0.365; RE1 0.122; RE4_coef 0.504; RE4_r 0.594; RE2 0.074; P2-SC +0.246

Harmed (registered / pre-review): AT4, NW-h / none.
**Verdict: NOT ADOPTED.**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 23–27. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8e5 | v8e5 shift (SD) | v8e5 verdict | v8e5-q0 | v8e5-q0 shift (SD) | v8e5-q0 verdict |
|---|---|---|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_quit [sealed] | ok | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 2/5 | AT4_r [sealed] | **harmed (count+other statistic)** | 3/5 | AT4_r [sealed] | ok |
| AT5 | 3/5 | AT5_d@[sealed] | 2/5 | AT5_d [sealed] (edge) | ok | 2/5 | AT5_d [sealed] (edge) | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +7.3 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +6.6 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| IL3 | 4/5 | — | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 5/5 | KPbT_weak_n [sealed] | ok | 5/5 | KPbT_weak_n [sealed] | ok |
| KP-c | 5/5 | — | 5/5 | KPc_l1 -6.5 (large move: reviewer looks; report only) | ok | 5/5 | KPc_l1 -7.1 (large move: reviewer looks; report only) | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.1 | ok | 5/5 | N1_low -0.1 | ok |
| N2 | 3/5 | N2_bottom@[sealed] | 2/5 | N2_bottom [sealed] (edge) | ok | 1/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 3/5 | — | 2/5 | — (no banded statistic) | **harmed (count)** | 0/5 | — (no banded statistic) | **harmed (count)** |
| P1 | 5/5 | — | 4/5 | P1_gain_1101b [sealed] | ok | 4/5 | P1_gain_1101b [sealed] | ok |
| P11 | 4/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -4.5 | ok | 5/5 | P13_summer_loss -5.1 (large move: reviewer looks; report only) | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.6 | ok | 5/5 | S1_harvesters -0.4 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_ratio [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): none; compared by verdict.

Report-only (pooled means; not counted):

| Statistic | base | v8e5 | v8e5-q0 |
|---|---|---|---|
| V8E5_EV1_sc_value_r | +0.774 | +0.329 | +0.330 |
| V8E5_HT1_volume_post_r | +0.361 | +0.280 | +0.276 |
| V8E5_VP3_value_volume_b | -0.031 | -0.017 | -0.027 |
| V8E5_VP3b_sc_volume_b | +0.013 | +0.055 | +0.052 |
| V8E5_r_volume_pi | +0.888 | +0.887 | +0.887 |
| V8E5_CC2_value_choice_sign | +0.884 | +0.937 | +0.911 |
| V8E5_CC3_sc_choice_sign | +1.071 | +1.120 | +1.108 |
| V8E5_CC2_value_or_single | +0.917 | +0.958 | +0.930 |
| V8E5_CC3_sc_or_single | +0.996 | +1.106 | +1.088 |
| V8E5_opt_in_share | +0.616 | +0.616 | +0.615 |
| V8E4_PE1_value_quit_or | +0.697 | +0.875 | +0.978 |
| V8E4_PE2_sc_quit_or | +0.648 | +0.743 | +0.831 |
| V8E4_PF2_value_direct | +0.079 | -0.040 | -0.059 |
| V8E_r_value_beta | +0.945 | +0.391 | +0.392 |
| G2_share | +0.059 | +0.055 | +0.055 |
| G3_value | -0.358 | -0.203 | -0.197 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] |
