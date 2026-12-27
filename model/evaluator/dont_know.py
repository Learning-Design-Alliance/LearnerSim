"""Which kind of "don't know" is it, when two designs differ in something LearnerSim has no rule for?

Four kinds, because a reader can act on each one differently:

  no_difference_shown   the research can't tell them apart: enough experiments compared the two, and the likely range of the average holds zero. Never "they work equally well"
  too_little_research   somebody looked, and too few experiments were found to say
  difference_shown      the research shows a difference, and LearnerSim has no rule for it, so it is in none of the simulated numbers
  not_looked_up         nobody here has searched. The default for everything without an entry

WHERE THE ENTRIES ARE. levers.yaml, `research`: for a choice, a list of entries, each for one pair of its values. check() refuses an entry whose kind its own numbers don't bear out (compile.load_levers
calls it, so nothing runs on a bad entry):

  no_difference_shown   an interval with zero in it, at least LEAST experiments from at least LEAST research groups, and what is left open
  difference_shown      an interval without zero in it, and the same least numbers
  too_little_research   counts below LEAST, and no size or interval: a size that nobody should lean on isn't printed
  not_looked_up         nothing but the pair
LEAST (four experiments, three groups that share no author) was fixed before any entry was written. It asks for an amount of research, not for good research: what is weak goes in `left_open`.

HOW TWO DESIGNS ARE COMPARED. By the values of their fields in the specification (read), never by a name, a title or any other free text. A field this module doesn't know is reported as not looked up. A
choice is listed when the values differ and LearnerSim runs at least one of them as something else (RUNS_AS). What the simulated difference does cover is read off the compiled sessions (covered).

WHAT IT DOESN'T SEE. Whether an experiment's version of a choice is the designer's version; the subject taught; and a choice that LearnerSim has a rule for, however weak the rule.

Nothing here runs the simulator or changes a number.
"""
from __future__ import annotations

import json
import math
import re

KINDS = {"no_difference_shown": "The research can't tell them apart", "too_little_research": "Too little research to say",
         "difference_shown": "The research shows a difference, but LearnerSim has no rule for it", "not_looked_up": "Not looked up"}
LEAST = {"experiments": 4, "groups": 3}
COVERS = 3          # papers with a kind of learner before the research counts as being about them
LARGE, SMALL = .5, .2          # standard deviations: what the report calls a large and a small average difference
LEARNERS = {"school_pupils": "school pupils", "adults": "adults", "under_6": "children under 6"}
TIMES = {"same": "Both sides had the same time.", "in_part": "In some of them one side had more time, or the time isn't stated.", "different": "One side had more time, so part of this may be time.",
         "not_stated": "They don't say whether both sides had the same time."}
ABOUT = {"skills": ("component",), "facts": ("facts",), "both": ("component", "facts")}
TEXTS = ("left_open", "note", "pooled_by", "measured")
# What an entry's own words may not say: that the two are equal, or that nothing is there. The report says it can't tell.
NEVER = re.compile(r"equally|equivalent|just as (?:good|well)|as good as|as well as|the same (?:effect|result|gain)|(?:makes?|is|are|was|were|has|have|there's) no (?:difference|effect)|doesn't matter|does not matter|—|–", re.I)


class Refused(ValueError):
    """An entry in levers.yaml `research` that its own numbers or words don't bear out."""


# ------------------------------------------------------------------------------------------------ the entries

def check(research: dict | None) -> dict:
    """The entries, unchanged, or Refused with the reason."""
    for choice, entries in (research or {}).items():
        if choice not in CHOICES:
            raise Refused(f"research.{choice}: no such choice (dont_know.CHOICES)")
        taken = set()
        for e in entries:
            where = f"research.{choice} {e.get('values')}"
            problem = _problem(choice, e)
            if problem:
                raise Refused(f"{where}: {problem}")
            for who in e.get("learners") or {"everybody": 0}:
                for about in ABOUT[e.get("about", "both")]:
                    key = (frozenset(e["values"]), who, about)
                    if key in taken:
                        raise Refused(f"{where}: two entries for the same pair and the same learners")
                    taken.add(key)
    return research or {}


