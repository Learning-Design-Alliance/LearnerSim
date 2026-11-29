# P8 Amendment 2: confirmation review of the two round-2 fixes (2026-11-12)

Reviewer: google/gemini-4-argon through shared/llm.py (served model: None; provider Google; generation gen-1794490010-cAKLP7o2srqw4KyFXeQT). A model family other than openai (the round-1 and round-2 reviewer) and the authors'; no part in the work. Prompt sha256 97e56f4a62f498ee; files sent: confirm-excerpts.txt, 2026-11-12-adversary-p8-amendment2-rereview.md (blind excerpts: the round-2 diff, the combined reading and its code, the floor paragraph and the code that writes and reads the raw files, section 5, the frozen section 12; and the round-2 review).
Usage: {"prompt_tokens": 9083, "completion_tokens": 628, "total_tokens": 9711, "cost": 0.024446, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.024446, "upstream_inference_prompt_cost": 0.018166, "upstream_inference_completions_cost": 0.00628}, "completion_tokens_details": {"reasoning_tokens": 0, "image_tokens": 0, "audio_tokens": 0}}

Bears on: p8-spacing-test

---
**1. Blocking item 1 — Resolved.**
The amended partial-support string in section 2, `combined()`, and `selftest2()` is now `"P8 SUPPORTS SPACING OVER RIVAL A IN THE FROZEN PAIR; NOT SHOWN IN THE MATCHED PAIR (<the matched readings that did not meet the rule>)"` (Excerpt A, lines 120, 597, 971, 974). By contrasting "IN THE FROZEN PAIR" with "IN THE MATCHED PAIR," it avoids isolating the assignment yoke from switching quitting off. By saying "NOT SHOWN," it states a failure to meet the matched rules rather than claiming the effect is absent. The string and its parenthetical list remain mechanically decidable from `combined()` (Excerpt B): when `froz` is true and `mat` is false, the generator expression joins whichever of `v2m`, `carry`, and `v3m` did not satisfy its respective boolean prefix/suffix check.

**2. Blocking item 2 — Resolved.**
Section 4, the `mfloor()` and `mfloor_diag()` docstrings, and `mfloor()`'s `"blinding"` output field now match the code in `job()` and `mfloor()` (Excerpts A and C). Specifically, section 4 states that each job writes its seed's `P8_pre_post` to a gitignored raw run file under `out/spacing-p8/runs/amend2/`, which `mfloor()` reads in code while writing only SDs, rates, and practice tallies to the committed aggregates. Handling and blinding are specified clearly enough to register: the text states that no person or agent opens the raw files, the author has not, the raw files were deleted at the end of the drafting task, and spent-seed floor runs are distinct from counted values under frozen section 12 (Excerpts C and E).

**3. Unstated changes to what a PASS means — None.**
Neither fix alters which results count for or against spacing, the headline conditions, thresholds, or seeds. In `combined()`, the boolean conditions `froz` and `mat` are untouched; only the text literal for the `if froz:` fallback branch and its corresponding `selftest2()` assertions changed (Excerpt A, lines 594–600, 968–975). The clarification in section 2 that the 10-shared-seed CI is "report-only and does not decide the label" (Excerpt A, line 101) addresses the round-2 advisory note and matches the existing point-estimate rule.

**4. New blocking problems — None.**
The edits are restricted to the fallback verdict string, blinding descriptions, and a status section (Section 7) accurately recording the review history and hash pins. No verdict is made false and no stated safeguard is made untrue.

VERDICT: CONFIRMED
