# Fresh independent review: the AT4_r restore (PROCESS 46)

Reviewer: openai/gpt-6-sol (asked for openai/gpt-6-sol; served openai/gpt-6-sol via Azure, shared/llm.py, zero data
retention, temperature 0.2, 2026-11-12T12:45:53Z, $0.031). A different model family from the author (Claude); no part in
the work. Given: the diff of target_uncertainty.py, mechanisms_registry.py, PLAYBOOK.md 4.4, code_anchors.yaml and
mechanisms.yaml; the audit's level-1 section; and the before/after context in `2026-11-12-review-at4r-restore/context.txt`.
Prompt: `2026-11-12-review-at4r-restore/review.py`. No model output beyond what the audit's level-1 section prints.
Advisory: objections to weigh, each checked against the code before anything changed.
Bears on: at4-r-miss

## Review (verbatim)

## BLOCKING

No blocking findings. The supplied 148-target comparison shows that the staged-band guard changes only AT4_r, and the four affected mechanisms remove its frozen pass rather than continuing to count a comparison the audit voided.

## NON-BLOCKING

- `check(): if k in recs and not _one_sided(...)` silently accepts a decision key absent from `recs`. Report a missing key explicitly; otherwise a misspelled or removed entry in `SIGN_BAND_DECISIONS` can pass this check.

- `check: for k, v in T.STAGED_AUDIT_AT4P8.items` checks a named audit table, not the resulting staged records. Add a regression assertion that AT4_r’s staged band, form, and tier remain the live sign-band values. That would test the failure addresses directly.

- `_one_sided()` treats any band with exactly one infinite endpoint as a sign band, including threshold bands such as `[-.05, inf)`. The current mismatch declarations leave the cited other targets unchanged, but the name and docstring overstate what this predicate establishes. Rename it or distinguish true sign bands where that matters.

## VERDICT

no blocking findings

## What was done with it

No blocking findings, so no re-check was owed. The three non-blocking points were taken:
- `check()` now reports a `SIGN_BAND_DECISIONS` key that targets.yaml does not hold, instead of skipping it.
- `check` now carries the regression directly: each `SIGN_BAND_DECISIONS` key is built in the staged view and
  must keep its live band and a non-interval form. Mutation-tested: with `staged_block` disabled, `--check` reports
  "AT4_r: the staged view gives interval on a staged band".
- `_one_sided()` is documented as a one-sided band (sign or threshold), which is what rules 2 and 3 apply to.
