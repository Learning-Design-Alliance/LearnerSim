# Stages panel: philosophical lens

*2026-11-10. One of seven independent reviews. **Written by a non-Claude model** (PROCESS 47): asked for `openai/gpt-6-sol` (adversary.py's default), served `openai/gpt-6-sol` by Azure, generation `gen-1794354758-XoWBUU0NjyTbMQ36K7Nb`, through `shared/llm.py` (provider pinned per PROVIDER, zero data retention), seed 0, temperature 0.3, max_tokens 12000; 37721 prompt and 1812 completion tokens; finish `stop`. Prompt built by `probe/run_lens.py philosophical` (sha256 8c4389510ac34d87…): the lens brief (ontology (what the model says exists) and epistemology (what each measurement can tell)), the questions (a)-(c), David's five candidates, and these texts pasted in full: README "Phase self-check", phase_selfcheck.py's docstring, RESULT.json condensed (`probe/result_condensed.txt`), out/audit/cusp-literature-2026-11-10.md, data/ATLAS.md C29, reviews/2026-11-10-p10-source-search.yaml. Read level: those texts only (no primary papers, no code beyond the docstring, no corpus, nothing from, no held-out model value). Its text follows verbatim. Advisory: findings are checked before anything changes (LEDGER.md).*

## Reading

“Stage” can name a discrete learning mechanism, a useful description of behaviour, or a threshold in a test; those are different claims. The self-check establishes that **this simulator’s followed component states** are smooth under its tested schedule, not that real learners are smooth—or that an abrupt strategy change cannot occur at unchanged component strength. At matched noise, its pipeline labelled all 20 planted-step models in each of two classes STAGEWISE, but every observed-score detector failed its floor at about 1.9 attempts per day per component (`model/README.md`, “Phase self-check”; `out/phase-selfcheck/RESULT.json`).

## (a)

1. **Conceptions and misconceptions:** A rule used on a particular task might switch abruptly; wholesale *replacement* is less plausible. On-age rational-number studies report intermediate concepts, while balance-scale evidence concerns a bounded rule task, not replacement across contexts (`out/audit/cusp-literature-2026-11-10.md`, §§1, 5).
2. **Growth and forgetting:** An item’s correct/incorrect responses may look all-or-none while memory strength grows or decays continuously. Relearning savings alone is path dependence, not cusp hysteresis (`out/audit/cusp-literature-2026-11-10.md`, §2).
3. **Motivation:** Tipping is conceivable, but the cited school-age cusp results are cross-sectional fits, not observed within-child jumps or manipulated hysteresis (`out/audit/cusp-literature-2026-11-10.md`, §3).
4. **Whole-task learning and chunking:** This is the strongest candidate for a *local*, item-and-strategy-specific switch, potentially visible in response time at stable accuracy. Adult item-level evidence is stronger than evidence specifically for ages 8–11 (`out/audit/cusp-literature-2026-11-10.md`, §4).
5. **Proficiency or expertise:** A level may be a practical summary without being a discrete property of a child. Evidence from bounded conservation and analogy tasks does not establish a general maths-proficiency stage (`out/audit/cusp-literature-2026-11-10.md`, §5).

In my view, the primary unit is **learner × task × context × occasion**. A child can use a new strategy on one item and an old one on another without occupying a contradictory global “stage.”

## (b)

XES3G5M is worth a **feasibility-gated test**, not yet a decisive test of latent stages. Its approximately 5,492,238 attempts amount to about 304 per learner *across 866 KCs*: per-learner × KC density has **not been counted**. Further, 64% of records share timestamps and the dataset has no RT (`data/ATLAS.md`, C29). The large total therefore cannot substitute for ordered, repeated observations of the same learner and skill.

Pre-criterion stationarity asks whether responses trend before a retrospectively identified last error; selecting that error can itself shape the apparent curve. A change point can describe a steep smooth rise, and a thresholded smooth strength can produce the same correctness sequence as a discrete state. If the two models make indistinguishable predictions for every measured item and history in this design, calling one a “true stage” adds an untested ontological claim. Conversely, a cusp claim requires more than a good step fit: it predicts features such as path dependence under a **manipulated control variable**. The self-check explicitly treats its summer/relearning comparison as confounded path dependence, not hysteresis (`model/phase_selfcheck.py`, amendments A1.7 and A2.4).

The synthetic floor should establish what this *instrument and sampling process* can distinguish. It cannot by itself establish what exists in children. The historical spurt evidence is especially cautionary: 24 of 31 transitional children showed an increase between sessions roughly three weeks apart, but the source says this does not exclude continuous acceleration; transition points were selected from the same series (`reviews/2026-11-10-p10-source-search.yaml`, `P10_spurt`). I would not use that result as a calibrated magnitude target for XES3G5M.

**GO-WITH-CHANGES:**

1. **Count first:** publish the learner × KC series-length and spacing distributions, the number of independently ordered opportunities, and pre/post-transition coverage. Set the minimum eligible series and synthetic-power criterion *before* fitting real outcomes; stop if the criterion fails.
2. Fit item difficulty, changing context and adaptive presentation alongside learning. Hold out subsequent attempts when locating a change point; do not align and test on the same answers.
3. Compare predictive performance for a discrete step, smooth learning with a linear readout, and smooth learning with a steep threshold readout. Plant all three into data with XES3G5M’s observed spacing, ties and selection.
4. Report separately what is identified: a behavioural change point, a threshold-shaped readout, or evidence favouring a latent-state account. Do not infer cusp hysteresis or an abrupt strategy switch from correctness alone.

## (c)

**Build a minimal, isolated stage rival now, but do not install a general cusp mechanism or tune it to held-out targets.** Let a learner × component have an unobserved, persistent binary acquisition state, with an instruction- or practice-dependent transition probability and an explicit guess/slip readout. Keep item difficulty, practice schedule and the smooth model’s observation process comparable. This commits the programme to a *testable alternative description*, not to the claim that every child has one global developmental level. Include a smooth-strength/threshold-readout rival alongside it; otherwise the binary model may win by capturing the instrument’s threshold rather than learning’s dynamics.

Aggregate means will not discriminate these rivals. Dense correctness series could test sustained individual changes against gradual predictions; repeated same-item RT and strategy evidence would better test chunking at stable accuracy. A designed increase-then-decrease in a relevant task cue, with order randomised, would address hysteresis more directly. Existing P10 spurt and variance-ratio targets should not decide the contest: the spurt source lacks a printed jump-size interval and differs from the harness’s unit and timing; the variance source measures inconsistency, **not** the harness’s variance ratio (`reviews/2026-11-10-p10-source-search.yaml`, `P10_spurt`, `P10_var_ratio`).

## Findings to check

1. **XES3G5M may be too sparse at the relevant unit.** Count eligible learner × KC series after timestamp ties, item-difficulty coverage and post-change follow-up; run the registered planted-data floor (`data/ATLAS.md`, C29).
2. **A detected step may be a readout effect.** Test whether the smooth-latent threshold model predicts held-out answers as well as the discrete rival under identical item and selection assumptions (`model/phase_selfcheck.py`, class R).
3. **Chunking could change without a component-state jump.** Seek repeated-item RT and strategy observations; test for an RT shift while accuracy remains stable. The component-only self-check does not test that route (`model/phase_selfcheck.py`, amendment A2).
4. **Existing P10 evidence does not calibrate a cusp target.** Verify the source-to-harness units, alignment and available intervals before using either target to choose a mechanism (`reviews/2026-11-10-p10-source-search.yaml`).

## Where I may be wrong

I may set too high a bar by reserving “stage” for a latent mechanism: a stable, abrupt behavioural rule change could be exactly the level of description the simulator needs. Equally, a binary rival may earn its keep as a predictive approximation even when no available instrument can decide its ontology.
