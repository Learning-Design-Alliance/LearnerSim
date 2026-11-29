# Do higher attainers' wrong answers concentrate on one error type? (ds1190, constructed responses)

**Stub, committed 2 Nov 2026 before any answer was read by attainment.** Triage (whole-model PROCESS §13): C4's third
design needs the rate at which concentration on one misconception rises with attainment, sized from a source other
than Eedi (strand K43: GAP; c4m failed because its rule concentrated the top too slowly, top S .40 vs .45–.77). Eedi is
C4's own source, so it cannot size the mechanism and still test it. DataShop ds1190 (Patel, Liu & Koedinger 2016,
fraction addition and multiplication, constructed responses) lets errors be typed directly.

**Data.** ds1190 transaction export, All Data (env DS1190_TX; registry `datashop`). Research use, no redistribution;
only the aggregates below are committed.

**Attainment.** Per student, proportion correct on first attempts (num3 and den3 both given, value equal to the true
value) over Pretest items "T AS/AD/MS/MD". Thirds by that score (ties broken at random, fixed seed). Students need ≥ 6
scored pretest items.

**Errors read on other items:** Posttest and DPosttest "T AS/AD/MS/MD", first attempt at num3 and den3, all arms pooled.
Each wrong answer (integers, den > 0, value ≠ true) is typed by a catalogue fixed here (a/b op c/d, D any common
multiple of b and d):
- Addition: **add-across** n = a+c, m = b+d; **denominator-only** m = D (or b or d when b ≠ d), n = a+c (numerators not
  rescaled); **wrong operation** value = (a·c)/(b·d) (also unreduced n = a·c, m = b·d).
- Multiplication: **common-denominator** m = D, n = (a·D/b)·(c·D/d) or n = a·c with m = b (= d) on same-denominator items;
  **wrong operation** value = a/b + c/d; **cross** n = a·d, m = b·c; **add-denominators** n = a·c, m = b+d.
- Anything else: **untyped** (blanks are excluded from the error count and reported separately).

**Statistics, per third, per operation (addition, multiplication) and pooled:**
- *typed share*: typed errors / all errors;
- *dominant share* (the C4S analogue): errors of the operation's dominant type / all errors, the dominant type being the
  most common typed type in the whole sample for that operation;
- *effective number of types* among typed errors, 1 / Σ p².

**Verdict (pooled over operations, each operation's dominant type), fixed now.** CONCENTRATES if dominant share top −
bottom ≥ .10 and the 95% bootstrap interval over students excludes 0; DISPERSES if ≤ −.10 with the interval below 0;
otherwise FLAT. Reported beside it, as sizes for the C4 design and not as a test: the dominant share by third, and the
effective number of types by third. Positivity: < 40 errors in any third → UNANSWERABLE.

**Detection floor (run before the answers are read by third).** Synthetic errors with each student's real number of
posttest errors and real third: dominant-type probability p0 = .4 in the bottom third, rising by δ ∈ {0, .10, .20} to the
top; power of the verdict rule and its false-positive rate at δ = 0.

**What it settles.** A sized gradient (or its absence) in a non-Eedi sample, for the C4 error-generation stub. It is
calibration evidence for that stub, never a counted test of it.

## Result (2 Nov 2026; `out/error-concentration.json`; floor `out/detection-floor.json`)

260 students scored (pretest means by third .32 / .56 / .88); 894 post-test errors (359 / 362 / 173), no blanks.

| Third | errors | typed share | dominant share (of all errors) | effective number of types |
|---|---|---|---|---|
| bottom | 359 | .66 | .44 | 3.3 |
| middle | 362 | .61 | .41 | 3.3 |
| top | 173 | .35 | .21 | 4.4 |

Dominant types: add-across for addition (237 of 367 typed), common-denominator for multiplication (107 of 154).
Addition alone: dominant share .49 / .41 / .17; multiplication .35 / .42 / .29. Gap top − bottom −.23, 95% interval
[−.35, −.12]. **Pre-registered verdict: DISPERSES.** Among typed errors only, the dominant type is .66 of the bottom's
and .59 of the top's, so the top's errors are mostly untyped (slips and one-off answers), not a different misconception.

**Reading.** In constructed fraction arithmetic the lowest attainers concentrate on the misconception that extends
whole-number arithmetic (add across), and the top's few errors scatter. That is the opposite direction from Eedi's
diagnostic multiple-choice items, where the top concentrates (C4). It matches strand K43's caution (MV5: the least
advanced concentrate on the misconception that extends prior knowledge) and K41's slips-at-the-top finding. So C4's
gradient is not a property of errors in general: it depends on which misconception an item encodes. A C4 mechanism
must produce concentration at the bottom on whole-number-extension errors and at the top on Eedi's persistent
misconceptions. Limits: one task (fraction arithmetic, ages ≈ 10–12), errors after a practice session, arms pooled.
This sizes and constrains the C4 design; it is not a counted test of it (read before that design exists).
