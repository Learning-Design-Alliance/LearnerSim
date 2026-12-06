# Held-out mapping gaps (9 Nov 2026)

Asked: can the 28 provisional held-out targets (`target_registry.py --provisional`) be made complete by filling their
missing fields? Worked on branch `a working branch`, in parallel with flight 2 (nothing here touches
a file in `flight2.PINNED`, half B, assist17 or any reserved seed). No model value was read.

## 1. A defect found first: the registry's git checks are wrong in a shallow clone

Cloud sessions clone at depth 50. `git log` then starts at the graft commit (8 Nov), which carries every
file, so `first_outcome()` returned 8 Nov for every key and `active_in_registration()` dated every registration file
to 8 Nov. Both directions went wrong:

- **False problems.** IAFM_delta_positive and IAFM_theta_below_mastery were reported as "re-grade blind before it
  counts": with the registration file dated late, the adopting-registration exception failed. On the full
  history the exception holds and neither problem exists.
- **Hidden problems.** IL1_d1 and LF_rt recorded `first_outcome_read.at` 2026-11-01T13:42:[sealed] The full
  history has an earlier outcome for both, 2026-10-30T06:28:54 (out/patterns-v6a-seed0.json). In the shallow
  clone the check could not see it.

Fix: `target_registry.shallow_clone()`; `check()` now reports a problem in a shallow clone instead of running its git
checks there. The two records were corrected to. Their assumptions were already ruled NOT CONDITIONAL
, so no verdict, role or completeness changes. After `git fetch --unshallow`: **0 problems** (was 2, both
artefacts).

Rule for any session: run `git fetch --unshallow origin` before `target_registry.py --check`, the readiness gate or
anything else that dates an outcome from git history.

## 2. The 28 gaps are mostly not fillable by bookkeeping

All 28 targets were scored by runs before today (first outcome 30 Oct or earlier on the full history). Under, a
PROCESS 24 assumption carries a field only if it was recorded before the first outcome was read. So an assumption
written now cannot complete any of these rows. A field can only be completed by a fact from a document.

Sorted by the wording already recorded in each missing field:

**Source silent (18): the source was read and does not report the field.**
AT3_beta (timing_lag); B1_test, G3_pap, H1_bottom_1101b, H1_top_1101b, LA_diff, M4_density, N2_bottom, P1_gain_1101b,
P1_share_1101b, P3_d10, P7_level_ratio, RF1_d, TG_routine, Z3_increase (reliability); P4_expert (reliability,
timing_lag, controls); P10_spurt, P10_var_ratio (unit, reliability, controls, estimator; P10_spurt also timing_lag).
Fourteen of the 18 lack reliability alone.

**Not yet read, or a mismatch's source side to fill (10):** AT1_d, G4_skip, LA_r, LF_rt, P4_novice and IL1_d1 rest on
abstracts; AT5_d, KPa_intuitive and P8_pre_gain lack one field, a full text or a supplement table; AT3_quit lacks
timing_lag and one mismatch's source side. Only these can move by reading more. Open copies: Tetzlaff et al. 2025 is
CC BY (P4_novice), and Simonsmeier et al. 2022 supplement Table S1 (P8_pre_gain timing). Mezulis 2004, Schwinger 2014
and Rodriguez 2003 are paywalled (APA, Wiley).

## 3. Decision for David

As the rules stand, at most the 10 rows above can become complete, and only by reading. The other 18 stay provisional
for good: their sources do not report the field, and the assumption route is closed once an outcome has been read.

Options:
1. **Keep as is.** The 18 stay provisional, and the "complete mapping" count can rise by at most 10.
2. **Verified absence counts as established.** A field the FULL text was checked for and does not report would count
   as established when it is recorded as `not reported in source: <where checked>`, with the mismatch declared. This
   records a fact about the document, not an assumption about the world, so timing does not apply. It would
   complete 13 of the 18; the other five (H1_bottom_1101b, H1_top_1101b and Z3_increase, read SECONDARY; N2_bottom
   and P4_expert, read ABSTRACT) need a full read first.
3. **Instrument documents.** Fill reliability from the instrument's own documentation where one exists (for example,
   the MCAS technical report for Z3_increase; Goodenow 1993 for the PSSM in B1_test). This completes rows under the
   current rules, but each value needs its own source read.

Recommendation: 3 where an instrument document exists, and 2 for the rest. Not applied: a change to is David's.

## 4. Follow-up the same day: blind re-grade and band re-derivations (network opened by David)

