# Sink audit: items dropped with no next action (16 Nov 2026)

Asked by David, after PLAYBOOK §12.0: where in `model/` was an item (a rival, a
mechanism, a known answer, a target, a constant, a design or a construct) dropped, parked, called equifinal,
unscreenable, not buildable, not expressible or out of scope, or failed one binary gate, with no next action queued?
For each case, either the evidence that settles it is named, or it is a **sink** and gets one fix-queue row
(a working note not in this repository section 0, rows 87-131). Dated records (reviews, old run outputs, amend3.json) were not
edited. The rows are the fix.

Read-only audit. No simulation was run. One code change, the rival screen's guard (`diag/missing_switches.py`
`table`/`report`, below), was made. The case list is one reader's (one AI session): it is a lead for where to look, and
a second reader would narrow it.

**Swept:** PLAYBOOK.md, [OVERVIEW.md](../../OVERVIEW.md), PROCESS.md, [PREREGISTRATION.md](../../PREREGISTRATION.md), [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md), `rival_audit.yaml`,
WORLD-ENSEMBLE-DESIGN.md, COMMUNITY-STUDIES.md, a working note not in this repository (sections 0 and 6), a file not in this repository,
`diag/out/rival-screen/` (`screen.json`, `amend3.json`, `table.md`, `signature-data-2026-11-16.md`),
`emulator/README.md` and `emulator_v4.py`'s docstring, `judgement_screen.py`, `judgement_review.py`,
`out/audit/judgement-parameters-2026-11-12.md` (with its JSON), `a working note not in this repository`,
[`evaluator/HOLES.md`](../../evaluator/HOLES.md), [`evaluator/TEST-CASES-CANDIDATES.md`](../../evaluator/TEST-CASES-CANDIDATES.md), `targets.yaml` (no sink found there: its "dropped" lines
are rows dropped from a source's sample), and `reviews/` (2026-11-04 onward; the drift and unapplied-findings audits
held the two cases found there). Search terms: PARK, equifinal, unscreenable, not settable, not buildable, not
expressible, out of scope, untestable, not a world setting, dropped, not run, not varied, then each hit read in context.

## Count

**45 sinks, 45 rows.** By kind:

| kind | sinks | rows |
|---|---:|---|
| rival (screened, left PARK or as a candidate with no action) | 13 | 87-99 |
| mechanism (rival forms, class-B rivals, structural gaps, form limitations with no rival) | 11 | 105, 116, 117-124, 126 |
| known answer | 4 | 100, 101, 102, 106 |
| target | 4 | 103, 111, 125, 127 |
| constant | 5 | 109, 110, 112, 113, 114 |
| design (advice) | 3 | 107, 108, 115 |
| construct or finding | 2 | 128, 129 |
| side effects not read | 1 | 104 |
| loop and rule text | 2 | 130, 131 |

**Settled or already queued: 25 cases** (second table), each with what settles it or the row that carries it.

## Sinks

