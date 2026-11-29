## Add an article or source

Closes #<issue>

- Reference (APA) and DOI:
- Figures used, each with its table, figure or page:
- Read level (full text, abstract, secondary):
- learning-wiki pull request for the figure's record:
- Entries changed (constants, targets, mechanisms), and confirmation that no value changed unless stated:

## Checks (CI runs all of these; run them locally first)

- [ ] `python3 tools/namecheck.py .` finds nothing
- [ ] `python3 tools/check_targets_reads.py` passes
- [ ] `python3 checks/fast_tier.py` passes (IDENTITY byte-identical unless this change says why not)
- [ ] `python3 checks/estimator_smoke.py` passes
- [ ] `python3 tools/check_prereg.py` passes (a study's plan was committed before its results)
- [ ] `python3 tools/check_band_review.py` lists no guarded change, or a band review is linked below
- [ ] `python3 tools/check_wiki_refs.py` run; any figure this change cites has, or is getting, its learning-wiki record

## Band review (only if a band, target, fast target, plant or reference changes)

Link: <!-- an issue or document with the review; a maintainer adds the band-review label -->

## Model outputs

- [ ] This change moves no model output (defaults byte-identical), **or** it is a switch that is off by default
- [ ] If it would move the release base: it says so here; it waits for the monthly validation and needs a D-record

Who did the work (a person, or an agent and who ran it):
