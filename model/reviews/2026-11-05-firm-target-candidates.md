# Firm published target candidates for flight 1 (next answers and short-gap retention)

Written by claude/unspecified (a sub-agent of the main session), Denver date 4 Nov 2026 (the file is named for 5 Nov,
as briefed). These are **proposals only**. Nothing has been added to `targets.yaml`, and no clause below is graded.
Each is marked **"candidate; needs two blind grades"** (PLAYBOOK §4.4). The bands below are copied from printed
intervals so that a band re-derivation agent can check them. They are not final bands.

**Blindness.** While writing this I read no model value for any target: nothing under `out/` except the process
ledger, nothing in `traces/`, and no score file. I did read `targets.yaml` (keys, roles, sources and clause grades)
and the output of `flight_readiness.py` (readiness only, no statistics). So I could also write the band for these
candidates under §4.4, but I have not done so. A grader should still treat this file as one author's reading.

**Why this exists.** After blind grading, only P8_pre_post is an acceptance test among the 40 held-out
targets, and AT4_r becomes one when its re-derived band applies. Flight 1's proxies (LF_rt, LC_rho, P5_item_repeat,
IL1_d1) are not firm. The flight's critical or flagged subsystems are state estimation, answering and practice gains,
observation and scoring, and encoding and forgetting. This file looks for firm published relationships those
subsystems must reproduce.

## Process followed

- **Wiki first (PROCESS 25).** I ran 8 searches and fetched 8 claim pages. Each search is logged in
  `out/ledger/process.ndjson` (component `wiki-search`, 4 Nov). Only one search surfaced a source used here: the
  interleaving search found Rohrer et al. 2020, used in C9. The testing and spacing searches surfaced Rowland 2014,
  Adesope 2017 and Cepeda 2006/2008. I considered them but did not propose them: their samples are mostly adults, and
  I could not read their intervals. Searches on learning curves, KT benchmarks, guessing and response time surfaced
  nothing I used. Koedinger 2023, Gervet 2020 and pyKT 2022 are not in the wiki. They are worth ingesting there.
- **Data expert and repo-memory (PROCESS 23).** I could not launch either: this sub-agent has no agent-launch tool. As
  a fallback I read the maintainer's dataset index and the target list myself. The facts in it that matter here are
  under "Independence" at the end. The orchestrator should still run the data-expert pass before any of these is
  registered, because rule 1 asks for it.
- **Sources read.** Each candidate gives its read level. FULL means I read the article's text: Koedinger 2023 from
  Europe PMC, Gervet 2020 from the JEDM PDF, and pyKT 2022 from the arXiv PDF. ABSTRACT means only the abstract.
  SECONDARY means a registry page or a summary. No number below comes from a wiki paraphrase.
- **Limits.** Six of the eleven candidates rest on ABSTRACT or SECONDARY reads. For those, the printed interval is
  still to be read from the article. Publisher pages for Yang 2021, Rowland 2014, Adesope 2017, Latimier 2021, Emeny
  2021 and Rohrer 2020 were closed or refused, and I did not use third-party copies.

## Summary

