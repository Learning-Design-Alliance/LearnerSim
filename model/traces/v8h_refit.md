# v8h calibration re-fit on spent seeds (PROCESS §19b; spent seeds 0-4; exploration, not counted)

Rules written 2026-11-05 (Denver), **before any run of this re-fit was started or read**. Prior recorded first:
`out/ledger/prior-v8h-refit.json`. Why: the v8h spent-seed GO pass was NO-GO (`out/v8h-go-stageA.md`,
`reviews/2026-11-04-v8h-registration.md` §6). Its calibration rows sit out of, or within one between-seed SD of, their
staged bands, and requires G1R_pap re-fitted under OBS_2PL by its own rule before
registration. Nothing here registers anything: a qualifying set of values is **staged** for the next v8h attempt.

## Hard rule: held-out targets never enter the fit

AT4_r and P8_pre_post (held-out, counted in v8h) are never read by any objective, constraint, search step or harm gate
here. The harm gates below judge every live pattern **except AT4 and P8**, whose deciding keys are those two rows. The
read script (`traces/v8h_refit.py`) does not open either key while choosing; it prints them only with `--side-effect`,
run after every choice is written below, as a side-effect check, never as a reason. No other held-out row enters an
objective; the remaining patterns' harm is read only as the standing veto (as in every earlier fit).

## The stack and the runs

- **Starting point** = the v8h candidate exactly as `a working note not in this repository` runs it: `V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,
  V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,V8E2_PSI=0.0`, with
  the patterns harness flags `HARNESS_1101`, `1101B`, `1104`. World defaults V8F_AV .35, V8F_CP .30, GOAL_SCALE .30. Its
  runs are the stored tag `v8h` (patterns and self-concept); the registration's null is `base-v8h`.
- **Arms** override only the constant being fitted: tag `v8hrf-ca<c_A>-av<a_V>-cp<c_P>-gs<GOAL_SCALE>`.
  `a working note not in this repository <round>` (resume-safe: a run whose output exists is skipped; `all` re-runs every declared round).
  At most 3 cores, `OMP_NUM_THREADS=1`. Spent seeds 0-4 only.
- **Statistic**: 5-seed means of the stored rows, read exactly as `score_v8h.SPEC.calibration` reads them (staged bands;
  `V8E_r_value_pre` from `V8E_r_value_pre_gc4` on (.168, .271); `V8E_ach_to_value` on (.035, .094)). SD = between-seed
  SD (ddof 1). **Margin** =: a row passes only if its 5-seed mean is at least one SD inside every finite edge
  (`score.edge_rows`). Half-width distance of a row = |mean - band centre| / half-width.

## Block V: the value stack (V8F_CA, V8F_AV, V8F_CP)

The constants whose fit blocks in `constants.yaml` name the value rows: V8F_CA (ach_to_value, r(value, pre); grid 0-.50,
step .05), V8F_AV (effort_on_value_given_sc, with r(effort, pre) as its condition; grid .15-.60, step .05), V8F_CP
(r_P_value_within_a70; grid 0-.50, step .05). Their existing rule (HM r4, and the c1 c_A re-fit) is "every row in band,
then nearest the centre"; §20 rule 2 (aim at the band centre) and (margin) are applied to it. Grids unchanged.

