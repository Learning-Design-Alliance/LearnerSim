# Test-case candidates for the design evaluator, from learning-wiki

Wiki read: learning-wiki at commit `495415632` (10 Nov 2026), a local read-only clone. Written 13 Nov 2026. This is a
list of candidates. Nothing here has been run.

**What this is for.** The evaluator (`README.md`, `SPEC.md`, `levers.yaml`, `HOLES.md`) has so far been tried on five
designs it was partly shaped around. This file lists published findings that could test it in two ways: **(A)**
known-answer and structurally varied designs (buckets 1 to 4), and **(B)** designs on which the model's mechanisms
predict different things, so that running them shows which mechanism carries a result (bucket 5). Mechanism names are
the owners in `../mechanism_map.yaml`. The switches are the worlds in `levers.yaml` and the clean arms in
`../clean_switches.py`.

**How the evidence is reported.** Each candidate gives the claim page's own `q`/`i` codes (`q4` is a pre-registered
trial or well-powered meta-analysis, `q3` a peer-reviewed experiment or systematic review; `i` is the bin of the effect
size, and `i?` means no effect size was printed). Numbers are quoted exactly as the page gives them. Where a page does
not state the population, this file says so and does not guess. Almost every claim page is `status: review`, which
means a model wrote it and no person has checked it (`verified` is absent). Every candidate inherits that caveat.

**The evaluator's range decides what "expressible" means.** The simulator is calibrated for ages 8 to 11 and school
maths (`levers.yaml` `population.age_years`, `subject`). Every adult candidate therefore compiles with OUT-OF-RANGE
holes and runs as an extrapolation (design (d) is the precedent: level 0). Structural expressibility is judged
separately: can the spec state the arms at all? "Yes" means the arms map onto existing levers. "Partly" means at least
one lever is approximated, or the population is out of range. "No" means a lever the design needs is a hole.

## Summary table

Strongest first within each bucket. "Adult" means the page states an adult or post-secondary population. "n/s" means
the claim page does not say.