| # | Candidate (estimand) | Subsystem | Type | Source, read level | Age | Firm? (author's guess; graders decide) |
|---|---|---|---|---|---|---|
| C1 | Initial accuracy after instruction (log odds) | answering, observation | constant | Koedinger et al. 2023, FULL | PART (16 of 27 datasets school-age) | likely firm, possibly AGE |
| C2 | Per-opportunity learning rate (log odds) | answering | constant | Koedinger et al. 2023, FULL | PART | likely firm; ID caveat |
| C3 | Spread ordering: student rate << KC rate < student intercept | answering, estimation | ordering | Koedinger et al. 2023, FULL | PART | soft (no interval on the medians) |
| C4 | AUC gain from practice-history counts over static IRT | answering, estimation | sign + constant | Gervet et al. 2020, FULL | ON (most datasets G6-8) | sign firm; size soft |
| C5 | Next-answer predictability of logs (DKT AUC, ASSISTments 2009 and 2015) | estimation, observation | constant | Gervet 2020 + Liu et al. 2022 (pyKT), FULL | ON (G6-8) | firm (two independent groups agree) |
| C6 | Same, on Eedi (UK multiple-choice diagnostics) | estimation, observation | constant | Liu et al. 2022, FULL | ON (UK school) | soft (one group) |
| C7 | Recency windows add ~0 AUC to a log-odds-linear model; non-linear gain on two corpora | memory, estimation | null + interaction | Gervet et al. 2020, FULL | ON | soft (one study) |
| C8 | Classroom testing effect, quiz vs no quiz/restudy | memory | constant | Yang et al. 2021 meta-analysis, ABSTRACT | PART (primary to college) | firm if the interval reads as expected |
| C9 | Interleaved vs blocked maths, 1-month delay, grade 7 (IL1 upgrade) | memory, structure | constant | Rohrer et al. 2020 prereg. cluster RCT, ABSTRACT + WWC | ON (12-13) | firm, pending the printed CI |
| C10 | Spaced vs massed school maths practice, 1-6 week test | memory | sign, age interaction | Emeny et al. 2021 (2 exps), Barzagar Nazari & Ebersbach 2019, ABSTRACT | ON (8-9, 11-13) | soft until intervals are read |
| C11 | Personalised > generic spaced > massed review, 1 month after term | memory, estimation | ordering | Lindsey et al. 2014, ABSTRACT | ON (grade 8) | soft (one study) |

## Candidates

### C1. Initial accuracy after instruction — candidate; needs two blind grades
- **Source.** Koedinger, K. R., Carvalho, P. F., Liu, R., & McLaughlin, E. A. (2023). An astonishing regularity in
  student learning rate. *PNAS*, 120(13). doi:10.1073/pnas.2221311120. Results, "initial knowledge"
  paragraph; SI Table S1. Read level FULL (Europe PMC PMC10068755). Licence: open access.
- **Estimand.** The population intercept θ of an iAFM mixed logistic model: the log odds of a correct first attempt at
  a knowledge component after verbal instruction and before practice. 27 DataShop datasets, 1.3 M observations, from
  online practice systems (ITS, games, online courses). Pooled over datasets: 8 elementary, 8 middle/high, 11 college.
- **Printed.** "median population intercept (θ) across the 27 datasets is 0.638 log odds (M = 0.501, 95% CI =
  [0.285, 0.718]), which converts to 65.42% correct (M = 61.79%, 95% CI = [56.77%, 66.82%])".
- **Band proposal.** [0.285, 0.718] log odds on the across-dataset mean. Clauses: `size`, plus `dir` (below mastery:
  the CI excludes 1.4 log odds, the paper's 80% mastery criterion). The no-effect value is ambiguous for a level. The
  natural nulls are chance (0 log odds) and mastery (1.4), and the interval excludes both.
- **Harness.** A new statistic: fit AFM/iAFM to simulated first-attempt logs and take θ. The function is unspecified.
  Mismatch to declare: the model's population is one age band, while the source pools 27 courses.
- **Why firm.** Printed CI. 27 independent datasets, which is a replication. The estimand is identified as a fitted
  model parameter, and the model selection is reported (iAFM vs AFM by AIC/BIC).
- **Risks for graders.** AGE: 11 of 27 datasets are college. The CI is over datasets, not learners. The KC model is
  chosen per dataset.

### C2. Learning rate per practice opportunity — candidate; needs two blind grades
- **Source.** As C1. Results, "overall learning rate" paragraph. Read level FULL.
- **Estimand.** δ: the increase in log odds of correct per practice opportunity on a KC, within learners, in iAFM, on
  practice systems that give feedback after errors.
- **Printed.** "The median overall learning rate (δ) across datasets is 0.09 log odds (M = 0.15, 95% CI = [0.08,
  0.22]) per opportunity, which converts to a 2.5 percentage point increase for one practice opportunity from the
  median intercept (θ) of 65%."
- **Band proposal.** [0.08, 0.22] log odds per opportunity (the across-dataset mean). It excludes 0. Clauses: `dir`
  (positive) and `size`.
