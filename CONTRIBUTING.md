# Contributing to LearnerSim

The simulator grows by evidence: an article that sources a constant, a rival form that beats the default, a data
test that tells two forms apart, a steward who runs the scorer on data we cannot see. Anyone may contribute, and an
agent may do the work for you.

**No study needs approval to start.** Take any issue, or start a study no issue names. You pre-register it yourself,
run it, and submit the outputs. A contribution merges when the automatic checks pass and a maintainer approves the
output. Nothing about your plan is approved in advance; the checks confirm it was committed before its results.

Everything here is development evidence unless it carries a validated tag (README.md). Please read the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Set up

    python3 -m pip install -r model/requirements.txt     # Python 3.13, the pinned versions
    git config core.hooksPath .githooks                   # the name check runs before each commit
    python3 checks/fast_tier.py                           # minutes: confirms your machine reproduces the reference

Every run sets `OMP_NUM_THREADS=1`. Outside contributors work on a fork; maintainers on a branch.

## What you can pick up

The open issue list, `contributing/open-issues.md`, is written by `tools/issue_list.py` from the model's own
registries, so it moves with the model and is never a hand-kept wish list. Each kind has an issue template.

| kind | read from | done looks like | template |
|---|---|---|---|
| Source a constant | `model/constants.yaml`, constants flagged `unsourced` | a primary source with its location, or a planned data comparison with a floor | Add an article or source |
| Fill a target's estimand (T1) | the target ladder (`model/target_registry.py`) | each missing field filled from the cited paper with its page, or recorded `unreported` | Add an article or source |
| Confirm a target's age match | `age_status` in the target registry | an on-age source; a band review if it contradicts the band | Add an article or source |
| Give a target a fingerprint | targets no ablation singles out | a data test or a statistic that only one mechanism moves | Rung C4 |
| Help a mechanism climb a rung | `certainty.rung` in `model/mechanisms.yaml` | the evidence for the next rung (below) | Rung C1 to C6 |
| Build or score a rival | rivals with no recorded evidence | a switch, off by default and byte-identical when off; a pre-registered rival test | Propose or test a rival |
| Run an experiment | rivals' data predictions | a study design run with real learners, aggregates returned | Experiment |
| Bring an article | an issue you open | registered; mapped to mechanisms, targets and rivals; a study plan | Add an article or source |
| Read a finding | a study's result | a proposed explanation or mechanism, with what would test it (guidance on teaching designs goes to learning-wiki) | Report or read a finding |
| Replicate or challenge a study | any committed study | a re-run from its folder; mismatches with sign and size | Replicate |
| Run the scorer on your data | you hold data we cannot read | aggregates only (`steward/README.md`) | Data steward |

### The rungs a mechanism climbs

Each rung is earned by one kind of evidence, and each has its own issue and pull request template. You can supply the
evidence for any rung whose rungs below already stand.

| rung | evidence it needs | what a contributor can do |
|---|---|---|
| C1 | written rivals, a null, a falsification signature, conditions | write or revise the review |
| C2 | the mechanism behind a switch; closed-form checks that the code computes what the equation says | build the switch byte-identical when off; derive one closed-form case and test it |
| C3 | calibrated: it fits the targets it moves without harming others | run the rival test against every target it moves (two questions: is the default rejected; which alternative leads) |
| C4 | discrimination: public data show something only this form predicts | find or plan the data test that tells it from its rivals, with a planted floor and positivity |
| C5 | a test flight's primary claim passes on held-out data | propose the flight claim and its verdict; the maintainers run it on sealed data |
| C6 | the same claim passes on a second dataset | bring a second dataset, or a steward who will run it |

C2 and C4 are usually the most useful: closed-form checks are cheap and catch real bugs, and a discriminating data
test is the evidence the model lacks most. Each mechanism's `focus_score` (in `model/mechanisms.yaml`, and the order
of the issue list) ranks which next rung would matter most. A rung change needs no model version (VERSIONING.md).

## How a contribution gets in

1. **Pick an issue, or bring your own question or article.** No assignment or approval is needed.
2. **Work on a branch** (a fork for outside contributors) and open the pull request against `dev`, not `main`. An agent
   may do the work; say so in the pull request. `main` always holds the latest released version, so it matches the
   published research release built on it; `dev` collects the work for the next version and merges into `main` only at
   a release, which is tagged and published at once (decided 10 Dec 2026). A pull request against `main` is only a
   release merge from `dev`.
3. **Pre-register before any run.** Copy `experiments/_template/preregistration.md` to `experiments/<study-id>/`, fill
   it (arms, targets, the planted detection floor, the threshold, the verdict strings) and commit it **on its own**,
   before any result exists. A change after that is an `amendment-<n>.md`, committed before the results it governs.
4. **Run it**, smallest tier first (`contributing/TEST-TIERS.md`), long jobs through `contributing/runner.py`.
5. **Open a pull request** with the template for its kind (`?template=source.md`, `rival.md`, `finding.md`,
   `steward.md`, `experiment.md`, `rung-c1.md` ... `rung-c6.md`). The checks run.
