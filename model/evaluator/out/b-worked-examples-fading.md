# Worked examples then fading vs problem solving (mixed-attainment class, ages 9-10)

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

## What LearnerSim can't tell you here, and what the research says

### worked_then_faded against problem_solving

LearnerSim has no rule for two things in which these designs differ. The simulated differences further down cover only the rest: what learners do in each session; steps worked out for the learner.

**The research can't tell them apart: asking learners to explain.** `worked_then_faded` asks learners to explain in part of the practice; `problem_solving` doesn't ask.

14 experiments, no difference shown. That doesn't mean they work equally well. On average, asking learners to explain could still be anywhere from 4 places behind to 21 places ahead in a line of 100: it may help by an amount that matters, and is unlikely to hurt by one. Studies differ a lot, so a single course could come out quite differently.

*What you can do:* If it matters to you, try both and compare. Otherwise choose on time, cost or what suits your learners.

*Figures:* +0.23 SD for asking learners to explain, likely range -0.09 to +0.55, spread between studies 0.42; 10 papers (4 with school pupils, 7 with adults), 14 experiments; the same time on both sides; tested on new questions; searched in 2026; put together by one AI reader, not yet checked by a second. Two papers in which adults look for a hidden rule carry much of the lead: without them it is +0.07 SD (-0.19 to +0.34). Still open: what it does for school pupils (with their four papers alone the range is about twice as wide), and whether anything lasts, since only two papers tested a day or more later. Sources: 10.3389/feduc.2018.00100, 10.1016/j.jecp.2008.08.004, 10.1207/s1532690xci1602_2, 10.1037/0022-0663.95.4.774, 10.48550/arxiv.2604.00142, 10.1016/j.learninstruc.2020.101438, 10.1111/j.1551-6709.2010.01113.x, https://cognition.princeton.edu/sites/default/files/cognition/files/explaining_constrains_learning.pdf, 10.1186/s12909-015-0308-3, 10.22492/ije.5.si.03.

**It depends: waiting until learners are ready for the next part.** `worked_then_faded` waits; `problem_solving` goes on at a fixed day.

It depends on what you want learners to be able to do.

**A test made for what was taught.** 88 experiments: waiting until learners are ready did better than going on at a fixed day, by about 22 places in a line of 100 on average (likely 19 to 24). It is in none of the numbers below. In these studies, waiting meant until learners had reached a set level on a test, often 80 to 100% right. For school classes with the same time on both sides, another review found less: +0.26 SD in the middle study, and on average nothing left 4 to 12 weeks later.

*What you can do:* Go by the research, for learners like those studied.

*Figures:* +0.57 SD for waiting until learners are ready, likely range +0.51 to +0.63; 87 papers (12 with school pupils, 75 with adults), 88 experiments; the same time on both sides in some papers only; tested on the course's own exam; searched in 1990; put together by a published review, whose numbers two AI readers read here and no person has checked. Without the paper that matters most: +0.50 to +0.62 SD. In the middle one of eight studies that measured it, the side that waited took 4% more teaching time. College students mostly worked at their own pace, school classes mostly moved on together after extra help. Eleven studies, mostly with college students, tested again 4 to 48 weeks later: +0.71 SD. In college courses with this rule slightly more students dropped out. In a trial of 2018 with 914 college students, those who had to get 90% right before moving on and got a supporting message each week were well ahead of those with the messages alone; without the messages, they had no clear lead over ordinary classes. Still open: whether the other side was taught the same things: where both sides aimed at the same test, the lead may be smaller. Nearly all of these studies are from 1969 to 1986. Sources: 10.3102/00346543060002265, 10.3102/00346543057002175, 10.24059/olj.v22i3.1317.

**A standardized test of the whole subject.** 7 experiments, no difference shown. That doesn't mean they work equally well. If there is a difference, it is small: on average, waiting until learners are ready is likely between 0 places behind and 6 places ahead in a line of 100.