**Step 1, c_A.** At a_V .35, c_P .30, choose c_A by D_A = half-width distance of ach_to_value + that of r(value, pre)
(the two rows c_A's fit record names; staged centres .0645 and .2195). Search: c_A .30 is the stored `v8h`; run .25 and
.20; keep stepping .05 down while D_A falls, until an evaluated point has a higher D_A on both evaluated neighbours (the
minimum is bracketed); the choice is the evaluated point with the lowest D_A (a tie takes the larger c_A, the smaller
move). Every evaluated sequence of each row is checked for monotonicity in c_A; if one is not monotone, the rest of the
grid between the evaluated points is run and the lowest D_A over all evaluated points is taken. A choice at a grid end
(0 or .50) is reported and **stops the block** (the grid would need extending; it is not extended here).

**Step 2, a_V and c_P, at step 1's c_A, one factor each (run in the same round).**
- a_V: run .40 and .45 (c_P .30); keep stepping .05 in the direction that brings effort_on_value_given_sc toward its
  centre .35 until two evaluated points bracket .35 or the grid end. Choose the evaluated a_V nearest .35 among those
  whose r(effort, pre) is at least one SD inside (.25, .35) (its fit block's condition, with the margin).
- c_P: run .25 (a_V .35); if r_P_value_within_a70 at .25 is nearer its centre .235 than at .30 and still above it, run
  .20, and so on. Choose the evaluated c_P nearest .235.
- A choice at a grid end (a_V .15 or .60; c_P 0 or .50) **stops the block**.

**Step 3, qualification of the combined point** (c_A, a_V, c_P), run as its own arm (patterns and self-concept) unless
step 2 left both a_V and c_P at their current values. The point qualifies only if:
1. every `score_v8h.SPEC` calibration row (patterns and self-concept) passes the margin, **except P2-SC**, which no
   value constant drives (it is block S's row; reported here);
2. no pattern is harmed under the gated rule (`score.judge(..., mode="gated", ref=harm-reference-v8h.json)`,
   `score.harmed_of`) against `base-v8h` (the registration's null) or against `v8h` (the stack before the re-fit), over
   every live pattern except AT4 and P8.
If it does not qualify, nothing is staged: the record says which rows or patterns failed. No second combination is
tried in this pass (a further round needs its own written rule). The edge-fit flag (§20 rule 2) is reported for every
row within one SE of an edge.

**Form signs (PLAYBOOK §1), reported whatever the outcome:** whether one knob moves two rows in a fixed ratio so that
no grid point reaches both centres (c_A on ach_to_value and r(value, pre)), and whether the only qualifying point
sits at a grid end.

## Block G: GOAL_SCALE for G1R_pap under OBS_2PL

G1R_pap's only fitted constant is GOAL_SCALE (registered `judgement`, with this rule recorded:
[PREREGISTRATION.md](../PREREGISTRATION.md) "GOAL_SCALE re-fit"). Same grid {.15, .30, .50, .80} and rule, run on the v8h stack (the arm 
screen moved G1R_pap on; .30 is the stored `v8h`): choose the value minimising the summed half-width distance of
G1R_map, G1R_pap, G1R_pav, G2_share, H1_bottom, H1_top and S1_harvesters from their band centres (all `tuned`), subject
to every `score_v8h.SPEC` patterns calibration row in band and no pattern harmed (gated rule, as step 3, against `v8h` at
.30 and against `base-v8h`, AT4 and P8 excluded). .80 is the grid top and .15 one step from zero: if either is chosen,
that is reported and the block stops (extend, or run a 0 arm, is a later step). The margin of every calibration row
is reported at the choice. If block V qualifies a point and block G chooses a value other than .30, the combined point
is run and must pass step 3's gates; if G chooses .30, the combined point is block V's.

**Amendment 1 to block G (written 2026-11-05, after round 1 started and before any block G run had finished or been
read).** A dry run of the read script on the stored `v8h` showed that at the v8h value point r(value, pre) gc4 is already
out of its staged band at GOAL_SCALE .30, so "every calibration row in band" would void the grid wherever it is run on
that point. So: (a) if block V qualifies a point, block G's decision is made on that point's grid ({.15, .50, .80} run
there, .30 = block V's arm), with the rule as written; the v8h-point runs of round 1 are reported as a first look and
decide nothing; (b) if block V qualifies nothing, the decision is made on the v8h point with the constraint read as "no
calibration row that is in band at .30 leaves its band" (the OBS_2PL screen's reading), the rest unchanged.

## Block S: P2-SC (sigma, tau)

P2-SC (year-2 latent r(maths SC, verbal SC), band (-.05, .25)) is driven by the self-concept residual scale and time
constant (V8E2_SIGMA 2.0, V8E2_TAU 36), whose rule is [PREREGISTRATION.md](../PREREGISTRATION.md) "sigma, tau joint re-fit": grid sigma {1.5,
2.0, 2.5} x tau {24, 36, 52}, choose by the RE rows' distance subject to every self-concept calibration row in band;
**"a point on the grid's edge is an edge: extend before taking it."** On that 3 x 3 grid the only interior point is the
current (2.0, 36). So if P2-SC fails the margin at block V's point (it reads .227, SD .037 on `v8h`, +0.61 SD),
every alternative is an edge and the grid edge binds: the block stops and says so, without runs. P2-SC is read at block
V's qualification arm (a value change could move it).

## Amendment 2: (written 2026-11-05, before any run not yet read)

Read when this was written: step 1's c_A .30 (`v8h`), .25 and .20 patterns arms only. Not read: the c_A .15 arm (round
r2), the GOAL_SCALE .15/.50/.80 arms. (fresh-eyes audit of levels 1-4, `traces/audit_value_rows.md`) changes the
objective, and this amendment wins where it differs from the rules above:

- **r(value, pre) on `_gc4` is contested** (Garon-Carrier G4 .22, band (.168, .271); TIMSS 2023 Longitudinal G4 .123
  [.098, .168]). It is fitted to the **union** of the two bands, (.098, .271), centre .1845, half-width .0865, never to
  either alone; its margin is read against the union too.
- **ach -> value leaves the knob objective** (about .06 of it comes from a channel c_A does not scale; form-level triage,
  audit on record). Step 1's D_A becomes the half-width distance of r(value, pre) alone, from .1845. In step 3,
  ach -> value must stay inside its staged band (.035, .094); its margin is reported and does not gate.
- **Effort on value is report-only** and leaves the objective. Step 2's a_V search existed only to aim that row at .35,
  so **a_V is not re-fitted: it stays .35** and no a_V arm runs. r(effort, pre), its former condition, stays a
  calibration row with the margin in step 3. Step 2 is now c_P alone, by its rule as written.
- **P2-SC is dropped; DV1 (`DV1_r_maths_verbal`, year 1 observed, (.15, .35)) replaces it.** DV1 is already a
  `score_v8h` calibration row and keeps the margin in step 3. Block S is withdrawn: no sigma/tau question is left.
- r_P_value_within_a70 unchanged.
- The step-1 search and its stop rules are otherwise unchanged (the next point is still .05 lower while D_A falls).

## Results

(Filled from `python3 traces/v8h_refit.py` after the runs; nothing below this line was known when the rules above were
written.)

Read 2026-11-05 by `python3 traces/v8h_refit.py` (amendments 1 and 2 applied); runs `a working note not in this repository` r1-r4 (40 patterns
and 10 self-concept runs, spent seeds 0-4, 3 cores). AT4_r and P8_pre_post were not read (no `--side-effect` run: no
value point was chosen, and block G kept the stored `v8h`).

### Block V, step 1 (c_A; a_V .35, c_P .30; D_A = r(value, pre) gc4 on the union band, centre .1845)

| c_A | r(value, pre) gc4 (union margin) | D_A | ach -> value | r_value_beta | EY4 | VS6 | stab | effort on value (report-only) | r(effort, pre) |
|---|---|---|---|---|---|---|---|---|---|
| .10 | .157 (+2.40 SD) | .318 | .065 | .577 (-0.84) | .326 (-0.30) | .150 (-0.86) | .548 | .248 | .239 (-0.61) |
| **.15** | **.203 (+2.24)** | **.210** | .081 | .599 (+0.49) | .339 (+0.59) | .160 (-0.46) | .564 | .255 | .278 (+1.09) |
| .20 | .232 (+1.43) | .545 | .090 | .613 (+1.55) | .349 (+1.41) | .174 (+0.22) | .582 | .282 | .283 |
| .25 | .263 (+0.51) | .911 | .092 | .637 (+3.53) | .364 (+2.89) | .194 (+1.30) | .607 | .289 | .277 |
| .30 (v8h) | .285 (-0.57) | 1.159 | .086 | .652 (+4.73) | .380 (+4.34) | .211 (+1.81) | .628 | .275 | .299 |

(Margins in between-seed SDs from the nearer edge.) r(value, pre) is monotone in c_A; ach -> value is not (.086-.092 over
.20-.30, as audit found: it is no longer an objective row). **Choice: c_A .15**, bracketed by .10 and .20.

### Step 2 (at c_A .15)

a_V not re-fitted (amendment 2). c_P .25: r_P_value_within_a70 .213 (+1.01 SD); c_P .30: .251 (+1.33 SD). Distance from
.235: |.213 - .235| = .022 at .25, |.251 - .235| = .016 at .30, so **c_P stays .30**, and the
qualification arm is the step-1 arm.

### Step 3: qualification of (c_A .15, a_V .35, c_P .30): **does not qualify**

No gated harm against base-v8h or v8h (AT4 and P8 excluded). ach -> value .081 in band; DV1 .206 (+1.46 SD); every
self-concept row and RE row inside with margin. **Margin failures: V8E6_VS6_within_ar .160, out of its band (.17, .76)
(-0.46 SD); V8F_EY4_within_r .339 (+0.59 SD); V8E_r_value_beta .599 (+0.49 SD).** So nothing is staged; c_A stays .30
(V8F_CA), a_V .35, c_P .30.

**Form sign (PLAYBOOK §1), read:** c_A moves r(value, pre) and the value-structure rows VS6, EY4 and r_value_beta
together, toward opposite edges. r(value, pre) needs c_A <= ~.22 for its margin on the union band; VS6 needs c_A >= ~.23
for its margin (and leaves its band below ~.19). No grid point holds both, so this is not a parameter miss: the same
knob carries value's link to achievement and its stability structure. It goes to form-level triage with ach -> value
; the value LHS pilot can now read this table.

### Block G (GOAL_SCALE; amendment 1 (b), at the v8h point because block V qualified nothing)

| GOAL_SCALE | distance | G1R_map | G1R_pap | G1R_pav | G2_share | H1_bottom | H1_top | S1 | in-band row leaving | harmed vs base-v8h / vs .30 |
|---|---|---|---|---|---|---|---|---|---|---|
| .15 | 7.07 | .220 | .007 | -.293 | .024 | .248 | .306 | .020 | ach -> value | G2, G3, P1 / G2, G3 |
| **.30** | **6.70** | .252 | .015 | -.304 | .038 | .219 | .299 | .019 | none | none / - |
| .50 | 7.61 | .286 | .034 | -.304 | .069 | .182 | .296 | .020 | ach -> value | AT3, G2 / G2, G3 |
| .80 | 10.39 | .308 | .047 | -.286 | .160 | .133 | .292 | .021 | none | AT3, G2, G3 / G2, G3 |

**Choice: GOAL_SCALE .30** (the only qualifying value, and the lowest distance). re-fit is done: G1R_pap stays
.015 against (.02, .18) under OBS_2PL. GOAL_SCALE brings it into band only at .50 or more, where G2 and G3 are harmed;
G1R_map and G1R_pav are out at every value, as on the c2 stack. G1 is the goal mechanism's miss, not GOAL_SCALE's.

### Block S
Withdrawn by amendment 2 (P2-SC dropped; DV1 replaces it, +1.46 SD at the block V point).

**Staged: nothing.** No constant value changes. The next v8h attempt does not get a re-fit from this pass. Both the
value-structure conflict and G1 need form-level work first.