def _count(x, least=1):
    return isinstance(x, int) and not isinstance(x, bool) and x >= least


def _number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def _problem(choice, e):
    values, kind = e.get("values"), e.get("kind")
    if not (isinstance(values, list) and len(values) == 2 and values[0] != values[1] and all(v in CHOICES[choice]["say"] for v in values)):
        return f"values must be two of {sorted(CHOICES[choice]['say'])}; the first is the side a plus sign favours"
    if kind not in KINDS:
        return f"kind {kind!r} is not one of {list(KINDS)}"
    if kind == "not_looked_up":
        return "not_looked_up carries nothing but the pair" if set(e) - {"values", "kind"} else None
    unknown = set(e) - {"values", "kind", "about", "learners", "papers", "experiments", "groups", "same_time", "searched", "sources", "review", "size", "interval", *TEXTS}
    if unknown:
        return f"unknown fields {sorted(unknown)}"
    for k in ("papers", "experiments", "groups"):
        if not _count(e.get(k)):
            return f"{k} must be a count of 1 or more"
    if e["experiments"] < e["papers"] or e["groups"] > e["papers"]:
        return "there can't be fewer experiments than papers, or more groups than papers"
    if e.get("about") not in ABOUT:
        return f"about must be one of {list(ABOUT)}"
    if e.get("same_time") not in TIMES:
        return f"same_time must be one of {list(TIMES)}"
    if not _count(e.get("searched"), 1990):
        return "searched must be the year of the search"
    who = e.get("learners")
    if not (isinstance(who, dict) and who and set(who) <= set(LEARNERS) and all(_count(n) and n <= e["papers"] for n in who.values()) and sum(who.values()) >= e["papers"]):
        return f"learners must count the papers with each of {list(LEARNERS)}, and every paper must be in it"
    if bool(e.get("sources")) == bool(e.get("review")):
        return "give either sources (one for each paper) or review (one published review)"
    src = e.get("sources") or [e["review"]]
    if not all(isinstance(s, str) and re.fullmatch(r"10\.\d{4,9}/\S+|ERIC ED\d+|https://\S+", s) for s in src) or len(set(src)) != len(src):
        return "each source is a DOI, an ERIC number or a link, once"
    if e.get("sources") and len(src) != e["papers"]:
        return f"{e['papers']} papers and {len(src)} sources"
    for k in TEXTS:
        if k in e and not (isinstance(e[k], str) and e[k].strip()):
            return f"{k} must be text"
        if k in e and (m := NEVER.search(e[k])):
            return f"{k} says {m.group(0)!r}: no entry may say that two choices are equal, or use a long dash"
    if not e.get("pooled_by") or not e.get("measured"):
        return "pooled_by and measured are required"
    enough = all(e[k] >= n for k, n in LEAST.items())
    if kind == "too_little_research":
        if enough:
            return f"{e['experiments']} experiments from {e['groups']} groups are not too few (the least is {LEAST})"
        return "too_little_research prints no size: say in note what single papers found" if "size" in e or "interval" in e else None
    if not enough:
        return f"{kind} needs at least {LEAST['experiments']} experiments from {LEAST['groups']} groups"
    size, iv = e.get("size"), e.get("interval")
    if not (_number(size) and isinstance(iv, list) and len(iv) == 2 and all(map(_number, iv)) and iv[0] < iv[1] and iv[0] <= size <= iv[1]):
        return "size and interval [low, high] are required, with the size inside the interval"
    holds_zero = iv[0] <= 0 <= iv[1]
    if kind == "no_difference_shown" and not holds_zero:
        return "no_difference_shown, but the interval leaves out zero"
    if kind == "difference_shown" and holds_zero:
        return "difference_shown, but the interval holds zero"
    return None if e.get("left_open") else "left_open is required: what the numbers leave open"


# ------------------------------------------------------------------------------------------------ the choices, in everyday words

def _choice(title, say, who=None, runs_as=None, **more):
    """say: what a design does. who: the learners it happens to. runs_as: value -> what LearnerSim runs in its place, in every engine or by engine."""
    return {"title": title, "say": say, "who": who or say, "runs_as": runs_as or {}, **more}


