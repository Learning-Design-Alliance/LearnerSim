# Flight 2 read-open amendment: outside code check of the complete pinned set at the branch head (2026-11-17)

**SUPERSEDED (coordinator hold, 17 Nov):** this is a check of an earlier commit, the branch head before the PROCESS 46 review's
fixes (reviews/2026-11-17-flight2-readopen-amendment-review.md,: B1, B2, conditions 1-4) land in flight2.py.
One of the three checker calls is spent here; the check of record is to be made at the new head, with the review's
condition 5 (`--gate-selftest` from the main checkout, `flight2_readopen_selftest.py`). Finding A and limits L6-L7 below
are passed to the drafter to fold in with those fixes.

Code checker: openai/gpt-6-sol through shared/llm.py (served model openai/gpt-6-sol; provider Azure;
provider pinned, zero data retention; generation gen-1794952139-WwKM6uO7rxNDNBzt0tsz). A model family other than the authors'
(Claude, OpenAI's); no part in the work; blind: sent the registration, the amendment, the diff and the changed code only
(no prior, no verdict string, no review, no earlier check, no conclusion of mine). One call (of at most three), seed 482,
temperature 0.2, max_tokens 24000, finish stop. Prompt sha256
781b03449d38dcd06197aa786b81dcc7590d507f5fa746c67f91a7f1af9141c7. Usage: {"prompt_tokens": 138486, "completion_tokens": 8606, "total_tokens": 147092, "cost": 0.4322735, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 138483, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.4322735, "upstream_inference_prompt_cost": 0.3462135, "upstream_inference_completions_cost": 0.08606}, "completion_tokens_details": {"reasoning_tokens": 8004, "image_tokens": 0, "audio_tokens": 0}}.
Files sent (sha256 of the text as sent; flight2.py and the self-test line-numbered):
sha256-sent REGISTRATION.md 786d27d12466541e20a6bca7c715f221abdd0a71f8237f49ea4a12a884858803
sha256-sent AMENDMENT.md aeaa7708664c5ed38c41cf9b7b9de1e24a4132e46e4f02ddfab680802a3d46e0
sha256-sent flight2.diff 32f5607e81757bcb1af353e3acb7f75414dc959b20553495aec341d3e810eac2
sha256-sent flight2.py c2c87389de89869afee4322387243740b8ce39c673bf63723f5dc1b14d6f4ef2
sha256-sent flight2_readopen_selftest.py 8a65848d3c31e5d43bf22c18b56ce2621d222f48659467eba05251b0b5b7ed07
(REGISTRATION.md is reviews/2026-11-17-flight2-registration.md and AMENDMENT.md is
reviews/2026-11-17-flight2-readopen-amendment.md, both at an earlier commit; flight2.diff is `git diff origin/main --
flight2.py`, identical to the diff from the merge base; flight2_readopen_selftest.py is a new file, so its diff
is the whole file and was sent once. The branch's three prior files, also new, are ledger predictions, not code, and
were not sent.)

Checked by an agent (Claude) with no part in the amendment, its priors or its self-test. Prior:
out/ledger/prior-flight2-readopen-codecheck.json (committed alone on main and pushed before any self-test run
or checker call; P(CODE CHECKED) 0.25). Nothing sealed was opened or listed: nothing under $FLIGHT2_SCRATCH/algebra0607-B/
or out/sealed/, no RESULT file, nothing private; no half-B job, no score_flight2.py, no flight2.py --run, --job
or --read. The worktree was read, never edited (`git status` clean before and after).

