"""The status page body: each process model's certainty level as V1's Table 2 prints it, as a ladder, by layer."""
import pathlib
HERE = pathlib.Path(__file__).parent
LEVELS = [  # (V1 rung, V1 name, plain name, plain meaning)
 ("C0", "stated", "Stated with a source", "The rule is written as an equation, and every part of it names published research."),
 ("C1", "specified", "Rivals named", "Its rival explanations, the simplest alternative, the result that would show it wrong, and the conditions its evidence covers are written down, and two independent reviews have been answered."),
 ("C2", "verified", "Code checked", "It runs behind an on-off switch, switching it off changes nothing else, and cases worked out by hand show the code does what the equation says."),
 ("C3", "calibrated", "Settings fitted by a stated rule", "Its settings were fitted by a rule written before looking, and it matches the findings it is judged on without pushing any other finding out of range."),
 ("C4", "discriminated", "Told apart from its rivals", "A pattern only it produces, or a test on public data, separates it from its rival explanations."),
 ("C5", "tested", "Passed a test on new data", "A prediction registered in advance passed on fresh simulations or on a public dataset it never saw."),
 ("C6", "robust", "Passed again on a second dataset", "The same test passed on a second dataset."),
]
R = {"none": 0, "C0": 1, "C1": 2, "C2": 3, "C3": 4}
NAME = {0: "Not yet stated", 1: "Stated with a source", 2: "Rivals named", 3: "Code checked", 4: "Settings fitted by a stated rule"}
V1 = {0: "none", 1: "stated", 2: "specified", 3: "verified", 4: "calibrated"}
# (id, plain name, layer, rung, rivals recorded, what the next level needs: V1 Table 2, in words)
PM = [
 ("coupling", "Coupling between knowledge components", "Knowledge", "C2", 9, "Settings fitted by a stated rule: its three settings are judgment, and no statistic on data already used separates coupling from a common cause."),
 ("memory-forgetting", "Forgetting", "Knowledge", "C1", 4, "Code checked: the specified form of the forgetting floor is not yet built."),
 ("spacing", "Spacing", "Knowledge", "C1", 2, "Code checked: a check of the spacing rule against a case worked out by hand, in the code's tests."),
 ("item-memory", "Memory for individual items", "Knowledge", "C1", 3, "Code checked: checks of how retrievable an item is, and of how its memory strengthens, against cases worked out by hand."),
 ("lesson-attachment", "Lessons attach to prior knowledge", "Knowledge", "C1", 2, "Code checked: checks of the lesson gain and of how it is kept, against cases worked out by hand."),
 ("chunking", "Chunking", "Knowledge", "C0", 2, "Rivals named: its specification did not pass the review by a second model family after three revisions."),
 ("transfer-span", "Transfer and noticing", "Knowledge", "C2", 3, "Settings fitted by a stated rule: seven settings are judgment, and its targets come from other ages and are read for direction only."),
 ("discrimination", "Telling similar problems apart", "Knowledge", "C1", 3, "Code checked: a check of the rule for confusing neighboring knowledge components against a case worked out by hand."),
 ("misconceptions", "Misconceptions and conceptual change", "Knowledge", "C1", 3, "Code checked: a check of the rule that changes a misconception against a case worked out by hand."),
 ("known-state", "Knowing, but for a slip", "Knowledge", "C1", 3, "Code checked: checks of the known state and the slip against cases worked out by hand."),
 ("response-and-within-task-learning", "Answering, and learning within an attempt", "Knowledge", "none", 3, "Stated with a source: a source for the logarithmic scale on which ability is read."),
 ("task-class-rich-tasks", "Rich tasks", "Knowledge", "C1", 3, "Code checked: a check of the rich-task score against a case worked out by hand."),
 ("summer-break", "The summer break", "Knowledge", "C0", 2, "Rivals named: a finding it was not tuned to; its only target is the one its settings were fitted to."),
 ("self-concept-comparison", "Self-concept by comparison", "Beliefs and value", "C1", 7, "Code checked: a check of the weekly update's resting point."),
 ("value-achievement", "Valuing mathematics", "Beliefs and value", "C2", 5, "Settings fitted by a stated rule: no setting of the form or its rivals met its targets in three rounds of fitting."),
 ("belonging-identity", "Belonging and identity", "Beliefs and value", "C1", 8, "Code checked: checks of belonging and the weekly updates against cases worked out by hand."),
 ("attribution-persistence", "Explaining success and failure, and persisting", "Beliefs and value", "C1", 5, "Code checked: checks of attribution and of quitting against cases worked out by hand."),
 ("effort-state", "Effort and the state that day", "State that day", "none", 7, "Stated with a source: sources for the state carried from day to day and for the episodes of engagement."),
 ("cognitive-load", "Working-memory load", "State that day", "C1", 4, "Code checked: a likely defect in the route a chunked task takes, and a check against a case worked out by hand."),
 ("age-development", "Growing up", "Traits, home and growth", "C1", 2, "Code checked: checks of capacity growth and puberty against cases worked out by hand; all 18 of its settings are judgment."),
 ("parental-help", "Help from parents with homework", "Traits, home and growth", "C2", 3, "Settings fitted by a stated rule: three settings are judgment, with no fitting rule stated."),
 ("goals-behaviour", "Achievement goals", "Action", "C1", 4, "Code checked: a check of the goal terms against a case worked out by hand."),
 ("help-seeking-gaming", "Asking for help, and gaming the system", "Action", "C2", 5, "Settings fitted by a stated rule: the size of gaming on hard items can only be fitted, and the other settings are judgment."),
 ("peer-help-networks", "Friends and help between peers", "Action", "C1", 5, "Code checked: checks of friendship and of the choice of helper against cases worked out by hand."),
 ("discussion-persuasion", "Discussion between partners", "Action", "C1", 2, "Code checked: a check of how partners switch answers against a case worked out by hand."),
 ("observation-measurement", "Observation and scoring", "Observation", "C2", 2, "Settings fitted by a stated rule: the spreads of items, learners and raters on the default path are judgment."),
 ("familiarity-recognition", "Recognizing a familiar answer", "Observation", "C1", 2, "Code checked: a check of recognition on multiple choice against a case worked out by hand."),
 ("option-elimination", "Eliminating options", "Observation", "C1", 3, "Code checked: a check of how a wrong option is picked against a case worked out by hand."),
 ("state-estimation", "Estimating what a learner knows (E3)", "Estimation", "C1", 5, "Code checked, inside the simulator: no target reads the estimate there. (Outside the simulator, the estimator has been tested on real tutor logs.)"),
]
assert len(PM) == 29
from collections import Counter
c = Counter(p[3] for p in PM)
assert c == {"C1": 19, "C2": 6, "C0": 2, "none": 2}, c