*What you can do:* Choose on time, cost or what suits your learners.

*Figures:* +0.07 SD for waiting until learners are ready, likely range -0.01 to +0.16; 7 papers (7 with school pupils), 7 experiments; the same time on both sides; tested on standardized tests of maths or reading; searched in 2026; put together by two AI readers from a published review's table, each study counted alike, and no person has checked it. The four studies that assigned classes, schools or pupils by chance: +0.04 SD (-0.06 to +0.13). The authors of the other review say that two of the seven don't compare this kind of teaching with ordinary teaching; without them it is +0.08 (-0.05 to +0.21). Still open: whether it would show after more than a year, since such a test asks much that the classes weren't taught. The studies are from 1970 to 1985, and a search in 2026 found no later one that fits. Sources: 10.3102/00346543057002175.

*How to read the figures.* A line of 100: picture 100 learners in order of their score; 9 places ahead means that the learner in the middle moves up past 9 others. This is worked out from SD (standard deviation), the scale researchers use, and assumes bell-shaped scores. 0.2 SD is often called small, 0.5 middling, 0.8 large. Likely range: where the real average probably lies (a 95% interval).

Design `b-worked-examples-fading`; engine component; reference arm `problem_solving`. Run: N 400 learners, spent seeds [0, 1, 2], 16 worlds, 48 jobs, 821 CPU seconds.
Simulated start: year 2, school day 181; target maths components [5, 6].
Harness v1 (12 Nov 2026): lesson path curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py lesson); case_lesson is not used; checks workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table; restudy workarounds.restudy: W.restudy plus one practice item's study stability (approximation); hints off workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True. Each works around a world.py defect (hole log: worked around in evaluator, fix belongs in world.py).

