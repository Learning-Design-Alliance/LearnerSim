# C1 draft: known-state (A known state with a small slip)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record.

**Verdict: C1-READY DRAFT.** Signatures are written against both of the record's rivals and against the null. None
can run on a target that exists today. Each names a target that can be registered on data we hold or on a public
package, and each needs a positivity check first. The blocker "no discriminating target (PARSIMONY: slip range only)"
holds for the **existing** targets. `SL1_err` (band [sealed]–[sealed], Corbett & Anderson 1995) sizes the slip, but it does
not test the form. This draft supplies the discriminating targets to register (S1–S3).

## 0. Blindness record

- **No model output for this mechanism was opened while the signatures were written.** I did not open `out/PARSIMONY.md`,
  `out/discrimination.json`, `out/audit/*` other than this folder's earlier drafts (for format only), the STATUS
  pattern table, `traces/estimator_recovery.md`, or any run log. I did not run the simulator.
- Read: PLAYBOOK.md 200–230 and 314–360; the `known-state` record; K49 §3, the summary table and the "discriminating
  two" list; K44 §2.2, SD8–SD9 and the implications list (via grep); `world.py` code only (`known()`, `respond()`,
  `frag_share()`, constants SLIP, KN_K, AUTOMATED, USE_KNOWN); `targets.yaml` `SL1_err` (band and source lines only);
  DATASETS.md "On hand" and "Gaps"; `data/data-sources.json` licence and notes fields.
- **Model output I saw by accident and did not use:** the record's own `performance` and `influence` blocks (the
  0-of-2 passing count, the "4 targets depending" count from the ablation file) and the record's rival text. None of
  them sets a threshold below.

## 1. The in-world form (as coded)

- P(correct) = κ(1 − SLIP) + (1 − κ)q, with κ = USE_KNOWN · σ(KN_K(frac − AUTOMATED)), SLIP = .05, KN_K = 12, and
  AUTOMATED = .75 (through `auto_at(ROLE_AUTO_KNOW)`). Here q is the logistic or route response and frac is the
  level as a share of the limit.
- Properties that follow from the code, and that the signatures test:
  1. **One slip constant**, the same for every component, item, learner and context.
  2. **Slips are independent draws.** A slip on one item does not change the chance of a slip on the next, and
     residual level does not enter once κ ≈ 1. At frac = 1, κ = σ(3) ≈ .95, so a small logistic share remains. That
     share is the only route by which level still matters for a master.
  3. **An error floor.** Once frac is past the threshold, the error rate is about SLIP plus a vanishing logistic share,
     whatever further practice is added. The logistic route alone keeps falling toward its own limit.
  4. With FRAG on (default 0), κ also makes the learner's trap attempts coherent (`frag_share = FRAG_H(1 − κ)`). This
     is a second job, and no signature here tests it.

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null `no_known` / **logistic-only** | no known state: masters' errors are what the logistic gives at their level | the record. The two are the same object, because the ablation is the rival |
| **bkt-slip** | a slip per skill (or per item), as BKT and DINA fit it | Corbett & Anderson 1995 (SL1 source); de la Torre 2009 via K44 SD9 |
| (sources, not the record) contextual slip | slip varies within a skill with context and recent behaviour | Baker, Corbett & Aleven 2008 (K49 "not opened"; **not read**) |

## 3. Falsification signatures

### S1. Against logistic-only: masters' error counts are binomial, not overdispersed across persons

**Observable.** Take the learners a cognitive-diagnosis model puts in the all-skills class for a set of items, or
those past a mastery rule in a log. Count each learner's errors over n ≥ 10 such items, then compute the
person-level dispersion ratio D = observed variance ÷ the variance expected under item-specific binomial rates. Fit
item fixed effects so that item heterogeneity, the bkt-slip rival, is not counted as person heterogeneity. Also
compute the within-class item–rest correlation.
**Target and data (registrable).** (a) Tatsuoka's fraction-subtraction data as CDM ships it (536 students × 20
items, with a Q-matrix). The programme holds CDM 8.3-14 for `ecpe`, but **no one has checked whether the fraction
set was extracted**. de la Torre 2009 used the 2,144-student version, which is not held. (b) ASSISTments 2009-10
skill builders, the items after a learner's three-in-a-row. **Positivity:** a skill builder ends at three in a row
by design, so the post-mastery segment may be almost empty. Count it before registering.
**Direction and size.** The in-world form gives D ≈ 1 and an item–rest correlation ≈ 0 within the class. Logistic-only
gives D > 1 and a positive correlation, because masters still differ in θ. **This sinks the in-world form if D ≥ 1.5**
(and the item–rest r ≥ .15) with a passed detection floor, meaning a planted known state with SLIP in .03–.12 is
recovered as D < 1.2 on synthetic data of the same shape. **It sinks logistic-only if D ≤ 1.1** with the floor
passed both ways. Q-matrix misfit inflates D, so the floor must plant a misspecified Q-matrix too.

