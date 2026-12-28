# Worked examples then fading vs problem solving (mixed-attainment class, ages 9-10)

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

## What LearnerSim can't tell you here, and what the research says

### worked_then_faded against problem_solving

LearnerSim has no rule for two things in which these designs differ. The simulated differences further down cover only the rest: what learners do in each session; steps worked out for the learner.

**The research can't tell them apart: asking learners to explain.** `worked_then_faded` asks learners to explain in part of the practice; `problem_solving` doesn't ask.

14 experiments, no difference shown. That doesn't mean they work equally well. On average, asking learners to explain could still be anywhere from 4 places behind to 20 places ahead in a line of 100, so it may matter either way. Studies differ a lot, so a single course could come out quite differently.

*What you can do:* If it matters to you, try both and compare. Otherwise choose on time, cost or what suits your learners.

*Figures:* +0.22 SD for asking learners to explain, likely range -0.10 to +0.53, spread between studies 0.42; 10 papers (4 with school pupils, 7 with adults), 14 experiments; the same time on both sides; tested on new questions; searched in 2026; put together by one AI reader; a second one read nine of the ten papers, and no person has checked it. Two papers in which adults look for a hidden rule carry much of the lead: without them it is +0.07 SD (-0.20 to +0.33). Still open: what it does for school pupils (with their four papers alone the range is about twice as wide), and whether anything lasts, since only two papers tested a day or more later. Sources: 10.3389/feduc.2018.00100, 10.1016/j.jecp.2008.08.004, 10.1207/s1532690xci1602_2, 10.1037/0022-0663.95.4.774, 10.48550/arxiv.2604.00142, 10.1016/j.learninstruc.2020.101438, 10.1111/j.1551-6709.2010.01113.x, https://cognition.princeton.edu/sites/default/files/cognition/files/explaining_constrains_learning.pdf, 10.1186/s12909-015-0308-3, 10.22492/ije.5.si.03.

**The research can't tell them apart: waiting until learners are ready for the next part.** `worked_then_faded` waits; `problem_solving` goes on at a fixed day.

This is about waiting until learners reach a set level on a test. If your design waits for something else, it doesn't apply.

**A test made for what was taught.** 5 experiments that assigned learners by chance, no difference shown. That doesn't mean they work equally well. On average, waiting until learners are ready could still be anywhere from 7 places behind to 29 places ahead in a line of 100, so it may matter either way. The average is on the side of waiting, and four of the five are too. In the middle one of six later tests, 4 to 12 weeks on, nothing was left.

*What you can do:* If it matters to you, try both and compare. Otherwise choose on time, cost or what suits your learners.

*Figures:* +0.31 SD for waiting until learners are ready, likely range -0.18 to +0.80; 5 papers (5 with school pupils), 5 experiments; the same time on both sides; tested on tests made for the study; searched in 2026; put together by two AI readers from a published review's table, each study counted alike, and no person has checked it. The review prints only the direction of one of the five; its size (-0.19) is from another review. A different version of the review has +0.66 for the study that has +0.90 here. With that size and without the first study it would be a lead, +0.37 (+0.04 to +0.70); neither alone changes the answer. All eight studies, however classes were assigned: +0.33 SD (+0.06 to +0.60). Seven studies by chance, four of which gave the side that waited more time: +0.30 (+0.08 to +0.52). Another review has a larger lead in 12 school studies, +0.63 SD, but not all of them gave both sides the same time. Still open: whether the other side was taught the same things: where both sides aimed at the same test, the lead may be smaller. And whether the time was truly the same, which the review says was hard to tell. The studies are from 1970 to 1986, and a search in 2026 found no later one that fits. Sources: 10.3102/00346543057002175, 10.3102/00346543060002265.

**A standardized test of the whole subject.** 4 experiments that assigned learners by chance, no difference shown. That doesn't mean they work equally well. If there is a difference, it is small: on average, waiting until learners are ready is likely between 2 places behind and 5 places ahead in a line of 100.

*What you can do:* Choose on time, cost or what suits your learners.

