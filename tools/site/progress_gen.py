"""The Progress page body (progress.html): where each part of LearnerSim stands now, beside version 1.2.0.

Three kinds of input, each dated on the page:
- LearnerSim's own registries, read at build time: process models (model/mechanisms.yaml), targets
  (model/target_registry.py --ladder), settings (model/constants.yaml) and test flights (model/flight.yaml).
- progress_data.json: counts from the programme's search, studies and records, exported by the programme with every
  private path, record id and sealed value stripped, and name-checked before it is copied here. Replace the whole
  file; never edit a number in it by hand.
- issues.json: the open issues by label, fetched by build.py with the GitHub REST API (see build.py).

Version 1.2.0's column is fixed: PM below is the process-model registry as released with 1.2.0 (the rungs and rivals
of the release's component appendix; version 1.0.0's Table 2 before it). A process model whose level now differs from
it needs its "to move up" text rewritten in NEXT_NOW, or the build stops.
"""
import collections, json, pathlib, re, subprocess, sys
import yaml

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
DATA = json.loads((HERE / "progress_data.json").read_text())
FIG = DATA["figures"]
ISSUES = json.loads((HERE / "issues.json").read_text())

LEVELS = [  # (V1 rung, V1 name, plain name, plain meaning)
 ("C0", "stated", "Stated with a source", "The rule is written as an equation, and every part of it names published research."),
 ("C1", "specified", "Rivals named", "Its rival explanations, the simplest alternative, the result that would show it wrong, and the conditions its evidence covers are written down, and two independent reviews have been answered."),
 ("C2", "verified", "Code checked", "It runs behind an on-off switch, switching it off changes nothing else, and cases worked out by hand show the code does what the equation says."),
 ("C3", "calibrated", "Settings fitted by a stated rule", "Its settings were fitted by a rule written before looking, and it matches the findings it is judged on without pushing any other finding out of range."),
 ("C4", "discriminated", "Told apart from its rivals", "A pattern only it produces, or a test on public data, separates it from its rival explanations."),
 ("C5", "tested", "Passed a test on new data", "A prediction registered in advance passed on fresh simulations or on a public dataset it never saw."),
 ("C6", "robust", "Passed again on a second dataset", "The same test passed on a second dataset."),
]
# the target registry as released with 1.2.0: fixed, whatever the registry holds now
V120_TARGETS = {"total": 161, "tuned": 51, "held": 45, "diag": 65}
R = {"none": 0, "C0": 1, "C1": 2, "C2": 3, "C3": 4, "C4": 5, "C5": 6, "C6": 7}
NAME = {0: "Not yet stated", **{i + 1: l[2] for i, l in enumerate(LEVELS)}}
# (id, plain name, layer, rung at 1.2.0, rivals recorded at 1.2.0, what the next level needs, in words)
PM = [
 ("coupling", "Coupling between knowledge components", "Knowledge", "C2", 9, "Settings fitted by a stated rule: its three settings are judgment, and no statistic on data already used separates coupling from a common cause."),
 ("memory-forgetting", "Forgetting", "Knowledge", "C1", 4, "Code checked: the specified form of the forgetting floor is not yet built."),
 ("spacing", "Spacing", "Knowledge", "C2", 2, "Fit the size of the gain from a spaced success and the cost of a failure by a rule written before "
                                              "looking, on data already spent, or find a source for their sizes."),
 ("item-memory", "Memory for individual items", "Knowledge", "C1", 3, "Code checked: checks of how retrievable an item is, and of how its memory strengthens, against cases worked out by hand."),
 ("lesson-attachment", "Lessons attach to prior knowledge", "Knowledge", "C1", 2, "Code checked: checks of the lesson gain and of how it is kept, against cases worked out by hand."),
 ("chunking", "Chunking", "Knowledge", "C0", 2, "Rivals named: its specification did not pass the review by a second model family after three revisions."),
 ("transfer-span", "Transfer and noticing", "Knowledge", "C2", 3, "Settings fitted by a stated rule: seven settings are judgment, and its targets come from other ages and are read for direction only."),
 ("discrimination", "Telling similar problems apart", "Knowledge", "C1", 3, "Code checked: a check of the rule for confusing neighboring knowledge components against a case worked out by hand."),
 ("misconceptions", "Misconceptions and conceptual change", "Knowledge", "C1", 3, "Code checked: a check of the rule that changes a misconception against a case worked out by hand."),
 ("known-state", "Knowing, but for a slip", "Knowledge", "C1", 3, "Code checked: checks of the known state and the slip against cases worked out by hand. The checks were added on 3 December 2026; the level moves once they are reviewed."),
 ("response-and-within-task-learning", "Answering, and learning within an attempt", "Knowledge", "C0", 4, "Write the result that would count against it: a gain per attempt outside the "
                                                                                                      "sourced range, or failed answers teaching more than successes."),
 ("task-class-rich-tasks", "Rich tasks", "Knowledge", "C1", 3, "Code checked: a check of the rich-task score against a case worked out by hand."),
 ("summer-break", "The summer break", "Knowledge", "C0", 2, "Rivals named: a finding it was not tuned to; its only target is the one its settings were fitted to."),
 ("self-concept-comparison", "Self-concept by comparison", "Beliefs and value", "C1", 7, "Code checked: a check of the weekly update's resting point."),
 ("value-achievement", "Valuing mathematics", "Beliefs and value", "C2", 5, "Settings fitted by a stated rule: no setting of the form or its rivals met its targets in three rounds of fitting."),
 ("belonging-identity", "Belonging and identity", "Beliefs and value", "C1", 8, "Code checked: checks of belonging and the weekly updates against cases worked out by hand."),
 ("attribution-persistence", "Explaining success and failure, and persisting", "Beliefs and value", "C1", 5, "Code checked: checks of attribution and of quitting against cases worked out by hand."),
 ("effort-state", "Effort and the state that day", "State that day", "C0", 8, "Write the result that would count against it, such as a share of effort's variation between "
                                                                                 "lessons outside the sourced 17% to 41%, and read the sources not yet read."),
 ("cognitive-load", "Working-memory load", "State that day", "C1", 4, "Code checked: a likely defect in the route a chunked task takes, and a check against a case worked out by hand."),
 ("age-development", "Growing up", "Traits, home and growth", "C1", 2, "Code checked: checks of capacity growth and puberty against cases worked out by hand; all 18 of its settings are judgment."),
 ("parental-help", "Help from parents with homework", "Traits, home and growth", "C2", 3, "Settings fitted by a stated rule: three settings are judgment, with no fitting rule stated."),
 ("goals-behaviour", "Achievement goals", "Action", "C1", 4, "Code checked: a check of the goal terms against a case worked out by hand."),
 ("help-seeking-gaming", "Asking for help, and gaming the system", "Action", "C2", 5, "Settings fitted by a stated rule: the size of gaming on hard items can only be fitted, and the other settings are judgment."),
 ("peer-help-networks", "Friends and help between peers", "Action", "C1", 5, "Code checked: checks of friendship and of the choice of helper against cases worked out by hand."),
 ("discussion-persuasion", "Discussion between partners", "Action", "C1", 2, "Code checked: a check of how partners switch answers against a case worked out by hand."),
 ("observation-measurement", "Observation and scoring", "Observation", "C2", 2, "Settings fitted by a stated rule: the spreads of items, learners and raters on the default path are judgment."),
 ("familiarity-recognition", "Recognizing a familiar answer", "Observation", "C2", 2, "Fit how fast familiarity grows and fades by a rule written before looking, on data "
                                                                                       "already spent."),
 ("option-elimination", "Eliminating options", "Observation", "C1", 3, "Code checked: a check of how a wrong option is picked against a case worked out by hand."),
 ("state-estimation", "Estimating what a learner knows (E3)", "Estimation", "C1", 5, "Code checked, inside the simulator: no target reads the estimate there. (Outside the simulator, the estimator has been tested on real tutor logs.)"),
]
assert len(PM) == 29
assert collections.Counter(p[3] for p in PM) == {"C1": 17, "C2": 8, "C0": 4}
# Registry entries beyond version 1.2.0's 29 (switches off by default): plain name and what the next level needs.
NEW = {
 "carry-over": ("Carry-over of learning conditions", "Sources for its settings, and a decision on which events change a learner's learning conditions."),
 "attendance": ("Attendance", "A check of what one missed day costs; absence concentrated in some learners, and classmates' absences, are not yet modelled."),
}
NEXT_NOW = {   # id -> plain "to move up" text, for a process model whose level differs from 1.2.0
 "item-memory": "Settings fitted by a stated rule: its fast memory lasts longer than tutoring records suggest, and no fitting rule is stated. Checked for skill questions only: for facts, switching it off removes the short boost, not recall.",
 "lesson-attachment": "Settings fitted by a stated rule: five of its seven settings are judgment, and no statistic yet measures a lesson that shows how the topic fits together.",
 "known-state": "Settings fitted by a stated rule: first a decision on whether knowing a skill should be read against a limit that moves when linked skills improve.",
 "attribution-persistence": "Settings fitted by a stated rule: how fast helplessness grows and fades has no source for its size.",
 "cognitive-load": "Settings fitted by a stated rule: the cost of overload has no source for its size, and one route a chunked task takes is still to be ruled a defect or a choice.",
 "peer-help-networks": "Settings fitted by a stated rule: too many learners end up isolated because they ask classmates too rarely, and the two fixes tried make the stronger learners ask too much.",
 "goals-behaviour": "Settings fitted by a stated rule: how strongly goals act was fitted to one result, and that result needs a correction for age.",
 "belonging-identity": "Settings fitted by a stated rule: how much teachers, classmates and results each move belonging has no source for its size.",
 "discrimination": "Settings fitted by a stated rule: how fast learners come to tell similar problems apart has no stated fitting rule.",
 "self-concept-comparison": "Settings fitted by a stated rule: the comparison between subjects was fitted to results that are now only reported, and no test-based result at age 10 is registered.",
 "task-class-rich-tasks": "Settings fitted by a stated rule: how much setting, task type and a wrong turn matter is still judgment.",
 "age-development": "Settings fitted by a stated rule: most of its settings are judgment, and no result it is compared with depends on it.",
 "discussion-persuasion": "Settings fitted by a stated rule: all of its settings are judgment.",
 "summer-break": "A check against cases worked out by hand, and an off switch shown to leave nothing of the break behind.",
 "option-elimination": "Settings fitted by a stated rule: it has no setting of its own, and the one finding it is judged on is not met.",
}
NOTE_NOW = {   # id -> a step taken since 1.2.0 that has not yet moved the level
}
LAYERS = ["Knowledge", "Beliefs and value", "State that day", "Traits, home and growth", "Action", "Observation",
          "Estimation", "Off by default"]