def ladder(r):
    cells = "".join(f'<span class="{"on" if i < r else ""}{" here" if i == r - 1 else ""}"></span>' for i in range(7))
    return f'<div class="ladder" aria-hidden="true">{cells}</div>'

key = '<div class="ladder-key" aria-hidden="true">' + "".join(f"<span>{l[2]}</span>" for l in LEVELS) + "</div>"
levels = "".join(f'<li><b>{i+1}.</b> <strong>{l[2]}</strong> <span class="muted small">(version 1 calls it {l[1]})</span><br>{l[3]}</li>'
                 for i, l in enumerate(LEVELS))
layers = []
for layer in ["Knowledge", "Beliefs and value", "State that day", "Traits, home and growth", "Action", "Observation", "Estimation"]:
    items = []
    for pid, name, ly, rung, riv, nxt in PM:
        if ly != layer:
            continue
        r = R[rung]
        items.append(f'''<div class="status-pm" id="s-{pid}">
  <h3><a href="theory.html#pm-{pid}">{name}</a></h3>
  {ladder(r)}
  <p><span class="lvl">Level {r} of 7: {NAME[r]}.</span> <span class="muted small">Rival explanations recorded: {riv}.</span></p>
  <p><span class="muted">To move up:</span> {nxt}</p>
</div>''')
    slug = layer.lower().replace(",", "").replace(" ", "-")
    layers.append(f'<section aria-labelledby="st-{slug}"><h3 id="st-{slug}" style="margin-top:32px">{layer}</h3>\n' + "\n".join(items) + "</section>")

