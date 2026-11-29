# Row 401 sleep term: primary sources read (2026-11-21)

**Revised 21 Nov 2026: four full texts supplied by the maintainer.** Wilhelm et al. (2008), Snell et al. (2007) and
Olds et al. (2010) were read in full. The Backhaus et al. (2008) copy supplied holds only pp. 76–77 (introduction and
methods) plus a vendor advert page, so its results remain unread (section 3e). Changed as a result: section 1
(Wilhelm), new sections 3e (Backhaus) and 4b (Snell), section 4a (Olds), sections 5 and 6, and the recommended sizes
and bands (bedtime by age is now sourced for ages 8–14, not extrapolated; wake time, time asleep and the per-learner
spread are revised; the retention-points central value moves from +6 to +7). Gais et al. (2006) is still unread. The
supplied PDFs are in a working copy (not
committed).

For: `WD_SLEEP` (ROW401-TIME-WITHIN-DAY.md section 2.6; `mechanisms.yaml`, memory-forgetting, `planned_changes`,
within-day-time, requirements `sleep` and `sleep-sources`). Reader: an agent session (claude/unspecified), at the
request of the main session. Nothing here has been checked by a person.

Scope: (1) the size of the sleep-against-wake difference in declarative retention, for school-age children if possible;
(2) its form (a one-off boost, a slower rate, or protection from interference) and whether it depends on how long
before sleep the learning happened; (3) school-night bed and wake times for ages 8 to 14.

Method. Every DOI below was resolved against Crossref (`api.crossref.org/works/<doi>`). Title, first author and year
were checked against the record. Searches used topic terms only. Full text was read where an open copy was found
(publisher OA, PLOS, White Rose eprints, PsyArXiv, a university repository). Figures were read off rendered page images.
Those values are marked "fig. read-off". Their precision is about ±0.02 in proportion. Scratch copies are in
a working copy (not committed).

Read levels: FULL = full text read, including tables and figures. FULL-TEXT (no tables) = an author manuscript without
its tables and figures. PARTIAL = some pages of the full text only (the pages read are named). ABSTRACT = abstract
only. NONE.

---

## 1. Wilhelm, Diekelmann & Born (2008)

Wilhelm, I., Diekelmann, S., & Born, J. (2008). Sleep in children improves memory performance on declarative but not
procedural tasks. *Learning & Memory, 15*(5), 373–377. https://doi.org/10.1101/lm.803708
(Crossref: title, Wilhelm, 2008, vol 15(5) 373-377: match.)

**Read level: FULL** (publisher PDF supplied by the maintainer, 21 Nov; journal pp. 373–377, all text, Figures 1–2 and
Table 1). Pages below are journal pages.

- Design (p. 373): within-subject, two conditions at the child's home at least 1 week apart, order balanced.
  **Sleep:** learning at about 20:00 (children) or 22:00 (adults), lights off at the habitual time (children between
  19:30 and 21:30; adults 22:00–24:00), woken at the usual time, retrieval about 60 min after waking; learning to
  retrieval "averaged 11 h". **Wake:** learning about 60 min after waking in the morning, retrieval after about 11 h
  of wakefulness. Time of day is therefore confounded with condition (the authors say so, p. 376).
- Participants (p. 373): **15 children aged 6–8** (mean 7.5 ± 0.16 SEM yr, 9 girls) and 15 adults (26.5 ± 1.3 yr).
  Polysomnography on the experimental night.
- Word pairs (pp. 373–374): children learned **20 pairs**, adults 40, to a criterion of 60% correct; cued recall at
  learning and once at retrieval. Retention = items recalled at retrieval minus items at the criterion trial.
  2D object location: 15 card pairs, criterion 40% (children) and 60% (adults).
- Retention per condition, **Figure 1A (p. 374), fig. read-off (±0.1 pair)**, change in word pairs recalled:
  children **sleep +1.8 (SEM ≈ 0.42), wake +0.2 (SEM ≈ 0.53)**; adults sleep +2.3 (SEM ≈ 0.78), wake −0.3
  (SEM ≈ 1.2). As a share of the list, children's sleep-minus-wake difference is about 1.6 of 20 pairs, **about 8
  percentage points**; adults about 2.5 of 40, about 6 points. The criterion-trial levels themselves are not printed
  (p. 374 says only that they did not differ between conditions, P > 0.20), so no retained-items ratio can be formed.
- Figure 1B (p. 374), fig. read-off: change in card locations recalled, children **sleep −0.3, wake −11.1**; adults
  sleep −4.4, wake −19.5. The axis runs to −25 while the task had 15 card pairs, so the unit is probably percent,
  though the caption says "number of recalled items"; **the unit is unresolved and these values are not used for a
  size**. The shape is used: over sleep, almost no loss; over wake, a clear loss.
- Statistics printed (p. 374): word pairs, sleep/wake main effect **F(1,28) = 17.14, P < 0.001**; pairwise sleep
  against wake P < 0.01 (children), P < 0.05 (adults). Card locations F(1,28) = 10.77, P < 0.01. Age main effect
  P > 0.35 and sleep/wake × age interaction **P > 0.40** for both declarative tasks.
- Effect sizes: none printed. Computed here from the printed F (both age groups pooled, as the F is): word pairs
  t = √17.14 = 4.14, **dz ≈ 0.76**, partial η² = 0.38; card locations dz ≈ 0.60, partial η² = 0.28. These are
  within-subject standardisations and are not comparable to Berres's between-condition g. A between-condition d for
  the children alone, from the fig. read-off means and SEMs (SD = SEM × √15), is about 0.86; it inherits the read-off
  error and is indicative only.
- Children's sleep (Table 1, p. 376): total sleep time **567.05 ± 16.59 min (9.45 h)**, SWS 170.60 min. No sleep
  parameter correlated with retention (r < 0.32, p. 375).
- Procedural (finger tapping, p. 374–375, Figure 2): children gained more over wake than over sleep; not used here.

