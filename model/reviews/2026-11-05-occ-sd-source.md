# OCC_SD from published evidence: occasion variance in children's maths tests

2026-11-05. Written by an agent working only from the source literature and the code, blind to every model output.
Files opened in this study: `world.py` (`OCC_SD`, `test_score`, `item_eta`, `logistic_resp`, the item-model
constants), the `OCC_SD` entry of `constants.yaml`, and PLAYBOOK.md §4.4. I opened nothing under `out/`, `traces/`,
`reviews/` (apart from writing this file), `STATUS.md` or the ledger, and I ran no simulation. The only number I took
from the repository is the code's own `OBS_ABILITY_SD = 1.28` and the constants note's pre-stated screen size (0.3, "occasion
share about .05"). I read that note before I searched, so this derivation is not blind to it. It does not depend on it either.

**Question.** In grades 3–6 maths achievement tests, what share of the variance between two sittings a short time apart
(days to two weeks) is occasion variance (the person × occasion, or transient, component), separate from item sampling?

## 1. Mapping: from an occasion share to OCC_SD (written before reading any source)

In `test_score` (world.py l.2496–2560) each item's logit is

    eta[n, j] = core[n, j] + ZETA * tau[n, j] + noise[n, j] + OCC_SD * z[n]

where `core = ability(theta_k) - delta` (times `a` under OBS_2PL), `tau` is test effort (a person part plus N(0, 0.6)
item noise), `noise ~ N(0, IDIO_SD)` per item, and `z ~ N(0, 1)` is drawn once per learner, calendar day and domain
(stream `[seed, 9971, day, d]`). The score is the mean over items of Bernoulli draws with
p = observed(respond(logistic_resp(eta), known(theta/L)) x notice, ...).

Decomposed in G-theory terms on the logit scale:
- **person (universe score), σ_P²**: the variance across learners of each learner's mean systematic logit (mean of
  `ability(theta_k)` over the sampled components, plus `ZETA` x the person part of `tau`);
- **person × occasion, σ_po² = OCC_SD²**: `z` moves every item of a sitting together and is fresh at the next sitting;
- **person × item and residual**: component-to-component spread in ability, fresh `delta` per learner (no `form`), the
  item part of `tau`, `IDIO_SD`, the Bernoulli draw. These average down with the number of items.

z and the person term shift every item's logit in the same way, so after linearising the link they are scaled by the
same slope, and the share is preserved:

    f = σ_po² / (σ_P² + σ_po²)            (occasion share of the non-item, systematic variance)
    OCC_SD = σ_P * sqrt(f / (1 - f))

A source that reports s, the occasion share of *observed*-score variance, gives f = s / R_eq, where R_eq is the
same-occasion (equivalence) reliability. Equivalently f = (R_eq - R_eq+stab) / R_eq, where R_eq+stab is the
cross-occasion alternate-forms correlation (the coefficient of equivalence and stability). In a G-study, f is simply
σ²(po) / (σ²(p) + σ²(po)), whatever the number of items.

