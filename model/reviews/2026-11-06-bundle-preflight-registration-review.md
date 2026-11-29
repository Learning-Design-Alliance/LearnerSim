# Independent review: bundle pre-flight registration (rig 3b on spent data), before the seal opens

Reviewed 6 Nov 2026 by a fresh agent under `reviews/2026-11-06-bundle-preflight-review-brief.md` (PROCESS 7, 36, 38).

**Read:** the registration (all of it); PROCESS §7, §9, §10, 28, 36, 38, 39, 40; PLAYBOOK §4.4, §5d-5e; flight 1's
README up to (not including) "Harness result"; `preflight2.py` (all); `reflight_split.py` (all); `estimator.py`
(`calibrate`, the `item_pool` and `gap_term` paths, the head of `run_filter`); `shared/semisynth.py` (`Template`,
`gen_irt`); `kt_check.encode`, `folds` and `fit_predict`; flight 1's `run_e3`; `score_overlay1.py`'s seal pattern (grep
only).

**Not opened:** anything under `out/sealed/`, the working copy's `preflight2/sealed/`, `out/ledger/` (so not the prior
file the registration names), any other review or result file, git history, any of the programme's private research folders, any of the
untouched KDD Cup corpora. No environment value was printed.

I judged the rule and the code as if no run existed. Where a finding turns on what was already read, it is judged
from what the registration itself discloses.

---

## Summary

The bundle's flags match the code, the split rule is deterministic and outcome-blind, the seal check refuses sensibly
and the convergence remedy was fixed before reading. Three things are wrong.

1. **Much of the pre-flight's spent-data reading is already known.** The real-data clauses, and the spent-seed simulator
   clause, apply to outputs whose values were read during development. The GO therefore certifies the pipeline, the
   worlds and the fresh counted seeds. It is not evidence that the bundle works. The registration does not say this,
   and the S clause's carve-out was written with the outcome in view.
2. **The gap-term state can be chosen rather than found.** An escape clause ("not read, or has not reported") and a
   seal check that accepts any amendment text let the main session pick the branch. The branch matters because the
   development retention values for the term were read before retention was made a gate.
3. **The rule is not exactly flight 1's rule, and the code that applies it is not written.** "Re-stated, thresholds
   unchanged" drops flight 1's all-rows retention requirement and its convergence validity rule. It also cannot be
   true of the harness bands on a different corpus. The scorer, the bundle arm on worlds and the bundle's null-floor
   runs do not exist yet, so the reviewed object is prose.

None of this requires discarding a sealed run: every fix is a reading rule, a disclosure or code written before the
seal opens. Hence approval with conditions.

---

## Blocking

None. Under PROCESS 7 I would call findings 1 and 2 blocking if any outcome were still to be computed. The sealed runs
exist and the fixes are all reading rules, so they are conditions on opening the seal (below), not on running.

## Major

**M1. The gap-term branch can be selected; the seal opens on whatever the amendment says.** s1.4 flies the bundle
without the term if the floor "fails, is not read, or has not reported when the seal would otherwise open". The
registrant has disclosed reading bridge06 development retention with the term: T(U) between -.058 and -.010,
which straddles the R4 band [-.03, +.03]. C2 then made retention gate only on the PASS branch. Together these give a
forking path: open the seal before the floor reports, and the bundle flies without the term and without a retention
gate. The code does not prevent it. `seal_open()` checks only that a `Gap floor: PASS|FAIL` line and a matching form
line exist. It does not check that the floor has a registered verdict, which commit it is in, or that the commit
postdates the floor's own registration. It also takes the *first* such line after the *first* `## Amendment` heading,
so a later corrective amendment is ignored. And it accepts any text after `Review conditions met:` ("no" included).
*Fix:* delete "is not read, or has not reported". The seal waits for the floor's registered verdict string, and the
amendment quotes it verbatim with the floor result file's path and commit. The scorer reads that file and refuses
unless its verdict string matches the `Gap floor:` line. Use the last amendment, or refuse if more than one carries a
`Gap floor:` line. `Review conditions met:` must list every condition number below, each with the commit that met it.

**M2. Most spent-data clauses are not blind, and the registration does not say so.** By the registration's own
statements:
- (a) clause I requires `ref` to equal sparse-item-pooling's `eb1.0` bit for bit, and those predictions were read
  (N1 lower CI -.0020, slope .943, ECE .013). So R1 for `ref` is a known pass, and in the FAIL branch `ref` *is*
  the bundle. The pooling setting `("eb", 1)` was itself developed on bridge06, so R1 is an in-sample reading.
- (b) R3 and R4 with the term: already reports the term's bridge06 U AUC (+.0011), "no stratum harmed" and the T
  range.
