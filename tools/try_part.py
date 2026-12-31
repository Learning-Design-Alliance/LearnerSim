#!/usr/bin/env python3
"""Put your own part into the simulator, on your own computer, and see what changes and where.

    python3 tools/try_part.py contributing/parts/my_part.py                      check it, then run small schools with and without it
    python3 tools/try_part.py contributing/parts/my_part.py --quick              the checks only, no schools
    python3 tools/try_part.py contributing/parts/my_part.py --size 0.3           run the schools at another size of your setting
    python3 tools/try_part.py contributing/parts/my_part.py --beside OTHER.py    does it do the same when another part is in too?
    python3 tools/try_part.py --sheets                                           do the part sheets still match the simulator's code?

What it does, in order (the bars in contributing/parts/README.md):

  1 PLUGS      the file has what a part needs, and takes and gives what the part's sheet says
  2 PROMISES   the sheet's promises hold for every input tried. Hypothesis looks for one that breaks them and shows the simplest
  3 OFF        with your setting at OFF, a school of 300 learners over 50 school days is the same to the last digit: every record of
               every learner, every answer, every random number still to come
  4 DIFFERS    eight schools of 300 learners live through 60 school days and a test two months later, once without your part and once
               with it, from the same random numbers. The table says which results move, by how much, and how that varies by school
  5 SOURCE     the file names a source, or says NONE

It changes no file. It shows what follows IF people were as your part says. It cannot show that they are.
"""
from __future__ import annotations

import argparse
import ast
import difflib
import importlib.util
import inspect
import multiprocessing
import os
import re
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ["OVERRIDE"], os.environ["OMP_NUM_THREADS"] = "", "1"  # before numpy and the simulator are read, here and in every worker
ROOT = Path(__file__).resolve().parents[1]
SHEETS = ROOT / "contributing" / "parts" / "sheets"
INSTALL = "python3 -m pip install -r model/requirements.txt -r checks/requirements-spec.txt"
sys.path[:0] = [str(ROOT / "model"), str(ROOT / "tools")]
try:
    import numpy as np
    import yaml
    from hypothesis import HealthCheck, Phase, Verbosity, given, settings
    from hypothesis import strategies as st
except ImportError as e:
    sys.exit(f"This needs '{e.name}'. Install the versions the model uses:\n  {INSTALL}")
import part_plugs as P  # noqa: E402

LEARNERS, OFF_DAYS, DAYS, WAIT, GROUPS = 300, 50, 60, 60, 8  # a group is a school of 10 classes of 30
SURE = 5.0  # a result "moves" when its mean over the schools is this many standard errors from 0. With the same model in both runs and other
#             random numbers in the second, about one table in forty then said "moves" somewhere (at 3 standard errors, one in five)
MAY_IMPORT = {"numpy", "math", "scipy", "__future__"}
RULES = {"never_rises": ("as",), "never_falls": ("as",), "at": ("where", "gives"), "same_as": ("this", "that", "gives"),
         "keeps_present": ("where",),
         "steps_multiply": ("start", "end")}

# what the table shows: (name, unit, smallest change worth a word)
OUTCOMES = {
    "right": ("Practice questions answered right", "in 100", .1),
    "answered": ("Practice questions answered", "a week each", .05),
    "help": ("Practice questions with help", "in 100", .1),
    "rushed": ("Quick guesses", "in 100", .1),
    "stopped": ("Days on which a learner gave up", "in 100", .1),
    "seconds": ("Time spent on a question", "seconds", .1),
    "skill": ("Skill on what was taught", "in 100 of the most they can reach", .1),
    "test": ("A mathematics test on the last day", "in 100", .1),
    "later": ("The same test two months later, no practice between", "in 100", .1),
    "memory": ("Memory for the very questions practised, two months later", "in 100", .1),
}


class Broken(Exception):
    """Something the author of a part can put right. The text is shown as it stands."""


def num(v):
    """A number for a reader: short, but never rounded onto a limit that it has passed."""
    v = float(v)
    s = f"{v:.4g}"
    return s if float(s) == v or abs(float(s) - v) > 1e-3 * abs(v) or float(s) not in (0, 1) else repr(v)