- **Harness.** The slope of the simulated AFM learning curve on first attempts per opportunity, with feedback after
  errors. It bears directly on the next-answer flight: P(correct) as a function of practice count.
- **Why firm.** Printed CI excluding 0. 27 datasets. Growth is estimated within learners, so learner selection is
  absorbed by the student intercepts.
- **Risks.** ID: an AFM slope on observational logs is biased by mastery-based attrition, since learners leave a KC
  when they master it. The paper does not correct for this, and graders should decide whether this is ID or only soft.
  AGE as in C1.

### C3. Where learners differ: intercept, not rate — candidate; needs two blind grades
- **Source.** As C1. Results, variation paragraphs and Table 2. Read level FULL.
- **Printed.** Across datasets, the median SD of student intercepts is 0.651 log odds (M = 0.724, SD = 0.283). The
  median SD of student learning rates is 0.015 (M = 0.022, SD = 0.019). The median SD of KC learning rates is 0.102
  (M = 0.175, SD = 0.177). iAFM beats AFM in 21 of 27 datasets by AIC and in 15 of 27 by BIC. Student-rate IQR by
  grade: 0.015 for upper elementary and 0.018 for middle/high.
- **Type.** Ordering: SD(student rate) < SD(KC rate) < SD(student intercept). Each step is about 7×, judged by the
  cross-dataset SDs. A size clause on the ratio is possible but has no interval.
- **Harness.** Fit iAFM to simulated logs and compare the three SDs. This tests whether the simulator's
  learner-to-learner variation sits in prior knowledge rather than in learning rate. Both the estimator's priors and
  the answering subsystem depend on that.
- **Why considered.** It is replicated over 27 datasets and grade subgroups are reported. **Likely soft**: no interval
  is printed for the medians, and the student-rate SD is near the limit at which the model can detect it.

### C4. History beats a static observation model — candidate; needs two blind grades
- **Source.** Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is deep learning the best approach
  to knowledge tracing? *Journal of Educational Data Mining*, 12(3), 31-54. Table 13 and Tables 3-11. Read level FULL.
- **Estimand.** Next-answer AUC from 5-fold cross-validation split at the learner level, for logistic models with and
  without practice-history features (counts of prior correct answers and attempts in total and per KC). The baseline
  is IRT: ability plus item difficulty, with no history.
- **Printed (AUC, mean ± SD across folds).** IRT vs Best-LR: assist09 0.692 ± 0.006 vs 0.772 ± 0.004; assist12
  0.713 ± 0.001 vs 0.751 ± 0.001; assist15 0.638 ± 0.006 vs 0.702 ± 0.004; assist17 0.681 ± 0.003 vs 0.714 ±
  0.003; squirrel 0.733 ± 0.002 vs 0.765 ± 0.001; spanish 0.679 ± 0.005 vs 0.863 ± 0.002. History raises AUC on all
  9 datasets.
- **Band proposal.** `dir`: ΔAUC(Best-LR − IRT) > 0 on a simulated corpus shaped like assist09 or assist12. `size`:
  from the matching dataset's two printed values, re-derived by the band agent.
- **Harness.** Fit IRT and Best-LR to simulated logs with the same preprocessing (drop learners with fewer than 10
  interactions). The statistic tests that the simulated answers depend on practice history about as much as real
  ones do. A simulator whose answers are IRT-like would fail the sign clause.
- **Why firm (sign).** Nine corpora, one direction. PFA-vs-IRT comparisons elsewhere point the same way. **Size is
  soft**: the ± is the SD across folds, not a sampling interval over populations.

### C5. How predictable real next answers are (KT benchmark) — candidate; needs two blind grades
- **Sources.** Gervet et al. 2020 (as C4), Tables 5 and 11. Liu, Z., Liu, Q., Chen, J., Huang, S., Tang, J., & Luo, W.
  (2022). pyKT: A Python library to benchmark deep learning based knowledge tracing models. *NeurIPS 2022 Datasets and
  Benchmarks*. arXiv:2206.11460, Appendix Tables 8 and 10. Read level FULL for both.
