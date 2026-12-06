# Summer use: design note (4 Nov 2026; before any code or run)

Status: **design, not a stub.** Prompted by rule 8 on M1F (memory.md §11; PREREGISTRATION "Stub M1F", rule 8 result).
Source: a literature note, "Proposed mechanism" and its pattern table.

## The gap

The model's summer is decay of each component's gain above a floor (`decay_to`, world.py 1183). With no use over the
break, on spent seed 0 at N 500 (base; r5 is the same to two decimals):

| Statistic (K15) | Model | Target |
|---|---|---|
| SU1, SD of true summer change ÷ SD before | .189 | .20–.35 |
| SU2, share whose true level rises | 0 | .10–.30 |
| SU3, monthly SD of change, summer ÷ school year | .716 | 1.5–2.5 |
| SU5 true, r(year gain, summer change) | −.947 | −.65 to −.20 |
| P13, summer loss in SD | .169 | .05–.35 |
| P13r, loss ÷ year gain | .216 | .05–.35 |

Every learner loses, and the loss is nearly a fixed multiple of the year's gain. The sources show summers that vary
for reasons other than the year's gain, and mostly not for reasons of background: SES and home explain about 1–9% of
summer change (K15 1.3, 1.5, 1.6).

## Mechanism (flag `SUMMER_USE`, default 0; nothing drawn on the main stream)

1. **A trait, drawn once at build:** u_i = ρ_H · z(h_i) + √(1 − ρ_H²) · ε_i, with ε_i on its own stream
   ([seed, 9940]), so every other draw is unchanged. ρ_H = .25, fixed: with summer change also driven by the year's
   gain, it leaves SES and home under 10% of summer change (SU4), the K15 bound. Not fitted.
2. **Use over the break** (first version, two parameters):
   - learners in the top US_SHARE of u use maths over the summer (users); the rest do not;
   - a user's maths components are each used once in the break with probability ½ (spread over the 84 days): the
     component's `last_prac` moves to that day, so its decay restarts there (the refresh K15 describes);
   - and gains US_G · (1 − θ/L) on that use, the same saturating form as practice.
3. **Persistence.** u_i is fixed, so the third-year branch's second summer reuses it (Atteberry & McEachin r .10–.65
   across summers; computable only on the two-summer branch, patterns.py 196).

## What is calibrated and what is tested

- **Calibration (labelled so):** US_SHARE and US_G, fitted to SU2 (share rising, .10–.30, centre .20) and P13 (keep it
  inside .05–.35; it is carried, so this is a guard too). Two parameters, two rows.
- **Counted tests (not fitted):**
  - SU3, monthly SD ratio 1.5–2.5;
  - SU5_true_r, −.65 to −.20;
  - SU1, .20–.35 (partly tied to SU2 through the spread, so its weight as a test is stated, not assumed: rule 8
    computes how much SU1 moves when SU2 is hit).
- **Guards:** P13, P13r, SU4 (≤ .10, SES and home), the standing harm rule.
- **Report-only:** the cross-summer correlation on the branch; DF1.

## Rule 7 (one number?)

Summer use is a distribution (a trait), not one value; the use probability per component (½) and the gain's form
are single values. K15 gives no evidence on either; they are the first version's simplifications, stated.

## Open questions for the adversary and the review

- Is a top-share threshold (users vs non-users) the right form, or a continuous dose (use ∝ u)? K15 1.6: 22–30%
  gain, which a threshold reproduces directly; a dose spreads change more smoothly.
- Does fitting SU2 make SU1 or SU3 pass by construction?
- Should the gain apply to all maths components or only those taught in the year (use is review, not new learning)?
- Interaction with M1F: under M1F half-lives are longer, so refresh matters less and gains matter more.

## Revision after the cross-model adversary (reviews/2026-11-03-adversary-summer-use.md)

Each point checked against `decay_to` and the note; all four main points accepted.

- **A dose, not a rank cutoff.** A cutoff makes SU2 ≤ US_SHARE by construction, so fitting SU2 at .20 just sets the
  share of users. Replaced: each learner's number of summer uses of maths is Poisson with mean
  λ_i = US_RATE · exp(US_SD · u_i − US_SD²/2) (mean US_RATE in the population); a draw of 0 is genuine non-use, and its
  share is not set directly. Each use picks one maths component the learner practised during the year (`last_prac ≥ 0`),
  uniformly, on a uniform day of the break: its decay restarts from that day, and it gains US_G · max(0, 1 − θ/L).
  Draws on the [seed, 9940] stream only.