def n(x):
    return f"{x:,}"


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(head, rows, num=(), caption=""):
    cls = lambda i: ' class="num"' if i in num else ""
    th = "".join(f'<th scope="col"{cls(i)}>{h}</th>' for i, h in enumerate(head))
    body = "".join("<tr>" + "".join(f"<td{cls(i)}>{c}</td>" for i, c in enumerate(r)) + "</tr>" for r in rows)
    cap = f"<caption><span>{caption}</span></caption>" if caption else ""
    return f'<div class="tablewrap" tabindex="0"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def meters(rows, total, alt=False):
    """rows: (label, value, note). One bar per row, filled to value/total."""
    out = []
    for label, v, note in rows:
        w = 0 if not total else 100 * v / total
        c = ' class="alt"' if alt else ""
        out.append(f'<span class="m-label">{label}</span><span class="bar" aria-hidden="true"><i{c} '
                   f'style="width:{w:.1f}%"></i></span><span class="m-val">{note}</span>')
    return '<div class="meter">' + "".join(out) + "</div>"


def ladder(r):
    cells = "".join(f'<span class="{"on" if i < r else ""}{" here" if i == r - 1 else ""}"></span>' for i in range(7))
    return f'<div class="ladder" aria-hidden="true">{cells}</div>'


# ------------------------------------------------------------------ LearnerSim's own registries, read now
def process_models():
    ms = {m["id"]: m for m in yaml.safe_load((ROOT / "model/mechanisms.yaml").read_text())["mechanisms"]}
    rows = []
    for pid, name, layer, rung, riv, nxt in PM:
        m = ms.get(pid)
        if m is None:
            sys.exit(f"progress_gen: {pid} is in 1.2.0's registry but not in model/mechanisms.yaml")
        now = m["certainty"]["rung"]
        if now != rung and pid not in NEXT_NOW:
            sys.exit(f"progress_gen: {pid} moved from {rung} to {now}; write its next step in NEXT_NOW")
        rows.append(dict(id=pid, name=name, layer=layer, r100=R[rung], rnow=R[now], riv100=riv,
                         rivnow=len(m.get("rivals") or []), next=NEXT_NOW.get(pid, nxt), note=NOTE_NOW.get(pid)))
    for pid, m in ms.items():
        if pid in {p[0] for p in PM}:
            continue
        if pid not in NEW:
            sys.exit(f"progress_gen: {pid} is new in model/mechanisms.yaml; add its plain name and next step to NEW")
        rows.append(dict(id=pid, name=NEW[pid][0], layer="Off by default", r100=None, rnow=R[m["certainty"]["rung"]],
                         riv100=None, rivnow=len(m.get("rivals") or []), next=NEW[pid][1], note=None))
    return rows


