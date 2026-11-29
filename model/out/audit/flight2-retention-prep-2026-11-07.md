# Flight 2 retention prep: half B structure and the floor past 28 days (7 Nov 2026)

Flight 2 (retention over weeks) flies on KDD Cup Algebra I 2006-07 half B. This file does two things before its
registration. It counts half B's structure from non-outcome fields only, and it rehearses floor rule version 3, with
two amendments, on the spent corpora bin by bin out to 28-56 and 56+ days. It does not write the registration.

**Verdict: NOT READY: the floor fails in the 28-56 day bin on spent half A.** Half A is the same course, year and
schedule as half B. Its 20 null worlds read +.0076 [+.0031, +.0122] there, outside ±.005. Best-LR's misfit causes most
of it, not noise: the systematic part is +.0071 on the plain family and +.0104 on the slopes family. The 56+ bin fails
too, on width, and its systematic parts sit at the ±.0025 edge. The pooled statistic over every return (gap of at least
1 day, out to 260 days on half B) passes on both corpora. A per-bin endpoint past 14 days does not pass on half A.

The priors were committed before anything ran: `out/ledger/prior-flight2-retention-prep-1107.json`, in an earlier commit.
The verdict rule written there decides the verdict above.

## 1. Half B structure (non-outcome fields only)

Code: `reflight_halfa_structure.py --corpus algebra0607 --half B`. Output: `out/reflight-halfb-structure-algebra0607.json`.

**The guard.** It uses the same guard as half A's count. The header is checked against the 19 KDD names. The
script reads six fields: learner, Problem Name, Problem View, Step Name, First Transaction Time and KC(Default). It
asserts that none of them is an outcome field, both before streaming and on the loaded frame. Pass 1 reads field 2 only.
Pass 2 keeps half B's learners with `awk` before `cut`, so no half-A row and no outcome byte reaches Python. The learner
id file is kept beside the raw file in the working copy.

**The raw file.** Its MD5 is 0123660549c5cff5ebf351705d6c14e4 and it is 546,631,752 bytes. Both match
`data/data-sources.json`.

**Plumbing check.** The modified script re-counted half A into the working copy. Every block of the committed half-A file
came out identical. The new `long_gap_positivity` block was added beside the old ones, so no existing block changed.

| | half A (spent) | half B |
|---|---|---|
| raw rows / learners | 1,071,313 / 647 | 1,199,071 / 691 |
| KC-null share | .205 | .202 |
| after filters (before the deferred outcome filter): rows / learners | 851,236 / 635 | **957,236 / 675** |
| items / KCs / KC combinations | 287,211 / 477 / 1,238 | 325,642 / 474 / 1,258 |
| median days per learner | 156 | 175 |
| timestamp span (days) | 7,847 (5 rows of 3 learners with gaps of 365 d or more) | 276 (none) |
| returns (gap of 1 d or more) | 91,948 | **103,845** |
| share of returns past 28 d / past 56 d | .145 / .074 | **.147 / .072** |
| statistic v2 positivity, registered 1-28 d: learners / gap rows | 592 / 76,105 | 643 / 85,974 |

Half A's 5 rows with gaps beyond a year come from a few timestamps years off the course dates. They sit in half A's 56+
bin and are too few to move it. Half B has none: its longest gap is 260 days.

Gap bins on the KC combination. "v2 kept" is statistic version 2's positivity. Each learner's gap rows in a stratum count
only when that learner has a same-session row (under 1 hour) in the same stratum. For every bin, those same-session rows
are paired on any return of the (learner, combination); this is the registered pairing with the 28-day cap lifted.

| bin (days) | half B rows | learners (5+ rows) | v2 kept: learners / gap rows | half A v2 kept | B / A |
|---|---|---|---|---|---|
| 1-3 | 15,964 | 517 (464) | 516 / 15,450 | 468 / 14,017 | 1.10 |
| 3-7 | 41,576 | 634 (617) | 632 / 40,182 | 586 / 35,907 | 1.12 |
| 7-14 | 19,198 | 606 (564) | 605 / 18,718 | 574 / 16,086 | 1.16 |
| 14-28 | 11,844 | 581 (517) | 581 / 11,646 | 543 / 10,101 | 1.15 |
| **28-56** | **7,788** | **512 (417)** | **511 / 7,746** | 466 / 6,468 | 1.20 |
| **56+** | **7,475** | **414 (347)** | **414 / 7,390** | 374 / 6,680 | 1.11 |

The gaps of half B's 56+ rows are 62, 70, 91, 121, 161 and 245 days at the 10th, 25th, 50th, 75th, 90th and 99th
percentiles. Half A's are nearly the same. **The two halves have the same schedule.** Half B has 10-20% more rows in
every bin, so a floor rehearsed on half A speaks for half B's instrument. Positivity is not the problem in any bin.

