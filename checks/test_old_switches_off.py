"""Five switches older than this repository are absent when off: OBS_2PL, V8E with EXT_TRANSIENT, V8E2 and V8E4 in
world.py, and the item-memory switches of facts.py (U_SD, S_RET, REENCODE).

These replace five SLOW tests of model/checks.py that compared a whole run with a stored output of the history before
1.0.0. Neither the outputs nor that history is in this repository, and later adopted defaults moved the runs away from
them. Each switch is instead taken out of the current file: its name is replaced by its off value wherever it is read, and
the branches that can then never run are removed. Two things must hold.

  absent   nothing outside the switch's own functions still reads its constants or calls its functions
  same     a run with the switch set to off equals, byte for byte, a run of the file without it: every array of the
           world, the random stream's state and the four kinds of test score (facts.py: every fact paradigm's result)

What they do not show, and the old tests did: that the off setting gives the numbers of the version before the switch, or
that patterns.py's older harness settings do. No file here can show that.

Each check is shown able to fail. On, or at another value, every switch changes the run, and a planted fault per group
(one read of a constant moved outside its branch) is caught by `absent`.

    python3 checks/test_old_switches_off.py        # about a minute
"""
import ast
import os
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import facts as F  # noqa: E402
import response as R  # noqa: E402
import world as W  # noqa: E402
sys.path.insert(0, str(ROOT / "checks"))
from without_switch import load, reads  # noqa: E402

VALUE = ("V8F_AF", "V8F", "V8E5", "VALUE_UNITS", "V8E4", "V8E2", "V8E", "SC_V7W", "EXT_TRANSIENT")  # each built on later ones


class Fold(ast.NodeTransformer):
    """The code with some names fixed at a value: they become constants, a test that is then known picks its branch, and
    nothing after a return that always happens is kept."""

    def __init__(self, values):
        self.values = dict(values)

    def visit_Name(self, x):
        if isinstance(x.ctx, ast.Load) and x.id in self.values:
            return ast.copy_location(ast.Constant(self.values[x.id]), x)
        return x

    @staticmethod
    def truth(x):
        """True or False when the test's truth is known, else None."""
        if isinstance(x, ast.Constant):
            return bool(x.value)
        if isinstance(x, ast.BoolOp):
            stop = isinstance(x.op, ast.Or)     # what one part must be to settle it
            got = [Fold.truth(v) for v in x.values]
            return stop if stop in got else (not stop if None not in got else None)
        if isinstance(x, ast.UnaryOp) and isinstance(x.op, ast.Not):
            t = Fold.truth(x.operand)
            return None if t is None else not t
        if isinstance(x, ast.Compare) and all(isinstance(v, ast.Constant) for v in [x.left] + x.comparators):
            return bool(eval(compile(ast.fix_missing_locations(ast.Expression(x)), "<test>", "eval")))
        return None

    def visit_IfExp(self, x):
        x = self.generic_visit(x)
        t = self.truth(x.test)
        return x if t is None else x.body if t else x.orelse

    def visit_BoolOp(self, x):
        """`a and 0` keeps a, whose value may matter; parts that decide nothing go."""
        x = self.generic_visit(x)
        skip = isinstance(x.op, ast.And)        # a part this true (and) or this false (or) that is not last decides nothing
        keep = [v for v in x.values[:-1] if self.truth(v) is not skip] + x.values[-1:]
        for k, v in enumerate(keep[:-1]):
            if self.truth(v) is (not skip):     # and what follows a part that settles it never runs
                keep = keep[:k + 1]
                break
        x.values = keep
        return keep[0] if len(keep) == 1 else x

    def block(self, body):
        out = []
        for st in body:
            st = self.visit(st)
            for s in st if isinstance(st, list) else [st] if st is not None else []:
                out.append(s)
                if isinstance(s, (ast.Return, ast.Raise)):
                    return out
        return out

    def visit_If(self, x):
        x.test = self.visit(x.test)
        t = self.truth(x.test)
        if t is not None:
            return self.block(x.body if t else x.orelse) or None
        x.body, x.orelse = self.block(x.body) or [ast.Pass()], self.block(x.orelse)
        return x

    def visit_FunctionDef(self, x):
        keep = dict(self.values)
        bound = [n.id for n in ast.walk(x) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)]
        args = {a.arg for a in ast.walk(x.args) if isinstance(a, ast.arg)}
        assert not set(self.values) & (set(bound) | args), f"{x.name} rebinds a switch"
        for st in x.body:       # a local set once, at the top level, to something now constant is that constant from there on
            if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name) \
                    and bound.count(st.targets[0].id) == 1:
                v = self.visit(ast.parse(ast.unparse(st.value), mode="eval").body)
                if isinstance(v, ast.Constant) and isinstance(v.value, (int, float)):
                    self.values[st.targets[0].id] = v.value
        x.body = self.block(x.body) or [ast.Pass()]
        self.values = keep
        return x

    def generic_visit(self, x):
        for name in ("body", "orelse", "finalbody"):
            v = getattr(x, name, None)
            if isinstance(v, list) and not isinstance(x, ast.Module):
                setattr(x, name, self.block(v) or ([ast.Pass()] if name == "body" else []))
        return super().generic_visit(x) if isinstance(x, (ast.expr, ast.Module)) or not hasattr(x, "body") else self.rest(x)

    def rest(self, x):
        """The parts of a for, while, with or try that are not blocks."""
        for name, v in ast.iter_fields(x):
            if name in ("body", "orelse", "finalbody"):
                continue
            if isinstance(v, list):
                setattr(x, name, [self.visit(e) if isinstance(e, ast.AST) else e for e in v])
            elif isinstance(v, ast.AST):
                setattr(x, name, self.visit(v))
        return x


