# Stages panel: computational lens

*2026-11-10. One of seven independent reviews. Written by Claude (claude-opus-5-5, the orchestrating session), in a
pass of its own, before any other lens file was read. Read: out/phase-selfcheck/RESULT.json and the README section
"Phase self-check"; phase_selfcheck.py's docstring; out/audit/cusp-literature-2026-11-10.md; data/ATLAS.md C29;
reviews/2026-11-10-p10-source-search.yaml; data/data-sources.json (xes3g5m entry). Ran one synthetic probe,
`probe/series_floor.py` (no corpus; output `probe/series_floor.txt`; 400 series per cell, so Monte Carlo SE about
.025; seed 7, exploratory). Not opened: out/ledger/model-map.json, out/discrimination.json, [PREREGISTRATION.md](../../../PREREGISTRATION.md),
traces/. Lens: a bug, a calculation, an arithmetic tie, a saturating clip.*

## Reading

The self-check's arithmetic is sound. The SMOOTH verdict rests on three latent detectors that pass their floors,
and the observed failure is what binomial noise predicts. The proposed XES3G5M test has a computational problem of
its own, and it is larger. **The Suppes-Ginsberg test, as specified, cannot tell a step from a smooth rise when
learners still make errors after learning.** Per-series model comparison at plausible XES3G5M lengths is close to
chance. Only a pooled, floor-calibrated share can be estimated, and the hardest pair, latent step against class R,
stays close.

## The self-check, checked as arithmetic

- **Observed failure is expected, not a bug.** At lambda 1.89 attempts a day, a week holds about 9.4 attempts. The
  binomial SD of weekly accuracy near p = .5 is about sqrt(.25 / 9.4) = .16. The observed jump flag needs a single
  week-to-week rise of at least .6 of the net rise, on a net rise of at least .15. One week's noise is of the same
  size as the whole signal. Every observed detector's power was 0.00-0.01 at pi .5 (RESULT.json), consistent with
  this.
- **The latent verdict uses three detectors**: jump (power 1.00 at pi .5 and at pi .2), inaccessibility (1.00 at .5,
  0.00 at .2) and lesson split. The world reads jump_lat median 0.0 (threshold .11), inaccess_lat median .284 (fires
  below .190) and lsplit median 0.0 (threshold .536). All three are clear of their thresholds, in the right direction
  (inaccessibility fires low, and .284 is above .190). No sign error.
- **One reporting oddity.** diverge_obs shows `seeds_firing: 1` with state "quiet", and diverge_obs is not USED. That
  is consistent with the 4-of-5 rule. It is still worth one line in the README, because a reader may read "1 seed
  fired" as a weak signal. The detector failed its floor (power 0.00), so that firing means nothing.
- **The power at pi .2** is 0.00 for inaccessibility and 1.00 for the jump. So a world in which a fifth of learner x
  component series step would still be caught by the jump flag. The SMOOTH verdict excludes a stagewise share of 20%
  or more, at component grain, on the latent state. It says nothing below 20%, and nothing at item grain.

## (a)

Not a computational question. One point bears on it: the simulator's chunk route (abrupt strategy change at constant
theta/L) was excluded from the self-check because P10 is held out. So "the model is smooth" is proved for the theta/L
route only. Candidate 4 (chunking) may already be stagewise *in the model*, untested. That should be stated wherever
SMOOTH is quoted.

## (b) The XES3G5M test at its density

**Density.** 5,492,238 attempts over 18,066 learners is about 304 per learner, across 866 KCs (C29). The per
learner x KC count is NOT COUNTED. If a learner touches 20-40 KCs, the mean series is about 8-15 attempts, with a long
tail. The rest of this section is read at n = 6-40.

**Probe.** Three classes, each a Bernoulli series of n trials. STEP goes from p .35 to .85 at a random trial.
SMOOTH is logit-linear from .35 to .85. R is a smooth latent read through a steep threshold (KN_K 12, as the world's
known state). An optional per-trial item difficulty has SD 0.8 logits, since KC series mix different questions.

| n | item SD | BIC prefers step: STEP / SMOOTH / R | Suppes-Ginsberg trend (p < .05): STEP / SMOOTH / R |
|---|---|---|---|
| 6 | 0 | .59 / .52 / .57 | .00 / .01 / .00 (usable in 30-36%) |
| 10 | 0 | .59 / .51 / .54 | .08 / .09 / .13 |
| 20 | 0 | .59 / .43 / .47 | .26 / .29 / .28 |
| 40 | 0 | .65 / .43 / .46 | .49 / .48 / .61 |
| 20 | 0.8 | .54 / .49 / .47 | .21 / .24 / .27 |
| 40 | 0.8 | .59 / .37 / .46 | .45 / .45 / .54 |

