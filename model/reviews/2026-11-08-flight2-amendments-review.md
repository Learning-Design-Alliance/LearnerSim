# Review: flight 2 registration DRAFT, Amendments 2-7 (and Amendment 8 as far as it is written)

Independent adversarial review, 8 Nov 2026, by a reviewer with no part in flight 2 (PROCESS 7, 45). Brief:
`reviews/REVIEWER-BRIEF.md`, filled in from BRIEF-TEMPLATE for a held-out retention flight. It feeds flight 2's launch
: blocking findings must be fixed before RUN-OPEN.

**Prior first.** `out/ledger/prior-flight2-amendments-review.json`, committed alone and pushed before I
opened the draft: APPROVED .07, WITH CONDITIONS .60, BLOCKING .33; expected 0.7 blocking and 2.5 major findings.

**Read:** the DRAFT in full (s1-s11, Amendments 1-8 as on disk at 12:40 UTC; A8.2 is still "filled in below once the
floor and the self-tests have run"); the review of record (2026-11-07, APPROVED WITH CONDITIONS M1-M5); the rival sweep;
PROCESS 7, 44, 45; `score_flight2.py` (retention_on, retention_rule, core, the suffix functions, compose_flight2,
rival_block, rival_block_safe, reading, strings, GRAMMAR, score); `flight2_rivals.py` (docstring, readouts, reading
word, size route, floor and size status, rivals_block, plant); `flight2_decomp.py` as in the working tree (v2 being
written: design, _sums, _estimate, decompose, read, components, amplitudes); `flight2_secondary.py` (function list:
no guards); `flight2.py` (run_open's gate list, VARIANTS); `estimator.gap_offset`; `kt_check.encode` (what Best-LR
sees); the records `out/flight2-rival-floors.json`, `-v1`, `-v2`, `out/flight2-rival-positivity-B.json`,
`out/flight2-rival-size-B.json`, `out/flight2-decomposition-positivity-A.json` and `-B.json`.
**Not opened:** any other part of `out/`, README, PREREGISTRATION, the programme board (not in this repository), git history, any private research file of the programme, the
child-composition study, anything of half B beyond the three structure-only records named. No half-B outcome exists or
was sought. Nothing was run on data. Wiki: no search (no published source number is checked here).

Calculations: `specreview/calc/rival_mixture.py` (record numbers only) and `specreview/calc/decomp_v2_shape.py`
(synthetic gaps, no data).

## Summary

The amendments are careful about what reaches the verdict string: in the text and in `reading()`, the retention string
is decided before any secondary or tertiary code runs, the rival suffix rides only on a PASS, and no rival readout can
turn a FAIL into a PASS. The floors on spent half A were registered as they came out, and the failures (R1, R4, the
decomposition) were carried to NOT READ rather than tuned. That is good practice.

The problems are in **what a PASS will be said to mean**, and in one code path:
1. An exception in S-H1, the tertiary readouts, the per-bin report, the dose, relearning, the spread or the strata
   report still ends the once-only reading as `FLIGHT 2 NOT READ: SCORER ERROR`. A7.4 guarded only the rival block and
   the decomposition (M1).
2. R6's EXCLUDED BY SIZE is built in: its planted world is a per-combination constant, which Best-LR's KC and item
   one-hots absorb at any amplitude (M2).
3. FORGETTING SIDE excludes SETTLING IN and R5 only as the **whole** drop; up to about 70-74% of the drop could be the
   rival and still read "excluded" (M3).
4. The PASS wording attributes the result to "E3's gap term", which no statistic isolates (M4).
5. Decomposition v2 (A8) plants forgetting in exactly its own regressor's form; for realistic forgetting shapes 39-100%
   of pure forgetting is credited to "boost", so the label "upper bound on forgetting" and the registered prediction are
   wrong (M5; its floor result is pending).

No finding is blocking: none changes the verdict string, and each has a cheap fix before RUN-OPEN.

## Findings

### Blocking

None.

### Major

**M1. Secondary and tertiary code can still end the reading as SCORER ERROR (tiers, in code).**
- *Where:* `score_flight2.reading()` calls `FS.sh1_prediction`, `FS.sh1`, `FS.tertiary`, `FS.sh1_suffix`,
  `FS.tertiary_suffix`, `spread(...)`, `per_bin`, `dose`, `relearning` and `strata_report` with no guard
  (`flight2_secondary.py` has no try anywhere). `score()` catches any exception and writes only
  `FLIGHT 2 NOT READ: SCORER ERROR`. Only `rival_block_safe` and `FD.read` are guarded (A7.4 m2), and
  `--selftest-errors` injects only into `FR.*` and `FD.*`.
- *Why it matters:* A2.1's table says a secondary or tertiary result can do "none" to the verdict, and A7.4 states the
  reason for guarding: "Flight 2 scores half B once". A2.5 still routes a secondary or tertiary crash to SCORER ERROR,
  which spends half B with no primary reading. Half-B-specific edge cases (an empty arm in T-A, a singular slope in T-P,
  a NaN in the side file) are exactly what a half-A rehearsal cannot exclude.
- *Fix:* wrap each secondary and tertiary call (and the per-bin, dose, relearning, spread and strata reports) as
  `rival_block_safe` does, each reading `NOT READ (error: <type>)` where it sits, with the grammars accepting it (S-H1's
  suffix group and the tertiary suffix's `NOT READ`). Extend `--selftest-errors` to inject into each, and assert the
  retention string is unchanged. Amend A2.5 to match. Re-pin, focused G2, then G5.

**M2. R6's EXCLUDED BY SIZE is implied by construction (size route, focus questions 2 and 5).**
- *What the code does:* `flight2_rivals.plant("R6")` adds `-a z(c)`, a constant per KC combination.
  `kt_check.encode` gives Best-LR item and KC one-hots fitted on training learners, and KCs are shared across learners,
  so a per-combination constant is absorbed whatever its size: at a = 3 logits (±3 SD of z) plain T is -.0061 on
  half A and -.0084 on half B. The null (a = 0) passes the same test, and so would any absorbable form.
- *What the rival is:* the sweep's R6 is misfit by combination that Best-LR does **not** absorb and that correlates with
  returns ("none of the three null families plants misfit by combination that correlates with returns"). v1 failed to
  size it for the same reason; v2 turned "the world cannot be sized" into "the rival is excluded".
- *R7* is a milder case: a Monday main effect is a real mechanistic argument about T's construction (the sweep says R7
  bites on the dose readouts, not T), but it excludes only that form, not time of day or term.
- *Decided in advance:* half B's size record is already on disk (R4 -.065, R6 -.0084, R7 -.0098, all converged), so
  R6 and R7 will read EXCLUDED BY SIZE and R1 and R4 NOT READ before RUN-OPEN. Only SETTLING IN and R5 are live. The
  draft does not yet disclose the half-B size numbers.
- *Fix:* R6 moves to UNTESTED in the suffix (or reads `NOT READ (size form)`) unless a non-absorbable form is planted
  and sized before RUN-OPEN (for example a combination-specific learning-rate misfit, or a combination effect that
  varies by learner and correlates with return share). R7's string says "EXCLUDED BY SIZE (Monday main effect)". The
  registered "prediction EXCLUDED BY SIZE" for R4, R6 and R7 is recorded as a design determination, never scored as a
  confirmed model prediction. Disclose half B's size numbers in A8.2 or a dated note.

**M3. "Excluded" means "excluded as the whole drop", and the suffix does not say so (focus question 1).**
- *The reading rule:* FORGETTING SIDE needs only F's CI wholly below 0, and R is then ignored.
- *Arithmetic* (`calc/rival_mixture.py`, from the floor record; linear mixing of the rival world and phi .3, each scaled
  to -.075; F half-widths .018 and .016): SETTLING IN reads FORGETTING SIDE for any settling-in share up to about .70,
  and R5 for any boost share up to about .74. The floors test only pure worlds, never a mixture.
- *Effect:* a PASS suffix `(RIVALS NOT EXCLUDED: R1, R4; ...)` tells a reader that settling in and the short-term boost
  are excluded, when the data would allow either to be most of the drop. The decomposition, which was to measure the
  shares, is NOT READ (v1) or untested in this respect (v2).
- *Fix (fixed text, no threshold):* the suffix head becomes `RIVALS NOT EXCLUDED AS THE WHOLE DROP:`, and the PASS wording
  adds "a rival on the forgetting side is excluded as the whole drop, not as a share of it". Grammar and
  `--selftest-units` updated; alternatively add a mixture world (50/50) to the record as a report-only line.

**M4. The PASS wording claims more than the primary statistic shows (focus question 3).**
- *What the statistic shows:* E3's within-learner gap-minus-same residual contrast covers 0 inside ±.03, and is above
  Best-LR's. "Accounts for the drop at a return" is cause-neutral, so R1 and R4 being never excluded does not contradict
  it, and the suffix names them. That part is warranted.
- *What it does not show:*
  - **"gap term".** E3 differs from Best-LR in much more than the gap term (a state filter with its own retention
    curve, variant `cur`; item pooling). The variants flown, `none` and `fast`, change the retention curve and keep the
    gap term (`preflight2.run_e3`: `DF.set_retention(variant)`); `E2` is Elo. Nothing run removes the gap term.
  - **How strong the test is.** The gap term (`estimator.gap_offset`: a step at gap ≥ 1 h plus a monotone dose) is
    fitted by maximum likelihood on all calibration rows of the same half's training learners. So E3's T near 0 out of
    fold tests whether a fitted two-shape offset transfers across learners within half B, not whether forgetting is
    predicted out of sample. Its step also has the form of R5's rival world and absorbs a settling-in drop.
- *Fix:* word a PASS "E3, with its gap term fitted on half B's training learners, leaves no detected residual drop at a
  return out of fold (T <v> [CI]; Best-LR <v> [CI]) (rivals not excluded ...)". Use "gap term" as the agent only if a
  report-only E3 with `gap_term=None` (5 folds, about 30 core-minutes) is added and reads MISSES on both sets; print its
  T beside the PASS either way.

**M5. Decomposition v2 (A8): the floor is a construction check, and two labels are wrong (focus question 7).**
- *Does v2 remove v1's leak?* For log-dose forgetting, yes: with GAP = log(1 + gap days) as a regressor and no reference
  group, a log-dose drop loads entirely on GAP (calc: boost share 0.000).
- *But the floor plants forgetting in exactly that form* (`components`: `-phi log1p(g)`; A8.1 says so). So the floor
  tests the model against its own specification. It cannot fail on the forgetting component for the reason v1 failed.
- *Other shapes* (`calc/decomp_v2_shape.py`, synthetic gap mix shaped like half B's, OLS with BOOST and log1p(g)): the
  share of pure forgetting credited to "boost" is .67 for an exponential with a 6 h half-life, .39 for a 1 d half-life,
  .47 for a power curve, .33 for a step at 1 d, and 1.00 for a step at 1 h, which is the shape of half A's fitted E3
  gap term (step .22-.31, dose flat past 28 d). Only slow forgetting (half-life 7 d) behaves like the floor's form.
- *Consequences:*
  - "gap time (upper bound on forgetting)" is false under v2: the gap-time share can be far **below** the forgetting
    share;
  - "boost" cannot be told from forgetting within the first day;
  - the registered prediction (boost share's CI covers 0) is not derived from world.py. world.py forgets by decay to a
    floor, not by a log dose, so on its own account it predicts a positive boost share;
  - the contributions do not sum to the drop (for example .695 against .732 for the power curve), and the shares hide
    the difference.
- *Fix (report-only readout, so a condition, not blocking):* relabel boost "step at 1 h (a short-term boost, or
  forgetting complete within a day: not separable)" and gap time "the log-dose part of the drop (not a bound on
  forgetting)"; add two report-only shape worlds to the floor record (an exponential with a 1 d half-life, and half A's
  E3 step shape) and print where their shares land; derive the prediction from world.py's decay shape, or withdraw it;
  print c_START + c_BOOST + c_GAP against the readout's own T. **The floor's result is pending**; I have not seen it.

### Minor

- **m1. The records' timing rests on the pins.** `floor_status` and `size_status` check committed and at-code, not
  "committed before RUN-OPEN", and `run_open` has no gate on them. With the code pinned and the seeds fixed the records
  are deterministic, so this is safe, but say so in A5.4 (or add the strict-ancestor check that `sh1_sign_timing` uses).
- **m2. The size limit uses half A's deficit.** At the reading, also require |cap T| ≤ 1/3 of half B's own real Best-LR
  T, else `NOT READ (size)`. Prior Best-LR T(U) in [-.09, -.05]; at -.05 the limit is .0167 and R7's -.0098 still passes.
- **m3. Control sizes.** The contrast rival worlds reach -.085 (113% of the deficit) and the forgetting world phi .3
  reads -.102 (136%). Both oversizes make a floor easier to pass. Print the phi .15 world's readings beside phi .3.
- **m4. RIVAL SIDE is also sub-day forgetting.** For SETTLING IN (F's reference is 1 h-1 d start rows) and R5 (F is
  1+ d minus 6-24 h), forgetting complete within a day reads RIVAL SIDE. That error is conservative, so disclose it
  rather than change anything.
- **m5. Set.** The rival readouts run on all rows, while the primary is judged on U and all rows. State it in A5.3.
- **m6. S-H1 is a replication whose outcome is close to known** (half A D -.047 [-.061, -.034] on about 600 learners;
  same course). Never count its PASS as out-of-sample support for the model.
- **m7. Disclosure.** `out/flight2-rival-size-B.json` and `out/flight2-decomposition-positivity-B.json` exist (half B
  structure, planted outcomes only) and are not yet cited in the draft; cite them with their commits in A8.2.

## The focus questions, answered

1. **Can a rival readout or suffix overclaim, or let a FAIL read as a PASS?** Not FAIL as PASS: in the code the
   retention string is fixed before the rival block runs, `riv_sfx` is set only on a PASS, the grammar refuses the
   suffix elsewhere, and `compose_flight2` refuses a PASS without it. Overclaim: yes, through what "excluded" means
   (M2, M3).
2. **Planted worlds' size and sign.** Signs are right in every world I checked (penalties subtract, every planted
   component is a drop; the decomposition's sign bug was caught and fixed, A7.3). Sizes: the contrast worlds and phi .3
   are oversized (m3). R6's world is the wrong form (M2). The decomposition's forgetting world has the regressor's form
   (M5). No mixture world exists for the contrast readouts (M3).
3. **"E3's gap term accounts for the drop".** "Accounts for the drop" is warranted and cause-neutral, so R1 and R4 not
   being excluded is consistent with it. "Gap term" is not warranted, and the strength of the test needs stating (M4).
4. **Decided in advance.** R1 NOT READ (floor), R4 NOT READ (size), and R6 and R7 EXCLUDED BY SIZE are all fixed before
   RUN-OPEN by planted-world records. The draft discloses R1 and R4; half B's R6 and R7 numbers are not yet disclosed
   (M2, m7). "No forgetting wording in flight 2" is decided, and the draft says so (A6.4). S-H1 is near-known (m6).
   The primary itself is the review of record's subject; nothing here changes its assessment.
5. **The size route at a = 3.** It reads no outcome, so it is a property of the design, not a test of half B. It passes
   on the null (a = 0) and for any form the statistic or Best-LR cancels. It is a legitimate argument for R7 (a weekday
   main effect cannot make T) and a built-in pass for R6 (M2). The convergence clause works: every cap world converged
   at 5,000 iterations on both halves.
6. **Tiers in the code.** The verdict cannot be moved by any secondary or tertiary **value**, but it can be destroyed by
   a secondary or tertiary **exception** (M1).
7. **Amendment 8.** v2 removes v1's specific leak for log-dose forgetting only; its floor is a construction check, and
   it will read sub-day forgetting as boost (M5). Floor result: pending.

## Conditions

Each condition is met by a commit before RUN-OPEN.
1. **M1:** every secondary and tertiary call in `reading()` guarded to `NOT READ (error: <type>)`, the grammars and
   `--selftest-errors` extended, A2.5 amended; focused G2 and G5 at the new pins.
2. **M2:** R6 moved to UNTESTED (or a non-absorbable form planted and sized before RUN-OPEN); R7's exclusion named by
   its form; R4, R6 and R7's size readings recorded as design determinations; half B's size numbers disclosed.
3. **M3:** the suffix head and the PASS wording say "excluded as the whole drop", in grammar and self-test.
4. **M4:** the PASS wording made cause-neutral and agent-neutral as above, or a report-only `gap_term=None` E3 added to
   license "gap term".
5. **M5 (A8):** the two labels and the prediction corrected, the two report-only shape worlds added to the floor record,
   and the c-sum printed; then the A8 floor result reviewed with A8.2 (pending).

Verdict: APPROVED WITH CONDITIONS
Conditions: 5

Proposed decision line (not written to the log): "amendments review (independent, 8 Nov): Amendments 2-7
APPROVED WITH CONDITIONS 1-5 (M1 guard secondary/tertiary code from SCORER ERROR; M2 R6 size exclusion built in, to
UNTESTED; M3 'excluded as the whole drop'; M4 PASS wording without 'gap term' unless an E3 gap_term=None run licenses
it; M5 decomposition v2 labels, prediction and shape worlds); A8 floor result pending; no blocking finding; RUN-OPEN
after the five are met by commits descending from this review."

Bears on: 
