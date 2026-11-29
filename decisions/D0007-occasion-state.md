# D0007 A test sitting's occasion state

Recorded 23 Nov 2026 (adopted 20 Nov 2026). Decided by the maintainer (David).

**Decision.** `OCC_SD = 0.32` in the release base: every item of one test sitting shifts the learner's logit by
`OCC_SD` times a standard normal draw per learner, day and domain, so two forms in one sitting share it and sittings
on different days do not.

**Sources.** The occasion share of person-level variance is about .06 (.03 to .08) in school-age maths tests:
Al-araida & Alshraifin (2022), grade 5, a generalisability study with a two-week retest (.075); Anderson, Alonzo &
Tindal (2013), easyCBM maths grades 6-8, one-week retest (.059); NWEA (2026), *MAP Growth Technical Report 2024-2025*,
grades 3-6 (at most .047 to .068); adult retests .063 to .09 (Schmidt, Le & Ilies 2003; Reeve, Heggestad & George
2005). With person SD sigma_P, `OCC_SD = sigma_P * sqrt(f / (1 - f))` gives 0.32 (0.22 to 0.37) on the logit scale.
The sizing was done blind to every model output.

**Check.** The same-day against one-week parallel-form retest drop reads .057 (SE .004) at this value, inside its
band [.03, .08], and no banded target was pushed out of its band.
