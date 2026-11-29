# V8F_AF: fitting P and its rivals on spent seeds (PROCESS §19b, §21; exploration, not counted)

Rules written 2026-11-04, **before any V8F_AF fit run was started or read**. Copied from
`reviews/2026-11-04-value-form-design-note.md` (§6, §7 and Amendment 1, which wins where they differ) and decision,
with the two changes and the coordinator's brief make, stated where they apply: kappa is set from the TIMSS 2019
slope (.020 a year), not fitted to the simulator's age-slope row; and the rivals are fitted by the same rules as P.
Memory read: `reviews/2026-11-04-memory-value-form.md`. Nothing under the programme's private research folder or
`a separate study` was opened.

## Arms and runs

- **Base arm:** c2 + GAME_HARD 2 + GAME_BASE -6.25 (`a working note not in this repository`, the `vpre` block's C2; c_A .30,
  c_S .20). Its patterns runs are the stored `c2-gh2-gb-6.25`. Spent seeds 0-4 only.
- **Modes** (`world.V8F_AF`, default 0, no draws in any mode):
  - 0, the current form c_A z(f_bach) (base);
  - 1, **P**: c_A(age) = clip(c_A95 [1 + kappa (age - 9.5)], 0, c_Amax);
  - 2, **R1**: c_A z(f_slow), f_slow an EMA of f_bach at half-life V8F_HA 36 school weeks, f_slow(0) = f_bach(0);
  - 4, **R3**: constant c_A; the self-concept residual's weight sigma(age) = V8E2_SIGMA [1 - nu (age - 9.5)].
  - 3 (R2, the within-person change form) is not built: the coordinator's brief names modes 0, P, R1 and R3, and R2's
    failure is derived in the design note (a2v -.03 to -.04, Amendment 1 A1.1). Not run, so not measured.
- **Runs:** `a working note not in this repository v8faf <round>` (the command is the record), at most 3 cores. Each run is
  `traces/v8faf_trace.py`: `patterns.main()` unchanged, its JSON to `out/patterns-v7k-ee-c2-gb625-<tag>-seed<s>.json`,
  plus branch-only snapshots for the rows patterns does not hold, to `out/v8faf/<tag>-seed<s>.json`. The base arm is
  re-run through the trace (tag `af0-base`) for those rows, and its patterns statistics must equal the stored
  `c2-gh2-gb-6.25` file.
- **Read:** `python3 traces/v8faf_fit.py` (written before the runs are read; prints the table and the choices).

## Constants set before any run (not fitted)

