"""
The constants registry for world.py (PROCESS section 20): constants.yaml, checked against the code.

    python3 constants_registry.py --check      exit 1 if a module-level UPPER_CASE constant assigned in world.py is
                                               missing from constants.yaml, a registered value differs from world.py's,
                                               a required field is empty, a range block is malformed or disagrees with
                                               the value, or a registered literal's pattern is gone. Entries are
                                               matched by name and value; a moved line number is counted, not failed
    python3 constants_registry.py --flags      every flagged entry, grouped by flag
    python3 constants_registry.py --worklist   constants to re-derive independently first: fitted or sourced constants
                                               read on the v8f r7 / v8g c1 stack, ranked by how many calibration rows
                                               or patterns they drive (constants.yaml `drives`, from the fit records)
    python3 constants_registry.py --summary    counts by role and by flag

Modelled on data/data_sources.py --check. world.py is parsed, never imported, so the check needs no numpy and runs no
model; OVERRIDE in the environment cannot change what it compares. Standard library + PyYAML only.

Two files hold the entries. constants.yaml holds those of the model so far. constants-new.yaml takes new switches that are off by default,
and nothing else; constants_new.py is its strict loader and says what it refuses. A name may stand in one of the two only. load() and
by_file() refuse all of this, so every page and check that reads the entries through them does too. What --check and load() say names
settings, files and an entry's position, never a value, a line or a piece of an entry.
"""
from __future__ import annotations

import argparse
import ast
import collections
import os
import re
import sys

import yaml

import constants_new

HERE = os.path.dirname(os.path.abspath(__file__))
WORLD = os.path.join(HERE, "world.py")
REGISTRY = os.path.join(HERE, "constants.yaml")
NEW = os.path.join(HERE, "constants-new.yaml")  # new switches, off by default

ROLES = {"sourced", "fitted", "judgement", "structural"}
READ_LEVELS = {"FULL", "PARTIAL", "ABSTRACT", "SECONDARY", "NONE"}  # PARTIAL: some sections read
VERDICTS = {"yes", "no", "partial", "n/a"}
STACK = {"v8f-r7", "v8g-c1"}
REQUIRED = ("name", "role", "quantity_measured", "quantity_used", "verified_by")
SOURCE_REQUIRED = ("citation", "doi", "locator", "read_level")
FIT_REQUIRED = ("target_rows", "grid", "selection_rule", "record")
RANGE_SCALES = {"linear", "log"}
RANGE_KINDS = {"judgement", "analogue", "sourced"}


def _value(src: str, node: ast.AST):
    """A literal as Python sees it (tuples as lists), else the expression's source text."""
    try:
        v = ast.literal_eval(node)
    except Exception:
        return ast.get_source_segment(src, node)
    return _lists(v)


def _lists(v):
    if isinstance(v, (tuple, list)):
        return [_lists(x) for x in v]
    if isinstance(v, dict):
        return {k: _lists(x) for k, x in v.items()}
    return v


def world_constants(path: str = WORLD) -> dict[str, tuple[object, int]]:
    """Every module-level UPPER_CASE name assigned in world.py: name -> (value, line). Later assignments win."""
    src = open(path).read()
    out: dict[str, tuple[object, int]] = {}
    for node in ast.parse(src).body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)) or node.value is None:
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        for t in targets:
            if isinstance(t, ast.Name) and t.id.isupper():
                out[t.id] = (_value(src, node.value), node.lineno)
            elif isinstance(t, ast.Tuple):
                names = [e.id if isinstance(e, ast.Name) else None for e in t.elts]
                if isinstance(node.value, ast.Tuple) and len(node.value.elts) == len(names):
                    for n, e in zip(names, node.value.elts):
                        if n and n.isupper():
                            out[n] = (_value(src, e), node.lineno)
                else:  # unpacking a call, e.g. range(6): register "<expr>[i]"
                    seg = ast.get_source_segment(src, node.value)
                    for i, n in enumerate(names):
                        if n and n.isupper():
                            out[n] = (f"{seg}[{i}]", node.lineno)
    return out


RegistryError = constants_new.Refused  # the two files can't be read as one registry


