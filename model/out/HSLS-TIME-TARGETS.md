# HSLS:09 maths homework time: person-level stability and links, for v8e6 time availability

Run 2026-11-01. Pre-registered in `hsls_time_targets.py`'s docstring and pushed before any record was read;
only variable and value labels were read first. Estimators are `survey_est.py`'s, as in `PISA-HSLS-TARGETS.md`. The
synthetic floor **passes** (all ten statistics within tolerance on 5 of 5 seeds, coverage 5/5). Blind: no simulation
result, trace or calibration file was opened. Raw files were deleted after the run; they come back through
`data/data-sources.json` (`hsls09`).

**Why.** The model's yearly optional practice volume is close to a deterministic function of each learner's rate.
v8e6 adds per-learner time availability, which needs the person-level share of homework-time variance (K38 section 5
lists it as not found for K–12) and how time relates to achievement, beliefs, SES and conscientiousness (K38 PI4, PI9;
K23 OC2, OC5).

## Setup

- US, grade 9 (fall 2009) and grade 11 (spring 2012), public-use student file.
- Time is maths-specific at both waves:
  - Grade 9: S1HRMHOMEWK, hours of maths homework/studying on a typical school day, 6 categories from "less than
    1 hour" to "5 or more".
  - Grade 11: S2MHOMEWRK, hours per typical school week, 8 categories from "no time" to "more than 9".
- Raw = weekly hours at category midpoints. Log = log(1 + weekly hours).
- The two items differ in reference period and categories, which lowers the cross-wave r. The difference is
  reported, not corrected.
- The grade-9 item is coarse. Of grade-9 students (weighted):
  - 58% answered "less than 1 hour" and 34% "1–2 hours".
  - 8% answered more.
- Weights, each with 200 BRR replicates:
  - W2W1STU for the cross-wave r.
  - W1STUDENT for grade 9.
  - W2STUDENT for grade-11 cross-sections.
- Theta rows are Rubin-pooled over the 5 imputations.
- **Within-school: not computable.** SCH_ID and X1NCESID are suppressed in the public-use file (every value is −5).
  Following the pre-registered rule, only zero-order r is given. Partial r given SES is reported as well, but it is
  not a substitute.

## Targets

Band = rule (a): the 95% CI widened ×1.5 about the point.

| Row | Statistic | Raw: est [95% CI]; band | Log: est [95% CI]; band | N | Status (pre-registered rule) |
|---|---|---|---|---|---|
| **S** stability, gr 9 → gr 11 | r(maths time₉, maths time₁₁) | .145 [.112, .179]; .095–.196 | **.177 [.152, .202]; .140–.214** | 14,705 | **calibration** (no independent K–12 sample) |
| **A** time–achievement, gr 9 | r(time₉, θ₉), zero-order | .027 [−.002, .057]; −.017–.072 | .043 [.014, .073]; −.001–.087 | 18,778 | raw: report-only (CI spans 0). Log: sign-only counted-eligible (d), agrees with K23 1.1's positive secondary r but is far smaller (≈.2 there) |
| **B** self-efficacy → time | r(time₉, X1MTHEFF) | .042 [.013, .072]; −.002–.086 | .053 [.028, .078]; .015–.091 | 18,313 | report-only (zero-order) |
| | **β given θ** | .036 [.006, .066]; −.009–.081 | .043 [.016, .070]; .003–.083 | 18,313 | counted-eligible: same sign as PISA 2022 median (.064). Raw is sign-only (d) |
| **B** interest → time | r(time₉, X1MTHINT) | .102 [.077, .126]; .065–.139 | .125 [.103, .146]; .092–.157 | 18,124 | report-only (zero-order) |
| | **β given θ** | **.100 [.075, .126]; .062–.138** | .121 [.097, .144]; .086–.156 | 18,124 | **counted-eligible**: same sign as PISA 2022 median value β (.063) |
| **G** SES gradient, gr 9 | mean hours, X1SESQ5 top / bottom | **1.09 [1.03, 1.16]; 0.99–1.19** | — | 18,778 | counted-eligible on sign (K23 OC5 > 1). Size far below K23's 1.3–1.4 |
| **C** preparedness proxy | r(time₉, PREP) | .114 [.092, .136]; .081–.146 | .136 [.115, .156]; .105–.166 | 18,717 | report-only (a proxy). Sign and size agree with K38 PI4 (r .13) |
| | β given θ | .112 [.090, .135]; .078–.146 | .132 [.111, .153]; .100–.164 | 18,717 | report-only |