HTML = f'''
<p class="kicker">Version 1 · November 2026</p>
<h1>How the model is maturing</h1>
<p class="lede">A new medicine passes through stages before anyone relies on it: an idea, laboratory checks, small
  trials, then large ones. Each part of LearnerSim climbs a similar ladder of checks. This page records where each of
  version 1's 29 [[process-model|process models]] stands, and what would move it up. Later versions will update it.</p>
<div class="note"><p>This is a record, not a scoreboard. A process model low on the ladder is not wrong; it has simply not
  been checked as far yet. The ladder says how much weight a result can bear.</p></div>

<section aria-labelledby="ladder">
<h2 id="ladder">The ladder</h2>
<p class="plain">Each level needs every level below it. The first two are about writing the idea down carefully; the
  third is about checking the computer code; the last four are about testing the idea against evidence.</p>
<ol class="levels">{levels}</ol>
<details class="depth tech"><summary><span class="tag">For researchers and engineers</span>The rungs as version 1 records
  them</summary><div class="inner">
<p>Version 1 calls the levels rungs: C0 stated, C1 specified, C2 verified, C3 calibrated, C4 discriminated, C5 tested,
  C6 robust, with "none" below C0. The registry's checker refuses a rung for which no evidence is recorded, for that
  rung or any below it; it does not check an entry's fields against the rung's definition. A rung judged against a
  target whose band is not yet settled is recorded as provisional. The rungs here are those of version 1's Table 2,
  for each process model as it runs inside the simulator. Each entry also records a coarser support tier for what its
  settings rest on; version 1 reads nothing from it, so it is not shown here.</p>
</div></details>
</section>

<section aria-labelledby="where">
<h2 id="where">Where version 1 stands</h2>
<ul class="tally">
  <li><b>2</b> not yet stated with a source for every part</li>
  <li><b>2</b> stated with a source</li>
  <li><b>19</b> with rival explanations named</li>
  <li><b>6</b> with their code checked</li>
  <li><b>0</b> with settings fitted on their own, or higher</li>
</ul>
<p class="plain">So most of the model is carefully written down, and some of its code has been checked, but none of its
  parts has yet been fitted or tested on its own. For most process models, the next step needs no new data, only a check
  of the code against a case worked out by hand, or a rule for fitting settings now set by judgment. The rest need data
  no available dataset provides, such as practice records of children aged 8 to 11 with belonging measured beside
  standing, or a summer break with dated tests before and after it.</p>
<details class="depth"><summary><span class="tag">More detail</span>Why the whole can be tested when its parts are
  not</summary><div class="inner">
<p>A part's level describes checks of that part alone. The model as a whole has still been compared with research
  findings and, for its estimator, with real tutoring records (see <a href="methods.html#results">the results</a>).
  Those whole-model results are more informative where the model never saw the findings while it was being tuned,
  and less where its settings were chosen to reproduce them.</p>
</div></details>
<p class="small muted" style="margin-top:20px">Each bar shows seven levels, filled up to the one reached; the ringed
  segment marks the current level. Names link to each process model's entry on the theory page.</p>
{key}
{"".join(layers)}
</section>

<section aria-labelledby="help">
<h2 id="help">Help move a part up</h2>
<p class="plain">Each next step above is a task someone can take on. The repository has a form for supplying the
  evidence for each level; <a href="take-part.html">take part</a> says how.</p>
</section>
'''


def status_html():
    return HTML
