# Seven-lens panel: do real learners change in stages? (synthesis, 2026-11-10)

**Problem.** The phase self-check (`phase_selfcheck.py`, `out/phase-selfcheck/RESULT.json`) found the simulator
SMOOTH at the learner level, latent and observed, on all 5 seeds. At about 1.9 attempts a day per component, every
observed-score detector failed its floor. The graded literature (`out/audit/cusp-literature-2026-11-10.md`) found
conceptual change mixed, single-skill learning mixed, motivation weak, strategy shifts strong in adults at item level
and mixed in children, and proficiency mixed. The data expert (ATLAS C29) named XES3G5M as the best first test. The
panel asked three questions. (a) Which of David's five candidates plausibly involve stage dynamics at 8-11 in school
maths? (b) Can the XES3G5M step-versus-gradual test be informative at its density? (c) Should the programme build a
stage-model rival now?

**Who wrote what.** Seven notes in this directory, each written without reading the others.
- mathematical, philosophical, measurement: `openai/gpt-6-sol` (served by Azure), through `shared/llm.py`, from the
  same evidence pasted in full (PROCESS 47; prompt builder `probe/run_lens.py`).
- computational, conceptual, theoretical, data: Claude (claude-opus-5-5), each in a separate pass.
- The computational lens ran one synthetic probe (`probe/series_floor.py`, output `probe/series_floor.txt`). It
  reads no corpus.
- Nobody opened the model map, discrimination.json, [PREREGISTRATION.md](../../../PREREGISTRATION.md), traces/ or.

## Where the lenses agree

1. **SMOOTH is a verdict about the simulator's theta/L component route, not about learners.** All seven say so, in
   their own terms.
   - The self-check excluded the chunk route, because P10 is held out. So an abrupt strategy change at constant
     theta/L is untested *in the model* (computational, mathematical, philosophical, measurement).
   - Its latent jump flag has power 1.00 at a 20% stagewise share. It therefore rules out a stagewise share of 20% or
     more at component grain, and nothing smaller (computational, theoretical).
   - The followed grain, curriculum components, is the grain at which the on-age longitudinal studies themselves
     report gradual change. So the verdict does not contradict the literature (conceptual).
2. **Correctness alone cannot tell a latent step from a smooth latent read through a steep threshold (class R).**
   Every lens reaches this.
   - Mathematical: as the readout steepens, class R's trial probabilities approach the two-state model's as closely
     as wanted. No short Bernoulli series identifies where the step is without another measure.
   - Theoretical: T3 is unfalsifiable on correctness. It needs savings, RT or confidence.
   - Philosophical: a test that cannot separate the two adds an untested ontological claim if it names one of them
     a "true stage".
   - Measurement: report behavioural steps, not latent stages.
3. **The candidates rank the same way in every lens**, with small differences of emphasis.

## Where they disagree

- **The grain of the rival.** Two views:
  - An item or strategy switch under smooth component growth, with RT as a second readout. This is Rickard's
    component power laws (conceptual, mathematical, measurement).
  - A switch per learner x component, or per rule-like KC (philosophical, theoretical).
  - The data favour the first: candidate 4 is the only one graded strong. But the data that can test it (RT) are
    not XES3G5M.
- **How far the rival goes into the simulator.**
  - Measurement wants it simulated through world.py's own question schedule and observation rule.
  - Computational and data want a standalone generator, and nothing in world.py until a corpus shows a step share
    above the floor.
  - Reconciled below: a standalone generator that *reuses* world.py's schedule and readout, with world.py unchanged.
- **The Suppes-Ginsberg test.**
  - Measurement and mathematical keep pre-criterion stationarity, calibrated against the same last-error selection
    applied to simulated smooth series.
  - The computational probe finds a per-series version useless at realistic slip rates. With post-step accuracy
    .85, it finds a pre-criterion trend in .49 of STEP series and .48 of SMOOTH series (n 40). The last error
    usually falls after the step, so the "pre-criterion" segment contains the step.
  - Both positions survive if the test is pooled across series, with the criterion "last error then k correct" and
    slips in the floor's step class.
- **How much to expect from XES3G5M.**
  - The mathematical lens's plateau-against-plateau calculation needs about 12 trials on each side of a
    *known* transition for p .25 to .75, and about 44 for .35 to .65 (its "about 40"; recomputed:
    7.84 x .5 / .09 = 43.6).
  - The computational probe finds per-series labels near chance below n 20. BIC prefers a step in .59 of STEP and
    .51 of SMOOTH series at n 10.
  - Both lenses expect most learner x KC series to be too short for a per-series verdict. Only a pooled share is
    estimable.
  - The data lens adds that the share is interpretable only against a null whose shape matches the data. The
    smooth classes differ among themselves (.02-.08) by as much as STEP differs from R (.05-.13).

