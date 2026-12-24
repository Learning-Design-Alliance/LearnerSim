# The holistic learning model: overview

The front door for building and testing the holistic learning model. It says what the work is for, defines the terms,
and names the one file that is the authority for each fact. It holds no counts and no results: those live in the files
it points to, most of them generated. When a fact here and its authority disagree, the authority wins and this file is
fixed in the same commit.

First written 9 Nov 2026 (maintainer's request: "a clear single source of truth of what this repo does for building and
testing the holistic learning model").

## 1. What the work is for

**The holistic learning model** is a simulation of whole learners: what they know, believe and value, their state on
a given day, how they act, and how what they do is observed. It is built from **component models**, one per learning
process (forgetting, coupling between skills, misconceptions, motivation and so on). In the code a component model is
a **mechanism**; `world.py` runs them together over simulated learners and school years.

**It is the programme's main goal (the maintainer, 9 Nov).** The programme began with a graph assay: a way to
check the skill graphs a course is built on. That work hit roadblocks that showed a model of the learner was needed
first. The assay is secondary and may resume once this model is complete; the programme board (not in this repository) keeps its record.

It serves two ends:
1. **Theory.** A single model that must reproduce many published findings at once shows where learning theory holds,
   where it conflicts, and what is missing (pattern-oriented modelling; README.md "Asked").
2. **Application.** Claims about real learners (what a learner knows, what to offer next) need a model of state that
   predicts well and can say why.

The long-run question, kept from the system frame (§3.1): what is the smallest empirically adequate, interpretable
model of how learner × goal × context systems evolve through encounters and interventions, including uncertainty, latent
structure, several timescales and learner agency, and which interventions reliably change their trajectories? It is a
question, not a conclusion, and its last clause waits on the attribution gate.

**The current priority (maintainer, 9 Nov):** the **state estimation model**, E3, comes first. It is the component
that reads a learner's answer log and estimates what they know, with uncertainty. The goal is a state estimation model
that predicts next answers as well as the best known models, explains its predictions through named learning-science
constructs (theoretical explainability), and holds up when data are sparse as well as when they are dense. The components
that depend on it come after. The benchmark that tests this is the state-estimator benchmark.

## 2. Terms

One name per thing. Older names still found in the repository are listed so they can be read, and replaced on touch.

| Term | Meaning | Older names |
|---|---|---|
| holistic learning model | the whole simulator, `world.py`, with all its component models | whole-learner model, whole model, the simulator, the world |
| component model | one learning process, formalised | mechanism (the code's word; keep it in code and registries) |
| state estimation model | E3, `estimator.py`: the filter that estimates knowledge from an answer log | the estimator, E3. Not a separate study's variant "E3" |
| layer | a part of the learner: knowledge, beliefs and value, state that day, traits and growth, action, observation, estimation (§3) | (none settled) |
| subsystem | a functional group of component models in `flight.yaml` | |
| phase block | component models that update each other within one time step: the smallest unit testable alone | block |
| bus | shared state many component models read and write | |
| target | a published or computed finding the holistic model must reproduce, with its source, estimand, mapping and role | pattern, band |
| simulator statistic | the code computing a statistic from the simulator to compare with a target (`patterns.py`) | harness |
| scorer | a registered script that turns sealed outputs into a pre-stated verdict. One per registration: `score.py` and `score_<version>.py` (simulator registrations), `score_preflight2.py` (pre-flight), `score_flight2.py` (test flight) | harness (for flights) |
| rig | a test bench of rising cost; each one may decide only what its step in §5 allows | |
| pre-flight | the registered check of the simulator on fresh seeds, plus a dress rehearsal of the test flight on a spent corpus (§5, step 9) | rig 3b |
| test flight | a pre-stated, sealed, score-once prediction on a held-out public corpus; scoped narrowly, and widened one test flight at a time (`flight.yaml` `flights`) | flight; a flight's "hop" is its scope |
| rehearsal | a test flight's whole pipeline run on a spent corpus to check it works; results unread | |
| detection floor | simulated outcomes laid over a public corpus's structure: worlds with no effect must read zero, and a planted effect must be found. A result whose floor fails is NOT READ | floor |
| spent / held out / reserved | already used for a decision / never looked at / held out and set aside for a named test flight | |
| public data | historic datasets of real learners, published for research (`data/data-sources.json`) | real data |
| level of claim | which of four levels a claim is about: an outcome (one answer), the state, dynamics and distribution (how the state moves; what spread of outcomes a design produces), or structure (which states and transitions are possible). A claim at one level is not evidence at another, and a between-learner association is not a within-learner one (the ergodicity problem: Molenaar 2004; Fisher, Medaglia & Jeronimus 2018) | (from the programme's ESTIMAND.md (not in this repository) §0) |
| variance tree | where observed differences live: shares of variance by source, one population and one scale per tree. A share describes differences in a population, not one learner's make-up (Lewontin 1974); it is predictive unless it came from randomisation; correlated sources get Shapley shares with their spread; an interaction is a leaf of its own; the unexplained part is always shown | |
| leverage map | what changes a trajectory, by what intervention, on what randomised evidence. Never read from the size of a share of variance: P(Y \| D), what goes with observing a design, is not P(Y \| do(D)), what setting it does (Pearl) | |
| system-frame symbols | X state; Y observation; H observation model; X̂ estimate; D design and π_D the policy choosing it; A action, with O^A its traces and 𝒜 the realised activity; C context; E other actors; S significance; G goal and its demands; Φ transition; θ_l learner-level parameters of Φ; g general level; f_j cross-cutting factors; w process noise, v observation noise | (§3.1) |

## 3. Structure: layers, subsystems, component models

Four decompositions exist. The holistic model was built from the maintainer's learner model page
(PREREGISTRATION.md, 30 Oct; `world.py` docstring), not from `SYSTEM-MODEL.md`, and no decision maps one onto the other.
Until one is adopted as canonical, this crosswalk relates them. It is a proposal (9 Nov), corrected after the drift
audit of 10 Nov (`reviews/2026-11-10-system-model-drift-audit.md`); the System frame column gives the nearest part, and
where the fit is loose the audit says why.

| Layer | Subsystems (`flight.yaml`) | System frame (§3.1) | Model page |
|---|---|---|---|
| Knowledge | memory, structure, misconceptions, answering | L (knowledge state). G, a goal and its demands, has no layer here | what the learner knows |
| Beliefs and value | motivation; effort (attribution) | L (non-knowledge state: efficacy, anxiety) and S, significance, which the spec makes relational (learner ↔ goal), not a learner trait as here | what they believe and value |
| State that day | effort; answering (cognitive load) | L (fast state); the spec also counts item memory here | state that day |
| Traits, home, growth | development; help (parental help) | X₀ and θ_l (learner-level dynamics); parental help is E, other actors | traits, home, capacities |
| Action | help; effort; motivation (goals); misconceptions (discussion) | A, π; the spec later puts activity between design and action, which the model does not represent | (none) |
| Observation | observation; answering (response) | Y, H | instrument |
| Estimation | estimation | X̂ | estimate |
| Design and policy | none; built into `world.py` as a fixed mastery policy, curriculum pacing and randomised treatment branches, not driven by the state estimate | D, π_D | chooses the next task |
| Context | none; classes, teachers, class climate and school moves are in `world.py` as settings | C | context |

- **Authority for which component model sits in which subsystem:** `flight.yaml` `subsystems` (checked by
  `flight_readiness.py --check`).
- **Authority for each component model's equation, sources, rivals, rung and next step:** `mechanisms.yaml` (checked by
  `mechanisms_registry.py --check`).
- **Authority for phase blocks, buses and the code graph:** `subsystems.py --export` → `out/ledger/subsystems.json`;
  `graph_analysis.py --export` → `out/audit/graph-analysis.md`.
- **Gaps:** design and context have no component model of their own. The state estimate does not feed the simulated
  platform's choices, so the loop the frame describes is open. What the frame committed to, and what the model
  carried, changed or forgot, is in the drift audit; where each of its sections went is in the crosswalk below.

### 3.1 The system frame: a candidate map of the learner (not adopted)

The system frame (first written 29 Sep in the programme's SYSTEM-MODEL.md (not in this repository), with five companions; folded in and archived
10 Nov to a programme note (not in this repository), except the programme's ESTIMAND.md (not in this repository), which stays as the assay's estimand; where every section went: the programme's 2026-11-10-system-model-crosswalk.md (not in this repository)) treats a learner's
situation as a partially observed system with the estimate inside the loop: state → observation → estimate → design →
activity and action → next state. Logs collected under an adaptive policy hold only the designs its estimates chose, so
errors in the estimate are confounded with outcomes, and a causal claim needs the loop perturbed (the Lucas critique;
Goodhart's law). Two framing rules
come with it. The state-space model is an analytical projection of a larger activity system (goals, tools, rules, other
actors, a division of labour, valued outcomes): it represents what the data can identify, and absence from the model is
not a claim that the rest does not matter; the measurement model does not become the ontology because it is
measurable. And like a weather forecast it assimilates sparse, noisy observations into one coupled state, but unlike
the atmosphere the learner interprets interventions and can respond to the model itself (Lorenz 1969: the largest
scales are the most predictable, as the general level is here).

It is recorded as a candidate map; whether it becomes the official map is the maintainer's question (§9, question 2).

| Frame part | What it is | Carried by (`mechanisms.yaml` ids) | Known gap |
|---|---|---|---|
| X, learner state | general level g, skill-local state, item memory, momentary state; non-knowledge state (efficacy, anxiety) | coupling, memory-forgetting, item-memory, effort-state, self-concept-comparison and the rest of the knowledge and beliefs layers; E3 estimates g and the skill-local state | cross-skill structure beyond g unidentified (`findings.yaml` F-state-structure) |
| G, goal and its demands | the task or goal and its demand structure | cognitive-load (element counts), observation-measurement (item difficulty) | no goal component; demand is not experienced load (cognitive-load's significance rival) |
| C, context | the state of the surrounding activity system; it acts, it is not only a covariate | settings in `world.py` (classes, teachers, climate, school moves) | **no component model**; the class as a cold-start prior is a state-estimation rival |
| E, other actors | teachers, peers, family, institutions acting on the learner | peer-help-networks, discussion-persuasion, parental-help; teacher terms in `world.py` | institutions, rules and division of labour absent |
| D and π_D, design and policy | what the system offers, chosen from the estimate | a fixed mastery policy, pacing and randomised branches in `world.py`, not driven by the estimate | **no component model**; no propensities logged until the loop closes |
| S, significance | how consequential a result seems to the actor: relational, a mediator, not a trait | none (value and goals are learner-level scalars) |; item `significance-candidate` |
| 𝒜, Π_A, O^A: activity and its traces | the activity a design organises; actions and answers are its traces | actions generated from state (effort-state) | an activity layer is effort-state's rival; no corpus observes activity apart from traces |
| Φ and θ_l, transitions | how the state evolves; per-learner parameters | response-and-within-task-learning, coupling, memory-forgetting, age-development | the grey-box rulings are carried as rivals |
| Y and H, observations | answers, time, quitting, gaming and the observation model | observation-measurement, familiarity-recognition, option-elimination | graded observations deferred |
| X̂, the estimate | the state estimation model | state-estimation (E3) | outside the loop |
| Y*, valued outcomes | plural, and can conflict (learner, teacher, institution) | observables only | no plural objective |
| w and v, noise | unexplained variation kept as four parts: unobserved structure, unmodelled agency, measurement noise, irreducible noise | none | item `residual-four-parts` |

What public data cannot yet support, in the frame's own list: transfer between skills (F-transfer), the learner's way
of acting changing over time, long-run projections, context beyond class identifiers, and what the general level is
made of beyond class and earlier attainment (item `g-composition-abilities`). The frame's other problems to keep
visible are handled elsewhere: identifiability on paper (step 4), confounding by the policy, equifinal rivals
carried as flags (§5.5), nonergodicity (PREREGISTRATION.md P11).

## 4. Data

- **Authority for where each corpus comes from, its licence, checksum and how to fetch it:** `data/data-sources.json`
  (`python3 data/data_sources.py --check | --status | --fetch <id>`).
- **Authority for what each corpus holds and can answer:** an index kept by the maintainer's data-expert agent (not public).
- **Authority for spent, held-out and reserved status, and for simulator seeds:** `holdout.yaml`
  (`python3 ../shared/holdout.py --check | (no flag: the table)`), read by `shared/semisynth.py` and
  `data/data_sources.py`; PROCESS.md §39 states the rules, and each test flight's `corpus` in `flight.yaml` names what it
  reads. The registry, not this file, says which corpora are reserved.
- Raw data never enter the repository (CLAUDE.md).

## 5. From uncertain to certain: one view

A component model starts as an idea and becomes more certain by passing a sequence of checks, each more expensive
than the last. Cheap checks come first so that weak ideas are dropped before they cost much. This section shows the
whole path once. It is assembled from PLAYBOOK.md §3 (item states), §5 and §5b (the certainty ladder), §5d–5e (rigs
and gates) and PROCESS.md §1; where it and PLAYBOOK disagree, PLAYBOOK wins and this section is fixed.

Two records are kept, and they answer different questions:
- **Item state: where a piece of work is.** An item is one unit of work: a miss, a target correction, a change to a
  component model, a data question. Its state (noticed, triaged, designed, built, adopted, parked, rejected) moves as
  the work moves, and it ends when the work ends. Kept in `out/ledger/items.ndjson`.
- **Rung: how certain a component model is.** C0 to C6, a property of the component itself, which builds up over many
  items and stays after they close. Kept in `mechanisms.yaml`, separately for the component alone, its block, and the
  whole model.
An item's progress is what earns a component its rungs: the steps below show which.

The two are not counted against each other. A rung is earned by **evidence about the component**, named in its
definition: C1 needs written rivals, a null, a falsification signature and conditions; C2 needs the switch and the
closed-form checks; and so on. When a piece of work produces that evidence, the component's record in
`mechanisms.yaml` is updated with the file or decision that shows it, and `mechanisms_registry.py --check` refuses a
rung whose evidence, or the evidence for any rung below it, is missing. Rungs are cumulative: a component sits at the
highest rung whose evidence exists along with every rung beneath. A component usually has several items open at once,
in different states (one data-tested, another just noticed), and none of that changes its rung until the evidence is
recorded. Nothing yet links the two records automatically (§10, candidate 10).

### 5.1 Rules that apply at every step

- **The rule is written first.** What will be measured, and what counts as a pass, is committed before anything runs.
- **Each step may decide only certain things.** A cheap check can rule an idea out but never confirm it; only the later
  steps can. The project's log refuses a conclusion a step is not allowed to draw (`discovery_ledger.py`).
- **A failure goes back to triage** (step 1), never straight to another attempt. Before any constant or formula is
  changed, someone with no part in the work checks the cheaper explanations first.
- **Convergence stop.** After two registered runs, or three calibration attempts, that each fail on a different single
  target, the work goes back to the first triage question and is not tuned again.
- **At any step** work can be **parked** (waiting on a named blocker) or **rejected / pruned** (with the reason kept).
- **Every move is logged** as a change of state in `out/ledger/items.ndjson` (`items.py`).

### 5.2 The path

```mermaid
flowchart TD
  S0(["0 · Something starts the work"]) --> Q1{"A miss or a failure?"}
  Q1 -- "yes" --> T["1 · Triage: what kind of problem is it?"]
  Q1 -- "no, a new idea" --> C0["2 · State the formula"]
  T -- "the target, the statistic, the arithmetic or the code" --> FIX["Fix it and stage the correction"]
  T -- "a constant" --> CAL
  T -- "the formula's shape" --> FS["Form screen (optional)"]
  FS --> C0
  T -- "the theory" --> C0
  C0 --> C1["3 · Specify it and have it reviewed"]
  C1 --> B["4 · Check it on paper"]
  B --> Q2{"Do the rivals predict something public data could show?"}
  Q2 -- "yes" --> DT["5 · Data test<br/>(instrument gate first)"]
  DT --> BU
  Q2 -- "no" --> BU["6 · Build it behind a switch"]
  BU --> Q3{"Can its block be tested alone?"}
  Q3 -- "yes" --> WT["7 · Wind tunnel"]
  WT --> CAL
  Q3 -- "no: it carries a flag" --> CAL["8 · Calibrate and check for harm"]
  CAL --> PF["9 · Pre-flight"]
  PF --> AD(["Part of the base model"])
  AD --> Q4{"In the next test flight's scope?"}
  Q4 -- "yes: the claim being tested" --> TF["10 · Test flight<br/>(instrument gate first)"]
  Q4 -- "not ready: a secondary or exploratory readout" --> TF
  TF -- "primary claim passes" --> PASS(["C5; on a second dataset, C6"])
  TF -- "secondary or exploratory findings" --> S0
  FIX -- "waits for the next registration" --> PF
  B -. "fails" .-> T
  DT -.-> T
  WT -.-> T
  CAL -.-> T
  PF -.-> T
  TF -. "primary claim fails" .-> T
  DT -. "instrument gate fails" .-> NR(["Not read: fix the instrument"])
  TF -.-> NR
  classDef gate fill:#fbf0dd,stroke:#9a5a0b,stroke-width:2px,color:#18202e
  classDef stop fill:#f8e3e1,stroke:#a1302a,color:#18202e
  class DT,TF gate
  class NR stop
  linkStyle 26,27,28,29,30,31,32,33 stroke:#c0392b,stroke-width:2px,stroke-dasharray:5 4
  linkStyle 22,24,25 stroke:#7a8597,stroke-width:1.5px,stroke-dasharray:9 5
```

Solid lines are the way forward. Red dotted lines are failures: they return the work to triage, or, when an instrument
check fails, leave the result unread until the instrument is fixed. Grey dashed lines are report-only: a component
flown as a secondary or exploratory readout (§5.6), the findings that come back as new work, and a staged correction
waiting for the next registration (step 9) to apply it. The two amber steps
are the tests on real data; each passes the instrument gate (below step 4) before any of its results is read.

### 5.3 The steps

**0 · Something starts the work.** Work begins in one of these ways (PROCESS §1):
- a target the model misses: its statistic falls outside the published range on most runs;
- an odd result while exploring, such as an effect with the wrong sign;
- a reviewer finds an error in a design, or a newly read study contradicts something in the model;
- a data test or test flight fails;
- a new idea for a component model, from the literature or the maintainer.
Misses and failures go to triage. A new idea starts at step 2.

**1 · Triage: work out what kind of problem it is before changing anything.** A miss can be wrong at seven levels,
checked cheapest first:
1. the target itself (wrong age group, wrong source, wrong number);
2. the simulator statistic (the simulator computes something different from what the study measured);
3. the arithmetic;
4. a bug in the code;
5. a constant set to the wrong value;
6. the shape of the formula;
7. the theory: a different explanation fits.
Levels 1–4 are fixed directly and written down as a staged correction. It waits for the next registration (step 9),
which applies it, so that results already scored are not rewritten in the meantime. A constant goes to step 8. A formula's shape or a theory goes back to
step 2, sometimes through the form screen. For levels 5–7 a trace first shows which parts of the model produce the
statistic. *Item state: noticed → triaged → explained, or → fix → staged.*

**Form screen (optional, when triage says the formula's shape is wrong).** The formula is temporarily replaced by a
flexible curve fitted to a public dataset, constrained only by what theory insists on (for example, that forgetting
never shrinks as the gap grows). The same fit is repeated with the inputs shuffled. If the real fit has a shape the
shuffled one lacks, that shape is proposed as a new formula, which starts at step 2. The form screen itself decides
nothing.

**2 · State the formula.** Write the component model's equation, and name the published source for every term in
it. A term with no source keeps the component below the first rung. *Rung earned: C0, stated.*

**3 · Specify it, and have it reviewed.** Four things are written down:
- at least two **rival explanations** and a **null** (what the world would look like without this component), each
  with the prediction that would tell it apart from the component;
- a **falsification signature**: a result, stated in advance, that would show the component is wrong;
- the **conditions** where its evidence holds: ages, tasks, settings, time spans.
Then two independent reviews: a fresh reviewer of the same model family, and a model from another provider asked
for the strongest objections. Each objection is answered in an amendment. *Item state: designed → reviewed. Rung
earned: C1, specified.*

**4 · Check it on paper.** Before anything is simulated, the component is drawn as a diagram of what raises or lowers
what, and simple arithmetic is done on that diagram. This can show that a design cannot work: there is no route from
the component to the finding it should explain, the finding is out of reach whatever the numbers, or a rival would
produce exactly the same data so that no study could tell them apart. It can rule an idea out but never confirm it.
It also cannot say whether an effect will come out positive or negative; only the full simulation can. *Code name:
balsa (`rig0-balsa`).*

**The instrument gate (before steps 5 and 10, the two tests on real data).** Not a step of its own: a set of checks
that must pass before any result on real data is read. They test the measuring equipment, not the model:
- **detection floor:** made-up outcomes laid over the real dataset's structure; the measurement must read zero where
  nothing was planted and find what was planted. If it fails, the result is not read;
- **rehearsal:** the whole pipeline run on a spent dataset, to check it works;
- **spread runs:** for each flagged component, how much the results move when it is switched off;
- **code check:** an independent reviewer checks the code and records a fingerprint of every file, so exactly the
  checked code runs;
- **sealing:** outputs are locked until the scorer opens them once.

**5 · Data test (when the rivals predict different things that public data could show).** It passes the instrument
gate first, and two checks of its own: on simulated data of the same size, the test can tell the rivals apart (by more
than 2.8 standard errors), and the dataset contains the cases the question needs. Then the test, written in advance, runs on a spent public dataset and says which rival the
data favour. *Item state: data-tested. Counts toward C4 once the component reaches C3.*

**6 · Build it behind a switch.** The component is coded behind an on/off switch, off by default. With the switch off
the simulator's output must be identical, bit for bit, to its output before the change: proof that the new code does
nothing unless turned on. Test cases simple enough to work out by hand are added to `checks.py`, showing the code
computes what the equation says. *Item state: built. Rung earned: C2, verified.*

**7 · Wind tunnel (when the component's block has a finding of its own and its inputs can be supplied).** The block
(the component and the others it updates with in the same time step) runs alone, its inputs fed with fixed values, a
fixed schedule or data replayed from elsewhere. Does it reproduce its own finding with everything else held still?
When no such test is possible, the component goes on carrying a flag: wherever it is used, how much its uncertainty
could move the results is reported. *Rung earned: the isolated level. Code name: `rig1-windtunnel`.*

**8 · Calibrate and check for harm.** The whole simulator runs at full size, on random seeds already used for
exploration. The component's constants are set by a fitting rule written before looking. Every target is checked, not
only the ones the change aims at: any target that gets worse counts as harm. The change passes only if every target
it is judged on sits comfortably inside its published range, at least one seed-to-seed spread from the edge.
*Item state: calibrated → screened. Rung earned: C3, calibrated. Code name: `rig3-full`.* Two optional helpers come
first when there are many variants or constants to search:
- **scale model:** the whole simulator at 500 learners, about 2 minutes a run, used to screen variants on the
  statistics shown to behave the same at that size (`rig2-scale`);
- **emulator:** a statistical stand-in trained on scale-model runs, which predicts the simulator at settings never
  run. Being approximate, it may only rule out regions: say that no setting in part of the constants' range can reach
  a target, so no runs are spent there. Anything it picks is run on the real simulator before it counts. It decides
  nothing (`rig2e-emulator`).

**9 · Pre-flight: a registered run on fresh seeds.** A written plan states the tests and pass rules. A reviewer with
no part in the work approves it, and it runs once on random seeds never used before. A registration also applies the staged corrections waiting for it. If it passes, the change becomes
part of the base model. When the targets that pass were never used to set anything, and their link to the source
study is complete, the component reaches the fifth rung within its conditions. When a test flight is next, the
pre-flight also includes a dress rehearsal of the flight's prediction on a spent public dataset: that checks the
prediction and the code end to end, but is not an honest test, because the dataset has already been looked at.
*Item state: registered → adopted. Rung earned: C5 at the integrated level. Code name: `rig3b-preflight`.*

**10 · Test flight (for components inside a flight's scope; so far, only state estimation).** A prediction written in
advance runs on a public dataset nobody has looked at. The outputs are sealed, and scored once. A pass means the
component predicts real learners within the flight's scope. A pass repeated on a second dataset is the top rung. A
failure goes back to triage, starting with the flagged components. A test flight can also carry secondary and
exploratory readouts for components not ready to carry its verdict (§5.6). *Rung earned: C5 on public data; C6,
robust, on a second dataset. Code name: `rig4-flight`.*

### 5.4 What test flights test so far

One layer: state estimation. The predictions on public data come from E3, scored against Best-LR and IRT. The other
component models reach a test flight only through the pre-flight's simulator part and the spread runs, which are
computed on simulator statistics. The other layers need tests of their own (§10, candidate 5); the state estimation
benchmark is the first (the state-estimator benchmark).

### 5.5 Rivals travel with the component

Every component model is tested against its alternatives, not only against the model without it (PROCESS §21,
PLAYBOOK §7). The rivals move along the same path:
- **Step 3** names at least two rivals and a null, each with the prediction that would tell it apart.
- **Step 4** can show that a rival would produce exactly the same data. No study can separate such a pair, so neither
  is ruled out on data; both are carried.
- **Step 5** can rule a rival out, when the data favour the component and the test has passed its detection floor and
  could tell the two apart at the dataset's size.
- **Step 8** can separate them by a pattern only the component reproduces, or by switching the component off and
  showing what only it moves. Either earns C4.
- **When nothing separates them,** the order is prune (retire a rival no target needs), explore (other forms, other
  public data), or **carry both as a flag**: every output is computed under each rival, and outputs that differ by more
  than two standard errors are marked as depending on the choice. In a test flight the verdict is stated only where
  the carried rivals agree.
- **A test flight checks the rivals to its main claim** before it opens (PROCESS §45).

For the state estimation model, the rivals are the other ways of estimating what a learner knows: IRT, BKT, PFA,
Best-LR and deep sequence models such as DKT (an unpublished comparator is left out). The test flights use
two of them, Best-LR and IRT, as registered comparators. The benchmark (the state-estimator benchmark)
is a step 5 data test of all of them across several public datasets. A rival that predicts better on held-out data
than the component is not quietly dropped: the result goes to triage, and the component's design is reconsidered.

### 5.6 A test flight carries three tiers

A test flight is scoped around one main claim, but it can carry more (test flight 2):

| Tier | What it holds | Effect on the verdict |
|---|---|---|
| **Primary** | the claim the test flight exists for, made by components that passed the path or carry a reported flag | decides the verdict |
| **Secondary** | predictions registered in advance for components not ready to carry a verdict, or questions the data may not answer | pass or fail is reported; never blocks the flight |
| **Exploratory** | readouts with no binding prediction, labelled as exploratory | none; what they show starts new work at step 0 |

So a component that has not passed the path can still fly, as a secondary prediction or an exploratory readout. A
primary pass earns a rung. A secondary pass is pre-registered evidence; how much it counts toward a rung is not yet
written down anywhere (§8). An exploratory finding only starts new work.

### 5.7 Techniques, and the step each one serves

Many of these come from fields that build large simulations (engineering verification, climate modelling,
systems biology, econometrics, cognitive modelling, digital twins), adopted through two reviews
(`reviews/2026-11-04-playbook-external-review.md`, `reviews/2026-11-04-tangled-systems-review.md`) and a third on
digital twins. Status is as far as the 9 Nov audits found.

| Technique | What it does | Step | Status |
|---|---|---|---|
| Trace | splits a statistic into the paths through the model that produce it | 1 | in use (`traces/`) |
| Five-lens panel | independent readers look at a stuck clash as a computation, concept, theory, mathematics and measurement problem | 1 | in use, for clashes that survive cheaper steps (`reviews/panel/`) |
| Sloppy-model analysis | from the emulators, how many independent directions the outputs can move in as the constants change; a target outside them needs a new mechanism, not tuning | 1 | described (PROCESS); not confirmed run |
| Structure catalogue | kinds of structure that break a constraint the model has and reality lacks: mixtures of learner types, several time scales, thresholds, flexible links | 1 → 2 | in use as a design reference |
| Form screen (grey-box) | a mechanistic model with one learned piece, read against a shuffled control | 1 → 2 | used once (E3's gap term) |
| Latent slot | a flexible slot where failures meet, fitted, then read by sparse or symbolic regression and named | 1 → 2 | described; `a separate study` |
| Minimum grey-box model | which parts of the state earn their place by held-out forecasts | 2 | a study (`a separate study`) |
| Identifiability on paper | whether rivals can be told apart at all, and whether a band is reachable | 4 | in use (`balsa.py`) |
| Separability and recovery checks | on simulated data, can the test tell the rivals apart at the real sample size | 5 | a rule (PROCESS §26) |
| Detection floors, positivity | the instrument finds a planted effect; the data hold the cases needed | 5, 10 (the instrument gate) | rules (CLAUDE.md) |
| Ablation | switch one component off and see what moves | 8, and for cones and influence | in use (`discrimination.py`); 10 component models have no off switch |
| Sensitivity analysis | how much each constant moves each statistic; Sobol indices only above their floor | 8 | in use (`sensitivity.py`) |
| History matching | a designed sweep of the constants with an emulator per statistic, ruling out settings that cannot reach the targets, wave by wave | 8 | in use (`history.py`), with a protocol (PROCESS §9) |
| Untangling a coupled model | classify every link; declared interfaces; feed a block real data; separate fast from slow; report only the parameter combinations the data fix | 7, cross-cutting | mostly not started (PLAYBOOK §5c; the update-order check has waited since 4 Nov) |
| Robust evaluation matrix | every flight prediction computed under each carried rival; the verdict only where they agree | 9, 10 | adopted |
| Slow and fast learners apart | false mastery reported separately for each | 10 | adopted |

### 5.8 What spent data are still good for

A spent dataset can no longer give an honest test of a prediction, because choices have been made while looking at it.
It is still valuable: each one is a different shape of real data (another platform, population, clock, density of
answers), and every extra shape is a chance for a method to break before it reaches held-out data. The programme
already uses spent data in four ways:
- **Instrument checks on every shape.** Detection floors are laid over each spent dataset's structure, so an instrument
  is shown to work on several shapes, not one.
- **A rehearsal bank.** A choice made on one spent dataset (a statistic, a pass rule, a floor) must hold on the others
  before it is used on held-out data (the maintainer, 7 Nov; test flight 2's gate G7).
- **Semi-synthetic worlds.** Simulated outcomes laid over a real dataset's structure keep the real data's shape while
  making the truth known (`shared/semisynth.py`).
- **Development and data tests** (step 5), and the benchmark's comparison of state models across five spent datasets.

Two proposals would get more from the bank (§10, candidate 11):
- **Leave one dataset out.** Make each development choice on all but one spent dataset and check it on the one left
  out, in turn. The spread of results across the left-out datasets estimates how well a choice generalises to a new
  shape, before any held-out data are spent.
- **Report every result across the whole bank,** with the spread between datasets beside it, so a result that holds on
  one shape only is visible as such.

### 5.9 How a target becomes a firm test

Targets need the same kind of path as component models. A target is only as useful as it is trustworthy: a band from
a weak study, or one measured at a different age, or one the simulator computes differently from the source, tests
little. The fields to show a target's progress already exist in `targets.yaml`; they are not yet read as one ladder
(proposal, §10 candidate 12). Each rung needs the ones before it:

| Rung | A target reaches it when | Field in `targets.yaml` |
|---|---|---|
| T0 sourced | its source is recorded: citation, table, how fully it was read | `source` |
| T1 estimand stated | what the study measured is written down: all nine estimand fields (population and age, unit, instrument, reliability, timing and lag, contrast, controls, estimator, observed or latent) are established, or carried by a valid assumption; `unspecified` does not count | `estimand` (`target_registry.py` `ESTIMAND`) |
| T2 graded | two graders who have seen no model output have graded each clause from the source alone | `clauses[].grades`, `status: in-force` |
| T3 mapped | the simulator statistic computes the same thing, field by field, or each difference is converted or declared | `provisional: false` |
| T4 discriminating | switching some component models off moves it and switching others off does not, so it can tell them apart | `discriminating` |

Three things sit beside the ladder rather than on it:
- **Age** is a lever, not a rung (maintainer decision, 1 Dec 2026; T5 "on-age" is retired). The simulator can be run
  at the source's ages (`world.AGE_CYCLES`), so a target is read at the ages its estimand records instead of having to
  match one simulated age. `age_status` stays as information.
- **Firmness** is uncertainty, not a rung (maintainer decision, 1 Dec 2026; "T4 firm" is retired, and "discriminating",
  formerly T6, is now T4, so the ladder has no gaps). Most education research is graded soft, and the gate left one
  target above T3. `firmness()` reports each target as firm (every clause the band tests graded firm, `clauses[].role:
  acceptance`) or soft; a reading carries a soft grade as added uncertainty and reports whether each finding survives
  without the soft targets. A finding that rests on soft targets alone is reported as a question for the field, not
  as a result. Ladder records written before this name no rungs and are read with the old six.
- **Role** (tuned, held-out or diagnostic) is what a target is used for, set before any fit. Only a held-out target can
  test anything; a tuned one has been used to set constants.
- **Corrections** to a target are work items: noticed, triaged, fixed, staged, then applied at the next registration.
  As with components, the item records the work and the rung records how trustworthy the target now is.

`target_registry.py --summary` prints a related funnel for held-out targets only: held-out → counted (its finding
decides a live verdict) → credited (not marked as passing for the wrong reason) → age-matched → discriminating, and
how many of those are fully mapped.

## 6. The rules behind each step

- **Triage levels**, cheapest first, with PROCESS §13's classes beside them:

  | Level (PLAYBOOK §1) | PROCESS §13 classes |
  |---|---|
  | 1 target | wrong target; source as a product |
  | 2 simulator statistic | not a real miss |
  | 3 arithmetic | not a real miss |
  | 4 code | |
  | 5 parameter | settings |
  | 6 form | form; conflation; collapsed heterogeneity |
  | 7 theory | missing mechanism; surplus mechanism |

- **Item states and the convergence stop:** PLAYBOOK §3; each item's state is in `out/ledger/items.ndjson` (`items.py`).
- **The certainty ladder** (C0 stated → C6 robust), recorded per level (isolated, subsystem, integrated) with a support
  tier and construct coverage: PLAYBOOK §5b; values in `mechanisms.yaml`.
- **Rigs and gates:** PLAYBOOK §5d–5e; the ledger refuses a decision a rig may not make (`discovery_ledger.py`
  `RIG_MAY_DECIDE`).
- **Targets:** record fields, roles, blind grading and staging: PLAYBOOK §4; values in `targets.yaml`; staged
  corrections in `targets.py` `STAGED_*`.
- **Test flights:** scope, cone and readiness in `flight.yaml`; gates and sealing in each test flight's runner
  (`flight2.py` docstring) and registration under `reviews/`.
- **Rules and why they exist:** PROCESS.md (numbered, dated). PLAYBOOK.md is the route through them.

## 7. Where each fact lives

| Fact | Authority | Note |
|---|---|---|
| Component models | `mechanisms.yaml` | `mechanisms_registry.py --check` |
| Constants | `constants.yaml` | `constants_registry.py --check` |
| The release base (the settings every study reads on) | `release_base.py` |; world.py's defaults are it since row 404 (D0026); `--check-staged` is run by hand |
| Targets and staged corrections | `targets.yaml`, `targets.py` | `target_registry.py --check` |
| Equation spans in the code | `code_anchors.yaml` | `doc_sync.py --check` |
| Subsystems, flights, readiness | `flight.yaml` (computed block) | `flight_readiness.py --check`, `--headline` |
| Flight and pre-flight results | `out/*-RESULT.json`; `flight_history.py` | |
| Registrations | `reviews/*-registration.md` from 4 Nov; PREREGISTRATION.md before | PREREGISTRATION.md stopped on 4 Nov |
| Decisions | `the earlier decision log (not in this repository)` | |
| Verdicts from outside this folder, and what is done with each | `findings.yaml` | `findings_registry.py --check` |
| Open items and their states | `out/ledger/items.ndjson` | `items.py` |
| Running work | `out/ledger/work-in-flight.json`; a working note not in this repository "running" | |
| What waits on the maintainer | a working note not in this repository | |
| Seeds and corpora: spent, reserved | `holdout.yaml` | `../shared/holdout.py --check`, in CI |
| Data sources and contents | `data/data-sources.json` | |
| Rules | PROCESS.md; PLAYBOOK.md for the route | |
| Setup and machines | SETUP.md | |

**Where to see the current state.** Never from a hand-written count. a working note not in this repository (generated by
`a working note not in this repository`) is meant to be rebuilt on every heartbeat (PROCESS 44); the dashboard artifact is its
daily snapshot (`a working note not in this repository --check`). The model pages come from `model_pages.py`
(`doc_sync.py --check`). README.md is a short pointer here; the record of versions v3–v7k and the studies after them
is README-HISTORY.md. STATUS.md is retired (`a working note not in this repository`): pattern and mechanism status is read from
a working note not in this repository, `flight.yaml` and the registries.

## 8. Known drift (9 Nov; brought up to date after the cleanup, 10 Nov)

From two read-only audits on 9 Nov (the programme's 2026-11-09-repo-cleanup.md (not in this repository), which carries the full lists). The
cleanup of 10 Nov (the programme's 2026-11-10-cleanup-plan.md (not in this repository), moves in a programme note (not in this repository)) closed
the items it could; what is listed here remains.

**Bearing on how the model is tested:**
- PLAYBOOK §5d and `flight.yaml` define the pre-flight (rig 3b) as a simulator registration only; `preflight2.py`
  also ran E3 on a spent public corpus, as §5 step 9 describes.
- Rig numbers carry sub-numbers (1h, 2e, 3b) added as variants; two of them are helpers that never decide.
- Flagged-component spreads are computed on simulator statistics, while test flights 1–2 test E3.
- The documents say "floor", "flight" and "harness"; this file uses "detection floor", "test flight", and
  "simulator statistic" or "scorer" (§2).
- Two triage vocabularies (§6): PROCESS §13 is now marked superseded by PLAYBOOK §1, but no crosswalk maps its classes
  onto the levels; "harness" has four meanings.
- The four decompositions in §3 have no checked crosswalk; the system frame's parts are mapped to component models by
  hand (§3.1), and no code reads the frame.
- Staged target corrections (the off-age batches, 4 Nov) wait for a registration nobody has scheduled.
- No rule says how much a secondary test-flight pass counts toward a component's rung (§5.6).
- Verdicts reached elsewhere in the repository do not always reach the component models they bear on
  (`reviews/2026-11-10-unapplied-findings-audit.md`, `reviews/2026-11-10-system-model-drift-audit.md`):
  - contradicted in the simulator with no decision: the grey-box study's rulings (applied to E3 only), and effort's
    day state, which persists far less in the data than in the model (parked, uncited in `mechanisms.yaml`);
  - fixed in E3 but not in the simulator: short-gap forgetting (E3's gap term);
  - no trace at all: transfer (S7), the class as context (H-CTX), a common learning rate, graded observations and
    rater method variance (S4, MTMM-1), anxiety and self-efficacy by item difficulty (PISA), skill-specific mastery
    against later outcomes, and what ends a session (multi-outcome);
  - the system frame's commitments were never mapped (mapped 10 Nov: §3.1 and the crosswalk).
  Each is now an entry in `findings.yaml` with a disposition and an item (10 Nov). The simulator changes
  themselves still go through §5; the items await triage.
- The state estimation model that flies (sparse-item pooling, the gap term) has never been recovery-tested on the
  simulator: the recovery test was last run on 5 Nov, before both were added, and the simulator cannot produce the
  session-start drop the gap term models. Item `e3-simulator-alignment`.
- "Significance" names at least four different constructs in the repository (task value; a felt sense of significance
  in the activity; mattering to others in the class; the system frame's relational significance). Item
  `significance-candidate` holds the disambiguation.

**Bearing on what is spent and what is held out:**
- ASSISTments 2012-13 is reserved for flight 3, yet six earlier studies read its outcomes; own check
  is open (`out/audit/retention-blocker-2026-11-07.md`). `holdout.yaml` records the reservation and the dispute, and
  `shared/semisynth.py` does not refuse the corpus by name (no file stem is listed).
- Pinned flight-2 code keeps its own seed and corpus constants and cites a working note not in this repository (now a pointer to
  `a working note not in this repository`); frozen registered scorers (`il3_credit.py`, `score_flight1.py`, `score_overlay1b.py`,
  `traces/il3_counted.py`) still say "reserved in a working note not in this repository" in comments, left unedited because their hashes are
  recorded in registrations. `holdout.yaml` is the current record.

**Bearing on whether the current state can be read:**
- a working note not in this repository lags the latest decisions by hours.
- Both model pages are out of date (`doc_sync.py --check`), and their pattern table still cites STATUS.md as its
  source.
- `mechanisms_registry.py` reads its open-miss counts from the retired 4 Nov pattern table (`a working note not in this repository`) until a
  registry source replaces it; the `basis` strings in `mechanisms.yaml` still name STATUS.md.
- a working copy path is hard-coded in flight 2's pinned code (`flight2_loader.py`, `flight2_floor.py`,
  `flight2.py`, `score_flight2.py`) and in about 45 other scripts (the programme board's repo_checks_scratch_baseline.txt (not in this repository), a ratchet):
  flight 2 cannot be re-run from another session. Changing pinned files needs an amendment, so this waits until flight 2
  is scored (cleanup work queue §4), as does moving the bootstrap and derangement helpers into `shared/`.
- Three worker branches hold work that is not on main (the programme's 2026-11-10-branch-prune.md (not in this repository), verdicts).

## 9. Questions for the maintainer

1. ~~Which north star does the repository serve?~~ Answered 9 Nov: the holistic learning model; the assay is
   secondary and may resume after it (§1). The root README and CLAUDE.md are to be rewritten around this.
2. **Should the system frame be the official map of the learner?** The frame (§3.1; first written in
   the programme's SYSTEM-MODEL.md (not in this repository), folded in and archived 10 Nov to the programme's SYSTEM-MODEL.md (not in this repository)) divides a learner's situation into learner state, goals
   and task structure, context, other actors, design, activity and observations. §3.1 records it as a candidate map,
   with the parts that have no component model (design, context) as known gaps. If it becomes the official map, each
   layer in §3 is recorded as a named part of it in a checked file. If not, §3.1 is removed and §3's layers stand
   alone.
3. ~~**Seeds and corpora:** move a working note not in this repository's ledgers into a checked registry that `semisynth.py` and the scorers read?~~
   Done 10 Nov: `holdout.yaml`, checked by `shared/holdout.py --check`, in CI since Dec 2026.
4. ~~Unapplied verdicts and the system frame's drifts.~~ Answered 10 Nov: the simulator may be richer than a
   forecasting model, each kept term carrying the grey-box verdict as a rival; graded observations deferred
   with a named blocker; intervention claims out of scope until the attribution gate passes; the loop
   closes after the state-estimator benchmark; significance is named sense by sense first.

## 10. Process improvement candidates

Proposals, not adopted. Each names the drift or cost it answers.

1. *Built 10 Nov where the model was first developed; the script is not in this repository, so nothing here checks this file.* **Make this file checked.** A `doc_sync.py` entry that fails when a file this overview names as an authority is
   renamed or removed, or when a term listed as older appears in a newly added document.
2. **One decomposition.** Adopt the layers of §3 as canonical: add a `layer:` field to each subsystem in `flight.yaml`,
   checked like the other registries, and generate the model page's layer diagram from it.
3. **Renumber the rigs without sub-numbers**, as the steps of §5: the helpers (emulator, form screen) leave the
   numbered sequence because they never decide, and the pre-flight becomes its own step with its two parts named
   (simulator registration, dress rehearsal). The ledger ids in `discovery_ledger.py` keep the old names as aliases,
   so the record stays readable. PLAYBOOK §5d–5e change in the same commit.
4. **Disclosures that bear on the test flight.** Compute flagged-component spreads on the flown model's predictions, or
   label them as simulator disclosures.
5. **Per-layer tests on public data.** Give each layer a test flight of its own, driving its inputs from what a corpus records
   (PLAYBOOK §5c step 3). State estimation first, through the benchmark.
6. **A vehicle for staged corrections.** A standing target-overlay registration after each test flight, so staged
   corrections never wait without an owner.
7. **Climb the ladder where it is cheap.** Many C1 and C2 next steps are marked "now" (signatures, closed-form checks)
   and are untaken because flagged flight routes clear flights without them. A short sprint on the flight-3 cone.
8. **Record C4 evidence held pending C3,** so a passed discrimination test is visible while calibration fails.
9. *Built 10 Nov: `reviews/2026-11-10-flight2-review-depth.md` (the measurement; its proposals bear on Amendment 12).*
   **Review depth scaled to risk.** Flight 2 has taken 11 amendments and 8 code-check stages. Measure which review
   stages caught real errors (the process ledger already logs them) before adding more.
10. *Built 10 Nov: `rung_watch.py`, run by hand; it needs the item ledger (`out/ledger/items.ndjson`), which is not in this repository.* **Link items to rungs.** When an item that produces rung evidence closes, `items.py` names the component and the
    rung, and `mechanisms_registry.py --check` warns when the evidence exists but the rung was not updated (§5).
11. *Built 10 Nov: the state-estimator benchmark §6.3.* **Use the spent-data bank for generalisation.** Leave-one-dataset-out development and results reported across the
    whole bank (§5.8).
12. *Built 10 Nov: `target_registry.py --ladder`, run by hand.* **A target ladder.** `target_registry.py --ladder` prints each target's rung (T0–T4, §5.9) and the count at each,
    so a target's progress, and the programme's stock of firm tests, is visible beside the component ladder.
13. **Every finding reaches what it bears on.** *Adopted 10 Nov: `findings.yaml` and its checker, `findings_registry.py`,
    run by hand; it needs the same item ledger.* A study's verdict that bears on a component model, target or constant
    is recorded against it in `mechanisms.yaml` or `targets.yaml` with a disposition (applied, rejected with a reason,
    or deferred with a blocker), and a check lists verdicts with none. Today the discovery ledger covers work inside
    the whole-model folder only.
14. **One name per construct.** A construct used in more than one place (significance, value, engagement) gets one
    definition and its measures in a glossary the registries check, before a component model is built on it.
15. **Keep E3 and the simulator aligned.** E3 is the holistic model's state-estimation component, tested on its own.
    Two rules would keep the two in step: every change adopted into E3 from public data opens an item for the
    simulator component that should produce the same phenomenon (or records why it should not); and E3's recovery test
    on the simulator is re-run after every change to E3 or to a component whose output E3 reads.
