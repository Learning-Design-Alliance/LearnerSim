# D0090 E3's default: the fading read when there are selection learners, and the nested learner level off

Recorded 24 Dec 2026. Replaces the default set in [D0080](D0080-e3-nest-default.md); D0080's claim rule stands for a model that
has the level. Made by an agent, under the programme's rule for an agent's own pull request. A minor change under VERSIONING.md:
defaults of the state estimator change, not the simulated learners. It ships in the release after 1.2.0. **The last release, 1.2.0,
has neither item pooling nor the learner level,** so no release has had the level on by default. No band, target, plant, reference
or fast-tier check changes, so no band review is needed.

**Decision.** `estimator.calibrate`, on pooled items (`E3_ITEM_POOL`, unchanged):

- **The fading read is on when `calibrate` is given selection learners** (`fade_select`, an `Att` of learners kept apart from the
  calibration learners). Evidence fades to the answer's time before each forecast (`decay_read`), the gap term is fitted
  (`FADING_FIT`), and the forgetting law's retention is raised to a rate chosen on the selection learners from `FADE_RATES`
  (1, .5, .25, .1, 0) by one-step log loss, ties to the larger. 1 is ACT-R's law and 0 is no fading. `m.meta["fade_rate"]` holds it.
- **The fading read takes its starting point from learners' first three answers on a component** (`first_encounter` 3, in
  `FADING_FIT`), the setting it was read with. `first_encounter="default"` is 3 with the read and 0, as before, without it; a number
  given to `calibrate` wins. See "The starting point" below.
- **`calibrate` warns when learners practise one component each and `first_encounter` is 0** (`ONE_COMPONENT_NOTE`, also in
  `m.meta["calibrate_defaults"]`): claims can then promise too much.
- **With no selection learners the default is pooled items alone** (`E3_FADING_NO_SELECT` None): the read stays as it was (lazy: a
  forecast does not know that time has passed), byte for byte. `calibrate` logs that forecasts do
  not fade, and the model's `m.meta["calibrate_defaults"]` says so, so that a caller cannot use the fallback unknowingly.
  A rate can be set by hand (`fading=.5`), and `fading=None` turns the read off.
- **The nested learner level (NEST) is off by default** (`E3_NEST` None). `nest="on"` is D0080's default, byte for byte
  (`E3_WITH_NEST`).
- **Claims.** A claim's evidence already faded to the claim time (D0081). It now fades at the model's rate, so the filter and the
  claim agree. A claim does not read the gap term, as before. With no level there is nothing for the shared-level rule to add.
- **Where the read was not read** (a grading likelihood, the graph prior, K16 loadings, item variances, unit levels, practice nodes,
  the nested level, MML calibration, or a fading setting given by hand), the default is off and `m.meta["calibrate_defaults"]` says so.

**Evidence.** The research programme's pre-registered development readings on public corpora, all already spent (development, not
validation). The adoption rule was the programme's: shown better overall on each corpus, and no worse than a stated margin in each
pre-declared stratum: a learner's first answer on a component, later answers by the time since the last one, and items the fit had
not seen. Each set of answers sharing a timestamp was forecast from its start. A planted detection floor on fresh simulated seeds
passed before each reading.

- **First reading, four corpora.** The fading read over pooled items was better overall on all four and passed on three. On the
  fourth, one stratum, an hour to a day after the last answer, was too noisy to show it safe; no loss was shown there. By the rule
  fixed in advance it was not adopted.
- **Second reading.** That corpus once more, on about five times as many other learners, with the same code, rule and margin. The read
  passed, in that stratum too. **It was run because the first had failed there, so its pass is weaker evidence than a first pass.**
- **Not worse than the setting it replaces.** On the second reading's learners the default was compared with pooled items and the
  level, the default on the development branch: it was better overall and passed the same rule.
- **The level was better overall on all four corpora, and worse on a learner's first answer on a component on two of them,** with the
  fading read and without it. A level learned on components a learner has practised is carried to components they have not met,
  where it need not hold. Fixing its variances at `NEST_DEFAULT` did not change that. Shrinking it on first answers, or leaving it
  out there, repaired them on some corpora and did not pass on all.

The readings and their numbers are reported with the research release that carries them.

**What it costs.**

