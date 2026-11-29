# Flight 2 Amendment 12 revision 2: recheck-review (2026-11-13)

Reviewer: google/gemini-4-argon through shared/llm.py (served model None; provider Google). A model family other than the authors' (Claude); no part in the work; blind of the author's recommendation (sent no prior, no verdict string). Prompt sha256 9929ecc435696d75; files sent: PREVIOUS-REPORT-review.md, 2026-11-13-flight2-amendment-12-DRAFT.md, decisions.txt.
Usage: {"prompt_tokens": 27593, "completion_tokens": 599, "total_tokens": 28192, "cost": 0.061176, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.061176, "upstream_inference_prompt_cost": 0.055186, "upstream_inference_completions_cost": 0.00599}, "completion_tokens_details": {"reasoning_tokens": 0, "image_tokens": 0, "audio_tokens": 0}}

Bears on: flight 2 Amendment 12

---
### Re-check of Blocking Items and Fixes: Flight 2 Amendment 12 (Revision 2)

1. **BLOCKING Item 1 — Remove post-hoc 1-of-30 invalid-world allowance (A12.2(e) Clause 1):**
   * **Status: RESOLVED.** Clause 1 in A12.2(e) now strictly requires 0 of 30 invalid judged worlds ("The rule fails on validity if any of the 30 judged worlds is invalid"), matching C7 and fulfilling Q4. A12.2(f), the in-flight rule (s4.3b), A12.8, and A12.9 Q3 have all been updated consistently, and the associated pair/clause exclusion logic has been dropped.

2. **BLOCKING Item 2 — Require a new `human:david` decision for `G6 assist17 accepted:` under the new E3:**
   * **Status: RESOLVED.** The G6 gate in A12.2(e), the code spec in A12.8, and A12.9 Q2 now explicitly require that any `G6 <corpus> accepted: <Rnnnn>` decision must have `decided_by: human:david`, must postdate the committed version-2 FAIL record at the current `G6_FILES`, and must name that record's file and commit (enforced with a new `--gate-selftest` refusal for earlier decisions like).

3. **Major, Minor, and New-Problem Check:**
   * All major and minor items from the previous report have also been cleanly resolved: `pass_wording` in A12.3(e) now prints `<H_r> [<CI>]` alongside half A's `+.0023` selection margin; recovery H1–H3 (W0–W2) with `CAL_KW_A12` are added to the A12.3(f) Redo list (with pre-amendment labelling if printed prior to re-run); the `bridge06` N-centring upper bound (`+.0016452` $\rightarrow$ `+.0016`) is verified; the open net-drop separation on realism fix 1 is disclosed in A12.3(c)(6) and A12.3(d); and Q5's full-registration cross-family review is listed in A12.3(f), A12.6, and A12.9 Q4.
   * The fixes are internally consistent, maintain the seal on half B, and introduce no new blocking problems.

VERDICT: APPROVED
