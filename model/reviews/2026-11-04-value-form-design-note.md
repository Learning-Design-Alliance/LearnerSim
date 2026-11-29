# Design note: the form of achievement -> maths value under V8F (2026-11-04)

Status: design only. No code, no model runs, nothing committed. Nothing under the programme's private research folder or
`a separate study` was opened. Memory read: `reviews/2026-11-04-memory-value-form.md` (mandatory
input, PROCESS 13 rule 8b). Also read: `traces/value_pre_trace.md`, `traces/value_pre_harness.md`,
`traces/value_to_ach_latent.md`, `traces/v8fh_refit.md`, ledger -, `world.py` `v8f_value` /
`v8f_value_update` / the `f_bach` update in `weekly_beliefs`, `targets.V8F_CALIB`, PROCESS 13, 19b, 20, 21,
`mechanisms.yaml`, LT K25 (and its Garon-Carrier addendum), K39, K40, K58. Base arm everywhere: c2 + GAME_HARD 2 +
GAME_BASE -6.25 (`gb625`, c_A .30 on the stack; `world.py` default is .25).

**is already folded in** (the coordinator's input, `out/audit/phis-ablation.txt`). A year-scale occasion part
(V8F_PHI_S .989) breaks VS6 (.215 -> .917), raises r(value, pre) to .336 and lowers ach_to_value to .038. So **no form
here adds a slow occasion part**. V8F_PHI_S stays .82 and this note covers only the achievement -> value side.

## 1. The constraint every form has to meet (feasibility arithmetic, PROCESS 13 rule 8)

The harness's `V8E_ach_to_value` is the coefficient on the pre-test (day 180) in value_end ~ value_y2 + pre, all
z-scored. In closed form:

  a2v = (r1 - s r0) / (1 - r0^2),  where r0 = r(value_y2, pre), r1 = r(value_end, pre) and s = value's year stability.

These are the inputs at gb625. r0 is .338 (latent value against the observed pre). s is .633. a2v .098 gives
r1 = .301, so **Q = r1 / r0 = .89**.

The targets are: scored r_value_pre at the centre .21, which is a latent r0 of about .235 (readout .80), and a2v at the
centre .115. At s = .56-.63 those need r1 = .24-.25, which means **Q of about 1.02-1.09**. In words, value at the end
of year 2 has to correlate with the year-old pre-test at least as strongly as value did at the time of that test. Any
form that keeps value's achievement input stationary and current gives Q < 1, and it then trades the two rows in a
fixed ratio. That fixed ratio is the PROCESS 13 "form" signal. Two things raise Q: (a) value reads an
achievement summary that lags the test, or (b) value's weight on achievement rises over the lag. The same identity
explains: s .78 needs Q ~1.26, which no form below reaches.

**Toy arithmetic used for the predictions below (derived, not a model run).** The scripts are in the working copy only,
a working copy, and are not committed.
Assumptions:
- Class-relative standing is AR(1) with an annual autocorrelation rho_A of .8-.9.
- Weekly accuracy is standing plus noise, with the noise set so that r(f_bach, standing) = .88 (= .815 / sqrt .855,
  the traced r(f_bach, pre)).
- Value's other parts are held at their traced contributions: .109 to r0, .084-.097 to r1, and .575-.578 to s.
- Covariances between the parts are ignored.

The toy has been checked against a measured result. For PHI_S .989 it predicted s .79-.80 and a2v .035;
measured .778 and .038. It under-predicted r0 there (scored .30 against .336), because a persistent state feeds
learning. So its r_value_pre carries roughly ±.02 beyond seed noise, and its directions are more reliable than its
sizes. Under the current form at a weight giving r_pre .21, the toy gives a2v .068-.073. That matches the trace's c_A
sweep (c_A .25 gave .275 / .089).

## 2. The candidate primary (within-person change in accuracy against one's own baseline): rejected as primary

The candidate is c_A z(A_fast - A_base). A_fast is the current accuracy shadow; A_base is an EMA of it with a
half-life of about one school year (36 school weeks).

**It cannot give ach_to_value .09-.14.** In the toy, the change term has r(term, standing) = .13-.38 and Q = .13-.18.
At the current c_A .30, r_value_pre would fall to .15-.19 (scored) and a2v to -.005 to -.014. At the weight that
gives .21 (.36-.60), a2v would be -.03 to -.04. A larger c_A pushes a2v further negative, so no c_A rescues it. The
cause is structural. A_base_end averages year-2 accuracy, which correlates more with the day-180 pre-test than
A_fast_end does, so the term at year end is negatively related to the earlier test once value_y2 is controlled. Two
variants fail in the same way. Value integrating its own gains (value grows with A_t - A_0) has cov(A_end - A_0,
A_mid) of about 0 under a stationary standing. A baseline lagged a year (A_t - A_{t-1y}) gives about 0 at the CLPM.
With the between-person term gone, a2v has to come from beta_bar and support, and that is the Path-1 result already
rejected (.01-.07; r2 amendment 1).

**The source does not say what the candidate needs.** Paschke 2025 (FULL; K39 4.1, K40 3.1) measures within-person
*competence beliefs* -> value: "how good are you at math", "how easy is it to learn new things", "which group do you
belong to". That is self-concept, not achievement. Its .32 at one year, mostly n.s. at four months, supports the
model's existing SC -> value route (beta_bar and the residual r; VS13, EY5). It does not support an achievement ->
value route. Using it for c_A would be `quantity_measured != quantity_used` (`wrong-quantity`, PROCESS 20 rule 3).
Garon-Carrier's .09/.14 is a CLPM path (between- and within-person mixed), and the harness row copies that form, so a
purely within-person term is the wrong estimand for it.

**What is kept from it.** The slow time scale becomes rival R1. The within-person idea is right for self-concept ->
value, which the primary leaves in place. Its one strength is real: it does bring r_value_pre to the centre. Every
form below has to do that too.

## 3. Primary P: an age-graded achievement weight

### Equations

Value is built as now, except that the achievement weight is a function of age (`age(w) = 8.5 + 2 cycle + day/180`):

  value / SIG0 = sqrt(HS) z(T) + c_S z(r) + c_P z(P - P_class) + c_A(age) z(f_bach) + rest(age) z(S)
  c_A(age) = clip(c_A95 [1 + kappa (age - 9.5)], 0, c_Amax),  rest(age) = sqrt(1 - HS - c_S^2 - c_P^2 - c_A(age)^2)

- f_bach is unchanged: the accuracy shadow, between-person and class-relative, with a weekly relax of .10.
- Self-concept is untouched.
- The shares check in `build` uses c_Amax.
- No draws are added.

### Which source supports each term

| term | source and read level | what it supports |
|---|---|---|
| A direct between-person achievement term at all | Path-1 failure (r2 amendment 1: a2v .01-.07 without it); K25 5.1-5.3 (Garon-Carrier FULL; Vu 2024 ABS) | the term stays |
| A weight that rises with age | Garon-Carrier 2016 Table 2 (FULL; K25 addendum §4): observed concurrent r .11 (G2) -> .22 (G4), about +.055 a year at ages ~7.5-9.5, SE about .026 each. TIMSS 2019 (FULL, derived eta): like-maths .19-.24 (G4) -> .26-.33 (G8), about +.025 a year at 10-14. Wigfield 1997 (ABS / SECONDARY): competence-value synchrony rises over the elementary grades | a sourced function of age. This is §13 "collapsed heterogeneity" and rule 7: "should it be one number?" |
| No rise in latent r(SC, value) after 8 | K39 EY1 verdict (Paschke, Arens FULL) | the rise belongs on the achievement term, not on c_S or w_T |
| A cap c_Amax | TIMSS G8 .26-.33 (the value stack must stay adolescence-compatible) | judgement; not exercised at 8.5-10.5 |

The current model has neither the centre nor the rise. It reads .309 at day 180 and .317 at day 360 (scored
`V8E_r_value_post`), which is flat. This is a second, unbanded miss of the constant form.

### Why P does not copy attainment

The 10-week class-relative average failed because it made value about equal to the average (r .73; Fan ablation
r(v, pre) .81). Under P:
- The effective weight is about .155 at 9.5 and about .21 at 10.5, so achievement makes up 2-5% of value's variance.
- The concurrent r is a fit row aimed at the centre .21, so it cannot drift upward.
- c_Amax bounds the extrapolation.

P is also not the declined c_A .27 re-tune. That fit moved both rows along the fixed Q ~.89 line. P changes Q itself,
to about 1.05, through the weight rise between pre and value_end.

### Disclosed limit

Under P, a2v is partly the age rise seen through a CLPM. The source has the same ambiguity: Garon-Carrier's .09/.14
cannot tell value accumulating achievement apart from coupling rising with age. So a2v and the new age-slope row are
not independent under P. A registration must not count both, and it must say that the counted tests cannot separate
P from R1 unless the start-age test in §6 is run.

## 4. Rivals (PROCESS 21)

- **R0, status quo with a harness reading.** The constant form is kept, and the miss is read as a target or harness
  question. already tested the instrument reading: at TIMSS instruments the model still reads about .31. R0 has
  no model change to test. It survives only if a blind target review moves the centre. It is listed because a
  registration must say the counted tests cannot discriminate it.
- **R1, a slow lagged summary (value consolidates competence information over a school year).** c_A z(f_slow), with
  f_slow += k_A (f_bach - f_slow) each week, k_A = 1 - 2^(-1/H_A), H_A = 36 school weeks, and f_slow(0) = f_bach(0).
  It is draw-free. Sources: the 4-month-n.s. against 1-year contrast (Paschke, but competence beliefs, so the flag is
  `wrong-quantity`); annual grades -> enjoyment paths .11-.12 at G2-4 (Lichtenfeld 2023 FULL, K40 4.2); SC -> value
  .12-.13 a year (Arens 2019 FULL). Risk: K39 implication 6. A lag of months predicts positive 4-month within-person
  paths, which the sources do not show (for beliefs).
- **R2, the within-person change form** (the §2 candidate), built so that its failure is measured and not only
  derived. c_A z(f_bach - f_base), with f_base an EMA of f_bach at H_B = 36 weeks.
- Not built, named only: **R3, self-concept realism rises with age.** Beta's accuracy weight would rise with age and
  value would follow through SC (K25 6.2, Wigfield). It changes the self-concept rows (sc_pre, DC), so it is a
  separate mechanism. Its discriminating prediction: V8E2_r_sc_pre rises with age at the same rate as r(value, pre).
  Under P, sc_pre stays flat.

## 5. Predicted rows

Predictions are 5-seed means (derived, toy; directions first, sizes ±.02). Assumptions: PHI_S .82; c_A level set to
put scored r_value_pre nearest .21; for P, kappa set to the age-slope centre (.04 a year, below); c_S not re-fitted
(see the note under the table).

| row (band) | base gb625 | P | R1 (H_A 36) | R2 (H_B 36) |
|---|---|---|---|---|
| V8E_r_value_pre (.12-.30) | .309 out | .21 (fit) | .21 (fit) | .21 (fit; needs c_A .36-.60) |
| V8E_ach_to_value (.09-.14) | .098 | **.11-.12** (.09-.135 over the slope band) | .08-.10 (floor edge) | **-.03 to -.04 (out)** |
| Q = r1 / r0 | .89 | ~1.05 | 1.00-1.04 | ~.15 |
| V8E_stab_value (.43-.80; aim .559) | .633 | ~.60 | ~.60 | .60-.62 |
| V8E6_VS6_within_ar (.17-.76) | .215 | .19-.21 (floor risk) | .22-.25 | .15-.18 (floor risk) |
| V8F_EY4_within_r (.33-.77) | .383 | .33-.36 (floor risk) | .30-.34 (risk) | .45+ |
| V8E_r_value_beta (.59-.85) | .656 | ~.59-.60 (edge) | ~.59 (edge) | .55-.58 (risk) |
| V8E_r_effort_pre (.25-.35) | .295 | .27-.28 | .27-.28 | .26-.27 |
| V8E5_effort_on_value_given_sc (.25-.45) | .289 | ~.28-.30 | ~.28-.30 | ~.28-.30 |
| V8E2_r_sc_pre, V8E_C2_class_support, V8E_r_P_value_within_a70, TE1, TE3, PF2 | in band | unchanged (±.01; untouched parts) | same | same |
| age slope of scored r(value, test), new row (.02-.07 a year) | ~+.01 | .04 (fit) | rises from the burn-in only; confounded in a cycle-0 run | ~0 |
| V8E_value_to_ach, source estimand (guard; report-only) | +.03-.04 | +.02-.05 | +.02-.05 | +.03-.06 |

Notes on the table:
- **Lag profile (day-360 value against the test at lag L):**
  - P: falls with L, Q_end = r(v_end, pre) / r(v_end, post) about .88.
  - R1: flat, about .92-.99.
  - R2: collapses to about .15.
  - Source side: Garon-Carrier G4 value correlates .22 with G4 achievement and .15 with G2 achievement (observed).
    That falls with lag, which favours P over R1 weakly (SE about .026).
  - Lag 2 is not available (a two-year run).
- **Reason for the shared risk.** Every form that lowers c_A from .30 to about .16 takes about .06 off r_value_beta
  (the c_A part supplies about .281 × r(f_bach, beta) .49 = .14 of .656) and some of EY4.
- **The registration fit rule** therefore re-fits c_S, an existing constant, so that r_value_beta sits at its centre
  .72 with EY4 in band. c_S z(r) carries no pre-test correlation (.010 share). The discriminating test in §6 does not
  re-fit c_S.

## 6. Discriminating test (spent seeds 0-4, before any registration; exploration, not counted)

Arms: base; P (kappa at the slope centre); R1; R2. Each arm's c_A level is chosen on the grid {.10, .125, ... , .40}
by the same rule, written here: scored r_value_pre nearest .21. No other constant moves. That is 4 × 5 runs plus the
cycle-1 arms below. The statistics come from branch tests at days 85, 180, 255 and 340, as in
`traces/value_to_ach_latent.py`, so the main stream is not drawn.

Each check below states its prediction and its decision rule, both written before any run.

1. **R2 against everything: the sign of a2v.**
   - Prediction: R2 a2v ≤ .00; P and R1 ≥ .08.
   - Rule: R2 is retired as a candidate if its a2v < .05. If R2 reads ≥ .09, the §2 arithmetic is wrong, and this
     note is withdrawn before anything else.
2. **P against R1: a start-age shift.** Run the same arms with cycle 1 (age 10.5-12.5).
   - Prediction: P's scored r(value, test) at day 180 rises by +.06-.09 over cycle 0 (two years × slope, below
     c_Amax). R1 and R2 change by less than ±.02, because what they produce depends on time since the start, not on
     age.
   - Rule: discriminated if Δ(P) - Δ(R1) ≥ .04 (about 3 SE of a difference of 5-seed means).
   - Precondition: first confirm in code that cycle 1 changes only `age()` for the value stack, or run with the
     adolescence switches off. If it cannot be isolated, test 2 is not run, and the registration states that P and R1
     are not separated.