def limits(m, s):
    """What a part's file, or else its sheet, says of its own limits. These lines are optional and shown as they stand."""
    said = [("Where the part itself holds, by its file", m.ABOUT.get("holds_for")),
            ("Never checked", m.ABOUT.get("never_checked") or s.get("never_checked")), ("In doubt", m.ABOUT.get("doubt"))]
    return "".join(f"\n  {word}: {' '.join(str(text).split())}." for word, text in said if text)


def plain(x):
    return ", ".join(f"{k} = {num(np.ravel(v)[0])}" for k, v in x.items())


# ------------------------------------------------------------------------------------------------------------------- the sheets
def sheet_of(name):
    names = sorted(p.stem for p in SHEETS.glob("*.yaml"))
    if name not in names:
        near = difflib.get_close_matches(str(name), names, 1)
        raise Broken(f"ABOUT: there is no part called '{name}'" + (f"; did you mean '{near[0]}'?" if near else "")
                     + f". The parts that can be swapped are: {', '.join(names)}")
    return yaml.safe_load((SHEETS / f"{name}.yaml").read_text(encoding="utf-8"))


def sheet_problems(name, W, seen=None):
    """Where a sheet and the code no longer agree, as sentences. seen: {name: (lowest, highest)} from a run."""
    out, plug = [], P.PLUGS.get(name)
    if plug is None:
        return ["tools/part_plugs.py has no plug of this name"]
    s = sheet_of(name)
    for k in ("part", "name", "mechanism", "does", "code", "one_value_for", "takes", "gives", "not_touched", "promises", "holds_for",
              "rests_on", "rivals", "tell_apart"):
        if not s.get(k):
            out.append(f"the line '{k}' is missing or empty")
    if out:
        return out
    if s["part"] != name:
        out.append("'part' is not the file's name")
    ids = {e["id"] for e in yaml.safe_load((ROOT / "model/plain_names.yaml").read_text(encoding="utf-8"))["entries"] if e["kind"] == "mechanism"}
    if s["mechanism"] not in ids:
        out.append(f"no mechanism is called '{s['mechanism']}'")
    holder, f = P.home(W, plug.function)
    if s["code"]["function"] != plug.function or not hasattr(holder, f):
        return out + [f"the function {s['code']['function']} is not the plug's, or is no longer in model/world.py"]
    real = list(inspect.signature(getattr(holder, f)).parameters)
    if real != list(plug.arguments) or real != s["code"]["arguments"]:
        out.append(f"{plug.function} takes ({', '.join(real)}) in the code, ({', '.join(s['code']['arguments'])}) in the sheet and "
                   f"({', '.join(plug.arguments)}) in tools/part_plugs.py")
    if list(s["takes"]) != ["present", *plug.takes]:
        out.append(f"the sheet hands on {', '.join(s['takes'])}; the plug hands on {', '.join(('present', *plug.takes))}")
    for k, v in {**s["takes"], "what it gives": s["gives"]}.items():
        if not {"means", "unit", "from", "to"} <= set(v) or not v["from"] < v["to"]:
            out.append(f"'{k}' needs 'means', 'unit', 'from' and 'to', and 'from' below 'to'")
    for r in s["promises"]:
        if r.get("rule") not in RULES or not r.get("says") or not set(RULES[r["rule"]]) <= set(r):
            out.append(f"the promise '{r.get('says')}' is not one of the kinds this tool can check")
    for x in s["rests_on"] if isinstance(s["rests_on"], list) else []:
        if not re.fullmatch(r"10\.\d{4,9}/\S+", str(x.get("doi"))) or not x.get("says"):
            out.append("each source under 'rests_on' needs a 'doi' and 'says'; or write rests_on: NONE")
    for k, (low, high) in (seen or {}).items():
        lim = s["takes"][k]
        if low < lim["from"] or high > lim["to"]:
            out.append(f"the simulator hands on {k} from {num(low)} to {num(high)}; the sheet says {num(lim['from'])} to {num(lim['to'])}")
    return out