Population distance: ages 6–8, just below the target range; n = 15 per group; German children.
**Verdict: usable.** It is the direct test of "the child benefit is about the adult benefit" and confirms it
(interaction P > 0.40). The child word-pair difference, about +8 points of the list over ~11 h, sits inside the
retention band below. Its design is the time-of-day-confounded one (Berres's 0.54 cell), so it does not argue for a
larger g. The card-location shape (sleep ≈ no loss, wake = loss) supports form item (b): no decay over the sleep window.

---

## 2. Berres & Erdfelder (2021), meta-analysis

Berres, S., & Erdfelder, E. (2021). The sleep benefit in episodic memory: An integrative review and a meta-analysis.
*Psychological Bulletin, 147*(12), 1309–1353. https://doi.org/10.1037/bul0000350
(Crossref: title, Berres, 2021-12, 147(12) 1309-1353: match.)

Accepted manuscript on PsyArXiv: https://doi.org/10.31234/osf.io/r2an6. Crossref title match, posted 2022. Note: Crossref
lists this preprint's authors as "Sabrina Shakoor, Edgar Erdfelder". The PDF itself names Berres & Erdfelder, with the
same ORCID 0000-0001-9868-8824 and the same title. This is a metadata discrepancy (probably a name change), not a
different paper.

**Read level: FULL** (the accepted manuscript, 147 pp. "The current manuscript has been accepted for publication in
Psychological Bulletin"). Page numbers below are the manuscript's own running-head pages, not the journal's. The
supplement (Tables S1–S58) was **not** read.

Scope: 823 effect sizes, 271 independent samples, 177 articles, 1967–2019. Multilevel meta-regression with robust
variance estimation (RVE). Episodic memory, sleep against wake over a retention interval. Included only when the sleep
and wake intervals differed by under 8 h (p. 39–40).

| Quantity | Value | Location |
|---|---|---|
| Overall sleep benefit | g = 0.44, SE 0.03, 95% CI [0.39, 0.50], k = 823, m = 271 | p. 55 |
| Overall, corrected for funnel asymmetry (modified Egger) | g = 0.28, SE 0.10, 95% CI [0.07, 0.48] | p. 64 |
| Children and adolescents (< 18 y) | g = 0.41, SE 0.11, 95% CI [0.18, 0.65], k = 44, m = 20 | Table 2, p. 136; text p. 61 |
| Adults (18–59) | g = 0.43 [0.38, 0.48], k = 705, m = 224 | Table 2, p. 136 |
| Older adults (60+) | g = 0.26 [−0.09, 0.62], k = 28, m = 10 | Table 2, p. 136 |
| Age moderator test | F(3, 20.24) = 0.53, p = .600 | p. 61 |
| Verbal material | g = 0.46 [0.38, 0.55] | Table 2, p. 136 |
| Free / cued recall / recognition (all materials) | 0.49 / 0.45 / 0.38 | Table 2, p. 136 |
| Same, words and word pairs only | 0.63 / 0.47 / 0.33, F(3, 28.05) = 5.06, p = .013 | p. 60 (Table S8, not read) |
| With restudy / no restudy at encoding | 0.55 [0.46, 0.64] / 0.38 [0.32, 0.44], p = .002 | Table 2, p. 135 |
| With testing / no testing at encoding | 0.40 / 0.46, p = .256 | Table 2, p. 135 |
| Pre-post change measure / delayed test only | 0.58 [0.50, 0.67] / 0.39 [0.34, 0.44] | Table 2, p. 136; p. 61 |
| Design "natural sleep and wakefulness" (learn in the evening and test in the morning, against learn in the morning and test in the evening, so time of day is confounded) | g = 0.54 [0.46, 0.61], k = 365, m = 138 | Table 2, p. 136; definition p. 41 |
| Daytime nap (sleep against wake at the same time of day) | g = 0.34 [0.22, 0.45], m = 60 | Table 2, p. 136 |
| Nighttime nap | g = 0.54 [0.08, 1.01], m = 10 | Table 2, p. 136 |
| Total sleep deprivation, tested after a recovery night (time of day and fatigue both equated) | g = 0.14 [−0.13, 0.42], m = 23, p = .278 | Table 2, p. 136–137 |
| Total sleep deprivation, no recovery night | g = 0.30 [0.10, 0.49], m = 17 | Table 2, p. 137 |
| Retention-interval length (per hour) | β = −0.001, SE 0.002, 95% CI [−0.01, 0.01], p = .744 | p. 63; Table 2 note p. 137 |
| Retention intervals in the corpus | M 17.15 h, SD 47.76, median 12 h, range 0.67–720 h | Table 1, p. 133 |
| Total sleep time (TST) as a predictor (per hour) | β = −0.003, SE 0.03, p = .931, k = 641 | p. 62 |
| Slow-wave sleep (SWS) as a predictor | β = 0.05, p = .558; REM β = −0.016, p = .901 | p. 62 |
| Heterogeneity (intercept-only) | τ² = 0.15; I²(total) = 60% | Table 2 note, p. 137 |

The paper reports no confound flag for time of day as such. The design moderator is its closest stand-in: "natural
sleep and wakefulness" is the time-of-day-confounded design, and the other designs equate time of day to differing
degrees. Sleep intervals were also longer than wake intervals in 14 articles (difference 36 s to 6.99 h, mean 2.95 h).
Almost all ran in that direction, so the comparison is conservative on length (p. 40).

Other moderators: the authors cite Astill et al. (2012), a meta-analysis of children aged 5–12, for no correlation
between sleep duration and explicit memory (r = 0.07, k = 11; p. 32). This is secondary and was not read.

Population distance: the child cell pools everyone under 18 (k = 44 from 20 samples). The supplement says which
studies fall in it; that was not read.

**Verdict: usable.** This is the anchor for the size. Use g ≈ 0.4 for children, with the time-of-day-controlled designs
(0.14–0.34) and the bias-corrected 0.28 as the lower band. It also gives the strongest evidence on form (section 6): the
benefit does not grow with interval length or with sleep duration.

---

## 3. Further primary sources

### 3a. Potkin & Bunney (2012): ages 10–14, word pairs, 12 h sleep against 12 h wake

Potkin, K. T., & Bunney, W. E., Jr. (2012). Sleep improves memory: The effect of sleep on long term memory in early
adolescence. *PLoS ONE, 7*(8), e42191. https://doi.org/10.1371/journal.pone.0042191 (Crossref match.)

**Read level: FULL** (PLOS PDF, 4 pp.).
- Participants: 40 pupils at a California public middle school, ages 10–14. After removing 3 outliers, 19 sleep and 18
  no-sleep. Mean age 12.95 (SD 1.05) against 12.4 (SD 2.15) (Table 1, p. 3). Between-subjects, randomised within sex.
  Tested at home on weekends or school breaks.
- Task: 10 auditory paired associates (related and unrelated), three study passes, then cued recall. **No immediate
  test**, so this is a delayed-test-only measure (p. 2).
- Sleep group learned at 21:00 and was tested at 09:00. Wake group learned at 09:00 and was tested at 21:00. Retention
  interval 12 h (p. 2). Control task: WAIS letter-number span, unchanged in both groups and at both times (p. 2–3), which
  is evidence against a time-of-day artefact at retrieval.
- Result, Table 1 (p. 3): pairs correct after 12 h, **sleep 7.37 (SD 1.74) against no sleep 6.11 (SD 1.60)**, p = .029,
  "an increase of 20.6%". With outliers kept: 7.5 against 5.9, p < .009 (p. 2).
- Effect size (computed here from Table 1, not reported in the paper): pooled SD 1.67, **d ≈ 0.75** (Hedges g ≈ 0.74),
  ratio 1.21.
- Sleep was self-reported as 8–10 h and was not measured (p. 3).

Population: in range (10–14). Material: paired associates, close to vocabulary or fact pairs.
**Verdict: usable as one point, at the upper edge.** n = 37, no immediate test (encoding differences cannot be ruled
out), and the time-of-day design is confounded. It sits at the high end of Berres's child CI.

### 3b. Henderson, Weighall, Brown & Gaskell (2012): ages 7–12, novel vocabulary, AM against PM groups

Henderson, L. M., Weighall, A. R., Brown, H., & Gaskell, M. G. (2012). Consolidation of vocabulary is associated with
sleep in children. *Developmental Science, 15*(5), 674–687. https://doi.org/10.1111/j.1467-7687.2012.01172.x
(Crossref match.)

**Read level: FULL-TEXT (no tables).** The White Rose author manuscript omits Tables 1–3 and Figures 1–6 (legends only,
pp. 35–36). Pages below are the manuscript's printed pages.
- 53 children aged 7–12 at three boarding schools in North Yorkshire. AM group n = 26, PM group n = 27, between-subjects
  (p. 9). AM sessions 07:30–09:30, PM sessions 16:30–19:00. Tests at 0 h, ~12 h, 24 h and 1 week (p. 10). Footnote 1
  (p. 31): "many children had a bedtime of around 19:00". Because of that, the PM group's 0–12 h gap was longer.
- Material: 16 novel spoken word forms (e.g. "biscal"), each heard 18 times. Cued recall from the first syllable, 2AFC
  recognition, and a lexical-competition (pause detection) test. Also a 10-pair 2D object-location task based on Wilhelm
  et al. (2008).
- **Cued recall, change in percent correct (p. 15):**
  - AM group over the waking 0–12 h: **+3.85 (SD 10.76), n.s.** Over the following night (12–24 h): **+27.88 (SD 17.61)**.
    From 24 h to 1 week: +17.07 (SD 13.64).
  - PM group over the night (0–12 h): **+35.88 (SD 16.41)**. Over the following day (12–24 h): +4.86 (SD 9.23). From
    24 h to 1 week: +6.72 (SD 8.99).
  - So recall rose by about 28–36 points across whichever night came first, and by about 4–5 points across a day.
- No correlation between the hours elapsed and the gains: cued recall AM r = .12, PM r = −.07 for 0–12 h; .04 and .15
  for 12–24 h (p. 16). That is direct evidence that the gain tracks the night, not the clock hours.
- Object location (p. 16): the AM group's accuracy fell over the 12 waking hours (t(25) = 3.27, p < .01). The PM group's
  did not change over the night. Both improved from 12 h to 24 h.
- There was no AM/PM difference at the 0-hour test (p. 16), which is evidence against a circadian encoding artefact.
- Age did not correlate with improvement (p. 13).

Population: in range at the upper end (7–12). Material: school-like (new vocabulary), but these are novel *word forms*
learned to a low level. The overnight *gain* reflects lexical consolidation and may not carry over to fact retention.
**Verdict: usable for form and timing, not for the size of the fact-retention term.** The effect (d ≈ 2.3 from the
change scores, computed here) is far above Berres's pooled value because the measure is an improvement score on weakly
encoded forms.

### 3c. James, Gaskell & Henderson (2020): ages 8–12, novel vocabulary, AM against PM within-subject, actigraphy

James, E., Gaskell, M. G., & Henderson, L. M. (2020). Sleep-dependent consolidation in children with comprehension and
vocabulary weaknesses: It'll be alright on the night? *Journal of Child Psychology and Psychiatry, 61*(10), 1104–1115.
https://doi.org/10.1111/jcpp.13253 (Crossref match. Preprint https://doi.org/10.31234/osf.io/5bmpt.)

**Read level: FULL** (published version, CC BY, White Rose eprint 160724). Pages are article pages (the PDF has a cover
sheet).
- 30 children aged 8–12 (15 poor and 15 good comprehenders). Mean age 10;04 and 11;0 (Table 1, p. 3). Within-subject:
  each child did both an AM-encoding set and a PM-encoding set, a week or more apart.
- Encoding times: AM median **08:56** (range 08:35–10:09). PM "as close as possible to their bedtime", median **19:34**
  (range 17:55–21:25). Tests at ~12 h and ~24 h, plus a follow-up 1–2 months later (p. 3).
- Actigraph total sleep time for the test night (Table 1, p. 3): poor comprehenders 482 min (AM set) and 500 min (PM
  set); good comprehenders 461 and 459 min.
- Material: 12 novel names of living things ("komondor"), 19 exposures each. Stem completion, picture naming and
  definitions. Also a 10-pair object-location task.
- Proportion correct, fig. read-off (Figure 2 p. 5 for picture naming; Figure 4 p. 6 for stem completion):

| Measure, group | AM: 0 h → 12 h (wake) → 24 h (sleep) | PM: 0 h → 12 h (sleep) → 24 h (wake) |
|---|---|---|
| Stem completion, good | .40 → .33 → .46 | .36 → .45 → .53 |
| Stem completion, poor | .30 → .23 → .26 | .16 → .36 → .46 |
| Picture naming, good | .36 → .32 → .41 | .28 → .42 → .47 |
| Picture naming, poor | .22 → .21 → .24 | .15 → .29 → .37 |

- Model statistics (minus signs are lost in the text extraction and were read from the page image). Encoding-time ×
  session over 0–12 h: picture naming β = .62, SE .11, p < .001 (p. 5). Stem completion β = .73, SE .14, p < .001
  (p. 6). Object location (p. 7): "a smaller decline following PM-encoding that featured sleep", β = .31, p = .031, and
  "no further benefits … for sleep to recover information lost from morning".
- Follow-up 1–2 months later (pp. 5–6): the encoding-time × session interaction favoured PM encoding (picture naming
  β = .24, p < .001; stem completion β = .19, p = .005). Abstract: "Sleeping soon after learning had long-lasting
  benefits".

Population: in range (8–12, UK). Material: school-like vocabulary. The PM 0-hour level is lower than the AM level
(evening encoding is weaker), which is a time-of-day effect on *encoding* that the simulator should not pick up from
sleep.
**Verdict: usable for form and timing.** Over 12 waking hours, word-form recall falls by about 0.01–0.07. Over a night
it rises by about 0.09–0.20. Object locations decay less over a night, and what was lost before sleep is not recovered.

### 3d. Payne et al. (2012): adults, word pairs, sleep soon after learning against after a day awake

Payne, J. D., Tucker, M. A., Ellenbogen, J. M., Wamsley, E. J., Walker, M. P., Schacter, D. L., & Stickgold, R. (2012).
Memory for semantically related and unrelated declarative information: The benefit of sleep, the cost of wake. *PLoS
ONE, 7*(3), e33079. https://doi.org/10.1371/journal.pone.0033079 (Crossref match.)

**Read level: FULL** (PLOS PDF). This is adult (n = 207 students, mean age about 20; p. 2) and was read for the timing
question only.
- Training at 09:00 or 21:00 to a 60% criterion. Final-trial recall 68.6–78.6% (Table 2, p. 4). Tested after 30 min,
  12 h or 24 h.
- 12 h, retest minus training (Figure 2, p. 4): **sleep +6.6 against wake +0.8** percentage points, F(1,76) = 7.23,
  p = .009. Unrelated pairs: sleep about +7, wake about −5. Related pairs: no difference.
- 24 h (p. 4): sleep first ("immediate sleep", trained at 21:00) **+0.7 (SE 2.1)** against wake first ("delayed sleep",
  trained at 09:00) **−6.5 (SE 2.6)**, F(1,63) = 5.44, p = .02.
- Wake that came after a night of sleep produced about half the forgetting of wake that came straight after learning,
  for unrelated pairs (p. 4, "12 h v. 24 hr Comparisons").

Population: adults, far from 8–14. **Verdict: usable only for the qualitative timing result.** Sleeping first is better
at 24 h, and sleep stabilises traces against the waking forgetting that follows.

### 3e. Backhaus, Hoeckesfeld, Born, Hohagen & Junghanns (2008): ages 9–12, word pairs, immediate against delayed sleep

Backhaus, J., Hoeckesfeld, R., Born, J., Hohagen, F., & Junghanns, K. (2008). Immediate as well as delayed post
learning sleep but not wakefulness enhances declarative memory consolidation in children. *Neurobiology of Learning
and Memory, 89*(1), 76–80. https://doi.org/10.1016/j.nlm.2007.08.010 (Crossref match.)

**Read level: PARTIAL (journal pp. 76–77 only).** The copy supplied on 21 Nov is a three-page file: journal pp. 76
and 77 (abstract, introduction, methods to the start of 2.4) and a vendor advert page. **Pages 78–80 (the rest of
the analysis definition, the results, any table or figure of recall, and the discussion) are not in it.** No
retention value, test statistic or effect size could be read.

What pp. 76–77 establish:
- Participants (p. 77, 2.1): **27 children (13 girls) aged 9–12, mean 10.1 ± 0.1 yr**, from public schools, regular
  sleep–wake rhythm, no regular daytime naps. In the target range.
- Design (p. 77, 2.2 and Fig. 1): within-subject, two conditions 1 week apart, order balanced, at home.
  **Sleep–Wake:** learning in the evening "before they went to bed at their usual bedtime"; retrieval 1 the next
  morning after a night of normal sleep; retrieval 2 that evening "after a period of daytime wakefulness that had the
  same duration as the child's habitual nocturnal sleep period". **Wake–Sleep:** learning in the morning; retrieval 1
  that evening after wakefulness of the same length; retrieval 2 the next morning after a night of sleep. So the
  retention intervals are each about one habitual night long; their length in hours is not on these pages.
- Material (p. 77): 40 related pairs of German concrete nouns (plus 2 buffer pairs at each end), shown 5 s each on
  the first pass and 2 s thereafter, cued recall with feedback, repeated until **50% correct (20 words)**. No
  feedback at either retrieval.
- Measurement (p. 77): polysomnography on both conditions' nights; actigraphy during the wake periods to rule out
  naps. Retention defined as words recalled at retrieval 1 or 2 minus words at the criterion trial (2.4, continues on
  the missing p. 78).
- The hypothesis (p. 76, last paragraph of the introduction): if sleep has a specific effect, recall should rise
  further at the second retrieval of the Wake–Sleep condition, that is, after sleep that comes only after a day awake.

What the abstract (p. 76) says of the result, with no numbers: "In both conditions retention of declarative memory
was significantly increased only after an interval of sleep that either followed immediately after learning (as in
the Sleep–Wake condition) or that followed after daytime wakefulness (as in the Wake–Sleep condition), respectively."

**Verdict: usable for the qualitative timing result only, as before.** In 9–12-year-olds, sleep that comes after a
day awake still raises retention, and the waking interval does not. Whether immediate sleep gives a larger step than
delayed sleep, and by how much, is on pp. 78–80, which were not supplied. Nothing from Backhaus sets a size or a band
here. The "Articles not read" list asks for those pages.

### 3f. Not read in full, abstract only (bears on timing)

- Gais, S., Lucas, B., & Born, J. (2006). Sleep after learning aids memory recall. *Learning & Memory, 13*(3), 259–262.
  https://doi.org/10.1101/lm.132106 (Crossref match; PMC10807868.)
  **ABSTRACT** (the PMC body is withheld from the API, and the PMC PDF sits behind a captcha). High-school students
  learning vocabulary: "declarative memory is enhanced when sleep follows within a few hours of learning, independent of
  time of day, and with equal amounts of interference". Ages about 17, at the edge of the range. **Still not supplied
  (21 Nov).** The setting it bears on, whether the step shrinks when learning precedes sleep by more than a few hours
  (form item (c) below has no hours-before-sleep factor), **stays unverified**.

### 3g. Werchan & Gómez (2014): age 2.5, novel words, a 4-hour nap against 4 hours awake (found by David, read in full)

Werchan, D. M., & Gómez, R. L. (2014). Wakefulness (not sleep) promotes generalization of word learning in
2.5-year-old children. *Child Development, 85*(2), 429–436. https://doi.org/10.1111/cdev.12149 (DOI as printed, p. 429.)

**Design (pp. 430–431).** 27 children aged 30–35 months analysed, 9 per group, randomly assigned: tested immediately,
after a 4-hour delay containing their usual nap (mean nap 90 min), or after 4 hours awake. Each learned labels for three
novel object categories, three exemplars each, every exemplar on a different coloured background. The test asked for the
label on a new exemplar (four-choice, chance 25%), so it measures **generalisation**, not retention of what was shown.

**Result (pp. 431–432, Figure 2).** Only the wake group generalised above chance (about 82% correct; t(8) = 11.09,
p < .001). The nap group (about 42%) did not differ from the immediate group (about 44%; t(16) = 0.158, p = .877).
Wake beat nap, t(16) = 4.2, p = .001, r = .72. Time of day of the test did not predict performance.

**The authors' reading (pp. 432–434).** Sleep stabilises what was encoded, including irrelevant details (the
backgrounds); forgetting while awake strips those details and so helps the common features stand out. They tie the age
difference to toddlers encoding irrelevant detail that older children and adults can inhibit, and to toddlers' sleep
being richer in slow-wave sleep. They note that sleep may help only when something was learned before it: the children
were at chance at the immediate test, and they cite Tucker & Fishbein (2008) for a nap benefit that depends on how well
the task was learned first (p. 434; not read here).

**What it means for the simulator.** Three things, none changing a size:
1. It agrees with the step's form. The step consolidates what was encoded. The child studies above (Backhaus, Wilhelm,
   Henderson, James) all measure **retention** of what was practised, and that is the step's scope. It must not be
   read as a step on transfer or generalisation to new items; the simulator's transfer statistics should not receive it.
