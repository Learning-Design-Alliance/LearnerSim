# Source checks: wiki-sourced settings read against the primary paper

CLAUDE.md requires every number taken from learning-wiki to be checked against the paper the
wiki cites before it sets a constant, a plant, a band or a known-answer size. This file records
those checks: the setting, the number the code used, what the paper prints and where, and what
follows. The maintainer supplied the four papers on 16 Nov 2026. The PDFs are not committed (copyright);
the citations below are enough to find them.

Page numbers are journal pages. Ratios and the d below were computed from the printed values,
not from rounded intermediates.

## Row 56 potentiation constant (×1.331), `diag/vbc_55_57.py` `KHB`, `RKK`, `POT`

**Verdict: the two inputs match the papers exactly; the constant is verified as computed.** One
input comes from a design that did not equalise time, so the constant leans high, and the
fix-queue should prefer the equal-time estimate below.

| Input | Code | Paper | Where |
|---|---|---|---|
| Kornell, Hays & Bjork 2009, *JEP:LMC* 35(4), doi:10.1037/a0015729, Exp 1 (fictional trivia) | .41 vs .31 | test M .41 (SD .21) vs read-only M .31 (SD .17), t(24) = 2.97, d = 0.58 | p. 991, Fig. 2 |
| Richland, Kornell & Kao 2009, *JEP:Applied* 15(3), doi:10.1037/a0016496, Exp 1 | .75 vs .56 | pretest M 75% (SE 3.2) vs extended study M 56% (SE 2.7), t(61) = 4.26, d = 1.1 | p. 246, Fig. 1 |

What the wiki page left out:

- **Kornell et al. Exp 1 did not equate total time.** Test trials lasted 13 s and read-only
  trials 5 s, with the answer shown for 5 s in both. When total trial time was equal, the ratio
  (test ÷ read-only, initially unretrieved items) was:
  - ×1.00 in Exp 2 (trivia, .32 vs .32; p. 992);
  - ×1.22 in Exp 4 (weak associates, .67 vs .55; p. 994);
  - ×1.34 in Exp 5 (38 h delay, .47 vs .35; p. 995);
  - ×1.15 in Exp 6 (between participants, .69 vs .60; p. 995).

  Exp 3, which was not time-equated, gave ×1.42.
- **Richland et al. ran five experiments, all against extended study for equal time.** This is
  the design B7 uses. Ratios:
  - Exp 1: ×1.34 (p. 246).
  - Exp 2, key sentences italicised: ×1.31 (71% vs 54%; p. 247).
  - Exp 3, keywords bolded: ×1.28 (82% vs 64%; p. 248).
  - Exp 4, one-week delay: ×1.22 (55% vs 45%; p. 249).
  - Exp 5: ×1.43 (90% vs 63%; p. 251).

  Their mean is **×1.317**.

Fix-queue proposal (not applied): set the row 56 constant from Richland et al.'s five
equal-time experiments, ×1.317. Carry ×1.00–1.43, the full equal-time range across both papers,
as its uncertainty. That replaces a mean of one time-equated and one time-unequal experiment.
The change from ×1.331 is small, so row 56's earlier verdict (B8 moves away) is not expected
to reverse. It should be re-read once the constant changes.

## B2 published size (.80), `diag/known_answers.py` `PUBLISHED["B2"]`

**Verdict: the paper gives d ≈ 0.62, not 0.80.** The .80 was a conversion that assumed a
percentage SD near .3. The paper prints the SEs, so the SD can be recovered.

- **Rohrer & Taylor 2007**, *Instructional Science* 35, 481–498, doi:10.1007/s11251-007-9015-8,
  Exp 1, p. 489, Fig. 2:
  - Spacers' test accuracy one week later was 74% (SE 8%).
  - Massers' was 49% (SE 10%), and Light Massers' 46% (SE 7%).
  - F(2, 57) = 3.59, p < .05, ηp² = .11, so 60 were analysed (66 completed; 6 excluded by the
    practice criterion).
  - Group sizes are not printed. With three groups of 20, SD = SE·√20 gives pooled SD .405 and
    **d = 0.62** (0.59–0.65 for group sizes 18–22). Its SE is about .32.
  - Spacers vs Massers was reliable by Holm–Sidak (p < .05). Massers vs Light Massers was not
    (p = .8), which is B3's published null.
- **Cepeda et al. 2008**, *Psychological Science* 19(11), doi:10.1111/j.1467-9280.2008.02209.x,
  Results (author manuscript p. 5, Fig. 3):
  - d 1.1 is the optimal gap against a zero-day gap for final recall, pooled across retention
    intervals. It comes from an internet sample of adults (mean age 34) learning obscure facts,
    not mathematics.
  - By retention interval (7, 35, 70 and 350 days), the recall gains were 10%, 59%, 111% and
    77%, with d 1.3, 0.6, 1.7 and 0.9.
  - It supports B2's sign. It is a different task and population, so it is not a size for B2.

Fix-queue proposal (not applied):

- **B2's published size and spread.** Change the size from .80 to 0.62 and its spread from .30
  to .32 (the SE of the recovered d). Keep the widening of .25 for the population difference,
  and drop the "unverified" doubling that Amendment 3a added. Make this change as a new rival
  screen amendment, written before its results are read, or carry it to the next run.
- **The B2 band.** The band (0.4, 1.5) in `known_answers.py` already contains 0.62. Its upper
  end came from Cepeda et al.'s pooled d 1.1 and Rohrer & Taylor's Exp 2, both other designs,
  so it should be reviewed.

Rohrer & Taylor's Exp 2 (interleaving) is also on p. 492: mixed practice scored 63% (SE 12%)
and blocked practice 20% (SE 9%) on the test one week later, t(14) = 2.64, d = 1.34, with
16 analysed of 18.

## B5 published size (1.21), `diag/known_answers.py` `PUBLISHED["B5"]`

**Verdict: verified.** Taylor & Rohrer 2010, *Applied Cognitive Psychology* 24, 837–848,
doi:10.1002/acp.1598:
- **Sample:** 24 children aged 10–11 (M 10.5), 12 per group, described as **fourth grade** students at an
  elementary school in St. Petersburg, Florida (p. 840).
- **Design:** random assignment to interleaved or blocked practice of four prism formulas. The test came
  **one day** later, on novel problems.
- **Test 1:** interleaved 77% vs blocked 38%, t(22) = 2.96, p < .01, **Cohen's d = 1.21** (p. 842, Fig. 2A).
- **Practice:** interleaving lowered practice accuracy: 68% vs 99%, d = 2.02; and 79% vs 98%, d = 1.20.
- **SE of d:** about .44 with 12 per group. The code's spread of .45 holds.

The code's size and basis ("fourth graders") match the article. Two qualifications:
- The test came one day after practice. The contrast in `known_answers.py` reads `immediate` on a design whose
  test is a day after the last session, which matches.
- Kelli Taylor's 2008 dissertation (USF, digitalcommons.usf.edu/etd/529) reports the same data and the same
  practice and test percentages, but differs from the article in three respects:
  - it calls the children **fifth** graders at a private school (pp. 15, 36);
  - it analyses Test 1 by ANCOVA, F(1, 21) = 7.43, d = 1.11 (pp. 22–23);
  - the article is the published, peer-reviewed record, so the code follows it.

  No fix is needed. An earlier version of this file, which had read only the dissertation, proposed changing
  the basis to fifth graders; that proposal is withdrawn (fix-queue row 84).

## B1 published size (.50), `PUBLISHED["B1"]`

**Verdict: verified.** Rowland 2014, *Psychological Bulletin* 140(6), doi:10.1037/a0037559. Page numbers below
are the online-first PDF's.
- **Pooled:** random-effects g = 0.50, 95% CI [0.42, 0.58], Z = 12.38, testing vs restudy (p. 12). The CI implies
  an SE of about .04.
- **Heterogeneity:** tau² = 0.21 (tau about .46) and Q = 1,009.42, so the effect of the next study varies far
  more than the mean's CI suggests (p. 12).
- **By retention interval:**
  - ≥ 1 day: g = 0.69 [0.56, 0.81], k = 56 (Table 1, p. 13).
  - < 1 day: g = 0.41 [0.31, 0.51], k = 103 (Table 1, p. 13).
- **By sample source:**
  - College: g = 0.49 [0.40, 0.58], k = 136.
  - Other samples: g = 0.59 [0.40, 0.77], k = 23.

The code's .50 and its CI match. B1 reads its contrast at 7 days, so the paper's ≥ 1 day estimate (.69) is the
closer published value. The code chose .50 and named .69 in its basis, a judgement worth stating as such. Its
spread of .15, a judgement, sits between the mean's SE (.04) and tau (.46).

Fix-queue note (row 85, not applied): record that .69 is the delay-matched estimate. If B1 is re-sized, use
.69 with spread about .06 (its CI), and keep the widening for adults vs children.

## B4 published size (.034), `PUBLISHED["B4"]`

**Verdict: verified.** Latimier, Peyre & Ramus 2021, *Educational Psychology Review* 33, 959–987,
doi:10.1007/s10648-020-09572-8.
- **Expanding vs uniform:** g = 0.034, SE 0.06, 95% CI [−0.10, 0.17], p = .59. This pools 54 effect sizes from
  16 studies, with I² = 0% and no sign of publication bias (Egger p = .66).
- **Where:** Table 3, p. 974; text, p. 976.
- **Context:** the same paper gives spaced vs massed retrieval practice as g = 1.01 [0.68, 1.34], or 0.74 after
  trim-and-fill.

The code's .034 matches. Its spread of .10 ("judgement from the interval") is wider than the paper's SE of .06.
The CI half-width is .135 because of the adjusted degrees of freedom (13.7), so .06–.07 is the printed
uncertainty. Since B4 is read as a null, the wider spread only makes the check more lenient.

## B9 published size (−.39), `PUBLISHED["B9"]`

**Verdict: verified.** Brunmair & Richter 2019, *Psychological Bulletin* 145(11), 1029–1052,
doi:10.1037/bul0000209.
- **Words:** g = −0.39, 95% CI [−0.64, −0.14], p = .005, k = 13 (Table 2, p. 1043; text, p. 1041).
- **Meaning of "words":** names belonging to conceptual categories, pronunciation rules, or translations
  (p. 1035). It is category learning with words, not memorising word lists.
- **Overall:** g = .42 [.34, .50] across 238 effect sizes. Mathematical tasks: .34 [.11, .57], k = 45.

The CI gives an SE of about .13, so the code's spread of .15 holds. The task matches what row 57 found. The
meta-analysis compares category-blocked with category-interleaved lists, and the fact engine has no categories,
so B9 stays NOT EXPRESSIBLE until it does.

## Still to check

Every known-answer size in `PUBLISHED` has now been read against its primary source:
- B1, B2, B4, B5 and B9 here;
- B3, from Rohrer & Taylor 2007 under B2.

Row 56's constant is also checked.

## G9 F2 constants (row 59), `diag/g9_memory.py` `F2`

**Verdict: the five constants match the paper exactly.** Source: Pavlik & Anderson 2005, *Cognitive Science* 29(4),
559-586, doi:10.1207/s15516709cog0000_14 (PDF supplied by the maintainer, 16 Nov).
- **Table 1, p. 572, "Experiment" column:** decay intercept a 0.177, decay scale c 0.217, threshold tau -0.704,
  noise s 0.255, interference scalar h 0.025. These are the values the code uses.
- **Equation 4, p. 570:** d_i = c e^(m_(i-1)) + a.
- **Interference scalar h, p. 569:** h scales the time between sessions to psychological time. The scale is 1 within
  an experiment and 0.025 between experiments.

`g9_memory.py` applies h to the whole calendar gap (`G9_H * 86400 * cal`), which follows the paper's rule. The F2
prediction of about 80% forgetting of a massed session within a week therefore rests on two things:
- the paper's constants, which are verified;
- the code's own judgement of seconds per event (`G9_EV_S` 15), which is not from the paper.

The paper fitted adults learning Japanese-English vocabulary, not children learning maths. Other data sets in the
same table refit a and c over wide ranges: a .058-.300 and c .143-.495. So F2's forgetting rate is
population-specific, and it should carry that range as its uncertainty if it is weighed.

## Interleaving with spacing held equal (a proposed known answer), Kang & Pashler 2012

Source: Kang & Pashler 2012, *Applied Cognitive Psychology* 26, 97-103, doi:10.1002/acp.1801 (PDF supplied by the maintainer,
16 Nov). Undergraduates learned three artists' painting styles and were tested on new paintings after a 20-minute
filler, with no feedback (three-alternative forced choice).

