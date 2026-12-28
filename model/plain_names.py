"""Plain names: a short friendly name and a one- or two-sentence definition for every id a reader meets.

    python3 plain_names.py --check          exit 1 if a registry holds an id with no plain entry, an entry has no
                                            registry id, a held-out target has an entry, an entry breaks a style rule, or
                                            an unpublished study's target says which way it came out
    python3 plain_names.py --show ID ...    print entries, with where each comes from
    python3 plain_names.py --json           every id, held-out targets included, as one JSON object for a page to read

The source is plain_names.yaml, one entry per id:
  id     as the registry or the code spells it
  kind   constant | switch | target | mechanism | battery | model. A switch turns a form on or chooses between forms.
  part   what part of learning it concerns, a key of `parts`
  name   2 to 6 plain words, unique, holding no code
  text   one to four short sentences for a teacher or designer. For a constant: what it is and what happens when it is
         higher. For a switch: what it does when on. For a target: the research finding the simulator is asked to match.
  code   constants and switches: the function in world.py that reads it ("(module)" where only other modules do)
  find   models: the text that defines it in estimator.py

The entries are written by an AI model from the registry entry and the code that reads the id. No person has checked
them. checks/test_plain_name_directions.py runs the directions ("Higher means ...") on a small simulated world.

A target whose source is withheld until its study is published (WITHHELD in its registry row) is described neutrally: what
is measured, never which way it came out. withheld_problems() holds its entry and its registry row to that.

A held-out target has no entry, on purpose: a name or a sentence could hint at its statement. lookup() gives it the same
words as every other held-out target, its key and its role. The names of the held-out targets are checks/sealed-keys.json's.

Values, ranges, sources and bands are never copied here: a page reads them from the registries. Line numbers are worked
out when asked for (where()), so they cannot go stale. Standard library and PyYAML only; world.py is parsed, never run.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from functools import lru_cache
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
NAMES = HERE / "plain_names.yaml"
SEALED = HERE.parent / "checks" / "sealed-keys.json"
TARGETS = ("targets.yaml", "targets-2.yaml", "targets-3.yaml")
KINDS = ("constant", "switch", "target", "mechanism", "battery", "model")
HELD_OUT = {"name": "Held-out finding",
            "text": "A research finding kept aside to test the simulator. What it says is not shown, so that nobody can "
                    "adjust the simulator toward it."}
# Words that would put code or in-house shorthand in front of a reader. K, G and the like are allowed only as an id.
CODE_RX = re.compile(r"_|`|\b[A-Z]{2,}\d*\b|\b[A-Za-z]+\d+[A-Za-z]*\b|\b(theta|logit|sigmoid|lognormal|Zipf|AR\(1\)|SD)\b")
CODE_OK = {"AI"}
MAX_TEXT = 340
# The registries' wording for a source that is not public yet, and the words that would tell its result.
WITHHELD = "Withheld until the study it comes from is published; the setting stands as set."
NEUTRAL_START = re.compile(r"^(On [^,.]+, the (share|difference)|The (share|difference)|How (much|far|large|often|closely)|Whether) ")
RESULT_RX = re.compile(r"\b(tends?|more|less|fewer|mostly|only|slightly|almost|nothing|minority|majority|higher|lower|larger|"
                       r"smaller|better|worse|harder|easier|small|last|lasts|fades?|gone|good|bad|rises?|falls?|positive|"
                       r"negative)\b", re.I)
FIGURE_RX = re.compile(r"[+\u2212-]\d*\.\d|\b(DOES NOT|CARRIES|DETECTED|NEGATIVE|SIGN:|verdict \w+ [A-Z]{4,})")
# Withheld rows whose clauses state the result. A clause is what the graders graded, so its wording changes only with a
# band review (tools/check_band_review.py). Their plain entries are held to the rule; the list may only shrink.
CLAUSES_STAND = frozenset({"C4S_bottom", "C4S_gap", "C4_bottom", "C4_gap", "C4_top", "P5_item_repeat", "P7_item_ratio"})


@lru_cache(maxsize=None)
def load(path: str = str(NAMES)) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def held_out() -> tuple[frozenset, tuple]:
    j = json.loads(SEALED.read_text(encoding="utf-8"))
    return frozenset(j["names"]), tuple(j["families"])


def is_held_out(key: str) -> bool:
    names, families = held_out()
    return key in names or key.startswith(families)


# ------------------------------------------------------------------------------------------------ the registries' ids

@lru_cache(maxsize=None)
def _lines(name: str) -> tuple:
    return tuple((HERE / name).read_text(encoding="utf-8").splitlines())


@lru_cache(maxsize=None)
def _assigned() -> dict:
    """{NAME: line} for every upper-case name world.py assigns at module level (constants_registry.py's rule), but not
    its private names (a leading underscore)."""
    import constants_registry as CR
    return {n: line for n, (_, line) in CR.world_constants(str(HERE / "world.py")).items()
            if not n.startswith("_")}


@lru_cache(maxsize=None)
def registry_ids() -> dict:
    """{id: (kind, file, line)} for every id a registry holds, and every constant world.py assigns. Target files are scanned for their `key:` lines alone, so
    nothing else in them is read here. A held-out target's kind is "held-out"."""
    out = {}
    for file, i, l in [(f, i, l) for f in ("constants.yaml", "constants-new.yaml") for i, l in enumerate(_lines(f), 1)]:
        m = re.match(r"^\s*(?:- )?[{]?\s*['\"]?name['\"]?: ['\"]?([A-Z][A-Z0-9_]*)['\"]?(?:,.*)?\s*$", l)
        if m:
            out[m.group(1)] = ("constant", file, i)
    for n, i in _assigned().items():  # a constant the code assigns before the registry holds it needs a name too
        out.setdefault(n, ("constant", "world.py", i))
    for f in TARGETS:
        for i, l in enumerate(_lines(f), 1):
            m = re.match(r"^\s*- key: ['\"]?([^'\"\s]+)['\"]?\s*$", l)
            if m and m.group(1) not in out:
                out[m.group(1)] = ("held-out" if is_held_out(m.group(1)) else "target", f, i)
    for i, l in enumerate(_lines("mechanisms.yaml"), 1):
        m = re.match(r"^  - id: (\S+)\s*$", l)
        if m:
            out[m.group(1)] = ("mechanism", "mechanisms.yaml", i)
    for i, l in enumerate(_lines("diag/known_answers.py"), 1):
        m = re.match(r"^ (B\d+) \w", l)
        if m and m.group(1) not in out:
            out[m.group(1)] = ("battery", "diag/known_answers.py", i)
    return out


@lru_cache(maxsize=None)
def world_readers() -> dict:
    """{NAME: {function: first line that reads it}} for world.py, by its syntax tree. A constant read only outside any
    function is under "(module)"."""
    src = "\n".join(_lines("world.py"))
    out: dict = {}

    def visit(node, fn):
        for c in ast.iter_child_nodes(node):
            inside = c.name if fn is None and isinstance(c, (ast.FunctionDef, ast.ClassDef)) else fn
            if isinstance(c, ast.Name) and isinstance(c.ctx, ast.Load) and c.id.isupper():
                out.setdefault(c.id, {}).setdefault(inside or "(module)", c.lineno)
            visit(c, inside)
    visit(ast.parse(src), None)
    return out


def where(e: dict) -> list[str]:
    """Where an entry comes from: its registry line, and the line of the code that reads or defines it."""
    out = []
    r = registry_ids().get(e["id"])
    if r:
        out.append(f"model/{r[1]}:{r[2]}")
    fn = e.get("code")
    if fn:
        line = world_readers().get(e["id"], {}).get(fn)
        out.append(f"model/world.py:{line} {fn}()" if line and fn != "(module)" else "model/world.py")
    if e.get("find"):
        n = next((i for i, l in enumerate(_lines("estimator.py"), 1) if e["find"] in l), None)
        out.append(f"model/estimator.py:{n}")
    return out


def lookup(key: str) -> dict | None:
    """The entry a page prints for an id, or None if nothing is known of it. Held-out targets all read the same."""
    if is_held_out(key):
        return {"id": key, "kind": "target", "held_out": True, "part": None, **HELD_OUT}
    return next((e for e in load()["entries"] if e["id"] == key), None)


# ------------------------------------------------------------------------------------------------ the check

def style(e: dict, parts: dict) -> list[str]:
    p, i = [], e.get("id")
    for f in ("id", "kind", "part", "name", "text"):
        if not isinstance(e.get(f), str) or not e[f].strip():
            p.append(f"{i}: no {f}")
    if p:
        return p
    if e["kind"] not in KINDS:
        p.append(f"{i}: kind {e['kind']!r} is not one of {', '.join(KINDS)}")
    if e["part"] not in parts:
        p.append(f"{i}: part {e['part']!r} is not in `parts`")
    if not 2 <= len(e["name"].split()) <= 6:
        p.append(f"{i}: the name has {len(e['name'].split())} words, not 2 to 6: {e['name']!r}")
    for f in ("name", "text"):
        bad = [m.group(0) for m in CODE_RX.finditer(e[f]) if m.group(0) not in CODE_OK]
        if bad:
            p.append(f"{i}: the {f} holds code or shorthand: {', '.join(bad)}")
    if len(e["text"]) > MAX_TEXT:
        p.append(f"{i}: the text is {len(e['text'])} characters, over {MAX_TEXT}")
    if not e["text"].rstrip().endswith("."):
        p.append(f"{i}: the text does not end with a full stop")
    return p


def _strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from _strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v)
    elif isinstance(o, str):
        yield o


