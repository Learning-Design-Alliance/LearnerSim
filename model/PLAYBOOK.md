# Model-update playbook

First written 4 Nov 2026 and in use since (sections say when they changed). The working procedure for changing the whole-learner simulator: what to work on, how to decide
what kind of problem a miss is, and the states a change passes through before it is adopted or pruned. PROCESS.md
keeps the rules and their history; this file is the route through them. It is meant to change as we learn what works,
and §9 says how.

Built from two reviews written for it: an audit of our own record (284 ledger rows,–, PROCESS.md; scratch
copy `reviews/2026-11-04-playbook-internal-audit.md`) and a review of how other fields settle models
(`reviews/2026-11-04-playbook-external-review.md`: engineering V&V, history matching, climate tuning, pattern-oriented
modelling, economics calibration, metrology, sensitivity analysis, ABM docking, cognitive modelling). Several of that
review's cornerstone sources are read SECONDARY; their details are checked before a rule here leans on them.

**Standing principle (the maintainer, 11 Nov): model the fuzziness, do not gate on it.** The research we build on is fuzzy in its concepts, theories, methods, age ranges, context alignment, results and reporting. Where knowledge is not hard, carry it as uncertainty (intervals, Gaussian processes, Bayesian probabilities, forecasting horizons) that narrows as evidence arrives, instead of a pass/fail gate or a hard rule that stops work because validated tests, clean age bands or fully labelled data are scarce. Hard gates stay only where the thing is hard: data terms, sealed and reserved data, the flight hold, pre-registration and controls. Every reading reports its interval and the probability of the claim beside any verdict string; a target short of an on-age estimate carries widened uncertainty rather than being dropped. Existing registrations change by amendment.

## 1. The core idea: say what kind of miss it is before touching anything

A target that misses can be wrong at seven levels. Test them in this order, cheapest first; **constants are not
touched until levels 1–4 are ruled out**.

| # | Level | What is wrong | Cheapest test | Our share of misses (284 rows) |
|---|---|---|---|---|
| 1 | **Target** | wrong age, source, statistic, or band derivation | blind target review; re-derive from the source table | 34 |
| 2 | **Harness** | the simulator computes a different estimand (latent vs observed, reliability, controls, timing, scoring rule) | estimand comparison field by field; planted-value test | 42 |
| 3 | **Arithmetic** | a derivation, conversion or rounding is wrong | recompute from unrounded inputs; a second reader | 21 |
| 4 | **Code** | the model does not do what its spec says | byte-identity off; checks.py; closed-form cases | 16 |
| 5 | **Parameter** | a constant is off, and the band is reachable | a fit by a rule written first, on spent seeds | 27 |
| 6 | **Form** | the mechanism's shape cannot reach the band | the signs below | 77 |
| 7 | **Theory** | a different mechanism explains the data | rivals separated by a data test | 7 |

Plus data/positivity (12) and process slips (20). About 60% of our role and band decisions were level 1–2 fixes,
not model changes.

**Signs that a miss is form, not parameter** (stop tuning when any holds):
- one knob moves two rows in a fixed ratio, so no setting reaches both centres (c_A and r(value, pre) with
  ach_to_value);
- the only qualifying setting is an edge fit (within 1 SE of a band edge) or a grid end;
- the knob barely moves the row (V8F_H: a 2.8-fold change moved stability .068);
- successive candidates fail on different single rows (the v8f/v8g line: 16 attempts, 1,080 runs, 0 adopted);
- in history-matching terms, the non-implausible set is empty, or a match needs a large inflated discrepancy.

**Hill-climbing versus hill-switching.** Tuning (level 5) climbs the hill we are on; it is right only when 1–4 are
clear and the band is reachable. Checks at levels 1, 2, 6 and 7 can move us to another hill. In our record candidate
runs yield about 3.9 gain/h and traces 3.5; blind target reviews about 64, repo-memory 52, same-family reviews 29,
measurement checks 24 (recorded rows only; the reconstructed rows inflate the gaps two to four times, but the order
holds).

## 2. Roles

| Who | Owns |
|---|---|
| **Orchestrator** (the main session) | the state of every item, triage, calibration decisions (PROCESS 19b), the logs |
| **repo-memory** agent | what the repository already holds, tried, decided or rejected |
| **data-expert** agent | what data exists (held or not), its shape and grain, verified fields, access, licence, blockers |
| **Blind target reviewer** | whether a band is right for our ages and our statistic; never sees simulator output |
| **Same-family reviewer** | a design or result, read cold |
| **Cross-model adversary** (`adversary.py`) | the strongest objections, from another model family |
| **The data** | rival mechanisms, through a pre-stated test |
| **the maintainer** | scope, rule structure, §10 conflicts, explain-back; never calibration |

## 3. The states

Every item (a miss, a target, a mechanism, a dataset question) is in exactly one state. Each move is one event in
the item ledger (`python3 items.py --add`, `out/ledger/items.ndjson`), naming its evidence and the decision-log ids it
rests on; `--export` feeds the progress map on the dashboard. a working note not in this repository's in-flight list is the prose view of it.

```
NOTICED -> TRIAGED -> EXPLAINED -> DESIGNED -> REVIEWED -> DATA-TESTED -> BUILT -> CALIBRATED -> SCREENED -> REGISTERED -> ADOPTED
                \-> (level 1-2: TARGET/HARNESS FIX -> STAGED -> applied at the next registration)
                 \-> PARKED (blocked; the blocker named)      any state -> REJECTED or PRUNED (with the reason)
```

| State | Entry | Work | Exit (artefact) | Decider |
|---|---|---|---|---|
| **NOTICED** | a row fails, a review objects, a source or a datum disagrees | log it | ledger row with a prior | orchestrator |
| **TRIAGED** | noticed | run the §1 ladder from the top; ask repo-memory and the data expert in parallel | the level named, with the test that ruled out the levels above it | orchestrator |
| **TARGET/HARNESS FIX** | level 1 or 2 | blind target review or measurement check; then the adversary | a staged role event (STAGED_* in targets.py), never applied mid-line | blind reviewer + adversary |
| **EXPLAINED** | level 5–7 | a trace that decomposes the row into its paths; name rivals (§21) | `traces/<topic>.md` with the carrying path and its share | orchestrator |
| **DESIGNED** | explained, form or theory | design note: equations, sources per term, predicted rows, switch, constants, a discriminating test; memory read first | `reviews/<date>-<topic>-design-note.md` | orchestrator |
| **REVIEWED** | designed | same-family review and the cross-model adversary; amend | amendment answering each objection | reviewers |
| **DATA-TESTED** | reviewed, and rivals differ on something data can show | pre-stated test with a detection floor and positivity; data expert's ranked list worked down | study folder with MEMORY.md, the verdict under the pre-stated reading | the data |
| **BUILT** | admissible | switch default off; byte-identity; checks.py; constants registered with fit rules | commit; checks pass | orchestrator |
| **CALIBRATED** | built | fit by rules written first, on spent seeds; frontier shown when two rows pull against each other | `traces/<switch>_fit.md`; decision event | orchestrator (19b) |
| **SCREENED** | calibrated | every pattern under the gated harm rule; test rows vs fitted rows kept apart | harm table; paired differences vs rivals on test rows | rule |
| **REGISTERED** | screened, reviewed | preregistration with frozen arm choice, fresh seeds | PREREGISTRATION entry; prior row | review + the maintainer where §10 applies |
| **ADOPTED** | counted batch passes | apply staged corrections that ride on it; update the registries and rebuild a working note not in this repository (STATUS retired; board history paused) | verdict event | rule |
| **PARKED** | a blocker only a person or time removes | put it on the maintainer's list with what it unlocks | a working note not in this repository entry | orchestrator |
| **REJECTED / PRUNED** | a test or a rule says so | record why; keep the history | decision event | rule or reviewer |

Two rules on transitions:
- **No skipping downward.** An item reaches CALIBRATED only through TRIAGED with levels 1–4 cleared.
- **Convergence stop.** After two counted batches, or three calibration rounds, that fail on different single rows,
  the item returns to TRIAGED at level 1 (target/harness null, then a form diagnosis). It is never redrafted again
  at level 5. (The value line would have stopped about three batches earlier.)

## 4. Targets

