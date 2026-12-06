# C1 draft: lesson-attachment (Lessons attach to prior knowledge)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record. The algebra in §1 must be re-derived by a second reader
(PLAYBOOK §5 step 6) before it is used.

**Rung blocker addressed** (`certainty.rung_blockers`): "C1: rivals named from FAN-ABLATION but no written
falsification signature". The record's next step also asks for the rivals' signatures on P8b, absolute and normalised.

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: `out/FAN-ABLATION.md`
  (the record's C0 evidence and the source of both rivals' discriminating-prediction text), `traces/`, the STATUS
  pattern table, `PREREGISTRATION.md` P8 measurement check, `out/audit/*`. The simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `lesson-attachment` record; `a literature note-
  transitions.md` Part A and the synthesis and proposed mechanism; `K21-prior-level-and-gains.md` in full; `world.py`
  code only (`lessons()` l.1471–1496, wrapped by the XFER and MEM wrappers at l.2713–2735, `anchor_strength()`
  l.1499–1507, `rate()` l.1461, `World.limit()` l.869–870, constants l.511, 536);
  `targets.yaml` entries P8_pre_gain, P8_pre_post, IAFM_* (key, band, source, harness statistic only).
- **Model output seen incidentally, not used:** the record's rival text ("the rate arm moves P8b +.362 to +.140");
  K21's scope paragraph quotes the model's P8 values (r(pre, raw gain) +.36 to +.55, normalised +.56 to +.69). None of
  these numbers sets any threshold below; every threshold comes from a published source.
- Line numbers in `current_form` are stale: `lessons()` is now l.1471, `anchor_strength` l.1499.

## 1. The in-world form, and what its algebra does and does not fix

From `lessons()`: gain = G_LESSON · rate · prep · (1 − θ/L), prep = L / mean(L) over learners. So
**gain = G_LESSON · rate · (L − θ) / L̄**: a lesson closes a share of the learner's own absolute gap to their own limit,
scaled by the class-mean limit. The lesson is encoded with p = ENC_FLOOR + (1 − ENC_FLOOR)·σ(ENC_K(A − ENC_MID))
(ENC_FLOOR 0.3), else it yields G_UNANCHORED = 1/8 of the gain. A = Σ coupled θ · e^{−(days since practised)/ACT_DAYS}
over the coupled capacity (ACT_DAYS 10; `organiser=True` sets every activation to 1, but nothing calls it). The
component's forgetting half-life is set to KC_HALF · e^{BETA_LAMBDA(A − ENC_MID)}: a stronger anchor forgets slower.

**Consequence for P8b (second reader required).** With L = k̃ + θ·Mᵀ (`World.limit()`), i.e. L = K + M·θ_coupled, the lesson term's slope in the learner's
own prior on the taught component is ∂(L − θ)/∂θ = M·(dθ_coupled/dθ) − 1 (M here includes any weight M puts on the component itself; not checked). Its sign is set by the coupling M and the
correlation of a learner's coupled and own prior, not by the mechanism's form; the encoding gate (A rises with coupled
θ) and any rate–prior covariance add a positive part. **So P8b alone is not a signature of this mechanism**: the form
can give either sign, and P8b tests it jointly with coupling (M) and the rate mechanism. The signatures below use
observables that isolate the three parts the rivals remove: the anchor gate, the anchor's effect on forgetting, and the
learner-own limit (prep) in place of a curriculum target.

## 2. Rivals and null

| id | mechanism | removes |
|---|---|---|
| null | prep = 1, every lesson encoded (no anchor gate, no anchor-dependent forgetting) | all three parts |
| curriculum-ceiling | gain = G·r·max(0, 1 − θ/T), T the component's lesson target (mean limit); prep dropped (K21 stage 1) | the learner-own limit; keeps a ceiling at the curriculum's target |
| rate-only | prior-level effects carried by the learner's rate alone | the coupled, domain-specific route; prior acts as a trait |

## 3. Falsification signatures

### 3.1 Anchor supplied before a lesson: effect at an immediate and a delayed test (vs null, vs both rivals)

