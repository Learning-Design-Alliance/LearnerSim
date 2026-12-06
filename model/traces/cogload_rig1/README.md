# Cognitive-load alone: the rig-1 isolation harness (flight 2 blocker, item cognitive-load-rig1)

Started 6 Nov 2026, a blocker-owner agent in an earlier session's branch. PLAYBOOK 1, 4.4, 5d, 5e (rig 1);
PROCESS 23, 26-28, 32, 34, 37, 43. Driver: `cogload_rig1.py` (this folder); outputs `floor.json`, `rig1.json` here.
Simulator seeds: spent only (0-31); no counted seed, no held-out corpus, no real data at all; nothing under the programme's private research folder;
`a separate study` untouched; no pinned file edited (the harness imports world.py and calls its
functions; it changes module constants only inside its own process).

## What the record already said (PROCESS 23)

The Agent tool was not available to this worker, so the repo-memory and data-expert agents could not be asked; the
record was read directly. Flight 2 (flight.yaml) lists "validate cognitive-load alone (rig 1) on phase block B01"
(state: isolated none, harness none). `traces/windtunnel_rig1.md` (4 Nov) found no block holding all of cognitive-load's
units with a target of its own, so carries it as `untested-cognitive-load`; its null's spread
(`traces/untested_spread/cognitive-load.json`, GAMMA_L = GAMMA_R = 0) moved none of flight 1's four proxies. The current
phase ledger (`out/ledger/subsystems-phase.json`) puts its units in **B01** (P3 attempt: response, with effort-state,
known-state, observation-measurement and response; its only target SL1_err is diagnostic), **B48** (P4 attempt:
learning, alone) and **B57** (P6 weekly, alone); B48 and B57 list no target. mechanisms.yaml maps four held-out targets
to it (D1_interactivity, P4_expert, P4_novice, Z3_increase); the whole model fails all four (STATUS.md: P4_novice [sealed]
vs [[sealed], [sealed]], P4_expert **[sealed]** vs [[sealed], [sealed]]). No earlier cognitive-load harness exists (`traces/`, a working note not in this repository, items
ledger). The shape copied is `traces/attribution_rig.md` (schedule mode, a merged block, rules and priors committed
before any run).

## The block and the target

**Block B01 (cognitive-load's unit) + B48 + B57 (merge).** It drives the mechanism's own statements in world.py:
`elements()` (unautomated and automated element counts), the item's extraneous elements, the overload
`max(0, un (-2 if assisted) + .3 n_auto - capacity)`, the response's `-GAMMA_R overload`, the gain's
`exp(-GAMMA_L overload)`, the assisted composite's halved gain on automated components (the redundancy cost) and
`capacity()`. B01's other members (effort-state, known-state, observation-measurement, response) run their own code
with their inputs held, so a pass moves cognitive-load's rung only.

**Boundary inputs, held (schedule mode).**
- Knowledge state (bus), planted: on the unit's two components (science 3 and 4, the hyperedge patterns.p4_assistance
  uses) frac = sigmoid(-0.3 + 1.6 z_i + 0.4 e_ic), z and e from a schedule stream seeded [seed, 7301], independent of
  the world; theta = frac x L0, with the limit frozen at its build value L0 (coupling held).
- Every other state array is restored to its planted value after every attempt and probe, so only theta on the unit
  moves (memory stability and lags, familiarity, chunk discovery, discrimination, counters, value, goals, beliefs). A
  held-state check asserts this at the end of every run; a run that breaks it stops.
- Effort: tau per learner per practice day, and per probe repetition, from world.py's `effort()` on the frozen state
  (its own daily draw). `help_ok=False`: no hints asked, no gaming, careless, harvesting or protest behaviour.
- Practice: 15 days x 4 attempts on the composite unit, assistance randomised 50/50 by learner from the schedule
  stream, as P4's harness does. Day held at 270 (when P4 runs in patterns.py): capacity is held per learner.
- Chunking: no chunk exists at build and discovery state is restored, so the chunked route is never taken (EXT_ALL_ROUTES
  plays no part).
- Statistic: patterns.p4_assistance's: d (pooled SD) of post-probe accuracy (10 non-learning probes), assisted minus
  unassisted, in the bottom (P4_novice) and top (P4_expert) thirds of the pre-probe. N = 1,500 per seed.

**Targets: P4_novice and P4_expert** (targets.yaml; held-out; Tetzlaff et al. 2025; every clause **soft**, fit-band,
under blind grades): P4_novice band **[[sealed], [sealed]]** (low-prior learners learn better with high assistance),
P4_expert band **[[sealed], [sealed]]** (high-prior learners learn better with low assistance). Soft: direction and rough size
only. D1_interactivity (model-coded target) and Z3_increase (band from a richer predictor set than any harness) are not
read here.

