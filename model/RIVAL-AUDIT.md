# Rival audit: each rival written as a world configuration (no simulation)

*16 Nov 2026. PLAYBOOK 12.2 step 1. Data: `rival_audit.yaml`. Checker and table generator: `rival_audit.py`. No
simulation was run, no corpus was opened, and no pinned file was changed.*

**Coder: one AI session (claude/unspecified), single reader, not validated.** Every PRESENT, PARTIAL and ABSENT code,
every buildability class, every gap assignment, and every judgement that a target "sees" a rival was made by one reader.
There was no second coder and no human reference. `rival_audit.py --check` checks two things:

- the codes are consistent with one another;
- every citation into the code still holds at HEAD.

It does not check that the codes are right. Use the tables to decide where to look, not as findings.

## The idea

David's idea: writing a rival as a world configuration is itself a structural audit.

- **What the spec has to name.** To write the switch you have to name four things:
  - the state the rival reads;
  - what it changes;
  - the edges and parameters it needs;
  - the observable its own literature uses to test it.
- **Missing pieces.** Where world.py lacks the variable or the edge, the model is missing a piece.
- **Missing targets.** Where the rival's distinguishing prediction runs through a mediator that no target measures, that
  mediator is a missing target.

## What was audited

Every register of rival forms in the whole-model folder:

- **mechanisms.yaml:** the `rivals` of all 29 mechanisms (94 entries).
- **a working note not in this repository:**
  - section 14a (20 named rivals);
  - section 14b and fix-queue rows 18-27 (model questions);
  - the judgement rows 18-27 that name a rival form;
  - section 6 (stage-like change);
  - rows 30 and 34.
- **The rival scripts:**
  - `rival_attribution_rc.py` (R1 and R2);
  - `rival_spacing_p8.py` (rivals A and B);
  - the three coupling scripts. They test one rival between them: common cause plus retention.

Duplicates across registers are merged into one rival, and each rival lists every register entry it appears under.
Ten register entries are excluded, each with its reason in the YAML. They are:

- parameter values (`G_STAB`, `FAIL_FRAC`);
- limitations with no rival written (`GOAL_SCALE`, `V8E2_A`);
- explanations of a target miss by the target or the simulator statistic;
- `flight2_rivals.py`'s data explanations;
- the flight 2 estimator rivals;
- the review notes, which repeat rivals already listed.

## How to read the codes

**Pieces.** Each piece of model a rival needs is coded once:

- **PRESENT:** cited to a function and line in world.py, or in another file, at HEAD.
- **PARTIAL:** cited, but present only in a weaker form, outside world.py, or behind a patch rather than a world.py
  constant.
- **ABSENT:** carries regexes that must not match world.py at HEAD, and the structural gap it belongs to.

**Classes.** A rival's class follows from its pieces, and the checker enforces it:

- **A:** a constant switch possible now on a clone.
  Eight class-A rivals had no switch: four readings of a simulator statistic and four estimator forms. One of
  them, the suppression artefact, also needed a world switch. The rival screen first left them out as "not a world
  setting". Its Amendment 3 (16 Nov) treated them as missing switches and built each one (`diag/missing_switches.py`;
  fix-queue rows 62-69). Each entry's `screen:` field gives the result.
- **B:** an equation change using existing state.
- **C:** needs new state or a new edge. A new causal dependence between existing variables counts as a new edge.
- **D:** needs a new kind of entity or process.

```
python3 rival_audit.py --check      # anchors at HEAD, absence regexes, classes, target keys, sources, this file in sync
python3 rival_audit.py --write-md   # regenerate the section below from the YAML
```

## Reading the results

- **Two in five rivals need model that is not there.** 51 of the 123 rivals are class C (44) or D (7): they need a new
  state, a new edge or a new kind of entity before they can be run at all. 42 are class A and 30 class B.
  - **What an ensemble of today's switches samples.** A world ensemble built from today's switches
    (WORLD-ENSEMBLE-DESIGN step 1) can reach only the A rivals without a world.py change. Most of those are removal
    tests and the memory rivals, which run 4 found the spent targets barely see.
