# History matching, rounds 1–1 (wind tunnel: N = 500, seed 0)

510 design runs over 29 constants at 0.5–1.5×, capped at natural limits (AUTOMATED, MC_SHARE, MIS_K, RATE_B, GAME_BASE, G_PRACTICE, ARG, SSB, FLOOR_FRAC, SOC_SD, HARV_PAP, TRAP_SHARE, APP_MEAN, E_INNER, HELP_DECAY, HELP_PROP, HARV_BASE, RHO_SELF, FAM_REC, SP_G2, ROLE_AUTO_KNOW, ROLE_AUTO_LOAD, ROLE_AUTO_BEHAV, ROLE_FLOOR_FAM, ROLE_GAIN_SOCIAL, ROLE_GAIN_FAIL, open_tasks.GEN_B, SC_MAX, SC_REF). Emulators are fitted on every run except the newest round's held-out points (60), which test them. Emulator per statistic: ridge on log-multipliers, squares and pairwise products. A setting is *not implausible* for a statistic when its predicted distance outside the band is ≤ 3 × sqrt(emulator error + seed variance). Shares are of the whole round-1 box. Exploration only.

Settings not implausible for all 24 currently passing statistics at once: **66.5%**.

Rows whose emulator has held-out R² < .7 are marked *weak*: a weak emulator's error makes most settings look possible, so their reachability is not evidence. *Runs in band* and *observed* count the design runs themselves, without the emulator.

| Failing statistic | Band | Base | Emulator R² | Range over box | Observed in runs | Runs in band | Reachable alone | With all passing kept |
|---|---|---|---|---|---|---|---|---|
| AT2_r | -inf to 0.35 | +0.358 | 0.43 *weak* | +0.212 to +0.489 | +0.162 to +0.512 | 221/510 | 100.0% | 66.5% |
| P8_pre_post | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 225/510 | 100.0% | 66.5% |
| P8_pre_gain | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 25/510 | 100.0% | 66.5% |
| B1_test | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 152/510 | 100.0% | 66.5% |
| PS2_quit | 0.04 to 0.2 | +0.229 | 0.73 | +0.043 to +0.401 | +0.071 to +0.397 | 287/510 | 99.8% | 66.5% |
| KPc_l1 | 0.7 to 0.85 | +0.660 | 0.31 *weak* | +0.541 to +0.864 | +0.583 to +0.814 | 86/510 | 99.3% | 66.1% |
| P10_var_ratio | [sealed] to inf | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 3/510 | 98.9% | 65.8% |
| Z3_increase | [sealed] to [sealed] | [sealed] | [sealed] *weak* | [sealed] to [sealed] | [sealed] to [sealed] | 100/510 | 95.0% | 63.9% |
| PS2_share | 0.3 to 0.6 | +0.289 | 0.79 | -0.040 to +0.660 | +0.081 to +0.527 | 155/510 | 92.3% | 60.8% |
| G4_skip | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 152/510 | 91.7% | 60.8% |
| D1_interactivity | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 223/510 | 80.0% | 56.8% |
| P5_rich_pt | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 148/510 | 76.2% | 49.2% |
| P2_self_concept | -0.05 to 0.25 | -0.291 | 0.84 | -1.358 to +0.834 | -0.863 to +0.535 | 98/510 | 75.4% | 50.4% |
| KPb_weak_e | 0.4 to 0.6 | +0.257 | 0.94 | -0.090 to +0.974 | +0.081 to +0.728 | 132/510 | 69.8% | 51.8% |
| LB_ratio | 2.0 to inf | +1.856 | 0.93 | +0.446 to +3.883 | +1.122 to +3.577 | 132/510 | 65.0% | 40.6% |
| G1_map | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 27/510 | 54.9% | 31.7% |
| PS1_spin | 0.005 to 0.12 | +0.192 | 0.93 | -0.080 to +0.539 | +0.028 to +0.461 | 101/510 | 53.8% | 42.0% |
| KPb_strong | 0.55 to 0.75 | +0.317 | 0.91 | -0.091 to +1.255 | +0.104 to +0.823 | 70/510 | 43.4% | 31.9% |
| AT1_d | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 53/510 | [sealed] | 29.1% |
| NWa_r | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 16/510 | 23.5% | 16.8% |
| G1_pav | -0.22 to -0.06 | -0.434 | 0.88 | -0.835 to -0.054 | -0.729 to -0.144 | 11/510 | 21.5% | 8.2% |
| LC_rho | [sealed] to [sealed] | [sealed] | [sealed] | [sealed] to [sealed] | [sealed] to [sealed] | 7/510 | [sealed] | 15.3% |
| M4_reciprocity | 0.3 to 0.6 | +0.938 | 0.83 | +0.298 to +1.123 | +0.439 to +0.996 | 8/510 | 3.7% | 2.4% |

