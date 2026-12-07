# Attribution-persistence alone: the rig-1 isolation harness (flight 2 blocker, item attribution-persistence-rig1)

Started 6 Nov 2026, a blocker-owner agent in an earlier session's branch. PLAYBOOK 1, 4.4, 5d, 5e (rig 1);
PROCESS 23, 26-28, 32, 34, 37, 43. Driver: `traces/attribution_rig.py`; outputs `traces/attribution_rig/`. Simulator seeds
are spent seeds only (0-31); no counted seed, no held-out corpus, no real data at all; nothing under the programme's private research folder;
`a separate study` untouched; no pinned file edited (the harness imports world.py and calls its
functions; it changes module constants only inside its own process).

## What the record already said (PROCESS 23)

The Agent tool was not available to this worker, so the repo-memory and data-expert agents could not be asked; the
record was read directly instead. (4 Nov) carries attribution-persistence as `untested-attribution-persistence`
(flight.yaml): "no isolated test possible (no target judgeable on a block holding all its units); the way out is a
sourced target judgeable on its block, or a block merge". `traces/windtunnel_rig1.md` lists it with no block holding all
its units. The current phase ledger (`out/ledger/subsystems-phase.json`) puts its two units in **B02** (P4 attempt:
learning, with goals-behaviour and help-seeking-gaming; one hook `prior_z()`) and **B06** (P5 day close, with
goals-behaviour), each with `targets_judgeable_alone: []`. (chunking) set the return route: an isolated test comes
back only with a firm or soft target, run in schedule mode, not replay. The effort-state rig (`traces/effort_state_rig.md`) is the shape copied here: a merged block (B55+B58) in schedule mode, rules and priors
committed before any run. No earlier attribution harness exists (`traces/`, a working note not in this repository, items ledger: none).

## The block and the target

**Block B02+B06 (merge).** It holds both of attribution-persistence's units: `attribute()` (world.py, called from
`attempt()` on own, short, non-gamed attempts: the ability / effort / external softmax and its consequences on beta,
PAV goal, helplessness, `last_attr`, `err_run`) and the day-close quit rule (`school_day`'s slot loop: a failed
attempt stops the day's practice with `quit_chance()`; `quit_days`, `prac_days`). The merge adds goals-behaviour's P4/P5
units and help-seeking-gaming's P4 unit; their state is read, not driven (goal state as built, weekly updates never
run), so a pass moves attribution-persistence's rung only.

**Boundary inputs, held (schedule mode).** The attempt stream is scripted: per learner a fixed success probability
p_i = sigmoid(0.6 + 0.8 z_i), z_i ~ N(0, 1) drawn from a schedule stream independent of the world (seeded from the
world seed + 7101), so outcomes do **not** depend on mindset, effort or helplessness; per school day a maths practice
count of 2 + Poisson(1.5) attempts, every attempt attributed (own, short, non-gamed); `conf` = sigmoid(beta) as
`attempt()` passes it; p passed as the attempt's p_i. 360 school days, maths only (the statistic is maths). Learner traits
(mindset, style, conscientiousness pi, class error climate, goal state, beta at build) are drawn by `world.build(seed)`.
Weekly updates (self-concept, value, goals), lessons, forgetting and the rest of school_day never run. The only harness
re-implementation is the slot loop of school_day (order: attempt outcome, `attribute()`, quit draw on the failed,
`quit_days += stopped`, `prac_days += count > 0`, `helpless *= HELP_DECAY` at day close); the mechanism's own code is
world.py's `attribute()` and `quit_chance()`, called directly.

**Target: AT3_quit** (targets.yaml; held-out; both clauses **soft** under blind grades): r(mindset, share of
maths practice days ended by quitting after an error), band **[-0.40, -0.10]**, Burnette et al. 2013 (helpless-oriented
strategies r -.238 [-.293, -.182]). Soft: direction and rough size only. The whole model reads -.161 (SD .024,
out/harm-reference.json), where mindset also reaches the outcome stream through effort; here that route is cut, so this
asks whether the attribution unit alone produces the pattern.
**Report-only:** AT1_d (its size clause is hazy, report-only under) and the day-quit share; AT3_beta is not read
(beta is the self-concept block's state, not this block's).

## Rules, verdict strings and priors, written before any run (6 Nov 2026)

### Instrument checks (`--floor`, out `attribution_rig/floor.json`); any failure gives `INSTRUMENT FAILED`

