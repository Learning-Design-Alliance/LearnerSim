# Flight 2: fresh independent readiness review before the hold is lifted (PROCESS 46) (2026-11-16)

Reviewer: a fresh Claude agent with no part in flight 2's registration, amendments, code, gate runs or decisions
(slug f2ready). Prior first: out/ledger/prior-f2-readiness-review-1116.json, committed alone at an earlier commit before any
detailed reading or model call. Read: the registration DRAFT s8 and A1.1, A3.4; the review of record
(reviews/2026-11-07-flight2-registration-review.md) and its conditions; Amendment 12 revision 2 (A12.1, A12.9-A12.15);
the Q5 whole-registration review's conditions; the roster amendment's final text
(reviews/2026-11-16-flight2-roster-amendment.md); the gate records in out/ (flight2-*.json, the G5 record of
); decisions -(all flight-2 entries, plus for G10); and the gate code in flight2.py
(run_open, g6_ok, g6_accepted_ok, g7_ok, first_version_unchanged, pins, find_one) and flight2_roster.roster_ok. Not read:
other agents' outputs from today, anything sealed.

Second reading (cross-family): google/gemini-4-argon through shared/llm.py; served model not named by the router
(None); provider Google. A model family other than the reviewer's (Claude) and other than the work's authors' (Claude);
no part in the work; sent the gate rules, records, decision values, registered text and two code excerpts, and no
prior, verdict string or conclusion of this reviewer.
- Call 1: prompt sha256 a956c17814af2b0037b736fc2b55e3110a81c31e4ce2bba87e8d6090f0efc5fd; cost $0.186; finish
  reason length (cut off inside its section 5).
- Call 2 (recheck of the cut-off section 5, and of one finding with one added record): prompt sha256
  6efad340f8455c2def639b7ac30e99b7a34774702e5eb0a0cd591ae66040fa31; cost $0.100; finish reason stop.

