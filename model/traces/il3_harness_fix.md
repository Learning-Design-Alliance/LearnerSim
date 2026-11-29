# IL3's harness fix: what the inert null's -.098 is, and a split that does not carry it (item il3-null)

Rule written 6 Nov 2026 (5 Nov in Denver; claude/unspecified, worker) **before any run for this file**. Driver
`traces/il3_harness_fix.py`. Spent seeds 0-4 only; nothing is counted, no constant is fitted, and IL3 stays printed and
uncredited throughout. Credit needs a later registration on unspent seeds.

## What is already known (read before this rule)

From traces/il3_inert_null.md: in the inert-similarity null (similarity drawn, then set to its seed mean in every
confusion draw; groups formed from the drawn values `sim_true`), D = IL3_high - IL3_low is -.188, -.112, +.007, -.157,
-.040 on seeds 0-4 (mean -.098, 2 SE .072); in the base +.051, +.255, +.203, +.153, +.204. Base and null share each
seed's drawn similarities, so they share each seed's high/low grouping. No per-component number has been seen.

Design facts (patterns.il_interleaving, world.attempt): two domains (chess, typing) x four components q = 0..3; the
blocked arm practises q = 0 first and q = 3 last, so q sets each component's order and its delay to the day-1 test; the
end components (q = 0, 3) have one neighbour in the confusion pool (sel_hi = 3) and in the grouping, the middles two.
Order, delay and neighbour count are all functions of q. They can be told apart only by the shape of the per-component
effect across q: a U (ends against middles) points at neighbour count; a monotone trend points at order and delay.

## Runs

Ten truncated runs, full size (N 1,500), the `base-f1` harness flags, spent seeds 0-4: `IL3_NULL=off` (the base) and
`IL3_NULL=inert` (the null of il3_inert_null.md, unchanged). The driver stops each run right after `il_interleaving`
on day 300 and stubs the patterns that run before it on their own branches (they cannot touch the main stream); it
dumps each learner's day-1 and day-30 per-component scores, the arm, and the eight components' neighbour similarity.
Run on DigitalOcean (rent.py), outputs moved to `traces/il3_harness_fix/`.

**Driver check, first:** on every seed, each off run's six IL keys (IL1_*, IL3_high, IL3_low) must equal `base-f1`'s
exactly, each inert run's must equal `il3-inert-null`'s exactly, and IL3_high/low recomputed from the dump by the
original formula must equal the run's own. Any mismatch: stop, the driver is wrong, no reading.

## Step 1. Diagnosis (pre-stated; reads the null runs only, except where it says base)

Per component k, the interleaving effect e_k = (mean score interleaved - mean blocked) / sd, on that component's
items alone (the IL3 formula on a one-component group). Units: 10 (5 seeds x 2 domains).

- **D1 position profile.** Mean e by q, with SE over the 10 units. Contrasts per unit, t over 10 units (df 9, |t| >=
  2.262): ends - middles ((e0 + e3) - (e1 + e2)) / 2 (neighbour count); linear order (-3e0 - e1 + e2 + 3e3) / 10
  (order and delay); and per seed chess - typing, mean over q (domain; t over 5, df 4, |t| >= 2.776).
