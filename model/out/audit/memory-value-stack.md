# Memory read: G2_partial, r(value, pre) and the value stack (2026-11-04)

Root: (WM). Nothing private opened.

## Next item already on record
(the earlier decision log (not in this repository); PREREGISTRATION "v8g c3: result", l.5111-5122): no further redraft; "a diagnosis of
what in V8E2/V8E4/VALUE_UNITS/V8E5 moves G2_partial and r(value, pre), on spent seeds", before any new candidate.
Queued around it (QUEUE l.105-112, l.22-25): David's harm-rule foundation question; age-as-input step 1 (age-indexed
bands, bookkeeping); constants re-derivation worklist; memory trio; coupling rivals. No diagnosis output exists yet.

## [sealed] G2 / G2_partial
- Statistic (patterns.py l.545-561, v5b_patterns): year-2 maths attempts; G2_share = share of attempts gaming; G2_heavy
  = share of learners gaming >[sealed] of attempts; G2_partial = corr(resid(gaming rate), resid(post)), residualised on pre only.
  Pass: all three in band (l.2299). Bands patterns.py l.44; G2_partial corrected to ([sealed], [sealed]) (targets.py CORRECTED,
  l.31-32; prompted by triage, effective next registration).
- Source: Baker, Corbett, Koedinger & Wagner 2004, N 70 middle-school, one Cognitive Tutor lesson, time-sampled (8.0
  obs/student), partial .34 (unsigned) controlling pre AND general achievement, F(1,59); band = its Fisher 95% CI. Pardos
  2014 raw r -.30 to -.43 (end-of-year test). Harness differs: prior-only control, end-of-year outcome
  (reviews/2026-11-04-target-review-P7-RG1-G2-AT2.md l.127-178).
- G2_heavy in doubt, report-only (targets.py STAT_IN_DOUBT). G2_share time-weighting recorded "with the next
  harness flag": not implemented (no key in patterns.py).
- Age: OFF (target-ages.json G2_partial; out/audit/target-ages.md l.39). Model is ages [sealed]-[sealed] (target-ages.md l.3).
- Earlier moves: v8e harmed G2 (PREREG l.2562); v8e2 G2 2/5, G2_partial edge-sitting [sealed] SD (l.2787, 2803); v8e4
  "harms AT4, G2, N2" (QUEUE l.696); VALUE_UNITS diagnosed v8e4's G2/G3 move (raw-value consumers: GAME_VALUE, world.py
  l.522, 1572) and partly restored G2_share [sealed] -> [sealed] (PREREG l.3106-3115); W1b GUESS_NO_RETRIEVAL moved G2_partial
  -.163 -> -.122 (+2.0 SD; "rested partly on the defect", l.3157; STATUS l.44); r6 h30 harmed G2 (QUEUE l.131); GOAL_SCALE
  .15/.50 harm G2 (PREREG GOAL_SCALE re-fit); c3: base -.144, v8e5 config without V8F -.115, candidate -.098, psi .30 -.086.
  Base under the old band (-.50 to -.15) would itself fail. STATUS l.91: G2 fragile, base 2/5.

## 2. r(value, pre) (V8E_r_value_pre)
- Band .06-.32 (targets.py V8F_CALIB l.126), added in v8f Amendment 1 as a constraint row (not fitted): rule b over
  Garon-Carrier Grades 1/2/4 (.13, .11, .22) and Lepper 2005 grades 3-8 (.27); K25 1.2, 1.3; readout alpha .80
  (reviews/2026-11-01-v8f-r2-design-and-stub.md l.52-56). Age PART (ages 6-14), instrument T + SR.
- K25 by age (target-ages.md l.142): intrinsic value .10-.25 at 7-11, .20-.32 at 11-14. The .32 ceiling is the 11-14 top.
- Set mainly by V8F's c_A (achievement share in value), fitted to ach->value .09-.14: c_A .30 gives .306, .35 gives .337,
  .25 fails ach->value .088 (ledger c_A re-fit). History: base .724 -> v8e .270, v8e2 .333 (PREREG l.2569, 2812);
  r4 probe: halving ZETA or b_V brought it in (QUEUE l.610-612); SP_FAIL 1 and the memory joint screen push it out.

## 3. Ledger and hill-climbing
discovery_ledger.py --summary: candidate-run 51 findings, gain 248, 1165 min, 514 runs, 0 hill switches, 12.8/h;
measurement-check 3 switches, 68.1/h; blind-target-review 1 switch, 1375/h; diagnostic-trace 3, 21.6/h; same-family-review
5, 162.9/h; david 2. Hill switches bearing here: coupling trace (value copies attainment) -> v8e series; "C4, LA, EE1
passed for the wrong reason"; "six out-of-reach stats were target/harness mismatches"; David's age-as-input. c3 entry
itself: reach cross-cutting, "stop redrafting, diagnose the value stack". v8f r5 -> v8g c3 is constant/rule tuning of one
stack (c_A, b_I, psi, H, harm rule): hill-climbing.

## 4. What not to repeat
-: no v8f redraft whose only change is a rule, target or harness.
- PROCESS s10 / v8e6 REJECT: a correction prompted by a candidate does not serve that candidate.
- G2_partial band already re-stated once; the review weighed both design differences and kept the source CI.
- Age-matching r(value, pre) to 8-10 would tighten its top (.25), not relax it.
- Parts are not independent: VALUE_UNITS acts only with V8E2 on; v8e5 attribution put AT4/NW-h harm on the v8e2-v8e4
  restructuring. Harm-rule null: 9/20 base-vs-base pairs "harm" under the count rule.
