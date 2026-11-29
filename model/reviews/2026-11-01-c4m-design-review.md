# c4m design review (misconception variety, K43): REDESIGN

Date 2026-11-01. Independent, skeptical review of `2026-11-01-c4m-misconception-variety-design.md`.
Read: REVIEWER-BRIEF, PROCESS §9–§10, the c4 design note, PREREGISTRATION from "v8f screen" to "FRAG redraft" (and
"Harness fixes HARNESS_1101 and C4's recentred bands"), K41, K43, STATUS; world.py `build`, `mis_get`, `fires`,
`readout`, `attempt` (trap/miserr/lure block, `correct_error` trigger), `answer_short`, `intuitive_fires`,
`answer_kind`; response.py; patterns.py `v7d_end`, `c4_loo_thirds`, `ee_check`/`ee1_m2`, `kp_before`/`kp_end`/`density`,
`tk_teacher`, `la_formats`; score.py's EE1 rule. **Not opened:** any private research file of the programme, `a separate study`,
any seed ≥ 32. **Computed:** world state only, spent seeds 0 and 1, full size (frac, known, `fires` on school-framed
trap items, year-2 practice counts, at day 185 and end of year 2, by pre-test third); a calibration-row grid from that
state; MV13's fire-route π_min by pre-test third (as the brief asks); one estimator toy on assumed numbers. No C4* key,
no EE/KP/TK/LA statistic, no held-out statistic. Scripts and arrays stay in a working copy (not committed).

## Verdict: REDESIGN

The mechanism is a fair reading of K43, but the calibration cannot run as written. Row 2 is unreachable at every
(a, b), row 1 does not identify a, and what row 1 does constrain is C4's bottom fire mix pooled over the cohort. The
design would fail its calibration before any test, as FRAG did. The harness switch is not symmetric as specified.

## Blocking

