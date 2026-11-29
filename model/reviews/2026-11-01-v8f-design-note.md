# v8f design note: value as trait + state (not a registration; nothing run)

## Why (v8e6 withdrawn; PREREGISTRATION "v8e6: withdrawn")
v8e2–v8e5's value relaxes weekly (ρ .05) toward a target whose parts are themselves persistent (β drifts over ~36 weeks,
class warmth is permanent, the intrinsic part is AR at φ_I .86/week). That double smoothing makes value one slow
process, so the sources' young-age pattern cannot be met without loosening targets:
- cross-sectional latent coupling with self-concept .64–.80 (K39; Paschke's stable parts .70–.89);
- one-year stability .43–.80 (K40 VS9; Arens Grade 5→6 .54);
- within-person carry-over ≈ .46 at 17 weeks (K40 VS6, RI-CLPM), small within-person cross-lags (VS13: SC → value
  positive, value → SC ≈ 0);
- achievement → value small (≈ .1; K25 Garon-Carrier, adjusted for ability; the ability control itself pending).
These are an RI-CLPM's facts: a stable trait part that carries the coupling and a within-person state part with its own
carry-over and small cross-lags.

## Mechanism (proposed; one switch `V8F`, default 0, on V8E2/V8E4/VALUE_UNITS/V8E5)
value = SIG0 · (T + S), no relaxation of the sum.
1. **Trait T** (per learner and domain): relaxes slowly, ρ_T per week (half-life ≈ 1–2 years), toward
   w_T z(β̄) + w_C z(P̄_class) + √(1 − w_T² − w_C²) e, with β̄ a slow average of self-concept (the self-concept trait;
   its own half-life ≈ ρ_T) and e a fixed idiosyncratic interest (own stream). It carries the coupling (EY1) and the
   class warmth (C2).
2. **State S**: weekly AR(1) at φ_S, innovations √(1 − φ_S²)·(c_S z(β − β̄) + c_P z(P − P̄_class) + √(1 − c_S² − c_P²) η):
   within-person deviations of self-concept and perceived support, plus noise (own stream). φ_S is the within-person
   carry-over (VS6 by construction an RI + AR process, so VS6's estimator is design-matched).
3. **Share**: var(T) : var(S) = h : 1 − h (h the trait share); one-year stability ≈ h·stab(T) + (1 − h)·φ_S^36.
Consumers (effort a_V, test effort b_V, choice, quitting, gaming via VALUE_UNITS) read value as now.

## Constants and the rows that set them (calibration, pooled {0, 1, 2, 3, 4, 9})
| Constant | Range | Row (band) |
|---|---|---|
| h | .3–.9 | value stability .43–.80 (K40 VS9) |
| w_T | 0–.95 | EY1 latent r(β, value) .59–.85 (K39) |
| w_C | 0–.4 | C2 class support .16–.76 |
| c_P | 0–.6 | within-class r(P, value) .18–.29 |
| φ_S (weekly) | .80–.99 | VS6 .17–.76 at 17 weeks (K40; or held at .955 = .46^(1/17) if VS6 is counted) |
| ρ_T, c_S | held | ρ_T: half-life 1.5 years (judgement, in f); c_S: VS13 sign (positive) |
Locked rows from v8e6 (PREREGISTRATION): ach → value (registered uncontrolled .09–.14 unless the ability control is
sourced first), r(SC, pre) (.35–.45 until its conversion is applied as its own correction).

## Tests (to stub, committed alone, before exploration)
Candidates: **VS6** counted with φ_S held at the source's median (then VS6 tests whether the rest of the model leaves
the state's carry-over where the source has it: .17–.76); **VS13** SC → value within-person sign at a one-year lag
(model has three annual points; needs ≥ 3 waves: start, end of year 1, end of year 2: borderline, likely report-only);
**VS8** CLPM-minus-RI-CLPM AR difference (.12–.56), not fitted by any constant (counted-eligible if the RI-CLPM fit
is implemented and checked on synthetic panels). No-harm: AT4 and NW-h are the patterns to watch.

## Order
Design review (blind to results; cheap) → stub → implement behind V8F with checks (RI + AR by construction; switch off
reproduces the base) → calibration → registration → pre-run review → seeds 32–36.