- **KP-a** (reviews/2026-11-09-blind-regrade-iafm-kpa.yaml): Sabella (1999) ch. 4 read in full by a blind re-grader.
  All three clauses stay hazy, agreeing with the grades in force (recorded as grader C; no role change). The source
  changes format (multiple choice vs open-ended), framing, stakes and direction of motion together (ch. 4 p. 37), so
  KPa_diff's framing estimand is not identified. Its band reads wrong-estimand, and its own anchor pair's interval,
  [[sealed], [sealed]] (derived), is wider than the band. KPa_intuitive: [sealed] of errors, exact [sealed] CI [[sealed], [sealed]]. choice
  (re-source the framing band, or re-specify the statistic as a format contrast) is now ready for a decision.
- **Band re-derivations** (reviews/2026-11-09-blind-rederive-8.yaml): 3 of 8 derived from the primary sources.
  LD_low.dir [-0.47, 0.28] (Cohen's d, Smith & Karpicke 2014 Table 10, low-success Exps 1-3 pooled); N1_low.dir
  [0, 0.08] and N1_low.size [0, 0.09] (Centola et al. 2018, from the authors' per-round data). None is applied:
  each clause states a no-effect claim but is filed as a band clause whose null value is 0, so target_grades refuses
  any band from the source. Each band is held under its band_task (`held_for_clause_type`, `derived_band`). Decision:
  re-file each as a no-effect clause, or set its null value to the contrast it rules out (for N1_low, the 50%
  overturn line).
- **Error caught (N1_low.size):** the printed "6%" is the mean over all rounds (0.06035), not the final round (3.99%).
  The clause pairs the final-round label with the all-rounds number. The < .2 claim holds either way.
- **Still open:** M3_right_hub.dir (the PMC page served a bot check) and the four P2 clauses (Möller et al. 2009 has
  no open copy; pure.mpg.de refused). Provisional bands: M3 (-inf, 0); P2 [.05, .15] from Möller's printed
  Table 3 CI. These need a PDF from David.

## 5. David's direction (9 Nov): uncertainty mapping instead of a complete/provisional binary

David: "instead of having clear binaries we start doing more uncertainty mapping ... we use this but we have this
level of uncertainty because it's not reported in the published research." A design for the registry (not yet
built):

- **A third mapping state: "mapped, with declared uncertainty".** A field the full text was checked for and does not
  report gets an `unreported` record in place of `unspecified`: `{field, checked_in (where the full text was read),
  consequence (what the missing fact could do to the comparison), uncertainty}`. This states a fact about the
  document, so timing rule (written for assumptions about the world) does not apply to it.
- **The uncertainty is put into numbers wherever it can be.** Unreported reliability is the common case (14 of the
  18). There it becomes a range: the attenuation factor sqrt(rel) over a declared plausible range (for example
  rel .60-.90 for a teacher-made test, from a cited instrument literature). The comparison band is widened by that
  factor before scoring, so a target with an unknown reliability scores against a wider band. For timing, unit,
  controls or estimator, where no single number follows, the record carries a grade (low | medium | high) and its
  reason, and the row is reported with that label.
- **The headline reports all three states.** "complete" (every field established), "mapped with declared uncertainty"
  (each gap carries an unreported record, widened where numeric), and "provisional" (a gap not yet read). A row in
  the middle state can still count as a test, with its widened band. Only an unread gap blocks.
- **What does not change:** the blind and pre-registration rules. An unreported record is written by someone who has
  read no model value for the target, before the next registration reads the target, and the widening rule is fixed
  before any widened band is scored.

On today's numbers this would move 13 of the 18 (full-text read) into the middle state. The other five, and the 10
unread rows, would need their documents first.

## 6. KP-a re-sourced (David, 9 Nov: search for a framing source first, else restate as format)

A framing-isolating source exists (reviews/2026-11-09-kpa-respec.yaml, verdict FRAMING-SOURCE-FOUND): Banerjee et al.
(2025), Nature 639, study 3b. 271 Delhi school pupils in grades 7-8 answered the same sums with the same numbers and
format, framed either as abstract (school) or as anchored (a purchase). They scored 78% vs 73%: anchored minus
abstract beta -0.06, 95% CI -0.11 to -0.01. Staged in targets.yaml as KPa_diff `respecification_staged` (effective at
the next registration):
- `dir` band [0.01, inf) and `size` band [0.01, 0.11], both hazy (N, AGE), for school-taught learners.
- The sign reverses for market-working children, so the clause is restricted to school-taught learners.
- The old [.20, .45] was anchored on a pair that changed format, framing, stakes and direction together. The new band
  is about a fifth of its size.
- Harness owed: patterns.py gives the school item constructed-response and the everyday item 5-option multiple
  choice. The adopting registration must hold the format constant, or the model's statistic keeps the format effect
  the new band excludes.
- Owed: Supplementary Table 18 (download timed out), to recompute the band from unrounded counts.

## 7. Band re-derivations finished (PDFs from David)

All 8 open bands re-derived blind from the primary sources (reviews/2026-11-09-blind-rederive-8.yaml, round 3), each
with its claim type. Applied as band_task re-derived, effective at the next registration:
- P2-SC and P2_self_concept, dir and size: [0.05, 0.15] (Möller et al. 2009 Table 3: r .10, CI .05-.15, k 69). The
  dir clauses are graded firm, so at the next registration they become acceptance tests (adequate band); the keys are
  tuned today, which that registration has to reconcile. Age: Möller's years-in-school moderator gives r .27 before
  Year 7 (p. 1152, no CI), so the pooled band is an age mismatch for the simulated ages. The ".23" in P2_self_concept's
  age note is not in Möller 2009.
- M3_right_hub.dir: [-0.36, -0.12] (Becker et al. 2017 Fig. 1C, read off the bootstrapped bar; checked against the text's
  -0.24). The harness unit must be checked against "change in normalised error of the group mean" before scoring.
- N1_low dir [0, 0.08] and size [0, 0.09] (Centola et al. 2018, per-round data). The claim is "fails to reach the 50%
  overturn line", so target_grades.NULL_VALUE now sets N1_low's null to 0.5. Its live band [-inf, 0.2] therefore
  reads adequate. The role is unchanged (soft gives fit-band).
- LD_low.dir: [-0.47, 0.28] stays held. The clause is a no-effect claim (null d = 0), but the key also has its own
  no-effect clause, graded hazy, while this one is graded soft. Decision for David: merge the two (which grade
  stands?), or drop the dir clause.

## 8. Uncertainty mapping built; full texts applied (David's PDFs)

- target_registry.py now carries a third mapping state, "mapped with declared uncertainty" (`unreported` records;
  `--uncertainty` lists them; the module docstring holds the rule). Complete mappings 45 -> 64 today, 18 of them with
  declared uncertainty; provisional 99 -> 80. Numeric widening is owed on 15 rows: each needs a cited reliability range
  for its instrument, and the record names which.
- Full texts (reviews/2026-11-09-mapping-fill-*.yaml) filled AT1_d, G4_skip (now complete outright), LA_r, LF_rt, Z3,
  AT5_d and H1_bottom/top_1101b. Errors and corrections found in the sources:
  - AT1_d: "Western [sealed]" is the non-U.S. Western subgroup (U.S. [sealed]). By age, 8-11 y: d 1.27 [1.13, 1.41], k 111.
  - LA_r: Rodriguez prints two different CIs for the same r (Table 6 vs the Results text).
  - Z3: Feng's in-press text contradicts its own Table 8, twice.
  - H1: the Low-High help contrast drops 11 High-group learners.
  - AT5_d: Sisk's [sealed] reliability is assumed, and only for the mind-set measure.
- N2_bottom: the uploaded NBER w20714 is the SAT sign-up experiment. The leaderboard study the target uses is separate
  work, so the target needs the QJE 2015 article or the leaderboard paper.
- KP-a: Stewart 2007, read in full, does not add a second framing estimate (one weak framing change, about 0, no
  interval). The staged KP-a clauses stay hazy (N, AGE).

## 9. Age matching and the second blind grade (10 Nov; PROCESS §47 applied for the first time)

Every staged item from this week (age-matched strata, on-age and off-age replications, KP-a's re-source) was graded
blind a second time by two graders: a Claude agent (reviews/2026-11-10-second-grader.yaml) and, under the new rule, a
model of another family, openai/gpt-6-sol served via Azure (cross_family_grade.py, reviews/2026-11-10-cross-family-grader.yaml,
same evidence, read level recorded: 9 full, 11 partial). The two second-round graders agree exactly on 20 of 32
clauses. Where they differ, the cross-family model is the stricter one, except on P7_level_ratio. Grades were
reconciled over all blind grades (§47.5) and recorded on each staged block (`grades_reconciled`), applying
with the staged evidence.

- **Firm, reconciled:** AT1_d dir, G4_skip dir, NWa_r dir, P1_gain dir, P1_share size.
- **Key roles once adopted:** P1_share_1101b moves up, fit-band -> acceptance. Four move down, fit-band ->
  report-only: AT3_beta, G4_map, P4_expert, P4_novice. Their on-age evidence is thinner (fewer studies) or does not
  support the clause at the model's age. LF_rt's direction is contested (Claude firm, cross-family hazy: the on-age
  replacement is sheet time, not item latency, with an interval derived rather than printed).
- **What this says:** age matching and evidence strength pull against each other. An on-age stratum is usually a
  small share of a meta-analysis, so moving a target onto the model's age often moves it down the grade ladder. The
  funnel (age-matched, discriminating) and the grade ladder have to be read together: of the staged 13 discriminating
  age-matched keys, those with a reconciled firm or soft band clause are the ones that can act as tests.
