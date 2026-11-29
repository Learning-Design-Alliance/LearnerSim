"""
Caller search (fix-queue row 40): given a clone's edits (the functions it patches and the constants it adds, changes or
sets), list every simulator statistic, target, evaluator readout and known-answer design whose code path calls an
edited function or reads an edited constant, before any target run. Row 30's LE_d calls restudy() and was found only
after the 33-key run (diag/README.md, row 30 amendment); G9's report-only callers were never run (fix-queue row 104).
`clone_lab.Lab.side_effects_preflight()` runs it on a lab's head/ and edit/ trees, and the stage-2 helpers print it.
Development tooling: static reading of the clone's source, no simulation, no corpus.

HOW. A static call graph over the simulator modules (ast; every .py file in the lab's frozen list, default the files
clone_lab.DEFAULT_FILES names). Per function (top level, or Class.method; nested functions and lambdas count as their
enclosing function's code) it records:
  - calls and references by name: `f(...)`, `f` passed as a value, `M.f` where M is an import alias of an indexed
    module, `from M import f`; resolved to that one function;
  - attributes on anything else (`W.attempt` where W is a parameter, `w.limit()`, `self.x`): matched by NAME to every
    function, method and module-level constant of that name in any indexed module (over-reports; never misses a call
    through a module passed as an argument, which is how evaluate.py and workarounds.py reach world.py);
  - constants read by name in their own module, through an alias, or by attribute as above;
  - every string literal, so an edited constant named inside a string ("R30_LAB_DAYS=1" in an OVERRIDE, getattr(W,
    "X")) counts as a read (over-reports).
Attributes on an external module (numpy, json, os, ...) are not matched. Edited constants propagate through
module-level assignments that read them (Y = 2 * X makes Y edited too).

EDITS come from the trees (`edits_from_trees`): a function whose AST differs between head/ and edit/, or that edit/ adds
or drops; a module-level constant whose value differs or that edit/ adds; plus a spec's constants (`set`, the
constants of each clean `switch`, `override` names, `harness` flags as evaluate/workarounds attributes). Or they are
given by hand: {"functions": ["world.restudy"], "constants": ["world.R30_LAB_DAYS"]}.

WHAT IS LISTED (each with the shortest call chain to an edit, so a reader can judge whether the path is live):
  statistics   every patterns.py function patterns.main calls (the report's statistics, target or report-only), with
               the keys it writes; "direct" if its own code reaches an edit. Separately, the trajectory: patterns.main's
               own world (build, school_day, decay_to, ...); if it reaches an edit, every statistic computed on that
               world is reached through it.
  targets      the 33 C2 rows: emulator_v2.narrow's 23 keys, each through narrow's shared trajectory (all 23) or the
               statistics function that writes it, and explore_selfconcept.main's 10 keys (one unit).
  evaluator    the readout entry points (evaluate.run_arm, run_facts, run_component, practice; the check
               workarounds.test_score_items; the warm world) and every design in evaluator/designs/*.yaml.
  known answers  every design in diag/known_answers.SPECS (B1-B9; B10 when its design exists), on its engine.
  A design's path is its engine's (warm world, run_arm or run_facts) with evaluate.py's branches on an op field
  (`op["activity"] == "restudy"`, `op.get("feedback") == "refutation"`) pruned to the values the design's compiled
  plan uses; only an if-body is pruned, never the code after it (conservative). Compiling a design runs
  compile.compile_design from the tree in a subprocess.

KNOWN LIMITS (stated in every report):
  - dynamic dispatch: a function reached only through getattr with a computed name, a dict filled at run time, exec,
    or a callable stored in data (levers.yaml worlds, design YAML) is missed unless its name appears as a reference or
    a string somewhere on the path;
  - monkeypatching (`W.attempt = attempt` in workarounds.install_hints_switch) is covered only by name matching;
  - code outside the indexed files (numpy; a module imported lazily that the lab did not freeze, e.g.
    rival_coupling_cc) is not followed; such imports are listed as `unindexed`;
  - state, not code: an edit that writes a store only an edited function reads (row 30's r30_lab) is reported on
    every path that reads the flag, though the store may stay empty there; the search over-reports, it does not
    decide that a path is dead. A spec's levers-world constants are not read from levers.yaml.
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

# Modules the statistics and readouts live in, relative to whole-model (clone_lab.DEFAULT_FILES' .py files).
DEFAULT_MODULES = ("world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py",
                   "explore_selfconcept.py", "clean_switches.py", "evaluator/compile.py", "evaluator/evaluate.py",
                   "evaluator/workarounds.py", "emulator/emulator.py", "emulator/emulator_v2.py")
EXTERNAL = {"np", "numpy", "json", "os", "sys", "math", "time", "copy", "yaml", "scipy", "stats", "warnings", "argparse",
            "subprocess", "hashlib", "contextlib", "itertools", "functools", "collections", "re", "random", "pathlib",
            "Path", "dataclasses", "field", "types", "MappingProxyType", "traceback", "statistics", "pd", "pandas"}
CONST_NAME = re.compile(r"^[A-Z_][A-Z0-9_]*$")  # a constant by convention: only these are matched inside strings
OP_FIELDS = ("activity", "op", "feedback", "order", "hints")
LIMITS = [
    "static search: a function reached only by getattr with a computed name, a run-time dict, exec or a callable named "
    "in data (levers.yaml worlds, design YAML) is missed unless its name appears on the path as a reference or string",
    "attributes on a non-module object (W passed as an argument, w.limit) are matched by name to every indexed function, "
    "method and constant of that name: over-reports; monkeypatching (W.attempt = attempt) is covered only this way",
    "code outside the indexed files is not followed (numpy; modules imported lazily that the lab did not freeze: see "
    "'unindexed')",
    "state is not code: an edit that fills a store only another edited function reads is reported on every path that "
    "reads the flag, even where the store stays empty (row 30's r30_lab); a listed path is a candidate to read, not a "
    "proven change",
    "a design path prunes only evaluate.py if-bodies on an op field the compiled plan never takes; levers.yaml world "
    "constants named by a spec's world are not read",
]


def _modname(rel: str) -> str:
    return Path(rel).stem


class _Func:
    __slots__ = ("qual", "module", "node", "funcs", "consts", "attrs", "strings", "unindexed")

    def __init__(self, qual, module, node):
        self.qual, self.module, self.node = qual, module, node
        self.funcs, self.consts, self.attrs, self.strings, self.unindexed = set(), set(), set(), set(), set()


class Index:
    """The call graph of one tree's simulator modules (see the module docstring)."""

    def __init__(self, root, modules=DEFAULT_MODULES):
        self.root = Path(root)
        self.mods = {}  # name -> {"tree", "defs": {qual: node}, "consts": {name: [value nodes]}, "aliases", "from"}
        for rel in modules:
            p = self.root / rel
            if not p.exists():
                continue
            self._index_module(_modname(rel), ast.parse(p.read_text(), filename=str(p)))
        self.funcs = {}  # "module.qual" -> _Func
        for m, d in self.mods.items():
            for q, node in d["defs"].items():
                self.funcs[f"{m}.{q}"] = self._refs(m, q, node)
            self.funcs[f"{m}.<module>"] = self._refs(m, "<module>", d["toplevel"])
        self.by_short = {}
        for key in self.funcs:
            short = key.split(".")[-1]
            self.by_short.setdefault(short, set()).add(key)
        self.const_names = {}
        for m, d in self.mods.items():
            for c in d["consts"]:
                self.const_names.setdefault(c, set()).add((m, c))
        self._ctx_cache = {}

    # ----- indexing
    def _index_module(self, m, tree):
        defs, consts, aliases, frm, ext = {}, {}, {}, {}, set()
        top = ast.Module(body=[], type_ignores=[])

        for st in tree.body:  # module-level imports; a function's own imports are read in _refs
            _imports(st, aliases, frm)
        for st in tree.body:
            if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
                defs.setdefault(st.name, []).append(st)  # a name defined twice (world.attempt) is one node set
            elif isinstance(st, ast.ClassDef):
                defs.setdefault(st.name, []).append(st)  # the class body (class-level code); its methods below
                for b in st.body:
                    if isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        defs.setdefault(f"{st.name}.{b.name}", []).append(b)
            else:
                top.body.append(st)
                for t, val in _assigned_values(st):
                    consts.setdefault(t, []).append(val)
        self.mods[m] = {"tree": tree, "defs": defs, "consts": consts, "aliases": aliases, "from": frm, "toplevel": [top]}

    def _refs(self, m, qual, nodes, prune=None):
        """References from `nodes` (a function's definitions, a class body, module-level statements or one value)."""
        nodes = nodes if isinstance(nodes, list) else [nodes]
        f = _Func(qual, m, nodes)
        d = self.mods[m]
        aliases, frm = dict(d["aliases"]), dict(d["from"])
        docs = set()
        for node in nodes:
            for n in ast.walk(node):
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and n.body and \
                        isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant):
                    docs.add(id(n.body[0].value))  # a docstring is prose, not a read
            if isinstance(node, ast.Module):
                continue
            for n in ast.walk(node):  # the function's own imports
                _imports(n, aliases, frm)
            for n in ast.walk(node):  # a parameter named like a module alias is not that module (evaluate's W)
                if isinstance(n, ast.arg):
                    aliases.pop(n.arg, None)
                    frm.pop(n.arg, None)
        cls_methods = set()
        for node in nodes:
            if isinstance(node, ast.ClassDef):
                cls_methods |= {b.name for b in node.body if isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef))}
        for n in (x for node in nodes for x in _walk(node, prune, skip_methods=isinstance(node, ast.ClassDef))):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
                self._resolve_name(m, n.id, f, frm)
            elif isinstance(n, ast.Attribute):
                root = _root_name(n)
                if root in aliases:
                    tm = aliases[root]
                    if tm in self.mods:
                        if isinstance(n.value, ast.Name):
                            self._resolve_in(tm, n.attr, f)
                    elif tm not in EXTERNAL and not _is_stdlib(tm):
                        f.unindexed.add(tm)
                elif root not in EXTERNAL:
                    f.attrs.add(n.attr)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs:
                f.strings.add(n.value)
        f.funcs.discard(f"{m}.{qual}")
        for meth in cls_methods:
            f.funcs.add(f"{m}.{qual}.{meth}")
        return f

    def _resolve_in(self, tm, name, f):
        d = self.mods[tm]
        if name in d["defs"]:
            f.funcs.add(f"{tm}.{name}")
        if name in d["consts"]:
            f.consts.add((tm, name))
        if name not in d["defs"] and name not in d["consts"]:
            f.attrs.add(name)  # set at run time (a switch, a monkeypatch): match by name

    def _resolve_name(self, m, name, f, frm):
        d = self.mods[m]
        if name in d["defs"]:
            f.funcs.add(f"{m}.{name}")
        elif name in d["consts"]:
            f.consts.add((m, name))
        elif name in frm:
            tm, orig = frm[name]
            if tm in self.mods:
                self._resolve_in(tm, orig, f)

    # ----- the graph
    def edges(self, key, ctx=None):
        """Functions `key` reaches in one step (ctx: a design's op-field values, pruning evaluate.py if-bodies)."""
        f = self._func(key, ctx)
        out = set(f.funcs)
        for a in f.attrs:
            out |= self.by_short.get(a, set())
        out.discard(key)
        return out

    def _func(self, key, ctx=None):
        f = self.funcs[key]
        if ctx is None or f.module != "evaluate":
            return f
        ck = (key, json.dumps(ctx, sort_keys=True))
        if ck not in self._ctx_cache:
            self._ctx_cache[ck] = self._refs(f.module, f.qual, f.node, prune=_op_pruner(ctx))
        return self._ctx_cache[ck]

    def hits(self, key, edits, ctx=None):
        """The edits `key`'s own code touches: edited functions it is, calls, or names; edited constants it reads."""
        f = self._func(key, ctx)
        out = []
        if key in edits["functions"]:
            out.append(f"is edited: {key}")
        for c in sorted(f.consts & edits["constants"]):
            out.append(f"reads {c[0]}.{c[1]}")
        names = {c[1] for c in edits["constants"]}
        for a in sorted(f.attrs & names):
            out.append(f"reads .{a} (by name)")
        for s in sorted(f.strings):
            for nm in sorted(n for n in names if CONST_NAME.match(n)):
                if re.search(rf"(?<![A-Za-z0-9_]){re.escape(nm)}(?![A-Za-z0-9_])", s):
                    out.append(f"names {nm} in a string")
        return out

    def reach(self, starts, edits, ctx=None, own=None):
        """Breadth-first from `starts` (function keys); returns [{"edit", "chain"}] for every edit reached, shortest
        chain each. own: an extra hit list for the caller's own code (a pseudo-start)."""
        found = {}
        seen = {}
        q = deque()
        for s in starts:
            if s in self.funcs and s not in seen:
                seen[s] = None
                q.append(s)
        while q:
            k = q.popleft()
            for h in self.hits(k, edits, ctx):
                if h not in found:
                    chain, x = [], k
                    while x is not None:
                        chain.append(x)
                        x = seen[x]
                    found[h] = list(reversed(chain))
            for n in sorted(self.edges(k, ctx)):
                if n not in seen:
                    seen[n] = k
                    q.append(n)
        res = [{"edit": h, "chain": c} for h, c in found.items()]
        for h in own or []:
            res.append({"edit": h, "chain": ["(own code)"]})
        return sorted(res, key=lambda r: (len(r["chain"]), r["edit"]))

    def unindexed(self, starts):
        seen, q, out = set(starts), deque(starts), set()
        while q:
            k = q.popleft()
            if k not in self.funcs:
                continue
            out |= self.funcs[k].unindexed
            for n in self.edges(k):
                if n not in seen:
                    seen.add(n)
                    q.append(n)
        return sorted(out)

    # ----- keys a statistic writes
    def keys_written(self, key):
        """String keys a function writes (dict literal keys, subscript stores, f-string prefixes): best effort."""
        out = set()
        for n in (x for node in self.funcs[key].node for x in ast.walk(node)):
            if isinstance(n, ast.Dict):
                for k in n.keys:
                    if isinstance(k, ast.Constant) and isinstance(k.value, str):
                        out.add(k.value)
                    elif isinstance(k, ast.JoinedStr):
                        out.add(_fstring_prefix(k) + "*")
            elif isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Store):
                s = n.slice
                if isinstance(s, ast.Constant) and isinstance(s.value, str):
                    out.add(s.value)
                elif isinstance(s, ast.JoinedStr):
                    out.add(_fstring_prefix(s) + "*")
                elif isinstance(s, ast.BinOp) and isinstance(s.left, ast.Constant) and isinstance(s.left.value, str):
                    out.add(s.left.value + "*")
        return sorted(out)


