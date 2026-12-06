# Fresh-eyes audit, levels 1-4: STATE_HL_SHORT 0.3 (effort_state_rig.md)

Auditor: a fresh agent with no part in the work (PROCESS 28), an earlier session's branch, 6 Nov 2026.
Nothing under the programme's private research folder read; `a separate study` untouched; no rig-3 output read.

## What I had already seen before writing the rules below

CLAUDE.md; PLAYBOOK §1 (the level table); `traces/effort_state_rig.md` in full, results included (rig 0's map
.04-.18 / half-life .21-.40, rig 1's table, rig 2's moves); the ledger summaries (first 1,500 characters).
I had not opened world.py, the rig scripts, their JSON outputs, the effort-persistence study, constants.yaml or
code_anchors.yaml. So the priors below are not blind to the reported numbers, only to whether they are reproduced.

## Rules and priors (written before any check below was run)

**Level 1, target.** Rule: CLEAN if (a) the .212 [.153, .265] reading is the registered primary of
a separate study and matches its out/ JSON; (b) the estimand is one the model's day state can be held
to with the grading the target carries (soft: direction and rough size, not a value), the upper-bound nature of timing
stated and its consequence (true phi may be lower) carried into the proposal; (c) the age and selection caveats are
recorded and nothing finer than the soft grade is claimed. DEFECT if the band is mis-copied, is a different statistic
(e.g. not lag-1 primary pairs, not learner-centred), or the rig claims more than the soft grade licenses (e.g. "0.3" as
a value). Prior P(clean) **.70**; most likely defect: the claim strength (over-reading a soft upper-bound target as a
point to round to).

**Level 2, harness.** Rule: CLEAN if (a) the rig-0 linear map is derived from the floor's two worlds as stated and its
linearity is checked by rig 1 (C2 and C1 readings against the map's predictions within seed noise, ~.03); (b) the rig-1
reading calls the effort-persistence estimator itself (not a re-implementation) on pairs built the way the real data's
pairs are; (c) the slice identity check compares every store at every call and the plant is caught; (d) the planting
mirror identity is a real byte comparison, not a re-call of the same function. DEFECT if any of these is a
self-comparison, if the map's assumption (engagement term fixed in R1, additivity) fails by more than seed noise, or if
the weekend rule changes the verdict. Prior P(clean) **.65**.

**Level 3, arithmetic.** Rule: CLEAN if my recomputation of phi band -> half-life band, the candidate's rounding, and
the rig-1 and rig-2 headline numbers from the JSON outputs agree with the trace to its printed precision. Prior
P(clean) **.80**; most likely slip: rounding (phi .1 -> HL .301, quoted .3) or a z denominator.

**Level 4, code.** Rule: CLEAN if the switch at 0 leaves world.py's behaviour unchanged (I re-run a small identity
check: 1 core, under 2 minutes), the half-life is applied per school-day step consistent with STATE_HALF_LIFE's units,
it does not touch ENGAGE or the Friday update, and constants.yaml / code_anchors.yaml carry entries that resolve.
DEFECT on any unit mismatch (calendar vs school days), a leak into engagement, a missing or stale registry entry, or a
non-identity at 0. Prior P(clean) **.70**; most likely defect: a registry entry missing or its source line stale.

## Findings
Checks run (one core; scripts kept in a working copy, not committed): `--identity` re-run at STATE_HL_SHORT 0
and 0.3; `code_anchors.py --check`, `constants_registry.py --check`, `windtunnel_block.py --check`; rig 1's
`read_world` re-run on seed 8000 for C2 and N0, and on seeds 8000-8002 for two extra worlds (STATE_SD 0, engagement
alone; and phi ~0, STATE_HL_SHORT 1e-3); a decomposition of world.py's practice tau on a live world (f1occ switches, 300
learners, 150 school days, seed 0, at STATE_HL_SHORT 0 and 0.3); and one stand-in world read by the estimator (below).
About 20 core-minutes. Real response time entered only through the cleaning mask, as in the rig.

### Level 1, target: the copy is clean; the grading over-reads an upper bound (minor)

