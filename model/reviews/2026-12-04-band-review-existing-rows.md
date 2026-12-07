# Band review: on-age bands for 39 existing registry rows (D0044)

Written 4 Dec 2026 for the pull request that records D0044. The bands were set by reviewers who had seen no simulated
value of any registered target (unexposed): two literature reviews by age group, a second pass on seven on-age sources,
and a review of the rows held out of fitting. Those reviews are a separate study, to be reported in the next research
report; this file gives what a reader needs to check each band from the public sources: the source and its location,
the derivation, and the decision. **It contains no model value**: no band here was set, moved or checked against a
simulated reading. A band edited to make a model pass is what the band-review rule exists to stop, and none was.

## Why

Many registry rows were banded from sources at other ages (adolescents, adults) or recorded `age_status` as
unspecified. The reviews looked for on-age sources (ages 8-11, the simulated learners' ages; adjacent ages named as
such) and re-derived each band from what the source prints, mapped to the statistic the code computes (each row names
the code's estimand). Where a band could not fail (a sign band on a statistic that is signed by construction), it is
replaced by a magnitude band.

## What changes, and what does not

- **Bands** move on 29 rows (table below), in the registry and in the code that holds them (`targets.CORRECTED`,
  `V8F_CALIB`, `V8F_SC_ROWS`, `V8F_RE_ROWS`, `V8F_RE2`, `SCORED_ON`), so `target_registry.py --check` passes.
  `patterns.BANDS` keeps the bands as first registered, as before.
- **`age_status`** moves on 17 rows (and `target-ages.json` with it).
- **Clause texts** are corrected where they described a quantity the code does not compute (below).
- **Clause grades do not move.** The reviewers proposed grades for 15 clauses (listed below). A grade in force needs
  two blind grades by different graders of two model families (PLAYBOOK 4.4, PROCESS 47), which these proposals do not
  have, so each clause keeps the grade its two blind graders reconciled, and its `band_adequacy` and `role` are
  recomputed from that grade and the new band. Three new size clauses carry one blind grade and the status
  `pending-second-grade`.
- **Roles do not move.** The reviews recommend report-only for DC2_gap and DC3_near_ratio, and for G2_share once a
  time-share key exists; those role changes go in a later change with their own review.
- **No model output moves.** No statistic or world setting changes. A band is what an output is judged against, so
  the pattern verdicts the fast tier's reference stores against these bands can change; D0044 records which, and the
  fast tier's result.

## Held back from this change

- **Ten rows in the stage-5 sealed set** that the reviews also re-banded are not edited here and are not named in this
  file: their bands stay as registered until stage 5 has read them.
- **P6_support.** The reviewed band ([0.45, 1.50], from Lamborn, Fischer & Pipp 1994, Table 2 and Fig. 1, p. 502,
  cells ages 9-12: d_av of the same learners with high against low support) is not applied here. P6_support is a fast
  target and one of the model's two built-in plumbing checks, and the fast tier does not pass it against that band. A
  band is not moved to make a model pass, and a fast target is not dropped to make a check pass, so it waits for a
  full-size reading on spent seeds and a decision in a later change; its registered band stands until then.

## Data used under licence: the C4S rows

C4S_bottom, C4S_top and C4S_gap are computed by the programme from the Eedi NeurIPS 2020 Education Challenge data
(Eedi; Wang, Lamb, Saveliev, Cameron, Zaykov, Hernández-Lobato, Turner, Baraniuk, Barton, Peyton Jones, Woodhead &
Zhang, 2020, *Diagnostic questions: The NeurIPS 2020 education challenge*,
<https://doi.org/10.48550/arXiv.2007.12061>), answers of learners aged 8.0-11.99 (12,984 learners, 1,026,541 answers).
The data are licensed CC BY-NC-ND 4.0 (<https://creativecommons.org/licenses/by-nc-nd/4.0/>), used for non-commercial
research, and not redistributed: only the aggregates below (band edges, centres and counts) are published. LearnerSim's
CC BY 4.0 covers those computed aggregates, not the Eedi data. The figures are changed from the data (computed by the
programme), as the licence asks a user to say.

## The rows

Grades are the reviewers' proposals (direction / size); the grade in force is unchanged unless the clause is new.

| row | band (was → now) | age | source and location | derivation and decision |
|---|---|---|---|---|
| C4S_bottom | [.15, .41] → [.23, .44] | PART → ON | Eedi NeurIPS 2020 data (Wang et al., 2020; CC BY-NC-ND 4.0), ages 8.0-11.99 | The share of systematic (misconception-consistent) wrong answers in the bottom attainment third, computed with the registered M4 holdout code on real answers at ages 8-11; the band brackets the holdout and in-sample estimators (centre .34). The earlier band pooled all ages. The row stays out of the live bands: its doubt is about how the model produces the dispersion, which a band does not answer. |
| C4S_top | [.45, .77] → [.60, .78] | PART → ON | as C4S_bottom | as C4S_bottom, top third (centre .69) |
| C4S_gap | [.15, ∞) → [.26, .44] | PART → ON | as C4S_bottom | top minus bottom (centre .35); the one-sided bound becomes an interval; the sign is as registered. |
| AT2_r | (−∞, .35] → [.30, .65] | unspecified → ON | Marsh, Cairns, Relich, Barnes & Debus 1984, Table 4, p. 20 (248 fifth graders) | The code correlates the share of failures put down to ability in maths with the share in verbal. Marsh et al.'s Math/Failure/Ability with Reading/Failure/Ability is that estimand on a rating scale: r .45, with .05 allowed for the transport. The registered ceiling came from emotions across subjects (Goetz 2007), not attributions, and excludes the on-age value. |
| BF1_context | [−.35, −.10] → [−.30, −.12] | PART → ON | Fang et al. 2018, Table 1 (Table 3's upper bound is misprinted); Guo et al. 2018, p. 17 | Fang's nine primary-school effect sizes re-pooled (Hartung-Knapp-Sidik-Jonkman); Guo's grade-4 estimate agrees. Inside the registered band; negative as registered. |
| BF2_ratio | [−.70, −.25] → [−.90, −.25] | PART | Guo et al. 2018 (individual and contextual paths in one model, grade 4) | On-age ratio −.68 [−.90, −.45] after an assumed effect-size-to-coefficient conversion (×0.9-1.6), so the union with the registered band is taken. The clause "not about −1" is dropped. |
| DC1_near | [−.06, .08] → [−.06, .12] | OFF | Ehm, Lindberg & Hasselhorn 2014, Table 1 (grade 3; paths computed); Guo et al. 2018 | The simulator's near pair is verbal-history; the only on-age verbal-verbal near pair (reading-writing, grade 3) is assimilative (+.25, +.09). The wider band holds both readings; no source covers history. |
| DC2_far | unchanged [−.15, .10] | OFF | Guo et al. 2018; Ehm et al. 2014 | As defined the far set mixes maths-verbal pairs (contrast) with science-verbal pairs (assimilative on-age), so no sign. A maths-verbal split key would take [−.22, −.03]. Clause text corrected. |
| DC2_gap | unchanged | OFF | Ehm et al. 2014; Guo et al. 2018 | On-age gap about 0 to +.15 depending on whether verbal-history behaves as a near pair, so the directional band has no on-age basis: recommended report-only (later change). |
| DC3_far_ratio | unchanged | OFF | Ehm et al. 2014, Table 1; four two-domain samples (Schneider; Lohbeck; Weidinger; Möller, SDQ I) | The ratio's angle (atan) pooled by DerSimonian-Laird over five two-domain samples (Ehm's grade 3 added, SE .075 assumed for n about 320), transported with a factor drawn from N(.43, .15) truncated to [.1, 1]: median −0.070 rad, 95% [−0.278, +0.088]. Recorded as a note; the registry band is unchanged. |
| DC3_near_ratio | unchanged | OFF | as DC3 | The mean of per-domain ratios swings with the history assumption (per-domain −.46 to +.55): recommended report-only (later change). |
| DC4_near_minus_far | [−.05, .15] → [−.05, .30] | OFF | Ehm et al. 2014, Table 1 (grade 3); Guo et al. 2018 | Reading-writing .45 against far .03 and .17 at grade 3 (observed, alpha about .9; latent about 10% larger). Covers both history readings. |
| G2_heavy | [.05, .20] → [.01, .20] | unspecified | Baker, Corbett, Koedinger & Wagner 2004; Ocumpaugh, Baker, Gaudino, Labrum & Dezendorf 2013, Table 1 | Baker's learner shares scaled by the ratio of the on-age elementary gaming rate (2 of 296 observations) to Baker's. The row stays out of the live bands (about 8 observations a student in the source). |
| G2_share | unchanged [.01, .06] | OFF | Ocumpaugh et al. 2013, Table 1; Baker et al. 2004 | The statistic counts attempts; the source counts 20-second windows (time). Rapid gamed attempts make the attempt share overstate the time share. The on-age band [.002, .071] (2/296 rescaled to logged behaviour, ×1.21; Baker's .03 ÷ .85) belongs on a time-share key (issue #374), added later. Clause text corrected. |
| H1_bottom, H1_top | [.05, .20] and [.18, .40] → [.03, .45] each | OFF | Newman & Schwager 1995, pp. 357, 360, 364-365 (grade 3); Wood & Wood 1999 (ages 14-15); Puustinen 1998, Table 1, Figs. 1-3 (grade 4) | The sign reverses on-age: Wood high .27 > low .11; Newman low achievers ask for help after a failed attempt more (ADAP 1.33 against .50 per 10 problems, F(2,106) = 3.49; derived rates .40 and .22). Puustinen: the sign depends on the help counted. The directional clauses are dropped for a two-sided difference [−.25, .20], hazy. The rows stay out of the live bands: their numerator counts any help on non-gaming attempts, not help after an error. |
| KPb_before | [.60, .80] → [.60, .95] | OFF → PART | Falkner, Levi & Carpenter 1999, Table 1, p. 233 (grades 3-5); Steinle & Stacey 2003, Fig. 3 (grade 4); Alibali 1999 | The code's naive diagonal is the mean over learners of the intuitive-answer share, which does not depend on consistency. Falkner's intuitive answer shares .85, .83, .93 (grades 3, 4, 5; pooled .86) are that quantity; Steinle's grade 4 .74-.80. Grade 5's .93 sets the upper edge. |
| KPbT_weak_e, KPb_weak_e | [.40, .60] → [.40, .70] | OFF / unspecified | Steinle & Stacey 2003, Fig. 3 (grades 5-6) | Density derived from Steinle's code shares; "weak" is ordinary teaching. Haze code ID: the teacher's knowledge is not measured. The derivation assumes two-option items; the model's "other" answer spreads the density, which the width absorbs. |
| KPbT_weak_n | [[sealed], [sealed]] → [[sealed], [sealed]] | OFF | as KPbT_weak_e | as KPbT_weak_e |
| KPbT_strong, KPb_strong | unchanged | | Falkner et al. 1999, p. 236 | One taught class in grades 1-2 (off-age), one item: 14 of 16 = .88. Recorded as bearing only; too weak to move a band. |
| KPc_l1 | [.70, .85] → [.55, .85] | OFF → ON | Steinle & Stacey 2003, Fig. 3 (grades 4-6, read by eye ±2) | Largest eigenvalue of the trace-one density reconstructed from Steinle's code shares; on-age year-end classes are mixed. |
| KPc_ratio | [3, 5] → [1.3, 5] | OFF → ON | as KPc_l1 | as KPc_l1; a ratio, so a log scale would suit its fitting SD. |
| M3_right_hub | (−∞, −1e-9) → [−.75, −.05] | unspecified | Metcalfe & Finn 2012, pp. 255, 257-259 (grades 3-5 and 3-6) | `world.revise` moves only a learner whose answer differs from the hub's, so with a right hub only wrong learners move and the statistic is −(share of wrong learners who take the answer) ≤ 0 by construction: the sign band could not fail. Children corrected .40, .54 and .74 of their errors after labelled feedback, an upper anchor for taking a right answer offered without reasons. Edge rule: [−.75, −.05], centre −.30. The direction clause notes it is structural; a new size clause carries the magnitude. |
| P2_achievement | unchanged [.55, .80] | PART | Möller et al. 2009, Tables 5-6 | The code computes r(end-of-year maths test, verbal test). Möller's tests r .74; years in school do not moderate it (Q .49, ns). The clause texts described a self-concept path the code does not compute and are corrected; that path belongs to P2_self_concept. |
| PH_intrusive | (−∞, −1e-9) → [−.40, −.10] | PART → ON | Moroni et al. 2015, Tables 1-2, pp. 423-424 (grade 5) | The code correlates residualised help style with residualised post-test, one style at a time, controlling the pre-test. Moroni's partial r with prior achievement controlled, computed from Table 1; the two styles are nearly uncorrelated (r −.04), so one-at-a-time partials match. Centre −.27. New size clause. |
| PH_supportive | (1e-9, ∞) → [.05, .35] | PART → ON | as PH_intrusive | as PH_intrusive; centre +.22. |
| RE1 | [.08, .20] → [.12, .30] | PART → ON | Wu et al. 2021, Tables 3, 5, p. 1767 (childhood stratum); Weidinger, Steinmayr & Spinath 2019, Table 2; Guay, Marsh & Boivin 2003, Tables 1-2 | The code's coefficient of achievement on later self-concept, controlling earlier self-concept. Wu childhood .18 as the low side, Weidinger's latent teacher-grade paths as the high side; Guay's grade 3-5 cells (regressions re-run from the tables) .10-.33, mean .21, confirm the centre .20. |
| RE2 | [.03, .13] → [.03, .20] | PART → ON | Guay et al. 2003; Weidinger et al. 2019; Wu et al. 2021, Table 4 (measure moderator) | The simulator's achievement is a test. Guay's on-age cells (mean .21) and Weidinger's (.08-.23, mean .13) use teacher judgements, which Wu's moderator puts at about twice tests; scaled, about .10 and .07. The scaling is crude, so the upper edge widens to .20 (centre .09). The ordering clause RE2 ≤ RE1 + .03 holds in Wu and Weidinger and fails in two of Guay's four on-age cells, on the judgement measure. |
| RE4_coef | unchanged [.35, .65] | OFF → ON | Weidinger et al. 2019, Table 2 (derived); Guay et al. 2003 | On-age .38-.59 (Weidinger) and .41-.65 (Guay, mean .53): the contested direction is supported on-age. |
| RE4_r | [.55, .80] → [.47, .80] | OFF → ON | Weidinger et al. 2019; Wigfield et al. 1997, Table 4, p. 464; Guay et al. 2003, Table 1 | Latent one-year self-concept stability .47-.79 (Weidinger), .47-.60 disattenuated (Wigfield), .55-.77 (Guay). The clause's "observed about .85 times that" was not checked by the review. |
| TG_ratio | [1.8, ∞) → [0.5, 2.6] | OFF | Ashman, Kalyuga & Sweller 2020, Tables 4, 6 (Year 5); DeCaro & Rittle-Johnson 2012, p. 558 (grades 2-4); Schwartz et al. 2011 (grade 8) | The code's mean far transfer after inventing over after being told. Problem-solving first against instruction first, transfer .73 and .67 (pooled .70 [.55, .90]); DeCaro & Rittle-Johnson no far-transfer difference. Neither is Schwartz's invention design, and no on-age invention study sets a direction, so the band is two-sided; centre 1.14 (geometric). |
| V8E2_r_sc_pre | unchanged [.27, .44] | ON | Putwain et al. 2019, Table 3 | Latent r .35 and .37 at age 10.2, inside the band (now read). |
| V8E4_PF2_value_direct | [−.10, .06] → [−.07, .14] | PART | Putwain et al. 2019, Table 3 (derived); Lichtenfeld et al. 2023, Table S5; Garon-Carrier et al. 2016 | The code's value coefficient in ols(post ~ self-concept, value, pre), readouts at their reliabilities: Putwain's derived .059 latent, .065 at the readout reliabilities, at the old edge. "Not clearly positive" becomes "about zero to small positive". |
| V8E5_effort_on_value_given_sc | [.25, .45] → [.20, .47] | OFF → PART | Putwain et al. 2019, Table 3 | Engagement on attainment value given expectancy, at the readout reliabilities: .29, .39. |
| V8E_ach_to_value | [.09, .14] → [.02, .16] | PART → ON | Lichtenfeld et al. 2023, Tables 4, S5; Garon-Carrier et al. 2016 | The code's coefficient of the pre-test on end-of-year value given value in year 2. On-age test-based .05-.07, grade-based .11-.12; Garon-Carrier .14. |
| V8E_r_effort_pre | [.25, .35] → [.05, .45] | PART → ON | Furrer & Skinner 2003, Tables 1-2, pp. 152-153 (r .33, 251 children, marks); Putwain et al. 2019, Table 3 | Both on-age; Putwain .14 and .06 at the readout (a skewed engagement scale caps r), Furrer .34 at the readout (concurrent marks). Neither is clearly the better match, so the band holds both, centre .24. |
| V8E_stab_value | [.43, .80] → [.33, .78] | ON | Wigfield et al. 1997, Table 4; Lichtenfeld et al. 2023, Table 4; Paschke 2025 | The code's latent one-year value stability. Wigfield's on-age interest stabilities (disattenuated .33-.54) fall below .43. |

## Grades proposed and not applied

Each needs two blind grades by different graders of two model families before it can be in force:

| clause | in force (kept) | proposed |
|---|---|---|
| AT2_r.dir | hazy | soft (an on-age source now exists) |
| KPb_before.dir | hazy | soft |
| M3_right_hub.dir | hazy | firm (structural: the sign cannot fail) |
| P2_achievement.size | hazy | soft (Möller's test r .74) |
| PH_intrusive.dir, PH_supportive.dir | hazy | soft |
| C4S_bottom.size, C4S_top.size, C4S_gap.size | hazy | soft (on-age real answers through the registered code) |
| RE2.size | soft | hazy (the scaling from judgements to tests is crude) |
| RE4_coef.dir | contested | soft (supported on-age) |
| RE4_coef.size, RE4_r.size | hazy | soft |
| V8E2_r_sc_pre.size, V8E_ach_to_value.size | hazy | soft |

New clauses, `pending-second-grade` with one blind grade (hazy): M3_right_hub.size, PH_intrusive.size,
PH_supportive.size.

## Sources still wanted

Still wanted for these rows: Puustinen 1998
beyond its tables (H1), Arens & Preckel 2018 (DC), Arens & Watermann 2015 (BF2), Alfieri et al. 2013 and Sinha & Kapur
2021 (TG).