# ------------------------------------------------------------------------------------------------ ast helpers
def _assigned(st):
    if isinstance(st, ast.Assign):
        ts = st.targets
    elif isinstance(st, (ast.AnnAssign, ast.AugAssign)):
        ts = [st.target]
    else:
        return []
    out = []
    for t in ts:
        for n in ast.walk(t):
            if isinstance(n, ast.Name):
                out.append(n.id)
    return out


def _imports(n, aliases, frm):
    if isinstance(n, ast.Import):
        for a in n.names:
            base = a.name.split(".")[-1]
            aliases[a.asname or base] = base
    elif isinstance(n, ast.ImportFrom) and n.module:
        base = n.module.split(".")[-1]
        for a in n.names:
            frm[a.asname or a.name] = (base, a.name)


def _assigned_values(st):
    """(name, the value node it gets) per module-level name; a tuple assigned from a tuple pairs element by element
    (world.py's `attempt, lessons, ... = (_mem_wrap(attempt), ...)`), else every name gets the whole statement."""
    if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], (ast.Tuple, ast.List)) \
            and isinstance(st.value, (ast.Tuple, ast.List)) and len(st.targets[0].elts) == len(st.value.elts) \
            and all(isinstance(t, ast.Name) for t in st.targets[0].elts):
        return [(t.id, v) for t, v in zip(st.targets[0].elts, st.value.elts)]
    return [(t, st) for t in _assigned(st)]


