# D0084 The cold-unit combiner reads form within a day by default, and the COVAR-neighbourhood term is off again

Recorded 22 Dec 2026. Made by an agent, under the programme's rule for an agent's own pull request and the
maintainer's standing rule that a candidate which passes the adoption rule is adopted without a further decision. A
minor change under VERSIONING.md: two defaults of the state estimator's cold-unit combiner change, not the simulated
learners. It replaces D0083's default, and ships with D0080 and D0081 in the release after 1.2.0, not before; 1.2.0 is
unchanged. No band, target, plant, reference or fast-tier check changes, so no band review is needed.

**Decision.** `covar_design(feat, base_logit)` now returns [1, g, lq, lp, ls, forecast logit, FORM20, FORMU].

- **`estimator.FORM_TERM` is `True`: form within a day.** How the learner has just been doing, on a day they have
  already answered on. FORM20 is the mean residual of their last 20 answers (`FORM_WINDOW`), shrunk by
  `COVAR_KAPPA`; FORMU is their deviation on the unit answered just before. Both are 0 on a day's first answer.
- **`estimator.COVAR_TERM` is `False`:** the neighbourhood score and its indicator are left out unless `covar=True`.

- **What it changes.** Only the design a caller of `covar_design` gets when `covar` and `form` are not passed. No other
  function in this repository calls it, so `calibrate`, `run_filter`, every claim and every stored result are unchanged.
- **What it applies to.** A learner's first answer on a never-met unit, after at least `COVAR_MIN_PRIOR` earlier answers.

**The earlier defaults stay reachable byte for byte:** `covar_design(..., **COMBINER_D0083)` is D0083's design, and
`covar_design(..., covar=False, form=False)` the one before D0083.

**Evidence.** The research programme's pre-registered development readings on two public corpora, both already spent
(development, not validation), over E3's present default (NEST on, K16 off). The adoption rule was the programme's: shown
better overall on each corpus, and no worse than a stated margin in each pre-declared stratum: another unit of the module
already met, none met, and a day's first answer. A planted detection floor on fresh simulated seeds was run first.

- **Form within a day passed on both corpora.** An earlier reading had refused the same two columns carried over a night: they
  helped within a day and made a day's first answer worse. Read at an earlier point of the same learner's history the
  columns add almost nothing, so being recent is what helps.
- **The COVAR term beside it passed on one corpus and did not pass on the other.** When this decision was made the second corpus
  could not be read: in simulated worlds where form changes through the day and no ability structure exists, the term passed too
  often. A later pre-registered reading closed that route, by asking the term to add over a fuller model of the day's form as well,
  and its floor held. The term passed again on the first corpus and was not shown to add on the second. The rule fixed in advance
  is that a term must pass on both. **The term is off because it was read on both and passed on one.** Not shown to add is not
  shown to add nothing: a small gain on the second corpus remains possible. (Reason reworded 23 Dec 2026; the setting is unchanged.)

- **Form within a day also passed when each set of answers is forecast from its start** (added 23 Dec 2026; the setting is
  unchanged). In one of the two corpora about half the answers share a timestamp with the one before, and most of the term's first
  reading there came from them. Answers logged together may not have been known one by one, so that reading could have been too
  generous. A new pre-registered reading, on the same learners, cut everything a forecast reads (the estimator's state, the base
  and the form columns) at the start of the target's set. Its floor held a simulated world whose answers share a draw within a set
  and have no form: the first way of reading passes that world, the new one does not. The term passed on both corpora, in every
  stratum, for answers logged alone and for answers in a set. **Its gain on the corpus with sets is smaller read this way, and that
  is the size to rely on.** The other corpus has almost no shared timestamps, and its result did not change.

The readings and their numbers are reported with the research release that carries them.

**Rivals disclosed.**

- **The COVAR term on beside form** (`covar=True`): better on one of the two corpora, also once form through the day is modelled
  more closely. A caller with data like that corpus's can switch it on.
- **Form that fades with the time since the last answer:** passed on one corpus; on the other it was not shown to be no worse on
  a day's first answer. It may still be the better form within a day.
- **Form carried over a night:** refused, above.
- **Neither term:** the default before D0083.

**Known limits.**

- The claim is predictive. Drift in how a learner is doing, and practising related units one after the other, both give a gain.
- A day is a calendar day in the caller's `D`. A sitting that runs past midnight is cut there.
- **Answers that arrive together need care.** `covar_features` reads every row above the target. If a learner's answers arrive in
  sets, forecast each answer from the rows before its set, and fit the coefficients on forecasts made that way. Otherwise the
  gain looks larger than it is.
- A shared timestamp shows that answers were logged together. It does not show whether that is when they were opened or handed in.
- The combiner's coefficients are fitted on the caller's own training targets; none are shipped.

**Tests.** `checks/test_covar_term.py`, in CI: DEFAULT (the new default, and D0083's through `COMBINER_D0083`), OFF, ZERO, NOREAD
(now over the form columns too), MAPONLY, BRUTE, ON, FORM (new: the columns against a direct loop, and exactly 0 on a day's first
answer) and GUARDS. The columns also equal the research code's on both corpora's exposure with simulated answers, to 2e-6.
