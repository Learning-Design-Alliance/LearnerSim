# Review: flight 2 registration (`retention-weeks`, Algebra I 2006-07 half B), DRAFT of 7 Nov 2026

Independent review, 7 Nov 2026, by a fresh reviewer with no part in the drafting (PROCESS 36). It follows the format and
standard of `reviews/2026-11-06-reflight-registration-review.md`.

**Prior first.** My probabilities for the verdict were committed before I read the draft past its first 40 lines:
`out/ledger/prior-flight2-review-1107.json` (APPROVED .05, WITH CONDITIONS .70, NOT APPROVED .25). The auto-commit took
the file into before my own commit ran. It was still committed before I read the draft in detail. Before
writing the prior I had also read the last discovery entry, which lists the five gaps the drafting found. The prior
file says so.

**What I read:**
- the draft `reviews/2026-11-07-flight2-registration-DRAFT.md`, all of it;
- the re-flight review (for format);
- decisions -;
- `flight.yaml`: `retention-weeks`, its computed block and its blocker list;
- the five audits the draft cites;
- `out/reflight-halfb-structure-algebra0607.json`;
- the `harness` block of `out/reflight-RESULT.json`;
- PLAYBOOK §4, §5d and §5e;
- `flight1_bridge06.py`: `planted_world`, `job_floor_world`, `job_floor_est`, `retention_on`, `retention_steps`,
  `floor`;
- flight 1's README C1;
- QUEUE's efficiency plan (item 4);
- `BRIEF-TEMPLATE.md` and `reviews/REVIEWER-BRIEF.md`;
- the git order of an earlier commit (priors) and (draft).

I read the draft's priors file only after writing my own assessment.

**What I did not open:** any half-B outcome field or file beyond the structure JSON; any untouched KDD file; ASSISTments
2012; `out/sealed/`; anything under the programme's private research folder. Wiki: no search, because no published band or source number is checked
here.

## Summary

The draft is careful, and it carries the re-flight's rules over faithfully:
- the harness (H0, H2 ≥ .027, H3 ≤ 1%), C7, run-once, the seal and no-read rule, the crash-fix path, and the code check
  as a gate (every condition the re-flight review set is kept);
- flight 1's retention rule, unchanged in its code and order;
- the floor v3 rule exactly as amended it.

Two design moves are sound and worth keeping:
- **The floor runs before RUN-OPEN on an outcome-free structure cache,** so a floor failure leaves half B unspent. Half A
  dropped 0 rows at H3, so the in-flight re-run path is near-moot.
- **The draft refuses to change the retention rule after seeing half A's all-rows T.**

I found no blocking problem. The majors fall into three groups:
1. **Whether the flight may open at all is not this draft's call** (M1). PLAYBOOK rig 4 requires CAN FLY and a 3b pass
   for the flight's subsystems. Flight 2 reads BLOCKED BY 4, and one of its blockers is its own instrument.
2. **What a verdict would mean.** The floor allows an instrument offset about as large as the judged CI's half-width
   (M2). The pooled statistic gives gaps past 28 days about 15% of the weight, and no planted check shows what it can see
   there (M3).
3. **Two things are left to be decided after the reading or are not disclosed.** What a half-B next-answers failure does
   to flight 1 is left open (M4). The E3 values on half A that were known when chose the statistic are not all
   disclosed (M5).

## Findings

### Blocking

None.

### Major

**M1. The scope gate (G10) cannot be met by agents, and the draft omits rig 4's second entry condition.**
- **The rule.** PLAYBOOK §5e, rig 4: a flight enters only when "no needed subsystem is BLOCKING, each is READY or
  CLEARED-FLAGGED, and 3b passed for them".
- **The current state.** `flight.yaml` computed: BLOCKED BY 4 (memory, misconceptions, help, motivation), with **12**
  blocking items (s4.8 and Q1 say 13; see m2).
- **Rule 1, BLOCKING subsystems.** was a delegated scope call on four named flags only. It does not cover the four
  BLOCKING subsystems. Memory is the subject of this flight: memory-forgetting, spacing, lesson-attachment and
  summer-break have no isolated test passed. Flying past it is "skipping upward" in §5e's sense, and only David can waive
  that.
- **Blocker 2 is the flight's own instrument.** `flight1-retention-stat` is REGISTERED, at harness level, and it can only
  move on through this flight. The retention-blocker audit's point (§1, §3 move 1) applies here again: as the rule
  stands, flight 2 is blocked by its own endpoint.
- **Rule 2, the 3b pass.** The draft never says which rig-3b pre-flight covers flight 2's subsystems and proxies. Pre-flight 2's GO
  covered the bundle for flight 1's proxies. Flight 2's proxies add P9_testing and KPg_gap, and G8 shows they have no spread run yet.

