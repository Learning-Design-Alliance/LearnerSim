# Parsimony check: what each mechanism costs if removed (seeds 0–4, full size; exploration on spent seeds)

Stub: [PREREGISTRATION.md](../PREREGISTRATION.md) "Parsimony check". Each ablation against the base re-run in the same batch (pinned numpy 2.4.6 / scipy 1.17.1). *Needed*: the standing harm rule finds a credited carried pattern harmed. *Calibration-supported*: not needed, but a passing banded statistic leaves its band and moves ≥ 2 base SDs. *Unconstrained*: neither. This classifies; it removes nothing.

**6 needed, 6 calibration-supported, 7 unconstrained.**

| Ablation | Mechanism removed | Class | Credited harm | Calibration out of band | Newly carried | Failing → in band | Failing → further out (≥ 2 SD) | Largest moves (z) | K49: a discriminating target? |
|---|---|---|---|---|---|---|---|---|---|
| space_v7f | v7h's spacing rule replaced by v7f's | **needed** | G3, P13 | — | AT5, G2, KP-c, LA, RG1 | P2_achievement, P8_pre_post, LA_diff, KPc_l1, KPc_ratio | P2_self_concept (+4.7), P5_rich_pt (+6.3), G4_skip (+8.4), G1R_map (+6.9), G1R_pav (+4.8), LB_ratio_k (+8.5) | KPc_ratio +28.4, P13_summer_loss -23.2, KPc_l1 +18.9 |  |
| space_off | spacing (half-lives fixed at teaching) | **needed** | G3 | — | AT5, G2, LA, RG1 | P2_achievement, P8_pre_post, LA_diff | P2_self_concept (+3.4), P7_level_ratio (+4.1), G4_skip (+5.6), G1R_map (+4.6), G1R_pav (+2.6), LB_ratio_k (+2.9) | P13_summer_loss +16.9, P2_achievement -9.4, KPg_gap -9.0 |  |
| no_coupling | mutualism coupling between components | **unconstrained** | — | — | G2, RG1 | P8_pre_post | P5_rich_pt (+4.7), P7_item_ratio (+2.2), KPc_l1 (+2.4), KPc_ratio (+2.5) | P13_summer_loss +12.9, NWa_r -5.5, LF_rt +5.0 |  |
| no_forgetting | component forgetting | **unconstrained** | — | — | AT5, LA, RG1 | P2_achievement, LA_diff | P5_rich_pt (+5.7), P7_level_ratio (+4.0), G4_skip (+3.5), NWc_gap_sd (+4.1), G1R_map (+3.7), G1R_pav (+2.3), LB_ratio_k (+5.5) | D1_interactivity -10.2, LA_diff -8.6, KPg_gap -6.2 |  |
| no_misconceptions | intuitive fragments | **calibration-supported** | — | D1_trap (-8.5) | RG1 | — | LC_rho (+5.4) | C4S_top -8.7, D1_trap -8.5, KPg_gap -6.3 | calibration row only (MI2 persistence); MI1 report-only |
| no_discrimination | confusion between neighbouring components | **needed** | IL3 | — | LA, RG1 | LA_diff | P8_pre_post (+2.6) | LA_diff -3.1, P13_summer_loss +3.1, P8_pre_post +2.6 | DI1 report-only, two samples agree at an immediate test (Taylor & Rohrer 2010; ds1190) |
| no_span | transfer span / noticing | **needed** | TF, TG | TF_ratio (-24.6), TG_ratio (-14.7) | — | — | — | TF_ratio -24.6, TG_ratio -14.7, LC_rho -2.6 |  |
| no_familiarity | recognition by familiarity | **calibration-supported** | — | H1_bottom (+2.7) | AT5, LA, NW-i | LA_diff | LB_ratio_k (+19.3) | LA_diff -9.3, LC_rho -8.0, D1_interactivity -3.2 |  |
| no_known | known state with small slip | **unconstrained** | — | — | G2 | P2_achievement | LA_diff (+3.2) | P13_summer_loss -5.8, LA_diff +3.2, P8_pre_post -1.9 | slip range only (KN1, calibration) |
| no_elimination | option elimination | **calibration-supported** | — | C4S_top (-45.6), C4S_gap (-21.7) | G2, RG1 | — | P7_level_ratio (+2.5), KPc_l1 (+15.8) | C4S_top -45.6, C4S_gap -21.7, KPc_l1 -15.8 | none found (not separable from misconceptions) |
| no_goals | goal effects on behaviour | **needed** | G3 | H1_bottom (+14.5), C4S_bottom (+3.0) | RG1 | G4_skip | G2_partial (+2.8) | H1_bottom +14.5, G4_skip +14.3, P1_gain -6.1 |  |
| no_attribution | attribution consequences and quitting | **needed** | AT3, AT4, G3, PS4 | H1_bottom (+3.6), AT3_quit (+11.2), AT3_beta (-6.3), C4S_bottom (+4.5) | AT5, G2, G4, RG1 | P2_self_concept, P8_pre_post, G4_skip | P2_achievement (+2.7), AT2_r (+2.3), LB_ratio_k (+2.0) | AT3_quit +11.2, AT3_beta -6.3, P13_summer_loss +5.9 |  |
| no_belonging | belonging and identity effects | **calibration-supported** | — | C4S_bottom (+2.1) | B1, G4 | G4_skip, B1_test | — | B1_test -8.0, G4_skip +5.5, C4S_gap -2.2 |  |
| no_peers | peer help | **calibration-supported** | — | H1_bottom (+8.6), M4_density (-31.8) | RG1 | P2_achievement | Z3_increase (+3.3), NWc_gap_sd (+16.8) | M4_density -31.8, H1_bottom +8.6, P1_gain +5.5 | none outcome-based (network rows are trace-defined) |
| no_parents | parental help | **unconstrained** | — | — | AT5 | — | P7_item_ratio (+2.4) | H1_top -9.8, Z3_increase -1.5, H1_bottom -1.0 | PA1: r(homework help, achievement) < 0 (pooled −.06 [−.09, −.03]), counted-eligible candidate pending review |
| no_teacher_refute | teachers' work on misconceptions | **calibration-supported** | — | C4S_bottom (+2.2) | AT5, G2, NW-i, RG1 | — | — | TK_trap -10.1, KPc_ratio +8.1, KPc_l1 +7.4 |  |
| no_state | persistent state and engagement episodes | **unconstrained** | — | — | — | — | P7_level_ratio (+10.1) | P8_pre_post +1.9, P8_pre_gain +1.2, C4S_top +1.0 | none found (persistence of a state not sized) |
| no_rapid | rapid guessing | **unconstrained** | — | — | AT5 | — | — | C4S_top +3.3, P1_gain +2.2, C4S_gap +2.0 | none design-matched (RG1 sign shared with the guess route) |
| no_task_class | task-class knowledge growth | **unconstrained** | — | — | P5 | P5_rich_pt | — | P5_rich_pt +5.4, Z3_increase +0.0, TK_trap +0.0 |  |
