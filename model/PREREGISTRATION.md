# Whole-model pattern check: pre-registration

*Written 2026-10-30, before any run of the simulator. Phase 1 (induction) of the plan in the
maintainer's specification of the learner model: build the whole model as one simulator and require it to
reproduce known patterns at several scales at once before any part is tested deductively
(pattern-oriented modelling: Grimm et al. 2005, Science 310, 987–991,
https://doi.org/10.1126/science.1116681).*

A pattern passes when every statistic listed for it falls in its band. Two patterns are **built in**
(the mechanism is written into the model), so passing them only checks the plumbing; they are not
counted towards the verdict. The other ten are **emergent**: nothing in the code targets them directly.

| # | Pattern | Statistic computed on the simulated records | Band | Source of the target | Kind |
|---|---|---|---|---|---|
| P1 | One domain level carries most of what coupling adds for skills not yet attempted | Within maths: (log-loss gain of a general-level model) ÷ (gain of a full-coupling model) on first attempts at a new component, over item difficulty alone. Secondary, reported: the full model's gain in nats | share 0.85–1.05; gain 0.02–0.10 | the programme's learner-state analysis (graph-state, filter-recheck; figures not quoted here) | emergent |
| P2 | Achievement correlates across subjects; self-concepts barely do | End of year 2: r(maths, verbal) of test scores; r(maths, verbal) of self-concept | 0.55–0.80; −0.05–0.25 | .67 and .10 (Möller et al. 2009) | emergent |
| P3 | Training an isolated skill does not transfer far | Chess-like training vs an equally long active control, 10 weeks: d on a maths + verbal composite. Reported, no band: d at 26 weeks | \|d\| ≤ 0.10 | 0.03–0.05 SD with active controls (Sala & Gobet 2017) | emergent |
| P4 | High assistance helps novices and hurts experts | Randomised unit in science: d (high vs low assistance) on a posttest, bottom third vs top third of prior level | novices 0.20–0.90; experts −0.80 to −0.10 | +.51 and −.43 (Tetzlaff et al. 2025) | emergent |
| P5 | Person × task is large in rich tasks and small in short items | Rich tasks: share of person × task (with error) in a persons × tasks G-study. Short items: correlation of a learner's residuals on the same item attempted twice ≥ 7 days apart | 0.45–0.85; 0.02–0.12 | 48–82% (Shavelson et al. 1993); +0.05 to +0.07 (variance-sources) | emergent |
| P6 | Performance is higher with support | Same learners, matched rich tasks with and without support: paired d | 0.20–1.20 | Kitchener et al. 1993 | built in |
| P7 | Item memory fades within days; the domain level persists | (a) Advantage of a repeated item over a new item from the same component at 3 days ÷ at ≤ 1 day. (b) Forecast gain of the domain level estimated 30 days before ÷ 1 day before | (a) ≤ 0.20; (b) 0.55–0.85 | about 3 days; 65–77% (state-timescales) | emergent |
| P8 | Prior knowledge predicts attainment but not gains | Year 2, maths tests at start and end: r(pre, post); r(pre, post − pre) | 0.40–0.70; −0.25 to 0.10 | .53 and −.06 (Simonsmeier et al. 2022) | emergent |
| P9 | Testing improves later retention | Retrieval practice vs restudy, final test 7 days later: d | 0.20–0.90 | Roediger & Karpicke 2006 | built in |
| P10 | A change in understanding shows a spurt and rising variability | Around each chunk a learner forms: accuracy on items needing it, 10 school days after minus 10 before; variance of daily accuracy in the 10 days before ÷ days 30–20 before | spurt > 0.05; ratio ≥ 1.15 | van der Maas & Molenaar 1992 | emergent |
| P11 | Between-learner and within-learner relations differ | Daily practice volume vs daily accuracy: slope across learner means vs slope within learners | opposite signs, or \|ratio\| ≥ 3 | 6 of 7 relations differ by 6–33× (dynamics study) | emergent |
| P12 | Variance shares depend on the platform's design | Share of answer variance from learner means vs item means, under a teacher-set quiz and under self-paced practice | learner > item in the quiz; item > learner in self-paced | variance-sources | emergent |

**Verdict strings**, fixed now:
- `REPRODUCES n OF 10 EMERGENT PATTERNS` with the list of failures, and `PLUMBING OK` or
  `PLUMBING FAILED` for P6 and P9.
- A failed emergent pattern is a finding about the model's structure, not a reason to tune numbers
  until it passes. Parameters are set from the literature or by judgement before the first run and
  listed in `world.py`; any later change is logged in the README with the pattern that prompted it,
  and the run that follows is a new version (v1, v2, …), never an overwrite of v0.

**What a pass does not show.** Reproducing these patterns shows the model is consistent with them,
not that its mechanisms are the true ones. Rival structures that also pass are recorded; Phase 2 asks
which data would separate them.

## Corrections (after the v0–v3 runs; bands and past verdicts unchanged)

**2026-10-30, P7.** A survey of this repository's forgetting evidence
(`a literature note`) found two problems with P7's sources:

- **P7b's target is misattributed and measures something else.** The 65–77% comes from
  `a separate study` (M3), not state-timescales: it is the forecast skill of the
  coupled state by time since the last evidence on one skill, while the general level keeps updating
  from other skills. The closer analogue to P7b (a level estimated 30 days before, then frozen) is
  `a separate study`'s frozen 30-day pass, whose derived ratio is about 0.59 (XES3G5M),
  0.63 (Eedi) and 0.06 (ASSISTments). That pass freezes skill-local state as well as the level; for the
  level alone, grey-box ("g dynamics NOT JUSTIFIED") and `a separate study` ("STATIC
  LEVEL ADEQUATE" at 30 days) find no loss. P7b's statistic is a level-only forecaster, so its real
  analogue is probably a ratio near 1, which the model already gives (1.04–1.11). P7b stays scored as
  registered; from v4 the README reports it as **target in doubt**, and the drift structures added in
  v2–v3 to meet it are not evidence of anything.
- **P7a's band is not tightly pinned.** From the exposure study's XES3G5M table, the item-minus-skill
  advantage at 1–3 days divided by the advantage at ≤ 1 day is 0.15 to 0.28, depending on which
  ≤ 1 day bin is the reference. The ≤ 0.20 band sits inside that range, and results up to about 0.28
  are within what XES3G5M itself gives.

## Added pattern (2026-10-30, before any v4 run)

v4 adds a 12-week summer break between the two school years, which makes one more pattern
checkable. It is registered here before v4 runs and is reported separately from the original ten.

| # | Pattern | Statistic | Band | Source | Kind |
|---|---|---|---|---|---|
| P13 | Achievement falls over a summer without school | Maths test just before the break minus just after, divided by the SD before | 0.03–0.20 | about 0.1 SD over 10–12 weeks (Cooper et al. 1996, https://doi.org/10.3102/00346543066003227); possibly smaller once test scales are handled (von Hippel & Hamrock 2019, https://doi.org/10.15195/v6.a3) | emergent |

Verdict string for it: `SUMMER LOSS REPRODUCED` or `SUMMER LOSS NOT REPRODUCED`.

## Added patterns for v5a (2026-10-30, before any v5a run)

v5a adds response times, transitions as a second route, attachment and misconceptions, a task
profile and the zone of proximal development (V5-DESIGN.md parts A–E). Five emergent patterns become
checkable; they are reported beside the original ten and P13, and all earlier patterns must still be
reported. Sources: `a literature note`,
`J3-task-difficulty-zpd.md`, `E-programme-evidence.md`.

| # | Pattern | Statistic computed on the simulated records | Band | Source |
|---|---|---|---|---|
| T1 | A new route dips, then passes the old one | For each learner-chunk whose discovery is logged: accuracy on the 5 composite attempts after discovery minus the last 5 before (share negative = dip share); accuracy on attempts 21–50 after minus the last 10 before (share positive = pass share) | dip share 0.60–0.90; pass share ≥ 0.70 | Donner & Hardy 2015 (≈78%; >80% within 50 attempts) |
| C4 | Misconceptions become more systematic as ability rises | Among wrong answers on components that carry a misconception, the share that are the misconception's answer, in the bottom and top thirds of domain level | bottom 0.20–0.40; top 0.50–0.75; top minus bottom ≥ 0.15 | this programme, Eedi (30% → 61%) |
| D1 | Misconception traps drive item difficulty more than load | Regression of each item's difficulty (logit of mean correctness, by first attempts) on trap, rated interactivity and multiple-choice format, standardised | trap 0.10–0.40 logits/SD; interactivity 0.00–0.15; trap ≥ 2 × interactivity | this programme (+0.22, +0.08, MC −0.15) |
| Z1 | Answer-giving AI raises assisted and lowers unassisted performance; hint-only AI raises assisted performance more and leaves unassisted unchanged | Randomised 10-day maths unit, three arms (none, answer AI, hint AI): change in assisted practice score and in an unassisted test, each against the no-AI arm, on a 0–1 scale | answer AI: practice > 0, test −0.10 to −0.02; hint AI: practice above the answer arm's, test −0.03 to +0.03 | Bastani et al. 2025 (+0.137 / −0.054; +0.361 / −0.004) |
| Z3 | How much help a learner needs carries information about unaided state | End-of-year unassisted maths test predicted from a learner's year-2 correctness alone vs correctness plus hint rate and attempts per item; increase in r | 0.03–0.15 | Feng et al. 2009 (.733 → .841) |

Verdict string: `V5A: n OF 5`, listing failures. Parameters for v5a are set before its first run and
listed in `world.py`; a failure is a finding about structure, logged in the README.

## Added patterns for v5b (2026-10-30, before any v5b run)

v5b adds achievement goals behind behaviours (help-seeking, gaming, careless errors, incomplete
work, answer harvesting) and deliberate wrong answering (V5-DESIGN.md parts F–G). Sources:
`a literature note` (G-patterns, S1) and
`J2-peers-teachers-help.md` (H1). All earlier patterns are still reported. Statistics use year-2
maths records and the end-of-year maths test; "prior" is the maths test at the start of year 2.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| G1 | Goals correlate weakly with achievement | r of a learner's maths goal score with the end test: mastery-approach; performance-approach; performance-avoidance | .05 to .21; .02 to .18; −.22 to −.06 | Van Yperen et al. 2014 (.13, .10, −.14) |
| G2 | Gaming is rare, concentrated and harmful | share of attempts gamed; share of learners gaming on >10% of attempts; partial r of gaming rate with the end test, prior controlled | .01–.06; .05–.20; −.50 to −.15 | Baker et al. 2004 (≈3%; 11%; −.34) |
| G3 | Gaming follows disliking the subject, not performance goals | r(gaming rate, performance-approach); r(gaming rate, value for maths) | −.10 to .10; −.35 to −.12 | Baker et al. 2008 (≈0; −.21 to −.26) |
| G4 | Self-handicapping and dishonesty follow goals | r(share of assigned work left undone, end test); r(work avoidance, harvest rate); r(mastery-approach, harvest rate) | −.35 to −.10; .08 to .30; −.28 to −.06 | Schwinger et al. 2014 (−.23); Fritz et al. 2023 (.19, −.17) |
| H1 | Those who need help ask least per error | help requests per error: bottom vs top third of prior | bottom .05–.20; top .18–.40; top > bottom | J2 1.5 (0.11 vs 0.27) |
| S1 | Few learners lean on answer harvesting | share of learners who harvest on ≥ 5% of attempts | .01–.06 | Alexandron et al. 2017; Northcutt et al. 2016 (1–3%) |

Verdict string: `V5B: n OF 6`, listing failures.

## Added patterns for v5c (2026-10-30, before any v5c run)

v5c adds other agents (V5-DESIGN.md part H): friendship networks within classes formed by similarity,
help from peers (explanation, answer-only, or a misconception passed on), a teacher per class who may
know each misconception, parents whose homework help is supportive or intrusive, and class discussion.
It also carries two changes prompted by v5b: monitoring accuracy that grows with knowledge (help and
confidence use the learner's estimate of success, not the truth) and stable individual dispositions
for gaming and harvesting. G2, H1 and S1 are re-reported as tests of those changes. Sources:
`a literature note`, `J2-peers-teachers-help.md`.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| M1 | Peer discussion helps most when about half are right, and switches run mostly one way | Class discussion of concept questions: gain in share correct by initial share (<.35, .35–.70, >.70); share of answers switching right to wrong; ratio of wrong-to-right to right-to-wrong switches; gain on an isomorphic item for pairs where neither was right, against classes without discussion | middle bin has the largest gain; .02–.12; ≥ 5; > 0 | Crouch & Mazur 2001; Smith et al. 2009 |
| M2 | Without feedback, balanced pairs regress about as often as they improve | Pairs of similar level discussing without feedback: P(right→wrong) / P(wrong→right) | 0.6–1.6 | J2 2.7–2.8 |
| M3 | A wrong central source raises group error; peer revision lowers it | Change in a class's share wrong on a trap item after revision: decentralized (pairs); a central source that is wrong; a central source that is right | −.30 to −.03; +.10 to +.60; < 0 | Becker et al. 2017 (−10%; +19%, median +32%; −43%) |
| M4 | Classroom help networks are sparse, reciprocal and flow downhill | Year-2 peer help within classes: density; share of isolates; share of ties reciprocated; share of help flowing from higher to lower achievers | .03–.29; .02–.10; .30–.60; ≥ .60 | van Rijsewijk et al. 2016, 2018 |
| TK | Teachers' knowledge of a misconception raises gains on it | End-of-year accuracy on trap items of a misconception, classes whose teacher knows it minus classes whose teacher does not; same for non-trap items of that component | > 0; smaller than the trap difference | Sadler et al. 2013 |
| PH | Intrusive parental help goes with lower achievement, supportive help with higher | Partial r with the end test, prior controlled, of intrusive help and of supportive help | < 0; > 0 | Patall et al. 2008; Pomerantz et al. 2007 (J2) |

Verdict string: `V5C: n OF 6`, listing failures, plus G2, H1, S1 re-reported.

## Added patterns for v5d (2026-10-30, before any v5d run)

v5d adds belonging, identity and agency (V5-DESIGN.md part J; review
`a literature note` §5–8):
- Belonging per learner and domain is the learner's appraisal times the class's affordance (Walton et
  al. 2023). Teacher support, help exchanged with friends, recognition (standing in class) and
  stereotype exposure move the appraisal.
- Identity with the domain's community grows slowly from belonging and recognition.
- The pull of the class's goals on a learner's goals scales with identity, and turns into rejection
  when identity is low. Identity congruence decides whether difficulty raises or lowers effort
  (Oyserman 2006).
- Low belonging raises protest wrong answers.
- A class has practices adopted by memory-based conformity, weighted by identity with the class
  (Centola et al. 2018; Andreoni et al. 2021), and a peer norm on visible effort.
- Agentic engagement moves the teacher's support for that learner with a one-week lag (Reeve 2013).

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| B1 | Belonging goes with motivation more than with achievement | End of year, maths: r(belonging, end test); r(belonging, mastery-approach goal) | .05–.30; larger than the first | Korpershoek et al. 2020 (I2 5.3); wiki `claims/belonging-correlations-self-efficacy-achievement.md` |
| B2 | Teacher support predicts belonging more than peer support | r(teacher support received, belonging); r(peer help received, belonging), maths, end of year | both > 0; teacher ≥ peer | Allen et al. 2018 (wiki `claims/teacher-support-strongest-predictor-school-belonging.md`) |
| W1 | A brief belonging intervention helps only where the class affords belonging, and most for those who doubt | At day 200, half the learners in every class get their belonging appraisal raised by 1 SD in every taught domain. Outcomes: end-test d (maths) and share of assigned work done. Compare classes above vs below the median affordance; compare learners in the bottom vs top third of prior belonging | high-affordance d > 0 and at least twice the low-affordance d; bottom-third d > top-third d | Walton et al. 2023; Walton & Cohen 2011 |
| N1 | A committed minority tips a class practice at a threshold | Each class has settled on one practice. A committed minority of fraction C always uses the other. Measure the share of the rest using it after 40 school days, for C = .10, .15, .20, .30, .35 | ≤ .20 for every C ≤ .20; ≥ .60 for every C ≥ .30 | Centola et al. 2018 |
| N2 | Making performance visible lowers it where peers penalise effort | For 20 days, a weekly board of the class's top answerers is shown in classes whose peer norm penalises visible effort. Measure the relative change in correct optional-practice answers against the same classes without the board (a branch), overall, in the top quartile of prior and in the bottom quartile | −.40 to −.10; top quartile below overall; bottom quartile ≥ −.05 | Bursztyn & Jensen 2015 |
| A1 (built in) | Agentic engagement changes teacher support with a lag | Partial r of week-t agentic engagement with the change in support from t to t+1, controlling support at t | > 0 | Reeve 2013 |
| R1 (exploratory, not counted) | Protest wrong answers come from low-belonging learners and can be detected | Share of protest answers given by the bottom third of belonging; d of a misfit index (wrong answers on items the learner's level predicts right) between learners who protest and the rest | ≥ .60; ≥ 1.0 | I2 7.4–7.5 (Larrabee 2012, by analogy) |

Verdict string: `V5D: n OF 5` over B1, B2, W1, N1, N2, with failures listed. A1 is reported as plumbing.

## Added patterns for v6a (2026-10-30, before any v6a run)

v6a adds three parts of V6-DESIGN.md.
- **Levels of mastery (L).** Each learner and component gains a familiarity beside strength, raised by
  any exposure and decaying more slowly. Multiple-choice answers use recall or, failing that,
  familiarity. Learning from an attempt depends on whether retrieval succeeded.
- **Transfer (T).** Each learner and component has a span: the distance from the taught context
  within which the learner sees that the component applies. Items further away cost logits in
  proportion to the excess. Varied successes, comparison of cases and invention widen the span;
  repetition in one context does not.
- **Discrimination (D).** Before answering an item that does not announce its component (review
  practice, tests), the learner must pick the component. A neighbouring taught component is chosen
  instead with chance similarity × sigmoid(−discrimination). Discrimination grows only when the
  choice has to be made, more after an error.

Evidence: `a literature note` (patterns K3-a to K3-i)
and `L1-principles-audit.md` (IL1, IL3).

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| LA | Recognition is easier than recall but ranks learners the same | Stem-equivalent MC and constructed versions of 20 items per learner at year end: (MC − CR) / SD of learner scores; correlation of learner scores corrected by split-half reliabilities | 0.4–0.9; ≥ .90 | K3-a (Rodriguez 2003; Breuer et al. 2023 ≈ 0.65) |
| LB | Recall fades faster than recognition | After a year without use (branch at year end), share correct on recognition vs recall of the same components | ratio ≥ 2 | K3-b (Conway et al. 1991: 71% vs 32%) |
| LC | Level labels do not predict difficulty | Spearman ρ between item level (recognise, recall, apply) and empirical difficulty across practised short items | \|ρ\| ≤ .20 | K3-c (Kibble & Johnson 2011: −.09) |
| LD | Recall practice beats recognition practice only when it succeeds | Final constructed test 7 days later, recall-practice minus recognition-practice arms, d: on a not-yet-taught component (low success) and a well-taught one (high success) | −.10 to +.10; > 0 | K3-d (Smith & Karpicke 2014) |
| LE | Retrieval practice transfers moderately | Retrieval practice vs re-exposure, then items at transfer distance 7 days later, d | .25–.55 | K3-e (Pan & Rickard 2018: .40) |
| LF | Fluency keeps growing after accuracy saturates | Learner–component sequences whose accuracy over 10 attempts first exceeds .9: relative change in median response time from the next 10 to attempts 41–50 | ≤ −.10 | K3-i |
| TF | Comparison raises far transfer | Two-case comparison vs separate study of the same cases: share correct on far-transfer items, ratio | 1.8–3.0 (direction built in: comparison widens span more; the size is the test) | K3-f (Gentner et al. 2003: 48% vs 19%) |
| TG | Equal routine performance, unequal transfer | Invention with contrasting cases vs tell-and-practice: difference on routine items; ratio on far-transfer items | \|diff\| ≤ .08; ≥ 1.8 (direction built in) | K3-g (Schwartz et al. 2011) |
| IL1 | Interleaving is worse in practice and better at test, more so after a delay | Four components practised blocked or interleaved: practice accuracy; mixed-test d after 1 day; after 30 days | blocked > interleaved; .20–.70; larger at 30 days | L1 IL1 (Rohrer et al. 2015: .42, .79); Brunmair & Richter 2019 maths .34 |
| IL3 | Interleaving helps more for similar components | IL1's 1-day d for component pairs above vs below the median similarity | above > below | L1 IL3 (Brunmair & Richter 2019; Carvalho & Goldstone 2014) |

Verdict string: `V6A: n OF 10`, listing failures. P3 (no far transfer across domains) and P8
(pre–post correlation) are re-reported: discrimination adds a learner × pair dimension the end test
does not share in full, and L1 expects it to loosen P8.

## Added patterns for v6b (2026-10-30, before any v6b run)

v6b adds attribution and persistence (V6-DESIGN.md part A; review
`a literature note`).
- **Attribution.** After an outcome on self-directed practice, a learner explains it as ability,
  effort or strategy, or something external (task, teacher, luck). The choice draws on:
  - a mostly domain-specific style, plus a general mindset;
  - their own confidence before the attempt (an expected failure gets a stable cause);
  - how hard the item was;
  - a self-serving bias.
- **What attributions move.**
  - An ability attribution for a failure lowers self-concept, raises performance-avoidance and
    lowers effort in the domain for a few days (helplessness).
  - An effort or strategy attribution raises effort.
  - An external one lowers value.
- **Persistence.** After each error, a learner may stop practising that domain for the day. The
  chance rises with the error run and with ability attributions, and falls with conscientiousness,
  mastery goals and the class's error climate.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| AT1 (built in) | Self-serving gap | d of per-learner internality-and-stability of success vs failure attributions | 0.6–1.3 | K4 A1 (Mezulis et al. 2004: .96) |
| AT2 | Attributions are weakly consistent across domains | r across learners of the share of failures attributed to ability, maths vs verbal | ≤ .35 | K4 A3 (Cutrona et al. 1984; F3 4.1; Tulis et al. 2016) |
| AT3 | Mindset goes with persistence and expectancy | r(mindset, share of maths practice days ended by quitting after an error), year 2; r(mindset, maths self-concept), end of year | −.40 to −.10; .05 to .30 | K4 A4 (Burnette et al. 2013: helpless −.24, expectancy +.16) |
| AT4 | Mindset relates weakly to achievement | r(mindset, end maths test) | .05–.20 | K4 A5 (Sisk et al. 2018: .10) |
| AT5 | A mindset intervention has a small effect, larger for low achievers | At day 200, half of each class gets mindset +1 SD; end maths test d overall; bottom third of prior vs top third | −.02 to .15; bottom > top | K4 R2 (Sisk et al. 2018 .08; Yeager et al. 2019) |
| PS1 | Wheel-spinning is uncommon | Skill builder on each taught domain's current component at day 300 (attempts until three right in a row, quitting allowed): share of learner–component pairs reaching ten attempts without mastery | .005–.12 | K4 P1 (Zhang et al. 2019; Kai et al. 2018) |
| PS2 | Many who stop early have quit, not mastered | Same skill builder: share of pairs quitting without mastery before the tenth attempt; quitters as a share of all who stopped before the tenth attempt | .04–.20; .30–.60 | K4 P3 (Kai et al. 2018: 10%; 44%) |
| PS4 | The same failure makes some learners helpless | After four failures on unsolvable items, change in accuracy on a well-learned component's items: learners who made an ability attribution during the failures vs those who did not | helpless change < 0 and below the others' | K4 H1 (Diener & Dweck 1978, 1980) |

Verdict string: `V6B: n OF 7` over AT2–AT5, PS1, PS2 and PS4; AT1 is reported as plumbing.

## Added patterns for v6c (2026-10-30, before any v6c run)

v6c replaces one misconception per component with knowledge in pieces (V6-DESIGN.md part K; review
`a literature note`).
- **Fragments.** Each taught domain has two intuitive fragments (p-prims), each cued by one or more
  of the domain's misconception components, so a fragment shows up across topics.
- **Context.** A fragment's cueing priority is held separately for school framing and everyday
  framing. Half of each misconception component's trap items are framed in everyday terms, and
  everyday framing also cues the correct schema less.
- **Change.** Correction, refutation, peers and discussion change a fragment's priority in the
  framing where they happen. A part of the change spills to the other framing. Teachers who know
  the misconception address both framings.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| KP-a | Everyday framing costs accuracy after instruction, and the loss goes to the intuitive answer | Year end, trap items of misconception components: accuracy on school-framed minus everyday-framed items; share of everyday-framed errors that are the intuitive answer | .20–.45; ≥ .60 | K1-a (Steinberg & Sabella 1997 via Bao & Redish: 90% vs 54%) |
| KP-b | Most learners are naive before instruction; a strong course ends mostly expert, a weak one mixed | Bao–Redish model density on 5 trap items of a misconception component (expert, intuitive, other): intuitive weight before the component is taught; expert weight at year end in classes whose teacher knows the misconception; expert and intuitive weights in classes whose teacher does not | .60–.80; .55–.75; both .40–.60 | K1-b (Bao & Redish 2006: .69; .66; .46 / .50) |
| KP-c | One class state dominates | Year end, all learners: largest eigenvalue of the model density; ratio to the second | .70–.85; 3–5 | K1-c (Bao & Redish 2006) |
| KP-g | Answers switch with context, not at random | Year end: agreement of a learner's answer type (intuitive or not) between two items with the same framing, minus agreement across framings | ≥ .15 | K1-g (diSessa et al. 2004; band by judgement) |

Verdict string: `V6C: n OF 4`, listing failures. C4 (misconception share of errors rising with
ability) is re-reported: knowledge in pieces predicts that able learners' remaining errors come from
everyday-framed items where the intuition is still cued.

## Added patterns for v6d (2026-10-30, before any v6d run)

v6d adds open and wicked tasks (V6-DESIGN.md parts N and W; review
`a literature note`), as year-end experiments on the
learners the year produced.
- **The task.** An open task is N = 10 design choices scored against G goals. Each goal depends on
  each choice together with K others (an NK landscape; Levinthal 1997). A well-structured task has
  G = 1 and K = 0; a wicked one has G = 3 and K = 3.
- **How a learner searches.**
  - The learner knows a choice with chance equal to their share of limit on the component it draws
    on. Some choices draw on another domain.
  - Known choices are judged correctly. Unknown choices are judged with noise that falls with
    working-memory capacity.
  - Each step is a local change or, with chance set by an exploration temperature, a jump.
  - The temperature combines a trait, mastery goals (raise it), performance-avoidance (lowers it)
    and entrenchment. Entrenchment means a familiar adequate route lowers exploration more the
    better the learner knows it, except at the very top.
- **Scoring.** Raters weight the goals differently (Dirichlet weights) and add noise.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| NW-a | Divergent output relates weakly to capacity | r(capacity, number of distinct acceptable solutions found on open wicked tasks) | .15–.35 | K2-a (Kim 2005 .17; Gerwig et al. 2021 .25) |
| NW-c | A familiar adequate route blocks a better one, less so at the top | Share finding the best solution with the familiar route present vs absent: the level difference (in SD of level) at which the two conditions match; ratio of find rates in the top decile vs overall | 2–4 SD; top-decile ratio nearer 1 | K2-c (Bilalić et al. 2008: ≈ 3 SD) |
| NW-h | Well-connected classes converge fast and stop early on rugged tasks | Class mean best value on a wicked task, fully connected copying vs groups of five with mixing: difference at round 5 and at round 30; same on a K = 0 task | full ahead at 5 and behind at 30 on the wicked task; not behind at 30 on K = 0 | K2-h (Lazer & Friedman 2007; Derex & Boyd 2016) |
| NW-i | Raters of open products need 2–4 to be dependable | G-study of 10 raters on learners' final wicked-task solutions: raters needed for G ≥ .80; the same for a well-structured task | wicked 2–4; well-structured fewer | K2-i (Silvia et al. 2008) |

Verdict string: `V6D: n OF 4`, listing failures. NW-h is close to built in, since copying on
networks is Lazer & Friedman's own model; what it adds is learners whose search comes from the year's
knowledge and goals.

## v7a: three rival fixes for over-predictable learners (2026-10-30, before any v7a run)

In every version the end test correlates with the mid-year test at .79–.85 (P8, real .53), and
prior level predicts gains positively. v7a runs three rival structural fixes from the same base
(v6d). It scores each against the registered P8 and Z3 bands, with no new bands. Each rival's size
is set here, before it runs.

- **A. Test-day state.** A test sitting draws on the learner's state that day, as practice already
  does: the persistent state and engagement episode, plus a shock shared by every item of the
  sitting, with SD TEST_SD = 0.8. Temporary state is signal about the learner on that day; the
  model so far omitted it from tests.
- **B. Practice–test mismatch.** Test items sit at distance TEST_DIST = 0.3 from the taught
  context, where practice items sit at 0 (recall) or 0.1–0.5 (apply). Learners' transfer spans then
  enter tests.
- **C. Drifting learning rate.** Each learner's learning rate has a drift on the log scale: an
  autoregressive process with SD DRIFT_SD = 0.4 and a half-life of DRIFT_HALF = 120 days,
  unrelated to standing.

Each rival is run on seeds 0 and 1. A rival is said to fix the gap if P8 passes on both seeds
without losing a pattern that passed in v6d on both seeds.

Three signatures are reported, not scored, as the data that would tell the rivals apart:
- test–retest correlation of the same form two school days apart (A lowers it; B and C do not);
- the correlation between learners' growth slope over the year and their starting level (C lowers
  it);
- the gain on far versus routine test items (B).

## Correction to P8 (2026-10-30, after v7a)

P8a's band (.40–.70) came from Simonsmeier et al. 2022's meta-analytic pretest–posttest
correlation (r = .534). That is an average over learning studies with many kinds of instruments,
often short and researcher-made. The harness compares two 40-item tests of the same domain six
months apart. The closer real analogue is a standardised test given twice: MAP Growth maths
fall–spring correlations are .85–.89 in grades 3–8 and winter–spring .88–.92 (NWEA, *MAP Growth
Technical Report 2025*, Table 7.10). The model's .82–.85 (and two-day retest .91) sits inside that.
- **P8a** is reported from v7a as target in doubt, with both comparisons shown.
- **P8b** (prior level should not predict gains: Simonsmeier et al.'s r = −.06 with normalised
  gains) stands. The model's +.13 to +.18 is a real discrepancy.

## v7a2: a smaller test-day state (2026-10-30, before any v7a2 run)

Rival A at TEST_SD = 0.8 brought P8b into band (.005, −.07) but lowered the two-day retest to .83,
below MAP's short-interval stability. v7a2 runs A with TEST_SD = 0.4, set here. It counts as a fix if:
- P8b passes on both seeds;
- the two-day retest correlation stays within .86–.94 (MAP winter–spring .88–.92, widened for the
  model's shorter test);
- no pattern that passed on both seeds in v7a-base is lost.

## Added patterns for v7b: adolescence and the middle-school transition (2026-10-30, before any v7b run)

v7b (review `a literature note`) runs one cohort
through grades 3–8 as three two-grade cycles of the existing year.
- **Carried between cycles:** motivation, beliefs, goals, belonging, identity, attribution and
  intuitive fragments. Each new curriculum starts from a level set by the previous cycle's
  attainment. Capacity grows with age.
- **Puberty.** Each learner has a pubertal onset age (normal, mean 12, SD 1), and pubertal status
  rises with age past onset.
- **Peer weight.** Peer pathways (classmates' work avoidance, friends' pull on value, conformity in
  class practices, the visible-effort norm) are weighted by (1 + pubertal status), times a resistance
  that rises after 14 (Steinberg & Monahan 2007).
- **Stage–environment fit.** The need for autonomy rises with pubertal status. The gap between it and
  the autonomy a class offers lowers value and mastery goals weekly (Eccles et al. 1993).
- **Teacher support feeds value,** more for low achievers (Midgley et al. 1989).
- **Smooth drift.** Value drifts down at a rate set from the meta-analytic decline (calibration,
  Scherrer & Preckel 2019).
- **The transition.** At the start of grade 7, the cohort branches into two tracks:
  - K-8: classes stay together;
  - middle school: classes are re-formed by level, friendships re-formed, teachers less warm and
    offering less autonomy, the class climate moved from mastery toward performance (Feldlaufer et
    al. 1988; Anderman & Midgley 1997).
- **No direct penalty** on achievement or learning from the transition or from pubertal timing.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| AD1 | Entering a middle school lowers achievement | Maths test, middle-school minus K-8 track, d: end of grade 7; end of grade 8 | −.30 to −.10; < −.05 | K5 SE3–SE4 (Schwerdt & West 2013: −.22 at a grade-7 move; Rockoff & Lockwood 2010) |
| AD2 | The drop is larger for low achievers | End of grade 7: drop for learners below the median at the end of grade 6 ÷ drop for those above | ≥ 1.3 | K5 SE5 (Rockoff & Lockwood: ≈ 1.5) |
| AD3 | Motivation falls smoothly, not mainly at the transition | Mean maths value by grade, K-8 track, grades 3–8: share of between-grade variance on a linear trend; decline over grades 6–8 in the middle-school track ÷ the same in the K-8 track | ≥ .80; ≤ 1.5 | K5 MD1, MD3 (Lepper et al. 2005: 96%; Scherrer & Preckel 2019: transition not a significant moderator) |
| AD4 | Teacher relationships matter more for engagement later | r(teacher support, effort) at the end of grade 8 (middle-school track) minus at the end of grade 4 | > 0 | K5 TC2 (Roorda et al. 2011) |
| AD5 | Pubertal timing barely relates to achievement | r(onset age, maths test at end of grade 8), K-8 track | \|r\| ≤ .10 | K5 PU2 |

The rate of the smooth drift is a calibration, so the size of the decline is not a test; its shape
(AD3) is. Verdict string: `V7B: n OF 5`.

## v7b2: middle-school classes formed at random (2026-10-30, before any v7b2 run)

In v7b, entering a middle school hurt above-median learners more than below-median ones, against
AD2. The candidate explanation is the comparison effect: classes re-formed by level raise low
achievers' standing in class, and with it their self-concept and value. v7b2 is one rival: the same
transition with classes re-formed at random. It is scored on the v7b patterns. If AD2's ratio rises
above 1, the reversal came from the way classes were re-formed.

## Added patterns for v7c: conceptual change by prevalence (2026-10-30, before any v7c run)

v7c changes how conceptual change works (reviews K1 §2.5, I3 §5.4 and §6.2, L1 row 9). Before, it
only weakened the intuitive fragment after it fired. Now the correct schema also gains cueing
priority in each framing, so the two coexist and one prevails (Potvin et al. 2015; Shtulman &
Valcarcel 2012).
- **What is added.** Each learner and misconception component has a schema cue per framing (starting
  at 1 in school framing and 0.7 in everyday framing, as in v6c).
- **What raises it.** A teacher who knows the misconception raises it weekly in both framings.
  Correction after a trap error raises it in the error's framing, with 30% spillover.
- **Confidence.** Both the correction of the fragment and the gain in schema cue scale with the
  learner's confidence before the error (hypercorrection; Butterfield & Metcalfe 2001).

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| RF1 | Refutation teaching beats standard teaching on misconceptions | Branch at day 300 on a taught misconception component: a refutation lesson vs a standard lesson, half of each class; trap items in both framings 7 days later, d | .20–.60 (the direction is built in; the size is the test) | Schroeder & Kucera 2022 (g = .41) |
| KP-a, KP-b | as registered for v6c | | | |
| C4 | as registered for v5a | | | |
| HC1 (built in) | Confident errors are corrected more often | Errors on trap items with feedback; share right on the same items a day later, top third of confidence vs bottom third | top > bottom | Butterfield & Metcalfe 2001 |

Verdict string: `V7C: n OF 4` over RF1, KP-a, KP-b and C4, plus HC1 as plumbing.

## Correction to C4's harness and patterns for v7d (2026-10-30, before any v7d run)

**C4 harness.** C4 has counted errors on every item of a misconception component, but only trap
items can draw the intuitive answer. Eedi's diagnostic questions, the source of C4's target, are all
diagnostic: each wrong option maps to a misconception. From v7d, C4 is computed on trap items
(C4t, same bands), with the old statistic still reported. Measured on trap items in a v7c world, the
intuitive share of errors falls with mastery (.63 → .15), where Eedi's rises (30% → 61%).

**v7d: a known state with a small slip.** Learners near automation still miss 18% of non-trap items in
v7c, so random errors swamp systematic ones. v7d mixes a known state into the response to a short
item: P = κ (1 − SLIP) + (1 − κ) q, with κ = sigmoid(KN_K (share of limit − 0.75)), KN_K = 12 and
SLIP = 0.05, the knowledge-tracing convention this programme's simulators use (slip 0.05–0.10). q is
the existing logistic response, gated by noticing. The intuitive fragment, discrimination and
guessing act as before.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| SL1 | Learners who know a component rarely slip | Error rate on non-trap short items in practice where the component's share of limit is ≥ .75, year 2 | .03–.12 (band by judgement around the convention; no empirical estimate in this programme) | BKT slip convention; `a separate study` |
| C4t | as C4, on trap items | | .20–.40; .50–.75; gap ≥ .15 | Eedi (this programme) |
| RF1, KP-a | as registered | | | |

Verdict string: `V7D: n OF 4` over SL1, C4t, RF1 and KP-a.

## v7e: choosing among options by elimination (2026-10-30, before any v7e run)

Eedi's systematic share counts which option a learner chose. A learner who is guessing spreads their
errors over the wrong options, while one with partial knowledge eliminates implausible ones and lands
on the plausible, misconception-matching option. v7e adds this to multiple-choice trap items.
- **The rule.** A wrong answer not produced by the intuitive fragment chooses the misconception's
  option with chance 1/3 + (2/3) × elimination, where elimination is the learner's share of limit on
  the component. Otherwise it chooses at random among the other wrong options.
- **Effect on learning.** A misconception-option choice counts as an intuitive error, so it is
  corrected with feedback, as other intuitive errors are.
- **New statistic.** C4m is C4t computed on multiple-choice trap items only, the closest analogue
  of Eedi's four-option questions, with C4's bands.

Verdict string: `V7E: n OF 3` over C4m, RF1 and SL1.

## v7f: spaced retrieval lengthens a component's half-life (2026-10-30, before any v7f run)

Until now a component's forgetting half-life is set when it is taught and never changes. v7f adds the
spacing effect at the component level (reviews H2 §4.5–4.6, L1 SP1; Cepeda et al. 2008).
- **The rule.** The first practice of a component on a new calendar day multiplies its half-life by
  1 + SP_G × (1 − exp(−gap / SP_T)), where gap is the number of days since it was last practised,
  up to HALF_MAX. Repetitions within a day add nothing.
- **Constants:** SP_G = 0.15, SP_T = 10 days, HALF_MAX = 2,000 days.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| SP1 | There is an optimal gap, about a sixth of the retention interval | New components (two isolated domains): a lesson and one practice session, a second session after 1, 2, 5, 10 or 20 school days (≈ 1, 3, 7, 14, 28 calendar days), a test 50 school days (≈ 70 calendar days) after the second session; the gap with the highest score | 5 or 10 school days (≈ 7–14 calendar days; real ≈ 17% of 70 ≈ 12) | Cepeda et al. 2008 (L1 SP1) |
| P13 | as registered (summer loss .03–.20) | | | |
| IL1 | as registered for v6a (interleaving benefit larger at 30 days than at 1) | | | |

LB (recognition vs recall after a year) is re-reported: spacing should make recall after a year
higher, which takes LB further from its target. Verdict string: `V7F: n OF 3`.

## v7g: peers as relationships; generation rate (2026-10-30, before any v7g run)

Two structural changes prompted by v5d's B2 and v6d's NW-a.
- **Relational peer support.** Belonging's peer term has been help received, which in the model is
  remedial, so it marked struggle. From v7g, the peer term is relational: the number of friends,
  plus being asked for help that week (both standardised). Help received drops out of belonging.
  The source is Wentzel 1998 and the peer-support themes in Allen et al. 2018, via the wiki;
  learning-wiki `claims/teacher-support-strongest-predictor-school-belonging.md`.
- **Generation rate.** On open tasks, the number of candidates a learner generates is
  BASE × exp(GEN_B × capacity), with GEN_B = 0.3 and BASE = 40 steps at mean capacity. Processing
  speed sets how many ideas are generated (K2 §2).

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| B2r | Peer relationships and teacher support both go with belonging, teacher support more | r(teacher support, maths belonging); r(number of friends + help given in year 2, maths belonging) | both > 0; teacher ≥ peer | Allen et al. 2018 (via wiki) |
| NW-a | as registered | r(capacity, distinct acceptable solutions) | .15–.35 | K2-a |

Verdict string: `V7G: n OF 2`. B2, the registered statistic using help received, is re-reported.

## v7h: spacing that grows with retrieval difficulty; rapid guessing at low expectancy (2026-10-30, before any v7h run)

Two structural changes.
- **Spacing that grows with difficulty** (prompted by v7f's flat SP1). This replaces v7f's rule.
  - A new day's first *successful* retrieval of a component multiplies its half-life by
    1 + SP_G2 × (1 − R), where R = 1 / (1 + gap / half-life) is how much of it was still
    retained (as FSRS does for items).
  - A failed first retrieval multiplies the half-life by SP_FAIL.
  - Constants: SP_G2 = 2.0, SP_FAIL = 0.85, ceiling 2,000 days.
- **Rapid guessing** (prompted by v7e's C4m bottom; Wise & Kong 2005; Wise & DeMars 2005). On
  self-directed practice, a learner guesses without engaging the item with chance
  sigmoid(RG0 + RG_K × (0.4 − judged chance of success)), with RG0 = −3 and RG_K = 4.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| SP1 | as registered for v7f | best gap | 5 or 10 school days | Cepeda et al. 2008 |
| IL1 | as registered for v6a | | | |
| C4m | as registered for v7e | | .20–.40; .50–.75; gap ≥ .15 | Eedi |
| P13 | as registered | | .03–.20 | |
| RG1 | Rapid guesses come mostly from low achievers | Share of year-2 rapid guesses made by the bottom third of prior level | ≥ .50 (direction; no rate band) | Wise & Kong 2005 (direction) |

Verdict string: `V7H: n OF 5`.

## v7i: two stores per component, labile and durable (2026-10-30, before any v7i run)

Three failures (LD, LE, SP1) share one cause: the model has items, which do not transfer, and
components, which change slowly, but nothing at the grain of what is learned in a session. v7i gives
each component two stores (complementary learning systems, McClelland et al. 1995; review H2 for the
forgetting forms).
- **The labile store.** Gains from practice and lessons enter a labile store that forgets on the FSRS
  power curve from a stability that starts at LAB_S0 = 2 days.
- **Consolidation.** Each school day, a share CONS = 0.15 of the labile gain still retained moves into
  the durable component (theta), which forgets as before.
- **Stabilisation.** A new day's first successful retrieval multiplies the labile stability by
  1 + LAB_G × (1 − R), with LAB_G = 3; a failed one by 0.8. Retrieval within a day adds nothing to
  stability.
- **Responses** use the durable level plus the retained labile gain.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| LD, LE | as registered for v6a | | ±.10, > 0; .25–.55 | K3-d, K3-e |
| SP1 | as registered for v7f | best gap | 5 or 10 school days | Cepeda et al. 2008 |
| IL1 | as registered for v6a | | | |
| P13 | as registered | | .03–.20 | |

Verdict string: `V7I: n OF 5`.

## v7j: attributions read expectancy from domain self-concept (2026-10-30, before any v7j run)

In v6b, the expectancy that shapes an attribution was the learner's judged chance of success on the
item. That follows general ability, so attributions were as consistent across domains as abilities
(AT2 .48–.50). In Weiner's and Eccles's accounts, the expectancy is the learner's self-concept in that
domain. Self-concepts barely correlate across domains (P2), real (Möller et al. 2009) and in the model.
v7j makes the attribution's expectancy cue sigmoid(self-concept in the domain) in place of the judged
chance. The item's difficulty cue stays as it was.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| AT2 | as registered for v6b | r across learners of the share of failures put down to ability, maths vs verbal | ≤ .35 | K4 A3 |
| AT3, AT4 | as registered | | | K4 A4, A5 |

Verdict string: `V7J: n OF 3`. AT1 (self-serving gap) is re-reported.

## Harness correction: SP1 and LD on the studied material (2026-10-30, before any run of the corrected versions)

Cepeda et al. 2008 and Smith & Karpicke 2014 test the material learned in the study sessions. The
model's analogue is item memory, not fresh items of a component, which v7i showed a few attempts
cannot move. Two corrected statistics run on 20 new facts of an isolated component (as P9 does),
using the world's own item-memory rules and no school days.
- **SP1f.** Session 1 is study plus two retrievals. Session 2 is two retrievals after a gap of 1, 3,
  7, 14 or 28 calendar days. The test comes 70 days after session 2. The statistic is the gap with
  the highest recall. Band: 7 or 14 days (real optimum ≈ 12).
- **LDf.** Recall practice vs recognition practice (two each, after a study). Recognition practice is
  modelled as success with the item's multiple-choice chance, at the effort of an easy retrieval. The
  final recall test comes 7 days later, in a low-success regime (hard facts) and a high-success one
  (easy facts). Bands as LD: −.10 to +.10; > 0.

The original SP1 and LD are still reported.

## v7k: feedback after retrieval in item memory (2026-10-30, before any v7k run)

When an attempt is followed by the correct answer, the trace is restudied. Without feedback, a failed
retrieval keeps v4's rule (stability halves). With feedback, the new stability is the larger of that
and FB_S × S0, and the fast boost is refreshed. A failed attempt then leaves a trace at least as
strong as a first study (errorful generation and pretesting; Kornell, Hays & Bjork 2009), with
FB_S = 1.0. School practice keeps its current rule, since answers are shown there only through help.
The fact paradigms of the harness correction use feedback, as their sources did. Measured as in the
correction run, on SP1f and LDf with the same bands. P9 is unaffected and re-reported.

## Correction to C4's statistic (2026-10-31)

C4's target comes from the difficulty-sources study M4. Its statistic is
the systematic share **S = 1 − 3 s3**, where s3 is the share of a question's errors on its
least-chosen wrong option: errors beyond an even spread over the three wrong options. It is not the
share of errors on the misconception's option, which every harness here has reported. A pure guesser
has S = 0, not a third.
- **Conversion.** In the model, a wrong answer that is not the misconception's option is spread
  evenly over the other two. So S = (3m − 1) / 2, where m is the share on the misconception's option.
- **Recomputed C4m.** From v7e on, S passes C4's bands on both seeds in every version: bottom
  .21–.36, top .50–.59, gap .22–.33.
- **Retraction.** The v7e write-up's claim that Eedi's weakest learners answer at chance came from
  the same misreading, and is withdrawn.
- **From here,** the harness reports C4S.

## EE: the model against the programme's Eedi results (2026-10-31, before any EE run)

Three results from the difficulty-sources study (eedi_errors.py, M2–M4) are added as
patterns, measured on the current base (v7k). Measured at year end on a branch: every learner answers
every multiple-choice trap item of the misconception components, with no learning. Each answer is
right, the misconception's option, or one of the two other wrong options (chosen evenly). Confidence
is the learner's judged chance before answering, centred on that learner's mean. Ability deciles use
the learner's overall share of limit on the taught components; Eedi's ability is accuracy on other
answers.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| EE1 | Attraction to the popular wrong option falls with ability (no inverted U) | Share of answers on the most-chosen wrong option, by ability decile | peak in decile 1–2; top decile ≤ 1/3 of bottom | Eedi M2: 27%, 22% (4th), 15% (7th), 4% (top) |
| EE2 | The middle third sits between | Systematic share S, middle ability third | .38–.58 | Eedi M4: 48% |
| EE3 | Misconception errors are made more confidently than other errors | Centred confidence: correct; popular-option errors; other errors | ordered correct > popular > other; popular − other > 0 | Eedi M3: +4.2, −4.2, −9.7 (points of 100) |

Verdict string: `EE: n OF 3`. C4S (bottom and top thirds) is re-reported.

## Consolidation pass (2026-10-31, before any consolidation run)

The base (v7k, two stores off) is run on seeds 0–4, and each of 19 mechanisms is removed in turn on
seeds 0–1 (`consolidate.py`; list and overrides there). Reading rules, fixed now:
- **Carried / fragile.** A registered pattern is *carried* by the base if it passes on all 5 base
  seeds, *fragile* if on some, and *absent* if on none.
- **What a mechanism supports.** A mechanism *supports* a carried pattern if removing it fails that
  pattern on both ablation seeds. It *opposes* a non-carried pattern if removing it passes that
  pattern on both seeds.
- **Pruning.** A mechanism that supports no pattern, and whose removal loses nothing on either seed,
  is a candidate for pruning. It is only pruned if no registered pattern depends on it by design.
- **Spacing.** The two spacing rules (v7f, v7h) are compared on the same seeds. The one keeping more
  carried patterns becomes the base.

## v7l: item memory after K7 (2026-10-31, before any v7l run)

v7l replaces v7k's floor with the rules proposed in review K7
(`a literature note`).
- **Success.** Stability grows as before. The effort term uses the chance of *recalling* the answer,
  never the multiple-choice chance of success.
- **Failure without the answer** (no feedback, or a right/wrong verdict only): stability halves.
- **Failure with the answer straight after.** Halve, then apply a study boosted by 1 + π ρ
  (π = 0.35; ρ = relatedness of cue and answer: 1 for meaningful school facts, 0 for arbitrary
  pairs). The result is capped at what a success would give.
- **Multiple choice.** An answer reached by recall updates as a success. One reached by recognition
  or guessing updates as a study.

**The fact harness.** It gains differences between learners: each learner's facts are easier by
their standardised level, at 1 logit per SD. Session 1 trains to criterion, as in Cepeda's studies:
study, then up to three retrievals with the answer until one succeeds.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| TR1 | Testing beats restudy more when retrieval succeeds; feedback rescues low success | Two retrieval attempts vs two studies after one study, final recall 7 days later, d. Without feedback at initial success ≤ .50 and > .75; with feedback at ≤ .50 | −.15 to .20; .30 to .90; .40 to 1.30 | Rowland 2014 (g .03; .56; .99) |
| RM1 | With feedback and plausible lures, recall and MC practice are about equal | Recall − MC practice with feedback, final recall 7 days later, d, at recall success .35–.60 | \|d\| ≤ .30 | Smith & Karpicke 2014 (pooled d .07) |
| KF1 | A failed attempt with the answer beats study for related material, not arbitrary | Final recall, attempt-then-answer minus equal study: related; unrelated | +.03 to +.20; \|diff\| ≤ .05 | Kornell et al. 2009 |
| SP2 | Spacing ridgeline | 70-day retention after two sessions with gaps 0, 1, 3, 7, 14, 21, 28, 56 days: best gap; best ÷ zero-gap recall | 7–21 days; ≥ 1.5 | Cepeda et al. 2008 |

P9 (testing effect, school harness) is re-reported in the next full run. Verdict string: `V7L: n OF 4`.

## v7m: a successful retrieval teaches at least what a study does (2026-10-31, before any v7m run)

Prompted by v7l's TR1. Under the FSRS-style effort term, an easy successful retrieval adds less than a
restudy, so the testing effect shrinks as initial success rises. Rowland 2014 finds the reverse. v7m
floors the update after a success at the update a study would give, so easy successes are never worse
than studying. Failures without feedback still halve stability. Same patterns and bands as v7l (TR1,
RM1, KF1, SP2). Verdict `V7M: n OF 4`.

**v7m result (recorded before v7n).** Identical to v7l: the floor never binds, since for S > 0 a
success always grows stability more than a study (S·grow ≥ S·(1 + 0.2 (grow − 1))). The real cause of
TR1's flat profile is that both arms gain almost nothing when recall right after study succeeds about
98% of the time, because the gain scales with (1 − p).

## v7n: retrieval has a base benefit beside its effort term (2026-10-31, before any v7n run)

The growth multiplier becomes 1 + G_STAB S^−S_EXP (RET0 + exp(R_EFF (1 − p)) − 1), with RET0 = 0.5, so
an easy success still strengthens memory. A study gets STUDY_FRAC of that, as before. This is the
reading of Rowland 2014's moderator that K7 favours: retrieval itself is the active ingredient, and
effort adds to it. Same patterns and bands (TR1, RM1, KF1, SP2). Verdict `V7N: n OF 4`.

## Corrections to M1 and M2 (2026-10-31, after review K6)

Review `a literature note` bears on both
discussion patterns.
- **M1's asymmetry band (≥ 5)** is the top of the real range for undergraduates. Tullis & Goldstone
  2020 give about 3:1 (28% of wrong answers became right, 5% of right answers wrong), and
  7-year-olds in Miller & Brownell gave 52:8 ≈ 6.5:1 on conservation. M1's asymmetry is reported
  from here against both, as target in doubt. v5c3's 4.1–4.2 sits inside the real range.
- **M2 is mis-specified against its source.** Tudge 1986 measured rule change at post-tests days
  later, not answer switches within a discussion. Its regression came mostly from the *higher*
  partner in unequal pairs (−0.72 rule levels; lower partners +0.84), with arguing pairs declining
  vs improving 0.7–1.0. M2 as registered (switches in similar-level pairs) is reported from here as
  target in doubt.
- **Re-specification.** The re-specified pattern (higher vs lower partner change at a delayed
  post-test, no feedback) will be registered with the demonstrability mechanism K6 proposes (v7o),
  before it runs.

## v7p: judgements of learning, and item recall that persists over minutes (2026-10-31, before any v7p run)

The first step of self-regulated learning (review K8, `a literature note`,
build order: judgements before any choice reads them). It runs on the fact harness (`facts.py`) in a new
module, `srl.py`, so `world.py` stays frozen while the consolidation queue runs.

**Item recall that persists.** In v7n each recall attempt is a fresh coin flip given the item's chance,
so two tests a few minutes apart agree little more than chance allows. Estes' stimulus-fluctuation view
says recall of an item depends on a sampled state that drifts slowly. v7p adds a per-learner, per-item
accessibility u (logits, SD U_SD = 3.0) that persists with correlation exp(−Δt / U_TAU), U_TAU = 1 day.
It is added to the item's logit wherever recall is computed, including the effort term.

**Judgements of learning.** Before each judgement the learner tries to recall the answer covertly.
- If the item was just studied and is still in working memory, the attempt succeeds and teaches nothing.
- Otherwise it is an ordinary retrieval without feedback.
- The judgement in logits is: bias_i + logit(φ_i p_now + (1 − φ_i) p_dur) + K_O (2o − 1) + noise (SD J_SD).
  - p_now includes the fast trace; p_dur excludes it.
  - o is the covert outcome.
  - bias_i ~ N(0.4, 0.6) is a general better-than-average shift, independent of ability.
  - φ_i = 0.6 − 0.3 z_i, clipped to [0.2, 0.9], is the weight on present fluency, falling with level.
  - K_O = 0.5, J_SD = 0.8.
- **Memory for past test.** After a test of the item, the judgement is mixed with that outcome:
  jol ← (1 − A) jol + A · outcome, A = 0.5.
- **Self-assessed percentile.** After a multiple-choice test, the learner judges each item. An item
  recalled during the test has o = 1. For any other item, the judgement has no outcome term. The judged
  score is the mean of these judgements. It is turned into a percentile against the true mean and SD of
  scores.

**Harness rule for difficulty.** In each paradigm the mean item difficulty is chosen from the grid −1 to 5
(step 0.5) as the value whose first-test recall is nearest .45. This is computed in the code, not set by hand.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| TC1 | Recall is consistent from one test to the next | One study, two cued-recall tests 2 and 5 minutes later, no feedback: P(correct on 2 \| correct on 1); P(correct on 2 \| wrong on 1) | ≥ .65; ≤ .20 | Estes, Hopkins & Crothers 1960, RTT (≈ .71; ≈ .09) |
| J1 | Delayed judgements resolve far better than immediate ones | Mean within-learner gamma of judgement against recall 15 minutes later: immediate; delayed (after the list); recall difference delayed − immediate, d | immediate .15–.55; delayed ≥ .60 and at least .20 above immediate; d −.10 to .25 | Nelson & Dunlosky 1991; Rhodes & Tauber 2011 (resolution g .93, recall g .08) |
| J2 | Underconfidence with practice | Two study–judge–test cycles: mean judgement − recall on cycle 1; on cycle 2; gamma cycle 2 − cycle 1 | 0 to +.20; −.25 to −.03; > 0 | Koriat 1997; Koriat et al. 2002 |
| J3 | The quartile plot | Self-assessed percentile by quartile of actual score: bottom quartile; top quartile | 50–72; 62–82 | Kruger & Dunning 1999; Ehrlinger et al. 2008 (≈ 61; ≈ 73) |
| J4 | Error of self-assessment barely depends on ability | Glejser test: standardised slope of \|residual of self-assessed on actual percentile\| on actual percentile | \|β\| ≤ .15 | Gignac & Zajenkowski 2020 |

The v7n fact patterns (TR1, RM1, KF1, SP2) are re-run under the persistence rule and reported. As a
diagnostic, not counted, J4 is also computed with `world.judged()`, whose monitoring accuracy rises with
level (from 0.3 to 1.0). K8 expects that rule to fail J4. Verdict `V7P: n OF 5`.

**What comes next (v7q, registered before it runs).** Study choice will read these judgements:
- which item to study;
- dropping items judged known;
- rereading or self-testing, chosen by strategy strengths that track the gain the learner *feels*;
- learner control against program control.

**v7p result, seed 0 (recorded before v7p2).** `V7P: 0 OF 5`.
- TC1: .76 and .20; the second value is just outside its band.
- J1: immediate gamma .09; delayed .35; recall d −.09.
- J2: cycle 1 +.06; cycle 2 +.03, so no underconfidence; gamma gain +.40.
- J3: every quartile judges itself below average (7, 14, 27, 42). J4: β .50.
- `world.judged()` as a diagnostic: quartiles 22, 38, 55, 79, r .96, β .48. It fails J3 as well as J4,
  because it tracks the score far too closely.
- Under persistence the fact patterns go from v7n's 1 of 4 to 2 of 4:
  - TR1 without feedback now has Rowland's shape (−.07 at low success, .56 at high), but with feedback
    at low success it reaches only .25;
  - KF1 passes (.038 and −.004);
  - SP2 is still flat (best gap 0, ratio 1.00).

Diagnosis:
- **J3 is a rule error.** On a four-option test a learner who judges recall at j expects to be right
  .25 + .75 j of the time. The registered rule left out guessing, so every judged score fell below
  the true scores.
- **J1 and J2 are rule choices that did not work.**
  - The outcome term was applied while the answer sat in working memory. It added a constant there,
    and at K_O = 0.5 it was too weak to make delayed judgements track the covert attempt.
  - Fluency saw nothing of the accessibility state. With item differences dominated by that state,
    immediate judgements had almost nothing to resolve with.

## v7p2: judgements that read an attempt only when one is made (2026-10-31, after v7p, before any v7p2 run)

Changes from v7p:
1. **No attempt from working memory.** With the answer still present there is no retrieval signal,
   so the outcome term is dropped.
2. **K_O = 2.0.** An informative covert attempt dominates the judgement (Nelson & Dunlosky's account of
   delayed judgements). Its value is set from that account, not fitted.
3. **Encoding fluency.** The fluency cue sees ENC = 0.3 of the accessibility state as it was at study.
   Learners have some sense of whether they formed a good link.
4. **Guessing in self-assessment.** On the multiple-choice test, each item's judged chance of being right
   is .25 + .75 j.

Same patterns, bands and harness rules. Verdict `V7P2: n OF 5`, seeds 0 and 1.

**v7p2 result, seeds 0 and 1 (recorded before v7p3).** `V7P2: 1 OF 5` on both seeds, with J4 passing
(β −.09 and .04).
- TC1: .76/.20 and .77/.21, just outside the band.
- J1: immediate gamma .59; delayed .69 and .70. Delayed now passes its own bound, but the gap is .10
  where ≥ .20 was required, and immediate is above .55.
- J2: cycle 1 −.03; cycle 2 −.01. Barely different.
- J3: bottom quartile 32 and 29 (band 50–72); top 78 and 70 (in band).
- `world.judged()`: β .48 and .25, r .96 on both seeds. It fails J4 and tracks scores far too closely.

Diagnosis. **In item memory, a second study within a session does not raise recall.** At lags of minutes
retrievability is near 1 whatever the stability, so recall is set by difficulty, accessibility and the
fast trace, none of which a study changes. Cycle 2 of J2 therefore recalls no more than cycle 1, and
memory for the past test cannot produce underconfidence. Multi-trial learning curves are among the
oldest facts about memory, and they are missing.

## v7p3: each study is a new chance to encode (2026-10-31, after v7p2, before any v7p3 run)

Changes from v7p2:
1. **Re-encoding.** A study, or the answer shown after a failed attempt, draws a fresh encoding ε ~
   N(0, U_SD). The item keeps the better of the two: u ← max(u, ε). This is Estes' all-or-none increment
   expressed in the accessibility state; it gives within-session learning curves.
2. **Two calibration targets, both computed in the code and no longer counted as tests.**
   - U_SD is chosen from {2, 3, 4, 5, 6} so that TC1 lands nearest Estes' RTT values (.71, .09). TC1 is
     reported but not counted.
   - BIAS_MU is chosen from 0 to 2 (step 0.2) so that the mean self-assessed percentile is nearest 66,
     the mean in Kruger & Dunning 1999. J3 then tests the *shape* across quartiles at that mean.
   - The difficulty rule is unchanged, applied within each U_SD.
3. Everything else as in v7p2.

Tested patterns: J1, J2, J3 and J4, same bands. Verdict `V7P3: n OF 4`, seeds 0 and 1.

**v7p3 result, seeds 0 and 1 (recorded before v7p4).** `V7P3: 0 OF 4` on both seeds.
- **Calibration failed for a harness reason.** Re-encoding raises recall, so the difficulty needed for
  .45 recall exceeds the grid's top (5). Every paradigm sat at the edge of the grid, with recall .53–.54.
  The U_SD search then preferred 2 (TC1 .71/.32, .73/.33).
- J1: immediate .39 and .44; delayed .48 and .51.
- J2: cycle 1 −.07 and −.06; cycle 2 −.10 and −.10.
- J3: bottom 45 and 40; top 88 and 86.
- J4: β −.32 and −.26. Error now grows as ability falls.
- Fact patterns: seed 0 passes RM1 and KF1; seed 1 passes TR1 and RM1.

Three versions in, each fixing one diagnosed defect has moved the other statistics around. With seven
free parameters, J1–J4 cannot also serve as tests of this layer.

## v7p4: the judgement layer is fitted, and tested on what it drives (2026-10-31, after v7p3, before any v7p4 run)

- **Structure.** As in v7p3: persistent accessibility, re-encoding on study, covert attempts outside
  working memory, fluency with ENC of the encoding, memory for past test, a general bias. The difficulty
  grid widens to −1 to 10.
- **Fitting.** Seven parameters are fitted on seed 0 by a random search of 300 draws:
  U_SD [1.5, 6], K_O [0.5, 3], ENC [0, 0.6], ANCHOR [0.2, 0.8], BIAS_MU [0, 1.5], BIAS_SD [0.2, 1.2],
  J_SD [0.3, 1.2]. φ stays as registered.
  - The loss is the sum of squared differences from these targets, each divided by its tolerance:
    | Statistic | Target | Tolerance |
    |---|---|---|
    | TC1: P(correct on 2 \| correct on 1); P(correct on 2 \| wrong on 1) | .71; .09 | .05 |
    | J1: immediate gamma; delayed gamma | .38; .85 | .08 |
    | J2: cycle 1; cycle 2 | +.08; −.10 | .04 |
    | J3: bottom quartile; top quartile; mean | 61; 73; 66 | 4 |
    | J4: β | 0 | .08 |
  - These are fits. From here they are reported as fit quality, not as reproduced patterns.
- **Out-of-sample check.** The fitted values are re-run on seeds 1 and 2. Each statistic is reported
  against its v7p band.
- **The layer's tests** are the v7q patterns: study choice, dropping, strategy choice and learner
  control. They will be registered before v7q runs, and nothing in them is used in this fit.

**v7p4 result (recorded before any further change).** Best fit after 300 draws: loss 47.8.
Fitted values: U_SD 3.25, K_O 0.81, ENC 0.53, ANCHOR 0.37, BIAS_MU 1.37, BIAS_SD 1.19, J_SD 0.44.

The statistics barely move between the fitted seed and the two others:

| Seed | In v7p bands | TC1 | J1 imm / del | J2 c1 / c2 | J3 bottom / top | J4 β |
|---|---|---|---|---|---|---|
| 0 (fitted) | 2 of 5 | .73/.20 | .75/.76 | +.01/−.06 | 57/82 | −.23 |
| 1 | 1 of 5 | .74/.21 | .75/.76 | +.01/−.06 | 55/82 | −.20 |
| 2 | 2 of 5 | .73/.19 | .75/.76 | +.01/−.06 | 59/81 | −.24 |

`world.judged()` gives J4 β .29–.48 on the same seeds.

Across the ten best draws, three limits hold:
- delayed gamma never exceeds .78;
- P(correct on 2 | wrong on 1) never falls below .17;
- J4's β stays between −.16 and −.29.

The first two share one cause. Each recall attempt adds full logistic noise (SD 1.8 logits), so at any
plausible accessibility SD, an item missed now is often recalled minutes later. A delayed judgement
therefore cannot predict the later test better than one test predicts the next. In ACT-R the
retrieval noise s (≈ 0.25–0.4) is small beside the differences in activation between items, and
recall at short lags is close to deterministic. The judgement layer is not the problem; the noise
structure of item recall is.

## v7p5: recall noise is mostly a persistent state (2026-10-31, after v7p4, before any v7p5 run)

An attempt succeeds when L + u + e > 0, where:
- L is the item's state logit (retrievability, fast trace, difficulty);
- u is the persistent accessibility (drifts with U_TAU = 1 day; re-encoded at study as in v7p3);
- e ~ Logistic(0, S_RET) is the fresh noise of this attempt.

U_SD is set to 1.81 √(1 − S_RET²), so that u + e has the SD of a standard logistic (1.81). Marginal
recall at a single test then stays close to v7n's, and S_RET = 1 recovers v7n. The chance used by the
learning rules is the attempt-level chance sigmoid((L + u) / S_RET), as in v7p. Fluency cues read L
plus ENC of the encoded u.

The fit is v7p4's, with S_RET in [0.2, 1.0] taking U_SD's place among the seven parameters: same
ranges otherwise, same 300 draws on seed 0, same loss, then seeds 1 and 2 out of sample. ACT-R's s of
0.25–0.4 is the reference, not a constraint.

**v7p5 result (recorded before v7q is registered).** Best fit after 300 draws: loss 55.6. Fitted values:
S_RET 0.32 (so U_SD 1.71), K_O 1.15, ENC 0.26, ANCHOR 0.70, BIAS_MU 1.23, BIAS_SD 1.10, J_SD 1.00.
Every seed, including both out of sample, has TC1, J1 and J2 inside their v7p bands. J3 and J4 fail on
all three.

| Seed | TC1 | J1 imm / del / recall d | J2 c1 / c2 / gamma gain | J3 bottom / top | J4 β |
|---|---|---|---|---|---|
| 0 (fitted) | .86/.13 | .41/.72/.02 | +.03/−.08/+.20 | 45/85 | −.31 |
| 1 | .85/.12 | .47/.75/.08 | +.06/−.08/+.21 | 48/84 | −.29 |
| 2 | .85/.10 | .43/.74/.00 | +.06/−.07/+.23 | 48/86 | −.35 |

- **Recall noise was the cause.** Once most of it is a persistent state, with fresh noise per attempt at
  ACT-R's scale, delayed judgements resolve better than immediate ones, and memory for the past test
  produces underconfidence on the second cycle.
- **J3 and J4 are judged to be in the wrong harness.** In Kruger & Dunning's tests, low scorers do not
  know which of their answers are wrong. The fact harness has no confidently wrong answers: an item is
  recalled or not, and learners know which. The main model has them (misconceptions, lures). J3 and J4
  are therefore to be re-tested there when `world.py` reopens, with the judgement rule moved into it.
  They are reported here as failing.
- **Fact patterns.** RM1 passes on all three seeds, KF1 on the fitted seed only, and TR1 and SP2 on none.

## v7q: study choice that reads the judgements (2026-10-31, before any v7q run)

Built on v7p5's fitted judgement layer, unchanged (review K8, proposed mechanism).

**Design.** One study pass of 20 facts on day 0, with immediate judgements. Four sessions on days 1–4,
30 events each, one minute apart. A cued-recall test on day 11. Learners are branched after day 0, so
each arm has the same learners in the same memory state.
- **Program control.** The items in fixed order, each event a retrieval attempt with the answer shown.
- **Learner control.** Five rules decide what happens:
  - *Policy.* Drawn once per learner: in order 0.72 (K8's due-soonest and planned shares), lowest
    judgement first 0.23, at random 0.05. A worst-first learner does not take the same item twice in
    a row.
  - *Dropping.* Items with judgement > J_KNOWN = 0.8 are dropped; at each session start a dropped item
    comes back with chance 0.4. If every item is dropped, the session ends early.
  - *Strategy per event.* Reread or self-test, with
    P(test) = sigmoid(B0 + B_S (str_test − str_reread) + B_U · 4j(1 − j) + B_B · belief).
    B0 = −2.0, B_S = 8, B_U = 0.5, B_B = 2.0. 5% of learners believe that testing teaches.
  - *Strategy strengths.* They start at 0 and move towards the change in judgement the learner
    experiences (ETA_S = 0.2): Siegler's choice rule with a felt reward.
  - *Judgements during practice.*
    - A reread leaves the item in working memory, so the judgement is fluency only.
    - A self-test gives the outcome, with the answer shown after it. The judgement is then mixed with
      that outcome, as memory for a past test.
    - Between sessions judgements are not refreshed: learners do not re-check what they have forgotten.
- Difficulty uses the usual rule: recall a day after one study nearest .45.
- None of these settings is fitted.

| # | Pattern | Statistic | Band | Source |
|---|---|---|---|---|
| C5 | Dropping items judged known costs a little | Day-11 recall, learner control with dropping − the same without dropping (J_KNOWN = ∞) | −.15 to −.01 | Kornell & Bjork 2008; Karpicke 2009 |
| R1 | Self-testing stays rare though it works better | Share of self-chosen events that are tests, all sessions; that share in session 4 − session 1; condition: day-11 recall, forced all-test − forced all-reread (same learners) | .08–.25; ≤ +.05; condition > 0 | Karpicke et al. 2009 (11%; 18% forced choice); Kornell 2009 |
| R4 | Self-testers achieve more | r across learners, share of tests with day-11 recall, learner control | .10 to .45 | Hartwig & Dunlosky 2012 (gamma .28) |
| S2 | Better monitors retain more | r across learners, overconfidence at the end of session 4 (mean judgement − mean true chance of recall) with day-11 recall | ≤ −.10 | Dunlosky & Rawson 2012 |
| T1 | Learner control is about as good as program control | Day-11 recall, learner − program, d | −.15 to .20 | Karich et al. 2014 (g .05) |
| T2 | The learners who gain from control are the able ones | r across learners, ability with the paired gain (learner − program) | > .05 | Niemiec et al. 1996; Scheiter & Gerjets 2007 (direction) |

If R1's condition fails (testing does no better than rereading here), R1 is reported as untestable,
not as passing. Verdict `V7Q: n OF 6`, seeds 0–2.

**v7q result (recorded before the T1 correction).** `V7Q: 4 OF 6` on seeds 0 and 1, `3 OF 6` on seed 2.

| Seed | C5 drop − keep | R1 share / change / condition | R4 r | S2 r | T1 d | T2 r | Budget used |
|---|---|---|---|---|---|---|---|
| 0 | −.13 | .10 / −.00 / +.14 | .28 | −.50 | −1.97 | −.57 | 50% |
| 1 | −.15 | .10 / −.01 / +.16 | .24 | −.50 | −2.24 | −.39 | 50% |
| 2 | −.153 | .10 / −.01 / +.16 | .27 | −.55 | −2.24 | −.39 | 47% |

- **Self-testing (R1).** It stays at about 10% of self-chosen events, flat across sessions, though
  testing every time beats rereading every time by .14–.16 in day-11 recall. Rereading always feels
  productive, so the strengths never favour testing.
- **Self-testers do better (R4)** and **overconfident learners retain less (S2)**. Both come out of the
  judgement layer with nothing fitted to them.
- **Dropping (C5)** costs 13–15 points: the right sign, at the edge of "slightly worse".
- **Learner control is far worse than program control** (recall .18–.23 against .56–.64). The most able
  learners lose most: their judgements cross J_KNOWN soonest, so they drop items and end sessions early.
  Learners use only half the budget.
- **T1 is mis-specified against its source.** The program arm was retrieval practice with the answer on
  every item. The programs in Karich et al.'s meta-analysis and Niemiec et al.'s review were mostly
  fixed-sequence instruction. Compared with that, learner control is about equal; compared with an
  algorithmic retrieval schedule, it does far worse. The result stands as a finding about the second
  comparison. T1 and T2 against their sources are reported as target in doubt.

## Correction to T1 and T2: a fixed-sequence program (2026-10-31, after v7q, before the corrected run)

The program arm becomes the source's: every item presented in fixed order (a reread on every event, no
stopping), for the same budget. T1 and T2 keep their statistics and bands against this arm. The
retrieval-practice arm stays in the output as `T1_retrieval`. Verdict `V7Q2: n OF 6`, seeds 0–2.

**v7q2 result.** `V7Q2: 4 OF 6` on seeds 0 and 1, `3 OF 6` on seed 2. T1 and T2 still fail.

| Seed | Learner | Presentation program | T1 d | T2 r | Retrieval program | T1_retrieval |
|---|---|---|---|---|---|---|
| 0 | .18 | .30 | −.73 | −.24 | .56 | −1.97 |
| 1 | .22 | .35 | −.77 | −.17 | .63 | −2.24 |
| 2 | .23 | .36 | −.77 | −.18 | .64 | −2.24 |

Diagnosis.
- The program uses its whole budget; learners stop when everything is judged known, and use about half
  of theirs.
- Able learners judge items known soonest, because right after study they do know more. Nothing makes
  them anticipate forgetting or regulate better than others.
- In the model, self-regulatory skill (policy, belief in testing, the criterion for "known") is
  independent of ability. In the data the two are related: Dent & Koenka's metacognitive r ≈ .20, and
  K8 §5.3 on who gains from control. The missing link is a candidate for v7q3, to be registered before
  it is built.

## v7q3: self-regulatory skill related to ability (2026-10-31, after v7q2, before any v7q3 run)

Each learner has a self-regulatory skill r_i = 0.25 z_i + √(1 − 0.25²) ε, where z_i is ability and ε ~ N(0, 1).
The 0.25 sits between Dent & Koenka's metacognitive .20 and behavioural .39. Skill moves three choices:
- P(lowest-judgement-first policy) = sigmoid(logit(.23) + 0.8 r). The rest is split between in order and
  at random in the ratio .72 : .05.
- P(belief that testing teaches) = sigmoid(logit(.05) + 1.0 r).
- The criterion for "known": J_KNOWN_i = clip(0.8 + 0.08 r, 0.6, 0.97).

The coefficients are set by hand, not fitted. Everything else is as in v7q2, with the same patterns,
bands and arms. Verdict `V7Q3: n OF 6`, seeds 0–2.

**v7q3 result.** `V7Q3: 4 OF 6` on all three seeds. T1 and T2 fail as before.
- T1 d: −.68, −.70, −.74. T2 r: −.17, −.15, −.14.
- C5: −.13, −.14, −.15. R1 share: .11 on every seed. R4 r: .29, .30, .26. S2 r: −.50, −.50, −.54.
- Worst-first learners now recall a little more than in-order learners (.23–.25 against .18–.23).
- Learners still use about half their budget.

The skill link is too weak to reverse who gains from control. Two open questions remain. (1) Do real
learners under control end sessions when everything feels known, and in what share? (2) Do able
learners anticipate forgetting? The model has nothing for the second: every learner judges as if the
test were now (Koriat's stability bias). Learner control is parked here until a review answers these;
the patterns that pass are kept.

## v7q4: dropping after a recall, and uptake of optional practice (2026-10-31, after review K10, before any v7q4 run)

Review K10 (`a literature note`) changes
two rules and keeps one:
- **Dropping follows a recall.** 63–68% of drops come after one correct in-session recall, 8–13% after
  none (Kornell & Bjork 2008; Karpicke 2009). An item is dropped after its first successful self-test in
  a session, in place of v7q's threshold on the judgement. v7q3's link from skill to the criterion is
  removed; skill still moves policy and belief.
- **Uptake.** Under opt-in learner control, learners take 35–48% of the practice offered (41% of
  examples in Tennyson 1980); with an opt-out default, 68%. Able learners take 1.2–2.3× more. Each
  offered event is taken with chance sigmoid(logit(base) + 0.5 z), with base .41 (opt-in) or .68
  (opt-out). Both are run as designs beside v7q's fixed block.
- **Kept: no anticipated forgetting.** Judgements stay flat while recall falls (52% → 54% against
  53% → 18%). K10 found no moderator by ability or experience. The model's judgements are not refreshed
  between sessions, which is this bias at its full size; K10's weight of about 0.1 is not added.

Patterns:
- C5, R1, R4 and S2 as in v7q.
- **T1 is registered against the opt-in design**, the design of the computer-based instruction studies
  in Karich et al. Its band stays −.15 to .20. The fixed-block and opt-out designs are reported.
- **T2 stays target in doubt** and is reported.
- New: **ST1**, the share of learner-sessions in the fixed block in which every item is dropped before
  the block ends. Band .33–.43 (Kornell & Bjork 2008, via K10).

Verdict `V7Q4: n OF 6` (C5, R1, R4, S2, T1, ST1), seeds 0–2.

**v7q4 result.** `V7Q4: 2 OF 6` on seed 0 (C5, S2, T1 and ST1 fail) and `3 OF 6` on seeds 1 and 2
(C5, T1 and ST1 fail).

| Seed | C5 | R1 share | R4 | S2 | T1 opt-in | T1 fixed block | T1 opt-out | T2 opt-in | ST1 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | −.006 | .10 | .24 | −.098 | −.73 | +.09 | −.34 | +.08 | .02 |
| 1 | −.003 | .11 | .27 | −.11 | −.68 | +.14 | −.32 | +.16 | .03 |
| 2 | −.004 | .11 | .27 | −.15 | −.69 | +.12 | −.31 | +.14 | .03 |

- With dropping tied to a recall, learners use their whole fixed block. Learner control then matches
  the fixed-sequence program (d +.09 to +.14, inside T1's band), and able learners gain from control.
- Under opt-in, learners take 41% of the practice and fall behind by d ≈ .7. In this harness the
  outcome is memory for the practised facts, so less practice must cost.
- C5 is now smaller than K10's −.02 to −.04.
- **ST1 is mis-specified against its source.** Kornell & Bjork's learners studied flashcards, where every
  trial is an attempt to recall before the answer is shown. In v7q4 the drop rule needs a self-test,
  and self-tests are 10% of events, so few items are ever dropped.

## Correction to ST1: the flashcard design (2026-10-31, after v7q4, before the corrected run)

ST1 is computed in the source's design: learner control with every event a self-test (v7q's forced-test
arm) and the fixed block. Same statistic and band. Verdict `V7Q5: n OF 6`, seeds 0–2; nothing else
changes.

**v7q5 result.** `V7Q5: 2 OF 6` on seed 0 and `3 OF 6` on seeds 1 and 2. Every statistic except ST1 is
v7q4's. In the flashcard design ST1 is .79, .82 and .83, against a band of .33–.43.
- **Exploratory, after the run (seed 0), not counted.** By session, the share that ends early is .21,
  .95, 1.00 and 1.00. Kornell & Bjork ran one session, and the model's first session is a little below
  their range. The overshoot comes from later sessions: dropped items stay dropped across days, since
  only 40% come back. That 40% is a within-session revisit rate (K8 3.10) applied between days.
- **What carries forward from the study-choice versions:**
  - self-testing stays rare and flat (R1);
  - self-testers achieve more (R4);
  - overconfidence costs retention (S2, two of three seeds);
  - with recall-based dropping in a fixed block, learner control matches a fixed-sequence program, and
    able learners gain from control.
- **What does not hold:**
  - under opt-in uptake, learner control loses (T1);
  - dropping costs less than observed (C5);
  - between-day return to dropped items is unspecified.

## v7s: item memory as a multiscale cascade (2026-10-31, after review K11, before any v7s run)

Review K11 (`a literature note`) traces SP2's flat profile to
two parts of the v7n rule:
- RET0 rewards every easy success, so massed retrievals build days of stability;
- halving on failure makes late reviews lower stability.

v7s replaces the single stability, in a new module `cascade.py`, with MCM's cascade (Mozer et al. 2009)
as K11 specifies it:
- **Stores and decay.** K stores x_k decay with time constants τ_k = τ_1 ν^(k−1). Their weights are
  γ_k ∝ ξ^(k−1), summing to 1.
- **Strength.** σ = Σ γ_k x_k. The recall logit is logit(clip(σ, .02, .95)) plus the fast trace minus
  difficulty.
- **Update at each event.** x_k += ϵ · max(0, 1 − c_k), where c_k is the weighted mean of stores 1..k.
  The gain ϵ depends on the event:
  - a successful recall: ϵ_R;
  - a study, or a multiple-choice answer reached by recognition or guessing: ϵ_S;
  - a failure followed by the answer: ϵ_F (1 + π ρ);
  - a failure without the answer: 0.
- RET0, the effort term and the halving on failure are dropped. Persistent accessibility (v7p5) is off,
  as in `facts.py`'s default, and is combined later.

**Fitted first, on designs with no spacing gap.** Seven parameters: K ∈ {6, 7, 8}, τ_1 ∈ [0.003, 1] day
(log-uniform), ν [3, 8], ξ [0.8, 1], ϵ_R [1.5, 9], ϵ_S [0.5, 1.5], ϵ_F [0.5, 1.5]. 300 draws on seed 0.
The loss is a sum of squared differences divided by tolerances:

| Target | Values | Tolerance |
|---|---|---|
| TR1, Rowland's g | .03 / .56 / .99 | .15 |
| KF1 | related +.10, unrelated 0 | .05, .03 |
| Recall after criterion training plus a massed session 2, at 1 / 7 / 35 / 70 days (Cepeda's zero-gap surface, (1 + 0.011 t)^−2.1) | .98 / .86 / .51 / .30 | .05 |

Criterion training means a study and three retrievals with the answer, minutes apart. A massed session 2
is two retrievals with the answer at once.

**Then tested on seeds 0–2, with no spacing statistic used in the fit.** Session 2 is two retrievals
with the answer, as in Cepeda; the v7l SP2 had one.

| # | Statistic | Band |
|---|---|---|
| SP2 | RI 70: best gap; best ÷ zero gap | 7–21 days; ≥ 1.5 |
| SP2-RI | RIs 7, 35, 70, 350, gaps 0, 1, 2, 4, 7, 11, 14, 21, 35, 70, 105 days | best gap rises with RI (non-decreasing); best ÷ RI ≥ .2 at RI 7 and ≤ .12 at RI 350; best ÷ zero within ±0.3 of 1.10, 1.59, 2.11, 1.77 at ≥ 3 of 4 RIs |
| SP3 | RI 168: recall at a 168-day gap ÷ at best; best gap; best ÷ zero | .65–.90; 21–42; ≥ 1.8 |
| SP4 | RI 10: best gap; recall at a 14-day gap ÷ at best | 1–3; .80–1.0 |
| SP5 | Five-option recognition on the SP2-RI design | best gap ≤ recall's, and gain (best ÷ zero) < recall's, at every RI |
| SP6 | Three reviews, days 1 to 21: equal (1, 11, 21) − expanding (1, 4, 21), test at day 28, d | \|d\| ≤ .2 |
| SP7 | Three reviews (days 1, 8, 15) ÷ three massed (day 15), test at day 22 | ≥ 2 |
| SP8 | 13 sessions 56 days apart ÷ 26 sessions 14 days apart (two retrievals with the answer each), test 365 days after the last | .80–1.25 |
| SP11 | SP7's arms as d | .5–1.0 |

RM1 is reported. Verdict `V7S: n OF 9`. Components in `world.py` keep their single stability until
this has passed.

**v7s result (recorded before v7s2).** Best fit after 300 draws: loss 84.4.
- Fitted values: K 7, τ_1 0.71, ν 5.5, ξ 0.91, ϵ_R 2.5, ϵ_S 1.38, ϵ_F 1.46.
- **The testing effect is gone.** Rowland's three statistics come out at .05, −.00 and −.02, against .03,
  .56 and .99.
- **Forgetting is too shallow.** Recall at 1, 7, 35 and 70 days is .90, .67, .45 and .39.
- **Tests.** `V7S: 2 OF 9` on all three seeds; only SP5 and SP6 pass.
  - The best gap at RI 70 is the longest one tested.
  - Three spaced reviews do exactly as well as three massed ones (SP7 ratio 1.00).
  - The 56-day schedule beats the 14-day one by 1.5.

Diagnosis. All of the five best fits have ϵ_S > 1. With every store at 0 before the first study, a
study's gain ≥ 1 fills them all at once. Every later event minutes away then meets c_k ≈ 1 and adds
nothing, so retrieval cannot beat restudy at short lags and massed reviews equal spaced ones. In MCM
the gain is a learning rate, and K11's prototypes used ϵ_S below 1 (0.78–0.89). The registered range
[0.5, 1.5] let the fit buy shallow forgetting with saturation. The only one of the ten best draws with
ϵ_S < 1 shows a testing effect (.68, 1.39, .57).

## v7s2: gains below 1 for study and for the answer after a failure (2026-10-31, after v7s, before any v7s2 run)

ϵ_S and ϵ_F are drawn from [0.2, 0.95], and ϵ_R from [1, 9]. Everything else is as registered for v7s:
the same seven parameters and other ranges, 300 draws, loss, tests and bands. Verdict `V7S2: n OF 9`.

**v7s2 result.** Best fit after 300 draws: loss 75.1.
- Fitted values: K 6, τ_1 0.29, ν 4.6, ξ 0.93, ϵ_R 3.4, ϵ_S 0.21, ϵ_F 0.21. Both study gains sit at the
  bottom of their range.
- **Testing effect too large.** Rowland's statistics: .81 at low success, no condition with initial
  success above .75, and 1.41 with feedback.
- **KF1** is .006, no effect.
- **Forgetting:** .87, .74, .48, .36.
- **Tests.** `V7S2: 2 OF 9` on all three seeds.
  - Best gaps at RIs 7, 35, 70 and 350: 2, 21, 70 and 105 days. They rise with the interval but sit at
    the far end at long ones.
  - Best ÷ zero gap: 1.08, 1.42, 1.39, 1.29.
  - Three massed reviews beat three spaced ones (SP7 .90; SP11 d −.34).
  - SP8 1.77. SP5 and SP6 pass.

Conclusion for now. Fitted only to designs without gaps, as K11 advised, the cascade reproduces neither
the testing effect with the forgetting curve, nor the ridgeline. K11's prototype found ridgelines over
a wide region of parameters, but on a harness without the fast trace and with the setting chosen on
SP2 itself. Two differences may matter: the fast trace (MEM_FAST) competes with the fast stores, and
the TR1 harness rewards different ϵ ratios than the forgetting curve does. Neither is tested here. Item
memory keeps v7n's rule, with v7p5's noise, until a version passes.

## Retrospective specification review, and a standing rule (2026-10-31)

An independent reviewer read four past registrations (v7p, v7q, v7q4, v7s) blind. It had no results,
code, later corrections or git history, only the literature strands each cited and the original papers.
The full review is `reviews/2026-10-31-blind-trial-v7p-v7q-v7q4-v7s.md`.

**Hit rate on the errors already known.** The reviewer found three of the four specification errors
found after their runs:
- v7p: judgements on a recall scale scored against multiple-choice accuracy;
- v7q: T1's program arm differs in strategy as well as control;
- v7q4: ST1 is impossible in a design that mostly rereads.

It missed the fourth: in v7s's range, a gain of 1 or more fills every store.

**Results downgraded by the review.** Each item below stays in the record and is reported from here as
stated.
- **S2 is built in.** Overconfidence was measured as judgement − p, so its negative correlation with
  later recall is guaranteed whatever the learners do. It is reported as not a test. A valid S2 needs
  monitoring accuracy that varies independently of recall, as in Dunlosky & Rawson's manipulation.
- **R1's share is built in.** The 10% self-testing share is set by B0. Only its stability over sessions
  is a test. The band also comes from surveys about textbook study, while the simulated choice is the
  flashcard paradigm, where tests are the majority choice (Karpicke 2009; Kornell & Son 2009).
- **R4: target in doubt.** The source is a gamma between a yes/no self-testing endorsement and
  self-reported GPA. The matching lab paradigm gives r = .66, outside the band.
- **J3 and J4: target in doubt.** The model maps a judged raw score onto the true score distribution.
  Kruger & Dunning measured a direct judgement of one's percentile against peers, and Gignac &
  Zajenkowski's construct and scale differ again.
- **T1 against the opt-in design: target in doubt.** Tennyson's opt-in learners scored 53% against 73%
  under program control, so the registered band of about no difference contradicts its own source.
- **SP7, SP8 and SP11: target in doubt.**
  - SP7 and SP11 move Karpicke & Bauernschmidt's within-session, no-feedback lags to days with
    feedback.
  - SP8 ran fixed sessions where Bahrick's ran to criterion.
- **TC1 can pass without the persistent state,** and its bands are open-ended. Its pass is weak evidence
  for that state.

**Standing rule from now.** Before any registered run:
1. An independent reviewer, with no access to results, code or git history, checks the registration
   against its sources.
2. Blocking findings are fixed in the registration before the run, and the review is saved under
   `reviews/`.
3. Major findings are fixed or recorded with a reason.

## The spacing rules on equal seeds (2026-10-31, after the consolidation runs, before any of these runs)

Consolidation's spacing comparison was lopsided:
- "carried" was defined on the base's (v7h) five seeds, while v7f ran on two;
- v7f failed two carried patterns on both its seeds (M3, KP-g);
- v7f passed 14 non-carried patterns on both its seeds.

The draft of this follow-up was reviewed before any run (`reviews/2026-10-31-spacing-comparison.md`).
Its blocking findings are fixed below.

**What is already known.** All five v7h seeds, and v7f and the no-spacing ablation on seeds 0–1.

**Runs.** v7f and no spacing (`space_off`, as a reference), both on seeds 2–4. The code is the
consolidation runs': `world.py` is unchanged since an earlier commit. The only change to `patterns.py` is two
guards, which return NaN where a harness would otherwise crash under an ablation. They change no other
run.

**Pattern list, frozen now.**
- **Each pattern ID counts once,** using the check of the latest version that registers it. The B2 and
  C4 families are settled to their current forms: B2r for B2, and v7h:C4m for C4 and C4t.
- **Excluded from the decision but still reported:**
  - P6 and P9: plumbing checks;
  - P8: the target corrected to MAP Growth;
  - M1 and M2: target in doubt after K6;
  - EE2: everyday-framed items were included;
  - SP1, LD and LE: the patterns.py harnesses measure a different grain from their sources.
- That leaves 58 patterns.

**Decision.**
- For each rule, add up its passes over the 58 patterns × 5 seeds.
- Across the patterns whose pass counts differ between the rules, a two-sided sign test is run.
  - **v7f becomes the base** only if that test favours it at p < .05.
  - If it favours v7h at p < .05, **v7h wins**.
  - Otherwise **v7h is retained by default**, and the record says it did not win.

**Also reported, deciding nothing.**
- Patterns held at 3, 4 and 5 of 5 seeds.
- The spacing subset: P13, IL1 and LB, plus the excluded SP1, LD and LE.
- Counts split by registration time: before v7h, against v7h and after.
- No spacing on five seeds.
- Every pattern whose pass count differs between the rules.

**Known bias.** The base was extended with v7h on, so patterns registered after v7h may favour it.
That is why the counts are split by registration time.

## Diagnosticity of each pattern (2026-10-31, defined before it is computed; descriptive, decides nothing)

Patterns are not equally informative. A pattern that passes whatever mechanism is removed is weak
evidence for any of them.

**Per pattern.** Each ID is counted once, as in the spacing comparison. Across the 19 perturbations of
the consolidation pass (18 removals and the swap to v7f's spacing rule, seeds 0–1 each), a perturbation
is **sensitive** for a pattern if its pass rate moves from the base's (5 seeds) by at least .5.

**Correction for chance.** The chance that two seeds alone move a pattern by .5 is computed from the
binomial at the pattern's base rate, smoothed as (passes + 0.5) / 6. Diagnosticity is (observed −
expected sensitive perturbations) / 19.

**Labels.**
- *Diagnostic*: at least two sensitive perturbations above chance.
- *Insensitive*: passes in the base, with none.
- *Out of reach*: absent in the base, with none.

The table lists, for each pattern, the mechanisms it is sensitive to and in which direction. A later
version may weight comparisons by diagnosticity, but only under its own registration.

## Consolidation result (2026-10-31)

The base ran on seeds 0–4 and 19 perturbations on seeds 0–1. The spacing follow-up added v7f and the
no-spacing ablation on seeds 2–4.
- Two ablations first crashed in a harness: no peer help left the help network empty, and no
  discrimination left the interleaving comparison with no similar topics. Both were re-run after
  guards were added.
- Reports: `out/consolidate/REPORT.md`, `SPACING.md` and `DIAGNOSTICITY.md`.

**Base.** Of 67 distinct pattern IDs:
- carried (passes on all 5 seeds): 19;
- fragile: 12;
- absent: 36.

C4's check still uses the statistic it had before the correction. Under the corrected one (S), C4
passes on all five seeds (bottom .28–.35, top .55–.58, against Eedi's .21–.36 and .50–.59), so it is
read as carried.

**What each mechanism supports** (a carried pattern lost on both seeds when the mechanism is removed):
- attribution: AT3, AT4, PS4, P13;
- spacing: P13;
- mutualism coupling: P13;
- discrimination: IL3;
- transfer span: TG;
- the swap to v7f's spacing rule: M3, KP-g.

**Pruning.** Three mechanisms lose nothing on either seed: peer help, persistent state and engagement
episodes, and task-class knowledge. None is pruned, since each was added for registered patterns:
- peer help for M4 and PH;
- persistent state and engagement episodes for P7b and P8;
- task-class knowledge for P5.

Two of them are flagged:
- **Task-class knowledge opposes the pattern it was built for.** P5 fails on all five base seeds and
  passes on both seeds without the mechanism.
- **Engagement episodes protect patterns the base fails**, P7b and P8, and P8 is target in doubt.

**Spacing (registered decision): v7h retained by default.**
- Over 58 patterns × 5 seeds, passes are v7h 116, v7f 127, no spacing 113.
- v7f is ahead on 11 of the 15 patterns that differ and v7h on 4. Sign test p = .118.
- v7f gains KP-c (0 → 5), D1 (0 → 3) and H1 (2 → 5). It loses M3 (5 → 0) and KP-g (5 → 2).
- **v7h adds almost nothing over no spacing except P13** (5 against 0).

**Diagnosticity**, on the 58 counted patterns:
- diagnostic: 3 (P13, NW-h, TF);
- weak: 28;
- insensitive: 8 (B2r, EE3, LA, LF, N1, P3, S1, P6), each passing whatever is removed;
- out of reach: 19, which no single removal moves:
  - five of the original ten (P2, P4, P7, P10, P12);
  - KP-a, KP-b, RF1, PS1, PS2, LB, LC, M4, NW-a, G1, T1, Z1, Z3, and C4m under its old statistic.

These name what the theory lacks rather than what it has. Sensitivity is not specificity: P13 fails
when any of nine mechanisms is removed, which partly says it sits near the edge of its band.

## v7t draft withdrawn after review (2026-10-31, no runs)

The draft (`reviews/2026-10-31-v7t-draft-registration.md`) proposed a domain-specific aptitude to lower
P2's maths–verbal achievement correlation (.83; Möller et al. 2009 give .67). It expected self-concepts
to come into band as a result.

The independent review (`reviews/2026-10-31-v7t-draft.md`) showed the premise runs the wrong way. At the
fixed point of the model's self-concept rule (RHO_SELF .10, KAPPA_SELF .15, KAPPA_NEAR .05), lowering
the achievement correlation makes the self-concepts *more* negatively correlated. Checked numerically
before withdrawing:

| Achievement r | Self-concept r |
|---|---|
| .83 | +.11 |
| .75 | −.09 |
| .67 | −.23 |
| .55 | −.38 |

The gap is in self-concept formation, not aptitude:
- In the model, self-concept is set entirely by comparisons with classmates.
- In Möller et al.'s paths, achievement explains only about a quarter of maths self-concept: .61 from
  the same domain and −.21 from the other (.49 and −.27 for verbal).
- Those paths at an achievement r of .67 imply a self-concept correlation of about −.03 from
  achievement alone. The observed +.10 therefore needs a residual shared across domains, a general
  self-view.

A replacement registration will change self-concept formation, add the aptitude with the review's
fixes, and go through review before any run:
- its own random stream;
- variance and mean of the ceilings preserved;
- broad quantitative and verbal factors;
- the age and measure caveats.

## v7t2 draft withdrawn after review; P2 becomes a calibration target (2026-10-31, no runs)

The replacement draft (`reviews/2026-10-31-v7t2-draft-registration.md`) added a general self-view and
broad aptitudes. Review (`reviews/2026-10-31-v7t2-draft.md`) found three blocking problems.
- **P2-SC follows by algebra.** With s calibrated to the achievement correlation and W to the R², the
  model's fixed point gives r_SC ≈ [r_b + φ(k − 1)] / k. Here k = R²_b / .25, r_b and R²_b come from a
  run with W = 0, and φ is the general self-view's share. At the assumed φ = .5 this predicts +.12 to
  +.33, so the assumed split, not the theory, decides the verdict.
- **The cross paths were swapped.** Möller et al. 2009: verbal achievement → maths self-concept −.27;
  maths achievement → verbal self-concept −.21. The maths R² target is .224, not .25.
- **The self-view widened self-concepts' spread 1.3–1.9×,** feeding value, effort and attributions.
  W also moved the achievement correlation after s was set.

Conclusion. **With two free quantities in self-concept formation and two correlations in P2, P2
cannot test this module. It is reclassified as a calibration target for it.** The module's tests must
be findings the calibration cannot reach:
- dimensional comparison (near domains assimilate, far domains contrast);
- reciprocal effects of self-concept on later achievement over time.

A literature strand (K14) will verify their numbers before a v7t3 is drafted. That draft will also
carry every fix in the two reviews:
- variance kept fixed;
- joint calibration with explicit ranges and a failure rule;
- paired seeds and a panel of side effects;
- measurement error in self-concept;
- s's effect on how strongly b and h predict ceilings.

## v7u draft withdrawn after review (2026-10-31, no runs)

The draft (`reviews/2026-10-31-v7u-draft-registration.md`) computed confidence after answering from
route-specific consistency formulas. Review (`reviews/2026-10-31-v7u-draft.md`) found three blocking
problems:
- **No null baseline.** Today's `judged()` would already pass C2 and part of C3.
- **The route formulas broke their own definition of consistency.** An elimination error's re-run
  chance is (1 − q)(1/3 + 2/3 f), not 1/3 + 2/3 f; at q = f = .6 the draft gave .73 where the true
  value is .29.
- **The answer process was underspecified.**

It also found that confidence had no sampling noise and that C8 cannot test a guessing floor the
answer process lacks. A replacement (v7u2) samples the answer process itself, as Koriat's model
does, and counts only tests a null baseline fails. It goes through review before any run.

## v7u2 draft withdrawn after review; the confidence line moves to exploration (2026-10-31, no runs)

Review (`reviews/2026-10-31-v7u2-draft.md`) found three blocking problems:
- **The restated answer process differs from `answer_kind`.** Slips on trap items go through
  elimination there.
- **The EE3-gap test is fixed by algebra.** With one weight, EE3 is linear in W. A specific "other"
  option has agreement λ ≈ 0, so the gap either fails to fit or overshoots.
- **CW and CONS follow from deterministic fragment firing.**

It also noted that the draft was not Koriat's model: in his model the answer is the sample's majority,
which would change how answers are produced, not only how confidence is measured.

Two drafts of this mechanism have now failed on problems that toy calculations predict in different
ways. The next step is therefore **exploratory and labelled as such**: self-consistency agreement λ is
computed on the real model at the end of the year, on **seed 0 only**. It is reported against the Eedi
and Koriat statistics, and none of those is used as a test afterwards on seed 0. Seeds 1–4 stay clean.
A registration, if one follows, will rest on what the exploration shows and will test on seeds 1–4.

**Exploration result (seed 0 only, not a test; `explore_confidence.py`, `out/explore-confidence-seed0.json`).**
Agreement λ over 7 re-runs of `answer_kind` averages .67 for correct answers, .78 for misconception
answers and .38 for other wrong answers. Results at two weights:

| Statistic | Pure self-consistency (W = 0) | W = .9 | Target |
|---|---|---|---|
| Gamma, consensually correct items | .60 | — | Koriat .47 |
| Gamma, consensually wrong items | −.24 | +.06 | Koriat −.24 |
| Item-level U-shape | minimum at .31 | lost | U-shape |
| Accuracy, lowest-confidence decile | .23 | — | about .25 |
| Correct − popular | −11.6 | 3.5 | Eedi +8.4 |
| Popular − other | 53 | 5.5 | Eedi +4.0 |

No weight satisfies both sets. The cause is visible in λ: a correct answer is reproduced *less* often
than a misconception answer. Every attempt in `answer_kind` adds full fresh logistic noise; only
`idio` persists. That is the defect v7p5 found in item memory.

**Hypothesis for a registration:** make most response noise in the main model a persistent
learner-by-item state, with small fresh noise per attempt, as in v7p5. Correct answers would then be
as consistent as misconception answers, and one self-consistency mechanism could meet both Eedi and
Koriat. Seeds 1–4 remain unused for any of these statistics.

**Further exploration (seed 0 only, not tests; 2026-10-31 night).** Files: `explore_confidence.py`,
`explore_selfconcept.py`, `out/explore-*-seed0.json`.

*Confidence.* Two structural variants were run, with weight W on judged-before confidence.

**Persistent response noise** (`RESP_PERSIST`, S_RESP .3; most of each answer's noise a learner-by-item
state drifting over 3 days):
- **λ order.** λ is now right .88, M .82 and other .45, so correct answers are the most consistent.
- **Eedi.** Correct − popular is positive at every W (1.8–5.4).
- **Koriat.** The consensually-wrong gamma turns positive (+.35).
- **Popular − other** is still about 50 points at W = 0. Choice between the two "other" options is a
  coin flip on each attempt.

**Adding a sticky distractor** (each learner prefers one "other" option per item):
- **λ.** For "other" answers λ rises to .90.
- **Eedi, at W ≈ .9:** correct − popular 5.3 (Eedi 8.4) and popular − other 3.2 (Eedi 4.0).
- **Koriat:** the consensually-wrong gamma stays positive and the U-shape disappears.

**S_RESP .6** sits in between, and its Koriat signs are lost too.

No structure explored meets both sets. Koriat's negative consensually-wrong gamma needs correct
minority answers to be inconsistent. Eedi's ordering needs correct answers to be consistent. By the
design-match rule (PROCESS.md §3), Eedi takes precedence: it is the programme's own data, on
school-age learners and school items. Koriat's sources are adults answering general-knowledge items.
Koriat's patterns are reported from here as target in doubt *for this population*.

*Self-concept (the current model, the null for a self-concept registration; observed at reliability .85,
year 2 unless stated).*

| Pattern | Model | K14 band |
|---|---|---|
| DC1, near cross path | +.48 (year 1 +.37) | −.03 to +.10 |
| DC2, far cross path | −.40 (year 1 −.28) | −.03 to −.15 |
| DC4, near − far self-concept r | .89 | .15–.55 |
| DV1, maths–verbal self-concept r, year 1 | .02 | .15–.35 |
| BF1, context coefficient | −.64 | −.10 to −.35 |
| BF2, ratio | −.91 | −.25 to −.70 |
| RE1, achievement → later self-concept | .03 | .08–.20 |
| RE2, self-concept → later achievement | .18 | .03–.13 |
| RE4, stability coefficient | .77 | .35–.65 |
| RE4, r | .87 | .55–.80 |

Every row fails, so each is informative for a self-concept registration.

**Confidence line parked (2026-10-31 night).** Eedi's M3 is a within-question estimate
(the difficulty-sources study):
- the modal distractor is chosen on half the learners and measured on the other half;
- per-question differences are weighted by errors;
- the result is +4.0 [3.3, 4.7].

The figures +4.2 / −4.2 / −9.7 are pooled means, a different estimator with no interval. The model's
`ee_check` uses pooled means, so EE3 as computed does not match its source.

A confidence registration needs two things first:
1. Eedi's estimator ported into the model's harness.
2. More than one test the fit does not consume. With only M3 from Eedi, fitting W uses it up, and
   C6 (Metcalfe & Finn) would be the only test.

Until a second independent test is found, the line is parked. The `RESP_PERSIST` switch stays off.

## v7w draft withdrawn after review (2026-10-31 night, no runs)

Review (`reviews/2026-10-31-v7w-draft.md`; calculations in `reviews/2026-10-31-v7w-calc/`) confirmed
the fixed-point algebra. It found three blocking problems:
- **Calibration predicted to fail.**
  - a and c set weights inside the update, while K14's DC3 is a regression ratio on four noisy,
    correlated test scores. In the null, the near ratio is .25 in the update and .55 in the
    regression; carried over, v7w's near ratio is predicted at about +.39 (band −.05 to .15).
  - A residual stable over the whole run cannot give RE4 ≈ .5 together with R² ≈ .22.
- **DC5 is positive by construction,** and the null would pass it too.
- **Adoption decided before the run.** RE2 and RE3 test routes v7w does not touch, DC4 is predicted
  below its band, and DV2 sits on its band's edge.

**Next: feasibility exploration on seed 0**, a small grid over the module's structure with every K14
statistic computed in its own metric. Two structural options the review points to are included:
- a residual that drifts over weeks (`SC_RESID_TAU`);
- a near weight allowed to be negative.

The grid's statistics become fit targets on seed 0. Tests for a later registration must be predictions
the grid does not compute. The candidates:
- RE5: the cross-lagged paths recover the causal path when the self-concept → learning route is cut;
- year-2 rows, if only year 1 is explored;
- side effects on P-patterns.

**Self-concept feasibility, round 1 (seed 0, 12 settings; `out/explore-selfconcept-sc-g*-seed0.json`).**
Year 1, observed at reliability .85.

What the settings fix:
- **Frame of reference.** At λ .45–.6 on the class, BF1 is −.22 to −.31 and BF2 −.31 to −.44, both in
  band.
- **Near path.** DC1 is in band (+.02 to +.10).
- **Stability.** A residual drifting over 8 weeks gives RE4's r about .66, in band. Its coefficient is
  .16–.40, too low, so the drift is too fast. A stable residual gives .93–.97, too high.

What fails, and why:
- **The far path is now too weak:** DC2 −.01 to −.05.
- **R² for maths is .30–.59 and DV1 .41–.55,** too high: the residual is too small, or the general share
  too large.
- **RE1 is .25–.39 with drift,** too high.
- **DC4 (near − far self-concept r) is .01–.05 in every setting** (band .15–.55). The residual is general
  or domain-specific, with nothing at the level of broad groups (maths/science, verbal/history). In
  Shavelson's hierarchy those broad self-concepts carry the near-pair correlation (Marsh et al. 2015:
  maths–physics .45, against about 0 for maths–verbal).
- **RE2 (self-concept → later achievement) is .17–.25 in every setting** (band .03–.13). It is set by
  value → effort and learning rate, which this module does not touch. It is kept out of later
  explorations as a test, and is a candidate for its own registration.

Round 2 adds a broad-group share of the residual (`SC_PSI`), a stronger far contrast (a = 1.0), a
larger residual and slower drift.

**Self-concept feasibility, rounds 2–3 (seed 0, 12 settings).**
- **Round 2: a broad-group residual (ψ) brings DC4 into band** (.31–.47). With it, four settings put 6
  of 8 year-1 rows in band. The far path was slightly too strong (−.19) and DV1 too low (.04–.08).
- **Round 3: setting k04 puts all 8 year-1 DC/DV/BF rows in band, with RE1 and RE4 in band.** The
  setting is λ .5, a .8, c 0, φ .35, ψ .30, σ 2, τ 24 weeks.
- **The best fit has no near-domain assimilation weight.** The near-pair link comes from the
  broad-group self-view, as in Shavelson's hierarchy.
- **Year-2 rows, DV2, DV3, RE2 and RE3 were not read for any chosen setting.** They are held out for the
  registration (v7w2, in review).

## v7w2 draft withdrawn after review; the leak and scale fixed (2026-10-31 night, no runs)

Review (`reviews/2026-10-31-v7w2-draft.md`) found two blocking problems:
- **The decision was settled in advance.** On seed 0 the year-2 rows were already 5 of 6 in band, year 1
  predicts year 2 at r .95–.998, and DV2 has no age mechanism.
- **The scale confound was back.** The SD of beta rose from 1.25 to 2.23, and value's share of the
  learning rate from .23 to .38.

It also found a leak (M1): the mixed standing overwrote the class-relative z, which goals, belonging
and identity read later in the same function.

Fixes, in `world.py`:
- **Separate standing variable.** Self-concept standing is held in `zs`; the rest of the update keeps z.
- **Whole-update scaling.** With the switch on, SC_SCALE multiplies the whole self-concept update, so
  its fixed point scales and its standardised statistics keep their values.

Seed 0 was re-explored with the fixes (`sc-k04fix`, `sc-k04s`, `sc-m01`–`m03`):
- **Spread restored.** At SC_SCALE .56 the SD of beta is 1.22–1.24 (null 1.25) and value's SD .97 (null
  1.01).
- **All 8 rows back in band** with a near weight of −.05 to −.10.

The replacement (v7w3) is registered as a calibration step decided by replication and no-harm. It is in
review.

## v7w3: self-concept module, calibration step (2026-10-31 night, after review, before any v7w3 run)

The draft is `reviews/2026-10-31-v7w3-draft-registration.md`; the review is
`reviews/2026-10-31-v7w3-review.md`. Every review finding is resolved below.
- **B1, panel undefined:** the panel is now defined.
- **M1:** every row must replicate.
- **M2:** predictions now carry intervals, and RE3 is corrected.
- **M3:** the scale claim is corrected.
- **M4:** a continuous shift is reported.
- **M5:** the setting is given as an OVERRIDE string, with a failure rule.
- **M6:** the null runs on seeds 1–4 are disclosed.

**Setting (m01).** OVERRIDE string:
`SC_V7W=1,SC_LAMBDA=0.5,SC_A=0.8,SC_C=-0.05,SC_PHI=0.35,SC_PSI=0.3,SC_SIGMA=2.0,SC_RESID_TAU=24.0,SC_SCALE=0.56`.
RHO_SELF stays .10. That makes nine fitted quantities against the twelve seed-0 statistics they were
chosen on: 8 year-1 rows, RE1, the RE4 coefficient, RE4 r and R².

**The scale fix, stated correctly.** SC_SCALE multiplies the comparison update. Attribution's update of
beta is not scaled, so standardised statistics move a little with it: k04fix to k04s moved DC3's near
ratio from .15 to .21. The setting was re-selected at the scale actually used (m01).

**Replication (seeds 1–4, `explore_selfconcept.py` with the OVERRIDE above).** Each statistic's mean over
the four seeds must lie in its band, *every one* of:
- the 8 year-1 rows (DC1; DC2; DC3 near; DC3 far; DC4; DV1; BF1; BF2), observed, with K14's bands;
- RE1 (.08–.20) and the RE4 coefficient (.35–.65), latent;
- RE4 r (.55–.80), latent. On seed 0 it is .56, at the edge, and that is disclosed.

**No-harm (seeds 0–4, `patterns.py` with the OVERRIDE, paired with the base).**
- **Harm.** A carried pattern is harmed if it passes on ≤ 2 of 5 seeds. The 19 IDs: AT3, AT4, B2r, EE1,
  EE3, IL3, KP-g, LA, LF, M3, N1, N2, P13, P3, P6, PS4, S1, TG, TK.
- **Continuous shift**, reported for each: the mean change in its statistic over the five paired
  seeds, divided by the base's SD over seeds.
- `adolescence.py` is outside this rule. Adoption into it needs its own run.

**Side-effect panel (decides adoption), with the source of each value:**
- **Value SD:** the mean of `w.value[:, TAUGHT]`'s SD across domains, from `explore_selfconcept.py`'s
  `spread`, seeds 1–4, with the null on seeds 1–4. It must be within ±15% of the null at both year 1
  and year 2. Seed 0 gives −3% and −13%, close to the edge; disclosed.
- **P2's achievement r:** from `patterns.py`, seeds 0–4. It must be within ±.05 of the base's mean.
- **Reported against the base, deciding nothing:**
  - value mean;
  - AT3's quit and β statistics;
  - AT4;
  - PS4;
  - P1–P13 statistics.

**Adoption.** Replication holds, nothing is harmed, and both panel tolerances hold.
**Failure rule:** otherwise v7w3 is reported as a calibration that does not replicate (or that harms),
and it is not adopted.

**Predictions (reported, decide nothing; seeds 1–4 means, seed-0 m01 values in brackets):**
| Row | Prediction |
|---|---|
| Year-2 DC1 (+.10) | +.02 to +.14 |
| Year-2 DC2 (−.16) | −.22 to −.10 |
| Year-2 DC4 (.27) | .17 to .37 |
| Year-2 BF1 (−.22) | −.32 to −.12 |
| Year-2 BF2 (−.45) | −.60 to −.30 |
| Year-2 DV1 (.27) | .17 to .37 |
| DV2 | −.08 to .02 |
| RE2, observed (.15) | .10 to .20, so likely outside .03–.13 |
| RE3, observed (−.00) | −.06 to +.05, so likely inside −.10 to +.02, which K14 marks unverified |

**Null on seeds 1–4.** `out/explore-selfconcept-null-seed{1..4}.json` were run before review. They were
not read until this registration was committed, and are reported beside the results.

*v7w3 harness note (before results).* The null runs on seeds 1–4 were made before `explore_selfconcept.py`
recorded value's spread, so they cannot supply the registered panel. They are renamed
`...-null-nospread-...` and re-run with the current harness under the same tag (`null`). The analysis is
`analyse_v7w3.py`, committed before any v7w3 result was read.

**v7w3 result (`out/v7w3-RESULT.md`, `analyse_v7w3.py`): not adopted.**
- **Replication fails on one row of 11.** DC3's near ratio averages .152 over seeds 1–4, against a limit
  of .150. The other ten replicate:

  | Row | Mean | Band |
  |---|---|---|
  | DC1 | +.088 | −.03 to +.10 |
  | DC2 | −.109 | −.15 to −.03 |
  | DC3 far | −.182 | −.25 to −.05 |
  | DC4 | .232 | .15–.55 |
  | DV1 | .323 | .15–.35 |
  | BF1 | −.266 | −.35 to −.10 |
  | BF2 | −.527 | −.70 to −.25 |
  | RE1 | .157 | .08–.20 |
  | RE4 coefficient | .405 | .35–.65 |
  | RE4 r | .569 | .55–.80 |

  On the same seeds the null fails all 11 (DC1 +.37, BF2 −.92, RE4 .79, and so on).
- **The panel is within tolerance:** value SD −3% in year 1 and −11% in year 2; P2's achievement r .863
  against .833.
- **No-harm: P13 is harmed,** passing on 2 of 5 seeds against 5. Summer loss moves from .16–.20 (base) to
  .18–.21 (band .03–.20; real about .1 or less).
  - LA falls to 3 of 5 and N2 to 4 of 5.
  - G3 rises from 0 to 5 and G4 from 0 to 2.
  - Total passes: 113 against 116.
- **Predictions: 9 of 9 inside their registered intervals:**
  - year-2 DC1 .081, DC2 −.157, DC4 .262, BF1 −.214, BF2 −.424 and DV1 .283;
  - DV2 −.040;
  - RE2 .137, which is outside its K14 band (.03–.13) as predicted;
  - RE3 .003.

**Reading.**
- **The self-concept module, as calibrated on seed 0, replicates on four new seeds** to within .002 on
  one row, where the null fails every row. Every registered prediction held. The structure carries over:
  - a mixed class/cohort frame;
  - a weaker far contrast with no near assimilation;
  - a general, broad-group and domain-specific residual drifting over about 24 weeks.
- **It is not adopted, by the registered rules.**
- **The harm falls on P13,** which sits at the top edge of its band in the base. The diagnosticity
  analysis flagged it: it fails when any of nine mechanisms is removed. Its base value (.18) is itself
  about twice the real summer loss.
- **RE2 stays above its band** (.14). Self-concept still drives later achievement too strongly through
  value → effort and learning rate. That is the next problem the module points to.

**Prospective change to the no-harm rule** (PROCESS.md; it applies to versions registered from now, not to
v7w3):
- A carried pattern whose base mean lies within one between-seed SD of a band edge is *edge-sitting*.
- For such patterns, harm is judged by the paired continuous shift toward the edge (more than two
  base SDs), not by pass counts.
- P13 is the first edge-sitting pattern.

**Proposed next steps:**
1. A registered fix for the size of summer loss, so P13 sits inside its band rather than at its edge.
2. The value → learning route (RE2, with K14's RE5 check).
3. v7w3 re-submitted for adoption after (1), under the rules then in force.

**Exploration (seed 0): where RE2 comes from.** With v7w3's setting, cutting value's route into the
learning rate (RATE_V = 0) moves RE2 only from .153 to .125, and RE3 from −.001 to −.051. Most of RE2
therefore runs elsewhere:
- through effort, which reads value;
- or as the cross-lagged-panel artifact K14's RE5 warns of. Self-concept tracks stable traits that also
  drive growth (capacity sets the learning rate), so a two-wave CLPM credits self-concept with growth
  the trait causes.

A registration on RE2 needs the RI-CLPM (more waves), or a cut of the effort route as well, before RE2 can
be read as the value → learning effect. Recorded for that registration; nothing is changed now.

## Correction to P13 after review K15 (2026-10-31 night)

Review K15 (`a literature note`) does not support
P13's band (.03–.20) or the README's "real ≈ .1 or less".
- **That .1 is Cooper et al.'s (1996) figure,** pooled across subjects and grades from raw spring and fall
  test dates, which include weeks of school.
- **P13's estimator** is the same form, straight across the break. The matching real estimates project to
  the last and first days of school. For grades 3–5 maths on NWEA, loss is 28–34% of the school year's
  gain, about .23–.32 SD of the score before the break (Atteberry & McEachin; Workman, von Hippel &
  Merry 2023: about .32 on NWEA and .39 on Renaissance).

**P13's band becomes .05–.35 (centre about .2) from now on.** Earlier verdicts stand as recorded. Under
this band the base (.16–.20) and v7w3 (.18–.21) both pass P13, and P13 is no longer edge-sitting. K15's
companion patterns (spread of individual summer change, the share who gain, relation to prior gain) are
candidates for a later registration on forgetting.

## v7w4: v7w3's setting, one final pooled test (2026-10-31 night, after review, before any v7w4 run)

The draft is `reviews/2026-10-31-v7w4-draft-registration.md`; the review is
`reviews/2026-10-31-v7w4-review.md`. It found re-testing only on fresh seeds after a narrow miss to be
seed-shopping (B1). Fixed as follows.
- **One final pooled test.** Every replication row is judged on its **mean over seeds 1–8**: seeds 1–4,
  already run and disclosed, plus seeds 5–8, new.
  - It is decided once and is final.
  - **If it fails, this setting is closed.** The next attempt on this module must change the model, not
    re-test the setting.
  - The odds, per the review: all 11 rows pass with probability of roughly .37 pooled.
  - The risk is not only DC3 near (.152 on seeds 1–4). Four rows moved toward their upper edges by
    1–1.6 SD from seed 0 to seeds 1–4, including DC1 (.088) and DV1 (.323), which is a seed-0 artefact
    of selection.
- **No-harm on seeds 0–8 (M2).** `patterns.py` runs for base and candidate on seeds 5–8.
  - **Harm rule.** A carried pattern is harmed if it passes on ≤ 4 of 9.
  - **Edge-sitting** (base mean over 0–8 within one between-seed SD of a band edge): harm is a paired
    mean shift toward that edge of more than two base SDs.
  - **Reported:** LA_diff, which moved [sealed] base SDs to [sealed] against an edge at [sealed] on seeds 0–4, and
    AT3_beta (−[sealed] SD).
- **P13 (M3).** The corrected band (.05–.35) is now in `patterns.py`. The correction was **prompted by
  v7w3's failure**. It rests on review K15, and no band consistent with K15 makes v7w3's shift a harm.
  The analysis recomputes P13's pass from its statistic under the corrected band for every run, old and
  new.
- **Panel.** Value SD within ±15% of the null at both waves, over seeds 1–8 (null runs on 5–8 too); P2's
  achievement r within ±.05 of the base over seeds 0–8.
- **Adoption.** All 11 pooled rows in band, nothing harmed, and the panel holds.
- **Analysis.** `analyse_v7w4.py`, committed before any seed 5–8 result. It writes `out/v7w4-RESULT.md`.

**v7w4 result (`out/v7w4-RESULT.md`): not adopted; this setting is closed.**
- **Replication (mean over seeds 1–8):** 10 of 11 rows hold. DC3's near ratio is .154 (limit .150). It sits
  at its upper edge on every seed set, so this is the setting's bias, not chance.
- **No-harm (seeds 0–8):**
  - **LA is harmed:** 4 of 9, against 9 of [sealed] LA_diff (multiple choice against constructed response)
    rises from .831 to .912, +2.8 base SDs, away from the real value.
  - AT3_beta −[sealed] SD; P13 [sealed] SD, in band.
- **Panel:** value SD −3% and −10%; P2's achievement r +.03.
- **Predictions:** 9 of 9 inside their intervals.
- **Other pattern changes:**
  - gains: G3 0 → 9 of 9, G4 0 → 4, P1 5 → 8;
  - losses: H1 6 → 1, RG1 6 → 1, SL1 6 → 2;
  - total passes 211 against 208.
- **Analysis-script labels** said "seeds 0–4/1–4" in three headings copied from v7w3. Corrected after the
  run; the numbers were always over 0–8 and 1–8.

**What the closed setting leaves.**
- **The structure replicates out of sample:**
  - a mixed frame of reference;
  - a weaker far contrast;
  - a hierarchical residual with general, broad-group and domain parts;
  - drift over months.

  Every K14 row but one holds pooled over eight seeds, and every registered prediction held. That is a
  finding about self-concept formation, recorded whether or not the setting is adopted.
- **The next attempt must change the model.** Two leads:
  - DC3's near ratio sits at its edge with zero or slightly negative near weight. The near-pair
    regression is inflated by test intercorrelations of .80–.87, against the sources' .42–.57: P2's
    problem again. Domain-specific aptitude (the withdrawn v7t's idea, done right) may be a prerequisite.
  - **LA is harmed through an unknown route.** It needs diagnosing: self-concept → value → effort on
    constructed-response items.

## What makes achievement correlate across subjects (2026-10-31 night; exploration and existing data, no tests)

**Broad aptitudes do not do it** (`APT_S`, seed 0; `out/explore-selfconcept-apt*-seed0.json`). Moving 30% or
60% of the learner-level ceiling variance into quantitative and verbal aptitudes, with mean and variance
kept, lowers the maths–verbal achievement r only from .83 to .77–.81. Combined with v7w3's self-concept
setting it rises again (.82–.86), and DC3's near ratio worsens.

**The spacing rule does.** P2's achievement r in the consolidation runs, already done:

| Setting | P2 achievement r |
|---|---|
| v7f rule | .697 |
| No spacing | .765 |
| Base (v7h) | .833 |
| No coupling | .834 |
| Every other ablation | .80–.85 |

v7h multiplies a topic's half-life by up to 3 after a successful spaced retrieval, and by SP_FAIL = .85
after a failed one. Success depends on general ability, so able learners' knowledge becomes durable in
every subject and weak learners' decays in every subject: a general factor and a Matthew effect built
into memory.

The shrink on failure also conflicts with K7: a failed attempt followed by the answer acts as a study,
not as forgetting.

**Exploration under way (seed 0):** v7h with SP_FAIL = 1, alone and with v7w3's self-concept setting,
plus the v7f rule on the self-concept harness and a full `patterns.py` run for SP_FAIL = 1. Any
registration that follows tests on seeds that are new for its statistics.

**Exploration result (seed 0): SP_FAIL = 1.**
- **P2's achievement r falls to .706 (year 1) and .742 (year 2),** inside its band (.55–.80), with nothing
  fitted to it. The v7f rule gives .691/.678.
- **My self-concept hypothesis is refuted.** With v7w3's setting and SP_FAIL = 1, DC3's near ratio is .193,
  worse, not better: over-correlated tests were not what pushed that row to its edge.
- **Full `patterns.py`, seed 0, changes against base:**
  - M3 1 → 0: M3_pairs −.372 against a band of −.30 to −.03. Peer revision now lowers errors too much:
    fewer learners have knowledge decayed everywhere, so pairs more often contain someone who knows.
  - P1 1 → 0 and P11 1 → 0;
  - H1, KP-c, NW-i, P9 and RG1 each 0 → 1;
  - P13 .163.

## v7x draft withdrawn after review: a diagnostic, not a test (2026-10-31 night, no runs)

Review (`reviews/2026-10-31-v7x-review.md`) found the outcome already known:
- **P2a.** Seed 0's exploration gave .735–.742, so seeds 1–8 pass with probability of roughly .93–.9998.
- **M3.** Seed 0's −.37 already settles "not adopted".
- **The justification was wrong.**
  - School practice calls `attempt()` with `feedback=False`, so a failed practice item is not followed by
    the answer.
  - K7's rule for failure *without* feedback nets roughly the shrink the model already has (×0.60–0.91
    in its constants).
  - `space()` also shrinks half-lives after guesses, gaming, careless slips and composite items.
  - SP_FAIL = 1 is a knob that moves P2a, not a change K7 supports.

**What stands.** The diagnosis:
- **The mechanism.** Failure without feedback shortens a topic's memory, and success depends on general
  ability, so the shrink compounds into a general factor across subjects: P2's achievement r of .83
  against .67.
- **What decides it.** The claim becomes **whether school practice comes with corrective feedback.**
- **How it could be tested.**
  - In the model, by giving practice platform-like feedback (failed item → answer shown → treated as a
    study, per K7).
  - In real data, from platform logs: cross-subject achievement r and the decay of failed topics, with
    and without immediate feedback.

That is a Phase 2 question, and a registration on it would need counted predictions seed 0 did not look
at: the decay of failed topics, the spread of knowledge across learners, KP-g, which is at risk, and
P2-SC's direction.

Review M2 is recorded for a later correction: M3's band comes from Becker et al. 2017 (adults' numeric
error in 40-person networks), not pupils' share wrong after pair discussion. The model's own M1 source
implies about −33%.

## Phase 2 Q1 answered: Koriat's consensuality holds for Eedi's learners (2026-10-31 night)

the difficulty-sources study was pre-registered and passed its synthetic
floor. On 16 consensually wrong Eedi questions, learners choosing the majority's wrong option are +5.3
[2.3, 7.9] points more confident than learners choosing the correct one. That is CONSENSUALITY, as in
Koriat 2012.

**This reverses the judgement recorded under "Further exploration"** (Koriat's patterns as target in
doubt *for this population*). The population shows them. The conflict between Eedi and Koriat in the
model is the model's fault, and the data locates it. On trap items, real learners' correct minority
answers are produced inconsistently: the correct schema is fragile and the misconception stable. With
persistent response noise, the model made correct answers consistent everywhere.

**Lead for the confidence module (parked line, task 18).** On trap items, the correct route should compete
with the fragment, so that a learner who answers correctly against a strong fragment would not answer
the same way every time. That is K9's CONFLICT term, applied to consistency. The CW gamma and
consensuality then have a mechanism to come from. A registration needs that structure, Eedi's
within-question M3 estimator, and this result as targets, with tests the exploration does not look at.

## Target corrections from the structural checks (2026-10-31; DRAFT for independent review, not applied)

**Prompted by failure.** History matching round 1 (`out/HISTORY.md`, 360 runs over 20 constants) found six
statistics in band in no run. Target and harness checks (`reviews/structural/`) and a source review
(`a literature note`) followed. Earlier verdicts stand as recorded; each
change applies from now on, through `targets.py` (one source of targets for every tool).

1. **History matching had scored the bands as first registered** (`patterns.BANDS`), so it chased C4's
   retracted statistic and patterns already in doubt (P8, M1, M2, M3, and others in `status.py`). From now
   on every tool reads `targets.py`. No band changes here; this is the disclosure.
2. **KP-a: band .20–.45 becomes .00–.20.** The .36 came from the most extreme of five item contrasts in the
   same course (K16 §2: +36, +11, +14, −7, −2; mean about +10), each confounding framing with format,
   stakes and timing. A context-only change gives +3 on average (Stewart, Griffin & Stewart 2007, N = 647).
   Statistic unchanged.
3. **P8a: band .85–.89, and P8a leaves "target in doubt".** MAP Growth Technical Report 2024–25, Table 7.10:
   maths fall–spring alternate-form correlations .85–.89 in grades 3–8 (K16 §3, verified). This replaces the
   meta-analytic .40–.70 (correction to P8, 2026-10-30, which was recorded but never applied to any tool).
   P8b stays in doubt: its source used normalised gain, the harness raw gain (`reviews/structural/P8_pre_post.md`).
4. **M4: help ties become nominations.** The source (van Rijsewijk et al. 2016; K16 §1) asked "who helps
   you with problems", with unlimited nominations within the class: mean 2.47 named (SD 2.73), 18.5–21.9%
   named none; reciprocity is the share of nominations returned, per class, averaged: 43.5–49.1%. The
   harness counted any single help event over a year as a tie (`reviews/structural/M4_reciprocity.md`).
   - **New harness.** An asker nominates helper j when j gave at least a share q of the asker's help
     events in year 2. q is calibrated once, on seed 0 at base constants, so that the mean number named is
     2.47; it is calibrated on the count of nominations, never on reciprocity. Reciprocity is computed
     over nominations, per class, then averaged.
   - **M4 reciprocity band .30–.60 is kept** (the source's 43.5–49.1% sits inside it).
   - **M4 downhill (≥ .60) goes to "target in doubt":** none of the source papers reports the share.
5. **T1: the pass share is scored on correct answers per second** in the same windows, as Donner & Hardy
   scored speed-inclusive game sessions (`reviews/structural/T1_pass_share.md`). The dip half is unchanged
   and still fails. Because response-time constants make a newly discovered route faster, T1's pass share is
   reported as a check, not as an emergent result.
[sealed] **NWa_r: no target change.** Its driver, `open_tasks.GEN_B`, was outside the history-matching box and
   could not be overridden; it can now (`open_tasks.GEN_B=…`) and joins the next round.

**Not changed here:** M1 stays in doubt until the listener-relative re-specification (K6) is registered.
LB, G1 and G4 have design questions raised by the panel (`reviews/panel/`); they are not corrected here.

### Review outcome and what was applied (2026-10-31)

Independent review: `reviews/2026-10-31-target-corrections-review.md`. Overall BLOCK until item 2 was reworked;
the rest accepted with changes. Applied in `targets.py` and the verdicts (`patterns.inside` now reads
`targets.current()`; checks.py enforces it):
1. **Accepted with changes.** Verdicts, status, history and sensitivity all read `targets.py`. Disclosed:
   history round 2 sampled a region computed against the stale bands; its runs stand as data.
2. **Withdrawn.** A band of .00–.20 would turn 0 of 360 runs in band into about 360, and a model with no
   framing effect would pass. KP-a's statistic `KPa_diff` goes to "target in doubt" (per statistic);
   `KPa_intuitive` stays live. A level-matched KP-a statistic is still to be registered.
[sealed] **Accepted with changes.** P8a's band is [sealed]–[sealed]. P8b (`P8_pre_gain`) is restored as a live target, as
   registered on 2026-10-30; doubt is now per statistic, not per pattern. Disclosed: P8a sits at or above the
   band's upper edge (.881–.896 at base) and the simulated test has no test-day error.
4. **Accepted with changes, not yet applied.** Before the nomination harness replaces M4's statistic, its
   null must be run in the model on seed 0 (help to random friends, HELP_SEL = 0, and count-matched random
   nominations). If reciprocity under the null lands within two between-seed SDs of base, M4 reciprocity
   becomes a check, not a test. Density is declared implied by the calibration; q is frozen; outdegree SD and
   the share naming no one are reported against the source (2.73; about 20%); the friends-only candidate
   set is listed as a bias; tests on seeds 1–4 only. `M4_downhill` is in doubt (no source figure).
[sealed] **Accepted with changes.** `T1_pass_share` is built in (the new route takes 3 s against at least 10), so it
   leaves the live targets like P6 and P9; T1 counts on its dip half alone. Restating the dip on the
   correct-per-second score, and the T1 ID collision with v7q's T1, are still to do.
6. **Accepted.** GEN_B is overridable and joins the next history round.

## Bug fix: the guessing floor on constructed response (2026-10-31, found by the five-lens panel)

A disengaged guess (`tau < -1.8`) scored 0.25 on every item, in tests (`test_score`) and in practice
(`attempt`), while the confusion branch beside it scores 0.25 on multiple choice and 0 on constructed
response. The floor belongs to multiple choice only. Fixed behind `FIX_GUESS_FLOOR` (off by default until a
re-baseline). It is adopted on code grounds, not on results; its effects at N = 500, seed 0 (panel,
`reviews/panel/computational.md`) are disclosed: LB_ratio 1.76 → 1.87, P2_achievement .830 → .788 (into its
band), TF_ratio [sealed] → [sealed], TG_ratio [sealed] → [sealed], G1 and G4 slightly worse; it does not resolve the
attainment clash. The re-baseline turns it on, makes a new reference run, and re-runs the wind-tunnel base
on seeds 0–4 and the full base on seeds 0–8 before any further test.

### Re-baseline with the fix (2026-10-31)

FIX_GUESS_FLOOR = 1 is the default from now on. Base seeds 0–8 (N = 1,500) and wind-tunnel base seeds 0–4 were
re-run; the pre-fix runs are kept as `base-prefix` and `wt500-base-prefix`, and the new reference
(`out/reference-n500-seed0.json`) is the new wind-tunnel seed 0. Committed code with the fix forced on, the
current code and the reference agree exactly. Means over seeds, before → after (full size): P2_achievement
[sealed] → [sealed] (into its band), LB_ratio [sealed] → [sealed], TF_ratio [sealed] → [sealed] (into its band), TG_ratio [sealed] → [sealed],
G1_map [sealed] → [sealed], G1_pav −[sealed] → −[sealed], G4_skip −[sealed] → −[sealed], KPb_strong unchanged. The emergent-pattern
verdict on the base seeds shown is 3 of 10 (was 2). Consolidation ablations are pre-fix until re-run.

## Identity test (2026-10-31; exploration on seed 0, N = 500; no test)

The five-lens panel (`reviews/panel/SYNTHESIS.md`) found the KP-b clashes are one attainment level: with the
attainment direction removed, their cosines go from about −0.95 to about 0. Do learners hold several
quantities where the model holds one? Each role of AUTOMATED (known state, load, behaviour), FLOOR_FRAC
(recognition's floor against recall's) and G_PRACTICE (social gain, learning from failure) gets a multiplier
(`ROLE_*`, 1.0 reproduces the model exactly). A history study (`HM_STUDY=identity`) varies them with the 20
round-1 constants, GEN_B and the refutation constants SC_MAX and SC_REF (29 constants; 450 Latin-hypercube +
60 held-out runs). Read-outs: whether a region of the box reaches KP-b's bands while LB, G1, G4 and P5 stay
in theirs, and the attainment curves of KP-b against those statistics. If KP-b leaves the attainment curve
only through the role multipliers, the model merged distinct quantities, and the role that does it names the
candidate mechanism, which would then be registered and tested on seeds 1–4 at full size.

### M4 nomination harness: calibration and null (2026-10-31; seed 0, N = 500, exploration)

`patterns.m4_nominations` (new statistics `M4N_*`; nothing else changes). On seed 0 at base the threshold that
gives 2.47 helpers named per learner is q = .125 (to be frozen from the full-size seed 0 base before any test).
Under it: reciprocity .676; the count-matched null (each asker names the same number of friends at random)
.696; helpers named SD 1.19 (source 2.73); share naming none .056 (source about .20).
- **Reciprocity is implied by the candidate set** (review item 4's criterion, one seed so far): the model's
  value sits on the null. So M4 reciprocity becomes a check, not a test, and its failure (.68 against .30–.60)
  says what the null says: help in the model goes only to friends, and friendship is mutual.
- **The discrepancy is where help comes from.** Real pupils name more helpers, more unevenly, and one in five
  names none; many ties are one-way. A candidate mechanism: help sought from competent classmates who are not
  friends (directed "who knows" ties) beside help from friends. Queued for literature and registration.

### Identity test: result (2026-10-31; seed 0, N = 500, 510 runs; exploration)

**Negative for the role split.** On the emulators of the identity study, the share of the box where every
passing statistic and all seven of KP-b's clash set (KPb_strong, KPb_weak_e, LB_ratio, G1_map, G4_skip,
P5_rich_pt, D1_interactivity) are not implausible is [sealed] with every ROLE_* multiplier fixed at 1, and [sealed]
with them free; no single role freed raises it (0.39–0.58%). Fixing also SC_MAX, SC_REF and GEN_B leaves 0.61%.
So the compatibility comes from the 20 original constants on the re-baselined model (FIX_GUESS_FLOOR) scored
against the corrected targets, not from splitting any constant by role. `roles_attribution.py` reproduces it.
- The earlier clash was in large part the guess-floor bug (it held constructed-response scores up and so held
  LB down; the computational lens had flagged LB's arithmetic tie through that floor) and stale targets.
- **Caution.** "Not implausible" includes emulator error. The strict best compromise (summed squared distance)
  still leaves G1_pav [sealed], G1_map [sealed], KPb_strong [sealed] and P5_rich_pt [sealed] seed SDs out. Net of attainment, the
  KP-b clashes stay gone (cosines −0.95 → −0.1 to −0.3); new clashes that attainment does not explain:
  PS1_spin against G1_pav, G1_map and G4_skip (−[sealed] to −[sealed]), and PS2_quit against PS2_share (−[sealed], two
  statistics from the same counts: a measurement check first).
- Earlier verdicts stand. The ROLE_* multipliers stay in the code at 1.0 (they reproduce the model exactly)
  and out of further rounds unless a clash points to one.

### PS1 and PS2: the bands are nearly infeasible together (2026-10-31; algebra, prompted by the identity study)

In `ps_skill_builder` every learner–component pair ends in exactly one of: quit before the tenth attempt (q),
mastered (before the tenth attempt, m, or on it, m10), or wheel-spinning (w): q + m + m10 + w = 1 (base, seed 0:
.214 + .590 + .014 + .182). PS2's bands (q ≤ .20; q / (q + m) ≥ .30) give q + m ≤ q / .30 ≤ .667, so w + m10 ≥ .333;
with PS1's w ≤ .12, m10 ≥ .21: a fifth of all pairs would have to master exactly on the tenth attempt (the model
gives .014). The three bands come from different sources (PS1: Zhang et al. 2019; PS2: Kai et al. 2018) and so,
presumably, from different denominators or systems. **PS1 and PS2 go to "target in doubt" together** until a
source check reconciles their denominators (or the ASSISTments data test measures all three shares on one
population). The PS1–G1 clash found net of attainment in the identity study is read with that in mind.

## Response model, step 2: recognition in single answers (2026-10-31; reviewed: PASS WITH CHANGES, applied)

`answer_short` (single answers to one item, used by the discussion, central-source, teacher-knowledge and
helplessness harnesses) turned the chance of producing an answer into an observed answer without
recognition, while practice (`attempt`) and tests (`test_score`) let a learner who cannot produce the answer
on a multiple-choice item recognise it (`FAM_REC × familiarity × (1 − lure)`). One learner answering one item
should not depend on which harness asks. Behind `RESP_RECOG_SHORT` (0 by default),
`RSP.observed(q, mc, FAM_REC, fam[idx, k], 1 − lure[item])`, the same factors as `attempt` and in the same order
as `test_score`. `answer_kind` (RF1, HC1, EE, density harnesses) and `ee_check`'s hard-coded formula in
patterns.py still answer without the shared model: step 3, queued.
No random draws are added, so nothing outside those harnesses can move.

Adopted on code grounds, as the guessing floor was, not on results (v6a's spec applies recognition to every
multiple-choice answer; `answer_short` kept its v5d form). What it does at N = 500, seed 0
(exploration, disclosed before adoption; base → step 2): M1_asymmetry 2.86 → 2.68 (band ≥ 5; M1 in doubt),
M1_switch_rw [sealed] → [sealed], M1_neither_gain [sealed] → [sealed], M2_ratio [sealed] → [sealed] (band [sealed]–[sealed]; M2 in doubt),
M3_wrong_hub [sealed] → [sealed], M3_right_hub −[sealed] → −[sealed] (M3 in doubt), TK_trap [sealed] → [sealed] (live, in band either way),
PS4_helpless .010 → .005, PS4_other .032 → .026 (live; PS4's verdict is a sign test and unchanged); also
M1_gain low/mid/high .101/.117/.080 → .103/.110/.074 (mid still largest), M1_n 123/222/5 → 99/244/7,
M1_switch_wr, M2_rw/wr 530/1014 → 558/1023, M3_pairs and TK_other. Confidence moves too: `judged(p)` now sees
recognition, and it feeds the pull in `discuss_pairs` and `revise` (as `attempt` judges on its own p). Every
statistic outside these four harnesses is identical (the step-2 file also has M4N_* keys the older base file
lacks); the emergent verdict stays 2 of 10. No band moves and no verdict changes.

Adoption: set `RESP_RECOG_SHORT = 1`, check that the committed default reproduces the step-2 run exactly, add a
checks.py test that `answer_short` applies `attempt`'s recognition factor, make a new reference (`out/reference-n500-seed0.json`, wind-tunnel seed 0),
re-run the wind-tunnel base on seeds 0–4 and the full base on seeds 0–8, keeping the current runs as
`*-prestep2`; M1–M3, TK and PS4 in earlier outputs are pre-step-2. Then `consolidate.py`'s ablations (queue 3) are re-run on the new base. Withdrawn if review finds
a harness whose source item is constructed response, where recognition would be wrong, or a call that
should not see familiarity.

## M4: the nomination harness registered (2026-10-31; applies the m4 harness review)

`patterns.m4_nominations` now names helpers by the review's count rule: j is named when j gave at least
`M4_C = 7` of the asker's year-2 help events (frozen on seed 0, N = 1,500, on the source's mean named, 2.47;
never refitted). Reported every run: named mean (a check: flag it outside 2.0–3.0), SD, share naming none,
maximum, per-class skew (mean and share positive), in-degree SD, share never named, reciprocity and its
count-matched random-friend null. The share rule stays as `M4N_share_*` for comparison with earlier runs.
Under the correction rule: `M4_reciprocity` (any help event as a tie) goes into doubt, because the source asked
for nominations and the review found nomination reciprocity implied by the friends-only candidate set; it is
reported, not counted, and no statistic replaces it in M4's verdict, so this cannot turn M4 to a pass. The
named-count spread (SD, none, skew) is the open question, a candidate-set mechanism for v7y to register.

## G1 as the source measured it (2026-10-31; DRAFT correction for independent review, not applied)

The structural check (`reviews/structural/G1_reporting.md`) found the G1 harness correlates the model's true goals
at the end of year 2 with the end test, while the source (Van Yperen et al. 2014) pools observed correlations of
self-reported goals, taken early in a term, with grades or exams at its end (weeks to months later; the source
does not code the lag), with no correction for unreliability. New reported statistics `G1R_map / _pap / _pav`
(patterns.g1_reported): maths goals read at the start of year 2, each column plus reporting noise at its PALS
revised reliability (.85 / .89 / .74, Midgley et al. 2000, grades 3–9) from its own stream (seed 6161), against
the same end test. The achievement side is left alone (its reliability in the source is unknown).
Proposed under the correction rule: restate G1_map, G1_pap, G1_pav as G1R_* (same bands), applying from now on;
earlier verdicts stand. Disclosed before review: the structural check's seed-0 estimate is G1_map [sealed] → about [sealed]
(band ≤ .21) and G1_pav −.43 → about −.34 (band ≥ −.22), so the restatement is not expected to make G1 pass.
The rest of the gap is the model's (goals barely move: start-to-end rank r .97–1.00 against .43–.74 in
learners), which is queue 4b's goal-drift mechanism. Not changed: G4's statistics (G4_skip has no goal score;
the work-avoidance scale's reliability is unverified).

## KP-b and LB as their sources measured them (2026-10-31; DRAFT corrections for independent review, not applied)

From the design checks (`out/DESIGN-CHECKS.md`, `design_checks.py`; seed 0, N = 500, exploration). Reviewed in
one batch with the G1 draft above.
- **KP-b timing.** Bao & Redish (2006) gave the FCI before and after a one-semester mechanics course: force and
  motion are taught in its first weeks and tested at its end, so the lag is weeks, never a summer. The harness
  reads every misconception component at day 360, 135–315 days after its lesson and across the summer for two of
  three. Proposed: read each component's post statistics at the end of its own 45-day teaching block, pooled as
  now; the review should say whether a lag matched to the rest of a semester (several weeks after block end) is
  the better analogue. Disclosed: at block end, seed 0, strong / weak_e / weak_n .455 / .416 / .406 (registered
  .327 / .288 / .494; bands .55–.75 / .40–.60 / .40–.60): both weak arms enter their bands, strong stays .10 short,
  so the strong-course clash is not a timing artefact. KPb_before already matches the pre-test.
- **LB interval.** Conway, Cohen & Stanhope (1991) report means over intervals of 3–125 months; the harness reads
  12 months. Proposed: LB as the mean over 3–125 months. Disclosed: 1.83 → 1.86 (band ≥ 2), immaterial. Not
  proposed: a guess correction (flat 1.28 at every interval) until the number of options in Conway's recognition
  test is checked; if it was not four, both sides should be corrected each at its own chance level. Literature
  task: record the option count in H2 §2.3.
- **G4.** No correction. A self-report proxy (the skip disposition read at the self-handicapping scale's reliability
  .84) gives −.440 against −.414 registered (band −.35 to −.10): further out. G4's gap is the model's.

### Review outcome and what was applied (2026-10-31; `reviews/2026-10-31-corrections-g1-kpb-lb-review.md`)

- **G1 → G1R_* (accepted with changes, applied).** Disclosure corrected: the ".26" above included an achievement
  factor not applied; stored runs give G1R_map .29 (seeds 3, 4), G1R_pav −.34 / −.36, and G1R_pap falls to about
  .00, below its .02 floor, so the restatement can cost a pass. PALS's .74 is the lowest performance-avoid
  reliability on offer (the source pool was mostly AGQ, about .8–.9, unverified); G1 fails either way. RESTATED in
  targets.py, verdict on G1R_*, G1_* still reported. G4_map (same mastery scale) is deferred with G4's construct
  question.
- **KP-b → KPbT_* (accepted with changes, applied).** Registered as a rule: the post-test closes the course that
  taught the concept, so each misconception component is read when its teaching term ends. Model semesters are 90
  school days and these components are taught mid-semester, so term end is block end (days 90, 180, 270; a lag of
  45 school days with review continuing). That the force–motion topics come early in Bao & Redish's course is an
  inference; neither the source nor K1 gives the course or test timing. Seed 0 was seen and block end was the
  best of the timings seen, so no further lags are computed and the verdict is decided on seeds 1–4.
- **LB_ratio → in doubt (applied).** Conway et al.'s recognition test was old/new (chance .50; 71% is the hit rate;
  primary analysis d′ 1.20), the model's four-option (chance .25), so the raw ratios are not comparable. A
  separate draft will restate both sides guess-corrected, band from the registered ratio to source (0.9×) on a
  source value fixed by argument before any model value is looked at, at Conway's 12 intervals weighted by
  cohort n (3–125 months; n 33–48), with its own review, decided on seeds 1–4. Literature: H2 §2.3 to record the
  format, chance, d′, the cued-recall cue and the intervals.
- **G4: no correction** (agreed).

## LB restated by test format (2026-10-31; reviewed: ACCEPT WITH CHANGES, applied)

The model scores recognition on four options and corrects nothing; Conway et al.'s recognition was old/new.
**Rule, fixed by argument:** both sides as the share known under one model, the high-threshold "know or guess"
model the four-option correction already is: four options, k = (p − .25)/.75; old/new, k = (H − FA)/(1 − FA) with
the false-alarm rate the source reports; recall uncorrected on both sides (chance 0). LB_ratio_k = k_recognition
/ recall, the model's at Conway's 12 intervals weighted by cohort n, the source's from its reported means; band ≥
0.9 × the source value (the registered 2.0 against 2.22). Rejected: the hits-only correction (H − .5)/.5, which
assumes the guess rate instead of using the measured one, and H − FA or d′, which belong to other response
models than the model's correction.
**Disclosed** (all already seen): the model's four-option corrected ratio on seed 0 is 1.28, flat across
intervals. Candidate source values: (H − FA)/(1 − FA) with FA .26 derived from d′ 1.20 under equal variance gives
1.88 (band ≥ 1.69, the model fails); hits-only 1.30 (≥ 1.17, passes); H − FA 1.40 (≥ 1.26, passes). The rule chosen
is the one under which the model fails on seed 0. If the source reports no false-alarm rate, the rule cannot be
applied and LB_ratio stays in doubt; FA from d′ is not used, as it assumes a different model.

### Review outcome and what was applied (2026-10-31; follow-up in `reviews/2026-10-31-corrections-g1-kpb-lb-review.md`)

Conway et al. report hits and per-subject d′ but no false-alarm rate. Since the paper scored each subject's d′ as
z(H) − z(FA), FA = Φ(z(.71) − 1.20) ≈ .26 is recovered by arithmetic, not by assuming a response model; the draft's
sentence calling it an equal-variance assumption was wrong, and the "stays in doubt" fallback is withdrawn. Source
value 1.88, band ≥ 1.69. The only error is aggregation (a mean of per-subject d′, unknown handling of rates of 0 or
1), bounded by the paper's d′ range: FA .05–.38, band ≥ 1.48 to ≥ 1.94; the model's seed-0 1.28 fails across it and
would pass only at FA ≥ .46. Applied: `patterns.lb_known` (LB_known, LB_recall_conway, LB_ratio_k at Conway's 12
intervals weighted by n), RESTATED LB_ratio → LB_ratio_k with the corrected band, verdict on LB_ratio_k,
LB_ratio still reported; decided on seeds 1–4.

## P8 measurement check (2026-10-31; seed 0, N = 500, exploration; `p8_check.py`)

The v8a-r2 draft noted P8's pre-test pools components 0–4 (one not yet taught) and its post-test 0–7. On branches
of the main world at the two test moments (the registered values reproduce: .905, +.362):
both tests on 0–7: P8a .876, P8b +.549 (normalised gain +.686); both on 0–4: .917, +.457 (+.656). Matching the
pools brings P8a into its band but makes P8b worse; on normalised gain, Simonsmeier et al.'s own metric, the
model is +.56 to +.69 against −.06. **Not a measurement artefact: the model's gains grow with prior level.** A lesson
or practice gain is rate × remaining gap, and the rate differences between learners outweigh the smaller gap of
those ahead. No correction proposed; P8b is a mechanism question (queue 4c1).

## Re-baseline after step 2, the M4 count rule and the three restatements: result (2026-10-31)

`a working note not in this repository`: wind-tunnel seeds 0–4, full seeds 0–8 (N = 1,500), new reference
(`out/reference-n500-seed0.json`; the old one kept as `-prestep2`). Against the `*-prestep2` runs, only statistics
inside the four single-answer harnesses differ (M1, M2, PS4, TK); the emergent verdict is unchanged on every seed
(3 of 10; 1 of 10 on seed 6). **Restated targets, decided on full seeds 1–4 (means):**
- G1 (G1R_*): map .267, pap .011, pav −.362; 0 of 4 seeds in band on each. **Fails.** G1R_pap now also fails
  (below .02), as the review warned. The gap is the model's: goals too stable and too bound to attainment (queue 4b).
- KP-b (KPbT_*): strong .446 (0/4), weak_e .394 (2/4), weak_n .436 (4/4). **Fails** on the strong course, as on
  seed 0. With the timing matched, the strong-course clash is not a measurement artefact.
- LB (LB_ratio_k): 1.263 (0/4; band ≥ 1.69). **Fails.** Corrected for guessing, the model forgets recall and
  recognition at the same rate; the source's recognition holds up much better than its recall.
- M4 nominations (reported, not counted): named mean 2.43 (check 2.0–3.0, passes), SD 1.81 (source 2.73), none .178
  (source .19–.22), reciprocity .568 against its null .672.
None of the three corrections turned a failure into a pass; each turned a target whose measurement was in question
into a clean failure of the model.

## Response model, step 3: answer kinds on multiple choice (2026-10-31; reviewed: PASS WITH CHANGES, applied)

`answer_kind` (which answer a learner gives to a short item: right, the intuitive lure, another wrong option; used
by KP-a/b/c/g, RF1, HC1 and EE) decides "right" from production alone, while every other answer path lets a
multiple-choice answer also come from recognition (`FAM_REC × familiarity × (1 − lure)`) or a guess (chance .25).
Behind `RESP_RECOG_KIND` (0 by default): q = `RSP.observed(q, mc, FAM_REC, fam[idx, k], 1 − lure[item])`, as in
`answer_short`; the elimination rule (`USE_ELIM`) still decides between the lure and another wrong answer when the
answer is not right. No random draws are added. Two refactors with it, numerically identical (checked: with the
switch off, wind-tunnel seed 0 reproduces the reference exactly): `_retrieve`'s multiple-choice formula and the
EE confidence formula in patterns.py now call `RSP.observed`; checks.py's guard now covers patterns.py.
To be adopted on code grounds if review agrees, as steps 1–2 were. **Disclosed, seed 0, N = 500 (reference → step 3):**
KPbT_strong [sealed] → [sealed], KPbT_weak_e [sealed] → [sealed], KPbT_weak_n [sealed] → [sealed] (bands [sealed]–[sealed] / [sealed]–[sealed] / [sealed]–[sealed]; the
strong arm moves toward its band, weak_n toward its floor); KPb_before .654 → .629 (in band); KPa_diff .038 → .017;
KPa_intuitive [sealed] → [sealed]; KPc_l1 [sealed] → [sealed], KPc_ratio [sealed] → [sealed]; KPg_gap [sealed] → [sealed]; RF1_d −[sealed] → [sealed];
HC1_high .215 → .194, HC1_low .010 → .038; EE1, EE2 (in doubt), EE3_correct 2.69 → 1.36. Emergent verdict 2 of 10
both. **Tuning risk:** KP-b was restated today and step 3 moves its failing statistic toward the band. The argument
for step 3 is independent of that: the source's instrument (the FCI) is multiple choice, so its learners guess
and recognise, and every other answer path in the model already lets them. The decision is made on the code
argument, before any seed 1–4 run with step 3 on.

### Review outcome and what was applied (2026-10-31; `reviews/2026-10-31-step3-review.md`)

Adopted on the code argument (one rule on every answer path); the review found the instrument argument partly
wrong and the disclosure one-sided. Corrections to the disclosure: KPbT_weak_n [sealed] → [sealed] leaves its band (floor
.40) and KPbT_strong .541 stays below .55, so step 3 does not bring KP-b into band on seed 0; EE1–EE3 also move
(EE1_top_over_bottom .263 → .228; EE2_S_by_third rises by .05–.10 per third; EE3_correct 2.69 → 1.36). The two
refactors are bit-identical but not on the full rule: `_retrieve` recognises from FAM_REC alone, the EE
confidence line has no recognition, and HC1's confidence has no format at all.
**The deeper finding:** item format is drawn per item at random (world.py, `item_mc`), so no harness gets its
source's instrument. Bao & Redish's FCI has five options (chance .20) and reports raw shares; KP-a's school-framed
arm was an open-ended exam (K16); HC1 is probably constructed response; RF1's format is unknown; only EE filters
to multiple choice. Queued as 2c (instrument per harness), to be batched with step 3 in one re-baseline.
Adoption: `RESP_RECOG_KIND = 1`, an exact reproduction of the step-3 run with the default flipped, a checks.py test
that `answer_kind` applies the shared rule; re-baseline (`*-prestep3` kept) after 2c. Everything reported so far
today, including the KP-b decision on seeds 1–4 ("fails"), is pre-step-3; KP-b is decided again on seeds 1–4 after
the batched re-baseline.

## Instrument per harness (2c): registration (2026-10-31, before any run with INSTR_2C on)

Plan `reviews/2026-10-31-instruments-plan.md`, evidence `out/INSTRUMENTS.md`, review
`reviews/2026-10-31-instruments-review.md` (PASS WITH CHANGES; every change applied here). Item format was drawn per
item (`item_mc`, MC_SHARE .6), so harnesses that read single answers mixed formats their sources did not use (step-3
review). Each such harness now sets its source's instrument: format, number of options, how many options score right
(`keyed`) and how many wrong options are lures. Chance is keyed/options and the lure share of a wrong multiple-choice
answer is `lure_pick` = lures/(options − keyed) + (1 − lures/(options − keyed))·frac, both in `response.py` only.
Practice keeps its drawn formats. Grounds: fidelity to the band's instrument, decided before seeing any output; no
parameter is fitted.

**Switches and exactness.** Every 2c change is behind `INSTR_2C` (world.py, 0 by default), read in one place,
`patterns.instrument()`, which returns the harness's entry of `patterns.INSTRUMENT` (read-only) or None. That covers the
instruments and the seven changes the plan left ungated: EE and HC1 confidence, `_retrieve`, EE's item filter, the
KP-g branch, P4's probe format and RF1's alternation. The composite bug (5 below) is behind its own `COMPOSITE_CR`
(0 by default). Both states are written to each output (`switches`). Claims: with both switches 0 the step-3 file
(`out/patterns-v7k-ee-wt500-step3-seed0.json`) is reproduced bit for bit; with `INSTR_2C = 1` alone, every
statistic outside the moved list (below) is identical, because each harness reads on a deep-copied branch. Two
refactors are not gated, being bit-identical: `attempt`'s elimination now calls `RSP.lure_pick()` (the formula sat
in two places), and `lb_known` corrects with `RSP.chance()`.

**Instruments.** One principle for all harnesses: *a harness takes the format of the answer it reads; test scores
stay constructed response as stand-ins for latent (IRT) or rubric scores.* One rule for option counts not read in
the source: *unread → 4, the model default*, never a per-harness choice.

| harness | instrument | source |
|---|---|---|
| KP-b, KP-c (`five`) | FCI force–motion cluster, Q5, 9, 18, 22, 28: five options, keyed/lures 1/3, 2/2, 1/2, 2/3, 1/3 | Bao & Redish 2006, Table 1 (V) |
| KP-a school arm | constructed response | K16 §2.1: exam "open-ended, graded" (V) |
| KP-a everyday arm | MC, 5 options, 1 keyed, 1 lure | K16 §2.1: FCI, "36% choose (a)" (V) |
| KP-g | constructed response, both framings, own branch | diSessa et al. 2004, coded interviews (I) |
| TK | MC, 5 options | Sadler et al. 2013, "five-option multiple-choice" (V) |
| RF1 | half CR, half MC4 | Schroeder & Kucera 2022, format did not moderate (V) |
| EE | MC4, all trap items | Eedi, "Four options, one correct" (V) |
| HC1 | constructed response, first answer and retest | Butterfield & Metcalfe 2001 (V, secondary) |
| M1 | MC, 4 options (count unread) | ConcepTests (I) |
| M2 | MC, 3 options | Tudge, balance-beam prediction (left, right, balance) |
| M3 | constructed response | Becker 2017, numeric estimates |
| PS4 | MC, 2 options | Diener & Dweck 1978, "two-choice discrimination problem" (V) |
| P4 probe | constructed response | the composite bug (5), not P4's source (I) |
| LDf, MC arm | MC4 on the full rule | as LD |

**The twelve discretionary choices, fixed now by the review's argument (review point 4):**
1. FCI_FM item order: Q5, 9, 18, 22, 28 onto `trap_items(k)[:5]` in index order. No permutation is tried.
2. KP-b/c framing: the five stay mixed-framing, as today, and this is disclosed as a deviation from the source
   (the FCI is everyday-framed). The alternative, a world change guaranteeing five or more everyday traps per
   misconception component, redraws items in the main world, so it moves every statistic. It also changes
   KPc's eigenvalues through fewer items per learner. That makes it a world change, not an instrument, and it
   would need its own registration. Today only about 37% of components have five everyday traps (.4 × .5 per
   item, 20 items).
3. KP-a everyday `lures = 1`: the band counts option (a) only (36/46 = .78). KP-b's `lures = 2` on Q18 (Bao & Redish
   map its naive model to a and e) is also right, each for its own statistic.
4. RF1: half constructed response, half MC4, because "mixed" is the plurality category (13 of 44). Formats are
   fixed by parity of the item's position in RF1's trap list (even CR, odd MC4). Position, not the global item
   index, because only position guarantees the half-and-half split the argument rests on. The pure arms
   (`RF1_d_cr`, `RF1_d_mc4`, each on its own branch) are diagnostics, not verdicts.
5. Unread option counts (RF1's MC arm, M1): 4, by the rule above.
6. M2: MC3, by the format principle. Tudge's statistic, a change in Siegler rule, filters guessing. The harness
   reads single answers, though, so the principle applies.
7. M3: constructed response, now (numeric estimates).
8. PS4: MC2 (verified). This matches the answer format only. The source's outcome is strategy class, so PS4 stays
   a check.
9. EE: all trap items on MC4 (Eedi has no constructed-response items). EE2's framing doubt is resolved separately
   and is not revisited on 2c's outputs.
10. HC1: constructed response at the first answer and at the retest. Confidence comes from the p the answer was
    drawn from (q on CR), as in EE.
11. `_retrieve`: `RSP.observed(p, True, FAM_REC, fam[k], 1 − lure[item])`, factors in `answer_short`'s order. LDf is
    not computed by `patterns.main` (`ldf_practice` has no caller), so this change is code only for now.
12. The composite fix joins the batch, behind its own switch, with its own switch-off disclosure on seed 0
    (5 below). 2c's exactness is checked with it off.

**Disclosed with the design (review point 2).** Recognition targets the keyed answer, which on model-scored items is
an expert option. The second expert option on Q9 and Q22 ("having the correct model does not imply having the correct
answer") is reached only by guessing. `1 − lure[item]` stays one scalar per item, whatever `lures` is. Under FCI_FM a
blind guess lands expert/naive/null exactly 7/25, 13/25, 5/25. A blind wrong answer is naive in 13/18 = .72 of
cases, against 1/3 today. KPa_diff now carries the source's own format confound (open-ended school exam against the
multiple-choice FCI). KP-g's kind 1 now comes from `intuitive_fires` alone, which matches coded interview answers.

**5. The composite bug, registered as a bug fix (like the guessing floor).** In `attempt`, the forced path masks
format `& is_short`. With `fmt=None`, composite items took `item_mc` and recognised from `w.fam[idx, 0]`, the familiarity of global
component 0 (a maths component for P4's science composite). No source supports MC composites. With `COMPOSITE_CR = 1`:
`mc = (item_mc[item] if fmt is None else fmt == "mc") & is_short`. It moves practice, and through learning
every statistic. It is adopted on code grounds, with its seed-0 effect disclosed below, not on results.

**Checks (checks.py, `Instrument2C`).** Defaults reproduce today's `observed`, `floor` and elimination bit for bit.
`chance`, `observed` and `floor` take keyed/options. `answer_kind`/`answer_short` pass `inst` through (format, options,
keyed, lures). `answer_kind(inst=MC4)` on a drawn-MC item equals the default. A harness's p does not depend on
`item_mc` once `inst` is set. The FCI_FM blind split is 7/25, 13/25, 5/25. The guard rejects `1 / 3 + 2 / 3` and
`keyed / options` outside response.py in world.py and patterns.py. `attempt` uses `lure_pick`. `INSTRUMENT` covers
every listed harness and is read-only. `instrument()` is None with the switch off. With the switch off,
`answer_kind`/`answer_short`/`_retrieve` and the EE and HC1 confidence equal the step-3 formulas on a fixed branch.
`COMPOSITE_CR` keeps composites off MC.

**Adoption and re-baseline (pre-committed).** If review accepts: set `INSTR_2C = 1` (and `COMPOSITE_CR = 1`), check
that the committed default reproduces the seed-0 runs below exactly, then make ONE re-baseline batched with step 3:
wind-tunnel seeds 0–4 and full base seeds 0–8, keeping the old runs as `*-pre2c`. Seeds 1–4 give each moved
pattern's verdict, whichever way it falls. If KP-b moves into its band, that is reported as an instrument
correction, not as support for v6c's mechanism. Pre-2c marks go on KP-a/b/c/g, TK, RF1, P4, EE, HC1, M1–M3, PS4 and
LDf in status, diagnostics, history, `design_checks.py` and `explore_confidence.py`. **Pre-commitment:** no
instrument or choice above is revisited after outputs, unless reading finds and documents a source misreading.

**Predicted moved list (INSTR_2C).** KPb_before, KPbT_*, KPb_strong/weak_*, KPc_l1/ratio, KPa_intuitive, KPa_diff,
KPg_gap, TK_trap/TK_other, RF1_d (new: RF1_d_cr, RF1_d_mc4), P4_*, EE1–EE3, HC1_*, M1_*, M2_*, M3_*, PS4_*, and the
verdict lines built on them. Nothing else.

### Disclosure runs (2026-10-31; seed 0, N = 500; after the registration above; seeds 1–4 not run)

Exactness, switches off: `OVERRIDE=N_LEARNERS=500 TAG=wt500-2coff` equals `out/patterns-v7k-ee-wt500-step3-seed0.json`
on every key (all 257 statistics, verdicts, checks, attempts). Only `seconds`, `version` and the new `switches` key
(0/0, absent from the older file) differ. The 2coff file was deleted. checks.py: 30 run, OK (1 skipped). Mutation checks: each new test
failed when its rule was broken (`instrument()` ignoring the switch, `answer_kind` dropping `lures`, `COMPOSITE_CR`
inverted, EE keeping its `item_mc` filter under 2c, `attempt` back on the literal split).

**(a) `INSTR_2C = 1`** (`out/patterns-v7k-ee-wt500-2c-seed0.json`). 48 statistics move, all inside the predicted moved
list. Every other statistic is identical. Old → new: KPb_before .629 → .748; KPbT_strong .541 → .610, KPbT_weak_e
[sealed] → [sealed], KPbT_weak_n [sealed] → [sealed]; KPb_strong [sealed] → [sealed], KPb_weak_e [sealed] → [sealed], KPb_weak_n [sealed] → [sealed]; KPc_l1
[sealed] → [sealed], KPc_ratio [sealed] → [sealed]; KPa_diff [sealed] → −[sealed], KPa_intuitive [sealed] → [sealed]; KPg_gap [sealed] → [sealed]; TK_trap
[sealed] → [sealed], TK_other −[sealed] → −[sealed]; RF1_d [sealed] → −[sealed] (new diagnostics: RF1_d_cr −[sealed], RF1_d_mc4 [sealed]); P4_novice
[sealed] → [sealed], P4_expert [sealed] → [sealed], P4_n_novice 235 → 218, P4_n_expert 199 → 190; EE1_attraction_by_decile [.677,
.624, .586, .536, .502, .421, .362, .322, .256, .154] → [.678, .628, .602, .537, .485, .430, .341, .316, .244, .145],
EE1_least_by_decile [.070, .066, .071, .069, .061, .051, .042, .034, .018, .006] → [.067, .076, .062, .069, .061, .052,
.040, .033, .015, .006], EE1_top_over_bottom .228 → .214, EE2_S_by_third [.732, .717, .777] → [.732, .718, .788],
EE3_correct 1.362 → 1.972, EE3_popular −1.048 → −1.513, EE3_other −1.294 → −2.060; HC1_high .194 → .062, HC1_low .038
→ .000; M1_asymmetry [sealed] → [sealed], M1_switch_rw [sealed] → [sealed], M1_switch_wr [sealed] → [sealed], M1_neither_gain [sealed] → [sealed],
M1_gain low/mid/high .103/.110/.074 → .087/.102/.050, M1_n low/mid/high 99/244/7 → 63/275/12; M2_ratio .545 → .616,
M2_rw 558 → 661, M2_wr 1023 → 1073; M3_pairs −[sealed] → −[sealed], M3_wrong_hub [sealed] → [sealed], M3_right_hub −[sealed] → −[sealed];
PS4_helpless .005 → .022, PS4_other .026 → −.007.
Verdicts: the emergent verdict is unchanged (2 of 10, same failures; P4 still fails on P4_expert). PLUMBING OK, EE 2 of 3
(EE2 fails), unchanged. **Changed:** V6C 1 → 3 of 4: KP-b passes (KPb_before and all three KPbT_* in band) and so does KP-c
(.754, 3.61). KP-a still fails, now on KPa_diff < 0, the source's format confound named above. V7C 1 → 2 of 4
(KP-b). V5C 2 → 3 of 6: M2_ratio .616 enters .6–1.6, but M2 is in doubt, so it is not a counted verdict. RF1 still
fails, and moves away from its band. PS4 still fails its sign test. HC1 plumbing still OK (.062 > .000). As
pre-committed, KP-b's move is an instrument correction, not support for v6c's mechanism. It is decided on seeds 1–4
of the batched re-baseline, whichever way it falls.

**(b) `COMPOSITE_CR = 1` alone** (`out/patterns-v7k-ee-wt500-composite-seed0.json`). The fix changes practice answers,
and through them every later random draw of the main world, so 245 of 257 statistics move. On one seed, the bug's
effect and a re-drawn trajectory cannot be told apart. Unchanged: N1_C10/C15/C30/C35, N1_high, P1_first_attempts,
D1_items, M4_isolates, PH_share_*, KP_comps_used, EE1_peak_decile. Verdicts: emergent unchanged (2 of 10, same
failures; P4_novice [sealed] → [sealed], P4_expert [sealed] → [sealed]). **PLUMBING OK → FAILED** (P9_testing [sealed] → [sealed], band
≥ .20). V5B 3 → 2 (G2 and H1 fail, G3 passes); V5D W1 fails, N2 passes (2 of 5 both); V6A 4 → 5 (LD, TF pass; LA
fails); V6B 2 → 5 (AT4, AT5, PS4 pass); V6D 2 → 0 (NW-h, NW-i fail); V7I 2 → 3 (LD); V7J 2 → 3 (AT4); V5C 2 → 3 (M2,
in doubt). The fix is adopted on code grounds, as registered, not on these moves. Before adoption, the P9 plumbing
failure goes to review: at seed 0 it may be noise or real. Every statistic, old → new:
P13_summer_loss [sealed] → [sealed]; P3_d10 [sealed] → [sealed]; P3_d26 [sealed] → [sealed]; P3_chess_gain_true [sealed] → [sealed]; W1_high_aff 0.013 → 0.006; W1_low_aff -0.093 → -0.049; W1_doubters 0.057 → 0.060; W1_confident [sealed] → [sealed]; W1_done_high_aff [sealed] → [sealed]; W1_done_low_aff [sealed] → [sealed]; AT5_d [sealed] → [sealed]; AT5_bottom [sealed] → [sealed]; AT5_top [sealed] → [sealed]; KPb_before [sealed] → [sealed]; P4_novice [sealed] → [sealed]; P4_expert [sealed] → [sealed]; P4_n_novice 235 → 227; P4_n_expert 199 → 169; Z1_answer_practice [sealed] → [sealed]; Z1_answer_test [sealed] → [sealed]; Z1_hint_practice [sealed] → [sealed]; Z1_hint_test [sealed] → [sealed]; N2_overall [sealed] → [sealed]; N2_top [sealed] → [sealed]; N2_bottom [sealed] → [sealed]; N2_other_classes [sealed] → [sealed]; LD_low [sealed] → [sealed]; LD_low_success [sealed] → [sealed]; LD_high [sealed] → [sealed]; LD_high_success [sealed] → [sealed]; LE_d [sealed] → [sealed]; TF_ratio [sealed] → [sealed]; TF_compare [sealed] → [sealed]; TF_separate [sealed] → [sealed]; TG_routine [sealed] → [sealed]; TG_ratio [sealed] → [sealed]; TG_invent_far [sealed] → [sealed]; TG_tell_far 0.035 → [sealed]; IL1_prac_blocked [sealed] → [sealed]; IL1_prac_interleaved [sealed] → [sealed]; IL1_d1 [sealed] → [sealed]; IL3_high [sealed] → [sealed]; IL3_low [sealed] → [sealed]; IL1_d30 [sealed] → [sealed]; PS1_spin 0.182 → 0.188; PS2_quit 0.214 → 0.212; PS2_share 0.266 → 0.266; PS_mastered 0.604 → 0.600; PS4_helpless [sealed] → [sealed]; PS4_other [sealed] → [sealed]; PS4_share_helpless [sealed] → [sealed]; RF1_d [sealed] → [sealed]; HC1_high [sealed] → [sealed]; HC1_low [sealed] → [sealed]; SP1_best_gap 5 → 10; SP1_means [0.402, 0.381, 0.404, 0.399, 0.378] → [0.407, 0.394, 0.407, 0.419, 0.366]; N1_C20 0.018 → 0.013; N1_low 0.018 → 0.013; M1_gain_low 0.103 → 0.101; M1_gain_mid 0.110 → 0.110; M1_gain_high 0.074 → 0.095; M1_n_low 99 → 124; M1_n_mid 244 → 218; M1_n_high 7 → 8; M1_switch_rw [sealed] → [sealed]; M1_switch_wr [sealed] → [sealed]; M1_asymmetry [sealed] → [sealed]; M1_neither_gain [sealed] → [sealed]; M2_ratio [sealed] → [sealed]; M2_rw 558 → 590; M2_wr 1023 → 966; M3_pairs [sealed] → [sealed]; M3_wrong_hub [sealed] → [sealed]; M3_right_hub [sealed] → [sealed]; P9_testing [sealed] → [sealed]; P9_recall_tested 0.094 → 0.087; P9_recall_restudied 0.074 → 0.072; P12_quiz_learner 0.410 → 0.396; P12_quiz_item 0.012 → 0.019; P12_self_learner 0.386 → 0.371; P12_self_item [sealed] → [sealed]; P2_achievement [sealed] → [sealed]; P2_self_concept [sealed] → [sealed]; P8_pre_post [sealed] → [sealed]; P8_pre_gain [sealed] → [sealed]; P5_rich_pt [sealed] → [sealed]; P5_rich_p [sealed] → [sealed]; P5_rich_t [sealed] → [sealed]; P6_support [sealed] → [sealed]; P1_share [sealed] → [sealed]; P1_gain [sealed] → [sealed]; P5_item_repeat [sealed] → [sealed]; P5_item_pairs 858933 → 876407; P7_item_adv_0_1 0.078 → 0.077; P7_item_adv_3 0.019 → 0.015; P7_item_ratio [sealed] → [sealed]; P7_level_gain_1 [sealed] → [sealed]; P7_level_gain_21 [sealed] → [sealed]; P7_level_ratio [sealed] → [sealed]; P10_spurt [sealed] → [sealed]; P10_events 873 → 781; P10_var_ratio [sealed] → [sealed]; P10_var_events 701 → 655; P11_between [sealed] → [sealed]; P11_within [sealed] → [sealed]; P11_ratio [sealed] → [sealed]; T1_dip_share [sealed] → [sealed]; T1_pass_share [sealed] → [sealed]; T1_events 721 → 664; C4_bottom [sealed] → [sealed]; C4_top [sealed] → [sealed]; C4_gap [sealed] → [sealed]; D1_trap [sealed] → [sealed]; D1_interactivity [sealed] → [sealed]; D1_mc [sealed] → [sealed]; Z3_r_correct [sealed] → [sealed]; Z3_r_with_help [sealed] → [sealed]; Z3_increase [sealed] → [sealed]; Z3_r_hint_rate [sealed] → [sealed]; G1_map [sealed] → [sealed]; G1_pap [sealed] → [sealed]; G1_pav [sealed] → [sealed]; G2_share [sealed] → [sealed]; G2_heavy [sealed] → [sealed]; G2_partial [sealed] → [sealed]; G3_pap [sealed] → [sealed]; G3_value [sealed] → [sealed]; G4_skip [sealed] → [sealed]; G4_wa [sealed] → [sealed]; G4_map [sealed] → [sealed]; H1_bottom [sealed] → [sealed]; H1_top [sealed] → [sealed]; S1_harvesters [sealed] → 0.030; careless_share 0.001 → 0.001; harvest_share 0.007 → 0.008; G1R_map 0.309 → 0.273; G1R_pap 0.029 → 0.002; G1R_pav [sealed] → [sealed]; KPbT_strong [sealed] → [sealed]; KPbT_weak_e [sealed] → [sealed]; KPbT_weak_n [sealed] → [sealed]; M4_density [sealed] → [sealed]; M4_reciprocity [sealed] → [sealed]; M4_downhill [sealed] → [sealed]; M4_ties 1655 → 1661; M4N_named_mean [sealed] → [sealed]; M4N_named_sd 1.811 → 1.863; M4N_named_none 0.196 → 0.168; M4N_reciprocity 0.583 → 0.638; M4N_null_reciprocity 0.698 → 0.718; M4N_named_max 8 → 12; M4N_skew_mean 0.447 → 0.444; M4N_skew_pos 1.000 → 0.900; M4N_in_sd 1.747 → 1.813; M4N_never_named 0.132 → 0.122; M4N_share_q 0.125 → 0.120; M4N_share_named_mean 2.436 → 2.470; M4N_share_named_sd 1.187 → 1.195; M4N_share_named_none 0.056 → 0.050; M4N_share_reciprocity [sealed] → [sealed]; M4N_share_null_reciprocity [sealed] → [sealed]; TK_trap [sealed] → [sealed]; TK_other [sealed] → [sealed]; PH_intrusive [sealed] → [sealed]; PH_supportive [sealed] → [sealed]; B2r_teacher [sealed] → [sealed]; B2r_peer [sealed] → [sealed]; B1_test [sealed] → [sealed]; B1_map [sealed] → [sealed]; B2_teacher [sealed] → [sealed]; B2_peer [sealed] → -0.198; bel_mean 0.539 → 0.539; ident_sd 1.037 → 1.036; A1_partial 0.716 → 0.721; R1_low_share 0.721 → 0.711; R1_protest_share [sealed] → [sealed]; R1_protesters [sealed] → [sealed]; R1_misfit_d [sealed] → nan; LA_diff [sealed] → [sealed]; LA_r [sealed] → [sealed]; LA_r_raw [sealed] → [sealed]; LB_recognition [sealed] → [sealed]; LB_recall 0.288 → 0.277; LB_ratio 1.832 → 1.881; LB_known [sealed] → [sealed]; LB_recall_conway [sealed] → [sealed]; LB_ratio_k [sealed] → [sealed]; LC_rho [sealed] → [sealed]; LC_diff_level0 [sealed] → [sealed]; LC_diff_level1 [sealed] → [sealed]; LC_diff_level2 [sealed] → [sealed]; LF_rt [sealed] → [sealed]; LF_n 790 → 815; AT1_d [sealed] → [sealed]; AT2_r [sealed] → [sealed]; AT3_quit [sealed] → [sealed]; AT3_beta [sealed] → [sealed]; AT4_r [sealed] → [sealed]; quit_day_share [sealed] → [sealed]; fail_ability_share [sealed] → [sealed]; KPa_diff [sealed] → [sealed]; KPa_intuitive [sealed] → [sealed]; KPb_strong [sealed] → [sealed]; KPb_weak_e [sealed] → [sealed]; KPb_weak_n [sealed] → [sealed]; KPc_l1 [sealed] → [sealed]; KPc_ratio [sealed] → [sealed]; KPg_gap [sealed] → [sealed]; SL1_err [sealed] → [sealed]; SL1_n 25194 → 28331; C4t_bottom [sealed] → [sealed]; C4t_top [sealed] → [sealed]; C4t_gap 0.004 → -0.001; C4m_bottom 0.551 → 0.564; C4m_top 0.689 → 0.672; C4m_gap 0.138 → 0.108; C4S_bottom 0.327 → 0.346; C4S_top 0.534 → 0.508; C4S_gap 0.207 → 0.162; EE1_attraction_by_decile [0.677, 0.624, 0.586, 0.536, 0.502, 0.421, 0.362, 0.322, 0.256, 0.154] → [0.670, 0.597, 0.592, 0.584, 0.517, 0.512, 0.422, 0.353, 0.278, 0.181]; EE1_least_by_decile [0.070, 0.066, 0.071, 0.069, 0.061, 0.051, 0.042, 0.034, 0.018, 0.006] → [0.073, 0.081, 0.077, 0.071, 0.062, 0.050, 0.045, 0.038, 0.022, 0.011]; EE1_top_over_bottom 0.228 → 0.270; EE2_S_by_third [0.732, 0.717, 0.777] → [0.708, 0.738, 0.767]; EE3_correct 1.362 → 1.642; EE3_popular -1.048 → -1.114; EE3_other [sealed] → [sealed]; RG1_bottom_share [sealed] → [sealed]; RG_rate [sealed] → [sealed]; NWa_r [sealed] → [sealed]; NWa_hits [sealed] → [sealed]; NWi_wicked [sealed] → [sealed]; NWi_structured 1.016 → 0.409; NWc_gap_sd 0.170 → -0.011; NWc_find_present 0.282 → 0.053; NWc_find_absent 0.285 → 0.054; NWc_ratio_all 0.991 → 0.987; NWc_ratio_top 1.091 → 1.010; NWh_wicked_early 0.014 → 0.013; NWh_wicked_late -0.007 → -0.006; NWh_flat_early 0.018 → 0.022; NWh_flat_late 0.000 → -0.002; SIG_retest_r 0.956 → 0.957; SIG_slope_start_r 0.235 → 0.246; SIG_routine 0.331 → 0.305; SIG_far 0.038 → 0.035.

### Implementation audit and adoption of INSTR_2C (2026-10-31; `reviews/2026-10-31-2c-implementation-audit.md`)

The audit read Bao & Redish's Table 1 itself: FCI_FM matches it question by question (keyed / lures / null 1/3/1,
2/2/1, 1/2/2, 2/3/0, 1/3/1; blind split .28 / .52 / .20), recognition goes to the expert set as their model scoring
does, the code implements each of the twelve registered choices as written, and none was resolved toward KP-b/c
without a source argument (KP-a moves against the hypothesis; RF1's parity-by-position departs from the plan
review on a sound argument and moves RF1 away from its band). Gating verified: 48 statistics move, all predicted.
Corrections to the disclosure: (1) `kp_end` reads KP-a's arms on the same branch before KPbT and KP-c, so their
2c values include about ±.02 of stream shift, against moves of .06–.09; the conclusion stands. (2) P4's 2c value
(.526) is a hybrid: with COMPOSITE_CR = 1 P4's 2c change is moot, so it is not quoted for the adopted setup.
Changes applied: a per-question test of FCI_FM against Table 1 (checks.py); INSTR_2C = 1 adopted. Still owed: a
seed-0 run with both switches on (after COMPOSITE_CR is decided), and a harness-level gating test.
**Seed-0 consequence, disclosed:** KP-b and KP-c pass on seed 0 (V6C 1 → 3 of 4); KP-a fails (KPa_diff < 0). KP-b
was decided "fails" earlier today on seeds 1–4 under the pre-2c instrument; it is decided again on seeds 1–4
after the batched re-baseline, and that decision stands whichever way it goes.

### COMPOSITE_CR: decision rule, written before the attribution results are read (2026-10-31)

The audit confirms the bug (a science composite took recognition from a maths component, and composites were
multiple choice 60% of the time) and that the whole-run re-draw is downstream divergence, not avoidable at the fix
site. Rule: the fix is adopted on code grounds whatever P9 does; a plumbing check is never a reason to keep a bug.
Attribution: paired wind-tunnel runs, seeds 10–13 (outside the test seeds), fix off and on. If P9_testing's mean
with the fix is below its plumbing floor (.20) while it is at or above it without, the fix is reported as moving
P9 out, and P9's harness is examined for reading composite items (if it does, the plumbing pass rested on the bug,
and P9 goes to a measurement check under the correction rule); otherwise any seed-0 failure is noise. Other
statistics: paired mean differences over the four seeds are reported with their seed SD; none is used to decide.

### COMPOSITE_CR attribution: result (2026-10-31; wind tunnel, seeds 10–13, fix off / on)

P9_testing .273 / .258 / .108 / .241 (mean .220) off; .271 / .293 / .244 / .151 (mean .240) on. The mean with the
fix is above the .20 floor, so under the rule above the seed-0 plumbing failure is noise: plumbing fails on one
seed in four either way (seed 12 off, seed 13 on). P9 is noisy at N = 500 (seed SD ≈ .07). Paired mean
differences (on − off) for the other statistics read: P2_achievement −.002, KPbT_strong −.006, LB_ratio_k −.020,
G1R_map [sealed], P8_pre_gain −[sealed]; the emergent verdict 1–2 of 10 off, 2 of 10 on. The INSTR_2C default changed
between seeds 12 and 13 of this batch (recorded in each output's `switches`); each pair is internally
consistent and P9 does not depend on INSTR_2C. **COMPOSITE_CR = 1 is adopted** on code grounds; the default is
flipped once the running exploration batch (fan ablation step 0b) ends, then the batched re-baseline
(step 3, 2c, composite fix; `*-prestep3` kept) runs.

## Motivation bound to attainment (2026-10-31; exploration, seed 0, N = 500, start of year 2)

Prompted by the fan ablation (effort carries most of P8b's remaining fan): r(effort, pre-test) .654, r(effort,
true level) .548, r(value, pre-test) .811. The literature's motivation–achievement correlations are much lower
(task value or interest about .2–.35, self-concept about .4–.5, engagement about .27; to be verified in a
literature check before any target is set). The same coupling appears in G1 (goals bound to attainment) and the
fan. Diagnosis to test, not yet a finding: the model's motivational state has become a near-copy of attainment,
one quantity doing several jobs (the panel's "maturity monism", on the motivational side). No change made.

## KP-b's arms are teaching modes (2026-10-31; K24)

Bao & Redish's strong arm was small-group guided-discovery, cognitive-conflict Tutorials; the comparison arm was a
TA solving problems at the board. The model's arms differ by whether the teacher knows the misconception. So KP-b
tests the wrong cause in the model, and a pass under the current arms (as on seed 0 with INSTR_2C) would be a pass
for the wrong reason. KP-b's verdict is reported as before but flagged "arm construct mismatch" until queue 4g's
stage 2 gives the arms their source's difference; this flag was added before the batched re-baseline's results.

## Batched re-baseline (step 3, 2c, composite fix): result (2026-10-31)

`a working note not in this repository`: wind-tunnel seeds 0–4, full seeds 0–8, all with INSTR_2C = 1 and COMPOSITE_CR = 1
(recorded per output); old runs `*-prestep3`; new reference. **Decided on full seeds 1–4 (means; in band):**
- KP-b: KPb_before .762 (4/4), KPbT_strong .582 (4/4), weak_e .509 (4/4), weak_n .467 (4/4): **every statistic in
  band on every seed, but not credited**: the arms are a construct mismatch (K24; flagged before these results):
  the source's arms differ by teaching mode, the model's by teacher knowledge. What the result does show: with
  the FCI's own instrument, the model's model-state densities fall in the source's ranges. The arm comparison
  is decided again when queue 4g gives the arms their source's difference.
- KP-c: l1 .747, ratio 3.53 (4/4): passes. Same instrument; no arm question (it pools learners).
- KP-a: KPa_diff −.080 (0/4; in doubt since the target corrections). Its school arm is open-ended and its
  everyday arm five-option, so the format gap now runs against the framing effect.
- G1R (map .266, pap .002, pav −.361), LB_ratio_k 1.264, P8 (pre_post .898, pre_gain .313): **fail**, as before
  (step 3 and 2c do not touch them).
- Emergent verdict 3 of 10 on seven seeds, 2 of 10 on two (was 3 / 1).
Consolidation ablations (queue 3) run on this base next.

## Consolidation ablations on the batched base: result (2026-10-31; `out/consolidate/REPORT.md`)

19 ablations × seeds 0–1 at full size, base seeds 0–4 (old runs `*-prestep3`). Counted patterns: diagnostic 3,
weak 25, insensitive 8, out of reach 22. **Pruning candidate** by the registered rule (supports nothing, loses
nothing on either seed): `no_task_class` (task-class knowledge growth); removing it also gains P5 from absent.
**Gained from absent** (a mechanism whose removal turns a failing pattern into a pass on both seeds): G4 by
`no_belonging` (belonging and identity effects), AT2 by `no_misconceptions`, `no_known` and `no_belonging`, P5 by
`no_task_class`, RG1 by `space_off`, `no_forgetting`, `no_span`, EE2 by `no_elimination`. KP-b is diagnostic
(depends on 8 mechanisms, among them `no_teacher_refute`, the arm cause K24 calls wrong). These are clues, not
decisions: removing a mechanism is decided by a registration, with its own review.

### Motivation coupling traced (2026-10-31; exploration, seed 0, N = 500; `coupling_trace.py`, `out/COUPLING-TRACE.md`)

Cause: value's only steady input is `value += RHO_VALUE(beta − value)` (world.py ~1581), and beta is a 10-week
moving average of class-relative practice accuracy, so value copies attainment (r with level −.02 on day 0, .43
by week 9, .73 at the end of year 1; .79 / .65 for value / effort at the start of year 2). A second feed: EXT_VAL,
−.01 per failure blamed on an outside cause, accumulating without decay. The test's effort term adds about .04–.06.
The reverse path is small (value frozen at its day-0 draw but still acting on learning: r .11 after a year, near
K25). Only an arm combining a non-attainment trait, no value effect on learning and EXT_VAL off reaches K25's band
(.25). G1R and G4 move in no arm: goals have their own attainment feed (GOAL_FAIL). Order (value ≥ beta > effort)
breaks K25's self-concept > effort ≈ value. Diagnosis confirmed: value is a second self-concept.

## v8e: sources of value — registration (2026-10-31, before any seed 1–4 run)

Draft `reviews/2026-10-31-v8e-r2-draft-registration.md` (r1 kept), review `reviews/2026-10-31-v8e-review.md` (r1 BLOCK; r2
PASS WITH CHANGES, every change applied here). This section rules where it differs from the draft. Code: `world.py`
switches `V8E` and `EXT_TRANSIENT` (both default 0), `value_update()` (the one place value relaxes), `perceived_support()`,
`v8e_c()`; `patterns.v8e_stats()` and `V8E_G3_value_readout` (V8E_* keys, reported for every run, base included).

**Mechanism** (QUEUE 4c-m). With V8E, value relaxes at RHO_VALUE a week toward
V* = SIG0 [w_B z(beta) + w_P c(φ_u) z(P) + w_I c(φ_I) I], w_I = √(1 − w_B² − w_P²), instead of toward beta. I is an
interest state per learner and domain (starts at the day-0 draw; AR(1) φ_I, innovations .3 general + .5 domain, stream
seed + 7760; ≈ 14 weeks of memory, so value, its low-pass, keeps .3–.4 a year). P = tsup + u is perceived learning support
(u AR(1) φ_u, stream seed + 7761; SD from tsup's realised class variance so ICC(P) = .21 at day 0). value_update runs before
weekly_belonging, so P reads last week's tsup. c(f) keeps each part's stationary SD (value's SD stays at its day-0 SD).
With EXT_TRANSIENT, EXT_VAL's hits are given back at 1 − EXT_RETAIN a school day and value relaxes without them.
Scope: base runs; V8E with adolescence raises (TV_W would count support twice).

**Constants.**
| Constant | Value | Source or target |
|---|---|---|
| φ_u | .975 / school week | Lazarides et al. 2019 Table 2: within-class support G5 → G6 r .41 (.41^(1/36)) |
| ICC(P) | .21 at day 0 | Lazarides 2019 Table 1, ICC1 of perceived teacher (learning) support, start of grade 5 |
| w_P | **.44** (fitted) | within-class r(P, value) .18–.29, P read at α .90, value at α .70 (the source's interest α .66/.74) |
| w_B | **.13** (fitted) | K25 ach → value .09–.14 (Garon-Carrier 2016 Fig. 2; Vu 2024) |
| φ_I | **.86** (fitted) | K25 value stability .31–.42 (Garon-Carrier latent AR .31/.42; harness zero-order r, ≈ +.02) |
| EXT_RETAIN | .7 / school day | **placeholder, no source** (see EXT_VAL) |
| SIG0, .3/.5, RHO_VALUE, EXT_VAL | existing | unchanged |

**Calibration record** (seed 0, N = 1,500, `v8e_explore.py --r2 --norm --extdecay --icc .21 --phiu .975`, the lean loop:
no harness, nothing counted computed; `reviews/v8e-calc/*-n1500.json`).
1. w_P at w_B .10, φ_I .93: w_P .35 / .40 / .45 / .50 / .55 → r(P, value) within .183 / .213 / .237 / .271 / .304; linear fit
   reaches .235 at .439 → **w_P .44**.
2. At w_P .45, w_B {.05, .10, .15, .20} × φ_I {.86, .88, .90, .92} (grid moved below the draft's .92–.95 before it ran,
   because step 1 gave stability .47 at φ_I .93). ach → value: linear surface (residual SD .013); stability: quadratic
   (residual .001). **Stability has a floor near .38**: P (sourced φ_u .975, fixed class warmth) is steady. The loss
   minimum sits at φ_I's lower edge (.85, stability .385), so **the draft's failure rule "a constant at a range edge" fires
   literally**, although both targets are in band for every φ_I in .85–.88. Resolution, decided on the calibration
   statistics only and **flagged for the reviewer's ruling before any seed 1–4 run**: **φ_I .86** (one step inside the
   edge), **w_B .13** (ach → value surface at .115). Stability's lower band (.31–.37) is out of reach; it sits at .38–.39.
3. Confirm at (.44, .13, .86): within r(P, value) .241, ach → value .102, stability .383, SD(value) .595 (all in band);
   reported: ICC(P) .27 at the end of year 1 and at the start of year 2 (against .21 at day 0), r(P, pre) .19.

**EXT_VAL.** Neither its .01 nor its permanence in base has a source; v8e swaps one unsourced persistence for another. The
qualitative reason for transience: K4 routes blame for failure through anger, an emotion state (K4 1.1–1.2, design), and
K9 (AF3) has achievement emotions as states that decay; the base's version accumulates into an attainment-graded offset
(r1 A2: at w_B = 0 it alone sets ach → value at .25). EXT_RETAIN .7 makes the outstanding sum ≈ 1/30 of base: in effect it
removes EXT_VAL. **EXT-only arm** (V8E 0, EXT_TRANSIENT 1) runs beside v8e on seeds 1–4 with the same no-harm table and is
reported; it separates the level shift (value's mean at the start of year 2: base −.46, EXT-only −.13, v8e ≈ 0; seed 0, N = 500)
from the decoupling.

**Counted tests** (seeds 1–4, full size; each passes on ≥ 3 of 4 seeds).
- **C1. G3_value** (registered): band −.35 to −.12; base seeds 1–4 −.346 (SD .014), 2/4. Predicted −.06 to −.20: value's
  SD falls 1.07 → ≈ .59 and its attainment link goes, so it may pass through the band and leave it at −.12.
  `V8E_G3_value_readout` (value at α .89, Baker's self-report) reported beside it.
- **C2. `V8E_C2_class_support`**: across classes, standardised β of class-mean P after week 1 on the class-mean change of
  maths value from day 0 to day 179, given the day-0 class mean. Source: Lazarides 2019 Table 5, Model 3, between level,
  β .46, **SE .15 → band .16–.76**. That β is a doubly latent partial controlling class interest in grade 5 (−.34) and
  enthusiasm (.29), from 47 classrooms (42 teachers); the model has no enthusiasm. `V8E_C2_ach_controlled` (adding the
  class-mean day-0 test, as Lazarides' Appendix B controlled class achievement; class-mean P carries h-sorted ae) is
  reported. **Leak, disclosed:** the r1/r2 explorations printed cohort and within-class r(P, value), ICC(P) and ICC(value),
  from which the between-class r(P, value) at start y2 is derivable (≈ .77–.79 at w_P .45, rough; review). C2 sits close to
  that proxy, so it is expected at or above .76: the leak can only push toward failure. Predicted .55–.85. Base predicted
  near 0 (class means of value barely move): the null fails.
- Spent, reported only (V8E_* keys): r(value, pre) cohort and within, value → ach, ach → value, stability, r(β, pre),
  r(effort, pre), the order, r(P, value), r(P, pre) (back door: tsup's ae carries attainment; base r(tsup, pre) .20, v8e
  .12–.19), ICC(P) at day 0, end of year 1 and start of year 2 (against .21; .28 by y2 on seed 0), ICC(value),
  r(value, beta). No K27 statistic is computable.

**Adoption** (PROCESS §10 as ruled). Adopt iff the calibration record above holds (targets met, no constant at a range
edge, SD(value) .50–.70), C1 and C2 pass, and no carried pattern is harmed. Carried (base passes ≥ 3 of seeds 0–4): AT3,
AT4, AT5 (3/5), B2r, C4, EE1, EE3, **G2 (3/5: seeds 0, 1, 4; checked)**, IL3, KP-c, KP-g, LA, LF, N1, N2, NW-h, P1, P3,
P11, P13, PS4, S1, SL1, TF, TG, TK. Harm: ≤ 2 of 5 seeds, or an edge-sitting statistic of a carried pattern moved more
than two base SDs toward its edge: G2_share (seeds 0–4 mean [sealed], SD [sealed]; band ≤ [sealed]), G2_partial (−[sealed], SD [sealed]; ≤
−[sealed]), AT5_d ([sealed], SD [sealed]; ≥ −[sealed]). Failing patterns are reported, never vetoes: P2 (achievement predicted +.02 to +.05),
G1R, G4, P8, B1, W1, H1, G3_pap's pattern share. Level panel reported (post mean, P13, C4S, KP-b/c, T1, LB_ratio_k).
Excluded as before: M1–M3, EE2, SP1, LD, LE, P6, P9, C4m; KPa_diff, T1_pass_share, M4_downhill, M4_reciprocity, PS1, PS2.

**Falsified if:** (1) at full size ach → value > .14 with w_B = 0; (2) C2 fails; (3) `V8E_r_beta_pre` (true score) falls,
paired over seeds 1–4, by more than **3 base SDs** (SDs from the base re-run's seeds 0–4); (4) G1R, G4_skip or B1_test move
more than two base SDs. If C2 passes and P2_achievement rises, P2's maths–verbal separation rested on value copying each
domain's attainment: queued for system diagnosis.

**Run order.** (i) Base re-run, seeds 0–4 full size, V8E = EXT_TRANSIENT = 0, with the new harness (code frozen; old files
kept as `*-prev8e`); (ii) v8e (V8E = EXT_TRANSIENT = 1) and EXT-only on seeds 1–4 (seed 0 also run for the no-harm
table); (iii) verdict string `v8e: w_P .. w_B .. φ_I .. | C1 .. (k/4) C2 .. (k/4) | harmed: .. | P2 Δ .. SD | ADOPT /
NOT ADOPT`, written here before anything else.

**Implementation checks** (`checks.py`: 41 tests OK. New class V8E: switches default off and add no state; the off path is the base update bit for
bit; value relaxes only in value_update; switching V8E on leaves the world's streams untouched through the first weekly
update, and its streams are seed + 7760 / 7761; ICC(P) = .21 by construction; bounds; c(f) by simulation within 2% (1%
registered; sampling SE ≈ .007); EXT hits decay at EXT_RETAIN; V8E with adolescence raises. **Switch-off regression**
(SLOW): `patterns.py` at N = 500, seed 0, both switches off, reproduces `out/patterns-v7k-ee-wt500-base-seed0.json` exactly
on every key but seconds, version and the V8E_* statistics (its output deleted). **Restatement:** `v8e_explore.py --impl`
(world.py's code) against the monkeypatched script at the final constants (N = 500, seed 0): all 27 reported statistics
identical, so the tsup-before-belonging order and the EXT give-back point were ported exactly. No V8E run beyond that
smoke test; no counted statistic computed).

### Ruling on the range-edge rule (2026-10-31; before any seed 1–4 run)

The registered adoption rule requires "no constant at a range edge". It fires: the loss minimum is at φ_I's lower
edge, because perceived support (sourced φ_u .975, fixed class warmth) puts a floor of about .38 under value's
yearly stability, the top of K25's .3–.4. The rule is applied as written: **v8e is not adoptable as registered**,
whatever C1, C2 and the no-harm table show. The planned runs go ahead as information, declared now, because they
show whether a second version is worth registering: if C1 and C2 pass and nothing carried is harmed, v8e2 would
re-derive support's share of value (or the stability target's source) so that no constant sits at an edge; if they
fail, the mechanism class is in doubt. Run order as registered; verdict string reports "NOT ADOPTABLE (range edge)".

### v8e: result (2026-10-31; full size, seeds 1–4 counted, base re-run seeds 0–4, `a working note not in this repository`)

`v8e: w_P .44 w_B .13 φ_I .86 | C1 −.129 (2/4) C2 .699 (3/4) | harmed: EE1, C4 (v5a, v7c), LA, G2, N2, AT4 (v6b,
v7j), PS4, NW-h | P2_achievement +.060 (4.0 SD) | NOT ADOPTED (range edge; C1 fails; falsifier 3 fires)`.
- C1 G3_value −.129 (−.110, −.118, −.152, −.136; band −.35 to −.12): fails, as predicted possible (passes through the
  band). C2 class support → value change .699 (.671, .686, .762, .678; band .16–.76): passes 3/4.
- Falsifier 3 fires: r(β, pre) [sealed] → [sealed] (−[sealed] base SDs). Falsifier 4 does not (G1R, G4_skip, B1 move < 2 SDs).
- Harm (carried, ≤ 2 of 5): EE1 0/5, C4 0/5 (both versions), LA 0/5, G2, N2, AT4, PS4, NW-h 2/5. EXT-only harms only
  AT5 (2/5) and leaves the coupling (r(value, pre) .68).
- Reported (not counted): r(value, pre) [sealed] → [sealed] (into K25's band); ach → value [sealed] → [sealed]; P8_pre_gain [sealed] →
  [sealed] (into its band on all four seeds; P8_pre_post [sealed] unchanged); P5 gained 5/5; P2_achievement [sealed] → [sealed],
  P2_self_concept −.189 → +.286; emergent verdict 4–5 of 10 (base 3).
**Reading.** Decoupling value from attainment does what the diagnosis said it would for the fan (P8b) and the
coupling itself, and costs eight carried patterns, three of them entirely (C4, LA, EE1). Those patterns relied on value
copying attainment: the next system question is why (queue 4c-m3), before any v8e2.

### Why C4, LA and EE1 needed value to copy attainment (2026-10-31; exploration, seed 0; `v8e_trace.py`, `out/V8E-TRACE.md`)

A shadow of the base's coupled value fed into one consumer at a time (V8E = 1; the all-arm reproduces base, the
none-arm reproduces v8e seed 0 exactly). No arm passes P8b with any of C4, LA, EE1 or G2: the lost passes and the
fan come from the same links. **C4** rests on practice effort's guess floor: low-value learners' guesses (25.6% of
bottom-third errors in base, 10.5% under v8e) cannot be misconception errors; the misconception share among other
errors is unchanged (.775 / .781). **LA** is a spread effect (MC − CR unchanged; pooled SD .252 → .200), restored by
practice and test effort together. **EE1** rests on value's reach into learning (practice effort, or RATE_V, an
unsourced v1 addition; K25: value → achievement ≈ 0). G2_partial needs the sourced gaming link. **Theory:** under
expectancy-value theory expectancy predicts performance and value predicts choice and persistence; the model has
value driving effort, guessing and learning rate and no choice or persistence, and beta (self-concept, r with pre
.72–.77 against K25's .35–.50) driving only attribution confidence. Next: v8e2 rewires by theory (queue 4c-m4).

## C4, LA and EE1: blind target and harness review, applied (2026-11-01; before any v8e2 run)

Independent review blind to every v8e/v8e2 result and trace (`reviews/2026-10-31-c4-la-ee1-target-review.md`),
on target-validity grounds only, as the v8e2 review and closure ruling require. Applied under the correction rule
(applies from now on; earlier verdicts stand):
- **C4: levels IN DOUBT, gap stands.** Eedi's per-third S = 1 − 3·(least-chosen share) is biased upward when the
  two lesser distractors are near-equal (+.04 to +.15 over 30–200 errors); C4S_bottom and C4S_top go to doubt
  (targets.py), C4S_gap stays counted. To do: recompute Eedi M4 from aggregates with an even/odd holdout and
  recentre the bands; form thirds 30/40/30 by observed leave-one-out accuracy (harness change, to register);
  line 1278's claim that the model's C4S ranges are Eedi's is wrong.
- **LA: band CORRECTED** LA_diff [sealed]–[sealed] → [sealed]–[sealed] (stem-equivalent items, Breuer 2023 Table 3, d_av [sealed]); LA_r ≥ [sealed]
  stands. Undisclosed harness deviation: 40 items against the registered 20 (raises d); to be restored.
- **EE1: band STANDS; harness to CORRECT** to Eedi M2 (deciles by leave-one-out observed accuracy; popular option
  picked on a holdout half of learners).
The harness changes (C4 thirds, LA 20 items, EE1 deciles and holdout) go in before the v8e2 base re-run, so base and
candidate share them. v8e2's verdict is reported under the old and the new carried lists.

## Harness fixes HARNESS_1101 and C4's recentred bands (2026-11-01; reviewed: ACCEPT WITH CHANGES, applied as below)

Implemented behind `patterns.HARNESS_1101` (0 reproduces the base exactly; checks pass): C4S thirds as Eedi's deciles
1–3 / 4–7 / 8–10 by leave-one-out observed accuracy in the error's domain (adds C4S_middle); LA on the registered 20
items; EE1 by Eedi M2 (deciles by leave-one-out accuracy; popular option picked on a holdout half, own stream).
Eedi M4 recomputed with an even/odd holdout (`eedi_m4_holdout.py`, `out/EEDI-M4-HOLDOUT.md`, aggregates only;
synthetic floor failed, bracket floor amended before reading the data and holds: the holdout and the odd-half
in-sample estimate bracket the population S). Bracket per third: bottom [.254, .313], top [.565, .631], gap .310–.318.
**Proposed bands, by a rule fixed before comparison with the model:** keep the registered widths (bottom .20–.40,
top .50–.75, gap ≥ .15, set around M4 as published .300 / .615) and move each centre by (bracket midpoint − published
value): bottom −.016, top −.017 → **C4S_bottom .18–.38, C4S_top .48–.73, C4S_gap ≥ .15 (unchanged)**. Disclosed: the
model at seed 0, N = 500 with HARNESS_1101 = 1 gives .248 / .540 / gap .292, inside the old and the proposed bands
alike, so the shift decides nothing on seed [sealed] With the switch on: LA_diff [sealed] → [sealed] (still outside [sealed]–[sealed]), EE1
top/bottom .261 → .225 (band ≤ .33), no verdict changes.

### C4 bands: review outcome and what was applied (2026-11-01; `reviews/2026-11-01-c4-bands-review.md`)

The bracket floor carries a ±.03 tolerance; the published full-sample M4 (.300 / .615) is the tighter upper end. The
"fixed before comparison with the model" claim is withdrawn (seed-0 model values were in the same commit); the bands
are fixed before any v8e2 run. The midpoint was a weak centre (in the synthetic check the true S sat within .05 of the
holdout, well below the in-sample estimate), so **the bands span the bracket: C4S_bottom .15–.41, C4S_top .45–.77,
C4S_gap ≥ .15**, and C4S_bottom/top leave doubt. Correction rule: prompted by v8e's loss of C4; applies from now on;
earlier verdicts stand. **Defect fixed under HARNESS_1101:** guesses never set `miserr`, so (3m − 1)/2 pushed C4S_bottom
down by about g/2 (≈ .13 at base's 25.6% guess share) and inflated the gap; a wrong guess now counts toward the
misconception option at its expected 1/3 (attempt logs `guess`; no draw or output changes with the switch off).
Seed 0, N = 500, HARNESS_1101 = 1 with the guess fix (disclosed; switch-off reproduction re-checked exactly): C4S_bottom
.486, middle .604, top .612, gap .126 (n by third 7,927 / 8,418 / 2,618); EE1 top/bottom .225. Against the spanned bands
the bottom third is too systematic and the gap too small: measured as Eedi measured, C4 fails on seed 0, which agrees
with the v8e trace (C4's base pass rested on guesses diluting the bottom third). A mechanism question, not a target one.

## v8e2: registration (before any seed 1–4 run)

Drafts `reviews/2026-10-31-v8e2-draft-registration.md` (r1) and `reviews/2026-10-31-v8e2-r2-draft-registration.md` (r2);
review and re-review `reviews/2026-10-31-v8e2-review.md` (PASS WITH CHANGES twice; every item applied here). This section
rules where it differs from the drafts. Brief: `reviews/2026-10-31-v8e2-closure-ruling.md`. Code: `world.py` switch `V8E2`
(default 0; one switch), `patterns.v8e2_stats()`, the old-harness `*_h0` keys, `a working note not in this repository` (not run).

**The change** (one model change under the ruling: decoupled value, EVT-rewired consumers, every SC constant re-fitted).
x̂ = x / its current cohort SD (weights are per actual SD).
- Self-concept: SC_V7W's code path with V8E2's own constants (stream seed + 7720): zs = λ z_class + (1 − λ) z_cohort;
  residual √φ g + √ψ b_group + √(1 − φ − ψ) u, AR(1) at exp(−1/τ); β += ρ_S[S(zs + σR) − β] − SAρ_S(far − own) + SCρ_S(near − own).
- Value (value_update → v8e2_value_update only): value relaxes at RHO_VALUE toward SIG0[w_B z(β) + w_Pc z(P̄_class) +
  w_Pu c(φ_u) z(P − P̄_class) + w_I c(φ_I) I] (v8e's I, P, φ_u .975, ICC .21; streams seed + 7760/7761). Support's class part
  (permanent warmth: v8e's stability floor) is fitted to C2, the within part to within r(P, value). EXT_VAL's value hit off.
- EVT: practice τ = a_S β̂ + a_V v̂ (`V8E2_AV`, its own constant, a_S/4 at calibration, held there when an arm zeroes a_S) + base terms without .5·value (accuracy and gain read τ: expectancy acts on practice
  performance directly). Low-value disengagement: the v0 floor on τ without that motive plus .5·SIG0·v̂. Low-expectancy
  disengagement: v7h's rapid guess with logit e = logit judged(p0) + k_β β̂. Test effort = b_V v̂ + .4π + incentive + noise
  (value only). RATE_V's value term removed. Optional rate × exp(.12 v̂); skip and quit logits − .15 v̂. GAME_VALUE kept.
- **Test effort and b_S, stated correctly (re-review 2).** With r(importance, success) = .00 in Penk & Richter 2017 (Table 3),
  their r .21 is success's partial weight on effort: **Penk implies b_S ≈ .21, not 0.** b_S = 0 is a modelling choice: ruling
  (a) (test τ must stop carrying β; r(β, test) − r(β, level) .08 → .01) and Penk's finding that expectancy acts on
  performance directly (indirect via effort β .03), which a test-day β term would re-import. Disclosed: b_S .05 and .12 were
  explored first (at .12, r(test effort, β̂) .34 and value → ach −.02 to −.06); with b_S = 0 the model gives r .205 against .21,
  **a chosen match, not a check**. b_V is solved for r(test effort, v̂) = .79 (gives .78–.81).

**Constants, ranges, grid steps** (an edge = within one step of a bound; bounds as r2's table): λ .20–.80/.05; σ .50–3.00/.25;
τ 12–72/4 weeks (72: two school years, the τ → ∞ regime); S .30–1.20/.03; A .05–.60/.05; C −.12–.12/.02; φ .05–.60/.05; ψ
0–.50/.05; w_B 0–.30/.02; w_Pc 0–.22/.01 (Bureau ρ .48 × √.21); w_Pu .10–.55/.03; φ_I .707–.976/.01 (.976 = .42^(1/36): I's
yearly AR ≤ the stability band's top); a_S .10–1.00/.05; k_β 0–2.0/.1. Unsourced judgement weights (counted in f): a_V/a_S
1/4, .12, .15, .15, .29. Targets (spent, calibration only; one band each): BF1, BF2 → λ; r(SC readout, pre) cohort and within
.35–.45, RE1 .08–.20, RE4 coefficient .35–.65 and r .55–.80 → σ, τ; SD(β) ±10% of base → S; DC1, DC2, DC3 far, **DC3 near ≤ .150**
→ A, C; P2-SC, DV1 → φ; DC4 → ψ; ach → value .09–.14 → w_B; C2 .46 (.16–.76) → w_Pc; within r(P, value) .18–.29 → w_Pu;
value stability .31–.42 → φ_I; **K14 RE2 .03–.13** → a_S; k_β → **r(SC readout α .85 at the start of y2, the learner's mean
logit e over y2 maths practice) .40–.55**, at the learner level as Penk's R² ≈ .22 (final check 4; never fitted on EVC5).
f = 20, t = 24. Run outputs carry every calibration row for the seeds 1–4 replication: `V8E2_kb_r_sc_mean_logit_e` and
`V8E2_sd_value` (V8E2 runs only), V8E_* (value rows, C2), V8E2_* (r(SC, pre), BF), `explore_selfconcept.py` (K14 rows).
World defaults are the calibration record below.

**Pre-checks (seed 0; `v8e2_explore.py`, `reviews/v8e2-calc/`; nothing counted).**
- Full size, the implementation (`--impl`): at w_Pc .13, φ_I .90, a_S .4: C2 .44, value stability .37, within r(P, value) .23–.25,
  ach → value .09–.12. φ_I is interior (19 steps above the lower bound, 7 below the upper).
- **RE1 (re-review 3, corrected):** r2's φ_I .90 settings gave RE1 .061 and .073, **below** the band (.08–.20), not at its edge.
  RE1 alone was then explored at interior σ, τ, λ (full size): σ 2, τ 52: .076; σ 1.5, τ 52: .109 (r(SC, pre) .47, above band);
  σ 1.75, τ 40: .119; **σ 2, τ 36: .137 with r(SC, pre) .40/.41, BF1 −.26, BF2 −.62, RE4 .50/.59, RE2 .059, SD(β) 1.28 — every
  K14/K25 calibration row in band**; λ .4 at σ 2, τ 36: .131, BF2 −.34. So RE1 is reachable at interior values; if the
  registered grid cannot reach it jointly with the other rows, the target-unreached rule fires as below.
- **Disclosed, known failures against K25:** value → ach is negative on every setting explored (r1 N 500: −.01 to −.06;
  r2 full size: −.06 to −.10; K25 5.1: ≈ 0 to ≤ .05). A measurement path (test effort reads value; value keeps .37 a year) is
  plausible but does not excuse it: real CLPMs carry test effort too. r(effort, pre) .48–.51 (K25 .25–.35): the K25 order
  fails on effort.
- Restatement: `v8e2_explore.py --impl` (world.py) and the monkeypatch (run against the pre-implementation world.py) give
  identical values on all 23 reported statistics (N 500, seed 0).
- **Implementation smoke run, disclosed:** `patterns.py` with V8E2 = 1, HARNESS_1101 = 1, N 500, seed 0 printed every registered
  statistic, read by the author: LA_diff [sealed] (h0 [sealed]), C4S_gap −[sealed] (h0 [sealed]), EE1 top/bottom [sealed] (h0 [sealed]), P8_pre_gain [sealed],
  EVC1 −.05, EVC2 .01, EVC3 −.02, EVC4 −.07, EVC5 −.49. Seed 0 is not a test seed; nothing below is decided on it. A wiring
  diagnostic (scratch, seed 0) found value does raise optional practice (r .018) but π dominates it (r .89) and a third of
  learners have a zero optional rate: **the judgement-set choice links are too small to show at N 500**.

**EV statistics are construction checks (EVC1–EVC5), never counted** (r2): value → optional (log count), the choice contrast
(β_V − β_S on optional), value → quit-day share, value → disengaged share, SC → rapid share; each given pre and the other
belief, readouts α .80/.85 (stream seed + 7790), year 2, maths. Reported for base (null), v8e2, the v8e arm and the a_S = 0 arm,
with the paired candidate − null shift. A wiring defect is one `checks.py`'s direct tests find (value lowers quitting, rate
reads no value, test effort reads no β, the set point); EVC values never stop a run. If a defect is found, the fix is recorded
here first and every seed is re-run. Predictions (conditional on calibration): EVC1 and EVC3 ≈ 0 ± .05 (links too small),
EVC4 −.05 to −.15, EVC5 −.2 to −.5 (k_β's size), EVC2 ≈ 0 to +.05.

**Harness (re-review 5).** HARNESS_1101 = 1 for base and candidate (C4S thirds by leave-one-out accuracy, guesses at 1/3;
LA 20 items, band .27–.77; EE1 by Eedi M2; C4S bands .15–.41 / .45–.77 / gap ≥ .15, `targets.py`). Each run also emits the
pre-review harness's keys as `*_h0` (C4S_bottom/top/gap, LA_diff/r, EE1), so the verdict under both carried lists needs no
second batch. Switch-off: V8E2 = 0 reproduces `out/patterns-v7k-ee-wt500-base-seed0.json` (HARNESS_1101 = 0) and
`out/patterns-v7k-ee-wt500-h1101-seed0.json` (HARNESS_1101 = 1) on every key but seconds, version, V8E*_ and *_h0 (checked).

**Carried patterns.** Formed from the base re-run on **seeds {1, 2, 3, 4, 9}** (V8E2 = 0, HARNESS_1101 = 1, frozen harness;
final check 3: seed 0 is excluded because its registered values were read in the smoke run, and 5–8 are the re-test seeds;
PROCESS §10 smoke-run rule): a pattern is carried if base passes it on ≥ 3 of 5 under the registered (HARNESS_1101) statistics and current `targets.py` bands. C4 fails on seed 0
under the new harness (C4S_bottom .49, gap .13), so it is **expected not to be carried** and then cannot veto; LA (seed 0
LA_diff [sealed] against [sealed]–[sealed]) likewise; EE1 ([sealed] ≤ [sealed]) is expected carried. The verdict is reported under both lists: the
registered one (decides) and the pre-review one (v8e's list on the *_h0 statistics). Harm: ≤ 2 of 5, or, for edge-sitting
carried patterns, a paired shift toward the edge > 2 base SDs. Failing patterns never veto.

**Adoption** (§10 with the re-review's conditions). Adopt iff:
(i) the seed-0 calibration record holds (every target reached, no fitted constant at an edge, SD(value) .50–.70); **and every
calibration row's pooled mean over seeds 1–4 lies in its band** (v7w3's precedent), DC3 near included (≤ .150);
(ii) no falsifier fires; (iii) no carried pattern is harmed (seeds {1, 2, 3, 4, 9}, both arms).
The verdict is labelled **"ADOPTED (calibration and no-harm; EVT wiring unsized)"**; no claim that EVT is validated enters README
or the model page until the queued sizing strand supplies counted tests. Predictions are conditional on the carried list: if
EE1 is carried, it is expected harmed (V8E-TRACE: no motivational route keeps it with P8b in band) and v8e2 not adopted; if
the base re-run fails EE1, the expectation is unsigned. DC3 near is expected to stay at its edge (net direction unsigned:
RATE_V's cross-domain route removed; a_S β̂_near and test effort's w_B share in value added).

**Failure rule.** Seed-0 calibration fails → "NOT ADOPTABLE (calibration)", and **seeds 1–4 still run as information** (as
under v8e's range-edge ruling).

**Falsifiers** (v8e's 3 retired). 1. ach → value > .14 with w_B = 0 (full size). 2. In the a_S = 0 arm RE2 is not below the full
model's on ≥ 3 of 4 paired seeds. [sealed] G1R, G4_skip or B1_test move > 2 base SDs. [sealed] An EVC has the wrong sign on ≥ 3 of 4 seeds
after its wiring is verified. **Only 1 and 3 have power:** 2 and 4 are near-constructed (the route and the signs are written in).

**Run order** (`a working note not in this repository`, not yet run). 0. Review of this section → SLOW checks → seed-0 calibration at full size,
recorded here with world.py's V8E2_* set to it → harness frozen. 1. Base re-run seeds 1–4 and 9, HARNESS_1101 = 1 (old files
`*-prev8e2`), base K14 rows on 1–4; carried lists both ways; EVC nulls. 2. v8e2 seeds 1–4 and 9, its K14 rows on 1–4; v8e arm
and a_S = 0 arm (V8E2_AV held at .10) on seeds 1–4. Seed 0 is calibration only. 3. Verdict `v8e2: <constants> | calibration rows pooled 1–4: k/n | DC3n .. | falsifiers .. | harmed
(registered / pre-review): .. | EVC1..5 .. | ADOPTED (calibration and no-harm; EVT wiring unsized) / NOT ADOPTED / NOT ADOPTABLE
(calibration)`, written here first. 4. **Re-test** (one, pooled, never with v7w3/v7w4 runs): only if it could change the
verdict — the seed-0 calibration held, every other calibration row replicated pooled over 1–4, no falsifier fired, no carried
pattern harmed, and the only miss is DC3 near with a pooled 1–4 mean ≤ .160. Then v8e2 on seeds 5–8 (`RETEST=1`); adopt only if
DC3 near's pooled 1–8 mean ≤ .150. No-harm is decided on seeds {1, 2, 3, 4, 9} and not re-opened by 5–8. If it fails, this setting is closed.

**Scope.** School-age bands only; λ, τ, σ and the choice links are setting parameters with K–12 values. Higher education:
direction only, sizes no evidence; TVET and workforce: no evidence; no K–12 default is used. V8E2 with adolescence raises.

### v8e2: seed-0 calibration record (2026-11-01; full size, before any seed 1–4 run; final check applied)
Procedure, disclosed: a reduced search around the pre-check point, one block at a time (SC → value → k_β) with joint
confirmation runs, not the full registered grid (the remaining constants already sat in band at interior values).
`v8e2_explore.py --impl` (world.py's code) and `explore_selfconcept.py` (OVERRIDE V8E2=1), seed 0, N 1,500; files
`reviews/v8e2-calc/impl-*-n1500.json`, `out/explore-selfconcept-v8e2-cal*-seed0.json`. Smoke rule: only the keys checked were printed.
- **k_β (final check 4), on its learner-level target only:** k_β 0 / .1 / .2 / .5 / 1.0 → r .479 / .530 / .583 / .666 / .727
  (band .40–.55, centre .475). The fit nearest the centre is **k_β = 0, at its range edge: the edge rule fires.** judged(p0)
  already carries the learner's level, so self-concept adds nothing the target asks for. **v8e2 is NOT ADOPTABLE
  (calibration)**; under the failure rule seeds 1–4 (and 9) still run as information, and no re-test can change the verdict,
  so none will be run. world.py keeps k_β = 0 (the low-expectancy route then reads judged success alone).
- φ (P2-SC, DV1): φ .30 → P2-SC .33 (above .25), DV1 .29; .20 → .256, .214; **.15 → .21, .18–.19** (both in band).
- w_B (ach → value): .13 → .067, .18 → .075–.103, .22 → .099, .26 → .127; **w_B .24** (centre .115, interpolated).
- σ, τ, λ, S as the pre-check (RE1 reached: σ 2, τ 36). Unchanged and in band: A .3, C 0, ψ .2, w_Pc .13, w_Pu .39, φ_I .90,
  a_S .4, a_V .10, b_V .65.

| Row (band) | Seed 0 | Row (band) | Seed 0 |
|---|---|---|---|
| r(SC, pre) cohort / within (.35–.45) | .40–.43 / .41–.43 | DC1 near (−.03, .10) | .056 |
| BF1 (−.10, −.35) / BF2 (−.25, −.70) | −.21 to −.24 / −.49 to −.52 | DC2 far (−.03, −.15) / gap (.04, .22) | −.079 / .135 |
| RE1 (.08–.20) latent | .12 (.109–.119 explore) | **DC3 near (≤ .150)** / far (−.25, −.05) | **.107** / −.150 |
| RE4 coef (.35–.65) / r (.55–.80) | .50 / .58–.59 | DC4 (.15–.55) | .171 |
| RE2 observed (.03–.13) | .038–.089 | DV1 (.15–.35) / P2-SC (−.05, .25) | .187 / .209 |
| SD(β) (base 1.31 ± 10%) | 1.26 | ach → value (.09–.14) | .124 (w_B .24, confirmation run) |
| C2 (.16–.76; .46) | .46 | value stability (.31–.42) | .385 |
| within r(P, value) (.18–.29) | .25 | SD(value) (.50–.70) | .58 |
| r(test effort, v̂) (.79 ± .03) | .81 | k_β's r (.40–.55) | .476 at k_β 0 (**edge**) |
Confirmation run at the final constants (explore): r(SC, pre) .43/.44, BF1 −.23, BF2 −.51, RE1 .113, RE4 .50/.57, RE2 obs .043,
SD(β) 1.26, SD(value) .58. Reported, not calibrated: value → ach −.06 to −.11 (known failure, K25 5.1); r(effort, pre) .50–.52;
r(test effort, β̂) .21–.26.
DC3 near sits at .05–.11 on seed 0 against r1/r2's expectation of the edge (the unsigned prediction stands for seeds 1–4).
Checks: fast and SLOW `checks.py` (the edge lemma now asserts the edge set is exactly {k_β}); switch-off regressions exact.

### v8e2: result (2026-11-01)

Seeds 1–4 (and 9 for base and v8e2) at full size, `a working note not in this repository`; base re-run V8E2 = 0, HARNESS_1101 = 1. Scored by
the registration above; the verdict was fixed by the seed-0 calibration (k_β at its range edge); the rest is information.

`v8e2: λ .50 σ 2.0 τ 36 S .57 A .30 C 0 φ .15 ψ .20 w_B .24 w_Pc .13 w_Pu .39 φ_I .90 a_S .40 k_β 0 (edge) a_V .10 b_V .65 |
calibration rows pooled 1–4: 22/24 (out: DC4 .145, ach → value .068) | DC3n .019 | falsifiers: 1 not run, 2 not computed as
registered, 3 fires (G1R_pav +2.2 SD) | harmed (registered / pre-review): P1, SL1, H1* / C4, EE1, LA, P1, SL1, G2* |
EVC1..5 −.049 −.030 +.013 −.076 −.165 | NOT ADOPTABLE (calibration)`
(* by the count rule only: edge-sitting, paired shift toward the edge H1_bottom [sealed], G2_partial [sealed] base SDs.)
- **Calibration rows, mean over 1–4 (seeds in band):** r(SC, pre) .408 (4/4) / within .418 (4/4); BF1 −.258 (4/4), BF2 −.596
  (2/4) (V8E2_* keys; explore y1 observed −.233 / −.502); RE1 .137 (4/4); RE4 .509 / .602 (4/4); RE2 obs .070 (4/4); SD(β) 1.279
  (4/4; band 1.31 ± 10%; base re-run's SD(β) 1.48); DC1 .010 (4/4); DC2 far −.072 (4/4), gap .082 (3/4); DC3 near .019 (4/4;
  −.044, .048, .027, .044); DC3 far −.128 (4/4); **DC4 .145 (1/4)**; DV1 .207 (4/4); P2-SC .227 (3/4); **ach → value .068 (0/4)**;
  C2 .415 (4/4); within r(P, value) .242 (4/4); value stability .373 (4/4); SD(value) .586 (4/4); r(test effort, v̂) .797 (4/4);
  k_β's r .459 (4/4). DC rows, DV1, RE rows from `explore_selfconcept.py` (year 1 observed; RE latent; RE2 observed).
- **Falsifiers.** 1: no w_B = 0 run in the batch (ach → value: base .081, v8e2 .068, v8e .072, a_S = 0 .071). 2: the a_S = 0 arm
  has no `explore_selfconcept.py` run, so K14 RE2 is absent; reported proxy V8E2_sc_to_post_given_pre_effort is below the full
  model's on 4/4 paired seeds (.074 against .083). 3: paired shifts over 1–4 in base SDs (base {1,2,3,4,9}): G1R_map −0.3,
  G1R_pap [sealed], **G1R_pav [sealed]** ([sealed] on {1,2,3,4,9}), G4_skip −[sealed], B1_test −[sealed]. Arms: v8e G1R_pav [sealed]; a_S = 0 [sealed].
- **Carried, registered** (base ≥ 3/5 on {1,2,3,4,9}; in-doubt and calibration patterns excluded): AT3, AT4, B2r, EE1, EE3, H1,
  IL3, KP-b, KP-c, KP-g, LF, N1, N2, NW-h, P1, P11, P13, P3, PS4, S1, SL1, TF, TG, TK (C4 0/5 and LA 0/5 not carried). v8e2 on
  {1,2,3,4,9}: **P1 2/5, SL1 0/5 (SL1_err [sealed] SD, edge-sitting), H1 0/5**; NW-h 4/5; rest ≥ 4/[sealed] Edge-sitting: H1_bottom
  ([sealed]), N2_bottom ([sealed]), SL1_err ([sealed]). EE1 ratio [sealed] → [sealed] (≤ [sealed]; 5/5).
- **Carried, pre-review** (v8e's list; C4, LA, EE1 on *_h0 keys at their pre-review bands): **C4 0/5, EE1 0/5, LA 0/5, P1 2/5,
  SL1 0/5, G2 2/5 (base 2/5; G2_partial edge-sitting, [sealed])**; AT5 3/5 (edge-sitting, [sealed]); rest ≥ 4/[sealed] C4S_gap_h0 [sealed] → .079,
  EE1_h0 .265 → .365, LA_diff_h0 .864 → 1.041.
- Arms on 1–4, carried patterns at ≤ 2/4: v8e AT4 1/4, N2 2/4, NW-h 2/4, PS4 1/4 (plus C4, EE1, LA, SL1, H1 as v8e2);
  a_S = 0 NW-h 1/4 (plus the same five).
- **EVC1–EVC5** (mean 1–4; null = base; paired candidate − null): EVC1 null −.046 | v8e2 −.049 (−.003) | v8e −.052 (−.007) |
  a_S = 0 −.049 (−.003). EVC2 −.042 | −.030 (+.012) | −.082 (−.040) | −.050 (−.008). EVC3 −.191 | +.013 (+.204) | −.031 (+.160) |
  +.009 (+.200). EVC4 −.200 | −.076 (+.124) | −.131 (+.069) | −.071 (+.129). EVC5 −.129 | −.165 (−.036) | −.197 (−.069) |
  −.086 (+.042). v8e2 against the registered predictions: EVC1 in (≈ 0 ± .05), EVC2 out (0 to +.05), EVC3 in, EVC4 in, EVC5 out
  (−.2 to −.5).
- **Reported, mean 1–4, base / v8e2 / v8e / a_S = 0:** r(value, pre) .724 / .333 / .270 / .322; r(β, pre) .755 / .444 / .720 /
  [sealed]; r(effort, pre) [sealed] / [sealed] / [sealed] / [sealed]; P8_pre_gain [sealed] / −[sealed] / [sealed] / −[sealed] (in band 0 / 4 / 4 / 4 of 4);
  P5 0/4 / 4/4 / 4/4 / 4/4; G1R 0/4 throughout (pav −[sealed] / −[sealed] / −[sealed] / −[sealed]); G4_skip −[sealed] / −[sealed] / −[sealed] / −[sealed]
  (G4 0/4 / 0/4 / 1/4 / 0/4); emergent verdict 3.00 / 3.25 / 4.25 / 3.75 of 10 (v8e2 seed 9: 4; base seed 9: 3).
**Reading (coordinator, 2026-11-01).** Spot-checked against the run files (P8_pre_gain, r(value, pre), G1R_pav match).
Against v8e, the rewiring by expectancy-value theory plus the reviewed harnesses keeps far more: under the registered
carried list v8e2 harms three patterns (P1, SL1, H1*), against v8e's eight; the fan stays gone (P8b −.013), P5 passes,
value's coupling stays in K25's range (.33) and self-concept's now is too (.44, was .76). What blocks adoption is one
quantity: effort still tracks attainment through its other terms (r(effort, pre) .46 vs K25 .25–.35), so self-concept
needs no route into effort and k_β calibrates to its edge. Next (v8e3): effort's other attainment terms, traced and
sourced, before any re-registration; and why P1, SL1, H1 move. Falsifier 3 fired on G1R_pav moving TOWARD its band
(+2.2 SD); as registered it counts.

### Effort trace for v8e3 (2026-11-01; exploration, seed 0, N = 500, V8E2 = 1, HARNESS_1101 = 1; `effort_trace.py`, `out/EFFORT-TRACE.md`)

The v8e2 reading was wrong on one point: k_β's edge is not caused by effort's other terms. Its target r(β̂, mean logit
effort) stays .45–.49 whatever they do (.475 with five removed), because the success judgement already reads level
(r(β, level) ≈ .42, inside .40–.55) and τ carries a_S·β̂: k_β is not identified by that target. Self-concept is in
practice effort through a_S·β̂ (.151 of r(effort, pre) .437, the largest term, legitimate by K25). Built in by
construction: π and the class incentive also sit in test effort, so the pre-test carries them (.097, .059); identity,
goals and helplessness are fed by class standing. Sourced proposal: test effort reads value only (Penk; K12 2.2–2.3) and
identity acts as a centred identity × difficulty interaction (Oyserman 2006): r(effort, pre) .346 (readout .31, within
class .336), a_S interior (.2–.5). k_β needs an achievement-conditioned target or a source-fixed value, not a fit.
One seed, N = 500: whole-run arms swing ±.05.

## P1, SL1 and H1: blind target and harness review, applied (2026-11-01; before any v8e3 run)

Blind to every v8e result and trace (`reviews/2026-11-01-p1-sl1-h1-target-review.md`); target-validity grounds only.
- **P1: band STANDS; harness to CORRECT.** Sources are graph-state and filter-recheck on three K–12 maths corpora: the
  general level gives nearly all of the full model's gain, and the source's full model contains the
  general factor, so the share is ≤ about 1. The harness's per-component model does not contain it, so a share above
  1.05 can reflect a weaker estimator. Fix: the full model nests the general one.
- **SL1: IN DOUBT** (targets.py). The band rests on a BKT parameter bound (slip < .10, a university LISP tutor) and the
  programme's own SLIP = .05; the harness also drops careless and hinted attempts (BKT counts them as slips), uses a .75
  cut-off mixing known and unknown states, and reads day ≥ 300 where year 2 was registered.
- **H1: bands STAND; harness to CORRECT** to Wood & Wood 1999 (full text: 42 UK pupils aged 14–15, median split on the
  pre-test; .27 vs .11 is the chance an error is followed by a help request). The harness divides all help requests by
  all errors over extreme thirds, its denominator includes gamed, harvested, protest and rapid-guess errors, and gaming's
  help is left out of the numerator.
Harness changes (P1 nesting, H1 help-after-error by median split) go behind a switch before the v8e3 base re-run.
Scope: all three sources are school-age (K–12).

## v8e3: not adoptable before any run; test seeds not spent (2026-11-01)

The v8e3-r2 draft (`reviews/2026-11-01-v8e3-r2-draft-registration.md`) calibrates k_β to ≈ .11 on the class-centred,
readout-corrected target (seed 0, full size: k_β 0 / .1 / .2 / .3 → .28 / .38 / .47 / .52), one grid step from 0, so
the range-edge rule fires: NOT ADOPTABLE. Unlike v8e and v8e2, its seeds are not run as information: seeds 0–13 have
all been read, and running v8e3 would spend the only fresh seeds (14–18 test, 19–22 re-test) on a setting that cannot be
adopted. They are kept for the next registration, which should have counted tests from K35. Open items carried forward:
Penk's Figure 3 paths unread (k_β's band depends on them); w_B may reach its upper bound on pooled calibration; the P1
and H1 harness corrections; the motivation for treating a weight near its natural zero as an edge (raised to David as a
question for future registrations, not applied here).

### P1 and H1 harness corrections implemented: HARNESS_1101B (2026-11-01; off by default)

`patterns.HARNESS_1101B` (0 reproduces the base exactly; checks pass). With it on, new keys sit beside the registered
ones (`*_1101b`); the next registration states which keys decide. **P1:** the full model is the general level plus
each earlier component's deviation from it (nested, as the source's is); nesting alone still gave a share of 1.27 in a
synthetic world with no component-specific coupling, so the deviations share one ridge chosen by inner 2-fold CV per
outer fold (pooled over components, ties to the larger ridge), standing in for the source's prior; no-coupling worlds
then give .999–1.005. **H1:** median split on the pre-test; per learner P(help on the next attempt at the same
component or composite, same day | an engaged error), averaged; guesses (gamed, harvested, protest, rapid, low-effort)
leave the denominator, careless slips stay; errors with no next attempt are dropped (share reported); the log cannot
tell a parent's homework hint from a requested one. No registered statistic was computed with the switch on.

## v8e4: registration (before any seed 14–22 run)

Draft `reviews/2026-11-01-v8e4-draft-registration.md`; review `reviews/2026-11-01-v8e4-review.md` (PASS WITH CHANGES, all
seven items applied here; this section rules where it differs). Sources: K35 (sizes), K25, K14, F3 3.2, K9 4.1, K27 1.1, the
v8e2/v8e3 records. Code: `world.py` switch `V8E4` (default 0; on V8E2 = 1), `patterns.v8e4_stats()`, `targets.BANDS_1101B`
and `passes_1101b()`, `checks.py` class V8E4, `a working note not in this repository` (not run). Process note (review item 7): the counted tests
went into the draft in the same commit as the pre-check, a third time; PROCESS now requires the stub committed alone.

**Counted tests** (K35 band rule; readouts value α .80 and self-concept α .85 at the start of year 2, harness stream seed +
7791; year-2 maths; seeds 14–18, full size). **Pass rule for both (bands straddle 0): the pooled mean over 14–18 in band and
the seed's value in band on ≥ 4 of 5.** Null first: each is computed on the base re-run and the v8e2 arm on 14–18 before
the candidate is read; a test the base null passes counts only if the paired candidate − null shift is in the predicted
direction on ≥ 4 of 5; if both are dropped, the verdict is labelled calibration and no-harm only.
- **PF2** `V8E4_PF2_value_direct`: β of value on post in OLS post ~ z(Ŝ) + z(v̂) + z(pre). Band −.10 to +.06 (Putwain 2019,
  Penk & Richter 2017, Guo 2016: .01, −.05, .01; K–12, ages 10–15). Predicted −.06 to +.04. **Risk disclosed:** pre and post
  both carry b_V v̂ through test effort and value keeps ≈ .37 a year, which produced v8e2's negative value → ach (−.06 to
  −.11), a pre-test artefact Putwain's control (Year-5 teacher grades) does not share. Reported beside it as a diagnostic:
  `V8E4_PF2_latent_level_control` (latent maths level in place of pre). The counted form stays as registered.
- **CH2** `V8E4_CH2_choice_contrast`: b_V − b_S in logit P(any optional maths attempt that week) ~ z(v̂) + z(Ŝ) + z(pre),
  learner-weeks. Band −.07 to +.77 (Wang, Degol & Ye 2015, rule a). Predicted +.02 to +.10. **Low power:** there is no direct
  SC → optional route, so b_V − b_S ≈ b_V ≥ 0 unless goals or π carry SC; it can only falsify.
- **Report-only (design match, PROCESS 5.4):** CH1 (value → choice OR per SD; Wang: Grade 12 → occupation at 33–37; K35 finds
  no sized value → optional practice; the model's learner-week outcome has a third π-forced zeros; predicted 1.04–1.12,
  reported against 1.17–1.99 as evidence on the judgement-set .12 link, which stays unchanged), PE1 and PE2 (value,
  expectancy → quitting OR per SD; first-year university dropout, absorbing, learner-level, 39% base rate, against a repeated
  daily event at ages 9.5–10.5). Also reported: PF1, PF3, RG1, RG2, EF1, EF2 (construction checks here), EVC1–EVC5, r(value,
  pre), r(β, pre), P8b, and the L2 checks r(monitoring, maths) (Muncer .37; the model's monitoring is a function of level, so a
  known failure) and r(maths gain, verbal gain) (Wolff & Möller .26).
- t − f = 6 ≥ 2. Label: **"ADOPTED (calibration, no-harm, PF2 and CH2; effort and choice weights unsized)"**, or NOT ADOPTED /
  NOT ADOPTABLE (calibration).

**The change** (on V8E2 = 1; x̂ per current cohort SD). 1. Practice effort reads value only: motive = a_V v̂ (V8E4_AV); self-
concept leaves effort (K35 EF2: Guo 2016 SC → effort −.02 given value; Penk r .79 vs .21). 2. The low-value floor reads that τ.
3. Expectancy acts on performance directly: e_S β̂ (V8E4_ES) in the response logit of practice, single answers and tests (K35
PF; Penk: not via effort). 4. k_β's term absent (K35 RG3: contested). 5. Test effort reads value only, and identity × difficulty
centred both ways (v8e3's changes, with v8e3-r2's disclosures: removing .4π and the incentive and the interaction's form are
judgements; b_V .65 unsized; chosen because r(effort, pre) was .40 without them). Value's sources, the choice and quit links
(.12, .15, .15, unchanged), GAME_VALUE and the self-concept trait as v8e2. Not added: reward undermining (L2 C4; queued).
Pre-check (seed 0, full size, `v8e4_explore.py`): at a_V .45, e_S 0 with change 5, r(effort readout, pre) .35, effort on value
/ on SC .35 / .17 (Guo .35 / −.02: SC's residual link through goals and helplessness is a known mismatch), RE2 .039, r(SC, pre)
.38. Restatement: `v8e4_explore.py --impl` (world.py) and the monkeypatch on the pre-implementation world.py give identical
values on every reported row (N 500, seed 0, a_V .45, e_S .1).

**e_S (review item 4).** A same-occasion β term enters pre and post alike: it raises r(SC, pre) (.39 → .51 → .60 at e_S 0 / .2
/ .4) and lowers RE2 (.058 → .017). No lagged row identifies it; its target is r(SC readout, pre), shared with σ. A fit at or
near 0 is worded **"not identified beyond level"**, not "EVT's direct path is null": K35 sizes PF1 at .09–.25 (K–12,
replicated). PF1 is reported with K14 RE5's caveat. **If e_S fits exactly 0, the fitted arm is the zero arm and the near-null
rule is met trivially** (the es0 arm still runs, as a check).

**Calibration** (full size, pooled over the spent seeds {0, 1, 2, 3, 4, 9}; v8e2's ranges and grid steps; an edge = one step).
v8e2's SC and value blocks on their targets; a_V (0–1.0, step .05) on β(effort readout on v̂ | Ŝ) .25–.45 (Guo .35; calibration
only); e_S (0–1.0, .05) on r(SC readout, pre) with the SC block; K14 RE2 .03–.13 a condition; r(effort readout, pre) .25–.35 a
condition. Held (judgement, in f): b_V .65, IDC .4, the choice and quit links, the test-effort removal, the identity form.
**Natural zeros, named now:** e_S, a_V, w_B, w_Pc, w_Pu (EVT and v8e's sources: none can lower its target). A natural-zero
weight at or within one step of 0 runs its zero arm on **all of 14–18** and the verdict must match (PROCESS §10). **w_B's upper
bound stays .30** as registered in v8e2; no new bound is written. Predicted risk: v8e2's ach → value fell .124 → .068 out of seed
at w_B .24, so the pooled fit may put w_B at .30 (blocks). DC4 (.171 → .145) moves through ψ, interior. **Failure rule:** a
target unreached, a constant at an edge (near-null excepted), SD(value) outside .50–.70 or DC3 near > .150 → NOT ADOPTABLE
(calibration); seeds 14–18 still run as information and the counted tests are reported, not credited. Every calibration row
must also hold pooled over 14–18.

**Harness.** HARNESS_1101 and HARNESS_1101B on for base and candidate. Deciding keys: P1 by `P1_share_1101b`, `P1_gain_1101b`;
H1 by `H1_bottom_1101b`, `H1_top_1101b` and top > bottom (bands and rule in `targets.BANDS_1101B` / `passes_1101b`, the old
bands, registered now, checked in `checks.py`); C4 by `C4S_*`; LA by `LA_diff` (20 items, [sealed]–[sealed]); EE1 by Eedi M2. SL1 in doubt
(reported). Pre-review keys (`*_h0`, `P1_share`, `H1_bottom`/`_top`) reported only. **COPY_NO_RETRIEVAL adopted 2026-11-01**
(`reviews/2026-11-01-cnr-v8e4-prerun-review.md`; section "Defect fix: copied answers earn no retrieval credit"); world
default 1; re-baseline: the base re-run of 14–18 (step 1, old files `*-prev8e4`) and `out/patterns-v7k-ee-wt500-cnr-seed0.json`
(N 500, seed 0); the calibration and every batch run with it on (through the default; the job does not set it); the carried
list is formed on the CNR-on base re-run of 14–18, and the base SDs for falsifier 2 and the harm rule come from that re-run.

**Carried patterns and adoption.** Base re-run on 14–18 first (old files `*-prev8e4`). Carried: base passes ≥ 3 of 5 on the
deciding keys under current `targets.py`; harm ≤ 2 of 5, or a paired shift toward the edge > 2 base SDs for edge-sitting ones;
failing patterns never veto; also reported under v8e2's registered list. **Adopt iff** the pooled calibration holds and
replicates over 14–18, PF2 and CH2 pass (or are dropped by the null rule), falsifier 2 does not fire, no carried pattern is
harmed on 14–18, and every near-null zero arm gives the same verdict. Predictions, conditional on calibration and the carried
list: PF2 and CH2 pass; EE1 passes (v8e2 .281); P1 passes on the nested keys; H1 unsigned; C4, LA not carried; **expected
verdict NOT ADOPTABLE if w_B binds at .30, otherwise ADOPTED with the label above** (conditional).

**Falsifiers.** 1. ach → value > .14 in the w_B = 0 arm (14–18); little power. 2. **Two-sided specificity check:** G1R (map,
pap, pav), G4_skip or B1_test move more than two base SDs in either direction, except G1R_pav's predicted shift over the base,
**+.04 to +.12** (re-stated with the copy fix on, pre-run record below; was +.04 to +.10) (route: performance-avoidance fed by class standing and ability attributions; its link to post ran through
value and self-concept tracking standing; v8e2 +.047 pooled, seed 0 trace +.092), firing outside that interval. **If e_S fits
above 0, G1R_pav is re-traced on seed 0 and the interval re-stated here before step 1.** Falsifier 2 is the one with power.

**Seeds.** Read (never judge harm): 0–13. Calibration: {0, 1, 2, 3, 4, 9} pooled. Counted, carried, no-harm, replication:
14–18. Re-test only: 19–22. **Re-test:** one, pooled over 14–22, never with earlier runs, only if it could change the verdict
(calibration held and replicated, falsifier 2 silent, no carried harm on 14–18, the only miss PF2 or CH2 within a tenth of its
band's width); then 19–22 run (`RETEST=1`); adopt only if its pooled 14–22 mean is in band; no-harm is not re-opened.

**Scope.** K–12: PF2 (ages 10–15) and the PF, RG, EF report rows. CH2 rests on a Grade-12 → adult outcome (wide band). PE1/PE2
are higher-education sizes (report-only here). TVET: direction only (Powers & Watt 2021); workforce: prevalence only (PIAAC);
otherwise **no evidence** for HE, TVET or workforce sizes; no K–12 default is used. V8E4 with adolescence raises (as V8E2).

**Implementation checks** (`checks.py` V8E4): default off, raises without V8E2; practice effort reads no self-concept; test
effort reads no π, incentive or β at e_S 0 and reads β at e_S > 0; the identity interaction has no main effects; e_S 0 is the
term's absence; the floor reads τ; the HARNESS_1101B bands equal the old P1/H1 bands with the top > bottom rule; the job runs
v8e4, es0 and wb0 on every one of 14–18, then the scorer; the scorer decides P1 and H1 by `passes_1101b`. Switch-off
reproduction (SLOW): V8E4 = 0 reproduces the base and HARNESS_1101 references (COPY_NO_RETRIEVAL = 0) and, under the new
default, `out/patterns-v7k-ee-wt500-cnr-seed0.json`, on every key but seconds, version, V8E*_ and *_h0.

**Pre-run record (2026-11-01, before step 1; review `reviews/2026-11-01-cnr-v8e4-prerun-review.md`).**
*Calibration, re-done with the copy fix on* (`v8e4_explore.py --impl --pA --p3` and `explore_selfconcept.py`, full size,
pooled over {0, 1, 2, 3, 4, 9}; files `reviews/v8e4-calc/impl-*`, `out/explore-selfconcept-v8e4cal-p*`). At v8e2's constants
(φ .15, ψ .20, A .30, w_B .24) four rows miss: ach → value .065, DC2 far −.026, DC4 .143, P2-SC .25 (edge). **Set:** λ .50,
σ 2.0, τ 36, S .57, A .40, C 0, φ .15, ψ .30, w_B .30, w_Pc .13, w_Pu .39, φ_I .90, a_S .4 (unused by V8E4), k_β 0 (term
absent), b_V .65 (held), **a_V .45, e_S 0**. Pooled rows: r(SC readout, pre) .408 (within-class .411); BF1 −.151 / −.175; BF2
−.363 / −.401; RE1 .124; RE4 .508 (r .589); RE2 .060–.067; ach → value .090; value stability .399; C2 .427; within r(P,
value) .250; SD(value) .591; effort on value | SC .357 (on SC | value .162); r(effort readout, pre) .342; DC1 .058; DC2 far
−.051, gap .109; DC3 near .131, far −.110; DC4 .218; DV1 .209; P2-SC .236. Every row in band, DC3 near ≤ .150. φ .10 also
meets every row (DC3 near .086, P2-SC .197) but sits one step from its lower bound; φ stays at v8e2's .15.
**Edges: w_B sits at its upper bound .30** (ach → value .090 is at the band's floor; the centre would need ≈ .34) **— the
range-edge rule fires; verdict fixed in advance: NOT ADOPTABLE (calibration).** Seeds 14–18 still run as information and the
counted tests are reported, not credited (failure rule above). e_S fits exactly 0: a near-null natural-zero weight; the fitted
arm is the zero arm, wording "not identified beyond level". a_V, w_Pc and w_Pu are interior (none within one step of 0), so no
zero arm is added beyond es0 and wb0. The edge lemma (`checks.py` V8E2) counts "at or within one step" inclusively and lists
{k_β, w_B}.
*The v8e2 null arm* (step 2, tag `v8e2-null`) runs V8E2 = 1 with world.py's V8E2_* constants, i.e. the values above set by this
calibration, **not v8e2's seed-0 fit**; with a_S .4, a_V .1 (= a_S/4) and k_β 0. It is a null for the V8E4 changes at this
calibration, not a re-run of v8e2.
*G1R_pav, re-checked with the fix on and the calibrated constants* (`--g1`, seeds 0–2, full size): shift over base +.100, +.065,
+.062 (mean +.076); interval re-stated **+.04 to +.12** (above). e_S is 0, so no re-trace for e_S is needed.
*Disclosures.* (i) The expectancy term is uncentred: e_S β̂ uses β / SD(β) (scaled, not centred), so at e_S > 0 it shifts mean
performance as well as its spread; at the fitted e_S 0 this has no effect, but any e_S > 0 arm confounds level with
expectancy. (ii) e_S does not enter `world.rich_score` or `patterns.p12_design` (each builds its own logit without the term), so the direct path
reaches practice, single answers and tests only. Both moot at e_S 0; both stand for any later e_S > 0.
*Scorer:* `score_v8e4.py` (written now, run as the job's last step) forms the carried list from the CNR-on base re-run of
14–18 (base ≥ 3 of 5; P1 and H1 by `targets.passes_1101b`; C4 by `C4S_*`; LA by `LA_diff`/`LA_r`; SL1 out, its statistic in
doubt), takes base SDs from that re-run for the harm rule and falsifier 2, scores PF2/CH2 with the null rule, both falsifiers,
pooled replication over 14–18 and the zero arms' verdicts, and writes `out/v8e4-RESULT.md`. A pre-review list pattern the
new base fails is reported as not carried, never as harmed. Dry run on fixture data only (no seed 14–22 file exists).

## Defect fix: copied answers earn no retrieval credit (2026-11-01; reviewed: ADOPT WITH CHANGES, applied)

Found in K36 (`a literature note`, §6; `a working note not in this repository` W1, step 1). The
model's design says a handed answer teaches nothing (`gen = 0` for `ANSWER_AI`; module docstring). But in `attempt` an
`ANSWER_AI` attempt is otherwise booked as a successful retrieval: it is not a `guess`, so `update_stability` grows the
item's stability (success at p = .95), `space()` lengthens the component's half-life on a new day's first retrieval,
`day_succ`/`day_tried` feed the labile store's consolidation, `span` widens on a far item, `last_prac` resets the
spacing anchor and `prac_n` speeds later response times. A copied answer therefore strengthens memory of what is held
while adding no knowledge. Like the guessing-floor fix, this is a code-grounds fix, not a results-driven one.

**Change.** `world.COPY_NO_RETRIEVAL`, default 1 from 2026-11-01 (adopted after review,
`reviews/2026-11-01-cnr-v8e4-prerun-review.md`); 0 restores the defect and reproduces the pre-fix base exactly (no draw
added or moved). With 1, an attempt with support `ANSWER_AI` leaves `stab`, `rev_day`, `half`, `last_prac`,
`day_tried`, `day_succ`, `span` and `prac_n` as they were, for short and composite items. `last_prac` is more than the
spacing anchor: it is also the forgetting clock (`decay_to` measures unused time from it) and sets anchor activation
(`anchor_strength`), so a handed answer no longer stops forgetting or refreshes a component as an anchor for the next
lesson. `restudy()` (re-exposure without retrieval) does reset `last_prac`; a handed answer is now treated more
strictly than restudy on that clock. `prac_n` counts retrieval practice, not time on task: it drives
the response-time speed-up, which reflects executing the steps; the time spent copying is already in `rt` (5–15 s) and
the attempt stays in the log and the week's counts. Seeing the answer still counts as exposure: `fam` rises (K36's copy
mode) and `last_seen` is set (short-term memory of the item). Not changed, and left for step 2: composite co-practice
(`together`, discovery, takeover, `last_fail`), `attribute()` on a peer-answered success, and `week_correct`/
`yesterday_acc`. `patterns.py` records the switch under `switches` only when on. Checks (`checks.CopyNoRetrieval`): a
handed answer with the switch on moves none of those records (and `theta`), `fam` still rises, the switch adds no draw,
and a mutation check: the switch off (the defect) and `attempt` with any one of ten gates removed (short and composite
spacing, `last_prac`, `prac_n`; stability; day flags; span, on a fixture with far items) each move a record. The SLOW
regressions pin `COPY_NO_RETRIEVAL=0` to compare with the pre-fix references.

**Routes.** Sharing the defect (all reach `attempt` as `ANSWER_AI`): (1) the answer AI (Z1's arm, `z1_ai_arms`);
(2) a friend who answers (peer help that neither passes a misconception nor explains); (3) intrusive parent help on
optional homework (`parent == 2`). On seed 0, N = 500, days 0–119, (2) is 2.6% and (3) 1.3% of practice attempts.
Not sharing it: (4) the bottom-out answer after a failed hinted attempt is booked as the failed retrieval it was
(`y` false: stability × FAIL_FRAC, SP_FAIL, no day success), with `gen = 0`; (5) gamed and (6) harvested attempts are
`guess` (no stability update) with `y` forced false. Related, not fixed here: (5) and (6) still set `day_tried`,
`last_prac` and `prac_n` and take the spacing and labile failure penalties as if a retrieval had failed; and a rapid
guess that lands right on multiple choice (the 0.25 floor) earns spacing and day-success credit (stability is skipped);
and handed answers are logged as unhelped correct attempts (`help` 0, `correct` true at p = .95), so log-based
statistics that read unaided accuracy (Z3, C4, the BKT-style fits) count them as the learner's own.

**Seed-0 disclosure** (N = 500, `out/patterns-v7k-ee-wt500-cnr-seed0.json` against `wt500-base-seed0`; seed 0 is
already excluded from no-harm judgements; the new default reproduces `wt500-cnr-seed0` exactly). Switch off reproduces `wt500-base-seed0` on every key but seconds and
version (`R1_misfit_d` NaN in both). With the switch on, outcomes change from the first handed answer, so later draws
fall differently and each move below mixes the fix with seed noise; the SD of base seeds 0–4 (N = 500) is given for
scale. Verdict 2 → 3 of 10 emergent patterns (P1 now passes); 52 → 56 of 96 banded statistics in band.
- Into band: P1_share [sealed] → [sealed] (SD [sealed]), P9_testing [sealed] → [sealed] (SD [sealed]), G2_partial −[sealed] → −[sealed] (SD [sealed]),
  PH_intrusive [sealed] → −[sealed] (SD [sealed]), LA_diff [sealed] → [sealed], NWi_wicked [sealed] → [sealed] (SD [sealed]), IL1_d1 [sealed] → [sealed]
  (SD .09).
- Out of band: P7_item_ratio .194 → .376 (SD .04), G3_value −.336 → −.351 (edge −.35), LD_high .023 → −.030; SP1 and
  RG1 checks fail (SP1_best_gap 10 → 2; RG1_bottom_share .52 → .49).
- Moved beyond 2 SD, band unchanged: P4_expert [sealed] → [sealed] (SD [sealed]; band −[sealed] to −[sealed], further out), G1_pap [sealed] → [sealed]
  (SD .04), TG_ratio 2.63 → 2.14 (SD .14), P2_self_concept −.265 → −.178, NWc_gap_sd −.01 → .53.
- K36's named re-runs: Z1_answer_test −[sealed] → −[sealed] (in band), Z1_answer_practice [sealed] → [sealed], Z1_hint_test −[sealed] →
  −[sealed]; Z3_increase [sealed] → [sealed] (still below band); G2_share [sealed] (unchanged), G2_heavy [sealed] → [sealed]; S1_harvesters
  .03 (unchanged). Others small: P2_achievement .759 → .794, LB_ratio 1.88 → 1.83, KPb_strong .469 → .477, C4_gap
  .007 → .022, H1_bottom .206 → .201.
Still to do: the re-baseline procedure used for the guessing floor (base seeds 0–8 full size, wind-tunnel seeds 0–4) with the switch on; P4_expert and P7 should be
read on those seeds before any claim that the fix moves them.

### v8e4: result (2026-11-01; seeds 14–18, full size; `out/v8e4-RESULT.md` by the registered scorer)

NOT ADOPTABLE (calibration: w_B at its .30 upper bound), run as information. **Counted:** PF2 (value's direct path to
the post-test) −.053, 5/5 in band −.10 to +.06: passes, but the v8e2 null also passes (−.083) and the base sits just
outside (+.064), so it barely discriminates. **CH2 (choice contrast) −.174, 0/5 in band (−.07 to .77): fails**; nulls
−.129 (base), −.105 (v8e2): in the model choice does not follow value more than expectancy, the theory's central
prediction, because value → optional practice is weak (.12/SD, kept so CH2 would be honest). Falsifier 1 silent;
falsifier 2 fires on B1_test (−[sealed] SD; G1R_pav [sealed] inside its predicted interval). Harm (registered list): AT4, G2
(G2_share −5.7 SD), N2; pre-review list adds C4, EE1, LA, SL1. Calibration replicated pooled on 14–18 (r(SC, pre) .42,
ach → value .10, value stability .41, C2 .39). Zero arms: es0 harms the same set (e_S near-null, as registered); wb0
adds G3. **Reading:** value now has the right size and sources but too little reach into choice and persistence; the
next step is a sourced choice/persistence mechanism (optional practice, course and task choice, exit hazard; K32's
settings, K35's CH1/PE as report-only targets), with w_B's upper bound set from a source before calibration.

### CH2 into doubt after K37 (2026-11-01; correction rule: from now on, v8e4's verdict stands)

K37 (blind sizing strand) finds the direction of the value-versus-expectancy contrast on choice differs by sample: US
Grade 9 STEM credits given achievement, partial r .01 for both (Jiang 2020); Italian STEM track given maths and IQ, OR
per SD 5.52 for self-concept vs 2.43 for interest (Esposito 2026); Wang/Watt mixed. So "value drives choice more than
expectancy" (v8e4's CH2) is not a counted target from now on; v8e4's CH2 failure stands as registered, but it is read as
a failure against a contested target, not as evidence against the mechanism. K37 also gives a sourced bound for value's
attainment share: r(self-concept, intrinsic value) .46–.62 at 13–15 (.42 given achievement), so self-concept carries at
most ≈ 25–55% of intrinsic value's variance; v8e5 states w_B's bound from this before calibration.

## Harm rule: PROCESS §10's wording governs from v8e5 on (2026-11-01, before any v8e5 run)

*Prompted by v8e4's scoring (the C6 scorer review); prospective. Amended before any v8e5 run by the v8e5 review (B3): an
edge-sitting pattern is still harmed if it leaves its band through the far edge or if one of its non-edge statistics
fails by count (`score.stat_flags`).*

The C6 scorer review found that v8e4's registered harm rule ("≤ 2 of 5, or, for an edge-sitting pattern, a shift toward
the edge > 2 base SDs") judges edge-sitting patterns by count as well, while PROCESS §10 (from v7w3) says an edge-sitting
pattern is judged by its paired shift, "not by pass counts, which flip on small" moves at an edge. Under §10's wording
v8e4 harms nothing (AT4, G2, N2 were harmed by count only; their shifts were +1.0, +0.9, +0.5 SD). v8e4's NOT ADOPTABLE
stands (it rested on the w_B edge) and its result file is unchanged (`score_v8e4.py` sets `harm_mode="either"`, as
registered). From v8e5 on, `score.Spec.harm_mode` defaults to `"section10"`: edge-sitting patterns by shift alone, the
rest by count. Added at the same time, report only: a carried pattern whose deciding statistic moves more than 5 base
SDs toward its nearer edge without being edge-sitting is flagged "large move" for the reviewer (v8e4: EE1 +12.7, P1 gain
+6.3). Self-test mutants cover both modes (`python3 score.py --selftest`).

## VALUE_UNITS (v8e5 candidate component; exploration on spent seeds 1–3, 2026-11-01)

v8e2 rescaled value (base: mean −.42, SD 1.05 pooled over calibration seeds 1–4, 9; v8e2/v8e4: mean 0, SD .59), but two
consumers calibrated on the old scale read raw value: gaming's start logit (GAME_VALUE) and whole-task effort. Value's
per-SD pull on gaming roughly halved and gaming's base rate fell: the cause of v8e4's G2/G3 movement. `VALUE_UNITS`
(world.py, default 0; checks.ValueUnits, mutation-tested) has those consumers read VU_MU + VU_SD × cohort z(value) when
V8E2 is on. Wind tunnel (N 500, seeds 1–3, v8e4 settings, value/choice/self-concept statistic blocks stubbed so no v8e5
counted statistic is computed; `value_units_explore.py`), means base / v8e4 / v8e4 + VALUE_UNITS: G2_share .059 / .050 /
.056; G2_heavy .180 / .142 / .163; G3_value −.33 / −.09 / −.16 (band −.35 to −.12). The rest of base's −.33 rested on
value ≈ self-concept (r .94 in base, .35 under v8e2: an intended change), so it is not restored. v8e5 includes
VALUE_UNITS = 1; its harm is judged with the rest of v8e5.

## v8e5: registration (before any seed 23–31 run)

Full text: `reviews/2026-11-01-v8e5-draft-registration.md` (stub + amendments 1–4; review, ACCEPT WITH
CHANGES, applied). v8e5 = VALUE_UNITS (legacy consumers read value in the pre-v8e2 units) + quitting from both beliefs
(q_V = q_S = .17, held, K35) + w_B within its sourced bound (.40) with φ_I .86 (pooled calibration on {0, 1, 2, 3, 4, 9},
every row in band); choice channel as v8e4. **t = 0:** the verdict is calibration replication (v8e4's rows plus
r(effort, pre), effort on value | SC, RE2) and no-harm (section10 as amended) on 23–27. EV1 report-only; recorded
predictions v8e5 ≈ .35, v8e4 null ≈ .29, base ≈ .78. Expected: r(effort, pre) at its edge (.344 calibrated, v8e4 replicated
.368) is the likeliest calibration miss. Job `a working note not in this repository`; scorer `score_v8e5.py`.

## v8e5: result (2026-11-01, seeds 23–27; `out/v8e5-RESULT.md`)

**NOT ADOPTED.** Calibration replicated in full (every row pooled over 23–27 in band, incl. r(effort, pre) .346, effort on
value | SC .346, RE2 .074, ach → value .126, stability .410). Carried: 22 patterns. Harmed (section10 as amended):
**AT4** (5 → 2 of 5; AT4_r [sealed] → [sealed], [sealed] base SDs toward its [sealed] edge) and **NW-h** (3 → 2 of 5; ordering pattern).
The q0 arm: AT4 3/5, NW-h 0/5 (reported).
**Attribution: inherited, not new.** The v8e4 null (v8e2–v8e4's value restructuring at v8e4's constants, none of v8e5's
additions) gives AT4 2/5 (AT4_r [sealed]) and NW-h 1/5: the value series harms both as much or more. v8e5's own changes
(VALUE_UNITS, quitting from both beliefs, w_B .40) leave them where the series put them or slightly better.
**Recorded predictions held:** EV1 v8e5 .329 (predicted .30–.40), v8e4 null .277 (≈ .29), base .774 (≈ .78).
VALUE_UNITS: G3_value −.20 (base −.36; v8e4 on 14–18: −.12), G2_share .055 (base .059).
Report-only: r(π, volume) .887 in every arm (K38 .13): the choice channel's over-coupling (v8e6). HT1 r(volume, post)
.28 (K23 .05): the same defect. CC2/CC3 ORs ≈ 0.94 / 1.12.
**Reading.** The old base passed AT4 and NW-h with value ≈ self-concept (latent r .94); the value series decoupled
them to .39. K39 sizes the young-age latent coupling at .64–.80 (ages 8–9; Paschke 2025, Arens 2019): the
truth lies between. The next motivation step is the coupling's size at age ~10 under the ach → value constraint (which
path carries ach → value), with AT4 and NW-h as the patterns to watch, not the choice channel alone.

## Defect fix candidate W1b: guessed and gamed attempts earn no retrieval credit or penalty (2026-11-01; for review)

Found with COPY_NO_RETRIEVAL ("Related, not fixed here"). Attempts flagged `guess` in `attempt` (rapid guess below the
effort floor, gaming, harvesting, protest) skip the stability update and learn nothing, but still set `day_tried`,
`last_prac` and `prac_n` and take `space()`'s failed-retrieval half-life penalty (gaming / harvesting force `y` false), and
a rapid guess that lands right on multiple choice earns spacing and day-success credit. None of them is a retrieval.
**Change:** `world.GUESS_NO_RETRIEVAL` (default 0): with 1, a `guess` attempt leaves the same records COPY_NO_RETRIEVAL
leaves (spacing anchor and half-life, `last_prac`, day flags, `span`, `prac_n`). Checks `checks.GuessNoRetrieval` (on:
no record moves; off: records move; mutation: removing the gate fails). 0 reproduces the current base exactly (seed 0,
N 500: 0 keys differ from `wt500-cnr`).
**Disclosure** (spent seeds 0–4, N 500, paired on − off; `out/patterns-v7k-ee-wt500-gnr{,0}-seed[0-4].json`): in-band
statistic-seeds 276 → 275 of the banded set (neutral). Consistent moves: **G2_partial −[sealed] → −[sealed]** ([sealed] base SDs; in
band 4 → 0 of 5): the model's "gaming goes with less learning given prior" partly came from the defect's spacing
penalties; gamers still learn nothing on gamed attempts. P2_achievement .777 → .806 (in band 5 → 2; P2 is calibration
only). LF_rt −[sealed] → −[sealed] (−[sealed] SD, in band 5/5), TG_ratio [sealed] → [sealed] ([sealed] SD, in band), KPbT_strong .570 → .606
(in band 4 → 5), KPb_weak_e/n into band (0 → 2, 2 → 4), P7_item_ratio [sealed] → [sealed] (0 → 1), Z1_answer_test 3 → [sealed]
**Reading:** a code-grounds fix (as the guessing floor and COPY_NO_RETRIEVAL); the G2 loss says G2's pass rested on a
defect, so G2's real driver (the opportunity cost of gaming over the year) is what to check next, not a reason to keep
the defect. Decision after independent review; if adopted, the next re-baseline carries it.

## Target correction: value stability (2026-11-01, K40; prospective, from v8e6 on)

The value-stability calibration row .31–.42 (`V8E_stab_value`, from v8e on) is Garon-Carrier 2016's latent autoregression
for ages 7–8 over a two-year path (K40 Q4). The model reads a one-year latent stability at ages ~10. K40 sizes that at
.48–.75 (latent, ages 8–12; band .43–.80 by rule (a)/(b)); Arens 2019 Grade 5 → 6 .541 (.50–.59). **From v8e6 on the
row is .43–.80.** Earlier verdicts stand (v8e–v8e5 were judged on .31–.42). Prompted by the coupling diagnosis (high
w_B pushed stability to .47–.54 under the old band), so it is a correction prompted by a failure, recorded as such; K40's
bands were set blind to the model's values (one disclosed commit-title slip, no values).
Also from K40: RHO_VALUE .05/week gives a four-month carry-over of .42, at the sources' RI-CLPM median (.46; band
.17–.76), so the relaxation rate is not the lever; ρ ≥ ≈ .02 is the sourced bound. Within-person SC → value is positive in
two samples (sign only).

### W1b review (reviews/2026-11-01-w1b-review.md): ADOPT WITH CHANGES; changes (applied after the motivation history-matching batch ends, code frozen until then)
- **B1:** gamed, harvested and protest attempts still set `miserr` (the trap/lure code reads `guess` before the behaviour
  block adds them) and so earn misconception learning via `correct_error`: 6.4% of `miserr` rows on seed 0. Fix, behind
  the switch and draw-free: `miserr &= ~guess` after the behaviour block; the same for the `discrim` increments (A4).
  **Correction-rule disclosure:** C4S counts guesses at 1/3 on the premise that `miserr` is never set for a guess; these
  rows were counted 4/3 in every earlier C4S value (pooled S .674 vs .605 on seed 0). Earlier verdicts stand.
- **B3:** checks reach gaming, harvesting, protest and composite paths and span (mutants that survived: span and three
  composite gates); `patterns.py` records GUESS_NO_RETRIEVAL under `switches`.
- **B2, not changed (listed):** `fam` and `last_seen` (exposure: they still move); composite co-practice (`together`,
  `last_fail`, discovery hazard and takeover: 15.8% of composite attempts are guesses; CNR's declared step 2, to be done
  for both together); `attribute()` on rapid guesses (a belief channel; needs a source: K4 would put a no-effort failure
  on effort); careless slips still booked as failed retrievals (rare); observed-accuracy records (`yesterday_acc`,
  `week_*`, `opt_correct`, the quit draw on a forced failure) by design.
- **Text correction (also in the CNR section):** resetting `last_prac` restarts the forgetting curve, which falls fastest
  just after a reset; it does not "stop forgetting". So a gated non-retrieval leaves the component on its slower, later
  part of the curve, not exposed to more forgetting. The CNR section's phrase "no longer stops forgetting" is wrong in
  direction; the code is unaffected.
- G2: the drop is the defect removed; gaming's real cost is the practice slot it uses (a candidate mechanism, gaming
  targeted at hard items, to register before reading it on fresh seeds). Re-baseline before v8e6's calibration, reading
  C4S, G2, SP1, NW-h and AT4.

## Harness correction: ach → value controls general ability (2026-11-01; prospective, from v8e6 on)

The calibration row ach → value .09–.14 (`V8E_ach_to_value`, v8e on) is Garon-Carrier 2016's latent CLPM path with
achievement **adjusted for general cognitive ability** (K25 1.2, Figure 2). The model's statistic controlled only for
prior value and the pre-test. From v8e6 on the row is computed with a readout (α .85) of the learner's general
learning-rate ability `b` added as a control (`ach_to_value_ab`; `V8E_ach_to_value_ab` in patterns.py). **Prompted by a
failure** (at w_B .70 the uncontrolled path is .157, above .14; controlled .100), recorded as such; the source's design is
the reason, not the number. Earlier verdicts stand; v8e2–v8e5 were judged on the uncontrolled statistic. The
uncontrolled statistic is reported beside it.

## Target correction: r(self-concept, achievement) at ages 9–11 (2026-11-01; blind review; prospective from v8e6)

The calibration row r(SC readout, pre) .35–.45 was K25's judgement on age-pooled values, not derived by the rule. A blind
target review (`reviews/2026-11-01-r-sc-pre-blind-target-review.md`; the reviewer saw no model value) re-derived it from
design-matched sources (age ≈ 10, self-report scale vs maths test, zero-order): TIMSS 2015 Grade 4 confidence median r
.41, TIMSS 2011 Grade 4 .36, Putwain 2019 Year 6 ≈ .34 observed; rule (b): **.29–.46**. No source gives a within-class
r: `V8E2_r_sc_pre_within` becomes report-only. **Prompted by a failure** (at v8e6's point the model gives .456 pooled),
recorded as such; the band was set blind. Earlier verdicts stand.
*Correction, 27 Nov 2026 (dated; the text above is left as written): Putwain et al. (2019) print no observed r of .34; the in-force record uses their latent .35/.37. The band is unchanged.*

## w_B's upper bound re-sourced at the model's age (2026-11-01; prospective from v8e6)

v8e5 set w_B ≤ .75 from K37 §5: the highest observed r(SC, intrinsic value) at ages 13–15 (.62) over √(.80 × .85).
w_B² is β's direct share of value's variance and r(β, value) ≥ w_B, so the bound is the highest latent r at the model's
age. K39 sizes that directly at ages 8–9: latent .64–.80 (Paschke 2025, Arens 2019), band .59–.85. **From v8e6
w_B ranges 0–.85 (step .05).** Prompted by the edge rule firing at v8e6's fit (w_B .70, one step below .75), recorded as
such; the age-matched source is the reason. At .70 w_B is three steps inside the new bound. Earlier verdicts stand.

## v8e6: withdrawn before any test run (2026-11-01; review `reviews/2026-11-01-v8e6-review.md`,: REJECT)

Seeds 32–36 **unspent** (no output exists). Blocking findings accepted:
- **B1:** VS6 was decided in advance: value is a twice-smoothed process (slow relaxation to an already persistent target),
  not RI + AR(1) with white noise, so the first-difference estimator reads ≥ .82 on any V8E2 arm (toy: v8e6 ≈ 1.31, null
  ≈ 1.00), above the band; a design-matched RI-AR fit would pass only through a direction the code builds in.
- **B2:** the corrected r(SC, pre) band needs the blind reviewer's reliability conversion (model test retest .91 →
  ≈ .28–.44), under which v8e6's .456 replicates with probability ≈ .07.
- **B3:** w_B's .85 bound was EY1's band edge on a premise (r(β, value) ≥ w_B) the calibration contradicts.
- **Forking paths:** four corrections today, each sourced and disclosed, were all needed for adoptability and all
  relaxed toward this one candidate; only failing rows were re-examined. Counterfactual verdict under v8e5's rows: NOT
  ADOPTABLE on four counts. Disclosure: the ability-controlled ach → value (.100) was computed at 08:53, before the
  correction text was committed (08:58).
**What stands:** the value-stability band .43–.80 (K40; sound). The r(SC, pre) band .29–.46 (blind) stands only with the
reliability conversion (to be applied as its own correction, not for a candidate). The ach → value ability control is
suspended until the ability measure and its reliability are sourced (review A2); the registered (uncontrolled) row
stands. w_B's bound returns to .75 (K37). The four rows are **locked**: no further correction to them may be prompted by
any run of the coupling question until a registration made after this note. world.py's V8E2-path defaults return to
v8e5's calibration (the base, V8E2 = 0, is unaffected).
**Reading.** The coupling problem is structural: relaxation toward a persistent target cannot give young-age coupling
(latent .6–.8) with moderate stability, small cross-lags and within-person carry-over ≈ .46 at 17 weeks. That is a
trait–state architecture (stable value trait coupled with the self-concept trait; a within-person state with its own
carry-over), to be designed from K39/K40 with its tests stubbed before exploration (v8f; QUEUE).

## Correction applied on its own: r(SC, pre) band converted to the model's test (2026-11-01; effective from v8f)

The blind review's band .29–.46 is on TIMSS plausible values (≈ latent proficiency) and Putwain's near-perfectly
reliable KS2 test; its sensitivity 2 converts to an observed test of reliability ρ by ×√ρ. The model's test retest r is
.91 (`SIG_retest_r`, a model property, not a candidate's outcome). Points .41, .36, .34 × √.91 = .391, .343, .324;
rule (b): **.27–.44**. Within-class: report-only (no source). Prompted by the v8e6 review (B2), applied under the new
§10 rule: as its own change, from the next registration (v8f) on, not for any candidate already explored.

## ach → value ability control: withdrawn on the source (2026-11-01)

K25 addendum (Garon-Carrier 2016 read in full): general ability (WPPSI-R Block Design at age 6) entered the
latent CLPM as a covariate of **achievement only**, at every wave, never of motivation (p. 169). With no ability → motivation
path, the achievement → motivation cross-lag is motivation regressed on prior motivation and prior achievement: the
model's original, uncontrolled `V8E_ach_to_value` is the design-matched statistic. The ability-controlled form
(`V8E_ach_to_value_ab`, added for v8e6) is withdrawn as a calibration row; it stays reported. The registered row
.09–.14 (uncontrolled) stands, unchanged since v8e. This is the opposite of the correction proposed this morning, which
the v8e6 review had already suspended.

## v8f: go/no-go screen → NO-GO; seeds 32–36 not spent (2026-11-01; review B1)

Screen on spent seeds 0–4 (full size, harness on; `screen-v8f`, `screen-v8e5` against the W1b base re-run on 0–4;
standing scorer rules, section10): **v8f harms C4 (5 → 0), KP-b and NW-h (3 → 2); the v8e5 configuration alone harms C4
and KP-b.** As the review predicted, C4's loss belongs to the V8E2 value stack, not to v8f's own changes. This is a
go/no-go screen on spent seeds, not a verdict; v8f stays registered but unrun, and 32–36 are unspent.
**Reading (system):** C4's pass on the W1b base rests on low attainers' rapid guesses (bottom-third trap errors .29–.50
guesses; `traces/c4_error_composition.py`), which exist because base value copies attainment. K41 places
the real cause in fragmentary, mixed knowledge (rapid guessing explains < 10% of low attainers' dispersed errors). So no
value version that decouples value from attainment, as K25/K39/K40 require, can keep C4 until the error model is fixed.
**Order from here:** (1) C4's error generation on the base, from K41 (partial knowledge mixes correct and
misconception answers; the misconception needs partial knowledge), with its own registration and C4 as a no-harm row;
(2) KP-b's harness (arms are teaching modes, K24; currently "carried, not credited": it should not veto until its
harness matches); (3) then v8f's registration is re-run through review on the new base, with B3/B4 applied.

## c4e (FRAG): calibration row unreached; not registered (2026-11-01; stub, rule fixed there)

Grid on spent seeds 0–4, full size, `c4e_calib.py` (ES1 only; C4 and every other counted harness patched to raise),
outputs `reviews/c4e-calc/FRAG1-*`. Five-seed mean ES1_gap (low − high inconsistent near-identical pairs; target .10,
band .019–.181) by FRAG_H: 0 −.182, .05 −.143, .1 −.113, .15 −.103, .2 −.083, .3 −.054, .4 −.044, .5 −.043, .6 −.038,
.8 −.085, 1 −.177. Hump-shaped as predicted, but **never positive**. Under the stub's edge rule the calibration row fails
at argmax (H .6, −.038 ± .047 across seeds), the result is reported and **nothing goes to test**. FRAG stays in the code,
default 0; seeds stay unspent; C4 was not computed under FRAG.

**Diagnosis (spent seeds, calibration row only; report-only).** At H 0 the base gives LA .099 and HA .280 inconsistent
pairs (source LA .21, HA .11); by pre_maths third .089 / .270 / .279. Knowers' inconsistency is ≈ 2 · SLIP(1 − SLIP)
= .095, near the source's HA. The excess sits in the **partially known middle**: there right or wrong is an independent
Bernoulli draw per item at q ≈ .5 (local independence), so near-identical items disagree about half the time, while
the bottom third answers trap items through a stable misconception readout and is *more* consistent than anyone. The
stub's disclosed assumption that the per-attempt production noise is "a shared level offset that cancels in the
difference" was wrong: the offset depends on attainment. FRAG adds within-learner instability at the bottom (LA rises
to .36 at H .6) but cannot lower the middle's coin-flip inconsistency, so the gap cannot turn positive.

**Reading (system).** Two answer-process gaps, not one: (i) real answers on near-identical items share a procedure
(strategy) state, so a partially knowing learner is far more consistent than local independence allows (S&P HA .11;
testlet dependence); (ii) low attainers vary in which wrong procedure they use, both within a sitting (K41 ES1–ES3;
VanLehn: impasses with changing repairs, bug migration) and between learners (K43: several misconceptions per item,
one per distractor). Both point to answers drawn from a learner's **strategy state** (overlapping waves; Bao & Redish
mixed states) rather than from a logistic coin plus one stable misconception. This is the next C4 design item; ES1 and
C4 keep the roles fixed in an earlier commit (ES1 calibration, C4 held out). Under PROCESS §10 the diagnosis prompted by FRAG does
not serve FRAG: FRAG is not re-calibrated under a corrected harness.

## c4f design review → REDESIGN; PSTATE split off as a correction (stub)

The review kept the sitting-level copula but ruled that, placed in the probe harnesses only, it changes no learner's
trajectory: it is a correction to how probes read the model, found while diagnosing FRAG, so it may not serve FRAG
(B1). The moved list was wrong (B2: KP-b's density diagonal is a cohort mean and does not move; KP-c, EE1 and HC1 do;
a KP-c harm is foreseeable), ρ would fit at its bound (B3), and only the decoupled-value C4 test would have been
informative (B5). Applied: PSTATE is registered alone as a correction with ρ = 1 on principle (no constant), ES1_HA a
check (.062–.158), evidence on spent seeds 0–4 for every pattern, FRAG off. FRAG's verdict stands; a FRAG redraft
waits for the correction's decision and will carry the counterfactual verdict and a PSTATE-alone arm (B1b, B4–B6).

## PSTATE: correction adopted with a scope limit (2026-11-01; stub, evidence, review)

**Decision: ADOPTED** (world default `PSTATE = 1`, effective from the next registration), exactly as registered:
ρ = 1, every item of a component in a sitting, slips and recognition guesses tied. Decision rule met: checks pass
(mutants caught); ES1_HA .278 → **.089** pooled over spent seeds 0–4 (check .062–.158; seed 4 at .061); the blind
review found no asymmetry (48 of 357 keys moved, all harness reads, all as predicted).
**KP-c moves to failing on the base** (5/5 → 0/5; KPc_l1 .744 → .641, band .70–.85; ratio 3.42 → 1.99, band 3–5),
as foreseen in the c4f review (B2) and the stub. It is not demoted and its band is not touched; carried 24 → 23. M2 (in
doubt) 4 → 3. Every other pattern's pass count is unchanged.
**Scope limit (disclosed).** ρ = 1 and guess-tying are sourced only for near-identical same-cue items (K44: Siegler &
Pyke). Their extension to every item of a component is unsourced and contradicted by K1-c (Bao & Redish: mixed model
states across contexts), K44 SD1 and SD7 (identical item repeated in one sitting: .063 disagree; model .020). So the
base's probe consistency is overstated for dissimilar items and repeats, and ES1_HA's pass comes mostly from item
spread (E|p₁ − p₂|), weak evidence for a procedure state as such (review N1).
**What may follow (§10).** A similarity- or framing-dependent dependence may be registered later as its own
correction, sourced outside KP-c, with KP-c never credited for it. Decision (review F7), recorded before any FRAG
calibration: **no scope correction is drafted now** (K44 GAP: no source sizes how dependence falls with item
dissimilarity in maths), so the FRAG redraft is calibrated on PSTATE as adopted, and its adoptability may not later
depend on a scope correction.
**Base files.** The `pstate` arm on seeds 0–4 is the new base (same code and switches; copied to the base tag; the old
base kept as `base-prepstate`). Ablation columns in STATUS predate PSTATE. Regression checks pin PSTATE = 0; c4e's
checks were registered on independent draws and pin it off.
**Carried into the FRAG redraft (review §3):** counterfactual verdict (c4e not registered); a FRAG_H 0 (PSTATE-alone)
arm on every counted seed; ES1_gap −.057 to close, ES1_LA .032 vs .21; ES3 = 1.000 in both arms vs ≈ .65 (FRAG must
predict ES3 for the bottom group, the key mechanism check); whether the fragment state is sitting-level (K44 SD5), with
the SD5 baseline (B2, below); KP-c predicted, never credited; KP-b with c4f B6's risk at large H.

### PSTATE review B2: the SD5 split (report-only; `traces/sd5_split.py`, `reviews/pstate-calc/sd5-*`, spent 0–4)

Low attainers (ES1's bottom 35%), share with ≥ 1 inconsistent ES1 pair, mean over seeds (group n per seed 128–435):
misconception-modal (kind 1 on ≥ half their items; Braithwaite's perseverators, source **.36**): PSTATE 0 .106, PSTATE 1
**.037**; no misconception answer (nearest analogue of Variable, source **.78**): PSTATE 0 .549, PSTATE 1 **.221**.
The order matches the source; both levels are far too low under the adopted base, the misconception holders by ×10.
The model has 3–5 pairs per learner against the source's 8, which lowers "≥ 1 inconsistent pair" (F6), but not by
that much. Reading for the FRAG redraft (F4): misconception holders in the source switch between their misconception and
other answers within a sitting, so the fragment decision should stay **per item** (not sitting-level); the redraft
predicts this split and reports it, as ES3.

## FRAG redraft: predicted unreachable before any run; not redrafted (2026-11-01; PSTATE review F2)

Expected ES1 under FRAG at each grid H on the adopted base (PSTATE = 1), computed from the end-of-year-2 state without
draws (`traces/frag_pstate_expectation.py`, spent seeds 0–3, `reviews/pstate-calc/fragexp-*`; ES rows only):
gap −.061 (H 0) → .011 (.15) → .057 (.3) → **.079 (.5, max)** → .026 (.8) → −.065 (1); HA .097 → .148 (.15) → .182 (.3)
→ .202 (.5), leaving its check band (.062–.158) above H ≈ .17; ES3_LA (correct-vs-wrong share of low attainers'
inconsistent pairs, source ≈ .65) **.21–.29 at every H in band**. So under c4e's rule the calibration target (.10) is
unreachable, the band is reached only where HA fails, and FRAG reaches LA through the wrong kind of inconsistency
(misconception vs other-wrong, not right vs wrong). FRAG is not redrafted; it stays in the code at 0.
**Reading.** The source's low attainers are inconsistent mostly right-vs-wrong (≈ .13 of .21), which the adopted PSTATE
removes for non-identical items (scope limit). ES1 is a failing calibration row on the base until a sourced
similarity-dependent dependence exists (K44 GAP). C4, a between-learner statistic read from practice, goes next to
the between-learner route: several misconceptions per component, one per distractor (K43), with its skew calibrated on
non-C4 sources and C4 held out.

## c4m r2: go/no-go screen → NO-GO; seeds 37–41 not spent (2026-11-01; stub, code)

Spent seeds 0–4, full size, harness on (`a working note not in this repository`, `out/C4M-SCREEN.md`; not a verdict). C4S (bottom / top /
gap, means): base .382 / .612 / .230 (5/5); **base + MISVAR .126 / .412 / .286 (0/5: C4 harmed)**; stack null .514 /
.614 / .101 (0/5); **stack + MISVAR .202 / .396 / .195 (0/5)**, and **EE1 harmed on the stack** (5/5 → 2/5; top/bottom
ratio .25 → .34). No other carried pattern moved (MISVAR is byte-identical outside option reads). Disclosed: the null
arms use the registered C4S code and the MISVAR arms the expected-share form; they agree exactly where every item ×
third has m ≥ 1/3 (implementation note); the holdout keys were not written by the screen's arms.
**Reading.** Between-learner variety does what K43 said for the bottom: under decoupled value, bottom S lands in band
(.202) without rapid guesses. But with π₁ = lure_pick(frac) the top's holders are spread too (top frac | firing ≈ .31 →
π₁ ≈ .54; K43's illustrative top share ≈ .7, C4-implied and so never used), so top S falls below .45 and EE1's
popular-option curve flattens. The design is frozen with no constant; nothing is tuned. FRAG, PSTATE's consequences and
c4m now bound the problem: C4 needs varied misconceptions at the bottom **and** concentration on one at the top, and no
non-C4 source yet sizes how fast concentration rises with attainment within a year group (K43 GAP).
**Consequence for the value layer.** C4 is carried on the base through low attainers' rapid guesses and vetoes any
value that stops copying attainment (v8e5, v8f). Under PROCESS §10 it cannot be demoted for those candidates. This is
recorded as a structural question for David (end-of-phase summary), not acted on.

## C4: carried, not credited (David's decision, 2026-11-01; prospective)

**Decision (David):** C4 no longer vetoes. It stays carried on the base (5/5) and is judged and reported in every
harm table, but its harm does not block adoption (`score.NOT_CREDITED`). **Why:** the base passes C4 by a route its
source does not describe: bottom-third trap errors are .29–.50 rapid guesses (`traces/c4_error_composition.py`),
which exist because base value copies attainment, whereas K41 puts low attainers' dispersed errors in fragmentary and
varied knowledge (guessing < 10%). Three designs aimed at the right route (FRAG, PSTATE's consequences, c4m) did not
reproduce it; the problem stays open (K45 GAP).
**Disclosure (PROCESS §10).** The question was raised by the value series (v8e5, v8f), whose candidates C4 vetoed; by
§10 a correction prompted by a candidate may not serve it, so this is recorded as the project lead's decision, not
a correction, and any registration that now passes because C4 no longer vetoes must say so and report C4's harm
beside its verdict (v8f's re-review included). The same status is open to every carried pattern through the
standing right-reason audit (PROCESS §10), which decides other patterns on their own evidence.

## Right-reason audit (first standing audit, 2026-11-01; reviews/2026-11-01-right-reason-audit.md)

Independent audit of all 23 carried patterns from committed outputs (PROCESS §10). **Credited (16):** AT3, AT4, G3,
IL3, KP-g, LF, N1, N2, NW-h, P1, P13, P3, PS4, TF, TG, TK. **Unclear, stay credited (2):** B2r (reads belonging's own
inputs; passes with every belonging weight at zero), P11 (day-level fit codes no-attempt days as 0, unlike the
source's attempt-level model). **Carried, not credited (5; no veto, harm still reported, from the next
registration):** C4 (decided earlier), **KP-b** (strong arm runs on teacher refutation: fails on both seeds without
it; source arm is teaching mode, K24), **EE1** (passes through rising accuracy; systematic share flat .71–.78 by third
vs Eedi's .30–.61), **EE3** (confidence before answering, pooled means; K9 mismatch), **S1** (source population and
thresholds differ; the source only sets a parameter). Spot-checked: KP-b fails 0/2 in `no_teacher_refute`.
**NW-h:** credited, but its harness decides on a coin flip: NWh_flat_late is within ±.001 of 0 on every base seed
(−.0013 to .0008; the v8e5/v8f screens −.0018 to .0014, corrected per review), so its pass/fail and "diagnostic" label are noise. A harness correction
follows (stub `reviews/2026-11-01-nwh-correction-stub.md`), not a demotion.
Disclosure: the audit was run the day the C4 veto blocked the value series; it covers every carried pattern on its
own evidence, and v8f's re-review must state which of its earlier harms (C4, KP-b, NW-h) no longer veto and why.

## NW-h harness correction: adopted with changes (review; stub; evidence)

Rule: `NWh_flat_late > NWh_wicked_late / 2` (the K = 0 deficit at round 30 under half the rugged task's); the factor
is the midpoint between "no difference" and the rugged deficit, and every verdict on the base, ablations, v8e5 and both
screens is the same for any factor .3–1. Applied in one place (`consolidate.nwh_check`, read by `score.passes` and
`consolidate.diagnosticity`; `patterns.py`'s stored check follows after the running batch). Strictly weaker than the
registered check, so only fail → pass changes (403 seed verdicts over 487 output sets). **NW-h becomes insensitive**
(passes in nearly every arm): no longer "diagnostic", so the credited-and-diagnostic count falls to G3 alone.
Prospective; v8e5's verdict stands. **v8f's re-review must disclose** that C4, KP-b (not credited) and NW-h (corrected)
no longer veto, and give v8f's screen verdict under the old NW-h rule beside the new one.

### C4: the evidence-based rationale (amendment, 2026-11-01; replaces "David's decision" as the ground)

David asked that C4's status rest on evidence, like the others, not on his decision; he may have been wrong. The
decision is now grounded as follows, and reverts if the evidence below turns.
**Route in the model.** In the composition trace (`traces/c4_error_composition.py`; spent seeds 1–2, N 500, the
pre-PSTATE base) .29–.50 of the bottom third's trap multiple-choice errors are guesses (the `guess` flag: low-effort
answers at τ < −1.8 and rapid guesses), against .11–.14 at the top. Non-guess errors are ≈ .78 misconception-driven at
every level, so effortful-only bottom S ≈ .78, out of band (.15–.41) (c4 design note §1). The audit adds that
removing rapid guessing alone (`no_rapid`) leaves C4 passing (.38 / .64): the route is low-effort answering generally,
plus coin-flip errors in the not-known state, not rapid guessing as such. The model's rapid-guess rate is .046 of
attempts (base, seeds 0–4).
**Route in the sources.** K41: low attainers' dispersed errors come mainly from fragmentary, mixed knowledge; at school
age rapid guessing is .4–3.3% of test responses (≈ 1% on MAP; ≈ 10% of items for half of PISA 15-year-olds), which
puts guessing at ≈ 1–25% of low attainers' dispersed errors, most plausibly under a tenth; low performers' effortful
wrong answers are slow and long (Goldhammer, Papanastasiou). The value series showed the dependence: when value stops
copying attainment, bottom-third guessing falls (to .29) and C4 is lost (5/5 → 0/5).
**Verdict: carried, not credited — moderate evidence.** The model's guessed share of bottom-third errors is above the
sources' whole range. **Uncertainty, stated:** the source rates are from tests, not homework platforms; K41 flags that
Eedi homework could carry more disengagement, and no source sizes it (GAP); the trace was run before PSTATE, at N 500,
on two seeds. **What would reverse it:** (1) the composition trace re-run on the current base at full size (queued
for when the cores are free) showing guessed answers ≤ ≈ .25 of bottom-third trap errors; or (2) a source showing that
on practice platforms ≥ ≈ a third of low attainers' dispersed errors are disengaged answers. Either returns C4 to
credited, from the next registration.

## History matching study pc (exploration on spent seed sets; not a registration)

Protocol of PROCESS §9: split committed before any run (G4, H1, KP-c, LB, NWa, RF1 held out), HARV_* held at
base (S1 unscreenable), round 1 single seed, round 2 three seeds. round 1 (360 runs, single seed) passed the gate (9/13 trusted) with no structural
candidates and 8 calibration statistics jointly reachable with all 23 passing in 0.82% of the box; round 2 (120 points ×
3 seeds) passed the gate (7/13) with **6 jointly reachable in 7.23% of the box** (P8, P2 ×2, G1R map, P5 rich, AT1;
D1 clashes with P5). The three-seed protocol worked where study pb's single-seed refocus failed. Best design points by
three-seed mean (`out/hm-pc-top-points.json`): **pc2-096** (gains P2 achievement, P5, P8, Z3, B1, AT1; no passing
statistic out), **pc2-001** (5 gained, none out), **pc2-004** (7 gained incl. AT2; only KPbT_strong out, and KP-b is
not credited). Nothing is adopted; these are candidates for the full-size confirmation in §4 step 1.

## HM pc: full-size confirmation on spent seeds 0–4 (2026-11-02; calibration, not a verdict)

Job `a working note not in this repository`: pc2-096, pc2-001, pc2-004 at full size, harnesses as in the base, seeds 0–4;
report `out/HM-PC-CONFIRM.md` (standing scorer). Reproduction check: the base re-run on seed 0 on this machine matches
the committed base in every pattern verdict; 39 regression statistics differ in the last bits (|Δ| ≤ 1e-14, linear
algebra on a different machine), so the base is not bit-exact here but nothing read from it changes.

| Arm | Harmed (credited) | Newly carried, calibration | Not-credited losses | Other losses (not live / edge) |
|---|---|---|---|---|
| pc2-096 | none | B1, NW-i, P5, Z3 | EE1 5→0, KP-b 5→1 | LD 3→1 (not live), RG1 2→0, G2 2→1 |
| pc2-001 | **AT4** (5→1) | B1, P5, Z3 | C4 5→0, EE1 5→1 | AT3 5→3, M3 5→3 |
| pc2-004 | none | AT2, AT5, NW-i, P5, P8 | C4 5→1, EE1 5→0, KP-b 5→0 | N2 4→0 (edge rule: +1.6 SD, ok), M3 5→0 (not live), LD 3→1 |

Held-out test patterns of the split also moved on these spent seeds (G4 0→4 in all three; KP-c 0→3 in pc2-004). They
are **not** used in the choice and are not evidence: the test is on unspent seeds 37–41.

The three-seed means did not carry over in full: P8 (2/5 and 3/5) and AT1/P2 are weaker at full size than in the
wind tunnel, and every arm loses EE1 (not credited, reported). Large moves the reviewer must look at (report only):
AT4_r [sealed] SD (pc2-096), P13 summer loss −[sealed] SD (toward the real value, away from its edge), P1_gain_1101b +6–8 SD,
LF_rt [sealed] SD, KP-g gap −4 to −10 SD.

**Candidate chosen on calibration only:** pc2-001 is out (AT4 harmed). Of the two with no credited harm, **pc2-096** goes
forward: it loses no live carried pattern and two not-credited ones, where pc2-004 loses three not-credited ones and
drops N2 to 0/5 (passing only by the edge rule). pc2-004 gains more (AT2, AT5, P8) and stays the named alternative; the
choice between them is put to David. Next: registration of pc2-096 (template, fitted rows as calibration, the split's
held-out patterns as tests on 37–41), independent review, then the test.

## HM pc: no adoptable setting; the box binds (2026-11-02, before any registration; seeds 37–41 unspent)

Drafting the registration of pc2-096 applied the template's failure rule (a fitted constant at an edge → not
adoptable). Edge test, set now and applied identically to all three confirmed points: a multiplier within 0.05 of a box
bound **and** influential (largest standardised linear effect ≥ 0.3 on any calibration or carried statistic over the
120 round-2 points, three-seed means; `out/hm-pc-edge-influence.txt`). Result: pc2-096 has G_PRACTICE ×0.507 (the most
influential constant, max |z| 1.09) and FAM_REC ×0.508 (0.49) at the lower bound; pc2-001 has G_PRACTICE ×0.542 and
HELP_DECAY ×0.519; pc2-004 has TRAP_SHARE ×0.536 (0.40, through C4S_top). MC_SHARE (≈ ×1.47 in all, |z| 0.20) and
HELP_PROP (0.29) sit at bounds without mattering. **No confirmed point is adoptable; nothing is registered.** Moving the
box for these points would be a range moved after exploration (checklist 14).

Reading: low G_PRACTICE (the base practice learning rate, an unsourced v0 judgement) is what buys P5_rich_pt and
B1 inside the region and what costs EE1 and KP-b (G_PRACTICE is their largest driver, z −0.86 / +0.96). Ranking points
by patterns gained, with EE1 and KP-b not crediting, pushes it to the floor. Next wave (`pd`): the box widened
uniformly for every constant (×/÷ 3, natural limits kept), fixed with its split before any run, so that where the
compatible region ends is measured rather than imposed; the same edge test is applied to its best points before any
confirmation. Not started before work queue step 2 (C4 trace), which bears on whether C4/EE1 losses should weigh.

## C4 composition trace on the current base at full size: not-credited status stands (2026-11-02)

work queue §4.2's reversal check (`traces/c4_error_composition.py`, `C4_N=1500`, base with GUESS_NO_RETRIEVAL and PSTATE,
spent seeds 0–4; `out/traces/c4-composition-base-full-0-4.txt`). Bottom third's trap multiple-choice errors: guessed
.467–.513 (mean .49), misconception .40–.43, other .09–.10; middle guessed .16–.19; top .13–.15. The reversal condition
was guessed ≤ ≈ .25; the model is about twice that on every seed, above the sources' whole range (K41: ≈ 1–25%,
most plausibly < 10%). **C4 stays carried, not credited**; the evidence is now the current base, full size, five seeds
(the earlier trace: pre-PSTATE, N 500, two seeds, .29–.50). The remaining reversal route is (2), a platform source.

## HM pd: stub (2026-11-02, committed before any pd run)

**Why:** study pc's confirmed points all leaned on its box (above). **Design:** pc's 18 constants; box ×/÷ 3,
log-uniform, for every scale constant, capped at natural limits (`sensitivity.UPPER`, shares and fractions now
capped at .95; none binds on any earlier design); GAME_BASE (a signed logit) keeps 0.5–1.5. Box in
`out/history-params-pd.json`; `history.py`'s new box code reproduces study pc's round-1 and round-2 designs and its
report exactly. Split: pc's held-out statistics (`out/history-split-pd.json`); seeds 37–41 unspent. Protocol of
PROCESS §9: round 1 single seed 300 + 60, round 2 three seeds 100 + 20, gate held-out R² ≥ .7 for most failing
statistics; job `a working note not in this repository` (resume-safe).
**Fixed now, before any run:** (1) best points by three-seed mean, as in pc; (2) **edge test** before any
confirmation: a point is not carried forward if any constant influential inside the round-2 region (largest standardised
linear effect ≥ 0.3 on a calibration or carried statistic, three-seed means) sits within 5% of its box's log-width of a
bound that is not a natural limit; (3) up to three points that pass go to full-size confirmation on spent seeds 0–4
with every carried pattern; (4) a confirmed point with no credited harm is registered (held-out statistics report-only
if their spent-seed values were read, as for pc), reviewed, and tested on 37–41. **Known caveat:** G_PRACTICE low buys
P5 and B1 at the cost of EE1 and KP-b (not credited, no veto); the confirmation reports both, and a registration that
gains through them must say so.

**pd note (2026-11-02, after 12 of 360 round-1 runs):** 3 runs crashed in the TK harness (`tk_teacher`: a component with
no non-trap items at TRAP_SHARE ≥ ×2, or none of the trap kind at ×0.34). Job stopped by PID; guard added (a
component with no items of a kind adds nothing); a finished run (pd1-003) re-run under the guard reproduces every
statistic exactly; job resumed (finished runs kept). Outputs of runs that did not crash are unchanged by the guard.

## v8f screen on the current base: GO under current rules (2026-11-02; spent 0–4; not a verdict)

`out/V8F-SCREEN-PSTATE.md`: no credited harm; C4 (5 → 0) and KP-b (5 → 2) harmed, not credited, and inherited from the
v8e5 configuration; NW-h 2/5 under the old rule (base 3/5), 5/5 corrected. Under the rules as registered it would be
NO-GO. All 14 patterns calibration rows in band on 0–4 without refitting. Re-review addendum
`reviews/2026-11-02-v8f-rereview-addendum.md`; blind re-review next, then 32–36 if no blocking finding.


## v8f r3: NOT ADOPTABLE before any test run; seeds 32–36 not spent (2026-11-02)

Re-review `reviews/2026-11-02-v8f-rereview.md` (PROCEED WITH CHANGES) → redraft r3 (`reviews/2026-11-02-v8f-r3-registration.md`:
counterfactual NOT ADOPTED under the rules as first registered; zero-arm calibration and H arms in the verdict; risk
table with AT4 on its edge). r3 §9's screen of the zero and H arms on spent 0–4 (`out/V8F-SCREEN-ARMS.md`): the b_V = 0
arm flips TE1 (.131 → .039, band ≥ .05), so b_V is not near-null and sits at an edge → **NOT ADOPTABLE (calibration)**,
decided by spent seeds, so 32–36 stay unspent. TE1 is carried by value → test effort (unsourced, K42), not by the
test-importance trait added for it. Any further value-series work starts from a stub sizing b_I with b_V at zero.

## HM pd: round 2 and the points sent to confirmation (2026-11-02; exploration on spent seeds; not a registration)

**Crashes.** 14 of 360 round-2 runs (all seed 1) crashed in `kp_term_pooled` (no misconception component in use in
any term: a division by zero). Guard: NaN when no term has a usable component. A finished run (pd2-006, seed 0) re-run
under the guard reproduces all 357 statistics and the verdict exactly; the 14 were re-run and the report redone with
all 360. The first round-2 report, written without them, is superseded. (The job log showed no error: each run's own
log does. The hourly check now reads the per-run logs.)
**Round 2** (`out/HISTORY-pd.md`): gate **fails** (held-out R² ≥ .7 for 6 of 13 failing statistics; 20 held-out
points in a narrowed region), so nothing the emulators say is settled. Round 1 (`out/HISTORY-pd-r1.md`) had passed
(8/13) with all 8 trusted failing statistics jointly compatible in 3.16% of the box.
**Observed points (three-seed means, no emulator).** None of the 120 round-2 points keeps every passing statistic in
band (each puts 1-12 out; most often LF_rt 69, C4S_bottom 58, G2_heavy 57, KPbT_weak_n 48, G3_value 48). 109 of 120 have an
influential constant within 5% of a bound of the ×/÷3 box that is not a natural limit (most often MC_SHARE, APP_MEAN,
SP_G2, RATE_B, MIS_K, E_INNER). G_PRACTICE sits high (×1.8–2.7) in every point sent forward, where study pc's
best points sat at its ×0.5 floor.
**Procedure** (`hm_top_points.py`, committed; the ranking and edge test of the stub as code). The ranking rule was not
written in the stub ("best by three-seed mean, as in pc"), and pc's order was never written down. Fixed now, before
any pd point was ranked: fewest passing statistics out, then most failing gained. Influence: joint least squares of
each standardised statistic on the standardised log-multipliers, the method that reproduces pc's table for all 13
constants whose named statistic is in the set (`--check-pc`). pc's statistic set was not recorded; the set here (every
banded statistic history matching reads) is wider, so the test is stricter; pc's three points fail under it as before.
A first draft of the script also required "no passing statistic out" before confirmation. The stub does not say that,
and pc sent pc2-004 with one statistic out. That requirement was removed before any confirmation run.
**Sent to confirmation** (first three in ranking order passing the edge test): **pd2-064** (gains P2 achievement,
P8, AT1; G3_value out, −.44 against the −.35 edge, a credited edge-sitting pattern), **pd2-050** (gains nothing;
D1_trap out), **pd2-008** (gains P2 achievement, B1, AT1, AT2; LF_rt out at [sealed] SD, KPbT_strong out). The rule
sends pd2-050 forward although it gains nothing; it is run as fixed, not dropped after reading. Job
`a working note not in this repository` → `out/HM-PD-CONFIRM.md` (full size, spent seeds 0–4).

## HM pd: confirmation — every point harms a credited pattern; nothing registered (2026-11-02; seeds 37–41 unspent)

`a working note not in this repository` (full size, spent seeds 0–4, harnesses as in the base; `out/HM-PD-CONFIRM.md`, standing harm
rule). Calibration, not a verdict.

| Point | Credited harm | Newly carried | Not-credited losses |
|---|---|---|---|
| pd2-064 | **AT3** 5→2, **AT4** 5→2 (AT4_r [sealed] SD), **G3** 4→0 (edge, [sealed] SD) | AT5, G2, LA, RG1 (P2 4/5) | C4 5→0, KP-b 5→2 |
| pd2-050 | **AT4** 5→1 (+11.9 SD) | AT5, LA, NW-a, RG1 | KP-b 5→0 |
| pd2-008 | **LF** 5→0 (LF_rt [sealed] SD) | AT2, G4, LA | C4 5→1, EE3 5→0 |

**No point is registered** (stub rule (4) needs a confirmed point with no credited harm). Study pd closes. Reading:
widening the box to ×/÷3 did not find a constants-only setting that adds patterns without costing a credited one. The
trade-offs are between patterns: AT4 and AT3 (attitude to tests) against P2/G2; LF against AT2/G4. In the wind tunnel
every round-2 point already put a passing statistic out. LA is newly carried in all three points, and RG1 in two.
LA was among the patterns no earlier constant setting recovered, so its mechanism is reachable by constants, at a cost
elsewhere. Large moves the reviewer would look at: P13 summer loss +11 to +22 SD (all three), KP-g gap +14 to +23 SD
(pd2-050, pd2-008). Next step for the failing statistics is mechanisms, not constants (work queue §4; the discrimination
work), not a third box.

## ST3a multi-lag stability harness: built behind a switch; the clean test needs a third curriculum year (2026-11-02)

K48 review's one counted-eligible row: r(1 year) > r(2 years), same start, alternate forms, same season. Harness
`patterns.HARNESS_ST3` (default 0: adds nothing; main stream untouched, branches only): alternate 7-section forms
(8301–8303) at the start of years 1, 2 and 3, year 3's start being the end of year 2 plus a second summer
(`decay_to` on a branch, the base model's summer being closed-form forgetting). Statistics ST3_r1, ST3_r2, ST3_r1b,
true-θ versions, and ST3a_drop = r1 − r2.
**Smoke run (N 500, spent seed 0; exploration, not data for any band):** observed r(Y1→Y2) .53, r(Y1→Y3) .45,
r(Y2→Y3) .87; true θ .75, .63, .95. **The design does not test what ST3a means.** The start of year 1 is a pre-test
of material not yet taught, so every lag from it is low, and the drop (+.08) comes from that wave, not from
slow decline after schooling. The sources' waves are pupils with years of schooling (Grades 3–8). The clean version
needs three waves after instruction began: end of Y1, end of Y2, end of Y3. That needs a third simulated year with its
own curriculum. The model's curriculum covers two years and `calendar()` adds one summer, so that is a **model
change, not a harness**. **Decision (delegated):** ST3a is parked. No third year is built for one sign-only row. It is
taken up only if the setting layer (4k) or another counted row needs a third year. The harness stays (off) for the Y2→Y3
one-year stability, which matches ST1/ST2 (calibration-only) and is reported when switched on.
**Side finding for calibration (report only):** observed one-year stability from a pre-instruction start (.53) is far
below K48's one-year band [.71, .94]. From the start of year 2 (.87) it is inside. Any harness that correlates a day-0
test with a later one (K48 harness (a), the v7a growth-vs-start signature) reads a pre-test, not a status measure.

## DI1 from data: confusion errors by practice condition in DataShop ds1190 (stub, 2026-11-02, before any answer is read)

**Why:** K49's DI1 (share of test items answered with another kind's procedure, blocked vs interleaved) has one sample
(Taylor & Rohrer 2010). ds1190 (Patel, "Fraction Addition and Multiplication", DataShop; registry id `datashop`) holds
the tutor logs of Patel, Liu & Koedinger 2016, Exp. 2: sample "Arithmetic_Transfer", 119 students in three arms
(interleaved I; blocked addition→multiplication AM; blocked multiplication→addition MA), with Pretest, Midtest A/B,
Posttest and delayed posttest (DPosttest) in the log. Read so far: the student-step export's structure only (sample
names, assignment and problem-set names, step names, counts of rows); **no correctness or answer has been tabulated.**
The student-step export has no typed inputs, so the count needs the **transaction export** (requested from David).
**Measure (fixed now):** on Posttest and DPosttest items, an answer is a *confusion* when it equals the other operation's
procedure applied to the item: on an addition item, numerator = n1 + n2 and denominator = d1 + d2 (the independent
whole-number strategy, i.e. multiplication's procedure with +); on a multiplication item, the product of the numerators
over a common denominator (addition's procedure). *Other* errors are every other wrong answer. Unit: the student (share
of their test items of that kind answered by confusion); arms compared at the student level.
**Verdict rules (fixed now):** primary contrast AM vs I on addition items at Posttest (AM practised addition first, then
a block of multiplication, the order Patel et al. report as interfering). **Supports DI1** if the AM share of confusion
answers exceeds I's (one-sided permutation of arm labels over students, p < .05) **and** other errors do not differ in
the same direction by as much (difference in other-error share smaller than the difference in confusion share).
**Against DI1** if I ≥ AM on confusion share. Otherwise **inconclusive**. Secondary, reported only: DPosttest; MA vs I;
multiplication items; the same on Exp. 1 samples if their tests are present. Positivity: if fewer than 10 students per arm
make any error on addition items, the answer is "unanswerable", not null. Detection floor: before reading arm labels
against answers, plant a known confusion difference in synthetic answers shaped like the export (same item counts per
student) and confirm the permutation test finds it at the observed n. Raw data stay in the working copy; only aggregates
are committed (study under `a separate study`, entry in the programme board's history.json (not in this repository)).

**DI1 from data: detection floor (2026-11-02, before the arms were compared; `extras/confusion-errors/`).**
Transaction export supplied by David. Arms as logged: I 51, AM 28, MA 28 students with Posttest addition items. Floor on
synthetic answers with the real per-student item counts (p0 .10, beta-distributed student rates, 400 replications):
false-positive rate .025 at no difference; power .26 / .56 / .82 for a planted AM − I difference of .05 / .10 / .15.
Reading fixed now: a difference of the size Taylor & Rohrer report (.36) is well within reach; a null with an
observed difference under ≈ .10 is **not evidence of no effect** and is reported as inconclusive whatever its p.
Also supplied: `dissertation_data.csv` (from the ds1190 files; per student × test × problem with operands and answer;
160 students, `instruction` 1/2 × `order` 1/2/3). Its codes are unlabelled and cannot be linked to the log's anonymous
IDs; it is not used until David can confirm the codes (asked), and its arms are not inferred from answers.

## Parsimony check: what does each mechanism cost if removed? (stub, 2026-11-02, before any run)

**Why (David, 2 Nov: "go ahead with the parsimony check").** The discrimination audit (`out/DISCRIMINATION.md`, seeds 0–1)
found that only span, goals and attribution are needed by a credited band; the memory core is needed by none; 8 of 19
mechanisms are judged by no credited band, and strand K49 found no discriminating target for elimination, state,
peers or rapid. A mechanism that nothing credited needs is unconstrained by the evidence the model is held to.
**Batch.** Every ablation of `consolidate.ABLATIONS` (19, plus the base re-run) at full size, seeds **0–4**, harnesses
as in the base (HARNESS_1101, HARNESS_1101B), pinned numpy 2.4.6 / scipy 1.17.1, one batch (tags `pars-<ablation>`,
job list `out/consolidate/parsimony-jobs.txt`, 100 runs; rented machines via `rent.py`, self-check first). Spent seeds;
exploration that classifies, not a test. Code frozen at the commit that adds this stub until the batch ends.
**Classes (fixed now), each ablation against `pars-base` on seeds 0–4:**
- **Needed:** the standing scorer (`score.judge`, section-10 harm rule, edge rule) finds ≥ 1 credited carried pattern
  harmed.
- **Calibration-supported:** not needed, but ≥ 1 banded statistic that passes in the base (5-seed mean in band) leaves
  its band on the 5-seed mean and moves ≥ 2 base SDs.
- **Unconstrained:** neither. Reported with its largest moves (z) and with K49's verdict on whether any discriminating
  target exists for it.
- Reported for every class: patterns the ablation newly carries (≥ 3/5) and failing statistics it brings into band
  (the discrimination audit's "opposed by").
**What follows.** The check only classifies. Removing or simplifying an unconstrained mechanism is a model change: its
own stub, review and harm check, and it weighs whether the mechanism is sourced (a sourced but unconstrained mechanism
may stay, labelled as such). Two seeds (0–1) of these ablations were run on 1 November under the previous package
versions; they are not mixed into this batch.

**Parsimony check: result (2026-11-02; 100 runs, no crash; `out/PARSIMONY.md`, `out/parsimony.json`; exploration on spent seeds).**
**6 needed, 6 calibration-supported, 7 unconstrained.**
- **Needed** (credited harm when removed): spacing rule (v7f rule: G3, P13; spacing off: G3), discrimination (IL3; the
  1 November two-seed audit had judged it by no credited band), transfer span (TF, TG), goals (G3), attribution (AT3,
  AT4, G3, PS4).
- **Calibration-supported** (a passing banded statistic leaves its band, ≥ 2 SD): misconceptions (D1_trap), familiarity
  (H1_bottom), elimination (C4S_top, C4S_gap: C4 not credited), belonging (C4S_bottom), peers (M4_density, H1_bottom),
  teachers' work on misconceptions (C4S_bottom).
- **Unconstrained:** coupling, forgetting, known state, parents, state, rapid guessing, task-class growth.
  - **state** is inert at current settings: no banded statistic moves more than 1.9 SD.
  - **task-class growth** only moves P5_rich_pt, and removing it brings P5 into band: it works against the pattern it was built for.
  - **coupling** and **forgetting** move statistics a lot (P13 [sealed] SD, D1_interactivity −[sealed] SD) but keep everything in
    band. Removing them makes patterns pass (P8; P2, LA), so the evidence leans against them as set.
  - **parents** moves H1_top −9.8 SD, inside its band. **rapid** and **known** move little.
- **Opposition is common.** Removing a mechanism often makes a failing pattern carried. RG1 in 10 ablations sits at the
  edge (2/5 in the base), so read it as noise. AT5, LA and G2 recur.
**Reading (not a decision).** Seven mechanisms cost nothing credited and nothing calibrated if removed. That does not
make them wrong. Coupling and forgetting are sourced theory (mutualism; forgetting curves) that the current targets
do not reach. It does mean the model's pattern record is no evidence for them. Candidates for a simplification stub,
in order of the case: state (inert), task-class growth (against its own pattern), then rapid and known (small, no
discriminating target in K49). Parents waits for PA1, which could judge it, and the model may fail PA1's sign.

## Simplification S1: task-class knowledge fixed at entry (stub, 2026-11-02, before any run on 37–41)

**Why (David, 2 Nov: "go ahead with the simplification proposal").** The parsimony check (spent 0–4) classed task-class
growth as unconstrained: removing it harms nothing credited or calibrated, and its only move (P5_rich_pt [sealed] SD) brings
P5 into band. Mechanism: `weekly_task` adds `G_TASK × rate(w)` to the week's task class, and `rate` is the learner's
general learning rate. Faster learners therefore gain whole-task knowledge faster, which turns person × task variance
(P5's statistic) into person variance. P5 was the pattern task-class knowledge was built for (v3b).
**Candidate.** `G_TASK = 0` by default: each learner keeps the task-class knowledge drawn at entry (psi, standard
normal; experience outside school). Code otherwise unchanged; `G_TASK` stays settable. The alternative, growth not tied
to the general rate, is a redesign rather than a simplification, and needs its own stub.
**What it does not claim.** Whole-task practice plausibly builds task-class schemas in real learners. The claim is
narrower: the model's growth rule, as built, is not supported by any target and works against P5.
**Test.** Seeds **37–41** (unspent: no output on them exists), full size, harnesses as in the base (HARNESS_1101,
HARNESS_1101B), pinned numpy 2.4.6 / scipy 1.17.1. Arms: base and `G_TASK=0`, 10 runs, one batch, code frozen.
**Verdict (standing scorer, section-10 harm rule with the edge rule; carried list from the base on 37–41):**
- **ADOPTED (simplification)** iff no carried, credited pattern is harmed.
- Else NOT ADOPTED.
- P5 prompted the candidate. Under PROCESS §10 its gain is reported, never counted for adoption: adoption rests on
  "costs nothing" alone. The label says so.
- All moves ≥ 2 base SDs on banded statistics are reported; so are not-credited harms.
**Review.** Independent review of this stub before the run. A rented machine may run the batch (David open to it; a
reproduction self-check comes first). No seeds 37–41 statistic is computed before the run.
**Deferred: persistent state (S2).** The parsimony check found it inert, but within-session stamina and day-to-day
fatigue are not modelled (David, 2 Nov: "are we adequately modelling resilience and academic stamina?"). State is
their natural home, so removing it waits for literature strand K50 (stamina and resilience).

## S1: adopted on scope, without a test run; seeds 37–41 stay unspent (2026-11-02)

The independent review (`reviews/2026-11-02-s1-review.md`, PROCEED WITH CHANGES; calculations in
`reviews/2026-11-02-s1-calc/`) found that the planned run on 37–41 is **not a test**. G_TASK is read only by
`weekly_task`, and psi only by the rich-task score, which only the P5/P6 harness calls. `weekly_task` draws no random
numbers. So every statistic outside P5_rich_pt, P5_rich_p, P5_rich_t and P6_support is bit-identical between the arms on
any seed. On spent 0–4 (pars-base vs pars-no_task_class) exactly those four differed, and only P5 changed (0/5 → 4/5).
The verdict was therefore fixed by construction. Spending the last unspent seeds on it would buy nothing (review B1).
**Decision (delegated):** S1 adopted on that argument.
- `world.G_TASK` default 0.0; docstring updated. The cause the review found is stronger than "costs nothing": every
  learner does the same task class each week, so the growth as built could never create class-specific experience.
  It added a person-level term (SD .33 across learners) plus a mean shift.
- `checks.py` `Lemmas.test_s1_task_class_scope` asserts the scope that the argument rests on: G_TASK read only in
  `weekly_task`, psi read only in `build`, `weekly_task` and `rich_score`, and no draws in `weekly_task`. checks.py OK
  (126 tests).
- **P5 is carried, not credited** (`score.NOT_CREDITED`; review B2). P5 became carried through the change it
  prompted, so it may not veto until a right-reason audit of the rich-task harness. psi's unsourced spread (SD 1) now
  carries P5 alone. `score_v8f.py` pins the older set and stops if re-run; v8f is closed.
- Reference regenerated with the pinned versions (`out/reference-n500-seed0.json`). Exactly the four predicted
  statistics differ from the old one, which is kept as `out/reference-n500-seed0-pre-s1.json`.
- Base outputs before today (`base`, `pars-base`) are stale for those four statistics only.
- The faithful redesign (review N4) is learner-specific exposure to task classes. It needs its own stub if P5 is ever
  to be credited.
- Seeds **37–41 unspent**. The rented-machine trial instead reproduces pars-base and pars-no_task_class on spent
  0–4 bit for bit (`out/consolidate/rr-jobs.txt`).

## S2: test-taking stamina in, day-level state out (stub, 2026-11-02, before any run on 37–41)

**Why.** K50 and its blind review (`a literature note/`): accuracy falls with position in a
test sitting everywhere it has been measured. In TIMSS 2019 the second maths block scored below the first in 64 of 64
Grade 4 and 46 of 46 Grade 8 entities. The model's tests have no such decline (spent seed 0, N 500, switch off: slope
+.0007 per 10 items, t .29). Day-to-day carry-over of effort is weak (ρ ≈ .07–.08). The parsimony check found the
day-level state and the engagement episodes inert (no banded statistic moves more than 1.9 SD without them).
David (2 Nov): "just make decisions and test them."
**Candidate (one change of two parts).**
- (1) `STAMINA = 0.2`. In `test_score`, effort on an item falls by 0.2 tau units per 10 items of position in the sitting,
  centred so the sitting's mean effort is unchanged. It draws nothing and resets with every sitting.
- (2) `STATE_SD = 0`, `ENGAGE_SD = 0`: no day-level effort state and no engagement episodes. The draws stay, so the
  main stream is unchanged.
- Code is behind switches, defaults off until a verdict. The harness `patterns.HARNESS_STAMINA` gives SM_q1–q4,
  SM_slope (per 10 items, in proportion points) and SM_t (one-sided t over learners). It runs one 40-item sitting
  with fresh random items per learner, on a branch at the end of year 2.
**Calibration (spent seeds 0–1, N 500, harness subset; exploration).** STAMINA 0.1 / 0.2 / 0.4 → SM_slope
−.005 and −.011 / −.011 and −.018 / −.024 and −.031. Target: K50 SM2, Grade 4 drop from the first to the second TIMSS
block, band [−2.1, −0.65] points, read here as per 10 items. 0.2 is chosen.
**Built in, not a test.** With STAMINA > 0, SM1's sign is true by construction. SM1 is reported, labelled "built in",
and never counts (K50 review condition 3 gave up deliberately). Recovery after a break (SM8) and the time-of-day decline
(SM7) need a timetable the model does not have. They are listed as not computable.
**Test.** Seeds **37–41** (unspent), full size, harnesses as in the base plus HARNESS_STAMINA, pinned versions, one batch.
Arms: base; candidate (1+2); stamina only (1); state off only (2). 20 runs. The verdict uses base vs candidate. The
single-part arms only attribute moves.
**Verdict (standing scorer; carried list from the base on 37–41; NOT_CREDITED as committed, P5 included):**
**ADOPTED** iff all of:
- (a) no carried, credited pattern is harmed (section-10 rule with the edge rule);
- (b) the candidate's SM_slope, pooled over 37–41, lies in [−.021, −.0065];
- (c) no banded statistic that passes in the base (5-seed mean in band) leaves its band and moves ≥ 2 base SDs.
Else NOT ADOPTED. Every statistic moving ≥ 2 base SDs is reported, with the single-part arm that carries it.
**Not claimed.** That stamina explains any credited pattern. The change makes the model match a robust fact about tests
and removes two parts that do nothing.

## S2: stamina adopted as a correction; state removal withdrawn (2026-11-02; seeds 37–41 stay unspent)

The independent review (`reviews/2026-11-02-s2-review.md`, PROCEED WITH CHANGES; 20 full-size runs on spent 0–4 in
`reviews/2026-11-02-s2-calc/`) found that the two parts must be decided apart (B1). The stub's claim that part (2)
"removes two parts that do nothing" is false (B2).
- **Part (1), stamina: cannot fail, so adopted as a correction (PROCESS "Harness or model?").**
  - STAMINA draws nothing, and no test result feeds back into the world.
  - On 0–4, 231 of 354 statistics are bit-identical, and the 123 that differ are all test-derived. Outside the SM keys
    nothing moves more than [sealed] base SD (largest TF_ratio −[sealed]). There is no harm and nothing leaves its band.
  - Full-size calibration on 0–4: pooled SM_slope −.0124 (per seed −.0109 to −.0138), inside the TIMSS band
    [−.021, −.0065].
  - Changes: `world.STAMINA = 0.2` by default and `patterns.HARNESS_STAMINA = 1`. `checks.py`
    `Lemmas.test_s2_stamina_is_a_correction` asserts that the term draws nothing, is centred, and leaves the world's
    random stream unchanged. checks.py OK.
  - Reference regenerated: 112 of 337 statistics differ, all test-derived, plus the six SM keys. The old reference is
    kept as `out/reference-n500-seed0-pre-s2.json`.
  - SM1 (later items lower) is now **built in** and never counts.
  - Assumptions disclosed (review N1, N7, N8):
    - TIMSS's per-block drop is read as per 10 items, an assumption.
    - About 0.8 of the 1.4-point TIMSS drop is omitted answers counted wrong, which the model lacks.
    - Stamina is uniform across learners.
    - Practice already has a steeper within-day decline (−0.05 per slot).
    - Every `test_score` call is a fresh sitting.
- **Part (2), day-level state and engagement off: withdrawn, not tested.**
  - On 0–4 it moves P7_level_ratio from [sealed] to [sealed], [sealed] base SDs further outside its band [[sealed], [sealed]], and
    P8_pre_post [sealed] SD further out. It also lowers the mean learning rate by about [sealed].
  - The state and engagement episodes were built for P7b and P8. "Inert" and the ρ ≈ .07–.08 support are struck: the
    K50 review found that DS1 cannot bound this state.
  - The alternative, shortening the state rather than removing it, is named. There is no evidence for it yet.
- **Parsimony correction.** The parsimony check scanned only the safe banded statistics, so it could not see moves
  further away from a band. `parsimony.py` now also reports failing banded statistics of every kind that move ≥ 2
  base SDs further out. Re-read on the same runs, most "unconstrained" mechanisms hold failing patterns back:
  - forgetting: P5, P7, G4, NW-c, G1R, LB;
  - coupling: P5, P7_item, KP-c;
  - state: P7 +10.1;
  - known: LA;
  - parents: P7_item.
  Only rapid guessing and task-class growth do neither. "Unconstrained" means "no credited or calibrated cost", not
  "does nothing".

## Next mechanism: the memory core (stub M1, 2026-11-02, before any run)

**Choice (David, 2 Nov: "pick the mechanism and stub it").** The parsimony ablations (`out/parsimony.json`, spent 0–4)
point to one place.
- Patterns: changing the spacing rule (v7f or none) or removing forgetting **carries AT5, G2 and RG1**, and brings
  **P2_achievement, LA_diff and P8_pre_post** into band. No other mechanism moves as many failing patterns:
  - spacing rule: P2 and LA in 2 of 2 variants, P8 in 2 of 2;
  - forgetting: P2, LA.
- Cost: the spacing rule is *needed*, carrying G3 and summer loss (P13). Forgetting holds P5, P7, G4 and LB back.
- So the memory core is right in kind and wrong in its settings or form.
- None of its own constants were in studies pc or pd. They tuned FLOOR_FRAC and SP_G2 among 18, but never the forgetting
  half-life, the failure factor, the half-life cap or recognition's decay.
The other queued candidates (v8e7 choice channel, C2 boredom, the setting layer) each move at most one failing pattern
in the ablations or have no ablation evidence yet. They follow M1.
**Stage 1: history matching over the memory core (study `pe`, rented machines; standing approval for ≥ 40 runs).**
- Constants and boxes, log-uniform unless stated:

  | Constant | Value now | Box | Reason for the box |
  |---|---|---|---|
  | `KC_HALF` | 195 days | 150–420 | H2: gain half-life 6.5–13 months; 195 is the 6.5-month value |
  | `SP_G2` | 2.0 | ×/÷3 | spacing gain |
  | `SP_FAIL` | 0.85 | 0.5–1.0, linear | natural limit 1 |
  | `HALF_MAX` | 2000 | 500–6000 | half-life cap |
  | `FAM_HALF_X` | 3 | 1–9 | recognition decays this many times slower than recall |
  | `ROLE_FLOOR_FAM` | 1.0 | 0.5–1.5, linear | recognition's floor |
  | `FLOOR_FRAC` | 0.5 | 0.2–0.8, linear | the floor recall falls to |

- Wind tunnel N 500 on the new base (`wt500-s2-base`).
- Split as in pd (`out/history-split-pd.json`, held-out statistics never targeted).
- Rounds: round 1, one seed, 300 + 60 points; round 2 refocused, three seeds, 100 + 20 points (720 runs).
- Gate: held-out R² ≥ .7 for most failing statistics.
- **Guard: G3_value and P13_summer_loss stay inside their bands in the compatible region** (they are why spacing is needed).
**Fixed now, as in pd:**
1. Best points by three-seed mean (fewest passing statistics out, then most failing gained; `hm_top_points.py`).
2. Edge test before confirmation: an influential constant within 5% of a bound that is not a natural limit or the
   sourced KC_HALF range fails the point.
3. Up to three passing points go to full-size confirmation on spent 0–4 with every carried pattern.
4. A confirmed point with no credited harm is registered and reviewed independently. It is then tested on the
   unspent seeds **37–41**, with the held-out statistics as tests.
**Stage 2, only if stage 1 finds no adoptable setting:** a redesign of the rule's form. Candidates, each its own stub:
- the spacing gain read against retrieval difficulty from the item-memory layer (v7p5);
- forgetting rate depending on prior knowledge, as consolidation work suggests (H2, K11);
- recall and recognition with separate half-lives.
**Disclosed:** P2, LA and P8 prompted the choice and were read in the ablations on spent seeds, so as fitted rows they
are calibration only. The counted tests are the split's held-out statistics on 37–41. AT5, G2 and RG1 moving in the
ablations is exploration, and RG1 sits at its edge (2/5), so it is read as noise.

## M1 stage 1 (study pe) not run: the review predicts its null; stage 2 starts with a diagnosis (2026-11-02)

Independent review `reviews/2026-11-02-m1-review.md`: PROCEED WITH CHANGES, with seven blocking items. Three make
the study unable to answer its question as written:
- **B1:** under either wind-tunnel file, history matching cannot see the guard (G3_value, unsafe in the default) or LA_diff
  (unsafe in `-pb`).
- **B6:** the held-out statistics were read in the parsimony exploration that chose M1, so they cannot be counted.
- **B7:** the gate will probably fail.
On substance the review finds that the evidence supports the rule's *form* being wrong, and its *settings* only on
forgetting:
- The ablation endpoints lie far outside any sensible box (KC_HALF 1e6; spacing off).
- Inside the box, lowering SP_G2 moves LA_diff away from its band.
- Every one-at-a-time move toward LA's band lowers G3 by .03–.06, which exceeds G3's edge-harm threshold in three cases.
- Only 5 of pd's 360 round-1 points had P2, LA, P8 and G3 in band together.
- Every ablation that brings P2, LA or P8 into band puts G3 at −.37 to −.40 at full size.
- AT5, G2 and RG1 are noise: each sits at 2/5 and becomes carried in 7–11 unrelated ablations.
The choice claim is corrected: removing attribution ties the memory core.
**Decision (delegated; David: "make decisions and test them").** Stage 1 is not run. Its likely result, no adoptable
setting, is predicted with evidence, and 720 runs plus the blocking fixes would buy only that confirmation.
**Stage 2 begins with a diagnosis:** why does every memory-core change that brings LA_diff or P2_achievement toward its
band lower G3_value? A trace on spent seeds, of the path from spacing and forgetting to G3's statistic and to LA's
(MC vs CR on the same components), comes before any form stub. Seeds 37–41 stay unspent. The review's non-blocking
items N1–N8 carry over to that stub: BETA_LAMBDA as P8's best mover, and reporting unsafe credited statistics such as
N2_bottom.

## M1 stage 2: diagnosis of the G3–LA link (2 Nov 2026; exploration on spent seeds 1–2, N 500, no counted statistic)

`traces/m1_g3_drivers.py`: per learner, maths, year 2 (as G3 reads it): gaming rate, accuracy on non-gaming attempts,
value, end-of-year prior_z. Base vs KC_HALF, FLOOR_FRAC, FAM_HALF_X, SP_G2 each ×1.5. The four base and FLOOR_FRAC
runs were repeated once and reproduced exactly.

| Arm | G3_value (seed 1 / 2) | paired shift vs base |
|---|---|---|
| base | −.300 / −.372 | |
| KC_HALF ×1.5 | −.339 / −.380 | −.039 / −.008 |
| FLOOR_FRAC ×1.5 | −.311 / −.420 | −.011 / −.048 |
| FAM_HALF_X ×1.5 | −.287 / −.345 | +.013 / +.027 |
| SP_G2 ×1.5 | −.329 / −.359 | −.029 / +.013 |

- **G3 is mostly attainment carried through value.** r(value, accuracy) .86–.90 and r(value, prior_z) .68–.74 in every
  arm, against V8E_r_value_pre's band .06–.32 (base-s2 full size .70–.73; V8E_stab_value .91 vs .43–.80). Gaming's
  partial correlation with value given accuracy and prior is −.07 / −.17 (base), against a raw −.30 / −.37;
  r(gaming, accuracy) is −.31 / −.34. So roughly three-quarters of G3_value is the gaming–attainment correlation, read
  through a value that copies attainment (the open coupling, QUEUE 4c-m3).
- **The memory constants' own shifts on G3 are within seed noise here** (signs disagree across seeds for SP_G2; FAM_HALF_X
  moves G3 away from its edge). The trade-off rests on the review's full-size ablations (space_off −.392, no_forgetting
  −.370, space_v7f −.404 vs base −.341), which move accuracy's spread with attainment, and through it G3.
- **Conclusion.** G3_value cannot discriminate memory-core forms while value copies attainment: a change that makes
  accuracy track attainment more (the direction LA and P2 ask for) moves G3 by construction. Using G3's partial
  instead would be changing a credited test to suit a candidate (PROCESS §10) and is not done. **M1 stage 2 (form
  redesign) is parked behind the value–attainment coupling**; G3 joins C4, LA and EE1 in 4c-m3's list of patterns that
  lean on value copying attainment, and any value redesign must report G3's raw and partial values. Seeds 37–41 unspent.

## M1 on a decoupled value: exploration (2 Nov 2026; spent seeds 0–2, N 500, local; `out/M1V-EXPLORATION.txt`)

Prompted by the diagnosis above: in stored runs with value decoupled (v8e…v8f) G3_value sits mid-band. Arms: the v8f
stack (V8E2, V8E4, VALUE_UNITS, V8E5, V8F) alone (`m1v-ctl`) and with FLOOR_FRAC ×1.5, KC_HALF ×1.5, SP_G2 ×1.5, all
three; comparator wt500-s2-base. Three-seed means (N 500):

| | base | v8f | +FLOOR_FRAC | +KC_HALF | +SP_G2 | +all three |
|---|---|---|---|---|---|---|
| LA_diff ([sealed]–[sealed]) | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| P2_achievement (≤ .80) | .823 | .838 | .841 | .844 | .863 | .837 |
| P8_pre_post ([sealed]–[sealed]) | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| G3_value (−.35 to −.12) | −.310 | −.219 | −.224 | −.218 | −.209 | −.243 |
| C4S_gap (≥ .15) | .215 | .068 | .120 | .116 | .079 | .132 |
| N2_bottom (≥ −[sealed]) | [sealed] | −[sealed] | −[sealed] | −[sealed] | −[sealed] | −[sealed] |
| live patterns passing ≥ 2/3 | 25 | 24 | 21 | 23 | 26 | 21 |

- **With value decoupled, G3 stops binding**: it stays at −.21 to −.24 under every memory change.
- **The memory core moves LA a long way but not into band**: −.24 for all three together, −.19 for FLOOR_FRAC alone,
  from a decoupled start .35 above the band. P2 does not move; P8 falls below its band (except SP_G2).
- **The binding failures move to C4 and N2.** C4 is lost in every arm (the v8f screen's NO-GO: C4's gradient rested on
  value-driven guessing, `out/V8E-TRACE.md`); memory changes recover part of the gap (.068 → .12–.13), not enough.
  N2_bottom and KP-b are lost under the forgetting changes.
- **Decision.** No memory-core setting is pursued on either base. The knot is C4's error generation: under a decoupled
  value, C4 needs the K41 process (partial knowledge mixing correct and misconception answers, Sadler sequence) in
  place of guessing. That is QUEUE C5's error-generation item, now first; LA's remaining gap is revisited on that base.
  Nothing here is a counted test of any later design (PROCESS §10); seeds 37–41 unspent.

## C4o stub: misconceptions ordered along attainment (2 Nov 2026; draft, before review; nothing run)

**Why** (triage PROCESS §13, TRIAGE-LOG.md): C4 passes on the base only through value-driven guessing (V8E-TRACE); on
the decoupled value it fails in every arm (M1 on a decoupled value). c4m's between-learner variety put the bottom in
band (.202) but concentrated the top too slowly (top .396 < .45; π₁ = lure_pick(frac) ≈ .54 at the top's frac) and
harmed EE1. The missing size is now partly measured, and it has a shape the model lacks: in ds1190's constructed
fraction answers the lowest attainers concentrate on the early, whole-number-extension error, which fades with
attainment (dominant share .44 / .41 / .21 by pretest third; extras/error-concentration). So the parameter
is a **function of attainment per misconception**, not one rule (collapsed heterogeneity): early misconceptions are
held strongly low and fade; the persistent one plateaus (strand K43 MV5, MV9–MV10, §122).

**Change** (flag C4O, default 0; requires MISVAR = 1; nothing new is drawn): mis_which's π₁ becomes
π₁(frac) = 1 / (1 + 2·a(frac)), a(frac) = 1 / (1 + exp(MIS_K·(frac − F_E))), the early misconceptions' activity, the
persistent one's being 1. At frac 0 (a ≈ 1) each of the three is equally likely, as in c4m; as frac passes F_E the
early ones fade and the persistent one takes over. MIS_K (4.0, the model's existing misconception steepness) is reused
so only F_E is new. Everything else is c4m r2's (three misconceptions, own stream, per learner × component, logged
option; C4O 0 reproduces c4m, MISVAR 0 the base).

**Candidate stack:** the decoupled value (V8E2, V8E4, VALUE_UNITS, V8E5, V8F) + MISVAR + C4O, with
HARNESS_1101/1101B. Comparator for harm: base-s2. Stated now: v8f's other screen harms (KP-b, NW-h) are inherited;
KP-b is not credited; NW-h is judged as usual and can block.

**New harness DS-C (the ds1190 analogue; patterns.py, flag HARNESS_DSC):** on a branch, thirds by the model's pretest;
one constructed-response sitting of every misconception component's trap items; among wrong first answers, the share
coming from the early misconception j = 2 (one named type, as ds1190's add-across is one), by third. Statistic:
DSC_ratio = top share / bottom share.

**Calibration (one constant, one row, spent seeds {0, 1, 2, 3, 4, 9}, N 500 then full size):** F_E so that DSC_ratio
lies in [.34, .60] (ds1190: addition .17/.49 = .34, pooled .21/.44 = .47; the band runs from the addition ratio to the
pooled ratio plus the pooled ratio's distance from it, rounded) and DSC's direction is falling (bottom > top on ≥ 5 of
6 seeds). Grid F_E ∈ {.1, .2, …, .9}. **Edge rule:** a fitted F_E at .1 or .9 stops the study (no adoption, report).

**Tests (seeds 37–41, full size; read only after calibration is frozen):**
- **C4 (Eedi's direction, out of sample for this mechanism):** C4S_bottom, C4S_top, C4S_gap in band on ≥ 3 of 5 and
  pooled. C4's statistic was not used to choose the form or F_E. Disclosed: C4's numbers have been read in every earlier
  C4 attempt, so this is a test of the form's prediction, not of a fresh target.
- **Prediction that could fail:** the same F_E gives both directions, DSC falling and C4S rising. Disconfirming: C4S_top
  < .45 pooled, or C4S_gap < .15, at the calibrated F_E.
- **EE1** (popular-wrong attraction; c4m harmed it): predicted unharmed, and judged by the standing harm rule.
- Standing scorer for all carried, credited patterns vs base-s2; harm table published either way.

**Detection floor:** before calibration, plant F_E = .3 and F_E = .7 on seed 0 and confirm the calibration grid
recovers each within ±.1 from DSC_ratio alone.

**What would end it:** an edge F_E; DSC not falling at any F_E; or the test failures above. Then C4 stays carried, not
credited, on the decoupled value, and the next question is whether ds1190's and Eedi's misconception types need
separate item kinds (which items encode which misconceptions), not one shared shape.

## C4o: review REDESIGN (2 Nov 2026; reviews/2026-11-02-c4o-review.md; nothing run)

The review's arithmetic is confirmed (π₁ at the top's frac among firers, .31: .62 / .56 / .51 / .42 at F_E .1 / .2 / .3
/ .5; MIS_K = 4 on a 0–1 scale is too shallow for "a ≈ 1 at frac 0"). Reaching C4S_top ≥ .45 would need F_E ≤ .05, past
the edge rule, and DS-C could not identify F_E (predicted ratio .80–1.02 against [.34, .60]). C4o is withdrawn.

**What the review changes in the reading of ds1190** (and corrects my summary of it): the top's fall in dominant share
is mostly errors becoming *untyped* (typed share .66 → .35), not the early misconception fading among misconception
errors (dominant share of typed errors .66 → .59, ratio ≈ .89). So the two sources disagree on the *systematic share*
itself: on Eedi's multiple-choice diagnostic items it rises with attainment (C4); on ds1190's constructed answers it
falls. The obvious moderator is the **response format**: on a multiple-choice item, a high attainer's slip or partial
answer can only land on an option, and elimination steers it to the lure (the model's lure_pick / USE_ELIM); on a
constructed item it lands anywhere. If that is the reason, C4's gradient is partly an instrument property, and the
model's MC elimination, not a change in what learners believe, is where it should come from.

**Next (exploration on spent seeds, no counted statistic):** on the decoupled stack with MISVAR, compute the ds1190
statistics (typed share, dominant share of typed errors, by pretest third) on constructed-response sittings, beside
C4S on multiple-choice sittings of the same components and learners. Which format reproduces which source's
direction, and how much of C4S comes through elimination, decides whether a redesign belongs in the answer process
(format) or in the misconceptions (belief). Any later stub carries the review's B3–B7.

## C4 format diagnosis (2 Nov 2026; `traces/c4_format.py`, `out/C4-FORMAT-TRACE.txt`; spent seeds 1–2, N 500; exploration)

After year 2, every learner answers each maths trap item (18–20) once per format on a branch (answer_kind, no
learning, no rapid guessing or effort floor), MISVAR on; thirds by end-of-year latent level. Two seeds, two bases
(coupled base, decoupled stack). Ranges over the four runs:

| Format | errors on trap items (bottom / top) | misconception share of errors (bottom → top) | persistent j = 1 share of misconception errors | eliminations among misconception errors |
|---|---|---|---|---|
| MC | .74–.79 / .32–.43 | .77–.79 → .74–.86 | .57–.59 → .66–.72 | .21–.24 → .23–.35 |
| MC, no elimination | same | .59–.63 → .48–.65 | .44–.46 → .47–.60 | 0 |
| CR | .90–.96 / .39–.58 | .46–.52 → .35–.51 | .44–.46 → .47–.60 | 0 |

- **Elimination is a quarter to a third of MC misconception answers** and adds about .2 to the systematic share in every
  third, slightly more at the top. It makes MC more systematic than CR (the direction Eedi vs ds1190 shows) but does not
  by itself make C4's gradient: the MC systematic share is flat (.78 → .78 on average).
- **CR sits near ds1190 at the top and below it at the bottom** (model .46–.52 bottom, .35–.51 top; ds1190 typed share
  .66 → .35): the model's CR gradient is flatter, not reversed.
- **The gap is the bottom on MC.** Eedi's lowest third has a systematic share near .30; the model's answer process gives
  ~.78 (any misconception) or ~.44 (the persistent one alone) without the guess routes. C4's base pass came from
  low-value guessing filling that gap (V8E-TRACE).
- **So the open question is what makes low attainers' MC errors unsystematic on Eedi** while their CR errors in ds1190
  are systematic (.66). Candidates, each with a source to check before any stub: (a) disengaged answering on a
  low-stakes homework platform, driven by low expectancy rather than value (control-value theory, K9; the v8e2 plan
  item 3); K41 sized guessing at ≤ ~25% (likely < 10%) of low attainers' dispersed errors, which would leave most of the
  gap; (b) MC-specific: an attractive non-target distractor that partial knowledge lands on (the c4m structure), whose
  share at the bottom is the K43 GAP; (c) a difference between the samples (Eedi ages 10–13 across topics; ds1190 one
  task after practice). Nothing here is a counted statistic.

## C4: slip-recovery counterfactual (3 Nov 2026; `traces/c4_format.py`, `out/C4-FORMAT-TRACE-2.txt`; spent seeds 1–2, N 500)

Expected-share S on the answer process alone (no rapid guesses or effort floor), MISVAR on; "recover": each
non-misconception wrong MC answer turned right with the answer's own chance (a re-solve when one's own answer is not
offered; K51 format mechanism). Ranges over two seeds × two bases:

| | bottom | middle | top |
|---|---|---|---|
| S, MC | .29–.31 | .31–.48 | .43–.51 |
| S, MC with recovery | .31–.34 | .35–.54 | .52–.57 |
| MC accuracy added on trap items | +.066 to +.074 | +.059 to +.082 | +.031 to +.066 |
| S, MC without elimination | .12–.13 | .09–.24 | .17–.29 |

- **The answer process already gives Eedi's bottom** (.30; Eedi M4 .30, within-question S2 .39) and a top near the lower
  edge (.43–.51 vs band .45–.77). Elimination onto the lure carries most of the top's concentration (without it .17–.29).
  So c4m's harness value (top .396) loses ~.05–.1 to something the answer process does not include: the practice logs'
  rapid guesses and effort-floor answers at the top.
- **Slip recovery adds +.06 to +.09 at the top and +.02 to +.03 at the bottom.** It is a real but partial lever, and it
  makes MC easier: +3 to +7 points on trap items, more on ordinary items, where nothing is a misconception. LA (MC − CR)
  is already above its band (base .85, decoupled 1.12), so recovery cannot be added alone; the MC advantage would have to
  be rebalanced (recognition, FAM_REC), and LA becomes a calibration row of that change.
- **Next, in order:** (1) which of the top's practice-log MC errors are rapid guesses or effort-floor answers, and
  whether K51's disengagement sizes (.004–.10 of responses) allow that many at the top; (2) only then a stub, choosing
  between "fewer disengaged answers at the top" (if the model's rate exceeds the sourced one) and slip recovery with a
  rebalanced recognition route.

## C4: the top's practice-log errors (3 Nov 2026; `traces/c4_error_composition.py`, `out/C4-ERROR-COMPOSITION-3NOV.txt`; spent seeds 1–2, N 500, MISVAR on)

Wrong answers on year-2 MC trap items by leave-one-out third (misconception / guess / other):
- **Top:** .69–.71 / .12–.14 / .16–.19 on both bases.
- **Bottom:** decoupled .57–.61 / .26–.28 / .13–.16; coupled .39–.43 / .48–.52 / .09.

At the top's trap-item error rate (≈ .35), guesses are ≈ .04–.05 of its responses. That is inside K51's sourced
disengagement range (.004–.10 of responses), so **guessing at the top is not excessive and is not the lever**. The
top's dilution is mostly "other" wrong answers (.16–.19), the errors slip recovery removes. The decoupled bottom guesses
at ≈ .20 of its responses, above the sourced range; its S is already in band, so this is reported, not acted on here.

## C4r stub: MC slip recovery with the MC advantage held fixed (3 Nov 2026; draft, before review; nothing run)

**Why.** K51's format mechanism: when a learner's own answer is not among the options, able learners re-solve and recover
from slips, while non-masters guess or plug in (Katz et al. 1996; Rebello & Zollman 2004; Birenbaum & Tatsuoka 1987).
The counterfactual gives +.06 to +.09 at the top and +.02 to +.03 at the bottom.

**Change** (flag SLIP_REC, default 0; response.observed): on MC, a production failure is re-solved once, with the
same production chance q, before recognition and guessing:
q_mc = q + (1 − q)·q·SLIP_REC.
- No rng is drawn; at 0 the arithmetic is unchanged and the base is byte-identical.
- A fired misconception answer still overrides on trap items, as now, so recovery reaches only non-misconception
  failures.
- CR is untouched.

**Holding the MC advantage fixed.** Recovery makes MC easier, and LA (MC − CR) is already above its band. So FAM_REC
(recognition, [sealed]) is refitted so that LA_diff equals the comparator's LA_diff, within one comparator seed SD.
- LA_diff is a calibration row of this change, not a test.
- The net effect is to move part of MC's advantage from recognition (proportional to familiarity, flat in ability) to
  re-solving (proportional to q, favouring the able).
- Grid FAM_REC ∈ {.20, .25, …, .60}.
- Edge rule: a fit at .20 stops the study.
- Tie-break: the in-band value nearest .6.

**Stack and comparator** (review B5).
- Candidate: the decoupled stack (V8E2, V8E4, VALUE_UNITS, V8E5, V8F) + MISVAR + SLIP_REC (+ refitted FAM_REC), with
  HARNESS_1101/1101B.
- Comparator for every harm and shift: the same stack without SLIP_REC (the stack null), not base-s2.
- The stack is not adoptable on its own (v8f). Passing establishes C4's mechanism on the decoupled value; adoption waits
  for the value redesign, and the result is reported as that.

**Calibration.** Spent seeds {0, 1, 2, 3, 4, 9}: N 500 for the grid, then full size at the chosen value.

**Detection floor** (review B6). Plant FAM_REC = [sealed] on seeds 0–[sealed] The grid must recover [sealed] ± [sealed] from LA_diff on
seeds 3, 4 and 9, against their seed noise.

**Prediction, not a counted test** (review B3: C4's numbers shaped the form).
- On seeds 37–41, full size, the C4S top mean rises by +.04 to +.10 over the stack null (the counterfactual's range,
  shrunk by FAM_REC's refit).
- The bottom rises by ≤ .04.
- The top is in band (≥ .45) pooled.
- Disconfirming: a top shift < +.02, or top < .45 pooled.
- Reported against the within-question Eedi S as well (bottom .39, top .63, gap .23; the difficulty-sources study).

**Guards.**
- **EE1 harm stops the study** (review B4: EE1 is not credited, so the standing rule would not block it).
- The standing scorer runs for all carried, credited patterns against the stack null, with the 4/5 pass rule (review B7).
- DSC-like CR statistics are reported. ds1190's falling CR shape must not reverse: CR is untouched, so it is predicted
  unchanged.
- Seeds 37–41 unspent until calibration and floor are committed.

**What would end it:** an edge FAM_REC; a failed floor; EE1 harmed; the top prediction disconfirmed. Then the remaining
lever is the concentration among the top's misconception answers (π₁ in mis_which), which has no sourced size (K43 GAP).

## C4r: review REDESIGN, withdrawn (3 Nov 2026; reviews/2026-11-03-c4r-review.md; nothing run)

The review computed the outcome from committed numbers:
- **The stub's rule is not the counterfactual's mechanism.** Raising p in `response.observed` also shrinks the pool that
  eliminations are drawn from (world.py ~1476, ~1801), so it recovers eliminations onto the lure, which C4S counts as
  misconception answers, more at the top.
- **The counterfactual itself is withdrawn as a size.** It recovered only "other" errors and used the observed p
  (≈ .68–.70 at the top), not production q (≈ .41–.45). The reviewer reproduces its numbers exactly and finds the
  stub's rule moves the top by −.03 to +.01, below the stub's own disconfirming threshold.
- **The calibration row is unreachable.** Form 6101's lures average .674, so recognition adds less on LA than recovery
  does; holding LA_diff would need FAM_REC < [sealed]
- **EE1's stop could not fire.** EE1 passes 2/5 on the MISVAR stack, so it is not carried there.

C4r is withdrawn.

**Where C4 stands.** On the decoupled value with MISVAR, the bottom is in band and the top sits at ≈ .40 against .45.
Guesses at the top are within sourced rates, and slip recovery as specifiable does not move it. The remaining lever is
the concentration among the top's misconception answers (π₁), which has no sourced size (K43 GAP). C4 is carried, not
credited (it does not veto), so it stops here as a **disclosed miss with an unsized mechanism** until a source sizes
π₁. The C4 work did settle three things that stand:
- C4's gradient survives equal weights and counts in Eedi;
- constructed-response errors disperse with attainment (ds1190);
- C4 passed on the coupled base for the wrong reason.

## Triage lesson (3 Nov)

Two stubs in a row (C4o, C4r) were rejected on arithmetic a reviewer did from committed numbers in minutes. PROCESS §13
gains a rule: before any stub goes to review, its author computes, from committed outputs, (a) whether every
calibration row is reachable inside its grid, (b) the prediction under the exact rule as it will be coded, not a proxy,
and (c) whether each guard can fire on the comparator.

## Value decoupling on the current base: screen (3 Nov 2026; spent seeds 0–4, full size; `vd-s2` vs `base-s2`; `out/VD-S2-SCREEN.txt`; not a verdict)

The decoupled stack (V8E2, V8E4, VALUE_UNITS, V8E5, V8F with r4's b_V .05 / b_I .15; no MISVAR), with HARNESS_1101/1101B,
re-run on the current code (S1 and S2 adopted since v8f's NO-GO screen). It was scored with the standing scorer against
base-s2, the same seeds and the same batch era.
- **All 14 v8f calibration rows are in band** (pooled, five seeds). Base vs vd-s2:
  - r(value, pre) .716 → .286 (band .06–.32);
  - value stability .913 → .606 (.43–.80);
  - r(value, beta) .943 → .631;
  - r(SC, pre) .693 → .381;
  - r(effort, pre) .561 → .301;
  - TE1 .752 → .133;
  - ach → value .112 → .101;
  - the other seven in band in both.
- **Harm, current rules:** no credited carried pattern harmed. The two not credited, C4 and KP-b, are harmed (C4S_gap .230
  → .098; disclosed).
- **NW-h under its old rule** (disclosure required by the right-reason audit): base 3/5, stack 2/5, harmed. Under the
  corrected rule: 5/5 → 5/5.
- **Failing statistics brought into band** (base → stack):
  - B1_test [sealed] → [sealed];
  - P2_self_concept −.139 → .219;
  - P4_novice [sealed] → [sealed];
  - P8_pre_gain [sealed] → [sealed] (the attainment-linked fan P8b, K21);
  - H1_bottom and P1_share edge just out ([sealed] vs ≤ [sealed]; [sealed] at the band's top).
- **Also known from earlier today:** on this stack G3_value is mid-band (−[sealed] to −[sealed]) and LA_diff worse (≈ [sealed] at N 500).

**Reading.** With S1 and S2 in, the value decoupling's only remaining blocks are patterns now not credited (C4 for the
wrong-reason pass, KP-b for its teacher-refutation route) and NW-h's pre-correction rule. Each was decided by its own
evidence and disclosed as the right-reason audit required. This is a screen on spent seeds, not a verdict. **Next: v8f
r5**, a re-registration on the current base with:
- the right-reason audit's disclosures (C4, KP-b, NW-h old and new);
- PROCESS §13 rule 8's feasibility arithmetic;
- counted tests named before any run;
- the test on the reserved seeds 32–36, independent review first.

## v8f r5, step 1: size b_I with b_V at zero (stub, 3 Nov 2026, before any run; calibration on spent seeds)

Required by v8f r3's finding (TE1 carried by subject value → test effort, unsourced, K42) and its own prescription: a
stub sizing the test-importance weight b_I with b_V at its natural zero, before any exploration. Rule 8 (feasibility),
from committed numbers:
- TE1 with b_V 0, b_I .15 on the old base was .039 pooled (band .05–.30); with b_V .05 it is .133 on the current base
  (vd-s2), so b_V carried ≈ .09 of it.
- Whether b_I alone can lift TE1 past .05 is not computable from committed outputs: the trait acts on scores only
  causally, while value also correlates with attainment. So this sweep is the feasibility check, and it can fail.

**Runs.** V8E2, V8E4, VALUE_UNITS, V8E5, V8F with V8F_BV = 0 and V8F_BI ∈ {.15, .25, .40, .60}, HARNESS_1101/1101B,
full size, spent seeds 0–4 (20 runs, local; `out/consolidate/v8f-bi-jobs.txt`, tags `bi-015` … `bi-060`).

**Rule, fixed now.**
- The chosen b_I is the smallest grid value at which TE1 and TE3 are in band pooled over 0–4 and the other 12 v8f
  patterns calibration rows stay in band.
- Edge rule: if only .60 qualifies, or none does, step 1 stops and v8f r5 is not drafted (b_I's range has no source
  above that; K42 sizes test-taking effort effects at ≈ .1–.2 SD of scores).
- Reported for every arm:
  - the standing scorer's harm table against base-s2;
  - AT4_r per seed (at its edge on the stack: [sealed]–[sealed] on three of five seeds, a known high risk for the counted
    test);
  - TE1 per seed.
- Nothing here is counted. The counted run is v8f r5 on 32–36, drafted only if step 1 passes, with its own review.

## v8f r5, step 1: result (3 Nov 2026; `out/V8F-BI-SWEEP.txt`; spent seeds 0–4, full size, b_V = 0)

| b_I | TE1 pooled (band [sealed]–[sealed]) | TE3 pooled ([sealed]–[sealed]) | other 12 rows | credited harm vs base-s2 | AT4_r per seed (edge [sealed]) |
|---|---|---|---|---|---|
| .15 | .040 (out) | .039 | in | none | .055 .055 .051 .073 .083 |
| **.25** | **.069** | **.068** | **in** | **none** | .057 .054 .051 .072 .083 |
| .40 | .115 | .114 | in | none | .056 .048 .051 .074 .082 |
| .60 | .191 | .190 | in | none | .054 .040 .051 .073 .078 |

**By the rule fixed in the stub, b_I = .25** (the smallest qualifying grid value, interior, not .60). Step 1 passes, and
v8f r5 is drafted with b_V = 0, b_I = .25. TE1 now comes from the test-importance trait, the route K42 sources, with
subject value's weight at its natural zero.

Two risks to carry into r5:
- **TE1 replication.** Per-seed TE1 at .25 is .063 / .111 / .084 / .005 / .079 (SD ≈ .04). Pooled over five new seeds
  its SE is ≈ .018, so P(pooled < .05) ≈ .15.
- **AT4.** It sits on its edge whatever b_I is: three of five seeds within .007 of .05.

## v8f r5, step 1: amendment (3 Nov 2026, before any 32–36 run; rule 8 feasibility)

Rule 8's check of r5's other calibration rows found one outside its band at b_I .25 on spent seeds 0–4
(`out/V8F-SC-BI025.txt`). The other 13 self-concept and reciprocal rows are in band.
- **DC3_near_ratio** is .154 against a band of −.05 to .15. At v8f r4's calibration (b_V .05, b_I .15) it was .146.
- Per seed it is .192 / .157 / .112 / .129 / .180 (SD .034), so a five-seed mean has an SE of ≈ .015, and .004 over the
  edge is within noise.

**Amendment, stated before the larger b_I values are read:** step 1's rule counted only the 14 patterns rows, but r5's
verdict needs every calibration row. The rule now counts all of them, which tightens it: b_I is the smallest grid value
at which all 14 patterns rows and all 14 self-concept and reciprocal rows are in band pooled over 0–4.
- The edge rule is unchanged: if only .60 qualifies, or none does, r5 is not drafted.
- Self-concept runs at b_I .40 and .60 are running (`out/consolidate/sc-bi-more-jobs.txt`).
- If no b_I qualifies only because of DC3 (within one SE of its edge at every value), that is reported as a replication
  risk (P(fail) ≈ .4–.6 on 32–36), and r5 is not drafted on a known coin flip.

## v8f r5, step 1: amended rule not met; r5 not drafted (3 Nov 2026; `out/V8F-SC-BI-ALL.txt`)

DC3_near_ratio, pooled over spent seeds 0–4, by b_I: .154 (.25), .155 (.40), .159 (.60), against an upper limit of .15.
Every other self-concept and reciprocal row is in band at all three. The move comes from b_V = 0 itself
(.146 at r4's b_V .05), not from b_I. So no b_I qualifies, and the only reason is DC3, within one SE (.015) of its edge.
Under the amendment this is a replication risk (P(fail) ≈ .5 on 32–36), and **r5 is not drafted.** Seeds 32–36 are
unspent.

**DC3 near is not noise around a good fit:**
- Its sources (Marsh et al. 2015, via K14) give near/matching ratios of −.02 and +.08.
- The band (−.05 to .15) was derived wide around them.
- The model has sat at its upper edge in every value version (.152 on seeds 1–4 in v7w3; .146 in v8f r4).

So the self-concept structure's near-domain comparison is a persistent, modest miss that the value decoupling exposes,
not causes.

**A structural question for David:**
- (a) run r5 as a known coin flip;
- (b) fix the near-domain comparison first, a mechanism change with its own stub, targeting the sourced .08 rather than
  the band's edge;
- (c) a blind target review of DC3's band, which by PROCESS §10 could not serve v8f unless David decides it as project
  lead, as he did for C4.

The author's recommendation is (b), because the miss is persistent and predates v8f.

## DC3 near: diagnosis (3 Nov 2026; `traces/dc3_near.py`, `out/DC3-NEAR-TRACE.txt`; spent seeds 0–1, full size, v8f stack at b_V 0, b_I .25; exploration)

Year-1 dimensional-comparison rows (observed self-concept readout) with achievement read three ways:

| Achievement read as | DC3 near (sources −.02, +.08; band −.05 to .15) | DC3 far (−.25 to −.05) | DC2 far (−.15 to −.03) | near-pair achievement r |
|---|---|---|---|---|
| registered tests | .157 / .192 | −.088 / −.161 | −.039 / −.073 | .82–.83 |
| latent level | −.030 / −.026 | −.32 / −.33 | −.35 / −.37 | .955 |
| practice accuracy (grade-like) | −.003 / .029 | −.26 / −.29 | −.24 / −.27 | .88 |
| tests, V8F_CS = 0 (self-concept's route into value cut) | .219 / .154 | | | |

- **The near miss is measurement, not mechanism.** The update has no near assimilation (C = 0), and on the latent level
  or on grade-like accuracy the near ratio is ≈ 0, where the sources put it. Only the registered tests give ≈ .15–.19:
  - the own-domain test misses part of own achievement, and the near test, correlated .82 with it, picks up the rest;
  - cutting self-concept's route into value (V8F_CS = 0) does not lower it, so the feedback route is not the cause.
- **The source's instrument is grades.** Marsh et al. 2015 used midterm grades as single indicators in a latent SEM
  (K14 1.4). The harness's use of separate tests is a mismatch with the source, PROCESS §13's "not a real miss" class.
- **But the far contrast is then too strong.** On grade-like accuracy, DC3 far (−.26 to −.29) and DC2 far (−.24 to −.27)
  fall outside their bands. The contrast weight A (.40) was fitted on the test-based harness, so it absorbed the test
  noise. A harness matched to the source would need A refitted.
- **PROCESS §10.** A harness correction prompted by v8f's failure cannot serve v8f unless David decides it as project
  lead, as he did for C4. So this is put to him with the evidence, not acted on.
  - **If he decides it:** the harness reads grade-like class accuracy for DC1–DC3 and BF; A is refitted on that harness
    on spent seeds; then v8f r5 is drafted.
  - **If not:** v8f r5 runs as a coin flip on DC3 near, or waits for a different fix.

## DC rows on grades: David's decision and the A refit (stub, 3 Nov 2026, before any run)

**Decision (David, 3 Nov, as project lead; prospective; disclosed under PROCESS §10).** The dimensional-comparison
rows DC1, DC2 and DC3 read achievement as the source did: grade-like class accuracy, the proportion correct over the
school year's practice so far (`explore_selfconcept.grades`), not separate tests (Marsh et al. 2015 used midterm grades;
K14 1.4; diagnosis "DC3 near: diagnosis").
- DC4, DV1, BF1, BF2, RE1–RE4 and P2-SC keep their current readouts. DC4 and DV1 read no achievement. BF and RE come
  from test-based sources.
- The correction was prompted by v8f's calibration (DC3 near). It is the project lead's decision, not a correction under
  §10, and v8f r5 must say that it passes, if it does, partly because of it, and give DC3 near on the old harness beside
  the new.

**Implementation.** `explore_selfconcept.py` writes `observed_grades` and `latent_grades` beside the registered rows,
on its own readout stream (seed + 9920). The existing rows keep their draws. Check: at A .40 on seeds 0–4 the existing
`observed` rows must equal `explore-selfconcept-sc-bi025-seed*.json` exactly.

**Refit of A** (the far-contrast weight, fitted on the test harness, which absorbed test noise):
- **Arms:** grid A ∈ {.15, .20, .25, .30, .35, .40} on the r5 candidate stack (V8E2, V8E4, VALUE_UNITS, V8E5, V8F,
  b_V 0, b_I .25), spent seeds {0, 1, 2, 3, 4, 9}, full size, 36 runs, local and resume-safe.
- **Rule:**
  - A is the grid value whose pooled six-seed means put every v8f self-concept and reciprocal row in band (DC rows on
    the grade readout).
  - Tie-break: nearest .40.
  - Edge rule: a fit only at .15, or none, stops it and is reported.
  - The 14 patterns calibration rows are re-checked at the chosen A with patterns.py on seeds 0–4 before r5 is drafted
    (rule 8).
- **Feasibility from committed numbers:** at A .40 on the grade readout, DC3 near is −.003 / .029 (in band), but DC3 far
  is −.26 / −.29 (band −.25 to −.05) and DC2 far −.24 / −.27 (−.15 to −.03), both too strong. Lowering A weakens the far
  contrast, and it also lowers DC4 (now .22–.25, floor .15) by raising far-pair self-concept correlations. So the
  feasible window is bounded on both sides, and the sweep tests whether it exists.

## DC rows on grades: A refit result, r5 still blocked (3–3 Nov 2026; `out/DC-A-SWEEP.txt`; spent seeds {0,1,2,3,4,9})

On the grade readout, every A from .15 to .40 leaves the far rows out:
- DC2 far: −.213 / −.215 / −.222 / −.227 / −.233 / −.244 (band −.15 to −.03);
- DC3 far: −.253 to −.271 (band floor −.25);
- DC2 gap at A .30 and .40, and P2-SC at A .15;
- DC3 near is ≈ 0 throughout (−.021 to .000; sources −.02 and +.08);
- DC4 stays in band (.213–.229).

**By the fixed rule no A qualifies, so r5 is not drafted.** The far contrast on grades is insensitive to A, so the
contrast weight is not its cause.

**Diagnosis in progress: achievement is too general across domains.**
- The model's near-pair grade-like accuracy correlates .88 and latent levels .955 (DC3 near trace). The source's grades
  correlate .42–.57 (Marsh et al. 2015 S1).
- Maths–verbal test r (P2_achievement, a failing calibration row): base-s2 .807–.829, decoupled stack .838–.859, against
  a band of .55–.80.
- With predictors that collinear, the multi-domain regression's cross paths swing in sign and size. That is the shared
  cause of DC3 near on tests (+.15) and DC far on grades (−.22).
- Decoupling value raises the cross-domain correlation, because value no longer differentiates domains through
  attainment.

So the knot behind P2_achievement, the DC rows and r5 is one property: what makes a learner's achievement the same
across subjects. Next: a trace of the components of each domain's level (general ability, domain aptitude, shared
effort and time) on spent seeds; then a stub.

## General factor across subjects: trace (3 Nov 2026, ~05:00; `out/GENERAL-FACTOR-TRACE.txt`; spent seeds 0–1, full size, r5 stack)

| Arm | near-pair test r | near-pair grade-like (practice accuracy) r | DC3 far on grades | DC2 far on grades |
|---|---|---|---|---|
| stack | .82 / .83 | .88 / .88 | −.29 / −.26 | −.27 / −.23 |
| SP_FAIL = 1 | .70 / .71 | .88 / .87 | −.27 / −.24 | −.24 / −.22 |
| APT_S = .6 | .80 / .80 | .87 / .88 | −.27 / −.24 | −.24 / −.20 |
| both | .72 / .71 | .86 / .88 | −.26 / −.26 | −.23 / −.22 |

- **SP_FAIL = 1 brings the test correlation into P2's band** (.82 → .70, as on 31 Oct). The general factor in tests
  partly comes from memory's failure shrink. This stands for the M1 / P2 work, with the 31 Oct review's caveat: K7 does not
  support SP_FAIL = 1 as such; the question is corrective feedback in practice.
- **The grade proxy does not move under any arm** (r .86–.88), and neither do the far DC rows on it.
- **Raw practice accuracy is not a valid stand-in for a grade.** Real grades contain more than achievement (K52 §1:
  grade–test r ≈ .45–.68; completion, conduct and teacher leniency, which differ by subject and teacher). The source's
  grades correlate .42–.57 across subjects; the proxy correlates .88.
- **So yesterday's harness decision needs one more step to mean what was intended.** Reading DC rows "as the source did"
  needs a grade, not accuracy. Recorded as a correction to the implementation of David's decision, not to the decision.
- The latent-level column of the trace is not informative: a domain's mean theta includes untaught components whose
  levels are their general starting values.

**Next (measurement model, not behaviour):** a teacher grade object in the harness, sized on K52.
- grade = achievement (practice accuracy) + a completion and conduct part (a learner trait) + teacher leniency
  (class × subject) + noise;
- two targets: grade–test r ≈ .55 (K52 .45–.68) and cross-subject grade r ≈ .42–.57 (Marsh et al. 2015 S1);
- rule 8 first, on committed outputs, to check both are reachable;
- grade-linked stakes and grade-without-performance routes (K52 §2–3) are a later design with their own stub.

## Teacher grade in the harness (stub, 3 Nov 2026, before any run; measurement model only)

**Why.** David's decision (3 Nov) was that the DC rows read achievement as their source did, from grades. Practice
accuracy is not a grade: it correlates .88 across near subjects against the source's grades at .42–.57, and moves under no
model arm ("General factor across subjects: trace"). Real grades are part achievement, part completion and conduct, part
teacher and noise (K52 §1).

**Form** (explore_selfconcept, own stream seed + 9930; nothing in world.py; no behaviour reads it):
grade_d = √s · z(practice accuracy_d) + √c · z(π) + e_d, with e_d independent per learner and domain, scaled so var = 1.
- **Two targets, both sourced and neither a DC row:**
  - grade–own-test r = .55 (K52 §1: .45–.68, US Grades 5–12);
  - near-subject grade r = .50 (Marsh et al. 2015 S1: .42–.57 across subjects).
- **Solved analytically before any run**, from the committed trace's model correlations (accuracy–own test .873,
  accuracy across near subjects .882, accuracy–π .357, π–test .246): s = .284, c = .118, the remainder noise.
- **Feasibility (rule 8):** solvable inside 0 < s, c and s + c < 1; that is the arithmetic.
- **Disclosed:** class × subject teacher leniency is folded into e_d. A per-class term would also move class means, which
  the BF rows read from tests, and has no size in K52.

**Check, then prediction** (spent seeds {0, 1, 2, 3, 4, 9}, six runs, r5 stack, A .40):
1. **Calibration check:** the two targets replicate on the runs (grade–test r within .45–.68; near-subject grade r
   within .42–.57). If not, stop and report.
2. **Prediction**, DC rows not used to fit: DC1, DC2 far, DC2 gap, DC3 near and DC3 far on the grade readout all in
   band, pooled. Expected: weaker cross paths throughout, because grades carry 72% non-achievement variance; DC3 near
   ≈ 0; the far ratio less negative. Disconfirming: any DC row out of band, which stops r5 and is reported.
3. If both pass, the 14 patterns rows are re-checked on patterns.py at this stack (rule 8), and r5 is drafted with this
   harness disclosed (DC3 near on the test harness and on accuracy beside it).

## Harness corrections from the triage (stub, 3 Nov 2026; `out/FAILING-TRIAGE-2026-11-03.md`; report-only keys, before any run)

The harness-versus-source audit found three mismatches that are cheap to fix. None was prompted by a candidate: the
audit covered all 29 failing patterns. Each new key is written beside the old one, which keeps deciding until an
independent review approves the swap. The new keys draw after the old ones, so every existing statistic is unchanged
(checked on the rerun: all old keys must equal base-s2's exactly).
- **Z1 (Bastani et al. 2025, answer AI vs hint AI).** The unassisted test sampled components 0–6, while the unit
  practised one or two, so the effect was diluted about 7×. The source's exam covered the unit's own material.
  New: `Z1_*_test_unit`, a fresh form (3002) on the practised components only. Same bands.
- **LC (Kibble & Johnson, Bloom level vs difficulty).** Level 0 is the MC format (world.py:908), so ρ measures MC
  ease. The source's items were all one format. New: `LC_rho_cr`, ρ within constructed-response items (recall vs
  applied). Same band.
- **KP-c (Bao & Redish model density).** The model pooled all learners; the source computes per class.
  New: `KPc_l1_class`, `KPc_ratio_class`, the means over classes with ≥ 20 learners. Same bands.

**Rule fixed now.** A swap is proposed to review only if the new key passes pooled over base-s2's seeds 0–4. Each
swap's effect on the carried list is reported for every candidate since 1 Nov: a pattern newly carried by a corrected
harness counts from the next registration on, never for one already run.

## Teacher grade in the harness: result (3 Nov 2026; `out/TEACHER-GRADE-CHECK.txt`; spent seeds {0,1,2,3,4,9})

- **Calibration check passed:** grade–own-test r .554 (target .55; K52 .45–.68), near-subject grade r .506 (target .50;
  Marsh S1 .42–.57).
- **Prediction disconfirmed** (DC rows on the teacher grade, pooled):

  | Row | Value | Band | In band? |
  |---|---|---|---|
  | DC1 | +.097 | | yes (just) |
  | DC2 gap | +.054 | | yes |
  | DC2 far | +.043 | −.15 to −.03 | no |
  | DC3 near | +.492 | ≤ .15 | no |
  | DC3 far | +.217 | ≤ −.05 | no |

  DC4, DV1, BF1 and BF2 are in band. **As registered, r5 stops here.**
- **Why.** The model's self-concept is formed from practice accuracy (`zs`, world.py ~1881), not from grades. A grade
  that is 28% achievement shrinks the matching path. Its shared conduct part (π) also ties self-concept to every
  subject's grade, so the ratios blow up and far paths turn positive.
  In the source's world, students form self-concept partly from the grades they receive: the I/E model's contrast is a
  comparison of one's own *marks* across subjects (Marsh 1986; Möller & Marsh 2013). So matching the source's readout
  without matching what self-concept reads is incoherent. Measured on grades, the DC pattern needs a learner whose
  self-concept is fed by grades.
- **Lessons:**
  - The prediction could fail and did.
  - Rule 8's arithmetic checked only that the calibration was reachable, not what it implied for the rows; it should
    have included the matching-path shrinkage, which is computable from the shares.

**Where this leaves r5 (a structural fork; pre-escalation review before David):**
- (a) DC rows back on tests: DC3 near a coin flip (.154 vs .15).
- (b) A grade-feedback mechanism: self-concept formed partly from grades (David's grades note, K52), then DC rows on
  grades. A design of its own.
- (c) r5 with the DC rows report-only. That needs David's decision, since it is prompted by this candidate.

## Blind target review: P7, RG1, G2, AT2 (3 Nov 2026; reviews/2026-11-04-target-review-P7-RG1-G2-AT2.md)

Prompted by the failing-pattern triage, not by a candidate, so these are ordinary corrections (PROCESS §10),
prospective: they count from the next registration, never for one already run. The reviewer reported two blindness
breaches (the H1 strand quotes the model's P7 value; a README grep showed an RG1 value) and answered them
conservatively, making P7a report-only rather than proposing a band.

Applied now (targets.py):
- **P7_item_ratio:** in doubt (report-only).
- **G2_heavy:** in doubt (report-only).
- **AT2_r:** in doubt (report-only).
- **G2_partial:** band → (−[sealed], −[sealed]), Baker et al. 2004's own [sealed] interval.
  *Correction, 27 Nov 2026 (dated; the line above is left as written): the interval is not printed by Baker et al. (2004); it is the simulator's Fisher interval of their partial r (n 70), as targets.yaml says.*

Recorded, applied with the next harness flag (they change pass rules or harness code):
- **RG1:** pass rule → sign check, bottom-third share of rapid guesses > 1/3 (all sources sign-only; the .50 had none).
  The ID RG1 also means different things in K35, K42 and K49, to be disambiguated.
- **G2_share:** weight by response time (the source counted time, the harness counts attempts).
- **P7_level_ratio:** band stands; the source is corrected to graph-state M3 / grey-box ([sealed] XES3G5M, 0.63 Eedi), and
  ASSISTments' 0.06 is excluded because its level floor fails.

## Pre-escalation review of the DC fork (3 Nov 2026; reviews/2026-11-04-pre-escalation-dc-rows.md): ESCALATE no, not yet

- **No source matches the harness in full.** Marsh et al. 2015 is a multilevel model of 51 classes on grades; the
  harness is a single-level regression on tests. The tests-versus-grades mismatch is K14's own and predates v8f.
- **Correcting for test unreliability moves the failure** (DC3 near → ≈ 0, far rows out), as the grade readout did.
- **New finding:** SP_FAIL = 1 lowers the test r .82 → .70 while DC3 near on tests rises, so collinear tests are not the
  shared cause. The binding property is that practice accuracy, which self-concept reads, is very general (.88).
  DC3 near on tests ranges .019–.159 across settings of the same form, so it cannot judge the comparison structure.
- **Option (a) is rejected** (a pass for the wrong reason, against the amendment). **(b)** is best grounded but large.
  **(c)** needs David.

**Cheaper steps first, running now** (from the next registration on, not v8f, under PROCESS §10):
- **(d3)** DC rows within class: predictors and self-concept centred on class means. The far rows carry an offset of
  ≈ −.2 that A cannot explain; that is plausibly the class term a single-level regression leaves out.
- **(d1)** each readout's class share of variance and its within-class near-pair r.
- **(d2)** Jansen et al. 2015 in full for test-based near and far paths, and whether Marsh 2015's paths are within-class
  (literature agent).

These are explore_selfconcept keys `within_class_*`, `class_share_*` and `within_class_near_r_*`, on their own
stream, with six runs on spent seeds (tag wc) after base-s2h. David is asked only if r5 is still blocked after they
report. Then the question will be: may r5 be registered with DC1–DC3 report-only and disclosed, with the corrected
harness and any grade-feedback design taking effect from the next registration? He is told now that his 3 Nov
decision ("read grades") cannot be carried out as intended without (b).

## Harness corrections from the triage: result (3 Nov 2026; `out/TRIAGE-HARNESS-FIXES-RESULT.txt`; base-s2h, spent seeds 0–4)

Every existing statistic is identical to base-s2 on all five seeds.

| Old key → new key | Band | Old pooled (seeds in band) | New pooled (seeds in band) |
|---|---|---|---|
| LC_rho → LC_rho_cr | −[sealed] to [sealed] | [sealed] (0/5) | **[sealed] (5/5)** |
| Z1_answer_test → _unit | −[sealed] to −[sealed] | [sealed] (0/5) | −[sealed] (2/5) |
| Z1_hint_test → _unit | −.03 to .03 | +.009 (5/5) | +.003 (4/5) |
| KPc_l1 → _class | .70 to .85 | .641 (0/5) | .672 (0/5) |
| KPc_ratio → _class | 3 to 5 | 1.99 (0/5) | 2.41 (0/5) |

- **LC:** passes. Proposed for review as the deciding statistic.
- **Z1:** the test parts pass pooled, but the pattern still fails on its practice condition on every seed: hint AI should
  raise practice performance more than answer AI (Bastani et al. 2025: +127% vs +48%), and the model has it the other
  way. That is a mechanism question, not a harness one; queued. The unit test is proposed for review as Z1's test key.
- **KP-c:** per class moves it toward the band but does not reach it. Class pooling was part of the gap, not all of it.

## DC rows: the literature check (d2) (3 Nov 2026; K53)

- **A test-based source exists.** Marsh, Kuyper et al. 2014 (age 14.7, Netherlands, the same sample on both
  instruments) gives near/matching +.15 and far/matching −.45 on tests, against −.11 and −.22 on class marks. Other
  far/matching values: TIMSS maths–science −.46 (Grade 4) and −.44 (Grade 8); Wolff & Möller 2022, tests −.44 vs grades
  −.29; Guo et al. 2018 (Grade 4, tests, within-class) −.15 to −.21.
- **The DC3 band (near ≤ .15) was drawn from grade-based, five- or six-domain studies, but the harness uses tests.**
  On tests the model's near ratio (.154–.19) is at the test-based source's value. The model's far ratio on tests
  (−.09 to −.16) is too weak against −.44 to −.46, so the real miss is the far contrast, not the near.
- **K14 corrected:** Marsh et al. 2015 is single-level, with total paths, not multilevel.
- **Bearing.** A test-based restatement of the DC bands was prompted by v8f's block, so it cannot serve v8f without
  David (PROCESS §10). A blind target review of the DC bands on tests is running
  (reviews/2026-11-04-dc-bands-blind-review.md). The question for David follows it, after the within-class runs.

## DC rows within class (d1, d3): result (3 Nov 2026; `out/DC-WITHIN-CLASS.txt`; spent seeds {0,1,2,3,4,9})

- **Class share of variance:** .059 for tests, .067 for practice accuracy.
- **Within-class near-pair r:** .818 for tests, .881 for accuracy, the same as the totals.
- Centring on class means leaves every DC row within ≈ .02 of its total value. On tests: near ratio .165 vs .147, far
  ratio −.122 vs −.123. On accuracy: far ratio −.273 vs −.271.

**Reading.** The class term is not the cause (d3 ruled out). The generality of achievement across subjects is a
student-level property (d1): about .82–.88 within class, against .42–.57 between real students' grades. Together with
K53: on the registered test readout, the near ratio sits at the test-based source (+.15) and the far ratio (−.12) is
too weak against the test-based sources (−.44 to −.46). So what is left is one miss, the far-subject contrast in
self-concept on tests, plus the open question of the near-band's instrument, which goes to David with the blind review.

## LC and Z1 harness swaps: reviewed (3 Nov 2026; reviews/2026-11-04-lc-z1-harness-review.md)

- **Provenance confirmed.** Triage of all 29 patterns, then the stub, the runs and the result; no candidate prompted
  either fix; no band or rule changed.
  - Disclosed: the triage's numbers made both outcomes foreseeable.
  - Bookkeeping: these sections say "4 Nov", but some of the commits are dated 3 Nov UTC.
- **LC: APPROVE WITH CHANGES.** `rank` breaks ties at random, which shrinks ρ by ≈ .79 at two levels. New key
  `LC_rho_cr_mid` (midrank Spearman); the reviewer estimates ≈ .145 pooled, with seed 0 near .22. Band stands (K3-c).
  - Disclosed: the model is positive on every seed, outside the source's interval of about −.20 to +.02.
- **Z1: APPROVE THE SWAP.** The unit test covers the practised component with 40 items; the bands are the source's
  95% intervals.
  - Remaining differences: one test after 10 days, not one per session; the unit-test control mean to be reported.
  - Z1 still fails on its practice ordering.
- **Implemented behind `patterns.HARNESS_1104`** (default 0, so every existing run and verdict is unchanged). It
  decides from the next registration on: LC reads `LC_rho_cr_mid`, Z1 reads `Z1_*_test_unit`.

## The far contrast on tests is insensitive to A (3 Nov; from the committed A sweep, observed test readout)

DC3 far/matching on tests by A (.15 → .40): −.103, −.086, −.092, −.112, −.109, −.123, against the test-based sources'
−.44 to −.46 (K53). The contrast weight in self-concept's update barely reaches the test regression, because achievement
is so general across subjects (within-class near-pair r .82). This is the remaining self-concept miss: a form problem
tied to the general factor, not a setting. Its own item, after r5's question to David.

## Z1's practice ordering: the answer tool's accuracy (stub, 3 Nov 2026; before any run)

Z1 fails on every seed because hint AI should raise practice performance more than answer AI (Bastani et al. 2025:
GPT Tutor +127%, GPT Base +48%), and the model has it the other way. The source says why: **GPT Base answered
correctly only 51% of the time** (logical errors 42%, arithmetic 8%; K36 3.2), and its errors lowered practice scores.
The model's answer AI is right 95% of the time (world.py, a hard-coded .95 shared with friends' answers and intrusive
parent help).
- **Change:** a named constant `ANSWER_AI_P` (.95, so nothing changes by default).
- **Report-only Z1 arm:** `z1_gptbase` sets `ANSWER_AI_P` .51 on its own branch, under `HARNESS_1104`; keys `Z1_*_gptbase`.
  Friends and parents keep .95 (no source here for them).
- **Rule fixed now.** If `Z1_*_gptbase` passes every Z1 condition pooled over a base rerun on spent seeds 0–4 (practice
  ordering, both unit tests in band), the swap of Z1's harness to the source's tool goes to an independent review.
  Otherwise the practice ordering is a mechanism item.
- Prompted by the triage, not by a candidate.

## DC bands: blind target review (3 Nov 2026; reviews/2026-11-04-dc-bands-blind-review.md; reviewer blind to model values)

- **None of the six DC bands fits the harness as written.** They come from grades at ages 14–15 with five or six
  domains (Marsh et al. 2015). The harness is tests at ages ≈ 8–10 with four domains.
- **The one matching source, Guo et al. 2018** (age ≈ 10, tests, within class, three domains), says science is not
  maths's near partner at this age:
  - maths → science is a contrast (−.087);
  - science → maths ≈ 0 (+.032);
  - reading → science is an assimilation (+.140 against science's matching path .191).
  So the model's FAMILY map (maths–science, verbal–history) misfiles the age-10 structure. That is a structural
  finding about the model, not only about the bands. No source covers history at 10.
- **Verdicts:**
  - DC1: re-state to −.06 to +.08.
  - DC4: re-state to −.05 to +.15 (latent readout; observed ≈ .85 × that); drop "near-pair r above every far-pair r".
  - DC2 far, DC2 gap, DC3 near ratio and DC3 far ratio: report-only. If maths ↔ verbal is split out, its far path is
    −.12 to −.03 and its far/matching ratio −.30 to −.10.
- **Unread and could change this:** Arens & Preckel 2018 (host unreachable) and Ehm et al. 2014 (paywalled), both
  elementary-school. Requested from David.

**What it means for r5 (computed, not decided).**
- On the current test readout, DC1 (.064) passes the re-stated band.
- DC4 (.229 on the observed readout) fails the re-stated −.05 to +.15.
- So under the review's bands r5's self-concept calibration still fails, on DC4 instead of DC3.
- This target correction was prompted by v8f's block, so using it for r5 is David's decision either way.

## HARNESS_1104 rerun: result (3 Nov 2026; `out/HARNESS-1104-RESULT.txt`; base-s2i, spent seeds 0–4)

All old statistics are identical to base-s2. HEAD reproduces the reference exactly (an earlier "failure" read a stale
file; TRIAGE-LOG).
- **LC: fixed.** LC_rho_cr_mid .087 / .114 / .072 / .144 / .128, pooled .109, in band 5/5. Under HARNESS_1104 LC
  passes from the next registration.
- **Z1 at the source's tool** (answer AI right 51%):
  - Ordering right: hint practice +.053 above answer practice.
  - Unit tests in band pooled: answer −.089, hint +.001.
  - But answer-AI practice falls below control (−.132; the source found +48%), so the rule's "answer practice > 0"
    fails on every seed. As fixed, the practice ordering stays a mechanism item.
- **Reading.** The source's control students scored low on hard problems, so a 51%-right tool still raised their
  practice scores. The model's practice items are easier than Bastani's (its control scores are higher), so 51% is a
  loss. The remaining Z1 gap is a task-difficulty mismatch between the harness and the source, a harness question for
  the next item: set Z1's unit practice to the source's difficulty (its control practice score, if K36 or the paper
  gives it), not the answer tool's accuracy.

## Z1 at the source's difficulty (stub, 3 Nov 2026, before any run)

Bastani et al. 2025, Table 1 (J3 5.6), on a 0–1 grade:
- Control means: practice .284, exam .321.
- GPT Base, relative to control: practice +.137, exam −.054.
- GPT Tutor, relative to control: practice +.361, exam −.004.

The model's Z1 practice is easier than this, which is why a 51%-right tool lowers practice scores.

**Arms (report-only, HARNESS_1104):** `z1_src(shift)`, with the practised maths items made harder by `shift` logits on
the branch only, and the answer AI right 51%. Grid: shift ∈ {1, 2, 3}, plus shift 0 from the `_gptbase` arm. A new key,
`Z1_control_practice`, reports the control arm's practice score (it adds no draws).

**Rule, fixed now.**
- **Calibration:** choose the shift whose pooled control practice over spent seeds 0–4 is nearest .284. Edge rule: if
  that is the grid's top (3), report and stop.
- **Prediction at that shift, not used to fit it.** All four of Z1's conditions, pooled:
  - answer-AI practice > 0;
  - hint practice > answer practice;
  - answer unit test in −.10 to −.02;
  - hint unit test in −.03 to .03.
  Also reported against the source's sizes: +.137 and +.361 practice, −.054 and −.004 exam.
- If all four pass, the Z1 harness swap (difficulty and tool) goes to an independent review. If not, the practice
  ordering is a mechanism item.

## Z1 at the source's difficulty: result (3 Nov 2026; `out/Z1-SRC-RESULT.txt`; spent seeds 0–4)

All old statistics are identical. Pooled control practice by shift: .666 (0), .607 (1), .553 (2), .515 (3), against the
source's .284. **The calibration is unreachable in the grid: by the edge rule the arm stops, and nothing is proposed.**

- **The trend points the right way.** Answer-AI practice relative to control rises −.132 → −.083 → −.043 → −.013 as
  control practice falls, toward the source's +.137. Hint practice stays above answer practice, and both unit tests
  stay in band throughout.
- **Why difficulty barely bites:** Z1's practice items include multiple choice, where recognition and the .25 guessing
  floor hold scores up whatever the difficulty. Bastani's practice problems appear to be open response (to check in the
  paper).
- **The next harness question is the practice format, not the difficulty:** Z1's unit practice on constructed-response
  items. It needs its own stub, and is queued behind the items that need David. Logged; not pursued further tonight, to
  avoid spinning on one pattern.

## PH: style, not counts (stub, 3 Nov 2026, before any run; from the triage)

PH correlates the residual gain with counts of intrusive and supportive parent help (`par_int`, `par_sup`). More homework
raises both counts, so both come out positive (.034, .064), and the intrusive test fails. The sources test the style of
help, not its amount: controlling or intrusive help is worse than autonomy-supportive help (Patall et al. 2008;
Pomerantz et al. 2007).
- **New report-only keys:**
  - `PH_style_intrusive_r`: r(intrusive parent vs supportive, residual gain) among learners whose parent helps;
  - `PH_share_intrusive_r`: r(intrusive share of help received, residual gain) among learners helped at all.
  No draws.
- **Rule, fixed now:** both < 0 pooled over a base rerun on spent seeds 0–4 → the swap goes to review (PH reads style
  from the next registration). Otherwise PH is a mechanism item (does intrusive help cost learning in the model?).

## PH: style, not counts: result (3 Nov 2026; `out/PH-STYLE-RESULT.txt`; base rerun, spent seeds 0–4)

All old statistics are identical.
- **PH_style_intrusive_r:** −.044 / −.026 / −.056 / −.036 / −.120, pooled −.056.
- **PH_share_intrusive_r:** −.052 / +.006 / −.056 / −.010 / −.177, pooled −.058.

Both are negative pooled, so by the rule the swap goes to an independent review. The old count-based keys stay positive
(+.034, +.064), as the triage explained.

## PH style: reviewed (3 Nov 2026; reviews/2026-11-04-ph-style-review.md): APPROVE WITH CHANGES, applied

- **Sources corrected.** Patall et al. 2008 splits help by type (direct aid +.10), and Pomerantz et al. 2007 is a
  narrative review. The style-vs-achievement sources with prior achievement controlled are Moroni et al. 2015
  (Grade 6) and Dumont et al. 2012 (Grade 8), already named for PH in K49 PA2.
- **Remaining mismatches, disclosed:**
  - the sources use the student's perception of style, the model the true type;
  - their outcome is achievement development, the model's a residual on a linear pre-test;
  - the model has no home-resources control;
  - the model covers Grades 3–8, the sources 6–8;
  - no effect size has been read.
- **Circularity: PH is a calibration check, not a test.** Intrusive help is ANSWER_AI (no learning) and supportive is
  HINT_AI by construction. PH is added to `score.NOT_CREDITED`, prospectively.
- **Pass rule under HARNESS_1104:** `PH_style_intrusive_r < 0`. The share key is relabelled
  `PH_share_intrusive_r_subset`: a parent's type is fixed, so it is the same statistic on a subset.
- **Open item, not resolved:** help frequency is negative in the sources (parents help more when the child
  struggles) and positive in the model, which has no parental response to struggle.

## NW-i band: blind target review (3 Nov 2026; reviews/2026-11-04-nwi-band-blind-review.md): RE-STATE to (1.0, 3.0), applied

- **Derivation.** The model computes relative G for one item, so rater leniency is not error. Spearman-Brown,
  n = 4(1 − ρ)/ρ, on K54's single-rater reliabilities gives:
  - alternative uses, ρ .746: 1.36 raters;
  - consequences, ρ .601: 2.66 raters;
  - Silvia et al. 2008's abstract: "2–3 raters".
  So the supported range is ≈ 1.4–2.7, and the old lower edge of 2 excluded the best-measured case.
- **Disclosed mismatches:** every source uses divergent-thinking prompts, not open design problems, and none uses
  teachers as raters. The model's rater disagreement is goal-weighting (person × rater), which is only 1–3% of variance
  in Hass et al.
- **The structured < wicked condition is close to built in:** the structured task gives every rater identical weights.
  It stays as a plumbing check, not evidence.
- **An ordinary correction, prompted by the triage, prospective** (`targets.CORRECTED`).

## Stub M1F: a failure followed by the answer no longer shortens memory (3 Nov 2026; before any counted run)

**Not registered.** Registration waits on r5 (David's DC decision, reviews/2026-11-04-QUESTION-FOR-DAVID.md), because the
stub's stack is r5. Design and reasoning: out/audit/memory.md §7, as amended by §8 (the cross-model adversary), §9 (DF1
blind target review) and §10 (SU5 blind target review). This section pins what will be run.

**Change** (world.py `M1F`, default 0; `space()` takes the attempt's gain; nothing new drawn). After a failed new-day
retrieval, the answer then shown: half ← min(HALF_MAX, half · (1 + SP_G2 · EPS_F · (1 − R))) where the attempt's gain
was positive, and half unchanged where it was zero (a bottom-out hint, a copied answer). SP_FAIL is not read under the
flag. EPS_F = .15, fixed in advance (plausible-unsourced in size, sourced in direction: K7 §2.4, K11). The no-feedback
branch (ε 0) in §7 is not written: the model has no such route, so there is nothing to make inert.

**Stack and comparator.** r5 (V8E2, V8E4, VALUE_UNITS, V8E5, V8F, V8F_BV 0, V8F_BI .25), HARNESS_1101 and 1101B on.
Comparator: the same stack with M1F 0. Full size. Counted seeds: assigned at registration from the unspent 37–41.

**Counted test.** `SU5_true_r`: r(latent year-1 maths gain, day 0 to the summer; latent summer change), latent = mean θ
over the maths components. **Pass:** inside −.65 to −.20 for M1F, pooled over the counted seeds, **and** more negative
than the comparator's pooled r. **Disconfirming:** either fails. The second condition was added after the cross-model
adversary (reviews/2026-11-03-adversary-m1f-stub.md): decay above a floor makes the r negative by construction, so the
band alone cannot tell M1F from the comparator. What M1F predicts is the direction of the change: removing SP_FAIL's
shrink takes away the ability-built durability that shields high-gain learners, so loss tracks gain more closely
(memory.md §7). `SU5_obs_more_negative` is report-only, not a guard: the shared spring sitting makes it hold by
construction (adversary §3).

**Report-only.** `SU5_obs_r` (§10), `SU5_obs_more_negative`, the comparator's `SU5_true_r` beside M1F's, `DF1_above_floor_r`, `DF1_share_r` and `DF1_loss_by_third` (§9), the effective
half-life at the summer, and the arms EPS_F = 0, 1/9 and 1 (none selected by its result).

**Calibration, labelled so:** P2_achievement (read before; prediction and stop rule in memory.md §7: if the full-size
shift is smaller than .04, the stub stops).

**Guards** (the standing harm rule against the comparator, plus memory.md §7's hard filters): P13_summer_loss, G3_value
and its shift (≤ 2 comparator SDs toward −[sealed]), M3_pairs, P1, P11; LA_diff, P7_level_ratio, LB_ratio_k and P8_pre_post
reported with N2's unsafe statistics.

**Before registration:** rule 8 (each guard can fire on the comparator; the counted statistic is computed on no seed
before the run except the harness smoke check at N 500 on spent seed 0, recorded below), the cross-model adversary on
this section and the code diff, and an independent review.

**Adversary responses (reviews/2026-11-03-adversary-m1f-stub.md), each checked against the code:**
- *SU5 negative by construction:* accepted; pass now also needs the comparator contrast (above).
- *The observed guard holds by construction:* accepted; report-only.
- *The gain mask uses the sign, not the size, of the gain, so it separates event types (copied answer, bottom-out
  hint) rather than diagnosing feedback:* true, and that is its intended job (memory.md §8, adversary §1 there). Stated
  so nobody reads it as a test of feedback learning.
- *No harmful failure, no negative gain:* a model-wide limitation (EQUATION-AUDIT §1, interference), out of scope here.
- *The settling evidence is held-out longitudinal retention data:* recorded as the data question already in memory.md
  §8 (assist2012, assist-longitudinal, duolingo-hlr; rule 8b first). Not a blocker for the stub.

**Rule 8 result (3 Nov 2026; spent seed 0, N 500; out/patterns-v7k-ee-{m1fkeys0,m1fkeys1,su5r5off,su5r5on,su13base,su13r5,su13r5m1f}-seed0.json): NOT REGISTRABLE AS WRITTEN.**

| | base | base + M1F | r5 | r5 + M1F | target (K15) |
|---|---|---|---|---|---|
| SU5_true_r | −.947 | −.993 | −.940 | −.989 | −.65 to −.20 (counted) |
| SU5_obs_r | −.464 | −.209 | −.469 | −.236 | −.30 to −.65 (report) |
| P13r | .216 | | .225 | .102 | .05–.35 |
| SU1 | .189 | | .186 | .072 | .20–.35 |
| SU2 | 0 | | 0 | 0 | .10–.30 |
| SU3 | .716 | | .716 | .281 | 1.5–2.5 |
| P2_achievement | .847 | .690 | .847 | .798 | calibration |

- The counted band is out of reach on both arms, and M1F moves away from it. The cause is not memory: the model's
  summer is pure decay above a floor, so every learner loses (SU2 = 0) and the loss is nearly a fixed multiple of the
  gain (SU5_true_r ≈ −.95). K15 predicted exactly this ("Pure decay alone predicts nearly every learner … loses") and
  asked for this check before adding anything. The check fails, so K15's `summer_use` mechanism is needed.
- **Class (PROCESS §13): missing mechanism**, not a memory defect. M1F's counted test reads a statistic dominated by
  the absent mechanism, so M1F cannot be judged on it until the mechanism exists.
- **Decision (delegated, reversible):** M1F stays prepared and unregistered. A `summer_use` stub (K15, "Proposed
  mechanism") comes first in the memory line, with SU1–SU3 as its tests and P13, P13r and SU4 as guards. M1F is then
  re-staged on top of it with SU5_true_r re-checked under rule 8. The observed SU5 is attenuated, not inflated, in the
  model (observed −.46 against true −.94): the "shared spring error" artefact the sources worry about is swamped by test
  noise here, which is a further reason the observed r stays report-only.
- DF1 (report-only) under M1F: above-floor share r +.555 (base) / +.572 (r5), against comparator −.12 / +.04; the
  sources' unequated range is ≈ 0 to +.4 (§9), so M1F overshoots it. Recorded for the re-staged stub.

**Rule 8 re-run on the corrected harness (3 Nov 2026; expected score on form 1301, per-sitting streams; spent seed 0,
N 500; out/patterns-v7k-ee-{esbase,esr5,esr5m1f}-seed0.json). The earlier "out of reach at −.99" rested on mean θ and
is superseded.**

| | SU5_true_r (−.65 to −.20) | SU1 | SU3 | P13r | P13 | year-gain SD ÷ level SD |
|---|---|---|---|---|---|---|
| r5 (comparator) | −.762 | .190 | .688 | .167 | .201 | .900 |
| r5 + M1F | **−.030** | .091 | .315 | .063 | .229 | .936 |

- **M1F overshoots the other way:** summer change shrinks (SU1 .09, P13r .06) and stops tracking the year's gain. The
  stub's prediction ("more negative than the comparator") is the opposite of what the corrected measure shows; on θ it
  was right, which is why the measure mattered. A registered run would be predicted to disconfirm M1F, so it is not
  registered (rule 8).
- **What this points to (memory.md §6–7, H2 5.9):** SP_G2's success growth has no saturation, and the median effective
  half-life under M1F is 352 days at the summer against the sources' 6.5 months. SP_FAIL's shrink has been offsetting the
  unsaturated growth. Removing the shrink alone is therefore the wrong single change; the candidate is a pair, decided
  as one mechanism: no shrink on failure **and** a saturating success gain sized to the sourced half-life. That is a
  new stub, written from memory.md §6's numbers, with SU5_true_r (expected score) counted and the effective half-life at
  the summer as its calibration row.

## Stub M1G: no shrink on failure, success growth sized to the sourced half-life (3 Nov 2026; DRAFT, before review)

**Not registered; waits on r5 (David) and on its own review.** Supersedes Stub M1F's design (M1F alone makes memory too
durable: memory.md §12–13).

**Change.** M1F (world.py `M1F` = 1: a failure followed by the answer no longer shrinks the half-life) **and** SP_G2,
the success spacing gain (plausible-unsourced, memory.md §3), set by calibration instead of 2.0. The gain's form is
unchanged (sourced: H2 5.9, Pyc & Rawson). No new parameter; SP_FAIL is not read.

**Calibration (one parameter, one sourced row).** The median half-life of practised year-1 maths components at the
summer, against H2 3.2's 6.5 months for accuracy-scored cognitive skills (≈ 198 calendar days). Grid on spent seeds 0–1
(traces/m1_spg2_grid.py, r5, N 500): SP_G2 .1 → 171 / 170 days, .2 → 183 / 181, .35 → 199 / 196. **SP_G2 = .35.**
Disclosed mismatch: the source's half-life is of a group's learned gain, the model's of a component's gain above its
floor; the two are compared as the nearest available, not as the same quantity.

**Counted test.** SU5_true_r (expected score on form 1301, per-sitting streams), pooled over the counted seeds, inside
−.65 to −.20. **Disclosure, for the reviewer:** this design was chosen after SU5 was read on spent seeds 0–1 (comparator
−.76 / −.83; M1F alone −.03 / −.00; half-life sweep, memory.md §13), and at SP_G2 .35 it read −.469 / −.462 there. The
counted seeds (from 37–41) are unread, but the statistic shaped the design, so a pass is weaker evidence than a
prediction made blind. The reviewer decides whether SU5 can count or must be report-only.

**Guards** (the standing harm rule against the r5 comparator): SU4 (≤ .10; .106 / .107 at SP_G2 .35, review 2026-11-04), P13 (at risk: the expected-score loss is .37 / .39 SD
at SP_G2 .35, P13's band ends at .35), G3_value and its shift, P2, M3_pairs, P1, P11, LA, P8 and the spacing patterns
(SP1). Rule-8 full-harness runs on spent seeds 0–1 are in flight; their result is added here before the review.

**Report-only.** SU1 (.136 / .140 at SP_G2 .35, below .20–.35), SU3 (the P8b fan), DF1, P13r, EPS_F arms 0, 1/9, 1.

**Rule 8 guard runs (3 Nov 2026; full harness, r5, spent seeds 0 / 1, N 500; out/patterns-v7k-ee-{esr5,m1g}-seed{0,1}.json):
M1G NOT REGISTRABLE AS DRAFTED.**

| | r5 | M1G (M1F, SP_G2 .35) | band |
|---|---|---|---|
| P13_summer_loss | .201 / .207 | **.402 / .362** | .05–.35 |
| SU5_true_r | −.762 / −.825 | −.469 / −.462 | −.65 to −.20 |
| M3_pairs | −.159 / −.128 | −.322 / −.307 | (lost on both) |
| P2_achievement | .847 / .826 | .824 / .779 | calibration |
| LA_diff | [sealed] / [sealed] | [sealed] / [sealed] | |
| P8_pre_post | [sealed] / [sealed] | [sealed] / [sealed] | |

Lost on both seeds: P13, M3, AT3, N2 (seed 0 also G3, M2, AT5, P8; seed 1 also B1, KP-b, P1, P3, Z3). Gained: seed 0
AT4, KP-c, RG1, Z3; seed 1 P2, P4, PS1.
- **P13 breaks because the half-life is now sourced:** with ~200-day half-lives most of the year's gain is still above
  the floor at the summer, so more is lost. memory.md §1–6 found P13 "set by the floor" (FLOOR_FRAC .5, unsourced).
- **The year's gain is large:** P13 ÷ P13r implies a mean year-1 gain of ≈ 3 SD of the spring level on form 1301; with
  the gain spread (.9 of the level SD against NWEA's .39–.46, summer-use.md) this is the school-year growth block (the
  P8b fan), which every summer statistic reads through.
- **Consequence:** memory cannot be fixed alone. The sourced half-life (H2 3.2) is incompatible with P13 at FLOOR_FRAC .5
  and the current year gain; SP_FAIL's shrink was holding all three together. A memory stub now needs either the floor
  (unsourced) or the year's growth (P8b) settled first. This is a structural ordering question; it goes to a
  pre-escalation review (PROCESS §13 rule 9) before David.

## v8f r5: result on counted seeds 32–36 (3 Nov 2026; `out/v8f-r5-RESULT.md`, registration reviews/2026-11-04-v8f-r5-registration.md): NOT ADOPTED

- **Calibration replicates in full:** all 22 rows pooled in band (TE1 .081, TE3 .079, EY4 .362, VS6 .191, ach → value
  .116; DV1 +.218, BF1 −.196, BF2 −.464; RE1 .118, RE4 .526 / .599, RE2 .068, P2-SC +.242).
- **No credited pattern harmed.** C4 is harmed (0/5, not credited). AT4 passes 3/5 (AT4_r [sealed] / [sealed] / [sealed] / [sealed] /
  .080; base .064 / .115 / .109 / .054 / .094), N2 1/5 within its edge rule (+1.1 SD), AT5 2/5 within its edge rule.
- **Matched arms:** h30 has the same no-harm outcome (one calibration row flips: effort on value given SC, H-sensitive);
  **h78 harms AT4** (2/5; AT4_r [sealed] / [sealed] / [sealed] / [sealed] / [sealed]): its no-harm outcome differs, so by rule 3 the
  verdict is **NOT ADOPTED**. Counterfactual under the old rules: NOT ADOPTED (C4).
- **Reading.** The registration named this risk (AT4 within .007 of its edge on three spent seeds; P(ADOPTED) ≈ .4,
  recorded before the run). The decoupled value lowers AT4 on every counted seed (r5 pooled .056 vs base .087), so the
  stack moves AT4 toward its edge and the H arm tips it over by one seed. The verdict stands as registered; no re-test
  was declared, and seeds 32–36 are now spent.
- **What follows (for David):** the value decoupling replicates every calibration row and harms no credited pattern at
  its fitted H, but AT4 does not survive H's range. Either AT4's link to value is the next item (why does decoupling value
  lower r(attribution, ...)?), or the H-match rule is reviewed (a coin-flip at an edge decides it). Both are questions
  prompted by this candidate, so either is David's decision under §10.

## AT4 band: David's decision (3 Nov 2026; option b; decision log)

The blind target review (reviews/2026-11-04-at4-blind-target-review.md) found the .05–.20 band unsourced for this
harness: Sisk et al. 2018 give r .19 for children (≈ .22 latent), above the band; the .05 edge is a judgement; and an
independent mindset trait run for one year cannot produce a cross-sectional correlation. AT4_r becomes a sign check
(r > 0, `targets.CORRECTED`) **from the next registration**. v8f r5 stays NOT ADOPTED under the band it registered
(`score_v8f_r5.py` refuses to re-score it under the new band). A redraft (v8f r6) is the next registration, on fresh
seeds; under the sign check AT4 was positive on every counted seed in every r5 arm (.007–.115), so AT4 no longer decides.

## AT4 by route (3 Nov 2026; diagnostic trace `traces/at4_routes.py`, spent seeds 0–4, N 1500; prior recorded before the run: out/ledger/priors-2026-11-04-at4.json)

AT4_r = r(mindset, end-of-year-2 maths test), mean over five seeds; each arm cuts one route out of `attribute()`.

| Arm | base | r5 |
|---|---|---|
| nothing cut | .103 | .061 |
| β hit cut (AB_BETA 0) | .068 | .061 |
| helplessness cut (HELP_TAU = EFF_TAU = 0) | .056 | .027 |
| quit after an ability attribution cut (Q_AB 0) | .099 | .051 |
| avoidance cut (AB_PAV 0) | .097 | .057 |
| mindset off (MS_W 0; null) | .021 | .019 |

- **Base:** above the null (.082), helplessness → effort carries ≈ 57% and the β route ≈ 43%; quitting and avoidance ≈ 0.
- **r5:** the β route carries nothing (V8E4 takes self-concept out of effort; r(value, post) falls from .84 to .32);
  helplessness carries all of r5's AT4 above the null (≈ .04).
- **So r5's drop in AT4 (≈ .04) is the β route,** which the stack removes on purpose. The helplessness route, the
  mechanism K4 sources (mindset as a prior on the ability-attribution weight, acting through persistence), is intact.
  The prior (β carries most of base AT4, p .6) was half right: β explains the drop but not most of the base value.
- Under the sign check (from the next registration) r5's AT4 stays positive (≈ .04 above the null). The null is ≈ .02
  rather than 0 (within noise, SE ≈ .012 over five seeds).

## v8f r6: result on counted seeds 37–41 (3 Nov 2026; `out/v8f-r6-RESULT.md`): NOT ADOPTED

- **Calibration replicates in full** (22/22 pooled; TE1 .076). **No credited pattern harmed at the fitted H.**
- **AT4 (sign check):** r6 5/5 > 0 (.003–.072); mindset-off arm 2/5 > 0 (−.053 to .046), so the check separated the
  candidate from its null on these seeds.
- **Matched arms:** h30 harms AT5 and G2, h78 harms AT5, so their no-harm outcomes differ: **NOT ADOPTED** by rule 3.
  Both are patterns the base re-run itself passes on only 3 of 5 seeds (AT5_d: base −[sealed] / [sealed] / [sealed] / [sealed] / [sealed]
  against ≥ −.02; G2: base 3/5), judged harmed at ≤ 2 of 5.
- **Reading.** Two counted batches (r5, r6) now show the same shape: every calibration row replicates, the fitted H harms
  nothing, and an H arm fails on a different fragile pattern each time (AT4 in r5; AT5 and G2 in r6). With two H arms and
  several carried patterns that the base passes on only 3–4 of 5 seeds, the match rule fails often on seed noise; its
  false-alarm rate was never computed when it was registered (r3). Whether the value decoupling is genuinely
  H-sensitive or the rule is too strict is the open question, and it was prompted by this candidate: David's decision.
- Seeds 37–41 are now spent. Unspent: 42 onward.

## H-match rule: David's decision (3 Nov 2026; option a; decision log)

The statistical review (reviews/2026-11-03-h-match-rule-review.md) found rule 3 (a matched H arm must have the candidate's
no-harm outcome) fails about 70–80% of the time when H does nothing, because runs drift apart once a constant changes
and several carried patterns sit near their edges. From the next registration, a matched arm differs only on a pattern
whose harm verdict differs **and** whose paired shift from the candidate, on one of its deciding statistics, exceeds
2 SDs toward the harm (SD = the base's between-seed SD, floored at the SD of the paired differences); a pattern with no
banded statistic differs on its verdict alone (`score.Spec.match_rule = "shift-gated"`, `score.match_shift_gated`). H 30
and 78 stay, relabelled a judgement bracket inside the source's uncertainty (Paschke ± 1 SE ≈ 29–91). r5 and r6 stay NOT
ADOPTED under the rule they registered (their scorers assert it). For information only, r6 under the new rule: no
difference counts (largest +0.56 SD), so it would have been adopted, H-sensitive on EY4. The next registration is v8f r7
(r6 unchanged but for this rule) on fresh seeds 42–46.

## v8f r7: result on counted seeds 42–46 (3 Nov 2026; `out/v8f-r7-RESULT.md`): PROVISIONAL ADOPTION

- **Calibration replicates in full** (22/22 for the third batch; TE1 .063, ach → value .093 at its .09 edge).
- **No credited harm**; **H arms: no harm in either** (H-sensitive rows: ach → value, VS6, EY4).
- **AT4:** positive on 5/5 (.015–.059); the mindset-off arm negative on 5/5 (−.052 to −.003).
- **Counterfactuals, pre-stated before the result was read:** #3, #4 and #5 undone, alone or together: still adopted
  (the original rubric passes on these seeds). Rules before 2 Nov: not adopted (C4; correction #1 stands on its own
  evidence by both sequence reviews). **DC1 and DC4 on the blind review's re-stated bands: NOT ADOPTED** (DC4 .246, per
  seed .226–.263, against ≤ .15; DC1 .062 inside −.06 to .08).
- **Standing:** provisional. Adoption needs a confirmation batch on 47–51 under frozen rules with DC1 and DC4 re-stated
. DC4 has read ≈ .22–.25 on every v8f batch, so that batch would fail on DC4 almost certainly (rule 8):
  the self-concept structure (which domains are near at ages 8–10) decides it, not v8f.

## Self-concept near-domain structure: ψ diagnosis (3 Nov 2026; David, option b; exploration on spent seeds)
- **DC4 is carried by the broad-group residual ψ alone** (`traces/dc4_psi_grid.py`, `out/audit/dc4-psi-grid.txt`; r7
  stack, seeds 0–2). ψ groups maths/science and verbal/history through FAMILY, a pairing the age-10 evidence does not
  support (blind DC review; K53 §3.2). ψ .30 → .20 → .10 → 0: DC4 .223, .153, .077, .016; DC1 .068, .055, .007, −.014.
  DV1, BF1, BF2, RE1, RE4, RE2 and P2-SC move by ≤ .02. Far-pair SC r stays ≈ .20 (age-10 sources .23–.32).
- **Patterns at ψ 0** (`traces/dc4_psi0_patterns.py`, `out/audit/dc4-psi0-patterns.txt`; seeds 0–4 against the same
  stack at ψ .30, same harness): no pattern harmed; pass counts rise for AT5 (2 → 5), M2 (2 → 4), G2, KP-b, G4, RG1.
  13 of 14 calibration rows in band; **ach → value .088 against ≥ .09** (ψ .30: .101 on these seeds; r7 counted .093),
  the row that has sat at its edge on every batch.
- **Reading:** ψ 0 is the natural zero of an unsourced term, not a fit, so it can be registered without a sweep. The
  candidate for the combined confirmation is the r7 stack with V8E2_PSI 0. Its risk is ach → value. Not yet registered:
  (re-size the shift-gated threshold off v8f) comes first.

## Shift-gated threshold re-sized off v8f (3 Nov 2026; `traces/h_threshold_offcandidate.py`, `out/audit/h-threshold-offcandidate.txt`)
- **Null by construction** (an arm identical in expectation to the candidate; the gate's own SD floor): the chance a
  differing pattern counts is ≤ .008 at k 2 and ≤ .032 at k 1.5, in the worst case (four gated statistics, two edges).
- **Real constant changes, not v8f** (base against the HM study's history-parameter arms, spent seeds 0–4): six
  differing patterns, gate x 1.5–10.0 (median 3.4); four of six exceed 2.
- **Corrected (c1 review finding 6):** the figures above drew the base SD at .8σ; the worst case is the SD floor
  deciding, where the null false alarm is **.044 at k 2 and .107 at k 1.5** (four statistics, two edges). So **k stays 2**
  (supersedes). The text below is kept as written.
- **Proposed for the combined confirmation:** k = 1.5 (nominal false alarm ≤ 5% per differing pattern, set off the
  candidate). It is stricter than r7's k 2, which sat at ≤ 1%. r7's verdict does not depend on k (no pattern's harm
  verdict differed between r7 and its H arms). To be checked by the registration's independent review.
- **ψ was fitted to the old DC4 band** (v8e2 calibration record: "DC4 → ψ", ψ 0–.50, DC4 .15–.55). Under the re-stated
  band its fitted value is its lower bound, 0: so ψ 0 is a re-fit of a fitted constant to its corrected target,
  at the edge of its range, and the natural zero of an unsourced term. w_B was fitted beside it (ach → value → w_B).
- **ψ 0 lowers ach → value systematically:** −.012 on 5/5 spent seeds (SD of the paired difference .006); r7's counted
  .093 would become ≈ .081, below .09. A c1 batch at w_B .40 would fail with probability ≈ .75 (rule 8): not run.
  **Re-fit of w_B at ψ 0 (spent seeds 0–4, w_B .44 and .48; bound .75, K37):** running (`r7psi0-wb*`). Rule, written
  before the screen: the smallest of {.40, .44, .48} at which ach → value pools in .09–.14 with every other patterns
  calibration row in band; if none, report and stop.
- **w_B re-fit rule, re-stated before any w_B screen output was read** (c1 review, finding 8; 3 Nov): take the grid value
  in {.40, .44, .48} whose pooled ach → value (spent seeds 0–4) is **nearest the band centre .115**, subject to: every
  other patterns calibration row in band, r(value, pre) ≤ .32, the self-concept rows in band (a self-concept run at the
  chosen value), and no pattern harmed against the ψ .30 stack. If the choice is .48 (the grid's top), it is an edge:
  extend to .52 and refit rather than take it. The fitted w_B goes on every ψ 0 arm, never on the ψ .30 arms.
- **ψ by the near-null rule (PROCESS §10), not by exemption** (review finding 4): ψ is a variance share with a natural
  zero. Its centre fit on the **latent** readout the DC4 band was derived for (spent seeds 0–2: DC4 latent .035 at ψ 0,
  .108 at .10; centre .05) is ψ 0 on the .05 grid, within one step of the range edge. c1 therefore runs a ψ .05 arm on
  the counted seeds and adopts only if its verdict equals the ψ 0 candidate's (the near-null rule's zero-arm
  comparison, here with the fitted value at zero and the arm one step above it).
- **The w_B screen was void** (3 Nov; `out/audit/wb-refit.txt`, outputs moved to `out/void/`): on the V8F stack value
  is built by `v8f_value`, which never reads V8E2_WB, so every w_B arm reproduced ψ 0 exactly (ach → value .088 at all
  three). Value's achievement share under V8F is **c_A (V8F_CA, .25)**, fitted in v8f r3 to ach → value .09–.14 (range
  0–.50, step .05; constraint r(value, pre) ≤ .32, which c_A .30 breached at one r3 point, .331). The independent review
  did not catch it either. A check is added: the chooser refuses a grid whose arms are identical (an inert override).
- **c_A re-fit rule at ψ 0, written before the screen runs:** grid {.25, .30, .35} (spent seeds 0–4); take the value
  whose pooled ach → value is nearest .115, with every other patterns calibration row in band, r(value, pre) ≤ .32, no
  pattern harmed against the ψ .30 stack, and the self-concept rows in band at the chosen value; if none qualifies,
  report and stop. .35 is interior (range 0–.50). The fitted c_A goes on every ψ 0 and ψ .05 arm; ψ .30 arms keep .25.

## v8g c1: result on counted seeds 47–51 (3 Nov 2026; `out/v8g-c1-RESULT.md`): NOT ADOPTED, on TE1 alone
- **Calibration 23 of 24:** every row in band except **TE1 .045 against ≥ .05** (per seed .046, .051, .040, .052, .035).
  DC1 −.009 and DC4 +.031 (latent, re-stated bands), ach → value .104, r(value, pre) .305: all in.
- **No credited harm; H arms match** (h78 flips EY4, H-sensitive); **ψ .05 near-null arm: same verdict**, its
  self-concept rows all in band. Every counterfactual is NOT ADOPTED, because each keeps TE1.
- **TE1 is low in every v8f arm on these seeds:** ψ .30 (the r7 stack) .048, ψ .05 .037, h30 .045, h78 .034. Across
  batches the r7 stack read .081, .076, .063 (32–46) and .048 here. So the fail is not ψ 0's: TE1 sits at its floor by
  construction. **Cause:** b_I (the test-importance trait's weight) was chosen in r5 as "the smallest grid value at which
  TE1 is in band" (.25; .15 fails at .040), a rule that places TE1 at its floor. TE1's band is also off-age (source
  grades 8–12, age ≈ 15; `out/audit/target-ages.md`).
- **Prior .24; result: one row out by .005.**

## b_I re-fit at ψ 0, c_A .30 (rule written before the screen runs; spent seeds 0–4)
- **Why:** r5 chose b_I as the smallest grid value with TE1 in band (.25), which places TE1 at its floor; c1 failed on
  TE1 alone (.045). b_I is the candidate's own constant (the test-importance trait's weight on test effort; K42), so
  re-fitting it is not a rule, target or harness change. Disclosed in c2's registration as prompted by c1.
- **Rule:** grid {.25 (existing r7psi0-ca0.30), .40, .60}; b_I is fitted to the two rows it drives, TE1 (.05–.30) and
  TE3 (.015–.21). Take the value minimising |TE1 − .175| / .125 + |TE3 − .1125| / .0975 (distance from each band's
  centre in half-widths), subject to every other patterns calibration row in band, r(value, pre) ≤ .32, no pattern
  harmed against the ψ .30 stack, and the self-concept rows in band at the chosen value. .60 is the grid's top: if
  chosen, extend to .80 and refit before taking it. Expectation from r5's sweep (r5 stack): .40 (TE1 .115, TE3 .114).

## v8g c2: result on counted seeds 52–56 (3 Nov 2026; `out/v8g-c2-RESULT.md`): NOT ADOPTED, on AT5 harm alone
- **Calibration 24 of 24** (TE1 .113, TE3 .115, r(value, pre) .291, ach → value .104, DC1 +.007, DC4 +.034 latent).
  The b_I re-fit did what it was for.
- **H arms match; the ψ .05 near-null arm's verdict is the same** (it also harms AT5); its self-concept rows in band.
- **Harmed: AT5** (credited, carried by the base on exactly 3 of 5 seeds; the candidate passes 2 of 5; AT5_d paired
  shift +1.6 base SDs toward the edge, under the 2-SD edge rule, so the count decides). The ψ .30 arm passes AT5 on 4
  of 5, the null 3, h78 3, h30 2. On spent seeds 0–4 the same comparison went the other way (ψ 0 at c_A .25: AT5 5/5
  against ψ .30's 2/5).
- **Reading:** across v8f r5–r7 and v8g c1–c2 every failure has been one marginal row or pattern, each a different one
  (DC3, AT4, H-match, TE1, AT5). The harm rule lets a pattern the base carries on 3 of 5 seeds veto on a one-seed swing.
  Under no rule-only redraft follows; the harm rule is a foundation (roles.FOUNDATION), so any change to it is
  David's. The v8f/v8g confirmation line stops here.
- **Harm-rule null from existing outputs** (`traces/harm_rule_null.py`, `out/audit/harm-rule-null.txt`): the unchanged
  base was re-run in five counted batches; judging each batch's base against each other's (20 ordered pairs) with the
  standing rule, **9 of 20 pairs "harm" at least one credited pattern** (LC 6, G3 2, AT5 2). The batches differ in seeds
  (unpaired), so this overstates the paired false-alarm rate, but it shows the count rule is near a coin flip for
  patterns the base carries on 3–4 of 5 seeds.

## c2-stack ablations (3 Nov; spent seeds 0–4; `traces/c2_ablations.py`, `out/audit/c2-ablations.txt`; standing count rule)
- **FLOOR_FRAC 0:** harms P13 (summer loss .252 → .358; loss/gain .17 → .46); ach → value and r(effort, pre) leave
  band; 17 patterns change pass counts (EE1, M3, N2 lost; P2, KP-c, G4, B1 gained). **FLOOR_FRAC .25:** no harm; P13
  still passes (.319); the same rows out; P2 and KP-c gained. The floor carries P13 and several unrelated patterns.
- **SP_FAIL 1 (no shrink on failure):** no harm; SU5 (second-summer expected-score r) −.78 → +.03; r(value, pre) out;
  P2, KP-c, PS1 gained; M3, KP-b, M2 lost.
- **C_COUPLING 0:** harms P1 (5 → 1 of 5); KP-b, M2, N2 lost; P13 5 → 3. Coupling matters more on this stack than the
  intervention trace suggested (that trace read persistence of a boost, not P1).
- Reading: none of the three is inert, and each moves patterns far from its own mechanism (the memory constants move
  KP, P2 and value rows), which is what the registry's "load-bearing" flag meant.

## GOAL_SCALE re-fit (rule written before the screen; spent seeds 0–4, c2 stack; re-derivation round 1)
GOAL_SCALE (.3) was set by two points and no rule, and G1 fails at it. Grid {.15, .30, .50, .80}. Choose the value
minimising the summed distance (in half-widths) of G1R_map, G1R_pap, G1R_pav, G2_share, H1_bottom, H1_top and
S1_harvesters from their band centres, subject to every V8F_CALIB row in band and no pattern harmed against the c2
stack at .30 (gated rule once implemented, else the standing rule, both reported). .80 is the grid top: extend before
taking it; .15 is one step from the natural zero: run a 0 arm if chosen.
- **GOAL_SCALE re-fit result** (`out/audit/goal-refit.txt`): only .30 qualifies (.15 and .50 harm G2; .80 harms G2,
  G3 and breaks ach → value), so GOAL_SCALE stays .30, now with a recorded grid and rule. But **G1R_map (.22–.32 against
  .05–.21) and G1R_pav (≈ −.30 against −.22 to −.06) are out of band at every value**, and G1R_pav does not move with
  GOAL_SCALE at all: G1 is not a GOAL_SCALE problem. It goes to the goal mechanism (not a constant).

## σ, τ joint re-fit (self-concept residual scale and time constant; rule written before the screen; spent seeds 0–4)
Re-derivation round 1: σ 2.0 and τ 36 were the first in-band point of four, not centred. Grid σ {1.5, 2.0, 2.5} × τ
{24, 36, 52} on the c2 stack (explore_selfconcept runs). Choose the point minimising the summed half-width distance of
RE1 (.08–.20) and RE4_coef (.35–.65) from their band centres, RE4_r weighted half (it is off-age, ages 11–16), subject
to every self-concept calibration row in band; then check r(SC, pre) (patterns run, .27–.44) at the chosen point. A
point on the grid's edge (σ 1.5 or 2.5, τ 24 or 52) is an edge: extend before taking it.

## v8g c3: result on counted seeds 57–61 (3 Nov 2026; `out/v8g-c3-RESULT.md`): NOT ADOPTED (gated harm on G2; r(value, pre) out by .001)
- **Calibration 23 of 24:** r(value, pre) .321 against ≤ .32 (c1 .305, c2 .291 on their seeds); TE1 .110, DC1 −.001,
  DC4 [sealed] latent, ach → value [sealed]. **Gated harm: G2** (G2_partial −[sealed] against its −[sealed] edge; base −[sealed]); h78 also
  harms G2 (match holds); the ψ .05 near-null arm does not (verdict differs). Every counterfactual, including the old
  count rule, is NOT ADOPTED.
- **Where G2_partial moves** (seeds 57–61; 52–56 agree): base −[sealed], the v8e5 configuration without V8F −.115, the
  candidate −.098, its ψ .30 version −.086. Most of the move toward the edge (≈ .03 of .046) comes from the value stack
  the candidate adopts (V8E2 + V8E4 + VALUE_UNITS + V8E5), not from V8F, ψ, c_A or b_I. G2's harm replicated across
  two counted batches under the gated rule, so it is a property of the stack, not seed noise.
- **Standing:** the v8f/v8g line has now failed on a different single marginal row or pattern six times (DC3, AT4,
  H-match, TE1, AT5, G2 + r(value, pre)). No further redraft of this stack (spirit): the next step is to find what
  in the value stack moves G2_partial and r(value, pre), on spent seeds, before any new candidate.

## G2 mechanism trace (3 Nov 2026; `traces/g2_mechanism.py`, `out/audit/g2-mechanism.md`; spent seeds 0–2)
- **Hypothesis (written before the trace) falsified:** G2_partial does not weaken because the pre control absorbs a
  value-achievement overlap. Value acts as a common cause of gaming and of the post residual: base r(value residual on
  pre, post residual) [sealed]; V8E2 halves it ([sealed]), cutting the value channel of G2_partial from −[sealed] to −[sealed]. Under c2
  the remaining value channel runs through value's achievement share (c_A z(f_bach)). Moving r(gaming, pre) alone would
  make G2_partial MORE negative (−[sealed]); the fall in r(gaming, post) offsets it.
- **Diagnostic arm, prediction written before it runs:** GAME_PRIOR .6 → 0 on the c2 stack (gaming no longer reads
  prior achievement), spent seeds 0–[sealed] Predicted: r(gaming, pre) toward 0, and G2_partial more negative than c2's −[sealed]
  (by the trace's decomposition, if the post association holds); if G2_partial instead moves toward 0, gaming's
  association with the post score runs mostly through prior achievement and the model has little direct cost of
  gaming. Diagnostic only: GAME_PRIOR is a judgement constant and is not being fitted here.
- **GAME_PRIOR 0 result** (`out/audit/g2-gprior.txt`): G2_partial −[sealed] → −[sealed] (toward 0, against the prediction),
  G2 3/5. Gaming's association with the post score runs mostly through prior achievement; the model's direct cost of
  gaming (no learning on a gamed attempt, ~5% of attempts) is small. Next: literature on gaming's causal learning
  cost (K59, running), not a fit.

## GAME_HARD diagnostic (K59; prediction written before the run; spent seeds 0–4, c2 stack)
K59: gaming concentrates on the least-known items (Cocea et al. 2009; Vanacore et al. 2024), which the model ignores.
Switch GAME_HARD (default 0, off checked identical) adds GAME_HARD (1 − p0) to the onset logit. Diagnostic arm
GAME_HARD 2 (magnitude unsourced; not a fit). **Predicted (K59):** G2_partial moves away from 0 (below the c2 stack's
−.104), because gamed attempts then fall where learning would have been largest. If G2_share changes by more than
.01, GAME_BASE is re-fitted to restore it before any registration (centre rule), not here.
- **GAME_HARD 2 result** (spent seeds 0–4): **prediction held**: G2_partial −[sealed] → −[sealed]; but G2_share [sealed] → [sealed]
  (above .06), so G2 fails on its share (0/5). EXT_ALL_ROUTES 1: no harm; P4 expert effect moves away from reversal
  (+.307 → +.345). Both arms put r(value, pre) above the re-stated .30 ceiling (.304 on the c2 stack too).
- **GAME_BASE re-fit at GAME_HARD 2 (rule written before the screen):** grid GAME_BASE {−5.75, −6.0, −6.25} (current
  −5.5); choose the value whose pooled G2_share is nearest its band centre [sealed] (band [sealed]–[sealed]); report G2_partial at it.
  GAME_HARD's own magnitude stays a diagnostic (2) until a per-item r(gaming share, item accuracy) row exists to fit it
  to (Vanacore et al. 2024: −.21).
