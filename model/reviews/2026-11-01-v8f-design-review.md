# v8f design review (independent; design only, nothing implemented or run)

**Reviewed:** `reviews/2026-11-01-v8f-design-note.md`; PREREGISTRATION from "v8e6: withdrawn" to the end,
including the two corrections committed after the note (r(SC, pre) → .27–.44 from v8f; ability control
withdrawn, the uncontrolled ach → value .09–.14 is design-matched and stands); `reviews/2026-11-01-v8e6-review.md`;
PROCESS §4, §5, §10 (incl. "Corrections prompted by a candidate do not serve that candidate"); K39 §4 and its table;
K40 in full; K25 §1.2; world.py `weekly_beliefs`, `sc_residual`, `attribute`, `value_update` / `v8e2_value_update`,
`v8e_c`, `effort` / `v8e2_motive` / `v8e2_floor_tau`, `value_units`, `quit_chance`, the optional/skip logits and the
V8E2_* / V8E4_AV / VALUE_UNITS / V8E5 constants; patterns.py `v8e_stats`, `v8e2_stats`, `v8e6_stats`, the wave capture
in `main()`; STATUS.md (C3 carried list); `out/v8e5-RESULT.md` (spent seeds 23–27, null values only).

**Ran:** a pure-Python toy of value's equations only (reviewer's working copy, not committed; no world.py or patterns.py
run, no output for any seed ≥ 32 read or written). Synthetic self-concept with V8E2's update (RHO_SELF .1, S .57,
σ 2, residual AR e^(−1/36) per week, β(0) an independent draw as at build); the own term is √.8·standing + weekly white
noise, which gives latent r(β, observed pre) .44 and β's one-year stability .58; no comparison terms, no attribution
hits, no consumer feedback. 72 weekly updates (36 a school year, none over the summer), waves at updates 0/17/34/51/68
(days 0–340), N 3,000, 2–3 seeds. "ach → value" is the uncontrolled standardised coefficient of a reliability-.91
reading of standing on value_end given value_y2. **Calibration of the toy:** at v8e5's constants it gives stability
.384 (model .410), EY1 .31 (.39), ach → value .126 (.126); at v8e6's point stability .527 (.539), ach → value .188
(.155–.157), FD estimator 1.28 (v8e6 review toy 1.31). So it reads EY1 ≈ .08 low and ach → value up to ≈ .03 high at
strong coupling; directions and orderings are what it is used for.

## Verdict: REDESIGN (architecture endorsed; equations and test plan replaced as below)

Trait + state is the right reading of K39/K40 at ages 8–10. The equations as drafted do not implement it:
- the state is driven by persistent inputs, which is v8e6's B1 again (F1);
- the "trait" is a moving average of a self-concept that has no trait, and it carries achievement, which puts EY1 in
  structural tension with the standing ach → value row (F2);
- no candidate test can be counted fairly (F3).

A concrete form (Path 1 below) reaches every calibration row at interior constants in the toy without touching
self-concept or any target. The next step is a revised note and a t = 0 stub, not new literature.

| Toy, means over seeds | stab .43–.80 | EY1 .59–.85 | VS6 RI-fit .17–.76 | VS8 .12–.56 | ach → value .09–.14 | r(v, pre) |
|---|---|---|---|---|---|---|
| Null v8e5 (w_B .40) | .384 | .309 | .629 | .045 | .126 | .147 |
| As written, φ_S .955, h .3–.7, w_T .6–.95, c_S .3–.7 | .67–.88 | .39–.82 | **.82–.94** | **.01–.05** | .09–.18 | .19–.38 |
| As written, φ_S fitted down to .80–.90, EY1 ≥ .59 | .49–.69 | .59–.85 | .64–.85 | .02–.08 | **.16–.21** | .26–.37 |
| Path 1, φ_S .90, h .5, w_T .8, c_S .42 | .559 | .696 | .488 | .220 | .130 | .241 |
| Path 1, φ_S .80, h .6, w_T .8, c_S .42 | .638 | .730 | .549 | .222 | .106 | .242 |
| Path 1, φ_S .955 (held), h .4–.6, c_S .42 | .52–.67 | .66–.81 | .63–.82 | .00–.10 | .10–.14 | .24 |