Gate: held-out R² ≥ .7 for 16 of 23 failing statistics (passes).

**Structural candidates** (no design run in band, and no more than 1% of the box reachable by a trusted emulator, or the emulator weak): none. Out of reach of these constants in this box; the next step for them is a mechanism, or a check of the target.

Emulator fit for passing statistics (R² < [sealed] means the box is mostly noise for it): AT3_beta [sealed], AT3_quit [sealed], C4S_bottom [sealed], C4S_gap [sealed], C4S_top [sealed], D1_trap [sealed], G1_pap [sealed], H1_bottom [sealed], H1_top [sealed], KPb_weak_n [sealed], KPc_ratio [sealed], KPg_gap [sealed], LA_diff [sealed], LA_r [sealed], LF_rt [sealed], M4_density [sealed], P13_summer_loss [sealed], P1_gain [sealed], P2_achievement [sealed], P5_item_repeat [sealed], SL1_err [sealed], TF_ratio [sealed], TG_ratio [sealed], TK_trap [sealed]

**Compatibility.** Reachable failing statistics with trusted emulators, added one at a time (most reachable first) while settings not implausible for them and every passing statistic remain at least [sealed] of the box. Accepted together (12): PS2_quit, G4_skip, PS2_share, D1_interactivity, KPb_weak_e, P2_self_concept, P5_rich_pt, PS1_spin, LB_ratio, KPb_strong, G1_map, AT1_d; region [sealed] of the box. Set aside (4), each with the accepted statistic it clashes with most: NWa_r vs KPb_strong ([sealed] without it); LC_rho vs KPb_strong ([sealed] without it); G1_pav vs PS1_spin ([sealed] without it); M4_reciprocity vs G1_map ([sealed] without it). The next round samples the accepted region.

No setting is not implausible for every statistic. Least-bad (max I = 3.5): AUTOMATED×0.60, MC_SHARE×1.48, MIS_K×0.50, RATE_B×1.36, GAME_BASE×0.63, G_PRACTICE×0.57, ARG×0.69, SSB×1.08, FLOOR_FRAC×0.69, SOC_SD×1.20, HARV_PAP×0.88, TRAP_SHARE×0.87, APP_MEAN×0.83, E_INNER×0.84, HELP_DECAY×0.63, HELP_PROP×1.27, HARV_BASE×0.90, RHO_SELF×0.85, FAM_REC×1.13, SP_G2×0.79, ROLE_AUTO_KNOW×0.51, ROLE_AUTO_LOAD×0.73, ROLE_AUTO_BEHAV×0.67, ROLE_FLOOR_FAM×1.33, ROLE_GAIN_SOCIAL×0.84, ROLE_GAIN_FAIL×0.52, open_tasks.GEN_B×[sealed], SC_MAX×[sealed], SC_REF×[sealed]; worst there: PS1_spin [sealed], NWa_r [sealed], AT1_d [sealed], PS2_share [sealed], M4_reciprocity [sealed]
