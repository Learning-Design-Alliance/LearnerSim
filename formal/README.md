# formal/: Lean checks for the path from learner state to a mastery claim

A small Lean 4 project (toolchain `leanprover/lean4:v4.19.0`, in `lean-toolchain`; no dependencies, no Mathlib).
It holds the exact limits behind the whole-model connection audit (`AUDIT.md`).
Every file builds with warnings as errors, and every theorem depends on Lean's standard axioms
only (`propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no added axiom).

    cd formal
    lake build                                               # warnings are errors (lakefile.toml)
    lake env lean -DwarningAsError=true Audit.lean > axioms.txt
    python3 check_axioms.py axioms.txt                       # fails on a missing report or a non-standard axiom

CI runs both on every push and pull request that touches `formal/` (`.github/workflows/formal.yml`).

**Provenance.** The three Lean files and the replay fixtures were drafted with OpenAI's ChatGPT. Claude Code
ported them to this project (module layout, a Mathlib-free statement of `ClaimQuantile`, the axiom audit), reran
the fixtures against this repository's public functions, and checked them. The results are exact statements about
the small models in their hypotheses. They are not proofs that the simulator's mechanisms, E3 or any estimator is
correct, and they say nothing about real learners.

## What each file proves

### `LearnerSimAudit/LearnerModelStress.lean`

Nine results, one or two per connection (`AUDIT.md` gives the connection each one belongs to).

| theorem | statement | hypotheses and scope |
|---|---|---|
| `log_only_cannot_recover_durable` | no function of a logged score recovers durable skill | a toy log that sums durable skill, item memory and help; two states log 90, one has durable 90 and the other 60 |
| `baseline_does_not_identify_delay_or_transfer` | two worlds agree at the observed context and time and differ after a delay and in another context | two Boolean worlds; scores 90 and 60 |
| `task_mix_can_reverse_verdict` | with task scores 95 and 65, moving the first task's weight from 75% to 25% moves the domain score from 87.5 across an 80 cut to 72.5 | natural-number weights out of 100 |
| `mean_cut_can_hide_critical_failure` | an arithmetic example: a 90/10 weighting reaches an 80 cut with the second task scored 0 (no per-task check is modelled) | as above |
| `domain_tail_via_cut` | if `threshold ≤ domain s ↔ cut ≤ s` for every state, the posterior draws passing the domain cut are exactly those passing the latent cut | any finite list of draws, repeats allowed; the pointwise equivalence is the hypothesis |
| `clamping_low_cut_loses_eligible_states` | a definition check: a state with `crossing ≤ state < gridLow` meets the true cut and not the clamped one (no grid or draws are modelled) | natural-number states with `crossing ≤ state < gridLow` |
| `claim_time_answer_is_excluded` | evidence for a claim at time t is the log strictly before t, so an answer logged at t or later does not change it | the evidence prefix is defined as the strict filter `time < claimTime` |
| `readiness_requires_scope` | the example scope check passes only if the claim covers every required task, the same context and the same horizon | exact matching; a broader rule needs its own transport or evidence-mapping assumption |
| `valid_narrow_claim_cannot_license_broader_readiness` | a two-task claim is refused for an extra task, a changed context and a changed horizon | the exact-match rule above |

### `LearnerSimAudit/MasteryDomainJointAudit.lean`

An exact posterior over four latent states (both tasks, only A, only B, neither), mass counted out of 100.

| theorem | statement |
|---|---|
| `marginal_bounds` | the Fréchet bounds: mastery mass ≥ P(A) + P(B) − 100, and ≤ each of P(A) and P(B) |
| `identical_task_means_different_claim` | two posteriors with task-wise means 95 and 95 give domain mastery masses 95 and 90, and opposite decisions at a 95% issuance threshold |
| `marginals_cannot_determine_issuance` | no decision function of the two task-wise means reproduces the domain decision on every posterior |

Hypotheses: two equally weighted tasks, success probabilities 0 or 1 conditional on the state, a domain cut at 80%
(met only by the "both" state).

### `LearnerSimAudit/ClaimQuantile.lean`

`claim_via_lower_quantile`: if the domain curve is order-preserving and order-reflecting, the survival function
order-reversing, the domain curve crosses the score cut at `crossing` and the survival function equals the mass cut
at `quantile`, then "mass at the crossing ≥ mass cut" holds exactly when "domain score at the quantile ≥ score cut".
So a claim can be checked by evaluating the domain curve at the lower credible quantile, with no inversion of a
tabulated curve. The crossing and quantile identities are hypotheses; nothing is said about floating-point error.
The original was stated over ℝ with Mathlib's `StrictMono` and `StrictAnti`; on a linear order those are equivalent
to the two order hypotheses used here, so the real-valued statement is an instance. LearnerSim has no claim reader
that inverts a fixed grid (its `estimator.ref_cut` inverts the reference curve in closed form, returning ±∞ outside
the asymptotes), so this result is a formal note for readers that do.

## Boundary conditions

None of these files states an invariant of the simulator's growth or memory update. The results are about logs,
scopes, posteriors and claim rules, and hold for every input their hypotheses allow; none has an excluded floor or
ceiling region.

## Files

| file | holds |
|---|---|
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | the pinned toolchain and an empty dependency manifest; the library `LearnerSimAudit`, built with `-DwarningAsError=true` |
| `LearnerSimAudit.lean` | the library root |
| `LearnerSimAudit/*.lean` | the three files above |
| `Audit.lean`, `check_axioms.py` | the axiom audit over all 13 theorems, and its checker |
| `AUDIT.md` | the whole-model connection audit: five connections, each with its exact limit and its replay |
| `replay/replay_public.py`, `replay/results.json` | the replays on public functions, and their output |