## Findings

**F1 (BLOCKING): the state S integrates persistent inputs, so it is not an AR(1) state.**
- The note feeds S's innovations with c_S z(β − β̄) + c_P z(P − P̄_class):
  - β − β̄ inherits the self-concept residual's AR (.973 a week) and β's own .1 relaxation;
  - P − P̄_class is v8_u (AR .975) plus slow within-class tsup.
- This is the double smoothing the v8e6 review found, moved from value into S.
- Two statements in the note are then false:
  - "VS6 by construction an RI + AR process". As written at φ_S .955, the RI + AR(1) fit gives VS6 **.82–.94** (above
    .76 everywhere). It finds no random intercept (RI share 0), and VS8 reads .01–.05.
  - "one-year stability ≈ h·stab(T) + (1 − h)·φ_S^36". This predicts ≈ .42–.72 for h .3–.7, while the toy gives
    .67–.88.
- The variance share is also wrong. The stationary variance of an AR(.955) driven by an AR(.973) input is
  (1 + φψ)/(1 − φψ) ≈ 27 times its white-input value, so h is not var(T)'s share unless rescaled.
- **Change:**
  - Make S an AR(1) with white innovations only: S ← φ_S S + √(1 − φ_S²) η (own stream).
  - Within-person co-movement enters at the same week, not through S:
    value = SIG0 · [√h·ẑ(T) + c_S·ẑ(β_sv − β̄ fit) + c_P·ẑ(P − P̄_class) + √(1 − h − c_S² − c_P²)·ẑ(S)].
    Here ẑ is the weekly cohort z, so each share is exact by construction. "β_sv − β̄ fit" is the residual of β_sv on
    β̄ (F2).
  - Register the bound h + c_S² + c_P² ≤ 1 in the ranges. The note's h ≤ .9 with c_P ≤ .6 is infeasible in this form.
- With persistent co-movers, VS6 is a property of the sum, not φ_S^17. At c_S .42 the φ_S that gives VS6 ≈ .46–.49 is
  ≈ .90 (toy), not .955. So φ_S is **fitted** to VS6 (F3), with range .70–.98.
- `checks.py` lemmas:
  - S's lag-k autocorrelation is φ_S^k on a synthetic run;
  - each component's weekly variance is its weight².

**F2 (BLOCKING): β̄ is not a trait, and as specified it carries achievement. That puts EY1 in tension with the standing
ach → value row.**
- (a) **V8E2's self-concept has no trait.**
  - Its residual (g, b, u) is AR at τ = 36 weeks, with no fixed part, and its standing term is weekly accuracy.
  - An EMA of β at half-life 54 has a one-year autocorrelation of .91–.94 against β's own .58. That stability is made
    by the averaging window, not sourced: a half-life chosen by judgement sets it.
  - r(β, β̄) is only .65–.76, and it falls over the run.
- (b) **Initialisation.** Initialised at β(0), an independent build draw unrelated to standing or residual, β̄ keeps
  weight .63 on that draw at week 36 and .40 at week 72.
- (c) **Achievement.**
  - β carries standing, so both T and the c_S term carry achievement.
  - As written, ach → value is .16–.21 at every point that meets both EY1 and a reachable VS6 (φ_S .80–.90), and
    r(v, pre) is .26–.37 (toy). At φ_S .955 some EY1 points read .11–.14, but their VS6 is .82 or more.
  - The row .09–.14 is now confirmed design-matched and standing. No correction can or should move it.
- (d) **The sources say the coupling is mostly not achievement.** (derived, illustrative) Take latent r(SC, value) .74
  (K39 EY1), r(SC, ach) ≈ .45 and r(value, ach) ≈ .26 (Garon-Carrier Grade 4 .22 disattenuated, K25 1.2).
  - The partial r(SC, value | ach) ≈ .72.
  - Full mediation through SC would predict r(value, ach) = .74 × .45 = .33 > .26.
