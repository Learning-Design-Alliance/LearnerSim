# Rig 1 wind tunnel: item-memory alone, on the merged node B41 + B51, target P9_testing

Written 6 Nov 2026 (claude/unspecified, owner of flight 2's blocking item "validate item-memory alone (rig 1): build an
isolation harness"; PROCESS 37, 43). **The rules, verdict strings and priors below are committed before any run of
this harness that reads a statistic** (only `--smoke`, which reads none, was run). Driver: `item_memory_rig1.py` (this
folder); outputs `floor.json` and `rig1.json` here. Simulator seeds 0-9 (spent); no counted seed. Reads no corpus and no
real data, so no data-sources entry and no new environment variable. Nothing private;
a separate study untouched; no pinned file edited (the driver imports world.py and, for the
identity check only, patterns.py, and stubs `W.branch` and `W.school_day` inside its own process).

## What the record already held (PROCESS 23)

This worker had no agent-launch tool, so the repo-memory and data-expert agents could not be asked; the record was
searched directly (recorded as a limit, as the cogload, belonging and effort-state owners did). No data question arises:
the harness reads no corpus.

- **Units.** item-memory has two units, now blocks **B41** (P3 attempt: response: `retrievability()` and the fast
  trace) and **B51** (P4 attempt: learning: `update_stability()`) in `out/ledger/subsystems-phase.json`. The rig-1 plan
  of 4 Nov (`traces/windtunnel_rig1.md`) named them B03 and B52 under the older numbering. Both blocks are
  `harness_feasibility: feasible` with no hooks needed, and both list `targets_judgeable_alone: []`. The reason is the
  ledger's rule, not the absence of a target: a target is judgeable on a node only if the node holds **all** units of
  every reader, and item-memory spans two blocks.
- **The target.** item-memory's statistics (`out/ledger/subsystems.json`, "harness reads", no ablation) are
  `P5_item_repeat`, `P7_item_ratio` and `P9_testing`. P5 and P7 are report-only (6 Nov blind grades; P7's band admits
  the null). **P9_testing is a flight-2 proxy** (flight.yaml `retention-weeks.proxies`), and its `dir` clause
  ("Retrieval practice beats restudy on a final test 7 days later"; Roediger & Karpicke 2006) is graded soft/firm and
  role `fit-band`, status in-force. That reconciliation is "proposed, not in the decision log". The target-level role is
  still `diagnostic` ("plumbing check"), and its `size` clause (d .20-.90) is report-only. P9_testing's only reader is
  item-memory, with no ablation mover (`targets.yaml` `discriminating: moved by 0 of 19 ablations`). **So P9_testing is
  judgeable on the merge B41 + B51**, the "block merge" that flight.yaml's `untested-item-memory` entry names as the
  way out.
- **The existing statistic is already nearly isolated.** `patterns.p9_testing` (pinned) studies 20 new facts (comp
  TYPING 0, items 800-819), gives three practice rounds (retrieval or restudy, counterbalanced by learner parity) with
  world.py's own `update_stability()` and `retrievability()`, and tests 7 calendar days later. The only whole-model
  parts are (a) it runs `W.school_day` five times on its branch between practice and test, and (b) the facts start
  from whatever stability the learners' items 800-819 hold at day 330. Recorded whole-model readings: .254 (seed 0) and
  .153 (seed 1) (`out/patterns-v7k-ee-utn-base6nov-seed{0,1}.json`).
- **Its null does not reach this statistic as coded.** mechanisms.yaml's null is "no item memory (MEM_FAST = MEM_DUR
  = 0)". But p9_testing's recall is `sigmoid(logit R + boost - diff)`, with R at full logit weight. It does not read
  MEM_DUR, which weights R only in `attempt()`'s skill-item answers (world.py 1653). Under the literal switches only the
  fast trace's boost goes, and at 7 days that boost is 1.2 exp(-7/1.2), about .004 logits. This is stated here before
  any run and tested as world N1b (report-only).
- `untested_spread/item-memory.json` (the null's spread on flight 1's proxies) records P5_item_repeat as DEPENDS. It
  did not read P9.

## The harness

