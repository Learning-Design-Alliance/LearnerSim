# Fresh-eyes audit, levels 1-4: the value rows of the v8h re-fit (ach→value, r(value, pre), effort on value, P2-SC, r_P_value_within_a70)

Written 5 Nov 2026 by an agent with no part in the v8h work or its re-fit (PROCESS 28). Read: CLAUDE.md, PLAYBOOK
§1 and §4.4, `traces/v8h_refit.md` (the rule; not changed), `reviews/2026-11-04-v8h-registration.md`, the five
`targets.yaml` records, `targets.py` (V8F_CALIB, V8F_P2_SC, STAGED_ESTIMAND_1, STAGED_PATH_1, STAGED_OFF_AGE_2),
`score_v8h.build_spec`, `patterns.v8e_stats`, `v8e5_stats`, `world.v8f_value`, `explore_selfconcept.stats`,
`a separate study`, `traces/value_pre_harness.md`, [`traces/v8faf_fit.md`](v8faf_fit.md),
`out/audit/ca-refit.txt`, `out/audit/target-ages.md`, `reviews/2026-11-04-value-family-reliabilities-blind.md`,
`reviews/2026-11-04-off-age-blind-review-batch2.md` §12, K14 (§1.3, rows DV1/MS1, l.256), K22 §5.2, K35 §3.3, §5.3, rule 3.
Nothing under any of the programme's private research folders was opened. No corpus. No world run. Spent seeds 0-4 only, from outputs already
on disk (`v8h`; the re-fit's round-1 arms `v8hrf-ca0.25-…`, `v8hrf-ca0.20-…`; `explore-selfconcept-v8h`). The re-fit's
jobs and outputs were not touched; AT4_r and P8_pre_post were not opened. Nothing was tuned; no scored result changed.

Script `traces/audit_value_rows.py` (`--planted`: synthetic worlds with known answers fed to the real
`patterns.v8e_stats` / `v8e5_stats`, n 200,000, one core; `--spent`: the stored rows); output
`traces/audit_value_rows.out`. Disclosure: the brief quoted the stored values of these rows, so the rules below were
written knowing them; they were written before any check here was run.

**The signal.** Lowering V8F_CA .30 → .25 → .20 moves `V8E_r_value_pre_gc4` .285 → .263 → .232 (paired d −.053, SE
.007) and leaves `V8E_ach_to_value` at .086 → .092 → .090 (paired d +.004, SE .003) against a margin limit of ≤ .073
(band (.035, .094), seed SD .021).

## Level 1: target

**Rule (written first).** A band is the right estimand only if its source measures the harness statistic: same
construct, age, interval and temporal scope (cross-sectional level vs controlled one-year change), the same
contrast and controls, and the same observed or latent status (P8); a difference is converted by a stated rule or
declared. Two rows fitted jointly by one knob must come from sources that one population could produce. A row whose
source is off-age by a staged decision is not a fit target.

**V8E_ach_to_value (.035, .094): right estimand, record stale, pair mismatched.**
- The staged band is TIMSS 2023 Longitudinal random-effects mean of the item-level latent (b2): G4 maths (PVs,
  near latent) → latent G5 liking given latent G4 liking, nine systems, ages ~10.3 → 11.2, ~12-month lag. The harness
  (`coef(value_end | value_y2, pre)`) is the same controlled one-year change, latent value at both waves. Construct,
  scope and controls match. Declared differences: age (harness ~9.5 → 10, one year younger), lag (one school year, days
  180-360, no summer, against a calendar year with one), and achievement observed (level 2).
- **The `targets.yaml` record still describes the superseded band**: Garon-Carrier Fig. 2, band (.09, .14), grades
  1-4, "achievement ability-controlled". The staged source, its estimand (no ability control), its n (nine systems) and
  its between-system tau .038 are nowhere in the record. A record fix, not a model fix.
- The band is the CI of a cross-system mean (one-system PI [−.050, .179]); as a fit centre it is right, as a
  margin-tested window it is narrower than the source says one system varies. Reported, not changed (stand).
- **The pair fitted by c_A comes from two populations.** The same TIMSS-L children give the concurrent latent r(liking,
  maths) g4 = .152 (median; observed .123). The r(value, pre) band is Garon-Carrier's G4 observed .22 at α .78/.81,
  latent ≈ .28. Each source pairs its concurrent r with its own cross-lag (TIMSS-L .15 with .05-.065; Garon-Carrier
  ≈ .28 with .09-.14, both ratios ≈ .3-.5), and the staged pair takes the high concurrent r from one and the low
  cross-lag from the other (ratio ≈ .065/.28 = .23). Block V's D_A aims at both centres at once. That cannot make the
  row flat in c_A (level 3 shows why), but it means no c_A choice under D_A is a test of one population, and the
  -style "fixed ratio" sign cannot be read on this pair.

**V8E_r_value_pre on `_gc4` (.168, .271): right estimand, contested size.** Concurrent level r, maths value against a
maths test, observed at Garon-Carrier G4's instruments; the harness value is built as a level function of achievement
from day 0 (`world.v8f_value`), so the AT4 build-up problem does not arise. Age offset .64 y declared. But the
band is one cohort's Fisher CI, and same-age sources disagree: TIMSS 2019 G4 median .21 (58 countries), TIMSS-L G4 .123
[.098, .168] (nine countries, α .86-.94, PVs). Under PLAYBOOK §4.4 this is contested (carry both, flag), not a firm
fit centre; the TIMSS-L value postdates the band decisions and no record carries it.

**V8E5_effort_on_value_given_sc (.25, .45): fails level 1.** The only source is Guo et al. 2016, Grade 9 (age ~15),
global value (a composite of facets) rather than maths liking. staged this row report-only ("Grade 9 source only";
off-age blind review batch 2 §12: no given-SC slope below 14 exists). v8h deferred STAGED_OFF_AGE_2 because the sign-only
pass rules need code; this row needs none, yet block V step 2 chooses a_V on it.

**P2-SC (−.05, .25): fails level 1.** Möller 2009's pooled maths-verbal SC r mixes ages: ≈ .27 before Year 7, ≈ .01
in Years 7-9 (K14 §1.3). K14 says so ("The pooled .10 ... that P2-SC targets mixes ages; for learners aged 9-12 the
target is higher") and built DV1 (.15, .35; Wan 2021 Grades 1-4 .32, 5-8 .18) to **replace P2-SC's age-pooled band for
this age**; `out/audit/target-ages.md` row V8F_P2_SC says the same. Both rows are still scored. At the right age the
upper edge .25 sits at or below the age-matched values (.23-.32), so "P2-SC near its upper edge" is a target artefact.

**V8E_r_P_value_within_a70 (.18, .29): clean.** Lazarides et al. 2019, grade 5, within-class manifest r(interest,
support), Table 2; the harness reads the same contrast at the source's alphas (support ≈ .89, from .41 → .46; interest
.66/.74 → .70). Age ON at its edge (grade 5 vs ~9.5). The band is a range of the table's points, not an interval:
declared.

## Level 2: harness

**Rule (written first).** The key must compute what the record says: the sample, the waves, the measures, and each
side's observed or latent status as in the source (value readouts; the achievement measure under OBS_2PL, whose
reliability the record assumes). First question (PROCESS 28): are draws that should be independent independent?

