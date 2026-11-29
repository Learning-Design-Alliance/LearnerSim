# Discrimination audit (exploration; ablations on seeds 0-1 against the base on 0-4, current base)

342 scalar statistics with seed variance; 76 carry a sourced band; 19 ablations. Moved: |paired shift| >= 3 base SDs. Specific: moved by at most 2 ablations.

## 1. What each mechanism moves

| Ablation | Statistics moved | Of them banded | Banded fingerprint (moved by it and ≤ 1 other) | Unbanded fingerprint, largest |
|---|---|---|---|---|
| space_v7f | 117 | 27 | NWa_r -5 | SIG_slope_start_r -8, P5_rich_t +8, EE3_popular -7, LD_high_success +6, NWa_hits -6 |
| space_off | 90 | 23 | — | SIG_slope_start_r -6, V8E2_sc_to_post_given_pre_effort +5, V8F_EY4_within_r +4, SIG_retest_r -3, V8E5_HT1_volume_post_r +3 |
| no_attribution | 85 | 18 | AT3_quit +11, AT3_beta -6, P5_item_repeat -3 | V8E_value_sd -17, P11_between -12, P11_within -12, V8E4_PE1_value_quit_or +7, PS2_quit -7 |
| no_forgetting | 76 | 16 | NWc_gap_sd -5 | M4_reciprocity -4, M4_downhill +3 |
| no_coupling | 44 | 12 | NWa_r -5 | M4N_share_named_mean -5, M4N_share_q -4, NWa_hits -4, EE1_top_over_bottom_h0 -4, P12_quiz_learner -4 |
| no_familiarity | 40 | 9 | LC_rho -8 | D1_mc +14, LC_diff_level0 +11, V8E_r_value_post +4, P11_between +3 |
| no_teacher_refute | 31 | 11 | TK_trap -10, NWi_wicked +4, Z1_hint_test -3 | RF1_d_mc4 +5, EE1_top_over_bottom_h0 +4, V8E4_PF2_value_direct +3, EE1_top_over_bottom +3, Z1_hint_practice -3 |
| no_misconceptions | 29 | 12 | D1_trap -9, TK_trap -6, LC_rho +5 | C4t_top -4 |
| no_peers | 25 | 8 | M4_isolates +271, M4_density -32, P5_item_repeat +5 | M4_ties -32, D1_mc -7, B2r_peer -6, AT5_top -3 |
| no_elimination | 22 | 9 | TF_ratio -3 | C4t_top -6, C4t_gap -5 |
| no_goals | 20 | 11 | G3_value +12, G2_share -10, G2_heavy -7, G4_map +4, G2_partial +3 | V8E_G3_value_readout +10, B2_peer -4, P7_level_gain_21 -4, P7_level_gain_1 -4 |
| no_belonging | 14 | 3 | B1_test -8 | B2r_peer -14, R1_low_share -14, ident_sd -8, B2_peer +7, B1_map -6 |
| no_span | 12 | 4 | TF_ratio -25, TG_ratio -14 | TG_tell_far +173, TG_invent_far +136, TF_compare +133, SIG_far +32 |
| no_rapid | 12 | 3 | — | — |
| no_known | 11 | 4 | — | — |
| no_parents | 10 | 3 | — | — |
| no_state | 7 | 2 | — | NWc_ratio_all -3 |
| no_discrimination | 5 | 2 | IL1_d1 -4 | IL1_prac_interleaved +4, IL1_d30 -3, NWh_wicked_late -3 |
| no_task_class | 3 | 1 | — | P6_support +4 |

## 2. Mechanisms the banded statistics cannot tell apart

Ablations that move **no** banded statistic (the targets cannot see them at all): none.

Pairs no banded statistic separates (neither moved-by-one-only nor opposite signs): 0 of 171: none.

## 3. Candidate discriminating targets (specific, no band yet; a sourced band here identifies a mechanism)

| Statistic | Moved by (shift in base SDs) | Base mean |
|---|---|---|
| TG_tell_far | no_span +173.3 | +0.031 |
| TG_invent_far | no_span +135.8, no_attribution +4.0 | +0.079 |
| TF_compare | no_span +133.4, no_attribution +5.9 | +0.074 |
| SIG_far | space_v7f +3.3, no_span +32.0 | +0.046 |
| M4_ties | no_peers -31.8 | +5357.000 |
| V8E_value_sd | no_attribution -16.6 | +1.030 |
| D1_mc | no_familiarity +14.4, no_peers -6.8 | -0.298 |
| B2r_peer | no_belonging -14.1, no_peers -5.9 | +0.206 |
| R1_low_share | no_belonging -13.7 | +0.723 |
| P11_between | no_familiarity +3.1, no_attribution -12.5 | +0.011 |
| P11_within | no_attribution -12.3 | +0.001 |
| LC_diff_level0 | no_familiarity +11.1, no_attribution -4.5 | -0.296 |
| V8E_G3_value_readout | no_goals +10.3 | -0.321 |
| SIG_slope_start_r | space_v7f -8.5, space_off -6.0 | +0.250 |
| P5_rich_t | space_v7f +8.1 | +0.009 |
| ident_sd | no_belonging -7.9 | +1.020 |
| EE3_popular | space_v7f -7.1 | -1.360 |
| V8E4_PE1_value_quit_or | no_attribution +7.0 | +0.697 |
| PS2_quit | no_attribution -6.9 | +0.218 |
| B2_peer | no_goals -4.0, no_belonging +6.7 | -0.200 |
| C4t_top | no_misconceptions -3.9, no_elimination -6.4 | +0.514 |
| PS2_share | no_attribution -6.1 | +0.270 |
| LD_high_success | space_v7f +6.1 | +0.351 |
| NWa_hits | space_v7f -6.0, no_coupling -3.8 | +5.718 |
| V8E4_PE2_sc_quit_or | no_attribution +5.8 | +0.654 |
| V8E2_r_testeffort_value | no_attribution -5.8 | +0.783 |
| B1_map | no_belonging -5.7 | +0.298 |
| V8F_EY4_within_r | space_v7f +5.6, space_off +4.2 | +0.678 |
| C4t_gap | space_v7f +4.1, no_elimination -5.1 | +0.091 |
| V8E2_sc_to_post_given_pre_effort | space_v7f +4.0, space_off +4.9 | +0.143 |
| M4N_share_named_mean | no_coupling -4.8 | +2.467 |
| V8F_TE3_effort_given_sc | no_attribution -4.7 | +0.536 |
| RF1_d_mc4 | no_teacher_refute +4.5 | +0.079 |
| H1_unfollowed_1101b | space_v7f -4.4 | +0.751 |
| EE1_top_over_bottom_h0 | no_coupling -3.7, no_teacher_refute +4.3 | +0.240 |
| M4N_share_q | no_coupling -4.1 | +0.133 |
| IL1_prac_interleaved | no_discrimination +4.1 | +0.365 |
| M4_reciprocity | space_v7f -3.6, no_forgetting -4.0 | +0.935 |
| V8E_r_value_post | space_v7f +3.1, no_familiarity +4.0 | +0.754 |
| P6_support | space_off +3.2, no_task_class +4.0 | +0.423 |

