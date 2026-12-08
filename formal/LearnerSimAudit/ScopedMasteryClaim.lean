import LearnerSimAudit.LearnerModelStress

/-!
# The scoped mastery claim, proved conditional on named premises

A scoped mastery claim names a versioned task pool with its weights, a context and a horizon (its scope), a cut `c`
on the domain score and an issuance threshold `τ`. It is issued to a learner when the claim reader decides so from
the estimator's posterior. The top-level result, `scoped_mastery_claim`, says: if premises P0 to P5 hold, the claim
is true for at least `τ - ε` of the learners it is issued to, where truth is read on the receiving requirement's
scope.

Everything is finite. The population is a list of learners. A posterior is a list of `D` equally weighted draws of a
latent state, so a posterior mass is a count over `D`. States and domain scores are natural numbers: any finite set
of real states embeds in the naturals with its order kept, so a finite posterior loses nothing by this. Thresholds
are fractions over one denominator: `τ = tauN / den` and `ε = epsN / den`. Inequalities between fractions are
written cross-multiplied, so nothing is subtracted on the naturals.

The premises (each a `Prop` below; plain words in `formal/README.md`):
* P0 `P0_draws`: every posterior has the same number `D ≥ 1` of draws.
* P1 `P1_preClaimEvidence`: the evidence the pipeline reads is the log strictly before the claim time.
* P2 `P2_domainIsLatentCut`: the domain event `c ≤ domain s` is the latent-cut event `r ≤ s`.
* P3 `P3_readerIsMassRule`: the reader issues exactly when the posterior mass of the latent-cut event is at least `τ`.
* P4 `P4_calibrated`: on the learners the claim rule issues to from pre-claim evidence, the share whose claim is true
  in the claim's scope is at least their mean posterior mass less `ε`.
* P5 `P5_scopeMatches`: the receiving requirement's scope is the claim's scope.

Lean checks only that the conclusion follows from the premises. Whether any premise holds for LearnerSim's code or
for data is outside it. Each premise is needed: `needs_P0` to `needs_P5` give a setting where every other premise
holds and the conclusion fails.

Out of scope: retention and transfer forecasts. The horizon and context are part of the scope, and P5 asks for the
same scope; a claim says nothing about another horizon or context (`baseline_does_not_identify_delay_or_transfer`).
-/

namespace ScopedMasteryClaim

open LearnerModelStress (evidencePrefix domain_tail_via_cut claim_time_answer_is_excluded)

/-- The scope a claim names: a versioned task pool with weights (task id, weight), a context and a horizon. -/
structure ClaimScope where
  pool : List (Nat × Nat)
  context : Nat
  horizon : Nat
  deriving DecidableEq

/-- What the pipeline and the world supply, for one claim (one scope, cut and threshold) over a finite population. -/
structure Setting (L : Type) where
  /-- the learners at whom the claim may be issued -/
  population : List L
  /-- each learner's timestamped log of answers -/
  log : L → List (Nat × Bool)
  claimTime : L → Nat
  /-- the evidence the pipeline actually reads for the learner -/
  evidence : L → List (Nat × Bool)
  /-- the estimator: posterior draws of the latent state from evidence -/
  post : List (Nat × Bool) → List Nat
  /-- the claim reader: its decision from the posterior draws -/
  reader : List Nat → Bool
  /-- the domain curve on the claim's task pool: latent state to domain score -/
  domain : Nat → Nat
  /-- `c`, the domain-score cut -/
  cut : Nat
  /-- `r`, the latent state the reader compares the draws with -/
  latentCut : Nat
  /-- `D`, the number of draws in each posterior -/
  draws : Nat
  den : Nat
  tauN : Nat
  epsN : Nat
  claimScope : ClaimScope
  /-- the world's truth: the learner's true domain score on a scope's pool, context and horizon is at least `c` -/
  truth : ClaimScope → L → Bool

/-- A sum over a list of naturals. -/
def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

/-- Posterior mass of the domain event `c ≤ domain s`, as a count of draws. -/
def domainCount (domain : Nat → Nat) (c : Nat) (ds : List Nat) : Nat :=
  (ds.filter fun s => decide (c ≤ domain s)).length

/-- Posterior mass of the latent-cut event `r ≤ s`, as a count of draws. -/
def latentCount (r : Nat) (ds : List Nat) : Nat :=
  (ds.filter fun s => decide (r ≤ s)).length

variable {L : Type}

/-- The log strictly before the claim time. -/
def preClaim (S : Setting L) (l : L) : List (Nat × Bool) := evidencePrefix (S.claimTime l) (S.log l)