With σ_P = OBS_ABILITY_SD = 1.28 (the code's measured within-component ability SD), the formula gives:

| f | .02 | .03 | .04 | .05 | .06 | .07 | .08 | .10 |
|---|---|---|---|---|---|---|---|---|
| OCC_SD | 0.18 | 0.23 | 0.26 | 0.29 | 0.32 | 0.35 | 0.38 | 0.43 |

**Two caveats on the mapping, both for the main session.**
1. σ_P is not exactly 1.28. The test averages several components (which lowers the SD if component abilities are not
   perfectly correlated), and the person part of `ZETA * tau` adds to it. So the portable result is the ratio, not the
   number: **OCC_SD ≈ 0.25 σ_P** (range 0.18–0.29 σ_P).
2. Person differences reach the score along two paths, the logit `eta` and the known-state `known(theta/L)`. The occasion
   term reaches it only through `eta`. On the score scale, then, a given OCC_SD yields a slightly *smaller* f than the logit
   algebra says, and the value above is a lower edge rather than a centre. The faithful check is on the score scale,
   using the design the sources used: two parallel forms in one sitting and the same pair a week later
   (`patterns.parallel_rel` already gives two forms one occasion). The criterion is
   **(r_same-day − r_cross-day) / r_same-day ≈ .06, acceptable .03–.08**. Set this as the target before OCC_SD is
   switched on, and tune OCC_SD to it rather than to the table.

## 2. Sources and printed numbers

### A. Al-araida & Alshraifin (2022), grade 5 maths, two-week retest. Directly on target.
Al-araida, M. A. A., & Alshraifin, N. K. (2022). The detection of the contribution of multiple sources of variance in the
reliability of a test in mathematics by using generalizability theory. *Journal of Educational Sciences* (King Saud
University), 34(2), 193–218. Open PDF: https://jes.ksu.edu.sa/sites/jes.ksu.edu.sa/files/02lryd_wlshryfyn.pdf

- Design (English abstract): 243 fifth-graders, 12 complex number-and-operations tasks in 4 formats, 3 judges, "applied
  to them twice with a time two-week interval", fully crossed p × t × j × o, EduG.
- G-study table (Table 2, PDF p.17, journal p.209), variance components (% of total): **P 0.495 (24.9%)**, **P×O 0.040
  (2.0%)**, O 0.003 (0.1%), P×T 0.356 (17.9%), **P×T×O 0.440 (22.1%)**, residual 0.280 (14.1%).
- f = 0.040 / (0.495 + 0.040) = **.075**.
- Notes: the tasks are constructed response and rated by judges, not selected-response items. The large P×T×O
  component (task-specific day effects) averages out over items. In the simulator its analogue is per-item noise, not
  OCC_SD. One study, one country, no interval on the components.

### B. Anderson, Alonzo & Tindal (2013), easyCBM CCSS maths, grades 6–8, one-week retest
Anderson, D., Alonzo, J., & Tindal, G. (2013). *Study of the reliability of CCSS-aligned math measures (2012 research
version): Grades 6–8* (Technical Report No. 1312). Behavioral Research and Teaching, University of Oregon.
https://brtprojects.org/wp-content/uploads/2022/07/TechRpt1312.pdf

- Design (pp.4–5): all students in two middle schools (about 250 and 860 students), two 20-item forms in succession, "then
  administered the same two test forms again one week later", with random assignment to form-order conditions.
- Item × person × occasion G-studies, per form (Appendix B, printed pp.51–104), proportions of total variance,
  Student / Student×Day:
  - Gr 6, forms 6–10: .096/.006, .102/.001, .116/.012, .082/.005, .082/.002 → f = .059, .010, .094, .057, .024
  - Gr 7, forms 6–10: .074/.010, .071/.007, .075/.000, .050/.010, .091/.000 → f = .119, .090, .000, .167, .000
  - Gr 8, forms 6–10: .055/.000, .069/.000, .081/.007, .069/.011, .085/.011 → f = .000, .000, .080, .137, .115
  - 15 CCSS forms: **median f = .059, mean .063, pooled .064**. The sixth table per grade, labelled "Form 10" a second
    time, is presumably the NCTM form. It is excluded. Its grade-8 values repeat grade 6 form 6 exactly (.096/.006),
    which looks like a copying error in the report.
- Total-score (forms:persons) × valid × occasion analyses (printed pp.105–110): Student / Student×Day = gr 6 .382/.034
  (**f = .082**), gr 7 .374/.000 (**.000**), gr 8 .378/.032 (**.078**).
- Classical statistics, for scale (Table 24, p.41): one-week test-retest r .52–.78 by form. Alpha on the 20-item forms
  was .55–.85. These are short, low-reliability forms.
- Notes: grades 6–8, which overlap the target only at grade 6. One district. No intervals. Several components estimate at
  zero, so the per-form figures are noisy.

### C. MAP Growth 2024–25 Technical Report, grades 3–6 maths: an upper bound in the target population
NWEA (2026). *MAP Growth Technical Report 2024–2025* (dated 2 April 2026). https://www.nwea.org/uploads/MAP-Growth-Technical-Report-2025.pdf

- Table 7.7 (p.71), marginal reliability (the coefficient of equivalence) for maths, winter/spring: gr 3 .95/.96, gr 4
  .96/.96, gr 5 .96/.97, gr 6 .96/.97.
- Table 7.10 (p.76), test-retest with alternate (adaptive) forms, maths winter–spring: **gr 3 .89 (N 813,405), gr 4 .90,
  gr 5 .92, gr 6 .91**. Fall–winter: .88, .90, .91, .90.
- (R_eq − r_ws) / R_eq = .068, .062, .047, .057. This is **an upper bound on f**, because the winter–spring interval
  (about 3–4 months) also contains real differences in growth. §7.6.2 (p.75) says the retest spans "several months versus
  the typical two or three weeks".
- Notes: marginal reliability is model-based. If it overstates equivalence, the bound is loose. Nonetheless, in the target
  grades and at very large N, occasion variance plus growth heterogeneity cannot exceed about 5–7% of the systematic
  variance. That sets the ceiling of the range.

### D. Adult transient-error estimates (cognitive tests, one week): corroboration only
- Schmidt, Le & Ilies (2003), *Psychological Methods*, 8, 206–224. Read through Huysamen (2006), *SA Journal of Industrial
  Psychology*, 32(4), 41–47, p.45: "the proportion of transient error variance in both the Wonderlic and Rosenberg's
  Self-Esteem Scale was found to be 0,05 with percentages of overestimation of 6,76". So CES = .05/.0676 = .74 and
  CE = .79, which gives **f = .063**. The 90% CI excluded zero for the Wonderlic (Huysamen p.45). Read level: a secondary
  source quoting the primary.
- Reeve, Heggestad & George (2005), *International Journal of Selection and Assessment*, 13(4), 316–320: 123 adults,
  one-week interval, eight speeded cognitive scales, "estimates of transient error ranged from a low of .01 to a high of
  .18, with an average value of .09" (the abstract only; the full text was not reached). Because these are shares of
  observed variance, f is somewhat higher. Speeded tests carry more state variance than power tests, so this is the high
  edge.

Searched and not reached: Hintze, Christ & Keller (2002, *School Psychology Review* 31, 514–528) and Christ,
Johnson-Gros & Hintze (2005, *Psychology in the Schools* 42, 615–622), CBM maths G-studies with no open full text. The
Star Math and KeyMath-3 manuals (no open tables. The KeyMath-3 figures available secondhand, test-retest total .97
against alternate-form .95–.97, cannot separate occasion from item specificity). Dirk & Schmiedek (2016, *J. Educ.
Psychol.* 108, 722–739), on children's day-to-day working-memory variability (the pedocs.de PDF reset the connection on
every try; it concerns working memory, not maths, in any case).

