# v8e4 result

Carried (base re-run on 14–18, deciding harnesses): AT3, AT4, AT5, B2r, EE1, EE3, G2, G3, IL3, KP-b, KP-c, KP-g, LF, N1, N2, P1, P11, P13, P3, PS4, S1, TF, TG, TK

## No-harm, registered list (decides)

| Pattern | Base passes | v8e4 passes | Harmed |
|---|---|---|---|
| AT3 | 4 | 3 |  |
| AT4 | 3 | 1 | **yes** | AT4_r edge-sitting, shift toward edge [sealed] SD;
| AT5 | 3 | 3 |  |
| B2r | 5 | 5 |  |
| EE1 | 5 | 5 |  |
| EE3 | 5 | 5 |  |
| G2 | 3 | 0 | **yes** | G2_share edge-sitting, shift toward edge [sealed] SD; G2_partial edge-sitting, shift toward edge [sealed] SD;
| G3 | 3 | 3 |  | G3_value edge-sitting, shift toward edge -8.6 SD;
| IL3 | 5 | 5 |  |
| KP-b | 5 | 5 |  |
| KP-c | 5 | 5 |  |
| KP-g | 5 | 5 |  |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 3 | 2 | **yes** | N2_bottom edge-sitting, shift toward edge [sealed] SD;
| P1 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| P3 | 5 | 5 |  |
| PS4 | 5 | 4 |  |
| S1 | 5 | 5 |  |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

## No-harm, pre-review list (reported)

| Pattern | Base passes | v8e4 passes | Harmed |
|---|---|---|---|
| AT3 | 4 | 3 |  |
| AT4 | 3 | 1 | **yes** |
| AT5 | 3 | 3 |  |
| B2r | 5 | 5 |  |
| C4 | 5 | 0 | **yes** |
| EE1 | 5 | 0 | **yes** |
| EE3 | 5 | 5 |  |
| G2 | 3 | 0 | **yes** |
| IL3 | 5 | 5 |  |
| KP-c | 5 | 5 |  |
| KP-g | 5 | 5 |  |
| LA | 4 | 0 | **yes** |
| LF | 5 | 5 |  |
| N1 | 5 | 5 |  |
| N2 | 3 | 2 | **yes** |
| NW-h | 2 | 3 | not carried by this base |
| P1 | 4 | 3 |  |
| P3 | 5 | 5 |  |
| P11 | 5 | 5 |  |
| P13 | 5 | 5 |  |
| PS4 | 5 | 4 |  |
| S1 | 5 | 5 |  |
| SL1 | 4 | 0 | **yes** |
| TF | 5 | 5 |  |
| TG | 5 | 5 |  |
| TK | 5 | 5 |  |

## Counted tests (pooled mean in band and in band on >= 4 of 5; null = base re-run)

- PF2 V8E4_PF2_value_direct: v8e4 -0.053 (5/5 in band -0.1–0.06); null +0.064; v8e2 null -0.083: **pass**
- CH2 V8E4_CH2_choice_contrast: v8e4 -0.174 (0/5 in band -0.07–0.77); null -0.129; v8e2 null -0.105: **fail**

Falsifier 1 (w_B = 0 arm, ach → value 0.034 > .14): silent.
Falsifier 2 (two-sided; G1R_pav interval (0.04, 0.12)): FIRES: G1R_map [sealed] ([sealed] SD); G1R_pap [sealed] ([sealed] SD); G1R_pav [sealed] ([sealed] SD); G4_skip [sealed] ([sealed] SD); B1_test [sealed] ([sealed] SD) FIRES

Calibration replication (pooled 14–18): V8E2_r_sc_pre 0.416; V8E2_r_sc_pre_within 0.419; V8E_ach_to_value 0.101; V8E_stab_value 0.414; V8E_C2_class_support 0.393; V8E_r_P_value_within_a70 0.260; V8E_value_sd 0.592; DC1_near +0.052; DC2_far -0.042; DC2_gap +0.094; DC3_near_ratio +0.118; DC3_far_ratio -0.094; DC4_near_minus_far +0.203; DV1_r_maths_verbal +0.217; BF1_context -0.190; BF2_ratio -0.439; RE1 0.125; RE4_coef 0.508; RE4_r 0.591; P2-SC +0.257
Zero arms' harmed sets: {'es0': ['AT4', 'G2', 'N2'], 'wb0': ['AT4', 'G2', 'G3', 'N2']} (same verdict as v8e4: False).

Harmed (registered / pre-review): AT4, G2, N2 / AT4, C4, EE1, G2, LA, N2, SL1.
**Verdict: NOT ADOPTABLE (calibration).**

