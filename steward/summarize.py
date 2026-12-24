#!/usr/bin/env python3
"""Make a summary of learner data that is safe to share, on your own computer.

You hold data you cannot share. This script reads one CSV file on your machine and writes one small file of totals:
how many learners, their average, and how spread out they are, for everyone and for each group you name. Nothing is
sent anywhere. You read the file, then decide whether to share it. **Never send the CSV, or any row of it.**

    python3 steward/summarize.py example                      # try it first, on made-up data
    python3 steward/summarize.py make --input scores.csv --learner student_id --outcome score --by grade program \\
        --out my-summary.json
    python3 steward/summarize.py check my-summary.json        # read it back in plain words, and check it

What the script does to keep people out of the file:

  - each learner counts once: a learner's answers are averaged first, so one busy learner cannot dominate a number;
  - a group with fewer than 20 learners is left out, and so is a group where every learner has the same value (the
    average would then tell you each person's);
  - a group that could be worked out by subtraction is left out too. If only one small group is missing, taking the
    others from the total would give it back, so another group is left out with it; and no two published groups differ
    by fewer than 20 learners when one sits inside the other;
  - no lowest or highest value, no name, id, date or free text is written, and averages are rounded;
  - a column with more than 20 different values is refused as a group, since it is more likely an id or a list of
    schools than a group.

What it cannot do: it does not know whether a group's own label names a school or a person, or what your ethics
approval, contract or law allows. Read the labels, and ask the person who can say yes. Send one summary, once: two
slightly different ones can be subtracted from each other.

It reads the CSV with the data-request script's reader and uses its limit of 20 (requests/drq.py). Python 3.9 or later,
nothing to install.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "requests"))
from drq import MIN_LEARNERS, read_csv  # noqa: E402

FORMAT = "learnersim-summary-v1"
MAX_GROUPS, MAX_LABEL = 20, 40
ABOUT = {
    "title": "a short name for this summary",
    "learners": "who the learners are: ages or grades, setting, country",
    "outcome": "what the outcome is and how it was scored, for example: a 30-question math test, marked right or wrong",
    "groups": "what each group means, and how learners came to be in it (chosen, assigned by lottery, by teacher)",
    "permission": "who agreed that this summary may be public, for example: the district's research office, 3 May 2026",
    "added_by": "your GitHub name, or anonymous",
}
CELL = {"group", "learners", "average", "spread"}


def number(x, column):
    try:
        v = float(x)
    except ValueError:
        v = math.nan
    if not math.isfinite(v):
        raise SystemExit(f"The column '{column}' holds something that is not a number. Leave a missing value empty, and "
                         f"score words such as 'right' as 1 and 0 first.")
    return v


def withhold(groupings, everyone, value, small=MIN_LEARNERS):
    """{(column, label)} to leave out, so that every published group, and every difference between two published groups
    one inside the other, holds at least `small` learners who do not all have the same value.
    groupings: {column: {label: set of learners}}."""
    def unsafe(ids):
        return bool(ids) and (len(ids) < small or all_same(ids, value))
    cells = {(c, g): s for c, gs in groupings.items() for g, s in gs.items()}
    out = {k for k, s in cells.items() if unsafe(s)}
    while True:
        add = None
        for c, gs in groupings.items():
            shown = {g: s for g, s in gs.items() if (c, g) not in out}
            rest = everyone - set().union(*shown.values()) if shown else set()
            if unsafe(rest):  # the total less the published groups gives it back
                add = (c, min(shown, key=lambda g: (len(shown[g]), g)))
                break
        if add is None:
            live = sorted((k for k in cells if k not in out), key=lambda k: (len(cells[k]), k))
            for i, a in enumerate(live):
                if unsafe(everyone - cells[a]) or any(
                        cells[a] < cells[b] and unsafe(cells[b] - cells[a]) for b in live[i + 1:]):
                    add = a
                    break
        if add is None:
            return out
        out.add(add)


def average_and_spread(ids, value):
    xs = [value[i] for i in ids]
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / max(len(xs) - 1, 1))


def all_same(ids, value):
    return len({value[i] for i in ids}) == 1


def cell(name, ids, value):
    m, s = average_and_spread(ids, value)
    return {"group": name, "learners": len(ids), "average": float(f"{m:.3g}"), "spread": float(f"{s:.3g}")}


def label_problem(g):
    if len(g) > MAX_LABEL:
        return f"is longer than {MAX_LABEL} characters, so it may be something a person typed"
    if "@" in g or re.search(r"\d{5,}", g):
        return "looks like an email address, an id or a phone number"
    return None


def make(path, learner, outcomes, by):
    names = [learner, *outcomes, *by]
    if len(set(names)) != len(names):
        raise SystemExit("Name each column once: the learner, the outcomes and the groups must be different columns.")
    with open(path, newline="", encoding="utf-8-sig") as f:
        head = [h.strip() for h in next(csv.reader(f), [])]
    missing = [n for n in names if n not in head]
    if missing:
        raise SystemExit(f"No column named {', '.join(missing)}. The file's columns are: {', '.join(head)}.")
    raw = read_csv(path, names)
    for c in by:
        n = len({g.strip() for g in raw[c] if g.strip()})
        if n > MAX_GROUPS:
            raise SystemExit(f"'{c}' has {n} different values; a group column may have {MAX_GROUPS} at most. If it is an id, a "
                             f"school or a class, leave it out. If it is a number such as age, make bands first (8-9, 10-11).")
        for g in {g.strip() for g in raw[c]}:
            if label_problem(g):
                raise SystemExit(f"A value of '{c}' {label_problem(g)}. Rename it before you make a summary.")
    out = {"format": FORMAT, "about": dict.fromkeys(ABOUT, ""), "smallest_group": MIN_LEARNERS, "outcomes": []}
    for o in outcomes:
        got, groups = {}, {c: {} for c in by}
        for i, who in enumerate(raw[learner]):
            if not who.strip() or not raw[o][i].strip():
                continue
            got.setdefault(who, []).append(number(raw[o][i], o))
            for c in by:
                if raw[c][i].strip():
                    groups[c].setdefault(raw[c][i].strip(), set()).add(who)
        value = {w: sum(v) / len(v) for w, v in got.items()}
        everyone = set(value)
        if len(everyone) < MIN_LEARNERS:
            raise SystemExit(f"Only {len(everyone)} learners have a value for '{o}'. A summary needs at least {MIN_LEARNERS}, so "
                             f"none was written.")
        if all_same(everyone, value):
            raise SystemExit(f"Every learner has the same value for '{o}', so the average would give away each one. None was written.")
        hide = withhold(groups, everyone, value)
        rec = {"name": o, "everyone": cell("everyone", everyone, value), "by": []}
        for c in by:
            shown = {g: s for g, s in groups[c].items() if (c, g) not in hide}
            rec["by"].append({"column": c, "groups": [cell(g, shown[g], value) for g in sorted(shown)],
                              "left_out": len(groups[c]) - len(shown)})
        out["outcomes"].append(rec)
    return out


def problems(s, finished=True):
    """What is wrong with a summary file, in plain words. Only the fields make() writes are allowed."""
    if not isinstance(s, dict) or s.get("format") != FORMAT:
        return ["this is not a summary made by steward/summarize.py"]
    out = []
    extra = set(s) - {"format", "about", "smallest_group", "outcomes"}
    if extra:
        out.append(f"it holds fields the script never writes: {', '.join(sorted(extra))}. Take them out.")
    about = s.get("about") if isinstance(s.get("about"), dict) else {}
    if set(about) != set(ABOUT):
        out.append(f"'about' must hold exactly: {', '.join(ABOUT)}")
    for k, v in about.items():
        if finished and k in ABOUT and not str(v or "").strip():
            out.append(f"about: '{k}' is empty. Write {ABOUT[k]}.")
        if len(str(v)) > 600:
            out.append(f"about: '{k}' is longer than 600 characters. A sentence or two is enough.")

    def one(c, where):
        if not isinstance(c, dict) or set(c) != CELL:
            out.append(f"{where}: a group must hold exactly {', '.join(sorted(CELL))}, nothing else")
            return
        if label_problem(str(c["group"])):
            out.append(f"{where}: a label {label_problem(str(c['group']))}")
        if type(c["learners"]) is not int or c["learners"] < MIN_LEARNERS:
            out.append(f"{where}: a group rests on fewer than {MIN_LEARNERS} learners")
        for f in ("average", "spread"):
            if type(c[f]) not in (int, float) or not math.isfinite(c[f]):
                out.append(f"{where}: '{f}' is not a number")
        if c["spread"] == 0:
            out.append(f"{where}: every learner has the same value, which gives away each one")

    if not isinstance(s.get("outcomes"), list) or not s["outcomes"]:
        return out + ["it holds no outcome"]
    for o in s["outcomes"]:
        if not isinstance(o, dict) or set(o) != {"name", "everyone", "by"} or not isinstance(o["by"], list):
            out.append("each outcome must hold exactly: name, everyone, by")
            continue
        one(o["everyone"], f"{o['name']}, everyone")
        for b in o["by"]:
            if not isinstance(b, dict) or set(b) != {"column", "groups", "left_out"} or not isinstance(b["groups"], list):
                out.append(f"{o['name']}: each grouping must hold exactly: column, groups, left_out")
                continue
            if len(b["groups"]) > MAX_GROUPS:
                out.append(f"{o['name']} by {b['column']}: more than {MAX_GROUPS} groups")
            for c in b["groups"]:
                one(c, f"{o['name']} by {b['column']}")
    return out


def show(s):
    for o in s["outcomes"]:
        e = o["everyone"]
        print(f"\n{o['name']}: {e['learners']} learners, average {e['average']}, spread {e['spread']} "
              f"(the standard deviation between learners)")
        for b in o["by"]:
            print(f"  by {b['column']}:")
            for c in b["groups"]:
                print(f"    {c['group']:<20} {c['learners']:>6} learners   average {c['average']:<7} spread {c['spread']}")
            if b["left_out"]:
                print(f"    ({b['left_out']} group(s) left out to protect the people in them)")


def example_csv(path, seed=1):
    """300 made-up learners, four questions each; grade 6 has 9 learners, so it must be left out."""
    r = random.Random(seed)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["student_id", "grade", "program", "score"])
        for i in range(300):
            g, p = 6 if i < 9 else 3 + i % 3, "new" if i % 2 else "usual"
            for _ in range(4):
                w.writerow([f"s{i}", f"grade {g}", p, int(r.random() < .4 + .05 * (g - 3) + .08 * (p == "new"))])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0],
                                 epilog="Nothing is sent anywhere. Never share the CSV itself.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make", help="read your CSV and write the summary")
    m.add_argument("--input", required=True, help="the CSV file (it stays on your computer)")
    m.add_argument("--learner", required=True, help="the column that tells one learner from another; never written out")
    m.add_argument("--outcome", required=True, nargs="+", help="the columns holding a number to average")
    m.add_argument("--by", nargs="*", default=[], help="columns to group by, such as grade or program")
    m.add_argument("--out", required=True)
    c = sub.add_parser("check", help="read a summary back in plain words, and check it")
    c.add_argument("file")
    sub.add_parser("example", help="run on made-up data, to see what comes out")
    a = ap.parse_args(argv)
    if a.cmd == "check":
        s = json.loads(Path(a.file).read_text(encoding="utf-8"))
        bad = problems(s)
        for b in bad:
            print(f"- {b}")
        if bad:
            print("\nNOT READY: fix the points above.")
            return 1
        show(s)
        print("\nThe file passes. Before you send it, read the group names above: does any of them name a school or a person?")
        return 0
    if a.cmd == "example":
        with tempfile.TemporaryDirectory() as d:
            example_csv(Path(d) / "made-up.csv")
            s = make(Path(d) / "made-up.csv", "student_id", ["score"], ["grade", "program"])
        print("Made-up data: 300 learners. Grade 6 has only 9 of them, so it is left out. One more grade is left out with it:\n"
              "with every other grade shown, taking them from the total would give grade 6 back.")
        show(s)
        return 0
    s = make(a.input, a.learner, a.outcome, a.by)
    if problems(s, finished=False):
        raise SystemExit("The summary did not pass its own check, so none was written: " + "; ".join(problems(s, finished=False)))
    Path(a.out).write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    show(s)
    print(f"\nWrote {a.out}. Nothing has been sent. Next: open it in a text editor, fill in the six lines under \"about\", then run\n"
          f"    python3 steward/summarize.py check {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
