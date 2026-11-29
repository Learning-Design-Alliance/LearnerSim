# History matching, rounds 1–1 (wind tunnel: N = 500, seed 0; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

360 design runs over 18 constants at 0.333–3× log-uniform; GAME_BASE 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **40.3%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| Z3_increase | 0.03 to 0.15 | +0.014 | 0.71 | -0.035 to +0.156 | +0.001 to +0.187 | 158/360 | 100.0% | 40.3% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.45 *weak* | +0.050 to +0.469 | -0.076 to +0.621 | 78/360 | 100.0% | 40.3% |
| AT2_r | -inf to 0.35 | +0.372 | 0.64 *weak* | +0.122 to +0.595 | +0.139 to +0.537 | 129/360 | 99.9% | 40.3% |
| B1_test | 0.05 to 0.3 | +0.349 | 0.68 *weak* | -0.105 to +0.574 | -0.018 to +0.520 | 169/360 | 99.9% | 40.2% |
| P8_pre_post | 0.85 to 0.89 | +0.903 | 0.67 *weak* | +0.587 to +1.011 | +0.631 to +0.953 | 117/360 | 98.8% | 40.1% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.77 | -0.496 to +1.216 | -0.116 to +0.939 | 140/360 | 98.1% | 39.7% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.66 *weak* | -0.076 to +0.521 | +0.066 to +0.474 | 90/360 | 97.5% | 39.7% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.73 | -0.526 to +0.132 | -0.582 to +0.001 | 89/360 | 95.8% | 38.1% |
| P5_rich_pt | 0.45 to 0.85 | +0.403 | 0.86 | -0.029 to +1.360 | +0.138 to +0.925 | 110/360 | 92.2% | 38.3% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.89 | -1.723 to +1.375 | -0.941 to +0.815 | 48/360 | 82.8% | 33.9% |
| D1_interactivity | 0.0 to 0.15 | +0.418 | 0.92 | -0.264 to +1.663 | -0.006 to +1.189 | 53/360 | 64.0% | 25.8% |
| AT1_d | 0.6 to 1.3 | +1.708 | 0.96 | +0.353 to +4.749 | +0.699 to +4.569 | 87/360 | 56.0% | 22.8% |
| LC_rho | -0.2 to 0.2 | +0.631 | 0.78 | -0.041 to +0.934 | +0.039 to +0.767 | 12/360 | 31.7% | 12.3% |

Gate: held-out R² ≥ .7 for 8 of 13 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): AT3_beta 0.22, AT3_quit 0.25, C4S_bottom 0.74, C4S_gap 0.46, D1_trap 0.87, G2_heavy 0.96, G2_share 1.00, G3_value 0.83, H1_top 0.84, KPa_intuitive 0.87, KPbT_strong 0.93, KPbT_weak_e 0.92, KPbT_weak_n 0.94, KPb_before 0.72, KPg_gap 0.91, LF_rt 0.40, M4_density 0.82, N2_overall 0.33, P13_summer_loss 0.74, P1_gain 0.55, P5_item_repeat 0.55, TG_routine 0.11, TK_trap 0.70

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least 0.25% of the box. Accepted together (8): Z3_increase, P2_achievement, P5_rich_pt, G1R_pav, P2_self_concept, D1_interactivity, AT1_d, LC_rho; region 3.16% of the box. Set aside (0), each with the accepted statistic it clashes with most: none. The next round samples the accepted region.

A setting not implausible for every statistic: AUTOMATED×1.03, MC_SHARE×0.37, MIS_K×0.52, RATE_B×2.27, GAME_BASE×1.32, G_PRACTICE×0.91, ARG×1.44, SSB×0.54, FLOOR_FRAC×0.86, SOC_SD×0.95, TRAP_SHARE×1.35, APP_MEAN×1.92, E_INNER×0.53, HELP_DECAY×1.26, HELP_PROP×1.31, RHO_SELF×0.79, FAM_REC×1.55, SP_G2×0.78
