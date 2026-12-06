# Target age catalogue (for, "age as an input")

Compiled 2026-11-03 by the repo-memory agent, read-only. Simulated age: `world.py:289` "Age = 8.5 + grades completed";
`world.py:2106` `8.5 + 2*cycle + day/180`, so the base two-year run is ages 8.5–10.5. Model year 2 ≈ grade 4
(`reviews/2026-10-31-target-corrections-review.md:88`).

Paths below are relative to a working copy. Lit = `a literature note/`;
PR = `PREREGISTRATION.md`; RV = `model/reviews/`.

**Match codes.** ON = source sample inside ages 8–11. PART = range or pooled sample overlapping 8–11 (pooled
meta-analysis, mixed corpora, or an on-age stratum exists but the band was set on the pooled value). **OFF** = source
sample entirely outside 8–11. **Age provenance:** "repo" = the age is written in the cited repo file; "ext" = not
written in the repo; age from the published paper as known to this agent, unverified, check before use.

Instrument codes: T = test; G = grades; SR = self-report; Obs = observation or log; Lab = lab or online task.

## 1. Patterns bands read by verdicts (`targets.bands()`, 73 keys; corrections from `CORRECTED` applied)

| Key(s) | Band | Source (where set) | Source age / grade | Instr. | Match | Age provenance |
|---|---|---|---|---|---|---|
| P1_share, P1_gain | [sealed]–[sealed]; [sealed]–[sealed] | graph-state, filter-recheck (PR l.15) | XES3G5M Chinese primary maths; Eedi English pupils, median age 13; ASSISTments Massachusetts middle school | Obs (logs) | PART | repo: `model/DATASETS.md:69`; `a separate study:212` |
| P2_achievement | .55–.80 | Möller et al. 2009 meta (PR l.16) | pooled across ages | T/G | PART | repo: K14 §1.3 verdict (Lit `K14…md:79`) says the meta "mixes ages" |
| P2_self_concept | −.05–.25 | Möller 2009 (PR l.16); calibration target (`targets.py` SETTLED_AS_CALIBRATION) | pooled; below Year 7 ≈ .23–.27 | SR | PART | repo: Lit `K14…md:79`, DV1 row `K14…md:305` |
| P3_d10 | −[sealed]–[sealed] | Sala & Gobet 2017 (PR l.17) | chess-instruction studies, school children | T | PART | ext |
| P4_novice, P4_expert | [sealed]–[sealed]; −[sealed] to −[sealed] | Tetzlaff et al. 2025 meta (PR l.18) | pooled; mostly older learners | T | PART | ext |
| P5_rich_pt | [sealed]–[sealed] | Shavelson et al. 1993 (PR l.19) | science performance assessments, about grades 5–6 | T (rated tasks) | ON (edge) | ext |
| P5_item_repeat | .02–.12 | variance-sources (PR l.19) | corpora as P1 | Obs | PART | as P1 |
| P7_level_ratio | [sealed]–[sealed] | state-timescales / grey-box (PR l.21, correction l.40–58) | corpora as P1 | Obs | PART | as P1 |
| P8_pre_post | [sealed]–[sealed] (CORRECTED) | MAP Growth Technical Report 2025 Table [sealed] (PR l.307–317; K16 3) | grades 3–8; grade 4 = .87 | T | **ON** | repo: `RV/2026-10-31-target-corrections-review.md:88` |
| P8_pre_gain | −[sealed]–[sealed] | Simonsmeier et al. 2022 meta (PR l.22) | pooled, mostly researcher-made tests | T | PART | repo: PR l.309–311 |
| P10_spurt, P10_var_ratio | > [sealed]; ≥ [sealed] | van der Maas & Molenaar 1992 (PR l.24) | conservation, about ages 6–10 | Lab | PART | ext |
| P13_summer_loss | .05–.35 | K15 §1.9 (PR "Correction to P13 after review K15", l.1714) | grades 3–5 maths, ages 9–10 (NWEA, Renaissance) | T | **ON** | repo: Lit `K15-summer-learning-loss.md:140–157` |
| T1_dip_share | .60–.90 | Donner & Hardy 2015 (PR l.82) | online brain-training users (adults); "transition rate fell with age" | Lab | **OFF** | repo: Lit `I3…md:294–300` (sample); adults ext |
| C4S_bottom, C4S_top, C4S_gap | .15–.41; .45–.77 (CORRECTED); ≥ .15 | Eedi M4 (PR l.83, l.557, l.2606–2635) | English pupils, median age 13 | Obs (MC) | PART | repo: `a separate study:212` |
| D1_trap, D1_interactivity | [sealed]–[sealed]; [sealed]–[sealed] | this programme, Eedi (PR l.84) | as C4 | Obs | PART | as C4 |
| Z1_answer_test, Z1_hint_test | −[sealed] to −[sealed]; −[sealed]–[sealed] | Bastani et al. 2025 (PR l.85) | Turkish high school, grades 9–11 | T | **OFF** | repo: Lit `K36…md:53` |
| Z3_increase | [sealed]–[sealed] | Feng et al. 2009 (PR l.86) | ASSISTments vs MCAS; grade 8 | T + Obs | **OFF** | repo says grade not stated (`DATASETS.md:113`); grade 8 ext |
| G1R_map, G1R_pap, G1R_pav | .05–.21; .02–.18; −.22 to −.06 | Van Yperen et al. 2014 meta (PR l.99, restated l.2064) | pooled; reporting noise from PALS reliabilities, grades 3–9 | SR + G/T | PART | repo: PR l.2069–2071 (PALS ages); meta ages ext |
| G2_share, G2_partial | [sealed]–[sealed]; −[sealed] to −[sealed] (CORRECTED) | Baker et al. 2004 (PR l.100) | N 70 middle-school students, one Cognitive Tutor lesson | Obs + T | **OFF** | repo: `RV/2026-11-04-target-review-P7-RG1-G2-AT2.md:141` |
| G3_pap, G3_value | −[sealed]–[sealed]; −[sealed] to −[sealed] | Baker et al. 2008 (PR l.101) | middle school | Obs + SR | **OFF** | ext |
| G4_skip | −[sealed] to −[sealed] | Schwinger et al. 2014 meta (PR l.102) | pooled; the scales behind it are used at ages 9–16 | SR + G/T | PART | repo: Lit `K54…md:5` |
| G4_wa, G4_map | [sealed]–[sealed]; −[sealed] to −[sealed] | Fritz et al. 2023 (PR l.102) | not recorded | SR | PART (unknown) | not found in repo |
| H1_bottom, H1_top | .05–.20; .18–.40 | J2 1.5, Wood & Wood 1999 (PR l.103) | 42 pupils aged 14–15, UK secondary | Obs + T | **OFF** | repo: `RV/2026-11-01-p1-sl1-h1-target-review.md:43` |
| S1_harvesters | .01–.06 | Alexandron 2017; Northcutt 2016 (PR l.104) | MOOC learners (adults) | Obs | **OFF** | ext |
| M4_density, M4_isolates | [sealed]–[sealed]; [sealed]–[sealed] | van Rijsewijk et al. 2016, 2018 (PR l.123) | Dutch 12–14-year-olds | SR (nominations) | **OFF** | repo: `RV/2026-10-31-target-corrections-review.md:50` (citing K16:72) |
| TK_trap | > 0 | Sadler et al. 2013 (PR l.124) | middle-school physical science | T | **OFF** | repo: `a literature note:153` ("middle school physical science") |
| PH_intrusive, PH_supportive | < 0; > 0 | Patall et al. 2008; Pomerantz et al. 2007 (PR l.125) | pooled; grades 1–6 stratum +.06, middle school negative | SR + G/T | PART (on-age stratum exists) | repo: Lit `K49…md:180`, `K18…md:131` |
| B1_test | [sealed]–[sealed] | Korpershoek et al. 2020 (PR l.144) | secondary education | SR + G/T | **OFF** | repo: Lit `I2…md:276` (title) |
| N1_low, N1_high | ≤ .20; ≥ .60 | Centola et al. 2018 (PR l.147) | online adults | Lab | **OFF** | ext |
| N2_overall, N2_bottom | −[sealed] to −[sealed]; ≥ −[sealed] | Bursztyn & Jensen 2015 (PR l.148) | US high-school students | Obs | **OFF** | ext |
| LA_diff | [sealed]–[sealed] (CORRECTED) | Breuer et al. 2023 Table 3 (RV `2026-10-31-c4-la-ee1-target-review.md`) | pooled; quantitative ages 6–10 −.46, 11–14 −.45, 15–17 −.70; band contains the age stratum | T | PART | repo: RV c4-la-ee1 review l.36 |
| LA_r | ≥ [sealed] | Rodriguez 2003 (PR l.180) | pooled | T | PART | ext |
| LB_ratio_k | ≥ 1.69 (CORRECTED) | Conway et al. 1991 (PR l.181, l.2122) | university cognitive-psychology course | T | **OFF** | ext |
| LC_rho | −[sealed]–[sealed] | Kibble & Johnson 2011 (PR l.182) | medical students | T | **OFF** | ext |
| LF_rt | ≤ −[sealed] | K3-i (PR l.185) | not recorded in this search | Lab/Obs | PART (unknown) | not found |
| TF_ratio | [sealed]–[sealed] | Gentner et al. 2003 (PR l.186) | adults (management students) | Lab | **OFF** | ext |
| TG_routine, TG_ratio | ≤ [sealed]; ≥ [sealed] | Schwartz et al. 2011 (PR l.187) | grade 8 | T | **OFF** | ext |
| IL1_d1 | [sealed]–[sealed] | Rohrer et al. 2015; Brunmair & Richter 2019 (PR l.188) | grade 7 (Rohrer); meta pooled. On-age study in repo: Taylor & Rohrer 2010, grade 4 / ages 10–11 | T | **OFF** (on-age alternative exists) | repo: Lit `K49…md:43, 47, 132` |
| AT1_d | [sealed]–[sealed] | Mezulis et al. 2004 meta (PR l.220) | all ages pooled (meta reports age differences) | SR | PART | ext |
| AT3_quit, AT3_beta | −[sealed] to −[sealed]; [sealed]–[sealed] | Burnette et al. 2013 meta (PR l.222) | pooled | SR | PART | ext |
| AT4_r | > 0 (sign only, CORRECTED) | Sisk et al. 2018 (PR l.223; RV `2026-11-04-at4-blind-target-review.md`) | by age: children .19 [.16, .23], adolescents .15, adults .02 | SR + T | ON (stratum) | repo: RV at4 review l.16, l.29 |
| AT5_d | −[sealed]–[sealed] | Sisk 2018 [sealed]; Yeager et al. 2019 (PR l.224) | pooled; Yeager grade 9 | T | PART | repo: `DATASETS.md:155` (Yeager grade 9) |
| RF1_d | [sealed]–[sealed] | Schroeder & Kucera 2022 meta (PR l.379) | pooled | T | PART | ext |
| NWa_r | [sealed]–[sealed] | Kim 2005; Gerwig et al. 2021 (PR l.271) | pooled | T | PART | ext |
| NWc_gap_sd | 2–4 | Bilalić et al. 2008 (PR l.272) | adult chess players | Lab | **OFF** | ext |
| NWi_wicked | 1.0–3.0 (CORRECTED) | Silvia et al. 2008; Hass, Rivera & Silvia 2018 (`targets.py` CORRECTED comment; RV `2026-11-04-nwi-band-blind-review.md`) | adults (undergraduates) | rated tasks | **OFF** | ext |
| KPa_intuitive | ≥ [sealed] | Steinberg & Sabella 1997 via Bao & Redish (PR l.240) | physics students (university / high school) | T (MC vs CR) | **OFF** | ext |
| KPb_before, KPbT_strong, KPbT_weak_e, KPbT_weak_n | [sealed]–[sealed]; [sealed]–[sealed]; [sealed]–[sealed]; [sealed]–[sealed] | Bao & Redish 2006 (PR l.241, restated l.2080–2120) | introductory university physics (FCI) | T | **OFF** | ext |
| KPc_l1, KPc_ratio | .70–.85; 3–5 | Bao & Redish 2006 (PR l.242) | as KP-b | T | **OFF** | ext |
| KPg_gap | ≥ [sealed] | diSessa et al. 2004; band by judgement (PR l.243) | interview studies, older school / college students | Lab | **OFF** | ext |

