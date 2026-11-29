"""
Stable code anchors for mechanisms (5 Nov 2026; item phase-tagging-drift, maintainer's decision).

subsystems.py tags each world.py statement with the mechanisms whose equation it carries. Until now the "equation
lines" source read line numbers written into mechanisms.yaml's `equation` texts, carried to the current world.py by a
line diff from one base revision (subsystems.LINE_BASE). Those numbers were written against different world.py
revisions, and drift on every edit: on 4 Nov the discrimination unit was given the peer-help code (lines 1578-1588 were
written against, carried from an earlier commit), and the confusion lines were tagged help-seeking-gaming.

Now each mechanism's equation code is named by anchors in code_anchors.yaml: a function name plus the text of the
first and the last statement of a span (the stripped first source line of each statement, a prefix match). An anchor
resolves only when it matches exactly one statement in that function, so an edit that breaks it fails loudly
(`--check`, and subsystems.py refuses to tag) instead of silently tagging other code. Edit code_anchors.yaml by hand
when a mechanism's code moves or changes; line numbers in the `equation` texts are now prose for readers only.

    python3 code_anchors.py --check      every anchor resolves to exactly one statement; spans listed per mechanism
    python3 code_anchors.py --migrate    one-off: write code_anchors.yaml from the equation line references, each read
                                         against the world.py revision it was written for (the commit in which that
                                         mechanism's current equation text first appeared), then re-anchored by
                                         statement text in the current world.py
Reads world.py, mechanisms.yaml and git history only. Nothing unpublished.
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
WORLD = HERE / "world.py"
MECH = HERE / "mechanisms.yaml"
ANCHORS = HERE / "code_anchors.yaml"
MODULE = "<module>"


def _stmts(tree):
    """[(function name or <module>, node)] for every statement, the function being the top-level def holding it."""
    out = []
    for top in tree.body:
        fn = top.name if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) else MODULE
        for n in ast.walk(top):
            if isinstance(n, ast.stmt) and not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                out.append((fn, n))
    return out


def _index(src):
    lines = src.splitlines()
    by_fn = {}
    for fn, n in _stmts(ast.parse(src)):
        by_fn.setdefault(fn, []).append((lines[n.lineno - 1].strip(), n))
    return by_fn


def _first_def(src):
    """Each name's FIRST top-level def wins (world.py redefines attempt/lessons as wrappers at the end)."""
    seen = {}
    for top in ast.parse(src).body:
        if isinstance(top, ast.FunctionDef) and top.name not in seen:
            seen[top.name] = (top.lineno, top.end_lineno)
    return seen


def find(by_fn, defs, fn, text):
    """The one statement in fn (its first def) whose first line starts with text."""
    lo, hi = defs.get(fn, (0, 10 ** 9)) if fn != MODULE else (0, 10 ** 9)
    hits = [n for t, n in by_fn.get(fn, []) if t.startswith(text) and lo <= n.lineno <= hi]
    if len(hits) != 1:
        raise LookupError(f"{fn}: anchor {text!r} matches {len(hits)} statements")
    return hits[0]


def resolve(src=None, anchors=None):
    """{mechanism: [(first line, last line), ...]} in the given world.py source; raises on any broken anchor."""
    src = src if src is not None else WORLD.read_text()
    anchors = anchors if anchors is not None else yaml.safe_load(ANCHORS.read_text())["mechanisms"]
    by_fn, defs = _index(src), _first_def(src)
    out = {}
    for m, spans in anchors.items():
        rs = []
        for s in spans or []:
            a = find(by_fn, defs, s["fn"], s["from"])
            b = find(by_fn, defs, s["fn"], s.get("to", s["from"]))
            if b.end_lineno < a.lineno:
                raise LookupError(f"{m}: span {s} ends before it starts")
            rs.append((a.lineno, b.end_lineno))
        out[m] = rs
    return out


def statement_at(src, fn, text):
    """Line of the one statement in fn starting with text (used for the step's phase boundaries)."""
    n = find(_index(src), _first_def(src), fn, text)
    return n.lineno, n.end_lineno


# --------------------------------------------------------------------------------------------- one-off migration