**What PREP is.** A behavioural preparedness proxy: the mean of the reversed items "goes to class without pencil or
paper / without books / late". The item "without homework done" is left out, because it shares variance with
homework time by construction. PREP is not a trait measure. HSLS has no Big Five scale.

## Reported (not pre-registered as primary)

| Statistic | Est [95% CI] | Note |
|---|---|---|
| Stability on ordinal codes | .165 [.137, .193] | |
| Stability of total homework (maths + science + other), raw / log | .248 [.210, .285] / **.304 [.274, .334]** | N 11,359. Total time is more person-stable than maths time |
| r(maths₉, total₉) | .839 | Grade-9 maths time is mostly general homework time |
| Partial r(time₉, θ₉ \| SES), raw / log | .015 / .028 | Not a within-school estimate |
| r(time₉, X1SES), raw / log | .037 / .047 | |
| Mean weekly hours by SES quintile, gr 9 | 5.2, 5.0, 5.1, 5.3, 5.6 | Midpoint coding inflates the bottom category |
| SES ratio, grade 11 (by X1SESQ5, W2W1STU) | **1.66 [1.49, 1.85]** | Means 1.26 → 2.10 h/week. A finer item than grade 9; matches or exceeds K23 OC5 |
| β given θ₉ on time₉: identity, utility (raw) | .078 [.052, .104], .086 [.066, .106] | |
| X1SCHOOLENG (NCES engagement scale; items unverified): r, β given θ (raw) | .138, .138 | Probably includes the homework-done item |
| "Homework done" item alone, r (raw) | .138 [.114, .163] | |
| β of θ₉ given each belief | .01 to .03 | Achievement adds almost nothing to grade-9 time |
| **Grade 11 cross-section (W2STUDENT)**, raw / log | | |
| r(time₁₁, θ₁₁) | .226 [.201, .251] / .266 [.242, .291] | Positive at grade 11, as in K23 1.1 |
| β self-efficacy₁₁ given θ₁₁ | .025 [.000, .049] / .040 | |
| β interest₁₁ given θ₁₁ | .083 [.056, .110] / .115 | |
| r(time₁₁, X2MEFFORT maths class effort) | .223 [.195, .250] / .285 | β given θ .182 / .239. Concurrent effort scale |
| Mean weekly maths hours (midpoints) | grade 9: 5.2; grade 11: 1.6 | Different formats. The level is not comparable across waves |

## Reading for v8e6

- **The person-level share of maths homework time is small.** Over two years, observed r is .15–.18 for maths and
  .25–.30 for total homework. So at most about a fifth of the cross-sectional variance in maths minutes is a stable
  person level, plus whatever the coarse and mismatched items hide. The rest changes year to year or is noise.
- A per-learner availability term that persists across years should give an observed year-to-year r of ≈ .15–.30 on
  volume, not ≈ 1. If the rate fixes volume deterministically, the learner ordering is near-perfectly stable, and
  that rate contradicts these targets. This is a design inference, not a test.
- **What predicts time is small.** Given θ, interest (β .10) beats self-efficacy (.04), as in PISA's median.
  Preparedness behaviour is about .11–.14. Achievement contributes ≈ 0 at grade 9, and r ≈ .23 at grade 11. SES
  barely grades grade-9 maths time (1.09×) but does grade grade-11 time (1.66×).
- **Between-school variance cannot be identified**, because school IDs are suppressed. Restricted-use HSLS would
  give the school ICC and the within-school r (K23 OC2).
- **Caveat on the grade-9 item.** With 92% of students in two categories, the grade-9 item compresses every grade-9
  correlation. The grade-11 rows suggest these are lower bounds.