def _onoff(title, on, off, engines=("component", "facts"), who=None):
    return _choice(title, {"yes": on, "no": off}, who, {eng: {"yes": "no"} for eng in engines})


BOTH = ("component", "facts")
CHOICES = {
    "feedback_type": _choice("what learners are told after a try",
                             {"explanation": "says why the answer is right", "immediate_correct": "shows the right answer only", "refutation": "takes the wrong idea apart", "kr": "says only right or wrong", "none": "says nothing"},
                             {"explanation": "learners who read why the answer was right", "immediate_correct": "learners who saw only the right answer", "refutation": "learners whose wrong idea was taken apart",
                              "kr": "learners who were told only right or wrong", "none": "learners who were told nothing"},
                             # word lists: right or wrong against nothing is a rule with a source there (levers.yaml, feedback.kr), so it isn't listed
                             {"component": {"explanation": "immediate_correct", "kr": "none"}, "facts": {"explanation": "immediate_correct", "refutation": "immediate_correct"}}),
    "feedback_timing": _choice("when learners are told", {"immediate": "gives feedback at once", "delayed": "gives feedback later"},
                               {"immediate": "learners who got feedback at once", "delayed": "learners who got feedback later"}, {eng: {"delayed": "immediate"} for eng in BOTH}),
    "self_explanation": _onoff("asking learners to explain", "asks learners to explain", "doesn't ask", who={"yes": "learners who were asked to explain", "no": "learners who were not asked"}),
    "learner_choice": _onoff("who chooses the practice", "lets learners choose what or how to practise", "sets the practice for them",
                             who={"yes": "learners who chose", "no": "learners who were given the practice"}),
    "difficulty_order": _choice("the order of easy and hard tasks", {"mixed": "mixes easy and hard tasks", "easy_first": "puts easy tasks first", "hard_first": "puts hard tasks first"},
                                {"mixed": "learners who got them mixed", "easy_first": "learners who got easy tasks first", "hard_first": "learners who got hard tasks first"},
                                {eng: {"easy_first": "mixed", "hard_first": "mixed"} for eng in BOTH}),
    "gap_minutes": _choice("short breaks between tries on the same day", {"minutes": "leaves some minutes between tries", "none": "leaves no gap between tries"},
                           {"minutes": "learners who had a break of some minutes", "none": "learners who practised without a break"}, {eng: {"minutes": "none"} for eng in BOTH}),
    "timed": _onoff("a time limit on each try", "sets a time limit", "sets none"),
    "points": _onoff("points for finishing", "gives points", "gives none"),
    "peer_discussion": _onoff("talking it over with other learners", "has learners talk it over", "doesn't"),
    "pack_gate": _onoff("waiting until learners are ready for the next part", "waits", "goes on at a fixed day"),
    "presentation": _choice("how the parts of a task are laid out", {"integrated": "puts them together", "split": "sets them apart", "split-1": "sets some of them apart", "unset": "doesn't say"},
                            runs_as={eng: {v: "unset" for v in ("integrated", "split", "split-1")} for eng in BOTH}),
    # word lists only: the engine for skills has a rule for these
    "leaderboard": _onoff("a public leaderboard", "has one", "has none", ("facts",)),
    "order": _choice("mixing skills or doing one at a time", {"blocked": "does one at a time", "interleaved": "mixes them"}, runs_as={"facts": {"interleaved": "blocked"}}),
    "hints": _choice("hints", {"on": "allows hints", "off": "allows none"}, runs_as={"facts": {"off": "on"}}),
    "worked_steps": _onoff("steps worked out for the learner", "shows worked steps", "shows none", ("facts",)),
    "time_budget": _onoff("a limit on practice time", "limits it", "doesn't", ("facts",)),
}
KNOWN = {"name", "pack", "principles", "features", "activity", "sessions", "attempts_per_skill", "assist_share", "order", "hints", "feedback", "mastery", "time_budget_min", "social", "self_explanation",
         "presentation", "difficulty_order", "gap_minutes", "sequencing_control"}


