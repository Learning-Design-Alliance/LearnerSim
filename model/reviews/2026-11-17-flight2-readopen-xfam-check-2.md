# Flight 2 read-open amendment: outside code check of record of the complete pinned set at an earlier commit (2026-11-17)

Code checker: openai/gpt-6-sol through shared/llm.py (preflight ok; served model openai/gpt-6-sol; provider Azure;
zero data retention; generation gen-1794955174-uYkLo5vCyZfj3ZF1jNcK; 22:40 UTC). A model family other than the
authors' (Claude, OpenAI's); no part in the work. It was sent the registration, the amendment at the branch head, the
PROCESS 46 review, the flight2.py diff against origin/main and the full line-numbered text of flight2.py and
flight2_readopen_selftest.py at an earlier commit. It was sent no prior, no verdict string of mine, no earlier check and no
conclusion of mine. Call 1 of two (call 2, a neutral recheck at the coordinator's request, is below), seed
485, temperature 0.2, max_tokens 24000, finish stop. Prompt sha256
bde77c20a554e7f42eefcefbd929f31d6dfa4ed65ac79e5be3339330ba802d95. Usage: {"prompt_tokens": 153742, "completion_tokens": 4677, "total_tokens": 158419, "cost": 0.4311235, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 153739, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.4311235, "upstream_inference_prompt_cost": 0.3843535, "upstream_inference_completions_cost": 0.04677}, "completion_tokens_details": {"reasoning_tokens": 3624, "image_tokens": 0, "audio_tokens": 0}}.
Files sent (sha256 of the text as sent; flight2.py and the self-test line-numbered):
sha256-sent REGISTRATION.md 786d27d12466541e20a6bca7c715f221abdd0a71f8237f49ea4a12a884858803
sha256-sent AMENDMENT.md 079fb1bec8dca750897810bafb76756044b6b3fa43cfdfbad37a67e5ba90f5cc
sha256-sent REVIEW.md 20d99eea17f9858745e246cb25022445c125896954d0f5c3beea8ee8f1ba13df
sha256-sent flight2.diff be1669046490095a38f3f3b21986a05cc79f211b694d46a4aa09a11818ee8d0a
sha256-sent flight2.py 7e56d99e7de09a2c1fb3d3692d6e95f9df3f44242eca6ecf328fe25582f9904d
sha256-sent flight2_readopen_selftest.py e644a09da13002e7736337a4765ede6c478196a32a5d207af114c6be9fb12a6d
(REGISTRATION.md is reviews/2026-11-17-flight2-registration.md and AMENDMENT.md the read-open amendment, both at
REVIEW.md is reviews/2026-11-17-flight2-readopen-amendment-review.md at an earlier commit; flight2.diff is
`git diff origin/main -- flight2.py`, byte-identical to the diff from the merge base, +446 -36.)