def _root_name(n):
    while isinstance(n, (ast.Attribute, ast.Subscript, ast.Call)):
        n = n.value if not isinstance(n, ast.Call) else n.func
    return n.id if isinstance(n, ast.Name) else None


def _fstring_prefix(js):
    out = ""
    for v in js.values:
        if isinstance(v, ast.Constant):
            out += str(v.value)
        else:
            break
    return out


def _is_stdlib(name):
    return name in getattr(sys, "stdlib_module_names", ()) or name in ("numpy", "scipy", "yaml", "pandas")


def _walk(node, prune=None, skip_methods=False):
    """ast.walk with optional pruning of if-bodies (prune(test) -> True skips the body, keeps the orelse); a class body
    is walked without its methods (they are functions of their own)."""
    stack = [node]
    first = True
    while stack:
        n = stack.pop()
        yield n
        if skip_methods and first and isinstance(n, ast.ClassDef):
            first = False
            stack.extend(b for b in n.body if not isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)))
            continue
        first = False
        if prune is not None and isinstance(n, ast.If) and prune(n.test):
            stack.append(n.test)
            stack.extend(n.orelse)
            continue
        stack.extend(ast.iter_child_nodes(n))


def _op_field(n):
    """'activity' for op["activity"] or op.get("activity"[, default]); else None."""
    if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
        return n.slice.value
    if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "get" and n.args
            and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
        return n.args[0].value
    return None