2. It is outside the age range. The learners are about 8–14; the authors themselves attribute the reversal to toddler
   encoding and toddler sleep. It is recorded as a boundary on the step's scope, not as evidence against it at school
   age.
3. A possible condition on the step: no consolidation of a trace too weak to be retrieved before sleep (Tucker &
   Fishbein 2008, cited p. 434). A lead, not a source: if the step is built, a rule that scales it by the trace's
   strength at bedtime is a candidate rival to a flat step, to be checked against that paper before it is used.

Sample size is small (9 per group), so the size of the wake advantage is not used.

---

## 4. School-night bed and wake times by age

### 4a. Olds, Maher, Blunden & Matricciani (2010), Australia, national, ages 9–18

Olds, T., Maher, C., Blunden, S., & Matricciani, L. (2010). Normative data on the sleep habits of Australian children
and adolescents. *Sleep, 33*(10), 1381–1388. https://doi.org/10.1093/sleep/33.10.1381
(Crossref match. A second Crossref record, 10.1093/sleep/33.6.1381, has the same title, no authors and a wrong issue.
Use the 33.10 DOI.)

**Read level: FULL** (publisher PDF supplied by the maintainer, 21 Nov; journal pp. 1381–1388, all text, Tables 1–5,
Figures 1–3).

- Sample (p. 1382): **4,032 Australians aged 9–18** pooled from three surveys run 2001–2007: the 2007 Australian
  National Children's Nutrition and Physical Activity Survey (n = 2,367, random national sample of 9–16-year-olds),
  the 2005 Health of Young Victorians Survey (n = 896, ages 13–18) and South Australian school studies 2001–2004
  (n = 769, ages 10–15). Not a random national sample overall: South Australia and Victoria over-represented, summer
  and spring under-represented (pp. 1383, 1386).
