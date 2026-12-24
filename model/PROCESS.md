# How the model is improved

The loop that takes a gap in the whole-learner model to an adopted (or rejected) change. Each stage
has an exit test; nothing moves on until it passes. Written after 31 October 2026, when five drafts
in a row were blocked by review for errors the earlier stages should have caught. The lessons from
that day are cited by version.

```
find → diagnose → literature → hypothesis → pre-checks → draft → review → implement → calibrate → test → adopt? → write up → retrospective
                                     ↑                                    |
                                     └──────────── blocked ───────────────┘
```

## Continuous running

The loop runs without prompting. David checks in on progress and discusses structural and hypothesis
questions; he is not the scheduler.
- **The queue.** `a working note not in this repository` holds what is in flight, what is next, what is parked, and questions for
  David. Every wake starts by reading it and ends by updating it (commit and push).
- **The heartbeat.** A scheduled task wakes the session every hour with "continue the loop". The
  longest a stall can last is an hour.
- **End-of-turn rule.** A turn ends only when one of these holds: compute is running as a tracked
  background task (it wakes the session when it ends), a worker poll is running the same way, or the
  heartbeat is the next wake and the queue says why nothing is running. "Waiting for David" is never
  the reason, except for a decision only he can make; then other queue items go on meanwhile.
- **Phase transitions are code.** Merge, report and the next design are scripts (`shard.py`,
  `history.py`), so a wake does them in one step rather than reconstructing them.
- **Messages to David** carry a result, a blocker, or a question for him. Routine progress goes in
  the queue.

## One rule in one place

A behaviour the model has in several places is written once and called (CLAUDE.md: "enforce a rule in one
place"). How an item's format turns knowing into an observed answer was written four times (practice, tests,
single answers, rich tasks); one copy gave constructed response the multiple-choice guessing floor, and
another left out recognition. A component that several paths use gets one function or class, and checks.py
fails if a copy reappears.

## Ground rules

- Register before running. A result is recorded before the next change.
- Raw data never enters the repository. Nothing from embargoed releases is read or quoted.
- **Seeds.**
  - Seed 0 is for exploration and calibration.
  - Seeds 1–4 are for tests, unless a registration says otherwise and gives a reason.
  - A statistic looked at on a seed is never tested on that seed.
- A change goes in behind a switch that defaults off. With the switch off, outputs are identical
  (`checks.py`).
- Every number carried into a band comes from a verified source. Unverified numbers are marked.

## System problems get system diagnosis

When failures compete (fixing one breaks another across every setting tried), the model has a
constraint that reality does not: a missing dimension, not a wrong number. Tuning and one-mechanism
fixes go in circles there. Earlier breakthroughs each added a dimension that broke such a constraint:
hyperedges (composite skills), multidimensional ability, mutualism, the persistent recall state.
0. **Check the measurement first.** Two statistics computed from the same counts can be tied by
   arithmetic. On 31 October, M4's reciprocity and downhill share sat on the line downhill =
   1 − reciprocity/2 in all 360 runs (r = −.98), because one help event made a tie: the "clash" with
   M1 was the harness. Across runs, look for an exact functional relation between clashing statistics
   before reading anything into the clash. Then check every target against the current list
   (`targets.py`), not the band first registered.
1. **Find the constraint.** From the emulators, the Jacobian of the statistics with respect to the
   constants, over the compatible region. Its singular values give the model's effective number of
   independent outputs. The part of the target that lies outside the span of the leading singular vectors
   is what no tuning reaches; the statistics loading on it name the missing degree of freedom
   (sloppy-model analysis: Transtrum, Machta & Sethna 2015).
2. **Find the bottleneck.** Which state variables or parameters the clashing statistics both flow through
   (shared code path, joint ablation).
3. **Draw from the structure catalogue**, each with the kind of constraint it breaks:
   - heterogeneity and mixtures (latent classes, attractor basins): population statistics that one
     learner type forces together;
   - multilayer networks and hyperedges: tie types or group interactions one network forces together;
   - separate time scales: a single rate serving a fast and a slow statistic;
   - nonlinearity, thresholds, multiple equilibria (mutualism, bistability): effects of different sign
     in different ranges;
   - nonparametric links: a functional form (the logistic, a linear sum) that fixes how two statistics
     trade;
   - context-dependent measurement, including quantum-like probability (non-commuting questions,
     order and interference effects): only where a target violates a classical bound such as the law of
     total probability; otherwise a classical context variable is the simpler candidate.
4. **Screen** each candidate as a switch in the wind tunnel, with its new parameters added to a history-
   matching round. It earns a registration only if the constrained direction becomes reachable.

### Five lenses on a stuck problem

A failure that survives the target check and a history round is read through five lenses, each
independently (a reviewer per lens, then one synthesis; `reviews/panel/`):
- **Computational:** a bug, a calculation, an arithmetic tie between statistics, a saturating clip.
- **Conceptual:** what the literature says links or separates the phenomena in real learners.
- **Theoretical:** every explanation still standing, including ones not yet falsifiable, each with
  the experiment or data that would falsify it.
- **Mathematical:** the structure (catalogue above) that would add the missing direction.
- **Philosophical:** the model's ontology (what exists: one scalar level, or several quantities, or a
  relation of learner, context and task) and epistemology (what each measurement can tell).
- **Measurement:** does each target's source measure what the harness computes (estimator, population,
  timing, format, scoring, instrument)? So far the most productive lens: it settled all six "structural"
  candidates.
- **Data (when a dataset fits):** which open or licensed dataset could falsify each candidate explanation,
  and the pre-registered analysis with a synthetic floor (`DATASETS.md`; `eedi_consensus.py` is the template).
- **Practice (when classroom reality is in question):** what a teacher or tutor would say happens; a
  cognitive task analysis interview with a practitioner (the cta-interview skill) supplies it.
A panel is costly: it is for a clash that has survived the cheaper steps, not a first resort. The ledger
(`reviews/panel/LEDGER.md`) records which lens produced each decisive finding, so the panel's make-up can
follow the evidence.

### Latent drivers not yet named

The literature need not contain the missing variable. A candidate can be found and then named:
1. **Open a flexible slot** where the clash meets (a decision or update in `world.py`): a learner-level
   latent trait with free loadings on the processes involved, or a small flexible function (spline or
   tiny neural net) of the state available there (universal differential equations: Rackauckas et al.
   2020).
2. **Fit it** with a history round on the training patterns, leaving others held out; count its
   degrees of freedom against the patterns it must explain.
3. **Read it**: sparse or symbolic regression of the fitted function on its inputs (Brunton, Proctor &
   Kutz 2016), or the loadings of the latent trait, gives a compact form.
4. **Name it** as a candidate construct with a definition, search the literature for it under other
   names, and register it as an ordinary mechanism with tests on the held-out patterns.
A slot that fits only by memorising (no held-out gain, or a form too complex to name) is rejected.

## 1. Find a problem

Sources, in order of value:
1. **Out-of-reach patterns** (`out/consolidate/DIAGNOSTICITY.md`): ones that fail whatever is
   removed. They mark something missing.
2. **Anomalies in exploration**: a statistic with the wrong sign or order. For example, a correct
   answer reproduced less often than a misconception answer (the confidence exploration).
3. **Patterns failing on most seeds**, by distance from their band (`OUT-OF-REACH.md`).
4. **Specification errors** found by review, or by a source read later.
5. Questions from people using the model.

**Prioritise** by:
- how many failing patterns one cause could explain;
- how diagnostic those patterns are (a pattern that passes whatever is removed is weak evidence for
  any fix);
- the cost in runs.

**Exit:** a named gap, with the patterns it touches and where each sits against its band.

**Scope of learners (David, 2026-10-31).** The model is for K–12, higher education, TVET and workforce/adult
learning, not K–12 alone. Every literature strand and mechanism design covers those settings, reports evidence
per setting where it differs, and says where a setting has no evidence. Mechanisms are parameterised by setting
(queue S0), not built for school and patched later.

## 2. Diagnose

- Read the mechanism's code, not its docstring.
- **Do the algebra.** Write the rule's fixed point or expectation, and predict which way each statistic
  moves under the proposed change.
  - v7t: the draft assumed lowering one correlation would raise another. The self-concept rule's fixed
    point says the opposite. Two lines of algebra would have shown it.
- Check whether the statistic can move at all: is it sensitive to anything in the ablation table?
- **Look for one cause behind several failures.**
  - Fresh noise in every attempt explained the judgement-of-learning failures (v7p–v7p4).
  - It also explains the confidence failure (v7u exploration).
  - One structural fix then targets both.
- **When the algebra is unclear, explore on seed 0:** a labelled, committed script (for example
  `explore_confidence.py`) that computes the candidate statistics on the real model. Exploration
  beats toy calculations when they disagree with each other.
- **Exploration spends statistics.** Choosing a structure because it fits some statistics on seed 0
  makes those statistics fit targets. Re-running them on seeds 1–4 only shows the fit is stable.
  The tests of that structure must be *other* predictions it makes, which the exploration did not
  look at. Name them before exploring, and keep them out of the exploration script.

**Exit:** a cause statement that predicts the direction of change for every statistic involved.

## 3. Literature

- **Brief a strand** (`a literature note*.md`) in K8's format:
  - numbered sections, each ending in a verdict;
  - a proposed mechanism;
  - a patterns table (statistic, target, source);
  - an "Unverified" list.
- **Ask for numbers, verified against the source.** Ask also for tests that a calibration of the
  mechanism *cannot* reach, such as K14's near/far comparison patterns.
- **Before using a number**, check it is in the strand's verified set, and that the source's
  *design* (task, condition, measure, population, statistic) is what the model will run.
  - v7q's learner-control target came from fixed-sequence programs, and the model compared against
    retrieval practice.
  - ST1's source used flashcards, and the model mostly reread.
  - Möller's cross paths were swapped in the v7t2 draft.
- Record errors found in the learning wiki, and retractions (Ariely & Wertenbroch 2002, retracted
  2026).
- **Articles David supplies** (David, 2 Nov). When a paper is needed and not reachable, ask David for it, giving the full
  reference with DOI; he can reach sites the session cannot, and an academic library if it matters. When he supplies one:
  (1) the main session reads it and records its numbers in the strand that needed it (read level FULL, numbers as printed);
  (2) the wiki ingest is handled by David's wiki session ("Learning wiki building"; David, 2 Nov), not this one: David
  gives it the file, and it ingests through the wiki's own procedure. the session's article-ingest settings (not in this repository) stays as the
  procedure if this session must do it. David's agents may merge ingest PRs once `validate` passes. The wiki gets the article, never the model: nothing from this repository enters it. PDFs are never
  committed to either repository.

**Exit:** a strand committed, with each target's design described.

## 4. Hypothesis

- **Prefer a structural change to a parameter.** Tuning a number to a band is calibration and tests
  nothing.
- One change per version. State what it must move, what it must not, and the rivals.
- **Count degrees of freedom.** With f fitted parameters and t target statistics, only t − f
  statistics can be tests. Check they are not implied by the fitted ones.
  - v7t2: two free quantities against P2's two correlations left nothing to test. P2 became a
    calibration target.

