# History matching, rounds 1–1 (wind tunnel: N = 500, seed 0; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

360 design runs over 18 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **52.1%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| B1_test | 0.05 to 0.3 | +0.349 | 0.44 *weak* | +0.196 to +0.483 | +0.102 to +0.493 | 101/360 | 100.0% | 52.1% |
| AT2_r | -inf to 0.35 | +0.372 | 0.49 *weak* | +0.124 to +0.559 | +0.162 to +0.487 | 146/360 | 100.0% | 52.1% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.23 *weak* | +0.182 to +0.364 | +0.140 to +0.426 | 22/360 | 100.0% | 52.1% |
| P8_pre_post | 0.85 to 0.89 | +0.903 | 0.62 *weak* | +0.786 to +0.952 | +0.784 to +0.939 | 125/360 | 100.0% | 52.1% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.81 | +0.023 to +1.025 | +0.222 to +0.907 | 179/360 | 99.7% | 52.0% |
| Z3_increase | 0.03 to 0.15 | +0.014 | 0.82 | -0.013 to +0.140 | +0.000 to +0.144 | 105/360 | 99.2% | 51.4% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.79 | +0.122 to +0.498 | +0.163 to +0.481 | 12/360 | 84.9% | 44.6% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.88 | -1.334 to +0.848 | -0.848 to +0.508 | 91/360 | 75.6% | 39.7% |
| P5_rich_pt | 0.45 to 0.85 | +0.403 | 0.95 | +0.085 to +0.857 | +0.173 to +0.715 | 97/360 | 67.9% | 37.0% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.89 | -0.589 to -0.061 | -0.512 to -0.164 | 16/360 | 50.1% | 17.3% |
| AT1_d | 0.6 to 1.3 | +1.708 | 0.95 | +0.806 to +2.520 | +1.015 to +2.467 | 41/360 | 40.9% | 21.6% |
| D1_interactivity | 0.0 to 0.15 | +0.418 | 0.98 | -0.009 to +1.015 | +0.094 to +0.755 | 11/360 | 21.5% | 6.9% |
| LC_rho | -0.2 to 0.2 | +0.631 | 0.95 | +0.134 to +0.872 | +0.169 to +0.738 | 1/360 | 15.3% | 7.7% |

Gate: held-out R² ≥ .7 for 9 of 13 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < .5 means the box is mostly noise for it): AT3_beta 0.30, AT3_quit 0.51, C4S_bottom 0.72, C4S_gap 0.54, D1_trap 0.92, G2_heavy 0.97, G2_share 0.99, G3_value 0.86, H1_top 0.88, KPa_intuitive 0.89, KPbT_strong 0.98, KPbT_weak_e 0.97, KPbT_weak_n 0.97, KPb_before 0.65, KPg_gap 0.98, LF_rt 0.76, M4_density 0.86, N2_overall 0.34, P13_summer_loss 0.79, P1_gain 0.48, P5_item_repeat 0.76, TG_routine 0.01, TK_trap 0.62

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least 0.25% of the box. Accepted together (8): P2_achievement, Z3_increase, G1R_map, P2_self_concept, P5_rich_pt, AT1_d, G1R_pav, LC_rho; region 0.82% of the box. Set aside (1), each with the accepted statistic it clashes with most: D1_interactivity vs LC_rho (0.00% without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 3.6): AUTOMATED×1.02, MC_SHARE×1.26, MIS_K×0.88, RATE_B×0.64, GAME_BASE×1.02, G_PRACTICE×1.35, ARG×0.97, SSB×0.58, FLOOR_FRAC×1.37, SOC_SD×1.25, TRAP_SHARE×0.95, APP_MEAN×0.55, E_INNER×0.52, HELP_DECAY×0.64, HELP_PROP×1.45, RHO_SELF×1.44, FAM_REC×0.61, SP_G2×0.52; worst there: G1R_pav 3.6, G1R_map 3.4, LC_rho 3.3, P5_rich_pt 3.2, D1_interactivity 2.5