| # | wiki path (type) | bucket | mechanisms (mechanism_map.yaml) | expected outcome (claim, codes) | adult | expressible |
|---|---|:-:|---|---|:-:|---|
| 1 | claims/retrieval-practice-improves-retention, via elements/retrieval-practice (element) | 1 | response-and-within-task-learning, item-memory, memory-forgetting | test > restudy, g = 0.50 (q4 i2); 61% vs 40% at 1 week (q3 i3) | mixed (R&K: undergraduates) | partly: restudy has no time and no quitting; the evaluator's current answer (restudy wins) contradicts this |
| 2 | claims/spaced-practice-improves-retention, via patterns/spaced-learning (pattern) | 1 | spacing, memory-forgetting | spaced > massed, 36.7% → 47.3% (q4); d = 1.1 in 1,354 adults (q3 i3) | yes (Cepeda 2008, Rohrer & Taylor) | yes structurally; adults out of range |
| 3 | claims/spaced-retrieval-outperforms-restudy (claim cited by patterns/spaced-learning) | 1 | spacing, response-and-within-task-learning | spaced retrieval > massed retrieval, g = 0.74 (q4 i2) | n/s | yes |
| 4 | claims/spaced-beats-massed-and-control-financial-knowledge, via patterns/spaced-learning | 1 | spacing, attribution-persistence (dose) | spaced > massed d = .66; spaced > control d = .39; massed = control (q3 i2) | n/s | yes structurally (three arms, one with no practice) |
| 5 | claims/feedback-enhances-retrieval-practice, via elements/feedback | 1 | misconceptions (correct_error), response-and-within-task-learning | quizzing with feedback g = 0.537 vs without g = 0.374 (q4 i2) | mixed (classroom studies) | no: `feedback.none` is a hole |
| 6 | claims/interleaving-criterial-test-benefit-physics | 1 | discrimination | interleaved > blocked homework, d = 0.40 and d = 0.91 (q3 i2) | yes (undergraduate physics) | partly: order maps; physics and adults out of range |
| 7 | claims/worked-examples-improve-math-performance, via elements/worked-examples | 1 | cognitive-load, transfer-span | worked examples > problem solving for novices, same-structure problems only (q3 i?) | partly (Year 9, Year 11 and university) | partly: worked example = assisted attempt |
| 8 | claims/planning-prompts-increase-mooc-completion | 1 | attribution-persistence, goals-behaviour | +29% completion rate (q3 i?) | MOOC learners, ages n/s | no: no planning lever; self-paced not represented |
| 9 | claims/interleaving-limited-for-math-texts-and-words | 2 | discrimination | words: blocking wins, g = -0.39; maths g = 0.34 (q4 i1) | n/s (meta-analysis) | partly: words run in the fact paradigm |
| 10 | claims/expanding-versus-uniform-retrieval-no-difference, via patterns/spaced-learning | 2 | spacing, item-memory | no difference, g = 0.034 (q4 i0) | n/s | yes |
| 11 | claims/extra-massed-math-practice-no-test-benefit | 2 | response-and-within-task-learning, effort-state, attribution-persistence | 4 vs 2 massed problems: 49% vs 46%, p = 0.8 (q3 i?) | yes (undergraduates) | yes structurally |
| 12 | claims/worked-examples-less-effective-with-expertise and claims/expertise-reversal-effect, via elements/fading | 2 | cognitive-load | guidance helps novices, is redundant or harmful for experts (q3 i?, review) | partly (Kalyuga 1998: electrical trainees) | partly: design (b) already runs it |
| 13 | claims/feedback-improves-learning, claims/layered-feedback-negative-total-effect, claims/elaborated-not-superior-to-kr-feedback | 2 | misconceptions (none carries feedback content) | over 38% of 607 feedback effects negative (q4 i2); layered feedback B = −0.83 (q3 i?) | n/s | no: `feedback.explanation` is a hole |
| 14 | claims/spaced-education-no-overall-benefit-housestaff, via designs/spaced-education-spacing-testing-effect-model (design) | 2 | spacing, memory-forgetting | RR 0.90, not significant (q3 i?) | yes (internal-medicine housestaff) | partly: adults out of range |
| 15 | claims/retrieval-practice-improves-retention (Roediger & Karpicke subclaims) | 3 | item-memory (MEM_FAST), response-and-within-task-learning, familiarity-recognition | restudy ahead at 5 minutes; testing ahead at 2 days and 1 week (q3) | yes (undergraduates) | partly: same arms as (a) plus an immediate check |
| 16 | claims/proportionality-rule-long-spacing-weeks, via patterns/spaced-learning | 3 | spacing, memory-forgetting | short RI: 0-day .42 > 7-day .24; 7-day RI: .06 < .14 (q3 i?) | n/s | yes (fact paradigm if words) |
| 17 | claims/productive-failure-improves-conceptual-learning, via elements/worked-examples | 3 | cognitive-load, response-and-within-task-learning, lesson-attachment | problem first g = 0.36 on conceptual knowledge, reversed for second to fifth graders (q4 i1) | mixed; the reversal is inside the model's age band | partly: problem_solving compiles to retrieval; no conceptual output |
| 18 | claims/retrieval-failure-reduces-benefit, via elements/retrieval-practice | 3 | response-and-within-task-learning (RE_C, FAIL_LEARN), misconceptions | initial recall ≤ 50% with no feedback → no reliable testing effect (q4 i?) | n/s | partly: initial success is not settable; no-feedback is a hole |
| 19 | claims/spaced-education-benefit-interns-only, via designs/spaced-education-spacing-testing-effect-model | 3 | spacing, known-state | interns RR = 0.83; junior and senior residents RR = 1.01 (q3 i?) | yes | partly: thirds by prior attainment |
| 20 | claims/lower-prior-knowledge-learners-score-higher-with-full-than-completion-worked-examples | 3 | cognitive-load | low prior knowledge: full > completion (p = .05); high prior knowledge reversed, not significant (q3 i?) | n/s | partly: assist_share is set per session, not per step |
| 21 | claims/pretesting-can-harm-motivation | 3 | attribution-persistence, effort-state, response-and-within-task-learning | pre-tests lower persistence but raise post-test scores among completers (q3 i?, n = 399) | yes ("adult learners", MOOC) | partly: completion exists; self-paced and adults are not represented |
| 22 | claims/counting-days-benefits-lower-gpa-students (+ counting-questions-procrastination-pattern) | 3 | spacing, attribution-persistence | the counting-days benefit interacts negatively with prior GPA (q3 i?) | GPA-based; setting n/s | no: learner-scheduled practice is not represented |
| 23 | claims/generalization-needs-explanatory-feedback-and-prior-knowledge | 3 | misconceptions, transfer-span | feedback type × confidence b = −.08; lecture × pretest b = .11 (q3 i?) | n/s | no: explanatory feedback and transfer checks are holes |
| 24 | claims/interleaved-practice-beats-blocked-delayed-test-rohrer-2019 | 4 | discrimination, spacing | heavy interleaving 61% vs 38%, d = 0.83 at one month (q4 i3) | no (seventh grade) | partly: ages 12 to 13 are just out of range |
| 25 | claims/spaced-recall-quizzes-improve-long-term-retention-fundamental-math-concepts (+ testing-effect-persists-without-immediate-feedback) | 4 | spacing, memory-forgetting | 6-month retention 81.6% vs 77.3% (q3 i?) | post-secondary prep (USMAPS), ages n/s | partly: a 180-day check is allowed; no-feedback is a hole |
| 26 | claims/dropout-long-isi-similar-performance-fewer-trials + claims/short-isi-dropout-lower-performance, via patterns/spaced-learning | 4 | item-memory, spacing, known-state | dropping items once correct: long ISI gives equal performance with fewer trials; short ISI is worse (q3 i?) | n/s | no: no per-item dropout and no within-session ISI |
| 27 | claims/pretesting-enhances-learning, via elements/retrieval-practice | 4 | response-and-within-task-learning (FAIL_LEARN), lesson-attachment | a pretest at floor, then reading > extra study time (q3 i3) | yes (undergraduates) | partly: retrieval before the lesson; no potentiation channel |
| 28 | claims/srl-mc-practice-to-one-correct-answer | 4 | known-state, attribution-persistence | self-regulated learners stop after about one correct answer per item (q3 i?) | yes (undergraduates) | partly: emulated as a fixed mastery rule; choice not represented |
| 29 | P1: claims/exp2-no-testing-effect-identical-problems vs claims/spaced-practice-benefit-reflects-transfer-not-item-memorization + claims/retrieval-practice-improves-transfer | 5 | item-memory vs response-and-within-task-learning / memory-forgetting | the testing benefit is smaller on new items (d = 0.40 transfer vs g = 0.50 retention); van Gog: no benefit with identical problems | yes (university and vocational students) | no: checks cannot be restricted to practised items or to new items |
| 30 | P2: claims/interleaving-not-spacing-persists-over-delay | 5 | discrimination vs spacing | interleaving > blocked with gaps held equal, 77% vs 38%, d = 1.21 (q3 i3) | no (fourth graders: **in range**) | yes |
| 31 | P3: claims/spacing-reduces-quiz-practice-performance vs claims/spacing-increases-calculus-retention | 5 | spacing / memory-forgetting vs item-memory vs attribution-persistence | practice .78 spaced < .81 massed; retention .77 spaced > .71 massed (q3) | yes (engineering undergraduates) | yes structurally |
| 32 | P4: claims/retrieval-failure-reduces-benefit vs claims/pretesting-enhances-learning | 5 | response-and-within-task-learning (RE_C vs FAIL_LEARN) vs misconceptions vs lesson-attachment | a failed retrieval helps only when the answer follows | yes (undergraduates) | partly |
| 33 | P5: Roediger & Karpicke reversal (#15) run with the switches | 5 | item-memory vs response-and-within-task-learning vs attribution-persistence | restudy wins short, testing wins long | yes | partly |

29 numbered candidates and 5 bucket-5 pairs. #15 and #33 use the same finding, once as a known answer and once as a
mechanism separator.

---

## Bucket 1: known answer, adults preferred

### 1. Retrieval practice versus restudy
- **Path:** `claims/retrieval-practice-improves-retention.md`, cited `[+S]` by `elements/retrieval-practice.md` (element).
- **What:** practice tests against restudying the same material.
- **Expected outcome:** testing beats restudy at a delay. "Meta-analysis of testing against restudy put the mean
  effect at g = 0.50, and the advantage grew with the length of the retention interval." (`q4 i2`, Rowland 2014, 159
  effect sizes from 61 studies). "An independent meta-analysis ... found g = 0.51, with the effect holding across
  education levels and item formats." (`q4 i2`, Adesope et al. 2017). "Repeated testing beat repeated study at a
  one-week delay, 61% against 40% recall" (`q3 i3`, Roediger & Karpicke 2006, n = 300 undergraduates). The page's
  `evidence_strength` is `strong`.