## 2. v8f calibration rows (`V8F_CALIB`, 14)

| Key | Band | Source (where set) | Source age / grade | Instr. | Match | Age provenance |
|---|---|---|---|---|---|---|
| V8E_r_value_beta (EY1) | .59–.85 | K39 EY1: Paschke 2025; Arens 2019 | Germany, ages 8.0 and 8.8; Grade 5 | SR (latent) | **ON** | repo: Lit `K39…md:71–81, 107` |
| V8E_stab_value (VS9) | .43–.80 | K40 VS9 (PR l.3166) | Germany G2–6, ages 8–12; Garon-Carrier's .31 at 7–8 excluded | SR | **ON** | repo: Lit `K40…md:127` |
| V8E_C2_class_support | .16–.76 | Lazarides 2019 Table 5 (PR l.2507) | grade 5 → 6 (about 10.5–12) | SR | ON (edge) | repo: PR l.2470–2471 |
| V8E_r_P_value_within_a70 | .18–.29 | Lazarides 2019 (PR l.2471 "w_P") | grade 5 | SR | ON (edge) | repo: PR l.2470–2472 |
| V8F_EY4_within_r | .33–.77 | K39 EY4: Paschke 2025 | Germany G2–4, ages 8–10 | SR | **ON** | repo: Lit `K39…md:110`, `K40…md:124` |
| V8E6_VS6_within_ar | .17–.76 | K40 VS6: Paschke 2025 | Germany G2–4, ages 8–10 | SR | **ON** | repo: Lit `K40…md:124` |
| V8E_ach_to_value | .09–.14 | K25: Garon-Carrier 2016 Fig. 2; Vu 2024 (PR l.2473, l.3199) | Quebec grades 1–4 (about 7–10); Vu meta pooled | T + SR | PART | repo: Lit `K25…md:101`; PR l.3168–3169 |
| V8E2_r_sc_pre | .27–.44 | TIMSS 2015/2011 Grade 4; Putwain 2019 Year 6 (PR l.3209, l.3250) | about age 10 | T + SR | **ON** | repo: `RV/2026-11-01-r-sc-pre-blind-target-review.md:15, 28–30` |
| V8E_r_value_pre | .06–.32 | Garon-Carrier Grades 1/2/4; Lepper 2005 grades 3–8 (`RV/2026-11-01-v8f-r2-design-and-stub.md:56`) | ages about 6–14 | T + SR | PART | repo: same line |
| V8E5_effort_on_value_given_sc | .25–.45 | Guo 2016, single study (PR l.2927; `RV/2026-11-01-v8e4-draft-registration.md:73`) | Grade 9 (about 15) | SR | **OFF** | repo: Lit `K35…md:127` |
| V8E_r_effort_pre | .25–.35 | K25: Lei 2018 meta | pooled | SR + T/G | PART | repo: Lit `K25…md:105` (ages not given) |
| V8F_TE1_r_effort_score | .05–.30 | K42 TE1: Eklöf 2008; Butler & Adams 2007; O'Neil 2004 | Sweden Gr 8; PISA age 15; US Gr 12 | SR + T | **OFF** | repo: Lit `K42…md:141` |
| V8F_TE3_effort_given_sc | .015–.21 | K42 TE3: Penk 2014; Eklöf 2008 | German Gr 9; Sweden Gr 8 ("ages 14–18, disclosed") | SR + T | **OFF** | repo: Lit `K42…md:143`; `RV/2026-11-01-v8f-r2-design-and-stub.md:68` |
| V8E4_PF2_value_direct | −.10–.06 | K35 PF2: Putwain 2019; Penk & Richter 2017; Guo 2016 (PR l.2890) | England Year 6 (10–11); German Grade 9 | SR + T | PART | repo: PR l.2890–2891 ("ages 10–15"); Lit `K35…md:119` |

