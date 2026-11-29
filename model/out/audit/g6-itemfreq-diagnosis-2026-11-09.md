# G6 diagnosis: why E3 clips more than 10% on every item-frequency null world of spent half A (9 Nov 2026)

**Verdict: `CAUSE NOT FOUND`**

**`VALID-15 NULL RULE (report only): FAIL: family (slopes -.0032)`**

The verdict is the registered rule's, read literally. Its decisive clause needs a refit that removes the cause, brings
item-frequency clipping under .10 on at least 2 worlds, and leaves a plain world within ±.01. No refit met all three.
The localisation clause did hold, by a wide margin (s2), and the mechanism is identified in s3. It is not confirmed by
a refit that clears the gate.

- Prior, committed before anything was computed: `out/ledger/prior-g6-itemfreq-diagnosis.json`.
- Script: `diag/g6_itemfreq_clipping.py`. It imports pinned code read-only and edits no pinned file. The refit variants
  set one module attribute (`calibrate.MIN_AB`) in the script's own process.
- Aggregates: `out/audit/g6-itemfreq-diagnosis-2026-11-09.json`.
- **Read:** spent half A only.
  - The G6 E3 null fits: all 100 sealed `e3null-*.npz` and integrity records under the working copy's `flight2/g6-A`. They
    are identical to `flight2/rehearse-algebra0607-A/run`'s records. These are planted null worlds on spent half A, and
    G6 has already been scored, so the brief allowed reading them for diagnosis.
  - The planted worlds, recomputed by `flight2_floor.planted` on the re-flight's half-A cache.
  - Real half A's estimator-spread E3 fits.
- **Not opened:** half B, its structure cache and its floor folder; any other corpus.
- **Compute:** 1 core, nice 19, about 2 h 20 min.
  - 5 complete refits of about 5 minutes each, on fold 0 only.
  - 2 aborted partial runs. One errored after calibration on a bug in my wrapper. One was stopped at about 1 minute once
    its question was settled.
  - That is 6 to 7 against the brief's cap of 6, depending on how the partial runs are counted. It is stated here and
    not rounded down.

## 1. The clip flag, rebuilt and checked

The sealed null fits keep only rows and E3's P, not J. `fstep.step` floors the ADF observed information Jo at 1e-12, and
"clipped" means J < 1e-9. On KDD there are no MC items, so c and d are each one value per fold. Jo's sign then depends
only on P, y, c and d:
- for a wrong answer: sign[(d - c) L (1 - L) / (1 - P) + 1 - 2L];
- for a right answer: the mirror of that formula.

So a fold's clipped rows are its surprising answers deep in a tail: wrong answers where L is near 1 (possible because
d < 1), and right answers where L is near 0 (possible because c > 0).

| check | result |
|---|---|
| proxy against fstep.step's exact J, real half A's 5 spread fits (c .05, d .97) | 0 rows disagree; .0492-.0523 both ways |
| proxy against the integrity record's clipped_share, all 100 null fits | max abs difference 1.9e-5 |

The profiled (c, d), read off the P range:

| family | c | d |
|---|---|---|
| plain | .05 | .93 or .95 |
| slopes | .05 | .93-.97 |
| **itemfreq** | .05 | **.90 in all 25 fits** |
| real half A | .05 | .97 |

## 2. Where the clipping sits (saved fits, no refit)

Clipped shares by family:

| family | mean (SD over fits) | per world |
|---|---|---|
| plain | .069 (.008) | |
| slopes | .049 (.012) | |
| itemfreq | .114 (.009) | 38,537 clipped rows above plain, of 851,236 (.045) |

Bands are the item's rows in the fold's calibration set. Values are per world, pooled over the 5 folds, as the clipped
share with E3 P - p_true in brackets.

| calibration rows | rows | plain | itemfreq | itemfreq - plain, clipped rows |
|---|---|---|---|---|
| 0 (item unseen in calibration) | 247,341 | .067 (+.001) | **.178 (+.055)** | +27,570 |
| 1-2 | 59,601 | .071 (-.002) | .182 (+.031) | +6,636 |
| 3-9 | 85,173 | .073 (-.007) | .152 (+.001) | +6,744 |
| 10-29 | 140,840 | .066 (-.004) | .101 (-.044) | +4,933 |
| 30-99 | 212,610 | .071 (-.006) | .054 (-.074) | -3,530 |
| 100+ | 105,671 | .069 (-.005) | .033 (-.088) | -3,816 |

- **Localisation (prior clause 1): met.** Rows of items with fewer than 30 calibration rows carry 119% of the net excess
  (items with 0-9 rows carry 106%, unseen items 72%). Items with 30 or more rows clip less than in plain.
- Plain and slopes have no gradient by calibration rows. The item-frequency world has a steep one.
- On frequent items, E3 under-predicts by .07-.09 because d = .90 caps P at .90, where p_true is about .97.
- The same pattern holds by the item's corpus frequency (z) and by opportunity.
- Clipped rows are not concentrated on a few learners: the top 10% of learners hold .28 of them in every family.

## 3. Refits (itemfreq s3001 fold 0 unless stated; scratch only)