- Instrument (p. 1382): MARCA computerised 24-h use-of-time recall for 2 consecutive days. **"Bedtime" is the time the
  child "turned out the light and went to sleep"**; "wake time" is when they woke, not when they got up. Sleep
  duration = bedtime to wake time plus naps; "lying awake in bed" is excluded. One night per child. Test–retest ICC
  0.87 for sleep duration. Ages are age at last birthday, single years 9–16, then 17+.
- **School-day bedtime, wake time and sleep duration by single year** (Tables 4, 5 and 2, pp. 1384, 1385, 1383;
  mean (SD), boys / girls). The "pooled" column is the n-weighted mean of the two sexes, **computed here**.

| Age | n (b/g) | Bedtime, boys / girls | Bedtime pooled | Wake, boys / girls | Wake pooled | Duration, boys / girls | Duration pooled |
|---|---|---|---|---|---|---|---|
| 9 | 64 / 61 | 20:34 (0:44) / 20:30 (0:47) | 20:32 | 6:57 (0:40) / 7:01 (0:30) | 6:59 | 10:24 (1:02) / 10:36 (0:50) | 10:30 |
| 10 | 76 / 79 | 20:46 (0:43) / 20:53 (0:55) | 20:50 | 7:04 (0:37) / 7:02 (0:35) | 7:03 | 10:28 (0:42) / 10:20 (1:02) | 10:24 |
| 11 | 80 / 103 | 21:00 (0:45) / 21:11 (1:04) | 21:06 | 7:01 (0:37) / 6:59 (0:31) | 7:00 | 10:00 (0:54) / 9:55 (1:15) | 9:57 |
| 12 | 72 / 85 | 21:17 (0:44) / 21:10 (0:47) | 21:13 | 7:04 (0:25) / 6:57 (0:33) | 7:00 | 9:47 (0:47) / 9:55 (0:55) | 9:51 |
| 13 | 117 / 122 | 21:27 (0:49) / 21:32 (0:47) | 21:30 | 7:03 (0:32) / 6:51 (0:39) | 6:57 | 9:42 (0:55) / 9:32 (0:58) | 9:37 |
| 14 | 311 / 305 | 21:51 (0:55) / 21:52 (1:00) | 21:52 | 6:59 (0:34) / 6:57 (0:38) | 6:58 | 9:24 (1:13) / 9:27 (1:08) | 9:26 |

  (The school-day n for each age is the same in Tables 2, 4 and 5.)