@lru_cache(maxsize=None)
def withheld_rows() -> dict:
    """{key: registry row} for every open target whose citation or locator is WITHHELD."""
    import targets_files
    return {t["key"]: t for t in targets_files.load(HERE)["entries"] if not is_held_out(t["key"])
            and isinstance(t.get("source"), dict) and WITHHELD in (t["source"].get("citation"), t["source"].get("locator"))}


def withheld_problems(entries: list, rows: dict) -> list[str]:
    p, by = [], {e.get("id"): e for e in entries}
    for k, row in rows.items():
        e = by.get(k) or {}
        name, text = str(e.get("name") or ""), str(e.get("text") or "")
        told = RESULT_RX.search(name) or RESULT_RX.search(text)
        if e and (told or not NEUTRAL_START.match(text)):
            p.append(f"{k}: its study is not published, so its entry says what is measured, not which way it came out"
                     + (f" ({told.group(0)!r})" if told else " (start with How, Whether, or The share or difference)"))
        if k in CLAUSES_STAND:
            continue
        if row.get("clauses"):
            p.append(f"{k}: its study is not published, and its clauses would state the result")
        if row.get("sign") not in (None, WITHHELD):
            p.append(f"{k}: its study is not published, and `sign` says which way it came out")
        if any(FIGURE_RX.search(s) for s in _strings(row)):
            p.append(f"{k}: its study is not published, and its registry row quotes an estimate or a verdict")
    return p + [f"{k}: listed in CLAUSES_STAND, but its source is no longer withheld; take it off the list"
                for k in sorted(CLAUSES_STAND - set(rows))]