# ---------------------------------------------------------------------------------------------------------- a contributor's file
def load(path):
    """(the file as a module, its sheet), or Broken with what to write. The file's text is read before any of it is run."""
    p = Path(path).resolve()
    if p.suffix != ".py" or not p.is_file():
        raise Broken(f"{path} is not a Python file I can find. Start with:  cp contributing/parts/example_lasting_share.py contributing/parts/my_part.py")
    src = p.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        raise Broken(f"line {e.lineno}: Python cannot read this line ({e.msg})") from None
    if not (ast.get_docstring(tree) or "").strip():
        raise Broken("the file does not start with a description. Say your idea in plain words between three quotation marks")
    for n in ast.walk(tree):
        mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or "."] if isinstance(n, ast.ImportFrom) else []
        for m in mods:
            if m.split(".")[0] not in MAY_IMPORT:
                raise Broken(f"line {n.lineno}: a part may import numpy, scipy and math only, not '{m}'. It works from what its sheet hands it")
    spec = importlib.util.spec_from_file_location(f"part_{p.stem}", p)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except Exception as e:  # noqa: BLE001  any error in the file is the finding
        raise Broken(where(e, p)) from None
    for need, what in (("ABOUT", "what the part is and who added it"), ("part", "your rule, a function"), ("OFF", "the size at which it is the model's own part"),
                       ("ON", "the size to try"), ("SIZES", "the smallest and largest size allowed")):
        if not hasattr(m, need):
            raise Broken(f"'{need}' is missing ({what}). Copy it from contributing/parts/example_lasting_share.py")
    for k, what in (("name", "a few plain words"), ("part", "which part it replaces"), ("added_by", 'your GitHub name, or "anonymous"'),
                    ("sources", 'a list of DOIs, or "NONE"'), ("measure", "what somebody could measure to tell your part from the present one")):
        if not m.ABOUT.get(k):
            raise Broken(f"ABOUT: '{k}' is empty. Write {what}")
    if m.ABOUT["sources"] != "NONE" and not (isinstance(m.ABOUT["sources"], (list, tuple))
                                             and all(re.fullmatch(r"10\.\d{4,9}/\S+", str(d)) for d in m.ABOUT["sources"])):
        raise Broken('ABOUT: \'sources\' should be a list of DOIs such as ["10.1037/0096-3445.113.1.1"], or "NONE", which is an honest answer')
    try:
        low, high = map(float, m.SIZES)
        fits = low <= float(m.OFF) <= high and low <= float(m.ON) <= high and m.OFF != m.ON
    except (TypeError, ValueError):
        fits = False
    if not fits:
        raise Broken("SIZES should be two numbers, the smallest and the largest size, with OFF and ON between them and OFF not equal to ON")
    s = sheet_of(m.ABOUT["part"])
    want, have = [*s["takes"], "size"], list(inspect.signature(m.part).parameters)
    if have != want:
        raise Broken(f"your function should start:  def part({', '.join(want)}):\n  yours has ({', '.join(have)}). The sheet {s['part']}.yaml says what each one is")
    m.__path = p
    return m, s


def where(e, path):
    """An error in words: its kind, and the line of the contributor's own file. Never a line of the simulator."""
    own = [f for f in traceback.extract_tb(e.__traceback__) if Path(f.filename).resolve() == Path(path).resolve()]
    kind = type(e).__name__
    if not own:
        return f"the simulator stopped with your part in it ({kind}). Look at what your part gives back: its sheet says what is allowed"
    hint = ""
    if "truth value of an array" in str(e):
        hint = "\n  A part gets many learners at once, so 'if' does not work on them. Write np.where(condition, this, that)"
    elif "read-only" in str(e):
        hint = "\n  A part may not change what it is handed. Work out a new value and return that"
    return f"line {own[-1].lineno}: {own[-1].line}\n  Python says: {kind}: {str(e)[:200]}{hint}"