**Observable.** Advance organiser (anchor activated before the lesson) against none, same learners' prior, effect size
on a test ≤ 1 day after and ≥ 3 weeks after.
**Target.** Registrable from Luiten, Ames & Ackerson (1979 report FULL; 1980 ABS; I3 1.2): Glass's Δ .21 (SE .04, n =
110) at ≤ 1 day; .19 / .20 / .23 / .30 / .38 at 2–6, 7, 8–20, 21, 22+ days (cells n = 8–17). I3's pattern P2.
**Direction and size.** The in-world form predicts a positive immediate effect (encoding gate) that grows with delay
(slower forgetting at higher A). The null and both rivals have no anchor term, so they predict 0 at every delay. Sinks
the in-world form if the organiser effect is ≤ 0.05 at both delays, or if it shrinks with delay (delayed − immediate
< −0.1); sinks the null and rivals if either effect is ≥ 0.15. On the published values the anchor reading survives and
the rivals do not, but only for adult and school-age verbal material (Luiten's ability split: high .23, low .13).
**Harness.** In-world this needs the `organiser=True` branch driven by a lesson harness; none calls it today
(isolation harness: none).

### 3.2 Domain specificity of the prior-knowledge benefit for new content (vs rate-only)

**Observable.** With items new to everyone, r(prior knowledge in domain X, learning of new X items) minus
r(prior in domain Y, learning of new X items).
**Target.** Registrable, direction only: Witherby & Carpenter 2022 (I3 4.2, ABS): prior knowledge "positively related to
new learning for items from that domain but not from the other domain".
**Direction and size.** The in-world anchor is coupling-weighted (M is zero across domains), so it predicts the within-
domain r exceeds the cross-domain r. Rate-only (rate is a learner trait, the same in every domain) predicts the two are
equal. Sinks the in-world form if within − cross ≤ 0.05 with cross-domain r clearly positive; sinks rate-only if
within − cross ≥ 0.15 with cross ≈ 0. Sizes are not in the abstract, so a registration needs the paper's correlations.
**Data.** No held corpus observes this: it needs the same learners' prior in two domains and learning of new items in
one. Literature target only.

### 3.3 Learning rate spread per opportunity (vs rate-only)

**Observable.** iAFM on practice logs: SD across learners of the learning rate ÷ SD of initial knowledge (logits).
**Target.** Existing held-out targets `IAFM_delta`, `IAFM_theta` (Koedinger et al. 2023); K21 PG1: ≈ [sealed] (.015/[sealed]),
band .01–.10 (Lee et al. 2026: perhaps several times larger). Held data: ASSISTments learning-rate study, rate SD 0.005
vs level SD 1.01–1.64 (H1 §1b, floor passes ASSISTments only).
**Direction and size.** Rate-only can carry prior-level effects on gain only if per-opportunity rates differ across
learners by much more than this. Sinks rate-only if the rate needed to carry a prior-gain correlation of the size in the
data implies rate SD / intercept SD above 0.10. The in-world form does not need rate spread (its prior effect runs
through A and L), so a ratio inside .01–.10 does not sink it. This separates the rivals only jointly with the rate
mechanism (which owns RATE_B and `drift`).

### 3.4 Gain of learners already above the lesson's target (vs curriculum-ceiling)

**Observable.** The lesson gain on the taught component for learners whose pre-lesson level already exceeds what the
lesson teaches, against learners below it; or a lesson pitched one component lower against one at level (K21 PG3).
**Target.** Registrable, direction only: Engel, Claessens & Finch 2013 (ABS): exposure to basic content already mastered
"was negatively associated with math achievement"; "children with the lowest levels of math skills benefited from
exposure to this basic mathematics content whereas other children benefited from exposure to more advanced content".
**Direction.** The in-world form has no lesson target: gain ∝ (L − θ), so a learner above the lesson's content still
gains in proportion to their own remaining gap, and more so the higher their limit; pitching lower changes nothing.
Curriculum-ceiling predicts ≈ 0 gain for learners above T and a sign flip under a lower pitch (lower gains above the
pitch, higher below). Sinks the in-world form if learners above the target gain ≤ 25% of what equally distant learners
below it gain; sinks the ceiling rival if the two gains are equal within 25%. No held corpus has a pitch manipulation;
Duflo et al. 2011 (tracking, +.14 SD, all levels benefit) bears on K21's stage 2 (teacher pitch), not on this rival.

### 3.5 P8b on both scales (joint test, as the record's next step asks)

**Observable.** r(pre, post − pre) and r(pre, normalised gain) on standardised pre and post tests over a school year
(`P8_pre_gain`, held-out; the miss is harness-level: band from a normalised-gain mean, harness absolute).
**Targets.** Simonsmeier et al. 2022 (FULL, K21 1.1): r(pre, absolute gain) −.263 [−.370, −.149]; r(pre, normalised gain)
−.059 [−.150, .034], prediction interval [−.688, .621]; MAP grades 3–8 observed r(fall, raw gain) −.13 to +.03,
true-score ≈ 0 to +.2 (K21 1.2).
**Direction.** Curriculum-ceiling predicts negative on proportion-correct tests (ceiling at T); rate-only predicts the
sign of the rate–prior covariance; the in-world form's sign is not fixed (§1). So: a positive r(pre, raw gain) above
+.20 at the harness's reliability sinks the in-world form *jointly with its coupling*; a negative value does not
separate it from the ceiling rival. Report both scales and true θ (K21's instruction); never use P8 to choose a constant.

### 3.6 Activation by recency (direction only, no target)

The in-world gate counts an anchor at e^{−Δ/10 days} of its strength, so a lesson right after the coupled components
were practised encodes better than one 30 days later at equal coupled mastery (Bransford & Johnson 1972; Brod 2021: an
unactivated anchor "can be unused"). No sized source was read and no dataset varies prerequisite recency before a
lesson; this is recorded as a prediction with no target.

## 4. Conditions (proposed; most are `unspecified` in the record)

- **assessment_support:** advance-organiser experiments (Luiten et al. 135 studies), lab prior-knowledge studies
  (Witherby & Carpenter; van Kesteren 2014), school-year growth data (MAP, Simonsmeier) for the joint test.
- **performance_regime:** typical (end-of-lesson and delayed tests), not speeded.
- **measurement_assumptions:** observed scores; gain scale matters (absolute vs normalised vs theta can flip sign; K21
  1.3, 1.6). Every reading names its scale.
- **temporal_scope:** a lesson to about a month for the anchor effect (Luiten's longest cells); a school year only for
  the joint P8b test.
- **population_context:** school-age and adult learners on verbal and maths material; I3 3.5: the anchor benefit may
  be smaller in younger children.
- **claim_support:** performance claims about gains and retention after lessons; no state claim about schema structure.

## 5. Verdict

**C1-READY DRAFT.** Rivals and null named; a signature against each (3.1 all three; 3.2 and 3.3 rate-only; 3.4
curriculum-ceiling) on registrable literature targets and one existing held-out target (IAFM); conditions written.
Findings for the reviewer: (a) by the form's algebra, P8b is a joint test with coupling and rate and cannot by itself
sink this mechanism; (b) no held dataset observes the anchor-specific signatures (3.1, 3.2, 3.4): they rest on
literature targets, two at abstract level with direction only, and need a lesson isolation harness (none exists).

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `lesson-attachment` record, world.py (`rate()` l.1461, `lessons()` l.1471–1496 including the `CURRIC_LESSON`
branch, `anchor_strength()` l.1499–1507, `World.limit()` l.869–870, constants l.376, 511, 536), I3 §§1.2, 3.5, 4.2 and
pattern P2, K21 §§[sealed]–[sealed], [sealed]–[sealed], [sealed]–[sealed] and the PG table, and the `targets.yaml` entries for IAFM_delta, IAFM_theta
and P8_pre_gain (key, band and role only). No model output was opened and the simulator was not run.

**Verified.** gain = G_LESSON·rate·(L − θ)/L̄ matches the code. So do ENC_FLOOR 0.3, ENC_K 8, ENC_MID 0.3,
G_UNANCHORED 1/8, ACT_DAYS 10, BETA_LAMBDA 1, KC_HALF 195, and the fact that `organiser=True` is never called. The draft
leaves out the misconception "hybrid" branch, which halves the gain; it belongs to the misconceptions mechanism. The
Luiten Δ values and cell sizes, the ability split, Witherby & Carpenter's quote, the Simonsmeier r values with their CI
and PI, the MAP ranges, the Engel quotes and Duflo's +.14 SD all match I3 and K21. The null and the conditions are
written. §1's finding is sound: P8b's sign is set by M and the rate–prior covariance, not by the form. That answers the
record's next step ("signatures on P8b") by showing that P8b alone cannot carry it.

**Verdict: REVISE.** The gaps:
1. **§3.1 does not separate the form from curriculum-ceiling.** The draft's own table says curriculum-ceiling removes
   only the learner-own limit. In world.py the `CURRIC_LESSON` branch replaces only the gain line, and the encoding gate
   (`encoded`) and the anchor-dependent half-life (`w.half`) still apply. So that rival also predicts a positive organiser
   effect, and "both rivals have no anchor term, so they predict 0" is wrong for it. §3.1 separates the form from the
   null, and from rate-only only if rate-only is defined without the gate. The record does not define it either way.
   Write rate-only's equation (does it keep the gate and the anchor half-life?) before §3.1 is counted against it.
2. **§3.3 cites the wrong targets and does not separate.**
   - In targets.yaml, `IAFM_delta` is the population learning rate (band [[sealed], [sealed]] log odds per opportunity) and
     `IAFM_theta` is mean initial knowledge, both `role: fit-band`. Neither is the SD ratio, and neither is held-out.
     The .023 ratio is K21's PG1, a calibration target.
   - The signature also cannot sink rate-only on the data cited. Observed school-year prior–gain correlations are
     about zero (MAP −.13 to +.03 observed, 0 to +.2 true score), and a correlation that size needs almost no rate
     spread. So a ratio inside .01–.10 is satisfied by rate-only and by the in-world form alike.
   - Recast §3.3 so that rate-only predicts a prior–gain relation the data contradict, or drop it. §3.2, which is
     literature-only and direction-only, is then the sole signature against rate-only. The verdict's phrase "one
     existing held-out target (IAFM)" should go.
3. **§3.4's observable is not what its source measured.** Engel et al. (abstract) report that classroom exposure to
   already-mastered content correlates negatively with achievement (ECLS-K, observational). They do not report the gain of
   learners above a lesson's target against "equally distant learners below it". The 25% thresholds are stated but have
   no source, and no dataset is named that could measure them. Either tie the signature to the K21 PG3 pitch manipulation
   as a simulation-side prediction against a registered direction, or say plainly that §3.4 rests on a direction from an
   observational abstract.
4. **§3.1's in-world direction needs its size.** With KC_HALF 195 d and BETA_LAMBDA 1, a 0.3 rise in A lengthens the
   half-life by e^{0.3}. Over 21–30 days that changes retention by about 2 points, so "grows with delay" may be too small
   to see against Luiten's cells (n = 8–17, from different studies, not within-study). State the in-world delayed-minus-
   immediate difference the form implies, from the equation, before using Luiten's slope as a target.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml` and `world.py` (`lessons()` with its `CURRIC_LESSON` branch and the misconception hybrid, `rate()`,
`anchor_strength()`, the constants). No model output was opened and the simulator was not run. Values marked (derived)
are worked by hand from the code.

**1. The rivals' equations, written (check gap 1).**
- **Curriculum-ceiling** is the `CURRIC_LESSON` branch as coded: gain = G_LESSON · mean(rate) · max(0, 1 − θ/T), T the
  component's population-mean limit. It replaces only the gain line: **the encoding gate and the anchor-dependent
  half-life stay**. So it predicts the organiser effect the form predicts, and §3.1 does not separate them; "both
  rivals have no anchor term" is struck.
- **Rate-only** is written as: gain = G_LESSON · rate_i · max(0, 1 − θ/L̄) with **every lesson encoded and the half-life
  fixed at KC_HALF** (no gate, no anchor half-life, no prep): prior-level effects on gain come only from the learner's
  rate. This is the definition counted from now; the record's rival entry is changed to say it.
- **Null:** prep = 1, every lesson encoded, half-life fixed (the record's), i.e. rate-only with the rate common.
- So §3.1 separates the form from the null and from rate-only; §3.4 (rewritten, item 3) is the signature against
  curriculum-ceiling.

**2. §3.3 dropped (check gap 2).** The IAFM targets are a population rate and a mean initial level (fit bands, not
held-out), and an SD-ratio inside .01-.10 is met by rate-only and the form alike. §3.3 is withdrawn, as is the phrase
"one existing held-out target (IAFM)". Against rate-only the signatures are §3.1 (rate-only, as now defined, has no
anchor term) and §3.2 (direction only, literature).

**3. §3.4 against curriculum-ceiling, re-tied to what each equation says (check gap 3).** Engel et al.'s abstract is
an observational ECLS-K association of exposure to already-mastered content with lower achievement; it is kept only as
a supporting direction, said plainly, and the 25% thresholds (no source) are withdrawn. The signature is the
simulation-side contrast K21 PG3 sets out, against a registered direction:
- **Observable.** The effect of a lesson (lesson against a skipped lesson, randomised) on its own component, for
  learners whose pre-lesson level on that component is already at or above the curriculum's target for it (in the
  world θ ≥ T, the population-mean limit; in data, at or above the lesson's mastery criterion on a pre-test, a stated
  mapping assumption), excluding learners whose misconception on the component exceeds their anchor (the hybrid branch
  halves their gain, a misconception-mechanism matter).
- **Curriculum-ceiling predicts exactly 0** lesson gain for them: max(0, 1 − θ/T) = 0 when θ ≥ T.
- **The form predicts a positive gain** for every such learner whose own limit is above θ: G_LESSON · rate · prep ·
  (1 − θ/L) > 0 when T ≤ θ < L, which is every above-target learner with L > θ (derived from the gain line; learners
  with θ ≥ L gain 0 under both).
- **Rules:** a lesson-effect interval for the above-target group that includes 0 and lies wholly below half the form's
  computed gain for that group (computed by a lesson simulator statistic on the world, before registration) sinks the
  form in favour of curriculum-ceiling; an interval wholly above 0 sinks curriculum-ceiling. Practice gains are held
  equal by the randomised skip. No held corpus has this manipulation (C4).

**4. §3.1's size from the equation (check gap 4).**
- Immediate effect, through the encoding gate: at the anchor strength A .3 (ENC_MID) the chance of encoding is .65 and
  the expected gain multiplier p + (1 − p)/8 is .694; a full organiser (every activation 1, A near 1) makes it .998, so
  the lesson's gain rises by about **44%** (derived). Positive whatever the lesson's size.
- Delayed effect, through the half-life: h = KC_HALF e^{A − ENC_MID} = 195 d at A .3 and 393 d at A 1.0. The retention
  factor of the gain over 30 days is .867 against .929 (21 days: .903 against .949; derived from the hyperbolic decay).
  Delayed minus immediate effect = gain_no (1 − r_lo) − gain_org (1 − r_hi): with gains of 1.0 and 1.44 (in units of the
  no-organiser gain) and 30 days, **+.031 of the no-organiser gain**; smaller for a partial organiser (A + .3: about
  +.01). So the form predicts an effect that is **nearly constant with delay** (growing by a few per cent of one
  lesson's gain over a month), not one that grows visibly. "Grows with delay" is withdrawn.
- Luiten's cells rise from .21 at ≤ 1 day to .30-.38 at 21+ days, between studies (n 8-17 a cell): larger growth than the
  form gives. That is a C4 tension, recorded, not used to sink anything: the cells are between-study and not
  delay-randomised.
- **Rules (replacing the draft's):** against the null and rate-only, immediate and delayed effect intervals that both
  include 0 and lie wholly below .10 sink the form; either interval wholly above 0 sinks the null and rate-only (Luiten
  .21, SE .04, is such an interval at ≤ 1 day). The draft's shrink clause (delayed − immediate < −.1) stays as a form
  check: the form gives ≥ 0.

**Revision round 2 (answering the first cross-family check, below).**
- **Rate-only and the null, re-written to the record.** Every account keeps the learner's own remaining-gap term
  max(0, 1 − θ/L) with the learner's own L (the record's null changes only prep and the gate); round 1's L̄ is
  withdrawn. **Null (the record's):** gain = G_LESSON · rate_i · max(0, 1 − θ/L), every lesson encoded, half-life fixed
  at KC_HALF (prep = 1). **Rate-only:** the claim that, beyond that shared remaining-gap term, prior-level effects on
  gain are carried by the learner's rate alone, with no prep, gate or anchor half-life. As an equation it is **the same
  as the null**; it differs in what it says carries the prior-gain relation (the rate's covariance with prior level),
  which §3.2 tests by domain specificity (a learner's rate is the same in every domain). §3.1 is a signature against both
  (neither has an anchor term); §3.2 against rate-only.
- **§3.1's delayed-minus-immediate, both cases recomputed.** Delayed − immediate = gain_no(1 − r_lo) − gain_org(1 − r_hi),
  in units of the no-organiser gain, at 30 days:
  - full organiser (A .3 → 1.0): gain multiplier 1.438, h 195 → 393 d, retention .867 → .929: **+.031**;
  - partial (A .3 → .6): multiplier .949/.694 = 1.368, h 195 → 263 d, retention .867 → .898: .133 − 1.368 × .102 =
    **−.007** (round 1's +.01 was wrong).
  So the form's effect is nearly constant with delay and its change can be of **either sign**, within about −.01 to
  +.03 of one lesson's gain over a month. The form check is restated: a shrink of the effect by more than **.1 of the
  no-organiser gain** (delayed − immediate < −.1) contradicts the form, since its change lies within −.01 to +.03 for any
  organiser strength from A .3 up (the change is −.007 at A .6 and +.031 at A 1, and passes through 0 between; at
  smaller rises in A both gains and retentions converge and the change tends to 0). Round 1's "the form gives ≥ 0" is
  withdrawn. The sink rules against the null and rate-only (both intervals including 0 and wholly below .10, or either
  wholly above 0) are unchanged.
  Evaluated on a grid of the organiser's anchor strength (A from .3 to 1.0 in steps of .1, 30 days, the same
  equations): −.009, −.011, −.007, +.002, +.012, +.022, +.031; the minimum is −.011 (A .5), so the form's change lies in
  **[−.012, +.032]** for A ≤ 1 (A is a share of coupled capacity, at most 1), and the −.1 form check is well outside it.

**Revision round 3 (answering the second cross-family check, below).**
- **§3.1's sink, conditional on the form's computed effect.** The form's immediate organiser effect is proportional to
  the lesson's own gain: it is (m(A_org) / m(A_ctrl) − 1) × the control arm's lesson gain, with m(A) = p(A) + (1 − p(A))/8
  increasing in A (so the effect is **> 0 whenever the organiser raises A**; derived), and its size depends on the
  control arm's anchor strengths and the lesson's gain. Both are computed by running the world through the registered
  design (a lesson simulator statistic with `organiser=True` against off, the same learners, test at ≤ 1 day and at the
  registered delay), giving E_form at each delay. **Rules (replacing round 2's .10):** immediate and delayed effect
  intervals that both **include 0 and lie wholly below E_form/2** at their delay sink the form in favour of the null and
  rate-only; either interval wholly above 0 sinks the null and rate-only. The −.1 shrink check is restated in the same
  units: delayed − immediate below −.1 of the control arm's lesson gain contradicts the form.
- **§3.2 withdrawn as a signature against rate-only.** The check is right: rate-only, as written to the record, keeps
  the learner's own limit L, and L carries domain-specific coupled knowledge (L = k̃ + Mθ_coupled), so rate-only also
  predicts a within-domain prior-gain relation stronger than the cross-domain one. §3.2 does not separate it from the
  form and is kept only as a further design for the coupling mechanism. Against rate-only (and the null, the same
  equation) the signature is §3.1: neither has an anchor term, so both predict no organiser effect at any delay.
- **The grid, complete.** A from .3 to 1.0 in steps of .1: **0**, −.009, −.011, −.007, +.002, +.012, +.022, +.031 (A .3
  is the control's own strength, so 0 by definition); range [−.012, +.032] for A ≤ 1, as stated.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the pass
used; $0.03-.04 a call). Three rounds:
1. REVISE: rate-only's and the null's equations replaced L with L̄; the partial-organiser delayed change was −.007, not
   +.01. Round 2.
2. REVISE: the §3.1 sink needed the form's computed effect (it scales with the lesson's gain); §3.2 does not separate
   rate-only (its L carries coupled knowledge); the grid omitted A .3. Round 3.
3. **PASS**: all four gaps answered; new problems none.

**Operative signatures:** §3.1 (organiser effect, E_form computed) against the null and rate-only; §3.4 (above-target
lesson gain) against curriculum-ceiling; §3.5 (P8b) stays a joint test with coupling and rate, not counted alone.
