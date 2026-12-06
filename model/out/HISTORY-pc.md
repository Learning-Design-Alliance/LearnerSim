# History matching, rounds 1–2 (wind tunnel: N = 500, seeds 0, 1, 2; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

480 design runs over 18 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (20), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **47.9%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| B1_test | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 166/480 | 100.0% | 47.9% |
| AT2_r | -inf to 0.35 | +0.372 | 0.40 *weak* | +0.122 to +0.548 | +0.162 to +0.492 | 162/480 | 100.0% | 47.9% |
| P8_pre_post | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 189/480 | 99.8% | 47.9% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.36 *weak* | +0.177 to +0.377 | +0.140 to +0.426 | 22/480 | 99.8% | 47.9% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.73 | +0.068 to +1.012 | +0.222 to +0.907 | 226/480 | 99.4% | 47.8% |
| Z3_increase | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 126/480 | 97.1% | 45.6% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.84 | +0.115 to +0.529 | +0.163 to +0.481 | 21/480 | 80.3% | 38.2% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.94 | -1.370 to +0.846 | -0.848 to +0.508 | 127/480 | 67.2% | 32.5% |
| P5_rich_pt | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 178/480 | 59.5% | 29.2% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.66 *weak* | -0.571 to -0.055 | -0.512 to -0.164 | 16/480 | 46.2% | 12.8% |
| AT1_d | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 100/480 | 38.2% | 18.7% |
| D1_interactivity | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 11/480 | 18.0% | 4.8% |
| LC_rho | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 4/480 | 12.8% | 6.1% |

Gate: held-out R² ≥ .7 for 7 of 13 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < [sealed] means the box is mostly noise for it): AT3_beta [sealed], AT3_quit [sealed], C4S_bottom [sealed], C4S_gap [sealed], D1_trap [sealed], G2_heavy [sealed], G2_share [sealed], G3_value [sealed], H1_top [sealed], KPa_intuitive [sealed], KPbT_strong [sealed], KPbT_weak_e [sealed], KPbT_weak_n [sealed], KPb_before [sealed], KPg_gap [sealed], LF_rt [sealed], M4_density [sealed], N2_overall [sealed], P13_summer_loss [sealed], P1_gain [sealed], P5_item_repeat [sealed], TG_routine [sealed], TK_trap [sealed]

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least [sealed] of the box. Accepted together (6): P8_pre_post, P2_achievement, G1R_map, P2_self_concept, P5_rich_pt, AT1_d; region [sealed] of the box. Set aside (1), each with the accepted statistic it clashes with most: D1_interactivity vs P5_rich_pt ([sealed] without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 3.9): AUTOMATED×0.92, MC_SHARE×1.36, MIS_K×0.85, RATE_B×0.62, GAME_BASE×0.93, G_PRACTICE×1.47, ARG×0.92, SSB×0.64, FLOOR_FRAC×1.18, SOC_SD×1.42, TRAP_SHARE×0.83, APP_MEAN×1.30, E_INNER×0.51, HELP_DECAY×0.82, HELP_PROP×1.42, RHO_SELF×[sealed], FAM_REC×[sealed], SP_G2×[sealed]; worst there: G1R_pav [sealed], G1R_map [sealed], P5_rich_pt [sealed], G3_value [sealed], G2_share [sealed]
