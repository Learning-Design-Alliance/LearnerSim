# OFF-age blind target review, batch 2 (2026-11-04, Denver)

Rows: every statistic below is coded `match: OFF` in `target-ages.json`, or has a source whose age is not known
(N1, NWc, NWi, and LA_r, coded PART with ages unconfirmed). The simulator's ages are [sealed] to [sealed], and the
harnesses read year 2 (about 9.5 to 10.5) unless stated. For each row the question is: at ages 8 to 11, on this
instrument, what band does the evidence support? Batch 1's rows are not repeated here.

**Blindness.** Not opened: `out/` (except `out/audit/target-ages.md` and `target-ages-verified.md`), STATUS,
QUEUE, PREREGISTRATION, any RESULT file, anything under any of the programme's private research folders or
`a separate study`. Read: `patterns.py` (bands and the code for each statistic),
`open_tasks.py` (`raters_needed`, `run`: NW-c and NW-i), `targets.py`, `target-ages.json`, the two audit files,
`a literature note` strands K3, K20, K24, J2, J3, K2, K35, K39, K41, K43, K49, K59, I3 and
`DIFFICULTY-SOURCES.md`, and the earlier blind reviews (style, and the G2, NW-i and LA reviews, so as not to redo
them). Every DOI cited was resolved at api.crossref.org on 4 Nov 2026, with title and first author matched.
Read levels: FULL (full text), ABS (abstract), SECONDARY (a summary or index record), REPO (a strand's quote of
the source, with the strand's own read level in brackets). A number marked "derived" is computed here from
source numbers. Nothing about the simulator was sent outside.

## Verdict table (strongest support first)

| # | Row(s) | Band now | Verdict | Age-appropriate basis |
|---|---|---|---|---|
| 1 | `KPa_intuitive` | ≥ [sealed] | **STANDS** (age makes it easier to meet) | Steinle & Stacey 2004, Years 4–10 decimals (REPO, FULL); Resnick et al. 1989, Grades 4–6 (REPO, FULL) |
| 2 | `IL1_d1` | [sealed] to [sealed] | **STANDS** (on-age point sits above it) | Taylor & Rohrer 2010, Grade 4, ages 10–11 (REPO, FULL); Brunmair & Richter 2019 (REPO, FULL) |
| 3 | `TG_ratio`, `TG_routine` | ≥ [sealed]; −[sealed] to [sealed] | **REPORT-ONLY** (the sign reverses at Grades 2–5) | Sinha & Kapur 2021 meta-analysis (ABS) |
| 4 | `G2_partial` | −[sealed] to −[sealed] | **STANDS** | Baker et al. 2024, Grades 5–7 (REPO, FULL); Richey et al. 2021, Grades 5–6 (REPO, FULL) |
| 5 | `G2_share` | .01 to .06 | **STANDS** (age transfer, disclosed) | no observation-based rate below Grade 6 found; the Grade 5–6 rates are detector shares on another scale |
| 6 | `B1_test` | [sealed] to [sealed] | **STANDS** (sign and smallness) | TIMSS 2019 Grade 4 international results (FULL, web report) |
| 7 | `T1_dip_share` | .60 to .90 | **REPORT-ONLY** (the age source points below the band) | Schlagmüller & Schneider 2002, ages 8–12 (ABS); Bjorklund et al. 1997 (ABS) |
| 8 | `TF_ratio` | [sealed] to [sealed] | **RE-STATE to the sign only (ratio > 1); level report-only** | Star & Rittle-Johnson 2009, Grades 5–6 (ABS); Alfieri et al. 2013 (ABS) |
| 9 | `TK_trap` | > 0 | **STANDS** (weak; sign only already) | Hill & Chin 2018 (ABS; grade not read); Sadler et al. 2013 is middle school |
| 10 | `LA_r` | ≥ [sealed] | **STANDS** (weak; no age moderator reported) | Breuer et al. 2023, quantitative r .85 uncorrected (FULL) |
| 11 | `Z3_increase` | [sealed] to [sealed] | **STANDS** (age transfer, disclosed) | no assistance-metric study below Grade 8 found |
| 12 | `V8E5_effort_on_value_given_sc` | .25 to .45 | **REPORT-ONLY** | Guo et al. 2016 is Grade 9; no given-self-concept effort slope below 14 found |
| 13 | `LB_ratio_k`, `N1_low/high`, `NWc_gap_sd`, `NWi_wicked`, `S1_harvesters` | various | **REPORT-ONLY** | no source at ages 8–11 for any of them, and N1, NWc and NWi have no source age at all |

## Row by row

### [sealed] KPa_intuitive: STANDS

**Harness.** `kp_end`: on each misconception component's everyday-context trap items, the share of wrong answers
whose kind is the intuitive one, `(ke == 1).sum() / (ke != 0).sum()`, pooled over components. Higher is more
intuitive.

**Current source.** Steinberg & Sabella 1997, via Bao & Redish: university engineering students
(`target-ages-verified.md`, SECONDARY).

**Age.** Steinle & Stacey 2004, MERGA 27 proceedings, no DOI (REPO K41 2.1, FULL): 3,204 Melbourne students in
Years 4–10, 30-item decimal comparison test, students coded A (apparent expert), L, S (the two named
misconceptions) or U (unclassified). First test, Year 4 (n 336): A 4, U 13, S 9, L 74%. Year 5: 24, 16, 14, 46.
K41's derived U share of non-expert codes is .14 (Year 4), .21 (Year 5), rising to .58 (Year 10). So the
misconception-coded share of non-experts is .86 at Year 4 and .79 at Year 5 (derived, 1 − U share). Resnick et al.
1989 (REPO K43, FULL, Table 6), France Grade 4 (n 37): whole-number .41, zero .11, fraction .08, expert .30,
unclassified .11. Rule users among non-experts: .86 (derived).

**Sign.** The band is a floor, and at 9–10 the systematic share is higher than at older ages, not lower. The sign
is right and the band is easier to meet at age 10. The fit is not exact: Steinle codes students, not answers, and
the items are school decimals, not everyday framings.

### [sealed] IL1_d1: STANDS

**Harness.** `il_interleaving`: chess and typing components, blocked (cued) against interleaved (uncued) practice.
The statistic is the test composite one day later, (interleaved − blocked) / SD. A positive value favours
interleaving.

**Current source.** Rohrer et al. 2015 (Grade 7) and Brunmair & Richter 2019, 10.1037/bul0000209 (REPO K49,
FULL): mathematical tasks g .34 [.11, .57], k 45; the benefit rises with between-category similarity.

**Age.** Taylor & Rohrer 2010, *Applied Cognitive Psychology* 24(6), 837–848, 10.1002/acp.1598 (REPO K49, FULL):
Grade 4, ages 10–11, n 24, spacing equated. Test 1, one day later: 77% against 38%, d 1.21. Its 95% interval is
about .34 to 2.08 (derived, n 12 + 12). The sign agrees, and the interval overlaps the band from .34 to .70. The
point estimate is above it, but on four highly similar prism formulas, where Brunmair's similarity moderator
predicts the largest effect. The harness's chess and typing components are not that similar. The band stands. If
the harness's components are made similar, the upper edge would need raising.

### 3. TG: REPORT-ONLY

**Harness.** `tf_tg`, second branch: invent-then-tell against tell-then-practice on one maths component.
`TG_routine` = routine test difference (invent − tell). `TG_ratio` = far-transfer mean, invent / tell.

**Current source.** Schwartz et al. 2011, Grade 8 (`target-ages-verified.md`, SECONDARY).

**Age.** Sinha & Kapur 2021, *Review of Educational Research* 91(5), 761–798, 10.3102/00346543211019105 (ABS;
REPO J2 5.5): 53 studies and 166 comparisons, PS-I against I-PS, g .36 [.20, .51]. But "Contrasting trends were ...
observed for younger age learners (second to fifth graders) ... for which effect sizes favored I-PS." The subgroup's
size and interval were not read (the full text could not be reached).

**Sign.** At Grades 4–5 the only age-graded source puts invention-first below telling-first. That is a ratio
below 1, against a band of ≥ 1.8. The routine band (−.08 to .08) is a null that was set by the Grade 8 study; at
Grades 2–5 the reversal would plausibly appear on the routine test too, but the outcome type behind the
reversal was not read. Both rows are report-only. If one is counted, its sign at this age is ratio ≤ 1, and a
band needs the subgroup estimate.

### 4–5. G2: partial STANDS; share STANDS (disclosed transfer)

**Harness.** `v5b_patterns`, year 2, maths. `G2_share` = share of attempts that are gaming. `G2_partial` =
r(gaming rate, post), both residualised on the pre-test. The band is negative.

**Current source.** Baker et al. 2004, middle school, N 70 (already corrected to [−.55, −.09] by the blind review
of 4 Nov 2026).

**Age.** Baker et al. 2024, *Instructional Science* 53(2), 10.1007/s11251-024-09679-3 (REPO K59 2.2, FULL,
prepublication draft): three Decimal Point samples (game for Grades 5–7). Given the pre-test (β .71, .72), the
gaming β on the post-test is −.16 (Study 1), −.17 (Study 3) and −.12 (Study 2). Richey et al. 2021, AIED,
10.1007/978-3-030-78292-4_28 (REPO K59 2.1, FULL), 174 students in Grades 5–6: gaming (problem solving) β −.30
given pre-test. All four are negative, so the sign holds at ages about 10–12. They are βs, not partial rs, and are
not converted here. With R² about .6 in these models, a partial r is larger in magnitude than the β, which keeps it
inside the band. `G2_partial` stands.

For the share, Richey reports detector-coded gaming of .14 (game) and .27 (tutor). The detector's unit is not the
observed-time share that Baker 2004 (3%) and the band use, so it is not evidence either way. No observation-based
rate below Grade 6 was found. The share stands as a disclosed transfer, with the earlier review's attempt-share
caveat unchanged.

### [sealed] B1_test: STANDS

**Harness.** `v5d_end`: r(maths belonging, post). The pattern also needs `B1_map > B1_test`.

**Current source.** Korpershoek et al. 2020, secondary education.

**Age.** TIMSS 2019 International Results, "Students' Sense of School Belonging", Grade 4 mathematics (no DOI;
FULL, web report): high belonging 58% of students, average 508; some 34%, 498; little 8%, 484. Achievement rises
with belonging at Grade 4, and the high–little gap is 24 scale points (derived). The sign agrees, and the size is
small. This is school belonging, not maths belonging, and the figures are pooled across countries. No r was
printed, so the band's edges are not tested, only its sign and its smallness.

### 7. T1_dip_share: REPORT-ONLY

**Harness.** `t1_transitions`: for each learner × hyper-component with a discovery at attempt `disc_n`, whether
mean accuracy over the 5 attempts after is below the 5 before (strict). The statistic is the share of such dips.
Note that ties count as no dip, so a world with no change gives a share below .5, not .5.

**Current source.** Donner & Hardy 2015, 10.3758/s13423-015-0811-x (REPO I3 9.1, FULL): online adults, speeded
scores, a drop in 78% of transitions.

**Age.** Schlagmüller & Schneider 2002, *Journal of Experimental Child Psychology*, 10.1006/jecp.2002.2655 (ABS):
children aged 8–12, an 11-week microgenetic sort-recall study. "Changes from nonstrategic to strategic behavior
occurred suddenly ... Once children began using organizational strategies, their recall performance improved
immediately." Against this, Bjorklund et al. 1997, 10.1006/drev.1997.0440 (ABS; REPO K20 4.2): "over half of
training conditions showed at least one type of utilization deficiency", more often for younger children. But that
is trained, not spontaneous, use, and a deficiency is no benefit, not a dip. At ages 8–12 the closest evidence on
spontaneous discovery points to an immediate gain, so the dip share would be below .60. Donner's dip is also in
scores that include speed, and the harness reads accuracy only. Report only. A band would need a microgenetic
arithmetic study at ages 8–11 that reports accuracy around discovery.

### [sealed] TF_ratio: RE-STATE to the sign (ratio > 1)

**Harness.** `tf_tg`, first branch: a comparison lesson against two separate case lessons on one component. The
statistic is the far-transfer test mean, compare / separate.

**Current source.** Gentner et al. 2003, undergraduates, 48% against 19% (`target-ages-verified.md`, FULL).

**Age.** Star & Rittle-Johnson 2009, *Journal of Experimental Child Psychology*, 10.1016/j.jecp.2008.11.004 (ABS):
157 fifth- and sixth-graders, comparing estimation strategies against reflecting on them one at a time. "Students
who compared were more flexible problem solvers", and comparison "supported greater conceptual knowledge, but only
for students who already knew some estimation strategies." Alfieri, Nokes-Malach & Schunn 2013,
10.1080/00461520.2013.775712 (ABS; REPO I3 13.2): d .50 [.44, .56]. Its four reliable moderators (objective,
principle given, content, test lag) do not include age (SECONDARY: a search summary of the abstract). The sign
holds at Grades 5–6. The ratio is not sized at any age below university, and it depends on the separate arm's
base rate (19%), which nothing ties to age 10. Count the sign; report the ratio.

### [sealed] TK_trap: STANDS (weak)

**Harness.** `tk_teacher`: end-of-year accuracy on trap items, learners whose teacher knows the misconception minus
those whose teacher does not, averaged over components. It must be > 0, and above the same contrast on non-trap
items.

**Age.** Sadler et al. 2013, 10.3102/0002831213477680 (REPO J2 3.1, ABS), is middle-school physical science. Hill &
Chin 2018, *AERJ*, 10.3102/0002831218769614 (ABS): 284 teachers; knowledge of student misconceptions "proved more
difficult to measure, yet still predicted student outcomes in one model". The grade of that sample was not read, so
it is not established as on-age. Nothing found reverses the sign at younger ages. The band is only a sign, so it
stands, weakly.

### 10–[sealed] LA_r and Z3: STANDS, weakly

- **LA_r** (`la_formats`: r(MC, CR) on the same items, disattenuated by split halves). Breuer et al. 2023,
  10.1098/rsos.220456 (FULL, PMC10154931): quantitative knowledge, uncorrected r .85 [.67, 1.00], k 24.
  Stem-equivalence did not moderate r. No age moderator is reported for the correlations. "Most of the original
  studies did not report the test-takers' exact ages." Disattenuated values sit above the uncorrected ones. The
  band stands, with no age-graded basis.
- **Z3_increase** (`z3_assistance`: r(post, fit of unaided accuracy + hint rate + bottom-out rate) − r(post, unaided
  accuracy)). Feng et al. 2009 is Grade 8 (REPO J3 7.3). No assistance-metric study below Grade 8 was found. The
  precondition, help seeking that varies with achievement, holds at Grade 4 (Puustinen 1998, batch 1, row 5). The
  sign has no reason to reverse. The size is a transfer.

### 12. V8E5_effort_on_value_given_sc: REPORT-ONLY

**Harness.** `v8e5_stats`: the coefficient of z(value readout, α .80) in z(effort readout, α .80) ~ z(value) +
z(self-concept readout, α .85), at the start of year 2.

**Source.** Guo et al. 2016, 10.1177/2332858415626884 (REPO K35 3.3, 5.3, FULL), Grade 9: global value β .35 on
self-rated effort, with self-concept falling to −.02 once value is entered. No effort-on-value slope given
self-concept below age 14 was found in K35, K39 or K58. At ages 8–9, latent r(competence beliefs, intrinsic
value) is already .72–.80 (K39 EY1). As batch 1's adversary noted, collinearity alone does not fix the direction in
which a conditional slope moves. That needs r(effort, value) and r(effort, self-concept) at age 10, and no source
gives them. Report only.

### 13. Rows with no age evidence: REPORT-ONLY

- **LB_ratio_k** (`lb_known`: chance-corrected recognition / recall after 3–125 months, weighted by Conway's
  cohorts). The source is a university course (Conway et al. 1991). No study of children's long-term recognition
  against recall of taught content was found. The floor of 1.69 has no age basis.
- **N1_low, N1_high** (`n1_tipping`: adoption in the practice game at committed shares .10–.35). Centola et al. 2018
  report no age (`target-ages-verified.md`). No tipping-point experiment with children was found.
- **NWc_gap_sd** (`open_tasks.run`: the logistic skill gap, in SD of `z`, between the familiar-route-present and
  -absent arms). Chess players' ages are not established, and the scale is chess rating. No child Einstellung
  study gives a skill-equivalent gap.
- **NWi_wicked** (`raters_needed`, raters for relative G .80). The band was just re-stated (4 Nov 2026) on adult
  divergent-thinking ratings, with REPORT-ONLY named as the fallback if the task mismatch was judged too large. No
  G-study of raters scoring children's open products was found, so with the age gap added the fallback applies.
- **S1_harvesters** (share of learners with ≥ 5% harvesting attempts). MOOC certificate harvesting by adults
  (Alexandron; Northcutt). It has no analogue at ages 8–11 in any source found.

## Where age moves the band most

1. **TG**: the far-transfer advantage of invention reverses in Grades 2–5 (Sinha & Kapur 2021), so ≥ 1.8 has the
   wrong sign at age 10.
2. **T1**: spontaneous strategy discovery at 8–12 is followed by immediate gain (Schlagmüller & Schneider 2002),
   so the dip share should fall below .60.
[sealed] **KPa_intuitive and IL1_d1** move the other way: at Years 4–5 the systematic share of non-expert answers is
   about .8 or more, and the Grade 4 interleaving effect (d 1.21) sits above the band's upper edge. Both bands
   stand.