def read(arm: dict, population: dict, principle_levers: dict) -> dict:
    """choice -> the values an arm's phases take, in order, a run of the same value once. arm: as compile.adapt (and expand_catalogue) returns it."""
    rows: dict = {}

    def put(choice, value):
        got = rows.setdefault(choice, [])
        if not got or got[-1] != value:
            got.append(value)
    flags = {"self_explanation": lambda p: bool(p.get("self_explanation")) or "self-explanation" in (p.get("principles") or []), "timed": lambda p: "timed" in (p.get("features") or []),
             "points": lambda p: "points_for_completion" in (p.get("features") or []), "peer_discussion": lambda p: bool((p.get("social") or {}).get("peer_discussion")),
             "leaderboard": lambda p: bool((p.get("social") or {}).get("leaderboard")) or "public_ranking" in (p.get("features") or []), "time_budget": lambda p: bool(p.get("time_budget_min")),
             "learner_choice": lambda p: p.get("sequencing_control", population.get("sequencing_control")) == "learner"}
    for ph in arm["phases"]:
        act = ph.get("activity", "retrieval")
        for choice, on in flags.items():
            if on(ph) or act != "lesson":          # a lesson counts only where it has the thing
                put(choice, "yes" if on(ph) else "no")
        for f in sorted(set(ph.get("features") or []) - {"timed", "points_for_completion", "public_ranking"}):
            put(f"feature:{f}", "yes")
        for p in ph.get("principles") or []:
            if not principle_levers.get(p, ["?"]):
                put(f"principle:{p}", "yes")
        for k in sorted(set(ph) - KNOWN):
            put(f"field:{k}", str(ph[k]))
        for k in sorted(set(ph.get("social") or {}) - {"leaderboard", "peer_discussion"}):
            put(f"field:social.{k}", str(ph["social"][k]))
        if act == "lesson":
            continue
        put("presentation", ph.get("presentation", "unset"))
        put("gap_minutes", f"{ph['gap_minutes']:g} minutes" if ph.get("gap_minutes") else "none")
        put("difficulty_order", ph.get("difficulty_order", "mixed"))
        put("order", ph.get("order", "blocked"))
        put("hints", {True: "on", False: "off"}.get(ph.get("hints", "on"), ph.get("hints", "on")))
        share = ph.get("assist_share", 1.0 if act == "worked_example" else 0.0)
        put("worked_steps", "yes" if any(x > 0 for x in (share if isinstance(share, list) else [share])) else "no")
        if act != "restudy":
            fb = ph.get("feedback") or {}
            kind = "none" if fb.get("timing") == "none" else fb.get("type", "immediate_correct")
            put("feedback_type", kind)
            if kind != "none":
                put("feedback_timing", fb.get("timing", "immediate"))
    put("pack_gate", "yes" if any(u.get("advance_when") for u in arm.get("pattern_uses") or []) else "no")
    return {k: tuple(v) for k, v in rows.items()}


def _reduce(choice, value):
    return "minutes" if choice == "gap_minutes" and value != "none" else value


def differences(a: dict, b: dict, engine: str) -> list:
    """What two arms (read) differ in and LearnerSim can't feel: [{choice, a, b, pair, part}]. pair: the two values compared, a's first, or None when no single pair describes the difference."""
    out = []
    for choice in [c for c in CHOICES if c in a or c in b] + sorted((set(a) | set(b)) - set(CHOICES)):
        free = choice not in CHOICES
        x, y = a.get(choice, ("no",) if free else ()), b.get(choice, ("no",) if free else ())
        if x == y or not x or not y:          # nothing differs, or one side has no such phase, which is another difference
            continue
        ux, uy = set(x), set(y)
        runs_as = {} if free else CHOICES[choice]["runs_as"].get(engine, {})
        if not free and not any(_reduce(choice, v) in runs_as for v in (ux ^ uy or ux)):
            continue
        pair, part = None, False
        if len(ux) == len(uy) == 1:
            pair = (x[0], y[0])
        elif len(ux | uy) == 2 and 1 in (len(ux), len(uy)):
            part = True
            pair = (next(iter(ux - uy)), y[0]) if len(uy) == 1 else (x[0], next(iter(uy - ux)))
        out.append({"choice": choice, "a": list(x), "b": list(y), "pair": list(pair) if pair else None, "part": part})
    return out


