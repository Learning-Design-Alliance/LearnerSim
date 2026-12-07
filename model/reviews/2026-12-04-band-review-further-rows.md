# Band review: further bands, new targets and roles (D0045)

Written 4 Dec 2026 for the pull request that records D0045. Every band here was derived by reviewers who had seen no
simulated value of the row (unexposed), from the sources named below; one reviewer, for persistence_1y, had seen a
diagnostic trace of that quantity and says so (the row is a draft and is scored by nothing). Those derivations are a
separate study, to be reported in the next research report; this file gives what a reader needs to check each band from
the public sources: the source and its location, the derivation and the decision. **It contains no model value**: no
band here was set, moved or checked against a simulated reading.

## Why

Five rows were in doubt (`targets.STAT_IN_DOUBT` or `TARGET_IN_DOUBT`) because their bands rested on one extreme item
pair, on a figure from another denominator, or on adults; the reviews re-derived them from sources that share the
simulator's context. Three statistics added earlier (G2_share_time, SM_slope, M1_prevail_ratio) had no band, and the
reviews give them one. A band is the band of the sources that measure the statistic's own estimand in the simulator's
context (school mathematics, ages 8-11, the statistic's own measure and time scale). Where sources differ in context,
the band is restricted to the ones that match; a union across contexts is refused, and the wider band is named as the
rival.

## Bands

| row | was | now | grade (in force) | source and location | derivation |
|---|---|---|---|---|---|
| KPa_diff | [.20, .45] | [−.20, .34] | hazy (kept) | Steinberg & Sabella 1997, *Phys. Teach.* 35(3), https://doi.org/10.1119/1.2344625, pp. 150-154; Sabella 1999, ch. 4, Tables 4-2 to 4-6 | The four concepts the source compares item to item (Newton's first law +.36, impetus +.13, motion diagrams −.11, third law −.02), equal weight: mean +.089, between-concept SD .20. Random-effects prediction for a new set of components, SE .13: [−.16, +.34]; the low edge widened .04 because the graded exam and the one-week lag both raise the exam side. The old band bracketed the one +.36 pair. |
| PS2_quit | [.04, .20] | [.058, .14] | hazy (kept) | ASSISTments 2015 skill-builder data, all 124,936 learner-by-set pairs, 19,917 learners, 100 sets; `model/ps_shares.py` | Stopped before the tenth attempt without three right in a row: .0872 [.0849, .0894] (learner-clustered bootstrap, 2,000 draws). Band: the union of the 95% interval and the point / 1.5 to point × 1.5 (a transfer margin for grades 6-8 against 8-11, the 100 most-used sets, and the daily cap the file does not show), rounded outward to two significant figures. Kai et al. 2018's .101 on all pairs lies inside. |
| PS2_share | [.30, .60] | [.063, .15] | hazy (kept) | as PS2_quit | Stopped / (stopped + mastered before the tenth): .0949 [.0923, .0973]; the same rule. Kai et al. 2018's 43.8% is on a denominator with three quarters of the pairs (all masters) filtered out, an upper bound on all pairs, and is not used. |
| M1_switch_rw | [.02, .12] | [.05, .17] | dir firm, size soft (kept) | Levin & Druyan 1993, *Child Dev.* 64(5), https://doi.org/10.2307/1131553, Table 4, p. 1580 (misconception problem, grades 6-10) | p(1 − p) q_w: the share of mixed pairs settling wrong on a misconception item, q_w, from the source's prevail ratio .5-1.5 (q_w .40-.67, centre .56); the share right before discussion, p, .15-.55 (centre .30). Rival: [.02, .15], the union with ordinary concept items (undergraduate peer instruction), a different measure. |
| M3_pairs | [−.30, −.03] | [−.16, +.17] | hazy (kept) | as M1_switch_rw | p(2 q_w − 1) − (1 − p) c, c (both-wrong pairs reaching the right answer) .03-.10; joint extremes. Rival: [−.35, +.05], the union over contexts. The old band came from adults' numeric networks. The band now holds zero: on misconception items a right answer does not reliably win a mixed pair. |
| G2_share_time (new) | none | [.002, .071] | dir soft, size hazy (pending) | Ocumpaugh et al. 2013, "Field observations of engagement in Reasoning Mind", AIED 2013, https://doi.org/10.1007/978-3-642-39112-5_74, Table 1 (elementary maths, 2 of 296 observations gaming); Baker et al. 2004, CHI 2004, https://doi.org/10.1145/985692.985741, p. 387 (.03 of observations) | The sources count 20-second observation windows, whose denominator includes off-task time; the model logs none. Rescaled to logged behaviour: 2/296 becomes 2/245 (× 1.21), Baker's .03 × 1/.85; edges .0019 and .06 scaled and rounded outward; centre .017. Issue #374. |
| SM_slope (new) | none | [−.025, −.001] | soft (pending) | TIMSS & PIRLS ISC (2020), *Methods and Procedures: TIMSS 2019 Technical Report*, ch. 10, Exhibit 10.7, p. 10.15, and Appendix 10D, pp. 10.41-10.45 | Grade 4 maths: a part's second block against its first, each block in both positions, so block difficulty cancels: international mean −1.40 points (SD .72 over countries), blocks 12.5 items apart: −.011 per 10 items. Middle 90% of countries −.021 to −.002; the steep side widened for a 40-item sitting without a break. |
| M1_prevail_ratio (new) | none | [.5, 1.5] | hazy (pending) | Levin & Druyan 1993, Table 4, p. 1580 | Mixed pairs settling right over mixed pairs settling wrong, on misconception items: the source's ratio transported from groups of four to pairs, centre .8. Rival: [.5, 7], centre 1.5, the union with ordinary items (peer instruction; Miller & Brownell 1975's conservation pairs). Its no-effect value is parity (1), so the band admits the null. |
| persistence_1y (draft) | none | [.20, .55] | ungraded | Chetty, Friedman & Rockoff 2014b, *AER* 104(9), Appendix Table 10 (.537 at t+1); Jacob, Lefgren & Sims 2010, *JHR* 45(4), https://doi.org/10.3368/jhr.45.4.915 (NBER w14065, 2008, Tables 3-4: .19-.22) | Next-year score difference over boost-year difference. Edges and centre (.38) from the two on-age estimates; two-year persistence [.12, .40] is recorded beside it. A draft (`targets.STAGED_DRAFT_1`): the model has no readout for it yet, and its deriver had seen a trace of the quantity, so it is report-only until an unexposed check and a readout exist. |