3. **Supporting, not deciding.**
   - Q_end and the lag profile (§5).
   - The year-2 age slope. R1 imitates it through the burn-in of f_slow from an uninformative f_bach(0) (the trace:
     r(bach_d0, bach_y2) -.05).
   - VS6, EY4 and r_value_beta, read for which form leaves least for c_S to repair.

If P is discriminated and R2 is retired, P goes to a stub with its §19b fit rule (below). If test 2 cannot run, the
choice between P and R1 is made on a2v's distance from the centre (P .11-.12 against R1 .08-.10) and on the
Garon-Carrier lag profile, and the registration reports that as a limit. is not re-opened.

## 7. Switch and constants (`constants.yaml` entries in the commit that adds them; `mechanisms.yaml` gets a new
`value-achievement` entry with R0-R3 and the predictions above)

**Switch.** `V8F_AF` (role structural, default 0). It takes one value per form: 0 = the current c_A z(f_bach); 1 = P;
2 = R1; 3 = R2. That keeps it to one candidate per mechanism (PROCESS 13 rule 6). With 0, the code path is unchanged
and no array is allocated, so runs are byte-identical. Modes 1-3 add no draws, so every other stream is unchanged
when they are on.

Constants:

| constant | form | role | source | fit rule (written now, before any run) |
|---|---|---|---|---|
| `V8F_CA95` | P | fitted | none; target r_value_pre centre .21 (age 9.5) | grid .10-.25 step .025; nearest .21, scored |
| `V8F_CA_K` (kappa, proportional rise a year) | P | fitted to a sourced statistic | Garon-Carrier Table 2 (FULL), TIMSS 2019 Ex. 11.2 (FULL, derived); flags `off-age` / `partial` (ages 7.5-9.5 and 10-14 bracket 9.5-10.5) | new row V8F_AGE_SLOPE: (scored r(v, test) at day 340 - at day 180) / .89 yr, centre .04 (between .055 and .025), band (.02, .07); grid {0, .25, .5, .75}; nearest .04. **a2v is not a fit target**; it is the test |
| `V8F_CA_MAX` | P | judgement | TIMSS G8 .26-.33 | the c_A giving scored r .30 at age 14, set from c_A95's mapping; flag `unexercised` at 8.5-10.5 |
| `V8F_HA` | R1 | judgement | Paschke (flag `wrong-quantity`), Lichtenfeld 2023 | fixed at 36 weeks, not fitted (avoids a forking path in a rival) |
| `V8F_HB` | R2 | judgement | the candidate's "about a school year" | fixed at 36 weeks |

