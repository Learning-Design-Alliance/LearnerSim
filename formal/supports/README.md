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

CI runs both in the `supports` job of `.github/workflows/formal.yml`. All 520 theorems are fully proved (no
`sorry`) and depend on Lean's standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

The package also builds `LearnerSimSpec`, the spec of the simulator's code at version 1.1.0 (its definitions name
the code they specify and are tied to it by hash and by property tests; `LearnerSimSpec/README.md`). `Audit.lean`
audits its 93 theorems too, 613 in all.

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
- Upper bound: all claims are true with probability at most that of any one (`all_true_le`).
- The joint claim from its marginals: for any law and four events each of probability 9/10, all four hold with
  probability in [3/5, 9/10]; disjoint failures attain 3/5 and nested events 9/10 (`four_claims_frechet`). A claim
  that a learner succeeds in several scope cells together (contexts, delays) is therefore not entailed by per-cell
  rates above `1 − k(1 − τ)`: it needs a joint reading or an assumption.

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

## 11. Memory under M1: one loss path, the gap drop, the boundaries — `MemoryM1.lean`

A transcription, for one learner and one component, of `model/world.py` at version 1.1.0's simulator commit (D0074; release base: G9 5, M1, G9_GFIX 1):
`_g9_m1_ret` (`m1Ret`), `_g9_set_ret` (`setRet`), `decay_to`'s component step (`compDecay`, `decayTo`), G9_CONS 4's
`_g9_cons_move` and `_g9_cons_fall`, `_g9_m1_event`'s stability (`m1S`), `space`'s half-life (`spaceHalf`),
R30_RET_HALF (`r30Half`), the lesson half-life (`lessonHalf`) and GAP_DROP's drop (`gapDrop`). The limit is read as a
number at each step.

**1. One loss path.** After an event (ret 1) and a gap of `t` days with no event, away from the theta0 clip and above
the floor `F`, theta after the gap is `F + (theta - G (1 - exp(-t / S)) - F) / (1 + t / half)` (`decayTo_closed`,
proved on the transcription). It rises, at every gap length, with S (G9_M1_S1, G9_M1_M: `after_mono_S`,
`m1S_mono_S1`, `m1S_mono_m`), with the half-life (KC_HALF, SP_FAIL, R30_RET_HALF: `after_mono_half`,
`lessonHalf_mono_kc`, `spaceHalf_mono_spFail`, `r30Half_mono`), with the floor (FLOOR_FRAC: `after_mono_floor`,
`floor_mono_FF`) and with the CHAINC rate (`consKept_mono_K`). `one_loss_path`: when a change lowers theta after the
gap for every learner at every gap the readouts use, the long-gap drop deepens and summer loss grows. Two limits:
- BETA_LAMBDA lengthens the half-life for learners with `A > ENC_MID` and shortens it below
  (`lessonHalf_betaLambda_sign`), so the premise of `one_loss_path` can fail for it: readouts weighting learners
  differently can move apart.
