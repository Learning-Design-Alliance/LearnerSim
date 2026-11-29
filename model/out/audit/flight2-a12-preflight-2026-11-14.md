# Flight 2 Amendment 12: pre-flight records at the new pins (13-14 Nov 2026)

Under (David adopted Amendment 12 revision 2 for flight 2). **The hold stands:** half B stayed sealed.
There was no RUN-OPEN, no G1 conditions-met line, no S-H1 sign file and no scoring. Prior first:
`out/ledger/prior-flight2-a12-preflight.json` (in an earlier commit), written before the patch was applied.

**Verdict: `PRE-FLIGHT BUILD STOPPED (the G6 version-2 code, A12.8 part 2, is not in the pinned code: it is an unchecked
sketch outside the patch named, so no G6 v2 record and no G5 at the final pins can be built; the E3 change is
applied and checked, and the Q5 review is APPROVED WITH CONDITIONS)`**

## What stopped the build

A12.8 has two parts that "apply together, in one code check". Part 1 is the E3 change, a real patch. Part 2 is
`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`: `flight2_e3worlds.py` (new), the version-2 rule in
`score_flight2.py`, the `g6_ok`/`g7_ok` lines and their gate self-tests. Part 2 is marked "PROPOSED, NOT APPLIED, NOT
RUN, NOT CODE-CHECKED". Its arithmetic (`clauses_v2`), its self-tests and `first_added_unchanged` are elided (`...`), and
it was written against the A11 pins before revision 2's three edits. The pinned path today is version 1:
`flight2.py --g6` fits the registered 20 worlds, and `g6_score` writes `E3 NULL RULE: PASS/FAIL`. A G6 record "as
registered" (`E3 NULL RULE V2: ...`, 35 worlds) therefore cannot be produced by pinned code. Trial 4's G6 v2 numbers came
from an unpinned harness (`e3_dfix2.score`, which still had the one-invalid allowance), so they are not records.

Writing part 2 means writing registered scoring code from a sketch: about 400 lines across a new pinned file,
`score_flight2.py` and `flight2.py`, plus their self-tests. That is outside this brief and outside the patch named,
so I stopped instead of writing it. G5 runs the whole scoring path, so it waits too. Recovery H1-H5 and the benchmark's
E3 entries do not depend on part 2. They were not run here; their job lists are below.

## The records

| record | at the new pins | string / verdict | prior p | note |
| --- | --- | --- | --- | --- |
| patch applies | yes | clean `git apply` against the A11 pins | .97 | |
| equivalence, off | yes | bit for bit equal to the A11 `calibrate` (a, b, c, d, beta, gap); no `e3_a12` key | .95 | SPARSE_ITEMS seed 0 OBS 0; `working copy amend12/eqtest_applied.py`, `.log` |
| equivalence, on | yes | bit for bit equal to trial 4's `install_variant("s30h1")`; CR d .97 -> .99 in both rounds | .93 | the same run |
| g2 forced-ABNORMAL self-test | yes | PASS (16 checks); 4 mutants FAIL | .85 | `out/audit/flight2-a12-selftest-g2-2026-11-14.json` |
| `--closure-selftest`, `--gate-selftest` | yes | PASS, PASS | | the version-1 gates, unchanged |
| code check of the applied state (openai/gpt-6-sol) | yes | NOT CHECKED, then **CHECKED** after 2 re-checks | .8 | below |
| G6 half A | **not built** | none | V2 PASS .65 | needs part 2 |
| G6 bridge06 | **not built** | none | V2 PASS .75 | needs part 2 |
| G6 assist17 | **not built** | none (its FAIL would be recorded, not accepted) | V2 FAIL: slopes paired .75 | needs part 2; acceptance is David's |
| G5 full-path rehearsal | **not built** | none | PASS .7 | needs part 2 |
| E3 recovery H1-H5 | **not run** | none | H4/H5 = trial 4 .85; H1-H3 within .005 of .7 | can run now (job list) |
| benchmark E3 entries | **not run** | left for the end sequence | | needs a benchmark amendment (below) |
| Q5 whole-registration review (google/gemini-4-argon) | registration s1-s11, A1-A12 rev 2 | **APPROVED WITH CONDITIONS** (0 blocking on the text; 1 blocking on state, 2 major, 4 minor) | AWC .6 | [`reviews/2026-11-14-flight2-registration-xfam-review.md`](../../reviews/2026-11-14-flight2-registration-xfam-review.md) |

