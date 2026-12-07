# formal/supports/: supporting theorems for the mastery-claim theorem

A separate Lake package (toolchain `leanprover/lean4:v4.19.0`; Mathlib pinned to its `v4.19.0` tag in
`lakefile.toml` and `lake-manifest.json`). The base project in `formal/` stays dependency-free; nothing there
imports this package; this package imports the base project (`formal/`, a path dependency) for §9.

The top-level theorem, `ScopedMasteryClaim.scoped_mastery_claim` in `formal/`, is conditional: a scoped mastery
claim is true for at least τ − ε of the learners it is issued to, given six premises (`formal/README.md` gives
each one's status):

- P0 `P0_draws`: each posterior is D ≥ 1 equally weighted draws, the same D for every learner;
- P1 `P1_preClaimEvidence`: the evidence read for a claim is the log strictly before the claim time;
- P2 `P2_domainIsLatentCut`: the domain event (domain score ≥ c) is the event "latent state ≥ r" for one
  crossing r (a compensatory domain score only);
- P3 `P3_readerIsMassRule`: the reader issues exactly when the posterior mass of that event is at least τ;
- P4 `P4_calibrated`: among the learners issued claims, the share whose claim is true is at least their mean
  posterior mass less ε;
- P5 `P5_scopeMatches`: the receiving requirement's scope equals the claim's scope.

P6, a transfer premise outside the core theorem, is that the real population differs from the simulated one by at
most δ in total variation (§9).

The results here give sufficient conditions for some of those premises, or say how far they carry. None of them
shows that LearnerSim's code, a fitted model or a real population meets its hypotheses.

    cd formal/supports
    lake exe cache get                                       # Mathlib's prebuilt .olean files
    lake build                                               # warnings are errors (lakefile.toml)
    lake env lean -DwarningAsError=true Audit.lean > axioms.txt
    python3 check_axioms.py axioms.txt                       # fails on a missing report or a non-standard axiom

CI runs both in the `supports` job of `.github/workflows/formal.yml`. All 88 theorems are fully proved (no
`sorry`) and depend on Lean's standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

## 1. The domain curve is strictly increasing (backs P2: a strictly increasing curve makes the domain event a latent cut) — `DomainMonotone.lean`

**Statement.** An item curve is `θ ↦ c + (d − c) · link(a (θ − b))`. If the link is strictly increasing, the
item set is nonempty, and every item in it has weight `w > 0`, discrimination `a > 0` and asymptotes `c < d`,
then the weighted sum of item curves is strictly increasing in θ (`domainCurve_strictMono`). With the logistic
link `σ x = 1 / (1 + exp(−x))` this is the 4PL case (`domainCurve4PL_strictMono`). Helpers:
`weighted_sum_strictMono`, `itemCurve_strictMono`, `logistic_strictMono`.

**Counterexample.** Two equally weighted 4PL items `(a, b, c, d) = (1, 0, 0, 1)` and `(−1, 0, 0, 1)` sum to the
constant 1 (`σ x + σ(−x) = 1`), so one item with `a < 0` is enough to lose strict monotonicity
(`negative_discrimination_breaks_strictMono`).

**Does not establish** that fitted items have `a > 0` and `d > c`, that the weights are positive, or anything
about a curve that is not a weighted sum of item curves. It says nothing about numerical inversion of the curve.

## 2. The reader's review band (backs P3) — `ReviewBand.lean`

**Hypotheses.** A survival function with a Lipschitz bound `|S x − S y| ≤ L |x − y|`, `L ≥ 0`; a computed
crossing `x̂` with `|x̂ − x*| ≤ δ`, where `x*` is the true crossing. The exact decision is `τ ≤ S x*`.

**Statement.**
- `computed_decision_eq_exact`: if the true mass `S x*` is outside `[τ − Lδ, τ + Lδ]`, then `τ ≤ S x̂` holds
  exactly when `τ ≤ S x*`.
- The three-way reader `read τ (L δ) (S x̂)` issues if `S x̂ ≥ τ + Lδ`, refuses if `S x̂ < τ − Lδ`, and says
  "review" otherwise. `read_sound`: an issued claim is true and a refused claim false by the exact rule.
  `review_only_near_cut`: it says "review" only when the true mass is within `2Lδ` of τ.

**Change from the request.** The request put "review" inside `[τ − Lδ, τ + Lδ]` of the *true* mass. A reader
does not see the true mass, so the band is applied to the computed mass; the price is that review can fire for
true masses up to `2Lδ` from τ. The strict monotonicity of the domain curve and the survival function is not
needed for these inequalities, so it is not a hypothesis; it matters for P3 because it makes `x*` unique and
the mass rule a lower-quantile rule (`ClaimQuantile` in the base project).

**Does not establish** a value of `L` or `δ` for any implementation, floating-point error bounds, or that the
computed crossing is within δ.

## 3. A noisy probe (bears on how P4's evidence is read) — `NoisyProbe.lean`

**Statement.** With mastery rate `p`, miss rate `m` and false-pass rate `f`, the joint law of (mastered, passed)
has total mass 1 and pass marginal `r = p(1 − m) + (1 − p) f` (`joint_total_and_marginal`). If `m + f < 1`,
`p = (r − f) / (1 − m − f)` (`recover`; `recover_of_ne` needs only `m + f ≠ 1`), so distinct `p` give distinct
`r` (`passRate_injective`). If `m + f = 1`, `r = f` for every `p` (`uninformative`, `uninformative_pair`). Over
ℝ, which contains the rational case.

**Does not establish** values or estimates of `m` and `f`, sampling error in a realised pass rate, or that
misses and false passes are independent of anything else about the learner.

## 4. Calibration carries over with a bound (backs P4/P5) — `CalibrationTransfer.lean`

**Setting.** A finite set of learner types; a population is a weight function on it (the proofs need only
that A and B have the same total, e.g. both are probabilities). `C` is the claimed set, `T` the set for which
the claim is true. **Precision is over the claimed subset**: `mass(C ∩ T) / mass(C)`. Total variation is
`½ Σ |μB − μA|`.

**Change from the request.** "Precision on B ≥ τ − ε − δ" is false for the claimed subset: a shift of total
variation δ can sit inside a claimed set of small mass (`naive_bound_fails`). The correct bound divides δ by
B's claimed mass.

**Statement.** With `q = τ − ε ∈ [0, 1]`, precision on A ≥ q, A's claimed mass > 0, `tv(A, B) ≤ δ` and B's
claimed mass > 0: precision on B ≥ `q − δ / mass_B(C)` (`precision_transfer`). Division-free form:
`mass_B(C ∩ T) ≥ q · mass_B(C) − δ` (`claimed_true_mass_transfer`). If B's claimed mass is at least κ > 0,
precision on B ≥ `q − δ/κ` (`precision_transfer_coverage`; κ = 1 gives the requested `q − δ`). Over the whole
population, the mass of false claims grows by at most δ (`false_claim_mass_transfer`).

**Attained.** Three types — claimed and true, claimed and false, not claimed — with A = (½, 0, ½) and
B = (¼, ¼, ½): precision on A is 1, `tv = ¼`, B's claimed mass is ½, and precision on B is ½ = 1 − ¼/½
(`precision_transfer_attained`). The same example breaks the naive bound (½ < 1 − ¼).

**Does not establish** a value of δ between any two real populations, or that the claimed set is the same
function of the learner in both (P5's scope match is what makes `C` and `T` shared).

## 5. Implication between claims — `ClaimImplication.lean`

**(a)** If every component meets the cut and the weights are positive on a nonempty set, the weighted mean meets
the cut (`mean_meets_cut`). Converse fails: equal weights, components 1 and 0, cut ½
(`mean_meets_cut_converse_fails`).

**(b)** Raising the issuing threshold never adds claims: `issued τ' ⊆ issued τ` for `τ ≤ τ'`
(`raise_threshold_subset`).

**(c)** If retention does not increase over any interval `(s, t]` with no practice event, a claim true at
horizon `h` (retention ≥ cut) is true at every `h' ≤ h` with no practice event in `(h', h]`
(`claim_true_earlier`). Converse fails: retention `1 − t`, no practice, cut ¾ — true at 0, false at 1
(`claim_true_earlier_converse_fails`).

**Does not establish** that the simulator's retention is non-increasing between practice events, or anything
about horizons with practice in between; (a) says nothing about a conjunctive (all-components) rule beyond the
one direction.

## 6. Calibration on the issuing tail, not overall (sharpens P4) — `TailCalibration.lean`

**Setting.** Finitely many learner types with weights `μ ≥ 0`, a predicted mass `post` and a true rate `rate`
per type; the claim is issued to the types with `post ≥ τ`.

**Counterexample.** Two types of equal weight, predicted at 0.9 and 0.1, both true at rate ½: the posterior is
calibrated in the large (mean predicted ½ = mean true ½), yet at τ = 4/5 the issued type is true at rate ½
(`calibrated_overall_not_enough`).

**Statement.** If the posterior is calibrated on the issued region — the true mass there is at least the
predicted mass there — precision on the issued types is at least τ (`tail_calibrated_precision`;
division-free form `tail_calibrated_true_mass`).

**Consequence for P4.** P4 must be stated as calibration on the issuing tail `{mass ≥ τ}` (one-sided: true
rate there at least the mean predicted mass there), not as calibration overall. `P4_calibrated` in
`scoped_mastery_claim` is already stated that way, on the learners the claim is issued to; this result shows
why it has to be.

**Does not establish** that any estimator is calibrated on its tail, or how much data would show it; it
says nothing about re-reading the posterior over time (that is #7).

## 7. Issuing at the first crossing of repeated reads (backs P4 under repeated reads) — `SequentialIssuance.lean`

**Setting.** A finite population (weights `μ ≥ 0`, claim true on `T`); after `t` answers the learner's history is
`hist t ω` and the posterior is `post t ω`. The claim is issued at the first read `t < N` with
`post t ω ≥ θ t`, for any thresholds `θ t ≥ τ`.

**(b) Statement — proved, not assumed.** If histories refine over time (equal histories at `t` are equal at every
earlier read), the posterior is a function of the history, and it is the exact conditional probability of the
claim given the history under the true finite model (written `post t ω · mass(cell) = trueMass(cell)`, so
cells of mass zero impose nothing), then the first-crossing rule has precision at least τ
(`first_crossing_precision`; division-free `first_crossing_true_mass`). This is finite optional stopping,
proved directly: each set "first crossing at `t`" is a union of history cells (`cells_true_mass`), and those
sets are disjoint (`stoppedAt_disjoint`). The fallback hypothesis "calibrated at the stopping time" was not
needed.

**(a) Counterexample.** Three types of weight ⅓, the claim true for type 0 only; read 0 puts types 0 and 1 at
½, read 1 puts types 0 and 2 at ½. Each read alone is calibrated on its tail (predicted mass = true mass = ⅓,
precision ½ = τ), but issuing at the first crossing reaches all three types, with precision ⅓
(`misspecified_first_crossing`). The posterior is not the exact conditional probability of any history
structure, so (b) does not apply.

**(c) Approximately exact posterior (`first_crossing_approx`).** If the model's posterior is a function of the
history and is within η of the exact posterior at every read (uniformly, over a finite horizon), first-crossing
precision is at least τ − η (division-free: `first_crossing_approx_true_mass`). The bound τ − η is correct and is
attained: in a one-read world where no answer separates two equally weighted types, the exact posterior is ½, the
model says ¾ = τ, η = ¼, and precision is exactly ½ = τ − η (`first_crossing_approx_attained`). The proof applies
the cell argument of (b) to the exact posterior on the sets the model's first crossing selects; there, the exact
posterior is at least τ − η.

**For P4.** (b) shows that P4 survives a first-crossing issuing rule when the posterior is exact; (a) shows that
it can fail under that rule when the posterior is misspecified, even though every single read meets it; (c) shows
that a posterior within η of the exact one loses at most η.

**Does not establish** that LearnerSim's posterior is the exact conditional probability under the true model
(it is not, whenever the model is misspecified); (c) needs the closeness η to hold uniformly at every read, which no fit
establishes by itself; all three cover a finite horizon `N` only.

## 8. Credentials that hold many claims — `MultipleClaims.lean`

**Setting.** A finite probability space (weights `μ ≥ 0`, total 1) and `k` claims, claim `i` true on `E i`
with probability at least τ.

**Statement.**
- Union bound: all `k` are true with probability at least `1 − k(1 − τ)` (`all_true_union_bound`).
- Attained: `k = 2`, τ = ⅔, three outcomes of weight ⅓ and disjoint failures give probability ⅓ = 1 − 2·⅓
  (`union_bound_attained`).
- Independence: on a product of finite spaces with product weights, claim `i` depending on coordinate `i`
  alone, all are true with probability `∏ P(E i) ≥ τ^k` (`independent_all_true`).
- Positive dependence: two claims true on the same event of probability ½ are both true with probability ½,
  more than the ¼ of independent claims (`positive_dependence_beats_independence`).

**Does not establish** the dependence structure of any real credential's claims, or that the claims' events
are as stated; independence is modelled only as a product space, and positive dependence only by one example.

## 9. From the simulator to real learners (P6, a transfer premise) — `MasteryClaimTransfer.lean`

**Setting.** The simulated population `S.population` of `scoped_mastery_claim`, read as weights on a finite set of
learner types (each type's share of the list), and a real population: other weights on the same types, total 1. A
type fixes everything the pipeline and the world see, so a learner of a given type gets the same evidence, the same
issuing decision and the same truth in both populations.

**Statement (`scoped_mastery_claim_transfer`).** If P0 to P5 hold on the simulated population, someone is issued the
claim there, the two populations differ by at most δ in total variation, and the real population gives the claimed
types positive mass, then:
- the simulated precision `q_sim` is at least τ − ε (the core theorem, read as a precision);
- real precision is at least `q_sim − δ / mass_real(claimed)`, hence at least `τ − ε − δ / mass_real(claimed)`;
- over the whole population, the real mass of false claims is at most the simulated one plus δ.

**Attained (`scoped_mastery_claim_transfer_attained`).** Three types (right answer and claim true; right answer and
claim false; wrong answer). The simulated population is one learner of the first type and one of the third; a
concrete setting meets P0 to P5, and simulated precision is 1. The real population (¼, ¼, ½) is at total variation
¼, gives the claimed types mass ½, and has precision exactly 1 − ¼/½ = ½.

**Does not establish** a value of δ between LearnerSim's simulated learners and any real population, or that real
learners can be described by the simulator's learner types at all; that is the content of P6, which no result
here supports.

## 10. A competency that needs every component to pass — `ConjunctiveCompetency.lean`

The core theorem does not apply here: the event "every component passed" is not a single cut on one latent
quantity, so P2 fails. These results say what can be said instead, for `k` components.

**(1) Claim precision.** On the learners the conjunctive claim is issued to, if component `i`'s claim is true for a
share at least `τ i`, the conjunctive claim is true for a share at least `1 − Σ (1 − τ i)`, under any dependence
between components (`conj_precision`; on a whole population, `all_pass_lower`). Attained: two components each true
for ⅔ of the claimed learners, with disjoint failures, are both true for ⅓ (`conj_precision_attained`). Independent
components (a product space) give `∏ P(E i) ≥ ∏ τ i` (`independent_conj`).

**(2) False fails of true masters.** A learner who meets every component, observed once on each and passing
component `i` with probability `p i`:
- under independence passes all with probability `∏ p i` (`independent_conj`), at most every `p j`
  (`prod_le_each`); with every `p i = p ∈ (0, 1)` this is `p ^ k`, strictly decreasing in `k`
  (`equal_pass_strictAnti`) and tending to 0 (`equal_pass_tendsto_zero`);
- under any dependence passes all with probability at least `1 − Σ (1 − p i)` (`all_pass_lower`);
- requiring more components never raises the all-pass probability (`more_components_never_help`), and under
  independence a further component with `p j < 1` strictly lowers it when it is positive
  (`independent_more_components_hurt`).

**(3) Pooling.** Judging a component by the majority of `2m + 1` independent attempts, each passing with probability
`p` (`atLeast`, `exactly`: the count of passes, by conditioning on the last attempt; `exactly_closed` gives the
binomial form): the step from `2m + 1` to `2m + 3` attempts adds `C(2m+1, m) (p(1 − p))^(m+1) (2p − 1)`
(`majority_succ`). So for `p ∈ [½, 1]` the majority pass probability is at least the single-attempt `p` and does
not fall as attempts are added (`majority_ge_single`, `majority_mono`), and for `½ < p < 1` it rises strictly with
`m` (`majority_strict`): each component's false-fail falls. Pooled per component and independent across components,
a true master's all-pass probability is at least the single-attempt `∏ p i` (`pooled_conj_ge`).

**Does not establish** the per-component pass probabilities or precisions of any test, that attempts are
independent (practice and fatigue make them not), or anything for `p < ½`, where majority voting lowers the pass
probability. "At least `j` of `n`" for other `j` is defined (`atLeast`) but only majority is analysed.

## Files

| file | holds |
|---|---|
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | the toolchain, Mathlib `v4.19.0`, the base project `formal/` as a path dependency (for §9), the library `LearnerSimSupports` built with `-DwarningAsError=true` |
| `LearnerSimSupports/*.lean` | the ten files above |
| `Audit.lean`, `check_axioms.py` | the axiom audit over all 88 theorems, and its checker (the base project's, reading this `Audit.lean`) |