def _op_pruner(ctx):
    def prune(test):
        if not (isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.Eq)):
            return False
        fld = _op_field(test.left)
        rhs = test.comparators[0]
        if fld is None or fld not in ctx or not (isinstance(rhs, ast.Constant) and isinstance(rhs.value, str)):
            return False
        return rhs.value not in ctx[fld]
    return prune


# ------------------------------------------------------------------------------------------------ edits
def _parse(p: Path):
    return ast.parse(p.read_text(), filename=str(p)) if p.exists() else None


def _units(tree):
    """{qual: ast.dump} for functions and methods; {name: ast.dump of its assignments} for module-level names."""
    funcs, consts = {}, {}
    if tree is None:
        return funcs, consts
    for st in tree.body:
        if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
            funcs[st.name] = funcs.get(st.name, "") + ast.dump(st)
        elif isinstance(st, ast.ClassDef):
            funcs[st.name] = "".join(ast.dump(b) for b in [*st.bases, *st.decorator_list, *st.body]
                                     if not isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)))
            for b in st.body:
                if isinstance(b, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    funcs[f"{st.name}.{b.name}"] = ast.dump(b)
        else:
            for t, v in _assigned_values(st):
                consts[t] = consts.get(t, "") + ast.dump(v)
    return funcs, consts


def edits_from_trees(head_root, edit_root, modules=DEFAULT_MODULES) -> dict:
    """Functions and module-level constants that differ between two trees' simulator modules."""
    fx, cx, dropped = set(), set(), set()
    for rel in modules:
        m = _modname(rel)
        hf, hc = _units(_parse(Path(head_root) / rel))
        ef, ec = _units(_parse(Path(edit_root) / rel))
        for q in set(hf) | set(ef):
            if hf.get(q) != ef.get(q):
                (fx if q in ef else dropped).add(f"{m}.{q}")
        for c in set(ec):
            if hc.get(c) != ec.get(c):
                cx.add(f"{m}.{c}")
    return {"functions": sorted(fx), "constants": sorted(cx), "dropped": sorted(dropped)}


def spec_constants(spec: dict, root) -> list:
    """A clone_lab spec's constants: set and override names (world), each switch's constants, harness flags."""
    out = [f"world.{k}" for k in (spec.get("set") or {})]
    out += [f"world.{o.split('=')[0].strip()}" for o in spec.get("override") or []]
    sw = spec.get("switch") or []
    if sw:
        table = _switch_table(Path(root) / "clean_switches.py")
        for s in sw:
            out += [f"world.{k}" for k in (table.get(s) or {}).get("set", {})]
    out += list(spec.get("harness") or {})
    return sorted(set(out))


def _switch_table(p: Path) -> dict:
    tree = ast.parse(p.read_text())
    for st in tree.body:
        if isinstance(st, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SWITCHES" for t in st.targets):
            return ast.literal_eval(st.value)
    return {}


def _normalise(idx: Index, edits: dict) -> dict:
    """{"functions": set of keys, "constants": set of (module, name)}, constants closed under module-level derivation."""
    fx = set()
    for f in edits.get("functions", []):
        if f in idx.funcs:
            fx.add(f)
        elif "." not in f:
            fx |= idx.by_short.get(f, set())
        else:
            fx.add(f)  # not in this tree (dropped): still a name callers may use
    cx = set()
    for c in edits.get("constants", []):
        m, _, n = c.rpartition(".")
        if m in idx.mods:
            cx.add((m, n))
        else:
            cx |= idx.const_names.get(n, {(m or "?", n)})
    # derived constants: a module-level assignment reading an edited constant or calling an edited function
    changed = True
    while changed:
        changed = False
        for m, d in idx.mods.items():
            for name, stmts in d["consts"].items():
                if (m, name) in cx:
                    continue
                for st in stmts:
                    f = idx._refs(m, f"<const {name}>", ast.Module(body=[st if isinstance(st, ast.stmt) else ast.Expr(st)],
                                                                    type_ignores=[]))
                    reads = set(f.consts) | {c for a in f.attrs for c in idx.const_names.get(a, ())}
                    if (reads - {(m, name)}) & cx or f.funcs & fx:
                        cx.add((m, name))
                        changed = True
                        break
    return {"functions": fx, "constants": cx}


# ------------------------------------------------------------------------------------------------ designs
def compile_designs(root, ka_specs: dict | None = None, timeout=300) -> dict:
    """Compile every evaluator design (evaluator/designs/*.yaml) and each known-answer spec on the tree, in a subprocess
    (the tree's compile.py, nothing else imported): {name: {"engine", "ctx": {op field: values}, "holes": [...]}}."""
    root = Path(root)
    code = r"""
import json, sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path[:0] = [str(root / "evaluator"), str(root)]
import compile as C
lev = C.load_levers()
ka = json.loads(sys.stdin.read())
FIELDS = %r
out = {}
items = [("evaluator:" + p.stem, C.load_spec(p)) for p in sorted((root / "evaluator" / "designs").glob("*.yaml"))]
items += [("known_answer:" + k, v) for k, v in ka.items()]
for name, spec in items:
    try:
        plan = C.compile_design(spec, lev)
    except Exception as e:
        out[name] = {"error": f"{type(e).__name__}: {e}"}
        continue
    ctx = {f: set() for f in FIELDS}
    for arm in plan.get("arms", []):
        for s in arm.get("sessions", []):
            for op in s.get("ops", []):
                for f in FIELDS:
                    if f in op and isinstance(op[f], (str, int, float, bool)):
                        ctx[f].add(str(op[f]))
                    elif f in op and op[f] is None:
                        ctx[f].add("None")
    out[name] = {"engine": plan.get("engine"), "ctx": {k: sorted(v) for k, v in ctx.items()},
                 "holes": sorted(h["id"] for h in plan.get("holes", []))}
print(json.dumps(out))
""" % (OP_FIELDS,)
    r = subprocess.run([sys.executable, "-I", "-c", code, str(root)], input=json.dumps(ka_specs or {}),
                       capture_output=True, text=True, timeout=timeout, cwd=root)
    if r.returncode:
        raise RuntimeError(f"compiling the designs failed: {r.stderr[-2000:]}")
    return json.loads(r.stdout.strip().splitlines()[-1])


# ------------------------------------------------------------------------------------------------ the search
def _ka_specs():
    """diag/known_answers.py, imported (not copied), as clone_lab.known_answers_module does: KA_SCRATCH defaulted, and a
    row30_restudy imported earlier under another scratch set aside while it loads its own."""
    if "known_answers" in sys.modules:
        return sys.modules["known_answers"]
    import os
    import tempfile
    here = str(Path(__file__).resolve().parent.parent / "diag")
    os.environ.setdefault("KA_SCRATCH", str(Path(tempfile.gettempdir()) / "clone-lab-ka-unused"))
    r30 = sys.modules.pop("row30_restudy", None)
    sys.path.insert(0, here)
    try:
        import known_answers as KA
    finally:
        sys.path.remove(here)
        if r30 is not None:
            sys.modules["row30_restudy"] = r30
    return KA


def caller_search(root, edits: dict, modules=DEFAULT_MODULES, designs: dict | None = None, ka_specs=None) -> dict:
    """The search on one tree (the edit tree, so new functions are known). edits: {"functions": [...], "constants":
    [...]} as module-qualified names (a bare function name matches every function of that name). designs: the output
    of compile_designs, or None to compile them here (ka_specs: known_answers.SPECS by default)."""
    root = Path(root)
    idx = Index(root, modules)
    ed = _normalise(idx, edits)
    rep = {"tree": str(root), "edits": {"functions": sorted(ed["functions"]),
                                        "constants": sorted(f"{m}.{n}" for m, n in ed["constants"])},
           "limits": LIMITS}

    # statistics: patterns.main's calls into patterns.py
    stats = []
    traj = {"reached": False, "via": []}
    if "patterns.main" in idx.funcs:
        main = idx.funcs["patterns.main"]
        stat_fns = sorted(k for k in main.funcs if k.startswith("patterns.") and k != "patterns.main")
        stat_fns = [k for k in stat_fns if idx.keys_written(k)]  # functions returning keys; helpers are the trajectory
        for k in stat_fns:
            via = idx.reach([k], ed)
            if via:
                stats.append({"statistic": k.split(".", 1)[1], "keys": idx.keys_written(k), "via": via[:3]})
        others = sorted(idx.edges("patterns.main") - set(stat_fns))
        tv = idx.reach(others, ed, own=idx.hits("patterns.main", ed))
        traj = {"reached": bool(tv), "via": tv[:5],
                "note": "patterns.main's own world (build, school_day, decay_to, ...): if reached, every statistic "
                        "computed on that world is reached through it"}
    rep["statistics"] = {"direct": stats, "trajectory": traj}

    # targets: narrow's 23 keys and explore_selfconcept's 10
    tg = {"keys": {}, "units": {}}
    pat_keys, sc_keys = _target_keys(idx)
    if "emulator_v2.narrow" in idx.funcs:
        nf = idx.funcs["emulator_v2.narrow"]
        writers = {}
        for k in sorted(nf.funcs):
            if k.startswith("patterns.") and set(idx.keys_written(k)) & set(pat_keys):
                writers[k] = sorted(set(idx.keys_written(k)) & set(pat_keys))
        shared = sorted(idx.edges("emulator_v2.narrow") - set(writers))
        sv = idx.reach(shared, ed, own=idx.hits("emulator_v2.narrow", ed))
        tg["units"]["narrow shared trajectory"] = {"reached": bool(sv), "via": sv[:5], "keys": len(pat_keys)}
        for k in pat_keys:
            if sv:
                tg["keys"][k] = {"via": "narrow shared trajectory"}
        for w_, ks in writers.items():
            v = idx.reach([w_], ed)
            tg["units"][w_] = {"reached": bool(v), "via": v[:3], "keys": ks}
            if v:
                for k in ks:
                    tg["keys"].setdefault(k, {"via": w_})
    if "explore_selfconcept.main" in idx.funcs:
        v = idx.reach(["explore_selfconcept.main"], ed)
        tg["units"]["explore_selfconcept.main"] = {"reached": bool(v), "via": v[:5], "keys": len(sc_keys)}
        if v:
            for k in sc_keys:
                tg["keys"][k] = {"via": "explore_selfconcept.main"}
    tg["n_reached"] = len(tg["keys"])
    tg["n_keys"] = len(pat_keys) + len(sc_keys)
    rep["targets"] = tg

    # evaluator readouts and designs
    warm = [k for k in ("world.build", "world.school_day", "world.branch", "evaluate.group_masks",
                        "workarounds.install_hints_switch", "compile.compile_design", "compile.load_levers") if k in idx.funcs]
    entries = {}
    for k in ("evaluate.run_arm", "evaluate.practice", "evaluate.run_facts", "evaluate.run_component",
              "workarounds.test_score_items", "workarounds.lesson", "workarounds.restudy"):
        if k in idx.funcs:
            v = idx.reach([k], ed)
            entries[k] = {"reached": bool(v), "via": v[:3]}
    v = idx.reach(warm, ed)
    entries["warm world (build, school_day to the design's start, branch)"] = {"reached": bool(v), "via": v[:3]}
    rep["evaluator"] = {"entries": entries}
    if designs is None:
        if ka_specs is None:
            try:
                ka_specs = _ka_specs().SPECS
            except Exception as e:  # the search still runs on the evaluator designs
                rep["known_answers_error"] = f"{type(e).__name__}: {e}"
                ka_specs = {}
        designs = compile_designs(root, ka_specs)
    ev, ka = [], []
    for name, d in sorted(designs.items()):
        kind, dname = name.split(":", 1)
        if "error" in d:
            row = {"design": dname, "error": d["error"], "via": [{"edit": "NOT COMPILED: read by hand", "chain": []}]}
        else:
            entry = "evaluate.run_facts" if d["engine"] == "facts" else "evaluate.run_arm"
            starts = ([] if d["engine"] == "facts" else warm) + [entry]
            via = idx.reach(starts, ed, ctx={k: v for k, v in d["ctx"].items() if v})
            row = {"design": dname, "engine": d["engine"], "holes": d["holes"], "via": via[:3]}
        if row["via"]:
            (ev if kind == "evaluator" else ka).append(row)
    rep["evaluator"]["designs"] = ev
    rep["known_answers"] = ka
    rep["unindexed"] = idx.unindexed(["patterns.main", "emulator_v2.narrow", "explore_selfconcept.main",
                                      "evaluate.run_arm", "evaluate.run_facts"])
    return rep


def _target_keys(idx: Index):
    """PAT_KEYS and SC_PATHS' keys from emulator_v2.py, read as literals."""
    pat, sc = [], []
    d = idx.mods.get("emulator_v2")
    if d:
        for name, stmts in d["consts"].items():
            for st in stmts:
                if name == "PAT_KEYS" and isinstance(st, ast.Assign):
                    pat = list(ast.literal_eval(st.value))
                if name == "SC_PATHS" and isinstance(st, ast.Assign):
                    sc = list(ast.literal_eval(st.value))
    return pat, sc


def format_report(rep: dict) -> str:
    """The preflight as text, for a stage-2 helper to print before the target run."""
    def ch(v):
        return " -> ".join(v["chain"]) + f"  [{v['edit']}]"
    L = [f"SIDE-EFFECT PREFLIGHT (caller search, fix-queue row 40): edits {len(rep['edits']['functions'])} functions, "
         f"{len(rep['edits']['constants'])} constants"]
    L.append("  functions: " + (", ".join(rep["edits"]["functions"]) or "none"))
    L.append("  constants: " + (", ".join(rep["edits"]["constants"]) or "none"))
    t = rep["statistics"]["trajectory"]
    L.append(f"statistics (patterns.main): {len(rep['statistics']['direct'])} reached directly; trajectory "
             f"{'REACHED (every statistic on the main world)' if t['reached'] else 'not reached'}")
    if t["reached"]:
        L.append("  trajectory via " + ch(t["via"][0]))
    for s in rep["statistics"]["direct"]:
        L.append(f"  {s['statistic']} {s['keys'][:6]}{'...' if len(s['keys']) > 6 else ''}: {ch(s['via'][0])}")
    tg = rep["targets"]
    L.append(f"targets: {tg['n_reached']} of {tg['n_keys']} keys reached")
    for u, r in tg["units"].items():
        if r["reached"]:
            L.append(f"  {u}: {ch(r['via'][0])}")
    L.append("evaluator entries reached: " + (", ".join(k for k, r in rep["evaluator"]["entries"].items() if r["reached"]) or "none"))
    for d in rep["evaluator"]["designs"]:
        L.append(f"  design {d['design']}: {ch(d['via'][0])}")
    L.append("known-answer designs reached: " + (", ".join(d["design"] for d in rep["known_answers"]) or "none"))
    for d in rep["known_answers"]:
        L.append(f"  {d['design']}: {ch(d['via'][0])}")
    if rep.get("known_answers_error"):
        L.append("KNOWN-ANSWER DESIGNS NOT SEARCHED (known_answers.py did not import): " + rep["known_answers_error"])
    if rep.get("unindexed"):
        L.append("not followed (unindexed modules): " + ", ".join(rep["unindexed"]))
    L.append("limits: static search, over-reports by name; see lab/callers.py LIMITS")
    return "\n".join(L)
