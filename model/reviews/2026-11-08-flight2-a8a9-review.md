# Review: flight 2 registration DRAFT, Amendments 8 and 9 in full (PROCESS 46)

Independent review, 8 Nov 2026, for G1 of flight 2 (PROCESS 46). The reviewer wrote the amendments review
(`reviews/2026-11-08-flight2-amendments-review.md`, conditions M1-M5) and has no part in flight 2's code. Amendment 9 is
largely that review's conditions being met, so this review checks them as written, and also reads the new text for new
overclaims.

**Prior first.** `out/ledger/prior-flight2-a8a9-review.json` was committed alone (23905556) and pushed before I read
Amendment 9. It gave APPROVED .30, WITH CONDITIONS .60, NOT APPROVED .10, and expected 1.2 majors.

**Read.**
- the DRAFT's Amendments 8 and 9 (A8.1-A8.2, A9.1-A9.9), and the A2.5 change they make;
- PROCESS 46;
- the records `out/flight2-blrplus-floor.json`, `out/flight2-decomposition-floor.json` (as tabled in A8.2 and A9.8)
  and `out/flight2-rival-floors.json`;
- the code, only to confirm the text:
  - `score_flight2.py`: `guarded`, `comparators`, `comparator_string`, `pass_wording`, and the guarded calls in
    `reading`;
  - `flight2_rivals.py`: IDS, SIZE_IDS, UNTESTED, SFX_RIV, SIZE_FORM, and `design_determination`;
  - `flight2_decomp.py`: the labels and the prediction;
  - `flight2_blrplus.py`: the docstring and the floor world.

**Not opened.** Anything under the programme's private research folder, any half-B outcome or model output on half B, README, PREREGISTRATION,
the programme board (not in this repository) and git history. Nothing was run. Wiki: no search. No source number is checked here beyond the code's own
citation of Gervet's window lengths.

## Summary

Every one of M1-M5 is met in substance by an earlier commit, and the code does what A9.1-A9.7 say:
- every secondary and tertiary call in `reading()` goes through `guarded`;
- R6 is in UNTESTED, and the suffix grammar enumerates subsets of the five remaining ids;
- the suffix head reads `RIVALS NOT EXCLUDED AS THE WHOLE DROP`;
- the PASS wording is agent-neutral, and E3 without its gap term is reported beside it;
- the decomposition's prediction is withdrawn, its gap label is corrected, and the shape worlds and the contribution
  sum are recorded.

Best-LR+ is correctly NOT READ (floor), and nothing in the verdict or the suffixes leans on it.

One new label contradicts its own record: the decomposition's step-at-1-h label (major A). Five minors follow.

## Findings

### Blocking

None.

### Major

**A. The decomposition's step label understates what the step absorbs (A9.7, `flight2_decomp.BOOST_LABEL`).**
- **The label.** It reads "step at 1 h (a short-term boost, or forgetting complete within a day: not separable)".
- **The record contradicts it (A9.8).** With no boost planted:
  - an exponential with a **1-day half-life** reads .644 as the step. That forgetting is half done at 1 day and three
    quarters done at 2 days, so it is not complete within a day;
  - a **power** curve, 1 - (1 + g)^(-1/2), reads .385 as the step. It has lost 29% at 1 day and 82% at 30 days, so it is
    far from complete within a day.
- **What the step actually takes.** It takes the early part of any forgetting curve that falls faster than the log
  dose, including forgetting that runs over many days.
- **Consequence.** The readout is `NOT READ (floor)` in flight. But its numbers stay in the result under this label, and
  a reader would take a large step share to mean a sub-day effect.
- **Condition 1.** Change `BOOST_LABEL`, the A9.7 text and the grammar or self-test strings that carry it to say what
  the shape worlds show. For example: "step at 1 h (a short-term boost, or the early part of any forgetting curve
  steeper than the log dose, multi-day exponential and power forgetting included: not separable; with no boost
  planted, exponential 1-day forgetting read .644 here and power forgetting .385)". This is a text and string change
  only. It needs a focused G2 re-check of `flight2_decomp.py`, and the decomposition floor record re-verified at the
  new hash. That record is deterministic, as A9.8 showed.

### Minor

**m1. The mixing bounds are an approximation, and should say so (question a).**
- **What they are.** The bounds .70 and .74 come from my linear mixing of the pure floor worlds. They use half A's F
  half-widths and the expected F, and they are not a planted mixture.
