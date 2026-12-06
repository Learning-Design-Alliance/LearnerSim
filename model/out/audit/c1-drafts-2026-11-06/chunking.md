# C1 draft: chunking (Chunks: hyperedges become one element)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record.

**Rung blockers addressed** (`certainty.rung_blockers`): "C1: no falsification signature; C2: confirmed code/design
disagreement (takeover grows without use; CHUNK_1104 off)". Only the C1 part is in scope here; the C2 disagreement
matters to C1 because a signature has to say which form it tests (§1).

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: `out/NOCHUNKS-R5.txt`
  (the source of the no-chunks rival's discriminating-prediction text), `out/EQUATION-AUDIT.md`, `out/audit/chunking*`,
  `out/audit/chunk-spurt-trace-s0.json`, `traces/windtunnel_B07.md`, `out/windtunnel-rig1.json`, the STATUS pattern
  table. The simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `chunking` record; `a literature note-
  persistence-structure.md` in full; `I3-attachment-transitions.md` Part B and its proposed mechanism (2); `world.py`
  code only (`elements()` l.1577–1604, `readiness()` l.1607–1610, the composite-attempt block l.1843–1869, constants
  l.405, 507, 533); `targets.yaml` entries P10_spurt, P10_var_ratio, T1_* (band, source, harness statistic only).
- **Model output seen incidentally, not used:** the record's `harness_note` (wind-tunnel B07 values for P10) and the
  no-chunks rival text ("P10, T1 events vanish; no credited harm"). Neither sets any threshold below.
- The relational-state rival is taken from the record and from I3b's summary of the audit's §4.ii sketch, not from the
  audit file itself, which was not opened.

## 1. The in-world form (as coded)

- Readiness = min over the edge's components of θ/L, ÷ CHUNK_LEVEL (0.70), × min(1, together/CHUNK_COUNT) (25), where
  `together` counts **every** composite attempt on the edge, guesses included (I3b Q1).
- Discovery hazard per attempt = DISC_H0 · σ(DISC_K(ready − 1)) · (1 + IMPASSE · last_fail); on discovery pK = PK0 =
  0.10, prof = PROF0 = 0.60.
- After discovery, pK += TAKEOVER · pK(1 − pK) on every attempt (CHUNK_1104 = 0: whether or not the route was used;
  the design says only when used, the C2 blocker); prof += PROF_RATE(1 − prof) when used. **pK and prof never decay.**
- On the chunked route an item's level is mean(θ) · prof and it poses one automated element; the worked route's level
  is 0.5·min θ + 0.5·mean θ, minus overload from unautomated parts. Route choice is a draw on pK, with no item features.
- Edges are five fixed sets per domain (HYPER), the same for every learner; none nests in another.

Signatures below are stated for this form; where the design form (CHUNK_1104 on) predicts differently it is said.

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null (no-chunks) | no chunk formation: composites always on the worked route | the record; Lee & Anderson 2001 (I3b 4.4: in one task the whole is its parts) |
| relational-state | the relation among an edge's components is a learnable state inside each hyperedge | the record (audit §4.ii); Heffernan & Koedinger 1997, 1998 (I3b 5.1–5.2) |
| (named in the sources, not in the record) instance | per-item instances race the algorithm (Logan 1988; I3b 6.4) | recorded for the reviewer; not given a signature here |

The relational-state rival has no equation (its record's next step is a "redesign stub"), so its predictions below are
directions taken from its sources.

## 3. Falsification signatures

### 3.1 In-world vs relational-state: composition deficit among prerequisite-holders

**Observable.** Among learners who answer every part of a composite correctly (each part asked alone), the share who
fail every composed item, and the composite success minus the product of the parts' success for the same learner and
week.
**Targets and data.** Literature, school age, sized: Heffernan & Koedinger 1998 (FULL via extraction): of 43 ninth
graders who met the prerequisites, **17 (40%)** failed every composed symbolization problem; 1997: a **22-point**
deficit of composed below decomposed items scored both-parts-correct. Held data where a registration could look: KDD
Cup 2010 Algebra I and Bridge to Algebra (DataShop ds4524) multi-KC steps; XES3G5M's conjunctive triples (2,425 of
11,203; I3b 5.3). Instrument: fit AFM, a conjunctive model and a conjunctive-plus-integration model with the same code
(I3b Q5), with a detection floor and a positivity check (learners holding all parts must exist in the data).
**Direction and size.** The in-world form has no term that lowers a composite below what its parts' levels give once
the parts are automated (the overload cost then vanishes, and the chunked route only raises the level), so it predicts
the integration term is ≈ 0 among prerequisite-holders, and an all-fail share no larger than independence given each
learner's composite rate. Relational-state predicts an integration deficit concentrated in a subgroup. Sinks the
in-world form if the integration term is ≥ 0.10 in probability (or the all-fail share among prerequisite-holders is ≥
20% where independence predicts under 5%); sinks relational-state if the integration term is ≤ 0.03 with a passed floor.
**Note.** The null (no chunks) predicts the same absence of an integration deficit as the in-world form, so this
signature separates relational-state from both and **cannot sink the in-world form in favour of the null**.

### 3.2 In-world vs relational-state: order and recombination

**Observable.** (a) Speed and accuracy when the composite is run in the reverse order of practice; (b) transfer to a
recombination that keeps part of an edge and adds a component from another edge.
**Targets.** Literature only: Anderson, Fincham & Douglass 1997 (ABS: practised rules become directional); Sakai et al.
2003 (ABS: recombinations that keep a learner's own chunk boundaries transfer, ones that cut them do not; boundaries
differ between learners); Rickard & Bourne 1996 (ABS: item-retrieval chunks give no transfer when elements change).
**Direction.** The in-world chunk is symmetric and has no order, its boundaries are HYPER's, identical for every
learner, and a recombination crossing edges gets no chunk at all. So it predicts: no order asymmetry; no between-learner
variation in which groupings transfer. Sinks it (favours a relational state with direction and learner-specific
structure) if a practised order is faster or more accurate than its reverse by a reliable margin, or if learners given
the same material transfer different recombinations. No size was read in any source, and **no held dataset observes
either**: school-maths logs neither reverse an order nor vary groupings by design.

### 3.3 In-world vs null: a dated formation event in composite performance

**Observable.** Per learner and multi-KC composite, the residual of composite success (and response time, where logged)
after a parts model, tested for a single step change (one changepoint) against a smooth trend.
**Targets.** `P10_spurt` (held-out; van der Maas & Molenaar 1992: "spurts", "increased variability ... during
transitional periods") and `P10_var_ratio`; T1 (Donner & Hardy 2015, FULL: a post-transition drop in [sealed] of
transitions, recovery above the old trajectory within 50 exercises in > 80%; diagnostic). Literature for the route
switch: Rickard 1997 (~60 exposures per item to complete retrieval), Tenison & Anderson 2016 (abrupt RT changes).
**Direction.** The in-world form predicts, after discovery, a rise in composite success relative to the parts model on
the edge's items over the following attempts as pK takes over; the null predicts no step (composite performance follows
the parts). Whether the change right after discovery is a drop or a rise is set by PROF0 against the worked route's
overload cost, so the in-world form can predict either: T1's 78% drop constrains PROF0, it does not separate the forms.
**Size.** Not available. P10's own registry notes say the source gives no magnitude ("lists sudden jumps as a
qualitative catastrophe flag"); every constant that sets the step's size (DISC_H0, DISC_K, TAKEOVER, PK0, PROF0) is a
judgement constant with no sourced value (record: "source: none (I3 priors are design suggestions)").
**Data.** No dataset records a formation date. A changepoint reading on DataShop multi-KC steps (with
`ms_first_response`-style RTs on ASSISTments) is registrable but has never been floored: a planted step of a stated size
must be recovered first, and the step size to plant has no source.