Assumed (defaults, each in the hole log):
- ell_share = unknown (not represented)
- motivation_orientation = unknown (narrative: no check run when unknown (roadmap section 3))
- anxiety = unknown (not represented)
- self_efficacy = unknown (the cohort's own self-concept spread)

Decision check (from the goal horizon): **delayed_7**.

## Outputs by arm

Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute value rests on (evaluator/levels.yaml).

| output | arm | base | seed SD | range | level |
|---|---|---:|---:|---|:-:|
| immediate | problem_solving | 0.332 | 0.018 | 0.321 to 0.417 | 1 |
| immediate | worked_then_faded | 0.325 | 0.020 | 0.319 to 0.415 | 1 |
| delayed_7 | problem_solving | 0.324 | 0.017 | 0.311 to 0.410 | 1 |
| delayed_7 | worked_then_faded | 0.317 | 0.019 | 0.305 to 0.408 | 1 |
| delayed_30 | problem_solving | 0.304 | 0.017 | 0.281 to 0.391 | 1 |
| delayed_30 | worked_then_faded | 0.296 | 0.019 | 0.273 to 0.388 | 1 |
| practice_accuracy | problem_solving | 0.322 | 0.004 | 0.302 to 0.396 | 1 |
| practice_accuracy | worked_then_faded | 0.336 | 0.005 | 0.309 to 0.421 | 1 |
| time_on_task_min | problem_solving | 7.8 | 0.3 | 7.6 to 8.5 | 1 |
| time_on_task_min | worked_then_faded | 8.0 | 0.3 | 7.8 to 8.7 | 1 |
| completion | problem_solving | 0.474 | 0.023 | 0.461 to 0.551 | 1 |
| completion | worked_then_faded | 0.499 | 0.012 | 0.473 to 0.576 | 1 |
| disengaged_share | problem_solving | 0.225 | 0.011 | 0.207 to 0.240 | 1 |
| disengaged_share | worked_then_faded | 0.233 | 0.024 | 0.201 to 0.234 | 1 |
| misconception_errors | problem_solving | 0.320 | 0.050 | 0.252 to 0.330 | 2 |
| misconception_errors | worked_then_faded | 0.334 | 0.066 | 0.260 to 0.343 | 2 |

## Comparisons with the reference arm

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|
| immediate | worked_then_faded vs problem_solving | -0.007 | lower | -0.011 to +0.001 | 93% | 1 |
| delayed_7 | worked_then_faded vs problem_solving | -0.007 | lower | -0.011 to +0.001 | 93% | 1 |
| delayed_30 | worked_then_faded vs problem_solving | -0.007 | lower | -0.011 to +0.000 | 86% | 1 |
| practice_accuracy | worked_then_faded vs problem_solving | +0.014 | higher | +0.006 to +0.025 | 100% | 1 |
| time_on_task_min | worked_then_faded vs problem_solving | +0.2 | higher | +0.1 to +0.3 | 100% | 1 |
| completion | worked_then_faded vs problem_solving | +0.025 | higher | +0.013 to +0.037 | 100% | 1 |
| disengaged_share | worked_then_faded vs problem_solving | +0.007 | unclear (within 2 seed SE) | -0.010 to +0.007 | 29% | 1 |
| misconception_errors | worked_then_faded vs problem_solving | +0.015 | unclear (within 2 seed SE) | -0.006 to +0.021 | 93% | 2 |

### By prior attainment third (general maths level at the start)

Base difference arm minus reference, and range across counted worlds. Shown for every design so the answer's dependence on prior attainment is visible (roadmap section 3, rule 2).

| output | arm | bottom third | middle third | top third |
|---|---|---|---|---|
| immediate | worked_then_faded | +0.001 (-0.008 to +0.007) | -0.006 (-0.015 to +0.005) | -0.017 (-0.024 to -0.002) |
| delayed_7 | worked_then_faded | +0.001 (-0.009 to +0.006) | -0.007 (-0.015 to +0.004) | -0.016 (-0.024 to -0.001) |
| delayed_30 | worked_then_faded | +0.001 (-0.007 to +0.005) | -0.007 (-0.016 to +0.002) | -0.016 (-0.023 to -0.003) |

## Worlds

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes | worked_then_faded: -0.007 | world.py defaults at HEAD |
| space_off | clean | yes | worked_then_faded: -0.010 | consolidate.ABLATIONS; half-lives frozen at teaching (interacts with forgetting) |
| space_v7f | clean | yes | worked_then_faded: +0.001 | the v7f rival spacing rule (consolidate.ABLATIONS) |
| kc_half_short | parameter | yes | worked_then_faded: -0.007 | KC_HALF / 2. constants.yaml flags KC_HALF wrong-quantity, abstract-only, off-population; the halving is a judgement, not a range from a source |
| kc_half_long | parameter | yes | worked_then_faded: -0.004 | KC_HALF x 2 (same caveat) |
| sp_g2_low | parameter | yes | worked_then_faded: -0.002 | SP_G2 is unsourced (constants.yaml: judgement, citation NONE); 1 and 3 bracket the default 2 by judgement |
| sp_g2_high | parameter | yes | worked_then_faded: -0.008 | as sp_g2_low |
| no_forgetting | broken | NO | worked_then_faded: -0.008 | ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range |
| no_retrieval_bonus | clean | yes | worked_then_faded: -0.006 | ablation-specs section 1, arm (i): retrieval-independent learning (not yet in consolidate.ABLATIONS) |
| no_item_memory | clean | yes | worked_then_faded: -0.008 | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |
| no_lesson_attachment | clean | yes | worked_then_faded: -0.003 | clean_switches.py (ENC_FLOOR 1, BETA_LAMBDA 0): every lesson encoded, every half-life KC_HALF |
| no_anchor_encoding | incomplete | yes | worked_then_faded: -0.002 | rival_coupling_cc.install AE 0 (discrimination v2): a PARTIAL lesson-attachment arm (only the between-learner variation in anchoring removed; mean kept), not a coupling ablation |
| no_load | clean | yes | worked_then_faded: -0.011 | ablation-specs section 1: the no_load arm |
| no_discrimination | clean | yes | worked_then_faded: -0.011 | consolidate.ABLATIONS |
| no_known | clean | yes | worked_then_faded: -0.001 | consolidate.ABLATIONS; moves no held-out target (dossier) |
| no_quitting | sensitivity | NO | worked_then_faded: -0.012 | this evaluator's dose check: quit chance ~0 everywhere (Q0 -50), so every arm gets its planned practice (not a plausible world: shown, never counted in a range); separates a design's effect from practice lost to quitting (restudy cannot quit at all) |

## Alignment checker (principles/check_alignment.py), per arm

One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle model-check states are not shown (this evaluator reads no pass/miss record).

**problem_solving** (problem_solving): 3 flags; not represented: none; asks about: anxiety, goal_horizon, self_efficacy, stereotype_threat_context
- [at_risk] feedback-type / fbtype-children-ability-praise (level 1): for primary-age children praise the strategy or the work, never ability
- [at_risk] interleaving / interleave-children (level 1): effect sizes come mostly from university samples; school evidence is thin (one seventh-grade classroom study positive)
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university
- tension mastery-learning vs interleaving (level 0): unit-by-unit mastery keeps practice blocked by type; interleaving mixes earlier types into later sets. Resolve by mixing earlier types into review sets after each unit's criterion.

**worked_then_faded** (worked_then_faded): 5 flags; not represented: self-explanation; asks about: anxiety, goal_horizon, reading_level, self_efficacy, stereotype_threat_context
- [at_risk] feedback-type / fbtype-children-ability-praise (level 1): for primary-age children praise the strategy or the work, never ability
- [at_risk] interleaving / interleave-children (level 1): effect sizes come mostly from university samples; school evidence is thin (one seventh-grade classroom study positive)
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university
- [at_risk] worked-examples / we-mixed-class (level 1): in a mixed class full examples suit the less-prepared; give completion examples to those with more prior knowledge, checked on an unsupported changed problem
- [at_risk] worked-examples / we-wide-spread (level 1): a single level of guidance cannot suit a wide spread of prior knowledge (expertise reversal at the top of the spread)
- tension mastery-learning vs interleaving (level 0): unit-by-unit mastery keeps practice blocked by type; interleaving mixes earlier types into later sets. Resolve by mixing earlier types into review sets after each unit's criterion.
- tension retrieval-practice vs worked-examples (level 0): for novices, examples come first and retrieval of the procedure later; both draw on the same session time.

## Mapping (spec field -> simulator)

| field | value | status | how | approximation |
|---|---|---|---|---|
| population.age_years | [9, 10] | maps | the world's learners are 8.5 at the start of year 1 and 10.5 at the end of year 2 (age() = 8.5 + 2 cycle + day/180); a mean age under 9.5 starts the design in year 1 (school day 46, target maths components 2 and 3), otherwise in year 2 (day 181, components 5 and 6) |  |
| population.subject | mathematics | maps | school mathematics -> the maths domain; other school subjects -> their domain (calibrated mainly on maths targets); anything else is out of range |  |
| population.setting | class_led | approximates | class_led: the world as built (classes of CLASS_SIZE 25, weekly teacher refutation, peers) | self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) |
| population.language_of_instruction | English | hole | no language in the model; recorded only |  |
| population.prior_attainment | mixed | approximates | novice: outputs on the bottom third of the cohort by general maths level at the design start; advanced: the top third; mixed: everyone. Every design also reports each third, so the answer's dependence on this field is shown | general maths level, not knowledge of THIS content |
| population.content_vs_grade | at | approximates | see content.difficulty_vs_population |  |
| population.prior_spread | wide | approximates | wide: the cohort as built; narrow: outputs on the middle half by general maths level |  |
| population.cohort_size | large | approximates | fixed: CLASS_SIZE 25 (an infrastructure constant read at build and by board_chance) |  |
| population.ell_share | unknown (assumed) | hole |  |  |
| population.delayed_checks_planned | yes | maps | sets which checks the report leads with; the simulator computes the delayed checks either way |  |
| population.sequencing_control | system | approximates | system and teacher: the harness's fixed order |  |
| population.feedback_available | immediate | maps | read with the design's feedback lever |  |
| population.motivation_orientation | unknown (assumed) | approximates | the world's learners carry achievement-goal traits (mastery-approach, performance-approach); intrinsic -> outputs also shown for the top third by mastery-approach goal in maths | goal orientation is not intrinsic motivation; nothing in the model is undermined by rewards |
| population.task_interest | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stakes | graded | hole | recorded for the checker; test effort in the world reads class incentive, not the design's stakes |  |
| population.goal_horizon | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stereotype_threat_context | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.anxiety | unknown (assumed) | hole | no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry |  |
| population.self_efficacy | unknown (assumed) | approximates | maths self-concept beta; high/low -> outputs also shown for the top/bottom third by beta | self-concept is not task self-efficacy; the PISA efficacy x demand moderator (level 3) is not in the response equation |
| population.reading_level | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| content.format | cr | maps | attempt(fmt='mc'|'cr') in practice; test_score(fmt=...) at checks |  |
| content.items_per_skill | 20 | approximates | practice draws from the world's ITEMS_PER_COMP (20) items per component | the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated |
| content.element_interactivity | high | approximates | not set: the components' own element counts (E_INNER) stand; recorded for the alignment checker | element interactivity is a property of the world's components, not settable per design |
| content.confusable | yes | approximates | not set: neighbouring components' similarity (sim, up to SIM_MAX) stands; recorded for the checker | how confusable two skills are is drawn at build, not designed |
| arms.problem_solving.teach-problem-solving: Teach | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.problem_solving.teach-problem-solving: Problem solving.sessions | days [0, 1, 2, 3] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.problem_solving.teach-problem-solving: Problem solving.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.problem_solving.mixed-practice: Mixed practice.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.problem_solving.mixed-practice: Mixed practice.order | interleaved | maps | blocked: cued=True (the item announces its component); interleaved: cued=False, sel_hi = the highest target position, skills in a fixed shuffled order |  |
| arms.problem_solving.mastery-check: Mastery check.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.problem_solving.mastery-check: Mastery check.attempts_per_skill | up to 20 attempts in one session | approximates | effort is drawn once per session and falls by .05 per attempt slot, school_day's convention | school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on |
| arms.problem_solving.mastery-check: Mastery check.mastery | {'criterion': 0.8, 'window': 4, 'max_attempts': 10} | approximates | harness stopping rule: a learner stops practising a skill in a session once the last `window` attempts reach `criterion`, or at `max_attempts` | the rule reads observed accuracy, not an estimator's belief (state-estimation is outside the world) |
| arms.worked_then_faded.teach-worked-faded: Teach | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.worked_then_faded.teach-worked-faded: Worked examples to fading.sessions | days [0, 1, 2, 3] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.worked_then_faded.teach-worked-faded: Worked examples to fading | True | hole |  |  |
| arms.worked_then_faded.teach-worked-faded: Worked examples to fading.activity | worked_example | approximates | W.attempt(assist=True) for the given share of attempts: two unautomated elements removed, +.5 logit, gain halved on automated elements | an assisted attempt is still an attempt the learner answers (a completion problem), not studying a worked solution; it is credited as a retrieval for spacing (space()) and item stability (update_stability) like any unguessed attempt |
| arms.worked_then_faded.teach-worked-faded: Worked examples to fading.assist_share | assist share [1.0, 0.67, 0.33, 0.0] | approximates | W.attempt(assist=True) for the given share of attempts: two unautomated elements removed, +.5 logit, gain halved on automated elements | an assisted attempt is still an attempt the learner answers (a completion problem), not studying a worked solution; it is credited as a retrieval for spacing (space()) and item stability (update_stability) like any unguessed attempt |
| arms.worked_then_faded.mixed-practice: Mixed practice.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.worked_then_faded.mixed-practice: Mixed practice.order | interleaved | maps | blocked: cued=True (the item announces its component); interleaved: cued=False, sel_hi = the highest target position, skills in a fixed shuffled order |  |
| arms.worked_then_faded.mastery-check: Mastery check.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.worked_then_faded.mastery-check: Mastery check.attempts_per_skill | up to 20 attempts in one session | approximates | effort is drawn once per session and falls by .05 per attempt slot, school_day's convention | school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on |
| arms.worked_then_faded.mastery-check: Mastery check.mastery | {'criterion': 0.8, 'window': 4, 'max_attempts': 10} | approximates | harness stopping rule: a learner stops practising a skill in a session once the last `window` attempts reach `criterion`, or at `max_attempts` | the rule reads observed accuracy, not an estimator's belief (state-estimation is outside the world) |
| arms.problem_solving.pattern | teach-problem-solving@0 -> mixed-practice@7 -> mastery-check@8 | approximates | packs run in the given order on the same target skills; the gaps between pack starts are the schedule lever (spacing between packs) | every pack works on the same target skills: a progression in which later packs teach new skills that build on earlier ones is not represented |
| arms.worked_then_faded.pattern | teach-worked-faded@0 -> mixed-practice@7 -> mastery-check@8 | approximates | packs run in the given order on the same target skills; the gaps between pack starts are the schedule lever (spacing between packs) | every pack works on the same target skills: a progression in which later packs teach new skills that build on earlier ones is not represented |

