# Rig 1 wind tunnel: belonging-identity alone

Written 6 Nov 2026 (claude/unspecified, owner of the flight-2 blocker "validate belonging-identity alone (rig 1): build
an isolation harness"; PROCESS 37, 43). **Rules, verdict strings and priors below are committed before any run of the
harness is read.** Driver: `belonging_rig1.py` (this folder). Spent simulator seeds only (0-3 here; never a counted
seed). No corpus is read, nothing private is touched, no pinned file is edited (the harness wraps world.py
and patterns.py functions at run time and compiles world.py's own `weekly_belonging()` source; it copies no formula).

## What was asked

Flight 2 ("retention-weeks") does not hold belonging fixed, so belonging-identity is in its cone and needs an isolated
rung of C2 or above (hop criterion b) or a flag. Its `validation_levels` were `isolated: none, subsystem: none,
integrated: C0` and `isolation.harness: none`; the phase ledger lists its three units (B33 P2 set-up, B46 P4 attempt,
B56 P6 weekly) each with `targets_judgeable_alone: []`.

## What the repository already held (PROCESS 23)

The brief asked for the repo-memory and data-expert agents; this session had no agent-launch tool, so the check was
done by search (recorded as a limit): no earlier belonging harness or trace exists (`traces/`, a working note not in this repository, a working note not in this repository
searched for `belonging`, `B56`, `weekly_belonging`). The shape is copied from `windtunnel_block.py` (replay tunnels,
byte identity, a planted 1.01 perturbation that must be detected, a null world) and its B48 rule
(`traces/windtunnel_B48.md`: the target computed by the harness's own function on a world where only the block's
store moves). No data question arises: the boundary inputs come from the simulator.

## The block, and a finding before any run

- **Code** (code_anchors.yaml; mechanisms.yaml `current_form`): `belonging()` (affordance x sigmoid(appraisal)),
  `bel_logit()`, and `weekly_belonging()` (appraisal, identity, teacher support, agentic engagement).
- **All three units are one stateless function plus one weekly update.** B33 is `w.ident = bel_logit(w)` at set-up;
  B46 is `belonging()`/`bel_logit()` read inside the attempt (protest, skipping); B56 is `weekly_belonging()`. Every
  `belonging()` evaluation is a function of the store `app_state` (written only by `weekly_belonging()`) and of
  set-up constants (afford, cls, app_trait). So a tunnel holding `weekly_belonging()`'s stores holds every unit, and
  its identity check is run on **every** `belonging()` evaluation of the live world, tallied by phase.
- **Stores:** app_state, ident, tsup, ae, help_recv_year, help_given_year, weekly_ae. **Reset inputs** (written by the
  attempt all week, read and zeroed by the block): help_recv, help_given. **Boundary inputs:** z (class-relative
  weekly standing, from `weekly_beliefs()`), friends, help_given/help_recv, goal_trait/goal_state, warmth, cls,
  afford, app_trait, stereo, the random stream.
- **Side finding (for the owner of subsystems.py / code_anchors.yaml):** the anchored span for `weekly_belonging`
  runs from `w.ident += ...` to `w.help_recv_year += ...`, so the appraisal update itself (`target = ...`,
  `w.app_state += RHO_APP * (target - w.app_state)`, world.py 2290-2291 today), the very equation mechanisms.yaml's
  certainty record states, is in no unit of the phase ledger, nor are the tsup/ae (agency) lines. This harness holds
  the whole function.

## The test

Two kinds of live run, each patterns.py's own main on a spent seed with probes that only read and copy:

1. **base** (world.py's constants). Tunnels: `identity` (world.py's constants), `perturbed` (RHO_APP x 1.01).
2. **source**: the boundary-input world for the isolation test. In the live run the block is **frozen**
   (RHO_APP = RHO_ID = RHO_TS = 0: belonging, identity and teacher support stay at their set-up values) and
   belonging's achievement-facing consumers are **cut** (IDC = BEL_SKIP = PROT_K = 0), so knowledge, standing,
   friends, help and goals carry no trace of belonging having moved: the rest of the model is held where the block
   cannot reach it (flight 1 held belonging at a learner-level value for the same reason). Tunnels riding the live
   world, each on its own stores and one shared stream of its own (common random numbers): `identity_source` (the
   source's constants; must reproduce the frozen live block), `perturbed_source` (RHO_ID 0.01), `alone` (world.py's
   constants: the block alone), `null` (RHO_APP = 0: the appraisal never moves), `standing_only` (BS_TEACH = BS_PEER
   = BS_STEREO = 0; the rival "belonging is standing in class", report only), `planted_up` (BS_REC x 2) and
   `planted_zero` (BS_REC = BS_STEREO = 0) for the floor.

**Target: B1_test**, r(latent maths belonging, end-of-run maths test) as `patterns.v5d_end` computes it, with the
tunnel's belonging in place of the live one and the live run's own post test. Band [0.05, 0.30] (targets.yaml; dir
clause firm and an acceptance test, size clause soft, a fit band). The row is held-out, off-age (secondary sources,
STAGED_OFF_AGE_2 disclosed transfer) and **provisional**: a pass here decides only the rig-1 question, can the
block alone produce its target with everything around it held, and counts toward no criterion (d) pass.

### Rule F: detection floor (run first, on seed 3, N = 1,500; read before any seed 0-2 output)

FLOOR PASS when all hold on the seed-3 source run: (1) `identity_source` reproduces the frozen live block at every
weekly call and `perturbed_source` is detected; (2) r(planted_up) - r(alone) > 2.8 SE and (3) r(alone) -
r(planted_zero) > 2.8 SE, each a paired difference on one world with its SE from 500 resamples of classes (the unit
the world assigns learners to). Otherwise **FLOOR FAIL (blind)**: the seed 0-2 outputs are not read, the harness is
fixed and the floor rerun. (Planting BS_REC moves the only standing-to-belonging path; a statistic that does not move
with it in the right direction cannot see the block.)

### Rule 1: the rig-1 verdict (seeds 0-2, N = 1,500; one base and one source run per seed)

PASS when all hold:
1. byte identity: on every base seed, `identity` reproduces every store at every weekly call (exact equality), every
   `belonging()` evaluation of the live world in every phase (P2 set-up, P4 attempt, P6 weekly) equals the one from
   the tunnel's store, and the set-up identity equals the block's `bel_logit` of the set-up stores; on every source
   seed `identity_source` reproduces the frozen block;
2. the planted perturbation (RHO_APP x 1.01 on base, RHO_ID 0.01 on source) is detected on every seed;
[sealed] block-alone B1_test, mean over seeds 0-2, inside [[sealed], [sealed]];
[sealed] the null world (RHO_APP = 0) gives a seed-mean B1_test outside [[sealed], [sealed]].

Verdict strings (exactly these): **PASS**; **FAIL** (3 fails, 4 holds); **FAIL (null passes)** (4 fails: the target
cannot see the block); **HARNESS FAIL (identity)** (1 fails: no verdict on the mechanism; the harness is fixed and
rerun on the same spent seeds); **HARNESS FAIL (blind identity check)** (2 fails).

On PASS: belonging-identity `validation_levels.isolated` becomes **C2** (verified alone: byte identity in every phase,
its own target reproduced alone, its null fails; not C3, since no constant was fitted by a pre-stated rule), recorded
in subsystems.py `REPORTED`, which clears flight 2's hop criterion (b) item for it. On FAIL or FAIL (null passes): no
rung; the item moves to triage (a FAIL here is a form-or-parameter question only after a fresh-eyes level 1-4 audit,
PROCESS 28), and flight 2 may carry it as a flagged uncertainty `untested-belonging-identity`, as did.

Report only (never decides): `standing_only`, `planted_up`, `planted_zero` means; the integrated B1_test on the base
and the source runs; outside-write counts (expected 0: the only outside writers, build() and to_middle_school(), run
before the tunnels exist or only in adolescence runs).

### Priors (written before any run)

- P(FLOOR PASS) = .85 (the planted steps double and remove the only standing path; the risk is weekly standing too
  noisy at the class grain for a 2.8 SE step).
- P(identity holds on every seed) = .85 (the risk is a harness bug, fixed and rerun, not a model finding).
- P(B1_alone in band) = .65. Reasoning from the code only: the appraisal state tracks .5 tsup + .3 peer + .3 z
  - .5 stereo low at RHO_APP .15 a week, against a trait of SD .8; the persistent part of within-class standing gives
  a logit correlation of roughly .25-.3 with standing, attenuated by the class affordance multiplier and by
  within-class versus absolute achievement, so about .1-.2; the main risk is falling below .05.
- P(null outside band) = .95 (frozen appraisal is the set-up trait, independent of knowledge, with consumers cut).
- **P(PASS) = .55**; P(FAIL) = .30; P(FAIL (null passes)) = .05; P(harness fail) = .10.

No integrated B1_test value was read for this prior (the base-run value is computed by the same runs and is report-only).

## Cost

Seven patterns.py runs at N = 1,500 (floor seed 3: one source run; seeds 0-2: one base and one source each), about
10-15 minutes each on one core with the probes. Submitted to the shared pool (`rent.py submit`, `jobs.txt`). Smoke tests before this commit
(seed 0, N = 500, local; mechanics only, no B1 value printed or read): both kinds ran (about 10 minutes each); identity
and identity_source reproduced every store at all 72 weekly calls, every belonging() read (about 13,000 in the attempt
phase, 144 weekly) matched, the set-up identity matched, both perturbations were detected from the first call, no
outside writes; and the instrumented base run's patterns statistics equal out/reference-n500-seed0.json on all 369
shared statistics (the probes do not change the run).

## Result

(Written after the runs, below this line.)

Runs: the shared pool, one `s-8vcpu-16gb` worker (wm-pool-11061740-0, sfo3), all seven jobs side by side, about 12
minutes each. Pool run 1 (in an earlier commit) lost all seven at the final write (a fresh clone has no `out/`; fixed in
); nothing was read from it, and the same spent seeds were rerun. Outputs: `out/{base,source}-seed{0,1,2}.json`,
`out/source-seed3.json` (floor), each with its `.patterns.json`; aggregate `out/rig1.json` (`--report`).

**Floor (seed 3, read first): FLOOR PASS.** identity_source reproduced the frozen block at all 72 weekly calls;
perturbed_source detected from the first call. r(planted_up) - r(alone) = +.152 (SE .006, 27 SE); r(alone) -
r(planted_zero) = +.238 (SE .012, 20 SE). Prior .85.

**Rig 1 (seeds 0-2, N = 1,500): PASS, at the band's top edge.**
1. Byte identity held on every seed: `identity` reproduced every store at all 72 weekly calls on each base seed (0
   mismatches); every `belonging()` read of the live world matched the tunnel's (P4 attempt and P6 weekly phases, plus
   the harness's own read); the set-up identity equalled the block's `bel_logit` of the set-up stores; `identity_source`
   reproduced the frozen block on every source seed. No outside writes to any store.
2. Perturbation detected on every seed (RHO_APP x 1.01 on base; RHO_ID .01 on source), from the first call.
[sealed] Block-alone B1_test [sealed], [sealed], [sealed] (mean **[sealed]**), inside [[sealed], [sealed]].
4. Null (RHO_APP = 0) .013, .033, .013 (mean **.020**), outside.

Report only: standing_only (the rival "belonging is standing in class") .232; planted_up .441; planted_zero .045; the
source run's integrated B1_test equals the null tunnel's exactly (as it must: the frozen live block is the null).
**Integrated B1_test on base: [sealed], [sealed], [sealed] (mean [sealed]), above the band's top ([sealed]).** The block alone sits inside
the band and the whole model sits above it, so the excess (about .07) comes from outside the block: belonging's
consumers (skipping, protest, identity-congruent effort, the goal pull, teacher support -> value) feeding belonging
back into achievement. This is a finding for triage (a level 1-4 audit first: the row is provisional and off-age, and
the harness statistic is latent belonging against a test, for which the source gives .12 [.06, .19]), not a verdict
of this rig.

**Edge.** .287 is .013 below the top; the target's per-seed SD (targets.yaml mc_se, 25 base re-runs) is .024, so this
is an edge pass in PLAYBOOK §1's sense (within one SE of a band edge), and the between-seed spread here is .004. The
registered rule has no margin clause, so the verdict stands as PASS; the edge is disclosed wherever the rung is used.

Recorded: belonging-identity `validation_levels.isolated` **C2** (subsystems.py `REPORTED`, written by `--write-yaml`;
`isolation.harness: exists`). The row is provisional: this counts toward no criterion (d) pass. Prior P(PASS)
.55, so surprise about 0.86 bits.


## Triage after (7 Nov 2026)

The blind band re-derivation put B1_test at [[sealed], [sealed]], so the block's [sealed] misses. Levels 5-6 were triaged in
`triage/` (`belonging_triage.py`; rules and prior `out/ledger/prior-belonging-triage-1107.json`, committed before any
run; write-up `out/audit/belonging-triage-2026-11-07.md`). The grid has 403 settings of the block's own constants. All
of them ride one source run per spent seed (0-9), and the identity check reproduces this rig to 1e-17. **PARAMETER FIX
(screen only): BS_REC [sealed] -> [sealed]**, giving block-alone B1_test [sealed] (SD [sealed]), null [sealed], with no fed statistic leaving
its band. 24 settings are clean, all but two at BS_REC .10-.20. Not adopted: the full model (rig 3) decides, with an
independent check.