- **Without selection learners the default forecasts a little worse over all answers than pooled items with the level did,** on each
  of the four corpora. That is the price of not carrying the level's loss on first answers.
- With them, answers within an hour of the last one are forecast slightly less well than with the level, inside the margin.
- Choosing the rate costs one filter run for each of five rates, and the fading read makes the calibration slower.

**Rivals disclosed.**

- **One fixed rate for every corpus.** The best compromise, .5, was tried for callers with no selection learners. It did not pass on
  one of the four corpora, for answers a week or more after the last one, so no rate is assumed. Hold some learners out to choose one.
- **ACT-R's law as published** (rate 1, the gap term alone): worse overall than the lazy read on one corpus.
- **The level on** (`nest="on"`): better over all answers on every corpus read, so it can suit a caller for whom first answers on a
  component matter little. Check them on the caller's own learners first.
- **A rate for each part of the curriculum.** Not built here.

**Known limits.**

- **On data where nothing is forgotten the read costs a little.** `FADE_RATES` holds no step back to pooled items alone, so a rate is
  still chosen: in simulated worlds whose evidence never fades, the read forecast slightly worse than the lazy one every time. A
  chosen rate is therefore not evidence of how fast learners forget. All four corpora read gained from fading.
- **The starting point.** On the development branch the read was first merged with `first_encounter` 0, which had not been read. A
  pre-registered paired reading on the same four corpora then compared the two. With 0 forecasts were better over all answers on three
  corpora and level on the fourth, and worse on a learner's first answer on a component on all four. On three of them that loss
  was not shown to stay inside the stated margin, so the setting that had passed ships. On simulated learners whose knowledge is known, 0 gave better mastery claims when they practised two or six
  components, and 3 when they practised one. There 3 is the cautious setting: it makes fewer wrong claims, and withholds
  more claims that would have been right. Neither setting won: over all answers 3 was not shown as good as 0 either, and it ships because it was the fallback fixed in advance.
- **Claims against 1.2.0's.** On simulated learners who practise several components and forget very little, this default withholds many
  more right claims than 1.2.0's, whose claims do not fade at all; with one component it makes far fewer wrong ones. On the logs of two
  real courses, development learners already used, it made more claims than 1.2.0's on one and fewer on the other, and promised a
  little less too much on both. Every version read there promises more than learners show on their return, and more after a long
  break: a claim's evidence fades with time, which makes E3 less sure and hardly lowers its estimate, and a claim does not read the
  gap term. Simulated learners who forget faster have not been read. Pass
  `first_encounter=0` where withheld claims matter more than first answers, and not with one component a learner.
- Claims at the chosen rate were read on simulated learners only, and with `first_encounter` 0, where they lost less than claims fading at ACT-R's own rate.
- **The prior's fit is stopped, not settled.** `e3_core.fit_dense` takes 40 steps whatever happens. Each component's own variance is pulled toward the median of
  them all, a centre that falls with them, so where answers say little it can go on falling, and the fit gets no better for it. No rule
  chose 40. It stays for the next release because every result was scored with it, and a better fit is being worked on.
- The rate is chosen by one-step forecasts, which read the earlier answers of a set that shares a timestamp.
- D0080's own evidence has a limit that was found after it. On one of its two corpora the level's gain over a single learner level
  sits on answers logged together, and at `NEST_DEFAULT`'s variances its gain over the format offset was not shown there.
- The cold-unit combiner's defaults (D0084) were read over a base forecast with the level on. They have not been read over this one.

**Tests**, in CI:

- `checks/test_e3_fading.py`. OFF: with no selection learners, model, filter and claims are the code before, byte for byte. ON: with
  them, the calibration is the earlier code's with the same settings given by hand, and the rate is the best on those learners. LAW:
  a rate is the forgetting law with its retention raised to it, exactly, in the filter and in a claim. CORNERS, MONOTONE, TIES, RESOLVE. PRIOR: `first_encounter` as
  above, and its warning. SAID:
  with no selection learners `calibrate` says so.
- `checks/test_e3_nest_default.py`. DEFAULT: `calibrate()` is `calibrate(nest=None)` and the code before D0080, byte for byte. ON-D0080:
  `nest="on"` is D0080's default, byte for byte. The rest as in D0080, on `nest="on"`.