# ------------------------------------------------------------------------------------------------ what the simulated difference covers

def covered(plan: dict, a: str, b: str) -> list:
    """What the two arms differ in and LearnerSim runs differently, in everyday words. Empty: the two arms are the same run."""
    facts = plan["engine"] == "facts"
    as_run = CHOICES["feedback_type"]["runs_as"]["facts" if facts else "component"]

    def form(name):
        ses = next(x for x in plan["arms"] if x["name"] == name)["sessions"]
        ops = [[o for o in s["ops"]] for s in ses]

        def each(fn, tries=False):
            return [[fn(o) for o in s if o["op"] == "practice" and not (tries and o["activity"] == "restudy")] for s in ops]
        d = {"the days on which learners practise": [s["day"] for s in ses],
             "what learners do in each session": [["lesson" if o["op"] == "lesson" else "restudy" if o["activity"] == "restudy" else "retrieval" if facts else o["activity"] for o in s] for s in ops],
             "how much they practise in a session": each(lambda o: (o["attempts_per_skill"] if not o["mastery"] else None, o["mastery"])),
             "what learners are told after a try": each(lambda o: {**as_run, "kr": "none"}.get(o["feedback"], o["feedback"]), True),
             "reading why an answer is right (by assumption)": each(lambda o: bool(o.get("explained_as_study")), True)}
        if not facts:
            d |= {"steps worked out for the learner": each(lambda o: o["assist"]), "mixing skills or doing one at a time": each(lambda o: o["order"]), "hints": each(lambda o: o["hints"]),
                  "a limit on practice time": each(lambda o: o["budget_s"]), "a public leaderboard": [next(x for x in plan["arms"] if x["name"] == name)["leaderboard"]]}
        return d
    def order(v):          # the values in order, a run of the same one once: two arms with sessions of another number or shape still agree in what they do in them
        flat = [json.dumps(o, sort_keys=True) for s in v for o in (s if isinstance(s, list) else [s])]
        return [o for i, o in enumerate(flat) if not i or o != flat[i - 1]]
    x, y = form(a), form(b)
    apart = [k for k in x if x[k] != y[k]]
    amount = ("the days on which learners practise", "how much they practise in a session")
    return [k for k in apart if k in amount or order(x[k]) != order(y[k])] or apart          # never empty while the runs differ


# ------------------------------------------------------------------------------------------------ the words

def places(d: float) -> int:
    """A size in standard deviations as places in a line of 100: how far the learner in the middle moves, if scores are spread in the usual bell shape."""
    return round(100 * abs(math.erf(d / math.sqrt(2)) / 2))


def _places(d):
    n = places(d)
    return f"{n} place{'' if n == 1 else 's'}"


def _plural(n, one, many=None):
    return f"{n} {one if n == 1 else many or one + 's'}"


def population_groups(ages) -> list:
    lo, hi = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    return [g for g, on in (("under_6", lo < 6), ("school_pupils", lo < 18 and hi >= 6), ("adults", hi > 18 or lo >= 18)) if on]


def find(research: dict, diff: dict, engine: str, groups: list):
    """The entry for a difference, or None (not looked up). Of several for the pair, the one with the most of the design's learners in it."""
    if not diff["pair"]:
        return None
    pair = {_reduce(diff["choice"], v) for v in diff["pair"]}
    hits = [e for e in research.get(diff["choice"], []) if set(e["values"]) == pair and engine in ABOUT[e.get("about", "both")]]
    return max(hits, key=lambda e: sum((e.get("learners") or {}).get(g, 0) > 0 for g in groups), default=None)


def _whom(e, groups):
    """(does the research cover the design's learners, the sentence about it)"""
    has = e["learners"]
    names = " and ".join(LEARNERS[g] for g in has)
    need = 1 if e["kind"] == "too_little_research" else COVERS
    if all(has.get(g, 0) >= need for g in groups):
        return True, f"The experiments were with {names}."
    few = [f"only {has[g]} of the {e['papers']} papers had {LEARNERS[g]}" for g in groups if 0 < has.get(g, 0) < need]
    none = [LEARNERS[g] for g in groups if not has.get(g)]
    if none:
        return False, f"**This research is on others:** {names}, and your learners include {' and '.join(none)}. Whether it holds for them is not known."
    return False, f"**This research is mostly on others:** {', and '.join(few)}. Whether it holds for your learners is not known."