The c_A level for R1 and R2 is chosen by the same rule as `V8F_CA95`.

**P's registration fit rule (19b).**
1. For each kappa on the grid, choose the c_A95 nearest .21. Then choose the kappa nearest .04 on the slope row.
2. Then choose c_S from {.20, .25, .30, .35}, nearest r_value_beta .72, with EY4 in band.
3. A setting qualifies only if both hold: no pattern is harmed (gated rule, against the base and the reference c2) and
   every V8F_CALIB row is in band.
4. Edge-fit: flag the setting if a row lies within 1 SE of a band edge. If no setting qualifies, nothing changes.
5. The guard `V8E_value_to_ach` (source estimand) has to stay within ±.02 of the base's +.03-.04.

Rule 10b applies: this note, and the toy reading in it, need a `discovery_ledger.py --add` entry. That is for the
orchestrator; nothing was written here.

---

## Amendment 1, 4 Nov (answer to `reviews/2026-11-04-adversary-value-form-design.md`; the original above is unchanged)

Status: design only. No code, no runs, nothing committed. The adversary's objections were checked against the toy and
the sources; they were not taken on its word. Where the original text and this amendment differ, this amendment wins.

### A1.1 The R2 arithmetic contradiction: the Q column was wrong; the a2v numbers stand

The adversary is right that the table cannot hold together. r0 .235, s .60 and Q .15 give, by §1's identity,
a2v = (.15 − .60) × .235 / (1 − .235²) ≈ −.11.