## 2. Floor rule version 3, amended, by bin (spent half A and bridge06)

Code: `reflight_floor_v3_longbins.py`. Aggregates: `out/audit/flight2-retention-prep-2026-11-07.json`. The script fits
no new world. It re-scores the v3 rehearsal's 20 nulls (10 plain, 5 slopes, 5 itemfreq) and its phi .15 / .3 / .6
worlds on new row selections. Plumbing check: the registered 1-28 d context reproduces the v3 rehearsal's pooled mean
and phi .3, and each short bin's phi .3, to 0. Compute was under 1 core-minute.

The rule is applied in full in each bin:
- **Nc (N-centring):** the pooled mean of the 20 nulls, with its t-CI, lies inside ±.005.
- **Ncal (N-calibration):** the SD across worlds divided by the median bootstrap SE lies in [0.8, 1.25], and at most 3
  of the 20 CIs exclude 0.
- **Fam (family clause, amendment 1):** each family's mean systematic part, T(p_true − pred), lies inside ±.0025.
- **S and K:** S needs phi .3's CI below 0. K needs phi .15 and phi .6 below 0, with T monotone in phi.

Short bins use the v3 rehearsal's per-bin construction. The long bins and "all returns" use the uncapped pairing
defined in the prior.

### Half A (same course and schedule as half B)

| bin | learners / gap rows | null pooled mean [t-CI] | SD/SE; CIs ≠ 0 | systematic: plain / slopes / itemfreq | phi .3 T [CI] (truth) | Nc | Ncal | Fam | S, K | **floor** |
|---|---|---|---|---|---|---|---|---|---|---|
| registered 1-28 | 592 / 76,105 | +.0003 [-.0011, +.0016] | 1.07; 1 | +.0009 / .0000 / +.0006 | -.086 [-.093, -.079] (-.107) | ✓ | ✓ | ✓ | ✓ | **PASS** |
| 1-3 | 468 / 14,016 | -.0011 [-.0033, +.0012] | **0.75**; 0 | -.0002 / +.0001 / +.0002 | -.038 [-.053, -.023] | ✓ | ✗ | ✓ | ✓ | FAIL (conservative SE) |
| 3-7 | 586 / 35,904 | -.0014 [-.0034, +.0007] | 1.08; 1 | +.0004 / -.0009 / +.0006 | -.085 [-.093, -.079] | ✓ | ✓ | ✓ | ✓ | PASS |
| 7-14 | 574 / 16,084 | +.0012 [-.0017, +.0042] | 0.96; 1 | +.0016 / +.0003 / -.0005 | -.106 [-.120, -.092] | ✓ | ✓ | ✓ | ✓ | PASS |
| 14-28 | 542 / 10,101 | **+.0045 [+.0011, +.0079]** | 1.14; **5** | **+.0027** / +.0005 / +.0010 | -.118 [-.132, -.104] | ✗ | ✗ | ✗ | ✓ | **FAIL** |
| **28-56** | 466 / 6,468 | **+.0076 [+.0031, +.0122]** | 1.15; **5** | **+.0071 / +.0104** / -.0019 | -.136 [-.150, -.120] (-.198) | ✗ | ✗ | ✗ | ✓ | **FAIL** |
| **56+** | 374 / 6,680 | -.0019 [**-.0063**, +.0025] | 1.04; 1 | **-.0028** / -.0016 / -.0022 | -.197 [-.216, -.180] (-.241) | ✗ | ✓ | ✗ | ✓ | **FAIL** |
| all returns (1 d+) | 597 / 89,259 | +.0007 [-.0006, +.0020] | 1.03; 1 | +.0009 / +.0001 / +.0002 | -.102 [-.108, -.094] (-.122) | ✓ | ✓ | ✓ | ✓ | **PASS** |

### Bridge06 (thin past 28 days: 1,487 and 1,219 kept gap rows)

