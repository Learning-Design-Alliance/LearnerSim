# Whole-model connection audit: from learner state to a mastery claim

**What is proved, and what is not.** The top-level mastery claim is proved in Lean **conditional on named premises**
(`ScopedMasteryClaim.scoped_mastery_claim`, `README.md`): if P0 to P5 hold, a scoped mastery claim (a versioned task
pool with weights, a context, a horizon, a cut c and a threshold τ) is true for at least τ − ε of the learners it is
issued to. Lean does not check whether any premise holds for LearnerSim's code or data. This audit's five
connections are where the premises come from; the Lean results cited below are counterexamples and small lemmas about
small models, not a proof of the model. Retention and transfer forecasts are covered when the claim's scope names
the horizon and the context and P4 is checked there; transfer also needs a tested mapping between contexts, which the
theorem assumes rather than provides (`README.md`). A competency that needs every component to pass is not a single
cut, so P2 fails and the theorem does not apply; `ConjunctiveCompetency` (in `formal/supports/`) says what can be
said instead.

| connection | premise it bears on |
|---|---|
| 1. learner state → observed performance | P1 (pre-claim evidence), P4 (the observed log does not settle calibration) |
| 2. context and time → future target performance | P5 (context and horizon are part of the scope) |
| 3. knowledge structure → the target task set | P2 (a compensatory domain score), P5 (a versioned pool and weights) |
| 4. state uncertainty → the mastery decision | P2, P3, P4 |
| 5. a mastery claim → a receiving readiness decision | P5 |

