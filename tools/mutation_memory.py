#!/usr/bin/env python3
"""Mutation score of the memory module's formal checks: does each check fail when the code it stands for is wrong?

The module is the memory and forgetting updates that `formal/supports/LearnerSimSpec/Memory.lean` specifies
(`model/world.py`: `_g9_m1_ret`, `_g9_set_ret`, `_g9_decay`, `decay_to`, `_g9_m1_event`, `_g9_add`, `space`, `dur_kept`)
and the pure kernels they call (`model/memory_kernels.py`, generated from `formal/bridge/memory_spec.py`).

One fault is planted per mutant, on a line the release base runs (found by tracing the checks once on the unmutated
code; a line no check reaches cannot be scored and is counted apart as unreached): a flipped arithmetic operator, a
dropped unary minus, min swapped with max, a comparison made strict or non-strict or turned round, a constant moved
(0 to 1, 1 to 0, any other x to 2x), the arms of an `np.where` or an `if` expression swapped. The checks run on each
mutant in one process; the worlds they start from are built once with the unmutated code, so a mutant is judged on
real states, not on states it made. A mutant is KILLED when any check fails (or raises, or runs past its time limit).

    python3 tools/mutation_memory.py                      # score, write checks/mutation-memory.json
    python3 tools/mutation_memory.py --check              # exit 1 if the score falls below the committed ratchet
    python3 tools/mutation_memory.py --suite spec         # only the spec property tests (the 1.1.0 baseline set)

The ratchet (`checks/mutation-memory.json`, `ratchet`) is the lowest score a change may leave; it only rises. A
surviving mutant is listed with its line, so a person can read whether it is a gap or an equivalent mutant.
Results are written after every mutant (restart safe: a rerun skips mutants already scored for the same code and the
same checks; a change to either rescores everything).
"""
from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import json
import signal
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))

WORLD_FUNCS = ("_g9_m1_ret", "_g9_set_ret", "_g9_decay", "decay_to", "_g9_m1_event", "_g9_add", "space", "dur_kept")
OUT = ROOT / "checks" / "mutation-memory.json"
CHECK_FILES = ("checks/test_spec_properties.py", "checks/test_memory_kernels.py", "formal/LearnerSimBridge/Main.lean",
               "formal/LearnerSimBridge/MemoryKernels.lean")
TIME_LIMIT = 60

_BIN = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult, ast.Pow: ast.Mult}
_CMP = {ast.Lt: (ast.LtE, ast.Gt), ast.LtE: (ast.Lt, ast.GtE), ast.Gt: (ast.GtE, ast.Lt), ast.GtE: (ast.Gt, ast.LtE),
        ast.Eq: (ast.NotEq,), ast.NotEq: (ast.Eq,)}
_MM = {"min": "max", "max": "min", "minimum": "maximum", "maximum": "minimum"}


def _sites(fn: ast.FunctionDef):
    """(walk index, variant, description) for every single fault this function admits."""
    out = []
    for n, nd in enumerate(ast.walk(fn)):
        if isinstance(nd, ast.BinOp) and type(nd.op) in _BIN:
            out.append((n, 0, f"{type(nd.op).__name__}->{_BIN[type(nd.op)].__name__}"))
        elif isinstance(nd, ast.AugAssign) and type(nd.op) in _BIN:
            out.append((n, 0, f"{type(nd.op).__name__}=->{_BIN[type(nd.op)].__name__}="))
        elif isinstance(nd, ast.UnaryOp) and isinstance(nd.op, ast.USub):
            out.append((n, 0, "drop unary minus"))
        elif isinstance(nd, ast.Compare) and len(nd.ops) == 1 and type(nd.ops[0]) in _CMP:
            for v, new in enumerate(_CMP[type(nd.ops[0])]):
                out.append((n, v, f"{type(nd.ops[0]).__name__}->{new.__name__}"))
        elif isinstance(nd, ast.Call):
            f = nd.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
            if name in _MM:
                out.append((n, 0, f"{name}->{_MM[name]}"))
            if name == "where" and len(nd.args) == 3:
                out.append((n, 1, "where arms swapped"))
        elif isinstance(nd, ast.IfExp):
            out.append((n, 0, "if-expression arms swapped"))
        elif isinstance(nd, ast.Constant) and type(nd.value) in (int, float) and not isinstance(nd.value, bool):
            out.append((n, 0, f"constant {nd.value!r} moved"))
    return out


