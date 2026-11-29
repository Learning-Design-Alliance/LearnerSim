# PISA and HSLS:09 sizes for the expectancy-value rows (K35/K37)

Run 2026-11-01. Both analyses were pre-registered in their scripts' docstrings (`pisa_targets.py`, `hsls_targets.py`;
estimators in `survey_est.py`) before any record was read. Only labels and documentation were read first. Both
synthetic floors **pass** (planted values recovered on 5 of 5 seeds; CI coverage HSLS 5/4/5 of 5, PISA .87–1.00).
Blind: no v8e result, trace or calibration file was opened.

The files hold aggregates only. Raw files were deleted after the run; they come back through `data/data-sources.json`
(`pisa2022`, `hsls09`).

**Not run: PISA 2012.** www.oecd.org gives cloud sessions a Cloudflare challenge. The 2012 branch is written and
registered (`pisa2012`, codebook unverified) and runs once the file is placed (see "For David").

## Band rule (K35/K37)

(a) A 95% CI widened outward by half its half-width (×1.5 about the point; on the log scale for ORs).
(b) Two or more points without SEs: [min − .05, max + .05].
(c) A single point without an SE, or sources that disagree in sign: report-only.
(d) Sign-only: two independent samples agree in sign (each p < .05) but no band excludes zero.
(e) Design match: the model computes the statistic with the source's controls.
A row is counted-eligible under (a) or (b) with its sign replicated in an independent sample, or under (d).

For PISA, rule (a) is applied to the median across countries, using a 95% CI from 2,000 country bootstraps. The IQR
is the spread between settings. No band is adopted here; adoption goes through review.

## PISA 2022: maths value and expectancy against maths homework time, given maths achievement

Setup:
- 72 countries and economies, 437,517 students aged 15.
- Eight systems did not ask ST296 (homework time): GTM, IDN, KAZ, KHM, PRY, SLV, THA, VNM.
- Estimates are within country, with W_FSTUWT and 80 Fay replicates (variance ÷ 20), and the 10 PVs pooled by Rubin's
  rules.
- Each statistic is standardised within country. β is the standardised OLS coefficient with one belief plus the
  maths PV. Countries are weighted equally.

Variables:
- Time is ST296Q01JA, maths homework per school day, coded 1–6.
- Value is ST268Q01JA, "Mathematics is one of my favourite subjects".
- Expectancy is MATHEFF (self-efficacy WLE) and ST268Q04JA, "Mathematics is easy for me".
- PISA 2022 has no interest or instrumental-motivation index, so value is a single item.

| Statistic | Median [95% CI] | IQR | Range | Countries sig + / − | Band (a) | OECD (37) median |
|---|---|---|---|---|---|---|
| **β value → time \| maths** (K37 VP3) | .063 [.035, .097] | .014 to .124 | −.127 to .318 | 44 / 5 | .021–.113 | .052 |
| **β self-efficacy → time \| maths** | .064 [.047, .080] | .026 to .110 | −.086 to .241 | 48 / 4 | .039–.088 | .051 |
| β "easy for me" → time \| maths | .013 [−.019, .032] | −.061 to .063 | −.204 to .252 | 26 / 23 | −.035–.042 | −.019 |
| joint: β value (+ self-efficacy + maths) | .047 [.022, .072] | .002 to .096 | | 40 / 7 | .009–.084 | .037 |
| joint: β self-efficacy | .045 [.037, .056] | .024 to .080 | | 40 / 1 | .032–.062 | .042 |
| r(value, time), zero-order (K37 VP1 design) | .056 [.032, .071] | .005 to .113 | | 45 / 10 | .021–.079 | .031 |
| **r(self-concept item, interest item)** (K37 EV1) | .681 [.670, .693] | .659 to .703 | .534 to .776 | 72 / 0 | .665–.700 | .687 |
| partial r(self-concept, interest \| maths) (EV2) | .657 [.643, .664] | .629 to .676 | | 72 / 0 | .636–.668 | .644 |
| r(self-efficacy, interest) | .413 [.397, .427] | .381 to .448 | .295 to .557 | 72 / 0 | .388–.433 | .424 |
| partial r(self-efficacy, interest \| maths) | .341 [.333, .360] | .312 to .377 | | 72 / 0 | .329–.370 | .337 |

Single settings:
- United States: β value −.021 [−.062, .020]; β self-efficacy .051 [.002, .099]; β "easy" −.098 [−.145, −.051];
  r(self-concept, interest) .705.
- United Kingdom: .057 [.021, .092]; .080 [.036, .123]; −.004; .666.

Per-country rows are in `pisa2022-targets.json`.

**Reading.** Given maths achievement, both value and self-efficacy predict more maths homework time by about .06 SD
per SD (median), small and positive in most countries. The zero-order value–time r of about .06 is far below K37
VP1's .276. VP1 measured time on homework-specific motivation, while PISA's value item is subject liking.
"Maths is easy for me" splits by country (26 vs 23 significant), as K23 warns: minutes also index struggle. Single
items correlate .68 (self-concept with interest). That is above K37 EV1's band (.41–.67) and above the HSLS scales
below.