The ASSISTments numbers are aggregates of the ASSISTments 2015 skill-builder data. We acknowledge the ASSISTments
TestBed, which provided the data (Heffernan, N. T., & Heffernan, C. L. (2014). The ASSISTments ecosystem.
*International Journal of Artificial Intelligence in Education*, 24(4), 470-497.
https://doi.org/10.1007/s40593-014-0024-x). Its terms allow research use only: no redistribution of the data and no
commercial use. LearnerSim publishes the code (`model/ps_shares.py`) and the aggregates (`model/out/ps-shares/result.json`),
not the data; its CC BY 4.0 covers those aggregates and gives no right to commercial use of them. The corpus is
registered in `data/data-sources.json` (`assist2015-skillbuilder`).

## Roles

- **Off the in-doubt sets:** KPa_diff, PS2_quit, PS2_share (the reasons were the bands replaced above) and AT2_r (its
  doubt, a band taken from emotions, is answered by the on-age attribution source D0044 adopted, Marsh et al. 1984).
  Their clauses are hazy, so report-only; each row is diagnostic until a registration sets its role, because the next
  calibration may fit on it.
- **Still in doubt:** M1_switch_rw, M1_prevail_ratio and M3_pairs keep `TARGET_IN_DOUBT` (M1 and M3): the new bands
  answer the band's context, not the pattern's harness, so they stay diagnostic.
- **P2-SC** is recorded as a duplicate of P2_self_concept (`duplicate_of`): the same estimand and band, identical at
  every point of a 2,510-point parameter search. Its discrimination is read from P2_self_concept (issue #251).
- **DC2_far** is a component of DC3_far_angle, which is scored; as defined its far set mixes contrast and
  assimilation paths and has no sign. Band unchanged. A maths-verbal split ([−.22, −.03], hazy; Guo et al. 2018, Ehm et
  al. 2014) would need a new key.
- **Recommended report-only, held:** DC2_gap (the on-age gap runs from about 0 to about +.15, so the directional band
  has no on-age basis), DC3_near_ratio (per-domain values −.46 to +.55) and G2_share (it counts attempts where its
  sources count time; G2_share_time now carries the band). A fit record binds each of them (V8E2_A; GAME_BASE and
  GOAL_SCALE), so `target_registry.py --check` keeps them tuned; each entry records the recommendation
  (`role_review_2026_12_04`), and the role changes when the next calibration refits without the row.
- **C4_gap** is already diagnostic (retired, restated as C4S_gap): recorded, no change.
- **Haze code ID** on KPbT_weak_e, KPbT_weak_n and KPb_weak_e: the source does not measure the teacher knowledge the
  harness's strong arm runs on. Recorded on each entry (`haze_codes_proposed`); their clauses are already hazy.
- **Route check on C4S_bottom** (`route_check`): C4G_bottom, the share of the bottom third's dispersed errors that are
  guesses, is reported beside C4S_bottom against .01-.25 (school-age rapid guessing is .4-3.3% of test responses, which
  puts guessing at about 1-25% of low attainers' dispersed errors, most plausibly under a tenth). Never scored.

## Grades

No clause grade in force moves: a grade needs two blind grades by different graders of two model families (PLAYBOOK 4.4,
PROCESS 47). Each kept clause's `band_adequacy` and `role` are recomputed for its new band (KPa_diff and M3_pairs now
admit the null; hazy, so report-only, as before). The new targets' clauses carry one blind grade and the status
`pending-second-grade`. Proposed and not applied: M1_switch_rw.size soft to hazy (the derivation's own grade).

## Held back from this change

- **Three rows in the stage-5 sealed set** that these reviews re-banded, added or coded are not edited here and are not
  named in this file: their bands and records stay as registered until stage 5 has read them.
- **P6_support** and the three near misses of D0044 (PH_supportive, C4S_top, C4S_gap) wait for a full-size reading on
  spent seeds. PH_* and C4S_* stay under `score.NOT_CREDITED`, and P6_support keeps its registered band.