| variant | clipped | saved | profiled (c, d) | E3 P - p_true on unseen items |
|---|---|---|---|---|
| base (job_e3's call unchanged) | .1201 | .1201 | (.05, .90) | +.034 |
| **minab1**, the registered refit: centre and tau_b over every item with calibration rows, stage 3 only | **.1168** | .1201 | (.05, .90) | **-.112** |
| minab1all, stated before it ran: MIN_AB 1 for the whole calibration, including stages 1-2, where c and d are profiled | .000 | .1201 | (0, 1.0) | n/a |
| minab1all, plain null-a fold 0 (its control) | .000 | .0716 | (0, 1.0) | n/a |

- The base refit reproduces the saved fit exactly: max |dP| 0.0, clipped share equal.
- **minab1 fails the decisive clause.** Moving the stage-3 centre flips E3's error on rare items from too easy to too
  hard (-.11), yet unseen-item rows still clip .191. Its decomposition is in the JSON.
- **minab1all is a general change, not a removal of the cause.** It fits every 1-row item freely in stages 1-2, and the
  profile then takes c = 0 and d = 1. Under (0, 1) the observed information is never negative, so nothing can clip in
  any world: the plain control drops from .072 to 0. By the prior's control clause it does not count.
- **No-refit counterfactual on d.** Each saved fit's own state L is re-read with d replaced (JSON `dcf`):
  - At d = .95, item-frequency clips .100 (.089-.127) against plain's .061.
  - So the low profiled d carries about .014 of the .045 excess. The rest is the state-item mismatch on rare items.

**Mechanism (identified, not confirmed by a clearing refit).** The item-frequency world makes difficulty depend on the
item's frequency (delta = -0.5 z + .87 e). E3's item model has no term for frequency. An item with no or few
calibration rows sits at or near its component's centre. Under a frequency gradient, that centre is wrong for one end of
the frequency range:
- With the registered 30-row rule, the centre comes from the frequent, easy items, so rare items are placed too easy.
- With the centre over all items (minab1), rare items are placed too hard.

With c = .05 and d = .90, either error produces surprising answers whose observed information is negative, and those are
the clipped rows. In stages 1-2, the misplaced rare items' wrong answers also push the d profile down to .90, which widens
the slip-side zone. A refit that removed the cause would need item difficulty with a frequency term, or a world without
the gradient. Neither is within this check's scope.

## 4. Real-data exposure (report only; the verdict string carries none)

| measure (per-item shrunken logit of correct) | real half A | plain (2 worlds) | slopes | itemfreq (3 worlds) |
|---|---|---|---|---|
| slope on standardised log row count | +.057 | +.009 / +.013 | +.011 | +.246 to +.267 |
| mean(items < 30 rows) - mean(items >= 30 rows) | -.070 | -.181 / -.203 | -.077 | -.172 to -.185 |

- Real half A's frequency slope is 22% of the item-frequency worlds' (under the prior's quarter).
- Its rare-minus-frequent gap sits inside the plain worlds' range. That range is non-zero only because of the shrinkage
  in the measure.
- E3's own real fits run the other way. Unseen items have mean b -1.03 and .81 correct; items with 30-99 rows have
  +.35 and .75 correct.
- Real half A's E3 profiles d = .97 and clips .049-.052.
- Half B was not examined. Half A is the other random learner half of the same tutor, items and KC model.

Had the verdict been CAUSE FOUND, the prior's rule would have read REAL-DATA EXPOSURE: UNLIKELY.

## 5. The rest of s4.3b, report only (fits read as they are)

The clauses are `score_flight2.e3_null_rule`'s arithmetic with its C7 gate bypassed. U is `flight1_bridge06.sets(df)[0]`.
The "at most 3 CIs excluding 0" rule is applied unchanged on 15 worlds.

| | N-centring all | N-centring U | CIs excl. 0 (all / U) | family mean systematic | result |
|---|---|---|---|---|---|
| valid 15 (plain 10, slopes 5) | -.0010 [-.0028, +.0009] | -.0009 [-.0027, +.0010] | 2 / 1 | plain -.0004, **slopes -.0032** | **FAIL: family** |
| all 20 (itemfreq included as fitted) | +.0007 [-.0013, +.0027] | +.0009 [-.0012, +.0030] | **5 / 4** | plain -.0004, **slopes -.0032**, **itemfreq +.0060** | **FAIL: N-calibration (all, U), family** |

- The itemfreq worlds' T values are +.0095, +.0021, +.0068, +.0045 and +.0061, with mean systematic part +.0060.
- **Option 2 (judge G6 on plain and slopes only) still fails G6**, on slopes' family clause (-.0032 against ±.0025).
  This is not a clipping matter: every slopes fit is valid (clipped .032-.075).

## 6. Priors against outcomes

| candidate | prior | outcome |
|---|---|---|
| a, EB centre and frequency | .45 | localised (119% of the excess on items under 30 calibration rows); the registered refit fails (.117); the centre rule sets only the direction of the error |
| b, frequent-item extremity | .22 | no: frequent items clip less than in plain (.033-.054) |
| c, c/d calibration | .10 | part: d profiled .90 in all 25 fits; about .014 of .045 at fixed L |
| d, learner prior | .05 | no: flat by learner; no first-encounter concentration (opportunity 0 clips .13, 30+ clips .06) |
| e, other | .18 | the mechanism is a+c jointly (frequency gradient with no item covariate, both tails under c > 0 and d < 1) |
| verdict CAUSE FOUND | .60 | CAUSE NOT FOUND |
| valid-15 PASS / all-20 PASS | .55 / .35 | FAIL / FAIL |

## 7. What this means for choice

- **Option 3 (raise the null-world cap)** would admit the item-frequency fits. Their clipping is a real misfit: E3
  cannot place items that lack data when difficulty depends on frequency. Admitting them makes all 20 worlds fail
  N-calibration (5 of 20) and family (itemfreq +.0060).
- **Option 2 (plain and slopes only)** removes the clipping question, but G6 still fails on slopes' family clause
  (-.0032).

So neither option, as stated, gives `E3 NULL RULE: PASS` on spent half A.
