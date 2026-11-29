# Flight 2: outside code check of the final pins at HEAD (2026-11-16)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude, OpenAI's); no part in the work; blind of the authors' conclusions (sent the code and the registered text only: no prior, no verdict string, no earlier check). Prompt sha256 fe0692696af22db71412c5882122df75c969dc0f8cf0b5edb5bf0fd4ff55ae9f; files sent: REGISTERED-TEXT.md, flight2.py, score_flight2.py, flight2_roster.py, flight2_g6prior.py, flight2_secondaries.py. One call (no recheck). Usage: {"prompt_tokens": 122239, "completion_tokens": 3527, "total_tokens": 125766, "cost": 0.340866, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 122236, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.340866, "upstream_inference_prompt_cost": 0.305596, "upstream_inference_completions_cost": 0.03527}, "completion_tokens_details": {"reasoning_tokens": 2588, "image_tokens": 0, "audio_tokens": 0}}.

Code under check: origin/main at an earlier commit (HEAD when this check started; the prior, was committed and pushed before the call). flight2_secondaries.py was sent as context only (not in PINNED; pinned by the roster amendment's own code check) so the read-open path could be followed to the condition it names.

Bears on: (outside code check of the final pins, a RUN-OPEN readiness step); (the G2 code check of record must read CHECKED on the read-open condition's isolation and its self-test requirement).

## What changed since the last checks

The last check sequence ended at an earlier commit (the hook re-check). Between and HEAD, of the 38 PINNED files and the G6_FILES (a subset of PINNED) only `flight2_roster.py` changed (items: +313 -9). `flight2.py` (...) and `score_flight2.py` (...) are byte-identical to the versions the 15 Nov re-checks read. `flight2_g6prior.py` (pinned by sha256 from flight2_roster.py, not in PINNED) is at an earlier commit... at HEAD.

## Files at HEAD (sha256): flight2.PINNED (38) and G6_FILES (all six are in PINNED)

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
sha256 model/flight2.py 302861d646fcbc6d73b411ec8e2d63571b124d1e85b266384eb0dae325bb9641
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
sha256 model/flight2_roster.py 10b6d2249be9fa357fe1226b31b9cb3e700cce25a28020d6b6fb63b1d4bf0cf3
sha256 model/flight2_a12_recovery.py 462a8890aa7a6c0260ec225e49ca32580a6f9bcfb43e9c88e59f1fbe0d5616b0
sha256 model/diag/g6_slopes_offset.py 63a81693334d88a7bbebff5db7bcb96630f2cd2e784cfebda466d653b3162f6e
sha256 model/reflight_floor_v3_rehearsal.py f34f4fc018cd88bfef8aaaf63643d7c2eae52dda83a03d6568c10841ba527c7f
sha256 model/reflight_floor_v3_longbins.py 77f48fcfba42efa3537c81f3d293fa71707c1e2c577aeea0ec503d5dd921909d
sha256 model/reflight_halfa_structure.py d0bb2b92a1a754e82e5394788f4525baded517447d4341c2ba0dd85b7347e841
sha256 model/flight2_g6prior.py 619aa68a2df2be1fc04964b4852ed120ef4bcd336072793b9ca15059846a5993

Files as sent (sha256; equal to HEAD):
sha256 model/flight2.py 302861d646fcbc6d73b411ec8e2d63571b124d1e85b266384eb0dae325bb9641
sha256 model/score_flight2.py 045af0fe2a78a17bb118211971e53dc5e1b9662b2b8bd6ff56bfc81f78812b5d
sha256 model/flight2_roster.py 10b6d2249be9fa357fe1226b31b9cb3e700cce25a28020d6b6fb63b1d4bf0cf3
sha256 model/flight2_g6prior.py 619aa68a2df2be1fc04964b4852ed120ef4bcd336072793b9ca15059846a5993
sha256 model/flight2_secondaries.py f4f342e3dcaf696b4bd59a8a6d7d602cf7dd4fa810dda43cf3a9a50cdd3ad66e

## Earlier findings: fixed or accepted

| Check | Finding | Status at HEAD |
|---|---|---|
| 14 Nov | BLOCKING G14 nominal safeguards | fixed (planted failures; recheck) |
| 14 Nov | BLOCKING uncommitted/any-actor assist17 G6 cut | fixed (flight2_g6prior.cut_ok; 14 Nov recheck) |
| 14 Nov | MAJOR recovery provenance | fixed (check) |
| 14 Nov | MAJOR _sealed rechecks only a flag | fixed (_sealed re-runs read_open; recheck) |
| 14 Nov | MINOR G7 PASS prefix | fixed (exact `Retention floor: PASS at <commit>`) |
| 15 Nov | BLOCKING G14 stale imported code | fixed (recheck) |
| 15 Nov | MAJOR g6prior self-test fixture | fixed (recheck) |
| 15 Nov | MAJOR diag/g6_slopes_offset.py unpinned | fixed: in PINNED at HEAD (accepted in) |
| 15 Nov | MAJOR safeguards run before earlier gates | fixed (run_open evaluates in order; recheck; confirmed again below) |
| 15 Nov | BLOCKING read-open hook effects | decided the fix (child process, no read access to sealed folders, run_open re-run); made in an earlier commit; NOT effective: finding 1 below |
| 15 Nov | BLOCKING vacuous primary-read condition | decided the fix (G14 requires the condition's self-test); made in an earlier commit; partly effective: finding 2 below |

## The model's findings (verbatim)

**BLOCKING — The read-open condition can read masked half-B files.** In `flight2_roster.py`, `_run_isolated` mounts tmpfs masks, but runs the condition as root in that same mount namespace. A condition can unmount a mask and then read the original directory; the check in `_child` that the masks are empty occurs *before* the condition runs. Paths through another process’s `/proc/<pid>/root`, or an alias outside `sealed_masks`, are further routes the masks do not establish as closed. Re-running `run_open` and re-hashing files cannot undo a read or disclosure. Nor is the return value contained: `read_open_condition` accepts an arbitrary string, which `flight2.read_open` includes in its reason and `score_flight2.score` stores as `gate`. A condition could return half-B data in that string.

**BLOCKING — G14’s condition test does not establish the real read-open rule.** `flight2_roster.roster_ok` requires the four named `REQUIRED_CONDITION` checks and detects a disabled guarded function. It does not require those tests to call the condition with the paths actually supplied by `flight2.paths("halfB")`. For example, a condition can implement the four cases correctly *only when* `P` contains `secondary_manifest` and `read_after`, but return `(True, "open")` otherwise. A self-test using those two injected fields—like `flight2_secondaries.condition_selftest`—passes all four cases and fails when the function is stubbed. Real `flight2.paths` supplies neither field, so it opens early. The included `flight2_secondaries.read_open_condition` also treats any file at `MANIFEST` as “written,” without checking that it is the committed, valid secondary manifest. G14 pins and exercises code; it does not prove this policy.

**BLOCKING — A gate can be satisfied by an uncommitted decision state.** `flight2.py:can_fly` reads `flight.yaml` from the worktree; `g10_ok` accepts its computed `CAN FLY` headline without checking that file is committed. Its alternative calls `decision_exists`, which likewise reads the worktree decision log. With G1–G9 otherwise holding, an uncommitted headline edit—or an uncommitted condition-1 decision line—can satisfy G10. The stricter committed-decision checks for G6/G7 and the G6 cut do not cover G10.

**MAJOR — G14 can accept an unresolved review.** `flight2_roster.roster_ok` accepts any single verdict beginning `Verdict: APPROVED WITH CONDITIONS`; unlike `flight2.py:review_ok` for G1, it neither counts nor verifies that those review conditions were met. Thus a committed roster review with outstanding conditions can satisfy this portion of G14.

**MAJOR — The manifest does not enforce a complete seal.** `flight2.py:expected` omits a job’s outputs whenever its integrity record has `error`, even if an output file exists. `records_ok` checks code hashes and module lists but does not refuse that error or require the outputs to be listed. Consequently `write_manifest` and `manifest_ok` can accept an existing per-row output omitted from the manifest; an errored spread job is one possible case. Separately, `SCR2`/`paths` never refuse `FLIGHT2_SCRATCH` located inside the repository of record, so a real run can put its per-row cache and predictions there rather than in an external scratch root.

**MAJOR — A later gate failure is reported as a scorer error.** `score_flight2._sealed` correctly re-runs `read_open` before each sealed access. But if it refuses during `reading`, `score` catches the resulting `SystemExit` under `except BaseException` and writes `FLIGHT 2 NOT READ: SCORER ERROR`. That masks the gate or integrity refusal that actually stopped the read. The shown primary retention and E3-null strings otherwise follow the registered forms; the disclosure functions are guarded after the retention decision.

The half-B `run` and scorer entry points ordinarily check run-open/read-open, and `_sealed` additionally requires the committed load record and manifest. The gates in `run_open` are evaluated in order. Those controls do not cure the blocking cases above.

Model's verdict line: NOT CHECKED: read-open isolation and return-value leakage; G14 condition-test bypass; uncommitted G10 state

## Adjudication against the code

1. **Read-open condition isolation and return-value leakage: REAL, BLOCKING.** `flight2_roster._run_isolated` runs the condition as root in a mount namespace it controls (`UNSHARE = ("unshare", "--mount", "--propagation", "private", "--")`), and `_child` checks the masks read empty only before calling the condition. I reproduced both routes on a scratch folder (no run, nothing sealed): with the exact `unshare` command and an `ro,size=4k` tmpfs mask, (a) `ctypes` `umount2` from `python3 -I` inside the namespace removed the mask and listed the file; (b) `cat /proc/<pid of a process outside the namespace>/root/<path>` read the masked file directly. Also, `sealed_masks` covers only P's root/cache/jobs/sealed/structure and the secondary rows folder, not the raw half-B export the loader reads from its environment variable. The returned string is arbitrary and flows into read_open's reason and the scorer's `gate` field. So the stated property (flight2_roster.py docstring,: "it cannot read a sealed file") is untrue as a mechanism. Mitigation, not a cure: the condition named at HEAD, `flight2_secondaries.read_open_condition` (lines 255-279), reads only the secondary manifest's existence and the RUN-OPEN record's commit time, and does none of this. Its protection therefore rests on review of the pinned condition, not on the isolation requires the code check to confirm.
2. **G14's condition self-test does not bind the production branch: REAL, MAJOR.** `roster_ok` (strict) requires the four `REQUIRED_CONDITION` checks and a planted failure, but a self-test may reach the condition only through injected `P['secondary_manifest']`/`P['read_after']`. `flight2.paths` never supplies them, and `flight2_secondaries.condition_selftest` uses only that path. So the gate accepts a condition whose production branch is vacuous. I rate it MAJOR, not BLOCKING, because I read the named condition's production branch (MANIFEST = SEC_DIR/MANIFEST.json; `run_open_time` from the commit adding out/flight2-integrity/load.json, plus SCHEDULED_READ_DAYS) and it implements the rule, with one exception: any file at MANIFEST counts as "written", with no committed or write-once check. That exception is in flight2_secondaries.py, outside these pins, and is referred to the roster amendment's code check.
3. **G10 satisfiable by uncommitted state: REAL, BLOCKING.** `flight2.g10_ok` (flight2.py:836-845) reads `FLIGHT_YAML.read_text()` from the worktree via `can_fly`, and its alternative calls `decision_exists` (flight2.py:814-833), which reads `DECISIONS.read_text()` from the worktree. Neither checks that the file is committed unchanged. This is the same class as the 14 Nov BLOCKING item (uncommitted assist17 cut), which was closed for G6 only. flight2.py is in G6_FILES. As with that item, a fix can be made outside G6_FILES in G14 (flight2_roster.py), or in flight2.py at the cost of the G6 records. That choice belongs to the maintainer and coordinator.
4. **G14 accepts `Verdict: APPROVED WITH CONDITIONS` without checking the conditions: REAL, MAJOR.** flight2_roster.py:436-438 accepts that prefix, while G1's `review_ok` routes through `RF.review_verdict` with conditions' commits. As things stand, a committed roster review with open conditions would satisfy that part of G14.
5. **Manifest omits outputs of errored jobs: REAL, MINOR.** `flight2.expected` (flight2.py:352-361) skips errored jobs' outputs. Nothing can read an unlisted file: `_sealed` requires the file to be listed in the write-once manifest. So this does not open a read; it leaves a partial output unhashed. FLIGHT2_SCRATCH inside the repository: real but MINOR (the default is /tmp; a data-handling rule, not a gate).
6. **A refusal mid-reading reported as SCORER ERROR: REAL, MINOR.** score_flight2.py:1498-1505 catches the `SystemExit` from `_sealed` and writes `FLIGHT 2 NOT READ: SCORER ERROR`, a registered fail-closed string. The refusal text survives in `error`, so nothing opens and no verdict is wrong; only the label is coarse.

Also checked, no defect: run_open evaluates G1-G14 in order and returns on the first refusal (flight2.py:848-875); G14 runs strict on the repository of record (`flight2.ROOT` = `HERE.parents[2]`, equal to `flight2_roster.REPO`); read_open re-checks the manifest, pins and records after the condition and re-runs run_open (flight2_roster `_default_rerun`); the final verdict strings pass through `rename2` and the registered GRAMMAR (score_flight2.py:1360-1409). The internal `FLIGHT 1 ...` wording is renamed to `FLIGHT 2` before output.

Verdict: NOT CHECKED: read-open condition isolation bypassable by root in its own mount namespace, and its return string unconstrained (flight2_roster._run_isolated); G10 reads flight.yaml and the decision log from the worktree, uncommitted (flight2.g10_ok/decision_exists)
