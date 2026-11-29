"""
The balsa prototype's sign reader (rig 0, PLAYBOOK 5d; used by balsa.py). Reads the sign of a world.py statement's
written value with respect to one of the expressions it reads, from the code, at world.py's defaults. Nothing is run.

mono(expr, target) -> (sign, coef): sign +1 / -1 / 0 / None (None: the code alone does not fix it, at typical values),
coef a float when the derivative is a constant (a linear term with a constant coefficient), else None.

Rules (derivative of the statement's value with respect to `target`, matched by ast.unparse text):
  sums add (a constant-coefficient sum of mixed signs is decided by its arithmetic); products and quotients use the
  product rule with value signs; exp, sqrt, log, clip, max/min, mean, sum, copy, astype and indexing are increasing;
  a comparison with a random draw (`u < p`) is stochastically monotone (P(true) rises with p); `~a` and `-a` flip;
  `&` and `|` of events are increasing in each; np.where(c, a, b) adds the branches and, through c, the sign of a - b;
  a conditional expression on a module switch takes its live branch at the defaults; world.py helpers are read
  through a table of argument signs (WF, each entry read off the helper's code); anything else is None.
Value signs (needed by the product rule) come from module constants, a table of non-negative world attributes
(ATTR_NONNEG), unit-interval quantities (UNIT: probabilities, shares, theta/L at typical values theta < L), the local
definition when a local has one, and helper return signs (WF_VALUE).
"""
from __future__ import annotations

import ast
import itertools
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORLD = HERE / "world.py"

# world attributes that are non-negative by construction (counts, levels, half-lives, probabilities, shares)
ATTR_NONNEG = {"theta", "theta0", "peak", "half", "fam", "fam_peak", "span", "k_tilde", "M", "stab", "prac_n", "pK",
               "prof", "together", "help_recv", "help_given", "week_n", "week_correct", "yesterday_acc", "sc", "prim",
               "prim_peak", "sim", "afford", "item_dist", "lure", "discrim", "last_prac", "decay_cal", "rev_day",
               "last_seen", "item_ext", "assigned", "skipped", "quit_days", "prac_days", "err_run", "readout_u", "pi",
               "day", "cycle"}
# shares and probabilities: in [0, 1]
UNIT = {"yesterday_acc", "fam", "span", "lure", "prim", "readout_u", "notice", "kn", "q", "p", "p0", "p_l", "p_r",
        "frac", "R", "act", "fam_f", "q_rec", "ph", "e_rg", "conf", "pr", "p_skip", "on_board"}
NP_INCR = {"exp", "sqrt", "log", "log1p", "tanh", "float", "int", "asarray", "array", "atleast_1d", "nan_to_num",
           "cumsum", "sum", "mean", "nanmean", "max", "min", "round", "broadcast_to", "take_along_axis", "abs_pos",
           "copy", "ravel", "squeeze", "column_stack"}
METH_INCR = {"mean", "sum", "copy", "astype", "max", "min", "clip", "ravel", "cumsum", "reshape", "item"}
# world.py helpers: sign of the return in each argument after w (positional), read off each helper's code
WF = {
    "known": [1],                       # USE_KNOWN / (1 + exp(-KN_K (frac - auto)))
    "respond": [1, 1],                  # kn (1 - SLIP) + (1 - kn) q: in q +; in kn + while q < 1 - SLIP (typical)
    "logistic_resp": [1],
    "ability": [1],                     # 1.6 ln(theta / .6)
    "item_eta": [1, 0],                 # A - delta_item[item]
    "retrievability": [1, -1],          # (1 + F t / S)^-C
    "judged": [0, 0, 1],                # (w, idx, d, p): calibrated estimate, increasing in p
    "rate": [0],
    "goals": [0, 0],
    "value_units": [0, 0],              # raw value at the defaults (VALUE_UNITS off)
    "prior_z": [0, 0],
    "mis_get": [0, 0, 0],
    "observed": [1, 0, 1, 1, 1],        # RSP.observed(q, mc, *recognition): + in q while recognition < 1; + in each
    "lure_pick": [1],
    "floor": [0],
    "sigmoid": [1],
    "z": [1],                           # a local lambda: cohort z-score, increasing
}
WF_VALUE = {"known": 1, "respond": 1, "logistic_resp": 1, "retrievability": 1, "judged": 1, "rate": 1, "limit": 1,
            "capacity": 1, "belonging": 1, "anchor_strength": 1, "readiness": 1, "mis_get": 1, "puberty": 1,
            "peer_weight": 1, "age": 1, "auto_at": 1, "obs_item_sd": 1, "obs_loga_sd": 1, "resp_sd": 1,
            "v8e2_sigma": 1, "v8f_ca": 1, "board_chance": 1, "observed": 1, "floor": 1, "lure_pick": 1,
            "quit_chance": 1, "schema_cue": 1, "calendar": 1, "comp": 1}


