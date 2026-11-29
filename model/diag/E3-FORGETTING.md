# E3's forgetting law: the rival comparison

E3 (`model/estimator.py`) discounts each (learner, component)'s accumulated evidence by a factor r in [0, 1] over the
time since that component's last answer, so old evidence weighs less and the posterior returns toward the population
prior. Which law sets r is a rival choice (D0003): every sourced law is scored on the same worlds and targets, and the
most probable is the default. The default is ACT-R's law (D0016). This file is the comparison's record: how to run
it, what it scores, the verdict strings, how to amend it, its sources and its results.

## Running it

| what | command (from `model/`) | time |
|---|---|---|
| the whole comparison, on demand | `python3 diag/e3_forgetting.py --all --lanes 3` | several hours on 4 CPUs; up to 14 GB of memory (each scoring job up to 4.9 GB), so lanes x 5 GB must fit |
| one step | `--fitmodel S O`, `--fit FAMILY`, `--floor PLANT`, `--score FAMILY SEED OBS`, `--report`, `--table` | see the driver's docstring |
| the laws' arithmetic | `python3 diag/e3_forgetting.py --selftest` | seconds |
| the small configuration, on every push (CI) | `python3 checks/estimator_smoke.py` (from the repository root; the old name `checks/e3_smoke.py` runs it unchanged) | about 3 minutes |

`--all` runs every step in order and skips any output already on disk, so it can be stopped and restarted. World
caches and fitted models go to `EF_SCRATCH` (default `/dev/shm/e3forget`, RAM-backed); `diag/out/e3-forgetting/`
holds aggregates only: the fits, the floor plants, one JSON per scoring job, and `result.json` with the verdict and
every per-seed value. A re-run into the same folder reuses what is there, so a fresh comparison starts from an empty
`EF_OUT` (or moves the old outputs aside, as Amendment 1 did).

The full run is too slow and too large for a CI runner, so it is on demand. The choice is revisited at milestones,
not on every change: before each validated tag, if a mechanism or target it reads has changed since it was last
scored (a memory or forgetting mechanism, an item type or response model, an evidence indicator E3 reads, a dataset
for E3's recovery checks), it is re-run with every family on the then-current base, and the default moves if another
family becomes the most probable. Last scored: 23 Nov 2026, on the release base of D0002 (MCM re-scored the same day,
Amendment 1).

The state estimator's smoke test (`checks/estimator_smoke.py`, D0028; E3 is `current` in `checks/state-estimator.yaml`)
runs on every push: E3's default law is ACT-R's, the self-test passes, and one ACT-R scoring job
on the smoke world (400 learners, 50 days, seed 0, OBS_2PL 0) reproduces its reference readouts
(`checks/reference/e3-smoke-actr-seed0-obs0.json`).

## What is compared

**Families** (`FAMILIES` in the driver; laws in `model/e3_forgetting_laws.py`):

| family | law | constants | free settings |
|---|---|---|---|
| NONE | r = 1 | (control: no forgetting) | none |
| POW-WE | (1 + t)^-0.10, t in days | Wixted & Ebbesen 1991, Exp 2 | none |
| POW-FIT | (1 + t / u)^-b | the power form (Wixted & Ebbesen 1991; Wixted 2004) | u, b fitted |
| EXP-FIT | exp(-t / T) | the exponential form | T fitted |
| ACTR | p(m) ratio, m = ln sum age^-d_i, d_i = c e^(m_(i-1)) + a | Pavlik & Anderson 2005, Eq 4 and Table 1 ("Experiment"): a .177, c .217, tau -.704, s .255, h .025 across days; 15 s per answer within a day (the simulator's judgement, `world.G9_EV_S`); 24 traces kept | none |
| MCM | P = min(1, s_N) ratio, a cascade of 33 leaky integrators | Mozer et al. 2009, Eqs 3, 5, 6 and r = 9; the mixture equals the POW-FIT curve | none beyond POW-FIT's |
| RSIM | w exp(-t / (lam T1 (1 + S))) + (1 - w)(F + (1 - F) / (1 + t / (lam H))) | the simulator's own component memory on the release base (D0005, D0006) read through what E3 observes | w, lam |

A new family is added to `e3_forgetting_laws.make()` and `FAMILIES`, with its source in "Sources" below, by an
amendment.

**Fits.** Fit worlds: spent seeds 2 (OBS_2PL 0) and 3 (OBS_2PL 1), never scored. E3 (the flown configuration: item
pool eb 1, gap term step+dose@all) is calibrated on the calibration cohort with no forgetting; a family's settings
then maximise the next-answer log likelihood of E3's filter on the evaluation cohort of both fit worlds (Nelder-Mead,
two starts). The fitted law is used unchanged in every scoring job.

**Scoring.** Each family on spent seeds 0, 1, 39, 40, OBS_2PL 0 and 1 (8 worlds, release base): E3 calibrated with
the family's law, read on the evaluation cohort in W2 (the simulator's own answers), W1 with the practice term off
(planted static states) and W0 (E3's own model). Fourteen targets (seven per OBS_2PL setting; bands read as +-2
sigma): W2 80% coverage at 1+ and at 16+ answers (.75-.85), W2 bias at 16+ (-.10 to +.10), W2 ECE of P(s* > c)
against the 30-day criterion less the oracle's (-.03 to +.03), W2 mean residual on answers returning after 1-28 days
(-.03 to +.03), W1 coverage at 1+ (.75-.85), W0 coverage at 1+ (.75-.85). The targets are not independent, so the
posterior is sharper than the evidence (disclosed, not corrected). Scored with `diag/rival_score.py` (equal priors,
2,000 paired seed bootstraps).

