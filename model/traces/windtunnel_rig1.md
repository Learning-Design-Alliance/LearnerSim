# Rig 1 for first flight: the 15 in-cone mechanisms without a wind-tunnel run

Written 4 Nov 2026 (claude/unspecified, wind-tunnel agent) before the counted runs. Driver: `windtunnel_block.py`.
Per-block rules: traces/windtunnel_B08.md, traces/windtunnel_B07.md, traces/windtunnel_B48.md; this file holds the
blocks that cannot be tested and the order of the runs.

## Which block can test which mechanism

Hop criterion (b) of flight 1 (flight.yaml) asks for each in-cone mechanism an isolated or subsystem rung of C2 or
above. A block run validates a mechanism only for the phases the block holds, so **a mechanism's rung moves only when
the block holds every unit it has** (the same rule the phase ledger uses for `targets_judgeable_alone`). The 15:

| Mechanism | Subsystem | Units (blocks) | Block with a target of its own that holds all its units |
|---|---|---|---|
| discrimination | structure | B48 | **B48** (IL1_d1, held-out) |
| chunking | structure | B07 | **B07** (P10_spurt, P10_var_ratio, held-out) |
| transfer-span | structure | B07, B54 | none (B54 has no target) |
| cognitive-load | answering | B01, B43, B55, B66 | none |
| response-and-within-task-learning | answering | B01, B02, B03, B05, B11, B18, B27, B40 | none |
| effort-state | effort | B01, B06, B44, B62, B67 | none |
| peer-help-networks | effort | B01, B10, B26, B31, B47 | none |
| misconceptions | misconceptions | B01, B09, B25, B39, B59, B68 | none |
| coupling | structure | B02, B03, B15, B21, B32, B36, B61 | none |
| attribution-persistence | effort | B03, B13, B30, B42, B60 | none |
| familiarity-recognition | observation | B16, B22, B37, B49, B56 | none |
| item-memory | answering | B03, B52 | none |
| lesson-attachment | memory | B06, B17, B33 | none |
| task-class-rich-tasks | structure | B05, B20, B69 | none |
| option-elimination | observation | no unit (the parser gap, item subsystem-parser-gap) | none |

## Order of the runs

Ranked by the flight-critical subsystems whose in-cone mechanisms a block holds (flight_readiness.py's blocker
ranking, collapsed to blocks): B01 (answering, effort, misconceptions: 3), B02 (answering, structure: 2), B07
(structure: 1), B48 (structure: 1); B08 first because a working note not in this repository named it (memory flies flagged, 0 critical).

- **B08**: no target of its own (traces/windtunnel_B08.md). Run for the driver's byte identity only.
- **B01** (P3 response: cognitive-load, effort-state, known-state, misconceptions, observation-measurement,
  peer-help-networks, response): its only target, SL1_err, is **diagnostic** (reported, never decides) and
  its band "rests on a BKT parameter bound and the model's own SLIP, no measurement" (STATUS.md, blind target review
  1 Nov). No sourced target: **NO ISOLATED TEST POSSIBLE.** Not run.
- **B02** (P6 weekly): its target V8E_ach_to_value (tuned) is moved by value-achievement and self-concept, and B02 holds
  only one of seven phases of coupling and one of eight of response-and-within-task-learning, so a B02 run cannot
  validate either: **no isolated test possible for the in-cone mechanisms**. Not run in this pass.
- **B07**, **B48**: run together with B08 in one instrumented full run per seed (seeds 0-2, N = 1,500).

So, before any run: 2 of the 15 can be tested (discrimination on B48, chunking on B07), and 13 cannot.

## The route for a mechanism with no isolated test

"No isolated test possible" is a property of the model's targets, not a failure of the mechanism, and criterion (b)
as written can never be met for these 13. The rule needs the route it already has for memory: **carry them as a
flagged uncertainty with a spread report**. Proposed (for David; flight.yaml is the main session's file, so it is not
edited here):

- a flagged uncertainty `untested-in-isolation` (one per subsystem, or one listing the 13), `rests_on` this file;
- its spread report = each mechanism's null (its ablation in out/discrimination.json, or the block's null world) run
  against the flight's proxy targets, with DEPENDS where the null moves a proxy beyond its seed noise; a proxy that
  DEPENDS on an untested mechanism is then flagged in criterion (d), as memory's are;
- a flight accepts it through `fly_flagged`, like `memory-rivals`, so the hop is flown with the dependence stated
  instead of blocked by a test that cannot exist;
