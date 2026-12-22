# D0082 The same-day failure rule's third form: a failure with the answer shown is floored at one without it

Recorded 22 Dec 2026. Made and merged into `dev` by an agent under the programme's rule for an agent's own pull
request, on a test registered before it ran (`model/diag/row401sdf3_shown.py`, committed alone in PR #574 before the
build and before any run). It replaces D0029's form of the rule (R401_SDF 2). It ships with the next release; `main` keeps R401_SDF 2
until then.

**What changes.** `R401_SDF` in `model/world.py` and `model/release_base.py` moves from 2 to 3. Under form 2 a graded
failure on a fact already graded that day takes FSRS-6's same-day Again rule, max(.001, S e^(w17 (w18 - 2)) S^-w19),
when the answer is shown, and the engine's halving rule, S x FAIL_FRAC, when it is not. FSRS's factor is below
FAIL_FRAC once S is above about .005 days, so with two or more graded rounds a day showing the answer left less
stability, and 30-day recall with the answer fell below recall without it: the evaluator hole
`feedback-same-day-reversal`, against the order Pashler, Cepeda, Wixted & Rohrer (2005, Fig. 2) report (a correct answer
after an error beats no feedback at one week). Form 3 takes FSRS's rule floored at the failure without the answer,
S' = max(.001, S e^(w17 (w18 - 2)) S^-w19, S x FAIL_FRAC), so a failure with the answer shown never keeps less
stability than one without it. Failures without the answer and every component-engine path are unchanged.

**The test.** Row 401's pass rule (as in `diag/row401sdf_failure.py`: NULL, FLOOR, P9_testing and its plumbing on six
spent seeds, the KA-C08 source band, the known-answer battery's signs, every banded target), with two additions:
Pashler et al. 2005 Fig. 2's order as a known-answer contrast (a replica of the study's design: two study
presentations, two tests in one session with feedback between subjects, a final test a week later) and the hole's own
route (massed and spaced graded rounds, recall 30 days after the last). Forms 1 and 3 were read beside the release
form, with a non-inferiority margin per stratum (each banded target's distance to its band edge) and the rival scoring
of row 401. Form 3 passed every check; form 1 failed P9_testing and its plumbing on one seed, moved two targets out of
their bands and failed non-inferiority on eight. Form 2 holds Pashler's order in the replica but leaves the hole open,
so form 3 is adopted under the registered rule (it passes and the release form fails a registered check). The report is
`model/diag/out/sameday-failure-shown/report.md`.

**What moved.** Nothing on the full world: on all six seeds at 1,500 learners every statistic of form 3 equals the
release form's exactly, so no target, band or verdict moves. The fast tier's reference (seed 0, n 500) is byte for byte
unchanged; only the release base's digest changes (c6e49e9e1f3fa037 to 155fbc8a8add00ba), and the seed SDs were
remeasured on the new digest (`checks/fast-targets-sd.json`; all 16 seeds equal the earlier values). What moves is the fact paradigms that show the answer
after a same-day failure: the C08S spacing replica's ratio falls slightly and stays inside its source band, Pashler's
replica's order grows, and the hole's route reverses sign (shown at least none). The rival scoring on the moved targets
cannot separate form 3 from form 2 (form 3 moves none of them); form 1 scores best there and fails the pass rule.

**Rivals disclosed.** Form 1 (FSRS's rule on every same-day failure) also closes the hole and is rejected by the pass
rule. Form 0 (off) holds the order most strongly and was not a candidate: it removes FSRS's same-day rule that D0021,
D0024 and D0029 adopted. The size of Pashler's order in the replica stays far below the source's (+494% at one week);
that is a size gap of the fact engine, not a sign error, and is not addressed here.

**Tests.** `checks/test_feedback_type.py`: I6b and I8 now assert the order in the release base, keep form 2's reversal as
a leg recording the closed hole, and I9 checks form 3's update exactly. The hole is removed from
`model/evaluator/levers.yaml`. Band review: `model/reviews/2026-12-22-band-review-r401sdf-3.md`.