def targets():
    out = subprocess.run([sys.executable, "-B", "target_registry.py", "--ladder"], cwd=ROOT / "model",
                         capture_output=True, text=True, check=True).stdout
    reach = [(m.group(1), int(m.group(2)), int(m.group(3)))
             for m in re.finditer(r"^\s+(T\d) [a-z ]+?\s+(\d+) reach it\s+\((\d+) held-out\)", out, re.M)]
    total = int(re.search(r"(\d+) targets; each rung", out).group(1))
    fm = re.search(r"of the (\d+) at T4, (\d+) firm and (\d+) soft", out)
    gaps = [(k, int(v)) for k, v in re.findall(r"(\w+) (\d+)", out.split("needs all of")[1].split(":", 1)[1].split("\n")[0])]
    assert [r[0] for r in reach] == ["T0", "T1", "T2", "T3", "T4"], reach
    return dict(total=total, reach=reach, firm=int(fm.group(2)), soft=int(fm.group(3)), gaps=gaps)


def target_roles():
    """How many targets hold each role now: the same registry, and so the same counts, as the explorer's target list."""
    sys.path.insert(0, str(ROOT / "model"))
    import targets_files
    return collections.Counter(t.get("role") for t in targets_files.load(ROOT / "model")["entries"])


def settings():
    cs = yaml.safe_load((ROOT / "model/constants.yaml").read_text())["entries"]
    role = collections.Counter(e["role"] for e in cs)
    jk = collections.Counter((e.get("range") or {}).get("kind") for e in cs if e["role"] == "judgement")
    outside = sum("value-outside-sourced-range" in (e.get("flags") or []) for e in cs)
    return dict(total=len(cs), role=role, jk=jk, outside=outside, ranged=sum(1 for e in cs if e.get("range")))


V1_SETTINGS = {"total": 624, "sourced": 43, "fitted": 70, "judgement": 310, "structural": 201}  # 1.2.0, by role


def since_v1(st):
    """A sentence comparing the settings now with 1.2.0's, by role."""
    if st["total"] == V1_SETTINGS["total"] and all(st["role"][k] == v for k, v in V1_SETTINGS.items() if k != "total"):
        return f"These are the same {n(st['total'])} as at 1.2.0, with the same roles."
    moved = [f'{st["role"][k] - v:+d} {k.replace("judgement", "judgment")}' for k, v in V1_SETTINGS.items()
             if k != "total" and st["role"][k] != v]
    return (f"At 1.2.0 there were {n(V1_SETTINGS['total'])}; the change since, by role, is " + ", ".join(moved) +
            ", nearly all for switches that are off by default.")


def outside_range(k):
    """How many settings' values lie outside their researched range, in words that agree with the number."""
    if k == 0:
        return "No setting has a current value outside the range the research now supports. None is changed between validations"
    if k == 1:
        return "One setting has a current value outside the range the research now supports. Its value has not been changed"
    return f"{n(k)} settings have a current value outside the range the research now supports. Their values have not been changed"


def flights():
    fs = yaml.safe_load((ROOT / "model/flight.yaml").read_text())["flights"]
    return [(f["name"], f["status"], f.get("horizon", "")) for f in fs]


# ------------------------------------------------------------------ the page
TERM_NAMES = {"population_age": "the population and its ages", "unit": "the unit measured", "instrument": "the instrument",
              "reliability": "how reliable the measure is", "timing_lag": "the timing and the lag between measures",
              "contrast": "what is compared with what", "controls": "what was controlled for",
              "estimator": "the estimator", "observed_or_latent": "whether the score is observed or latent"}
TARGET_RUNGS = {
 "T0": ("Sourced", "its source is recorded: the citation, the table, and how fully it was read"),
 "T1": ("What it measures is written down", "all nine parts of what the study measured are established (who and at what ages, the unit, the instrument, its reliability, the timing, what is compared, the controls, the estimator, and whether the score is observed or latent)"),
 "T2": ("Graded", "two graders who had seen no model output graded each part of the finding from the source alone"),
 "T3": ("Mapped", "the simulator computes the same thing as the study, part by part, or each difference is converted or declared"),
 "T4": ("Tells process models apart", "switching some process models off moves it and switching others off does not, so it can tell them apart"),
}
FLIGHT_STATUS = {"flown-passed": "flown, passed", "planned": "planned", "flown-failed": "flown, failed"}
ISSUE_KINDS = [  # (label, plain name); an issue counts under the first of its labels in this order
 ("kind:unsourced-constant", "a setting that needs a source"),
 ("kind:target-fingerprint", "a target that no process model singles out yet"),
 ("kind:target-estimand", "a target whose measure is not fully written down"),
 ("kind:target-age", "a target at other ages than the simulator's"),
 ("kind:target", "another target task"),
 ("kind:rival", "a rival explanation not yet scored"),
 ("kind:mechanism-rung", "a process model's next level"),
 ("kind:experiment", "a proposed experiment"),
 ("kind:source", "another source to find"),
]


def issue_counts():
    by, none = collections.Counter(), 0
    for _, labels in ISSUES["issues"]:
        for lab, name in ISSUE_KINDS:
            if lab in labels:
                by[lab] += 1
                break
        else:
            none += 1
    return by, none


def section_glance(pm, tg, st):
    w3 = FIG["w3_trust"]["value"]
    ds = FIG["datasets"]["value"]["counts"]
    up = sum(1 for p in pm if p["rnow"] >= 3)
    return f'''
<section aria-labelledby="glance">
<h2 id="glance">At a glance</h2>
<ul class="results">
  <li><span class="big">{up} of {len(pm)}</span><span class="what">process models with their code checked or higher
    (<a href="#process-models">the ladder</a>). None yet has its settings fitted on its own.</span></li>
  <li><span class="big">{tg["reach"][4][1]} of {tg["total"]}</span><span class="what">targets that can tell process models
    apart; {tg["reach"][1][1]} have what they measure fully written down (<a href="#targets">targets</a>).</span></li>
  <li><span class="big">{n(st["role"]["judgement"])} of {n(st["total"])}</span><span class="what">settings still set by
    judgment; {n(st["ranged"])} now carry a range from the research or a stated judgment (<a href="#settings">settings</a>).</span></li>
  <li><span class="big">{w3["trusted"]} of {w3["rows"]}</span><span class="what">emulators trusted in the third search
    wave (<a href="#search">the search</a>).</span></li>
  <li><span class="big">{n(FIG["rivals_modelled"]["value"]["rivals"])}</span><span class="what">rival explanations written
    down, {FIG["rivals_in_search"]["value"]["categorical_inputs"]} of them in the search (<a href="#rivals">rivals</a>).</span></li>
  <li><span class="big">{ds["used"]}</span><span class="what">datasets used to date for the model and its
    tests, and {ds["held out"]} held out for later tests (<a href="#datasets">datasets</a>).</span></li>
</ul>
</section>'''