Bears on: (the amendment), (G5 from a half-A extract), (R8, G6 at flight2.py's run-time pin); PROCESS
48 and PROCESS 49 (1); the G2 code check of record that G2 and G5 need (cascade item 1 of the amendment).

## Code under check

Branch `flight2-readopen-amendment` at an earlier commit (origin), worktree read only. Against
origin/main (when the check started) the branch changes one pinned file, model/flight2.py
(+402 -36; sha256... -> 2c9f71ec8a53c47ca97e0b2d151e3d065485f31c785874d582a5aec39fdfbdac), and adds
flight2_readopen_selftest.py (unpinned; nothing imports it), the amendment text and three priors. flight2.PINNED itself
(38 files) is unchanged by the diff.

## Unchanged pinned files: each equal to its pin in reviews/2026-11-16-flight2-code-check.md

I read the 11-16 check the way flight2.pins() reads it (the regex `^sha256 (\S+) ([0-9a-f]{64})\s*$`, last line per
path). That file is byte-identical on the branch and on origin/main. **All 37 PINNED files other than flight2.py equal
their pins, and so does flight2_g6prior.py**; flight2.py alone differs, as R2 allows. This is the property R2 and R8 rely
on. closure() on importing flight2 at the branch head: [].

| file | sha256 at an earlier commit | 11-16 pin |
|---|---|---|
| model/reflight.py | `777158a22cab01bb...` | equal |
| model/score_reflight.py | `ca462e3e0f087cb9...` | equal |
| model/reflight_loader.py | `fafedf15992ac7d9...` | equal |
| model/reflight_split.py | `4edf31eabfb43b5e...` | equal |
| model/preflight2.py | `ae70b90aaac4b296...` | equal |
| model/score_preflight2.py | `1988a681961fce5d...` | equal |
| model/estimator.py | `c483ff061a3f8d21...` | equal |
| a separate study | `c9ba9baa90166b7b...` | equal |
| a separate study | `71ad75ea32991fe4...` | equal |
| a separate study | `7434c66f3022b76e...` | equal |
| a separate study | `8a337f15272691d4...` | equal |
| a separate study | `86f0919073a9dbb3...` | equal |
| a separate study | `ac79cb17724865dd...` | equal |
| a separate study | `992aa5e9d24cf793...` | equal |
| a separate study | `40379fff754a5786...` | equal |
| model/reflight_rehearsal.py | `e515232b893ca2ad...` | equal |
| shared/paths.py | `80f7dfd393ef6275...` | equal |
| shared/stats.py | `b4564aa94b01f727...` | equal |
| a separate study | `c4de053ff1ac0a00...` | equal |
| the guessing-gaming study | `5a932fb60c3376c2...` | equal |
| model/flight2.py | `2c9f71ec8a53c47c...` | DIFFERS (`302861d646fcbc6d...`) |
| model/flight2_loader.py | `146492759180a0c8...` | equal |
| model/flight2_floor.py | `e860cfa20f092be7...` | equal |
| model/score_flight2.py | `045af0fe2a78a17b...` | equal |
| model/flight2_relearning.py | `cd1004d21028e3cf...` | equal |
| model/traces/untested_spread_flight2.py | `cb14a9192db7d103...` | equal |
| model/flight2_secondary.py | `4c4f08a5d1c48675...` | equal |
| model/flight2_assist17.py | `f87b5da897e27c87...` | equal |
| model/flight2_rivals.py | `3c08a2102888b7a8...` | equal |
| model/flight2_decomp.py | `0de8b0dfb6fc7b0c...` | equal |
| model/flight2_blrplus.py | `5ce9a24ec1221489...` | equal |
| model/flight2_e3worlds.py | `e0bb2619b6969432...` | equal |
| model/flight2_roster.py | `c454d047852b5626...` | equal |
| model/flight2_a12_recovery.py | `462a8890aa7a6c02...` | equal |
| model/diag/g6_slopes_offset.py | `63a81693334d88a7...` | equal |
| model/reflight_floor_v3_rehearsal.py | `f34f4fc018cd88bf...` | equal |
| model/reflight_floor_v3_longbins.py | `77f48fcfba42efa3...` | equal |
| model/reflight_halfa_structure.py | `d0bb2b92a1a754e8...` | equal |
| model/flight2_g6prior.py (pinned by the 11-16 check, not in PINNED) | `619aa68a2df2be1f...` | equal |

## Runs (worktree, nice 19, one core)

- `python3 flight2_readopen_selftest.py`: `SELF-TEST: PASS`, n 43, false [] (exit 0; 10 min 50 s). The drafter's
  43 of 43 reproduces.
- `python3 flight2.py --closure-selftest`: `closure_selftest: PASS`, unpinned [] (exit 0).
- Decoy reproduction of finding A below (working copy only; flight2.SCR2 pointed at an empty temporary folder; mock
  half-A ids generated with the loader's half rule and the word DECOY; deleted afterwards): a mock extract holding
  exactly _extract_files passes extract_check (`extract: 13 files, half A only (5 learners)`); after the two
  `_attempt(P, "load", ...)` calls load() makes on a fresh build, the attempts log sits at
  `run/integrity/attempts.ndjson` and extract_check returns `(False, "the extract does not hold exactly the expected
  files (extra: ['run/integrity/attempts.ndjson'], missing: [])")`.
- Decoy for limit L7 below: readopen_runtime given the 11-16 pins with reflight.py's removed (flight2_g6prior.py still
  present) raised `KeyError 'model/reflight.py'` instead of returning a refusal.

## The model's findings (verbatim)

> **No. The extract check can approve a file containing half-B learner data.**
>
> | Severity | Function and lines in `flight2.py` | Concrete input or history | Effect |
> |---|---|---|---|
> | **BLOCKING** | `extract_check`, 1201–1231; `build_extract`, 1234–1257; `verify_extract`, 1262–1276 | Prepare an otherwise valid half-A cache with no jobs, sealed outputs or manifest, but append a known half-B learner ID to `run/logs/load.log` before `--extract`. `load()` returns when its cache and integrity load records already exist (1592–1594). `extract_check` hashes the log but applies the half rule only to `.txt` files and checks only `user_id` in three NPZ files. The extract is recorded and subsequently verifies with the half-B ID inside it. Likewise, an NPZ can contain a half-B row or ID in an unchecked array while its `user_id` indexes an A-only users list. | **OPEN**: an extract that is not half-A-only can be approved and copied to the rented machine. The self-test’s B-ID mutations cover the checked text files, not these cases. |
> | **MINOR** | `verify_extract`, 1268–1276; `extract_check`, 1229–1230 | Commit an extract record with the correct `code_sha256` and `files`, but omit `loader_sha256` or set it to `000…000`, and give it incorrect `learners` counts. With otherwise valid files, verification returns true: it compares neither recorded field with the loader hash or counts it just derived. | **OPEN**: a falsely described extract record verifies. The file hashes and half-rule checks still apply, so this finding alone does not demonstrate half-B data leaving. |
>
> **No defect found** in R1–R3’s run-time pin identification, job/load-record comparison or exact one-module allowance; the other targets retain `_records_check`’s no-allowance rule. R4’s child calls the same `untested_spread_flight2.record_ok`; its startup, exit, answer-shape and individual-record failures refuse. `_gates(walk=False)` preserves the former ordered, short-circuiting half-B checks. R5’s rehearsal enforces G8 and compares job `gate_modules` with a committed, current-code probe; its stated G14 and loader-path limits remain limits, not an additional acceptance defect found here. R8 permits the alternative hash only for `flight2.py`; the diff changes G6 fit-job records and CLI measurement, not their fits, inputs or sealed outputs. I found no other change to what RUN-OPEN or READ-OPEN accepts.
>
> MODEL VERDICT: NOT CHECKED: R6 extract_check can approve an extract containing half-B learner data

## Adjudication against the code (flight2.py line numbers at an earlier commit)

1. **Model BLOCKING, "extract_check can approve an extract containing half-B learner data": NOT A DEFECT of the coded
   rule; recorded as limit L6, with a hardening recommended in the same fix as A.** extract_check (1201-1231) does
   exactly what R6 lists: the exact file set, the half rule on every id in kept-ids.txt and users-*.txt, and user_id
   indexing in the three rows-*.npz. It does not itself read load.log, the json files or the npz arrays other than
   user_id. The model's route needs one of two things. (a) Half-B content placed by hand into the rehearsal folder
   before `--extract` (its example appends a known half-B id to run/logs/load.log), which load() would then not
   overwrite because it returns early when cache/load.json and integrity/load.json exist (1592-1594), and which
   build_extract does not refuse (1241 refuses only jobs, sealed and manifests). That is an operator writing half-B
   data on purpose, and no check here can stop an operator who holds half B; it is not reachable from the pinned code.
   (b) A loader defect. The pinned flight2_loader.py, which load() runs (R6 step 4), keeps only half-A ids in pass 1
   (lines 155-156), filters the rows by that list with awk, and asserts in pass 2 that the learners reaching the
   parser equal the kept half and meet no dropped id (289-293); its npz arrays carry user_id indices, items, combos and
   times, not learner ids (reflight_loader.py:216); its log lines (267, 310, 457) print counts and md5s only. The loader
   is at its run-time pin and G4 rehearsed its half-A output. So the extract built by `--extract` from a fresh folder
   is half A by construction and by the id check. Limit L6: extract_check binds the id lists and indices, not the
   other files' content; it relies on the cache having been written by the pinned loader through load(). Recommended
   with A's fix: build_extract refuses when P["cache"] or P["integ"] already exists, so load() always builds the
   extract itself.
2. **Model MINOR, verify_extract ignores the record's loader_sha256 and learners counts: NOT A DEFECT.**
   flight2_loader.py is in PINNED, and verify_extract (1262-1276) requires the record's code_sha256 to equal
   code_hashes() now, which carries the loader's hash; loader_sha256 is a redundant copy. The counts are a function of
   the files, whose recorded sha256s are compared one by one (`now["files"] != rec.get("files")`). A hand-edited count
   in a committed record misdescribes it but changes nothing that is read.
3. **Model "no defect" items: CONFIRMED by my reading.** R1-R3: readopen_runtime (1069-1105) re-derives the single add
   of load.json, the ancestor test, the one code check in an earlier commit^'s tree, unchanged by that commit, its text hash,
   its verdict line and a pin per PINNED file; records_ok's half-B branch (995-1015) then requires every record at the
   run-time pins and accepts only [] or exactly [traces/untested_spread.py] (_records_check's clean(), 1018-1050), and
   leak_ok (1108-1125) binds that file by sha256, by blob on disk and at HEAD, by no commit since an earlier commit, and by no
   uncommitted change; every other target keeps allow=(). R4: _g8_child (825-842) runs the same record_ok under -I and
   every failure (start, exit, line count, shape, order, a record false) refuses. _gates(walk=False) (919-969) returns
   exactly what the old run_open returned on each G1 branch and evaluates the same list in order with the same
   short-circuit. R8: `also` applies to AMENDED_FILE only and only with the pin readopen_runtime derives; the diff's
   G6-adjacent hunks add `gate_modules` to four record writers and measure it around run_open in the --job branch
   (which still returns at once for a g6 target); null_worlds, e3_null_worlds, job_list, outputs, expected, paths,
   g6_cache, _frame and g6() are untouched (L5's reading holds).

## Findings the model did not raise (mine)

A. **BLOCKING: `--extract` (build_extract) can never write the extract record, so G5 as R5-R7 define it cannot be
   made.** build_extract (1234-1257) calls load(P, None) (1250) on a fresh rehearsal folder. load() appends to the
   attempts log through reflight._attempt (flight2.py 1618 `_attempt(P, "load", "start")` and 1638
   `_attempt(P, "load", "done", ...)`; reflight.py:466-470 writes P["integ"]/attempts.ndjson). For rehearse-A,
   P["integ"] is `<rehearse root>/run/integrity` (paths, 278-282), inside the extract's base. _extract_files (1196-1198)
   lists run/integrity/load.json but not run/integrity/attempts.ndjson, and extract_check requires the files under base
   to be exactly that list (1210-1213). So the first `--extract` refuses on the extra file; a second one finds the cache
   present, load() returns early, and the attempts file is still there, so it refuses again: every time. Reproduced on
   a decoy (Runs above). It fails closed (it refuses, it opens nothing), but it is not a limit in PROCESS 49 (4)'s sense:
   it refuses the only route the amendment gives to the extract, so out/flight2-g5-extract.json cannot be written,
   `--target rehearse-A --run` refuses without it (run(), 1753-1757), G5 cannot be made, and READ-OPEN stays shut. The
   self-test's E1-E6 check extract_check on a hand-built mock and never run build_extract, which is why 43 of 43 pass.
   Fix (flight2.py, outside every function G6 runs or reads, so R8 still covers G6): either list
   run/integrity/attempts.ndjson in _extract_files (it holds job names, statuses, times and seconds only) or have
   extract_check ignore it, plus a self-test that runs build_extract's sequence with load() stubbed to make the real
   _attempt calls. Cost: a re-check of flight2.py by this route; no long run is voided (G5 has not run at these pins;
   G6 is not re-run under R8).
B. **Limit L7 (fails closed): readopen_runtime's `if set(pinned) < set(PINNED)` (1100) is a strict-subset test**, so a
   pin dict that lacks a PINNED file but carries a key outside PINNED (as the 11-16 check carries flight2_g6prior.py)
   passes it and raises KeyError at `pinned[p]` (1102) instead of returning a refusal (reproduced above). Unreachable
   where it gates: records_ok receives pins() only after pins() has passed (every PINNED path present); in run_open G2
   (pins) refuses before G6 calls it; in the walk the exception is caught and recorded. Suggested in the same edit:
   `if not set(PINNED) <= set(pinned)`.
C. **Limits stated by the amendment, confirmed as fails-closed:** gate_modules compared between the probe (here) and the
   rented machine's jobs refuses on any difference in walk outcome or installed packages (L2); G8's child under -I
   drops the user site, so a machine whose yaml lives there refuses G8. R7 ("the first run to finish with every check
   true counts") is a rule of conduct, not code, as the amendment says.

## Note on the file name of the code check of record

pins() calls find_one("*-flight2-code-check.md") and requires exactly one match. The name proposed for this check's
pass file, reviews/2026-11-17-flight2-readopen-code-check.md, does not match that pattern (it ends
"-readopen-code-check.md"), so on the branch pins() would go on reading 2026-11-16-flight2-code-check.md, whose
flight2.py pin no longer equals the file, and G2 would refuse. The amendment's cascade item 1 says the new
check "replaces 2026-11-16-flight2-code-check.md in the tree" (as the 16 Nov check replaced the 7 Nov one by `git mv`).
When the re-check passes, its file should be a `git mv` of the 11-16 file to a `*-flight2-code-check.md` name on the
branch; readopen_runtime reads the run-time check from an earlier commit^'s tree, so moving it breaks nothing there. This record's
own name (`-readopen-xfam-check.md`) matches none of flight2.py's find_one patterns.

## Pins at the branch head (flight2.PINNED, 38)

sha256 model/reflight.py 777158a22cab01bb2f055e45d672013768e62e381706fd1136e0e8768c0ed073
sha256 model/score_reflight.py ca462e3e0f087cb9bfaa26d3f50daff500953beceb45155cf7024b191df3ed87
sha256 model/reflight_loader.py fafedf15992ac7d97d6145c0a872475c6cb1d699f2604f06c3009f8cb46129dd
sha256 model/reflight_split.py 4edf31eabfb43b5e6dc15061b3782df7fe79a8432e06a605092da207ebca9c7b
sha256 model/preflight2.py ae70b90aaac4b296f49f706c3b0cd0d29a10cd27d0d929ecf2867cf71843d79c
sha256 model/score_preflight2.py 1988a681961fce5d082ef361454b22be86ab9897943bd51d796c72a2905377e1
sha256 model/estimator.py c483ff061a3f8d21c6f5fd1d714c8cbac06e21fb658f8ba8b25fc84e31f8826f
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
sha256 model/flight2.py 2c9f71ec8a53c47ca97e0b2d151e3d065485f31c785874d582a5aec39fdfbdac
sha256 model/flight2_loader.py 146492759180a0c8ff22bebf03f6526f5cf5f2602b6d4b7204612d9384e67ce7
sha256 model/flight2_floor.py e860cfa20f092be74b622c0fe857e9f643ba6c626c8da5778e5dee7c8746c9bf
sha256 model/score_flight2.py 045af0fe2a78a17bb118211971e53dc5e1b9662b2b8bd6ff56bfc81f78812b5d
sha256 model/flight2_relearning.py cd1004d21028e3cf137cd47a881b220047a222ef537cfbda36e6a0c998b271cc
sha256 model/traces/untested_spread_flight2.py cb14a9192db7d10344c7be188f7352a4ce53c20bbf787e701ec55b5320428bca
sha256 model/flight2_secondary.py 4c4f08a5d1c48675cd8a76c7913e6e6ebc2c53580eba03013c400560c0aa3fc7
sha256 model/flight2_assist17.py f87b5da897e27c871c551d112ed361c25220713646052bd39d16936e01fbdbcf
sha256 model/flight2_rivals.py 3c08a2102888b7a8c947d88fe22efc0eff4d1ac49b3f3f417f38725048c6f058
sha256 model/flight2_decomp.py 0de8b0dfb6fc7b0ceae38077fa8cd4f3c00084743fbcd54b8bdc33818cf3aa92
sha256 model/flight2_blrplus.py 5ce9a24ec122148921406693f078d731989cbe26f022d1cae9c7deab2f8d7094
sha256 model/flight2_e3worlds.py e0bb2619b696943207e8dd78d9d7ec7aef1f16f374794852b65e94e96c2d951e
sha256 model/flight2_roster.py c454d047852b56265d103137e54a06158853e027cba8c393b566dd9f6534374d
sha256 model/flight2_a12_recovery.py 462a8890aa7a6c0260ec225e49ca32580a6f9bcfb43e9c88e59f1fbe0d5616b0
sha256 model/diag/g6_slopes_offset.py 63a81693334d88a7bbebff5db7bcb96630f2cd2e784cfebda466d653b3162f6e
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841

## Prior against outcome

Prior: P(CODE CHECKED) 0.25; outcome NOT CHECKED. Suspicion (i), build_extract refusing on attempts.ndjson,
was held real at 0.9 and is finding A; the model did not raise it (prior 0.3 that it would). The model raised the
extract-coverage item (prior 0.3 that it would; 0.05 that it is a real opening), judged limit L6. Suspicion (ii), the
strict-subset test, is L7, a limit as predicted (0.9). No unchanged pinned file differs (prior 0.01); both self-tests
reproduce (prior 0.08 that they would not). The model found no blocking defect I had not (prior 0.12).

Verdict: NOT CHECKED: build_extract (flight2.py 1234-1257) can never write out/flight2-g5-extract.json, because load()'s attempts log (run/integrity/attempts.ndjson, via reflight._attempt) is outside _extract_files and extract_check requires the exact file set, so R6 cannot complete and G5 under R5-R7 cannot be made
