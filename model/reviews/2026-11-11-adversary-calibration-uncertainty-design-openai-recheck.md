# Cross-model adversarial review: calibration-uncertainty-design-openai-recheck

Reviewer: openai/gpt-6-sol (asked for openai/gpt-6-sol), ; excerpts: CALIBRATION-UNCERTAINTY-DESIGN.md, target_uncertainty.py:200-262, score.py:283-331, history.py:331-333, reviews/2026-11-11-adversary-calibration-uncertainty-design-openai.md.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.
Bears on: calibration-history-matching; UNCERTAINTY-DESIGN 7
(adversary.py's prompt; called with max_tokens 16000 through shared.llm)

**BLOCKING ITEMS REMAIN: B1 (the refit floor is local), B4 (the cut’s joint error rate is not established), and a new DC4 estimand mismatch.** This is a design re-check, not an implementation audit: the document says no fit was run and the quoted code is unchanged.

### Earlier blocking items

- **B1 — NOT RESOLVED.** Section 8 improves the floor: it includes `theta_star`, tests each constant with direct one-at-a-time moves, and adds an inert control. But every recovery test uses **one planted truth at the box centre** (8.1–4). A constant can look identifiable there and be unidentifiable elsewhere through trade-offs with the other ten free constants. The inert control’s direct-run equality with `theta_star` is guaranteed because the simulator never reads it (8.5); that part cannot fail. Test independent planted truths across the box, allowing other constants to vary, before calling a constant “refitted.”
- **B2 — RESOLVED in the proposed design.** Section 5 restricts `"band"` to named frozen scorers, refuses non-tuned calibration keys under either rule, changes `go_rows` as well as `calibration_rows`, and specifies entry-point tests. None is yet implemented; the quoted `score.py` still uses `row.band`.
- **B3 — RESOLVED in the proposed design.** Section 3 subtracts replicate noise from held-out emulator MSE and requires direct-run scoring of untrusted rows before adoption. An untrusted row can still leave a history-matching region artificially wide, but cannot itself admit an adopted setting under the stated rule.
- **B4 — NOT RESOLVED.** Sections 4 and 8 replace real-residual tuning with synthetic draws, an improvement. Their joint null, however, assumes either independent evidence errors or correlation `.5` *only among rows sharing a source*. Neither is an established covariance for rows sharing instruments or simulator outputs. The measured false-exclusion rate and any resulting cut therefore apply to those assumed draws, not necessarily to this corpus. The cut also remains 3 when the simulated independent rate is between `.05` and `.10` (section 4), despite describing `.05` as the cut-adjustment target.
- **B5 — RESOLVED as a bookkeeping plan.** Section 3 requires source-specific `interval_contains` fields before adding heterogeneity or measurement terms; section 4 gives direction edges evidence uncertainty. Auditing those fields against sources remains essential.

### New blocking flaw

**BLOCKING — DC4 is scored against a mixture of different estimands.** Section 7a says the restated *latent-readout* band is “a different estimand,” lacks its own source derivation and grades, yet, “until then,” scores `DC4_near_minus_far_latent` using the **hull of its band and the original band**. A wider interval does not turn evidence about one quantity into evidence about another. Unlike contested `DC1_near`, DC4 is not excluded from the maximum. Establish and source a human-reference latent estimand, or leave DC4 unscored.

The underlying restrictions remain consequential: `V_total = V_k + V_disc + V_em + V_seed/n` (section 3) assumes additive variances; normal centre redraws and the absolute residual (section 4) reduce possibly asymmetric or shared evidence to scalar, symmetric errors. The maximum tolerates coherent modest bias across rows—the section 4 diagnostic expressly cannot change the verdict. One-sided rows give every value on the permitted side zero implausibility. Raw-scale shares can assign uncertainty below zero (section 3). These are choices fixed by construction, not learned from learners.

**Most important change:** run a pre-registered, multi-truth synthetic separability study across the proposed parameter box, with direct simulator checks and empirically justified joint-error sensitivities. It should show recovery and wrong-setting rejection for *each* constant when the others can compensate; otherwise retain “judgement” status.

**Can the rivals be told apart? Not shown.** No pairwise check at the proposed corpus size is reported. In particular, greater age-transport variance and greater discrepancy variance enter only through their **sum** in `V_total`; choices producing the same sum give the same row implausibilities. Compensating constants can likewise give the same scored outputs. The centre-only, one-at-a-time floor cannot separate either pair.
