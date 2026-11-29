# v8f-r2: value as trait + state, redesigned per the design review; stub (t = 0). Committed alone, before
# any v8f implementation or exploration.

## Mechanism (switch `V8F`, default 0; on the stack V8E2 + V8E4 + VALUE_UNITS + V8E5)
- **Self-concept's non-achievement part** β_sv = β − β_ach, with β_ach a draw-free shadow of β's weekly update using its
  accuracy terms only (own, far and near comparisons; same `ok` mask, RHO_SELF and scale). β_sv carries the residual
  S·σ·sc_resid and the attribution hits (AB_BETA), which keeps mindset's route to value (AT4). At build β_ach = β −
  S·σ·sc_resid(0), so β_sv starts at its stationary expectation.
- **Trait** β̄ = EMA of β_sv per weekly update, half-life **H = 42 updates** (held; K40 4.1: value's slow part ≈ .55–.59 a
  year over 36 updates → 42–47; report-only arms at H 30 and 78, verdict must not differ), initialised at β_sv(0).
  Class part C_t ← C_t + k (ẑ(P̄_class) − C_t), C_0 = 0, same k = 1 − 2^(−1/H). Fixed interest e ~ N(0, 1) (stream
  seed + 7801). T = w_T ẑ(β̄) + w_C C + √(1 − w_T² − w_C²) e.
- **State** S: weekly AR(1), S ← φ_S S + √(1 − φ_S²) η (stream seed + 7800), white innovations only; at SUMMER_AT a summer
  step S ← φ_S^12 S + √(1 − φ_S^24) η (84 days ≈ 12 weeks). S(0) ~ N(0, 1).
- **Value** (weekly, after self-concept, ẑ the weekly cohort z per domain):
  value = SIG0 · [√h ẑ(T) + c_S ẑ(resid(β_sv | β̄)) + c_P ẑ(P − P̄_class) + √(1 − h − c_S² − c_P²) ẑ(S)].
  Bounds: h + c_S² + c_P² ≤ 1; w_T² + w_C² ≤ 1. No relaxation of the sum (the v8e6 double smoothing is removed).
- Consumers unchanged (effort a_V, test effort b_V, choice, quitting, gaming via VALUE_UNITS); a_V refitted.

## Calibration (pooled {0, 1, 2, 3, 4, 9}, full size; selection: every row in band, then nearest to the centre of
## EY1, VS6 and stability; ties broken by fewest constants moved from v8e5)
| Constant | Range (step) | Row (band) |
|---|---|---|
| h | .20–.90 (.05) | value stability .43–.80 (K40, standing correction) |
| w_T | 0–.92 (.04) | EY1 latent r(β, value) .59–.85 (K39) |
| w_C | 0–.40 (.04) | C2 class support .16–.76 |
| c_P | 0–.50 (.05) | within-class r(P, value) .18–.29 |
| c_S | 0–.70 (.05) | EY4 within-person occasion r(β, value) .55 median (K39 EY4, Paschke .33–.77), waves 85–340 centred on each learner's four-wave mean |
| φ_S (weekly) | .70–.98 (.02) | VS6 within-person 17-week carry-over: target .46, band .17–.76 (K40), first-difference RI-AR on waves 85–340 |
| a_V | 0–1.0 (.05) | effort on value \| SC .25–.45; r(effort, pre) .25–.35 (condition) |
Constraints that must hold (not fitted): ach → value .09–.14 (uncontrolled, design-matched, standing), r(SC, pre)
.27–.44 (converted, from v8f), self-concept rows (DC, BF, RE, DV1), RE2, P2-SC flag, DC3 near ≤ .150. Dropped as a
row: SD(value) (SIG0 by construction).

## Counted tests: none (t = 0; design review F3)
VS6 is calibration (φ_S fitted); VS8 follows from stability and VS6 by an identity; VS13 has three waves, the first a
build draw. Verdict = calibration replication on 32–36 + no-harm (section10). Labels "ADOPTED (calibration and no-harm
only)" or NOT ADOPTABLE / NOT ADOPTED.

## Reported (not counted)
The 36-update within carry-over (two time scales, K40 .22–.59), VS6 per interval, VS8, r(π, value) (K38 .26–.50), EV1,
the v8e5-null attribution arm, the choice-channel rows (v8e7).

## Disclosures
The design review's toy (pure value equations) shaped this form and predicted every row interior; its numbers are
predictions, not calibration. Locked rows (v8e6 note) stand as corrected: stability .43–.80, r(SC, pre) .27–.44, ach →
value uncontrolled .09–.14. Seeds: read 0–31; counted 32–36 (unspent).

## Amendment 1 (r3; 2026-11-01; committed alone, before any exploration with c_A)

History matching on the r2 form (33 points × seeds 0–1, `out/HM-V8F.md`): no compatible setting. Two rows miss at every
point, in opposite directions: ach → value .01–.07 (band .09–.14; value now carries almost no achievement) and r(SC, pre)
.44–.54 (band .27–.44; value carries self-concept's non-achievement part, which through effort drives attainment).
Every other row is reachable. **Change:** value gains an achievement share, c_A ẑ(β_ach), with h + c_S² + c_P² + c_A² ≤ 1
(c_A range 0–.50, step .05), fitted to ach → value .09–.14. **Added constraint row** (not fitted): r(value readout α .80,
pre) **.06–.32** (rule b over Garon-Carrier Grade 1/2/4 observed .13, .11, .22 and Lepper 2005 grades 3–8 .27; K25 1.2,
1.3). a_V's range extends to .15–.60 (the effort-on-value row .25–.45 still bounds it). t stays 0.

## Amendment 2 (r4; 2026-11-01; committed alone, before any exploration of the test-effort weights)

HM r3 (`out/HM-V8F-R3.md`): r(SC, pre) .44–.54 and r(value, pre) .27–.56 miss almost everywhere; a probe at the best
point (spent seeds 0–1) brought both into band by halving either ZETA or the test-effort weight on value. K42:
the value behind test-taking effort is the importance of the test itself (r ≈ .78), not subject value; the model's .65
weight of subject value in test effort has no source, and subject value's direct path to a score is ≈ 0 (K35 PF2).
**Change:** at a test sitting, effort's motive = b_V ẑ(value) + b_I m, with m a per-learner test-importance trait
(N(0, 1), fixed, stream seed + 7802). b_V: range 0–.65 (step .05), a natural zero (no source sizes subject value → test
effort; zero arm if it fits within a step of 0). b_I: range 0–1.0 (.05), fitted to **TE3** (K42: score on test-effort
readout α .80 given self-concept readout, per SD, .015–.21; ages 14–18, disclosed). **Constraint rows (not fitted):**
**TE1** r(test-effort readout, score) .05–.30 (K42) and **PF2** value's direct path to the post-test given SC and pre
−.10 to +.06 (K35). ZETA unchanged (it governs practice too). t stays 0.