def left(tree, own):
    """{name: the statements outside `own` that still read it} for the names `own` matches. A function that now only
    returns a number (v8e4_es, called everywhere, returns 0 when off) does nothing, so calling it is allowed."""
    idle = set()
    for f in tree.body:
        if isinstance(f, ast.FunctionDef):
            body = [s for s in f.body if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))]
            if len(body) == 1 and isinstance(body[0], ast.Return) and isinstance(body[0].value, ast.Constant):
                idle.add(f.name)
    return {k: sorted(map(str, who - {n for n in who if n and own.fullmatch(n)})) for k, who in reads(tree).items()
            if own.fullmatch(k) and k not in idle and {n for n in who if not (n and own.fullmatch(n))}}


def run(M, days=7, n=300):
    keep = M.N_LEARNERS, dict(R.GUESS)
    M.N_LEARNERS = n
    try:
        w = M.build(0)
        for _ in range(days):
            M.school_day(w)
        out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
        for form in (None, 9101):
            for table in (False, True):
                out["score", form, table] = np.asarray(M.test_score(w, M.MATHS, form=form, item_table=table)).tobytes()
        out["rng"] = repr(w.rng.bit_generator.state)
        return out
    finally:
        M.N_LEARNERS = keep[0]
        R.GUESS = keep[1]


def fact_run(M):
    return repr(M.fact_patterns(LEARNERS, np.random.default_rng(7900)))


def off(*names):
    return {k: 0 for k in names}


# group: (the values that make it off, the switch's own names, on values that must change the run, a planted fault)
WORLD = {
    "OBS_2PL": (off("OBS_2PL"), r"OBS_(COMP_SD|LOGA_SD|LOGA_SD_CR|C_MC|ABILITY_SD|B_RATIO)|obs_loga_sd", {"OBS_2PL": 1},
                ("comp_offset = rng.normal(scale=OBS_COMP_SD if OBS_2PL else 0.3, size=K)",
                 "comp_offset = rng.normal(scale=OBS_COMP_SD, size=K)")),
    # on the base as it ships, V8E2 on: V8E's code and V8E2's share one function, which the two settings together decide
    "V8E and EXT_TRANSIENT": ({**off("V8E", "EXT_TRANSIENT"), "V8E2": 1}, r"EXT_RETAIN|V8E_WB|V8E_WP", None,
                              ("    if EXT_TRANSIENT:  # outstanding", "    if V8E2:  # outstanding")),
    "V8E2 and what is built on it": (off(*VALUE), r"V8E2?_(?!SIG0)\w+|V8E[45]_\w+|V8F_\w+|v8e2?_(?!sig0)\w+|v8e4_\w+|v8f_\w+|EXT_RETAIN",
                                     {"V8E2": 1},
                                     ("    if V8E2:  # RATE_V's value term removed", "    if V8E2_BV:  # RATE_V's value term removed")),
    "V8E4": (off("V8F_AF", "V8F", "V8E5", "V8E4"), r"V8E4_\w+", {"V8E4": 1},
             ("    if V8E4:  # expectancy's direct term", "    if V8E2:  # expectancy's direct term")),
}
FACTS = ({"U_SD": 0.0, "S_RET": 1.0, "REENCODE": False}, r"U_TAU", ({"U_SD": 0.5}, {"S_RET": 0.5}),
         ("if U_SD > 0 and t > self.u_t:", "if t > self.u_t:"))


def with_values(M, values, fn):
    keep = {k: getattr(M, k) for k in values}
    try:
        for k, v in values.items():
            setattr(M, k, v)
        return fn(M)
    finally:
        for k, v in keep.items():
            setattr(M, k, v)


def group(name, M, file, fn, values, own, ons, fault):
    src, own = (MODEL / file).read_text(), re.compile(own)

    def without(text):
        return ast.fix_missing_locations(Fold(values).visit(ast.parse(text)))
    tree = without(src)
    assert any(own.fullmatch(k) for k in reads(ast.parse(src))), f"{name}: the file reads none of the switch's names"
    got = left(tree, own)
    assert not got, f"{name}: still read with the switch out: {got}"
    assert src.count(fault[0]) == 1, f"{name}: the planted fault's line has moved: {fault[0]!r}"
    assert left(without(src.replace(*fault)), own), f"{name}: the planted fault is not caught"
    ref = with_values(M, values, fn)
    gone = load(f"{file[:-3]}_without_{len(LOADED)}", ast.unparse(tree))
    LOADED.append(gone)
    assert fn(gone) == ref, f"{name}: off differs from the code without the switch"
    for on in ons:
        assert with_values(M, {**values, **on}, fn) != ref, f"{name}: {on} changes nothing, so the comparison cannot fail"
    print(f"  ok    {name}", flush=True)


LOADED = []
LEARNERS = None


def main():
    global LEARNERS
    for name, (values, own, on, fault) in WORLD.items():
        if on is None:      # V8E and EXT_TRANSIENT are refused beside V8E2, so each is switched on with the stack off
            ons = [{**off(*VALUE), "V8E": 1}, {**off(*VALUE), "EXT_TRANSIENT": 1}]
            base = with_values(W, off(*VALUE), run)
            assert all(with_values(W, o, run) != base for o in ons), f"{name}: switching one on changes nothing"
            ons = []
        else:
            ons = [on]
        group(name, W, "world.py", run, values, own, ons, fault)
    LEARNERS = F.learners(W.build(0))
    group("facts.py: U_SD, S_RET, REENCODE", F, "facts.py", fact_run, *FACTS)
    print("OLD SWITCHES OFF: PASS (absent from the code that runs, and the same run byte for byte)")


if __name__ == "__main__":
    main()