def asker(m, s, size, record=None):
    """The part as the simulator sees it: hands on arrays that cannot be written to, and checks what comes back."""
    lim = s["gives"]

    def ask(present, **x):
        was = np.asarray(present)
        arrays = np.broadcast_arrays(was, *x.values())
        flat = [np.array(a, dtype=float).ravel() for a in arrays]
        for a in flat:
            a.setflags(write=False)
        case = dict(zip(["present", *x], flat))
        if record is not None:
            record(case)
        try:
            with np.errstate(all="ignore"):
                out = np.asarray(m.part(*flat, size), dtype=float)
        except Exception as e:  # noqa: BLE001
            raise Broken(where(e, m.__path)) from None
        if out.shape != flat[0].shape:
            raise Broken(f"your part was asked about {flat[0].size} at once and gave back {out.size}. It should give one value for {s['one_value_for']}")
        wide = 1e-12 * max(1.0, abs(lim["from"]), abs(lim["to"]))  # looser than the sheet's limits by rounding alone
        bad = ~np.isfinite(out) | (out < lim["from"] - wide) | (out > lim["to"] + wide)
        if bad.any():
            j = int(np.flatnonzero(bad)[0])
            raise Broken(f"it must give {lim['means']}, from {num(lim['from'])} to {num(lim['to'])} ({lim['unit']}). It gave {num(out[j])} for\n  "
                         f"{plain({k: v[j] for k, v in case.items()} | {'size': size})}")
        return out.astype(was.dtype if was.dtype.kind == "f" else float).reshape(arrays[0].shape)
    return ask


