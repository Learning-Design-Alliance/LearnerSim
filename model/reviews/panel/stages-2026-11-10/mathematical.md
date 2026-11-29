# Stages panel: mathematical lens

*2026-11-10. One of seven independent reviews. **Written by a non-Claude model** (PROCESS 47): asked for `openai/gpt-6-sol` (adversary.py's default), served `openai/gpt-6-sol` by Azure, generation `gen-1794354753-CMf2dGthUM7bE0qXKYnW`, through `shared/llm.py` (provider pinned per PROVIDER, zero data retention), seed 0, temperature 0.3, max_tokens 12000; 37754 prompt and 2265 completion tokens; finish `stop`. Prompt built by `probe/run_lens.py mathematical` (sha256 4201bd583cea63b9…): the lens brief (the structure (state space, dynamics, readout, identifiability) a stage model would add), the questions (a)-(c), David's five candidates, and these texts pasted in full: README "Phase self-check", phase_selfcheck.py's docstring, RESULT.json condensed (`probe/result_condensed.txt`), out/audit/cusp-literature-2026-11-10.md, data/ATLAS.md C29, reviews/2026-11-10-p10-source-search.yaml. Read level: those texts only (no primary papers, no code beyond the docstring, no corpus, nothing from, no held-out model value). Its text follows verbatim. Advisory: findings are checked before anything changes (LEDGER.md).*

## Reading

A stage model adds a state transition to the *dynamics*; a steep threshold applied to smoothly changing knowledge adds a transition only to the *readout*. Correctness alone can make these nearly indistinguishable. The simulator self-check establishes that its **measured latent paths** are smooth against its planted alternatives, not that real learners lack stages: all observed-score detectors failed their synthetic floors at a median **1.89 attempts per component per day** (`out/phase-selfcheck/RESULT.json`; `model/README.md`, “Phase self-check”).

## (a)

Of David’s five candidates, **whole-task/chunking development** is the strongest reason to allow an item-specific switch: a child might change strategy while component knowledge barely changes. **Single-skill growth** and bounded, rule-like **conception building** are plausible next cases; misconception *replacement* need not be abrupt, since intermediate or coexisting ideas are possible. A categorical **proficiency level** might summarise several skills without being a dynamical state itself. Evidence for a tipping state in school-maths **motivation** is weakest. These are priorities, not established stage rates: the graded review reports mixed evidence for children’s strategy shifts and school-maths concepts, and chiefly cross-sectional school-age motivation fits (`out/audit/cusp-literature-2026-11-10.md`, §§1–5).

For a learner \(i\) and KC \(k\), a minimal rival is \(z_{ikt}\in\{0,1\}\): a lesson- or practice-dependent hazard switches \(0\to1\), optionally with a separately specified forgetting hazard \(1\to0\). For item \(j\), let
\[
P(Y_{ijkt}=1\mid z_{ikt})=
\begin{cases}g_j,&z=0\\1-s_j,&z=1.\end{cases}
\]
Sharing item effects, guess/slip rates and hazard parameters across learners is essential. A cusp or bistable potential adds control-variable and switching parameters before there is evidence to estimate them; it is **not** the minimal rival. For chunking, \(z\) should instead index calculation versus retrieval, with item-level response time as a second readout.

## (b)

**XES3G5M is a density audit first, a model-comparison test second.** Its registry mean is 5,492,238 attempts / 18,066 learners ≈ **304 attempts per learner across 866 KCs**—not 304 per learner × KC. Per-KC counts have **not been counted**, **64% of rows share timestamps**, and there is **no RT** (`data/ATLAS.md`, C29). Thus even a well-fitting change point might locate a change only to a tied batch, or reflect which items were selected.

An illustrative Bernoulli calculation shows the scale required. With a *prespecified* transition, independent observations, and accuracy rising from .25 to .75, a two-sided 5% comparison with roughly 80% power needs about **12 trials on each side**: \((1.96+0.84)^2[2(.25)(.75)]/(.50)^2=11.76\). For .35 to .65 it needs about **40 on each side**. These are optimistic **plateau-versus-plateau** calculations, not power for an unknown change point against a fitted logistic curve. Searching for the transition, estimating item difficulty, adaptive censoring and dependence all cost information.

More fundamentally, if class R allows an arbitrarily steep correctness readout of a smooth latent, its trial probabilities can approach those of the two-state model as closely as desired. **No fixed short Bernoulli series identifies whether the step was in knowledge or its readout without restrictions or another measure.** Pre-last-error stationarity is useful as a prediction check, but choosing the *last error* using the outcomes can create the apparent boundary (`out/audit/cusp-literature-2026-11-10.md`, “The classic all-or-none test”).

**GO-WITH-CHANGES** for XES3G5M:

1. Count and publish ordered, untied attempts and gaps **per learner × KC**, including how many series have adequate observations on *both* sides of a candidate transition; specify how tied timestamps are handled.
2. Pre-register a common item-difficulty/selection model and comparable complexity penalties or held-out predictive scores. Include smooth curves with a **free, bounded slope**, not just one gradual logistic.
3. Run corpus-shaped floors **before interpretation**: planted steps at several sizes and locations; smooth heterogeneous learners; class R over a range of readout steepness; and the actual timestamp ties and stopping/selection rules.
4. Report stationarity and change-point results without aligning, selecting learners, or choosing windows on the same answers used for confirmation. Where possible, confirm a fitted transition on later, fixed-form items.

## (c)

Build the **small two-state rival now as a simulator and synthetic-floor instrument**, not as an asserted account of learners or a fully parameterised cusp. Keep its observation model matched to the smooth simulator, and allow switching at an item/strategy level rather than assuming one global proficiency switch. This makes it possible to ask which existing mean targets both models fit *and* which new distributional or trajectory targets separate them. Means alone cannot decide: asynchronous individual switches average into a smooth curve (`model/phase_selfcheck.py`, docstring).

The self-check’s discrimination is real but bounded: its pipeline labelled **20/20** planted step models STAGEWISE in each of two step classes and **20/20** models SMOOTH in each of five specified non-step classes. In the world runs, the latent jump share was **0–0.64%**, below the **11.006%** threshold, while middle-progress occupancy was about **28.4%**, above its **18.97%** inaccessibility threshold (`out/phase-selfcheck/RESULT.json`). Neither result tests an item-level strategy switch at constant theta/L; the registration expressly excludes the held-out chunk route. Item-level RT plus strategy evidence would be a better design for that rival. Treat existing P10 spurt and variance-ratio targets cautiously: the source search found no derivable empirical band for either, and their units or alignment differ from the empirical studies (`reviews/2026-11-10-p10-source-search.yaml`).

## Findings to check

1. **Usable XES3G5M series may be rare despite its size.** Tabulate untied learner × KC counts and pre/post counts under the pre-registered eligibility rule (`data/ATLAS.md`, C29).
2. **A correctness change point may not distinguish a latent switch from class R.** Compare held-out predictions across planted step and varied-steepness R floors *after* reproducing XES3G5M’s selection and ties.
3. **An item strategy switch may occur without a component-theta jump.** In a dataset with repeated same-item RT, compare joint accuracy/RT models against a smooth-speedup rival; XES3G5M cannot perform this check because it has no RT (`data/ATLAS.md`, C29).
4. **An aligned spurt need not be a discontinuity.** Repeat the jump analysis with transition locations selected on separate observations and include a rapidly accelerating smooth curve; the longitudinal conservation source itself did not exclude acceleration (`reviews/2026-11-10-p10-source-search.yaml`, P10_spurt).

## Where I may be wrong

The power calculation assumes independent Bernoulli answers and stable difficulty; actual practice could require substantially more trials—or a second readout could supply much more information. A genuinely sharp latent switch may also look continuous if observations miss its neighbourhood. Conversely, a useful stage model can predict behaviour without its states being uniquely identifiable as literal mental stages.
