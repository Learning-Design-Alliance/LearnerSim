#!/usr/bin/env python3
"""New code may not use an iterative answer without saying whether it settled.

A search that stops because it ran out of steps returns a number like any other. Two shapes are reported:

  loop       `for _ in range(n)` that feeds its own result back in (Newton steps, EM, alternating updates) with no `else:`,
             so a loop that used all its steps cannot be told from one that settled
  optimizer  a scipy minimize, least_squares, root, minimize_scalar, linprog or milp result in a function that never
             reads .success, .status or .converged

Any one of these passes: break on a tolerance and give the loop an `else:` that raises or records it; read the
optimizer's .success; or write `# settles: <why the count is enough>` on the line or the line above. Bisection and plain
sums are not reported. The reason is not checked, only that one is written: a reviewer reads it.

    python3 tools/check_settles.py --against <rev>    # exit 1 if a changed function has more of these than at <rev>
    python3 tools/check_settles.py --staged           # the same for the staged files, against HEAD
    python3 tools/check_settles.py --list [files]     # every one there is now

Code from before the check is not reported until its function gains another. Standard library only.
"""
from __future__ import annotations

import argparse
import ast
import collections
import re
import subprocess
import sys

OPTIMIZERS = {"minimize", "minimize_scalar", "least_squares", "root", "root_scalar", "linprog", "milp",
              "differential_evolution", "dual_annealing", "basinhopping"}
READS = re.compile(r"\.(success|status|converged)\b")
NOTE = re.compile(r"#\s*settles:\s*\S{3,}")
FUNCS = (ast.FunctionDef, ast.AsyncFunctionDef)


def _own(node):
    """The nodes of a scope, without those of the functions defined inside it."""
    for n in ast.iter_child_nodes(node):
        if not isinstance(n, FUNCS):
            yield n
            yield from _own(n)


def _scopes(tree, name="<module>"):
    yield name, tree
    for n in ast.walk(tree):
        if isinstance(n, FUNCS):
            yield n.name, n


def _names(node, ctx=ast.Load) -> set[str]:
    return {x.id for x in ast.walk(node) if isinstance(x, ast.Name) and isinstance(x.ctx, ctx)}


def _reads(value, target: str) -> set[str]:
    """Names an assignment reads, leaving out the target's own running total (x = x + ...)."""
    if isinstance(value, ast.BinOp) and isinstance(value.op, (ast.Add, ast.Sub)):
        if isinstance(value.left, ast.Name) and value.left.id == target:
            return _names(value.right)
        if isinstance(value.op, ast.Add) and isinstance(value.right, ast.Name) and value.right.id == target:
            return _names(value.left)
    return _names(value)


def _halves(value) -> bool:
    """(a + b) / 2 or .5 * (a + b): the middle of a bracket."""
    if not isinstance(value, ast.BinOp) or not isinstance(value.op, (ast.Div, ast.Mult)):
        return False
    a, b = value.left, value.right
    half = isinstance(b, ast.Constant) and b.value in (2, 2.0, .5) or isinstance(a, ast.Constant) and a.value == .5
    pair = a if isinstance(a, ast.BinOp) else b
    return half and isinstance(pair, ast.BinOp) and isinstance(pair.op, ast.Add) and len(_names(pair)) == 2


def _feeds_back(loop) -> bool:
    """The loop assigns a name from an expression that depends on that name's value in the step before."""
    reads: dict[str, set[str]] = collections.defaultdict(set)
    for n in (n for b in loop.body for n in ast.walk(b)):
        if isinstance(n, ast.Assign):
            if _halves(n.value):
                return False
            for t in n.targets:
                parts = zip(t.elts, n.value.elts) if isinstance(t, ast.Tuple) and isinstance(n.value, ast.Tuple) \
                    and len(t.elts) == len(n.value.elts) else [(t, n.value)]
                for tt, v in parts:
                    for name in _names(tt, ast.Store):
                        reads[name] |= _reads(v, name)
                    if isinstance(tt, ast.Subscript) and isinstance(tt.value, ast.Name):
                        reads[tt.value.id] |= _names(v)
        elif isinstance(n, ast.AugAssign):
            t = n.target
            while isinstance(t, ast.Subscript):
                t = t.value
            if isinstance(t, ast.Name):
                reads[t.id] |= _names(n.value)
    for start in reads:
        seen, todo = set(), [start]
        while todo:
            for r in reads.get(todo.pop(), ()):
                if r == start:
                    return True
                if r not in seen:
                    seen.add(r)
                    todo.append(r)
    return False


