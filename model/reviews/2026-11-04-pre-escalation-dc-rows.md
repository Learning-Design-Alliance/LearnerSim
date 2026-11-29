# Pre-escalation review: the dimensional-comparison rows blocking v8f r5 (PROCESS §13 rule 9)

Reviewer: independent agent (no part in v8f, the DC traces or K14/K52). 4 Nov 2026. Read only:
[`PREREGISTRATION.md`](../PREREGISTRATION.md) from "v8f r5, step 1" to the end, plus the earlier DC3 history it points back to (v7w, v7w3, v8e2, v8e4
calibrations); `out/DC3-NEAR-TRACE.txt`, `out/DC-A-SWEEP.txt`, `out/GENERAL-FACTOR-TRACE.txt`, `out/TEACHER-GRADE-CHECK.txt`;
K14 §1.1–1.6, §5 and the pattern table; K52 §1; `world.py` `weekly_beliefs` (~1870–1915), `sc_residual`; `explore_selfconcept.py`;
`targets.V8F_SC_ROWS`; PROCESS §10 and §13. No runs. Nothing under any of the programme's private research folders was opened.

**The failure.** DC3 near (the near/matching ratio from regressing each domain's self-concept on all four domains'
achievement) pools at .154–.159 on the r5 stack against an upper limit of .15. Reading achievement differently moves the
failure to other rows: on grade-like practice accuracy the far rows fail at every contrast weight A, and on the K52 teacher
grade every cross row fails.

## 1. Harness against source

