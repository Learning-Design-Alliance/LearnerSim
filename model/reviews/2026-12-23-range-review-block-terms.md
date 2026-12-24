# Range review: slope within a block of questions, and the effect of a shared stimulus

Blind review from published sources, 23 December 2026. Coder: one AI session (Claude), one reading, no second coder.

## Blindness

- **Supplied:** the two quantity descriptions and the rules. No proposed value and no reason for the request.
- **Opened:** web searches, published papers, dissertations and official test reports only. No file of this or any other repository.
- **Proposal or simulated value met:** none.
- **Assumed values met in the literature:** simulation settings (testlet variances of 0.25, 0.5, 1, 1.5, 2). None is counted here.
- **Refused:** ResearchGate (403), SAGE (403), the Rhode Island, Vermont and New Hampshire report sites (a web page instead of the PDF), ijlt.ir (503), pedocs.de (503; the same paper opened at KU Leuven), PMC for some pages (browser check). No paywall was worked around.
- **How much was read:** PARTIAL means the method, tables and results that carry the number, from the paper itself. "By tool" means a page-reading tool extracted the table and I did not see the raw page.

## Quantity 1

**No range is supported for the part of the slope that starts afresh with each block. The nearest published quantity, the SD across learners of a decline running over the whole booklet, is 0.09 to 0.29 logits per block of about 12 questions (centre about 0.2). It is an analogue only, neither an upper nor a lower bound.**

**Does any study estimate a per-learner slope within a block that resets at the next block?** I found none. Studies with a per-learner slope code position as the block's place in the booklet (0, 1, 2, 3), or as one running item number over the whole test. The one study found with a within-block position term (Rose et al., 2019) gives it a fixed average effect only, with no variance across learners.

**Why the analogue is not a bound.** In the block-position studies the order of items inside a block is fixed. A slope that restarts in every block is then the same at every block position, so it adds nothing to the estimated block-position slope; its average goes into item difficulty and its spread into ability and leftover dependence between answers. The resetting SD could therefore be larger or smaller than the numbers below. They bound it only under an added assumption, for example that learners differ no more in their change inside a block than in their change from block to block.

### Sources for the analogue

SD = square root of the reported variance. "Per 12" rescales by 12 / items per block. First to last question is 11 steps, not 12, which lowers each figure by about 8%; that is not applied.