- the way out of the flag is a target: a sourced target judgeable on the block (PLAYBOOK 4.1), or a block merge (the
  mechanism's units together) that some target can judge.

## Result

| Block | Verdict | Mechanisms recorded |
|---|---|---|
| B08 | NO ISOLATED TEST POSSIBLE (byte identity holds) | spacing, memory-forgetting: harness exists, none (flagged: memory-rivals) |
| B01 | NO ISOLATED TEST POSSIBLE (only a diagnostic, unsourced target) | not run |
| B02 | no isolated test for its in-cone members (partial phases) | not run |
| B07 | FAIL (P10_spurt [sealed], P10_var_ratio [sealed]; identity holds) | chunking: subsystem none; transfer-span partial |
| B48 | PASS (IL1_d1 [sealed] alone, null [sealed]) | discrimination: isolated C2 |

Of the 15: 1 passes (discrimination), 1 fails (chunking), 13 have no isolated test. Aggregate: out/windtunnel-rig1.json.
A side finding, for the owner of subsystems.py: the phase ledger tags statements partly by `equation lines`, line
references in mechanisms.yaml that have drifted by about 30-120 lines, so units B07 and B48 are given statements that
are not theirs (B48: the peer-help code; the real confusion lines are tagged help-seeking-gaming).

## Revision 4 (main session's decision, 5 Nov): the `untested-in-isolation` route, rule written before the runs

Adopted by the main session (owner of flight.yaml) as flight.yaml revision 4. For each of the 13 mechanisms with no
isolated test, its null is run against flight 1's proxy targets and the spread is reported; flight 1 then accepts the
mechanism through `fly_flagged`. Isolated validation stays a later-flight goal, and the rig 3b pre-flight check is still
required. chunking (rig 1 FAIL) and discrimination (rig 1 PASS) are not in this route.

**Nulls** (consolidate.py's ablation where one exists, else the mechanism's stated null_model as constant overrides;
partial nulls are labelled):

| Mechanism | Null (OVERRIDE) |
|---|---|
| attribution-persistence | no_attribution |
| cognitive-load | GAMMA_L=0, GAMMA_R=0 (null_model) |
| coupling | no_coupling |
| effort-state | no_state |
| familiarity-recognition | no_familiarity |
| item-memory | MEM_FAST=0, MEM_DUR=0 (null_model) |
| lesson-attachment | ENC_FLOOR=1 (every lesson encoded; partial: prep = 1 has no switch) |
| misconceptions | no_misconceptions |
| option-elimination | no_elimination |
| peer-help-networks | no_peers |
| response-and-within-task-learning | RATE_B=0, RATE_V=0 (partial: no switch gives a constant per-learner accuracy) |
| task-class-rich-tasks | no_task_class |
| transfer-span | no_span |

**Runs:** patterns.py at N = 1,500 on spent seeds 0 and 1 under each null, at most 2 cores. Base: the rig-1 runs of
the same seeds (windtunnel_block.py runs, byte-identical to base patterns.py by the identity check).

**Rule:** for proxy k (LF_rt, LC_rho, P5_item_repeat, IL1_d1), delta = mean over seeds of (null - base), seeds
paired. SE = per_seed_sd (targets.yaml uncertainty.mc_se, 25 pooled base re-runs) x sqrt(1/2 + 1/2). DEPENDS when
|delta| > 2 SE, else holds. A null run that fails, or a proxy it cannot compute (NaN), is reported as DEPENDS (unknown
counts against). Output: traces/untested_spread/<mechanism>.json (`depends`, `rows`), read by flight_readiness as each
flag's spread report. Prior: about half the 13 move at least one proxy (P(any DEPENDS) per mechanism ~ .5).

## Phase tagging fixed at its root (5 Nov, item phase-tagging-drift)

`code_anchors.py` / `code_anchors.yaml`: each mechanism's equation code is now a set of spans named by function plus the
text of their first and last statements, each required to match exactly one statement (a broken anchor stops
subsystems.py instead of tagging other code). The 71 spans were migrated from the equation line references, each read
against the world.py revision its equation text was written for (most at an earlier commit, not the LINE_BASE the
carry-forward assumed), then re-anchored by statement text; three were set by hand (discrimination's
GUESS_NO_RETRIEVAL increment, cognitive-load's p_of eta, whose text had changed; coupling's XFER wrapper spans, off at
the defaults, dropped). tangle_classification's step-phase boundaries are found the same way. After re-running
subsystems.py --export, tangle_classification.py --export, --phase-split and --write-yaml: discrimination's unit is
block **B37** and holds the confusion lines (9 of 9 tagged statements inside the rig-1 slice; was 1 of 12), still judged
on IL1_d1; mechanisms_registry --check 0 problems. Block ids were renumbered by the re-split: the 4 Nov B08 is now B05
(memory-forgetting + spacing @ P4), chunking's P4 unit is B47 alone (judgeable on P10_spurt, P10_var_ratio, T1), and
transfer-span keeps only its P3 unit (B45). The rig-1 results stand: they were run on the code slices, which did not
change.

## Revision 4 result (5 Nov)

26 null runs (13 nulls x seeds 0-1, N = 1,500, 2 cores), base the rig-1 runs of the same seeds. Reports:
traces/untested_spread/<mechanism>.json; table traces/untested_spread/SUMMARY.md. 7 DEPENDS cells across 6 mechanisms:
P5_item_repeat (diagnostic) depends on attribution-persistence, item-memory, misconceptions, peer-help-networks and
response-and-within-task-learning; LF_rt on coupling; IL1_d1 on response-and-within-task-learning (rate heterogeneity,
[sealed]). LC_rho depends on none. task-class-rich-tasks' null moves no proxy at all (its growth acts only in rich-task
harnesses). Every one of the 13 spreads is reported, so flight 1 carries them flagged. Prior was ~.5 per mechanism;
6 of 13 moved.
