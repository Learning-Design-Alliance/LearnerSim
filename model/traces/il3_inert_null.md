# IL3's null world: similarity that varies but does not act (item il3-null)

Rule written 5 Nov 2026 (claude/unspecified, worker) **before any null run**. Driver `traces/il3_inert_null.py`.
Spent seeds 0-4 only; nothing here is counted and no constant is fitted. IL3's credit stays on unspent seeds.

## Why the old null could not serve

IL3 is `IL3_high > IL3_low`: the interleaving effect size on the components whose neighbours are more similar than the
median, against the rest (`patterns.il_interleaving`). The `no_discrimination` ablation sets `SIM_MAX = 0`, so every
pair is equally similar, the high group is empty and `IL3_high` is NaN: IL3 "fails" the null because its statistic
does not exist there, not because the null lacks the moderation (traces/il1_reduced_null.md).

## The null world (inert similarity)

`world.build` draws `w.sim` as usual (same random stream), keeps the drawn values as `w.sim_true`, and then sets every
non-structural pair (the domain-end zeros stay zero) to the **seed's own mean** of the drawn values. So confusion
between neighbours happens at the base seed's average rate (the control is the size of the thing it controls for:
interleaving still has something to act on, and IL1 keeps its shape), but it no longer varies with similarity.
`il_interleaving` forms its high/low groups from `w.sim_true`, the similarity the base would have used. The only
edit is that one grouping line (the driver replaces it in the function's source and checks the replacement happened
exactly once); world.py and patterns.py are not edited. Same harness flags as `base-f1` (the flight-1 base).

Driver check first: with the null off (`IL3_NULL=off`) the driver must reproduce `base-f1` seed 0's IL1/IL3 statistics
exactly (out/patterns-v7k-ee-base-f1-seed0.json). If it does not, stop: the driver is wrong.

## Pass rule (pre-stated; signed throughout)

Per seed, D = IL3_high - IL3_low; base D from the existing `base-f1` runs, seeds 0-4; null D from the inert runs on
the same seeds.

- (a) **exists**: IL3_high and IL3_low finite on all 5 null seeds.
- (b) **centred**: |mean D_null| <= 2 x sd(D_null) / sqrt(5).
- (c) **separates, in the right direction**: paired d_s = D_base,s - D_null,s; mean d > 0 and
  t = mean d / (sd d / sqrt(5)) >= 2.132 (one-sided .05, df 4).

Verdict strings, written now:
- a, b, c hold: **"IL3 NULL CHECK PASSES: IL3's statistic exists in an inert-similarity null, the null centres at
  zero, and the base separates from it on spent seeds 0-4."** IL3 may then be credited, on unspent seeds only, under a
  rule whose null false-pass rate is stated (the rule is David's call).
- a fails: **"NO NULL IN THIS FORM: IL3 is reported as a fit band only."**
- a holds, b fails: **"NULL NOT INERT: the grouping carries an effect without similarity acting; harness fix before
  any credit."**
- a, b hold, c fails: **"IL3 DOES NOT SEPARATE FROM AN INERT-SIMILARITY WORLD on 5 seeds: IL3 is reported as a fit band
  only."**

Reported beside the verdict, deciding nothing: the null's per-seed passes of the current rule (D > 0) and its implied
false-carry rate at >= 3 of 5. In an exchangeable null the sign of D is a coin flip, so the current ordering rule's
false-carry rate is about .5 whatever the run size: that is why the verdict is (c), not the null failing the rule.

## Prior and what was known in advance

Seen before this rule: base D on seeds 0-4 (.051, .255, .204, .153, .204; mean .173, sd about .08; from
traces/il1_reduced_null.md's printout). No null run had been made. Expected null sd about the same, so paired SE about
.05 and t about 3 if the null centres at 0. **Prior P(PASS) = .65** (the main risk: the inert null's spread is larger
than the base's, since five seeds is a small sample, or a position effect in the grouping).

## Result

Runs 5 Nov, 21:12-22:10 UTC, one core, full size (N 1,500), spent seeds 0-4 plus the driver check (6 runs; outputs
out/patterns-v7k-ee-il3-inert-null-seed{0..4}.json, out/patterns-v7k-ee-il3-driver-off-seed0.json; logs in
out/consolidate/il3-*.log, no traceback). **Driver check: passed**, 445 of 445 statistics identical to base-f1 seed 0.

| seed | base high | base low | base D | null high | null low | null D |
|---|---|---|---|---|---|---|
| 0 | +.436 | +.385 | +.051 | +.317 | +.505 | -.188 |
| 1 | +.286 | +.031 | +.255 | +.165 | +.277 | -.112 |
| 2 | +.433 | +.229 | +.203 | +.383 | +.377 | +.007 |
| 3 | +.336 | +.183 | +.153 | +.277 | +.434 | -.157 |
| 4 | +.492 | +.288 | +.204 | +.284 | +.323 | -.040 |

- (a) exists: **yes**, finite on all 5 seeds.
- (b) centred: **no**. Mean null D -.098 against 2 SE .072 (sd .081).
- (c) separates: yes. Paired mean d +.271, sd .067, t 9.07 (>= 2.132), in the right direction.
- Reported only: the null passes the current rule (D > 0) on 1 of 5 seeds. The base's mean D is +.173 (sd .077). The
  null's mean + 1.645 sd is +.035.

**VERDICT (pre-stated string): "NULL NOT INERT: the grouping carries an effect without similarity acting; harness fix
before any credit."** Prior P(PASS) .65; outcome FAIL on (b).

Reading, which decides nothing: once similarity is removed, the high/low split still gives a negative D of about -.1.
So the split is aliased with something other than similarity. The candidate is component position: the end components
(q = 0, 3) have one neighbour, so their mean similarity spreads more and they sit in the extreme groups more often,
and position also sets each component's place in the blocked sequence and its delay to the test. That is a hypothesis,
not checked here. Paired against this null, the base's similarity effect is about +.27 (t 9). But IL3's rule reads the
raw D, against zero, and zero is not where the null sits, so IL3 is not credited (stands: printed only). The next
step is a harness fix, written before any further run. Two options: split on similarity within position class, or score
IL3 as D_base - D_null paired by seed. Only then is the null check repeated, and it is credited on unspent seeds only.
