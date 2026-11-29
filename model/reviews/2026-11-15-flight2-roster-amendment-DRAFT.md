# Flight 2: the order-W roster amendment, DRAFT (15 Nov 2026)

Status: DRAFT, not registered. Written from the benchmark's final table (:
the state-estimator benchmark{json,md}, rival-status-final.json) under
Amendment 12 A12.4, (order W). HOLD stands: nothing here opens half B.

**Why it stops at a draft.** A12.4 requires the roster amendment to carry each rival's predictions (held-out log loss
and AUC on half B as rival - E3 and rival - Best-LR at max_iter 1,000, each with a probability; the retention T on U
and all rows; the separability check at half B's size) against "the E3 the amendment registers", which is E3 with
CAL_KW_A12 (A12.4, "Against which E3. CHANGED"). The benchmark's E3 entries are at the old pins ("E3 at
the old pins"); the refit at the final pins (step 3) has not run. No prediction is written here
without it, and the refit was not started (the brief: say so, do not run it).

## A. Who can be rostered (A12.4; DESIGN §11 Option A: gate on bridge06, rule 5, F1 at 25% on bridge06 AND half A)

From the table's F1 readings (F1-quarter; the bar is 25%):

| rival | half A F1-quarter | bridge06 F1-quarter | on the roster |
|---|---|---|---|
| AKT | PASS (+.0152) | PASS (+.0199) | yes |
| simpleKT | PASS (+.0161) | PASS (+.0141) | yes |
| IEKT | PASS (+.0125) | PASS (+.0174) | yes (device band 1.69e-2 on the A5000: its contrasts are read device-sensitive within 2x the band) |
| DKT | PASS (+.0110) | PASS (+.0168) | yes (its half-A F1-fiftieth MISS, -.0008, is not the bar) |
| LPKT | PASS (+.0242) | PASS (+.0191) | yes (Amendment 2 of the benchmark; band 3.13e-4) |
| HawkesKT | MISS (-.0481) | MISS (-.0460) | **no** |

The non-deep rivals (BKT, PFA, Elo-g, running-proportion, and an unpublished comparator, left out) carry no F1 reading in the table, and
their gate and rule-5 records are not in it. Each is named on the roster only once those records are read and cited.
IRT, Best-LR and Best-LR+ are already flight 2's own comparators (registration s4, Amendment 9).

## B. What the amendment must still carry before it can be registered (in order)

1. **The E3 refit at the final pins** (benchmark: E3's bridge06 and half-A entries with CAL_KW_A12, as A12.4 says).
   It changes no flight-2 file.
2. **The predictions** per rostered rival, written from the refit and the table, with probabilities, before any half-B
   training (A12.4 list).
3. **The primary's scheduled read time**: a fixed number of days after RUN-OPEN (A12.4 item 5).
4. **The code**, in new modules outside flight2.G6_FILES and outside flight2.PINNED, pinned by the amendment's own code
   check and run from source:
   - items 1-4: the sealed folder out/sealed/flight2-secondary-rivals/ (per-row files under its rows/, which
     flight2_roster.sealed_masks hides from the read-open condition), its separate write-once
     MANIFEST.json, the integrity check of that manifest, and READ-OPEN SECONDARIES;
   - the rivals' half-B training jobs under flight 2's access rules, on local cores or on rented machines under;
   - the read-open condition (A12.4 items 2 and 5: refuse while the secondary manifest is absent and the scheduled
     read time has not passed) and its self-test;
   - the five safeguards: conditions 1-4 (the benchmark's rented route, bench_rent, already holds the
     sign-off refusal, AES-GCM sealing, checksums and the destroy confirmation for spent data; each needs a self-test
     guarding the function flight actually calls) and per-row prediction hash.
5. **Its review** (PROCESS 46, cross-family, which also covers the hook and the reading of A12.4 item 2 as a
   separate manifest) and **its code check** (reviews/<stem>-review.md, reviews/<stem>-code-check.md).

## C. The lines G14 reads (flight2_roster.py, as committed with)

```
Roster amendment: REGISTERED                                      (exactly one; only in the registered file)
safeguard <k>: <code path> <function> <guarded path>:<guarded function> [...]     k = 1..4
safeguard: <code path> <function> <guarded path>:<guarded function> [...]
Read-open condition: <code path> <function>
Read-open condition self-test: <code path> <function> <condition path>:<condition function> [...]
```

The condition self-test must carry the checks flight2_roster.REQUIRED_CONDITION names (refused when the secondary
manifest is absent; refused before the scheduled read time; allowed once the manifest is written; allowed once the
time has passed), and it is held to the safeguards' rules (run by the gate, the condition exercised, a planted failure
in it detected, every file pinned).

## D. Lines the registration of record must carry

The registration of record (reviews/<date>-flight2-registration.md, non-DRAFT) does not exist yet: the reviewer's
condition 5 puts the S-H1 sign file before it, and HOLD forbids writing that file now. When it is written it
carries, besides the open line and the conditions line (David's):

```
G7 assist17 accepted: 
G6 assist17 accepted: 
Roster amendment (order W): reviews/<the registered roster amendment>.md
```

## E. Step 4 written (15 Nov)

The code is in flight2_secondaries.py (items 1-4, the training jobs, the read-open condition and its self-test,
hashes, per-file sealing, the flight-record check) and flight2_safeguards.py (the five safeguards' self-tests, with the
lines G14 reads in its docstring). Neither is in flight2.PINNED or G6_FILES. Run through G14's own machinery
(flight2_roster._call, strict, at the repository root) with the placeholders filled by test values in an uncommitted
copy: every safeguard and the condition self-test pass, every guarded function runs, every planted failure is caught
(11 plants), and roster_ok opens. With the placeholders as committed, every one of those self-tests carries the failing
check "every roster placeholder filled", so G14 refuses. Placeholders left: SCHEDULED_READ_DAYS (read time),
PREDICTIONS (refit), CONFIG:<rival> x5 (the benchmark's half-A grid choice), HALF_B_CORPUS_AND_FOLDS (a decision:
bench_floors has no half-B corpus; the rivals' folds against E3's kt_check folds). Known limit, for the review:
bench_rent.Remote's sealing is a method, so G14's planted failures for safeguard 2 go into the per-file sealing added
here; Remote's own sealing is exercised but cannot be planted without a bench_rent change (after the refit).

## F. Placeholders filled (15 Nov)

flight2_secondaries.PLACEHOLDERS now holds: SCHEDULED_READ_DAYS 7 (after the RUN-OPEN record's commit); the five
CONFIGs of; HALF_B_CORPUS_AND_FOLDS per (kt_check's 5 learner-level folds; the corpus entry resolved only
at RUN-OPEN from the primary's committed manifest, half_b_corpus()); and PREDICTIONS per rival (rival - E3-A12 and
rival - Best-LR at max_iter 1,000, AUC and log loss, each with a probability, plus separability, the retention T
labels and the described order), on the UNPAIRED half-A and bridge06 fold means of as basis, stated as not Q1
readings. placeholders_left is empty: every G14 self-test passes, and through G14's machinery at the
repository root (strict) all 11 planted failures are caught and roster_ok opens.