def section_pm(pm):
    c100 = collections.Counter(p["r100"] for p in pm if p["r100"] is not None)
    cnow = collections.Counter(p["rnow"] for p in pm)
    tl = "".join(f'<tr><td>{i}. {NAME[i]}</td><td class="num">{c100.get(i, 0)}</td><td class="num">{cnow.get(i, 0)}</td></tr>'
                 for i in range(8))
    moved = [p for p in pm if p["r100"] is not None and p["r100"] != p["rnow"]]
    moved_txt = ("No process model has changed level since 1.2.0." if not moved else
                 "Changed level since 1.2.0: " + ", ".join(f'{p["name"]} ({NAME[p["r100"]].lower()} to {NAME[p["rnow"]].lower()})' for p in moved) + ".")
    levels = "".join(f'<li><b>{i+1}.</b> <strong>{l[2]}</strong> <span class="muted small">(the repository calls it {l[1]})</span><br>{l[3]}</li>'
                     for i, l in enumerate(LEVELS))
    key = '<div class="ladder-key" aria-hidden="true">' + "".join(f"<span>{l[2]}</span>" for l in LEVELS) + "</div>"
    layers = []
    for layer in LAYERS:
        items = []
        for p in pm:
            if p["layer"] != layer:
                continue
            r = p["rnow"]
            h = (f'<a href="theory.html#pm-{p["id"]}">{p["name"]}</a>' if p["r100"] is not None else p["name"])
            was = ("" if p["r100"] is None else
                   f' <span class="muted small">At 1.2.0: level {p["r100"]}; rival explanations recorded then: {p["riv100"]}.</span>')
            note = f'<p class="small">{p["note"]}</p>' if p["note"] else ""
            items.append(f'''<div class="status-pm" id="s-{p["id"]}">
  <h3>{h}</h3>
  {ladder(r)}
  <p><span class="lvl">Level {r} of 7: {NAME[r]}.</span> <span class="muted small">Rival explanations recorded: {p["rivnow"]}.</span>{was}</p>
  <p><span class="muted">To move up:</span> {p["next"]}</p>{note}
</div>''')
        slug = layer.lower().replace(",", "").replace(" ", "-")
        extra = ('<p class="small muted">In the registry beside version 1.2.0\'s 29, as switches that are off unless a study turns them on; '
                 'they have no entry on the theory page yet.</p>' if layer == "Off by default" else "")
        layers.append(f'<section aria-labelledby="st-{slug}"><h3 id="st-{slug}" style="margin-top:32px">{layer}</h3>\n{extra}'
                      + "\n".join(items) + "</section>")
    return f'''
<section aria-labelledby="process-models">
<h2 id="process-models">Process models: the ladder of checks</h2>
<p class="plain">A new medicine passes through stages before anyone relies on it: an idea, laboratory checks, small
  trials, then large ones. Each [[process-model|process model]] in LearnerSim climbs a similar ladder. Each level needs
  every level below it. The first two are about writing the idea down carefully; the third is about checking the
  computer code; the last four are about testing the idea against evidence.</p>
<div class="note"><p>This is a record, not a scoreboard. A process model low on the ladder is not wrong; it has simply not
  been checked as far yet. The ladder says how much weight a result can bear.</p></div>
<ol class="levels">{levels}</ol>
{table(["Level", "1.2.0", "Now"], [], num=(1, 2)).replace("<tbody></tbody>", "<tbody>" + tl + "</tbody>")}
<p class="plain">{moved_txt} Most of the model is carefully written down, and some of its code has been checked, but
  none of its parts has yet been fitted or tested on its own. For most process models the next step needs no new data,
  only a check of the code against a case worked out by hand, or a rule for fitting settings now set by judgment. The
  rest need data no available dataset provides (see <a href="#future">what is needed next</a>).</p>
<details class="depth"><summary><span class="tag">More detail</span>Why the whole can be tested when its parts are
  not</summary><div class="inner">
<p>A part's level describes checks of that part alone. The model as a whole has still been compared with research
  findings and, for its estimator, with real tutoring records (see <a href="methods.html#results">the results</a>).
  Those whole-model results are more informative where the model never saw the findings while it was being tuned,
  and less where its settings were chosen to reproduce them.</p>
</div></details>
<details class="depth tech"><summary><span class="tag">For researchers and engineers</span>The rungs as the registry
  records them</summary><div class="inner">
<p>The repository calls the levels rungs: C0 stated, C1 specified, C2 verified, C3 calibrated, C4 discriminated, C5 tested,
  C6 robust, with "none" below C0. The registry's checker refuses a rung for which no evidence is recorded, for that
  rung or any below it; it does not check an entry's fields against the rung's definition. A rung judged against a
  target whose band is not yet settled is recorded as provisional. The 1.2.0 column is the registry as released
  with version 1.2.0, for that version's 29 process models; the "now"
  column is read from <code>model/mechanisms.yaml</code> when this page is built, at the integrated level (each
  process model as it runs inside the simulator).</p>
</div></details>
<p class="small muted" style="margin-top:20px">Each bar shows seven levels, filled up to the one reached now; the ringed
  segment marks the current level. Names link to each process model's entry on the theory page.</p>
{key}
{"".join(layers)}
</section>'''


def section_targets(tg):
    tot = tg["total"]
    rows = [(f'{k} {TARGET_RUNGS[k][0]}', a, f'{a} of {tot} <span class="muted small">({h} held out)</span>')
            for k, a, h in tg["reach"]]
    rung_def = "".join(f'<li><b>{k}</b> <strong>{v[0]}</strong>: {v[1]}.</li>' for k, v in TARGET_RUNGS.items())
    gaps = ", ".join(f"{TERM_NAMES.get(k, k)} ({v})" for k, v in tg["gaps"])
    return f'''
<section aria-labelledby="targets">
<h2 id="targets">Targets: the findings the model is judged against</h2>
<p class="plain">A [[target|target]] is a finding the simulator must reproduce, most of them published and some computed by the
  programme from public datasets, with a range of acceptable values taken from its source before anyone looks at the model's answer. Targets climb their own ladder, from
  "sourced" to "can tell process models apart". Each rung needs the ones before it.</p>
<ol class="levels">{rung_def}</ol>
{meters(rows, tot)}
<p class="plain">Of the {tg["reach"][4][1]} targets that can tell process models apart, {tg["firm"]} rests on evidence graded
  firm and {tg["soft"]} on evidence graded soft. A soft grade is carried as added uncertainty, not used to exclude the target.
  Only held-out targets can test the model; tuned ones have been used to set its settings.</p>
<details class="depth"><summary><span class="tag">More detail</span>What still stops targets reaching the second
  rung</summary><div class="inner">
<p>A target reaches "what it measures is written down" only when all nine parts are established. The parts still missing,
  with the number of targets missing each: {gaps}.</p>
<p>Age is not a rung: the simulator can be run at a study's own ages, so a finding from older learners is read at their
  ages rather than excluded. The registry pinned with version 1.2.0 holds {V120_TARGETS["total"]} targets: {V120_TARGETS["tuned"]} tuned, {V120_TARGETS["held"]} held out and {V120_TARGETS["diag"]}
  diagnostic (<a href="methods.html#targets">the methods page</a> has the 1.2.0 account).</p>
</div></details>
</section>'''


