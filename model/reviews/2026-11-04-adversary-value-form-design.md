# Cross-model adversarial review: value-form-design

Reviewer: openai/gpt-6-sol (asked for openai/gpt-6-sol), ; excerpts: reviews/2026-11-04-value-form-design-note.md.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.

**The strongest objection is that the proposed discriminator tests the model’s programmed age dependence, not whether children’s achievement-to-value coupling actually rises with age.**

1. **Unstated structural assumptions.** In `c_A(age) z(f_bach)`, achievement means a *class-relative accuracy shadow*, not a child’s absolute attainment or perceived competence. A child improving substantially while classmates improve equally need not gain value through this route. The linear, clipped `c_A(age)` also makes chronological age—not schooling, experience, test quality, or cohort—the source of changing coupling. It rules out, for example, an unchanged achievement effect whose observed correlation rises because older children’s tests are more reliable. R3 names improved self-concept accuracy but is not built, so that explanation cannot win the proposed comparison.

2. **Mathematical limits and errors.** The closed form
`a2v = (r1 - s r0)/(1 - r0^2)` is correct **if** `s` is the same-sample correlation between the two value measures and all three variables are z-scored. It does not establish the claim that “any form that keeps value’s achievement input stationary and current gives Q < 1.” That inequality additionally depends on the achievement process, measurement, other value inputs, and their covariance. A constant-weight mechanism with changing test reliability or a changing achievement–self-concept relationship could violate it.

   The square-root `rest(age)` requires `1 - HS - c_S² - c_P² - c_A(age)² ≥ 0`; clipping fixes the weight’s sign to nonnegative. More importantly, these squared coefficients are **not variance shares** when the standardized inputs correlate. “Achievement makes up 2–5% of value’s variance” does not follow from `c_A²`, especially when the toy explicitly ignores covariances between parts.

   There is also an internal arithmetic contradiction in the R2 predictions. The table gives `r0 ≈ .235`, `s ≈ .60`, and `Q = r1/r0 ≈ .15`. The stated identity then gives `a2v ≈ (.15 − .60) × .235/(1 − .235²) ≈ −.112`, **not** the tabulated `−.03 to −.04`. One of those predictions—or the meaning of Q—must change before interpreting a run.

3. **How a test could pass for the wrong reason.** The start-age rule, `Δ(P) − Δ(R1) ≥ .04`, will favor P if cycle 1 exposes its programmed `age()` weight while R1 depends on time since initialization. Even if other adolescence switches are disabled, that establishes a property of these implementations, not evidence against a stationary effect plus improved measurement or R3. Five shared seeds and a claimed “about 3 SE” do not substitute for estimating the uncertainty of the *paired difference*, including tuning uncertainty.

   `V8F_CA95` is fitted to `r_value_pre`, `kappa` to the age-slope row, and `c_S` to `r_value_beta` subject to EY4. Those rows cannot subsequently serve as independent confirmations. Although `a2v` is labelled a test, P was devised using the same cross-lag target and its predicted value; selecting the successful arm after the spent-seed comparisons would further compromise a confirmatory claim. The broad stability band can pass despite little discrimination.

4. **Most important change.** Build and compare a **constant achievement-weight alternative with age-varying test reliability and self-concept accuracy (R3)**, rather than treating a start-age simulation as the decisive test. Set its changes using independent, age-specific repeated-test reliability and achievement–self-concept data; then compare held-out age-specific *latent* achievement–value correlations and cross-lags, with tuning seeds excluded. A rise that remains in the latent association after accounting for reliability, self-concept accuracy, and sample selection would support P. If only observed correlations rise, the cited grade trends do not justify its age-rising weight.