| premise | in plain words | status | supporting results (`formal/supports/`) |
|---|---|---|---|
| P0 `P0_draws` | each posterior is D ≥ 1 equally weighted draws, the same D for every learner | a modelling choice of the Lean statement: E3's posterior is Gaussian, and the theorem reads its mass as a count over draws (as `estimator.conjunctive` does); Monte Carlo error is not modelled | — |
| P1 `P1_preClaimEvidence` | the evidence read for a claim is the learner's log strictly before the claim time | tested numerically in LearnerSim's own code: `estimator.sites_at` reads answers strictly before the claim time, and `formal/replay/replay_public.py` (`claim_time_cutoff`; output in `replay/results.json`) flips every answer logged at the claim time and finds the evidence and forecasts unchanged. In Lean, a late answer then changes no decision (`decision_ignores_late_answer`) | — |
| P2 `P2_domainIsLatentCut` | the domain event (domain score ≥ c) is the event "latent state ≥ r" for one crossing r: the domain curve is strictly increasing in one latent quantity | tested numerically in LearnerSim's own code: E3's claim curve `estimator.to_ref` is a four-parameter logistic map, strictly increasing when its slope is positive and its upper asymptote exceeds its lower one, and `estimator.ref_cut` inverts it in closed form; `model/checks.py` `StateEstimator.test_reference_logit_claims_match_draws` checks the claim mass against Monte Carlo draws of the curve (run in CI, in the `ci` workflow's fast-tier job). It holds for a compensatory domain score, not a conjunctive one | `DomainMonotone.domainCurve4PL_strictMono` (positive weights, every item a > 0 and d > c make the 4PL domain curve strictly increasing); `negative_discrimination_breaks_strictMono` (one item with a < 0 can make it constant). For a competency that needs every component to pass, where P2 fails: `ConjunctiveCompetency` (`conj_precision`, `independent_more_components_hurt`, `majority_strict`) |
| P3 `P3_readerIsMassRule` | the reader issues exactly when the posterior mass of that event is at least τ | tested numerically in LearnerSim's own code: `estimator.gauss_summary` computes the mass itself, checked by the same test. A reader that evaluates the curve at the lower credible quantile instead meets P3 under the hypotheses of `ClaimQuantile.claim_via_lower_quantile`; a reader of task-wise means cannot (`marginals_cannot_determine_issuance`) | `ReviewBand.read_sound` and `computed_decision_eq_exact` (a computed crossing within δ decides as the exact one outside a band of half-width Lδ; inside it the reader says "review") |
| P4 `P4_calibrated` | on the learners the claim rule issues to, the share whose claim is true is at least their mean posterior mass less ε, for this population, context and horizon | an empirical premise checked by studies: a held-out check compares the share realised with the mass expected; its result is reported with the research release. The observed log alone cannot settle it (`log_only_cannot_recover_durable`) | `TailCalibration` (calibration overall does not give precision on the issued learners; calibration on them does, which is why P4 is stated on the issuing tail); `SequentialIssuance` (P4 survives a first-crossing issuing rule when the posterior is the exact conditional probability, and can fail when it is misspecified); `NoisyProbe` (how P4's evidence is read: a probe with miss rate m and false-pass rate f recovers the true rate only when m + f ≠ 1) |
| P5 `P5_scopeMatches` | the receiving requirement names the claim's own task pool and weights, context and horizon | not yet supported: LearnerSim has no receiving readiness function. `readiness_requires_scope` shows what an exact-match check enforces; a broader rule needs its own transport premise | `CalibrationTransfer.precision_transfer`: moving to a population at total variation δ can lower precision by δ divided by the share of that population that is claimed, not by δ; the bound is attained |
| P6 (transfer premise, outside the core theorem) | the real population differs from the simulated one by at most δ in total variation, over learner types that fix the evidence, the issuing decision and the claim's truth | transfer premise, outside the core theorem: not assumed by `scoped_mastery_claim`, and no estimate of δ for any real population exists here | `MasteryClaimTransfer.scoped_mastery_claim_transfer`: with P0 to P5 on the simulated population, real precision is at least the simulated precision (itself at least τ − ε) less δ divided by the real share claimed, and the real mass of false claims rises by at most δ; the bound is attained (`scoped_mastery_claim_transfer_attained`) |

**Credentials with several claims.** `MultipleClaims` (in `formal/supports/`): if each of k claims is true with
probability at least τ, all are true with probability at least 1 − k(1 − τ), and that bound is attained; independent
claims give τ^k, and positively dependent claims can do better.

This audit follows one path through the model and checks the five places where one part hands its result to the
next:

1. learner state → observed performance;
2. context and time → future target performance;
3. knowledge structure → the target task set;
4. state uncertainty → the mastery decision;
5. a mastery claim → a receiving readiness decision.

At each connection it gives an **exact limit**, a Lean result in `formal/LearnerSimAudit/` (`README.md` lists their
hypotheses), and where one exists a **replay**, a synthetic fixture run through LearnerSim's public functions
(`replay/replay_public.py`; output in `replay/results.json`). The limits are exact statements about small models.
The replays show what the current code does on constructed inputs; their numbers are fixture outputs, not estimates
about learners. Neither is a proof that the simulator, E3 or any estimator is right.

**Provenance.** The audit, the Lean files and the fixtures were drafted with OpenAI's ChatGPT. Claude Code ported
them to this repository, kept only the parts that run on public code, reran every replay and checked the Lean
build and axiom audit (CI: `.github/workflows/formal.yml`).

**Run on** LearnerSim `main` at `531a4733a497a3ea9b4bdb58ea2c7e884c29c994` with Python 3.13 and the pinned
versions in `model/requirements.txt` (the hashes of the modules read are in `results.json`). Two runs gave
byte-identical output.

    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 formal/replay/replay_public.py --learnersim . \
        --output formal/replay/results.json

## 1. Learner state → observed performance

**Exact limit.** A logged score that sums durable knowledge, item memory and help can read 90 for two states whose
fresh, independent score is 90 and 60; no function of the log recovers both
(`LearnerModelStress.log_only_cannot_recover_durable`). If evidence for a claim is defined as the log strictly before the claim
time, an answer logged at or after that time does not change it (`claim_time_answer_is_excluded`, a check of that
definition).

**Replay.** Two retention worlds, one where durable skill persists and one where only the item trace does, have
exactly equal laws over all 16 four-occasion repeated-item histories (enumerated in fractions; repeat success
probabilities 1/2, 1/4, 5/32, 7/64 in both). Sampled with common random numbers, E3-A12 and BKT, calibrated on 2,048
learners, gave byte-identical forecasts for the 4,096 paired histories of the two worlds. So repeated-item
prediction, however good (E3-A12's log loss .5126 against .5126 for the exact oracle), cannot tell the worlds apart:
the durable quantity is not identified by that channel. On a second fixture (41 learners, 36 answers each, one at
the claim time), flipping every answer logged at the claim's timestamp left the filter's forecasts at that
timestamp and `estimator.sites_at` unchanged, and each learner's evidence count was 35.

**Consequence.** Keep timestamps, and keep fresh independent evidence, familiar-item performance and assisted
performance apart. A good fit on the observed channel does not make the durable quantity identifiable.

## 2. Context and time → future target performance

**Exact limit.** Two worlds that agree at the observed context and time can differ after a delay and in another
context (`baseline_does_not_identify_delay_or_transfer`). A claim at another context or horizon needs an assumption
or evidence there.

**Replay.** A 40-learner world (`world.build(seed=41027)`), restored from the same snapshot for each of 40 matched
seeds (1,600 outcomes per condition), with no item trace, no help and no cue. The fresh, unaided, uncued success
rate was .5019 now and .4475 on items 0.3 farther away. On a planted higher-strength state it was .6644 now and
.6538 after 30 idle days (`world.decay_to`); at the generated cohort's own state it was unchanged (.5019) after 30
idle days. The snapshot was unchanged by the replays.

**Consequence.** A claim states its context and horizon. Evidence at one does not carry to the other without a
stated model of the change.

## 3. Knowledge structure → the target task set

**Exact limit.** With task scores 95 and 65, moving the first task's weight from 75% to 25% moves the domain score
from 87.5 to 72.5, across an 80 cut (`task_mix_can_reverse_verdict`); and, as an arithmetic example, a 90/10
weighted mean reaches an 80 cut with the second task scored 0 (`mean_cut_can_hide_critical_failure`).

**Replay.** The practice sampler (`world.short_item`), on one learner and component over 2,400 draws, drew all 20
items in the pool at the default `PRAC_SEL = 0` (largest share 5.8%) and 4 items with the adaptive switch on
(`PRAC_SEL = 1`; largest share 26.5%). And on a state with one strong and one failed component (latent means 3 and
−1), `estimator.compensatory` at weights .9/.1 gave a mass of 1.00 while `estimator.conjunctive` gave 0.00 for all
components passing: the two functions implement different events.

**Consequence.** Version the task pool and its weights. Say whether a competency is compensatory or needs every
critical component, and which function implements it. A practice pool supports a claim about an external
competency only with an explicit alignment assumption or a validation for that scope.

## 4. State uncertainty → the mastery decision

**Exact limit.** Two posteriors with the same task-wise predictive means (95% and 95%) give domain mastery masses of
95% and 90% at an 80% cut, and opposite decisions at a 95% threshold; no rule reading only the means reproduces both
(`MasteryDomainJointAudit`). When the domain event and a latent-cut event agree state by state, the latent cut gives
the same posterior mass over any finite set of draws (`domain_tail_via_cut`). As a definition check, a state between a
crossing below a grid and the grid's lower end meets the true cut and not the clamped one
(`clamping_low_cut_loses_eligible_states`). With a strictly increasing domain curve and a strictly decreasing
survival function, and given a state where the curve equals the score cut and one where the survival function equals
the mass cut, checking the domain curve at that lower credible quantile is the same decision as checking the mass at
the crossing (`ClaimQuantile.claim_via_lower_quantile`), so no tabulated inversion is needed.

**Replay.** `estimator.conjunctive` kept the shared learner factor: with marginal masses of .96 on each of two
components, the joint mass was .9596 with a fully shared factor (exact .96) and .9213 with independent components
(exact .9216), on opposite sides of a 95% threshold.

**Consequence.** Keep estimation, task response, domain aggregation, numerical inversion and the threshold as
separate, visible steps. A decision needs the joint posterior over the domain, not the task-wise means. LearnerSim's
own reference-curve inversion (`estimator.ref_cut`) is closed form and returns ±∞ outside the asymptotes; a reader
that inverts a fixed grid should solve the continuous curve or evaluate it at the quantile, and report an unresolved
case rather than a withheld one where the numerics cannot decide.

## 5. A mastery claim → a receiving readiness decision

**Exact limit.** The example scope check passes only if the claim covers every required task, the same context and
the same horizon (`readiness_requires_scope`); a two-task claim that passes its own check is refused for an extra task, a changed
context and a changed horizon (`valid_narrow_claim_cannot_license_broader_readiness`). Exact matching is a
conservative example; anything broader needs a stated transport or evidence-mapping rule.

**Replay.** None. LearnerSim has no receiving readiness function; this connection is a Lean fixture only.

**Consequence.** A receiver can check its own narrower task and context requirement against an attested mastery
record without changing the claim. A readiness prediction needs validation against the receiver's own criterion.

## What is not replayed

- **The held-out mastery reader is not part of LearnerSim.** The original audit also traced a synthetic log through a
  held-out mastery reader that lives outside this repository. That reader and the replays that need it are not here;
  only the Lean results that bear on any claim reader (`clamping_low_cut_loses_eligible_states`,
  `claim_via_lower_quantile`) are.
- A zero-evidence control and a harder-task control that needed that reader.
- Qualifier self-checks and a design-verifier run that needed code not in this repository.
- Any reading of real learner data or of earlier study results. Everything above is synthetic.
