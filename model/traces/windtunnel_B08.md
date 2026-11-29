# Rig 1 wind tunnel: block B08 (memory-forgetting + spacing @ P4 attempt: learning)

Rule written 4 Nov 2026 (claude/unspecified, wind-tunnel agent) **before the counted runs**; driver
`windtunnel_block.py` (PLAYBOOK 5d rig 1; phase blocks). Spent seeds 0-2 only. Named first by a working note not in this repository ("B08
driven by real practice schedules, as a validation of the block against retention targets").

## The block

- Units: `spacing @ P4 attempt: learning` (spacing's only unit) and `memory-forgetting @ P4 attempt: learning`
  (memory-forgetting also has units in B14 new_cycle, B34 P0 forgetting and B38 P1 lesson). Level: subsystem.
- Slice: the body of `space()` (lines 1214-1228 today). All 6 tagged statements of the two units lie inside it.
- Store: `w.half` (a component's half-life). Boundary inputs: the call's arguments (i, k, cal, y, g), `w.last_prac`,
  and outside writes to `w.half` (the lesson reset to KC_HALF exp(...), in memory-forgetting's P1 unit), counted.

## Target: none of its own

`targets_judgeable_alone` is empty for B08, and reading the targets confirms it:
- every retention target (P13_summer_loss, P7_level_ratio, KPg_gap, LF_rt, IL1_d30) reads retention, which needs
  memory-forgetting's P0 forgetting unit (`decay_to`, block B34) and its P1 lesson reset (B38); B08 only sets the
  half-life those units use;
- spacing's own statistic, SP1 (best gap), is not a targets.yaml row (restated for a grain mismatch: the facts
  harness replaced it);
- no targets.yaml row is read by B08's store alone.

So the verdict is fixed before the run: **NO ISOLATED TEST POSSIBLE.** The run still checks the driver on this block:
byte identity over the year (every boundary input replayed), detection of a planted perturbation (SP_G2 x 1.01), and
the null world (SP_G2 = 0, SP_FAIL = 1: half-lives fixed at teaching, the space_off ablation) diverging. A block that a
real-data run could test exists one level up: B08 with B34 and B38 (the whole memory mechanism) against retention on
practice logs, which is the memory-rivals study (years horizon).

## Readiness route

Both mechanisms are already carried by the flagged uncertainty `memory-rivals`, whose spread is reported
(traces/memory_ensemble.json) and which flight 1 accepts. No change is needed for them; the no-test finding is recorded
in mechanisms.yaml (harness exists, isolated/subsystem none) so a later reader does not rebuild it.

Prior that byte identity holds and the perturbation is detected: .9 (a smoke run at N = 500, seed 0, already showed
both).

## Result

Runs: `windtunnel_block.py --run --seed {0,1,2}` at N = 1,500 (about 10 minutes each, 2 cores), aggregate out/windtunnel-rig1.json (`--report`). Byte identity held on every seed for all three blocks (B08 about 72,000 calls a year, B07 37,000, B48 26,000; 0 store or output mismatches); the planted 1.01 perturbation was detected on every seed for every block. Outside writes replayed: 48,000 cells a run into B08's `half` and B07's stores (1,500 learners x 32 cells, one reset event), none into B48's `discrim`.

**NO ISOLATED TEST POSSIBLE** (as stated before the run). The driver works on it: byte identity on every seed, the perturbation (SP_G2 x 1.01) and the null (space_off) both diverge. Recorded in mechanisms.yaml as harness exists, subsystem level none, with this file as evidence; the readiness route is the existing `memory-rivals` flag.