| Source (read) | Sample, subject | Position coding, link | Reported | Ability SD, same model | Logits per block of 12 |
|---|---|---|---|---|---|
| Hartig & Buchholz 2012, Table 3, p. 427 (PARTIAL) | PISA 2006 science, age 15, 10 countries | Cluster position 0-3; Rasch, logit | Variance 0.012 (Finland) to 0.031 (Tunisia); SD 0.110 to 0.176, mean 0.137 | 0.83 to 1.10 | 103 items / 7 clusters = 14.7 per cluster; x 12/14.7 = **0.09 to 0.14** |
| Debeer & Janssen 2013, Table 6 (PARTIAL) | PISA 2006 Turkey, age 15 | Cluster position 1-4; Rasch, logit | SD: science 0.158, maths 0.213, reading 0.285 | Not found in the pages read | Maths 46 items / 4 clusters = 11.5, so **0.22**; reading 26/2 = 13, so **0.26**; science x 12/14.7 = **0.13** (same data as Hartig's Turkey row, sqrt 0.025 = 0.158, so not independent) |
| Weirich et al. 2017, Table 3, Model 1 (PARTIAL, by tool) | German national science test, grade 9, N = 9,410 | Block position 0-2, before the 15-minute break; Rasch, logit | Person variance 0.048, SD 0.219; class variance 0.001 | 0.716 (between persons within classes) | Blocks of 11 to 14 items, 20 minutes; x 12/12.5 = **0.21** |
| Trendtel & Robitzsch 2018, Table 2 (PARTIAL) | PISA 2009, 2012, 2015 reading, age 15, 6 countries | Cluster position 1-4; **probit**, 2PL | Mean loading on the slope factor (SD fixed at 1) 0.111 to 0.170 | Mean loading 0.597 to 0.770 (probit) | x 1.7 = **0.19 to 0.29**, mean 0.23. Items per cluster not found, so not rescaled. The prior for 2009 came from Debeer et al. 2014, so it is not independent of that paper |

Lowest to highest: 0.09 to 0.29. The centre of about 0.2 is a judgement: Weirich's block is the closest match (11 to 14 items, school test, grade 9), and it sits between the science values (lower) and the reading values (higher).

### Evidence on resetting (averages only, not differences between learners)

- **Rose et al. 2019, Table 4** (PARTIAL): blocks of 12 maths, 12 science and 9 reading items; within-block position coded -0.5 to +0.5, so a coefficient is the logit change over one block. Main terms ran from -0.29 to +0.23, none significant; one of six interaction terms was significant (-0.39). Dropping all 15 within-block terms did not worsen fit (chi-square(15) = 18.1, p = .258). The learners were German vocational students, mean age 21.4. An average near zero does not show that learners are alike.
- **Trendtel & Robitzsch 2018, p. 254 and Table 2:** PISA has a break between positions 2 and 3. In 2015 all six countries had a smaller average loss at position 3 than at position 2 (Germany -0.079 then -0.014 probit; Turkey -0.139 then -0.059). In 2009 none did, and in 2012 only Austria and Japan. So part of the average loss sometimes recovers after a break.
- **OECD Working Paper 312 (2024), Figures 3.2 and 3.3** (PARTIAL): in PISA 2018 reading, rapid guessing and missing answers rise towards the end of each testing hour. This is a pattern by hour, not by block, and gives no variance across learners.

### Left out, and why

- **Nagy et al. 2018** (PARTIAL; reading, grade 5, mean age 11.1; the only source in the younger range). Slope variance 0.26 per 20 item positions, so SD 0.51, and 0.51 x 12/20 = **0.31 ability-SD units per 12 items**, over a 32-position booklet (ability variance fixed at 1; pp. 175-176). In their Equation 4 the slope is multiplied by the item's discrimination, and I found no mean discrimination, so I do not convert it. If the mean discrimination were 1 it would be 0.31 logits, just above the range.
- **Debeer & Janssen 2013, listening test** (grade 8, 57 items, p. 175). SD 0.014 per item in ability-SD units, so 0.17 per 12 items. Mean discrimination not found, so not converted.
- **Debeer et al. 2014** (PARTIAL; PISA 2009 reading, 65 countries). Slope SD per cluster is 14% (Shanghai) to 27% (Indonesia) of the ability SD. The ability SDs are in an online appendix I did not reach. At an ability SD of 1 logit this would be 0.14 to 0.27, in line with the range.
- **Wu et al. 2019** (PARTIAL). Finds variance across learners in every country for PISA science, reading and maths, 91 to 94% of it within schools on average (Table 4), but tabulates no variances.
- **Weirich et al. 2024** (by tool) has no per-learner slope of right answers. **Kanopka & Domingue 2024** gave no usable variance in the part searched. Speededness and change-point models (HYBRID and successors) were seen in search results only; I found none described as fitted per block.

### Transport to ages 8 to 15

The converted numbers come from age 15 and grade 9, on low-stakes tests with blocks of 20 to 30 minutes. The one grade 5 study suggests a spread at least as large at age 11. Nothing found covers ages 8 to 10. Treatment of skipped and not-reached items differs between studies, so part of the slope may be skipping. To answer the question as asked, item order must vary within blocks, with a per-learner within-block slope fitted beside the booklet slope.

## Quantity 2

**(a) Mathematics: 0.2 to 1.2 logit^2, centre about 0.75. Age 15 (PISA) only; no range is supported below age 15.**

**(b) Science: 0.2 to 0.9 logit^2, centre about 0.4. Grades 5 and 8, and age 15.**

**(c) Reading passages: 0.2 to 0.55 times the ability variance, centre 0.4. That is 0.2 to 0.55 logit^2 where the ability variance is 1 logit^2. Converting the same studies directly gives test averages from 0.19 to 1.76 logit^2, because the 3PL studies use a much steeper logit scale.**

These ranges are for the **typical or average stimulus of a test**. Single stimuli spread far more (0.02 to 2.9 in maths, 0 to 5.1 in science) and the spread is skewed: most are small, a few very large.

### How the conversion works

- Rasch testlet model: the variance is already in logit^2.
- 2PL or 3PL testlet model, logit = a(ability - difficulty - testlet effect), ability variance 1: the testlet effect is multiplied by the discrimination a, and its variance is in ability-variance units. In logit^2 it is variance x mean(a^2), with mean(a^2) = (mean a)^2 + (SD a)^2.
- Bifactor model on the logistic scale: mean squared testlet loading, already in logit^2.
- No converted source used D = 1.7 or a normal metric, so no factor of 1.7^2 = 2.89 was applied.

### Sources used

| Source (read) | Subject, age, questions per stimulus | Model; ability variance | Reported variance | In logit^2 | Ratio to ability variance |
|---|---|---|---|---|---|
| Brandt 2012, Table 1, p. 39 (PARTIAL) | Maths, PISA 2003 Germany, 15; 16 bundles of 2 to 4 | Rasch testlet; 1.95 | 0.34 to 2.94, mean 1.20 | Same; median (0.87 + 1.09)/2 = 0.98 | 1.20/1.95 = 0.62 |
| Zhan et al. 2018, Table 5 (PARTIAL, by tool) | Maths, PISA 2015, 15; 4 units (2 items each, per Olson) | Testlet-DINA (skill classes, not an ability scale), logit | 0.438, 0.260, 2.800, 0.414 | Same; mean 0.98, median 0.43 | Not comparable |
| Olson 2020, Table 20, p. 96 (PARTIAL) | 20% subsample of Zhan's data | Testlet model with response times, logit | 0.436, 0.253, 1.296, 0.441 | Same; mean 0.61. **Not independent**, shown as a check only | Ability variance not listed |
| Ayan & Baris Pekmezci 2021, Table B2 (PARTIAL) | Maths, PISA 2018, 15; 6 units of 2 to 4 | Bifactor partial credit, logistic; mean squared general loading 2.48 | Loadings 0.03 to 2.11 | Mean squares 0.25, 0.17, 2.36, 0.50, 0.04, 0.02; mean 0.55, median 0.21 | 0.55/2.48 = 0.22 |
| Connecticut 2020-21 report, Vol. 4, p. 18 (PARTIAL) | Science; tested at grades 5 and 8 in Connecticut; multi-state item bank calibrated 2019; clusters scored by several assertions | Rasch testlet; 0.78 and 0.78 | Elementary 0 to 5.13, median 0.57, mean 0.92. Middle 0 to 4.63, median 0.46, mean 0.68 | Same | Means 1.18 and 0.87; medians 0.73 and 0.59 |
| Chen 2013, Tables 14-15, p. 103 (PARTIAL) | Science, PISA 2006, 15; 7 units of 3 | Mixed-strategies Rasch testlet (2% random guessers separated) | 0.137 to 0.448 | Same; mean 0.28, median 0.24 | About 0.3 (SD of ability estimates 0.934) |
| Ayan & Baris Pekmezci 2021, Table B6 (PARTIAL) | Science, PISA 2018, 15; 11 units of 2 to 5 | Bifactor partial credit, logistic; 1.74 | Loadings -0.22 to 1.60 | Mean squares 0.04 to 0.79; mean 0.21, median 0.12 | 0.21/1.74 = 0.12 |
| Li, F. 2009, Tables 5.10 and 5.12 (PARTIAL) | Reading, US grade 3, N = 827; 8 passages of 3 to 6 | 3PL testlet, logit; 1 | 0.19 to 0.71, mean 0.43 | x mean(a^2) of each passage's items (2.07 to 4.77): 0.43 to 2.91, mean 1.35 | 0.43 |
| Li, D. 2009, Tables 15-17, pp. 79-84 (PARTIAL) | Reading for English learners, US grades 3-5, N = 1,663 and 1,418; 30 items in 8 folders per form | 3PL testlet, logit; taken as 1 | Form B 0.25 to 1.02, mean 0.50. Form C 0.27 to 1.07, mean 0.55 | B: x (1.763^2 + 0.650^2 = 3.53) = mean 1.76. C: x 2.91 = mean 1.61 | 0.50 and 0.55 |
| Yilmaz Kogar 2021, Tables 1-2, pp. 257-258 (PARTIAL) | Reading, PISA 2018, 15; 7 units of 2 to 7 | 2PL testlet, logit; 1 | 0.088 to 0.432, mean 0.22 | x (0.87^2 + 0.33^2 = 0.866): 0.08 to 0.37, mean 0.19 | 0.22 |
| Chang & Wang 2010, Table 3 (FULL text, figures not) | Reading, PIRLS 2006 Taiwan, grade 4; 10 passages of 11 to 14 | Mixed-format testlet model; 1 | 0.168 to 0.489, mean 0.25 | **Not converted**: mean discrimination not given, and the text calls the score a "probit" | 0.25 |

### How the ranges were set

- **Mathematics.** Test summaries (median, mean): Ayan 0.21, 0.55; Zhan 0.43, 0.98; Brandt 0.98, 1.20. Lowest to highest is 0.2 to 1.2, and the middle of the six is about 0.75. The lower half suits a typical question set; the upper half suits an average that includes the rare very strong one.
- **Science.** Medians 0.12, 0.24, 0.46, 0.57; means 0.21, 0.28, 0.68, 0.92. The range follows the means; 0.4 is the middle of the eight (0.37). Only Connecticut covers grades 5 and 8, and its units are assertions scored from linked responses, which can add dependence beyond the stimulus. For ordinary question sets, 0.2 to 0.3 is better supported (age 15).
- **Reading.** Ratios (test means) 0.22, 0.25, 0.43, 0.50, 0.55; mean 0.39. The ratio is the steadier measure here. The 3PL studies have mean(a^2) near 3, that is, an ability variance near 3 logit^2 after guessing is taken out. To carry the ratio to another logistic scale, multiply by that scale's ability variance. That is a rescaling, not an estimate.

### Left out, and why

- **eTIMSS 2019 science** (Dilek et al. 2025, Table 3; PARTIAL): 0.17 to 0.59, mean 0.35 in both booklets, 2PL, sets of 2 to 7 items. Grade, ability variance and discriminations were not found in the part read, so not converted. Read as a ratio, 0.35 falls between the science ratios above.
- **US statewide reading test** (He et al. 2012, Table 6; PARTIAL): 0.06 to 0.19, passages of 9 to 13 items. Grade and discriminations not stated. It shows that some tests give very small effects, below the reading range.
- **Second-hand only, never pooled** (all as listed in Chen 2013): Wang & Wilson 2005 (0.07 to 2.09, 11 testlets, English test), Jiao et al. 2012 (0.16 to 0.27) and 2013 (0.05 to 0.86, K-12 reading).
- **DeMars 2006** (PISA 2000; PARTIAL) judged testlet effects a larger problem in maths than in reading, but I found no testlet variances for the real data. **Yin 2022**: 71 examinees, standard errors about as large as the estimates.
- **Baghaei et al., PIRLS 2021**: a dimension for online reading, not passage effects. **College admission and adult tests** (for example arXiv 1806.10009, 0.03 to 0.64): outside the ages. **Connecticut high school** (median 0.45, mean 0.65): grade 11, outside the ages.

### Transport to ages 8 to 15

- **Mathematics:** all age 15 and PISA-style contexts. Carrying it to ages 8 to 14, or to short shared stems, is an assumption.
- **Science:** grades 5 and 8 rest on one item bank with an unusual scoring unit; ordinary question sets are covered only at age 15.
- **Reading:** best covered. Grade 3, grades 3 to 5 (English learners only) and grade 4 (Taiwan) sit beside age 15. Grades 6 to 8 are not covered. Younger samples give larger ratios except PIRLS, but models and tests differ too, so this is not an age trend.
- **Priors:** with 2 or 3 questions per stimulus the prior matters. F. Li and He et al. used an inverse-gamma(1, 1) prior, which keeps the variance away from zero.

## References

DOIs were resolved at Crossref unless marked. "No DOI found" means I found none.

- Ayan, C., & Baris Pekmezci, F. (2021). The unit testlet dilemma: PISA sample. *International Journal of Assessment Tools in Education, 8*(3), 613-632. https://doi.org/10.21449/ijate.948734
- Brandt, S. (2012). Robustness of multidimensional analyses against local item dependence. *Psychological Test and Assessment Modeling, 54*(1), 36-53. No DOI found.
- Chang, Y., & Wang, J. (2010). Examining testlet effects on the PIRLS 2006 assessment. *Proceedings of IRC 2010*. IEA. No DOI found. https://www.iea.nl/sites/default/files/2019-04/IRC2010_Chang_Wang.pdf
- Chen, Y.-F. (2013). *A mixed-strategies Rasch testlet model for low-stakes testlet-based assessments* [Doctoral dissertation, University of Maryland]. http://hdl.handle.net/1903/14908
- Connecticut State Department of Education. (n.d.). *Connecticut Next Generation Science Standards Assessment 2020-2021 technical report: Volume 4*. No DOI.
- Debeer, D., Buchholz, J., Hartig, J., & Janssen, R. (2014). Student, school, and country differences in sustained test-taking effort in the 2009 PISA reading assessment. *Journal of Educational and Behavioral Statistics, 39*(6), 502-523. https://doi.org/10.3102/1076998614558485
- Debeer, D., & Janssen, R. (2013). Modeling item-position effects within an IRT framework. *Journal of Educational Measurement, 50*(2), 164-185. https://doi.org/10.1111/jedm.12009
- DeMars, C. E. (2006). Application of the bi-factor multidimensional item response theory model to testlet-based tests. *Journal of Educational Measurement, 43*(2), 145-168. https://doi.org/10.1111/j.1745-3984.2006.00010.x
- Dilek, H., Atalay Kabasakal, K., & Goren, S. (2025). Examination of scale transformation and test equating methods in testlet based tests. *Kastamonu Education Journal, 33*(3), 658-671. https://doi.org/10.24106/kefdergi.1750267
- Hartig, J., & Buchholz, J. (2012). A multilevel item response model for item position effects and individual persistence. *Psychological Test and Assessment Modeling, 54*(4), 418-431. No DOI found.
- He, W., Li, F., Wolfe, E. W., & Mao, X. (2012). *Model selection for equating testlet-based tests in the NEAT design: An empirical study* (ERIC ED531547). No DOI.
- Jiao, H., Kamata, A., Wang, S., & Jin, Y. (2012). A multilevel testlet model for dual local dependence. *Journal of Educational Measurement, 49*(1), 82-100. https://doi.org/10.1111/j.1745-3984.2011.00161.x (not opened)
- Jiao, H., Wang, S., & He, W. (2013). Estimation methods for one-parameter testlet models. *Journal of Educational Measurement, 50*(2), 186-203. https://doi.org/10.1111/jedm.12010 (not opened)
- Li, D. (2009). *Developing a common scale for testlet model parameter estimates under the common-item nonequivalent groups design* [Doctoral dissertation, University of Maryland]. http://hdl.handle.net/1903/9109
- Li, F. (2009). *An information correction method for testlet-based test analysis: From the perspectives of item response theory and generalizability theory* [Doctoral dissertation, University of Maryland]. http://hdl.handle.net/1903/9905 (later report, not opened: https://doi.org/10.1002/ets2.12151)
- Nagy, G., Nagengast, B., Becker, M., Rose, N., & Frey, A. (2018). Item position effects in a reading comprehension test: An IRT study of individual differences and individual correlates. *Psychological Test and Assessment Modeling, 60*(2), 165-187. No DOI found.
- OECD. (2024). *Item characteristics and test-taker disengagement in PISA* (Education Working Paper No. 312). https://doi.org/10.1787/7abea67b-en
- Olson, E. (2020). *A multilevel testlet joint model of responses and response time* [Doctoral dissertation, University of Maryland]. https://doi.org/10.13016/idn8-8gke (from the repository record, not Crossref)
- Rose, N., Nagy, G., Nagengast, B., Frey, A., & Becker, M. (2019). Modeling multiple item context effects with generalized linear mixed models. *Frontiers in Psychology, 10*, 248. https://doi.org/10.3389/fpsyg.2019.00248
- Trendtel, M., & Robitzsch, A. (2018). Modeling item position effects with a Bayesian item response model applied to PISA 2009-2015 data. *Psychological Test and Assessment Modeling, 60*(2), 241-263. No DOI found.
- Wang, W.-C., & Wilson, M. (2005). The Rasch testlet model. *Applied Psychological Measurement, 29*(2), 126-149. https://doi.org/10.1177/0146621604271053 (not opened)
- Weirich, S., Hecht, M., Penk, C., Roppelt, A., & Bohme, K. (2017). Item position effects are moderated by changes in test-taking effort. *Applied Psychological Measurement, 41*(2), 115-129. https://doi.org/10.1177/0146621616676791
- Wu, Q., Debeer, D., Buchholz, J., Hartig, J., & Janssen, R. (2019). Predictors of individual performance changes related to item positions in PISA assessments. *Large-scale Assessments in Education, 7*, 5. https://doi.org/10.1186/s40536-019-0073-6
- Yilmaz Kogar, E. (2021). Comparison of testlet effect on parameter estimates using different item response theory models. *Journal of Measurement and Evaluation in Education and Psychology, 12*(3), 254-266. https://doi.org/10.21031/epod.948227
- Yin, C. (2022). *Joint modeling of responses, response time, and answer changes in testlet-based assessment for cognitive diagnosis* [Doctoral dissertation, University of Maryland]. https://doi.org/10.13016/q5fk-trek (from the repository record, not Crossref)
- Zhan, P., Liao, M., & Bian, Y. (2018). Joint testlet cognitive diagnosis modeling for paired local item dependence in response times and response accuracy. *Frontiers in Psychology, 9*, 607. https://doi.org/10.3389/fpsyg.2018.00607
