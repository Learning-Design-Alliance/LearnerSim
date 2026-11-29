# Flight 2: fresh independent review of the order-W roster amendment, prose corrected (PROCESS 46, cross-family) (2026-11-16)

Replaces this file's two earlier rounds: and, the latter on the text before its
prose correction. After the coordinator asked for the prose to be corrected before registration rather than
carried as errata, because a registered amendment is frozen (sections A, B, E, F, G, H, J, K and the header
brought to the state after and to the code check's text points; the ROSTER FILL blocks, the code and every
pinned, guarded and safeguard file unchanged; `python3 flight2_roster_fill.py --check`: CURRENT). This review is of
the corrected text.

Under review: [reviews/2026-11-16-flight2-roster-amendment.md](2026-11-16-flight2-roster-amendment.md) at an earlier commit, **sha256
083c5ede2d7f10212d13f42f5958c88d733687c51b7d7d3258a214fa9eb162a6** (recorded here as requires; computed by the
agent from the file as committed and sent); its code flight2_secondaries.py and flight2_safeguards.py at 655882869,
unchanged; the gate that reads it, flight2_roster.py (G14, frozen at an earlier commit). Measured against Amendment 12
A12.4 (revision 2, adopted by), order W (Q1).

The code check ([reviews/2026-11-16-flight2-roster-amendment-code-check.md](2026-11-16-flight2-roster-amendment-code-check.md)) is kept: it pins code, not this
text, and all eight of its sha256 lines match the files now (checked after the prose correction).