def _apply(fn: ast.FunctionDef, n: int, v: int) -> ast.FunctionDef:
    fn = copy.deepcopy(fn)
    nd = list(ast.walk(fn))[n]
    if isinstance(nd, ast.BinOp) or isinstance(nd, ast.AugAssign):
        nd.op = _BIN[type(nd.op)]()
    elif isinstance(nd, ast.UnaryOp):
        nd.op = ast.UAdd()
    elif isinstance(nd, ast.Compare):
        nd.ops = [_CMP[type(nd.ops[0])][v]()]
    elif isinstance(nd, ast.Call) and v == 0:
        f = nd.func
        if isinstance(f, ast.Name):
            f.id = _MM[f.id]
        else:
            f.attr = _MM[f.attr]
    elif isinstance(nd, ast.Call):
        nd.args[1], nd.args[2] = nd.args[2], nd.args[1]
    elif isinstance(nd, ast.IfExp):
        nd.body, nd.orelse = nd.orelse, nd.body
    elif isinstance(nd, ast.Constant):
        x = nd.value
        nd.value = type(x)(1) if x == 0 else type(x)(0) if x == 1 else x * 2
    return ast.fix_missing_locations(fn)


def _line_of(fn: ast.FunctionDef, n: int) -> int:
    return getattr(list(ast.walk(fn))[n], "lineno", fn.lineno)


class Target:
    """A module and the functions of it under mutation."""

    def __init__(self, mod, names):
        self.mod, self.path = mod, Path(mod.__file__)
        tree = ast.parse(self.path.read_text())
        self.defs = {nd.name: nd for nd in tree.body if isinstance(nd, ast.FunctionDef) and nd.name in names}

    def install(self, name, fn_node):
        old = getattr(self.mod, name)
        ns = self.mod.__dict__
        code = compile(ast.Module(body=[fn_node], type_ignores=[]), str(self.path), "exec")
        exec(code, ns)
        new = ns[name]
        for v in list(ns.values()):                       # tables of functions (world.py's _G9_FORMS)
            if isinstance(v, dict):
                for sub in v.values():
                    if isinstance(sub, dict):
                        for kk, f in list(sub.items()):
                            if f is old:
                                sub[kk] = new
        return old

    def restore(self, name, old):
        self.mod.__dict__[name] = old
        for v in list(self.mod.__dict__.values()):
            if isinstance(v, dict):
                for sub in v.values():
                    if isinstance(sub, dict):
                        for kk, f in list(sub.items()):
                            if getattr(f, "__name__", None) == name and f is not old and \
                                    getattr(f, "__module__", None) == old.__module__:
                                sub[kk] = old


def _no_shrink():
    """A failing example is not shrunk: the score needs only whether a test fails, and shrinking costs minutes."""
    from hypothesis import Phase, settings
    settings.register_profile("mutation", phases=[Phase.explicit, Phase.reuse, Phase.generate])
    settings.load_profile("mutation")


def suites(which: str):
    import test_spec_properties as T
    spec = list(T.TESTS[:8])                               # the memory and practice tests (Memory.lean's)
    if which == "spec":
        return spec
    import test_memory_kernels as K
    return list(K.TESTS) + spec                            # the fast kernel tests first: same verdicts, less time


class _Timeout(Exception):
    pass


def _alarm(*_):
    raise _Timeout()


def run_tests(tests, limit: int = TIME_LIMIT) -> str | None:
    """The name of the first failing test, or None (no time limit when limit is 0: the first pass builds the worlds)."""
    for t in tests:
        signal.signal(signal.SIGALRM, _alarm)
        signal.alarm(limit)
        try:
            t()
        except BaseException as e:  # noqa: BLE001 (a mutant may raise anything; KeyboardInterrupt still stops below)
            if isinstance(e, KeyboardInterrupt):
                raise
            return t.__name__
        finally:
            signal.alarm(0)
    return None