### 3.4 In-world (as coded) vs its own design and vs the sources: fallback after disuse

**Observable.** Share of composite answers given by the chunked route (fast, retrieval-like responses) at a test days
after training, against the share at the end of training; spaced vs massed training.
**Target.** Rickard, Lau & Pashler 2008 (ABS): learners who moved to retrieval faster during massed training used it
less days later and fell back to calculating; the spaced set reversed. Direction only.
**Direction.** As coded, pK never decays, so the in-world form predicts the route share at a delayed test is at least
the end-of-training share for every learner. A delayed share that falls (fallback) sinks the coded form; I3b Q2 and Q7
recommend a use-dependent pK decay, which would pass. This is a signature against the coded form, not against a named
rival, and it needs per-attempt route evidence (RT), which no held maths corpus supplies with a training-then-delay
design.

## 4. Conditions (proposed)

- **assessment_support:** expert–novice recall (Chase & Simon, Gobet), RT studies of strategy shifts (Rickard, Tenison &
  Anderson, Donner & Hardy), school algebra composition (Heffernan & Koedinger, ninth grade).
- **performance_regime:** practice, typical, with speed where RT is logged.
- **measurement_assumptions:** the composite and its parts are separately scored items; a chunk is never observed
  directly, only through RT shape, composition deficits or changepoints.
- **temporal_scope:** weeks to months of practice on the same relation (I3 9.1: first pieces ~125 exercises, 2–3
  months).
