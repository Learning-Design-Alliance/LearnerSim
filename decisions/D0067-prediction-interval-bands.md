# D0067 Prediction intervals and re-centred bands for fourteen rows

Recorded 6 Dec 2026. Band record: `model/reviews/2026-12-06-band-review-prediction-intervals.md`, written by a reader who
had seen no simulated value of these rows (its Blindness section lists what was seen). Proposed by the maintainer's agent;
merging waits for the maintainer.

**Why.** The inference stance's rule (i) makes a band for "one study like the source's" a prediction interval carrying
the between-study variance, centred on the printed estimate, with asymmetric intervals carried as two variances. A check
of the registered bands found rows that broke it: confidence intervals of a pooled mean (BF1_context), judgement widths
where the source prints enough to derive τ² (the G1 rows), a band narrower than the source's own interval and centred on
0 (LD_low), a sign band on one experiment whose interval spans 0 (LD_high), bands centred on the wrong outcome or
stratum (PH_intrusive, PH_supportive, P2_achievement), and a lower edge on the wrong n with no clustering
(V8E_r_effort_pre).

**What changes.**
- `model/targets.py`: `CORRECTED` gains entries for G1R_map, G1R_pap, G1R_pav, G1_pap, G1_pav, LD_low, LD_high,
  PH_intrusive, PH_supportive and P2_achievement; `V8F_SC_ROWS` (BF1_context), `V8F_RE_ROWS` (RE1), `V8F_RE2` and
  `V8F_CALIB` (V8E_r_effort_pre) take the new bands. LD_high joins `STAT_IN_DOUBT` (report-only). `patterns.BANDS` keeps
  the bands first registered.
- The registry rows take the same bands, each with a `band_review_2026_12_06` source block. PH_intrusive, PH_supportive
  and LD_high change from sign bands to scalar bands. The size clauses' texts state the new bands and the band each was
  graded on; no grade changes.
- Where the new band admits zero, the direction clause moves from `acceptance` to `fit-band` (BF1_context, G1R_map,
  G1R_pap, G1R_pav, G1_pap, G1_pav, RE1, RE2), with a `band_task` (reviewed) saying why. The rival, kept for the record:
  a confidence interval of the mean for the direction clause alone, which the stance does not allow for these targets.
- `checks/reference/`: regenerated (`--update-reference`). The band edits move two stored pattern verdicts (LD, in two
  version summaries) and no statistic; the release base and every model output are unchanged.
- P5_item_repeat confirmed report-only with no centre; not changed.

**Not changed by this record.** No world setting, statistic, switch or default. `target_uncertainty.py` still reads a
finite band as symmetric about its midpoint; the two variances are in the band record for the scorer that reads them.