def _git(*a):
    return subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True)


def migrate():
    import subsystems as SS
    top = Path(_git("rev-parse", "--show-toplevel").stdout.strip())
    relm, relw = MECH.resolve().relative_to(top), WORLD.resolve().relative_to(top)
    cur = {m["id"]: str(m["certainty"].get("equation") or "") for m in yaml.safe_load(MECH.read_text())["mechanisms"]}
    commits = _git("log", "--reverse", "--format=%h", "--", str(MECH)).stdout.split()
    first = {}
    for c in commits:
        r = _git("show", f"{c}:{relm}")
        if r.returncode:
            continue
        try:
            ms = yaml.safe_load(r.stdout)["mechanisms"]
        except Exception:
            continue
        for m in ms:
            eq = str((m.get("certainty") or {}).get("equation") or "")
            if m.get("id") in cur and eq == cur[m["id"]] and m["id"] not in first:
                first[m["id"]] = c
    now_src = WORLD.read_text()
    now_idx, now_defs = _index(now_src), _first_def(now_src)
    res, report = {}, []
    for m, eq in cur.items():
        refs = SS.line_refs(eq)
        if not refs:
            res[m] = []
            continue
        c = first.get(m)
        if c is None:
            raise SystemExit(f"{m}: no commit holds its current equation text")
        old = _git("show", f"{c}:{relw}").stdout
        old_lines = old.splitlines()
        old_stmts = _stmts(ast.parse(old))
        spans = []
        for a, b in refs:
            groups = {}
            for fn, n in old_stmts:
                if a <= n.lineno <= b:
                    groups.setdefault(fn, []).append(n)
            for fn, ns in groups.items():
                ns = sorted(ns, key=lambda n: (n.lineno, -n.end_lineno))
                texts = [old_lines[n.lineno - 1].strip() for n in ns]

                def ok(t):
                    try:
                        find(now_idx, now_defs, fn, t)
                        return True
                    except LookupError:
                        return False
                usable = [t for t in texts if ok(t)]
                if not usable:
                    report.append(f"{m}: world.py {a}-{b} at {c} ({fn}): no statement re-anchors; dropped")
                    continue
                f_, t_ = usable[0], usable[-1]
                if find(now_idx, now_defs, fn, t_).lineno < find(now_idx, now_defs, fn, f_).lineno:
                    t_ = f_
                span = {"fn": fn, "from": f_, "to": t_, "was": f"world.py {a}-{b} at {c}"}
                if span not in spans:
                    spans.append(span)
                if usable[0] != texts[0] or usable[-1] != texts[-1]:
                    report.append(f"{m}: world.py {a}-{b} at {c} ({fn}): ends moved inward to unique statements")
        res[m] = spans
    head = ("# Code anchors: each mechanism's equation code as spans of world.py statements (code_anchors.py; 5 Nov 2026).\n"
            "# fn: the top-level function (its first def; <module> for module level); from / to: the stripped first line\n"
            "# (a prefix) of the first and last statement of the span, each matching exactly one statement in fn. `was`\n"
            "# records the equation line reference it was migrated from. Edit by hand when a mechanism's code moves.\n")
    ANCHORS.write_text(head + yaml.safe_dump({"version": 1, "mechanisms": res}, sort_keys=True, width=118, allow_unicode=True))
    print("\n".join(report) or "all ranges re-anchored exactly")
    return 0


def check():
    spans = resolve()
    src = WORLD.read_text().splitlines()
    for m, rs in sorted(spans.items()):
        print(f"{m}: " + ", ".join(f"{a}-{b}" for a, b in rs))
    print(f"{sum(len(v) for v in spans.values())} spans, {len(spans)} mechanisms: every anchor resolves")
    known = {m["id"] for m in yaml.safe_load(MECH.read_text())["mechanisms"]}
    bad = sorted(set(spans) - known)
    if bad:
        print("unknown mechanisms:", bad)
        return 1
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--migrate", action="store_true")
    a = ap.parse_args(argv)
    if a.migrate:
        return migrate()
    try:
        return check()
    except LookupError as e:
        print("BROKEN ANCHOR:", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