- `effort-persistence/out/result.json` primary lag 1: P^c .2123 [.1525, .2650], 29,424 pairs; the floor's M .8592
  and R1 .1108. The rig's TARGET and BAND are these, rounded once. The estimand matches by construction: rig 1 calls
  `ep.residualise` and `ep.read_P` on the same 29,424 primary pairs at the floor's q (.08).
- Defect (claim strength). The study's own ID clause says a "persists" reading bounds effort persistence **from
  above** (fluency, device, room and pacing all push it up). So the band's top edge constrains the model's effort
  carry and its lower edge does not. The rig grades two-sided: the pass rule needs the candidate inside [.153, .265]
  and counts N1 (no day state, .024) "failing" below the band as a null rejected. Under an upper-bound target N1's
  failure is not evidence, and the licensed region is phi below about .18 (a half-life of .4 school days or less),
  phi 0 included, not "phi about .1". The trace's proposal (item 4) says the true phi may be lower still, which is
  right, but records "0.3 reads .205 (pass)" and "both nulls fail" with no one-sided caveat. The candidate value
  is not wrong (it lies in the licensed region); the record overstates what picked it. Age (grades 6-8 against the
  model's 8-11) and teacher-selected days are recorded as ID and do not change this.

### Level 2, harness: one major defect; the map and the slice are clean

- **Clean: rig 0's map in phi.** Linear in the state's carry at fixed variances, as the estimator's form implies
  (C_k and C_0 are both linear in the components' variances, and the iid bias correction is a constant). Rig 1 checks
  it at two points: half-life 1, map .517, read .529; 0.3, map .201, read .205. My phi ~0 world reads .105, .118, .140
  (mean .121) against the map's .122.
- **Defect (record): the engagement bound behind the STATE_SD rival.** Rig 0 put engagement alone at about .36 by
  weighting components by their raw variances. Centring within short strata absorbs most of slow engagement's
  variance, so its effective weight is smaller and its carried share higher. The measured value at STATE_SD 0 (seeds
  8000-8002) is .434, .485, .543, mean **.49**. Rig 1's S1 (.606 at STATE_SD .1) already contradicted the additive
  figure: that model predicts about .37 there. The trace reads S1 as confirming the side. It confirms the side, and it
  refutes the number. The retirement stands and is stronger, since every STATE_SD gives a reading above the band's top.
  "engagement alone reads ~.36" should read "about .49 (measured, 3 seeds)".
- **Clean: slice fidelity and planting.** `--identity` passes at STATE_HL_SHORT 0 and at 0.3: 72 calls, every store
  identical, and the 1% STATE_SD plant mismatches at all 72. `check_plant` compares the hand-copied `plant` with
  `ep.simulate`'s ZERO world as two separate code paths (`np.array_equal`), so it is not a self-comparison. Seed 8000
  re-runs reproduce rig 1's per-seed values exactly (C2 .18563, N0 .79453). Pairing: the same `pair_sets` primary
  lag-1 pairs as the real reading (29,424). The Friday update is tunnel step 1 after step 0, on weekday index mod 5 = 4,
  the same order and day as world.py. Weekend rule: C2 is in band under both rules (.205, .251) and on weekday pairs
  only (.199), so the verdict does not depend on it.
- **Defect (major): the block is not the model's reading.** Rig 1 plants state + engage as the whole day-level part of
  the timing index. The floor's MODEL world, and so .859, did the same. But world.py's practice tau
  (`effort()`) carries other non-fresh, day-varying terms: motive (v8e2_motive / value), goals, identity x yesterday's
  accuracy, and `helpless`, which decays by HELP_DECAY .7 a day. The model's response time also has its own drivers:
  rush(tau), guessing at tau < -1.8, chunk routes, practice speed. On a live world (f1occ switches, 300 learners,
  150 school days, per-learner linear detrend; crude), the rest of tau has within-learner variance .35 times that of
  state + engage and a lag-1 carry of **.74**, unchanged by the switch (.73 at 0, .74 at 0.3). With the switch on,
  the whole non-fresh tau carries .32, against .18 for state + engage. I added an AR(1) stand-in for that rest
  (carry .74, variance .354 x .2925) to C2's block and read it with the same estimator on the same pairs. It reads
  **.348, .345, .364** on seeds 8000-8002 (the block alone: .186, .199, .219), above the band's top of .265. So "C2
  passes rig 1" is a pass for B55+B58 in isolation. It is not evidence that the model with STATE_HL_SHORT 0.3 reads
  in band on this target, and my stand-in says it probably does not. The stand-in is approximate: it ignores the
  correlation between the rest and the block, and RT's nonlinearity in tau. It is enough to say the target has not
  been read on the model. The trace's scope note names B01 and B34 as boundary units that "read state + engage".
  The other terms in that same sum were not named.

### Level 3, arithmetic: clean, with two record nits

- phi -> half-life: .0388 -> .213, .1806 -> .405, centre .1135 -> .319; the rule rounds phi to .1, giving a half-life
  of .301 -> 0.3 (phi .0992). The rig-0 readings (.122 at phi 0, .517 at half-life 1, .201 at 0.3) and the same-weekday
  share (461 of 31,938 = 1.44%) all recompute. Rig 0 counts w on 31,938 pairs before the residualisation mask, against
  29,424 read. This has no effect.
- Rig 1: every cell of the trace's table matches rig1.json to the printed precision (means, seed SDs, mean CIs,
  strata, curve, lag 21).
- Rig 2, recomputed from the six patterns JSONs (f1occ-hc500 and esr2-f1occ500-hl03, seeds 0-2; drift against the
  seed-0 re-run [sealed] on 437 keys): 3 keys with |z| >= 3 (G2_partial, DF1_share_r, T1_dip_share); G2_partial [sealed] to
  [sealed], [sealed] cand SDs inside [sealed]. Nit 1: the trace's "z [sealed]" for G2_partial is shift / pooled SD. The pre-stated z
  (x sqrt(2/3)) is **5.0**, and DF1 is -5.9 and T1 7.0 on that scale. No verdict changes. Nit 2: "the 19 rows already
  out or in the margin for f1 stay where they were": TF_ratio leaves the margin list for cand, so 18 stay.

### Level 4, code: clean

- `phi = 0.5 ** (1 / (STATE_HL_SHORT or STATE_HALF_LIFE))`: at 0.0 this is the old expression exactly (diff of
), so off is byte-identical by construction. Units: one update per `school_day` call, the same unit as
  STATE_HALF_LIFE (school days). The model has no weekends (the harness rule handles them). The 84-day summer gets a
  single step under either value (a property of the base: it carries .93 across summer at half-life 10 and .10 at
  0.3), so rig 3's summer rows may move. ENGAGE's update and its Friday gate are untouched, and they still run after
  the state update. constants.yaml has an entry at line 519 (correct); code_anchors resolve (72 spans); the registry
  has 0 problems; `windtunnel_block --check` puts all 4 tagged statements inside the slice. Nit: a negative value
  would be truthy and give phi > 1. The comment says "when > 0" but nothing enforces it.

## Verdict against the priors

Level 1 defect, minor (prior clean .70); level 2 defect, major (prior clean .65); level 3 clean with record nits
(prior .80); level 4 clean (prior .70).

## Proposed decision (for the main session; the decision log is not written here)

Item effort-state-support stays at BUILT, not CALIBRATED. Before STATE_HL_SHORT can count as meeting the
effort-persistence target:
1. **Read the whole model on the target.** Record world.py's per-learner-day non-fresh practice tau, or better, its
   own response-time index built the way the study builds its index. Map model learners onto the assist2012 weekday
   sequences and read the result with `ep.residualise`/`ep.read_P` on the primary pairs, at 0 and at 0.3. Rules come
   first. Prior that the whole model at 0.3 reads above .265: about .7. If it does, a day-state half-life alone does
   not meet the target, and the persistence of `helpless` (HELP_DECAY .7), goal state and motive at the day scale
   becomes the triage question. That would be a form question for effort's day-level sum, not a parameter fix.
2. Rig 3's sealed runs may still be read for harm on the carried patterns. They cannot license adoption on this
   target until (1) has been done.
3. Record corrections to and the trace: the target is one-sided (phi <= ~.18, phi 0 included); N1 failing below
   the band is not a rejection; engagement alone reads about [sealed] (measured), not [sealed]; G2_partial z is [sealed] by the
   rule's formula; 18, not 19, rows stay in the margin.
