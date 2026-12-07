# formal/supports/: supporting theorems for the mastery-claim theorem

A separate Lake package (toolchain `leanprover/lean4:v4.19.0`; Mathlib pinned to its `v4.19.0` tag in
`lakefile.toml` and `lake-manifest.json`). The base project in `formal/` stays dependency-free; nothing there
imports this package.

The top-level theorem in `formal/` is conditional: a scoped mastery claim issued by the pipeline is true for at
least τ − ε of the learners it is issued to, given five premises — P1, evidence strictly before the claim time;
P2, a strictly increasing domain curve; P3, the reader decides as the posterior-mass rule does; P4, the
estimator is calibrated within ε; P5, the claim's scope matches. The results here give sufficient conditions
for some of those premises, or say how far they carry. None of them shows that LearnerSim's code, a fitted
model or a real population meets its hypotheses.

    cd formal/supports
    lake exe cache get                                       # Mathlib's prebuilt .olean files
    lake build                                               # warnings are errors (lakefile.toml)
    lake env lean -DwarningAsError=true Audit.lean > axioms.txt
    python3 check_axioms.py axioms.txt                       # fails on a missing report or a non-standard axiom

CI runs both in the `supports` job of `.github/workflows/formal.yml`. All 32 theorems are fully proved (no
`sorry`) and depend on Lean's standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

## 1. The domain curve is strictly increasing (backs P2) — `DomainMonotone.lean`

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

## Files

| file | holds |
|---|---|
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | the toolchain, Mathlib `v4.19.0`, the library `LearnerSimSupports` built with `-DwarningAsError=true` |
| `LearnerSimSupports/*.lean` | the five files above |
| `Audit.lean`, `check_axioms.py` | the axiom audit over all 32 theorems, and its checker (the base project's, reading this `Audit.lean`) |
