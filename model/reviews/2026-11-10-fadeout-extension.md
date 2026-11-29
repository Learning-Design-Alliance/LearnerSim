# Decision: extend the fade-out study past its 6-hour refit stop (10 Nov 2026)

Decided by: David (maintainer), on the coordinator's recommendation, in this session, after the study stopped under
its own rule (out/rival-coupling-fadeout/STOP.json) and before any floor, rig or counted statistic was computed.

**What is extended.** The 6-hour refit stop (rival_coupling_fadeout.py section 6) is replaced by a new hard stop:
4 hours of refit compute from the resume, counted from the first resumed job. Nothing else changes. The frozen order,
statistics, thresholds, gates, verdict list and seeds stand exactly as frozen at an earlier commit
(reviews/2026-11-10-fadeout-freeze.md).

**Why it is legitimate.** The 6-hour limit was a compute-budget rule, not an outcome rule. At the stop no counted
quantity existed: no fitted rival, no floor, no rig, no Delta_T1. The extension is recorded before the resume, so it
cannot respond to a result. Stopping would leave the decisive question (can a no-coupling rival with free retention,
KC_HALF, be fitted at all?) undecided rather than answered.

**This record is kept outside the study files on purpose.** Editing rival_coupling_fadeout.py or rival_coupling_cc.py
would void the freeze. Their sha256 must still equal the frozen values before the counted run:
- rival_coupling_fadeout.py ddac8f5efc1d1ac1f165855a8d14a50f10cd2c2384b4790eac24136bf8a6b0dc
- rival_coupling_cc.py 6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab

**Resume order (from STOP.json).**
1. Finish tier-2 refit round 2: `RCC_TIER=2 python3 rival_coupling_cc.py run fit2` (skips the 144 completed jobs).
2. `report fit2`, then `run confirm` and `report confirm` (tier 2's direct full-size checks).
3. If a GO rival exists: the frozen order from an earlier commit (E2 floor, then the decisive rig).
4. If tier 2's confirmation finds no GO rival: RIVAL-NOT-FITTABLE, as registered. No counted run.

**At the new stop.** If the 4 hours run out before step 2 completes, the study stops and reports again. A further
extension needs a new recorded decision by David.

The 2-hour limit on a single background task is a tool limit, not a study rule. Jobs are chained across it.