1. **Mirror check.** The source of world.py's slot-loop statements this harness mirrors (the quit draw, `quit_days`,
   `prac_days`, the `HELP_DECAY` line) and `attribute()`'s `attribute(w, idx[own], ...)` call site are found verbatim in
   world.py; if any anchor is missing, `INSTRUMENT FAILED (mirror)`.
2. **Detection floor (planted effect).** World P_k: the no_attribution null (consolidate.py: AB_BETA, AB_PAV, HELP_TAU,
   EFF_TAU, EXT_VAL, Q_RUN, Q_AB = 0) with a planted term k x mindset added to the quit logit (a wrapper around
   `quit_chance`), k in {0, -0.15, -0.3, -0.6}. Truth for each k: the pooled r over seeds 20-31 (18,000 learners).
   Reading: the 10-seed mean over seeds 10-19 (N = 1,500 each). **Floor passes** if (a) for every k the 10-seed mean is
   within max(2 SE, .01) of its truth, (b) P_0's mean is within 2 SE of 0, and (c) the smallest planted |truth| that the
   10-seed mean separates from P_0 at 3 SE is at most .05 (a tenth of the band's width is .03; the band's top edge sits
   .10 from zero, so the instrument must see effects well inside that distance).
   Priors: floor passes **.85**; P_0 reads zero **.95**.

### Rig 1 (`--rig1`, out `attribution_rig/rig1.json`), only if the floor passed