The merged node B41 + B51 runs alone over a planted block: the three item-memory stores (stab, rev_day, last_seen) for
1,500 learners, initialised as `build()` does (never seen). The day is held at 330, as patterns.py runs P9. The boundary
inputs (subsystems-phase.json) are held as follows:

- the calendar is a fixed schedule: world.py's `calendar()`, with study and three practice rounds at calendar 546 and
  the test at 553;
- the attempt outcome is drawn from the block's own recall p, as p9_testing draws it;
- state gaming is none;
- the five school days only advance the day counter.

The statistic is p9_testing's, line for line (mirror anchors checked against patterns.py and world.py). The harness
calls world.py's own `update_stability()` and `retrievability()`. Common random numbers are used across worlds: stream
`default_rng([seed, 330])`.

Worlds (10 seeds each, 0-9):
- **C0**: the adopted form.
- **N1_null**: no item memory. Stability is never written and MEM_FAST is 0, so R is 0 (clipped to .02) in both arms.
  This is the null translated into the facts paradigm, where recall is item memory alone.
- **N1b_coded** (report-only): the null's switches applied literally, with MEM_FAST = MEM_DUR = 0 and the stability
  rules kept.
- **N2_retr_as_study** (report-only, a component null): the retrieved arm is updated as a restudy, so the testing
  effect is removed at its source rule.
- **Floor plants**:
  - F0 = N2's form (both arms restudied; exact d is 0 by counterbalancing);
  - F1 = F0 plus stability x 2 on the retrieved arm after practice (a planted testing effect);
  - F2 = F0 plus stability x 2 on the restudied arm (the planted effect reversed in sign).

**The exact reference**, an independent route to the same expected value: each fact's marginal 7-day recall per arm
comes from enumerating the 2^3 success paths of the three practice rounds with world.py's `update_stability()` on
deterministic success arrays. The d those marginals imply for per-learner means of 10 independent answers comes from
the closed-form variance for two counterbalanced groups. No sampling is involved.

## Rules, verdict strings and priors (written before any run)

### Detection floor and instrument checks (`--floor`, out `floor.json`), run first; rig 1 refuses to run unless PASS

Instrument checks:
1. **anchors**: every mirror anchor line is present in patterns.py and world.py.
2. **identity**: on seeds 0, 1 and 2, patterns.p9_testing itself, run in-process on the planted block (with
   `W.branch` returning a copy and `W.school_day` only advancing the day), returns P9_testing, P9_recall_tested and
   P9_recall_restudied **exactly equal** (==) to the harness's C0.
3. **enumeration_C0**: over seeds 0-9, the mean of (simulated d minus exact d) is under .03 in absolute value and
   within 3 SE. Each arm's mean recall is within .005 of exact.

Floor checks:
4. **zero_plant**: F0's exact mean |d| is under .01 and its simulated 10-seed mean |d| is under .05.
5. **plant_size**: F1's exact mean d is at least .20 (the size clause's floor). Otherwise the plant is too small to be
   a floor.
6. **plant_seen**: F1's simulated mean is within .05 of exact, at least 9 of 10 seeds are > 0, and the seed-mean's 95%
   lower bound is > 0.
7. **sign**: F2's simulated and exact means are both < 0 and within .05 of each other.

Verdicts:
- Any of checks 1-3 failing: `INSTRUMENT FAILED (<checks>)`.
- Any of checks 4-7 failing: `FLOOR FAILED (<checks>): the harness cannot see a planted testing effect of known size
  and sign`.
- All passing: `FLOOR PASS`.

### Rig 1 verdict (`--rig1`, out `rig1.json`), on P9_testing.dir (d > 0), from seeds 0-9

**Direction passes** when all three hold:
- the 10-seed mean d is > 0;
- the mean minus 1.96 seed-SE is > 0;
- at least 8 of the 10 seeds are > 0.

The verdict follows from C0 and N1_null:
- C0 fails direction: `FAIL (item-memory alone does not reproduce retrieval > restudy at 7 days on P9_testing.dir): to
  triage`.
- C0 passes and N1_null passes: `NO DISCRIMINATION: the null also passes P9_testing.dir; no isolated test possible on
  this target, item-memory flies flagged (untested-item-memory)`.