- Rates printed (pp. 1382–1384): school-day sleep duration falls **12 (95% CI 10–13) min per year of age**; school-day
  bedtime moves later by **17 (16–18) min per year**; non-school-day bedtimes are 34 (31–37) min later and wake times
  82 (76–88) min later. "At the ages of 9-10, children went to bed at about 20:45 on school days" (p. 1383). School-day
  wake times were "close to 07:00" at all ages (p. 1384). No bedtime difference between boys and girls (p. 1384).
- Within-cell spread (Tables 4–5): school-day bedtime SD 0:43–1:04 at ages 9–14; wake-time SD 0:25–0:40. These are
  one-night values, so they hold night-to-night as well as between-child variation (an intra-subject CV of 12.2% for
  sleep duration is cited, p. 1385–1386).
- Table 4's "all" cell for girls on non-school days reads "10:16 (1:20)", evidently 22:16; it is not used.

Population distance: Australian, not US; recall-based, one night per child; 2001–2007.
**Verdict: usable** for clock times at single years 9–14 and for the within-age spread. Its bedtime is sleep onset
("turned out the light and went to sleep"), so it runs later than a "time in bed" bedtime would.

### 4b. Snell, Adam & Duncan (2007), United States, PSID Child Development Supplement time diaries, ages 3–18