Checked by an agent (Claude) with no part in the amendment, its review, its priors, its fixes or its self-test.
Prior: out/ledger/prior-flight2-readopen-codecheck-2.json (committed alone on main and pushed before any
hash, self-test or checker call; P(CODE CHECKED) 0.6). Nothing sealed was opened or listed: nothing under
$FLIGHT2_SCRATCH/algebra0607-B/ or out/sealed/, no RESULT file, nothing private; no half-B job, no
score_flight2.py, no flight2.py --run, --job, --read, --extract or --set-aside on real data. Nothing was run from the main
checkout (the rivals' runs use it); the amendment worktree (amend-wt) was read only.

Bears on: (the amendment),-(R8; the review, APPROVED WITH CONDITIONS), the review's condition 5;
PROCESS 48 and PROCESS 49 (1); cascade item 1 (the G2 code check of record G2 and G5 need). Supersedes the check of
(reviews/2026-11-17-flight2-readopen-xfam-check.md, NOT CHECKED, marked superseded).

## Code under check

Branch `flight2-readopen-amendment` at an earlier commit. Against origin/main the branch
changes one PINNED file, model/flight2.py (sha256..., its run-time pin ->
12497e5725415971c430fe0131251c42f6f1c5286120333842f3d8842f59bebd), and adds flight2_readopen_selftest.py (unpinned;
nothing imports it), the amendment text and its priors. Since the first check flight2.py gained
+52 -6: attempts.ndjson in _extract_files and its job check, the content checks on the cache's load.json,
structure.json and rows-extra.npz (condition 3), build_extract's refusal while run/ exists (B1 item 2, L6),
set_aside and --set-aside (B1 item 3), main's refusal of --discard for rehearse-A, leak_ok's G8-record history check
(condition 4), readopen_runtime's subset test (L7). flight2.PINNED (38 files) is unchanged.

## (a) Unchanged pinned files: each equal to its pin in reviews/2026-11-16-flight2-code-check.md

Read the way flight2.pins() reads it (`^sha256 (\S+) ([0-9a-f]{64})\s*$`, last line per path; the file's sha256 is
.., the RUNTIME_CODE_CHECK_SHA256 the amendment names). Hashed in a fresh clone at an earlier commit. **All 37 PINNED
files other than flight2.py equal their pins, and so does flight2_g6prior.py; flight2.py alone differs, as R2 allows.**
No mismatch. closure() on importing flight2 at an earlier commit: [].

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
| model/flight2.py | `12497e5725415971...` | DIFFERS (pin `302861d646fcbc6d...`) |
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
| model/flight2_g6prior.py (pinned by 11-16, not in PINNED) | `619aa68a2df2be1f...` | equal |

## (b) Runs (condition 5)

Fresh clone a working copy (git clone --shared of the local repository, objects by alternates; the disk held
1.9 GB free, too little for two full copies beside the rivals), checked out at an earlier commit, `chmod -R a+rX`, so the
read-open condition's isolated child (uid 65534) can read it. Env as the gates pipeline sets it (FLIGHT2_SCRATCH,
LDA_SCRATCH_DIR, KDD_ALGEBRA0607; values not printed). nice 19, one process at a time, OMP/BLAS threads 1. `git status`
clean after the runs. Baseline: a second clone a working copy at origin/main (flight2.py there is
the same file as at an earlier commit), made after the first was deleted. Both clones deleted.

| run | (head) | origin/main (baseline) |
|---|---|---|
| `python3 flight2_readopen_selftest.py` | **SELF-TEST: PASS, 62 of 62**, false [] (exit 0; 821 s) | not run (the file is new) |
| `python3 flight2.py --closure-selftest` | PASS, unpinned [] | PASS, unpinned [] |
| `python3 flight2.py --gate-selftest` | **PASS, 156 of 156 true** (exit 0; 451 s) | FAIL, 155 of 156 (exit 1; 1331 s) |

The gate self-test holds 156 checks at both commits (the same names; the "155" in the amendment and the review counts
one fewer). At the head every check is true, including "read-open condition: the registered amendment's condition holds
when it holds" and "read-open condition: re-checked, it runs", the two the drafter saw fail under the 0700 working copy.
**The one false check at the baseline is "run-open shut now"**: RUN-OPEN is open on main (its run_open reason lists
G1-G14 holding), and that check predates RUN-OPEN. At the head it is true because G2 refuses until the new code check
is committed (`G2: files changed since the code check: [flight2.py]`); after this check G5 still refuses until the new
G5 is run. No check is false at the head and true at the baseline. The self-test's D1 runs the real build_extract end
to end on a decoy raw file (run_open's rehearsal walk, the pinned loader in rehearse mode through its half-drop,
the structure cache, the side file) and the extract passes extract_check; D1b finds none of the decoy's half-B ids in
any extract text file; D2, L6 and B1-c refuse --extract while run/, run/cache or run/integrity exists; N1 renames the
code check and finds find_one and readopen_runtime holding. So the first check's finding A is fixed and tested.

## The model's findings (verbatim)

