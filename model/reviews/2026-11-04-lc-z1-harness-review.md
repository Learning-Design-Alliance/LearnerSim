# Independent review: harness corrections LC (LC_rho → LC_rho_cr) and Z1 (Z1_*_test → Z1_*_test_unit)

Reviewer: an agent with no part in the triage, the stub or the run. Read-only except this file; no simulation run.
Where a figure is my own arithmetic it says (derived).

Read: [PREREGISTRATION.md](../PREREGISTRATION.md) "Harness corrections from the triage (stub …)" and "… : result";
[`out/FAILING-TRIAGE-2026-11-03.md`](../out/FAILING-TRIAGE-2026-11-03.md) (LC, Z1 rows); `out/TRIAGE-HARNESS-FIXES-RESULT.txt`;
`out/patterns-v7k-ee-base-s2h-seed{0..4}.json`; `patterns.py` `lc_levels`, `z1_ai_arms`, bands (l. 41, 58), pass rules
"Z1" (l. 2182) and "LC" (l. 2217); `world.py` `item_level` (l. 906–908), `test_score` (l. 2221), the notice term
(l. 1370) and the level docstring (l. 226); `a literature note` §4.2
and row K3-c; `K36-learning-from-given-answers.md` §3.2; `J3-task-difficulty-zpd.md` §5.6; git history of the commits.

## Provenance (question 2, both corrections)

- Order, from the commits: triage of all 29 failing patterns an earlier commit (05:04:59 UTC, 3 Nov) → stub and report-only
  keys an earlier commit (05:06) → base-s2h outputs (05:14) → result an earlier commit (05:22). The stub said "same band" for each new
  key before any run. The diff adds keys only; no band, pass rule or mechanism changed. `score.passes` still reads
  `LC_rho` and `Z1_*_test`, so nothing is decided by the new keys yet.
- Neither correction came from a candidate. Both came from the harness-versus-source audit of the base model, which
  covered every failing pattern. No registered verdict changes retroactively, provided the stub's rule holds: a pattern
  newly carried counts from the next registration on.
- One caveat to disclose: both outcomes could be foreseen when the fix was chosen. The triage row for LC already
  printed level 1 against level 2 means (.07 logits apart, so ρ near 0 was likely). The Z1 row's "diluted about 7×"
  predicted a move into band. The mismatches are real and come from reading the sources, so this is not
  disqualifying. But the review record should say the fix was chosen knowing roughly what it would give.
- Bookkeeping: both PREREGISTRATION headers say "4 Nov 2026", but the commits are dated 3 Nov 05:06 and 05:22 UTC.

## LC: Kibble & Johnson 2011, Bloom level against difficulty

**1. Instrument match.** The old key was not a level statistic. `item_level = 0 where item_mc` (world.py:908), so
ρ .650 measured how much easier MC is than CR, which LA requires. Kibble & Johnson's 300 items were all MCQ, with
levels assigned by faculty. Holding format fixed is the right correction. In this model it can only be done within CR,
because every MC item is level 0. The new key is clearly better. What still differs:
- **Ties.** `rank` breaks ties with a fixed random jitter, so it does not use midranks. With a binary level that
  shrinks ρ by √(3p(1−p)). At p = APPLY_SHARE = .3 that is a factor of .794. I checked it on synthetic data: .787 against
  scipy's midrank Spearman (derived). The source's ρ is an ordinary Spearman. Corrected, the pooled value is about
  .114 / .79 ≈ .145, with seeds about .08 to .22. Seed 0 (.173 → ≈ .218) would fall out of band (derived). So the
  registered 5/5 is partly an artefact of tie handling. The old key had the same defect, but it hardly mattered at .65.
- **Two levels, not three.** Recall (CR, distance 0) and applied (CR, distance U(.1, .5)) are a fair analogue of
  Kibble's knowledge and application levels within one format. Comprehension has no counterpart. In maths a
  distance-0 CR item is a taught-type problem, so "recall" here is closer to routine application than to recalling a
  physiology fact. That is acceptable but should be stated.
- **True level against a label.** The model's level is the property that generates difficulty (TR_COST times excess
  distance, through the notice term). Kibble's levels are faculty labels with their own error. That makes the model's
  test stricter, which is the safe direction.
- **Difficulty from practice logs.** Difficulty is read from first attempts in the practice log (n ≥ 30), not from the
  p-values of a common exam. Learners choose or are assigned items, so exposure is not random. Both keys share this.
  It is minor.