- C0 passes and N1_null fails: `PASS (P9_testing.dir reproduced by item-memory alone on B41+B51, null fails): evidence
  for an isolated rung, proposed to the main session`.

Reported, deciding nothing:
- C0 against the size clause [.20, .90] (report-only);
- N1b_coded and N2_retr_as_study;
- recall by arm and by fact difficulty (the strata, PROCESS 40: easy and hard facts, the two arms);
- the isolated C0 against the two whole-model readings (the leak from five school days and prior stability).

What a PASS may not decide (PLAYBOOK 5e):
- It does not write `validation_levels`, which `subsystems.py --write-yaml` writes from the record. The rung move is a
  proposal.
- It covers the stability store and the fast trace as the facts paradigm reads them. It does not cover `attempt()`'s
  answer-side weight MEM_DUR on skill items (B41's `mem` line). No sourced target reads that weight alone.
- The rival `multiscale` (Cepeda's ridgeline, K11) is not tested here. It differs at long gaps, not at 7 days.

### Priors (P of each outcome, before any run)

Component priors:
- instrument checks 1-3 pass: **.88**. The identity is the likeliest to trip, on a dtype or a draw order.
- the floor passes given 1-3: **.92**.
- C0 passes direction: **.90**. The whole model reads .25 and .15 with the leaks. Fresh facts and no intervening
  practice should not reverse the sign. The risk is a low-recall regime, where retrieval failures halve stability
  (FAIL_FRAC .5).
- N1_null passes direction: **.01**.
- N1b_coded reads within .02 of C0: **.90**. This is the "null does not reach the statistic" finding above.
- C0 inside the size band [.20, .90]: **.60**.

Verdict priors:

| Verdict | Prior |
|---|---|
| `PASS` | **.72** |
| `INSTRUMENT FAILED` or `FLOOR FAILED` | **.19** |
| `FAIL` | **.08** |
| `NO DISCRIMINATION` | **.01** |

Run reason (PROCESS 34): the likeliest verdict is at .72, so the run is informative. Cost: about 80 block runs of 30,000
learner-facts each, seconds on one local core. **Not sent to the pool:** the whole job is far under the pool's
one-hour threshold (SETUP §4, PROCESS 43.3), and starting a droplet for it would cost more than it saves. Spend: $0.

## Results

(Written after the runs below; nothing above this heading changes.)

Run 6 Nov 2026, 19:23 UTC, one local core, about 3 seconds of compute in all. There were 80 block runs plus 3 identity
replays, and no tracebacks. Rented spend: $0.

**Floor (`floor.json`): FLOOR PASS**, all seven checks:
- **Identity.** patterns.p9_testing on the planted block equals the harness to the last bit on seeds 0-2 (d .2115,
  .2469, .2347).
- **Enumeration.** Simulated minus exact d is -.002 (SE .012). Recall differs from exact by under .001 in both arms.
- **Planted effects:**

| world | simulated d (seed SD) | exact d | seeds > 0 |
|---|---|---|---|
| F0, zero plant | -.002 (.041) | .000 | 5 of 10 |
| F1, planted testing effect | **.456** (.054) | .463 | 10 of 10 (lower bound .423) |
| F2, reversed plant | **-.472** (.028) | -.463 | 0 of 10 |

**Rig 1 (`rig1.json`).** 10-seed means of P9_testing, with the 95% interval of the seed-mean:

| world | d (seed SD) | 95% | seeds > 0 | recall tested / restudied | practice p |
|---|---|---|---|---|---|
| **C0** (adopted form) | **.229** (.033) | [.208, .250] | 10 | .106 / .085 | .883 |
| **N1_null** (no item memory) | **.009** (.038) | [-.015, .033] | 5 | .004 / .004 | .004 |
| N1b_coded (MEM_FAST = MEM_DUR = 0, literal; report-only) | .382 (.045) | [.355, .410] | 10 | .139 / .100 | .712 |
| N2_retr_as_study (report-only) | -.002 (.041) | [-.027, .024] | 5 | .085 / .085 | .883 |

**Verdict (pre-stated rule): `PASS (P9_testing.dir reproduced by item-memory alone on B41+B51, null fails): evidence
for an isolated rung, proposed to the main session`.** The prior on this verdict was .72.

Reported:
- C0's .229 is inside the size clause's [.20, .90], near its floor (report-only).
- By fact difficulty, the arms differ for easy facts (.138 against .116) and for hard facts (.072 against .051).
- The two whole-model readings, .254 and .153, both lie within C0's seed spread (.150-.265). Two seeds show no
  detectable leak from the five school days or from prior stability.

## What it means, and what it does not

- **Item memory reproduces the 7-day testing effect on its own, and its null does not.** The harness sees a planted
  effect of .46 at its exact size, and the reversed plant at its sign. So P9_testing.dir is a real test of the merged
  node B41 + B51, and C0 passes it.
- **The effect comes from the retrieval rule.** Updating the retrieved arm as a restudy (N2) removes it entirely
  (-.002).
- **The mechanism's null, as mechanisms.yaml writes it, does not reach this statistic.** This was stated before the
  run, but in the wrong direction: the prior was .90 that N1b would read within .02 of C0. N1b instead reads **.382,
  above C0**. Setting MEM_FAST = 0 removes the 1.2-logit boost at practice as well as at test. Practice recall falls
  from .88 to .71, retrievals are more effortful (exp(R_EFF (1 - p))), and stability grows more. p9_testing never reads
  MEM_DUR. So "MEM_FAST = MEM_DUR = 0" is not a null for the facts paradigm, and any ablation of item-memory read on P9
  through those switches would look like a stronger mechanism, not an absent one. N1_null (stability never written) is
  the null this target needs. This is a harness-level finding (level 2) about the null's definition, for the
  mechanism's owner.
- **What the pass covers.** It covers the stability store (`update_stability`), retrievability and the fast trace, as
  the facts paradigm reads them. It does not test the answer-side weight MEM_DUR on skill items (`attempt()`'s `mem`
  line in B41). No sourced target reads that weight alone. It does not test the multiscale rival, which differs at long
  gaps.
- **The target's standing is still proposed.** The dir clause's fit-band role comes from the 6 Nov reconciliation,
  which is "proposed, not in the decision log". The target-level role is still diagnostic, a "plumbing check". The rung
  is therefore proposed, not recorded. `validation_levels` and subsystems.py's `REPORTED` are not touched here.
  belonging-identity's owner recorded its rung directly; this owner registered the move as a proposal and keeps to that.

## Proposals (for the main session; no decision-log entry is written here)

1. **Decision line (proposed):**

   > Item-memory rig 1 on the merged node B41+B51, target P9_testing (traces/item_memory_rig1/). Floor passes:
   > identity with patterns.p9_testing is bit-exact, a planted .463 reads .456 and the reversed plant -.472. Item-memory
   > alone reads .229 [.208, .250] and its null (no stability written) .009, so the verdict is PASS on
   > P9_testing.dir. Record isolated C2 for item-memory, conditional on the dir clause's fit-band role being adopted.
   > mechanisms.yaml's literal null (MEM_FAST = MEM_DUR = 0) reads .382 on P9 and is not a null for the facts
   > paradigm.

2. **For David (rule structure), only if the main session wants it.** May a rig-1 pass on a clause whose role
   is still a proposed reconciliation, inside a target whose own role is diagnostic, grant an isolated rung?
   belonging-identity's owner treated a provisional row as enough.
3. **For the phase ledger's owner (code).** `targets_judgeable_alone` is computed per block. A mechanism split across
   blocks, as item-memory is across B41 and B51, never shows a judgeable target. `flight_readiness.py` therefore reads
   it as "no isolated test possible" when the merged node has one. The ledger could also list judgeable targets for the
   minimal merge that holds all of a mechanism's units.
4. **For item-memory's owner (level 2).** Write the null as "stability never written and MEM_FAST 0" (N1_null here),
   or make p9_testing's recall read MEM_DUR. Until then, `untested_spread/item-memory.json` and any discrimination
   ablation read on P9 use a null that strengthens the effect.