The wrong number is **Q**. It does not change a2v. In the R2 column (and in the lag-profile note) I entered the
*term's own* lag ratio, r(term_end, X_mid) / r(term_mid, X_mid) = .13-.18, as if it were the whole value's
Q = r1 / r0. The whole value's Q also counts the other parts' contribution to r1 (.084-.097).

Recomputed from the same toy inputs:

| rho_A | weight w | term lag ratio | r1 (whole value) | **Q** | s | a2v |
|---|---|---|---|---|---|---|
| .8 | .361 | .13 | .097 + .361 × .925 × .050 = .114 | **.49** | .605 | (.114 − .142) / .945 = **−.030** |
| .9 | .599 | .17 | .084 + .599 × .925 × .038 = .105 | **.45** | .620 | (.105 − .146) / .945 = **−.043** |

So R2's a2v of −.03 to −.04 stands, and its **Q is about .45-.49**. Checking the other columns the same way:
- **R1's Q was also the term's ratio.** Recomputed for the whole value, R1's Q is **.92-1.00**, not 1.00-1.04. Its
  a2v (.08-.10) is unchanged; it was computed from r1, not from Q.
- **P (~1.05) and the base (.89) were already whole-value numbers.**
- **Lag-profile note corrected:** R2's Q_end is about .45-.49, not "about .15".