## Holes for this design (20), by scope

### pack (4)

- **[UNMAPPED LEVER] no-self-explanation** (importance 2; study): self_explanation = True: no lever in the simulator Where: no code. Remedy: a mechanism for generation of links from explanations (principles.yaml self-explanation: L1 row 38 MISSING), calibrated on a self-explanation trial at this age
- **[APPROXIMATED LEVER] long-session-extrapolation** (importance 3; study): session_length: school_day runs 2-6 attempts a day per domain; a session of more than 8 attempts extrapolates that linear fatigue (24 attempts take effort down by 1.2), and the world's quit rule after each failure, far past what they were set on Where: world.py school_day (tau - 0.05 * slot); evaluator evaluate.py practice(). Remedy: within-session fatigue and quitting by attempt position from an open log (e.g. ASSISTments or Eedi sessions at ages 8-11), then a session-length rule fitted to it
- **[APPROXIMATED LEVER] lesson-path-split** (importance 2; code fix): activity.lesson: world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable Where: world.py case_lesson vs lessons; evaluator workarounds.lesson. Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, the curriculum path, used for every design lesson; recorded as harness.lesson_path). give lessons() a targeted form (components and learners as arguments) so a design's lesson runs the attachment path the curriculum uses
- **[APPROXIMATED LEVER] worked-example-is-assisted-attempt** (importance 2; code fix): activity.worked_example: an assisted attempt is still an attempt the learner answers (a completion problem), not studying a worked solution; it is credited as a retrieval for spacing (space()) and item stability (update_stability) like any unguessed attempt Where: world.py attempt (assist; retr does not exclude assist). Remedy: add a study-a-solution activity (gain with no retrieval credit, load from reading the solution) and test it against the expertise-reversal literature