## Rules, verdict strings and priors, written before any run (6 Nov 2026)

A smoke run (seed 31, mechanics only: 3.4 s a run, held-state check passed) printed no statistic.

### Instrument checks (`--floor`, out `floor.json`); any failure gives `INSTRUMENT FAILED`

1. **Mirror check.** The world.py statements this harness relies on (the overload, the response term, the gain, the
   composite's halved gain and theta update, the inner-element count, capacity, the extraneous-element line) are found
   verbatim in world.py; if any is missing, `INSTRUMENT FAILED (mirror)`.
2. **Detection floor (planted effect).** World P_k: the null (GAMMA_L = GAMMA_R = 0) with a planted crossover on the
   gain: each assisted learner gains an extra k x G_PRACTICE x rate x (1 - 2 frac) x (1 - frac) on each unit component
   per practice attempt (novices gain, experts lose), k in {0, .25, .5, 1, 2, 4, 8}. Truth per k and key: d on the pooled
   sample of seeds 20-31 (18,000 learners; terciles within seed). Reading: the 10-seed mean over seeds 10-19. **Floor
   passes** if (a) for every k and both keys the reading is within max(2 SE, .02) of its truth (P_0 included: the null's
   own value need not be zero, since the redundancy halving stays on), and (b) for each key the smallest planted shift
   |truth_k - truth_0| that the reading separates from P_0's at 3 SE is at most **.15** (the novice band's lower edge
   sits .2 above zero; at about .09 per seed a 3-SE separation of two 10-seed means needs about .12).
   Priors: floor passes **.75**; (a) holds **.90**.

### Rig 1 (`--rig1`, out `rig1.json`), only if the floor passed

Worlds, seeds 0-9 (N = 1,500, the schedule above):
- **N0 base**: world.py's constants (the candidate is the current form).
- **N1 null**: GAMMA_L = GAMMA_R = 0 (mechanisms.yaml's null_model).
- **N2** GAMMA_R = 0 (the learning route alone), descriptive.
- **N3** GAMMA_L = 0 (the response route alone), descriptive.
- **S1 sensitivity**: planted knowledge shifted up (loc +0.5: more experts), base constants; descriptive.

**Pass rule (soft grading).** `PASSES RIG 1` if N0's 10-seed means lie inside both bands and N1 is outside at least one.
`NULL PASSES: NOT DISCRIMINATING` if N1 is inside both (whatever N0 does). Otherwise
`FAILS RIG 1 (<key> above|below band; ...)`, naming each N0 key out of its band. A key within one between-seed SD of a
band edge is reported as `EDGE` beside the verdict and does not change it. No constant is fitted here.
- What a pass may decide (5e): the block reproduces its own soft targets with the null failing, so cognitive-load's
  isolated rung may move none -> C2 (`isolated: rig1-soft`) and the item to SCREENED. It does not settle the whole
  model's P4 miss, which then sits outside the block (memory, help-seeking and practice routes the schedule holds).
- What a fail means: the mechanism's own form does not produce expertise reversal when everything around it is held;
  the side of the miss goes to triage (PLAYBOOK 1, a fresh-eyes audit of levels 1-4 first), and the mechanism keeps
  flying flagged (`untested-cognitive-load`).

Priors: N0 P4_novice inside **[sealed]** (assistance removes two elements, so an overloaded novice's gain rises by up to
exp([sealed]) = [sealed]); N0 P4_expert inside **[sealed]** (the redundancy cost halves gain only on automated components, whose
remaining gain (1 - theta/L) is small); N0 both inside (PASSES) **[sealed]**; N1 outside at least one **[sealed]**; N2 P4_novice
within .05 of N0's **.70** (the learning route carries the novice effect; the probes are unassisted); N3 P4_novice within
.05 of N1's **.75**.

### Results

(written after the runs, below this line)

**Floor run 1 (17:55 UTC, rules committed in an earlier commit at 17:52 UTC, before it): `INSTRUMENT FAILED`, by criterion (b),
and the planted effect had the wrong sign for novices.** Mirror anchors all found; every reading is within 2 SE (or .02)
of its pooled truth, P_0 included (P_0 truth: novice -.051, expert -.081; read -.015 and -.063). But the planted
crossover read *negative* for novices (k 8: truth -.534): the plant was keyed to the current level, (1 - 2 frac), so a
novice who learned past frac .5 during the unit was harmed by it, and the large-k plant ended up hurting assisted
novices. A design defect of the floor's plant (harness level 2: it did not plant what the rule says, a prior-knowledge
crossover), found by checking the direction, not only the magnitude. Criterion (b) failed on both keys (smallest
separated shift: novice .240, expert .162, limit .15). Kept as `floor-run1.json`.

