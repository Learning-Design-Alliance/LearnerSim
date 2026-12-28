# LearnerSim

LearnerSim (this repository) is a whole-learner simulator. Its aim is to simulate learners of every kind (children,
adolescents, adults and professionals), in every setting (classrooms, workplaces, self-study, online courses, tutoring)
and in every discipline: simulated learners whose knowledge, memory, motivation, help-seeking and social ties change
over time, built from published research and tested against patterns reported in it and in open datasets. Version 1,
the first version, is calibrated and tested on one slice of that: school mathematics for learners aged about 8 to 11,
over two school years. Later versions add ages, subjects and settings. A design for another age, another subject or a
self-paced course still runs, but on what there is: the same children, their maths skills (or word lists), and a class
with a teacher. An age of 35 gives exactly the numbers of 10. The report says so in its first sentence and over every
table, and its JSON says so in `ran_instead`. Every result here is **development evidence**
unless it carries a validated tag.

Licences: the code is under the MIT licence (`LICENSE`); the component records, the parameter and target files'
text, the documentation and every other text in this repository are under Creative Commons Attribution 4.0
International (`LICENSE-CC-BY-4.0`).

Website: `site/`, served by GitHub Pages. `site/index.html` is the landing page, with `how-it-works.html`, `theory.html`, `progress.html`, `methods.html`, `glossary.html` and `take-part.html` beside it, static pages sharing `site/assets/`, built by `python3 tools/site/build.py` (`--check` checks they are current; `tools/site/README.md`). The model explorer, `site/explorer.html`, is one page showing the mechanisms, targets and sources from the registries (open it as a file; `python3 tools/build_explorer.py` rebuilds it, `--check` checks it is current).

Guidance on teaching designs is kept in the [learning-design wiki](https://wiki.learningdesignalliance.org/), not here.
LearnerSim's comparisons of designs are predictions to test, and its website links to the wiki's pages.

## Layout

| folder | what |
|---|---|
| `model/` | the simulator and its registries: `world.py` (the world), `response.py` (the observation model), `patterns.py` (the pattern statistics), `targets.py` (the bands), `release_base.py` (the release base, D0002), `constants.yaml`, `mechanisms.yaml`, `flight.yaml`, `targets*.yaml` (the target registry, split into parts under the size limit; `targets_files.load()` reads them as one) |
| `model/flights/` | the scripts that ran and scored the three test flights on the KDD Cup 2010 files, as they flew less two of flight 2's secondary rivals the release does not publish (`model/flights/README.md`); flight 2's driver and scorer are `model/flight2.py` and `model/score_flight2.py` |
| `shared/` | helpers more than one script needs (statistics, data locations) |
| `data/` | `data-sources.json`: where each open corpus comes from, its licence and how to fetch it. No data is committed |
| `formal/` | machine-checked proofs in Lean 4 (no Mathlib): the scoped mastery claim, proved conditional on named premises, with the lemmas and counterexamples that support it and the Lean specification of the simulator's functions; `formal/README.md` says what is proved and what is not, and how to build and check it (`lake build`, then the axiom audit `check_axioms.py`); CI runs both on any change under `formal/` |
| `decisions/` | the decision log, D0001 onwards: each setting's reason in plain words, with sources |
| `checks/` | the fast tier run on every pull request and every push to `dev` and `main`, its reference outputs, and the equivalence record |
| `tools/` | `namecheck.py` (its rules are kept privately), run by the pre-commit hook and by CI; `check_my_change.py`, the one command that checks a change before a pull request; the contributor checks (`check_entries.py`, `check_prereg.py`, `check_band_review.py`, `check_wiki_refs.py`) and the issue-list generator (`issue_list.py`) |
| `experiments/` | contributed studies, one folder each, pre-registration first (`experiments/README.md`) |
| `contributing/` | papers, datasets, summaries and rival rules people have added, each with an example and a template; how proofs are checked; the generated open issue list, the test-tier and compute guide, and the job runner |
| `steward/` | the steward kit: the data shape, the helper that validates and scores on the steward's own machine, and the aggregates-only return format |
| `.githooks/`, `.github/workflows/` | the pre-commit hook and the CI workflow |

## Running

Python 3.13 with the pinned versions in `model/requirements.txt` (`python3 -m pip install -r model/requirements.txt`).
Every run sets `OMP_NUM_THREADS=1`.

    cd model
    OMP_NUM_THREADS=1 python3 patterns.py --seed 0          # one run, 1,500 learners, on world.py's defaults,
                                                            # which are the release base (D0002, D0026)
    OMP_NUM_THREADS=1 OVERRIDE=QUIT_CURVE=0 python3 patterns.py --seed 0   # the same with one switch off

A run writes `model/out/patterns-<version>-seed<seed>.json`. `OVERRIDE="NAME=value,..."` sets any module constant;
`N_LEARNERS=500` gives a smaller, faster world.

## Contributing

There are five doors, and none needs approval first: question a mechanism, check the math, add a paper, add data or a
safe summary of it, suggest an experiment. CONTRIBUTING.md starts with them, one screen each. See also CODE_OF_CONDUCT.md,
VERSIONING.md and CHANGELOG.md.

## Checks

    python3 tools/namecheck.py .     # the name check: must find nothing
    python3 checks/fast_tier.py      # the fast tier (minutes): see checks/README.md
    python3 checks/estimator_smoke.py   # the state estimator's smoke test (about 3 minutes)

Enable the pre-commit hook once per clone: `git config core.hooksPath .githooks`.

The name check's rules are not in this repository, since a list of what must not appear here would publish it. The
maintainers keep the rule file privately and point the check at it with `NAMECHECK_PATTERNS=<file>`; CI reads it from
the repository secret of the same name. Without the rules, a local run prints a notice and checks only the 1 MB size
limit; CI fails.