*Figures:* +0.04 SD for waiting until learners are ready, likely range -0.06 to +0.13; 4 papers (4 with school pupils), 4 experiments; the same time on both sides; tested on standardized tests of maths or reading; searched in 2026; put together by two AI readers from a published review's table, each study counted alike, and no person has checked it. All seven studies, however classes were assigned: +0.07 SD (-0.01 to +0.16). The authors of another review say that two of the four don't compare this kind of teaching with ordinary teaching; without them two are left, too few to say. Still open: whether it would show after more than a year, since such a test asks much that the classes weren't taught. The studies are from 1970 to 1985, and a search in 2026 found no later one that fits. Sources: 10.3102/00346543057002175, 10.3102/00346543060002265.

*How to read the figures.* A line of 100: picture 100 learners in order of their score; 9 places ahead means that the learner in the middle moves up past 9 others. This is worked out from SD (standard deviation), the scale researchers use, and assumes bell-shaped scores. 0.2 SD is often called small, 0.5 middling, 0.8 large. Likely range: where the real average probably lies (a 95% interval).

*Were books open in the tests?* Many sources don't say, and then the average is a little less sure than its likely range shows. Allowing for that would move the ends of a range by no more than about 0.02 SD, and by up to about 0.13 SD on the least kind assumptions. These numbers are our judgement: nobody has measured them.

Design `b-worked-examples-fading`; engine component; reference arm `problem_solving`. Run: N 400 learners, spent seeds [0, 1, 2], 17 worlds, 51 jobs, 193 CPU seconds.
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
| immediate | problem_solving | 0.354 | 0.089 | 0.353 to 0.480 | 1 |
| immediate | worked_then_faded | 0.374 | 0.091 | 0.352 to 0.499 | 1 |
| delayed_7 | problem_solving | 0.330 | 0.085 | 0.330 to 0.455 | 1 |
| delayed_7 | worked_then_faded | 0.350 | 0.087 | 0.330 to 0.473 | 1 |
| delayed_30 | problem_solving | 0.274 | 0.076 | 0.274 to 0.388 | 1 |
| delayed_30 | worked_then_faded | 0.291 | 0.079 | 0.278 to 0.404 | 1 |
| practice_accuracy | problem_solving | 0.656 | 0.023 | 0.641 to 0.719 | 1 |
| practice_accuracy | worked_then_faded | 0.692 | 0.035 | 0.684 to 0.739 | 1 |
| time_on_task_min | problem_solving | 10.0 | 0.2 | 9.8 to 10.2 | 1 |
| time_on_task_min | worked_then_faded | 9.9 | 0.2 | 9.7 to 10.1 | 1 |
| completion | problem_solving | 0.791 | 0.017 | 0.780 to 0.832 | 1 |
| completion | worked_then_faded | 0.813 | 0.021 | 0.801 to 0.840 | 1 |
| disengaged_share | problem_solving | 0.130 | 0.009 | 0.113 to 0.130 | 1 |
| disengaged_share | worked_then_faded | 0.126 | 0.006 | 0.115 to 0.126 | 1 |
| misconception_errors | problem_solving | 0.368 | 0.029 | 0.323 to 0.368 | 2 |
| misconception_errors | worked_then_faded | 0.351 | 0.027 | 0.311 to 0.354 | 2 |

## Comparisons with the reference arm

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign and, on the three test scores, is at least half a percentage point (0.005). "Unsure" beside a direction: the base world names it, and at least one counted world doesn't share it by that rule. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|
| immediate | worked_then_faded vs problem_solving | +0.020 | higher, unsure (see below) | -0.009 to +0.024 | 73% | 1 |
| delayed_7 | worked_then_faded vs problem_solving | +0.020 | higher, unsure (see below) | -0.008 to +0.023 | 73% | 1 |
| delayed_30 | worked_then_faded vs problem_solving | +0.017 | higher, unsure (see below) | -0.003 to +0.020 | 73% | 1 |
| practice_accuracy | worked_then_faded vs problem_solving | +0.037 | higher | +0.009 to +0.043 | 100% | 1 |
| time_on_task_min | worked_then_faded vs problem_solving | -0.1 | unclear (within 2 seed SE) | -0.2 to +0.0 | 93% | 1 |
| completion | worked_then_faded vs problem_solving | +0.022 | higher | +0.008 to +0.025 | 100% | 1 |
| disengaged_share | worked_then_faded vs problem_solving | -0.004 | unclear (within 2 seed SE) | -0.009 to +0.002 | 87% | 1 |
| misconception_errors | worked_then_faded vs problem_solving | -0.017 | lower | -0.022 to -0.004 | 100% | 2 |

