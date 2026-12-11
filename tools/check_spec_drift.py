#!/usr/bin/env python3
"""The drift guard for the Lean specification of the simulator's code (formal/supports/LearnerSimSpec/).

Each Lean definition in the spec names the code it specifies: a file, a function and the SHA-256 of that function's
source (formal/supports/LearnerSimSpec/SPEC.json). The spec also records the module-level switch settings it assumes
(the branch of each function it transcribes). This check fails when:

  - a specified function's source no longer hashes to the recorded value and there is no `unchanged` record carrying
    the recorded hash to the current one with a reason (records chain: a -> b, b -> c);
  - a specified function, or a Lean definition the manifest names, is missing;
  - a recorded switch setting differs from the module's current default, with no `unchanged` record for it;
  - a property test a definition names (`tests`: `path::name`) is not a module-level function of that file, or, where
    the file has a module-level `TESTS` list, is not in it (so it would never run).

So a change to specified code must either update the spec (the Lean definition, its proofs, and the hash here) or be
marked unchanged with a reason (for example: a branch added behind a switch that is off by default). Standard library
only; it imports no model code.

    python3 tools/check_spec_drift.py            # exit 1 on drift
    python3 tools/check_spec_drift.py --show     # print every function's recorded and current hash
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = ROOT / "formal" / "supports" / "LearnerSimSpec"
MANIFEST = SPEC_DIR / "SPEC.json"


def function_sources(path: Path) -> dict[str, str]:
    """Module-level function definitions by name: the exact source text of each, all definitions of one name joined
    in file order (world.py redefines `attempt` and `lessons` as wrappers, and both are the code that runs)."""
    text = path.read_text()
    out: dict[str, list[str]] = {}
    for node in ast.parse(text).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            seg = ast.get_source_segment(text, node, padded=False)
            deco = "".join(ast.get_source_segment(text, d) + "\n" for d in node.decorator_list)
            out.setdefault(node.name, []).append(deco + seg)
    return {k: "\n\n".join(v) for k, v in out.items()}


def sha(src: str) -> str:
    return hashlib.sha256(src.encode()).hexdigest()


def module_defaults(path: Path) -> dict[str, object]:
    """Module-level literal assignments (the last assignment wins, as at import); tuple assignments unpacked."""
    found: dict[str, object] = {}
    for node in ast.parse(path.read_text()).body:
        if not isinstance(node, ast.Assign):
            continue
        for tgt in node.targets:
            names = [tgt] if isinstance(tgt, ast.Name) else list(tgt.elts) if isinstance(tgt, ast.Tuple) else []
            vals = [node.value] if isinstance(tgt, ast.Name) else (
                list(node.value.elts) if isinstance(node.value, ast.Tuple) and len(node.value.elts) == len(names) else [])
            for n, v in zip(names, vals):
                if isinstance(n, ast.Name):
                    try:
                        found[n.id] = ast.literal_eval(v)
                    except ValueError:
                        found[n.id] = None
    return found


def lean_defs() -> set[str]:
    """Fully qualified names of the definitions in the spec's Lean files (namespace + def, abbrev, structure or
    inductive)."""
    names = set()
    for f in SPEC_DIR.glob("*.lean"):
        text = f.read_text()
        ns = re.search(r"^namespace (\S+)", text, re.M)
        prefix = ns.group(1) + "." if ns else ""
        for m in re.finditer(r"^(?:noncomputable )?(?:def|abbrev|structure|inductive) (\S+)", text, re.M):
            names.add(prefix + m.group(1))
    return names


def test_names(path: Path) -> tuple[set[str], set[str] | None]:
    """Module-level function names of a test file, and the names in its module-level `TESTS` list (None: no list)."""
    tree = ast.parse(path.read_text())
    funcs = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    listed = None
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "TESTS" for t in n.targets) \
                and isinstance(n.value, (ast.List, ast.Tuple)):
            listed = {e.id for e in n.value.elts if isinstance(e, ast.Name)}
    return funcs, listed


def chain_ok(recorded: str, current: str, marks: list[dict], key: tuple) -> tuple[bool, list[str]]:
    """Follow `unchanged` records for this key from the recorded hash; True if the chain reaches the current one."""
    at, reasons, seen = recorded, [], set()
    while at != current:
        nxt = [m for m in marks if (m.get("file"), m.get("function") or m.get("switch")) == key and m.get("from") == at
               and str(m.get("reason", "")).strip()]
        if not nxt or at in seen:
            return False, reasons
        seen.add(at)
        at = nxt[0]["to"]
        reasons.append(nxt[0]["reason"])
    return True, reasons


def main(argv: list[str]) -> int:
    spec = json.loads(MANIFEST.read_text())
    marks = spec.get("unchanged", [])
    fails, notes = [], []
    defs = lean_defs()
    sources: dict[str, dict[str, str]] = {}
    checked: dict[tuple, str] = {}
    for d in spec["definitions"]:
        if d["lean"] not in defs:
            fails.append(f"{d['lean']}: no such definition in {SPEC_DIR.relative_to(ROOT)}/*.lean")
        for fn in d["functions"]:
            key = (d["file"], fn)
            if key in checked:
                continue
            path = ROOT / d["file"]
            if d["file"] not in sources:
                sources[d["file"]] = function_sources(path) if path.exists() else {}
            src = sources[d["file"]].get(fn)
            recorded = spec["hashes"][d["file"]][fn]
            if src is None:
                fails.append(f"{d['file']} {fn}: function not found (specified by {d['lean']})")
                checked[key] = "missing"
                continue
            cur = sha(src)
            checked[key] = cur
            if "--show" in argv:
                print(f"{d['file']} {fn}: recorded {recorded[:16]} current {cur[:16]}")
            if cur == recorded:
                continue
            ok, reasons = chain_ok(recorded, cur, marks, key)
            if ok:
                notes.append(f"{d['file']} {fn}: changed, marked unchanged for the spec ({'; '.join(reasons)})")
            else:
                users = sorted(x["lean"] for x in spec["definitions"] if x["file"] == d["file"] and fn in x["functions"])
                fails.append(f"{d['file']} {fn}: source changed (recorded {recorded[:16]}, now {cur[:16]}); its spec "
                             f"({', '.join(users)}) is neither updated nor marked unchanged with a reason")
    tests: dict[str, tuple[set[str], set[str] | None]] = {}
    for d in spec["definitions"]:
        for t in d.get("tests", []):
            path, _, name = t.partition("::")
            if path not in tests:
                tests[path] = test_names(ROOT / path) if (ROOT / path).exists() else (set(), None)
            funcs, listed = tests[path]
            if name not in funcs:
                fails.append(f"{d['lean']}: names the test {t}, which is not a module-level function of {path}")
            elif listed is not None and name not in listed:
                fails.append(f"{d['lean']}: names the test {t}, which is not in {path}'s TESTS list (it never runs)")
    for f, sw in spec.get("switches", {}).items():
        cur = module_defaults(ROOT / f)
        for name, want in sw.items():
            have = cur.get(name, "<absent>")
            if have == want:
                continue
            ok, reasons = chain_ok(json.dumps(want), json.dumps(have), marks, (f, name))
            if ok:
                notes.append(f"{f} {name}: {want!r} -> {have!r}, marked unchanged for the spec ({'; '.join(reasons)})")
            else:
                fails.append(f"{f} {name}: the spec assumes {want!r}, the module's default is now {have!r}")
    for n in notes:
        print("NOTE  " + n)
    for f in fails:
        print("FAIL  " + f)
    n_fn = len(checked)
    n_sw = sum(len(v) for v in spec.get("switches", {}).values())
    print(f"SPEC DRIFT {'FAILS' if fails else 'PASSES'}: spec of version {spec['spec_version']}, "
          f"{len(spec['definitions'])} definitions over {n_fn} functions, {n_sw} switch settings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
