# Low-stakes tests: how far scores fall, and how many people barely try

Blind review from published sources, 23 December 2026. Coder: one AI session (Claude), one reading, no second coder.

## Blindness

**Supplied:** Sundre 1999 and Attali 2016 in full, and notes on Steedle & Grochowalski 2017 and Wise & DeMars 2005.
**No proposal or simulated value was met.** I was not told why the ranges are wanted.

**Opened on the web (full text):** Jalava, Joensen & Pellas 2014 (IZA DP 8412); Brunello & Kiss 2019 (IZA DP 12338); Schlosser, Neeman & Attali (CESifo WP 7590); Kuhfeld & Soland 2019 (NWEA working paper); Svetina Valdivia et al. 2023; Lindner et al. 2019; Papanastasiou & Michaelides 2024; Kaptur et al. 2024; Michaelides et al. 2024 (*PTAM* 66). I read the relevant parts, not every page. Others were opened and not used.

**Refused or failed:** `conference.iza.org` (tried twice), `congress-files.s3.amazonaws.com` and `cris.haifa.ac.il`, three hosts listing Ofek-Shanny's study; `docs.iza.org`; `commons.lib.jmu.edu`; `pedocs.de`. That study is therefore quoted from search summaries only.

## Quantity 1: FALL

**Centre 0.33 SD, 95% prediction interval −0.12 to 0.78.** The interval rests on a default between-study variance.

### Sources pooled

Fall = (mean when it counts − mean when it does not) ÷ SD when it counts.

| Source | People | Fall | SE | How derived |
|---|---|---|---|---|
| Sundre 1999, Table 5 | 62 undergraduates, same people, order balanced, multiple choice | (49.93 − 46.13)/4.88 = **0.78** | .231 | SE of difference = 3.80/t of 3.54 = 1.073; variance = (1.073/4.88)² + d²/(2×61) |
| Wolf & Smith 1995, from Sundre Table 9 | 158 students, same people | (25.70 − 24.37)/5.44 = **0.24** | .079 | Four groups recombined; correlation between tests **assumed** .5 (.3 gives .093, .7 gives .062) |
| Attali 2016, Table 1 | 15,201 GRE takers, same people, low-stakes always second | Maths .478, verbal .409; combined **0.44** | .009 | Printed SDs, correlations .56 and .55 (Table 2); two separate random groups |
| Jalava et al. 2014, Table 7, col. 1 | 1,045 Swedish sixth graders, randomised in class; "graded A–F" against told nothing | **0.08** | .071 | Printed; in SD of all scores |

Sundre prints .62 (Table 5), which divides by the average of both SDs. Dividing by the SD on the test that counts, as this quantity requires, gives .78.

### Arithmetic

Four studies are too few to estimate between-study variance well, so I use the default tau² = .04.

- Weights 1/(SE² + .04), as shares: Sundre .13, Wolf & Smith .27, Attali .31, Jalava .28.
- Mean = .330, SE .112.
- Interval = .330 ± 1.96 × √(.04 + .112²) = .330 ± .449.

This treats tau² as known. Checks:

| Version | Centre | 95% interval |
|---|---|---|
| **Main** | **.33** | **−.12 to .78** |
| tau² estimated from the four (.062), t with 3 df | .34 | −.56 to 1.24 |
| Without Jalava (adults only) | .43 | −.04 to .90 |
| Without Sundre | .26 | −.20 to .72 |
| Without Attali | .28 | −.19 to .75 |
| Adding Ofek-Shanny at an assumed .80 | .41 | −.03 to .85 |
| Adding Steedle and Brunello & Kiss | .31 | −.12 to .73 |

The last two use standard errors I assumed for Ofek-Shanny (.14) and Steedle (.10). The part of the interval below zero reflects uncertainty between studies. No source used here shows a mean rise.

### Left out of the pool