### S2. Against logistic-only: the post-mastery error floor

**Observable.** Error rate on a component by practice opportunity after it is first mastered. Compare an AFM-type
curve, whose log-odds keep falling, with one that has an upper asymptote 1 − s.
**Target and data (registrable).** ASSISTments 2009-10 and 2012-13 (both on hand); Junyi 2020 (self-paced, so
practice after proficiency may exist; **unverified**). **Positivity** has the same problem as S1: tutors stop at
mastery. The KDD Cup 2010 files are **sealed** for the re-flight (PROCESS 39) and must not be used.
**Direction and size.** The in-world form predicts a flat segment: over at least 20 post-mastery opportunities, the
relative change in error rate is under 15% per doubling of opportunities, at a level inside .03–.12.
Logistic-only predicts a continued fall of at least 30% per doubling. Either outcome sinks the other. A fitted
asymptote under .01 sinks the in-world form at its sourced size. The SLIP value is a C3 matter, though, so a floor
outside .03–.12 that is still flat counts against the constant, not the form.

### S3. Against bkt-slip: one slip for all skills

**Observable.** Per-skill slip estimates from BKT, with identifiability handled (bounded fits, or Beck & Chang
priors), and a test of whether their spread exceeds sampling error (a likelihood-ratio test of a common s against
per-skill s, or the bootstrap SD of the estimates).
**Target and data (registrable).** ASSISTments 2009-10 skill builders. Literature already shows the spread on one
test: DINA slip .04–.28 across 15 fraction items, median .13 (de la Torre 2009, FULL via K44). That is an upper
bound, because DINA slips absorb Q-matrix misfit. So it is suggestive and not decisive.
**Direction and size.** The in-world form predicts one common s, with heterogeneity no larger than the bootstrap
spread. bkt-slip predicts skill-specific slips. **This sinks the in-world form if** the common-s model is rejected
(p < .01) **and** the shrunken between-skill SD of s is at least .04, which is about a third of the sourced range.
It **sinks bkt-slip if** the between-skill SD is under .015 with a passed floor (a planted per-skill spread of .04
is recovered). Even a rejected in-world form here would mean "make SLIP per component". That is a constant change
and leaves the known-state structure in place, so S3 bears on the form's parameterisation, not on the state.

### A sized literature check the form passes (not a signature)

Braithwaite et al. 2019, via K44 2.2 and SD8: 16% of Correct Strategies children have at least one inconsistent
pair out of 8. If the pairs are independent, that gives .022 per pair and a per-item strategy slip of ≈ .011
(.003–.021). Independence there is **assumed**, not tested, so this checks the slip **size** (it argues for a SLIP
below .05). It does not check the independence the form asserts. K44 names the gap: "no source gives the
correlation of slips across near-identical items for masters". If that correlation were measured, it would be a
fourth signature: the in-world form predicts that the conditional twin-error rate equals the marginal rate.

## 4. Conditions (to write into the record)

- **Assessment support:** tutor step logs (BKT; Corbett & Anderson 1995) and fixed diagnostic tests (DINA; de la
  Torre 2009). Correct-strategy pair discordance in free-response fraction problems (Braithwaite 2019).
- **Performance regime:** practice and low-stakes tests. Slips are measured unaided.
- **Measurement assumptions:** a latent known state, inferred from a mastery rule or a diagnosis class. The estimate
  of the slip depends on the Q-matrix, because misfit is read as slip.
- **Temporal scope:** within a practice sequence or a single sitting. No source covers slips after a delay. Past a
  delay, forgetting takes the learner out of the known state, so the claim stops there.
- **Population and context:** US middle-school fractions (Tatsuoka, de la Torre); US high-school Cognitive Tutor
  algebra and programming (Corbett & Anderson, partly university). The world runs school maths at ages ≈ 8.5–10.5,
  so its age is extrapolated.
- **Claim support:** both a state (known) and its performance (slip). Only performance is observed.

## 5. Notes for the record

- `rivals`: `logistic-only` is the null (`no_known`). Say so, or add a rival that has its own form (contextual slip).
- `next_step`: replace "a masters' error-type statistic on a held corpus" with "register S1 on the CDM fraction set
  after checking that it is present; positivity counts for S1 and S2 on ASSISTments". Horizon: weeks. People needed:
  none.
- `sources.read_level`: K49 cites de la Torre 2009 FULL via K44 and Braithwaite 2019 FULL via K44. The record says
  `unspecified`.
- The record's `current_form` line numbers are stale. `known()` is at world.py 1247 and `respond()` at 1252.

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md
314–360; the `known-state` record in mechanisms.yaml; K49 §3 and row KN1; K44 §2.2, SD8, SD9 and the de la Torre and
Braithwaite entries; `targets.yaml` `SL1_err` (the source-basis lines); `world.py` `known()`, `respond()`,
`logistic_resp()`, `auto_at()` and the constants. No model output was opened and the simulator was not run.