- **Printed.**
  - DKT on ASSISTments 2009: 0.757 ± 0.004 (Gervet; 5-fold, learner-level) and 0.7541 ± 0.0011 (pyKT, question
    level; 20% of learners held out; ± is the SD over 5 training folds).
  - DKT on ASSISTments 2015: 0.731 ± 0.005 (Gervet) and 0.7271 ± 0.0005 (pyKT).
  - AKT on ASSISTments 2009: 0.7853 ± 0.0017 (pyKT).
  - The original BKT is reported at 0.631 on assist09 from earlier literature, with no ±.
- **Estimand.** The ceiling on predicting next answers from history in middle-school ASSISTments logs. It is a
  property of the logs as much as of the estimator.
- **Two harness uses, kept apart.**
  - (a) Simulator target: generate logs shaped like assist09 (Gervet Table 2: 3,241 learners, median 32
    interactions, 124 KCs), fit DKT or Best-LR, and the AUC should fall in the band. A simulator that makes answers
    too deterministic or too noisy fails it.
  - (b) Estimator acceptance test (state estimation is flight-critical): the programme's estimator on the real
    benchmark logs should reach at least the Best-LR or DKT level. This one runs on real data, so it needs the
    data-expert pass and the independence rule below.
- **Band proposal.** For DKT on assist09, the two groups' values lie within 0.003 of each other. The band agent should
  derive the band from both, not from either alone.
- **Why firm.** Two independent groups agree to within 0.004 on two datasets, with large n and the protocol stated.
  The benchmark's earlier inflated values (DKT 0.86) were traced to duplicated rows (Xiong et al. 2016, cited by
  Gervet). The corrected values are the replicated ones.
- **Risks.** The AUC depends on preprocessing (minimum sequence length, how multi-KC items are expanded). pyKT shows
  label leakage inflating KC-level AUC (its Table 3), so the harness must predict question-level, one by one.

### C6. Next-answer predictability on Eedi multiple-choice diagnostics — candidate; needs two blind grades
- **Source.** Liu et al. 2022 (pyKT), Table 8, NIPS34 (NeurIPS 2020 Education Challenge tasks 3-4, Eedi). Read level
  FULL.
- **Printed.** Question-level AUC: DKT 0.7689 ± 0.0002, AKT 0.8033 ± 0.0003, SAKT 0.7517 ± 0.0005.
- **Why it matters.** Eedi items are 4-option multiple-choice diagnostics. That is the observation model with guessing,
  which the ASSISTments rows of C5 do not exercise.
- **Grade expectation.** Soft: one group, with no second independent benchmark found. `eedi-neurips2020` is on disk,
  so the programme could recompute it (PLAYBOOK §4.2) as a check of its own pipeline.

### C7. Recency windows add nothing to a linear model, but do to a non-linear one — candidate; needs two blind grades
- **Source.** Gervet et al. 2020, Table 13 and §7.1. Read level FULL.
- **Printed (AUC, Best-LR vs TW-LR, which adds DAS3H time windows of {1/24, 1, 7, 30, ∞} days).** assist12 0.751 vs
  0.750; assist17 0.714 vs 0.717; algebra05 0.831 vs 0.829; bridge06 0.803 vs 0.799; squirrel 0.765 vs 0.766. A
  feedforward network gains +0.014 (assist12) and +0.048 (assist17) from the same windows.
- **Clauses.** A `no-effect` clause: in a log-odds-linear model, recency within 1-30 days adds no more than about
  0.004 AUC beyond counts. An interaction clause: a non-linear model gains from recency on two corpora.
- **Why it matters for flight 1.** This is the short-gap forgetting signature in next-answer logs. The memory rivals
  are flown flagged at gaps of days to weeks. A simulator whose forgetting at those gaps makes recency strongly
  linear-predictive would fail the null clause. The interaction clause is where the rivals could differ.
- **Grade expectation.** Soft: one study, with no interval on the differences. It is a null clause, so a band that
  admits 0 is correct here.

