# Rig 1 wind tunnel: effort-state alone, at the bundle setting

Written 6 Nov 2026 (claude/unspecified, owner of flight 2's blocking item "validate effort-state alone (rig 1) on phase
block B01"; PROCESS 37, 43). **The rules, verdict strings and priors below are committed before any run of this
harness.** Driver: `effort_state_rig1.py` (this folder); outputs `floor.json` and `rig1.json` here. Simulator seeds 0-9
(spent) for the tunnel and planting streams; no counted seed. Reads the effort-persistence structure and cleaning mask
(assist2012, a corpus already read by a separate study; aggregates only, from the scratch copy).
Nothing private; a separate study untouched; no pinned file edited (the driver imports
`traces/effort_state_rig.py`, which compiles world.py's own day-close and weekly statements through
`windtunnel_block.py`).

## What the record already held (PROCESS 23)

This worker had no agent-launch tool, so the repo-memory and data-expert agents could not be asked; the record was
searched directly (recorded as a limit, as the cogload and belonging owners did).

- **B01 cannot decide anything for effort-state.** Its only judgeable target, SL1_err, is report-only since the 6 Nov
  blind grades (targets.yaml: no source, "a modelling assumption, not a test"). `flight_readiness.py` names B01 because
  the phase ledger still lists `targets_judgeable_alone: [SL1_err]`; that is a stale label, not a test (proposal 3).
  B34 (P2 domain set-up) lists no target. TE1/TE3 (`V8F_TE1_r_effort_score`, `V8F_TE3_effort_given_sc`) read the
  value stack's motive (`patterns.v8f_stats`), not effort-state's code, and are tuned by V8F constants: not effort-state's.
- **Effort-state's one sourced target is the day-level carry** (a separate study, assist2012):
  P^c lag 1 = .212 [.153, .265], graded soft and, after the fresh-eyes audit (traces/audit_effort_state_rig.md),
  **one-sided**: a timing index bounds effort persistence from above, so only the top edge .265 constrains the model.
- **The block harness exists** (`traces/effort_state_rig.py`, B55+B58: world.py's day-close state update and the Friday
  engagement update, compiled from world.py, read by the effort-persistence estimator on its own 29,424 primary pairs).
  It was run on 6 Nov at half-life 10, 1 and 0.3 (rig1.json there: N0 .845, N1 .024, C2 .205). The bundle now carries
  STATE_HL_SHORT 0.001 (preflight2's SIM_SWITCHES), which was never run through this harness on
  committed seeds: the audit read a phi ~ 0 world (STATE_HL_SHORT 1e-3) on 3 stream seeds in its working copy (.105, .118,
  .140), never committed.
- No other bundle switch touches the block: B55+B58 read STATE_SD, STATE_HALF_LIFE, STATE_HL_SHORT, ENGAGE_SD and
  ENGAGE_HALF_LIFE only (`windtunnel_block.SCHEDULE_BLOCKS["B55+B58"]`).

So the question this rig can ask is narrow: **at the bundle setting, does effort-state's own persistence (its day
state and weekly engagement, all other day-level parts of effort held out) stay within the one-sided limit, and can
the target tell the mechanism from its null?** The mechanism's null (mechanisms.yaml) is "effort = daily noise only".

## The harness

Block B55+B58 stepped over every school weekday of the assist2012 learner calendar, stores initialised as build()
draws them; the day component of a learner-date is state + engage before that day's close (a weekend date takes
Friday's); planted on the real rows with the floor's nuisance structure at the floor's q (.08), plus DAILY_SD noise per
row; read by `ep.residualise` / `ep.read_P` on the primary lag-1 pairs (`effort_state_rig.read_world`, unchanged).
Reported for every world by the strata the estimator treats separately (PROCESS 40): school and home, weekday pairs and
pairs touching a weekend, lag 21 and the curve at 2-14 days (descriptive).

Worlds (10 seeds each, 0-9):
- **C0_bundle**: STATE_HL_SHORT 0.001 (the bundle form; phi underflows to an exact 0 update);
- **N1_null**: STATE_SD = ENGAGE_SD = 0 (the mechanism's null: daily noise only);
- **N0_hl10**: the pre-bundle form, half-life 10 (instrument check against the floor's M);
- **F1_hl0p5**: STATE_HL_SHORT 0.5, a planted over-persistence (detection floor). Rig 0's linear map
  (`traces/effort_state_rig/rig0.json`) predicts about .33 for it, above the limit.

## Rules, verdict strings and priors (written before any run)

### Detection floor and instrument checks (`--floor`, out `floor.json`), run first; rig 1 refuses to run unless PASS

1. replay identity at the bundle setting: `effort_state_rig.identity()` with STATE_HL_SHORT=0.001 (200 learners, seed 0,
   60 school days): the slice matches world.py at every call, and a planted STATE_SD x 1.01 is detected;
2. the planting mirror is byte-identical to `effort_persistence.simulate`'s ZERO world (seed 6000);
3. N0_hl10's 10-seed mean lag-1 P^c within .03 of the floor's M (.859);
4. **the planted effect is seen**: F1_hl0p5's 10-seed mean is above .265, at least 8 of its 10 per-seed readings are
   above .265, and its mean is within .05 of rig 0's map prediction for half-life 0.5.

Any of 1-3 failing: `INSTRUMENT FAILED (<check>)`. 4 failing: `FLOOR FAILED: the harness cannot see a planted
over-persistence above the one-sided limit`. All passing: `FLOOR PASS`.

### Rig 1 verdict (`--rig1`, out `rig1.json`), one-sided rule, from the 10-seed means

- C0_bundle > .265: `FAIL (above the one-sided limit .265): the bundle form over-persists alone; to triage`;
- C0_bundle <= .265 and N1_null > .265: `PASS (form within the one-sided limit, null outside it)`;
- C0_bundle <= .265 and N1_null <= .265: `NO ISOLATED TEST POSSIBLE: form and null both within the one-sided limit .265;
  effort-state cannot reach an isolated rung on this target and flies flagged (untested-effort-state)`.

PLAYBOOK 5e: rig 1 passes a block that "passes its own targets, with the null world failing", and a block with no
isolated test "flies flagged". A one-sided upper bound that the null meets cannot show the null failing, so the
third verdict is the gate's own outcome, not a pass. Whether a one-sided target may ever grant an isolated rung is a
rule-structure question for David; this rule does not answer it.

The C0 reading is also compared, descriptively, with the audit's scratch reading (.121, 3 seeds) and the map (.122).

### Priors (P of each outcome, before any run)

- instrument checks 1-3 pass: **.92**; the floor (check 4) passes given 1-3: **.88**;
- C0_bundle <= .265: **.97**; N1_null <= .265: **.99**;
- verdicts: `NO ISOLATED TEST POSSIBLE` **.80**, `INSTRUMENT FAILED` or `FLOOR FAILED` **.17**, `FAIL` **.025**,
  `PASS` **.005**.

Run reason (PROCESS 34): the likeliest verdict is .80, so the run is not near-certain; it also puts the bundle-setting
reading on committed spent seeds with a floor, which the audit's three scratch seeds were not. Cost: about 40 block runs,
under 15 core-minutes on one local core. Not sent to the pool: the planting reads the local scratch copy of the
assist2012 structure, which no droplet holds (data never enters the repository), and the job is far under the pool's
one-hour threshold.

## Results

(Written after the runs below; nothing above this heading changes.)

Run 6 Nov 2026, 18:53-19:00 UTC, one local core (load ~7.5 on 4 cores), about 6 core-minutes; 40 block runs plus the
identity replay; 0 tracebacks; $0 rented.

**Floor (`floor.json`): FLOOR PASS.** Identity at STATE_HL_SHORT 0.001: 72 calls (60 day closes, 12 Fridays), every
store and output identical, max diff 0.0; the 1.01 STATE_SD plant detected. Planting mirror byte-identical (seed 6000).
N0_hl10 .843 (seed SD .026) against the floor's M .859 (within .03). Planted over-persistence F1_hl0p5 .320 (seed SD
.019; lowest seed .285), 10 of 10 seeds above .265, rig 0's map predicts .320.

**Rig 1 (`rig1.json`).** 10-seed means of lag-1 P^c, with the mean of the per-seed 95% intervals:

| world | lag 1 (seed SD) | mean CI | school / home | weekday / weekend pairs | lag 21 |
|---|---|---|---|---|---|
| C0_bundle (STATE_HL_SHORT 0.001) | **.114** (.018) | [.058, .159] | .087 / .130 | .106 / .187 | .035 |
| N1_null (daily noise only) | **.014** (.177) | [-.256, .301] | .012 / .014 | .020 / -.049 | .059 |
| N0_hl10 (floor) | .843 (.026) | | .814 / .861 | .852 / .766 | .109 |
| F1_hl0p5 (floor) | .320 (.019) | | .289 / .338 | .315 / .369 | .028 |

**Verdict (pre-stated rule): `NO ISOLATED TEST POSSIBLE: form and null both within the one-sided limit .265;
effort-state cannot reach an isolated rung on this target and flies flagged (untested-effort-state)`.** The prior
on this verdict was .80. C0 reproduces the audit's scratch reading (.121, 3 seeds) and rig 0's map (.122). Effort-state's
own persistence at the bundle setting is well inside the limit (its highest seed .143), and the harness sees an
over-persistence of .32 on every seed, so the one-sided target does constrain the mechanism from above. It cannot
separate the mechanism from its null: N1 is also inside the limit (its mean is .014; one seed of ten read .275, because
with no day state the estimator's ratio is noisy). Weekend pairs read higher for C0 (.187), as expected from the Friday
rule, under which a Friday-Saturday or Saturday-Sunday pair shares one state. That stratum is 10% of the pairs (2,843 of 29,424), and C0 is inside the limit with or without it.

## What it means, and what it does not

- The bundle's day-state setting does not over-persist on its own. That is the part of a block alone can check.
  The whole-model reading (.224) stays the evidence on the target, because helplessness, goals and motive
  supply most of effort's carry. Those are other mechanisms' state, held here.
- The verdict is a gate outcome, not a pass. Effort-state's isolated rung stays `none`, and nothing here moves
  `validation_levels`.
- B01, the block flight_readiness names, has no target that can decide anything (SL1_err is report-only), so no B01 run
  could clear this item.

## Proposals (for the main session; no decision-log entry is written here)

1. **Decision line (proposed):** "Effort-state rig 1 at the bundle setting (traces/effort_state_rig1/): floor passes
   (planted half-life 0.5 reads .320, 10/10 above .265); the bundle form reads .114 and the null .014, both under the
   one-sided limit .265, so NO ISOLATED TEST POSSIBLE. Effort-state flies flagged on flight 2 as untested-effort-state
, with its spread file reported. The isolated rung stays none."
2. **For David (scope and rule structure).** (a) Flight 2's `fly_flagged` is `{}`. Adding untested-effort-state
   to it, as flight 1 did, is a flight-scope change, so the main session or David makes it. Until then the item blocks
   flight 2 although no rig-1 test exists. (b) Can a one-sided (upper-bound) target ever grant an isolated rung? Today
   the gate needs the null to fail, and a one-sided upper bound cannot make that happen. Changing that would change
   the rule's structure.
3. **Stale B01 label (code, for the phase ledger's owner).** `out/ledger/subsystems-phase.json` lists B01's
   `targets_judgeable_alone: [SL1_err]`, but SL1_err is report-only. `flight_readiness.py` therefore tells effort-state,
   cognitive-load and the other B01 mechanisms to run "on phase block B01", where no target can decide anything. Its
   judgeable list should drop targets whose every clause is report-only.