> **Verdict: not checked.** The run-time-pin and G8 repairs are bounded as described, but the extract check does not establish the promised half-A-only content, and the code does not enforce R7’s first-result rule.
>
> | Severity | Function and lines | Concrete state and effect |
> |---|---|---|
> | **BLOCKING** | `extract_check`, **1206–1250**; `build_extract`, **1269–1276**; `verify_extract`, **1298–1312** | Start with an otherwise valid extract and put a half-B learner ID in `run/logs/load.log` (or an unchecked field of `run/cache/load.json`) **before** `build_extract` records its hashes. The exact filenames, checked ID lists, `user_id` bounds, mode and half fields all still pass. The resulting record hashes those bytes, and `verify_extract` accepts them. Thus the checked extract **can carry a half-B learner ID** to the rented machine. This can **OPEN/transfer data that must stay here**. The fresh loader path is useful provenance, but it does not make `extract_check` a whole-file half-A-content check. |
> | **BLOCKING** | `set_aside`, **1281–1295**; `run`, **1782–1805**; `fullpath_ok`, **459–465** | After a rented run writes a committed `FULL-PATH REHEARSAL: FAIL`, `--set-aside reason` will still move its entire root: it checks neither that a G5 record exists nor David’s decision, the cause, or the two-restart limit. `run()` likewise does not check for a prior FAIL. Moreover, `fullpath_ok` checks the *current*, committed G5 file and hashes, not that it is the first record or that an earlier FAIL is retained. A later committed PASS at the current pins can therefore satisfy G5 despite an earlier completed FAIL being replaced or omitted. This can **OPEN RUN-OPEN, and consequently READ-OPEN, when R7 says G5 must remain a FAIL pending diagnosis and decision**. |
> | **MAJOR** | `gate_probe`, **1159–1170**; `gate_modules_ok`, **1173–1191**; `records_ok`, **1012–1015** | The check authenticates a probe’s commit and code hashes, but not that its `walk` and `modules` were produced by a successful probe run. For example, a committed current-code probe containing `{"walk":[["G8",true]],"modules":[]}` and rehearsal records with `gate_modules: []` passes this check even if those job processes never walked G8. It is a **wrongly passing module attestation**, capable of letting rehearsal read-open—and hence G5—pass on records lacking the promised gate-path evidence. Conversely, a genuine difference in modules between probe and jobs refuses closed. |
>
> **No defect found in the following code paths:** `readopen_runtime` requires the specified single adding commit, parent-tree check, text hash, verdict and complete PINNED pin set; `records_ok` compares the real load and jobs at *both* start and end with those run-time pins; and `leak_ok` includes the required G8-record history check (**996–1129**). The single-module allowance is limited to the real half-B branch; the old `_records_check` checks remain for other targets. `g8_ok` invokes the same `record_ok` in a child and refuses failed, missing or malformed answers (**785–843**). `_gates(walk=False)` retains the old ordered, first-refusal run-open path (**912–953**).
>
> The B1 file-list and clearing fixes are present: attempts are listed and checked, a pre-existing `run/` refuses extract construction, set-aside moves the whole root outside it, and main refuses `--discard` for rehearse-A (**1200–1203, 1227–1235, 1257–1261, 1281–1295, 2506–2514**). Subject to the content defect above, the fresh route calls the pinned loader and the rented route verifies the recorded hashes; the decoy self-test does not prove the half-A-only claim for *all* recorded bytes. R7’s detailed distinctions and retry authority remain a written procedure, not an enforced rule.
>
> Finally, `at_code`’s `also` allowance is supplied by `g6_ok` only for flight2.py’s derived run-time hash (**436–440, 684–710**). The diff adds post-fit record fields and measures modules around the G6 target’s immediate run-open return; it changes no G6 fit input, fit call, sealed output or verdict. I found no other diff change that broadens what RUN-OPEN or READ-OPEN accepts.
>
> MODEL VERDICT: NOT CHECKED: extract can carry a half-B learner ID; R7 permits a completed G5 FAIL to be superseded without its required decision

## Adjudication against the code (flight2.py line numbers at an earlier commit)

1. **Model BLOCKING, "the extract can carry a half-B learner ID" (extract_check 1206-1250, build_extract 1253-1278,
   verify_extract 1298-1312): NOT A DEFECT; limit L6, as the first check recorded it, now narrower.** The route needs
   a half-B id written into run/logs/load.log or an unchecked field of run/cache/load.json "before build_extract
   records its hashes". build_extract now refuses if run/, run/cache or run/integrity exists at all (1260), so the only
   window is inside one --extract, between load() writing those files and extract_check hashing them: an operator who
   holds half B editing the extract by hand during its own build. Nothing in the pinned code writes an id there. The
   pinned loader's log lines print counts and md5s only (flight2_loader.py 267, 310, 457, its `log` to stderr at 99);
   load.json's pass1 holds learner counts per half (flight2_loader.py 159), not ids; the loader asserts the learners it
   parses equal the kept half A; rows-extra.npz is written only when its five arrays align row for row with
   rows-main.npz (flight2_loader.py 373-383), and extract_check checks that count (1244-1247). extract_check binds the
   id lists, the user_id indices, the side file's row count and the half fields of load.json and structure.json
   (1233-1236); the remaining bytes are bound by construction, a fresh run of the pinned loader through load(). No check
   can stop an operator who holds half B from writing it on purpose, and that is not reachable from the code.