Snell, E. K., Adam, E. K., & Duncan, G. J. (2007). Sleep and the body mass index and overweight status of children
and adolescents. *Child Development, 78*(1), 309–323. https://doi.org/10.1111/j.1467-8624.2007.00999.x
(Crossref: title, Snell, 2007, 78(1) 309-323 match.)

**Read level: FULL** (JSTOR PDF supplied by the maintainer, 21 Nov; 16 pp.: a JSTOR cover sheet then journal
pp. 309–323, all text, Tables 1–4, Figures 1–4). Pages below are journal pages.

- Data (pp. 310–313): PSID Child Development Supplement, a nationally representative US sample. Wave 1 in 1997
  (children 0–12), wave 2 in 2002–2003 (8–19). The descriptive analysis pools both waves' time diaries for children
  aged 3–18 (wave-1 sample 2,281 children aged 3–12; 19-year-olds dropped, n = 3) and uses PSID probability weights.
  Per-age n is not printed.
- Instrument (p. 312): a time diary of one randomly selected weekday (Monday–Friday) and one weekend day, minute by
  minute, filled in by parents for younger children and by older children with parents' help, reviewed with the
  interviewer. "Weekday" is a diary day Monday–Friday, so it is a school-night proxy, not a school-term-only measure
  (season is not reported). The authors note respondents may have counted time in bed as sleep (p. 319).
- **Weekday bedtime by age, text (p. 315):** "fairly constant across ages 3–8"; "from **9:00 p.m. for children aged 8
  and under**, to **9:30 p.m. for 11-year-olds**, to **10:10 p.m. for 14-year-olds**, to 11:00 p.m. for
  17-year-olds." The rise "begins" at age 9.
- **Weekday wake time, text (p. 315):** "surprisingly constant … averaging between **6:45 a.m. and 7:00 a.m.** between
  ages 6 and 15".
- **Weekday sleep, text (p. 315):** 6-year-olds "just over 10 hr", **10-year-olds 9.5 h, 14-year-olds 8.5 h**,
  17-year-olds "barely 8 hr"; "a prominent fall-off … between ages 13 and 14". Weekday total sleep falls from 10.5 to
  8.1 h between ages 3 and 17 (p. 316).
- **Single-year values, fig. read-off** (Figure 2 for bed and wake times, Figure 1 for sleep, p. 315; read from a
  400 dpi rendering by locating the plotted line at each age; precision about ±5 min and ±0.05 h; the dashed wake
  line was read at the nearest dash, within 0.2 yr of the age):

| Age | Weekday bedtime | Weekday wake | Weekday sleep (h) |
|---|---|---|---|
| 8 | 21:08 | 6:55 | 9.8 |
| 9 | 21:21 | 6:52 | 9.6 |
| 10 | 21:23 | 6:53 | 9.5 |
| 11 | 21:33 | 6:53 | 9.3 |
| 12 | 21:37 | 6:50 | 9.1 |
| 13 | 21:50 | 6:51 | 9.0 |
| 14 | 22:12 | 6:45 | 8.6 |

  The read-off agrees with the printed text at every age the text names (9:30 at 11, 10:10 at 14, 9.5 h at 10,
  8.5 h at 14) to within 3 min or 0.06 h. At age 8 it reads 21:08 against the text's "9:00 p.m. for children aged 8 and
  under", which is a band statement for ages 3–8; **use the text's 21:00 for ages ≤ 8 and treat 21:08 as the
  single-year reading**.
- Spread (Table 1, p. 311): at wave 1 (ages 3–12, mean 8.12), bedtime 9:25 p.m., SD 60 min; wake 7:30 a.m., SD
  50 min; sleep 9.91 h, SD 1.07. These pool ages and weight weekday and weekend 5:2, so they overstate the within-age
  school-night spread.
- Napping (p. 319): about 14% of children aged 8–12 napped or rested on the diary day (mean 54 min). Not counted in
  sleep hours (p. 312–313).

Population: US, nationally representative, the target country; data 1997–2003. Bedtime here is the diary bedtime,
which may include time in bed before sleep (p. 319).
**Verdict: usable.** It is the US source for school-night bed and wake times at single years 8–14 that the earlier
version lacked, and it replaces the extrapolated bedtime for ages 8–10.

### 4c. Gariépy et al. (2020), HBSC, 24 European and North American countries, ages 11, 13 and 15

Gariépy, G., Danna, S., Gobiņa, I., Rasmussen, M., Gaspar de Matos, M., Tynjälä, J., Janssen, I., Kalman, M.,
Villeruša, A., Husarova, D., Brooks, F., Elgar, F. J., Klavina-Makrecka, S., Šmigelskas, K., Gaspar, T., & Schnohr, C.
(2020). How are adolescents sleeping? Adolescent sleep patterns and sociodemographic differences in 24 European and
North American countries. *Journal of Adolescent Health, 66*(6S), S81–S88.
https://doi.org/10.1016/j.jadohealth.2020.03.013 (Crossref match.)

**Read level: FULL for the article, NONE for the supplement** (the article is CC BY-NC-ND, via the University of
Jyväskylä repository). Supplementary Tables 2–3, which hold country × age values, were not read.
- n = 165,793, nationally representative cluster samples, self-report in half-hour bins. Age groups 11 (10.5–12.4),
  13 (12.5–14.4) and 15 (14.5–16.5) (p. S83). Canada is the only North American country (no US data).
- Age-standardised country means for school days (p. S83): **bedtime 21:42 (Flemish Belgium) to 23:18 (Greece); wake
  time 06:18 (Hungary) to 07:23 (Spain)**; sleep duration 7:47 to 9:07 h. Canada 8:41 h (Figure 1, p. S84).
