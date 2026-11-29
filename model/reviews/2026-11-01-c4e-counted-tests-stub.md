# c4e (FRAG): counted-test stub (committed alone, before any code or exploration; PROCESS §10, design note §4)

c4e adds fragmentary attempts (switch `FRAG`, default 0; one constant `FRAG_H`) as designed in
`reviews/2026-11-01-c4-error-generation-design.md`. At this commit nothing of FRAG is implemented: no FRAG
statistic, no ES1 value at any H and no C4 value under FRAG exists. Spent seeds 0–4 are used for calibration only; the
test seeds are the next unspent block found by inventory (32–36 stay reserved for v8f). No output for a seed ≥ 32 has
been opened.

## Mechanism (as registered in the design note §3)

On an effortful attempt at a short trap item (`is_short & item_trap & support != ANSWER_AI & ~guess`) the attempt is
fragmentary with chance **h = FRAG_H · (1 − known(frac))**, frac = theta / limit of the item's component. A fragmentary
attempt does not read the fragment out (fired_eff = fires & ~frag), keeps the production chance p, and lands a wrong
multiple-choice answer on the misconception option with chance `RSP.lure_pick(0, options, keyed, lures)` (uniform among
the unkeyed options). Own stream `default_rng([seed, 4141])`; FRAG 0, and FRAG 1 at FRAG_H 0, reproduce the base
exactly (apart from FRAG's `frag` log column and the new ES1 keys).

## Calibration row (spent, not counted)

**ES1** (Siegler & Pyke 2013; K41): inconsistent near-identical pairs, low − high achievers. Point **.10**, band
**.019–.181** (rule a).

**Harness `es1_pairs(w, pre_maths)`** (patterns.py, reported in every run; computes no C4, EE, KP, TK, LA, P1, H1, SL1 or
RG statistic):
- One sitting on a branch at the end of year 2, after the last school day, beside `kp_end` and `ee_check`; answers from
  `W.answer_kind` (no learning or memory update between items), so both items of a pair come from one state.
- Items: for each maths misconception component (`comp(MATHS, q)`, q = 1, 3, 5), its school-framed trap items
  (`trap_items(b, k, 0)`, in item order), paired as disjoint consecutive pairs (1–2, 3–4, …); an odd item is dropped.
  The number of pairs is reported per seed.
- Instrument `RSP.CR` on both items. Kinds: 0 correct, 1 misconception (fired_eff), 2 other wrong. A pair is
  inconsistent when kind(item 1) ≠ kind(item 2); kind 2 is not split.
- Groups: bottom 35% vs top 65% of `pre_maths` (the maths test at the start of year 2); ties at the cut go to the bottom.
- Statistic: per learner, the share of their pairs that are inconsistent; **ES1_gap** = mean over bottom − mean over top.
  Reported with it: ES1_LA, ES1_HA, the gap by pre_maths thirds, the number of pairs, and ES3 (below).
- Disclosed mismatch: production is Bernoulli per attempt and a known-state slip lands in kind 2, so level
  inconsistency sits well above S&P's (11% HA); the gap is a difference, so a shared level offset cancels.

**Rule (fixed now).** FRAG_H ∈ [0, 1]. Grid {0, .05, .1, .15, .2, .3, .4, .5, .6, .8, 1} on spent seeds 0–4, full size,
current base (deciding harnesses on). **FRAG_H\* is the smallest H at which the 5-seed mean ES1_gap reaches .10**, by
linear interpolation between grid points; confirmed at H\*, with one secant refinement if it misses by > .02. ES1_gap
is expected to be hump-shaped in H; the rising-branch root is fixed in advance (least departure from the base; on the
falling branch the consistent low-attaining misconception holders of ES5 disappear). Edge rules: if ES1_gap(0) ≥ .10,
H\* = 0 and FRAG is not registered; if no grid H reaches .10, the calibration row fails at argmax, the result is
reported and nothing goes to test. The band edges are never targets. ES1 at H = 0 is computed and reported first.
**Forbidden during calibration:** the driver (`c4e_calib.py`) calls only `es1_pairs`; `v7d_end`, `c4_misconceptions`,
`ee_check`, `kp_end`, `kp_before`, `tk_teacher` and `la_formats` are patched to raise, and no output key may start
with C4, EE, KP, TK, LA, P1, H1, SL1 or RG. The C4 composition trace is also forbidden before the test.

## Counted tests (registration via `score.py` Spec, version `c4e`; test seeds = next unspent block)

1. **C4 on the base (held out; no-harm row).** Band rule on C4S_bottom (.15–.41), C4S_top (.45–.77) and C4S_gap
   (≥ .15), HARNESS_1101 keys. The base already passes (5/5), so under the null rule it is credited only if the paired
   candidate − null shift goes the predicted way on ≥ 4 of 5: **C4S_bottom down and C4S_gap up**. Otherwise no-harm only.
2. **C4 without value copying attainment (held out; the "right reason" test).** Arm `c4e-dv`: V8E2 = V8E4 =
   VALUE_UNITS = V8E5 = 1 with FRAG at H\*, against the same stack without FRAG (null; 0/5 in the spent-seed screen).
   Band rule on C4S_*, ≥ 4 of 5 seeds and the pooled mean in band.
3. **Calibration replication:** pooled ES1_gap on the test seeds inside .019–.181.
4. **No-harm:** the standing harm rule on every carried pattern.

## Report-only

ES3 (share of inconsistent pairs that are correct vs wrong, by group; source .65, LA .64, HA .67: the mechanism check);
ES13 sign (logit P(rapid guess) on z(attainment); FRAG does not touch guessing); ES12 (rapid-guess share of attempts,
.004–.033 school, ≈ .10 PISA); ES2 (learners with ≥ 1 inconsistent pair; depends on pair count); ES4 and ES5
(construction checks); ES8 (order by attainment decile of P(dispersed wrong), P(misconception option), P(correct));
ES9 / EE1 curve (monotone expected); the composition trace with a `frag` column and the guess share of dispersed
errors against K41's < .10 (≤ .25), after the test only; C4S_eff_* (C4S without guesses); C4S_middle.

## Toy disclosure (design note §6.2; working copy toys, not committed, assumed distributions)

16 assumed worlds (frac shifted, μ × .6 or 1, production slope 3 or 6, sc 1.0 or 1.4; no guesses, no top slips):
ES1_gap rises then falls in H (peak H ≈ .5–.6); .10 is reached at H ≈ .05–.36, where bottom S ≈ .45–.74 in every world.
Bottom S ≤ .41 needs H ≈ .5–.6 (ES1_gap ≈ .11–.26: in band in half the worlds, never at the point). ES3 ≈ .70–.80 at LA
and ≈ .95 at HA. P(misconception option) stays monotone with its peak in decile 1. From K41 alone: S&P's LA pairs are
≈ .08 wrong-vs-wrong, while Eedi's bottom-third dispersion carried within-learner would need ≈ .20–.27, so within-learner
instability at ES1's size carries about a third of it; the rest must be between learners.

## Prediction (registered now)

On the base, C4 holds and moves the predicted way (S_bottom down ≈ .03–.10, gap up). **In the decoupled arm C4 is
probably NOT rescued at H\***: the bottom stays too systematic (S_bottom predicted down from ≈ .78 but still > .41).
**Failure rule: H stays at H\*; it will not be raised to rescue C4** (that would spend C4). A failure is read as FRAG
being necessary for ES1/ES3 but not sufficient for C4, pointing to a second, separately registered mechanism
(between-learner heterogeneity of wrong strategies at low attainment, calibrated on a row other than C4). A pass in
the decoupled arm would contradict the toys and the arithmetic, and the harness is checked for a leak first.
