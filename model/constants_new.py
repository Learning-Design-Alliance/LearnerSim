"""The strict loader of constants-new.yaml, the file of new switches that are off by default. constants_registry.py calls it for every reader.

read(path) gives the entries, or raises Refused with everything that is wrong. What it says names settings, files and an entry's position,
never a value, a line or a piece of the file. It refuses:
- a file that isn't plain YAML: a key that stands twice, an alias or a merge, a second document, anything at the top but `entries`;
- an entry with a field that isn't in FIELDS, or in INSIDE for its source, match and range; or one that lacks one that must be there, or with a list or a date where a word belongs;
- a switch that isn't off: its value must be its range's off_value, a number outside the range, or False. True is never off;
- a list, with one exception: an EMPTY list, when the entry's `needs` names the switch that it depends on, and that switch stands in this file, is
  a number or False, and is off. A filled list is refused, whatever else the entry says, and so is `needs` on anything but an empty list;
- an entry without `off_test`, the test that shows that a short run stays the same with the switch off. The test must exist, name the switch
  and be run by GitHub (.github/workflows/ci.yml). That it really compares runs is for the reviewer to see: no loader can;
- a held-out target's name anywhere in the file, comments included, whatever the case of its letters.

Standard library and PyYAML.
"""
from __future__ import annotations

import ast
import json
import math
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
HELD_OUT = ROOT / "checks" / "sealed-keys.json"
MUST = ("name", "value", "role", "quantity_measured", "quantity_used", "source", "match", "verified_by", "flags", "range", "off_test")
FIELDS = {*MUST, "line", "wiki", "needs"}
INSIDE = {"source": {"citation", "doi", "locator", "read_level"}, "match": {"verdict", "reason"},
          "range": {"low", "high", "scale", "kind", "off_value", "basis", "sources", "rival_ranges"}}
WORDS = (("role",), ("verified_by",), ("off_test",), ("match", "verdict"), ("source", "read_level"), ("range", "kind"), ("range", "scale"))
OFF_TEST = re.compile(r"(checks/test_[a-z0-9_]+\.py)::(test_[a-z0-9_]+)")


class Refused(ValueError):
    pass


def held_out(path: Path = HELD_OUT) -> re.Pattern:
    """Any held-out name as a whole, or the start of one of a family, in text that plain() has been through. An underscore before it hides nothing."""
    j = json.loads(Path(path).read_text(encoding="utf-8"))
    names = "|".join(re.escape(plain(n)) for n in sorted(j["names"], key=len, reverse=True))
    families = "|".join(re.escape(plain(f)) for f in j["families"])
    return re.compile(rf"(?<![a-z0-9])(?:(?:{names})(?![a-z0-9_])|(?:{families}))")


def plain(text: str) -> str:
    """Lower case, with a break in the line, a comment's sign after it and any run of blanks as one blank."""
    return re.sub(r"\s+", " ", re.sub(r"\s*\n[\s#]*", " ", text)).strip().lower()


def _twice(node, where="at the top") -> list[str]:
    """Keys that stand twice, or merge another mapping in, by the position of their entry."""
    out = []
    if isinstance(node, yaml.MappingNode):
        keys = [k.value if isinstance(k, yaml.ScalarNode) else None for k, _ in node.value]
        if len(set(keys)) < len(keys) or None in keys or "<<" in keys:
            out.append(f"{where}: a key stands twice, isn't a word, or merges another entry in")
        for k, v in node.value:
            if where == "at the top" and k.value == "entries" and isinstance(v, yaml.SequenceNode):
                for i, e in enumerate(v.value, 1):
                    out += _twice(e, f"entry {i}")
            else:
                out += _twice(v, where)
    elif isinstance(node, yaml.SequenceNode):
        for v in node.value:
            out += _twice(v, where)
    return out


def _number(v) -> bool:
    try:
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    except OverflowError:                                     # a whole number too long for a float
        return False


def _words(x) -> list[str]:
    """Every key and value as text, however deep, as YAML read them: an escaped line break is a line break here."""
    if isinstance(x, dict):
        return [w for k, v in x.items() for w in (*_words(k), *_words(v))]
    return [w for v in x for w in _words(v)] if isinstance(x, (list, tuple, set)) else [str(x)] if not isinstance(x, int) else []


def _switch(n: str, e: dict) -> list[str]:
    """Whether it is off, by what the entry says."""
    r = e["range"]
    off, lo, hi = r.get("off_value"), r.get("low"), r.get("high")
    if "off_value" not in r or not (off is False or _number(off)) or not (_number(lo) and _number(hi)):
        return [f"{n}: the range needs low and high as numbers, and an off_value that is a number or False"]
    if type(e["value"]) is bool and off is not False or type(e["value"]) is not bool and off is False or e["value"] != off:
        return [f"{n}: it is on: its value isn't its off_value"]
    if off is not False and lo <= off <= hi:
        return [f"{n}: its off_value lies inside its range, so the range doesn't say when it is on"]
    return []


