#!/usr/bin/env python3
"""Can the scored-statistics tests fail? One small fault at a time in the lines each scored key is computed from.

    python3 tools/mutation_statistics.py             # every fault; exit 1 if a case catches none, or the score leaves a fault READ does not list
    python3 tools/mutation_statistics.py --survivors # also name each fault nothing caught: function, line and kind

For each case of checks/test_scored_statistics.py, the functions it covers are parsed and cut down to the statements the
scored keys depend on (a backward slice by name: a statement counts when it assigns a name a counted one reads, and a
branch test counts when a counted statement sits under it). On those statements a fault is planted, one per run:
  operator    + and - swapped, * and / swapped, ** made *
  comparison  a boundary moved (< and <=, > and >=), or the test turned round (< and >), == and !=
  constant    a number moved by one, or a fraction by a tenth of itself; True and False swapped
  extreme     min and max swapped
  negation    a ~ or not dropped
  subject     mathematics read as science, or verbal as history
Twelve inputs per fault (the plain and the edge one, and ten seeds), stopping at the first that fails. A fault no test
catches is an equivalent change (a different way to write the same value) or a gap in the tests, and a person says which:
READ below records it, and a new one fails. The names printed are of the source's functions, lines and kinds of fault, never a value.
"""
from __future__ import annotations

import argparse
import ast
import importlib
import os
import signal
import sys
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks"))
import test_scored_statistics as T  # noqa: E402

# The faults no test catches, read one by one (22 Dec 2026): {function: (how many, why)}. More than this in a function fails.
# "stream": the number that seeds a generator, which the scripted inputs replace. "shift": x - mean made x + mean before a
# regression that has an intercept, which gives the same slope. "other": it reaches only keys that are not scored here.
READ = {
    "v8e_stats": (2, "stream; shift"),
    "v8e4_stats": (2, "stream; shift"),
    "v8e5_stats": (3, "stream; shift; the 1e-12 beside an SD moved by a tenth, below what a double shows at these SDs"),
    "kp_end": (4, "other: two counts set to 0 on the line that starts the scored lists; two at the 1e-12 below which there is no "
                  "second model"),
    "v7d_end": (32, "other: 27 in SL1, C4t, C4m and the keys of the earlier harness, which stand on the way to C4S; a fourth third, "
                    "which nothing reads; GAP: four in the MISVAR form, which the case leaves off"),
    "c4_loo_thirds": (2, "the code for no third, which only has to differ from 0, 1 and 2"),
    "loo_deciles": (3, "a tenth cut, whose decile is still in the top third; the answer left out added or taken away, which is the "
                       "same for the wrong answers C4S reads; the guard for a learner of one answer, who has no third"),
    "n1_tipping": (1, "stream"),
    "lb_known": (1, "GAP: the guard against a recall of zero is not reached"),
    "p5_p6_rich": (3, "stream; GAP: which components a task draws; the spread of task difficulty, which cancels in P6"),
    "ps_skill_builder": (3, "an eleventh try changes no share of those that ended before the tenth; a tie with a uniform "
                            "draw; the guard when nobody ended early gives 0 either way"),
    "m1_m2_discussion": (2, "stream; other: the wrong-to-right count"),
    "m3_central": (3, "stream; other: the pairs arm's counts"),
    "ae_week_stats": (1, "shift, in the partial slope"),
    "stats": (1, "each pair of subjects read from the other side of a symmetric matrix"),
    "g2_time_share": (1, "a total time of 0 gives 0 / 0, which is undefined either way"),
    "m4_nominations": (1, "the width of an empty table"),
    "mf_gap_stats": (6, "three ways to number learner and component pairs, each still one number a pair or for an empty log; "
                        "three values for the first row, which has no attempt before it"),
    "n1_low_mean": (2, "stream"),
    "ps_or": (6, "four ways to number the strata, each still one number a stratum; two guards that act on a stratum of one "
                 "error, which adds 0 either way"),
    "ps_prep": (4, "two ways to number the items, each still one number an item; two values that stand before the first row"),
    "wicked_pooled": (4, "stream; the raters' error added or taken away, which is the same error; two at the 1e-12 below which the "
                         "learner variance is called none"),
    "stamina_stats": (1, "shift: the places are centred, so a learner's mean cancels"),
}
INPUTS = [(0, 0.0, False), (1, 10.0, True), (2, 3.0, False), (3, 1.0, True), (4, 7.0, False), (5, 0.5, True)]
# a case picks its edge by its seed, so these reach the edges the six above do not (the first covered rows need none)
INPUTS += [(s, 2.0, True) for s in (6, 7, 8, 9, 12, 15)]
SWAP = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult, ast.Pow: ast.Mult}
EDGE = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}
TURN = {ast.Lt: ast.Gt, ast.LtE: ast.GtE, ast.Gt: ast.Lt, ast.GtE: ast.LtE}
SUBJECT = {"MATHS": "SCIENCE", "VERBAL": "HISTORY"}
EXTREME = {"min": "max", "max": "min", "minimum": "maximum", "maximum": "minimum"}