- **population_context:** adults and ninth graders; the model's learners are about 9–10 years old, where no source read
  sizes any of these signatures (I3b 3.5 and 4.2 are the nearest: child chess experts, grades 4–6 addition).
- **claim_support:** state claims about expertise structure, and the record already says "no performance claim on school
  tasks"; the signatures above would be the first.

## 5. Verdict

**BLOCKED: no observable separates the in-world form from the no-chunks null on any existing target or dataset.** The
one sized school-age signature (3.1, composition deficit) separates the relational-state rival from the in-world form
and the null together, so it cannot favour the null; the vs-null signature (3.3) needs a dated formation event, which no
dataset records, and a changepoint instrument that has never passed a detection floor, for a step size no source gives
(P10's band has no magnitude in its source, and every constant that sizes the step is a judgement constant). The
order, recombination and fallback signatures (3.2, 3.4) have directions but no held data. What would unblock C1: a
registered changepoint (or integration-KC) reading on DataShop/KDD Cup multi-KC steps with a passed floor at a planted
step, or a dataset that records strategy reports or per-attempt RT around a composite's first fast solutions. The C2
code/design disagreement (CHUNK_1104) should be settled first, because 3.3 and 3.4 predict differently under the two
forms.

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `chunking` record, world.py (`elements()` l.1577–1604, `readiness()` l.1607–1610, the composite block l.1843–1869,
constants l.405, 507, 533, 622), I3b §§2.1, 3.1, 5.1–5.2, 7.2 and Q5, and I3 §9.1. No model output was opened and the
simulator was not run.

**Verified.** The form in §1 matches the code:
- readiness = min θ/L ÷ 0.70 × min(1, together/25), with `together` counted on every composite attempt;
- hazard DISC_H0 0.05, DISC_K 8, IMPASSE 1;
- PK0 0.10, PROF0 0.60, PROF_RATE 0.05, TAKEOVER 0.12;
- CHUNK_1104 = 0, so pK grows on every attempt after discovery;
- no decay of pK or prof;
- the worked route at 0.5·min θ + 0.5·mean θ;
- HYPER's five fixed sets. They do not nest, but they do overlap: (4, 5, 6) and (5, 6, 7) share two components.

The Heffernan & Koedinger 17 / 43 (40%) and 22-point figures, Donner & Hardy's 78% and > 80%, and the Anderson, Fincham &
Douglass directionality match the strand files. The null and the conditions are written.

**Verdict: REVISE.** I agree with the draft that it does not reach C1. I differ on the cause, and on what would unblock
it:
1. **The signature against the null lacks a size, and no external source is needed to give it one.** §3.3 says no source
   sizes the formation step. But C1 needs a stated prediction of the form itself, and that can be derived from the coded
   form. Given PK0, PROF0, TAKEOVER and the worked route's overload, compute the step the in-world form predicts in the
   composite residual, either analytically or on a non-counted harness. Then plant that step in the changepoint floor.
   §3.1 of the item-memory draft gives the in-world form's predicted size the same way. Without the size, an absent step
   cannot sink the form, so §3.3 is not yet falsifiable. The draft's verdict says the same, but blames missing data.
2. **§3.1 asks the wrong group for a zero integration term.** The draft says the form "predicts the integration term
   ≈ 0 among prerequisite-holders" (defined as learners who answer each part correctly). I3b Q5's reading of the code is
   narrower: a deficit arises only through overload, so it is absent only where the parts are **automated**
   (θ/L above the `auto_at` threshold). Learners who answer the parts correctly but have not automated them still carry
   overload, and the form gives them a deficit.
   - A further point not in I3b: a composite is scored as one logistic on its level and difficulty, not as a product
     of the parts. So "composite minus product of parts" can come out positive, and its sign depends on the composite
     items' difficulty.
   - Restate the in-world prediction for the subgroup it covers (parts automated), and say how part accuracy stands in
     for automation in the data. Otherwise a 40% all-fail share could be the in-world form's overload, and the
     signature would not separate the form from relational-state.
3. **Two source claims are stronger than their abstracts.**
   - Rickard, Lau & Pashler 2008 (I3b 2.1) compare set sizes (shorter against longer lags). The abstract reports a
     reversal at a test days later. It does not report that "learners who moved to retrieval faster ... fell back"
     within a learner, and it does not report "spaced vs massed training". The cleaner signature against the coded form
     is the condition × phase reversal itself. The coded pK grows per attempt whatever the lag, so it cannot give a
     reversal.
   - Sakai et al. 2003 report that segments preserving clusters were "more accurate and quicker", not that segments
     cutting them "do not" transfer.
4. **The order of work stands.** The C2 code/design disagreement (CHUNK_1104) has to be settled before §3.3 and §3.4 are
   registered, as the draft says, because the two forms predict differently.

## Revision 2026-11-24 (for V1; answers the 6 Nov check)

Written 2026-11-24 by claude/unspecified, from world.py's code (`elements()`'s composite block, the discovery and
takeover block in the attempt loop, `rich_contract`, constants l.556, 560-566, 668, 688, 695) and the check above. No
model output for this mechanism was opened while writing it. The CHUNK_1104 question (gap 4) is being settled by a
separate pre-registered test (diag/chunk1104_test.py); every prediction below is given for both forms where they differ.

