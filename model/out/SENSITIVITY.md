# Sensitivity map (wind tunnel: N = 500, seed 0, each constant at 0.5x and 1.5x)

For each failing statistic (base mean over N = 500 seeds 0–4 outside its band), the constants whose move brings it toward the band by more than twice the base's seed SD. *Enters* marks moves that put it inside. *Costs* counts passing statistics pushed out of band beyond noise by the same move. Exploration only: seed 0, one constant at a time.

**PS1_spin** (base +0.193, band 0.005 to 0.12): Q0×0.5 → +0.045 (enters) [costs 3], AUTOMATED×0.5 → +0.120 (enters) [costs 5], BS_PEER×1.5 → +0.174 [costs 0], CLIM_W×1.5 → +0.169 [costs 0], ENC_K×0.5 → +0.172 [costs 0], EX0×1.5 → +0.174 [costs 0], EXT_VAL×0.5 → +0.169 [costs 0], E_INNER×0.5 → +0.160 [costs 0]

**M4_downhill** (base [sealed], band [sealed] to inf): ACT_DAYS×[sealed] → [sealed] [costs 0], CARELESS_PAP×0.5 → +0.534 [costs 0], ENC_FLOOR×1.5 → +0.531 [costs 0], ENC_MID×0.5 → +0.532 [costs 0], GAMMA_R×0.5 → +0.531 [costs 0], G_LESSON×1.5 → +0.534 [costs 0], G_PRACTICE×1.5 → +0.540 [costs 0], MC_SHARE×1.5 → +0.549 [costs 0]

**P2_achievement** (base +0.829, band 0.55 to 0.8): E_INNER×0.5 → +0.778 (enters) [costs 0], HELP_TAU×1.5 → +0.785 (enters) [costs 0], MIS_PASS×1.5 → +0.794 (enters) [costs 0], PROF_RATE×0.5 → +0.799 (enters) [costs 0], Q_AB×1.5 → +0.788 (enters) [costs 0], SKIP_MAP×0.5 → +0.798 (enters) [costs 0], ZETA×1.5 → +0.796 (enters) [costs 0], DAILY_SD×1.5 → +0.788 (enters) [costs 1]

**D1_interactivity** (base [sealed], band [sealed] to [sealed]): E_INNER×[sealed] → [sealed] (enters) [costs 0], GAMMA_R×0.5 → +0.108 (enters) [costs 0], G_PRACTICE×1.5 → +0.132 (enters) [costs 0], MC_SHARE×1.5 → +0.135 (enters) [costs 0], FLOOR_FRAC×1.5 → +0.124 (enters) [costs 1], AUTOMATED×0.5 → +0.096 (enters) [costs 5], FAM_REC×1.5 → +0.160 [costs 0], RATE_B×1.5 → +0.160 [costs 0]

**T1_pass_share** (base [sealed], band [sealed] to inf): AUTOMATED×[sealed] → [sealed] [costs 0], DISC_K×[sealed] → +0.533 [costs 0], PROF0×1.5 → +0.542 [costs 0], RHO_ID×1.5 → +0.521 [costs 0], SPAN_CASE×0.5 → +0.502 [costs 0], CHUNK_LEVEL×0.5 → +0.580 [costs 1], DAILY_SD×1.5 → +0.504 [costs 1], HARV_BASE×0.5 → +0.525 [costs 2]

**P5_rich_pt** (base [sealed], band [sealed] to [sealed]): GAMMA_R×[sealed] → [sealed] (enters) [costs 0], RATE_B×0.5 → +0.507 (enters) [costs 1], RATE_V×0.5 → +0.466 (enters) [costs 1], HARV_BASE×0.5 → +0.456 (enters) [costs 2], FLOOR_FRAC×0.5 → +0.492 (enters) [costs 3], GAME_BASE×0.5 → +0.491 (enters) [costs 4], G_PRACTICE×0.5 → +0.516 (enters) [costs 4], E_INNER×1.5 → +0.495 (enters) [costs 5]

**G1_pav** (base -0.423, band -0.22 to -0.06): AB_PAV×0.5 → -0.347 [costs 0], GOAL_FAIL×0.5 → -0.334 [costs 1], GOAL_DECAY×1.5 → -0.295 [costs 2], FLOOR_FRAC×0.5 → -0.302 [costs 3], Q0×0.5 → -0.336 [costs 3], GAME_BASE×0.5 → -0.221 [costs 4], G_PRACTICE×0.5 → -0.328 [costs 4], E_INNER×1.5 → -0.334 [costs 5]