Worlds, seeds 0-9 (N = 1,500, 360 school days, the schedule above):
- **N0 base**: world.py's constants (the candidate is the current form).
- **N1 null**: no_attribution (consolidate.py's set, as in out/discrimination.json).
- **N2** MS_W = 0 (mindset never enters the attribution), descriptive.
- **R1 rival error-run-quitting** (K50): Q_AB = 0, Q_RUN kept, attribution consequences kept; descriptive (it says
  which quit term carries the mindset link here).
- **S1 sensitivity**: p_i = sigmoid(1.2 + 0.8 z_i) (an easier stream, fewer errors), base constants; descriptive.

**Pass rule (soft grading).** `PASSES RIG 1` if N0's 10-seed mean AT3_quit lies inside [[sealed], [sealed]] and N1's lies
outside it. `FAILS RIG 1 (above band: too weak alone)` if N0's mean is above -0.10 with N1 outside;
`FAILS RIG 1 (below band)` if below -0.40; `NULL PASSES: NOT DISCRIMINATING` if N1 is inside the band (whatever N0
does). An N0 mean within one between-seed SE of an edge is reported as `EDGE` beside the verdict and does not change it.
Soft: a pass says direction and rough size, nothing finer; no constant is fitted here.
- What a pass may decide (5e): the block reproduces its own soft target with the null failing, so
  attribution-persistence's isolated rung may move C0 -> C2 (`isolated: rig1-soft`) and the item to SCREENED. It does
  not settle P8_pre_post, AT4 or AT5, which sit outside this block.
- What a fail means: the whole-model AT3 pass leans on routes outside the block (mindset -> effort -> outcomes); the side
  of the miss goes to triage (PLAYBOOK 1, a fresh-eyes audit of levels 1-4 first), and the mechanism keeps flying flagged.

Priors: N0 inside the band **.45** (the whole model reads -.161 with the effort route added; without it the attribution
route alone, through Q_AB and an ability-attribution share that MS_W .6 shifts, may be weaker than -.10); N1 outside
**.95**; N2 reads within .03 of zero **.80**; R1 reads within .03 of zero **.85**.

### Results

(written after the runs, below this line)

**Floor run 1 (17:20 UTC, rules committed in an earlier commit at 17:17 UTC, before it): `INSTRUMENT FAILED`, by criterion (c)
only.** Mirror anchors all found; P_0 reads -.009 (SE .011) against a truth of .004, inside 2 SE; every planted world reads
within 2 SE of its truth (k -.15: truth -.135, read -.146; k -.3: -.265 / -.279; k -.6: -.455 / -.467), and each is
separated from P_0 at z 9.5 or more. But the smallest planted |truth| was .135, so (c) ("the smallest planted effect
separated at 3 SE is at most .05") could not be met: the rule planted nothing at or below .05. The failure is a design
defect of the floor (its k grid), not of the instrument, but the rule as written fails and is recorded as such
(`attribution_rig/floor-run1.json`). Seed SE is about .010, so a 3-SE separation implies about .04.

**Amendment 1 (written before floor run 2; criteria unchanged).** Two planted worlds are added to the grid, k = -0.03
and -0.05 (expected truths about .03 and .045); criteria (a)-(c) are unchanged, P_0 and the other worlds are re-run as
before (same seeds). Prior that run 2 passes **.70** (the k -.05 world should sit near a 3-SE separation; k -.03 below
it).

**Floor run 2 (17:27 UTC, after amendment 1 was committed in an earlier commit at 17:22 UTC): `FLOOR PASSES`.** Mirror anchors
found; P_0 -.009 (SE .011), truth .004; k -.03: truth -.021, read -.036 (z vs P_0 1.8); k -.05: truth -.039, read -.058
(z 3.4); larger k as in run 1. Smallest separated truth .039 (<= .05). Every reading is within 2 SE of its truth, but
every planted world reads .010-.019 more negative than its truth on seeds 10-19 (P_0 included, -.013 from its truth):
a seed-set offset of about one SE, in the negative direction. Recorded because it matters at the band's top edge (below).
Output `attribution_rig/floor.json` (run 1 kept as `floor-run1.json`).

**Rig 1 (17:34 UTC, seeds 0-9, N = 1,500, 360 school days): `PASSES RIG 1` with `EDGE`.**

| World | AT3_quit mean (between-seed SD) | AT1_d (report-only) | quit-day share | failures put to ability |
|---|---|---|---|---|
| N0 base | **-.107 (.018)** | .704 | .113 | .275 |
| N1 no_attribution (null) | -.006 (.015) | 1.397 | .028 | .207 |
| N2 MS_W = 0 | -.010 (.019) | .910 | .111 | .256 |
| R1 Q_AB = 0 (error-run rival) | -.009 (.021) | .694 | .088 | .278 |
| S1 easier stream | -.111 (.021) | .768 | .064 | .282 |

- Verdict by the rule: N0 inside [-.40, -.10] and N1 outside, so **PASSES RIG 1**; N0 sits .007 inside the top edge,
  under one between-seed SD (.018), so **EDGE**. With the floor's one-SE negative offset on another seed set, the pass is
  not robust: the attribution route alone gives about -.10, at the weak end of the soft band; the whole model's -.161
  draws the rest from routes outside this block (mindset -> effort -> outcomes, which the schedule holds). The rule's
  soft grading licenses direction and rough size only, and the direction holds.
- Descriptive (priors .80 and .85, both met): the whole in-block link runs mindset -> MS_W -> ability attributions ->
  Q_AB -> quitting. With MS_W = 0 or Q_AB = 0 it vanishes; error runs alone (K50 rival) carry no mindset link when
  outcomes are held. So inside the block the two rivals are separable (R1 reads zero, N0 does not); outside it, with
  outcomes endogenous, they are not yet tested.
- S1: an easier stream (fewer errors, quit share .064) leaves the correlation where it is (-.111).
- AT1_d (report-only, hazy size clause): [sealed] in the block; the null raises it to [sealed] (with the consequences off, beta is
  not lowered by ability attributions, so confidence and the stable-cause term grow). Not a verdict.
- Priors against outcomes: floor passes .85 (run 1 failed on the grid, run 2 passed); N0 inside .45 (inside, at the
  edge); N1 outside .95 (yes); N2 and R1 near zero .80/.85 (yes).

Cost: about 10 core-minutes on the local cores for the floor (two runs) and rig 1; no rented machine (the queue never held
an hour of work, SETUP section 4), $0 of spend.

### Proposal (for the main session; no decision-log entry written here)

One line: *"attribution-persistence passes rig 1 on block B02+B06 (schedule mode, soft AT3_quit, [sealed] vs top edge
-.10, EDGE; null -.006): its isolated rung may move C0 -> C2 soft-at-edge and flight 2's 'validate attribution-
persistence alone' blocker is met with the edge disclosed; untested-attribution-persistence's flag can narrow to the
outside-block routes (P8_pre_post, AT4, AT5)."* Before mechanisms.yaml's `isolated` field moves, a fresh-eyes audit of
levels 1-4 (PROCESS 28) is due, which would also re-read seeds 0-9 against a P_0 on those seeds to size the offset at the
edge. P8_pre_post's miss is not touched by this rig.
