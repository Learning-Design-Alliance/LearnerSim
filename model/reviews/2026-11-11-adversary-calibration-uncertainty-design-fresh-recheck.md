# Cross-model adversarial review: calibration-uncertainty-design-fresh-recheck

Reviewer: google/gemini-4-argon (asked for google/gemini-4-argon), provider Google, ; excerpts: CALIBRATION-UNCERTAINTY-DESIGN.md, UNCERTAINTY-DESIGN.md:127-205, reviews/2026-11-11-adversary-calibration-uncertainty-design-fresh.md.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.
Bears on: calibration-history-matching; PROCESS 46
(adversary.py's prompt; called through a working copy wrapper with max_tokens 16000 through shared.llm)

VERDICT: NO BLOCKING

### Status of the Two BLOCKING Findings

**1. BLOCKING 1 (Floor step 4 under-tested the history match by evaluating wrong-value moves only on direct runs): RESOLVED.**
- *Citation:* Section 8, Step 4 ("A wrong value of c alone is ruled out").
- *Verification:* The text now requires that the $\pm 1/4$ box counterfactual settings are run directly on seeds 0–2 *"and each is ALSO evaluated through the fitted wave emulators, exactly as the wave does: emulator mean, V_em,k in the denominator, and rows whose emulator is untrusted not ruling it out."* Passing requires $\ge 80\%$ rule-out across the 200 draws *"on BOTH routes, the direct-run means and seed variances, and the emulator route."* Constants that pass only on direct runs are explicitly reported as *"identifiable by the simulator, not by this wave's emulators"* and are not called refitted. This completely closes the loophole where emulator variance ($V_{\text{em},k}$) or untrusted-emulator masking ($R^2 < 0.7$) could blind the history match while the direct-run floor passed.

**2. BLOCKING 2 (Untrusted emulators coupled with confirmation passing on 3 of 5 points): RESOLVED.**
- *Citation:* Section 6, condition (iii) and the paragraph immediately following it.
- *Verification:* Condition (iii) now mandates that the full-size confirmation ($N=1500$, seeds 20–22, 5 points spread over the region) *"keeps max I <= 3 at all 5 points"*, and if any point fails, it is reported and *"the constant stays judgement."* Regarding the second half of the finding (that untrusted emulators are turned off when computing the wave region for condition (ii) and Section 8 Step 3), the text accurately notes that turning off an untrusted row in the wave *"can only widen c's marginal: condition (ii) is conservative for such rows, never lenient, and condition (iii)'s direct full-size runs score every row, trusted or not."* Because a wider marginal makes it harder—not easier—to pass the $<50\%$ box-coverage threshold, and all 5 confirmation points must now pass direct evaluation across all scored rows, no constant can be falsely declared refitted due to an untrusted emulator.

---

### Evaluation of Post-Review Changes

None of the changes introduced after the review create a new BLOCKING flaw or silently alter the meaning of a calibration pass:

1. **Section 8, Step 3 (20-bin occupancy measure for marginal coverage):**
   - *Assessment:* Defining "covers $< 50\%$ of $c$'s box" (used in both Section 8 Step 3 and Section 6 condition ii) as *"the share of 20 equal bins of c's box holding at least 1% of the retained settings, not as max minus min"* cleanly resolves the convexity/unimodality assumption. Disjoint valid clusters (e.g., bimodal trade-offs) are measured by their actual volume share rather than their bounding span. Requiring $\ge 1\%$ of retained settings per bin prevents single stray points from inflating coverage, and because $1\% \times 20 = 20\% < 100\%$, at least 10 bins could mathematically exceed the threshold if the distribution is flat (confirming the negative control in Step 5 can still pass). No flaw introduced.

2. **Section 8, Step 4 (Dual-route evaluation):**
   - *Assessment:* Requiring both the simulator and the emulator to rule out $\pm 1/4$ box moves strictly strengthens the gate and properly separates simulator identifiability from emulator fidelity without altering what a calibration pass means.

3. **Section 8, Step 6 (Scorer floor shift scaled by the scorer's denominator):**
   - *Assessment:* Scaling the planted shift as $\delta \times \sqrt{V_k + V_{\text{disc},k} + \bar{V}_{\text{seed},k} / 5}$ (with $\bar{V}_{\text{seed},k}$ fixed across the 10 seeds per row, while each 5v5 split uses its own candidate mean and candidate seed variance) fixes the denominator mismatch for tight, on-age rows where $V_{\text{disc},k}$ dominates $V_k$. Because the candidate sample mean and candidate sample variance vary across the 252 splits, the test is not true by construction, and reporting the shift in $\sqrt{V_k}$ units alongside preserves transparency.

4. **Section 6, Condition (iii) and following paragraph (5/5 confirmation points and untrusted emulator monotonicity):**
   - *Assessment:* Tightening 3/5 to 5/5 removes tolerance for full-size failures inside the retained region. The explanation of monotonicity under dropped constraints is mathematically sound.

5. **Labelling of judgements (Section 8, second paragraph after Step 6):**
   - *Assessment:* Explicitly labelling the floor's operational thresholds ($90\%$ retention/containment, $50\%$ coverage, $80\%$ rule-out, $1/4$-box move, $\delta=4$, 20 bins), the coherent-misfit $.01$ chi-square threshold, and the $\rho \in \{.3, .6\}$ correlations as *"stated judgements, fixed before any run"* ensures full accounting of methodological assumptions.
