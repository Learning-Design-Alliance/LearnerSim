# Wiki observation batches: source flags triaged against the simulator (27 Nov 2026)

The learning-wiki session recorded the simulator's sources as observation records (learning-wiki #614-#634) and listed
the places where an article disagrees with a figure the simulator uses. This file triages every one of those flags
(the earlier ones and the ones added after batches 4-16). The six sources settled on 27 Nov (Rau 2010, Starch &
Elliott, Miller & Brownell, Marinelli 2021, Kievit 2019, Johansson 2024; `source-flags-2026-11-27.md`) and O'Neil 2005
are not repeated.

Read by: claude/unspecified (sub-agent, source triage). Not blind: the reader saw the simulator's values before reading
each source. A wiki flag is a lead, not a source: where a copy could be reached it was read here (the column "verified
against" says which); where it could not, the row says so and nothing was changed on the wiki's word alone, except
three wording changes that only weaken or attribute a statement (marked).

**Classes.** (a) already correct, already disclosed as the simulator's own derivation, or the flagged figure is not
used. (b) a citation or wording fix only; applied here unless the file is read by the running row-31 ensemble, in which
case it is listed under "Deferred until the ensemble ends" with the exact edit. (c) a number the simulator uses, or a
unit it reads it in, is wrong or misread; not changed; the row gives what the source prints, what reads it, whether the
V1 calibration scores it, and the likely effect.

**What the running ensemble reads (checked before any edit).** `emulator_v6.py` jobs import a frozen copy of the model
taken from git at the B1 base commit (`freeze`: `git show <commit>:<file>` for `emulator.FILES`), and `trace` lists only
`layout.py` and `targets_files.py` as repository files a job opens. The parent process reads the target registry
(`targets.yaml`, `targets-2.yaml`, `targets-3.yaml` through `targets_files.load`) and the emulator's own folder. So no
edit was made to `world.py`, `targets*.yaml`, `constants.yaml`, any file in `emulator.FILES`, `layout.py`,
`targets_files.py` or `emulator/`. Edited here: `ontology/claims.yaml`, `mechanisms.yaml`, `diag/SOURCE-CHECKS.md`,
`diag/CLOCK-SLEEP-JOINT.md`, `out/release/disclosures-draft.md` (none is read by the ensemble or by `world.py`).

**Scored in V1.** "Scored" below means the row is one of the 37 rows of `emulator/fit-config.json` (the calibration's
tuned set); held-out, diagnostic and report-only rows are named as such.

## Counts

90 distinct flags (92 rows; rows 8 and 13 repeat rows 3 and 5).

| class | flags | applied here | deferred (ensemble) | left for the main session |
|---|---|---|---|---|
| (a) | 70 | | | |
| (b) | 13 | 8 | 4 | 1 (row 3, a dated pre-registration line) |
| (c) | 7 | | | 7 (one scored: G2_share) |

## Triage

| # | source | flag (short) | simulator location | class | what changed or is proposed | verified against |
|---|---|---|---|---|---|---|
| 1 | Tetzlaff et al. 2025 | Table 1 is dummy-coded; non-primary rows are differences | P4_expert staged band and `target_uncertainty.py` use Primary (REF) [sealed] [[sealed], [sealed]]; disclosures use novices -.29 [-.84, .27]; `reviews/2026-11-10-second-grader.yaml` reads secondary -.10, higher ed -.09 as stratum nulls | c | Confirmed: the note says "REF - used as reference category in dummy coding" and p-values test against Primary. Stratum effects are about -.36 (secondary) and -.35 (higher ed). Every value the simulator scores uses the REF row, which is right. Only the review record's supporting sentence is wrong; no band rests on it. P4_expert is held-out, not scored. Effect on V1: none. Note added to SOURCE-CHECKS | publisher PDF (David's copy), Table 1 p. 6 |
| 2 | Baker et al. 2004 | 3% is a share of 20-s observation windows, not of attempts | `targets.yaml` G2_share (size clause "share of attempts gamed .01-.06 (about 3%)"); `patterns.py` reads share of attempts flagged gaming | c | Confirmed: "gaming the system (3%)" of observations; an observation is coded gaming only with "several such actions" in its 20 s (Method). Both blind graders noted the unit; the clause text still says attempts. **Scored** (fitted by GAME_BASE, GOAL_SCALE). Direction: a gamed window holds several fast attempts, so the share of attempts gamed is higher than 3%, plausibly two to four times. The band is low for the quantity the world reads, so the fit holds gaming too rare; G2_heavy (diagnostic) and G2_partial (held-out) inherit it. Size: local to the gaming rows; through GOAL_SCALE a small pull on the goal rows. Not changed | HAL author copy, Method and Results |
| 3 | Baker et al. 2004 | the [sealed] interval [sealed] to [sealed] is not printed | `targets.yaml` G2_partial (band; held-out); `PREREGISTRATION.md` l. 4502 calls it "Baker et al. 2004's own 95% interval" | b | targets.yaml already says Fisher CI of the partial r (n 70), derived. Only the pre-registration's dated sentence is wrong; it is a registration record, so it is left for the main session (a dated correction line, not an edit of the old text) | HAL author copy (no interval printed) |
| 4 | Cepeda et al. 2008 | the 35-day d of 0.6 does not fit t(111) = 8.9 | `diag/row405_e10_diagnosis.py` records "d": 0.6 beside the 59% gain | c | Confirmed in the manuscript: d = 0.6 with t(111) = 8.9; 2t/sqrt(df) = 1.7. Probably a misprint for 1.6 or 1.7; the published version was not reached. Nothing reads the d (row 405's band uses the 1.59 ratio). Effect: none. Note added to SOURCE-CHECKS | eScholarship manuscript (David's copy) |
| 5 | Cepeda et al. 2008 | ratios 1.10, 1.59, 2.11 are the simulator's | `diag/row405_reread.py` "source ratio 1.59, p. 1099"; review notes | a | They are the printed gains (10, 59, 111%) plus one; "source ratio" is fair. Noted in SOURCE-CHECKS | manuscript, p. 1099 text |
| 6 | Burnette et al. 2013 | ego-threat B = .104 text vs -.104 Table 2 | none (the simulator uses the abstract's helpless and expectancy r) | a | Not used | not read here |
| 7 | Simonsmeier et al. 2021/2022 | rP+ .534 (abstract) vs .531 (Results); I2 96.93 vs 96.94 | `PREREGISTRATION.md` l. 310 quotes .534 | a | Both printed; .534 is the abstract's. No band uses it | publisher PDF (David's copy), abstract and Results |
| 8 | Baker et al. 2004 | interval not in the article (listed twice in the wiki report) | as row 3 | - | duplicate of row 3, not counted | |
| 9 | Garon-Carrier et al. 2016 | [.17, .27] not printed | review and grade records | a | Already labelled "derived" everywhere | not re-read |
| 10 | Simonsmeier et al. | .091 and duration moderators are in Supplementary Table S1 | `target_uncertainty.py`; reviews | a | Already cited to Supplementary Table S1 | not re-read |
| 11 | Koedinger et al. 2023 | 8.84 observations per student-KC is in SI Table S1 | `iafm.py`; `targets-3.yaml` | a | Already cited to SI Table S1 | not re-read |
| 12 | DeCaro & Rittle-Johnson 2012 | d .39, .20, -.13, .02 are the simulator's | `ontology/claims.yaml` (two claims) | b (applied) | The conceptual claim already carries `computed_from`. The procedural claim did not: its note now says the d values are computed from Table 2's cell means and SDs, the paper printing only Fs < 1. Recomputed: posttest -.13, retention +.02, conceptual retention +.20 | author copy (David's), Table 2 p. 560 |
| 13 | Cepeda et al. 2008 | ratios are conversions (listed twice) | as row 5 | - | duplicate of row 5, not counted | |
| 14 | Kornell et al. 2009 | Exp 4 vs Exp 2 is not a tested contrast | not used (SOURCE-CHECKS row 56 lists the equal-time ratios per experiment, not a contrast) | a | | not re-read |
| 15 | Bao & Redish 2006 | [sealed], [sealed], [sealed] are Steinberg & Sabella's; secondary in Bao | `targets.yaml` KPa_intuitive (held-out) | b (deferred) | The locator already names Bao & Redish pp. 5-[sealed] Proposed: state that the 36% is printed by Bao & Redish and not in Steinberg & Sabella (1997), which prints only the first-law pair. Exact edit below | not re-read (Steinberg & Sabella scan read by the wiki) |
| 16 | Shavelson et al. 1999 | OCR misreads (".063" for 0.63) | `out/release/disclosures-draft.md` l. 301, `mechanisms.yaml` l. 6131, `constants.yaml`: .65 / (.79 + .47) = .52 | a | Table 2 (p. 66) read from the page image: pt 0.65, pto 0.79, ptom,e 0.47 (18.70%). The simulator's figures are right | scan, page image of Table 2 |
| 17 | van der Maas & Molenaar 1992 | thresholds [sealed] and [sealed] are the simulator's | `targets-2.yaml` P10_spurt, P10_var_ratio (held-out) | a | `declared_mismatch` already says "no source magnitude" | |
| 18 | Steinberg & Sabella 1997 | the article prints only the first-law pair; +11, +14, -7, -2 not printed; 36% is Bao's | `targets.yaml` KPa_diff (diagnostic): citation says "The 1997 article was not obtained" | b (deferred) | The article is now in hand (David's copy, 24 Nov). Proposed edit below: the article prints 90% vs 54% (N 28); the other four contrasts come from Sabella (1999) and the authors' slides | not re-read here |
| 19 | Pan & Rickard 2018 | N 10,396 and application d [sealed] in the manuscript vs the simulator's 10,382 and [sealed] | `targets-2.yaml` LE_d graders; `ontology/claims.yaml` testing-effect-transfer | c (N: a) | N: the version of record's abstract prints N = 10,382, so the simulator is right. The application/inference .32 (claims.yaml, from the online-first PDF) against the manuscript's .33 is unresolved: the version of record's table was not reached. Nothing reads the category value (LE_d is diagnostic and uses [sealed]). Effect: none | VoR abstract (OpenAlex); table not reached |
| 20 | Sinha & Kapur 2021 | Table 4 intervals exclude their estimates; k 25 from Table 1 | `ontology/claims.yaml` B8 | a | Already recorded ("cannot be read as this subgroup's CI"; k from Table 1 p. 769) | not re-read |
| 21 | Sala & Gobet 2017 | WM passive interval 0.18 [-0.09, 0.26] | not used | a | Printed as such in the 2017 review (checked) | PMC5724589 |
| 22 | Yeager et al. 2019 | school-achievement interaction B = [sealed] ([sealed], [sealed]) | `targets.yaml` AT5_d graders use the lower-achiever interaction B = [sealed] [[sealed], [sealed]] | a | Different interaction; the simulator's is printed (p. 4 / Methods). AT5_d is held-out | Nature open PDF |
| 23 | Richland et al. 2009 | Exp 4 SEs printed inconsistently; ratios and SE of d are the simulator's | `diag/row72_73_switches.py` B7_PUB; SOURCE-CHECKS row 73 | a | Uses the printed d .45 and the 2.0/3.0 SE sentence; the SE of d is labelled "from the group sizes" | publisher PDF (David's copy), p. 249 |
| 24 | Rickard 1997 | CMPL parameters drawn only | not used as values (citation only) | a | | |
| 25 | Kim 2005 | Table 1 swaps above/below IQ 120; Tables 9-10 titles swapped | `targets-2.yaml` NWa_r uses the abstract's [sealed] and Table 8's elementary [sealed] | a | The flagged rows are not used | not re-read |
| 26 | Fang et al. 2018 | primary interval [-0.29, -0.29] | `targets.yaml` BF1_context (**scored**), `target_uncertainty.py` | a | Already recorded as "no valid interval"; band [-.35, -.10] does not use it | Frontiers open PDF, Table 3 |
| 27 | Ginns 2006 | senior-primary k 2 pair is not the pair Table 1 codes | `diag/SOURCE-CHECKS.md` (rows 196, 245) | b (applied) | Confirmed: Table 1 codes Bobis Exp 4 "senior primary" and Mwangi Exp 2 "junior primary". Dated correction added under the row-245 entry. SA1 uses .78 and .46, not the 1.02 | manuscript (David's copy), Tables 1-2 |
| 28 | Gerwig et al. 2021 | pooled r corrected for attenuation | `targets-2.yaml` NWa_r | a | Already recorded (Gerwig disattenuated, Kim observed; band built from age-adjusted values) | |
| 29 | Kang & Pashler 2012 | condition means in the figures; null d about .05 is the simulator's | `diag/SOURCE-CHECKS.md` | a | Already computed and shown there | |
| 30 | Smith & Karpicke 2014 | Exp 3 13% vs Table 6 .97/.80 | not used (graders use Exp 4) | a | | |
| 31 | Pardos et al. 2014 | scaffold t values; F [sealed] vs [sealed]; [sealed] from a removed step | G2_partial grade record cites "Pardos 2014 Table 9" for direction | a | Direction holds from the printed r = -.25, t(760) = -8.71 (Results); Table 9's -8.27 is from a step later removed, so Table 9 is the wrong locator in a grade record (not edited) | JLA open PDF |
| 32 | Goetz et al. 2007 | alpha .93 above the text's range | not used | a | | |
| 33 | Sadler et al. 2013 | teacher-knowledge sizes drawn only; Table 3 reference row unnamed | `targets-3.yaml` mapping locators | a | No figure value used | |
| 34 | Crouch & Mazur 2001 | 6% is a share of all pairs; 5:1 is the simulator's | `targets-2.yaml` M1_switch_rw, M1_asymmetry (diagnostic) | a | Already: unit "share of ALL answer pairs"; ratio "derived, ours" | publisher PDF (David's copy), Fig. 4 |
| 35 | Marsh 1984 | no reading x maths correlation printed | `targets.yaml` AT2 note ("a sized band would need Marsh 1984") | a | Not used as a value | |
| 36 | Sala & Gobet 2016/2017 | 0.34 [[sealed], [sealed]] and active-control [sealed] are the 2017 review's | `targets-2.yaml` P3_d10 graders cite Sala & Gobet 2017 Table 1 and text | a | Both are printed in the 2017 review, which is what the simulator cites. Citing the 2016 chess meta beside it is optional | PMC5724589 (Table 1, text) |
| 37 | Tatel & Ackerman 2025 | 6.5 months is a linear model's half-loss, not a half-life | `constants.yaml` KC_HALF (already "wrong quantity"); `mechanisms.yaml` certainty source "hyperbolic loss while unused, half-life" | b (applied) | The certainty source now says what 6.5 months is. The longer note (l. 1451) and constants.yaml were already right | publisher PDF (David's copy), abstract and Discussion |
| 38 | Marsh et al. 2024 | N 3527 vs 3370; .71 vs Table 2; .15, .54, .108 derived | `targets-2.yaml` RE1-RE4 (RE1, RE2, RE4_coef, RE4_r **scored**) | a | The records use N 3370, quote Table 2's lag-1 values and call .54 and .108 derived | not re-read |
| 39 | Olds et al. 2010 | 45- and 30-minute SDs are the simulator's choices | `constants.yaml` WD_SL_* | a | Flagged `judgement-within-source` | |
| 40 | Snell et al. 2007 | bedtimes drawn in Fig. 2 only | `constants.yaml` locator "Fig. 2" | a | | |
| 41 | Siegler & Stern 1998 | next-session values read off Fig. 6 | `diag/row408_constant_rivals.py` "pp. 387-388 and Fig. 6" | a | Cited to the figure | |
| 42 | Lei et al. 2018 | Western .354 vs Eastern .377 wording reversed | `targets-3.yaml` V8E_r_effort_pre (**scored**) uses the overall .350 | a | The subgroup numbers are recorded as printed; not used | |
| 43 | Rodriguez 2003 | stem-equivalent interval differs p. 177 vs Table 6 | not used | a | | |
| 44 | Kai et al. 2018 | 10% not printed; no kappa | `targets-2.yaml` PS2_quit (diagnostic) | a | Graders already say "derived by division, not printed" | |
| 45 | van Rijsewijk et al. 2018 | 45-49% cited from another study | `targets-2.yaml` M4_reciprocity (diagnostic) | a | Already recorded as secondary | |
| 46 | Hass et al. 2018 | .746 and .601 derived | `targets-2.yaml` NWi_wicked (diagnostic), `targets.py` | a | Citation says "derived in K54" | |
| 47 | Guo et al. 2016 | N 1,868 vs 1,978 | not used | a | | |
| 48 | Fritz et al. 2023 | text betas vs Table 5 r | `targets.yaml` G4_map (held-out) uses Table 4 [sealed] and Table 5 r | a | | |
| 49 | Norman et al. 1985 | generalizability .60 / .07-.37; kappa .12 vs .06 | `page/theory.md` (qualitative sentence only) | a | No value used; now in the article register | |
| 50 | Corbett & Anderson 1995 | third-test [sealed] vs [sealed]; Exp 4 errors are Exp 3's | `targets-2.yaml` SL1_err (diagnostic, direction only; graders read the CMU tech report) | a | The direction (slip > 0) holds on any of the figures | not re-read |
| 51 | Muldner et al. 2011 | self-correlations, not split-half reliabilities; no Spearman-Brown | `ontology/claims.yaml` gaming-split-half-reliability; `out/release/disclosures-draft.md` section 31 | b (applied) | The world's reading is also an uncorrected split-half r (`diag/row204_goal_gaming.py`), so the comparison was right; the claim note and the disclosure now say so | author copy (David's), section 4.2, p. 115 |
| 52 | Potkin & Bunney 2012 | +12.6 and SE 5.5 not printed | `diag/CLOCK-SLEEP-JOINT.md` table; `diag/row401_joint_fit.py` | b (applied) | Table 1 prints 7.37 (SD 1.74, n 19) vs 6.11 (SD 1.60, n 18); the gap and its SE are derived (recomputed: 12.6, 5.5). The table now says so | PLOS ONE open PDF, Table 1 |
| 53 | Workman et al. 2023 | ≈.32 and ≈.39 SD and .06/.19 not printed | `targets-2.yaml` P13_summer_loss (**scored**) locator | b (deferred) | One grader already says the conversions are not printed; the source locator does not. Exact edit below. Band unchanged | not re-read |
| 54 | Putwain et al. 2019 | no observed r .34; value path -.01 text vs .01 Table 4 | `targets-3.yaml` V8E4_PF2_value_direct (**scored**), V8E2_r_sc_pre (**scored**); `PREREGISTRATION.md` l. 3214 "≈ .34 observed" | a | The in-force records already give Table 4 .01 and the text's -.01, and use the latent .35/.37 (Table 3), not .34. The pre-registration line is historical | |
| 55 | Banerjee et al. 2025 | counts in the supplement | not used | a | | |
| 56 | Penk & Richter 2017 | value -> post -.05 not readable | `targets-3.yaml` V8E4_PF2 (superseded grade only; in-force locator says "not read") | a | | |
| 57 | Mwangi & Sweller 1998 | no effect sizes printed; d, g and pooled .46 are the simulator's | `out/release/disclosures-draft.md` section 19; `diag/final_rescores.py` SA1 | a | Already "pooled by inverse variance" and d "from the means and SDs" (SOURCE-CHECKS) | |
| 58 | Kitchener et al. 1993 | no paired d; F(1, 363) = 59.99 | `targets-2.yaml` P6_support (diagnostic) | a | derivation: "Direction only; the band width is a judgement"; graders quote the F | |
| 59 | Cutrona et al. 1984 | no maths-verbal figure | `targets.yaml` AT2 graders (secondary, unread) | a | Not used as a value | |
| 60 | Payne et al. 2012 | 5.8 is the sleep-interval forgetting, not a sleep-minus-wake gap | `diag/CLOCK-SLEEP-MECHANISM.md` l. 144, 209 ("sleep against wake over 12 h: Payne +5.8"); P5 band +2 to +13 in the row-401 design notes | c | Confirmed: "forgetting across 12 hr intervals including a night of sleep ... averaged 5.8%" (Results, Fig. 4c). Not one of the 37 scored rows; the P5 sleep-against-wake band of the clock-and-sleep work (+2 to +13) keeps Potkin +12.6 and Wilhelm +6 to +8 as anchors, so dropping Payne's figure leaves its lower edge without a printed anchor near +2 to +6. Effect on V1: none. Proposed: drop Payne from the row or replace it with a sleep-minus-wake reading of Fig. 2 | PLOS ONE open PDF |
| 61 | Breuer et al. 2023 | extraction ICCs ([sealed], [sealed]) are printed, not only screening ICCs | `targets.yaml` LA_diff (held-out) reliability note | b (deferred) | Confirmed: extraction ICC [sealed] (sample sizes) and .96 (effect sizes), k 163. Exact edit below. No band changes (the note says no test reliabilities are printed, which stays true) | PMC10154931 |
| 62 | Pavlik et al. 2009 | Algebra log-likelihoods print without a minus | `kt_mechanisms.yaml` (model form only) | a | No value used | |
| 63 | Jerrim et al. 2017 | the simulator's figures are the 2016 EEF report's | `targets-2.yaml` P3_d10 age_match_staged cites the EEF report (ERIC ED581100) | a | Already cited to the report; maths 0.01 [-0.15, 0.16] checked against it. The report is now in the article register | ERIC copy of the EEF report, executive summary |
| 64 | Atteberry & McEachin 2020/2021 | garbled minus; AERJ Table 4 is maths | `targets-2.yaml` P13_summer_loss (**scored**) | a | The locators name the EdWorkingPaper 19-82, whose Table 3 is maths (checked). The AERJ table numbers differ; only the WP was read | EdWorkingPaper PDF |
| 65 | Tudge 1992 | 2.3 and its interval are the simulator's | `targets-2.yaml` M2 (diagnostic, no band), `targets.py` | a | "gives a ratio 7/3 = 2.3" | |
| 66 | Delaney et al. 1998 | slopes are means of per-person slopes; shift counts not assigned | `constants.yaml` (Fig. 3, "no size printed") | a | | |
| 67 | Erbeli et al. 2020/2021 | SEs and p only in figures | `mechanisms.yaml`, `rival_coupling_cc.py` | a | No SE used | |
| 68 | Shin 2023 | Table 3 headings mismatch | `targets-2.yaml` M4_density off-age check (.07/[sealed]) | a | Text-named densities | |
| 69 | Bahrick & Hall 1991 | GRADE x ATIME significant (-1.134, t -2.75) while the authors call it trivial | `mechanisms.yaml` (ABSTRACT read): "ability hardly changes the rate"; used against MEM_TRAIT (report-only, default off) | c | Not verified (no copy reached). If the wiki is right, the article's own coefficients show grades changing the rate of loss, against the sentence the simulator quotes. Feeds no target or band (DF1 is report-only; MEM_TRAIT off in V1). Effect on V1: none. Proposed: read the article and, if confirmed, note the coefficient beside the sentence | not reached (paywalled, no copy in hand) |
| 70 | Cen et al. 2006 | Parallelogram-side figures nearly repeat -area | `kt_mechanisms.yaml` (Eq. 2 form only) | a | | |
| 71 | Bailey et al. 2018 | "stable factors correlate above .90" not in 2018; footnote 2 conflict | `mechanisms.yaml` coupling source note | b (applied) | Confirmed .90 absent from the 2018 article (PMC5776753); the note now says so and that the wiki places it in Bailey et al. 2020 (not read). Footnote 2's ".29 SD (= .18/.63)" is garbled in the source; not used | PMC5776753 |
| 72 | Ashman et al. 2019/2020 | pooled [sealed] [[sealed], [sealed]] is the simulator's | `targets-3.yaml` TG_routine age_match_staged | a | Already "pooled by inverse variance" | |
| 73 | Jiang & Zhang 2021 | [.11, .43] beside r .28 comes from Hidiroglu & Sungur | `constants.yaml` AE_MAP_W | a | The citation already builds the interval from Jiang's beta .11 and Hidiroglu & Sungur's .43 | |
| 74 | diSessa et al. 2004 | [sealed] band not printed; front-matter DOI unknown to Crossref | `targets.yaml` KPg_gap (held-out) | a | "the [sealed] floor is a judgement"; the simulator uses 10.1207/s15516709cog2806_1 | |
| 75 | Gick & Holyoak 1983 | 30/75 and 10% base rate are Gick & Holyoak 1980 | `diag/row408_constant_rivals.py` gick_holyoak | b (applied as a note) | Noted in SOURCE-CHECKS (per the wiki; the 1983 scan has no text layer and was not read); the script is unchanged | not re-read |
| 76 | Abdulghani et al. 2015 | text "more than 0.92" vs Table 1 0.92 | `grading.py` course_exam_kr20 [.92, .94] from Table 1 | a | | |
| 77 | Benden & Lauermann 2022 | preprint, published figures may differ | review record only | a | | |
| 78 | Bastani et al. 2025 | "about fifty" classrooms | `constants.yaml` (judgement note) | a | No count used | |
| 79 | Seol & Jung 2013 | significance stars detached | `targets.yaml` p < .001 for r .32, "checked against the page image" | a | | |
| 80 | Kirya et al. 2025 | item 17 key lost in the text layer | `targets.yaml` reads option B correct | a | B is the FCI key for the elevator item | |
| 81 | Shavelson et al. 1999 | residual 0.47 (18.70%) from the image | as row 16 | a | Confirmed on the page image | scan |
| 82 | Semb & Ellis 1994 | conclusion (c) rests on primary studies | `mechanisms.yaml` cites a different conclusion | a | | |
| 83 | Ofqual 2016 | .947, .994 and SD .275 computed | `grading.py` "computed here from the table's 2015 counts" | a | | |
| 84 | Wigfield et al. 1997 | Grade 6 maths competence-interest .52, not .53 | `out/audit/target-ages.md` l. 145 (".53 (Grade 6) (Wigfield 1997, secondary)"); `mechanisms.yaml` cites direction only | c | Not verified (no copy reached). The .53 appears only in an audit catalogue as a secondary value; no target, band or constant reads it. Effect: none | not reached |
| 85 | Penk et al. 2014 | .143 [.124, .162] and .065 not printed | `targets-3.yaml` V8F_TE3 (**scored**) graders | a | Graders call both "derived"; the in-force locator quotes the printed unstandardised 19.64 (SE 1.33) | |
| 86 | Tarmizi & Sweller 1988 | d values the simulator's; Exp 4 allocation not stated | `ontology/claims.yaml` split-attention-geometry | b (applied) | d already has `computed_from`. The design said "randomised"; it now says the allocation is not established here (wiki lead; the article was not re-read, so the wording only withdraws the stronger claim) | not re-read |
| 87 | Bilalic et al. 2008 | Z = 8.4 with p = .004 | review record only | a | Not used | |
| 88 | Brunmair & Richter 2019 | p, I2 and Fig. 6 diamond differ from Table 2 | `ontology/claims.yaml` B9 uses Table 2 -.39 [-.64, -.14] | a | Table 2 is the printed estimate the simulator uses | not reached (closed) |
| 89 | Rohrer et al. 2020 | pilot is a different sample | `ontology/claims.yaml` uses the main trial d .83; the pilot is mentioned in `printed` only | a | | |
| 90 | Brimi 2011 | eight vs five papers at 75 | `grading.py` uses n 73, SD 9.56 and the letter spread | a | | |
| 91 | NWEA 2026 | file named 2025; ranges are extremes of per-grade values | `targets.py` D0030 comment states the envelope | a | | |
| 92 | Hermes et al. 2021 | 0.39 SD is the Treat x Low interaction; low achievers [sealed] (SE [sealed]) | `targets-2.yaml` N2_bottom age_match_staged uses [sealed] ([sealed]) | a | Confirmed in the published version: column 4, row "Treat + Treat x Low", 0.209 (0.199). The simulator never used 0.39 | publisher PDF (David's copy) |

## (c) items: what the source prints, what reads it, and the effect on V1

| source | prints | reads it | scored in V1? | likely effect |
|---|---|---|---|---|
| Baker et al. 2004 (G2_share) | 3% of 563 20-s observations; a gaming observation holds several rapid actions | `patterns.py` G2_share = share of year-2 attempts flagged gaming; band [.01, .06]; fitted by GAME_BASE, GOAL_SCALE | **yes** (one of 37) | Band too low for an attempt share, by roughly x2-x4. The fit keeps gaming rare; raising the band would raise GAME_BASE and the gaming-linked readouts (G2_heavy, G2_partial). Small elsewhere |
| Tetzlaff et al. 2025 | non-primary rows are dummy-coded differences | only a review record's sentence | no (P4_expert held-out, uses the REF row correctly) | none |
| Cepeda et al. 2008 | 35-day d 0.6 against t(111) 8.9 (likely 1.6-1.7) | `diag/row405_e10_diagnosis.py` records it | no | none |
| Pan & Rickard 2018 | application/inference .32 (online-first) vs .33 (manuscript); VoR not reached | `ontology/claims.yaml` categories | no | none |
| Payne et al. 2012 | 5.8% is forgetting over 12 h containing sleep | P5 sleep-against-wake anchors in `diag/CLOCK-SLEEP-MECHANISM.md` | no | none on V1; the clock-and-sleep P5 band loses one anchor |
| Bahrick & Hall 1991 | (wiki) GRADE x ATIME significant on the rate | `mechanisms.yaml` argument against MEM_TRAIT | no | none; unverified |
| Wigfield et al. 1997 | (wiki) .52, not .53 | audit catalogue only | no | none; unverified |

## Deferred until the ensemble ends (files the run reads)

Apply each with the ensemble stopped, run `tools/check_targets_reads.py`, and do not change a band.

1. `targets.yaml`, KPa_diff `source.citation` (row 18). Replace
   `The 1997 article was not obtained; its data were read in full in Sabella's\n      1999 dissertation, ch. 4 (pp. 37-49), by the blind graders on 9-10 Nov 2026 (first cited via Bao & Redish, K1-a).`
   with
   `The article (obtained 24 Nov 2026) prints only the first-law pair, exam 90% against FCI 54%, N 28; the\n      other four contrasts (+11, +14, -7, -2) are from Sabella's 1999 dissertation, ch. 4 (pp. 37-49), read by the blind\n      graders on 9-10 Nov 2026, and the authors' slides (first cited via Bao & Redish, K1-a).`
[sealed] `targets.yaml`, KPa_intuitive `source.locator` (row 15). After `(N = 28 per Redish 2003 via K16 §[sealed])`, inside the quotes, add:
   ` The 36% is printed by Bao & Redish; Steinberg & Sabella (1997) print only the 90% / 54% pair.`
3. `targets-2.yaml`, P13_summer_loss `source.locator` (row 53). Replace
   `Workman et al. 2023 about .32 SD (NWEA) and .39 (Renaissance), extrapolated;`
   with
   `Workman et al. 2023 about .32 SD (NWEA) and .39 (Renaissance), extrapolated (a conversion, not printed by Workman et al.);`
[sealed] `targets.yaml`, LA_diff reliability `note` (row 61). Replace
   `Breuer et al. 2023 report no reliabilities of the included tests (checked in full text; only screening ICCs are\n        reported).`
   with
   `Breuer et al. 2023 report no reliabilities of the included tests (checked in full text; only coding ICCs are\n        reported: screening .94 and .91, extraction 1.00 for sample sizes and .96 for effect sizes, k 163).`
5. `targets.yaml`, G2_share `size` clause text (row 2) is a (c) item, not a wording fix: its unit decides what the world
   is scored against, so it waits for the main session's decision with the band, not for the ensemble.

Left for the main session (dated records, not edited here): `PREREGISTRATION.md` l. 4502 (row 3: "Baker et al. 2004's
own 95% interval" is a Fisher CI the simulator derived) and l. 3214 (row 54: "Putwain ≈ .34 observed" is not printed;
the in-force record uses the latent .35/.37). A dated correction line beside each, not an edit of the old text.

## Copies read for this triage

Publisher PDFs or authors' copies supplied by David (not committed): Tetzlaff 2025, Cepeda 2008 (manuscript), DeCaro
2012, Ginns 2006 (manuscript), Hermes 2021, Muldner 2011, Richland 2009, Simonsmeier 2022, Shavelson 1999 (scan, Table 2
page image), Tatel 2025, Crouch 2001. Open copies: Baker 2004 (HAL), Fang 2018 (Frontiers), Yeager 2019 (Nature), Payne
2012 and Potkin 2012 (PLOS ONE), Pardos 2014 (JLA), Sala & Gobet 2017 and Bailey 2018 and Breuer 2023 (PMC), Atteberry &
McEachin (EdWorkingPaper 19-82), the 2016 EEF chess report (ERIC ED581100), Pan & Rickard 2018 (abstract of the version
of record). Not reached: Bahrick & Hall 1991, Wigfield 1997, Brunmair & Richter 2019 (closed), Bailey 2020, the Pan &
Rickard version-of-record tables, Cepeda 2008's published version, Tarmizi & Sweller 1988, Gick & Holyoak 1983 (scan, no
text layer).