- (c) the simulator: clause I requires 0 differing non-IAFM statistics against the stored `f1occ-nocarry` seeds 0-4,
  and those seeds were read. So every non-IAFM row of the spent-seed S pass, V8E4_PF2_value_direct
  included, is known before the seal opens.

The S carve-out ("GO-advisory whose only shortfall is V8E4_PF2_value_direct within ±.010 of `ov1b`") was written
knowing that row's value. That is a rule fitted to its own outcome (the shape PLAYBOOK §4.4 forbids for targets). It
also departs from PROCESS 9 and PLAYBOOK 5e ("GO-advisory goes back to triage, not on") on the strength of a decision
 whose text this reviewer may not see.
*Fix:* add a paragraph to s5 listing, clause by clause, which readings are already known (R1 for `ref`; R3/R4 with the
term in part; S on spent seeds outside the IAFM rows) and which are genuinely unread: W1, W2, R2 (unless read in
), the bundle's null-floor E3, the IAFM rows under the exact fit, and counted seeds 77-81. State that a GO
certifies the pipeline end to end plus those unread clauses. State that the re-flight registration may not cite
R1-R4 on bridge06 as out-of-sample evidence or set its priors from them as if they were. For S: quote 
accepted-disclosure rule in full in the registration. Express the ±.010 in between-seed SDs of `ov1b`, or justify it
from a source other than the value it admits. Let the **counted** seeds 77-81 carry S under the ordinary counted
rule, with no carve-out, which the registration already does for them.

**M3. "Thresholds unchanged" is not true: retention drops flight 1's all-rows requirement.** Flight 1's Amendment 1 C3
gives `RETENTION: PASS` only when the C1 rule holds on U **and** on all rows, with every reading reported on both sets.
s4/R4 judge U only. On the PASS branch, where retention gates, this loosens flight 1's rule. It matters more with
`@all`: the term is fitted on all rows, hint-first-wrong rows included, so it can learn hint-on-return behaviour and
behave differently on the two sets.
*Fix:* R4 (PASS branch) and the re-flight's retention endpoint require the flight-1 rule on both U and all rows, with
C1's order of evaluation, and name the set on a FAIL. If the main session prefers U only, say so as a change from
flight 1, with its reason, written before the seal opens.

**M4. The validity rule drops flight 1's convergence clause and has none for the gap fit.** Flight 1's C7 makes a run
invalid when "the calibration raises an error or does not converge (estimator.py's own report)", or clips more than
10%, or any prediction is not finite. The registration's validity (and `job_real`'s `valid`) is finite and
clip ≤ .10 only. `calibrate` records `gap_fit.passes[*].converged`, and nothing reads it.
*Fix:* restore C7 in full. Add: any gap-term pass with `converged` false makes the run `NOT A VALID E3 RUN`, or is
reported and disclosed. Choose one now, before the bundle arm runs. Record both convergence fields as integrity
fields.

**M5. Clause I contradicts s3.3 for the real folds.** I requires "every baseline fit the scorer reads converged or was
re-fitted under the remedy". s3.3 keeps the real bridge06 baselines as flight 1's stored fits, which flight 1
disclosed did not converge at C ≥ 1, and does not re-fit them. Read literally, I fails on every real fold.
*Fix:* restrict that part of I to the world folds and state the real-fold exemption explicitly (stored flight-1 fits,
disclosed).

**M6. The re-flight cannot register the harness check "unchanged", and the pre-flight does not rehearse the
re-flight's harness or loader.** H1's bands are Gervet et al.'s Table 4 values for bridge06 ± .010. They do not
transfer to Algebra I 2006-07, for which this registration names no published reference. On bridge06, H1-H3 here are
the stored flight-1 predictions, so they hold by construction and test nothing. The parts of the re-flight pipeline
that are new are not run end to end anywhere: the KDD loader on a different file, the half-B drop before any outcome
column is parsed, and fresh harness fits. PROCESS 39(5) exists to run exactly those before a held-out corpus is
spent.
*Fix:*
- (a) The registration states now that the re-flight's harness check is not flight 1's H1. It names what replaces it
  (for example H2-H3 plus a reproduction criterion), to be fixed in the re-flight's registration before half A is
  opened.
- (b) Before half A is opened, run the re-flight's exact loader and harness job on the spent bridge06 raw file with a
  learner split applied in the same way, dropping one half before outcome parsing. Confirm it reproduces flight 1's
  cached rows for the kept half, and that baseline AUCs come out of the new code path. This can be a condition of the
  re-flight's registration, not of this GO, but this registration's GO string should not read as licensing the
  re-flight without it.

