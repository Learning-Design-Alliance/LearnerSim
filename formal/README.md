# formal/: Lean checks for the path from learner state to a mastery claim

**What is proved, and what is not.** LearnerSim's top-level mastery claim is proved in Lean **conditional on named
premises** (`ScopedMasteryClaim.scoped_mastery_claim`): if premises P0 to P5 below hold, a scoped mastery claim is
true for at least τ − ε of the learners it is issued to. Lean checks only that the conclusion follows from the
premises. It does not check whether any premise holds for LearnerSim's code or for data; the table below says where
each one stands. The other theorems in this folder are counterexamples and small lemmas about small models. They
support the top-level theorem or show what breaks without a premise. None of them, alone or together, is a proof that
the simulator, its state estimator or any claim it makes is correct.

A small Lean 4 project (toolchain `leanprover/lean4:v4.19.0`, in `lean-toolchain`; no dependencies, no Mathlib).
It holds the top-level claim and the exact limits behind the whole-model connection audit (`AUDIT.md`).
Every file builds with warnings as errors, and every theorem depends on Lean's standard axioms
only (`propext`, `Classical.choice`, `Quot.sound`; no `sorry`, no added axiom).

    cd formal
    lake build                                               # warnings are errors (lakefile.toml)
    lake env lean -DwarningAsError=true Audit.lean > axioms.txt
    python3 check_axioms.py axioms.txt                       # fails on a missing report or a non-standard axiom

CI runs both on every push and pull request that touches `formal/` (`.github/workflows/formal.yml`).

The same project builds `LearnerSimBridge` and the `memory-bridge` executable: the memory kernels as executable Lean
(`Float`), printed from the same source as the Python `model/memory_kernels.py` and checked against it on the same
inputs (`formal/bridge/README.md`; `checks/test_memory_kernels.py`).

**Provenance.** The three audit files (`LearnerModelStress`, `MasteryDomainJointAudit`, `ClaimQuantile`) and the
replay fixtures were drafted with OpenAI's ChatGPT. Claude Code ported them to this project (module layout, a
Mathlib-free statement of `ClaimQuantile`, the axiom audit), reran the fixtures against this repository's public
functions, and checked them. Claude Code wrote `ScopedMasteryClaim.lean`. The results are exact statements about the
small models in their hypotheses, and they say nothing about real learners.

## The top-level claim: `LearnerSimAudit/ScopedMasteryClaim.lean`

A scoped mastery claim names a scope (a versioned task pool with its weights, a context and a horizon), a cut c on
the domain score and an issuance threshold τ. Everything is finite, so a probability is a count ratio: the population
is a list of learners and a posterior is a list of D equally weighted draws of a latent state.

    theorem scoped_mastery_claim (S : Setting L) (req : ClaimScope)
        (p0 : P0_draws S) (p1 : P1_preClaimEvidence S) (p2 : P2_domainIsLatentCut S) (p3 : P3_readerIsMassRule S)
        (p4 : P4_calibrated S) (p5 : P5_scopeMatches S req) : Conclusion S req

`Conclusion S req` is `τ · n ≤ k + ε · n` (written over one denominator): of the n learners the pipeline issues the
claim to, k are learners whose true domain score on the requirement's scope (its pool, context and horizon) is at least
c. With no claim issued it holds trivially.

**Retention and transfer.** A retention or transfer forecast is covered when the claim's scope names the horizon and
the context: it is the same theorem with that scope, and P4 must then be checked at that horizon and in that context.
A claim about now says nothing about a later horizon or another context, since P5 asks the receiving requirement for
the claim's own scope (`baseline_does_not_identify_delay_or_transfer`). Where retention does not rise between practice
events, a claim true at a horizon is also true at every earlier horizon with no practice in between, but not
conversely (`ClaimImplication.claim_true_earlier` in `formal/supports/`). Transfer also needs a tested mapping between
contexts, which the theorem assumes rather than provides.

**An all-components-must-pass competency.** Its event is not a single cut on one latent quantity, so P2 fails and the
core theorem does not apply (`MasteryDomainJointAudit`). `ConjunctiveCompetency` in `formal/supports/` gives what can
be said instead: a precision bound from the components' precisions, the false fails of true masters as components are
added, and how judging each component on several attempts reduces them.

### The premises

