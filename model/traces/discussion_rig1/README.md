# Rig 1 wind tunnel: discussion-persuasion alone

Written 6 Nov 2026 (claude/unspecified, owner of the flight-2 blocker "validate discussion-persuasion alone (rig 1):
build an isolation harness"; PROCESS 37, 43). **Rules, verdict strings and priors below are committed before any run of
the harness at the registered size is read.** Driver: `discussion_rig1.py` (this folder). Spent simulator seeds only
(0-3 here; never a counted seed). No corpus is read, nothing private is touched, no pinned file is edited (the
harness wraps world.py and patterns.py functions at run time and runs patterns.py's own harness functions; it copies
no formula).

## What was asked

Flight 2 ("retention-weeks") lists discussion-persuasion in its cone, so it needs an isolated rung of C2 or above (hop
criterion b) or a flag. Its `validation_levels` are `isolated: none, subsystem: none, integrated: C0`,
`isolation.harness: none`; the phase ledger gives it two units, B07 (`H discuss_pairs`) and B20 (`H revise`), both with
`targets_judgeable_alone: []`.

## What the repository already held (PROCESS 23)

The brief asked for the repo-memory and data-expert agents; this session has no agent-launch tool, so the check was
done by search (recorded as a limit). No earlier discussion harness or trace exists (`traces/`, a working note not in this repository, a working note not in this repository,
TRIAGE-LOG.md, out/audit/ searched for `discussion`, `discuss_pairs`, `revise`, `B07`, `B20`). Three records bear on it:
- `out/audit/balsa.md` (rig 0): both rivals (confidence-only, truth-wins) "not resolvable: discussion is a harness
  treatment outside the step".
- `out/audit/graph-analysis.md`: discussion-persuasion is among the mechanisms "moved by no ablation on any held-out
  target (empirical)" and among those "writing no world attribute" of their own.
- `traces/belonging_rig1/` (the shape copied here: identity and perturbed tunnels, a planted floor with a class
  resample, a null world, verdict strings) and `traces/chunking_B07_audit.md` (a rig-1 test whose targets are all hazy
  cannot pass by rule; that file's "B07" is an older block numbering, chunking, not today's B07).

No data question arises for this rig: the boundary inputs come from the simulator. (The phase ledger lists DeliData as
a real-data driver for `reason:frac`; reading it would be a separate, registered corpus read and is not done here.)

## The block, and two findings before any run

- **Code**: world.py `discuss_pairs()`, `revise()`, `reason()`, `_discussion_learning()`; constants SWITCH_K 3.0,
  CO_CONSTRUCT 0.15, ARG 4.0, MIS_ARG 0.5 (all judgement).
- **The block runs only inside its own harness.** The only callers outside versions/ and traces/ are
  `patterns.m1_m2_discussion` (M1, M2) and `patterns.m3_central` (M3), both called once, at day 330, and both run the
  block on deep copies (`W.branch`) of the live world that are discarded afterwards (`--check` lists the call sites).
  So under the simulator's own code the block cannot reach any live statistic: not KPg_gap, IL1_d1, P9_testing or LF_rt
  (flight 2's proxies), nor any other. discussion-persuasion is in flight 2's cone only through KPg_gap's static
  `input_mechanisms` (out/ledger/graph-analysis.json), which counts every function that writes an attribute the harness
  reads, including writes made only on discarded harness copies. This run tests that claim dynamically (Rule S).
- **Every target of the block is report-only.** M1_switch_rw, M1_asymmetry, M1_neither_gain, M2_ratio, M3_pairs,
  M3_wrong_hub and M3_right_hub are all graded **hazy** on every clause by two blind graders (targets.yaml, 6 Nov
  reconciliation) and are diagnostic and provisional. Under PLAYBOOK 4.4 a hazy clause is report-only and "never blocks
  and never credits". So no rig-1 verdict here can credit an isolated rung, and the rig-1 rule below is registered as
  report-only. The ways to clear flight 2's item are a cone correction (if Rule S confirms the structural zero) or a
  flagged uncertainty (`untested-discussion-persuasion`, the route); both are the main session's to declare.
- **Under this design the block alone equals the integrated harness.** The block already runs only on copies fed the
  live world's state and the response block's first answers and confidences; the identity tunnel therefore reproduces
  the integrated M1-M3 values by construction (as chunking's replay tunnel did). What the rig adds is the planted floor,
  the null and rival worlds on common random numbers, and the structural test.

## The test

One kind of run: patterns.py's own main on a spent seed, N = 1,500, with probes that only read and copy, stopped right
after the day-330 discussion calls (nothing later is computed or read). At the live call the world is deep-copied, and
every tunnel runs patterns' own `m1_m2_discussion()` then `m3_central()` on its own copy with the block's constants set
(common random numbers: every tunnel sees the same boundary inputs and draws):
`identity` (world.py's constants; must reproduce the live harness's outputs and its per-class switch counts exactly),
`perturbed` (SWITCH_K x 1.01; must differ), `null` (SWITCH_K = ARG = CO_CONSTRUCT = 0: no persuasion, disagreeing
partners settle by a coin, nothing co-constructed), `confidence_only` (ARG = 0: the K6 rival, report only, and the
floor's planted-zero world), `reasons_only` (SWITCH_K = 0, report only), `planted_up` (ARG x 2). Per-class counts of
every switch are recorded from the block's own calls (pairs form within classes); they reproduce patterns' pooled
M1/M2/M3 statistics exactly (checked in the smoke test, all six tunnels).

### Rule F: detection floor (seed 3, N = 1,500; read before any seed 0-2 output)

Statistic: q = wr / (wr + rw), the share of M1 random-pair switches that go wrong to right (the asymmetry, bounded).
FLOOR PASS when all hold on seed 3: (1) `identity` reproduces the live harness and `perturbed` is detected; (2)
q(planted_up) - q(alone) > 2.8 SE and (3) q(alone) - q(confidence_only) > 2.8 SE, each a paired difference with its SE
from 500 resamples of classes (the unit pairs are formed in), both tunnels sharing each resample. Otherwise **FLOOR
FAIL (blind)**: seeds 0-2 are not read, the harness is fixed and the floor rerun. (ARG is the only reasons term; a
statistic that does not move with it in the right direction cannot see the mechanism's claim.)

### Rule S: structural zero (every run; decides the flight-2 proposal, not a rung)

**STRUCTURAL ZERO CONFIRMED** when, on every run (seeds 0-3): (1) no call of `discuss_pairs`, `revise`, `reason` or
`_discussion_learning` receives the live world, counted over the whole run up to the stop; and (2) the live world after
the two live day-330 harness calls equals its deep copy from before them in every attribute (arrays exactly, the random
generator's state, logs), with `sitting` (incremented by each harness's `new_sitting()`, not block code) up by exactly 2.
Otherwise **LIVE PATH FOUND** (the cone entry stands and the item stays a rig-1 blocker). With the static call-site
list, a confirmation means the block cannot move any live statistic of the model under its current code.

### Rule 1: the rig-1 verdict (seeds 0-2, N = 1,500; report-only by PLAYBOOK 4.4)

Deciding rules: patterns.py's own M1, M2 and M3 pattern rules (M1: gain_mid above gain_low and gain_high, and
M1_switch_rw, M1_asymmetry, M1_neither_gain inside their bands; M2: M2_ratio inside [[sealed], [sealed]]; M3: M3_pairs,
M3_wrong_hub, M3_right_hub inside theirs) on seed means over 0-[sealed] Checks: (1) `identity` reproduces the live harness on
every seed; (2) `perturbed` is detected on every seed; (3) the block alone (`identity`) passes all three patterns; (4)
the null world fails at least one.

Verdict strings (exactly these): **PASS (report-only)** (1-4 hold); **FAIL (report-only)** (3 fails); **FAIL (null
passes) (report-only)** (3 holds, 4 fails); **HARNESS FAIL (identity)** (1 fails: no verdict, the harness is fixed and
rerun on the same spent seeds); **HARNESS FAIL (blind identity check)** (2 fails).

Consequence: **none of these credits or removes a rung** (every deciding row is hazy). `isolation.harness` may be
recorded as existing. A FAIL goes to triage only through a fresh-eyes level 1-4 audit (PROCESS 28); the rows are already
listed as targets in doubt (M1 asymmetry band, M2 mis-specified against Tudge, M3 band from adults' networks).

Report only (never decides): every tunnel's seed-mean M1-M3 statistics and pattern results (null, the two rivals, the
planted world), their per-seed values, and the floor statistic on seeds 0-2.

### Priors (written before any registered-size run)

Read before writing them, and disclosed: the current base's integrated M1-M3 values on seeds 0-2 at N = 1,500
(traces/belonging_rig1/out/base-seed*.patterns.json: M1_asymmetry 2.32, 2.45, 2.29 against >= 5; M2_ratio .604, .581,
.613 against [.6, 1.6]; M3 inside on all three), and one smoke run (seed 0, N = 300; below) whose mechanics, and only
the floor's verdict string, were read.
- P(FLOOR PASS) = .93 (the smoke floor passed at N = 300; N = 1,500 has five times the classes).
- P(STRUCTURAL ZERO CONFIRMED) = .97 (static call sites and the smoke run agree; the risk is a world attribute the
  copies share by reference, which the invariance test would catch).
- Rule 1: under this design the block alone equals the integrated harness, whose M1 asymmetry sits at about 2.3 against
  >= 5, so P(FAIL (report-only)) = .95, P(PASS (report-only)) = .01, P(FAIL (null passes)) = .01, P(harness fail) = .03.
  **Run reason (PROCESS 34 (2), prior above .9):** the verdict counts nothing and is near-certain; the runs are made for
  the floor, the null and rival spread on common random numbers, and Rule S, which decides whether flight 2's cone
  should hold this mechanism at all. Four runs, about 1.5 core-hours.

## Cost

Four runs at N = 1,500 (floor seed 3; seeds 0-2), about 20 minutes each on one core. Submitted to the shared pool
(`rent.py submit`, `jobs.txt`). Smoke test before this commit (seed 0, N = 300, local, 5 minutes under load):
`identity` reproduced the live harness outputs and per-class counts exactly, `perturbed` and every other tunnel
differed, no live call of any block function, the live world unchanged across the two harness calls (136 attributes;
sitting 4 -> 6), and the recorded counts reproduce patterns' pooled M1_switch_rw, M1_asymmetry, M2_ratio and M3
statistics exactly in all six tunnels. No M statistic of the smoke run was read; the floor's verdict string was.

## Result

(Written after the runs, below this line.)

Runs: the shared pool, one `s-4vcpu-8gb` worker (wm-pool-11061853-0, sfo3), the four jobs in an earlier commit, about 7
minutes each. Outputs: `out/seed{0,1,2,3}.json`; aggregate `out/rig1.json` (`--report`). Floor read first.

**Floor (seed 3): FLOOR PASS.** identity reproduced the live harness (outputs and per-class counts); perturbed detected.
q(planted_up) - q(alone) = +.060 (SE .003, 19 SE); q(alone) - q(confidence_only) = +.080 (SE .004, 20 SE); 30 classes.
Prior .93.

**Rule S: STRUCTURAL ZERO CONFIRMED** on all four seeds. No call of any block function received the live world (seed 0:
672 discuss_pairs, 448 revise, 1,792 reason and 1,792 _discussion_learning calls, every one on a harness copy); the live
world after the day-330 harness calls equals its earlier copy in all 136 attributes, sitting 4 -> 6. With the static
call sites, the block cannot move any live statistic of the model, so it cannot move flight 2's proxies (KPg_gap,
IL1_d1, P9_testing, LF_rt). Its place in flight 2's cone comes from KPg_gap's static `input_mechanisms`, which count
writes made only on discarded harness copies. Prior .97.

**Rule 1 (seeds 0-2, N = 1,500): FAIL (report-only).** Identity held and the perturbation was detected on every seed.
Block alone (= the integrated harness; seed values equal the current base's to every printed digit): M1 fails
(M1_asymmetry 2.32, 2.45, 2.29, mean 2.36 against >= 5; gain_mid .102 above low .084 and high .096; switch_rw .075 and
neither_gain .012 inside); **M2 fails at the edge** (M2_ratio .604, .581, .613, mean .599 against [.6, 1.6]); M3 passes
(-.172, .148, -.763). The null (no persuasion) fails M1 (asymmetry 1.02) and M3 (M3_pairs .000) and passes M2 (.997).
Prior P(FAIL) .95. Credits and removes no rung (every deciding row hazy).

Report only, seed means (asymmetry / M2_ratio / M3_pairs / M3_wrong_hub):
| tunnel | M1_asym | M2_ratio | M3_pairs | M3_wrong_hub | patterns passed |
|---|---|---|---|---|---|
| identity (alone) | 2.36 | .599 | -.172 | .148 | M3 |
| null | 1.02 | .997 | .000 | .194 | M2 |
| confidence_only (ARG 0) | 1.63 | .832 | -.123 | .228 | M2, M3 |
| reasons_only (SWITCH_K 0) | 1.75 | .639 | -.100 | .110 | M2, M3 |
| planted_up (ARG x 2) | 3.18 | .472 | -.202 | .103 | M3 |

**A form sign, for triage (not a verdict of this rig).** ARG moves M1_asymmetry and M2_ratio in opposite directions: 0
-> 4 -> 8 takes the asymmetry 1.63 -> 2.36 -> 3.18 (toward >= 5) and M2_ratio .832 -> .599 -> .472 (out of [.6, 1.6]).
Reasons a listener can follow make wrong-to-right switches win in random pairs and also in similar-level pairs, where
Tudge's null says regressions should match improvements. One knob moves two rows in opposite directions, so no ARG
setting reaches both (PLAYBOOK §1, a sign that the miss is in the form, not a parameter). Under PROCESS 28 this goes to a
fresh-eyes level 1-4 audit first; both rows are already listed as targets in doubt and graded hazy, so it is a note
for the M1/M2 re-specification item, not a reason to tune.

Recorded: `isolation.harness` exists (this folder); no rung. Item `discussion-persuasion-rig1` SCREENED; discovery entry
with its priors. Proposal to the main session (not a decision): drop discussion-persuasion from flight 2's cone (and
year-scale's), because Rule S shows it has no live path; or carry it as `untested-discussion-persuasion`.
