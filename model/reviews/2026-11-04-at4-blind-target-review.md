# AT4 blind target review (2026-11-04)

Pattern: `AT4_r` = r(mindset, post_maths), band [sealed]–[sealed] (`patterns.py` l. 61), registered v6b
([PREREGISTRATION.md](../PREREGISTRATION.md) l. 218: "K4 A5 (Sisk et al. 2018: .10)"). Reviewer stayed blind: no `out/`, STATUS, traces or
model values in PREREGISTRATION/README were read. Read: K4 §4.1–4.5 and table A4/A5, A-learner §6, K18/K22 AT
tables, `patterns.py` (band, AT4 computation), `world.py` l. 942 (mindset draw), and the learning-wiki claim pages
quoting Sisk et al. 2018 (`growth-mindset-achievement-correlation-weak`, `developmental-stage-moderates-mindset-correlation`,
`achievement-measure-moderator-lab-exclusion`, `mindset-achievement-heterogeneity-high`). Sisk full text could not be
fetched (publisher 403, lab copy 404); Sisk is read at quote level (K4's FULL read of the results, the wiki's quotes),
Burnette 2013 and the 2023 meta-analyses at abstract level only.

## 1. What the sources report

- **Sisk et al. 2018, MA1** (k = 273, N = 365,915): r = .10 [.08, .13]; I² = 96%, 58% of effect sizes not
  different from 0. Corrected for an assumed mindset-scale reliability of .80: r = .12.
- **By age** (Q(2) = 72.8): **children r = .19 [.16, .23]**, adolescents .15 [.12, .18], adults .02 [−.005, .05].
- **By SES**: low .17, middle/high .12 (not significant).
- **By measure**: course exams r = .08 (.04 without researcher-designed exams); standardised tests "similar with or
  without lab measures" (value not in the quotes read). Mindset-measure moderator and the split concurrent vs
  prospective (or prior-controlled) were **not read**: not established.
- **Burnette et al. 2013** (abstract): mindset with self-regulation states (r .15–.24); no achievement r.
- Dweck & Yeager 2019: fixed mindset with 9th-grade GPA r = −.22 (national sample, concurrent, grades).

## 2. Harness against source design

- Mindset is a latent trait with no measurement error; the sources correlate a self-report scale.
- post_maths is one observed test (rel ≈ .85), comparable to the sources' achievement measures, so no correction on
  that side. It is a **level**, as in the (mostly concurrent) sources.
- Age 8–10 is the Sisk **children** stratum (.19), not the overall .10 the band was built on.
- **Main mismatch**: `w.mindset = rng.normal(size=n)` is drawn independent of prior attainment, so the harness r can
  only come from one simulated year of learning. A real cross-sectional r includes years of accumulation and the
  reverse path (achievement → beliefs). The harness level r is closer in meaning to a one-year residual (post given
  pre), which no source read reports.

## 3. Is .05–.20 supported?

Disattenuating by 1/√rel_mindset: rel .80 → ×1.118; rel .70 (plausible for children's short scales) → ×1.195.
- Overall: .10 → .112–.120 (CI lower .08 → .089–.096).
- Children: .19 → .212–.227 (CI .16–.23 → .179–.275).

So the age- and instrument-matched latent target for a **cross-sectional** level r is ≈ .18–.27, above the band's
.20 ceiling. The lower edge **.05 is a judgement**: it lies below the overall CI (.08) even before correction.
But because the harness trait cannot correlate with prior attainment, its level r should fall below that
cross-sectional figure by an amount no source sets.

## 4. Verdict: **REPORT-ONLY** (keep a sign check, r > 0)

The band is centred on the all-ages observed r (.10). Matched to this harness (children, latent trait), the source
gives ≈ .21 [.18, .26], so .20 is not a sourced ceiling and .05 is not a sourced floor. Re-stating to .18–.26 would
be wrong too: that is a cross-sectional estimand. It includes accumulated and reverse effects that a trait drawn
independent of prior attainment and run for one year cannot produce. The design-matched estimand (prior-controlled
or one-year) is not in the sources read. Keep only the sourced direction (positive, small) as a check, and report
the value. A banded test needs either (a) a source for mindset with later achievement controlling prior
achievement in children, or (b) a mindset seeded correlated with prior attainment at r ≈ .2 and compared with the
.18–.26 latent band. Also note a **name collision**: K18's AT4 is goal stability r(start, end) .45–.70, which K22
cites as "AT4"; this AT4 is K4 A5.