**Dissent.** No lens dissented on the direction: all seven give GO-WITH-CHANGES for (b), and all advise against a
cusp mechanism in world.py now. The sharpest minority positions are three.
1. Conceptual: a GRADUAL result at KC grain is not evidence against item-level steps, because items stepping at
   different times pool into a smooth KC curve. The test runs where the prior for a step is moderate, and it cannot
   see where the prior is highest (RT).
2. Philosophical: the unit is learner x task x context x occasion. "Proficiency level" may be a summary, not a state
   a child is in.
3. Data: the GO is conditional. It becomes NO-GO if the positivity count fails, and the next step is then the Math
   Garden request.

## Recommendations

### (a) Which candidates plausibly involve stage dynamics at 8-11 in school maths

| Candidate | Panel view | Grain |
|---|---|---|
| 4. Whole-task and chunking development | **Most plausible** | learner x item or fact, strategy shift (compute to retrieve, shortcut discovery); the population strategy mix is gradual |
| 2. Growth and forgetting | **Plausible for acquisition** of a narrow item; **not** for forgetting (savings imply a graded trace) | learner x item, perhaps KC |
| 1. Conception and misconception replacement | **Narrowly**: a rule or representation switch on one problem type after targeted feedback. Replacement proper is gradual, through populated mixed states | one problem type |
| 5. Proficiency or expertise level | **Only on rule-governed tasks** (conservation-like, balance-scale-like). School-maths proficiency is gradual wherever tested | bounded task |
| 3. Motivation forming | **Least supported**: coherent in theory, no within-child evidence at this age | none shown |

The best on-age dynamic evidence (Alibali & Goldin-Meadow 1993; Hosenfeld 1997) describes a populated mixed
transitional state, not an empty middle. Any rival should have one.

### (b) The XES3G5M test: GO-WITH-CHANGES, gated on a positivity count

Informative about one thing: whether correctness on a KC steps or rises gradually, per learner, as a pooled share.
It cannot test chunking (no RT), misconception replacement (no tags) or a latent step (class R). Design changes the
lenses ask for:

1. **Count first** (all lenses). Count the distribution of learner x KC series lengths and of distinct occasions.
   Count the series with enough trials before and after a candidate change, and the questions that recur within a
   series. Fix the minimum number of eligible series from the floor's power before the count. Below it the verdict is
   UNANSWERABLE, and the test is NO-GO.
2. **The occasion is the unit** (computational, data, measurement, mathematical, philosophical). 64% of attempts
   share a timestamp. flatten.py writes them in the release's sequence order, unsorted. Collapse a shared-timestamp
   batch to one occasion, or permute within it (200 times) and report the spread. Rerun with ties excluded.
3. **Item comparability** (all). Use cross-fitted question difficulty offsets, so the step model cannot fit the
   position of the hardest question. Use first attempts, or model retries and hints. Count a multi-KC response once,
   or cluster by question (1.17 KCs per item).
4. **Pooled pre-criterion test** (computational, measurement). Pool the backward curve before the criterion, and
   define the criterion as the last error followed by k correct, with k from the floor. Calibrate it against the same
   selection applied to simulated smooth series. Do not use a per-series Suppes-Ginsberg test.
5. **Model comparison** (mathematical, computational, philosophical, measurement). Compare a change-point model
   against smooth curves with a free, bounded slope, a threshold readout (class R) among them. Take the threshold from
   the most extreme matched null, not from BIC's nominal penalty: a searched tau is not counted. Score on held-out
   later attempts, with change points located on earlier ones.
6. **A corpus-shaped floor, passing A2.3's rule** (all). Match the length distribution, ties, selection, difficulty
   and multi-KC overlap. Classes:
   - STEP at several sizes, with slips of .05-.20 and prevalences below .2;
   - Smooth-A, B and H;
   - R over a range of readout steepness;
   - an item-mixture class, in which items step at different times and pool to a smooth KC.

   The pass rule is A2.3's: each smooth class reads STEP on at most 1 of 20 synthetic corpora, and each STEP class on
   at least 16 of 20.
