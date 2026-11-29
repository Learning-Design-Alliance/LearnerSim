# Pre-registration review: v7p (A), v7q (B), v7q4 (C), v7s (D)

Reviewer's sources: K8, K10, K11 and K7 in `a literature note/`. Primary texts checked online for this review:
- Karpicke & Bauernschmidt (2011), the Purdue lab copy: Method, Tables 1–3 and Final Recall;
- Gignac & Zajenkowski (2020), the author PDF: Measures, Procedure and Results.

Where a source number is not in K8, K10 or K11 and could not be checked, it is marked "unverified".

Severity:
- **blocking**: the pass or fail would be meaningless as a test of the stated mechanism;
- **major**: likely to mislead;
- **minor**: worth fixing, but does not change what the pattern means.

---

## A — v7p: judgements of learning and persistent item recall

### A1. TC1: the pattern passes without the mechanism. **Major**
- **Element.** TC1, P(C2 | C1) ≥ .65 and P(C2 | N1) ≤ .20, credited to persistent accessibility u.
- **Source.** Estes, Hopkins & Crothers (1960) read their RTT data as all-or-none learning. Estes's stimulus-fluctuation account is a separate theory. The standard critique of RTT (item and subject selection, Underwood & Keppel 1962) is that heterogeneity across items and learners alone produces this conditional pattern.
- **Problem.** In this harness, three things other than u push the pattern the same way:
  - ability and difficulty already vary across learners and items;
  - under v7n's rules, a no-feedback success on test 1 multiplies stability (RET0);
  - a failure on test 1 halves stability (FAIL_FRAC).

  So TC1 can pass with U_SD = 0. The registration's premise that in v7n the two tests "agree little more than chance" is asserted, not shown.
- **Fix.**
  - Run TC1 with U_SD = 0 as a registered null, and count TC1 only if the null fails and v7p passes.
  - Report how much of the gap between P(C2 | C1) and P(C2 | N1) comes from the test-1 update rules, using a run with no update after test 1.

### A2. TC1 bands are open-ended, so an over-persistent u still passes. **Major**
- **Element.** TC1 bands, "≥ .65" and "≤ .20".
- **Source.** About .71 and .09 (unverified here). The value .71 shows real inconsistency between two tests minutes apart.
- **Problem.** U_SD = 3.0 logits is very large. With items tuned to first-test recall of .45, it could give P(C2 | C1) ≈ .9 or more. That would pass, although it contradicts the source.
- **Fix.** Use two-sided bands, for example .62–.82 and .02–.18. Add a third check that P(C1) is near the source's T1 level (verify the value in the paper).

### A3. U_TAU is untested, and its known multi-day cost is left out of the verdict. **Major**
- **Element.** U_TAU = 1 day. "The v7n fact patterns (TR1, RM1, KF1, SP2) are re-run … and reported."
- **Problem.**
  - Every counted pattern spans minutes: TC1 spans 3 minutes and J1 spans 15. Over that time the correlation exp(−Δt/1 day) is above .99, so no counted pattern constrains U_TAU.
  - K11 records that v7p's persistence moves SP2's best gap to 0, with a ratio of 1.00. The one consequence the new rule is known to break is therefore reported but not counted.
- **Fix.**
  - Count SP2 and TR1 in V7P, or register them as patterns that must not regress.
  - Add a pattern that spans days and reads U_TAU.

### A4. J1: the delayed covert retrieval is a full learning event, so recall d is set by the memory rules. **Major**
- **Element.** In J1 the delayed judgement is preceded by "an ordinary retrieval without feedback". The pattern registers recall d (delayed − immediate) at −.10 to .25, and the delayed gamma.
- **Source.** Rhodes & Tauber (2011) found a small memory benefit of delaying, g = .08. The delayed-JOL effect has a known self-fulfilling component: covert retrieval changes later recall (Spellman & Bjork 1992).
- **Problem.**
  - In v7n's rules a successful covert retrieval minutes after study earns RET0 growth: three massed retrievals take S from 0.2 to 4 days (K11). A failure halves S.
  - So the sign and size of d come from RET0 and FAIL_FRAC, which K11 recommends removing, not from the judgement layer.
  - The same covert outcome o also enters the judgement (K_O) and then causes the later recall. The delayed gamma is therefore partly built in.