def _average(e, who):
    ahead, behind = (who[e["values"][0]], who[e["values"][1]]) if e["size"] >= 0 else (who[e["values"][1]], who[e["values"][0]])
    lo, hi = e["interval"] if e["size"] >= 0 else (-e["interval"][1], -e["interval"][0])
    return ahead, behind, lo, hi


def _ruled_out(ahead, lo, hi):
    if max(-lo, hi) < SMALL:
        return " So a large or middling average difference, either way, is unlikely; a small one isn't."
    if max(-lo, hi) < LARGE:
        return " So a large average difference, either way, is unlikely; a smaller one isn't."
    if -lo < LARGE:
        return f" So it is unlikely that {ahead} do much worse on average. That they do much better is still possible."
    return " So even a large average difference, either way, is still possible."


def says(e: dict | None, choice: str) -> str:
    """The sentences for one entry, before its figures. Text of ours only, but for what the entry leaves open."""
    if e is None or e["kind"] == "not_looked_up":
        return "We have not searched the research on this properly for LearnerSim. There may be some. So this says nothing about which is better."
    who, note = CHOICES[choice]["who"], f" {e['note']}" if e.get("note") else ""
    if e["kind"] == "too_little_research":
        return (f"We looked, and found only {_plural(e['experiments'], 'experiment')} ({_plural(e['papers'], 'paper')}, {_plural(e['groups'], 'research group')}) that we could use. "
                f"That is too little to say which is better.{note}")
    ahead, behind, lo, hi = _average(e, who)
    n = _places(e["size"])
    if e["kind"] == "no_difference_shown":
        lead = (f"On average, {ahead} came out {n} ahead of {behind} in a line of 100. That is too uncertain to count on: the real average could be anywhere from {_places(lo)} behind to {_places(hi)} ahead."
                if places(e["size"]) else f"The average was close to level, and uncertain: for {ahead} it could be anywhere from {_places(lo)} behind to {_places(hi)} ahead.")
        return (f"{_plural(e['experiments'], 'experiment')} compared the two, and no difference is shown. That does not mean they work equally well: we can't tell. {lead}{_ruled_out(ahead, lo, hi)} "
                f"{TIMES[e['same_time']]}{note}")
    return (f"In {_plural(e['experiments'], 'experiment')}, {ahead} came out about {n} ahead of {behind} in a line of 100, on average (likely between {places(lo)} and {places(hi)}). LearnerSim has no rule for this, so "
            f"it is in none of the numbers below. {TIMES[e['same_time']]}{note}")


NUMBER = {2: "two", 3: "three", 4: "four", 5: "five"}
DO = {"no_difference_shown": "Choose on other grounds, such as time, cost or what suits your learners, or try both.", "too_little_research": "Treat it as an open question. If it matters to you, try both with your own learners.",
      "difference_shown": "Weigh this yourself, beside the numbers below.", "not_looked_up": "Look for research yourself, or ask for a search in an issue on LearnerSim's GitHub page."}


def figures(e: dict) -> str:
    size = "" if "size" not in e else f"{e['size']:+.2f} SD, likely range {e['interval'][0]:+.2f} to {e['interval'][1]:+.2f}; "
    papers = ", ".join(f"{n} with {LEARNERS[g]}" for g, n in e["learners"].items())
    return f"{size}{_plural(e['papers'], 'paper')} ({papers}), {_plural(e['experiments'], 'experiment')}; tested on {e['measured']}; searched in {e['searched']}; put together by {e['pooled_by']}."


def _does(arm, values, compared, say):
    """`arm` does this; or, where the arm is mixed, does it in part of the practice."""
    if len(set(values)) == 1:
        return f"`{arm}` {say(values[0])}"
    return f"`{arm}` {say(compared)} in part of the practice" if compared else f"`{arm}` " + ", then ".join(map(say, values))