def section_settings(st):
    r, jk = st["role"], st["jk"]
    rows = [("Sourced: a published value", r["sourced"], f'{r["sourced"]}'),
            ("Fitted to findings", r["fitted"], f'{r["fitted"]}'),
            ("Judgment, with a range from the research", jk.get("sourced", 0), f'{jk.get("sourced", 0)}'),
            ("Judgment, with a range from related research", jk.get("analogue", 0), f'{jk.get("analogue", 0)}'),
            ("Judgment, with a range set by judgment", jk.get("judgement", 0), f'{jk.get("judgement", 0)}'),
            ("Judgment, no range recorded yet", jk.get(None, 0), f'{jk.get(None, 0)}'),
            ("Structural: fixes the model's form or units", r["structural"], f'{r["structural"]}')]
    ex = FIG["constants_sourcing_examined"]["value"]
    wl = FIG["constants_sourcing_worklist"]["value"]
    v = ex["by_verdict"]
    return f'''
<section aria-labelledby="settings">
<h2 id="settings">Settings: what the numbers rest on</h2>
<p class="plain">Every [[setting|setting]] of the simulator has one of four roles: sourced (a published value), fitted (set
  so the model matches findings), judgment (the modelers' best estimate), or structural (it fixes the model's form or
  units, such as a count of knowledge components). The simulator has {n(st["total"])} settings: {r["sourced"]} sourced,
  {r["fitted"]} fitted, {r["judgement"]} judgment and {r["structural"]} structural. {since_v1(st)} About half rest on
  judgment.</p>
<p class="plain">What has changed is what the judgment settings are checked against. A search of the research for each
  one records a plausible range, and where it found none, says so.</p>
{meters(rows, st["total"], alt=True)}
<p class="plain">{outside_range(st["outside"])}: a change to a setting moves the model's results, so it waits for the next monthly validation.</p>
<details class="depth"><summary><span class="tag">More detail</span>The search of the research for each
  setting</summary><div class="inner">
<p>{ex["constants"]} of the {wl["worklist"]} settings on the worklist ({pct(wl["share"])}) have been examined so far. For
  {v.get("no source found", 0)} no source was found. Of the rest, the research confirmed the range for {v.get("confirms", 0)},
  shifted it for {v.get("shifts", 0) + v.get("narrows and shifts", 0)}, widened it for {v.get("widens", 0)}, narrowed it for
  {v.get("narrows", 0)} and contradicted it for {v.get("contradicts", 0)}; for {v.get("rival", 0)} it suggested a rival
  form instead of a value.</p>
</div></details>
</section>'''


def section_search():
    t = [FIG[k]["value"] for k in ("w1_trust", "w2_trust", "w3_trust")]
    trows = [(f"Wave {i+1}", f'{x["rows"]}', f'{x["trusted"]}', f'{x["heldout_r2_median"]:.2f}',
              f'{x["heldout_r2_median_trusted"]:.2f}', pct(x["coverage95_median"]))
             for i, x in enumerate(t)]
    rd = FIG["region_by_wave"]["value"]
    plain_reading = [("wave 1 ", "Wave 1"), ("wave 2 as read", "Wave 2, as first read"),
                     ("wave 2 re-read", "Wave 2, read again under the fitting rule"), ("wave 3 ", "Wave 3"),
                     ("wave 4 projection A-G2", "Wave 4 as designed, projected: wave-4 bands, one target group left out"),
                     ("wave 4 projection A ", "Wave 4 as designed, projected: wave-4 bands"),
                     ("wave 4 projection B0", "Wave 4 as designed, projected: wave-4 ranges, before narrowing"),
                     ("wave 4 projection B ", "Wave 4 as designed, projected: wave-4 ranges, narrowed")]

    def label(r):
        for k, v in plain_reading:
            if r.startswith(k):
                return v
        sys.exit(f"progress_gen: no plain label for the reading {r!r}")
    rrows = [(label(x["reading"]), pct(x["share"], 1) if isinstance(x["share"], (int, float))
              else "not computed: a share of a narrowed space, not of the whole")
             for x in rd]
    sv = FIG["region_seen_inputs"]["value"]
    w3 = FIG["w3_region"]["value"]
    w4 = FIG["w4_heldout_rows_trust"]["value"]
    tr = FIG["training_r2"]["not_computed"]
    wu = FIG["wave_units"]["value"]
    return f'''
<section aria-labelledby="search">
<h2 id="search">The search for settings</h2>
<p class="plain">To learn which settings are consistent with the research, the programme runs the simulator many
  times with its uncertain settings varied together, then trains a fast stand-in for each finding, called an
  <strong>emulator</strong>, that predicts what the simulator would produce at any combination of settings. An emulator
  is trusted only if it predicts runs it was not trained on well enough. The search runs in waves: each wave adds runs
  where the previous one left the most doubt. This page reports waves 1 to 3, which ran on version 1.0.0's model. Later
  waves have run since; their results are not yet published.</p>
{table(["Wave", "Findings with an emulator", "Trusted", "Median accuracy (R²), all", "Median, trusted", "Median coverage"],
       trows, num=(1, 2, 3, 4, 5),
       caption="Accuracy is measured on runs the emulator was not trained on. Trusted means accuracy (R²) of at least 0.70 and at least 85% of those runs inside the emulator's 95% interval. Accuracy on the emulators' own training runs cannot be shown beside these: " + tr + ".")}
<p class="plain">Waves 1 to 3 were designed with {n(wu["w1"])}, {n(wu["w2"])} and {n(wu["w3"])} simulator runs. For
  {w4["rows"]} findings held back from the fitting, emulators refitted on the wave-3 runs were trusted for {w4["trusted"]}.</p>

<h3 id="region">How much of the space is still possible</h3>
<p class="plain">Each reading draws {n(w3["candidates"])} combinations of settings spread over the whole space of
  plausible values and asks the emulators whether each could still reproduce the findings. The figure reported is the
  share that could: the <strong>region not ruled out</strong>. <strong>Smaller is better</strong>: a smaller share means
  the findings pin the settings down more. Because every reading samples the whole space, each share is already a share
  of the whole.</p>
{table(["Reading", "Share not ruled out"], rrows, num=(1,),
       caption="Readings made under different rules are not comparable: wave 2 re-read under the fitting rule kept far more than its first reading. Wave 4's shares are projections on the wave-3 emulators, made before it ran.")}
<p class="plain"><strong>Why wave 3's share is still large.</strong> A share is a fraction, so settings that no finding
  responds to neither raise nor lower it, but along those settings nothing is ruled out. Of the {sv["inputs"]} settings the
  search varies, {sv["inputs_seen"]} affect at least one of the {sv["binding_rows"]} findings that do most of the ruling
  out; the other {sv["inputs_unseen"]} affect none of them, so the region spans their full ranges. Over the
  {sv["inputs_seen"]} settings the findings can see, {pct(sv["share"])} of their joint space is kept. Spread evenly, that is
  about {pct(sv["even_spread_per_seen_input"])} of each setting's range, and no single setting has narrowed much: the
  narrowest still spans {sv["narrowest_seen_width"]:.2f} of its range where an untouched one spans {sv["uniform_width"]:.2f}.
  So the findings rule out combinations of settings, not single settings. Settings that moved no finding at all in an
  earlier screen were left out of the search.</p>
<details class="depth tech"><summary><span class="tag">For researchers and engineers</span>The method</summary><div class="inner">
<p>The search is history matching with Gaussian-process emulators. A candidate is ruled out when its second-largest
  implausibility (over tie groups of trusted findings in the fitting set) exceeds 3. The wave-3 reading scored
  {w3["scored_rows"]} findings in {w3["groups"]} tie groups. "Affect" means a measured link between a setting and a
  finding in the screen. The central 90% of the region's values of a setting would span 0.9 of its range if nothing were
  ruled out along it. Heat maps of the region over pairs of settings are not available:
  {FIG["region_pair_heatmaps"]["not_computed"]}. Bands that hold for all findings at once have not been computed.</p>
</div></details>
</section>'''


