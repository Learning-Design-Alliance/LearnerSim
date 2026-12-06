# Re-check: OBS_B_RATIO counterfactual reader (Addenda 1b and 1c)

Saved verbatim by the main blocker agent from the same auditor's final message (cloud session
an earlier session, 6 Nov 2026). No arm had been read when this was written or saved.

---

I am the fresh-eyes auditor who wrote `reviews/2026-11-06-obs-bratio-audit.md`, using the same rules as that audit. Both checks were read-only: I committed nothing and opened no arm output.

## First re-check (Addendum 1b, in an earlier commit)

Four of the five required changes, and both of the gate notes, were met:

[sealed] **P8_pre_post_dis is now banded.** It is read on [[sealed], [sealed]] (`obs_bratio_cf.py:35`), which is `score_flight1.P8_BLIND_BAND`.
2. **LC is read on the right key.** The reader uses `LC_rho_cr_mid` with band (0, inf) (`:36`). `LC_rho` is now report-only (`:41`) and is skipped in the targets.yaml sweep (`:173`).
3. **The iAFM rows are in.**
   - `IAFM_theta_below_mastery` (-inf, [sealed]] and `IAFM_delta_positive` [[sealed], inf) are counted (`:37-38`).
   - `IAFM_theta` and `IAFM_delta` are shown against their fit bands (`:39`).
   - All four bands match `targets.STAGED_HELDOUT_1`.
   - `OCC_rt_*` are report-only (`:42`).
   - Leaving out flight 1's null-first step is disclosed. It is acceptable for a paired counterfactual.
4. **NaN handling.** A NaN, missing or boolean value counts as "not read", never as a flip (`:99-103`, `:132-134`, `:177`).
5. **The gate.**
   - It reads the audit, the re-check and the blind choice from HEAD (`:45-47`).
   - It needs exactly one verdict line (`:50-52`).
   - After a BLOCKING audit it opens only once a committed non-BLOCKING re-check exists (`:68-74`).
6. **The integrity check.** It now reports whether a mismatch with the stored f1occ outputs is confined to the `IAFM_*` keys (`:92-96`).
7. **Code state.**
   - No whole-model `.py` file changed between and.
   - Between and the only change is the HARNESS_IL3Q block in patterns.py. It is off by default and changes no output.

**Gap found.** For the counted rows the reader checked only that at least 4 of 5 seeds were in band. Flight 1's rule (`score.counted_rule` `own()`, pooled; `score.py:487-488`) also requires the 5-seed mean to be in band. A row could therefore read "in" here and "out" in flight 1. This finding was BLOCKING, on the reading rule only.

No regressions were found:
- The verdict order, the signed positive-control test (`:154-155`, `:181`) and the 2 SE "moved" screen are unchanged.
- `obsb085` is paired with the other arms and printed beside them. Only obsb125 decides the verdict.

## Second check (Addendum 1c, on its own branch, at an earlier commit)

- **The gap is closed.** Between and the reader's only change is in `inb` for rule "k4": `int(((a >= band[0]) & (a <= band[1])).sum) >= K and band[0] <= a.mean <= band[1]`. This is exactly `score.counted_rule` `own` with `pooled=True` and k=4, minus the null-first step, which is disclosed. The file parses.
- **Nothing else moved.**
  - `inb` feeds both b0 and ia, so the flips use the corrected rule.
  - Rows read on the mean rule and rows with no band are unaffected.
  - `world.py`, `patterns.py`, `score.py` and `score_flight1.py` are unchanged over the same range.
  - The other whole-model changes in that range are `preflight2.py` and `score_preflight2.py`. Both belong to another workstream and are not read by this reader or by any arm.
- **Addendum 1c** says what the code now does.

## Notes, not blocking

- Targets.yaml rows that flight 1 also counts, other than P8, LC and iAFM, are judged on the 5-seed mean only. Addenda 1b and 1c disclose this.
- The `P12_*` rows are still not read.
- Fixed-form rows share one form across seeds, so their SE leaves out item-sampling variance.
- "Moved" at 2 SE with 4 degrees of freedom, across about 140 rows, is a screen, not a finding.

AUDIT VERDICT: CLEAR WITH NOTES
Bears on: observation-model;
