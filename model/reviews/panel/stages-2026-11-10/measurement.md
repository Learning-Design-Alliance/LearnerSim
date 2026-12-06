# Stages panel: measurement lens

*2026-11-10. One of seven independent reviews. **Written by a non-Claude model** (PROCESS 47): asked for `openai/gpt-6-sol` (adversary.py's default), served `openai/gpt-6-sol` by Azure, generation `gen-1794354763-lBlqWopGyq1RElg8oTy0`, through `shared/llm.py` (provider pinned per PROVIDER, zero data retention), seed 0, temperature 0.3, max_tokens 12000; 37744 prompt and 2026 completion tokens; finish `stop`. Prompt built by `probe/run_lens.py measurement` (sha256 e9a88e72a6b4ecbd…): the lens brief (does each source measure what the harness or the proposed test computes), the questions (a)-(c), David's five candidates, and these texts pasted in full: README "Phase self-check", phase_selfcheck.py's docstring, RESULT.json condensed (`probe/result_condensed.txt`), out/audit/cusp-literature-2026-11-10.md, data/ATLAS.md C29, reviews/2026-11-10-p10-source-search.yaml. Read level: those texts only (no primary papers, no code beyond the docstring, no corpus, nothing from, no held-out model value). Its text follows verbatim. Advisory: findings are checked before anything changes (LEDGER.md).*

## Reading

“Smooth” is a well-supported verdict about the simulator’s **latent component paths**, not a finding that real children’s observed answers change smoothly. At the self-check’s matched density of **1.89 attempts per day per component**, every observed-score step detector failed its planted-step floor; the latent detector did have power for the steps it was designed to find (`out/phase-selfcheck/RESULT.json`; `model/README.md`, “Phase self-check”). The proposed corpus test must therefore establish its own unit, ordering, item comparability and detection floor before borrowing either verdict.

## (a)

1. **Conceptions and misconceptions:** Plausible for a bounded rule, but “replacement” is a different claim from an abrupt increase in correctness. On-age rational-number studies report intermediate concepts; a correct/incorrect KC series cannot establish that an old misconception disappeared without diagnostic choices (`out/audit/cusp-literature-2026-11-10.md`, §1).
2. **Growth and forgetting:** Plausible for acquiring a particular item or skill. A sudden correct response can instead be a threshold readout of gradual strength; savings on relearning is not cusp hysteresis (`out/audit/cusp-literature-2026-11-10.md`, §2).
3. **Motivation:** Possible in general, but XES3G5M correctness is not a direct engagement instrument. The cited school-age cusp evidence is cross-sectional, not observed within-child tipping (`out/audit/cusp-literature-2026-11-10.md`, §3).
4. **Whole-task and chunking:** A strong candidate for an **item-specific strategy or retrieval shift**, potentially at unchanged component proficiency. XES3G5M has no response time, so an accuracy-only KC test misses the distinctive RT-drop-at-stable-accuracy prediction (`data/ATLAS.md`, C29; `out/audit/cusp-literature-2026-11-10.md`, §4).
5. **Proficiency:** Rule-governed tasks make stages plausible, but a KC’s correctness series is not automatically an instrument for a child’s general expertise. The review grades school-maths evidence for such stages as mixed (`out/audit/cusp-literature-2026-11-10.md`, §5).

These are judgements about plausible *measurements*, not five established stage mechanisms.

## (b)

XES3G5M is a sensible **feasibility-first** dataset, not yet a qualified step test. Its registry counts **5,492,238 attempts, 18,066 learners and 866 KCs**—about **304 attempts per learner across KCs**, *not* 304 per learner–KC. The per-KC density has **not been counted**. Attempt order is verified, but **64% of rows share timestamps**, and there is no RT (`data/ATLAS.md`, C29). Neither a timestamp nor a KC label by itself guarantees a sequence of comparable, single-skill trials.

The proposed pre-last-error stationarity check concerns responses selected by their **last observed error**. Conditioning on that future event and on sufficient subsequent observations can manufacture a convincing “before/after”; the last error may also be the last *shown* item. A change-point fit will find changes in item difficulty, scaffolding or KC mixtures as readily as changes in learning. Conversely, a genuinely abrupt strategy change with stable accuracy will be invisible. The literature review identifies future-defined labels, alignment and adaptive truncation as specific hazards, not just generic cautions (`out/audit/cusp-literature-2026-11-10.md`, “Regression and selection artefacts”).

**GO-WITH-CHANGES** for a preregistered feasibility and, only if it passes, step-versus-gradual test:

1. **Audit the observation unit first.** Publish distributions of attempts and distinct occasions per learner–KC, gaps and follow-up after each candidate change; inspect how multi-KC questions are assigned. Distinguish true temporal order from arbitrary ordering inside shared timestamps, and rerun excluding or treating ties as simultaneous.
2. **Fix the scored outcome and item population.** Use first attempts or explicitly model retries, hints and repeated questions; compare like questions or adjust for question difficulty and exposure. A KC-level step must not be caused by a switch of items.
3. **Register eligibility and censoring before fitting.** Require measured pre- and post-periods and report how many learner–KCs survive. Check whether correctness predicts the next item, its difficulty, a KC’s disappearance, or series length; repeat on suitably comparable question and follow-up strata.
4. **Keep alignment outside the test statistic.** Test pre-last-error stationarity and independence against *the same last-error selection applied to simulated smooth series*. Estimate change points on one portion and assess predictions on later, untouched responses; do not call a selected before/after contrast independent evidence.
5. **Build floors in the corpus’s format.** Preserve its learner–KC counts, gaps, ties, question selection and scoring. Include planted steps of declared size and prevalence; gradual learners with heterogeneous rates and difficulties; and gradual latent strength with a threshold correctness readout. Set a minimum detectable effect and power requirement **before** interpreting a null. If step and threshold-readout models remain observationally indistinguishable, report behavioural steps, not latent stages.

The self-check’s **20/20** separation of each planted latent-step class from its synthetic smooth classes validates *that pipeline at its specified latent design*; it does not validate a binary-response test on this corpus. Its observed detectors had **zero power at a 50% stepwise share** for observed jump, bimodality and inaccessibility (`out/phase-selfcheck/RESULT.json`). XES3G5M may be better or worse: only its learner–KC-specific floor decides.

## (c)

**Do not build a full cusp simulator now.** First run the changed feasibility test, while specifying a small rival that can be simulated through the **same question schedule and observation rule** as `world.py`: a learner × component state with a hazard of one persistent acquisition step, a smooth-practice background, and an optional item-specific retrieval switch that can change RT without requiring a correctness jump. Fit and score the smooth and step rivals on held-out *future attempts*, with complexity accounted for; a fitted change point or smoother group mean alone discriminates neither.

Keep the targets separate. `P10_spurt` is currently a **10-day after-minus-before proportion-correct contrast aligned to a simulator-known formation day**. Its closest empirical source instead regresses six-item conservation scores over **11 sessions in seven months**, aligning children on a transition selected from their observed series; it prints **t = [sealed]** for the jump indicator but no jump-size interval. `P10_var_ratio` compares between-day accuracy variances, whereas its nearest empirical source counts inconsistent solutions on four repeated item pairs within a session and tests a quadratic trend, **F(1, 347) = 9.04**. Neither source supplies a defensible numerical band for its harness statistic (`reviews/2026-11-10-p10-source-search.yaml`, both targets). Do not use either apparent target match or miss to choose the rival. An item-level RT-and-strategy design, or a controlled repeated-item panel, would better discriminate a chunk switch from smooth proficiency; a direction-manipulated task is needed for hysteresis.

## Findings to check

1. **Density is sufficient for the declared effect:** count distinct ordered occasions and usable pre/post responses per learner–KC, then report the eligible share and planted-step power (`data/ATLAS.md`, C29).
2. **Ties do not create steps:** compare results under justified within-tie handling and after excluding tied occasions; document what the timestamps mean (`data/ATLAS.md`, C29).
3. **Selection does not create steps:** simulate and audit question difficulty, multi-KC assignment, retries and mastery-related stopping, applying the identical last-error and change-point procedures (`out/audit/cusp-literature-2026-11-10.md`, “Regression and selection artefacts”).
4. **A latent step is identifiable:** test step and smooth-threshold readouts on held-out responses with the corpus-shaped floor; if they cannot be separated, narrow the claim to observed behaviour (`model/README.md`, “Phase self-check”).
5. **P10 is not treated as calibration:** compare each harness estimator, unit and alignment directly with its empirical source before using it to score either model (`reviews/2026-11-10-p10-source-search.yaml`).

## Where I may be wrong

A concentration of many well-spaced, comparable attempts within a small subset of learner–KCs could make XES3G5M decisive despite its low registry-wide average; that distribution has not been counted. An abrupt change in answers to carefully matched items might also be informative without RT, though it would still not by itself distinguish an abrupt latent state from a smooth state read through a threshold.