**M7. N1 at the re-flight's size is not rehearsed.** Half A will have roughly half of Algebra I 2006-07's learners,
and N1 is judged on a learner-bootstrap lower bound. bridge06's full 1,130 learners say nothing about how wide that CI
will be. The H worlds cover the regime only for W1, which is judged on a point estimate.
*Fix (report, not gating):* print N1's 95% CI half-width for `ref` (and the bundle) at the H-world learner count. Use
the H worlds, or bridge06 learner-half resamples with the same bootstrap, so the re-flight's N1 prior and its
prediction are stated with the margin the re-flight will actually need.

**M8. W2's oracle is ambiguous, and the code's naming points the wrong way.** W2 takes T_oracle "from residuals
y - p_true". `gen_worlds` stores both `p` (with the planted offset) and `p_noforget` (without it), and comments the
latter as "the oracle reference". If T_oracle is computed with `p_noforget`, the oracle reads the planted drop as a
miss, and W2 rewards a bundle that misses forgetting, which inverts the clause. W2(null) also relies on "the gap
term's dose rule (its v2 clause (a))", which is defined only in a document this registration does not quote.
*Fix:* state T_oracle = T computed with p = `p` (the true probability including the offset). Rename or recomment
`p_noforget` before the scorer is written. Quote clause (a) in the registration. Add the sign check: on B1-gap and
H1-gap, T_ref < 0 must hold, or W2 is NOT READ, because without a contrast to remove the ratio is undefined or noise.

**M9. The scorer, the bundle arm on worlds and the bundle's null-floor runs do not exist yet; reading and running
share one gate.** `score()` is a stub ("scoring is added with the amendment"). `job_world` always passes
`gap_term=None`, so W1 (bundle), W2, and the bundle's `E3_null_pass` on flight 1's three null worlds have no code. The
same `seal_open()` that allows the bundle arm to *run* also allows `--score` to *read*. Nothing forces every bundle
output to be computed and manifested before any `ref` value or world outcome is read. So bundle-arm choices (a crash
fix, a convergence fix, which folds to run) could be made after seeing sealed values. `manifest()` can also be re-run
at any time and overwrite the record the scorer will "re-hash" against.
*Fix:*
- Commit the scorer and the bundle-arm world and null-floor jobs before the seal opens. They call flight 1's functions
  as s4 lists them, not paraphrases (PROCESS 5.3).
- Have an agent with no part in the work check them against s4, the way `score_overlay1.py` pins `PINNED_SHA` at
  review. The scorer refuses unless `preflight2.py`, `estimator.py` and the scorer itself hash to the checked
  versions.
- Split the gate into run-open (review approved plus amendment) and read-open (every bundle output present in a
  committed second manifest).
- `manifest()` refuses to overwrite an existing manifest. The scorer compares against the committed manifest at a named
  commit.
- The bundle arm runs once. A crash with no output may be fixed, as flight 1's C5 allows. Any other change after a
  sealed value is read is a deviation reported beside the first output, and the verdict comes from the first.

## Minor

**m1. Near-tautologies, to be labelled as integrity checks rather than tests.** H1-H3 on stored predictions; clause
I's bitwise identity; N2 (prior .97). They are valid integrity checks. In the verdict printout, put them under
integrity, not beside the tests.

**m2. The worlds rehearse each fix under its own generative assumption.** Item b = component b + N(0, 1) is the EB
pooling model. The gap worlds plant exactly a step plus a dose in log(1 + days) from 1 h, the term's own basis.
Neither world has help rows (`help` = 0), so the all-rows versus U behaviour of an `@all` term is not rehearsed. W1
and W2 are recovery checks of correctly specified effects. Say so with their results. If compute allows, add one
report-only world that carries bridge06's real hint-first mask (spent), with those rows coded wrong.

**m3. NOT APPLICABLE needs to count explicitly.** Write "W2 and R3 NOT APPLICABLE count as holding for GO" into the
verdict rule, so a scorer cannot read NA as a failure or the reverse.

**m4. A missing bitwise record must fail I.** `job_real` sets `equals_pool_dev_eb1.0_bitwise` only if the stored file
exists. The scorer must treat an absent key as a failure.

**m5. The forgetting-curve sensitivity is "if computed".** Flight 1 judged it on U (AUC .005, Brier .002) as part of
the next-answer report, and the re-flight will need it. Make it a required report here, so its code path is
rehearsed.

**m6. Sealed scratch files live in a working copy.** A container change loses them, and the manifest check then
reads NOT READ: INTEGRITY. Pre-state the recovery: a deterministic rerun must hash-equal the manifest entry, or it is
a disclosed rerun.

