# Re-derivation 1: the top of the constants worklist (PROCESS §20 rule 4)

3 Nov 2026 (Denver), claude/unspecified. I did not set any of these constants. I re-derived them from their sources or
fit records. Scope is the top seven of `python3 constants_registry.py --worklist` (KC_HALF, GOAL_SCALE, V8E2_A, V8E2_C,
V8E2_SIGMA, V8E2_TAU, V8F_H), plus SC_A and SC_C, which had no recorded origin.

**Blindness.** I was not blind. The worklist prints each entry's record, and constants.yaml and world.py give the
values. What I could keep independent was the computation itself: the Arens table was re-read from the paper, and the
Tatel abstract was re-read from PubMed. Every fit and algebra step was recomputed in a scratch script
(a working copy, kept out of the repo).

**Read and not read.** I read world.py, constants.yaml, [PREREGISTRATION.md](../../PREREGISTRATION.md) (the sections named below), README.md (v5b,
v5b2), reviews/ (the files named below), target-ages.json, out/DC-A-SWEEP.txt, out/run-v5b2-seed0.txt, and
K14, K40 and H2. I opened nothing under a private research folder of the programme or under
`a separate study`. No simulation was run. No PDF is in the repo; the Arens author version sits
in the working copy (`.../working copy/lit/rederive/arens/`).

Verdict key: **yes** means the number follows from its source or fit record as that record states it. **partly** means
the arithmetic follows but the quantity, population or target does not match. **no** means the record does not produce
the number.

---

## 1. KC_HALF = 195.0 (world.py 376): partly. The arithmetic follows; the quantity does not.

**Source, re-checked.** Crossref confirms DOI 10.1037/bul0000481: Tatel & Ackerman, *Psychological Bulletin* 151(6),
696–736, 2025-06. The full text returned 403 (doi.apa.org), so I read the abstract only (PubMed 40455501). It says:

> "The extent to which procedural skills involving motor components decay … A search led to the inclusion of 1,344
> effect sizes from 457 reports. Random-effects metaregression models were computed with retention interval as a
> predictor … mean differences in SD units grew stronger by 0.08/month for accuracy-based performance measures … With
> lack of use, half of initial skill acquisition performance gains were lost after approximately 6.5 months for
> accuracy …"

**Arithmetic.** 6.5 months × 30 days = 195.0. Using the mean month length (30.44 days) gives 197.8. The difference is
immaterial.

**What the source measured.** The time at which the meta-regression puts the mean loss at half of the initial
acquisition gain. It is an *effective*, population-level quantity under non-use, taken from a linear-in-months
regression of SD-unit change. The skills are procedural skills "involving motor components" from training studies; the
abstract frames them in terms of organisational effectiveness and refresher training. Sample ages are not in the
abstract (not found). Nothing here is a school-age cognitive knowledge component.

**What the model uses it as.**
- At build and at each new cycle (865, 2172), it is the starting half-life of a hyperbolic decay of the gain above a
  floor: factor (1 + t_prev/h)/(1 + t_now/h), with floor max(theta0, FLOOR_FRAC·peak) (decay_to, 1244).
- At each lesson, the half-life is reset to KC_HALF·exp(BETA_LAMBDA(A − ENC_MID)) (1294).
- Successful retrieval multiplies it by 1 + SP_G2(1 − R), and failure by SP_FAIL (1125).
- It is also M1S's reference scale (1120).

So 195 is a *base* parameter that encoding and spacing rescale, and the floor truncates. The model's effective time to
lose half the gain is a model output, and it is not 195. It differs in form (hyperbolic above a floor, against the
source's linear fit), in quantity (base against effective), and in population (adult procedural-motor training against
ages 8–11 school knowledge).

**What it should be.** No value can be read off this source. KC_HALF has to be **re-fitted**, together with SP_G2, so
that a model *output* matches a target:
1. Age-matched rows: P13_summer_loss, SU1 and SU5, and H2 R1 layer 3 ("about 67–75% retained at 1 year"). That last
   figure is quoted from H2 §R1; I did not re-read its sources.
2. Tatel's 6.5 months may be kept only as an off-population check. It must be computed on the model the same way the
   source computed it: a linear fit of SD-unit loss on months of non-use for components left unpractised.