- **Sample.** The source sampled medical physiology students; the model is school maths. This was unchanged by the
  correction.

**3. Band.** |ρ| ≤ .20 is K3-c's literature target, written in the K3 strand before either statistic existed. It was
not tuned to the old or the new value, and it applies equally to the new statistic. One point to record without
changing the band: the source's interval is roughly −.09 ± .11, so −.20 to +.02 (derived from ρ and n = 300; the
source was read as an abstract only). The model's ρ is positive on every seed (.063–.173, ≈ .145 with midranks). That
is outside the source's interval on the opposite side, and it is positive because applied items are harder by
construction. The band, read as "level barely predicts difficulty", admits this. A signed band would need a blind
target review and must not be set now, after the value has been seen.

**4. Verdict: APPROVE WITH CHANGES.**
- (a) Compute `LC_rho_cr` as a midrank Spearman (`scipy.stats.spearmanr` or average ranks). This is a correction to
  the key's statistic, prospective like the swap. If the pooled midrank value over base-s2's seeds 0–4 stays in band
  (expected ≈ .145, derived), the swap decides from the next registration.
- (b) Disclose with the swap: the model passes with the opposite sign to the source, outside its interval; levels are
  two of three; and the outcome was foreseeable from the triage.

## Z1: Bastani et al. 2025, answer AI against hint AI

**1. Instrument match.** The source (K36 §3.2; J3 §5.6, full text) gave an unassisted exam in each 90-minute session,
on that session's material, and "each exam problem matched a practice problem". The old test drew 40 items from
components 0–6 (`upto` = 309 // 45 = 6), while the unit, run at day 300, practised component 6 only. So the old test
diluted the unit's effect about 7×. Its +.002 is consistent with the expected −.089/7 ≈ −.013 plus seed noise
(derived). The new form 3002 draws its 40 items from `sorted(practised)`, which is {comp 6} for days 300–309. It uses
the same format (CR), distance 0, a fixed form for all arms, and no item memory. That is the right component set, and
40 items is a reliability choice, not a bias. What still differs:
- **Timing.** The source tested in each of four sessions, straight after that session's practice. The harness tests
  once, after 10 days. This is closer to the source than before, and not the same.
- **Scale.** The bands are absolute differences on a 0–1 scale whose control mean was .321. The model's unit-test
  control mean is not reported, and with a form the component's difficulty offset is a single draw. Report the
  control mean, and the relative effect (source: −.054 / .321 ≈ −17%, derived), beside the difference.
- **Randomisation.** The source randomised classrooms; the harness randomises learners. That affects uncertainty, not
  the mean.
- **Component set.** If a unit ever straddles a component boundary, `practised` holds two components that are sampled
  equally although practice was split unevenly. That does not happen at day 300.

**3. Band.** The bands are the source's own 95% intervals, rounded: −.054 ± 1.96 × .022 is −.097 to −.011, and
−.004 ± 1.96 × .013 is −.029 to +.021 (derived). They were set at registration from Table 1, so they do not depend on
which statistic is used, and they fit the new key as well as the old. The new answer-arm pooled value, −.089, is in
band, but three seeds overshoot (−.103 to −.119). Its seed SD is about .033 (derived), larger than the source's SE, so
single-seed verdicts are close to coin flips. Judging pooled, as the stub's rule does, is the right choice.

**4. Verdict: APPROVE THE SWAP.** Both `Z1_answer_test_unit` and `Z1_hint_test_unit` replace their old keys in the Z1
pass rule together, from the next registration. Report the unit-test control mean with them. The swap does not change
Z1's verdict: Z1 still fails on every seed on its practice ordering. Hint practice minus control is about .05, below
answer practice minus control at about .22; the source had .361 against .137. As the result section says, that is a
mechanism question, not a harness one.

## Correction, 4 Nov 2026 (sign error in disclosure (b) above; the text above is left as written)
Disclosure (b) says the model passes "with the opposite sign to the source". It does not. Kibble & Johnson's rho
= -.09 correlates cognitive level with *score*. The harness (`patterns.lc_levels`, line 983) correlates level with
*difficulty*, `-log((c + .5)/(n - c + .5))`, where higher means harder. In the harness's direction the source reads
+.09, the same sign as a model value near +.145. Found by the mapping fill (reviews/mapping-fill/B.yaml, flag 1) and
checked against the code. The off-age blind review (batch 1) had the direction right. Lesson (CLAUDE.md, "check
the direction"): a sign compared across two statistics needs both directions written next to each other.
