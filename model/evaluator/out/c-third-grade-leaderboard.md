# Third graders, above-grade content, leaderboard and timed checks

**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned largely to the literature the principles come from, so agreement with a principle is not independent evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant ablations, parameter settings), not confidence intervals.

## What LearnerSim can't tell you here, and what the research says

### leaderboard against no_leaderboard

LearnerSim has no rule for one thing in which these designs differ. The simulated differences further down cover only the rest: a public leaderboard.

**Too little research to say: points for finishing.** `leaderboard` gives points; `no_leaderboard` gives none.

This is about points, badges, ranking lists and other game elements together. No review was found on points for finishing alone. We found only 3 experiments, by 3 research groups: too few to say which is better. None of these studies assigned learners by chance. Learners may still have had this in front of them during the test, and the review doesn't say. So far, and not enough to go by: in all three, classes with game elements were ahead. A later review counts nine studies with pupils, also ahead, but the range it prints for them can't be right, and it doesn't say how they were assigned. Second graders who were paid for each book they read showed no clear lead in reading. Motivation is another matter: once a reward for finishing was no longer on offer, learners went on by themselves less than those never offered one (-0.36 SD, 20 studies, adults among them).

*What you can do:* Treat it as open. If it matters to you, try both and compare.

*Figures:* 3 papers (3 with school pupils), 3 experiments; time on the two sides not stated; tested on tests of knowledge; searched in 2017; put together by a published review, whose numbers two AI readers read here and no person has checked. Sources: 10.1007/s10648-019-09498-w, 10.23095/ETI.2022.23.2.207, 10.1093/qje/qjr045, 10.1037/0033-2909.125.6.627.

*How to read the figures.* A line of 100: picture 100 learners in order of their score; 9 places ahead means that the learner in the middle moves up past 9 others. This is worked out from SD (standard deviation), the scale researchers use, and assumes bell-shaped scores. 0.2 SD is often called small, 0.5 middling, 0.8 large. Likely range: where the real average probably lies (a 95% interval).

Design `c-third-grade-leaderboard`; engine component; reference arm `no_leaderboard`. Run: N 400 learners, spent seeds [0, 1, 2], 21 worlds, 63 jobs, 238 CPU seconds.
Simulated start: year 1, school day 46; target maths components [2, 3].
Harness v1 (12 Nov 2026): lesson path curriculum: lessons()'s attachment path targeted at the design's components (evaluator/workarounds.py lesson); case_lesson is not used; checks workarounds.test_score_items: test_score's fixed form, item difficulties from the world's item table; restudy workarounds.restudy: W.restudy plus one practice item's study stability (approximation); hints off workarounds.install_hints_switch: HELP_PROP 0 per call, help_ok stays True. Each works around a world.py defect (hole log: worked around in evaluator, fix belongs in world.py).