**Experiment 1** (pp. 99-100, Fig. 3). N 88 across four conditions.
- Proportion correct: massed .60, interleaved .68, temporal spaced (blocked by artist, with the interleaved
  condition's spacing restored by filler) .61, simultaneous massed .60.
- F(3, 84) = 3.067, MSE .036, partial eta squared .099.
- Interleaved beat each of the other three conditions: ts > 2.48, ds > 0.78.
- The other three did not differ (ts < 1).
- So, interleaved against blocked-but-equally-spaced: d > .78. Spacing alone against massed: about 0
  ((.61 - .60) / sqrt(.036) = .05).

**Experiment 2** (pp. 100-101, Fig. 4). N 90, 30 per group. Massed .58, interleaved .65, simultaneous different .68.
Interleaved against massed: t(58) = 2.15, d = 0.56.

This separates the two discrimination rivals (data-expert note, 16 Nov).
- `discrimination/spacing-only` predicts interleaved = temporal spaced.
- `discrimination/none` predicts no interleaving benefit at all.
- The paper shows interleaved > temporal spaced = massed, which is a pattern that favours discrimination over
  spacing.

**The printed statistics disagree (row 229's scope check, 20 Nov; re-computed by the main thread).** With Fig. 3's
means and about 22 per group, the between-group mean square is .0328. Divided by the printed MSE .036 that gives
F = 0.91, not the printed 3.067. The MSE the printed F implies is .0107 (SD .103). At that MSE, interleaved against
temporal spaced is d .68 (t 2.24) and temporal spaced against massed is d .10; at the printed MSE they are d .37 and
.05. Rounding of the two-decimal means can bring the first to the printed ts > 2.48, so "d > .78" holds only within
rounding. If B10 is built, the coherent reading is about .7 for the main contrast and about .10 for the null, not .78
and .05 (a proposal, not a decision).

Proposed known answer (row 163): an interleaved arm against a blocked arm with matched gaps, in a confusable
category-learning task. Its published size is d .78 (a lower bound: the paper reports "ds > 0.78"). Its spread is
about .31 (the SE of d at 22 per group). It needs a wide widening, because these are adults on perceptual categories,
not children on maths.


## Reading from screens versus paper (16 Nov): sizes for the reading-media rivals (Wolf interview; rival audit)

These are not yet settings. They are the sizes the reading-media rivals would be checked against. The two PDFs were
supplied by the maintainer on 16 Nov.

**Delgado, Vargas, Ackerman & Salmerón 2018**, *Educational Research Review* 25, 23-38,
doi:10.1016/j.edurev.2018.09.003. Read in the authors' preprint; page numbers are the preprint's.
- **Scope:** 54 studies from 2000 to 2017 (38 between-participants, 16 within-participants), 171,055 participants.
- **Pooled effect, paper over digital:** g = -0.21 [-0.28, -0.14], k = 56 (p. 15). The within-participants dc is
  also -0.21.
- **Significant moderators** (pp. 16-17, Table 1):
  - Time frame: time-constrained reading g -0.26 against self-paced g -0.09 (QB 4.12, p .04).
  - Genre: informational -0.27, mixed -0.30, narrative +0.01.
  - Publication year: the paper advantage grows by .01 a year (QR 4.95).
- **Not significant:** educational level, text length, device, scrolling and type of comprehension. Scrolling: -0.25
  with scrolling against -0.13 without. Computers: -0.23; hand-held devices: -0.12.
- **Undertested:** a prompt to read in depth was too rare to test (k = 5).

**Clinton 2019**, *Journal of Research in Reading* 42(2), 288-325, doi:10.1111/1467-9817.12269. Randomised
experiments only, 2008-2018.
- **Reading performance, screens against paper:** g = -.25, k = 33, n 2,799, SE .06, 95% CI [-.37, -.12]
  (abstract; Results; Table 2).
- **By genre:** expository g -.32 [-.48, -.16], k 22; narrative g -.04 (p .64).
- **By question type:** literal -.33; inferential -.26.
- **Reading time:** no reliable difference, g .08, SE .20.
- **Calibration** (judgement of one's own performance): better on paper, g .20, k 11.

Together these give three readings:
- A small, replicated cost of screens on expository comprehension. It is larger under time pressure. It is absent for
  narrative text.
- Reading time does not differ, so the cost does not come from readers spending less time on screens.
- Calibration is worse on screens, which points to a metacognitive route (a shallower processing setting judged by
  the reader).

Neither meta-analysis tests notifications or interruptions directly.

## Interruptions during reading (row 167): Foroughi, Werner, Barragán & Boehm-Davis 2015

Source: *Journal of Experimental Psychology: General* 144(3), 704-709, doi:10.1037/xge0000074. Read 16 Nov from the
copy at interruptions.net that the maintainer pointed to; it was not committed.

**Participants and design.** 24 undergraduates per experiment, with every condition run on every participant. Each
interruption was a short maths task that hid the passage between paragraphs. There was no time limit for reading.

**Experiment 1** (p. 706). Questions that need information connected across the passage. Correct out of 16, summed
over two passages:
- interrupted: M 9.04 (SD 2.03);
- not interrupted: 95% CI [9.96, 11.64];
- t(23) = 11.63, d = 2.37.

**Experiment 2** (p. 706). The interruption hurt comprehension: 4.38 against 5.42, d = 1.90. It did not hurt
recognition (6.46 against about 6.5, p > .249).

**Experiment 3** (p. 707). Comprehension questions: interrupted M 4.54 (SD 1.47) against not interrupted M 5.63
(SD 1.61), t(23) = 7.42, d = 1.51. A 15-second time-out before the interruption, which let readers finish the
paragraph they were on, removed the cost: 5.58 (SD 1.38).

**Reading.** The cost falls on comprehension that needs information held across the text, not on recognition. A
pause before the interruption prevents it. That points to the trace held while connecting ideas, which is a
resumption cost on transient working memory.

**For the simulator.**
- The ds are within-participant (paired). They are not comparable to a between-groups g.
- To compute a between-groups d from the printed means and SDs: Experiment 3 gives (5.63 - 4.54) / sqrt((1.47^2 +
  1.61^2) / 2) = .71.
- These are adults reading prose. A known answer from this paper needs that d and a wide widening.
- The paper supplies a sign and a moderator for row 167: comprehension, not recognition; and the time-out removes
  the cost.


## Row 193 (17 Nov): gaming and hint abuse against goals, for `goals/no-harvest-link` and G4_wa

Both papers supplied by the maintainer on 17 Nov; not committed. The question: is there a published relation between a
work-avoidance (or performance-avoidance) goal and hint abuse or gaming that could replace G4_wa's construct proxy
(Fritz et al. 2023, self-reported dishonesty), and at what size?

**Answer: no.** Neither paper measures a work-avoidance or performance-avoidance goal. Baker et al. measure performance
goals (null) and single-item self-drive and effort items (small, in the direction a work-avoidance link predicts).
Muldner et al. measure no motivation at all; they show gaming is a highly stable property of the learner.

**Baker, Walonoski, Heffernan, Roll, Corbett & Koedinger 2008**, *Journal of Interactive Learning Research* 19(2),
185-224 (no DOI). Three questionnaire studies, each correlating self-report items with a detector's per-student gaming
frequency (gaming = fast repeated hint requests to the bottom-out hint, and systematic guessing). Mathematics tutors.
- **Samples:**
  - Cognitive Tutor Study 1: n 102, ages about 12-14, Pittsburgh suburbs, a scatterplot lesson (p. 200). Detector:
    machine-learned latent response model.
  - Cognitive Tutor Study 2: n 108 completed (analysed df 93-95), ages about 12-14, scatterplot or percents lessons,
    80 minutes (pp. 202-204).
  - ASSISTments: n 323, two urban Worcester schools, a year of biweekly use; age not printed (the teacher survey that
    goes with it is of 7th and 8th grade teachers, p. 196). Detector: hand-written rules for hint abuse and
    guess-and-check (pp. 205-206).
- **Performance goals (H1), pp. 207-208:** CT Study 1's two forced-choice items, r = -.03 (F(1,100) = 0.09) and
  r = -.06 (F(1,100) = 0.41); ASSISTments, "my goal was to get through as many items as possible", r = .10
  (F(1,323) = 2.97, p .09), and four other items not significant (values not printed for H1; three appear under
  H10). The authors conclude students do not game because of performance goals.
- **Self-drive (H10), the items closest to work avoidance, p. 214:**
  - CT Study 2: "I try to finish whatever I begin" r = -.26 (F(1,94) = 6.25); "I study by myself without anyone
    forcing me to study" r = -.18 (p .08).
  - ASSISTments: "I took my work ... very seriously and worked hard all the time" r = -.03; "I do my homework in math
    class" r = -.10 (p .07); "my goal ... was to learn new things" r = .03; "I care a great deal about how well I do in
    math" r = -.08.
  - "I work hard at math" is printed r = -.13 on p. 210 and r = .13 on p. 214, with the same F(1,323) = 5.7. The text
    reads it both times as gamers reporting less effort, so the sign on p. 214 is taken to be a misprint.
- **Passive-aggressiveness (H11), p. 215, CT Study 2:** "At times I tend to work slowly or do a bad job on tasks I
  don't want to do" r = .12 (F(1,94) = 1.25, n.s.). This is the item nearest the simulator's construct (avoiding work one
  does not want to do), and it is small and not significant.
- **Other links the simulator models elsewhere:** frustration ("many of the items frustrating because they were too
  hard") r = .228 (F(1,322) = 17.06), p. 215; "I am good at math" r = -.26, "I like math class" r = -.21, p. 210;
  anxiety items r -.02 to -.04, pp. 215-216.

**Muldner, Burleson, Van de Sande & VanLehn 2011**, *User Modeling and User-Adapted Interaction* 21, 99-135,
doi:10.1007/s11257-010-9086-0. Page numbers below are the journal's (the online-first PDF has 37 pages; journal page =
PDF page + 98).
- **Data:** Andes physics tutor logs, 286 college students, 318 problems, homework at home (pp. 106-108); and Algebra
  Cognitive Tutor logs, 53 high-school students, 775 problems, classrooms (p. 115). The detector flags skipped hints,
  copying, and guessing by response latency.
- **No goal or motivation measure.** The paper asks whether the student or the problem predicts gaming.
- **Student is the stronger predictor:**
  - Andes: regression R2 .608, standardised coefficient student .658 against problem .325; entered alone, student
    explains 49.6% of the variance and problem 18.6% (p. 110).
  - Split-half reliability of a student's gaming rate across randomly split problems: r = .963 (Andes, p. 111), r =
    .973 (Cognitive Tutor, p. 115). For problems split across students: r = .89 (Andes) and .55 (Cognitive Tutor).
  - Cognitive Tutor: R2 .420, student .52 against problem .35; entered alone, 30% against 15% (p. 115).
- The authors note that high-school students gamed less and less predictably than college students at home (p. 129).

**For the row.**
- **G4_wa has no construct-matched band in either paper.** The construct the simulator statistic reads (a latent work-avoidance
  goal against a logged answer-harvesting rate at 8.5-10.5) is still unmeasured.
- **Baker improves the outcome side and the age, not the predictor.** The outcome is detected gaming in a maths tutor
  (a logged behaviour, as in the simulator statistic, though all gaming forms together rather than harvesting alone). The ages
  (12-14) are nearer than Fritz's. The predictor is single self-report items of effort and self-drive, not a goal
  scale.
- **A construct-adjacent size, if one is wanted** (proposed, row 193): reverse-code the six effort, self-drive and
  avoidance items so that positive means less effort with more gaming. The CT Study 2 items are .26, .18 and .12
  (mean .19); the ASSISTments items are .03, .13 and .10 (mean .09). The mean of the two study means is r .14.
  - Spread .07: the difference between the two study means. The SE of r is about .10 at n 96 and .055 at n 323.
  - Widening .10: single items, a predictor that is not a goal, and all gaming forms rather than harvest. The latent
    predictor in the simulator reads higher than an attenuated observed one, so the widening is mostly upward.
  - Scored as a normal with centre .14 and SD .12, the base (.141 at 16 seeds) sits at z 0 and the rival (.027) at
    z -.93. That is a likelihood ratio of about .65 against the rival, a weak lean, not a decision.
- **Performance-approach: Baker's null bears on the base.** The base carries HARV_PAP .6, which makes performance-
  approach goals raise harvesting. Baker finds performance goals unrelated to gaming at 12-14 (r -.06 to .10). On this
  link Baker supports the rival, not the base. The simulator has no G4_pap readout (row 204).
- **Muldner supports a learner-level disposition** (HARV_DISP_SD, GAME_DISP_SD). It says nothing about whether goals
  drive it. The split-half reliability is a candidate target for the dispositions, not for this rival (row 204).
- **Rival state: unchanged.** `goals/no-harvest-link` stays OPEN: NEEDS A TARGET (construct-matched band). The
  data-expert request in row 193 (b) stands: a tutor log with a goal-orientation survey that includes work avoidance,
  ages 8-14.

## Row 194 (17 Nov): problem solving or exploration before instruction, on transfer, ages near 8-11

Both papers supplied by the maintainer on 17 Nov; not committed. The question: is there a published far-transfer ratio or
contrast after invention against telling, at ages near 8-11, that could replace TG_ratio's grade-8 band (Schwartz et
al. 2011)?

**Answer: no.** At these ages the reviewed studies used problem solving without contrasting cases and without
instruction built on student solutions. Their far transfer was either not reported as a number or showed no
difference.

**DeCaro & Rittle-Johnson 2012**, *Journal of Experimental Child Psychology* 113(4), 552-568,
doi:10.1016/j.jecp.2012.06.009.
- **Sample:** 159 children in grades 2-4 (77, 56 and 26), mean age 8.5 (range 7.3-10.8), one suburban US school,
  pretest below 80% (p. 556).
- **Design:** solve-then-instruct against instruct-then-solve on mathematical equivalence (3 + 5 = 4 + _), crossed
  with self-explanation against extra practice. One-to-one tutoring; an immediate posttest and a retention test about
  2 weeks later (pp. 556-557).
- **Far transfer** (seven items at the retention test): accuracy was "quite low" and did not differ across
  conditions. No numbers are printed (p. 558).
- **Conceptual knowledge:** solve-instruct 67% (SE 2) against instruct-solve 60% (SE 2), covariate-adjusted means
  pooled over the two tests, F(1,152) = 5.07, ηp2 .03 (p. 560). At retention alone F(1,152) = 3.97 (p. 561). As d:
  - .37 from F (2√(F/df));
  - .39 from the adjusted means and SEs at about 80 a group;
  - .20 from the raw Table 2 retention means (66.97 against 62.53, SDs about 22-24; p. 560).
- **Procedural knowledge (the routine items):** no effect of order (Fs < 1). Raw d -.13 at the posttest and +.02 at
  retention (Table 2, p. 560).
- Self-explanation added nothing beyond extra practice.

**Loibl, Roll & Rummel 2017**, *Educational Psychology Review* 29(4), 693-715, doi:10.1007/s10648-016-9379-x. A
narrative review of 20 papers, not a meta-analysis ("not aiming to perform a statistical meta-analysis due to the
rather small number of studies", p. 701). Read in the online-first PDF; journal page = PDF page + 692.
- **Table 1 (pp. 696-700).** The studies at ages near 8-11 are:
  - DeCaro & Rittle-Johnson 2012 (grades 2-4): conceptual PS-I > I-PS, ηp2 .03; procedural equal.
  - Fyfe, DeCaro & Rittle-Johnson 2014 (122, grades 2-3): procedural PS-I < I-PS, ηp2 .04; conceptual equal overall,
    one subscale lower, ηp2 .04.
  - Loehr et al. 2014 (two studies, 41 and 47 second graders): Study 1, conceptual PS-I < I-PS, ηp2 .02; Study 2,
    procedural PS-I > I-PS, conceptual equal.
  - Matlen & Klahr 2013 (57 third graders, control of variables): procedural and **transfer PS-I = I-PS**.

  All four are in the class with neither contrasting cases nor instruction that builds on student solutions.
- **Table 3 (p. 701) and text (p. 703).** That class shows "no clear trend". The positive transfer results come from
  designs with contrasting cases or with instruction that builds on student solutions, and every one of those studies
  is in grade 7 or above.
- **Table 1 row 19 (p. 700)** gives Schwartz et al. 2011 (128 and 120 eighth graders) a transfer d of .53-.66. The
  graders of TG_ratio recorded d .27-.33 from the paper itself (targets.yaml TG_ratio, size clause). The two
  readings disagree, which is worth settling from Schwartz et al.'s own tables before TG_ratio is re-banded.

**For the row.**
- **There is no on-age far-transfer ratio or contrast for invention with contrasting cases.** TG_ratio's grade-8 band
  stays the only band, with its off-age widening.
- **On-age evidence for problem solving first without contrasting cases:**
  - far transfer: no difference, near the floor (DeCaro, no numbers; Matlen & Klahr, equal);
  - routine (procedural) items: about zero or slightly negative (DeCaro d -.13 to +.02; Fyfe ηp2 .04 against
    PS-I);
  - conceptual items: a small gain (DeCaro d .20 raw, .37 adjusted).
- **Bearing on the rival.**
  - DeCaro reports far-transfer accuracy "quite low" in both arms. The base's far-transfer proportions are low
    (invent .090, tell .035), and the rival's are not (.447, .468). This is a lead on the level, not a test: the paper
    prints no number, its items are equivalence items rather than ratio items, and its invent arm has no contrasting
    cases.
  - On the contrast, DeCaro's "no difference" and Matlen & Klahr's equal transfer sit nearer the rival's ratio (about
    1) than the base's 2.5. But both are designs without contrasting cases, which Loibl et al. find do not produce the
    transfer advantage at any age, so they do not test the invent-with-contrasting-cases construct.
  - **State unchanged:** `transfer/no-span` stays OPEN: NEEDS A TARGET (construct-matched band).
- **Proposed difference reading for row 194 (b), with an on-age anchor (row 205):** TG_routine (invent minus tell on
  routine items) against DeCaro's procedural null: d about 0, range -.13 to +.02, SE about .16 at 80 a group. A
  conceptual-items reading, if the simulator gains one, against d .20-.39. These are on-age, but for designs without
  contrasting cases; the simulator's invent arm must say which design it is.
- **Sinha & Kapur 2021** (supplied later on 17 Nov; checked under row 176): PS-I against I-PS at grades 2-5, g -.09
  (k 25), against g .36 overall, and the young-learner comparisons had low productive-failure fidelity. It confirms the
  on-age picture above: without the design features, solving first does not help at these ages.

## Row 196 (17 Nov): split attention, a known answer for `load/extraneous-design`

All four papers supplied by the maintainer on 17 Nov (Mwangi & Sweller later the same day); not committed.

**Ginns 2006**, *Learning and Instruction* 16(6), 511-525, doi:10.1016/j.learninstruc.2006.10.001. Read in the
accepted manuscript; the page numbers are the manuscript's.
- **Scope and method:** 50 independent effects from published studies. Random effects, inverse-variance weights,
  computed with Zumastat (p. 2, pp. 14-15). One outlier (Sweller & Chandler 1994 Exp 4, d 3.24) was recoded to 1.68
  (p. 14).
- **Pooled effect, integrated over split:** d = 0.85, 95% CI [0.68, 1.02], Q = 117.77, df 49, p < .001 (p. 15). That
  gives I2 = (Q - df) / Q = 58% and an SE of the mean of about .087. No tau or prediction interval is printed.
- **Moderators (Table 2, p. 32; the text calls it Table 3; tests on p. 16):**
  - Contiguity: spatial .72 [.61, .82], k 37; temporal .78 [.63, .92], k 13; not different (z .63).
  - **Element interactivity:** high .78 [.69, .87], k 43; **low .28 [-.03, .58], k 7**; z 3.09, p .002. The low
    studies had about 10 per condition (p. 18).
  - Outcome: transfer test .80 [.67, .92], k 29; similar test .65 [.53, .78], k 17; time to solution 1.09
    [.56, 1.62], k 3; no pairwise differences.
  - Field: mathematics .88 [.71, 1.06], k 11.
  - Testing: individual .89 [.75, 1.03] against group .65 [.54, .76], z 2.61.
  - **Educational level:** senior primary 1.02 [.41, 1.63], k 2; junior high .67 [.41, .93], k 7; senior high and
    technical college .79 [.56, 1.01], k 11; adult .73 [.63, .83], k 30. No pairwise differences.
- **The two primary-age effects in Table 1 (p. 29)** are Mwangi & Sweller 1998 Exp 2 (d 1.32, arithmetic) and Bobis,
  Sweller & Cooper 1993 Exp 4 (d .67, geometry, time to solution). Table 1 codes Mwangi "junior primary", a level Table
  2 does not have. Mwangi & Sweller's Exp 3 is not in the meta-analysis.

**Mwangi & Sweller 1998**, *Cognition and Instruction* 16(2), 173-199, doi:10.1207/s1532690xci1602_2 (JSTOR copy;
journal pages). Two-step compare word problems, Sydney public schools, worked examples presented integrated against
split-source. The children are **ages 9-10**.
- **Exp 2** (pp. 180-183):
  - Sample: 27 Year 3 children, mean age 9 years 3 months, integrated n 14 against split n 13, randomly assigned. All
    self-explained. The delayed test came 10 days later (p. 181).
  - Acquisition problems correct: 2.43 (SD .94) against 1.39 (1.19), t(25) = 2.54, d .97 (Table 2, p. 181; p. 182).
  - Immediate test correct: 2.43 (1.09) against 2.15 (.80), t(25) = 0.74, d .29, n.s.
  - **Delayed similar problems correct:** 2.64 (.63) against 1.54 (.97), t(25) = 3.54, **d 1.35** (from the means
    and SDs; 1.36 from t). Solution times F(1,25) = 13.06 (Table 3, p. 183; p. 182).
  - **Delayed transfer problems correct:** 1.57 (.76) against 1.54 (.66), t(25) = 0.12, **d .04**.
- **Exp 3** (pp. 189-192):
  - Sample: 48 Year 4 children, mean age 9 years 11 months, 2 (format) × 2 (self-explanation), 12 a cell.
  - Format affected study time (F(1,44) = 4.89) and immediate-test incorrect attempts (F(1,44) = 6.17). It did not
    significantly affect problems solved in any phase (p. 191).
  - Delayed similar correct (Table 11, p. 192): without self-explanation 2.42 (.67) against 2.00 (1.21), d .43; with
    self-explanation 1.83 (.94) against 2.17 (1.03), d -.34.
  - Delayed transfer: d .22 and .00.

**Tarmizi & Sweller 1988**, *Journal of Educational Psychology* 80(4), 424-436, doi:10.1037/0022-0663.80.4.424.
- **Exp 4** (pp. 432-434): 30 top Year 9 students (about 14-15) in a Sydney high school, learning circle geometry.
  Conventional problems, conventional (split) worked examples, and modified (integrated) worked examples, 10 a group.
- **Acquisition:** the integrated group processed 12.3 problems against 7.1 for the split group, F(1,27) = 12.60
  (Table 4, p. 433).
- **Test solution times:** integrated against split worked examples per problem:
  - Problem 1: 82.6 s against 129.0 s, F(1,27) = 4.95, MSe 2173.19, d about 1.00;
  - Problems 2-4: d 1.20, .95 and 1.08, computed from Table 4 and the printed MSe.

  Ginns codes Exp 4 as d .95, time to solution.
- **Exp 5** contrasts integrated worked examples with conventional problems, not with split worked examples, so it is
  not a split-attention contrast.

**Chandler & Sweller 1991**, *Cognition and Instruction* 8(4), 293-332, doi:10.1207/s1532690xci0804_2 (institutional
repository copy; journal pages).
- **Exp 1** (pp. 297-303): 28 first-year electrical apprentices (at least Year 10 completed), installation testing.
  Integrated notes beat conventional ones on the written tests, F(1,26) = 8.60:
  - period 1: 13.8 (6.2) against 8.2 (7.3), d .83;
  - period 3, 12 weeks later: 17.1 (5.3) against 10.1 (5.6), d 1.28;
  - the first practical test: d 1.70 (Table 2, p. 303).

  Ginns codes Exp 1 as d 1.41.
- **Exp 2** (p. 308): no difference. Here the text and diagram were each intelligible alone; the conventional group was
  marginally better, F(1,26) = 1.76. This boundary condition is the theory's: integration helps only when the sources
  must be read together.
- **Exp 6** (pp. 323-328): the top 20 of an ungraded Year 9 science class (about 14-15), blood circulation, with a
  numbered diagram that needs its text. Results (Table 7, p. 327):
  - instruction time 105.1 s against 150.8 s, t(18) = 5.30;
  - Problems 1-3: t 3.10, 2.30 and 2.40 (d 1.39, 1.03 and 1.07 at 10 a group);
  - Problems 4-6: smaller.

  Ginns codes Exp 6 as d 1.01.

**For the row: a proposed known answer** (row 206). The contrast: integrated against split-source presentation of the
same worked material, where the sources must be read together. Outcome: similar (near) items at a delay of days;
mathematics; novices.
- **Size .78:** Ginns, high element interactivity, the condition the theory and the rival both name. The on-age
  estimate from Mwangi & Sweller is consistent with it: the inverse-variance mean of Exp 2 (1.35, SE about .43) and
  Exp 3 without self-explanation (.43, SE about .41) is about .88, SE about .30.
- **Spread .30:** the on-age SE. Ginns's own CI on the mean (SE .05) is narrower than the on-age data justify, and
  I2 is 58%.
- **Widening .25:** few children in a few labs. Mwangi's Exp 3 with self-explanation reverses the sign (d -.34), and
  Ginns omits Exp 3.
- **Two further clauses the papers support:**
  - **near, not far:** the transfer items show about zero at age 9-10 (Mwangi Exp 2 d .04; Exp 3 .22 and .00). Ginns's
    "transfer test" category (d .80) is mostly adults on other materials, so the on-age clause is near only;
  - **boundary:** no benefit when each source is intelligible alone (Chandler & Sweller Exp 2).

**Bearing on `load/extraneous-design`.**
- The base and the rival both predict integrated > split for novices, so the pooled size is a floor for the lever
  (once it exists, rows 196 and 175), not a discriminator.
- What would separate them is the residual for learners who have chunked the material:
  - the rival (EXT_ALL_ROUTES 1) says the cost shrinks but stays;
  - the base says it goes to zero.

  Ginns's low element interactivity estimate is the closest published reading: d .28 [-.03, .58], k 7, about 10 a
  condition. Its point estimate leans to a residual, but its CI covers zero, and "low element interactivity" is coded
  by material, not by the learner's expertise.
- **State unchanged:** SIGNATURE UNRESOLVED until the lever and readout exist. Then the low-interactivity estimate is
  the band for the discriminating clause, at .28 with spread .16 (its CI) and a widening for material-coded rather
  than learner-coded expertise.

## Row 176 (17 Nov): the settings in use whose primary had not been read

The maintainer supplied the five papers on 17 Nov; not committed. Each is read here against the value the code uses.
`diag/known_answers.py` is not edited (H1's patch agent reads it). The differences go to row 175's list.

### Roediger & Karpicke 2006 (KAPPA .694; B1_0d's same-day expectation)

*Psychological Science* 17(3), 249-255, doi:10.1111/j.1467-9280.2006.01693.x.

**Exp 1** (pp. 250-251):
- **Sample and design:** 120 undergraduates. Two TOEFL prose passages (256 and 275 words, 30 idea units each). One
  passage was restudied and the other freely recalled, within subjects, with no feedback. The final test came after
  5 minutes, 2 days or 1 week, between subjects, 40 a delay.
- **Results** (Fig. 1, p. 250; text, p. 251), testing against restudy:
  - 5 minutes: 75% against 81% (restudy better), t(39) = 3.22, d .52;
  - 2 days: 68% against 54%, t(39) = 6.97, d .95;
  - 1 week: 56% against 42%, t(39) = 6.41, d .83.
- **The ds are within-subject (paired).**

**Exp 2** (pp. 251-253): 180 undergraduates aged 18-24, 30 a cell. SSSS, SSST and STTT recalled 83%, 78% and 71% at 5
minutes, and 40%, 56% and 61% at 1 week.

**Verdicts.**
- **KAPPA: verified.** The four percentages the code took from the wiki page are the paper's, so (42/81)/(56/75) = .694
  stands, and KAPPA_2D (54/81)/(68/75) = .735 too. The judgement in the rule is unchanged: applying a one-week
  restudy-to-testing ratio to the restudy arm's gain.
- **B1_0d '-or0': verified for this design.** At 5 minutes, restudy beat one free-recall test without feedback
  (paired d .52).
  - Rowland 2014's under-a-day g .41 [.31, .51] pools other designs, including feedback, other materials and other
    comparisons, and points the other way. So does Adesope et al.'s .56 [.51, .62] (below).
  - The expectation therefore holds only if the simulated retrieval arm, like R&K's, gives no feedback and the restudy
    arm has the same exposure. That condition should be written into B1_0d's basis.
  - check.py still reports the sign difference against Rowland's claim; the expectation now rests on a checked claim
    with its own sign (`testing-vs-restudy-5min-roediger-karpicke-2006-exp1`).
- **PUBLISHED_A0 B1's basis "R&K d .83"** is Exp 1's one-week paired d. It is not a between-groups d, so pooling it with
  Rowland's and Adesope's g into a spread (.15) mixes scales.

### Adesope, Trevisan & Sundararajan 2017 (the second B1 estimate, "g .51")

*Review of Educational Research* 87(3), 659-701, doi:10.3102/0034654316689306.
- **Model:** 272 effects from 118 articles. **Every moderator analysis is fixed effects** (p. 671). The authors chose
  this after the random-effects overall g of .70 [.63, .78].
- **Table 1, p. 672:**
  - all effects, fixed: g .61 [.58, .65], I2 81%;
  - **against restudying or rereading: g .51 [.47, .55], SE .02, k 195, n 10,491, I2 78%;**
  - against filler or no activity: .93.
- **Table 3, p. 677**, by educational level: **primary (grades 1-6) g .64 [.45, .83], k 10, n 480, I2 83%**; secondary
  .83; postsecondary .60. The primary row compares testing with all non-testing conditions, not with restudy alone.
- **Table 4, pp. 678-679**, by retention interval: under 1 day .56 [.51, .62], k 117; 1-6 days .82; 7-42 days .69
  [.62, .76], k 52.
- **Table 4:** time-matched comparisons g .50 (k 163) against 1.00 where time was not matched.

**Verdict:** the code's ".51" is verified: it is the fixed-effects restudy estimate. Two things follow:
- A fixed-effects SE (.02) understates the spread of the next study's effect, as for Rowland's CI.
- The on-age estimate (primary, .64, k 10) is close to the delay-matched figures (Rowland .69, Adesope .69). It
  supports B1's current size and leaves the widening of .25 as a judgement about materials and population, not age.

### Pan & Rickard 2018 (LE_d, d [sealed])

*Psychological Bulletin* 144(7), 710-756, doi:10.1037/bul0000151, read in the online-first PDF (pages 1-48).
- **Model** (p. 25): random effects, 192 transfer effects from 122 experiments in 67 studies. The control is
  nontesting re-exposure.
- **Pooled:** d .40 [.31, .50], SE .046; tau2 .084 between papers and omega2 .050 within (p. 25; Table 2, p. 26).
- **Samples** (p. 7): nearly all university students; 3 studies with elementary schoolchildren and 2 with high-school
  students.
- **Categories** (Table 2):
  - test format .58 [.43, .73], k 56;
  - application and inference .32, k 41;
  - problem-solving skills .29 (SE .15), k 18;
  - stimulus-response rearrangement .22, k 33;
  - untested material seen at study .16, k 17;
  - mediator cues .61, k 27.
- **Publication bias:** PEESE indicates at least moderate bias. With none of the transfer-enhancing moderators present,
  the predicted transfer is null or negative (p. 38).

**Verdict:** LE_d's [sealed] is verified as the pooled estimate. For a report-only target, three qualifications belong in its
basis:
- the problem-solving category is .29 with a wide SE;
- the sample is almost all adults;
- the bias-adjusted prediction without enhancing moderators is about zero.

LE_d's own source record moves under row [sealed]

### Sinha & Kapur 2021 (B8: productive failure reverses at ages 8-11)

*Review of Educational Research* 91(5), 761-798, doi:10.3102/00346543211019105.
- **Overall:** 166 comparisons from 53 studies, a three-level model. PS-I against I-PS on conceptual knowledge and
  transfer: g .36 [.20, .51], Q(165) = 295.91, I2 42% (pp. 776-777). Procedural knowledge g -.03 [-.20, .15], k 51.
  Bias-corrected by p-curve, g .87 (p. 783).
- **Table 1, p. 769:** grades 2-5 supply 25 comparisons (15.1%); grades 6-10, 75; undergraduates, 61.
- **Table 4, p. 777:** **2nd to 5th graders g -0.09**, printed with "[-0.92, -0.16]", and the subgroup difference is
  marked ** (p < .01).
  - The printed interval does not contain its point estimate. The same holds for 6th-10th (.50 [-.04, .58]) and
    undergraduates (.28 [-.46, .24]), so these brackets cannot be read as the subgroups' CIs.
  - The text (p. 786) repeats -0.09 with that bracket and calls the effect favouring I-PS "low".
- **Fidelity, p. 786:** the grade 2-5 comparisons had low productive-failure fidelity (mean 56.9%, SD 27.8). PF fidelity
  predicted effect size (p. 777), and its interaction with grade was positive for grades 6-10 (p. 779).

**Verdict:** B8's expectation '-or0' is verified as a sign.
- The reversal is small (g -.09), so "a known harm" in the docstring overstates it. "No benefit, or a small cost, at
  grades 2-5" is what the paper supports.
- The outcome is conceptual knowledge and transfer. B8 checks "all" items at 7 days.
- The young-learner designs were mostly low fidelity, so the result is about PS-I as implemented for young children,
  not about productive failure done to its criteria.
- The docstring's "g .36 overall" is verified.

### Sweller & Cooper 1985 (B6_novice; B6_reversal)

*Cognition and Instruction* 2(1), 59-89, doi:10.1207/s1532690xci0201_3 (JSTOR copy).
- **Exps 2-5:** Year 8-9 students in Sydney (n 20, 22, 40 and 24, about 13-15) learning linear algebra equations;
  worked-example pairs against conventional problems. The tests are in the same session. Mann-Whitney and Wilcoxon tests
  are used and no SDs are printed, so no d can be computed.
- **Exp 2** (Table 3, p. 72): no difference in test time (105.4 against 127.1 s); errors .13 against .50, p about
  .10.
- **Exp 3** (Table 6, p. 76): test time 43.6 against 78.1 s a problem, U(11,11) = 27.5; errors .18 against 1.64,
  U = 30.
- **Exp 4** (pp. 82-83, n 40 Year 8): the advantage holds for similar problems only, not for dissimilar ones.
- **Exp 5** (Table 10, p. 85, n 24 in matched pairs):
  - similar problems 52.4 against 101.1 s, T(12) = 8;
  - dissimilar problems 163.7 against 183.3 s, T(12) = 31, n.s.;
  - errors also differ only on similar problems.

**Verdict:** B6_novice's "+" is verified for novices on problems similar to the examples, tested in the same session.
- B6 checks at 7 days. The paper says nothing about a week.
- The paper does not test expertise reversal. Exp 1 measures expertise (Year 9 against Year 11 and university) without
  a worked-example manipulation.
- **B6_reversal rests on Kalyuga et al. 2003 alone, still not checked.** I need this article: Kalyuga, S., Ayres, P.,
  Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist, 38*(1), 23-31,
  doi:10.1207/S15326985EP3801_4.

## B6_reversal: Kalyuga, Ayres, Chandler & Sweller 2003 (17 Nov)

*Educational Psychologist* 38(1), 23-31, doi:10.1207/S15326985EP3801_4. Read on 17 Nov from the PDF the maintainer supplied.

This is a narrative review, so it gives directions but no effect sizes.

- **Worked examples.** In Kalyuga, Chandler, Tuovinen & Sweller 2001 (described on p. 27), inexperienced
  mechanical-trade apprentices learned more from studying worked examples than from solving problems, and rated the
  mental load lower. As the apprentices gained experience, the worked-example advantage disappeared. With enough
  experience, problem solving became superior.
- **Other formats.** The review reports the same reversal for redundancy, split attention and modality (pp. 25-28):
  integrated or explained formats help novices and become redundant for experienced learners.
- **What it supports in the simulator.** It supports B6_reversal's sign (expected '-'). It gives no size.
- **Who was studied.** The reviewed evidence comes from apprentices, adults and secondary students, not children aged
  8-11. A reversal at the simulator's ages is therefore an extrapolation, and its widening should be wide.
- **Where a size would come from.** The primary study with sizes is Kalyuga, Chandler, Tuovinen & Sweller 2001,
  *Journal of Educational Psychology* 93(3), 579-588. It should be read before B6_reversal is given a size.

This bears on row [sealed] The world shows no expertise reversal: P4_expert reads [sealed] against the band [[sealed], [sealed]]. The
direction of that miss is now confirmed against a checked source.

## B6 sizes: Kalyuga, Chandler, Tuovinen & Sweller 2001 (17 Nov)

*Journal of Educational Psychology* 93(3), 579-588, doi:10.1037/0022-0663.93.3.579. Read on 17 Nov from the page
images of the scanned PDF the maintainer supplied.

**Design.** 24 trade apprentices, 12 per group, all with at least Year 10 schooling. One group studied worked
examples, the other solved problems. The tasks were PLC programming (Exp 1) and Boolean switching equations (Exp 2).
Training sessions ran between stages, and each stage came a week after the last. Each stage was scored on a 12-item
test taken in the same session as that stage's instruction.

The ds below were computed from the printed means and SDs. SE of d is about .42.

**Experiment 1** (Table 1, p. 583; tests on p. 584). Score out of 12, worked examples (WE) against problem solving
(PS):

| Stage | WE | PS | d | Simple effect |
|---|---|---|---|---|
| 1 (novices) | 5.9 (SD 3.5) | 3.8 (SD 3.4) | +.61 | F(1, 22) = 2.41, n.s. |
| 2 | 7.3 (4.0) | 3.7 (3.4) | +.97 | F(1, 22) = 5.85, p < .05 |
| 3 | 6.3 (4.0) | 5.4 (3.5) | +.24 | F(1, 22) = .30, n.s. |

Group x stage interaction on performance: F(2, 44) = 4.21, p < .05.

**Experiment 2** (Table 2, p. 586). The same apprentices, now more experienced in the domain:

| Stage | WE | PS | d | Simple effect |
|---|---|---|---|---|
| 1 | 9.4 (3.1) | 10.2 (2.3) | -.29 | F(1, 22) = .46, n.s. |
| 2 | 8.2 (3.2) | 10.6 (1.7) | -.94 | F(1, 22) = 5.26, p < .05 |

Interaction: F(1, 22) = 4.52, p < .05. Problem solving was superior at stage 2.

**What this means for B6.**
- **B6_novice** (expected '+'): sized. The worked-example advantage for novices runs d +.61 to +.97 (SE about .42).
- **B6_reversal** (expected '-'): sized. The advantage turns into a disadvantage of about d -.94 for experienced
  learners. Kalyuga et al. 2003 had given only the sign.

**Limits.**
- All the learners are adult apprentices on technical procedures.
- Every test was taken in the same session as its instruction, not at 7 days.
- Each group has n 12.

The widening should be wide: the simulator's ages are 8-11 and its check reads at 7 days.

**Bearing on row [sealed]** P4_expert is a statistic in this reversal family, so its band now has a checked direction
and a checked rough size behind it.

## Interleaving, two further sources for rows 190 and 230 (18 Nov)

Both PDFs were fetched from the links the maintainer supplied and were not committed.

**Rohrer, Dedrick, Hartwig & Cheung (2020; online 2019).** *Journal of Educational Psychology* 112(1), 40-52,
doi:10.1037/edu0000367.

- **Design.** A randomized controlled trial in 54 seventh-grade mathematics classes, 787 students in the analysed
  sample. Classes were assigned to interleaved or blocked practice, which they completed periodically.
- **Result.** An unannounced test one month later: interleaved 61% against blocked 38%, d = 0.83 [0.68, 0.97],
  student level (abstract; p. 569).
- **Clustering.** A two-level model with students within classes was also fitted (Table on p. 600).
- **Spacing is confounded.** The authors note that interleaved practice guarantees spaced practice (pp. 193-196). The
  contrast is therefore interleaving and spacing together, as in Rohrer, Dedrick & Stershic 2015.
- **Pilot study.** The paper also summarises a pilot: d = 0.97 [0.52, 1.43] (p. 268).

What it gives the simulator:
- A large, well-powered one-month estimate at ages 12-13 that supports IL1's longer-delay direction.
- No separate delay contrast: the test came only at one month.
- Because spacing is confounded, it cannot tell the discrimination rival from the spacing rival.

**Rau, Aleven & Rummel (2010).** *Intelligent Tutoring Systems* (LNCS 6094), 413-422,
doi:10.1007/978-3-642-13388-6_45.

- **Design.** 296 students in grades 5 and 6, 215 analysed. The study compared four sequences of practice on
  multiple graphical representations of fractions in an intelligent tutor. Tests were immediate and 7 days later.
- **Result.** Blocking the representations, or moving from blocked to interleaved, beat full interleaving. The
  advantage was largest for students with low prior knowledge.
  - Delayed representational knowledge, low-prior-knowledge students: about .51 in the blocked condition against
    .27 under interleaving (table on p. 418).
  - Interaction F(6, 422) = 5.54, p < .01.
  - **Corrected 27 Nov 2026** (re-read from the authors' copy; out/audit/source-flags-2026-11-27.md): in Table 1
    (p. 418) .27 is the *moderate* column; interleaved prints .29 (SD .27), blocked .51 (SD .25). F(6, 422) = 5.54 is
    the test-time x condition interaction over all students; the condition x prior-knowledge interaction at the
    delayed test is F(4, 202) = 6.08 (p. 419). The Method (p. 417) gives 269 participants; the abstract says 296.
- **What is interleaved.** This interleaves representations of one concept, not problem types that need different
  strategies.

What it gives the simulator:
- A boundary condition at the simulator's ages: interleaving can hurt novices when what is interleaved is
  representations, not categories that must be discriminated.
- This fits Brunmair & Richter's moderation by category similarity.
- It bears on the discrimination rival's form (row 231): an interleaving advantage needs discriminable categories
  and enough prior knowledge.

## LB_ratio_k: Conway, Cohen & Stanhope 1991 (row 237, read 19 Nov 2026)

Conway, M. A., Cohen, G., & Stanhope, N. (1991). On the very long-term retention of knowledge acquired through formal
education: Twelve years of cognitive psychology. *Journal of Experimental Psychology: General, 120*(4), 395-409.
https://doi.org/10.1037/0096-3445.120.4.395 (full text supplied by the maintainer).

Not a blind read: the reader had seen the model values (1.81 under Vbc, 1.37 with G9_R102, 1.27 at HEAD). The
rule for the band was fixed before any of them (PREREGISTRATION "LB restated by test format", 31 Oct), and the
inputs below are numbers printed in the paper, so the reproduction is arithmetic, not judgement.

**What the paper reports.**
- Recognition is old/new: 16 target and 16 foil concepts, then 16 target and 16 foil names (p. 398, Tests).
- Hit rate: 71% for concepts and 68.5% for names over all intervals; it never falls below 63% (p. 400).
- Mean per-subject d': 1.20 for concepts and 1.09 for names, ranging from 2.20 at the shortest intervals to 0.85 at
  the longest (p. 400). No false-alarm rate is printed.
- Cued recall: 32.3% for concepts and 30.2% for names (p. 401). Chance was set at zero from control subjects.
- Table 1 (p. 398) gives 12 intervals from 3 to 125 months, with n from 18 to 48 (373 subjects in all). The
  overall means are pooled over subjects, so they are already weighted by cohort.

**Reproduction under the registered rule**, k = (H - FA)/(1 - FA), with FA = Phi(z(H) - d') recovered from the
printed d':

| | H | FA | k | recall | k / recall | hits-only (2H - 1) / recall |
|---|---|---|---|---|---|---|
| concepts | .71 | .259 | .609 | .323 | **1.884** | 1.30 |
| names | .685 | .272 | .568 | .302 | **1.879** | 1.23 |

The source value is 1.88 for both test types, so the floor of 0.9 x 1.88 = 1.69 **stands**. The blind graders'
"about 1.30" is the hits-only correction (H - .5)/.5, which the registered rule rejects because it assumes the
guess rate instead of using the one the paper measured. Their failure to reproduce 1.69 came from the choice of
formula, not from misreading the paper.

**Uncertainty that remains.** It is already disclosed in PREREGISTRATION.
- **Aggregation.** The printed d' is a mean of per-subject values, not the d' of the mean rates. Across the paper's
  d' range, FA runs from .05 to .38 and the floor from 1.48 to 1.94.
- **Choice of correction.** H - FA gives about 1.40, and hits-only gives 1.30. The model's own four-option
  correction is the high-threshold form, so (H - FA)/(1 - FA) is the matched rule. The other two forms are rivals
  in the measurement model, not errors.

**Consequence.**
- Under G9_R102, LB_ratio_k (1.37) sits below a floor that stands. HEAD (1.27) was already below it.
- G9_R102 moves P13 into its band and LB_ratio_k out of its band. Row 237's next step therefore applies: carry
  LB_ratio_k in Vbc's joint fit beside P13, with G9_AR as the dial that moves both. Row 31's ensemble should read it
  as a banded output, with its correction-rule spread (1.30 to 1.88) as the band's structural uncertainty.
- The key is a diagnostic: STAGED_OFF_AGE_2, with a university source and no age basis.

## Row 93: the category-similarity moderator, Brunmair & Richter 2019 (read 20 Nov 2026)

Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators.
*Psychological Bulletin, 145*(11), 1029-1052. https://doi.org/10.1037/bul0000209 (publisher full text; the text
layer extracted on 10 Nov 2026 for an earlier grading; read here at pp. 1029, 1033, 1035, 1042-1045 and 1048, the
moderator's method, tables and discussion; page numbers from the running heads of that layer). Not a blind read: the reader knew rows 92-93 and the model's discrimination form.

**What the moderator is.** Five raters rated each of the 71 learning materials, from the original articles'
descriptions, on similarity of items within a category, similarity between categories, complexity, familiarity
and curiosity; the mean of the standardised ratings is the moderator (p. 1035). Interrater alpha .91 (within) and
.92 (between); the two correlate .57 (Table 1, p. 1035). The coefficients are therefore per unit of a standardised
rating of the material, not of any similarity a model can draw. Studies that spaced time between items, and taste
studies, were left out of the moderator models (p. 1042).

**The numbers** (multilevel mixed-effect meta-regression, Hedges' g per unit of the standardised rating; Table 3,
p. 1043; only stars are printed, no SEs):

| | Model 2 (+ material ratings) | Model 3 (+ material type) | Outlier model |
|---|---|---|---|
| similarity between categories | +.41 (p < .001) | +.22 (p < .05) | +.08 (ns) |
| similarity within categories | -.33 (p < .001) | -.17 (p < .05) | -.07 (ns) |

Sensitivity analyses (Table 4, p. 1044), between / within: all studies +.20* / -.16*; independent studies +.18* /
-.12 (ns); students +.28** / -.18*; visual material +.34*** / -.29**; artificial pictures +.38** / -.28*. Text
(p. 1044): "similarity between categories had a positive influence on the effect of interleaving, whereas similarity
within categories had a negative influence, which decreased when learning materials were included in the model".
Abstract (p. 1029) and Discussion (p. 1048) state the same direction.

**What it gives rows 92-93.** A sign, not a size: the interleaving benefit rises with between-category similarity
and falls with within-category similarity, stable in sign across Tables 3 and 4 except the outlier model (both
coefficients shrink to non-significance once the twelve outliers are kept). The size cannot be mapped to the model:
it is per standardised rating of a material, and the model has no rating scale. Its strength is moderate (between-
study, observational over materials; the materials confound similarity with type, which the authors name as a
limitation, p. 1048).

**A second result in the same paper, for row 92.** Temporal spacing (p. 1045; k 17 effect sizes from articles that
varied it within one article): the interleaving effect was significant only for items in immediate succession, g .73
[.51, .95], not for temporally spaced items, g .22 [-.13, .45] (QM 9.64, p .008). The authors read it as support for
the discriminative-contrast hypothesis. It runs against `discrimination/spacing-only` (interleaving pays through
spacing): adding spacing between interleaved items removed most of the benefit. Like B10 (Kang & Pashler 2012) it
needs a sub-day time axis inside a session, which the world does not have (row 229), so it is recorded here as a
lead for row 229's known answers, not used.

**Is the moderator expressible today?** No, as a design: the evaluator's `content.confusable` lever is
"approximates: not set; neighbouring components' similarity (sim, up to SIM_MAX) stands ... drawn at build, not
designed" ([evaluator/levers.yaml](../evaluator/levers.yaml)), so no design can set similarity. The world has between-category similarity only
as a draw per neighbouring component pair (world.py build: `w.sim ~ U(0, SIM_MAX)`, one draw per world, shared by
every learner), and nothing for within-category similarity (no categories or exemplars: row 100, the reason B9 is
NOT EXPRESSIBLE). A readout of the between-category half is buildable without a world edit: run B5's design over many
confusable triples within a world (or over seeds) and regress the triple's g on its drawn sim (the rival audit's
candidate statistic, "interleaving benefit by rated similarity of the interleaved pairs"). Its known answer would be
sign-only (+). What the rivals predict there: under `discrimination/none` sim is 0 everywhere, so the gradient is
undefined (no variation to read); under `discrimination/spacing-only` sim still causes confusions but discrimination
does not grow, so interleaving's benefit should not rise with sim (flat or falling); the base predicts a rise. So the
gradient would separate the base from both rivals, but separates the two rivals from each other only if
spacing-only's gradient reads clearly negative. Proposed as a new fix-queue row (readout), not built here.

## Row 73: B7's size at a one-week delay, Richland, Kornell & Kao 2009 Exp 4 (read 20 Nov 2026)

**Verdict: read from the primary (publisher PDF); a size for B7 where `known_answers.PUBLISHED` has none.**
Richland, L. E., Kornell, N., & Kao, L. S. (2009). The pretesting effect: Do unsuccessful retrieval attempts enhance
learning? *Journal of Experimental Psychology: Applied*, 15(3), 243-257. doi:10.1037/a0016496.

- **Experiment 4** (p. 249, Fig. 4) is B7's design at B7's delay: a pretest on five key concepts, then the passage,
  against extended study of the same passage for equal time, final test **one week later**; 158 undergraduates,
  79 per condition; items answered correctly on the pretest (10%) removed per participant.
- Tested-and-bolded items 55% (SE 2.0) against bolded-only items in extended study 45% (SE 3.0), t(156) = 2.8,
  p < .0025, **d = 0.45**. SE of d from the group sizes: sqrt(158 / (79 x 79) + .45^2 / 316) = **.161**.
- Untested items did not differ between conditions (42% vs 39%, t(156) = 0.58), so the effect is the tested items'.
- **The delay.** The authors (p. 250) report the Exp 4 effects "comparable" in size to Exp 3's immediate test (d .48 for
  the same contrast, p. 248) and write that "unlike successful tests, unsuccessful tests may not slow the rate of
  forgetting, although further evidence would be needed". A form that puts a failure's benefit into a slower forgetting
  rate (a labile storage credit, row 73's switch) predicts an effect that grows with delay; this source does not show
  one. Recorded as a check beside row 73, not as a known answer.
- Mismatch, carried as the widening .25 B2 uses: undergraduates reading a prose passage on vision, against maths
  components at ages 8-11.

Used by `diag/row72_73_switches.py` (row 73's size clause: z = (g - .45) / sqrt(.161^2 + .25^2 + se_g^2)).

## Row 72: B2's design against Rohrer & Taylor 2007 Exp 1 (read 20 Nov 2026)

**Verdict: the battery's B2 design is not the source's.** Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics
problems improves learning. *Instructional Science*, 35, 481-498. doi:10.1007/s11251-007-9015-8. Exp 1, pp. 486-487,
Fig. 2a:

- All students saw a 3-min tutorial at the start of session 1 and did the first practice set immediately after it.
- **Massers worked both practice sets in session 1**, right after the tutorial, and were tested in session 2, one week
  after their last problem. Light Massers worked the first set only and were tested in session 2.
- Spacers worked set 1 in session 1 and set 2 in session 2, a week later, and were tested in session 3, one week after
  their last problem. (All groups attended all three sessions; filler tasks kept attendance equal.)
- Each practice set: two worked examples (45 s, then a 15-s projected solution) and two problems (45 s, no feedback).

`known_answers.SPECS["B2"]` puts the massed set on day 7, a week after the lesson, and checks every arm on day 14
(delayed_7 after end_day 7). Under any rule in which a repetition's value rises with the time since the last
presentation, with the lesson counted as one (v7f's half-life rule in world.py, row 72's labile switch), that design
makes the massed arm a spaced repetition of the lesson and so cannot show the spacing effect the source measured. A
source amendment to B2's design (as Source Amendment 3 did for B5) is the maintainer's decision; `diag/row72_73_switches.py`
Amendment 1 reads B2 on the source's design beside the registered read, without editing `known_answers.py`.

## SU2 and SU5: Kuhfeld 2019, the print article (row 89, read 20 Nov 2026)

Kuhfeld, M. (2019). Surprising new evidence on summer learning loss. *Phi Delta Kappan*, 101(1), 25–29.
doi:10.1177/0031721719871560. The maintainer supplied the print PDF (JSTOR) on 20 Nov. The SU5 blind review
(reviews/2026-11-04-su5-blind-target-review.md §1.1) had read the KappanOnline web text; row 89 had read
only an abstract and a summary.

**Verdict: the print matches the web text on every number used; nothing in the bands changes.** It is a
magazine feature: no standard errors, no table by grade and subject, and no correction for measurement error
or regression to the mean.

| Setting | Used | Print | Where |
|---|---|---|---|
| Data | NWEA MAP, 3.4 million | "more than 3.4 million students in all 50 states", MAP Growth reading and maths, 2016-17 and 2017-18 | p. 26 |
| SU5 (gain predicts loss) | R² .22–.39, r −.47 to −.62 derived | "Knowing how much a student gained in the prior year alone explained between 22 and 39% of the variation in summer learning patterns (depending on the grade/subject)" | p. 27 |
| SU2 (share rising) | .22–.38 observed | "22% to 38% of students show gains during the summer" | p. 27 |
| Share losing | — | 70–78% in maths (elementary grades), 62–73% in reading; 84% in maths over the 5th–6th grade summer | p. 27 |
| Size | — | median loss 1–2 months of school-year learning in reading, "a little more than one to three months" in maths | p. 27, Fig. 1 (K–1 to 6–7) |
| Time adjustment | — | district calendars collected to count school days after the spring test and before the fall test | pp. 26–27 |
| Poverty and race | — | race/ethnicity explained 1%; school poverty at most about a week of school-year learning | p. 27, Fig. 2 |

Beside these: the article reports that year-round calendars leave year-to-year gains "more or less the same"
(citing von Hippel 2016, not read) and names test disengagement on fall tests as plausible but "not ... strongly
associated" in its own data (p. 29). Figure 2 plots reading for middle-school students only. The 22–38% share is
an observed-score share, so measurement error inflates it, as summer-break.md (C1 draft, 6 Nov) already noted.

## Row 19: G_STAB (and S0) against FSRS and DHP, read at the source (21 Nov 2026, Denver)

Fix-queue row 19 says `G_STAB` 3.0 is "2-20x below the FSRS slot it replaces (e^w8 (11 - D) = 6.5-65)". Rows 109 and
115 found E10 (design (d), game-based mastery minus one-session drill at 30 days) turns from ARM AHEAD to REFERENCE
AHEAD between `G_STAB` 4.24 (+.75) and 6 (-.22) at `S0` 1. The 6.5-65 had not been read at its source. Read here; no
simulation and no refit (the refit waits for row 401). Arithmetic: `diag/row19_fsrs_slot.py` -> `out/row19/slot.json`
(no world is built; it evaluates the published rules and world.py's form at stated points).

**Verdict: the slot is real and read, but no single G_STAB is sourced, because the world's one rule stands for two of
FSRS's.** Read like for like, FSRS's inter-day rule puts G_STAB at about 27-58 for a card rated Good at default
difficulty (5-7 for the hardest cards), above the E10 crossover. FSRS's same-day rule, which the world does not have,
puts the gain for a same-day repeat at a G_STAB of 0.24-1.5 (FSRS-6) or 1.9-12 (FSRS-5), mostly below it. E10 is
decided by same-day drilling (the drill arm is 15 same-day rounds), so the crossover is a question of form, not of
G_STAB's value. The FSRS numbers are software defaults fitted to adult flashcard users; nothing read gives a
per-retrieval stability gain for school-age learners or school material.

### What G_STAB is (world.py 377, 2178-2190; fact engine 2209-2232, which calls the same form)

On a successful attempt: S' = S (1 + G_STAB S^-S_EXP (e^(R_EFF (1 - p)) - 1)), S in days (the time at which the
latent retrievability R = (1 + (19/81) t / S)^-0.5 is .9, world.py 1054), G_STAB 3.0, S_EXP .17, R_EFF .8. p is the
attempt's success probability. In the fact engine (E10) p = sigmoid(logit R + MEM_FAST e^(-lag / 1.2) - diff), with R
clipped to [.02, .95] and item difficulty diff ~ N(2.0, .7) (evaluate.FACT_DIFF, patterns._facts). The rule is applied
to every successful attempt, same day or not. A failure gives S x FAIL_FRAC, with the answer shown at least FB_S x S0
(FACT_FIX 0, the default). A first study with no memory gives STUDY_FRAC x S0 = 0.2 days. G_STAB is dimensionless: it
scales the per-success proportional gain.

FSRS 4 to 6 on a successful inter-day review (Hard, Good or Easy):
S' = S (1 + e^w8 (11 - D) S^-w9 (e^(w10 (1 - R)) - 1) [w15 if Hard] [w16 if Easy]), with R the predicted recall
probability and D in [1, 10]. Term by term:

| FSRS factor | world | status |
|---|---|---|
| e^w8 | G_STAB | the slot |
| (11 - D) | none | **dropped**. FSRS: harder card, smaller gain. The world has item difficulty only inside p, where a harder item has a lower p and so a *larger* gain: the opposite sign |
| S^-w9 | S^-S_EXP (.17) | kept (w9 .1666 in FSRS-6; .119-.14 earlier). The S scales differ (below), so the factor is not equal at equal days |
| e^(w10 (1 - R)) - 1 | e^(R_EFF (1 - p)) - 1 | kept, R_EFF .8 = w10 .796 (FSRS-6); w10 .94-1.05 in v4-v5 |
| w15 Hard, w16 Easy | none | **dropped**. In FSRS an effortful (Hard) success *reduces* the gain (x .23-.60); the world has no grade |
| same-day rule, S e^(w17 (G - 3 + w18)) S^-w19 | none: same-day repeats get the inter-day rule | **dropped**, and decisive for E10 (below) |

Equating the two at the same success probability (p = R) and the same S gives
G_eq = e^w8 (11 - D) g (e^(w10 x) - 1) / (e^(.8 x) - 1) S^(.17 - w9), x = 1 - p, g the grade factor. This is the like-
for-like G_STAB: a slot comparison of e^w8 (11 - D) with 3.0 is like for like only for FSRS-6 (w10, w9 equal to the
world's to within .004), and only when p is read as FSRS's R. The two S scales are not the same quantity: the world's S
is set on the latent R before the difficulty shift, so an E10 item at diff 2 never reaches an observed p of .9
without the fast boost (p at most .72), where FSRS's S is the time to an observed .9.

### Sources and numbers

| Source | Number | Where |
|---|---|---|
| FSRS v4 defaults | w8 1.49 (e^w8 4.44), w9 .14, w10 .94, w15 .29, w16 2.61; D0(Good) = w4 = 4.93 | awesome-fsrs wiki "The Algorithm", section "FSRS v4", Default parameters and S'_r formula (wiki in an earlier commit) |
| FSRS-4.5 defaults | w8 1.6474 (5.19), w9 .1367, w10 1.0461, w15 .2272, w16 2.8755; D0(Good) 5.16 | same page, "FSRS-4.5" (S'_r unchanged from v4) |
| FSRS-5 defaults | w8 1.54575 (4.69), w9 .1192, w10 1.01925, w15 .2315, w16 2.9898; D0(G) = w4 - e^(w5 (G - 1)) + 1, D0(Good) 5.28; same-day S' = S e^(w17 (G - 3 + w18)), w17 .51655, w18 .6621 | same page, "FSRS-5" |
| FSRS-6 defaults | w8 1.8722 (6.50), w9 .1666, w10 .796, w15 .6014, w16 1.8729; D0(Good) 2.12; same-day S' = S e^(w17 (G - 3 + w18)) S^-w19, w17 .5425, w18 .0912, w19 .0658; initial S by first rating .212 / 1.2931 / 2.3065 / 8.2956 days; post-lapse w11 1.4835, w12 .0614, w13 .2629, w14 1.6483 | same page, "FSRS-6"; identical in py-fsrs 6.3.3 `fsrs/scheduler.py` DEFAULT_PARAMETERS (l. 32) and `_next_recall_stability` (l. 785-804), and srs-benchmark `models/fsrs_v6.py` `init_w` (in an earlier commit) |
| FSRS-6 spread across users | SD of w8 .39 (so e^w8 3.0-14.2 at +-2 SD) | srs-benchmark `models/fsrs_v6.py` `default_params_stddev_tensor[8]`, used as the L2 prior's SD. The file does not say how it was estimated: **unverified as a population SD** |
| FSRS-7 | long-term gain e^(w7 - 1.5) (11 - D) ..., w7 1.9795 (1.62), saturation w8 0.0, w9 1.3826; two stability stores | wiki "FSRS-7" (from `fsrs_v7.py` init_w); the benchmark README prints a different default set (w7 2.3054). Not comparable: two stores on fractional days, a different time base from the world's |
| FSRS population | ~10,000 Anki collections, ~727 million reviews (adult self-selected flashcard users, any material) | srs-benchmark README, "Dataset" |
| DHP (MaiMemo), the model of Ye, Su & Cao (2022) | h' = h (1 + e^3.81 d^-0.534 h^-0.127 (1 - p)^0.97); d 1-18 (from first-recall rate), h a half-life in days (p = 2^(-t/h)) | maimemo/SSP-MMC `model/utils.py` `cal_recall_halflife`, `cal_start_halflife` (in an earlier commit; MIT). Population per the repo README: "220 million MaiMemo student memory behavior logs", English vocabulary learners in China; ages not stated |
| Ye, Su & Cao 2022, KDD (doi 10.1145/3534678.3539081); Su, Ye, Nie, Cao & Chen 2023, IEEE TKDE (doi 10.1109/TKDE.2023.3251721) | **not read** (ACM and IEEE not reachable from this session; the KDD paper's "free access" link redirects to ACM). Whether the code's 3.81 / -.534 / -.127 / .97 are the paper's printed fit is unverified | - |
| Settles & Meeder 2016, ACL (doi 10.18653/v1/P16-1174) | read in full: h = 2^(Θ·x) (eq. 2) with counts of correct and incorrect (square-rooted, fn. 5); **no fitted weight for the correct count is printed** (Table 3 lists lexeme weights only). The form has no dependence on recall at review, so it cannot fill the slot | pp. 1850-1852, Tables 2-3 |
| Lindsey et al. 2014, Psych Science (doi 10.1177/0956797613504302) | not read (the author's PDF host failed its TLS check here). Its model is DASH (counts in time windows, per H2 §5.7-5.8, Choffin et al. 2019 read FULL): no per-retrieval stability multiplier, so it cannot set G_STAB even when read | - |

### Like for like (`out/row19/slot.json`)

Inter-day, G_eq at x = 1 - p from .1 to .5 (flat in x within 6%):

| version | Good card at default D0 | hardest card (D 10) | e^w8 (11 - D), D 1-10 |
|---|---|---|---|
| FSRS v4 | 32 | 5.3 | 4.4-44 |
| FSRS-4.5 | 40-42 | 6.9-7.3 | 5.2-52 |
| FSRS-5 | 35-36 | 6.0-6.3 | 4.7-47 |
| FSRS-6 | 57 | 6.5 | 6.5-65 |

With grades: Hard x .23-.60 (FSRS-6's hardest card rated Hard: 3.9; FSRS-4.5's: 1.6), Easy x 1.87-2.99. DHP, at h 1
day: G_eq 47-58 (d 1), 20-25 (d 5), 14-17 (d 10), 10-12 (d 18); on DHP's exponential curve S at R .9 is .152 h, so at
equal S these fall by a factor .73-.79 (S^-.17 against h^-.127, S 1 day or h 1 day): about 7-46.

Same day (the fact engine's same-day repeat reads R .95 and the full boost, so p .96 / .90 / .76 at diff 1 / 2 / 3):
FSRS-6's Good same-day multiplier is 1.051 (x S^-.0658), which the world's form reproduces at G_STAB .24-1.5; FSRS-5's
is 1.408, reproduced at 1.9-12. FSRS v4 and 4.5 have no same-day rule. The world at G_STAB 3 multiplies S by 1.26 per
same-day success at diff 2: twelve same-day successes take S from 1 to 10.6 days (FSRS-6: 1.8; FSRS-5: 61). At G_STAB
6 the world gives 48, at 13 it gives 480.

**Why that decides E10.** The drill arm is one study and 15 same-day retrieval rounds (`evaluator/designs/d-catalogue-
adult-italian.yaml`); the game arm stops each of its 5 sessions at mastery. Raising the one G_STAB raises the same-day
compounding that only the drill arm has in bulk, so the reversal row 109 found above G_STAB ~5 is what a merged rule
would produce whether or not FSRS's inter-day value is right. A world with FSRS's two rules (inter-day ~27-58, same-day
~1.05 a review) is not on row 109's grid at all, and its E10 sign is not known.

### Proposed range and basis

- **Inter-day successful review (gap 1 day or more):** central 27-58 (FSRS v4-6 defaults, a Good card at default
  difficulty), band 5-65 (the hardest to the easiest card, FSRS-6's (11 - D)), wider still with grades (1.6-200) and
  per-user spread (FSRS-6 e^w8 3.0-14.2, unverified as a population SD). DHP agrees in order (about 7-46; both published fits, read 21 Nov).
  Basis: adult self-selected flashcard users (Anki; MaiMemo for DHP), vocabulary and any material; grade B by the
  judgement review's scale for E10 (adult vocabulary, its own population) and C for school items (different
  population; no school-age source exists).
- **Same-day successful repeat:** FSRS-6's rule (multiplier about 1.05, G_eq .24-1.5); FSRS-5's (1.41, G_eq 1.9-12) is
  the superseded version and is beside it. Not expressible as G_STAB without the same-day split row 401 enables
  (ROW401-TIME-WITHIN-DAY.md §4 item 9 asked for these values: w17 .5425, w18 .0912, w19 .0658 recorded above).
- **School-age learners and school material: unsourced.** No source read gives a per-retrieval stability gain for
  them. Leads for row 401's refit, as known answers rather than a slot value (not read): Sobel, Cepeda & Kapler 2011
  (Grade 5 vocabulary, 1-day vs 1-week spacing, 5-week test) and Carpenter, Pashler & Cepeda 2009 (Grade 8 history,
  review after 1 vs 16 weeks); Pavlik & Anderson's ACT-R decay fits are adult and a different construct.
- **Against the E10 crossover (~4.24-6):** the inter-day reading lies above it for every FSRS version except the
  hardest cards rated Hard; the same-day reading (FSRS-6) lies below it. The sourced range straddles the crossover
  because the world's form merges the two, so **no G_STAB value settles E10**.

### S0

FSRS-6 sets the first stability by the first rating: .21 (Again), 1.29 (Hard), 2.31 (Good), 8.30 days (Easy) (v4.5:
.49-13.8). The world's S0 1.0 lies between Again and Good. But S0 acts in E10 through two other roles: the first
study's 0.2 x S0, and the floor FB_S x S0 = 1 day after a failure with the answer shown. FSRS has no study-only event;
its post-lapse stability for a young item is .15 days (S .2, D 5, R .5) to .6 (S 1, D 8, R .5) (FSRS-6, w11-w14 above),
and FSRS-7 caps it at the old S. So for the floor role the sourced value is below 1 (about .15-.6), the direction row
109's grid reads toward REFERENCE AHEAD (S0 .25: -.30 at G_STAB 3). For the first-success role, .2-8.3 days brackets 1.
Same population caveat.

### What follows (proposals, not decisions)

1. **E10 stays "not settled for advice"** (row 109's wording), with the reason changed: it turns on the form of
   same-day repeats, not only on G_STAB's value. The disclosure: "depends on whether same-day repeats grow memory as
   inter-day reviews do; the sourced inter-day gain (FSRS, adult flashcards) reverses it, the sourced same-day gain
   does not exist in the model".
2. **Row 401's refit splits the rule**: an inter-day G_STAB (central 27-58, band 5-65, adult) and a same-day rule in
   FSRS-6's form (w17 .5425, w18 .0912, w19 .0658), read on the clock; then read E10 again. Until then no change to
   G_STAB 3.0 (it sits between the two sourced readings, which is a merged compromise, not a source).
3. **Grade the constants.yaml entries** (main session; pinned file not edited here): G_STAB source FSRS algorithm wiki
   and py-fsrs 6.3.3 with the locators above, read_level FULL for the software, quantity "e^w8 (11 - D), same-day rule
   separate", verdict "different form" rather than "outside range". S0: FSRS-6 w0-w3 (.21-8.3) for the first-success
   role; post-lapse .15-.6 for the feedback-floor role; flag "one constant, three roles".
4. **Articles received and read (the maintainer, 21 Nov, Denver).** Ye, Su & Cao (2022), *KDD '22*, doi:10.1145/3534678.3539081:
   eq. 12, p. 4387, prints h' = h (exp(3.81) d^-0.534 h^-0.127 (1 - p)^0.970 + 1), equal to the SSP-MMC code above, so
   the code is the paper's fit. Su, Ye, Nie, Cao & Chen (2023), *IEEE TKDE*, doi:10.1109/TKDE.2023.3251721 (accepted
   manuscript): DHP-HLR refit, eq. 18, p. 8, h' = h (e^3.25 d^-0.386 h^-0.147 (1 - p)^0.821 + 1), fitted to "220
   million review event logs ... from the online language-learning APP MaiMemo" (section 5.1.1, p. 7). Neither paper
   states the learners' ages in the pages read. The 2023 fit gives G_eq at h 1 day 29.7-46.8 (d 1), 15.9-25.1 (d 5),
   12.2-19.2 (d 10), 9.7-15.3 (d 18), about 7-37 at equal S; with the 2022 fit, about 7-46 (`out/row19/slot.json`,
   keys `TKDE2023_*`). The DHP range is now read at its source, and both fits lie above E10's crossover (about 5).

## Row 56: an age or task moderator of pretesting and potentiation (searched 22 Nov 2026)

**Verdict: one primary source gives an age moderator with a size (St. Hilaire et al. 2024). None gives one for ages
8-12 on maths, and the child studies that might were not readable here. Nothing is set from this, and no moderator was
built or run** (diag/row56_release_base.py, "A MODERATOR OF POTENTIATION"). Each DOI was resolved against Crossref on
22 Nov 2026, with the title and first author checked.

Read in full (text extracted from the PDF):

- **St. Hilaire, K. J., Chan, J. C. K., & Ahn, D. (2024).** Guessing as a learning intervention: A meta-analytic
  review of the prequestion effect. *Psychonomic Bulletin & Review*, 31, 411-441. doi:10.3758/s13423-023-02353-8.
  Read from the NSF public-access copy (par.nsf.gov/servlets/purl/10511812), which carries the journal pagination.
  It is a preregistered meta-analysis.
  - Specific effect (on the prequestioned material): g .54 [.42, .66], k 97. General effect (on other material): g .04
    [-.04, .11], k 91 (abstract, p. 411; Table 2, p. 429; Table 3, p. 430).
  - **Age group (Table 2, p. 429): adults g .62 [.50, .74], k 77; grade-school children g .22 [-.11, .56], k 20;
    QB 5.45, p .020.**
  - General effect by age (Table 3, p. 430): adults .02 [-.06, .10], k 73; children .11 [-.11, .33], k 18; p .403.
  - Control task (Table 2): against extended study time, B7's comparator, g .66 [.48, .83], k 17.
  - Guessing prequestions gave g .65, against .22 for read-only (p < .001).
  - The authors' caution (p. 427): "We caution against drawing strong conclusions from these results because of the
    borderline p value and the limited number of effect sizes (k = 20 for the specific effect and k = 18 for the general
    effect) in the grade school category". And on p. 435: the intervals for children "were quite large", and the larger
    specific effect for adults "was not robust".
  - The child category is not broken down by age or subject in the tables.
  - MISMATCH: prequestions on text or video, mostly with adults; "grade school" is not an age band. The outcome is the
    prequestioned material, as in B7's checks, which read the pretested components.
  - What it would give if the maintainer chose to use it (stated here, not done): the children's specific effect over the
    adults' is .22 / .62 = .355, as a multiplier on the potentiation gain (R56_POT × .355: .317 → .112). The children's
    interval [-.11, .56] crosses 0. A moderator built on it needs an amendment registered before its run.
- **Yu, L., Heng, J. T., Arden-Gardner, L. S., Ding, X. P., & Pan, S. C. (2025).** Prequestioning with feedback
  fosters learning in young children. *Learning and Instruction*, 100, 102187. doi:10.1016/j.learninstruc.2025.102187.
  - Design: ages 5-6 (Exp 1 n 44, M 5.8 years; Exp 2 n 43, M 5.3), within subjects, science passages read aloud, an
    immediate multiple-choice test. Exp 1 was preregistered.
  - Exp 1 (Section 2.2.2): prequestions with feedback 60% (SD 35), without feedback 45% (32), free drawing 36% (32).
    Without feedback against drawing: p .109.
  - Exp 2 (Section 3.2, p. 8), tested questions: with feedback 63% (35) against learning objectives 40% (27), d .82;
    without feedback 45% (38); feedback against no feedback d .61.
  - Exp 2, untested questions: feedback 39% (30) against control 51% (35), d -.42, p .124.
  - Reading: in young children the benefit needed the answer given at once. A failed attempt followed by a later
    reading, which is B7's case and the world rule's (pretest, then the lesson), showed none here. These children are
    younger than the 8-11 band.
- **Grimaldi, P. J., & Karpicke, J. D. (2012).** When and why do retrieval attempts enhance subsequent encoding?
  *Memory & Cognition*, 40, 505-513. doi:10.3758/s13421-011-0174-0.
  - 32 undergraduates (p. 507).
  - Exp 1 (p. 508, Fig. 1): related pairs, pretest .73 against no pretest .56 (d .94; ratio 1.30). Unrelated pairs,
    .24 against .24 (ratio 1.00). Interaction F(1, 30) = 7.67.
  - This is a TASK moderator with a size: potentiation appears where the guess can activate the target's neighbours,
    and none appears for arbitrary pairs (as in Kornell, Hays & Bjork 2009 Exp 2's trivia, ×1.00). Adults only.

Resolved but NOT READ (full text not reachable here, so their numbers are not used or guessed). **I need these
articles:**

- Carneiro, P., Lapa, A., & Finn, B. (2018). The effect of unsuccessful retrieval on children's subsequent learning.
  *Journal of Experimental Child Psychology*, 166, 400-420. doi:10.1016/j.jecp.2017.09.010.
  - From the abstract only (Europe PMC): weak-associate guessing with corrective feedback. Second and third graders
    (Exp 1) and kindergarten children benefited from unsuccessful retrieval (more correct, fewer errors); preschoolers
    did not.
  - It is the closest primary source to ages 8-9, and its sizes are not known here.
- de Lima, N. K., & Jaeger, A. (2020). The effects of prequestions versus postquestions on memory retention in
  children. *Journal of Applied Research in Memory and Cognition*, 9(4), 555-563. doi:10.1016/j.jarmac.2020.08.005.
  Secondary sources describe it as fourth and fifth graders with cloze prequestions on an encyclopaedic text; that
  description is unchecked.

### Row 56: the two child studies, received from the maintainer and read (22 Nov 2026)

Both read in full from the PDFs the maintainer supplied (raw files in a working copy only).

- **de Lima, N. K., & Jaeger, A. (2020).** The effects of prequestions versus postquestions on memory retention in
  children. *JARMAC*, 9(4), 555-563. doi:10.1016/j.jarmac.2020.08.005 (in-press pagination in the copy read). 4th and
  5th graders (Exp 1: n 27, mean age 10.72; Exp 2: n 100, mean age 9.62), within-subject, encyclopedic text, target
  words as word-stem prequestions answered before the second reading; tests 7 days later. Table 1: cued recall
  prequestion against restudy .35 vs .14 (Exp 1) and .41 vs .29 (Exp 2, SDs .19, .19); multiple choice .58 vs .43 and
  .72 vs .63. Exp 2 paired tests: cued recall t(99) 7.68, d .63; multiple choice t(99) 4.24, d .47. Postquestions beat
  prequestions on cued recall (d .24, Exp 2). **Prequestions with the answer then given help children aged 9-11 on
  facts at a week, at about the adult size** (St. Hilaire et al. 2024's adult g .62), not at the grade-school .22.
- **Carneiro, P., Lapa, A., & Finn, B. (2018).** The effect of unsuccessful retrieval on children's subsequent
  learning. *J Exp Child Psychol*, 166, 400-420. doi:10.1016/j.jecp.2017.09.010. Exp 1 (pp. 403-408): 23 second graders
  (mean 7.52 years), weak-associate guessing with feedback, final cued recall in the same session. Correct recall: guess
  .64 (SD .19) against correct study .47 (SD .20, p .02) and incorrect study .43 (p .01); F(2, 44) 6.55, partial eta
  squared .23. Exp 2: kindergarteners benefited (.75 vs .44, p .001), preschoolers did not (Age x Condition F(1, 56)
  6.03, p .02). **Failed guesses with feedback help children from about age 5, with KHB's direction.**

**What this changes.** The age-scaled form (St. Hilaire et al.'s x.355) is not supported for item-level prequestions at
ages 7-11: both child studies show adult-like benefits. The B8 conflict is better read as a TASK moderator. B8 is
productive failure (Sinha & Kapur 2021): solving problems before instruction, where children at grades 2-5 show no
benefit or a small cost. `world.R56_POT` currently marks any failed unassisted attempt on a component
(world.py, the `if R56_POT:` branch in the attempt loop), so PS-I's problem-solving failures are potentiated too. A
scoped form, applying R56_POT only to an item-level prequestion followed by the answer and not to problem solving
before instruction, is the candidate to register. Nothing built or run.

## Row 267: Pyc & Rawson 2009, retention by number of successful retrievals (read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, author's personal copy with journal pagination; not committed). The copy is the
article named: Pyc, M. A., & Rawson, K. A. (2009). Testing the retrieval effort hypothesis: Does greater difficulty
correctly recalling information lead to higher levels of memory? *Journal of Memory and Language*, 60(4), 437-447.
doi:10.1016/j.jml.2009.01.004.

- **Exp 1 design** (p. 439): 129 introductory-psychology undergraduates; 70 Swahili-English pairs. Study, then
  test-restudy practice until each item had been correctly recalled 1, 3, 5, 6, 7, 8 or 10 times (criterion within
  subjects, items assigned to criteria at random). A correct recall got no restudy; a failure got a 4 s restudy. The gap
  between an item's practice trials was short (6 items, about 1 min) or long (34 items, about 6 min), between subjects.
  Final cued recall after 25 min or 1 week, between subjects. Adults only.
- **Exp 1 results** (p. 440): ISI main effect, short M .30 (SE .02) against long M .54 (SE .03). Criterion
  F(5.28, 654.3) = 33.92; criterion x ISI x RI F = 3.87, p .001 (Table 1, p. 440).
- **Means by criterion are printed only in Fig. 1 (p. 440)**, so the values below are read off the figure (about +-.02):
  - long ISI, 1 week: about .13, .21, .33, .31, .38, .37, .36 at criteria 1, 3, 5, 6, 7, 8, 10. Against criterion 1
    that is about x1.6 at 3, x2.5 at 5 and x2.8 at 10;
  - long ISI, 25 min: about .61 at 1, .75 at 3, .80 at 5, .86 at 10;
  - short ISI, 25 min: about .39 at 1, .52-.62 from 3 on;
  - short ISI, 1 week: about .03-.07 at every criterion; 1 and 10 did not differ (a floor, p. 440).
- **Shape** (Table 2, p. 441): power beats linear at group level, R2 .821 / .944 / .951 against .562 / .820 / .824
  (short ISI-short RI, long-short, long-long); at the individual level .390 against .317, M_d .07 [.03, .11] (p. 440).
- **Exp 2** (pp. 441-443): 98 undergraduates, 25 min only, contracting against fixed ISI. Long ISI M .87 (SE .03) against
  short .62 (SE .02) (p. 443); power fits again (Table 2: e.g. long contracting .951 against linear .753). First-key-press
  latency falls with each correct recall (Fig. 2, p. 442). Final recall reached its asymptote earlier than the latency
  differences between groups appeared (p. 444).
- **Not reported:** any restudy-only, study-only or no-practice arm, so storage from a study or a failed retrieval
  relative to a success cannot be read; children; any delay other than 25 min and 1 week; a table of means.

For the model (row 267): at a week, recall keeps rising with successes spaced minutes apart up to about 5-7, with
diminishing returns (a power curve), and successes about 1 min apart leave almost nothing at a week however many there
are. The second fits the direction of G9 F1's (1 - R) factor. The first is a target curve for saturation, not a value for
G9_AR or R267_SAT_P: storage reaches retention through ret = exp(-t / (G9_T1 (1 + ss))), so the curve has to be matched
by a run.

## Row 267: Rawson & Dunlosky 2011, initial criterion and relearning (read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, journal copy; not committed). The copy is the article named: Rawson, K. A., &
Dunlosky, J. (2011). Optimizing schedules of retrieval practice for durable and efficient learning: How much is enough?
*Journal of Experimental Psychology: General*, 140(3), 283-302. doi:10.1037/a0023956.

Materials in all three experiments: key-term definitions from introductory psychology texts (Flesch-Kincaid grade
10.6-12.0), undergraduates, recall scored by the learner's own idea-unit judgements, and restudy of the definition after
every attempt (so every retrieval had feedback), practised to a criterion of correct recalls.
- **Exp 1** (pp. 287-290): 130 undergraduates, between subjects; criterion 1, 2, 3 or 4 correct recalls in Session 1;
  relearning to one correct recall in Session 2 (day 3) and Session 3 (M 39.6 days, SD 4.0).
  - Day 3 first-trial recall (Fig. 2, p. 289; read off the figure): about 54, 65, 72, 72 %. F(3, 109) = 4.54, partial
    eta2 .11. d: 1 v 2 .52, 1 v 3 .90, 1 v 4 .85; 2 v 3 .36, 2 v 4 .32; 3 v 4 t(53) = 0.11, n.s. Logarithmic fit R2 .95
    against linear .84 (p. 289).
  - Day 42, after one relearning session: 38.6, 36.6, 35.8, 39.9 % (Table 1, p. 290); F < 1.
- **Exp 2** (pp. 290-293): 68 undergraduates; criterion 1 or 3; one or three relearning sessions (days 3, 8, 10); final
  test about day 45.
  - Day 3: three successes against one, d .63 (p. 291).
  - Final cued recall: criterion 45 % against 49 %, d .15; three relearning sessions against one, 56 % against 38 %,
    d .65 (p. 292; Table 3, p. 293: 37.1 / 39.3 against 53.3 / 58.4). Unpractised baseline items about 10 % (Fig. 6).
- **Exp 3** (pp. 293-299): 335 undergraduates, 10 groups, criterion 1 or 3 x one to five relearning sessions a week apart.
  - Day 3: criterion 3 against 1, d .67 (p. 295).
  - One month (M 29.1 days): 34, 46, 55, 60, 63 % after one to five relearning sessions (p. 299); log fit R2 .998 against
    .949 (p. 296). Criterion 54.8 % against 48.4 %, d .27, not significant once baseline recall is a covariate (p. 296).
  - Four months (M 120 days): 30, 36, 40, 47, 48 % (p. 299); criterion 38.3 % against 33.4 %, n.s. with the covariate
    (p. 297). Baseline items about 10-14 % (Figs. 9-10).
- **Not reported:** a restudy-only or test-only arm (every attempt was followed by restudy), recall split by successful
  and failed attempts, children.

For the model (row 267): within one session, recall three days later grows from one success to three (d .90) and not
from three to four. That is saturation at about three successes, slower than the release base's (where one counted
success protects nearly as much as six), and it sits inside G9_F1_SESS's cap of 4. Across sessions on different days,
returns diminish on a log curve but keep coming (one to five sessions: 34 to 63 % at a month). A curve to match, not a
value for G9_AR.

## Row 267 and B1: Rowland 2014, moderators of the testing effect (re-read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, the online-first copy; not committed). The copy is the article named: Rowland, C. A.
(2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. *Psychological
Bulletin*, 140(6). doi:10.1037/a0037559. Page numbers are the online-first copy's printed pages, as in "B1 published
size" above, whose numbers this re-read confirms.

- **Overall** (p. 12): random effects g .50 [.42, .58], k 159, tau2 .21, I2 84.35. High-exposure set (feedback, or
  initial success above 75 %): g .66 [.56, .75], k 92.
- **Retention interval** (Table 1, p. 13): under 1 day .41 [.31, .51], k 103; 1 day or more .69 [.56, .81], k 56.
  Continuous: slope .083 (SE .027) per unit of log retention interval in minutes, Z 3.13 (Table 3, p. 16); .062
  (SE .029) in the high-exposure set (Table 4, p. 16). The base of the logarithm is not stated (p. 9), so the slope
  cannot be turned into a change per day.
- **Number of initial tests** (coded 1-5, p. 9): slope .010 (SE .034) [-.056, .076], Z .31 (Table 3, p. 16); .004
  (SE .035) in the high-exposure set (Table 4). No detectable growth of the testing-versus-restudy effect with the number
  of tests.
- **Feedback** (Table 1, p. 13): none .39 [.29, .49], k 107; feedback .73 [.61, .86], k 52. Feedback includes any later
  re-exposure (p. 10). Delayed feedback 1.38 (k 6) against immediate .66 (k 46), p .02 (p. 15).
- **Retrieval success without feedback** (Table 1, p. 13): initial success 50 % or less .03 [-.21, .27], k 17; 51-75 %
  .29 [.09, .49], k 31; above 75 % .56 [.42, .70], k 40.
- **Delay of 1 day or more, Appendix B (Table B1, p. 31)**, k 56:
  - **feedback .85 [.67, 1.03], k 27; no feedback .53 [.36, .70], k 29** (QB 6.16, p < .05);
  - without feedback by initial success: 50 % or less .26 [.01, .52], k 7; 51-75 % .61 [.17, 1.15], k 9; above 75 % .57
    [.28, .86], k 8;
  - sample source: college .72 [.56, .87], k 45; other .58 [.41, .74], k 11.
- **Age:** not reported. "Other" samples pool Internet, older-adult, high-school and younger samples (p. 9); the full-set
  value is .59 [.40, .77], k 23 (Table 1). The text says only that preliminary evidence shows reliable effects in
  children (p. 14).
- **Forgetting rates by arm:** not reported. The review cites Wheeler, Ewers & Buonanno 2003 for faster forgetting after
  restudy (p. 18) and gives no rate.

For B1 (retrieval minus restudy at 7 days): the delay-matched value stays .69 [.56, .81] (Table 1). Split by feedback at
a delay of a day or more it is .85 with feedback and .53 without (Table B1). Which applies depends on whether B1's
retrieval arm counts as feedback: on the release base the item path has none (R18_FB off), but a failed attempt still
teaches the component (FAIL_LEARN). Rowland gives no number for children. For G9: the testing effect does not grow with
the number of tests, and test arms whose retrievals mostly failed, without feedback, end close to restudy (.03 overall,
.26 at a day or more). Both are checks on the storage rule's shape, not values for G9_AR or G9_AS.

## Row 267 and B1: Adesope, Trevisan & Sundararajan 2017, moderators of practice testing (re-read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, journal copy; not committed). The copy is the article named: Adesope, O. O., Trevisan,
D. A., & Sundararajan, N. (2017). Rethinking the use of tests: A meta-analysis of practice testing. *Review of
Educational Research*, 87(3), 659-701. doi:10.3102/0034654316689306. It confirms every number in "Row 176 ... Adesope"
above; additions below. All moderator analyses are fixed effects (p. 671), and the moderator rows compare testing with
every comparison condition (restudy, filler or none), not with restudy alone.

- **Overall** (Table 1, p. 672): fixed .61 [.58, .65], random .70 [.63, .78], k 272, N 15,427; against restudying or
  rereading .51 [.47, .55], k 195.
- **Number of practice tests** (Table 2, p. 675): one .70 [.66, .74], k 165; two or more .51 [.46, .56], k 100;
  self-paced .31 [.12, .51], k 4; QB 36.06. The authors discuss it beside timing (p. 685) and give no dose-response; the
  split is not adjusted for comparison condition or delay.
- **Feedback** (Table 2, p. 675): none .60 [.56, .65], k 153; feedback (corrective, or re-exposure to the material,
  p. 665) .63 [.58, .68], k 119; QB .46, not significant. Re-exposure was usually balanced across the tested and
  untested arms (p. 685). Feedback type and timing were not coded (p. 686).
- **Retention interval** (Table 4, p. 679): under 1 day .56 [.51, .62], k 117; 1-6 days .82 [.75, .90], k 58; 7-42 days
  .69 [.62, .76], k 52; QB 69.07.
- **Educational level** (Table 3, pp. 677-678): primary (grades 1-6) .64 [.45, .83], k 10, N 480; secondary (7-12) .83
  [.71, .94], k 19; postsecondary .60 [.57, .64], k 228; QB 50.50 (only secondary against postsecondary differed, p. 676).
- **Not reported:** age within primary; any cross of level with delay or feedback; number of tests by delay; storage or
  forgetting by arm.

For B1: the on-age value (.64, k 10) and the 7-42 day value (.69) are both near Rowland's delay-matched .69. Adesope finds
no feedback effect where Rowland's delayed subset does (.85 against .53). For G9: no source here for AR, AS or T1; the
number-of-tests split is confounded and is not a dose curve.

## Row 245 (SA1): Ginns 2006, split attention (re-read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, the accepted manuscript; not committed). The copy is the article named: Ginns, P.
(2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. *Learning and
Instruction*, 16(6), 511-525. doi:10.1016/j.learninstruc.2006.10.001. The PDF's metadata title reads "Integration Aids
Learning: A Meta-Analysis of the Split Attention Effect"; its title page carries the published title and reference.
Page numbers are the manuscript's. Every number in "Row 196" above is confirmed; additions below.

- **What SA1's .78 is.** work queue rows 206 and 245, `ontology/claims.yaml` (split-attention-high-interactivity-ginns-2006)
  and `known_answers.py` cite Ginns 2006, high element interactivity: **d .78 [.69, .87], k 43 (Table 2, p. 32; p. 16).
  Verified.** d is the bias-corrected standardised mean difference (p. 11), pooled by random effects (pp. 14-15).
- **Contiguity** (p. 16; Table 2): spatial .72 [.61, .82], k 37; temporal .78 [.63, .92], k 13; z .63, p .526.
- **Element interactivity** (p. 16): high .78 against low .28 [-.03, .58], k 7; z 3.09, p .002. Low-interactivity tasks
  had 1-3 interacting elements, high 4-9 (p. 13); low studies had about 10 per condition (p. 18). Where a study tested
  both, the low result was kept (p. 13).
- **Learner expertise:** not coded. Every result came from novices with enough prior knowledge to learn the material
  (p. 19), which Ginns names as the main limitation.
- **Age / educational level** (Table 2): senior primary 1.02 [.41, 1.63], k 2; junior high .67 [.41, .93], k 7; senior
  high and technical college .79 [.56, 1.01], k 11; adult .73 [.63, .83], k 30; no pairwise differences (p. 16).
- **Delayed against immediate test: not coded and not reported.** Table 1 names a delay for three temporal-contiguity
  effects only (Baggett 1984 zero-delay .65 and 7-day .50; Baggett & Ehrenfeucht 1983 7-day .27; adults, films;
  pp. 29-30). So claims.yaml's "horizon: mostly immediate" is not printed in Ginns.
- **Mwangi & Sweller Exp 2 in Table 1 (p. 29) is d 1.32, coded "similar test", "junior primary".** That is the delayed
  similar-problems contrast with the small-sample correction (Mwangi & Sweller's Table 3 gives d 1.36, g 1.31; below).
  Table 2's "senior primary" k 2 holds it and Bobis et al. 1993 Exp 4 (.67).
  - **Corrected 27 Nov 2026** (re-read from the manuscript; out/audit/source-flags-wiki-batches-2026-11-27.md): Table 1
    codes only Bobis et al. 1993 Exp 4 "senior primary"; Mwangi & Sweller Exp 2 is coded "junior primary", a level the
    method (p. 13) and Table 2 do not have. Which two effects make Table 2's senior-primary k 2 is not printed, so the
    pair above is an inference. No target or known answer reads the 1.02.
- **Outcome type** (Table 2): transfer .80 [.67, .92], k 29; similar .65 [.53, .78], k 17; time to solution 1.09
  [.56, 1.62], k 3. Field: mathematics .88 [.71, 1.06], k 11.

For SA1: .78 is the high-interactivity pool over every age, outcome and delay, and it is sourced as stated. Ginns gives no
delayed-test or expertise moderator, so the delay and the age have to come from Mwangi & Sweller.

## Row 245 (SA1): Mwangi & Sweller 1998, the children's experiments (re-read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, JSTOR copy with journal pagination; not committed). The copy is the article named:
Mwangi, W., & Sweller, J. (1998). Learning to solve compare word problems: The effect of example format and generating
self-explanations. *Cognition and Instruction*, 16(2), 173-199. doi:10.1207/s1532690xci1602_2. Every number in "Row 196"
above is confirmed; additions below. d is computed from the printed means and SDs with the pooled SD; g adds the
small-sample correction; SE is the large-sample SE of d.

- **Exp 1** (pp. 176-179) is not a split-attention contrast: worked examples (integrated, with a diagram) against
  conventional problem solving. 18 Year 3 children, Sydney public school, M 9 years 9 months, randomly assigned. Correct
  solutions did not differ (acquisition t(16) = 0.34; test means equal, 2.78); the problem-solving group made more
  incorrect attempts (acquisition t(16) = 1.75; test t(16) = 1.95) (Table 1, p. 178).
- **Exp 2** (pp. 179-183): 27 Year 3 children, M 9 years 3 months, integrated n 14 against split n 13, randomly assigned;
  every child self-explained each example; inconsistent-language two-step compare problems; delayed test 10 days after
  acquisition (p. 181).
  - Acquisition correct 2.43 (.94) against 1.39 (1.19): d .97, g .94, t(25) = 2.54 (Table 2, p. 181; p. 182).
  - Immediate test correct 2.43 (1.09) against 2.15 (.80): d .29, t(25) = 0.74, n.s.
  - **Delayed similar correct 2.64 (.63) against 1.54 (.97): d 1.36 (SE .43), g 1.31; t(25) = 3.54** (Table 3, p. 183;
    p. 182). Solution times F(1, 25) = 13.06.
  - Delayed transfer correct 1.57 (.76) against 1.54 (.66): d .04; t(25) = 0.12.
- **Exp 3** (pp. 188-193): 48 Year 4 children, M 9 years 11 months, 2 (format) x 2 (self-explanation), 12 a cell; the
  no-explanation groups were given study time set from Exp 2's mean of 84 s per explanation (p. 189). The delay is not
  stated; tasks and procedures were the same as Exp 2's (p. 189). Format affected only immediate-test incorrect attempts,
  F(1, 44) = 6.17; no format x self-explanation interaction, F(1, 44) = 0.01 (p. 191). From Table 11 (p. 192):
  - without self-explanation: acquisition d .44, immediate .88, **delayed similar .43 (SE .41)**, transfer .22;
  - with self-explanation (Exp 2's procedure): acquisition .07, immediate .10, **delayed similar -.34 (SE .41)**,
    transfer .00.
- **Pooled on-age delayed similar (inverse variance, computed here; none is printed):**
  - Exp 2 + Exp 3 without self-explanation (the 17 Nov choice): d .88 (SE .30);
  - Exp 2 + Exp 3 with self-explanation (both arms self-explained, the procedure SA1 copies): d .47 (SE .30);
  - all three: d .46 (SE .24).
- **Not reported:** change between the immediate and delayed tests within a child; ages outside 9-10; learner expertise
  beyond school year.

For SA1 (integrated minus split, near items, 10 days, ages 9-10): Ginns's .78 lies inside every on-age reading. The
on-age delayed size depends on which Exp 3 arm is pooled with Exp 2, .47 or .88, each with SE .30, and the one arm that
repeats Exp 2's procedure reversed. A judgement for the maintainer; nothing is changed here.

## Row 401: Gais, Lucas & Born 2006, sleep soon after learning against wake first (read 22 Nov 2026)

Supplied by the maintainer on 22 Nov (PDF, publisher's copy downloaded from learnmem.cshlp.org with a cover page and journal
pagination; not committed). The copy is the article named: Gais, S., Lucas, B., & Born, J. (2006). Sleep after learning
aids memory recall. *Learning & Memory*, 13(3), 259-262. doi:10.1101/lm.132106 (Crossref match on title, authors,
volume, issue and pages). A Brief Communication; read in full (pp. 259-262). Scores below are words out of the 20
scored pairs: each list held 24 pairs, and the first two and last two were excluded (p. 259), leaving 10 dissimilar
nouns, 5 cognate nouns and 5 verbs. Points are computed here as words / 20 x 100 from the printed means; the paper
prints no percentage-point values.

- **Exp 1 design** (p. 259; Fig. 1A, p. 260): 12 American high-school students, age 17.4 +- 0.2 years (mean +- SEM), 6
  male, native English speakers with no German; within subject, all four conditions, **run in the order presented**
  (not counterbalanced, p. 259). Each occasion: one of four 24-pair English-German lists on a sheet, **10 min** to learn
  it, an immediate written test, then a retest 24 h or 36 h later at 8 a.m. or 8 p.m. Learning at **8 a.m.** (sleep
  about 15 h later) or **8 p.m.** (sleep about 3 h later). Every interval contains one night of sleep; none is a
  wake-only interval. Sleep logs: 7.4 h (SD 0.6) (p. 260). No alcohol or caffeine on experiment days.
- **Exp 1 results** (Table 1, p. 260; mean +- SEM, words; points computed):

| Cond. | Learn -> retest | Interval | Learning to sleep | At learning | At retest | Change (words) | Change (points) |
|---|---|---|---|---|---|---|---|
| I | 8 a.m. -> 8 p.m. | 36 h | 15 h | 16.2 +- 1.1 | 14.1 +- 1.1 | -2.1 +- 0.9 | -10.5 |
| II | 8 p.m. -> 8 a.m. | 36 h | 3 h | 17.3 +- 1.1 | 16.8 +- 1.3 | -0.5 +- 0.4 | -2.5 |
| III | 8 p.m. -> 8 p.m. | 24 h | 3 h | 15.2 +- 1.4 | 14.5 +- 1.4 | -0.7 +- 0.6 | -3.5 |
| IV | 8 a.m. -> 8 a.m. | 24 h | 15 h | 16.1 +- 1.4 | 14.0 +- 1.9 | -2.1 +- 0.7 | -10.5 |

  - Time of learning (morning against evening): **F(1, 11) = 9.8, P < 0.01** (p. 260; Fig. 2A, p. 261). Fig. 2A plots
    average individual percent forgetting: about 15% after morning learning against about 2% after evening learning
    (fig. read-off, about +-1).
  - Interval, 24 h against 36 h: F(1, 11) = 0.2, P = 0.65 (Fig. 2B). Conditions I and IV both lose 2.1 words; II and
    III lose 0.5 and 0.7.
  - Time of recall: 10.2 +- 4.4% forgetting at a morning recall against 6.9 +- 3.8% at an evening recall,
    F(1, 11) = 0.2, P = 0.65 (p. 260; Fig. 2C).
  - Initial learning did not differ (F(3, 33) = 2.5, P > 0.05); list difficulty at pre-test did not differ
    (F(3, 92) = 0.82, P = 0.49). Initial learning was 76-87% of the 20 scored pairs.
  - Computed: sleep within 3 h (II, III) loses 3.0 points on average, wake first (I, IV) 10.5 points: **a +7.5-point
    timing difference** (24 h alone +7.0, III against IV; 36 h alone +8.0, II against I). Within-subject
    d_z = sqrt(F / n) = **.90** for the time-of-learning contrast (on percent forgetting; not a between-group g).
- **Exp 2 design** (p. 260; Fig. 1B): 14 male high-school students, age 18.1 +- 0.2 years, tested twice, randomised and
  counterbalanced. Learning at 8 p.m., immediate test, then either a night's sleep or a night of supervised sleep
  deprivation (TV and games, no reading), home at 6 a.m. Sleep: 7.4 +- 0.3 h and 7.5 +- 0.2 h on nights 1 and 2 in the
  sleep condition; 5.6 +- 0.6 h by day and 7.6 +- 0.6 h the next night after deprivation. Retest at 48 h, 8 p.m.
  Table 1 lists learning-to-sleep as 3 h against 10 h.
- **Exp 2 results** (Table 1, p. 260; Fig. 2D, p. 261): sleep 15.6 +- 1.1 -> 15.4 +- 1.2, change -0.2 +- 0.6 words
  (-1.0 point); deprivation 15.9 +- 1.2 -> 14.1 +- 1.7, change -1.8 +- 0.6 (-9.0 points). **F(1, 13) = 7.1, P < 0.05**;
  initial learning F(1, 13) = 0.2, P > 0.65. Fig. 2D: about 0.5% against 16% forgetting (fig. read-off). Computed:
  +8.0 points; d_z = .71.
- **Not reported:** SDs (only SEMs); any effect size; the within-subject correlation (so no between-group d or g can be
  computed); any interval without sleep, so no sleep-against-wake difference over a matched waking interval; the loss
  before sleep separated from the loss after it; ages under 17; delays beyond 48 h; Exp 1's order effects (fixed order);
  exact P for the significant contrasts.

**For row 401.**
- **WD_SL_KEEP.** With keep 0 (central), the model reads sleep-first and wake-first learning the same at 24 h
  (ROW401-TIME-WITHIN-DAY.md). Gais reads them differently: at a fixed 24 h with one night in each, wake-first loses
  10.5 points and sleep-first 3.5 (III against IV), and the gap holds at 36 h. **This is the keep = 1 direction and
  contradicts keep = 0's prediction of no difference.** The confound the authors name (time of day at learning, p. 261)
  is answered by Exp 2, where learning time is fixed and deprivation (sleep 10 h after learning) loses 8 points more.
  Gais gives no value for keep: keep scales an age excess in the model, so +7 to +8 points at 24-48 h is a known answer
  a run would have to reproduce, not a setting read off the paper. Students aged 17-18, n 12 and 14.
- **Size of the sleep benefit against +2 to +13.** Not sized by Gais: every arm sleeps. Its +7.5 points (Exp 1) and +8.0
  (Exp 2) are **timing** contrasts (sleep within 3 h against after 10-15 h awake), inside the band but not the band's
  quantity. Its d_z .90 and .71 are within-subject and not comparable with the g band .15-.55.
- **Stabilisation (kappa).** An extra 12 h awake after the night costs about nothing (I = IV at -2.1 words; II -0.5
  against III -0.7; F(1, 11) = 0.2). That fits post-sleep waking decay well below pre-sleep decay, but with no wake-only
  interval the ratio cannot be computed, so kappa stays sized by Payne alone.
- **The 12-hour waking loss.** Gais's largest loss, 15 h awake then a night (and 0 or 12 h more awake), is 10.5 points
  (13% of words learned). That bounds its waking loss before sleep from above, and the model's 38.5 points over 12 h
  awake is about 3.7 times it. It moves the sources' range from about -7 to about -10 points at most, with a night
  included, and gives no sourced short-gap curve.

## Row 401: the linked isiarticles copy (No. 71583), not fetched (22 Nov 2026)

Link supplied by the maintainer on 22 Nov:
`https://web.archive.org/web/20231204004610if_/https://isiarticles.com/bundles/Article/pre/pdf/71583.pdf`.

- **Not fetched.** Every request to web.archive.org was refused by this session's network proxy (connection closed
  mid-exchange; six attempts by curl, and WebFetch cannot reach the host). The original host now redirects to a parked
  page (`/lander`). The Wayback availability API (archive.org, reachable) lists a snapshot of that URL at
  20231204004610 with status 200, so the file exists in the archive; its content was not seen.
- **Most likely identity, not confirmed from its first page:** Backhaus, J., Hoeckesfeld, R., Born, J., Hohagen, F., &
  Junghanns, K. (2008). Immediate as well as delayed post learning sleep but not wakefulness enhances declarative memory
  consolidation in children. *Neurobiology of Learning and Memory*, 89(1), 76-80. doi:10.1016/j.nlm.2007.08.010. Basis:
  the upload the maintainer supplied on 21 Nov carries the same isiarticles number, its PDF metadata name
  ISIArticles.com as creator with that title, and its first page is Backhaus et al. 2008.
- **Version:** the path's `/pre/` is isiarticles' preview. The 21 Nov upload with the same number is three pages:
  journal pp. 76-77 and a vendor advert. If the archived file is that preview, it holds no results (pp. 78-80), so
  **nothing new for row 401, and nothing for row 188 or row 267**: the immediate-against-delayed sleep sizes in ages
  9-12 remain unread. Whether the archived file is byte-identical to the upload could not be checked.
- **Still needed:** Backhaus et al. 2008, journal pp. 78-80, from the publisher.

## Row 401: Rubin & Wenzel 1996, the shape of short-delay forgetting (read 22 Nov 2026)

Linked by the maintainer on 22 Nov (not uploaded): `https://users.cs.northwestern.edu/~paritosh/papers/KIP/100YearsOfForgetting.pdf`,
fetched 22 Nov into an empty scratch folder (SHA-256..., 2,941,831 bytes; not committed). The copy is the
published version: a 27-page scan with the journal's pagination (pp. 734-760) and its 1996 APA copyright line. Rubin, D. C.,
& Wenzel, A. E. (1996). One hundred years of forgetting: A quantitative description of retention. *Psychological Review*,
103(4), 734-760. doi:10.1037/0033-295X.103.4.734 (Crossref match on title, authors, volume, issue and pages). Read in full
from its OCR layer; Tables 3, 4 and 10 were read from page images.

- **Design** (abstract, p. 734; p. 740): 210 published data sets (amount remembered against time, 5 or more points, r
  >= .90 for at least one function), each fitted to 105 two-parameter functions by least squares on untransformed data.
- **Winners:** logarithmic, power, exponential in sqrt t (EP), hyperbola in sqrt t (HP); "difficult to distinguish" (p.
  734). The logarithmic is in the best 10 in 109 of 210 data sets (chance 20, SD 4.25; p. 750) and beats the power over
  205 data sets, t(204) 3.20, +1.5% variance (p. 753).
- **Mean r^2** without autobiographical memory (Table 10, p. 751): linear .69, hyperbolic .83, exponential .79,
  logarithmic .87, power .86, EP .87, HP .88, best .95. Recall data sets (Table 4, p. 745): .71, .89, .86, .89, .88, .91,
  .90, best .96.
- **Parameters:** only the logarithmic slope m is printed (unit-free in time, p. 753); some rows print it on a 0-1 scale
  against a percent range. The raw points are not printed (p. 740, footnote). Free exponent c of .1-.9 in EP and HP: no
  clear pattern, c < .5 slightly better for EP (p. 754).
- **Nearest data sets** (Table 4, p. 744; all adults or students): Luh 1922 (graduate students, serial or anticipation
  recall, 20 min-48 h, 5 points) log r^2 .96-.99, m 10-13 points per e-fold; Runquist 1983 (undergraduates, cued recall,
  20 min-21 d, 6 points) r^2 .65-.95, m 6.9-11; Fioravanti & Di Cesare 1992 (adults, serial recall, 5 min-48 h) 97-68%,
  log .69 against EP .92; Staats et al. 1970 and Burtt & Dobell 1925 (cued recall, 5 min-4 w) 2.6-4.7 per e-fold. The only
  children's data set is recognition (Spitzer 1939, Table 3, p. 743: 5 min-63 d, 52-42% and 52-25%).
- **First 12-24 h:** no 12-hour point is printed. Under the logarithmic form 20 min to 12 h is 3.6 e-folds, so the Luh
  and Runquist slopes imply about 25-47 points (computed here; an interpolation).
- **Age:** retention is "not affected by age over the range of ages tested" once initial learning is equated (p. 738);
  under the logarithm the slope rises with initial learning, not age (p. 753).
- **Sleep or time of day:** not mentioned (all 27 pages searched). All time scales are clock time, so curves past a few
  hours contain nights. "How the time is filled is what matters" (p. 736).
- **Not reported:** any fitted EP, HP or power parameters; intercepts; per-point values; anything on sleep, waking time
  or school-age recall.

**For row 401** (diag/CLOCK-SLEEP-MECHANISM.md). R&W fix the form of short-delay loss (front-loaded; roughly equal loss
per equal time ratio), not its size for criterion-learned pairs: their list-recall slopes imply 25-47 points over 12 h,
against -10.5 to +4 in the sleep sources. They cannot discriminate forms in waking time. With a pure freeze at sleep
onset, EP and HP cannot fit Gais's timing gap (the 3 h / 15 h loss ratio cannot fall below .45 against Gais's .32), so the
note's recommended candidate uses an exponential in waking hours fitted to Gais; in clock time that candidate reads as
logarithmic or power (r^2 .89) rather than exponential (.48), in line with R&W's ranking. No constant is set from R&W.

## Rows 55 and 188: Kalyuga, Chandler, Tuovinen & Sweller 2001, re-read for the mechanism (22 Nov 2026)

Supplied by the maintainer on 22 Nov (not committed). The copy is the
article named: Kalyuga, S., Chandler, P., Tuovinen, J., & Sweller, J. (2001). When problem solving is superior to
studying worked examples. *Journal of Educational Psychology*, 93(3), 579-588. doi:10.1037/0022-0663.93.3.579. It is
a scan of the printed journal, pp. 579-588, with the APA copyright line, and was read from the page images in full.
This confirms every number in "B6 sizes" (17 Nov) and adds the following. The use is in `diag/WORKED-EXAMPLE-MECHANISM.md`.

- **Participants** (p. 581): 24 trade apprentices from two Australian manufacturing companies. All had at least Year 10
  and had completed a month or two of their first-year trade course. They knew simple electrical diagrams and basic
  algebra, and had no training in relay circuits or PLC programming. **Ages and sex are not reported.** n 12 per group
  in both experiments. Exp 2 re-randomised the same 24 apprentices (p. 585).
- **Expertise measure:** none per learner. Expertise is the stage: about 1-hour training sessions between stages a week
  apart (Fig. 1, p. 582), with 15, 15, 18 and 18 example-problem pairs in Exp 1's four sessions (pp. 582-583) and 18 in
  each of Exp 2's (p. 585). The average test score marks the level: Exp 1 5.6 of 12, Exp 2 9.6, and 9.8 at Exp 2
  stage 1 (p. 587).
- **Conditions** (pp. 581, 585):
  - Exp 1: 12 worked examples, each followed by a problem, against 24 problems. Exp 2: 23 + 23 against 46 at stage 1
    and 12 + 12 against 24 at stage 2.
  - The problems in the worked arm were the even-numbered circuits, identical to the problem arm's.
  - Problem arm: three attempts of up to 3 min each, then the correct program was shown.
  - Examples were self-paced, with program lines placed beside the circuit elements to avoid split attention.
- **Test timing:** a 12-item test in the same session as each stage's instruction (pp. 581-586). Nothing later.
- **Effect by stage** (ds from Table 1, p. 583, and Table 2, p. 586; pooled SD; Hedges' g in brackets):

  | Stage | Score, worked (SD) | Score, problem (SD) | d (g) | Simple effect |
  |---|---|---|---|---|
  | Exp 1 stage 1 | 5.9 (3.5) | 3.8 (3.4) | +.609 (+.588) | F(1, 22) 2.41, n.s. |
  | Exp 1 stage 2 | 7.3 (4.0) | 3.7 (3.4) | +.970 (+.936) | F(1, 22) 5.85, p < .05 |
  | Exp 1 stage 3 | 6.3 (4.0) | 5.4 (3.5) | +.239 (+.231) | F(1, 22) .30, n.s. |
  | Exp 2 stage 1 | 9.4 (3.1) | 10.2 (2.3) | -.293 (-.283) | F(1, 22) .46, n.s. |
  | Exp 2 stage 2 | 8.2 (3.2) | 10.6 (1.7) | -.937 (-.904) | F(1, 22) 5.26, p < .05 |

  Interactions: Exp 1 group x stage on scores F(2, 44) 4.21, p < .05 (p. 584); Exp 2 F(1, 22) 4.52, p < .05 (p. 586).
- **Instruction time** (s, worked against problem): Exp 1 1,357 against 2,364, 1,426 against 1,963, and 1,714
  against 2,129 (ratios .574, .726, .805); Exp 2 1,978 against 2,364 and 1,184 against 1,695 (ratios .837, .699).
  Main effects: F(1, 21) 8.17, p < .01 (p. 584); F(1, 21) 4.50, p < .05 (p. 586).
- **Mental-load rating** (9-point scale; worked against problem):
  - Exp 1: 3.9 against 5.4, 3.9 against 6.2, and 4.5 against 5.3 (ds -.69, -1.15, -.40);
  - Exp 2: 5.2 against 4.5 and 5.0 against 3.7 (ds +.37, +.71);
  - the rating interaction was not significant in either experiment: F(2, 44) 2.44 (p. 584); F(1, 22) 1.19 (p. 586).
- **Failed test attempts** (worked against problem): Exp 1 16.3 against 23.3, 14.8 against 24.8, and 17.2 against
  17.8; Exp 2 5.3 against 6.7, and 9.6 against 4.0.
  - Exp 2 stage 2 simple effect: F(1, 22) 4.37, p < .05.
  - Interaction: Exp 1 F(2, 44) 5.93, p < .01; Exp 2 F(1, 22) 9.01, p < .01.
- **Mechanism the authors give:**
  - redundancy: "processing redundant components is likely to increase working memory load" (p. 587); for experts,
    "analyzing a worked example might impose an unnecessary cognitive load" (p. 587);
  - for novices, means-ends search overloads working memory (pp. 579-580, 587);
  - instruction time is rejected as the cause, because the problem arm also had more time in Exp 1 and did worse
    early (p. 587);
  - they predicted a redundancy effect from partially constructed schemas (p. 580).
- **Not reported:** ages; any delayed test; per-learner prior knowledge; effect sizes (computed here); any account of
  forgetting.

For B6, the worked arm B6 runs (assist share 1.0, all examples) is not Kalyuga's (examples alternating with problems),
and B6 checks at 7 days where Kalyuga tested in the session.

## Rows 55 and 188: Kalyuga, Ayres, Chandler & Sweller 2003, re-read (22 Nov 2026)

Supplied by the maintainer on 22 Nov (not committed). The copy is
the article named: Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect.
*Educational Psychologist*, 38(1), 23-31. doi:10.1207/S15326985EP3801_4. It is the publisher's typeset pages 23-31
(Lawrence Erlbaum) from a database, with a final copyright-notice page. Read in full. This confirms "B6_reversal:
Kalyuga, Ayres, Chandler & Sweller 2003" (17 Nov).

- **Account of the reversal:**
  - experts bring schemas that give full guidance;
  - instruction that also guides creates "an overlap between the schema-based and the redundant instruction-based
    components of guidance";
  - "Cross-referencing and integration of related redundant components will require additional working memory
    resources", and this load arises "even if a learner recognizes the instructional materials to be redundant",
    because "Redundant information is frequently difficult to ignore" (p. 24).
  - For worked examples: "When a problem can be solved relatively effortlessly, analyzing a redundant worked example
    and integrating it with previously acquired schemas in working memory may impose a greater cognitive load than
    problem solving", once a means-ends search is not needed "due to partially, or even fully, constructed schemas"
    (p. 27).
- **Studies listed, with sizes:** none. The review prints no effect size, mean or test statistic. It describes
  directions:
  - split attention against redundancy: Kalyuga, Chandler & Sweller 1998; Yeung, Jin & Sweller 1998 (p. 25);
  - text coherence: McNamara et al. 1996 (pp. 25-26);
  - modality against redundancy: Kalyuga, Chandler & Sweller 2000 (p. 26);
  - worked examples against problems: Kalyuga, Chandler, Tuovinen & Sweller 2001 (p. 27);
  - worked examples against exploration: Tuovinen & Sweller 1999, no difference for students familiar with databases
    (p. 27); Kalyuga, Chandler & Sweller 2001, the advantage disappears after training (p. 27);
  - fading: Renkl 1997; Renkl, Atkinson & Maier 2000; Renkl et al. 2002 (p. 27);
  - isolated against interacting elements: Pollock et al. 2002, no full reversal, the effect is eliminated (p. 28);
  - imagination: Cooper et al. 2001, a reversal (pp. 28-29).
- **Where the crossover falls:** not stated. The effect "can first disappear and then reverse" with experience
  (p. 23).
- **What drives it:** the overlap of schema-based and instruction-based guidance, which costs working memory to
  integrate (pp. 24, 29). Mental-load ratings are cited as support, without values (pp. 25-26).
- **Not reported:** any number; ages of any sample (the reviewed work is trainees, adults and secondary students);
  delays.

## Rows 55, 188 and 213: Barbieri, Miller-Cotto, Clerjuste & Chawla 2023 (read 22 Nov 2026)

Linked by the maintainer on 22 Nov:
<https://www.danamillercotto.com/uploads/4/7/7/2/47725475/barbieri_et_al__2023__we_meta-analysis.pdf>. It was fetched
with curl (HTTP 200, 1,154,449 bytes, SHA-256...) into a scratch folder and not committed.
- **Identity.** The copy is the article named: Barbieri, C. A., Miller-Cotto, D., Clerjuste, S. N., & Chawla, K.
  (2023). A meta-analysis of the worked examples effect on mathematics performance. *Educational Psychology Review*,
  35, article 11. doi:10.1007/s10648-023-09745-1.
- **Version.** It is the publisher's typeset version of record (Springer; pages "1 of 33" to "33 of 33"), accepted
  13 January 2023, posted on the second author's site. Read in full. Page numbers below are the article's own.

- **Sample.** 8,033 abstracts screened (abstract). Included: 43 articles, 55 studies and 181 effect sizes; 53 studies
  randomised and 2 quasi-experimental (p. 18).
  - Grades: elementary to adult, with "only five studies conducted at the elementary school level" (p. 18). Most
    studies are middle school or older, mostly in algebra or geometry.
  - The control is any condition without worked examples, "business-as-usual control or problem-solving control"
    (p. 9).
  - In Table 1 (pp. 14-17), 29 of 43 articles pair examples with practice problems (PP) and 14 give examples alone
    (WE) (counted here).
- **Overall** (p. 19): g .48, 95% CI [.36, .60], p .01, tau2 .5854, I2 93.72% (RVE random effects).
  - Effect sizes range from -.88 to 4.66: 38 negative, 4 zero and 139 positive.
  - Egger's intercept B -.45, z 5.87, 95% CI [-.78, -.12]. Trim and fill gives g .44, SE .06, 95% CI [.32, .56]
    (p. 19). Fail-safe N 13,915 (p. 21).
- **Moderators** (Table 2, p. 22; meta-regression coefficients with SE and p; **no CIs are printed**; counts are effect
  sizes, not studies):
  - correct examples against incorrect (alone or with correct): beta .26, SE .10, p .027 (139 against 14 + 28 ES,
    p. 21);
  - self-explanation prompts: beta -.24, SE .11, p .042 (57 against 124 ES, p. 21);
  - used for practice against initial skill acquisition: beta -.15, SE .16, p .378 (82 against 99 ES, pp. 21-22).
  - The authors call all three descriptive, not causal: between-study, and none manipulated timing (p. 25).
- **Prior knowledge** (pp. 22-23; descriptive only, no estimate). A pretest was given for 45% of effect sizes (p. 8).
  - Of 12 articles testing aptitude-by-treatment interactions, 2 found no significant interaction.
  - 4 found no variation by prior knowledge, 3 found benefits for high prior knowledge, and 5 found benefits for low
    prior knowledge. All 5 used incorrect examples.
  - The authors find this "in no way conclusive" (p. 23).
- **Fading:** 6 articles had faded conditions (p. 18). They were planned as a separate type, then collapsed for lack of
  studies (p. 25). From two studies, faded examples do not seem to vary by prior knowledge (p. 26).
- **Not reported:**
  - test delay: Table 1 has no timing column, and no delayed or immediate split was coded;
  - grade or age as a moderator;
  - the comparison condition (problem solving against business as usual) as a moderator;
  - dosage, which most articles did not report (p. 27);
  - any subgroup estimate for the five elementary studies;
  - CIs or k (studies) for the moderators.

For row 213, Barbieri 2023 does not give a delay moderator, and the on-age (8-11) delayed estimate is still missing.
For B6, the overall g .48 is mostly secondary and post-secondary, measured on unspecified delays, and pooled over both
comparison types. It is not a size for B6_novice (bottom tercile, 7 days, ages 8-11). For row 188, the review gives no
expertise-reversal size.

## Row 405: the spacing contrast for E10, Cepeda et al. 2006 and 2008 (read 22 Nov 2026)

Both read in full from the first author's publication page (York University, `www.yorku.ca/ncepeda/publications/`,
`CPVWR2006.pdf` and `CVRWP2008.pdf`, journal pagination; not committed). Neither number below was taken from the wiki;
`a literature note` entries 4.5 and 4.6 (model-written notes) agree with them
but carry no page locations, which this section adds.

**Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T., & Pashler, H. (2008). Spacing effects in learning: A temporal
ridgeline of optimal retention. *Psychological Science*, 19(11), 1095-1102. doi:10.1111/j.1467-9280.2008.02209.x**
- **Design** (pp. 1096-1098): 1,354 adults from an internet panel (mean age 34, SD 11, range 18-72; 72% female;
  p. 1097), 32 obscure trivia facts with one-word answers. Session 1: each fact tested with feedback, cycling until each
  had been answered correctly once (61-96 questions); gap 0 (about 3 min) to 105 days; session 2: the whole list twice,
  each answer shown 4 s; final recall and then 5-option recognition, no feedback, after the RI. 26 gap x RI cells,
  23-79 subjects each (Table 1, p. 1097). Study time held equal across gaps.
- **Results** (p. 1099): the optimal gap against a zero gap, over all RIs, +64% recall (d 1.1) and +26% recognition
  (d 1.5). Best included gaps for recall at RI 7, 35, 70, 350 days: 1, 11, 21, 21 days; interpolated 3, 8, 12, 27 days
  (43%, 23%, 17%, 8% of the RI). Recall gain at the best gap: 10%, 59%, 111%, 77% at RI 7, 35, 70, 350; t(124) 6.5,
  d 1.3; **t(111) 8.9, d 0.6 (RI 35)**; t(102) 8.6, d 1.7; t(68) 3.9, d .9. Recognition gains 1, 10, 31, 60%.
- **Figure 3a** (p. 1098), read off the plot (about +-.02): RI 35, recall about .52 at gap 0 and .81 at gap 11.
- **Surface fit** (p. 1099): recall = A (b t + 1)^-R, A = p + (1 - p) e^(-a g), R = 1 + c [ln(g + 1) - d]^2; b .011,
  p .760, a .017, c .092, d 3.453, R2 .98. The authors say other functions fit about as well. At t 35 it gives
  .505 (g 0) and .673 (g 11): a ratio of 1.33, below the 1.59 the cells show.

**Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall
tasks: A review and quantitative synthesis. *Psychological Bulletin*, 132(3), 354-380. doi:10.1037/0033-2909.132.3.354**
- **Table 1** (p. 359), spaced against massed final recall (% correct), by RI: 1-59 s 41.2 / 50.1; 1 min-<10 min
  33.8 / 44.8; 10 min-<1 day 40.6 / 47.9; 1 day 32.9 / 43.0; 2-7 days 31.1 / 45.4; **8-30 days 32.8 / 62.2 (SE 8.8;
  6 differences, 6 studies, 492 participants; t(10) 2.3, p < .05)**; 31 days or more 17.0 / 39.0 (1 study, 43
  participants); all RIs 36.7 / 47.3 (271 differences, 254 studies, 14,811 participants).
- **Table 5** (p. 366), absolute lag: at RIs of 2-28 days, an ISI of 1 day gave 52.8% against 26.4% for 11-29 s
  (t(21) 2.5); 2-28-day ISIs gave 45.5% against 52.8% for 1 day (n.s.). At RIs of 30-2,900 days, 29-168-day ISIs gave
  50.3% against 27.0% for 1 min-3 hr (t(12) 1.4, p .18).
- **Table 8** (p. 368): expanding against fixed spacing, 62.0 / 58.6% over all RIs, n.s.

**What row 405 uses.** The registered band for KA-C08 (the 2008 design run on the fact engine) is a recall ratio
gap 11 / gap 0 at RI 35 of [1.2, 2.5]: the source's 1.59 (2008, p. 1099) and 1.90 (2006, Table 1, 8-30 days) widened
for adult trivia against the model's facts, 20 items against 32, and the fact engine's item difficulties. Neither
source has an arm like E10's (mastery-gated sessions against 15 same-day rounds), so for E10 itself the sources give the
direction and an order of size, not a known answer: one massed session should be well behind a spaced schedule at a
month, with study time equal (2006, p. 359; 2008, p. 1099), and compressing study into one short period gives
high immediate mastery that does not last (2008, p. 1101). Both sources are
adults; no school-age number is read here.

## Row 26: the judgement constants with no published estimate, searched at the source (read 22 Nov 2026)

work queue row 26. Each number below was read in the source named, at the page, table or figure given; none was taken from
the wiki or from the programme's own notes. PDFs are not committed. Searches used topic terms only. The mapping from
each source quantity to a constant, and the outcome per constant, are in a file not in this repository "Row 26: sourcing the
judgement constants".

**Koedinger, K. R., Carvalho, P. F., Liu, R., & McLaughlin, E. A. (2023). An astonishing regularity in student
learning rate. *PNAS*, 120(13). doi:10.1073/pnas.2221311120** (read in full: the PMC open-access text,
PMC10068755, through NCBI's BioC service)
- Results, "Students Start at About 65% Correctness and Need about 7 Practice Repetitions": the median population
  intercept over 27 DataShop datasets is 0.638 log odds (M .501, 95% CI [.285, .718]), "which converts to 65.42% correct
  (M = 61.79%, 95% CI = [56.77%, 66.82%])", at the first practice opportunity after up-front verbal instruction
  (readings, lectures). Median learning rate .09 log odds per opportunity (M .15, 95% CI [.08, .22]); median 7.24
  opportunities to reach 80%.
- Results, "Students Vary Substantially in Initial Knowledge": median SD of student intercepts .651 log odds (M .724),
  median IQR .830.
- Table 2: initial % correct at the 25th, 50th and 75th percentile of initial knowledge, medians (SD) across datasets,
  55.21 (15.84), 66.05 (12.91), 75.17 (10.45).
- Methods: two datasets with an initial success rate above 80% were excluded. The same source already sets
  `targets.yaml` IAFM_theta (staged held-out, a one-sided band); no model value was read here.

**Simonsmeier, B. A., Flaig, M., Deiglmayr, A., Schalk, L., & Schneider, M. (2022). Domain-specific prior knowledge and
learning: A meta-analysis. *Educational Psychologist*, 57(1), 31-54. doi:10.1080/00461520.2021.1939700** (read in full:
the published PDF on the last author's University of Trier page, `SimonsmeierEtAl2021.pdf`; the PsychArchives copy did
not load)
- Abstract and p. 11 (Research questions 2 and 3, Table 2): the correlation between pretest knowledge and **normalized
  knowledge gain** is r_NG+ = -.059, 95% CI [-.150, .034], from 697 effect sizes in 69 studies (none an RCT), I2 96.93,
  95% prediction interval [-.688, .621]; the distribution is unimodal with its median at .010. The pretest-posttest
  correlation is r_P+ = .531, 95% CI [.509, .552] (the abstract prints .534). The text-extracted PDF drops minus
  signs; the signs here are from the body text ("The mean of the distribution (-.059)").

**Gick, M. L., & Holyoak, K. J. (1983). Schema induction and analogical transfer. *Cognitive Psychology*, 15(1), 1-38.
doi:10.1016/0010-0285(83)90002-6** (read in full: the scanned PDF on the second author's lab page at UCLA,
`Gick_Holyoak1983_SchemaInduction.pdf`; Gick & Holyoak 1980 is on the same page but was not read past what the 1983
paper restates)
- p. 4, restating their 1980 experiments: without a hint, "only about 30% of our subjects produced the convergence
  solution, as opposed to about 75% who produced it when a hint was given"; about 10% produce it with no analog; "only a
  third or less of the subjects who could potentially apply the analogy spontaneously noticed it". p. 11: control
  groups without an analogous story, "no more than 10%".
- Table 6 and p. 24 (Exp. 4): one analog 21% before the hint, 53% in total; two analogs (subjects describe their
  similarities) 45% before, 80% in total.
- Table 7A (p. 26, Exp. 5): two analogs with the principle stated, 62% before, 82% total (N 73); without, 40% and 67%
  (N 70).
- Table 9A (p. 29, Exp. 6): two analogs, before / total: similar with diagrams 61 / 94 (N 48); dissimilar with diagrams
  53 / 90 (N 51); similar without 40 / 79 (N 43); dissimilar without 34 / 79 (N 47).
- Subjects were university undergraduates (classroom testing, p. 26); no child sample.

**Johansson, A. M., Savi, A. O., van der Maas, H. L. J., & Hofman, A. D. (2024). Three strikes and who is out?
Individual differences in error-induced quitting. PsyArXiv preprint, 6 June 2024. doi:10.31234/osf.io/6tduv**
(read in full: the preprint PDF on the first author's page, `threestrikes2024.pdf`; not peer reviewed as far as found)
- Data (pp. 3-4, 7-8): Prowise Learn (Math Garden), primary and lower-secondary school, grades 3-8 (24,859 users in the
  replication part; 3,998 users with at least 50 sessions and 10 quits in the individual-differences part, addition
  game, Sept 2021 to July 2023). A game is 10 items (Methods, p. 10); a quit is leaving a game before its 10th item.
- p. 8, mixed-effects logistic regression of quitting on the number of sequential errors (0-10, linear), with random
  intercept and slope, ability and grade: **beta = 0.81 (SE .001), "an odds ratio (OR) of about 2.25"** per sequential
  error; random-slope SD .37 (variance .14), random-intercept SD .62; ability OR .90, grade OR .95.
- p. 9, subtraction game: beta = 0.74 (SE .007), random-slope SD .35; the slopes correlate .64 across the two games.
  **Corrected 27 Nov 2026** (out/audit/source-flags-2026-11-27.md): these three are on p. 10 of the 6 June 2024 PDF
  (version 1, `threestrikes06062024.pdf` on OSF), not p. 9. The preprint's version 2, posted 16 January 2026, was
  withdrawn by the server's moderators four minutes after posting, for a missing contact email on its title page
  ("Please resubmit"); version 1 stands, and the DOI resolves to it.
- p. 7, Fig. 3: post-error quitting falls with sessions played, post-correct quitting does not.

**Schwinger, M., Trautner, M., Pütz, N., Fabianek, S., Lemmer, G., Lauermann, F., & Wirthwein, L. (2022). Why do
students use strategies that hurt their chances of academic success? A meta-analysis of antecedents of academic
self-handicapping. *Journal of Educational Psychology*, 114(3), 576-596. doi:10.1037/edu0000706** (read in full: a copy
of the published PDF, online-first 2021; the volume and pages above are from the DOI's registry record, not from that PDF, which
carries only the DOI). Every DOI in this section was checked against its registry record (title, authors, year)
- Table 3 (p. 13 of the PDF): average correlation with self-handicapping, **performance-avoidance goals r = .272,
  95% CI [.231, .312], k 62, N 37,053**; performance-approach .081 [.022, .139]; mastery-approach -.193 (text, p. 12:
  "medium, but negative"; the extracted table lost the sign, CI [-.218, -.167]); conscientiousness -.398.
- p. 12: 39.2% of samples were elementary and high-school students. Self-handicapping is mostly self-reported (claimed)
  with the Academic Self-Handicapping Scale, a behaviour broader than leaving assigned work undone.
- Re-read 24 Nov 2026 for row 412 from a copy of the online-first PDF (MD5 aa5dd840713e86fec5256980f038c8c3, not
  committed): Table 3, p. 13, as above, and conscientiousness -.398 [-.474, -.365] (k 21, N 7,150; the printed
  interval is not symmetric about the estimate), achievement -.172 [-.213, -.130]; mastery-approach's sign is printed
  (-.193).

**Searched and not readable here** (the sources that would bound the rest; each is in the row 26 report as an article
needed): Siegler & Stern (1998) and Rickard (1997) for the first use and takeover of a newly discovered route (PK0,
PROF_RATE; both paywalled, no author copy found); Delaney, Reder, Staszewski & Ritter (1998) (repository copy did not
load); Halford, Baker, McCredden & Bain (2005) for accuracy against the number of interacting variables (GAMMA_R;
abstract only, not used). Abstracts were not used for any number.

## Row 26, part 2: the four articles the maintainer supplied, for PK0, PROF_RATE and GAMMA_R (read 22 Nov 2026, Denver)

The maintainer supplied the four articles row 26 asked for (22 Nov): three by link to author copies, Halford et al. by upload
(the ResearchGate link returned a web page, not the PDF). Each was read in full, as below; PDFs are not committed. The
mapping to each constant and the outcome are in a file not in this repository "Row 26, part 2".

**Siegler, R. S., & Stern, E. (1998). Conscious and unconscious strategy discoveries: A microgenetic analysis.
*Journal of Experimental Psychology: General*, 127(4), 377-397. doi:10.1037/0096-3445.127.4.377** (read in full: the
published PDF on the second author's ETH Zurich page, `Siegler_Stern_1998.pdf`, text layer)
- Sample and task (pp. 381-382): German second graders (31 analysed, two conditions), inversion problems a + b - b,
  eight weekly sessions; blocked group 100% inversion problems in Sessions 2-4 and 6, mixed group 50%.
- Table 4 (p. 383), over all trials: the **shortcut strategy was 100% correct in both groups**, as were the unconscious
  shortcut, negation and computation-shortcut; computation 74% (mixed) and 73% (blocked). Shortcut time 2-3 s against
  16 s for computation.
- Figure 5 and text (pp. 387-388), within the session of first use: after the first use of the shortcut, "about 80%"
  of the blocked group "continued to use it on the next three trials"; in the mixed group it was used by **73% on the
  trial immediately after** and "only about 50%" on the next two. Footnote 3: all first uses came on the 5th inversion
  problem of the session or later.
- Figure 6 and text (p. 388), the next session, a week later: "even though these children ... had used the shortcut
  strategy in the previous session, they apparently needed to rediscover it". Read from Figure 6: on the first trial
  the shortcut was used by about 0% in both groups (the unconscious shortcut by about 13% of the blocked group, about 0%
  of the mixed); in the mixed group, "On none of the first six trials of that session did even 25% of children use the
  shortcut strategy"; by trials 6-10 it was at about 70-90% in both groups.
- p. 390: "Even after children began to use the shortcut strategy, they increased their use of it only gradually";
  most of the blocked group did not use it on a majority of trials until Session 6 (81% first used it in Session 2);
  in the mixed group only 1 child (7%) used it on a majority of inversion problems in any session.

**Rickard, T. C. (1997). Bending the power law: A CMPL theory of strategy shifts and the automatization of cognitive
skills. *Journal of Experimental Psychology: General*, 126(3), 288-311. doi:10.1037/0096-3445.126.3.288** (read in full:
the published PDF on the author's lab page at UCSD, `Rickard1997.pdf`, text layer)
- Experiment 1 (pp. 296-298): 21 introductory-psychology students (18 analysed, all of whom shifted to retrieval; one
  further participant never did), pound arithmetic (a taught 3- or 4-step algorithm), 12 problems, five practice
  sessions over two weeks, strategy probed every third trial.
- p. 298: "For 90 of the 216 items across the 18 participants (**41%**), the transition was a step function. The
  algorithm was used for an initial number of trials, and retrieval was used exclusively thereafter. For the remaining
  items ... in the majority of these cases there were very few blocks of practice between the first retrieval response
  and the last algorithm response." By about Block 60, retrieval on nearly all trials (Figure 7).
- p. 298: overall error rates .109, .065, .055, .029 and .019 in Sessions 1-5; error trials were then excluded, and
  errors are not reported by strategy.

**Delaney, P. F., Reder, L. M., Staszewski, J. J., & Ritter, F. E. (1998). The strategy-specific nature of
improvement: The power law applies by strategy within task. *Psychological Science*, 9(1), 1-7.
doi:10.1111/1467-9280.00001** (read in full: the scanned PDF on Ritter's Penn State page, `delaneyRSR98.pdf`, read as
page images; no text layer)
- p. 3: in the feeling-of-knowing experiments (adults, two-digit x two-digit problems) "the strategy transition did not
  always occur in a stepwise fashion": 2.39 and 2.12 strategy shifts per problem in Reder & Ritter's (1992) experiments
  and 3.23 in Schunn et al.'s (1997); where more than one switch occurred, the span from first to last switch was 52%,
  48% and 42% of all trials. **Incorrect trials were excluded** from every analysis (p. 3), so the paper reports no
  accuracy by strategy.
- Table 4 (p. 5): power-law slopes of solution time by strategy, multiply retrieval .54 (SD .53), calculation .37
  (.18); sharp retrieval .11 (1.15), calculation .25 (.88).
- p. 6 (one expert, G.G., Staszewski 1988 data): after a new strategy was taught at Session 501, "the first few points
  after the new strategy is introduced are above the regression line for the older strategy. This is because when
  people first learn a new strategy, it often takes longer to use it than a more practiced strategy" (time, not
  accuracy; his error rate was held at about 5%, p. 5).

**Halford, G. S., Baker, R., McCredden, J. E., & Bain, J. D. (2005). How many variables can humans process?
*Psychological Science*, 16(1), 70-76. doi:10.1111/j.0956-7976.2005.00782.x** (read in full: the published PDF, as
uploaded by the maintainer, text layer)
- Experiment 1 (p. 73): 30 academic staff and graduate students in psychology and computer science, experienced with
  such graphs; a single session; each participant solved two experimental problems of each type, a binary choice
  ("greater" or "smaller"), so chance is 50%.
- Table 1 (p. 74), participants with both / one / neither correct: 2 x 2-way 30/0/0; 3-way 26/4/0; 2 x 3-way 23/7/0;
  4-way 13/13/4. As proportions of the 60 answers: **1.000, .933, .883, .650**.
- p. 75: the curve fit P = 51 + 45.5N - 10.5N^2 (P percent correct, N the level of interaction), R^2 1.00,
  "extrapolates to chance level (50%) between four-way and five-way problems". Solution time 2 x 3-way vs 4-way
  t(29) 3.83, d .68; confidence d .89 (pp. 74-75).
- Experiment 2 (p. 75): 22 of the same participants, one five-way problem: **12 correct, 10 incorrect** (.545), "no
  better than chance"; 7 of 22 reported processing-load difficulty (10 of 30 at four-way, Exp. 1, none below).
- The 3-way problems have 8 bars, the 2 x 3-way and 4-way problems 16 (p. 73), so 2 x 3-way vs 4-way is the contrast
  with display size held.

Every DOI above was checked against the article's own first page. Abstracts were not used for any number.

## Row 401 rivals: the seven articles for the clock-and-sleep rival set (read 23 Nov 2026)

Read in full for `diag/row401_rivals.py`: the sizes each rival is scored against. Local copies (the maintainer's
uploads of 22 Nov, and the two Regensburg author copies fetched 22 Nov) were read through their text layers, and one
figure (Abel et al. Fig. 5) from the rendered page. PDFs are not committed. Every DOI below was resolved against
Crossref on 23 Nov with title, first author, year, journal, volume and pages matching. "Points" are percentage points
of the list. SEs derived here are marked "derived", with the arithmetic; everything else is printed in the paper.

**Talamini, L. M., Nieuwenhuis, I. L. C., Takashima, A., & Jensen, O. (2008). Sleep directly following learning
benefits consolidation of spatial associative memory. *Learning & Memory, 15*(4), 233-237. doi:10.1101/lm.771608**
- Design (pp. 233-234): adults (77 analysed, mean age 22, range 18-35); 20 face-location pairs, two passive rounds and
  one active round with feedback; a **cued-recall test 10 min after learning with no feedback** (the reference: an
  unaided test of the same items), retest after 12 h or 24 h. Groups: wake 12 h (learning 8-11 am), sleep 12 h (8-11
  pm), wake-sleep 24 h (morning), sleep-wake 24 h (evening). Chance is 12.5% (8 locations).
- Table 1 (p. 234), immediate / delayed / change, mean +- SD: wake (n 19) 52 +- 20 / 45 +- 19 / **-7 +- 10**; sleep (n
  20) 41 +- 13 / 42 +- 16 / **+1 +- 8**; wake-sleep (n 20) 52 +- 21 / 41 +- 16 / **-12 +- 12**; sleep-wake (n 18) 50 +-
  17 / 47 +- 19 / **-3 +- 8**.
- Tests (p. 234): 12 h sleep against wake t = 2.56 (df 37, p .015); 24 h sleep-wake against wake-sleep t = 2.46 (df 36,
  p .019). Waking after a night did not differ from waking straight after learning (p. 235, Fig. 3B, t = 1.57, p .13):
  "we were not able to establish that sleep protects the memory trace against interference".
- Used: the 24-h timing gap (sleep-first minus wake-first change) **+9 points, SE 3.28** (derived: sqrt(12^2/20 +
  8^2/18)); the 12-h sleep-wake difference +8, SE 2.91 (derived), reported only.

**Ellenbogen, J. M., Hulbert, J. C., Stickgold, R., Dinges, D. F., & Thompson-Schill, S. L. (2006). Interfering with
theories of sleep and memory: Sleep, declarative memory, and associative interference. *Current Biology, 16*(13),
1290-1294. doi:10.1016/j.cub.2006.05.024**
- Design (p. 1293): 48 adults (ages 18-39) in four between-subject groups of 12; 20 A-B pairs, study then
  anticipation-plus-study with feedback to 100% (each pair recalled three times); 12 h with sleep (9 pm-9 am, about 7.2
  h of sleep) or wake (9 am-9 pm); the interference groups learnt A-C to the same criterion 12 min before the test. No
  immediate test (no within-group reference).
- Table 1 (p. 1291), % recall of B, mean (SD): wake 82 (17), sleep 94 (7), wake-I 32 (19), sleep-I 76 (17).
  Interaction F(1, 47) 5.84, p .02 (p. 1290). A 24-h pm-to-pm group with interference: 71 (25), n 12 (p. 1290).
- Used: the interference cost as a logit drop, sleep logit(.94) - logit(.76) = 1.599 against wake logit(.82) -
  logit(.32) = 2.270, **ratio .70** (derived; between groups, so each drop carries both groups' SDs: SE of the drops
  5.31 and 7.36 points, derived). The no-interference sleep-wake difference +12 points (SE 5.3, derived) is reported
  only.

**Pöhlchen, D., Pawlizki, A., Gais, S., & Schönauer, M. (2021). Evidence against a large effect of sleep in protecting
verbal memories from interference. *Journal of Sleep Research, 30*(2), e13042. doi:10.1111/jsr.13042**
- Design (pp. 2-3): within subjects, sessions at least 5 days apart, counterbalanced; 60 German noun pairs learnt to
  100% with feedback (answer shown 3.5 s); 20 pairs tested at once (the reference, a fresh set), 20 others after the
  interval, then A-C learnt to 100% and the last 20 tested. Exp 1 a 90-min afternoon nap (n 12); Exp 2 a night, 08:00
  to 20:00 or 20:00 to 08:00 (n 19 analysed, sleep 8.0 h).
- Results, words of 20, M +- SEM (pp. 3-4): Exp 2 immediate sleep 19.11 +- .27, wake 18.11 +- .46; delayed sleep
  15.32 +- .96, wake 15.68 +- .61; after interference sleep 12.58 +- 1.14, wake 13.11 +- .93; sleep x (delayed,
  interference) F(1, 18) .022, p .885. Exp 1 (nap): immediate 18.00 / 18.25, delayed 16.33 / 15.83, interference 14.00
  / 13.83 (sleep / wake); interaction F(1, 11) .068.
- Used: Exp 2's interference cost as a logit drop, sleep logit(.766) - logit(.629) = .658 against wake logit(.784) -
  logit(.6555) = .646, **ratio 1.02** (derived). The SE of each drop is not printed: the interaction F gives the SE of
  the difference of the drops, .17 words / sqrt(.022) = 1.15 words (derived), split equally between the two drops
  (judgement, marked). The 12-h change, sleep -19.0 and wake -12.2 points from fresh-set references, is reported only:
  Pöhlchen's immediate levels differ by condition (t18 = -2.35, p .03).

**Drosopoulos, S., Schulze, C., Fischer, S., & Born, J. (2007). Sleep's function in the spontaneous recovery and
consolidation of memories. *Journal of Experimental Psychology: General, 136*(2), 169-183.
doi:10.1037/0096-3445.136.2.169**
- Exp 1 (pp. 170-173): A-B, A-C at 10 pm to 90% with feedback; a night of sleep or a night awake (deprivation), recall
  the next morning at 8 am after a second night (Table 1, p. 172): A-B 73.0 +- 6.5 (sleep) against 54.5 +- 4.8 (wake);
  A-C 67.5 against 70.5.
- Exp 2 (pp. 176-177, Table 3 p. 177), A-B, C-D (no interference), n 10 per group: change from the criterion trial,
  **weak encoding (60% criterion, 1.5 s feedback): sleep -11.5 +- 3.3 and -11.0 +- 2.5, wake -22.5 +- 3.6 and -22.5 +-
  4.2** (A-B, C-D); intense encoding (90%): no sleep effect, F(1, 18) < 1 (changes -11.0, -11.0 and -8.5, -12.0 in the
  two intense columns; the text layer does not show which column is sleep, and they do not differ). Sleep x encoding
  F(1, 36) 4.17, p .049.
- Used: nothing scored. It bears on set S (weaker traces gain more), for which the simulator has no readout, and its
  deprivation design (a night awake) is outside what the sleep window can express. Recorded as the source of set S2.

**Roediger, H. L., III, & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term
retention. *Psychological Science, 17*(3), 249-255. doi:10.1111/j.1467-9280.2006.01693.x**
- Exp 1 (p. 251): prose passages, study-study against study-test (free recall, no feedback), final test after 5 min,
  2 days or 1 week (between subjects): restudy 81, 54, 42%; tested 75, 68, 56%.
- Exp 2 (p. 252): SSSS, SSST, STTT; 5 min 83, 78, 71%; 1 week 40, 56, 61%.
- Used: the size of theta (how much less an item forgets after an unaided test, in logits), from a source rather than
  from Gais: restudied logit loss over 1 week 1.773 (Exp 1) and 1.991 (Exp 2) against tested .857 (Exp 1) and 1.024
  (SSST, Exp 2): **ratios .48 and .51 at 1 week; .27 at 2 days** (logit(.75) - logit(.68) = .345 against logit(.81) -
  logit(.54) = 1.290). The joint fit's theta (.24 in J1P, .45 in J3P) lies in this range. Not a run setting: in the
  simulator an unaided success already grows stability (the fact engine's testing effect), so theta is not a separate
  term there; this checks that the fitted size has the published order.

**Bäuml, K.-H. T., Holterman, C., & Abel, M. (2014). Sleep can reduce the testing effect: It enhances recall of
restudied items but can leave recall of retrieved items unaffected. *Journal of Experimental Psychology: Learning,
Memory, and Cognition, 40*(6), 1568-1581. doi:10.1037/xlm0000025** (author copy, BHA14.pdf)
- Exp 1 (pp. 1571-1572): 144 adults in the 12-h conditions (n 36 per cell), category-exemplar items, one study cycle
  then one or two restudy or retrieval-practice cycles (stems, no feedback), between subjects; 9 am to 9 pm or 9 pm to
  9 am. Final recall (p. 1572), restudy against retrieval practice: wake 57.9 v 67.6 (low level) and 63.9 v 78.7 (high);
  sleep 70.8 v 73.1 and 78.9 v 79.4. Type x delay F(1, 140) 7.75, MSE 275.67, p .006.
- Exp 2 (p. 1574), the same with interference at test: wake 40.3 v 62.4 and 49.5 v 72.1; sleep 51.6 v 66.7 and 62.7 v
  72.4; type x delay F(1, 140) 4.39, MSE 410.44, p .038.
- Used: the testing x sleep interaction at 12 h, (sleep - wake) after retrieval practice minus (sleep - wake) after
  restudy, mean over the two levels: **Exp 1 -10.85 points, SE 3.91** (derived: sqrt(4 x 275.67 / (2 x 36)); the
  implied F, 7.69, reproduces the printed 7.75). Exp 2 -9.95, SE 4.77 (derived; F 4.34 against 4.39), reported only
  (interference at test).

**Abel, M., Haller, V., Köck, H., Pötschke, S., Heib, D., Schabus, M., & Bäuml, K.-H. T. (2019). Sleep reduces the
testing effect - But not after corrective feedback and prolonged retention interval. *Journal of Experimental
Psychology: Learning, Memory, and Cognition, 45*(2), 272-287. doi:10.1037/xlm0000576** (author copy,
JEPLMC_sleep.pdf)
- Exp 2a (pp. 279-281): 160 adults, n 32 per delay; Finnish-German vocabulary, restudy and retrieval practice (no
  feedback) within subjects, 9 am or 9 pm. 12 h (p. 281): sleep against wake, restudy **71.7 v 58.8** (t(62) 2.17),
  retrieval practice **59.8 v 57.2** (t < 1); type x delay F(1, 62) 5.33, p .024. 7 days (p. 281): sleep-first
  against wake-first **34.2 v 37.1**, all Fs(1, 62) <= 2.14, MSEs <= 344.44.
- Exp 2b (pp. 281-282): 128 adults, n 32 per delay, unrelated pairs; 24 h (sleep then wake, or wake then sleep) and
  7 days. All effects but delay F(1, 124) <= 1, MSE 1027.84. Fig. 5 (p. 282, read off the rendered page, about +-1.5):
  24 h sleep restudy 63, retrieval 61; 24 h wake 59, 58; 7 days sleep 28, 32; wake 32, 36.
- Used: (i) the 12-h testing x sleep interaction, **-10.3 points, SE 4.46** (derived from F: 10.3 / sqrt(5.33)); (ii)
  the 24-h timing gap, sleep-first minus wake-first, **about +3.5 (Fig. 5), SE 5.67** (derived: sqrt(MSE / n) for a
  between-subjects contrast of means over the two practice types, sqrt(1027.84 / 32)); (iii) the 7-day sleep-first
  gap, **Exp 2a -2.9, SE 3.28** (derived from the largest printed MSE, sqrt(344.44 / 32): an upper bound) and **Exp 2b
  about -4 (Fig. 5), SE 5.67**. Exps 1a and 1b (feedback) are not used.

What follows for row 401 (the pooled targets are in `diag/row401_rivals.py`'s docstring):
- The 24-h timing gap has three sources with an unaided test before the interval: Gais 2006 (+7.0, SE 4.6), Talamini
  (+9, SE 3.28), Abel 2b (+3.5, SE 5.67, figure).
- Persistence at 7 days: Abel 2a and 2b find no sleep-first advantage (-2.9 and about -4). Set P's "transient" rival has
  primary support at 7 days; Gais (36-48 h) and Talamini (24 h) say the gap lasts at least a day.
- Interference: Ellenbogen 2006 (ratio .70) agrees with Ellenbogen 2009 (.65); Pöhlchen Exp 2 (1.02) agrees with
  Bailes 2020 (1.26). Two laboratories each way; the replications are the within-subject and the larger samples.
- Testing x sleep: Bäuml Exp 1 and Abel 2a both find sleep helps restudied items about 10 points more than retrieved
  ones. Rival C2 (an unaided success is stabilised durably at sleep onset) predicts the opposite sign.
- Backhaus et al. 2008 pp. 78-80 remain unavailable: anything resting on them (the Wilhelm 2008 feedback coding,
  (2)) stays "unverified".

## Rows 55/188 follow-up: the five articles for the worked-example and expertise-reversal rivals (read 23 Nov 2026)

Read for `diag/row188_followup.py` (the follow-up to): what the sources say about the threshold, the aggregation
over steps, the size of the redundancy load, element interactivity and the motivational account. Local copies (the maintainer's
uploads, and three author copies from the library list) were read through their text
layers. PDFs are not committed. Chen et al. 2015 and 2017 are accepted manuscripts, so their pages are manuscript pages,
not journal pages. Values marked "derived" are computed here from printed values, with the arithmetic; all else is
printed.

**Kalyuga, S., & Sweller, J. (2004). Measuring knowledge to optimize cognitive load factors during instruction. *Journal
of Educational Psychology, 96*(3), 558-568. doi:10.1037/0022-0663.96.3.558** (key `kalyuga-sweller-2004`)
- The rapid test (pp. 560-562): learners are shown intermediate states and asked for "just an immediate next step"; a
  step is credited when it can be done. p. 560: "Lack of knowledge of any subtask would interfere with the entire
  solution procedure"; the score is a sum over steps (Exp 3, p. 562: one point per step and a further point for each
  step skipped, maximum 20; "skipping some intermediate stages ... is possible if the learner has corresponding
  operations automated").
- Exp 3 (pp. 562-564): Grade 9-10, groups by a **median split** on the rapid test (p. 563, "upper median group"), 10 or
  11 a cell; 4 worked examples each followed by a problem against 8 problems, 12 min; post-test the rapid test at once.
  Post-test means (SD), out of 20: low knowledge worked 4.80 (1.99), problem 1.18 (1.08), Cohen's f 1.20; high
  knowledge worked 7.20 (4.64), problem 10.82 (5.79), f 0.36, F(1, 19) 2.46, not significant; interaction F(1, 38)
  9.04, f 0.96 (p. 563). p. 563: "a score of 6 out of 20 does not indicate low knowledge ... Rather, it means a lack
  of well-learned or automated solution procedures"; a learner solving everything one step at a time scores 8 (40%).
  The high group's post mean is 9.10 (46%). So the reversal appears in learners who can do steps and are starting to
  skip them, not in automated experts.
  - Derived (pooled SD, unrounded): novices d +2.294 (SE .562), experts d -0.686 (SE .450), reversal -2.980 (SE .720,
    the two taken as independent).
- Exp 4 (pp. 564-566): the adaptive rule. A learner scoring 0 on a stage's diagnostic gets six short worked examples;
  scoring 1 ("knowledge of the procedure but not enough knowledge to skip the intermediate step", p. 565) gets only the
  four examples that show the final step; scoring 2 moves to the next stage (faded examples, then problems). Adapted
  learners gained 3.23 (SD 2.77) against 0.77 (2.77) yoked, t(24) 2.26, f 0.46 (p. 566).
- **Used.** (1) The sum over steps: the test credits each executable step and the adaptive rule removes guidance step by
  step as each becomes executable. This supports a sum over known components and gives nothing for max or mean.
  (2) A step counts once it can be executed. In the model, the state in which a step is executed is `known(frac)` (a
  logistic centred at the automation threshold .75, KN_K 12). That is the H2-KS form below: no threshold grid. Its
  scale remains judgement, since the model's known state is the model's construct. (3) TAU: no number on the theta / L
  scale. Exp 3 places the reversal below automation (scores about 40-50%), which argues for a threshold well under .75;
  TAU .25 and .40 stay judgement. (4) A second sized known answer for the same-session design (S7 below): novices +2.29,
  reversal -2.98, both derived.
- Note: Kalyuga 2007's Table 1 (p. 516) lists this experiment as 1.20 and -0.36. Those are the Cohen's f values printed
  here (p. 563), not ds.

**Chen, O., Kalyuga, S., & Sweller, J. (2015). The worked example effect, the generation effect, and element
interactivity. *Journal of Educational Psychology, 107*(3), 689-704. doi:10.1037/edu0000018** (key `chen-2015`;
accepted manuscript)
- Counting elements (ms pp. 16, 23): a schema counts as one element. Memorising a formula is 1 element ("low"); a
  composite-area problem is "about 20 interacting elements" for Year 4 pupils ("high", ms p. 16) and 3 for Year 7
  pupils who hold the schemas ("a low level of element interactivity", ms p. 23).
- Exp 1 (ms pp. 15-20): 41 Year 4 pupils (about 10 years old), 33 analysed (df 31); 2 worked examples each followed by
  a problem against 4 problems, test in the same period. High interactivity: worked examples better, t(31) 2.09,
  SEdiff 6.28 (13.1 points), **d .65**; low interactivity: generation better, t(31) -3.08, **d .96**; interaction
  F(1, 31) 9.98, partial eta^2 .244 (ms p. 20).
- Exp 2 (ms pp. 22-24): 38 Year 7 pupils (about 13 years old), 36 analysed, who had studied the topic a year earlier.
  Guidance main effect F(1, 34) 5.24, partial eta^2 .134, problem solving better on both materials; interaction
  F(1, 34) .00 (ms p. 24).
  - Derived: Exp 2 d = -2 sqrt(5.24) / sqrt(34) = **-0.785** (SE .346), averaged over the two materials, since the
    interaction is nil; Exp 1 d .65 (SE .357); the age-group reversal -1.435 (SE .497).
- **Used.** (1) The element-interactivity form H2-EI below: a known step's redundancy load is weighted by how far the
  attempt fits in working memory, min(1, capacity / elements)^1. The anchors are the paper's: an attempt of about 3
  elements (inside a working memory of about 4) carries the full reversal, one of about 20 (five times capacity) a
  worked-example benefit. The power 1 and the use of the model's own element count (n_un + 0.3 n_auto) are judgement.
  (2) An on-age sized known answer for the same-session design (S8 below): novices +.65 (Year 4) and reversal -1.44
  (Year 7 minus Year 4), the second derived. It is between age groups, not within a class.

**Chen, O., Kalyuga, S., & Sweller, J. (2017). The expertise reversal effect is a variant of the more general element
interactivity effect. *Educational Psychology Review, 29*(2), 393-405. doi:10.1007/s10648-016-9359-1** (key
`chen-2017`; accepted manuscript; a review with no new data)
- ms p. 17: an expert solving a problem may need "only a single element (or schema)"; studying a worked example, "more
  expert learners must compare their known problem solution with the redundant solution presented. The consequence is
  an increase in element interactivity due to redundancy"; the reversal "is caused entirely by changes in element
  interactivity".
- **Used.** Support for the redundancy cost as added elements in proportion to what the learner knows (the M1 family's
  form), and for H2-EI's weighting. No number.

**Kalyuga, S. (2007). Expertise reversal effect and its implications for learner-tailored instruction. *Educational
Psychology Review, 19*(4), 509-539. doi:10.1007/s10648-007-9054-3** (key `kalyuga-2007`)
- p. 512: at intermediate expertise "an executive function is based on long-term memory knowledge when dealing with
  familiar components of incoming information, and on direct guidance when dealing with unfamiliar units". p. 513:
  "Additional cognitive resources are required for cross-referencing overlapping external and internal sources of
  information". Also p. 513: "Cognitive load associated with an unbalanced executive function may also de-motivate
  learners and thus further strengthen the effect (Paas et al. 2005)".
- Table 1 (pp. 516-517), worked examples against problem solving: Kalyuga et al. 2001b Exp 1 novices .90 (24), experts
  .23 (24); Exp 2 -.26 and -.75; Kalyuga & Sweller 2004 Exp 3 1.20 and -.36 (f values, see above); Reisslein et al.
  2006 example-problem pairs against problem-example pairs .33 (62) and -.37 (60), against faded examples .28 (63)
  and -.26 (61). p. 534: the conservative differences range .45 to 2.99.
- **Used.** The cost is per familiar component (a sum over components), not the largest component (max) or a share of
  the composite (mean). No number for TAU or RED_C. The motivational account is named as a strengthening factor, not
  the cause.

**Rey, G. D., & Buchwald, F. (2011). The expertise reversal effect: Cognitive load and motivational explanations.
*Journal of Experimental Psychology: Applied, 17*(1), 33-48. doi:10.1037/a0022243** (key `rey-buchwald-2011`)
- The motivational account (pp. 35-36, from Paas et al. 2005 and Schnotz et al. 2009): experts given guidance meant for
  novices find it "simplistic and unchallenging" and invest less effort; novices without it find it "frustrating" and
  persist less. It predicts an expertise x guidance interaction in motivation (Hypothesis 2, p. 36).
- Design (pp. 33, 36-42): 104 university students with no experience of the topic; expertise induced in a short
  session (a manipulation check d .31, p. 42); animation with or without redundant text; 26 a cell.
- Table 1 (p. 43), mean (SD): retention novices 7.42 (2.44) without text, 8.81 (1.81) with; experts 9.23 (1.27), 8.04
  (2.03); interaction F(1, 100) 11.54, partial eta^2 .10; d .65 and .72 (p. 43). QCM motivation (1-7): novices 3.87
  (.64), 4.01 (.63); experts 3.85 (.68), 3.94 (.55); interaction **F(1, 100) .04, p .84, partial eta^2 < .01**, power
  .97 for f^2 .15; with the pre-test as covariate F(1, 99) .43 (p. 44). Cognitive load rating (1-9): novices 5.21
  (1.71), 3.81 (1.50); experts 3.86 (1.21), 4.88 (2.03); interaction F(1, 100) 14.10, partial eta^2 .12 (p. 44).
  "Probability of success" correlates -.64 with the load rating (p. 44).
- **Used.** (1) The motivational rival H4-MOT is built in its own form (effort on an assisted attempt falls with what is
  known, rises for what is not) and scored on the model's targets under equal priors, as requires. The paper
  measured no motivation interaction with power .97, which is source evidence against the rival; it is disclosed,
  not entered as a prior. The model has no readout of QCM motivation, so the null cannot be scored. MOT_C's grid and
  the midpoint .5 are judgement. (2) An anchor for RED_C: the experts' load rise with redundant text against the
  novices' load fall with it, 1.02 / 1.40 = **.729** (SE .404, derived from Table 1's means and SDs with n 26). In the
  model, assistance removes 2 elements from the load (`max(0, un - 2)`), so a fully redundant known component would
  add about 1.46 elements [-0.13, 3.04] (derived; it assumes the rating is linear in load and that RB's induced
  experts knew the steps, which their d .31 check does not show). S9 below restricts the grids to RED_C <= 3.04.
  RED_C 4 (the adopted cell) is above that anchor's upper end.

## Row 410: how Simonsmeier et al. 2022 measured prior knowledge and gain (read 24 Nov 2026)

work queue row 410: the source's measurement definitions, read to decide how the model's prior and gain map onto its
r_NG (diag/row410_prior_mapping.py). Read in full: the publisher's PDF (version of record, online-first pagination 1-24)
on the last author's University of Trier page, `SimonsmeierEtAl2021.pdf`; journal page = online page + 30, and the pages
below are journal pages. Supplementary Table S1 (supplement file sm4700, supplied by the maintainer) read as a text conversion.
Not committed. Searches used topic terms only.

**Simonsmeier, B. A., Flaig, M., Deiglmayr, A., Schalk, L., & Schneider, M. (2022). Domain-specific prior knowledge and
learning: A meta-analysis. *Educational Psychologist*, 57(1), 31-54. doi:10.1080/00461520.2021.1939700**

| what | the source | where |
|---|---|---|
| prior knowledge, defined | "the knowledge available in a person's long-term memory at the onset of learning"; domain-specific when it "relates to the key principles in a domain" | p. 32 |
| how prior knowledge was measured | inclusion criterion 1: an assessment or manipulation of "the amount of learners' domain-specific prior knowledge"; "only objective quantitative measures of domain-specific prior knowledge"; excluded "self-assessments, composite scores from more than one domain, and measures of crystallized intelligence, abilities, achievement, or meta-cognitive knowledge" | p. 36, "Inclusion of studies" |
| gain, defined | "absolute gain scores (i.e., AG = posttest score - pretest score) or normalized gain scores (i.e., NG = (posttest score - pretest score)/(scale maximum - pretest score); Hake, 1998)"; NG divides "the absolute learning gain by the maximal possible learning gain" | p. 34, "Absolute and normalized gain scores" |
| how gain effects were coded | a gain correlation only "for all effect sizes that included the pretest in the calculation of knowledge gain" | p. 38, "Data coding" |
| group designs | from group means and SDs at two points, "Absolute knowledge gains were computed as posttest score - pretest score and normalized knowledge gains were computed as (posttest score - pretest score)/(scale maximum - pretest score)"; group differences as Cohen's d, converted to r | pp. 38-39, "Preparation of effect sizes" |
| corrections | corrected for measurement error "only when the original studies reported the reliabilities"; dichotomised prior knowledge corrected for the lost variance; corrected values winsorized to [-1, 1] | p. 39 |
| moderators coded | study design (group or individual differences), number of items at pretest and posttest, response format, same test pre and post, retention test, outcome (knowledge or achievement), domain specificity | p. 37, Table 1 |
| the value | r_NG -.059, 95% CI [-.150, .034], 69 studies, 697 effects; none an RCT; three NG studies allowed controlling for intelligence | pp. 40-41, Table 2 |
| how NG is read | NG indicates "what proportion of the still-possible improvement from pretest to posttest actually happened"; "In the remainder of the discussion, we focus on normalized gains, because they mitigate the problem of ceiling effects" | p. 48; p. 46 |

Table S1, r_NG columns (j studies, k effects): same test before and after, yes j 61, k 262, -.094 [-.195, .010]; no j
19, k 435, .067 [-.037, .169] (ns, R2 .035). Study design: group differences j 34, k 122, -.036 [-.200, .129]; individual
differences j 23, k 551, -.051 [-.187, .088] (ns, R2 .000). Response format: open j 16, k 208; single or multiple choice
j 23, k 144 (ns). Number of items in the prior-knowledge measure j 49, k 387 and in the outcome measure j 47, k 378 (both
continuous, ns). Outcome at T2: knowledge j 68, achievement j 1. Domain specificity: a specific domain in all 69.
Retention test: none. Similarity of the knowledge type and of the content domain, high in j 68 (the posttest measures the
same kind of knowledge as the pretest).

What follows for the model (the mapping, registered in diag/row410_prior_mapping.py before any run):
- **Prior is a test score on that test's own scale, the same scale for every learner.** Nothing in the article rescales
  it by a learner's own ceiling. Of row 26b's readings, prior as theta / L (relative to the learner's limit) is not the
  source's prior.
- **The gain's maximum is the test's scale maximum, common to all learners**, not a per-learner limit. Of row 26b's
  readings, NG with the learner's own L as maximum is not the source's gain. Absolute level with a common maximum has the
  source's shape on the latent scale.
- **The gain is normalised, not residual**; the absolute gain (r_AG -.263) is a separate statistic.
- **The scale is the test's**, and the model's test score is a nonlinear function of theta and theta / L, so the mapped
  statistic is read on the model's own test of the taught component (proportion correct, maximum 1).
- The pooled value is of observed scores, corrected for unreliability only where reliabilities were reported, and no
  correction for the shared pretest error in NG is described.

## Row 414: what Simonsmeier et al. 2022 report about sample size, reliability and pooling (read 24 Nov 2026)

work queue row 414: the source's measurement, read to replicate it in the model (diag/row414_measurement.py). Read: the
publisher's PDF on the last author's University of Trier page (`SimonsmeierEtAl2021.pdf`; online-first pagination,
journal page = online page + 30; pages below are journal pages), and Supplementary Table S1 (supplement file sm4700,
supplied by the maintainer) as a text conversion. Neither is committed. The supplement page on the publisher's site, for SM1
(the study list) and SM3 (the pooling equations), refused the request (HTTP 403); not routed around.

| what | the source | where |
|---|---|---|
| per-study sample size | not given for the rNG studies; S1 is a moderator table (j, k, pooled r, tau2, I2) with no n column. The whole database: 493 studies, 685 independent samples, 126,050 participants (a mean of 184 a sample across all analyses) | p. 39, "Characteristics of the included studies"; Table S1 |
| reliabilities of the tests | not printed; corrections applied "only when the original studies reported the reliabilities of the measures" (Schmidt & Hunter 2015, p. 112), corrected values winsorized | p. 39 |
| the authors on reliability | "the knowledge measures used in the studies included in the meta-analysis did not suffer from high degrees of random measurement error (i.e., low reliability)", argued from the strong rP; gain scores "can have acceptable validities and reliabilities" (Maris 1998; May & Hittner 2010) | p. 48 |
| pre-post correlation on the same test | rP+ .642 [.614, .668], j 231, k 1301 (different test .481) | Table S1, "Same test for prior knowledge and learning outcome" |
| pooling | Fisher z; dependent effects by robust variance estimation (Hedges et al. 2010; Tanner-Smith et al. 2016); "random-effects models"; "weighted least squares"; robumeta (Fisher & Tipton 2014); equations in SM3 | p. 39 |
| dichotomised prior | corrected for the lost variance with Schmidt & Hunter (2015, p. 134) | p. 39 |
| group designs | NG computed for each group from the group means; group difference in gain as Cohen's d, converted to r | pp. 38-39 |
| same or different test, rNG | same j 61, k 262, -.094 [-.195, .010]; different j 19, k 435, .067 [-.037, .169]; moderator ns, R2 .035 | Table S1 |
| number of items | coded for the prior-knowledge and outcome measures (rNG j 49 and 47, both ns); the values are not printed | p. 37 (Table 1); Table S1 |
| the shared pretest error in NG | not discussed; the ceiling argument (p. 48) is about room to improve, not about the pretest's error entering both the prior and the gain | p. 48 |

What follows for row 414 (registered before any run):
- **Sample size cannot be taken from the source** for the rNG studies. The primary n is the maintainer's example, 20; n 50 and
  the database mean 184 are sensitivities.
- **Reliability is a range justified from the source, not printed in it.** Under classical test theory an observed
  same-test pre-post r cannot exceed the geometric mean of the two reliabilities, so rP+ .642 bounds a typical same-test
  reliability from below at about .65 (the authors make the same argument in words, p. 48). The upper end, .90, is a
  convention. Registered: .65-.90, primary .80. The source value enters only as this bound; the model's r(pre, post) is
  not computed (a held-out target's statistic).
- **Pooling as the source did**, as far as SM3's absence allows: Fisher z, random effects, inverse-variance weights,
  robust variance with one effect a study (where robumeta's correlated-effects model is the usual random-effects mean);
  uncorrected as primary, corrected as a sensitivity, because the share corrected is unknown.
- **The source's own same-test minus different-test difference, -.161**, is the quantity the model's shared-pretest-
  error branch can be read against: in a different-test study the prior is a separate test, so its error does not
  enter the gain.

## Row 411: Simonsmeier et al. 2022's supplement SM3, the statistical equations, against row 414's pooling (read 24 Nov 2026)

work queue row 411 (diag/row411_prior_gain.py). Read: SM3, "Equations of statistical analyses" (supplement file sm4684),
supplied by the maintainer as a text conversion; not committed. It is the file the publisher's page refused row 414 (HTTP 403).

| what | SM3 | row 414's pooling | agree? |
|---|---|---|---|
| overall model | RVE meta-regression, intercept only: y_ij = b0 + u_j + e_ij, Var(u_j) = tau2 (eq. 9) | per seed, DerSimonian-Laird random effects on Fisher z, weights 1 / (v + tau2), one effect a study | yes: with one effect a study the RVE correlated-effects model is the random-effects mean (the tau2 estimators are both moment estimators; the point estimate is the same model) |
| rho, the assumed correlation of dependent effects | .80, robumeta's default; "results remained the same across different values of rho (0-1)" | not used | yes: with one effect a study rho does not enter |
| transformation | eqs. operate on "the correlation effect size"; the article says Fisher z (p. 39) | Fisher z, back-transformed | yes |
| group designs, gain | NG per group from the group means: G_NG = (M_T2 - M_T1) / Gmax, Gmax = M_max - M_T1, the test's highest score less the T1 mean (eqs. 4-5) | row 414's "group" sensitivity: each learner's NG, then the group means of individual NG | no (sensitivity only): SM3 takes NG of the group means |
| group designs, standardiser | d_NG = (G_NG,HPK - G_NG,LPK) / SD_T1,gain, SD_T1,gain the pooled SD of SD_T1 / Gmax per group (eqs. 3, 6; Morris 2008, formula 9) | pooled SD of individual NG | no (sensitivity only) |
| d to r | r = d / sqrt(d^2 + a), a = (n_H + n_L)^2 / (n_H n_L) (eqs. 7-8; Borenstein et al. 2009 p. 48) | the same | yes |
| dichotomisation correction | not in SM3's equations (the article, p. 39, corrects a dichotomised prior with Schmidt & Hunter p. 134) | / .798 | not settled by SM3 |
| posttest d, absolute-gain d, R2 | eqs. 1, 2, 11-12 | not used | n/a |

What follows: row 414's primary configuration P (individual-differences studies, one effect a study) is SM3's model; its
verdict stands as read. Its group-design sensitivity was not SM3's form; row 411 reads SM3's form beside (GROUP_SM3:
median split 10 / 10 of each 20-learner study, NG from the group means with Gmax = 1 - the group's T1 mean, eq. 6's
standardiser, eqs. 7-8, uncorrected because SM3 prints no correction).

## Wiki observation batches: figures re-read against the primary text (27 Nov 2026)

The learning-wiki session's observation records flagged about ninety places where an article disagrees with a figure
the simulator uses. Each was located in the simulator and, where a copy could be reached, read at the source. The full
triage, one row per flag, is `out/audit/source-flags-wiki-batches-2026-11-27.md`. No value, band, target or setting
changed. The source readings worth keeping beside the earlier entries:

- **Tetzlaff et al. 2025, Table 1 (p. 6).** The note reads "REF - used as reference category in dummy coding", and the
  p-values test each row against Primary Education. So the non-primary rows are differences from Primary, not stratum
  effects: high-prior secondary is about -.26 - .10 = -.36 and higher education about -.35, not -.10 and -.09. The
  pooled -.428 (60 studies, 40 of them secondary or higher education) is only consistent with the difference reading.
  Primary Education's own row (-.26 [-.71, .20]; novices -.29 [-.84, .27]) is the reference and is read correctly
  everywhere the simulator uses it (P4_expert's staged band, target_uncertainty.py, disclosures). One review record
  (reviews/2026-11-10-second-grader.yaml) reads secondary -.10 and higher education -.09 as stratum nulls; no band rests
  on that sentence.
- **Cepeda et al. 2008, the 35-day interval.** The eScholarship manuscript prints t(111) = 8.9 with d = 0.6. From t, d
  is about 2t / sqrt(df) = 1.7, in line with the other intervals (1.3, 1.7, 0.9). The 0.6 is probably a misprint; the
  published version was not reached. `diag/row405_e10_diagnosis.py` records the printed 0.6 beside the 59% gain; nothing
  reads it. The ratios 1.10, 1.59 and 2.11 are the printed percentage gains (10, 59, 111%) plus one.
- **Potkin & Bunney 2012, Table 1.** 7.37 (SD 1.74, n 19) against 6.11 (SD 1.60, n 18) of 10 pairs. The +12.6 points and
  SE 5.5 used in the clock-and-sleep fits are derived from these; the paper prints a 20.6% relative increase.
- **Gick & Holyoak 1983.** The one-analog pair 30 / 75 and the 10% base rate in `row408_constant_rivals.gick_holyoak` are
  Gick & Holyoak (1980), restated on p. 4 of the 1983 article (per the wiki record; the 1983 scan was not OCR'd here).