**The coded composite, restated for the signatures.** On a composite item for edge e (components c in e), with
blend = .5 min θ + .5 mean θ:
- worked route: level = blend; unautomated elements Σ_c [θ_c/L_c <= .75] (1 + 3 (1 - θ_c/L_c)) + item_ext, automated
  .3 each; overload = max(0, unautomated + .3 automated - capacity), capacity = 3 + .8 b + .25 (age - 8.5).
- chunked route (drawn with probability pK once discovered): level = prof x mean θ, one automated element (.3), no
  item_ext (EXT_ALL_ROUTES 0); R407_NEW is 0 on the release base, so the chunked level may fall below blend.
- response logit = A(level) - δ - GAMMA_R overload + ..., A(x) = 1.6 ln(x/.6), GAMMA_R .5. So the route difference at
  equal δ and state is **D = 1.6 ln(prof x mean θ / blend) + .5 (over_w - over_c)** logits.
- after discovery pK starts at .10 and grows as pK + .12 pK (1 - pK): on every composite attempt (CHUNK_1104 0: .5 after
  exactly 19 attempts) or only on attempts that used the route (CHUNK_1104 1: median 90, 10th-90th 67-120); prof starts
  at .60 and grows by .05 (1 - prof) per use.

### Gap 1 answered: the signature against the null now carries the form's size (replaces §3.3's "Size")

**Observable.** Per learner and composite edge, the composite residual r(t) = logit P(composite correct at attempt t)
minus the logit a parts model gives (the same logistic at level blend with the worked route's overload), read as its
mean over the edge's attempts 61-90 minus its mean over attempts 1-30 counted from the first composite attempt.

**The form's prediction (derived).** The residual is pK(t) x D(t). Two reference cases at equal parts θ (so the blend
term in D is 1.6 ln prof):
- parts not automated, worked overload over_w = 1 element (over_c = 0): D = 1.6 ln(.60) + .5 = **-.317** at discovery,
  rising to **+.5** at prof 1. For an edge discovered at its first composite attempt: early residual pK x D = .10 x
  -.317 = -.03. Under CHUNK_1104 0, pK passes .5 at attempt 19 and .99 near attempt 57, with about 40 uses by attempt
  60, so prof = 1 - .4 x .95^40 = .95 and D = 1.6 ln .95 + .5 = +.42: late-minus-early about **+.45 logits**. Under
  CHUNK_1104 1, pK is about .3 to .5 over attempts 61-90 (median .5 at 90) with about 20 uses, prof = 1 - .4 x .95^20 =
  .86 and D = 1.6 ln .86 + .5 = +.25: late-minus-early about **+.13**.
- parts automated (over_w = 0): D = 1.6 ln prof, **-.817** at discovery rising to 0: the chunk costs while prof is low and
  then vanishes: early -.08 (.10 x -.817); late -.08 under CHUNK_1104 0 (pK near 1 x 1.6 ln .95) and about -.10 under
  1 (.4 x 1.6 ln .86), so late-minus-early is near **0 (about -.02 to 0)**.
So the form's size depends on the worked route's overload; the registered value is the same statistic computed on the
world's own learner-edges (their over_w distribution and discovery times) through the same estimator, as the
item-memory and spacing specifications do, and that in-world value is the plant for the changepoint floor.
**The null (no-chunks)** predicts r(t) has no trend beyond the parts model: late-minus-early = **0** for every learner
and edge (composites are always on the worked route, and the parts model is the worked route).
**Sink rule (pre-stated).** Among edges whose parts are not automated in attempts 1-30, the decision point is half the
form's in-world late-minus-early value (+.22 at the reference case under CHUNK_1104 0, +.07 under 1). The form is sunk
**in favour of the null** if the late-minus-early residual's 95% interval contains 0 and its upper bound is below the
decision point; the null is sunk if the lower bound is above it. The automated subgroup's near-zero prediction is the
same as the null's and is not used to sink either.

### Gap 2 answered: §3.1 is stated for the subgroup the form covers, on the logit (replaces §3.1's "Direction and size")