**What the unsure answers depend on.** The simulator's default version names each direction, and not every version that we ran bears it out:

- worked_then_faded vs problem_solving (immediate): higher by default. Neither is shown to be ahead if learners forget twice as fast; or if mental load plays no part; or if knowing a skill well doesn't make its answers more reliable. The difference is under half a percentage point if spreading practice over days helps by a different rule.
- worked_then_faded vs problem_solving (delayed_7, delayed_30): higher by default. Neither is shown to be ahead if knowing a skill well doesn't make its answers more reliable. The difference is under half a percentage point if spreading practice over days helps by a different rule; or if learners forget twice as fast; or if mental load plays no part.

**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is not a confidence interval, and it is **likely to be too narrow**: there are few versions, chosen by hand, and settings we didn't try could give a smaller or a larger difference. For example, we don't try mental load at half or at twice its usual weight, skills that are less alike, or rereading that teaches more. When we did, on many designs like these, most ranges came out wider. So use a range as a rough guide to how big a difference is, not as its limits.

**How learners forget isn't settled.** So one version uses LearnerSim's older rule for it, which has one kind of forgetting where today's has two. An answer that is clear here holds under both rules. Running the older rule doesn't mean that we think it is right.

**These designs aren't compared at equal time.** Each side does the tries it asks for. In this report a worked example takes as long as solving the same problem. Real learners may need more time for one than for the other, so don't read a lead here as a lead for the same minutes of study.

**When a test score isn't marked unsure.** Every version that we ran then puts the same design ahead by at least half a percentage point. That is a fifth of one question on a test of 40; a smaller difference is no reason to choose a design. The other numbers have no such least size: there every version only has to point the same way. **Would the same answer come again?** With other random draws, a clear answer came again 96% of the time (95% interval 85% to 98%), and never the other way. On worked examples it was 82% and on hints and feedback 84%, both from few clear answers. We tried this on 48 pairs of designs in school maths at ages 8 to 11, on the test 30 days later only, never on blocked against mixed practice, and before the version with the older rule for forgetting was added. Only the random draws changed; other rules in the simulator weren't tried. It tells you how steady the report is, not whether it is right about real learners.

### By prior attainment third (general maths level at the start)

Base difference arm minus reference, and range across counted worlds. Shown for every design so the answer's dependence on prior attainment is visible (roadmap section 3, rule 2).

| output | arm | bottom third | middle third | top third |
|---|---|---|---|---|
| immediate | worked_then_faded | +0.021 (-0.005 to +0.032) | +0.017 (-0.007 to +0.027) | +0.023 (-0.024 to +0.030) |
| delayed_7 | worked_then_faded | +0.020 (-0.000 to +0.030) | +0.017 (-0.006 to +0.026) | +0.022 (-0.022 to +0.028) |
| delayed_30 | worked_then_faded | +0.018 (+0.002 to +0.024) | +0.009 (-0.004 to +0.024) | +0.024 (-0.016 to +0.027) |

The version with the older rule for forgetting is not in this table: it is run for the whole class only.