2. **Model BLOCKING, "R7 permits a completed G5 FAIL to be superseded without its required decision" (set_aside
   1281-1295, run 1782-1805, fullpath_ok 459-465): NOT A DEFECT of the code; R7 is a rule of conduct, by the review's
   verbatim text.** The review's B2 replaced R7 with text and gave no code fix, stating that "nothing in the code tells
   an infrastructure failure from a real one". The code does not contradict R7. Every re-run needs a set-aside of the
   whole root first, because run() verifies the extract (1789-1793) and extract_check refuses any root holding more than
   the extract's files or an attempts line that is not the load's. set_aside writes a ledger line naming its reason. A
   FAIL can be followed by a later PASS only through people acting against R7: re-running without David's decision and
   committing over the FAIL. What remains is a limit, **L8**. score_flight2 writes out/flight2-fullpath-rehearsal.json
   with write_text (score_flight2.py 1549), so a later run overwrites it, and a FAIL is "kept beside any later record"
   only if it is committed before any re-run (git history then holds it). set_aside checks neither a G5 record nor a
   running job. Both belong in the rented-run record (condition 6).
3. **Model MAJOR, a committed probe with forged `walk` and `modules` (gate_probe 1159-1170, gate_modules_ok
   1173-1191): NOT A DEFECT.** The route needs a hand-written GATE_PROBE_FILE committed as if gate_probe had written it,
   plus job records whose gate_modules match it. Each job measures its own gate_modules around its run_open (main
   2529-2532). A job whose run_open refuses never runs (2530-2531), and rehearse-A's run_open refuses unless G8 holds in
   its walk (rehearse_gate_path, 1148-1156). So the jobs' G8 does not depend on the probe, and a genuine walk that
   differs from a forged probe refuses. Fabricating a committed record is outside what a code check can catch, and it
   is the same for every committed record in this flight.
4. **Model "no defect" items: CONFIRMED by my reading.** readopen_runtime (1070-1106) with the corrected subset test
   (1101); records_ok's half-B branch and _records_check's allowance; leak_ok (1109-1129) with the condition-4 history
   check (1124-1126). Its premise holds: `git log ^..8622afbde` and `..origin/main` over
   traces/untested_spread/flight2/ list no commit, and the last touch is. Also confirmed: _g8_child and
   g8_ok; _gates(walk=False); g6_ok and at_code's `also` (R8, L5 as reworded under condition 2); the attempts and
   --discard fixes (1200-1203, 1227-1235, 2506-2508).

## Call 2: neutral recheck (PROCESS 48 item 5)

The coordinator asked for it because the checker read NOT CHECKED, and a Claude reading that downgrades its blocking
findings is not a cross-family agreement. It follows the shape of the review's R8 recheck (its call 2). openai/gpt-6-sol
through shared/llm.py: preflight ok; served openai/gpt-6-sol; provider Azure; zero data retention; generation
gen-1794958253-fDj9wUdTbcLfADoL84Rp; seed 486, temperature 0.2, max_tokens 16000, finish stop. Prompt sha256
5a44a8b4e9bbe7d42da870455ad631eec26afb1912a24423b378ebe47626eb1d; usage 7409 + 1459 tokens, cost 0.033111.

What it was sent:
- its three findings, quoted exactly from call 1 (the three table rows);
- the full text, line-numbered, of flight2.py at an earlier commit 459-465, 1008-1016 (records_ok, which its finding 3 cites),
  1159-1191, 1206-1312, 1782-1805 and 2524-2536;
- flight2_loader.py 95-101, 150-166, 262-270, 284-296, 305-312, 366-392 and 450-459;
- score_flight2.py 1540-1552;
- the amendment's R7 as written.

