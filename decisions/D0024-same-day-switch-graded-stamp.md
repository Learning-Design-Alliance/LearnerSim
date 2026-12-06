# D0024 The same-day switch reads the last graded review (R401_SD 3), and the fast tier guards the two plumbing checks

Recorded 24 Nov 2026. A switch setting and a stronger check: the release base does not change (R401_SD stays 0 there).
Proposed, for the maintainer: R401_SD 3 in place of setting 1 wherever setting 1 was to be adopted.

**What went wrong.** With D0021's setting 1, the model's built-in testing-effect check reversed: on the release base at
N 1500 (spent seeds 0-3) `P9_testing` read -.294 (SD .057), outside its band [.2, .9], with "PLUMBING FAILED" on every
seed, against +.795 (SD .033) with the switch off. D0021's checks did not include P9, and the fast tier did not guard
it: `targets.bands()` leaves out the two plumbing checks, so they were not among the 41 fast targets.

**Cause** (`model/diag/row401sd3_testing.py`, the instrumented harness P9X; `model/diag/out/row401sd3/report.md`).
`patterns.p9_testing` gives every fact one study, then three same-day rounds: a graded retrieval for the tested half, a
study for the restudied half. Every call to `fact_update_stability`, a study included, writes the review stamp
(`rev_day`, and `wd_rev` on the clock), and setting 1's same-day test (`_r401_same_day`) reads that stamp. So the study
made the tested facts' first retrieval a "same-day review". The first study puts S at 6.75 days, above the 2.12 days
where FSRS-6's Good factor 1.0507 S^-.0658 reaches 1, so each tested success kept S as it was (in place of about x1.9),
while a tested failure still halved it (no feedback in P9). On the release base a restudy adds nothing
(`FACT_G_STUDY_FRAC` 0), so the restudied arm stayed at 6.75. Mean S of the tested arm after its three rounds (seed 0):
45.3 off, 5.59 at setting 1, below the restudied 6.75. The other candidates were checked and are not the cause: a study
never takes the rule (0 rule cells on every study call), a restudy changes no S under any setting, and the rule is not
compounding: 280 cells of the last round (about 2% of its rule cells, facts halved twice to S 1.69) do get a factor above
1, at most about x1.05. The pre-registered cause verdict read "CAUSE NOT ESTABLISHED ((iv) no factor > 1 on P9)",
because the registration expected no such cell; the other four conditions held (setting 3 minus setting 1 on P9X's d
+.604, SE .018).

**What FSRS-6 says** (the primary source, as D0021 read it; MD5s match those records). py-fsrs 6.3.3
`fsrs/scheduler.py`: every update is `review_card(card, rating, ...)` with a grade (Again, Hard, Good, Easy), the only
place that writes `card.last_review` (l. 508); "same day" is `(review_datetime - card.last_review).days < 1`
(l. 269-271, used at l. 284, 370, 420); a card's first graded review sets the initial stability from its grade, not the
same-day rule (l. 278-282); `_short_term_stability` clamps the increase at 1 for Hard, Good and Easy (l. 697-714). The
awesome-fsrs wiki, "The Algorithm", section FSRS-6: S'(S, G) = S e^(w17 (G - 3 + w18)) S^-w19, "we should ensure that
SInc >= 1 when G >= 2", and G is a grade 1-4. FSRS has no ungraded study or re-exposure event at all, so a study can
neither take the rule nor write the stamp the rule reads. FSRS says nothing about a tested-against-restudied contrast,
so it cannot supply the testing effect's size.

**Decision.**

- `model/world.py`: `R401_SD` gains setting 3, setting 1's rule with "last reviewed" read from `World.r401_grev`, the
  calendar day of the item's last graded review (an attempt, success or failure), written by `update_stability` and
  `fact_update_stability` on their non-study branch only, after the rule has read it; created only at setting 3, reset
  in `new_cycle`. Settings 0, 1 and 2 are unchanged (0 bit for bit). It needs no clock. No draw added.
- `checks/fast-targets.yaml` gains `P9_testing` and `P6_support`, the model's two built-in plumbing checks
  (`patterns.BUILT_IN`, P9 and P6), with bands from `targets.current()`. Their seed SDs were measured the D0023 way
  (`python3 checks/fast_tier.py --measure-sd`: N 500, the release base, the 16 SD seeds): P9_testing mean .753, SD
  .046; P6_support mean .430, SD .018. The 41 existing entries came out identical. Nothing removed or widened.

**Checks** (pre-registered in `model/diag/row401sd3_testing.py`, committed alone before the build; Amendment 1 fixed
only the report step's key lookup).

- Null: PASS, 8 of 8. The fast tier on the build is identical on all 376 statistics; patterns.py at N 1500 on the
  release base (seeds 0, 1) and on world defaults (seed 0) equal the commit before the build by digest, as do the
  known-answer battery, KA-C08 and P9X (seed 0); R401_SD 0 written out equals the release base.
- Floor: PASS. An exact check on both item-memory paths (N 400, seeds 0-3) found each rule cell equal to S x FSRS-6's
  factor (largest relative error 0), every other cell, stamp and the generator equal to the switch-off result, and
  the rule at exactly the expected calls: setting 1 at every same-day graded review, including the first after a same-day study; setting 3 only after a
  same-day graded review. The instrumented P9 equals the plain P9 exactly. A planted +.30 logit on the tested arm's
  final recall raises P9X's d by +.331 (SE .005) at setting 3 and +.326 (SE .009) off. Setting 4 is refused.
- Full size, release base, N 1500, seeds 0-3 (off | setting 1 | setting 3):
  - `P9_testing` +.795 (SD .033) | -.294 (SD .057), 0 of 4 in band | **+.356 (SD .074), 4 of 4 in band, PLUMBING OK on
    every seed** (per seed +.374, +.453, +.303, +.292).
  - KA-C08 (Cepeda et al. 2008 on the fact engine, gap 11 / gap 0 at RI 35; band [1.2, 2.5], source 1.59): 1.057
    (below the band) | 1.674 | **1.541 (inside)**.
  - The known-answer battery: no verdict changes under either setting (B1 g .554 -> .537).
  - Every fast target, `P6_support` included: setting 3 equals setting 1 on every statistic of the run except
    `P9_testing` and `P9_recall_tested` (all four seeds), so the correction reaches only same-day graded reviews that
    follow a same-day study. Every 4-seed mean is inside its band under setting [sealed] `AT5_d`, a near miss in the fast
    world (-.022 against -.02), reads .016 at full size (per seed .031, -.082, .093, .020), inside [-.02, .15]: the
    full-size confirmation D0023 requires.
- The fast tier on the release base passes (RULE, BASE, IDENTITY, PLANTS; TARGETS 43 of 43). `--with R401_SD=1` now
  fails: `P9_testing` -.300, 10.8 seed SDs outside its band. `--with R401_SD=3` passes (P9_testing .376; one near miss,
  `AT5_d`, confirmed in band at full size above).

**Not settled here.** The size of the testing effect that remains (+.36) rests on the engine's growth for the day's first
graded review, which no source sets; FSRS's same-day failure rule (x .355 S^-.0658) is still not built, as in D0021.
Adopting setting 3 into the release base is the maintainer's decision.

Setting 3 was adopted into the release base by D0025 (24 Nov 2026).
