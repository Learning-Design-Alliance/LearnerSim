# Gated harm rule: implementation audit, 4 Nov 2026

Spec: (`the earlier decision log (not in this repository)`), `reviews/2026-11-04-harm-rule-review.md`. Null and power re-run:
`traces/harm_rule_gated_null.py` (output: `out/audit/gated-harm-rule-null.txt`, 3000 draws).

## What was implemented (score.py)

- `harm_mode="gated"`, a new mode. `section10` and `either` are unchanged. All seven scorers that run (v8e4, v8e5, v8f r5–r7,
  v8g c1, c2) give byte-identical lines and summaries before and after (`run(spec, write=False)`). v8e6 and v8f fail
  to load in both, for lack of their output files. No RESULT file was written.
- Constants (l.52–58): `GATE_K` 2, `GATE_NEAR_SD` 1, `CARRIED_SHARE` .6, `HARM_REFERENCE_TAGS` (base-r5h…base-c2h, seeds 32–56), `HARM_REFERENCE`.
- `Spec.harm_reference` (l.143). The gated mode refuses to run without it. `load_harm_reference` refuses a reference whose bands no longer match.
- `ORDERINGS["IL3"]` (IL3_high > IL3_low), `ORDERINGS_`, `GATE_IN_DOUBT` (G2_heavy; also P7_item_ratio, KPa_diff, M4_downhill/reciprocity, which the verdicts read too), `COUNT_FALLBACK` (l.376–392).
- `_gate_stats(pid, full=False)` (l.395). With `full=False` it returns the match gate set, unchanged, so IL3 is not added to the shift-gated H match. With `full=True` it returns every statistic a verdict reads. PH is gated on `PH_style_intrusive_r < 0`, the statistic HARNESS_1104 reads, and EE1 on its peak decile.
- `_rule_keys`, `_gate_keys`, `_gate_covers_rules` (l.447–535). These parse each pass rule (patterns.py, `score.passes`, `targets.passes_1101b`) and check two-way coverage. Any live pattern that is ungated and not declared a count fallback fails the check. Writing it surfaced the M4 in-doubt statistics and a fragile regex in the old check: the first `"KP-b":` match is an instrument map. `_orderings_match_rules` passes with IL3.
- `reference_from`, `build_harm_reference`, `load_harm_reference`, `gate_rule`, `judge_gated` (l.545–675). `judge(..., mode="gated", ref=)` dispatches to `judge_gated`. `run()` takes the carried list from the reference and records `harm_reference` in the summary.
- `out/harm-reference.json`: `python3 score.py --build-harm-reference`. It records its tags and seeds, the carried list, and per statistic the mean, SD, edge-sitting edges and distance.

## Self-tests (`--selftest` OK)

Planted cases: 3 SD toward an edge ending past it counts; 3 SD ending 3 SD inside does not; 3 SD ending 0.5 SD inside counts; 1 SD does not; 3 SD away does not; the paired-difference SD floor holds; a 3 SD ordering flip counts; a break through G2_heavy alone is caught; P11 2/5 counts by count and 3/5 does not. Coverage check also runs.

Mutants caught: the proximity condition ignored; the direction sign flipped; the SD floor dropped; k 0; k 4; proximity widened to 4 SD; G2_heavy left ungated; the IL3 ordering dropped; a gated statistic that the pass rule does not read.

## Null and power against the review

| | review | implemented (pooled reference) | the same rule on a batch reference |
|---|---|---|---|
| paired false alarm ρ 0 / .5 / .66 / .8 | .05 / .05 / .04 / .04 | **.000** at every ρ | .050 / .041 / .038 / .036 |
| power, 1/2/3 SD (ρ .66) | AT5 .08/.56/.96, LC .04/.51/.96, G2 .03/.41/.96, NW-i .04/.52/.97 | G2 .00/.47/1.00, NW-i .00/.50/.99; AT5 and LC **0** (not carried) | AT5 .07/.57/.98, LC .03/.50/.99, G2 .04/.46/.95, NW-i .05/.50/.97 |