### C8. Classroom testing effect — candidate; needs two blind grades
- **Source.** Yang, C., Luo, L., Vadillo, M. A., Yu, R., & Shanks, D. R. (2021). Testing (quizzing) boosts classroom
  learning: A systematic and meta-analytic review. *Psychological Bulletin*. doi:10.1037/bul0000309 (volume and pages not checked).
  Read level ABSTRACT. The publisher page is closed and I did not use a third-party copy.
- **Printed (abstract).** Overall g = 0.499. 222 independent studies, 48,478 students. Moderated by the control
  condition, format consistency, feedback, repetitions, and test timepoint. The interval and the education-level and
  retention-interval subgroups must be read from the article.
- **Estimand.** A class achievement test after quizzing vs a non-quizzed control (restudy and others), in real
  classrooms, primary to college.
- **Band proposal.** From the printed 95% CI, preferably the primary and secondary subgroup at retention intervals of
  1-28 days if the paper prints one. A grader reads it. I do not supply one from memory.
- **Why firm if the interval is as expected.** A meta-analysis of classroom studies with a very large k, and the
  estimand is identified by experimental contrasts. Rowland 2014 and Adesope 2017 replicate the direction. Both are in
  the wiki, but their samples are mostly adults.
- **Risks.** AGE: pooled with college. FORK: many moderators. Mixed control conditions; the restudy-only subset is
  the cleaner estimand.

### C9. Interleaved vs blocked mathematics practice, one month later, grade 7 (IL1_d1 upgrade) — candidate; needs two blind grades
- **Source.** Rohrer, D., Dedrick, R. F., Hartwig, M. K., & Cheung, C.-N. (2020). A randomized controlled trial of
  interleaved mathematics practice. *Journal of Educational Psychology*, 112(1), 40-52. doi:10.1037/edu0000367. Read
  level ABSTRACT, plus the WWC study page (ies.ed.gov/ncee/wwc/Study/88770, SECONDARY). Wiki claim:
  `interleaved-practice-beats-blocked-delayed-test-rohrer-2019`.
- **Printed.** Abstract: preregistered cluster RCT, 54 grade-7 classes, interleaved vs blocked assignments over 4
  months, then an unannounced test one month later, 61% vs 38%, d = 0.83. WWC: "Meets WWC standards without
  reservations", n = 787, means 62.17 vs 37.60, statistically significant. Pilot: n = 83, 51.00 vs 22.00,
  significant. A 95% CI of [0.68, 0.97] appears only in a secondary note. **It must be read from the article before
  any band is set.**
- **Proposal.** This is a replication, in a better design, of the source behind IL1_d1 (Rohrer, Dedrick & Stershic
  2015). Under §4.4 "Upgrades", it is the `upgrade_source` that could make IL1's `dir` and `size` clauses firm. It is
  not a new key. IL1_d1 is a flight-1 proxy.
- **Risks.** The test was at about one month: WWC lists the period as 43 days. That is at the edge of "short gap". The
  per-problem-type effects are confounded with time since practice, as the authors say (wiki claim). Use the overall
  contrast only.

### C10. Spaced vs massed school mathematics practice, 1-6 weeks — candidate; needs two blind grades
- **Sources.**
  - Emeny, W. G., Hartwig, M. K., & Rohrer, D. (2021). Spaced mathematics practice improves test scores and reduces
    overconfidence. *Applied Cognitive Psychology*, 35(4), 1082-1089. doi:10.1002/acp.3814. Two experiments, Year 7
    (ages 11-12). Practice was massed into one session or spread over three sessions 1 week apart, and a test followed
    1 month later.
  - Barzagar Nazari, K., & Ebersbach, M. (2019). Distributing mathematical practice of third and seventh graders.
    *Applied Cognitive Psychology*. doi:10.1002/acp.3485 (volume and pages not checked). N = 213. Three sets in one day vs one set
    per day, with tests at 1 and 6 weeks. Bayesian: Grade 7 positive at both tests, Grade 3 only at 1 week.
  - Direction replicated in a meta-analysis: Latimier, Peyre & Ramus (2021), *Educational Psychology Review*, 33,
    959-987, spaced vs massed retrieval practice, g = 0.74. Mostly adults; SECONDARY.
