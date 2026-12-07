# History matching, rounds 1–1 (wind tunnel: N = 500, seed 0; held out, never targeted: RF1_d, G4_skip, KPc_l1, H1_bottom, KPc_ratio, NWa_r, LB_ratio_k)

360 design runs over 18 constants at 0.333–3× log-uniform; GAME_BASE 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **40.3%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| Z3_increase | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 158/360 | 100.0% | 40.3% |
| P7_item_ratio | -inf to 0.2 | +0.269 | 0.45 *weak* | +0.050 to +0.469 | -0.076 to +0.621 | 78/360 | 100.0% | 40.3% |
| AT2_r | -inf to 0.35 | +0.372 | 0.64 *weak* | +0.122 to +0.595 | +0.139 to +0.537 | 129/360 | 99.9% | 40.3% |
| B1_test | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 169/360 | 99.9% | 40.2% |
| P8_pre_post | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 117/360 | 98.8% | 40.1% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.77 | -0.496 to +1.216 | -0.116 to +0.939 | 140/360 | 98.1% | 39.7% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.66 *weak* | -0.076 to +0.521 | +0.066 to +0.474 | 90/360 | 97.5% | 39.7% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.73 | -0.526 to +0.132 | -0.582 to +0.001 | 89/360 | 95.8% | 38.1% |
| P5_rich_pt | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 110/360 | 92.2% | 38.3% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.89 | -1.723 to +1.375 | -0.941 to +0.815 | 48/360 | 82.8% | 33.9% |
| D1_interactivity | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 53/360 | 64.0% | 25.8% |
| AT1_d | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 87/360 | [sealed] | 22.8% |
| LC_rho | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 12/360 | 31.7% | 12.3% |

Gate: held-out R² ≥ .7 for 8 of 13 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < [sealed] means the box is mostly noise for it): AT3_beta [sealed], AT3_quit [sealed], C4S_bottom [sealed], C4S_gap [sealed], D1_trap [sealed], G2_heavy [sealed], G2_share [sealed], G3_value [sealed], H1_top [sealed], KPa_intuitive [sealed], KPbT_strong [sealed], KPbT_weak_e [sealed], KPbT_weak_n [sealed], KPb_before [sealed], KPg_gap [sealed], LF_rt [sealed], M4_density [sealed], N2_overall [sealed], P13_summer_loss [sealed], P1_gain [sealed], P5_item_repeat [sealed], TG_routine [sealed], TK_trap [sealed]

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least [sealed] of the box. Accepted together (8): Z3_increase, P2_achievement, P5_rich_pt, G1R_pav, P2_self_concept, D1_interactivity, AT1_d, LC_rho; region [sealed] of the box. Set aside (0), each with the accepted statistic it clashes with most: none. The next round samples the accepted region.

A setting not implausible for every statistic: AUTOMATED×1.03, MC_SHARE×0.37, MIS_K×0.52, RATE_B×2.27, GAME_BASE×1.32, G_PRACTICE×0.91, ARG×1.44, SSB×0.54, FLOOR_FRAC×0.86, SOC_SD×0.95, TRAP_SHARE×1.35, APP_MEAN×1.92, E_INNER×0.53, HELP_DECAY×1.26, HELP_PROP×1.31, RHO_SELF×0.79, FAM_REC×1.55, SP_G2×0.78
