# c4m design note: three misconceptions per component, which one a learner holds ordered by attainment (K43)

Date 2026-11-01. Status: **design only**, nothing implemented or run. Follows PREREGISTRATION "FRAG redraft: predicted
unreachable": within-learner instability cannot carry C4 on the adopted base, so C4 goes to the
between-learner route. Base: world defaults with PSTATE = 1, GUESS_NO_RETRIEVAL = 1.

## 1. Problem (from the record)

C4 (Eedi's S by leave-one-out third) passes on the base only through low attainers' rapid guesses; any value that
stops copying attainment loses it (v8f screen). Effortful bottom-third errors are ≈ .78 misconception, all on the one
keyed option, so effortful-only bottom S ≈ .78 (c4 design note §1). K43: each Eedi distractor is written for one
misconception (≥ 2 distinct on .73 of items); bugs per skill are many and skewed; which misconception a learner holds is
ordered along attainment (early misconceptions peak low and narrow; a persistent, partial-knowledge one plateaus and
survives near mastery, MV9–MV10), so the top concentrates and the bottom is varied (K43 implication 3).

## 2. Mechanism (switch `MISVAR`, default 0)

- Each misconception component carries **M = 3 misconceptions**: j = 1 persistent, j = 2, 3 early. Every trap item keys
  one distractor to each (MC: options 1 keyed right, 2–4 keyed to j = 1–3; MV1 structure, review may choose ≈ .25 of
  items with only two keyed).
- **Whether** the fragment fires is unchanged (`fires`, one stable readout per learner, fragment and framing). **Which**
  misconception answers is j(i, k) = 1 if v[i, k] < π₁(frac) else (2 if v[i, k] < π₁ + (1 − π₁)/2 else 3), with v a
  learner × component uniform drawn once (own stream) and π₁(frac) = 1/(1 + exp(−(a + b·frac))). As frac rises a
  learner moves from an early misconception to the persistent one (switching, MV6); at a given frac the stable v keeps
  one dominant per learner (K43 implication 4).
- A fired MC answer lands on option j. Elimination and guessing keep their present rules over the three distractors;
  the "lure" of `lure_pick` is the persistent option (j = 1). CR answers record j as the error type.
- Logged: the chosen option (new column `opt`), so harnesses read option shares directly.

## 3. Harness (symmetric; applies to the base too)

C4's S becomes Eedi's own statistic: per trap MC item and third, S = 1 − 3 × (share of that item's errors on its
least-chosen wrong option), pooled over items (K41 implication 5; K43 implication 5). On the base (M = 1) it differs
from (3m − 1)/2 only by the least-of-two sampling bias; the stub registers it as a harness correction with base
values on spent seeds before any MISVAR run. EE already reads per-question most/least options (kind 2 split at random);
under MISVAR it reads the logged option.

## 4. Constants and rows (calibration on non-C4 sources; spent seeds 0–4)

| constant | row | band |
|---|---|---|
| a | leading misconception's share among firing holders, cohort pooled, end of year 2 (MV4–MV5: one leads with ≈ .3–.7) | .30–.70 (c) |
| b | persistence of the active misconception over ≈ 8 months among holders (MV6: non-expert .38–.44) | .33–.49 (b) |
Guard (K43, queue): the illustrative third-level shares (.45/.30/.25 vs .7/.2/.1) imply C4 and are never used. No
statistic by attainment third is computed during calibration.

## 5. Tests

- **Counted, held out: C4 under the decoupled-value stack** (V8E2 = V8E4 = VALUE_UNITS = V8E5 = 1), the informative
  test (c4f review B5): band rule on C4S_bottom / top / gap, ≥ 4 of 5 and pooled; null = the same stack without MISVAR.
- C4 on the base: no-harm only (the gradient's direction is built in by π₁ rising with frac; the bands are not).
- MV8 (holders of different misconceptions differ in attainment): built in by construction, report-only.
- No-harm on every carried pattern. Predicted moves: **EE1** (popular-option share at the bottom falls as bottom errors
  spread; EE1's peak decile may leave decile 1: a foreseeable harm, to be sized in the stub), EE3 (confidence on the
  popular option), KP-b/KP-c (density over three kinds unchanged: kind 1 = any misconception) only through options,
  TK and LA if they read the keyed option.

## 6. Risks

- With b > 0 the bottom's variety comes from low frac, so C4's bottom S depends on how low the bottom third's frac is at
  year 2 (diagnostic P(known) .001 bottom): a and b may make the bottom almost all early misconceptions, which is
  varied (two equally likely) but not three-way varied; S_bottom's floor under MISVAR with no guesses is set by the
  persistent share at the bottom. A toy from the end-of-year-2 frac distribution (spent seeds) sizes the reachable
  S_bottom before the stub, without computing C4 itself.
- Equal split between j = 2 and 3 is a choice (K43 gives no split); disclosed.
- EE1 may be harmed; it is carried and vetoes.