### A1.2 When the identity rules out constant-weight forms, and the withdrawn variance-share claim

The identity a2v = (r1 − s r0) / (1 − r0²) is exact when its three inputs are same-sample correlations of z-scored
variables, which is how `patterns.v8e_stats` computes the row. It contains no claim about form. What §1 called a rule
holds only under four conditions:

1. **Stationary value inputs.** Each part of value has the same correlation with the achievement process at day 180
   and day 360. This is approximately true of f_bach after its burn-in: it relaxes at .10 a week, and its day-0 draw is
   gone by day 180. It is **not** true of beta_bar, an EMA with a 42-update half-life that is still building in year 2.
   A part that is still building raises r1 relative to r0, and therefore raises Q, with constant weights.
2. **The achievement input is current.** The input's weight sits at lags no longer than the test's.
3. **Standing autocorrelation below 1.** rho_A < 1.
4. **No other part's achievement link grows over the lag.** This includes the reverse path accumulating learning, and
   R3's rising self-concept accuracy.

Under these four conditions, **a constant weight on a current input gives Q < 1**. Measurement of the pre-test
cancels: Q uses the same pre in r1 and r0, and the harness's a2v uses latent value. So rising *test* reliability cannot
change the model's Q. It can only change the *source's* observed age trend (A1.3).