**m7. `sim_identity` prints the names of differing sections.** That is harmless when the count is 0. If it is not 0,
it says which statistics moved before the seal opens. Print counts only, as s3.1 says.

**m8. `reflight_split.py`:**
- (a) The self-test prints its golden values but does not assert them, so a changed SALT still passes. Hard-code and
  assert them.
- (b) `cut -f2` output includes the header line, which `--assign` would count as a learner. Strip it (`tail -n +2`), or
  have `--assign` refuse a line equal to `Anon Student Id`.
- (c) The docstring says the file is fetched only "when the re-flight is approved (not before)", while C4 allows a
  structure-only fetch as a pre-flight input. Reconcile the two. C4's count of learners, rows and rows per learner,
  read through the learner column only, is a legitimate structure read under PROCESS 39(4). It must not re-shape the H
  worlds that are already sealed. If the H worlds are re-drawn from it, the re-drawn worlds are an additional,
  report-only rehearsal, and the scored H worlds stay those drawn on 6 Nov.

**m9. The byte-ratio inference is weak.** Bytes per row depend on the KC-model columns and name lengths, which differ
between the KDD files, and no schema check has been done. Present the "~1.21M rows, one third of bridge06" bracket as
a guess, not an estimate, as s2.2 mostly does. The C4 count, once available, is the number to quote.

**m10. Priors.** The GO prior (.30) predates C2 and the s1.4 fill, as disclosed. With M2 accepted, add a note that the
R1/R3/S component priors were set with development values known, so the prior-versus-outcome log should not score
them as forecasts.

---

## Answers to the brief's questions

1. **Can each GO clause fail?** W1, W2, R2, R4 (PASS branch), the bundle's null floor and the counted seeds can. R1 for
   `ref`, H1-H3, the bitwise I check and the spent-seed S rows outside IAFM are effectively known in advance (M2, m1).
   N2 is near-certain.
2. **Flags and criteria against the re-flight.** The flags match: `ITEM_POOL`, `CAL_KW`, `SIM_SWITCHES` with
   `STATE_HL_SHORT=0.001`, `SIM_HARNESS` with `HARNESS_IAFM_EXACT=1`, and the `gap_term` assertion in `calibrate`. The
   criteria do not fully match flight 1: retention all-rows (M3), the C7 convergence rule (M4), and the H1 bands on a
   new corpus (M6). The worlds' Best-LR is read at max_iter 5000 while the real folds keep max_iter 1000. That is
   disclosed and acceptable here, but the re-flight should pre-state which fit N1 is judged against and print the
   other beside it, because an under-converged Best-LR makes N1 easier.
3. **The gap-term condition.** The logic (PASS: term in, retention gates; FAIL: term out, retention reported) is sound.
   The escape clause and the unverified amendment line let the seal open in a chosen state (M1).
4. **The worlds and the H shape.** They are fit to screen the pooling and the gap term under their own assumptions
   (m2). The H shape is a byte-ratio bracket (m9). Nothing about the untouched corpus was learned improperly: only its
   registry byte size, plus one HEAD request that transferred no content. The C4 path is acceptable with m8(c).
5. **The split rule.** It is deterministic, outcome-blind, learner-level and versioned. I could not confirm "fixed
   before use" from history, which I may not read. The module opens no file. See m8 for small fixes.
6. **Re-fits.** The baseline convergence remedy was fixed before reading and is reasonable. No remedy is pre-specified
   for a bundle-arm crash or non-convergence, or for a lost sealed file (M4, M9, m6).

## Conditions (to be recorded as met, each with its commit, before `--score` reads anything)

1. M1: remove the "not read / not reported" escape. Verify the floor's verdict mechanically. Use one authoritative
   amendment line. The conditions line lists each condition with its commit.
2. M2: the known-versus-unread disclosure in s5. carve-out quoted, with its tolerance justified independently
   of the admitted value. Counted seeds 77-81 judged with no carve-out.
3. M3: retention on U and all rows as flight 1's C1-C3, or an explicit, reasoned deviation written before the seal
   opens.
4. M4: C7 validity restored, and the gap-fit non-convergence rule chosen.
5. M5: clause I's baseline wording corrected.
6. M6(a): the re-flight harness check stated as not flight 1's H1. M6(b) carried as a condition of the re-flight's
   registration.
7. M8: T_oracle defined with `p` including the offset, clause (a) quoted, and the T_ref < 0 precondition added.
8. M9: scorer and bundle-arm code committed and independently checked against s4 before opening, with pinned hashes,
   a run-open versus read-open split, a non-overwritable committed manifest, and the run-once rule for the bundle arm.
9. M7 and m1-m10 addressed or answered in the registration.

Verdict: APPROVED WITH CONDITIONS