def section_rivals():
    rm = FIG["rivals_modelled"]["value"]
    s = rm["by_status"]
    ri = FIG["rivals_in_search"]["value"]
    fl = FIG["rivals_recovery_floor"]["value"]
    sep = FIG["rivals_separability_w4"]["value"]
    e2 = FIG["rivals_stage2e"]["value"]
    nis = FIG["rivals_not_in_search"]["value"]
    pend = sum(nis["pending"].values())
    built = s.get("built", 0) + s.get("settable now", 0)
    return f'''
<section aria-labelledby="rivals">
<h2 id="rivals">Rival explanations</h2>
<p class="plain">For each process model, the records name other explanations of the same evidence, called
  [[rival|rivals]]. A rival is kept until some finding tells it apart from the current model.</p>
<ul class="tally">
  <li><b>{rm["rivals"]}</b> rivals written down across {rm["process_models"]} process models</li>
  <li><b>{built}</b> built or settable now; {s.get("partly built", 0)} partly built; {s.get("to build", 0)} still to build</li>
  <li><b>{ri["categorical_inputs"]}</b> included in the search, as switches varied with the settings</li>
  <li><b>{FIG["rivals_1_0_0_advice"]["value"]}</b> run against the design advice at 1.0.0; none reversed it</li>
</ul>
<p class="plain">Left out of the search so far: {pend} not yet built, {nis.get("merged_into_another_input", 0)} merged into
  another switch, and 1 that is a different way of reading a finding rather than a different process.</p>
<p class="plain">The present findings cannot yet tell the rivals apart. A check that plants each rival in simulated
  data and reads it back recovered {fl["recovered"]} of {fl["rival_columns"]} in wave 3, and the wave-4 design found
  none of {sum(sep["answer"].values())} separable, in {sep["bottleneck"].get("ROWS", 0)} cases because no finding responds
  to the difference. That is why the programme is looking for new findings: of {e2["rivals"]} rivals that need one,
  {e2["with_source"]} have a candidate published source, {e2["with_dataset"]} a candidate dataset, and {e2["neither"]} neither yet.</p>
</section>'''


def section_worlds(fls):
    su = FIG["screen_units"]["value"]
    wu = FIG["wave_units"]["value"]
    frows = [(esc(nm), FLIGHT_STATUS.get(stt, stt), esc(h)) for nm, stt, h in fls]
    return f'''
<section aria-labelledby="worlds">
<h2 id="worlds">Simulated worlds and test flights</h2>
<p class="plain">Each run of the simulator is one simulated world: a cohort of learners with its classes, lessons and
  tests. The search designed {n(wu["total_designed_or_read"])} worlds in its first three waves ({n(wu["w3_valid"])} of wave 3's
  {n(wu["w3"])} ran cleanly). Before that, a screen that changed one setting at a time completed {n(su["stage3"][0])} of
  {n(su["stage3"][1])} runs and found {su["stage3_active"]} of {su["stage3_inputs"]} settings that move some finding.</p>
<p class="plain">A <strong>test flight</strong> asks the model to predict real learners' records it never saw, with the
  prediction registered first.</p>
{table(["Flight", "Status", "Time scale"], frows)}
<p class="plain">The first flight failed when it was first flown. The estimator was fixed on data already used, and it
  passed on records not used before (<a href="methods.html#flights">the flights in full</a>).</p>
<p class="small muted">Not counted here: {FIG["flight_worlds"]["not_computed"]}; and {FIG["study_world_runs"]["not_computed"]}.</p>
</section>'''


def section_graph():
    ne = FIG["nodes_edges"]["value"]
    cc = FIG["connected_components"]["value"]
    co = FIG["condensation"]["value"]
    pb = FIG["phase_blocks"]["value"]
    hb = FIG["hubs"]["value"]
    ll = FIG["layer_links"]["value"]
    sub = FIG["subsystems"]["value"]
    nsub = len(sub["per_subsystem"])
    alone = ", ".join(cc["isolated"])
    hin = ", ".join(f"{a} ({b})" for a, b in hb["in"][:3])
    hout = ", ".join(f"{a} ({b})" for a, b in hb["out"][:3])
    top = "; ".join(f"{a.replace(' -> ', ' to ')} {b}" for a, b in ll["top_between"][:3] if "not in a version-1" not in a)
    return f'''
<section aria-labelledby="graph">
<h2 id="graph">How the parts connect</h2>
<p class="plain">The process models pass values to each other: one writes a value, such as a learner's effort that
  day, and others read it. As a graph, the simulator now has {ne["nodes"]} process models and {ne["edges"]} links:
  {ne["same_step_edges"]} within one time step and {ne["lagged_only_edges"]} carried to the next.
  {cc["sizes"][0]} process models form one connected web; {len(cc["isolated"])} stand alone ({alone}).</p>
<p class="plain">Most of the web is one large feedback loop. Collapsing each loop to a single point leaves {co["nodes"]}
  points in {co["longest_path_nodes"]} tiers. Within a single time step there are {pb["blocks_reported"]} smaller loops, the
  largest joining {pb["sizes"][0]} process models. The most-read process models are {hin}; the ones read by the most others
  are {hout}. {ll["between_layers"]} links cross between layers and {ll["within_layer"]} stay within one; the busiest
  crossings: {top}. For testing, the process models are grouped into {nsub} subsystems
  (<a href="explorer.html">the model explorer</a> draws them).</p>
</section>'''


def section_sources():
    sp = FIG["sources_parameters"]["value"]
    ex = FIG["sources_explorer"]["value"]
    return f'''
<section aria-labelledby="sources">
<h2 id="sources">Sources</h2>
<ul class="tally">
  <li><b>{n(sp["union"])}</b> sources behind the settings' values and ranges</li>
  <li><b>{FIG["sources_targets"]["value"]}</b> sources behind the targets' bands</li>
  <li><b>{n(FIG["sources_methods"]["value"])}</b> sources behind the methods (reviews of how to search, fit and test, and each study's own methods review)</li>
  <li><b>{n(FIG["articles_registered"]["value"])}</b> articles in the programme's register in all</li>
</ul>
<p class="plain">The <a href="explorer.html">model explorer</a> lists the {ex["sources"]} sources the simulator's own
  records name, {ex["with_doi"]} of them with a DOI. The register holds more than the simulator cites: sources read and
  not used, and sources for later versions.</p>
</section>'''


