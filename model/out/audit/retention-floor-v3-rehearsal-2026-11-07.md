# Floor rule version 3, rehearsed on the two spent corpora (7 Nov 2026)

This rehearses proposal (`out/audit/reflight-retention-floor-2026-11-07.md` §5) for flight 2's retention test.
It runs on Algebra I 2006-07 half A (spent) and Bridge to Algebra 2006-07 (bridge06, spent by flight 1). Nothing
is registered here.

The rule text, the world list and the predictions were committed before any new world was built:
`out/audit/retention-floor-v3-rehearsal-2026-11-07-priors.md`, in an earlier commit (an auto-commit). The code is
`reflight_floor_v3_rehearsal.py`. The aggregates are in `out/audit/retention-floor-v3-rehearsal-2026-11-07.json`.

Both corpora were read only through their existing row caches and stored floor worlds in the working copy. The bridge06
cache md5 equals `out/harness.json`'s rows md5. The six stored worlds of each corpus reproduce their recorded version-2
T and CI to 0. Per-row worlds stay in the working copy (`floor-v3/`). Half B and every untouched KDD file were not
opened. score_reflight.py was not re-run, and out/sealed/ and the reflight.PINNED files were not touched.

The rule was applied exactly as committed. Nothing in it was changed after the results.

## Verdicts

| | half A | bridge06 |
|---|---|---|
| **rule version 3** | **PASS** | **PASS** |
| N-centring: pooled mean of 20 nulls [t-CI] inside ±.005 | +.0003 [-.0011, +.0016] | -.0013 [-.0025, -.0001] |
| N-calibration: across-world SD / median bootstrap SE (0.8-1.25) | .0029 / .0027 = 1.07 | .0026 / .0026 = 1.00 |
| N-calibration: CIs excluding 0 (at most 3 of 20) | 1 (null-a) | 2 (itemfreq s3004, s3005) |
| S: phi .3 CI below 0 | -.086 [-.093, -.080] | -.101 [-.106, -.096] |
| K: phi .15 and .6 below 0, monotone | yes | yes |
| K out to weeks: every phi world below 0 in each bin; phi .3's CI below 0 in each bin | yes | yes |

Planted forgetting by gap bin for phi .3 (1-3 / 3-7 / 7-14 / 14-28 days):
- half A: -.038 / -.085 / -.106 / -.118
- bridge06: -.052 / -.101 / -.121 / -.159

Every bin's CI is below 0, and the contrast grows with the gap as planted.

## Null worlds by family (reported beside, not judged)

| family (k) | half A mean [t-CI] | systematic / noise | bridge06 mean [t-CI] | systematic / noise |
|---|---|---|---|---|
| plain (10) | +.0008 [-.0016, +.0032] | +.0009 / -.0002 | -.0013 [-.0030, +.0005] | -.0006 / -.0007 |
| slopes (5) | -.0010 [-.0043, +.0024] | .0000 / -.0010 | +.0007 [-.0003, +.0018] | -.0003 / +.0010 |
| itemfreq (5) | +.0005 [-.0024, +.0034] | +.0006 / -.0001 | **-.0034 [-.0068, .0000]** | -.0017 / -.0017 |

- **Every family's point mean is inside ±.005 on both corpora.** Read as "each family's t-CI inside ±.005", the clause
  fails on bridge06's itemfreq family. Its CI's lower edge is -.0068. It fails on width: k = 5 gives a t of 2.78.
- **The one structural shift is on bridge06's itemfreq family.** Its systematic part is negative in all 5 worlds (-.0012
  to -.0021, mean -.0017), against -.0006 on the plain family. So Best-LR's misfit to an item-frequency world moves the
  contrast by about -.001 on bridge06, against about -.0003 on half A. The other half of that family's -.0034 is noise
  (-.0017): s3005 reads -.0076, of which -.0061 is noise. The shift is about 1/30 of the ±.03 band.
- Varying learning slopes (by learner and by KC combination) did not move the instrument on either corpus. The
  systematic part was .0000 and -.0003.
- The noise term T(y - p_true) is the planted-zero control. Its CI covered 0 in 20 of 20 worlds on half A and 19 of 20
  on bridge06. The mean noise was -.0004 and -.0005.