def _read(path: str) -> dict:
    """One file. A file that isn't valid YAML is named, without the piece of it that a YAML error quotes."""
    try:
        with open(path) as f:
            reg = yaml.safe_load(f)
    except (yaml.YAMLError, ValueError):
        raise RegistryError(f"{os.path.basename(path)}: not valid YAML") from None
    if reg is None:
        return {}
    if not isinstance(reg, dict) or not isinstance(reg.get("entries") or [], list):
        raise RegistryError(f"{os.path.basename(path)}: must be a mapping with a list of entries")
    return reg


def _names(entries) -> list:
    return [e["name"] for e in entries if isinstance(e, dict) and isinstance(e.get("name"), str)]


def by_file(path: str | None = None, new: str | None = None) -> list[tuple[str, list]]:
    """[(file name, its entries)] for the registry and the file of new switches. A path given alone is read alone; a name in both is refused."""
    if path is None:
        path, new = REGISTRY, new or NEW
    out = [(os.path.basename(path), _read(path).get("entries") or [])]
    if new and os.path.exists(new):
        out.append((os.path.basename(new), constants_new.read(new)))
        both = sorted(set(_names(out[0][1])) & set(_names(out[1][1])))
        if both:
            raise RegistryError(f"in both {out[0][0]} and {out[1][0]}: {', '.join(both)}")
    return out


def load(path: str | None = None, new: str | None = None) -> dict:
    """The registry as one: constants.yaml with the new switches after its own entries (see by_file)."""
    files = by_file(path, new)
    reg = _read(path or REGISTRY)
    if len(files) > 1 and files[1][1]:
        reg = {**reg, "entries": [*files[0][1], *files[1][1]]}
    return reg


def _in(v, words) -> bool:
    """v is one of the words. A list or a date in a word's place is not, and doesn't stop the check."""
    return isinstance(v, str) and v in words


def _same(a, b) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return float(a) == float(b)
    if isinstance(a, str) and isinstance(b, str):
        return re.sub(r"\s+", " ", a).strip() == re.sub(r"\s+", " ", b).strip()
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    return False


def _empty(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip()) or (isinstance(v, (list, dict)) and not v)


def _number(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(eval(v, {"__builtins__": {}}, {}))  # literal arithmetic only, e.g. "1 / 3"
        except Exception:
            return None
    return None


def check_range(name: str, e: dict, rng) -> list[str]:
    """An entry's optional `range`: the interval a search would sample it over, and where that interval came from."""
    p: list[str] = []
    if not isinstance(rng, dict):
        return [f"{name}: range must be a mapping"]
    lo, hi = rng.get("low"), rng.get("high")
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (lo, hi)):
        p.append(f"{name}: range.low and range.high must be numbers")
    elif lo > hi:
        p.append(f"{name}: range.low is above range.high")
    elif rng.get("scale") == "log" and lo <= 0:
        p.append(f"{name}: a log-scale range needs low > 0")
    if not _in(rng.get("scale"), RANGE_SCALES):
        p.append(f"{name}: range.scale is not in {sorted(RANGE_SCALES)}")
    if not _in(rng.get("kind"), RANGE_KINDS):
        p.append(f"{name}: range.kind is not in {sorted(RANGE_KINDS)}")
    if _empty(rng.get("basis")):
        p.append(f"{name}: range.basis is empty")
    if rng.get("kind") in ("analogue", "sourced") and not rng.get("sources"):
        p.append(f"{name}: this kind of range needs range.sources")
    for s in rng.get("sources") or []:
        if not isinstance(s, dict) or any(_empty(s.get(k)) for k in SOURCE_REQUIRED):
            p.append(f"{name}: each range.sources entry needs {SOURCE_REQUIRED}")
        elif not _in(s.get("read_level"), READ_LEVELS):
            p.append(f"{name}: a range source's read_level is not in {sorted(READ_LEVELS)}")
    for r in rng.get("rival_ranges") or []:
        if not isinstance(r, dict) or _empty(r.get("reason")) or not all(
                isinstance(r.get(k), (int, float)) for k in ("low", "high")) or r["low"] > r["high"]:
            p.append(f"{name}: each range.rival_ranges entry needs low <= high and a reason")
    v = _number(e.get("value"))
    if "off_value" in rng and v is not None and v == _number(rng["off_value"]):
        v = None  # a switch at its off value: the range is for when it is on
    if v is not None and isinstance(lo, (int, float)) and isinstance(hi, (int, float)):
        outside = not (lo <= v <= hi)
        if outside != bool(rng.get("value_outside", False)):
            p.append(f"{name}: value {'is' if outside else 'is not'} outside its range but range.value_outside says otherwise")
        if outside and "value-outside-sourced-range" not in (e.get("flags") or []):
            p.append(f"{name}: value outside its range but no value-outside-sourced-range flag")
    return p