- **Population:** meta-analyses across education levels; Roediger & Karpicke used undergraduates. Adult: yes for the
  primary experiment.
- **Mechanisms:** response-and-within-task-learning (RE_C, FAIL_LEARN), item-memory, memory-forgetting,
  familiarity-recognition (restudy), attribution-persistence (only retrieval can fail and quit).
- **Expressible:** partly. `activity.retrieval` maps and `activity.restudy` approximates: restudy has no time, effort,
  quitting or attribution. **This is a known answer the evaluator currently gets wrong:** design (a) reports massed
  restudy ahead of both retrieval arms at 30 days (+0.063). It is the strongest single test in this file: the answer
  is at `q4`, and the sign is wrong now.

### 2. Spaced versus massed practice
- **Path:** `claims/spaced-practice-improves-retention.md`, cited `[+S]` by `patterns/spaced-learning.md` (pattern)
  and `elements/spaced-learning.md`.
- **Expected outcome:** "Across 271 massed-versus-spaced comparisons in verbal recall tasks, spaced presentation of the
  same study time raised final-test recall from 36.7% to 47.3% on average, and only 12 comparisons showed no benefit or
  a reversal" (`q4 i?`, Cepeda et al. 2006). "In a randomised experiment with 1,354 adults learning trivia facts, the
  best gap between two study sessions beat a same-session review by d = 1.1 on recall tested up to a year later"
  (`q3 i3`, Cepeda et al. 2008). With maths: "undergraduates who split four practice problems across two sessions a
  week apart scored 74% ... against 49% for those who worked all four in one session" (`q3 i?`, Rohrer & Taylor
  2007).
- **Population:** adults (Cepeda 2008) and undergraduates (Rohrer & Taylor 2007).
- **Mechanisms:** spacing (SPACE_RULE, SP_G2, HALF_MAX), memory-forgetting (KC_HALF).
- **Expressible:** yes, structurally: the `schedule` lever maps. Trivia runs in the fact paradigm (out of range); the
  permutation problems are maths procedures, so only the age is out of range. Hold practice equal and add a
  `no_quitting` world, because design (a) showed that quitting can carry a spacing result.

### 3. Spaced retrieval versus massed retrieval
- **Path:** `claims/spaced-retrieval-outperforms-restudy.md`, cited `[+M]` by `patterns/spaced-learning.md`. The slug
  says "restudy", but the title is "Spacing out retrieval practice produces better long-term retention than massing
  it".
- **Expected outcome:** "spacing out retrieval-practice episodes produces meaningfully better long-term retention than
  massing them" (`q4 i2`, Latimier et al. 2021, "medium effect, g=0.74", 39 effect sizes).
- **Population:** not stated on the page.
- **Mechanisms:** spacing, response-and-within-task-learning.
- **Expressible:** yes: this is design (a)'s comparison. The evaluator gives +0.016 at 30 days, which disappears
  with quitting off.

### 4. Spaced retrieval versus massed retrieval versus no practice (financial knowledge)
- **Path:** `claims/spaced-beats-massed-and-control-financial-knowledge.md` (cited by `patterns/spaced-learning.md`).
- **Expected outcome:** "Spaced practice yielded better performance than massed practice (d = .66) and control
  (d = .39); massed and control did not differ significantly." (`q3 i2`, Kang 2023).
- **Population:** not stated on the page. The domain is financial education, which is likely to mean adults, but the
  page does not say so.
- **Mechanisms:** spacing; response-and-within-task-learning (does massed retrieval do anything at all?).
- **Expressible:** yes, structurally. A third arm with a lesson and no practice is an arm of its own. "Massed = no
  practice" is a sharp known answer: the evaluator should not give massed retrieval much credit at a delay.

### 5. Feedback after retrieval
- **Path:** `claims/feedback-enhances-retrieval-practice.md`, cited `[+S]` by `elements/feedback.md`.
- **Expected outcome:** "In classroom studies, quizzing followed by corrective feedback produced a larger testing
  effect than quizzing without feedback (g = 0.537 vs g = 0.374). This is a between-study moderator comparison, and an
  earlier meta-analysis (Adesope et al., 2017) found no such moderation." (`q4 i2`, Yang et al. 2021). Pashler et al.
  2005 (`q3 i?`, word pairs): correct-answer feedback after an error "greatly increased retention one week later".
- **Population:** classroom studies; ages are not given on the page.
- **Mechanisms:** misconceptions (correct_error is the only feedback channel), response-and-within-task-learning.
- **Expressible:** no. `feedback.none` is a hole (`no-feedback-off`), so the without-feedback arm cannot be built.

### 6. Interleaved homework in undergraduate physics
- **Path:** `claims/interleaving-criterial-test-benefit-physics.md`.
- **Expected outcome:** "Interleaving yielded higher criterial test scores than blocking in Stage 1 (d = 0.40) and in
  Stage 2 (d = 0.91)." (`q3 i2`, Samani & Pan 2021; 290 and 286 students).
- **Population:** undergraduate physics. Adult: yes.
- **Mechanisms:** discrimination (SIM_MAX), spacing (interleaving also spaces).
- **Expressible:** partly. `order: interleaved` maps; physics and adults are out of range.

### 7. Worked examples for novices
- **Path:** `claims/worked-examples-improve-math-performance.md`, cited `[+M]` by `elements/worked-examples.md`.
- **Expected outcome:** "For novices, studying worked examples instead of solving conventional algebra problems led
  to faster, more accurate solutions on later problems of the same structure, though not on problems of a different
  structure." (`q3 i?`, Sweller & Cooper 1985).