| bin | learners / gap rows | null pooled mean [t-CI] | SD/SE; CIs ≠ 0 | systematic: plain / slopes / itemfreq | Nc | Ncal | Fam | S, K | **floor** |
|---|---|---|---|---|---|---|---|---|---|
| registered 1-28 | 1,092 / 83,457 | -.0013 [-.0025, -.0001] | 1.00; 2 | -.0006 / -.0003 / -.0017 | ✓ | ✓ | ✓ | ✓ | **PASS** |
| 1-3 | 772 / 14,678 | -.0017 [-.0034, .0000] | **0.65**; 0 | .0000 / -.0017 / -.0014 | ✓ | ✗ | ✓ | ✓ | FAIL (conservative SE) |
| 3-7 | 1,058 / 47,398 | -.0012 [-.0027, +.0003] | 0.98; 1 | -.0008 / -.0002 / -.0019 | ✓ | ✓ | ✓ | ✓ | PASS |
| 7-14 | 940 / 14,077 | -.0013 [-.0044, +.0019] | 1.21; 3 | -.0004 / +.0002 / -.0025 | ✓ | ✓ | ✓ | ✓ | PASS |
| 14-28 | 744 / 7,304 | +.0012 [-.0016, +.0040] | 0.81; 0 | +.0009 / +.0008 / **+.0034** | ✓ | ✓ | ✗ | ✓ | FAIL |
| 28-56 | 368 / 1,487 | **+.0110 [+.0030, +.0189]** | 1.04; 3 | +.0017 / +.0005 / **+.0164** | ✗ | ✓ | ✗ | ✓ | FAIL |
| 56+ | 253 / 1,219 | +.0044 [-.0102, +.0190] | **1.55**; **5** | +.0011 / +.0026 / **+.0233** | ✗ | ✗ | ✗ | ✓ | FAIL |
| all returns (1 d+) | 1,096 / 86,178 | -.0013 [-.0023, -.0003] | 0.80; 1 | -.0005 / -.0002 / -.0014 | ✓ | ✓ | ✓ | ✓ | **PASS** |

### What the bins show

1. **Half A's 28-56 failure is bias, not width.** The plain family's systematic part is +.0071 (SE .0015, 8 of 10
   worlds above +.002). The slopes family's is +.0104 (SE .0018). In a world with no forgetting, Best-LR under-predicts
   the first answers after a 4-8 week return relative to same-session answers. That shifts T in this bin about +.007 to
   +.010 toward "no forgetting", about a quarter to a third of the ±.03 band. The itemfreq family goes the other way
   (-.0019), so the offset depends on the world.
2. **The 14-28 bin was never judged on N, and it also fails on half A** (+.0045, 5 of 20 CIs exclude 0). "every
   gap bin to 28 days pass" referred to the sign of the planted worlds (S and K) only. Per-bin centring had not been
   checked before this file.
3. **The 56+ bin fails on width.** The CI of the 20-world mean spans ±.0044 around -.0019. The systematic parts are
   -.0028 / -.0016 / -.0022, at the ±.0025 edge. In thin bins the ±.0025 family clause has the same width problem that
   amendment 1 was written to remove. The per-world systematic part has an SD of about .005 there (.0012 on the pooled
   statistic), so a 5-world family mean has an SE of about .002.
4. **The planted forgetting is seen in every bin, with its direction right, and is under-read past 28 days.** For phi .3
   at 28-56 days, half A reads -.136 against a planted contrast of -.198. At 56+ it reads -.197 against -.241. The
   statistic recovers about 70-80% of the planted size there, against about 80% at 1-28 days. Detection is not the
   problem past 28 days; centring is.
5. **The 1-3 bin's calibration failure is conservative.** The bootstrap SE is larger than the spread across worlds
   (ratio 0.75 and 0.65), so the CIs there are too wide, not too narrow.
6. **The pooled statistic over all returns (1 day or more, uncapped pairing) passes on both corpora.** On half A it reads
   +.0007 [-.0006, +.0020], with systematic parts of +.0009 / +.0001 / +.0002. It is the only statistic reaching past
   28 days that the floor supports on half A as the rule stands.
7. **Bridge06's long bins are too thin to say much** (about 1,200-1,500 kept gap rows). Its itemfreq family drifts
   positive past 14 days (+.0034, +.0164, +.0233), while half A's itemfreq is negative at 28-56. This is reported only,
   because bridge06 has a different schedule.

## 3. Priors against outcomes

| # | prediction | P | outcome |
|---|---|---|---|
| B1 | half B learners after filters in [670, 681] | .80 | yes (675) |
| B2 | half B rows after filters in [900k, 1,010k] | .70 | yes (957,236) |
| B3 | share of returns past 28 d in [.10, .19] | .75 | yes (.147) |
| B4 | share of returns past 56 d in [.03, .09] | .60 | yes (.072) |
| B5 | 28-56 positivity at least 200 learners and 3,000 gap rows | .75 | yes (511 / 7,746) |
| B6 | 56+ positivity at least 200 learners and 3,000 gap rows | .55 | yes (414 / 7,390) |
| R1 | half A registered 1-28 passes the amended rule (effectively known; scored 0) | .97 | yes |
| R2 | bridge06 registered 1-28 passes (effectively known; scored 0) | .95 | yes |
| R3 | half A 28-56 floor passes | .55 | **no** |
| R4 | half A 56+ floor passes | .45 | **no** |
| R5 | bridge06 28-56 passes | .10 | no (as expected) |
| R6 | bridge06 56+ passes | .05 | no (as expected) |
| R7 | S and K pass in both long bins on half A | .85 | yes |
| R8 | the most likely long-bin failure is N-centring on width, not systematic misfit | .65 | **no** on half A 28-56 (bias); yes on 56+ |
| verdict | READY .50 / NOT READY .50 | | NOT READY |