def scan(source: str) -> list[tuple[str, int, str]]:
    """(function, line, kind) of every unmarked loop and optimizer call."""
    lines, out = source.splitlines(), []

    def noted(n):
        return any(NOTE.search(x) for x in lines[max(0, n.lineno - 2):n.lineno])
    for name, scope in _scopes(ast.parse(source)):
        nodes = list(_own(scope))
        checked = any(isinstance(n, ast.Attribute) and READS.search("." + n.attr) for n in nodes)
        for n in nodes:
            if isinstance(n, ast.For) and isinstance(n.iter, ast.Call) and isinstance(n.iter.func, ast.Name):
                counter = _names(n.target, ast.Store)
                used = set().union(*(_names(b) for b in n.body))
                text = "\n".join(lines[n.lineno - 1:n.end_lineno])
                if n.iter.func.id == "range" and not counter & used and not n.orelse and not noted(n) \
                        and not re.search(r"rng|random|\braise\b", text) and _feeds_back(n):
                    out.append((name, n.lineno, "loop"))
            elif isinstance(n, ast.Call):
                f = n.func
                called = f.attr if isinstance(f, ast.Attribute) else f.id if isinstance(f, ast.Name) else ""
                solver = isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and re.search(r"solver|opt$", f.value.id, re.I) \
                    and f.value.id not in ("opt", "sopt")     # z3's Optimize().minimize is not a scipy call
                if called in OPTIMIZERS and len(n.args) > 1 and not solver and not checked and not noted(n):
                    out.append((name, n.lineno, "optimizer"))
    return out


def _git(*a) -> str | None:
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def new_ones(before: str | None, now: str) -> list[tuple[str, int, str]]:
    """What a function has now beyond what the function of that name had before; all of a new file's."""
    try:
        had = collections.Counter((f, k) for f, _, k in scan(before or ""))
    except SyntaxError:
        had = collections.Counter()
    by = collections.defaultdict(list)
    for f, line, k in scan(now):
        by[f, k].append(line)
    return [(f, line, k) for (f, k), at in by.items() if len(at) > had[f, k] for line in at]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--against", metavar="REV")
    g.add_argument("--staged", action="store_true")
    g.add_argument("--list", nargs="*", metavar="FILE")
    a = ap.parse_args()
    if a.list is not None:
        files = a.list or (_git("ls-files", "*.py") or "").split()
        found = [(p, *x) for p in files for x in scan(open(p, encoding="utf-8").read())]
        for p, f, line, k in found:
            print(f"{p}:{line}: {k} in {f}")
        print(f"{len(found)} iterative answer(s) that do not say whether they settled")
        return 0
    rev = "HEAD" if a.staged else a.against
    if _git("rev-parse", "--verify", f"{rev}^{{commit}}") is None:
        print(f"check_settles: no commit {rev}")
        return 2
    names = _git("diff", *(["--cached"] if a.staged else []), "--no-renames", "--name-only", "--diff-filter=AM", rev, "--", "*.py")
    bad = 0
    for p in (names or "").splitlines():
        now = _git("show", f":{p}") if a.staged else open(p, encoding="utf-8").read()
        try:
            found = new_ones(_git("show", f"{rev}:{p}"), now or "")
        except SyntaxError as e:
            print(f"{p}: {e}")
            bad += 1
            continue
        for f, line, k in found:
            print(f"{p}:{line}: {k} in {f} does not say whether it settled")
        bad += len(found)
    if bad:
        print("Give the loop an `else:` that raises or records it, read the optimizer's .success, or write "
              "`# settles: <why>` on that line (tools/check_settles.py).")
    print(f"SETTLES {'FAIL' if bad else 'PASS'}: {bad} new")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