## 4. The banded statistics by specificity

- Specific (1–2 mechanisms; these identify): 21: AT3_beta (no_attribution), AT3_quit (no_attribution), B1_test (no_belonging), D1_trap (no_misconceptions), G2_heavy (no_goals), G2_partial (no_goals), G2_share (no_goals), G3_value (no_goals), G4_map (no_goals), IL1_d1 (no_discrimination), LC_rho (no_misconceptions/no_familiarity), M4_density (no_peers), M4_isolates (no_peers), NWa_r (space_v7f/no_coupling), NWc_gap_sd (no_forgetting), NWi_wicked (no_teacher_refute), P5_item_repeat (no_attribution/no_peers), TF_ratio (no_span/no_elimination), TG_ratio (no_span), TK_trap (no_misconceptions/no_teacher_refute), Z1_hint_test (no_teacher_refute)
- Moved by many (> 2; general health, weak identification): 31
- Moved by none (no ablation reaches them: insensitive to the mechanisms tested): 24: AT1_d, AT2_r, AT5_d, G1R_pap, G3_pap, G4_wa, LA_r, N1_high, N2_bottom, N2_overall, P10_spurt, P10_var_ratio, P1_share, P3_d10, P4_novice, P7_item_ratio, P8_pre_gain, PH_intrusive, PH_supportive, RF1_d, S1_harvesters, T1_dip_share, TG_routine, Z1_answer_test

## 5. Where a sourced band judges a mechanism (the strong test)

Base mean (seeds 0-4) and ablation mean (seeds 0-1) on opposite sides of the band, and moved (|z| >= 3). **needed**: base in band, ablation out (the source says the mechanism is needed); **opposed**: base out, ablation in (the source prefers the world without it). Pattern credit from score.py.

Credited carried patterns: AT3, AT4, B2r, G3, IL3, KP-g, LF, N1, N2, NW-h, P1, P11, P13, P3, PS4, TF, TG, TK.

| Ablation | needed (credited pattern) | needed (not credited / failing / excluded) | opposed |
|---|---|---|---|
| space_v7f | — | KPbT_weak_e +12, KPbT_weak_n -14 | KPc_l1 +20, KPc_ratio +31, LA_diff -13, P2_achievement -17, P8_pre_post -10 |
| space_off | — | KPbT_weak_e +11, KPbT_weak_n -13 | LA_diff -6, P2_achievement -10, P8_pre_post -9 |
| no_coupling | — | KPbT_weak_n -5 | P8_pre_post -4 |
| no_forgetting | — | KPbT_weak_e +12, KPbT_weak_n -14 | LA_diff -9, P2_achievement -3 |
| no_misconceptions | — | D1_trap -9, KPbT_weak_e +13, KPbT_weak_n -16 | — |
| no_discrimination | — | IL1_d1 -4 | — |
| no_span | TF_ratio -25, TG_ratio -14 | — | — |
| no_familiarity | — | H1_bottom +4, KPbT_strong -6 | LA_diff -10 |
| no_known | — | — | — |
| no_elimination | — | C4S_gap -22, C4S_top -46, KPbT_weak_n -12, KPb_before -16 | — |
| no_goals | G3_value +12 | G4_map +4, H1_bottom +15 | G1R_map -4, G4_skip +15 |
| no_attribution | AT3_beta -6, AT3_quit +11, AT4_r -14 | C4S_bottom +5, C4S_gap -6, H1_bottom +4, KPbT_weak_n -7 | P2_self_concept +4, P8_pre_post -5 |
| no_belonging | — | — | B1_test -8, G4_skip +6 |
| no_peers | — | H1_bottom +9, M4_density -32, M4_isolates +271 | — |
| no_parents | — | — | — |
| no_teacher_refute | — | KPbT_strong -6 | NWi_wicked +4 |
| no_state | — | — | — |
| no_rapid | — | — | — |
| no_task_class | — | — | P5_rich_pt +5 |

Ablations no credited band judges either way (the evidence neither needs nor opposes them): no_misconceptions, no_discrimination, no_known, no_elimination, no_peers, no_parents, no_state, no_rapid.