Violating condition 1 or condition 4 can give Q ≥ 1 with constant weights. So §1's sentence "any form ... gives Q < 1"
is withdrawn and replaced by: *under conditions 1-4*. Whether beta_bar's build-up matters in practice is checked by
reading Q on the base arm per half-year. That read is already in the §6 trace and needs no new run.

**"Achievement makes up 2-5% of value's variance" is withdrawn.** c_A² is not a variance share when z(f_bach)
correlates with z(T), beta_bar and support, and the toy ignores those covariances. The share is
c_A² + 2 c_A Σ_j w_j cov(z f_bach, part_j). It has not been computed, so no share is claimed. The argument that P does
not copy attainment rests only on the concurrent r being a fit row at its centre (.21) and on the cap.

The adversary also notes two implementation points, both confirmed:
- `rest(age)` must stay real. The `build` shares check must use c_Amax.
- The clip makes c_A nonnegative by construction. That is an assumption: no source has achievement lowering value.

### A1.3 Two more rivals, built: R3 (self-concept realism rises with age) and R4 (reliability)

**R3: constant c_A, self-concept accuracy rises with age.**
- Built as `V8F_AF = 4`: c_A stays constant, and `V8E2_SIGMA` (the residual's weight in beta's target) falls with
  age, sigma(age) = sigma95 [1 − nu (age − 9.5)].
- **Sizing nu from independent age-specific data.** TIMSS 2019 confidence against maths (derived eta) is .37-.47 at G4
  and .41-.52 at G8, about +.01 a year in r(SC, achievement) (K25 1.4, 6.2). Wigfield 1997 reports rising agreement
  with teachers and parents but gives no size (ABS). nu is chosen so that `V8E2_r_sc_pre` rises about .01 a year. It
  is not fitted to any value row.
- **What R3 predicts in this model.** V8F's value reads beta_sv = beta − f_bach, which is the *non-accuracy* part of
  self-concept. A more accurate self-concept therefore reaches value only through the attribution hits inside
  beta_bar (trace share +.044). R3 predicts:
  - r_value_pre's slope with age: about 0 (≤ .01 a year);
  - sc_pre: rises about .01 a year;
  - a2v: about the base's .07 at r_value_pre .21.
- **Consequence.** As built, R3 cannot produce a rise in value–achievement coupling. It can win only if the data show
  no such latent rise (A1.4). A variant where value reads the whole of beta is the F2 form, already rejected (r(v, pre)
  .26-.37).

**R4: reliability. The coupling is constant, and the observed rise from .11 to .22 is measurement.**
- Observed r = latent r × sqrt(rel_value × rel_ach). Garon-Carrier gives achievement alpha .76 at G2 and .81 at G4
  (K25 addendum §5). Value's alpha is not reported per wave; the quoted Guay 2010 range is .75-.81 over G1-3.
- **Sizing from those alphas:**

  | assumption | inflation of observed r, G2 → G4 | .11 would become |
  |---|---|---|
  | value alpha constant | sqrt(.81 / .76) = 1.03 | .113 |
  | value alpha also rising .75 → .81 (generous) | sqrt(.81 × .81 / (.75 × .76)) = 1.07 | .118 |
  | a doubling | product of reliabilities ×4 | impossible: both are already above .75 |

  **Reliability cannot explain a doubling.** At most it accounts for about .01 of the .11 rise.
- **The doubling is itself weak evidence:**
  - Each observed r has an SE of about .026, so the rise is .11 ± about .04 (95% CI about .04-.18).
  - Garon-Carrier's latent concurrent *residual* correlations are .20, .08 and .18 (G1, G2, G4). They do not rise
    cleanly.
  - TIMSS achievement is plausible values, so the test side is near latent. TIMSS's like-maths scale reliability by
    grade was not read, so R4 cannot be sized for TIMSS.