| premise | in plain words | status | supporting results (`formal/supports/`) |
|---|---|---|---|
| P0 `P0_draws` | each posterior is D ≥ 1 equally weighted draws, the same D for every learner | a modelling choice of the Lean statement: E3's posterior is Gaussian, and the theorem reads its mass as a count over draws (as `estimator.conjunctive` does); Monte Carlo error is not modelled | — |
| P1 `P1_preClaimEvidence` | the evidence read for a claim is the learner's log strictly before the claim time | tested numerically in LearnerSim's own code: `estimator.sites_at` reads answers strictly before the claim time, and `formal/replay/replay_public.py` (`claim_time_cutoff`; output in `replay/results.json`) flips every answer logged at the claim time and finds the evidence and forecasts unchanged. In Lean, a late answer then changes no decision (`decision_ignores_late_answer`) | — |
| P2 `P2_domainIsLatentCut` | the domain event (domain score ≥ c) is the event "latent state ≥ r" for one crossing r: the domain curve is strictly increasing in one latent quantity | tested numerically in LearnerSim's own code: E3's claim curve `estimator.to_ref` is a four-parameter logistic map, strictly increasing when its slope is positive and its upper asymptote exceeds its lower one, and `estimator.ref_cut` inverts it in closed form; `model/checks.py` `StateEstimator.test_reference_logit_claims_match_draws` checks the claim mass against Monte Carlo draws of the curve (run in CI, in the `ci` workflow's fast-tier job). It holds for a compensatory domain score, not a conjunctive one | `DomainMonotone.domainCurve4PL_strictMono` (positive weights, every item a > 0 and d > c make the 4PL domain curve strictly increasing); `negative_discrimination_breaks_strictMono` (one item with a < 0 can make it constant). For a competency that needs every component to pass, where P2 fails: `ConjunctiveCompetency` (`conj_precision`, `independent_more_components_hurt`, `majority_strict`) |
| P3 `P3_readerIsMassRule` | the reader issues exactly when the posterior mass of that event is at least τ | tested numerically in LearnerSim's own code: `estimator.gauss_summary` computes the mass itself, checked by the same test. A reader that evaluates the curve at the lower credible quantile instead meets P3 under the hypotheses of `ClaimQuantile.claim_via_lower_quantile`; a reader of task-wise means cannot (`marginals_cannot_determine_issuance`) | `ReviewBand.read_sound` and `computed_decision_eq_exact` (a computed crossing within δ decides as the exact one outside a band of half-width Lδ; inside it the reader says "review") |
| P4 `P4_calibrated` | on the learners the claim rule issues to, the share whose claim is true is at least their mean posterior mass less ε, for this population, context and horizon | an empirical premise checked by studies: a held-out check compares the share realised with the mass expected; its result is reported with the research release. The observed log alone cannot settle it (`log_only_cannot_recover_durable`) | `TailCalibration` (calibration overall does not give precision on the issued learners; calibration on them does, which is why P4 is stated on the issuing tail); `SequentialIssuance` (P4 survives a first-crossing issuing rule when the posterior is the exact conditional probability, and can fail when it is misspecified); `NoisyProbe` (how P4's evidence is read: a probe with miss rate m and false-pass rate f recovers the true rate only when m + f ≠ 1) |
| P5 `P5_scopeMatches` | the receiving requirement names the claim's own task pool and weights, context and horizon | not yet supported: LearnerSim has no receiving readiness function. `readiness_requires_scope` shows what an exact-match check enforces; a broader rule needs its own transport premise | `CalibrationTransfer.precision_transfer`: moving to a population at total variation δ can lower precision by δ divided by the share of that population that is claimed, not by δ; the bound is attained |

**From the simulator to real learners (P6).** `scoped_mastery_claim` is about the simulated population.
`MasteryClaimTransfer.scoped_mastery_claim_transfer` (in `formal/supports/`) carries it to a real population that
differs by at most δ in total variation: real precision is at least the simulated precision less δ divided by the real
share claimed. That closeness is a transfer premise, P6, outside the core theorem (`AUDIT.md`).

**Credentials with several claims.** `MultipleClaims` (in `formal/supports/`): if each of k claims is true with
probability at least τ, all are true with probability at least 1 − k(1 − τ), and that bound is attained; independent
claims give τ^k, and positively dependent claims can do better.

### Each premise is needed

`needs_P0` to `needs_P5` each give a one-learner setting (cut 10, τ = 95/100, ε = 0) where every other premise holds
and the conclusion fails:

| theorem | the premise dropped | what goes wrong |
|---|---|---|
| `needs_P0` | P0 | a posterior with no draws has mass 0/0, and the rule issues to everyone |
| `needs_P1` | P1 | the pipeline reads the answer logged at the claim time; from pre-claim evidence nothing would be claimed, so calibration there says nothing about the claim issued |
| `needs_P2` | P2 | the reader's crossing lies below the domain crossing (as a misplaced or clamped crossing does; `clamping_low_cut_loses_eligible_states` is the opposite direction) |
| `needs_P3` | P3 | a reader that does not decide on the posterior mass issues a claim the mass rule would not |
| `needs_P4` | P4 | the posterior puts all its mass past the cut and the claim is false |
| `needs_P5` | P5 | the claim is true and calibrated on its own scope, and is read against a requirement with an extra task (`valid_narrow_claim_cannot_license_broader_readiness`, `task_mix_can_reverse_verdict` and `baseline_does_not_identify_delay_or_transfer` are the same failure for a task, a weighting, a delay and a context) |

### The existing results it uses

- `LearnerModelStress.domain_tail_via_cut` gives, under P2, that the latent-cut count equals the domain count
  (`latent_eq_domain`), so under P2 and P3 the reader is the claim rule (`reader_is_claim_rule`).
- `LearnerModelStress.evidencePrefix` is P1's definition of pre-claim evidence, and
  `claim_time_answer_is_excluded` gives `decision_ignores_late_answer`.
- `ClaimQuantile.claim_via_lower_quantile` is the route to P3 for a reader that evaluates the curve at the lower
  quantile; it is not used in the proof, which takes P3 as stated.

## What each audit file proves

### `LearnerSimAudit/LearnerModelStress.lean`

Nine results, one or two per connection (`AUDIT.md` gives the connection each one belongs to).

| theorem | statement | hypotheses and scope |
|---|---|---|
| `log_only_cannot_recover_durable` | no function of a logged score recovers durable skill | a toy log that sums durable skill, item memory and help; two states log 90, one has durable 90 and the other 60 |
| `baseline_does_not_identify_delay_or_transfer` | two worlds agree at the observed context and time and differ after a delay and in another context | two Boolean worlds; scores 90 and 60 |
| `task_mix_can_reverse_verdict` | with task scores 95 and 65, moving the first task's weight from 75% to 25% moves the domain score from 87.5 across an 80 cut to 72.5 | natural-number weights out of 100 |
| `mean_cut_can_hide_critical_failure` | a trivial lemma, an arithmetic example: a 90/10 weighting reaches an 80 cut with the second task scored 0 (no per-task check is modelled) | as above |
| `domain_tail_via_cut` | if `threshold ≤ domain s ↔ cut ≤ s` for every state, the posterior draws passing the domain cut are exactly those passing the latent cut | any finite list of draws, repeats allowed; the pointwise equivalence is the hypothesis |
| `clamping_low_cut_loses_eligible_states` | a trivial lemma, a definition check (it restates its hypotheses): a state with `crossing ≤ state < gridLow` meets the true cut and not the clamped one (no grid or draws are modelled) | natural-number states with `crossing ≤ state < gridLow` |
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

None of these files states an invariant of the simulator's growth or memory update (those are in the spec of the code,
`formal/supports/LearnerSimSpec/`, which proves them of Lean definitions tied to the code by hash and by property tests). The results are about logs,
scopes, posteriors and claim rules, and hold for every input their hypotheses allow; none has an excluded floor or
ceiling region.

## Files

| file | holds |
|---|---|
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | the pinned toolchain and an empty dependency manifest; the library `LearnerSimAudit`, built with `-DwarningAsError=true` |
| `LearnerSimAudit.lean` | the library root |
| `LearnerSimAudit/*.lean` | the four files above: `ScopedMasteryClaim` and the three audit files |
| `Audit.lean`, `check_axioms.py` | the axiom audit over all 23 theorems, and its checker |
| `AUDIT.md` | the whole-model connection audit: five connections, each with its exact limit and its replay |
| `replay/replay_public.py`, `replay/results.json` | the replays on public functions, and their output |
