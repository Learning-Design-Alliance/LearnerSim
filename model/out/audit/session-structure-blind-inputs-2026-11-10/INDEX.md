# Clean excerpts for a blind re-grade (session-structure-2026-11-10)

One file per target, built by `blind_excerpts.py` (PLAYBOOK §4.4, brief rule of 6 Nov 2026). A blind grader is given this folder and the primary papers each file names, and nothing else: not the literature notes, not PREREGISTRATION.md, not targets.yaml, out/, traces/, reviews/ or any ledger. Every line was filtered for simulator, model, run or base values; removals are logged by location only (out/audit/blind-excerpts-session-structure-2026-11-10-removed.tsv, which a grader does not need).

4 targets:

- [SS1_session_carry_r](SS1_session_carry_r.md)
- [SS2_momentary_lag1_r](SS2_momentary_lag1_r.md)
- [SS3_item_stability_r](SS3_item_stability_r.md)
- [SS5_residual_dll_excess](SS5_residual_dll_excess.md)

## The primary source for these four targets (added by the drafter, 10 Nov 2026)

The four targets are internal: their source is the programme's own pre-registered study of the XES3G5M corpus, not a
paper, so the filter removed the citation lines (they name repository paths). The "primary paper" a grader reads is the
study folder `a separate study`: `README.md`, the docstrings of `residuals.py` (pre-registered
design, verdict rules, CHANGES 1-5, the synthetic floor) and `batches.py` (exploratory), and the aggregates in its
`out/` (`xes-result.json`, `xes-batches.json`, `synthetic*.json`). That folder holds no output of the whole-learner
simulator: its "model worlds" are the study's own null worlds, drawn from its base model (variance-sources' facet model).
Read only the XES3G5M figures: the study's replication corpus (ASSISTments 2012-13) is reserved for a later flight, and
none of these targets rests on it. Grade each clause by its id; record anything else you read and mark the grade
blind: false if it is outside this folder and that study folder.
