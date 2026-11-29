# C1 draft: discrimination (Discrimination between neighbouring components)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: no written signature against spacing-only`.

**Verdict: C1-READY DRAFT.** The signature against spacing-only rests on a source read in full (Taylor & Rohrer 2010)
and on data we hold (DataShop ds1190, already analysed in `extras/confusion-errors/`). Running it needs a
harness change: return the confusion flag from `attempt` and `test_score`. It needs no world change. Two form
signatures (no decay, symmetry) are added. Data we hold already point against the first, weakly. One rival is
proposed.

## Blindness

Written from the theory, K49 §2, L1 rows 6 and 32 and IL1-IL3, the confusion-errors README (a data analysis, not
model output), and the code that states the in-world form (`world.py` docstring v6a, l.568, the confusion block in
`attempt` l.1733-1740 and in `test_score` l.2553-2560). No model output for this mechanism was opened. Nothing under
`out/` holding results was opened, nor any trace, STATUS table or score file. Target definitions were read from
`targets.yaml`, without the grading clauses.
**One exposure by accident, disclosed:** a `grep IL3 *.md` printed `PREREGISTRATION.md` l.2357, a before/after list
of model statistics (it includes IL1 and IL3 values). I saw it while outlining these signatures. No threshold here
comes from it. Every number below is a source's or derived from one.

## The in-world form being specified

- A pair of neighbours (k, k+1) in a domain has a similarity sim ~ U(0, SIM_MAX = .6), fixed and symmetric. The last
  component of a domain has none.
- On an item that does not announce its component (review practice, tests with `select`), the learner picks a
  neighbour with chance `1 - (1 - sim_l sigmoid(-disc_l)) (1 - sim_r sigmoid(-disc_r))` and then answers at the
  format's floor. It does *not* answer with the neighbour's procedure.
- disc (per learner x pair) starts at 0 and grows by DISC_G (1 + DISC_ERR x confused) on every uncued choice in
  practice. It does not grow in blocked (cued) practice, and **does not grow in test sittings** (`test_score` reads
  disc and never writes it). **It never decays.**
- So the form claims: (i) one source of interleaving's benefit is that uncued choosing is practised. It is separate
  from spacing (the spacing rule v7f) and adds to it. (ii) The cost of blocking is a specific error type, choosing the
  wrong component, and it grows with similarity. (iii) What is learned is a standing, symmetric, non-decaying skill.

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no-discrimination (null) | no confusion (SIM_MAX = 0). Interleaving pays only through spacing. | in the record |
| spacing-only | interleaving pays through the spacing it builds in, not through discriminative contrast (L1 row 32) | in the record |
| recency-intrusion (proposed) | a transient, order-dependent intrusion: after a block of A, A's procedure is the most active and intrudes on B. The intrusion fades with delay and goes from the recent block to the older one. It is competition by recency or strength (L1 row 4: "interference between similar items ... MISSING"), not a learned discrimination skill. | proposed. It predicts the opposite of the form on S4 and S5, and data we hold bear on both |
| commonality-abstraction (named, not a rival of this mechanism alone) | blocking helps find what a category's members share (L1 row 8; Carvalho & Goldstone 2014) | listed because S3 can favour it |

## Falsification signatures

### S1. Against spacing-only: the error type, with spacing equated (source read in full; data held)

- **Observable.** After blocked vs interleaved practice of similar components *with spacing equated*: on an uncued
  test, the share of problems answered with another component (in the harness, the share of items whose response
  carried the confusion flag), per arm. Beside it, the share of all other errors, per arm.
- **The form predicts** blocked > interleaved on the confusion share, with other errors roughly equal. **Spacing-only
  predicts** no difference in the confusion share when spacing is equated. Spacing changes how often a retrieval fails,
  not *which* procedure is chosen. With spacing equated, spacing-only predicts no accuracy difference either.
