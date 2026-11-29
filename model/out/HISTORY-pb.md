# History matching, rounds 1–2 (wind tunnel: N = 500, seed 0)

600 design runs over 20 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, HARV_PAP, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, HARV_BASE, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (40), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **48.0%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| P7_item_ratio | -inf to 0.2 | +0.269 | -0.13 *weak* | +0.248 to +0.309 | +0.109 to +0.524 | 39/600 | 100.0% | 48.0% |
| AT2_r | -inf to 0.35 | +0.372 | 0.61 *weak* | +0.142 to +0.520 | +0.159 to +0.495 | 201/600 | 100.0% | 48.0% |
| RF1_d | 0.2 to 0.6 | +0.053 | 0.33 *weak* | -0.102 to +0.148 | -0.177 to +0.232 | 3/600 | 100.0% | 48.0% |
| B1_test | 0.05 to 0.3 | +0.349 | 0.39 *weak* | +0.161 to +0.496 | +0.105 to +0.504 | 260/600 | 100.0% | 48.0% |
| P8_pre_post | 0.85 to 0.89 | +0.903 | 0.70 *weak* | +0.793 to +0.949 | +0.802 to +0.944 | 237/600 | 99.9% | 48.0% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.76 | +0.134 to +0.990 | +0.161 to +0.911 | 266/600 | 99.6% | 47.9% |
| G4_skip | -0.35 to -0.1 | -0.374 | 0.41 *weak* | -0.674 to -0.099 | -0.599 to -0.173 | 248/600 | 97.5% | 47.6% |
| Z3_increase | 0.03 to 0.15 | +0.014 | 0.49 *weak* | -0.018 to +0.126 | +0.001 to +0.130 | 125/600 | 96.6% | 45.1% |
| KPc_l1 | 0.7 to 0.85 | +0.641 | 0.58 *weak* | +0.554 to +0.994 | +0.609 to +0.790 | 82/600 | 84.3% | 39.9% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.56 *weak* | +0.094 to +0.523 | +0.151 to +0.491 | 25/600 | 78.1% | 38.0% |
| H1_bottom | 0.05 to 0.2 | +0.200 | 0.98 | -0.007 to +0.395 | +0.051 to +0.354 | 402/600 | 73.7% | 29.0% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.89 | -1.292 to +0.924 | -0.866 to +0.530 | 160/600 | 67.5% | 32.9% |
| P5_rich_pt | 0.45 to 0.85 | +0.403 | 0.95 | +0.070 to +0.924 | +0.192 to +0.778 | 221/600 | 60.3% | 30.5% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.33 *weak* | -0.578 to -0.006 | -0.536 to -0.111 | 23/600 | 50.9% | 16.4% |
| AT1_d | 0.6 to 1.3 | +1.708 | 0.85 | +0.853 to +2.563 | +0.991 to +2.574 | 140/600 | 39.8% | 19.3% |
| KPc_ratio | 3 to 5 | +2.009 | 0.68 *weak* | +0.992 to +6.680 | +1.717 to +4.187 | 38/600 | 34.9% | 13.2% |
| D1_interactivity | 0.0 to 0.15 | +0.418 | 0.94 | -0.008 to +1.098 | +0.072 to +0.868 | 6/600 | 21.4% | 5.8% |
| LC_rho | -0.2 to 0.2 | +0.631 | 0.64 *weak* | +0.114 to +0.838 | +0.163 to +0.757 | 7/600 | 14.5% | 6.6% |
| NWa_r | 0.15 to 0.35 | +0.591 | 0.61 *weak* | +0.342 to +0.820 | +0.405 to +0.752 | 0/600 | 4.2% | 1.6% |
| LB_ratio_k | 1.69 to inf | +1.276 | 0.88 | +0.888 to +1.900 | +1.014 to +1.687 | 0/600 | 2.9% | 0.9% |

Gate: held-out R² ≥ .7 for 7 of 20 failing statistics (FAILS: read nothing below as settled).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): NWa_r. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): AT3_beta 0.29, AT3_quit 0.16, C4S_bottom 0.81, C4S_gap 0.78, D1_trap 0.95, G2_heavy 0.90, G2_share 0.99, G3_value 0.74, H1_top 0.91, KPa_intuitive 0.86, KPbT_strong 0.92, KPbT_weak_e 0.90, KPbT_weak_n 0.90, KPb_before 0.67, KPg_gap 0.96, LF_rt 0.74, M4_density 0.63, N2_overall 0.03, P13_summer_loss 0.88, P1_gain 0.08, P5_item_repeat 0.87, TG_routine 0.04, TK_trap 0.72

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least 0.25% of the box. Accepted together (5): P2_achievement, P2_self_concept, P5_rich_pt, H1_bottom, AT1_d; region 4.65% of the box. Set aside (2), each with the accepted statistic it clashes with most: D1_interactivity vs P5_rich_pt (0.86% without it); LB_ratio_k vs AT1_d (0.30% without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 5.7): AUTOMATED×1.18, MC_SHARE×1.29, MIS_K×0.93, RATE_B×1.28, GAME_BASE×1.06, G_PRACTICE×0.63, ARG×1.21, SSB×1.04, FLOOR_FRAC×1.34, SOC_SD×1.11, HARV_PAP×0.63, TRAP_SHARE×1.46, APP_MEAN×0.99, E_INNER×0.51, HELP_DECAY×1.33, HELP_PROP×1.42, HARV_BASE×0.62, RHO_SELF×1.02, FAM_REC×1.49, SP_G2×1.38; worst there: LB_ratio_k 5.7, D1_interactivity 5.2, NWa_r 5.0, AT1_d 4.2, P2_self_concept 4.0
