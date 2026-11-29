# History matching, rounds 1–2 (wind tunnel: N = 500, seeds 0, 1, 2; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

480 design runs over 18 constants at 0.333–3× log-uniform; GAME_BASE 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (20), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 20 currently passing statistics at once: **39.4%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| AT2_r | -inf to 0.35 | +0.372 | 0.44 *weak* | +0.089 to +0.592 | +0.139 to +0.537 | 147/480 | 99.8% | 39.4% |
| Z3_increase | 0.03 to 0.15 | +0.014 | -0.18 *weak* | -0.040 to +0.192 | +0.001 to +0.187 | 170/480 | 99.7% | 39.1% |
| B1_test | 0.05 to 0.3 | +0.349 | 0.87 | -0.119 to +0.591 | -0.018 to +0.520 | 216/480 | 99.6% | 39.2% |
| P8_pre_post | 0.85 to 0.89 | +0.903 | 0.56 *weak* | +0.540 to +1.021 | +0.631 to +0.953 | 160/480 | 97.6% | 38.8% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.21 *weak* | -0.045 to +0.623 | -0.076 to +0.621 | 81/480 | 95.8% | 37.6% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.77 | -0.828 to +1.236 | -0.116 to +0.939 | 195/480 | 94.4% | 37.1% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.72 | -0.085 to +0.551 | +0.066 to +0.474 | 90/480 | 92.6% | 35.3% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.43 *weak* | -0.650 to +0.202 | -0.582 to +0.001 | 89/480 | 85.1% | 28.4% |
| P5_rich_pt | 0.45 to 0.85 | +0.403 | 0.67 *weak* | -0.035 to +1.537 | +0.138 to +0.925 | 117/480 | 76.4% | 29.9% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.91 | -1.613 to +1.316 | -0.941 to +0.815 | 64/480 | 73.7% | 28.9% |
| D1_interactivity | 0.0 to 0.15 | +0.418 | 0.53 *weak* | -0.233 to +1.771 | -0.006 to +1.189 | 61/480 | 54.9% | 20.8% |
| AT1_d | 0.6 to 1.3 | +1.708 | 0.86 | +0.514 to +4.670 | +0.699 to +4.569 | 140/480 | 50.1% | 19.7% |
| LC_rho | -0.2 to 0.2 | +0.631 | 0.81 | -0.101 to +0.909 | +0.039 to +0.767 | 25/480 | 19.3% | 7.1% |

Gate: held-out R² ≥ .7 for 6 of 13 failing statistics (FAILS: read nothing below as settled).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): AT3_beta -0.16, AT3_quit 0.31, C4S_bottom 0.73, C4S_gap 0.68, D1_trap 0.91, G2_heavy 0.81, G2_share 0.96, G3_value 0.69, H1_top 0.89, KPa_intuitive 0.25, KPb_before 0.68, KPg_gap 0.91, LF_rt 0.42, M4_density 0.85, N2_overall 0.38, P13_summer_loss 0.86, P1_gain 0.76, P5_item_repeat 0.74, TG_routine 0.09, TK_trap 0.73

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least 0.25% of the box. Accepted together (6): B1_test, P2_achievement, G1R_map, P2_self_concept, AT1_d, LC_rho; region 2.50% of the box. Set aside (0), each with the accepted statistic it clashes with most: none. The next round samples the accepted region.

A setting not implausible for every statistic: AUTOMATED×0.93, MC_SHARE×0.35, MIS_K×2.10, RATE_B×0.76, GAME_BASE×1.26, G_PRACTICE×0.57, ARG×1.38, SSB×0.96, FLOOR_FRAC×1.15, SOC_SD×0.65, TRAP_SHARE×1.82, APP_MEAN×1.27, E_INNER×0.48, HELP_DECAY×1.22, HELP_PROP×0.53, RHO_SELF×1.90, FAM_REC×0.46, SP_G2×0.36