## 3. Self-concept and reciprocal-effects rows (`V8F_SC_ROWS`, `V8F_RE_ROWS`, `V8F_RE2`, `V8F_P2_SC`)

| Key | Band | Source | Source age / grade | Instr. | Match | Age provenance |
|---|---|---|---|---|---|---|
| DC1_near | −.03–.10 | Marsh et al. 2015 (+ Möller 2020, Jansen 2015 direction) (K14 row, Lit `K14…md:293`) | ages 14–15 (Jansen: grade 9) | **G** (midterm grades) + SR | **OFF** | repo: `RV/2026-11-04-dc-bands-blind-review.md:74` |
| DC2_far, DC2_gap | −.15 to −.03; .04–.22 | Marsh et al. 2015 (Lit `K14…md:294`) | ages 14–15 | **G** + SR | **OFF** | repo: same, l.74 |
| DC3_near_ratio, DC3_far_ratio | −.05–.15; −.25 to −.05 | Marsh et al. 2015, derived (Lit `K14…md:295`) | ages 14–15 | **G** + SR | **OFF** | repo: same, l.74 |
| DC4_near_minus_far | .15–.55 | Marsh et al. 2015 (Lit `K14…md:296`: "Age 14–15: at age 10 expect the low end") | ages 14–15 | SR | **OFF** | repo: same, l.76 |
| DV1_r_maths_verbal | .15–.35 | Wan et al. 2021; Möller 2009, 2020 (Lit `K14…md:305`) | Grades 1–4 .32, 5–8 .18; "before Year 7" .27 | SR | **ON** | repo: Lit `K14…md:305` |
| BF1_context | −.35 to −.10 | Fang et al. 2018; Marsh & Hau 2003 (Lit `K14…md:298`) | pooled; Marsh & Hau age 15; "at primary age about 0.2" | T/G + SR | PART | repo: Lit `K14…md:213, 298` |
| BF2_ratio | −.70 to −.25 | derived from BF1 and matching paths (Lit `K14…md:299`) | as BF1 | — | PART | repo |
| RE1 | .08–.20 | Wu et al. 2021 meta; Marsh et al. 2024 (Lit `K14…md:300`) | pooled; Marsh 2024 ages 11–12 to 15–16 | T/G + SR | PART | repo: Lit `K14…md:303` |
| RE4_coef, RE4_r | .35–.65; .55–.80 | Marsh et al. 2024 Table 2 (Lit `K14…md:303`) | ages 11–12 to 15–16 ("younger children are less stable, so the lower ends apply") | SR | **OFF** | repo: Lit `K14…md:303` |
| V8F_RE2 (RE2) | .03–.13 | Wu 2021; Valentine et al. 2004; Marsh 2024 (Lit `K14…md:301`) | pooled; Valentine age < 11 stratum .09–.11 | T/G + SR | PART (on-age stratum) | repo: Lit `K14…md:139, 301` |
| V8F_P2_SC | −.05–.25 | Möller 2009 (as P2_self_concept) | pooled; DV1 is the age-matched replacement | SR | PART | repo: Lit `K14…md:305` |

