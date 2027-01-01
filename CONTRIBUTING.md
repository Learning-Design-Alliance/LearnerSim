# Contributing to LearnerSim

LearnerSim is an open model of how people learn. It is built from published research, and it is wrong in places. You can
help find where. There are five doors. **None needs approval first, and each has a form that needs no code.**

| you want to | without code | with a file |
|---|---|---|
| [1. Question a mechanism](#1-question-a-mechanism) | [form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-rival.yml) | one Python file |
| [2. Check, simplify or prove the math](#2-check-simplify-or-prove-the-math) | [form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=math.yml) | one Lean or Python file |
| [3. Add a paper](#3-add-a-paper) | [form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=add-source.yml) | one short text file |
| [4. Add data, or a summary of data](#4-add-data-or-a-summary-of-data) | [form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=add-dataset.yml) | one short text file |
| [5. Suggest an experiment](#5-suggest-an-experiment) | [form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=experiment-idea.yml) | the form is enough |

Want a task instead? [What to work on](contributing/BACKLOG.md) is the short list: why each issue matters, its size, and where to
start. An AI agent may do the work for you; say so in the pull request. Please read the [Code of Conduct](CODE_OF_CONDUCT.md).
Something else? Use the form for
[reporting a finding](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=report-finding.yml).

**To add a file yourself:** press *Fork* on GitHub and untick "Copy the `main` branch only". Then:

    git clone --filter=blob:none -b dev https://github.com/<your-name>/LearnerSim
    cd LearnerSim
    git checkout -b my-change
    python3 -m pip install pyyaml          # doors 3 and 4 need no more than this
    # make your change, then:
    python3 tools/check_my_change.py       # runs only the checks your files need, and says what to fix

Commit, push, and open a pull request **to the `dev` branch**, not `main`.

## 1. Question a mechanism

**What you can change.** The model explains learning with small rules, called mechanisms: how a memory fades, why a
learner gives up, when practice sticks. If you think one is wrong, give the rule you would put in its place. We call that
a rival. It is added beside the model's rule and changes nothing until data favor it.

**An example.** [`example_lasting_memory.py`](contributing/rivals/example_lasting_memory.py): the model says a memory of a
question fades for good; the rival says a share never does. The file runs, checks itself, and prints where the two part.

**Do it.** Copy the example, change it, run it. [contributing/rivals/](contributing/rivals/README.md) has the steps, the
list of mechanisms, and how to take a rule all the way into the simulator.

**Or swap a whole part.** Eight parts of the simulator, such as how a memory fades or when somebody gives up, can be taken out and
replaced by yours while it runs. One command puts your part in, checks it, and shows which results change and by how much:
[contributing/parts/](contributing/parts/README.md). There is a form for
[a part](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-part.yml), and one for
[something the parts fail to tell each other](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-plug.yml).

**What we do with it.** We look for data that would tell the two rules apart, and say on GitHub what we find.

## 2. Check, simplify or prove the math

**What you can change.** Report a formula that goes wrong, offer a simpler one that gives the same numbers, or prove that
a rule always behaves.

**An example.** [`Example.lean`](formal/LearnerSimAudit/Example.lean): 30 lines that prove a lesson never lowers a skill and
never takes it past its limit.

**Do it.** [contributing/proofs.md](contributing/proofs.md) covers all three, with a first proof in five steps. You do not
need Lean on your own machine: GitHub builds the proofs in your pull request.

**What we do with it.** The computer checks each proof again on every change. A person reads what it claims.

## 3. Add a paper

**What you can add.** The reference, the DOI, what the paper found in your own words, and where each number is printed.

**What you may not add.** The PDF, the abstract, copied tables or figures, long quotations, or test questions. They belong
to someone else, and this repository is public.

**An example.** [`van-yperen-2014.yaml`](contributing/papers/van-yperen-2014.yaml).

**Do it.** Copy [`_template.yaml`](contributing/papers/_template.yaml) and fill it in. The check looks up the DOI and tells you
if it belongs to a different paper. [contributing/papers/](contributing/papers/README.md) says exactly what is allowed.

**What we do with it.** We compare it with the settings and results the model already uses. If it changes one, the change
names your file.

## 4. Add data, or a summary of data

**Never send learners' records.** Not a sample, not with names removed, not by email.

**Data anyone can get:** add a pointer, with the link and the license. Example:
[`pisa-2022.yaml`](contributing/datasets/pisa-2022.yaml). Steps: [contributing/datasets/](contributing/datasets/README.md).

**Data you cannot share:** make a summary on your own computer. One script reads your file, writes totals, and leaves out
any group so small that a person could be found in it. Try it on made-up data first:

    python3 steward/summarize.py example

You read the result before you decide to send it. [contributing/summaries/](contributing/summaries/README.md) has the steps,
what makes a summary safe, and a finished example.

**What we do with it.** We compare the totals with what the model predicts for learners like yours. Some open questions need a
particular analysis: [steward/requests/](steward/requests/README.md) lists them, with scripts you run in the same way.

## 5. Suggest an experiment

**What you can suggest.** Any study that could show the model wrong. The
[form](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=experiment-idea.yml) asks five plain
questions: what you want to find out, who takes part, what different learners do, what you measure and when, and what would
change your mind.

**An example.** "Half of two classes choose their practice questions; half get the same questions without choosing. A
quiz the same day and three weeks later. If the groups score the same, I am wrong."

**What we do with it.** The model often holds several explanations of the same behavior. We run your study in the simulator
once under each, and answer in the issue: could it tell them apart, how many learners would it need, and what could
hide the answer. If they all predict the same result, we say so and suggest a change. Ideas that pass join the list of
designs ready for a researcher. We do not run studies with learners for you, and a real study needs its own ethics approval
and consent.

## What happens next

1. **Checks run on GitHub.** On your first pull request a maintainer may have to press a button to start them. Most take
   under five minutes, a few up to twenty-five.
2. **One check needs a private list**, so from a fork it only looks at file sizes and says so. A maintainer runs the rest before
   merging. Nothing for you to do.
3. **A person decides.** An AI agent may help answer questions, but it never approves or merges your work. Only a maintainer
   does.
4. **If something is red** and you cannot see why, ask in the pull request. You are not expected to know our tools.
5. **When it is merged** it is on `dev`, and it reaches `main` and the website with the next version.

**Credit.** The file you add carries your GitHub name (`added_by`), or "anonymous" if you prefer. If you used a form, whoever adds
the file puts your name there. To be named as an author of the versions that hold your work, add yourself to
[`CONTRIBUTORS.yaml`](CONTRIBUTORS.yaml); it says how, and you may do it in the same pull request. AI tools are not named as
authors.

---

# Working on the model itself

The rest of this page is for people who take an issue from the list, run a study, or change how the model works.

**No study needs approval to start.** Take any issue, or start a study no issue names. You pre-register it yourself,
run it, and submit the outputs. A contribution merges when the automatic checks pass and a maintainer approves the
output. Nothing about your plan is approved in advance; the checks confirm it was committed before its results.
Everything here is development evidence unless it carries a validated tag (README.md).

## Set up

    python3 -m pip install -r model/requirements.txt -r checks/requirements-spec.txt     # Python 3.13, the pinned versions
    git config core.hooksPath .githooks                   # checks file sizes before each commit
    python3 checks/fast_tier.py                           # minutes: confirms your machine reproduces the reference

Every run sets `OMP_NUM_THREADS=1`. Outside contributors work on a fork; maintainers on a branch.

## The words used here

| word | meaning |
|---|---|
| mechanism | one of the model's rules about learning |
| constant, setting | a number in a rule |
| switch | a setting that turns a rule on or chooses between rules |
| target | a published result the model should reproduce, with the range it must fall in (its **band**) |
| release base | the settings of the current version |
| rival | another rule for the same behavior |
| rung (C0 to C6) | how far a mechanism has been checked, from a written idea to a test on new data |
| T1 | a target whose source is fully described: who, what measure, what design |
| floor, plant | a known effect put into made-up data, to show that a test can find it |
| fast tier | a small run of the whole model, compared with stored results |
| byte-identical | the same numbers to the last digit |
| held-out, sealed | results kept back so that the model can be tested on something it has not seen |
| flight | a formal test on real learners' records |
| D0001, D0002, ... | a recorded decision, in `decisions/` |

## What you can pick up

The short list of open issues is `contributing/BACKLOG.md`. The full tables, `contributing/open-issues.md`, are written by `tools/issue_list.py` from the model's own
registries, so they move with the model. Each kind has an issue template.

| kind | read from | done looks like | template |
|---|---|---|---|
| Source a constant | `model/constants.yaml`, constants flagged `unsourced` | a primary source with its location, or a planned data comparison with a floor | Add a paper |
| Fill a target's estimand (T1) | the target ladder (`model/target_registry.py`) | each missing field filled from the cited paper with its page, or recorded `unreported` | Add a paper |
| Confirm a target's age match | `age_status` in the target registry | an on-age source; a band review if it contradicts the band | Add a paper |
| Give a target a fingerprint | targets no ablation singles out | a data test or a statistic that only one mechanism moves | Rung C4 |
| Help a mechanism climb a rung | `certainty.rung` in `model/mechanisms.yaml` | the evidence for the next rung (below) | Rung C1 to C6 |
| Build or score a rival | rivals with no recorded evidence | a switch, off by default and byte-identical when off; a pre-registered rival test | Question a mechanism |
| Run an experiment | rivals' data predictions | a study design run with real learners, aggregates returned | Experiment - a full study design |
| Bring a paper | an issue you open, or a file in `contributing/papers/` | registered; mapped to mechanisms, targets and rivals; a study plan | Add a paper |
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
5. **Open a pull request** with the template for its kind (`?template=source.md`, `dataset.md`, `math.md`, `rival.md`, `part.md`, `finding.md`,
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

### The checks (CI runs every one)

`python3 tools/check_my_change.py` picks and runs the ones your files need. One by one:

| check | command | passes when |
|---|---|---|
| name check | `python3 tools/namecheck.py .` | no file names anything this public repository must not contain (private ids and paths, private links, withheld terms) and no file passes 1 MB. The rules are kept privately. Without them, on your machine or on a fork's pull request, only file sizes are checked, and a maintainer runs the rest before merging |
| entries | `python3 tools/check_entries.py --rivals` | every file in `contributing/papers`, `datasets`, `summaries` and `rivals` is complete, each DOI is the paper named, and each rival's checks hold |
| parts | `python3 tools/try_part.py --sheets`, `python3 checks/test_parts.py`, `python3 checks/test_discouragement_reach.py`, `python3 checks/test_claim_report.py`, `python3 checks/test_wire_check.py`, and `python3 tools/try_part.py <file>` on each part a pull request adds | the part sheets match the code; the tool refuses planted faults; the part plugs in, keeps its promises and changes nothing when it is off; the claim report says what the looks support and touches no run; the wire check tells made-up worlds with known answers apart |
| target reads | `python3 tools/check_targets_reads.py` | no script opens the target registry's first part on its own |
| fast tier | `python3 checks/fast_tier.py` | the release base is the reference's; outputs byte-identical to the reference (to 1e-9 across CPUs); every plant found; fast targets in band (checks/README.md) |
| state-estimator smoke | `python3 checks/estimator_smoke.py` | the current estimator (`checks/state-estimator.yaml`) reports its default, passes its self-test and reproduces its reference |
| mechanism registry | `cd model && python3 test_mechanisms_registry.py` | the provisional-rung rule holds (D0019) |
| plain names | `python3 checks/test_plain_names.py` and `python3 checks/test_plain_name_directions.py` | every constant, target, mechanism and known-answer test has a plain name and definition in `model/plain_names.yaml`, no held-out target has one, and each direction a definition states agrees with the code |
| identity tests | `python3 checks/test_<switch>_identity.py` | a switch at its default gives byte-identical output |
| pre-registration first | `python3 tools/check_prereg.py` | every result in `experiments/` was committed after its study's plan |
| band review | `python3 tools/check_band_review.py` | a pull request that edits a band, a target's band or role, a fast target, a plant or a reference carries the `band-review` label |
| held-out values | `python3 tools/check_sealed_values.py` | no file gains a held-out statistic's value: a name in `checks/sealed-keys.json` within 80 characters of a number, or holding a number in JSON or YAML, beyond the hits that predate the check (D0047). In a comment, any distance on the line and the comment lines directly above and below count, and only hits your change adds fail |
| held-out bands | `python3 tools/seal_bands.py --check` | no held-out band, target value or registry record that holds a number is stored here; they are read from a private file (D0068) |
| wiki references | `python3 tools/check_wiki_refs.py` | report-only for now: counts the sourced figures with and without a learning-wiki record |

### Rules that every contribution keeps

- **The evaluator's example reports stay as new as the simulator.** If your change moves what the default simulator gives, `python3 checks/test_examples_current.py` fails and says how to run them again.
- **No change to a model output without saying so.** A new mechanism sits behind a switch that is off by default and
  leaves the fast tier byte-identical. A change meant to move the reference says why, regenerates it in the same
  commit, and is a release-base change that waits for the monthly validation and a D-record.
- **Reviewing a new switch:** open the test that its entry in `model/constants-new.yaml` names as `off_test`, and see that it really compares two
  runs, one of them by the code before the switch. For an entry that holds an empty list, the test must run with a filled list while the switch it
  `needs` is off. No loader can check that.
- **No band, target or check edit without a band review**, linked from the pull request; once it is linked, the
  `band-review` label is added, by the author where GitHub lets them (D0040), else by a maintainer. From a fork you cannot
  add a label, so that check stays red until one does. A band edited to make a model pass is the failure this rule exists for.
- **The study rules.** Check the detection floor before reading any real number (plant a known effect in data shaped
  like the real data and confirm the instrument finds it). Check positivity before fitting ("unanswerable" is an
  answer; "null" is not the same answer). Controls are family-matched and deranged, and the size of what they control
  for. Permute the unit the treatment was assigned to. Where the statistic is a slope, each stratum gets its own.
  Every threshold is signed. Every coded construct names its coder and the reference it was checked against. Graded
  outcomes are noisy: state their reliability, and read a surprising relationship as a property of the measure
  before reading it as a finding.
- **Data never enters the repository.** Only aggregates are committed. Each corpus a script reads is recorded in
  `data/data-sources.json` (where it comes from, its license, how to fetch it) in the same commit that first reads it.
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
VERSIONING.md, the decision log in `decisions/` (each setting's reason, D0001 onwards), and the licenses are MIT for
code (`LICENSE`) and CC BY 4.0 for text, the component records and documentation included (`LICENSE-CC-BY-4.0`).
