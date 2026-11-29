# G7 diagnosis: why Best-LR's floor reads +.015 on spent assist17 nulls (9 Nov 2026)

**Verdict: `CAUSE FOUND: KC-combination mismatch (Best-LR counts single KCs, the planted worlds learn per KC combination); HALF-B EXPOSURE: UNLIKELY`**

A deviation from the prior's verdict rule is flagged in s5. The rule's clause (1), row-level localisation, did not
hold. Under a literal reading the string would be `CAUSE NOT FOUND`.

- Prior, committed before anything was computed: `out/ledger/prior-g7-assist17-diagnosis.json`.
- Script: `diag/g7_assist17_bias.py`. It imports the pinned code read-only and edits no pinned file.
- Aggregates: `out/audit/g7-assist17-diagnosis-2026-11-09.json` (`--report`).
- Data: spent assist17, half A and bridge06 only, read through the existing scratch caches and saved worlds. Half B,
  its structure cache and its floor folder were never opened. Its counts come from the committed
  `out/reflight-halfb-structure-algebra0607.json`.
- Compute: 8 refits, 2 cores, nice 19, about 40 minutes.

## 1. Where the +.014 sits (saved worlds, no refit)

The judged statistic is linear in the residual. So T = sum(w x r), with weights that are positive on gap rows (summing
to 1) and negative on same-session rows (summing to -1). The weights reproduce `flight1_bridge06.stat(2, ...)` to 1e-17
on every corpus. Systematic part T(p_true - pred), mean of the 20 nulls:

| corpus | systematic (SD over 20) | gap side | same side |
|---|---|---|---|
| assist17 | +.0139 (.0016) | +.0196 | +.0057 |
| half A | +.0005 (.0014) | +.0015 | +.0009 |
| bridge06 | -.0007 (.0009) | -.0005 | +.0002 |

On assist17, gap rows are under-predicted by about +.02 in every bin of every structural property tried:
- gap length (1-6 h through 56+ d);
- item repeats;
- KCs per item;
- learner row count;
- position in the learner's history;
- item frequency;
- practice on other combinations since the pair's last row.

At the same exact combination opportunity, gap rows read +.022 to +.040 against same-session rows' +.002 to +.016
(opp 3-10 through 30+). On half A the two sides are within ±.003 of each other. So the bias is not an opportunity
imbalance inside the statistic's coarse opportunity bins.

Within the statistic's own cells (learner x stratum), regressing the residual on the gap indicator gives +.011. Adding
any of the following leaves the gap coefficient at +.011 to +.014: log opp, log total attempts, the per-KC log-count
excess over the combination opp, log prior attempts on the item, or a new-session flag. On half A the coefficient is
+.0002 to +.002. **The row-level decomposition does not localise the cause.** Rows whose per-KC count equals the
combination opp carry the bias as well (+.021 against +.019).

## 2. Refits on assist17 nulls (`--refit`; scratch only)

| variant | world | systematic | saved fit |
|---|---|---|---|
| base (reproduces saved pred: max diff 0.0) | plain null-a | +.0156 | +.0156 |
| oracle alpha_u added as a feature (one fold at 1000 iterations) | plain null-a | +.0159 | +.0156 |
| item-count columns dropped | plain null-a | +.0137 | +.0156 |
| **Q = one-hot of the KC combination** | plain null-a | **+.0013** | +.0156 |
| **Q = one-hot of the KC combination** | slopes s2001 | **+.0002** | +.0149 |
| **Q = one-hot of the KC combination** | itemfreq s3001 | **-.0012** | +.0132 |

- The oracle refit rules out ability estimation (candidate b).
- Encoding KCs as the planted worlds' learning unit removes the bias in all three families:
  - mean +.0001 (t-CI ±.0032, k 3);
  - paired drop .0145 (t-CI ±.0005);
  - every fold converged.

**Two diagnostic worlds** (`--kc-world`, seeds 7001-7002). They are not floor worlds. Each is planted with the
learning term on Best-LR's own unit: 0.3 x the mean over the item's KCs of log1p(prior attempts on the KC). The
standard Best-LR fit reads systematic +.0043 and +.0015 on them (mean +.0029; T +.0011 and +.0001, both CIs cover 0),
against +.0146 on the registered worlds. So about 80% of G7's bias comes from the planted worlds' learning unit
mismatching Best-LR's encoding.

