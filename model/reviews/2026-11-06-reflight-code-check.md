# Independent code check: re-flight gates, loader, split and scorer (final)

Checked 6 Nov 2026 by the same fresh agent as the first-stage draft
(`reviews/2026-11-06-reflight-code-check-DRAFT.md`, findings B1, M1-M3, m1-m14), with no part in the re-flight, its
registration, its review, its runs or its fixes. This checks CODE against the rule it implements. It reads no result.

**Rule checked against:** `reviews/2026-11-06-reflight-registration-DRAFT.md` with Amendments 1-2 and A2.1,
and the draft's findings.

**Code re-checked:** the diff of `reflight.py`, `reflight_loader.py` and `score_reflight.py` from the first stage's
reading to. Every other pinned file is unchanged since then. All 20 pinned files at HEAD equal
and the working tree equals HEAD for each of them.

## The first stage's findings

- **B1. Fixed.** The loader's `gate()` now calls `reflight.run_open(corpus)` and refuses unless it is open and its
  registration resolves to the path passed. It does this before `data_path` or any read.
  - In the real repo, an arbitrary file with the opening line is refused ("run_open is shut").
  - In a scratch clone with mock registration, review, code check and full-path record committed, the gate passes for
    the registration and refuses for a byte-identical copy of it elsewhere.
- **M1. Fixed.** `records_ok` requires `integrity/load.json` with:
  - start and end hashes equal to the pins;
  - `loader_unpinned_modules` and `unpinned_modules` both `[]`;
  - `file.checked`;
  - its MD5 equal to `rows.json`.
- **M2. Fixed.** An exception after the exclusive create writes `REFLIGHT NOT READ: SCORER ERROR` (JSON and MD, with
  `opened_sealed`), then re-raises. The string is in s6 by amendment. Shown by mock: with `integrity/load.json`
  absent, the result is that record, not an empty file. A second call refuses. `load()` skips only when both load
  records exist, and takes a lock.
- **M3. Fixed.**
  - The harness and floor-world jobs run in process, through `flight1_bridge06.job_harness` and `job_floor_world`,
    unchanged, with the done JSON its `main()` writes.
  - The loader records its own closure.
  - Every job records `code_sha256_start` and `code_sha256`, and `records_ok` requires both equal to the pins.
- **Minors.**
  - Fixed: m1 (the env var is required for a held-out corpus, in `_load` and in the loader), m2, m3 (the header is
    read through `head -n 1`), m4 (per-fold cover against `kt_check.folds`, `kept-ids.txt` half check, null-floor
    record fields), m6 (the committed unsealed records keep only job, via, fold and converged), m8 (condition commits
    must descend from the review's adding commit; shown by mock: an older commit refuses), m9, m10, m11, m12 (dropped
    strata are listed, and the s5.1 flag is printed, report only) and m14.
  - Answered without change, which I accept: m5 (the rehearsal is the closure check of the reading path), m7 (the
    baselines are unsealed by design), the rest of m8, and m13 (flight 1's registered rules).

## Runs at these pins (no Algebra I file opened)

- `reflight.py --corpus algebra0607 --gates`: both shut (no registration).
- `reflight.py --gate-selftest`: PASS, 16 of 16.
- `fullpath_ok()` and `h0_ok()`: both true at the current code. I read the records' `verdict` and hash fields only,
  never the rehearsal's reading.
- `out/reflight-selftest-flight1.json`: `selftest_flight1` PASS, no mismatches, `code_sha256` equal to
  the current pins. I did not re-run it here (the first stage's runs were stopped by CPU contention). The mock reading
  on flight 1's published outputs exercised the same path.
- Scratch-clone gate mutations, all refused as they should: an uncommitted edit; no or quoted opening line; conditions
  unmet, duplicated, or met by a commit older than the review; a later NO-GO line; a missing result file; two
  registrations; a changed harness-path or other pinned file. read-open refused with no manifest.

## Review condition 5: commit order (checked from git only)

- `out/ledger/prior-reflight.json` was first added at an earlier commit and has not changed since. s5 of the draft is
  byte-identical between and HEAD.
- `out/preflight2-RESULT.json`:
  - 0 bytes at an earlier commit and;
  - deleted at an earlier commit;
  - first non-empty (45,330 bytes) at an earlier commit, which descends from an earlier commit.

  I read sizes only.
- The draft's `Bundle pre-flight verdict: BUNDLE PRE-FLIGHT: GO` line first appears at an earlier commit, which descends from
  - The claims hold.

## Residual (not blocking)

- n1. The SCORER ERROR record carries `repr(e)[:300]`. An exception message could quote a value. Keep exception
  texts in the scorer free of statistics.
- n2. When the registration path differs from run-open's, the loader's refusal says "run_open is shut" and gives
  run-open's open reason. It still refuses. The wording only is misleading.

Verdict: CODE CHECKED

sha256 model/reflight.py 777158a22cab01bb2f055e45d672013768e62e381706fd1136e0e8768c0ed073
sha256 model/score_reflight.py ca462e3e0f087cb9bfaa26d3f50daff500953beceb45155cf7024b191df3ed87
sha256 model/reflight_loader.py fafedf15992ac7d97d6145c0a872475c6cb1d699f2604f06c3009f8cb46129dd
sha256 model/reflight_split.py 4edf31eabfb43b5e6dc15061b3782df7fe79a8432e06a605092da207ebca9c7b
sha256 model/preflight2.py c0ee37c87efd33ab15d616ee7cecff655ab08f8c6b8ffd88bd63785c77c69a85
sha256 model/score_preflight2.py 1988a681961fce5d082ef361454b22be86ab9897943bd51d796c72a2905377e1
sha256 model/estimator.py 4788b4e85cae58843edc2ae4d46fcdd2b6e5d57eda577590b387597ef09e2c77
sha256 a separate study c9ba9baa90166b7b534782d9fa4a0d2d52340d10bdf6a771c6ff2c6ccae77a5f
sha256 a separate study 71ad75ea32991fe46518c23a226e2f54003741c7a2bb59c674aab5c6b62afd7f
sha256 a separate study 7434c66f3022b76e8c6eb855db12ca1144cfc4d581b3c54f935e988c407b61dd
sha256 a separate study 8a337f15272691d4edae49f7d1ae65c921bf6dbe0fe6b9342871e691f8f8cc01
sha256 a separate study 86f0919073a9dbb311fbd3e402f0932be844869d8dba9d28d23fde3aa21428fb
sha256 a separate study ac79cb17724865dd5cea93018742996b32fae16c4e2d459fafbc10107a0f4331
sha256 a separate study 992aa5e9d24cf793c6802ef324b4ff95d2d521ceacac727f6c9af804eafec9a8
sha256 a separate study 40379fff754a57866c922e7f7780376510f1ac9ebad9e40e51c65911ea21567d
sha256 model/reflight_rehearsal.py e515232b893ca2adb00e3d2430b01e98a444d0a43c472967d2a8b2d506cb713a
sha256 shared/paths.py 80f7dfd393ef6275c6d47d49224f3e68dbd3fdd0b7a463b03ee294098542f344
sha256 shared/stats.py b4564aa94b01f7279e2b8ced59b8ce93c14ac95617ed41c4b2a60da872029f04
sha256 a separate study c4de053ff1ac0a00c2605f382719ee2e7bcc46e22521baa5e8cd45f72d7784a0
sha256 the guessing-gaming study 5a932fb60c3376c244c4b1af8484bf506f9b8db7f13a12c449721b347a327214
