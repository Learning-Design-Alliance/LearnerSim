# D0016 E3's forgetting term: ACT-R's law, chosen by rival comparison

Recorded 23 Nov 2026 (adopted the same day under D0003, on the comparison in `model/diag/E3-FORGETTING.md`).

**Decision.** E3 (`model/estimator.py`) discounts each (learner, component)'s accumulated evidence over the time since
its last answer by ACT-R's law: r = p(m now) / p(m just after the last answer), with m = ln sum_i age_i^-d_i,
d_i = c e^(m_(i-1)) + a and p = 1 / (1 + exp((tau - m) / s)) (`e3_forgetting_laws.ACTR`). Constants a .177,
c .217, tau -.704, s .255, h .025 applied to the clock time across days, 24 traces kept per (learner, component), and
15 seconds of psychological time per answer the learner gave earlier the same day. `estimator.FORGET` holds it by
default; `estimator.set_forgetting(name or law)` installs any other rival (`none`, `pow`, `exp`, `mcm`, `rsim`), and
`set_forgetting(None)` restores ACT-R. E3 imports nothing from outside this repository: the law E3 carried before
this decision is not here.

**Sources.** Pavlik, P. I., & Anderson, J. R. (2005). Practice and forgetting effects on vocabulary memory: An
activation-based model of the spacing effect. *Cognitive Science, 29*(4), 559-586.
doi:10.1207/s15516709cog0000_14. Eq 4 (p. 570); Table 1 (p. 572), "Experiment" column. The 15 seconds per answer
within a day is the simulator's judgement (`world.G9_EV_S`), not the paper's, and 24 traces is the simulator's
approximation (`world.G9_NMAX`).

**Evidence.** Seven families scored on 14 targets (E3's 80% coverage, bias, calibration against a 30-day criterion
and gap residual on the simulator's own answers; coverage with the practice term off and on E3's own model), spent
seeds 0, 1, 39, 40 at OBS_2PL 0 and 1, release base (D0002), with a detection floor that passed. Registered verdict:
**"E3 FORGETTING: ACTR CLEAR; INADEQUATE AT W2_ece_minus_oracle_o1"**, posterior 1.000 [1.000, 1.000], P(top) 1.00.
Log evidence: ACTR +30.8, RSIM -96.0, EXP-FIT -122.4, POW-WE -124.3, POW-FIT -170.7, NONE -968.2 (MCM, then read
with a floored error, -967.8). MCM was re-scored on the published equations (Amendment 1): MCM came second (log evidence +1.3), with its bias, calibration and gap residual out of band; the verdict was unchanged. ACT-R moves
E3's W2 coverage at 1+ answers to .799 / .798 and with the practice term off to .789 / .791, both into the .75-.85
band.

**Disclosed with it.**
- It wins by discounting evidence fast: after one correct answer it keeps about .10 at one day, .03 at 7 days and
  .01 at 28, so E3 starts each day close to the population prior.
- It is not the best predictor of the next answer: POW-FIT is (.56338 against .56425 an answer on held-out worlds).
- Its bias at 16+ answers is -.093 / -.094, within the .10 limit but toward the prior.
- It claims mastery far less often (about 195 claims a world reach P >= .95), and of those .18 fail the 30-day
  criterion.
- It stays out of band at one target, the ECE less the oracle's at OBS_2PL 1 (+.038, z +2.3).
- It runs about 2.5 times slower than a stateless law in a scoring job.
- The 15 seconds per answer within a day was not varied; it sets how much ACT-R keeps within a day.
- The 14 targets are not independent, so the posterior is sharper than the evidence.

**Revisited.** Provisional, like every rival choice under D0003: not re-scored on each change, but re-run with every
family before each validated version or release if a mechanism or target it reads has changed since it was scored
(`model/diag/E3-FORGETTING.md`, "Running it"). The default moves when another family becomes the most probable.