**B1. Row 2 (8-month persistence .33–.49) is unreachable.** Firing is unchanged by design, so P(same j at t + 8 mo |
active at t) ≤ P(still firing), which is the base's. From day 185 to day 359 (≈ 8 calendar months) that is **.738 / .722**
(seeds 0/1). By q (1, 3, 5) it is .89/.92/.54 and .85/.94/.51. Firers' frac barely moves over year 2 (median change q1
−.002, q3 −.013 to −.018, q5 +.12 to +.14). So a stable v rarely crosses π₁(frac), and on q1 and q3 it crosses
downward, from persistent to early, against MV9. On a grid a ∈ [−8, 3], b ∈ [0, 56], **persistence never falls below
.58** (minimum at the a = −8 edge). The row mostly measures stopping (Steinle & Stacey's .44 includes moving to expert),
which is the base's whether-dynamics, not the which-dynamics b governs. b fitted to it would be fitted for the wrong
reason, and here it cannot be fitted at all. *Fix:* use a row that conditions on staying active (P(same j | active at
both times)). K43 does not source one (GAP). Otherwise drop the row and fix b on principle (see B3), or change the
mechanism so that within-learner switching exists (K43 implication 4) and calibrate that on a sourced rate.

**B2. Row 1 does not identify a, and it is not independent of C4.**
- With M = 3, the leading share is ≥ 1/3 by arithmetic, so the .30 edge is vacuous. Only s₁ ≤ .70 binds.
- Firing prevalence by third is .48 / .32 / .16 (seed 0), so the cohort-pooled firing holders are mostly the bottom
  third. The row is roughly the bottom's π̄₁: C4's bottom fire composition, pooled.
- Design match is weak. VanLehn's top share (.27) is among 134 bug sets, and Steinle's .50–.89 is among two codes; K43
  marks both report-only (band rule (c)/(e)). Neither describes three keyed misconceptions on one item.
- With B1, (a, b) is unidentified: any point on a ridge satisfies row 1, and choosing among them would use C4.

*Fix:* a sourced row that sizes the split, or fixed constants on principle; otherwise C4 can only calibrate, not test.

**B3. Structural choices are still open with C4 in view, and each moves the bottom's least share.**
- The equal j = 2/3 split is the most C4-favourable choice: it maximises bottom π_min for a given π₁. K43 finds
  prevalence skewed (MV4, MV11, MV12).
- K_item ("review may choose ≈ .25 two-keyed") is left open.
- The v-threshold partition makes early identity move with π₁: j = 3 → 2 switches are an artefact. Use an independent
  v′ for the early pair.
- v is per component, but `PRIM_OF_Q` shares one fragment between q = 1 and q = 5. Say whether j is per fragment.
- The argument of π₁ (component frac or attainment) and the ranges and grid for a and b are not stated (checklist 14).

*Fix:* freeze all of these in the stub, before any toy, on principle (MV1 for K_item: 3 on ≈ .73–.75 of trap items),
with c4e-style FORBIDDEN asserts on the calibration driver. Report a skewed-split arm (for example 2:1) as a
sensitivity, never as a choice.

**B4. The harness switch is a correction (§10), and the in-sample form is not symmetric.**
- Toy, assumed numbers: 29 items, 50–300 erring learners per item-third, about 3 attempts each, a firer's option fixed
  across attempts. The in-sample per-item minimum overstates S by +.02–.05 for a base-like bottom, +.05–.13 for a
  c4m-like bottom (options 2 and 3 tied by construction, errors clustered by learner), and +.02–.04 for a base-like
  top. A holdout half (pick the least on one half, measure on the other) is within ±.012 in every case.
- The bands span the bracket [holdout, Eedi's in-sample at Eedi's n], and the model's n is not Eedi's.
- Base C4S_bottom is .382 against an edge of .41, so the in-sample switch alone could take C4 off the carried list.

*Fix:* register it alone as a correction, blind-reviewed:
- holdout per item × third (own stream), as EE1/M2 and the M4 holdout do;
- latest answer per learner-item (Eedi keeps the latest), the ≥ 30-errors rule, error-weighted pooling;
- guesses either landed on real options from their own stream or kept at the expected 1/3, stated;
- in-sample reported alongside;
- run on the base and on the decoupled-stack null (spent seeds 0–4) before any MISVAR run, earlier verdicts standing.

If the base then fails C4, C4 is no longer a no-harm row, and that is stated before any MISVAR run. EE1 already uses a
holdout. EE2 and EE3 pick in-sample; the stub should say whether they are reported or carried under the new reads.

**B5. Draw neutrality and `miserr` are unspecified, so "whether unchanged" is not yet true.** `miserr` triggers
`correct_error`. If a landing on any keyed distractor sets it, trajectories change everywhere. *Fix:*
- `miserr` = fired | lure-elimination (unchanged);
- v drawn once from its own stream in `build`;
- the non-lure landing (option 2 or 3) drawn from its own stream in `attempt`, and from the harness's 7801 stream in
  EE as now;
- `answer_kind` returns j without drawing.

Checks: MISVAR = 0 is byte-identical. MISVAR = 1 is byte-identical on every output except `opt` and the option reads.
Then the predicted-move list is exact: C4 (new S), EE1, EE2, EE3. These move **zero by construction**: KP-b/KP-c
(kind 1 = any misconception, including the FCI_FM lures), KPa, TK and RF1 (correctness), LA (`test_score` has no trap
logic), HC1, ES1 and SD5 (j is the same on both items of a pair). State this rather than "only through options / if
they read the keyed option".

**B6. EE1 (carried, vetoes) must be predicted in the stub, with the consequence recorded.**
- The fire-route ridge has two branches. In one, π̄₁(bottom) is .16–.27: option 1 is the least chosen at the bottom
  but the most popular overall.
- In that branch, firing falls only .48 → .32 from bottom to middle third while π̄₁ rises to ≈ .45–.6. The popular
  option's attraction then likely peaks above decile 2, and EE1 fails.
- In the other branch (π̄₁(bottom) .45–.65), the peak likely holds.

*Fix:* the stub sizes EE1 at the frozen constants and states that an EE1 harm means c4m is not adopted. No EE1 band
or harness change may be prompted by it.

## Non-blocking

- **N1. Mechanism.** One dominant misconception per learner, with which one ordered by attainment, is a fair reading
  of K43 implications 3–4. Caveats to disclose:
  - K43's counter-evidence: the least advanced grades concentrate on the prior-knowledge misconception (MV5).
  - Within-year mixing at Eedi's bottom is a GAP.
  - j = 2 and j = 3 have identical profiles, so MV10's differing peaks hold only between j = 1 and the early pair.
- **N2. "Lure = persistent option" is defensible.** Partial-knowledge elimination lands on the partial-knowledge
  misconception (Herrmann-Abell's mid-range "both" option). But it hard-wires the top's concentration on j = 1 through
  the base's elimination rule (lure_pick → 1). C4's top and gap direction come largely from that rule, not from (a, b).
  Say so.
- **N3. The counted test.** C4 under the decoupled stack (V8E2 = V8E4 = VALUE_UNITS = V8E5 = 1) with the stack minus
  MISVAR as null is the right counted test and null. State three things:
  - calibration on the adopted base, with (a, b) held fixed on the stack;
  - the stack's own frac distribution differs from the base's;
  - the B4 correction is run on the stack's null first.
- **N4. MV8 report-only:** agreed (built in).
- **N5. Decided in advance (disclosed here).** MV13's bottom π_min (.16–.28) together with top π_min (.05–.18) is
  reachable on the fire route at 71 grid points with s₁ ≤ .70, b = 0 included (a = .75, b = 0: π_min .16 in both
  thirds). So (a, b) does not decide C4. C4 turns on the non-fire routes (elimination, guesses) and on the decoupled
  stack's guess share. The stub should register this as a prediction, not tune against it.
- **N6. Edge-sitting C4.** If C4 is still carried after B4, its base mean (.382) is within one SD of .41, so harm is
  judged by the paired shift (§10). Name it in the stub.

## Feasibility (question 5)

| | value (seeds 0 / 1) |
|---|---|
| bottom-third frac | median .13 / .14 (p10–p90 .10–.26) |
| bottom-third P(known) | .002 |
| frac \| firing, median (p90): bottom, middle, top third | .12 (.19), .19 (.34), .31 (.48) |
| firing prevalence by third | .48 / .32 / .16 |

**On the fire route alone, MV13 is feasible within row 1 over a broad ridge.** Example points: (a, b) = (−4, 20),
π̄₁ .26 / .55 / .81; (−.5, 5), π̄₁ .55 / .64 / .75; (.75, 0). Bottom π_min ≈ .16–.28 is reachable.

**With row 2, no (a, b) satisfies the calibration.** Persistence is at least .58 everywhere, against .33–.49. As
written, c4m is **predicted to fail its calibration**, like FRAG. The bottom's variety is not the obstacle. The
obstacle is a calibration that cannot identify (a, b) without C4.