def add(a, b):
    if a == 0:
        return b
    if b == 0:
        return a
    if a is None or b is None:
        return None
    return a if a == b else None


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    if a is None or b is None:
        return None
    return a * b


def neg(a):
    return None if a is None else -a


class Reader:
    def __init__(self, module, src=None):
        self.mod = module
        self.src = src if src is not None else WORLD.read_text()
        self.tree = ast.parse(self.src)
        self.funcs = {}
        self._collect(self.tree.body, None)
        self.fn = None

    def _collect(self, body, parent):
        for n in body:
            if isinstance(n, ast.FunctionDef):
                q = f"{parent}.{n.name}" if parent else n.name
                self.funcs.setdefault(q, n)
                self._collect(n.body, q)
            elif isinstance(n, ast.ClassDef):
                self._collect(n.body, n.name)

    # ------------------------------------------------------------------ statements
    def find(self, fn, code):
        """The innermost statement of function fn whose source contains `code` (exactly one, else an error)."""
        f = self.funcs[fn]
        hits = []

        def walk(body):  # live statements only: a branch on a module switch that is off at the defaults is skipped
            for n in body:
                if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                    continue
                if isinstance(n, ast.If):
                    sv = self.switch(n.test)
                    if sv is not False:
                        walk(n.body)
                    if sv is not True:
                        walk(n.orelse)
                elif isinstance(n, (ast.For, ast.While, ast.With)):
                    walk(n.body)
                    walk(getattr(n, "orelse", []))
                elif isinstance(n, ast.Try):
                    walk(n.body)
                else:
                    seg = ast.get_source_segment(self.src, n) or ""
                    if code in seg:
                        hits.append(n)
        walk(f.body)
        if len(hits) != 1:
            raise LookupError(f"{fn}: {len(hits)} statements contain {code!r}")
        return hits[0]

    def stmt_sign(self, fn, code, target):
        """(sign, coef, line) of the statement's written value with respect to target."""
        n = self.find(fn, code)
        self.fn = self.funcs[fn]
        if isinstance(n, ast.Assign):
            s = self.mono(n.value, target)
        elif isinstance(n, ast.AugAssign):
            s = self.mono(n.value, target)
            if isinstance(n.op, ast.Sub):
                s = (neg(s[0]), None if s[1] is None else -s[1])
            elif isinstance(n.op, ast.Mult):
                s = (mul(s[0], self.vsign(n.target)), None)
        elif isinstance(n, ast.Return):
            s = self.mono(n.value, target)
        elif isinstance(n, ast.Expr):
            v = n.value
            if isinstance(v, ast.Call) and getattr(v.func, "attr", None) == "at" and len(v.args) >= 3:
                s = self.mono(v.args[2], target)   # np.add.at(arr, idx, vals)
            elif isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == "mis_set":
                s = self.mono(v.args[4], target)   # mis_set(w, i, k, c, new)
            else:
                s = self.mono(v, target)
        else:
            s = (None, None)
        return s[0], s[1], n.lineno

    # ------------------------------------------------------------------ helpers
    def has(self, node, target):
        """target occurs in node as a value (not only inside .shape / .size / len())."""
        if isinstance(node, ast.Attribute) and node.attr in ("shape", "size", "ndim", "dtype"):
            return False
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "len":
            return False
        if ast.unparse(node) == target:
            return True
        return any(self.has(x, target) for x in ast.iter_child_nodes(node))

    def const_value(self, node):
        """A float when node is built only from numbers and module constants."""
        try:
            names = {x.id for x in ast.walk(node) if isinstance(x, ast.Name)}
            if any(not nm.isupper() or not hasattr(self.mod, nm) for nm in names):
                return None
            if any(isinstance(x, (ast.Call, ast.Attribute, ast.Subscript)) for x in ast.walk(node)):
                return None
            v = eval(compile(ast.Expression(node), "<c>", "eval"), vars(self.mod))
            return float(v) if isinstance(v, (int, float, bool)) else None
        except Exception:
            return None

    def switch(self, test):
        v = self.const_value(test)
        return None if v is None else bool(v)

    def local_def(self, name):
        if self.fn is None:
            return None
        defs = [n.value for n in ast.walk(self.fn) if isinstance(n, ast.Assign) and len(n.targets) == 1
                and isinstance(n.targets[0], ast.Name) and n.targets[0].id == name]
        own = [d for d in defs if not any(isinstance(x, ast.Name) and x.id == name for x in ast.walk(d))]
        return own

    def unit(self, node, depth=0):
        """True when node's value lies in [0, 1] at typical values."""
        if isinstance(node, ast.Constant):
            return isinstance(node.value, (int, float)) and 0 <= node.value <= 1
        c = self.const_value(node)
        if c is not None:
            return 0 <= c <= 1
        if isinstance(node, ast.Name):
            if node.id in UNIT:
                return True
            if depth < 3:
                d = self.local_def(node.id)
                return bool(d) and all(self.unit(x, depth + 1) for x in d)
            return False
        if isinstance(node, ast.Attribute):
            return node.attr in UNIT
        if isinstance(node, ast.Subscript):
            return self.unit(node.value, depth)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            # 1 / (1 + exp(.)) and theta / L (typical theta < L)
            if isinstance(node.left, ast.Constant) and node.left.value == 1 and isinstance(node.right, ast.BinOp) \
                    and isinstance(node.right.op, ast.Add) and isinstance(node.right.left, ast.Constant) \
                    and node.right.left.value == 1 and self.vsign(node.right.right, depth + 1) == 1:
                return True
            txt = ast.unparse(node)
            return "theta" in ast.unparse(node.left) and ("L" in ast.unparse(node.right) or "limit" in txt)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            return self.unit(node.left, depth) and self.unit(node.right, depth)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Sub):
            return isinstance(node.left, ast.Constant) and node.left.value == 1 and self.unit(node.right, depth)
        if isinstance(node, ast.Call):
            nm = self.fname(node)
            if nm in ("known", "logistic_resp", "retrievability", "judged", "respond", "observed", "lure_pick",
                      "belonging", "quit_chance", "board_chance"):
                return True
            if nm in ("clip",) and len(node.args) == 3:
                lo, hi = self.const_value(node.args[1]), self.const_value(node.args[2])
                return lo is not None and hi is not None and lo >= 0 and hi <= 1
            if nm == "minimum" and any(self.const_value(a) == 1 for a in node.args):
                return all(self.vsign(a) == 1 for a in node.args)
        if isinstance(node, ast.Compare):
            return True
        return False

    def fname(self, call):
        f = call.func
        if isinstance(f, ast.Name):
            return f.id
        if isinstance(f, ast.Attribute):
            return f.attr
        return None

    # ------------------------------------------------------------------ value sign
    def vsign(self, node, depth=0):
        if depth > 30:
            return None
        if isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, bool):
                return 1
            if isinstance(v, (int, float)):
                return 0 if v == 0 else (1 if v > 0 else -1)
            return None
        c = self.const_value(node)
        if c is not None:
            return 0 if c == 0 else (1 if c > 0 else -1)
        if isinstance(node, ast.Name):
            if node.id in UNIT:
                return 1
            d = self.local_def(node.id)
            if d and depth < 24:
                ss = {self.vsign(x, depth + 1) for x in d}
                return ss.pop() if len(ss) == 1 else None
            return None
        if isinstance(node, ast.Attribute):
            if node.attr == "T" or node.attr == "real":
                return self.vsign(node.value, depth + 1)
            return 1 if node.attr in ATTR_NONNEG or node.attr in UNIT else None
        if isinstance(node, ast.Subscript):
            return self.vsign(node.value, depth + 1)
        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return neg(self.vsign(node.operand, depth + 1))
            return 1 if isinstance(node.op, (ast.Invert, ast.Not)) else None
        if isinstance(node, ast.BinOp):
            a, b = self.vsign(node.left, depth + 1), self.vsign(node.right, depth + 1)
            if isinstance(node.op, (ast.Mult, ast.Div, ast.MatMult)):
                return mul(a, b)
            if isinstance(node.op, ast.Add):
                return add(a, b) if (a is None or b is None or a != -b) else None
            if isinstance(node.op, ast.Sub):
                if isinstance(node.left, ast.Constant) and node.left.value == 1 and self.unit(node.right):
                    return 1
                r = node.right   # a - c a with constant c
                if isinstance(r, ast.BinOp) and isinstance(r.op, ast.Mult):
                    for x, y in ((r.left, r.right), (r.right, r.left)):
                        cv = self.const_value(x)
                        if cv is not None and ast.unparse(y) == ast.unparse(node.left):
                            return mul(a, 1 if cv < 1 else (-1 if cv > 1 else 0))
                return add(a, neg(b)) if (a is None or b is None or a != b or a == 0) else None
            if isinstance(node.op, ast.Pow):
                return 1 if a == 1 else None
            if isinstance(node.op, (ast.BitAnd, ast.BitOr)):
                return 1
            return None
        if isinstance(node, ast.Compare) or isinstance(node, ast.BoolOp):
            return 1
        if isinstance(node, ast.IfExp):
            sv = self.switch(node.test)
            if sv is not None:
                return self.vsign(node.body if sv else node.orelse, depth + 1)
            a, b = self.vsign(node.body, depth + 1), self.vsign(node.orelse, depth + 1)
            return a if a == b else None
        if isinstance(node, ast.Call):
            nm = self.fname(node)
            if nm in ("exp", "sqrt", "abs", "len", "bincount", "random", "uniform", "poisson", "binomial",
                      "geometric", "flatnonzero", "ones", "ones_like"):
                return 1
            if nm in ("zeros", "zeros_like"):
                return 0
            if nm == "maximum" and any(self.vsign(a, depth + 1) in (0, 1) for a in node.args):
                return 1
            if nm == "select" and len(node.args) >= 2 and isinstance(node.args[1], (ast.List, ast.Tuple)):
                ss = {self.vsign(a, depth + 1) for a in list(node.args[1].elts) + node.args[2:]}
                return 1 if ss <= {0, 1} else None
            if nm == "z":
                return None
            if nm == "minimum":
                ss = {self.vsign(a, depth + 1) for a in node.args}
                return ss.pop() if len(ss) == 1 else None
            if nm == "clip" and len(node.args) >= 2 and self.vsign(node.args[1], depth + 1) in (0, 1):
                return 1
            if nm == "where" and len(node.args) == 3:
                a, b = self.vsign(node.args[1], depth + 1), self.vsign(node.args[2], depth + 1)
                if a == b or b == 0:
                    return a
                return b if a == 0 else None
            is_np = isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and \
                node.func.value.id in ("np", "math")
            if nm in METH_INCR and isinstance(node.func, ast.Attribute) and not is_np:
                return self.vsign(node.func.value, depth + 1)
            if nm in ("mean", "sum", "nanmean", "asarray", "array", "atleast_1d", "broadcast_to",
                      "take_along_axis", "nan_to_num", "float") and node.args:
                return self.vsign(node.args[0], depth + 1)
            if nm in WF_VALUE:
                return WF_VALUE[nm]
            return None
        return None

    # ------------------------------------------------------------------ derivative sign
    def mono(self, node, target):
        """(sign, coef) of d node / d target."""
        if ast.unparse(node) == target:
            return 1, 1.0
        if not self.has(node, target):
            return 0, 0.0
        if isinstance(node, ast.Attribute) and node.attr in ("shape", "size", "ndim", "dtype"):
            return 0, 0.0
        if isinstance(node, ast.Attribute) and node.attr == "T":
            return self.mono(node.value, target)
        if isinstance(node, ast.Call) and self.fname(node) == "len":
            return 0, 0.0
        if isinstance(node, ast.Subscript):
            if self.has(node.value, target):
                return self.mono(node.value, target)
            return 0, 0.0     # the target is only an index
        if isinstance(node, ast.UnaryOp):
            s, c = self.mono(node.operand, target)
            if isinstance(node.op, (ast.USub, ast.Invert, ast.Not)):
                return neg(s), (None if c is None else -c)
            return s, c
        if isinstance(node, ast.BinOp):
            op = node.op
            (sa, ca), (sb, cb) = self.mono(node.left, target), self.mono(node.right, target)
            if isinstance(op, (ast.Add, ast.Sub)):
                if isinstance(op, ast.Sub):
                    sb, cb = neg(sb), (None if cb is None else -cb)
                if ca is not None and cb is not None:
                    tot = ca + cb
                    return (0 if abs(tot) < 1e-12 else (1 if tot > 0 else -1)), tot
                return add(sa, sb), None
            if isinstance(op, (ast.BitAnd, ast.BitOr)):
                return add(sa, sb), None
            if isinstance(op, (ast.Mult, ast.MatMult)):
                va, vb = self.vsign(node.left), self.vsign(node.right)
                ka, kb = self.const_value(node.left), self.const_value(node.right)
                s = add(mul(sa, vb), mul(va, sb))
                if sb == 0 and kb is not None and ca is not None:
                    return s, ca * kb
                if sa == 0 and ka is not None and cb is not None:
                    return s, ka * cb
                return s, None
            if isinstance(op, ast.Div):
                va, vb = self.vsign(node.left), self.vsign(node.right)
                kb = self.const_value(node.right)
                s = add(mul(sa, vb), neg(mul(va, sb)))
                if sb == 0 and kb not in (None, 0) and ca is not None:
                    return s, ca / kb
                return s, None
            if isinstance(op, ast.Pow):
                if sb == 0:
                    e = self.const_value(node.right)
                    if e is not None and self.vsign(node.left) in (1, None):
                        return (mul(sa, 1 if e > 0 else -1) if e != 0 else 0), None
                    return None, None
                if sa == 0:
                    bse = self.const_value(node.left)
                    if bse is not None and bse > 0:
                        return mul(sb, 1 if bse > 1 else (-1 if bse < 1 else 0)), None
                return None, None
            return None, None
        if isinstance(node, ast.Compare):
            if len(node.ops) != 1:
                return None, None
            op, l, r = node.ops[0], node.left, node.comparators[0]
            sl, sr = self.mono(l, target)[0], self.mono(r, target)[0]
            if isinstance(op, (ast.Lt, ast.LtE)):
                return add(sr, neg(sl)), None
            if isinstance(op, (ast.Gt, ast.GtE)):
                return add(sl, neg(sr)), None
            return None, None
        if isinstance(node, ast.BoolOp):
            s = 0
            for v in node.values:
                s = add(s, self.mono(v, target)[0])
            return s, None
        if isinstance(node, ast.IfExp):
            sv = self.switch(node.test)
            if sv is not None:
                return self.mono(node.body if sv else node.orelse, target)
            if self.has(node.test, target):
                return None, None
            return add(self.mono(node.body, target)[0], self.mono(node.orelse, target)[0]), None
        if isinstance(node, ast.Tuple):
            s = 0
            for v in node.elts:
                s = add(s, self.mono(v, target)[0])
            return s, None
        if isinstance(node, ast.Call):
            return self.mono_call(node, target)
        return None, None

    def mono_call(self, node, target):
        nm = self.fname(node)
        f = node.func
        args = node.args
        is_np = isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in ("np", "math")
        if isinstance(f, ast.Attribute) and not is_np and nm in METH_INCR and self.has(f.value, target) and \
                not any(self.has(a, target) for a in args):
            return self.mono(f.value, target)
        if nm in ("exp",) and args:
            s, _ = self.mono(args[0], target)
            return s, None
        if nm in NP_INCR and args and not any(self.has(a, target) for a in args[1:]):
            s, c = self.mono(args[0], target)
            return s, (c if nm in ("float", "asarray", "array", "atleast_1d", "broadcast_to") else None)
        if nm in ("maximum", "minimum", "fmax", "fmin", "max", "min"):
            s = 0
            for a in args:
                s = add(s, self.mono(a, target)[0])
            return s, None
        if nm == "clip" and args:
            if any(self.has(a, target) for a in args[1:]):
                return None, None
            return self.mono(args[0], target)[0], None
        if nm == "where" and len(args) == 3:
            sc = self.mono(args[0], target)[0]
            part = add(self.mono(args[1], target)[0], self.mono(args[2], target)[0])
            if sc == 0:
                return part, None
            diff = self.vsign(ast.BinOp(args[1], ast.Sub(), args[2]))
            return add(part, mul(sc, diff)), None
        if nm == "select":
            if self.has(args[0], target):
                return None, None
            s = 0
            for a in list(args[1].elts if isinstance(args[1], (ast.List, ast.Tuple)) else []) + args[2:]:
                s = add(s, self.mono(a, target)[0])
            return s, None
        if nm == "binomial" and len(args) == 2:
            return add(self.mono(args[0], target)[0], self.mono(args[1], target)[0]), None
        if nm == "poisson" and args:
            return self.mono(args[0], target)[0], None
        if nm == "geometric" and args:
            return neg(self.mono(args[0], target)[0]), None
        if nm in WF:
            sig = WF[nm]
            pos = [a for a in args if not (isinstance(a, ast.Name) and a.id == "w")]
            if nm == "observed":
                pos = args
            s = 0
            for i, a in enumerate(pos):
                if self.has(a, target):
                    w_ = sig[i] if i < len(sig) else sig[-1]
                    s = add(s, mul(w_, self.mono(a, target)[0]))
            return s, None
        return None, None


