# D0011 Worked-example load

Recorded 23 Nov 2026 (adopted 23 Nov 2026), under D0003.

**Decision.** `R188_RED = 2`, `R188_KNOWN = 4`, `R188_TAU = 0.0`, `R188_RED_C = 32.0` in the release base (form H2-KS
at KS32). On an assisted attempt, the steps the learner already knows add a redundancy load after capacity
(`R188_RED = 2`), and a step counts as known once the model's known state says the learner can execute it
(`R188_KNOWN = 4`).

**Sources.** Kalyuga, S., & Sweller, J. (2004), Measuring knowledge to optimize cognitive load factors during
instruction, *Journal of Educational Psychology*, 96(3), 558-568, pp. 560-565 (a step counts once it can be
executed); Kalyuga et al. (2001, 2003) for the cost of integrating redundant guidance.

**Evidence.** Twelve rival forms were scored on the same base and seeds after reading the five worked-example articles:
H2-KS at KS32 had probability .55 [.47, .62] and was best in 100% of resamples; the next were .12, .11 and .06. It
still misses P4_novice ([sealed], z [sealed]). The choice changes under an age reading and when `R188_RED_C` is held to Rey
& Buchwald's anchor (at most 3.04). KS32 is the top of its grid (8, 16, 32), so higher values are screened next and
the default moves if a higher one wins. The grids are judgement.