| Source | Result | Why |
|---|---|---|
| Wolf, Smith & DiPaulo 1996 | .30, .51, .29, .88 | Second-hand (Wise & DeMars Table 1, p. 6, via a colleague's note); no variances; may share people |
| Steedle & Grochowalski 2017 | mean .45, Grade 9 (Table 4) | Different cohorts; may include better teaching; no SE in the note |
| Ofek-Shanny 2024 | about 1.0 (Arab) and 0.7 (Jewish) SD, 599 eighth graders | Second-hand; no SE; the counting test came a week later, so study and practice add to it |
| Brunello & Kiss 2019, Table 4 | .23 (SE .070) Grade 4; .17 (SE .051) Grade 9 | Compares final with non-final school years, not a counting test with a non-counting one |
| Baumert & Demmrich 2001 | No effect of grades or money on effort, 467 ninth graders | Second-hand (Butler); no size available |
| Sundre essays | 1.38 (Table 13) | Essay |
| Schlosser et al. | – | Same GRE data as Attali |
| Payment studies | – | Paying is not counting |

### Transport

| What differs | Direction |
|---|---|
| **Ages 8 to 11:** younger pupils may try harder on tests that do not count (Steedle's authors, from the note); rapid guessing is rarer in Grades 3 to 5 | Smaller fall |
| **Ages 8 to 11:** the one randomised study near this age (sixth grade) gave .08 overall, but .21 (SE .142) in spring and .01 (SE .079) in autumn (Table 12) | Smaller, uncertain |
| **Ages 12 to 15:** rapid guessing rises through the middle grades; Steedle and Ofek-Shanny are both large | Larger than at 8 to 11 |
| Jalava's grade came from visiting researchers on a ten-minute test, a weak form of "counts" | Their .08 may be too small |
| Attali's low-stakes test always came second, after a tiring exam; a prize draw was offered | Fatigue: too large. Prize: too small |
| Teacher present, short test | Smaller |

I would not claim a separate number for either age band.

## Quantity 2: STOP

**Adults: 7% to 12%** barely try. **School ages: the sources do not support a range.**

### Barely tries on much or all of the test

| Source | Definition | Share |
|---|---|---|
| Attali, p. 1051 | Lowest possible score (0.2% on the real test) | 8% maths, 7% verbal |
| Attali, Table 2 | Under 5 minutes of 45 or 30 | 11% maths, 12% verbal |
| Attali, Table 2 | Under a third of the time; looser | 18% maths, 19% verbal (text, p. 1053; the verbal row at 10 minutes is 81% kept) |
| Schlosser et al., Table 6 (same GRE data, US takers) | Under 10 minutes; looser | Men 17–18%, women 13–14% |
| Lindner et al. 2019, Figure 1; 401 German fifth and sixth graders, mean age 10.7 | Statistical class that starts rapid guessing early; on text-only items, about half are rapid by item 11 of 36 and 80% by the end | 5.0% |
| Same | Class that starts in roughly the last half | 6.4% |

The adult range runs from the lowest-score share to the under-5-minutes share. Of those with the lowest score, 90% spent under 5 minutes (p. 1051), so the two overlap heavily. It rests on **one volunteer sample**, so another group could fall outside it.

### The much weaker measure: rapid-guesses on at least 10% of items

| Source | Grade: share |
|---|---|
| Kuhfeld & Soland, Table 1, reading, one US state; fall / spring | 4: 7% / 5%. 5: 7% / 5%. 6: 12% / 10%. 7: 20% / 10%. 8: 14% / 11% |
| Svetina Valdivia et al., Table 2, state maths test, over 82,000 per grade | 3: 2.1%. 8: 5.7% (4.6% and 7.8% with a looser cut-off) |

The state test matters to schools, so it is not purely low-stakes.

These are **ceilings, not estimates**, for barely trying: anyone who rapid-guesses most items is also counted here. On those tests barely trying is therefore at most about 2–7% in Grades 3 to 5 and 6–20% in Grades 6 to 8. How far below is unknown. Even among pupils one test maker flagged for "high" rapid guessing, the average was 25 of 66 items (Kaptur et al., Table 4), well short of nearly all. Pupils who stare at the screen rather than click fast are missed.

Only Lindner measures something close to STOP in school: 5.0% in one sample, whose supervisors repeatedly urged pupils to take their time. One sample does not make a range.

### Transport

- **Ages 8 to 11:** lower than at 12 to 15, on both tests in the second table.
- **Ages 12 to 15:** higher; Grade 7 in the fall was the peak.
- **Leaving early** is easier for adult volunteers than for supervised pupils: adult shares are likely too high for class use.
- **Unsupervised or home use:** likely higher (my judgement, no source here).
- **Longer or text-heavy tests:** higher. Rapid guessing grows with item position and is commoner without pictures (Lindner, Figures 1 and 2).
- **Boys:** higher (Svetina Valdivia, Table 4: 7.9% against 3.5% in Grade 8).

## Quantity 3: FORM

**Judgement: (c) both, with a small group barely trying doing most of the work in the largest study.**

For a few people barely trying:
- Dropping Attali's under-5-minutes group cuts the fall from .48 to .18 and from .41 to .17 (Table 2). By my arithmetic (1 − share kept × remaining fall ÷ total fall), that 11–12% carries about 64–67% of it. Those under a third of the time carry about 82–90%.
- Scores spread out when the test does not count: SD 145 to 192 in Attali maths, 4.88 to 7.47 in Sundre. An equal drop for everyone would not do that.
- In Sundre, the 23 of 62 reporting low motivation both times fell from 49.9 to 42.5, with an SD of 10.2 (Table 7).

For a wider, smaller loss:
- A fall of .17–.18 remains after removing Attali's under-5-minutes group, though it shrinks to .06–.09 above a third of the time, and fatigue could explain some.
- In Wolf & Smith the SD did not grow (5.44 to 5.14), and three of four motivation groups fell by .24 to .46 SD (from Table 9).
- In Lindner, 23.8% began rapid guessing only near the end: people fade as well as stop.

**Are low scorers likelier to be the ones?** It depends on age.
- **Adults: no.** Time spent correlates .10 (maths) and −.18 (verbal) with the real score (Attali, p. 1053). Low effort shows no trend across real-score tenths (Schlosser, Table 6; maths p = .72).
- **School ages: probably yes.** Lindner is the best evidence, because ability was measured separately: lower cognitive ability and the non-academic track went with earlier rapid guessing (Table 1). Steedle's fall was slightly larger for pupils with lower earlier scores (r −.07 to −.21, Table 5).
- Two larger patterns are partly circular, since rapid guessing itself lowers the score: Grade 8 disengagement was 15.5% below proficiency against 0.2% at proficiency (Svetina Valdivia, Table 4), and flagged pupils scored 209.8 against 223.8 even after adjustment (Kuhfeld & Soland, Table 6).
- One contrary sign: in Jalava's spring group, incentives other than A–F grades helped, while in the less-taught autumn group they did not (Table 12).

## Weakest points

1. FALL for school ages rests on one randomised study with a weak form of "counts".
2. The between-study variance is a default, and the estimated one gives a much wider interval.
3. Wolf & Smith's standard error uses an assumed correlation.
4. STOP for adults is one data set. For school ages there are ceilings and one small sample.