For each finding it was asked whether, given those lines, a defect remains in the code that would let flight 2 read a
result the registration does not allow (or carry half-B data off this machine), or whether it is a limit of conduct to
be met by the rented-run record. It was asked to name the deciding lines and to say whether the state that shows it is
reached by the code as written or needs a person to run, edit, write or commit something. It was sent none of my
classifications, no L-number and no text of this record. Files sent:
sha256-sent FINDINGS 152a38b63bb2f87b23cda5ef8ab672652da802b15e3649c50d3c4107e069fc00
sha256-sent flight2.py 0d2d1a1ae3378053a4a6de50d0f0f57663eb6531b5855a0f369f7736c0a6764c
sha256-sent flight2_loader.py 7677afd746226c85303b49c61527431882d1694a59765dc0fb21cbcad2a17f5d
sha256-sent score_flight2.py 40dba01ad412d53ff4efd04c09b2011a3c98b6d68ea416aa4abd43638f86179d
sha256-sent AMENDMENT.md, ef664be3706a013a165dbe73f824c9c038c70d22b08f44e3aa2b2f71490d1cea

### Call 2, verbatim

> 1. **Finding 1 — limit of conduct, not a defect reached by the normal extract build.** `build_extract` runs the pinned loader before `extract_check` and records hashes only after that check (1269–1276). The loader writes the kept half-A IDs (loader 155–165), checks that parsed learners equal those kept IDs (291–293), and logs aggregate counts (159–162, 267, 310). The proposed state—an ID inserted into `load.log` or an unchecked `load.json` field *before* hashing—would pass the checks at 1221–1249 and 1307–1311. But it requires a person or other outside process to write those bytes; the shown build does not produce them. The custody rule must forbid such alteration before the extract is taken off this machine.
>
> 2. **Finding 2 — limit of conduct under R7.** `set_aside` moves a root on a supplied reason (1281–1295), and `fullpath_ok` checks the current committed PASS, not the first scoring history (459–465). Thus someone could set aside a root after a committed FAIL, start afresh, and later present a PASS. That history requires people to invoke the restart and commit or omit records contrary to R7; neither `run` (1782–1805) nor the scorer’s single-record write (1542–1551) makes that decision automatically. R7 makes the *first* written scoring record count and requires its retention, diagnosis, and David’s decision before another G5 run. The rented-run record must establish those facts; a later PASS cannot change the first FAIL into a passing G5.
>
> 3. **Finding 3 — limit of conduct.** An actual `--gate-modules` invocation obtains `walk` and `modules` from `_gates(walk=True)` and the process’s module difference (1159–1168). A job calls `run_open` before capturing its gate-path module difference (2529–2532). `gate_modules_ok` requires a committed, current-code probe with G8 true and matching job records (1177–1190). A fabricated `{"walk":[["G8",true]],"modules":[]}` or fabricated job attestations could pass those comparisons, but making them falsely describe execution requires someone to write and commit false records. An empty module list alone is not evidence of a defect if the genuine runs measured it.
>
> MODEL VERDICT: CODE CHECKED

### Reconciliation

The readers agree, so the verdict in force is **CODE CHECKED**. The checker's call-1 line was NOT CHECKED on findings
1 and 2. On recheck it holds each of its three findings to be a limit of conduct, not a code defect.

| finding | call 1 | call 2 | reading of record | in force |
|---|---|---|---|---|
| 1, extract content (a half-B id written into load.log or load.json before hashing) | BLOCKING | limit of conduct (needs a person or outside process to write the bytes) | not a defect, limit L6 | limit; the custody rule goes in the rented-run record |
| 2, R7 not enforced (set-aside after a committed FAIL; a later PASS) | BLOCKING | limit of conduct (needs people acting against R7) | not a code defect, limit L8 | limit; R7's facts are established in the rented-run record |
| 3, a forged committed probe | MAJOR | limit of conduct (needs false records written and committed) | not a defect | limit |

The check of record on the branch, (reviews/2026-11-17-flight2-code-check.md), stands.

