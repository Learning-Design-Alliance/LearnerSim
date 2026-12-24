# DKT2 re-anchored gate (Amendment 2 section 4a): fresh independent review

13 Nov 2026. PROCESS 46, cross-family: google/gemini-4-argon through shared/llm.py (seed 20261113, temperature 0.2), blind of the agent's recommendation. Input: Amendment 2 section 4 and the proposed 4a as committed at an earlier commit, and the gate readings table (steps 3-4 not read). Prompt and driver: working copy dkt2/review/ (rev.py, prompt.txt).

Each "[withheld]" below stands for a reading of the rerun, or for which way it came out, and is withheld until the study is published. Nothing else in the replies is changed.

## Reply (verbatim)

VERDICT: ACCEPTABLE (contingent on two required clarifications before reading steps 3 and 4)

REASONS:
1. **Principled rationale for the anchor shift:** The purpose of a reproduction gate is to protect a rival model from a broken environment or defective harness, and to verify data integrity; when the authors' unmodified code on verified data (exact README row/learner/question counts) and unpinned upstream libraries [withheld], the published number is obsolete as an environmental check, making the authors' actual code execution the only valid anchor.
2. **Narrow and asymmetric scope:** The amendment strictly applies only when the authors' unmodified code misses above the $+\text{.010}$ band, explicitly preserving `HARNESS_FAIL` for any underperformance so a flawed setup can never be rescued.
3. **Preservation of all anti-leakage and fidelity checks:** Step 1 (Rule 5 label-leak test on the authors' path, which already passed) prevents upward deviation caused by target leakage, and the unrelaxed $\pm\text{.005}$ loop-equivalence bands (steps 3 and 4) ensure the benchmark's training loop remains strictly faithful to the authors' loop.
4. **Blinded registration:** Proposed section 4a is written and evaluated before the already-executed step 3 and 4 loop-equivalence outputs are read, preventing post-hoc adjustment of the $\pm\text{.005}$ equivalence tolerance.
5. **Ambiguity in the exact scalar anchor (Requires Change):** Because three readings of the authors' code now exist (fold 0 at [withheld], 5-fold R1 at [withheld], and 5-fold R2 at [withheld]), 4a must explicitly lock the exact numerical anchor ([withheld]) before steps 3 and 4 are unblinded, leaving zero degrees of freedom during evaluation.
6. **Contradiction on CPU vs. GPU execution routing (Requires Change):** Section 4 states that if step 3 (CPU) passes, counted fits run on CPU pods and GPU fits are held pending an decision, whereas the final paragraph of 4a ("What a pass allows") presupposes GPU execution for f2 and d2; this contradiction with and Section 4's routing rule must be resolved before reading the steps.

REQUIRED CHANGES (if any):
1. **Lock the exact numerical anchor in 4a ("The gate in that case"):** Replace the sentence *"The comparison is the gate pod's own run (in an earlier commit, RTX A5000): the authors' loop at their README command (dropout 0.2), the bench loops at lr 1e-3 and dropout 0.2, already run and not yet read when this text was committed."* with:
   > *"The anchor for steps 3 and 4 is strictly the gate pod's fold-0 reading of the authors' loop at their README command (dropout 0.2), **[withheld]** (in an earlier commit, RTX A5000; pass band **[withheld]**), compared against the bench loops on fold 0 at lr 1e-3 and dropout 0.2, already run and not yet read when this text was committed."*
2. **Resolve the CPU/GPU routing contradiction in 4a ("What a pass allows"):** Either restore Section 4's routing priority or explicitly register the exception by replacing the first sentence of **"What a pass allows"** with one of the following before unblinding:
   * *Option A (Preserve Section 4 routing):* *"Following Section 4, if step 3 (CPU) passes, f2 (bridge06, F1 at 25%) and d2 (half A) for DKT2 run on CPU pods with the vanilla cell; if only step 4 (GPU) passes, counted fits remain held until a separate decision on allows GPU pods."*
   * *Option B (Explicitly supersede in this amendment):* *"This amendment expressly grants the exception for DKT2: if step 4 passes (or if step 3 passes and GPU routing is elected for runtime feasibility), f2 (bridge06, F1 at 25%) and d2 (half A) for DKT2 run on one GPU type under settings, on Amendment 2's own spend line."*
## Disposition

Both required changes taken in the reviewer's wording, adjusted only for a fact the reviewer could not know: gate pod 1's per-row predictions stayed on that pod, which was ended, so the anchor cannot be its fold-0 reading on the common rows. Change 1 is therefore taken as: the anchor is the authors' fold-0 loop re-run once on one new pod (same code, same GPU type as gate pod 1 where stock allows), its AUC on the common rows, computed in the same process as the bench loops' and fixed before they are read. Change 2: option B (already decided GPU pods for f2 and d2).

## Re-review of the training-matched step, 13 Nov 2026

openai/gpt-6-sol (OpenAI, a different family from the author and from the first reviewer) through shared/llm.py, seed 20261114, the changed paragraph only (working copy dkt2/review/rev2.py, prompt2.txt).

### Reply (verbatim)

VERDICT: NOT ACCEPTABLE

REASONS:
1. Matching test rows does not establish matching predictions: the benchmark uses each test learner’s whole history, but the paragraph does not say whether the authors’ anchor used the same history and windowing.
2. The pass rule is underspecified for CPU and GPU: it gives one anchor without saying which configuration it applies to or whether both must pass.
3. “Before the run” is asserted, not established by the paragraph’s date and identifiers.

REQUIRED CHANGES:
1. Specify identical evaluation inputs, target rows, metric, and window aggregation for the benchmark and anchor—or provide a separately locked anchor for the benchmark’s evaluation protocol.
2. State the anchor and pass rule for each registered CPU/GPU configuration.
3. Identify the pre-run lock record for these rules and anchors.
### Disposition

All three taken: (1) the evaluation inputs are made identical (each test learner's last 200 interactions as one window, every row but its first, pooled AUC); (2) the one anchor ([withheld]) applies to CPU and GPU, either passing passes (section 4), both reported; (3) the lock record is named (the commit of the text and prior addendum 3). No further review: the changes follow the reviewer's own requirements.
