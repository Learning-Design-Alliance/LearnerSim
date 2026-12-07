# D0021 A switch for item memory's same-day rule, in FSRS-6's form

Recorded 24 Nov 2026. A switch only: the release base does not change.

**Decision.** `model/world.py` gains `R401_SD`, default 0 (off: the code before, bit for bit), with FSRS-6's default
parameters `R401_SD_W17` .5425, `R401_SD_W18` .0912 and `R401_SD_W19` .0658. Until now every successful review grew an
item's stability by the inter-day rule, including a repeat minutes after the last one, so fifteen same-day rounds of
drill bought far more stability than a spaced schedule's few sessions. With the switch on, in both item-memory updates
(`update_stability` and `fact_update_stability`):

- 1: a success on an item last reviewed the same learning day (on the clock, the stamp's calendar day is today's)
  sets S' = S max(1, e^(w17 w18) S^-w19) = S max(1, 1.0507 S^-.0658), FSRS-6's rule for a Good same-day review, in
  place of the engine's growth: at most about x1.05, and no growth once S is above about 2.1 days;
- 2: the same, with "same day" read as under 24 hours on the clock (it needs `WD_CLOCK`; refused without it).

Failures, studies and the first review of a day keep the engine's rules. No random draw is added.

**Sources.** The FSRS-6 algorithm description (the awesome-fsrs wiki, "The Algorithm", section FSRS-6: the formula,
the defaults and "we should ensure that SInc >= 1 when G >= 2") and its reference implementations (py-fsrs 6.3.3,
`fsrs/scheduler.py`: `DEFAULT_PARAMETERS` and `_short_term_stability`, and the same-day test
`(review - last_review).days < 1`; srs-benchmark's `models/fsrs_v6.py`, whose default interval is elapsed days, so the
defaults were fitted with "same day" meaning the same learning day). Setting 1 follows the fit, setting 2 the
implementation. The parameters come from adult flashcard users and were fitted with FSRS-6's own forgetting curve
(decay .1542), where this model uses FSRS-4.5's (.5); there is no school-age source. Registered as sourced, partial
match, off-population.

**Checks.** The fast tier is unchanged with the switch off (identity on all 376 statistics). With it on, in the fast
world (500 learners, seed 0), 330 of 375 statistics change and every fast target but one stays in its band at setting
1 (`AT5_d` [sealed] -> [sealed], band [[sealed], [sealed]]; one seed, a small world); all stay in band at setting 2. In the
programme's own repository the switch was checked against the commit before it (the 33 targets, the known-answer
battery and a replica of Cepeda et al. 2008's spacing design, bit for bit), and an exact check confirmed that each
same-day success gets FSRS-6's factor and every other review the engine's result. Read there on the release base over
31 seeds: the spacing replica's recall ratio (gap 11 days over gap 0, at a 35-day test) rose from 1.06 (below the
source's band, 1.2-2.5) to 1.67 (inside; the source reports 1.59); no known-answer contrast changed its verdict; of the
33 targets two moved by more than two standard errors, both staying in band.