- **Population:** "five experiments with Year 9, Year 11 and university students". Partly adult.
- **Mechanisms:** cognitive-load (GAMMA_R, GAMMA_L), transfer-span.
- **Expressible:** partly. A worked example is an assisted attempt (`worked-example-is-assisted-attempt`), and far
  transfer checks are not wired (`transfer-not-wired`). The same-structure versus different-structure contrast is a
  test the evaluator cannot run yet.

### 8. Planning prompts and MOOC completion (quitting)
- **Path:** `claims/planning-prompts-increase-mooc-completion.md`.
- **Expected outcome:** "students who received open-ended planning prompts at the beginning of a course completed the
  course at a 29% higher rate than students who did not." (`q3 i?`, Yeomans 2017, three HarvardX courses).
- **Population:** MOOC learners. The page gives no ages.
- **Mechanisms:** attribution-persistence (Q0, Q_RUN), goals-behaviour.
- **Expressible:** no. There is no planning or intention lever, and `setting: self_paced` is not represented. It is
  listed because it is the only `q3` known answer on persistence among adult online learners found here, which makes
  it the main gap in completion for adult online learners.

---

## Bucket 2: known null or harm (negative controls)

### 9. Interleaving reverses for words
- **Path:** `claims/interleaving-limited-for-math-texts-and-words.md`.
- **Expected outcome:** "Mathematical tasks showed a small positive interleaving effect (g = 0.34), expository texts
  showed no significant effect, and words showed a negative effect favoring blocking (g = -0.39)." (`q4 i1`, Brunmair
  & Richter 2019; `evidence_strength: strong`).
- **Population:** meta-analysis; not stated on the page.
- **Mechanisms:** discrimination. A model with a single interleaving benefit cannot reproduce a sign that flips by
  material.
- **Expressible:** partly. `content_type: word_lists` sends the design to the fact paradigm, and whether `order` acts
  there is not documented in `levers.yaml`. If the evaluator praises interleaving for vocabulary, it is wrong.

### 10. Expanding versus uniform retrieval schedules
- **Path:** `claims/expanding-versus-uniform-retrieval-no-difference.md`, cited `[~M]` by `patterns/spaced-learning.md`.
  Corroborated by `claims/expanding-retrieval-schedules-are-not-superior-to-equal-or-contracting-schedules.md`.
- **Expected outcome:** "no significant difference between expanding and uniform spacing schedules of retrieval
  practice, g = 0.034, a negligible printed effect size." (`q4 i0`, Latimier 2021).
- **Population:** not stated on the page.
- **Mechanisms:** spacing (the v7h rule versus v7f), item-memory (FSRS stability).
- **Expressible:** yes: two arms with the same number of sessions and attempts, e.g. sessions [0, 1, 4, 13] against
  [0, 4, 8, 12]. A clear preference either way, especially one that changes between `space_v7f` and the base, is a
  miss.

### 11. Extra massed practice (overlearning in one sitting)
- **Path:** `claims/extra-massed-math-practice-no-test-benefit.md` (`evidence_strength: weak`).
- **Expected outcome:** "Undergraduates who worked four permutation problems in one session scored 49% on a test one
  week later, and those who worked only two scored 46%, a difference the authors report as not reliable (p = 0.8);
  those who worked the same four problems split across two sessions a week apart scored 74%." (`q3 i?`, Rohrer &
  Taylor 2007, n = 60 analysed).
- **Population:** undergraduates. Adult: yes.
- **Mechanisms:** response-and-within-task-learning (dose), effort-state (fatigue by slot), attribution-persistence
  (longer sessions, more quitting), spacing.
- **Expressible:** yes, structurally (attempts_per_skill 2 against 4, plus a spaced 2+2 arm). It tests whether the
  evaluator credits extra massed attempts.

### 12. Expertise reversal
- **Paths:** `claims/worked-examples-less-effective-with-expertise.md` and `claims/expertise-reversal-effect.md`,
  cited `[~S]` by `elements/worked-examples.md` and `[+M]` by `elements/fading.md`.
- **Expected outcome:** "Advanced learners often benefit less from full worked examples than novices do." (`q3 i?`,
  Kalyuga et al. 2003, review). "novice trainees learned better from diagrams with integrated explanatory text, but
  ... the most experienced trainees performed significantly better with text removed than with it present." (`q3 i?`,
  Kalyuga et al. 1998). The evidence is reviews and abstracts with no printed effect sizes.
- **Population:** electrical trainees (1998), which is adult; the reviews are mixed.
- **Mechanisms:** cognitive-load.
- **Expressible:** partly. Design (b) runs this already and recovers only the top-third half of the sign.

### 13. Feedback that is too detailed, or about the self
- **Paths:** `claims/feedback-improves-learning.md` (cited `[+S]` by `elements/feedback.md`),
  `claims/layered-feedback-negative-total-effect.md` (`[-W]`), `claims/elaborated-not-superior-to-kr-feedback.md`
  (`[~W]`).
- **Expected outcome:** "Feedback interventions improve performance on average (d = .41), but over 38% of the 607
  effect sizes were negative" (`q4 i2`, Kluger & DeNisi 1996). "The total effect of layered feedback on post-test
  performance was significantly negative (B = −0.83, p = .02)" (`q3 i?`, Cao et al. 2026, an arXiv preprint).
  "Neither conceptual nor procedural elaborated feedback differed significantly from KR feedback on posttest
  achievement." (`q3 i?`, Töllner et al. 2026).
- **Population:** not stated on these pages.
- **Mechanisms:** misconceptions is the only feedback channel. No mechanism carries feedback content or volume.
- **Expressible:** no (`no-elaborated-feedback`). These are negative controls for when an explanation lever exists:
  more feedback must not mean more learning by construction.

### 14. Email-based spaced education with residents: a null
- **Path:** `claims/spaced-education-no-overall-benefit-housestaff.md`, cited `[~M]` by
  `designs/spaced-education-spacing-testing-effect-model.md` (design).
- **Expected outcome:** "the relative risk of answering a reinforced question incorrectly compared with an
  unreinforced question was 0.90 and not statistically significant." (`q3 i?`, Matos et al. 2017).
- **Population:** internal-medicine housestaff. Adult: yes.
- **Mechanisms:** spacing, memory-forgetting.
- **Expressible:** partly: spaced retrieval maps; adults are out of range. See #19 for the subgroup reversal.

