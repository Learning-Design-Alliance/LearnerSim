Findings, in severity order.

## BLOCKING

### 1. Age-run verdict band is ambiguous for targets whose adopted band differs from live
Property 6. Draft section 6 says the band verdict reads “the source’s **live band**”, but the same section ends: “The **adopted view applies at that run** only for items not held”. For several age-run targets those two bands differ.

Evidence:
- `B1_test`: live `[[sealed], [sealed]]`; staged age-match `[[sealed], [sealed]]` in `targets-extract.yaml`.
- `AT5_d`: live `[[sealed], [sealed]]`; re-derived `[[sealed], [sealed]]`.
- `TG_routine`: live `[[sealed], [sealed]]`; staged/restated `[[sealed], [sealed]]`.

Case: a `B1_test` pooled mean of `[sealed]` is IN BAND under the live band, but OUT under the adopted band. The verdict string is not deterministic as written.

Fix one line: “Age-run band verdicts always read the live band in `targets.yaml`; adopted bands are used only for the adoption view, not age-run verdicts” (or state the opposite explicitly).

### 2. Age-run outputs can reach held-item decisions
Property [sealed] `IL1_d1` and `N2_bottom` are both HELD in section 4, and both are age-run targets in `age_runs.py` `AGE_SPEC`. The counted run produces their age-run values. Nothing freezes the held decisions before those values exist, and nothing forbids David or the review from reading them when deciding whether to accept the held items.

Evidence: draft section 6 says no calibration or tuning is re-read, but does not quarantine age-run values from the HELD decisions. A decision such as “accept IL1_d1’s on-age study” could be made after cycle 1 prints its fit row.

Fix one line: “All HELD items are decided and logged before seeds 102-106 are run, or held keys are excluded from counted outputs until the decisions are recorded.”

### 3. `KPa_diff` re-sourced band is not adopted by `_band_of`
Property 1. `target_adoption.py` `_band_of` only reads `respecification_staged.clauses` with `id == "size"`:

```python
s = e.get("respecification_staged") or {}
for c in s.get("clauses") or []:
    if c.get("id") == "size" and isinstance(c.get("band"), list):
        return [float(x) for x in c["band"]]
```

In the supplied `targets-extract.yaml`, the `KPa_diff` `respecification_staged` block has `printed`, `harness_owed`, `effective`, and `grades_reconciled`, but no `clauses`. Therefore `_band_of` falls through to `TU._staged_band`, which returns `None` because `KPa_diff` has no age-match and no re-derived band. The draft says `KPa_diff` band changes from `[.20, .45]` to `[0, .11]`; the code cannot make that change.

Fix one line: add `clauses: [{id: size, band: [0, 0.11]}]` under `respecification_staged`, or change `_band_of` to read the printed CI.

### 4. P1 widened bands do not cover the corpora they were computed from
Property 4. Arithmetic is correct, but coverage is not.

- `P1_gain_1101b`: estimate `[sealed]`; stratum half-width `([sealed] - [sealed])/2 = [sealed]`; between-corpus SD `0.01198`; max is `0.01198`; interval `[0.05052, 0.07448]`, rounded outward to `[0.05, 0.075]`. The extract says the XES3G5M primary estimate lies outside.
- `P1_share_1101b`: estimate `[sealed]`; SD `[sealed]`; interval `[[sealed], [sealed]]`, rounded outward to `[0.96, 1.04]`. The extract says XES3G5M primary `0.947` lies outside.

The rule is labelled a between-setting spread but excludes one of the three settings it was computed from.

Fix one line: use at least the observed max deviation or two SDs across corpora if cross-corpus coverage is required.

## MAJOR

### [sealed] TG_routine reliability range is unsupported and applied to the staged band
Property [sealed] Draft section 4 says TG_routine’s live reliability range is `[[sealed], [sealed]]`, a Spearman-Brown projection from off-age undergraduate KR-20s. But the source-side extract for `TG_routine` shows `uncertainty_reliability_range: null`. No derivation or printed source coefficient appears. `target_uncertainty.record` widens whatever band it selects with `R.widened_band`; in staged mode it would apply any such range to the staged band `[-0.33, -0.08]`. That is not defensible as written.

Fix one line: put the reliability range and its derivation in the source record, or set it to `null` for TG_routine.

### 6. Age-run descriptive outputs can reach later tuning
Property 7. `age_runs.py` `DESCRIPTIVE` includes tuned/diagnostic targets such as `G2_share` and `G3_value`. `--jobs` writes model outputs to a directory. After the counted run, a calibration script could read those same JSON files; no technical or process line forbids that.

Fix one line: make the counted age-run output directory read-only for calibration until the next registration, or omit tuned descriptive reads from counted outputs.

## MINOR

### [sealed] P1_share printed interval mismatch
Property [sealed] `P1_share_1101b` `printed:` says `[[sealed], [sealed]]`, but `bands_as_printed.size` says `[[sealed], [sealed]]`. The half-width is unaffected because the between-corpus SD dominates, but the record is inconsistent.

Fix one line: make `bands_as_printed` lower equal `0.989`.

### 8. Seeds named but not reserved
Property 8. `holdout.yaml` shows `first: 102, last: null, state: free`. Draft section 5 names 102-106 but does not reserve them until review passes. Another registration or worker branch could take 102 before the reservation row is committed.

Fix one line: reserve 102-106 immediately, or add a holdout lock preventing any other registration from starting at 102 while this review is open.

## Where properties hold

- **Property 1, model-output read:** `target_adoption.py` as shown reads `targets.yaml` via `R.load()`/`TU`/`TG`, no model output; the `KPa_diff` failure above is an adoption-application failure, not a model-output read.
- **Property 2, held items:** the four held items are justified by their records: `IL1_d1` NO-ON-AGE-ESTIMATE vs ON; `KPa_diff` `harness_owed`; `N2_bottom` and `P4_novice` unresolved `decision_flag`. I see no other item that should clearly be held on the supplied extracts.
- **Property 3, new acceptance clauses:** by the code, the five clauses become firm/soft on adopted bands and `TG.clause_role` would make them acceptance where grade is firm and band adequate; the bands are signed or finite and adequate, subject to the P1 coverage issue above.
- **Property 9, staged funnel line:** the draft’s “as staged” line, `44 -> 40 -> 40 -> 21 -> 15 -> 3 (AT4_r, P1_gain_1101b, P8_pre_post)`, equals `registry-summary.txt`’s staged count.