- **Source.** Taylor & Rohrer 2010 (FULL; Grade 4, ages 10-11, n 24, spacing equated by filler tasks): discrimination
  errors 46% blocked vs 10% interleaved of Test 1 problems; fabrication errors 15% vs 13%; strategy x error-type
  F(1, 22) = 5.70; Test 1 accuracy 77% vs 38%, d 1.21. Rohrer 2012 (FULL): "the entire interleaving effect was due to
  the elimination of discrimination errors."
- **Second sample (held data, spacing not equated).** ds1190 (Patel, Liu & Koedinger 2016 Exp. 2, Grade 6,
  pre-registered): confusion share .188 blocked (AM) vs .083 interleaved, +.104, one-sided p = .042. Other errors also
  rose, +.083. The detection floor gives power .56 for a 10-point difference.
- **What sinks the form in favour of spacing-only:** a spacing-equated comparison of similar components where the
  blocked-minus-interleaved confusion share is ≤ .05 (interval excluding +.15), while the accuracy advantage of
  interleaving remains. The first published sample shows the opposite (+36 points), so on present evidence
  spacing-only is sunk *for similar kinds in that sample*. n is 24, and ds1190's effect is a third of that size, with
  other errors moving too, so this is not counted-eligible (K49, DI1).
- **Matched statistic, and why it needs a harness change.** The confusion flag is computed in `attempt` and
  `test_score` but is not logged (K49 §2). The form answers a confused item at the floor, so the matched quantity is
  "share of items flagged confused". The source's "answered with another kind's formula" cannot be matched. The IL1
  harness also mismatches the source: chess and typing in one session against Grade 4 or Grade 7 maths. The
  signature needs the on-age harness the record's next step names (Taylor & Rohrer 2010 materials: four similar
  kinds, spacing equated, uncued Test 1 and cued Test 2, one day later).

### S2. Against the null: the cued versus uncued gap after blocking (source read in full)

- **Observable.** The same learners, the same test sitting, with the component announced (cued, `select` off) and not
  (uncued, `select` on). The statistic is uncued minus cued accuracy in the blocked arm, and the same in the
  interleaved arm.
- **Source.** Taylor & Rohrer 2010: blocked 38% uncued vs 90% cued; interleaved 77% vs 100% (Test 2 near ceiling).
- **The form predicts** the cued test closes most of the gap, and the gap is larger after blocking. **The null**
  predicts no difference between cued and uncued sittings, because `select` changes nothing when SIM_MAX = 0.
- **What sinks the form in favour of the null:** a cued-minus-uncued difference in the blocked arm whose interval
  includes 0.
- **Limit.** S2 does not separate the form from spacing-only. Printing the formula removes the need to recall it, and
  that removes spacing's retention advantage too. Use S1 against spacing; S2 is the check against the null.

### S3. The similarity gradient (existing pattern IL3; its harness fix is staged)

- **Observable.** The interleaving effect for component pairs above vs below the median similarity (PREREGISTRATION
  IL3: above > below).
- **The form predicts** a positive gradient, because P(confuse) is proportional to sim. **Spacing-only predicts**
  none: spacing does not read similarity.
- **Sources.** Brunmair & Richter 2019 (FULL manuscript): between-category similarity +.41 (p < .001), then +.22 and
  +.08 (n.s.) as material type and further moderators enter. It is fragile, and mostly adult and perceptual.
  Rohrer, Dedrick & Burgess 2014 (FULL; Grade 7, dissimilar kinds): d = 1.05 with discrimination errors 0 strict and
  4.4% lenient, equal across arms. A large interleaving effect with no confusion means spacing carries it there,
  which the form allows because sim is about 0 for dissimilar kinds.
- **What sinks the form in favour of spacing-only:** an interleaving effect that does not grow with similarity
  (high-minus-low ≤ 0) in a design where spacing is equated.
- **What sinks both the form and spacing-only, in favour of commonality-abstraction:** blocking beats interleaving
  for low-similarity categories. Carvalho & Goldstone 2014 (L1, ABSTRACT) report that reversal. In the world nothing
  can make blocking better than interleaving: confusion is ≥ 0 and spacing favours interleaving.