| # | where | item | how it was dropped | settled or sink | row |
|---|---|---|---|---|---|
| 1 | diag/out/rival-screen/table.md #19; amend3.json | `coupling/no-intrinsic-growth` | PARK (sideways) | sink: OPEN: NEEDS A DESIGN (E3 x1.07) | 87 |
| 2 | table.md #17 | `attribution/error-run-quitting` | PARK (sideways) | sink: OPEN: NEEDS A DESIGN (E3 x0.81) | 88 |
| 3 | table.md #20 | `summer/use` | PARK (sideways) | sink: OPEN: NEEDS A DESIGN (E1 x0.70) | 89 |
| 4 | table.md #24 | `lesson/curriculum-ceiling` | PARK (sideways) | sink: OPEN: NEEDS A JOINT FIT | 90 |
| 5 | table.md #23 | `transfer/no-span` | PARK (sideways) | sink: OPEN: NEEDS A JOINT FIT (TG_ratio already separates) | 91 |
| 6 | table.md #27 | `discrimination/spacing-only` | PARK (sideways); B5 moved -.17 g with no flag | sink: OPEN: NEEDS A JOINT FIT, B5 as a target | 92 |
| 7 | table.md #12 | `discrimination/none` | PARK (sideways); B5 moved -.14 g with no flag | sink: OPEN: NEEDS A JOINT FIT | 93 |
| 8 | table.md #14 | `options/misconception-only` | PARK (equifinal) | sink: OPEN: NEEDS A TARGET (C4S banded; base fails it) | 94 |
| 9 | table.md #18 | `goals/no-harvest-link` | PARK (equifinal) | sink: OPEN: NEEDS A TARGET (G4_wa banded, separates now) | 95 |
| 10 | table.md #32 | `discussion/confidence-only` | PARK (equifinal) | sink: OPEN: NEEDS A TARGET (M1 banded; base fails it) | 96 |
| 11 | table.md #34; work queue row 63 | `value/R4-reliability` | PARK (equifinal); row 63 names only the reading decision | sink: OPEN: NEEDS A TARGET (TIMSS 2023 longitudinal on disk) | 97 (with 63) |
| 12 | table.md #40; work queue row 66 | `estimation/class-prior` | PARK, "not clear", no action | sink: OPEN: NEEDS A TARGET (edmcup2023 class_id) | 98 |
| 13 | table.md #2; work queue row 61 | `known-state/logistic-only` | CANDIDATE FIX, no next step in row 61 | sink | 99 |
| 14 | work queue row 57; diag/README rows 55-57 | B9 (interleaving for words) | reclassed NOT EXPRESSIBLE, hole logged, "any mechanism would be a world change with no sourced form" | sink: build categories and within-day time in the fact paradigm | 100 |
| 15 | work queue row 54 | B5 size (g +.13 vs d 1.21) | "not tuned (would need a pre-registered fit)" | sink: dial sweep SIM_MAX, DISC_G | 101 |
| 16 | work queue row 58 status; diag/README "What is still open" | B1 and B2 sizes after Vbc | "Open: B1 and B2 size", no action | sink: joint fit of F1's mapping constants | 102 |
| 17 | diag/README rows 55-57 | P4_expert out of band at HEAD on that readout | "check it against patterns.main's own run", no row | sink | 103 |
| 18 | diag/README G9 | report-only callers LE_d, tf_tg, il_interleaving, rf1_refutation, sp1_spacing | "They were not run here" (stage 2) | sink | 104 |
| 19 | diag/README G9; work queue rows 46, 58; emulator/README run 4 bug 25 | G9 forms F2 and F3; the three-level kernel | F1 chosen, F2/F3 left with no state; kernel "Not built" | sink | 105 |
| 20 | [evaluator/TEST-CASES-CANDIDATES.md](../../evaluator/TEST-CASES-CANDIDATES.md) #5, #8, #13, #22, #23, #26, #29 | seven known-answer designs | "Expressible: no", no lever build queued | sink | 106 |
| 21 | [evaluator/HOLES.md](../../evaluator/HOLES.md) holes 26-27 | designs outside ages 8-11 or school maths | remedy class "out of scope" | sink | 107 |
| 22 | emulator/README run 4 step 6 | E2, E6, E7, E9 | UNSETTLED near zero, no action | sink: measure advice spread | 108 |
| 23 | emulator_v4.py docstring; emulator/README run 4 | 12 inputs incl. G_STAB and S0 | dropped from the box for budget; "cost of the cut, stated" | sink | 109 |
| 24 | emulator/README run 3 inputs | KC_HALF, V8F_H, GAME_BASE | not varied: "no fit grid" | sink | 110 |
| 25 | emulator_v2.py EXCLUDED; work queue row 32 | DC2_far, DC2_gap, DC3_far_ratio, DC3_near_ratio | excluded: "configuration not established" | sink | 111 |
| 26 | judgement_screen.py lines 9-11; judgement-parameters-2026-11-12.md line 39, section 6 | 112 switch-gated or stack-only constants | "unscreenable by construction at defaults"; "influence belongs to the switch's own study" (no such study queued) | sink | 112 |
| 27 | judgement_screen.py line 13; judgement_review.py LITERAL_RATIONALE; judgement-parameters line 40 | 6 in-function literals, 4 function defaults, FAMILY | "not settable by OVERRIDE without editing world.py"; FAMILY "no numeric range" (rows 14, 70 cover two) | sink | 113 |
| 28 | judgement-parameters section 6; JSON rationale_class | 104 constants "insensitive across range" | one seed, one or two levels, I < 1 as a gate; "a judgement value is adequate at this resolution" | sink (single binary gate) | 114 |
| 29 | judgement_screen.py line 14; judgement-parameters section 6 | 44 evaluator, policy and spec defaults | "convenience default: the designs run it as given" | sink | 115 |
| 30 | rival_audit.yaml; [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md) | 30 class-B rivals | no build queued (only A screened; C has gap rows) | sink | 116 |
| 31 | [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md) gap table | G1 within-attempt process (3 rivals) | gap ranked, no row | sink | 117 |
| 32 | same | G5 learner-specific process parameters (5) | no row | sink | 118 |
| 33 | same | G6 class-by-term opportunity (1) | no row | sink | 119 |
| 34 | same; [reviews/2026-11-10-system-model-drift-audit.md](../../reviews/2026-11-10-system-model-drift-audit.md) item 4 | G10 observers as entities (2); many-facet rival "untested" | no row; deferred with a blocker | sink | 120 |
| 35 | same | G11 transfer representation (5) | no row | sink | 121 |
| 36 | same; work queue section 6 | G12 stage-like change (1) | "worth implementing", no row | sink | 122 |
| 37 | same | G13 system-frame layers (2) | "no corpus observes either, so untestable now" | sink | 123 |
| 38 | same | G14 cross-domain edges (5) | no row | sink | 124 |
| 39 | [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md) summary; rival_audit.yaml | 20 candidate targets with no corpus | row 51 covers the 44 with one; the 20 have none | sink | 125 |
| 40 | rival_audit.yaml `excluded` | GOAL_SCALE (row 23), V8E2_A (row 24) | "a form limitation with no rival written; listed so a rival can be proposed", none proposed | sink | 126 |
| 41 | [OVERVIEW.md](../../OVERVIEW.md) section 9; drift audit item 5 | the attribution gate | intervention claims out of scope until the gate passes; the gate has no targets, so cannot pass | sink | 127 |
| 42 | [reviews/2026-11-10-unapplied-findings-audit.md](../../reviews/2026-11-10-unapplied-findings-audit.md) row 21 | subgroup and relative-age invariance (gender DIF) | "out of scope (no groups in the simulator)" | sink | 128 |
| 43 | a working note not in this repository section 4 | week-scale effort | "untestable on three structures" | sink | 129 |
| 44 | [OVERVIEW.md](../../OVERVIEW.md) section 9; drift audit item 1 | closing the loop (E3 drives the policy) | sequenced after the benchmark; the benchmark's final code check is dated 11 Nov; no build queued | sink | 130 |
| 45 | PLAYBOOK section 7; PROCESS 27; COMMUNITY-STUDIES.md | "flag" as an end state | rule text lets an unseparated rival be flagged and left with no row | sink (rule structure, David's) | 131 |

## Settled or already queued

| # | where | item | how it was dropped | settled or sink | row or evidence |
|---|---|---|---|---|---|
| a | rival_screen.py; diag/README Amendment 3 | 8 rivals "not a world setting" | left as not a setting by the first screen | settled as a discovery: each built and given a state | rows 62-69 |
| b | table.md | 5 TESTED: DISFAVOURED | (verdicts) | settled with evidence: what moved, SE, band (table.md, states.json) | R1 strong; hard-item moderate; teacher-only, familiarity, low-dimensional weak |
| c | table.md | 11 NOT YET EXPRESSIBLE | switch cannot produce its effect | OPEN, switch fix queued | rows 62, 65, 71-79 |
| d | table.md | 5 SIGNATURE UNRESOLVED | no readout | OPEN, readout queued | row 80 |
| e | table.md #31 | `effort/no-rate-drift` | inert switch, read as equifinal | IS THE BASE for the switch; the rival (RIVAL 'C') queued | row 81 |
| f | table.md #26 | `item-memory/none` | PARK (sideways) | OPEN: NEEDS A DESIGN; the separating design and T-REP ranked | rows 28, 38 |
| g | table.md #35 | `peers/nominations-not-help` | PARK (toward) | OPEN: NEEDS A JOINT FIT; reading change proposed | row 64 |
| h | table.md | `memory/power-no-floor`, E3 per-learner slope, E3 non-linear link | CANDIDATE FIX | next step named | rows 61, 67, 68 |
| i | emulator/README run 4; WORLD-ENSEMBLE-DESIGN.md | three clean switches "equifinal on these 33 targets" | equifinal | carried in the ensemble ("equifinal rivals stay in"); separating designs and targets ranked | rows 28, 38 |
| j | diag/README Row 30 | RE_C, FAIL_LEARN, FAIL_FRAC, G_STAB, SP_FAIL, floor form, item memory | NOT A CAUSE | settled by the pre-registered diagnosis (each ablated, sign pattern unchanged) | row 30 |
| k | diag/README rows 55-57 | R55_WE, R56_POT | "dropped" by the recommendation rule | carried as candidates with wide priors; open questions named | rows 55, 56, 83 |
| l | [PREREGISTRATION.md](../../PREREGISTRATION.md) (memory stub review) | negative gain, interference | "a model-wide limitation ... out of scope here" | superseded: `memory/interference` built and screened | row 77 |
| m | [PREREGISTRATION.md](../../PREREGISTRATION.md) (v7q) | R1 "reported as untestable" if testing does not beat rereading | conditional verdict | superseded by B1 and the restudy diagnosis | rows 30, 52, 58 |
| n | [PREREGISTRATION.md](../../PREREGISTRATION.md) (study pc) | HARV_* "S1 unscreenable" | held at base | screened 12 Nov in the judgement screen (HARV_BASE I .90, HARV_WA .86, HARV_PAP .85, HARV_MAP .56), at one level only | row 114 |
| o | reviews/2026-11-07-flight2-registration-DRAFT.md | misconceptions, discussion, parental help, belonging out of flight 2's scope | flight scope | a flight's scope is David's; each mechanism's rivals are in the rival screen | rows 61, 71, 74, 80, 96 |
| p | rival_audit.yaml `excluded` | G_STAB, FAIL_FRAC | "a parameter value, not a rival form" | queued as parameter disagreements | rows 19, 20 |
| q | rival_audit.yaml `excluded` | anxiety has no state | "a missing mechanism rather than a rival" | queued as a defect and an evaluator hole | row 13; HOLES 11, 28 |
| r | judgement-parameters JSON | HALF_MAX | exactly inert | settled with evidence: bit-identical outputs at 1000 days and above (memory audit s3) | none needed |
| s | judgement-parameters section 5 | V8F_PHI_S needs two time scales | model limitation | queued under G3 | rows 22, 47 |
| t | judgement-parameters section 6 | 45 "needs a source" | influential, unsourced | queued | row 26 |
| u | [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md) | G2, G3, G4, G7, G8, G9 | structural gaps | queued as builds | rows 44-49 |
| v | [RIVAL-AUDIT.md](../../RIVAL-AUDIT.md) | 44 candidate targets with a corpus | | queued | row 51 |
| w | drift audit items 2, 3 | significance as trait; grey-box verdicts in the generator | decisions | decided by David with the rivals carried | OVERVIEW section 9 |
| x | [evaluator/HOLES.md](../../evaluator/HOLES.md) holes 8-10 | lesson path, case-lesson half-life, test_score item table | worked around in the evaluator | queued for world.py | rows 8-11 |
| y | judgement row 25 (FLOOR_FRAC construct) and rows 18-21, 27 | judgement constants outside a published range | | queued with the literature numbers | rows 18-27 (judgement block) |

## The guard (job 2)

`diag/missing_switches.py table` regenerates `diag/out/rival-screen/table.md` and writes `states.json` from the
committed `screen.json` and `amend3.json` (no simulation; `report` does the same after a run). PARK is replaced by OPEN
with a sub-state, read from the screen's flags (PLAYBOOK §12.2 step 2a): NEEDS A DESIGN (a SIZE flag), NEEDS A JOINT
FIT (targets MOVED inside their bands or sideways), NEEDS A TARGET (nothing moved). A `next_action` column cites each
rival's fix-queue row. The command exits 1, naming every offender, when a rival has neither a settled state with its
evidence nor a next action with a row, or when a state still reads PARK or a bare "equifinal". Checked by removing one
rival's entry: it fails and names it.

The 42 rivals now read: TESTED: DISFAVOURED 5, IS THE BASE 3 (one with its rival queued, row 81), CANDIDATE FIX 4,
NOT YET EXPRESSIBLE 11, SIGNATURE UNRESOLVED 5, OPEN: NEEDS A DESIGN 4 (`coupling/no-intrinsic-growth`,
`attribution/error-run-quitting`, `summer/use`, `item-memory/none`), OPEN: NEEDS A JOINT FIT 5
(`lesson/curriculum-ceiling`, `transfer/no-span`, `discrimination/spacing-only`, `discrimination/none`,
`peers/nominations-not-help`), OPEN: NEEDS A TARGET 5 (`options/misconception-only`, `goals/no-harvest-link`,
`discussion/confidence-only`, `value/R4-reliability`, `estimation/class-prior`).

**E9's "SIZE (x-10.40)" for `discrimination/spacing-only` is a sign flip on a near-zero base, not a size change.** E9
is leaderboard minus no leaderboard on the immediate check (design c). The base mean is +.0002 (SE .0014, 95% CI
[-.004, +.005]); the rival's is -.0024 (SE .0019); the paired change is -.0027 (SE .0007, clear at 3 SE because the
pairing removes most noise). P(+) goes .56 -> .15, below the ADVICE rule's .5 change. The ratio -.0024 / +.0002 is
-10.4 because the denominator is zero within its error. `rival_screen.py`'s docstring defines SIZE as "same sign, |D| at
3 SE", but its code (`eva_compare`) does not test the sign, so this flag breaks the registered definition; the code was
not changed (the task forbids it). The guard counts a negative ratio on a base within 3 SE of zero as a sign change on
a null base, reports it beside the state, and does not let it make the rival NEEDS A DESIGN. The rival's state comes
from its five target moves (NEEDS A JOINT FIT). What matters more about this rival is B5: it takes interleaving with
spacing held equal from g +.14 to -.03 (change -.17, SE .019) against a verified d 1.21 with no KA-AWAY flag, because
B5's band is wide (row 92).

## Notes

- Row numbers 18-27 are used twice in section 0 (the judgement block and the model-question block). Rows here cite
  "the judgement block" where it matters.
- The data-expert's signature note (`diag/out/rival-screen/signature-data-2026-11-16.md`) arrived during the audit;
  rows 87-98 use it. Four signatures are banded with the base outside its band (M1, IAFM_theta, C4S, M4): base
  failures, named inside rows 87, 94 and 96 and row 64, so the rival is not read on them until the base is fixed.