**Amendment 1 (written before floor run 2; criteria (a) and (b), the k grid and the seeds unchanged).** The planted term
is keyed to the planted prior knowledge: extra = k x G_PRACTICE x rate x (1 - 2 frac0) x (1 - frac), frac0 the planted
frac at the start of the unit, so novices gain and experts lose throughout, as the expertise-reversal estimand says.
Prior that run 2 passes **.65** (novice shifts should now be positive and grow with k; the expert key was already
near the limit at k .25, z -2.8).

**Floor run 2 (18:03 UTC, after amendment 1 was committed in an earlier commit at 17:59 UTC): `INSTRUMENT FAILED`, by criterion
(b) on P4_novice only.** Mirror anchors found; every reading within 2 SE of its truth (readings sit .02-.03 above their
truths on seeds 10-19, about one SE, on both keys and in P_0); the plant now has the right sign on both keys (novice
truths [sealed] to [sealed], rising then saturating above k 1; expert truths [sealed] to [sealed]). P4_expert passes (b): smallest
separated shift [sealed]. P4_novice fails it on the grid: k [sealed] plants a shift of [sealed] and reads z [sealed] against P_0 (just
under 3), and the next point, k .5, plants .192, above the .15 limit. The instrument resolves about .12-.125 (3 x the SE
of a difference of two 10-seed means, .040), so the failure is again the grid's spacing, not the instrument, but the
rule as written fails and is recorded (`floor-run2.json`).

**Amendment 2 (written before floor run 3; criteria, seeds and every other world unchanged).** One planted world is
added, k = 0.3 (expected novice shift about .14, z about 3.4), so criterion (b) tests a shift inside its limit. This is
the second amendment of the floor's grid; both are disclosed, and the deciding quantities are printed (each world's
shift and z). The runs are deterministic per seed, so the other worlds re-run identically. Prior that run 3 passes
**.60**.

Amendment 2 reached the record in an earlier commit (18:14:22 UTC): another session's commit ("Queue: paper batch 2 ...") took
the files this agent had staged; its content is the amendment exactly (FLOOR_K with 0.3, the README paragraph, the
run-2 output).

**Floor run 3 (18:16 UTC, after amendment 2): `FLOOR PASSES`.** Mirror anchors found; every reading within 2 SE of its
truth on both keys (the one-SE upward seed-set offset of run 2 is unchanged); k .3: novice truth .086, read .120, z 3.4
against P_0; smallest separated shift novice .136, expert .082 (limit .15). Output `floor.json` (runs 1-2 kept as
`floor-run1.json`, `floor-run2.json`).

**Rig 1 (18:24 UTC, seeds 0-9, N = 1,500): `FAILS RIG 1 (P4_expert above band)`, with P4_novice at `EDGE`.**

| World | P4_novice (SD) | P4_expert (SD) | theta-gain, assisted minus not: novices / experts | pre-probe accuracy |
|---|---|---|---|---|
| N0 base | **.857 (.075)** | **+.059 (.081)** | +.231 / -.010 | .256 |
| N1 null, GAMMA_L = GAMMA_R = 0 | -.055 (.064) | -.079 (.091) | -.022 / -.033 | .364 |
| N2 GAMMA_R = 0 (learning route alone) | .706 (.064) | +.068 (.108) | +.219 / +.016 | .364 |
| N3 GAMMA_L = 0 (response route alone) | -.022 (.074) | -.055 (.068) | -.023 / -.033 | .256 |
| S1 more experts (loc +.5) | .739 (.091) | -.029 (.072) | +.185 / -.027 | .367 |

Bands: P4_novice [[sealed], [sealed]], P4_expert [[sealed], [sealed]]. (Gain: mean change in frac over the unit, in the pre-probe terciles.)

- **Verdict by the rule:** N1 is outside both bands, so the null fails; N0 is inside the novice band (.857, .043 below its
  top edge, under one SD: `EDGE`) and **above** the expert band (+.059 against a top edge of -.10): `FAILS RIG 1
  (P4_expert above band)`. The mechanism alone produces the novice half of expertise reversal, strongly, and no
  reversal: with everything around it held, assistance still helps (or does not hurt) the top third.
- **Why, from the descriptive worlds.** The novice effect is the learning route: assistance removes two elements from the
  overload, and exp(-GAMMA_L overload) multiplies the gain (N2 keeps .706; N3, the response route alone, reads -.022, the
  null's value). The only term that can make assistance hurt is the redundancy cost (assisted gain halved on automated
  components), and it is too weak to reverse the sign: the top third's assisted-minus-unassisted gain is -.010 in N0
  against -.033 in the null, because overload relief offsets the halving even for the top third (pre-probe accuracy
  on the composite is low, .26, so most of the top third still carries overload on the composite). With more experts
  (S1) the expert d falls to -.029, still above the band. The null's own -.079 is the redundancy cost alone.