## 4. `BANDS_1101B` (4)

| Key | Band | Source | Source age | Instr. | Match | Age provenance |
|---|---|---|---|---|---|---|
| P1_share_1101b, P1_gain_1101b | [sealed]–[sealed]; [sealed]–[sealed] | as P1 | corpora as P1 | Obs | PART | as P1 |
| H1_bottom_1101b, H1_top_1101b | [sealed]–[sealed]; [sealed]–[sealed] | Wood & Wood 1999 | aged 14–15 | Obs + T | **OFF** | repo: `RV/2026-11-01-p1-sl1-h1-target-review.md:43` |

## 4b. `STAGED_HELDOUT_1` (4; from the next registration)

| Key | Band | Source | Source age | Instr. | Match | Age provenance |
|---|---|---|---|---|---|---|
| IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive | [sealed]–[sealed]; < [sealed]; [sealed]–[sealed]; > [sealed] | Koedinger, Carvalho, Liu & McLaughlin 2023 (PNAS), Results and SI Table S1 | 27 DataShop datasets pooled: 8 upper elementary (grades 4–6), 5 middle, 3 high school, 11 college | Obs (logs) | PART | repo: SI Table S1 grade column, read 5 Nov 2026 (iafm.py docstring; `RV/2026-11-05-firm-target-candidates.md` C1, C2) |