- **R4's model form** is the base (constant c_A) plus a harness whose value and test reliabilities follow the source's
  per-wave alphas. It changes no model row; it changes only the reading of the source trend.

R3 and R4 join R0-R2 in the `mechanisms.yaml` entry.

**Adversary point 1 is accepted as a stated assumption.** P's input is class-relative accuracy, so a child improving
as fast as their classmates gains nothing through this route. No value source fixes the reference frame. The TIMSS
test in A1.4 is read both within class and pooled within country, which speaks to this partly.

### A1.4 The start-age simulation becomes an implementation check; the data test decides

The adversary is right. The cycle-1 run in §6 test 2 would favour P because P's weight is programmed on `age()`. It
shows that the implementation does what it says, and nothing about children. It is **demoted to an implementation
check**: P's day-180 r has to move by its programmed amount, and R1, R2 and R3 by less than ±.02. **It is no longer a
discriminating test.**

Where spent-seed arms are compared, the uncertainty is the SE of *paired* seed differences, and the c_A tuning is
repeated within each seed. "About 3 SE" is withdrawn until that SE is computed.

**The decisive evidence is a data test.** It asks whether the latent, reliability-corrected correlation between
maths achievement and value rises with grade. The coordinator is scoping TIMSS 2019 at Grades 4 and 8 (ages ~10 and
~14). Specification, written before any data is read:

- **Statistic.** At each grade, r(like-maths scale, maths plausible values), using:
  - the five plausible values combined by Rubin's rules, with TIMSS jackknife SEs;
  - the like-maths scale corrected by its reported reliability at that grade, divided by sqrt(alpha);
  - no correction on the achievement side, since plausible values are near latent.
  It is computed pooled within country and within class (TIMSS samples intact classes).
- **Reading.**

  | result | what it means |
  |---|---|
  | latent slope ≥ .015 a year, 95% CI excluding 0, in the within-class reading | P's age-rising weight is admissible |
  | latent slope < .01, CI including 0 | P is not supported. The observed rise is reliability or the scale (R4), and the choice falls to R1, R0 or R3 |
  | anything between those two | undecided; reported as a limit, and P is not registered |

- **Limits stated now.** Grades 4-8 are ages 10-14, outside the model's 8.5-10.5. The test sizes the *direction* and
  whether the rise is latent at all. It does not size the slope at 8.5-10.5, so `V8F_CA_K` keeps the `off-age` flag.
  The test is cross-sectional, so cohort differences are confounded with age.

The data's redistribution terms must be checked before use, and only aggregates are committed (CLAUDE.md). The new
`data/data-sources.json` entry is the coordinator's.

### A1.5 What is fitted and what is tested, if P is chosen

| row | under P | counts as confirmation? |
|---|---|---|
| V8E_r_value_pre | fitted (c_A95) | no |
| V8F_AGE_SLOPE (new) | fitted (kappa) | no |
| V8E_r_value_beta | fitted (c_S) | no |
| V8F_EY4_within_r | constraint on the c_S choice | no |
| every other V8F_CALIB row | qualifying calibration rows | no (as for every V8F_CALIB row) |
| **V8E_ach_to_value** | P was designed with this row and its centre in view (§1 derives the needed Q from its target, and §5 predicted its value before choosing P) | **no.** At most a consistency check, reported as such |
| V8E_value_to_ach (source estimand) | guard, report-only | no; it has no counted band |
| lag profile against Garon-Carrier Table 2 | reported | no; it is weak (SE about .026) |
| VS13 (within-person SC → value over a year, sign) | not touched by any fit rule here | counted-eligible on counted seeds, if its fit status stays clean |
| TIMSS latent age trend (A1.4) | held-out data, read before registration | **the decisive evidence for P's form** |

The spent-seed comparisons of §6 are exploration. If an arm is chosen after reading them, that choice is frozen
before a registration, and the registration runs on fresh counted seeds. It must state that ach_to_value cannot
confirm P. It must also state which rivals the counted tests cannot discriminate: R0 and R1 from P without the data
test, and R4 from P without the reliability-corrected statistic.

Rule 10b: this amendment needs its own `discovery_ledger.py --add` entry (orchestrator).