- **What it locates.** The whole model's P4_expert miss ([sealed], the wrong sign; STATUS.md) is not only a whole-model
  route: the mechanism's own form gives no expertise reversal when its inputs are held (+.059). Outside the block the
  whole model adds about +.25 more (memory, help and practice routes the schedule holds; the +.5 eta assisted answers
  get in practice feeds item memory there, which this harness freezes). The novice key passes alone at the band's top
  edge (.857 alone against .105 in the whole model), so outside routes pull the novice effect down by about .75.
- Priors against outcomes: floor passes .75 (runs 1-2 failed, run 3 passed after two disclosed amendments); N0 novice
  inside .55 (yes, at the edge); N0 expert inside .30 (no); PASSES .25 (no: a fail); N1 outside at least one .90 (yes,
  both); N2 novice within .05 of N0 .70 (no: .706 vs .857, the response route adds .15 when the learning route is on);
  N3 novice within .05 of N1 .75 (yes, .033).

Cost: about 35 core-minutes on the local cores (three floor runs of 154-176 runs, rig 1 of 50 runs, 3.4 s a run); no
rented machine (the queue never held an hour of work, SETUP section 4), $0 of spend.

### Proposal (for the main session; no decision-log entry written here)

One line: *"cognitive-load fails rig 1 on its own block (B01 unit + B48 + B57, schedule mode, soft P4; floor passes):
P4_novice [sealed] inside [[sealed], [sealed]] at EDGE, P4_expert [sealed] above [[sealed], [sealed]], null -.055/[sealed] outside both, so its
isolated rung stays none and flight 2's 'validate cognitive-load alone' blocker is resolved as a fail: the mechanism keeps
flying flagged (untested-cognitive-load narrows to 'tested alone: no expertise reversal'), and P4_expert goes to triage
with a fresh-eyes level 1-4 audit (PROCESS 28) before any form work (the rival 'extraneous load as task design' or a
stronger redundancy cost)."* The fresh-eyes audit should check first whether the tercile-on-composite pre-probe is the
right reading of "high prior knowledge" here (level 2: experts by a composite probe still carry overload), before the
form is blamed.

### Triage, levels 5-6 (6 Nov 2026, after)

`cogload_triage.py` (this folder; outputs `triage/grid.json`, `triage/saturation.json`; rules and priors in
`out/ledger/prior-cogload-triage-1106.json`, committed before any run). Write-up: `out/audit/cogload-triage-2026-11-06.md`.
Level 5: of 74 settings of cognitive-load's own constants, one qualifies only at the band edge and two grid ends
(P4_expert [sealed], SD [sealed]): a form sign. Level 6: the composite response tops out near [sealed], but zeroing assisted gain
reaches -.626 while zeroing the redundancy multiplier reaches only -.086, so the redundancy cost's reach (a step on
automated components only, relief free), not saturation, prevents a reversal. Two form proposals (F1 graded assistance
cost on gain, F2 support carrying its own load) are written there for rig 0 and a rig-1 rerun; nothing was changed.

### Candidate forms F1 and F2, rig 0 then rig-1 rerun (6 Nov 2026)

`cogload_forms.py` (this folder). Outputs are in `forms/`: `rig0.json`, `rig1.json` and `rig1.log`. A container restart
killed the first rig-1 run; its log is `rig1-killed-run.log`, and the run was repeated in full. Rules and priors are in
`out/ledger/prior-cogload-forms-1106.json`, committed in an earlier commit before any run. The write-up is
`out/audit/cogload-forms-rig1-2026-11-06.md`.

The harness is unchanged and world.py is untouched: each form is an in-memory patched copy of world.py. Each patch is
exactly a no-op at its zero value (N0 .8572 / .0588).
- **F1** (assisted composite gain x (1 - RHO frac), on top of the step) is **SUPPORTED at RHO = 1 only**: P4_novice [sealed]
  ([sealed]), P4_expert [sealed] ([sealed]). RHO = 1 is the grid end and the form's natural bound, and RHO [sealed] gives -.098. The cost
  acts without any load term: the null with the form on reads -.35 / -.27.
- **F2** (support carries KAPPA elements per covered component) is **NOT SUPPORTED**. At KAPPA ≤ 1, P4_novice reads
  [sealed]-[sealed]. At KAPPA 2, P4_expert reads [sealed].

A pass makes F1 a candidate for staging only. Nothing is adopted.