- **Read level.** ABSTRACT for all three. Effect sizes and intervals are still to be read. One of Emeny 2021's
  experiments may have OSF data (osf.io/vcf6e).
- **Clauses.** `dir`: spaced > massed at 1-6 weeks, ages 11-13. An interaction: the benefit at 6 weeks holds in
  grade 7 but is not supported in grade 3. This is a candidate age moderator for the memory rivals.
- **Grade expectation.** Soft until intervals are read. There are three experiments in two labs, so N and replication
  are not the problem; the missing printed interval is.

### C11. Personalised review > generic spacing > massed, one month after term, grade 8 — candidate; needs two blind grades
- **Source.** Lindsey, R. V., Shroyer, J. D., Pashler, H., & Mozer, M. C. (2014). Improving students' long-term
  knowledge retention through personalized review. *Psychological Science*.
  doi:10.1177/0956797613504302 (volume and pages not checked). Read level ABSTRACT. Listed in the maintainer's dataset index as a spacing source.
- **Printed (abstract).** A semester-long middle-school foreign-language course, with review strategies matched for
  time. On a cumulative exam after the end of term, personalised review was +16.5% over massed study and +10.0% over
  one-size-fits-all spacing.
- **Type.** Ordering over three schedules within learners. Material was assigned to schedules within each student,
  which identifies the contrast well.
- **Why it matters.** It joins the estimator (personalisation from the inferred state) to retention, which is exactly
  flight 1's join. A model whose state estimate carries no information about forgetting predicts that personalised
  and generic spacing are equal.
- **Grade expectation.** Soft: one study, the interval unread, and "%" is ambiguous (relative or points?) until the
  article is read. The exam was about a month after term, at the long end of the window.

## Looked for and not found (gaps, with leads)

- **Response time and errors, ages 8-14.** I found no firm published relationship with a printed interval. Leads:
  - Goldhammer et al. 2014 (*J. Educ. Psych.*, doi:10.1037/a0034716): the time-on-task effect is positive for
    problem solving and negative for routine reading, and moderated by skill. Adults 16-65 (PIAAC), ABSTRACT. Its PISA
    replication at age 15 (Naumann & Goldhammer 2017) is unread.
  - Wise & Kong 2005 and Wise 2017: rapid guesses are correct at about chance. No school-age interval found.
  Best route: compute it from data (PLAYBOOK §4.2, the maintainer's dataset index: assist2012 `ms_first_response`, edmcup2023). Ask the data
  expert first.
- **Guessing in the observation model** (a 3PL lower asymptote for school items). TIMSS/NAEP item-parameter tables
  are a possible route. Rodriguez 2005 (doi:10.1111/j.1745-3992.2005.00006.x; 3 vs 4 options) is ABSTRACT only.
  `guessing-gaming` G1 is the programme's own fit, pooled across ages.
- **Retention as a function of the gap itself (1-28 days) in school practice logs.** This is the ASSISTments ARRS
  delayed retention tests at 7/14/28/56 days (Xiong, Wang & Beck, WPI 2013 and 2017). The WPI repository returned 503
  during this search. It is a strong lead, because the age is right and the gap is the estimand.
- **Rejected:** Donoghue & Hattie 2021 (*Frontiers in Education*): it pools heterogeneous designs and its subgroup
  table is garbled. Rowland 2014 and Adesope 2017 as stand-alone targets: mostly adults and intervals unread. They
  stay as direction support for C8.

## Independence (from the maintainer's dataset index; for the orchestrator before registering)

- `assist2012` (registered) is Gervet's assist12. `eedi-neurips2020` (on disk) is pyKT's NIPS34. `osf-pfeg4`
  (registered, sign-up) is the Rohrer interleaving trial's data. If flight 1's corpus is one of these, a target built
  on the same corpus is not independent of the flight. Choose the flight corpus, or the target's dataset row, so that
  they differ, and record it.
- C5(b) and C6 recomputation run on real data. PROCESS 23 requires the data-expert pass first.

Bears on: target-grading, flight-1 (IL1_d1 via C9; LF_rt, P5_item_repeat via C1-C4; state-estimator via C5, C11)