**Verdict: REVISE.** The null is stated, the conditions are written, and the record's blocker is answered: a
signature exists, though no target exists yet. That is a C4 matter, not a C1 one. S3 against bkt-slip is observable,
directional and separating. Four gaps remain:

1. **S1 and S2 do not state what the in-world form predicts on the items they would use.** As coded, masters also
   err through fragments, discrimination confusions and guesses (K49 §3: "Fragments, discrimination and guessing still
   act on known components"). Those errors are person-specific (which misconception a learner holds, and their
   discrimination state). So on unrestricted items the in-world form itself predicts D > 1, and S1 would read it as
   logistic-only. Restrict S1 and S2 to non-trap items that announce their component, with no guess or rapid flag,
   as K49 notes ("non-trap items separate them"). Otherwise, derive D for the in-world form under the full set of
   routes. The same holds near the threshold. κ = σ(12(frac − .75)) is below .95 for anyone the class or mastery rule
   admits below frac = 1, so the selected group is not pure slips. The detection floor covers this only if it plants
   the whole coded form, so say that it does.
2. **S1 does not separate logistic-only from a known state with a per-person slip.** The SL1 source the draft cites
   reports exactly that: Corbett & Anderson 1995, as recorded in `targets.yaml` `SL1_err`, find that "slip varies
   persistently across students and rules (r = −.72 of ln slip with test accuracy)". A per-person slip gives D > 1 as
   well, so D ≥ 1.5 cannot sink the in-world *state*. It sinks only the single-SLIP parameterisation, as S3 does. To
   be the form-level signature against logistic-only, S1 needs the part of the prediction only logistic-only makes:
   masters' error rate falls with level *within* the class (errors regressed on an independent level estimate). The
   in-world form predicts no slope past the threshold. State that clause and its threshold, and add the per-person
   slip as a named rival, or say why it is not one.
3. **S2's logistic-only prediction is asserted, not derived.** In the world, logistic-only also flattens as θ nears
   its limit (K49 3.2: "keeps falling as θ approaches its limit"). So "a continued fall of at least 30% per doubling"
   depends on where post-mastery learners sit on the logistic. Either derive the 30% from an AFM-type fit on the same
   data (a slope prior), or make the separating quantity the dependence of the floor on level (flat across learners
   under the in-world form, falling with level under logistic-only), not the curve's shape alone.
4. **One unsupported source claim.** §4 gives Corbett & Anderson's population as "US high-school Cognitive Tutor
   algebra and programming (… partly university)". The record of the source in `targets.yaml` says "N=20-25 college
   students per experiment, one tutor (Lisp)". Correct it to university, Lisp, programming only.