def check(reg: dict, world: dict) -> list[str]:
    problems: list[str] = []
    entries = reg.get("entries") or []
    seen: dict[str, dict] = {}
    for i, e in enumerate(entries):
        name = e.get("name") if isinstance(e, dict) else None
        if not name or not isinstance(name, str):
            problems.append(f"entry {i + 1}: no name, or one that isn't text")
            continue
        if name in seen:
            problems.append(f"{name}: registered twice")
        seen[name] = e
    for name in world:
        if name not in seen:
            problems.append(f"{name}: assigned in world.py but not in constants.yaml or constants-new.yaml")
    for name, e in seen.items():
        if name not in world:
            problems.append(f"{name}: registered but not assigned in world.py")
            continue
        wv, _ = world[name]
        if "value" not in e:
            problems.append(f"{name}: no value")
        elif not _same(e["value"], wv):
            problems.append(f"{name}: registered value differs from world.py's")
        for k in REQUIRED:
            if _empty(e.get(k)):
                problems.append(f"{name}: required field '{k}' is empty")
        role = e.get("role")
        if not _in(role, ROLES):
            problems.append(f"{name}: role is not in {sorted(ROLES)}")
        s = e.get("source")
        if not isinstance(s, dict):
            problems.append(f"{name}: source must be a mapping with {SOURCE_REQUIRED}")
        else:
            for k in SOURCE_REQUIRED:
                if _empty(s.get(k)):
                    problems.append(f"{name}: source.{k} is empty (write NONE if there is none)")
            if not _in(s.get("read_level"), READ_LEVELS):
                problems.append(f"{name}: source.read_level is not in {sorted(READ_LEVELS)}")
            if role == "sourced" and s.get("citation") in (None, "NONE"):
                problems.append(f"{name}: role sourced but source.citation is NONE")
        m = e.get("match")
        if not isinstance(m, dict) or not _in(m.get("verdict"), VERDICTS) or _empty(m.get("reason")):
            problems.append(f"{name}: match needs a verdict in {sorted(VERDICTS)} and a reason")
        elif role == "sourced" and m.get("verdict") == "n/a":
            problems.append(f"{name}: a sourced constant needs a match verdict (yes/no/partial)")
        elif m.get("verdict") in ("no", "partial") and not (e.get("flags") or []):
            problems.append(f"{name}: quantity_measured does not match quantity_used but no flag says so")
        if role == "fitted":
            f = e.get("fit")
            if not isinstance(f, dict):
                problems.append(f"{name}: fitted but no fit block")
            else:
                for k in FIT_REQUIRED:
                    if _empty(f.get(k)):
                        problems.append(f"{name}: fit.{k} is empty")
        if "range" in e:
            problems += check_range(name, e, e["range"])
        if not isinstance(e.get("flags", []), list):
            problems.append(f"{name}: flags must be a list")
        if not isinstance(e.get("drives", []), list):
            problems.append(f"{name}: drives must be a list")
    src = open(WORLD).read()
    for lit in reg.get("literals") or []:
        pat = lit.get("pattern")
        if not pat or not re.search(pat, src):
            problems.append(f"literal '{lit.get('name')}': its pattern is no longer found in world.py")
    return problems


def drifted(reg: dict, world: dict) -> list[str]:
    """Names whose recorded `line` is not where world.py assigns them now. Reported by --check, not a failure: any edit
    above a constant moves its line, while its name and value, which --check does test, stay the same."""
    return [e["name"] for e in reg.get("entries") or [] if isinstance(e, dict) and isinstance(e.get("line"), int)
            and isinstance(e.get("name"), str) and e["name"] in world and world[e["name"]][1] != e["line"]]


