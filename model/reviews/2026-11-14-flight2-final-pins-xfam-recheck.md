# Flight 2: re-check of the final pins (2026-11-14)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's conclusions (sent the code and the registered text only; no prior, no verdict string). Prompt sha256 42de0b44296d5ab3; files sent: PREVIOUS-REPORT.md, FIXES.md, flight2_roster.py, flight2_g6prior.py, g6prior-selftest.json, flight2.py.

Files as sent (sha256):
sha256 model/flight2_roster.py 5552a00022557f56b7d12b75d1aef159328913ba12c42c0225320571b16531be
sha256 model/flight2_g6prior.py ec04ada426a6457c54cacce7bb93edd3492a199b668c022532ae4fee28a07509
sha256 model/flight2.py 70c4a5aef035eddf2eb187838929a06241c11a146cf830b2edd51fe2bcaafa18

Usage: {"prompt_tokens": 41777, "completion_tokens": 904, "total_tokens": 42681, "cost": 0.113481, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 41774, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.113481, "upstream_inference_prompt_cost": 0.104441, "upstream_inference_completions_cost": 0.00904}, "completion_tokens_details": {"reasoning_tokens": 563, "image_tokens": 0, "audio_tokens": 0}}

Bears on: -(3); flight 2 Amendment 12, G14, the G6 prior check

---
**BLOCKING — nominal G14 safeguards: unresolved.** `flight2_roster.roster_ok()` still accepts a function that returns `pass: True` and the required check names set to `True`, without establishing that it exercises the shipping, sealing, checksum, destruction, or prediction-hash code used in flight. The unchanged `flight2.py` gate self-test explicitly expects such constant-returning functions to open G14. The new execution profiling improves dependency pinning, but does not resolve this part of the finding.

**BLOCKING — uncommitted assist17 G6 cut: resolved on the run-open path.** `roster_ok()` calls the pinned `flight2_g6prior.check()`, whose `cut_ok()` rejects an uncommitted decision-log change, requires the ID exactly once at HEAD with its line unchanged since addition, and restricts the actor to `human:david` or the specified flight-2 delegation. Thus G14 refuses the worktree-only or any-actor cut that the unchanged `g6_ok()` would accept.

**MAJOR — recovery provenance: unresolved.** The reported `score_flight2.py` and recovery-runner hashing scope was not changed.

**MAJOR — sealed-file recheck: unresolved.** The reported `_sealed()`/`_OPEN` behavior in `score_flight2.py` was not changed.

I found no new blocking problem introduced by the supplied fixes. This is a code-path assessment; the supplied self-test results do not establish that the nominal G14 safeguard issue is closed.

VERDICT: NOT CHECKED: nominal G14 safeguards; recovery provenance; sealed-file recheck