## HSLS:09 public-use: grade-9 maths beliefs against later advanced maths and dropout, given grade-9 maths theta

Setup:
- US, fall of grade 9 in 2009 (N 23,503).
- Beliefs: X1MTHEFF (self-efficacy), X1MTHID (identity), X1MTHINT (interest in the fall 2009 maths course),
  X1MTHUTI (utility). Each is z-scored with the analysis weight and enters one at a time with z(theta), primary.
- The five X1TXMTH imputations are pooled by Rubin's rules, with 200 BRR replicates (NCES 2018-140 eq. 6-1).
- Weights: W3W1STUTR for transcript outcomes and X3EVERDROP; W4W1STU for X4 outcomes; W1STUDENT for correlations.
- Every variable the request needs is in the public-use file.

OR per SD:

| Outcome (weighted prevalence; N) | Belief | Zero-order | **Given theta** | + SES | All four + theta | Band (a) on given theta |
|---|---|---|---|---|---|---|
| Advanced maths: transcript ≥ precalculus (.35; 14,126–16,085) | self-efficacy | 1.70 [1.60, 1.80] | **1.27 [1.19, 1.36]** | 1.28 | 1.09 [0.99, 1.19] | 1.15–1.40 |
| | identity | 1.92 [1.80, 2.05] | **1.34 [1.26, 1.44]** | 1.38 | 1.27 [1.15, 1.40] | 1.22–1.49 |
| | interest | 1.48 [1.40, 1.57] | **1.27 [1.19, 1.35]** | 1.30 | 1.14 [1.03, 1.25] | 1.15–1.40 |
| | utility | 1.06 [1.00, 1.12] | **1.08 [1.00, 1.17]** (p .045) | 1.11 | 0.92 [0.84, 1.02] | 0.96–1.22 |
| Calculus or AP calculus (.15) | self-efficacy | 1.87 | **1.28 [1.17, 1.41]** | 1.30 | 1.02 | 1.11–1.48 |
| | identity | 2.34 | **1.52 [1.38, 1.66]** | 1.57 | 1.37 | 1.32–1.74 |
| | interest | 1.70 | **1.43 [1.30, 1.56]** | 1.47 | 1.33 | 1.24–1.64 |
| | utility | 1.06 | **1.08 [1.00, 1.17]** | 1.11 | 0.85 | 0.96–1.21 |
| Ever dropped out by 2016, X4EVERDROP (.18–.19; 13,799–15,724) | self-efficacy | 0.73 [0.67, 0.78] | **0.87 [0.81, 0.94]** | 0.87 | 0.91 | 0.78–0.98 |
| | identity | 0.73 [0.68, 0.78] | **0.93 [0.86, 1.00]** (p .06) | 0.91 | 0.94 | 0.83–1.04 |
| | interest | 0.80 [0.73, 0.87] | **0.91 [0.83, 1.00]** (p .04) | 0.89 | 0.97 | 0.80–1.04 |
| | utility | 0.94 [0.87, 1.03] | **0.95 [0.88, 1.03]** | 0.93 | 1.03 | 0.85–1.08 |
| Known dropout episode by 2013, X3EVERDROP (.12) | self-efficacy | 0.71 | **0.85 [0.77, 0.92]** | 0.84 | 0.94 | 0.74–0.97 |
| | identity | 0.69 | **0.86 [0.79, 0.94]** | 0.84 | 0.88 | 0.76–0.98 |
| | interest | 0.75 | **0.85 [0.77, 0.94]** | 0.83 | 0.97 | 0.73–0.99 |
| | utility | 0.90 | **0.90 [0.83, 0.98]** | 0.87 | 0.98 | 0.80–1.02 |
| *Post hoc:* no HS credential, Feb 2016 (.05) | self-efficacy | 0.66 [0.58, 0.76] | 0.82 [0.71, 0.95] | 0.81 | 0.92 | 0.66–1.03 |
| | identity | 0.61 | 0.81 [0.69, 0.95] | 0.79 | 0.81 | 0.64–1.03 |
| | interest | 0.73 [0.64, 0.83] | 0.86 [0.76, 0.98] | 0.83 | 0.99 | 0.71–1.05 |
| | utility | 0.97 | 0.99 [0.88, 1.11] | 0.95 | 1.08 | 0.83–1.18 |

About the post-hoc row: X4EVERDROP counts temporary episodes. Of the 2,444 students coded 1 (unweighted), 1,173 hold
a diploma by 2016. The no-credential row is the permanent-exit reading. It was added after the first run and is
exploratory.

Correlations (BY weight, theta imputations pooled):

| Pair | r [95% CI] | partial r \| theta | Band (a) on r |
|---|---|---|---|
| **self-efficacy, interest** (K37 EV1) | .546 [.528, .563] | .517 [.498, .536] | .519–.572 |
| self-efficacy, utility (EV3) | .359 [.333, .386] | .375 [.349, .401] | .320–.399 |
| interest, utility | .424 [.402, .446] | .432 [.410, .455] | .391–.457 |
| identity, interest | .544 [.528, .560] | .514 [.497, .532] | .519–.568 |
| self-efficacy, identity | .576 [.557, .595] | .522 [.501, .543] | .547–.605 |