**Mechanism.** The planted worlds learn on the KC combination: logit has 0.3 log1p(opp on the combination). Best-LR
counts attempts and wins per single KC, with one slope per KC, across every combination that KC appears in. On
assist17 almost every row's KC sits in several combinations (.99 of rows), and 47% of rows are on multi-KC items. The
fitted per-KC curve is therefore a compromise across combinations. That compromise under-predicts the first rows of a
return to a combination, against rows inside a session. Because it acts through shared coefficients, rows whose own
counts happen to match carry it too. This is why the row-level split in s1 found nothing and the refit found
everything.

## 3. Half B's exposure (counted facts only)

| | assist17 | half A (centred, +.0005) | half B (committed count) | bridge06 |
|---|---|---|---|---|
| KCs / combinations (per KC) | 102 / 411 (4.03) | 477 / 1,238 (2.60) | 474 / 1,258 (2.65) | 493 / 550 (1.12) |
| rows on multi-KC items | .467 | .054 | .057 | .007 |
| rows whose KC is in several combinations | .993 | .369 | not counted | .025 |
| rows with a KC count above the combination opp | .771 | .211 | not counted | .017 |
| mean log-count excess | .790 | .120 | not counted | .014 |

- Half B's one counted row-weighted measure, the multi-KC share, is 12% of assist17's: under the prior's quarter.
- Half B equals half A on every measure counted for both. Half A is the other random learner half of the same corpus,
  tutor and KC model, and the same floor rule centred on it (systematic +.0005).
- Half A's uncounted proxies are 27% (KC count above opp) and 37% (KC in several combinations) of assist17's.
- Exposure is UNLIKELY by the prior's rule. G9 on half B's own structure remains the test that would show it.

## 4. Option 2's cost, from assist17's saved nulls

The bias-corrected T, per registration DRAFT s4.2: T minus the pooled null mean, CI widened to
sqrt(hw² + (1.96 SE)²). Tested leave-one-out, with each null in turn playing the real T against the other 19:

- It covers 0 in 19 of 20.
- SD of T / median bootstrap SE: 1.00.
- Widened half-width: median .0099 against .0096, a factor of 1.03.
- Correcting each family with the other two families' nulls leaves it at -.0005 (plain), +.0024 (slopes) and -.0017
  (itemfreq), all within ±.0025. Coverage was 9 of 10, 5 of 5 and 5 of 5.

The correction costs almost no width and is calibrated across these families. **But what it subtracts depends on the
planted learning unit** (s2: +.015 on combination learning, +.003 on KC learning). On real data the right amount
depends on how the corpus's learners actually learn, which no null world settles. Where the floor is centred, as
expected on half B, the correction is near 0 and changes little.

## 5. Priors against outcomes, and the deviation

| candidate | prior | outcome |
|---|---|---|
| a, KC encoding vs combination opp | .25 | **the cause** (refit, 3 families) |
| f, item repeats | .20 | ruled out (dropping the item counts: +.0137) |
| b, learner history / ability | .15 | ruled out (oracle alpha: +.0159) |
| e, item frequency | .13 | no gradient by item rows |
| c, C = 1 | .07 | not tested (budget kept for confirmation) |
| d, context construction | .05 | no: the gap side carries it, and every stratum has it |
| other | .15 | none |

- p(CAUSE FOUND) was .6.
- p(UNLIKELY | found) was .6.
- My option prior was .55 for option 1.

**Deviation.** The prior's verdict rule asked for two things: (1) a row-level localisation, with the property's rows
carrying the bias and the others near 0; and (2) a refit that removes it. Clause (2) held decisively. Clause (1) did
not: rows with no count excess carry the bias. s2 gives the reason, which is that the cause acts through shared
coefficients and not row by row. The corpus-level ordering does match: the bias tracks the KC-sharing measures across
the three corpora. The string above states the cause. A strict reading of the prior gives `CAUSE NOT FOUND`, and the
choice between the two readings is for the decision-maker.

## 6. Recommendation

**Option 1: keep judged statistic and rely on G9 on half B's own structure.** The reasons:
- G7's bias comes from a mismatch between the floor worlds' learning unit and Best-LR's encoding. It is large only in
  a KC structure like assist17's (102 tags, 4 combinations per tag, half the rows multi-tag).
- Half B's counted structure is half A's, where the rule centred.
- G9 runs on half B's own structure before RUN-OPEN, so a wrong guess costs a FAIL with half B still unspent, not a
  spent corpus.
- Option 2 is cheap in width, but its correction is only as right as the planted learning unit, and it would make the
  judged number depend on that assumption. It is also a registration change needing review.

If David prefers insurance, report the bias-corrected T beside the judged T, as the draft already does.