## 5. Bands left out of `bands()` (reported, not counted), for completeness

SL1_err: BKT slip bound, LISP tutor for university students (`RV/2026-11-01-p1-sl1-h1-target-review.md:28`), OFF.
AT2_r: ≤ .35, Grade 8 chosen ("Grade 11 would give 0.20"; "The age is chosen, not derived") (`RV/2026-11-04-target-review-P7-RG1-G2-AT2.md:198–203`), OFF.
G2_heavy: Baker 2004, middle school, OFF. M4_reciprocity, M4_downhill: Dutch 12–14, OFF. KPa_diff: university physics, OFF.
P7_item_ratio: XES3G5M, PART. PS1/PS2: ASSISTments skill builders, middle school (ext), OFF. M3: adults' numeric
networks (Becker 2017; `targets.py` TARGET_IN_DOUBT), OFF. T1_pass_share: as T1, OFF.

## 6. Counts

105 distinct keys across the eight structures (73 + 14 + 9 + 3 + 1 + 1 + 4; `CORRECTED`'s 8 keys are already in §1).
- ON (source inside 8–11): 12 (P5_rich_pt, P8_pre_post, P13, AT4_r stratum; EY1, VS9, C2, within r(P, value), EY4, VS6,
  r(SC, pre); DV1). C2 and r(P, value) sit at the upper edge (grade 5 → 6).
- **OFF: 48** (patterns 35, V8F_CALIB 3, SC rows 6, RE rows 2, 1101b 2).
- PART: 45, of which 31 rest on age-pooled meta-analyses or mixed corpora, and 5 have an on-age stratum in a repo
  file that the band was not set on (PH grades 1–6; LA_diff ages 6–10; RE2 Valentine < 11; AT4 children; IL1's
  Taylor & Rohrer grade 4).

## 7. Age trends the literature notes already hold

| Quantity | What changes with age | Size and sources | Where | Strength for a function of age |
|---|---|---|---|---|
| Self-concept differentiation (maths–verbal SC r) | falls with grade | Wan et al. 2021 (142 samples): .32 [.26, .37] Grades 1–4, .18 [.12, .23] Grades 5–8, −.01 Grades 9–12/13; slope b = −.06/grade [−.06, −.05]; ability self-concepts alone b = −.06 [−.07, −.04]; holds within longitudinal samples. Marsh 1989: decline Grades 2–5, none after; Marsh & Ayotte 2003 Grades 2–6 declining | Lit `K14…md:217–246`, rows DV1, DV2 (`K14…md:305–306`) | **Good** (meta slope with CI); the one dispute is whether it flattens after Grade 5 |
| Near vs far SC structure (DC4) | near–far contrast emerges by adolescence | age 10 latent −.05 to +.15, far pairs positive (.23–.32) (Guo 2018; Wan/Möller); ages 14–15 near .32–.45, far −.22 to −.10 (Marsh 2015) | `RV/2026-11-04-dc-bands-blind-review.md:61–76`; Lit `K14…md:94, 296`; `out/audit/beliefs.md:226–252` | Two age points, different studies and instruments; QUEUE proposes psi(age) "~0 at 9, rising by 14–15" |
| Dimensional comparison strength | dimensional weight grows, social weight falls with age | Wolff & Möller 2022 IPD (N 45,248): "Older students showed weaker social comparison effects but stronger dimensional comparison effects" (ABS, direction only); age-10 paths about half adolescent ones (Guo 2018 vs Marsh 2015) | Lit `K14…md:241–246`; `RV/2026-11-04-dc-bands-blind-review.md:63` | Direction only; size from two studies |
| Expectancy–value coupling | rises on observed composites; flat on latent after age 8 | observed .23 (Grade 1) → .53 (Grade 6) (Wigfield 1997, secondary); latent .72–.80 (Grades 2–3), .62–.72 (Grades 5–9) | Lit `K39…md:83–90, 112` (EY6) | Weak: direction differs by measure (K39 makes EY6 report-only) |
| Value and SC stability | rises with age | value 1-year stability .31–.42 at 7–8 (Garon-Carrier, 2-year lag) vs .48–.75 at 8–12; carry-over and stability rise Grade 2 → 4 (Paschke); rank-order stability rises while the mean falls (Gottfried 2001, K5 MD5); SC ≈ .1 more stable than value (Arens; equal in Paschke); younger children less stable (Marsh, Craven & Debus 1998 ages 5–8; RE4 note); SC lag-1 .66–.78 at 11–16 | Lit `K40…md:87, 111, 127–130`; `K5…md:524`; `K14…md:227–232, 303` | Moderate: direction replicated; slope from a few points |
| Optimism / mean motivation decline | competence beliefs and intrinsic motivation fall across school | Lepper 2005: intrinsic motivation grade 3 → 8 d ≈ 0.9 (≈ .18 SD/grade), linear trend ≈ 96% of between-grade variance; Scherrer & Preckel 2019: mean Δ ≈ −.108 over 1.65 years (≈ −.065/yr), maths SC among the declines, transition not a moderator; Jacobs 2002: decline from grade 1, maths largest. Model: OPT0 .2, OPT_SLOPE .04/yr (`world.py:558, 1985`), carried as K5 MD2 (Lit `K14…md:29`) | Lit `K5…md:520–524` | **Good** for the mean decline (two meta/large studies) |
| r(SC, achievement) and r(value, achievement) | rise with age | SC .35–.45 at 9–11, .40–.50 at 11–14; intrinsic value .10–.25 at 7–11, .20–.32 at 11–14; Lepper: r(intrinsic, tests) ≈ .27 positive at every grade 3–8 | Lit `K25…md:101–103`; `K5…md:525` | Moderate (banded by age range) |
| Mindset–achievement r | falls with age | children .19, adolescents .15, adults .02 (Sisk 2018, Q(2) = 72.8) | `RV/2026-11-04-at4-blind-target-review.md:16` | Good (meta moderator) |
| Summer loss by grade | maths loss falls slightly from grade 3 to 5 | NWEA maths ≈ .32, .27, .23 spring SD after grades 3, 4, 5; 25–34% of the year's gain; summer/school SD ratios .8, 1.1, 1.3; share losing ≈ 89/82/78%; ECLS-K:2011 ages 6–7 near zero (−.05 to a small gain); vendor tests disagree by 10× | Lit `K15-summer-learning-loss.md:90–106, 140–157`; `RV/2026-11-04-su5-blind-target-review.md` | Moderate: one vendor gives the by-grade slope; estimator-dependent (K15 CAUTION) |
| Forgetting / retention rate by age | — | **Not found.** No note sizes forgetting rate by age. Nearest: Lyon & Flavell 1993 (children know forgetting happens by age 4; Lit `K10…md:244–249`); Donner & Hardy 2015 strategy-transition rate falls with age (Lit `I3…md:298`); the retention floor is unsourced (`a working note not in this repository` "Retention floor") | searched Lit `H1`, `H2`, `K10`, `K11`, `F5`, `K48`, `out/audit/memory.md` | Gap |
| Other age moderators held | | parent homework help: grades 1–6 +.06, middle school negative (Patall 2008; Lit `K49…md:180`, `K18…md:131`); self-explanation ≈ .48 / .43 / .61 elementary / high school / university, drawing ≈ 0 to grade 4 (Lit `K20…md:204`); help-seeking social-comparison concern grows with age (Newman & Schwager 1993, Lit `K17…md:11`); executive function differentiates by mid-adolescence (Lit `F5…md:213`); capacity grows with age (`world.py:286–289`, K5) | | Direction only, mostly |
