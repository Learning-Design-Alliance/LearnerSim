# Rival rules

The model explains learning with small rules, called mechanisms. For most of them researchers have proposed another
rule that could be true instead: a **rival**. If you think a rule is wrong, the most useful thing you can give is the
rule you would put in its place, and what would tell the two apart.

No code? Use the
[Question a mechanism](https://github.com/Learning-Design-Alliance/LearnerSim/issues/new?template=propose-rival.yml)
form. Plain words are enough.

## Write it as one file

    python3 -m pip install -r model/requirements.txt -r checks/requirements-spec.txt     # once
    cp contributing/rivals/example_lasting_memory.py contributing/rivals/my_idea.py
    # change it into your rule
    python3 contributing/rivals/my_idea.py        # runs its checks and prints where the two rules part
    python3 tools/check_my_change.py

The file holds five things: the idea in plain words; where it comes from; `current`, the model's rule; `rival`, yours;
and the checks. **It changes nothing in the model**, so nobody has to agree with it before it can be added.

[`example_lasting_memory.py`](example_lasting_memory.py) is a finished file. Two of its checks belong in every rival:

- `test_current_is_the_model`: the rule you argue against is the one the model runs, not one from memory.
- `test_off_is_exactly_the_current_rule`: with your setting at `OFF`, your rule **is** the model's. Then the size of your
  setting says how much of your idea the data support, and none is a possible answer.

The others are **property tests**: things that must hold for every learner, such as "a chance is between 0 and 1" or
"waiting longer never helps". You state the property. A tool, Hypothesis, tries hundreds of inputs and shows you the
simplest one that breaks it.

To find the model's rule, look the mechanism up on the [theory page](https://sim.learningdesignalliance.org/theory.html),
then search `model/world.py` for the function that `model/plain_names.yaml` names under `code`.

**Want to see what your rule does to simulated learners?** Eight of the model's parts can be swapped while it runs, with no change to any
file: [contributing/parts/](../parts/README.md).

## Into the simulator

A maintainer does this part from your file and names you in the change. To do it yourself, add these in one pull
request. `check_my_change.py` tells you which one is missing.

| file | what to add |
|---|---|
| `model/world.py` | A setting with your rule's off value, such as `ITEM_LASTING = 0.0`, and the rule behind `if ITEM_LASTING:`. **Add lines; do not edit the lines already there**, since proofs and records point at them. Draw random numbers from a stream of your own (`np.random.default_rng([seed, <a new number>])`), so that nobody else's move. |
| `model/constants-new.yaml` | An entry for the setting, which must be off by default. Its first lines show one. `NONE` is an honest source. |
| `model/plain_names.yaml` | A plain name and a sentence for it. |
| `model/mechanism_map.yaml` | Under `constants`, the mechanism that owns it; for a new function, a line under `functions`. Then `python3 model/mechanism_map.py --refresh`. |
| `checks/test_<your_rule>.py` | Your property tests, now on the simulator's own function. `checks/test_quit_after_success.py` is a short one to copy. |

Then rebuild the pages that show the records:

    python3 tools/build_explorer.py && python3 tools/site/build.py --offline && python3 model/release/component_appendix.py

**Off by default is the one firm rule.** With your setting off, the model must give the same numbers as before, to the
last digit, and the check compares them. A rival becomes the default only when it does better than the present rule on
data that no contributor has seen.

## The mechanisms

Use the name on the left in your file's `mechanism` line.

| name in the files | in plain words |
|---|---|
| `coupling` | Skills help each other grow |
| `lesson-attachment` | Lessons connect to earlier knowledge |
| `memory-forgetting` | Forgetting unused skills |
| `spacing` | Spreading practice out |
| `summer-break` | The summer break from school |
| `item-memory` | Remembering particular questions |
| `cognitive-load` | Limits of working memory |
| `chunking` | Several steps become one |
| `discrimination` | Telling similar problems apart |
| `task-class-rich-tasks` | Big open-ended tasks |
| `transfer-span` | Using a skill in new settings |
| `misconceptions` | Common wrong ideas |
| `familiarity-recognition` | Recognizing an answer |
| `known-state` | Knowing something for sure |
| `observation-measurement` | What a test score shows |
| `option-elimination` | Ruling out wrong options |
| `response-and-within-task-learning` | Answering, and learning from it |
| `self-concept-comparison` | Judging ability by comparison |
| `value-achievement` | Success makes a subject matter |
| `effort-state` | Effort from day to day |
| `goals-behaviour` | Goals shape how learners work |
| `attribution-persistence` | Explaining mistakes and carrying on |
| `help-seeking-gaming` | Asking for hints and gaming |
| `peer-help-networks` | Help between classmates |
| `belonging-identity` | Belonging and seeing it as yours |
| `discussion-persuasion` | Settling a disagreement in pairs |
| `parental-help` | Help with homework at home |
| `age-development` | Growing older |
| `carry-over` | Past conditions still matter |
| `attendance` | Missing school days |
| `state-estimation` | Working out what learners know |