def const_range(name, value, role, grid=None):
    """The range a constant may take (balsa prototype convention, stated in balsa.md): a fitted constant over its fit
    grid when the grid text gives two numbers, else x0.5-x2; a sourced one +-25%; a judgement one x0.5-x2;
    structural fixed. Signs never change within a range."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return None
    v = float(value)
    if role == "structural":
        return (v, v)
    if role == "fitted" and grid:
        import re
        nums = [float(x) for x in re.findall(r"-?\d*\.\d+|-?\d+(?:\.\d+)?", str(grid).replace("-.", " -."))[:2]]
        if len(nums) == 2 and nums[0] <= v <= nums[1] and nums[0] * v >= 0:
            return (min(nums), max(nums))
    if role == "sourced":
        return tuple(sorted((0.75 * v, 1.25 * v)))
    return tuple(sorted((0.5 * v, 2.0 * v)))


def eval_range(expr_names, f):
    """Range of f over the corners of its constants' ranges: expr_names {name: (lo, hi)}."""
    names = list(expr_names)
    vals = []
    for corner in itertools.product(*[expr_names[n] for n in names]):
        try:
            vals.append(f(dict(zip(names, corner))))
        except Exception:
            pass
    vals = [v for v in vals if v is not None and math.isfinite(v)]
    return (min(vals), max(vals)) if vals else None
