# Coupling: audit section, stub draft, adversary response (coupling lead, 4 Nov 2026)

Draft. Nothing here is in [PREREGISTRATION.md](../../PREREGISTRATION.md). No model file was edited. Traces were run on spent seed 0 at N 500, with
world.py monkeypatched in memory (script: a working copy; it is copied into the stub's
trace when the stub is committed). Six runs in all, at most two at once.

## 0. What the repository already holds (rule 8b; the repo-memory protocol, run by this lead)

**(a) Prerequisite direction, AND/OR gates and orientation (a separate study).**
- Direction "came back unidentifiable four times over" from correlation, and is identifiable only "from the pattern
  of missing" states (`progression/README.md` l.4, l.84–86).
- Directional structure exists in learner trajectories: XES3G5M's residual is antisymmetric at +0.266 against a null
  of −0.000, as large as its symmetric part (+0.295). The expert taxonomy does not recover it
  (`latent-edge/ANTISYMMETRY.md`, table and "Why I expected otherwise"; `taxonomy-order/`: INERT, +0.016).
- The order-variation estimator cannot orient an edge: its floor failed under AND, and "ability-driven order fools
  it". Every registered verdict is UNANSWERABLE (`order-variation-estimator/README.md` l.32–60, l.110).
- **Backward transfer on Eedi is null or slightly negative.** Meeting a dependent b between two attempts at a does not
  raise a non-master's next a answer: Delta −0.012 [−0.016, −0.007], S −0.007 [−0.014, −0.002]
  (`reverse-reinforcement/README.md`). The same holds on related pairs: L1 −0.013 [−0.023, −0.006]; CM −0.007
  (`reverse-reinforcement-related/README.md`). This is observational, at short lags.
- **Conjunctive (AND) structure exists.** XES3G5M: 2,425 of 11,203 triples SUPPORTED (21.6%), median interaction
  +0.100 (`conjunctive/STAGE3.md` l.3, 39–46). There is no shrinking of the interaction with expertise
  (`conjunctive/CHUNKING.md`).
- Positivity: 1 edge supported, 5 contradicted, 13,114 unknown across eight corpora (`overlap/ATLAS.md`).

**(b) Home, SES, school change.**
- H-MOVE (`a separate study`): the pre-registered CONTEXT-RELATIVE verdict on Eedi does not
  survive a carry slope per month pair. The deficit falls from 0.166 to 0.057 [−0.036, +0.134]. The reading is "a time
  effect, not a context effect" (post hoc).
- G-COMP (`a separate study`): pupil premium, relative age, class and earlier attainment explain parts
  of g. Class is about 0.36 of g's variance and is mostly composition (theory.md l.94).
- K15 (summer loss): weak link to SES, negative link to prior gain.
- QUEUE "Time-dependent home shocks" (l.998) is parked.

**(c) K or opportunity to learn.** Only pointers: theory.md l.94 ("Add opportunity to learn"); core-vs-culture-linking
l.19 (OTL as the local layer); CORE-VS-CULTURE.md (Schmidt et al. 2001); the v8a review l.171 (earlier introduction is
an OTL channel). No study, strand or target sizes OTL's effect on an asymptote. **Gap.**

**Already settled for coupling:**
- QUEUE 0d: LE does not test an unpractised component, and no pattern covers near transfer.
- Parsimony: `no_coupling` is **unconstrained**. It moves P13_summer_loss [sealed] z, NWa_r −[sealed] and LF_rt [sealed];
  P8_pre_post moves into band; G2 and RG1 become newly carried (`out/PARSIMONY.md` l.11).

## 1. Audit section: M = scale·(ΩΩᵀ + M0), L = K + Mθ, growth r·θ·(1 − θ/L), K fixed

**Class: plausible-unsourced in form; known-wrong for near transfer (K55-a .002 against .25–.80).** Rule 7 adds a
**collapsed-heterogeneity** point: one coupling constant is asked to serve two timescales the sources keep apart.

### What the code does, what the document says, and whether they agree