- **The gaps cluster.** The ranked table below lists 14 gaps.
  - **Largest:** momentary states on short time scales (G3, seven rivals).
  - **Five rivals each:** transfer representation (G11), items and options as objects (G2), traits formed from history
    (G8), learner-specific process parameters (G5), and cross-construct edges (G14).
  - **Most likely to change design advice:** six gaps are coded "yes": G11, G2, G8, G1, G4 and G9.
  - **Items and options as objects (G2).** The world treats an item as difficulty, format and one lure scalar. Four
    kinds of rival need more:
    - content that invites gaming;
    - content that drives quitting;
    - per-option plausibility;
    - option content (whether the learner's produced answer is among the options).
  - **Traits formed from history (G8).** Mindset, parent help and task-class exposure are drawn at build and never
    respond to the learner. Each has a rival in which they do, and the advice on targeting them can reverse under that
    rival.
  - **Memory below the component (G9).** Fix-queue row 30's labile restudy and row 34's item teaching value both need it.
- **The missing targets.** A registered target sees the distinguishing observable for only 24 rivals, partly for 52,
  and not at all for 47.
  - **"Partly" usually means the target reads the construct but not the contrast.** For example, H1 reads help after
    errors by attainment, not the matched within-learner contrast. P5_rich_pt is Shavelson's own G-study share, so it
    cannot separate generalizability-only from the schema term.
  - **Candidate targets.** 64 are named. 44 have an open or registered corpus that may hold them (from data/ATLAS.md;
    no corpus was opened); 20 have none. 10 are marked DEVELOPMENT ONLY because their data are spent or reserved, or the
    statistic is already published.
- **Rivals that are one gap.** `same_gap_as` in the YAML records them. The clearest groups:
  - **Coupling:** directed, conjunctive and signed coupling all need a structured, asymmetric growth graph.
  - **Formed from history:** reverse-causation mindset (R1), home common cause (R2), parental selection and task-class
    exposure all need traits that learners form from their history.
  - **Short time scales:** attention apart from effort, task-level value, two-timescale value, contextual slip and the
    slip asymptote all need momentary states shorter than the weekly or ten-day state.
  - **Transfer:** transfer-appropriate processing, structure mapping, multidimensional distance and context-cued chunks
    all need a representation of items richer than one distance number.
  - **Age:** schooling-driven capacity, age-dependent comparison, instruction-and-age-driven transfer and involvement by
    grade all need age apart from schooling. Today every learner in a cohort has the same age.
- **Rivals that conflict** (`conflicts_with`): common cause against overlap and shared opportunity; per-task
  conjunctivity against compensatory M2PL; truth-wins against regression-possible discussion. Each pair is the two
  poles of one switch, so each pair is one build.

## The Wolf test bed: a theory and a design as mechanism combinations (16 Nov; David approved)

*Added after the first pass. The counts in "Reading the results" above are the first pass's 123 rivals and 14 gaps;
the generated tables below count everything, including the nine rivals and two gaps added here. Same single coder, not
validated. No simulation was run.*

**What it is.** David framed an interview with Maryanne Wolf (EL PAÍS, Nov 2026) as a test bed for two things the audit
had not tried:
- **testing someone's theory**, by writing it as a world configuration of mechanisms;
- **testing a design** (reading on screens), as a combination of mechanisms rather than one switch.

The interview gives leads, not sizes. Sizes come only from the two meta-analyses checked against the papers in
`diag/SOURCE-CHECKS.md` ("Reading from screens versus paper"): Delgado et al. 2018 and Clinton 2019. Every other size is
marked unsourced in the YAML.

**The seven single rivals.** All are class C and OPEN, each with a next action (PLAYBOOK §12.0):

| rival | gap | what world.py lacks | what it already has |
|---|---|---|---|
| `reading-media/depth-of-processing` | G15 | a depth factor on study events; a medium input | effort scales a practice attempt's gain (`attempt`, line 1975); `restudy()` and `lessons()` read rate, never effort |
| `reading-media/interruptions` | G3 | interruption events; a resumption cost; a session as a time budget; attention apart from effort | a day-scale state; effort falls .05 per slot; a session ends only after a failed attempt |
| `reading-media/time-pressure-genre` | G15 | a time limit; text genre; medium; depth | response time is computed (and shortens with low effort), but nothing limits it |
| `reading-media/calibration` | G15 | a medium term in judged comprehension; judgement steering study time | `judged()` exists (calibration improves with level) and is read by help, guessing, discussion and attribution; review choice is random |
| `offloading/source-evaluation-disuse` | G16 | a skill of judging whether an answer is true; accept-or-check; a choice to offload | a handed answer earns no retrieval credit (`attempt`, line 1979, `COPY_NO_RETRIEVAL`); per-component decay |
| `memory/whole-skill-disuse` | G9 | a whole-skill fluency that decays in disuse | per-component decay to a floor; `prac_n` and the response speed it gives never decay |
| `reading/composite-grows-by-reading` | G4, G14, G8 | decoding to comprehension structure; reading as a vehicle for learning elsewhere; out-of-school reading volume | mutualism (L = K + M θ) and the value loop (success, self-concept, value, then rate and optional practice) already make growth feed growth; VERBAL is eight undifferentiated components |

Two new gaps were needed:
- **G15**, study and reading as events with their own processing. Today a study event teaches the same whatever the
  depth, medium, time limit or genre.
- **G16**, epistemic skills over handed information. Today a handed answer is accepted as given.

**The two combinations.**
- **`reading-media/screen-design`** (the design) is the medium input switching on four rivals: depth, interruptions,
  time pressure and genre, and calibration. The point is the signature as a whole, which no single part produces:
  - a cost of about g −.2 to −.25;
  - no reading-time difference;
  - worse calibration;
  - a larger cost under a time limit;
  - no cost for narrative text.

  Interruptions alone predict a time difference. Calibration alone predicts a cost only when reading is self-paced,
  against Delgado's larger cost under time limits.
- **`wolf/theory`** (the theory) is the screen design plus offloading, whole-skill disuse and composite growth. Only its
  screen part has a sized known answer, so the rest of it is OPEN: NEEDS A TARGET.

Both are run as factorials over the component switches (each alone, then together, as rows 55 and 56 were read).

**Proposed known answer (reading media; numbered when added to `diag/known_answers.SPECS`; B10 is row 163's).**
Values follow `known_answers.PUBLISHED`'s form (g, spread, widening). Spread is the CI half-width / 1.96, computed from
the printed interval.
- **Main contrast, screens minus paper, expository text:** Clinton g −.32 [−.48, −.16], k 22: spread .082, widening .25.
  - The widening is a judgement. The source samples are mostly older readers reading prose, against simulated ages
    8-11 on items that are not texts. Delgado finds educational level not a significant moderator, but the age
    composition was not read.
  - Sensitivity, all genres: Clinton −.25 [−.37, −.12], k 33, spread .064; Delgado −.21 [−.28, −.14], k 56, spread .036.
- **Signatures, read beside the main contrast:**
  - reading time: no difference (Clinton g .08, SE .20);
  - calibration: worse on screens (Clinton g .20, k 11; its spread is to be read from the paper before use);
  - time limit: time-constrained −.26 against self-paced −.09 (Delgado QB 4.12, p .04; spreads not recorded);
  - genre: narrative null (Clinton −.04, p .64; Delgado +.01).
- **Unsourced (no size can enter):** interruptions, offloading and source evaluation, whole-skill disuse, composite
  growth. Neither meta-analysis tests them.

**Wolf's claims a learner-level simulator cannot hold.**
- Reading as a neural "circuit of circuits", and screens rewiring it, are claims about the brain. The simulator has no
  neurons. Only their behavioural predictions enter, as the rivals above:
  - shallower processing shows as a comprehension cost at equal time and worse calibration;
  - a circuit that grows by reading shows as volume-driven spread and reading carrying later learning;
  - "use it or lose it" shows as fluency lost over a disuse gap.
- The history of literacy (the Greeks, Socrates on writing) is a cultural argument. Its testable residue is the
  offloading rival: a skill that is no longer exercised is lost.
- Both are listed under `excluded` in the YAML with this reason.

Fix-queue rows 166-174 in a working note not in this repository carry the nine rivals.

## Proposed fix-queue rows (for work queue section 0; not added here)

These are proposals only. The work queue file is written by other sessions, so none of them has been added to it.

1. **Rival audit, adopt as PLAYBOOK 12.2 step 1.** Run `rival_audit.py --check` in the checks. A new rival enters
   `rival_audit.yaml` with its pieces before any clone screen.
2. **Items as objects (G2).** Give items and options their own attributes in world.py, behind default-off switches:
   - per-template gaming and quit propensities;
   - per-option plausibility.

   This unlocks four rivals: content-placed gaming, content-driven quitting, the nominal-response floor and the
   plausibility-weighted floor. Candidate target: the content share of gaming and quit variance on assist2012.
3. **Traits formed from history (G8).** Add default-off update edges for three traits fixed at entry:
   - achievement to mindset (R1; built in rival_attribution_rc.py, port it);
   - struggle to parent help;
   - learner-specific task exposure.

   Candidate targets: two-wave achievement-to-help and achievement-to-mindset paths. Candidate data: ECLS-K:2011 half B
   (sealed) and the National Study of Learning Mindsets (candidate).
4. **Memory below the component (G9).** Port two pieces into world.py as switches, sharing one new level:
   - row 30's labile restudy;
   - row 34's item teaching value.

   Add a target for the restudy and testing crossover. P9_testing and LE_d are diagnostic only.
5. **Momentary states (G3).** Specify a two-timescale state, a day-scale part beside the weekly or ten-day one, for
   effort, attention and value. It answers judgement rows 21 and 22 and three effort-state rivals. Candidate target:
   within-session co-movement of the slow-tail share and the rapid-guess share on assist2012.
6. **Age apart from schooling (G7).** Give each learner an age within the grade. Candidate target: the within-grade age
   slope against the between-grade step on ECLS-K:2011. It answers fix-queue row 23 and four rivals.
7. **Structured growth graph (G4).** Specify the directed, conjunctive and signed coupling switches as one structured-M
   change. Candidate target: the gain-level interaction and antisymmetry on xes3g5m (reserved) or a fresh corpus.
8. **Narrow constants that rivals need.** These rivals are B only because one constant does several jobs. Split each:
   - `FAIL_LEARN`: failure, restudy and recognition-only success (PFA rival);
   - `MIS_PASS`: help and discussion (selection-only peers);
   - `ANSWER_AI_P`: one per source (judgement row 27);
   - `GOAL_SCALE`: a narrow no-goals switch (row 6).

   Each split is a constant change with bit-identity at the default.
9. **Targets that see the A rivals already built.** Several targets would let the next ensemble rule a rival in or out:
   - discriminator A (return attempts after a failed return; edmcup2023, positivity counted) for storage-retrieval;
   - the summer against matched term gap test (no open data) for interference;
   - a held-out success-against-failure spacing contrast for v7f and M1F.

   Rows 28 and 38 point the same way.

## Generated tables

<!-- BEGIN GENERATED (rival_audit.py --write-md) -->

**132 rivals** (after merging duplicates across registers; 12 register entries excluded, listed in the YAML). Classes: A 42, B 30, C 53, D 7.

**172 pieces of model** coded: PRESENT 106, PARTIAL 6, ABSENT 60.

**Targets.** A registered target sees the rival's distinguishing observable for 24 rivals, partly for 57, not at all for 51. 73 candidate targets are named: 47 with an open or registered corpus that may hold them, 26 with none; 10 marked development only (data spent, reserved or the statistic already published).

### Structural gaps, ranked by the number of rivals that need them

| gap | missing pieces | rivals needing it | changes design advice? | rivals |
|---|---|---|---|---|
| **G3** momentary states on short time scales (attention apart from effort, task-level and day-scale value, boredom, contextual slip) | `x.attention_state`, `x.boredom_state`, `x.context_slip`, `x.interruption_event`, `x.resumption_cost`, `x.session_time_budget`, `x.task_value_state`, `x.value_baseline`, `x.value_fast_state` | 10 | plausible: session length, task variety and timed work act through these; one weekly or ten-day state averages them away | effort/attention-separate, effort/slip-asymptote, effort/task-value, gaming/boredom-onset, known-state/contextual-slip, reading-media/interruptions, reading-media/screen-design, value/R2-own-baseline, value/two-timescales, wolf/theory |
| **G8** traits fixed at entry that real learners form from their history (mindset, parent help, task-class exposure) | `x.help_amount_cost`, `x.help_responsive`, `x.mindset_formation`, `x.print_exposure`, `x.task_exposure_input` | 7 | yes: whether to target mindset or homework help reverses if they are consequences of achievement rather than causes | attribution/R1-reverse-causation, attribution/R2-home-common-cause, parental/frequency-harm, parental/selection, reading/composite-grows-by-reading, task-class/exposure, wolf/theory |
| **G14** cross-domain and cross-construct edges (value spill, value to goals, error and self-concept to help, mixed-domain test items) | `x.cross_domain_value_spill`, `x.help_triggers`, `x.reading_as_vehicle`, `x.test_cross_domain_items`, `x.value_goal_edge` | 6 | unlikely: changes correlations between constructs more than the ranking of designs (help triggers are the exception, plausible for hint design) | coupling/measurement-overlap, coupling/motivation, gaming/competence-threat-help, gaming/error-triggered-help, goals/value-common-cause, reading/composite-grows-by-reading |
| **G11** transfer representation (distance by dimension, processing type, relational structure, context-cued chunks, recombined tasks) | `x.chunk_context_cue`, `x.distance_vector`, `x.processing_type`, `x.recombination_tasks`, `x.relational_structure` | 5 | yes: varied practice, case comparison and context variation are design levers that a scalar span cannot separate | chunking/relational-state, load/context-cued-chunks, transfer/multidimensional-distance, transfer/structure-mapping, transfer/tap |
| **G15** study and reading as events with their own processing (depth, medium, time limit, genre; judged comprehension steering study time) | `x.medium_calibration`, `x.reading_medium`, `x.study_allocation`, `x.study_depth`, `x.text_genre`, `x.time_limit` | 5 | yes: screen against paper, timed reading, prompts to read in depth and self-paced restudy are design decisions; study events today teach the same whatever the processing | reading-media/calibration, reading-media/depth-of-processing, reading-media/screen-design, reading-media/time-pressure-genre, wolf/theory |
| **G2** items and options as objects with their own attributes (content propensities, option plausibility) | `x.content_propensity`, `x.option_params` | 5 | yes: which items to assign and how to write distractors are design decisions; learner-only behaviour puts every effect on the learner | attribution/content-driven-quitting, gaming/content-placed, options/nominal-response, options/plausibility-floor, options/re-solve-format |
| **G4** structured growth graph (directed prerequisites, conjunctive gates, negative edges) | `x.and_gate_growth`, `x.negative_coupling`, `x.prereq_gate`, `x.reading_subskills` | 5 | yes: sequencing, prerequisite gating and the spacing of confusable pairs depend on it; symmetric M gives the same answer in either order | coupling/conjunctive, coupling/directed, coupling/signed, reading/composite-grows-by-reading, wolf/theory |
| **G9** memory below and beside the component (labile restudy, item teaching value, instance-based automatization) | `x.fluency_decay`, `x.instance_known`, `x.item_teaching_value`, `x.restudy_labile` | 5 | yes: restudy against retrieval (fix-queue row 30) and which items to practise depend on it | item-memory/labile-restudy, item-memory/teaching-value, known-state/instance-automatization, memory/whole-skill-disuse, wolf/theory |
| **G5** learner-specific process parameters (comparison weights, similarity maps, forgetting and summer-loss traits) | `x.comparison_weights_learner`, `x.forgetting_trait`, `x.similarity_map_learner`, `x.summer_gain_loss_edge`, `x.summer_loss_trait` | 5 | plausible: personalised spacing and feedback; for population-level advice mostly a source of spread | memory/forgetting-trait, self-concept/individual-comparison, self-concept/perceived-similarity, summer/gain-loss-coupling, summer/student-persistent-loss |
| **G7** age apart from schooling (birthdate within grade; edges that read age) | `x.age_comparison_edge`, `x.age_span_edge`, `x.birthdate`, `x.parent_age_edge` | 4 | plausible: advice for 8-year-olds and 11-year-olds can differ; the model cannot tell a year of age from a year of school | age/schooling-capacity, parental/type-by-grade, self-concept/age-dependent-comparison, transfer/instruction-age-driven |
| **G1** within-attempt process (steps, impasses, repairs; relations an item asks to be held at once) | `x.item_relations`, `x.step_process` | 3 | yes: hints, worked examples, scaffolds and productive failure act inside an attempt; one Bernoulli answer per item cannot rank them | estimation/within-task-observations, load/relational-complexity, response/step-process |
| **G16** epistemic skills over handed information (judging whether an answer or a source is true; choosing to offload) | `x.accept_edge`, `x.offload_choice`, `x.source_evaluation` | 2 | yes: whether and when to give learners answer-giving AI depends on whether checking answers is a skill that is practised or lost; a handed answer is now accepted as given | offloading/source-evaluation-disuse, wolf/theory |
| **G10** observers as entities (raters with severity and halo; grades as feedback) | `x.grade_signal`, `x.rater_entity` | 2 | plausible: AI or teacher grading and feedback design; rater error is now one noise term | observation/many-facet-rater, self-concept/reflected-appraisal |
| **G13** system-frame layers (realised activity; significance) | `x.activity_layer`, `x.significance` | 2 | plausible: would change how a design acts, but no corpus observes either, so untestable now | effort/activity-layer, load/significance-moderator |
| **G12** discontinuous reorganisation (stage-like change) | `x.reorganisation` | 1 | plausible: when to move a learner on (mastery gates) differs if change is a jump rather than a slope | development/threshold-reorganisation |
| **G6** shared opportunity inputs on growth (class by term) | `x.class_term_input` | 1 | unlikely: moves how class effects are attributed more than which design wins | coupling/shared-opportunity |

### Every rival: class, missing pieces, missing targets

| rival | class | missing (ABSENT) / partial pieces | registered target that sees it | candidate target (open data) |
|---|---|---|---|---|
| `coupling/no-intrinsic-growth` | A | none | IAFM_theta, IAFM_delta (partial) | none needed |
| `coupling/directed` | C | `x.prereq_gate` | none | antisymmetric part of component-level cross-lagged residual structure (prerequisite to dependent minus reverse), net of exposure order; primary maths (8-11); data: xes3g5m (ATLAS C21; reserved, holdout.yaml); eedi-neurips2020 backward transfer (spent, read); DEVELOPMENT ONLY |
| `coupling/signed` | C | `x.negative_coupling` | K55a_near_d (partial) | change in an untaught confusable neighbour after teaching its pair, against a non-confusable control pair; 8-11; data: none open at component grain with confusability coded (ATLAS C21 gap); xes3g5m backward/sideways transfer at the floor's bias scale |
| `coupling/conjunctive` | C | `x.and_gate_growth` | none | interaction of prerequisite masteries in later gain on the dependent (not in concurrent accuracy); primary maths; data: xes3g5m (ATLAS C21; reserved); responses-only evidence is already read; DEVELOPMENT ONLY |
| `coupling/common-cause` | B | (`sw.growth_coup`) | P2_achievement, K55a_near_d (partial) | within-person cross-lag of maths and reading thetas net of random intercepts (RI-CLPM), grades 3-5; 8-11; data: ECLS-K:2011 half B (sealed, registry ecls-k2011-k5puf; early-grade cross-lags already published, G3-G5 plausibly unseen per work queue 8) |
| `coupling/shared-opportunity` | C | `x.class_term_input` | none | share of the cross-domain gain correlation between classes, and its change across a summer; 8-11; data: ECLS-K:2011 (classes, summer dates; ATLAS C3, C21); eedi-neurips2020 GroupId (spent) |
| `coupling/overlap` | B | (`sw.growth_coup`) | K55a_near_d, K55a_near_ratio_dm (partial) | none needed |
| `coupling/motivation` | C | `x.cross_domain_value_spill` | none | within-learner change in attempt volume and rapid-guess share on B after a success run on A, same session; middle school; data: assist2012 (RT, attempts; ATLAS C7; spent for P3 only) |
| `coupling/measurement-overlap` | C | `x.test_cross_domain_items` | none | effect of practising B on later accuracy of items tagged A+B against items tagged A only; primary; data: xes3g5m multi-tag items (reserved); ednet-kt1 (adult); DEVELOPMENT ONLY |
| `self-concept/individual-comparison` | C | `x.comparison_weights_learner` | none | random-slope variance of the maths-to-verbal self-concept cross-path, learners within classes; 8-11; data: TIMSS & PIRLS 2011 combined G4 (candidate, one wave; ATLAS C13); ECLS-K (1998) SDQ G3/G5 (candidate) |
| `self-concept/perceived-similarity` | C | `x.similarity_map_learner` | none | moderation of the cross-path by rated subject similarity; 8-14; data: none open with similarity ratings (needs a survey or experiment) |
| `self-concept/general-anchor` | B | (`st.sc_residual`) | RE4_coef, RE4_r (partial) | none needed |
| `self-concept/reflected-appraisal` | C | `x.grade_signal` | DC1_near, DC2_far (partial) | none needed |
| `self-concept/general-factor-noise` | B | (`st.sc_residual`) | DC2_far, DC3_far_ratio | none needed |
| `self-concept/suppression-artefact` | A | none | none | self-concept change after randomised feedback in one domain, measured in the other; any; data: none (experimental DCT studies; no open data recorded in ATLAS) |
| `self-concept/age-dependent-comparison` | C | `x.age_comparison_edge` | DV1_r_maths_verbal (partial) | I/E cross-path by grade, grades 2-6; 7-12; data: TIMSS/PIRLS 2011 G4 and TIMSS G8 (different cohorts, ATLAS C13); ECLS-K (1998) SDQ G3/G5 |
| `effort/no-rate-drift` | A | none | none | none needed |
| `effort/short-day-state` | A | none | SS1_session_carry_r | next-day carry of a timing index, learners 6-14; 6-14; data: quop-l2 (registered, G2, per-item RT; ATLAS C7, C27); assist2012 |
| `effort/state-by-difficulty` | B | none | D1_interactivity (partial) | interaction of a state measure (anxiety, fatigue position) with item difficulty in accuracy; 15 (PISA) or 10 (eTIMSS screen times); data: pisa2022 ANXMAT with item difficulty (ATLAS C8, C15; age 15 only); eTIMSS 2019 G4 (C8) |
| `effort/attention-separate` | C | `x.attention_state` | none | within-session correlation of slow-tail share and rapid-guess share; middle school; data: assist2012 ms_first_response (ATLAS C7); junyi2020 RTs (15-min grid, weak) |
| `effort/task-value` | C | `x.task_value_state` | none | within-child between-task share of rated interest, and its prediction of the task's quiz score; grades 3-5; data: none open with task-level ratings (Rutherford's data not registered) |
| `effort/activity-layer` | D | `x.activity_layer` | none | none possible until a model-coded activity has a blind human reference (CLAUDE.md); any; data: none (every corpus observes traces only; DataShop steps and TalkMoves are the nearest) |
| `effort/slip-asymptote` | C | `x.context_slip` | none | within-sitting accuracy by item difficulty against a day-state proxy, three forms fitted; middle school; data: assist2012 (ATLAS C7); xes3g5m (reserved) |
| `load/relational-complexity` | C | `x.item_relations` | D1_interactivity (partial) | error and time by coded relational complexity at fixed element count; 8-11; data: xes3g5m items (reserved; Chinese items, no human reference possible per work queue 3); DEVELOPMENT ONLY |
| `load/extraneous-design` | A | none | P4_expert, P4_novice (partial) | none needed |
| `load/context-cued-chunks` | C | `x.chunk_context_cue` | none | accuracy drop of fluent learners on a reformatted item of a mastered composite, and recovery after a naming hint; any; data: none (needs a designed contrast) |
| `load/significance-moderator` | C | `x.significance` | none | none possible (significance is unobserved in every corpus); any; data: none |
| `memory/power-no-floor` | A | none | P13_summer_loss, P7_level_ratio (partial) | share of a gain kept at 2 and 5+ years, same learners; any (no school-age corpus spans years per component); data: none open at component grain (ATLAS C26 C1 retired on EDM Cup counts) |
| `memory/storage-retrieval` | A | none | none | accuracy on return attempts 2-3 after a failed first return at 7-28 days (ATLAS C26 discriminator A); middle school; data: edmcup2023 (58,413 events at >= 7 d; positivity counted, outcomes unread; re-run separability first) |
| `memory/interference` | A | none | P13_summer_loss (partial) | per-day loss over a summer against matched 90-120 d term gaps, same components (ATLAS C26 discriminator B); 6-11; data: none at component level (ATLAS C3 gap); ECLS-K:2011 at domain level only |
| `memory/forgetting-trait` | C | `x.forgetting_trait` | P2_achievement (partial) | test-retest correlation of fitted per-learner forgetting rates across two content sets; any; data: duolingo-hlr / MaiMemo (adults, ages unreported; ATLAS C2) |
| `memory/floor-share-of-gain` | B | none | P13_summer_loss (partial) | none needed |
| `spacing/v7f-deficient-processing` | A | none | P8_pre_post (partial) | later retention after a spaced failed-with-feedback retrieval against a spaced success at matched level; middle school; data: edmcup2023 (answer display after a request; ATLAS C1, C5; spent for P3); DEVELOPMENT ONLY |
| `spacing/m1f-failure-as-study` | A | none | none | accuracy at a 7+ day return after a failure with the answer shown, against no answer; middle school; data: none open with documented answer display and ordered times (ATLAS C1 gap; assist-longitudinal FAIL, EdNet KT3 adult) |
| `spacing/forgetting-only` | A | none | P8_pre_post | none needed |
| `item-memory/none` | A | none | SS3_item_stability_r, P5_item_repeat | none needed |
| `item-memory/multiscale` | B | (`x.multiscale_trace`) | none | optimal inter-study gap by retention interval, item level; any; data: duolingo-hlr (adult, ~2 weeks of lags); kremer-bbs0sh (topic-level schedule, primary; ATLAS C2) |
| `item-memory/persistent-recall-state` | B | (`sw.resp_persist`) | none | agreement of two answers to the same item with no feedback between, against two items of the component; any; data: none (ATLAS C4 gap) |
| `item-memory/labile-restudy` | C | `x.restudy_labile`, (`sw.two_store`) | P9_testing, LE_d (partial) | none needed |
| `item-memory/teaching-value` | C | `x.item_teaching_value` | none | item-specific residual effect of the practised item on the next answer of the component (LR-recent residual); middle school; data: assist2012 or xes3g5m for confirmation (work queue row 34; xes3g5m reserved); bridge06 and half A spent; DEVELOPMENT ONLY |
| `response/common-rate` | A | none | IAFM_delta, IAFM_delta_positive | none needed |
| `response/per-task-conjunctivity` | B | none | none | per item type, error predicted by min versus mean of component estimates; middle school and up; data: datashop step exports (ATLAS C23); xes3g5m multi-KC items (reserved) |
| `response/compensatory-m2pl` | B | none | none | none needed |
| `response/pfa-success-failure` | B | none | IAFM_delta (partial) | none needed |
| `response/step-process` | D | `x.step_process` | none | next-opportunity gain after failed attempts by number of repairs, matched on prior estimate; middle school; data: datashop step exports (ATLAS C23; per-dataset terms); KDD Cup 2010 (candidate) |
| `observation/2pl-items` | A | none | none | none needed |
| `observation/many-facet-rater` | D | `x.rater_entity`, (`e.rater_error`) | NWi_wicked (partial) | rater variance share and halo on double-rated school work; 10 (TIMSS ASR) or older; data: TIMSS 2019 ASR double-scored CR (ATLAS C24); asap2 |
| `estimation/low-dimensional-state` | A | none | P1_gain_1101b, P1_share_1101b (partial) | none needed |
| `estimation/within-task-observations` | D | `x.step_process` | none | held-out log loss of step-updated against attempt-updated estimates; middle school; data: datashop step exports (ATLAS C23) |
| `estimation/per-learner-dynamics` | A | none | none | none needed |
| `estimation/nonlinear-link` | A | none | none | none needed |
| `estimation/class-prior` | A | none | none | cold-start log-loss gain from a class prior, first 20 answers; middle school; data: assist2012 (class field; not on this machine); eedi-neurips2020 (spent, Eedi only so far) |
| `value/R0-status-quo` | A | none | V8E_r_value_pre | none needed |
| `value/R1-slow-consolidation` | A | none | V8E_ach_to_value, V8E_r_value_pre | none needed |
| `value/R2-own-baseline` | C | `x.value_baseline` | V8E_ach_to_value | none needed |
| `value/R3-realism-rises` | A | none | V8E2_r_sc_pre, V8E_r_value_pre (partial) | none needed |
| `value/R4-reliability` | A | none | none | none needed |
| `value/two-timescales` | C | `x.value_fast_state` | V8E6_VS6_within_ar (partial) | session-to-session and week-to-week carry of momentary value or interest, ages 8-14; 8-14; data: Finnish school ESM (sweep candidate, ATLAS C7 / 6.1); none registered |
| `lesson/curriculum-ceiling` | A | none | P8_pre_gain | none needed |
| `lesson/rate-only` | B | none | P8_pre_gain | none needed |
| `chunking/relational-state` | D | `x.recombination_tasks` | none | accuracy on new combinations of practised components against practised combinations; any; data: xes3g5m multi-KC items (reserved); datashop |
| `chunking/none` | A | none | T1_dip_share, P10_spurt | none needed |
| `transfer/tap` | C | `x.processing_type` | TF_ratio, TG_ratio (partial) | none needed |
| `transfer/no-span` | A | none | TF_ratio, TG_ratio, TG_routine | none needed |
| `transfer/structure-mapping` | D | `x.relational_structure` | TF_ratio (partial) | none needed |
| `transfer/multidimensional-distance` | C | `x.distance_vector` | none | transfer by coded distance dimension in a meta-analytic table; any; data: none (needs coding of studies; wwc effect sizes are aggregate, ATLAS 1a) |
| `transfer/instruction-age-driven` | C | `x.age_span_edge` | none | transfer success by grade at matched instruction; 8-14; data: none recorded |
| `discrimination/spacing-only` | A | none | IL1_d1 (partial) | interleaving benefit by rated similarity of the interleaved pairs; 12; data: osf-pfeg4 (Rohrer G7, item level; ATLAS C18; codebook partial) |
| `discrimination/none` | A | none | IL1_d1 | none needed |
| `misconceptions/coherent-theory` | B | none | KPg_gap (partial) | association between different fragments' intuitive answers conditional on attainment; 8-14; data: none open with answer content over time at school age (ATLAS C9; eedi spent whole) |
| `misconceptions/coherent-rule` | B | none | KPg_gap (partial) | within-component cross-item consistency of the buggy rule (code stability); 9-14; data: datashop school-age tutor with typed input and buggy-rule feedback (ATLAS C9 route b, unread) |
| `misconceptions/none` | B | none | KPa_diff, KPa_intuitive | none needed |
| `known-state/logistic-only` | A | none | SL1_err (partial) | none needed |
| `known-state/bkt-slip-per-skill` | B | none | SL1_err (partial) | none needed |
| `known-state/contextual-slip` | C | `x.context_slip` | none | within-skill variance of contextual slip estimates and its held-out gain; middle school; data: assist2012 (ATLAS C7); datashop |
| `known-state/instance-automatization` | C | `x.instance_known` | LF_rt (partial) | none needed |
| `familiarity/single-process` | B | none | LA_diff, LB_ratio | none needed |
| `familiarity/none` | A | none | LA_diff, LB_ratio | none needed |
| `familiarity/continuous-sdt` | B | none | LB_ratio_k (partial) | confidence-rated recognition ROC slope; any; data: eedi-neurips2020 confidence subset (spent; ATLAS C10); DEVELOPMENT ONLY |
| `options/misconception-only` | A | none | C4S_gap, C4S_bottom, C4S_top | none needed |
| `options/re-solve-format` | C | `x.option_params` | C4S_gap (partial) | none needed |
| `options/nominal-response` | C | `x.option_params` | none | per-distractor choice slope on ability, ages 8-11; 8-11; data: eedi-neurips2020 option chosen (spent whole for misconceptions; ATLAS C9); TIMSS 2019 ASA codes (C24); DEVELOPMENT ONLY |
| `options/plausibility-floor` | C | `x.option_params` | none | share of non-functioning distractors per 4-option item; 8-11; data: TIMSS 2019 ASA (ATLAS C24, open); eedi-neurips2020 (spent) |
| `goals/value-common-cause` | C | `x.value_goal_edge` | G1_map, G3_value (partial) | partial r of goals with gaming or effort given value; 12-15; data: none joining goals, value and behaviour (ATLAS C15 G3 gap; pisa2022 has goals and value, no behaviour log) |
| `goals/none` | B | none | G1_map, G3_pap, G4_map, G4_wa | none needed |
| `goals/no-harvest-link` | A | none | G4_map, G4_wa | none needed |
| `gaming/hard-item` | A | none | none | problem-level r(gamed share, problem accuracy), flags deranged within problem; 12-14; data: assist2012 rule proxies (ATLAS C28); assist-longitudinal detector outputs (model, not logged) |
| `gaming/content-placed` | C | `x.content_propensity` | none | content against learner variance share of gaming flags, world-matched decomposition; 12-14; data: assist2012 rule proxies, already read in the guessing-gaming study G3; assist-longitudinal detector outputs; DEVELOPMENT ONLY |
| `gaming/boredom-onset` | C | `x.boredom_state` | none | within-learner gaming onset on (yesterday's accuracy, last-3 errors, easy-success run) with learner fixed effects; 12-14; data: assist2012 (bottom-out speed flags; ATLAS C28) |
| `gaming/competence-threat-help` | C | `x.help_triggers` | none | partial r(self-efficacy, help requests / prior attainment); 11-13; data: none (ASSISTments has no attitudes; ATLAS 1f gap) |
| `gaming/error-triggered-help` | C | `x.help_triggers` | H1_bottom, H1_top (partial) | within-learner OR of help after an error against a success, matched on predicted success; 12-14; data: assist2012 skill builders (ATLAS C6) |
| `attribution/content-driven-quitting` | C | `x.content_propensity` | PS2_quit, PS2_share (partial) | share of quit variance carried by problem template; 12-14; data: assist2012 (ATLAS C19) |
| `attribution/mindset-mediator` | A | none | AT4_r, AT3_quit (partial) | none needed |
| `attribution/error-run-quitting` | A | none | PS2_quit (partial) | none needed |
| `attribution/R1-reverse-causation` | C | `x.mindset_formation` | AT4_r, AT5_d (partial) | prior achievement predicting later mindset change, two waves; 10-15; data: National Study of Learning Mindsets (candidate, randomised; ATLAS C15); none registered |
| `attribution/R2-home-common-cause` | C | `x.mindset_formation` | AT4_r (partial) | none needed |
| `belonging/standing-only` | A | none | B1_test (partial) | none needed |
| `belonging/none` | A | none | B1_test, G4_skip | none needed |
| `peers/teacher-only` | A | none | M4_density, M4_reciprocity | none needed |
| `peers/nominations-not-help` | A | none | M4_reciprocity, M4_density | none needed |
| `peers/selection-only` | B | none | none | change in friends' misconception agreement after a tie forms, against non-friends of equal level; 12-14; data: none (help nominations at school age are an ATLAS C16 gap) |
| `peers/elaboration-quality` | B | none | none | post-help gain by coded elaboration level; any; data: talkmoves, qatd2k (ATLAS C22; outcomes thin) |
| `discussion/confidence-only` | A | none | M1_switch_rw, M1_asymmetry (partial) | none needed |
| `discussion/truth-wins` | B | none | M1_neither_gain (partial) | none needed |
| `discussion/regression-possible` | B | none | none | delayed change of the more able partner after forced agreement with no feedback; 5-9; data: none (Tudge's data not open; ATLAS C17 gap at school age) |
| `parental/selection` | C | `x.help_responsive` | PH_intrusive, PH_supportive (partial) | standardised path achievement(t1) -> help frequency(t2), two waves a year apart; 9-14; data: ECLS-K:2011 parent homework-help items (unverified; ATLAS 1f); half B sealed |
| `parental/frequency-harm` | C | `x.help_amount_cost` | PH_intrusive (partial) | none needed |
| `parental/none` | A | none | PH_supportive (partial) | none needed |
| `parental/type-by-grade` | C | `x.parent_age_edge` | PH_intrusive, PH_supportive (partial) | none needed |
| `task-class/exposure` | C | `x.task_exposure_input` | P5_rich_pt (partial) | none needed |
| `task-class/none` | B | none | P5_rich_pt | none needed |
| `task-class/generalizability-only` | B | none | P5_rich_pt | none needed |
| `summer/use` | A | none | P13_summer_loss (partial) | none needed |
| `summer/measurement-artefact` | A | none | P13_summer_loss (partial) | summer change on one form given at the last and first school days; 6-11; data: ECLS-K:2011 assessment dates (ATLAS C3; domain level) |
| `summer/gain-loss-coupling` | C | `x.summer_gain_loss_edge` | none | r(school-year gain, summer change), grades K-2; 5-8; data: ECLS-K:2011 school-year and summer rate correlations (already published, so known in advance; ATLAS C3); DEVELOPMENT ONLY |
| `summer/student-persistent-loss` | C | `x.summer_loss_trait` | none | r(summer 1 change, summer 2 change) within student; 5-9; data: ECLS-K:2011 (two summers; ATLAS C3, C12) |
| `age/grade-not-puberty` | B | none | none | motivation change across grade 6-7 in K-8 against middle-school tracks; 11-14; data: none registered (NEPS or ECLS-K (1998) candidates; ATLAS C13) |
| `age/no-age-input` | B | none | V8E_stab_value (partial) | none needed |
| `age/schooling-capacity` | C | `x.birthdate` | none | within-grade age slope against the between-grade step in achievement or working memory; 5-11; data: ECLS-K:2011 (age at assessment; work queue 8 lists within-grade age slopes of gains as plausibly unseen; half B sealed) |
| `age/decline-from-entry` | B | none | V8E_stab_value (partial) | within-learner slope of maths value grades 1-5; 6-11; data: ECLS-K:2011 SDQ (G3 only; ATLAS C13); TIMSS G4/G8 cohorts |
| `age/decelerating-capacity` | B | none | none | none needed |
| `support/handed-answer-by-source` | B | none | Z1_answer_test (partial) | none needed |
| `development/threshold-reorganisation` | D | `x.reorganisation` | P10_spurt, P10_var_ratio (partial) | bimodality and jump detectors on dense per-component accuracy; 4-11; data: none open with dense enough sampling (ATLAS C30) |
| `reading-media/depth-of-processing` | C | `x.study_depth`, `x.reading_medium` | none | screen-minus-paper comprehension at equal reading time (the reading-media known answer, proposed; fix-queue row 166); mostly older readers in both meta-analyses; Delgado finds educational level not a significant moderator; age composition not read for 8-11; data: none at learner grain; the known answer is the meta-analytic contrast (not a corpus) |
| `reading-media/interruptions` | C | `x.attention_state`, `x.interruption_event`, `x.resumption_cost`, `x.session_time_budget` | SS2_momentary_lag1_r, PS2_quit (partial) | accuracy and stop hazard on the attempt after a long within-session gap against before, net of position in session; 8-11; data: assist2012 / XES3G5M timestamps (gaps as a proxy; no notification record); development use of spent data only |
| `reading-media/time-pressure-genre` | C | `x.time_limit`, `x.text_genre`, `x.reading_medium`, `x.study_depth` | none | medium x time-limit and medium x genre interactions in comprehension (known-answer interactions, proposed); as the meta-analyses (mostly older readers); widen for 8-11; data: none at learner grain; meta-analytic moderators only |
| `reading-media/calibration` | C | `x.medium_calibration`, `x.study_allocation`, `x.reading_medium` | none | judged-minus-actual comprehension by medium (Clinton g .20) and self-paced study time by medium; older readers in the source studies; widen for 8-11, where calibration is weaker at any medium; data: none at learner grain; any open corpus with confidence ratings (none registered) could read the judged-minus-actual half |
| `offloading/source-evaluation-disuse` | C | `x.source_evaluation`, `x.accept_edge`, `x.offload_choice` | Z1_answer_test (partial) | detection of planted wrong answers (or false sources) after an AI-access period, against matched controls, net of the domain test; 8-11 (none known at these ages); data: none known |
| `memory/whole-skill-disuse` | C | `x.fluency_decay`, `x.instance_known` | P13_summer_loss, LF_rt (partial) | change in median correct RT on a component after a gap of 30+ days against matched short gaps; 8-11; data: assist2012 / XES3G5M (RT and timestamps; development only for spent data) |
| `reading/composite-grows-by-reading` | C | `x.reading_subskills`, `x.prereq_gate`, `x.reading_as_vehicle`, `x.print_exposure` | DV1_r_maths_verbal (partial) | cross-lag from reading level to later maths and science gain, net of their own prior level; reading SD growth by grade; 5-11; data: ECLS-K:2011 (reading and maths by wave; half B sealed, row 160 hold) |
| `reading-media/screen-design` | C | `x.reading_medium`, `x.study_depth`, `x.time_limit`, `x.text_genre`, `x.medium_calibration`, `x.study_allocation`, `x.interruption_event`, `x.resumption_cost` | none | the reading-media known answer and its four signatures (proposed; row 173); as the meta-analyses; widen for 8-11; data: none at learner grain |
| `wolf/theory` | C | `x.reading_medium`, `x.study_depth`, `x.medium_calibration`, `x.interruption_event`, `x.source_evaluation`, `x.offload_choice`, `x.fluency_decay`, `x.reading_subskills`, `x.print_exposure` | Z1_answer_test, DV1_r_maths_verbal (partial) | the reading-media known answer (row 173) together with the candidate targets of the offloading, whole-skill disuse and composite-reading rivals, scored jointly; 8-11 for the parts with corpora; the reading-media part from older samples, widened; data: none for the theory as a whole; per part as listed under each component rival |

<!-- END GENERATED -->