*Rereading as a negative control.* The wiki does not support "massed rereading does nothing". The closest page,
`claims/ten-learning-techniques-ranked-distributed-practice-and-practice-testing-highest.md` (`q3 i2`, Donoghue &
Hattie 2021), gives "re-reading 0.47" against "distributed practice 0.85, practice testing 0.74". Rereading is
positive there and ranks lower. It can serve as an ordering test, not as a null.

---

## Bucket 3: boundary conditions (do the moderators work?)

### 15. Restudy wins short, testing wins long (delay)
- **Path:** `claims/retrieval-practice-improves-retention.md` (Roediger & Karpicke subclaims).
- **Expected outcome:** "students who recalled the material outperformed students who restudied it on tests two days
  and one week later. On a test five minutes later, restudying was ahead." (`q3 i3`). "The ordering reverses at a short
  delay ... The benefit is a property of the retention interval" (`q3 i?`).
- **Population:** undergraduates. Adult: yes.
- **Mechanisms:** item-memory (the MEM_FAST short boost, MEM_FAST_DAYS), familiarity-recognition (restudy),
  response-and-within-task-learning (RE_C), memory-forgetting.
- **Expressible:** partly. Design (a)'s retrieval and restudy arms with `checks: {end_day: 0, delayed_days: [2, 7]}`.
  The model has to produce the crossover, not just one sign.

### 16. The best gap depends on the retention interval
- **Path:** `claims/proportionality-rule-long-spacing-weeks.md`, cited `[~M]` by `patterns/spaced-learning.md`.
- **Expected outcome:** "After a short retention interval, recall of between-lists repeated words with 0-day spacing
  (.42) exceeded recall of words with 7-day spacing (.24); after a 7-day retention interval this reversed, with .06 vs
  .14." (`q3 i?`, Glenberg & Lehmann 1980). The same direction at scale: "the review gap that maximised final-test
  performance grew as the test delay grew" (Cepeda et al. 2008, on #2's page).
- **Population:** not stated on the page.
- **Mechanisms:** spacing (SP_G2, HALF_MAX), memory-forgetting (KC_HALF).
- **Expressible:** yes: two schedules, each checked at a short and a long delay. Words run in the fact paradigm.

### 17. Productive failure reverses for young children
- **Path:** `claims/productive-failure-improves-conceptual-learning.md`, cited `[~S]` by `elements/worked-examples.md`.
- **Expected outcome:** "problem solving followed by instruction beat instruction followed by problem solving on
  conceptual knowledge and transfer (g = 0.36), with no difference on procedural knowledge (g = −0.03). ... it reversed
  for second to fifth graders and for domain-general skills." (`q4 i1`, Sinha & Kapur 2021, 53 studies).
- **Population:** mixed. **The reversal falls in the simulator's own age band (8 to 11)**, so this is one of the few
  in-range known answers here.
- **Mechanisms:** cognitive-load, response-and-within-task-learning (FAIL_LEARN), lesson-attachment (what a later
  lesson attaches to).
- **Expressible:** partly. `problem_solving` compiles to `retrieval` (`compile.py`), and the evaluator has no
  conceptual or procedural split in its outputs, so only "no gain or worse at ages 8 to 11" can be checked.

### 18. Retrieval success as a moderator
- **Path:** `claims/retrieval-failure-reduces-benefit.md`, cited `[+M]` by `elements/retrieval-practice.md`. Related:
  `claims/retrieval-practice-effects-more-robust-when-initial-retrieval-success-exceeds-75-percent.md` (`q3`/`q2`,
  review).
- **Expected outcome:** "without corrective feedback, initial recall performance at or below 50% produced no reliable
  testing effect, while effects grew significantly larger as retrieval success rose toward and beyond 75%." (`q4 i?`,
  Rowland 2014).
- **Population:** not stated on the page.
- **Mechanisms:** response-and-within-task-learning (RE_C is the retrieval bonus; FAIL_LEARN is learning from a
  failure), misconceptions (correct_error).
- **Expressible:** partly. Success is not a lever; `content_vs_grade: above` and the check-difficulty offset only move
  it. No-feedback is a hole.

### 19. Spacing helps interns, not residents (expertise)
- **Path:** `claims/spaced-education-benefit-interns-only.md`, cited `[+M]` by
  `designs/spaced-education-spacing-testing-effect-model.md` (design).
- **Expected outcome:** "Interns had a significantly lower risk of incorrect responses to reinforced material (RR =
  0.83), while junior and senior residents showed no evidence of benefit (RR = 1.01)." (`q3 i?`, Matos et al. 2017).
- **Population:** physicians in training. Adult: yes.
- **Mechanisms:** spacing, known-state (material already known gains nothing).
- **Expressible:** partly: the evaluator reports every third by prior attainment, but adults are out of range.

### 20. Full versus completion worked examples, by prior knowledge
- **Path:** `claims/lower-prior-knowledge-learners-score-higher-with-full-than-completion-worked-examples.md`, cited
  `[~M]` by `elements/worked-examples.md`.
- **Expected outcome:** "lower-prior-knowledge learners performed better on the posttest with full-worked than
  completion-worked examples (t(1,26) = 1.98, p = .05, 2-tailed)" and "Higher-prior-knowledge learners had a higher
  posttest mean with completion-worked (M = 11.19) than full-worked examples (M = 10.00), but the difference did not
  reach significance (p = .22)." (`q3 i?`, Gupta & Zheng 2020; `evidence_strength: mixed`).
- **Population:** not stated on the page. The subgroups are small (df 26).
- **Mechanisms:** cognitive-load.
- **Expressible:** partly: `assist_share` 1.0 against 0.5, set per session rather than per step.

### 21. A pretest that raises scores and lowers persistence
- **Path:** `claims/pretesting-can-harm-motivation.md` (`evidence_strength: weak`).
- **Expected outcome:** "exposure to pre-tests reduced learners' persistence relative to a no-pretest control
  (completion rates by condition are not recorded here), even though pre-tests improved post-test scores among the
  learners who did persist." (`q3 i?`, Janelli & Lipnevich 2021, n = 399).
- **Population:** "adult learners" in a MOOC. Adult: yes.
- **Mechanisms:** attribution-persistence (Q_RUN: early failures), effort-state, response-and-within-task-learning.
- **Expressible:** partly. A retrieval phase before the lesson stands in for the pretest, and the `completion` output
  exists, but self-paced settings and adults are not represented. It is a good test of selection: the evaluator must
  report completers' scores and the completion rate apart.