**Reading.**
- Given grade-9 theta, each of self-efficacy, identity and interest raises the odds of reaching precalculus by about
  1.3 per SD. Utility adds almost nothing. With all four beliefs entered together, identity and interest lead,
  self-efficacy falls to about 1.1, and utility turns slightly negative.
- This qualifies K37 CC1 (Jiang's partial r .01 with STEM credits). Beliefs barely move the number of credits, but they
  do move the level of the highest maths course reached.
- Dropout odds fall about 0.85–0.9 per SD of self-efficacy given theta. Utility does not predict dropout.
- HSLS re-sizes Jiang 2020's sample, so it does not replicate it independently. It also does not reproduce K37's
  r .46 / partial .42 for self-concept with intrinsic value: here self-efficacy with interest is .55 / .52. Jiang's
  constructs or controls (also English GPA and SES) may differ; this is unverified.

## Rows by the band rule, and what the simulation can compute

| Row | Model-computable form | Size and band | Status |
|---|---|---|---|
| VP3 value → practice given pre | β of z(v̂_I) on optional maths practice minutes/week, controlling z(pre) | median β .063, band .021–.113 (PISA) | **counted-eligible.** 44 of 49 significant countries agree in sign. *Differs:* homework is partly assigned, and time indexes struggle too. |
| VP3b expectancy → practice given pre | same, with z(Ŝ) | β .064, band .039–.088 (MATHEFF) | **counted-eligible** for self-efficacy (48/4). Report-only for the "easy" self-concept item (sign differs by country). |
| VP1 value → time, zero-order | r(v̂_I, minutes) | median r .056, band .021–.079 (PISA), against K37's .18–.38 | Report-only. The two sources disagree in size by setting and instrument; they need review before either band is used. |
| CC2 interest → advanced course | logit P(advanced track) ~ z(v̂_I) + z(pre), one belief | OR 1.27, band 1.15–1.40 (HSLS) | **counted-eligible.** Sign replicated by Esposito 2026 (K37 CC2). |
| CC3 expectancy → advanced course | same with z(Ŝ) | OR 1.27, band 1.15–1.40 (HSLS) | **counted-eligible.** Esposito's sign agrees (K37 CC3). |
| CC2u utility → advanced course | same with z(v̂_U) | OR 1.08 (p .045), band 0.96–1.22 | Report-only. The band includes 1, and no second sample sizes it. |
| CC4 which belief leads | joint model | identity ≈ interest > efficacy > utility (HSLS) | Report-only (K37 rule c stands). |
| EX1 motivation → exit, zero-order | logit P(exit) ~ z(v̂_I) | OR 0.80 [0.73, 0.87] (HSLS X4EVERDROP), band 0.70–0.91 | **sign-only counted-eligible (d).** Vallerand 1997 agrees (p < .0001). *Differs:* includes temporary dropout. |
| EX2 belief → exit given achievement | logit ~ z(belief) + z(pre) | efficacy OR 0.87, band 0.78–0.98; interest 0.91, band 0.80–1.04 (HSLS) | Report-only, as pre-registered. No independent sample controls achievement. |
| EV1 r(Ŝ, v̂_I) | r of the readouts, ages 14–15 | HSLS scales .546 (band .519–.572); PISA single items median .681 (band .665–.700); Esposito .60/.62; Jiang .46 | **counted-eligible** (positive in every sample). The size depends on the instrument, which the per-source bands do not cover. Under rule (b) across the four sources the band would be .41–.73. Choose through review. |
| EV2 partial r(Ŝ, v̂_I \| pre) | partial r | HSLS .517; PISA .657 | counted-eligible on sign; size as EV1 |
| EV3 r(Ŝ, v̂_U) | r | HSLS .359 (band .320–.399), and below EV1 in both datasets | counted-eligible (direction: less than EV1) |

Every row needs only readouts the simulation already defines: v̂_I, v̂_U, Ŝ, the pre test, optional practice minutes, an
advanced-track choice and exit. Rows that need an identity readout (HSLS identity) have no model counterpart.

## For David: PISA 2012

Place two files in `$SCRATCH/pisa2012/`, or set `PISA2012_DIR`. Both come from
https://www.oecd.org/en/data/datasets/pisa-2012-database.html, downloaded in a browser:
- `INT_STU12_DEC03.txt`, unzipped from `INT_STU12_DEC03.zip` under "Data sets in TXT format".
- `SPSS syntax to read in student questionnaire data file.txt`, under "SAS and SPSS control files".

Sizes were not checked: the zip is probably about 250–300 MB and the txt about 1 GB unzipped (unverified). Record the
md5 and bytes in the `pisa2012` registry entry, verify the codebook labels, then run `python3 pisa_targets.py
analyse 2012`. The OECD terms allow a team copy, so a mirror (`data/INTERNAL-MIRROR.md`, OK) would spare later
sessions the browser step.