**For David** (no disagreement on the verdict remains; these are what it rests on):
1. Every remaining item is conduct. The rented-run record (review condition 6) must name:
   - the custody of the extract from --extract until it is deleted, with no edit before it leaves this machine;
   - R7's facts: the first written G5 record counts and is committed before any restart; a restart needs David's
     decision naming the cause; at most two restarts;
   - that the gate probe and the extract record are written by --gate-modules and --extract and committed unedited.
2. The checker's call-2 reading of R7 is stronger than the code: "a later PASS cannot change the first FAIL into a
   passing G5". The code's fullpath_ok reads only the current committed record, so that sentence is true only under
   the conduct rule.
3. Review condition 1 (the registration entry amending G12, G2, G5/A3.5 and G6) is still open. It is text, outside
   this check, and must land before G5.

## Findings the model did not raise (mine; all fail closed, PROCESS 49 (4))

- **L9.** build_extract refuses on run/ but keeps a structure/ folder already in the rehearse root, building it only
  when structure/rows-main.npz is missing (1265). Clearing the 17 Nov root by --set-aside moves structure/ with it, so
  the real route builds it fresh. A structure/ folder left by hand is checked for its file set, its ids, its user_id
  indices and its half, and it refuses on any extra file.
- **L10.** A `--run` re-invoked after a partial rented run refuses at verify_extract: the jobs added files and
  non-load attempts lines. That is so even though run()'s message suggests a re-run with --run (1801). This is R7's
  set-aside rule working as written.
- **L11.** The rows-extra row-count test (1246) uses `len()`. A 0-d array would raise, and that crashes --extract
  rather than letting anything through. The pinned loader writes five 1-d row arrays.
- Review condition 1 says the registration of record gains an entry amending G12, G2, G5/A3.5 and G6. The amendment
  gives the entry's text, but the registration file is unchanged on the branch (equal to origin/main's). That is
  registered text, not code, and outside this check. It must land in a commit that descends from the review, before G5.
  Condition 6 (the rented run) is likewise outside this check.

## (c) The code check's file name

The amendment's cascade item 1 (at an earlier commit) names the move: "on the branch the new check of record replaces the
11-16 file by `git mv` to a new `*-flight2-code-check.md` name, written over with the new text". At exactly
one file matched (2026-11-16-flight2-code-check.md). After the move, find_one("*-flight2-code-check.md") finds exactly
one: reviews/2026-11-17-flight2-code-check.md. That file is committed on the branch as (parent),
with one `Verdict: CODE CHECKED` line and 39 `sha256` lines (the 38 PINNED files at an earlier commit and
flight2_g6prior.py). From that worktree, after the commit: pins() returns `(True, 'pinned files match the code check')`,
readopen_runtime(pins()[2]) returns `(True, 'run-time pins found')` (it reads the 16 Nov check from an earlier commit^'s tree),
and leak_ok holds. Pushed to origin/flight2-readopen-amendment. This record's own name (`-readopen-xfam-check-2.md`)
matches none of flight2.py's find_one globs (`*-flight2-code-check.md`, `*-flight2-registration.md`,
`*-flight2-registration-review.md`) or reflight.py's.

## Pins at an earlier commit (flight2.PINNED, 38)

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
sha256 model/flight2.py 12497e5725415971c430fe0131251c42f6f1c5286120333842f3d8842f59bebd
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

Prior: P(CODE CHECKED) 0.6; outcome CODE CHECKED. Self-tests: readopen PASS 62/62 (prior 0.85), closure PASS
(0.95). Gate self-test at the head all true (prior 0.55 on "155/155", the all-true case). At the baseline only "run-open
shut now" false (prior 0.45, the modal case). Every false check at the head is also false at the baseline (0.85;
vacuously so, with none false). Hashes all equal (0.99). Findings: the checker raised the extract-content limit (prior
0.35 for the related structure/ route; L6 as a limit 0.85-0.9) and R7-not-in-code (prior 0.3; not a code defect 0.9).
Its call-1 NOT CHECKED verdict line came true (prior 0.55); on the neutral recheck (call 2) it read CODE CHECKED. It raised one item I had not listed, the forged probe; it is not a
defect. The keys in the new content checks match what the loader writes (prior 0.05 that they would not; they do:
flight2_loader.py 265 and 451, mode "rehearse" from gate()). No real defect was found that I had not foreseen (prior
0.15).

Verdict: CODE CHECKED
