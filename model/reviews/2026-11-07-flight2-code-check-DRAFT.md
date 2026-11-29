# Independent code check: flight 2 gates, loader, floor, scorer, secondary readouts and spread runner (DRAFT: findings only, no verdict yet)

Checked 7 Nov 2026 by a fresh agent with no part in flight 2's registration, its review, its amendments, its code or its
self-tests. This is gate G2 of the registration. It checks CODE against the rule it implements and reads no result of
half B. This file is the first stage: findings only. The final file, `reviews/2026-11-07-flight2-code-check.md` (or a
later date), will carry the verdict line and the pins after the fixes land and a focused re-check of the diff.

**Prior first.** `out/ledger/prior-flight2-codecheck-1107.json` was committed (20:29 UTC) before any code was
read: CODE CHECKED .20, NOT CHECKED .80.

**Rule checked against:** `reviews/2026-11-07-flight2-registration-DRAFT.md`, all of it (s1-s11, Amendment 1 A1.1-A1.13,
Amendment 2 A2.1-A2.9). For the reused parts: the re-flight's code check of record
(`reviews/2026-11-06-reflight-code-check.md` and its DRAFT), whose standard this follows.

**Code read** (HEAD; every pinned file equals the hashes in A2.8, and the re-flight's 20 equal its code check):
- All of `flight2.py`, `flight2_loader.py`, `flight2_floor.py`, `score_flight2.py`, `flight2_secondary.py`,
  `flight2_relearning.py` and `traces/untested_spread_flight2.py`.
- Where they call into pinned code: `reflight.py` (review_verdict, find_one, CACHE_FILES), `reflight_loader.py`
  (OUTCOME, COMMON), `reflight_floor_v3_rehearsal.py` (truth, summ, pooled, EDGE, CAL, MAX_EXCL, the `--corpus` import
  binding), `reflight_floor_v3_longbins.py` (contexts, judge, SHORT, LONG), `flight1_bridge06.py` (planted_world,
  FLOOR_WORLDS, ctx_for, stat, retention_on, retention_steps, summarise, next_answer_verdict), `preflight2.py` (run_e3,
  CAL_KW, ITEM_POOL), `score_preflight2.py` (_fill, _c7), `estimator.py` (gap_basis, GAP_KNOT_DAYS, the gap_fit
  record).
- For the three new memory-cone nulls: `world.py` (FLOOR_FRAC and every reader of it, SP_G2/SP_FAIL/M1F and `space`,
  SUMMER_DAYS/SUMMER_AT and `calendar`, `decay_to`, `summer_use`, the v8f summer step, OCC_SD, `apply_overrides`) and
  `patterns.py` (its OVERRIDE handling, where it writes its JSON, SU3). For the runner's launch: revision 4's
  `working copy/nulls/run.sh` and `traces/untested_spread.py`.

**Run** (2 cores, nice 19):
- `python3 flight2.py --gate-selftest`: PASS, 36 of 36; run-open shut now ("G1: 0 files match
  reviews/*-flight2-registration.md").
- `out/flight2-code-selftests.json` read: every self-test PASS at these pins; G5, the half-B structure cache, G6-G8's
  runs and the S-H1 sign file not run, as it says.
- Scratch-clone gate mutations (`working copy/g2cc/mock_gates.py`, a sparse local clone with no `out/sealed/` and no
  a private research file of the programme; mock registration = the draft plus a conditions line naming and the open line; mock code check at
  the real hashes; mock G5-G9 records; the real review, H0 and G4 records; all committed in the clone). Run-open OPENED
  on the baseline, and REFUSED, as registered, on each of: an uncommitted edit to the registration; no open line; a
  quoted open line; the open line with a trailing space; conditions 1-4 only; a condition met by a commit older than
  the review (~1); condition 1 naming a bare-`agent` decision with flight.yaml BLOCKED; two registrations; two
  reviews; an uncommitted change to a pinned file; a committed change to `shared/stats.py`; a code check with two
  verdict lines, uncommitted, or missing one pin; G6 bridge06 FAIL; G6 assist17 cut by a decision not in the log; G7
  FAIL; G8 one spread file missing; G9 FAIL, PASS at a non-ancestor, and floor-path code changed; G5 at old code; G3
  at changed loader code. It opened, as registered, with condition 1 naming (human:david) under a BLOCKED
  headline, and with the assist17 part of G6 cut by a logged decision. `prior_first` refused a record committed with
  or before its prior and accepted one after it. read-open refused with no manifest. The loader's own `gate()`
  returned `real` for the registration run-open found, and REFUSED a byte-identical copy elsewhere and the DRAFT.
- Two short simulator runs on spent seed 0 at N 500 (base and `SUMMER_DAYS=0`), to judge the new null: both completed;
  `SUMMER_DAYS=0` prints `divide by zero` at SU3 (m7). **They also showed B1:** patterns.py wrote its stats over the
  tracked file `out/patterns-v7k-ee-seed0.json`. I restored it with `git checkout` at once; the auto-commit had not
  taken it (its last commit is still, 1 Nov).

**Not opened:** any half-B file or field (no loader, structure or floor command was run on half B); any untouched KDD
file; ASSISTments 2012; anything under the programme's private research folder or `out/sealed/`; the fixture dry reading's output in scratch.

---

## Summary

The primary path computes what the registration states. Integrity comes first, then the harness alone (no E3 file is
opened on a harness failure), then validity, then the Best-LR floor of record and E3's null rule, and only then is the
retention rule applied. The rule is flight 1's `retention_steps`, unchanged, on U then all rows. The all-returns
context, the U masking (pairing built on all rows, then masked, as `ctx_for`), the E3 null rule (t-CI inside ±.005 on
both sets, at most 3 of 20 CIs excluding 0 on each, family systematic ±.0025 on all rows, SD ratio report only, any
invalid fit fails), the bias-corrected suffix (A1.2), the U-floor suffix (m7), the spread suffix (s4.8), the rename map
(A1.9) and the suffix order (A1.11, A2.7) all match the text. `compose_flight2` leaves `FLIGHT 2: NOT A VALID E3 RUN`
bare, and the grammar refuses it with suffixes. The secondary and tertiary suffixes are mandatory on every reading that
carries suffixes, each group is literal alternatives with fixed number formats, and no `.+` appears in any suffix group
(the only `.+` left are `NOT READ: INTEGRITY: <failures>` and the report-only region, as in the re-flight). NaN fails
every judged clause. The single write is exclusive, and an exception writes `FLIGHT 2 NOT READ: SCORER ERROR`.

Half B is safe from the code. The loader refuses half B unless `flight2.run_open()` holds and the registration passed is
the one it found (the re-flight's B1 fixed in this design). `build(with_outcome=False)` reads the six guarded fields
only, through `head -n 1` for the header and `awk` before `cut` for the rows, and asserts no outcome array is written.
The half-B structure cache and the half-B floor both refuse until this check reads CODE CHECKED. In rehearse mode the
poison is applied upstream of the drop, inside the shell pipeline. The side file `rows-extra.npz` is a separate pass
behind the same gate, never rewrites the cache, and is listed by `expected()` (so sealed by the manifest) only when the
cache's `load.json` says it was built.

**One file cannot do the job its gate needs, and running it damages tracked records: blocking.** The G8 runner (B1).
The majors are about records that do not check what they claim (M1, M4), a secondary prediction whose timing the code
does not enforce (M2), and one of the three new nulls, which does not switch its mechanism off (M3). Each needs a change
to a pinned file, so the final pins wait for the fixes, then G5 at the new hashes, then a focused re-check.

---

## Blocking

**B1. The G8 spread runner reads the simulator's stdout as JSON, and the simulator writes its JSON over a tracked file**
(`traces/untested_spread_flight2.py` `run`, lines 158-180).
- **The rule.** s4.8, A1.12 and A2.2 (G8): 16 null runs and 2 base runs at the bundle's setting, scored into
  `traces/untested_spread/flight2/<mechanism>.json` and `SUMMARY.md`, committed. G8 is a RUN-OPEN condition.
- **The code.** `run()` launches `patterns.py --seed <s> > <out>/<m>-s<s>.json.tmp && mv ...`, with no `TAG`.
  `score()` then reads each file with `json.loads(...)["stats"]`.
- **What patterns.py does.** Its stdout is a one-line text summary (`REPRODUCES 3 OF 10 EMERGENT PATTERNS | ...`). Its
  JSON goes to `out/patterns-{VERSION}-seed{seed}.json` (patterns.py line 2500), with `VERSION = "v7k-ee"` plus
  `-$TAG` when TAG is set. Revision 4's launcher (`working copy/nulls/run.sh`) set `TAG=utn-$m` and moved
  `out/patterns-v7k-ee-utn-$m-seed$s.json` into place; this runner copies neither step.
- **Effect.**
  1. Every `<m>-s<s>.json` holds text, and `score()` fails with a JSON error. G8 cannot be met by the pinned code.
  2. Each of the 18 runs, 9 on each seed, writes `out/patterns-v7k-ee-seed0.json` or `-seed1.json`. These are tracked,
     committed records. They race each other, the last writer wins, and the auto-commit sweeps the changed file into
     a "work in progress" commit. This happened in this check: my two N 500 runs overwrote `-seed0.json`, which I
     restored before any commit took it.
  3. The docstring already says "NOT RUN by the author of this file: the command is unverified until G8 runs it", and
     the self-test does not exercise `run()`.
- **Fix.**
  - Set `TAG=f2utn-<m>` (base runs `f2utn-wtb`) in each run's environment, and move
    `out/patterns-v7k-ee-<TAG>-seed<s>.json` to the output name, as run.sh did. Glob `patterns-*-<TAG>-seed<s>.json`
    rather than hard-coding the VERSION, and refuse when the glob does not match exactly one file. Keep stdout in a
    `.log`.
  - Refuse to start when `git status --porcelain out/patterns-*` shows a change. After the runs, assert that no
    tracked `out/patterns-*` file changed.
  - Add a self-test that runs `run()`'s command builder on one null at N 60 into scratch (it need not finish; base N 60
    also fails late, in `kp_end`), and checks the target name and that no tracked file changed.

## Major

**M1. The E3 null rule takes its truth from unsealed, unhashed floor-world files, and nothing ties them to the outcomes
E3 was fitted on or to the floor of record** (`score_flight2.py` `RunSrc.floor_world` lines 159-166, `best_lr_worlds`,
`e3_null_rule` lines 441-475; `flight2.py` `job_e3` with `_null_y`; `flight2_floor.py` `score`).
- E3's 20 null fits use `y` rebuilt in each job from the run cache (`_null_y` -> `FL.planted`). The rule then computes
  T(y - E3) and T(p_true - E3) with `y` and `p_true` read from the pre-RUN-OPEN world files in
  `$FLIGHT2_SCRATCH/algebra0607-B/floor/`. These files are not in the manifest, not hashed in `out/flight2-floor.json`,
  and not compared with the `y` E3 saw.
- The two agree by construction only when the structure cache equals the run cache (integrity checks that) and the
  world files are the ones the floor of record read. Nothing checks the second. `out/flight2-floor.json` carries
  `structure_cache_md5`, but no step compares it with the structure cache `structure_equal()` reads at the run.
- E3's null rule gates retention (`RETENTION NOT READ: FLOOR (E3)`), so a mismatch would judge the rule against the wrong
  truth. The same files feed the U floor (m7's suffix), the Best-LR bias correction and the per-bin null offsets.
- *Fix:*
  - In `flight2_floor.score`, record each world file's sha256 in `out/flight2-floor.json`.
  - In `integrity()`, require the structure cache's md5 to equal the floor record's `structure_cache_md5`, and each
    world file's sha256 to equal its recorded one. Run this when H3 dropped no row; after a drop, the sealed `floorrun`
    files are the worlds and the manifest already covers them.
  - In `e3_null_rule`, assert for each world that `z["y"]` and `z["p_true"]` equal `FL.planted(df, fam, name, seed)` on
    the run cache, bit for bit. This is cheap: the draw is seeded. On a mismatch the result is `NOT READ: INTEGRITY`.

**M2. The S-H1 prediction's timing is not enforced** (`flight2_secondary.py` `sh1_prediction` lines 158-171;
`score_flight2.py` `reading`, line 761).
- **The rule.** A2.3: the sign file is "committed before RUN-OPEN", and "its prediction can never arrive after the
  data". A2.9: the file is not a run-open gate, because a secondary never blocks.
- **The code.** It accepts any committed file with `sign` -1 or +1, at reading time. A sign file first committed after
  the load is accepted, and so is one whose sign was changed in a later commit: `committed()` compares with HEAD only.
  By then half B's run cache, with cfa and hints, sits unsealed in scratch (by design, re-flight m7).
- **Must it be a run-open gate? No.** A gate would let a missing simulator file stop the flight, which A2.9 rules out.
  The check belongs in the scorer, and the reading must degrade to `S-H1: NOT READ (prediction)`.
- *Fix:* in the real reading, read the sign only if all of these hold, else NOT READ (prediction):
  - the file's first adding commit is an ancestor of the commit that first added `out/flight2-integrity/load.json`,
    which is the first record written after RUN-OPEN (the registration of record's own adding commit is the stricter
    choice and is also fine);
  - the file equals its first-added blob (`added_blob_equal`);
  - it is committed unchanged.

  Record which commit it was checked against in `prediction_basis`. Also, the code that recomputes H1_1101b at the
  bundle's setting is not among the 30 files. Pin it, or have the sign file record its command and code hashes.

**M3. The spacing null `SP_G2=0.0` does not switch spacing off: a failed retrieval still shrinks the half-life by
`SP_FAIL` .85** (`traces/untested_spread_flight2.py` `NEW_NULLS`, lines 47-50; A2.2's text).
- `world.space` (v7h) multiplies the half-life by `1 + SP_G2 sat (1 - R)` on a success. On a failure it multiplies by
  `SP_FAIL` (.85), unless `M1F` is on. `M1F` is 0 by default (world.py line 606, "NOT REGISTERED, default off"), and
  the bundle's setting does not set it. With `SP_G2=0.0`, successes leave the half-life unchanged but failures still
  shorten it. The null is "spacing gain off, failure shrink on", a half-life that only falls. It is not "a retrieval
  leaves the half-life unchanged".
- A2.2's sentence ("v7h's success and encoded-failure multipliers both become 1") is true only under `M1F=1`. The
  encoded-failure branch is `M1F`'s.
- *Fix:* `SP_G2=0.0,SP_FAIL=1.0`. Amend A2.2's row and sentence, and its null name, before G8 runs.
- **The other two new nulls do what A2.2 says.**
  - `FLOOR_FRAC=1.0` sets both floors to the peak: `max(theta0, peak)` and `min(1.0 x ROLE_FLOOR_FAM, 1) x fam_peak`,
    with ROLE_FLOOR_FAM 1.0. Neither theta nor familiarity decays: in `decay_to`, in `summer_use` (off) and in
    `_mem_decay` (off). Its only other reader is patterns.py's DF1 report.
  - `SUMMER_DAYS=0` removes the 84 calendar days at `SUMMER_AT` and leaves the v8f state step, which keys on the school
    day. Two side effects are disclosed under m7.

**M4. The rehearsals that G5-G8 certify are not tied to the code that will run, at the points the brief named**
(`score_flight2.py` `rehearse`, lines 943-976; `flight2.py` `g6_ok`, `g7_ok`, `g8_ok`).
- **G5 does not show `job_e3spread` or the side file working.**
  - By reading, `job_e3spread` makes the same calls as `preflight2.run_e3`: the same frame, the same `obs_from(df,
    df.correct)`, `set_retention("cur")`, `calibrate(..., item_pool, gap_term, **CAL_KW)`, `Att`,
    `run_filter(adf=True, decay_read=True, engine="own")`. Its `P` should equal the sealed E3's to 1e-9. And `p_k` at
    k = 1 is the filter's predictive.
  - But the self-tests check the 1e-9 reproduction on `estimator_spread.py`'s stored arrays, not on this job's.
    `rehearse()` does not require `state_estimator_spread.status == "computed"`. So the first time the job's
    equivalence is tested could be on half B, where a failure costs the secondary for good.
  - Likewise `rehearse()` does not require T-G, T-E and T-P to be READ, that is, the side file built in the run's own
    load.
  - *Fix:* require both in the G5 verdict. Also record in the G5 record that `load.json` `extra.built` is true.
- **G6, G7 and G8 records carry no code check.**
  - `g6_ok` and `g7_ok` check a verdict string and prior-first order only. `g8_ok` checks only that the files exist.
  - None of the code that writes `out/flight2-e3null-rehearsal-<corpus>.json` or
    `out/flight2-blr-assist17-rehearsal.json` is among the 30 files. So "the rule as coded passed its rehearsal" is not
    what the gate shows.
  - *Fix:* write G6 through `score_flight2.e3_null_rule` and G7 through `flight2_floor.score_worlds`, in pinned code.
    Have each record carry `code_sha256`, and check it with `at_code` against the files the rule lives in (for G6,
    `score_flight2.py` and `flight2_floor.py`; for G7, FLOOR_FILES). For G8, check each mechanism file's `setting`,
    `null` and `proxies` against the runner's constants.

## Minor

- **m1. A side-file failure is recorded, but not in the result.** `extra.built: false` and its `why` go to
  `load.json` and the committed `out/flight2-integrity/load.json`. The result says only `T-G: NOT READ (fields)`.
  *Fix:* copy `extra.built` and `extra.why` into `res["tertiary"]`. Also check that `rows-extra.npz`'s md5 equals
  `load.json`'s `extra.md5` in `integrity()`.
- **m2. s4.4's per-bin report omits "the bin's floor clauses on half B's worlds, report only".** `per_bin` prints the
  null offsets and the bias-corrected T, not the clauses. *Fix:* `LB.judge` on each bin's context (Best-LR), report
  only.
- **m3. m6's C note and the floor string are not in the .md.** A1.10 m6 says the floor string "in the result and the
  .md is followed by" the note. The result carries `floor_of_record.basis` and `real_c_note` separately, and
  `write_md` prints neither. *Fix:* add the floor string with its note to `strings()` (not judged) and to the .md.
- **m4. T-A's outcome definition.**
  - A2.4 says "a wrong first attempt on the next opportunity of the same combination (the next row not hint-first)".
    The code drops the pair when the next row is hint-first (`~hf[nx]`). It does not skip ahead to the next row that
    is not hint-first.
  - Both readings are defensible, and A2.4's half-A numbers were computed with the code's.
  - Mastery (3 consecutive CFA 1 with no hint, latched from the next row), the exposure arms (CFA 0, not hint-first,
    Hints >= 1 against 0), the matched OR and the positivity rule match the text.
  - *Fix:* state the code's definition in the amendment, or change the code.
- **m5. `prior_first` accepts any prior matching the glob and uses each file's first-ever adding commit.** A rehearsal
  re-run after an amendment, with the record edited in place, passes on the old prior. A1.8 requires a fresh prior for
  each rehearsal. *Fix:* name the prior per corpus (`prior-flight2-e3null-rehearsal-<corpus>-*.json`), and require its
  commit to descend from the commit that last changed the governing text, or at least to come after the record's
  previous version.
- **m6. The `awk` pass pattern (`NR==FNR{...;next}`) degenerates when the first file is empty.** It then reads the data
  file as the id list and emits nothing. `kept` and the poison targets are never empty here. *Fix:* assert a non-empty
  ids file before each pipeline.
- **m7. `SUMMER_DAYS=0`'s side effects, to disclose in A2.2.**
  - `SU3_monthly_sd_ratio` divides by `SUMMER_DAYS / 30.4` and becomes inf. It is not a flight-2 proxy, and the run
    completes.
  - With `SUMMER_USE` on (it is off), the summer-use window would collapse to the weekend after `SUMMER_AT`.
  - `calendar()` shifts every year-2 day by 84. That would re-key OCC_SD's per-day draws, but OCC_SD is 0 at this
    setting.
- **m8. Wording (the re-flight's n2, carried).** When run-open is open but the registration path differs, the loader
  says "flight2.run_open is shut". It still refuses.
- **m9. `job_floorrun` rebinds `$FLIGHT1_SCRATCH` to the structure cache** inside its own process, through
  `flight2_floor.libs()`, because that job never imports flight 1 first. This is harmless today: `planted_world` and
  the fit read no file. But it is a binding the record does not show. *Fix:* call `_frame()` first, as `job_e3` does.
- **m10. The E3 null records' `n_test_rows` is not checked per fold in `integrity()`.** The fields are present, but the
  cover is not checked, unlike the `cur` records.
- **m11. Region ordering (report only).** With U failing (MISSES) and all rows passing, `region` prints (b), not
  (e)'s "or the reverse". s5.1 is ambiguous. State it.

---

## Answers to the brief's questions

1. **compose_flight2 and the grammar.**
   - Retention leads.
   - Suffixes 1-2 are on readings only (not after `RETENTION NOT READ`).
   - The order is 1-7.
   - Secondary and tertiary are always present after a reading and never on the bare invalid string.
   - The grammar's suffix groups are literal with fixed formats. The twelve A2.7 mutations, and seven more, are
     refused (`--selftest-units`, PASS).
2. **e3_null_rule and ctx_judged.** As registered (Summary). The defect is the provenance of the truth arrays (M1), not
   the arithmetic.
3. **Per-bin pairing.**
   - [lo, hi) on every bin.
   - The short bins use the registered pairing (`ctx_for`), the long bins the uncapped one.
   - The masking order is as `ctx_for`.
   - The re-flight self-test keeps 28.0001.
   - Missing: the per-bin floor clauses (m2).
4. **e3spread.** Equivalent by reading. It is not yet exercised (M4).
5. **The loader.**
   - `build(with_outcome=False)` leaves out the {0,1} filter and every outcome array, and the six-field read is guarded
     twice.
   - With H3 = 0 the arrays equal the run cache's. This is rehearsed on half A, byte for byte.
   - In rehearse mode the poison `awk` precedes the drop.
   - No half-B outcome byte reaches Python in any mode. Pass 1 hands Python field 2, the learner ids of both halves,
     as the re-flight did.
6. **rows-extra.npz.**
   - It is listed only when built.
   - A failure leaves no file, does not fail the load, and is recorded (m1 for the result).
   - It is sealed by the manifest.
7. **The three new nulls.** `FLOOR_FRAC=1.0` and `SUMMER_DAYS=0` each switch off their mechanism, with m7's
   disclosures. `SP_G2=0.0` does not (M3). The runner that would run them cannot (B1).
8. **The S-H1 sign file.** It must predate RUN-OPEN, and must not change after. It should not be a run-open gate (A2.9).
   The scorer must enforce it (M2).
9. **T-A.** As registered, except m4's reading of "next row not hint-first".
10. **`NOT A VALID E3 RUN` stays bare.** Yes, in `compose_flight2` and in the grammar (the unit test refuses it with
    suffixes).
11. **Every gate refuses as registered.** Yes, in every state tried (Run, above). The only gaps are in what the G5-G8
    records prove (M4), not in the text-level gates.

**What would turn this into CODE CHECKED:**
1. Fix B1.
2. Fix M1-M4 in the same revision, with M3's amendment line. Preferably also m1-m3.
3. Re-run the self-tests and `--gate-selftest` at the new hashes, and update `out/flight2-code-selftests.json`.
4. A focused re-check of the diff, which then writes the final file with its pins. G5 then runs at those pins.

---

## Stage 2: focused re-check of Amendment 3's revision (7 Nov 2026, ~22:30 UTC)

Same checker. **Prior first:** `out/ledger/prior-flight2-codecheck-stage2-1107.json`, committed before the
diff was read: CHECKED .15, CHECKED WITH MINORS .35, NOT CHECKED .50.

**Read:** the diff..8ed8faf7 of the six changed pinned files (`flight2.py`, `flight2_loader.py`,
`flight2_floor.py`, `score_flight2.py`, `flight2_secondary.py`, `traces/untested_spread_flight2.py`), Amendment 3
(A3.1-A3.7) and `out/flight2-code-selftests.json`. The 30 files at HEAD equal A3.7's pins and the self-test record's
hashes. The re-flight's 20 are unchanged.

**Run** (2 cores, nice 19). Nothing that writes a tracked file was run in the real repository.
- `flight2.py --gate-selftest`: PASS, 36 of 36.
- In the scratch clone, reset to this revision:
  - `untested_spread_flight2.py --launch-selftest` ran in full: the spacing null and a base run at N 400 on spent seed
    0. All 14 checks PASS: the targets are stats JSON, no tagged output is left, and no tracked `out/patterns-*` file
    changed. The clone's tree is clean of tracked changes afterwards.
  - `working copy/g2cc/mock_new.py` covers the new checks. 14 cases ran, and 13 came out as the amendment registers:
    - `prior_first` accepts prior-then-record;
    - it refuses a re-written record with no fresh prior, and another corpus's prior;
    - it accepts a fresh prior followed by a new version;
    - `at_code` refuses a G6 record at old code;
    - G8's `record_ok` accepts the runner's own fields, and refuses a changed arm, N, seeds or setting, and another
      mechanism's file;
    - the g6 paths write only under `$FLIGHT2_SCRATCH`;
    - half B's run-open stays shut.
  - The 14th case did not come out as registered: it is N1 below.

### The stage-1 findings

- **B1. Fixed.**
  - Every run sets `TAG=f2utn-<m>`. The one tagged output, which is gitignored (`.gitignore` line 39), is checked to
    be stats JSON and moved into place. stdout goes to a `.log`.
  - The runner refuses to start on a changed tracked `out/patterns-*` file or a stale tagged output, and it checks
    again after the runs.
  - The reused arms are copied in, and are checked against revision 4's file. The launch self-test reproduces this.
- **M1. Fixed.**
  - `out/flight2-floor.json` records `world_sha256`.
  - `floor_world_integrity` runs inside `integrity()`, before any sealed file. It checks the structure-cache md5
    against the floor record (real run) and every world hash (real run). In both modes it checks each world's `y` and
    `p_true` against `planted()` on the run cache, bit for bit.
  - After an H3 drop, `reading()` checks the sealed `floorrun` worlds against `planted()` and stops at
    `NOT READ: INTEGRITY`.
- **M2. Fixed** as A3.4 registers it.
  - `sh1_sign_timing` requires all of:
    - a strict-ancestor first add before the first add of `out/flight2-integrity/load.json`;
    - equality with the first-added blob;
    - no uncommitted change.
  - `sh1_prediction` also requires `command` and `code_sha256`. The six scratch-repository cases pass in
    `--selftest-units`. It is not a run-open gate (A2.9). See n1 on the anchor.
- **M3. Fixed.** `SP_G2=0.0,SP_FAIL=1.0`, with A2.2 amended (A3.1).
- **M4. Fixed.**
  - `rehearse()` also requires the spread to read `computed`, T-G, T-E and T-P to be READ, and the rehearsal load's
    side file to be built.
  - G6 is written by pinned code (`flight2.py --g6`, then `score_flight2.g6_score`, which calls `e3_null_rule`), and
    `g6_ok` checks it with `at_code(G6_FILES)` and a per-corpus prior.
  - G7 is written by `flight2_floor.rehearse_bank`, and `g7_ok` checks it with `at_code(FLOOR_FILES)`.
  - G8 is checked field by field with `record_ok`.
- **Minors.** m1 (`tertiary.side_file`, and the side file's md5 in integrity), m2 (per-bin floor clauses, report only),
  m3 (`strings.floor_of_record`), m4 (stated, A3.6), m5 (`prior_first` by record version, per-corpus glob), m6
  (`_ids_nonempty`), m7 (disclosed, A3.1), m8, m9 (`_frame()` first), m10 and m11 (stated): all done as described.

### New in this revision

**N1 (major). The G6 targets bypass run-open, and take a cache path from an environment variable with no check of
which corpus it holds** (`flight2.py` `paths("g6-*")`, `G6_CACHES`, `run_open`, `main --job`;
`flight2_floor.rehearse_bank`).
- `run_open("g6-<c>")` returns open for any g6 target, and `paths()` takes `cache` (and `jobs` = `cache/jobs`) from
  `G6_CACHES`. For assist17 that is `$FLIGHT2_ASSIST17_CACHE`, unchecked.
- The mock set it to `$FLIGHT2_SCRATCH/algebra0607-B/cache`, and `paths("g6-assist17")` accepted it. Once that cache
  exists (after RUN-OPEN), the following run on half B outside the run's job list, its run-once records and its
  manifest:
  - `flight2.py --g6 assist17` fits E3 on half B's null worlds, using half B's real help column, and writes a tracked
    record labelled assist17. Its `cache_md5` would show where it came from, but nothing refuses it.
  - `--target g6-assist17 --job <any kind>`, for example `e3:cur:0` or `harness:Best-LR:0`, fits on half B's REAL
    outcomes. The harness kind writes into the run cache's own `a working note not in this repository` folder.
- Before RUN-OPEN no such cache exists, so half B is not reachable today. This is not a leak of a held-out outcome. But
  it is a documented command that fits a held-out corpus with no gate, the shape of the re-flight's B1. And G7's
  assist17 loader, still to come, will make this path live.
- *Fix:*
  1. For a `g6-*` target, `--job` accepts only `e3null:` jobs, and `jobs` lives under the g6 root, not the cache.
  2. `paths("g6-*")` and `rehearse_bank` refuse a cache that resolves under `$FLIGHT2_SCRATCH/algebra0607-B`, or whose
     `load.json` names algebra0607 half B. For assist17, require the cache's `load.json` to name assist17; the new
     loader should write that.
  3. Add both refusals to `--gate-selftest`.

**Minor.**
- **n1. The sign-timing anchor.**
  - The first commit of `out/flight2-integrity/load.json` comes when the records are committed (s7 step 7), or at the
    auto-commit's next pass, after the half-B cache already exists in scratch. So "strictly before that commit" is a
    little later than A2.3's "before RUN-OPEN".
  - A3.4 registers this anchor, and I offered it in stage 1, so the code matches its rule.
  - The adding commit of the registration of record (the open line) is exactly "before RUN-OPEN" and costs nothing.
    Switch to it when N1 is fixed.
- **n2.** `untested_spread_flight2.run`'s `finish()` lets the stats-JSON check raise out of `run()`. The other live
  runs are then not waited on, and the post-run tracked-file check is skipped. *Fix:* catch the exception, record it
  as that target's status, and carry on.
- **n3.** `g6_score` stamps the scorer's current hashes but does not check that each `e3null` job record ran at them
  (`code_sha256_start` and `code_sha256`, as `records_ok` does for the run).
- **n4. The gate self-test should get cases for the new checks.**
  - `--gate-selftest` still has its 36 stage-1 cases and none for the new checks.
  - Add `prior_first` by version (re-written record with no fresh prior; another corpus's prior; fresh prior then new
    version), `at_code` on G6 and G7, G8's `record_ok` (arm, N, seeds, setting, mechanism), and N1's two refusals.
  - `mock_new.py` shows they are all testable on temporary text and a scratch repository.
- **n5.** `bank_job` builds its frame from a cache that holds outcome arrays, with no `guard_cache`. That is correct for
  a spent corpus: only `STRUCT_ARRAYS` are taken, and the outcomes are planted. What guards it is N1's corpus check,
  not `guard_cache`.

**Not mine, noted.** G7, and G6's assist17 part, wait on the assist17 cache loader (A3.5). It comes for its own small
check, which should include N1's corpus check.

**Stage-2 verdict: NOT CHECKED: N1. The g6 targets bypass run-open and read an unchecked `$FLIGHT2_ASSIST17_CACHE`,
so pinned commands can fit half B's run cache outside the run's gates once it exists.** The fix is small and local
(N1's three steps, best done with n1-n4). Then re-run the self-tests, and do a short re-check of that diff only, which
writes the final file with the pins.

---

## Stage 3: re-check of Amendment 4 and the assist17 loader (7 Nov 2026, ~23:00 UTC)

Same checker. **Prior first:** `out/ledger/prior-flight2-codecheck-stage3-1107.json`: CHECKED .35, CHECKED
WITH MINORS .35, NOT CHECKED .30.

**Read:** the diff..0d4be7b6 of `flight2.py`, `flight2_floor.py`, `score_flight2.py` and
`traces/untested_spread_flight2.py`; all of `flight2_assist17.py`, against `flight1_bridge06.build_rows`, `sets` and
`rows`; A3.8 and A4; `out/flight2-assist17-cache.json`. No pinned file changed between and HEAD.
The 31 files equal A4.3's pins.

**Run** (scratch clone at an earlier commit, with `$FLIGHT2_SCRATCH` in scratch; nothing tracked was written):
- `--gate-selftest`: PASS, 50 of 50.
- `flight2_assist17.py --selftest`: PASS.
- `working copy/g2cc/mock3.py`: 14 cases, all as registered.
  - `g6_cache("assist17")` refused each of:
    - half B's cache folder;
    - a symlink to it;
    - a copy elsewhere whose `load.json` names half B;
    - a cache whose `load.json` names algebra0607 half A;
    - a cache with no `load.json`.
  - It accepted a `load.json` naming assist17.
  - `g6_cache("A")` refused a `load.json` naming half B, one naming assist17, and the fixed path pointed into half B's
    folder.
  - With the variable aimed at half B's cache, each of these refused:
    - `--target g6-assist17 --job e3:cur:0` (job kind);
    - `--target g6-assist17 --job e3null:...` (cache);
    - `flight2.py --g6 assist17`;
    - `flight2_floor.py --rehearse-bank`.

**The stage-2 findings.**
- **N1. Fixed.**
  - `g6_cache` runs on every g6 path, at call time: `paths("g6-*")`, and so `--g6`, `--job` and `g6_score`, plus
    `rehearse_bank`.
  - `job_allowed` limits a g6 target's `--job` to `e3null:`.
  - `jobs` lives under the g6 root.
- **n1. Fixed.** The sign file is now dated against the registration of record's adding commit.
- **n2. Fixed.** A bad tagged output becomes that run's status, and the run carries on to the post-run check.
- **n3. Fixed.** `g6_score` refuses `e3null` records not run at the current code, start and end.
- **n4. Fixed.** The gate self-test has 14 new cases.

**The assist17 loader.**
- **The copy matches `build_rows`.** Filter order, `cfa in {0, 1}`, KC not null, de-duplication on
  (learner, item, time), the 10-row flag, the stable sort, the encodings, Q (every tag an item carries), combo,
  first_try, opp, gap_days, the arrays and dtypes, rows.json and its md5s: all line for line.
- **Two mappings differ from KDD's, and both are disclosed.**
  - `first_step = original == 1`, the stratum the dry run's v3 port reads on assist17, in place of KDD's first step of
    a problem view.
  - `view` is the visit number to the problem. Since item = problem, `first_try` equals `view1`.
- **The `inc` approximation is disclosed and harmless for G7.**
  - `max(attemptCount - 1, 0)` can misread a row on a problem never answered correctly as hint-first.
  - G7 reads only `STRUCT_ARRAYS`, through `frame_from_arrays` in `bank_job` and `rehearse_bank`, so no outcome field
    is read.
  - In G6 it touches only assist17's U set and help column. That is a property of the rehearsal corpus, and it
    shrinks U slightly. It does not reach half B.
- **The refusals hold** (self-test): a wrong source MD5; an output outside `$FLIGHT2_SCRATCH`; an output in the
  repository; an existing output.

**(5) n5: no re-write needed.** No gate reads `out/flight2-assist17-cache.json`. Its
`built_code_sha256["flight2_assist17.py"]` equals the pin, because the loader is unchanged since the build. The four
other files that differ (`flight2.py`, `flight2_floor.py`, `score_flight2.py`, the runner) did not take part in the
build. Re-writing it is optional, for provenance only.

**Residual minors (not blocking).**
- **r1.** `g6_cache("assist17")` accepts any `load.json` corpus starting `assist17`, and does not tie the arrays to the
  committed build. *Fix, when next touched:* require `rows-main.npz`'s md5 to equal
  `out/flight2-assist17-cache.json`'s `md5.main`.
- **r2.** The G6 assist17 record should say, in its rule text, that `inc` is approximate there (A3.8 says so already).

**Stage-3 verdict: CHECKED WITH MINORS (r1, r2).** The final file `reviews/2026-11-07-flight2-code-check.md` carries the
registered line and the pins below. Any change to a pinned file voids it.

Final pins (31 files):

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
sha256 model/flight2.py bcc475364f68cfcabb0f33cfe9f2c290eb04b4351e203ae11ccb72bcbed581ba
sha256 model/flight2_loader.py f4396c97773420d8c4f92459cf5913b5b053cf299f97597dc5d2564638ac8256
sha256 model/flight2_floor.py eec7420ac755638bcbc459f74d5c79898adc69118a973d9d4f9856c00fbedb77
sha256 model/score_flight2.py 2b2b8306d7bedc20341276d41ba9ea8526a1191ebd22b144d259f526a77061f9
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841

---

## Stage 4: focused check of Amendments 5, 6 and 7 (8 Nov 2026)

Same checker. **Prior first:** `out/ledger/prior-g2-a5to7.json`, committed alone before the diff was opened:
CODE CHECKED .20, CHECKED WITH MINORS .45, BLOCKING .35; about 4 minors expected.

**Read:** the diff..418b548a of the pinned files (`flight2.py`, `flight2_loader.py`, `flight2_floor.py`,
`score_flight2.py`, and the new `flight2_rivals.py` and `flight2_decomp.py`); A5, A6 (with A6.4) and A7; the rival and
decomposition floor records; `out/flight2-code-selftests.json`. Nothing under the programme's private research folder was read. No half-B outcome
was opened. The half-B structure cache does not exist.

**Run** (nice 19, spent data only; no tracked file written):
- `flight2.py --gate-selftest` PASS, 51 of 51 (g6_cache refusals and r1 included).
- `flight2.py --closure-selftest` PASS: no unpinned module.
- `flight2_decomp.py --selftest` PASS (on spent half A), including the three checks that the amplitudes are >= 0 and
  every planted component is a drop.
- The size route's `read_size` on constructed inputs: eight cases (both halves within the limit and converged; half B
  missing; half B not converged; half A not converged with T inside the limit; R4 at -.0725; half B beyond the limit;
  NaN; convergence unknown). Each gave the registered word or NOT READ reason, and each string is in its grammar.
  Without the fields, R4 and R7 read NOT READ (fields).
- `floor_status` at the current code: rivals SETTLING IN and R5 pass, R1 fails. Decomposition `False` (FLOOR: FAIL).
  Both records are committed and at the current hashes.

**(a) Pins.** All 33 files equal A5.9/A6.3/A6.4/A7.3's final hashes and `out/flight2-code-selftests.json`'s.

**(b) The NOT READ routes fire, and none reaches the verdict except as registered.**
- R1 reads `NOT READ (floor)` from the committed record. R4 reads `NOT READ (size)` (half A -.0725 beyond .025).
- The decomposition reads `NOT READ (floor)`.
- The rival readouts touch only `secondary`, `tertiary` and the PASS suffix and wording. `riv_sfx` is passed only when
  `rstr` is a PASS. `compose_flight2` refuses a PASS without it. The grammar refuses it anywhere else (the A5.5 and
  mutations in `--selftest-units`).
- Every not-excluded rival, NOT READ ones included, is listed in A5.3's order (`rivals_block`).

**(c) The convergence clause.** The size worlds are fitted by `fit_world_iter` at max_iter 5,000 (`_fit_job`), with
`converged = all(iters < 5000)` on each half. `size_reading` checks convergence before size: `False` on either half
gives NOT READ (convergence), and unknown gives NOT READ (size). The half-A record shows every fold converged
(1,780-2,571 iterations).

**(d) The decomposition is report-only and labelled as registered.**
- It is computed in `rival_block` and stored in `secondary.decomposition` and `strings.DECOMPOSITION` only. No suffix
  or verdict path reads it.
- The string's term is `gap time (upper bound on forgetting)`. The leftover label names R1 (its floor failed), R2-R4
  and R8-R11, and that time is not separated from intervening practice, as A7.1 says.

**(e) The amplitudes fix.** `amplitudes()` takes each component's magnitude per unit amplitude
(`flight2_decomp.py`, `abs(...)`), then scales it to the mixture. The self-test asserts the amplitudes are >= 0, that
every planted component's truth contribution is <= 0 and that the total is < 0, for all three mixtures. It passed when
re-run here.

**(f) The floor worlds at max_iter 1,000, not converged on every fold.**
- Not a defect for a floor record. These floors calibrate a readout of the residual of Best-LR as flight 1's harness
  fits it on real data, and that fit is max_iter 1,000 too (`flight1_bridge06.job_harness`). A floor fitted otherwise
  would calibrate a different instrument.
- The records show it: the rival floors carry `converged: false`, and 0 of 60 decomposition worlds converged.
- It matters only where a fixed number is compared across fits (minor m3).

**(g) Closure.** No unpinned module. `flight2_rivals` and `flight2_decomp` import only pinned code and the standard
stack.

**(h) Refusals.** The g6_cache and run-open refusals are intact (gate self-test 51/51; run-open shut now). `g6_cache`
adds r1 (the assist17 md5 must equal the committed build's).

**The loader (A5.2).** `carry` is passed only by `structure()`. The run cache, H0 and G4 are unchanged, and the
re-flight half-A arrays are equal except the two carried fields. The two new fields are non-outcome, and both guards
accept them. The poison proof poisons every outcome field of the kept rows upstream of the cut and requires a
byte-identical cache. `guard_cache` accepts exactly the eight fields.

**Minor findings (none blocking):**
- **m1** `flight2_rivals.py:803`. `SFX_RIV` accepts repeated ids and any order (`R1, R1`). A5.5 says "in A5.3's order".
  The code emits the right order, so only the grammar is looser than the rule. *Fix:* an ordered, no-repeat
  alternation.
- **m2** `flight2_decomp.py:119` and `score_flight2.py:782`/`885`.
  - The decomposition's point estimate (`np.linalg.solve`) is unguarded. So is any exception inside `rival_block`. On
    half B either would end the reading as `FLIGHT 2 NOT READ: SCORER ERROR`, for readouts that are report-only or
    secondary.
  - This is registered behaviour (A2.5), and G5 exercises the path on half A.
  - Catching the exception and reading `NOT READ (positivity)` (or a new `NOT READ (error)`, by amendment) would cost
    nothing.
- **m3. Inconsistent bases for the size reference** (`flight2_rivals.py:101`, `:603`).
  - The reference deficit -.075 is half A's real Best-LR at max_iter 1,000. The size worlds it is compared with are
    fitted at 5,000. The difference is small: R4 -.0729 at 1,000 against -.0725 at 5,000.
  - The two passing contrast floors (SETTLING IN, R5) have no 5,000-iteration sensitivity line, unlike next answers'
    MAX_ITER 5000 disclosure.
  - Disclose both. No change to any reading.
- **m4** `flight2_rivals.py:447`, `flight2_decomp.py:172`. The floor records are checked at the hash of
  `flight2_rivals.py` (and `flight2_decomp.py`) only. The worlds also depend on `flight2_floor.fit_world`,
  `flight2_secondary.mastered` and flight 1's truth, so a change there would not void them. *Fix:* check them against
  `FLOOR_FILES` plus those two files.
- **m5** `flight2_rivals.py:770-791`, `flight2_decomp.py:305`. `--positivity A|B` rewrites a tracked `out/` record with
  no write-once refusal.
- **m6.** The DECOMPOSITION grammar allows `NOT READ (fields)`, which `read()` never emits. This is harmless.

**Stage-4 verdict: CHECKED WITH MINORS (m1-m6).** The final file `reviews/2026-11-07-flight2-code-check.md` now carries
the 33 pins below, so G2 holds at these pins. Any change to a pinned file voids it.

Final pins (33 files):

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
sha256 model/flight2.py 72217748587eec558df6e6a2b1fafe5f198e29b04fc1da0bd21f097979596d3f
sha256 model/flight2_loader.py 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7
sha256 model/flight2_floor.py e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf
sha256 model/score_flight2.py 7423347d0aa3b06c149e88b70162f33b6bf48f06487641a8e03ab622a5c560d2
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/flight2_rivals.py 03477f099003b5ee311dd50d3b2e4ad03a1c362f74ac2effded9d017f9114a64
sha256 model/flight2_decomp.py fe98990ed2be1918b02001471b1786bb4daf93e8ce989af8b1c986e472606e1d
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841

---

## Stage 5: re-check of the stage-4 minors fix (8 Nov 2026)

**Prior first:** `out/ledger/prior-g2-recheck.json`: CODE CHECKED .45, CHECKED WITH MINORS .35,
BLOCKING .20.

**Read:** the diff..70c54ab5 of `flight2_rivals.py`, `flight2_decomp.py`, `score_flight2.py`, the two floor
records and A7.4. No other pinned file changed. Nothing under the programme's private research folder was read, and no half-B outcome was opened.

**Run** (nice 19, spent half A only; no tracked file written):
- `score_flight2.py --selftest-errors`: PASS, 6 of 6. An exception was injected in turn into `FR.inputs`,
  `FR.rivals_block`, `FR.tertiary_extra`, `FD.read` and `FD.decompose`, and each read `NOT READ (error:
  RuntimeError)` where it sits. `reading()` calls `rival_block_safe`.
- `flight2.py --gate-selftest`: PASS, 51 of 51.

**Findings:**
- **m2. Fixed, and it cannot swallow a primary error.**
  - The only new `try` blocks are `rival_block_safe` (`score_flight2.py`), the two inner guards in `rival_block`
    (extras, decomposition) and `flight2_decomp.read`'s estimate.
  - `rival_block_safe` is called after the retention string is decided (`rstr`), and its result reaches only
    `secondary.rivals`, `secondary.decomposition`, `tertiary.rivals`, the PASS suffix and the PASS wording.
  - On an error every rival is listed as not excluded, so the PASS cannot be worded as forgetting: the conservative
    direction.
  - The guards catch `Exception`, not `BaseException`. So a seal refusal (`SystemExit` from `_sealed` or
    `RunSrc.extra`) still propagates to the scorer's own SCORER ERROR record.
  - All five injection points are real module attributes that the guarded code resolves at call time. `FD.decompose`
    is a global that `read` resolves, so replacing it reaches `read`'s own guard.
  - Note, not a finding: the self-test's "primary verdict untouched" check recomputes `retention_rule` on the same
    inputs, which is unchanged by construction. The structural guarantee is the placement of the `try`, confirmed by
    reading.
- **m1. Fixed.** `SFX_RIV` (`flight2_rivals.py`) is the alternation of the 63 ordered, repeat-free subsets. A repeat
  and a reversed pair are refused.
- **m5. Fixed.** `refuse_tracked` (`git ls-files --error-unmatch`) guards both `--positivity` writers.
- **m6. Fixed.** `NOT READ (fields)` has left the DECOMPOSITION grammar, and `NOT READ (error: <type>)` has joined all
  three grammars.
- **m3 and m4.** Disclosed in A7.4, as asked.
- **The floor records.** They were re-run, and they differ from their previous versions only in the code hashes,
  `run_utc` and scratch paths. Both are committed and `at_code` against the new `flight2_rivals.py` and
  `flight2_decomp.py` (…,…). Their verdicts are unchanged.
- **Pins.** All 33 files equal A7.4's table and `out/flight2-code-selftests.json`.

**Stage-5 verdict: CODE CHECKED.** The code check of record is re-pinned below.

Final pins (33 files):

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
sha256 model/flight2.py 72217748587eec558df6e6a2b1fafe5f198e29b04fc1da0bd21f097979596d3f
sha256 model/flight2_loader.py 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7
sha256 model/flight2_floor.py e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf
sha256 model/score_flight2.py 81f8bdb939134298d1c239484ffe7453357442c17e2e328f25a9cf50e2323a11
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py eb85bfc8bc8c02933c71efc98343cb37975424600b2fbab78dde0b24a2ce9e25
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/flight2_rivals.py 215f905ea770f6efb1cd360e0b02365b881e974cf1d46a01452dfff007b5ff91
sha256 model/flight2_decomp.py 3a02d557d5e4cf0150cacfd19e0ece04e137b98a45eb69f8f700941958094c52
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841

---

## Stage 6: focused check of Amendment 9 at its 34 pins (8 Nov 2026)

**Prior first:** `out/ledger/prior-flight2-a9-g2.json`, committed alone before the diff was opened:
CODE CHECKED AT 34 PINS .25, WITH MINOR FIXES .45, BLOCKING .30; about 4 findings expected.

**Read:** `git diff -- model/` (`flight2.py`, `flight2_rivals.py`,
`flight2_decomp.py`, `flight2_secondary.py`, `score_flight2.py` and the new `flight2_blrplus.py`), Amendment 9 and the
amended A2.5, and the three floor records. No pinned file changed between and HEAD. Nothing under the programme's private research folder,
no half-B outcome and no untouched KDD file was read, and no job ran on half B.

**Run** (1 core, nice 19, spent half A and fixtures only; nothing tracked was written):
- `score_flight2.py --selftest-errors`: PASS, 22 of 22. That covers five injections, and A9's two whole
  `reading()` runs on the half-A fixture.
- `flight2_blrplus.py --selftest`: PASS. `flight2.py --gate-selftest`: PASS, 51 of 51.
- `--closure-selftest`: PASS. In the scratch clone, with `import flight2_answerability` added to `flight2_blrplus.py`
  (an unpinned module), it read FAIL and named that file.
- A tie toy for `window_block`: two rows at the same second on one KC, a third at +100 s, and another learner.

**(5) Pins.** All 34 equal A9.9's table and `out/flight2-code-selftests.json` (`EVERY SELF-TEST PASS AT THE NEW PINS`).
The three floor records are committed and `at_code` against their own files.
- `BEST-LR+ FLOOR: FAIL`, so Best-LR+ is NOT READ (floor).
- `DECOMPOSITION FLOOR: FAIL`, so the decomposition is NOT READ (floor).
- Rival floors V3: SETTLING IN and R5 pass, R1 fails.

**(1) M1 guards.** In `reading()`, these run through `guarded` (score_flight2.py:974-1062):
- the spread, the pairing, S-H1, the tertiary readouts, both suffixes, the two comparators (each one), per-bin, dose,
  relearning and strata;
- the rival block and the decomposition, as before (`rival_block_safe`).

All of them come after `rstr` is decided, and none of their values is passed back into `retention_rule` or the
retention string. A guarded failure is never read as a result:
- every fallback carries `NOT READ (error: <type>)` in its own string;
- the spread's fallback status is not `computed`, so it adds no DEPENDS suffix;
- the S-H1 and tertiary suffix fallbacks read NOT READ.

The gaps are in m1.

**(2) Best-LR+.**
- `window_block` (flight2_blrplus.py:50) counts, per KC of the row's item, prior attempts and prior correct answers
  in (t - w, t] for w = 1 h, 1 d, 7 d and 30 d, plus Best-LR's own all-time counts (`kt_check.encode`, unchanged).
- The current row and every later row are excluded (index `< j` in the (learner·KC, time, row) order). Counts never
  cross learners.
- Ties: a row at the same second that comes earlier in file order is counted, which is what Best-LR's own `cumcount`
  does. The toy gave 1 h attempts [0, 1, 2, 0]. There is no strictly-earlier-timestamp rule (m4).
- The floor is wired: in `comparators()` the Best-LR+ entry reads `NOT READ (floor)` unless `BP.floor_status`, which
  is committed and at the current `flight2_blrplus.py`, reads PASS. Here it reads FAIL.

**(3) e3nogap.**
- It is a sealed job (`outputs`, `expected` and `records_ok` cover it), with `arms` off, `gap_term=None` and its own
  stem.
- It is read only through `_sealed` in `RunSrc.e3nogap`, and its only output is `secondary.comparators` and
  `pass_wording()["beside"]`.
- `core()` reads `e3-cur-*` only. No path reaches the verdict or a suffix.

**(4) Registered text.**
- R6 is in UNTESTED, and the secondary rivals are SETTLING IN, R1, R4, R5 and R7.
- R7's string names "(Monday main effect)".
- The suffix head is `RIVALS NOT EXCLUDED AS THE WHOLE DROP` with `UNTESTED: R2, R3, R6, R8, R9, R10, R11`. The grammar
  refuses the old head and R6 in the list.
- The PASS wording's lead is A9.4's word for word, with the mixing bounds and the comparators beside it.
- The decomposition labels are A9.7's, and its prediction is withdrawn.

**Findings (minor fixes, none blocking; none can change the retention string):**
- **m1. A2.5 as amended promises more than the code does.** A2.5 now says any failure in secondary or tertiary code
  reads `NOT READ (error)` and the verdict stands. But four pieces of secondary code are still unguarded:
  - Next answers and false mastery, which are SECONDARY under A2.1. They are computed in `core()`
    (score_flight2.py:473, :495), before the retention string. A failure there still ends the reading as
    `FLIGHT 2 NOT READ: SCORER ERROR`.
  - `pass_wording` (on a PASS; :1047).
  - `replication_record` (:1039).
  - `region`.

  The fix is text or code:
  - Text, preferred: amend A2.5 or A9.1 to say that next answers and false mastery, computed with the harness in
    `core()`, remain scorer errors, as in every earlier flight.
  - Code: guard `pass_wording`, `replication_record` and `region` as well.
- **m2. Run 2 of `--selftest-errors` cannot tell whether the two suffix guards fire** (score_flight2.py:1983). With the
  pairing also raising, S-H1 and the tertiary readouts already read NOT READ (error), and their genuine suffixes equal
  the fallbacks. *Fix:* a third run that raises only in `sh1_suffix` and `tertiary_suffix`, with S-H1 and the tertiary
  readouts read.
- **m3. The pairing guard drops its exception** (score_flight2.py:995: `lambda why, e: None`). S-H1 and the tertiary
  readouts then report `error: RuntimeError` ("pairing failed"), and the original type and message are lost. *Fix:*
  keep `why` and `repr(e)` and pass them on.
- **m4. Best-LR+'s window counts include same-second rows that come earlier in file order** (flight2_blrplus.py:50),
  as Best-LR's own counts do. The windows are (t - w, t], not strictly earlier. This is consistent and not a leak of
  the row's own or a later outcome, but A9.6 should say so.

**Stage-6 verdict: CODE CHECKED WITH MINOR FIXES (m1-m4).** The code check of record is not re-pinned in this stage; it
still holds A7.4's 33 pins, so G2 reads shut at the current files. m1 and m4 can be met by text alone. If m2 and m3 are
deferred or fixed, a short re-check re-pins it: 34 files, or the fixed hashes.

---

## Stage 7: re-check of Amendment 10 (9 Nov 2026)

**Prior first:** `out/ledger/prior-flight2-g2s7.json`, committed alone before anything ran:
CODE CHECKED AT A10 PINS .60, WITH MINOR FIXES .30, BLOCKING .10.

**Read:** `git diff..b960a496` of `flight2_decomp.py` and `score_flight2.py` (the only pinned files that
changed), A10.1-A10.3 and the amended A2.5, A9.1, A9.3, A9.4, A9.6 and A9.7. No pinned file changed between 
and HEAD. Nothing under the programme's private research folder, no half-B outcome and no unopened KDD file was read.

**Run** (at most 3 cores, nice 19, spent half A and fixtures; nothing tracked written):
- `score_flight2.py --selftest-errors`: PASS, 30 of 30. That covers five injections and runs 1, 2 and 3. Run 3
  shows each suffix guard firing on a reading where S-H1 and the tertiary readouts were read, and run 2 shows the
  pairing's injected message reaching S-H1 and the tertiary block.
- `flight2_decomp.py --selftest`: PASS (with the new label check).
- `flight2.py --closure-selftest`: PASS, no unpinned module.
- A direct call of `write_md` with the `pass_wording` fallback (see n1 below).

**(a) Stage-6 minors.**
- **m1. Met.** A2.5 (line 1259) and A9.1 now say that next answers and false mastery, computed with the harness in
  `core()`, stay scorer errors. `region`, `replication_record` and `pass_wording` are guarded (score_flight2.py:1062,
  :1064, :1076). The region and replication fallbacks are in their grammars. But see n1 for the `pass_wording`
  fallback.
- **m2. Met.** Run 3 raises only in the two suffixes. S-H1 and the tertiary readouts are read, the genuine suffixes
  differ from the fallbacks, and the composed suffixes (`res["suffixes"]`) are the fallbacks.
- **m3. Met.** The pairing guard keeps `why` and `repr(e)`. S-H1 and every tertiary readout read the pairing's own
  error type, with its message and `failed_in`.
- **m4. Met.** A9.6 states that the windows are (t - w, t] (line 2397).

**(b) Side readouts and the one-time scoring.** No side readout can change or block the retention string, and the
three runs show every guarded part reading NOT READ (error) where it sits. One gap remains after the reading, n1.

**(c) The decomposition floor record** is committed and `at_code` against `flight2_decomp.py` (…) and
`flight2_rivals.py`. Its diff from the A9 version is the two code hashes and `run_utc` only: `DECOMPOSITION FLOOR:
FAIL`, unchanged. **I did not re-run the floor.** At 3 cores it is about three hours of Best-LR fits, and the record's
hash and its field-for-field equality with A9's were checked instead. The rival and Best-LR+ floor records are also at
their files' hashes.

**(d) Pins.** All 34 match on disk at an earlier commit (HEAD is the same for every pinned file):
- `flight2_decomp.py` is …aa92 and `score_flight2.py` is …9eea;
- the other 32 are A9.9's;
- `out/flight2-code-selftests.json` and `out/flight2-score-selftest.json` are at these hashes.

**(e) Closure.** Clean.

**Finding (minor fix; it does not change or block the verdict):**
- **n1. The `pass_wording` fallback is not shape-compatible with `write_md`** (score_flight2.py:1078 against :1186).
  - The guard's fallback is `{"wording": "NOT READ (...)", "error": ...}`. `write_md` reads
    `res['pass_wording']['m50_line']` unconditionally whenever `pass_wording` is set.
  - So on a PASS whose `pass_wording` raised, `score()` writes `out/flight2-RESULT.json` in full, with the verdict, and
    then `write_md` raises `KeyError('m50_line')` (shown by direct call) at :1257, outside the scorer's try.
  - The .md is never written, and the scorer exits with a traceback after the one-time reading. The reading itself is
    kept.
  - *Fix:* give the fallback an `m50_line` (for example `"not computed"`) and a `beside`, or have `write_md` use
    `.get`. Add the case to `--selftest-errors` (raise in `pass_wording` on a PASS fixture, then call `write_md`).

**Stage-7 verdict: CODE CHECKED WITH MINOR FIXES (n1).** The code check of record is **not** re-pinned. It still holds
A7.4's 33 pins, so G2 stays shut. Once n1 is fixed (a one-line change to `score_flight2.py`), a one-file re-check
re-pins it to the 34 files at the new hash.

---

## Stage 8: one-file re-check of Amendment 11 (record; 9 Nov 2026)

**Prior first:** `out/ledger/prior-flight2-g2s8.json`, committed alone before anything ran:
RE-PINNED .80, WITH MINOR FIXES .15, BLOCKING .05.

**Read:** `git diff..08b192b6 -- score_flight2.py` (the only pinned file that changed; nothing pinned changed
after an earlier commit) and A11. Nothing under the programme's private research folder, no half-B outcome and no unopened KDD file was read.

**Run** (nice 19, spent half A and fixtures only; nothing tracked written):
- `score_flight2.py --selftest-errors`: PASS, 34 of 34. That covers five injections and runs 1-4. In run 4 the
  retention rule is forced to PASS and `pass_wording` raises. The fallback carries `wording` (NOT READ (error)),
  `beside` and `m50_line`, `write_md` writes RESULT.md with the fallback wording, every string stays in the grammar,
  and `write_md` tolerates a `pass_wording` with neither field.
- `flight2.py --closure-selftest`: PASS, no unpinned module.

**(a) n1 is met.**
- `pass_wording_fallback` (score_flight2.py:619) builds the fallback in `pass_wording`'s shape. Its `beside` is itself
  guarded.
- `m50_line()` (:613) is shared by the wording and the fallback.
- `write_md` reads `wording` and `m50_line` with `.get` (:1206-1209).

**(b) Nothing outside n1 changed.** Besides the docstring, the diff holds:
- the `m50_line` helper, whose output equals the old inline line;
- the fallback, and its use at the guard (:1098);
- `write_md`'s `.get`;
- run 4 and `_md_tolerant` in the self-test.

No primary rule, threshold, string or other readout changed.

**(c) Pins.** All 34 match on disk.
- `score_flight2.py` is 43e42c375980ed4fa7f1ec2e36e9bbf883160edf8418d9137c3164f919da85ab.
- The other 33 are A10's.
- `out/flight2-code-selftests.json` (`EVERY SELF-TEST PASS AT THE NEW PINS`) and `out/flight2-score-selftest.json`
  (`SCORE SELF-TESTS: PASS`) are at these hashes.

**(d) Closure.** Clean.

**(e) Floor records.** I re-ran none. Each record is committed and sits at its own files' hashes:
- `out/flight2-decomposition-floor.json` (FAIL; `flight2_decomp.py`, `flight2_rivals.py`);
- `out/flight2-rival-floors.json` (V3: 2 of 3 contrast floors pass; `flight2_rivals.py`);
- `out/flight2-blrplus-floor.json` (FAIL; `flight2_blrplus.py`).

**Findings:** none.

**Stage-8 verdict: CODE CHECKED AT A11 PINS (RE-PINNED).** The code check of record,
`reviews/2026-11-07-flight2-code-check.md`, now carries these 34 pins and its single `Verdict: CODE CHECKED` line, and
`flight2.pins()` reads "pinned files match the code check".

Final pins (34 files):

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
sha256 model/flight2.py 8f0ec302f18fcfd8654c171b806ef22d9259a7acb26d8da818cc5c42ae923e8e
sha256 model/flight2_loader.py 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7
sha256 model/flight2_floor.py e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf
sha256 model/score_flight2.py 43e42c375980ed4fa7f1ec2e36e9bbf883160edf8418d9137c3164f919da85ab
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py 4c4f08a5d1c48675cd8a76c7913e6e6ebc2c53580eba03013c400560c0aa3fc7
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/flight2_rivals.py 3c08a2102888b7a8c947d88fe22efc0eff4d1ac49b3f3f417f38725048c6f058
sha256 model/flight2_decomp.py 0de8b0dfb6fc7b0ceae38077fa8cd4f3c00084743fbcd54b8bdc33818cf3aa92
sha256 model/flight2_blrplus.py 5ce9a24ec122148921406693f078d731989cbe26f022d1cae9c7deab2f8d7094
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841
