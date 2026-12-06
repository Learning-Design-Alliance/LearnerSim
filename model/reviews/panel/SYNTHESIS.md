# Five-lens panel: the learning-rate clash (synthesis, 2026-10-31)

**Problem.** In history rounds 1–2, KP-b (Bao–Redish states after a course) and D1 pull against LB
(recognition outlasting recall), G1 and G4 (goals and work left undone against achievement) and P5 (person ×
task share), always through FLOOR_FRAC, AUTOMATED and G_PRACTICE. Five independent notes in this directory.

## Where the lenses agree

**One quantity does every job.** A component's level as a share of its limit, compared with AUTOMATED and
floored by FLOOR_FRAC, sets the known state (`known()`, world.py:898), automation and load (world.py:1053,
1064, 1858), the contest with a misconception (`fires`), the expert answer (`answer_kind`, world.py:1436),
the test score (`test_score`) and what survives disuse, for recall and recognition alike (world.py:960, 965).
Verified against the code.
- Computational: across 360 runs the eight statistics correlate .72–.99 with each other and .84–.98 with mean
  attainment (SIG_routine); each is a curve in attainment with little scatter.
- Mathematical: the three constants act as one index, s = log G_PRACTICE + log FLOOR_FRAC − log AUTOMATED
  (singular values 48.9, 4.4, 1.4); 91–100% of each clashing statistic's sensitivity lies along s.
- Theoretical ("maturity monism") and philosophical (one entity standing for several) say the same in
  their own terms.

**So the clash is a contradiction in attainment.** The bands need disjoint levels of the one quantity:
KPb_strong in band only when SIG_routine ≥ [sealed]; D1 ≥ [sealed]; G4 ≤ [sealed]; P5 ≤ [sealed]; LB ≤ [sealed]; G1_map ≤ [sealed];
G1_pav ≤ .16 (base .34). No tuning reaches all of them while knowledge is one number.

## Two readings, both testable

1. **The targets come from populations or designs at different attainment** (conceptual lens):
   - KP-b: physics undergraduates, immediate post-test; the harness reads it 135 days after teaching.
   - LB: Conway et al.'s 71% against 32% is a mean over 3–125 months and partly a format effect present from
     the start, on verbal course content; the harness tests maths skills after one year. Part of LB is also an
     arithmetic tie: multiple-choice p = .25 + .75(…) falls relative to recall as recall rises.
   - G4: the source measured self-reported self-handicapping; the harness counts work left undone.
2. **Learners hold several quantities the model merges** (all other lenses): a durable model-selection or
   conceptual state beside a fading retrieval strength (concept-inventory gains barely decay and barely
   depend on practice volume: Deslauriers & Wieman 2011, Francis et al. 1998, Kim & Pak 2002), "known" apart
   from "automated", and knowledge partly tied to the cues it was learned with.

## Recommendations, ranked

1. **Fix the bug** (computational): constructed-response items got the multiple-choice guessing floor
   (world.py:1808 in tests, 1177 in practice). Fixed behind FIX_GUESS_FLOOR; adopting it is a re-baseline.
   Alone it brings P2_achievement into band and raises LB by 1.8 seed SD; it does not resolve the clash.
2. **Design checks before mechanisms** (conceptual, theoretical): KP-b at the source's timing; LB at the
   source's interval and with guess correction, and on the fact items, which have their own memory model;
   G4 against self-report. Cheap, and each may move a band.
3. **The identity test** (philosophical, mathematical): give each role of the three constants its own copy
   (FLOOR_FRAC → recall and recognition floors; AUTOMATED → known-state midpoint, load threshold, slip
   threshold; G_PRACTICE → skill gain and cue gain) and run a history round. If the clash cosines move toward
   0, the model merged distinct things; if not, the trade-off is real at this grain.
4. **Two time scales** (mathematical S1, theoretical 2, philosophical 2): retrieval strength separate from
   storage (Bjork & Bjork 1992), with recall reading retrieval strength and recognition keeping its own floor.
   The most supported mechanism; screen as a switch.
5. **Named candidate constructs** (theoretical): cue tethering (the only one that also reaches KP-a), uptake
   bandwidth, dwell credit. Behind 1–4.
6. **Reporting** (mathematical, computational): MANIFOLD.md's "effective dimension 20" was the number of
   constants, the span residual was at chance level, passing statistics were pinned at their current values,
   and "pulled apart by" named the first direction's loadings. Report the box-constrained residual with
   passing statistics free within their bands, and the attainment curve per statistic.

## Was the panel worth it?

Yes, at about five reviewer runs. It found a real bug, withdrew three faulty diagnostics of my own, and
turned "a clash" into a precise, falsifiable statement (one attainment level, disjoint bands) with a cheap
deciding experiment (the identity test). It also says the next two steps are measurement checks, not
mechanisms, which is the lesson of the target checks again.

## Confirmed by the corrected diagnosis (history.py manifold, rounds 1–2, pre-fix base)

With the attainment direction (the gradient of mean routine test score) removed, every KP-b clash vanishes:
KPb against LB −0.97 → −0.20 to −0.26, against G1 and G4 −0.91 to −0.96 → about 0, against P5 −0.87 → +0.3.
The clash is one attainment level. One clash survives the removal: P2's achievement half against its
self-concept half (−0.84 either way), a separate problem (the spacing rule's shrink on failure; PHASE2 Q3).