- **Is the claim honest?** "Excluded as the whole drop, not as a share of it" is honest, and it is the right reading of
  the rule.
- **Two limits of the bounds:**
  - a share somewhat above them can still read FORGETTING SIDE by chance;
  - half B's widths will differ slightly.
- **Fix.** Make `pass_wording()["mixing_bounds"]` and A9.3 read "about .70 and .74, by linear mixing of the pure floor
  worlds on half A (approximate; no mixture was planted)".

**m2. The PASS wording prints U only.**
- **What the code does.** `pass_wording` prints E3's T and Best-LR's T on U only.
- **Why that is not enough.** A PASS needs both sets, and half A's all-rows reading is the one that failed.
- **Fix.** Print the all-rows T and CI beside U's.

**m3. Best-LR+'s name and its world (question c).**
- **The disclosed deviation.** The code windows only the per-KC counts. It is disclosed, it follows words, and
  it costs nothing in flight, because the readout is NOT READ (floor). So it needs no rerun.
- **Two things should be added:**
  - **The world and the model are not matched.** The floor world plants on attempts **on the KC combination** in the
    last day. The model's windows are **per component KC**, one weight per KC and window, shrunk by C = 1. Together with
    non-convergence at 1,000 iterations, this is a plausible cause of the residual -.010. A9.8's "absorbs about 87%"
    should name both causes.
  - **The name.** Call it "Best-LR with per-KC time windows", not Gervet's Best-LR+ as such, unless the per-KC-only
    feature set has been checked against their `-tw` encoder.
- **Question b, answered.** NOT READ (floor) is the right reading. It holds both by the prior's rule and on the
  substance: a comparator that leaves -.010 on the world it is built for, with nulls offset +.0033 (19 of 20 positive),
  cannot have its T read either way. Nothing in the verdict, a suffix or the PASS lead leans on it. `beside` prints only
  `BEST-LR+: NOT READ (floor)`.

**m4. E3 without its gap term has no null offset of its own.**
- **The gap.** Its T is reported raw. Only E3 and Best-LR have measured null offsets.
- **Fix.** State this in A9.5, so that a reading near 0 or near -.005 is not over-read.

**m5. The size limit is still set from half A's deficit.**
- **This is the amendments review's m2, not adopted.**
- **Why it matters now.** R7's half-B cap T is -.0098. If half B's own Best-LR T came in at -.03 (the low end of the
  priors), a third of it is .010, and R7's exclusion would sit at the edge.
- **Fix.** Print R7's cap T as a share of half B's real Best-LR T at the reading. This is report only.

## The conditions of the amendments review, as met

| condition | met as written? | note |
|---|---|---|
| M1 guards, `--selftest-errors`, A2.5 | yes | every call site in `reading()` confirmed; the primary path still reads SCORER ERROR on its own failure |
| M2 R6 untested, R7's form, determinations, half-B numbers | yes | `SIZE_FORM`, `design_determination: true`, A9.2's table |
| M3 suffix head, wording, bounds | yes | m1 asks for "approximate" |
| M4 agent-neutral wording, E3 without its gap term | yes | m2 (all rows), m4 (no null offset) |
| M5 labels, prediction, shape worlds, c-sum | partly | the gap label and the prediction are right; the step label is not (major A) |

## Questions answered

- **(a) Mixing bounds.** Honest in meaning, approximate in number (m1).
- **(b) Best-LR+.** NOT READ (floor) is right, and nothing leans on it (m3).
- **(c) The A9.6 deviation.** No more is needed for flight 2. Add the combination-against-KC mismatch, and name the
  comparator for what it is (m3).
- **(d) Labels against the shape worlds.** The log-dose label matches. The step label does not (major A).

## Verdict

APPROVED WITH CONDITIONS
Conditions: 1 (major A: correct the step-at-1-h label to match the shape worlds, then a focused G2 re-check of
`flight2_decomp.py` and the floor record re-verified at the new hash). The minors are expected in the same revision
but are not conditions.

**Proposed decision line** (not written to the log): "PROCESS 46 review of Amendments 8-9 (independent, 8 Nov):
APPROVED WITH CONDITIONS 1. M1-M5 are met except M5's step label, which contradicts the shape worlds (.644, .385);
Best-LR+ is correctly NOT READ (floor); minors m1-m5 (mixing bounds approximate; PASS numbers on both sets; Best-LR+
naming and world mismatch; no null offset for E3 without its gap term; size limit against half B's own deficit). G1
holds once condition 1 is met by a commit descending from this review."

Bears on: 