def section_wiki():
    wl = FIG["wiki_links_json"]["value"]
    wp = FIG["wiki_pages_citing_simulator_sources"]["value"]
    wc = FIG["wiki_field_constants"]["value"]
    wm = FIG["wiki_field_mechanisms"]["value"]
    order = ["claims", "strategies", "elements", "principles", "patterns", "designs", "theories", "observations"]
    rows = [(k, f'{wp[k]["pages"]}', f'{wp[k]["simulator_dois_cited"]}') for k in order if k in wp]
    return f'''
<section aria-labelledby="wiki">
<h2 id="wiki">Links to the learning-design wiki</h2>
<p class="plain">The <a href="https://github.com/Learning-Design-Alliance/learning-wiki">learning-design wiki</a> records
  the research claims, principles and patterns that the simulator's sources also feed. The simulator's lookup links
  {wl["claim_pages"]} claim pages and {sum(wl["concept_pages_by_kind"].values())} principle pages, through {wl["dois_matched"]}
  shared DOIs. {wm.get("observation", 0)} process models and {wc.get("observation", 0)} settings also name the wiki's
  records of the single studies they rest on. {wm.get("pending", 0)} process models and {wc.get("pending", 0)}
  settings have a wiki reference waiting for its page.</p>
{table(["Wiki pages", "Pages citing a source the simulator cites", "Simulator sources cited"], rows, num=(1, 2))}
</section>'''


def section_datasets():
    dv = FIG["datasets"]["value"]
    groups = [("used", "Used to date"), ("held out", "Held out for later tests"), ("set aside", "Set aside")]
    parts = []
    for key, title in groups:
        rows = []
        for r in dv["rows"]:
            if r["status"] != key:
                continue
            credit = ""
            if r.get("credit"):
                links = " · ".join(f'<a href="{u}">{esc(t)}</a>' for t, u in (r.get("links") or []))
                credit = f'<br><span class="small muted">{esc(r["credit"])} {links}</span>'
            rows.append((f'<strong>{esc(r["name"])}</strong><br><span class="small">{esc(r["who"])}</span>{credit}',
                         esc(r["ages"]), esc(r["setting"]), esc(r["size"]), esc(r["informs"])))
        if rows:
            parts.append(f'<h3 id="ds-{key.replace(" ", "-")}">{title} ({len(rows)})</h3>' +
                         table(["Dataset and learners", "Ages", "Setting", "Size", "What it informs"], rows))
    c = dv["counts"]
    return f'''
<section aria-labelledby="datasets">
<h2 id="datasets">Datasets used and held out</h2>
<p class="plain">The simulator, its estimator and their tests have used {c["used"]} datasets so far, and {c["held out"]} are held out: kept unopened, or
  opened only in part, so that they can test the model later on learners it has never seen. A dataset split in two
  appears once in each list. Held-out datasets are named here with what they cover; nothing the model computes on them
  is shown. Some studies read other public datasets that no part of the simulator rests on; the study cards in the
  research release name them. No data are redistributed: each dataset is obtained from its provider under its own terms.</p>
{"".join(parts)}
</section>'''


def section_testing():
    return '''
<section aria-labelledby="testing">
<h2 id="testing">How testing works from here</h2>
<p class="plain">Findings and datasets the model has been tuned on cannot test it. So some are held back. The next stage
  is one <strong>sealed test</strong>: findings and datasets set aside before anyone looked at the model's answer for
  them are read once, against predictions fixed in advance. A sealed finding can be used up only once.</p>
<p class="plain">After the sealed test, testing continues in five ways:</p>
<ul class="prose">
  <li><strong>Monthly test flights.</strong> Each month the model predicts records it has not seen, registered first.</li>
  <li><strong>New sources sealed on arrival.</strong> A new finding or dataset is sealed when it arrives, before anyone
    compares the model with it, and waits for the next sealed test.</li>
  <li><strong>Predictions before the evidence.</strong> Where a study is still to be run or published, the model's
    prediction is registered before its results exist.</li>
  <li><strong>Limited reuse for regression checks.</strong> A held-out dataset may be reused, within a fixed budget,
    only to check that a change has not broken what already worked, never as fresh evidence.</li>
  <li><strong>Spent findings kept as regression checks.</strong> A finding used up in a sealed test stays in the checks
    that every change must pass, but no longer counts as independent evidence.</li>
</ul>
<p class="small muted">The written protocol (how much of each new source is sealed, the reuse budget and the flight
  schedule) is being drafted for the maintainers' approval before the sealed test is spent.</p>
</section>'''


def section_issues():
    by, none = issue_counts()
    rows = [(name, f'<a href="https://github.com/Learning-Design-Alliance/LearnerSim/issues?q=is%3Aissue+is%3Aopen+label%3A{lab.replace(":", "%3A")}">{by[lab]}</a>')
            for lab, name in ISSUE_KINDS if by.get(lab)]
    if none:
        rows.append(("other", str(none)))
    total = len(ISSUES["issues"])
    return f'''
<section aria-labelledby="issues">
<h2 id="issues">Open tasks</h2>
<p class="plain">Each next step is an issue on GitHub that anyone can take on. On {ISSUES["fetched_at"][:10]} there were
  {total} open, by kind (an issue with several kinds counts once, under the first in this list):</p>
{table(["Kind of task", "Open"], rows, num=(1,))}
<p><a href="https://github.com/Learning-Design-Alliance/LearnerSim/issues">All open issues</a> ·
  <a href="take-part.html">How to take part</a></p>
</section>'''


def section_future():
    dn = FIG["data_needs"]["value"]
    return f'''
<section aria-labelledby="future">
<h2 id="future">What is needed next</h2>
<h3>Studies planned</h3>
<ul class="prose">
  <li><strong>The sealed test</strong> of the current model, on the findings and datasets held for it.</li>
  <li><strong>The next search wave</strong>, with new findings, and settings whose ranges the research has changed.
    A setting it changes is adopted only once it passes every check a change must pass.</li>
  <li><strong>Two more test flights</strong>: motivation over a term, and outcomes over a year or more.</li>
  <li><strong>Checks of code against cases worked out by hand</strong>, the next step for most process models.</li>
</ul>
<h3>Data no open dataset provides</h3>
<p class="plain">The programme's search of open datasets found none for {dn["needs_no_open_dataset"]} needs. Those needs, with the gaps
  the process models' next steps name, all at school ages:</p>
<ul class="prose">
  <li>answers shown after a failure, ordered in time, with a later return to the same skill;</li>
  <li>retention of each skill across a summer, against equal gaps in term time;</li>
  <li>the same item answered twice with no feedback between, and the same question asked as multiple choice and as an
    open answer after a delay;</li>
  <li>who asks whom for help within a class, and how answers change after discussion, at ages 8 to 11;</li>
  <li>gaming the system or effort, recorded beside attitudes to the subject;</li>
  <li>belonging measured beside standing in class, and parents' style of help with homework.</li>
</ul>
<p class="plain">If you hold data like these, <a href="take-part.html">take part</a> says how to offer them.</p>
</section>'''