/-- The claim rule, as the claim is defined: domain-event mass at least `τ` (`τ · draws ≤ den · count`). -/
def massRule (S : Setting L) (ds : List Nat) : Bool :=
  decide (S.tauN * ds.length ≤ S.den * domainCount S.domain S.cut ds)

/-- The learners the pipeline issues the claim to. -/
def issued (S : Setting L) : List L :=
  S.population.filter fun l => S.reader (S.post (S.evidence l))

/-- The learners the claim rule issues to when the estimator reads pre-claim evidence (where calibration is checked). -/
def claimed (S : Setting L) : List L :=
  S.population.filter fun l => massRule S (S.post (preClaim S l))

/-- P0: every posterior has the same number `D ≥ 1` of draws. -/
def P0_draws (S : Setting L) : Prop :=
  0 < S.draws ∧ ∀ l ∈ S.population, (S.post (preClaim S l)).length = S.draws

/-- P1: the evidence is the log strictly before the claim time. -/
def P1_preClaimEvidence (S : Setting L) : Prop :=
  ∀ l ∈ S.population, S.evidence l = preClaim S l

/-- P2: the domain event equals a latent-cut event (a strictly increasing domain curve crossing `c` at `r`). -/
def P2_domainIsLatentCut (S : Setting L) : Prop :=
  ∀ s, S.cut ≤ S.domain s ↔ S.latentCut ≤ s

/-- P3: the reader decides as the posterior-mass rule on the latent cut does. -/
def P3_readerIsMassRule (S : Setting L) : Prop :=
  ∀ ds, S.reader ds = decide (S.tauN * ds.length ≤ S.den * latentCount S.latentCut ds)

/-- P4: calibrated within `ε` where the claim rule issues: realised share `k / n` is at least the mean posterior
mass `Σ count / (D n)` less `epsN / den` (cross-multiplied by `den · D · n`). -/
def P4_calibrated (S : Setting L) : Prop :=
  S.den * total ((claimed S).map fun l => domainCount S.domain S.cut (S.post (preClaim S l)))
    ≤ S.draws * (S.den * ((claimed S).filter (S.truth S.claimScope)).length + S.epsN * (claimed S).length)

/-- P5: the receiving requirement names the claim's own scope (task pool and weights, context, horizon). -/
def P5_scopeMatches (S : Setting L) (req : ClaimScope) : Prop :=
  req = S.claimScope

/-- The conclusion: of the learners the claim is issued to, the share for whom it is true on the requirement's scope
is at least `τ - ε` (`tauN · n ≤ den · k + epsN · n`; vacuous when no claim is issued). -/
def Conclusion (S : Setting L) (req : ClaimScope) : Prop :=
  S.tauN * (issued S).length ≤ S.den * ((issued S).filter (S.truth req)).length + S.epsN * (issued S).length

theorem filter_congr_mem {α : Type} {p q : α → Bool} :
    ∀ (xs : List α), (∀ x ∈ xs, p x = q x) → xs.filter p = xs.filter q
  | [], _ => rfl
  | x :: xs, h => by
    rw [List.filter_cons, List.filter_cons, h x (by simp),
      filter_congr_mem xs (fun y hy => h y (by simp [hy]))]

/-- A lower bound on every term bounds the sum. -/
theorem sum_lower_mul {α : Type} (xs : List α) (g : α → Nat) (a c : Nat) (h : ∀ x ∈ xs, a ≤ c * g x) :
    a * xs.length ≤ c * total (xs.map g) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have hx : a ≤ c * g x := h x (by simp)
    have hr : a * xs.length ≤ c * total (xs.map g) := ih (fun y hy => h y (by simp [hy]))
    simp only [List.length_cons, List.map_cons, total, Nat.mul_succ, Nat.mul_add]
    omega

/-- Under P2 the latent-cut count is the domain count (`domain_tail_via_cut`, with the state map the identity). -/
theorem latent_eq_domain (S : Setting L) (p2 : P2_domainIsLatentCut S) (ds : List Nat) :
    latentCount S.latentCut ds = domainCount S.domain S.cut ds := by
  have e := domain_tail_via_cut ds (fun s => s) S.domain S.latentCut S.cut p2
  unfold latentCount domainCount
  exact (congrArg List.length e).symm

/-- Under P2 and P3 the reader is the claim rule. -/
theorem reader_is_claim_rule (S : Setting L) (p2 : P2_domainIsLatentCut S) (p3 : P3_readerIsMassRule S)
    (ds : List Nat) : S.reader ds = massRule S ds := by
  show S.reader ds = decide (S.tauN * ds.length ≤ S.den * domainCount S.domain S.cut ds)
  rw [p3 ds, latent_eq_domain S p2 ds]

