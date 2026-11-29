# P8 Amendment 2: fresh cross-family review, round 2 (2026-11-12)

Reviewer: openai/gpt-6-sol through shared/llm.py (served model: None; provider Azure; generation gen-1794488596-aNtoKe1yi9oAAIqepHi5). Not an author; no part in the work. Prompt sha256 27308e5aa7cdb877; files sent: model/rival_spacing_p8_amend2.py, excerpt: REVIEW-ROUND-1.md, excerpt: REVIEW-RESPONSE.md, model/out/spacing-p8/amendment2-diagnosis.json, model/out/spacing-p8/amend2/practice-check.json, model/out/spacing-p8/amend2/mfloor.json, model/out/spacing-p8/amend2/mfloor-pairing-diagnostic.json, model/out/spacing-p8/amend2/identity.json, model/out/spacing-p8/AMENDMENT-1-quitting.md, excerpt: rival_spacing_p8.FROZEN-docstring-and-amendments-1-7.py.txt, excerpt: rival_spacing_p8.FROZEN-verdict-functions.py.txt.
Usage: {"prompt_tokens": 46353, "completion_tokens": 2562, "total_tokens": 48915, "cost": 0.141501, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 46350, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.141501, "upstream_inference_prompt_cost": 0.115881, "upstream_inference_completions_cost": 0.02562}, "completion_tokens_details": {"reasoning_tokens": 1266, "image_tokens": 0, "audio_tokens": 0}}

Bears on: p8-spacing-test

---
## 1. Changes and new verdict strings

- **(1) Practice-matched pair — partly justified.** The diagnosis attributes essentially all of the observed 4.6% attempt gap to mastery-policy assignment (§1), and the identity and practice checks support the proposed assignment yoke (§2). But it equalises *assignments*, not completed attempts: skips and optional practice remain arm-specific (`YokeRNG.binomial`, `poisson`). Switching quitting off also changes both arms.
- **(2) Rival A and NO_DECAY — justified.** Rival A retains refitted forgetting while removing spacing’s effect on component half-lives. NO_DECAY would instead remove forgetting (§3).
- **(3) Practice-equality check — partly justified.** It retains the prior 2% volume and 10% quitting limits, and the reported checks pass (§4). `practice_rule` tests aggregate year-2 maths attempts and quit share; it cannot establish equal learner-level dose, timing, or other-domain attempts. The counted-run rule appropriately voids matched readings if a matched arm fails.
- **(4) Meaning of a pass — partly justified.** Section 5 plainly adds matched Q2 and Q3 requirements and narrows the claim. The remaining partial-support wording overinterprets a failed matched comparison.

**New strings (§2; `q2m`, `q3m`, `combined`):** The matched **LOWERS**, **RAISES**, and **NO DETECTABLE EFFECT** strings are **justified** as descriptions of the paired 99% CI; “no detectable” is not “no effect.” **AT LEAST HALF** and **UNDER HALF** are **partly justified**: they accurately say “point estimate,” but their decision compares a 20-seed matched mean with a 10-seed original mean; the attached 10-shared-seed CI does not decide the label. **NO MATCHED LOWERING DETECTED** and **NOT ASSESSED** are **justified** as carefully qualified descriptions of their gates. Q3 **DIFFERS**, **NOT SHOWN TO DIFFER**, and **NOT ASSESSED** are **justified** as CI-test labels, not equivalence claims. Combined **AT YOKED ASSIGNMENT WITH QUITTING OFF** and **frozen conditions not met** are **partly justified** as the specified conjunction and gate, respectively, subject to the dose limits above. Combined **ONLY WITHOUT THE ASSIGNMENT YOKE** is **not justified**: matched arms also switch quitting off, and failure to detect a matched effect does not show that the yoke caused its disappearance.

## 2–3. Changes and timing

**No change to PASS is hidden in the prose.** Sections 2, 4 and 5 expressly change the headline, add a half-size point-estimate requirement and Q3 paired-difference test, and raise matched *n* from 10 to 20. They say the frozen statistic, band, cut, CI, thresholds and frozen seed roles stay fixed. The matched test uses ten additional pool seeds (§2), not just the ten frozen counted seeds.

**Yes, choices followed results, and they are disclosed:** the 4.6% failed check prompted the yoke (§0); the diagnosis selected assignment (§1); the failed synthetic floor at *n*=10 prompted *n*=20 (§4); and the Q3 F4m allowance became .02 after a synthetic trial exceeded .01 (§4). Identity and practice results are also reported (§§2, 4). The amendment states that no counted P8 value had been seen. I find no stated rule loosened *after* the identity checks.

## 4–5. Interpretation and decidability

The yoke fixes assigned counts for each learner, day and taught domain, **not practice dose by design**. Arm-specific skipping and optional practice can still alter attempts (`YokeRNG.binomial`, `poisson`); the measured maths aggregate is close, not identical (§§2, 4). Giving a learner extras on the *reference learner’s* low-accuracy days instead of their own is another intervention. Its allocation and timing can move P8 despite similar total attempts. Thus a pass or failure need not be a half-life-only result; §2 now acknowledges this.

The direction is specified coherently: matched Q2/Q3 decide the additional directional readings; original arms retain frozen Q1, Q2, Q2s and band-based Q3 (§2). The matched directional CI actually uses **20 paired seeds**; ten are shared for the reported half-effect CI. These rules yield labels, but a 99% CI including zero is **unreadable as evidence of absence or equivalence**. A half-size label whose attached CI straddles zero is likewise unreadable as a demonstrated half-size difference; its point-estimate classification remains mechanically decidable.

## 6. Findings and round-1 fixes

**Round-1 blocking 1 — resolved:** the causal-“carried” and “indistinguishable” labels were replaced with qualified point-estimate and non-detection language (§2; `q2m`, `q3m`). **Blocking 2 — resolved:** §§2 and 5 now deny exact equal-dose or half-life-only identification and name the yoked-assignment, quitting-off contrast.

**NEW BLOCKING — fix before registration**
1. Replace **“ONLY WITHOUT THE ASSIGNMENT YOKE”** with wording that does not isolate the yoke or turn non-detection into absence. Both interventions differ between the frozen and matched comparisons (§2; `combined`).
2. Reconcile the blinding record: §4 says floor P8 values are “never written,” but `job()` writes `"stats": {F.P8: v}` into raw `mfloor` job files, which `mfloor()` then reads. This does not prove a person saw a value; it does make the stated safeguard false. Correct the description and specify handling before registration.

**ADVISORY:** Keep the counted learner-correlation and other-domain totals alongside the maths rule (`run2`), and foreground that the half-size CI is report-only and covers just ten shared seeds (`q2m`).
