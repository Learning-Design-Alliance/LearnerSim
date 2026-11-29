# State-estimator item: a reframe for flight 2 (7 Nov 2026)

Fresh-eyes reframe of `state-estimator`, which has moved backward three times (REVIEWED -> TRIAGED on 4 Nov; TRIAGED ->
PARKED twice on 4-5 Nov; PARKED -> TRIAGED at level harness on 6 Nov, Part K). Reading and arithmetic only. No run, no
seed, no corpus row. Nothing under the programme's private research folder was opened.

**Priors** were committed before `traces/estimator_recovery.md` or `out/reflight-RESULT.json` was read:
`out/ledger/prior-estimator-reframe-1107.json`. It was swept into in an earlier commit (14:43 UTC) by a parallel agent's
commit, which was pushed before either file was opened. Already known when the priors were written: the item moves in
`items.ndjson`, including line 171 (Part K: flight 1's statistics cannot see the flag); the
`state-estimation` record in mechanisms.yaml; the flag entry in flight.yaml; and the brief's summary of the re-flight.

**Verdict: WRONG QUESTION.** The right question is: *is E3's predictive spread for a learner's later answers on a
component, after gaps of days to weeks, calibrated on real learners well enough that flight 2's retention statistic
does not depend on it?*

## 1. What the item has been testing, and what flight 2 consumes

**The test.** Part A's acceptance asks E3 to cover `s*` in the simulator's worlds W1 and W2. `s*` is a latent: the
success logit on a hypothetical reference item (constructed response, no item memory, no idiosyncratic term, typical
effort; A.1). The mastery criterion is 8 of 10 fresh constructed-response items 30 days later (A.5). Neither quantity
exists in real data. The item's gate is therefore a simulator-only latent-recovery test.

**What flight 2 consumes.** `flight.yaml` says that for `retention-weeks` state-estimation is required because "the
prediction conditions on each learner's observed history". Flight 2 reads E3's **predictive probabilities** for
observed answers after gaps. That covers the retention contrast T, which passes from flight 1 to flight 2, and
the false-mastery check as flight 1 defined it: observed error on claimed rows minus the model's own mean 1 - P. It
does not read `s*`, the 80% interval for `s*`, or the 30-day criterion.

**How the posterior width reaches flight 2.** E3's predictive P = c + (d - c) sigmoid(a (m + x - b) / kappa), where
kappa = sqrt(1 + pi a^2 v / 8) (Part K). The posterior variance v reaches P only through kappa. That is why Part K found
`FLIGHT 1 STATISTICS CANNOT SEE THE FLAG`. The same algebra gives the other half, which the trace did not draw: **the
flag can move a predictive statistic only by about as much as those statistics could see.** A posterior 1.4 times too
narrow changes what the predictive claims say very little. K.2's 23% of mastery claims that would not survive are
`P(s^ > c)` claims, and flight 2 does not use them as a verdict statistic.

**Where width does matter for flight 2.** The evidence decay (1 + 0.1 days)^-0.5 widens v as the gap grows. So a v
that is too narrow by a fixed ratio moves P more at gap rows than at same-session rows. That difference has the same
sign as forgetting that E3 under-predicts. Arithmetic below (prior variance 1, evidence precision 4.88, so v = .17 at
16 answers; truth's v = 1.96 v, the judged r = 1.40; no asymptotes):

| gap | v (E3) | dP, a = 1, logit 1.5 | dP, a = 2, logit 1.0 |
| --- | ---: | ---: | ---: |
| same session | .17 | -.0065 | -.0204 |
| 14 days | .24 | -.0089 | -.0261 |
| 28 days | .29 | -.0104 | -.0294 |
| gap minus same, 14-28 days | | **-.002 to -.004** | **-.006 to -.009** |

At E3's own discriminations (around a = 1), the flag could shift a gap-minus-same contrast by about -.002 to -.004 in
P units. That is about the size of the amended floor's family tolerance (±.0025) and an order of magnitude
inside the ±.03 retention band. At a = 2 it is up to a third of the band. So **the flag is not proven irrelevant to
flight 2.** It is a possible confound of the forgetting reading at gaps, and it is small at E3's settings. That is a
real-data question, and the simulator's worlds cannot answer it.

## 2. Is the W1/W2 under-coverage a property of those worlds?

Partly, and on present evidence it leans towards the worlds. It is not settled.

**For the worlds.**
- Each of the three backward moves was caused by something in a world or a harness, not by the estimator:
  - the PSTATE shared draw (Part F: dispersion 22 times independent; fixing it took world B from .25 to .75);
  - the practice term applied to W1's static truth (J.1: bias +.19-.21 to +.02-.05);
  - the gap J.4 names between `s*`, today's reference state, and a criterion taken 30 days later without practice.
    That gap is in the estimand, and J.4 itself says it is "not in the width of the posterior".
- `s*` excludes, by definition, response variation that answers alone cannot separate from state. That includes any
  per-cell shared offset, such as today's effort against `tau_ref` within a 0.9-day W1 sitting. An estimator that reads
  only answers cannot be expected to cover such a latent at high counts.
- The real data does not show the simulator's effort persistence. assist2012 day-lag persistence is .21 [.15, .27]
  against the model's .86 (items.ndjson line 138). `STATE_HL_SHORT` defaults to 0.0 in world.py (built 5 Nov, off by default), so Parts I-J ran
  with the persistence the real data refuted.
- On real learners the dense-item recalibration slope does not fall with the answer count (K.3). That is the opposite
  of W2's pattern, though K.1 shows the slope is weak at seeing width.

**Against, or not established.**
- Under independent draws, the attribution of the remaining .75 -> .61-.69 loss to "form, level 6" (I.1) rests on
  all terms on against all terms off. **The one-term-at-a-time probes were last run under the PSTATE bug, and Part F
  voided those results.** No per-term decomposition exists under independent draws.
- A rough bound: with ZETA = .4 and a daily effort SD of .45, a shared within-day effort offset adds about .03 to the
  error variance at 16+ answers (v about .17). That is an SD ratio of about 1.09, short of the 1.40 judged. Effort
  persistence alone does not explain the flag. Idiosyncratic terms and recognition on repeated items would have to
  carry the rest, and nothing here measures that.
- W2's coverage still falls with the count (.64-.65 at 32+ with k = 1.5). That is a moving-state result that no world
  property named here explains.

**Reading.** Even a full answer would not settle the item for flight 2. The worlds' nuisance structure is exactly what
flight 2 flies flagged (untested effort-state and familiarity-recognition). A simulator result conditional on
those untested terms cannot be the gate for a real-data claim.

## 3. The single test that settles it for flight 2

**Real-learner posterior-predictive coverage after gaps, with its spread on T.** This is Part K.4's proposal, made
specific to flight 2. It needs one E3 run on spent data (re-flight half A, or bridge06) that saves the per-row m, v, x
and P. The spent data must also pass flight 2's gap-bin layout. No simulator world and no held-out data are needed.

1. **Coverage.** For each (learner, component), take the 80% posterior-predictive interval for the success count on
   the next n = 4-8 dense-item answers. Score it without updating, by gap bin (same session, 1-7, 7-28, 28-56 days) and
   by count bin. Unlike a mean of P, the variance of a count of several answers depends on v directly (the
   between-answer covariance term). So it sees width.
2. **Floor first, Part K's method.** Plant truth with v scaled by r^2 (r = 1.22, 1.40, 2.0) and check that the coverage
   statistic falls below .75 at r = 1.40 in the 16+ and gap bins. The null world must read .78-.82. If the floor
   fails, the item is not read.
3. **Spread on flight 2's statistic.** Recompute T (statistic version 2, floor rule version 3) with E3's v scaled by
   k = 1, 1.5, 2. The flag is `DEPENDS` for flight 2 if T moves by more than .0025 (the family tolerance) at k = 2.
   J.4 noted that this was never run for flight 1.
4. **Pre-stated reading.** If coverage is in band at the gap bins, the flag is cleared for flight 2's claims. If it is
   below band and T does not depend on it, flight 2 flies flagged with that spread, as flight 1 did. If it is below
   band and T depends on it, the flag is a confound of the retention reading. Flight 2 then reports T at the fitted k
   beside T at k = 1, and E3's width goes back to form triage, this time on real learners.

Cost: about one core-hour on spent data, plus a registration (verdict strings and the planted floor written first). It
does not use the simulator's worlds or any fresh seed.

## 4. Proposed item move, decision line and route (proposals only; nothing written to the ledgers)

**Item move (proposed).** `state-estimator`: TRIAGED (level harness) -> PARKED (level form). Note: "the simulator `s*`
recovery (Part A) is a simulator-side diagnostic, report-only for flights; the flight-2 requirement is the real-data
predictive-coverage test (estimator-reframe-2026-11-07 section 3); flight 2 flies `state-estimator-overconfidence`
flagged with its spread on T". The harness label from Part K ("no real-learner statistic yet sees posterior width")
describes a test still to be run, which is a study rather than a harness miss. Under hop criterion (a), the harness
label is what makes the item block flight 2.

**Also proposed.**
- Add `state-estimator-overconfidence` to flight 2's `fly_flagged`, with its `study:` field pointing at the section 3
  registration instead of "flight 1 itself measures".
- Add a report-only line to the item: the per-term decomposition under independent draws is owed, before any further
  simulator form step.

**Decision line (draft for the main session):**

> R02xx, 2026-11-07, subject "state estimator: the flight gate is real-data predictive spread, not simulator s*
> recovery". The W1/W2 recovery test (Part A) asks E3 to cover a latent reference-item logit that flight 2 never
> reads. Flight 2 consumes E3's predictive P after gaps, which depends on the posterior variance only through kappa.
> Part A becomes a simulator-side diagnostic, report-only for flights (no further form step until a per-term
> decomposition under W1_INDEP_SITTING exists). Flight 2 flies `state-estimator-overconfidence` flagged. Its spread
> comes from one registered test on spent data: 80% posterior-predictive coverage of next-n success counts by gap and
> count bin, with a planted floor at r = 1.40, and T recomputed at k = 1, 1.5, 2 (DEPENDS if |delta T| > .0025).
> state-estimator: TRIAGED (harness) -> PARKED (form). Refs. Evidence:
> out/audit/estimator-reframe-2026-11-07.md.

**Shortest route:**
1. The main session takes or amends the decision line above.
2. Write the section 3 registration, with its verdict strings, floor and priors.
3. Run E3 once on spent half A with m, v, x and P saved, about one core-hour.
4. Read the floor, then coverage, then T's spread.
5. Flight 2's registration carries the flag with that spread.

## 5. Points of record

- **The false-mastery figure the brief quotes.** The re-flight's registered false-mastery block reads E3 excess
  **-.0010 [-.0025, +.0005]**. The brief's -.0019 is the report-only `false_mastery_offset_predictive_report_only`
  block: -.0019 [-.0033, -.0004]. Both lie within tolerance. Neither can see the flag (K.1).
- **The slope .935 is on U.** On U-strict, E3's recalibration slope is **.793**, and Best-LR's is .788, IRT's .898. That
  over-confidence is shared across models, so it is not specific to E3's posterior. It is outside this item.
- **"ALREADY ANSWERED BY REAL DATA" does not hold.** Every real-learner statistic read so far is a mean of predictive
  P, and Part K's planted floor shows that kind of statistic cannot see a posterior 1.4 times too narrow.

## Priors against outcomes

| | prior | outcome |
| --- | ---: | --- |
| WRONG QUESTION | .40 | **chosen** |
| RIGHT QUESTION, NEW ROUTE | .33 | close second: the route (section 3) extends Part K.4 |
| ALREADY ANSWERED BY REAL DATA | .07 | no (section 5) |
| GENUINELY HARD | .20 | no: one registered spent-data test |
| W1/W2 under-coverage is a world property | .55 | leans yes, not established (section 2) |
| re-flight false mastery can see r = 1.4 | .15 | no (K.1, by the same statistic's construction) |
| flight 2 reads the estimator's intervals directly | .35 | no: predictive P only; width enters through kappa, growing with the gap |
| the settling test runs on spent real data | .75 | yes |