- **Change (Path 1, no self-concept change):**
  - Define the self-concept's non-achievement part β_sv = β − β_ach, where β_ach is a draw-free shadow of β's update
    with only its accuracy terms: own, and the far/near comparisons, with the same `ok` mask and relaxation.
  - β_sv then carries σ·sc_resid and the attribution hits (AB_BETA). Keeping the hits preserves mindset's route to value
    (F7, AT4).
  - β̄ = EMA of β_sv at the held half-life H (F5), initialised at **S·σ·sc_resid(0)**, β_sv's stationary expectation.
    sc_resid is drawn stationary at build. Never initialise at β(0).
  - Toy (EMA of the residual) with φ_S .80–.90: stability .56–.64, EY1 .70–.73, VS6 .49–.55, VS8 .22, ach → value
    .11–.13, r(v, pre) .24, EY3 .73–.74. All interior.
  - Lemmas:
    - with σ = 0 and no attribution hits, β_sv decays as (1 − RHO_SELF)^t (β(0) − β_ach(0));
    - an AB_BETA hit moves β̄.
- **Path 2** gives self-concept a trait (K14 RE4) and would be the cleaner reading of Paschke's random intercepts. In
  the toy (fixed share q .5 of the residual) the rows are reachable, but β's stability moves .58 → .81. That changes
  the self-concept rows (r(SC, pre), RE, DC, BF, P2-SC). It is its own registered change after v8f, not part of it.

**F3 (BLOCKING): no candidate is a fair counted test. Register t = 0.**
- **VS6 with φ_S held at .955.**
  - .46^(1/17) is VS6's own median, so this is calibration (K40's table: "calibration if [the rate] is fitted to it").
  - The null passes it: the v8e5 RI-fit is .58–.63 (v8e6 review; toy .63). PROCESS §5.1 fails.
  - With persistent co-movers the outcome is decided by the held c_S: .63–.82 at c_S .42 (checklist 9).
- **VS8.**
  - Under a stationary RI + AR(1) at weekly spacing, VS8 = RI·(1 − VS6), with
    RI = (stab − VS6^(36/17)) / (1 − VS6^(36/17)). That is implied by two calibration rows.
  - Toy check of the identity against the fitted value: .223 vs .220, .249 vs .244, .083 vs .087.
  - The null fails VS8 (.045), but that says only that the null has no intercept. VS8 tests misspecification against
    RI + AR(1), not the mechanism.
  - With φ_S held instead of fitted, VS8 is VS6 restated (toy .00–.10 at φ_S .955), so the outcome is again decided by
    the held constants.
- **VS13.**
  - The model has three annual points, and the first (day 0) is the build draw: β(0) is independent of standing and
    non-stationary. A three-wave RI-CLPM with cross-lags is not identified without constraints.
  - The sign depends on the form. In the innovation form value integrates β's past deviations, so it is positive by
    construction. In the contemporaneous form a crude within-person estimate is +.05 to −.04 (toy). Report-only.
- **EY3** counts at most once with EY1 (K39). **VS10** is VS9's statistic.
- **Change:**
  - Label the stub "calibration and no-harm only (t = 0)", as for v8e5.
  - Commit it alone before any exploration, with recorded predictions:
    - VS8 from the identity at the calibrated point;
    - VS13 sign;
    - EY3 (.65–.94);
    - r(v̂, pre) observed (K25 reference .14–.32);
    - the fitted RI share against K40 VS11's ≈ .33;
    - VS12.

**F4 (MAJOR): T's relaxation is double smoothing for β̄, and it is what C2 needs for the class part.**
- C2 regresses the class-mean value change over year 1 on P_week1, given the day-0 class mean. If T starts at a
  class-informed target, C2 ≈ 0.
- **Change:**
  - T = w_T ẑ(β̄) + w_C C_t + √(1 − w_T² − w_C²) e.
  - C_0 = 0 and C_t ← C_t + k_C (ẑ(P̄_class) − C_t), with k_C at the same held persistence as H (F5).
  - No relaxation of the β̄ term.
  - w_C is fitted to C2.
  - Bound w_T² + w_C² ≤ 1, so w_T ≤ .92 at w_C .4. The note's 0–.95 is infeasible at its own w_C top.