- **Gains only on practised components** (summer use is review, not new teaching), and the gain is clamped at zero above
  L (the adversary's sign point).
- **ρ_H is a choice made with SU4 in view**, so it is labelled a choice, and SU4 stays a guard that can fail: summer
  change also depends on the year's gain and the floor.
- **P13 is calibration, not a guard,** once it is used to fit; P13r rides with it (shared denominator) and is
  report-only.

**Parameters:** US_RATE and US_G calibrated on SU2 (.20) and P13 (.20, the centre of .05–.35); US_SD fixed at 1.0 in
advance (a log-normal dose with a coefficient of variation of about 1.3, a plain choice, no source); ρ_H .25 fixed.
**Counted tests:** SU3, SU5_true_r, SU1. Rule 8 has to show on spent seeds, before any counted run, that each can fail
once the calibration is met: compute them across the calibrated region's edges, not only at its centre.

**The settling evidence** (adversary §4): time-use records linked to repeated component-level assessments around a
summer. None is in the repository (repo-memory, 4 Nov: ECLS-K:2011 is described in DATASETS.md but not registered;
NWEA MAP not accessible). Recorded as a data gap, not a blocker.

## Rule 8 result (4 Nov 2026; traces/summer_use_grid.py, r5, spent seeds 0–1, N 500; traces/summer_use_grid.json)

US_RATE 0–32 × US_G .02–.4. Where the calibration rows are met (SU2 ≈ .17–.24, P13 .13–.17, inside .05–.35):

| seed, rate, gain | P13 | SU2 | SU1 (.20–.35) | SU3 (1.5–2.5) | SU5_true_r (−.65 to −.20) |
|---|---|---|---|---|---|
| 0, 4, .2 | .160 | .170 | .193 | .742 | −.881 |
| 0, 16, .1 | .129 | .208 | .198 | .759 | −.815 |
| 0, 2, .4 | .127 | .218 | .205 | .787 | −.845 |
| 1, 4, .2 | .167 | .168 | .215 | .830 | −.866 |
| 1, 16, .1 | .128 | .236 | .215 | .831 | −.774 |

- **The counted tests can fail, and on this design they do:** SU3 stays at .74–.83 and SU5_true_r at −.77 to −.88 across the
  calibrated region. They approach their bands only where P13 turns negative (a mean summer gain: rate 32, gain .4 gives
  SU3 1.33–1.49, SU5 −.21, P13 −.41 / −.47). SU4 stays ≤ .10 everywhere (guard holds).
- **Not stubbed.** Registering it would register a known failure (rule 8).
- **Diagnosis by arithmetic.** SU3 = (SD_summer / 2.76) / (SD_year / 9). With SU1 ≈ .19–.21 and SU3 ≈ .72–.81, the SD of
  the individual school-year gain is ≈ .86 of the spring level's SD; SU1 .25–.30 with SU3 ≈ 2 implies ≈ .4–.5. So the
  model's school-year gains are about 1.7–2× too heterogeneous for K15's summer ratios, and summer loss, being
  proportional to recent gain, inherits that spread (SU5 near −1). The next question is the school year's gain dispersion,
  not the summer: repo-memory on gain-spread patterns and sources is running.

## Measurement check (4 Nov 2026; traces/summer_use_measure.py, traces/summer_use_measure.json): not a real miss, in part

K15 defines "true" as each learner's expected score on the form. The rule-8 grid used mean θ over all 8 maths
components; year 1 teaches 5 and form 1301 tests those 5. r5, spent seeds 0–1, N 500:

| | SU1 (.20–.35) | SU3 (1.5–2.5) | SU5_true_r (−.65 to −.20) | year-gain SD ÷ level SD (NWEA .39–.46) |
|---|---|---|---|---|
| no use, mean θ (8) | .186 / .210 | .716 / .808 | −.940 / −.953 | .848 / .844 |
| no use, mean θ (taught 5) | .203 / .229 | .731 / .825 | −.939 / −.951 | .902 / .902 |
| no use, expected score | .232 / .245 | .820 / .845 | **−.602 / −.616** | .921 / .946 |
| use (4, .2), expected score | .253 / .268 | .893 / .924 | −.576 / −.572 | .921 / .946 |
| use (16, .1), expected score | .253 / .269 | .894 / .926 | −.533 / −.516 | .921 / .946 |

- **SU5's near −1 was mostly the measure**, not the model: mean θ is linear in the level, while the expected score
  compresses gains where the response curve flattens. On K15's definition SU5 is inside its band with no summer use.
  M1F's rule-8 verdict ("out of reach") rested on the wrong measure and is re-run on the corrected harness.
- **SU1 passes** on the expected score.
- **SU3 still fails (.82–.93),** because the school-year gain is spread ≈ 2× too widely (.92–.95 of the level SD against
  NWEA's .39–[sealed]: K15 §[sealed], K21 §[sealed], repo-memory 4 Nov). That is the known P8b fan (STATUS: P8_pre_gain [sealed] against
  −.25 to .10, "out of reach"; out/FAN-ABLATION.md), not a summer mechanism.
- **Also corrected:** `SU5_obs_r`'s day-0 sitting tested only the components taught by day 0; it now tests the summer's.
- **Harness correction (prospective, report-only keys):** patterns.py SU keys now use the expected score (SU_R = 10
  sittings on branches); the θ versions are kept with a `_theta` suffix, and `SU_year_gain_sd_ratio` is added.
- **Summer use with expected scores:** SU2 drops to .10–.14 at the settings that gave .17–.24 on θ, so its calibration
  moves; its useful tests are SU1 and SU5 (both already in band without it), and SU3 waits on the fan. Summer use is
  therefore not the next step: no counted test it could pass is failing without it except SU2, which is calibration.

## CORRECTION (4 Nov 2026): the expected-score table above is not valid

The expected-score helper branched the world for each of its R sittings, and `branch` copies the run's random
stream, so all R sittings were one sitting. In the trace nothing advanced the stream between the before and after
scores, so the two shared one sitting's noise exactly; in the harness the stream advanced, so their noise was
independent (harness, seed 0: SU2 .27 and SU1 .37–.46 with no summer use, which pure decay cannot produce). Neither is an
expected score. Fixed in both: sitting r draws from its own stream [seed, 9950, r] at every time point, so the noise
averages over R and is common to before and after. The table and the conclusions drawn from it (SU5 −.60 on the
expected score; SU1 passing) are withdrawn until the fixed trace and harness runs report. Lesson for PROCESS: a
"mean of R draws" from copies of one stream is one draw; check that the replicates differ.