- **D2 composition.** Per seed, with the run's own grouping: D_lin = mean e(high) - mean e(low); D_pos = the same with
  each e_k replaced by the position mean ē_q (from the other four seeds, so a seed's noise does not explain itself);
  D_res = D_lin - D_pos. Report the five triples and their means.
- **D3 regroupings.** In the null, outcomes do not depend on `sim_true`, so every fresh similarity draw (six pair values
  per seed, iid U(0, SIM_MAX), the world's own law) gives an exact draw of the null's D on that seed's outcomes. 20,000
  per seed. Report the regrouped mean and sd of D per seed, the observed D's percentile, and the share of the regrouped
  variance of D_lin that D_pos carries (var D_pos / var D_lin over regroupings, pooled over seeds).

**Reading rule (written now).** "Position is the confound" if (i) the regrouped mean D is within 2 x its own SE of zero
on the pooled seeds (the split is not biased; the -.098 is what this split's composition draws gave), and (ii) D_pos
carries at least half of the regrouped variance of D_lin. Which part of position: neighbour count if only the
ends - middles contrast clears |t|, order/delay if only the linear contrast does, both if both, "position, shape not
resolved" if neither does while (ii) holds. "Not position" if (ii) fails. "Biased split" if (i) fails.

## Step 2. The fix (chosen by the diagnosis, rule written now)

- **Position is the confound -> split within position.** At each q, the component of the two domains with the higher
  neighbour similarity goes to the high group, the other to the low group, so each group holds exactly one component
  at every q: order, delay and neighbour count are balanced by construction, whichever of them D1 points to. The IL3
  formula is otherwise unchanged (per-learner mean over the group's components, standardised difference). A tie at any
  q (equal similarity, as in the no_discrimination ablation) gives NaN, as now. Reported beside it, deciding nothing:
  the within-neighbour-class split (top two ends and top two middles high), and the domain contrast D1 measured, which
  the within-q split leaves free.
- **Not position, or biased split -> base minus inert null paired by seed.** IL3 = D_base,s - D_null,s, same seed,
  same grouping. Its null check then needs a second inert world (an independent confusion stream), which these runs do
  not have; the step 3 check is then written as an amendment before any run, and this file reports only the diagnosis.

Why this order: the paired score doubles the cost of every credit run and its own null cannot be read from one inert
world, so it is used only if no split balances what carries the null's D.

## Step 3. The three-part null check on the fixed statistic (spent seeds 0-4)

D_fix,s = IL3_high_fix - IL3_low_fix on seed s; base from the off runs, null from the inert runs.
- (a) **exists**: finite on all 5 null seeds.
- (b) **centred**: |mean D_fix,null| <= 2 x sd(D_fix,null) / sqrt(5).
- (c) **separates, in the right direction**: d_s = D_fix,base,s - D_fix,null,s; mean d > 0 and t = mean d / (sd d /
  sqrt 5) >= 2.132 (one-sided .05, df 4).

Verdicts (written now):
- a, b, c: **"IL3 FIXED NULL CHECK PASSES (spent seeds 0-4): the within-position split exists in the inert null,
  centres at zero, and the base separates from it. Not credited: credit needs a registration on unspent seeds with the
  false-pass rate below."**
- a fails: **"NO NULL IN THIS FORM: IL3 is reported as a fit band only."**
- a holds, b fails: **"FIXED SPLIT STILL NOT INERT: harness not fixed; IL3 stays printed only."**
- a, b hold, c fails: **"FIXED SPLIT DOES NOT SEPARATE FROM THE INERT NULL on 5 seeds: IL3 is reported as a fit band
  only unless a larger registration is written."**

Caveat stated now: these five seeds were seen before the fix was chosen (their D, not their per-component effects), so
this check is a spent-seed screen, not evidence; the split was chosen by the diagnosis rule above, not by its D.

## Step 4. False-pass rate of the fixed statistic in the null world

From D3's regroupings of the fixed split (20,000 per null seed; exact under the null, conditional on each seed's
outcomes): per seed P(D_fix > 0), the pooled rate; the false-carry rate of "D_fix > 0 on at least 3 of 5 seeds" (one
regrouping per seed per replicate, 20,000 replicates); the per-seed threshold c with P(D_fix > c) = .05; the threshold
for the 5-seed mean with a .05 false-pass rate; and, beside them, how often the base clears each threshold (5 seeds;
reported, not credited). The second source of null variation (learner noise, a fresh world) is in the five seeds' own
spread; the rate is stated as conditional on these five worlds.

## Prior (before any run)

- P(diagnosis reads "position is the confound") = .60; P("not position") = .30; P("biased split") = .10.
- Given position: P(fixed check passes) = .70 (risks: domain composition left free adds spread; the within-q split's
  similarity gap is smaller than the median split's, so (c) may weaken). **Overall prior P(PASS on step 3) = .45**
  (.60 x .70, plus nothing from the other branches, which run no step 3 here); P(within-q split exists, so (a)) = .99.
- Expected false-pass rate of "D_fix > 0 on 3 of 5" in the null: about .5 (a sign rule in an exchangeable null); so a
  credit rule will need a threshold, not a sign.

## Result

(Written after the runs; nothing above this line is edited.)
Rule, reading rule, prior and driver committed before any run (swept into another session's commit, 6 Nov
04:2x UTC; content unchanged since). Runs 6 Nov 04:32-04:45 UTC, **one local core** (each truncated run took about 70 s
at full size, so the batch did not need rented machines; no droplet was started). Ten runs, spent seeds 0-4, no
traceback; dumps in `traces/il3_harness_fix/il3fix-{off,inert}-seed{0..4}.json`, report `traces/il3_harness_fix/report.txt`.

**Driver check: PASS.** All six IL keys equal `base-f1` (off) and `il3-inert-null` (inert) exactly on every seed, and
IL3_high/low recomputed from the dumps equal the runs' own. The stubs did not touch the main stream.

### Step 1. Diagnosis

| | q0 (end) | q1 | q2 | q3 (end) |
|---|---|---|---|---|
| null, mean per-component interleaving effect (10 units) | +.158 (SE .015) | +.347 (.024) | +.374 (.028) | +.168 (.017) |
| base (reported only) | +.216 | +.322 | +.272 | +.172 |

- D1: ends - middles **-.197, t -15.4**; linear order +.006, t +1.84 (not significant); chess - typing +.049, t +3.73.
  The middles' interleaving effect is about twice the ends' with similarity switched off: it is **neighbour count**,
  not order or delay (q0 and q3, first and last in the blocked sequence, are equal).
- D2 (null, per seed: D | D_lin | D_pos | D_res): seed 0 -.188 | -.134 | -.106 | -.028 (3 ends in high); seed 1 -.112 |
  -.087 | .000 | -.087 (high = all typing); seed 2 +.007 | +.005 | .000 | +.005 (high = all chess); seed 3 -.157 | -.105 |
  -.095 | -.010 (3 ends in high); seed 4 -.040 | -.035 | -.006 | -.029. The two most negative seeds are the two whose
  high group happened to hold three of the four end components.
- D3: over 20,000 fresh similarity draws per seed the median split's D centres exactly (per-seed means -.001 to +.000;
  sd .090-.114), so the split is **not biased**: the -.098 is what these five draws gave (observed percentiles .06,
  .21, .59, .07, .40). Position composition carries **78%** of the regrouped variance of D (var .0044 of .0056).
  (The between-seed SE the driver printed rounds to .000, because the five regrouped means are all within .001 of
  zero; the centring holds against any SE, including the Monte Carlo SE of about .001.)

**Diagnosis (pre-stated reading rule): position is the confound, by neighbour count.** Ends have one neighbour and a
half-size interleaving effect even without similarity acting, and a component's mean neighbour similarity is a single
draw at an end but an average of two in the middle, so the median split's position mix varies from seed to seed and
moves D by about .1 either way. It does not bias D; it makes D's null too wide and, on these five seeds, off-centre.

### Step 2. Fix chosen

Split within position (at each q, the more similar of the two domains' components is high), as the rule says for this
diagnosis. Paired scoring was not needed: it would cost a null run per credit run and its own null cannot be read from
one inert world. The within-neighbour-class split, reported beside it, gives almost the same numbers (null mean -.020,
2 SE .052; paired t 7.01). The domain contrast (+.049, t 3.7) is left free by the within-q split; it is what remains in
seeds 1 and 2, where every high component falls in one domain.

### Step 3. Three-part null check, within-position split

| seed | base D_fix | null D_fix |
|---|---|---|
| 0 | +.190 | +.021 |
| 1 | +.255 | -.112 |
| 2 | +.203 | +.007 |
| 3 | +.212 | +.006 |
| 4 | +.209 | -.056 |

- (a) exists: **yes**. (b) centred: **yes**, mean -.027 against 2 SE .050 (sd .056). (c) separates: **yes**, paired
  mean +.241, sd .079, t 6.83, in the right direction. Base mean D_fix +.214 (sd .024; median split +.173, sd .077).
- Mean similarity gap between the groups: within-q .171, median split .208: the fix gives up a fifth of the contrast
  and loses no separation, because the null's spread halves.

**VERDICT (pre-stated string): "IL3 FIXED NULL CHECK PASSES (spent seeds 0-4): the within-position split exists in the
inert null, centres at zero, and the base separates from it. Not credited: credit needs a registration on unspent seeds
with the false-pass rate below."** Prior P(PASS) .45; outcome PASS. The diagnosis branch (prior .60) came out as
predicted; neighbour count rather than order was not predicted. Caveat (stated before): these seeds' D had been seen,
so this is a spent-seed screen, not evidence.

### Step 4. False-pass rate in the null world (20,000 exact regroupings per null seed, conditional on these five worlds)

| statistic | P(D > 0) | "D > 0 on >= 3 of 5" false-carry | per-seed .95 threshold (pooled) | 5-seed-mean .95 threshold | null sd | base: seeds over the per-seed threshold; 5-seed mean |
|---|---|---|---|---|---|---|
| within-q (fixed) | .50 | **.495** | +.076 | **+.039** | .054 | 5/5; +.214 |
| median split (old) | .50 | .501 | +.170 | +.077 | .105 | 3/5; +.173 |

The null's spread across the five worlds (sd .056) matches the regroupings' (.054), so learner and world noise add
little beyond the grouping. **The sign rule is not a gate under either split (false carry about .5).** A rule with a
stated .05 false-pass rate, for a later registration on unspent seeds: the 5-seed mean of D_fix above +.04 (or one seed
above +.08); the base clears both with a wide margin on spent seeds. Choosing it is David's call.
IL3 stays printed and uncredited.