**Exit:** a mechanism, its fitted parameters and their targets, and its tests, each a statistic
the fit does not determine.

## 5. Pre-checks (before any draft goes to review)

1. **Null first.** Compute every proposed test on the current model, or on the null setting of the
   new mechanism (seed 0, or existing base outputs). A test counts only if the null fails it.
   - v7u: today's confidence already passed two of its tests.
2. **Algebra, in the target's metric.** For each test, show it does not follow from the calibration or
   from the construction. Map parameters to targets through the statistic as the source computes it
   (a regression on noisy scores, an observed correlation), not through the rule's internal weights.
   Where that mapping is unclear, explore on seed 0 first.
   - S2: overconfidence measured as judgement − p must correlate negatively with recall.
3. **Exact restatement.** Any reused code path is called, not paraphrased, or its paraphrase is
   checked numerically against the original.
   - v7u2's answer process routed slips differently from `answer_kind`.
4. **Design match.** Harness against source: trial type, comparison condition, timing, format,
   denominator, population.
5. **Pattern bookkeeping.**
   - Each pattern ID is counted once, from its latest version.
   - Pass rules over seeds are explicit.
   - Excluded patterns are listed by name.
   - Decision rules are sign tests or margins, not raw counts.
6. **Joint feasibility of bands.** Statistics computed from the same counts (shares of one partition, a
   ratio and its parts) can have bands that no outcome meets together. Write the identity that links them and
   check the bands against it.
   - PS1 and PS2: quit + mastered + wheel-spinning = 1 made their three bands nearly infeasible together.
7. **Bounds.** Every fitted parameter has a range. A failure rule says what happens if the target
   cannot be reached, and the range excludes degenerate regimes.
   - v7s: study gains ≥ 1 filled every store.

**Exit:** each pre-check written into the draft.

## 6. Draft

Start from `reviews/TEMPLATE-registration.md`. The registration states:
- the problem, with base values against bands;
- the change, and the switch;
- the fitted parameters, ranges, targets, procedure and failure rule;
- the tests: statistic, design, band, source, seeds and pass rule;
- the null and its results;
- the adoption rule and the no-harm rule;
- what is reported but not counted;
- known biases.

## 7. Independent review

- A fresh reviewer gets `reviews/REVIEWER-BRIEF.md`, filled in, with the draft, the cited strands and
  the code. It gets **no** results, no
  `out/`, no README or PREREGISTRATION, and no git history.
- It reports findings as blocking, major or minor, with fixes.
- **Blocking findings are fixed before any run. Major ones are fixed or answered in the registration.**
- The review and the draft are saved under `reviews/`. A withdrawn draft is recorded in
  PREREGISTRATION with its reason.
- Trial: blind on four past registrations, the reviewer found 3 of the 4 errors found after their
  runs, plus two near-tautological "passes".

**Exit:** a review with no unresolved blocking finding.

## 8. Implement

- The change goes behind a switch; with the switch off, outputs are identical.
- New random draws come from their own streams, so the main stream and the pairing across arms are
  kept.
- `checks.py`:
  - switch-off regression;
  - bounds;
  - every ablation imports;
  - a lemma for any algebraic claim the registration relies on.
- Guards are added where a harness can be empty under an ablation. Two crashed in the consolidation
  pass.
- **Freeze the code while a batch runs.** Each run reads world.py, patterns.py, response.py and targets.py
  when it starts, so an edit during a batch gives seeds with different statistics. Batch every pending
  harness change before a re-baseline; work on new code in a separate file or a worktree until the batch
  ends. (Two re-baseline restarts on 2026-10-31.) Stop a batch by explicit PIDs, never `pkill -f` or a
  `pgrep -f` pattern that the stopping shell's own command line also matches.

## 9. Calibrate, then test

- Calibrate on seed 0 by the registered procedure. Record the fitted values before any test runs.
- Test on the registered seeds, with the null on the same seeds where the registration needs it.
- Score with the standing scorer: `score_<version>.py` is the registration's spec over `score.py` (the template's
  slots map onto it), committed before any test-seed run. It writes `out/<version>-RESULT.md` with the standard
  harm table for every arm, and a JSON summary; `python3 score.py --selftest` must pass.
- **GO, and the GO margin (4 Nov 2026; the first process retro).** A calibration pass on spent seeds (rig 3) or at
  full size before a registration declares **GO** only when the registration's scorer, run on spent seeds, would adopt
  (calibration replicated, counted tests pass, no credited harm) **and every counted row (each calibration row, each
  counted test in its own band or sign) has its pooled mean at least one between-seed SD inside every finite edge of
  its band.** Only a GO passes a candidate to registration. A pass with a row inside its band but nearer than one SD to
  an edge reads **"GO (advisory: rows at the edge: ...)"**: the row is named, and the candidate is not registered on it
  (redesign, refit or more spent seeds first). A pass that fails reads NO-GO. The rule lives in `score.py`
  (`GO_MARGIN_SD`, `edge_rows`, `go_verdict`; `Spec.spent_screen`), and `python3 score.py --go score_<version>
  [--seeds 0,1,2,3,4]` runs it, refusing any seed outside the spent set. Why: the spent-seed GO held at the counted
  registration 1 time in 7, and each of the six failures was one row at its band edge (AT4, AT5, G2, TE1 at .045
  against .05). The threshold is calibration (PLAYBOOK §11.3).
- **A GO pass starts with the cheap-evidence pre-check and runs seed by seed (PROCESS 34; 5 Nov 2026).** Its first
  step is `precheck.py` (or `score.py --go`, which runs it): the gated rows the candidate's switches cannot reach (the
  mechanism graph's cones, `precheck.py` docstring) are read from existing base runs on the same spent seeds, and if one
  already fails its gate (out of band, or inside nearer than the margin) the pass is **SKIP**ped, no run starts, and the
  miss goes to triage; `--force-reason "<text>"` (job: `FORCE_REASON=`) runs it anyway and is logged. Then the seeds run
  one at a time, and after each `score.py --go <scorer> --sequential` applies the **stopping rule** (as tuned by):
  the pass stops **NO-GO-EARLY** when, on at least 3 seeds, some gated row's pooled mean is more than 3 SDs outside its
  band, or on 2 seeds more than 5; the SD is the row's historical between-seed SD from spent-seed base runs (pooled, one
  run per seed, at least 10 seeds where available; a row no base run carries uses the SD of the seeds so far and never
  stops on 2 seeds); or when a counted band test already has more seeds out of band than its k-of-n rule can spare
  (exact, no SD); or when, on at least 3 seeds, every row is decided under the margin rule and one is decided out of band
  or at the edge. **BASE-FAIL:** a gated row the candidate can reach that already fails its gate in base runs,
  with no fix aimed at it declared in the scorer (`CANDIDATE_FIXES`), needs a written run reason (`--run-reason`, job
  `RUN_REASON=`), as an extreme prior does; on 4-5 Nov this would have asked for one before both passes.
  A row is decided when the remaining seeds, each within 3 SDs of its mean so far, could not carry its pooled mean
  across a band edge or a margin line. When every row is decided inside its margin the rows can no longer fail, but
  harm and the near-null and matched arms are still read on every planned seed, so the pass runs on; NO-GO-EARLY never
  stands in for a GO. The rule lives in `score.py` (`SEQ_STOP_SD`, `seq_state`, `go_cli`); `--replay [--job <name>]`
  applies it to a finished pass, with history taken from base runs written before the job. Replayed on the logged
  stage-A outputs of 4-5 Nov under: both passes still stop after 2 of 5 seeds, now on the exact counted rule
  (v8h: AT4_r and P8_pre_post out on both seeds, [sealed] of [sealed] core-hours; flight 1: IAFM_delta_positive and
  P8_pre_post_dis, [sealed] of [sealed]); the SD stop alone fires after 3 ([sealed] and [sealed] core-hours). The pre-check would have
  skipped neither (every gated row is reachable, and the IAFM rows have no cone yet). Why: on 2 seeds v8h's
  V8E_ach_to_value read 27 own-seed SDs outside its band (SD .001) and ended inside on 5. The thresholds (3 and 5 SDs,
  3 seeds, 10 historical seeds) are calibration (PLAYBOOK §11.3).
- **Background jobs.**
  - Capture the process ID at launch (`$!`) and wait on it. Never find it afterwards with
    `pgrep -f <name>`: a waiter's own command line matches its pattern (two waiters waited on
    themselves for two hours), and patterns containing braces fail to parse (a chained job started
    early).
  - Stop jobs by process ID too. `pkill -f <pattern>` also matches the shell running it and kills it
    (twice on 31 October).
  - Run a harness's null with the same harness version as the candidate; a statistic added later is
    missing from older null runs.

**Wind tunnel** (`windtunnel.py`, `out/WINDTUNNEL.md`). `OVERRIDE=N_LEARNERS=500` runs `patterns.py` in
under 2 minutes against about 4 on one free core. (The earlier "about 20" was four runs sharing four cores,
with a world copy since made cheap.) 132 of 225 statistics order the conditions as the full world does
(r ≥ .8, effects keep their sign), and only those may be screened at N = 500.
- Use it for exploration, sensitivity maps and screening many variants.
- Decide at full size: calibration targets, tests and no-harm.
- A statistic not on the safe list is screened only at full size.

**Parallel compute** (`shard.py`). A job list (one `patterns.py` line per run, as `sensitivity.py jobs`
prints) is split by line number. Each shard goes to its own cloud session. The session runs `shard.py`,
which skips runs whose output exists and pushes the output JSONs to `claude/<study>-shard-K` every 8 runs.
The coordinating session checks the count, then brings them into main. Workers change no code and read
nothing outside this directory.
- **What restarts the machine (diagnosed 2 November).** When this session is idle and no *tracked* background task
  is running, the container is reclaimed within minutes, killing every detached (`nohup`/`setsid`) process; the next
  event (heartbeat, message) starts a fresh machine (uptime 0). Evidence: study pc died 4 minutes after its 2-hour
  waiter ended (22:50 → 22:54), and 4 minutes after each of two relaunches whose turn ended with no tracked task
  (23:10 → 23:14; 00:09 → 00:13); study pb ran for hours while a tracked waiter was alive. Disk (13 GB free) and
  memory (15 GB free) were not the cause. **Rule:** run every long job as a tracked background task
  (`run_in_background`, maximum timeout) through a resume-safe script; when it hits the 2-hour limit, re-launch the
  same script at once (it skips finished runs). Never leave a long job running detached with nothing tracked.
  (A separate kind of restart — the agent process only — stops tracked tasks but not detached processes; and after
  any restart the proxy port changes, so processes started before it keep a stale HTTPS_PROXY: learning-wiki
  CLAUDE.md.)