- **kappa (`V8F_CA_K`), from TIMSS 2019, not from the simulator.** the value-age-trend study: within-class
  latent r(like maths, maths PVs) rises **+.020 a year** (Grades 4 to 8, ages ~10-14). Its model
  analogue is the latent r(value, latent maths). With value's other parts held, d r / d age = rho dc_A / d age, where
  rho = r(z f_bach, latent maths) = .88 (`.815 / sqrt .855`: the traced r(f_bach, pre) over the pre-test's reliability;
  design note §1, `traces/value_pre_trace.md`). So dc_A/d age = .020 / .88 = .0227 a year and
  **kappa = .0227 / c_A95**, computed for each c_A95 the search runs (rounded to 3 decimals). This treats value's parts
  as uncorrelated (the approximation the note's toy makes); the model's own latent age slope is read as the check of the
  conversion, and is not used to tune kappa. Flags: `off-age` (10-14 against the model's 8.5-10.5), `converted`
  (latent slope -> weight slope through rho).
- **c_Amax (`V8F_CA_MAX`) .30**, judgement: the c_A at which the base form reads scored r_value_pre .309 at age 9.5, so
  about TIMSS Grade 8's latent .33 read at the harness readout (~.30). Flag `unexercised`: P's c_A(age) at 8.5-10.5 is
  c_A95 (1 ± kappa), about .13-.18; the read checks it never binds.
- **H_A (`V8F_HA`) 36 school weeks** (R1), judgement, fixed (note §7; not fitted, to avoid a forking path in a rival).
- **nu (`V8F_SIG_NU`) .036 a year** (R3), from TIMSS 2019's within-class latent r(confidence, maths) slope **+.013 a
  year** (same study, step 2), not fitted to any value row. In beta's target `own + sigma resid` (unit-variance parts),
  r(target, own) = 1 / sqrt(1 + sigma^2) = .447 at sigma 2 (TIMSS Grade 4 within-class latent .454); its derivative is
  -sigma (1 + sigma^2)^(-3/2) = -.179, so a rise of .013 a year needs d sigma / d age = -.0727, nu = .0727 / 2 = .036.
  Flags: `off-age`, `converted`. R3's discriminating prediction is the self-concept row's age slope (rises about .013 a
  year; flat under P).

## Fit rules (one per step; the same for every mode)

**Statistic.** 5-seed means over spent seeds 0-4 of the stored patterns rows, SE = seed SD / sqrt 5. For c_A it is the
harness row `V8E_r_value_pre` (value readout at reliability .80 against the day-180 pre-test, the harness instruments).

**Step 1, the achievement weight: nearest .21.** The level (c_A95 for P; V8F_CA for R1 and R3) is chosen on its grid by
the 5-seed mean `V8E_r_value_pre` nearest **.21** (the band centre, age 9.5), at c_S .20.
- Grids: P `V8F_CA95` {.100, .125, ..., .250} (note §7); R1 and R3 `V8F_CA` {.100, .125, ..., .400} (note §6).
- For P each candidate runs at its own kappa = .0227 / c_A95 (above). Under P, c_A(9.5) = c_A95 exactly, so the day-180
  row reads c_A95 whatever kappa is; kappa reaches it only through feedback.
- **Search, not exhaustion** (stated so the grid is not run in full when it need not be): rounds of two adjacent grid
  points per mode, starting at {.150, .175} (the toy's .155, note §3), stepping one grid point at a time toward .21 until
  two adjacent evaluated points bracket .21; the choice is the nearer of the pair (a tie takes the lower weight). This
  picks the same point as the full grid if the row rises with the weight. That is checked on every evaluated point; if
  any evaluated sequence is not monotone, the rest of that mode's grid is run and the full-grid rule applies. A choice at
  a grid end is reported as one (the grid would need extending).

**Step 2, c_S: nearest r_value_beta .72 with EY4 in band.** At step 1's choice, c_S (`V8F_CS`) on {.20, .25, .30,
.35}, choosing the 5-seed mean `V8E_r_value_beta` nearest **.72** among the values with `V8F_EY4_within_r` in band (.33,
.77). c_S .20 is step 1's own run. Same search: next {.25, .30}, then .35 if .72 is not bracketed. If no c_S has EY4 in
band, c_S stays .20 and that is reported.

**Step 3, qualification (the gated harm rule and the calibration rows).** The setting chosen in steps 1-2 qualifies only
if both hold:
1. no pattern harmed: `score.judge(..., mode="gated", ref=REF)` with the pooled reference `out/harm-reference.json`,
   against the base arm (`c2-gh2-gb-6.25`) and against the reference c2 run (`r7psi0-ca0.30-bi0.40`), as in
   `traces/v8fh_refit.py`;
2. every `targets.V8F_CALIB` row in band (5-seed means).
Plus the guard (note §7 rule 5): the source-estimand value -> later maths path (latent | latent prior + b, day 85 -> 255
and day 180 -> end) within ±.02 of the base arm's. If no setting qualifies, nothing changes: P is not advanced, and the
constants are recorded as the rule's choice, not adopted.

**Edge-fit flag.** A qualifying setting is flagged `edge-fit` if any V8F_CALIB row's 5-seed mean lies within 1 SE of a
band edge.

## What is fitted and what is a test (Amendment 1 A1.5, written now)

| row | status | P's prediction (note §5, toy; directions first) |
|---|---|---|
| V8E_r_value_pre | fitted (step 1) | .21 |
| V8E_r_value_beta | fitted (step 2) | .72 after c_S |
| V8F_EY4_within_r | constraint on step 2 | in band |
| other V8F_CALIB rows | qualifying calibration | in band |
| V8E_ach_to_value | **calibration only**: P was designed with it in view, so it cannot confirm P | .11-.12 (R1 .08-.10; R3 ~.07) |
| model's latent age slope of r(value, maths) | for P a check of the kappa conversion (kappa was sized to give .020 through the c_A term), not independent; for R1 and R3 a prediction | P ~.02 plus whatever the base form's own drift is; R1 burn-in only; R3 ~0 (≤ .01) |
| self-concept age slope, r(beta, test) | test (R3's discriminator) | P flat (as base); R3 rises ~.013 a year |
| V8E_stab_value | test (not fitted) | ~.60 (aim .559) |
| V8E6_VS6_within_ar | test | .19-.21 (floor risk; band .17-.76) |
| lag2_ratio, r(v_end, day-0 test) / r(v_end, post) | weak test against Garon-Carrier's .15 / .22 = .68 (SE ~.026 each) | P falls with lag; R1 flatter |
| source-estimand value -> ach | guard, report-only | within ±.02 of base |
| G2, harmed patterns | gates | none harmed |

"P beats a rival" is read row by row on the test rows only, as paired seed differences (P minus rival, same seed) with
their SE, against the source value where there is one. No aggregate score. The counted tests of a later registration
cannot separate P from R0 or R1 without the TIMSS data test (already run), nor from R4 without the
reliability-corrected statistic (R4 out on alpha).

## Implementation check (Amendment 1 A1.4: a check, not a discriminating test)

At each mode's chosen constants, the same runs with `--age-shift 2` (age() + 2 years; read only by the value stack, since
adolescence is off), tag suffix `-age2`. Expected: P's day-180 scored r moves by its programmed amount (c_A(11.5) against
c_A(9.5): the shift of c_A95 · kappa · 2, up to c_Amax, through rho); R1 by less than ±.02 (age is not in its form);
R3 by less than ±.02 on value (sigma moves the self-concept rows only). Read as paired seed differences. A failure is an
implementation bug, not evidence about children.

## Results

(Filled from `python3 traces/v8faf_fit.py` after the runs; nothing below this line was known when the rules above were
written.)

Read 2026-11-04 by `python3 traces/v8faf_fit.py`; runs `a working note not in this repository v8faf r1`-`r4` (160 runs, 3 cores,
spent seeds 0-4). Means over 5 seeds (SE).

### Byte-identity with the switch off

- `patterns.py --seed 0` with V8F_AF unset, on the stored `c2-gb625-phis0.989` arm's override
  (`out/patterns-v7k-ee-afoffcheck-phis0.989-seed0.json`): **791 of 791 statistics equal** the stored file.
- The trace's base runs (`af0-base`, V8F_AF=0 explicit, hooks on) equal the stored base arm `c2-gh2-gb-6.25` on all
  3,957 leaves over seeds 0-4 (2,050 numeric statistics). The hooks change nothing.
- `checks.V8FAF`: default 0; mode 3 and modes without V8F refused; P at kappa 0 and R3 at nu 0 reproduce mode 0
  exactly (every stream and value); R1 leaves the value stack's streams where mode 0 leaves them.

### Choices under the rules

| mode | step 1: weight -> r_value_pre (points run) | choice | step 2: c_S -> r_value_beta (EY4) | choice | qualifies |
|---|---|---|---|---|---|
| P | c_A95 .100 .183, .125 .197, **.150 .215**, .175 .225 (monotone) | **c_A95 .150, kappa .152** | .20 .599 (.340), .25 .629 (.390), .30 .658 (.446), .35 .688 (.502) | **.35, a grid end** (.72 not reached) | **no**: ach_to_value .089, V8E5_effort_on_value_given_sc .249 out |
| R1 | c_A .100-.375 read .124-.185, not monotone; full grid run; **.400 .206** | **c_A .400, a grid end** | .20 .505 (.369) ... .35 .612 (.570) | .35, a grid end | **no**: ach_to_value .174, r_P_value_within_a70 .294, r_effort_pre .240 out; G2 4/5 |
| R3 | .150 .191, **.175 .225** | **c_A .175** | .20 .608 (.339) ... .35 .699 (.501) | .35, a grid end | **no**: ach_to_value .075 out |

**So no setting qualifies, and nothing changes** (rule step 3). `V8F_CA95` .150 and `V8F_CA_K` .152 are recorded in
world.py as the rule's choice for P (read only under V8F_AF 1), not adopted. Harmed patterns: none for any arm, against
the base and against the reference c2. The source-estimand guard holds for every arm. c_Amax never binds (c_A(age) .127-.173).
No edge-fit flag applies, since nothing qualified; at the chosen settings P has no calibration row within 1 SE of an edge
other than the two out (both within about 1 SE of their floors), and R3 has V8E5_effort_on_value_given_sc there.

### The table (chosen settings; rows that are tests in bold)

| row (band / source) | base | P (.150, kappa .152, c_S .35) | R1 (.400, c_S .35) | R3 (.175, c_S .35) |
|---|---|---|---|---|
| V8E_r_value_pre (.12-.30; fitted, .21) | .309 (.012) | .220 (.016) | .217 (.011) | .239 (.011) |
| V8E_ach_to_value (.09-.14; calibration only) | .098 (.006) | .089 (.011) | .174 (.010) | .075 (.007) |
| V8E_r_value_beta (.59-.85; fitted, .72) | .656 (.007) | .688 (.005) | .612 (.006) | .699 (.004) |
| **V8E_stab_value** (.43-.80; aim .559) | .633 (.007) | **.588** (.006) | .650 (.006) | .598 (.006) |
| **V8E6_VS6_within_ar** (.17-.76) | .215 (.009) | .280 (.011) | .454 (.015) | .285 (.010) |
| V8F_EY4_within_r (.33-.77; constraint) | .383 (.005) | .502 (.005) | .570 (.003) | .501 (.006) |
| **value -> ach, source estimand, day 85->255** (guard) | .041 (.004) | .043 (.004) | .042 (.003) | .039 (.006) |
| **value -> ach, source estimand, day 180->end** | .028 (.004) | .028 (.002) | .031 (.008) | .028 (.005) |
| **latent age slope of r(value, maths), a year** (TIMSS .020, off-age) | .016 (.005) | .040 (.006) | .139 (.006) | .024 (.007) |
| scored age slope (V8F_AGE_SLOPE form) | .022 (.004) | .035 (.006) | .125 (.008) | .021 (.010) |
| **self-concept age slope r(beta, test)** (R3: +.013) | .012 (.010) | .017 (.010) | .010 (.012) | .019 (.013) |
| Q_end, r(v_end, pre) / r(v_end, post) | .851 (.016) | .820 (.038) | .844 (.028) | .806 (.021) |
| **lag2_ratio** (Garon-Carrier .15 / .22 = .68) | .232 (.045) | .174 (.064) | .222 (.037) | .168 (.065) |
| G2 passes, G2_share | 5/5, .037 | 5/5, .037 | 4/5, .037 | 5/5, .037 |
| harmed patterns (vs base, vs ref c2) | none | none | none | none |

Paired seed differences on the test rows (P minus rival):
- **P - R1**: stab -.061 (.003), VS6 -.174 (.005), latent age slope -.098 (.004), lag2 -.048 (.030). R1 is out on three
  calibration rows and its age slope (.14 a year) is f_slow's burn-in from the uninformative f_bach(0), as the note
  predicted; its r_value_pre barely responds to c_A until .40. **R1 is rejected** on rows it was not fitted to.
- **P - R3**: stab -.009 (.001), VS6 -.005 (.003), latent age slope +.016 (.004), self-concept slope -.002 (.011),
  lag2 +.006 (.007), guard +.004 (.007). **P does not beat R3.** P is nearer the stability aim by .009; R3 is nearer
  TIMSS's slope (P overshoots: .040 against .020); the self-concept slope, R3's named discriminator, does not separate
  them at this size (nu moves sigma by 3.6% a year).
- Under P, ach_to_value cannot confirm P (A1.5); it reads .094 at c_S .20 and falls to .089 after the c_S re-fit.

**Why P overshoots the age slope.** The base form already drifts +.016 a year (beta_bar still building, A1.2 condition
1). kappa was sized to add .020 through the c_A term, and P minus base is +.024 (.004): the conversion holds, but the
base drift is extra. A kappa sized on the residual (.020 - .016) would be fitting to simulator output, which the brief
rules out; this is a question for the design, not a re-fit here.

**Lag profile.** Every form reads lag2_ratio .17-.23 against Garon-Carrier's .68 (day-0 test against initial theta);
it does not discriminate. Q_end is .81-.85 everywhere.

### Implementation check (age + 2 years, same constants, paired; a check only)

| mode | Δ scored r(value, pre) day 180 | Δ latent r | Δ r(beta, pre) | expected |
|---|---|---|---|---|
| P (c_S .20) | +.030 (.005) | +.031 (.004) | +.014 (.003) | +.036 scored from c_A95 kappa 2 rho sqrt .8, less as rest shrinks: passes |
| R1 | .000 (.000) | .000 | .000 | 0 exactly (age is not in its form): passes |
| R3 | -.005 (.002) | -.008 (.004) | +.022 (.010) | value < ±.02, self-concept +.026: passes |

## Round 2: kappa fitted to the total age slope — rules written 2026-11-04 before any round-2 run

kappa is sized so the model's **total** latent age slope of r(value, maths) matches TIMSS 2019's +.020 a year. That
fits a model statistic to a data target (§19b), so the **age slope is now a fitted row, not a test**. Tests left:
V8E_stab_value, V8E6_VS6_within_ar, V8F_EY4_within_r (in band; it constrained round 1's c_S), the source-estimand
value -> ach guard. ach_to_value stays calibration only.

**P.** kappa on {0, .02, .04, .06} (round 1 showed P minus base +.024 at kappa .152, i.e. about +.16 per unit kappa,
over a base drift of +.016, so the value adding ~.004 a year is ~.025). c_S is held at round 1's choice .35 (a grid end
in every mode; not re-searched). At each kappa, c_A95 is chosen by step 1's rule (5-seed mean V8E_r_value_pre nearest
.21, adjacent-pair search on {.100, ..., .250}), starting at {.125, .150}. Then kappa is chosen by the 5-seed mean
latent age slope (`age_slope_latent`, day 340 against day 180) nearest .020, each kappa at its own c_A95. Alternate once:
if the chosen kappa's c_A95 was chosen at a pair that did not bracket .21, step its c_A95 once more and re-read. Tags
`afPk<kappa>-ca<c_A95>` (with c_S .35). The age-shift check is not repeated (round 1 checked the code path).

