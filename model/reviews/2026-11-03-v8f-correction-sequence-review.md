# Review: the v8f correction sequence (3 Nov 2026; before v8f r7's result exists)

**Verdict: CREDIBLE WITH CONDITIONS.** #1 and #2 stand on their own evidence. #3–#5 are the v8e6 shape with better safeguards.

Reviewer: claude/unspecified, independent. I opened nothing on seeds 42–46.

## 1. Each correction

| # | Rating | Why |
|---|---|---|
| 1 C4 etc. | **STANDS** | The KP-b flag predates v8f (31 Oct). C4's reversal check was re-run on the base at full size and held. v8f does not move EE1, EE3 or S1. Ledger wrongly says C4 was prompted by the triage; it was the value series. |
| 2 NW-h | **STANDS** | The base itself sits at ±.001 of 0, so the old test was a coin flip for every candidate. |
| 3 DC rows | **WEAK** | The band mismatch is independent and was found blind. But v8f fails under every band anyone has written: DC3 near under the old bands, DC4 under the blind review's re-stated band (.229 against ≤ .15). Only "no band" passes. David went beyond the reviewer, who re-stated DC1 and DC4 rather than dropping them. The ledger scopes –to `effective: v8f-r5`, yet r6 and r7 inherit them with no new decision. |
| 4 AT4 | **STANDS** as a target correction; weak as a test | The review was blind and would rule the same for any candidate. But the sign check barely bites: with mindset off, a seed still passes with p ≈ .78. And v8f moves AT4 away from its sourced value of about .2 (base .087, r5 .056). |
| 5 H match | **WOULD NOT HAVE BEEN MADE WITHOUT v8f** | Rule 3 exists only for v8f. Its replacement was sized on v8f's counted batches (32–41), against §10's rule that no statistic used in a correction is computed on the candidate. k = 2 was chosen knowing the largest observed shift was 1.2 SD. The review's own sign test (p ≈ .03) suggests a real cost away from H 42, which the new rule would let through. |

**Weakest: #5**, with #3 close behind.

## 2. Is this the v8e6 shape?

Seven rules have blocked v8f. Six were resolved by changing the rule: C4, KP-b, NW-h, DC3, AT4 and rule 3. One was resolved by changing the model (r3's zero arm).

Some changes did tighten things or go against v8f:
- the r(SC, pre) reliability conversion;
- the lock on the v8e6 rows;
- rule 3 itself;
- the step-1 amendment counting every calibration row;
- LC newly carried;
- the disconfirmed teacher-grade prediction, which honestly stopped r5.

None of these costs v8f a verdict that still stands. **Both tightenings that bit v8f (the step-1 amendment and rule 3) were later relaxed, by #3 and #5.**

The brief leaves out three items, all of which lean toward v8f:
- the failed "read grades" decision;
- G2_heavy put in doubt, which loosens G2's harm test (G2 blocked r6's H arms);
- P5 and PH taken out of the veto set.

The safeguards are real, and v8e6 lacked them: blind reviews, prospective application, fresh seeds, logged lead decisions.

## 3. A sceptical reader, if r7 is adopted

The reader's charge: "The same candidate ran three times. r7 is r6 with one rule changed. Each failure was followed by a relaxed rule, and the third run passed. That is seed-shopping with extra steps."

That is **fair for #3–#5**. r7 re-tests r6's candidate on fresh seeds alone, which PROCESS §10 "Re-tests" forbids.

It is **unfair about the model**. Calibration replicated 22/22 on two fresh batches, and the fitted H harmed no credited pattern either time.

## 4. Before r7 is read, in order

1. **Pool the adoption test.** Score r5, r6 and r7 together (seeds 32–46) under r7's frozen rules, as the single final test the re-test rule requires. Commit this before any 42–46 output is opened; r7 alone does not count.
2. **Print an informative counterfactual.** The current one is always NOT ADOPTED because of C4, so it says nothing. Print verdicts with #3, #4 and #5 each undone on its own, and all three undone together (#1 and #2 kept), plus DC under the re-stated bands. Commit it to the scorer before reading.
3. **Pre-state the label:** "ADOPTED, provisional: adoptable only under corrections #3–#5, made while this candidate was blocked; not independently confirmed."
4. **Confirm before building on it.** No mechanism builds on v8f until a confirmation batch passes on unspent seeds with nothing changed.
5. **Cap the redrafts.** No further v8f registration whose only change is a rule, target or harness. Any later v8f-prompted correction applies from the next candidate.
6. **Fix the record:**
   - David decides whether option 1 extends past r5;
   - correct;
   - add the three omitted items to the brief;
   - fix `dc_report`'s "32-36" docstring.
7. **Report AT4 fully, never deciding:** against the mindset-off arm, against the old band, and its shift from the base.