def check(names: dict | None = None, ids: dict | None = None, readers: dict | None = None,
          withheld: dict | None = None) -> list[str]:
    names = load() if names is None else names
    ids = registry_ids() if ids is None else ids
    readers = world_readers() if readers is None else readers
    entries, parts = names["entries"], names["parts"]
    p, seen, by_name = [], set(), {}
    for e in entries:
        i = e.get("id")
        if i in seen:
            p.append(f"{i}: two entries")
        seen.add(i)
        if is_held_out(str(i)) or ids.get(i, ("",))[0] == "held-out":
            p.append(f"{i}: a held-out target must have no entry (its name or text could hint at what it says)")
            continue
        p += style(e, parts)
        n = str(e.get("name")).casefold()
        if n in by_name:
            p.append(f"{i}: the name {e.get('name')!r} is also {by_name[n]}'s")
        by_name[n] = i
        kind, reg = e.get("kind"), ids.get(i, (None,))[0]
        if kind == "model":
            if not e.get("find") or not any(e["find"] in l for l in _lines("estimator.py")):
                p.append(f"{i}: `find` {e.get('find')!r} is not in estimator.py")
        elif reg is None:
            p.append(f"{i}: no registry holds this id")
        elif reg != ("constant" if kind == "switch" else kind):
            p.append(f"{i}: kind {kind!r}, but the registry has a {reg}")
        if kind in ("constant", "switch"):
            fns = readers.get(i, {})
            if e.get("code") != "(module)" and e.get("code") not in fns:
                p.append(f"{i}: world.py's {e.get('code')}() does not read it (it is read in {', '.join(fns) or 'none'})")
    for i, (kind, f, line) in ids.items():
        if kind != "held-out" and i not in seen:
            p.append(f"{i}: no plain entry ({kind}, {f}:{line}). Add one to plain_names.yaml: a name of 2 to 6 plain words "
                     "and one or two sentences, written from the registry entry and the code that reads it")
    return p + withheld_problems(entries, withheld_rows() if withheld is None else withheld)


def as_json() -> dict:
    ids = registry_ids()
    out = {e["id"]: {**e, "where": where(e)} for e in load()["entries"]}
    for i, (kind, f, line) in ids.items():
        if kind == "held-out":
            out[i] = {**lookup(i), "where": [f"model/{f}:{line}"]}
    return {"parts": load()["parts"], "entries": out}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--show", nargs="+", metavar="ID")
    a = ap.parse_args(argv)
    if a.show:
        for i in a.show:
            e = lookup(i)
            print(f"{i}: no entry" if e is None else f"{e['name']} ({i}, {e['kind']})\n  {e['text']}\n  "
                  + "; ".join(where(e)))
        return 0
    if a.json:
        print(json.dumps(as_json(), indent=1, ensure_ascii=False))
        return 0
    if a.check:
        p = check()
        print("\n".join(p) if p else f"plain names: {len(load()['entries'])} entries, every registry id has one, "
              f"{sum(v[0] == 'held-out' for v in registry_ids().values())} held-out targets have none")
        return 1 if p else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
