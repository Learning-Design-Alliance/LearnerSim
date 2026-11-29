# Contributed studies

One folder per study, `experiments/<study-id>/`, named in lower case with hyphens (`spacing-rival-v7f-2027`). A
study needs no one's approval to start (CONTRIBUTING.md). It needs, in this order:

1. `preregistration.md`, copied from `_template/preregistration.md` and filled in, **committed on its own before any
   run**. It fixes the question, the arms, the statistic, the planted detection floor, the threshold and the verdict
   strings. CI's `tools/check_prereg.py` fails the pull request if any result file was committed in the same commit as
   the plan or before it (D0028).
2. Any change to the plan after it is committed goes in `amendment-1.md`, `amendment-2.md`, ..., each committed before
   the results it governs, saying what changed and why. The plan itself is not edited after its first result.
3. The script or scripts that run the study, with a docstring that records the design, the controls and what went
   wrong (the docstring is the primary record).
4. `out/` with the aggregate results (JSON), written by the scripts. No row-level data from any corpus is ever
   committed; `data/data-sources.json` records how to fetch each one.
5. `README.md`: what was asked, what came back, and the verdict string the plan fixed, word for word.

Long runs go through `contributing/runner.py` (measure, checkpoint, reap): see `contributing/TEST-TIERS.md`.

`_template/` is not a study and is skipped by the check.