**M4_reciprocity** (base +0.942, band 0.3 to 0.6): G_PRACTICE×1.5 → +0.904 [costs 0], MC_SHARE×1.5 → +0.893 [costs 0], RATE_B×1.5 → +0.915 [costs 0], SOC_SD×1.5 → +0.900 [costs 0], FLOOR_FRAC×1.5 → +0.924 [costs 1], HELP_PROP×0.5 → +0.890 [costs 1], PEER_SHARE×0.5 → +0.888 [costs 1], AUTOMATED×0.5 → +0.836 [costs 5]

**P10_var_ratio** (base [sealed], band [sealed] to inf): APP_MEAN×[sealed] → [sealed] [costs 0], G_UNANCHORED×1.5 → +1.100 [costs 0], MIS_PASS×1.5 → +1.111 [costs 0], PROF0×0.5 → +1.101 [costs 0], Q0×1.5 → +1.099 [costs 0], SKIP_WA×1.5 → +1.114 [costs 0], GAME_DISP_SD×0.5 → +1.103 [costs 1]

**NWa_r** (base [sealed], band [sealed] to [sealed]): BS_TEACH×[sealed] → [sealed] [costs 0], GAME_FRUST×0.5 → +0.546 [costs 0], GOAL_SCALE×1.5 → +0.530 [costs 0], HARV_PAP×1.5 → +0.511 [costs 0], RATE_V×1.5 → +0.544 [costs 0], FLOOR_FRAC×1.5 → +0.514 [costs 1], NOTICE_K×0.5 → +0.529 [costs 1]

**LB_ratio** (base +1.737, band 2.0 to inf): FLOOR_FRAC×0.5 → +2.257 (enters) [costs 3], GAME_BASE×0.5 → +2.070 (enters) [costs 4], G_PRACTICE×0.5 → +2.182 (enters) [costs 4], SP_G2×0.5 → +1.858 [costs 1], E_INNER×1.5 → +1.927 [costs 5]

**KPb_strong** (base +0.319, band 0.55 to 0.75): AUTOMATED×0.5 → +0.592 (enters) [costs 5], E_INNER×0.5 → +0.396 [costs 0], G_PRACTICE×1.5 → +0.432 [costs 0], FLOOR_FRAC×1.5 → +0.485 [costs 1]

**KPb_weak_e** (base +0.259, band 0.4 to 0.6): FLOOR_FRAC×1.5 → +0.432 (enters) [costs 1], AUTOMATED×0.5 → +0.517 (enters) [costs 5], E_INNER×0.5 → +0.346 [costs 0], G_PRACTICE×1.5 → +0.370 [costs 0]

**KPc_l1** (base +0.661, band 0.7 to 0.85): FLOOR_FRAC×0.5 → +0.700 (enters) [costs 3], G_PRACTICE×0.5 → +0.700 (enters) [costs 4], MC_SHARE×1.5 → +0.681 [costs 0], GAME_BASE×0.5 → +0.688 [costs 4]

**G1_map** (base [sealed], band [sealed] to [sealed]): GAME_BASE×[sealed] → [sealed] (enters) [costs 4], GOAL_FAIL×0.5 → +0.217 [costs 1]

**AT1_d** (base [sealed], band [sealed] to [sealed]): SSB×[sealed] → [sealed] (enters) [costs 0], STYLE_DOM×1.5 → +1.345 [costs 0]

**KPa_diff** (base +0.039, band 0.2 to 0.45): TEACHER_KNOWS×0.5 → +0.063 [costs 0], AUTOMATED×0.5 → +0.069 [costs 5]

**LC_rho** (base [sealed], band [sealed] to [sealed]): MC_SHARE×[sealed] → [sealed] (enters) [costs 0]

**P2_self_concept** (base -0.142, band -0.05 to 0.25): nothing moves it

**Z3_increase** (base [sealed], band [sealed] to [sealed]): nothing moves it

**G1_pap** (base +0.016, band 0.02 to 0.18): nothing moves it

**G4_skip** (base [sealed], band [sealed] to [sealed]): nothing moves it

**B1_test** (base [sealed], band [sealed] to [sealed]): nothing moves it

**AT2_r** (base +0.363, band -inf to 0.35): nothing moves it

**PS2_quit** (base +0.202, band 0.04 to 0.2): nothing moves it

**PS2_share** (base +0.255, band 0.3 to 0.6): nothing moves it

**TF_ratio** (base [sealed], band [sealed] to [sealed]): nothing moves it

