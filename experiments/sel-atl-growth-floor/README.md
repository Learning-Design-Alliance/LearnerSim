# sel-atl-growth-floor: detection floor for approaches to learning on growth (ATL_GROWTH)

Pre-registered in `preregistration.md` (its own commit, before any result). Scripts: `floor.py` (docstring holds
the design) and `formal_screen.py`. Results: `out/floor.json`, `out/formal-screen.json`. The per-run files
(`out/runs/`) are not committed.

## The switch

`ATL_GROWTH` (default 0) in `model/world.py` multiplies each learner's learning rate in `rate()` by
`atl_mult(pi) = exp(ATL_G z(pi))`, with z taken over the cohort and `ATL_G` 0.05 by default when the switch is on.
Off is byte-identical (`checks/test_atl_growth_identity.py`). Invariants (`checks/test_atl_growth.py`, Hypothesis):
off and `ATL_G` 0 return the release rate; the multiplier is positive, centred (mean log 0), monotone in pi with the
sign of `ATL_G`, and invariant to shifting or rescaling pi; the rate keeps its bounds; the planted multiplier
correlates with pi with the sign of `ATL_G`. Formal screen (SymPy, all four true): G1 mean log multiplier 0; G2
ratio between two learners exp(g (z_i - z_j)); G3 first-order gain change G r (1 - theta/L) g z; G4 mean multiplier
exp(g^2/2) (1.0013 at 0.05, 1.005 at 0.1, 1.020 at 0.2).

## Result (4 development seeds, 1,500 learners each; the study's statistic, errors-in-variables)

The study: +0.036 [+0.021, +0.051] SD of next-year maths per SD of rated approaches to learning (ECLS-K:2011,
grades 4-5; UNDECIDED against its margin).

| arm (`ATL_G`) | read | minus NULL |
|---|---|---|
| NULL (0, the release) | +0.094 [+0.075, +0.112] | |
| G05 (0.05) | +0.120 [+0.100, +0.138] | +0.026 [+0.004, +0.046] |
| G10 (0.10) | +0.129 [+0.112, +0.147] | +0.035 [+0.015, +0.055] |
| G20 (0.20) | +0.140 [+0.119, +0.159] | +0.046 [+0.026, +0.067] |
| NEG10 (-0.10) | +0.081 [+0.064, +0.097] | -0.013 [-0.032, +0.008] |
| CAL (-0.316, from the line) | +0.003 [-0.012, +0.018] | -0.091 [-0.110, -0.071] |

Verdicts: **ATL PLANT RECOVERED WITH ITS SIGN**; **NEGATIVE PLANT NOT READ AT ATL_G -0.10**; **THE STATISTIC RISES
WITH ATL_G**; **RELEASE READS ABOVE THE STUDY'S INTERVAL**; **CALIBRATED PLANT READS OUTSIDE THE STUDY'S INTERVAL**.
Pre-test split-half reliability .81-.86.

Reading. The switch moves the statistic with its sign, so the floor holds for a positive plant. But the release
already reads +0.094, about 2.6 times the study's value: conscientiousness pi reaches growth through effort, optional
practice and quitting, and that is more than the study allows. The response to `ATL_G` is not linear (it flattens
above 0 and steepens below it), so the straight line through the five arms put the calibrated plant too far down;
interpolating between NEG10 and CAL, the study's interval corresponds to `ATL_G` about -0.27 to -0.18. A negative
`ATL_G` would offset routes that already exist rather than add a mechanism. The simulated rating is pi read with
reliability .653; a real rating whose valid part is less than all of pi would read lower, and that is a rival to a
negative multiplier that this floor cannot separate.

Calls scored (chance it is right): PLANT .8, right; NEG .8, wrong; SLOPE .95, right; RELEASE NOT SEPARATED .4, wrong
(the release read above); CAL .6, wrong. Brier .24. G1-G4 true, as called.

## Suggested wave-7 use (undecided evidence: wave 7 should fit it with a band that includes 0)

- Parameter range: `ATL_G` [-0.30, +0.05]. It holds 0 (the release), the interpolated `ATL_G` for the study's
  interval, and a small positive margin.
- Target band: the statistic in [0.00, +0.08] (the study's interval widened). The release at +0.094 is outside it, so
  scoring this band asks wave 7 to weaken pi's existing routes to growth or to use a negative `ATL_G`. Which one
  should be read from the effort and optional-practice targets, not from this band alone.