**Detection floor** (all must pass before a score is read):
- F0: the laws' self-test (the MCM mixture reproduces its power curve to 2e-3 from 1 minute to 3 years) and
  rival_score's.
- F1: the fit recovers a planted law (power (1 + t/2)^-0.5, exponential exp(-t/14), RSIM w .6 lam .05, and none)
  from answers drawn from E3's own predictive on fit world seed 2: r at 1 and 7 days within .05, at 28 days within
  .10; in the null plant both POW-FIT and EXP-FIT fit r(28 days) >= .90.
- F2: a planted family (the targets' centres plus NONE's seed noise) comes top against the candidates.
- F3: NONE and a fast exponential (T = 1 day) differ by more than .02 on at least two of the five W2 readouts.

**Verdict strings** (fixed before the first run):
- `E3 FORGETTING: FLOOR FAILED; no default proposed` (F0-F2) or `E3 FORGETTING: TARGETS BLIND TO THE LAW; no default
  proposed` (F3);
- else `E3 FORGETTING: <top> CLEAR` (posterior >= .5 and P(top) >= .8) or `E3 FORGETTING: <top> LEADING, NOT CLEAR`,
  followed by `; ADEQUATE` or `; INADEQUATE AT <targets with |z| > 2>`.

## Registering an amendment

Any change to a family, a target, the seeds, the scoring or the verdict strings is an amendment, written here as a
new section ("Amendment N", dated) and committed alone before any run it governs. It states what changes and why,
what stays as registered, which outputs are set aside (moved to a dated subfolder of `diag/out/e3-forgetting/`, not
deleted), and its predictions. The results then follow in their own section, with any deviation from the amendment
listed before the numbers. A default that moves is a new D-record replacing D0016.

## Sources

Each copy was read in full or in the pages cited; none is committed.
- **Wixted, J. T., & Ebbesen, E. B. (1991).** On the form of forgetting. *Psychological Science, 2*(6), 409-415.
  doi:10.1111/j.1467-9280.1991.tb00175.x. Table 1 (p. 409): the six candidate forms; footnote 1 (p. 409): the power
  function written a(t + 1)^-b at t = 0; Exp 2 (pp. 411-412, Fig 2): face recognition after 1 hour to 2 weeks,
  f(t) = 2.7 t^-.10 in days, the only experiment at the days scale (POW-WE). Exp 1 and Exp 3 are seconds-long and
  are not used.
- **Wixted, J. T. (2004).** On common ground: Jost's (1897) law of forgetting and Ribot's (1881) law of retrograde
  amnesia. *Psychological Review, 111*(4), 864-879. doi:10.1037/0033-295X.111.4.864. pp. 866-869: the argument for a
  power form and against a single exponential; no constant taken.
- **Pavlik, P. I., & Anderson, J. R. (2005).** Practice and forgetting effects on vocabulary memory: An
  activation-based model of the spacing effect. *Cognitive Science, 29*(4), 559-586.
  doi:10.1207/s15516709cog0000_14. Eq 4 (p. 570); Table 1 (p. 572), "Experiment" column: a .177, c .217,
  tau -.704, s .255, h .025. Other data sets in the table refit a over .058-.300 and c over .143-.495 (not used).