**Subgroup.** Learners whose every part of the composite is **automated** (θ/L > .75). In data the stand-in is the
part's own record: each part answered alone correct on at least 9 of its last 10 attempts, within the fastest half of
that part's response times where times are logged. Learners who answer the parts correctly but not at that level are
excluded, because the form gives them an overload deficit.
**Statistic.** The integration term I = mean composite logit minus the logistic at level blend with the same item
difficulty, fitted on the composite items (not "composite minus the product of the parts", whose sign the item
difficulty sets, as the check notes); and the all-fail share: the share of the subgroup failing every composed item.
**The form's prediction (derived).** In the subgroup over_w = over_c = 0 (three automated parts pose .9 elements, plus
item_ext of at most 2, below capacity 3 at b = 0), so on the worked route I = 0 and on the chunked route I = 1.6 ln(prof
x mean/blend) >= 1.6 ln .60 = -.817. Averaged over routes, I >= -.817 pK and is never below **-.817 logits**; its
subgroup mean is between -.817 and 0 and near 0 where few chunks are fresh. The all-fail share equals what independent
Bernoulli draws at each learner's own composite rate give (the form has no learner-level integration state).
**Relational-state** predicts a deficit concentrated in a subgroup that holds every part: a bimodal composite rate with
an all-fail share above independence (Heffernan & Koedinger 1998: 17 of 43 ninth graders who met the prerequisites
failed every composed problem).
**Sink rule.** The form is sunk **in favour of relational-state** if, in the automated subgroup, I's 95% interval lies
below -.817 (a deficit larger than any the form can produce), or the all-fail share exceeds the independence prediction
by at least .15 with its interval excluding that prediction. Relational-state is sunk if I's interval lies above -.30
and the all-fail share's interval contains the independence prediction, with a detection floor passed (a planted
subgroup of 20% failing every composite is recovered). CHUNK_1104 does not change this signature (it sets how many
chunks are fresh, not the bound).

### Gap 3 answered: the two source claims, restated as their abstracts support

- **Rickard, Lau & Pashler 2008 (ABS).** Recorded now as a condition x phase reversal: the condition that used retrieval
  more at the end of training used it less at a test days later (set sizes, that is shorter against longer lags), not a
  within-learner fallback and not spaced against massed training. §3.4's signature becomes that reversal: the coded pK
  never decays and grows per use whatever the lag, so the form predicts the condition with the larger end-of-training
  route share keeps the larger share at the delay (no reversal); a reversal sinks the coded form. It is a form check (no
  named rival predicts it), and CHUNK_1104 does not change it (neither form decays pK).
- **Sakai et al. 2003 (ABS).** Recorded now as: recombined segments preserving a learner's clusters were "more accurate
  and quicker" than ones cutting them. §3.2's direction becomes a graded one: the form predicts no difference between
  cluster-preserving and cluster-cutting recombinations beyond what the parts' levels give (its chunks are HYPER's,
  identical for every learner); a preserving-minus-cutting advantage in accuracy at matched parts sinks the form in
  favour of a relational state with learner-specific structure. No size is read, so this stays a direction signature.

### Gap 4 answered

The CHUNK_1104 disagreement is tested separately before any registration of §3.3 or §3.4 (diag/chunk1104_test.py,
pre-registered); §3.3 gives the predicted size under both forms, and §3.1 and §3.4 do not depend on it.

### Conditions (unchanged from §4, with one addition)

measurement_assumptions adds: automation is not observed and is read from each part's own accuracy (and time where
logged); the composite residual is on the logit against the worked-route parts model.

## Cross-family check 2026-11-24, round 1

openai/gpt-6-sol through `c1_crosscheck.py`, temperature 0, seed 0 ($0.030). VERDICT: REVISE. Gaps 3 and 4 answered. Not
answered: (1) the logit residual pK x D does not follow from route mixing (probabilities mix before any logit), and the
window means were read from single values, so the null's sink point was not derived; (2) the integration term can be
positive (mean θ / blend can exceed 1), and a changing route probability does not make a learner's composite answers
independent at one rate. New problem: the reversal signature needs group composition and measurement held.

## Revision 2 (answers round 1)