- **Resume-safe jobs.** Container restarts can kill detached jobs (1 November: study pc's round 1 at 252/360). Every
  long job filters its job list through `a working note not in this repository` (skip runs whose output exists) and checks for its own
  intermediate files, so re-running it resumes; the hourly heartbeat re-launches it if nothing is running.
- Launch long jobs as tracked background tasks. A process started with `nohup … &` dies when an idle
  container is reclaimed: on 31 October that killed this session's own shard 20 minutes in.
- Before declaring a worker dead, read its session status and fetch its branch by name (a plain fetch
  of main does not show it). The same day, three workers that had finished were taken for dead and
  archived as they completed, and a fourth was archived mid-run; its share was rerun.

**History matching** (`history.py`, `out/HISTORY.md`). A Latin hypercube over the constants the
sensitivity map ranks highest, with an emulator per statistic. It asks whether any setting in the box
reaches a failing pattern while keeping the passing ones. A pattern no setting reaches is a
structural failure: the next step is a mechanism, not a constant.
- Wave 1 (31 October, 360 runs over 20 constants): 25 of 34 failing statistics had trusted emulators.
  Five are structural candidates (P8_pre_post, T1_pass_share, C4_top, M4_reciprocity, KPa_diff: no run in
  band). All nine statistics that no single constant moved ("nothing moves it" in the sensitivity map)
  reached their bands in 80–244 of the 360 runs. A one-at-a-time map misses joint effects: never call a
  pattern structural from it.

- Study `pb` (1 November, current base with PSTATE; wave 1's 20 constants): round 1 (360 runs) found 10 failing
  statistics jointly reachable with all 23 passing in 0.81% of the box; round 2 (240 runs inside it) failed the
  emulator gate (7 of 20 trusted): at one seed and N = 500, seed noise inside a narrow region is as large as the
  remaining signal. Single-seed "best runs" were then sent to full-size confirmation on five spent seeds.

**History matching protocol** (from 1 November, after study `pb`; applies to every wave from the next one):
1. **Split the targets first.** Before the wave's design, commit a split file (`HM_SPLIT`, JSON `{"test": [...]}`)
   naming the statistics held out as tests. `history.py` never targets them (not in implausibility, compatibility or
   refocus) and reports them as held out. Everything the wave targets is calibration; nothing gained by it is evidence.
   The split is fixed for the wave and is not changed after any of its runs is read.
2. **Several seeds per design point.** Refocus rounds (and any round inside less than ≈ 5% of the box) run each point
   on ≥ 3 seeds (`HM_SEEDS=0,1,2`); statistics are seed means and the seed-variance term in the implausibility shrinks
   by the number of seeds. Round 1 of a wave may stay single-seed. Use rented machines when the design exceeds about
   six hours on four cores.
3. **No winners from single runs.** A setting is chosen by its seed mean (or the emulator), never by one run's
   result; whatever is chosen is confirmed at full size on ≥ 5 spent seeds before any registration.
4. **Stop rule.** If a round fails the emulator gate, the next step is more seeds or a larger world, not another
   refocus on the same design.
5. **Feasibility first, for designs as well as waves.** Before any mechanism is built, its design review checks from
   the model's current state on spent seeds (expected values, no draws, no held-out statistic) that every calibration
   row is reachable; on 1 November this would have stopped FRAG and c4m's persistence row before any code.
6. **Guard what the wind tunnel cannot see.** A carried pattern whose statistics are not safe at N = 500 is invisible
   to the emulators. Constants that mainly drive such a pattern are held at base, or the pattern is checked at full
   size before any setting is chosen. Study `pb`'s full-size confirmation (`out/HM-PB-CONFIRM.md`) harmed S1 in every
   arm: S1_harvesters is unsafe in the wind tunnel (r −.48) and HARV_BASE was in the box.
Open (not yet adopted): an emulator with an explicit noise term (Gaussian process with a nugget) in place of ridge.

**Determinism.** Every run sets OMP_NUM_THREADS=1, in-process scripts included (set it before numpy is
imported). Two separate runs of the reference reproduce it exactly; an in-process exploration without it
differed on P11's near-zero regression (v8a draft), which multithreaded linear algebra explains.

**Speed-ups** change no output. Every one must reproduce a reference run's statistics exactly (N = 500,
seed 0), and `checks.py` must pass. A change that alters random-number order is a new engine, and
needs the wind tunnel's equivalence test, not this one.

## 10. Adopt or not

The rules below are implemented once, in `score.py` (carried list, harm and edge rule, null-first rule, near-null
comparison); a registration fills in its spec, not its own copy of the rules.

**Edge-sitting patterns** (from v7w3 on; registered prospectively). A carried pattern whose base mean
lies within one between-seed SD of a band edge is edge-sitting. Its harm is judged by the paired
continuous shift toward that edge (more than two base SDs), not by pass counts, which flip on small
shifts. Patterns sitting at an edge are also candidates for their own fix: P13's base summer loss
(.18, band ≤ .20) is about twice the real value.

A change becomes the base only if:
- its target tests pass by the registered rule;
- no carried pattern is harmed (passes on ≤ 2 of 5 seeds).

**Near-null weights** (David, 2026-11-01; prospective: applies from the next registration, never to v8e–v8e3).
The range-edge rule ("no fitted constant at or within one grid step of a range edge") has one exception. A weight
whose lower bound is a natural zero (theory says it cannot be negative) and that fits at or within one grid step of
zero is reported as a **near-null effect**, not a misfit, if the registration also runs a **zero arm** (that weight set
to exactly 0, everything else unchanged) on the same counted seeds. The verdict (counted tests, no-harm, falsifiers)
must be the same in the fitted and zero arms; if it differs, the weight is not near-null and the edge rule applies.
The registration names in advance which constants have a natural zero and why. Upper bounds and any other lower
bound still block.
**Corrections prompted by a candidate do not serve that candidate** (v8e6 review, 2026-11-01). When a calibration row
or target fails for a candidate and a source re-reading corrects it, the correction is recorded and blind-reviewed as
its own change, with (i) the passing rows re-examined on the same terms (symmetric scrutiny: every row of the same
family, not only the failing ones), (ii) any conversion the source's design requires (reliability, age, lag, controls)
applied before use, and (iii) effect from the **next** registration after the one that prompted it. A candidate whose
adoptability depends on corrections made after its exploration began is redrafted, and its registration states the
counterfactual verdict under the old rows. No statistic used in a correction may be computed on the candidate before
the correction is committed.
**Failing patterns are never vetoes** (ruling, 2026-10-31, v8e review; before any v8e result). Harm and
edge-sitting apply only to carried patterns. A pattern the base already fails (e.g. P2) cannot block adoption,
however its statistic moves; its shift is reported. Registrations state their adoption rule against this.
**Smoke runs print only what they check, and a seed looked at never judges harm** (v8e2 final check,
2026-11-01): a smoke or reproduction run prints only the keys it verifies; if a registered pattern's value was read
on a seed, that seed is excluded from that registration's no-harm and carried-list seeds.
**Counted tests are committed before exploring** (v8e4 review, 2026-11-01; third time "named before exploration"
could not be verified): a draft's counted-test stub (names, sources, bands, pass rules) is committed on its own,
before any exploration script exists or runs; the exploration commits come after it.
**Exploration must not touch counted statistics** (same review). A statistic computed in an exploration that
informed any design choice cannot be a counted test of that design; name the counted tests before exploring,
and keep exploration scripts from computing them.

Also reported:
- total passes over the counted patterns;
- the patterns moved, weighted by diagnosticity;
- the out-of-reach patterns that moved.

**Re-tests.** A setting that narrowly fails may be re-tested once, and only as a single final test pooled
over the original and new seeds, declared before running. If that fails, the setting is closed, and the
next attempt must change the model. Re-testing on fresh seeds alone, or adopting if either test passes, is
seed-shopping: v7w4's review put it at 44% adoption against 17% for one pooled test when the true value
sits just outside the band.

**Corrections to targets.** A band corrected after a run it decided must:
- rest on a literature strand that checks the source's design;
- apply from then on;
- say it was prompted by the failure;
- leave the earlier verdict as recorded.

P13 is the case: K15 showed the band came from a different estimator.

### Right-reason audit (standing; from 1 November)

A carried pattern earns its veto only if the base produces it by the route its source describes. At each
consolidation (and at least once per phase), independently of any candidate, every carried pattern is audited:
which process in the model produces the pass (code path, ablations, a composition trace where needed), compared with
the mechanism and harness its source describes. Outcomes: **credited** (right route, matched harness), **carried, not
credited** (wrong route or mismatched harness: judged and reported in every harm table, never vetoes,
`score.NOT_CREDITED`), or **unclear** (credited until shown otherwise). Decisions are prospective, apply to every
candidate alike, and are recorded in PREREGISTRATION with their evidence. An audit run because a candidate was blocked
is still allowed, but its decision must cover every carried pattern, not only the blocking one, and must disclose
what prompted it.

### Harness or model?

A change that alters no learner's trajectory and acts only on how a probe or test reads the model (as PSTATE did) is
a **correction**, not a mechanism: it takes a correction's scrutiny (symmetric evidence over every pattern, blind
review), it applies to the base, and it may never rescue the candidate whose diagnosis prompted it.

### Review scaled to risk

Single-reviewer design reviews before any code stay mandatory (on 1 November each one found a real flaw). For a
correction with no fitted constant and a predicted moved list, the stub review and the evidence review may be one
pass after the evidence run. Candidates with fitted constants keep both reviews.

### Strategy notes (1 November; for the next phase plan)

- **Discriminating targets over more mechanisms.** About half of the 20-constant box keeps all 23 passing patterns,
  and the ablations move few patterns specifically: the passing set constrains little. Priority goes to targets that
  discriminate (learner-level and longitudinal relations from real data: Eedi aggregates, PISA, HSLS), and STATUS
  reports a diagnosticity-weighted count beside the raw one.
- **A setting layer.** Most targets and constants come from US and European samples. Settings (state, institution,
  norms, sanctions, closeness to whoever decides; K46, K47) carry their defaults explicitly, with cross-national
  targets, so results that hold only in Western settings are visible.

## 11. Write up

- The result goes into PREREGISTRATION before any further change: what passed, what failed, and the
  diagnosis.
- Then:
  - README (a section, and the results table);
  - ~~the programme board's history.json (not in this repository) plus the scorecard~~ paused until the holistic model is finished (10 Nov 2026);
    record the result in the registries and the decision log instead, and rebuild a working note not in this repository;
  - the model page and the theory doc when a claim changes.
- Re-run the diagnosticity table after an adopted change.

## 12. Retrospective

After each version, one line in the log below:
- what the earliest stage was that should have caught each error;
- what that stage now checks.

**Metrics of the process itself:**
- drafts blocked by review, and their causes;
- errors caught before a run against after;
- out-of-reach patterns moved per adopted version;
- compute spent on runs that were later invalidated.

Since 4 Nov 2026 these are measured: every use of a process component is an event in the process ledger
(`process_log.py`), `process_metrics.py` computes value per component, the funnel and rig-to-rig prediction, the miss
ladder, decision quality, David's corrections and the outcome over time, and a weekly retrospective by an agent with
no part in the week reads them (PLAYBOOK §11).

## 13. Triage: choosing the next move (2 Nov 2026; superseded in practice by PLAYBOOK §1's seven levels from 4 Nov)