def flags_report(reg: dict) -> str:
    by = collections.defaultdict(list)
    for e in reg["entries"]:
        for f in e.get("flags") or []:
            by[f].append(e)
    out = []
    for f in sorted(by, key=lambda k: (-len(by[k]), k)):
        out.append(f"## {f} ({len(by[f])})")
        for e in by[f]:
            stack = "stack" if STACK & set(e.get("configs") or []) else "off-stack"
            sv = e.get("stack_values") or {}
            val = str(e["value"])[:20] + "".join(f" [{k} {v}]" for k, v in sv.items() if not _same(v, e["value"]))
            out.append(f"  {e['name']:<16} {val[:44]:<44} {e['role']:<10} {stack}")
    return "\n".join(out)


def worklist(reg: dict) -> list[dict]:
    rows = []
    for e in reg["entries"]:
        if e.get("role") not in ("fitted", "sourced"):
            continue
        if not STACK & set(e.get("configs") or []):
            continue
        drives = e.get("drives") or []
        rows.append({"name": e["name"], "role": e["role"], "n": len(drives), "flags": e.get("flags") or [],
                     "record": (e.get("fit") or {}).get("record") or e["source"].get("locator"),
                     "verified": e.get("verified_by", "unverified")})
    rows.sort(key=lambda r: (r["verified"] != "unverified", -r["n"], -len(r["flags"]), r["name"]))
    return rows


def summary(reg: dict) -> str:
    roles = collections.Counter(e["role"] for e in reg["entries"])
    flags = collections.Counter(f for e in reg["entries"] for f in e.get("flags") or [])
    on = [e for e in reg["entries"] if STACK & set(e.get("configs") or [])]
    lines = [f"{len(reg['entries'])} entries, {len(on)} read on the v8f r7 / v8g c1 stack, "
             f"{sum(1 for e in reg['entries'] if e.get('verified_by') != 'unverified')} independently verified",
             "roles: " + ", ".join(f"{k} {v}" for k, v in roles.most_common()),
             "roles on the stack: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(e['role'] for e in on).most_common()),
             "flags: " + ", ".join(f"{k} {v}" for k, v in flags.most_common())]
    return "\n".join(lines)


def reline(path: str = REGISTRY) -> int:
    """Re-sync every entry's `line` with where world.py assigns it now (text edit, so comments survive)."""
    import re
    world = world_constants()
    lines = open(path).read().split("\n")
    cur, done, n = None, set(), 0
    for i, l in enumerate(lines):
        m = re.match(r"^- name:\s*(\S+)", l)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r"^(\s+)line:\s*(\d+)\s*$", l)
        if m and cur and cur not in done and cur in world:
            if int(m.group(2)) != world[cur][1]:
                lines[i] = f"{m.group(1)}line: {world[cur][1]}"
                n += 1
            done.add(cur)
    open(path, "w").write("\n".join(lines))
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--flags", action="store_true")
    g.add_argument("--worklist", action="store_true")
    g.add_argument("--summary", action="store_true")
    g.add_argument("--reline", action="store_true", help="re-sync recorded lines with world.py")
    ap.add_argument("--registry", help="read this file alone, in place of constants.yaml and constants-new.yaml")
    ap.add_argument("--new", help="with --registry: the file of new switches to read beside it")
    a = ap.parse_args(argv)
    try:
        reg = load(a.registry, a.new)
    except RegistryError as e:
        print(e)
        return 1
    if a.check:
        world = world_constants()
        problems = check(reg, world)
        for p in problems:
            print(p)
        n = len(reg.get("entries") or [])
        print(f"constants registry: {n} entries, {len(problems)} problem(s)")
        moved = drifted(reg, world)
        if moved:
            print(f"note: {len(moved)} recorded line numbers have moved in world.py (not a problem; --reline updates them)")
        return 1 if problems else 0
    if a.reline:
        print(f"relined {sum(reline(p) for p in ([a.registry, a.new] if a.registry else [REGISTRY, NEW]) if p and os.path.exists(p))} entr(y/ies)")
        return 0
    if a.flags:
        print(flags_report(reg))
    elif a.worklist:
        print(f"{'rank':<5}{'constant':<16}{'role':<9}{'drives':>7}  flags / record")
        for i, r in enumerate(worklist(reg), 1):
            print(f"{i:<5}{r['name']:<16}{r['role']:<9}{r['n']:>7}  {', '.join(r['flags']) or '-'}")
            print(f"{'':<37}{r['record']}")
    else:
        print(summary(reg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