### pattern (2)

- **[UNMAPPED LEVER] pattern-progression-rule** (importance 2; code fix): pack use 'mastery-check' advances when the class has finished mixed practice: the evaluator runs pack uses at fixed days, so a gate between packs (advance on mastery or completion) is ignored Where: evaluator evaluate.py run_arm (fixed session days). Remedy: per-learner pack start days driven by the previous pack's outcome
- **[APPROXIMATED LEVER] pattern-skill-progression** (importance 2; code fix): a pattern's packs all act on the same target skills; a progression across skills (pack 2 teaches what builds on pack 1) has no representation, because coupling within a domain is uniform (no prerequisite order) and the evaluator gives a design one fixed set of targets Where: world.py M (uniform within domain); evaluator compile.py start.targets. Remedy: per-pack target skills and a prerequisite-ordered coupling, calibrated on randomised order data (knowledge-structure edges row: almost every edge is unknown from data)

### population (4)

- **[DEFAULTED POPULATION FIELD] default-anxiety** (importance 1; external data): population.anxiety unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-ell-share** (importance 1; external data): population.ell_share unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-motivation** (importance 1; study): population.motivation_orientation unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: only matters with extrinsic features (leaderboards, points); measure the moderator first (board moderator-motivation, level 1)
- **[DEFAULTED POPULATION FIELD] default-self-efficacy** (importance 1; external data): population.self_efficacy unknown; filled with 'unknown' (the cohort's own self-concept spread); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator

### output (7)

- **[WEAK MECHANISM] comparison-not-carried-by-its-lever** (importance 3; study): design b-worked-examples-fading: differences survive switching off the mechanism their evidence level is read from, so something else in the world carries them: immediate 'worked_then_faded' vs 'problem_solving' under no_load (cognitive-load off): -0.011 against -0.007; delayed_7 'worked_then_faded' vs 'problem_solving' under no_load (cognitive-load off): -0.011 against -0.007 Where: evaluator levers.yaml worlds. Remedy: decompose the difference (dose, effort, item memory, the lever's mechanism) before quoting its level; then test the carrying path, not the named one
- **[WEAK MECHANISM] weak:mech-cognitive-load** (importance 3; study): mech-cognitive-load (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and a human-coded reference
- **[WEAK MECHANISM] weak:mech-effort-state** (importance 3; study): mech-effort-state (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a firmer effort target and rivals
- **[WEAK MECHANISM] weak:mech-memory-forgetting** (importance 3; study): mech-memory-forgetting (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a target separating memory-forgetting from spacing (flight 2 retention, half B)
- **[WEAK MECHANISM] weak:mech-observation-measurement** (importance 3; study): mech-observation-measurement (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation; TIMSS G4 item-response study
- **[WEAK MECHANISM] weak:mech-response-and-within-task-learning** (importance 3; study): mech-response-and-within-task-learning (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and rivals (xes3g5m study)
- **[WEAK MECHANISM] weak:synth-completion** (importance 3; study): synth-completion (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1

### world (1)

- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): world 'no_forgetting' (broken): ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range Where: consolidate.ABLATIONS / out/audit/ablation-specs-2026-11-11.md. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)

### code (2)

- **[CODE DEFECT] case-lesson-half-life** (importance 2; code fix): case_lesson (and refutation_lesson) leave a component's half-life at its build value KC_HALF, while lessons() sets KC_HALF exp(BETA_LAMBDA (A - ENC_MID)); a component taught through a harness forgets at a different base rate than one taught by the curriculum Where: world.py case_lesson vs lessons (w.half). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, lessons()'s body targeted (bit-identical to W.lessons), used for every design lesson). one lesson path with the attachment and half-life rule (see lesson-path-split)
- **[CODE DEFECT] test-score-ignores-item-table** (importance 2; code fix): test_score draws fresh item difficulties (0.3 component + .6 item SD) and never reads delta_item, so a check's difficulty cannot be set and practice items and check items come from different difficulty tables Where: world.py test_score (delta drawn inside). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.test_score_items: test_score's fixed form with each item's difficulty from the world's item table (delta_item), plus an offset argument; used for every check). a difficulty offset (or an item table) argument on test_score, draw-aligned at 0