**F5 (MAJOR): source the slow persistence; fix the units.**
- "Half-life 1.5 years (judgement, in f)" has three problems:
  - a held constant is not "in f";
  - the model's school year is 36 updates with none over the summer, while the sources' year includes summer;
  - the note's "its own half-life ≈ ρ_T" mixes a rate and a half-life.
- **Source:** value's slow part decays ≈ .55 a year (K40 4.1, Arens lag profile, derived, one sample), and Paschke's
  one-year within-person carry-over is .59 (Grade 3 → 4). Per update that is .55^(1/36) to .59^(1/36): **H ≈ 42–47
  updates**.
- **Change:**
  - Hold H = 42, and run report-only arms at H 30 and 78. Toy (β-EMA form): 42 → 54 moves stability, EY1 and VS6 by
    ≤ .02 and VS8 by ≤ .04.
  - Pre-state that the verdict must be the same in the held and sensitivity arms.
  - Disclose that the EMA's own annual autocorrelation (≈ .9) is not .55. The source sizes value's slow part, which in
    Path 1 is β̄'s drift plus the co-movers, so H is weakly identified and shown to be immaterial.

**F6 (MAJOR): c_S has no value, and EY1 does not identify w_T and c_S jointly.**
- "c_S: VS13 sign" sets only a sign.
- **Change:** hold c_S so that the model's within-person occasion r(β, value) equals EY4's median .55 (Paschke .33–.77,
  K39 EY4). Compute it at waves 85–340, centred on each learner's four-wave mean. EY4 becomes calibration.
  - Toy: c_S .30 → .43, .45 → .59, so ≈ .42 → .55 (interpolated).
  - w_T is then fitted to EY1 alone.

**F7 (MAJOR): design match.**
- (a) **Summer.** No weekly update runs over the summer. Paschke's 4-month intervals and every annual lag span summers,
  and VS6's 170 → 255 wave pair crosses SUMMER_AT. Before calibration, either add a summer step for S at SUMMER_AT
  (S ← φ_S^12 S + √(1 − φ_S^24) η, own stream: 84 days ≈ 12 weeks) or register the mismatch.
- (b) Fit VS6 on waves 85–340 only. Wave 0 is the build draw.
- (c) Draw S(0) ~ N(0, 1) and e on named own streams, e.g. seed + 7800 and 7801. Avoid 7711, 7720, 7760, 7761 and
  7790–7792.
- (d) SD(value) becomes SIG0 by construction: drop it as a row.
- (e) VS6's band rule: the v8e6 review said rule (a), since Paschke gives SEs; K40 used (b). Fix the rule and the
  calibration selection rule (closest to .46 among admissible points) in the stub, before exploration.
- (f) The verdict covers the stack V8E2 + V8E4 + VALUE_UNITS + V8E5 + V8F against the base (V8E2 = 0), with the v8e5
  null as the attribution arm. AT4 and NW-h harms are inherited from the value series (v8e5 result).