Role should be `fitted`, not `sourced`. I agree with the existing match `no`. Flags kept.

---

## 2. GOAL_SCALE = 0.3 (world.py 616): no. The fit record does not produce 0.3 on G1.

**Fit record.** README "v5b: goals behind behaviours" and world.py 151 say one factor (0.3) on every
motivation-to-behaviour link, "calibrated on G1". The only committed points are v5b (the links unscaled, i.e. 1.0) and
v5b2 (0.3) (`out/run-v5b*.txt`, `out/patterns-v5b*.json`; the factor was introduced in versions/world_v5b2.py). There
is **no grid, no selection rule and no centre**.

**Result at [sealed] (out/run-v5b2-seed0.txt).** G1_map [sealed], G1_pap [sealed], G1_pav −[sealed]. The real values are [sealed], [sealed] and
−.14, and the bands (target-ages G1R) are .05–.21, .02–.18 and −.22 to −.06. G1 *fails* at 0.3 ("V5B: 0 OF 6"). The
README's own reading is that the factor "brought the amounts of gaming and harvesting near their real rates and
restored self-concepts, but not the relations' sizes". So 0.3 was chosen on G2_share (.026; Baker et al. 2004, a
middle-school sample of 70 in one lesson; target-ages OFF) and on self-concept recovery, not on G1.

**Mechanics.** G1 is a goal–achievement correlation, and GOAL_SCALE reaches it only indirectly, through behaviour.
PREREGISTRATION "G1 as the source measured it" attributes the remaining G1 gap to goals barely moving (start-to-end rank
r .97–1.00), which the scale cannot fix. G1 has since been re-stated as G1R (PALS reporting noise); G1R fails 0/4 on
base and on v8e2.

**Quantity.** One dimensionless multiplier on 9+ logit and log-rate links (1338, 1475, 1572, 1579, 1580, 1721, 1729,
1740, 2263). No source measures it.

**What it should be.** Record the role as `judgement` (selected by eye for G2_share and self-concept recovery at v5b)
until it is re-fitted. A re-fit needs a registered grid (for example 0–1.0), a centre-aimed rule (§20 rule 2) and rows
the scale actually moves: G2_share (OFF age), G1R_map/pap/pav (PART), H1 and S1. It must be done on the current stack,
not v5b2.

---

## 3. V8E2_A = 0.40 (world.py 444): partly. The record states the value; its targets are gone.

**Fit record.**
1. The v8e2 registration set range .05–.60 (step .05), targets DC1, DC2 far, DC3 far and DC3 near ≤ .150, and the rule
   "the setting nearest every band's centre".
2. The v8e2 seed-0 record used "a reduced search … not the full registered grid". A was listed as "unchanged and in band:
   A .3". Every committed v8e2 calc file (reviews/v8e2-calc/) has A .3, so **A was never varied at v8e2**.
3. The v8e4 pre-run record (pooled over {0,1,2,3,4,9}) says: "At v8e2's constants … four rows miss … **Set:** … A .40".
   Committed files show A only at .30 and .40. The record gives the chosen point's rows (DC2 far −.051, DC3 far −.110,
   DC3 near .131, all in band) but not the other points tried or the centre distance.

So .40 follows from the v8e4 record as a result. It does not follow from the registered rule, because no grid is shown.

**Refit on grades (PREREGISTRATION "DC rows on grades: A refit result", out/DC-A-SWEEP.txt).** Across A ∈ {.15 … .40},
DC2 far is −.213 to −.244 and DC3 far is −.251 to −.271. Every A leaves the far rows out. The far contrast is
insensitive to A, so no A qualifies.

**Targets since then.**
- The source is Marsh et al. 2015: midterm grades, ages 14–15, 5–6 domains (target-ages OFF).
- The blind review (reviews/2026-11-04-dc-bands-blind-review.md) found none of the DC bands stands for this harness.
  Under, DC2 and DC3 are report-only, DC1 is re-stated to −.06 to +.08, and DC4 to −.05 to +.15.
- The age-10 test source puts DC2_far at ≈ 0 ("no band with a sign is supported").

So the rows A was fitted to are now report-only.