Assumed (defaults, each in the hole log):
- prior_attainment = mixed (the simulated cohort as built (world.build); no TIMSS/PISA/ECLS-K norm is mapped onto it yet)
- prior_spread = wide (the simulated cohort as built)
- ell_share = unknown (not represented)
- motivation_orientation = unknown (narrative: no check run when unknown (roadmap section 3))
- anxiety = unknown (not represented)
- self_efficacy = unknown (the cohort's own self-concept spread)
- prior_attainment (on this content) = novice (content above grade with prior attainment unanswered (the alignment checker's one derivation); in the simulator it is the above-grade knowledge scaling, and outputs stay on the whole class)

Decision check (from the goal horizon): **delayed_7**.

## Outputs by arm

Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute value rests on (evaluator/levels.yaml).

| output | arm | base | seed SD | range | level |
|---|---|---:|---:|---|:-:|
| immediate | no_leaderboard | 0.569 | 0.057 | 0.559 to 0.601 | 1 |
| immediate | leaderboard | 0.566 | 0.059 | 0.559 to 0.606 | 1 |
| delayed_7 | no_leaderboard | 0.557 | 0.055 | 0.546 to 0.589 | 1 |
| delayed_7 | leaderboard | 0.554 | 0.057 | 0.546 to 0.594 | 1 |
| delayed_30 | no_leaderboard | 0.526 | 0.049 | 0.514 to 0.555 | 1 |
| delayed_30 | leaderboard | 0.523 | 0.052 | 0.512 to 0.559 | 1 |
| practice_accuracy | no_leaderboard | 0.737 | 0.013 | 0.719 to 0.800 | 1 |
| practice_accuracy | leaderboard | 0.734 | 0.008 | 0.721 to 0.805 | 1 |
| time_on_task_min | no_leaderboard | 12.8 | 0.1 | 12.3 to 13.0 | 1 |
| time_on_task_min | leaderboard | 12.7 | 0.1 | 12.2 to 13.0 | 1 |
| completion | no_leaderboard | 0.887 | 0.007 | 0.881 to 0.912 | 1 |
| completion | leaderboard | 0.884 | 0.008 | 0.880 to 0.912 | 1 |
| disengaged_share | no_leaderboard | 0.108 | 0.006 | 0.094 to 0.113 | 1 |
| disengaged_share | leaderboard | 0.112 | 0.002 | 0.090 to 0.112 | 1 |
| self_concept_change | no_leaderboard | -0.084 | 0.015 | -0.133 to -0.061 | 1 |
| self_concept_change | leaderboard | -0.085 | 0.009 | -0.133 to -0.061 | 1 |
| belonging_change | no_leaderboard | -0.001 | 0.001 | -0.001 to -0.000 | 1 |
| belonging_change | leaderboard | -0.001 | 0.001 | -0.001 to -0.001 | 1 |
| curriculum_attempts | no_leaderboard | 108.4 | 0.6 | 101.8 to 109.5 | 1 |
| curriculum_attempts | leaderboard | 107.0 | 0.7 | 100.6 to 108.4 | 1 |

## Comparisons with the reference arm

Difference arm minus reference (paired, same learners). Direction is called only when the base difference exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign and, on the three test scores, is at least half a percentage point (0.005). "Unsure" beside a direction: the base world names it, and at least one counted world doesn't share it by that rule. Level: rows the difference rests on (the levers that differ, plus the output's own rows).

| output | arm vs ref | base diff | direction | range | worlds agreeing | level |
|---|---|---:|---|---|---:|:-:|
| immediate | leaderboard vs no_leaderboard | -0.003 | unclear (within 2 seed SE) | -0.003 to +0.007 | 0% | 2 |
| delayed_7 | leaderboard vs no_leaderboard | -0.003 | lower, unsure (see below) | -0.004 to +0.006 | 0% | 1 |
| delayed_30 | leaderboard vs no_leaderboard | -0.003 | unclear (within 2 seed SE) | -0.004 to +0.005 | 0% | 1 |
| practice_accuracy | leaderboard vs no_leaderboard | -0.003 | unclear (within 2 seed SE) | -0.003 to +0.004 | 37% | 1 |
| time_on_task_min | leaderboard vs no_leaderboard | -0.1 | unclear (within 2 seed SE) | -0.1 to +0.1 | 42% | 1 |
| completion | leaderboard vs no_leaderboard | -0.003 | lower, unsure (see below) | -0.007 to +0.008 | 53% | 1 |
| disengaged_share | leaderboard vs no_leaderboard | +0.005 | unclear (within 2 seed SE) | -0.004 to +0.005 | 42% | 1 |
| self_concept_change | leaderboard vs no_leaderboard | -0.001 | unclear (within 2 seed SE) | -0.002 to +0.004 | 63% | 1 |
| belonging_change | leaderboard vs no_leaderboard | -0.000 | lower, unsure (see below) | -0.000 to +0.000 | 68% | 1 |
| curriculum_attempts | leaderboard vs no_leaderboard | -1.4 | lower, unsure (see below) | -1.8 to +0.0 | 95% | 1 |

**What the unsure answers depend on.** The simulator's default version names each direction, and not every version that we ran bears it out:

- leaderboard vs no_leaderboard (delayed_7): lower by default. Even by default the difference is under half a percentage point, too small to choose a design for.
- leaderboard vs no_leaderboard (completion): lower by default. 9 of the 18 other versions don't share it, so don't rely on it.
- leaderboard vs no_leaderboard (belonging_change): lower by default. 6 of the 18 other versions don't share it, so don't rely on it.
- leaderboard vs no_leaderboard (curriculum_attempts): lower by default. Neither is shown to be ahead if a leaderboard doesn't change how much learners practise by choice.

**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is not a confidence interval, and it is **likely to be too narrow**: there are few versions, chosen by hand, and settings we didn't try could give a smaller or a larger difference. For example, we don't try mental load at half or at twice its usual weight, skills that are less alike, or rereading that teaches more. When we did, on many designs like these, most ranges came out wider. So use a range as a rough guide to how big a difference is, not as its limits.

**How learners forget isn't settled.** So one version uses LearnerSim's older rule for it, which has one kind of forgetting where today's has two. An answer that is clear here holds under both rules. Running the older rule doesn't mean that we think it is right.

**When a test score isn't marked unsure.** Every version that we ran then puts the same design ahead by at least half a percentage point. That is a fifth of one question on a test of 40; a smaller difference is no reason to choose a design. The other numbers have no such least size: there every version only has to point the same way. **Would the same answer come again?** With other random draws, a clear answer came again 96% of the time (95% interval 85% to 98%), and never the other way. On worked examples it was 82% and on hints and feedback 84%, both from few clear answers. We tried this on 48 pairs of designs in school maths at ages 8 to 11, on the test 30 days later only, never on blocked against mixed practice, and before the version with the older rule for forgetting was added. Only the random draws changed; other rules in the simulator weren't tried. It tells you how steady the report is, not whether it is right about real learners.

### By prior attainment third (general maths level at the start)

Base difference arm minus reference, and range across counted worlds. Shown for every design so the answer's dependence on prior attainment is visible (roadmap section 3, rule 2).

| output | arm | bottom third | middle third | top third |
|---|---|---|---|---|
| immediate | leaderboard | -0.003 (-0.007 to +0.012) | -0.008 (-0.009 to +0.011) | +0.003 (-0.006 to +0.009) |
| delayed_7 | leaderboard | -0.003 (-0.007 to +0.013) | -0.009 (-0.009 to +0.009) | +0.003 (-0.005 to +0.010) |
| delayed_30 | leaderboard | -0.004 (-0.007 to +0.011) | -0.009 (-0.009 to +0.009) | +0.004 (-0.008 to +0.010) |

The version with the older rule for forgetting is not in this table: it is run for the whole class only.

## Worlds

| world | status | counted | per-world difference on the decision check | note |
|---|---|:-:|---|---|
| base | clean | yes | leaderboard: -0.003 | world.py defaults at HEAD |
| space_off | clean | yes | leaderboard: +0.002 | consolidate.ABLATIONS; half-lives frozen at teaching (interacts with forgetting). It turns off the older rule only, for the slow kind of forgetting. The main memory rule (G9, form 5) stays on: a right answer still makes a skill last longer, the more so the more had been forgotten, and a try on a later day still brings back what was forgotten. So a lead of spread practice that survives this can still be spacing: no_lengthening turns off both |
| space_v7f | clean | yes | leaderboard: -0.001 | the v7f rival spacing rule (consolidate.ABLATIONS) |
| kc_half_short | parameter | yes | leaderboard: -0.001 | KC_HALF / 2. constants.yaml flags KC_HALF wrong-quantity, abstract-only, off-population; the halving is a judgement, not a range from a source |
| kc_half_long | parameter | yes | leaderboard: -0.002 | KC_HALF x 2 (same caveat) |
| sp_g2_low | parameter | yes | leaderboard: +0.002 | SP_G2 is unsourced (constants.yaml: judgement, citation NONE); 1 and 3 bracket the default 2 by judgement |
| sp_g2_high | parameter | yes | leaderboard: -0.000 | as sp_g2_low |
| older_memory | rival | yes | leaderboard: -0.001 | LearnerSim's memory rule before the quicker kind of forgetting was added (G9 0, nothing else changed): one kind of forgetting, and what a lesson or rereading taught doesn't fade quickly until it is recalled. Run because how learners forget isn't settled, not because this rule is thought right. For the whole class only: its results by thirds of the class are not worked out, stored or shown, and a design about part of the class doesn't run it |
| no_forgetting | broken | NO | leaderboard: -0.003 | ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range |
| no_retrieval_bonus | clean | yes | leaderboard: -0.004 | ablation-specs section 1, arm (i): retrieval-independent learning (not yet in consolidate.ABLATIONS) |
| no_item_memory | clean | yes | leaderboard: +0.001 | clean_switches.py (MEM_FAST, MEM_DUR 0; no-op and scope tests in test_clean_switches.py); leaves FSRS stability (tracked, unread in the skill response), so in the fact paradigm it removes only the short boost |
| no_lesson_attachment | clean | yes | leaderboard: +0.001 | clean_switches.py (ENC_FLOOR 1, BETA_LAMBDA 0): every lesson encoded, every half-life KC_HALF |
| no_anchor_encoding | incomplete | yes | leaderboard: +0.003 | rival_coupling_cc.install AE 0 (discrimination v2): a PARTIAL lesson-attachment arm (only the between-learner variation in anchoring removed; mean kept), not a coupling ablation |
| no_growth_coupling | clean | yes | leaderboard: +0.006 | rival_coupling_cc.install GC 0 (discrimination v2): limit() = k_tilde; the clean coupling arm (consolidate's no_coupling .05 also rescales lesson anchoring) |
| no_load | clean | yes | leaderboard: +0.006 | ablation-specs section 1: the no_load arm |
| no_goals | over-broad | yes | leaderboard: -0.002 | shared with help-seeking-gaming; also cuts Q_MAP (quitting) and VIS_PAP (board); incomplete (explain gate, agentic engagement) |
| no_self_concept_comparison | clean | yes | leaderboard: -0.001 | ablation-specs section 1 (not yet in consolidate.ABLATIONS) |
| no_board_norm | sensitivity | yes | leaderboard: +0.000 | this evaluator's lever-specific null: the board's two channels off; not an ablation of record |
| no_quitting | sensitivity | NO | leaderboard: +0.002 | this evaluator's dose check: quit chance ~0 everywhere (Q0 -50), so every arm gets its planned practice (not a plausible world: shown, never counted in a range); separates a design's effect from practice lost to quitting (restudy cannot quit at all) |
| above_mild | parameter | yes | leaderboard: -0.001 | content above grade, milder (knowledge of the targets x .8) |
| above_severe | parameter | yes | leaderboard: -0.000 | content above grade, more severe (x .4) |

## Alignment checker (principles/check_alignment.py), per arm

One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle model-check states are not shown (this evaluator reads no pass/miss record).

**no_leaderboard** (no_leaderboard): 3 flags; not represented: none; asks about: anxiety, goal_horizon, prior_spread
- intake warning (level 2): difficulty mismatch: content above the learners' grade; calibrate starting difficulty to the learners, not the content's grade, and expect low early success
- [at_risk] retrieval-practice / retrieval-no-delayed-check (level 1): the benefit is on a delayed test; with no delayed check it is never observed and restudy can look as good
- [at_risk] retrieval-practice / retrieval-novice-fail (level 1): learners who fail most recall attempts gain little; give a brief study pass or cues first so most attempts succeed
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university
- tension retrieval-practice vs worked-examples (level 0): for novices, examples come first and retrieval of the procedure later; both draw on the same session time.

**leaderboard** (leaderboard): 4 flags; not represented: none; asks about: motivation_orientation, anxiety, goal_horizon, prior_spread, self_efficacy
- intake warning (level 2): difficulty mismatch: content above the learners' grade; calibrate starting difficulty to the learners, not the content's grade, and expect low early success
- [violated] competition-leaderboards / lb-children-public (level 1): for children under 12 avoid public individual ranking and prizes for completion; prefer informational feedback and team scores
- [at_risk] retrieval-practice / retrieval-no-delayed-check (level 1): the benefit is on a delayed test; with no delayed check it is never observed and restudy can look as good
- [at_risk] retrieval-practice / retrieval-novice-fail (level 1): learners who fail most recall attempts gain little; give a brief study pass or cues first so most attempts succeed
- [at_risk] retrieval-practice / retrieval-young (level 1): found across ages, but smaller in elementary school than at university
- tension retrieval-practice vs worked-examples (level 0): for novices, examples come first and retrieval of the procedure later; both draw on the same session time.

## Mapping (spec field -> simulator)

| field | value | status | how | approximation |
|---|---|---|---|---|
| population.age_years | [8, 9] | maps | the world's learners are 8.5 at the start of year 1 and 10.5 at the end of year 2 (age() = 8.5 + 2 cycle + day/180); a mean age under 9.5 starts the design in year 1 (school day 46, target maths components 2 and 3), otherwise in year 2 (day 181, components 5 and 6) |  |
| population.subject | mathematics | maps | school mathematics -> the maths domain; other school subjects -> their domain (calibrated mainly on maths targets); anything else is out of range |  |
| population.setting | class_led | approximates | class_led: the world as built (classes of CLASS_SIZE 25, weekly teacher refutation, peers) | self_paced and mixed run in the same class world: there is no out-of-class learner, and no learner choice of what to study (choice.py is a side model, not registered) |
| population.language_of_instruction | English | hole | no language in the model; recorded only |  |
| population.prior_attainment | mixed (assumed) | approximates | novice: outputs on the bottom third of the cohort by general maths level at the design start; advanced: the top third; mixed: everyone. Every design also reports each third, so the answer's dependence on this field is shown | general maths level, not knowledge of THIS content |
| population.content_vs_grade | above | approximates | see content.difficulty_vs_population |  |
| population.prior_spread | wide (assumed) | approximates | wide: the cohort as built; narrow: outputs on the middle half by general maths level |  |
| population.cohort_size | large | approximates | fixed: CLASS_SIZE 25 (an infrastructure constant read at build and by board_chance) |  |
| population.ell_share | unknown (assumed) | hole |  |  |
| population.delayed_checks_planned | no | maps | sets which checks the report leads with; the simulator computes the delayed checks either way |  |
| population.sequencing_control | system | approximates | system and teacher: the harness's fixed order |  |
| population.feedback_available | immediate | maps | read with the design's feedback lever |  |
| population.motivation_orientation | unknown (assumed) | approximates | the world's learners carry achievement-goal traits (mastery-approach, performance-approach); intrinsic -> outputs also shown for the top third by mastery-approach goal in maths | goal orientation is not intrinsic motivation; nothing in the model is undermined by rewards |
| population.task_interest | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stakes | low | hole | recorded for the checker; test effort in the world reads class incentive, not the design's stakes |  |
| population.goal_horizon | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.stereotype_threat_context | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| population.anxiety | unknown (assumed) | hole | no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry |  |
| population.self_efficacy | unknown (assumed) | approximates | maths self-concept beta; high/low -> outputs also shown for the top/bottom third by beta | self-concept is not task self-efficacy; the PISA efficacy x demand moderator (level 3) is not in the response equation |
| population.reading_level | unknown | not used | narrative or estimate field unknown: no check run on it (roadmap section 3) |  |
| content.difficulty_vs_population | above | approximates | content above the learners: their knowledge of the target components is scaled down (theta, theta0, peak x f; f .6 central, .4 and .8 as population settings in the ensemble); below: x 1.5 capped at .95 of the limit | there is no item-difficulty-relative-to-grade lever: within a domain coupling is uniform (no prerequisite order), and test_score draws its own item difficulties, ignoring the world's item table, so a check's items cannot be made harder |
| content.format | mc | maps | attempt(fmt='mc'|'cr') in practice; test_score(fmt=...) at checks |  |
| content.mc_options | 4 | approximates | test_score(options=n) at checks | practice items keep the world's option layout (response.py), whatever the spec says |
| content.items_per_skill | 20 | approximates | practice draws from the world's ITEMS_PER_COMP (20) items per component | the item count per component is fixed at build (an infrastructure constant); a design with fewer distinct items gets 20, so item repetition and its item-memory gain are understated |
| content.element_interactivity | high | approximates | not set: the components' own element counts (E_INNER) stand; recorded for the alignment checker | element interactivity is a property of the world's components, not settable per design |
| content.confusable | no | approximates | not set: neighbouring components' similarity (sim, up to SIM_MAX) stands; recorded for the checker | how confusable two skills are is drawn at build, not designed |
| arms.no_leaderboard.Teach the method | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.no_leaderboard.Timed practice.sessions | days [0, 1, 2, 3, 4, 7, 8, 9, 10, 11] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.no_leaderboard.Timed practice.features.timed | True | hole |  |  |
| arms.no_leaderboard.Timed practice.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.no_leaderboard.Timed practice.time_budget_min | 10 min | approximates | a learner's session stops when the summed simulated response times of its attempts reach the budget | lesson time, reading time and restudy time are not simulated, so the budget covers attempts only |
| arms.leaderboard.Teach the method | tell | approximates | the curriculum's lesson on every target component (evaluator workarounds.lesson: lessons()'s body targeted at the design's learners and components, tested bit-identical to W.lessons): encoding from anchors, G_UNANCHORED of the gain when unencoded, hybrid misconceptions, half-life KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), familiarity and span. Harness v1 (12 Nov); v0 used W.case_lesson('tell'), which skips all of this | world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable |
| arms.leaderboard.Timed practice race.sessions | days [0, 1, 2, 3, 4, 7, 8, 9, 10, 11] | maps | sessions run on a branch at the given calendar offsets from the design start; between sessions W.school_day runs the ordinary curriculum, whose items never touch the design's target components (they sit ahead of the taught position) | a session falling on a weekend runs on the next school day (calendar() maps school days to calendar days, 5 in 7) |
| arms.leaderboard.Timed practice race.features.timed | True | hole |  |  |
| arms.leaderboard.Timed practice race.features.points_for_completion | True | hole |  |  |
| arms.leaderboard.Timed practice race.social.leaderboard | True | approximates | World.board = True on the branch for the design window | the board acts only on OPTIONAL curriculum practice volume, through the class's peer norm (VIS_COST x hide x chance of being on the board, VIS_PAP for performance-approach learners off it); it ranks all-subject accuracy, not the design's items; it has no self-concept, anxiety, competition or reward channel, so it cannot move the design's own outcomes except through coupling |
| arms.leaderboard.Timed practice race.activity | retrieval | maps | W.attempt on the target component, constructed response by default, help_ok True (hints, rapid guessing, gaming and attribution live), session effort drawn once as school_day does (effort(), minus .05 per slot) |  |
| arms.leaderboard.Timed practice race.time_budget_min | 10 min | approximates | a learner's session stops when the summed simulated response times of its attempts reach the budget | lesson time, reading time and restudy time are not simulated, so the budget covers attempts only |

## Holes for this design (32), by scope

### pack (4)

- **[UNMAPPED LEVER] no-time-pressure** (importance 3; study): timed = True: no lever in the simulator Where: world.py: response time is an output (attempt rt), never an input; no anxiety state. Remedy: timed vs untimed practice trial data with accuracy, speed and anxiety; then a time-limit lever acting on effort and the anxiety moderator
- **[UNMAPPED LEVER] no-reward-contingency** (importance 2; study): social.points_for_completion = True: no lever in the simulator Where: no code (principles.yaml competition-leaderboards: no contingency, no undermining). Remedy: points, badges and streaks need a reward-contingency lever (and undermining for intrinsic learners); source first, a field A/B test second
- **[APPROXIMATED LEVER] leaderboard-volume-only** (importance 3; study): social.leaderboard: the board acts only on OPTIONAL curriculum practice volume, through the class's peer norm (VIS_COST x hide x chance of being on the board, VIS_PAP for performance-approach learners off it); it ranks all-subject accuracy, not the design's items; it has no self-concept, anxiety, competition or reward channel, so it cannot move the design's own outcomes except through coupling Where: world.py school_day (w.board), board_chance. Remedy: a randomised leaderboard trial at ages 8-11 with achievement, self-concept and anxiety outcomes; then a comparison channel from the board into self-concept
- **[APPROXIMATED LEVER] lesson-path-split** (importance 2; code fix): activity.lesson: world.py has no targeted lesson, so the evaluator runs a copy of lessons()'s body; one lesson kind only (the curriculum's), so case_lesson's 'separate', 'compare' and 'invent' kinds are not designable Where: world.py case_lesson vs lessons; evaluator workarounds.lesson. Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, the curriculum path, used for every design lesson; recorded as harness.lesson_path). give lessons() a targeted form (components and learners as arguments) so a design's lesson runs the attachment path the curriculum uses

### population (8)

- **[UNMAPPED LEVER] anxiety-moderator-missing** (importance 3; code fix): the design uses public_ranking, timed, which population.anxiety moderates; no anxiety state in the world (grep: none); PISA 2022 anxiety x item demand is a measured moderator (board moderator-anxiety, level 3) that the simulator does not carry Where: world.py (no state). Remedy: add an anxiety state with the measured PISA anxiety x demand and omission moderators (level 3, one source), and an anxiety output
- **[APPROXIMATED LEVER] no-content-level-lever** (importance 3; code fix): content above grade: there is no item-difficulty-relative-to-grade lever: within a domain coupling is uniform (no prerequisite order), and test_score draws its own item difficulties, ignoring the world's item table, so a check's items cannot be made harder Where: world.py test_score (delta drawn inside), item_eta (delta_item, practice only), M (uniform within domain). Remedy: a difficulty offset argument on test_score and a prerequisite-ordered coupling, then calibrate 'content above grade' on a corpus with grade-coded items (e.g. TIMSS G4 items by curriculum grade)
- **[DEFAULTED POPULATION FIELD] default-prior-attainment** (importance 2; external data): population.prior_attainment unknown; defaulted to 'mixed' (the simulated cohort as built (world.build); no TIMSS/PISA/ECLS-K norm is mapped onto it yet), marked assumed Where: evaluator/levers.yaml population. Remedy: map the cohort's level distribution onto age-band norms (TIMSS G4, ECLS-K:2011) so 'unknown' means a sourced distribution with a width
- **[DEFAULTED POPULATION FIELD] default-anxiety** (importance 1; external data): population.anxiety unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-ell-share** (importance 1; external data): population.ell_share unknown; filled with 'unknown' (not represented); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator
- **[DEFAULTED POPULATION FIELD] default-motivation** (importance 1; study): population.motivation_orientation unknown and has no default for this age band Where: evaluator/levers.yaml population. Remedy: only matters with extrinsic features (leaderboards, points); measure the moderator first (board moderator-motivation, level 1)
- **[DEFAULTED POPULATION FIELD] default-prior-spread** (importance 1; external data): population.prior_spread unknown; defaulted to 'wide' (the simulated cohort as built), marked assumed Where: evaluator/levers.yaml population. Remedy: class-level spread norms by age band (e.g. TIMSS G4 within-class SD)
- **[DEFAULTED POPULATION FIELD] default-self-efficacy** (importance 1; external data): population.self_efficacy unknown; filled with 'unknown' (the cohort's own self-concept spread); the simulator does not represent it, so the answer cannot move the prediction Where: evaluator/levers.yaml population. Remedy: a sourced age-band distribution, and a channel in the model if the field is a measured moderator

### output (12)

- **[WEAK MECHANISM] dose-carried-by-quitting** (importance 3; study): design c-third-grade-leaderboard: with quitting off, the immediate difference 'leaderboard' vs 'no_leaderboard' falls from -0.003 to +0.001: most of it is practice lost to quitting (completion is a level-1 output; the model's effort carry is about four times the measured value) Where: world.py quit_chance; evaluate.py practice(). Remedy: refit effort carry and quitting to measured values (board: synth-completion) before a design comparison that changes session length is read
- **[WEAK MECHANISM] dose-carried-by-quitting** (importance 3; study): design c-third-grade-leaderboard: with quitting off, the delayed_7 difference 'leaderboard' vs 'no_leaderboard' falls from -0.003 to +0.002: most of it is practice lost to quitting (completion is a level-1 output; the model's effort carry is about four times the measured value) Where: world.py quit_chance; evaluate.py practice(). Remedy: refit effort carry and quitting to measured values (board: synth-completion) before a design comparison that changes session length is read
- **[WEAK MECHANISM] weak:mech-effort-state** (importance 3; study): mech-effort-state (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a firmer effort target and rivals
- **[WEAK MECHANISM] weak:mech-memory-forgetting** (importance 3; study): mech-memory-forgetting (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: a target separating memory-forgetting from spacing (flight 2 retention, half B)
- **[WEAK MECHANISM] weak:mech-observation-measurement** (importance 3; study): mech-observation-measurement (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation; TIMSS G4 item-response study
- **[WEAK MECHANISM] weak:mech-response-and-within-task-learning** (importance 3; study): mech-response-and-within-task-learning (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and rivals (xes3g5m study)
- **[WEAK MECHANISM] weak:synth-completion** (importance 3; study): synth-completion (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: refit effort carry to the measured .21 and compare completion with j6esa and ATTR-1
- **[WEAK MECHANISM] weak:mech-self-concept-comparison** (importance 2; study): mech-self-concept-comparison (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: an ablation and a held-out row (TIMSS G4 I/E)
- **[WEAK MECHANISM] weak:synth-belonging** (importance 2; study): synth-belonging (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: ECLS-K:2011 belonging items at grades 3-5 as a held-out row
- **[WEAK MECHANISM] weak:synth-motivation** (importance 2; study): synth-motivation (level 1) caps the evidence level of outputs that rest on it Where: evaluator/levels.yaml. Remedy: value-achievement ablation and held-out row
- **[MISSING OUTPUT] no-anxiety-output** (importance 3; code fix): output 'anxiety' was asked for and the simulator cannot produce it Where: world.py (no state for it). Remedy: add an anxiety state (see anxiety-moderator-missing); until then report the literature direction only (board synth-anxiety, level 1)
- **[MISSING OUTPUT] no-motivation-output** (importance 2; study): output 'motivation' was asked for and the simulator cannot produce it Where: world.py (no state for it). Remedy: value and expectancy forms are screened, not adopted (board synth-motivation, level 1); value-achievement needs an ablation and a held-out row

### world (6)

- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): world 'no_forgetting' (broken): ablation-specs section 3: does not stop forgetting (spacing caps half-lives at HALF_MAX 2000 on the first new-day retrieval); run to show its effect on this design, never counted in a range Where: consolidate.ABLATIONS / out/audit/ablation-specs-2026-11-11.md. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)
- **[BROKEN/OVER-BROAD ABLATION] no-forgetting-broken** (importance 3; code fix): observed in this design: under no_forgetting the arm 'no_leaderboard' still loses 0.030 proportion correct between the end-of-design check and 30 days later Where: world.py space (HALF_MAX cap), decay_to. Remedy: a switch inside decay_to (and _mem_decay) that skips the decay steps (ablation-specs section 3)
- **[BROKEN/OVER-BROAD ABLATION] lever-null-ineffective:no_board_norm** (importance 2; code fix): design c-third-grade-leaderboard: world 'no_board_norm' (the null of a lever this design varies) leaves the immediate comparison 'leaderboard' vs 'no_leaderboard' where it was (-0.003 base, +0.000 under it): the lever has no channel to this outcome Where: this evaluator's lever-specific null: the board's two channels off; not an ablation of record. Remedy: check the lever's path to the outcome; if none is meant, say so in levers.yaml
- **[BROKEN/OVER-BROAD ABLATION] lever-null-ineffective:no_self_concept_comparison** (importance 2; code fix): design c-third-grade-leaderboard: world 'no_self_concept_comparison' (the null of a lever this design varies) leaves the immediate comparison 'leaderboard' vs 'no_leaderboard' where it was (-0.003 base, -0.001 under it): the lever has no channel to this outcome Where: ablation-specs section 1 (not yet in consolidate.ABLATIONS). Remedy: check the lever's path to the outcome; if none is meant, say so in levers.yaml
- **[BROKEN/OVER-BROAD ABLATION] no-goals-over-broad** (importance 2; code fix): world 'no_goals' (over-broad): shared with help-seeking-gaming; also cuts Q_MAP (quitting) and VIS_PAP (board); incomplete (explain gate, agentic engagement) Where: consolidate.ABLATIONS / out/audit/ablation-specs-2026-11-11.md. Remedy: split GOAL_SCALE into one scale per claim (ablation-specs section 2)
- **[BROKEN/OVER-BROAD ABLATION] no-ablation:time_budget** (importance 1; code fix): lever time_budget rests on response-and-within-task-learning, and no ablation or sensitivity world bears on it, so its share of the prediction cannot be shown Where: world.py attempt (rt). Remedy: an ablation of its mechanism (ablation-specs section 1)

### code (2)

- **[CODE DEFECT] case-lesson-half-life** (importance 2; code fix): case_lesson (and refutation_lesson) leave a component's half-life at its build value KC_HALF, while lessons() sets KC_HALF exp(BETA_LAMBDA (A - ENC_MID)); a component taught through a harness forgets at a different base rate than one taught by the curriculum Where: world.py case_lesson vs lessons (w.half). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.lesson, lessons()'s body targeted (bit-identical to W.lessons), used for every design lesson). one lesson path with the attachment and half-life rule (see lesson-path-split)
- **[CODE DEFECT] test-score-ignores-item-table** (importance 2; code fix): test_score draws fresh item difficulties (0.3 component + .6 item SD) and never reads delta_item, so a check's difficulty cannot be set and practice items and check items come from different difficulty tables Where: world.py test_score (delta drawn inside). Remedy: WORKED AROUND IN EVALUATOR, FIX BELONGS IN WORLD.PY (MAIN SESSION) (workarounds.test_score_items: test_score's fixed form with each item's difficulty from the world's item table (delta_item), plus an offset argument; used for every check). a difficulty offset (or an item table) argument on test_score, draw-aligned at 0