### 22. A spacing incentive that helps low-GPA students most
- **Paths:** `claims/counting-days-benefits-lower-gpa-students.md` and
  `claims/counting-questions-procrastination-pattern.md`, cited `[~W]` by `patterns/spaced-learning.md`.
- **Expected outcome:** "The positive effect of counting days on exam scores interacted significantly and negatively
  with prior GPA, indicating larger benefits for lower-GPA students." (`q3 i?`, YeckehZaare & Resnick 2025); "counting
  questions students delayed practice until late in the semester and then tried to catch up" (`q3 i?`).
- **Population:** GPA-based, so post-secondary is likely; the page does not name the setting.
- **Mechanisms:** spacing, attribution-persistence; learner choice of when to practise, which the model lacks.
- **Expressible:** no. When to practise is the learner's choice here (`learner-sequencing-not-represented`).

### 23. Explanatory feedback helps only the prepared
- **Path:** `claims/generalization-needs-explanatory-feedback-and-prior-knowledge.md`, cited `[~W]` by
  `elements/feedback.md`.
- **Expected outcome:** "a feedback type × baseline confidence interaction (b = −.08, p =.027) showed higher-confidence
  students benefited from explanatory feedback on generalization" and "a Lecture × Pretest interaction (b =.11, p
  =.019)" (`q3 i?`, Asher & Carvalho 2026).
- **Population:** not stated on the page.
- **Mechanisms:** misconceptions, transfer-span.
- **Expressible:** no: explanatory feedback and transfer checks are both holes.

---

## Bucket 4: structurally unusual (stress tests)

### 24. Heavy interleaving with a one-month delay
- **Path:** `claims/interleaved-practice-beats-blocked-delayed-test-rohrer-2019.md`.
- **Expected outcome:** "One month after an interleaved review, the interleaved group outscored the blocked group 61%
  vs. 38%, d = 0.83." (`q4 i3`). "A positive interleaving effect was observed for each of the 15 teachers (ds = 0.23 to
  1.48)." The page warns that the per-problem-type differences "fell in the order in which the blocked group had
  practised each kind".
- **Population:** "54 seventh-grade classes ... 787 analyzed students". Not adult.
- **Mechanisms:** discrimination, spacing, memory-forgetting.
- **Expressible:** partly. Ages 12 to 13 are just above the band. The mostly-interleaved weeks run as phases with
  `order: interleaved`.

### 25. Weekly spaced recall over a semester, checked at six months
- **Paths:** `claims/spaced-recall-quizzes-improve-long-term-retention-fundamental-math-concepts.md` (`[+M]`
  in `patterns/spaced-learning.md`) and `claims/testing-effect-persists-without-immediate-feedback.md`.
- **Expected outcome:** "scored significantly higher on a retention index of 10 fundamental concepts 6 months later
  than students quizzed on current material (81.6% vs 77.3%)" (`q3 i?`, Lindquist et al. 2024), and this held
  "despite the study design preventing immediate feedback". The page's design-limits note says that groups were
  assigned but students were analysed as independent.
- **Population:** a precalculus course at USMAPS (N = 128). Post-secondary preparatory; ages not given.
- **Mechanisms:** spacing, memory-forgetting (long horizon), item-memory.
- **Expressible:** partly. Fifteen weekly sessions and a 180-day check fit in the two-year world. No-feedback is a hole.

### 26. Dropping items once correct, with short and long gaps
- **Paths:** `claims/dropout-long-isi-similar-performance-fewer-trials.md` (`[+W]`) and
  `claims/short-isi-dropout-lower-performance.md` (`[-W]`), both cited by `patterns/spaced-learning.md`.
- **Expected outcome:** "the 23-drop group achieved the same level of final test performance as conventional 5-5-5
  and 1-5-9 groups using significantly fewer than 72 trials." and "The 5-drop schedule was significantly less
  effective at final test than the 5-5-5 and 1-5-9 conventional schedules despite fewer trials." (`q3 i?`, Pyc &
  Rawson 2007).
- **Population:** not stated on the pages.
- **Mechanisms:** item-memory (lag within a session), spacing, known-state (drop on correct).
- **Expressible:** no. Mastery stops a skill within a session, not an item, and the gap between items within a
  session (ISI) is not a lever.

### 27. High early difficulty: a pretest before reading
- **Path:** `claims/pretesting-enhances-learning.md`, cited `[+M]` by `elements/retrieval-practice.md`
  (`evidence_strength: weak`).
- **Expected outcome:** "Testing learners on to-be-read educational material before they read it (a "pretest," items
  answered essentially at floor) produces better retention of that material than giving equivalent extra study time"
  (`q3 i3`, Richland et al. 2009, n = 63 undergraduates in Experiment 1). The page adds that every pretest was followed
  by the full passage.
- **Population:** undergraduates. Adult: yes.
- **Mechanisms:** response-and-within-task-learning (FAIL_LEARN), lesson-attachment (would a failed attempt make the
  later lesson stick better?).
- **Expressible:** partly. Retrieval on day 0 before the lesson. No mechanism lets a failed attempt potentiate the
  lesson that follows, so the model's prior is "wasted time", against the evidence.

### 28. Self-chosen dose
- **Path:** `claims/srl-mc-practice-to-one-correct-answer.md`.
- **Expected outcome:** "Undergraduates regulating their own practice with multiple-choice questions stopped testing
  items after roughly one correct answer" (`q3 i?`, Badali et al. 2023).
- **Population:** undergraduates. Adult: yes.
- **Mechanisms:** known-state, attribution-persistence.
- **Expressible:** partly. The observed stopping rule can be run as a fixed `mastery` rule (criterion 1.0, window 1),
  which tests what that stopping rule yields but not the choice itself.