**Quantity.** A·RHO_SELF is a structural weekly weight on (mean far standing − own) (1976, 1988). The DC rows are
multiple-regression paths on noisy, collinear tests. The two differ in kind (see SC_A below).

**What it should be.** A is currently **not identified** by any counted or calibration row. Either:
- re-fit it on a registered grid against an age-10, test-based far-contrast row, once one is registered (the blind
  review's "≈ 0, no sign" would put a natural-zero arm at A = 0 in scope); or
- relabel it a judgement and run its zero arm.

Until then, .40 is a carried value from a superseded target.

---

## 4. V8E2_C = 0.0 (world.py 444): no (never fitted). The value itself is defensible.

**Fit record.** Same registered range (−.12 to .12, step .02) and the same targets as A. Every committed v8e2 and v8e4
calc file has C 0.0, and both records list C 0 as unchanged. **C was never searched.** It is the no-assimilation case
carried over from the v8e2 pre-check.

**Sources.**
- The re-stated DC1 band is −.06 to +.08 at age 10 (blind review: maths–science −.028, derived +.032 and −.087).
- Marsh 2015 (K14 DC1) gives −.014, +.048 and +.086.
- No source in the repo puts a near path above +.09.

A zero structural weight is inside every one of these, though this is a direction argument. Structural and regression
paths are different quantities (see SC_A).

**What it should be.** Keep 0. Record the role as `judgement` (natural zero, no assimilation). Name its zero arm as
satisfied by construction. Remove the "fitted" grid claim, or run the grid against the re-stated DC1 (−.06 to +.08,
centre +.01) on the current stack.

---

## 5. V8E2_SIGMA = 2.0 (world.py 443): partly. A first-in-band point, fitted to a superseded band.

**Fit record.** The registered grid is σ .50–3.00 (step .25), jointly with τ. The v8e2 pre-check explored four (σ, τ)
points and λ at full size, seed 0: (2, 52), (1.5, 52), (1.75, 40) and (2, 36). The calc files match these. (2, 36) was
taken as "every K14/K25 calibration row in band". The seed-0 record keeps "σ, τ, λ, S as the pre-check". v8e4 pooled
kept σ 2. So 2.0 follows from the record as the **first explored point with every row in band**. It is not a grid fit,
and it is not centre-aimed.

**Targets then and now.**

| Row | Band at fit | Band now | Value at fit | Note |
|---|---|---|---|---|
| r(SC readout, pre) | .35–.45 (K25 judgement) | .27–.44 (centre .355); within-class row report-only | .40–.41 seed 0; .408 pooled (v8e4) | Re-derived blind to .29–.46, converted to the model's test reliability (PREREGISTRATION "Target correction" and "Correction applied on its own") |
| RE1 | .08–.20 | .08–.20 | .124–.137 | target-ages PART |
| RE4 coefficient | .35–.65 | .35–.65 | .50 | Marsh 2024, ages 11–16, "lower ends apply"; target-ages OFF |
| RE4 r | .55–.80 | .55–.80 | .58–.60 | as RE4 coefficient |

Under the current band r(SC, pre) is still in band, but it sits about .05 above the centre and within .03 of the upper
edge.

**Quantity.** The scale of the stable/drifting residual in self-concept's attractor (S·σ·R). No source measures it.

**What it should be.** Re-fit σ and τ jointly on the full registered grid, on the current stack (v8f r7 / v8g c1), not
v8e2/v8e4. Targets:
- r(SC readout, pre), band .27–.44, centre .355;
- RE1, band .08–.20, centre .14;
- RE4 rows at the lower end of their bands, or report-only, since they are off-age.

Use a centre-distance rule. The current value is not wrong on its face; the re-fit decides.

---

## 6. V8E2_TAU = 36.0 (world.py 443): partly, as V8E2_SIGMA

**Fit record.** Grid 12–72 weeks, step 4. Only 36, 40 and 52 were explored (calc files). 36 is the pre-check point,
kept at v8e2 and v8e4.

**Quantity.** The residual's AR(1) time constant in weekly updates (rho = exp(−1/τ), 1964). At 36 updates a school year,
τ 36 gives a lag-1-year autocorrelation of e^−1 ≈ .37 for the residual alone. Self-concept's year-to-year stability
(RE4 r) is a model output and is not set by τ alone.

**What it should be.** Re-fit jointly with σ, against the same rows. RE4 is the row that identifies τ, and it is
off-age (ages 11–16; K14 says younger children are less stable, so the lower end applies). The re-fit should therefore
aim RE4 r at the lower part of .55–.80, or treat RE4 as report-only and say that τ is then weakly identified.

---

## 7. V8F_H = 42.0 (world.py 480): partly. The table checks out; the conversion does not.

**Source, re-checked.**
- Crossref confirms DOI 10.1037/edu0000313: Arens, Schmidt & Preckel, *J. Educ. Psychol.* 111(4), 663–684, 2019.
- I read the peDOCS author version (urn:nbn:de:0111-pedocs-174751) in full, Table 2 and Method. Its sample: BiKS-8-14,
  N 2,116, Hesse and Bavaria, waves at the end (May–July) of Grades 5–9 from 2008, so about ages 11–15.
- Table 2, maths intrinsic value (first coefficient of each cell), latent factor correlations:
  - lag 1: .541, .538, .516, .640 (mean .559);
  - lag 2: .380, .459, .524 (mean .454);
  - lag 3: .380, .412 (mean .396);
  - lag 4: .323.
- These match K40 §4.1.

**My fits on the lag means.**

| Form | T | S | φ | H = 36 ln2 / −ln φ | Lag-4 fit |
|---|---|---|---|---|---|
| T + Sφᵏ, exact on lags 1–3 | .322 | .423 (occasion part .254) | .559 | **42.9** | predicts .363, observed .323 |
| T + (1 − T)φᵏ, least squares on lags 1–3 | .391 | — | .285 | 19.9 | — |
| T + (1 − T)φᵏ, least squares on lags 1–4 | .342 | — | .363 | 24.6 | — |
| T + Sφᵏ, least squares on lags 1–4 | .085 | — | .80 | 112 | — |

So H 42–47 reproduces the exact three-part fit (φ .55; .59 is Paschke's carry-over), and it is **not robust to the
form**. This agrees with the K40 correction and with the H-match review's resampling range of 17–58.

**What the model uses it as.** H is the per-update half-life of two exponential moving averages (1023–1027):
- β̄, of the self-concept part β − β_ach;
- C, of the class support mean.

The derivation treats 2^(−36/H) as the trait's annual autoregression. That is true only if the EMA's input is white
noise from week to week, and it is not.
- β − β_ach is self-concept's residual part: S·σ·R relaxed at RHO_SELF .10, with R an AR(1) at τ 36 weeks.
- I simulated an EMA at H 42 applied to that cascade (stationary, 36 updates a year, ignoring attribution hits). Its
  lag-36 autocorrelation is about **.84**, not .55. Across H 17 to 78 the range is .71 to .91.
- The input alone already gives about .50, and an H of about 6 would be needed to reach .56.
- C's input (the class mean of support, whose class part is permanent) is near-constant, so H barely matters for C.

The source's φ therefore maps onto the model's value lag profile only through the whole value equation (√h·T + c_S r +
c_P … + rest·S, with T also carrying a fixed e). H is not that φ.

**Population.** Grades 5–9 (about 11–15) against model ages 8–11. Paschke (Grades 2–4) is the age-matched source; its
± 1 SE spans H ≈ 29–91 (review).

**What it should be.** H cannot be read from the source. **Re-fit H** on the model's simulated value lag profile, and
make it a fitted constant, against:
- VS9, value year-to-year stability at ages 8–12, band .43–.80 (target-ages ON);
- VS11 (r(4)/r(1), Arens, report-only), or VS10 (.50–.59, Arens Grade 5→6, off-age) as a check;
- VS6 carry-over (.17–.76, Paschke ages 8–10), since H is listed as VS6-sensitive.

Keep the 30/78 judgement arms until then. Role: `sourced` → `fitted` (or `judgement` while held).

---

## 8. SC_A = 0.296 and SC_C = 0.062 (world.py 391): recorded origin found; the algebra holds, the map does not; no effect on the stack

**Origin (previously "no record").** reviews/2026-10-31-v7w-draft-registration.md (Change, item 2): "K = a·RHO and
KN = c·RHO, with a and c fixed by algebra from K14's centre ratios before any run. Solving c/(1 + a − c) = +.05 and
(a/2)/(1 + a − c) = .12 gives a = .296 and c = .062." The draft review (reviews/2026-10-31-v7w-draft.md) confirms the
algebra: D = 1/.81 = 1.2346, a = .2963, c = .0617.

**My check.** D = 1/(1 − 2f + n) with n = .05 and f = .12 gives a = .2963 and c = .0617. **Yes**, the algebra holds.

**The targets the algebra inverts.** K14 DC3 gives near/matching −.05 to +.15 (centre +.05) and far/matching per far
domain −.25 to −.05 (centre −.15). Its sources are Marsh 2015: near −.02 and +.08, far −.11 and −.09.
- +.05 is the near band's centre.
- **−.12 is neither the far band's centre (−.15) nor the source mean (−.10).** I found no record of where −.12 came from
  (not found).
- The same algebra gives a .400, c .067 at the band centres, and a .241, c .036 at the Marsh means.

**Quantity mismatch** (blocking item B1(a) in the draft review). The algebra sets *structural* weights on standings of
practice accuracy. DC3 is a *regression* ratio of self-concept on four noisy, collinear tests. On the null, structural
+.25 / −.375 read as observed +.55 / −.45. The targets are also grade-based, at ages 14–15. So the inversion does not
produce a model whose DC3 hits .05 / −.12.

**Status on the stack.** The constants are read only when SC_V7W = 1 and V8E2 = 0. On base (SC_V7W 0) the tuple at
1961 is evaluated but k_far and k_near come from KAPPA_SELF and KAPPA_NEAR. On v8f-r7 and v8g-c1, V8E2's own A and C
are used. v7w3, the only run of the switch, used SC_A .8 and SC_C −.05 by OVERRIDE (v7w3 review M5). So .296 and .062
are **superseded pre-run defaults with no effect on any adopted or candidate configuration**.

**What they should be.** Nothing on the stack depends on them. Keep them, but record them as `judgement`:
pre-registration algebra, superseded by the v7w3 calibration (.8, −.05), and off-stack. If SC_V7W is ever run again,
set the defaults to the v7w3 calibration values or re-fit them. Verdict: partly (the algebra yes; the target and the
quantity no).

---

## Summary

| Constant | Value | Verdict | Action |
|---|---|---|---|
| KC_HALF | 195.0 | partly (195 = 6.5 × 30; the quantity is wrong) | Re-fit with SP_G2 on age-matched retention rows (P13, SU1, SU5, H2 R1 layer 3); Tatel only as an off-population check computed the source's way; role → fitted |
| GOAL_SCALE | 0.3 | no (no grid; G1 fails at 0.3; chosen on G2_share and self-concept) | Role → judgement; re-fit on a registered grid against G1R_*, G2_share, H1, S1 on the current stack |
| V8E2_A | 0.40 | partly (v8e4 record states .40, no grid shown; its target rows are now report-only; on grades insensitive) | Not identified: register an age-10 test-based far row and re-fit, or relabel judgement with a zero arm |
| V8E2_C | 0.0 | no (never searched) | Keep 0 as judgement (natural zero, inside the re-stated DC1 −.06 to +.08) |
| V8E2_SIGMA | 2.0 | partly (first in-band point among four explored; fitted to the superseded .35–.45 band) | Joint grid re-fit with τ on the current stack against r(SC, pre) .27–.44 (centre .355), RE1, and RE4 (off-age, lower end) |
| V8E2_TAU | 36.0 | partly (as σ; only 36, 40 and 52 explored) | As σ; RE4 identifies τ and is off-age |
| V8F_H | 42.0 | partly (Arens Table 2 verified; H 42.9 reproduces only the exact 3-part fit; the EMA conversion assumes white input, and the model's trait autocorrelation at H 42 is about .84 a year) | Re-fit on the model's value lag profile (VS9 .43–.80, VS6, VS11); role → fitted |
| SC_A, SC_C | .296, .062 | partly (the algebra holds; the far target −.12 is unexplained; the structural-versus-regression map is wrong; off-stack) | Relabel judgement and off-stack; superseded by v7w3's .8 / −.05 |