def covered_lines(targets, tests):
    """Lines of the target functions the tests execute on the unmutated code."""
    want = {str(t.path) for t in targets}
    hit: set[tuple[str, int]] = set()

    def tracer(frame, event, arg):
        if frame.f_code.co_filename in want:
            if event == "line":
                hit.add((frame.f_code.co_filename, frame.f_lineno))
            return tracer
        return None
    sys.settrace(tracer)
    try:
        bad = run_tests(tests, 0)
    finally:
        sys.settrace(None)
    if bad:
        raise SystemExit(f"{bad} fails on the unmutated code: fix it before scoring mutants")
    return hit


MEMORY_LIMIT_GB = 2   # a mutant can allocate without bound (a moved size constant); the cap turns that into a kill


def _cap_memory():
    import resource
    cap = int(MEMORY_LIMIT_GB * (1 << 30))
    resource.setrlimit(resource.RLIMIT_DATA, (cap, cap))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", choices=("spec", "all"), default="all")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--limit", type=int, default=0, help="score at most this many mutants (a smoke run)")
    ap.add_argument("--shard", default="0/1", help="i/n: score only every n-th mutant from the i-th (parallel runs; "
                    "give each its own --out and merge their rows into one file, then rerun to summarise)")
    a = ap.parse_args()
    import world as W
    targets = [Target(W, WORLD_FUNCS)]
    try:
        import memory_kernels as MK
        sys.path.insert(0, str(ROOT / "formal" / "bridge"))
        import memory_spec
        targets.append(Target(MK, [k.name for k in memory_spec.KERNELS]))
    except ImportError:
        pass
    _no_shrink()
    _cap_memory()
    tests = suites(a.suite)
    t0 = time.time()
    hit = covered_lines(targets, tests)                    # also builds and caches the worlds, unmutated
    # rows are reused only for the same code AND the same checks: a weakened test must be rescored, not remembered
    checked = [t.path for t in targets] + [ROOT / f for f in CHECK_FILES if (ROOT / f).exists()]
    src_hash = hashlib.sha256("".join(f.read_text() for f in checked).encode()).hexdigest()[:16]
    out_path = Path(a.out)
    prev = json.loads(out_path.read_text()) if out_path.exists() else {}
    runs = prev.get("runs", {})
    key = f"{a.suite}:{src_hash}"
    done = runs.get(key, {}).get("mutants", {})
    rows, unreached = dict(done), 0
    count, index = 0, -1
    shard, nshards = (int(x) for x in a.shard.split("/"))
    for t in targets:
        for name, fn in t.defs.items():
            for n, v, desc in _sites(fn):
                line = _line_of(fn, n)
                mid = f"{t.path.name}:{name}:{n}:{v}"
                if (str(t.path), line) not in hit:
                    unreached += 1
                    continue
                index += 1
                if mid in rows or index % nshards != shard:
                    continue
                if a.limit and count >= a.limit:
                    continue
                count += 1
                try:
                    node = _apply(fn, n, v)
                    old = t.install(name, node)
                except Exception:  # noqa: BLE001 (a mutant that does not compile is not scored)
                    continue
                try:
                    killer = run_tests(tests)
                finally:
                    t.restore(name, old)
                rows[mid] = {"line": line, "fault": desc, "killed_by": killer}
                runs[key] = {"mutants": rows}
                out_path.write_text(json.dumps({**prev, "runs": runs}, indent=1) + "\n")
    killed = sum(1 for r in rows.values() if r["killed_by"])
    score = killed / len(rows) if rows else 0.0
    summary = {"suite": a.suite, "source": src_hash, "mutants": len(rows), "killed": killed,
               "score": round(score, 4), "unreached_sites": unreached, "seconds": round(time.time() - t0, 1),
               "survivors": sorted(f"{m} line {r['line']}: {r['fault']}" for m, r in rows.items()
                                   if not r["killed_by"])}
    runs[key] = {"mutants": rows, "summary": summary}
    result = {**prev, "runs": runs, f"latest_{a.suite}": summary}
    out_path.write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "survivors"}))
    for s in summary["survivors"]:
        print("  SURVIVES", s)
    if a.check:
        floor = prev.get("ratchet", {}).get(a.suite)
        if floor is not None and round(score, 4) < floor:   # the floor is stored rounded
            print(f"MUTATION RATCHET FAIL: {score:.4f} below {floor}")
            return 1
        print("MUTATION RATCHET PASS" if floor is not None else "no ratchet recorded")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.exit(2)
