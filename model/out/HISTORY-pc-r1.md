# History matching, rounds 1–1 (wind tunnel: N = 500, seed 0; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

360 design runs over 18 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **52.1%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| B1_test | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 101/360 | 100.0% | 52.1% |
| AT2_r | -inf to 0.35 | +0.372 | 0.49 *weak* | +0.124 to +0.559 | +0.162 to +0.487 | 146/360 | 100.0% | 52.1% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.23 *weak* | +0.182 to +0.364 | +0.140 to +0.426 | 22/360 | 100.0% | 52.1% |
| P8_pre_post | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 125/360 | 100.0% | 52.1% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.81 | +0.023 to +1.025 | +0.222 to +0.907 | 179/360 | 99.7% | 52.0% |
| Z3_increase | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 105/360 | 99.2% | 51.4% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.79 | +0.122 to +0.498 | +0.163 to +0.481 | 12/360 | 84.9% | 44.6% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.88 | -1.334 to +0.848 | -0.848 to +0.508 | 91/360 | 75.6% | 39.7% |
| P5_rich_pt | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 97/360 | 67.9% | 37.0% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.89 | -0.589 to -0.061 | -0.512 to -0.164 | 16/360 | 50.1% | 17.3% |
| AT1_d | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 41/360 | [sealed] | 21.6% |
| D1_interactivity | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 11/360 | 21.5% | 6.9% |
| LC_rho | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 1/360 | [sealed] | 7.7% |

Gate: held-out R² ≥ .7 for 9 of 13 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < [sealed] means the box is mostly noise for it): AT3_beta [sealed], AT3_quit [sealed], C4S_bottom [sealed], C4S_gap [sealed], D1_trap [sealed], G2_heavy [sealed], G2_share [sealed], G3_value [sealed], H1_top [sealed], KPa_intuitive [sealed], KPbT_strong [sealed], KPbT_weak_e [sealed], KPbT_weak_n [sealed], KPb_before [sealed], KPg_gap [sealed], LF_rt [sealed], M4_density [sealed], N2_overall [sealed], P13_summer_loss [sealed], P1_gain [sealed], P5_item_repeat [sealed], TG_routine [sealed], TK_trap [sealed]

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least [sealed] of the box. Accepted together (8): P2_achievement, Z3_increase, G1R_map, P2_self_concept, P5_rich_pt, AT1_d, G1R_pav, LC_rho; region [sealed] of the box. Set aside (1), each with the accepted statistic it clashes with most: D1_interactivity vs LC_rho ([sealed] without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 3.6): AUTOMATED×1.02, MC_SHARE×1.26, MIS_K×0.88, RATE_B×0.64, GAME_BASE×1.02, G_PRACTICE×1.35, ARG×0.97, SSB×0.58, FLOOR_FRAC×1.37, SOC_SD×1.25, TRAP_SHARE×0.95, APP_MEAN×0.55, E_INNER×0.52, HELP_DECAY×0.64, HELP_PROP×1.45, RHO_SELF×[sealed], FAM_REC×[sealed], SP_G2×[sealed]; worst there: G1R_pav [sealed], G1R_map [sealed], LC_rho [sealed], P5_rich_pt [sealed], D1_interactivity [sealed]