Pinned hashes now (sha256), also in A12.13 of the amendment:

- `estimator.py`: c483ff061a3f8d21c6f5fd1d714c8cbac06e21fb658f8ba8b25fc84e31f8826f (was)
- `preflight2.py`: ae70b90aaac4b296f49f706c3b0cd0d29a10cd27d0d929ecf2867cf71843d79c (was)
- `flight2.py`: 53fe5440b93e70d55943eaab26d042bf6c95833febc0dec4712b2272b48db941 (was)

`flight2.PINNED` is a list of files, not of hashes, and its list is unchanged: part 1 adds no file. The hashes G2 reads
live in the code check of record, `reviews/2026-11-07-flight2-code-check.md`, which is a review and is left untouched. It
is void for these three files. It was already stale for `estimator.py` before this change: it pins, but HEAD
carried.

## The code check of the applied state

- **First pass: `VERDICT: NOT CHECKED`** (`reviews/2026-11-14-flight2-amendment-12-applied-code-check.md`).
  - BLOCKING: E0, E1 and E2 are built from the same calibrated model as E3, so in flight 2 they now take the amended
    calibration. That is true. Every consumer was read. They appear only in the per-set model table, and E2 also in the
    retention table. No clause or string reads them: N1-N3 read E3, Best-LR and IRT; retention reads E3 and Best-LR;
    false mastery reads `E3_mast`. The answer was a disclosure (A12.13), with no code change.
  - MAJOR: the self-test could have passed a mutant that returned the first pass's x. Fixed by shifting the forced x by
    .5 and asserting that the returned x differs from it. Four mutants (return r.x; refit at 1e-14; converged from the
    first pass; refit from r.x) all fail the test.
- **Re-check 1:** NOT CHECKED, because the consumer exhibits and the disclosure text were not in the files sent.
- **Re-check 2: `VERDICT: CHECKED`** (`-applied-code-recheck2.md`).
- The equivalence test ran before the self-test fix. Every edit since lies inside `selftest_g2`: the text before it is
  identical (checked), and no fit calls it.

## The Q5 review (Q5), in short

The reviewer read the registration and Amendments 1-12 rev 2 as one document. **APPROVED WITH CONDITIONS.**

- **Coherence:** the strings are unambiguous. MINOR: `pass_wording` has to be pieced together across five amendments.
- **MAJOR:** the E3 change was selected on the gate's own worlds, and the item-frequency stress family was demoted.
  Together these make a PASS easier than the original registration allowed. The reviewer judged this mitigated by the
  disclosures in `pass_wording` and RESULT.md.
- **MAJOR, new:** `run_open` does not gate on order W's roster amendment or on rented-machine safeguards. Once
  G2, G5 and G6 hold, the primary could open half B before the roster amendment exists. This is a real gap in the
  gates, beyond what Amendment 12 lists.
- **BLOCKING on state, not on text:** the Amendment 12 code is unapplied, its gates are unrun, and David's A12.9
  decisions are pending.
- **MINOR:** the interplay between A1.2 and A12.3 (e), the S-H1 sign file ordering, and gate authentication being by text.

The five conditions, verbatim: (1) apply the A12 code and complete the G2 code check and self-tests at the final 35-file
pins; (2) run G5, G6 v2 (35 worlds on each corpus) and E3 recovery H1-H5 at the final pins with fresh priors; (3) record
the `human:david` decisions adopting s30h1 + h1 + g2 and accepting any assist17 G6 v2 FAIL at the final pins; (4) register
and code-check the order-W roster amendment (with the safeguards) before RUN-OPEN, or gate `run_open` on
it; (5) commit `out/flight2-sh1-model-sign.json` before the registration of record. already satisfies the adoption
half of (3). (4) is new.