**R1. The null signature, on probabilities, with the window means computed.** Observable: per learner and composite
edge, r(t) = P(composite correct at attempt t) - P_parts(t), P_parts the worked-route parts model (level blend, the
worked route's overload). Under the form E[r(t)] = pK(t) (p_c(t) - p_w), the route mixture taken on probabilities, with
p_c = logistic(η_w + D(t)), D = 1.6 ln(prof x mean θ/blend) + .5 (over_w - over_c). The statistic is mean r over the
edge's attempts 61-90 minus mean r over attempts 1-30, counted from discovery's attempt. Computed for the coded update
alone (20,000 runs of pK and prof from PK0 .10 and PROF0 .60, the route drawn with pK each attempt; equal parts, worked
logit η_w = 0 so p_w = .5; /tmp script, no model run), the form predicts:

| | early (1-30) | late (61-90) | late - early |
|---|---:|---:|---:|
| CHUNK_1104 0, parts not automated, over_w 1 | -.0084 | +.1119 | **+.120** |
| CHUNK_1104 1, parts not automated, over_w 1 | -.0067 | +.0178 | **+.025** |
| CHUNK_1104 0, parts automated, over_w 0 | -.0567 | -.0109 | +.046 |
| CHUNK_1104 1, parts automated, over_w 0 | -.0208 | -.0287 | -.008 |

The null predicts **late - early = 0** (composites always on the worked route). Sink rule, on the not-automated
subgroup: the decision point is half the form's value, **+.060 under CHUNK_1104 0, +.012 under 1** (at the reference
case; the registered point is the same statistic on the world's own learner-edges through the same estimator). The form
is sunk **in favour of the null** if late - early's 95% interval contains 0 and its upper bound is below the decision
point; the null is sunk if the lower bound is above it. Under CHUNK_1104 1 the form's signal is small (+.025 in
probability), which is recorded as a weakness of the corrected form's testability, not hidden: a floor at that planted
size has to pass before the signature is read.

**R2. The integration bound, two-sided, and the all-fail comparison by attempt.** In the automated subgroup (every part
θ/L > .75, so no overload on either route) the per-attempt logit shift from the worked route is 0 on the worked route and
1.6 ln(prof x mean θ/blend) on the chunked route. prof >= .60 gives a lower bound **-.817**; mean θ/blend <= 1.10 when
every part lies in (.75, 1] of a common limit (parts .75, 1, 1: mean .917, blend .833) gives an upper bound **+.152**
(0 for equal parts). So the form puts I in **[-.817, +.152]**, mixing included (a probability mixture of two logistic
values lies between them on the logit). The all-fail share is compared with a Poisson-binomial prediction: for each
learner, the product over their composite attempts of (1 - p_t), with p_t each attempt's parts-model probability shifted
by -.817 logits, the form's most pessimistic case. Changing route probabilities are covered because each attempt keeps
its own p_t, and the form has no learner-level integration state beyond those per-attempt draws. Sink rule: the form is
sunk **in favour of relational-state** if I's 95% interval lies below -.817, or the observed all-fail share exceeds the
-.817-shifted Poisson-binomial prediction by at least .15 with its interval excluding it. Relational-state is sunk if
I's interval lies inside [-.30, +.152] and the all-fail share's interval contains the unshifted Poisson-binomial
prediction, with a floor passed (a planted subgroup of 20% failing every composite recovered).

**R3. The reversal, with composition and measurement held.** The signature is read only in a design that randomises
learners to the training conditions and scores route use by one criterion (the same RT cut, or the same strategy
report) at the end of training and at the delayed test. Under the coded form a learner's route share at any test is
their pK, which never decays and does not depend on the lag, so in expectation the randomised groups' delayed difference
in route share equals their end-of-training difference (same sign, same size). The coded form is sunk if the delayed
difference has the opposite sign to the end-of-training difference with both 95% intervals excluding 0. A same-sign
shrinkage is not a sink (measurement error at the delay can shrink it).

## Cross-family check 2026-11-24, round 2: REVISE; stopped after two failed revisions

$0.038 (two rounds $0.068). Gaps 3 and 4 answered. Still open, and the reason chunking stays at C0:
1. **The null signature's size is not established for the subgroup as defined.** "Parts not automated" does not fix the
   worked route's overload at 1 element; the decision point has to be stated as a function of the learner-edge's
   over_w (or the subgroup defined by over_w), not at one reference case.
2. **The integration bound and the all-fail comparison.** +.152 assumes a common limit across the three parts, which the
   form does not give (limits differ by component); and the Poisson-binomial treats attempts as independent although route
   use raises later proficiency (prof), so attempts are dependent within a learner.
New problem: R3's equality of the delayed and end-of-training route-share differences holds only with no composite
practice between the two measurements; that condition has to be stated.
Per the brief (two failed revisions), no third revision was made: these are recorded as the C1 gap.

## Revision 3 (answers round 2; for the current form, CHUNK_1104 0)