7. **Controls.**
   - Alignment: shuffle the criterion point within the series.
   - Adaptivity: test whether series length correlates with slope (Hofman et al. 2018). If it does, condition on
     length. If questions are assigned rather than adaptive, say so.
   - Input steps: place each change point relative to first exposure to the KC and to new question types (T5;
     Alibali 1999).
8. **Halves** (data). Split learners into an exploration half and a confirmation half. Fix the statistic on the
   first and test it once on the second.
9. **Verdict vocabulary fixed now** (theoretical, philosophical, measurement): STEP-IN-CORRECTNESS, GRADUAL, LOW
   POWER, UNANSWERABLE. The words "latent", "cusp" and "hysteresis" are never used.
   - The asymmetry is written in: GRADUAL at KC grain does not refute item-level steps (conceptual).
   - Report the share with its interval.
   - Report whether step status correlates across a learner's KCs beyond the floor's chance agreement. That is a
     test of a learner trait against a learner x KC property (theoretical).
10. **Consequences stated in advance** (theoretical).
    - STEP-IN-CORRECTNESS above the floor on both halves: the rival goes into the comparison, and the programme
      looks for graded measures (RT, savings) to separate it from class R.
    - GRADUAL: no rival at KC grain, and no conclusion at item grain.

### (c) A stage-model rival: build it now as a generator, not as a world.py mechanism

- **Minimal form**, on which the lenses converge. Each learner x unit holds a hidden binary state.
  - A practice- or instruction-driven hazard switches it from 0 to 1.
  - At state 0, correctness sits near guess with no trend. At state 1 it is 1 - slip.
  - Guess, slip and hazard parameters are shared across learners. Item effects are kept.
  - A share pi of units carries the switch; the rest follow the current smooth law.
  - The switch includes a short mixed phase, with both procedures active and inconsistency raised, so that the rival
    does not contradict the best on-age dynamic evidence.
  - For chunking, the unit is item x strategy, with RT as a second readout.
  - No cusp potential: the lenses agree it adds control parameters before anything can estimate them.
- **Why now.** The XES3G5M floor needs this generator as its STEP class, so building it costs nothing extra. Written
  to reuse world.py's schedule and readout, it also shows which distributional and trajectory statistics would
  separate it from the base, before any is computed on held-out data.
- **Why not in world.py.** No existing target discriminates it.
  - P10_spurt and P10_var_ratio are the only targets that bear on stagewise change, and both bands are
    NOT-DERIVABLE.
  - Their empirical sources are conservation and analogy tasks, not school maths.
  - The harness aligns on a latent formation day that the simulator knows. The sources align on a transition
    detected in the same series.
  - P10_var_ratio's nearest source counts within-session inconsistency, not a ratio of between-day variances.
  - Until a band exists, a P10 pass or fail must not choose a mechanism (mathematical, philosophical, measurement,
    theoretical).
- **What would discriminate it.**
  - The pooled step share at KC grain (XES3G5M).
  - The cross-KC correlation of step status.
  - For the chunking form, item-level RT steps at stable accuracy: `quop-l2` (8 waves, ages 7-8), or Math Garden on
    request. Math Garden is the one dataset that could test candidates 2, 4 and 5 at the needed density, and asking
    for it is the highest-value request on this question (data).
  - Hysteresis needs a manipulated control variable, for example decimal comparison with a length cue raised and then
    lowered. That is a laboratory design, not a corpus study.
- **When it goes into world.py.** Only if XES3G5M returns STEP-IN-CORRECTNESS above the floor on both halves, or an
  RT dataset shows item-level steps, or P10 gains a derivable band. Behind a switch that defaults off.

## Side findings (small, checkable)

1. README "Phase self-check": add that SMOOTH covers the theta/L route only, not the chunk route, and that
   diverge_obs's one firing seed comes from a detector that failed its floor (computational).
2. data/data-sources.json says attempts.tsv's generator is not committed, but `data/ingest/xes3g5m/flatten.py` is
   (computational, data).
3. Whether XES3G5M's question selection is adaptive is not recorded anywhere in the registry (data, measurement).

## Was the panel worth it?

Partly, and the answer is not yet in. The panel changed the XES3G5M design in two places. It replaced the per-series
pre-criterion test, which cannot work when learners slip after learning. It fixed in advance that a step in
correctness is not a latent stage. Both are cheap to check (LEDGER.md rows, all pending), and the second would have
been the likeliest misreading of a positive result. The three cross-family lenses agreed with the four Claude lenses
on every recommendation. That is either convergence or a shared framing that came from the same evidence pack; the
pack was identical for all seven. Neither family produced a finding the other contradicted.