## Worlds

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes | worked_then_faded: +0.020 | world.py defaults at HEAD |
| space_off | clean | yes | worked_then_faded: +0.022 | consolidate.ABLATIONS; half-lives frozen at teaching (interacts with forgetting). It turns off the older rule only, for the slow kind of forgetting. The main memory rule (G9, form 5) stays on: a right answer still makes a skill last longer, the more so the more had been forgotten, and a try on a later day still brings back what was forgotten. So a lead of spread practice that survives this can still be spacing: no_lengthening turns off both |
| space_v7f | clean | yes | worked_then_faded: +0.003 | the v7f rival spacing rule (consolidate.ABLATIONS) |
| kc_half_short | parameter | yes | worked_then_faded: +0.001 | KC_HALF / 2. constants.yaml flags KC_HALF wrong-quantity, abstract-only, off-population; the halving is a judgement, not a range from a source |
| kc_half_long | parameter | yes | worked_then_faded: +0.023 | KC_HALF x 2 (same caveat) |
| sp_g2_low | parameter | yes | worked_then_faded: +0.010 | SP_G2 is unsourced (constants.yaml: judgement, citation NONE); 1 and 3 bracket the default 2 by judgement |
| sp_g2_high | parameter | yes | worked_then_faded: +0.019 | as sp_g2_low |
| older_memory | rival | yes | worked_then_faded: +0.020 | LearnerSim's memory rule before the quicker kind of forgetting was added (G9 0, nothing else changed): one kind of forgetting, and what a lesson or rereading taught doesn't fade quickly until it is recalled. Run because how learners forget isn't settled, not because this rule is thought right. For the whole class only: its results by thirds of the class are not worked out, stored or shown, and a design about part of the class doesn't run it |
| no_forgetting | broken | NO | worked_then_faded: +0.025 | ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range |
| no_retrieval_bonus | clean | yes | worked_then_faded: +0.009 | ablation-specs section 1, arm (i): retrieval-independent learning (not yet in consolidate.ABLATIONS) |
| no_item_memory | clean | yes | worked_then_faded: +0.015 | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |
| no_lesson_attachment | clean | yes | worked_then_faded: +0.008 | clean_switches.py (ENC_FLOOR 1, BETA_LAMBDA 0): every lesson encoded, every half-life KC_HALF |
| no_anchor_encoding | incomplete | yes | worked_then_faded: +0.014 | rival_coupling_cc.install AE 0 (discrimination v2): a PARTIAL lesson-attachment arm (only the between-learner variation in anchoring removed; mean kept), not a coupling ablation |
| no_load | clean | yes | worked_then_faded: +0.001 | ablation-specs section 1: the no_load arm |
| no_discrimination | clean | yes | worked_then_faded: +0.018 | consolidate.ABLATIONS |
| no_known | clean | yes | worked_then_faded: -0.008 | consolidate.ABLATIONS; moves no held-out target (dossier) |
| no_quitting | sensitivity | NO | worked_then_faded: +0.012 | this evaluator's dose check: quit chance ~0 everywhere (Q0 -50), so every arm gets its planned practice (not a plausible world: shown, never counted in a range); separates a design's effect from practice lost to quitting (restudy cannot quit at all) |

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

### output (6)

- **[WEAK MECHANISM] weak:mech-cognitive-load** (importance 3; study): mech-cognitive-load (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and a human-coded reference
- **[WEAK MECHANISM] weak:mech-effort-state** (importance 3; study): mech-effort-state (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a firmer effort target and rivals
- **[WEAK MECHANISM] weak:mech-memory-forgetting** (importance 3; study): mech-memory-forgetting (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a target separating memory-forgetting from spacing (flight 2 retention, half B)
- **[WEAK MECHANISM] weak:mech-observation-measurement** (importance 3; study): mech-observation-measurement (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation; TIMSS G4 item-response study
- **[WEAK MECHANISM] weak:mech-response-and-within-task-learning** (importance 3; study): mech-response-and-within-task-learning (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and rivals (xes3g5m study)
- **[WEAK MECHANISM] weak:synth-completion** (importance 3; study): synth-completion (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1

### world (2)

- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): world 'no_forgetting' (broken): ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range Where: consolidate.ABLATIONS / out/audit/ablation-specs-2026-11-11.md. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)
- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): observed in this design: under no_forgetting the arm 'problem_solving' still loses 0.065 proportion correct between the end-of-design check and 30 days later Where: world.py space (HALF_MAX cap), decay_to. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)

### code (2)

- **[CODE DEFECT] case-lesson-half-life** (importance 2; code fix): case_lesson (and refutation_lesson) leave a component's half-life at its build value KC_HALF, while lessons() sets KC_HALF exp(BETA_LAMBDA (A - ENC_MID)); a component taught through a harness forgets at a different base rate than one taught by the curriculum Where: world.py case_lesson vs lessons (w.half). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, lessons()'s body targeted (bit-identical to W.lessons), used for every design lesson). one lesson path with the attachment and half-life rule (see lesson-path-split)
- **[CODE DEFECT] test-score-ignores-item-table** (importance 2; code fix): test_score draws fresh item difficulties (0.3 component + .6 item SD) and never reads delta_item, so a check's difficulty cannot be set and practice items and check items come from different difficulty tables Where: world.py test_score (delta drawn inside). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.test_score_items: test_score's fixed form with each item's difficulty from the world's item table (delta_item), plus an offset argument; used for every check). a difficulty offset (or an item table) argument on test_score, draw-aligned at 0

