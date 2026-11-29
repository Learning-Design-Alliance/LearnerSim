# Flight 2: code check of the final pins (A12 part 2 code, G14, the G6 prior check) (2026-11-14)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's conclusions (sent the code and the registered text only; no prior, no verdict string). Prompt sha256 1157beef1933c5e3; files sent: REGISTERED-TEXT.md, flight2.py, score_flight2.py, flight2_e3worlds.py, flight2_roster.py, flight2_g6prior.py, flight2_a12_recovery.py.

Files as sent (sha256):
sha256 model/flight2.py 70c4a5aef035eddf2eb187838929a06241c11a146cf830b2edd51fe2bcaafa18
sha256 model/score_flight2.py 028ccae7f1ddfa560e66dd8b0ae759028f28f3205ba63f53c876c527691f066e
sha256 model/flight2_e3worlds.py e0bb2619b696943207e8dd78d9d7ec7aef1f16f374794852b65e94e96c2d951e
sha256 model/flight2_roster.py 1d7d9e5ac2424dc468d5386ce38f271829ec8c2aaa503abb0a15e44e0586eafd
sha256 model/flight2_g6prior.py 66fabdc33f00b67190d5ba2966101adeee577b7a67994a6c5319f23524e80d97
sha256 model/flight2_a12_recovery.py 2540aa4ae010a73a5b7dcc75ea2d65576c8003948bc3557dd05f44fb31cf0508

Usage: {"prompt_tokens": 104577, "completion_tokens": 2630, "total_tokens": 107207, "cost": 0.287741, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 104574, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.287741, "upstream_inference_prompt_cost": 0.261441, "upstream_inference_completions_cost": 0.0263}, "completion_tokens_details": {"reasoning_tokens": 1766, "image_tokens": 0, "audio_tokens": 0}}

Bears on: -(3); flight 2 Amendment 12, G14, the G6 prior check

---
**BLOCKING — G14 can accept nominal safeguards.** `flight2_roster.py`, `roster_ok`, accepts a safeguard when its named function returns `{"pass": True, "checks": ...}` with the required keys true. Nothing on that line establishes that the function tests the shipping, sealing, checksum, destruction, or prediction-hash code actually used in flight. Indeed, `flight2.py`, `a12_gate_selftest`’s `mod_src` line constructs stand-alone functions returning those constants and expects G14 to open. A registered, reviewed amendment naming similarly nominal functions can therefore satisfy G14 without the protections being in place. The safeguard source can also import dependencies that G14’s code check does not hash (`flight2_roster.py`, `_call`’s `exec(...)` line and `roster_ok`’s hash loop over only the named paths).

**BLOCKING — an uncommitted assist17 cut can bypass G6.** In `flight2.py`, `g6_ok()`, the lines `if c == "assist17" and cut:` and `decision_exists(cut.strip(), any_actor=True)` skip its record, prior and code checks. `decision_exists()` reads `DECISIONS.read_text()` from the worktree, without a committed-unchanged check; `any_actor=True` accepts any actor. A committed registration naming a cut ID can thus be satisfied by adding that ID only to the worktree decision log.

**MAJOR — recovery provenance is narrower than “current code.”** `score_flight2.py`, `recovery_ranges()`, checks per-job hashes only for `RECOVERY_E3_PATH`—`estimator.py` and `preflight2.py`—before labelling recomputed numbers as from current-code recovery jobs. Changes to the simulator or recovery machinery do not force the registered-E3 fallback. In particular, `flight2_a12_recovery.py`, `code_sha256()`, does not hash that recovery runner itself, and `flight2.py`, `NEW_FILES`, does not pin it in G2. The disclosed ranges can retain a current-code label after their producing code changes.

**MAJOR — the sealed-file door does not itself recheck READ-OPEN.** `score_flight2.py`, `_sealed()`, tests only `_OPEN["ok"]`; `score()` sets that flag after one `F2.read_open(target)` call. If a gate ceases to hold during scoring, later sealed-file opens remain permitted. This does not defeat the initial READ-OPEN check, but it makes the docstring’s “only through read_open” assurance too strong.

**MINOR — G7’s direct PASS test is loose.** `flight2.py`, `g7_ok()`, calls `record_ok(..., "Retention floor: PASS", exact=False)`, so a committed verdict beginning `Retention floor: PASS` with arbitrary trailing text satisfies the verdict test. The accepted-FAIL branch does require the registered exact FAIL.

The version-2 prior rule appears sound for the specified cases: `flight2_g6prior.py`, `_one()`, checks tracking and worktree equality, equality to the first-added blob, strict commit ordering against the version-2 record and version-1 predecessor, and version-2 verdict keys. Its `selftest()` includes positive and missing, uncommitted, edited, and late cases. `flight2_roster.py`, `g6_prior()`, hashes the source before executing it; execution outside `sys.modules` does not bypass that hash. The E3-only constructions, family/name lookup, clause ordering, validity rule, and stress exclusion match the supplied text (`flight2_e3worlds.py`, `planted()`, `clauses_v2()`, `verdict_v2()`; `flight2.py`, `_null_y()`). Every null job writes `world_sha256`, and `score_flight2.py`, `score()`, checks re-planted worlds before setting `_OPEN`. Those checks do not cure the gate findings above.

VERDICT: NOT CHECKED: nominal G14 safeguards; uncommitted assist17 G6 cut