/-- Under P1 an answer appended at or after the claim time does not change the decision
(`claim_time_answer_is_excluded`). -/
theorem decision_ignores_late_answer (S : Setting L) (p1 : P1_preClaimEvidence S) {l : L} (hl : l ∈ S.population)
    {t : Nat} (a : Bool) (late : S.claimTime l ≤ t) :
    S.reader (S.post (evidencePrefix (S.claimTime l) (S.log l ++ [(t, a)]))) = S.reader (S.post (S.evidence l)) := by
  rw [claim_time_answer_is_excluded (S.log l) a late, p1 l hl]
  rfl

/-- **The scoped mastery claim.** If P0 to P5 hold, the claim is true, on the receiving requirement's scope, for at
least `τ - ε` of the learners it is issued to. -/
theorem scoped_mastery_claim (S : Setting L) (req : ClaimScope)
    (p0 : P0_draws S) (p1 : P1_preClaimEvidence S) (p2 : P2_domainIsLatentCut S) (p3 : P3_readerIsMassRule S)
    (p4 : P4_calibrated S) (p5 : P5_scopeMatches S req) : Conclusion S req := by
  have hI : issued S = claimed S := by
    unfold issued claimed
    apply filter_congr_mem
    intro l hl
    show S.reader (S.post (S.evidence l)) = massRule S (S.post (preClaim S l))
    rw [p1 l hl]
    exact reader_is_claim_rule S p2 p3 _
  unfold P5_scopeMatches at p5
  subst p5
  unfold Conclusion
  rw [hI]
  obtain ⟨hpos, hlen⟩ := p0
  have hmem : ∀ l ∈ claimed S,
      S.tauN * S.draws ≤ S.den * domainCount S.domain S.cut (S.post (preClaim S l)) := by
    intro l hl
    unfold claimed at hl
    simp only [List.mem_filter] at hl
    obtain ⟨hpop, hrule⟩ := hl
    unfold massRule at hrule
    rw [← hlen l hpop]
    exact of_decide_eq_true hrule
  have h4 := sum_lower_mul (claimed S) (fun l => domainCount S.domain S.cut (S.post (preClaim S l)))
    (S.tauN * S.draws) S.den hmem
  have e : S.draws * (S.tauN * (claimed S).length) = S.tauN * S.draws * (claimed S).length :=
    (Nat.mul_left_comm S.draws S.tauN _).trans (Nat.mul_assoc S.tauN S.draws _).symm
  have h6 : S.draws * (S.tauN * (claimed S).length) ≤
      S.draws * (S.den * ((claimed S).filter (S.truth S.claimScope)).length + S.epsN * (claimed S).length) := by
    rw [e]
    exact Nat.le_trans h4 p4
  exact Nat.le_of_mul_le_mul_left h6 hpos

/-! ## Each premise is needed

One learner, logged answering correctly at the claim time 5; cut 10 on an identity domain curve; `τ = 95/100`,
`ε = 0`; the claim's truth fails unless a setting says otherwise. Each setting keeps every premise but one and the
conclusion fails (`95 · 1 ≤ 100 · 0 + 0` is false). -/

/-- The claim's scope and a broader requirement (an extra task). -/
def scopeA : ClaimScope := ⟨[(1, 1)], 0, 30⟩
def scopeB : ClaimScope := ⟨[(1, 1), (2, 1)], 0, 30⟩

/-- A reader that is the latent mass rule at cut `r` (with `τ = 95/100`). -/
def latentReader (r : Nat) : List Nat → Bool := fun ds => decide (95 * ds.length ≤ 100 * latentCount r ds)

def cex (evidence : Nat → List (Nat × Bool)) (post : List (Nat × Bool) → List Nat) (reader : List Nat → Bool)
    (latentCut draws : Nat) (truth : ClaimScope → Nat → Bool) : Setting Nat :=
  { population := [0], log := fun _ => [(5, true)], claimTime := fun _ => 5, evidence := evidence, post := post,
    reader := reader, domain := fun s => s, cut := 10, latentCut := latentCut, draws := draws, den := 100,
    tauN := 95, epsN := 0, claimScope := scopeA, truth := truth }

/-- Without P0: a posterior with no draws has mass `0/0`, and the rule issues to everyone. -/
def noP0 : Setting Nat := cex (fun _ => []) (fun _ => []) (latentReader 10) 10 0 (fun _ _ => false)
/-- Without P1: the pipeline reads the answer logged at the claim time; on pre-claim evidence nothing is claimed. -/
def noP1 : Setting Nat :=
  cex (fun _ => [(5, true)]) (fun ev => if ev.length = 0 then [0] else [10]) (latentReader 10) 10 1 (fun _ _ => false)
