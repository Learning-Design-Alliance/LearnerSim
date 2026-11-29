# P8 Amendment 2: fresh cross-family review, round 1 (2026-11-12)

Reviewer: openai/gpt-6-sol through shared/llm.py (served model: None; provider Azure; generation gen-1794488164-UnEDULzDgCwZpWRxhmlR). Not an author; no part in the work. Prompt sha256 67e094fb1d3244b9; files sent: model/rival_spacing_p8_amend2.py, model/out/spacing-p8/amendment2-diagnosis.json, model/out/spacing-p8/amend2/practice-check.json, model/out/spacing-p8/amend2/mfloor.json, model/out/spacing-p8/amend2/mfloor-pairing-diagnostic.json, model/out/spacing-p8/amend2/identity.json, model/out/spacing-p8/AMENDMENT-1-quitting.md, excerpt: rival_spacing_p8.FROZEN-docstring-and-amendments-1-7.py.txt, excerpt: rival_spacing_p8.FROZEN-verdict-functions.py.txt.
Usage: {"prompt_tokens": 43239, "completion_tokens": 2388, "total_tokens": 45627, "cost": 0.131976, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 43236, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.131976, "upstream_inference_prompt_cost": 0.108096, "upstream_inference_completions_cost": 0.02388}, "completion_tokens_details": {"reasoning_tokens": 1034, "image_tokens": 0, "audio_tokens": 0}}

Bears on: p8-spacing-test

---
## 1. Changes and verdict strings

- **(1) Practice-matched pair — partly justified.** The diagnosis in §1 attributes essentially all of the observed 4.6% attempt gap to mastery-policy assignment, and §2 reports successful assignment-identity checks. That supports yoking assignments. It does **not** establish equal *attempts*: `YokeRNG.binomial` replaces `base`, but the arm makes its own skip draw, and `YokeRNG.poisson` leaves optional practice its own. Nor does it establish that a yoked, quitting-off effect is solely an effect through component half-lives.
- **(2) Rival A and NO_DECAY — justified.** §3 preserves the stated forgetting-only rival: refitted forgetting with the spacing rule off. Switching decay off would test a different rival.
- **(3) Practice check — partly justified.** §4 retains the prior 2% volume and 10% quitting thresholds; the reported direct-loop and `patterns.main` checks pass. But `practice_rule` measures aggregate year-2 maths attempts, not equal attempts per learner, across the whole run, or in other domains. Passing is a tolerance check, not proof of equal practice dose.
- **(4) Meaning of a pass — partly justified.** §5 plainly discloses that the headline now requires matched Q2 and Q3. The proposed evidence is narrower than some of its strings claim, for the reasons below.

For the **new strings** (§2; `q2m`, `q3m`, `combined`):

- **“MATCHED: … LOWERS/RAISES P8” — justified** as labels for the sign of the matched paired 99% CI. **“NO DETECTABLE EFFECT” — justified** only as failure to detect one, not evidence that there is none.
- **“NOT CARRIED,” “CARRIED PARTLY,” “CARRIED,” and “NOT ASSESSED” — partly justified.** “NOT ASSESSED” accurately describes the specified gate. The other labels describe a *point-estimate half-effect rule*, not demonstrated causal shares: `q2m` compares `m_m` from 20 seeds with `m_o` from 10 and does not use its reported CI for the half-effect decision. “No matched lowering” can mean an imprecise estimate, not that dose and quitting carried the effect.
- **“MATCHED RIVAL A DISTINGUISHABLE” — justified** as a paired-CI difference test. **“INDISTINGUISHABLE” — not justified** as worded: `q3m` assigns it when a CI includes zero, which does not establish equivalence. **“NOT ASSESSED” — justified** when there is no confirmed GO point.
- **Three combined strings — partly justified.** `combined()` implements §5’s stated conjunction and distinguishes frozen-only from matched support. Calling that conjunction support *at matched practice* overstates what the attempt-tolerance check and the Q3 difference test establish. The frozen-conditions-not-met string accurately reports its gate.

## 2. Undisclosed changes to PASS

**None of the listed changes to the headline is hidden:** §§2 and 5 expressly replace the frozen-only headline and say which pair carries Q2/Q3’s direction. §4 expressly changes matched n from 10 to 20 after a failed floor. The frozen statistic, band, cut, CI level, thresholds and frozen seeds are said to remain unchanged (§5). The important *interpretive* gap is that §2 calls the contrast equal-dose while its code and §4 check only approximate equality of one aggregate attempt measure.

## 3. Choices made after seeing governed results

**Yes, disclosed:** the 4.6% failure motivated the assignment yoke (§§0–2); the §1 diagnosis selected that path; §4 raised matched n from 10 to 20 after F4m failed at 10; and §4 says F4m’s Q3 false-positive allowance was set to .02 after a synthetic trial exceeded .01. The amendment reports the earlier identity and practice checks (§§2, 4). I see no stated loosening *after their reported identity results*; those checks are not a substitute for outcome-validity checks.

## 4. What the yoke holds equal

It holds **assigned counts per learner, day and taught domain** equal, not completed practice dose (`YokeRNG.binomial`, `poisson`; §2). Skips and optional items can differ; §4’s measured maths differences are small, but are not zero or guaranteed small for every counted arm. The yoke also changes the comparison teacher’s response: its extra assignments follow the *full* learner’s accuracy, not its own (§2(b)). That is a second intervention, explicitly disclosed. Its timing and learner-level allocation can affect P8 even when aggregate attempts match; the pair can therefore pass or fail for reasons other than a half-life-only effect.

## 5. Decidability

§2 specifies the matched pair for Q2/Q3 and the original pair for frozen Q1/Q2s and the frozen strings. The **matched CI uses 20 paired seeds**, not 10; only the first 10 are shared with the frozen pair. A 99% CI can decide its stated *detection* rule, but not equivalence or the claimed causal carry. Unreadable as claimed: a matched CI including zero (“no detectable effect”), a rival CI including zero (“indistinguishable”), and a half-effect point-estimate classification when its reported 10-shared-seed CI straddles the half point.

## 6. Findings

**BLOCKING — fix before registration**
1. Reword the Q3 equivalence string and the “carried by dose and quitting” conclusions, or specify tests that warrant those claims (`q2m`, `q3m`; §2).
2. Define the headline as an *assignment-yoked, quitting-off, approximately attempt-matched* contrast, or add controls/checks sufficient for the stronger equal-dose, half-life-only claim (§§2, 4–5).

**ADVISORY**
- Report learner-level and other-domain attempt differences alongside the aggregate maths rule, especially for rival GO arms (§§2–4).
- Report uncertainty for the half-effect comparison as prominently as its point-estimate label; do not treat an inconclusive CI as evidence of no effect (`q2m`).
