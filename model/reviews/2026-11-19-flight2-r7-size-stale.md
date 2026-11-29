# Flight 2: R7 read NOT READ (size) from a stale half-B size record (2026-11-19)

A diagnosis after the read. Flight 2's reading (`out/flight2-RESULT.json`) is final and is not changed here.
Nothing was re-run. Every number below comes from committed records and the registered functions in the pinned
`flight2_rivals.py`. Section 2 is a **post-hoc reading, not a result**.

## The chain, confirmed from the code

1. `score_flight2.py:1062` calls `FR.size_status(committed=F2.committed, at_code=F2.at_code)`.
2. `flight2_rivals.size_status` reads two records, `out/flight2-rival-floors.json` (half A) and
   `out/flight2-rival-size-B.json` (half B). It drops a record when `flight2.at_code(fp, ("…/flight2_rivals.py",))`
   fails, which happens when the record's `code_sha256` for that one file differs from the file's hash now.
3. The half-A floor record was re-run at Amendment 9 (run 2026-11-08T21:08Z, committed in an earlier commit), so its hash is
   the same as the pinned file. It passes, which is why the result carries `cap_T_halfA`.
4. The half-B record was written once, at 2026-11-08T11:16Z. Its hash for `flight2_rivals.py` is,
   the same blob as 's parent. Amendment 9 (22:08Z) changed the file to, which is the
   hash pinned in [`reviews/2026-11-18-flight2-code-check.md`](2026-11-18-flight2-code-check.md). The record is dropped, so `cap_T_halfB` and
   `converged_halfB` are None.
5. `size_reading` returns `(None, "size")` when either convergence flag is None, so the string is `R7: NOT READ (size)`.
   R4 goes through the same path and gets the same string. It would read that anyway (point 2 below).
6. `size_B()` refuses to run when the record exists (`refused: … exists`), so Amendment 9 could not refresh it. Its
   commit message says "Decomposition and rival floors reproduce at the new pins". The half-B size record is not
   mentioned.

**Correction to the brief.** R6 is not affected. Amendment 9 moved R6 to UNTESTED (`SIZE_IDS = ("R4", "R7")`), so the
reading does not consult R6's size numbers and has no R6 readout. Only R7's string, and through it the suffix, lost
something.

## 1. Did anything the size route computes change between and the pins?

**No.**

- **`flight2_rivals.py`, →.** This change is the only one between and. On the
  size route it changes the `SIZE_IDS` tuple (R6 removed), `read_size`'s output string and `design_determination`
  flag, the suffix head, the grammars and the self-test. None of these functions changed: `structure_inputs`,
  `inputs`, `plant`, `fit_world_iter`, `_fit_job`, `plain_T`, `side_contrast`, `cell_stat`, `boot_mean`, `size_B`.
  The constants are also unchanged: `SEEDS` (keyed on `ALL_IDS`), `SIZE_CAP` 3, `SIZE_MAX_ITER` 5,000, `REF_DEFICIT`
  -.075 and `SIZE_FRACTION` 1/3. R4's and R7's worlds, seeds and fits are therefore the same.
- **The other files.** The record's 33 hashes differ from the pins in seven files: `flight2_rivals`, `flight2`,
  `score_flight2`, `flight2_secondary`, `flight2_decomp`, `estimator` and `preflight2`. The size route's value path
  loads eight repo modules. That list was checked by importing them and running `flight2_floor.libs()`:
  `flight2_rivals`, `flight2_floor`, `reflight_floor_v3_longbins`, `reflight_floor_v3_rehearsal`, `flight1_bridge06`,
  `kt_check`, `flight2_secondary` and `shared/paths`. Six of the eight have the same hash in the record and the pins;
  the other two are `flight2_rivals` (above) and `flight2_secondary`. `flight2_secondary` changed only its grammar strings (..HEAD), and `inputs` uses it only for
  `A["mastered"]`, which `plain_T` never reads. `flight2.py` is used only for `pins()` and `code_hashes()`.
  `estimator` is imported inside `flight1_bridge06.obs_from`/`run_e3`, which the size route never calls. Nothing
  imports `score_flight2`, `flight2_decomp` or `preflight2` on this route.
- **Empirical check.** The same route on half A gives identical output at three versions of the file. Records
  and give the same results to the last bit, with the
  same lbfgs iterations per fold:
  - R4: -0.07250874186879318, iterations [2212, 1991, 1780, 1977, 1979];
  - R7: -0.0033031305847411037, iterations [2347, 2238, 2183, 2571, 2343].

  This includes the record's code version and the pinned version.

So the half-B record's values are what the pinned code would compute. This is checked for the repo code. The library
versions are not hashed, and the half-B structure cache is not on this machine.

## 2. What the strings would have been (POST HOC, not a result)

These come from the registered `read_size`, `size_reading`, `size_word` and `rival_suffix`, with the clock sentinel as
the result records it (pass; weekday share .992, school-hours share .839) and the limit .025:

