# D0090 E3's nested learner level is off by default

Recorded 23 Dec 2026. Replaces the default set in [D0080](D0080-e3-nest-default.md); its claim rule stands for a model that
has the level. Made by an agent, under the programme's rule for an agent's own pull request. A minor change under VERSIONING.md:
a default of the state estimator changes, not the simulated learners. D0080 and this record ship in the same release, after
1.2.0, so no released version has the level on by default. No band, target, plant, reference or fast-tier check changes, so no
band review is needed.

**Decision.** `estimator.calibrate` no longer turns the nested learner level (NEST) on by default:

- `nest` "default" resolves to `estimator.E3_NEST`, which is None: no learner level. `calibrate()` is `calibrate(nest=None)`
  and D0078's calibration, bit for bit. Item pooling stays the default (`E3_ITEM_POOL`).
- **`nest="on"` is D0080's default, byte for byte** (`estimator.E3_WITH_NEST` is the whole calibration): variances chosen by
  `select_nest` on `nest_select`, else `NEST_DEFAULT`. `nest={"su2", "sd2"}` still sets them by hand.
- `nest_select` with the level off is not used, and `m.meta["calibrate_defaults"]` says so.
- **Claims.** With no level there is nothing for the shared-level claim rule to add, so by default a claim reads the
  component's posterior alone, as before D0080. D0081's read, which fades the evidence to the claim time, is unchanged.

**Evidence.** The research programme's pre-registered development readings on four more public corpora, all already spent
(development, not validation). The adoption rule was the programme's: shown better overall on each corpus, and no worse than a
stated margin in each pre-declared stratum: a learner's first answer on a component, later answers by the time since the last one,
and items the fit had not seen. Each set of answers sharing a timestamp was forecast from its start. A planted detection floor on
fresh simulated seeds passed first, and held a world where the level has no part in first answers, which the reading caught.

- **The level was better overall on all four corpora, and worse on a learner's first answer on a component on two of them.** On the
  other two it passed the whole rule. A level learned on components a learner has practised is carried to components they have not
  met, where it need not hold.
- Without a read that fades evidence, it was also not shown safe after longer breaks on the same two corpora.
- Fixing the variances at `NEST_DEFAULT` gave the same readings as choosing them.
- Shrinking the level on first answers, or leaving it out there, repaired them on some corpora and did not pass on all.

The rule fixed in advance was that the level is on only if it passes on every corpus read. **It is off because it failed on two
of four, not because it adds nothing.** The readings and their numbers are reported with the research release that carries them.

**What it costs.** Over all answers, pooled items alone forecast worse than pooled items with the level on each of the four
corpora. The default gives up that gain to avoid the loss on first answers.

**Rivals disclosed.**

- **The level on** (`nest="on"`): better over all answers on every corpus read, so it can suit a caller for whom first answers
  on a component matter little. Check them on the caller's own learners first.
- **The level shrunk on first answers.** Not built here.
- **A read that fades evidence before each forecast**, with a term for the time since the last answer (`decay_read`,
  `gap_term`): better overall on all four corpora when its rate suits the corpus, and not shown safe on one of them for answers
  within a day. No loss was shown there; the interval was too wide. It stays an option while that is read again.

**Known limits.**

- D0080's own evidence has a limit that was found after it. On one of its two corpora the level's gain over a single learner
  level sits on answers logged together, and at `NEST_DEFAULT`'s variances its gain over the format offset was not shown there.
- Two of the four corpora had been read before the rule for this default was written. They could stop the level and could not
  earn it a pass.
- The cold-unit combiner's defaults (D0084) were read over a base forecast with the level on. They have not been read over the
  base without it.

**Tests.** `checks/test_e3_nest_default.py`, in CI:

- DEFAULT: `calibrate()` is `calibrate(nest=None)` and the code before D0080, byte for byte; with `nest_select` it adds one note.
- ON: `nest="on"` is `NEST_DEFAULT`, or `select_nest`'s choice, set on an unchanged calibration.
- ON-D0080: `nest="on"` is the default before this record, byte for byte, model and filter.
- RESOLVE: "default" is off beside every option with no note; "on" resolves as D0080's default did; unknown words raise.
- IDENTITY, OFF, CORNER-ONE, CORNER-FO, SHRINK, CLAIM-MONO, GRID: as in D0080, on `nest="on"`.