*10 Nov 2026:* the ledgers and a working note not in this repository classify a miss by PLAYBOOK §1's levels (target, harness, arithmetic, code,
parameter, form, theory); the nine classes below are kept as the record of the 2 Nov method, and TRIAGE-LOG.md, which
logged them, is archived (`a working note not in this repository`, last row 4 Nov).

A failing pattern is first **classified**, then the class picks the tool. The cheapest step that can tell two
classes apart comes first (value of information per hour), and no search runs before a diagnosis says what kind of
problem it is.

| Class | Signal that points to it | Tool | Not this |
|---|---|---|---|
| Not a real miss | within seed noise; passes on 2/5 at base; harness reads something other than the source did | seed check, harness audit against the source's instrument | any model change |
| Wrong target | one small study; self-report for a behaviour; construct differs from the model's; sources disagree | blind target review (blind to the model's result), new data where a corpus can answer (ds1190 for DI1) | relaxing a band because the model misses it |
| Settings | one-at-a-time moves bring it toward its band without moving a guarded pattern; emulator R² ≥ .7 | compute: history matching, rented machines | reasoning about form |
| Form | the same trade-off at every setting (two statistics move in a fixed ratio); two compute rounds find nothing | trace which link carries each statistic; mechanism literature; a redesign stub | a third box |
| Conflation | an internal variable's correlations miss the literature's (value–attainment .70 vs .06–.32); a pattern passes for the wrong reason | split the concept into the parts the literature separates; audit every pattern that leaned on it | patching the downstream patterns one by one |
| Collapsed heterogeneity (one value where the truth varies: across units, a distribution; or with a condition, a function of a moderator, linear to sigmoid, a step or sign flip such as expertise reversal being the steep limit) | sources disagree in sign or size across settings (C4: Eedi's top concentrates, ds1190's bottom does); a band pooled over unlike contexts; right mean, wrong spread; subsets of the data want different constants, or one constant sits at a box edge | find the moderator (learner, item, task or environment condition) in the sources; a distribution needs its spread (τ, a prediction interval, a random-slope SD); a function needs the moderator's effect and where it crosses over; split the target by the same condition | one value fitted to the pooled band; averaging the sources |
| Source as a product (one dataset's design differs or fails) | two datasets disagree and each came from a particular product, platform or intervention (ds1190 a tutor after practice; Eedi a diagnostic platform with designed distractors) | treat the source's design as a moderator: what the product did (item design, feedback, practice, who used it), and whether one of them failed as a design; size the effect of design where a study varies it | averaging the datasets; assuming either is "how learners are" |
| Missing mechanism | no route in the model can produce the pattern's sign | literature strand, then a stub | tuning |
| Surplus mechanism | parsimony class "unconstrained" | removal stub, tested like any change (S2: removal is not inert) | deleting on sight |

**Standing rules learned the expensive way:**
1. **Diagnose before you search.** pc and pd spent ~1,000 runs on settings when the block was a coupling a 10-run trace
   found (2 Nov). After one compute round returns "no setting", the next step is a trace, not a wider box.
2. **Read internal states against the literature, not only outputs.** Patterns can pass for the wrong reason (C4 rested
   on low-value guessing). An "internal-state audit" (correlations among latent variables vs sourced sizes) runs
   before any new mechanism is adopted.
3. **Distrust of a published finding is decided on the paper's merits, before knowing whether it helps the model**,
   by a reviewer without a stake (PROCESS §10). Grounds: sample, instrument vs construct, replication, design.
4. **Add a variable when one variable must satisfy two sourced relations it cannot satisfy jointly**, and the
   literature itself names two constructs (value vs attainment; gaming vs cheating). Remove one only through the
   parsimony classes and a tested removal.
5. **Reason when the question is "which structure"; compute when it is "where in a known space".** Reasoning that
   yields competing hypotheses stops at the first cheap run that discriminates them.
6. **Run in parallel what no decision gates**: background compute, literature agents, independent reviews. Sequence only
   what a decision depends on. Never two candidates changing one mechanism at once.
7. **Before fitting a constant, ask whether it should be one number.** A constant whose sources disagree by setting is
   a function of a condition or a distribution until shown otherwise (David, 2 Nov: C4's direction depends on the misconception; the
   repo's H-MOVE lesson, a slope per stratum, is the same error in a statistic).
8. **Feasibility arithmetic before review.** Before a stub goes to review, its author computes from committed outputs:
   (a) whether every calibration row is reachable inside its grid; (b) the prediction under the exact rule as it will be
   coded, not a proxy; (c) whether each guard can fire on the comparator (a guard on a pattern the comparator does not
   carry cannot). C4o and C4r (2–3 Nov) each failed review on exactly this, computable in minutes.
8b. **Ask the repository's memory first.** Before any stub, new study, data request, literature strand or structural
   question, the `repo-memory` agent (the session's repo-memory settings (not in this repository)) is asked what the repository already holds on the
   topic, and its answer is cited in the stub. On 3 Nov, an item-type coding was built from scratch while David's
   human-validated Eedi → CCSS map (`a separate study`, κ .668) already existed.
   **Made mechanical (3 Nov 2026, after it was skipped a second time: the Eedi forward-reinforcement study was designed
   and its first build run before the memory read).** Order, for any new study, data test or stub: (i) ask repo-memory;
   (ii) save its answer as the study's MEMORY.md (or the stub's `## Memory read` section); (iii) only then write the
   design, and put the memory read in the brief of any agent that designs or runs it. `--check`
   fails on a study folder first committed from 3 Nov 2026 without MEMORY.md and the README line "Memory read:
   MEMORY.md"; the pre-commit hook warns and the heartbeat runs it.
8c. **A cross-model adversary for structure and maths.** Any stub that changes a mechanism's form, and any audit of the
   model's mathematics, also goes to `adversary.py` (a model from a different provider, recorded in the review file).
   Same-family reviewers share blind spots: two models agreed with each other (κ .71) more than with David (.56–.61) in
   core-vs-culture. Its objections are advisory and checked against the code before acting. Only design text and model
   code are sent; nothing private, no raw data, no credentials.
9. **Before a structural question goes to David, a pre-escalation review.** An independent reviewer, briefed with the
   failure and not the author's preferred option, checks whether a cheaper process would settle it first:
   - a harness-versus-source audit (does the check use the source's instrument, sample, statistic?);
   - a measurement review (noise, readout, reliability);
   - a literature or data check.
   Only what survives that goes to David, with the reviewer's note. On 3 Nov, DC3 near reached him as "coin flip or
   mechanism fix" before a 25-minute trace showed it was the readout. Had he answered first, a mechanism would have
   been built for a measurement problem.
10. **Never idle on a pending decision.** While David decides, pursue the recommended option's reversible work:
    code behind flags (off by default, byte-identical), calibration sweeps and traces on spent seeds, literature,
    drafts. Never spend test seeds, adopt, or delete. If he chooses differently, the work is reported and set aside.
10b. **Every check writes a ledger entry, whatever it found** (David, 3 Nov 2026): `python3 discovery_ledger.py --add`
    after each review, adversary pass, repo-memory query, literature strand, rule-8 feasibility read, measurement
    check, trace, wind-tunnel run or data study, with its source, finding, action, effect and cost. **"no-change" entries
    are required**: a ledger of only the findings that mattered cannot show which mechanisms pay. `--summary` shows
    decisions changed per hour by source.
11. **Change the foundations (what counts as evidence, what a pattern is, how harm is scored) only when the same failure
   shape recurs across unrelated mechanisms** and local fixes cannot reach it, and then by a stub reviewed like any
   other change. Candidate now: "passes for the wrong reason" has recurred (C4, LA's spread, G3) — process-level
   evidence (error types, logs) may need to outrank aggregate correlations.

**Measuring the triage itself.** Each decision gets one line in `TRIAGE-LOG.md`: the failing pattern, the class
chosen and why, the tool, its cost (runs, hours, agent reviews), and what it settled. After ~20 lines, compare classes
by cost per settled question and revise this table from the log, not from opinion.

## Log

- 2026-11-01: standing scorer `score.py` (one copy of the scoring rules, mutation self-test; score_v8e4.py now a spec, its
  registered sections reproduced byte for byte); template slots map onto its spec; reviewer checklist from the autumn's
  reviews (REVIEWER-BRIEF); STATUS.md from the current base (14–18, both harness switches).

- 2026-11-01: counted-test stub committed alone before exploration (v8e4 review).

- 2026-11-01: near-null weights rule (David): a natural-zero weight fitting near 0 is reported as near-null, with a zero arm on the same seeds that must give the same verdict; prospective only.

- 2026-11-01: v8e2 and v8e3 are two registrations in a row with no counted test (EVT effects unsized): a sizing strand (K35) is queued so the next one has counted tests.

- 2026-11-01: smoke runs print only checked keys; a seed whose registered values were read never judges harm.

- 2026-10-31: scope rule: K–12, higher education, TVET and workforce learning in every strand and design.

- 2026-10-31: v8e review BLOCK: rulings added to §10 (failing patterns never veto; exploration must not compute counted statistics).

| Date | Version | Error | Caught at | Earliest stage that should have caught it | Added |
|---|---|---|---|---|---|
| 2026-10-30 | P8 | target from a different kind of test | after runs | 3 Literature (design match) | design-match check |
| 2026-10-31 | C4 | statistic not Eedi's S | after runs | 3 Literature | — |
| 2026-10-31 | v7p | MC judged score left out guessing | after run | 5.4 Design match | — |
| 2026-10-31 | v7q | T1 compared with retrieval practice, not fixed sequences | after run | 5.4 | — |
| 2026-10-31 | v7q4 | ST1 needs flashcards; the model mostly rereads | after run | 5.4 | — |
| 2026-10-31 | v7s | parameter range allowed every store to fill at once | after run | 5.6 Bounds | lemma in `checks.py` |
| 2026-10-31 | v7q | S2 built in (judgement − p) | blind review | 5.2 Algebra | null-first rule |
| 2026-10-31 | spacing | patterns double counted; decision on noise | review | 5.5 Bookkeeping | dedup by ID, sign test |
| 2026-10-31 | v7t | premise ran the wrong way | review | 2 Diagnose (algebra) | fixed-point check |
| 2026-10-31 | v7t2 | tests implied by calibration; Möller paths swapped | review | 4 Hypothesis (degrees of freedom); 3 | degrees-of-freedom count |
| 2026-10-31 | v7u | no null; formulas inconsistent | review | 5.1 Null; 5.2 | — |
| 2026-10-31 | v7u2 | paraphrased answer process; test fixed by algebra | review | 5.3 Exact restatement | call the code, do not restate it |
| 2026-10-31 | v7w | derived weights from the update rule; the target is a regression on noisy, correlated scores | review | 2 Diagnose | compute the target statistic on the null in its own metric before deriving parameters; explore when the mapping is unclear |
| 2026-10-31 | v7w2 | standing variable overwritten, leaking into goals and belonging; scale confound | review | 8 Implement | new quantities get new variables; preserve the spread of anything downstream reads |
| 2026-10-31 | v7w3 | not adopted: one row missed by .002; P13 harmed by a +.02 shift at its band edge | the registered run | 10 Adopt | the edge-sitting rule, prospective |
| 2026-10-31 | v7x | justified by a source that assumed feedback the model's practice does not give; the test was decided by exploration | review | 2 Diagnose (read the code path the source's condition maps to); 5.1 | check that the source's condition (here, feedback) holds in the model's code path |
| 2026-10-31 | v7w4 | the re-test draft was seed-shopping | review | 10 Adopt | the re-test policy |
| 2026-10-31 | P13 | band from a different estimator (Cooper 1996, on test dates) | after v7w3 | 3 Literature | the correction rule |
| 2026-10-31 | v7w3 | null runs predated a harness statistic; a `pgrep` pattern with braces | before the analysis | 9 | re-run the null with the candidate's harness; capture `$!` |
| 2026-10-31 | queue | waiter matched its own command line | after 2 h idle | 9 | wait on a process ID |
| 2026-10-31 | sensitivity map | 1.5× took seven bounded constants past their limits (HELP_DECAY 1.05: helplessness never decays), inflating their influence | before the history design | 5.6 Bounds | `sensitivity.UPPER` caps every move; the history design uses the same caps |
| 2026-10-31 | shards | finished workers taken for dead and archived; `pkill -f` killed its own shell; the last-push bug left a finished shard unmarked | while merging | 9 | read worker status and fetch its branch by name; kill by PID; the final push always commits |
| 2026-10-31 | history matching | scored `patterns.BANDS`, missing registered corrections and doubts (C4's retracted statistic; P8, M1, M2, M3 in doubt); the "M1 hub of tension" reported to David was M4's tie definition | target checks of the structural candidates | 5 Pre-checks | `targets.py` is the one source of targets; checks.py enforces it |
| 2026-10-31 | structural candidates | all six "out of reach" statistics were target or harness mismatches (C4, P8 corrected already; T1 scored accuracy where the source scored speed; M4 counted one event as a tie; NWa_r's driver GEN_B was outside the box; KPa_diff a level mismatch) | target checks before mechanism work | System diagnosis, step 0 | check measurement and targets before structure |
| 2026-11-01 | c4e (FRAG) | stub assumed the per-attempt production noise was "a shared level offset that cancels in the difference"; it depends on attainment (base ES1 HA .28 vs source .11), so no FRAG_H could reach the target | its own calibration grid | 2 Diagnose | compute the calibration statistic on the null (H = 0), in its levels as well as its difference, before stubbing; a 'cancels' claim is checked, not assumed |
- 2026-11-01: right-reason audit, harness-or-model rule, review scaled to risk, strategy notes; C4 carried, not credited (David's decision).
- 2026-11-01: history matching protocol (split first, several seeds per point, no single-run winners, stop rule, feasibility first) after study pb round 2 failed its gate (David asked for the update).
- 2026-11-01: v8e6 withdrawn before running (review REJECT: a counted test decided in advance; four corrections that all relaxed toward the candidate); rule "corrections prompted by a candidate do not serve that candidate" (§10).

## 14. The documents follow the code (David, 3 Nov 2026)

The model page (page/model.html) and the theory document ([page/theory.md](page/theory.md)) describe the code; the code is the model.
`page/doc-sync.json` lists each documented equation or section with the code it describes (functions, constants, or
matching lines), a fingerprint of that code, and when the text was last checked against it. `doc_sync.py`:
- `--check` lists every entry whose code changed since it was checked (exit 1), and the default-off flags no document
  names. The heartbeat runs it; a stale entry goes to the top of the queue's reversible work.
- `--stamp <doc> <anchor> --note "..."` after updating the text, or after reading it and confirming it still holds.

Rules:
1. A commit that changes documented code updates the text and stamps it in the same commit, or stamps with a note
   saying why the text still holds. The pre-commit hook warns (it does not block, so flag-off work is not held up).
2. Default-off flags are not documented as the model; when a registration adopts one, its result is not committed until
   the page describes the adopted rule and the entry is stamped. A registration is not drafted while an entry its change
   touches is stale.
3. A new equation row or theory section gets an entry when it is written. Code with no entry is undocumented, not
   documented-and-current.
4. A model change with a visible effect on the page (an equation, a status chip, a "what the simulator reproduces"
   number) republishes the page.
5. **The published pages follow the files** (David, 3 Nov 2026). `page/published.json` records where each document is
   published, how (the model page: an Artifact published from page/model.html; the theory page: a Claude Docs doc
   edited through the Docs connector), and the file's fingerprint when its page was last brought in line. `--check`
   reports a page whose file changed since; after updating the page, `--published <doc> --note "..."` records it. The
   theory page had missed a correction made only in the file (3 Nov), which is why this step exists.

## 15. Roles and decisions are logged, and the log decides who must approve (David, 3 Nov 2026)

Every change to a statistic's role (counted, calibration, guard, not credited, in doubt, report-only, corrected band) and
every project decision is an event in `the earlier decision log (not in this repository)`, appended through `roles.py --add`; nothing is
overwritten. A decision is withdrawn by a `retract` event, replaced by `supersede`, and brought back by `reinstate`,
each naming the event it acts on, so the history of a reversal stays readable (`--history <subject>`).
- **Approval is computed** (`needs_david`): David decides an event prompted by a candidate still pending that loosens
  that candidate's verdict (§10), and any foundation change (rule 11). Every other event stands on its decider's
  authority: a blind target review, a review, an audit.
- **The code follows the log.** `targets.CORRECTED`, `targets.STAT_IN_DOUBT` and `score.NOT_CREDITED` must equal the
  log's live state; `roles.py --check` fails otherwise, and runs with the heartbeat and before any registration's run.
  A hand edit with no event is a defect.
- When a candidate is decided, it leaves `roles.PENDING` in the same commit.

## 16. Strategy reads the ledger (David, 3 Nov 2026)

Before any strategic choice (reordering QUEUE, starting or stopping a line of work, choosing a triage class or a
check, an end-of-day plan), ask repo-memory, which reads the discovery ledger and the decision log (its brief, step 7).
The choice then states, in one line each: what the ledger says about the mechanisms involved; whether the plan is
hill-climbing or could switch hills; and why the expected gain justifies its cost. The heartbeat does this when it
starts a new QUEUE item. So far (30 Oct – 3 Nov, 197 findings) 13 hill switches carry 41% of the gain score, and almost
all of them came from checking the instrument, the targets or whether a pass is for the right reason, not from tuning
mechanisms; a plan that only tunes should say why that is the best use of the time.

## 17. Dates (David, 3 Nov 2026)

Records use the America/Denver calendar date. Records written before this note and labelled "3 Nov 2026" were written
on 3 Nov 2026 (Denver and UTC): a labelling error, not a time zone. They are not rewritten in place (each record is the
evidence of what was said when); the discovery ledger carries the corrected date beside the recorded label.

## 18. No dead time while a question waits (David, 3 Nov 2026)
A question for David never stops the loop. Ask it, then carry on at once with work that doesn't depend on the answer:
first the item his likely answer would start (prepared so it can be dropped), else the cheapest open diagnostic in the
queue or the ledger's best gain per minute (a trace on spent seeds, a literature check, a known defect). Counted seeds,
registrations and anything §10 reserves for him still wait for his answer.

## 19. Decide within agency; ask only what needs David (David, 3 Nov 2026)
Choices of what to do next, how to sequence work, which constants to re-fit by a pre-stated rule, and process tooling
are the orchestrator's: decide, log (`roles.py --add`, decided_by agent), and tell David in the next report. Ask David
only what `needs_david()` flags or §10 reserves for him (a correction prompted by a candidate that would serve it, a
foundation change), or a change of the model's scope. A question that blocks work until he reads it is a bottleneck.

## 19b. Calibration is the orchestrator's job (David, 3 Nov 2026: "that's what your main goal is: to optimize ethically and rigorously")
Every calibration choice is decided, not asked: constants, fit rules, grids, thresholds and parameters of scoring rules
(k, carried shares, SD floors, edge rules), bands re-stated by a blind target review, and which arms a registration runs.
The discipline replaces the question: (1) the rule is written before the result is read; (2) a threshold or rule
parameter is sized on an off-candidate null and power analysis, never on the candidate's counted seeds; (3) an
independent reviewer checks it before a candidate uses it; (4) it is logged (`roles.py --add`, decided_by agent,
`parameter_only: true` for a parameter inside an adopted rule) and reported to David afterwards with its numbers.
David is asked only about scope (what the model covers), a change to a rule's structure itself (not its parameters),
and a §10 conflict (a correction prompted by a candidate that would serve it). Ethics stay hard limits, not questions:
licences and embargo, data never in the repo, no claim beyond the evidence, every limit disclosed.

## 20. Constants registry (3 Nov 2026)

Every module-level constant in world.py has an entry in `constants.yaml`: its value, its role (sourced, fitted,
judgement or structural), its source (citation, DOI copied from a repo file, the table or page, and how far it was
read), what the source's number measures (age, instrument, population), what the model uses it as, whether those two
agree, and for a fitted constant its target rows, grid, selection rule and the record where it was fitted.
`python3 constants_registry.py --check` fails on a constant missing from the registry, a registered value that differs
from world.py, or an empty required field; `--flags` lists the flagged entries and `--worklist` the constants to
re-derive first. The model is `data/data-sources.json` with `data/data_sources.py --check`. The equation audit
(3 Nov) is why: KC_HALF is a source's effective half-life applied as a base value, 48 of 105 target bands come from
outside ages 8–11, V8E2_PSI was fitted to a DC4 band later re-stated, and b_I was chosen as the smallest passing value,
which put TE1 at its floor.

Rules:
1. **A commit that adds or changes a constant updates `constants.yaml` in the same commit**, and `--check` passes
   before it is committed. A changed fitted value updates its `fit.record`; a new switch gets an entry like any other
   constant.
2. **A fit rule aims at the band centre, or says why not.** "Smallest passing value", "first in band" and "every row
   in band" place a row at its band edge, and the next batch then fails on seed noise (v8g c1 on TE1, .045 against
   .05). A rule written into a stub names the centre it aims at (or a distance from each centre, as does). If it
   uses another rule, the stub gives the reason, and the registry flags the entry `edge-fit`.
3. **`quantity_measured` must match `quantity_used`, or the mismatch is flagged.** That means the same quantity, at
   the model's ages, on the model's instrument. A source's effective half-life used as a base value, an annual
   correlation used as a weekly AR coefficient, or a university dropout odds ratio used for a daily quit is recorded
   as `match: no` or `partial` with its flag (`wrong-quantity`, `converted-assuming-ar1`, `off-age`). A band from
   outside ages 8–11 makes its fitted constant `off-age-band`. A re-stated band makes every constant fitted to the
   old one `fitted-to-restated-band` until it is re-fitted.
4. **Load-bearing constants get an independent re-derivation by an agent that did not set them.** That covers every
   fitted or sourced constant on an adopted or candidate stack, in `--worklist` order. The agent re-derives the
   number from the source or the fit record alone, is blind to the model's current value where it can be, and writes
   what it found. `verified_by` stays `unverified` until that record exists. A re-derivation that disagrees is a
   finding for the queue, not a silent edit.
5. A DOI enters the registry only when it is copied from a repo file that records it. A source not found is `NONE`,
   never a guess. A default entry ("not yet audited") stays labelled as one until someone has looked.

## 21. Every mechanism names its rivals (David, 3 Nov 2026)
A mechanism in the model (or a candidate) records, beside its sources, the alternative explanations for what it is meant
to produce, and for each one the prediction that tells them apart (a pattern, a data test, or an ablation). A mechanism
is adopted against its rivals, not only against the old model: a registration states which rivals the counted tests can
discriminate and which they cannot, and "cannot" is reported as a limit of the claim. The rivals live in
`mechanisms.yaml` (one entry per mechanism: claim, sources, rivals with their discriminating predictions, tests run,
status), checked like the constants registry. A pillar (a mechanism many patterns lean on) gets a rival-model test:
the rivals built as switches, fitted the same way, and the patterns that tell them apart named before any run.

## 22. The machines never idle (David, 3 Nov 2026)
§18 applies to the CPUs as much as to the agent: while any question waits, and between batches, every core runs the
next screen, ablation or trace the queue allows (spent seeds only; counted seeds wait for their registration). Reading
work (literature, re-derivation, reviews) runs beside it in agents. A turn that ends with cores idle and queue items
that could use them is a defect; the heartbeat checks `ps` and starts the next CPU item.

## 23. Ask the data expert before any data question (David, 4 Nov 2026)
On the night of 3-4 Nov, the memory trio's held-out test found its data options one at a time over five rounds and
several hours. Junyi's fields were unverified. ASSISTments' bottom-out hint was undocumented, and so was EDM Cup's
answer request. ASSISTments Longitudinal needed a sign-up. TIMSS was never registered. David: "a lot of the spinning
last night was not being fully aware of what data we had access to, what shape it was in, how we could access and
use it, and what alternative datasets exist that we don't have."
The `data-expert` agent (the session's data-expert settings (not in this repository)) holds that knowledge and keeps an index of datasets (not public): one row per
dataset, registered or candidate, with grain, field-verification status, access, licence and prior use, plus a
capability index from construct to ranked datasets. Rules:
1. **Before any data study, target search, positivity check, data-backed design, or any question data might answer**,
   ask the data expert and repo-memory in parallel (§13 rule 8b). The data expert's ranked table goes in the study's
   MEMORY.md beside the memory read, and in the brief of any agent that designs or runs the study.
2. **One pass, not serial discovery.** The expert ranks every candidate at the start, including open data we do not
   hold, with each one's blocking step and cheapest first check. A study works down that list. It never returns to ask
   "what else is there?" after a candidate fails.
3. **Field meanings carry a status.** A field is VERIFIED from the provider's documentation, INFERRED from rows, or
   UNVERIFIED. No gate, positivity count or outcome is run on a field whose needed meaning is only UNVERIFIED. A gate
   threshold is set from a pilot on a corpus not used for the verdict, or from documented behaviour, and the source is
   named (lesson of 4 Nov: one bar, set with nothing to calibrate it against, failed in the same shape on two corpora).
4. **What a study learns about a dataset goes back into the atlas** in the same commit, so the next question starts
   from it.
5. Anything a person must do (a sign-up, a request, a terms page the proxy refuses) goes on David's list in a working note not in this repository
   at once, with the expert's ranking of what it would unlock.

**19b, a pattern to recognise (David, 4 Nov 2026).** Re-stating a threshold from corpora already spent, and applying it
only to an unspent one, is calibration: the orchestrator decides it under 19b and section 23.3, logs it, and does not
put it to David as a question. The P3 gate's option (b) was put to him when it should have been decided.

**How to call it (4 Nov 2026).** Agent types are loaded when a session starts, and `data-expert` was defined mid-session
, so a session older than that cannot launch it by name; asking for it fails ("agent type not found"). In
any session: use `subagent_type: data-expert` when it is offered; otherwise launch a general-purpose agent whose brief
opens with "You are acting as the programme's data expert. Read the session's data-expert settings (not in this repository) first and follow its
hard rules exactly." Both get the same instructions, but the named type gets them as its system prompt, while the fallback gets
them only if the brief says so, so the opening line is never dropped. The same holds for any agent defined
after a session began.

## 24. Never wait on outside parties (David, 4 Nov 2026)
No study waits for a reply from a data provider, an author or anyone outside the programme. If a fact is not in the
report, the codebook or the documentation, and cannot be inferred from the data, the study states an assumption,
labels its results conditional on it, and reports how sensitive they are to it. An inference rule, an assumption and
a sensitivity check are each written before any outcome is read. A person may still be asked; the work does not
stop for the answer.

## 25. Literature searches start in the learning wiki (David, 4 Nov 2026; no longer the default first stop)
Every literature review, strand, blind target review or source search first queries the Learning Design Wiki
(local checkout, refreshed with `git pull`; query with `python3 scripts/mcp_server.py --call
search '{"query": "..."}'`, then `fetch`, `backlinks` and `situations`). Its claim pages carry Crossref-verified DOIs
and coded evidence, so they are a first index of sources. The wiki is model-written and unverified (no page has a
human `verified:` entry): a claim page is never evidence itself, and every number still comes from the source paper.
The review records which wiki pages it used. Reading the public wiki is fine; nothing embargoed from this repository
is ever written to it.

**Trial result (4 Nov):** 2 of 33 searches were decision-linked (6%, bar 20%), so the wiki is no longer the
default first stop; it is used where a topic is likely covered, and PROCESS 31 keeps filling it. (This line sat in §33
until 10 Nov.)

Addendum (David, 10 Nov 2026): **absence of evidence is not evidence of absence.** A "none found" or "no design exists"
finding needs a recorded search: the learning wiki, then the open databases (Europe PMC, ERIC, OpenAlex), with the
terms written down before searching and the hits screened. The programme's own literature notes are not the literature.
On 10 Nov a pre-registration called its verdict descriptive because no follow-up design was in; David
sent it back for a real search (reviews/2026-11-10-followup-designs.yaml). Until that search is done, the finding reads
"not found in the notes; search pending", never "none exists".

## 26. Show a prediction separates the rivals before seeking data (4 Nov 2026)
The memory test's P3 took three corpora and three gates (ASSISTments 2012-13, EDM Cup 2023, ASSISTments
Longitudinal) before a simulation showed it could never separate the memory trio from its rivals: they predict
the same first-return retention. Two adversary reviews of the design missed it. Rule: before any data search, gate
or corpus read for a discriminating prediction, a separability check on simulated data runs first. It takes each
rival's prediction at the real candidate corpora's sample sizes, and every pair must differ by more than 2.8 SE
(80% power at alpha .05). A prediction that fails is retired, not chased.

## 27. New data collection is the last resort (David, 4 Nov 2026)
A designed study is the most expensive and slowest way to improve the model. When open data cannot separate rivals,
in order: **prune** (retire a mechanism or rival no target needs), **explore** (other forms, other open data), or
**flag** (carry the rivals side by side, report the spread of the model's predictions across them, mark any output
that depends on the choice) and move on to other work. A flag is not an end state (PLAYBOOK §12.0; David, 16 Nov):
each flagged rival keeps a fix-queue row naming what would settle it, and is closed only as DISFAVOURED, ADOPTED or
SETTLED FOR ADVICE with its evidence. From the next registration on; flight 2 is judged under its registered rule. A new collection is considered only after the model has converged.
A study that would settle something is recorded as one paragraph in `COMMUNITY-STUDIES.md` (research questions,
inputs and outputs, population, n needed, why open data cannot answer it) so it can be shared with the research
community. Do not draw up a full design. The memory study proposal of 4 Nov is the case: about an hour of agent work
on a design that, as written, schools could not run.

## 28. A fresh reader audits the lower ladder before form-level triage (4 Nov 2026)
The state estimator's W1 miss spent about six hours of agent time at the parameter and form levels: nine nuisance
terms, a multiple-choice term, the known-state switch, the response form, three calibration refits. A fresh agent then
found it at level 2 in under an hour. The harness drew every answer in a sitting from one shared random number per
learner and component (PSTATE's `probe_u`), so 48 answers were near-copies of one draw (70% of cells all right or all
wrong against 5-7% if independent). Independent draws took coverage from .25 to .75. The working agent had passed
over the harness because it had already "checked the truth side". Rule: before any miss is triaged at the parameter,
form or theory level, an agent with no part in the work audits levels 1-4 (target, harness, arithmetic, code) from
the code, with a rule per level written first. Its first question for any recovery or accuracy test is whether the
observations the test treats as independent are independent.
**Enforced (4 Nov 2026):** `items.py --add` refuses a move at the parameter, form or theory level, or a move to
CALIBRATED, unless that move or an earlier move of the same item carries `audit: <path>` naming the fresh-eyes audit
of levels 1-4, and the file exists. Never inferred from evidence or note text. Moves recorded before the rule keep
their history; no audit is backfilled.

## 29. Every agent's work is logged by what it bore on (4 Nov 2026; process metrics)
The first process backfill could not tell what 20% of agent uses achieved (73% for worker agents, 78% for the data
expert), because nothing tied a report to the decision or item it served. Rule: every agent brief asks the report to
end with one line, `Bears on: <item ids / decision ids / none>`, and when an agent returns, the main session logs the
use with `python3 process_log.py --add` (component, purpose, the ids, outcome, minutes). The share of unknown outcomes is
the metric; the target is under 25%. A command whose exit code matters is never piped without `set -o pipefail` or a
printed status, and a ledger write's stderr is always printed: on 4 Nov two decision-log writes were refused for a
date one day ahead of Denver and nothing showed it.

## 30. What reaches David (4 Nov 2026; David)
A question goes to David only if it names one reason: a change of scope, a change to rule structure, or a section 10
conflict or `needs_david()` flag. Everything else is decided under 19b and logged. Four of the five corrections that
recurred after their rule were questions he should not have been asked. PROCESS 25 (wiki first) is on trial under
retired as the default if under 20% useful after 10 logged searches.

## 31. Sources we use go into the wiki (David, 5 Nov 2026)
When a study, target search or review uses a published source the learning-wiki lacks, a background `article-ingest`
agent adds it to the public wiki (one pull request per article, the wiki's own rules, DOIs resolved), so the wiki
fills where the programme actually needs it. Only what the article says goes in: never a model result, target name,
grade or anything else unpublished. The heartbeat queues any source used in the last day that the
wiki search did not find. The wiki trial counts a search as useful only for sources that were already there.
Merging is not ours or David's: the agent that manages learning-wiki reviews and merges PRs on its own cadence (David,
5 Nov 2026). An ingest agent opens its PR and stops; no wiki PR is ever listed under FOR DAVID.

## 32. Every finding reaches the discovery ledger the day it lands (5 Nov 2026)
On 4 Nov the decision log and the traces carried the day's biggest findings (the W1 shared-draw harness bug, blind
grading's 1-in-40 real tests, the memory band, the Sobol floor failure) while the discovery ledger did not, so the
dashboard's ledger and the model map's "needs people" text lagged the work (the map still asked David for a gate
decision settled the day before). Rule: when the main session logs a decision through `roles.py --add`, it also
writes the matching discovery entry (rig source, prior if one was recorded) and item move in the same step; every
agent brief that can produce a finding asks the agent to write both. The heartbeat compares the decision log's
newest ids with the ledgers and backfills any gap, marked reconstructed, and refreshes `needs_people` fields that
name a settled decision.

## 33. The published views are current within the hour, and big jobs go to other machines (David, 5 Nov 2026)
The dashboard is how David sees how the programme is doing and what to focus on next. Rules: (1) the heartbeat
uploads every stale dataset itself, in its own turn, never only reporting or delegating it, and logs the oldest
stale age (`refresh.py --stale-hours`); the daily summary reports the day's worst. (2) After any logged decision,
registration result or agent report with a "Bears on:" line, the main session runs `refresh.py --check` and uploads
what is stale. (3) The Overview tab is the landing page: distance to first flight, the top 3 things to focus on next
by a stated rule, what waits on David, today's findings, process health. (4) A job too big for this machine's four
cores (a Morris screen of about 1,100 runs, a full registration, a large history-matching wave) is split across
other cloud sessions (`create_session`), each on its own branch running its slice with the same seeds rules, and the
heartbeat merges their outputs. The simulator never runs on more cores than a machine has.


## 34. A run is worth what it can tell us (David, 5 Nov 2026)
Two spent-seed GO passes on 4-5 Nov (v8h, prior P(NO-GO) .85; flight 1, prior .88) each cost about an hour of three
cores and returned the expected NO-GO; the flight-1 misses (C2, P8) were already visible in base runs. Rules:
(1) Before any run of rig 2 or above, check the cheap evidence: rows the candidate does not change are read from
existing runs, and if one already fails its gate the run is skipped and the miss goes to triage. (2) A run whose
recorded prior is above .9 or below .1 needs a written reason (for example, a confirmation before counted seeds);
otherwise it is dropped or moved to a cheaper rig. (3) GO passes and screens run seed by seed and stop when the verdict
can no longer change. (4) Where many points are possible, the design or the emulator (rig 2e, screen only) chooses
the points the current evidence is least sure about. (5) process_metrics reports information per core-hour (the
surprisal of each run's outcome under its recorded prior) by rig and component, and the retro reads it.
Implemented 5 Nov: (1) `precheck.py`, the first step of `a working note not in this repository*go*.sh` and `score.py --go` (logged as component
`precheck`); (2) `discovery_ledger.py --add` warns on a rig 2+ run entry (candidate-run with runs counts) with prior_p
above .9 or below .1 and refuses it without `run_reason`; (3) the stopping rule in section 9's GO definition; (5)
`process_metrics.py` (`run_outcomes`, `bits_per_core_hour`) in --daily, --report and the Process tab's rows (kinds
`bits`, `run_outcome`); reconstructed and retrospective entries score as unknown. (4) is not built.

## 35. Spend the scarce resource last (David, 5 Nov 2026)
Model usage (the weekly limit) is scarcer than compute dollars. Rules: (1) pure compute batches of about 40+ runs go
to rented machines (`rent.py`, DigitalOcean, standing approval 2 Nov, [SETUP.md](SETUP.md) §4), not to Claude worker sessions,
which spend model usage while they wait; worker sessions are for work that needs reasoning. (2) Before asking David
about infrastructure, access or a past setup, check [SETUP.md](SETUP.md), a working note not in this repository and the archived work queue (`a working note not in this repository`), or ask repo-memory: on 5 Nov
he was asked whether to set up DigitalOcean, which he had set up on 2 Nov. (3) Fewer, larger agents, each reporting
once; no interim reports. (4) Swarms (structured workflows) wait for David's opt-in and, near the weekly limit, for
the reset. (5) Third-party models (OpenRouter) for bulk text tasks whose output a script can verify, and, since 10 Nov 2026,
as the cross-family member of a blind grade, re-derivation check or review (§47); never as the only judge. (6) The heartbeat runs every two hours (5 Nov).

## 36. A blind brief carries its inputs; it never points at the ledgers (5 Nov 2026)
The main session pointed a blind band re-deriver at decision, which quoted C2's model values, so the C2
direction band could not be recorded as blind. Rule: a brief for any blind role (grader, re-deriver, reviewer) pastes
the exact inputs the role needs and lists the files it may open; it never names out/ledger/, a decision id, a review
or a trace, all of which may carry model values. Decision entries keep their numbers (they are the record); blindness
is the brief's job. **Amended 6 Nov:** the literature notes and [PREREGISTRATION.md](PREREGISTRATION.md) carry model values too (41 of 98
targets in the 6 Nov blind-grade workflow came back not blind because the brief pointed at them). A blind grader or
band re-deriver gets the clean excerpts from `blind_excerpts.py` and the primary papers, never the notes or
[PREREGISTRATION.md](PREREGISTRATION.md); the rule and its reasons are in PLAYBOOK §4.4 ("What a blind grader is given").

Addendum (10 Nov 2026): **nor at PLAYBOOK.md**. Graders had been told to read PLAYBOOK 4.4 first; its opening
paragraph tells history and names a clause the model failed (IL1's delay clause), so every IL1 grade made
under that brief was not blind. A grader reads RULES.md, which blind_excerpts.py writes into each excerpt folder
(4.4 from 'Unit.' on, no model outcome); cross_family_grade.py pastes the same text.

## 37. Every open flight blocker has an owner; no blocker waits behind a run (David, 5 Nov 2026)
David, on the flight tab: "If we're stuck waiting for one simulation to run we'll never make progress." He was right:
with flight 1 on three cores, seven of its ten blockers sat unowned, although four needed no CPU at all (audits,
sources) and the CPU ones fit on rented machines. Rules: (1) at every heartbeat, each flight blocker in
`flight_readiness.py` that no agent, job or child session owns gets one, listed in a working note not in this repository AGENTS IN FLIGHT with the
blocker's ref; (2) reading and audit blockers run in agents beside any local job; (3) a CPU blocker that would not fit
on the free cores goes to DigitalOcean (rent.py) or a child cloud session, never into a queue behind the local run;
(4) a blocker whose work has already landed (a registered statistic, a superseded target) is moved in items.py the
same heartbeat, so the list counts only real work. Usage limits (PROCESS 35) still apply: the cheapest owner that can
do the work is chosen, but "none" is not an owner.

## 38. Compute early, read late (David, 5 Nov 2026)
From the rented machines' self-check: a gate has to stop us reading a result, not computing it. Where a short check
(stage 1) gates a long run (stage 2), stage 2 may start beside the check with its outputs **sealed**, and is read only
if the check passes; a failed check costs compute, not wall time. Applies to: independent review -> counted seeds;
detection floor -> real outputs; harness check -> main model run; fresh-eyes audit -> parameter screens (spent seeds
only). Not to: spent-seed GO -> counted seeds where seeds are scarce (a failed GO burns them); a check whose result
changes what stage 2 should be; a check that usually fails. **Sealing is enforced, not promised:** a speculative run
writes under `out/sealed/<gate-id>/`, and the scorer refuses to open it until the gate's approval record exists (the
reviewer's verdict file naming APPROVED, a floor or harness JSON naming PASS). If the gate's conditions change the
simulation itself, the sealed runs are discarded unread and rerun; if they change only reading rules, the sealed runs
stand. Every sealed run is logged (process event) whether it is opened or discarded, so the waste is measured.

## 39. Held-out corpora are a budget (David, 5 Nov 2026)
"We only have so many of those algebra files to work with." A corpus is held out exactly once: the first flight that
reads its outcomes spends it. So: (1) **the ledger.** `holdout.yaml` (since 10 Nov; before it, a working note not in this repository's "Held-out
corpora" table and seeds line) keeps both budgets in one checked registry: each corpus (and each sealed half), what it can
test, and its state (untouched / reserved for flight N / spent by flight N), and every simulator seed range with its use
(spent / burned / reserved / named / free). `python3 ../shared/holdout.py --check` validates it and is in the
pre-commit hook; `shared/semisynth.py` and `data/data_sources.py` read it. Update it in the commit that reserves or spends
anything, with the decision that did it. Never state the budget here: read `python3 ../shared/holdout.py`. (The
2008-09 test labels were never released.) (2) **Develop
on spent data.** Every fix is built and screened on spent corpora (Bridge 2006-07 and assist17 now) and passes its rig
gates there first. (3) **Bundle.** A re-flight waits until the fixes it would test are all through their gates
(e.g. sparse-item pooling and any forgetting-form candidate together), not one flight per fix. (4) **Split before
spending.** Where a corpus is large enough, its learners are split once, by a seeded hash written before any outcome is
read, into sealed halves (e.g. Algebra I 2006-07 into A and B), so one corpus can serve two flights; each half is
spent independently. (5) **Pre-flight on spent data.** The full registered pipeline runs end to end on a spent corpus
before the untouched one is opened, so a harness bug never costs a held-out corpus. (6) **Grow the pool.** The data
expert keeps looking for further untouched step-level corpora (DataShop ASSISTments 2004-07 sets, EdNet, Junyi), so the
budget does not depend on one competition's files.


## 40. Split rehearsals by what the estimator treats differently (5 Nov 2026)
Flight 1's null floor worlds, scored before any real outcome was read, already showed E3 trailing Best-LR by .06 on
items with fewer than 30 training rows (the estimator's MIN_AB threshold): the exact failure the flight then had. It
went unseen because the floor was read only for retention. Rule: every pre-flight, floor and semi-synthetic rehearsal
reports its model-versus-baseline comparison split by item support (items with and without their own parameters) and
by every other structural stratum the estimator handles by a separate branch (cold-start learners, first encounters,
multi-skill steps, help rows), so a branch's failure is visible before a held-out corpus is spent (PROCESS 39).

## 41. Secrets are never printed, and the machine enforces it (David, 6 Nov 2026)
A worker listed the environment with `env | grep` and a redaction pattern that did not match, printing the DigitalOcean
token into a transcript. Fixes, all mechanical: (1) the DigitalOcean key is a proxy-injected network secret
(api.digitalocean.com); no process here holds it and rent.py sends a placeholder; the plain DIGITALOCEAN_TOKEN variable
is removed from the environment; (2) the session's no-secret-print settings (not in this repository), a PreToolUse hook installed at user level by
the session's install-user-guard.sh settings (not in this repository) (SessionStart, and first step of restart recovery), refuses any command that would
print environment values (env, printenv, export -p, declare -x, bare set, /proc/*/environ, echo/printf/print/cat/tee of
a secret-named variable, shell tracing) unless cut to names; (3) the pre-commit hook refuses a staged line that looks
like a credential. Rules for every brief: list names only (`env | cut -d= -f1`), test presence with
`[ -n "${VAR:+x}" ]`, never put a secret on a command line, prefer network secrets for any API this programme calls.

## 42. Never bypass the pre-commit hook (6 Nov 2026)
The gap agent made four commits with `git commit --no-verify` while another session held the index. The hook is where
the credential scan (PROCESS 41) and the data-registry gate live, so a bypassed commit could carry a secret or an
unregistered corpus read. Rule: no `--no-verify`, ever. When the index is busy, wait for the lock to clear (never delete
it); when a commit must reach the remote before machines clone, wait or push the code through an ordinary commit. Every
agent brief that commits says so. Decision records the four bypassed commits and that the checks were re-run by
hand and passed.

## 43. Learn and fix in parallel, inside a compute budget (David, 6 Nov 2026)
David: "with the number of blockers and fixes we need to do I feel like we need to use our distributed computing
resources more wisely (while keeping within a budget of 100-200 or so dollars)". Flight 1's misses were worked one at a
time: audit, then pooling, then item uncertainty, then its marginal form, then the gap term, each waiting on the one
before, on 1-3 local cores, with rented machines used for about $5 in a day. Rules:
1. **Fan out on a verdict.** When a gate reports misses, every miss gets its level 1-4 audit at once (one structured
   workflow), and every miss whose audit is clean gets its candidate fixes registered and run at once, each on its own
   rented machines, not in sequence. Rival fixes for one miss run side by side and are judged by the same rule.
2. **Pre-stage likely fixes.** Before a gate's verdict is read, the candidates for its likeliest failures are written
   and registered, so a NO-GO starts runs within the hour (compute early, read late, PROCESS 38).
3. **Many small machines over one queue.** Independent jobs go to as many droplets as they need (up to about 10 at
   once); the local cores keep the sealed and ledger work. Rented work goes to the shared pool (`rent.py submit`,
   SETUP §4 "The pool"); a machine is started only when the queue holds at least about an hour of its cores' work.
4. **Spend is a ledger with a cap.** `rent.py` records every droplet's cost in out/ledger/compute-spend.ndjson and
   refuses a launch that would take the total past RENT_BUDGET_USD (default 150); `rent.py spend` is reported in the
   daily summary. Budget is spent on decisions, not volume: the bits-per-core-hour line (PROCESS 34) says which rigs
   repay it.
5. **The target is a flight in days, not a month** (David, 6 Nov: "We need flight in a few days, not a month, if
   possible"; speed to flight is one goal, not the primary one, because much downstream work depends on the outcome).
   Every open flight blocker has an owner running at once (the blocker fan-out workflow), not a queue behind the
   pre-flight.

## 44. Spend credits where they buy decisions (David, 7 Nov 2026)

David, 6-7 Nov: "we're burning through usage credits... 33% of the week and we're still on day 1"; "don't stop them
all. Just be judicious"; "let's fix or prime the [helpers] that aren't [efficient]".
1. **Every agent brief starts from `BRIEF-TEMPLATE.md`.** It names the decision the output feeds and its verdict
   strings, what the agent must not read, the prior to commit first, compute and stop limits, the commit pause file,
   and a closing `LEDGER OUTCOME:` line. Workers scored lowest of all agent kinds (68% of known uses useful); the
   template answers the failures behind that number.
2. **At most two agents at once**, small steps done inline, no large fan-out without a stated payoff. Independent
   checkers (adversaries, blind graders, panels) earn their cost most often; prefer them over extra workers.
3. **a working note not in this repository (in the repo) is the dashboard; the claude.ai artifact is a once-a-day snapshot.** a working note not in this repository is rebuilt on every heartbeat and step change at no cost; the artifact gets one upload a day and live/status writes only when running work or a flight result changes (David, 7 Nov: re-uploading after every decision was not the best use of credits). The heartbeat runs every 2 hours.
4. **Articles read for the research leave a source card** (`out/ledger/source-cards.ndjson`, see its README) for a
   later wiki session; this session does no wiki ingestion or alignment (David, 7 Nov).

## 45. Every flight checks the rivals to its primary claim (David, 7 Nov 2026)

Held-out data is scarce, so each flight tests as much as it can (David: "we need to test as many things as we can with
each flight"). Before a flight's registration is final, a fresh agent with no part in the flight's code runs a **rival
sweep** of its primary claim. It lists every other mechanism that would produce the same headline: session effects,
the tutor's own scheduling, curriculum position, item composition, class schedules, and artefacts of the statistic.
For each rival it gives the readout that separates the rival from the claim, using only fields the held-out data
holds, and marks it ANSWERABLE, NOT ANSWERABLE (why) or ALREADY HANDLED (by what). Every answerable rival becomes a
registered check:
- with its prediction written before run-open;
- with a planted-effect floor on spent data, in which the check must tell a planted rival world from a forgetting
  world;
- in the secondary tier, so it is reported beside the primary verdict and never silently drops out.

Rivals that cannot be answered are listed in the report as limits of the result. The sweep runs before the code check,
so the code is checked once with every rival in it. Flight 2 did it late, after the code check, and paid for one more
re-pin and re-check.

## 46. An amendment that changes what a pass means gets its own review (David, 8 Nov 2026)

- Any amendment that changes what a PASS or FAIL means is reviewed by a fresh, independent reviewer (section 7's brief)
  before RUN-OPEN. That covers the verdict rule, the judged statistic, the tiers, a mandatory suffix, the PASS or FAIL
  wording, which readouts can reach the verdict, and the floors or exclusion routes behind any of them.
- Code checks do not count: they read the code, not what the result claims. On flight 2 the amendment review found five
  major problems after two code checks had passed.
- The review's blocking findings are fixed before the run; its conditions are met by commits that descend from it, as
  for the registration review of record. An amendment that only fixes code to match registered text needs a code
  check, not a review.

Addendum (to 46; David, 10 Nov 2026): **the final text of anything sent to David for approval is reviewed as written.** On 10
Nov the main session judged that a design's final section only narrowed a reviewed earlier one and skipped its review;
David asked for it, and the review of the final text found five problems. "It only narrows" is not an exemption. The
review is cross-family (PROCESS 48) and is recorded beside the proposal. Fixes taken verbatim from that review need no
further review; a fix that adds a new rule or mechanism does, and David may ask for one at any time.

## 47. Diagnose a failure before bringing David options (David, 9 Nov 2026)

When a gate, floor, check or run fails or comes out unexpected, the first step is always a diagnosis, not a menu.
David had to say "diagnose first" twice on 9 Nov (G7 on assist17, then G6 on half A) before it became a rule.
1. Start the diagnosis at once, without asking: a worker (or inline work) on spent data and local cores, with its
   prior committed first, no pinned-file edits and nothing sealed opened. Tell David in one short line that the
   failure happened and the diagnosis is running.
2. Bring David the decision only after the diagnosis reports: the cause found (or not), whether the real data is
   exposed, the options that remain, and a recommendation.
3. The exceptions: a diagnosis that would need sealed or reserved data, a pinned-file edit, or scarce credits beyond
   PROCESS 44 goes to David first, as does a failure whose fix is obviously a scope question.

## 48. A second judgement comes from a different model family (David, 10 Nov 2026; numbered 47 on its branch, renumbered 48 at the merge because the main session's 47 is the diagnose-first rule)

David, 10 Nov, after the main session launched a second blind grader that was another Claude agent: "Remember you can
use open router for different models if you want a model from a different family to review it ... Please add this to
the process so you don't take this shortcut again." Two graders of one model family are not independent in the way
the two-grader rule assumes: on this programme's own core-vs-culture coding, two models agreed with each other (kappa
.71) more than either agreed with the human coder (.56-.61). adversary.py (§13) already applied the point to reviews;
grades, band re-derivations and checks did not.

1. **Wherever a rule asks for two independent judgements** (PLAYBOOK 4.4's two blind grades, a second band
   re-derivation, an independent review or code check of a registration), at least one of the two comes from a
   model family different from the other's, through shared/llm.py (OpenRouter; provider pinned, zero data retention,
   cached, the served model recorded). A same-family pair may still be run, but it does not satisfy the rule alone.
2. **The cross-family judge gets the same evidence**, not a thinner version: the same clean excerpt or grade-free list,
   plus the primary papers' text (extracted from the PDFs David supplies or from open full text, pasted into the
   prompt, with page markers). Its record names the model slug, the served model and provider, and the read level it
   actually had. A grade made from excerpts alone is marked read_level EXCERPT and cannot lift a grade on its own.
3. **Blindness applies unchanged**: its prompt carries no model value and no other grader's grade.
4. **It is not a human.** A construct a model coded still needs a human reference (CLAUDE.md); a second model family
   does not supply one.
5. **Reconciliation is unchanged**: two graders of different families who agree put a grade in force; when the
   same-family pair and the cross-family judge disagree, the clause takes reconciled grade over all blind
   grades and the disagreement is listed for David.
6. **Default model**: openai/gpt-6-sol (adversary.py's), checked with shared.llm.preflight before a run; another
   family is chosen when the first judge was not a Claude model.


## 49. Freeze and check the whole pinned set before a long gate run (David, 16 Nov 2026)

On 15-16 Nov G5 (the 9.5-hour full-path rehearsal) ran before the outside code check of the complete pinned set. That
check then found real defects in a pinned file, every fix voided G5, and G5 had to run again. The order was ours: the
earlier code checks each covered one change, and queued the remaining checks after G5.

1. **A long gate run (G5, or any run over an hour whose record hashes pinned files) starts only when** the outside
   cross-family code check of the COMPLETE pinned set reads CODE CHECKED at the current pins, and the pins are frozen
   until the run's record is committed. A check of one change does not count.
2. **Order:** code checks and reviews of everything pinned, fixes, re-checks, freeze, then the long run, then the
   registration. Not the reverse.
3. **Before deciding a fix to a pinned file, say its cost first:** the long runs it voids and their hours go to David in
   the same message as the finding, before the fix is made.
4. **After the freeze, a finding in pinned code restarts the long run only if it is a real defect.** A finding that
   fails closed (refuses something it could have allowed) is recorded as a limit, not fixed.
5. A long run may be started early, beside a last narrow re-check, only as a stated gamble with the restart cost said
   (as on 16 Nov).

## 50. A check made moot by finished work is dropped by a decision, not re-run; time a gate before a long read (David, 18-19 Nov 2026)

Flight 2's G5 (the full-path rehearsal) exists to stop the full run failing. It was still being re-run after the full
run had finished, at hours of cost, and David called the order backwards. Then the primary read spent hours re-running
the full gate (about 110 s) before each of about 450 sealed files, with no checkpoint, because no one had timed one gate
check against the number of opens.

1. **When finished work has made a preflight check moot,** the check is not run again to tick a box. A decision drops
   it or waives it as a reported technical exception, saying what it would have protected and why that no longer
   applies. The result is reported with the exception, not delayed for it.
2. **Before any read or long run that re-checks a gate per item,** time one gate check and multiply it by the number of
   items. Say the total, and whether it has a checkpoint, before launching. A design whose checks alone run for hours
   goes to David with a faster equivalent (launcher: full gate at the start, on any fingerprint change, every
   30 minutes and at the end).
3. **A rehearsal that skips a step does not time that step.** G5 skipped run_open, so it never measured the per-file
   gate cost. Name the steps a rehearsal skips when it is used to predict a run's time.