# ---------------------------------------------------------------------------------------------------------------- the promises
def promises(m, s, W, examples=200):
    """[(the promise in words, None or what broke it)]. Hypothesis tries `examples` cases for each, the awkward ones first."""
    plug, takes = P.PLUGS[s["part"]], s["takes"]
    quiet = settings(max_examples=examples, deadline=None, derandomize=True, database=None, report_multiple_bugs=False, verbosity=Verbosity.quiet,
                     suppress_health_check=list(HealthCheck), phases=(Phase.explicit, Phase.generate, Phase.target, Phase.shrink))
    sizes = st.floats(float(m.SIZES[0]), float(m.SIZES[1]))
    free = [k for k in takes if k != "present" or plug.present is None]

    @st.composite
    def cases(draw, n=1):
        rows = []
        for _ in range(n):  # settles: draws n made-up learners; nothing is searched for
            x = {}
            for k in free:
                low = max(float(takes[k]["from"]), x.get(takes[k].get("not_below"), -np.inf))
                x[k] = float(draw(st.integers(int(low), int(takes[k]["to"])))) if takes[k].get("whole") else draw(st.floats(low, float(takes[k]["to"])))
            rows.append(x)
        return {k: np.array([r[k] for r in rows]) for k in free}

    def give(x, size):
        with np.errstate(all="ignore"):
            present = x["present"] if plug.present is None else plug.present(W, x)
        return asker(m, s, size)(present, **{k: v for k, v in x.items() if k != "present"})

    def close(a, b):  # equal but for rounding: 1e-9 of the size is far above it and far below anything a table shows
        return bool(np.all(np.abs(a - b) <= 1e-9 * np.maximum(1.0, np.abs(b))))

    def test(says, body, *strategies):
        try:
            quiet(given(*strategies)(body))()
        except Broken as e:
            return says, str(e)
        return says, None

    def in_range(x, size):
        give(x, size)

    def alone(x, size):
        together = give(x, size)
        for j in range(len(together)):
            one = give({k: v[[j]] for k, v in x.items()}, size)
            if not close(one, together[[j]]):
                raise Broken(f"asked about one learner it gave {num(one[0])}, and {num(together[j])} for the same learner among three, with\n  "
                             f"{plain({k: v[j] for k, v in x.items()} | {'size': size})}")

    def twice(x, size):
        a, b = give(x, size), give(x, size)
        if a.tobytes() != b.tobytes():
            raise Broken(f"asked twice, it gave {num(a[0])} and then {num(b[0])}, with\n  {plain(x | {'size': size})}\n  A part draws no random numbers")

    def off(x):
        a = give(x, float(m.OFF))
        with np.errstate(all="ignore"):
            b = x["present"] if plug.present is None else plug.present(W, x)
        if a.tobytes() != np.asarray(b, float).tobytes():
            raise Broken(f"with size = OFF it gave {float(a[0])!r}, and the model's own part gives {float(np.ravel(b)[0])!r}, with\n  {plain(x)}")

    lim = s["gives"]
    out = [test(f"It always gives {lim['means']}, from {num(lim['from'])} to {num(lim['to'])}.", in_range, cases(), sizes)]
    if out[0][1]:
        return out  # every other promise would report the same fault
    out += [test("The same case gives the same answer.", twice, cases(), sizes),
            test("A learner's value does not depend on who else is asked about.", alone, cases(3), sizes),
            test("With your setting at OFF it is the model's own part, to the last digit.", off, cases())]
    for r in s["promises"]:  # each body runs before the loop goes on, so it may read r, k and up
        if r["rule"] in ("never_rises", "never_falls"):
            k, up = r["as"], r["rule"] == "never_falls"

            def body(x, y, size):
                floor = x.get(takes[k].get("not_below"), -np.inf)
                lo, hi = np.maximum(np.minimum(x[k], y[k]), floor), np.maximum(np.maximum(x[k], y[k]), floor)
                a, b = give(x | {k: lo}, size), give(x | {k: hi}, size)
                wrong = (a - b if up else b - a) > 1e-12 * np.maximum(1.0, np.abs(a))
                if wrong.any():
                    rest = {n: v for n, v in x.items() if n != k} | {"size": size}
                    raise Broken(f"with {k} = {num(lo[0])} it gave {num(a[0])}, and with {k} = {num(hi[0])} it gave {num(b[0])}"
                                 + (f", when\n  {plain(rest)}" if rest else ""))
            out.append(test(r["says"], body, cases(), cases(), sizes))
        elif r["rule"] in ("at", "same_as"):
            def body(x, size):
                x = dict(x)
                if r["rule"] == "at":
                    x |= {k: np.array([float(v)]) for k, v in r["where"].items()}
                else:
                    x[r["that"]] = x[r["this"]]
                a = give(x, size)
                if not close(a, np.array([float(r["gives"])])):
                    raise Broken(f"it gave {num(a[0])}, not {num(r['gives'])}, with\n  {plain(x | {'size': size})}")
            out.append(test(r["says"], body, cases(), sizes))
        elif r["rule"] == "keeps_present":
            def body(x, size):
                x = x | {k: np.array([float(v)]) for k, v in r["where"].items()}
                with np.errstate(all="ignore"):
                    own = np.asarray(x["present"] if plug.present is None else plug.present(W, x), float)
                a = give(x, size)
                if not close(a, own):
                    raise Broken(f"it gave {num(a[0])}, and the model's own part gives {num(own[0])}, with\n  {plain(x | {'size': size})}")
            out.append(test(r["says"], body, cases(), sizes))
        elif r["rule"] == "steps_multiply":
            def body(x, share, size):
                a, c = x[r["start"]], x[r["end"]]
                b = np.clip(a + share * (c - a), a, c)
                whole = give(x, size)
                parts = give(x | {r["end"]: b}, size) * give(x | {r["start"]: b}, size)
                if not close(parts, whole):
                    raise Broken(f"the whole wait in one step gave {num(whole[0])}, and in two steps, stopping at day {num(b[0])}, {num(parts[0])}, with\n  "
                                 f"{plain(x | {'size': size})}\n  If you mix the present part with your own, multiply here instead of adding:  present ** (1 - size) * yours ** size")
            out.append(test(r["says"], body, cases(), st.floats(0, 1), sizes))
    return out


# --------------------------------------------------------------------------------------------------------------- the simulator
def simulator():
    os.chdir(ROOT / "model")
    import world as W
    W.N_LEARNERS = LEARNERS
    return W