- **State of the existing target.** IL3's null is not centred. The fix (`HARNESS_IL3Q`, a split within
  position class) is staged and not applied, so IL3 cannot be read as this signature until a
  registration turns it on. It is also built on the IL1 session, with IL1's material mismatch.

### S4. Form check: what is learned does not decay and is not learned at test (held data; weak)

- **Observable.** The blocked-minus-interleaved confusion share on an immediate test and on a delayed test of the same
  learners.
- **The form predicts** a difference that persists. disc never decays and tests do not train it, so with no uncued
  practice between the tests the difference should stay the same.
- **Recency-intrusion predicts** a difference that fades with delay.
- **Held data.** ds1190: immediate +.104 (AM .188 vs I .083); 3-day delayed test AM .087 vs I .098, a difference of
  about -.01. This is the recency direction. It is weak: the drop is about 11 points, and at about 10 points the
  floor's power is .56. Whether practice or other tests fell between the two sittings has not been checked.
- **What sinks the form:** a registered test of (immediate difference) minus (delayed difference) > 0, with its own
  detection floor, on ds1190 or the 160-student `dissertation_data.csv` once its codebook links arms (README, "Not
  used"). If confirmed, the form needs decay or training at test, or the rival wins.
- **Inside the same data, a cleaner split:** item position on the immediate posttest. If tests trained
  discrimination, the blocked arm's confusion share would fall across item positions. The form, where tests do not
  train it, predicts a flat share. Recency-intrusion predicts a fall too, so this separates "tests train disc" from
  the form, not from the rival.

### S5. Form check: symmetry (held data and a source read in full; weak)

- **Observable.** The direction of intrusion: after A then B blocked, intrusions of B into A items vs of A into B items.
  Also the same blocked design in the two orders (AM vs MA).
- **The form predicts** symmetric confusion (one sim per pair, one disc per pair) and no order effect between two
  blocked arms. Neither arm trains disc, so both end at disc = 0.
- **Recency-intrusion predicts** asymmetry: the recently blocked procedure intrudes, and the order of blocks matters.
- **Evidence.** Patel, Liu & Koedinger 2016 (FULL via K49 DI7): multiplication 62% → 48% after an addition block, and
  addition 82% → 70% after a multiplication block, but no fall for multiplication → addition in Exp. 2. ds1190
  addition items: AM .188 vs MA .137 vs I .083 (MA vs I p = .16); multiplication items show no confusion difference
  (.054, .062, .059). Both are in the asymmetric direction. Neither is decisive.
- **What sinks the form:** a reliable order effect between two blocked arms, or a reliable asymmetry in intrusion
  direction on a pair, under a registered rule with a floor.

## Conditions (to write into the record)

- **Assessment support:** maths problem kinds that share surface form and need a choice of procedure (Taylor & Rohrer
  2010 prism formulas; fraction addition and multiplication in ds1190). Error-type coding by procedure. Dissimilar
  kinds (Rohrer et al. 2014) bound confusion near 0.
- **Performance regime:** classroom or tutor practice with feedback, then an unannounced, unaided test.
- **Measurement:** observed, item-level error type. Coders blind to condition in Rohrer et al. 2014. Taylor & Rohrer
  2010 report shares from a figure. ds1190 uses a rule-coded procedure (adding numerators and adding denominators)
  on first attempts.
- **Temporal scope:** one day (Taylor & Rohrer) and the immediate test (ds1190). At 3 days ds1190 shows no confusion
  difference. The form's non-decaying disc is outside the evidence beyond a day. The IL1 accuracy rows at 30 days
  (Rohrer et al. 2015) are explained by spacing as well, and do not support disc persisting.
- **Population and context:** Grade 4 (ages 10-11, n 24; on-age for the world), Grade 6 (tutor, n 28 vs 51),
  Grade 7 (n 140, dissimilar kinds). US schools.
- **Claim support:** performance claims about uncued accuracy and error type after a practice schedule.
- **Outside the conditions:** the floor-level answer on confusion (the data show the neighbour's procedure),
  symmetric similarity, and disc growth from uncued *review* across a school year (no source tested it).

## Notes for the record

- `construct_coverage.facets` is `unspecified`. Suggested facets: "uncued procedure choice" (observed by IL1_d1 and IL3;
  represented; external validation: DI1, report-only) and "error type" (not observed by any registered target, because
  the confusion flag is not logged).
- `sources.read_level`: Taylor & Rohrer 2010 FULL, Rohrer 2012 FULL, Rohrer et al. 2014 FULL, Brunmair & Richter 2019
  FULL (manuscript), Carvalho & Goldstone 2014 ABSTRACT.
- The form answers a confused item at the floor. K49 Implication 1 already says a counted DI1 needs the neighbour's
  procedure instead, and on MC the neighbour's key as an option. That is a world change for a later rung, not a C1
  item.

## Check

Checked 2026-11-06 by claude/unspecified (independent checker, no part in drafting), against the `discrimination`
record in `mechanisms.yaml` (rivals `spacing-only`, `no-discrimination`; null `no_discrimination`; blocker `C1: no
written signature against spacing-only`) and PLAYBOOK.md l.314-360. Sources checked: K49 §2.1-2.3, DI1-DI7 and the
2 Nov reads (l.42-51, 132-139, 171-178); L1 rows 4, 6, 8, 32 and l.264; `extras/confusion-errors/README.md`;
`world.py` l.568. No model output was opened.

**Sources: supported.** Taylor & Rohrer 2010 was read in full (K49 l.42, supplied 2 Nov): spacing equated; 46% vs 10%
discrimination errors; 15% vs 13% fabrication; F(1, 22) = 5.70; 77% vs 38%, d 1.21; cued 90% vs 100%. The Rohrer 2012
quotation, Rohrer et al. 2014 (d 1.05, 4.4% lenient, 5.1% vs 4.0%), Brunmair & Richter 2019 (+.41, +.22, +.08), Patel et
al. 2016 (62 → 48, 82 → 70, no fall for M → A in Exp. 2) and Carvalho & Goldstone's reversal (L1 l.264, ABSTRACT) all
match. The ds1190 numbers (.188, .083, +.104, p .042; other errors +.083; delayed .087 vs .098; MA .137, p .16;
multiplication .054/.062/.059; power .56 at 10 points) match the confusion-errors README.

**Null: stated (S2)**, observable (cued minus uncued in the same sitting), directional, separating. The draft rightly
notes that S2 does not separate the form from spacing-only. This passes.

**Conditions: written**, including what lies outside the evidence (non-decaying disc beyond a day, floor-level answers,
symmetric similarity). This passes.

**Rival `spacing-only`, the blocker: S1 is the right signature, but its sink condition is misattributed.**
1. S1 says spacing-only predicts no confusion difference *and no accuracy difference* when spacing is equated. Its
   condition for sinking the form "in favour of spacing-only" is then a confusion difference ≤ .05 *while the accuracy
   advantage of interleaving remains*. Spacing-only does not predict that outcome. It would sink the form's account
   of the effect, but it would favour neither named rival. And the outcome spacing-only does predict, no accuracy
   effect and no confusion difference under equated spacing, is not written as sinking the form. Rewrite it as two
   conditions: (a) with spacing equated, blocked minus interleaved confusion share ≤ .05 (interval excluding +.15)
   *and* no interleaving accuracy effect: sinks the form in favour of spacing-only; (b) no confusion difference with
   the accuracy advantage remaining: sinks the form in favour of an unnamed third route, to be recorded as such.
2. Minor: say how the source's "uncued" maps onto `select`. In Taylor & Rohrer the kind is named in every problem; the
   formula is what is withheld, and the cued Test 2 prints it. The harness mapping should state that "announces its
   component" means "gives the procedure", or S1 and S2 can be matched to the wrong sitting.

S3 (similarity gradient), S4 (decay) and S5 (symmetry) are observable and directional. The proposed recency-intrusion
rival is well specified and set against the form on S4 and S5. The draft's disclosure that IL1 and IL3 model values
were seen while outlining is noted. No threshold here traces to them: each comes from a source or from the detection
floor.

**Verdict: REVISE.** One gap, and it is on the blocker: rewrite S1's sink condition so that the outcome spacing-only
predicts is the outcome that sinks the form in its favour. Everything else meets C1 as drafted.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml` and `world.py` (the confusion blocks in `attempt` and `test_score`). No model output was opened. Only
the gaps the check names are changed; everything else stands as drafted and checked.

**1. S1's sink conditions, rewritten as the check asks.** With spacing equated, on similar components, uncued test:
- **(a) sinks the form in favour of spacing-only:** the blocked-minus-interleaved confusion share is ≤ .05 with its
  interval excluding +.15, **and** the interleaving accuracy effect is absent (its interval includes 0). This is the
  outcome spacing-only predicts: equating spacing removes spacing's route, and spacing does not change which procedure
  is chosen.
- **(b) sinks the form in favour of an unnamed third route** (recorded as such, credited to neither named rival): the
  confusion-share difference is ≤ .05 (interval excluding +.15) while an interleaving accuracy effect remains.
- **(c) the form survives** if the confusion share is higher after blocking. A difference in other errors is reported
  beside it but is not read for or against the form: the form says nothing about them, and other mechanisms produce
  them (the cross-family check of 20 Nov, below, struck an earlier "only if other errors differ less").
- Present evidence: Taylor & Rohrer 2010 (+36 points in confusion, accuracy 77% vs 38%) is outcome (c) in one sample of
  n 24; ds1190 is (c) in direction with spacing not equated. Neither is counted-eligible (K49, DI1).

**2. What "uncued" means in the harness.** In Taylor & Rohrer 2010 every problem names its kind; what the uncued Test 1
withholds is the formula (the procedure), and the cued Test 2 prints it. In the world an item "announces its component"
when the learner is not asked to choose the procedure (`select` off). So S1's and S2's uncued sitting is `select` on
(the procedure must be chosen), and the cued sitting, `select` off, corresponds to printing the formula, not to naming
the kind. A harness that names the kind but still requires the choice is an uncued sitting under this mapping.
This is a mapping assumption, written into the conditions, not a result: the world's "component" is the procedure,
and it equates withholding the procedure with withholding the component. It is untested; a source where the kind is
withheld but the procedure is not would test it.

**3. S2 against the null, read correctly (raised by the 20 Nov cross-family check).** In the world, under the null
(SIM_MAX = 0), `select` changes nothing, so the in-world null predicts no cued-uncued gap; that is S2's sink, read in
the harness. On the source, printing the formula can raise accuracy by supporting recall even with no confusion, so a
cued-uncued gap in Taylor & Rohrer 2010 is not by itself evidence against the null. What the source adds is the
interaction: the gap is 52 points after blocking and 23 after interleaving. Recall support also predicts an interaction
if blocked learners retained less, so S2 on source data is weak, and against the null the decisive signature is S1's
error type (confusion share, which recall support does not predict to differ by arm when spacing is equated).

**Verdict after revision: C1-READY.** The check's blocking gap (S1's sink rule) and its minor note (the cue mapping) are
answered. The record's falsification signatures, null signature and conditions are taken from S1 (as revised), S2-S5 and
the Conditions section above.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and this revision, asked whether the revision answers every gap and the draft
meets C1 (prompt: `c1_crosscheck.py`; about $0.025 a call). Three rounds:
1. REVISE: (c) made "other errors differ less" a necessary condition, which the form does not imply. Struck (item 1c).
2. REVISE: the cue mapping was asserted, not established; and printing a formula supports recall, so S2's null
   reading does not follow on source data. Answered by items 2 (stated as an untested mapping assumption) and 3.
3. **PASS**: both gaps of the 6 Nov check answered; new problems none.
