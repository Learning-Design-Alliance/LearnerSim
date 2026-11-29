# c4f design review: sitting-level procedure state (PSTATE) + FRAG

Date 2026-11-01. Independent design review of `reviews/2026-11-01-c4f-procedure-state-design.md`.
**Verdict: REDESIGN** of the candidate's structure and calibration. The copula is sound and should be kept. The
problem is how it is placed, sized and credited.

**Read.** REVIEWER-BRIEF, PROCESS §4–§10, the c4f note, the c4e note and stub, and the last two PREREGISTRATION sections
(the caller asked for these, although the brief's default excludes PREREGISTRATION). Also `traces/es1_decomposition.py`,
STATUS rows for KP-b/c/g, the listed world.py and patterns.py functions with their callers, `score.py` deciding keys,
K41, K43 and **K44** (it now exists and is used below). **Not opened:** any of the programme's private research folders,
`a separate study`, `out/`, and anything for seeds ≥ 32. No model was run. The two toys below
use **assumed** numbers (working copy, not committed). They import nothing from the model.

## Rulings on the five questions

**1. The copula, and its restriction to `answer_kind`.** The form is right. u_i = Φ(ρz + √(1−ρ²)Φ⁻¹(u)) keeps each
item's P(right) exactly, draws nothing from the main stream, and is bit-identical at ρ_P = 0. It is the testlet form.
The restriction is the problem. `answer_kind` is called only from pattern harnesses. No main-world process calls it,
and only HC1 feeds its output back into state, on a branch. So PSTATE changes no learner's trajectory. It changes how
the probe harnesses (ES1, EE, KP, RF1, HC1) read the model. In substance it is a **harness correction**, and it was
found while diagnosing a calibration row that FRAG failed. It is also applied unevenly:
- `answer_short` (TK, PS4, the M1/M2 first answers) is the same no-learning sitting but is left independent.
- `attempt` is excluded because "learning between attempts". Learning between attempts does not stop a procedure
  state from persisting; K44 implication 4 says a state carries over within a sitting.
- The PSTATE claim is about the learner. As placed, it is a property of which function answers the item.

**2. Fairness under §10.** The "new candidate" framing does not meet the rule as written. PREREGISTRATION
recorded that "FRAG is not re-calibrated under a corrected harness". c4f re-calibrates FRAG under a change that acts
only on harnesses. FRAG's adoptability would then depend on a correction made after FRAG's exploration began. §10
requires a redraft that states the counterfactual verdict under the old rows: not registered, calibration unreached.
It also requires that no statistic used in the correction be computed on the candidate first. A fair structure is set
out in B1.

**3. Identifiability.** Two constants fitted to ES1_HA and ES1_gap from the same pairs spend ES1 entirely
(ES1_LA = gap + HA). Nothing counted is left in ES1, and "calibration replication" is implied by the fit (B5).

The two constants are also not separable as the note implies. On CR, FRAG changes only learners who fire. h is
≈ FRAG_H for everyone on these items, because the diagnostic's P(known) is .001/.007/.106. So FRAG raises HA as well:
15% of the top third's pairs are double fires. The system is joint, and FRAG's hump can give two roots.

ρ_P ≈ .9 is too low, and it is not independently sourced:
- Read as a copula at a homogeneous p, S&P's HA (.11 at 61% accuracy) needs latent r ≈ .94 (ρ_P ≈ .97).
- K44 SD7 (Genz 2025, an identical item repeated in one sitting, .063 at 87%) needs r ≈ .93 (ρ_P ≈ .96).
- K44's same-stem testlets (σ² ≈ .55 logit) give only ρ_P ≈ .38. K44 says this does not apply to near-identical items.
- K44 records a GAP: no near-identical maths source. So no independent size exists except SD7, which is identical
  items, physics, one sample, report-only, and best read as an upper bound.

ES1_HA should be a check, not the sizing row (B3, B4).

**4. Moved list.** The list is wrong in four places (B2), and `answer_short` is unaddressed (N3). The stub's wording
on KP-b is in B6.

**5. Decided in advance, or indistinguishable by C4.**
- C4 reads `attempt`, so under c4f C4 equals FRAG's C4 at H\*. PSTATE's only effect on C4 is to change H\*.
- c4e's toy already maps H to bottom S: S_bottom ≤ .41 needs H ≈ .5–.6. The ρ_P rule therefore steers C4.
- No held-out test exists for PSTATE itself. C4 cannot tell a true procedure state from a constant that lets H rise.
- C4 also cannot tell whether a C4-dv pass comes from the right learners. FRAG makes **firers** inconsistent: the
  stable misconception holders, while PSTATE makes non-firers consistent. K44 SD5 (Braithwaite) shows the opposite at
  the same low percentile: Whole Number perseverators 36% with an inconsistent pair, Variable learners 78%.

## Blocking

**B1. Split the candidate.**
- (a) Register PSTATE on its own as a correction to the answer process of probe sittings, under §10:
  - its own stub and blind review;
  - symmetric scrutiny of every `answer_kind` harness and carried row;
  - ρ_P fixed and committed before any run with FRAG_H > 0 and PSTATE on.
- (b) Then redraft FRAG on that base. State the counterfactual verdict (c4e: not registered), and keep a PSTATE-alone
  arm (FRAG_H 0) on every counted seed so that FRAG's added effect is visible.
- Alternative: if PSTATE is meant as a claim about the learner, put the state on the learner. Every answering path
  (`attempt`, `answer_short`, `answer_kind`, `test_score`) would then read it, with test reliability as a stated
  calibration check. C4 would then move through PSTATE too, and PSTATE needs its own counted test.

**B2. Correct the moved list.**
- **KP-b does not move under PSTATE in expectation.** `density`'s diagonal is the cohort mean share of each kind
  (D_jj = mean c_j). A copula that keeps the marginals leaves it unchanged. KPb_before and KPbT_* move only through FRAG.
- **KP-c moves the other way.** Purer per-learner states shrink the off-diagonal, so l1 and l1/l2 fall.
  - Toy (assumed: 5 MC items, 30% stable firers, landing .5, common random numbers): the diagonal is unchanged to
    three decimals; l1 goes .66 → .61 (ρ .8) → .58 (ρ .95); the ratio goes 2.62 → 2.18 → 1.96 (−25%).
  - On the base, KPc_l1 is .744 (band .70–.85, edge-sitting) and KPc_ratio 3.42 (band 3–5). A 25% fall in the ratio
    leaves the band.
  - **A KP-c harm is foreseeable now.** §10 forbids demoting KP-c for c4f's sake.
- **EE1 moves.** Under HARNESS_1101 the deciding EE1_top_over_bottom comes from `ee1_m2`, which places learners in
  deciles by leave-one-out accuracy on their other EE answers. That is a joint-answer statistic: PSTATE sharpens the
  sort and lowers the ratio. It is not "grouped by θ" (only EE2 and the `_h0` keys are).
- **HC1 moves through joint answers.** `correct_error` runs on each wrong answer (two per component) before
  `school_day`, and its gains saturate in (SC_MAX − sc). Correlated errors put the updates on fewer learners.
- **KP-g has no predictable sign.** z is per component, not per framing, so agreement across framings rises along
  with agreement within a framing.
- Fix: add a checks.py lemma (Monte Carlo) that KP-b keys and every single-answer cohort mean are unchanged. Register
  directions with toy sizes for KP-c, EE1, RF1, HC1 and KP-g.

**B3. ρ_P will fit at or near the upper bound.** The model's "near-identical" pairs are consecutive school-framed trap
items of one component. Each item has its own δ (SD .6), plus idio (.35) and per-call effort noise (ZETA·DAILY_SD
≈ .18). So even at ρ_P = 1, inconsistency is E|q1 − q2|, not 0.
- Toy (assumed, centred on the diagnostic's thirds; it overstates the base top by ≈ 25%): the top third's
  inconsistency goes .33 → .17 (ρ .9) → .145 (.95) → .11 (1) with δ SD .6, and .15/.11/.06 with δ SD 0.
- So ES1_HA .11 needs ρ_P ≈ .93–1, within one grid step of the bound. §10 says upper bounds block, so ρ_P would
  absorb the harness's difficulty spread.
- Fix, before the stub: compute ES1_HA at ρ_P = 1, FRAG 0 on spent seeds 0–4 (calibration row only) and register
  the edge rule.
- Consider fixing ρ_P = 1 on principle: one procedure state per component per sitting, as in K44 implication 2. That
  adds no constant, and ES1_HA becomes an unfitted check.
- Re-pairing to difficulty-matched items is a harness correction prompted by FRAG. It goes through §10 on its own.

**B4. Make the calibration rule sequential and frozen.**
- First, ρ_P on principle (B3) or from K44 SD7, with ES1_HA as a check at a stated tolerance; failing that, from
  ES1_HA at FRAG_H 0 only.
- Then FRAG_H from ES1_gap by the c4e rule, with ES1_HA at H\* reported.
- If the gap is again unreached, ρ_P is not retuned: that would be a correction serving FRAG.
- An ES1_HA band, if one is needed: K41 gives an SE only for the difference. Assuming equal variances and a 35/65
  split of ≈ 110 children gives SE_HA ≈ .016, and rule (a) then gives ≈ .062–.158. Disclose the assumptions.

**B5. The counted list leaves one informative test.**
- Test 1 (C4 on the base, credited if S_bottom falls and the gap rises) is built in: fragmentary wrong answers land
  uniformly, so m falls at any H > 0 (checklist 8). Keep it as a no-harm row only.
- Test 3 (replication) is implied by the fit (between-seed SD .047; pooled SE ≈ .02 against a ± .08 band). Make it a
  check.
- That leaves C4-dv. Register now a toy-derived H\* range under PSTATE and the C4-dv outcome it implies. This replaces
  c4e's "probably not rescued", which assumed a small H\*.
- Add report-only mechanism checks with stated predictions: K44 SD5's split (share of firers vs non-firing low
  attainers with ≥ 1 inconsistent pair, against 36% vs 78%), and LA wrong-vs-wrong pairs against K41's ≈ .08. A
  C4-dv pass alongside an inverted SD5 split would mean the right total for the wrong learners.

**B6. What the stub says about KP-b.**
- KP-b is carried and keeps its veto (Queue). It is not demoted (§10), and its K24 mismatch stays disclosed.
- PSTATE does not move it in expectation (B2 lemma). FRAG does: c4e predicted KPb_before ↓ ≈ .2·H from .76 (band
  .6–.8). That is ≈ .64 at H .6 and the edge at H .8. KPbT_weak_e .536 (band .4–.6) should be predicted as well.
- If the registered H\* range reaches the H at which KP-b leaves its band, record before any test seed is spent that
  c4f is predicted to be blocked by KP-b.

## Non-blocking

- **N1.** The copula acts on the mixed q, so it ties known-state slips too. Knowers' 2·SLIP(1−SLIP) = .095 falls
  toward K44 SD8's .022. Whether slips on twin items are correlated is unsized (K44 GAP), so make this an explicit
  choice. P(known) ≤ .11 on these items, so the effect is small.
- **N2.** Only right versus wrong is tied. The MC landing and FRAG's decision stay per item. That is invisible on CR
  (ES1) and visible on EE and KP. Either say so, or tie the landing uniform with the same z.
- **N3.** Either include `answer_short` (TK and PS4 read cohort means, so their expected values do not change) or
  state why it is excluded ("one rule in one place").
- **N4.** Name `RESP_PERSIST` (world.py 386, default 0), the model's existing learner × item persistence, as a
  related mechanism, and state how PSTATE interacts with it.
- **N5.** A rival: ρ that depends on coherence. Dependence falls as a skill matures (K44 SD12), and transitional
  states are the least consistent (K44 §3). Such a ρ alone could make the gap positive. FRAG_H's identification
  assumes ρ_P is constant; say so.
- **N6.** Implementation: index z by learner id, not by position in `idx` (HC1 re-answers a subset), and keep the
  sitting token across `W.branch` (RF1 reads three branches on one day). Add a mutant for each.
- **N7.** K44 SD4 gives ES1's band as .045–.155 under rule "(a)". That is the unwidened CI. Use K41's .019–.181 and
  note the discrepancy.
- **N8.** FRAG's `known()` shape has no effect on these items at year end, so h ≈ FRAG_H everywhere. Say so.
- **N9.** `es1_decomposition.py` restates `answer_kind`'s η instead of calling it. It reproduces the drawn values
  (.092/.280/.265 against c4e's .089/.270/.279) and computes no forbidden key, so it is acceptable as c4e's diagnosis.
  The c4f stub must still be committed before any PSTATE code runs.

## Dependence on K44

K44 arrived during this review. The rulings on ρ_P's size (Q3, B3, B4), on the transitional-learner rival (N5), and
on whether PSTATE should reach `attempt` (Q1) rest on K44 SD4–SD8, §3 and implication 4. K44 finds no near-identical
maths source for dependence, and its SD7 is one physics sample. If a later revision changes SD7 or adds such a source,
B3 and B4 should be revisited.