def records(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"answers: {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    return out | {"the random numbers still to come": repr(w.rng.bit_generator.state)}


def off_world(path):
    """Every record of a school after OFF_DAYS days, a wait and a test. path: a part, plugged in at OFF; None: the model alone."""
    try:
        W, asks, seen, count = simulator(), {}, {}, [0]
        if path:
            m, s = load(path)

            def record(case):
                count[0] += 1
                for k, v in case.items():
                    if v.size:
                        a, b = seen.get(k, (np.inf, -np.inf))
                        seen[k] = (min(a, float(v.min())), max(b, float(v.max())))
            asks = {s["part"]: asker(m, s, float(m.OFF), record)}
        with P.plugged_in(W, asks):
            w = W.build(3)
            for _ in range(OFF_DAYS):
                W.school_day(w)
            later = W.branch(w)
            W.decay_to(later, W.calendar(later.day) + WAIT)
            t = W.test_score(later, W.MATHS, form=5)
        return records(w) | {f"two months later: {k}": v for k, v in records(later).items()} | {"the test": t.tobytes()}, seen, count[0], None
    except Broken as e:
        return {}, {}, 0, str(e)
    except Exception as e:  # noqa: BLE001  the kind only: a traceback would print the simulator's lines
        return {}, {}, 0, where(e, path or __file__)


def group(job):
    """One school of learners, once. job: (seed, ((part's file, size), ...), stream). Returns (the outcomes, None) or (None, the error)."""
    seed, parts, stream = job
    path = parts[-1][0] if parts else __file__
    try:
        W, asks = simulator(), {}
        for path, size in parts:
            m, s = load(path)
            asks[s["part"]] = asker(m, s, float(m.ON) if size is None else size)
        with P.plugged_in(W, asks):
            w = W.build(seed)
            for _ in range(DAYS):
                # each morning both runs take up the same random numbers again, so that one extra draw does not shuffle all later days
                w.rng = np.random.default_rng([seed, 5501, stream, w.day])
                W.school_day(w)
            later = W.branch(w)
            W.decay_to(later, W.calendar(later.day) + WAIT)
            tests = []
            for x in (W.branch(w), later):
                x.rng = np.random.default_rng([seed, 5502, stream])
                tests.append(W.test_score(x, W.MATHS, form=70_000 + seed).mean())
            met = later.stab > 0
            memory = W.retrievability(later.stab[met].astype(float), (W.calendar(later.day) + WAIT - later.rev_day[met]).astype(float)).mean()
        log = W.logs(w)
        days = w.prac_days.sum()
        taught = [k for k in range(w.theta.shape[1]) if (w.last_prac[:, k] >= 0).any()]
        return {"right": 100 * log["correct"].mean(), "answered": len(log["correct"]) / LEARNERS / (DAYS / 5),
                "help": 100 * (log["help"] > 0).mean(), "rushed": 100 * (log["guess"] > 0).mean(),
                "stopped": 100 * w.quit_days.sum() / days, "seconds": log["rt"].mean(),
                "skill": 100 * (w.theta / w.limit())[:, taught].mean(), "test": 100 * tests[0], "later": 100 * tests[1], "memory": 100 * memory}, None
    except Broken as e:
        return None, str(e)
    except Exception as e:  # noqa: BLE001
        return None, where(e, path)


def verdict(d, least):
    """(mean, lowest, highest, 'moves' | 'too small to matter' | 'no clear change') of the schools' differences d."""
    d = np.asarray(d, float)
    mean, se = d.mean(), d.std(ddof=1) / np.sqrt(len(d))
    word = "no clear change" if abs(mean) <= SURE * se or mean == 0 else "moves" if abs(mean) >= least else "too small to matter"
    return mean, d.min(), d.max(), word


def table(without, having, size_note):
    print(f"\nWHAT CHANGES, {size_note}")
    print(f"  {'':<70}{'on average':>11}   {'lowest and highest school'}")
    moved = []
    for word in ("moves", "too small to matter", "no clear change"):
        rows = []
        for k, (name, unit, least) in OUTCOMES.items():
            mean, low, high, w = verdict([b[k] - a[k] for a, b in zip(without, having)], least)
            if w == word:
                rows.append(f"    {name + ', ' + unit:<68}{mean:>+11.2f}   {low:+.2f} to {high:+.2f}")
                moved += [name] if w == "moves" else []
        if rows:
            print({"moves": "  Moves:", "too small to matter": "  Moves by too little to matter:", "no clear change": "  No clear change:"}[word])
            print("\n".join(rows))
    return moved


def pool():
    return ProcessPoolExecutor(max(1, min(8, os.cpu_count() or 1)), mp_context=multiprocessing.get_context("spawn"))


# ------------------------------------------------------------------------------------------------------------------- commands
def check_sheets():
    W, bad, names = simulator(), 0, sorted(p.stem for p in SHEETS.glob("*.yaml"))
    for lost in sorted(set(P.PLUGS) - set(names)):
        print(f"NEEDS WORK  {lost}\n    - it has a plug in tools/part_plugs.py and no sheet")
        bad += 1
    with pool() as workers:
        seen = dict(zip(names, workers.map(seen_in_a_run, names)))
    for name in names:
        ranges, asked, moved = seen[name]
        found = sheet_problems(name, W, ranges)
        if not found and not asked:
            found = [f"in {OFF_DAYS} school days the simulator never asked this part, so a part put here would change nothing"]
        if moved:
            found.append("putting the plug in changes the model although it hands the model's own values back")
        print(f"{'NEEDS WORK' if found else 'ok        '}  {name}")
        for f in found:
            print(f"    - {f}")
        bad += bool(found)
    return 1 if bad else 0


def seen_in_a_run(name):
    """(what the simulator hands this plug in a run, how often it asks, whether the plug itself changes anything)"""
    W, seen, count, states = simulator(), {}, [0], []
    if name not in P.PLUGS:
        return {}, 0, False

    def ask(present, **x):
        count[0] += 1
        for k, v in {"present": present, **x}.items():
            v = np.asarray(v, float)
            if v.size:
                a, b = seen.get(k, (np.inf, -np.inf))
                seen[k] = (min(a, float(v.min())), max(b, float(v.max())))
        return present
    for asks in ({}, {name: ask}):
        with P.plugged_in(W, asks):
            w = W.build(3)
            for _ in range(OFF_DAYS):
                W.school_day(w)
            W.decay_to(w, W.calendar(w.day) + WAIT)
        states.append(records(w))
    return seen, count[0], states[0] != states[1]


def try_one(a):
    t0 = time.time()
    m, s = load(a.file)
    size = float(m.ON) if a.size is None else a.size
    if not m.SIZES[0] <= size <= m.SIZES[1]:
        raise Broken(f"--size {num(size)} is outside your SIZES, {num(m.SIZES[0])} to {num(m.SIZES[1])}")
    beside = None
    if a.beside:
        try:
            beside, bs = load(a.beside)
        except Broken as e:
            raise Broken(f"{a.beside}: {e}") from None
        if bs["part"] == s["part"]:
            raise Broken(f"both files replace '{s['part']}', so they cannot be in at the same time")
    print(f"{m.ABOUT['name']}\n  replaces: {s['name']} ({s['part']})\n")
    print("1 It plugs in: yes. It takes and gives what the sheet says.")
    results = promises(m, s, simulator())
    broken = [(says, why) for says, why in results if why]
    print(f"2 Its promises hold: {'NO' if broken else 'yes, for every input tried'}.")
    for says, why in results:
        print(f"    {'BROKEN' if why else 'holds '}  {says}")
        if why:
            print("            " + why.replace("\n", "\n            "))
    if broken:
        print("\nPut that right first, then run this again. The schools were not run.")
        return 1
    seeds = range(1, GROUPS + 1)
    mine, other = (str(m.__path), size), (str(beside.__path), None) if beside else None
    arms = [(), (mine,)] + ([(other,), (other, mine)] if beside else [])
    with pool() as workers:
        off = [workers.submit(off_world, p) for p in (None, str(m.__path))]
        runs = [] if a.quick else [[workers.submit(group, (seed, arm, 0)) for seed in seeds] for arm in arms]
        (plain_world, _, _, e1), (with_off, seen, asked, e2) = (f.result() for f in off)
        runs = [[f.result() for f in arm] for arm in runs]
    for err in [e1, e2, *(e for arm in runs for _, e in arm)]:
        if err:
            raise Broken(err)
    stale = sheet_problems(s["part"], simulator(), seen)
    if stale:
        raise Broken("the part's sheet and the simulator no longer agree. That is not your fault: please report it.\n  " + "\n  ".join(stale))
    differ = [k for k in plain_world if plain_world[k] != with_off.get(k)]
    print(f"3 Off means unchanged: {'NO' if differ else 'yes'}. "
          + (f"{len(differ)} of {len(plain_world)} records differ, first: {', '.join(differ[:3])}." if differ else
             f"{LEARNERS} learners, {OFF_DAYS} school days: all {len(plain_world)} records are the same to the last digit, and your part was asked {asked:,} times."))
    if differ:
        return 1
    source = "it says NONE, which is an honest answer" if m.ABOUT["sources"] == "NONE" else ", ".join(m.ABOUT["sources"])
    if a.quick:
        print(f"4 It differs where somebody could measure it: not looked at (--quick).\n5 It rests on a source: {source}.")
        return 0
    got = [[r for r, _ in arm] for arm in runs]
    moved = table(got[0], got[1], f"with your setting at {num(size)} ({GROUPS} schools of {LEARNERS} learners, {DAYS} school days)")
    print(f"\n4 It differs somewhere: {'yes' if moved else 'not in these schools'}. You say it could be measured like this: {m.ABOUT['measure']}")
    if not moved:
        print("    Nothing here moved clearly. Try a larger --size. If your part shows only after years, or only in learners who are not in these\n"
              "    schools, that is no fault: say so under 'measure'.")
    print(f"5 It rests on a source: {source}.")
    if beside:
        print(f"\nBESIDE ANOTHER PART: {beside.ABOUT['name']} ({bs['part']})\n  What your part does with the other one in, less what it does alone.")
        clash = [n for k, (n, _, least) in OUTCOMES.items()
                 if verdict([(d[k] - c[k]) - (b[k] - x[k]) for x, b, c, d in zip(*got)], least)[3] == "moves"]
        for k, (n, unit, least) in OUTCOMES.items():
            if n in clash:
                mean, low, high, _ = verdict([(d[k] - c[k]) - (b[k] - x[k]) for x, b, c, d in zip(*got)], least)
                print(f"    {n + ', ' + unit:<68}{mean:>+11.2f}   {low:+.2f} to {high:+.2f}")
        print("  Those results depend on both. Say so in your pull request." if clash else "  No clear difference on any result: here it does the same beside the other as alone.")
    print(f"""
WHAT THIS CANNOT SHOW
  That people learn like this. The table says what would follow if they did, in this simulator, for learners it was built for
  ({s['holds_for']}).{limits(m, s)}
  "No clear change" means that these {GROUPS} schools could not tell, not that there is none.
  Both runs start each day from the same random numbers. After the first answer that differs, chance differs a little too.
Not done here: 6, a longer run beside all the other parts on the shelf, and 7, forecasting results nobody here has seen, which only the
maintainers can run. contributing/parts/README.md says what each bar means. ({time.time() - t0:.0f} seconds)""")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--quick", action="store_true", help="the checks only, no schools")
    ap.add_argument("--size", type=float, help="the size of your setting to run the schools at (default: ON in your file)")
    ap.add_argument("--beside", metavar="OTHER.py", help="run your part with another part in, too")
    ap.add_argument("--sheets", action="store_true", help="check the part sheets against the code")
    a = ap.parse_args()
    if a.sheets:
        return check_sheets()
    if not a.file:
        ap.print_usage()
        print("Name a part, such as contributing/parts/example_lasting_share.py")
        return 2
    a.file, a.beside = str(Path(a.file).resolve()), a.beside and str(Path(a.beside).resolve())
    try:
        return try_one(a)
    except Broken as e:
        print(f"NEEDS WORK  {e}")
        return 1
    except Exception as e:  # noqa: BLE001  the kind only: a traceback could print the simulator's lines
        print(f"NEEDS WORK  {where(e, a.file)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