Written 2026-11-24 by claude/unspecified, from world.py's code (`elements()`, the discovery and takeover block in the
attempt loop, `readiness()`, constants AUTOMATED .75, E_INNER 3, PK0 .10, PROF0 .60, PROF_RATE .05, TAKEOVER .12,
GAMMA_R .5) and the round-2 check. No model output for this mechanism was opened while writing it; the numbers below
come from the coded update rules alone (20,000 simulated pK/prof paths, scratch script, no model run). The CHUNK_1104 re-test (diag/chunk1104_retest.py, 38 seeds) did not adopt the corrected takeover, so the form specified
is the release base's, CHUNK_1104 0 (pK grows on every composite attempt after discovery); the CHUNK_1104 1 values are
kept beside it for the record, and the sink rules use the CHUNK_1104 0 values.

**S3 (replaces R1's subgroup and decision point). The null signature's size as a function of the worked route's
overload.** Statistic as in R1: per learner and composite edge, r(t) = P(composite correct at attempt t) - P_parts(t),
read as mean r over attempts 61-90 minus mean r over attempts 1-30 from discovery. Under the form, with the route mixed
on probabilities,

  f(over_w, eta_w, m) = E[ mean_{61-90} pK(t) (s(eta_w + 1.6 ln(prof(t) m) + .5 (over_w - over_c)) - s(eta_w))
                          - mean_{1-30} (same) ],

where s is the logistic, eta_w the worked-route logit, m = mean theta / blend, over_c the chunked route's overload
(.3 - capacity, floored at 0, so 0 whenever capacity >= .3), and the expectation is over the route draws, which fix the
joint path of pK(t) and prof(t) and depend only on the attempt count and the form (CHUNK_1104 0: pK grows every
attempt; 1: only on attempts that used the route). Where over_w, eta_w or m change over a learner-edge's attempts, each
attempt's own values enter f in place of the constants. At m = 1 and over_c = 0, computed from the update rules:

| over_w (elements) | 0 | .25 | .5 | 1 | 1.5 | 2 | 3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| CHUNK_1104 0, eta_w -1 / 0 / +1 | +.031/+.046/+.043 | +.048/+.065/+.055 | +.066/+.084/+.067 | +.104/+.120/+.087 | +.144/+.153/+.103 | +.184/+.181/+.116 | +.258/+.225/+.134 |
| CHUNK_1104 1, eta_w -1 / 0 / +1 | -.007/-.008/-.005 | -.001/.000/+.001 | +.006/+.008/+.008 | +.020/+.024/+.019 | +.035/+.040/+.028 | +.051/+.054/+.036 | +.083/+.078/+.048 |

f rises with over_w at every eta_w in the table (the chunked route removes .5 over_w logits of overload cost). **The
decision point is half the form's value for the learner-edges read**: d*(S) = (1/2) mean over (i, e) in S of f(over_w,ie,
eta_w,ie, m_ie), the registered value being d* computed on the world's own learner-edges selected by the same
observable criterion as in data (parts not at the automation level of S2 below), with each learner-edge's own over_w,
eta_w and m per attempt. The subgroup is now defined by overload, not by "not automated": **S = learner-edges whose mean
over_w over attempts 1-30 is at least 1 element**, so that, for over_w held at 1 element or more over the 90 attempts, d*(S) >= (1/2) min over eta_w in [-1, 1] of
f(1, eta_w, 1) = **.044 under CHUNK_1104 0 and .010 under 1**. Where a learner-edge's over_w falls over its attempts
(its parts improve), the bound does not apply and the operative value is d* computed with each attempt's own over_w,
which is a world state and so is computed, not assumed.
Sink rule as before, on S: the form is sunk **in favour of the null** if late - early's 95% interval contains 0 and its
upper bound is below d*(S); the null is sunk if the lower bound is above d*(S). Learner-edges below 1 element of overload
are not used to sink either: under CHUNK_1104 1 their f is within .01 of the null's 0. Before the signature is read, a
floor must recover a planted late - early of d*(S) in synthetic data of the same shape (the in-world form's own value
at half size). For the specified form, CHUNK_1104 0, the subgroup's bound is .044 (in probability); the corrected
form's .010 would be harder to detect and is recorded, not used.