| Point | Code | Document ([page/theory.md](../../page/theory.md), page/model.html) | Agree? |
|---|---|---|---|
| Growth | `θ += R_INTRINSIC·θ·max(0, 1 − θ/L)`, L = k̃ + Mθ, school days only (world.py 1701–1702, 754–755) | aθ(1 − θ/K) + (aθ/K)ΣMθ + u − φθ (model.html 255, 670) | **Same rest point, different equation.** The document's form is aθ(K + Mθ − θ)/K, the code's rθ(K + Mθ − θ)/L. The code is slower by K/L (up to 1/(1 − c) = 5×), and its max(0, ·) forbids decline above L, which the document allows |
| Forgetting | power-law decay of *used* components to max(θ0, .5·peak) (1174–1189) | −φθ, continuous | **document wrong** |
| Coupling matrix | ΩΩᵀ + M0 (M0 .08 everywhere), zero diagonal, spectral radius .80 (773–782) | Ω diag(m) Ωᵀ (model.html 256) | **document out of date** (no M0, no zeroed diagonal, no normalisation) |
| Evidence chip | — | "Coupling: supported" (model.html 255) | **overstated**: the child studies fit *additive* linear coupling on standardised scores. None tests the product with own level (K55 §Synthesis 4) |
| Where coupling acts | (i) the ceiling L; (ii) lesson size, prep = L/mean L (1206, 1209); (iii) encoding chance through anchor_strength, which reuses M (1207, 1225–1233); (iv) **every proficiency readout**, known(θ/L) (2261–2262, 1375, 1759 …) | only (i) | **document incomplete** |
| Practice | G·effort·…·(1 − θ/L) (1543–1551) | additive u(t) | document simplified |
| K | k̃ = exp(.25b + .15h + .2ε), fixed at build (789–791) | K_ik, no time argument | agree; both fixed |

### What it rules out (concrete cases)
1. **Knowledge entering a component through coupling.** Growth is ∝ θ_A. Teaching maths q4 for 10 days (6 extra
   attempts a day) raises θ_q4 from .168 to .663. The untaught neighbour q5 moves .16651 → .16651, and its test score
   .1486 → .1493. Teaching q5 directly gives .491 (K55-a = .002, seed 0; .001 and −.005 on seeds 1–2).
2. **Coupling lowers the receiver's measured proficiency at first.** Raising θ_B raises L_A, and every readout reads
   θ_A/L_A, so the known-state chance of A falls. Here the fall is .0675 × .495 ≈ .033 of L_A, about 3%. This is not
   in the document. It is a third route by which coupling reaches outputs.
3. **Direction.** M is symmetric. On Eedi, b → a is null or negative (reverse-reinforcement, above). Fuchs 2009 gives
   part → whole. Fuchs 2024 runs both ways. Erbeli 2021 runs reading → maths only.
4. **Interference.** M ≥ 0. The Eedi reverse effect is slightly negative (−0.007 to −0.013).
5. **AND prerequisites.** L adds the contributions, but XES3G5M shows 21.6% supported conjunctive triples.
6. **Element-specific transfer.** Ω gives every pair of components in a domain the same weight (M_q5,q4 = .0675 for
   any two maths components). Fuchs 2009 shows near transfer to the component that contains B (.51) and ≈ 0 to word
   problems in the same domain. The model cannot represent this.
7. **The ceiling responding to environment.** K is fixed for life (§3 below).

### Sourced or not
- Mutualism's product form is faithful to van der Maas 2006 (F1 §1.1; K55 §Synthesis 4).
- The child data fit additive coupling driven by the source's level (Kievit 2019 .22–.45; Erbeli γ .165, one-way).
  Spillover is largest where the receiver is low, which is the opposite of growth ∝ own level (K55 §3.2).
- The Ω memberships (.5, .6, .3), M0 .08, C_COUPLING .80 and R_INTRINSIC .002 come from no source.

### Patterns that depend on it
- **P2_achievement** (cross-subject r): carried by the general factor and M0.
- **P13** (+12.9 z without coupling).
- NWa_r, LF_rt, P8_pre_post, G2 and RG1 (parsimony row).
- Lesson encoding (anchor, organiser), through anchor_strength's reuse of M. So anchor results are not independent
  tests of the network.
- Every θ/L readout: known state, automation, chunk readiness, misconception firing.
- No pattern tests near transfer: LE practises the component it tests, and is TARGET_IN_DOUBT.

### Can its test fail?
- The checks on spectral radius and diagonal cannot fail; both are imposed.
- Cross-topic correlations cannot identify coupling, because `general`/k̃ produce them without it (Bailey 2018, 2020).
- The only test that can fail is an intervention contrast: teach B, test an untaught A, against teaching A. K55-a is
  that test, and the base fails it.

### Next
The stub below. Direction, AND gates, interference and K(t) are separate later stubs (§2.5, §2.6).

## 2. Stub DRAFT: "near transfer through shared elements" (not registered)

### 2.1 The brief's candidate fails rule 8 (traces, seed 0, N 500)