*Fix:*
1. Keep G10 as a RUN-OPEN condition, with the decision record named in it.
2. Add to G10 the 3b clause: name the pre-flight result that covers flight 2's subsystems and proxies, or state that
   none does and put that in the same decision for David.
3. Send David one scope note with the options:
   - (a) fly with the four BLOCKING subsystems named and disclosed in `flags_flown`;
   - (b) cut misconceptions, help and motivation from the cone (`cuts_status` is "proposed, hand-declared; David can
     change them") and fly memory flagged;
   - (c) hold flight 2 until memory's rig-1 tests rerun.
4. Add a readiness-rule question to the same note: an item whose only clearance is this flight's endpoint
   (`flight1-retention-stat`) should not block this flight.

**M2. The floor's centring tolerance is as wide as the judged CI's half-width, so a FAIL can be made by the instrument.**
The judged rule needs E3's CI to cover 0 on both sets. On half A the all-rows CI half-width was
(-.0049 - -.0169)/2 = .0060. Half B has about 1.12 times the rows, and the all-returns selection about 1.17 times the
gap rows (101,132 against 89,259 kept on half A). So expect a half-width of about .005 and a bootstrap SE of about
.0026.

The floor passes an instrument whose null pooled mean lies anywhere within ±.005. E3's family clause allows ±.0025 of
systematic part. An E3 that captured forgetting exactly, read through an instrument offset of -.004, would have its CI
exclude 0 with probability about P(|Z - 1.5| > 1.96), roughly .32. Half A's three E3 nulls read -.0006, -.0050 and
-.0010 (mean -.0022), so an offset of that size is plausible.

The draft prints the bias-corrected T, but nothing ties it to the verdict string. A reader of
`FLIGHT 2: RETENTION FAILED: MISSES ...` cannot tell an E3 miss from a floor-sized offset.

*Fix (a disclosure, decided now; the judged rule stays as flight 1's):*
- Whenever E3's bias-corrected CI, corrected with its own 20 nulls (s4.2), gives a different reading word from the
  judged CI on a judged set, append ` (E3 BIAS-CORRECTED <set>: <reading>, T <v> [<lo>, <hi>])` to the retention and
  flight strings.
- State in s4.3 that ±.005 is about one judged half-width, so a pass of the floor does not make a FAIL of size
  below about .005 attributable to E3.
- Add the prior for the suffix appearing, as a separate dated line marked "after review".

**M3. The pooled statistic weights gaps past 28 days at about 15%, and no planted check shows what it can see there.**
- **The arithmetic.** On spent half A, the row-weighted mean of phi .3's per-bin reads is -.097, against the pooled
  -.102. So the pooled T is close to a row-weighted average of the bins, and the 28-56 and 56+ bins carry .147 of the
  weight.
- **What the rule can see.** A miss of m confined to gaps of 28 days or more moves the pooled T by about .147 m. Under
  the "covers 0" clause, that fails a centred E3 at about 50% power once m is about -.035, and reliably by about -.05.
  The ±.03 band alone would need m below about -.20.
- **Two consequences.** The "covers 0" clause, which Q4 asks about dropping, is what gives the flight any sensitivity
  past 28 days. And the endpoint is mostly flight 1's 1-28 day question on more rows.
- **What is missing.** These figures are arithmetic, not a planted floor (CLAUDE.md: plant the effect first). A
  `FLIGHT 2: RETENTION PASSED` would set `retention-weeks` to flown-passed, under the name "retention over weeks to a
  term".

*Fix:*
1. Add to the pre-RUN-OPEN Best-LR floor on half B's structure a report-only planted line **L**: phi .3 applied only to
   gaps of 28 days or more, three new seeds fixed now. Print its pooled T and CI, and the share of its truth recovered.
   It costs about 20 core-minutes. It is report-only, so it cannot leave half B unspent.
2. Word any PASS as "retention over returns of 1 day or more, pooled (about 85% of gap rows under 28 days)". Give the
   L line's detectable long-gap miss beside it, and never write "retention to a term" without the per-bin report.
3. Put the same wording in the status note `flight.yaml` gets on `flown-passed`.

**M4. What a half-B next-answers failure means for flight 1 is left to be decided after the reading.** s4.7 and Q5
say "the main session records a decision". That is a consequence chosen after the outcome. *Fix:* write the rule into
s4.7 now:
- N1-N3 and F1/F2 on half B never change flight 1's recorded status (stands as registered).
- A failure is recorded in `flight.yaml`'s flight-1 block as `replication on half B: FAIL: <clauses>`, and it opens a
  triage item on the failing clause with a fresh-eyes audit first (PROCESS 28).
- A pass is recorded as `replication on half B: PASS`.

**M5. The disclosure does not list every half-A E3 value that was known when the judged statistic was chosen.** The header
gives T(U) and T(all rows) on the 1-28 day pairing. chose the pooled all-returns statistic over judged bins with
more than that in view:
- the retention-blocker audit's E3 residuals on half A by gap bin, out to 56+ days (no miss growing with the gap);
- the flat dose on five folds;
- the relearning table;
- the three E3 nulls (s5.2 uses them, the header does not list them).

The priors file lists most of these (`known_before`). The draft's own statement does not. The draft's line "No threshold
here was chosen with it in view" is true of thresholds. It is not shown for the choice of row selection.

As far as I can tell, the direction of any bias is unclear: the residual table suggests E3 would pass the long bins as
well. But the record should say what was known. *Fix:* extend the header's disclosure to the priors file's
`known_before` list. Add: "chose the pooled statistic with E3's half-A residual by gap bin (retention-blocker §2)
known; E3's all-returns T on half A has never been computed (prep §5)."

### Minor

**m1. The separation clause cannot fire.** In `flight1_bridge06.retention_steps`, step 2 returns unless Best-LR's CI is
wholly below 0, and step 3 needs that CI to cover 0. Flight 1, the re-flight and this draft all carry this, and no
earlier review caught it. Nothing is unguarded: the paired E3 - Best-LR CI above 0 is the working separation test.
*Fix:* say in s4.2 that step 3 is unreachable after step 2 and kept only so that flight 1's function is called
unchanged. Set its prior to 1 given the corpus clause. Do not change the code.

**m2. Stale count.** made `flight2-relearning` report-only with no mechanism link, and the computed block now reads
12 blocking items. s4.8 and Q1 say 13, and Q1's "ledger inconsistency" is already resolved. *Fix:* update both.

**m3. Times.**
- s11 says "~18:10 UTC", and the priors file's `written_at_utc` is 18:10Z. But the priors commit is 16:59:58 UTC and the
  draft commit 17:04:51 UTC. The order is right; the clock is not.
- The header's " in an earlier commit" is correct.

*Fix:* correct both times to the commit times. Do not rewrite the priors file: add a note in s11 instead.

**m4. G1's brief does not match the brief this review was given.** G1 says the reviewer gets no ledger, no decision ids
and no traces. This review was given decisions -and the five audits, by design. *Fix:* amend G1 to
describe the brief actually used, and its DO NOT READ list.

**m5. E3's null worlds keep the real help column.** `planted_world` replaces y only. E3 reads `df.help`, which is built
from the real Correct First Attempt, Incorrects and Hints. So in the null worlds, help is unrelated to the planted y, and
E3's null rule cannot see an offset that comes from how E3 uses help. Q4 suspects that offset is what moves all rows.
*Fix:* state this limit in s4.3b, beside the E3 SD-ratio note.

**m6. The floor's Best-LR fits use C = 1. The real Best-LR picks C from {.1, 1, 10}.** This is carried from flight 1.
*Fix:* print the chosen C per fold in the result. If any fold chose a value other than 1, say so beside the floor
string.

**m7. U is judged, but its floor is report-only.** This is carried from flight 1 (C3) and is acceptable. *Fix:* print
the in-flight U floor's N-centring result beside the U reading. If it fails, append ` (U FLOOR: <clauses> FAIL, report
only)`.

**m8. s4.3a's "strict subset" wording.** A row dropped at H3 can change the opportunity count and the gap of the rows
that remain, so the run cache's arrays are not just a subset. The rebuild rule already handles this. *Fix:* say
"differs" and keep the byte-equality check for the no-drop case.

**m9. Fitting on half B's structure goes beyond what named.** allows half B's structure to be "counted" from
non-outcome fields. Fitting 23 Best-LR worlds on that structure reads no outcome, but it is more than a count. *Fix:* in
s3, state that the floor reads only the six guarded fields (guard, asserted in `flight2_floor.py`), and record it
in the decision line as within.

**m10. Bin edges (Q9).** *Fix:* use [lo, hi) for flight 2's per-bin report. Keep the re-flight's 28.0001 edge in
`--selftest-reflight`, so the self-test still reproduces the re-flight's record.

**m11. The prediction against the priors.** s5.1 predicts PASS, and the priors give PASS .13. That is coherent as the
model's claim against the author's expectation, but it reads oddly. *Fix:* label s5.1's prediction as "what the bundle
claims". The priors are the author's probabilities.

**Priors.**
- **Arithmetic.** I checked them after writing my own assessment. The flight strings sum to 1.00. The chain is
  consistent: .80 x .94 x .95 x .18 = .13 for NOT READ (E3), against .12 stated; the band joint about .22 of .59 gives
  .13 for PASS.
- **Complete,** except for the suffixes M2 and M3 add, and the G6/G7 priors, which are owed in their own files.
- **The disclosure** the priors carry is fuller than the draft's header (M5).

## Answers to the draft's open questions

1. **Approving while the flight is BLOCKING (Q1).** Yes: approval of the design is separable from scope, and G10 is a
   RUN-OPEN condition. Flying past BLOCKING subsystems is **for David**, and so is the missing 3b clause (M1). 
   delegation does not extend to it. The `flight2-relearning` inconsistency is already fixed by (m2).
2. **The floor before RUN-OPEN (Q2).** Sound. The floor uses outcome-free columns and the same row build. Half A dropped
   0 rows at H3, so the structure cache will very likely equal the run cache. Keep the re-run rule after an H3 drop, with
   m8's rewording. Its failure string `RETENTION NOT READ: FLOOR` is right.
3. **E3's null rule (Q3).** Keep the v3 form on all 20 nulls. The 10 plain nulls alone would drop the misspecified
   families, which are where a model's misfit shows. Do not return to the re-flight's rule: its 14-16%
   false-fail rate is known. Keep the SD ratio report-only, since it has never been measured for E3. Accept the cost: it
   is the only E3 instrument check. Add m5's limit.
4. **"Covers 0" on all rows (Q4).** **Keep flight 1's rule unchanged, both sets judged.** Half A's all-rows -.0109
   [-.0169, -.0049] is known, so any loosening now would be chosen after a spent-data value in the direction that raises
   the pass probability. That is the forbidden direction, and keeping the rule is right. The rule also gives the
   statistic its only sensitivity past 28 days (M3). Add M2's disclosure, so that a FAIL from a floor-sized offset can be
   read as one.
5. **Next answers on half B (Q5).** Decide now (M4). Flight 1's status never changes on this reading. A failure is
   recorded as a failed replication, and it opens a triage item.
6. **Untested flags' spreads (Q6).** They are the right disclosure: they concern simulator proxies, not the real-data T.
   Print KPg_gap's DEPENDS with "(hazy clause, report only)". **No suffix**: the priors put a DEPENDS at .90, so a suffix
   would carry no information. Keep G8 as a RUN-OPEN condition, and state that a DEPENDS does not block.
7. **Reading words (Q7).** Rename at the end, the same way FLIGHT 1 is renamed to FLIGHT 2, with the map fixed now:
   - `MISSES SHORT-GAP FORGETTING` becomes `MISSES FORGETTING OVER RETURNS`;
   - `NO SHORT-GAP CONTRAST DETECTED` becomes `NO RETURN-GAP CONTRAST DETECTED`;
   - `OVER-PREDICTS FORGETTING` is unchanged.

   `--selftest-flight1` checks the strings before the rename, and a second self-test checks the map.
8. **The weight of long gaps (Q8).** Not on its own. The pooled T answers mostly the 1-28 day question. Only the "covers
   0" clause gives it some reach past 28 days, at about m ≈ -.04 by arithmetic. Add the planted L line and the wording
   of M3.
9. **Bin edges (Q9).** Confirm [lo, hi) for flight 2's report, with the re-flight's edge kept in its self-test (m10). The
   judged statistic has no bin edge, so this decides nothing.
10. **Folds within half B (Q10).** Confirm. Adding half A's learners would change the training population from the
    re-flight's design and from the floor worlds, which are built on half B alone. It would also mix a spent corpus
    into a held-out fit.
11. **The rehearsal bank (Q11).** David's rule says "any choice made on one spent corpus must hold on the others". The
    E3 null rule's v3 form is such a choice, and it has never been rehearsed. Run G6 on assist17 as well, on the 10
    plain nulls at least, with predictions first. If that is too costly to schedule, the cut is a cost call for the main
    session, not a scope call for David. G7 (Best-LR on assist17) is required as written.

## Conditions

Each condition is met by a commit before RUN-OPEN, listed on the registration's `Review conditions met:` line.

1. **M1:** G10 names the decision record, from David or delegated by him. It covers the four BLOCKING subsystems, the
   3b pass for flight 2's subsystems and proxies (or its waiver), and the self-blocking `flight1-retention-stat`. Until
   that decision exists, RUN-OPEN refuses.
2. **M2:** the E3 bias-corrected disclosure suffix, in s4.2 and s6 and in `score_flight2.py`, with the self-test
   covering it.
3. **M3:** the report-only long-gap planted line L, in the pre-RUN-OPEN floor (seeds fixed in the registration), and
   the PASS wording in s6 and in the `flight.yaml` status note.
4. **M4:** the rule for a half-B next-answers result, in s4.7.
5. **M5:** the header's disclosure completed as stated.

The minors are expected in the same revision, but they are not conditions. If any condition changes a file in
`flight2.PINNED`, the code check (G2) and the full-path rehearsal (G5) run at the final pins.

Verdict: APPROVED WITH CONDITIONS
Conditions: 5