def reads(node):
    """Names whose value is used under node. A name only assigned there is not one of them."""
    return {x.id for x in ast.walk(node) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load)}


def assigns(s):
    """Names a statement gives a value to, by assignment, a subscript, an in-place call or a loop."""
    if isinstance(s, ast.Assign):
        t = s.targets
    elif isinstance(s, (ast.AugAssign, ast.AnnAssign, ast.For)):
        t = [s.target]
    elif isinstance(s, (ast.FunctionDef,)):
        return {s.name}
    elif isinstance(s, ast.Expr) and isinstance(s.value, ast.Call) and isinstance(s.value.func, ast.Attribute):
        t = [s.value.func.value]
    else:
        return set()
    return {x.id for q in t for x in ast.walk(q) if isinstance(x, ast.Name)}


def key_values(s, keys):
    """The expressions a statement gives the scored keys, or [] when it writes none of them."""
    out = [v for x in ast.walk(s) if isinstance(x, ast.Dict) for k, v in zip(x.keys, x.values)
           if isinstance(k, ast.Constant) and k.value in keys]
    if isinstance(s, ast.Assign):
        t, v = s.targets[0], s.value
        pairs = zip(t.elts, v.elts) if isinstance(t, ast.Tuple) and isinstance(v, ast.Tuple) else [(t, v)]
        out += [b for a, b in pairs if isinstance(a, ast.Subscript) and isinstance(a.slice, ast.Constant) and a.slice.value in keys]
    if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call) and isinstance(s.value.func, ast.Attribute):   # out[key].append(x)
        a = s.value.func.value
        if isinstance(a, ast.Subscript) and isinstance(a.slice, ast.Constant) and a.slice.value in keys:
            out += s.value.args
    return out


def sliced(fn, keys):
    """The nodes of fn that the keys' values depend on. With no key written here (a helper), the whole body."""
    simple, parents = [], {}

    def walk(body, over):
        for s in body:
            parents[s] = over
            inner = [b for b in (getattr(s, "body", None), getattr(s, "orelse", None)) if isinstance(b, list) and b]
            simple.append(s)
            if inner and not isinstance(s, ast.FunctionDef):
                for b in inner:
                    walk(b, over + [s])
    walk(fn.body, [])
    nodes, need_, used = [], set(), set()

    def take(s, exprs):
        used.add(s)
        for e in exprs:
            nodes.append(e)
            need_.update(reads(e))
        for p in parents[s]:   # what decides whether, and how often, the statement runs
            if p not in used:
                used.add(p)
                h = p.test if isinstance(p, (ast.If, ast.While)) else p.iter if isinstance(p, ast.For) else None
                if h is not None:
                    nodes.append(h)
                    need_.update(reads(h))
    for s in simple:
        v = key_values(s, keys)
        if v and not getattr(s, "body", None):
            take(s, v)
    if not nodes:
        return [s for s in fn.body if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))]
    grew = True
    while grew:
        grew = False
        for s in simple:
            if s in used or not assigns(s) & need_ or isinstance(s, (ast.If, ast.While)):
                continue
            if isinstance(s, ast.For):
                continue   # its header is taken when a statement under it is
            take(s, [s] if not isinstance(s, ast.Expr) else [s.value])
            grew = True
    return nodes


def faults(nodes):
    """(node, kind, apply) for each fault; apply edits the node in place."""
    for root in nodes:
        for x in ast.walk(root):
            if isinstance(x, (ast.BinOp, ast.AugAssign)) and type(x.op) in SWAP:
                yield x, "operator", lambda n: setattr(n, "op", SWAP[type(n.op)]())
            elif isinstance(x, ast.Compare) and len(x.ops) == 1:
                if type(x.ops[0]) in EDGE:
                    yield x, "comparison: boundary", lambda n: setattr(n, "ops", [EDGE[type(n.ops[0])]()])
                if type(x.ops[0]) in TURN:
                    yield x, "comparison: direction", lambda n: setattr(n, "ops", [TURN[type(n.ops[0])]()])
            elif isinstance(x, ast.UnaryOp) and isinstance(x.op, (ast.Invert, ast.Not)):
                yield x, "negation dropped", lambda n: setattr(n, "_drop", True)
            elif isinstance(x, ast.Constant) and isinstance(x.value, bool):
                yield x, "constant", lambda n: setattr(n, "value", not n.value)
            elif isinstance(x, ast.Constant) and isinstance(x.value, int):
                yield x, "constant", lambda n: setattr(n, "value", n.value + 1)
            elif isinstance(x, ast.Constant) and isinstance(x.value, float):
                yield x, "constant", lambda n: setattr(n, "value", n.value * 1.1 if n.value else 0.1)
            elif isinstance(x, ast.Attribute) and x.attr in SUBJECT:
                yield x, "subject", lambda n: setattr(n, "attr", SUBJECT[n.attr])
            elif isinstance(x, ast.Call):
                f = x.func
                nm = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else None
                if nm in EXTREME:
                    yield x, "extreme", lambda n: (setattr(n.func, "id", EXTREME[n.func.id]) if isinstance(n.func, ast.Name)
                                                   else setattr(n.func, "attr", EXTREME[n.func.attr]))


