# Flight 2 Amendment 12: re-check of parts 1 and 2 (2026-11-14)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's recommendation (sent no prior, no verdict string). Prompt sha256 4093ec4027db8513; files sent: PREVIOUS-REPORT.md, FIXES.md, part2-flight2.diff, part2-score_flight2.diff, flight2_e3worlds.py, gate-selftest.json, selftest-e3v2-partial.json.
Usage: {"prompt_tokens": 39430, "completion_tokens": 842, "total_tokens": 40272, "cost": 0.1069935, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 39427, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.1069935, "upstream_inference_prompt_cost": 0.0985735, "upstream_inference_completions_cost": 0.00842}, "completion_tokens_details": {"reasoning_tokens": 516, "image_tokens": 0, "audio_tokens": 0}}

Bears on: Q5 condition 4; flight 2 Amendment 12 (A12.8 parts 1 and 2)

---
**BLOCKING — World-hash integrity: resolved.** The flight scorer now re-plants all 35 worlds and compares each world’s hash with all five job records before opening sealed files. G6 also checks the registered 20 as read. The flight-1 wording is renamed before the result is recorded, as the authors explain.

**BLOCKING — G14 safeguards: not resolved.** The added self-test requirement does not establish that a safeguard was exercised. `roster_ok` trusts a committed JSON claim ending in `: PASS` and a matching code hash. Its positive self-test still opens G14 with five comment-only code files and fabricated PASS records. Thus the previously identified nominal, nonfunctional roster can still open the gate.

**MAJOR — Acceptance decisions: resolved.** G6 and the real G7 path use the decision line committed at HEAD and require it to match the line in its adding commit. Worktree-only or subsequently edited decision fields cannot supply an acceptance.

**MAJOR — Recovery disclosure: not resolved.** `recovery_ranges` checks two current file hashes and aggregate fields, but does not inspect any job record or verify that the required new-pin runs occurred. A committed aggregate with `jobs_done == jobs_total`—even zero of zero—and supplied ranges can be presented as Amendment 12 recovery. The hard-coded false-mastery wording was removed, but it can now repeat those unverified ranges.

The fixes do not reveal a separate new blocking problem.

VERDICT: NOT CHECKED: G14 accepts nonfunctional safeguards; recovery disclosure remains unverified