- Age (p. S84): from age 11 to 15, school-day bedtimes move later by **52 min (Flemish Belgium) to 1:35 h (Iceland)**,
  that is about 13–24 min per year. School-day wake times vary little with age. School-day duration falls by 54 min to
  1:44 h across the four years.
- "Bedtime" here is the time the pupil reports going to bed, not sleep onset.

**Verdict: usable for slopes and ranges at ages 11–15.** It gives no clock times for ages 8–10, and no US values.

### 4d. Supporting points from the memory studies (not survey data)

- Wilhelm et al. (2008), Germany, ages 6–8: lights off at the habitual time, between 19:30 and 21:30 (p. 373);
  polysomnographic total sleep time 567 min, 9.45 h (Table 1, p. 376).
- James et al. (2020), UK, ages 8–12: actigraph total sleep time 459–500 min (Table 1, p. 3). PM sessions were held as
  close to bedtime as possible, median 19:34 and latest 21:25.
- Henderson et al. (2012), UK boarding schools, ages 7–12: "many children had a bedtime of around 19:00"
  (footnote 1, p. 31).
- Potkin & Bunney (2012), US, ages 10–14: self-reported 8–10 h, not measured (p. 3).

---

## 5. Reading the sizes against the simulator

- The pooled child estimate (g = 0.41, CI 0.18–0.65) matches the adult one, so no age adjustment is supported within
  8–14. Berres finds no age moderation, and Wilhelm's full text shows no sleep/wake × age interaction (P > 0.40,
  p. 374) with children aged 6–8 against adults.
- About half of the headline effect may be design. The time-of-day-confounded design gives 0.54. Designs that equate
  time of day give 0.34 (daytime nap) and 0.14 (deprivation with a recovery night; that design also lets a later night
  partly make up the loss). The bias-corrected overall estimate is 0.28. The term separates sleep from waking time, so
  it should be sized from the controlled designs, not from 0.54.
- Converted to retention for paired associates over a 12 h gap: Potkin (ages 10–14) 7.37 against 6.11 of 10, a ratio of
  1.21 and an absolute difference of +12.6 points. Payne (adults) +6.6 against +0.8 points. Wilhelm (~11 h; fig.
  read-off) children +1.8 against +0.2 of 20 pairs, about +8 points; adults about +6 points of 40. Most 12 h waking intervals
  show little *net* loss for well-learned pairs. The sleep side shows a small *gain*, so the term is more than "the
  forgetting clock stops at night".
- The novel-word studies (Henderson, James) show overnight *gains* of 10–36 points. These come from consolidating
  weakly encoded word forms. They should not set the size for fact or skill retention in the simulator. They are
  evidence for the boost form.

## 6. Which form the evidence supports

1. **A one-off step per night, not a per-hour rate.** Berres finds no moderation by interval length
   (β = −0.001 per hour, p = .744), TST (β = −0.003 per hour, p = .931) or SWS duration. A slower rate during sleep would
   predict a benefit that grows with sleep length; none is found. The child studies show *gains* over a night (Henderson
   +28 to +36 points; James +0.09 to +0.20) where the same span awake shows flat or falling recall. A pause in decay
   cannot produce a gain.
2. **It applies to traces formed since the last sleep.** In Henderson and James, the night after learning produces the
   gain whether learning came in the morning or the evening. The second night adds little for PM-encoded items
   (Henderson cued recall 12–24 h, +4.86 for the PM group, a waking interval). Payne finds forgetting during wake roughly
   halved after a night of sleep. So the step also stabilises the trace (slower waking forgetting afterwards), and that
   can be represented as the step raising the trace's stability.
3. **Interference protection is not separable from the above at the grain the simulator needs.** Berres argues for a
   multi-causal account (consolidation plus reduced retroactive interference; abstract, p. 3, and pp. 11–15). The
   retrieval-procedure pattern (free > cued > recognition, for words) is what interference theories predict (p. 60). For
   the simulator, protection is "no waking decay during the sleep window", which is cheap to include alongside the step.
   Wilhelm's object locations in children show exactly this shape: about no change over ~11 h containing a night,
   a clear loss over ~11 h awake (Figure 1B, p. 374; unit unresolved, shape only). Word pairs in the same children show
   a small gain over sleep (+1.8 of 20) against none awake (+0.2), so the step and the protection both appear.
   Wilhelm also finds no correlation between any sleep parameter and retention (r < 0.32, p. 375), in line with
   Berres's null for TST and SWS.
4. **How long before sleep the learning happened.** The evidence says *sleep still helps after a day awake*. Backhaus
   2008 (abstract, p. 76; design pp. 76–77): in 27 children aged 9–12, retention rose only across an interval
   containing sleep, whether the sleep came straight after evening learning or after a day awake following morning
   learning, with each interval about one habitual night long. Its results pages (78–80) were not in the copy
   supplied, so **whether immediate sleep beat delayed sleep, and by how much, is not known from it**. In Henderson, the AM group gained +27.88
   points over its first night after 12 h awake. Elapsed hours did not correlate with the gains (r between −.07 and .15).
   But *what was lost while awake before sleep is not recovered*: James's object locations ("no further benefits … for
   sleep to recover information lost from morning"), Payne at 24 h (+0.7 against −6.5 points), and James and Henderson
   at the long follow-up, which favoured PM learning. So no explicit "hours before sleep" factor is supported. The
   timing effect falls out of applying the step to what survives to sleep onset, with normal waking decay before it.
   Gais 2006 ("within a few hours") would sharpen this and has not been read, so the absence of an hours-before-sleep
   factor stays unverified against it.

## Recommended form and sizes, with bands

**Form.** In every gap that crosses a night:
(a) waking decay runs from the learning time to bedtime and from wake time to the test;
(b) no decay from bedtime to wake time;
(c) at the first sleep after a trace was formed or last practised, a one-off consolidation step applies to its
retrievability or stability at that moment, and lifts the stability that governs its later waking decay.
There is no explicit dependence on the hours between learning and sleep. (Backhaus's abstract supports a step after
delayed sleep in 9–12-year-olds, but its immediate-against-delayed sizes were not in the copy supplied, and Gais 2006
is unread; this choice is unverified against both.) The day-level forgetting fit must be
re-split, not added to: the waking rate rises and the night step is set so that any 24 h gap with one night still
reproduces the fitted day curve. The term is then identified only by gaps shorter than a day, which is the purpose
of row 401.

