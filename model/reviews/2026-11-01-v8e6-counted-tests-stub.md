# v8e6: counted-test stub (committed alone, before any exploration that computes it; PROCESS §10)

v8e6 = v8e5 with the value–self-concept coupling re-fitted: w_B, φ_I, a_V and the self-concept module's S and τ, w_Pu
by history matching (`hm_motivation.py`, `out/HM-MOTIVATION.md`) against v8e5's calibration rows plus K39's EY1 (latent
r(β, value) .59–.85, ages 8–9) and value stability .43–.80 (K40 correction). On the W1b base (GUESS_NO_RETRIEVAL = 1).
No v8e6 statistic below has been computed by any exploration at this commit; `v8e5_explore.py` and `hm_motivation.py`
read calibration rows only.

## Counted test

**VS6** `V8E6_VS6_within_ar`: within-person carry-over of maths value at a 17-week lag (K40 VS6; Paschke 2025, ages 8–10,
two samples, AR-only RI-CLPM, median .46 over 9 intervals). Model form: latent value `w.value[:, MATHS]` recorded at
school days 0, 85, 170, 255, 340 (17-week spacing; the summer between days 179 and 180 has no value update); the
cohort's lag-k autocovariance c_k averaged over all wave pairs at lag k (k = 1, 2, 3); for a random intercept plus
AR(1), c_k = σ_I² + φ^k σ_w², so **φ = (c₂ − c₃) / (c₁ − c₂)**. Band **.17–.76** (K40, rule b). Pass: pooled mean
over the counted seeds in band and ≥ 4 of 5 in band; null-first against the v8e5 configuration (if the null passes,
the paired shift must be in the predicted direction, see below, on ≥ 4 of 5). Design match: ages and domain match;
the source's waves are self-report latent scores, the model's are latent values (no readout needed for an AR on true
scores, as the source's latent model); counted.
**Predicted direction:** relaxation alone at ρ .05/week gives about .42 over 17 weeks (K40, derived); v8e6 raises w_B,
which ties value to self-concept's slower drift, so φ is predicted to rise relative to the v8e5 null. Not fitted: ρ
is held at .05, φ_I is fitted on the one-year stability (VS9), a different statistic (zero-order, two-wave).
t = 1.

## Report-only (and why)
- VS13 within-person SC → value (sign): the source's lag is one year; the model has three annual points only.
- VS9 / VS10 (one-year stability): VS9 calibrates φ_I; VS10 is the same statistic.
- VS1–VS5, VS15: the model has no lesson-level state term.
- EV1 (adolescent bands), EY1 (calibration), AT4 and NW-h (no-harm: carried on the W1b base).
- CC2/CC3, VP3/VP3b, HT1, r(π, volume): the choice channel is unchanged (v8e7).

## Natural zeros
w_B, w_Pc, w_Pu, a_V, e_S (as v8e4/v8e5); q_V, q_S held. Not natural zeros: S, τ, φ_I (edge rule applies).

## Amendment 1 (2026-11-01; committed alone, before any model run computes VS6)

The registered estimator φ = (c₂ − c₃)/(c₁ − c₂) is too imprecise: on a synthetic random-intercept AR(1) panel it
returned .12 for a planted .20 at n 40,000 (checks.V8E6Stats). Replaced, under the same model, by the first-difference
form: differences remove the intercept, and the lag-1 correlation of successive differences is −(1 − φ)/2, so
**φ = 1 + 2 ρ_Δ**, with ρ_Δ the cohort mean of lag-1 cross-products of centred differences over their mean square.
Synthetic recovery at N 1,500 (50 panels): .20 → .203 (SD .024), .46 → .464 (.024), .70 → .704 (.025). Band, waves,
pass rule and prediction unchanged. Reason: precision on synthetic data only; no model value of VS6 exists.