| rival | cap T half A (floor record, at code) | cap T half B (size-B record, stale hash) | converged | post-hoc string |
|---|---|---|---|---|
| R4 | -0.0725 | -0.0651 | yes, yes | `R4: NOT READ (size)` (beyond .025 on both halves; same as the reading) |
| R7 | -0.0033 | -0.0098 | yes, yes | `R7: EXCLUDED BY SIZE (Monday main effect), cap T half A -0.003, half B -0.010` |

- Under these rules, the rivals not excluded would have been R1 and R4, not R1, R4 and R7. The suffix would have read
  ` (RIVALS NOT EXCLUDED AS THE WHOLE DROP: R1, R4; UNTESTED: R2, R3, R6, R8, R9, R10, R11)`, which matches `SFX_RIV`.
  `forgetting_wording_allowed` would still have been false (R1, R4). The verdict word does not depend on the rivals,
  and it stays `PASS` / `RETENTION PASSED`.
- `r7_share_of_best_lr_T` (report only) would have been -0.00985 / -0.06286 = **0.157**, using half B's Best-LR T(U)
  from the result.
- This matches the registration. A9.2 (`reviews/2026-11-17-flight2-registration.md`) disclosed R7 at -.0098, "inside
  .025: EXCLUDED BY SIZE", as a design determination settled before RUN-OPEN. The read did not print what the
  registration said it would.
- R6, under the pre-Amendment-9 rule, for reference only: half A -0.0061 and half B -0.0084.
  That would have given `R6: EXCLUDED BY SIZE, cap T half A -0.006, half B -0.008`. Amendment 9 withdrew this reading
  because the exclusion was built in.

## 3. Re-run at the read's code

**Not needed, and not done.** Point 1 shows that the size route did not change. A re-run would be allowed, because the
half-B route reads no real outcome:

- `structure_inputs("B")` builds the frame with `flight2_floor.structure_frame`, which calls `guard_cache`. That
  refuses any cache holding `cfa`, `inc`, `hints` or `correct`, and any cache whose load record is not from the eight
  guarded fields.
- `plant()` draws y from `reflight_floor_v3_rehearsal.truth` plus the rival's term.
- Best-LR is fitted on that planted y, and `plain_T` reads only the planted residual.

On the half-A precedent, a re-run would be expected to reproduce -0.009848093418943911 exactly. If one is wanted as
confirmation, it needs three things first:

1. Rebuild half B's structure cache (absent here).
2. Commit a prior: "pass if R7's cap T equals the record's to 1e-12 and every fold converges".
3. Write the output to a new file, never over `flight2-rival-size-B.json`.

## 4. Why no gate caught it, and a proposed check

No gate checks the rival records before the read. G1 to G14 cover pins, H0, G4, the full-path rehearsal (G5), the null
rules and the floors of record. `FR.size_status`, `FR.floor_status`, `FD.floor_status` and `BP.floor_status` are first
consulted inside `--read`. There, a stale record fails closed, and the failure looks the same as a real outcome.

Four weaknesses combined:

- **Hash scope.** The `at_code` hash covers the whole of one file. A docstring or tuple edit therefore drops a record
  whose computation did not change. The check is also too narrow, because it does not cover `flight2_floor` or
  `kt_check` (G2 m4).
- **The reason is lost.** `size_status` returns no reason (`floor_status` returns one; the result has a
  `floor_basis` and no size basis). The staleness also becomes the same word, `size`, as "beyond the limit".
- **The record is write-once.** `size_B` refuses to overwrite its record, and no route exists for a new version, so
  any pinned edit to `flight2_rivals.py` stranded it.
- **G5 checked only the form.** The full-path rehearsal (2026-11-19T00:13Z, at the pinned code) checks that strings
  are well formed. `R7: NOT READ (size)` is well formed.

**The gate that should have caught it is G5.** It ran the scorer at the pinned code hours before the read and would
have printed R7 NOT READ (size). That differs from the registration's A9.2 design determination.

**Proposed check (for future flights; not an edit to pinned code):**

1. A pre-read gate. For every record the scorer will consult through `at_code`, it prints the at-code status. It fails
   when a record is stale, unless an amendment names the record as intentionally not read.
2. A comparison in the full-path rehearsal. Every readout the registration fixes before RUN-OPEN (the design
   determinations, `design_determination: true`) must print the registered string. A rehearsal NOT READ where the
   registration says EXCLUDED fails the gate.
3. In the next scorer, record-status functions return a reason, and a stale record gets its own word
   (`NOT READ (stale record)`), distinct from `size`.
4. Write-once records get a versioned re-run route: a new prior, a new file, and the old file kept. A code change then
   leaves a way to refresh the record. It also helps to hash the module closure that produced the record (as
   `flight2.closure()` does), so a change outside that closure does not invalidate it.