6. **A maintainer approves the output**: a member of the approvers team named in `.github/CODEOWNERS`; the ruleset
   on `main` sets how many approvals a change needs. Changes to defaults, bands or the scorer should get a second
   maintainer's review. One exception: a pull request a maintainer's own agent opens for that maintainer's work may be
   merged by the agent on the maintainer's authority once every required check passes (the ruleset's admin bypass).
   Pull requests from anyone else always wait for a maintainer's review; an agent never approves or merges them. A
   band, target or check change still needs its band review and label first.
7. **Merge** with an ordinary merge commit (not squash or rebase): squashing would put a plan and its results in one
   commit and the pre-registration check would then fail on `main`.

A new switch merges **off by default**. It joins the release base only when the monthly validation picks it as the
most probable form in its family.

### The checks (CI runs every one; run them locally first)

| check | command | passes when |
|---|---|---|
| name check | `python3 tools/namecheck.py .` | no file names anything this public repository must not contain (private ids and paths, private links, withheld terms) and no file passes 1 MB. The rules are kept privately and CI runs them; without them a local run checks the size limit only |
| target reads | `python3 tools/check_targets_reads.py` | no script opens the target registry's first part on its own |
| fast tier | `python3 checks/fast_tier.py` | the release base is the reference's; outputs byte-identical to the reference (to 1e-9 across CPUs); every plant found; fast targets in band (checks/README.md) |
| state-estimator smoke | `python3 checks/estimator_smoke.py` | the current estimator (`checks/state-estimator.yaml`) reports its default, passes its self-test and reproduces its reference |
| mechanism registry | `cd model && python3 test_mechanisms_registry.py` | the provisional-rung rule holds (D0019) |
| plain names | `python3 checks/test_plain_names.py` and `python3 checks/test_plain_name_directions.py` | every constant, target, mechanism and known-answer test has a plain name and definition in `model/plain_names.yaml`, no held-out target has one, and each direction a definition states agrees with the code |
| identity tests | `python3 checks/test_<switch>_identity.py` | a switch at its default gives byte-identical output |
| pre-registration first | `python3 tools/check_prereg.py` | every result in `experiments/` was committed after its study's plan |
| band review | `python3 tools/check_band_review.py` | a pull request that edits a band, a target's band or role, a fast target, a plant or a reference carries the `band-review` label |
| held-out values | `python3 tools/check_sealed_values.py` | no file gains a held-out statistic's value: a name in `checks/sealed-keys.json` within 80 characters of a number, or holding a number in JSON or YAML, beyond the hits that predate the check (D0047) |
| held-out bands | `python3 tools/seal_bands.py --check` | no held-out band, target value or registry record that holds a number is stored here; they are read from a private file (D0068) |
| wiki references | `python3 tools/check_wiki_refs.py` | report-only for now: counts the sourced figures with and without a learning-wiki record |

### Rules that every contribution keeps

- **No change to a model output without saying so.** A new mechanism sits behind a switch that is off by default and
  leaves the fast tier byte-identical. A change meant to move the reference says why, regenerates it in the same
  commit, and is a release-base change that waits for the monthly validation and a D-record.
- **No band, target or check edit without a band review**, linked from the pull request; once it is linked, the
  pull request's author adds the `band-review` label (D0040; it was the maintainer before). A band edited to make a model pass is the failure this rule exists for.
- **The study rules.** Check the detection floor before reading any real number (plant a known effect in data shaped
  like the real data and confirm the instrument finds it). Check positivity before fitting ("unanswerable" is an
  answer; "null" is not the same answer). Controls are family-matched and deranged, and the size of what they control
  for. Permute the unit the treatment was assigned to. Where the statistic is a slope, each stratum gets its own.
  Every threshold is signed. Every coded construct names its coder and the reference it was checked against. Graded
  outcomes are noisy: state their reliability, and read a surprising relationship as a property of the measure
  before reading it as a finding.
- **Data never enters the repository.** Only aggregates are committed. Each corpus a script reads is recorded in
  `data/data-sources.json` (where it comes from, its licence, how to fetch it) in the same commit that first reads it.
- **Sources.** A figure comes from the primary source, with its table, figure or page. A number read off a secondary
  page is a lead, not a source. Every source a figure in the parameter files rests on gets a learning-wiki record
  holding that figure: the kit's agent, or you, opens the learning-wiki pull request.
- **What a contributor never gets**: the sealed held-out data, the held-out seeds or a way to override a spent seed,
  or a merge on their own approval. An agent never merges and never runs the monthly validation.
- **Credentials** come from environment variables, never a file in the repository or a command argument.

## Monthly validation

Once a month the maintainers score everything merged that month against data no contributor has seen. The release
base changes only on that count:

1. The month's candidates are frozen on the first of the month: every merged switch, rival and target change, with
   its registration.
2. A rival test on development seeds picks each family's leader (is the default rejected; which alternative leads).
3. A counted run on fresh held-out seeds, then on a held-out corpus the candidate has never touched, under
   pre-registered verdicts.
4. A validation note is published: what passed, what failed, which defaults changed, which seeds and data were spent.
   Contributors see the verdicts and aggregates, never the held-out rows.

## Where to ask

Open an issue with the template that fits; for anything else, a "Report or read a finding" issue. Versioning is in
VERSIONING.md, the decision log in `decisions/` (each setting's reason, D0001 onwards), and the licences are MIT for
code (`LICENSE`) and CC BY 4.0 for text, the component records and documentation included (`LICENSE-CC-BY-4.0`).