Checked and supported: de la Torre 2009 (.04–.28, median .13, 15 items, 2,144 students, an upper bound because the
slips absorb Q-matrix misfit; K44 line 84 and SD9); Braithwaite 2019 (16% of 8 pairs, ≈ .022 per pair and ≈ .011,
.003–.021 per item, assuming independence; K44 2.2 and SD8); the K44 gap quote on correlated slips; the coded form
and constants (world.py 599, 1247–1253, auto_at at 415, AUTOMATED .75). The stale line numbers the draft reports are
right: `known()` is at 1247 and `respond()` at 1252. The CDM fraction set (536 × 20) and the ASSISTments field
semantics are stated as unchecked, and they remain so.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml`, `world.py` (`known`, `respond`, `logistic_resp`, `frag_share`, SLIP and KN_K at l.734) and the
`SL1_err` source lines in `targets.yaml`. No model output was opened and the simulator was not run. Values marked
(derived) are worked by hand from P(correct) = κ(1 − SLIP) + (1 − κ)q, κ = σ(12(frac − .75)), SLIP .05.

**1. The item set, and what the form predicts on it (check gap 1).** Every signature below is restricted to
**non-trap items that announce their component, attempts with no guess or rapid flag, and no lure-driven format**, so
fragments, discrimination confusions and guesses do not act (K49 §3). On that set the form's error for a learner at
level frac is e = κ·SLIP + (1 − κ)(1 − q). The selected group is not pure: κ is .858 at frac .9, .917 at .95 and .953 at
1 (derived). So the form's predictions are stated for learners past the mastery rule with the impurity in them, and
**the detection floor plants the whole coded form** (κ's curve, the logistic share, SLIP, and the selection rule),
not a pure slip.

**2. A per-person slip is a named rival; S1 is its signature, and a new S1b is logistic-only's (check gap 2).**
- **New rival, per-person slip** (Corbett & Anderson 1995 as recorded in `SL1_err`: "slip varies persistently across
  students and rules", r −.72 of ln slip with test accuracy): a known state whose slip differs by learner.
- **S1 (dispersion), now against per-person slip.** On the restricted set, masters' error counts over n items: the
  form's person heterogeneity comes only from κ and q varying with level, and is small. For masters with frac between
  .9 and 1 and logistic success .8-.95 the person-level dispersion ratio is **D ≈ 1.01** at n 20 (derived; mean error
  .057). Per-person slip predicts D > 1 from the slip spread, with **no** dependence on item difficulty (a slip does not
  care which item). **Sinks the form in favour of per-person slip:** D ≥ 1.5 with an item-rest r ≥ .15 **and** S1b's
  difficulty slope inside the form's range (below). **Sinks per-person slip:** D ≤ 1.1, floor passed both ways.
- **S1b (difficulty slope), against logistic-only.** Observable: for the masters, the slope of the logit of item
  error on the item's difficulty (logit scale, estimated on the non-masters, so independent of the masters' errors).
  Logistic-only (one ability, logistic response) gives a slope of **1** for everyone, masters included (a Rasch-type
  model; with item discriminations, the slope is the item's a, estimated alongside). The form gives an attenuated
  slope: d logit e / dδ = (1 − κ) q(1 − q) / (e(1 − e)), which is **.38 at most** for frac ≥ .9 and q ≥ .7, and .05-.17
  at frac 1 (derived table: frac .9 / .95 / 1 at q .7: .38 / .27 / .17; at q .9: .24 / .15 / .09). This is the
  check's "masters' error falls with level within the class" clause, stated on the item side so that it needs no
  independent level estimate. **Sinks the form in favour of logistic-only:** a masters' slope whose interval includes 1
  and lies wholly above .69 (the midpoint of the form's maximum .38 and 1); **sinks logistic-only:** an interval that
  includes the form's computed slope (through the floor, with the selection impurity) and lies wholly below .69.
  Per-person slip gives a slope near 0, so S1b also separates it from logistic-only.

**3. S2 (check gap 3).** The "continued fall of at least 30% per doubling" is withdrawn: it was asserted, and
logistic-only also flattens as θ nears its limit. S2 is kept only as a further design, not counted: its separating
content is the dependence of the floor on level, which S1b now tests directly through item difficulty.

**4. Corbett & Anderson's population (check gap 4).** Corrected in §4: university students, N 20-25 per experiment,
one tutor (Lisp programming); not US high-school algebra.

**5. Rivals, as the record should carry them:** null / logistic-only (`no_known`; the ablation is the rival): S1b.
bkt-slip (per skill or item): S3 as drafted. Per-person slip (new): S1. Contextual slip stays listed for the reviewer,
not signed (its source is unread).

**Verdict after revision: C1-READY.** Gap 1: the item set restricted and the floor plants the whole form; gap 2: S1
re-aimed at a named per-person slip and S1b against logistic-only, with the form's slope derived; gap 3: S2's
assertion withdrawn; gap 4: corrected.

**Revision round 2 (answering the first cross-family check, below).** The illustrative values of round 1 (D ≈ 1.01,
the slope table) assumed a level range the selection rule does not enforce, so they are withdrawn as predictions.
What is used now is (a) orderings derived from the equations for every learner, whatever the selection admits, and
(b) the sizes computed by the detection floor, which plants the whole coded form under the registered selection rule
and the world's level distribution at admission.
- **Logistic-only, specified.** One ability per learner and a logistic response with item difficulty and
  discrimination: logit P(error) = a_j(b_j − θ_i) (the world's `logistic_resp` on η, with item slopes where OBS_2PL is
  on). For every learner, masters included, the slope of logit error on b_j, in units of a_j, is **1**.
- **The form's slope is below 1 for every learner (derived).** With e = κ·SLIP + (1 − κ)(1 − q), the per-learner slope
  in the same units is (1 − κ) q(1 − q) / (e(1 − e)). Over the whole unit square (κ in (0, 1], 1 − q in (0, 1), SLIP .05)
  its maximum is **.9996**, approached only as κ → 0 (checked on a 400 × 400 grid); so any group containing learners
  with κ > 0 has a pooled slope below 1, and its size depends on the κ distribution the selection admits. That size,
  s_form, is computed by the floor.
- **S1b rules:** a masters' slope interval that includes 1 and lies wholly above the midpoint of s_form and 1 sinks the
  form in favour of logistic-only; one that includes s_form and lies wholly below the midpoint sinks logistic-only.
- **Why item difficulty, not an independent level estimate.** The check asked for masters' errors regressed on an
  independently estimated level. In the form that slope is **not** zero past the threshold: κ itself rises with level
  (.858 at frac .9, .953 at 1), so a master's error falls with level in the form too (from about .07 to about .05 at q
  .8, derived). The level slope therefore does not separate the form from logistic-only by its sign, and is not used;
  the item-difficulty slope is used because it is attenuated by (1 − κ) in the form and not in logistic-only.
- **Per-person slip, specified and ordered.** The rival is the form with SLIP replaced by a learner's own s_i (mean
  SLIP), keeping the (1 − κ)q route. Its item-difficulty slope is then the form's (the slip does not depend on the
  item), so S1b does not separate it, and S1 does: its learners' error rates vary by κ_i s_i as well as by κ and q, so
  their between-person variance exceeds the form's whenever s_i's covariance with the form's error is ≥ 0, which
  Corbett & Anderson's r −.72 (ln slip against test accuracy: lower-level learners slip more, as the form's error is
  higher at lower level) implies. So **D_per-person > D_form** (derived under that covariance sign). D_form is computed by
  the floor. **S1 rules:** a D interval wholly above D_form's floor interval, with S1b's slope including s_form, sinks
  the form in favour of per-person slip; a D interval including D_form with its upper end below D_form + .1 sinks
  per-person slip. Round 1's fixed 1.5 / 1.1 thresholds are withdrawn.

**Revision round 3 (answering the second cross-family check, below).**
- **S1b is a within-learner slope.** The pooled slope is replaced by the slope β in a conditional (learner fixed-effect)
  logit model of masters' item errors, logit P(error_ij) = α_i + β a_j b_j, with b_j and a_j estimated on the
  non-masters. Under logistic-only every learner's log-odds of error is exactly linear in a_j b_j with slope 1, so the
  conditional estimate is **β = 1 whatever the spread of ability among the masters** (the learner intercepts absorb
  it). Under the form a learner's log-odds is not linear in b_j and its local slope is the ratio r below, so β is a
  weighted average of the masters' local slopes.
- **The bound, proved rather than read off a grid.** With x = 1 − q, s = SLIP and e = κs + (1 − κ)x, algebra gives
  e(1 − e) − (1 − κ)x(1 − x) = **κ[(1 − κ)(x − s)² + s(1 − s)]**, which is > 0 for every κ > 0 and s in (0, 1). So the
  local slope r = (1 − κ)x(1 − x) / (e(1 − e)) is **strictly below 1** for every learner with κ > 0, and
  1 − r ≥ 4κs(1 − s) (since e(1 − e) ≤ 1/4), i.e. **r ≤ 1 − .19κ** at SLIP .05: at least .16 below 1 at frac .9 (κ .858)
  and .18 at frac 1. Round 2's ".9996" was a grid maximum and is replaced by this supremum (1, approached only as
  κ → 0). β_form, the weighted average for the registered selection, is computed by the floor; it is below 1 by at
  least .19 × (the masters' weighted mean κ). The S1b rules of round 2 stand with β in place of the pooled slope.
- **Per-person slip, specified so its ordering follows.** The rival is the form with SLIP replaced by s_i drawn
  independently of level (mean SLIP, variance σ_s² > 0), keeping the (1 − κ)q route. Its learners' error rates are
  p_i = κ_i s_i + (1 − κ_i)x_i, so var(p_i) = var(p_form,i) + E[κ_i²]σ_s² (the cross term is 0 by independence): its
  between-person variance exceeds the form's by E[κ²]σ_s² > 0, so **D_per-person > D_form** (derived). Its
  item-difficulty slope differs from the form's too (r depends on s_i through e), so S1b is not used against it, and
  round 2's statement that the two slopes are equal is withdrawn. A level-dependent slip (Corbett & Anderson's r −.72)
  is a second version whose ordering is not derived here; the floor computes it if that version is registered.
- **S1 rules (replacing round 2's):** a D interval wholly above D_form's floor interval, with S1b's β interval wholly
  below logistic-only's midpoint (so the dispersion is not logistic-only's), sinks the form in favour of per-person
  slip; a D interval that includes D_form and whose upper end is below D_form + .1 sinks per-person slip.

**Revision round 4 (answering the third cross-family check, below).** S1b's model now carries the discriminations on
the learner term as well: **logit P(error_ij) = a_j(β b_j − θ_i)**, with a_j and b_j fixed at their non-master estimates
and θ_i a free parameter per master (not an additive intercept). Under logistic-only, logit P(error_ij) = a_j(b_j − θ_i)
exactly, so this model is correctly specified with **β = 1**, whatever the masters' abilities and the items'
discriminations. (With equal discriminations it reduces to round 3's fixed-effect model.) Under the form the masters'
log-odds is not of this shape; round 3's proof gives every learner-item local slope (with respect to a_j b_j, in the
logistic's units) below 1 by at least .19κ, which is why β_form is expected below 1, but the claim that β is a
weighted average of those slopes is withdrawn: the value used is **β_form as the floor computes it** (the whole coded
form, the registered selection, the same model fitted). Rules as in round 2 with this β: an interval including 1 and
wholly above the midpoint of β_form and 1 sinks the form in favour of logistic-only; an interval including β_form and
wholly below the midpoint sinks logistic-only; and S1b is used only if the floor's β_form interval excludes 1.

**Revision round 5 (answering the fourth cross-family check, below).**
- **S1b as a stratified odds ratio, so the form's direction follows from the local bound.** Two item sets of the
  component with equal discrimination a (from the non-master fit) and difficulties b_E < b_H. For each master the
  odds ratio of error on a hard against an easy item is OR_i. Under logistic-only, log OR_i = a(b_H − b_E) =: L for
  **every** learner. Under the form, log OR_i = ∫ from b_E to b_H of a·r db, with the local slope r < 1 proved in round 3,
  so **log OR_i < L for every learner with κ_i > 0**, and log OR_i ≤ (1 − .19κ_i)L. The statistic is the
  **Mantel-Haenszel common odds ratio** across masters (learners as strata), whose estimand is a weighted average of the
  strata's odds ratios with non-negative weights. So logistic-only predicts exactly exp(L), and the form predicts a
  value **strictly below exp(L)** for any selection containing learners with κ > 0 (every learner past a mastery rule
  has κ > 0, since κ = σ(12(frac − .75)) > 0 for every frac): the exclusion of logistic-only's value is established from
  the form, not from the floor. The floor computes the form's size, OR_form, for the registered selection. **Rules:** a
  log MH interval including L and wholly above the midpoint of log OR_form and L sinks the form in favour of
  logistic-only; one including log OR_form and wholly below the midpoint sinks logistic-only. Round 4's β model is
  withdrawn.
- **Per-person slip, sized.** A slip spread too small to see is not a distinct rival, so the rival is specified with
  σ_s ≥ .02 (two-fifths of SLIP; Corbett & Anderson report the spread as "persistent" without an SD). With n items and
  masters' mean error p̄, the derived excess dispersion is then at least (n − 1)·E[κ²]·σ_s² / (p̄(1 − p̄)): at n 20,
  E[κ²] ≥ .7 (masters past frac .85 have κ ≥ .77) and p̄ near .06, at least **+.10** above D_form. **Rules:** a D interval
  wholly above D_form + .05 (half the minimum excess), with the S1b ratio below logistic-only's midpoint, sinks the form
  in favour of per-person slip; a D interval including D_form and wholly below D_form + .05 sinks it. The minimum
  excess is recomputed by the floor with the registered n, selection and p̄ before registration, and the .05 moves to
  half of it.

**Revision round 6 (answering the fifth cross-family check, below).** The per-person-slip minimum is recomputed:
masters past frac .85 have κ ≥ σ(12 × .10) = .769, so E[κ²] ≥ .591 (round 5's ".7" was wrong). With n 20, σ_s ≥ .02
and p̄ .06, the minimum excess dispersion is 19 × .591 × .0004 / (.06 × .94) = **.080** (derived). The rules use half of
it: **a D interval wholly above D_form + .040, with the S1b odds ratio below logistic-only's midpoint, sinks the form in
favour of per-person slip; a D interval including D_form and wholly below D_form + .040 sinks it.** The selection
condition (masters past frac .85) is a condition of the registered design, enforced in the world by the floor; in data
the minimum is recomputed with the registered n, p̄ and the selection's κ distribution from the floor, and the
threshold moves to half of that minimum.

**Revision round 7 (answering the sixth cross-family check, below).** The conjunction in S1 is changed to an outcome
per-person slip predicts for any slip distribution. Round 3's identity, e(1 − e) − (1 − κ)x(1 − x) =
κ[(1 − κ)(x − s)² + s(1 − s)], is ≥ κ(1 − κ)(x − s)² + 0 at s = 0 and > 0 for every s in [0, 1) once κ > 0 and x ≠ s or
s > 0, so **every learner's hard-against-easy log odds ratio is below L under per-person slip as well**, whatever s_i is
(a learner with s_i = x on the whole interval is a measure-zero case). Hence per-person slip, like the form, predicts a
Mantel-Haenszel odds ratio **strictly below exp(L)**, and only logistic-only predicts exp(L). S1's rule becomes: **a D
interval wholly above D_form + .040 together with an S1b interval wholly below exp(L) (excluding logistic-only's exact
value) sinks the form in favour of per-person slip**; a D interval wholly above D_form + .040 with an S1b interval that
includes exp(L) is credited to logistic-only (S1b's own rule then decides it); a D interval including D_form and wholly
below D_form + .040 sinks per-person slip. The midpoint condition of rounds 2-6 is withdrawn from S1 (it stays in S1b's
own rule against logistic-only).

**Revision round 8 (answering the seventh cross-family check, below): one scale throughout.** S1b is read on the log
scale only: the statistic is **log OR_MH**, logistic-only predicts exactly **L** = a(b_H − b_E), the form and
per-person slip predict values strictly below L. Round 7's S1 rule, restated on that scale: a D interval wholly above
D_form + .040 together with a log OR_MH interval wholly below **L** sinks the form in favour of per-person slip; a D
interval wholly above D_form + .040 with a log OR_MH interval that includes **L** is credited to logistic-only; a D
interval including D_form and wholly below D_form + .040 sinks per-person slip. S1b's own rules (round 5) are already
on the log scale (an interval including L, and the midpoint of log OR_form and L).

**Revision round 9 (answering the eighth cross-family check, below).** The check is right that the variance identity
holds before selection, not necessarily among masters admitted by an observed mastery rule (high-slip learners are
admitted less often, which can make s_i depend on κ_i and x_i in the selected group). So S1's sizes are no longer
taken from the identity:
- **Both sides computed under the registered selection.** The floor plants, through the same selection rule, n and item
  set, (i) the whole coded form, giving D_form, and (ii) the per-person-slip rival as specified (the form with s_i drawn
  at build independently of level, mean SLIP, SD .02, kept within [0, .15], the SL1 band's upper end with margin), giving
  D_pps. The identity explains why D_pps is expected above D_form; the rules use the two computed intervals.
- **Rules (replacing every fixed threshold of rounds 5-8):** S1 is a signature for the registered design only if the
  floor's D_pps and D_form intervals do not overlap; then, with m the midpoint of D_form and D_pps: a D interval
  including D_pps and wholly above m, with a log OR_MH interval wholly below L, sinks the form in favour of per-person
  slip; a D interval wholly above m with a log OR_MH interval including L is credited to logistic-only; a D interval
  including D_form and wholly below m sinks per-person slip. If the intervals overlap, S1 is recorded as not separating
  the form from per-person slip for that design, and the form keeps C1 on S1b (against logistic-only, the null) and S3
  (against bkt-slip), per-person slip being then an unseparated variant of the form's slip constant (a C3 question of
  SLIP's spread), not of the known state.

**Revision round 10 (answering the ninth cross-family check, below).** The 6 Nov check offered two answers on the
per-person slip: "add the per-person slip as a named rival, **or say why it is not one**". Rounds 1-9 tried the first;
selection into the masters defeats every ordering of D that can be stated without new data. This round takes the
second, and withdraws per-person slip as a named rival:
- **Why it is not a rival of this mechanism.** The mechanism's claim is the *known state*: past the threshold a
  learner's errors stop tracking level and item difficulty and fall to a floor. A per-person slip keeps that state and
  that floor and changes only how the floor's constant is indexed (by learner instead of one value), exactly as
  bkt-slip indexes it by skill or item. The draft already classes bkt-slip that way (S3: "bears on the form's
  parameterisation, not on the state"). So per-person slip is a parameterisation variant of SLIP, a C3 question of the
  constant's spread, recorded in the record's rung blockers, not a rival account of the state.
- **What separates the state from its rival.** Logistic-only (the null, `no_known`) is the one account without the state.
  S1b separates it from the whole known-state family: under logistic-only the masters' log OR_MH equals L exactly, and
  under the form, a per-person slip or a per-skill slip it is strictly below L (round 7's identity, which holds for every
  s in [0, 1) and every κ > 0, with no assumption on how slips are distributed or selected). The round-5 S1b rules stand.
- **S1 (dispersion)** is kept as a further design, for sizing the spread of slips (the C3 question), not counted.
- **Rivals for C1:** logistic-only / the null (S1b); bkt-slip (S3, a parameterisation test as drafted). Contextual slip
  stays listed, unsigned (its source unread).

**Revision round 11 (answering the tenth cross-family check, below).** Per-person slip is treated exactly as bkt-slip
is: a **named rival with a parameterisation signature**. Round 10's withdrawal is reversed, and round 10's wording is
corrected: in the form a master's errors track level and item difficulty **only through the (1 − κ) logistic share**,
not "stop tracking".
- **S3p, against per-person slip (the learner analogue of S3).** Observable: a BKT-type fit of the masters' practice on
  the restricted item set, with the known state latent (so no observed-mastery selection enters), comparing one common
  slip against a slip per learner (bounded fits or priors, as S3), by a likelihood-ratio test and the shrunken
  between-learner SD of slip. The form predicts one slip: between-learner SD no larger than the bootstrap spread.
  Per-person slip predicts a learner-specific slip with SD ≥ .02 (its specification). **Sinks the form in favour of
  per-person slip:** the common-slip model rejected (p < .01) **and** the shrunken between-learner SD ≥ .02. **Sinks
  per-person slip:** a between-learner SD interval wholly below .01 with a floor passed (a planted SD of .02 recovered).
  Data: ASSISTments 2009-10 skill builders, as S3 (C4). S1 (dispersion) stays a further design, not counted.
- **S1b's scope, corrected.** The bound log OR_i < L uses one slip probability for the easy and the hard items. It
  therefore holds for the form, for per-person slip (a learner's slip is the same on both sets) and for a per-skill
  slip (both sets are in one component), and **not** for a per-item slip, which can differ between the sets. S1b is a
  signature against logistic-only only; per-item slip is not claimed to obey it, and S3's per-item version is the
  test of that variant.
- **Rivals for C1:** logistic-only / the null (S1b, round 5); bkt-slip (S3 as drafted); per-person slip (S3p).

**Revision round 12 (answering the eleventh cross-family check, below).** S3p's estimator is replaced by the form
itself, extended, so that κ and q are modelled rather than leaking into the slip:
- **Model.** For each learner i one level parameter θ_i (which sets both frac_i, hence κ_i = σ(12(frac_i − .75)), and the
  logistic success q_ij = σ(a_j(θ_i − b_j)) with a_j, b_j from the non-masters) and a slip: P(correct_ij) = κ_i(1 − s_i)
  + (1 − κ_i)q_ij. The form is the nested case s_i = s for all i; the rival lets s_i vary with SD σ. Fitted by maximum
  likelihood (no shrinkage) on the restricted items, each learner with items at two or more difficulty levels (so θ_i,
  which moves the difficulty dependence, and s_i, which moves the floor whatever the difficulty, are separately
  identified), with the known state latent through κ_i, so no observed-mastery selection enters.
- **Predictions.** Under the form this model is correctly specified with σ = 0, so the ML estimate of σ is consistent for
  **0** (the variation in error rates from κ and q is the model's own θ_i, not slip). Under the rival as specified it is
  correctly specified with σ ≥ .02, so the estimate is consistent for **σ ≥ .02**.
- **Rules:** a σ interval wholly above **.01** (the midpoint of 0 and .02) sinks the form in favour of per-person slip;
  an interval including 0 and wholly below .01 sinks per-person slip; both after a floor (the form planted, and the rival
  planted at σ .02) shows the fit recovers each at the registered n and item counts. The round-11 BKT version is
  withdrawn.

**Revision round 13 (answering the twelfth cross-family check, below).** S3p's estimator is made a random-effects one:
the learner effects are integrated out, not fitted one by one.
- **Model.** θ_i ~ Normal(μ, τ²) and logit s_i ~ Normal(logit s̄, ω²), independent at the population level (the rival's
  specification: slip drawn independently of level), with P(correct_ij | θ_i, s_i) = κ(θ_i)(1 − s_i) + (1 − κ(θ_i))q_ij
  as in round 12. (μ, τ, s̄, ω) are estimated by **marginal maximum likelihood** over learners. The form is ω = 0; the
  rival is ω > 0 with the implied slip SD ≥ .02 (at s̄ .05 that is ω ≥ about .43 on the logit scale, by the delta
  method: SD(s) ≈ s̄(1 − s̄)ω).
- **Why this estimates the right thing.** With a fixed number of items per learner and the number of learners growing,
  the marginal likelihood is that of independent, identically distributed learner response vectors, so marginal ML is
  consistent for (μ, τ, s̄, ω) where the model is identified, and per-learner estimation noise does not enter as spread
  (it is integrated, not estimated). Identification needs items at two or more difficulties per learner (round 12) and
  is **checked**, not assumed: the floor plants the form (ω = 0) and the rival (ω = .43) at the registered design and
  requires recovery of each (the estimate of ω with an interval including the planted value) before S3p is read.
- **Test and rules.** ω = 0 is on the boundary, so the likelihood-ratio statistic for ω is referred to the 50:50 mixture
  of χ²₀ and χ²₁. The form predicts no rejection; the rival rejection, with ω̂ near its value. **Sinks the form in favour
  of per-person slip:** rejection at p < .01 with an ω interval wholly above .21 (half the rival's minimum); **sinks
  per-person slip:** no rejection with an ω interval wholly below .21. A level-dependent slip (Corbett & Anderson's
  r −.72) is a further variant, fitted with a correlation between θ_i and logit s_i, not claimed here.

**Revision round 14 (answering the thirteenth cross-family check, below).** S3p's rules are restated so that each
sink requires an interval containing the favoured account's predicted value: **sinks the form in favour of per-person
slip:** rejection of ω = 0 at p < .01 with an ω interval that lies wholly above .21 **and includes a value of at least
.43** (the rival's range, ω ≥ .43); **sinks per-person slip:** an ω interval that **includes 0** and lies wholly below
.21 (no rejection then follows). An interval wholly between .21 and .43, or straddling .21, decides neither.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the pass
used; $0.03-.05 a call). Fourteen rounds. Gaps 1, 3 and 4 were answered from round 1-2; gap 2 (a separate signature
against logistic-only, and the per-person slip) took the rest: illustrative sizes withdrawn (round 2); pooled and
fixed-effect slopes replaced by a Mantel-Haenszel log odds ratio whose direction follows from a proved identity,
e(1 − e) − (1 − κ)x(1 − x) = κ[(1 − κ)(x − s)² + s(1 − s)] (rounds 3-5, 8); the per-person slip's dispersion ordering
defeated by selection into the masters (rounds 5-9), then signed by a random-effects slip SD fitted by marginal
likelihood (rounds 11-14). **Round 14: PASS**, all four gaps answered, new problems none.

**Operative signatures:** S1b (log OR_MH against L) against logistic-only / the null; S3 against bkt-slip; S3p
(random-effects slip SD, ω ≥ .43 against 0) against per-person slip. S1 (dispersion) and S2 are further designs.