- **Fix.**
  - Report d and the delayed gamma under a variant in which the covert attempt does not update memory. That separates monitoring from the self-fulfilling part.
  - Either register d against that variant only, or state that d tests the retrieval rule, not the judgement layer.

### A5. J1 bands are not derived from the cited numbers. **Major**
- **Element.** Immediate gamma .15–.55; delayed ≥ .60 and at least .20 above immediate. The cited support is "resolution g .93".
- **Source.**
  - g = .93 is a standardised meta-analytic effect size for the difference in gammas. It is not a difference in gamma units.
  - K8 records that the absolute gammas were not read. The commonly cited .38 and .90 for Nelson & Dunlosky (1991) are secondary.
- **Problem.** The gamma-unit bands have no source. Also unstated:
  - whether each item gets one judgement (immediate or delayed, as in Nelson & Dunlosky's within-subject design) or both;
  - the SD behind recall d (per-learner condition means, or items).
- **Fix.**
  - Take the bands from Nelson & Dunlosky's or Rhodes & Tauber's reported gammas, after reading them.
  - State that items are assigned to one condition within each learner.
  - Compute d on per-learner condition means.

### A6. J3: the "self-assessed percentile" is not the quantity the source measured. **Blocking**
- **Element.** J3 statistic. The judged score is the mean of the item judgements, "turned into a percentile against the true mean and SD of scores".
- **Source.**
  - In Kruger & Dunning (1999) and Ehrlinger et al. (2008), participants estimated their own percentile directly, a comparative judgement. They estimated their raw score separately.
  - In Kruger & Dunning Study 3, top performers underestimated their percentile because they misjudged their peers (false consensus). Their raw-score estimates were relatively accurate, and their percentile estimates rose after they saw peers' tests.
  - The bands (≈ 61 and ≈ 73) are percentile judgements.
- **Problem.** The registration converts a judged raw score into a percentile using the true distribution of scores, as if every learner knew it exactly. The statistic therefore measures raw-score calibration plus regression. It cannot contain the comparative component that produces the top quartile's underestimate. A pass or fail against percentile-judgement bands says nothing about how well the model reproduces them.
- **Fix**, either of:
  - model a comparative judgement explicitly: own judged score against a believed peer distribution, plus the better-than-average shift;
  - or retarget J3 to the raw-score estimates by quartile that Kruger & Dunning and Ehrlinger et al. report.

  In either case, use the empirical CDF, not a normal approximation.

### A7. J3 and J4: the judgements and the score are on different scales. **Major**
- **Element.** "After a multiple-choice test … an item recalled during the test has o = 1. For any other item … no outcome term." The judged score is the mean of these judgements.
- **Problem.**
  - The judgements estimate the chance of recall: p_now and p_dur are recall probabilities.
  - The score being judged is MC accuracy, which includes recognition and a guessing floor.
  - Weak learners get much of their MC score from guessing and recognition, which their judgements leave out. Their judged score is pushed down relative to their actual score.
  - The bottom-quartile percentile, J3's key cell, therefore depends on the guessing rate and the number of options.
- **Fix.** Make the post-test judgement a judgement of whether each MC answer is correct, which is what Kruger & Dunning and Ehrlinger et al. asked. Or report J3 under recall-format tests as well.

### A8. J3: the test's reliability sets the size of the quartile pattern, and it is unspecified. **Major**
- **Element.** The MC test: number of items and difficulty.
- **Source.**
  - Krueger & Mueller (2002) attribute the quartile asymmetry largely to regression, whose size is set by reliability.
  - Ehrlinger et al. report a test–retest reliability of .52 for percentile ranks.
- **Problem.** With an unstated test length, the bottom-quartile actual percentile (≈ 12–15 in the source) and the spread across quartiles are free. The pattern can be moved by test length alone.
- **Fix.**
  - Fix the test length to the source's (Kruger & Dunning used 20-item tests).
  - Report the split-half or test–retest reliability of the simulated score and require it to be near .5–.7.
  - Also report the actual percentile by quartile.

### A9. J4: the construct, the scale and the source differ from Gignac & Zajenkowski. **Major**
- **Element.** J4 Glejser slope, |β| ≤ .15, computed on self-assessed and actual percentiles.
- **Source** (author PDF, checked).
  - Self-assessed intelligence was a comparative 1–25 trait rating made *before* the test.
  - Raven's APM scores were converted to percentiles by age norms, then to normal z and IQ scores.
  - Glejser r = −.05 [−.11, .02], N = 929.
- **Problem.**
  - The registration uses post-test item judgements, which are postdictions, and raw percentile ranks. Percentiles are bounded and uniform, so absolute residuals shrink at both ends by construction.
  - The logit-to-probability compression of the judgements gives low and high scorers less judgement variance.
  - Either effect can produce or hide heteroscedasticity that has nothing to do with monitoring.
  - The DK test from this one study is contested: Dunkel et al. (2023) found a modest effect in representative data.
- **Fix.**
  - Convert both variables to normal scores as Gignac & Zajenkowski did.
  - Also run the quadratic test and report the LOESS shape.
  - Prefer a pre-test comparative self-rating, if the model has one, to match the source.
  - Note that the source finding is contested.

### A10. J2: the cycle-2 effects are built in by A = 0.5 and u. **Minor**
- **Element.** J2's underconfidence on cycle 2 and its gain in gamma.
- **Problem.**
  - The cycle-2 judgement is anchored on the cycle-1 outcome (A = 0.5), and recall persists through u. Both the underconfidence and the gamma gain follow almost necessarily, as Finn & Metcalfe's mechanism predicts.
  - It is unclear whether "mixed with that outcome" applies to the next judgement or to a judgement made right after the test.
- **Fix.**
  - State when the anchoring applies.
  - Report J2 at A = 0 so the share carried by anchoring is visible.
  - Keep A out of any later fit to J2.

### A11. The difficulty rule moves calibration levels away from the sources. **Minor**
- **Element.** In every paradigm, difficulty is set so that first-test recall is .45.
- **Problem.** Calibration bias depends on base recall (the hard–easy effect). So J2's cycle-1 band and J3's levels depend on whether the source's recall was near .45.
- **Fix.** For J2 and J3, match the source's observed first-test or score level, not .45.

---

## B — v7q: study choice that reads the judgements

### B1. T1: the program arm differs in strategy as well as control. **Blocking**
- **Element.**
  - Program control: "each event a retrieval attempt with the answer shown" for all 120 events.
  - Learner control: mostly rereads (P(test) ≈ sigmoid(−2) ≈ .12), with dropping.
- **Source.** In Karich et al. (2014) and Niemiec et al. (1996), the two arms deliver the same instructional events. The program decides sequence, pace or amount; the learner arm decides them itself. Neither forces retrieval practice in one arm.
- **Problem.**
  - T1 mostly measures the testing effect (Rowland g ≈ .5–.7) plus the cost of dropping. Control itself is a small part of it.
  - It is bound to come out strongly negative; K10 reports that v7q gave d ≈ −0.7. A failure here is not evidence against the control mechanism.
  - The same confound biases T2: able learners succeed more often on tests, so they gain more from an all-test program.
- **Fix**, either of:
  - a yoked program arm that receives the same event types and amounts as a learner-control partner, with only the item order and timing set by the program (as in the honour and dishonour designs of Kornell & Metcalfe 2006 and Tullis & Benjamin 2011);
  - or a program arm with the same reread and test mix, varying only who picks the items.

  Keep the all-test arm as a reported reference.

### B2. R1: the band comes from surveys, not from the flashcard paradigm simulated, and it is built in. **Blocking**
- **Element.** R1, "share of self-chosen events that are tests" between .08 and .25. Sources cited: Karpicke, Butler & Roediger 2009 (11% and 18%) and Kornell 2009.
- **Source.**
  - Karpicke et al. (2009) report the share of *students* who listed self-testing among their strategies for open textbook study (10.7%). They also report a hypothetical forced choice after reading a chapter (18%).
  - In the item-level flashcard choice that v7q simulates, the lab data differ:
    - Karpicke (2009) Exp. 2: after a first recall, the choices were test .25, restudy .15 and drop .60, so tests were about 62% of the items kept;
    - Kornell & Son (2009): learners "chose the test mode most frequently";
    - K8 §7.4: "flashcards favour testing".
  - Kornell (2009) is a spacing study and gives no test share.
- **Problem.**
  - The band's unit (students reporting a strategy) and its task (text study) do not match the statistic. The lab evidence for the matching paradigm lies outside the band.
  - B0 = −2.0 makes the base P(test) .12, which is inside the band, as K8's design note intended ("initialised so that … about 11–18% … are retrieval"). The first R1 statistic is therefore a calibration target, not a test.
- **Fix.**
  - Retarget R1 to Karpicke (2009) Exp. 2 or Kornell & Son (2009), with the choice set they offered.
  - Or keep the survey band but compute a student-level statistic: the share of learners for whom testing is the main strategy.
  - Declare B0 as fitted to whichever band is used, and test only the session-4 − session-1 drift.

### B3. R4: the statistic differs from the source, and the matching-paradigm value is outside the band. **Blocking**
- **Element.** R4, r(test share, day-11 recall) between .10 and .45. Source cited: Hartwig & Dunlosky (2012), gamma .28.
- **Source.**
  - Hartwig & Dunlosky's .28 is a Goodman–Kruskal gamma between a yes/no endorsement of self-testing and *self-reported GPA* across courses. Gamma on a dichotomous predictor is much larger than the equivalent r.
  - In the item-level paradigm v7q simulates, Karpicke (2009) Exp. 2 found r(test share, final recall) = .66 (K10 D3).
- **Problem.**
  - The scale differs (gamma against r).
  - The outcome differs: GPA against recall of the very items practised.
  - The paradigm differs.
  - A simulation that reproduced the lab value would fail R4.
- **Fix.** Retarget to Karpicke (2009) Exp. 2 (r ≈ .66, the drop share r ≈ −.58), or compute a gamma between a dichotomised test preference and a general achievement score. Note that both sources are observational. Per K8 and I1 §1c, a causal claim needs assigned arms (R1's condition).

### B4. S2: overconfidence contains −p, so its negative correlation with recall is guaranteed. **Blocking**
- **Element.** S2, r(mean judgement − mean true chance of recall at the end of session 4, day-11 recall) ≤ −.10.
- **Source.**
  - Dunlosky & Rawson (2012) measured accuracy as learners' judgements of whether their own answers were correct, during practice to a criterion of three answers judged correct. The final test was two days later.
  - In Study 1 accuracy was *manipulated*. The effect "could not be explained by … trials to criterion".
- **Problem.**
  - Day-11 recall correlates strongly with the model's internal p. Judgements are compressed by bias and noise, so they vary less than p.
  - Hence r(J − p, recall) ≈ −r(p, recall) × (sd p / sd(J − p)) < 0 whatever the control rule does. If judgements were constant, S2 would pass easily.
  - "True chance of recall" is also an internal quantity that the source never observed.
- **Fix.**
  - Test the causal claim as Study 1 did: branch the same learners, shift bias_i (or φ) for one arm, and register the day-11 recall difference. Report the trials used.
  - If an individual-differences version is kept, use an observable measure of overconfidence (judged correct against actually correct during practice). Partial out ability and the item level of p, as Study 2's controls did.

### B5. C5: the drop trigger and the band do not match the sources. **Major**
- **Element.**
  - Items are dropped when the judgement exceeds J_KNOWN = 0.8.
  - The C5 band is −.15 to −.01.
- **Source.**
  - K8 §3.11: "The drop criterion is roughly one correct recall."
  - The costs observed are −.02 to −.04: .59 against .61 and .33 against .36 (Kornell & Bjork 2008); .35 against .39 (Karpicke 2009).
- **Problem.**
  - Judgements after a reread are fluency only, so items cross 0.8 after rereads. The source says only 8–13% of drops come before any success.
  - The band allows a cost about four times the source's. K10 shows that v7q produced −.13 to −.15, which this band would have passed.
- **Fix.**
  - Trigger dropping on an in-session success, as in K10's P_DROP shares.
  - Tighten the band to about −.06 to −.01, and report the cost separately for learners who drop hard items.

### B6. T2: weak sources and a confounded comparison. **Major**
- **Element.** T2, r(ability, paired gain) > .05, from Niemiec et al. (1996) and Scheiter & Gerjets (2007), direction only.
- **Problem.**
  - Both sources are review statements. The primary studies K10 read in full show no Ability × Control interaction; in Schnackenberg, lower ability gained more.
  - The all-test program arm (B1) favours able learners.
  - Ceiling effects at day 11 compress the able learners' gains.
- **Fix.** Mark T2 as "target in doubt", as C later does. Compute it against the yoked program arm from B1.

### B7. Shares from forced-choice survey answers are applied as per-event or per-session hazards. **Minor**
- **Element.**
  - The policy "in order 0.72" combines "due soonest" and "planned".
  - Dropped items return with chance 0.4 at every session start.
- **Source.** The Kornell & Bjork / Hartwig & Dunlosky survey asks what to study next across courses, and asks once whether a known item is studied again later.
- **Problem.**
  - "Due soonest" has no counterpart within a single 20-item list.
  - A return chance of 0.4 per session compounds to about .78 over three sessions.
- **Fix.** State these as modelling choices, not targets. If 36–46% is meant to be the share of dropped items ever revisited, convert it to a per-session rate.

### B8. The fitted judgement layer is not identified. **Minor**
- **Element.** "Built on v7p5's fitted judgement layer."
- **Problem.** The registration does not say which statistics v7p5 was fitted to. S2 and R1 read the same bias and φ.
- **Fix.** List the fit targets, and confirm that none of B's statistics was among them.

---

## C — v7q4: dropping after a recall, and uptake of optional practice

C carries over B's R1, R4 and S2 unchanged, so **B2, B3 and B4 remain blocking here**. B1's all-test program arm is also still the comparison for T1.

### C1. ST1 cannot reach its band in this design. **Blocking**
- **Element.** ST1, the share of learner-sessions in the fixed block (20 items, 30 events) in which every item is dropped. Band .33–.43, from Kornell & Bjork 2008. Items are dropped only after a successful self-test.
- **Source.** In Kornell & Bjork (2008), each flashcard presentation was a recall attempt followed by the answer. A 10-minute block gave about 5.3 presentations per item (106 over 20 pairs). The 33–43% is the share of *learners* who emptied a fresh list in a single session.
- **Problem.**
  - To empty the list in one session, a learner needs 20 successful self-tests within 30 events. That is 1.5 events per item, against the source's 5.3.
  - About 12–18% of events are tests (R1's rule), giving roughly 4–5 tests per session. Even a pool of dropped items carried across sessions (with a 0.6 chance of staying dropped) stays far below 20.
  - ST1 is therefore near 0 by construction. A failure would say nothing about the stopping rule.
  - The denominator also differs: learner-sessions with items carried over, against learners on a fresh list.
- **Fix.**
  - Run ST1 in a Kornell & Bjork harness: a fresh 20-item list, one session, about 100 event slots, every event a recall attempt followed by the answer, and the session ending when the list is empty.
  - Use learners as the denominator.

### C2. T1 is registered against the opt-in design, but the sources for that design predict a clear loss. **Blocking**
- **Element.** T1 at −.15 to .20, "registered against the opt-in design, the design of the computer-based instruction studies in Karich et al."
- **Source.**
  - Karich et al. (2014) was read only at abstract level (K8). Nothing read says its studies were opt-in.
  - K10 reports, for the opt-in, end-any-time design, Tennyson (1980): 53% against 73% on the posttest. K10's own conclusion: "opt-in and end-any-time, learner control should lose clearly … T1's band should be registered per design."
  - The near-zero result belongs to the full (opt-out) default (Schnackenberg: 35.6 against 34.7 of 52).
- **Problem.**
  - The band contradicts the evidence for the very design it is attached to.
  - The program arm is still the all-test arm (B1).
- **Fix.**
  - Register T1 per design: opt-in against Tennyson (a clear loss, a band such as d ≤ −.3) and opt-out against Schnackenberg (|d| ≤ .2).
  - In both, use a program arm that gives the same kinds of event in the amount an adaptive program would. Tennyson's adaptive arm used 73% of instances.

### C3. Uptake is drawn independently per event, but Tennyson measured a decision to stop. **Major**
- **Element.** "Each offered event is taken with chance sigmoid(logit(base) + 0.5 z)."
- **Source.** In Tennyson (1980), learner-control students decided whether to continue receiving instances or go to the posttest. The 41% is the point at which they stopped. Schnackenberg's percentages are per optional screen in a fixed sequence.
- **Problem.** Independent per-event draws spread the 41% evenly across four days. This is spaced practice, whereas Tennyson's learners took instances up front and then stopped. The two schedules have very different retention under the simulator's spacing rules, so T1 under opt-in depends on this choice.
- **Fix.**
  - Model opt-in as a stopping hazard per session or per list, tuned to give 41% overall.
  - Keep per-event draws for opt-out, matching Schnackenberg's skip-a-screen design.

### C4. A deterministic drop at the first success does not reproduce the source's shares, and C5 risks a degenerate regime. **Major**
- **Element.** "An item is dropped after its first successful self-test in a session."
- **Source.** Drops after 0, 1, 2 and 3+ successes are about .08–.13, .63–.68, .19 and .06 (Kornell & Bjork 2008, Exps 3–4; K10 D1). The citation of Karpicke (2009) for these shares is wrong: there, choices were offered only after a first recall.
- **Problem.**
  - The rule gives 0, 1, 0 and 0.
  - With few self-tests (C1), few items are ever dropped, so C5 (dropping against no dropping) may land near 0 and fail the −.01 limit. That failure would come from the test share, not from the cost of dropping.
- **Fix.**
  - Use K10's success-indexed hazard plus a small drop rate after rereads.
  - Report the number of drops per learner beside C5, and treat C5 as untestable if fewer than about 3 items per learner are ever dropped.

### C5. The inputs are presented as findings. **Minor**
- **Element.** The 35–48% and 68% uptake, and the 1.2–2.3× ability ratio, are inputs.
- **Problem.** They are inputs, not outcomes, so they must not be reported later as reproduced patterns.
- **Fix.** Mark them "set, not tested".

---

## D — v7s: item memory as a multiscale cascade

### D1. SP8 runs a fixed number of retrievals, where Bahrick's sessions ran to criterion. **Blocking**
- **Element.** SP8: "13 sessions 56 days apart ÷ 26 sessions 14 days apart (two retrievals with the answer each)", band .80–1.25.
- **Source.**
  - Bahrick et al. (1993) relearned to criterion in every session. K11 1.4 notes that "longer gaps also got more trials (Cepeda et al. 2008 make this point)".
  - Four subjects, 300 pairs each.
- **Problem.**
  - Bahrick's "comparable" retention compares sessions with unequal numbers of trials: the 56-day sessions had more trials each.
  - The registered design gives the 56-day arm half the retrievals (26 against 52).
  - Equality in the simulation and equality in the source are different claims, so the band cannot be read either way.
- **Fix.**
  - Relearn to criterion in each session: retrieval with the answer until one success, with a cap.
  - Report the total trials per arm.
  - Keep the fixed-trial version only as a reported diagnostic.

### D2. SP7 and SP11 move a within-session, no-feedback design to days with feedback. **Major**
- **Element.**
  - SP7: three reviews on days 1, 8 and 15 against three massed on day 15, test on day 22, ratio ≥ 2.
  - SP11 is the same arms as d, .5–1.0.
- **Source** (lab copy, checked).
  - Karpicke & Bauernschmidt (2011) taught Swahili–English pairs to one correct recall, then gave three repeated *tests* in the same session, without feedback.
  - Absolute spacing was 15, 30 or 90 *trials* (8.5 s per trial). Massed was 0-0-0.
  - Final test one week later: massed .26, against .25 for one recall. Long spacing gave about 200% more.
- **Problem.**
  - The ≥ 2 ratio comes from spacing over minutes, with tests only. The registered design spaces over days, shows the answer, and delays the massed arm's first retrieval by two weeks.
  - That confound is separate: Karpicke & Roediger found the delay before the first retrieval matters.
  - A pass is very likely at day scale and says little. The minutes-scale version would test the cascade's fast stores, where it is most fragile (τ_1 can be as short as 4 minutes).
  - SP11 scores the same two arms again, so one comparison counts twice in "9 of 9".
  - SP11's d depends on facts per learner and on the ability SD, unlike Latimier's pooled between-subject g.
- **Fix.**
  - Run SP7 as Karpicke & Bauernschmidt did: learn to one recall, three no-feedback tests at 0 or about 30 trials apart, final test at 7 days.
  - Drop SP11 or make it a different comparison (for example Cepeda 2006's 47.3% against 36.7%).
  - Fix the number of facts per learner, and compute d across learners.

### D3. The fit includes the zero-gap arm, which is the denominator of the tested ratios. **Major**
- **Element.** The fit targets "recall after criterion training plus a massed session 2 at 1, 7, 35 and 70 days" (Cepeda's zero-gap surface). The ratios tested are best ÷ zero gap at RIs 7, 35 and 70 (SP2, SP2-RI).
- **Problem.**
  - The zero-gap arm of the spacing design is fitted at the same RIs where the ratios are tested. "No spacing statistic used in the fit" holds only for the numerator.
  - The targets are not data. They are Cepeda's smoothing surface, which K11 shows misfits the observed ratios (1.04, 1.33 and 1.73 against 1.10, 1.59 and 2.11).
  - The value .98 at 1 day is an extrapolation outside the tested RIs (7–350).
  - Fitting to the surface's zero-gap levels pulls the simulated ratios towards the surface's ratios, which are too low. The ratio bands may then fail because of the fit target.
- **Fix**, either of:
  - fit the session-1 forgetting curve on data outside the spacing design (MCM's procedure; for example Cepeda et al. 2009 Exp. 2's session-1 tests, or a separate forgetting study), and treat zero-gap recall as a check;
  - or keep the fit and test absolute recall at the best gap together with the location of the optimum, not the ratio.

  Drop the 1-day point.

### D4. "Criterion training" here is not Cepeda's criterion. **Major**
- **Element.** "Criterion training means a study and three retrievals with the answer, minutes apart."
- **Source.** Cepeda et al. (2008) trained "to a criterion of one perfect recall for each fact" (61–96 questions for 32 facts). Each item ended on exactly one success after a variable number of failures followed by the answer.
- **Problem.**
  - A fixed three retrievals gives easy items three successes, each worth ϵ_R (up to 9 times a study), and leaves hard items unlearned.
  - In MCM the state after session 1 is what places the ridge (K11, conclusion 4). The fit would compensate in the mean but not in the spread across items, which drives the long-RI tail.
  - Session 2 is described as two retrievals "at once". Cepeda ran the whole list through twice, so the lag within session 2 was several minutes. That matters when τ_1 can be 4 minutes.
- **Fix.**
  - Train to one correct recall per item, with feedback after failures and no separate study unless Cepeda's procedure had one (check).
  - In session 2, separate the two passes by the list length.

### D5. SP2-RI's ratio band at RI 7 fails Cepeda's own tested data. **Major**
- **Element.** SP2-RI requires best gap ÷ RI ≥ .2 at RI 7 and ≤ .12 at RI 350, with the best gap taken as the argmax over an 11-point grid.
- **Source.**
  - Cepeda's *best tested* gap at RI 7 was 1 day (1/7 = .14). The value of about 3 days (43%) is an interpolated optimum.
  - The ratio targets (1.10, 1.59, 2.11, 1.77) come from Cepeda's sparser grids (6–7 gaps).
- **Problem.**
  - The statistic is a grid argmax, but the band comes from interpolation. A simulation that matched Cepeda's cell means would fail at RI 7.
  - A maximum over 11 gaps is biased upward against Cepeda's maximum over 6–7 gaps.
- **Fix**, either of:
  - interpolate the simulated optimum the way Cepeda did, and evaluate the ratios at Cepeda's own tested gaps for each RI;
  - or set the RI-7 band from tested gaps (best ≤ 2 days, ratio ≥ .14).

### D6. SP3 and SP4 use Cepeda 2009's materials and procedure without saying so. **Major**
- **Element.** SP3 (RI 168) and SP4 (RI 10) on the trivia-calibrated harness. SP4's band is a best gap of 1–3.
- **Source.**
  - Exp. 1 used Swahili–English pairs, not trivia. The best tested gap was 1 day, and the fitted optimum was 3.7 days, which is outside 1–3.
  - Exp. 2 used obscure facts and object names. Their optima differed (25.6 against 37.1 days). Its zero gap was 20 minutes, not about 3, and session 1 was a fixed three tests.
  - The gap grids are unstated.
- **Fix.**
  - State each harness's materials (difficulty), session-1 procedure, zero-gap lag and gap grid, taken from Cepeda et al. (2009).
  - Let SP4's best-gap band include 4.

### D7. SP5's recognition gains are smaller than recall's by construction. **Minor**
- **Element.** SP5 requires recognition's gain (best ÷ zero) to be smaller than recall's.
- **Source.** In Cepeda et al. (2008), recognition followed the recall test in the same final session.
- **Problem.**
  - A 5-option test has a .2 guessing floor and a near-ceiling top, which compress ratios whatever the memory model.
  - Whether the recall test comes first is unstated.
- **Fix.**
  - Run recognition after recall.
  - Compare gains in a corrected-for-guessing metric, or use differences instead of ratios.

### D8. The fit targets and seed handling are overprecise or loosely stated. **Minor**
- **Element.** TR1 is fitted to Rowland's g of .03, .56 and .99 with tolerance .15. The fit uses seed 0, and seed 0 is also among the test seeds.
- **Problem.**
  - Rowland flags the with-feedback cells (.99) as small-k, with no confidence intervals ("caution is advised").
  - The loss is written as "squared differences divided by tolerances"; it should be ((x − t)/tol)².
  - Seed 0 appears in both the fit and the test.
- **Fix.**
  - Widen the .99 tolerance to about .3.
  - Write the loss as ((x − t)/tol)².
  - Test on seeds 1–3.

### D9. The difficulty rule is unstated. **Minor**
- **Element.** Which difficulty distribution D's harnesses use.
- **Problem.**
  - If A's rule (first-test recall .45 per paradigm) applies, it overrides the calibrated levels in every spacing harness.
  - The parameter range allows a slowest store of under a day (for example τ_1 = .003, ν = 3, K = 6). The zero-gap targets at 35–70 days should exclude it, but no check is stated.
- **Fix.**
  - State the difficulty rule.
  - Reject draws whose slowest τ is shorter than the longest RI tested.

### D10. SP6 and SP2 at RI 70 look sound

SP6's relative-schedule design (same first and last review, |d| ≤ .2) is consistent with K11's target, apart from the d denominator noted in D2. SP2 at RI 70 is well formed: the grid contains Cepeda's tested gaps, and the band ≥ 1.5 sits below the observed 2.11.

---

## Summary by severity

| Reg. | Blocking | Major |
|---|---|---|
| A | J3 percentile not the source's quantity (A6) | TC1 passes without u (A1); TC1 bands open-ended (A2); U_TAU untested (A3); J1 recall d set by the retrieval rules (A4); J1 bands not derived (A5); scale mismatch in the MC judgement (A7); test reliability unspecified (A8); J4 construct and scale (A9) |
| B | T1 program arm all-test (B1); R1 band from surveys and built in (B2); R4 gamma vs r and wrong paradigm (B3); S2 mechanically negative (B4) | C5 drop trigger and band (B5); T2 sources and confound (B6) |
| C | ST1 impossible in the design (C1); T1 band contradicts the opt-in evidence (C2); B2, B3 and B4 inherited | uptake as per-event draws (C3); deterministic drop and C5 degeneracy (C4) |
| D | SP8 fixed trials vs to-criterion (D1) | SP7/SP11 trial scale moved to days and double-counted (D2); zero-gap denominator fitted (D3); criterion training (D4); SP2-RI RI-7 band vs grid argmax (D5); SP3/SP4 materials and procedure (D6) |