## 4. Draft: what flight 2's retention registration must state (not the registration)

1. **Corpus and spending.** The corpus is Algebra I 2006-07 half B (`reflight_split.py` v1, 691 learners raw, 675 after
   filters). Half B's outcomes are opened once, at RUN-OPEN. This structure file is the only half-B read before that, so
   cite it.
2. **The judged statistic and its unit.** Choose one of these before registration, because the floor as written does not
   support per-bin endpoints past 14 days on the same course:
   - (a) **Judge the pooled all-returns statistic** (gap of 1 d or more, same-session rows paired on any return,
     version 2's strata). Its floor passes on both spent corpora. Report the per-bin T as report-only, with each bin's
     floor offset beside it.
   - (b) **Write floor rule version 4 for bins.** It would subtract each bin's pooled null mean, with its SE in the CI,
     and scale the family clause to the bin's SE. It must be rehearsed on fresh null seeds before registration, because
     it would be chosen after these results on these worlds.
   - (c) **Diagnose the 28-56 Best-LR misfit first.** Find which features carry it and whether a time-window feature
     removes it.

   Whichever is taken, the registration states the bins (1-3, 3-7, 7-14, 14-28, 28-56, 56+), which are judged and which
   are report-only, and the floor result of each on half A.
3. **Floor rule version 3 with both of amendments, run in flight on half B's own null worlds.** It uses 20 nulls
   (10 plain, 5 slopes, 5 itemfreq). Its clauses are N-centring (±.005 with the t-CI), N-calibration ([0.8, 1.25] and at
   most 3 of 20 CIs excluding 0), the family clause on the systematic part (±.0025), S and K. The string to write, for
   the statistic and for each judged bin, is `Retention floor: PASS | FAIL at <commit>`. The bias-corrected T is
   reported beside it.
4. **T predictions and disconfirming results, per judged bin and pooled, for E3 (gap_term step+dose@all, refitted on the
   flight's training folds) and for Best-LR, on U and U-strict.**
   - E3: T inside ±.03 in each judged bin. The result that disconfirms it is a T CI wholly below -.03 in any judged bin,
     or a T that falls with the gap across the bins past 7 days.
   - Best-LR: T below -.03.

   State the planted-recovery factor (about 0.7-0.8 past 28 days) so that a reader can scale a true contrast.
5. **The dose shape past 28 days.** State a prediction for the fitted dose increments on the 28, 56, 365 and 3000 d
   knots, either flat (as on half A's five folds) or rising (as on bridge06's 1,155 rows), with the result that would
   disconfirm it. Also state the gap term's fitting rows, knots, prior and constraint (non-negative increments).
6. **The optional relearning endpoint (item `flight2-relearning`), report-only unless registered with its own
   floor.** It is the residual on answers 2-5 on a KC combination after a return of 7 days or more and of 28 days or
   more, against within-sitting U rows. Prediction: answer 2 sits .01-.02 below answer 1 (seen post hoc on spent half A).
   Disconfirmation: answer 2 inside ±.005 of the U level. Its own planted world needs a transient offset. None was
   rehearsed here.
7. **The flags carried with it.** state-estimator-overconfidence, with the spread at k = 1, 1.5, 2 (DEPENDS if
   |dT| > .0025), and the other `fly_flagged` mechanisms in `flight.yaml`.
8. **Data hygiene.** Half A's 5 rows with gaps beyond a year are a timestamp artefact. Half B has none, so the
   registration needs no upper cap. If one is added for symmetry, state it.

## 5. What this does not establish

- Nothing about E3 or about half B's outcomes. No real T was read. Half B's outcome columns were never parsed.
- The 28-56 misfit is Best-LR's misfit in the floor's null worlds. Whether E3 would carry the same offset in flight is
  not measured here.
- The per-bin rules (S, K, family clause) were applied as written for the pooled statistic. Their thresholds were never
  calibrated for bins of 6,000-7,000 gap rows.

Files: `reflight_halfa_structure.py` (adds `--half B`, `--out` and `long_gap_positivity`; half A's committed output
unchanged), `out/reflight-halfb-structure-algebra0607.json`, `reflight_floor_v3_longbins.py`,
`out/audit/flight2-retention-prep-2026-11-07.json`, this file, `out/ledger/prior-flight2-retention-prep-1107.json`.