Reviewer: google/gemini-4-argon through shared/llm.py (provider Google; finish stop). A model family other than the
authors' (Claude) and other than the code checker's (OpenAI). It had no part in the work and did not see the authors'
recommendation: no prior, no verdict string, no earlier review's or code check's verdict (each cut from the decision
values and marked [...]). The amendment was sent verbatim; its own header names the first round's outcomes. One call,
seed 0, temperature 0.2, no recheck, the same prompt template as the previous round (rosrecheck/rv_call.py; its question
9 asks whether the text's statements of which rivals are pending, NOT RUN or rostered agree with its tables and code).
Prompt sha256 769f08c36b2cbf7e89dc13f5e339ea007a1a4841a305e9d404ad7cfe31b522a2.
Prior: out/ledger/prior-roster-amend-rereview-1116.json, committed before the edit and the call:
APPROVED .60, APPROVED WITH CONDITIONS .25, NOT APPROVED .15.

Files as sent (sha256):
- ROSTER-AMENDMENT.md (= [reviews/2026-11-16-flight2-roster-amendment.md](2026-11-16-flight2-roster-amendment.md) at an earlier commit): 083c5ede2d7f10212d13f42f5958c88d733687c51b7d7d3258a214fa9eb162a6
- REGISTERED-TEXT.md (A12.4, A12.11 item 7, benchmark DESIGN section 11, verbatim; as in the earlier rounds): 96f3d3cdbc3d98af85901ee79b465f5710829125a7fe02b7c9a0eafa7f281f15
- DECISIONS.md (verbatim values, earlier verdicts cut): 5fb6d58c10d6a9467db72494317c018841da08b40112638a2a7d9f3b1ff915f7
- flight2_secondaries.py: 7efad1fa44f3361cceda09848f012e39a811f4df14f7bc37284b30497166a8f2
- flight2_safeguards.py: 9c0cadde1984b1863b15e3d9950c0d8f145301d13061c07656e33e261e977f56
- flight2_roster.py: c454d047852b56265d103137e54a06158853e027cba8c393b566dd9f6534374d

Usage: 91,528 prompt + 3,153 completion tokens, $0.215.

Bears on: A12.4 items 1-8 and the roster paragraph, Q1 (order W);
G14's review file.

HOLD respected: nothing sealed was opened or listed; no RUN-OPEN, no sign file, no registration.

---

## The model's findings (verbatim)

> Here is the independent cross-family review of `ROSTER-AMENDMENT.md` and its supporting code (`flight2_secondaries.py`, `flight2_safeguards.py`, and `flight2_roster.py`).
>
> ### 1. Roster Scope (A12.4; DESIGN section 11 Option A)
> **Plain assessment:** Acceptable and complete.
> - **All eleven rivals:** `ROSTER-AMENDMENT.md` (Section A) and `flight2_secondaries.py` (`ROSTER_FILL`) roster all eleven rivals (5 deep: AKT, simpleKT, IEKT, DKT, LPKT; 6 non-deep: BKT, PFA, Elo-g, running-proportion and two unpublished comparators, left out) with `ROSTERED` status after.
> - **Records and bars:** Every rival passes F1 at 25% on both half A and bridge06 (with null worlds reading zero) and passes rule 5, with exact file paths, commits, and decision numbers cited in the Section A table.
> - **Rivals without external gates:** Elo-g and running-proportion have `NO GATE DEFINED` under DESIGN 4.1/4.2 and are held to rule 5 and F1 on both corpora per. BKT is documented as `NO EXTERNAL TARGET` by design (with its descriptive `q3c` simulator smoke result cited). PFA's gate is `PASS` on the re-read against the corrected `.761` target. LPKT has `NOT APPLICABLE` for F2 because they decay after the response and do not read the return's own gap. All of these are handled transparently and acceptably.
> - **HawkesKT:** Permanently omitted due to F1-quarter MISS on half A (`-.0481`) and bridge06 (`-.0460`). Section A and Section D explicitly state that because half B opens once, HawkesKT can never be a flight-2 secondary.
>
> ### 2. Predictions (DESIGN section 11; Section B; `PLACEHOLDERS` / `ROSTER_FILL`)
> **Plain assessment:** Acceptable, complete, and scoreable.
> - **Completeness:** For every rostered rival, Section B and `ROSTER_FILL["predictions"]` register all four contrasts (`auc_minus_e3`, `auc_minus_bestlr1000`, `logloss_minus_e3`, `logloss_minus_bestlr1000`) against `E3-A12` and `Best-LR` at `max_iter 1,000`. Each carries a direction (`> 0` or `< 0`), a probability (`.95`, `.85`, `.65`, or `.55`), a size band (unrounded in code, rounded once in prose) or `report-only` (for IEKT due to its A5000 device band of `1.69e-2`), and the described unpaired fold-mean basis on `[half A, bridge06]`.
> - **Retention T and E3 advantage:** Each rival carries its clock status, T sign and band on `U` and `all` rows, the `(no clock)` side (`Best-LR's`), F2 status, and separability at half B's size (691 learners at 2.8 SE). E3's expected in-sample advantage on the KDD pair is registered as `[+.0156, +.0184]` AUC (measure B), alongside the described main-fit AUC ordering. Nothing required by DESIGN section 11 is missing (`placeholders_left()` is empty and `prediction_problems()` returns `[]`).
> - **Report-only T predictions:** Having the five deep rivals' T predictions be `report-only` (because no deep separability job kind was built)  is acceptable. DESIGN section 11 explicitly specifies that a T prediction is registered as discriminating *only if* separated at 2.8 SE (otherwise `report-only`), and treating an unrun F2 floor conservatively as `NOT READ (gap floor)` fails closed without fabricating a prediction.
> - **Contrast rule:** The deterministic rule ("the sign both corpora share, else half A's, at p .55") is a clean, pre-specified, algorithmic way to map spent-data descriptions to out-of-sample predictions before half B opens.
>
> ### 3. A12.4 Item 2 as a Separate Write-Once Manifest
> **Plain assessment:** Acceptable.
> - Reading "a secondary section in flight 2's write-once manifest" as a separate write-once file (`out/sealed/flight2-secondary-rivals/MANIFEST.json`) was necessary so `flight2.G6_FILES` would not be modified and void the G6 v2 runs.
> - The code in `flight2_secondaries.py` enforces every guarantee a section inside the primary manifest would have provided: `write_manifest()` creates the file exclusively (`open(..., "x")`), checks `ever_committed(MANIFEST)` across all git refs so it cannot be deleted and rewritten, verifies fit-time prediction hashes and uniform per-rival code pins across all 5 folds, commits the manifest alone to git, and is required by both `read_open_condition()` and `secondary_read_order()`.
>
> ### 4. Scheduled Read and the NOT RUN Rule (A12.4 Item 5; Section E)
> **Plain assessment:** Acceptable and properly enforced across all functions.
> - Tracing the execution path:
>   - `run_open_time()` reads the commit timestamp of the initial commit of `out/flight2-integrity/load.json`, and `read_deadline()` adds `SCHEDULED_READ_DAYS` (7 days).
>   - `read_open_condition()` opens half B for the primary as soon as `manifest_valid()` holds *or* `time.time() >= dl`. Thus, the primary never waits past 7 days.
>   - `late_refusal()` refuses if `MANIFEST` exists or was ever committed, if `RESULT_PRIMARY` exists or was ever committed, if there is no committed RUN-OPEN record, or if `time.time() >= dl`.
>   - `train_local()` and `train_rented()` call `_preflight()` (which checks `late_refusal()`) before claiming a job exclusively via `_claim()`, and call `_finish()` at completion, which re-checks `late_refusal()` and downgrades any fold finishing after the deadline (or after the manifest/primary result) from `DONE` to `NOT RUN`. `_fold_entry()` also checks `ended_epoch > dl` when building/verifying the manifest.
>   - `write_manifest()` checks `late_refusal()`, so it cannot be written after the deadline or once `RESULT_PRIMARY` exists.
>   - `read_open_secondaries()` checks that `RESULT_PRIMARY` is committed and non-empty, and calls `secondary_read_order()`, which verifies via git history that `MANIFEST` has exactly one commit, that its commit timestamp is `<= dl`, and that its commit is a strict ancestor (`merge-base --is-ancestor`) of `RESULT_PRIMARY`'s first-add commit.
> - Therefore, the primary never waits past the scheduled read, any rival not finished by then is `NOT RUN`, and no rival trained or recorded later can ever be scored ("no third order").
>
> ### 5. in Flight and A12.4 Item 7 (Section F)
> **Plain assessment:** Acceptable; no half-B per-row output or parameter can reach git.
> - banned keeping per-row predictions from spent-data benchmark pods, whereas A12.4 items 2–3 require per-row half-B predictions to be hashed into the manifest and verified at read-open. Section F resolves this cleanly: on rented pods, `remote_fit` AES-GCM seals the prediction file (`preds-<rival>.npz.sealed`) under the per-job key and unlinks all plaintext half-B inputs and predictions before the pod returns (and `sg4_destroy` / `verify_flight_record` confirm pod destruction).
> - Locally, predictions live only under `out/sealed/flight2-secondary-rivals/rows/`. `rows_out_of_git()` verifies via `git check-ignore` and `git ls-files --cached` that `rows/` is git-ignored and nothing inside it is tracked or staged; `_rows_guard()` enforces this before training, manifest writing, and secondary reading.
>
> ### 6. The Scoring Code (`score_rival`, `score_rivals`, `read_open_secondaries`)
> **Plain assessment:** Acceptable, complete, and pinned before half B opens.
> - `score_rival()` pairs each rival with `E3-A12` (`cur`) and `Best-LR` on the exact finite test rows of that rival (`rows = np.isfinite(p)`), computes AUC and log-loss contrasts on `U` and `all` rows with 200-draw learner-level bootstrap CIs (`_learner_ci`, seed 3), scores the direction on `all` rows and checks the unrounded size band, applies IEKT's `2 * IEKT_BAND` device-sensitivity label, and evaluates `retention_on` on `ctx_judged` for `U` and `all` rows (scoring sign, band, no-clock side, or absorbed share, and marking `scored: False` when `separability != "discriminating"`).
> - `score_rivals()` formats all statuses (`NOT RUN`, `NOT READ (error: <type>)`, `NOT READ (integrity)`) outside the primary verdict, tiers, and suffixes (item 6), and writes only aggregates to `out/flight2-secondaries-RESULT.json`.
> - Because the scoring code lives in `flight2_secondaries.py`—which is the file named on the `Read-open condition:` and `Read-open condition self-test:` lines—G14 verifies its `sha256` against the amendment's code check at every `run_open` and `read_open`.
>
> ### 7. The Three Changes Required by (Section I)
> **Plain assessment:** All three are acceptable and preserve the meaning of a gate pass.
> - **(a) read-open hook and separate manifest:** `flight2.read_open` calls `flight2_roster.read_open_condition` last, running the pinned condition in an isolated mount/PID/net namespace (`unshare` + `setpriv` drop to `uid 65534` with empty capability sets and `no_new_privs`, masking all sealed/per-row/scratch/raw-export paths and reducing return strings to AST string literals), and then re-runs `run_open`. It can only add a refusal, never remove one.
> - **(b) re-add reading of "first added":** Cutting `first_version_unchanged` and `flight2_g6prior._one` at the latest `git log --diff-filter=A` incarnation allows a superseded gate record that was removed and re-run to be judged on its new incarnation, provided it has a fresh prior committed before the re-add and a fresh David decision naming the new commit. This does not weaken what a G6 or G7 pass means, and as noted in Section I, no gate record is removed or re-added before RUN-OPEN.
> - **(c) G14's strict/scratch-root split (`flight2_roster.py:roster_ok`):** `strict` defaults to `Path(root).resolve() == REPO`. On the repository of record, `strict` is always `True`, enforcing `COND_SELFTEST_LINE`, production-branch coverage, and `review_conditions`. Relaxing those checks only when `root != REPO` (for `flight2.py`'s legacy scratch self-test fixtures in `G6_FILES`) cannot weaken any real flight check on the repository of record.
>
> ### 8. Known Limits (Section J)
> **Plain assessment:** Acceptable as stated.
> - The four limits—(1) per-file key in the command over the already-sealed transport and under `$FLIGHT2_SCRATCH`, (2) G14 planting failures in top-level `seal_file`/`open_file` rather than `bench_rent.Remote` methods so `bench_rent.py` stays untouched, (3) `flight_frame` wiring only exercisable on half B at read-open while its logic is tested in `scoring_selftest`, and (4) the Amendment 13 residual risk that `condition_selftest` runs unisolated in G14's process at `run_open`—are accurately stated.
> - Because `flight2_secondaries.py` is our own short, inspected module pinned by `sha256` in the code check and verified by G14 before execution, relying on the code check and hash pin rather than kernel isolation during the self-test call is completely reasonable.
>
> ### 9. Internal Consistency and Final Checks
> **Plain assessment:** Internally consistent and current.
> - Prose, generated tables (Sections A and B), and `ROSTER_FILL` in `flight2_secondaries.py` agree completely on the post-state (all 11 rivals `ROSTERED`, no placeholders remaining, log-loss and 5-fold DKT corrections applied, LPKT F2 `NOT APPLICABLE`).
> - Safeguard lines in Section L match `flight2_safeguards.py` and `flight2_roster.py` expectations, and template lines in Sections C and D are properly indented so G14's line parser ignores them.
> - I found no blocking, major, or minor defects. Nothing should stop registration before half B opens.
>
> REVIEW: NO BLOCKING

