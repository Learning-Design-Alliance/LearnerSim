/-!
# A posterior-mass cut is a domain-score cut at the lower credible quantile

The claim rule "posterior mass of {domain score at least the score cut} is at least the mass cut" can be
read without inverting the domain curve on a grid: evaluate the domain curve at the lower credible
quantile and compare it with the score cut. The crossing and quantile identities are hypotheses, and the
result says nothing about floating-point code.

Ported without Mathlib. The original statement took `domain survival : ℝ → ℝ` with `StrictMono domain`
and `StrictAnti survival`; on a linear order those give exactly the two order hypotheses below
(Mathlib's `StrictMono.le_iff_le` and `StrictAnti.le_iff_le`), so the real-valued result is the instance
`S = X = M = ℝ`. Drafted with OpenAI's ChatGPT; ported to this project and checked by Claude Code.
-/

namespace ClaimQuantile

/-- `domain` is order-preserving and order-reflecting (a strictly increasing curve on a linear order),
`survival` order-reversing (a strictly decreasing survival function). -/
theorem claim_via_lower_quantile {S X M : Type} [LE S] [LE X] [LE M]
    (domain : S → X) (survival : S → M)
    (domainOrder : ∀ x y, domain x ≤ domain y ↔ x ≤ y)
    (survivalOrder : ∀ x y, survival x ≤ survival y ↔ y ≤ x)
    (crossing quantile : S) (scoreCut : X) (massCut : M)
    (crosses : domain crossing = scoreCut) (quantileMass : survival quantile = massCut) :
    massCut ≤ survival crossing ↔ scoreCut ≤ domain quantile := by
  rw [← quantileMass, ← crosses, survivalOrder, domainOrder]

end ClaimQuantile