**Size target** (what the split should reproduce over a matched ~12 h interval of sleep against wake, for intentionally
learned facts or pairs):
- Standardised difference: **central g = 0.30, band 0.15–0.55.** The central value lies between the bias-corrected
  overall estimate (0.28) and the time-of-day-controlled designs (0.14–0.34). The upper edge is the child estimate
  (0.41, CI to 0.65) less the design inflation. Do not use 0.54: that design confounds time of day. A planted check
  should use the band, not a point.
- In retention terms for paired associates at moderate encoding (50–80% at training): **sleep minus wake about +7
  percentage points after 11–12 h, band +2 to +13** (was +6 before 21 Nov). Points: Payne +5.8 (adults); Wilhelm about
  +6 (adults) and about +8 (children 6–8), fig. read-off; Potkin +12.6 (children 10–14). The central value is the
  median of those four, rounded once. A retained-items ratio of **1.10, band 1.03–1.21** (unchanged: Wilhelm prints no
  criterion level, so it gives no ratio).
- Stabilisation: waking forgetting after a night of sleep is **about half** that of waking forgetting straight after
  learning (Payne, adults, unrelated pairs). Band ×0.4 to ×1.0 (1.0 = no stabilisation, since Payne's related pairs
  showed no significant difference). Primary-sourced but adult-only: keep the band wide until Backhaus pp. 78–80 or
  Gais is read (Wilhelm has one retrieval only, so it does not bear on this).
- No age gradient within 8–14 (Berres's age test p = .60; Wilhelm's sleep/wake × age interaction P > 0.40, children
  6–8 against adults).
- Mark every setting **"primary-sourced, adult-dominated pool; child cell k = 44"**. The child studies (Potkin, Wilhelm,
  Henderson, James) agree on direction and run larger, but each has n ≤ 53 and uses evening-learning designs.

**Sleep window, school nights, ages 8–14 (US grades 3–8).** Revised 21 Nov: Snell et al. (2007) gives US weekday
times by single year of age (section 4b), so **the bedtime for ages 8–10 is no longer extrapolated**. Olds et al.
(2010) gives Australian school-day times by single year 9–14 (section 4a) for the band.
- Wake time is **flat across ages: 06:50, band 06:15–07:15** (was 06:45). Snell: 06:45–07:00 between ages 6 and 15
  (text, p. 315), 06:45–06:55 at ages 8–14 (Figure 2, fig. read-off). Olds: 06:57–07:03 pooled at ages 9–14
  (Table 5). Band edges from Gariépy's country means, 06:18–07:23.
- Bedtime, central (US, Snell; text values where printed, otherwise Figure 2 read-off rounded once to 5 min):

| Age | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| Bedtime | 21:00 (text, "8 and under") | 21:20 | 21:25 | 21:30 (text) | 21:35 | 21:50 | 22:10 (text) |

  This replaces "21:00 at 8 rising 15 min per year to 22:30 at 14". The rise is slow to age 12 and steeper after
  (Snell: 9:30 at 11 to 10:10 at 14, p. 315); a straight line from 21:00 at 8 to 22:10 at 14 (about 12 min per year)
  stays within 12 min of every value in the table (largest gap at 12) and is an acceptable simplification. **Band:
  50 min earlier to 45 min later.** The lower edge is Olds at age 9 (20:32 pooled, sleep onset, Australia; 48 min
  before the central 21:20); Olds is 35 min before the central value at 10 and 18–24 min before it at 11–14. The upper edge is kept from the earlier
  version on Gariépy's later country means (to 23:18 at ages 10.5–16.5) and is not tied to a single-year value.
  Wilhelm's German 6–8-year-olds had lights off between 19:30 and 21:30 (p. 373), inside or below the band at age 8.
- Bedtime-to-wake span (the sleep window): Snell weekday sleep **9.8 h at 8, 9.5 h at 10, 8.6 h at 14** (Figure 1
  read-off; text 9.5 h at 10 and 8.5 h at 14, p. 315), consistent with its bed and wake times. Olds is longer, 10.5 h
  at 9 to 9.4 h at 14 (Table 2, pooled), because its bedtimes are earlier. Measured sleep is shorter: James's
  actigraphy, 7.6–8.3 h at 8–12; Wilhelm's polysomnography, 9.45 h at 6–8. For the window, bedtime-to-wake is the right
  span, because the step is per night and not per hour (section 6.1).
- Per-learner spread: **replace the ±30 min jitter with SD 45 min for bedtime and SD 30 min for wake time**, the
  lower ends of Olds's within age-and-sex school-day SDs (bedtime 0:43–1:04, wake 0:25–0:40; Tables 4–5). Those SDs
  are one-night values and include night-to-night variation; how they split between a learner's habitual offset and
  night-to-night jitter is not established by any source read. Snell's Table 1 SDs (60 and 50 min) pool ages 3–12 and
  weekend days and are too wide for this use.
- Mark the sleep-window settings **"primary-sourced: US weekday diaries 1997–2003 (Snell), Australian recall
  2001–2007 (Olds)"**. Both are about two decades old.

## Articles not read (request from the library)

1. Gais, S., Lucas, B., & Born, J. (2006). Sleep after learning aids memory recall. *Learning & Memory, 13*(3),
   259–262. https://doi.org/10.1101/lm.132106. *Needed for: the size of the sleep-soon-after-learning advantage, with
   time of day and interference controlled, in school-age vocabulary learners.* Still unavailable on 21 Nov; the
   "no hours-before-sleep factor" setting stays unverified against it.
2. Backhaus et al. (2008), journal **pp. 78–80** only (the results, any table or figure of recall, and the
   discussion). The copy supplied on 21 Nov stops at p. 77. https://doi.org/10.1016/j.nlm.2007.08.010. *Needed for:
   the immediate-against-delayed sleep sizes in ages 9–12, and the second-retrieval values that would size the
   stabilisation band in children.*
3. Berres & Erdfelder (2021) supplementary materials (OSF, linked from the article): Tables S8, S9, S12, S22 and S42,
   and the coded data set, to see which child samples make up k = 44 and whether any use school material.
4. Henderson et al. (2012), the published version, for Tables 1–3 and Figures 3–4 (ages, inter-session hours and
   absolute recall levels), which the author manuscript omits.
5. Gariépy et al. (2020), Supplementary Tables 2–3 (bed and wake times by age group for Canada).