- On half A, 10 of the 20 worlds had been scored before: the 3 stored worlds and seeds 1001-1007 in audit. Half
  A's plain family was therefore known in advance, and the new information there is the 10 misspecified worlds.

## Bias-corrected real T (reported beside; not a reading of retention)

This is the recorded real T (all rows) minus the pooled null mean, with the CI widened by the null mean's SE. Nothing
was re-run.

| | half A recorded | half A corrected | bridge06 recorded | bridge06 corrected |
|---|---|---|---|---|
| Best-LR | -.0749 [-.0810, -.0689] | -.0751 [-.0813, -.0689] | -.0610 [-.0663, -.0548] | -.0597 [-.0656, -.0538] |
| E3 | -.0109 [-.0169, -.0049] | -.0112 [-.0173, -.0051] | -.0615 [-.0669, -.0550] | -.0602 [-.0663, -.0542] |

The correction moves T by .0003 and .0013, which is about 1/100 to 1/20 of the contrasts. verdict stands
(retention not read on half A). This table changes nothing about E3.

## Priors against outcomes

| # | prediction | P | outcome |
|---|---|---|---|
| A1 | half A pooled mean about +.001, in [-.001, +.003] | .75 | yes (+.0003) |
| A2 | half A N-centring passes | .90 | yes |
| A3 | half A N-calibration passes | .75 | yes (1.07; 1 CI) |
| A4 | half A S, K, K-weeks pass | .90 | yes |
| A5 | half A passes | .70 | **yes** |
| B1 | bridge06 pooled mean about -.002, in [-.004, 0] | .70 | yes (-.0013) |
| B2 | bridge06 N-centring passes | .85 | yes (upper edge -.0001: the CI excludes 0 but sits inside the band) |
| B3 | bridge06 N-calibration passes | .70 | yes (1.00; 2 CIs) |
| B4 | bridge06 S, K, K-weeks pass | .90 | yes |
| B5 | bridge06 passes | .60 | **yes** |
| F1 | slopes family within ±.003 of its plain family | .65 | yes (.0018, .0020) |
| F2 | itemfreq family within ±.003 of its plain family | .70 | yes (.0003, .0021) |
| F3 | the family clause read as a 5-world CI fails on at least one corpus | .65 | yes (bridge06 itemfreq) |
| F4 | noise CIs cover 0 in 18-20 of 20 worlds on each corpus | .85 | yes (20, 19) |
| R1 | the rehearsal suggests a rule change, most likely to the family clause | .60 | yes |

Joint P(both pass) was .45. Both passed.

## Changes the rehearsal suggests (proposals; the rule applied above was not changed)

1. **State the every-family clause on the systematic part, not as a 5-world CI of T.** A 5-world t-CI of T has a
   half-width of about .0035. It fails a family whose mean is beyond about ±.0015 from noise alone, and bridge06's
   itemfreq family is the example. The systematic part T(p_true - pred) is computable only in a planted world, and it
   carries no outcome noise (its across-world SD is .0012 on half A and .0009 on bridge06, against about .0027 for T). Proposed clause: each family's
   mean systematic part lies inside ±.0025, and the pooled N-centring stays on T as written. Bridge06's itemfreq family
   (-.0017) would pass, and it would still be reported as the largest shift. As an alternative, keep the family clause
   as a point-mean check on T, which the rehearsal passes on both corpora.
2. **Keep the rest of the rule as written.** The SD ratio (1.07, 1.00) and the excluded-CI counts (1, 2) behaved as a
   calibrated instrument should. The pooled centring held with room on both corpora, including bridge06's slight
   negative offset.
3. **Bins beyond 28 days are untested.** These corpora's schedules end at 28 days. Flight 2's planned 28-56 day bin has
   to be rehearsed on flight 2's own schedule (non-outcome or spent data) before registration, with K-weeks as written.
4. **Cost for planning.** With 3 workers at nice 19, a null world took about 6 core-minutes on half A (851k rows) and
   about 7.3 on bridge06 (1.82M rows). Best-LR reached max_iter 1000 in every fold, as registered. This run used about
   3.1 core-hours and 75 minutes of wall time.
