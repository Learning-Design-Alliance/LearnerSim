# Cross-model adversarial review: calibration-uncertainty-design-fresh

Reviewer: google/gemini-4-argon (asked for google/gemini-4-argon), provider Google, ; excerpts: CALIBRATION-UNCERTAINTY-DESIGN.md, UNCERTAINTY-DESIGN.md:127-205.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.
Bears on: calibration-history-matching; PROCESS 46
(adversary.py's prompt; called through a working copy wrapper with max_tokens 16000 through shared.llm)

VERDICT: BLOCKING (2)

### 1. Unstated structural assumptions and what they rule out
- **Constant simulator variance across parameter space in the floor (Section 8.2, 8.6):** Synthetic evidence draws noise $e_k \sim N(0, V_k)$, and Step 6 plants shifts scaled only by $\sqrt{V_k}$. This assumes simulator seed variance ($V_{\text{seed}}$) and emulator error ($V_{\text{em}}$) do not explode away from $\theta^*$. *Rules out:* Heteroskedastic regimes where a bad constant $c$ induces chaotic learner behaviour, spiking $V_{\text{seed},k}(\theta)$ and artificially depressing $I_k(\theta)$ below 3.
- **Unimodal, convex plausibility regions (Section 6, condition ii; Section 8.3):** Measuring identification via whether a 1D marginal covers $<50\%$ of the box (likely via `max - min` of retained points) assumes the non-implausible region is a single connected interval. *Rules out:* Bimodal compensation (e.g., high `V8E2_A` + low `V8E2_TAU` vs. low `V8E2_A` + high `V8E2_TAU`), where two small, disjoint valid clusters at $0.1$ and $0.9$ span $80\%$ of the box range and fail the $<50\%$ gate despite tight local identification.
- **Symmetric, additive Gaussian errors on raw/logit scales (Section 3, Section 4):** Implausibility $I_k = |z_k - f_k|/\sqrt{V_{\text{total},k}}$ treats skewness in correlation ($r$) and ratio distributions as negligible. *Rules out:* High-correlation targets ($r > 0.7$) where sampling distributions are heavily skewed without a Fisher-$z$ transform, causing asymmetric false exclusions.

### 2. Mathematical restrictions on representation
- **Variance components are strictly non-identifiable (Section 3, Section 8):** $V_{\text{total},k} = V_k + V_{\text{disc},k} + V_{\text{em},k} + V_{\text{seed},k}/n$. Only their sum enters $I_k$. Any reallocation among $V_{\text{transport}}$, $V_{\text{hetero}}$, and $V_{\text{disc}}$ preserves $I_k$ identically. These terms are fixed by construction/judgement, never learned.
- **First-order Delta method breakdown near boundaries (Section 3):** Carrying raw transport uncertainty $sd_T = 0.877 \times \text{hi}$ to the logit scale via $sd_{T,\text{logit}} = sd_T / (p_c(1 - p_c))$ linearises $\text{logit}(p)$ around $p_c$. At $p_c = 0.035$ (`G2_share`), $1/(p_c(1-p_c)) \approx 29.6$, exploding $sd_{T,\text{logit}}$ to $1.63$ and mapping the $I=3$ upper bound to $0.77$. The functional form destroys upper-tail sensitivity because a symmetric interval in logit space maps to a wildly skewed raw interval when the variance is large.
- **Rank-1 / diagonal covariance restriction (Section 4):** Using $\max_k I_k \le 3$ restricts the precision matrix of the test statistic to be purely diagonal ($L_\infty$ norm). Coherent multi-row shifts in the null space of the box corners cannot be rejected.

### 3. Tests/statistics that pass for the wrong reason or cannot fail
- **BLOCKING 1 — Step 4 of the detection floor omits emulator error and under-tests history matching (Section 8.4):** Step 4 tests whether a $\pm 1/4$ box move in $c$ is ruled out by running the moved setting *directly* on seeds 0–2 and asserting: *"Their simulated outputs are the means compared, so emulator error is inside the test... using the direct-run means and seed variances."* This is false. In history matching (Section 6), waves rule out the 200,000 sampled settings using the *emulator*, where the denominator includes $V_{\text{em},k}$ (or skips the row entirely if $R^2 < 0.7$). By evaluating Step 4 on direct runs ($V_{\text{em},k} = 0$, no $R^2 < 0.7$ dropouts), Step 4 has a smaller denominator and more active rows than the actual history match. Step 4 can pass while the emulator-based history match fails to rule out the exact same $\pm 1/4$ move!
- **BLOCKING 2 — Untrusted emulators coupled with confirmation passing on a majority of points (Section 3, Section 6 condition iii):** Section 3 states that a row with emulator $R^2 < 0.7$ cannot rule a setting OUT in a wave, claiming *"no adopted setting escapes the row"* because confirmation runs settings directly. However, Section 6 (iii) passes a constant if confirmation keeps $\max I \le 3$ at *"3 or more of the 5 points"*. And Section 8.3 computes the $<50\%$ marginal recovery over the *wave's* region, where untrusted rows are turned off! Furthermore, up to 2 of the 5 confirmation points can fail $\max I \le 3$ on the direct runs and the constant is *still* declared "refitted".
- **Step 6 scorer floor ignores $V_{\text{disc}}$ and $V_{\text{seed}}$ in its planted shift scale (Section 8.6):** The planted shift is $\delta \sqrt{V_k}$, while the scorer denominator is $\sqrt{V_k + V_{\text{disc},k} + V_{\text{seed},k}/5}$. For an on-age row with a tight CI ($V_k \ll V_{\text{disc},k} + V_{\text{seed},k}/5$), a shift of $4\sqrt{V_k}$ will yield $I_k \ll 3$, causing Step 6 to fail for tight targets or pass only on noisy targets.

### 4. Single most important change and evidence to settle it
- **Change:** In Section 8.4 (Step 4), evaluate the $\pm 1/4$ shifted points through the *fitted wave emulators* (including $V_{\text{em},k}$ and dropping rows with $R^2 < 0.7$, exactly as the wave does), in addition to direct runs; and in Section 6 (iii), require 5/5 confirmation points (or score only the passing subset) before adopting.
- **Evidence to settle it:** Compare the Step 4 rule-out rate of $\theta^* \pm \frac{1}{4}\text{box}_c$ using direct runs ($V_{\text{em}}=0$) versus emulator predictions (with $V_{\text{em}}$ and $R^2 < 0.7$ masking) across the 11 constants. If any constant passes under direct runs but fails under the emulator, the current floor gives a false pass.

### 5. Separability of rivals on proposed data
- **No rival mechanisms are separated here.** Calibration is restricted to the descriptive tier (`role: tuned`, Section 2.1; `UNCERTAINTY-DESIGN` 7.1). As Section 8 admits under *Analysis alternatives*, the variance decompositions ($V_{\text{transport}}$, $V_{\text{disc}}$, $V_{\text{hetero}}$) enter only through their sum $V_{\text{total},k}$ and predict the exact same $I_k$. Furthermore, constants whose sole identifying rows are contested (`V8F_BI`, `V8F_BV`, `V8F_PHI_S`) or un-sourced (`V8E2_PSI` on `DC4_near_minus_far_latent`) predict flat implausibility profiles across their boxes and cannot be separated from alternative parameter values on the scored corpus.

---

### Answers to Authors' Questions (A–D)

**A. Evidence vs. Judgement labelling (NOT BLOCKING):**
- *Row entry (Sec 2):* Rule-based from `UNCERTAINTY-DESIGN` 7.2 and. Justified.
- *Variance terms (Sec 3):* `interval_contains`, sampling, reliability, `source_spread` (Sec 7b), and `V_transport` (from 5 r-type and 2 d-type sources in 7.2) are evidence-backed. Construct ID ($\times 4$), `V_hetero` defaults ($0.01, 0.04, 0$), `V_em` floor ($0.25 \times \text{MSE}$), and `V_disc` defaults ($0.05, 0.10, 20\%$) are judgements and **explicitly labelled as stated judgements** with sensitivity checks at $0\times$ and $2\times$.
- *Logit rule & transport (Sec 3):* Empirical logit is a rule; delta-method transport ($sd_T / (p_c(1-p_c))$) is **explicitly labelled a stated judgement**, checked against the ratio reading ($2.10$).
- *Implausibility, cut, coherent-misfit flag (Sec 4):* Cut of $\max(3, \text{synthetic } .05)$ and soft direction rows follow 7.3 and review fixes; the $.01$ chi-square threshold and $\rho \in \{.3, .6\}$ are unlabelled conventions/judgements, though described as sensitivities.
- *score.py & history.py changes (Sec 5):* Engineering enforcement of the rules.
- *Refit conditions & floor (Sec 6, 8):* Thresholds ($<50\%$ box, $\ge 3/5$ confirmation, $\ge 90\%$ retention, $\ge 80\%$ rule-out at $\pm 1/4$ box, $\delta=4$) are methodological judgements. They are pre-stated, though not explicitly called "judgements" in the text.

**B. Unstated changes to what a calibration PASS means (NOT BLOCKING):**
- Compared with *"every row in band"*: Clearly stated. Calibration moves from hard bands to $\max_k I_k \le 3$ (with frozen cut $\ge 3$), drops 6 contested rows and restated `DC4`, widens off-age rows, and moves 4 bounded shares to the logit scale (where $I \le 3$ admits up to $0.77$ raw share). Section 9 explicitly voids past "calibration replicated" meanings.
- Compared with *`UNCERTAINTY-DESIGN` 7–7.2*: Two changes occur, both explicitly stated: (1) amends 7.2 for the 4 bounded share rows by moving them and their transport term to the logit scale; (2) the cut of 3 in 7.3 can rise above 3 if the independent synthetic false-exclusion rate exceeds $.05$ (Sec 4).

**C. Detection floor validity and pass-by-construction (BLOCKING — see Section 3 above):**
- Testing at 3 planted truths ($\theta^*_1, \theta^*_2, \theta^*_3$) with other constants free fixes the single-point blindness.
- Step 5 (negative control) notes its direct runs are identical by construction and properly tests the emulator's marginal instead.
- Step 6 fixes the fixed-denominator flaw via 252 5v5 seed splits, though scaling the shift by $\sqrt{V_k}$ instead of $\sqrt{V_k + V_{\text{disc},k}}$ mismatches the denominator.
- **However (BLOCKING 1):** Step 4 tests wrong constants on *direct runs* rather than the *emulator* used in history matching. It fails to test whether the wave's emulator can detect the wrong constant.

**D. Does the final text answer the five re-check items? (NOT BLOCKING):**
- *Only one planted truth:* **Yes** (Sec 8.1 adds 3 maximin planted truths).
- *Correlated null assumed:* **Yes** (Sec 4 & 8.2 set a single $.05$ cut under independence and report $\rho = .3, .6$ alongside every verdict, flagging constants that fail at $\rho=.6$).
- *DC4 scored on a hull of two estimands:* **Yes** (Sec 7a maps the restated readout to `DC4_near_minus_far_latent` as `not-scored`, leaving `V8E2_PSI` as judgement).
- *$V_{\text{em}}$ clipping to zero:* **Yes** (Sec 3 floors $V_{\text{em},k}$ at $0.25 \times \text{MSE}_{\text{heldout},k}$ and reports the uncorrected alternative).
- *No check of analysis alternatives:* **Yes** (Sec 8 final paragraph mandates reporting verdicts across all 5 analysis axes).