## Job list (in order)

1. **Write and apply A12.8 part 2** at the applied state, with revision 2's three edits: no allowance, so `MAX_INVALID`
   goes and validity means any invalid judged world; the decision-postdates-record check in `g6_ok`; and its gate-selftest
   refusal. Add `flight2_e3worlds.py` to `NEW_FILES` (35 pins). Fold in the minor from the 13 Nov check (`_d_by_freq`'s
   field names). Then one cross-family code check of parts 1 and 2 together, a fresh prior, and the `G6_FILES` hashes.
2. **G6 v2 at the final pins**: `flight2.py --g6 A|bridge06|assist17`, 175 fits each. About 15, 25 and 6 core-hours
   (A12.2 (e)). Per-corpus priors come first (`prior-flight2-e3null-rehearsal-<corpus>-*.json`, new versions). Run
   bridge06 on rented CPU (about 25 core-hours: 4 droplets of 8 vCPU at $.25 an hour is about $2-4). Local disk was 1.4 GB
   free throughout this session, so local runs would sit close to the 1 GB pause line.
3. **G5** at the final pins on spent half A.
4. **Recovery H1-H5 with `CAL_KW_A12`**: `estimator_recovery.FLOWN.update(item_pool=("eb", 1.0),
   gap_term="step+dose@all", d_freq_n=30, gap_dose_free=True, gap_refit_ftol=1e-10)`. `FLOWN` passes its non-None
   entries to `calibrate`, so no runner edit is needed. H1-H3 cover W0-W2 and the Part M worlds, seeds 0, 1, 39 and 40.
   H4 and H5 must match trial 4's s30h1 cells to float noise. The run can start now; it does not depend on part 2.
5. **Benchmark E3 entries**: these need a benchmark amendment adding `E3-A12`. The name is already reserved in
   `bench_job.py` and `DESIGN.md` line 462. The amendment would have `bench_nondeep.fit_e3` call
   `PF.run_e3(..., cal_kw=PF.CAL_KW_A12)`. That means editing `bench_nondeep.py`, which the running drivers import, so it
   is left for the end sequence, as the brief allows. The current benchmark E3 entries are unaffected: `run_e3`'s default
   is `CAL_KW`, byte-identical.
6. **`run_open` gate for the roster amendment** (Q5 condition 4): code plus a gate-selftest refusal, in the same check as
   step 1 or the roster amendment's own.

## What David must decide to lift the hold (A12.9, as it now stands)

1. **assist17:** whether to accept its version-2 FAIL by a new decision. The decision must postdate the record at the
   final pins and name its file and commit. That record does not exist yet, so he cannot decide this now.
2. **The hold itself:** only after steps 1-6, the G6 and G5 records, recovery, the roster amendment (order W),
   and Q5 condition 4 or the roster amendment's own gate.
3. Nothing to decide on the validity allowance unless he wants to overrule the review. It stays removed.

## Proposed decision lines (for the main session; none written)

- R04xx: A12 part 1 applied (`estimator.py`, `preflight2.py`, `flight2.py`). Equivalence off
  and on PASS; g2 self-test PASS with 4 mutants failing; applied-state code check CHECKED after two re-checks (E0-E2
  disclosure added, A12.13). G6 v2 code (part 2) not applied; pre-flight build stopped there.
- R04xx: Q5 whole-registration review APPROVED WITH CONDITIONS. Condition 4 (gate `run_open` on the order-W roster
  amendment and safeguards) is adopted as a pre-RUN-OPEN requirement.

## Spend and compute

LLM about $0.35: Q5 $.214; code check $.077; re-checks $.039 and $.017. No rented compute. Local compute was about 1.5
core-hours (equivalence run, self-tests, gate self-test) at nice 19. Disk stayed at 1.4 GB free.