**F8 (MAJOR): consumers and carried patterns (Q5).** The weekly state (1 − h − c_S² − c_P² ≈ .13–.33 of value's variance)
now reaches effort, test effort, choice, quitting and gaming.
- **a_V (V8E4_AV).**
  - Make it a fitted constant with a registered range (v8e6 review A5).
  - r(effort, pre) is at its .35 edge (.346).
  - Path 1 raises r(v, pre) from ≈ .15 to ≈ .24 (toy), which raises r(effort, pre) and pushes a_V down. As written
    (.26–.37) this is worse.
  - List r(effort, pre) as an edge row.
- **AT4** (AT4_r [sealed], lower edge [sealed]). The route is mindset → ability attributions → AB_BETA → β → value → effort →
  post. Path 1 keeps it only through β_sv's attribution hits; reading sc_resid alone would cut it.
- **NW-h.** Its ablations implicate coupling and attribution: the same route. It is an ordering pattern, so it is harmed
  only by count.
- **G3** (carried 4/5; G3_value −.341 at its −.35 edge).
  - The state's 36-update carry-over (.19 at φ_S .955, ≈ .02 at .90) dilutes r(year-2 gaming, end value) toward the
    −.12 edge.
  - Edge harm is judged toward −.35, but the count can fall (v8e5 −.20).
  - List both edges with the base SD.
- **C4** (C4S_bottom .382, upper .41). The guess floor reads τ, with value inside. Weekly state adds low-value guesses in
  the bottom third. Watch it.
- **EE1** is insensitive per STATUS. **P1** is weak (share .992, gain .046). Report both.
- From the C3 re-baseline, register base means and SDs for AT4_r, G3_value, C4S_bottom and r(effort, pre), and state
  the count rule's false-alarm rate at n = 5 for NW-h (3/5 in base).

**F9 (MAJOR): PROCESS §10.**
- (a) The note's locked-row text is superseded.
  - ach → value: uncontrolled .09–.14, design-matched, with no "unless sourced first".
  - r(SC, pre): .27–.44 from v8f.
  - Path 1 leaves self-concept untouched, so r(SC, pre) stays at its base V8E2 value (v8e5 .425). That is inside both
    the old and the new band, so v8f's adoptability does not depend on the correction. Record that counterfactual.
- (b) The r(SC, pre) conversion records no symmetric scrutiny, which the rule's (i) requires. Re-examine its family on
  the same latent-versus-observed terms:
  - r(effort, pre) (.25–.35, edge);
  - P2-SC and the RE rows;
  - r(v̂, pre) as reported.
  Do this before v8f's stub, blind to any V8F value.
- (c) This review's toy computed calibration rows (ach → value, EY1, stability) for candidate forms, and it motivated
  β_sv. Calibration rows may inform design; disclose it in the registration. No counted statistic exists (F3).
- (d) Lock now: no correction to VS6's band, EY1 or stability prompted by V8F's exploration may serve v8f.
- (e) The stability band .43–.80 (prompted by v8e6) correctly applies from v8f.

**F10 (MINOR): Q1, pieces the note does not carry.**
- Within-person dynamics have two time scales: 4-month .46, but 1-year .22–.59, where .46³ = .10 (K40 implication 3).
  In Path 1 the slow part comes from β̄'s drift and the persistent co-movers. Report the 36-update within carry-over
  against .22–.59.
- The age trend (carry-over .3–.4 → .6–.7 from Grade 2 to Grade 4): report VS6 per interval; a constant φ_S is
  acceptable.
- S is the RI-CLPM's within part at a scale of months, not the lesson state. VS1–VS5's near-zero weekly carry-over does
  not bear on φ_S. Say so.
- e is independent of π. K38 PI1 gives r(π, interest) .26–.50 and v8e5 found r(π, volume) .89. Report r(π, v); no
  change.

## Answers to the six questions

1. Trait + state matches K40 (RI-CLPM best by BIC, random intercepts .70–.89, within-person carry-over .46, Arens' stable
   third). The missing pieces are a self-concept trait (Path 2, later), the two-time-scale within part (F10), summer
   (F7a) and a non-achievement coupling (F2d).
2. As written, no: VS6 is .82–.94 at the held φ_S. Tensions:
   - EY1 against ach → value, through β's standing (F2c);
   - EY1 against VS6 and VS8, through persistent co-movers (F1).
   Under Path 1 every row is interior; F3 explains why that does not make anything a test.
3. None is counted. VS6 is calibration of φ_S (an RI + AR(1) fit to waves 85–340; band .17–.76, point .46). EY4 is
   calibration of c_S (.55; .28–.82). VS8 (by the identity), VS13 and EY3 are report-only with recorded predictions.
4. β̄ = EMA (H = 42, held from Arens .55/yr and Paschke .59) of β_sv = β − β_ach, initialised at S·σ·sc_resid(0). The
   only true trait is Path 2.
5. a_V refit; AT4 and NW-h keep the attribution route only through β_sv; G3 dilutes toward −.12; watch C4 and
   r(effort, pre) (F8).
6. See F9: superseded text, missing symmetric scrutiny for the r(SC, pre) correction, disclosure of this toy, and the
   pre-exploration locks.

**Calculations:** `toy.py` and `run1–7.py` in the reviewer's working copy (not committed).