## 3. Value and range

| source | grades | interval | f |
|---|---|---|---|
| Al-araida & Alshraifin 2022, p × t × j × o | 5 | 2 weeks | .075 |
| Anderson et al. 2013, item level, 15 forms | 6–8 | 1 week | median .059 (pooled .064) |
| Anderson et al. 2013, total score | 6 / 7 / 8 | 1 week | .082 / .000 / .078 |
| MAP Growth 2024–25 (upper bound) | 3 / 4 / 5 / 6 | 3–4 months | ≤ .068 / .062 / .047 / .057 |
| Wonderlic (Schmidt et al. 2003) | adults | ~1 week | .063 |
| Reeve et al. 2005, speeded | adults | 1 week | ~.09 of observed (high edge) |

**f ≈ .06, range .03–.08.** The lower edge comes from the zero and near-zero form-level estimates in TR 1312 and from
MAP grade 5 (.047). The upper edge comes from the two-week grade-5 G-study (.075) and the TR 1312 total scores (.08),
and it agrees with the MAP ceiling.

**OCC_SD ≈ 0.32 on the simulator's logit scale (= 0.25 σ_P with σ_P = 1.28), range 0.22–0.37** (f .03–.08). This agrees
with the pre-stated screen value of 0.3. By caveat 2 of §1, the score-scale check may call for a value in the upper half
of the range.

## 4. Grade (PLAYBOOK §4.4)

Clause: *size*. The occasion share of systematic variance in grades 3–6 maths over a short interval is about .06 (.03–.08).

- **CI0 / interval:** none of the child sources prints an interval on σ²(po) or on f. printed-interval criterion is
  not met for the size. (The adult Wonderlic CI excludes zero, but it is adult and secondhand.)
- **N:** each child estimate is a single study. Al-araida is n = 243 in one country; TR 1312 is one district, and its
  form-level components are often estimated at zero.
- **AGE:** TR 1312 is grades 6–8, only partly inside 3–6. Schmidt and Reeve are adult.
- **ID:** MAP identifies only a bound, because growth is confounded with occasion. Al-araida's tasks are judged
  constructed responses, not items.
- What is secure: four independent lines (a grade-5 G-study, a grade 6–8 G-study, the target-population MAP bound, and the
  adult transient-error literature) agree that f is small, positive and no larger than about .08. The direction, and the
  order of magnitude with its ceiling, are secure. The point value is not.

**Grade: soft** (codes N, AGE, plus no printed interval for the size). On §4.4's mapping that makes it a fit band, never
an acceptance test. Counterfactual: a grader who weights the missing interval as CI0 would grade it hazy, which makes it
report-only. Either way, the value 0.32 is not pinned beyond its range. One grader, blind to model outputs. §4.4 needs a
second blind grade before the grade is in force. What would upgrade it: a grades 3–5 maths p × i × o G-study, or
same-day versus one-week parallel-forms correlations, with intervals (for example the Hintze/Christ CBM-maths G-studies'
p × o components).