- **Mozer, M. C., Pashler, H., Cepeda, N., Lindsey, R., & Vul, E. (2009).** Predicting the optimal spacing of study:
  A multiscale context model of memory. *Advances in Neural Information Processing Systems 22*, 1321-1329 (no DOI).
  Open copy: papers.nips.cc/paper_files/paper/2009/file/6bc24fc1ab650b25b4114e93a98f1eba-Paper.pdf (SHA-256
  23898592d5b448b84351cec36112397458091d80dc96f32ae17fe4af3c32527a, 9 pages; page numbers below are the PDF's).
  p. 4, Eq 3: x_i decays as exp(-Dt / tau_i); Eq 4 (the MTS rule it modifies): Delta x_i = eps max(0, 1 - s_(i-1)).
  p. 5: a power function A(1 + Bt)^-C as an inverse-gamma mixture of exponentials (unnumbered); Eq 5, tau_i = mu nu^i
  and gamma_i = omega xi^i / sum xi^j; N = 100 ("equivalent results ... for N = 50 or N = 200"); s_i the
  gamma-weighted mean of integrators 1..i; P(recall) = min(1, s_N); **Eq 6: Delta x_i = eps (1 - s_i)**, eps = 1 after
  a failed recall and eps_r > 1 after a successful one, with no floor. p. 6, Eq 7: the neural-net form, a gradient
  step on e_i^2 with e_i = 1 - m_i / Gamma_i (a signed error); P(recall) = min(1, m_N). pp. 6-7: items trained to
  criterion, then one test and a fixed number of study passes; mu, nu, omega, xi fitted to each forgetting function;
  eps_r = 9 "for all experiments, based on hand tuning". The paper does not say how the cascade stays bounded: its
  only bound is on the read-out, min(1, s_N).
- **RSIM's constants** are the simulator's own (`model/world.py` on the release base): D0005, D0006, the floor of
  `decay_to` and its spacing rule.

## Results, 23 Nov 2026: ACT-R clear

Development evidence on spent seeds. **Floor: passed.** F0 (MCM mixture error 1.7e-3); F1 (power plant fitted
u 2.06, b .512, error at 1 / 7 / 28 days .0001 / .003 / .005; exponential T 14.0, .0004 / .002 / .002; RSIM w .610,
lam .048, .002 / .010 / .012; null plant r(28) 1.000 for both fits); F2 (plant top, posterior 1.00); F3 (NONE and the
1-day exponential differ by .58, .65, .29, .023 and .013 on the five W2 readouts).

**Fits** (7.4 million answers): POW-FIT u 6.2e-6 days, b .0050 (at the search bound; a one-off drop to .94, then
almost flat); EXP-FIT T 20.5 days; RSIM w .674, lam .0263.

**Disclosed before the numbers were read.** MCM's mixture grid was changed from u-relative to a fixed range of time
constants (1e-4 to 1e5 days, 32 cells and one permanent integrator) after the POW-FIT fit was seen and before any MCM
job ran, because the fitted u put most of the mixture's weight outside the registered grid; F0 covers the fitted
setting. A container restart lost the RAM scratch mid-run; the caches were rebuilt with the same code and a recomputed
job equalled its committed copy in every readout.

| family | posterior [95%] | P(top) | W2 cov 1+ | W2 cov 16+ | W2 bias 16+ | W2 ECE - oracle | W2 gap resid | W1 cov | W0 cov | held-out NLL |
|---|---|---|---|---|---|---|---|---|---|---|
| ACTR | 1.000 [1.000, 1.000] | 1.00 | .799 / .798 | .790 / .789 | -.093 / -.094 | +.030 / +.038 (z +2.3) | +.011 / +.011 | .789 / .791 | .816 / .815 | .56425 |
| RSIM | .000 | .00 | .628 / .632 | .611 / .615 | +.139 / +.142 | +.061 / +.070 | -.001 / -.001 | .699 / .704 | .792 / .793 | .56422 |
| EXP-FIT | .000 | .00 | .601 / .601 | .576 / .576 | -.052 / -.052 | +.023 / +.028 | +.013 / +.013 | .691 / .695 | .793 / .790 | .56497 |
| POW-WE | .000 | .00 | .602 / .602 | .579 / .579 | +.035 / +.038 | +.036 / +.044 | +.011 / +.011 | .686 / .689 | .795 / .793 | .56404 |
| POW-FIT | .000 | .00 | .577 / .576 | .550 / .548 | +.089 / +.092 | +.054 / +.062 | +.010 / +.009 | .688 / .692 | .821 / .820 | .56338 |
| NONE | .000 | .00 | .307 / .308 | .236 / .235 | +.077 / +.082 | +.079 / +.081 | +.024 / +.024 | .563 / .571 | .793 / .791 | .57083 |
| MCM (floored error; set aside by Amendment 1) | .000 | .00 | .307 / .308 | .236 / .236 | +.078 / +.084 | +.079 / +.082 | +.024 / +.023 | .563 / .571 | .793 / .791 | .57079 |

Each cell is OBS_2PL 0 / 1, the mean over four seeds. Verdict: **"E3 FORGETTING: ACTR CLEAR; INADEQUATE AT
W2_ece_minus_oracle_o1"**. ACT-R stays top with any one target left out.

What it means:
- ACT-R wins on coverage by forgetting fast: after one correct answer it keeps .10 of the evidence at one day, .03 at
  7 days and .01 at 28, and nearly all of it within a day. E3 starts each day close to the population prior, and its
  80% intervals cover the simulator's state about 80% of the time; every slower law leaves E3 over-confident.
- It is not the best predictor of the next answer: POW-FIT is (.56338 an answer against ACT-R's .56425). The targets
  score E3's intervals and means against the simulator's state, not the next answer.
- Its bias at 16+ answers is negative (-.093, -.094): the means are pulled toward the prior, close to the .10 limit.
  It rarely claims mastery (about 195 claims a world reach P >= .95), and of those .18 fail the 30-day criterion.
- It is out of band at one target, the ECE less the oracle's at OBS_2PL 1 (+.038, z +2.3).
- It is about 2.5 times slower than a stateless law in a scoring job (499-777 s).
- MCM equalled NONE because the error of Eq 6 had been floored at 0, so P saturated at 1; Amendment 1 re-runs it.

## Amendment 1, 23 Nov 2026: MCM's Eq 6 as printed

Registered and committed before the re-run. The proceedings copy (Sources) prints Eq 6 with a signed error and no
floor; the floor of the first run was a reading made from a manuscript copy and is withdrawn. The corrected reading,
the only change: Eq 6 signed as printed (eps 1 after an error, 9 after a correct answer); P = min(1, s_N) as printed,
and floored at 0 because a signed error can drive s_N below 0 (a reading: the paper is silent there); the integrators
clipped at +-1e30 as a numerical guard for the float32 state. From the law alone, before any run: at r = 9 a correct
answer multiplies the error 1 - s by about -8 when the earlier strength has not decayed, so on a run of correct
answers s_N alternates above 1 and below 0, and E3's r between 1 and 0. It is run as printed, not repaired.
Unchanged: the mixture, r = 9, the ratio form of r, the targets, the seeds, rival_score's settings, the floor (F2 is
recomputed with the new MCM among the candidates) and the verdict strings. The first run's MCM jobs and result are in
`diag/out/e3-forgetting/mcm-floored/`. Each MCM job records how often each bound bound (`law_counts`). Predictions:
MCM top .03; the verdict unchanged .85; MCM below NONE .60.

## Results of Amendment 1

Run 23-24 Nov 2026. The verdict is unchanged: **"E3 FORGETTING: ACTR CLEAR; INADEQUATE AT W2_ece_minus_oracle_o1"**
(ACT-R posterior 1.000 [1.000, 1.000], P(top) 1.00). F2 recomputed with the new MCM: the plant comes top, posterior
1.000. Disclosed: a container restart during the run lost the RAM scratch; six MCM jobs were complete and kept, and
the two world caches still needed (seed 40) were rebuilt with the same code.

| readout (OBS_2PL 0 / 1) | MCM, Amendment 1 | ACTR |
|---|---|---|
| W2 coverage 1+ | .838 / .838 (z +1.5) | .799 / .798 |
| W2 coverage 16+ | .839 / .838 (+1.5) | .790 / .789 |
| W2 bias 16+ | -.261 / -.277 (z -4.3, -4.5) | -.093 / -.094 |
| W2 ECE - oracle | +.046 / +.052 (z +2.8, +3.1) | +.030 / +.038 |
| W2 gap residual | +.031 / +.032 (z +2.1, +2.2) | +.011 / +.011 |
| W1 coverage 1+ | .803 / .811 | .789 / .791 |
| W0 coverage 1+ | .795 / .792 | .816 / .815 |
| held-out next-answer NLL | .57988 / .58110 | .56385 / .56466 |

Log evidence: ACTR +30.8, MCM +1.3, RSIM -96.0, EXP-FIT -122.4, POW-WE -124.3, POW-FIT -170.7, NONE -968.2.

What it means:
- Read as printed, MCM is second, far behind ACT-R. Its coverage is in band, but its means sit well below the
  simulator's state (bias outside the .10 limit), its calibration and gap residual are out of band, and it predicts
  the next answer worse than no forgetting (NONE: .57083).
- The cascade does what the arithmetic said: over 92.4 million updates s_N ended above 1 after 61% and below 0 after
  31%, and the integrators reached the 1e30 guard on 9%. E3's r flips between 1 and 0, keeping and discarding a
  component's evidence in turn, and almost no claim reaches P >= .95 (0 and 2 a world). The coverage comes from
  discarding evidence, not from tracking forgetting.
- The paper updates an item a few times; E3 updates a component on every answer. A bounded variant of MCM would be a
  new rival, registered by an amendment.
- Predictions: MCM top (.03) no; verdict unchanged (.85) yes; MCM below NONE (.60) no (second; below NONE only in
  next-answer log loss).