/-- Without P2: the reader's latent cut (5) sits below the domain crossing (10), as a misplaced crossing does. -/
def noP2 : Setting Nat := cex (fun _ => []) (fun _ => [5]) (latentReader 5) 5 1 (fun _ _ => false)
/-- Without P3: a reader that issues on something other than the posterior mass. -/
def noP3 : Setting Nat := cex (fun _ => []) (fun _ => [5]) (fun _ => true) 10 1 (fun _ _ => false)
/-- Without P4: the posterior puts all its mass past the cut and the claim is false. -/
def noP4 : Setting Nat := cex (fun _ => []) (fun _ => [10]) (latentReader 10) 10 1 (fun _ _ => false)
/-- Without P5: the claim is true and calibrated on its own scope, and read against a broader one. -/
def noP5 : Setting Nat := cex (fun _ => []) (fun _ => [10]) (latentReader 10) 10 1 (fun sc _ => decide (sc = scopeA))

theorem needs_P0 :
    (∀ l ∈ noP0.population, (noP0.post (preClaim noP0 l)).length = noP0.draws) ∧ P1_preClaimEvidence noP0 ∧
    P2_domainIsLatentCut noP0 ∧ P3_readerIsMassRule noP0 ∧ P4_calibrated noP0 ∧ P5_scopeMatches noP0 scopeA ∧
    ¬ Conclusion noP0 scopeA := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · decide
  · unfold P1_preClaimEvidence; decide
  · unfold P2_domainIsLatentCut; intro s; exact Iff.rfl
  · unfold P3_readerIsMassRule; intro ds; rfl
  · unfold P4_calibrated; decide
  · unfold P5_scopeMatches; rfl
  · unfold Conclusion; decide

theorem needs_P1 :
    P0_draws noP1 ∧ P2_domainIsLatentCut noP1 ∧ P3_readerIsMassRule noP1 ∧ P4_calibrated noP1 ∧
    P5_scopeMatches noP1 scopeA ∧ ¬ Conclusion noP1 scopeA := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P2_domainIsLatentCut; intro s; exact Iff.rfl
  · unfold P3_readerIsMassRule; intro ds; rfl
  · unfold P4_calibrated; decide
  · unfold P5_scopeMatches; rfl
  · unfold Conclusion; decide

theorem needs_P2 :
    P0_draws noP2 ∧ P1_preClaimEvidence noP2 ∧ P3_readerIsMassRule noP2 ∧ P4_calibrated noP2 ∧
    P5_scopeMatches noP2 scopeA ∧ ¬ Conclusion noP2 scopeA := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P1_preClaimEvidence; decide
  · unfold P3_readerIsMassRule; intro ds; rfl
  · unfold P4_calibrated; decide
  · unfold P5_scopeMatches; rfl
  · unfold Conclusion; decide

theorem needs_P3 :
    P0_draws noP3 ∧ P1_preClaimEvidence noP3 ∧ P2_domainIsLatentCut noP3 ∧ P4_calibrated noP3 ∧
    P5_scopeMatches noP3 scopeA ∧ ¬ Conclusion noP3 scopeA := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P1_preClaimEvidence; decide
  · unfold P2_domainIsLatentCut; intro s; exact Iff.rfl
  · unfold P4_calibrated; decide
  · unfold P5_scopeMatches; rfl
  · unfold Conclusion; decide

theorem needs_P4 :
    P0_draws noP4 ∧ P1_preClaimEvidence noP4 ∧ P2_domainIsLatentCut noP4 ∧ P3_readerIsMassRule noP4 ∧
    P5_scopeMatches noP4 scopeA ∧ ¬ Conclusion noP4 scopeA := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P1_preClaimEvidence; decide
  · unfold P2_domainIsLatentCut; intro s; exact Iff.rfl
  · unfold P3_readerIsMassRule; intro ds; rfl
  · unfold P5_scopeMatches; rfl
  · unfold Conclusion; decide

theorem needs_P5 :
    P0_draws noP5 ∧ P1_preClaimEvidence noP5 ∧ P2_domainIsLatentCut noP5 ∧ P3_readerIsMassRule noP5 ∧
    P4_calibrated noP5 ∧ ¬ Conclusion noP5 scopeB := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P1_preClaimEvidence; decide
  · unfold P2_domainIsLatentCut; intro s; exact Iff.rfl
  · unfold P3_readerIsMassRule; intro ds; rfl
  · unfold P4_calibrated; decide
  · unfold Conclusion; decide

end ScopedMasteryClaim