Run on the batch reference, the implementation reproduces the review's numbers.

## What differs

1. **AT5, LC and N2 are not carried on the pooled base** (14, 12 and 14 of 25, below 60%), so the gated rule never judges them. If they were forced carried, power would be AT5 .00/.43/1.00 and LC .00/.48/1.00. The review's power for these two applies only under per-batch carrying. Whether to carry them is a decision for David.
2. The pooled null of 0 is in-sample: the reference SDs come from the same 25 seeds the null resamples. Fresh seeds will do worse. The batch-reference column (.04–.05) is a conservative bound.
3. Past candidates, scored under current bands (information only; their verdicts stand). No credited harm in r5, r6, r7, c1 or c2, so c2's AT5 is cleared. Because matched H arms are judged by the same rule, **r5 and r6 lose their H-match failures, and r5, r6 and c2's standing verdicts read ADOPTED**. This contradicts the review's "does not touch the H-match rule". c2's registered verdict also depends on its psi .05 self-concept rows, which were not re-scored. C4 (not credited) moves 9 SD past its edge in all five candidates.
4. msoff arms show gated harm on AT3 and AT4 (and G2 in r7), as does r6's v8e5 null on P1. These are reported only.

## Addendum, 4 Nov 2026: review fixes 1–3 and 

Review: `reviews/2026-11-03-gated-harm-implementation-review.md` (findings 1–3). Decision (David, `the earlier decision log (not in this repository)`;
findings 4–6) was applied in the same pass. Nothing was committed by this pass. The repository's auto-commit picked up the
working tree as it went.

### Changes (score.py)

1. **Self-test for item 4** (`_synthetic_reference`, `_gated_cases`). New planted cases:
   - the batch base passes AT5 on 2 of 5 and the pooled reference carries it: judged, harm;
   - the batch SD is a third of the reference SD, and a shift of 4 batch SDs (1.33 reference SDs) ends past the edge: no harm;
   - PS4_helpless 3 SD toward 0, ending past it: harm; 3 SD away: no harm;
   - EE1_peak_decile, constant at 1 in the reference (SD 0): an arm mean of 3 is harm; 2 (at the edge) is not;
   - P11 with the batch base at 2 of 5 and the arm at 2 of 5: no harm.

   The two review mutants are now in the list and caught: SDs from the batch base, and carried from the batch base.
   `traces/gated_review_mutants.py` catches them too. Its proximity mutant divides by the new zero SD; with a guard
   (scratch copy) it and the first-statistic mutant are also caught.
2. **No silent ungating.**
   - `gate_rule`: a statistic with reference SD 0 fires when the arm's pooled mean is past the edge (`zero_sd`).
   - `reference_from` records, per pattern, `declared` and `absent` (with a reason), plus the run's `universe` and `live` set.
   - `reference_problems` and `load_harm_reference` refuse a reference whose live set or per-pattern statistic set differs
     from `_gate_stats(full=True)`, naming each difference. They also refuse a band change, and a carried pattern with an
     absent statistic. The old reference was refused ("built before the statistic-set check"). With that bypassed, the
     check named B2r, EE3, NW-c (NWc_gap_sd), NW-h, P12, PS4, RG1 and W1.
   - `judge_gated` raises on a referenced statistic the batch lacks.
   - NWc_gap_sd is non-finite on 2 of 25 pooled seeds. It is recorded as absent; NW-c is not carried (0/25).
   - Mutants caught: SD 0 dropped; a load check that reads bands only.