K55's implied form, Δθ_A = c·(Mθ)_A·(1 − θ_A/L_A) each school day (added to the code's intrinsic term), with the
existing M:

| arm | K55-a | K55-b | untaught q5–7 at day 100 (base .163) | taught q0–2 (base .631) | γ proxy |
|---|---|---|---|---|---|
| base | .002 | .002 | .163 | .631 | −.07 |
| level, c .003 | −.003 | .000 | **.226** (+39%, no teaching) | .670 | −.14 |
| level, c .03 | −.079 | −.010 | **1.063** (6.5×) | 1.239 | −.53 |
| gain through M, τ 4 | .099 | −.003 | **.794** (4.9×) | 1.038 | −1.69 |
| **shared elements, τ 1 (this stub)** | **.395** | **.000** | **.163** (unchanged) | .824 (+31%) | −.95 |

- **No c works.** The cause is that Mθ is dense: M0 couples every component, and Ω couples every pair inside a
  domain. A level-driven term at any size that could reach K55-a fills untaught components with knowledge before they
  are taught. At a size that keeps them near their start, K55-a is ≈ 0. Rule 8(a) fails: no c reaches the counted
  band without breaking the start state of every untaught component.
- **The two sources measure different things.** Erbeli's γ is a year-scale spillover from the *level* of the source.
  Bailey 2018 and 2020 show that much of it is shared stable traits, so γ is an upper bound on the causal path. Fuchs's
  ratio is the transfer of a *training gain* over 15–16 weeks, to the component that contains B. One constant fitted
  to both is the error rule 7 names.
- **The γ proxy is negative in every arm, base included (−.07).** The proxy is z(maths θ gain over year 1) on
  z(verbal θ at day 0), controlling maths θ and the true general factor, read on latent θ and not on tests. Erbeli
  (+.165) cannot be used for calibration until a harness audited against the source exists: WJ-III scores, a
  latent-change-score model, nonverbal ability controlled (rule 9, harness vs source). So **Erbeli is a report row,
  not a calibration row**, in this draft.

### 2.2 The change (behind a flag `XFER`, off by default; byte-identical when off)

Each direct gain on component B (practice attempts, lessons, peer and parent help; never a gain that came from
transfer, so transfer does not cascade) is passed to each component A that shares a task with B:

  Δθ_A += τ · S_AB · Δθ_B⁺ · max(0, 1 − θ_A/L_A),   S_AB = 1/|partners(A)| if A and B lie in a common HYPER task (world.py 486, instantiated per taught domain), else 0.

  Domain membership plays no part in S: maths q7 and q4 are in one domain but share no task (q4 ∈ (3,4), (4,5,6); q7 ∈
  (5,6,7)), so S_q7,q4 = 0. partners(q5) = {4, 6, 7}, so S_q5,q4 = 1/3; partners(q0) = {1}, so S_q0,q1 = 1;
  partners(q7) = {5, 6}, so S_q7,q6 = 1/2.

- **Creates knowledge from near zero.** There is no factor θ_A (QUEUE 0d; K55 §3, Rittle-Johnson & Alibali 1999).
- **Element-specific.** S is the share of A's hyperedge partners that B is. This is Thorndike's identical elements
  (F1 §3.1), and it matches Fuchs's condition that A "uses B as a part or both rest on the same structure". It is zero
  between components that share no task (Fuchs 2009: word problems ≈ 0).
- **τ = 1, fixed by rule and not fitted.** Each partner passes its gain to A in proportion to its share of A's
  elements. **K55-a is a prediction with no free constant.**
- **Unchanged:** the rest point (L is the same), the intrinsic mutualism term, M and its other routes, and K.

### 2.3 Rows
- **Counted test:** K55-a, untaught neighbour / direct teaching, band .25–.80 (Fuchs 2009 .51; Fuchs 2024 .30–.78).
- Guards, all to pass:
  - K55-b, distant domain, |ratio| ≤ .20 (verbal q5);
  - **K55-b′, same domain with no shared task, |ratio| ≤ .20** (maths q7 against q4; Fuchs 2009 word problems);
  - the standing harm rule on credited patterns.