*Not used for bucket 4:* `claims/distributed-practice-limits-l2.md` ("spreading practice over a couple of years may
be worse than spreading it over a couple of months") rests on one `q2` review. The page says the `q3` meta-analysis
"does not test the years-versus-months limit". It is too weak to serve as a known answer.

---

## Bucket 5: mechanism-separating pairs

Each pair names what each mechanism predicts and the switch that tells them apart. "The evidence" is the claim, quoted
above or below.

### 29. P1: the same item versus a new item on the same skill
- **Paths:** `claims/exp2-no-testing-effect-identical-problems.md` (`q3 i?`, van Gog et al. 2015: "a 2x2x2 ANOVA on
  delayed final test performance showed no main effect of instruction condition (restudy vs. identical problem
  solving)", n = 124 Belgian university students); `claims/spaced-practice-benefit-reflects-transfer-not-item-memorization.md`
  (`q3 i?`, Kang 2023: "Because quiz and final-assessment items were never repeated, the benefit is attributed to
  deeper learning or transfer"); `claims/retrieval-practice-improves-transfer.md` (`q4 i2`, Pan & Rickard 2018:
  "practice testing produced transfer relative to non-testing re-exposure (d = 0.40), but the benefit is ... weakest for
  rearranged items and untested material").
- **Design:** a lesson, then practice on items 1 to 5 of each skill; check A uses the same items, check B uses new
  items on the same skills; checks at 1 and 30 days.
- **Predictions:**
  - **item-memory** (MEM_FAST, MEM_DUR, item retrievability): a larger advantage on check A, fading as MEM_FAST_DAYS
    passes. Under `no_item_memory` the A − B gap should disappear.
  - **response-and-within-task-learning / memory-forgetting** (component level): equal gains on A and B.
  - **lesson-attachment**: moves A and B together (half-life and encoding are per component). Under
    `no_lesson_attachment` both levels shift and the gap does not.
  - The evidence: transfer (B-like) d = 0.40 against retention g = 0.50 (#1). A small A − B gap is the target; a gap
    that carries the whole effect is a miss.
- **Expressible:** no. Checks draw from all 20 items of a component at random (`workarounds.test_score_items`), so
  they cannot be restricted to practised or to new items, and `items_per_skill` is fixed (`items-per-skill-fixed`).
  Needed: an item-set argument on the check and on practice.

### 30. P2: interleaving with spacing held equal
- **Path:** `claims/interleaving-not-spacing-persists-over-delay.md`.
- **Evidence:** "In a randomised experiment that held the gap between same-kind problems equal (filler tasks in the
  blocked condition), interleaved mathematics practice more than doubled fourth-graders' scores on a next-day test of
  new problems (77% vs. 38%, d = 1.21)." (`q3 i3`, Taylor & Rohrer 2010, n = 24). Also "Studies holding spacing
  constant ... found the interleaving benefit persists" (`q2 i?`, Firth et al. 2021).
- **Population:** fourth graders: **inside the simulator's age band, maths**.
- **Predictions:**
  - **discrimination** (SIM_MAX): interleaved > blocked; the benefit disappears under `no_discrimination`.
  - **spacing**: no difference, because the sessions and gaps are identical; `space_off` should leave the difference
    unchanged.
  - If the evaluator's interleaving advantage moves with `space_off`, the model is crediting interleaving to spacing,
    which this study rules out.
- **Expressible:** yes. The same sessions, `order: blocked` against `interleaved`, with `content_confusable: "yes"`.
  This is the cleanest in-range bucket-5 case found.

### 31. P3: spacing lowers practice accuracy and raises retention (Lyle 2022)
- **Paths:** `claims/spacing-reduces-quiz-practice-performance.md` ("Quiz performance was overall worse when
  questions were spaced (M = 0.78) versus massed (M = 0.81)", `q3 i2`) and `claims/spacing-increases-calculus-retention.md`
  ("criterial test for spaced objectives (M = 0.77) than massed objectives (M = 0.71) ... Hedges' gav = 0.32", `q3
  i1`).
- **Population:** "a Fall 2020 calculus course for engineering undergraduates (N = 180 analyzed)". Adult: yes.
- **Predictions:**
  - **item-memory** (MEM_FAST short boost): massed practice accuracy is higher (recent exposure). Under
    `no_item_memory` the practice gap should shrink and retention should barely move.
  - **spacing / memory-forgetting**: forgetting between spaced sessions lowers practice accuracy; growth in half-life
    on new-day retrievals raises retention. Under `space_off` the retention gap should shrink while the practice gap
    stays. (Since the main memory rule was added, `space_off` turns off one of two such rules; use `no_lengthening`.)
  - **attribution-persistence**: in this course practice was required, so a spacing advantage that disappears under
    `no_quitting` (as in design (a)) means the model reaches the answer through the wrong mechanism.
- **Expressible:** yes, structurally (the `practice_accuracy` and `delayed_30` outputs both exist). Adults and
  calculus are out of range; run as a within-learner design (objectives as skills) to match the original.

### 32. P4: a failed retrieval, with and without the answer afterwards
- **Paths:** `claims/retrieval-failure-reduces-benefit.md` (#18: at or below 50% success with no feedback, "no
  reliable testing effect") against `claims/pretesting-enhances-learning.md` (#27: at floor, followed by reading, a
  benefit `q3 i3`). Also Kornell et al. 2009 on the same page: "Failed retrieval attempts ... still improved later
  recall relative to reading the question and answer together for the same time" (`q3 i2`).
- **Predictions:**
  - **response-and-within-task-learning**: RE_C (a bonus only on success) predicts a failed attempt is worth little
    either way; FAIL_LEARN (gain on failure) predicts some gain either way, with or without the answer. Neither
    predicts the interaction the evidence shows.
  - **misconceptions** (correct_error, the only feedback channel): helps after an error only where a misconception
    fired, not for a plain miss.
  - **lesson-attachment**: there is no path by which an earlier failed attempt changes the encoding of a later lesson.
  - Run in the `no_retrieval_bonus` world (RE_C 0, FAIL_LEARN 1) against the base. The evidence says the answer after
    the failure is what matters; a model that cannot show that interaction lacks the mechanism, and that is a hole to
    log, not a parameter to tune.
- **Expressible:** partly: the arms are retrieval then lesson against lesson then extra lesson. The no-feedback arm is
  a hole.

### 33. P5: the Roediger & Karpicke crossover under the switches
- **Path:** #15.
- **Predictions:**
  - **item-memory** (MEM_FAST over MEM_FAST_DAYS) together with **familiarity-recognition**: restudy ahead at 5
    minutes.
  - **response-and-within-task-learning** (RE_C) and **spacing** (half-life growth on retrieval): testing ahead at a
    week.
  - **attribution-persistence**: testing behind wherever failed retrievals trigger quitting (restudy cannot fail).
  - Under `no_quitting` the restudy lead in design (a) should shrink. Under `no_retrieval_bonus` the 1-week testing
    advantage should disappear. Under `no_item_memory` the 5-minute restudy advantage should shrink. If none of these
    produces the crossover, the hole is in the restudy path (`restudy-no-time`, `restudy-split`).
- **Expressible:** partly, as in #1.

---

## Added after the hand search: candidates the graph tool found

`platform/wiki-graph-search/` (README, "Evaluation") re-ran the five buckets as queries. Among its top results were
these, which the hand search missed. Each was checked against its claim page in the same way as the candidates above.
They are not numbered into the table because they came from the tool, not the hand search.

- **T1, bucket 5 (item memory within a session).** `claims/spacing-decrement-limited-to-first-two-questions.md`, the
  same Lyle 2022 study as #31: "Massing was significantly better on the first question (Hedges' gav = 0.42) and second
  question (gav = 0.24), but conditions did not differ significantly on the third question." (`q3 i2`). The massed
  advantage in practice fades over three questions in one sitting, which is the shape the item-memory short boost
  (MEM_FAST over MEM_FAST_DAYS) or within-session familiarity would give, and spacing would not. This sharpens #31:
  under `no_item_memory` the decrement on questions 1 and 2 should disappear. Population: the page does not restate
  it (#31's page: engineering undergraduates). Expressible: no, because practice accuracy is not reported by position
  within a session.
- **T2, bucket 3 (mastery × aptitude).** `claims/mastery-learning-effects-larger-for-lower-aptitude-students.md`: "In
  13 studies reporting effects by aptitude, low-aptitude students gained 0.61 SD and high-aptitude students 0.40 SD
  (difference not significant); in 37 of 52 studies the spread of final scores was smaller in mastery classes, 77% of
  the control group's variation on average." (`q4 i2`, Kulik et al. 1990). Population not stated; a linked claim says
  effects are larger for elementary than for high-school or college students. Mechanism: known-state (the mastery
  rule). Expressible: partly: the `mastery` lever and the evaluator's thirds by prior attainment both exist, and the
  spread of scores is computable from them.
- **T3, bucket 3 (interleaving × prior knowledge).** `claims/schedule-effect-depends-prior-knowledge.md`: "Students
  with low prior knowledge benefited from fully interleaved practice, while no effect of practice schedules was found
  for students with high prior knowledge." (`q3 i?`, Rau et al. 2014). Population not stated on the page. Mechanism:
  discrimination. Expressible: yes, with `order` and the thirds by prior attainment.
- **T4, bucket 2 (harm on another outcome).** `claims/retrieval-practice-increases-misinformation-susceptibility.md`:
  "Across most reviewed studies, taking a practice test increased participants' susceptibility to misinformation
  (RES), even though testing benefited memory for non-contradicted control items." (`q3 i?`, review, Rau & Premo
  2025). Population not stated. Mechanism: misconceptions (a wrong fragment strengthened by retrieval). Expressible:
  no misinformation manipulation exists, so this is a negative control for a later version.
- **T5, bucket 2/3 (scores against passing).** `claims/double-dose-did-not-improve-failure-rates.md`: "Course-passing
  rates in algebra did not improve under the double-dose policy, even though test scores increased." (`q3 i?`, a
  Chicago study; grade not stated on the page). Mechanism: response-and-within-task-learning (dose) against an outcome
  the evaluator lacks (course passing). Expressible: no.

---

## What the wiki lacks for this purpose

1. **No structured population field on claims.** Age, setting and education level are in prose, in the `n:` string
   (sometimes "300 undergraduates", usually empty) or in the source title. Several of the strongest pages (#3, #4, #9,
   #10, #18) do not state a population at all. Finding adult evidence meant regular expressions over prose.
2. **Direction belongs to the citation, not the claim.** Polarity is the `[±~][SMW]` marker on the citing page, and
   the same claim is tagged differently on different pages (`expertise-reversal-effect` is `[~S]` on worked-examples
   and `[+M]` on fading; `learners-misjudge-spacing-benefits` is `[+S]` on one page and `[~M]` on another). A claim
   page has no field for "positive, null or negative effect of X on Y".
3. **Effect sizes are mostly missing.** Most entries are `i?`. The wiki's own report says 26% of studies print an
   effect size. Several candidates above can give a direction only.
4. **`evidence_strength` is unusable.** It holds free text ("pending", "newest_evidence: 2014", "unrated"). The
   per-source `q` is the usable level, and it is per study, not per claim.
5. **No element pages for interleaving, chunking or prerequisites.** Interleaving claims (#6, #9, #24, #30) are not
   attached to an element, so a search starting from elements misses them. Prerequisite or sequencing evidence at
   `q3` or above is thin: `elements/simple-to-complex-sequencing.md` cites a `q2` argument and null delayed results.
   The search found no candidate fit for coupling or prerequisites.
6. **Persistence and quitting in adult online learning is thin.** Two MOOC findings (#8, #21) at `q3 i?`, with
   completion rates not recorded on the page. No candidate tests the long-session fatigue rule (hole 6 in `HOLES.md`)
   with adults.
7. **Feedback timing has no usable known answer.** The timing claims found are about motor skills or CPR, or are
   nulls (`claims/feedback-timing-frequency-no-effect-cpr-retention.md`). Nothing at `q3` or above covers immediate
   versus delayed feedback in academic content for adults.
8. **Little evidence for the model's age band (8 to 11).** Only #17 (the productive-failure reversal), #30 (Taylor &
   Rohrer, fourth grade) and partly #24 (seventh grade) are in or near range. For the adult client, every adult
   candidate is out of range for the simulator until its range is widened.
9. **Many findings stand alone.** Most candidates rest on one study (the wiki: 99% of claims rest on one). Only #1, #2,
   #9, #10, #13 and #17 rest on meta-analyses.
10. **Keyword noise.** Searching for "spacing" returns birth spacing and space science, and searching for "identical"
    returns unrelated designs. The slug-title mismatch on #3 would mislead a slug-based search.
