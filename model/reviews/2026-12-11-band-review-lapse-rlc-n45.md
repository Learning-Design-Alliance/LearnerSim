# Band review: LAPSE-RLC refitted at N = 45 (D0075's note of 11 Dec 2026)

Written 11 Dec 2026 for the pull request that sets `LAPSE_RLC` in `model/claim_reader.py` to the N = 45 fit. It changes
the constants of the 1.2.0 default claim reader, a reported output, so it is reviewed as a change that could move a
target or band. **No band, target, plant, reference or fast-tier check is set or changed, and no target moves.**

## The change

| constant | before | after |
|---|---|---|
| `N` | 1 | 45 |
| `theta` (one, nb2, NEW, OLD, LI, CI, lnu, lnn) | -2.626, 1.395, .015, .312, -.894, 6.398, -.544, -.274 | -2.624, 1.362, .009, -.610, -.887, 6.266, -.300, -.252 |
| `sigma` | .566 | .561 |

`checks/claim-reader-parity.json` (the design columns and masses the test compares against) is regenerated from the
reference implementation at the new fit; its E3 digest is unchanged.

Why: the fit D0075 adopted chose N from one cold start per N, and at N = 15, 45, 60 and 90 those fits had stopped
before converging. Refitted from several starts with a convergence check, the same registered rule (largest training
likelihood) picks N = 45. The maintainer decided to ship it (11 Dec: "Go with N = 45").

## What the review checked

1. **No guarded file changes.** `python3 tools/check_band_review.py --base origin/dev`: 0 guarded changes. The diff
   touches `model/claim_reader.py` (constants and docstring), `checks/claim-reader-parity.json`, the decision note,
   the changelog and this review.
2. **Nothing a target reads moves.** `claim_reader` is imported only by `checks/test_claim_reader.py` and
   `checks/test_spec_properties.py`; no simulator module, scorer, target registry, fast-tier statistic or reference
   imports it (searched every `.py`, `.yaml`, `.yml` and `.json` file), as D0075 recorded. So no target value, band or
   fast-tier output can change, and none was re-read. The fast tier's reference is untouched.
3. **What does move: LAPSE-RLC's claims, and only on cells with a taught neighbour.** Where a component has no taught
   neighbour the reader keeps E3's decision byte for byte (NB0), and `reader="e3"` is byte-identical (DEFAULT, digest
   unchanged). On the constructed cohort of `checks/test_claim_reader.py`, 182 of 1,020 taught-neighbour cells are
   issued at N = 45. On the simulated worlds the reader was read on (the research programme study
   claim-lapse-recency; re-computed, not a new reading), it holds P4 at tolerance .05 on every registered set, with
   343 first-crossing claims with a taught neighbour against 392 at N = 1: the claim's calibration standard holds
   and its coverage narrows slightly (NBCOV .009 against .011). P4 is the reader's standard; it is not a band in this
   repository.
4. **The specification is unaffected.** `ClaimReader.lean` holds every constant as a symbol; the only hypothesis on N
   is `0 ≤ N` (`taught_reference`), which 45 meets, and the sign theorems are conditional on each coefficient's sign,
   so OLD's sign change (+.31 to -.61) changes which of `eta_raise_pos` and `eta_raise_neg` applies to OLD, not
   whether either holds. `test_claim_lapse_mass` reads the signs from `LAPSE_RLC`. `tools/check_spec_drift.py
   --show` passes with `SPEC.json` unchanged (no specified function's code changed).

Result: no target or band moves; nothing outside tolerance. Checks run: `checks/test_claim_reader.py` (all PASS),
`model/claim_reader.py --self-test`, `checks/test_spec_properties.py`, `tools/check_spec_drift.py --show`,
`tools/check_band_review.py`.