- A joint change can move the two readouts apart, because they read different gap lengths (gaps of 60 days or more;
  the summer's 87, `summer_gap`): raising the floor while shortening the half-life lowers theta after 60 days and
  raises it after 87 (`joint_change_opposite_signs`).
The monotonicity is for the gap itself, from the state at its start; a parameter change also changes that state.
Re-exposures inside the gap are not covered.

**1b. GAP_DROP.** `drop` enters only the answer's eta, so only what that answer's probabilities decide: the help
request, the correctness (read by `space`, the G9 event and the gains) and, with R30_RET_HALF > 0, `p` itself. With
those decisions the same, the state and every readout of it are the same (`gapDrop_invariant_given_decisions`). Over a
run they are not: a draw between the two probabilities is a success without the drop and a failure with it
(`drop_flips_outcome`); the stability left is then `S1` against `T1 (1 + AS)` (`m1S_first_answer`), and theta after
the summer is strictly lower with the drop (`gapDrop_moves_summer`). **P13 is not invariant to GAP_DROP, GAP_STEP or
GAP_DOSE over a run**; it is invariant given the answer outcomes and help requests.

**2. Identifiability.** World (a) forgetting, theta falls by `Δ t`; world (b) warm-up, eta falls by `d t` on the day's
first answer. First answers tie exactly when `d t = a Δ t` (`first_answers_tie`). The test form separates them (it
reads theta: `test_form_separates`), and so do later answers in the same session (`later_answers_separate`).

**3. Boundaries.** As restated here (the pilot's own definitions were not available to this package):
- T1: a fall of ret never takes theta below `min(theta, theta0)` (`setRet_fall_ge`); it can take theta below the
  component floor (`setRet_below_floor`), by at most the labile fall `G (ret - new)` (`setRet_floor_slack`).
- The ceiling: a rise of ret and a consolidation move never take theta above the limit (`setRet_le_limit`,
  `consMove_le_limit`); where the cap binds the total `theta + G (1 - ret)` falls (`setRet_cap_binds`).
- I1: away from both clips the total is conserved (`total_conserved`); where the theta0 clip binds it rises by exactly
  the clip, at most `G (ret - new)` (`total_rise_at_clip`, `total_rise_witness`).

**Does not establish** anything about the full simulator's run beyond these rules: the help, learning and spacing
rules are read only through the decisions they take; the limit's coupling to theta is held fixed within a step; no
readout is computed.

## 12. Memory where the simulator runs: a long half-life and the theta0 clip — `MemoryReach.lean`

`joint_change_opposite_signs` (§11) needs a gap comparable to the half-life and theta, after the labile fall, above
both theta0 and the floor. This file covers the regions the runs are in.

**R1. The half-life's growth** (`space`, rule v7h, transcribed as `spaceHalf`). It never exceeds HALF_MAX
(`spaceHalf_le_max`). A success multiplies it by a factor in `[1, 1 + SP_G2]` (`success_factor_bounds`), so from below
HALF_MAX it never shortens it (`spaceHalf_success_ge`) and lengthens it by at most `1 + SP_G2`
(`spaceHalf_success_le`). A failure multiplies it by SP_FAIL (`spaceHalf_failure`). After `n` successes from `h0` it
is at most `min(HALF_MAX, h0 (1 + SP_G2)^n)` (`half_after_successes`).

**R2. The joint (floor, half) trade for short gaps.** With `t / half ≤ ε`, theta after the gap lies within
`ε (θ₁ − F)` below `θ₁`, theta after the labile fall (`after_near_labile`). So when `t / h ≤ ε` and `t / h' ≤ ε`, a
joint change of (floor, half) moves theta after the gap by at most `ε (θ₁ − min F F')` (`joint_trade_small`). The
witness of `joint_change_opposite_signs` has `t / h` of 60/25 and 87/25. At `t / h ≤ 1/10` the same floor change
moves theta by at most 1/10 of its distance to the floor (`witness_outside_region`).

**R3. Where the clip binds.** When the labile fall would pass theta0, theta after the gap is theta0, whatever the floor
and the half-life (`decayTo_clip`). Both drop out, so a joint change of them changes no readout of theta after the gap,
and the premise of `one_loss_path` holds with equality (`clip_joint_invariant`).

**R4. Below the floor, above the clip.** When the labile fall leaves theta at or below the floor, the component step
does nothing (`decayTo_below`). Theta after the gap is `θ − G (1 − exp(−t / S))` (`decayTo_below_floor`), G is not
shrunk (`decayTo_below_keeps_G`), and a joint (floor, half) change leaves theta unchanged while the fall stays below
both floors (`below_floor_joint_invariant`). In this region only S, set by G9_M1_S1 and G9_M1_M, moves the readouts
(`after_mono_S`).

**One labile parameter cannot set both readouts.** Any G9 event sets ret back to 1, and a lesson is one (`_g9_study`).
Away from the limit, that gives back the whole labile loss (`event_restores`). So a first answer after a long gap
with lessons in between reads the labile loss since the last lesson, over `t_d` days, while the lesson-free summer
reads it over all `t_s` days. For every labile part `G ≥ 0` and stability `S > 0`, with `t_d ≤ t_s ≤ n t_d`:
`ℓ_d ≤ ℓ_s ≤ n ℓ_d` (`labile_cone`, using `one_sub_pow_le`). The labile parameters move both readouts inside this
cone and cannot leave it. Targets asking for a first-answer loss of at least `a` with a summer loss of at most
`c < a`, or a first-answer loss of at most `b` with a summer loss of at least `c' > n b`, are met by no (G, S)
(`one_labile_cannot_set_both`). Synthetic witness: last lesson 9 days before, an 87-day summer (`n = 10`),
first-answer loss at most 0.02 and summer loss at least 0.3 (`labile_witness`). The readouts themselves are maps of
these losses (the drop through the answer's probability, P13 through the test form); the cone is in theta units.

**Does not establish** that the runs are in these regions. The ratio `t / half` and where the clip binds come from run
diagnostics outside this package; the bounds are stated for any `ε`.

## 13. Rival mechanisms: which observations tie them and which separate them — `RivalPairs.lean`

Each result compares a current form with a rival: **tied** (every setting of one is matched by a setting of the
other on the named channel), **separated** (they differ on a named observation), or **nested**. The models are the
smallest that carry each argument: second moments for correlations, one learner's state for memory.

**Coupling between two components.** On the pair's two variances and covariance (levels or year-over-year changes),
influence `X₂ = a X₁ + e₂` is a common-cause world (`influence_eq_commonCause`), and every common-cause world is an
influence world with a non-negative residual (`commonCause_as_influence`). Training one component and reading the
other separates them whenever the covariance is non-zero (`training_separates`). Shared opportunity (a class-level
input) ties with influence when the residual can absorb the within-class share (`sharedOpp_ties_total`); the
covariance within a class separates them (`within_class_separates`). Shared test content is a common cause on the
observed scores (`overlap_eq_commonCause`) and ties on apparent transfer too (`overlap_transfer_ties`); a probe of one
component alone separates it (`probe_separates`). A conjunctive gain (minimum or product of the prerequisites) is
separated from an additive one by a prerequisite at zero (`conj_separates_at_zero`); away from zero the product form
is additive to first order (`conjProd_local`).

**Forgetting by time or by interference.** Calibrated on school-term gaps the two tie (`interference_ties_on_term`);
over a summer with slower new learning, interference gives strictly less loss, for any strictly increasing loss map
(`interference_less_summer_loss`).

**The floor, the power law and spacing.** With no floor the current form is the power law `(1 + t/h)^(-c)` at
`c = 1` (`noFloor_is_power_one`). At `t / h ≤ ε` the floor moves theta after the gap by at most `F ε`
(`floor_effect_small`), so a power law with no floor ties with the floored form wherever gaps are short next to the
half-life. After a failure the success-weighted rule (v7h, with `SP_FAIL < 1`) shortens the half-life while the
gap-only rule (v7f) lengthens it (`failure_separates_spacing`).

**Summer loss or a test artefact.** A form artefact ties with loss and the same form at both ends separates them
(`form_artefact_ties`, `same_form_separates`). An artefact of the testing occasion ties with loss even on the same
form (`date_artefact_ties_same_form`); only a later occasion separates it (`second_occasion_separates`). This is the
same shape as forgetting against a warm-up decrement (§11).

**Carry-over.** A gain read against the cohort's own mean is unchanged by a deficit the whole cohort shares
(`gainMean_shift`); against a fixed reference, a shared deficit lowers every learner's gain (`gainFixed_shift_strict`).

**One gap.** The labile loss `G (1 − exp(−t / S))` at one gap matches any stability `S'` with some labile part
(`one_gap_tie`): one gap shows the loss, not `G` and `S` apart. Two gaps, one twice the other, do: equal losses at
`t` and `2 t` force `S = S'` and `G = G'` (`two_gaps_separate`), since the ratio of the two losses is `1 + exp(−t / S)`. The same holds for gaps `t` and `n t` with any whole `n ≥ 2` (`gaps_ratio_separate`): the loss ratio is
`1 + x + ⋯ + x^(n−1)` in `x = exp(−t / S)`, strictly increasing in `S`.

**Does not establish** the sizes: which ties hold to within the noise of a real target, and how large each separating
observation must be, are run questions. The coupling results are for two components and second moments.

## 14. A tacit stage, and motives over several activity systems — `TacitPolymotive.lean`

**A tacit stage.** One strength read through strictly increasing links gives no reversal between any two measures
(`one_strength_no_reversal`), and performance arriving before explanation follows from one strength with a higher
threshold for explaining (`lag_from_one_strength`), so a lag is not evidence of a stage. A familiarity term that adds
to recognition alone reverses recall and recognition (`familiarity_reverses_recall_recognition`), so that contrast
cannot tell a tacit stage from familiarity. On constructed responses familiarity does not enter and the one-strength
result holds (`constructed_no_reversal`); a store that adds to performance and not to explanation reverses them
(`tacit_reverses_perform_explain`). The separating observation is a performance-explanation reversal on constructed
responses.

**Several activity systems.** A best allocation of time under positive weights is on the Pareto frontier of the
systems' outcomes (`optimal_is_pareto`). Scaling all weights leaves the best allocations unchanged
(`optimal_scale_invariant`), so choices show only ratios of weights. Raising one system's weight cannot lower the time
it gets (`weight_raises_own_time`) and, with a fixed budget, cannot raise the other's (`weight_lowers_other_time`),
for any increasing outcome, without concavity.

**Does not establish** strict effects (those need interior optima and smooth outcomes), the sizes of any reversal at a
real target's noise, or which store or weights hold.

## 15. Uncertainty, ambiguity and faith — `UncertaintyFaith.lean`

**Protected values.** A lexicographic preference that puts one good first is represented by no weighted sum with
positive weights (`weighted_sum_trades_protected`): under a weighted sum a large enough gain in the other good always
buys a loss of the protected one, which the protected value never allows (`protected_never_traded`). Where every option
holds the protected good level, the two choose alike (`ties_when_protected_equal`).

**Faith as a high-precision prior; trust by source.** One update matches some constant learning rate
(`one_observation_tie`), but the prior's gain falls from the first observation to the second (`prior_gain_falls`).
Different trust in two sources moves the belief by different amounts on the same evidence (`source_trust_separates`).

**Ambiguity.** The maxmin value over a band of success chances is the value at its lower edge (`maxmin_value`), which
ties with a risk model holding that belief; narrowing the band at a fixed centre raises it (`narrowing_raises_maxmin`).

**Does not establish** which form learners hold, or the size of any separation at a real target's noise.

## 16. Claims on a parent from evidence on its children — `ParentClaims.lean`

**The summing rule** (a child's evidence increment, times the edge weight, added to the parent's Beta). Successes on one
child alone drive the parent's unmastered share below any `ε` (`sum_rule_share_vanishes`) and its total pseudo-count
past any bound (`sum_rule_total_unbounded`; a Beta's variance is at most `1 / (4 (α + β + 1))`, from `four_mul_le_sq`).
One observation that bears on two children, or reaches the parent by two paths, is counted more than once whenever the
path weights sum past 1 (`shared_observation_overcounts`).

**A derived parent.** A conjunctive parent is no more probable than any required child under any dependence
(`conj_le_each`; the lower bound `1 − Σ (1 − p i)` is in §10, `ConjunctiveCompetency`), so an unobserved required child
caps it. A compensatory parent's variance keeps each child's share `w j ^ 2 v j` (`compensatory_variance_floor`).

**The parent's own whole-task component and pair interactions.** A conjunctive parent that also requires an
integration component, measured only by whole tasks, is at most that component's probability whatever the children's
evidence (`integration_caps`), and a compensatory parent keeps its share of variance (`integration_floor`). A pair
interaction `I · min (x, y)` gives nothing while either child is at zero (`pair_term_zero_alone`), its joint gain exceeds
the sum of the gains alone (`pair_supermodular`), and no rule additive in the children reproduces it
(`additive_cannot_interact`).

**Does not establish** which meaning each edge carries, or how often the two rules disagree on real maps; those are
recovery-test and data questions.

## 17. Dissonance, belonging, and rational updating — `DissonanceBelonging.lean`

**What rational updating already gives.** A Bayesian unsure of a source's reliability trusts it less after it
contradicts a belief held above one half (`contradiction_lowers_reliability`), and two learners whose likelihood ratios
for the same message lie on opposite sides of 1 move apart (`bayes_polarises`). Source discounting and polarisation
therefore do not separate dissonance from rational updating.

**What separates them.** A variable outside the likelihood (self-affirmation, free choice, security of belonging)
leaves the rational update unchanged (`bayes_ignores_outside`) and raises the dissonance update strictly
(`dissonance_rises_with_outside`).

**Belonging.** With the threat growing with belonging to the community that holds a belief, updating falls as
belonging rises (`update_falls_with_belonging`), but every such update is a rational update under some prior precision
(`discount_is_a_precision`), so the relation ties with a strong prior unless prior strength is held fixed. Resolving a
conflict between two communities at quadratic costs, the least-cost belief change is `d c2 / (c1 + c2)`
(`split_identity`, `split_least_cost`, `split_attained`), and its share rises with the cost of loosening belonging
(`belief_share_rises`).

**Synthesis.** A new cognition that resolves the conflict at a fixed construction cost `F` costs less than the
least-cost compromise exactly when `d² > F (c1 + c2) / (c1 c2)` (`synthesis_threshold`), and the compromise coefficient
rises with each cost (`compromise_rises_in_c2`, `compromise_rises_in_c1`), so the threshold falls as both commitments
grow.

**Boundary spanners.** For conflicts of any distribution of size, a lower threshold cannot lower the probability of
synthesis (`lower_threshold_more_synthesis`). With `k` syntheses a period at cost `F` against recovery `ρ`, the budget
falls once `k F > ρ` (`budget_falls`) and is eventually exhausted (`budget_exhausted`); the sustainable rate `ρ / F`
falls as `F` rises (`sustainable_rate_falls`).

**Does not establish** that learners defend beliefs, or how large any discount is; those are literature and data
questions.

## 18. Rival mechanisms, round 2: item noise, the minimum form, gaps with an item offset, signs — `RivalsRound2.lean`

**Item noise (A4).** Two tests minutes apart share the carried part of their noise (`model/facts.py` v7p5's
accessibility `u`; `model/world.py`'s `w.idio`, static by default and drifting under RESP_PERSIST) and draw the rest
afresh. Making a piece of the fresh noise carried, each test's noise law unchanged, raises P(both wrong) whenever the
two tests' error chances move the same way with that piece (`carried_raises_both_wrong`, from a weighted Chebyshev
inequality, `cheb_weighted`), so P(test 2 correct | test 1 wrong) falls (`carried_lowers_second_right`; strictly when
the piece moves both, `carried_lowers_second_right_strict`). The piece is a finite mixture. For Gaussian noise at a fixed
total, raising the correlation of the two tests' noise is such a move; that reduction is assumed, not proved here. So
the persistent form gives the lower conditional exactly when it carries more of the noise; at the defaults
RESP_PERSIST does (`respPersist_carries_more`).

**The minimum form (A1).** Off the diagonal the minimum is exactly additive near the point, all weight on the smaller
prerequisite (`conjMin_local_additive`); on the diagonal no additive form matches it to first order
(`conjMin_diag_not_additive`); no single pair of additive weights matches a population holding both orderings
(`conjMin_population_separates`).

**Gaps (B).** Any two distinct gaps separate the labile part from its stability (`gaps_real_separate`, through the
rising secant of `x ↦ x^c`, `secant_rpow_strict`). With an unknown additive item offset (MF's next-item difficulty) two
gaps tie (`offset_two_gaps_tie`); three gaps `t, 2t, 3t` (`offset_three_gaps_separate`), or a same-day pair and two gaps
(`sameDay_offset_separates`), separate all three. The cone restated for MF's contrast (`cone_with_offset`); reading MF
without its offset overstates the pair's loss (`naive_reading_overstates`); a pair past the summer's length reverses
the cone (`late_pair_reverses`), and a mean over pairs with a share past it obeys both edges with a correction
(`cone_mean_with_late_pairs`).

**The floor and the half (B).** Above the floor a higher floor gives strictly more theta after any gap
(`floor_visible`); at one gap the floor and the half tie (`floor_half_one_gap_tie`), two gaps separate them
(`floor_half_two_gaps_separate`, labile part spent); a half at HALF_MAX hides where it started, KC_HALF included
(`cap_hides_half`).

**Signs through the answer (C).** `respond`, the known-state mixture of `answer`'s `p_of`, rises with theta wherever the
answer chance before it is at most `1 − SLIP` (`respond_mono`, `respond_strict`, `answer_follows_theta`). Above that a
rise in the known state lowers the answer (`known_rise_lowers_answer`; synthetic witness at SLIP .05,
`respond_witness_falls`), so a memory column's sign on MF and on the second answer can depend on the learner and item.
GAP_DROP's sign on the first answer is fixed (`drop_lowers_answer`). MF's item offset drops out of a column's change
(`mf_change_offset_free`).

**Does not establish** the Gaussian reduction of A4, how often answer chances above `1 − SLIP` meet a rising known
state in the runs, or how large any separation is at a real target's noise; those are run questions.

## 19. The rival backlog: which observation can tell each unbuilt rival from its current form — `RivalBacklog.lean`

A screen of the open `kind:rival` issues, in the manner of §13: each result compares a current form with a rival at
the smallest model that carries the argument and says whether they tie on a channel or which observation separates
them. Rivals that share an argument share a theorem.

**A per-unit parameter** (per learner, item, skill or task, its mean the current form's constant). One observation per
unit ties: the current form with the mean chance has the same one-observation law, and with a per-unit slope the
covariance is unchanged and the variance is matched once the current form's noise absorbs `v Var x`
(`slopeVar_absorbed`). Two observations on the same unit separate: both succeed with chance `E[p²]`, which exceeds
`(E p)²` by `w (1 − w) (p₁ − p₂)²` (`mixture_pair_gap`, `mixture_pair_separates`); a per-unit slope makes the spread of
`y` grow with `x²` where the current form's is flat (`condVar_heteroscedastic`, `condVar_incumbent_const`).

**Self-concept with no contrast.** Self-concept built from own achievement, a general self-view with equal covariance
with both achievements, and classical measurement error, regressed on the two observed achievements: the coefficients
solve the normal equations (`crossPath_normal_eqs`), and with `0 ≤ ρ < 1` the cross path and the far/matching ratio
are never negative (`noContrast_crossPath_nonneg`, `noContrast_ratio_nonneg`). A contrast term gives a negative one
(`contrast_solves`). So neither a suppression artefact nor a general factor plus noise reaches a negative far path.

**Common cause.** In the linear model `G = α V + e`, `B = β V + c G + e'`, the covariance of `G` and `B` given `V` is
`c Var(e)` (`partialCov_eq`), zero exactly when there is no direct path (`partialCov_zero_iff`).

**A trait against an autoregressive state.** Two waves tie: every lag-1 correlation is a pure AR(1)'s
(`trait_ar_two_wave_tie`). Three waves separate: an AR(1) has `r₁₃ = r₁₂²` (`ar_three_wave`), a trait share `τ` adds
`τ (1 − τ) (1 − φ)²` (`trait_gap`, `trait_three_wave_separates`).

**The shape of a conditional law.**
- An additive logit term moves accuracy by at most `exp(−η)` on an item at logit `η` (`additive_effect_le`). A state in
  the asymptote costs at least half its size on any item with `η ≥ 0` (`asymptote_effect_ge`), so easy items separate
  them (`state_on_easy_items_separates`).
- A product `affordance × sigmoid(appraisal)` has a site-by-intervention interaction equal to the product of the two
  differences, and a sum has none (`product_interaction`, `product_interaction_pos`, `additive_no_interaction`).
- The known state floors the error at `kn · SLIP` (`known_error_floor`), while a logistic response's error falls below
  any such floor at high level (`logisticOnly_separates`).
- Two (CR, MC) points always lie on some logit line (`two_points_fit`); a third need not (`three_points_no_line`).
- Two strictly monotone readouts of one scalar state are tied (`one_scalar_readouts`); two states decouple them
  (`two_states_decouple`).
- `response.lure_pick` with one lure among three wrong options gives the lure at least the share of each other wrong
  option, for any learner and any band of learners (`lure_modal`, `lure_modal_band`), so no band's modal wrong answer is
  a non-target option.
- `.5 min + .5 mean` differs from both `min` and `mean` when the components differ (`halfMinMean_between`).
- A curriculum-ceiling gain `G r max(0, 1 − θ/T)` is zero at `θ ≥ T` (`curriculumCeiling_zero`) where the attachment
  factor `1 − θ/L` keeps a positive gain below `L` (`attachment_gain_pos`).
- Across days, the current form's change in the answer logit after an error is not signed: it is `≥ 0` exactly when
  effort attributions' relief outweighs ability attributions' helplessness and the smaller gain
  (`postError_shift_nonneg_iff`, `postError_either_sign`). Within a sitting effort is fixed for the day, so the next
  answer reads only the smaller gain and the change is `≤ 0`: there its sign separates post-error-adjustment.
  **Correction (the spec of 1.1.0, `LearnerSimSpec/README.md`):** that within-sitting reading misses a channel. The
  `attempt` that records a misconception error on a trap item also calls `correct_error`, which can switch the
  fragment off for the rest of the sitting, so the next trap answer can be more likely right after the error than
  after a success (`LearnerSimSpec.SchoolDay.postError_within_sitting_positive`). Within a sitting the change is not
  signed either; only the effort part of the reading stands (`LearnerSimSpec.SchoolDay.taus_fixed`).

**A design variable the current form does not read** ties at equal values of the current form's own inputs
(`incumbent_ignores_design`).

**Spacing.** After a failure followed by the answer, M1F multiplies the half-life by at least 1 and v7h by
`SP_FAIL < 1` (`m1f_separates`); retention at any later gap is strictly increasing in the half-life
(`retention_strictMono_half`).

**Carry-over.** Logistic growth `r θ (1 − θ/L)` at two ceilings differs by `r θ² (1/L₂ − 1/L₁)`
(`ceiling_sensitivity`): second order in θ, so a slow history of the ceiling barely moves new content.

**Does not establish** the sizes: whether a separating observation is large next to a real target's noise, or whether
a registered target's band can be met, are run questions. The models are the smallest that carry each argument
(two-point mixtures, second moments, one learner's logit).

## 20. Target fingerprints, a curve pair, and two statements about representations — `TargetFingerprints.lean`

For targets on the issue list whose `discriminating` field is not `yes`: which mechanisms' terms can move the
target's statistic at all, from the update definitions with every constant symbolic. Only each statistic's definition
is used, never its band. `fingerprints_check.py` (in this folder) runs the assumptions against `model/world.py`'s own
functions: retrievability, the never-seen fast trace, the attempt logit seen by `world.logistic_resp`, and
`school_day`'s effort call.

**Same-day repeats (TREP0, TREP1).** In `world.attempt` the logit is
`item_eta_v(...) − drop + mem + idio[idx, item] + ZETA·tau + v8e4_es(...) − GAMMA_R·over + 0.5·assist + boost + ATT_ETA0`
(plus the D2 term), with `mem = MEM_FAST·exp(−lag/MEM_FAST_DAYS) + MEM_DUR·R` (`memTerm`, `retr`). Every term but
`mem` is either shared by all items of the learner's component in that call or static for the item within a day
(`idio` drifts only at the start of a school day, under `RESP_PERSIST`; `school_day` computes `tau` once per domain per
day and lowers it by `0.05` per slot). So the repeat's logit minus the same attempt's logit on a never-seen item is the
item term (`repeat_logit_gap`), zero for every lag, age, stability and other constant when `MEM_FAST = MEM_DUR = 0`
(`memTerm_ablated`, `repeat_logit_gap_ablated`), and positive whenever the fast trace is on (`memTerm_pos`). The
check script confirms on the real code path that the gap is exactly the item term in the release base and exactly 0
under `no_item_memory`. **But the statistics condition on the first meeting's outcome.** With item memory off the
repeat succeeds with its first meeting's probability, and selection on that outcome alone gives a repeat advantage
after a correct first meeting and a disadvantage after an error: `(Σ p)² ≤ n Σ p²` (`after_correct_ge`), strict when
the learner's items differ (`after_correct_gt`, via `pair_identity`), and `n Σ p(1 − p) ≤ Σ p · Σ (1 − p)`
(`after_error_le`). Any static difference between the learner's items makes them differ: the response residual
`IDIO_SD` (owner: observation-measurement), and item difficulty and discrimination as far as the statistic's
item-centring leaves them. So with item memory off TREP1 and TREP0 are still moved, and as defined they cannot single
out item memory. In the Lean model the pooled stratum, which does not condition on the first outcome, has no selection
term (`pooled_no_selection`).

**What the code does (a short run, not a band reading).** Release base and three variants, N 1500, 541 school days,
development seeds 0-2, `diag/row28_data.trep` on the maths log (mean over seeds, seed SE): base TREP1 +.091 (.003),
TREP0 +.023 (.007), pooled +.072 (.001); `MEM_FAST = MEM_DUR = 0` TREP1 +.028 (.002), TREP0 −.043 (.021), pooled +.011
(.007); `IDIO_SD = 0` TREP1 +.081 (.003), TREP0 −.002 (.011), pooled +.059 (.002); both off TREP1 +.030 (.007), TREP0
−.011 (.013), pooled +.023 (.003). The selection signs hold (TREP1 > 0 and TREP0 < 0 with item memory off). Two
assumptions of the model do not hold in the code: removing the response residual does not shrink TREP1 at this size, so
the selection runs mainly through other static item differences; and the pooled stratum is not zero with item memory
off, so something besides the item term separates a repeat from its matched new items. A likely source, not tested
here, is order within the day: a repeat always comes after its first meeting, so it follows more of the day's practice
gains and effort steps than the average matched first meeting. Until that is settled the pooled stratum is not a
fingerprint either.

**Effort against the pre-test (V8E_r_effort_pre).** `world.effort` is a sum of terms owned by different mechanisms
(motive, `0.4·pi`, class incentive, day state, engagement episode, goals, identity, helplessness, daily noise). Any
term that covaries with the pre-test moves the covariance (`cov_sum_drop`); any term that does not moves the
correlation by attenuation (`noise_attenuates`); the reliability readout `patterns.readout(x, .80)` scales it by `√rel`
and changes nothing else (`readout_scales`, `corr`). So at least two mechanisms move it whenever one term covaries
with the pre-test: it cannot discriminate as defined. In a run (N 1500, seeds 0-2, start of year 2) the effort terms
other than the day state and the engagement episode correlate with the pre-test at .37 to .40, the day state at −.03
to .02, and the engagement episode at .08 to .14: the day state acts by attenuation alone, the engagement episode
through the covariance too, so `no_state` moves both parts.

**The learning-curve pair.** With component gain `g` per practice and an item trace `h` per repeat, a world with half
the durable gain and an item trace stronger by `g/2` ties with the base world at every point of the repeated-item
curve (`curve_pair_ties`); a delayed answer on a new item, which carries only the component's gain at share `ρ`,
separates them by `ρ n g / 2` (`curve_pair_separates`, `curve_pair_separates_ne`), and through any strictly increasing
link the tie and the separation both survive (`curve_pair_separates_prob`).

**Representations.** Second moments carry no direction: every influence `X₁ → X₂` is an influence `X₂ → X₁` with a
non-negative residual on the pair's variances and covariance (`similarity_no_direction`, the pattern of
`RivalPairs.influence_eq_commonCause`), so a similarity read from them is the same both ways
(`symmetric_similarity_no_direction`). An orthogonal rotation `Q` (`Q Qᵀ = 1`) leaves the Gram matrix `H Hᵀ` unchanged
(`gram_rotation_invariant`) and every linear probe `w` on `H` has the probe `Qᵀ w` on `H Q` with the same scores
(`probe_rotation_equivalent`).

**Does not establish** the sizes of any channel, whether a modified statistic is estimable on a corpus, or anything
about the other targets on the list. The TREP model treats the first meeting and the repeat as having the same static
terms and compares a repeat with a never-seen item in the same call; terms that change between the two calls (the slot
step in effort, practice gains within the day) are shared with the matched new items, which is what the statistic's
same-window control is meant to remove; the run above shows it does not remove all of it.

## 21. Target fingerprints, second batch — `TargetFingerprints2.lean`

The issue list's remaining targets, in order of how few mechanisms could plausibly touch each. Here a fingerprint is a
mechanism whose ablation alone puts the statistic at its null, whatever every other constant is; mechanisms that only
change its size are named beside it. Each claim was checked on the code path with a short run in `fingerprint_runs/`
(development seed 0, or seeds 0 and 1, N 1500 unless stated).

| target | verdict | mechanism(s) | theorems |
|---|---|---|---|
| SM_slope | **fingerprint: effort-state** (`STAMINA`) | sign and null: `STAMINA` alone; size: anything that moves the response curve (the known state, for one) | `stamina_slope_zero`, `stamina_slope_nonpos`, `stamina_slope_neg`, `slopeNum_centred`, `term_nonpos`, `floored_monotone`, `floor_step` |
| P9_testing | **fingerprint: item memory** (the fact engine) | only the item-memory update rules; other mechanisms reach it only through the clock between the rounds and the final test | `arms_tie_of_same_update` |
| S1_harvesters | several | help-seeking-gaming (the gaming and help gates) and goals-behaviour (the careless gate and the harvest logit) | `gate_product_strict`, `harvest_two_owners` |
| G2_share_time | several | gaming time (help-seeking-gaming) and every other attempt's response time | `share_strict` |
| MF_longgap_drop, MF_longgap_vs_short | several | discrimination (confusion once the component is no longer cued), item memory, component forgetting | `retr_antitone`, `memTerm_antitone`, `gap_change`, `confusion_lowers` |

**SM_slope.** `world.test_score` draws each position's component, difficulty, effort noise and response noise
independently, so the positions are exchangeable but for `tau − STAMINA (pos − mean pos) / 10`. With `STAMINA = 0` the
expected slope is 0 for every other constant; with `STAMINA > 0` it is never positive, and it is negative when success
rises strictly with effort. Run (seed 0, day 120, 20 sittings): base −.0110 (SE .0004); `STAMINA 0` +.0002 (.0004),
and +.0002 to +.0005 with `GOAL_SCALE`, `USE_KNOWN` or `RG0` also set to their ablated values; with `STAMINA` on, `USE_KNOWN 0`
gives −.0140, and `FAM_REC 0`, `MIS_PREV 0` and `RG0 −50` give −.011 (sizes move, the sign and the null do not). **Code and
docstring disagree:** `patterns.stamina_stats` says position enters only as `ZETA × STAMINA`, but effort also reaches
success through the disengaged-guess floor (`tau < −1.8`): with `ZETA 0` the slope is −.0031 (.0004), not 0
(`floored_monotone`, `floor_step`). Both constants belong to effort-state, so the fingerprint stands.

**P9_testing.** The harness reads only `fact_recall_p` and `fact_update_stability`; typing is not taught
(`TAUGHT = (0, 1, 2, 3)`), so the five school days between the rounds and the final test touch no fact. Run (seed 0,
N 300, day 330, each ablation's constants set only for the harness call, with the rng state the harness draws from
held across its school days): every one of the 19 consolidate ablations gives .503 or .504 (the clock), against
`no_item_memory` .220, half `FACT_G_STAB` .290 and `R_EFF 0` −.176. Without holding the rng, the ablations spread from
.35 to .57: the school days consume a different number of draws, and the final test's draws then differ. That spread
is harness noise, not a mechanism. No ablation in `consolidate.ABLATIONS` touches the fact engine, so the
discrimination run could not single this target out; `no_item_memory` (or a fact-engine constant) is the ablation to run,
with the harness's draws held or many seeds.

**MF_longgap_drop.** Run (seeds 0 and 1, 360 school days; seed-to-seed spread about .02): base −.063, −.043; `KC_HALF`
1e6 (`no_forgetting`) −.063, −.042; item memory off −.057, −.030; `NO_DECAY 1` −.055, −.030; `NO_DECAY` and item memory
off −.069, −.028; those and `SIM_MAX 0` −.011, −.014. **Two disagreements with the target's tag
(memory-forgetting):** the consolidate ablation `no_forgetting` sets `KC_HALF` only, and in the release base
(`G9 = 5`) the labile part decays in `_g9_decay`, which `KC_HALF` does not reach; and with every decay off the drop
remains, most of it from confusion with neighbouring components once the component is no longer the one being
taught (`cued` in `world.attempt`).

**Does not establish** the remaining targets on the list, which this batch did not attempt, nor whether the two
fingerprints are estimable on a corpus.
## 22. Open proofs of 8 December: signs, MF's offset, age windows, four rivals, constant ranges — `OpenProofsSigns.lean`, `OpenProofsCL.lean`, `OpenProofsLD.lean`, `OpenProofsRanges.lean`

Each result models the code's call structure and timing, quotes the line each assumption rests on (in the theorem
docstrings), and is checked against the real code by a Hypothesis test or a short run (`tests/test_open_proofs_*.py`;
`OMP_NUM_THREADS=1 python3 -m pytest formal/supports/tests -q`; Z3 for the box arithmetic in
`tests/z3_constant_ranges.py`).

**The sign through the answer (C).** `p_of` reads theta in the logit (through `ability`) and in `known(θ / L)`. The
answer chance's derivative in theta is `kn' (1 − SLIP − q) + (1 − kn) q'` (`answer_hasDerivAt`), negative exactly where
`1.6 q (1 − q) < KN_K kn f (q − (1 − SLIP))` (`deriv_neg_iff`); a rise in theta can lower the answer by at most
`SLIP Δkn` (`respond_fall_le`). In a year of the real code, most of MF's after-gap answers sit above `1 − SLIP` and a
large share of them (and of the second answers after a gap) have a negative derivative, but the pooled rate for a
proportional or an additive rise in theta is positive (`pooled_hasDerivAt`; `test_after_gap_sign_is_mixed_but_mean_positive`).
So a memory column's sign on MF is the sign of a weighted sum, not of each term: a column that raises theta only near
automation can lower MF.

**MF's offset (B).** `short_item` draws each practice item uniformly from the component's pool, whatever the learner's
state, so the difficulty offset of a pair averages to zero over the pool (`pool_offset_sum_zero`) and a pooled mean of
contrasts reads the mean labile loss with no offset (`pooled_mean_offset_free`); in the run the offset's mean over MF's
long-gap events is sampling noise. A bounded offset widens the cone by its bound (`cone_with_bounded_offset`).

**Age windows (Ag).** At AGE_CYCLES 0 `w.adol` is False and age enters only as the year's starting age and through
capacity's growth: a run with the adolescence functions made to fail and another within-year age path is
byte-identical (`test_cycle0_run_reads_no_age_beyond_capacity`). So `no-age-input` and `grade-not-puberty` tie with the
current form on every target read in a cycle-0 run, and can differ only on the age runs' targets, read at ages
9.5 + 2c to 10.5 + 2c (`age_runs.py`). At cycle 1, before the middle-school move, puberty's autonomy gap is positive
exactly past onset (`autonomy_gap_pos_iff`) and a school-change trigger gives none (`school_trigger_gap_zero`). A
contrast loading that rises with age ties with a constant one at one read time (`relax_closed_form`,
`age_path_one_read_tie`) and is separated by two (`age_path_two_reads_separate`).

**Four rivals.** #300 (extraneous load as task design) is separated on the chunked route and under capacity
(`chunk_route_ignores_ext`, `rival_chunk_route_strict`, `presentation_contrast_vanishes`, `rivalB_separates`). #301
(context-dependent chunk retrieval) ties on every `attempt()` target, since every composite item has one context and is
cued (`riv_eq_cur`), and is separated on the rich tasks (`rival_mean_differs`, `cascade_mean_strictMono`). #316
(rate-only) is separated by an organiser against none; the rival predicts no organiser effect only if its hybrid gate
is also cut from the anchor (`rateOnly_organiser_zero`, `rateOnly_hybrid_separates`), and under G9 the effect shrinks
with delay without changing sign (`g9_excess_shrinks`). #319 (spacing-only, `D1_G = 0`) is separated by the
blocked-minus-interleaved confusion share at an uncued test with spacing equated (`confusionShare_separates`,
`spacingOnly_confusion_tie`); IL3's ordering does not separate it, through IL_D2's commonality term
(`d2_effect_grows_with_similarity`).

**Constant ranges.** A non-negative post-error change across days needs `p_e EFF_TAU ≥ p_a HELP_TAU`, whatever ZETA,
HELP_DECAY and the lag (`postError_lagged_nonneg_iff`, `postError_nonneg_needs`); the defaults sit on the negative side
when `p_a > p_e / 2` (`default_on_negative_side`), as the code's failure attributions give. A negative far path needs
the contrast loading above `ρ sm / (1 + sm − ρ²)` of the own loading (`contrast_crossPath_neg_iff`,
`contrast_threshold_le`); at world defaults that loading is V8E2_A, and KAPPA_SELF is not read. The autonomy constants'
region for the form's own claim is `AUT_ELEM − AUT_P < AUT_NEED0 ≤ AUT_ELEM − AUT_P / 2` (`aut_region`). The ranges
these imply are proposed to the calibration search, not written into `constants.yaml`.

## 23. Target fingerprints, third batch: arm contrasts — `TargetFingerprints3.lean`

Targets read as the difference between two randomised arms that differ in one treatment code path, then share five
school days and a fixed-form test (`patterns.ld_practice`, `tf_tg`, `le_transfer`, `z1_ai_arms`). `world.test_score`
reads no item memory, so a contrast reaches the test only through what the treatment leaves in the component level,
span and familiarity. The sense of fingerprint is §21's: the mechanism whose constants alone can put the contrast at
its null.

| target | verdict | mechanism(s) | theorems |
|---|---|---|---|
| LD_high, LD_low | **fingerprint on the gain path: response-and-within-task-learning** (`RE_C`, `FAIL_LEARN`, with `REC_LEARN`, `KT_FAIL_CREDIT` at their default) | familiarity-recognition and option-elimination change only the size | `gain`, `ld_null_of_flat`, `ld_guess_gap`, `ld_guess_gap_ne`, `effortBonus`, `effortBonus_strictAnti`, `effortBonus_zero` |
| TG_routine | several | the practice count (4 against 6: practice gain, effort, load), transfer-span (`SPAN_INV` against `SPAN_CASE`), lesson attachment through the ceiling | `two_channel_zero_iff`, `two_channel_needs_both` |
| LE_d | several | response-and-within-task-learning (`FAIL_LEARN` sets the restudy gain), the attempt-only factors (effort, load), transfer-span (the far test) | `two_channel_zero_iff` |
| Z1_answer_test | several; no ablation nulls it | `gen = 0` for an answered attempt is written in the code; the control's practice gain sizes the deficit | `attemptGain`, `answered_gain_zero`, `control_gain_strict` |

**LD, on the code path.** `ld_gain_check.py` (seed 0, N 1500, day 300) gives the same learners, on two branches,
`ld_practice`'s six attempts in recall and in recognition, and compares their gain in the component level. Under
`RE_C 0, FAIL_LEARN 1` the gap is exactly 0.0 for every learner, on both components, with familiarity and elimination on
or off. In the release base the mean gap is +.0012 (high) and +.0016 (low); with familiarity and elimination off it is
+.0004 and +.0008, not 0. `RE_C 0` alone flips the sign of the high component's gap (−.0003), so the mechanism has two
channels of opposite sign. **What the run on the statistic cannot show:** `arm_check.py` (seeds 0 and 1, every
consolidate ablation applied for the harness call, its draws held) gives LD_high −.017 and +.000 and LD_low −.066 and
+.031. The seed-to-seed spread is many times any ablation's effect, so a run on LD as defined is noise and could not
single out any mechanism; the paired gain is the readout that can.

**TG_routine and LE_d** are held-out statistics, so their values from the run are not recorded here (D0047). What
the run shows: TG_routine keeps its sign across both seeds, and the span setting, `G_LESSON 0` (through the ceiling
factor `1 − θ / L`, although the lesson gain is the same in both arms) and `RE_C 0` each move it while no setting nulls
it; LE_d changes sign between seeds, and `FAIL_LEARN 0` (which removes the restudy arm's gain) and `no_span` move it by
more than the seed spread. Several mechanisms in both.

**Does not establish** the draft rows, the targets left to other sessions (the self-concept regressions and the value
and goal correlations), or the rest of the list. On the gain path, LD's fingerprint holds; what the five school days
do with differences in success (misconception updates on errors, which the test does not read) is not modelled.

## 24. Target fingerprints, fourth batch: the self-concept regressions and the value and goal rows — `TargetFingerprints4.lean`

The issue list's self-concept regressions (BF, DC, RE) and its value and goal rows (V8E, G). A fingerprint is a
mechanism whose ablation alone puts the statistic at its null whatever every other constant is; mechanisms that only
change its size are named beside it. Constants stay symbolic; each statistic is judged by its definition. Every claim
was checked with `fingerprint_runs/sc_value_goal_run.py SPEC SEED` (N 1500, 360 school days, development seeds 0-1
unless stated; base seeds 0-5). It computes each statistic with its harness's own code and snapshot days and takes
every test sitting on a branch, so two SPECs differ only by their constants. Run values are means (seed SE); "paired"
values are the mean per-seed difference from the base on the same seeds.

| target | verdict | mechanism(s) | theorems |
|---|---|---|---|
| BF1_context, BF2_ratio | several | self-concept-comparison (`V8E2_LAM`), attribution-persistence (`AB_BETA`), observation-measurement (test error, with differences between classes) | `ols2_decomp`, `eiv_second`, `eiv_classmean`, `eiv_vanishes_iff` |
| DC1_near, DC2_far, DC2_gap, DC3_near_ratio, DC3_far_ratio | several | self-concept-comparison (`V8E2_A`, `V8E2_SIGMA`), effort-state / value-achievement (`V8F_AV`), observation-measurement (test error) | `ols_decomp`, `ols_direct_iff`, `eiv_matrix` |
| DC4_near_minus_far | several as defined; almost all self-concept-comparison | `V8E2_A` (and `V8E2_C`, `V8E2_PSI`); the broad aptitudes (`APT_S`) move it slightly | `dc4_equal`, `dc4_near_shift` |
| RE1, RE2 | several | observation-measurement (test error), self-concept-comparison (`V8E2_SIGMA`), `V8F_AV` | `ols2_decomp`, `re2_without_effect`, `re2_without_effect_pos` |
| RE4_coef, RE4_r | several | self-concept's carry-over and residual (`V8E2_SIGMA`, `RHO_SELF`, `V8E2_TAU`) and achievement's own persistence | `stab_two_owners` |
| V8E2_r_sc_pre | several | `V8E2_SIGMA`, `V8F_AV`, test error | §20's `cov_sum_drop`, `noise_attenuates` |
| V8E5_effort_on_value_given_sc | several | `V8F_AV`, and other effort terms that covary with value | `ols2_decomp` |
| V8E6_VS6_within_ar | several | each part of value: `V8E_PHI_U`, `V8F_CA`, `V8F_PHI_S`, and self-concept's `V8E2_A`, `V8E2_LAM`, `V8E2_SIGMA` | `phiHat_weighted`, `ar1_part_phi`, `phi_two` |
| V8E_C2_class_support | fingerprint candidate: value-achievement (`V8F_WC`); not proven | size: `V8F_CA`, `V8F_AV` | `ols2_decomp` |
| V8E_ach_to_value | several | value-achievement (`V8F_CA`), attribution-persistence (`AB_BETA`), `V8F_AV`, and a fourth route not identified | `shadow_diff`, `ach_coef_zero`, `ach_coef_single`, `ols2_decomp` |
| G1_pap, G1R_pap | several | goals-behaviour (`GOAL_SCALE`); in the code also peer-help-networks (`EXPLAIN_GOAL_SCALE`) and belonging-identity (`AE_GOAL_SCALE`) through the goal correlation | `papStep_odd`, `papIter_odd`, `scorr_neg_left`, `odd_mean_zero`, `goal_corr_mean_zero` |
| G3_pap | several | help-seeking-gaming (`GOAL_SCALE_HSG`, the gaming gate's drivers) together with any goal read | as G1 |
| G4_wa | several | goals-behaviour (`GOAL_SCALE`, `GOAL_SCALE_GB`, `HARV_WA`) and the ungated goal reads | as G1 |
| G2_heavy_ts | **fingerprint (null): help-seeking-gaming** (gaming off) | size: the gaming gate's drivers under `GOAL_SCALE_HSG` (value, frustration, prior standing, item hardness) | `any_window_strict`, `any_window_zero` |

**The regressions.** A population OLS coefficient is its direct path plus the regressors' share of every other path
into the outcome (`ols_decomp`; two regressors in closed form, `ols2_decomp`), and the direct path alone survives only
if every other path is uncorrelated with every regressor (`ols_direct_iff`). Self-concept in `world.weekly_beliefs`
tracks weekly practice accuracy (`zs = lam * z + (1 - lam) * zc`, l. 3752; `target = own + sigma * resid`, l. 3764;
the update, l. 3765), not the 40-item test the rows regress it on. So a test-error path is always there: a
partner-domain, far-domain or class-mean coefficient with no comparison term (`eiv_second`, `eiv_partner`,
`eiv_matrix`); a class-mean coefficient `a vu B / D`, positive when classes differ, opposite in sign to the
class-relative term (`eiv_classmean`); and a self-concept coefficient on later achievement with no path from
self-concept to achievement, `s ρ vt vu / D > 0` (`re2_without_effect`, `re2_without_effect_pos`). Runs (latent `@lat`
or observed readout `@obs`, as each target is scored):

* BF1_context@obs: base −.085 (.020); `V8E2_LAM 0` −.005 (.012); `AB_BETA 0` −.180 (.003); `V8E2_A`, `V8E2_LAM` and
  `AB_BETA` all 0 +.024 (.005), the positive phantom effect `eiv_classmean` predicts; the same on 400-item tests −.016
  (.017). BF2_ratio@obs follows: base −.264 (.066), `V8E2_LAM 0` −.016 (.037), all three 0 +.076 (.015).
* DC2_far@obs: base −.095 (.011); `V8E2_A 0` −.046 (.017); all three 0 −.054 (.007); `V8F_AV 0` −.016 (.007).
  DC2_gap@obs: base +.069 (.018); `V8E2_A 0` −.008 (.041); `V8F_AV 0` +.000 (.014); `V8E2_SIGMA 0` +.162 (.013).
  DC1_near@lat: base −.027 (.012); `V8E2_SIGMA 0` +.090 (.011); `V8F_AV 0` −.011 (.012); 400-item tests −.072 (.001).
  DC3_far_ratio@lat: base −.189 (.017); `V8E2_A 0` −.130 (.019); `V8F_AV 0` −.038 (.020).
* DC4_near_minus_far@lat: base +.036 (.005, 6 seeds); `V8E2_A 0` −.002 (.008); with `V8E2_A 0` also `APT_S .5` −.001
  (.008, paired on `V8E2_A 0` +.002 (.000)) and `C_COUPLING .3` −.006 (.003, paired −.003 (.005)); `V8E2_SIGMA 0`
  +.135 (.005). Only self-concept's update and its residual's group read the near pairing (`dc4_equal`,
  `dc4_near_shift`); two parts outside it are aligned with the pairing (the coupling matrix's science-maths and
  history-verbal weights, and the broad aptitudes) and move it here by less than .004.
* RE2: base +.110 (.006); 400-item tests +.065 (.003); `V8F_AV 0` +.090 (.007); `V8E2_SIGMA 0` +.307 (.008). RE1:
  base +.114 (.006); `V8E2_SIGMA 0` +.132 (.009); 400-item tests +.125 (.000); `V8F_AV 0` +.125 (.005). RE4_r: base +.592
  (.004); `V8E2_SIGMA 0` +.857 (.005); `V8F_AV` and `IDC`, `HELP_TAU`, `EFF_TAU`, `GOAL_SCALE` 0 +.541 (.005)
  (`stab_two_owners`); RE4_coef moves with them.
* V8E2_r_sc_pre: base +.294 (.011); `V8E2_SIGMA 0` +.604 (.021); `V8F_AV 0` +.257 (.015); 400-item tests +.353 (.011).
* V8E5_effort_on_value_given_sc: base +.293 (.009); `V8F_AV 0` +.042 (.016); with `IDC`, `HELP_TAU`, `EFF_TAU` and
  `GOAL_SCALE` also 0, +.049 (.015). The remainder is not from identity, helplessness or goals; its source is not
  tested here (class incentive and conduct `pi` are the effort terms left).

**Value's achievement part (V8E_ach_to_value).** The accuracy terms of self-concept's update cancel exactly between
self-concept and its accuracy-only shadow `f_bach` (l. 3765 and 3768; `shadow_diff`), so with `V8F_CA = 0` and
`AB_BETA = 0` (`attribute`, l. 4083) value (`v8f_value`, l. 2090-2091) reads no achievement. That is not enough for a
zero coefficient (`ach_coef_zero`): any path from value to achievement makes the test covary with value's persistent
part, which the start-of-year wave holds only in part. Runs (base 6 seeds, the rest 4): base +.099 (.007); `V8F_CA 0` +.049 (.007); also
`AB_BETA 0` +.037 (.003); also `V8F_AV 0` +.029 (.004).

**Within-person carry-over of value (V8E6_VS6_within_ar).** The statistic is the variance-weighted mean of its parts'
own carry-overs (`phiHat_weighted`); an AR(1) part's own carry-over is its persistence (`ar1_part_phi`); a second part
moves it whenever the persistences differ (`phi_two`). Value under V8F is a sum of parts with their own dynamics
(l. 2090-2091: the trait, the self-concept residual, the support deviation `v8_u` at `V8E_PHI_U` (l. 2097), the
achievement shadow, the state `f_S` at `V8F_PHI_S` (l. 2102)). Runs: base +.206 (.011); `V8E_PHI_U .5` +.121 (.009);
`V8F_CA 0` +.146 (.011); `V8F_PHI_S .5` +.189 (.001); `V8E2_SIGMA 0` +.167 (.028); `V8E2_A 0` +.192 (.013).

**Class support (V8E_C2_class_support).** Class-mean value reads class-mean support through `V8F_WC z(f_C)` in the
trait (l. 2107; `P - Pc` has class mean 0). Runs: base +.507 (.050, 6 seeds); `V8F_WC 0` +.066 (.073, 8 seeds; paired
−.398 (.039)); `V8F_CA`, `AB_BETA` and `V8F_AV` 0 move it by −.048 (.004). With `V8F_WC = 0` the statistic is at its
null within this run's resolution, but other routes exist in the code (support reaches identity, `BS_TEACH`, and
effort, `IDC`; class achievement reaches value through self-concept's cohort-relative part), so the fingerprint is a
candidate, not a result.

**The goal rows.** The goal states' weekly update (l. 3784, 3790) is odd in the goal draws for any pull
(`papStep_odd`, `papIter_odd`), and negating a variable negates the sample correlation exactly (`scorr_neg_left`). So
when no code path reads a goal, a goal's correlation with any outcome has mean 0 (`odd_mean_zero`,
`goal_corr_mean_zero`). **The `no_goals` ablation (`GOAL_SCALE 0`) does not remove every goal read.** The peer-explain
gate (`explains = ... & (g_best[:, MAP] > 0)`, l. 3038, scaled by `EXPLAIN_GOAL_SCALE × GOAL_SCALE_GB`, l. 3036) and
agentic engagement (`ae_now = 0.5 * g_map + ...`, l. 3891, scaled by `AE_GOAL_SCALE × GOAL_SCALE_GB`, l. 3884) read the
mastery-approach goal whatever `GOAL_SCALE` is, and the traits are correlated (`GOAL_CORR`), so the
performance-approach and work-avoidance rows keep routes owned by peer-help-networks and belonging-identity. The
gaming gate (l. 3179) reads no goal at all: `GOAL_SCALE × GOAL_SCALE_HSG` scales its drivers (value, frustration, prior
standing, hardness). Runs (4 to 6 seeds; paired on base): G1_pap base +.025 (.009); `GOAL_SCALE 0` paired −.026
(.004); every goal read off (`GOAL_SCALE`, `EXPLAIN_GOAL_SCALE`, `AE_GOAL_SCALE` 0) −.002 (.011), paired −.027 (.010);
the routes left at `GOAL_SCALE 0` are below this resolution. G4_wa, G3_pap and G2_heavy_ts are held-out
statistics, so their run values are not written here (D0047); the runs report only what moves them. G4_wa: moved by
`GOAL_SCALE 0` and by `GOAL_SCALE_GB 0`, and within one SE of its null with every goal read off. G3_pap: within one SE
of its null in the base itself at this run size, and with every goal read off or `GOAL_SCALE_HSG 0`, so its routes are
not resolved here. G2_heavy_ts: at its null with gaming off, `GAME_BASE −50` (`any_window_zero`); moved by `GOAL_SCALE_HSG 0` and,
paired, by `V8F_AV 0` (`any_window_strict`).

**Where the code disagrees with the model, or with an earlier guess.**
* `no_goals` (`GOAL_SCALE 0`) leaves two mastery-approach reads on (above); "goal effects on behaviour" off needs
  `EXPLAIN_GOAL_SCALE` and `AE_GOAL_SCALE` at 0 as well, or `GOAL_SCALE_GB` 0 together with `GOAL_SCALE`.
* With every comparison term off, DC2_far stays negative (−.054), not positive as test error alone would make it
  (`eiv_partner`). A test-only factor shared by the four tests (the test-importance motive `V8F_BI × f_m`, l. 4196) was
  the first guess; `V8F_BI 0` moves DC2_far by +.004 (.001), so it is not the cause. Practice effort's value weight is:
  `V8F_AV 0` takes DC2_far to −.016.
* V8E_ach_to_value keeps +.029 (.004) with `V8F_CA`, `AB_BETA` and `V8F_AV` all 0: a fourth route, not identified (a
  candidate, untested: perceived support, which value reads through `V8F_CP` and `V8F_WC` and which reaches achievement
  through identity).
* V8E5's remainder (+.049 with `V8F_AV` and the identity, helplessness and goal terms off) is not from the terms the
  model named.

**Proposed `discriminating` changes (for the band review; this section changes no target).** G2_heavy_ts: a null
fingerprint of help-seeking-gaming; no ablation in `consolidate.ABLATIONS` turns gaming off, so the discrimination run
could not single it out. V8E_C2_class_support: a candidate fingerprint of value-achievement (`V8F_WC`); the ablation to
add is `V8F_WC 0`, with more seeds. DC4_near_minus_far: carried almost wholly by self-concept-comparison (`V8E2_A 0`);
not a strict fingerprint. The rest stay as they are.

**Does not establish** the sizes of any channel beyond these runs, whether a statistic is estimable on a corpus, or
the source of the two remainders above. G3_pap's departure from its null is not resolved at this run size.

## 25. Target fingerprints, fifth batch: the board, attribution, refutation, the game, misconceptions, two population correlations — `tests/test_fingerprints5.py`

Rows of the issue list that a reading of the code and a test on it can settle. No Lean file: each claim is about what
the code reads, so it is checked on the code itself (`tests/test_fingerprints5.py`, N 300, a few days on a branch of a
built world). Where a statistic needs a year, `fingerprint_runs/attribution_run.py SPEC SEED N OUTDIR` and
`fingerprint_runs/population_run.py SPEC SEED N OUTDIR` run one at N 1000 on development seeds 0-2 and print seed means
(seed SE) with `summary OUTDIR`. AT1_d is held out: its run value is written outside the repository and `summary`
reports only whether its seed mean is more than three seed SEs from 0. Labels as in FORMAL-SCREEN: CODE-VERIFIED (a
test on the code), SYMBOLIC (an identity in the definition).

| target | verdict | mechanism(s) | evidence |
|---|---|---|---|
| N2_overall, N2_bottom | **fingerprint: peer-help-networks** (`VIS_COST = VIS_PAP = 0`) | size: goals-behaviour (`GOAL_SCALE` in the `VIS_PAP` term), `GOAL_SCALE_VIS`, `BOARD_TOP` | `test_board_read_only_in_school_day`, `test_n2_null_when_both_board_terms_off`, `test_n2_moved_by_each_board_term`; CODE-VERIFIED |
| AT5_d | **fingerprint: attribution-persistence** (`MS_W = 0`) | size: the attribution weights downstream of ability (`AB_BETA` and the persistence terms) | `test_mindset_read_only_in_attribute`, `test_at5_null_without_ms_w`, `test_at5_moved_with_ms_w`; CODE-VERIFIED |
| RF1_d | **fingerprint: misconceptions** (`RF_SC = RF_PRIM = 0`) | size: `MIS_K`, `MIS_PREV` and everything the case lesson moves | `test_rf1_arms_identical_without_rf_constants`, `test_rf1_each_rf_constant_moves_the_arm`; CODE-VERIFIED |
| C4_bottom, C4_top, C4_gap | **fingerprint: misconceptions** (`ABL_MIS = 1`); not nulled by `no_misconceptions` (`MIS_PREV 0`) | size: the error and practice terms that set how many errors there are | `test_c4_null_under_the_misconception_switch`, `test_c4_not_null_under_no_misconceptions_prevalence`; CODE-VERIFIED |
| N1_high | **fingerprint: peer-help-networks** (`PG_DAYS = 0`, the practice game off) | size: belonging-identity (`ident` sets the conformity rate) | `test_n1_null_without_game_days_and_moved_by_identity`; CODE-VERIFIED |
| AT2_r | **fingerprint: attribution-persistence** (`STAB_W = TASK_W = MS_W = CLIM_W = STYLE_GEN = 0`) | size: `STYLE_DOM`, `AB0` | `test_attribution_inputs_static`, `test_at2_domains_independent_without_shared_terms`; run: base +.440 (.012), shared terms off +.012 (.009); CODE-VERIFIED |
| AT1_d | single owner (attribution-persistence), **no constant nulls it**: the ability column's success bias is a literal | — | `test_success_bias_literal_in_ability_column`, `test_at1_draw_reads_outcome_through_the_literal_only`; run: more than 3 seed SEs from 0 in all three worlds, the three terms off included; CODE-VERIFIED |
| DV1_r_maths_verbal | several; no constant tried nulls it | self-concept-comparison (`V8E2_A`, which lowers it), coupling (the shared ceiling factor, `CEIL_B`, `CEIL_H`, `C_COUPLING`), and a route not identified that leaves about +.2 | runs below |
| V8F_TE1_r_effort_score | **fingerprint: effort-state** (`V8F_BI` → 0, a limit; at exactly 0 the motive is constant and the correlation undefined), while `V8F_BV = 0` as in the base | size: whatever sets how much test effort moves the score (`STAMINA`, the item terms) | `test_te1_trait_read_only_in_test_effort`; runs below; CODE-VERIFIED |
| PH_intrusive, PH_supportive | several (from the code; not run) | parental-help (`PARENT_HELP`, `HINT_AI`, `ANSWER_AI`); the optional practice that sets how many help events there are; the literal `0.8` that makes intrusive parents those of weaker learners, which reaches the residual gain through test error | code reading (world.py l. 1643-1645, 3515-3520; patterns.ph_parents) |

**The board (N2).** `w.board` is read once, in `school_day`'s optional-practice rate:
`opt_rate *= exp(-VIS_COST * hide * on_board + VIS_PAP * GOAL_SCALE * GOAL_SCALE_VIS * g[:, PAP] * (1 - on_board))`.
With `VIS_COST = VIS_PAP = 0` the exponent is 0 for every learner, so the board-on and board-off arms draw identically
and the contrast is exactly 0 (the test compares `opt_correct` over three days, byte for byte). Each term alone moves
it. No ablation in `consolidate.ABLATIONS` sets both; the discrimination run needs `VIS_COST=0,VIS_PAP=0` to see this
fingerprint.

**Mindset (AT5).** `w.mindset` is read only in `attribute`, through `- MS_W * ms` in the ability column. With
`MS_W = 0` the treatment is never read: the whole world state (every array and the generator) is identical with and
without it, so the statistic is a difference between randomised groups with expectation 0.

**Refutation (RF1).** `refutation_lesson` is `case_lesson`'s tell plus the `RF_SC` edit to self-concept and the
`RF_PRIM` scaling of the misconception set. With both 0 the two arms run the same code on the same draws.

**Misconceptions by level (C4).** `fires` returns zeros under `ABL_MIS`, so no error is a misconception error and the
bottom, top and gap shares are 0. `MIS_PREV = 0` (consolidate's `no_misconceptions`) still leaves misconception errors:
at priority 0 a trap fires whenever the readout draw falls under .5. That is why the discrimination run did not flag
it; the ablation should set `ABL_MIS=1`.

**The practice game (N1).** `practice_game` with no game days returns 0 and writes nothing. Identity enters only as the
conformity rate `sigmoid(2 * mean ident)`, which moves the size.

**Attributions (AT1, AT2).** The style, mindset and error climate are each written once, in `build`, and
`attr_counts` is read by no dynamics. The ability column is `AB0 + style - MS_W * ms + stab + where(y, 0.5 + SSB, 0)`.
With the shared terms off (`STAB_W`, `TASK_W`, `MS_W`, `CLIM_W`, `STYLE_GEN`) each domain's categories read only that
domain's own style and draws, so the between-domain correlation AT2_r has expectation 0. The literal success bias
stays in the ability column after `SSB = 0`.
So no constant takes the outcome contrast, AT1_d, to its null; naming the literal as a constant would
make attribution-persistence its fingerprint (#474).
#474 did that: the lift is now `AB_SUCC` (default unchanged, byte-identical runs, `checks/test_named_literals.py`), and
with `AB_SUCC = SSB = STAB_W = TASK_W = 0` the category draw no longer reads the outcome
(`test_at1_draw_ignores_outcome_with_ab_succ`), so attribution-persistence's constants alone null AT1_d. The
assisted attempt's literals in P4's route (§26) are `ASSIST_ETA` and `ASSIST_STEPS`.

**Runs.** Seed means over development seeds 0-2 (seed SE), N 1000, one school year.

* AT2_r: base +.440 (.012); `STAB_W`, `SSB`, `TASK_W` 0 +.469 (.021); the shared terms off +.012 (.009).
* AT1_d: held out; in all three worlds its seed mean is more than three seed SEs from 0.
* DV1 on the latent self-concepts (the registered readout adds independent noise per domain, which scales it but cannot
  move it off or onto 0): base +.225 (.022); `V8E2_A 0` +.270 (.020); the shared ceiling factor off (`CEIL_B`, `CEIL_H`
  0, `C_COUPLING .05`) +.213 (.017); both +.263 (.020); `V8F_BI 0` +.225 (.022); also value's routes off (`V8F_AV`,
  `V8F_CA`, `AB_BETA` 0) +.240 (.022). The far comparison pushes the two self-concepts apart, as Marsh's model says;
  what holds them together at about +.2 is not one of the constants tried (a learner-level factor shared by the two
  domains' practice accuracy is the likely route, not tested here).
* V8F_TE1: base +.118 (.046); `V8E2_A 0` +.138 (.056); the shared ceiling factor off +.102 (.036); `V8F_BI 0`
  undefined (constant motive), as the test says.

## 26. Target fingerprints, sixth batch: chess against typing, formats, discussion, and the level rows — `tests/test_fingerprints6.py`

The remaining rows with a built statistic. As in §25 each claim is about what the code reads and is checked on the code
(`tests/test_fingerprints6.py`, 10 tests, N 300); P8's claim is an identity in the definition (SymPy). Almost every row
here is held out: no statistic is computed in the tests and no run value is given. Labels as in FORMAL-SCREEN.

| target | verdict | mechanism(s) | evidence |
|---|---|---|---|
| P3_d10 | **null by construction: no mechanism moves its expectation** | the two arms (chess, typing) are exchangeable in the code; `APT_S > 0` (coupling's broad aptitudes) is the only place that tells them apart, and only through second-order terms | `test_p3_domains_named_only_in_enumeration_and_aptitude_grouping`, `test_p3_no_domain_specific_constant_or_branch`, `test_p3_untaught_domains_carry_no_structure`; CODE-VERIFIED |
| LA_r | **fingerprint candidate at its null of 1: familiarity-recognition** (`FAM_REC = 0`) | the true-score correlation is exactly 1 there; the statistic's split-half disattenuation is an estimator, so its value at the null is 1 up to that estimator's bias (not proven) | `test_la_formats_share_q_on_the_same_draws`, `test_la_mc_affine_in_q_without_familiarity`, `test_la_floors_keep_the_affine_map`; CODE-VERIFIED, SYMBOLIC |
| M1_neither_gain | **null when discussion changes no state** (`ROLE_GAIN_SOCIAL = 0`, `REFUTE_DISC = 0`, `MIS_PASS_DISC = 0`): a fingerprint of discussion learning, whose constants are split between discussion-persuasion (`REFUTE_DISC`) and the shared table (`ROLE_GAIN_SOCIAL`, `MIS_PASS_DISC`) | size: discussion-persuasion's `CO_CONSTRUCT`, `SWITCH_K`, `ARG` | `test_m1_discussion_changes_no_state_without_its_learning_terms`, `test_m1_discussion_changes_state_at_release`; CODE-VERIFIED |
| P4_novice | several; **no constant nulls it** | cognitive-load (`GAMMA_R` and capacity, with a literal two steps removed) and a literal `0.5 * assist` on the logit; the gain halving on automated components | `test_p4_assist_literal_on_the_logit`; CODE-VERIFIED |
| P8_pre_gain | several | `cov(pre, post - pre) = cov(T1, G) - var(e1)`: observation-measurement's test error against every term that makes growth depend on the starting level (coupling's limits, the item and component terms) | `test_p8_pre_gain_covariance`; SYMBOLIC |
| P8_pre_post_dis | several (code reading) | it estimates the latent correlation `corr(T1, T2)`: every term that makes gains differ between learners lowers it, and the reliability estimates add their own bias | — |
| SL1_err | several (code reading) | known-state (`SLIP`, `KN_K`: the known state is a logistic in the level, so automated learners are partly in the unknown state), the response model's noise (`IDIO_SD`, effort, occasion), confusion with neighbours (`SIM_MAX`), noticing | — |
| P1_share, P1_share_1101b | several (code reading) | a ratio of the predictive gain of a general level to that of the components; coupling (`C_COUPLING`, the shared ceiling factor) sets the general part, every component-specific term the rest | — |
| P7_item_ratio | several (code reading) | item memory's decay, plus component learning between the first and the repeated attempt and the within-day channel §20 found | — |
| P10_spurt, P10_var_ratio, T1_dip_share | several (code reading) | chunking (`DISC_H0`, `PK0`, `PROF0`, `IMPASSE`) and every term that makes accuracy trend with practice around the discovery day | — |
| IAFM_theta, IAFM_theta_below_mastery, IAFM_delta, IAFM_delta_positive | several (code reading) | an intercept and a slope fitted to the attempt log: every term in the response model and every learning term | — |

Not attempted: T2b_item_value_lrr (its harness, `diag/row35_sim.t2b_family`, reads the research repository's
`triage_checks` and needs its own reading); ES_day_carry_r and persistence_1y (no fingerprint issue; persistence_1y has
no harness function). M4N_isolates has no fingerprint issue either; its value with no help events is 1.0 by the
harness's empty branch.

**Chess against typing (P3).** `CHESS` and `TYPING` appear in `world.py` only in the domain enumeration and in the
broad aptitudes' grouping, which is read only when `APT_S > 0` (0 in the release base). Neither domain is taught, carries
a misconception or a composite, and no module constant is indexed by domain. Training one or the other therefore reaches
maths and verbal by the same code with exchangeable draws, so the difference in gains has expectation 0 whatever the
constants: the discrimination run's ablations move it only by noise. A per-seed value is not 0, because the two domains'
component difficulties are drawn once per world.

**Formats (LA).** On the same draws the multiple-choice and constructed-response tests compute the same production
probability `q` (the test spies on `response.observed`). Multiple choice then gives `c + (1 - c)(q + (1 - q) FAM_REC fam
(1 - lure))`; with `FAM_REC = 0` that is affine in `q`, and both floors (a disengaged guess, a confusion) keep the map
(chance on multiple choice, 0 on constructed response). So the two true scores are linearly related and correlate 1.
Familiarity adds a term that varies with each learner's familiarity, which is what takes the statistic below 1.

**Discussion (M1).** A discussion changes a learner only in `_discussion_learning`: a gain `G_PRACTICE *
ROLE_GAIN_SOCIAL` for a learner who moves to the right answer, a refutation of the misconception scaled by `REFUTE *
REFUTE_DISC`, and on trap items a pass of the misconception at `MIS_PASS_DISC` (the shared `MIS_PASS` when negative).
With the three at 0 nothing changes, so the discussion and control classes are one untreated world and the statistic is
a difference between randomly assigned classes.

## 27. Observation ties for knowledge structures: design support, gate arity, stores, rates, self-selection, covariance, merges and projections — `ObservationTies.lean`, `MergeExactness.lean`, `ProjectionBound.lean`

Each result says whether a channel under a design can separate two structures, or what a coarser description of a
structure costs. They are statements about the small generic models defined in each file; every numeric witness is
synthetic, and none says that a real design, corpus or fitted model meets the hypotheses.

**Design support** (`ObservationTies.pathProb_congr`, `obsLaw_congr`). A design picks an action with probability
`π t s a` (it may read the latent state: gated on mastery, self-selected, or randomised); a kernel moves the state.
If two kernels agree at every (state, action) the design can choose with positive probability, every channel has
the same law: whatever it reads (states, actions, a noisy grade of either) and over any number of steps.

**Gate arity** (`gated_tie`, `gated_and_or_add_none_tie`, `mapA_tie`, `mapA_or_none_tie`). Three skills; the third's
rate is a gate of the first two's mastery: AND, OR, compensatory (`r` times the share mastered) or none. A design that
offers the third skill only when both others are mastered ties all four gates with one rate, on every channel. A
design that waits only for the first skill ties OR with no prerequisite.

**Pairwise marginals** (`and_clause_pairwise_certified`, `parity_preserves_pairs`, `or_clause_not_pairwise_certified`,
`pairs_differ_by_parity`, `or_clause_pairwise_certified`).
For a law on three binary skills, adding any multiple of the parity direction (+1 on odd cells, -1 on even ones) leaves
every pairwise marginal unchanged. So a law with at least ε > 0 on each even-parity cell (an OR clause, for one) is
matched on all pairs by a law that puts positive mass on the dependant alone; while a law that never shows the
dependant without the first prerequisite pins that zero in one pairwise marginal, so every nonnegative law with the
same pairs keeps it. A pairwise structure read always certifies an AND clause. It cannot certify an OR clause when all
four even-parity cells have mass. When one of them is empty it does (`or_clause_pairwise_certified`): two laws
with the same pairs differ by a multiple of the parity direction (`pairs_differ_by_parity`), so any other law with the
same pairs that shows the dependant alone would need negative mass in that cell.

**Serial and parallel stores** (`serial_eq_parallel`, `transfer_eq`, `impulse_eq`, `disruption_separates`,
`twin_weight_mem_iff`). In discrete time a fast store (retention `α`) consolidating at `γ` into a slow store (retention
`β`) has the same summed readout as two independent stores receiving `1 - w` and `w` of the input, `w = γ / (β - α)`,
for every input schedule. In continuous time (`a = c + lf`, `b = ls`, `w = c / (a - b)`) the transfer functions are
equal and the serial impulse response solves the serial equations and equals the parallel one. Removing a share `q`
of the fast store at `τ` separates them by `-q w e^{-aτ - bd}` at `τ + d`. A twin weight in [0, 1] exists exactly
when `ls ≤ lf` (positive rates).

**A product of two rates** (`product_tie`, `product_jacobian_minor`). A kernel depending on two rates only through
their product ties every pair with the same product, on every channel; the Jacobian of any two such observables in the
two rates has a zero 2 × 2 minor.

**Self-selection** (`twin_logged_eq`, `twin_ate`, `selfselect_true_ate`, `selfselect_twin_ate`). Every world with
strata that choose help at different rates has a one-stratum twin with the same logged (choice, outcome) law (given a
help share strictly between 0 and 1), and the twin's effect is the naive difference of logged rates. In the example
(two equal strata choosing help at 1/10 and 9/10) the effect is +3/20 and the twin's is -29/100.

**Covariance and susceptibility** (`snapshot_twin`, `var_twin_lag0`, `var_twin_lag1`, `influence_spillover`,
`factor_twin_lag0`, `factor_twin_lag1`, `factor_twin_lag2_separates`, `factor_twin_spillover`,
`factor_twin_noise_posdef`). Every stationary covariance is that of a world with no influence. Any invertible lag-0
covariance and any lag-1 covariance are matched by the autoregression `A = S1 S0⁻¹`. The lemmas do not show that the
implied shock matrix `S0 - A S0 Aᵀ` is a covariance. It is one when `S0` and `S1` come from the same stationary process
(a standard fact, not proved here); `factor_twin_noise_posdef` shows it for the example. A common factor (loadings
(1, 1), autocorrelation 1/2, unique variance 1/2) with no spillover is matched at lags 0 and 1 by an autoregression
with a positive definite shock covariance and spillover 4/11; lag 2 separates them. The influence world
`A = [[1/2, 0], [1/4, 1/2]]` has spillover 1 where its snapshot twin has 0. (`RivalPairs` §A1 gives the two-variable
influence and common-cause tie on second moments.)

**Merging two skills** (`MergeExactness`: `subset_step`, `eligible_mono`, `step_mono`, `run_mono`, `augment`,
`reach_univ`, `exact_run`, `exact_injective`, `and_merge_not_injective`, `and_merge_not_exact`). For an antimatroid
(learning space) on a finite skill set, with single-skill offers: eligibility is monotone; a feasible state can always
add a skill and reach the full state using only skills it lacks. A map of states that is exact for single-skill offers
(states with one image move to states with one image) and shows whether the full state is reached is one to one on
feasible states. An AND merge of two distinct skills (mastered when both are) identifies the largest feasible state
lacking both with that state plus the one it can add next, so it is never exact for single-skill offers, in any
antimatroid. Macro offers can restore exactness for some structures; that is not covered.

**What a `k`-ary map costs** (`ProjectionBound`: `cost_le`, `cost_spec`, `cost_le_of_subset`, `gap_witness`,
`cost_gap_le`, `sharp_mem_iff`, `sharp_union_mem`, `sharp_access`, `sharp_empty_mem`, `sharp_univ_mem`,
`sharp_inJoin`, `sharp_cost`, `full_cost`). A state is in the join of a family's `k`-ary projections when it agrees on
every `k` skills with some feasible state. If the family is closed under union, the fewest skills to add to reach a
state containing a goal skill exceeds that read from any family inside the join by at most `n − k` (`1 ≤ k ≤ n`). The
bound is attained: in the learning space where the goal needs any `n − k` other skills, every state is in the join of
the `k`-ary projections, the goal costs `n − k + 1` from the empty state, and the join reaches it in one offer.

**Does not establish** a sample size for any separation, that any estimator recovers a separable quantity, the
fixed-design arm count for certifying a shortest curriculum, or anything about stochastic gates, repeated offers or
noisy projections.

## 28. The route of a correct answer, and success with a scaffold but not without — `RouteProvenance.lean`

**Setting.** An attempt is answered independently or through an external route (a supplied, copied or tool-generated
answer, a guess, help that gives the answer). `RouteLaw` is a law on (route, scored outcome, independent potential
outcome `Y_I`) with `Y = Y_I` on the independent route; `obs` is the scored success rate, `ext` the external share,
`indep` the independent success rate `P(Y_I = 1)`. `PairLaw` is a law on (success with a defined scaffold, success
unaided), both potential outcomes for one task; `zpdShare` is the share that succeeds with the scaffold and not without.

**Statement.**
- Whatever the dependence between route and `Y_I`, `obs − ext ≤ indep ≤ obs + ext` (`indep_bounds`), and both ends
  are attained when `ext ≤ obs` and `obs + ext ≤ 1` (`indep_lower_attained`, `indep_upper_attained`): at 9/10
  observed and a 1/10 external share, independent success is in [4/5, 1] (`example_nine_tenths`).
- A route whose answers are scored correct (a lucky guess): `obs − ext ≤ indep ≤ obs` (`correct_route_bounds`); the
  reading "a learner on that route could not have done the task" is exactly the lower end (`correct_route_cannot_do`).
- If `Y_I` has the same rate on both routes, independent success is the independent route's success rate
  (`indep_of_route`).
- `max(0, s − u) ≤ zpdShare ≤ min(s, 1 − u)` from the two marginals (`zpd_bounds`), the lower end attained when
  `u ≤ s` (`zpd_lower_attained`) and the upper when also `s + u ≥ 1` (`zpd_upper_attained`); at s = 9/10, u = 3/5:
  [3/10, 2/5] (`example_zpd`). `zpdShare = s − u` when nobody succeeds unaided and fails with the scaffold
  (`zpd_monotone`).

**Does not establish** that any corpus has a known external share, which routes count as external for a given claim
(set by the claim's attribution: accessibility support is not solution assistance, and AI collaboration can be the
target competence), that a scaffold is monotone, or that success with a scaffold causes later independent success
(that needs randomised scaffold offers with a delayed unaided probe). Nothing here supports an inference of misconduct.

## 29. Coarse grains: claim sufficiency and lumpability — `Lumpability.lean`

**Setting.** A coarse grain is a map `φ` from fine learner states to coarse ones; a kernel `P` on the fine states is a
transition under one action. `blockMass φ P x u` is the mass row `x` puts on the fiber of `u`. `φ` is **strongly
(ordinarily) lumpable** for `P` when states in one fiber put equal mass on every fiber (Kemeny & Snell, *Finite Markov
chains*, 1960, ch. 6). `stepLaw`, `push` and `coarseStep` step a law, take its image, and step a coarse law.

**Statement.**
- Lumpable exactly when the fiber masses factor through `φ`: `blockMass φ P x v = Q (φ x) v` for some coarse kernel
  `Q` (`exists_coarse_kernel`, `lumpable_of_coarse_kernel`).
- Then for **every** initial law and every horizon, the image of `n` fine steps is `n` coarse steps of the image
  (`push_step`, `push_iter`): the grain evolves as a Markov chain of its own.
- For a deterministic transition `T`, lumpable exactly when `φ x = φ y → φ (T x) = φ (T y)` (`det_lumpable_iff`,
  `det_blockMass`).
- In a toy with two components at levels {0, 1, 2} and a composability bit (practise either component; integration
  turns the bit on once both are at least 1; the target needs both at 2 and the bit), the grain "sum of levels plus the
  bit" keeps the target (`toy_claim_sufficient`), does not commute with practising one component ((0, 2, 0) and
  (2, 0, 0): `toy_not_commuting`), and 10 of the 18 states lie in a fiber some action splits (`toy_ambiguous_card`).
- With the gain `a (1 − l/T)` and no coupling, the chance that a random component of a skill rises is
  `a (card − S/T)` over the card, a function of the skill's total `S` alone (`uncoupled_rise`), so the skill average is
  lumpable for single practice. With coupling `c ≥ 0` in the limit (`2 + c l'`), the states (1, 1) and (2, 0) of one
  total agree only at `c = 0` (`coupled_rise_eq_iff`, `a > 0`).

**Does not establish** weak lumpability (Markov from some initial laws only), that a grain is lumpable for any action
menu other than the one checked, anything about the simulator's continuous state beyond the discretised toy, or that a
lumpable grain is the coarsest one.

## 30. Coarse grains that keep probabilities, answers and histories — `JointAbstraction.lean`

**Setting.** `exists_coarse_kernel` (§29) returns some matrix on the coarse labels. When `φ` misses a coarse label that
matrix has a row of zeros there, so it need not be a table of probabilities. A step here is a kernel `J a s (o, s')` on
what is seen and the next state together. `Certified f q J` says that states and actions sharing a label under `q` and
`f` give the same law of (seen, next label); `CertifiedVia f q J K` names the coarse kernel `K`.

**Statement.**
- A stochastic fine kernel whose grain is lumpable has a **stochastic** coarse kernel (`exists_stochastic_coarse_kernel`,
  with actions and observations `exists_stochastic_certificate`). Its rows are fixed on labels some fine state has
  (`coarse_kernel_unique_on_image`); a row on an unused label is a choice, not a finding.
- The joint condition is §29's lumpability of an ordinary kernel on (seen, state) pairs (`certified_iff_augmented`).
- Two certificates compose when the middle states, actions and observations are the same types (`certified_comp`).
- For any policy that reads the past actions, the past answers and the current coarse label (not the fine state, nor
  past labels unless the answer records them), histories have the same law under both kernels (`push_fineW`), and every
  quantity computed from the history and the last label has the same mean (`expect_eq`).
- If each step is within `ε` in summed absolute difference, `n`-step history laws are within `n ε` (`history_error`).
- `factor_not_stochastic`: a lumpable grain with an unused label and a coarse matrix that is not stochastic.
  `claim_kept_and_lost`: one claim the grain keeps and one it does not.
- `marginals_agree`, `not_certified`: a grain that keeps the law of the answer and the law of the next label and loses
  their joint law; `certified_with_mode`: adding the hidden mode restores it.

**Does not establish** that any grain of the simulator is certified, anything about a policy that reads the fine state,
anything about one learner from a bound on a law, or that a claim calibrated on everyone stays calibrated on learners
picked by their results.

## 31. Four results in their wider form — `FullStatements.lean`

- **Gate ties for curricula that remember.** §27's curriculum reads the step and the current state;
  `design_cannot_remember` gives one it cannot express. For any curriculum that reads the start and the whole history:
  offered only after both prerequisites, AND, OR, additive and no gate tie (`adaptive_both_gated`); offered only after
  the first, OR and no gate tie (`adaptive_first_gated`) and AND and OR do not (`wrong_one_prereq`).
- **One-lag twins.** §27's twin needs `S0` and `S1` to be covariances of a real pair of successive observations: for two
  arbitrary matrices its shock variance can be negative (`shock_can_be_negative`). For such a pair it is a covariance
  (`one_lag_twin`).
- **Every value of §28's bounds is attained** (`every_value_attained`, `every_scaffold_share`), not the two ends alone.
- **Calibration on the learners a claim is issued to.** A reader stricter than the mass rule can be wrong although the
  mass rule is calibrated (`stricter_reader_can_fail`). The scoped claim holds for every reader that never issues below
  the threshold when calibration is checked on the learners it issues to (`scoped_claim_any_reader`).

**Does not establish** that any curriculum, corpus or reader meets these conditions.

## Files

| file | holds |
|---|---|
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | the toolchain, Mathlib `v4.19.0`, the base project `formal/` as a path dependency (for §9), the library `LearnerSimSupports` built with `-DwarningAsError=true` |
| `LearnerSimSupports/*.lean` | the thirty-four files above |
| `fingerprints_check.py` | checks the assumptions of §20 against `model/world.py` (run from the repository root) |
| `fingerprint_runs/` | the short runs §20 and §21 report: `trep_run.py SPEC SEED N END` (SPEC base, nomem, noidio, nomem_noidio) and `effort_check.py SEED N` (§20); `sm_slope_check.py`, `p9_check.py`, `mf_run.py` (§21); `arm_check.py`, `ld_gain_check.py` (§23); `sc_value_goal_run.py SPEC SEED [N]` (§24); `attribution_run.py`, `population_run.py` (`SPEC SEED N OUTDIR`, `summary OUTDIR`; §25) |
| `tests/` | Hypothesis and code tests: `test_open_proofs_*.py` and `z3_constant_ranges.py` (§22), `test_fingerprints5.py` (§25), `test_fingerprints6.py` (§26) |
| `Audit.lean`, `check_axioms.py` | the axiom audit over every theorem of both libraries (766 on 26 Dec 2026), and its checker (the base project's, reading this `Audit.lean`) |
| `LearnerSimSpec.lean`, `LearnerSimSpec/*.lean`, `LearnerSimSpec/SPEC.json`, `LearnerSimSpec/README.md` | the spec of the code at version 1.1.0: five files, the manifest the drift guard reads (`tools/check_spec_drift.py`), and what it covers |