Findings:
1. **The Suppes-Ginsberg test does not discriminate at slip rate .15.** It finds a pre-criterion trend as often in
   STEP series as in SMOOTH ones (.49 against .48 at n 40). The reason is arithmetic. After a step to p .85, errors
   still occur, so the *last* error usually falls after the step, and the "pre-criterion" segment contains the step
   itself. The test assumes errorless performance after learning, which is all-or-none with no slips. With
   post-step p .98 (variant at the foot of `series_floor.txt`), STEP .11 against SMOOTH .22 at n 20: better, still
   weak per series. Suppes & Ginsberg pooled pre-criterion trials across many series. A per-series use is the wrong
   unit.
2. **Per-series model comparison is near chance below n 20.** BIC prefers the step model in .59 of STEP series and
   .51 of SMOOTH series at n 10. A per-series label carries almost no information. Only the population share is
   estimable.
3. **The population share depends on which smooth null is used.** At item SD 0.8 and n 20, STEP .54, SMOOTH .49, R
   .47. The gap between null classes (.02-.08) is the same size as the STEP-versus-R gap (.05-.13). A share estimate
   is therefore interpretable only against a null whose shape is matched to the data. The self-check took the most
   extreme null as its threshold (A2.1), and the same rule applies here.
4. **Item difficulty mixing shrinks the gaps at short lengths.** The STEP-SMOOTH gap at n 20 falls from .16 to .05
   with item SD 0.8. At n 40 it holds at .22, and STEP-R falls from .19 to .13. KC series of different questions need a difficulty offset per question. It must be estimated out of
   sample (other learners), or the step model fits the hardest question's position.

**What would make it mislead (computational).**
- The last error as the alignment point builds a step into the backward curve: after it, accuracy is 1 by
  construction.
- A change-point search maximised over tau inflates the step model's likelihood. BIC's 3 parameters undercount a
  searched tau. The floor must calibrate the threshold, not BIC.
- 64% of attempts share a timestamp (C29). If shared-timestamp rows are a batch answered without feedback, their
  order is arbitrary, and a step can be moved or created by the order the ingest chose. attempts.tsv is our
  reconstruction, from data the README says were extended and truncated. data-sources.json still calls its generator
  uncommitted, but `data/ingest/xes3g5m/flatten.py` is committed. It writes rows in the release's sequence order
  (question_level files, train_valid then test), with no sort by timestamp, and keeps a repeated (uid, question,
  timestamp) once. So the order inside a shared timestamp is whatever the release's sequence order is. That order is
  undocumented, and it is the order a change-point test would read.
- Multi-KC questions (1.17 KCs per item, overlap atlas) put the same response in two KC series. Two series then share
  a step.

**GO-WITH-CHANGES:**
1. Count first: the distribution of learner x KC series length, and of pre-criterion length. Positivity is the gate,
   and the floor is run at that distribution.
2. Replace per-series Suppes-Ginsberg with the pooled version: pre-criterion stationarity of the backward curve
   across many series, with the criterion defined as the last error followed by k correct (k from the floor). Include
   slip rates of .05-.20 in the floor's STEP class.
3. Report the population share of step-preferring series against matched SMOOTH, R and H nulls. The threshold comes
   from the most extreme null. Do not use BIC's nominal penalty.
4. Collapse shared-timestamp batches to one occasion (or permute within the batch, 200 times, and report the spread).
5. Use cross-fitted question difficulty offsets.
6. Treat multi-KC responses once: assign each to one KC, or cluster the inference by question.

## (c)

A stage rival is worth building now as a **generator** for the floor. The XES3G5M floor needs a STEP class with
slips, item mixing and series lengths matched to the corpus, and that generator *is* the minimal rival. It should
not go into world.py until a corpus shows a step share above the floor, or until P10 is unsealed. The discriminating
statistic at corpus density is the pooled share (finding 3). The P10 harness statistics (10-day after-minus-before,
ratio of between-day variances) are computed on latent chunk formation, which the corpus does not record. They cannot
be computed on XES3G5M as defined.

## Findings to check

1. The Suppes-Ginsberg per-series trend test fires equally on STEP and SMOOTH at slip .15 (.49 / .48, n 40). Check:
   rerun `probe/series_floor.py` with another seed and 2,000 series per cell.
2. Per-series BIC labels are near chance below n 20. Check: same probe, ROC per class pair.
3. The XES3G5M learner x KC length distribution is unknown. Check: count it (C29 marks it NOT COUNTED).
4. The row order inside a shared timestamp in attempts.tsv is the release's sequence order, unsorted (flatten.py,
   read). Check: whether the release documents that order. Also correct data-sources.json, which still calls the
   generator uncommitted.
5. diverge_obs "seeds_firing 1" while unused. Check: README wording.

## Where I may be wrong

- The probe is crude: grid-search logistic, mean-based step levels, one step size (.35 to .85). A properly fitted
  HMM with guess and slip (BKT) against AFM may separate better. The literature (Gong et al. 2010; Pelánek 2017) says
  their predictive fits are comparable, which argues it does not by much.
- XES3G5M series may be much longer than I guess, if learners stay on few KCs.