- **V8E_ach_to_value: under-reads its latent source by 7-9%.** Sample all 1,500 learners; value_y2 and pre at day 180,
  value_end at day 360, as recorded. Value is latent on both waves, as TIMSS-L's item-level model; the achievement side is
  the observed 40-item pre-test (OBS_2PL; parallel-forms reliability .83-.86 on v8h, `traces/audit_AT4_P8.md`), against
  near-latent PVs. Attenuation factor √rel (1 − g4²)/(1 − g4² rel) = .915-.93 (planted A). Stored evidence agrees:
  `traces/value_pre_harness.md` §4 (pre at its reliability .098 → .108; true theta .101) and [`traces/v8faf_fit.md`](v8faf_fit.md)
  (latent pre within .003-.006). So the model's source-scale value is ≈ .093-.10: **matching the harness widens the
  miss**, it does not explain it. Independence: value_end and value_y2 share no readout draw (latent), pre is drawn on
  the main stream once.
- **V8E_r_value_pre_gc4: clean.** `√.78 √(.81/.855) r(latent value_y2, pre)`. The .855 is the pre-test's split-half
  on the pre-OBS_2PL gb625 stack; v8h's own instrument measures ≈ .846 (two seeds), which moves the key by −.0015
  (planted B: .2372 vs .2385). Below noise; noted, not staged.
- **V8E5_effort_on_value_given_sc: reads the wrong scale.** It regresses readouts (effort .80, value .80, SC .85);
  Guo 2016 is a latent SEM (K35 §3.3, PF4 "latent"; K35 rule 3: "on latent values when the source is latent (… Guo …)").
  Readouts read .71-.75 of the latent slope (planted D), so the stored .275 is ≈ .37-.39 latent: at the source's scale
  the row sits near its centre .35, not near its lower edge. Fails level 2 as well as level 1.
- **P2-SC: reads the wrong scale and the wrong wave.** It reads `year2.latent.DV1_r_maths_verbal` (.227, SD .037).
  K14's MS1 asks that observed rows be compared with the observed meta-analytic targets (Wan, Möller); whether Möller
  2009 corrected for unreliability was not read (K14 l.256), so latent is unsupported. Observed year 2 reads .186 (1.6 SD
  inside .25); DV1 as scored (year 1 observed) reads .213 (2.1 SD inside (.15, .35)).
