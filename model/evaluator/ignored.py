"""What a design asks for and LearnerSim ignores: fields the evaluator doesn't know, a second try at a question first among them.

Without this the report names an unknown field only where two arms differ in it, on a phase, as a thing nobody has looked up (dont_know.py, which still
does). Where both arms have it, or it stands anywhere else, nothing would be said, and a report could be read as being about something that was
never run. The same goes for a time limit where LearnerSim keeps no time: on any practice with word lists, on rereading, and on a lesson. It is no error: the design runs as before, and the report, the output and `compile.py` say what was left out.

`find(spec)` reads the specification only: no run, no number. SPEC.md describes the fields; a new one is added to KNOWN in the same change.
Not covered here: a known field with a value the evaluator doesn't take (compile.py refuses it) and a known field that LearnerSim has no rule
for (the hole log, and dont_know.py).
"""
from __future__ import annotations

import difflib

KNOWN = {
    "the design": ("name", "title", "population", "content", "packs", "arms", "checks", "outputs", "run"),
    "content": ("skills", "items_per_skill", "content_type", "content_confusable", "element_interactivity", "format", "mc_options"),
    "checks": ("end_day", "delayed_days"),
    "run": ("n_learners", "seeds", "product_safe", "example_time", "also"),
    "pack": ("phases",),
    "arm": ("name", "reference", "phases", "catalogue", "pack", "pattern", "start_day"),
    "pattern": ("pack", "start_day", "advance_when"),
    "phase": ("name", "principles", "features", "activity", "sessions", "attempts_per_skill", "assist_share", "order", "hints", "feedback", "mastery",
              "time_budget_min", "social", "difficulty_order", "gap_minutes", "sequencing_control", "self_explanation", "presentation", "skills"),
    "feedback": ("type", "timing"),
    "mastery": ("criterion", "window", "max_attempts"),
    "social": ("leaderboard", "peer_discussion"),
}
WORDS = ("title", "note", "notes", "comment", "description")  # free text for people: allowed anywhere, never reported
# names a design might give a second try at the same question: in the first list a number counts every try, so 1 asks for nothing more; in the second, 1 or
# `true` asks for another try
ALL_TRIES = ("tries", "max_tries", "tries_per_question", "tries_per_item", "attempts_per_question", "attempts_per_item")
MORE_TRIES = ("second_try", "second_attempt", "try_again", "retry", "retries", "multiple_try", "until_correct", "answer_until_correct", "repeat_until_correct")
SECOND_TRY = ALL_TRIES + MORE_TRIES
SAYS_TRY = ("asks for a second try at the same question. LearnerSim has no rule for one, so it was ignored: the design ran with one try at each question. "
            "Don't read any number here as being about trying again.")
SAYS_LIMIT = "is a time limit, and LearnerSim can't keep it here, so it was ignored: "
LIMIT_WORDS = "in word lists nothing takes time, recall and rereading alike. All the rounds were run."
LIMIT_SKILLS = {"restudy": "the limit counts the time of tries only, and rereading has no time in it. Every rereading was run.", "lesson": "a lesson has no time in it. The whole lesson was run."}
TITLE = "What this design asks for and LearnerSim ignored"


def _name(key) -> str:
    return str(key).strip().lower().replace("-", "_").replace(" ", "_")


def _one_try(name, value) -> bool:
    """A design that asks for one try at each question gets what it asks for. `true` is never one try, though Python counts it as 1."""
    if value is None or value is False:
        return True
    return value is not True and str(value).strip().lower() in (("0", "0.0", "1", "1.0", "no", "none") if name in ALL_TRIES else ("0", "0.0", "no", "none"))


def _look(d, kind, where, out, known=None):
    if not isinstance(d, dict):
        return
    known = known or KNOWN[kind]
    for key, value in d.items():
        if key in known or _name(key) in WORDS:
            continue
        field = f"{where}.{key}" if where else str(key)
        if _name(key) in SECOND_TRY:
            if not _one_try(_name(key), value):
                out.append({"field": field, "value": value, "kind": "second_try", "says": SAYS_TRY})
            continue
        near = difflib.get_close_matches(_name(key), known, 1, 0.75)
        out.append({"field": field, "value": value, "kind": "unknown_field",
                    "says": f"isn't a field that LearnerSim knows here, so it was ignored.{f' Did you mean `{near[0]}`?' if near else ''}"})


def _limit(ph, engine):
    """Why the phase's time limit does nothing, or None. engine None: nobody asks."""
    if not engine or not ph.get("time_budget_min"):
        return None
    act = ph.get("activity", "retrieval")
    return LIMIT_SKILLS.get(act) or (LIMIT_WORDS if engine == "facts" else None)


def _phases(phases, where, out, engine=None):
    for ph in phases or []:
        at = f"{where}.{ph.get('name', 'phase')}"
        _look(ph, "phase", at, out)
        for part in ("feedback", "mastery", "social"):
            _look(ph.get(part), part, f"{at}.{part}", out)
        why = _limit(ph, engine)
        if why:
            out.append({"field": f"{at}.time_budget_min", "value": ph["time_budget_min"], "kind": "time_limit", "says": SAYS_LIMIT + why})
        for f in ph.get("features") or []:
            if _name(f) in SECOND_TRY:
                out.append({"field": f"{at}.features", "value": f, "kind": "second_try", "says": SAYS_TRY})


def find(spec: dict, population_fields, engine=None) -> list:
    """Every field of the specification that nothing reads: [{field, value, kind, says}], in the order they stand. engine: 'facts' (word lists) or 'component' (skills), which decides where a time limit is kept; without it limits are left out."""
    out: list = []
    _look(spec, "the design", "", out)
    _look(spec.get("population"), "population", "population", out, tuple(population_fields))
    for part in ("content", "checks", "run"):
        _look(spec.get(part), part, part, out)
    own = (spec.get("run") or {}).get("example_time")
    if own is not None and engine == "facts":
        out.append({"field": "run.example_time", "value": own, "kind": "example_time", "says": "sets the time of a worked example. In word lists nothing takes time, so it was ignored."})
    for name, pack in (spec.get("packs") or {}).items():
        _look(pack, "pack", f"packs.{name}", out)
        _phases(pack.get("phases"), f"packs.{name}", out, engine)
    for arm in spec.get("arms") or []:
        at = f"arms.{arm.get('name')}"
        _look(arm, "arm", at, out)
        for use in arm.get("pattern") or []:
            _look(use, "pattern", f"{at}.pattern", out)
        _phases(arm.get("phases"), at, out, engine)
    return out


def lines(items: list) -> list:
    """One plain line for each, for the report and compile.py."""
    return [f"- `{i['field']}` ({i['value']}): {i['says']}" for i in items]


def render(items: list) -> list:
    """Lines of markdown for the top of the report. Nothing when nothing was ignored."""
    return [f"## {TITLE}", "", *lines(items), ""] if items else []