- **Calibration rows:** none. τ is fixed by rule (§2.5 answers the adversary on this).
- **Report rows, not scored:**
  - Erbeli γ, under the audited harness;
  - K55-c (spillover tracks the source's level);
  - K55-d (from zero; RJA 1999);
  - K55-p (the ratio scales with S across q0←q1, q7←q6 and q5←q4; added after the adversary review);
  - the CLPM vs RI-CLPM check with XFER off (Bailey 2020);
  - the one-year fade of a B boost (Bailey 2018, about ⅓).
- **Harness:** `traces/k55_transfer.py`, with two changes. The dose is the source's, 45–48 sessions over 15–16 weeks,
  not 10 days. K55-b′ is added.

### 2.4 Rule 8 feasibility (committed numbers and the trace above)
- **(a) Reachable.** There is no calibration row. The counted band is reached at the rule's own τ: K55-a .395, θ ratio
  .29, on seed 0. Seeds 1–4 are owed before review.
- **(b) The prediction under the exact rule as coded.** K55-a .395, K55-b .000, K55-b′ −.004, untaught q5–7 unchanged
  (.163). This used the 10-day dose; the source dose is owed.
- **(c) Can each guard fire on the comparator?**
  - K55-b and K55-b′ are carried by the base (.002 and ≈ 0), so they can fire.
  - **The risk: taught components rise 31% by day 100** (.631 → .824). Co-taught partners pass gains to one another
    ((0,1), (1,2,3)). That moves P8_pre_post, P13, LA, G3 and P2_achievement, and any guard on them can fire.
  - The draft does **not** refit G_PRACTICE or G_LESSON. Refitting would be a second change to one mechanism
    (rule 6). It is scored under the harm rule as it stands. If it fails on harm, the alternative is a second stub that
    re-anchors G by a fixed rule on one calibration row.

### 2.5 Direction: in this change or later?

**Later.** The same change must not also orient S (rule 6). There are three reasons:
1. No source gives an orientation for the model's component pairs. The programme found direction unidentifiable from
   correlation, and its one orientation estimator failed its floor.
2. The sources disagree on direction. Fuchs 2009 is part → whole. Fuchs 2024 is both ways (.30–.78 each). Erbeli is
   one way. Eedi backward transfer is ≈ 0 or slightly negative.
3. HYPER, which S is built from, is itself unordered (chunking audit, "organisation").

S is written as a matrix, so a directed S slots in without changing the form. **Stub D (later):** a directed S, where
S_AB ≠ S_BA. Its counted test is a reverse-ratio row (teach the containing component, test the part). Its literature
is Fuchs 2009 Table 5's WP → procedural (+.53) against NC → procedural, the Eedi reverse-reinforcement nulls, and
Cosyn 2021 and Hohensee 2025 (strand A). Interference (S < 0) and AND gates are Stub D's siblings, not this change.

### 2.6 K(t): a separate later stub
- **Current state.** K is fixed at build: k̃ = exp(.25b + .15h + .2ε). Opportunity to learn moves only the rate.
- **What the stub must decide.** Does a change in OTL move the asymptote, the rate, or both? Proposed forms:
  K(t) = K_trait·f(OTL(t)), or K as a slow AR state with an OTL drift.
- **Literature it needs** (the repo holds none of this; a strand is owed):
  - school-change and move studies (H-MOVE says time, not context);
  - summer setting (K15: weak SES link, negative link to prior gain);
  - compensatory-programme fadeout (Bailey 2018: TRIAD .63 → ≈ 0 by grade 4; fadeout *toward* a fixed limit is
    itself evidence for a fixed K, so this source cuts both ways);
  - adoption and home-change studies (asymptote shifts);
  - teacher effects under random assignment (Nye 2004);
  - curricular OTL (Schmidt 2001).
- **Join** with the parked home-shocks item (QUEUE l.998).
- **Its counted test** must be a fadeout or persistence shape (Bailey 2018, about ⅓ a year). A level correlation does
  not qualify, because the general factor produces those for free.

## 3. Adversary response (reviews/2026-11-03-adversary-coupling-stub.md, openai/gpt-6-sol; checked against the code)

1. **"Calling .395 an unfitted prediction overstates it": accepted.** The form was chosen after the base failed, and
   the τ = 1 result was read on seed 0 at a 10-day dose before anything was registered. The draft is changed:
   - .395 is labelled a rule 8 feasibility read that **has seen the counted statistic on seed 0**;
   - τ = 1 and S are frozen in this file now;
   - the counted reading is on registered test seeds only, at the source dose (45–48 sessions), on latent θ and on the
     test score, both reported. Seeds 1–4 at the source dose are owed before review.
2. **"Specify the overlap map independently, including same-domain pairs that do not overlap": partly met, partly a
   gap.**
   - S is HYPER task co-membership (§2.2, now explicit, with the non-overlapping same-domain pair q4/q7 named). HYPER
     predates this stub: it is the chunking structure, so it is frozen and was not chosen for K55.
   - HYPER is not sourced, though. A sourced task–element map on real items is the gap, and the closest asset is the
     human-validated Eedi → CCSS map (core-vs-culture, κ .668).
   - S also reuses the chunking structure, as anchor_strength reuses M, so the two areas' results are not
     independent (coupling-interactions.md).
3. **"b and b′ pass by construction": accepted for b′'s selectivity.** S_AB = 0 by definition there. What b and b′
   still test is that M's dense routes (L, prep, anchors) and the harness do not leak transfer; the base carries
   them, at .002 and ≈ 0.
   - The selectivity evidence the adversary asks for is added as a **report row, K55-p**: across pairs with different
     S (1, 1/2, 1/3: q0←q1, q7←q6, q5←q4), the ratio should scale with S.
   - K55-p is not counted, because no source sizes a proportionality. The source band applies only to K55-a.
4. **"θ/L readouts change measured performance without an acquired gain": checked, and it works against passing.**
   Raising θ_B raises L_A, which lowers θ_A/L_A and so lowers the known state. The base's teach-B arm moves A's score
   by +.0007 on a 3% fall in frac. So the L route cannot carry K55-a to its band for the wrong reason. The latent-θ
   ratio (.29) is reported beside the test ratio (.395).
5. **No cascade, positive gains only, no conservation: kept, and the reason is now stated.** S is row-stochastic, so
   its spectral radius is 1. A cascading transfer at τ = 1 would be at the edge of instability: every gain would
   re-propagate without decay. Positive-only means forgetting B does not erode A. That is a stated limitation, and
   Bailey 2018's fadeout row is where it would show.
6. **Direction (whole → part equals part → whole): agreed, deferred to Stub D** (§2.5).
7. **M is not PSD with the zero diagonal**: already recorded in the audit (EQUATION-AUDIT §1). This draft does not
   touch M.

## Orchestrator: XFER implemented; rule 8 at the source dose (4 Nov 2026; traces/k55_xfer.py, k55_xfer_seed{1..4}.json)

`world.XFER` (default 0; wrappers on attempt() and lessons(), which do not call each other, so transfer does not
cascade). r5 + CHUNK_1104, day-100 branch, 48 sessions over 16 weeks (the source's dose), N 500, spent seeds 1–4:

| seed | K55-a (.25–.80) | K55-b (|.| ≤ .20) | K55-b′ (|.| ≤ .20) | taught q0–2 off → on | untaught q5–7 |
|---|---|---|---|---|---|
| 1 | .500 | −.001 | .002 | .602 → .793 | unchanged |
| 2 | .502 | −.002 | .009 | .620 → .839 | unchanged |
| 3 | .524 | −.003 | .007 | .673 → .874 | unchanged |
| 4 | .521 | −.004 | −.002 | .622 → .817 | unchanged |

- (a) and (b) of rule 8 hold on all four seeds at τ = 1 (no fitted constant): K55-a .50–.52 (Fuchs 2009 .51).
- (c) the predicted risk is confirmed: taught components rise 31–35% by day 100. Full-harness screen on r5 + CHUNK_1104 ±
  XFER (spent seeds 0–1) is next, for which carried patterns that moves.
- Registration waits on memory (transferred gains never decay: AUDIT-INTERACTIONS) and r5.

**Harness screen (r5 + CHUNK_1104 vs + XFER; spent seeds 0 / 1, N 500; out/patterns-v7k-ee-{ch1104,xfer}-seed*.json):**
lost AT3, P8, P9, W1 / AT3, AT4, G4, KP-b, M2; gained AT5, N2, PH, PS1, RG1, Z3 / AT5, G2, LD, N2, NW-i, P1, P9, PS1, SL1,
W1. Only AT3 is lost on both. On r5 AT3_beta sits at its edge ([sealed]–[sealed] against ≥ [sealed]; STATUS's [sealed] is the base
stack), and XFER lowers it to .043 / .042, presumably by adding attainment variance that self-concept reads. P13 rises
.212 → .275 and [sealed] → [sealed] (inside [sealed]–[sealed]); P13r unchanged ([sealed] → [sealed], [sealed] → [sealed]); LA_diff falls [sealed] → [sealed] and
[sealed] → [sealed]; LE_d turns positive (−[sealed] → [sealed], −[sealed] → [sealed]; LE is in doubt). At registration AT3 is an edge-sitting
carried pattern under the harm rule's shift test, which the five counted seeds decide.