### 4.1 Finding and recording a target
A target is a record, not a band in a tuple. Each carries (the external review's metrology and climate practice; the
adversary's source-to-harness mapping):
- **source** (citation, table, page; read level) and **licence**;
- **estimand**: population and age, unit, instrument and its reliability, timing and lag, contrast, controls,
  estimator, observed or latent;
- **harness mapping**: which simulator statistic computes it, and every field where they differ, with a stated
  conversion or a declared mismatch;
- **type**: *constant* (a scalar: an r, a d, a share), *sign* (direction only), *ordering*, *distribution* (a spread
  across people or items), or *function* (a curve over age, lag or dose: forgetting, an age gradient, fade-out);
- **uncertainty**: the source's SE, our Monte Carlo error, the reference's own reliability (the ceiling), and the
  declared mismatch;
- **age status**: on-age, partly, off-age (with the transfer argued or report-only);
- **role, set before any fit**: *tuned* (a fit uses it), *held-out* (a test; never used to choose anything),
  *diagnostic* (reported, never decides).

How to tell constant from distribution from function: if the source reports one number for one population and
contrast, it is a constant; if it reports a spread or a set of quantiles, a distribution; if it reports the same
statistic at several ages, lags or doses, a function, and the simulator is judged on the curve, not one point (the
TIMSS age slope is a function target, not a calibration constant).

### 4.2 When no published target exists
Ask the data expert for datasets that carry the estimand (one ranked pass, PROCESS 23). Compute the target from the
data with the source's estimand defined first, a detection floor, positivity, and the data's own reliabilities.
A computed target is labelled as ours, with its data and code.

### 4.3 Pruning targets
A target is retired (recorded, not deleted) when its source cannot be traced, it duplicates another of the same
estimand, it constrains no constant, or no age-appropriate version can be defended (report-only). Track the
headline count of **counted, credited, age-matched, discriminating** targets beside the pass counts, so one-way
pruning toward report-only is visible.

### 4.4 Grading a target's evidence (the main session's proposal, 5 Nov 2026, as calibrated by; built as `target_grades.py`)
The maintainer, 4 Nov: "we're going to have lots of issues where the research target is hazy due to poor methods or low p
values, etc. we'll want to have a good way of handling that in the future." Until now a target's role (acceptance
test, fit-only band, report-only) was set case by case, twice after the model's result was known: made IL1's
delay clause report-only knowing it was the only clause the model failed. The honest version already existed: on 2 Nov
a reader who could not see the model's values graded that clause from the source alone (K49 DI6, p = .09). This
section makes that the procedure. `target_grades.py` holds the rules; `target_registry.py --check` enforces them.

- **Unit.** Each clause of a target is graded separately: its direction (`dir`), its size (`size`), a null
  (`no-effect`), and any interaction ("more so after a delay") or ordering. A key's band tests its dir, size and
  no-effect clauses, so the key is only as firm as the weakest of them; interaction and ordering clauses are judged by a
  pattern rule, never by the key's band.
- **Two properties per clause.** The **evidence grade** says how well the source establishes the clause. The
  **band adequacy** says whether the band the code scores excludes the no-effect value (`adequate`, `admits-null`,
  `null-clause` for a no-effect clause, `no-band` for an interaction or ordering). They are separate: a strong source
  scored on a band a null world passes (AT4_r: children r [sealed] [[sealed], [sealed]] on a band [0, inf)) has firm evidence and an
  inadequate band, and is not hazy. Round 1 conflated the two; both blind graders flagged it.
- **Grader and timing.** Two graders, each grading from the source alone and from a grade-free list
  (`target_registry.py --grade-worklist --blind`: ids and clause text only), having seen no model output for the target
  (not `out/`, not `traces/`, not a review or ledger row that quotes the model's values). The grade is recorded before
  the target is first scored. A grade written or changed after a model outcome for the target has been read is in force
  only with two blind grades by different graders, both recorded. At least one of the two graders is from a different
  model family than the other (PROCESS §47, the maintainer, 10 Nov 2026): two Claude graders do not make the pair.
- **What a blind grader is given (6 Nov 2026).** The clean excerpt for each target (`blind_excerpts.py`, one file per
  target under `blind_excerpts/<date>/`) and the primary papers it names; nothing else. Never the literature notes
  (...), [PREREGISTRATION.md](PREREGISTRATION.md), targets.yaml or the full `--grade-worklist`: the notes and the
  preregistration interleave source values with the simulator's, and on 6 Nov a brief that pointed graders at K14, K15,
  K22, K25, K40, K42, K51 and [PREREGISTRATION.md](PREREGISTRATION.md) rows left 41 of 98 targets with a grade marked blind: false (106 of
  200 clauses pending; `out/audit/blind-grades-2026-11-06-reconciled.md`). The builder keeps only the record's source
  side, the cited note passages and the pattern row's source cell, removes every line or table cell that may quote a
  simulator, model, run or base value, logs each removal by location only, and refuses to build if its detection floor
  (the 6 Nov breach lines and planted lines) is not met or a finished excerpt still flags. A grader who needs a passage
  the excerpt removed reads the primary paper. The excerpt lists the clause ids to grade, so both graders grade the same
  clause set (on 6 Nov they defined theirs independently, and 24 clauses were single-graded). A grader who reads anything
  outside the excerpt and the primary papers records it and marks the grade blind: false.
- **Reconciliation.** Where the two agree, that grade; one step apart, the weaker; contested against hazy,
  hazy (never credit); further apart, or contested against firm or soft, contested. Earlier grades are kept under
  `superseded`, never deleted.
- **Evidence criteria.** acceptance criteria stand: a printed interval, an identified estimand and an
  age-appropriate measure (its fourth, a null world that fails the band, is now the band adequacy). Evidence is hazy
  when any of these holds (codes used in `basis`):
  - CI0: the interval includes zero, or p ≥ .05;
  - N: a small n, or one study with no replication;
  - ID: the design does not identify the estimand (a correlational source standing in for a causal clause; the
    researcher's own instrument, or a construct a model coded with no human reference; a statistic that regression to
    the mean or test error produces on its own);
  - AGE: an age or population mismatch;
  - FORK: clear signs of a forking path (several outcomes, one reported; a corpus dropped from the band);
  - QUAL: no quantity printed (a qualitative or theory source).
  NULL (the band admits the no-effect value) is a band code, not an evidence code. Evidence none of the other codes
  touches is firm; evidence that is sound but leaves only its direction secure (no interval on the subset; ages pooled
  with the model's inside) is soft.
- **Grade and band to role.**
  - **firm evidence, adequate band:** an acceptance test, counted pass/fail;
  - **firm evidence on a band that admits the null, or soft evidence:** a fit band, never an acceptance test. A firm
    or soft clause whose band admits the null also gets a **band re-derivation task**: the band comes from the source's
    printed interval, written by an agent who has read no model value for that target, before any is read, and applied
    from the next registration. Once it applies, a firm clause on it is an acceptance test;
  - **hazy:** report-only, always printed;
  - **contested:** the sources disagree; both are carried and flagged, as PROCESS 27 does.
  Every hazy or contested clause prints its counterfactual: what the verdict would be if it were counted
  (`score.py`, a registration with `target_registry` on).
- **Temporal scope (4 Nov; restored by, 12 Nov).** A band re-derived from a source's interval must also
  match the estimand's temporal scope, and the re-deriver checks it before writing the band. State both: the source's
  (a cross-sectional level, accumulated over the learners' history; a change over a stated period; a prospective,
  prior-controlled effect) and the simulator statistic's (how long the run lasts, and the state it starts from). A level correlation
  accumulated over years, which also carries the reverse path, is not a band for a simulator statistic whose run starts
  from a near-uniform state, or with the trait independent of attainment, and runs a year or two: the source's interval
  transcribes correctly and still answers another question. Then either convert, with the conversion argued from the
  estimand alone (never from the model's value) and written beside the band, or keep the sign band and record why
  (`harness.mismatches` field `contrast / timing`, `handling: declared`; `uncertainty.declared_mismatch` "sign check
  only"). `target_uncertainty.staged_block` refuses a staged band on a sign-band record that declares either, and on any
  key a decision has returned to a sign band (`SIGN_BAND_DECISIONS`). AT4_r lost this once: re-derivation
  copied Sisk 2018's children [.16, .23] and checked only disattenuation; returned it to a sign band; the staged
  view took the band_task band anyway and the target reached a registration on it (audit
  `out/audit/at4r-miss-audit-2026-11-12.md`).
- **Downstream.** Only an acceptance-test key passes or blocks a counted test, readiness or a flight
  (`flight_readiness.py`, revision 5 of flight.yaml). A fit band or report-only key never blocks and never credits; a
  subsystem whose criterion (d) is met only because none of its targets is a test is flagged `d_vacuous`. Ungraded keys
  are read as before. **(the maintainer):** from the next registration, STATUS.md's headline and the no-harm rule count
  only patterns whose graded deciding keys are real tests (`status.py --graded`, `Spec.graded_scoring`); every other
  graded pattern is printed as fit-only or report-only with its counterfactual, its harm is reported but never vetoes,
  and the first registration under the rule prints the old and new headlines side by side. A pattern mixing real-test
  and other graded keys is judged on its real-test keys alone in the headline; its harm does not veto until a harm gate
  on those keys alone is built. Flag off, both outputs are unchanged (dry run in traces/target_grading_pilot.md).
- **Upgrades.** A hazy clause becomes firm only through new evidence: a replication, or a better-designed source,
  named in `upgrade_source`. It never becomes firm because the model passes it.

Records: `clauses: [{id, text, grade, reconciled, band_adequacy, role, grades: [{grader, graded_by, graded_at, blind,
grade, basis}], status, decision, counterfactual_print, band_task, superseded}]` under each target in `targets.yaml`.
A target with no `clauses` block is ungraded: listed by `--grade-worklist` (held-out first), never a failure, so the
list shrinks as grading proceeds. Plain `--grade-worklist` shows grades and warns that it does; a blind grader gets
`--blind`. Pilot and round 1 (5 Nov, the 40 held-out targets): `traces/target_grading_pilot.md`. Round 2 (6 Nov, the 98 tuned and diagnostic targets; `pending` says what each pending clause
waits for, `declined` records a grader who would not grade): `out/audit/blind-grades-2026-11-06-reconciled.md`.

## 5. Mechanisms: from literature to verified code

1. **Literature.** A strand reads the sources (read level per claim) and states the mechanism and its rivals.
2. **Formalise** on one page: equations, each term's source, what each predicts for every target, and a
   falsification signature (what result would sink it).
3. **Prior-predictive and recovery checks** (cognitive modelling practice): can the targets tell the rivals apart
   at our sample sizes? If not, the outcome is "undecidable with these targets", and the item goes to the data
   expert for a discriminating dataset.
4. **Data test** of the point the rivals disagree on (TIMSS for the value age trend; the P3 exposure gate for memory).
5. **Code.** A switch, default off, byte-identical when off; checks.py tests; closed-form cases where the math
   allows (a single agent with known inputs, a linear-Gaussian case with a known correlation); Monte Carlo error that
   shrinks as N^-1/2.
6. **Math verification.** Every derivation in a design note is re-derived by a second reader before it is used
   (the R2 Q error of 4 Nov); predicted rows are compared with the first runs, and a large gap stops the item.

## 5b. How certain is each formula: the model map

Every mechanism (each learning-theory formula in world.py, and each candidate) carries a certainty record in
`mechanisms.yaml`. The records roll up into the model map: which theoretical elements need focus, what may be causing
their problems, and what would move each toward certainty, including what will take months or years.

**What the equation establishes is kept apart from where it has been shown to hold.** The equation and its sources
say what the mechanism claims. The *conditions* say under which circumstances that claim has evidence (ChatGPT
review, 4 Nov):
- **Assessment support:** which tasks, components and contexts were actually observed in the evidence.
- **Performance regime:** typical performance, or performance under favourable conditions (supported, tested,
  motivated).
- **Measurement assumptions:** how reliable the observations and scoring were, and whether the evidence is observed
  or latent.
- **Temporal scope:** current competence, or later performance after forgetting or further instruction, and over
  what lag.
- **Population and context:** ages, countries, school systems, platforms.
A claim outside its conditions is an extrapolation, and is labelled as one wherever the model is used.

**A state claim is not a performance claim** (ChatGPT review, 4 Nov). "A 95% posterior probability that the learner
meets the algebra mastery criterion" is P(state > criterion | evidence). "A 95% probability of completing an
unfamiliar algebra task under exam conditions" is the posterior predictive P(correct | task ~ D, context C, lag t) =
∫ P(correct | state, task, C, t) p(state | evidence) d(state). The second needs three things the first does not:
- a **task distribution** D: which components, how unfamiliar, how far the transfer;
- a **performance context** C: exam or practice, time, supports;
- a **validated observation model**: how a state produces a response (slip, guess, item difficulty), plus
  forgetting over t.
The two coincide only if the response were deterministic at the threshold, which it never is. So:
1. Every model output and every target carries a **claim type**: *state* (latent, against a named criterion) or
   *performance* (observed, with its D, C and t named).
2. The harness never fills one from the other without a validated observation model between them.
3. A performance claim cannot reach C5 until the observation-measurement and state-estimation mechanisms are
   validated for its D and C. Those two mechanisms are prerequisites of every performance claim, and their focus
   score counts the claims that depend on them.

**An aggregate criterion is a claim definition, not a model result** (ChatGPT review, 4 Nov). A domain-level mastery
criterion summarises components, and how it summarises them depends on what the claim is meant to say:
- a **weighted average** of component states (compensatory), for summarising competence; the weights are stated
  (curriculum share, say) and justified by the use;
- a **minimum over essential subskills** (conjunctive), for readiness claims ("ready for the next unit"), where one
  missing prerequisite matters;
- a **task-specific criterion**: performance on a named task distribution, which is a performance claim (above).
These are alternative definitions. The November 3 model establishes none of them over the others, and none is
tested by fitting. Keep this apart from the *model* question of how a task uses components (conjunctive or
compensatory responding: the response mechanism's per-task conjunctivity), which is empirical and testable. Rules:
1. Every state claim names its aggregation rule (weights, or the essential set and threshold) and the use that
   justifies it.
2. Where the rules disagree for a learner (a high average with an essential subskill missing), the model reports
   each, and the disagreement itself is shown, never resolved silently.
3. A target or harness statistic that reads "mastery" says which definition its source used. A mismatch with the
   harness's definition is a level-2 (harness) mismatch in the target's mapping.

**Posterior uncertainty is not construct uncertainty** (ChatGPT review, 4 Nov). There are two kinds:
- **Posterior uncertainty:** what we know about a learner's latent state *under the model*. It shrinks with more
  observations.
- **Construct and generalization uncertainty:** whether the modelled state and the tasks observed represent the
  competence claimed. More observations of the same task type do not shrink it. Only three things do:
  - *task coverage*: observing the facets the claim covers;
  - *construct representation*: the state has a dimension for each facet;
  - *external validation*: agreement with an outcome measured independently.
A posterior can be very narrow while the construct is poorly specified: certain about routine equations, with no
evidence on modelling novel situations. The claims equation conditions correctly, but it does not show that the
conditions for generalising have been met. Rules:
1. Every claim about a learner reports both: its posterior width, and a **coverage statement**. The coverage
   statement says which facets of the claimed construct were observed (by task type and component), which have a
   state dimension, and what external outcome it has been checked against. Without a check: "none".
2. Beyond coverage the claim is **not established**. The posterior's width is never carried to facets that were not
   observed or are not represented.
3. (Support, below, is reported beside coverage.)

**Confidence is not support** (ChatGPT review, 4 Nov). A model can be confident because its assumptions strongly
constrain the answer. That does not make the evidence sufficient for the claim. Every claim carries a **support
tier**:
- **Direct:** substantial direct evidence on the claimed facet.
- **Inferred:** supported mainly through related competencies via the model's structure (prerequisite links,
  coupling, a general factor, priors).
- **Insufficient:** the evidence is too sparse, or the claim lies outside the model's conditions.
How the tier is assigned:
- split the claim's posterior precision into the share from direct observations of the facet and the share from
  priors and structural links;
- recompute the claim with the links cut, or the prior widened. A claim that holds only with them is *inferred*,
  however narrow its posterior.
- Thresholds for "substantial" are set per claim type, from a recovery study at realistic observation counts, and
  written before use.
The tier, the coverage statement and the posterior width are reported together. None of them stands in for the
others.

4. The simulator is held to the same rule. A close fit to many targets is posterior-like certainty about constants.
   It does not establish the constructs, which is why C5 (held-out, mapped targets within conditions) and C6
   (another dataset, population or replication) sit above C3 on the ladder. Each mechanism's record states its
   construct coverage: which facets of the theory its targets actually observe. It also states its support: how
   much of its rung rests on data (sourced or fitted constants, data tests), and how much on judgement constants
   and structural assumptions (constants.yaml roles). A mechanism calibrated mostly through judgement constants is
   confident, not supported.

**Certainty ladder** (each rung needs the one below; the record names the evidence for each rung reached):

| Rung | Meaning | Evidence that reaches it |
|---|---|---|
| C0 | Stated | the equation is written, with a source for each term |
| C1 | Specified | rivals and a null named; a falsification signature; conditions written |
| C2 | Verified | code matches the spec: byte-identical off, closed-form cases, checks.py |
| C3 | Calibrated | its constants fitted by pre-stated rules, without edge fits |
| C4 | Discriminated | a test (pattern, ablation or data) separates it from its rivals |
| C5 | Validated in scope | held-out, fully mapped targets pass within its conditions |
| C6 | Robust | holds across a second dataset or population, or a pre-registered replication |

Each record also carries:
- **performance:** its held-out targets and how many pass, the misses attributed to it, and the playbook level of
  each miss;
- **influence:** how many targets and other mechanisms depend on it, from ablations;
- **suspected causes:** for each open miss, the level suspected and the rival that would explain it;
- **next step to the next rung**, with its **horizon**:
  - *now*: a trace, a review or a screen;
  - *weeks*: a data test on data we hold or can download;
  - *months*: a dataset that needs a request, or a reanalysis;
  - *years*: new data collection or an experiment;
- **what it needs from people:** a sign-up, a data request, an experiment design or a partner school.

**Focus** = influence × (distance to C5) × open misses. Within the top of that list, the cheapest step that moves a
mechanism up a rung comes first, and long-horizon steps are started early, because they take longest.
*Built 4 Nov:* the records are `certainty:` blocks in `mechanisms.yaml` (29 mechanisms); `mechanisms_registry.py
--check` (rivals and null, rung evidence, conditions, next step, targets and constants that exist, computed fields not
stale) and `--export` (out/ledger/model-map.json, with per-target claim type and aggregation and the coverage matrix).

**Validation hierarchy: isolated, then subsystem, then integrated** (the maintainer, 4 Nov: get the parts with fewer
dependencies right before integrating them). A mechanism is tested at three levels, and its rung is reported per level:
- **isolated:** the mechanism alone, its inputs driven by a harness (planted state, a fixed schedule, inputs replayed
  from a full run, or real data), judged against a target of its own;
- **subsystem:** its block (a near-decomposable group of mechanisms) run together, the rest of the model driven;
- **integrated:** the whole simulator against targets.yaml (the certainty rung above).
Isolation comes first: a miss at the integrated level cannot be attributed while the parts have never been checked
alone, and a pass there can come from parts compensating for each other. A rung reached integrated says nothing about
the levels below it, so `validation_levels` in mechanisms.yaml records all three (`isolated` and `subsystem` stay
`none` until an isolation test has reported; `isolation.harness` says exists, planned or none). The blocks, the buses
between them, each block's boundary inputs and the ranked harnesses come from `subsystems.py --export`
(out/ledger/subsystems.json: a static read/write graph of world.py, the ablation graph, a modularity split). The
first isolation tests are a separate programme study and the state-estimator recovery test (accepted 5 Nov).

## 5c. Untangling a coupled model for testing

The mechanism graph is one strongly connected component of 25 mechanisms (out/audit/graph-analysis.md). Some of
that is how learning works (reciprocal loops across time), and some is how the code is written (shared locals and
same-step reads). Method (reviews/2026-11-04-tangled-systems-review.md: climate component runs, systems-biology
timescale separation and sloppiness, econometric identification, co-simulation, cross-lagged panels):
1. **Classify every edge:** causal or implementation; same-step or lagged, with its timescale and sign. The
   causal same-step subgraph must be acyclic, or each of its loops is named as a deliberate simultaneity.
2. **Refactor shared buses into declared interfaces**, as a climate model's coupler does. Run under two update
   orders within a step: any statistic that changes reveals a hidden same-step loop.
3. **Force components with observed data**, as AMIP forces the atmosphere with observed sea temperatures. Test
   retroactivity: attaching the downstream consumers must not change a component's output. Keep an all-off control
   run, so drift is not read as an effect.
4. **Separate timescales.** In tests, replace fast mechanisms by their steady state and confirm the slow dynamics
   hold.
5. **Report stiff parameter combinations, not every constant.** Many-parameter models are typically sloppy: only a
   few combinations are pinned down. Poorly constrained constants are reported as such, never as calibrated.
6. **Every edge carries a timing or exclusion restriction**, written before it is estimated. Each mechanism needs an
   exclusion target, an output only it writes. Reciprocal effects are compared against within-person estimands
   (random-intercept cross-lagged models), signs are checked at each lag, and predictions under a new policy carry
   the Lucas caveat.

## 5d. Test rigs: from balsa prototype to flight test (the maintainer, 4 Nov 2026)

Learning theories are screened through rigs of rising cost, so that only the best candidates reach the expensive
ones. A candidate theory, rival or connection that fails a rig is retired there, with the reason recorded. One
that passes moves to the next rig; passing a cheap rig never stands in for a later one.

| Rig | What it is | What it can rule out | Cost |
|---|---|---|---|
| **0. Balsa prototype** | the signed causal graph and arithmetic, no simulated learner (`balsa.py`) | impossible signs; rivals no observational target can separate (Markov-equivalent); unreachable bands (path-product bounds); unidentifiable constant combinations; implied independencies a dataset could refute | seconds |
| **1. Wind tunnel** | one phase block run alone, its boundary inputs driven by planted state, a fixed schedule or real data | a block that cannot reproduce its own targets when everything around it is held fixed | seconds to a minute |
| **2. Scale model** | the whole model at N = 500 (`windtunnel.py`; the PROCESS section on it calls it the wind tunnel) | screening many variants on the statistics proven safe at that size | about 2 minutes |
| **3. Full model** | the whole model at full size on spent seeds | harm to any pattern, calibration, held-out rows | about 4 minutes a run |
| **3b. Pre-flight check** | a registration on the simulator: fresh seeds, pre-stated, reviewed | the counted verdict on the simulator's own targets | hours |
| **4. Flight test** | the real-world test: a registered, pre-stated prediction on real learners' data the model was never fitted to (the maintainer, 4 Nov: "take it for a test flight in the real world"); scoped narrowly, one hop at a time, in `flight.yaml` | whether the model predicts real learners | days to weeks |

The simulator registration (rig 3b) is the pre-flight check: a flight test requires one first, on the subsystems the
flight needs (`flight_readiness.py`, "airworthy for this hop").

**Readiness words** (flight.yaml revision 8; the maintainer, 6 Nov: "we're 0 of whatever ready for flight but we're still doing
flight tests"). A flight's status is `planned`, `flown-failed` or `flown-passed`; the next flight is the first not
flown-passed, so a failed flight is next again as its re-flight (new corpus, the fix bundle). Each subsystem the flight
needs is one of three words, computed by `flight_readiness.py`:
- **READY**: no open item on its in-cone mechanisms or its proxy targets.
- **CLEARED-FLAGGED**: open items, but it flies with its uncertainty disclosed (a mechanism in a flagged uncertainty the
  flight accepts, `fly_flagged`). Its open items are **flagged gaps**: flown with disclosure, never blockers.
- **BLOCKING**: open items and not cleared. Its open items are **blocking items**.
- NOT NEEDED: no mechanism in the flight's cone.
The flight **CAN FLY** when no subsystem is BLOCKING, and then says what it still waits on (the pre-flight, the corpus
split, a review); otherwise it is **BLOCKED BY <n>**. No view prints one "N blockers" count mixing blocking items and
flagged gaps. The dashboard's Overview tab is the only place readiness and progress numbers are shown;
`computed.summary.flight_headline` is the sentence it and the daily summary print (`flight_readiness.py --headline`),
and `flight_readiness.py --views` fails when any view disagrees.

Rules:
- **Every new theory, rival or connection starts at rig 0.** A rival pair the balsa prototype shows to be
  Markov-equivalent is never taken to data as if a corpus could separate it (the P3 lesson, PROCESS 26).
- **Validate the rig before trusting it.** Rig 0 is checked against observed ablation signs and the known answers
  (P3 indistinguishable; c_A coupling the two value rows). Its failure regions, such as thresholds and heterogeneity,
  are listed, and a theory whose behaviour lies there skips to rig 1.
- **The funnel is logged.** Each candidate's furthest rig and why it stopped there goes in the item ledger, so the
  record shows how many candidates each rig removed and at what cost.

## 5e. The gates: when to run each rig, what it may decide, when to pass on (the maintainer, 4 Nov 2026)

Each rig is a gate. A candidate (a theory, rival, connection, constant change or fix) enters a gate only when it
meets the entry rule, and leaves it in one of three ways: **passes** to the next gate, is **retired** (with the
reason recorded), or is **parked** with a named blocker. A rig may only decide what its row allows; anything else
it finds is a proposal for the next gate. The discovery ledger refuses an entry whose effect the rig may not decide
(`discovery_ledger.py`, `RIG_MAY_DECIDE`). The rule for each gate is written before it runs (PROCESS: pre-register).

| Gate | Run it when | It may decide | Passes on when | Retires when |
|---|---|---|---|---|
| **0. Balsa** (graph and arithmetic) | always first, for every new theory, rival or connection | a structural zero (no path), Markov equivalence (rivals no target can separate), an unreachable band, an unidentifiable combination (never a sign) | no structural reason it cannot work | it cannot reach a target it must reach, or it is equivalent to a rival already carried |
| **1. Wind tunnel** (one phase block alone) | the block has a target of its own and its boundary inputs can be driven | whether the block reproduces its own targets | passes its own targets, with the null world failing | fails its own targets with the null passing; if no isolated test is possible, it flies flagged |
| **2. Scale model** (full model, N = 500) | a candidate changes several blocks, or a screen of many variants is needed | a screen verdict on the statistics proven safe at N = 500 only | at the top of the screen on safe statistics | clearly worse on safe statistics |
| **2e. Emulator** (a stand-in trained on rig 2 runs) | a space is too big to run point by point: history matching, sensitivity, a design over several knobs | nothing on its own: it rules out regions, picks points and ranks candidates | its pick is run at rig 2 or 3, and holds there | never: a region it rules out is set aside, not retired; only simulator runs retire |
| | *its own gate* | | held-out R² of at least .7 and coverage .80-1.0 per row; Sobol indices only above their floor | below that, it is not used |
| **3. Full model** (full size, spent seeds) | a candidate has passed rig 2, or changes a calibrated row | harm to any pattern; calibration on fit bands; a GO, only with the margin (every row at least one between-seed SD inside) | GO with the margin | NO-GO on a row out of band; GO-advisory goes back to triage, not on |
| **3b. Pre-flight** (registration, fresh seeds) | a clean GO, the required review done, and the staged items listed | the counted verdict on the simulator's targets; only real tests count | the registration's pre-stated verdict, plus the cross-rival check | a held-out real test fails: triage, with a fresh-eyes audit first (PROCESS 28) |
| **4. Flight** (real learners) | the flight CAN FLY: no needed subsystem is BLOCKING, each is READY or CLEARED-FLAGGED (flight.yaml, §5d), and 3b passed for them | whether the model predicts real learners on that hop, where the carried rivals agree | the pre-stated prediction holds | it fails: the flags it rested on are the first suspects |

Two rules across all gates:
- **No skipping upward, no voting downward.** A candidate cannot enter a gate without passing the one before
  (except where a row says a test is impossible, which is then recorded as a flag). A cheap gate's pass never stands
  in for a later gate's verdict, and a later gate's result overrides an earlier one's.
- **Each gate is measured on whether it predicts the next** (PLAYBOOK §11): a gate whose passes keep failing at the
  next gate is tightened or dropped at the weekly retro.


**Rig 1h, the hybrid form screen (6 Nov 2026).** When a miss reaches the form level, before a new mechanistic
form is written, the mechanism in question is replaced by one learned, constrained link (monotone where the theory says
so, fitted on training folds only) and its shape is read against a shuffled control (the same link fitted with its
input permuted across the unit the theory assigns it to). What it may decide: nothing; it screens and proposes the form
the next rig tests, like rig 2e. When to run: on a form-level miss with a spent corpus that carries the signal; its
floor must state what the link can learn given what the base already explains (the base absorbs part of a planted
effect). When to pass on: the proposed form goes to rig 0. When to retire it for a mechanism: its link matches the
shuffled control (the data carry no form to read) on two spent corpora. First use: E3's forgetting link on assist17
read a new-sitting step with no gap dose; the gap term built from it is in the next flight's bundle.
**Probing a latent model's hidden state for a mediator** is not a rig until a floor with counts-, schedule- and
day-matched controls passes: probes read exposure and schedule otherwise.
## 6. Downstream effects

- Every screen runs **all** patterns, not just the targeted ones, under the gated harm rule, and reports every row
  that moved more than its combined uncertainty.
- Keep fitted rows and test rows apart in every comparison; a row used to choose a constant is never evidence for it.
- Before adoption, run two well-separated accepted settings on the decision outputs (compensating errors).
- Maintain a constant × target sensitivity table from the screens we already run, so a change's reach is known
  before the run.

## 7. Rival explanations

Every mechanism names at least two rivals and a null (PROCESS 21). A result is accepted for a mechanism only when it
reproduces a pattern its rivals cannot, or a data test separates them. Common rivals to check every time: the harness
(a different estimand), reliability, an initialisation or burn-in artefact (R1, 4 Nov), a calibration that compensates
for a different error, and selection.

When no test or open data separates the rivals, the order is prune, explore, flag, and only after convergence a new
study (PROCESS 27). Flagging is a way of carrying a rival, not an end state (§12.0; the maintainer, 16 Nov): run the
model under each surviving rival as a default-off switch, report the spread of every target and every design-relevant
prediction, and mark which outputs depend on the choice. Each flagged rival is OPEN with a fix-queue row naming what
would settle it (a target, a discriminating design, or a measured advice spread that changes no recommendation, which
makes it SETTLED FOR ADVICE). A study that would separate them is one paragraph in `COMMUNITY-STUDIES.md` and the
same row. Applies from the next registration; flight 2 is judged under the rule it was registered under.

**A causal claim from observational data names its graph first** (the maintainer, 13 Nov, after Weidlich, Gašević & Drachsler
2022). Before the run, the pre-registration draws the DAG the analysis assumes (from `balsa.py`'s graph where the
quantities are the simulator's), and from it: the adjustment set the estimand needs, the colliders it must not
condition on (a filter that keeps learners who stayed, attempted or reached an item is conditioning on behaviour that
knowledge and engagement cause), and the mediators it must not control for (practice volume when the treatment works
through practice). A filter or covariate the graph flags is either dropped or carried with a truth check on the
simulator (kept against all learners, band fixed first). Each rival in section 7 that is a different graph says which
implication separates it.

## 8. Data

The data expert answers any data question in one pass (PROCESS 23). Field meanings carry VERIFIED / INFERRED /
UNVERIFIED; nothing is gated or counted on UNVERIFIED. Gate thresholds come from a pilot on another corpus or from
documented behaviour. A first read of a corpus and its registry entry go in one commit (the autocommit loop holds
while an env var is unregistered).

## 9. Keeping this playbook honest

- **Measure it.** Every ledger row names the playbook state and §1 level it came from. Record `prior_p` before the
  check, and log rejected objections as `rejected` rows, so the false-alarm rate of each review kind is computable.
  Report gain per hour on recorded rows only.
- **Monthly review** (or after any line of work that ends unadopted): which states and checks produced findings,
  which cost time; amend this file, dated.
- **Mechanise what recurs.** A rule that has been broken twice gets a checker.

**Keep the published views current** (the maintainer, 4 Nov 2026). Every finding, decision or item move reaches the dashboard
within the hour. `python3 a working note not in this repository --check` fails when any dashboard dataset is behind the ledgers.
The heartbeat runs it every hour; when it fails, the heartbeat uploads the stale datasets and records them with
`--mark-uploaded`. The model page is held current by `doc_sync.py --check`. A view that lags its ledger is a defect,
the same as a registry that lags its code. The heartbeat records the oldest stale view's age in hours
(`refresh.py --check` prints it, `--stale-hours` alone; `process_log.py --heartbeat` stores it as
`stale_views.oldest_h`), and `process_metrics.py` reports the worst per Denver day.

**Focus next** (the main session's calibration, 5 Nov 2026; the maintainer: the dashboard "is how I get the high level overview
of how we're doing and what to focus on next"). The Overview tab's three "focus next" lines are computed, never chosen
by hand (`a working note not in this repository`), by this rule, in order: (1) the next flight's open items, blocking items
before flagged gaps, each group in the shortest path's order (most subsystems held back, then nearest horizon); (2) open triage items (NOTICED,
TRIAGED, or a flight's untriaged miss), the one at the highest §5e gate reached first (from the rig events naming it in
the process ledger and the furthest state it reached); (3) mechanisms by model-map focus score. An item already listed
is skipped. Each line names its gate (reached, or the one its next move needs) and its next action. Changing the order
or the tiers is calibration: log it with `roles.py --add` and change `overview.py` in the same commit.

## 10. What to mechanise next (in order of the misses it would prevent)

1. **Target records with a source-to-harness mapping**, and a checker (largest non-form class). *Adopted by the maintainer,
   4 Nov; a band without a complete mapping is provisional.*
2. **Target roles** tuned / held-out / diagnostic set before fitting, enforced by the scorer. *Adopted.*
   *Built 4 Nov for items 1-2:* `targets.yaml` (one record per banded statistic) and `target_registry.py`
   (`--check`, `--provisional`, `--summary` for the §4.3 headline, `--add-missing` for a new band). A registration
   turns them on with `Spec(target_registry=True, fits=(<constants it fitted>,))` in its scorer: a counted test on a
   provisional or diagnostic row is reported, not counted, and one on a row tuned by a constant in `fits` is refused
   (`score.apply_target_registry`; off for every scorer registered before). **Checks the heartbeat runs, and every
   registration runs before its first run:** `python3 target_registry.py --check`, `python3 roles.py --check`,
   `python3 constants_registry.py --check`, `python3 doc_sync.py --check`.
3. **Convergence stop rule** (§3). *Adopted; applies now, including to the V8F_AF line.*
4. A **mechanisms.yaml checker** (rivals named, discriminating test or "cannot", tests run filled at registration).
   *Built:* `mechanisms_registry.py --check`.
5. **memory_gate** extended to stubs and design notes, checking the memory read's commit predates the design's.
6. **Harm-rule and gate calibration** recorded before use (a null false-alarm rate and a named calibration source).
7. **Ledger fields**: playbook state, level, prior before the check, rejected rows.
8. ~~Restore or retire the write-up duties (STATUS regeneration per verdict, per registration).~~
   *Retired 10 Nov:* STATUS.md and status.py are archived (`a working note not in this repository`), and pattern and mechanism status
   is read from a working note not in this repository, flight.yaml and the registries; the programme board's history.json (not in this repository) is paused until the holistic model is
   finished.
9. Later, from the external review: history matching in waves with a declared discrepancy per target; a
   constant × target sensitivity matrix; docking a second implementation of core submodels.

## 11. Measuring and refining the process (the main session's proposal, 4 Nov 2026 Denver; built: `process_metrics.py`, `out/ledger/process.ndjson`, first retrospective `reviews/2026-11-04-retro.md`)

The maintainer, 4 Nov: "We also need mechanisms to be reflecting on and improving our process. For instance, if the wiki isn't
bringing value, we should know. If our panel or expert agents need improvement, we should know. If our funnel from
prototype through wind tunnel etc isn't moving progress forward, we should know. I want to really measure and refine
our process as well as our outcome (so we can do other research like this if needed)." §9 said "measure it"; this
section says how. The discovery ledger records findings, the decision log decisions, the item ledger where each
question stands. None records a use that found nothing, so none can say what a component costs per useful result.

### 11.1 The process ledger
`out/ledger/process.ndjson`, append-only, written by `python3 process_log.py --add '{...}'` (field reference in its
docstring). **One event per use of a process component, whatever it found**: each agent role (data-expert,
repo-memory, adversary, panel, blind reviewer, blind grader, fresh-eyes auditor, literature strand, worker), the wiki
search, each test rig (rig 0 balsa to rig 4 flight), separability checks, the registries' checks, the heartbeat.
Fields: component, date, purpose, the item and decision ids it served, outcome, cost (minutes, runs, tokens where a
transcript records them), notes. Outcome is one of: changed a decision; caught an error (and which level: target,
harness, arithmetic, code, ...); confirmed; no effect; introduced an error; wasted (redone or retracted); unknown.
- **Who writes it.** The orchestrator, when an agent returns, a rig verdict lands, a check runs, a wiki search is made
  or the heartbeat fires. Agents do not write it; their brief says what they will be scored on
  (`reviews/REVIEWER-BRIEF.md`, "Recording this use").
- **Unknown is never guessed.** An outcome the record cannot show is `unknown`, and the unknown share is reported as
  a metric in its own right. A use is scored by an exact link (a ledger row or decision whose evidence names a file
  it wrote), never by a judgement about whether it "probably helped".
- Repeated mechanical checks may be one event with a `count` (registry checks per checker per day).
- **The heartbeat logs itself.** Each firing calls `python3 process_log.py --heartbeat [--fixed N] [--note
  "..."]` once: it runs the standing checks one at a time (doc_sync, roles, constants, targets, mechanisms, process,
  memory gate, data sources, the dashboard's stale-views check), counts busy cores, and writes one event with each exit
  code, the cores, and stale views found and fixed (`--fixed`). A failing check or a stale view is `caught-error`
  (record); all clean is `confirmed`.
- The backfill (`process_backfill.py`, run once) reconstructed 509 events, every one marked `reconstructed` with its
  source.

### 11.2 The metrics (`process_metrics.py`; `--daily`, `--report` -> `out/audit/process-metrics.md`)
1. **Value per component**: the share of uses that changed a decision or caught an error, of known outcomes (an upper
   bound, since the discovery ledger over-records findings) and of all uses (a lower bound); the costly share; cost
   per useful use. **The wiki has its own line**: searches, and how many surfaced a source later used in a target,
   mechanism or decision.
2. **The funnel**: items entering each playbook state, conversion, days in state, rework (moves backward or
   rejected); each rig's uses and cost, and **whether its verdict predicted the next rig's** (balsa signs against
   ablations, a block alone against the integrated harness, N = 500 against full size, spent-seed GO against the
   counted registration, pre-flight against flight). A rig that does not predict the next is not earning its place.
3. **The miss ladder**: for each resolved miss, the level triage started at, the level the cause was found at, the
   hours between, and the levels skipped.
4. **Decision quality**: the supersession and retraction rate, by who made the reversed decision; post-hoc
   loosening caught; calibration calls later reversed.
5. **The maintainer's corrections as process-failure signals**: each correction, the rule it produced, and whether the failure
   recurred after the rule. A recurrence means the rule did not take, and by §9 it gets a checker.
6. **Outcome over time**: the next flight's readiness (READY / CLEARED-FLAGGED / BLOCKING of needed, blocking items and
   flagged gaps; one mixed blocker count before 6 Nov) and the certainty rungs per mechanism, by Denver day.
7. **Information per core-hour** (PROCESS 34 (5)): each run outcome's surprisal (-log2 of the prior recorded for the
   observed outcome) by rig and component, over the core-hours it spent (the entry's `core_hours`, a GO job's logs, or
   runs x a measured run); reconstructed and retrospective entries score as unknown, and their core-hours are shown.

**Scoring.** A passing check counts as useful when it names a decision it gated, and as confirmed otherwise:
checks are gates by design, so `unknown` means an agent or review whose effect cannot be traced, never a check that
passed. Checks get their own table, outside the agent-value shares. A re-link pass joins unknown uses to decisions and items only where a file or an id ties them: the use's own
files named by a decision, item move or discovery row; a blind grader's or auditor's one unclaimed file of its role and
day; a heartbeat firing's a working note not in this repository block (current and in git history) and the ids it names. Each re-link carries
`linked_by` and is reported apart from the exact joins; the ledger itself is never rewritten.

`--daily` prints seven lines for the daily summary; its flight line is `flight_readiness.py --headline`, word for
word the Overview's. The report is regenerated by the retro and whenever the daily
summary runs; it is never hand-edited.

### 11.3 Rules the metrics drive (calibration: the orchestrator adopts and logs them, PROCESS 19b)
- **Unknown share.** Agent uses with an unknown outcome above 25% in a week: the briefs are changed so each agent's
  output names the decision or item it serves, and the orchestrator links it when the agent returns.
- **A component that does not pay.** At least 10 uses in two consecutive retros with a useful share of all uses
  below 20%: its brief is redesigned, or it is retired from the default route (recorded as a decision).
- **A rig that does not predict.** Fewer than half of its decided verdicts agreeing with the next rig's, on at least
  5: its verdicts become advisory (they no longer retire a candidate) until it is recalibrated.
- **A correction that recurs.** The rule behind it gets a checker or a hook (§9 "mechanise what recurs").
Thresholds are calibration and are the orchestrator's to re-set, with the reason logged; the rules' existence and
what they act on are rule structure, the maintainer's.

### 11.4 The weekly retrospective
Once a week (and after any line of work that ends unadopted, as §9 asks), an agent **with no part in the week's work**
runs `python3 process_metrics.py --report`, reads `out/audit/process-metrics.md` and the ledgers it cites, and writes
`reviews/<Denver date>-retro.md` (brief: `reviews/RETRO-BRIEF.md`) with:
- what earned its place, and what did not, each with the number that shows it;
- **the three process changes with the most leverage**, each naming the metric it should move and by how much;
- each change classed as **calibration** (a threshold, a brief, an order of steps, a default: the main session adopts
  it and logs it with `roles.py --add`, decided_by agent) or **rule structure** (what counts as evidence, who decides,
  what a rig may retire: the maintainer's call, put on his list with the retro's reasoning);
- **a check of last week's changes**: did each one move its named metric? A change that did not is reverted or
  revised, and that is recorded too.
The orchestrator logs the retro itself as a process event (component fresh-eyes-auditor). The first retro, on the
backfilled data, is queued in a working note not in this repository: this session cannot launch a separate agent.

### 11.5 First reading (backfill, 4 Nov)
954 uses (509 events; registry checks and heartbeats aggregated). Outcome unknown for 20% of all uses and for most
agent work outside reviews: repo-memory 41%, adversary 48%, fresh-eyes auditor 54%, worker 73%, data expert 78%,
blind graders and the heartbeat 100%. The wiki: 3 searches since rule 25 (4 Nov), none surfacing a source later used.
Rig predictions: balsa signs 10 of 10 decided (but it decided 10 of 57 moves), rig 1 1 of 1, N = 500 safe for 132 of
225 statistics, spent-seed GO held at the counted registration 1 of 7. Five of ten resolved misses were found below the
level triage started at (about 35 hours). Decisions reversed: 13 of 121 (11%). The maintainer's process corrections: 23 in three
days, 9 recurring after their first rule.

## 12. The discovery loop: from a failure to a fix the main session can apply (16 Nov 2026; proposed, not adopted)

*Written at the maintainer's request (15-16 Nov) from the first pass through each piece: emulator runs 1-4
(`emulator/README.md`), the world-ensemble pilot (WORLD-ENSEMBLE-DESIGN.md), the row 30 clone diagnosis
(a file not in this repository, "Row 30") and the discriminating-design search (`emulator/discriminate_v1.py`, in progress). Each was
built and run once, by hand, on spent seeds and spent targets. This section puts them in order so the main
session can run them at scale after flight 2. Under §9 it is an amendment, dated; its stages and exit tests are
calibration the orchestrator may adopt and log (`roles.py --add`); the decision points below marked **rule structure**
are the maintainer's. It does not restate PROCESS.md's steps or the ensemble how-to; it says which comes when and what each must
show before the next starts.*

**Tooling.** `lab/clone_lab.py` holds the machinery the three studies each rebuilt: freeze a clone with recorded
hashes, edit it behind default-off flags, the bit-identity check flags-off, a planted-floor helper, resumable
worker-limited readouts (the 33 targets, any evaluator design, a study's own readout), the side-effect report on the 33
targets and the patch export. Tests: `lab/test_clone_lab.py`; it reproduces a row 30 result and a run 4 check bit for
bit (`lab/repro.py`, `lab/out/repro.json`). A new diagnosis or search uses it instead of copying another script.
`diag/row30_restudy.py` and `emulator/discriminate_v1.py` run on it (fix-queue row 39; their committed outputs
reproduced, `lab/out/row39-repro.json`); the next ensemble script follows the note in its docstring. Two stage-2 tools
sit beside the target report (16 Nov). `Lab.side_effects_preflight()` (fix-queue row 40, `lab/callers.py`) is a static
caller search over the clone's simulator modules: before any target run it lists every statistic, target, evaluator
readout and known-answer design whose code calls a function the clone changes or reads a constant it changes or the
spec sets, each with its call chain, and states its limits (name matching over-reports; dynamic dispatch and data-named
callables can be missed). `target_side_effects` and `ka_side_effects` print it first. The known-answer battery is a
standard readout (fix-queue row 42): `Readout.ka()` runs every design in `diag/known_answers.SPECS` (B1-B9, B10 when its
design exists) on a clone, and `ka_table` scores it with known_answers.py's own code: per contrast g, SE, the sign
verdict, P(expected sign), z against the published size with its spread and widening, or NOT EXPRESSIBLE where the
compile logs an unread lever (B9). `Lab.ka_side_effects(spec)` reads it on head/ against the fix, beside the 33 targets.
On the base clone it reproduces the committed battery bit for bit and flips B1 under known_answers' plant
(`lab/ka_repro.py`, `lab/out/ka-repro.json`). It is a readout, not a target class (§12.5: that is the maintainer's decision).

### 12.0 No outcome ends the work unless it is settled (the maintainer, 16 Nov; the rule every stage below obeys)

The screen exists to find what the model lacks: a missing switch, a missing target, a mechanism that cannot produce
its researched effect, an effect too small for one readout to see. Those findings are its product. Four times the
programme turned one into a reason to stop: the first rival screen left 8 rivals "not a world setting"; B9 was
reclassified NOT EXPRESSIBLE with its hole logged and no build queued; §12.2 step 3 recorded rivals that change no
advice as equifinal and dropped them from the ensemble; and 14 expressible rivals were filed as PARK. Each time the
principle in §12.5 was already written and the stage's own exit rule overrode it, because an exit rule was a label and
a label is where work stops.

So:
1. **Every outcome is a state with a next action.** A stage's verdict list names, for every verdict except the
   settled ones, the work it opens: build a switch, build a readout, find a target (data-expert), search for a
   discriminating design, sweep a dial, fit a weight. The script that issues a verdict writes that action and its
   fix-queue row; it fails if any item leaves without one.
2. **Settled means one of three things, each with its evidence attached.** DISFAVOURED (expressible, and the targets
   and known answers weigh against it: kept as a weight, never deleted); ADOPTED; or SETTLED FOR ADVICE (the spread it
   adds to every design recommendation has been measured and changes no recommendation). "Equifinal on what we can
   see" is not settled: it is OPEN: NEEDS A TARGET OR A DESIGN.
3. **Thresholds report; they do not discard.** k = 3 SE decides what is reported as a confirmed move. Everything is
   carried forward as a graded quantity: a joint fit across all targets and known answers, a weight, and the share of
   advice uncertainty it carries (§12.5). A rival below threshold on every single readout can still lean on several
   together.
4. **Lacking a target, a switch or a mechanism is a finding about the model and the evidence base**, and is reported
   in the results as one, with what would settle it.
5. **A new pre-registration is checked for sink states before it runs**: each verdict string either settles (with
   its evidence) or names its next action. The reviewer of a pre-registration checks this list first.

The words PARK, "not buildable", "nothing to screen", "unscreenable" and "equifinal" with no action beside them are
retired as outcomes.

### 12.1 Where the loop starts

Any of these opens an item in the ledger (§3, NOTICED) and enters the loop at stage 1:
- a **known-answer failure**: an evaluator design whose sign or crossover contradicts a well-supported result (row 30:
  restudy beat retrieval at 30 days; rows 29-30's battery of known-answer, known-null and boundary designs);
- an **unreachable target**: out of reach in every configuration of a history match, or a fit that only reaches its
  band at an edge (§1's form signs);
- a **conflict**: two targets that no region reaches together (the conflict map; none found so far);
- **rivals nothing separates**: surviving configurations that disagree on design advice (ensemble step 6 "depends on the
  world").

**The limits, and the other discovery channels.** An ensemble and a history match see only what a target measures. A
fault no target measures shows as neither a conflict nor an unreachable target, and every configuration survives it.
Two other channels find those: **known-answer tests** (evaluator designs whose answer the literature settles; row 30 was
found this way) and **residual checks on data** (a model's misfit read against a real corpus; row 34's item teaching
value was found this way). Both are entries to stage 1 below, and both keep running whatever the ensembles say.

### 12.2 A rival enters by a cheaper route (the maintainer, 16 Nov)

A rival (another form of a component, from the literature or a review) is not built into an ensemble first. In order:
1. **Rival audit, no simulation.** Write the rival as a world configuration spec: the state it reads and writes, its
   edges, its parameters, and the mediator its literature tests it by. Set beside world.py, the spec shows the state
   and edges the model lacks and the targets that would see the mediator, before any run ([`RIVAL-AUDIT.md`](RIVAL-AUDIT.md),
   `rival_audit.yaml`, in progress). Exit: each rival classed buildable as a switch now, or buildable after a named
   world.py, readout or estimator change (queued as a build; nothing is "not buildable"); each with the target or
   design that could see it, or OPEN: NEEDS A TARGET, which goes to the data-expert (§12.0).
2. **Clone screen of every class-A rival at defaults** (`clone_lab`), including those that need a reading of a
   simulator statistic or an estimator form: each rival on a clone, flag off bit-identical, read on the evaluator
   designs (the known-answer ones included) and the 33 targets. Minutes each (a design readout about 15 s per seed at
   N 400, a target run about 90 s at N 1500). **A rival with no switch is a discovery, not an exclusion** (the maintainer,
   16 Nov): it names a reading, state, edge or estimator form the model lacks. Build the switch on the clone behind a
   default-off flag, or write the patch and a fix-queue row when it needs a pinned file. Exit: does the rival change
   any design advice (a comparison's sign at the pre-stated rule), and does it move any target beyond seed SD; and
   every rival has a switch or a queued build.
2a. **Expressibility floor, before any verdict against a rival** (rival screen Amendment 3). Each rival names the
   effect its own literature reports, the statistic that reads it, the direction and, where the source prints one,
   the size, read from the paper (CLAUDE.md: a wiki number is a lead, not a source). The switch must produce that
   effect at 3 paired SE (size within 3 z where printed). Plant the structure the rival assumes where the base world
   may lack it. A switch whose readout digest equals the base's is IS THE BASE, not equifinal. The verdicts:
   - **TESTED: DISFAVOURED**: expressible, and it moves known answers or targets away. Reported with what moved, how
     far, the SE and the source; kept in the record, never deleted. This is how "we tested that rival and it failed"
     is said, and it can only be said of a rival whose mechanism was shown able to produce its researched effect.
   - **OPEN** (replaces PARK): expressible, and no single readout settles it. Carried with its joint fit and advice
     spread, and one of: NEEDS A TARGET (nothing measured reads its mechanism), NEEDS A JOINT FIT (it moves targets
     inside their bands), NEEDS A DESIGN (it changes the size of design advice but not its sign).
   - **NOT YET EXPRESSIBLE**: the switch as built cannot produce its own effect, so its screen moves are not read
     against the rival. Queued as a switch fix. A CANDIDATE FIX whose floor fails is carried here: its move does not
     come through its own mechanism.
   - **SIGNATURE UNRESOLVED**: no readout of the effect, the base already at the rival's value, or the statistic
     undefined. Queued as a readout.
   - **MISSING SWITCH**: no setting exists. Queued as a build.
3. **Full ensemble only for rivals that change design advice**, paired with a discriminating-design search (stages 4
   and 5 below). A rival that changes no advice and no target is OPEN: NEEDS A TARGET OR A DESIGN, not equifinal:
   it enters the ensemble as a dial with a weight, its own signature statistic goes to the data-expert as a candidate
   target, and the discriminating-design search runs on it. It becomes SETTLED FOR ADVICE only when the advice spread
   it adds has been measured and changes no recommendation (§12.0).
4. **New targets** where the search finds a separating statistic (stage 6).
5. **Estimators and benchmark models enter as rival mechanisms, not as contestants** (the maintainer, 16 Nov). A
   knowledge-tracing model is a hypothesis about learning: BKT (two-state mastery; learn, slip, guess), PFA (additive
   credit for successes and failures), IAFM (logistic growth per opportunity), DKVMN (a memory per concept), AKT and
   HawkesKT (decay over time, which is forgetting; attention to similar items, which is transfer or interference).
   The question is never "model x or model y" but "what is each one's mechanism, and what world does it imply".
   - Each stated mechanism is written as a world spec and enters by steps 1-2a like any rival: a switch or a dial,
     the expressibility floor, then the joint fit.
   - **Mechanisms are combined, not only compared.** Each mechanism is a component switch or dial, so worlds that
     mix them (discrete mastery with decay and failure credit, say) are built and scored too. No leaderboard can test
     these, because no fitted model has that combination. The combinations are run as a factorial or a sampled
     design over the dials, with interactions read the way rows 55 and 56 were (each alone, then together).
   - **The benchmark stays, as a target and an instrument.** The relative standing of the models on real corpora
     (the margins, with their uncertainty) is a target the worlds should reproduce. Fitting every model to data from
     every world gives a recovery matrix: which estimator recovers the truth in which world, and which is fooled.
     Choosing the platform's estimator is a decision across the worlds still plausible, not a single ranking.
   - **A truly latent remainder** (the part of a deep model with no stated mechanism) is OPEN, not excluded (§12.0).
     Its next actions:
     - **Behavioural probing first:** run the trained model on sequences built from the known-answer designs
       (B1-B9) and read which mechanism it learned from real data, e.g. whether it predicts that spacing and testing
       help at 7 days.
     - **Grey-box second:** probe its hidden state against the simulator's latents.
   - Models that tie on accuracy are NEEDS A DESIGN, not equivalent.

### 12.3 A failure's route: the stages, in order

| # | Stage | Question it answers | Tool | Exit test (all written before the run) | Measured cost |
|---|---|---|---|---|---|
| 1 | **Clone diagnosis** | What causes the miss, and at which §1 level? | `clone_lab`: freeze, candidate flags, design or target readout | Floor passes (null bit-identical, the plant recovered and big enough to see); each candidate classed CAUSE / CONTRIBUTOR / NOT A CAUSE by its pre-stated rule; a cause meets the pre-stated sign pattern | Row 30: 19 variants x 6 seeds at N 400 plus the floor, about 40 min at 2 workers, about 1 h with the target check |
| 2 | **Patch and side effects** | Does the fix break anything already tuned, or anything outside the targets? | `clone_lab`: `target_side_effects`, `export_patch`, the known-answer designs | 33 targets on head/ vs the fix (seeds 0-3, N 1500): every key moved beyond one seed SD named with its sign and band direction; no unexplained move away from a band; the keys outside the 33 that call the edited code listed by search of the callers and read; the patch applies to the frozen commit | 8 target runs, about 12 min at 2 workers (one about 90 s) |
| 3 | **History matching with the fix** | Does the patched model still reach every target somewhere in the constant box, and is any target newly out of reach? | `emulator_v4.py` copied to a new version, the fix as a switch or constant | The emulator's own gate (held-out R² ≥ .7, coverage .80-1.0, §5e, the emulator gate); its floor; any search point confirmed by simulation (run 4, Amendment 2); each configuration's graded implausibility at the pre-stated discrepancy (a cutoff is reported beside it, not used alone; §12.5) | Run 4: about 30 min of wall time per configuration at 3 workers; 4 h 50 min for 8 (WORLD-ENSEMBLE-DESIGN.md "Run time") |
| 4 | **Rival ensemble** | How plausible is the fix against rivals (other forms, other values of a judgement constant), given the targets and their uncertainties? | the same run, the rivals as switches (WORLD-ENSEMBLE-DESIGN.md "How to run an ensemble") | Per configuration: a plausibility weight and the targets that move it; step 6 per design comparison: the probability of each sign over the weighted ensemble, with its share from switches, constants and target bands, and the ROBUST / UNSETTLED / DEPENDS ON THE WORLD summary beside it at the stricter sign rule (3 SE over configurations, row 37) | As stage 3: the design grows with the inputs, not the configurations |
| 5 | **Discriminating designs** | Where surviving rivals disagree, which study design and statistic would tell them apart? | `discriminate_v1.py` pattern: a search over design parameters, scored at the centre and over the surviving region | A separation that holds across the surviving region, confirmed on fresh spent seeds (selection inflates the search stages), in the direction the mechanism predicts; the floor's plant named and the inert switch named by nothing | In progress (rows 28, 37, 38); stage 1 of its search is 56 jobs per 35 designs |
| 6 | **New targets** | Can the separating statistic become a target? | §4 (target records); `targets.yaml` with `fit_config` and `tuned_under` (rows 32, 36) | A simulator readout that computes the same statistic, a role set before any fit (§10.2), and a band whose width reflects its basis: narrow for a published, replicated value; widened for unpublished, development-only or spent-data work (§12.5); data only from a corpus we may use (§8) | Unmeasured |
| 7 | **Fix queue and main session** | What does the main session apply, in which order? | `a working note not in this repository` §0 | A row naming the patch, the flag values, the target report, the rivals carried, and the registration it rides on (§3 ADOPTED via REGISTERED) | Minutes |

The loop returns to stage 1 whenever a later stage contradicts an earlier one: a new target that rules out the fix, a
stage 3 target newly out of reach, or a stage 5 design whose separation contradicts the mechanism's predicted sign.
Stages 3-5 decide nothing on their own (§5e: the emulator rules out regions and proposes; only simulator runs and data
retire). On spent targets the whole loop is development evidence; a fix is counted only at a registration on fresh
seeds and, for the real world, a flight.

**Shortcuts.** A fault in an evaluator design or a scorer (§1 level 2; row 30's E1 and E2) leaves stage 2 for stage 7 directly: it
changes no world code, so no target moves. A constant change inside its band skips stage 4 unless the constant is
judgement with no published value, in which case its alternatives are rivals (row 30's e-folding: 1 day meets the
pattern, 7 days does not; both are judgement). Stage 5 runs only when stage 4 leaves rivals that disagree on something
a designer would act on.

### 12.4 Failure modes found so far, and the guard for each

| Failure | Where | Guard |
|---|---|---|
| **The floor's plant was too small to see**, or the floor could not fail by construction. Two of the three floors so far needed amendments (row 30's passed first time): run 4 Amendment 1 (a plant inside the noise of the implausibility), run 4 Amendment 2 (below), discriminate_v1 Amendment 1 (a plant of .02-.05 against a world spread of .03-.04) | `emulator_v4.py`, `discriminate_v1.py` docstrings | Size the plant against the instrument's resolution before the floor runs (`clone_lab.plant_visible`, `planted_floor(size=...)`: PLANT TOO SMALL is not a pass or a fail); the same rule as `shared/controls.py` |
| **A search exploits the emulator's uncertainty**: survivors found in corners where the emulator's variance, not the truth, keeps them in | run 4 bug 20 | A search point is a candidate until a second wave of simulator runs confirms it |
| **The sign classifier's false rate**: at 2 SE over 8 configurations, a null comparison reads "depends on the world" 13% of the time | run 4 bug 22, row 37 | 3 SE over configurations (null false rate .009 in discriminate_v1's check); state the rate in every pre-registration that judges several configurations at once (`clone_lab.paired_sign(k=3)`) |
| **Spent targets cannot separate rivals**: all 8 configurations survive; the switches carry at most .04 of any target's variance | run 4, row 38 | Do not read survival on spent targets as support; go to stage 5 for a design that separates them, and to stage 6 for a target that sees them |
| **Known-answer failures are invisible to the targets**: row 30's restudy result was robust in all 8 configurations, and the fix left all 33 targets bit-identical. Nothing in the target set could have flagged it or confirmed its repair | run 4 step 6, row 30 | The known-answer designs (rows 29-30) are a readout of their own at stages 1, 2 and 4, beside the targets; a fix is checked on both: `clone_lab` `Readout.ka()`, `Lab.known_answers`, `Lab.ka_side_effects` (fix-queue row 42; reproduction `lab/out/ka-repro.json`) |
| **A side effect outside the 33**: LE_d calls the edited code and moved [sealed], found only by a check added after the 33-key run | row 30 amendment | Stage 2 lists every statistic whose code calls an edited function, before the target run: `Lab.side_effects_preflight()` (`lab/callers.py`, fix-queue row 40), printed by `target_side_effects` and `ka_side_effects`; it finds row 30's LE_d and row 104's five G9 callers, and lists nothing for an uncalled function (`lab/test_clone_lab.py`). A listed path is a candidate to read, not a proven change |
| **A record read against the wrong run** (the CLAUDE.md rule on artefacts that parse) | general | `clone_lab` binds a spec name to its content and refuses a record made under a different spec, readout or clone |
| **The machinery copied by hand per study**: three scripts with their own freeze, hash check and job runner | row 30, run 4, discriminate_v1 | `lab/clone_lab.py` (§9: mechanise what recurs) |
| **A rival dropped because the model has no setting for it**: the first screen left 8 as "not a world setting"; one of them, the suppression artefact, was a world edge | rival screen, 16 Nov | A missing switch is a discovery, built or queued (§12.2 step 2) |
| **A rival judged on a switch that cannot produce its own effect**: 3 of 6 candidate fixes, and one KA-AWAY, moved targets without moving their own signature | rival screen Amendment 3 | The expressibility floor (§12.2 step 2a) |
| **A switch that does nothing at HEAD**: `effort/no-rate-drift` set a constant read only under another flag, and was read as equifinal | rival screen Amendment 3 | Check that a switch changes the readout digest; an identical digest means IS THE BASE, not PARK |
| **A setting taken from a wiki page and used before the paper was read**: row 56's ×1.331 matched its papers but one input was not time-equated; B2's .80 was a conversion the paper's SEs put at about .62; B5's basis named the wrong grade | `diag/SOURCE-CHECKS.md`, fix-queue rows 82-84 | CLAUDE.md's wiki rule: read the primary, record the number with its page beside the constant; where it cannot be read, mark it "wiki-sourced, unverified" and widen its spread |

### 12.5 Uncertainties the loop carries, not gates (the maintainer, 16 Nov; standing principle)

The questions first written here as yes/no rules are uncertainties. Education has too few hard results for them to be
gates, and the aim is the model, or set of models, with the least uncertainty, not one that clears a checklist. Each
source below enters with an uncertainty sized to how much is known about it, and the loop reports how much each one
contributes to the final uncertainty, so the next piece of work goes where it narrows most.

- **A judgement form** (row 30's 1-day fade, chosen to meet a sign pattern, value unfitted) enters as a rival form or
  a constant with a wide prior, not as adopted or refused. Its weight grows as a published value, a known-answer size
  or a data test narrows it, and shrinks if it moves targets away from their bands.
- **A known-answer design** is a target with a wide band: the published sign, and the size with its interval
  (row 30: g about .5, with the spread of the meta-analytic estimates and the age and context mismatch added to it).
  It enters history matching like any other target, with its discrepancy widened for that mismatch, so a form that
  misses it is less plausible rather than excluded.
- **A target from unpublished or dataset-derived work** (row 35) enters with a discrepancy widened for being
  unreplicated, development-only and possibly from spent data; it narrows when the work is published or confirmed on
  reserved data. It shifts plausibility, it does not rule a configuration out on its own. What may reach the product
  is a separate rule (published research or labelled judgement) and is not relaxed by this.
- **Rivals and configurations** carry weights, not in/out verdicts: history matching reports each configuration's
  implausibility as a graded measure, and design advice is reported as the probability of each sign over the weighted
  ensemble, with the share of that uncertainty coming from the switches, the constants and the targets' own bands.
- **A model-coded construct** (the rival audit's PRESENT/ABSENT codes, single reader) is carried with its unvalidated
  status; a second, blind reader narrows it. Under the repo rule it is not used as a predictor, target or gate until
  then.

Hard gates stay only where the thing is hard: data terms, sealed and reserved data, the flight hold, pre-registration
and controls. **Budget** (machine time for discovery beside flight work) is the maintainer's call.
The stage order, the exit thresholds, the discrepancy settings and the sign rule are calibration: the orchestrator sets
them and logs the reason (§11.3).

### 12.6 Measuring it

Each stage run is one process-ledger event (§11.1) naming its stage, its item and what it found, so §11.2's metrics can
say which stages produce findings per hour. The first numbers to record are this section's costs, and the share of
floors that needed an amendment (2 of 3 so far).

## 13. A new idea: from a hunch to a tested change (the maintainer, 21 Nov 2026)

*Written at the maintainer's request (21 Nov: "I want to make sure we have a good way of testing ideas and potential inputs like
this. How do we do lit review, think through mechanisms, identify and ladder up targets, define configurations, pretest
to make sure they fit, test on development data, etc."). Adopted by the maintainer the same day. It adds no new state: it puts the
existing steps (§3-§5e) in order for an idea that starts from outside the model, and adds three cheap gates at the front.*

**When it applies.** An idea that does not start from a failure: a question (row 264, imagination and creativity), a
conversation (row 265, novel input and social stimulation), an article, a reviewer's suggestion of a new component. A
failure enters by §12; a rival to an existing component by §12.2. If an idea turns out to be a rival form of something
the model already has, it moves to §12.2 at step 4.

**The order.** Each step names what it hands on. Each can end the idea, and §12.0 applies: an idea is parked with its
blocker named, or rejected with the reason, never dropped. Each gate's rule is written before it runs.

| Step | What is done | Hands on | Stops here when |
|---|---|---|---|
| **0. Log it** (NOTICED) | A work queue row in the proposer's words, with a prior: what it would change if true, and how sure we are. | the row | never |
| **1. Gate A: evidence at our learners' age** (the lit review) | A literature strand, the age question first: is there evidence for learners about 8-14 over weeks to a school year? Each claim with its read level, the population's age, the design (randomised, quasi-experimental, observational) and the effect size with its page or table. Search by topic terms only. A number from the wiki is a lead until the paper is read (CLAUDE.md). Articles needed are asked for in the chat. Name the rivals, including "no effect" and an existing mechanism that would produce the same pattern. | `reviews/<date>-<topic>-strand.md`, ending in one verdict: on-age causal, on-age observational, off-age only, or none | off-age only or none: PARKED, naming the evidence that would reopen it |
| **2. Gate B: could a target see it?** | Say what it would change that can be measured: which existing targets or statistics would move, with the predicted sign. If none, ask the data expert for one ranked pass of datasets carrying the estimand (§4.2), and repo-memory what is already held, in parallel. | targets with predicted signs, or the data expert's list | no measurable consequence at our learners' age: PARKED: NEEDS A TARGET |
| **3. Gate C: is it worth doing now?** | One paragraph: what depends on it (a flight's subsystem, a design recommendation, a disclosed gap), the cost (agent-hours and core-hours), and where it sits against the queue. | go, or a place in the backlog | the queue holds work with more depending on it: backlog, with the date to look again |
| **4. Mechanism** (DESIGNED, REVIEWED; §5 steps 1-2, 6) | A one-page design note: equations, a source for each term, what it and each rival predict for every target from step 2, the result that would sink it, and where it overlaps existing mechanisms. A second reader re-derives every equation. Same-family review and the adversary. | `reviews/<date>-<topic>-design-note.md` and its amendment | the review finds it cannot be stated without an unsourced term that decides its prediction |
| **5. Configuration** | The switch, written as a spec before any code: the state it reads and writes, its edges, each parameter with its source, or "judgement" with a widened band (§12.2 step 1's format). Default off, byte-identical when off. | the spec | it needs state the simulator lacks: queued as a build, with what it needs |
| **6. Pretest** (rigs 0-1, §5d-5e; §5 step 3) | Rig 0: signs, whether the targets' bands are reachable, whether it can be told apart from its rivals (Markov equivalence) and whether its constants are identifiable. Rig 1 if it lives in one phase block. Prior-predictive check: across the sourced band, can the targets tell it from its rivals at our sample sizes? | the rig verdicts | it cannot reach a target it must reach, or is indistinguishable from a rival already carried (merged or retired); undecidable with these targets goes back to step 2 |
| **7. Development data** (DATA-TESTED) | Where the rivals disagree on something data can show: a test written first, a detection floor (an effect planted in synthetic data shaped like the real data), positivity, family-matched deranged controls, spent data only (CLAUDE.md). | a study folder with the verdict under the pre-stated reading | the data contradict it |
| **8. Build and screen** (BUILT, CALIBRATED, SCREENED; rigs 2-3) | Default-off switch with the off-identity check, constants registered, the known-answer battery and every target on spent seeds, the pass rule committed before any run. Then registration and flight as for any change (§5e). | the harm table and the decision | a target leaves its band, or a known answer flips |

**What the three front gates are for.** Steps 1-3 cost hours, not days, and answer the questions that most often end an
idea: whether the evidence is about learners like ours, whether anything we can measure would show it, and whether it
matters now. They come before any mechanism is written so that an idea is never built for want of asking them.

**Measuring it** (§11). Each step run is a process-ledger event naming the idea and the step. The funnel shows how many
ideas enter, where each stopped and why, and the cost to reach each step. The first two ideas to go through it are rows
264 and 265, after the V1 release.