## Standard harm table (score.py; same rule as above, every arm)

Seeds 14–18. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded statistic. Harmed: passes <= 2 of 5, or an edge-sitting shift > 2 SD.

| Pattern | Base | Edge-sitting (base) | v8e4 | v8e4 shift (SD) | v8e4 verdict | v8e4-es0 | v8e4-es0 shift (SD) | v8e4-es0 verdict | v8e4-wb0 | v8e4-wb0 shift (SD) | v8e4-wb0 verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT3 | 4/5 | — | 3/5 | AT3_quit [sealed] | ok | 3/5 | AT3_quit [sealed] | ok | 4/5 | AT3_quit [sealed] | ok |
| AT4 | 3/5 | AT4_r@[sealed] | 1/5 | AT4_r [sealed] (edge) | **harmed (count)** | 1/5 | AT4_r [sealed] (edge) | **harmed (count)** | 1/5 | AT4_r [sealed] (edge) | **harmed (count)** |
| AT5 | 3/5 | — | 3/5 | AT5_d [sealed] | ok | 3/5 | AT5_d [sealed] | ok | 4/5 | AT5_d [sealed] | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +12.7 (large move: reviewer looks; report only) | ok | 5/5 | EE1_top_over_bottom +12.7 (large move: reviewer looks; report only) | ok | 3/5 | EE1_top_over_bottom +13.1 (large move: reviewer looks; report only) | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| G2 | 3/5 | G2_share@[sealed], G2_partial@[sealed] | 0/5 | G2_partial [sealed] (edge) | **harmed (count)** | 0/5 | G2_partial [sealed] (edge) | **harmed (count)** | 1/5 | G2_partial [sealed] (edge) | **harmed (count)** |
| G3 | 3/5 | G3_value@-0.35 | 3/5 | G3_value -8.6 (edge) | ok | 3/5 | G3_value -8.6 (edge) | ok | 0/5 | G3_value -10.4 (edge) | **harmed (count+far edge)** |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 5/5 | KPbT_weak_n [sealed] | ok | 5/5 | KPbT_weak_n [sealed] | ok | 5/5 | KPbT_weak_n [sealed] | ok |
| KP-c | 5/5 | — | 5/5 | KPc_l1 -3.1 | ok | 5/5 | KPc_l1 -3.1 | ok | 5/5 | KPc_l1 -3.2 | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.3 | ok | 5/5 | N1_low +0.3 | ok | 5/5 | N1_high +0.3 | ok |
| N2 | 3/5 | N2_bottom@[sealed] | 2/5 | N2_bottom [sealed] (edge) | **harmed (count)** | 2/5 | N2_bottom [sealed] (edge) | **harmed (count)** | 1/5 | N2_bottom [sealed] (edge) | **harmed (count)** |
| P1 | 5/5 | — | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok | 5/5 | P1_gain_1101b [sealed] (large move: reviewer looks; report only) | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -3.6 | ok | 5/5 | P13_summer_loss -3.6 | ok | 5/5 | P13_summer_loss -3.4 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok | 5/5 | P3_d10 [sealed] | ok |
| PS4 | 5/5 | — | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok | 4/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.9 | ok | 5/5 | S1_harvesters -0.9 | ok | 5/5 | S1_harvesters -0.6 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok | 5/5 | TK_trap [sealed] | ok |

Near-null zero arms (PROCESS §10): es0: no-harm same, harmed set same, counted same, deciding falsifiers same; wb0: no-harm same, harmed set differs, counted same, deciding falsifiers same; compared by harmed_set.

Report-only (pooled means; not counted):

| Statistic | base | v8e4 | v8e4-es0 | v8e4-wb0 |
|---|---|---|---|---|
| V8E4_PF2_latent_level_control | +0.162 | +0.104 | +0.104 | +0.116 |
| V8E4_CH1_value_choice_or | +0.910 | +0.938 | +0.938 | +0.939 |
| V8E4_PE1_value_quit_or | +0.680 | +0.913 | +0.913 | +0.938 |
| V8E4_PE2_sc_quit_or | +0.632 | +0.817 | +0.817 | +0.837 |
| V8E4_PF1_sc_direct | +0.168 | +0.091 | +0.091 | +0.065 |
| V8E_r_value_pre | +0.700 | +0.392 | +0.392 | +0.328 |
| V8E_r_beta_pre | +0.742 | +0.452 | +0.452 | +0.395 |
| V8E_r_effort_pre | +0.559 | +0.368 | +0.368 | +0.319 |
| P8_pre_gain | [sealed] | [sealed] | [sealed] | [sealed] |