**R3** as round 1 (c_A .175, c_S .35); no new runs.

**Gates** as round 1 step 3: no pattern harmed (gated rule, against the base arm and the reference c2), every V8F_CALIB
row in band, the source-estimand guard within ±.02 of base; edge-fit flag within 1 SE of an edge.

**ach_to_value, two harnesses.** Reported both ways for every arm: (a) the current harness, `coef(value_end | value_y2,
pre)` with the observed day-180 pre-test (patterns' stored row); (b) the staged form, the source's estimand side:
the same regression with the latent pre-test (mean maths theta at day 180, patterns' `level_y2`) in place of the observed
one, latent value on both sides (no readout draw), computed from the trace's per-learner arrays. **The gate uses (a)**:
is staged for the next registration, not applied.

Read: `python3 traces/v8faf_fit.py` (round 2 section) and `traces/v8faf_a2v.py` (both harnesses).

### Round 2 results (read 2026-11-04; `c1-prescreens.sh v8faf k1`, 40 runs; R3 and base from round 1)

| kappa | r_value_pre at c_A95 .125 / .150 | c_A95 chosen (bracketed) | total latent age slope |
|---|---|---|---|
| 0 | .200 / .229 | .125 | .026 |
| .02 | .203 / .223 | .125 | .025 |
| .04 | .207 / .226 | .125 | **.025 -> chosen** (nearest .020; the four differ by less than 1 SE, ~.006) |
| .06 | .197 / .218 | .150 | .029 |

Every pair bracketed .21, so no alternation was needed. **kappa is not identified on this grid.** At c_S .35 the form
already drifts ~.025 a year with kappa 0 (the round-1 base drift was .016 at c_S .20), so no kappa ≥ 0 brings the total to
.020, and the age slope cannot choose between "P" and a constant weight at c_A .125.

| row | base | P2 (kappa .04, c_A95 .125, c_S .35) | R3 (.175, c_S .35) | P2 - R3 paired |
|---|---|---|---|---|
| r_value_pre (fitted) | .309 | .207 | .239 | |
| ach_to_value, current harness (**gate**) | .098 | .071 (out) | .075 (out) | -.004 (.003) |
| ach_to_value, staged (latent pre) | .101 | .066 | .072 | -.006 (.005) |
| r_value_beta | .656 | .679 | .699 | |
| **stab_value** (aim .559) | .633 | .575 | .598 | -.022 (.001) |
| **VS6** | .215 | .276 | .285 | -.009 (.005) |
| **EY4** | .383 | .493 | .501 | -.008 (.002) |
| **value -> ach source estimand 85->255 / 180->end** | .041 / .028 | .041 / .026 | .039 / .028 | +.002 (.008) / -.002 (.004) |
| latent age slope (now fitted) | .016 | .025 | .024 | .000 (.004) |
| G2; harmed | 5/5; none | 5/5; none | 5/5; none | |

The gate uses the current harness (is staged, not applied); the staged form reads .003-.005 lower here, so it would
not change any verdict. **P2 does not qualify** (ach_to_value .071; V8E5_effort_on_value_given_sc .247 out). On the test
rows P2 is nearer the stability aim than R3 (-.022, .001); VS6, EY4 and the guard do not separate them.

## Round 3: R1 with its start artefact removed — rules written 2026-11-04 before any round-3 run

**The artefact.** R1's f_slow started at f_bach(0), the build value, which carries almost no information about later
accuracy (r(f_bach day 0, day 180) about -.05; `traces/value_pre_trace.md`). With a 36-week half-life it was still half
that start value at day 180, so r(value, pre) barely moved with c_A and the age slope read .14 a year: warm-up, not theory.

**Initialisation chosen (`V8F_R1_INIT` 1; 0 keeps round 1's form).** Neither option in is available literally: at
day 0 no accuracy has been observed (f_bach(0) *is* the "current standardised accuracy input" and is the problem), and an
EMA burn-in "with no other state change" has nothing to average, because f_bach only moves when weekly accuracy arrives.
So f_slow becomes the **bias-corrected EMA of the weekly f_bach values observed so far**: S += k (f_bach - S) and
W += k (1 - W) from S = W = 0 at the first weekly update, f_slow = S / W (k = 1 - 2^(-1/36)). Before the first update
(the day-0 value only) f_slow = f_bach(0). After t weeks it is the 36-week-half-life weighted mean of the t observed
f_bach values, with no weight on any unobserved start. No draws; with V8F_AF 0 the code path is untouched (byte-identity
re-checked by `checks.V8FAF`). Limit: f_bach itself relaxes from its own uninformative start at RHO_SELF .10 a week,
which the base form shares; this initialisation removes only f_slow's own warm-up.

**Grid and rule.** R1-init (V8F_AF 2, V8F_R1_INIT 1) at c_S .35 (round 1's choice), c_A on {.10, .15, .20, .25, .30,
.40}, spent seeds 0-4; the whole joint frontier is reported per c_A. Choice: 5-seed mean V8E_r_value_pre nearest .21 on
that grid; if the two grid points bracketing .21 are more than .025 apart, the .025-step points between them are run once
and the choice is made over all points run. Gates as round 1 step 3 (no pattern harmed, gated rule, against the base and
the reference c2; every V8F_CALIB row in band; the source-estimand guard within ±.02 of base; edge-fit within 1 SE).
ach_to_value is read under both harnesses (the gate uses the current one). Paired differences against P2
(`afPk0.04-ca0.125`) on the test rows: stab_value, VS6, EY4, source-estimand value -> ach. The age slope is reported (it is
fitted under P2 since, a prediction under R1).

### Round 3 results (read 2026-11-04; `c1-prescreens.sh v8faf i1`, `i2`; 35 runs; `python3 traces/v8faf_r1i.py`)

Switch off still byte-identical after the V8F_R1_INIT code (791/791, `out/patterns-v7k-ee-afoffcheck2-phis0.989-seed0.json`);
`checks.V8FAF` passes (R1_INIT 1 draws nothing on the value stack's streams; after one weekly update f_slow = f_bach).

Joint frontier, R1-init at c_S .35 (5-seed means):

| c_A | r_value_pre | ach_to_value (gate) | a2v | latent age slope | stab | VS6 | EY4 | r_value_beta | effort_on_value_given_sc | r_effort_pre | out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| .100 | .179 | .075 | .069 | .037 | .566 | .251 | .467 | .652 | .225 | .247 | a2v, effort, r_effort_pre |
| .125 | .183 | .086 | .083 | .050 | .571 | .260 | .471 | .658 | .237 | .260 | a2v, effort |
| **.150** | **.212** | .086 | .090 | .045 | .581 | .264 | .470 | .664 | .254 | .259 | a2v |
| .200 | .243 | .108 | .106 | .046 | .600 | .285 | .478 | .676 | .2499 (.019) | .285 | effort (by .0001) |
| .250 | .265 | .122 | .113 | .046 | .624 | .308 | .486 | .687 | .240 | .280 | effort |
| .300 | .306 | .134 | .130 | .046 | .651 | .350 | .497 | .697 | .261 | .300 | r_value_pre |
| .400 | .352 | .132 | .137 | .057 | .716 | .486 | .543 | .720 | .295 | .304 | r_value_pre |

The start fix removed the artefact: the age slope is .04-.06 a year at every c_A (not .14), and r_value_pre now rises
with c_A. **No point has every row in band**; c_A .20 misses only effort_on_value_given_sc, by .0001 (SE .019), with
r_value_pre .243 and ach_to_value .108 (in band under both harnesses).

**Rule choice: c_A .150** (r_value_pre .212; bracket .125/.15 after the required .125 refinement). **Does not qualify**:
ach_to_value .086 (current harness; .090 under); effort_on_value_given_sc and r_effort_pre within 1 SE of their
floors; no harm, guard holds; G2 4/5. Paired R1-init minus P2 on the test rows: stab +.006 (.001), VS6 -.012 (.003),
EY4 -.023 (.002), guard -.004 (.007) / +.003 (.008); ach_to_value +.015 (.003), +.024 (.007); age slope +.021
(.009), so R1-init is further from TIMSS .020 (.045 against .025).
