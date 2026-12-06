# History matching, rounds 1–2 (wind tunnel: N = 500, seed 0)

600 design runs over 20 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, HARV_PAP, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, HARV_BASE, RHO_SELF, FAM_REC, SP_G2). Emulators are fitted on every run except the newest round's held-out points (40), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 23 currently passing statistics at once: **48.0%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| P7_item_ratio | -inf to 0.2 | +0.269 | -0.13 *weak* | +0.248 to +0.309 | +0.109 to +0.524 | 39/600 | 100.0% | 48.0% |
| AT2_r | -inf to 0.35 | +0.372 | 0.61 *weak* | +0.142 to +0.520 | +0.159 to +0.495 | 201/600 | 100.0% | 48.0% |
| RF1_d | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 3/600 | 100.0% | 48.0% |
| B1_test | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 260/600 | 100.0% | 48.0% |
| P8_pre_post | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 237/600 | 99.9% | 48.0% |
| P2_achievement | 0.55 to 0.8 | +0.819 | 0.76 | +0.134 to +0.990 | +0.161 to +0.911 | 266/600 | 99.6% | 47.9% |
| G4_skip | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 248/600 | 97.5% | 47.6% |
| Z3_increase | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 125/600 | 96.6% | 45.1% |
| KPc_l1 | 0.7 to 0.85 | +0.641 | 0.58 *weak* | +0.554 to +0.994 | +0.609 to +0.790 | 82/600 | 84.3% | 39.9% |
| G1R_map | 0.05 to 0.21 | +0.287 | 0.56 *weak* | +0.094 to +0.523 | +0.151 to +0.491 | 25/600 | 78.1% | 38.0% |
| H1_bottom | 0.05 to 0.2 | +0.200 | 0.98 | -0.007 to +0.395 | +0.051 to +0.354 | 402/600 | 73.7% | 29.0% |
| P2_self_concept | -0.05 to 0.25 | -0.143 | 0.89 | -1.292 to +0.924 | -0.866 to +0.530 | 160/600 | 67.5% | 32.9% |
| P5_rich_pt | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 221/600 | 60.3% | 30.5% |
| G1R_pav | -0.22 to -0.06 | -0.335 | 0.33 *weak* | -0.578 to -0.006 | -0.536 to -0.111 | 23/600 | 50.9% | 16.4% |
| AT1_d | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 140/600 | 39.8% | 19.3% |
| KPc_ratio | 3 to 5 | +2.009 | 0.68 *weak* | +0.992 to +6.680 | +1.717 to +4.187 | 38/600 | 34.9% | 13.2% |
| D1_interactivity | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 6/600 | [sealed] | 5.8% |
| LC_rho | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 7/600 | 14.5% | 6.6% |
| NWa_r | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 0/600 | 4.2% | 1.6% |
| LB_ratio_k | 1.69 to inf | +1.276 | 0.88 | +0.888 to +1.900 | +1.014 to +1.687 | 0/600 | 2.9% | 0.9% |

Gate: held-out R² ≥ .7 for 7 of 20 failing statistics (FAILS: read nothing below as settled).

**Structural candidates** (no design run in band, and no more than [sealed] of the box reachable by a trusted emulator, or the emulator weak): NWa_r. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < [sealed] means the box is mostly noise for it): AT3_beta [sealed], AT3_quit [sealed], C4S_bottom [sealed], C4S_gap [sealed], D1_trap [sealed], G2_heavy [sealed], G2_share [sealed], G3_value [sealed], H1_top [sealed], KPa_intuitive [sealed], KPbT_strong [sealed], KPbT_weak_e [sealed], KPbT_weak_n [sealed], KPb_before [sealed], KPg_gap [sealed], LF_rt [sealed], M4_density [sealed], N2_overall [sealed], P13_summer_loss [sealed], P1_gain [sealed], P5_item_repeat [sealed], TG_routine [sealed], TK_trap [sealed]

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least [sealed] of the box. Accepted together (5): P2_achievement, P2_self_concept, P5_rich_pt, H1_bottom, AT1_d; region [sealed] of the box. Set aside (2), each with the accepted statistic it clashes with most: D1_interactivity vs P5_rich_pt ([sealed] without it); LB_ratio_k vs AT1_d ([sealed] without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 5.7): AUTOMATED×1.18, MC_SHARE×1.29, MIS_K×0.93, RATE_B×1.28, GAME_BASE×1.06, G_PRACTICE×0.63, ARG×1.21, SSB×1.04, FLOOR_FRAC×1.34, SOC_SD×1.11, HARV_PAP×0.63, TRAP_SHARE×1.46, APP_MEAN×0.99, E_INNER×0.51, HELP_DECAY×1.33, HELP_PROP×1.42, HARV_BASE×[sealed], RHO_SELF×[sealed], FAM_REC×[sealed], SP_G2×[sealed]; worst there: LB_ratio_k [sealed], D1_interactivity [sealed], NWa_r [sealed], AT1_d [sealed], P2_self_concept [sealed]