**S2 (replaces R2's bound and all-fail comparison). Bounds that need neither a common limit nor independent
attempts.** Automated subgroup as in Gap 2: every part c of the edge has theta_c / L_c > .75 at the attempt (L_c the
learner's own limit for that component; limits differ by component and by learner).
- *Lower bound, per attempt.* blend = .5 min theta + .5 mean theta <= mean theta, so the chunked level prof x mean theta
  >= prof x blend >= .60 blend, and over_c <= over_w (the chunked route poses one automated element and no item_ext). So
  the chunked logit is at least the worked logit - 1.6 ln(1/.60) = worked - .817, whatever the limits, and the attempt's
  success probability, a mixture of the two routes, is at least q_t = s(eta_w,t - .817). This bound holds conditionally
  on everything before attempt t (pK, prof and theta at t), under both forms.
- *Upper bound, per learner-edge, as a function of its limits.* mean theta / blend = 2 / (1 + rho), rho = min theta /
  mean theta. With every part in (.75 L_c, L_c], rho > .75 min_c L_c / mean_c L_c = .75 lambda, so the chunked logit is
  at most worked + 1.6 ln(2 / (1 + .75 lambda)) + .5 (over_w - over_c) (prof <= 1). I_max(i, e) = 1.6 ln(2 / (1 + .75
  lambda_ie)) + .5 over_w,ie: .214 at equal limits (lambda 1) and no overload, larger where limits differ or the worked
  route is overloaded. The registered upper bound is I_max computed on the world's own learner-edges in the subgroup.
- *All-fail share without independence.* By the chain rule, P(every composite attempt fails) = E[prod_t (1 - p_t)],
  p_t the success probability given the history; since p_t >= q_t at every t whatever the dependence among attempts
  (proficiency built by earlier route use included), P(all fail) <= E[prod_t (1 - q_t)] = B, the bound computed per
  learner from the parts model at each attempt and averaged. So the form permits an all-fail share no larger than B in
  expectation; no independence is assumed.
- *Sink rules.* The form is sunk **in favour of relational-state** (which predicts a deficit concentrated in learners
  holding every part) if, in the automated subgroup, I's 95% interval lies below -.817, or the observed all-fail share
  exceeds B by at least .15 with its interval excluding B. Relational-state is sunk if I's 95% interval lies above -.30
  and the all-fail share's upper 95% bound is at or below B (no deficit beyond what the form permits), with a floor
  passed (a planted subgroup of 20% failing every composite is recovered as an excess over B). The upper bound I_max
  does not enter either sink; it states the form's range: an I above I_max is outside what the form produces and is
  recorded as a form failure, not as evidence for either rival.

**S1 (completes R3). The reversal needs no composite practice between its readings.** Under the coded form pK changes
only on a composite attempt on the edge (every attempt after discovery under CHUNK_1104 0, used attempts under 1), and
neither pK nor prof decays; discovery also happens only on a composite attempt. So the equality in R3 is stated with its
condition: **between the end-of-training reading and the delayed reading, neither group makes any composite attempt on
the edge** (parts practice is allowed, and the design holds it the same in both groups). The end-of-training reading is
the route share over the last m training attempts and the delayed reading is taken on the first composite attempt of
the delayed test, before that attempt's own update. Each attempt raises pK by at most TAKEOVER x pK (1 - pK) <= .03, so
within those m attempts a learner's pK differs from its final training value by at most .03 m, and the form predicts the
delayed between-group difference equals the end-of-training difference to within .03 m (same sign). The coded form is
sunk if the delayed difference has the opposite sign with both 95% intervals excluding 0 and the two differ by more than
.03 m. Where route use is scored by RT, parts practice in the delay can speed the worked route; the RT criterion is then
re-checked at the delay against the learner's parts-only RTs, or the reading uses strategy reports.

**Conditions.** Unchanged from §4 and Revision 1, with: measurement_assumptions adds that over_w is a world state (it is
computed, not observed, in data; data select S by part accuracy and the in-world d* is computed for the same selection),
and temporal_scope adds that the reversal reading requires no composite practice on the edge between its two readings.

## Cross-family check 2026-11-24, round 3: REVISE; stopped (one more revision was the brief)

openai/gpt-6-sol through `c1_crosscheck.py`, temperature 0, seed 0 ($0.045; three rounds $0.113). Answered: the source
claims, the order of work (the release-base form is specified; CHUNK_1104 1 was not adopted), and the reversal's
no-composite-practice condition. Still open, and the reason chunking stays at C0:
1. **The null signature's bound does not follow for the subgroup as defined.** The .044 bound assumes over_w stays at
   1 element or more over all 90 attempts, m = 1 and eta_w in [-1, 1]; selecting on mean over_w over attempts 1-30
   guarantees none of these. The subgroup (or the bound) has to be stated so that the bound follows from it.
2. **The all-fail bound under history dependence.** The checker does not accept P(all fail) = E[prod_t (1 - p_t)]
   with p_t conditional on a history that proficiency and the parts' state change; the bound needs a stated argument
   (a sequential conditioning on the filtration) or another statistic.
New problems: the relational-state sink (all-fail upper bound at or below B) does not separate the rivals, because B
is a pessimistic bound that can contain the excess relational-state predicts; and S1's "same sign" conflicts with its
.03 m allowance, which can reverse a small group difference.