def section_questions():
    qs = "".join(f"<li>{esc(q)}</li>" for q in FIG["open_questions"]["value"])
    return f'''
<section aria-labelledby="questions">
<h2 id="questions">Questions we are testing</h2>
<div class="note caution"><p>These are open questions, not findings. Each comes from work still in progress; the next
  research report will describe the studies behind them.</p></div>
<ul class="prose">{qs}</ul>
</section>'''


def section_left():
    return '''
<section aria-labelledby="left">
<h2 id="left">What is left to do</h2>
<ul class="prose">
  <li><strong>Check each part on its own.</strong> No process model has yet had its settings fitted by itself, or been
    told apart from its rival explanations inside the simulator. About half of the model's [[setting|settings]] rest
    on the modelers' judgment rather than on measurement.</li>
  <li><strong>Fix the memory account</strong>, so the model reproduces how much spacing and interleaving help.</li>
  <li><strong>Grow beyond the first slice.</strong> This version covers school mathematics at ages 8 to 11, and even there
    most of its evidence comes from studies of other ages; its estimator's test flights used one subject from one
    tutoring program. Later versions are to add other ages, from adolescents to adults and professionals, other disciplines,
    and other settings, such as workplaces, self-study, online courses and tutoring, each tested on its own
    evidence.</li>
  <li><strong>Close the loop.</strong> The model's estimate of what a learner knows does not yet choose what they are
    offered next, and the design of instruction and the learning context (in this version, classes, teachers and
    schools) have no process model of their own.</li>
</ul>
<p class="plain">Each of these is broken into tasks anyone can take on: see <a href="#issues">open tasks</a> and
  <a href="take-part.html">take part</a>.</p>
</section>'''


def progress_html():
    pm, tg, st, fl = process_models(), targets(), settings(), flights()
    toc = [("glance", "At a glance"), ("process-models", "Process models"), ("targets", "Targets"),
           ("settings", "Settings"), ("search", "The search for settings"), ("rivals", "Rival explanations"),
           ("worlds", "Simulated worlds and test flights"), ("graph", "How the parts connect"), ("sources", "Sources"),
           ("wiki", "Links to the wiki"), ("datasets", "Datasets used and held out"),
           ("testing", "How testing works from here"), ("issues", "Open tasks"), ("future", "What is needed next"),
           ("questions", "Questions we are testing"), ("left", "What is left to do")]
    return f'''
<p class="kicker">Progress · figures as of {DATA["as_of"]}</p>
<h1>Progress</h1>
<p class="lede">Where LearnerSim stands now, beside version 1.2.0: how far each part has been checked, what its numbers
  rest on, how the search for its settings is going, and what it still needs. Version 1.2.0 is reported in its research
  release; everything here labelled "now" moves on from it, and will be reported in the next one.</p>
<ul class="toc">{"".join(f'<li><a href="#{a}">{b}</a></li>' for a, b in toc)}</ul>
{section_glance(pm, tg, st)}
{section_pm(pm)}
{section_targets(tg)}
{section_settings(st)}
{section_search()}
{section_rivals()}
{section_worlds(fl)}
{section_graph()}
{section_sources()}
{section_wiki()}
{section_datasets()}
{section_testing()}
{section_issues()}
{section_future()}
{section_questions()}
{section_left()}
'''


def home_figures():
    """The dated "now" figures the home page shows, as {name: text}; build.py fills {{name}} in src/index.html from
    these, so the home page and this page always agree."""
    pm, tg, st = process_models(), targets(), settings()
    cnow = collections.Counter(p["rnow"] for p in pm)
    r, ds = st["role"], FIG["datasets"]["value"]["counts"]
    v1 = collections.Counter(p[2] for p in PM)
    learner = sum(v1[k] for k in ("Knowledge", "Beliefs and value", "State that day", "Traits, home and growth", "Action"))
    rm, w3 = FIG["rivals_modelled"]["value"], FIG["w3_trust"]["value"]
    y, m, d = (int(x) for x in DATA["as_of"].split("-"))
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    out = {
        "as_of": f"{d} {months[m - 1]} {y}",
        "pm_now": len(pm), "pm_v1": len(PM), "pm_off": len(pm) - len(PM),
        "pm_learner": learner, "pm_obs": v1["Observation"], "pm_est": v1["Estimation"],
        "lad_none": cnow.get(0, 0), "lad_stated": cnow.get(1, 0), "lad_rivals": cnow.get(2, 0),
        "lad_code": cnow.get(3, 0), "lad_fitted": sum(v for k, v in cnow.items() if k >= 4),
        "subsystems": len(FIG["subsystems"]["value"]["per_subsystem"]),
        "links": FIG["nodes_edges"]["value"]["edges"],
        "set_total": n(st["total"]), "set_sourced": r["sourced"], "set_fitted": r["fitted"],
        "set_judgement": r["judgement"], "set_structural": r["structural"],
        "tg_total": tg["total"], **{f"tg_{k.lower()}": v for k, v, _ in tg["reach"]},
        "rivals": rm["rivals"], "rivals_built": rm["by_status"].get("built", 0) + rm["by_status"].get("settable now", 0),
        "rivals_search": FIG["rivals_in_search"]["value"]["categorical_inputs"],
        "emu_trusted": w3["trusted"], "emu_rows": w3["rows"],
        "ds_used": ds["used"], "ds_held": ds["held out"],
        "src_named": FIG["sources_explorer"]["value"]["sources"], "articles": n(FIG["articles_registered"]["value"]),
        "issues_open": len(ISSUES["issues"]),
    }
    roles = target_roles()
    assert sum(roles.values()) == tg["total"] and set(roles) == {"tuned", "held-out", "diagnostic"}, roles
    for k, role in (("tuned", "tuned"), ("held", "held-out"), ("diag", "diagnostic")):
        out[f"role_{k}"], out[f"role_{k}_w"] = roles[role], f"{100 * roles[role] / tg['total']:.1f}"
    out.update({f"v120_{k}": v for k, v in V120_TARGETS.items()})
    for k in ("sourced", "fitted", "judgement", "structural"):  # bar widths, in percent of all settings
        out[f"set_{k}_w"] = f'{100 * r[k] / st["total"]:.1f}'
    for k, v, _ in tg["reach"]:
        out[f"tg_{k.lower()}_w"] = f'{100 * v / tg["total"]:.1f}'
    for k in ("stated", "rivals", "code", "fitted"):
        out[f"lad_{k}_w"] = f'{100 * out["lad_" + k] / len(pm):.1f}'
    for k in ("rivals_built", "rivals_search"):
        out[f"{k}_w"] = f'{100 * out[k] / rm["rivals"]:.1f}'
    return {k: str(v) for k, v in out.items()}