Files sent (sha256; built in the working copy from the repository at HEAD):
sha256 GATE-RULES.txt 1b1ce3c094dcb19b0680489d5dc5375424fcafd196146e1b2b41aaf27fb99c89 (flight2.py docstring, G1-G14, READ-OPEN)
sha256 RECORDS.txt 5ed8a8909c9f84e422b139167133902fbc320b605557f48f63956c48fe44c676 (each record's verdict and add/last commits; the gate functions' return values)
sha256 DECISIONS.ndjson bea609f5cf7e79c91220d58332dae0b3539759e43f71c30613f7eeca6bac03a9 (26 decisions' id, date, decided_by, subject, value, evidence)
sha256 REGISTERED-TEXT.md 081b96a7d1b6755205db73c04703b18a0e867ccfb2bfc58b6b00437bb2a282b1 (s8, A1.1, A3.4, the review of record's conditions, A12.1, A12.9-A12.11, A12.13-A12.15, Q5's conditions)
sha256 ROSTER-AMENDMENT.md 1e22ad153aee17853c79aff191cec48488b37c5a7e01959a849be6293b26c2e1 (the final text, unchanged)
sha256 CODE-first_version_unchanged.py 427dbc894d6183338c0d8c158f6f4a61c776683aa278ab5f7ff03d01f5a9266c (flight2.py lines 591-630)
sha256 CODE-roster_ok.py 4465a2b9c0fe88785d859a147d4a674fe7c5e9638c54751e6864608612be8248 (flight2_roster.py lines 384-470)

Gate functions run read-only (nice 19, one core) at HEAD, each with a test registration text carrying
`G7 assist17 accepted: ` and `G6 assist17 accepted: `; nothing was written, RUN-OPEN was not called:
G2 False (the 7 Nov code check pins no hash for flight2_e3worlds.py, flight2_roster.py, flight2_a12_recovery.py,
diag/g6_slopes_offset.py); G3, G4, G5, G8, G9, G10 True at the current code; G6 True with (False with no line,
False with: "does not name the record's in an earlier commit"); G7 True with (False with no line). G1 and G14
cannot be evaluated: no registration of record; the roster amendment is not registered.

---

## The second reading (google/gemini-4-argon), verbatim

### Call 1

### 1. Gate States (G1–G14) and All Recorded Gate Failures

#### Current Gate States at `HEAD `

* **G1 — FAIL not accepted:** `RECORDS.txt` shows `Files matching reviews/*-flight2-registration.md (non-DRAFT): none`. Although `reviews/2026-11-07-flight2-registration-review.md` exists (`Verdict: APPROVED WITH CONDITIONS, Conditions: 5; review in an earlier commit`), no non-DRAFT registration of record exists yet because HOLD forbids writing the `Review conditions met:` line, the open line, and `out/flight2-sh1-model-sign.json` (`DECISIONS.ndjson` `ROSTER-AMENDMENT.md` section D).
* **G2 — FAIL not accepted:** `RECORDS.txt` evaluates `G2 pins -> False | the code check pins no hash for [flight2_e3worlds.py, flight2_roster.py, flight2_a12_recovery.py, diag/g6_slopes_offset.py] (code check of record: reviews/2026-11-07-flight2-code-check.md, last pinned at Amendment 11)`. In addition, `estimator.py`, `preflight2.py`, `flight2.py`, and `score_flight2.py` changed in Amendment 12 (`REGISTERED-TEXT.md` A12.13, A12.15; `DECISIONS.ndjson`).
* **G3 — PASS:** `out/flight2-h0.json` has `verdict: H0: PASS` (last change `2026-11-08`), and `RECORDS.txt` evaluates `G3 -> True | H0: PASS at the current code`.
* **G4 — PASS:** `out/flight2-g4-rehearsal.json` has `verdict: G4 REHEARSAL: PASS` (last change `2026-11-08`), and `RECORDS.txt` evaluates `G4 -> True | G4 REHEARSAL: PASS at the current code`.
* **G5 — PASS:** `out/flight2-fullpath-rehearsal.json` has `verdict: FULL-PATH REHEARSAL: PASS` (re-run and committed at `2026-11-16`, `DECISIONS.ndjson`), and `RECORDS.txt` evaluates `G5 -> True | FULL-PATH REHEARSAL: PASS at the current code`.
* **G6 — FAIL accepted by a named `human:david` decision** *(conditional on the registration of record carrying `G6 assist17 accepted: `; currently `False` without that registration line)*:
  * Half A v2 (`out/flight2-e3null-rehearsal-v2-A.json`, commit `2026-11-15`) reads `E3 NULL RULE V2: PASS`.
  * `bridge06` v2 (`out/flight2-e3null-rehearsal-v2-bridge06.json`, commit `2026-11-15`) reads `E3 NULL RULE V2: PASS`.
  * `assist17` v2 (`out/flight2-e3null-rehearsal-v2-assist17.json`, commit `2026-11-15`) reads `E3 NULL RULE V2: FAIL: slopes paired`.
  * In `DECISIONS.ndjson` (`decided_by: "human:david"`, `date: "2026-11-15"`) accepts `out/flight2-e3null-rehearsal-v2-assist17.json` at commit an earlier commit. `RECORDS.txt` confirms: `G6 with no accepted line -> False` and `G6 with 'G6 assist17 accepted: ' -> True`.
* **G7 — FAIL accepted by a named `human:david` decision** *(conditional on the registration of record carrying `G7 assist17 accepted: `; currently `False` without that registration line)*:
  * `out/flight2-blr-assist17-rehearsal.json` (committed `2026-11-09`) has `verdict: Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family`.
  * Accepted under `GATE-RULES.txt` G7 / `REGISTERED-TEXT.md` A12.1 by (`decided_by: "human:david"`, `date: "2026-11-09"`). `RECORDS.txt` confirms: `G7 with no accepted line -> False` and `G7 with 'G7 assist17 accepted: ' -> True | prior prior-flight2-blr-assist17-1107.json committed before; at the current code`.
* **G8 — PASS:** `RECORDS.txt` evaluates `G8 -> True | the eight simulator nulls' spreads committed (a DEPENDS never blocks)` (`GATE-RULES.txt` G8).
* **G9 — PASS:** `out/flight2-floor.json` (committed `2026-11-09`) has `verdict: Retention floor: PASS at an earlier commit`, and `RECORDS.txt` evaluates `G9 -> True | Retention floor: PASS at an earlier commit (at the current code)`.
* **G10 — PASS:** `RECORDS.txt` evaluates `G10 -> True | flight.yaml's computed block reads flight 2 CAN FLY` (also backed by scope decision and launch authorisation both `decided_by: "human:david"`).
* **G11 (RUN-OPEN) — not yet possible:** Requires G1–G10 and G14 to hold, the non-DRAFT registration of record with `Half B may be opened: yes`, and David lifting hold (`GATE-RULES.txt` G11; `DECISIONS.ndjson`).
* **G12 (READ-OPEN) — not yet possible:** Requires RUN-OPEN (`G11`), the write-once manifest `out/sealed/flight2/MANIFEST.json`, all in-flight job integrity records committed at pinned hashes, and `flight2_roster.read_open_condition` holding (secondary manifest `out/sealed/flight2-secondary-rivals/MANIFEST.json` present or 7 days elapsed since RUN-OPEN commit; `GATE-RULES.txt` READ-OPEN, `ROSTER-AMENDMENT.md` sections B.3–B.4).
* **G13 (Run once & empty-placeholder commit note) — not yet possible:** Post-open execution/scoring step (`REGISTERED-TEXT.md` s8 G13).
* **G14 — FAIL not accepted:** `ROSTER-AMENDMENT.md` has `Status: FINAL TEXT FOR REVIEW, not registered`, lacks the line `Roster amendment: REGISTERED`, its review (`reviews/2026-11-16-flight2-roster-amendment-review.md`) and code check (`reviews/2026-11-16-flight2-roster-amendment-code-check.md`) are `not yet written` (`RECORDS.txt`), and no registration of record names it (`CODE-roster_ok.py`).

---

#### Every Gate Failure in the Records (Including Superseded Versions)

1. **`out/flight2-e3null-rehearsal-A.json`** (commit `2026-11-09`) — `verdict: E3 NULL RULE: FAIL: invalid E3 null fit` (G6 v1 on half A).
   * **Classification: (a) Superseded by a registered rule change.** Amendment 12 (`A12.2 (e)`, `A12.3`) replaced E3's calibration (`s30h1 + h1 + g2`) and replaced the 20-world v1 rule with the 35-world v2 rule (`out/flight2-e3null-rehearsal-v2-A.json`, which reads `E3 NULL RULE V2: PASS` at an earlier commit and an earlier commit), keeping the v1 file unchanged alongside it (`GATE-RULES.txt` G6, `REGISTERED-TEXT.md` A12.15).
2. **`out/flight2-e3null-rehearsal-bridge06.json`** (commit `2026-11-10`) — `verdict: E3 NULL RULE: FAIL: N-calibration all rows, N-calibration U, family all rows` (G6 v1 on `bridge06`).
   * **Classification: (a) Superseded by a registered rule change.** Superseded by Amendment 12's v2 rule and E3 change, under which `out/flight2-e3null-rehearsal-v2-bridge06.json` reads `E3 NULL RULE V2: PASS` (at an earlier commit and an earlier commit).
3. **`out/flight2-e3null-rehearsal-assist17.json`** (commit `2026-11-10`) — `verdict: E3 NULL RULE: FAIL: family all rows` (G6 v1 on `assist17`).
   * **Classification: (a) Superseded by a registered rule change.** Superseded by Amendment 12's v2 rule and `out/flight2-e3null-rehearsal-v2-assist17.json`. (Even under v2 Q2 was made before the v2 record existed and is explicitly barred by `GATE-RULES.txt` G6: `"a decision made before the record does not count, Q2 among them"`.)
4. **`out/flight2-e3null-rehearsal-v2-assist17.json` (first v2 incarnation, commit `2026-11-14`)** — `verdict: E3 NULL RULE V2: FAIL: slopes paired` (`-.0033 [-.0062, -.0003]`, `DECISIONS.ndjson`).
   * **Classification: (c) Neither.** It was not superseded by a rule change (it was voided when `G6_FILES` were modified to fix/ code-check defects and was deleted/re-added in git history), and although David accepted it in (`decided_by: "human:david"`), the gate code **refuses** now because `first_version_unchanged` checks only the latest re-add (an earlier commit): `RECORDS.txt` explicitly shows `G6 with 'G6 assist17 accepted: ' -> False | decision does not name the record's in an earlier commit`.
5. **`out/flight2-e3null-rehearsal-v2-assist17.json` (current v2 incarnation, commit `2026-11-15`)** — `verdict: E3 NULL RULE V2: FAIL: slopes paired` (`-.0033 [-.0062, -.0003]`, `DECISIONS.ndjson`).
   * **Classification: (b) Accepted by a named `human:david` decision that the gate code accepts.** (`decided_by: "human:david"`, `date: "2026-11-15"`) names `out/flight2-e3null-rehearsal-v2-assist17.json` and commit an earlier commit, was committed after an earlier commit, and `RECORDS.txt` confirms `G6 with 'G6 assist17 accepted: ' -> True`.
6. **`out/flight2-blr-assist17-rehearsal.json`** (commit `2026-11-09`) — `verdict: Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family` (G7 rehearsal bank on `assist17`).
   * **Classification: (b) Accepted by a named `human:david` decision that the gate code accepts.** Amendment 12 `A12.1` (`GATE-RULES.txt` G7) changed G7 to accept `G7 assist17 accepted: ` where (`decided_by: "human:david"`, `date: "2026-11-09"`) is in the log once and the record is unchanged since an earlier commit at current `FLOOR_FILES`. `RECORDS.txt` confirms `G7 with 'G7 assist17 accepted: ' -> True`.
7. **Earlier G2, G5, and G14 gate-check failures during the build:**
   * **G5 (`out/flight2-fullpath-rehearsal.json` at an earlier commit and an earlier commit)** failed `fullpath_ok` whenever `PINNED` files changed ( item 5) and the first G5 roster driver crashed on `KeyError G2_share_analogue` ( item 4) — **(c) Neither** (remedied by re-running G5 at current pins in an earlier commit).
   * **G2 code checks reading `VERDICT: NOT CHECKED`** (`2026-11-14-flight2-amendment-12-applied-code-check.md` in `A12.14`; `-part2-code-check.md` and `-part2-code-recheck.md` in `A12.15`/`2026-11-14-flight2-final-pins-xfam-check.md` and `-recheck.md` in `2026-11-15-flight2-hook-xfam-check.md` and `-recheck.md` in) and the current `G2 pins -> False` at `HEAD ` — **(c) Neither** (require a new `VERDICT: CODE CHECKED` code check at final pins).

---

### 2. Changes After the Review and Independent Review Coverage

After (13 Nov 2026, which reviewed `2026-11-13-flight2-amendment-12-DRAFT.md` via `2026-11-13-flight2-amendment-12-review.md` and `-recheck.md`), two subsequent independent reviews were conducted (`RECORDS.txt`):
* `2026-11-14-flight2-registration-xfam-review.md` (committed an earlier commit, 13 Nov 23:00 UTC Q5 whole-registration review).
* `2026-11-15-flight2-review.md` (committed an earlier commit, 15 Nov 04:58 UTC; reviewed `CHANGES.md`, `flight2_roster.py`, `REGISTERED-TEXT.md`).

Below is every change to rules, gate code, or gate meaning after and whether it was covered by a fresh independent review:

1. **Application of Amendment 12 Part 1 (`estimator.py`, `preflight2.py`, `flight2.py`, `estimator.selftest_g2`) and disclosure that comparison arms `E0–E2` also receive the amended calibration `CAL_KW_A12` (`A12.13–A12.14`):**
   * **Review coverage:** Covered by the Q5 whole-registration review (`2026-11-14-flight2-registration-xfam-review.md`) and the review (`2026-11-15-flight2-review.md`, which received `REGISTERED-TEXT.md` containing `A12.13–A12.15`).
2. **Application of Amendment 12 Part 2 (`flight2_e3worlds.py`, `score_flight2.py`, `flight2.py`) and Addition of Gate G14 (`flight2_roster.py`) (`A12.15`):**
   * **Review coverage:** Written *after* `2026-11-14-flight2-registration-xfam-review.md`, then reviewed in `2026-11-15-flight2-review.md`.
3. **Separate G6 Prior Check Module (`flight2_g6prior.py`, commits an earlier commit, an earlier commit) and Tightening of `G6 assist17 cut:` to Require `decided_by: "human:david"` ( item 1):**
   * **Review coverage:** `flight2_g6prior.py` was called from `flight2_roster.py`, which was sent to `2026-11-15-flight2-review.md`, though `flight2_g6prior.py` itself is not listed among the three files sent (`CHANGES.md, flight2_roster.py, REGISTERED-TEXT.md`).
4. **The Four Gate Fixes (commits an earlier commit, an earlier commit, an earlier commit):**
   * (a) G14 (`flight2_roster.py`) executes each safeguard self-test and plants failures in each guarded function in turn;
   * (b) `recovery_ranges` (`score_flight2.py`) checks hashes of `estimator_recovery.py`, `e3_trial4.py`, `e3_dfix3.py`, `world.py`, and the pinned runner `flight2_a12_recovery.py`;
   * (c) `_sealed()` re-runs `read_open` on every call and verifies the RUN-OPEN record, manifest, and file `sha256`;
   * (d) G7 (`flight2.py`) requires exact match `Retention floor: PASS at <commit>` instead of a prefix match.
   * **Review coverage:** Covered by the fresh independent review `2026-11-15-flight2-review.md`.

#### Changes Made AFTER `2026-11-15-flight2-review.md` (an earlier commit, 04:58 UTC 15 Nov) That Have NO Fresh Independent Review Yet

**[BLOCKING] Finding 2.1 — Five post--review changes to gate rules, gate code, and what a gate pass means have NOT been covered by any fresh independent review:**
`RECORDS.txt` explicitly lists the commits after `2026-11-15-flight2-review.md` (`04:58 UTC 15 Nov`) and notes: `Roster amendment review and code check: not yet written.` None of the following changes have had an independent review:

1. ** Option B Read-Open Hook & Separate Secondary Manifest Rule (commits an earlier commit 05:16 UTC, an earlier commit 05:30 UTC):**
   * **Alters what a gate pass means (G12 READ-OPEN and G14):** Instead of putting the secondary rivals in the primary manifest `out/sealed/flight2/MANIFEST.json` as A12.4 item 2 specified, `read_open` now delegates to a hook `flight2_roster.read_open_condition`, and the secondary rivals use a separate manifest `out/sealed/flight2-secondary-rivals/MANIFEST.json`. explicitly admits: *"That reading of A12.4 item 2 is recorded in the roster amendment and judged by its fresh independent review (PROCESS 46), which also covers the hook."* That review does not exist yet.
2. **Re-run-aware G6 History Redefinition in `first_version_unchanged` and `flight2_g6prior._one` (commit an earlier commit item 1; `CODE-first_version_unchanged.py`):**
   * **Alters what a gate pass means (G6 and G7):** Redefined `"unchanged since first added"` (`A12.1`, `A12.2 (e)`) to mean first added *within the file's latest `git log --diff-filter=A` incarnation* (`commits = commits[:commits.index(adds[0]) + 1]`), allowing a failing or passing gate record to be `git rm`-ed and re-added so that earlier committed incarnations `"count for nothing"` and fresh priors / decisions apply to the re-added file. This was slipped into the hook commit `"beyond letter"` ( item 1) after `2026-11-15-flight2-review.md` and has only received a code check (an earlier commit, which read `NOT CHECKED`).
3. ** Changes to `flight2_roster.py` (`roster_ok` and `read_open_condition` isolation; commit an earlier commit item 1; `CODE-roster_ok.py`):**
   * **Alters what a gate pass means (G12 and G14):** Added `Read-open condition self-test:` requirement to G14 (`REQUIRED_CONDITION`), added `strict = (Path(root).resolve() == REPO)` bypass for non-`REPO` roots, and wrapped `read_open_condition` in a child mount namespace masking sealed/per-row folders with tmpfs and re-running `flight2.run_open` afterward. Never independently reviewed (nor code-checked).
4. **Pinning of `diag/g6_slopes_offset.py` in `flight2.PINNED` (commit an earlier commit item 1):**
   * **Alters G2 and G5 pin set:** Added a 37th/38th pinned file after the review.
5. **The Order-W Roster Amendment Text and Secondary Rival Implementation (`ROSTER-AMENDMENT.md` at an earlier commit, `flight2_secondaries.py` and `flight2_safeguards.py` at an earlier commit and an earlier commit–):**
   * **Alters what G14 and G12 mean and defines secondary flight scope/rules:**
     * Excludes all non-deep benchmark rivals (`BKT, PFA, Elo-g, running-proportion`, and two unpublished comparators, left out) from Flight 2 because their F1/gate/rule-5 records were not in the table (`ROSTER-AMENDMENT.md` "The roster");
     * Bases rival predictions on **unpaired** half-A/bridge06 fold means rather than registered paired Q1/Q2 benchmark builds (), with DKT's log-loss basis using only 4 of 5 fold aggregates;
     * Resolves LPKT's split grid choice across folds (`.3` on folds 0, 2 vs `.1` on folds 1, 3, 4) by majority vote across folds;
     * Sets `SCHEDULED_READ_DAYS = 7` after RUN-OPEN;
     * Substitutes `flight2_secondaries.seal_file`/`open_file` as the planted-failure target for safeguard 2 instead of `bench_rent.Remote`'s own sealing method ( item 1, `ROSTER-AMENDMENT.md` section E).
   * None of this has been reviewed yet (`reviews/2026-11-16-flight2-roster-amendment-review.md` does not exist).

---

### 3. Required Accepted-Failure Lines & Disclosures, and Enforcement Gaps

#### A. What the Registration of Record (`reviews/<date>-flight2-registration.md`) Must Carry

1. **Gate-Opening Lines (Enforced by Gate Code in `flight2.py` and `flight2_roster.py`):**
   * `Half B may be opened: yes` (G1, `GATE-RULES.txt`).
   * `Review conditions met: 1 <commit> <Rnnnn>; 2 <commit>; 3 <commit>; 4 <commit>; 5 <commit>` — listing conditions 1..5 of `2026-11-07-flight2-registration-review.md` once each with commits descending from an earlier commit and ancestors of `HEAD`, and naming David's scope decision on condition 1 (G1, G10, `GATE-RULES.txt`, `REGISTERED-TEXT.md` A1.1).
   * `G7 assist17 accepted: ` (G7, `GATE-RULES.txt`, `REGISTERED-TEXT.md` A12.1, `ROSTER-AMENDMENT.md` section D).
   * `G6 assist17 accepted: ` (G6, `GATE-RULES.txt`, `DECISIONS.ndjson` `ROSTER-AMENDMENT.md` section D).
   * `Roster amendment (order W): reviews/<the registered roster amendment>.md` (G14, `GATE-RULES.txt`, `CODE-roster_ok.py`, `ROSTER-AMENDMENT.md` section D).
2. **Registration Text Disclosures Required by Reviews and Decisions:**
   * **2026-11-07 Review Conditions 1–5 (`REGISTERED-TEXT.md`):**
     * Condition 1 (M1): 12 blocking items (not 13), the four BLOCKING subsystems (`memory, misconceptions, help, motivation` — with misconceptions and motivation out of scope per), rig-3b coverage, and `flight1-retention-stat`.
     * Condition 2 (M2): E3 bias-corrected disclosure suffix in s4.2 and s6.
     * Condition 3 (M3): report-only long-gap planted line `L` in the pre-RUN-OPEN floor (with fixed seeds) and PASS wording in s6 and `flight.yaml`.
     * Condition 4 (M4): rule for a half-B next-answers result in s4.7.
     * Condition 5 (M5): header's disclosure completed as stated.
   * **Amendment 12 Revision 2 Disclosures (`REGISTERED-TEXT.md` A12.1, A12.10, A12.11, A12.13, A12.15):**
     * **G7 `assist17` KC-combination limitation (`A12.1`):** Floor rule fails on multi-KC structures like `assist17` (`.467` multi-KC share vs half B `.057`); diagnosis prior's row-level split clause failed; half B reading says nothing about Best-LR's `T` or `E3 - Best-LR` on such corpora.
     * **G6 `assist17` v2 slopes-paired failure ( Q2):** Failed slopes paired (`-.0033 [-.0062, -.0003]`), accepted on the KC-structure argument, judged again on half B in flight, conservative direction, printed in pass wording.
     * **E3 `s30h1 + h1 + g2` in-sample selection and margin disclosures (`A12.3 (c)–(e)`, `A12.15`):** Selected on the same G6 worlds that judge it (8 variants over 4 trials, so half A and `bridge06` PASS are not out-of-sample; only half B in flight is); closest margins `+.0023` on half A real-strength item-frequency pair (limit `.0025`) and `-.0020` on `bridge06` slopes pair; `SPARSE_ITEMS` denser than half A; `k30h1` unjudged on the corpora; stress family never fitted under `s30h1` during selection; item-frequency judged at half A's real strength (`K = 0.110`, `H_r`) and disclosed at registered strength (`H_s`) with t-CIs and stress line ( Q3, `A12.15`); simulator recovery `H4–H5` ranges showing E3 remains over-confident (`W1 cov80 0.67-0.70, W2 cov80 0.54-0.71, false mastery 0.13-0.30`, `RECORDS.txt`).
     * **`E0, E1, E2` comparison arms disclosure (`A12.13`):** Computed in `run_e3` from the amended calibration (`CAL_KW_A12`), so report tables for `E0–E2` are not comparable with Flight 1 or the re-flight.
     * **Dry-reading fixture stand-in disclosure (`A12.15`):** The 15 E3-only worlds use `p_true` as stand-ins in the dry-reading fixture.
   * **Order-W Roster Amendment Disclosures (`ROSTER-AMENDMENT.md`–):**
     * HawkesKT excluded (F1-quarter MISS); non-deep rivals (`BKT, PFA, Elo-g, running-proportion`, and two unpublished comparators, left out) excluded because their F1/gate/rule-5 records are not cited;
     * Rival predictions are based on **unpaired** half-A/bridge06 fold means, explicitly stated as **not Q1 readings** ();
     * DKT's log-loss prediction basis uses only 4 of 5 fold aggregates;
     * IEKT contrasts within 2x its A5000 device band (`1.69e-2`) are reported as device-sensitive (`ROSTER-AMENDMENT.md` section A);
     * LPKT dropout `.1` chosen by majority across folds with fold 2 noted as device-sensitive.

#### B. Obligations Not Enforced by Code or Not Stated in a Text That Will Be Registered

* **[BLOCKING] Finding 3.1 — Recovery H1–H3 redo obligation from the 13 Nov decisions on Amendment 12 (its second revision, its adoption, and part 1's application) and Q5 Review Condition 2 is unfulfilled in `RECORDS.txt` and not enforced by `run_open`:**
  * In a Major review fix required that *"recovery H1-H3 joins the redo list."*
  * In David's adoption decision required building *"E3 recovery H1-H5"* at the new pins.
  * In `REGISTERED-TEXT.md`, the Q5 whole-registration review's `VERDICT: APPROVED WITH CONDITIONS` explicitly mandates in Condition (2): *"run G5, G6 v2 (all 35 worlds on half A, bridge06, and assist17), and E3 recovery H1-H5 at the final pins with fresh priors"*.
  * Yet `GATE-RULES.txt` (`G1–G14`) has **no gate** checking E3 simulator recovery at all (only `score_flight2.recovery_ranges` reads `W1`/`W2` job records for the result string), and `RECORDS.txt` shows only `out/flight2-a12-recovery/recovery-a12-2026-11-14.json` with `verdict: E3 RECOVERY A12: H4 PASS, H5 PASS...` ( re-ran only *"the 8 plain recovery jobs"*). There is no record of `H1–H3` being re-run at the final pins, and `run_open` does not check for `H1–H5`.
* **[MAJOR] Finding 3.2 — The 14 Nov Q5 Whole-Registration Review's 5 Conditions (`2026-11-14-flight2-registration-xfam-review.md`) are bypassed by G1's file-matching rule (`GATE-RULES.txt` G1):**
  * Under Q5 (`REGISTERED-TEXT.md` A12.11 item 5), *"The cross-family review covers the whole flight 2 registration and code (PROCESS 48), serving G1 and G2 as well as this amendment."*
  * However, the Q5 review was saved as `reviews/2026-11-14-flight2-registration-xfam-review.md`, which does **not** match G1's glob `reviews/*-flight2-registration-review.md`. `RECORDS.txt` confirms: `Files matching reviews/*-flight2-registration-review.md (non-DRAFT): 2026-11-07-flight2-registration-review.md (Verdict: APPROVED WITH CONDITIONS, Conditions: 5; review in an earlier commit)`.
  * Consequently, `G1` in `flight2.py` only checks the 5 conditions from 7 Nov (an earlier commit) and does **not** enforce the 5 conditions of the 14 Nov Q5 review (such as Condition 3's requirement to record and Condition 2's `H1-H5` recovery, or Condition 5's requirement that `out/flight2-sh1-model-sign.json` be committed *before* the non-DRAFT registration of record).
* **[MAJOR] Finding 3.3 — Pre-registration of `out/flight2-sh1-model-sign.json` before `RUN-OPEN` (and before the registration of record) is not enforced by `run_open()`:**
  * Q5 Review Condition 5 requires committing `out/flight2-sh1-model-sign.json` *prior to* committing the non-DRAFT registration of record (`REGISTERED-TEXT.md`), and/ put writing the S-H1 sign file before `RUN-OPEN`.
  * However, `REGISTERED-TEXT.md` A3.4 explicitly notes that `flight2.sh1_sign_timing` is checked only by the scorer at reading time (checking that its adding commit is a strict ancestor of `out/flight2-integrity/load.json`, the first file written *after* `RUN-OPEN`), *"not a run-open gate"*. Thus `run_open()` will happily open Half B even if `out/flight2-sh1-model-sign.json` is missing (`RECORDS.txt` shows `out/flight2-sh1-model-sign.json: does not exist`), leaving S-H1 to silently degrade to `S-H1: NOT READ (prediction)` or be committed after the registration of record.
* **[MINOR] Finding 3.4 — Registration prose disclosures (e.g., `A12.1` G7 limitation prose, `A12.13` `E0–E2` comparability warning, `A12.15` fixture stand-in note) are not verified by `run_open()`:**
  * While `score_flight2.py`'s `known_misses` guards the runtime output strings (`A12.15`), `run_open()` only checks the short key-value lines (`Half B may be opened: yes`, `Review conditions met:`, `G7 assist17 accepted:`, `G6 assist17 accepted:`, `Roster amendment (order W):`) in `reviews/*-flight2-registration.md`, not whether all Amendment 1–12 sections were faithfully merged into the non-DRAFT registration file.
* **[MINOR] Finding 3.5 —'s DKT 4-of-5 fold log-loss gap is noted in `DECISIONS.ndjson` and `flight2_secondaries.py`, but is omitted from `ROSTER-AMENDMENT.md`'s text:**
  * states `"Known gap stated in the record: DKT's log-loss basis uses 4 of 5 fold aggregates"`, whereas `ROSTER-AMENDMENT.md` (sections A, F) mentions IEKT's device band and LPKT's Amendment 2 band, but never mentions DKT's 4-of-5 fold log-loss gap in the amendment text itself.

---

### 4. Missing Commits Before `RUN-OPEN` and Exact Remaining Steps in Order

#### What Is Missing Before `RUN-OPEN`
1. **E3 Simulator Recovery `H1–H3` at the final pins** (required by and 14 Nov Q5 Review Condition 2; only `H4, H5` appear in `RECORDS.txt`).
2. **Independent cross-family review of the Order-W Roster Amendment and post- gate/hook changes** (`reviews/2026-11-16-flight2-roster-amendment-review.md`, carrying `Verdict: APPROVED` or `Verdict: APPROVED WITH CONDITIONS`).
3. **Independent cross-family code check of the Order-W Roster Amendment** (`reviews/2026-11-16-flight2-roster-amendment-code-check.md`, carrying `Verdict: CODE CHECKED` and current `sha256 <path> <hash>` lines for every safeguard file, every guarded file, `flight2_secondaries.py` (`read_open_condition`), and every file executed when `roster_ok` runs `_call()`).
4. **Registration of the Roster Amendment** (appending `Roster amendment: REGISTERED` to `reviews/2026-11-16-flight2-roster-amendment.md` in its own commit).
5. **Independent G2 Code Check of Record at the Final Pins** (updating or replacing `reviews/2026-11-07-flight2-code-check.md` so that **exactly one** non-DRAFT file matches `reviews/*-flight2-code-check.md`, carrying `Verdict: CODE CHECKED` and current `sha256 <path> <hash>` lines for all files in `flight2.PINNED` — including `estimator.py`, `preflight2.py`, `flight2.py`, `score_flight2.py`, `flight2_e3worlds.py`, `flight2_roster.py`, `flight2_a12_recovery.py`, and `diag/g6_slopes_offset.py` — plus `flight2_g6prior.py` per item 3).
6. **David's decision lifting HOLD** (`decided_by: "human:david"` in `the earlier decision log (not in this repository)`).
7. **The S-H1 prediction sign file** (`out/flight2-sh1-model-sign.json`).
8. **The non-DRAFT Registration of Record** (`reviews/<date>-flight2-registration.md`).

---

#### Exact Remaining Steps in Order (with Actor & Ordering Constraints)

* **Ordering Constraint 0 (No `PINNED` / `G6_FILES` / `FLOOR_FILES` / `H0_FILES` edits):** Do **not** modify any file in `flight2.PINNED` (or `flight2_g6prior.py`) or any file pinned by the roster code check during steps 1–8; any edit to `PINNED` voids `G5` (an earlier commit, ~7.4–10h) and `G2`, and any edit to `G6_FILES` also voids `G6` (an earlier commit, an earlier commit, an earlier commit, ~45 core-hours) and David's acceptance.
* **Step 1 (Agent / Coordinator): Complete E3 Recovery `H1–H3` at the current pins** (or obtain an explicit `human:david` decision waiving `H1–H3` if `H4–H5` replaced them), with prior committed strictly before the run (Q5 Review Condition 2).
* **Step 2 (Independent Cross-Family Reviewer — no part in the work): Commit the Roster Amendment Review (`reviews/2026-11-16-flight2-roster-amendment-review.md`).**
  * Must cover `reviews/2026-11-16-flight2-roster-amendment.md` (`ROSTER-AMENDMENT.md`), the option B hook (the read-open hook decided on 14 Nov), the mount-namespace/self-test rules, the `first_version_unchanged` re-add rule, and the non-deep rival / unpaired-prediction choices (`PROCESS 46`).
  * Must contain **exactly one** `Verdict:` line reading `Verdict: APPROVED` or `Verdict: APPROVED WITH CONDITIONS` (`CODE-roster_ok.py` line 55).
  * *(Note: Because `CODE-roster_ok.py` derives `rv` and `cc` from `<stem>-review.md` and `<stem>-code-check.md`, the stem of the review and code check must exactly match the stem of the registered roster amendment file.)*
* **Step 3 (Independent Cross-Family Code Checker — no part in the work): Commit the Roster Amendment Code Check (`reviews/2026-11-16-flight2-roster-amendment-code-check.md`).**
  * Must contain **exactly one** `Verdict:` line reading `Verdict: CODE CHECKED` (`CODE-roster_ok.py` line 58).
  * Must contain `sha256 <path> <hash>` lines matching the current files for:
    * `model/flight2_safeguards.py`
    * `model/flight2_secondaries.py`
    * the state-estimator benchmark
    * `model/rent.py`
    * **AND every other local file that `_call` executes (`ran`)** when running `sg1_signoff`, `sg2_sealing`, `sg3_flight_record`, `sg4_destroy`, `_hash`, and `condition_selftest` (`CODE-roster_ok.py` line 73).
* **Step 4 (Agent / Coordinator): Register the Roster Amendment (`reviews/2026-11-16-flight2-roster-amendment.md`).**
  * **Ordering constraint:** Must happen **after** Steps 2 and 3 pass (`ROSTER-AMENDMENT.md` header: *"It is registered only when its review ... and its code check ... both pass: the line 'Roster amendment: REGISTERED' is then appended as this file's last line, in its own commit"*).
  * Must be non-DRAFT (`"DRAFT" not in name`, `CODE-roster_ok.py` line 25), committed unchanged, and carry **exactly one** line starting with `Roster amendment:`, which must read `Roster amendment: REGISTERED` (`CODE-roster_ok.py` line 32).
* **Step 5 (Independent Cross-Family Code Checker — no part in the work): Commit the Final-Pins G2 Code Check of Record (`reviews/<date>-flight2-code-check.md`).**
  * **Glob constraint:** `GATE-RULES.txt` G2 / `RECORDS.txt` matches `reviews/*-flight2-code-check.md` (non-DRAFT). Currently `reviews/2026-11-07-flight2-code-check.md` matches that glob. Either `2026-11-07-flight2-code-check.md` must be updated/replaced or removed so that **only the final-pins code check** matches `reviews/*-flight2-code-check.md`.
  * Must carry one `Verdict: CODE CHECKED` line and `sha256 <path> <hash>` lines matching every file currently in `flight2.PINNED` (including `flight2_e3worlds.py`, `flight2_roster.py`, `flight2_a12_recovery.py`, `diag/g6_slopes_offset.py`) plus `flight2_g6prior.py` ( item 3), and resolve the items ( item 2).
* **Step 6 (**ONLY DAVID — `decided_by: "human:david"`**): Lift HOLD.**
  * **Ordering constraint:** explicitly forbids three actions until David lifts the hold: *"Do NOT RUN-OPEN half B, write the G1 conditions-met line or the S-H1 sign file, or score flight 2, even if every gate passes or G6 is settled, until David explicitly lifts this hold."* Therefore, David **must** explicitly lift (recorded in `the earlier decision log (not in this repository)` with `decided_by: "human:david"`) **before** Steps 7, 8, and 9.
* **Step 7 (Agent, after David lifts): Commit `out/flight2-sh1-model-sign.json`.**
  * **Strict ordering constraint:**
    1. Must be committed **strictly before** the non-DRAFT registration of record (`reviews/<date>-flight2-registration.md`) per 14 Nov Q5 Review Condition 5 (`REGISTERED-TEXT.md`) and `ROSTER-AMENDMENT.md` section D.
    2. Must be committed in a commit that is a **strict ancestor** of the commit that first adds `out/flight2-integrity/load.json` (the first record written after `RUN-OPEN`), must never be edited after its first-adding commit, and must record its `command` and `code_sha256` (`REGISTERED-TEXT.md` A3.4).
* **Step 8 (Agent / David, after Step 7's commit is an ancestor of `HEAD`): Commit the non-DRAFT Registration of Record (`reviews/<date>-flight2-registration.md`).**
  * **Glob constraint:** **Exactly one** non-DRAFT file may match `reviews/*-flight2-registration.md` (`GATE-RULES.txt` G1), and **exactly one** non-DRAFT file may match `reviews/*-flight2-registration-review.md` (currently `reviews/2026-11-07-flight2-registration-review.md`, added at commit an earlier commit).
  * **Ancestor/descendant commit constraint:** Every commit hash cited on the last `Review conditions met: 1 <commit>; 2 <commit>; 3 <commit>; 4 <commit>; 5 <commit>` line must be an **ancestor of `HEAD`** and **descend from an earlier commit** (`REVIEW_COMMIT`; `GATE-RULES.txt` G1). (Thus all commits meeting conditions 1–5 must already exist before or at the registration commit.)
  * Must contain the exact unindented lines:
    * `G7 assist17 accepted: `
    * `G6 assist17 accepted: `
    * `Roster amendment (order W): reviews/2026-11-16-flight2-roster-amendment.md`
    * `Review conditions met: 1 <commit>; 2 <commit>; 3 <commit>; 4 <commit>; 5 <commit>`
    * `Half B may be opened: yes`
  * Must be committed unchanged (`git status` clean) before calling `run_open()`.
* **Step 9 (Agent, authorised by David in Step 6): Execute `RUN-OPEN` (`flight2.run_open()`).**

---

### 5. Defects in the Gate Code Excerpts

* **[MAJOR] Finding 5.1 — `first_version_unchanged` (`CODE-first_version_unchanged.py` lines 16–20) allows any G6 or G7 record to be rewritten after the fact via `git rm` + `git add`, violating `A12.1`'s rule that the G7 record is immutable since an earlier commit and allowing history laundering:**
  * Lines 16–20 read:
    ```python
    rc_a

[cut off here by the length limit]

### Call 2 (recheck)

### (A) Section 5: Gate Code Defects

**1. `CODE-first_version_unchanged.py` — Unchecked Working-Tree / Index Edits when `fp` is Outside `root`, and Delete-and-Re-add Bypass of "Unchanged Since First Added" (G6 / G7)**
* **Exact lines:**
  ```python
  rc_a, out_a = git("log", "--diff-filter=A", "--format=%H", "--", rel)
  adds = out_a.split() if rc_a == 0 else []
  if adds and adds[0] in commits:                               #: the current incarnation only (a re-run
      commits = commits[:commits.index(adds[0]) + 1]            # removes the superseded record, then re-adds it)
  ```
* **Violation of registered rule:** `GATE-RULES.txt` (G6, G7) and `REGISTERED-TEXT.md` (A12.1) require that for an accepted G7 FAIL record (`out/flight2-blr-assist17-rehearsal.json`), *"the record is the committed FAIL record, unchanged since it was first added"* (`GATE-RULES.txt`: *"unchanged since first added"*). Unlike G6—where `GATE-RULES.txt` requires the decision text to name *"the commit that first added its version-2 FAIL"*—G7's rule hardcodes the decision id in `GATE-RULES.txt` without checking the commit hash an earlier commit in `g7_ok` (which calls `first_version_unchanged(fp, select=None)`). Because sliced `commits` at `adds[0]` (the most recent `--diff-filter=A` commit) unconditionally for all callers rather than only for G6 re-runs, deleting and re-adding the G7 record resets what `first_version_unchanged` considers "first added".
  *(Secondary defect on the same lines)*: If `git log --format=%H` and `git log --diff-filter=A` traverse a merge history where timestamps skew topological order, `adds[0]` can precede an older add on another branch, or for G6 with `select=_is_v2`, if a file is added at commit $C_1$ as v1, modified in-place at $C_2$ to v2 FAIL (accepted by David naming $C_2$), and modified in-place at $C_3$ to a different v2 FAIL, `first_version_unchanged` properly catches $C_3 \neq C_2$; **however**, for G7 (`select=None`), deleting and re-adding the file completely erases prior history before `adds[0]`.
* **Concrete sequence of commits that opens the gate wrongly:**
  1. Commit an earlier commit adds `out/flight2-blr-assist17-rehearsal.json` with `"Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family"` and diagnostic numbers $X$.
  2. Commit $C_2$: `git rm out/flight2-blr-assist17-rehearsal.json && git commit`.
  3. Commit $C_3$ (before any `FLOOR_FILES` change): a modified `out/flight2-blr-assist17-rehearsal.json` (with altered numeric payload or fabricated metadata, while keeping the verdict string `"Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family"` and `code_sha256` matching `FLOOR_FILES`) is added (`A`) and committed.
  4. `first_version_unchanged` sees `adds[0] == C_3`, slices `commits` to `[C_3]`, compares `fp.read_text` to `C_3`'s blob, and returns `(True, "... unchanged since <C_3>", C_3)`. Because G7 (`GATE-RULES.txt`) does not verify that the returned commit is an earlier commit, G7 opens on a modified record despite A12.1 requiring *"unchanged since it was first added"*.
* **Current repository state affected?** **No.** Per `RECORDS.txt` and the additional record, `git log` of `out/flight2-blr-assist17-rehearsal.json` has only one commit: `(A), 2026-11-09` (`added (newest first): ['2026-11-09']`, `last change: 2026-11-09`), and the G6 v2 records (an earlier commit, an earlier commit, an earlier commit) have `last change` equal to their latest add commit, with explicitly naming an earlier commit.
* **Severity:** **MINOR** (clean in current repo; G7's commit hash an earlier commit is verifiable in git log).

---

**2. `CODE-roster_ok.py` — `APPROVED WITH CONDITIONS` on the Roster Amendment Review Accepted Without Checking That Conditions Are Met (G14)**
* **Exact lines:**
  ```python
  vs = [l.strip() for l in rv.read_text().splitlines() if l.startswith("Verdict:")]
  if len(vs) != 1 or not (vs[0] == "Verdict: APPROVED" or vs[0].startswith("Verdict: APPROVED WITH CONDITIONS")):
      return False, f"{rv.name} must carry one Verdict line APPROVED or APPROVED WITH CONDITIONS ({vs})"
  ```
* **Violation of registered rule:** Under G1 (`GATE-RULES.txt`, `REGISTERED-TEXT.md` s8 G1/G11), an `APPROVED WITH CONDITIONS` review requires a `Conditions: <N>` count and a `Review conditions met:` line verifying that every condition `1..N` is met by a commit descending from the review commit. In `CODE-roster_ok.py` (implementing G14 as written in `GATE-RULES.txt`), `roster_ok` accepts `vs[0].startswith("Verdict: APPROVED WITH CONDITIONS")` unconditionally without checking that any conditions in `reviews/<stem>-review.md` were resolved or met by subsequent commits. Furthermore, because `startswith("Verdict: APPROVED WITH CONDITIONS")` has no delimiter check, it even matches malformed strings like `"Verdict: APPROVED WITH CONDITIONS NOT MET"`.
* **Concrete sequence of file contents / commits that opens the gate wrongly:**
  1. The independent reviewer writes `reviews/2026-11-16-flight2-roster-amendment-review.md` containing `Verdict: APPROVED WITH CONDITIONS` and lists blocking/mandatory conditions (e.g., requiring a non-deep rival to be added or a safeguard defect to be fixed before registration).
  2. Without fixing any of the reviewer's conditions, the author appends `Roster amendment: REGISTERED` to `reviews/2026-11-16-flight2-roster-amendment.md` and commits it along with the code check.
  3. `roster_ok` sees `vs[0].startswith("Verdict: APPROVED WITH CONDITIONS") == True` and opens G14 with all review conditions unmet.
* **Current repository state affected?** **No.** Per `RECORDS.txt` and `ROSTER-AMENDMENT.md`, the roster amendment review and code check are *"not yet written"*, and `ROSTER-AMENDMENT.md` is not yet registered.
* **Severity:** **MINOR** (reflects the literal wording of G14 in `GATE-RULES.txt`, and no roster review exists yet, though G14 will not block an unmet conditional approval when the review is written).

---

**3. `CODE-roster_ok.py` — Safeguard Entry-Point Function Name (`fn`) Is Not Validated Against Guarded Production Functions or `REQUIRED`, Allowing `fn` to Point to a Wrapper Around the Guarded Function inside the Production File (G14)**
* **Exact lines:**
  ```python
  for pre in req:
      hits = [l[len(pre):].split() for l in at.splitlines() if l.startswith(pre)]
      if (len(hits) != 1 or len(hits[0]) < 3 or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", hits[0][1])
              or not all(re.fullmatch(r"[^:\s]+\.py:[A-Za-z_][A-Za-z0-9_]*", t) for t in hits[0][2:])):
          return False, ...
      named[pre] = tuple(hits[0][:2])
      guarded[pre] = [tuple(t.split(":")) for t in hits[0][2:]]
  ```
* **Violation of registered rule:** `GATE-RULES.txt` (G14) requires that each `safeguard <k>:` and `safeguard:` line name `<code path> <function> <guarded path>:<guarded function> [...]` where the safeguard *"runs every guarded production function it names, and FAILS when the gate plants a failure in each of them in turn"*. However, `roster_ok` checks only the syntax of `<guarded path>:<guarded function>` (`r"[^:\s]+\.py:[A-Za-z_][A-Za-z0-9_]*"`), never verifying:
  1. Which production module/function each safeguard is *supposed* to guard (e.g., nothing in `roster_ok` checks that `safeguard 1` guards `bench_rent.py` rather than a dummy helper ` dummy.py:noop`), nor that `<code path>` is a `.py` file inside the repository (unlike `hits[0][2:]`, `hits[0][0]` has no regex check and is resolved via `Path(root) / f`, and `got` parses `^sha256 (\S+) ([0-9a-f]{64})\s*$`).
  2. Even for `COND_SELFTEST_LINE`, while `roster_ok` checks `tuple(cond) not in [tuple(g) for g in guarded[COND_SELFTEST_LINE]]`, it does not forbid `(rel, fn) == tuple(cond)` (the self-test and the condition could be the same function or in the same file, which in fact `ROSTER-AMENDMENT.md` section G uses: `flight2_secondaries.py condition_selftest` guarding `flight2_secondaries.py:read_open_condition`).
* **Concrete sequence of file contents that opens the gate wrongly:**
  1. An amendment author writes a trivial helper `def dummy_guard(): return True` in `flight2_secondaries.py`.
  2. In the roster amendment, the line reads:
     `safeguard 2: model/flight2_safeguards.py sg2_sealing model/flight2_secondaries.py:dummy_guard`
     instead of guarding `bench_rent.Remote`'s actual in-transit sealing method.
  3. `sg2_sealing` calls `dummy_guard`, returns a dict with `pass: True` and the keys of `REQUIRED["safeguard 2:"]` mapped to `bool(dummy_guard)`, and fails when `roster_ok` plants a failure in `dummy_guard`.
  4. `roster_ok` passes completely, even though the actual production sealing code (`bench_rent.Remote`) is never guarded against a planted failure. (In fact, `ROSTER-AMENDMENT.md` Section E and `DECISIONS.ndjson` explicitly note this exact mechanism: *"bench_rent.Remote's sealing is a method, so G14's planted failures for safeguard 2 go into the per-file sealing added here; Remote's own sealing is exercised but cannot be planted"*).
* **Current repository state affected?** **Partially (by design disclosure).** G14 is not yet open in `RECORDS.txt` (no registration of record or registered roster amendment exists yet), but `ROSTER-AMENDMENT.md` Section G already uses `flight2_secondaries.py:seal_file` and `open_file` as the guarded functions on the `safeguard 2:` line because `roster_ok` only supports module-level `<path>.py:<function>` targets rather than class methods like `bench_rent.Remote`.
* **Severity:** **MINOR** (explicitly disclosed for the upcoming roster review in `ROSTER-AMENDMENT.md` Section E and `DECISIONS.ndjson`).

---

### (B) Status of E3 Recovery H1–H3 at the Final Pins

Given the additional record (`out/flight2-a12-recovery/recovery-a12-2026-11-14.json`), E3 recovery H1–H3 at the final pins is **present**, not missing. Although the summary decision log (`DECISIONS.ndjson`) and the record's short verdict string (`"E3 RECOVERY A12: H4 PASS, H5 PASS; DIFFERS FROM TRIAL 4 (27 cells); W1 cov80 0.67-0.70, W2 cov80 0.54-0.71, false mastery 0.13-0.30"`) only print `PASS` labels for H4 and H5 because H1–H3 carry no pass/fail clause in the registered text, the committed JSON record itself (an earlier commit, with the 8 plain recovery jobs re-verified at current code in) has `jobs_done: 32` of `jobs_total: 32`, explicitly carries the key `H1_H3_cells` containing the per-cell bias and 50/80/95% coverage across the `plain`, `sparseitems`, `gapdrop`, and `slopehet` worlds (along with `ranges_plain`), and its `code_sha256` pins `estimator.py`, `preflight2.py`, `estimator_recovery.py`, `e3_trial4.py`, `e3_dfix3.py`, and `world.py` at hashes equal to the current files now, fully satisfying Condition 2 of the Q5 whole-registration review (`REGISTERED-TEXT.md`).

RECHECK DONE.

---

## Adjudication (this reviewer, against the code and records)

### Q1. Is every gate PASS, or a FAIL accepted by David with a named decision?

| gate | state at HEAD | basis |
|---|---|---|
| G1 | not yet possible (correctly) | one review of record, 2026-11-07 (APPROVED WITH CONDITIONS, 5); no registration of record (the hold forbids it) |
| G2 | FAIL, not yet re-checked | the code check of record pins A11's files; four PINNED files have no hash; the outside code check of the final pins is still to come |
| G3, G4 | PASS | H0 and G4 records at the current H0_FILES |
| G5 | PASS | out/flight2-fullpath-rehearsal.json at an earlier commit, every PINNED hash equal now |
| G6 | PASS on half A and bridge06; assist17 FAIL accepted by | g6_accepted_ok opens on (human:david, names the file and, added after it); is correctly refused (it names the superseded) |
| G7 | FAIL accepted by | the record has one commit (A), verdict exactly G7_ACCEPTED, prior 1107 committed before it, at the current FLOOR_FILES |
| G8 | PASS (report only) | spreads committed at the runner's code |
| G9 | PASS | Retention floor: PASS at an earlier commit, at the current FLOOR_FILES |
| G10 | PASS | flight.yaml's computed block reads CAN FLY (David's also exist for condition 1) |
| G14 | not yet possible (correctly) | roster amendment not registered; its review and code check not written |
| G11-G13 | after the lift | |

Every other gate failure in the records is superseded by a registered rule change, not accepted: the three version-1 G6
records (half A, bridge06, assist17) by Amendment 12's version-2 rule, adopted by David; the
superseded version-2 assist17 record by its re-run, which the gate judges and accepts.
The decision log from holds no other acceptance or waiver by David (searched: every human:david entry whose
text says accept, waive or fail). The second reading's class (c) for the superseded record and for earlier NOT CHECKED
code checks is a labelling difference, not a missing acceptance: neither is a gate record the registration relies on.
**Answer: yes, with exactly two accepted failures, G7 and G6 assist17; G2 and G14 wait on steps below.**

### Findings, each adjudicated

1. **Gemini 2.1 (BLOCKING as given): changes after the last fresh review (review, 04:58 UTC 15 Nov)
   have no review yet.** REAL, but not a new blocker: it is the planned roster-amendment review's job (roster amendment
   section B 5). Adjudicated MAJOR, as a scope condition. Of the five items listed, three change what a pass
   means and must be in that review's brief: (a) the read-open hook and the separate secondary manifest (named in
   section B 5); (b) re-add reading of "first added" (flight2.py:591-622 first_version_unchanged, and
   flight2_g6prior._one): **not named in the roster amendment's section B 5**, and the registered text (A12.2 (e)
   revision 2, flight2.py:42) still says "the commit that first added its version-2 FAIL"; (c) G14's
   strict/scratch-root split (flight2_roster.py:393-396: the condition self-test is required only when root is the
   repository of record). The diag/g6_slopes_offset.py pin changes no pass (NOT REAL as a meaning change). The roster
   choices (non-deep rivals left out, unpaired prediction basis, LPKT's majority, 7 read days) are secondary-endpoint
   choices the amendment already flags for its review.
2. **Gemini 3.1 (BLOCKING): recovery H1-H3 at the final pins missing.** NOT REAL. out/flight2-a12-recovery/
   recovery-a12-2026-11-14.json holds jobs_done 32 of 32 and H1_H3_cells, its code_sha256 equals every file now, and H1-H3
   carry no pass clause; the model withdrew it on the recheck (call 2, (B)). Recovery is not a run_open gate, and is not
   required to be.
3. **Gemini 3.2 (MAJOR): the Q5 review's five conditions are not enforced by G1** (its file does not match
   `*-flight2-registration-review.md`; G1 reads only the 7 Nov review's conditions). REAL. Conditions 1-4 are enforced
   by other gates (G2, G5, G6, G14) and David's decisions; condition 5 (the S-H1 sign file before the
   registration of record) is enforced by nothing (finding 4). MAJOR: carry them in the registration of record's text and
   check them by hand before RUN-OPEN.
4. **Gemini 3.3 (MAJOR): the S-H1 sign file order is not a run_open gate.** REAL (A3.4: the scorer's
   flight2.sh1_sign_timing only requires the sign file before out/flight2-integrity/load.json, weaker than Q5 condition
   5). The cost of getting it wrong is bounded: S-H1 (a secondary) reads `S-H1: NOT READ (prediction)`. MINOR in effect,
   kept as an ordered step.
5. **Gemini 3.4 (MINOR) and this reviewer: the accepted failures' disclosures are not printed by the scorer.** REAL.
   A12.1 requires G7's limit "disclosed beside any reading" (Best-LR's floor fails on assist17's KC structure; a half-B
   reading says nothing about T or E3 - Best-LR on such a corpus), and Q2 requires assist17's G6 acceptance
   "disclosed beside the result". score_flight2.py prints neither: known_misses (score_flight2.py:808-830) prints the
   slopes offset on half B's structure, not assist17's acceptance, and no line of the scorer names, the .467
   multi-KC share or the G7 limit (searched). The gate lines `G7 assist17 accepted: ` and `G6 assist17 accepted:
   ` are code-enforced and listed in the roster amendment's section D. Changing the scorer now would void G5 and G6,
   so the disclosure must be carried by text: the registration of record states both accepted failures and their limits
   in prose, and the RESULT write-up prints them beside the reading. MAJOR (a disclosure obligation with no enforcement).
6. **Gemini 3.5 (MINOR): DKT's 4-of-5 log-loss basis is not in the roster amendment's text.** REAL (absent from
   sections A, F). MINOR: add it in the amendment before its review, or the review records it.
7. **Gemini recheck 2 and this reviewer (MINOR as given): G14 accepts a review reading `APPROVED WITH CONDITIONS` without
   checking that the conditions are met** (flight2_roster.py:436-438; G1 does check them, via reflight.review_verdict).
   REAL. Adjudicated MAJOR as a process gap: with a conditional approval of the roster amendment, G14 would open with the
   conditions unmet. Not a code change now (flight2_roster.py is PINNED; a change voids G2 and G5): the roster amendment
   must not be registered until every condition of its review is met by a commit, listed in the amendment above the
   REGISTERED line.
8. **This reviewer (MINOR): G14 checks that the roster amendment, its review and its code check are committed unchanged,
   not that the amendment's text is the text reviewed** (flight2_roster.py:409-414; no descent or hash test between the
   review and the amendment). REAL. Mitigation: the review records the amendment's sha256; the REGISTERED commit adds
   that one line and nothing else (checkable by `git diff` against the reviewed blob).
9. **Gemini recheck 1 (MAJOR in call 1, MINOR in call 2): G7's accepted path does not pin.** REAL in code
   (flight2.py:608-609 cuts history at the latest add; g7_ok does not compare the returned commit with A12.1's
), NOT affecting the current state (one commit). MINOR: no remove and re-add of any gate record
   before RUN-OPEN; the code check of record notes it.
10. **Gemini recheck 3 (MINOR): a safeguard line may guard a helper instead of the production path** (safeguard 2 guards
    flight2_secondaries.seal_file/open_file, not bench_rent.Remote's sealing). REAL and already disclosed (roster amendment
    section E). MINOR: the roster code check judges whether the guarded functions are the ones flight calls.
11. **Gemini step 5 and this reviewer: G2 needs exactly one non-DRAFT `*-flight2-code-check.md`** (flight2.py:365-371,
    389). REAL ordering constraint: the outside code check of the final pins must update the 7 Nov file in place (its
    earlier stages were recorded in place) or replace it in the same commit; a second dated file would make G2 refuse. Its
    pin list must cover all 38 PINNED files, plus flight2_g6prior.py's sha256.
12. **This reviewer (MINOR): the guarded files outside flight 2 must not change before RUN-OPEN.** G14 recomputes every
    safeguard, guarded and condition file's sha256 against the roster code check (flight2_roster.py:442-450):
    the state-estimator benchmark and rent.py are live benchmark and rental code (last
    changed 13 Nov). Any change after the roster code check makes G14 refuse until it is re-checked.
13. **This reviewer (MINOR): A12.1 names the prior prior-flight2-blr-assist17-1108.json; the gate accepts the 1107 prior**
    (both committed before the record, and against). No effect on the verdict; the
    registration of record should name the one the gate used, or both.

### Q2. Does an amendment since change what a pass means without its own fresh review?

Since the fresh independent reviews are the Q5 whole-registration review (13 Nov) and the review (15 Nov,
04:49). After the second: the hook, re-add reading of "first added" and the condition's strict-root
split, and the roster amendment itself. **Yes, three changes alter what a pass means and have no fresh review yet**
(finding 1); one of them (the re-add reading) is not in the planned review's stated scope. None is wrong on what I read:
the re-add reading is what required (a re-run record needs a new David decision naming it), and it makes 
refuse, correctly. But each needs the planned review to cover it by name.

### Q3. Are the accepted failures carried into what the registration of record must print?

The gate lines, yes: `G7 assist17 accepted: ` and `G6 assist17 accepted: ` are required by the code
(G6 and G7 refuse without them, checked) and listed in the roster amendment's section D. The disclosures, no: neither
the scorer nor any text that will be registered yet prints the accepted failures beside the result (finding 5).

### Q4. What must still be committed before RUN-OPEN, in order (David's steps marked)

0. From now to RUN-OPEN: no change to any file in flight2.PINNED (voids G2, G5; G6_FILES also voids G6 and),
   to flight2_g6prior.py, flight2_secondaries.py, flight2_safeguards.py, bench_rent.py or rent.py once the roster code
   check pins them, and no removal or re-add of any gate record.
1. The roster amendment's review (reviews/2026-11-16-flight2-roster-amendment-review.md; fresh, cross-family; PROCESS
   46), its scope naming the hook and separate manifest, re-add reading of "first added", G14's strict-root
   split, the non-deep rivals left out, the unpaired prediction basis and DKT's 4-of-5 gap; it records the amendment's
   sha256. One `Verdict:` line APPROVED or APPROVED WITH CONDITIONS.
2. The roster amendment's code check (…-code-check.md; fresh, cross-family): `Verdict: CODE CHECKED`, sha256 for every
   safeguard, guarded and condition file and every file the safeguards run.
3. Every condition of step 1 met by a commit, listed in the amendment (G14 does not check them).
4. `Roster amendment: REGISTERED` appended as the amendment's last line, alone in its commit.
5. The outside code check of the final pins (fresh, cross-family) written as the single `*-flight2-code-check.md`
   (the 7 Nov file updated in place or replaced in the same commit), `Verdict: CODE CHECKED`, a sha256 line for each
   of the 38 PINNED files, plus flight2_g6prior.py; it closes two condition items and strict-root flag.
   If it forces a PINNED change: G5 again, and G6 plus a new David acceptance if a G6_FILES file changes.
6. A read-only gate pass at that HEAD (G2-G10 with the two accepted lines, and roster_ok), recorded.
7. **David: lift HOLD ** (a human:david decision; is the only thing that permits steps 8-11).
8. After the lift: compute and commit out/flight2-sh1-model-sign.json (sign, command, code_sha256), alone (Q5
   condition 5; A3.4).
9. The registration of record, reviews/<date>-flight2-registration.md, non-DRAFT, committed after step 8, carrying the
   whole registered text (s1-s11, Amendments 1-12, the roster amendment named), the disclosures of finding 5, the Q5
   review's five conditions and where each is met, `G7 assist17 accepted: `, `G6 assist17 accepted: `,
   `Roster amendment (order W): reviews/2026-11-16-flight2-roster-amendment.md`, and **David's** two lines: `Review
   conditions met: 1 <commit> <>; 2 <commit>; 3 <commit>; 4 <commit>; 5 <commit>` (each commit descending
   from an earlier commit) and `Half B may be opened: yes`.
10. RUN-OPEN (flight2.run_open), only after David's lift; then the flight's own order (s7).

### Prior against outcome

Prior: READY .08, READY WITH CONDITIONS .62, NOT READY .30. Outcome: READY WITH CONDITIONS. Sub-priors: every gate PASS
or accepted (.80): held; another accepted failure (.15): none; an unreviewed change to a pass's meaning (.30): yes;
accepted failures carried into the registration's print (.65): half (lines yes, disclosures no); steps still missing
(.90): yes.

Verdict: READY WITH CONDITIONS: (1) the roster amendment's fresh cross-family review, its scope naming the hook, re-add reading of "first added" and G14's strict-root split, and its code check CODE CHECKED, with every review condition met by a commit before the REGISTERED line is appended alone (G14 does not check review conditions or that the text is the reviewed one); (2) the outside code check of the final pins as the single *-flight2-code-check.md, all 38 PINNED files plus flight2_g6prior.py, CODE CHECKED with no PINNED change (else G5, and G6 with a new David acceptance, again); (3) no change to PINNED, the roster's safeguard and guarded files (bench_rent.py, rent.py included) or any gate record from then to RUN-OPEN; (4) after David lifts, the S-H1 sign file committed alone, then the registration of record carrying G7 assist17 accepted: G6 assist17 accepted: the roster line, the Q5 review's conditions and where each is met, David's conditions-met and open lines, and in prose the two accepted failures and their limits, which the scorer does not print and the RESULT write-up must print beside the reading.
