# History matching, rounds 1–2 (wind tunnel: N = 500, seed 0)

720 design runs over 20 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, HARV_PAP, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, HARV_BASE, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 21 currently passing statistics at once: **45.6%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| P10_var_ratio | 1.15 to inf | +1.022 | 0.14 *weak* | +1.004 to +1.059 | +0.854 to +1.247 | 6/720 | 100.0% | 45.6% |
| G1_pap | 0.02 to 0.18 | +0.016 | -0.02 *weak* | -0.040 to +0.069 | -0.049 to +0.089 | 338/720 | 100.0% | 45.6% |
| TF_ratio | 1.8 to 3.0 | +1.719 | 0.16 *weak* | +1.486 to +1.926 | +1.382 to +2.067 | 168/720 | 100.0% | 45.6% |
| B1_test | 0.05 to 0.3 | +0.326 | 0.36 *weak* | +0.151 to +0.491 | +0.132 to +0.475 | 325/720 | 100.0% | 45.6% |
| PS2_quit | 0.04 to 0.2 | +0.202 | 0.63 *weak* | +0.069 to +0.337 | +0.101 to +0.402 | 539/720 | 100.0% | 45.6% |
| P8_pre_gain | -0.25 to 0.1 | +0.244 | 0.22 *weak* | +0.004 to +0.378 | -0.169 to +0.464 | 55/720 | 100.0% | 45.6% |
| P8_pre_post | 0.85 to 0.89 | +0.890 | 0.70 *weak* | +0.780 to +0.943 | +0.783 to +0.933 | 372/720 | 99.9% | 45.6% |
| AT2_r | -inf to 0.35 | +0.363 | 0.35 *weak* | +0.143 to +0.537 | +0.153 to +0.487 | 212/720 | 99.9% | 45.6% |
| P2_achievement | 0.55 to 0.8 | +0.829 | 0.78 | +0.251 to +0.967 | +0.215 to +0.911 | 254/720 | 99.6% | 45.5% |
| Z3_increase | 0.03 to 0.15 | +0.019 | 0.68 *weak* | -0.012 to +0.108 | +0.001 to +0.115 | 130/720 | 97.8% | 45.1% |
| G4_skip | -0.35 to -0.1 | -0.361 | 0.50 *weak* | -0.677 to -0.062 | -0.575 to -0.180 | 262/720 | 91.8% | 42.2% |
| PS2_share | 0.3 to 0.6 | +0.255 | 0.72 | +0.020 to +0.625 | +0.113 to +0.607 | 88/720 | 89.9% | 39.8% |
| D1_interactivity | 0.0 to 0.15 | +0.171 | 0.79 | -0.108 to +0.464 | +0.014 to +0.375 | 401/720 | 73.0% | 39.2% |
| G1_map | 0.05 to 0.21 | +0.300 | 0.56 *weak* | +0.009 to +0.655 | +0.129 to +0.532 | 41/720 | 70.9% | 29.5% |
| KPc_l1 | 0.7 to 0.85 | +0.661 | 0.89 | +0.551 to +0.895 | +0.562 to +0.768 | 66/720 | 70.5% | 32.6% |
| P2_self_concept | -0.05 to 0.25 | -0.142 | 0.93 | -1.341 to +0.973 | -0.876 to +0.527 | 199/720 | 69.3% | 31.6% |
| P5_rich_pt | 0.45 to 0.85 | +0.404 | 0.90 | +0.061 to +1.000 | +0.192 to +0.779 | 180/720 | 61.2% | 25.3% |
| KPb_weak_e | 0.4 to 0.6 | +0.259 | 0.78 | -0.030 to +1.046 | +0.070 to +0.658 | 71/720 | 52.5% | 28.9% |
| AT1_d | 0.6 to 1.3 | +1.628 | 0.92 | +0.865 to +2.506 | +0.999 to +2.353 | 217/720 | 45.8% | 21.3% |
| LB_ratio | 2.0 to inf | +1.737 | 0.71 | +0.801 to +4.127 | +1.114 to +3.101 | 79/720 | 42.6% | 14.4% |
| PS1_spin | 0.005 to 0.12 | +0.193 | 0.79 | -0.042 to +0.543 | +0.068 to +0.459 | 75/720 | 34.3% | 20.3% |
| G1_pav | -0.22 to -0.06 | -0.423 | 0.71 | -0.768 to +0.029 | -0.627 to -0.148 | 15/720 | 30.8% | 7.4% |
| KPb_strong | 0.55 to 0.75 | +0.319 | 0.76 | -0.027 to +1.162 | +0.092 to +0.752 | 32/720 | 29.9% | 15.9% |
| LC_rho | -0.2 to 0.2 | +0.595 | 0.95 | +0.093 to +0.821 | +0.153 to +0.734 | 15/720 | 15.3% | 8.7% |
| NWa_r | 0.15 to 0.35 | +0.612 | 0.46 *weak* | +0.369 to +0.814 | +0.423 to +0.759 | 0/720 | 1.7% | 0.6% |
| M4_reciprocity | 0.3 to 0.6 | +0.942 | 0.82 | +0.460 to +1.059 | +0.668 to +0.999 | 0/720 | 0.2% | 0.1% |

Gate: held-out R² ≥ .7 for 14 of 26 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): M4_reciprocity, NWa_r. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): AT3_beta 0.23, AT3_quit 0.48, C4S_bottom 0.83, C4S_gap 0.86, C4S_top 0.87, D1_trap 0.94, H1_bottom 0.96, H1_top 0.62, KPb_weak_n 0.85, KPc_ratio 0.81, KPg_gap 0.92, LA_diff 0.88, LA_r 0.48, LF_rt 0.74, M4_density 0.67, P13_summer_loss 0.91, P1_gain 0.33, P5_item_repeat 0.89, SL1_err 0.89, TG_ratio 0.21, TK_trap 0.47

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least 0.25% of the box. Accepted together (10): P2_achievement, PS2_share, D1_interactivity, KPc_l1, P2_self_concept, KPb_weak_e, P5_rich_pt, AT1_d, PS1_spin, KPb_strong; region 0.32% of the box. Set aside (3), each with the accepted statistic it clashes with most: LB_ratio vs KPb_strong (0.06% without it); LC_rho vs P5_rich_pt (0.33% without it); G1_pav vs PS1_spin (0.00% without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 5.5): AUTOMATED×0.75, MC_SHARE×1.23, MIS_K×0.94, RATE_B×1.22, GAME_BASE×0.72, G_PRACTICE×1.50, ARG×0.94, SSB×0.92, FLOOR_FRAC×0.85, SOC_SD×1.43, HARV_PAP×1.38, TRAP_SHARE×1.42, APP_MEAN×0.94, E_INNER×0.70, HELP_DECAY×0.96, HELP_PROP×0.54, HARV_BASE×0.92, RHO_SELF×0.82, FAM_REC×1.14, SP_G2×0.77; worst there: LB_ratio 5.5, P5_rich_pt 5.3, M4_reciprocity 5.2, G1_pav 5.1, NWa_r 5.0