class _Drop(ast.NodeTransformer):
    def visit_UnaryOp(self, n):
        self.generic_visit(n)
        return n.operand if getattr(n, "_drop", False) else n


def where(f):
    """(file, function) of a covered function: patterns.py's by its name, another file's as file:function."""
    return tuple(f.split(":")) if ":" in f else ("patterns.py", f)


def plan():
    """[(case, file, function, index)] for every fault, over distinct nodes."""
    out = []
    for case, (_, fns, keys) in T.CASES.items():
        for file, fn in [where(f) for f in fns]:
            out += [(case, file, fn, i) for i in range(len(sites(case, file, fn)[1]))]
    return out


def sites(case, file, fn):
    """A fresh tree and its faults, in a fixed order, each node and kind once."""
    keys = set(T.CASES[case][2])
    tree = ast.parse((T.MODEL / file).read_text())
    nodes = sliced(next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == fn), keys)
    seen, out = set(), []
    for x, kind, f in faults(nodes):
        if (id(x), kind) not in seen:
            seen.add((id(x), kind))
            out.append((x, kind, f))
    return tree, sorted(out, key=lambda t: (t[0].lineno, t[0].col_offset, t[1]))


class Slow(Exception):
    pass


def _alarm(*_):
    raise Slow


def one(job):
    """Plant one fault, run the case, say whether a test failed."""
    case, file, fn, i = job
    tree, fs = sites(case, file, fn)
    x, kind, f = fs[i]
    line = x.lineno
    f(x)
    tree = ast.fix_missing_locations(_Drop().visit(tree))
    P = importlib.import_module(file[:-3])
    signal.signal(signal.SIGALRM, _alarm)
    old = getattr(P, fn)
    caught = None
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == fn)
            ns: dict = {}
            exec(compile(ast.Module(body=[node], type_ignores=[]), file, "exec"), P.__dict__, ns)
            setattr(P, fn, ns[fn])
            for a in INPUTS:
                signal.setitimer(signal.ITIMER_REAL, 5)
                try:
                    T.CASES[case][0](*a)
                except Exception as e:   # noqa: BLE001  a wrong value, a crash and a hang all count as caught
                    caught = type(e).__name__
                    break
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
        finally:
            setattr(P, fn, old)
    return case, file, fn, line, kind, caught


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--survivors", action="store_true")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = ap.parse_args()
    for case, (test, _, _) in T.CASES.items():   # a test that fails on the code as it is proves nothing about a fault
        for i in INPUTS:
            test(*i)
    jobs = plan()
    with ProcessPoolExecutor(a.jobs) as ex:
        got = list(ex.map(one, jobs, chunksize=4))
    total, hit = Counter(), Counter()
    for case, *_, caught in got:
        total[case] += 1
        hit[case] += caught is not None
    for case, (_, _, keys) in T.CASES.items():
        print(f"{case:8s} {hit[case]:4d} of {total[case]:4d} caught  {', '.join(keys)}")
    n, k = sum(total.values()), sum(hit.values())
    left = Counter(fn for _, _, fn, _, _, caught in got if caught is None)
    new = {fn: c for fn, c in left.items() if c > READ.get(fn, (0, ""))[0]}
    print(f"all      {k:4d} of {n:4d} caught, score {k / n:.4f}; {sum(left.values())} left, "
          f"{'each read (READ)' if not new else 'NOT ALL READ: ' + str(new)}")
    if a.survivors:
        for case, file, fn, line, kind, caught in got:
            if caught is None:
                print(f"survives  {case}  {file}:{line} {fn}  {kind}")
    none = [c for c in T.CASES if not hit[c]]
    if none:
        print("a case that catches nothing: " + ", ".join(none))
    return 1 if none or new else 0


if __name__ == "__main__":
    raise SystemExit(main())
