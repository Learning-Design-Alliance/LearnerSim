# P8_pre_post: design-match check before calling it structural

History matching (out/HISTORY.md:43, :48) lists P8_pre_post as a structural candidate: band [sealed]–[sealed], 0/360 runs in band, observed [sealed]–[sealed], base .890.

## 1. Target
- Band: patterns.py:32 (.40–.70). This is still the band originally registered at [PREREGISTRATION.md](../../PREREGISTRATION.md):22, "Year 2, maths tests at start and end: r(pre, post)". The source given there is Simonsmeier et al. 2022, r = .53.
- What that source measured: a meta-analysis of 8,776 effect sizes. It reports the mean pretest–posttest correlation (rP+ = .534) and r(pretest, normalised gain) = −.059 (I3-attachment-transitions.md:153-158; A-learner.md:170).
  - The notes were read from the abstract only. Test forms, reliabilities and intervals are not recorded, nor whether the same test was given twice.
  - The pretests measured domain-specific prior knowledge, typically of content about to be taught. The instruments were mixed and often short and researcher-made ([PREREGISTRATION.md](../../PREREGISTRATION.md):309-311).
- Already corrected: [PREREGISTRATION.md](../../PREREGISTRATION.md):307-317 ("Correction to P8", 2026-10-30) says the harness's analogue is a standardised test given twice. It cites MAP Growth maths fall–spring r = .85–.89 and winter–spring .88–.92 for grades 3–8 (NWEA Technical Report 2025, Table 7.10).
  - P8a was marked "target in doubt" (also STATUS.md:87; README.md:524-535; PROCESS.md:286). It was excluded from the consolidation decision ([PREREGISTRATION.md](../../PREREGISTRATION.md):1219).
  - **BANDS was never updated.** history.py:49 therefore scored the old band.

## 2. Harness
- pre: `W.test_score(w, W.MATHS)` at day 180, right after the summer decay (patterns.py:1336-1339).
- post: the same call after day 359 (patterns.py:1368). The statistic is `corr(pre, post)` (patterns.py:1371).
- `test_score` (world.py:1776-1825):
  - 40 items with `form=None`, so each learner and each occasion gets a fresh random draw: effectively parallel random forms.
  - The pool is the components taught so far: components 0–4 at pre and 0–7 at post (world.py:1781). Post therefore adds three components that pre did not cover.
  - Item difficulty is N(0, .3) per component plus N(0, .6) per item (world.py:1786).
- Error per item:
  - effort noise ZETA × N(0, .6) = .24 logit (world.py:1793, :374);
  - IDIO_SD .35 (world.py:1799);
  - a Bernoulli draw.
- No occasion-level error at all. The test-day shock (state, engagement, TEST_SD) is applied only when RIVAL contains "A" (world.py:1794-1795). a working note not in this repository and hm2.sh never set RIVAL.
- The learner-level parts of tau (value, π, class incentive) persist across occasions, so they add true-score stability.
- Reliability: SIG_retest_r compares the same fixed form given two school days apart (patterns.py:1326-1331). It is .936–.951 at base and .87–.98 across history runs. That is at or above the project's own registered bound of .86–.94 ([PREREGISTRATION.md](../../PREREGISTRATION.md):324).
- Interval: 180 school days. On the calendar (world.py:474-475) that is day 336 to about day 585, roughly 8 months. That is a fall–spring analogue: MAP's fall test comes about 26 days after the start of school and its spring test 39 days before the end (K15-summer-learning-loss.md:89).

## 3. Design differences
**Against Simonsmeier (the band in BANDS)**
- Reliability. Short researcher-made tests are less reliable than the model's test at about .95. Disattenuating, .89 / .945 ≈ .94. At an assumed reliability of .6–.7 on each occasion, that gives an observed r of .56–.66, inside the band. This one difference alone can account for the gap. The source's reliabilities are unknown (abstract only), so this is an assumption.
- Pretest of content not yet taught: floor effects and low variance push r down in the source. The model's pretest covers content already taught.
- Estimator: an average across heterogeneous studies, not one cohort.
- Interval: many sources are short interventions, which would raise their r. So this difference works against the explanation, but it is not enough to offset the others.

**Against MAP (the corrected target)**
- Same construct, standardised test, a similar 7–8 month interval, and grades 3–8 against the model's "year 2". These match.
- The model has no occasion-level error, which pushes its r up slightly. Its retest of .94–.95 sits just above the registered .86–.94.
- Post covers a wider pool than pre, which pushes r down. MAP is vertically scaled.
- Net: base .881–.896 against .85–.89. 177/360 history runs fall in .85–.89 and 342/360 in .82–.92.

## 4. Process (n/a)
The original band does not match the harness design. Under the corrected target the model is in or at the edge of the band. No missing mechanism is indicated.

## 5. Verdict: TARGET/HARNESS MISMATCH
- Proposed correction: set the P8_pre_post band in BANDS to MAP fall–spring, [sealed]–[sealed], as already recorded at [PREREGISTRATION.md](../../PREREGISTRATION.md):307-317, or keep P8a excluded as target in doubt and drop it from history matching.
- Disclose it under the correction rule (PROCESS.md:252-258): prompted by this failure, applies from now on, and the history verdict stays as recorded.
- Caveat: the rule requires a literature strand that checks the source's design. The MAP figure is cited only in [PREREGISTRATION.md](../../PREREGISTRATION.md):314 and README.md:533; no note verifies Table 7.10 (reliability, grade, the fall/spring window). Write that note before adopting the band.
- Secondary: the model's retest is a little too high (no test-day error). v7a2's TEST_SD = 0.4 was the registered remedy.
- P8_pre_gain (reachable in 30/360 runs, so not structural) carries its own harness mismatch, which should be checked separately. It uses raw post − pre across different item pools on a proportion-correct scale, where Simonsmeier used normalised gain.
