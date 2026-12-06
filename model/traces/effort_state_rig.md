# Effort-state persistence candidate through the rig gates (item effort-state-support)

Started 6 Nov 2026 (Denver date 5 Nov evening), worker in an earlier session's branch. PLAYBOOK 1, 5d, 5e;
PROCESS 34-40. Driver: `traces/effort_state_rig.py` (rigs 0 and 1); rig 2 below. Spent seeds only; no held-out corpus;
nothing under the programme's private research folder; `a separate study` untouched.

## The miss and the candidate

a separate study (assist2012, grades 6-8): next-day carry-over of a learner-centred, item-relative
timing index, P^c lag 1 = **.212 [.153, .265]**; the model, read by the same estimator on the same pairs (the binding
floor's MODEL world), **.859**. The target is **soft and ID** (timing bounds effort persistence from above; older than
the model's ages; teacher-selected days). It may set the direction and rough size of a change, never a constant to the
third decimal. The model's day-level effort is state (STATE_SD .45, half-life STATE_HALF_LIFE 10 school days) plus
weekly engagement (ENGAGE_SD .30, half-life 8 weeks).

Candidate: **a short day-state half-life**, behind the switch `STATE_HL_SHORT` (world.py; 0 = off, byte-identical,
checked: 200 learners, 150 school days, seed 0, the hash of theta, state, engage, value, one test and the stream state
equal before and after the edit). Engagement is not touched (it stays unsourced; the week-scale question is quop-l2's).
Rival carried from: **a smaller STATE_SD** at half-life 10.

Levels 1-4 first (PLAYBOOK 1): target (soft, ID; recorded by), harness (the reading IS the effort-persistence
estimator on its own pairs, so the estimand is the same by construction; the only harness choice the model needs and
the data do not is **what a weekend date reads**, since the model has no weekends: the floor gave it Friday's state;
reported both ways below), arithmetic (rig 0), code (the switch's byte identity above; the rig-1 slice's replay
identity below). A fresh-eyes audit of levels 1-4 by an agent with no part in the work (PROCESS 28) has not been done;
it is required before any move to CALIBRATED or a registration and is listed in the proposal.

## Rules and priors, written before any step below was run (6 Nov 2026; committed 02:59 UTC in an earlier commit, an auto-commit, before the first run at 03:00 UTC)

### Rig 0 (arithmetic; `--rig0`, out `effort_state_rig/rig0.json`)

From the structure only (ids, dates; no response time): the share w of primary lag-1 pairs whose two dates fall on one
model weekday under the Friday rule (Fri-Sat, Sat-Sun pairs), whose state carry is 1 whatever the half-life. Then the
lag-1 reading is mapped linearly on the state's lag-1 carry c(phi) = w + (1 - w) phi, through the floor's two recorded
worlds: R1 (state iid per date, engagement kept: c = 0, .111) and MODEL (phi = .5^(1/10): .859). That gives the phi
(and half-life) range the band [.153, .265] maps to, and the reading at half-life 1 (phi .5).
- **May decide:** an unreachable band. The half-life candidate retires here only if no phi in [0, .933] maps into the
  band. The STATE_SD rival retires here if the reading at STATE_SD = 0 (engagement alone, its carried share taken from
  R1: R1 x 1.1 x .2925 / .09, all the floor's own numbers) is above the band's top, since the reading rises with
  STATE_SD at half-life 10 (an approximation: additivity of the two parts; checked at rig 1 by world S1, descriptive).
- **Candidate value for rig 1, fixed by rule now:** phi at the target centre from the map, rounded to one significant
  figure, as a half-life `STATE_HL_SHORT = log .5 / log phi` rounded to one decimal; and own value, half-life 1.
  Two candidates, no more. If the rule gives 1, one candidate.
- Priors: P(half-life band reachable at rig 0) **.95**; P(the map puts half-life 1 above the band) **.75** (I sketched
  the arithmetic while writing this rule, so this prior is not blind to the direction); P(STATE_SD alone unreachable)
  **.75**.

### Rig 1 (wind tunnel, schedule mode; `--identity`, `--check-plant`, `--rig1`, out `effort_state_rig/rig1.json`)

Block **B55+B58** (`windtunnel_block.SCHEDULE_BLOCKS`): school_day's day-close state update and the Friday engagement
update, compiled from world.py (anchors resolve: `windtunnel_block.py --check`; the 4 tagged statements of the two
units all lie inside the slice). Effort-state's other units (B01 response, B34 domain set-up) are boundary: they read
state + engage, and the reading here is of that sum, as the floor's MODEL world was. So a pass moves the persistence
part only, not the whole mechanism.

Instrument checks (all must hold, or the verdict is INSTRUMENT FAILED):
1. replay identity: on a live world (200 learners, seed 0, 60 school days) the slice on its own stores, with the live
   stream copied, matches world.py at every call, and a planted STATE_SD x 1.01 is detected;
2. the planting mirror (`plant`) is byte-identical to `effort_persistence.simulate`'s ZERO world on seed 6000;
3. the base world (N0, the block at world.py's constants) reads lag-1 P^c within .03 of the floor's M (.859), mean of
   10 seeds (the floor's MODEL world was a hand-written AR stand-in; this checks the block against it).

Worlds (10 seeds each, 8000-8009; q = the floor's .08; the floor's nuisance structure; the estimator's primary pairs):
N0 base (null: the current form), N1 off (null: STATE_SD = ENGAGE_SD = 0, no day state), C1 half-life 1, C2 the rig-0
value, S1 STATE_SD .1 at half-life 10 (descriptive check of rig 0's bound), and C1, C2 with weekend dates taking
Monday's state (sensitivity). Reported for every world, by the strata the estimator treats separately (PROCESS 40):
school-hours and home strata, pairs of two weekdays and pairs touching a weekend; and lag 21 and the curve at 2, 3, 5,
8, 14 days (descriptive; the real lag-19-23 reading failed its floor and is not a target).

**Pass rule (soft grading):** a candidate PASSES rig 1 if its 10-seed mean lag-1 P^c lies inside the target's 95%
interval [.153, .265], with both nulls outside it. Soft: the pass says the direction and rough size are right, nothing
finer; no value is fitted beyond the rule's rounding. Below the band or above it: FAIL, stated with its side. If both
candidates pass, rig 2 takes the one nearer .212; if only one, that one; if none, the candidate does not go to rig 2 and
the side of the miss goes to triage.
- Priors: instrument checks pass **.85**; C1 (half-life 1) passes **.15**; C2 passes **.60**; both nulls fail **.97**.

### Rig 2 (scale model): rules written after rig 1, before any rig-2 run (below).

### Rig 2 (scale model), written after rig 1 and before any rig-2 run (6 Nov 2026, 03:08 UTC)

Rig 1 put C2 (STATE_HL_SHORT 0.3) in band (results below), so C2 goes on; C1 does not.

**Precheck (PROCESS 34 (1)) first:** `precheck.py --candidate "<f1occ switches>,STATE_HL_SHORT=0.3" --rows
out/flight1-gated-rows.json --spec score_flight1 --seeds 0,1,2` (logged). A SKIP or BASE-FAIL is recorded, and the runs
are then screens of what moves, not a GO pass (they cannot be a GO pass at N = 500 anyway: GO is rig 3's).

**Arms** (N = 500, spent seeds 0, 1, 2, one core, `effort_state_rig/run2.sh`): **f1** = flight 1's attempt-2 candidate
(f1occ: a working note not in this repository's S switches + V8E2_PSI 0 + its harness flags H), re-run on today's code; **cand** = f1 +
STATE_HL_SHORT 0.3. Six runs, under the 40-run line, so local (PROCESS 35). The 5 Nov runs of f1 at N = 500
(f1occ-hc500, seeds 0-2) are read only as a code-drift check.

**Reported** (`traces/effort_state_rig2.py`, out `effort_state_rig/rig2.json`): every flight-1 gated row (its
calibration rows that come from patterns.py, and its counted held-out rows, with score_flight1's bands): mean and
between-seed SD per arm, in band or not, margin (at least one between-seed SD inside every finite edge), the
shift in pooled SDs, and whether the statistic is safe at N = 500 (out/WINDTUNNEL.md). Every statistic that moves by
|z| >= 3 (z = shift / (pooled SD x sqrt(2/3))), by target role (tuned, held-out, diagnostic). Strata (PROCESS 40): the
estimator's own strata are rig 1's (setting; weekday and weekend pairs); for the simulator rows the moves are grouped by
where the day state enters (practice attempts: effort(); rich tasks; test sittings: test_score's tau).

**Rule (screen only):**
- **Retires at rig 2** if a gated row that is safe at N = 500 and in band for f1 is out of band for cand by more than one
  between-seed SD (clearly worse on a safe statistic).
- **Passes to rig 3** otherwise. A gated row that leaves its band, or falls inside the margin, without meeting the
  retire bar (unsafe at N = 500, or out by less than one SD) is named for rig 3 to decide at full size, with harm on
  every carried pattern; nothing is adopted here and no default changes.
- Held-out rows are read, never targeted: no constant is changed in response to them.
- Priors: P(no gated row leaves its band) **.60**; P(retires at rig 2) **.15**; P(at least one held-out statistic moves
  by |z| >= 3) **[sealed]**; P(P8_pre_post_dis moves by |z| >= 3) **[sealed]**.

## Results

### Rig 0 (`effort_state_rig/rig0.json`; 1 minute, no simulated learner)

- Pairs: 1.4% of the primary lag-1 pairs (2.7% of all lag-1 pairs) fall on one model weekday under the Friday rule, so
  the weekend harness choice barely touches the primary reading's arithmetic.
- Map (through R1 .111 and MODEL .859): world.py with phi = 0 would read about .122; **half-life 1 (phi .5) about .52,
  above the band**; the band [.153, .265] maps to **phi .04-.18, half-life .21-.40 school days**; the target centre to
  phi .11. By the rule, phi rounds to .1 and the candidate is **STATE_HL_SHORT = 0.3** (phi .099).
- **STATE_SD alone is unreachable.** Engagement's carried share, from R1, is .40 of its variance, so with no day state
  at all (STATE_SD 0) the reading is about .36, above the band's top; it only rises as STATE_SD grows at half-life 10.
  Rig 0 retires the smaller-STATE_SD rival (an unreachable band), and rig 1's world S1 (STATE_SD .1) confirms the side:
  .606.
- Against the priors: half-life band reachable (prior .95: yes); half-life 1 above the band (prior .75: yes, .52);
  STATE_SD alone unreachable (prior .75: yes).

### Rig 1 (`effort_state_rig/rig1.json`, `rig1.log`; 7 worlds x 10 seeds, 7 minutes on one core)

Instrument checks: replay identity PASS (72 calls, 60 day closes and 12 Fridays, every store and local identical; the
STATE_SD x 1.01 plant mismatched at all 72); the planting mirror is byte-identical to `effort_persistence.simulate`;
the base world reads **.845** against the floor's M .859 (within .03).

| world | lag-1 P^c (10 seeds; seed SD) | mean of the per-seed 95% CIs | school / home strata | weekday / weekend pairs | lag 2, 3, 5, 8, 14 | lag 21 |
|---|---|---|---|---|---|---|
| real (effort-persistence) | **.212 [.153, .265]** | | .176 / .234 | (not read) | .12, .08, .10, .08, .04 (all pairs) | (floor failed) |
| N0 base, half-life 10 (null) | .845 (.031) | [.743, .921] | .827 / .856 | .854 / .764 | .72, .69, .62, .45, .28 | .107 |
| N1 no day state (null) | .024 (.168) | [-.28, .30] | .047 / .011 | .033 / -.055 | ~0 | .057 |
| C1 half-life 1 | .529 (.019) | [.461, .583] | .517 / .535 | .529 / .523 | .29, .26, .13, .04, .04 | .010 |
| **C2 half-life 0.3 (rig 0)** | **.205 (.015)** | [.146, .253] | .198 / .209 | .199 / .255 | .11, .12, .06, .06, .05 | .032 |
| S1 STATE_SD .1, half-life 10 | .606 (.072) | [.450, .746] | .620 / .597 | .621 / .462 | .55, .51, .46, .38, .30 | .184 |
| C1, weekend = Monday | .551 (.016) | | .499 / .582 | .515 / .890 | | .007 |
| C2, weekend = Monday | .251 (.016) | | .178 / .294 | .183 / .885 | | .026 |

The model's curve is read on all pairs at each gap, as the real curve was. Lag-1 strata: 10,911 school and 18,513
home pairs; 26,581 weekday and 2,843 weekend pairs.

**Verdicts (pre-stated rule):** both nulls fail (N0 .845, N1 .024). **C2 PASSES** rig 1 (.205, inside [.153, .265];
soft: direction and rough size). **C1 FAILS above the band** (.529): "about 1 day" is about three times too
persistent on this estimator. Priors: instrument .85 (passed), C1 pass .15 (failed), C2 pass .60 (passed), nulls fail
.97 (failed both).
- Descriptive, not graded: C2's decay over days 2-14 (.11-.12 then .05-.06) sits close to the real all-pairs curve
  (.12, .08, .10, .08, .04), while C1 and the base stay high. That shape was not used to choose anything.
- **Strata (PROCESS 40).** The Friday rule leaves C2 nearly flat across the estimator's strata. The Monday rule moves
  the weekend pairs to .89, because a Sunday date then carries Monday's state, and it splits the settings (school .178,
  home .294). The real data split the same way (.176, .234), but this is one sensitivity and is not graded. The weekend
  rule is a harness choice the model cannot make (it has no weekends). Under either rule C2 is in band (.205, .251).
  A real weekday-only reading would remove the choice. It was not run here, because it would be a new real statistic;
  it is proposed below.
- Scope of the pass: block B55+B58 holds effort-state's day-close and weekly units only; B01 (response) and B34 (domain
  set-up) read state + engage as boundary. The pass moves the **persistence** part of effort-state, not the mechanism.

### Rig 2 (in progress) — a computation-only change, made before any rig-2 statistic was read beyond the drift check

The f1 arm's seed-0 re-run equals the 5 Nov f1occ-hc500 seed-0 run on all 440 numeric statistics (no code drift), so
the f1 runs for seeds 1-2 were stopped and the 5 Nov f1occ-hc500 runs serve as the f1 arm (PROCESS 34 (1): read what
existing runs already say). Only the candidate arm is run for seeds 1-2. The reading rules are unchanged. (The re-run
should have been skipped from the start: one run's worth of a core, about 7 minutes, was spent on it.)

### Rig 2 results (`effort_state_rig/rig2.json`; N = 500, spent seeds 0-2; 4 runs, about 27 core-minutes)

Precheck (PROCESS 34 (1); `effort_state_rig/precheck.json`, logged): PASS, 8 GO rows, none unreachable. Code drift: the
f1 seed-0 re-run equals the 5 Nov run on all 437 shared statistics.

- **No flight-1 gated row leaves its band.** Of 37 gated rows read from patterns.py (score_flight1's calibration rows and
  counted held-out rows, with its bands), none that is in band for f1 is out for the candidate. Two enter their bands,
  both unsafe at N = 500 and with small shifts: V8E_r_effort_pre ([sealed] to [sealed], z [sealed]) and N2_bottom ([sealed] to [sealed],
  z 0.9). The 19 rows already out of band or inside margin for f1 at N = 500 stay where they were. These are N = 500
  readings of rows that passed at full size at rig 3b (for example AT1_d, D1_interactivity, LA_diff, NWa_r); the scale
  model does not decide them.
- **Rows that move.** Statistics that shift by |z| >= 3 out of 437: **G2_partial** (held-out, unsafe at N = 500): [sealed] to
  -.101, z 4.1 on the gated pooled SD, toward its band's upper edge (-.09). It stays in band and outside margin
  (1.6 SDs inside). Also DF1_share_r (no target role; -.216 to -.255) and T1_dip_share (diagnostic; .323 to .346). Rows
  that come near an edge without crossing it: B1_test ([sealed] to [sealed], band top [sealed], now inside the margin), V8E4_PF2 (now
  inside the margin) and AT4_r ([sealed] to [sealed], sign band, still positive). Unchanged: P8_pre_post_dis ([sealed] to [sealed],
  z [sealed]), IAFM_delta and IAFM_theta (C1/C2), and the flight-1 proxies LF_rt ([sealed] to [sealed]), LC_rho, P5 and IL1_d1 (z
  within ±1.1).
- **Where the day state enters (strata).** G2_partial (gaming share against achievement), T1 and DF1 are practice-path
  readings: effort() feeds attempt behaviour and gaming. The test-sitting readings (P8, OCC retest drop .067 to .071, the
  IAFM keys) do not move. A day state that renews almost daily spreads gaming over days rather than over runs of days,
  which weakens gaming's link to a learner's gain.
- **Verdict (pre-stated rule): passes rig 2 to rig 3.** No safe, in-band gated row is out for the candidate by more than
  one SD. Named for rig 3: G2_partial, B1_test, V8E4_PF2 and AT4_r, read at full size with harm on every carried pattern.
- Against the priors: no gated row leaves its band (.60: held); retires at rig 2 (.15: no); a held-out statistic moves by
  |z| >= 3 ([sealed]: yes, G2_partial); P8_pre_post_dis moves by |z| >= 3 ([sealed]: no).

## Funnel (PLAYBOOK 5d: each candidate's furthest rig)

| candidate | furthest rig | why it stopped or went on |
|---|---|---|
| smaller STATE_SD (rival) | rig 0, retired | unreachable band: engagement alone reads about .36 (rig 1's S1 at STATE_SD .1: .606) |
| STATE_HL_SHORT 1 ("about 1 day") | rig 1, failed | reads .529, above [.153, .265] |
| **STATE_HL_SHORT 0.3** | **rig 2, passed** | rig 1 [sealed] (soft pass); rig 2: no gated row leaves its band; G2_partial moves toward its edge |

## Proposal (for the main session; the decision log is not written here)

**Not to a registration yet; to rig 3 first.** The candidate passes rigs 0-2 but has not met the gates a registration
needs (PLAYBOOK 5e: rig 3 GO with margin, then 3b). Proposed order:
1. **Fresh-eyes audit of levels 1-4 (PROCESS 28; requires one before CALIBRATED)**, by an agent with no part in
   this work. Its brief carries the inputs: the switch, the B55+B58 slice, the planting mirror, the weekend rule, and
   rig 0's map. It does not point at the ledgers (PROCESS 36).
2. **A weekday-only real reading** in a separate study, registered first as an addendum: lag-1 pairs of
   two weekdays (26,581 of 29,424 pairs). That reading removes the weekend rule, the one harness choice the model cannot
   make. C2 reads .199 on those pairs. It is a new real statistic, so it needs its own rule before it is computed.
3. **Rig 3**: f1occ + STATE_HL_SHORT [sealed] at full size on spent seeds 0-4, all patterns. Watch G2_partial, B1_test,
   V8E4_PF2, AT4_r, the P7b/P8 drift rows the state was first added for (README v2), and the summer and test-read rows.
   The base f1occ runs at full size already exist (out/patterns-v7k-ee-f1occ-seed0-4), so 5 runs are needed, local.
   Prior P(GO with margin on the gated rows) about [sealed], since G2_partial's edge margin is small.
4. Only after a clean rig-3 GO does it join the **bundle for the next registration** (PROCESS 39 (3)), with the value
   graded **soft**: the target sets the direction (much shorter persistence) and the rough size (phi about .1, a
   half-life of a third of a school day). 0.3 is not a fitted constant. The timing index bounds effort carry-over from
   above, so the true phi may be lower still. phi = 0, with a day state that is a fresh draw each school day, is the
   next simpler form; it reads about .12 at rig 0, just below the band.
5. Engagement (ENGAGE_SD, 8-week half-life) stays unsourced; quop-l2's week-lag test is still its instrument.
6. flight.yaml's `untested-effort-state` flag: effort-state now has an isolated test of its persistence units (B55+B58)
   but not of B01 or B34, so the flag stays. Its note could cite this rig-1 pass (the main session's edit).

## Rig 3 (full model, spent seeds 0-4), rule and prior written before any run (6 Nov 2026, 03:27 UTC)

The runs start beside the fresh-eyes audit of levels 1-4 (PROCESS 38: compute early, read late), at the main session's
request. **Sealed:** every output and log goes to `out/sealed/rig3-stateshort/` (tag `f1occ-stateshort`) and nothing in
it is read or scored until the auditor's report is recorded and the main session says so. Only a Traceback count is
taken from the logs. If the audit changes the simulation (the switch, the slice or the value), the sealed runs are
discarded unread and rerun; if it changes only reading rules, they stand. The sealing and its outcome are logged.

**Arms:** cand = f1occ (a working note not in this repository's S switches + V8E2_PSI 0 + harness H) + STATE_HL_SHORT 0.3, full size,
seeds 0-4, at most 2 local cores (`effort_state_rig/run3.sh`). Base: the existing f1occ full-size runs
(out/patterns-v7k-ee-f1occ-seed0-4), not re-run (rig 2 showed no code drift since 5 Nov).

**Rule (PLAYBOOK 5e rig 3):** scored as flight 1's spent-seed GO pass (score_flight1's GO rows: its calibration
rows and counted held-out rows, its bands), the candidate in place of f1occ. **GO** if every GO row's pooled mean is in
band and at least one between-seed SD inside every finite edge, and gated harm on every carried pattern passes as
score_flight1 defines it. **NO-GO** on any GO row out of band; **GO-advisory** (a row in band but inside the margin) goes
back to triage, not on. Reported beside the verdict: G2_partial, B1_test, V8E4_PF2, AT4_r (named at rig 2), the P7b/P8
drift rows, the flight-1 proxies, and every statistic moving by |z| >= 3 against f1occ, by role.
- Prior: P(GO with margin) **[sealed]**; P(G2_partial leaves its band) **[sealed]**; P(NO-GO on a row that f1occ also fails)
  **.20**.

## Corrections after the fresh-eyes audit (traces/audit_effort_state_rig.md). The results above stay as written.

- **Major (harness): rig 1 read the block, not the model.** Rig 1 planted state + engage as the whole day-level effort,
  as the floor's MODEL world did. world.py's practice effort also carries motive, goals, identity x yesterday's accuracy
  and helpless (the rest carries about .74 a day). An audit stand-in for that rest reads .35-.36, above the band. "C2
  passes rig 1" is a pass for B55+B58 in isolation only. The model has not yet been read on the target (next section).
- **The target is one-sided.** Timing bounds effort carry from above, so only the band's top (.265) constrains the
  model. N1 failing below the band rejects nothing, and the licensed region is phi below about .18, phi 0 included.
- Rig 0: engagement alone reads about **.49** (measured, 3 seeds), not .36. The STATE_SD rival's retirement stands.
- Rig 2: G2_partial's z by the pre-stated formula is **[sealed]**, not [sealed] (DF1 [sealed], T1 [sealed]). **18** rows, not 19, stay out
  of band or in the margin for f1 (TF_ratio leaves the margin list).
- Code: world.py now refuses STATE_HL_SHORT < 0 (after the overrides). Off is still byte-identical (same hash). The
  guard went in while rig 3's seed 4 was queued; it changes no value.
- Rig 3's sealed runs may be read **for harm to other patterns only** (GO with the margin), never as licensing
  adoption on the effort target.

## The whole model on the effort-persistence target: rule and prior, written before any step was run (03:41 UTC)

**Reading** (`traces/effort_state_whole.py`, out `effort_state_rig/whole.json`). world.py is run with flight 1's f1occ
model switches (no harness flags) at full size (N_LEARNERS default) on spent seeds 0 and 1, for as many school days as
the assist2012 weekday calendar spans. At the start of each school day, before any attempt, the script records every
learner's **whole practice effort in maths without its per-attempt noise**: world.py's own `effort(w, all, MATHS)`,
called on a view of the live world whose random stream returns zeros. It does not draw from or write to the live world;
a run with the recording is checked to end with the same state hash as one without. Each assist2012 learner gets one
model learner, by a seeded hash (seed 7311) over the 2 x N slots; assist weekday t (from the calendar's first weekday)
maps to model school day t, and a weekend date takes Friday's value (the floor's rule). The series is centred per model
learner and scaled so its pooled within-learner variance equals the floor's .2925, which keeps the floor's signal level
q. It is then planted as the day component by the same `plant` (byte-checked against ep.simulate) and read by
`ep.residualise` / `ep.read_P` on the primary lag-1 pairs, plant seeds 8000-8009. Conditions: STATE_HL_SHORT **0**
(off, half-life 10, the base), **0.3**, and **1e-3** (phi about 0: no day-state carry at all). Reported: the mean, its seed
SD, the strata as in rig 1, and per model seed separately.

**Rule (one-sided):** the target constrains only the top. A condition is **CONSISTENT** if its 10-seed mean lag-1
P^c is at or below .265, and **ABOVE** if it is higher. If 0.3 reads ABOVE, the work stops there and is reported: the
day-level persistence of helpless, goals and motive is then a form question for the main session. No constant is
changed in response.
- Priors: P(0.3 reads ABOVE) **.75**; P(phi ~0 reads ABOVE) **.65**; P(the base reads ABOVE) **.99**.

### Whole-model reading: results (`effort_state_rig/whole.json`, `whole-read.log`; 6 recordings and 48 readings, about 15 core-minutes)

Recording check: a recorded run ends with the same state hash as an unrecorded one (N 200, 60 days, at 0 and at 0.3).
Plant mirror byte-identical. Plant seeds 8000-8009; model seeds 0 and 1 (each separately on 3 plant seeds).

| condition (f1occ, full size) | lag-1 P^c (seed SD) | model seed 0 / 1 | school / home | weekday pairs | lag 21 | verdict |
|---|---|---|---|---|---|---|
| STATE_HL_SHORT 0 (base, half-life 10) | .829 (.013) | .830 / .810 | .786 / .853 | .823 | .093 | ABOVE |
| **STATE_HL_SHORT 0.3** | **.283 (.008)** | .281 / .285 | .239 / .308 | .273 | .035 | **ABOVE** |
| STATE_HL_SHORT 1e-3 (phi ~0) | .224 (.016) | .212 / .224 | .198 / .238 | .214 | .034 | CONSISTENT |

**The stop rule fires.** The whole model at 0.3 reads .283, above the band's top (.265). The block alone read .205, so
the rest of effort (motive, goals, identity x yesterday's accuracy, helpless) adds about .08. The work stops here; the
day-level persistence of those terms is a form question for the main session. Not graded: with no day-state carry
(phi ~0) the whole model reads .224, under the top, so the remainder alone does not exceed the band on this reading.
That is lower than the audit's stand-in (.35-.36). The home strata read higher than school (.308, .238), as in the
real data. Priors: 0.3 ABOVE .75 (yes); phi ~0 ABOVE .65 (no); base ABOVE .99 (yes).

### Rig 3 results, harm only (not a licence on the effort target). Unsealed after was recorded.

5 runs, full size, spent seeds 0-4, 2 cores; 0 tracebacks. Scored with flight 1's spec (`score_flight1.SPEC`, candidate
`f1occ-stateshort`, spent screen), `effort_state_rig/rig3-score.log`, against the same scoring of f1occ itself
(`rig3-score-f1occ-ref.log`). Deviation from the rule: the self-concept calibration rows were not read, because no
explore_selfconcept run was made for the candidate. Only the patterns.py calibration rows and the counted rows count.
- **Verdict: GO** (harm and margin only). Counted rows in band 5/5 (IAFM_delta_positive [sealed], IAFM_theta_below_mastery
  [sealed], P8_pre_post_dis [sealed]). no row at the edge. Vetoing harm: none, as for f1occ. C4 and KP-b are "harmed"
  in both arms; they are not credited and cannot veto.
- Against f1occ: pass counts fall by one on IL3 (5 to 4), KP-b (5 to 4), N2 (3 to 2) and NW-i (5 to 4). None vetoes.
  G2_partial moves the other way at full size ([sealed] to [sealed], z [sealed]), away from its edge. B1_test, V8E4_PF2 and AT4_r
  are unchanged (|z| <= [sealed]). So are P8, P13 summer loss, LF_rt, LC_rho, P5 and IL1_d1 (|z| <= [sealed]). The rig-2 move on
  G2_partial did not hold at full size.
- Priors: GO with margin [sealed] (yes); G2_partial leaves its band [sealed] (no); a NO-GO on a row f1occ also fails [sealed] (no).

## No day-state carry: harm check, rules and priors written before any run (03:55 UTC)

**Value: STATE_HL_SHORT = 0.001.** phi = 0.5^(1/0.001) = 9.3e-302, and sqrt(1 - phi^2) is exactly 1.0. So
phi x state (at most about 1e-301) lies far below one unit in the last place of the fresh N(0, .45) draw, and each update
equals a phi = 0 update bit for bit (checked on 10^6 draws: identical arrays). The day state is a fresh draw each school
day: no carry. This is the smallest switch value that is "on" and gives that. 0 means off (half-life 10), and the guard
allows 0.001 (it refuses only negatives). A value below about 9.3e-4 underflows phi to 0.0 exactly and changes nothing.
0.001 is the value the whole-model reading already used ("phi ~0", .224; that reading stands for this setting and is
not re-run, since the same value goes through the same script).

**Rig 2** (N = 500, spent seeds 0-2; `effort_state_rig/run2.sh` with ARMS=cand0; the f1 arm is the 5 Nov f1occ-hc500
runs): the same reading (`effort_state_rig2.py`, candidate tag `esr2-f1occ500-nocarry`) and the same rule as for 0.3:
retire if a gated row that is safe at N = 500 and in band for f1 is out for the candidate by more than one SD; otherwise
pass on, with rows that leave their band or enter the margin named.
**Rig 3** (full size, spent seeds 0-4, sealed in `out/sealed/rig3-nocarry/`, tag `f1occ-nocarry`, until rig 2 is read):
scored for harm and margin with flight 1's spec, exactly as for 0.3, and against f1occ itself. GO / NO-GO /
GO-advisory as in the rig-3 rule above. It is not a licence on the effort target. The self-concept rows are not read.
**Strata (PROCESS 40):** the moves are grouped by where the day state enters (practice attempts, rich tasks, test
sittings). For the target reading, the setting and weekday strata come from `whole.json` (phi0).
Compute: one local core. `rent.py status` returns HTTP 401 (the token is being rotated), so nothing goes to DigitalOcean.
- Priors: rig 2, no gated row leaves its band **.65**, retire **.10**; rig 3, GO with margin **.55** (0.3 was GO); a
  vetoing harm **.15**.

### No-carry rig 2 results (`effort_state_rig/rig2-nocarry.json`; 3 runs, N 500, spent seeds 0-2, 0 tracebacks)

- **No gated row leaves its band**: none of the [sealed] Two enter theirs: V8E_r_effort_pre and P4_novice, both unsafe at
  N = [sealed] G2_partial moves [sealed] to [sealed] ([sealed] pooled SDs) and comes inside margin, but stays in band.
  AT4_r drops [sealed] to [sealed] and stays positive. N2_bottom ([sealed] to [sealed]) and P8_pre_gain ([sealed] to [sealed]) were out of
  band for f1 already. No statistic with a target role moves by |z| >= 3. Six unregistered ones do: Z1_answer_practice
  (gptbase, z 7.8), P7_item_adv_0_1 (safe, 3.9), P9_recall_tested (-3.7), Z1_answer_practice (3.5), P4_n_expert (3.0)
  and Z1_answer_test_unit_gptbase (3.0).
- Strata: the moves are practice-path readings (Z1 answer practice, P7 item advantage, G2 gaming), plus one test-read
  memory row (P9 recall tested). P8_pre_post_dis and the iAFM keys do not move.
- **Verdict: passes to rig 3** (the retire bar is not met). Priors: no gated row leaves its band .65 (held); retire .10
  (no).

### No-carry rig 3 results, harm only (`effort_state_rig/rig3-nocarry-score.log`; 5 runs, full size, spent seeds 0-4, one core, 0 tracebacks; unsealed after rig 2 was read)

- **Verdict: GO-advisory.** The counted rows are in band on 5/5 seeds (IAFM_delta_positive [sealed], IAFM_theta_below_mastery
  [sealed], P8_pre_post_dis [sealed]), and nothing that can veto is harmed (C4 and KP-b show as harmed, as in f1occ, but are not
  credited). One calibration row sits inside margin: **V8E4_PF2_value_direct**, .041 in [-.10, .06] with seed
  SD .030, 0.66 SDs from the edge. Its mean barely moves (f1occ .038, SD .016). The SD doubles, mostly from seed 3 (.086).
  By the rule, a GO-advisory goes back to triage, not on.
- Against f1occ: pass counts fall on KP-b (5 to 4; not credited) and N2 (3 to 2), and rise on NW-i (5 to 5 here, against
  [sealed]'s 4). IL3 holds at [sealed] Statistics moving by |z| >= 3: P7_level_ratio [sealed] to [sealed] (z [sealed]; already out of its band
  [[sealed], [sealed]] in f1occ, so further out), NWh_flat_early [sealed] to [sealed] ([sealed]) and P1_share [sealed] to [sealed] ([sealed]).
  Unchanged (|z| <= [sealed]): G2_partial ([sealed] to [sealed], away from its edge, so rig 2's move again did not hold), B1_test,
  AT4_r, P8_pre_post_dis, P13 summer loss, the flight-1 proxies and P9.
- Strata: P7_level_ratio (level stability) and P1_share are the drift readings the day state was first added for (README
  v2: "with independent days nobody's standing drifted"). Removing the carry moves them, as the README predicted. The
  test-sitting rows do not move.
- The whole-model target at this value is the earlier phi ~0 reading: **.224** (seed SD .016; model seeds .212 / .224;
  school .198, home .238; weekday pairs .214), under the one-sided top .265.
- Priors: GO with margin .55 (no: advisory); a vetoing harm .15 (no).

## No-carry GO-advisory resolved on ten seeds: rule and prior written before any run (04:59 UTC)

work queue lists seeds 0-31 as spent, so 5-9 are spent. No f1occ runs exist for 5-9, so both arms run: f1occ (tag `f1occ`,
the flight-1 attempt-2 switches and harness H, as a working note not in this repository) and f1occ + STATE_HL_SHORT 0.001 (tag
`f1occ-nocarry`), full size, seeds 5-9. Job list: `out/consolidate/esr-nocarry-s59-jobs.txt` (10 runs), on one
DigitalOcean s-8vcpu-16gb (`rent.py`; cap $5; reaped, and `status` must show none of ours left). If the machine
fails, the fallback is one local core.
**Scored** with flight 1's spec exactly as rig 3 (patterns.py calibration rows and counted rows; no self-concept rows),
the candidate on seeds 0-9 and, as the reference, f1occ on seeds 0-9. Reported: the verdict (GO / GO-advisory / NO-GO),
**V8E4_PF2_value_direct's** pooled mean, seed SD and margin in SDs on 10 seeds for both arms, harm by pattern against
f1occ, and every statistic moving by |z| >= 3 (z = shift / (pooled SD x sqrt(2/10))). Strata (PROCESS 40): grouped by
where the day state enters (practice, rich tasks, test sittings). The ten-seed verdict replaces the five-seed advisory.
- Prior: P(GO with margin on 10 seeds) **.65**. The five-seed advisory came from one seed (seed 3 .086), and the mean
  barely moved. P(V8E4_PF2 margin >= 1 SD) **.65**.

### Ten-seed results (`effort_state_rig/rig3-10seed-f1occ-nocarry.log`, `rig3-10seed.json`, `score10.py`)

The run: one s-8vcpu-16gb droplet in sfo3 (wm-esr-nocarry59-0). Its self-check passed (0 of the reference statistics
differ; largest relative difference 1.4e-14). All 10 runs completed and were pushed to the machine's branch. The
droplet was reaped and `status` lists none of ours; it ran about 30 minutes, about $0.10. One deviation from the rule:
flight 1's spec takes base-f1 as its base and null, and no base-f1 runs exist for seeds 5-9, so f1occ (seeds 0-9) is the
base and null here. That is the comparison the rule asks for.
- **Verdict: still GO-advisory.** The counted rows pass: IAFM_delta_positive [sealed] (10/10), IAFM_theta_below_mastery
  [sealed] (10/10), P8_pre_post_dis [sealed] (9/10). Nothing that can veto is harmed. **V8E4_PF2_value_direct** reads **.043**
  (SD .022), 0.77 SDs from its edge of .06. **f1occ itself** reads **.045** (SD .015), exactly 1.0 SD from the edge.
  So the row's mean does not move (-.002). Only its spread is larger (variance ratio 2.2, about p .25 on 9 and 9 df).
  The advisory comes from a row that f1occ sits on the margin line of; it is not a harm the switch causes.
- Against f1occ, passing seeds out of 10: KP-b 9 to 7 (not credited), N2 5 to 3, G2 7 to 9, P1 9 to 10; every other
  pattern unchanged. Statistics moving by |z| >= 3 (z on 10 seeds): **P7_level_ratio** [sealed] to [sealed] (z [sealed]; held-out, out of
  [[sealed], [sealed]] in both arms) and NWh_flat_early [sealed] to [sealed] ([sealed]). Near: P1_share [sealed] to [sealed] ([sealed], into its
  diagnostic band) and P9_recall_tested [sealed] to [sealed] ([sealed]). Unchanged: G2_partial, B1_test, AT4_r, P13, LF_rt, LC_rho,
  P5, IL1_d1 (|z| <= [sealed]).
- Strata (PROCESS 40): the drift rows (P7 level ratio, P1 share) move; practice-path and test-sitting rows do not.
- Priors: GO with margin .65 (no: advisory); V8E4_PF2 margin >= 1 SD .65 (no: .77).