def _empty_list(n: str, e: dict, others: dict) -> list[str]:
    """A setting that takes a list and holds none, behind a switch of this file that is off. low and high are for each number of the list."""
    if e["value"] != []:
        return [f"{n}: a list must be empty, and only an empty list takes `needs`"]
    r, needs = e["range"], e.get("needs")
    if r.get("off_value") != [] or not (_number(r.get("low")) and _number(r.get("high"))):
        return [f"{n}: for a list the range needs low and high as numbers, and an empty list as its off_value"]
    on = others.get(needs) if isinstance(needs, str) else None
    if not on or not isinstance(on.get("range"), dict) or "value" not in on:
        return [f"{n}: `needs` must name the switch it depends on, which stands in this file and is a number or False"]
    return [f"{n}: the switch it depends on isn't off"] if _switch(needs, on) else []


def _off_test(n: str, text: str, root: Path, needs: str | None = None) -> list[str]:
    m = OFF_TEST.fullmatch(text)
    if not m:
        return [f"{n}: off_test must read checks/test_<file>.py::test_<name>"]
    f = root / m.group(1)
    if not f.exists():
        return [f"{n}: the file of its off_test doesn't exist"]
    src = f.read_text(encoding="utf-8")
    p = []
    if m.group(2) not in {x.name for x in ast.parse(src).body if isinstance(x, ast.FunctionDef)}:
        p.append(f"{n}: its off_test isn't in that file")
    if not re.search(rf"\b{n}\b", src):
        p.append(f"{n}: the file of its off_test never names the switch")
    if isinstance(needs, str) and not re.search(rf"\b{re.escape(needs)}\b", src):
        p.append(f"{n}: the file of its off_test never names the switch it depends on")
    if m.group(1) not in re.findall(r"^\s*(?:run: )?python3 (checks/\S+\.py)\s*$", (root / ".github/workflows/ci.yml").read_text(encoding="utf-8"), re.M):
        p.append(f"{n}: GitHub doesn't run its off_test (.github/workflows/ci.yml)")
    return p


def _entry(i: int, e, root: Path, others: dict) -> list[str]:
    if not isinstance(e, dict) or not isinstance(e.get("name"), str) or not re.fullmatch(r"[A-Z][A-Z0-9_]*", e["name"]):
        return [f"entry {i}: its name isn't a setting's name in capitals"]
    n = e["name"]
    p = [f"{n}: it lacks {k}" for k in MUST if k not in e]
    if set(e) - FIELDS:
        p.append(f"{n}: it has a field that new switches don't take, such as a fit")
    p += [f"{n}: {k} must be a mapping" for k in INSIDE if k in e and not isinstance(e[k], dict)]
    p += [f"{n}: its {k} has a field that isn't known" for k, known in INSIDE.items() if isinstance(e.get(k), dict) and set(e[k]) - known]
    if p:
        return p
    for path in WORDS:
        v = e
        for k in path:
            v = v.get(k)
        if not isinstance(v, str):
            p.append(f"{n}: {'.'.join(path)} must be a word")
    if e["role"] == "fitted":
        p.append(f"{n}: a fitted setting isn't a new switch")
    if p:
        return p
    off = _empty_list(n, e, others) if isinstance(e["value"], list) or "needs" in e else _switch(n, e)
    return off + _off_test(n, e["off_test"], root, e.get("needs"))


def read(path, held: re.Pattern | None = None, root: Path = ROOT) -> list[dict]:
    file = Path(path).name
    try:
        text = Path(path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise Refused(f"{file}: not UTF-8") from None
    problems, held = [], held or held_out()
    if held.search(plain(text)):
        problems.append("it names a held-out target, in an entry or a comment")
    try:
        if any(isinstance(t, yaml.AliasEvent) for t in yaml.parse(text, Loader=yaml.SafeLoader)):
            raise Refused(f"{file}: takes no alias")
        node = yaml.compose(text, Loader=yaml.SafeLoader)
        problems += _twice(node)
        d = yaml.safe_load(text)
    except (yaml.YAMLError, ValueError, OverflowError, RecursionError) as e:
        raise (e if isinstance(e, Refused) else Refused(f"{file}: not valid YAML, nested too deep, or a date or number that can't be")) from None
    d = {} if d is None else d
    if not isinstance(d, dict) or set(d) - {"entries"} or not isinstance(d.get("entries") or [], list):
        raise Refused(f"{file}: must hold a list under `entries` and nothing else")
    entries = d.get("entries") or []
    if not problems and any(held.search(plain(w)) for w in _words(entries)):                              # written with escapes, so not seen in the text
        problems.append("it names a held-out target, in an entry")
    others = {e["name"]: e for e in entries if isinstance(e, dict) and isinstance(e.get("name"), str)}
    for i, e in enumerate(entries, 1):
        problems += _entry(i, e, root, others)
    names = [e["name"] for e in entries if isinstance(e, dict) and isinstance(e.get("name"), str)]
    problems += [f"{n}: it stands there twice" for n in sorted({n for n in names if names.count(n) > 1})]
    if problems:
        raise Refused("\n".join(f"{file}: {p}" for p in problems))
    return entries
