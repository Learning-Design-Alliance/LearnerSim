# Flight 2 Amendment 12: re-check of the applied E3 change (2026-11-13)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's recommendation (sent no prior, no verdict string). Prompt sha256 e848891294ef540b; files sent: PREVIOUS-REPORT.md, FIXES.md, applied-state.diff, selftest-g2.json, score_flight2-reading-excerpt.txt, preflight2-run_e3-excerpt.txt.
Usage: {"prompt_tokens": 12539, "completion_tokens": 728, "total_tokens": 13267, "cost": 0.038626, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 12536, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.038626, "upstream_inference_prompt_cost": 0.031346, "upstream_inference_completions_cost": 0.00728}, "completion_tokens_details": {"reasoning_tokens": 516, "image_tokens": 0, "audio_tokens": 0}}

Bears on: Q5; flight 2 Amendment 12

---
The MAJOR self-test item is resolved. The revised test makes the forced first-pass x differ from the refit result, checks that the returned x is not that first x, and checks the no-refit path returns it unchanged. The supplied results report that the applied test passes and the relevant mutants fail. I see no new blocking problem in that fix.

For the BLOCKING item, the code confirms that E0, E1 and E2 come from the amended calibration and enter the per-set model table. It does **not** show the downstream clause or string logic. I therefore cannot verify the authors’ decisive assertion that none of those outputs is read there. If they are report-only ablations, the proposed disclosure is an adequate answer rather than a code change; the excerpt is insufficient to establish that condition. The supplied files also state the disclosure’s proposed text but do not show it in the amendment.

VERDICT: NOT CHECKED: downstream consumption of E0/E1/E2 and incorporation of the disclosure not shown