def for_pair(plan: dict, choices: dict, research: dict, a: str, b: str, ages) -> dict | None:
    """The part of the report on arm a against arm b, for people and for other tools; None when LearnerSim can feel everything they differ in. choices: {arm: read(arm)}."""
    diffs = differences(choices[a], choices[b], plan["engine"])
    if not diffs:
        return None
    groups, items = population_groups(ages), []
    for d in diffs:
        c = CHOICES.get(d["choice"])
        e = find(research, d, plan["engine"], groups)
        kind = e["kind"] if e else "not_looked_up"
        say = (lambda v: c["say"].get(_reduce(d["choice"], v), v)) if c else (lambda v: {"yes": "has it", "no": "doesn't"}.get(v, v))
        covers, whom = _whom(e, groups) if e and kind != "not_looked_up" else (None, None)
        by_assumption = d["choice"] == "feedback_type" and bool(plan.get("explained_as_study")) and "explanation" in d["a"] + d["b"]
        items.append({"choice": d["choice"], "title": c["title"] if c else d["choice"].split(":", 1)[1].replace("-", " ").replace("_", " "), "values": {a: d["a"], b: d["b"]},
                      "in_words": {a: _does(a, d["a"], d["pair"] and d["pair"][0], say), b: _does(b, d["b"], d["pair"] and d["pair"][1], say)}, "in_part_of_the_practice": d["part"], "kind": kind,
                      "heading": KINDS[kind], "says": says(e, d["choice"]), "what_you_can_do": DO[kind], "about_your_learners": covers, "for_whom": whom, "simulated_by_assumption": by_assumption,
                      "research": e, "figures": figures(e) if e and kind != "not_looked_up" else None})
    return {"arm": a, "vs": b, "simulated_difference_covers": covered(plan, a, b), "not_simulated": items}


GLOSS = ("*A line of 100:* picture 100 learners in order of their score. A lead of 9 places means that the learner in the middle moves up past 9 others. *SD* (standard deviation) is the same lead on the scale researchers use: "
         "0.2 is often called small, 0.5 middling and 0.8 large. *Likely range:* where the real average probably lies (a 95% interval). One group of learners can fall outside it.")


def render(blocks: list) -> list:
    """Lines of markdown for the top of the report. Nothing when there is nothing to say."""
    if not blocks:
        return []
    L = ["## What LearnerSim can't tell you about these designs, and what research says", ""]
    for b in blocks:
        a, ref, covers = b["arm"], b["vs"], b["simulated_difference_covers"]
        L += [f"### {a} against {ref}", ""]
        n = len(b["not_simulated"])
        what = f"{'one thing' if n == 1 else f'{NUMBER.get(n, n)} things'} that LearnerSim has no rule for"
        if covers:
            L += [f"These designs differ in {what}. The simulated differences further down cover only the rest: {'; '.join(covers)}.", ""]
        else:
            L += [f"These designs differ only in {'something' if n == 1 else 'things'} that LearnerSim has no rule for. It runs them as the same design, so there is no simulated difference to read.", ""]
        for i in [x for x in b["not_simulated"] if x["kind"] != "not_looked_up"]:
            L += [f"**{i['heading']}: {i['title']}.** {i['in_words'][a]}; {i['in_words'][ref]}.", "", i["says"], "", i["for_whom"]]
            if i["in_part_of_the_practice"]:
                L[-1] += " Your designs differ in this in part of the practice only."
            if i["research"].get("left_open"):
                L[-1] += f" Still open: {i['research']['left_open']}"
            if i["simulated_by_assumption"]:
                L[-1] += " **An option is switched on that gives LearnerSim a number for this anyway. That number is an assumption, not what the research says.**"
            L += ["", f"*What you can do:* {i['what_you_can_do']}", "", f"*Figures:* {i['figures']} Sources: {', '.join(i['research'].get('sources') or [i['research']['review']])}.", ""]
        rest = [x for x in b["not_simulated"] if x["kind"] == "not_looked_up"]
        if rest:
            L += [f"**{KINDS['not_looked_up']}:** {'; '.join(x['title'] for x in rest)}. {rest[0]['says']} {rest[0]['what_you_can_do']}", ""]
    if any(i["figures"] for b in blocks for i in b["not_simulated"]):
        L += [GLOSS, ""]
    return L
