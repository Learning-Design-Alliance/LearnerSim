"""Whose results these are, where a design asks for learners, a subject or a way of teaching that LearnerSim doesn't have.

The design runs all the same, on what there is: the learners of a simulated school year, their maths skills, and a class with a teacher. An age of 35
gives exactly the numbers of 10. So the report says it first and again over every table, and the output holds it as `ran_instead`: people could take a
child's results for an adult's. No run is refused, because whoever is refused can type 10 and get the same numbers with no warning.

`find(...)` reads the specification and the code, never a run. The ages come from the code: `STARTS` in compile.py says where a design can start, and
world.py's own `age()` says how old the simulated learners are then. Give STARTS a year with real adults and the sentence goes away for them.
An age counts in whole years, as people say it: somebody of 10.4 is 10.
"""
from __future__ import annotations

import ast
import math
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

WORLD = Path(__file__).resolve().parent.parent / "world.py"


@lru_cache(maxsize=None)
def _world_age():
    """world.py's age() and the length of a school year in its days, read from its text: evaluate.install must be the first to import world.py."""
    ns = {}
    for node in ast.parse(WORLD.read_text()).body:
        name = getattr(node, "name", None) or (node.targets[0].id if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) else None)
        if name in ("SCHOOL_DAYS", "NO_AGE_INPUT"):
            ns[name] = ast.literal_eval(node.value)
        elif name == "age":
            node.args.args[0].annotation = None
            exec(compile(ast.Module([node], []), str(WORLD), "exec"), ns)  # noqa: S102 (this repository's own function)
    return ns["age"], ns["SCHOOL_DAYS"] // 2  # SCHOOL_DAYS is the two years of one cycle


def year_ages(start: dict) -> tuple:
    """How old the learners are when the school year of this start begins and when it ends."""
    age, days = _world_age()
    cycle = start.get("cycle", 0)
    first = start["day"] // days * days
    return tuple(float(age(SimpleNamespace(cycle=cycle, day=d))) for d in (first, first + days))


def covered(starts, asked: float) -> bool:
    """Is the age asked for one that the learners of some start have, in whole years?"""
    return any(math.floor(a) <= math.floor(asked) < b for a, b in map(year_ages, starts))


def _years(x) -> str:
    return f"{x:g}"


def find(ages, subject, setting, engine: str, start: dict, starts, maths: bool) -> list:
    """What ran in place of what the design asks for: [{kind, says}], kind `age`, `subject` or `setting`. start: the one this design runs from;
    starts: every start a design of this kind can have. maths: is the subject school maths."""
    lo, hi = (ages, ages) if isinstance(ages, (int, float)) else (min(ages), max(ages))
    out = []
    if not covered(starts, (lo + hi) / 2):
        asked = _years(lo) if lo == hi else f"{_years(lo)} to {_years(hi)}"
        here = " for word lists" if engine == "facts" else ""
        out.append({"kind": "age", "says": f"These are the learners of a {round(sum(year_ages(start)) / 2)}-year-old's school year. "
                                           f"LearnerSim has no learners aged {asked}{here}."})
    if engine != "facts" and not maths:
        out.append({"kind": "subject", "says": f"The subject asked for is {subject}, but this ran on LearnerSim's maths skills."})
    if setting == "self_paced":
        out.append({"kind": "setting", "says": "The course asked for is self-paced, but this ran " + (
            "on days fixed beforehand, the same for every learner." if engine == "facts" else "as a class with a teacher, on days fixed beforehand.")})
    return out


def text(items) -> str:
    return " ".join(i["says"] for i in items or [])


def render(items) -> list:
    """The report's first sentence, and the words over each table. Nothing where the design got what it asks for."""
    return [f"**{text(items)}**", ""] if items else []
