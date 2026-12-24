# Equation audit (started 4 Nov 2026; a working note not in this repository "EQUATION AUDIT")

One section per core equation:
- what it is;
- what it rules out, with a concrete case;
- whether its form and constants are sourced;
- which patterns depend on it;
- whether its test can fail;
- the class: **sourced**, **plausible-unsourced** or **known-wrong**;
- the next step.

Inputs: repo-memory reports, same-family reviews and the cross-model adversary (`adversary.py`; the reviewer model is
recorded in each review file). Structural points raised by the maintainer (with ChatGPT's coaching) are marked (D).

## 1. Coupling: M = scale·(ΩΩᵀ + M0), L = K + Mθ, intrinsic growth r·θ·(1 − θ/L)

Class: **plausible-unsourced** in form, and **known-wrong** for near transfer.

**What it is.** Code: world.py 14–24, 769–801, 1702; theory: [page/theory.md](../page/theory.md) (mutualism, van der Maas et al. 2006).
Reviews: reviews/2026-11-03-adversary-coupling-matrix.md; repo-memory 4 Nov (QUEUE 0d, 0f).

**What it rules out:**
- **Growth from zero through coupling (D).** Intrinsic growth is ∝ θ.
- **Direction (D).** M is symmetric, so there is no one-way prerequisite.
- **Interference (D).** M ≥ 0, so there is no negative transfer.
- **Joint (AND) prerequisites.** Contributions add.
- **Structure outside the given domain memberships (D).**
- A correction from the adversary: with the zero diagonal, M is not positive semidefinite.

**Evidence:**
- Near transfer to an untaught neighbour is .25–.80 of direct teaching in the sources (K55: Fuchs 2009, 2024). The
  model gives .001 / −.005 (`traces/k55_transfer.py`, spent seeds 1–2).
- The child studies fit additive coupling; none tests mutualism's product with own level.

**Patterns.**
- None tests near transfer to untaught topics: LE practises the tested component, and is in doubt.
- P2's cross-subject r is affected through the general factor.
- `anchor_strength` reuses M, so anchor results are not independent tests of the network.

**Confounds.** The shared learner factor (`general`, k_tilde) produces cross-topic correlation without coupling.

**Next.**
- repo-memory on the identifiability programme (prerequisite direction, AND/OR gates, orientation).
- A joint stub, "coupling from zero + direction", with K55-a as the counted test and K55-b, K55-c and the yearly
  spillover γ (Erbeli .165) as calibration or report rows. Rule 8 first, then the adversary and a review.

## 2. Chunking: hyperedges, readiness, discovery hazard, takeover pK, the chunked route

Class: the phenomenon is **sourced** (Chase & Simon 1973; Chi 1981; Gobet 2001); the rule is **plausible-unsourced**;
two implementation points may be **known-wrong**.

**What it is.** Code: world.py 395, 486, 508, 1305–1340 (`elements`, `readiness`), 1578–1598 (discovery and takeover),
1704 (the "formed" label), 2304–2330 (rich tasks). Theory: page/model.html 258, 261 (already labelled "conjecture …
never measured / never fitted"). Reviews: reviews/2026-11-03-adversary-chunking.md; repo-memory 4 Nov.

**What it rules out:**
- **Organisation (D).** A chunk is an unordered set; knowing the parts in the wrong order cannot be told from knowing
  the procedure. A chunk's level is necessarily mean × proficiency, so it cannot encode a hard relationship or an
  order-sensitive error.
- **Groupings not listed in HYPER.**
- **Two kinds of chunk per hyperedge.** A retrieval chunk for familiar items and a schema for novel items cannot
  coexist (strand I3 asked for both).
- **Overlap resolution (D).** Composite items are one hyperedge each, so overlap only arises in `rich_score`, where
  overlapping edges are averaged in index order.

**Sources for the constants.** None for CHUNK_LEVEL .70, CHUNK_COUNT 25, DISC_H0, TAKEOVER, PK0 or PROF0. I3's priors
are "design suggestions".

**Points to verify in the code (possible defects):**
- (a) **Confirmed (4 Nov, world.py 1589–1591).** After discovery, pK rises by TAKEOVER·pK(1 − pK) on every composite
  attempt, whether or not the chunked route was used and whether or not the attempt succeeded. The design text
  (world.py ~114) says it "takes over logistically with use", so code and design disagree. A defect candidate for a
  correction stub (it changes draws downstream, so it is a mechanism change with its own test, not a pure correction).
- (b) `rich_score` averages a chunk's levels but counts automation per component, so a chunk is not one element there.
- (c) The discovery hazard is positive at zero readiness.
- (d) The docstrings at 31–33 and 81–83 describe superseded rules.

**Patterns.**
- P10 (spurt): failing; its bands come from no source number.
- T1 (dip then pass): failing; .332 equals no dip, and its pass share is in doubt.
- D1's size term is hyperedge length, and its target is model-coded.
- No chunk ablation exists.
- Real data: no shrinking of conjunctive interaction with expertise (a separate study).

**Next.**
- Verify (a)–(c) on a spent seed: are they intended? Defects get a correction stub; design choices are documented.
- Add a chunk ablation (`no_chunks`) to measure what chunking carries.
- Then a redesign stub. The adversary and the maintainer agree on its core: **the relation among the components is a learnable
  state inside each hyperedge**, separate from item retrieval and from component proficiency. It is tested on transfer
  to novel recombinations, including order changes and overlaps.

## Cross-cutting: the theory document has drifted from the code

ChatGPT's coaching (via the maintainer) audits the theory document's equations. Some of its findings are model limitations;
others are only places where the document no longer describes the code. From now on every section records: **what the
code does**, **what the document says**, and **whether they agree**. The code is the model, and the document is corrected
to match it ([page/theory.md](../page/theory.md), page/model.html).

## 8 (inputs, 4 Nov). Self-belief: the weekly β update (world.py ~1880–1912, `weekly_beliefs`)

Points from the maintainer (via ChatGPT), checked against the code:

| Point | Code | Document | Agree? |
|---|---|---|---|
| β is a learner state, not a coefficient | a state per learner × domain, updated weekly | uses a coefficient symbol | naming only |
| The perceived performance (hat) is not knowledge | zs = λ·class-referenced z + (1 − λ)·cohort z of weekly practice accuracy (λ .5): perceived standing on practice | unspecified | **document incomplete** |
| Summed contrasts grow with the number of domains | the far contrast is against the **mean** of far domains; one near domain | Σ over other domains | **document wrong** (code safe) |
| The recognition term has no domain index | **no recognition term in the belief update** (code "recognition" = MC recognition memory) | has a recognition term | **document describes a term the model lacks** |
| Self-belief absent from the temporary-state equation | **corrected by the beliefs lead:** on the r5 stack self-concept is not in effort (V8E4 removes it); its live roles are value (three routes), the attribution cue and quitting; the direct response path V8E4_ES = 0 (natural zero). On the base, effort reads it | omitted | **document out of date** |
| Bounds | β unbounded on a standardised-like scale; the update relaxes toward its target (RHO_SELF), so it is bounded in practice | implies 0–1 | **document unclear** |
| Context sensitivity | fixed near and far domains whatever the activity; no recognition by source (teacher, peers, parents) | compressed | **a real simplification** |

Ties in:
- **perceived performance from grades** (option b of the DC fork, the maintainer's grades notes);
- **feedback weight by level and permanence, moderated by attribution** (the maintainer, 4 Nov);
- **the self-concept structure at age 10** (Guo 2018: science pairs with reading, not maths).


**Section 8 full write-up: out/audit/beliefs.md (beliefs lead, 4 Nov). Its key finding: on the r5 stack the negative DC far rows on tests come from the reverse route (self-concept → value, quitting, attribution → domain accuracy), not the comparison. The comparison acts on the accuracy-driven part of β (≈ 15% of its variance), whose far ratio on tests is positive. Also: "β ≈ 90% accuracy" (BETA-TRACE) describes the base, not r5.**

## Document corrected to the code (4 Nov 2026; page/model.html, republished)

Three rows of the model page's equation table described superseded or never-built forms:
- **Growth:** was a(1 − θ/K) + coupling sum + practice − φθ (a linear decay term the code never had). Now: intrinsic
  r θ(1 − θ/L) with L = K + Mθ, practice and lesson gains u, and the code's decay of unused gain above the floor
  max(θ⁰, ½ θ^max) along a hyperbola from last use, with the half-life h changed by spacing (and the unsourced
  failure shrink named).
- **Coupling:** was Ω diag(m) Ωᵀ. Now c(ΩΩᵀ + M₀)/ρ with a zero diagonal, and its sign and symmetry limits stated.
- **Self-beliefs:** was a sum over all other domains plus a recognition term. Now the r5 path: weekly, perceived standing
  ŷ = λ class z + (1 − λ) cohort z of practice accuracy; mean of far domains (−), one near domain (+), a persistent
  residual; no recognition term (§8's table).
Also corrected: the theory document's summer figure ([page/theory.md](../page/theory.md) 264, "loss .06 SD" → the base's ≈ .18, P13). Still
to audit: the response and state-that-day rows were not audited yet (sections 5 and 9).

## Memory: SP_FAIL kept as a disclosed compensating constant (the maintainer, 4 Nov 2026)

The failure shrink (SP_FAIL .85) is known-wrong in form (memory.md §2–7) and stays for now because other patterns depend
on it (M1F loses AT3, M3 and N2 on both spent seeds). It is replaced once the instrument carries prior-knowledge spread
and the summer targets can be read as the sources read them (decision B).

## §1 addendum: coupling, five points from the maintainer via ChatGPT (3 Nov 2026), checked against world.py 794–797

| Point | Code | Verdict and action |
|---|---|---|
| M₀ couples every pair, so a general factor arises partly by construction | `raw = omega @ omega.T + M0` (M0 .08 on every pair) | valid. The model also has a common cause (k̃'s shared .25b + .15h). **Queued: an M₀ = 0 ablation and a k̃-common-cause ablation**, reading P2 (cross-domain r) and the first-component share, to measure what each carries |
| M symmetric: no directional prerequisite | symmetric by construction | valid (already §1). XFER's S is row-normalised (asymmetric only by partner count), not ordered. **Queued: a directed-coupling item**, sourced from the identifiability programme's prerequisite findings (repo-memory first: small but present, per the maintainer) |
| Zeroing the diagonal after normalising breaks ρ(M) = c | the diagonal is zeroed *before* normalising, so ρ(M) = c = .80 exactly | **code correct; the page had the order wrong** (my 3 Nov rewrite). Page corrected and republished |
| (I − M)⁻¹ may not exist | c = .80 < 1 → ρ(M) < 1, the inverse exists and the Neumann series converges | holds; now stated on the page |
| The equilibrium is only the positive branch; forgetting is left out; the network amplifies baseline differences | true of the simplified form | caveats added to the page; the amplification (up to 1/(1 − .8) = 5× along the leading direction) is why mutual influence vs common cause vs accumulated history needs an identification check (RI-CLPM, Bailey 2020), already a planned XFER report row |

## §1 addendum 2: what the coupling predicts, and how to tell mutualism from shared history (the maintainer via ChatGPT, 3 Nov 2026)

Predictions of the simplified autonomous growth equation at ρ(M) = .8: (1) connected components settle above their own
ceilings, θ* = (I − M)⁻¹K; (2) baseline differences are amplified, up to 1/(1 − ρ) = 5× along the leading direction;
(3) a disturbance decays at a rate ∝ (1 − ρ), slower as coupling approaches its limit. **These hold for the simplified
equation, not automatically for the simulator**, which adds practice, forgetting, daily state and the rest; the model page
says so.

**Mutualism and common cause (or shared prior learning) can give the same correlations but respond differently to an
intervention**, which the simulator can run:

| After a one-time boost to one component | Mutualism predicts | Common cause / shared history predicts |
|---|---|---|
| the boosted component | persists, decaying slowly | fades toward the learner's own level |
| its neighbours | rise over time | do not move |
| persistence as coupling rises | longer | unchanged |

Sources that measure the intervention response: K56 OTL-1 (a one-year teacher effect fades to ≈ .25 and levels off),
OTL-2 (fade-out mostly by control catch-up), K55-a (an untaught neighbour gains .25–.80 of direct teaching); Bailey et al.
2020 read fade-out as evidence for stable shared traits over mutualism.

**Queued test (diagnostic, full simulator, spent seeds):** boost one maths component for one term and follow it and its
neighbours for two years under three arms: the model as is; mutualism only (k̃'s shared term removed); common cause only
(M₀ and ΩΩᵀ coupling off). Compare the fade-out and spillover curves with OTL-1, OTL-2 and K55-a. This supersedes the
plain M₀ / k̃ ablations queued above: the intervention response is the discriminating statistic, the general-factor share
is reported beside it.

## §1 addendum 3: the intervention-response trace (3 Nov 2026; traces/intervention_response.py, spent seeds 0–1, N 1500, base stack; priors in out/ledger/priors-2026-11-03-intervention.json)

A one-unit boost (extra practice on maths component 1 in its teaching window, days 45–89); paired treated − control
latent θ in control SD, mean of two seeds.

| | as is | mutualism only (no shared term in K) | common cause only (M = 0) |
|---|---|---|---|
| boosted component, end of boost | +.51 | +.61 | +.46 |
| kept at end of year 2 / after summer 2 | .46 / .51 | .48 / .53 | .53 / .61 |
| task partners (0, 2, 3), end of boost / end of year 2 | +.080 / +.042 | +.116 / +.043 | +.065 / +.022 |
| distant maths, verbal | ≈ 0 | ≈ 0 | ≈ 0 |

**Confounded column (noted 10 Nov 2026; item coupling-zero-ablation-confound).** "Common cause only" set
C_COUPLING exactly 0, which also switches off lesson anchor encoding (anchor_strength = 0/1e-9 = 0). Re-derived with
rival_coupling_cc.install's GROWTH_COUP 0 (anchor encoding kept; traces/coupling_zero_rederive.py, out/coupling-items/,
same seeds 0-1, the old columns reproduced bit for bit): end of boost +.44, kept at end of year 2 / after summer 2
.55 / .63, partners +.060 / +.029. Coupling still does not lengthen persistence; without it the boost keeps more
(.55 against .46), from a smaller first effect.

- **Fade-out matches the sources** (≈ .5 kept a year later; OTL-1 .53 at one year) in every arm.
- **Coupling does not lengthen persistence** (mutualism .48 vs common cause .53); memory and the floor set it. Prior
  (mutualism persists longer, p .55) not borne out.
- **Coupling adds a little spillover and a larger first effect**; partners gain even with M = 0 (+.065), so most
  spillover runs through another route (motivation, or composite items practised together). Untaught-neighbour
  spillover ≈ .15 of the boost, below K55-a's .25–.80 (which XFER addresses).
- **The simplified equation's mutualism signatures barely appear in the full simulator:** intrinsic growth (r .002) is
  small beside practice, so the network acts weakly. The model page's account of the general factor ("a system near its
  stability limit") describes the simplified equation, not the simulator; corrected on the page.
- Next (queued): find the M = 0 spillover route; then the general-factor share by arm (common cause vs network).