---

## Adjudication against the code (the reviewing agent's own reading)

The model found no defect at any level and ended "REVIEW: NO BLOCKING". Its readings of points 1-8 agree with the
previous round's and with the code check's adjudication, which this agent checked against
flight2_secondaries.py at 655882869 then; the code has not changed since. On point 9 the agent re-read the corrected
text against the tables and the code:

- The stale prose is gone: no section calls a rival pending; section A states all eleven ROSTERED; section B states the deep rivals' T report-only; section H's row and section K describe the state
  after (section K's G14 figures are the agent's run recorded in the code check file).
- The code check's text points are each stated where they belong, as limits where the code refuses or labels more
  than the old text said: section B (report-only T words descriptive; the 200-draw, seed-3 bootstrap is the
  contrasts' own, the T intervals the scorer's retention reading), section E (no secondary result file if the
  manifest misses the read time), section F (integrity's rows/ check made by its caller), section G (a refused stage,
  or a failure between claim and record, reads NOT RUN, not ERROR), section J (the condition reads the committed
  secondary manifest, the RUN-OPEN record and git, and no per-row or half-B data).
- Each statement matches the code: score_rival (l.1371-1429), write_manifest and read_open_secondaries (l.1277-1305,
  l.1531-1558), read_open_secondaries' _rows_guard before integrity (l.1541), bench_rent.Refused a SystemExit
  (bench_rent.py l.110) against train_rented's `except Exception` (l.1189), read_open_condition and its helpers
  (l.864-914).

One small precision on the model's point 5: remote_fit unlinks the plaintext half-B rows in a `finally` and the
plaintext predictions after sealing on its normal path; on an exception between those, plaintext can remain on the pod
until destroy, the limit the code check recorded (its finding 3). This changes nothing the amendment states.

Nothing found leaves A12.4, order W, unmet, and no condition is needed.
G14 strict at the repository root (flight2_roster.roster_ok, scratch registration line naming this amendment, this
review file and the code check of record copied into a scratch folder, repository files' committed state from git):
on the corrected amendment as committed it refuses only with "2026-11-16-flight2-roster-amendment.md does not carry
exactly one line 'Roster amendment: REGISTERED'" (7 s); on a scratch copy with that line appended it opens (45 s), all
six self-tests passing and all 14 planted failures reached and detected.

**Prior against outcome.** Prior APPROVED .60, APPROVED WITH CONDITIONS .25, NOT APPROVED .15; outcome APPROVED.

Verdict: APPROVED