3. **Gated thresholds** (`THRESHOLDS_`, full set only; the H-match set is unchanged).
   - Gated now: B2r, PS4, NW-h (`_rule_keys` reads `consolidate.nwh_check`) and EE3. P12, RG1, W1, B2 and C4t are gated too.
   - Pooled distances to 0 match the review: B2r 9.3, 9.1 and 4.3 SD; PS4 3.1 and 4.6; NW-h 2.1, 2.5 and 2.5; EE3 14.1 and 4.0.
   - `COUNT_FALLBACK` is now `{P11: reason}`. P11 is a disjunction: either branch passes, so no single statistic has an edge.
   - The count fallback needs this batch's base > COUNT_MAX.
   - The coverage check fails on a gateable pattern declared a fallback.
   - Mutants caught: PS4 ungated; the fallback ignoring the base; B2r declared a fallback.
4. **.**
   - `CARRIED_SHARE` is .5, so AT5 and N2 (14/25) are carried; LC (12/25) is not.
   - `GATE_K` is 1.5.
   - `judge_matched`: matched H arms are judged by the candidate's own rule (gated on both sides).
   - Self-test `_matched_cases`. Its mutants are caught: matched arms judged by section10, and matched arms not judged.

`out/harm-reference.json` was rebuilt (`--build-harm-reference`; sha256 dbef8d3037bef9ba…). It uses 25 seeds from
base-r5h…base-c2h. Carried: AT3, AT4, AT5, B2r, C4, EE1, EE3, G2, G3, IL3, KP-b, KP-g, LF, N1, N2, NW-h, NW-i, P1, P11,
P13, P3, P5, PH, PS4, S1, TF, TG, TK. Count fallback: P11.

### Checks

- `--selftest` OK.
- Existing modes are byte-identical. v8f r7 and v8g c2 were re-scored (their `main()`) into a scratch mirror of `out/`:
  - all four RESULT files are identical before and after;
  - c2 equals `out/` (md …, json …);
  - r7 differs from `out/` only in the two LC rows from the earlier LC fix, before this pass.
- `traces/gated_review_identity.py` gives the same hashes as for HEAD before this pass. That covers 7 scorers, both modes.

### Null and power at (out of sample, 600 draws)

Per batch: the candidate plus two matched H arms, all gated against a reference that excludes the drawn batches.
False alarm = credited harm on the candidate, or a matched arm's outcome differing from the candidate's.

| ρ | LOBO: candidate / H-match / either | L2BO: candidate / H-match / either |
|---|---|---|
| 0 | .010 / .032 / .032 | .003 / .023 / .023 (N2) |
| .66 | .000 / .000 / .000 | .000 / .000 / .000 |
| .8 | .000 / .000 / .000 | .000 / .000 / .000 |

ρ 0 is the unpaired worst case. Real pairing is .66–.80.

Power, L2BO, ρ .66, given the reference carries the pattern:

| Pattern | 1 SD | 2 SD | 3 SD |
|---|---|---|---|
| AT5 | .08 | .82 | 1.00 |
| G2 | .00 | .84 | 1.00 |
| NW-i | .12 | .97 | 1.00 |
| N2 (planted on N2_overall) | [sealed] | [sealed] | [sealed] |
| N2 (planted on N2_bottom) | [sealed] | [sealed] | [sealed] |

N2 planted on N2_overall reads 0 because that statistic sits [sealed] SD inside its edge, so a 3 SD move ends far inside: no
harm, correctly. N2's edge-sitting statistic is N2_bottom ([sealed] SD from −[sealed]).

`traces/gated_review_null_oos.py 600` was re-run at k 1.5. Its in-sample, LOBO and L2BO columns, CARRIED_SHARE .5:

| ρ | in-sample | LOBO | L2BO |
|---|---|---|---|
| 0 | .018 | .020 | .010 |
| .66 | .000 | .000 | .000 |
| .8 | .000 | .000 | .000 |

H-match false alarm, gated on both sides, at ρ .66 and .8: .000 (section10 with the outcome match: .207 and .187).

The fixes alone (k 2, CARRIED_SHARE .6) gave ≤ .002 at every ρ.

Scripts (scratch, not committed): `_null_power.py`, `n2_power.py`, `rescore.py`.
