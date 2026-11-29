# Flight 2 Amendment 12 revision 2: code (2026-11-13)

Code checker: openai/gpt-6-sol through shared/llm.py (served model None; provider Azure). A model family other than the authors' (Claude); no part in the work; blind of the author's recommendation (sent no prior, no verdict string). Prompt sha256 f79a10de421e4881; files sent: 2026-11-13-flight2-amendment-12-code-DIFF.md, code-excerpts.txt.
Usage: {"prompt_tokens": 16285, "completion_tokens": 1873, "total_tokens": 18158, "cost": 0.059441, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 16282, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.059441, "upstream_inference_prompt_cost": 0.040711, "upstream_inference_completions_cost": 0.01873}, "completion_tokens_details": {"reasoning_tokens": 1229, "image_tokens": 0, "audio_tokens": 0}}

Bears on: flight 2 Amendment 12

---
**No blocking finding.** The patch implements the judged E3 calibration for flight 2.

- **OFF is registered.** With all three options off, the new frequency branch and metadata branch do not run. Calibration retains the pinned numerical steps in the same order (estimator diff, hunks at original lines 265–273 and 370–372). `fit_gap` uses the same bounds, first minimisation, gradient calculation, and returned values as pinned; the extra refit branch is skipped (fit-gap diff, hunk at original lines 523–552). The default `run_e3` call still expands `CAL_KW`, and its fitted record gets no `e3_a12` key (preflight2 diff, hunks at lines 187–235). Other callers need not opt in.

- **ON is the trial fit.** `_d_by_freq` counts `at.i` from calibration’s single-component stage-1–2 `at`; it works separately on MC and CR rows, profiles `GRID_D` at each group’s registered `c`, falls back below 200 frequent-item rows, and changes only that group’s items with at least 30 rows when the selected `d` differs (estimator diff, new helper and hunk at lines 265–273). `_profile_d_at` preserves `_d_at`’s clipping, likelihood, grid iteration, and first-maximum tie rule (compare `e3_dfix2.py` lines 114–127). With the supplied options, both `fit_gap` minimisations have the trial’s free dose bounds; an ABNORMAL first pass restarts from `theta0` at `1e-10`, returns `r2.x`, and exposes `r2.success` as `converged` (estimator diff, lines 577–620; `e3_dfix2.py` lines 76–113). The trial’s calibration wrapper only captures item indices; its rival-fit stubs do not change the E3 item, prior, or gap fit (`e3_dfix2.py` lines 129–197).

- **Coverage and safeguards.** Every `job_e3` invocation—including real variants/arms and null worlds—passes `CAL_KW_A12`; `job_e3spread` uses the same calibration kwargs as the current E3 job (flight2 diff, lines 786 and 824). The existing `gap_fit["passes"][*]["converged"]` validity check therefore reads the refit outcome (preflight2 diff, lines 235 onward). No shown exception, serialization, or determinism path defeats that coverage.

- **MINOR — diagnostic record shape differs from the trial.** The new frequency-call records omit the trial’s `old`, `new`, and `rows_at_freq_d` fields, although they retain the selected values under other names and record each call (estimator diff, `_d_by_freq`; `e3_trial4.py` lines 143–168). This does not change the fit; a consumer expecting the trial record schema would need adapting.

VERDICT: CHECKED