| | Harness (`explore_selfconcept.stats`) | Marsh et al. 2015 (the band's source) | Möller et al. 2020 | Jansen et al. 2015 |
|---|---|---|---|---|
| Self-concept | beta + noise at reliability .85, standardised (DV noise leaves ratios unchanged) | latent, multi-item (α .79–.85) | pooled correlations; whether corrected for unreliability was not read | not read |
| Achievement | end-of-year **test**, z over cohort, observed and uncorrected | midterm **grades**, single indicators (presumably error-free) | grades k = 72, tests k = 67 | grades **and** tests |
| Model | single-level OLS, 4 domains | **latent multilevel SEM**, 51 classes, 5–6 subjects | meta-analytic path model | SEM, 5 subjects |
| Age | 9–10 | 12–18 | mixed | Grade 9 |

- **No source matches the harness in full.** The nearest is Marsh 2015 with one instrument swapped: its measurement layout
  is the same as the harness's (latent or noisy SC, uncorrected achievement), but it used grades and it was multilevel.
- **The mismatch is K14's own, and it predates v8f.** K14's conventions specify "the end-of-year domain test score", while
  the DC3 band's numbers (S1 −.02, S2 +.08) come only from grade studies. The 3 Nov diagnosis was right that the harness
  reads a different instrument from the source. But the row was built that way when it was registered; the harness did not
  drift.
- **There is no test-based near ratio of ≈ .15 in anything read.**
  - Jansen 2015 is the one test-based source with near pairs (small assimilation within maths/physics/chemistry "for both
    grades and test scores"), but its path values were never read (K14 Unverified).
  - Marsh 2014: both own and cross paths are smaller for tests than for marks, which leaves the direction of the ratio open.
  - Möller (2024) reports no grades-versus-tests difference in dimensional effects. Its 2020 abstract says the opposite.
- **So no test-based band can be had today.** Reading Jansen 2015 in full (path values by instrument) is the one cheap step
  that could supply one.
- **Second mismatch, not raised by the author: levels.** The source is multilevel, and the harness is single-level and
  cohort-standardised, while self-concept reads a 50/50 mix of class-z and cohort-z (`V8E2_LAM` .5). The omitted
  class-mean term is correlated with every domain's achievement through class composition, so it leaks into the cross
  coefficients as a negative offset (a BFLPE leak).
  - That fits a puzzle in `DC-A-SWEEP`. Regressed on the update's own input, the far/matching ratio should be
    −A/(2(1+A)): −.065 at A .15 and −.143 at A .40, a twofold change. The grade readout gives −.253 to −.271, almost flat
    in A. Something other than A supplies about −.12 to −.19.
  - Whether Marsh 2015's reported paths are within-class is **not verified**. K14 says only "latent multilevel SEM".

## 2. Measurement

- **The ratio does not depend on noise in self-concept.** Noise in the achievement predictors is what inflates the near
  path. With near-pair test r ≈ .825 and reliability .85, the true-score r is ≈ .97. Two-predictor illustration, with
  self-concept depending on own achievement only:
  - near/own ratio = ρ_T(1−ρ)/(1−ρρ_T²) ≈ .73.
  - The four-domain regression with the far contrast dilutes this to the observed .15–.19, but the sign and source are the
    same: the near test acts as a second indicator of own achievement.
- **An errors-in-variables correction would remove that inflation by construction, but it is not the source-matched
  statistic.**
  - Marsh 2015 did not correct its grade indicators.
  - With a true near-pair r of ≈ .97, the corrected 4×4 matrix is nearly singular, so the corrected cross paths would carry
    very large sampling variance.
- **Estimate from the traces.** Corrected rows should sit near the error-free readouts: practice accuracy gives DC3 near
  −.003 / .029 and the latent level −.03 / −.10. The latent column is contaminated by untaught components, so it can only
  bracket the answer.
  - DC3 near would come into band (≈ 0).
  - DC3 far (≈ −.26 to −.33) and DC2 far (≈ −.24 to −.37) would go out, which is what the grade readout already showed.
  - **The correction moves the failure; it does not remove it.**
- **The traces contradict the shared-collinearity explanation.**
  - In `GENERAL-FACTOR-TRACE`, SP_FAIL = 1 lowers near-pair test r from .82 to .70–.71, yet DC3 near on tests *rises*
    (.175 / .198; .162 / .341 with APT_S).
  - Meanwhile practice-accuracy r stays at .86–.88 under every arm.
  - So the near inflation is not driven by test intercorrelation. It is driven by the gap between what self-concept reads
    (practice accuracy, near-pair r .88) and the test, while the near test still carries the shared accuracy signal.
- **The binding property is the cross-domain generality of practice accuracy, the self-concept input.**
  - Practice accuracy across near domains: .88, higher than the model's own tests (.82).
  - Real grades across subjects: .42–.57, and real grades are less general than real tests.
  - The model has this ordering inverted.
- **DC3 near on tests is also not stable enough to judge structure.** Across settings of the same form it has read .019
  (v8e2), .086 (v8e4 at φ .10), .131 (v8e4), .146 (v8f r4) and .154–.159 (r5), and it moves with b_V, which has nothing
  to do with dimensional comparison.

## 3. The options

- **(a) Tests, coin flip at .154.**
  - Not supported. Passing would be passing for the wrong reason (rule 2), on a statistic known to be a measurement
    artefact whose level shifts with unrelated constants.
  - It also contradicts the author's own prospective amendment ("r5 is not drafted on a known coin flip").
- **(b) Self-concept fed partly by grades.**
  - The best grounded in theory: the I/E model is a comparison of one's own marks (Marsh 1986; Möller & Marsh 2013;
    marks give stronger paths, Marsh 2014).
  - But it is a large design with unsized shares. It must keep BF and RE rows that come from test-based sources.
  - As long as practice accuracy correlates .88 across domains, its achievement share still carries the inverted generality.
  - Its feasibility is not computable from committed outputs. The teacher-grade check shows that the shrinkage arithmetic
    has to be done first.
- **(c) DC rows report-only for r5.**
  - The cheapest and honest if disclosed. The rows then become a known, documented miss.
  - It needs David, because it is prompted by this candidate.
- **(d) Options the author missed:**
  - **(d1) Trace the cross-domain generality of practice accuracy.** What makes a learner's weekly accuracy r .88 across
    near domains? Candidates: shared effort or engagement, general ability, item selection, response persistence. This is
    rule 1 (diagnose before search): about 6–10 runs on spent seeds. It is the input to (b) and to P2/M1, and it needs
    no decision.
  - **(d2) Literature: Jansen 2015 full text.** Test-based near and far paths in the same SEM, which would give K14 a
    test-instrument DC band. Verify at the same time whether Marsh 2015's paths are within-class.
  - **(d3) Harness audit of levels.** Recompute the DC rows with class means as predictors (a within-class decomposition,
    as a multilevel SEM would). This tests whether the A-insensitive −.2 offset in the far rows is the BFLPE leak.
- (d2) and (d3) are corrections to K14's harness or bands. **Under §10 they cannot serve v8f.** They take effect from the
  next registration, with symmetric scrutiny of every DC, BF and RE row. They are still the right first move, because they
  say whether (b) is needed at all.

## 4. Does this need David now?

- **Not yet.**
  - The question as posed ((a) / (b) / (c)) is premature: (d1)–(d3) are cheap, reversible and ordinary (exploration,
    literature, a harness correction recorded under §10), and they decide whether (b) is necessary and what it must
    produce.
  - Running them now is also rule 10's reversible work.
- **What will need him later.** Whatever lets v8f r5 itself proceed:
  - a v8f-prompted correction serving v8f;
  - waiving the coin-flip amendment;
  - DC rows as report-only.
  Only the project lead can decide any of those, and only after (d1)–(d3) report.
- **One thing to tell him now, as information rather than a question.** His 3 Nov decision ("DC rows read grades as the
  source did") cannot be carried out as intended. The model's self-concept does not read grades, and practice accuracy is
  not a grade. The decision stands, but it cannot be implemented without (b).

ESCALATE: no. Run (d1), (d2) and (d3) first. If v8f r5 is still blocked only by the DC rows after they report, put this to
David: "Given that the DC rows' failure comes from practice accuracy being too general across domains (an input property,
traced in d1), and not from the dimensional-comparison mechanism, may v8f r5 be registered with DC1–DC3 report-only
(disclosed, with the test, accuracy and teacher-grade readouts side by side), while the corrected DC harness or band from
(d2) and (d3), and any grade-feedback design, take effect from the next registration?"
