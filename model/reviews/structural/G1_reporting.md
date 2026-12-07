# G1_reporting: true goals against self-reported goals

Question: is G1 out (MANIFOLD-identity: G1_pav [sealed] and G1_map [sealed] seed SDs out at the best compromise) because the harness correlates true goals where the source correlated questionnaire scores? Panel item 5 (theoretical.md:63-67) and a working note not in this repository item 5 raise it.

## 1. Target (source design)
- Band ([PREREGISTRATION.md](../../PREREGISTRATION.md):101; patterns.py:41): r of maths goal score with the end test, .05–.21 / .02–.18 / −.22 to −.06. Source: Van Yperen, Blaga & Postmes 2014, PLoS ONE 9(4) e93594, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0093594 (full text read through the methods and results).
  - **The source reports observed r, not disattenuated r.** Fisher-z, inverse-variance, random effects. The paper has no reliability correction (no "attenuat", "reliab", "Hunter"). The band's .13 / −.14 are education-domain observed r. The .10 for performance-approach is the overall r, because PAp was "not qualified by achievement domain".
  - Instruments in education: AGQ-3, AGQ-4 (2×2), PALS, VandeWalle; 22% "other"/adapted. AG measure did not moderate the overall correlations. Performance measures were non-self-report: GPA, mid-term and subject exams, teacher-rated performance.
  - Timing: the source neither requires goals to come before performance nor codes the time lag. Most education studies take goals early in a term and grades or exams at its end, so the lag is weeks to months.
- Goal-scale reliability: the PALS 2000 manual (Midgley et al.), https://public.websites.umich.edu/~pals/PALS%202000_V13Word97.pdf, grades 3–9 (it says alphas for older students are usually higher):
  - revised scales: mastery .85, performance-approach .89, performance-avoid .74;
  - original scales: .86 / .86 / .75.
  - The PALS self-handicapping scale is .84.
  - In a Latino adolescent sample, performance-avoid alpha was .61 (https://files.eric.ed.gov/fulltext/ED529373.pdf).
  - The AGQ alphas usually quoted are about .8–.9; I could not verify them this session.
- Goal stability over months: Meier, Reindl, Grassinger, Berner & Dresel (https://d-nb.info/1335702482/34) give rank-order r = .43–.49 (mean .46) across the move out of school and .52–.74 (mean .60) within the new context, over 8 months. I found no school-year test–retest for PALS.
- Achievement reliability in the source is not reported. Grades and single exams are assumed to be .70–.85 (an assumption).

## 2. Harness
- `v5b_patterns` (patterns.py:367) takes `W.goals(w, all, MATHS)` = goal_trait + goal_state (world.py:946) **at the end of year 2, the same moment as the post test**. The goals carry no reporting error.
- `post` = `test_score` (40 fresh items). Its retest r is .955 (SIG_retest_r, 5 base seeds .954–.956).
- G4_wa and G4_map put a goal score against the behavioural harvest rate. G4_skip has no goal score in it.

## 3. Algebra
Observed r = true r × √(ρ_goal) × √(ρ_ach,src / ρ_ach,model). The model's test already carries its own error (.955), so only the gap to the source's achievement reliability counts. The lag factor is the model's own start-of-year-2 goals against post (§4: G1_map [sealed], G1_pav −[sealed]), because the model's goals are almost static (r(start, end) = .99 / .97).

| Seed 0, N = 500 | G1_map ([sealed]–[sealed]) | G1_pap ([sealed]–[sealed]) | G1_pav (−[sealed] to −[sealed]) |
|---|---|---|---|
| Harness (true goals, concurrent) | +.316 | +.033 | −.428 |
| PALS ρ (.85/.89/.74), ρ_ach .80 | +.267 | +.028 | −.337 |
| same, goals read at start of year 2 | +.258 | +.026 | −.319 |
| pessimistic: same lag, ρ_ach .70 | +.242 | +.024 | −.298 |
| Factor needed to reach the band edge | ×.66 | in band | ×.51 |

## 4. In-model test
Script: `reviews/g1-calc/g1_noise.py`.
- Setup: N = 500, seed 0, base constants. The full harness runs in-process with patterns.py untouched, and its capture matches the stored wt500-base seed-0 stats exactly. The script adds independent N(0, SD·√((1−ρ)/ρ)) noise to each goal column (mean of 200 draws; one fixed draw differs by ≤ .01). Its TAG=tmp-g1noise output was deleted.

| Goals as read | G1_map | G1_pap | G1_pav | G4_skip | G4_wa | G4_map |
|---|---|---|---|---|---|---|
| true, end of year (harness) | +.316 | +.033 | −.428 | −.414 | +.160 | −.087 |
| true, start of year 2 | +.306 | +.030 | −.405 | −.414 | +.160 | −.098 |
| ρ = .85 | +.290 | +.031 | −.395 | −.414 | +.146 | −.081 |
| ρ = .80 | +.281 | +.030 | −.383 | −.414 | +.142 | −.079 |
| ρ = .75 | +.272 | +.029 | −.371 | −.414 | +.137 | −.076 |
| ρ = .75, start of year 2 | +.264 | +.026 | −.351 | −.414 | +.137 | −.086 |

- The noise shrinks each correlation by √ρ, as the algebra predicts.
- G4_wa and G4_map stay in band.
- G4_skip cannot move, because no goal score enters it. Read as a self-report at PALS self-handicapping ρ = .84 with ρ_ach .80, it would shrink by .84 to −.35 at seed 0 and −.31 on the 5-seed mean. That puts it at the band edge or inside, but it is the construct question in conceptual.md:86, not this one.

## 5. Verdict: NOT EXPLAINED (the gap shrinks by about half)
- At source measurement, the observed-score shrinkage takes G1_map from [sealed] to about [sealed] and G1_pav from −[sealed] to about −[sealed]. That closes 50–[sealed] of each gap.
- What remains on seed 0, central case: G1_map [sealed] above [sealed], about [sealed] seed SDs (seed SD [sealed]). G1_pav −[sealed] beyond −[sealed], about 4 seed SDs (seed SD .025).
- No defensible reliability gets there. G1_pav needs √(ρ_goal·ρ_ach ratio) ≈ .51, i.e. ρ_goal ≈ .31 at ρ_ach .80.
- G1_pap is in band before and after.

Harness change implied, to register under the correction rule (PROCESS.md:334-339): prompted by the G1 failure, applies from then on, and the earlier verdicts stand.
[sealed] Read the goal scores for G1 and G4_wa/map at the start of year [sealed] This needs a literature note that checks the source studies' typical lag.
2. Add reporting noise per scale: GOAL_REL = .85 / .89 / .74 (PALS revised; WA from its own source), drawn from a separate stream.
3. Leave the achievement side alone, because its reliability is unknown. Report the achievement factor only as a sensitivity.

This is a correct match to the source design, not a fix. The rest of G1, especially G1_pav, is a model-side surplus:
- r(true goals, pre) is already +.27 / −.39, so goals and attainment are bound through year 1.
- Rank-order goal stability over year 2 is .97–1.00, against roughly .5–.6 over months in learners. With that much stability, a lagged self-report cannot dilute anything.
- The candidates stay the panel's mediation constructs (conceptual.md §2; theoretical.md 6), plus more goal_state variance.