- **V8E_r_P_value_within_a70: clean.** P_y2 and value_y2 at day 180, readouts .90/.70 (the source's alphas), centred
  on observed class means. Readout error is scaled to the total SD, so within-class reliability falls a little below the
  nominal alpha (planted E: .233 against the nominal .238), as for a source alpha computed on the whole sample. One
  minor point: `v8e_stats` draws its readouts from a fixed stream (6262) on every seed, so the readout draw is shared
  across seeds and the between-seed SD does not contain it (≈ .005 for this key). Reported, not staged.

## Level 3: arithmetic

**Rule (written first).** Feed each harness function a planted world with a known answer and recover it to sampling
error; recompute each conversion from unrounded inputs; for the signal, check whether the statistic itself can be flat in
c_A while c_A is the only achievement channel.

Clean (`traces/audit_value_rows.out`):
- A. `V8E_ach_to_value` recovers planted latent b (.065 → .0643; .090 → .0899) with a latent pre-test, and the closed-form
  attenuation with an observed one (.0605 vs .0599; .0824 vs .0815).
- B. `_gc4` reproduces √(.78·.81)·r_lat at rel .855 (.2364 vs .2385, within one SE at n 200k).
- D, E as at level 2. The limit for ach→value, .094 − .021 = .073, reproduces.
- **C. The flatness is not the statistic.** In v8f's share form with achievement entering only through c_A z(A) and the
  state's share absorbing c_A² (`world.v8f_value`), the key is √rel·c_A(ρ(1 − c_A²) − Q0)/(1 − c_A² rel), Q0 the
  non-achievement share carried over the year; the harness reproduces it within .002. It does move with c_A (−27% from
  .30 to .20 at Q0 .55). Its peak is at c_A*² = (ρ − Q0)/(3ρ) with height √rel·2ρc_A*³/(1 − c_A*² rel). Equal values
  at .20 and .30 put the peak at c_A* = .252, where the height is at most .031 for any ρ ≤ 1 (planted Q0 .75: .029-.033,
  flat). The model is flat at .086-.092. So at least ≈ .06 of the row runs through a channel c_A does not scale (the self-concept parts of value:
  `V8E_r_beta_pre` stays .41 across the arms while `V8E_r_value_beta` falls .65 → .61). This is evidence for form
  triage, not a level 1-4 fault.

## Level 4: code

**Rule (written first).** For each switch or commit since these rows were last fitted, establish whether it changes
what the keys read (definition, sample, timing, observation model); check that the re-fit arms ran the code the stored
`v8h` ran, and that the c_A override reached the model.

Clean.
- Commits touching `patterns.py` since the v8h outputs (02:20 UTC): an earlier commit (HARNESS_P8REL, default 0) only, before
  the re-fit arms (03:20); an earlier commit (HARNESS_IAFM, off) predates v8h. Both add flagged blocks only. `world.py`'s last
  change (an earlier commit, memory interference) predates v8h. Switch sets are identical across the three arms.
- HARNESS_1101/1101B/1104 touch P1, H1, LA, LC, Z1, PH; none touches `v8e_stats`, `v8e5_stats` or the self-concept file.
- OBS_2PL changes the pre-test's observation model (and practice eta, by its spec): its effect on these keys is the
  reliability point at level 2.
- The override reached c_A: `_gc4`, `V8E_stab_value` and `V8E_r_value_beta` move monotonically with it.
- The flatness predates OBS_2PL and the cut: on the c2 stack c_A .25/.30/.35 read .088/.104/.094
  (`out/audit/ca-refit.txt`).

## Verdict per row, and the staged fixes (`targets.STAGED_AUDIT_VALUE`; nothing reads it; for the main session)

| Row | Levels 1-4 | Goes to |
|---|---|---|
| V8E_ach_to_value | L1 right estimand (record stale; pair mixes populations); L2 under-reads latent by 7-9% (widens the miss); L3, L4 clean | **form triage may proceed** (the flatness is the model's, level 3 C). Stage: key `V8E_ach_to_value_lat` = coef(value_end \| value_y2, level_y2), no draw; update the record to the TIMSS-L estimand |
| V8E_r_value_pre (_gc4) | L1 contested (Garon-Carrier .22 vs TIMSS-L .123, same age); L2-L4 clean | stays a fit row, flagged contested; the main session decides whether c_A's pair is re-sourced from one panel (TIMSS-L gives both) |
| V8E5_effort_on_value_given_sc | **fails L1** (Grade 9) and **L2** (readouts vs latent; .275 ≈ .37-.39 latent) | report-only now (needs no code); a_V's step 2 then has no fit row of its own. If ever re-sourced at age, read latent |
| P2-SC | **fails L1** (age-pooled; DV1 is its age-matched replacement) and **L2** (latent vs observed) | drop from the calibration rows; DV1 (year 1 observed) covers it. Block S's stop ("every alternative is an edge") would then not arise from this row |
| V8E_r_P_value_within_a70 | clean (shared readout stream noted) | its +0.96 SD reading is real; parameter (c_P) as the re-fit says |

What the staged fixes change if applied: the calibration set loses P2-SC and V8E5_effort_on_value_given_sc (two of the
four "at the edge" rows in the v8h stage-A record), ach→value reads ≈ .007 higher on its latent key (further out), and
r(value, pre) carries a contested flag. None of this moves a held-out row. The re-fit's step 2 (a_V on effort) and
block S would be decided on rows that are no longer fit targets; that is the main session's call, not this audit's.

Bears on: registration-v8h,
