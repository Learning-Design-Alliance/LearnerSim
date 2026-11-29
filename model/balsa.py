"""
Balsa prototype: rig 0 of PLAYBOOK 5d (David, 4 Nov 2026: "balsa prototype", rig 0; a wind tunnel is rig 1, one phase
block run alone). The whole-learner simulator's structure and arithmetic, analysed BEFORE any simulated learner runs:
signs, paths, implied independencies, rival separability, bounds and identifiability, read from world.py's code and
the repo's ledgers. Nothing is simulated; no corpus is read; nothing unpublished or
a separate study is opened; world.py is parsed (balsa_sign.Reader) and imported only for its
constant values, never edited. Inputs: world.py, constants.yaml (values, roles, fit grids), mechanisms.yaml (rivals),
targets.yaml (held-out statistics and bands), out/ledger/tangle-classification.json (causal routes, timing),
consolidate.ABLATIONS (what each ablation sets), and, for the acceptance test only, out/discrimination.json and
out/fan-ablation-*.json (observed ablation effects) and the two known-answer traces.

    python3 balsa.py                       summary
    python3 balsa.py --export              out/ledger/balsa.json, out/audit/balsa.md (section 0, the acceptance test
                                           written before the rig, is carried over unchanged)
    python3 balsa.py --screen <cand.yaml>  screen a candidate theory or rival (graph edits) against the current model
                                           and named rivals; ends PASS (go to rig 1) or RETIRE (reason)

**1. Signed routes (step 1).** Every causal private route of tangle-classification.json (producer statement -> glue
statements -> reader) gets a sign: the product, hop by hop, of the sign of each statement's written value with respect
to the variable the previous hop carried (balsa_sign.Reader: the derivative's sign at world.py's defaults, '?' where
the code alone does not fix it: a branch condition, a product with a quantity of unknown sign, a sum of terms of
opposite sign whose coefficients are not constants). Magnitude: where every hop's derivative is a constant, the product
of those constants, and its range over the constants' ranges (balsa_sign.const_range: fitted over the fit grid where it
parses, sourced +-25%, judgement x0.5-x2, structural fixed); otherwise "state-dependent". A mechanism edge's sign is +
or - when all its sign-resolved causal routes agree, "+-" when they disagree, "?" when none resolves.

**2. The quantity graph Q.** Step 1's mechanism graph is too coarse to propagate (a mechanism writes many quantities).
Q is a signed graph over the quantities the harness reads and the ablations touch, ~110 nodes: each edge names the
world.py statement (function and a code fragment) and the expression it reads, and its sign is read from that
statement by the same Reader; where the Reader returns '?', a sign is given by hand with its reason (`hand`), and
both are recorded. Each edge carries its mechanism (mechanisms.yaml id), timing (same step / lagged), the constants
that gate it (an ablation that sets one of them removes the edge) and the equation term it belongs to. Three
configurations: base (world.py's defaults, the configuration the ablations ran in), v8f (the V8F value block, for
known answer c) and p3 (one first-return event of the memory trio, for known answer b). The graph was encoded by an
agent who had seen which ablation cells moved in out/discrimination.json (needed to know which statistics to
represent) but no edge sign was set from them: every sign is the Reader's or a hand sign whose reason is the code.

**3. Sign propagation (step 2).** Qualitative-probabilistic-network sign algebra (Wellman 1990) over simple paths
(length <= MAXLEN) in the cyclic summary graph, with treks (Wright's rule) for correlations: a statistic's base sign
is the sign-sum over its paths or treks (+, -, 0 when none, ? when they disagree or one is ?). An ablation or a
mechanism's removal deletes its edges; the predicted change is minus the sign-sum of the paths/treks that used them
(0 when none did), plus, for a correlation, a dilution term (sign of r) when a removed edge feeds X or Y on no trek;
a removed edge u -> v changes a mean by -(sign(edge) x level(u)) carried along v's paths; a "press" (an ablation that
moves a level, e.g. no forgetting) is carried along paths to means, and is '?' for a correlation (level shifts act on
correlations only through nonlinearity). A weighted version (Dambacher et al. 2003 "weighted predictions": path weight
the product of |constant coefficient| where known, WDEF otherwise; predicted when |net| / total >= .5) is reported
beside it as secondary. Feasibility: a held-out target whose band lies wholly on the side opposite a determinate base
sign, or excludes 0 when the base sign is 0, is impossible under the graph.

**4. Testable implications (step 3).** Q is unrolled over two slices (lagged edges slice 0 -> 1, same-step edges inside
a slice, persistence for states and traits); the same-step subgraph is checked acyclic (each cycle would be a
simultaneity). For each pair of harness-read quantities in slice 1, a minimal separating set among harness-read
quantities (d-separation by the moralised ancestral graph; greedy minimisation from the observed non-descendant
ancestors). Each implication says whether a corpus could check it (every quantity in it observable in data) and
whether it is trivial (holds by construction: a randomised treatment, a trait given its own earlier copy, a difference
given its terms). The slice-0 states share a latent history node, fed by the traits: without it the window reads the
states as independent at its start and lists independencies the whole past does not have.

**5. Rivals (step 4).** Each rival in mechanisms.yaml is encoded as graph edits (RIVALS: remove / add / re-sign /
re-scale edges, add nodes; the encoding says how) or marked not encodable at this graph's grain, with the reason. For
each encoded rival: the implications (step 3 family, near the edits) that differ from the current form's; the held-out
targets whose predicted sign differs; and the verdict: different testable implications, sign-only, magnitude only
(same paths and implications, different constants), or identical on the observables (Markov-equivalent on the tested
family). On a contrast statistic (p3) the rival is "indistinguishable on it" when the set of directed paths from the
contrast to the outcome is the same and no edited node moderates them (a moderator edit that holds its mean is
magnitude-free at the mean).

**6. Bounds (step 5).** Structural zero and sign bounds per target; path-product bounds |stat| <= sum over treks of
the product of max |standardised coefficient| (constant coefficients over their ranges, 1 otherwise), and the
readout-reliability ceiling where the target states one.

**7. Identifiability (step 6).** (a) From the code: world.py's expressions decomposed into additive terms, each term's
product of constants; constants that occur only together (every term with one has the other) are identifiable only as
their product or ratio; one-sided pairs (K only ever with J, J also alone) are identifiable only given J. (b) From the
graph: a constant whose every trek-carrying channel (equation term) to two statistics is one term moves the two on a
one-dimensional curve: a fixed ratio to first order (the "form" sign of PLAYBOOK 1).

**8. Acceptance test** (out/audit/balsa.md section 0, written before the rig existed): observed ablation signs, the P3
known answer, the c_A known answer. A disagreement is classed: threshold, level shift, operating point (no path through
the ablated edges, but the ablation moves a moderator: a node feeding the statistic's paths from outside them, whose
level the sign algebra cannot carry through a product), heterogeneity (paths of both signs) or graph error.

**9. Screen** (`--screen <candidate.yaml>`): a candidate is graph edits on one configuration (`graph: base | v8f | p3`;
`edits`: {op: add, from, to, sign, mech, timing, coef} | {op: remove, from, to} | {op: resign, from, to, sign} |
{op: node, id, kind, observed} | {op: gate, constant} | {op: holds_mean, node}; `against`: current and RIVALS ids).
Output: per target its sign under the current form and the candidate, whether the band is reachable; against each
named form the implications that differ (near either side's edits), the target signs that differ and, per contrast,
whether the path set is the same and which moderators the candidate changes; constants that enter only as a product.
Verdict, in order: RETIRE when a held-out target feasible now becomes impossible; PASS when an implication or a sign
separates it from the current form; PASS "magnitude only" when only a moderator of a contrast changes (the statistic
that can separate it is named, and no other statistic may be taken to data as if it could); otherwise RETIRE
(observationally equivalent to the current form on everything the rig reads). Examples: traces/balsa_candidates/.

**Changes after the first run, each a bug in the encoding found by the run and reported in balsa.md:** in the V8F
block, end-of-year value had been given the year-1 reverse path (value -> theta_pre) and the start-of-year test's
effort (value -> pre); both are time-incoherent and now come from value_y1 and value_y2. A rival's implications are
tested near both sides' edits, and a node one graph lacks is isolated there (not skipped). Moderators are the nodes
whose inputs an edit changes (an added out-edge leaves a node as it was). The unrolling takes every edge into a state
or trait as lagged (a step writes what the next step reads), plus a quit stopping the next slot. The (c) channel test
reports, beside the rule as written, a reading that ignores channels under 1% of the largest trek weight (NEGLIGIBLE).

Deterministic. Standard library, numpy, PyYAML.
"""
from __future__ import annotations

import argparse
import ast
import json
import math
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import yaml  # noqa: E402

import balsa_sign as BS  # noqa: E402

OUT = HERE / "out" / "ledger" / "balsa.json"
AUDIT = HERE / "out" / "audit" / "balsa.md"
TANGLE = HERE / "out" / "ledger" / "tangle-classification.json"
NEGLIGIBLE = 0.01  # a channel whose largest trek weight is under 1% of the largest is reported as negligible
ZONE = 2         # rival comparison: observed quantities within this many hops of an edit
MAXLEN = 6       # simple paths and each side of a trek
PATH_CAP = 4000  # per (source, target) enumeration
WDEF = 0.5       # weight of an edge whose coefficient is not a constant
DET = 0.5        # weighted-prediction threshold
Z_MOVED, FAN_MOVED = 3.0, 0.02


def load_yaml(p):
    return yaml.safe_load(Path(p).open())


# ================================================================================================ constants

def constants_table(world):
    reg = {e["name"]: e for e in load_yaml(HERE / "constants.yaml")["entries"]}
    out = {}
    for nm in dir(world):
        if not nm.isupper():
            continue
        v = getattr(world, nm)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            continue
        e = reg.get(nm, {})
        role = e.get("role", "judgement")
        grid = (e.get("fit") or {}).get("grid")
        out[nm] = {"value": float(v), "role": role, "range": BS.const_range(nm, v, role, grid)}
    return out


# ================================================================================================ step 1: routes

def parse_hop(s):
    if s.startswith("stmt@"):          # a branch condition read as context: "stmt@<line>@fn:line"
        rest = s.split("@", 2)[2] if s.count("@") >= 2 else s[5:]
        fn, line = rest.rsplit(":", 1) if ":" in rest else ("?", rest)
        return "stmt@", fn, int(line) if line.isdigit() else -1
    var, rest = s.split("@", 1)
    fn, line = rest.rsplit(":", 1)
    return var, fn, int(line)


class RouteSigner:
    def __init__(self, R):
        self.R = R
        self.by_fn = {}
        for q, f in R.funcs.items():
            self.by_fn[q] = f
        # qualname collisions (subsystems.py names them q@lineno)
        for n in ast.walk(R.tree):
            if isinstance(n, ast.FunctionDef):
                self.by_fn.setdefault(f"{n.name}@{n.lineno}", n)

    def fnode(self, fn):
        if fn in self.by_fn:
            return self.by_fn[fn]
        base = fn.split("@")[0]
        for q, f in self.by_fn.items():
            if q.split(".")[-1] == base.split(".")[-1]:
                return f
        return None

    def stmt_at(self, fn, line):
        f = self.fnode(fn)
        if f is None:
            return None, None
        best = None
        for n in ast.walk(f):
            if isinstance(n, ast.stmt) and getattr(n, "lineno", None) == line:
                if best is None or isinstance(best, (ast.If, ast.For, ast.While)):
                    best = n
            elif isinstance(n, (ast.If, ast.While)) and n.test.lineno == line and best is None:
                best = n
        return best, f

    @staticmethod
    def matcher(var):
        if var.startswith("w."):
            a = var[2:]
            return lambda n: isinstance(n, ast.Attribute) and n.attr == a and isinstance(n.value, ast.Name) \
                and n.value.id in ("w", "self", "world")
        if var.startswith("ret:"):
            f = var[4:].split("@")[0].split(".")[-1]
            return lambda n: isinstance(n, ast.Call) and BS.Reader.fname(None, n) == f
        if var.startswith("stmt@") or ":" not in var:
            return None
        name = var.rsplit(":", 1)[1]
        return lambda n: isinstance(n, ast.Name) and n.id == name

    def sign_at(self, fn, line, var, param=None):
        """Sign of what the statement at fn:line computes (or binds to `param`) w.r.t. var."""
        st, f = self.stmt_at(fn, line)
        if st is None:
            return None, None, "statement not found"
        m = self.matcher(var)
        if m is None:
            return None, None, "control"
        tgt = "__T__"
        R = self.R
        R.fn = f
        # mark matching subnodes by replacing them with a Name __T__ in a copy
        import copy
        node = copy.deepcopy(st)

        class Sub(ast.NodeTransformer):
            def generic_visit(self, n):
                n = super().generic_visit(n)
                return n

            def visit(self, n):
                if isinstance(n, ast.expr) and m(n):
                    return ast.copy_location(ast.Name(id=tgt, ctx=ast.Load()), n)
                return super().visit(n)
        if param is not None:
            calls = [c for c in ast.walk(node) if isinstance(c, ast.Call) and BS.Reader.fname(None, c) == param[0]]
            for c in calls:
                callee = self.fnode(param[0])
                if callee is None:
                    continue
                names = [a.arg for a in callee.args.args]
                bound = dict(zip(names, c.args))
                bound.update({k.arg: k.value for k in c.keywords if k.arg})
                if param[1] in bound:
                    expr = Sub().visit(copy.deepcopy(bound[param[1]]))
                    s, c_ = R.mono(expr, tgt)
                    return s, c_, None
            return None, None, "argument not found"
        node = Sub().visit(node)
        if isinstance(node, (ast.If, ast.While)):
            return None, None, "control"
        if isinstance(node, (ast.For,)):
            return None, None, "control"
        if isinstance(node, ast.Assign):
            if len(node.targets) == 1 and isinstance(node.targets[0], ast.Tuple) and isinstance(node.value, ast.Tuple):
                pass
            s, c = R.mono(node.value, tgt)
        elif isinstance(node, ast.AugAssign):
            s, c = R.mono(node.value, tgt)
            if isinstance(node.op, ast.Sub):
                s, c = BS.neg(s), (None if c is None else -c)
            elif not isinstance(node.op, ast.Add):
                s, c = (None if s != 0 else 0), None
        elif isinstance(node, ast.Return):
            s, c = R.mono(node.value, tgt) if node.value is not None else (0, 0.0)
        elif isinstance(node, ast.Expr):
            v = node.value
            if isinstance(v, ast.Call) and getattr(v.func, "attr", None) == "at" and len(v.args) >= 3:
                s, c = R.mono(v.args[2], tgt)
                if s == 0 and any(R.has(a, tgt) for a in v.args[:2]):
                    return None, None, "index"
            elif isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == "mis_set" and len(v.args) >= 5:
                s, c = R.mono(v.args[4], tgt)
            else:
                s, c = R.mono(v, tgt)
        else:
            return None, None, "statement kind"
        if s == 0:
            # the variable reaches the statement only as an index or a store target's subscript
            return None, None, "index or store subscript"
        return s, c, None

    def route(self, r):
        hops = [parse_hop(p) for p in r["path"]]
        rfn, rline = r["reader"].rsplit(":", 1)
        signs, coefs, why = [], [], []
        for i in range(1, len(hops) + 1):
            prev = hops[i - 1][0]
            if i < len(hops):
                var, fn, line = hops[i]
                param = None
                if ":" in var and not var.startswith(("w.", "ret:")):
                    owner, pname = var.rsplit(":", 1)
                    if owner != fn and not fn.startswith(owner + ".") and owner.split(".")[-1] != fn.split(".")[-1]:
                        param = (owner.split("@")[0].split(".")[-1], pname)
                s, c, w_ = self.sign_at(fn, line, prev, param)
            else:
                s, c, w_ = self.sign_at(rfn, int(rline), prev)
            signs.append(s)
            coefs.append(c)
            if w_:
                why.append(w_)
        sg = 1
        for s in signs:
            sg = BS.mul(sg, s)
        mag = None
        if all(c is not None for c in coefs):
            mag = 1.0
            for c in coefs:
                mag *= c
        return sg, mag, sorted(set(why))


def step1(R):
    T = json.loads(TANGLE.read_text())
    RS = RouteSigner(R)
    routes = [r for r in T["routes"] if r["axis1"] == "causal"]
    out, agg = [], defaultdict(list)
    for r in routes:
        s, mag, why = RS.route(r)
        out.append({"from": r["from"], "to": r["to"], "timing": r["timing"], "producer": r["producer"],
                    "reader": r["reader"], "vars": [p.split("@")[0] for p in r["path"]],
                    "sign": {1: "+", -1: "-", 0: "0", None: "?"}[s], "magnitude": mag, "unresolved_because": why})
        agg[(r["from"], r["to"])].append((s, mag, r["timing"]))
    edges = []
    for (a, b), L in sorted(agg.items()):
        res = {x[0] for x in L if x[0] is not None}
        sign = "?" if not res else ("+" if res == {1} else ("-" if res == {-1} else "+-"))
        mags = [abs(x[1]) for x in L if x[1] is not None]
        edges.append({"from": a, "to": b, "sign": sign, "routes": len(L),
                      "resolved": sum(x[0] is not None for x in L),
                      "plus": sum(x[0] == 1 for x in L), "minus": sum(x[0] == -1 for x in L),
                      "constant_magnitude_range": [min(mags), max(mags)] if mags else None,
                      "timing": sorted({x[2] for x in L})})
    why = Counter(w for o in out if o["sign"] == "?" for w in (o["unresolved_because"] or ["mixed or unknown term"]))
    summary = {"causal_routes": len(out), "by_sign": dict(Counter(o["sign"] for o in out)),
               "unresolved_reasons": dict(why), "mechanism_edges": len(edges),
               "edges_by_sign": dict(Counter(e["sign"] for e in edges)),
               "routes_with_constant_magnitude": sum(o["magnitude"] is not None for o in out)}
    return {"summary": summary, "edges": edges, "routes": out}


# ================================================================================================ the quantity graph

def S(fn, code, target):
    return (fn, code, target)


# nodes: id -> (kind, level sign of the quantity: + non-negative, ? centred, harness reads it, observable in data)
# kinds: trait (fixed per learner), state (persists across steps), step (computed inside a step), readout (what a
# harness statistic is computed from), treatment (assigned by a harness), noise (an innovation source)
N = {}


def node(i, kind, level="?", read=False, data=False, cfg="base", note=""):
    N[i] = {"kind": kind, "level": level, "read": read, "data": data, "cfg": cfg, "note": note}


for i in ("b", "pi", "mindset", "game_disp", "harv_disp", "incentive", "errclim", "warmth", "k_tilde", "parent",
          "teacher_knows", "sim", "items", "trap", "dist", "style"):
    node(i, "trait", "+" if i in ("pi", "k_tilde", "sim", "items", "dist", "parent", "teacher_knows", "trap") else "?",
         read=i in ("mindset", "teacher_knows", "items", "trap"), data=i in ("items", "trap"))
node("mindset", "trait", "?", read=True, data=True)
for g in ("MAP", "PAP", "WA", "PAV"):
    node(g, "state", "?", read=True, data=True, note="goal: trait + weekly state")
for i, lv in (("theta", "+"), ("theta_pre", "+"), ("theta_post", "+"), ("value_at_pre", "?"), ("L", "+"), ("half", "+"), ("peak", "+"), ("floor", "+"),
              ("fam", "+"), ("span", "+"), ("discrim", "+"), ("stab", "+"), ("prim", "+"), ("sc", "+"),
              ("value", "?"), ("beta", "?"), ("engage", "?"), ("state", "?"), ("helpless", "?"), ("err_run", "+"),
              ("yacc", "+"), ("accz", "?"), ("app", "?"), ("bel", "+"), ("ident", "?"), ("tsup", "?"), ("ae", "?"),
              ("help_given", "+"), ("prac_n", "+"), ("elapsed", "+"), ("last_ab", "+")):
    node(i, "state", lv, read=i in ("theta", "theta_post", "value", "beta", "bel", "ident", "prac_n"),
         data=i in ("value", "beta", "bel"))
for i, lv in (("rate", "+"), ("lesson_gain", "+"), ("A", "+"), ("enc", "+"), ("headroom", "+"), ("retain", "+"),
              ("tau", "?"), ("cap", "+"), ("over", "+"), ("nun", "+"), ("level", "+"), ("kn", "+"),
              ("notice", "+"), ("fam_f", "+"), ("mem", "+"), ("eta", "?"), ("p", "+"), ("confused", "+"),
              ("guess", "+"), ("rapid", "+"), ("ask", "+"), ("hint", "+"), ("peer", "+"), ("homework", "+"),
              ("gaming", "+"), ("harvest", "+"), ("protest", "+"), ("careless", "+"), ("y", "+"), ("fires", "+"),
              ("miserr", "+"), ("pick", "+"), ("ab_fail", "+"), ("ef_fail", "+"), ("ex_fail", "+"), ("quit", "+"),
              ("skip", "+"), ("optional", "+"), ("volume", "+"), ("prac_gain", "+"), ("frust", "+"),
              ("prior_z", "?"), ("automated", "+")):
    node(i, "step", lv, read=i in ("y", "hint", "gaming", "harvest", "protest", "careless", "guess", "rapid",
                                   "miserr", "skip", "quit", "volume", "peer"),
         data=i in ("y", "hint", "skip", "quit", "volume"))
for i, lv in (("pre", "+"), ("post", "+"), ("gain_test", "?"), ("test_mc", "+"), ("test_cr", "+"), ("rt", "+"),
              ("attr_comp", "?"), ("trap_acc", "+"), ("intuit", "+"), ("err", "+"), ("help_after_err", "+"),
              ("peer_events", "+"), ("quit_share", "+"), ("skip_share", "+"), ("gaming_share", "+"),
              ("harvest_rate", "+")):
    node(i, "readout", lv, read=True, data=i not in ("attr_comp", "intuit", "gaming_share", "harvest_rate"))
for i in ("state_noise", "engage_noise", "test_noise"):
    node(i, "noise", "?")
for i in ("T_mindset", "T_refute", "T_compare", "T_invent", "T_interleave"):
    node(i, "treatment", "+", read=True, data=True)
# V8F block (configuration v8f: V8E2, V8E4, VALUE_UNITS, V8E5, V8F on)
for i in ("f_bach", "f_bbar", "Tv", "e_int", "rv", "Pdev", "fS", "value_y2", "value_y1", "fS_y1"):
    node(i, "state", "?", cfg="v8f", read=i == "value_y2")
# P3 event block (configuration p3: one first-return event, the memory trio's design note section 7.1)
for i, kind, rd in (("E", "treatment", True), ("neff", "state", False), ("fflo", "step", False),
                    ("floor_e", "step", False), ("h", "state", False), ("theta_ev", "state", False),
                    ("theta_ret", "state", False), ("p_first", "readout", True), ("relearn", "step", False),
                    ("theta_after", "state", False), ("p_second", "readout", True), ("t", "trait", True),
                    ("clock", "step", False), ("peak_e", "state", False), ("theta0_e", "trait", False),
                    ("hist", "trait", True)):
    node(i, kind, "+", read=rd, data=rd, cfg="p3")


E = []


def edge(src, dst, mech, timing, steps=(), hand=None, gates=(), term=None, coef=None, cfg="base", why=""):
    """steps: statements whose signs multiply (Reader). hand: a sign ('+', '-', '?') used when the Reader returns '?'
    or there is no single statement; why: the code reason. coef: the constant (or constant expression) the edge
    scales with, for magnitudes and channels; gates: constants an ablation removes the edge by setting."""
    E.append({"from": src, "to": dst, "mech": mech, "timing": timing, "steps": list(steps), "hand": hand,
              "gates": list(gates), "term": term or f"{dst}<-{src}", "coef": coef, "cfg": cfg, "why": why})


GS = ("GOAL_SCALE",)
# ---- knowledge growth and retention (coupling, lesson-attachment, memory-forgetting, spacing)
edge("b", "rate", "lesson-attachment", "same", [S("rate", "r = np.exp(RATE_B", "w.b")], coef="RATE_B")
edge("value", "rate", "value-achievement", "lag", [S("rate", "r = np.exp(RATE_B", "w.value")], coef="RATE_V")
edge("engage", "rate", "effort-state", "lag", [S("rate", "r = np.exp(RATE_B", "w.engage")])
edge("rate", "lesson_gain", "lesson-attachment", "same", [S("lessons", "gain = G_LESSON * rate(w)", "rate(w)")])
edge("L", "lesson_gain", "lesson-attachment", "same", [S("lessons", "gain = G_LESSON * rate(w)", "L[:, ks]")],
     why="headroom 1 - theta/L", term="lesson headroom")
edge("L", "lesson_gain", "lesson-attachment", "same", [S("lessons", "prep = L[:, ks]", "L[:, ks]")], hand="+",
     why="prep = L / population-mean L: the learner's own L over a mean common to everyone", term="lesson prep")
edge("theta", "lesson_gain", "lesson-attachment", "same",
     [S("lessons", "gain = G_LESSON * rate(w)", "w.theta[:, ks]")], term="lesson headroom")
edge("theta", "A", "lesson-attachment", "same", [S("anchor_strength", "return (w.theta", "w.theta")],
     why="coupled knowledge, weighted by recency; M cancels between numerator and denominator, so C_COUPLING does "
         "not scale it")
edge("L", "A", "lesson-attachment", "same", [S("anchor_strength", "return (w.theta", "L")])
edge("A", "enc", "lesson-attachment", "same", [S("lessons", "encoded = w.rng.random", "A")])
edge("enc", "lesson_gain", "lesson-attachment", "same", [S("lessons", "gain = np.where(encoded", "encoded")])
edge("lesson_gain", "theta", "lesson-attachment", "same", [S("lessons", "w.theta[:, ks] += np.where(hybrid", "gain")])
edge("A", "half", "memory-forgetting", "same", [S("lessons", "w.half[:, ks] = KC_HALF", "A")], coef="BETA_LAMBDA")
edge("theta", "L", "coupling", "same", [S("World.limit", "return self.k_tilde", "self.theta")], gates=("C_COUPLING",),
     coef="C_COUPLING", why="L = k_tilde + M theta; M scales with C_COUPLING (no_coupling sets .05 of .8: removed)")
edge("k_tilde", "L", "coupling", "same", [S("World.limit", "return self.k_tilde", "self.k_tilde")])
edge("rate", "prac_gain", "lesson-attachment", "same", [S("attempt", "gain = (G_PRACTICE", "rate(w, idx)")])
edge("tau", "prac_gain", "effort-state", "same", [S("attempt", "gain = (G_PRACTICE", "tau")])
edge("over", "prac_gain", "cognitive-load", "same", [S("attempt", "gain = (G_PRACTICE", "overload")], coef="GAMMA_L")
edge("guess", "prac_gain", "effort-state", "same", [S("attempt", "gain = (G_PRACTICE", "guess")])
edge("hint", "prac_gain", "help-seeking-gaming", "same", [S("attempt", "gen = np.select", "hinted")], hand="-",
     why="gen = HINT_GEN (.8) when hinted, 0 at a bottom-out answer, 1 otherwise")
edge("y", "prac_gain", "response-and-within-task-learning", "same",
     [S("attempt", "retrieved = np.where(is_short", "via_recall")], hand="+",
     why="retrieved: effort bonus (>= 2/3) on a recalled success, FAIL_LEARN (.5) on a failure")
edge("prac_gain", "theta", "response-and-within-task-learning", "same",
     [S("attempt", "w.theta[i, k] += g * np.maximum", "g")])
edge("headroom", "theta", "lesson-attachment", "same", [S("attempt", "w.theta[i, k] += g * np.maximum", "g")],
     hand="+", why="gain x max(0, 1 - theta/L)")
edge("theta", "headroom", "lesson-attachment", "same",
     [S("attempt", "w.theta[i, k] += g * np.maximum", "w.theta[i, k]")], hand="-", why="1 - theta/L")
edge("L", "headroom", "coupling", "same", [S("attempt", "w.theta[i, k] += g * np.maximum", "L[i, k]")], hand="+",
     why="1 - theta/L")
edge("volume", "theta", "goals-behaviour", "same", hand="+",
     why="school_day runs count = base - skip + optional attempts; each adds a non-negative gain")
edge("volume", "prac_n", "response-and-within-task-learning", "same", hand="+", why="prac_n += 1 per retrieval")
edge("volume", "elapsed", "spacing", "same", hand="-", why="each attempt sets last_prac = today")
edge("volume", "fam", "familiarity-recognition", "same", [S("attempt", "w.fam[i, k] += FAM_G", "FAM_G")], hand="+",
     why="fam += FAM_G (1 - fam) per attempt")
edge("half", "retain", "memory-forgetting", "same", [S("decay_to", "factor = (1 + t_prev", "w.half")], hand="+",
     gates=("KC_HALF",), why="(h + t_prev)/(h + t_now), t_now >= t_prev: increasing in h")
edge("elapsed", "retain", "memory-forgetting", "same", [S("decay_to", "factor = (1 + t_prev", "t_now")],
     gates=("KC_HALF",))
edge("retain", "theta", "memory-forgetting", "same",
     [S("decay_to", "w.theta = np.where(above, floor + (w.theta - floor) * factor", "factor")], hand="+",
     why="applied only where theta > floor (above): (theta - floor) > 0")
edge("theta", "peak", "memory-forgetting", "same", [S("school_day", "w.peak = np.maximum(w.peak, w.theta)", "w.theta")])
edge("peak", "floor", "memory-forgetting", "same", [S("decay_to", "floor = np.maximum(w.theta0", "w.peak")],
     coef="FLOOR_FRAC")
edge("floor", "theta", "memory-forgetting", "same",
     [S("decay_to", "w.theta = np.where(above, floor + (w.theta - floor) * factor", "floor")], hand="+",
     why="floor + (theta - floor) factor: 1 - factor >= 0")
edge("retain", "fam", "familiarity-recognition", "same", hand="+", gates=("KC_HALF",),
     why="familiarity decays on the same clock (FAM_HALF_X h)")
edge("y", "half", "spacing", "same", [S("space", "w.half[ii, kk] = np.minimum(HALF_MAX, w.half[ii, kk] * np.where(ok", "ok")],
     hand="+", gates=("SPACE_RULE",), why="v7h: x(1 + SP_G2 sat (1 - R)) >= 1 on a success, x SP_FAIL (.85) on a failure")
edge("elapsed", "half", "spacing", "same",
     [S("space", "R = 1 / (1 + gap[new]", "gap[new]"),
      S("space", "w.half[ii, kk] = np.minimum(HALF_MAX, w.half[ii, kk] * np.where(ok", "R")], hand="+",
     gates=("SPACE_RULE",), why="a longer gap (lower R) lengthens more after a success")
edge("stab", "mem", "item-memory", "same", [S("attempt", "R = retrievability(w.stab", "w.stab[idx, item]")])
edge("mem", "eta", "item-memory", "same", [S("attempt.p_of", "eta = (item_eta", "mem")])
edge("y", "stab", "item-memory", "same", hand="+", why="update_stability: S x grow on a success, x FAIL_FRAC on a failure")
# ---- response (cognitive-load, response, known-state, transfer-span, familiarity, discrimination)
edge("theta", "level", "response-and-within-task-learning", "same", [S("elements", "lv = w.theta[idx[s]", "w.theta")])
edge("level", "eta", "response-and-within-task-learning", "same", [S("attempt.p_of", "eta = (item_eta", "level")])
edge("tau", "eta", "effort-state", "same", [S("attempt.p_of", "eta = (item_eta", "tau")], coef="ZETA")
edge("over", "eta", "cognitive-load", "same", [S("attempt.p_of", "eta = (item_eta", "over")], coef="GAMMA_R")
edge("cap", "over", "cognitive-load", "same", [S("attempt.p_of", "over = np.maximum(0.0", "cap")])
edge("b", "cap", "cognitive-load", "same", [S("World.capacity", "return 3.0 + 0.8", "self.b")])
edge("nun", "over", "cognitive-load", "same", [S("attempt.p_of", "over = np.maximum(0.0", "un")])
edge("items", "nun", "cognitive-load", "same", [S("attempt", "n_un = n_un + (w.item_ext", "w.item_ext[item]")])
edge("theta", "nun", "cognitive-load", "same", hand="-",
     why="elements(): an automated component (frac > auto_at) has no element; else 1 + E_INNER max(0, 1 - frac)")
edge("L", "nun", "coupling", "same", hand="+", why="elements(): frac = theta/L")
edge("eta", "p", "response-and-within-task-learning", "same", [S("attempt.p_of", "q = notice * respond", "eta")])
edge("kn", "p", "known-state", "same", [S("attempt.p_of", "q = notice * respond", "kn")], gates=("USE_KNOWN",),
     why="respond = kn (1 - SLIP) + (1 - kn) q: + while q < 1 - SLIP")
edge("theta", "kn", "known-state", "same", [S("attempt", "kn = np.where(is_short, known(", "w.theta[idx, k_c]")],
     gates=("USE_KNOWN",))
edge("L", "kn", "known-state", "same", [S("attempt", "kn = np.where(is_short, known(", "L[idx, k_c]")],
     gates=("USE_KNOWN",))
edge("notice", "p", "transfer-span", "same", [S("attempt.p_of", "q = notice * respond", "notice")])
edge("span", "notice", "transfer-span", "same", [S("attempt", "notice = np.where(is_short", "w.span[idx, k_c]")],
     gates=("NOTICE_0",), why="NOTICE_0 = 50 saturates notice at 1: the span term no longer moves it")
edge("dist", "notice", "transfer-span", "same", [S("attempt", "notice = np.where(is_short", "w.item_dist[item]")],
     gates=("NOTICE_0",))
edge("y", "span", "transfer-span", "same", [S("attempt", "w.span[i[far], k[far]] += SPAN_G", "SPAN_G")], hand="+",
     why="span grows on a far success")
edge("fam", "fam_f", "familiarity-recognition", "same", [S("attempt", "fam_f = FAM_REC * w.fam", "w.fam[idx, k_c]")],
     gates=("FAM_REC",), coef="FAM_REC")
edge("fam_f", "p", "familiarity-recognition", "same", hand="+",
     why="RSP.observed: on MC, recognition with chance fam_f when production fails")
edge("sim", "confused", "discrimination", "same", [S("attempt", "p_l = np.where(has_l", "w.sim[kl]"),
                                                     S("attempt", "confused = w.rng.random(n) <", "p_l")],
     gates=("SIM_MAX",))
edge("discrim", "confused", "discrimination", "same", [S("attempt", "p_l = np.where(has_l", "w.discrim[idx, kl]"),
                                                         S("attempt", "confused = w.rng.random(n) <", "p_l")])
edge("confused", "p", "discrimination", "same", [S("attempt", "p = np.where(confused, RSP.floor(mc), p)", "confused")],
     hand="-", why="p -> chance (MC) or 0 (CR)")
edge("confused", "discrim", "discrimination", "same", [S("attempt", "inc = DISC_G * (1 + DISC_ERR", "confused")],
     gates=("SIM_MAX",))
edge("volume", "discrim", "discrimination", "same", hand="+", gates=("SIM_MAX",),
     why="each uncued attempt with a neighbour adds DISC_G (only where sim > 0)")
# ---- effort, guessing, help (effort-state, goals-behaviour, help-seeking-gaming, belonging)
edge("value", "tau", "value-achievement", "lag", [S("effort", "mot = v8e2_motive", "w.value[idx, d]"),
                                                     S("effort", "tau = (mot + 0.4", "mot")])
edge("pi", "tau", "effort-state", "same", [S("effort", "tau = (mot + 0.4", "w.pi[idx]")])
edge("incentive", "tau", "effort-state", "same", [S("effort", "tau = (mot + 0.4", "w.incentive[w.cls[idx]]")])
edge("state", "tau", "effort-state", "lag", [S("effort", "tau = (mot + 0.4", "w.state[idx]")])
edge("engage", "tau", "effort-state", "lag", [S("effort", "tau = (mot + 0.4", "w.engage[idx]")])
for g in ("MAP", "PAP", "WA", "PAV"):
    edge(g, "tau", "goals-behaviour", "lag", [S("effort", "tau = (mot + 0.4", f"g[:, {g}]")], gates=GS,
         coef="GOAL_SCALE")
edge("ident", "tau", "belonging-identity", "lag", [S("effort", "tau = (mot + 0.4", "w.ident[idx, d]")],
     gates=("IDC",), coef="IDC")
edge("yacc", "tau", "belonging-identity", "lag", [S("effort", "tau = (mot + 0.4", "w.yesterday_acc[idx, d]")],
     gates=("IDC",), hand="?", why="IDC ident (1 - yesterday's accuracy): sign set by ident (state)")
edge("helpless", "tau", "attribution-persistence", "lag", [S("effort", "tau = (mot + 0.4", "w.helpless[idx, d]")])
edge("state_noise", "state", "effort-state", "same", hand="+", gates=("STATE_SD",), why="AR(1) innovation")
edge("engage_noise", "engage", "effort-state", "same", hand="+", gates=("ENGAGE_SD",), why="AR(1) innovation")
edge("tau", "guess", "effort-state", "same", [S("attempt", "guess = ((v8e2_floor_tau", "tau")])
edge("eta", "rapid", "effort-state", "same", [S("attempt", "e_rg = v8e2_expectancy", "p0"),
                                               S("attempt", "rapid = self_help & (w.rng.random(n) < 1 / (1 + np.exp(-(RG0", "e_rg")],
     gates=("RG0",), why="judged(p0) rises with the response chance; rapid guessing falls with expectancy")
edge("rapid", "guess", "effort-state", "same", [S("attempt", "guess = guess | rapid", "rapid")], gates=("RG0",))
edge("guess", "p", "effort-state", "same", [S("attempt", "p = np.where(guess, RSP.floor(mc)", "guess")], hand="-",
     why="p -> chance or 0")
edge("eta", "ask", "help-seeking-gaming", "same", [S("attempt", "ph = judged(w, idx, d, p0)", "p0"),
                                                     S("attempt", "ask = self_help & (w.rng.random(n) < np.minimum(1, prop", "ph")])
edge("MAP", "ask", "help-seeking-gaming", "lag", [S("attempt", "prop = HELP_PROP * np.exp", "g0[:, MAP]"),
                                                    S("attempt", "ask = self_help & (w.rng.random(n) < np.minimum(1, prop", "prop")],
     gates=GS)
edge("PAV", "ask", "help-seeking-gaming", "lag", [S("attempt", "prop = HELP_PROP * np.exp", "g0[:, PAV]"),
                                                    S("attempt", "ask = self_help & (w.rng.random(n) < np.minimum(1, prop", "prop")],
     gates=GS)
edge("ask", "hint", "help-seeking-gaming", "same", hand="+", why="support[ask & ~to_peer] = HINT")
edge("ask", "peer", "peer-help-networks", "same", [S("attempt", "to_peer = ask & is_short", "ask")],
     gates=("PEER_SHARE",), coef="PEER_SHARE")
edge("peer", "hint", "peer-help-networks", "same", hand="+", why="HINT_AI or ANSWER_AI support (or HINT with no friend)")
edge("hint", "p", "help-seeking-gaming", "same", hand="+", why="p_of with HINT_REMOVES fewer elements and HINT_BOOST")
edge("theta", "help_given", "peer-help-networks", "lag", [S("attempt", "wgt = np.where(has, np.exp(HELP_SEL", "w.theta[fr0, ak[:, None]]")],
     gates=("PEER_SHARE",), why="friends are picked with weight exp(HELP_SEL theta/L)")
edge("help_given", "theta", "peer-help-networks", "same", hand="+", gates=("PEER_SHARE",),
     why="an explaining helper gains EXPLAIN_GAIN G_PRACTICE (1 - theta/L)")
edge("volume", "homework", "parental-help", "same", hand="+", gates=("PARENT_HELP",),
     why="slots beyond the learner's own work with a helping parent")
edge("homework", "hint", "parental-help", "same", hand="+", gates=("PARENT_HELP",), why="HINT_AI or ANSWER_AI")
edge("homework", "p", "parental-help", "same", hand="+", gates=("PARENT_HELP",), why="ANSWER_AI_P .95 or a hint")
edge("homework", "prac_gain", "parental-help", "same", hand="-", gates=("PARENT_HELP",),
     why="a copied answer has gen 0; a hint HINT_GEN")
edge("hint", "help_after_err", "help-seeking-gaming", "same", hand="+", why="help code > 0 after an engaged error")
edge("homework", "help_after_err", "parental-help", "same", hand="+", gates=("PARENT_HELP",))
edge("peer", "peer_events", "peer-help-networks", "same", hand="+", why="logged help edges")
# gaming, harvesting, protest, careless
edge("value", "gaming", "goals-behaviour", "lag", [S("attempt", "start = w.rng.random(n) < 1 / (1 + np.exp(-(GAME_BASE", "value_units(w, idx, d)")],
     gates=GS, coef="GAME_VALUE")
edge("frust", "gaming", "goals-behaviour", "same", [S("attempt", "start = w.rng.random(n) < 1 / (1 + np.exp(-(GAME_BASE", "frust")],
     gates=GS)
edge("yacc", "frust", "goals-behaviour", "lag", [S("attempt", "frust = 1 - w.yesterday_acc", "w.yesterday_acc[idx, d]")])
edge("prior_z", "gaming", "goals-behaviour", "same", [S("attempt", "start = w.rng.random(n) < 1 / (1 + np.exp(-(GAME_BASE", "prior_z(w, idx, d)")],
     gates=GS)
edge("theta", "prior_z", "goals-behaviour", "same", hand="+", why="prior_z: the learner's domain level, z-scored")
edge("game_disp", "gaming", "goals-behaviour", "same", [S("attempt", "start = w.rng.random(n) < 1 / (1 + np.exp(-(GAME_BASE", "w.game_disp[idx]")])
edge("gaming", "y", "help-seeking-gaming", "same", hand="-", why="y & (behav == 0)")
edge("gaming", "prac_gain", "help-seeking-gaming", "same", hand="-", why="guess |= on: no gain")
for g, s_ in (("WA", "+"), ("PAP", "+"), ("MAP", "-")):
    edge(g, "harvest", "goals-behaviour", "lag",
         [S("attempt", "harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE", f"g[:, {g}]")],
         gates=GS + (f"HARV_{g}",), coef=f"HARV_{g}", term="harvest goals")
edge("harv_disp", "harvest", "goals-behaviour", "same",
     [S("attempt", "harvest = ~on & ~careless & (w.rng.random(n) < 1 / (1 + np.exp(-(HARV_BASE", "w.harv_disp[idx]")])
edge("harvest", "y", "goals-behaviour", "same", hand="-", why="y & (behav == 0)")
edge("harvest", "prac_gain", "goals-behaviour", "same", hand="-", why="guess |= harvest: no gain")
edge("bel", "protest", "belonging-identity", "lag",
     [S("attempt", "protest = ~on & ~careless & ~harvest", "bel_logit(w)[idx, d]")], gates=("PROT_K",), hand="-",
     why="logit PROT_BASE - PROT_K bel_logit")
edge("protest", "y", "belonging-identity", "same", hand="-")
edge("protest", "prac_gain", "belonging-identity", "same", hand="-")
edge("theta", "automated", "cognitive-load", "same", hand="+", why="theta/L > auto_at")
edge("automated", "careless", "goals-behaviour", "same", [S("attempt", "careless = ~on & automated", "automated")])
edge("PAP", "careless", "goals-behaviour", "lag", [S("attempt", "careless = ~on & automated", "g[:, PAP]")], gates=GS)
edge("careless", "y", "goals-behaviour", "same", hand="-")
edge("p", "y", "response-and-within-task-learning", "same", [S("attempt", "y = (u_y < p_y) & ~miserr", "p_y")])
edge("miserr", "y", "misconceptions", "same", [S("attempt", "y = (u_y < p_y) & ~miserr", "miserr")])
# ---- misconceptions, refutation, elimination
edge("prim", "fires", "misconceptions", "same", [S("fires", "pr = 1 / (1 + np.exp(-MIS_K", "mis_get(w, i, k, ctx)")],
     gates=("MIS_PREV",), why="MIS_PREV 0: no fragment components, nothing fires")
edge("sc", "fires", "misconceptions", "same", [S("fires", "pr = 1 / (1 + np.exp(-MIS_K", "w.sc[i, k, ctx]")],
     gates=("MIS_PREV",))
edge("theta", "fires", "misconceptions", "same", [S("fires", "pr = 1 / (1 + np.exp(-MIS_K", "frac")], gates=("MIS_PREV",))
edge("trap", "fires", "misconceptions", "same", hand="+", gates=("MIS_PREV",), why="only trap items read a fragment")
edge("fires", "miserr", "misconceptions", "same", hand="+", gates=("MIS_PREV",), why="readout: fired -> miserr")
edge("miserr", "prim", "misconceptions", "lag", hand="-", why="correct_error: priority x (1 - MIS_CORRECT frac hyper)")
edge("miserr", "sc", "misconceptions", "lag", hand="+", why="correct_error: sc += SC_ERR hyper (SC_MAX - sc)")
edge("teacher_knows", "prim", "misconceptions", "lag", [S("weekly_teaching", "mis_set(w, who, k, c, np.maximum(MIS_FLOOR * pk, mis_get(w, who, k, c) * (1 - REFUTE", "REFUTE")],
     hand="-", gates=("REFUTE",), why="priority x (1 - REFUTE frac) for the teacher's class")
edge("teacher_knows", "sc", "misconceptions", "lag", hand="+", gates=("SC_REF",), why="sc += SC_REF (SC_MAX - sc)")
edge("p", "pick", "option-elimination", "same", hand="-", why="pick needs ~(u_y < p)")
edge("fires", "pick", "option-elimination", "same", hand="-", why="pick needs ~fired")
edge("trap", "pick", "option-elimination", "same", hand="+", gates=("USE_ELIM",))
edge("pick", "miserr", "option-elimination", "same", hand="+", gates=("USE_ELIM",),
     why="a wrong MC answer that eliminated lands on the lure: miserr (after y is drawn)")
edge("theta", "pick", "option-elimination", "same", hand="+", gates=("USE_ELIM",), why="RSP.lure_pick(theta/L)")
edge("T_refute", "sc", "misconceptions", "same", hand="+", why="refutation_lesson: sc += RF_SC (SC_MAX - sc)")
edge("T_refute", "prim", "misconceptions", "same", hand="-", why="priority x (1 - RF_PRIM)")
# ---- attribution and quitting
edge("mindset", "ab_fail", "attribution-persistence", "same", hand="-",
     why="softmax: s_ab - MS_W ms, s_ef + .5 MS_W ms: P(ability | failure) falls with mindset")
edge("mindset", "ef_fail", "attribution-persistence", "same", hand="+")
edge("y", "ab_fail", "attribution-persistence", "same", hand="-", why="consequences only after a failure")
edge("y", "ef_fail", "attribution-persistence", "same", hand="-")
edge("y", "ex_fail", "attribution-persistence", "same", hand="-")
edge("ab_fail", "beta", "attribution-persistence", "same", [S("attribute", "w.beta[ab, d] -= AB_BETA", "AB_BETA")],
     hand="-", gates=("AB_BETA",), coef="AB_BETA")
edge("ab_fail", "PAV", "attribution-persistence", "same", hand="+", gates=("AB_PAV",), coef="AB_PAV")
edge("ab_fail", "helpless", "attribution-persistence", "same", hand="+", gates=("HELP_TAU",), coef="HELP_TAU")
edge("ef_fail", "helpless", "attribution-persistence", "same", hand="-", gates=("EFF_TAU",), coef="EFF_TAU")
edge("ex_fail", "value", "attribution-persistence", "same", hand="-", gates=("EXT_VAL",), coef="EXT_VAL")
edge("ab_fail", "last_ab", "attribution-persistence", "same", hand="+", why="last_attr = cat + 1 on a failure")
edge("last_ab", "quit", "attribution-persistence", "same", [S("quit_chance", "logit = (Q0", "w.last_attr[idx] == 1")],
     gates=("Q_AB",), coef="Q_AB")
edge("y", "err_run", "attribution-persistence", "same", hand="-", why="err_run resets on a success, +1 on a failure")
edge("err_run", "quit", "attribution-persistence", "same", [S("quit_chance", "logit = (Q0", "w.err_run[idx, d]")],
     gates=("Q_RUN",), coef="Q_RUN")
edge("pi", "quit", "attribution-persistence", "same", [S("quit_chance", "logit = (Q0", "w.pi[idx]")], coef="Q_PI")
edge("MAP", "quit", "goals-behaviour", "lag", [S("quit_chance", "logit = (Q0", "g[:, MAP]")], gates=GS)
edge("errclim", "quit", "attribution-persistence", "same", [S("quit_chance", "logit = (Q0", "w.errclim[w.cls[idx]]")])
edge("quit", "volume", "attribution-persistence", "same", hand="-", why="a stopped learner attempts no more today")
edge("quit", "quit_share", "attribution-persistence", "same", hand="+")
edge("y", "quit", "attribution-persistence", "same", hand="-", why="the quit draw runs on failed learners only")
# ---- volume: skipping and optional practice
for g in ("WA", "PAV", "MAP"):
    edge(g, "skip", "goals-behaviour", "lag", [S("school_day", "skip_logit = (SKIP_BASE", f"g[:, {g}]"),
                                                 S("school_day", "p_skip = 1 / (1 + np.exp(-skip_logit))", "skip_logit"),
                                                 S("school_day", "skip = w.rng.binomial(base, p_skip)", "p_skip")],
         gates=GS)
edge("bel", "skip", "belonging-identity", "lag", [S("school_day", "skip_logit = (SKIP_BASE", "belonging(w)[:, d]"),
                                                    S("school_day", "p_skip = 1 / (1 + np.exp(-skip_logit))", "skip_logit"),
                                                    S("school_day", "skip = w.rng.binomial(base, p_skip)", "p_skip")],
     gates=("BEL_SKIP",), coef="BEL_SKIP")
edge("skip", "volume", "goals-behaviour", "same", [S("school_day", "count = base - skip + optional", "skip")])
edge("skip", "skip_share", "goals-behaviour", "same", hand="+")
edge("yacc", "volume", "goals-behaviour", "lag", [S("school_day", "base = 2 + 2 * (w.yesterday_acc", "w.yesterday_acc[:, d]")],
     hand="-", why="two extra assigned items after a day below .55")
for g, sg in (("MAP", "+"), ("WA", "-")):
    edge(g, "optional", "goals-behaviour", "lag", [S("school_day", "opt_logit = GOAL_SCALE * (0.4", f"g[:, {g}]"),
                                                     S("school_day", "opt_rate = np.maximum(0.0, 0.6 * w.pi + 0.3) * np.exp(opt_logit)", "opt_logit"),
                                                     S("school_day", "optional = w.rng.poisson(opt_rate)", "opt_rate")],
         gates=GS)
edge("pi", "optional", "goals-behaviour", "same", [S("school_day", "opt_rate = np.maximum(0.0, 0.6 * w.pi + 0.3) * np.exp(opt_logit)", "w.pi"),
                                                     S("school_day", "optional = w.rng.poisson(opt_rate)", "opt_rate")])
edge("optional", "volume", "goals-behaviour", "same", [S("school_day", "count = base - skip + optional", "optional")])
edge("y", "yacc", "goals-behaviour", "same", hand="+", why="yesterday_acc = acc_today / n_today")
# ---- weekly beliefs (self-concept-comparison, value-achievement, goals, belonging)
edge("y", "accz", "self-concept-comparison", "lag", hand="+", why="week_correct += y; class-relative z each week")
edge("accz", "beta", "self-concept-comparison", "same", [S("weekly_beliefs", "w.beta[ok, d] += RHO_SELF * (own", "own")],
     hand="+", coef="RHO_SELF",
     why="RHO_SELF + KAPPA_SELF - KAPPA_NEAR = .10 + .15 - .05 > 0 (own appears in all three terms)")
edge("beta", "value", "value-achievement", "same", [S("value_update", "w.value += RHO_VALUE * (w.beta - w.value)", "w.beta")],
     coef="RHO_VALUE")
edge("accz", "MAP", "goals-behaviour", "same", [S("weekly_beliefs", "fail = np.maximum(0, -zz)", "zz"),
                                                  S("weekly_beliefs", "gs[:, :, MAP] -= GOAL_FAIL * fail", "fail")],
     coef="GOAL_FAIL")
edge("accz", "PAV", "goals-behaviour", "same", [S("weekly_beliefs", "fail = np.maximum(0, -zz)", "zz"),
                                                  S("weekly_beliefs", "gs[:, :, PAV] += GOAL_FAIL * fail", "fail")],
     coef="GOAL_FAIL")
edge("tsup", "app", "belonging-identity", "same", [S("weekly_belonging", "target = BS_TEACH", "w.tsup[:, None]")],
     gates=("BS_TEACH",), coef="BS_TEACH")
edge("help_given", "app", "belonging-identity", "same", [S("weekly_belonging", "target = BS_TEACH", "peer")],
     gates=("BS_PEER",), coef="BS_PEER", why="RELATIONAL: peer standing = friends and help given")
edge("accz", "app", "belonging-identity", "same", [S("weekly_belonging", "target = BS_TEACH", "z")],
     gates=("BS_REC",), coef="BS_REC")
edge("app", "bel", "belonging-identity", "same", hand="+", why="belonging = afford / (1 + exp(-(app_trait + app_state)))")
edge("bel", "ident", "belonging-identity", "same", [S("weekly_belonging", "w.ident += RHO_ID", "bel_logit(w)")],
     coef="RHO_ID")
edge("accz", "ident", "belonging-identity", "same", [S("weekly_belonging", "w.ident += RHO_ID", "z")])
edge("ae", "tsup", "belonging-identity", "lag", [S("weekly_belonging", "w.tsup += RHO_TS", "w.ae")], coef="TS_AE")
edge("warmth", "tsup", "belonging-identity", "same", [S("weekly_belonging", "w.tsup += RHO_TS", "w.warmth[w.cls]")])
edge("MAP", "ae", "belonging-identity", "same", [S("weekly_belonging", "ae_now = 0.5 * g_map", "g_map")])
edge("bel", "ae", "belonging-identity", "same", [S("weekly_belonging", "ae_now = 0.5 * g_map", "bel_logit(w)")])
edge("helpless", "helpless", "attribution-persistence", "lag", hand="+", why="x HELP_DECAY daily (persistence)")
# ---- readouts
edge("theta_pre", "theta", "memory-forgetting", "lag", hand="+", why="the year's level starts where the pre-test found it")
edge("theta", "theta_post", "memory-forgetting", "lag", hand="+",
     why="the year-end level: the in-year level carried forward (persistence)")
edge("theta_pre", "value_at_pre", "value-achievement", "lag", hand="+",
     why="value at the pre-test: relaxed toward beta (RHO_VALUE), which year 1's accuracy formed (summary)")
edge("b", "value_at_pre", "value-achievement", "lag", hand="0", why="no direct term; listed so the node is explicit")
edge("b", "theta_pre", "lesson-attachment", "lag", hand="+", why="year 1 ran the same rate() multiplier (summary of year 1)")
edge("value", "theta_pre", "value-achievement", "lag", hand="+", why="year 1's value through rate() and effort (summary)")
edge("theta_pre", "beta", "self-concept-comparison", "lag", hand="+", why="year 1's accuracy formed beta (summary)")
for t, src in (("pre", "theta_pre"), ("post", "theta_post"), ("test_mc", "theta_post"), ("test_cr", "theta_post")):
    edge(src, t, "observation-measurement", "same", [S("test_score", "core = ability(th) - delta", "th")],
         why="test_score: ability(theta) - delta")
    edge("test_noise", t, "observation-measurement", "same", hand="+", why="fresh items, idiosyncratic noise")
    edge("value_at_pre" if t == "pre" else "value", t, "value-achievement", "lag",
         [S("test_score", "mot = V8E2_BV", "w.value[:, d]")], why="test-taking effort 0.5 value (V8E2 off), read at the sitting")
    if t != "pre":
        edge("span", t, "transfer-span", "same", hand="+", gates=("NOTICE_0",), why="notice(span - dist) in test_score")
        edge("discrim", t, "discrimination", "same", hand="+", gates=("SIM_MAX",), why="select=True: confusion at test")
        edge("sim", t, "discrimination", "same", hand="-", gates=("SIM_MAX",))
        edge("theta_post", t, "known-state", "same", hand="+", gates=("USE_KNOWN",), why="respond(., known(theta/L))")
edge("fam", "test_mc", "familiarity-recognition", "same", hand="+", gates=("FAM_REC",),
     why="RSP.observed(q, mc, FAM_REC, fam, 1 - lure): recognition on MC")
edge("post", "gain_test", "observation-measurement", "same", hand="+", why="post - pre")
edge("pre", "gain_test", "observation-measurement", "same", hand="-", why="post - pre")
edge("y", "err", "observation-measurement", "same", hand="-")
edge("miserr", "intuit", "misconceptions", "same", hand="+", why="intuitive answers among wrong answers")
edge("p", "intuit", "misconceptions", "same", hand="+", why="fewer non-intuitive errors when p is high (ratio)")
edge("y", "trap_acc", "misconceptions", "same", hand="+")
edge("gaming", "gaming_share", "help-seeking-gaming", "same", hand="+")
edge("harvest", "harvest_rate", "goals-behaviour", "same", hand="+")
edge("prac_n", "rt", "response-and-within-task-learning", "same", [S("attempt", "speed = 0.5 + 0.5 * np.exp(-w.prac_n", "w.prac_n[idx, k_for_rt]")])
edge("nun", "rt", "cognitive-load", "same", [S("attempt", "t_alg = RT_BASE + RT_PER_ELEM", "n_un")])
edge("y", "attr_comp", "attribution-persistence", "same", hand="+",
     why="s_ab + .5 + SSB and s_ex - SSB on a success: more ability, less external")
edge("mindset", "attr_comp", "attribution-persistence", "same", hand="?",
     why="- ability, + effort weight: the composite weights 2 / 1 / .5 make the sign depend on the mix")
# ---- treatments (harness)
edge("T_mindset", "mindset", "attribution-persistence", "same", hand="+", why="at5_mindset: +1 SD")
edge("T_compare", "span", "transfer-span", "same", hand="+", coef="SPAN_CMP - 2 * SPAN_CASE",
     why="case_lesson: compare adds SPAN_CMP, separate 2 SPAN_CASE: .25 - .10 > 0")
edge("T_invent", "span", "transfer-span", "same", hand="+", coef="SPAN_INV - SPAN_CASE",
     why="invent SPAN_INV vs tell SPAN_CASE: .25 - .05 > 0")
edge("T_invent", "volume", "transfer-span", "same", hand="-", why="4 practice attempts instead of 6")
edge("T_interleave", "confused", "discrimination", "same", hand="+", gates=("SIM_MAX",),
     why="interleaved items are uncued: confusion possible during practice")
edge("T_interleave", "elapsed", "spacing", "same", hand="+", why="interleaving spaces the attempts on a component")
# ---- V8F block (configuration v8f)
edge("accz", "f_bach", "value-achievement", "same", hand="+", cfg="v8f",
     why="f_bach += RHO_SELF (scale own - f_bach) - scale (k_far (other - own) - k_near (nb - own))")
edge("f_bach", "value", "value-achievement", "same", [S("v8f_value", "return V8E_SIG0", "w.f_bach")], cfg="v8f",
     coef="V8F_CA", gates=("V8F_CA",), term="value: c_A z(f_bach)")
edge("f_bach", "value_y2", "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_CA", gates=("V8F_CA",),
     term="value: c_A z(f_bach)")
edge("f_bach", "f_bbar", "value-achievement", "lag", hand="-", cfg="v8f", why="f_bbar relaxes to beta - f_bach")
edge("beta", "f_bbar", "value-achievement", "lag", hand="+", cfg="v8f")
edge("f_bbar", "Tv", "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_WT", gates=("V8F_WT",),
     term="T: w_T z(beta_bar)")
edge("e_int", "Tv", "value-achievement", "same", hand="+", cfg="v8f", coef="sqrt(1 - V8F_WT**2 - V8F_WC**2)",
     gates=("V8F_WT",), term="T: sqrt(1 - w_T^2 - w_C^2) e")
for v in ("value", "value_y2"):
    edge("Tv", v, "value-achievement", "same", hand="+", cfg="v8f", coef="sqrt(V8F_HS)", term="value: sqrt(HS) z(T)")
    edge("rv", v, "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_CS", term="value: c_S z(r)")
    edge("Pdev", v, "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_CP", term="value: c_P z(P - Pc)")
    edge("fS", v, "value-achievement", "same", hand="+", cfg="v8f",
         coef="sqrt(1 - V8F_HS - V8F_CS**2 - V8F_CP**2 - V8F_CA**2)", gates=("V8F_CA",), term="value: rest z(S)")
edge("beta", "rv", "value-achievement", "same", hand="+", cfg="v8f", why="r = resid(beta - f_bach on beta_bar)")
edge("f_bach", "rv", "value-achievement", "same", hand="-", cfg="v8f")
edge("tsup", "Pdev", "value-achievement", "same", hand="+", cfg="v8f")
edge("theta_pre", "f_bach", "value-achievement", "lag", hand="+", cfg="v8f", why="year 1's accuracy feedback (summary)")
edge("value_y2", "value", "value-achievement", "lag", hand="0", cfg="v8f",
     why="v8f_value recomputes value every week from its parts: no memory in value itself")
# year 1 under V8F (before the pre-test): value from the same parts, and its reverse path into learning
edge("e_int", "value_y1", "value-achievement", "same", hand="+", cfg="v8f", coef="sqrt(1 - V8F_WT**2 - V8F_WC**2)",
     gates=("V8F_WT",), term="T: sqrt(1 - w_T^2 - w_C^2) e", why="e is fixed: the same interest in every week")
edge("f_bbar", "value_y1", "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_WT", gates=("V8F_WT",),
     term="T: w_T z(beta_bar)")
edge("theta_pre", "value_y1", "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_CA", gates=("V8F_CA",),
     term="value: c_A z(f_bach)", why="year 1's accuracy feedback, through the same term")
edge("fS_y1", "value_y1", "value-achievement", "same", hand="+", cfg="v8f",
     coef="sqrt(1 - V8F_HS - V8F_CS**2 - V8F_CP**2 - V8F_CA**2)", gates=("V8F_CA",), term="value: rest z(S)")
edge("fS_y1", "fS", "value-achievement", "lag", hand="+", cfg="v8f", coef="V8F_PHI_S**36",
     why="f_S is AR(1) at V8F_PHI_S a week: 36 school weeks from year 1 to the start of year 2")
edge("value_y2", "pre", "value-achievement", "same", hand="+", cfg="v8f", coef="V8F_BV", gates=("V8F_BV",),
     term="test effort: b_V value", why="V8F test effort: V8F_BV value / sd + V8F_BI f_m, read at the sitting")
edge("value_y1", "theta_pre", "value-achievement", "lag", hand="+", cfg="v8f",
     why="value -> effort (v8e2_motive) -> learning in year 1: the reverse path")
# ---- P3 event block (configuration p3; the trio's closed form, traces/p3_misclassification.md)
edge("E", "neff", "memory-forgetting", "same", hand="+", cfg="p3", coef="MF_BG", why="exposure adds (1 + gap)^(MF_BG/MF_BN) to n_eff")
edge("neff", "fflo", "memory-forgetting", "same", hand="+", cfg="p3", coef="MF_BN", why="f = sigmoid(MF_B0 + MF_BN ln n_eff)")
edge("fflo", "floor_e", "memory-forgetting", "same", hand="+", cfg="p3", why="floor = theta0 + f max(0, peak - theta0)")
edge("peak_e", "floor_e", "memory-forgetting", "same", hand="+", cfg="p3")
edge("theta0_e", "floor_e", "memory-forgetting", "same", hand="+", cfg="p3")
edge("floor_e", "theta_ret", "memory-forgetting", "same", hand="+", cfg="p3", why="floor + (theta - floor)/(1 + t/h)")
edge("theta_ev", "theta_ret", "memory-forgetting", "same", hand="+", cfg="p3")
edge("h", "theta_ret", "memory-forgetting", "same", hand="+", cfg="p3")
edge("t", "clock", "memory-forgetting", "same", hand="+", cfg="p3")
edge("clock", "theta_ret", "memory-forgetting", "same", hand="-", cfg="p3")
edge("theta_ret", "p_first", "memory-forgetting", "same", hand="+", cfg="p3", why="sigma(a (1.6 ln(theta/.6) - delta))")
edge("theta_ret", "relearn", "memory-forgetting", "same", hand="-", cfg="p3", why="relearning gain x (1 - theta/L)")
edge("relearn", "theta_after", "memory-forgetting", "same", hand="+", cfg="p3")
edge("theta_ret", "theta_after", "memory-forgetting", "same", hand="+", cfg="p3")
edge("theta_after", "p_second", "memory-forgetting", "same", hand="+", cfg="p3")
edge("hist", "theta_ev", "memory-forgetting", "same", hand="+", cfg="p3", why="past practice raised theta")
edge("hist", "peak_e", "memory-forgetting", "same", hand="+", cfg="p3")


# ---- build(): the initial state's common causes (world.py build; a summary graph that leaves them out implies
# independencies the model does not have)
node("h", "trait", "?", note="home")
for nm in ("gc_MAP_PAP", "gc_MAP_WA", "gc_PAP_PAV", "gc_PAV_WA", "bv0"):
    node(nm, "trait", "?", note="a shared initial draw")
edge("h", "k_tilde", "coupling", "same", hand="+", why="general = .25 b + .15 h; k_tilde = exp(general + noise)")
edge("b", "k_tilde", "coupling", "same", hand="+", why="general = .25 b + .15 h")
edge("k_tilde", "theta_pre", "lesson-attachment", "same", hand="+", why="theta0 = .12 k_tilde exp(.2 h)")
edge("h", "theta_pre", "lesson-attachment", "same", hand="+", why="theta0 = .12 k_tilde exp(.2 h)")
edge("h", "parent", "parental-help", "same", hand="+", why="helps with chance sigmoid(.5 h)")
edge("bv0", "beta", "self-concept-comparison", "same", hand="+", why="beta0 drawn once; value0 = beta0.copy()")
edge("bv0", "value", "value-achievement", "same", hand="+", why="value0 = beta0.copy()")
for nm, a_, b_, sb in (("gc_MAP_PAP", "MAP", "PAP", "+"), ("gc_MAP_WA", "MAP", "WA", "-"), ("gc_PAP_PAV", "PAP", "PAV", "+"),
                       ("gc_PAV_WA", "PAV", "WA", "+")):
    edge(nm, a_, "goals-behaviour", "same", hand="+", why="GOAL_CORR (world.py build): general goal factors correlated")
    edge(nm, b_, "goals-behaviour", "same", hand=sb, why="GOAL_CORR: " + ("negative" if sb == "-" else "positive") + " correlation")


GROWTH_INTO_THETA = [i for i, e in enumerate(E) if e["to"] == "theta" and e["from"] not in ("theta_pre",)]
for i in GROWTH_INTO_THETA:
    e = dict(E[i])
    e["to"], e["why"] = "theta_post", (e["why"] + "; " if e["why"] else "") + "the same gain, accumulated to the year end"
    E.append(e)


# ================================================================================================ statistics

STATS = {
    # key: (type, args, note)
    "AT1_d": ("effect", ("y", "attr_comp"), "success vs failure attribution composite"),
    "AT3_beta": ("corr", ("mindset", "beta"), ""),
    "AT3_quit": ("corr", ("mindset", "quit_share"), ""),
    "AT4_r": ("corr", ("mindset", "post"), ""),
    "AT5_d": ("effect", ("T_mindset", "post"), "branch: +1 SD mindset"),
    "B1_test": ("corr", ("bel", "post"), ""),
    "D1_interactivity": ("effect", ("items", "err"), "item difficulty on element count"),
    "D1_trap": ("effect", ("trap", "err"), "item difficulty on trap"),
    "G2_partial": ("pcorr", ("gaming_share", "post", ("theta_pre", "pre")), "residualised on the pre-test"),
    "G3_pap": ("corr", ("gaming_share", "PAP"), ""),
    "G4_map": ("corr", ("MAP", "harvest_rate"), ""),
    "G4_skip": ("corr", ("skip_share", "post"), ""),
    "G4_wa": ("corr", ("WA", "harvest_rate"), ""),
    "H1_bottom_1101b": ("mean", ("help_after_err",), "split by pre-test half ignored (a level)"),
    "H1_top_1101b": ("mean", ("help_after_err",), "split by pre-test half ignored (a level)"),
    "IL1_d1": ("effect", ("T_interleave", "post"), "interleaved vs blocked, composite test"),
    "KPa_intuitive": ("mean", ("intuit",), "intuitive share of everyday-framed wrong answers"),
    "LA_diff": ("meandiff", ("test_mc", "test_cr"), "MC minus CR, same items"),
    "LA_r": ("corr", ("test_mc", "test_cr"), "disattenuated"),
    "LF_rt": ("effect", ("prac_n", "rt"), "RT after mastery relative to before"),
    "M4_density": ("mean", ("peer_events",), "help-network density"),
    "P8_pre_gain": ("corr", ("pre", "gain_test"), "r(pre, post - pre)"),
    "P8_pre_post": ("corr", ("pre", "post"), ""),
    "RF1_d": ("effect", ("T_refute", "trap_acc"), "refutation vs tell"),
    "TF_ratio": ("effect", ("T_compare", "post"), "compare / separate on a far test (sign of the log ratio)"),
    "TG_routine": ("effect", ("T_invent", "post"), "invent + 4 vs tell + 6, routine test"),
    "TK_trap": ("effect", ("teacher_knows", "trap_acc"), "teacher knows the misconception"),
    "V8E_r_value_pre": ("corr", ("value_y2", "pre"), "v8f; readout reliability .80"),
    "V8E_ach_to_value": ("pcorr", ("value", "pre", ("value_y2",)), "v8f; cross-lagged coefficient"),
    "P3_first_return": ("effect", ("E", "p_first"), "p3; exposed vs unexposed failure, first return"),
    "P3_second_return": ("effect", ("E", "p_second"), "p3; after relearning"),
}
NOT_REPRESENTED = {
    "G3_pap": None,
    "KPg_gap": "agreement between framings needs a node per framing and per item pair",
    "LC_rho": "an ordering over item levels (MC / recall / applied) inside one learner's attempts",
    "N2_bottom": "the board's visibility cost by class norm: a class-level interaction",
    "NWa_r": "open_tasks NK landscapes: outside world.py's step",
    "P10_spurt": "chunk formation is a hazard event; the graph has no chunk node",
    "P10_var_ratio": "a variance ratio around an event",
    "P1_gain_1101b": "cross-component prediction needs one node per component (the graph has one theta)",
    "P1_share_1101b": "a ratio of two cross-validated model gains",
    "P3_d10": "far transfer across domains needs one node per domain",
    "P4_expert": "expertise reversal: the sign of assistance is set by overload, i.e. by state (heterogeneity)",
    "P4_novice": "as P4_expert",
    "P7_level_ratio": "a ratio of cross-validated log-loss gains",
    "Z3_increase": "an increase in r from adding help shares to a regression",
}
NOT_REPRESENTED.pop("G3_pap")
CFG_OF = {"V8E_r_value_pre": "v8f", "V8E_ach_to_value": "v8f", "P3_first_return": "p3", "P3_second_return": "p3"}


# ================================================================================================ graph assembly

def sgn(s):
    return {"+": 1, "-": -1, "0": 0, "?": None}[s]


def ssym(s):
    return {1: "+", -1: "-", 0: "0", None: "?"}[s]


def resolve_edges(R, world, C):
    """Read each edge's sign from its statements; fall back to the hand sign; record both."""
    out = []
    for i, e in enumerate(E):
        code_sign, coef_code, lines, errs = (1 if e["steps"] else None), 1.0, [], []
        for fn, code, tgt in e["steps"]:
            try:
                s, c, ln = R.stmt_sign(fn, code, tgt)
            except Exception as ex:  # a fragment that no longer matches: reported, never silently ignored
                errs.append(f"{fn}: {ex}")
                s, c, ln = None, None, None
            code_sign = BS.mul(code_sign, s)
            coef_code = None if (c is None or coef_code is None) else coef_code * c
            lines.append(ln)
        hand = sgn(e["hand"]) if e["hand"] is not None else None
        used, basis = code_sign, "code"
        if e["steps"] and code_sign is not None and hand is not None and hand != code_sign:
            basis = "code (hand disagrees)"
        if code_sign is None or not e["steps"]:
            used, basis = hand, ("hand" if e["hand"] is not None else "unresolved")
        # magnitude: the constant the edge scales with, over its range
        mag = None
        if e["coef"]:
            allnames = set(re.findall(r"[A-Z][A-Z0-9_]+", e["coef"]))
            names = {n for n in allnames if n in C}
            rng = {n: C[n]["range"] for n in names if C[n]["range"]}
            if names and names == allnames and len(rng) == len(names):
                f = lambda d, ex=e["coef"]: eval(ex, {"sqrt": lambda x: math.sqrt(max(0.0, x))}, d)
                base = f({n: C[n]["value"] for n in names})
                mag = {"expr": e["coef"], "value": base, "range": BS.eval_range(rng, f)}
        out.append({**e, "id": i, "sign": used, "sign_code": ssym(code_sign) if e["steps"] else None,
                    "basis": basis, "lines": lines, "coef_code": coef_code, "magnitude": mag, "errors": errs})
    return out


def graph(edges, cfg):
    use = [e for e in edges if e["cfg"] == "base" or e["cfg"] == cfg]
    if cfg == "v8f":   # V8F replaces value's relaxation toward beta and drops rate()'s value term (V8E2); V8E2 turns
        # EXT_VAL's value hit off; year 1's value is value_y1 (end-of-year value cannot cause the start-of-year test)
        drop = {("beta", "value"), ("value", "rate"), ("ex_fail", "value"), ("value", "theta_pre"), ("value", "pre"), ("value_at_pre", "pre")}
        use = [e for e in use if (e["from"], e["to"]) not in drop]
    if cfg == "p3":
        use = [e for e in edges if e["cfg"] == "p3"]
    return use


def weight(e):
    m = e.get("magnitude")
    if m and m.get("value") is not None and 0 < abs(m["value"]) <= 1:
        return abs(m["value"])
    if e.get("coef_code") is not None and 0 < abs(e["coef_code"]) <= 1:
        return abs(e["coef_code"])
    return WDEF


class G:
    def __init__(self, edges):
        self.edges = [e for e in edges if e["sign"] != 0]
        self.out = defaultdict(list)
        self.inn = defaultdict(list)
        for e in self.edges:
            self.out[e["from"]].append(e)
            self.inn[e["to"]].append(e)
        self.nodes = set(self.out) | set(self.inn)
        self._memo = {}

    def paths_into(self, dst, maxlen=MAXLEN):
        """{source: [(sign, weight, frozenset(edge ids), nodes)]} for simple directed paths ending at dst."""
        if (dst, maxlen) in self._memo:
            return self._memo[(dst, maxlen)]
        res = defaultdict(list)
        res[dst].append((1, 1.0, frozenset(), (dst,)))
        count = [0]

        def dfs(v, sign, w, used, seen):
            for e in self.inn.get(v, ()):
                u = e["from"]
                if u in seen or count[0] > PATH_CAP * 20:
                    continue
                s2 = BS.mul(sign, e["sign"])
                w2 = w * weight(e)
                u2 = used | {e["id"]}
                res[u].append((s2, w2, u2, seen + (u,)))
                count[0] += 1
                if len(u2) < maxlen:
                    dfs(u, s2, w2, u2, seen + (u,))
        dfs(dst, 1, 1.0, frozenset(), (dst,))
        self._memo[(dst, maxlen)] = res
        return res


def ssum(signs):
    s = 0
    for x in signs:
        s = BS.add(s, x)
        if s is None:
            return None
    return s


def wsum(items):
    """Weighted prediction: (sign or None, ratio net/total)."""
    pos = sum(w for s, w in items if s == 1)
    neg_ = sum(w for s, w in items if s == -1)
    unk = sum(w for s, w in items if s is None)
    tot = pos + neg_ + unk
    if tot == 0:
        return 0, 1.0
    r = (pos - neg_) / tot
    return (1 if r >= DET else (-1 if r <= -DET else None)), r


def treks(g, x, y, avoid=()):
    """Treks between x and y: (sign, weight, edge ids), sides sharing only their top, avoiding nodes in `avoid`."""
    px, py = g.paths_into(x), g.paths_into(y)
    out = []
    for t in set(px) & set(py):
        if t in avoid:
            continue
        for sa, wa, ea, na in px[t]:
            if set(na) & set(avoid):
                continue
            for sb, wb, eb, nb in py[t]:
                if set(nb) & set(avoid) or (set(na) & set(nb)) - {t}:
                    continue
                if t == x and y in na or t == y and x in nb:
                    continue
                out.append((BS.mul(sa, sb), wa * wb, ea | eb))
                if len(out) > PATH_CAP * 10:
                    return out
    return out


def paths(g, src, dst):
    return [(s, w, e) for s, w, e, _ in g.paths_into(dst).get(src, [])]


def stat_items(g, key):
    typ, args, _ = STATS[key]
    if typ == "corr":
        return treks(g, args[0], args[1])
    if typ == "pcorr":
        return treks(g, args[0], args[1], avoid=args[2])
    if typ == "effect":
        return paths(g, args[0], args[1])
    return None


def base_sign(g, key, level):
    typ, args, _ = STATS[key]
    if typ == "mean":
        return sgn(level.get(args[0], "?")), 1.0, 0
    if typ == "meandiff":
        a = paths_from_any(g, args[0])
        b = paths_from_any(g, args[1])
        return None, 0.0, len(a) + len(b)
    it = stat_items(g, key)
    s = ssum(x[0] for x in it)
    ws, r = wsum([(x[0], x[1]) for x in it])
    return s, r, len(it)


def paths_from_any(g, dst):
    return [x for src, L in g.paths_into(dst).items() for x in L]


def removal_delta(g, key, removed, presses, level):
    """Predicted sign of the statistic's change when edges `removed` (ids) are deleted and `presses` {node: sign} act.
    Returns (pure sign, weighted sign, reason)."""
    typ, args, _ = STATS[key]
    R = set(removed)
    if typ in ("corr", "pcorr", "effect"):
        it = stat_items(g, key)
        hit = [(x[0], x[1]) for x in it if x[2] & R]
        pure = BS.neg(ssum(s for s, _ in hit)) if hit else 0
        wsg, _ = wsum(hit) if hit else (0, 1.0)
        wsg = BS.neg(wsg)
        reason = "paths" if hit else "none"
        if typ != "effect" and not hit:
            # dilution: a removed edge feeding x or y on no trek
            feeds = any(eid in R for v in args[:2] for src, L in g.paths_into(v).items() for (_, _, ee, _) in L
                        for eid in ee)
            if feeds:
                base = ssum(x[0] for x in it)
                pure, wsg, reason = base, base, "dilution"
        pressed = [n for n in presses if any(n in nn for v in args[:2] for L in g.paths_into(v).values()
                                            for (_, _, _, nn) in L)]
        if pressed:
            if typ == "effect":
                on_path = [n for n in pressed if any(n in nn for (_, _, _, nn) in g.paths_into(args[1]).get(args[0], []))]
                if on_path:
                    return None, None, "level shift on the contrast's path"
            else:
                return (pure if reason == "none" and False else None), None, "level shift read through a correlation"
        return pure, wsg, reason
    if typ in ("mean", "meandiff"):
        def dmean(x):
            terms = []
            P = g.paths_into(x)
            for e in g.edges:
                if e["id"] not in R:
                    continue
                lv = sgn(level.get(e["from"], "?"))
                contrib = BS.neg(BS.mul(e["sign"], lv))
                down = [(s, w) for s, w, ee, _ in P.get(e["to"], []) if e["id"] not in ee]
                if not down:
                    continue
                terms.append((BS.mul(contrib, ssum(s for s, _ in down)), weight(e) * max(w for _, w in down)))
            for n, ps in presses.items():
                down = [(s, w) for s, w, ee, _ in P.get(n, [])]
                if down:
                    terms.append((BS.mul(ps, ssum(s for s, _ in down)), max(w for _, w in down)))
            if not terms:
                return 0, 0, "none"
            return ssum(s for s, _ in terms), wsum(terms)[0], "paths"
        if typ == "mean":
            return dmean(args[0])
        a, b = dmean(args[0]), dmean(args[1])
        return BS.add(a[0], BS.neg(b[0])), BS.add(a[1], BS.neg(b[1])), "paths"
    return None, None, "type"


# ================================================================================================ ablations

def ablation_sets(edges_g, C):
    import consolidate as CO
    out = {}
    for tag, (what, ov) in CO.ABLATIONS.items():
        if tag == "base":
            continue
        sets = dict(kv.split("=") for kv in ov.split(",") if "=" in kv)
        names = set(sets)
        removed, presses, notes = set(), {}, []
        noop = all(nm in C and C[nm]["value"] == float(v) for nm, v in sets.items() if nm in C and
                   re.match(r"^-?[\d.]+$", v))
        if noop and names <= set(C):
            notes.append("every constant it sets already has that value at the defaults: a no-op")
        else:
            for e in edges_g:
                if names & set(e["gates"]):
                    if tag == "space_v7f" and not (e["from"] == "y" and e["to"] == "half"):
                        continue
                    removed.add(e["id"])
        if tag == "no_forgetting":
            presses["retain"] = 1
        if tag == "no_span":
            presses["notice"] = 1
        if tag == "no_rapid":
            presses["rapid"] = -1
        if tag in ("space_off", "space_v7f"):
            presses["half"] = None
            notes.append("the half-life's level under the replaced rule is not fixed by the code (? press)")
        out[tag] = {"what": what, "sets": sets, "removed": sorted(removed), "presses": presses, "notes": notes}
    return out


# ================================================================================================ d-separation

SLOT_LAG = {("quit", "volume")}


def unroll(edges_g):
    """Two-slice DAG: [(u@k, v@k')]. Same-step edges in each slice, lagged 0 -> 1, persistence for states and traits."""
    # a state or trait is the value at the start of a step: what a step writes into it is read in the next slice;
    # step quantities and readouts are computed inside the step from the slice's states
    def into_state(e):  # also: a quit stops the NEXT slot's attempt (school_day's slot loop)
        return N.get(e["to"], {}).get("kind") in ("state", "trait") or (e["from"], e["to"]) in SLOT_LAG
    same = [(e["from"], e["to"]) for e in edges_g if not into_state(e) and e["from"] != e["to"]]
    lag = [(e["from"], e["to"]) for e in edges_g if into_state(e) or e["from"] == e["to"]]
    # the same-step subgraph must be acyclic: find cycles, move the closing edge to lagged (reported)
    moved = []
    while True:
        cyc = find_cycle(same)
        if not cyc:
            break
        u, v = cyc[-1]
        same.remove((u, v))
        lag.append((u, v))
        moved.append({"edge": f"{u} -> {v}", "cycle": [a for a, _ in cyc]})
    nodes = {a for ab in same + lag for a in ab}
    D = []
    for k in (0, 1):
        D += [(f"{u}@{k}", f"{v}@{k}") for u, v in same]
    D += [(f"{u}@0", f"{v}@1") for u, v in lag]
    D += [(f"{n}@0", f"{n}@1") for n in nodes if N.get(n, {}).get("kind") in ("state", "trait")]
    # the states at slice 0 share the whole earlier history: a latent common cause of all of them (traits are drawn
    # independently at build, or through the gc_ nodes, and get none)
    D += [("__history__@0", f"{n}@0") for n in nodes if N.get(n, {}).get("kind") == "state"]
    # and the history was shaped by the traits (a trait's effect on a state takes several steps, beyond the window)
    D += [(f"{n}@0", "__history__@0") for n in nodes if N.get(n, {}).get("kind") == "trait"]
    return sorted(set(D)), moved


def find_cycle(pairs):
    adj = defaultdict(list)
    for u, v in pairs:
        adj[u].append(v)
    color, stack = {}, []

    def dfs(u):
        color[u] = 1
        stack.append(u)
        for v in adj[u]:
            if color.get(v) == 1:
                i = stack.index(v)
                cyc = stack[i:] + [v]
                return list(zip(cyc[:-1], cyc[1:]))
            if color.get(v) is None:
                r = dfs(v)
                if r:
                    return r
        stack.pop()
        color[u] = 2
        return None
    for u in sorted(adj):
        if color.get(u) is None:
            r = dfs(u)
            if r:
                return r
    return None


class DAG:
    def __init__(self, pairs, extra=()):
        self.par = defaultdict(set)
        self.ch = defaultdict(set)
        for u, v in pairs:
            self.par[v].add(u)
            self.ch[u].add(v)
        self.nodes = set(self.par) | set(self.ch) | set(extra)   # a node one graph lacks is isolated there

    def anc(self, S):
        out, st = set(S), list(S)
        while st:
            v = st.pop()
            for u in self.par.get(v, ()):
                if u not in out:
                    out.add(u)
                    st.append(u)
        return out

    def desc(self, S):
        out, st = set(S), list(S)
        while st:
            v = st.pop()
            for u in self.ch.get(v, ()):
                if u not in out:
                    out.add(u)
                    st.append(u)
        return out

    def dsep(self, X, Y, Z):
        A = self.anc(set(X) | set(Y) | set(Z))
        adj = defaultdict(set)
        for v in A:
            ps = [p for p in self.par.get(v, ()) if p in A]
            for p in ps:
                adj[p].add(v)
                adj[v].add(p)
            for a, b in combinations(ps, 2):
                adj[a].add(b)
                adj[b].add(a)
        Z = set(Z)
        seen, st = set(X), list(X)
        while st:
            v = st.pop()
            if v in Y:
                return False
            for u in adj[v]:
                if u not in seen and u not in Z:
                    seen.add(u)
                    st.append(u)
        return True


def trivial(x, y, z):
    """True for an implication that holds by construction: a randomised treatment, a trait given its own earlier copy,
    a difference readout given its two terms."""
    nx, ny = x.split("@")[0], y.split("@")[0]
    if N.get(nx, {}).get("kind") == "treatment" or N.get(ny, {}).get("kind") == "treatment":
        return True
    zs = {v.split("@")[0] for v in z}
    if any(N.get(v, {}).get("kind") == "trait" and v in zs for v in (nx, ny)):
        return True
    if "gain_test" in (nx, ny) and {"pre", "post"} <= zs:
        return True
    return False


def implications(D, observed, pairs=None, cap_z=12):
    """For each pair of observed slice-1 nodes: marginal independence, or a minimal separating set among observed
    nodes (greedy from the observed ancestors that are not descendants of either), or 'no separator'."""
    obs1 = sorted(n for n in observed if n.endswith("@1") and n in D.nodes)
    obs = set(n for n in observed if n in D.nodes)
    out = []
    todo = pairs if pairs is not None else list(combinations(obs1, 2))
    for x, y in todo:
        if x not in D.nodes or y not in D.nodes:
            continue
        if y in D.ch.get(x, ()) or x in D.ch.get(y, ()):
            out.append((x, y, None, "adjacent"))
            continue
        if D.dsep({x}, {y}, set()):
            out.append((x, y, (), "independent"))
            continue
        dx = D.desc({x}) | D.desc({y})
        Z = sorted((D.anc({x, y}) & obs) - dx - {x, y})
        if not Z or not D.dsep({x}, {y}, set(Z)):
            out.append((x, y, None, "no separator among read quantities"))
            continue
        Zs = list(Z)
        for z in list(Zs):
            trial = [q for q in Zs if q != z]
            if D.dsep({x}, {y}, set(trial)):
                Zs = trial
        out.append((x, y, tuple(Zs), "separated"))
    return out


# ================================================================================================ rivals

# id -> (encoding text, edits) ; edits: ("remove", from, to) | ("add", from, to, sign, mech, timing, coef) |
# ("resign", from, to, sign) | ("scale", from, to) | ("node", id, kind, read) ; graph: base / v8f / p3
RIVALS = {
    "coupling/directed": ("not resolvable", "the graph has one theta node per learner; direction among components is below its grain"),
    "coupling/signed": ("base", [("resign", "theta", "L", "?")], "theta -> L becomes mixed-sign (a negative block over confusable pairs)"),
    "coupling/conjunctive": ("not resolvable", "AND gates among components are below the one-theta grain"),
    "coupling/common-cause": ("base", [("remove", "theta", "L"), ("node", "g_rate", "trait", False),
                                        ("add", "g_rate", "lesson_gain", "+", "coupling", "same", None),
                                        ("add", "g_rate", "prac_gain", "+", "coupling", "same", None)],
                              "C_COUPLING 0 plus a learner rate factor on every lesson and practice gain"),
    "coupling/shared-opportunity": ("base", [("node", "cls_term", "trait", False),
                                             ("add", "cls_term", "lesson_gain", "+", "coupling", "same", None)],
                                    "a class-by-term multiplier on lesson gains (added to the current form)"),
    "coupling/overlap": ("not resolvable", "identical-elements transfer moves one component by another's training: below the one-theta grain"),
    "coupling/motivation": ("base", [("add", "accz", "value", "+", "coupling", "same", None)],
                            "MOT_X: success moves value directly (cross-domain spill summarised as accz -> value)"),
    "coupling/measurement-overlap": ("not resolvable", "test items sharing components across domains need one node per domain"),
    "memory-forgetting/power-no-floor": ("p3", [("remove", "fflo", "floor_e"), ("remove", "neff", "fflo")],
                                         "f = 0: the floor is theta0 only, exposure moves nothing; MEM_C rescales the clock edge"),
    "memory-forgetting/storage-retrieval": ("p3", [("node", "S", "state", False), ("add", "hist", "S", "+", "memory-forgetting", "same", None),
                                                   ("add", "peak_e", "S", "+", "memory-forgetting", "same", None),
                                                   ("add", "S", "relearn", "+", "memory-forgetting", "same", "SAV_K")],
                                            "storage S (past gains, never decays) multiplies the relearning gain while theta < peak; s = 0 at the exposure"),
    "memory-forgetting/interference": ("p3", [("node", "G", "trait", True), ("add", "G", "clock", "+", "memory-forgetting", "same", "INTF_W"),
                                              ("holds_mean", "clock")],
                                       "the clock advances by days x (1 + INTF_W x that day's new gain) / mean (the mean loss held fixed)"),
    "memory-forgetting/forgetting-trait": ("p3", [("node", "z_tr", "trait", False), ("add", "z_tr", "h", "+", "memory-forgetting", "same", "TR_SD")],
                                           "h x exp(TR_SD z): a stable per-learner forgetting rate"),
    "memory-forgetting/current": ("p3", [("remove", "E", "neff")], "the current form: both arms take SP_FAIL; exposure adds no floor"),
    "value-achievement/R0": ("identical", "status quo: the r(value, pre) miss is a target or harness question (no graph change)"),
    "value-achievement/R1": ("v8f", [("node", "f_slow", "state", False), ("remove", "f_bach", "value"), ("remove", "f_bach", "value_y2"),
                                     ("add", "f_bach", "f_slow", "+", "value-achievement", "lag", None),
                                     ("add", "f_slow", "value", "+", "value-achievement", "same", "V8F_CA"),
                                     ("add", "f_slow", "value_y2", "+", "value-achievement", "same", "V8F_CA")],
                             "value reads f_slow, an EMA of f_bach at half-life V8F_HA, instead of f_bach"),
    "value-achievement/R2": ("v8f", [("node", "f_base", "state", False), ("add", "f_bach", "f_base", "+", "value-achievement", "lag", None),
                                     ("add", "f_base", "value", "-", "value-achievement", "same", "V8F_CA"),
                                     ("add", "f_base", "value_y2", "-", "value-achievement", "same", "V8F_CA")],
                             "c_A z(f_bach - f_base): within-person change against a year-long baseline"),
    "value-achievement/R3": ("magnitude", "constant c_A, sigma falls with age: the same edges, a weight that changes with age"),
    "value-achievement/R4": ("not a graph change", "reliability: a harness reading of the same latent"),
    "spacing/v7f": ("base", [("remove", "y", "half")], "gap-only lengthening: the success term goes, the gap term stays"),
    "spacing/M1F": ("base", [("add", "hint", "half", "+", "spacing", "same", "EPS_F")], "a failure followed by the answer lengthens h"),
    "item-memory/multiscale": ("magnitude", "a cascade of traces: the same stab -> mem edge, a different kernel"),
    "item-memory/v7p5": ("magnitude", "a persistent recall state: the same edge"),
    "lesson-attachment/curriculum-ceiling": ("base", [("remove", "L", "lesson_gain")], "lesson headroom against the component's mean limit; prep dropped"),
    "lesson-attachment/rate-only": ("base", [("remove", "L", "lesson_gain"), ("remove", "A", "enc")], "only the learner rate carries prior level"),
    "chunking/relational-state": ("not resolvable", "the graph has no chunk node"),
    "chunking/no-chunks": ("not resolvable", "the graph has no chunk node"),
    "transfer-span/tap": ("not resolvable", "transfer-appropriate processing: a match between encoding and test context, below this grain"),
    "transfer-span/no-span": ("base", [("remove", "span", "notice"), ("remove", "span", "post"), ("remove", "span", "test_mc"),
                                       ("remove", "span", "test_cr")], "no transfer barrier"),
    "discrimination/spacing-only": ("base", [("remove", "confused", "discrim"), ("remove", "volume", "discrim"),
                                             ("remove", "T_interleave", "confused")], "interleaving pays only through spacing"),
    "discrimination/no-discrimination": ("base", [("remove", "sim", "confused"), ("remove", "discrim", "confused"),
                                                  ("remove", "discrim", "post"), ("remove", "discrim", "test_mc"),
                                                  ("remove", "discrim", "test_cr"), ("remove", "sim", "post"),
                                                  ("remove", "sim", "test_mc"), ("remove", "sim", "test_cr")], "no confusion"),
    "misconceptions/coherent-theory": ("not resolvable", "coherent naive theories differ from fragments across items of one learner: below this grain"),
    "misconceptions/no-misconceptions": ("base", [("remove", "prim", "fires"), ("remove", "fires", "miserr")], "no fragments"),
    "known-state/logistic-only": ("base", [("remove", "kn", "p"), ("remove", "theta", "post"), ("remove", "theta", "test_mc"),
                                           ("remove", "theta", "test_cr")], "no known state"),
    "known-state/bkt-slip": ("magnitude", "a slip per skill: the same edge, different constants"),
    "familiarity-recognition/single-process": ("base", [("remove", "fam", "fam_f"), ("add", "theta", "fam_f", "+", "familiarity-recognition", "same", None),
                                                        ("remove", "fam", "test_mc"), ("add", "theta", "test_mc", "+", "familiarity-recognition", "same", None)],
                                               "one strength for recall and recognition"),
    "familiarity-recognition/no-familiarity": ("base", [("remove", "fam_f", "p"), ("remove", "fam", "test_mc")], "no recognition route"),
    "option-elimination/misconception-only": ("base", [("remove", "pick", "miserr")], "the misconception alone sets the option"),
    "option-elimination/format": ("magnitude", "able learners re-solve: theta -> y on MC exists; a larger coefficient"),
    "goals-behaviour/value-common-cause": ("base", [("add", "value", "MAP", "+", "goals-behaviour", "lag", None),
                                                    ("add", "value", "WA", "-", "goals-behaviour", "lag", None)],
                                           "value drives goals as well as behaviours"),
    "goals-behaviour/no-goals": ("base", [("gate", "GOAL_SCALE")], "every GOAL_SCALE edge removed"),
    "goals-behaviour/no-goal-harvest-link": ("base", [("remove", "MAP", "harvest"), ("remove", "PAP", "harvest"), ("remove", "WA", "harvest")],
                                             "harvesting depends on harv_disp and the base rate only"),
    "help-seeking-gaming/hard-item-gaming": ("base", [("add", "eta", "gaming", "-", "help-seeking-gaming", "same", "GAME_HARD")],
                                             "GAME_HARD > 0: gaming on the least-known steps"),
    "help-seeking-gaming/help-avoidance": ("magnitude", "PAV -> ask (-) exists (HELP_PAV): a larger coefficient"),
    "attribution-persistence/mindset-mediator": ("identical", "mindset already acts only through attributions in the graph"),
    "attribution-persistence/error-run-quitting": ("base", [("remove", "last_ab", "quit")], "quitting set by error runs, not attributions"),
    "belonging-identity/standing-only": ("base", [("remove", "tsup", "app"), ("remove", "help_given", "app")], "belonging is class standing"),
    "belonging-identity/no-belonging": ("base", [("gate", "BS_TEACH"), ("gate", "BS_PEER"), ("gate", "BS_REC"), ("gate", "IDC"),
                                                 ("gate", "BEL_SKIP"), ("gate", "PROT_K")], "no belonging effects (the no_belonging ablation)"),
    "peer-help-networks/teacher-only": ("base", [("gate", "PEER_SHARE")], "help comes from the teacher"),
    "peer-help-networks/nominations": ("not a graph change", "a harness reading: ties as nominations"),
    "discussion-persuasion/confidence-only": ("not resolvable", "discussion is a harness treatment outside the step"),
    "discussion-persuasion/truth-wins": ("not resolvable", "discussion is a harness treatment outside the step"),
    "parental-help/selection": ("base", [("add", "yacc", "homework", "-", "parental-help", "lag", None)], "parents help children who struggle"),
    "parental-help/no-parents": ("base", [("gate", "PARENT_HELP")], "no parental help"),
    "task-class-rich-tasks/exposure": ("not live", "G_TASK is 0 at the defaults: no task-class edge is live"),
    "task-class-rich-tasks/no-task-class": ("not live", "G_TASK is 0 at the defaults: identical to the current form"),
    "summer-break/summer-use": ("not resolvable", "the summer is one decay call; SUMMER_USE is off"),
    "summer-break/measurement-artefact": ("not a graph change", "test dates and scaling"),
    "age-development/grade-not-puberty": ("not live", "adolescence (w.adol) is off in the main run"),
    "age-development/no-age-input": ("not live", "adolescence (w.adol) is off in the main run"),
    "self-concept-comparison/general factor plus noise (no comparison)": ("base", [], "the I/E far-comparison term has no node here (one domain): not separable at this grain"),
    "self-concept-comparison/feedback and reflected appraisal": ("base", [("remove", "accz", "beta"), ("add", "tsup", "beta", "+", "self-concept-comparison", "lag", None)],
                                                                 "self-concept follows teacher feedback, not own accuracy"),
    "self-concept-comparison/general self-concept anchor (top-down)": ("base", [("node", "gsc", "trait", False), ("add", "gsc", "beta", "+", "self-concept-comparison", "lag", None)],
                                                                       "a stable general self-concept pulls beta"),
    "self-concept-comparison/individual differences in comparison": ("magnitude", "per-learner weights: heterogeneity of the same edges"),
    "self-concept-comparison/learner-specific perceived similarity": ("magnitude", "per-learner weights: heterogeneity"),
    "self-concept-comparison/suppression artefact": ("not a graph change", "a regression artefact of the harness"),
    "self-concept-comparison/age-dependent comparison": ("magnitude", "the weight rises with age"),
    "effort-state/effort and attention as two states": ("base", [("node", "att", "state", False), ("add", "att", "eta", "+", "effort-state", "lag", None),
                                                                  ("add", "engage", "att", "+", "effort-state", "lag", None)],
                                                        "attention as a second state acting on the response"),
    "effort-state/task-level value (situated expectancy-value)": ("magnitude", "task-level heterogeneity of value"),
    "cognitive-load/relational complexity": ("magnitude", "load from the number of related variables: the same items -> nun edge"),
    "cognitive-load/extraneous load as task design": ("identical", "items -> nun already carries the task's extraneous elements"),
    "cognitive-load/context-dependent chunk retrieval": ("not resolvable", "the graph has no chunk node"),
    "response-and-within-task-learning/task-specific combination rule": ("not resolvable", "per-task conjunctivity is below this grain"),
    "response-and-within-task-learning/process model of an attempt (steps and repairs)": ("base", [("resign", "y", "prac_gain", "?")],
                                                                                           "a failure can teach more than a success"),
    "observation-measurement/two-parameter items (difficulty and discrimination)": ("magnitude", "item slopes: the same theta -> test edges"),
    "observation-measurement/many-facet rater model": ("not resolvable", "rated tasks are not in the graph"),
    "state-estimation/lower-dimensional sufficient state": ("not a graph change", "an estimator, not a mechanism of the world"),
    "state-estimation/within-task process observations": ("not a graph change", "an estimator"),
}


def apply_edits(edges_g, edits, gates_all=None):
    edges = [dict(e) for e in edges_g]
    nid = max([e["id"] for e in edges] + [0]) + 1
    holds = set()
    for ed in edits:
        op = ed[0]
        if op == "remove":
            edges = [e for e in edges if not (e["from"] == ed[1] and e["to"] == ed[2])]
        elif op == "gate":
            edges = [e for e in edges if ed[1] not in e["gates"]]
        elif op == "resign":
            for e in edges:
                if e["from"] == ed[1] and e["to"] == ed[2]:
                    e["sign"] = sgn(ed[3])
        elif op == "add":
            _, a, b, s, mech, timing, coef = ed[:7]
            edges.append({"id": nid, "from": a, "to": b, "sign": sgn(s), "mech": mech, "timing": timing, "gates": [],
                          "term": f"{b}<-{a} (rival)", "coef": coef, "magnitude": None, "coef_code": None,
                          "cfg": "edit", "basis": "edit"})
            nid += 1
        elif op == "node":
            N.setdefault(ed[1], {"kind": ed[2], "level": "+", "read": ed[3], "data": ed[3], "cfg": "edit", "note": "rival"})
        elif op == "holds_mean":
            holds.add(ed[1])
    return edges, holds


def changed_targets(edits):
    """Nodes whose inputs an edit changes (their distribution can change); an added out-edge leaves a node as it was."""
    return {ed[2] for ed in edits if ed[0] in ("remove", "add", "resign")}


def edited_nodes(edits):
    out = set()
    for ed in edits:
        if ed[0] in ("remove", "add", "resign"):
            out |= {ed[1], ed[2]}
        elif ed[0] == "node":
            out.add(ed[1])
    return out


def compare(edges_cur, edges_riv, edits, stats_keys, level, holds=()):
    """Implications near the edits, target signs, and the verdict."""
    Dc, _ = unroll(edges_cur)
    Dr, _ = unroll(edges_riv)
    allv = {f"{n}@{k}" for e in edges_cur + edges_riv for n in (e["from"], e["to"]) for k in (0, 1)}
    Dc, Dr = DAG(Dc, allv), DAG(Dr, allv)
    obs = {f"{n}@{k}" for n, a in N.items() if a["read"] for k in (0, 1)}
    near = edited_nodes(edits)
    # observed nodes within ZONE undirected hops of an edit, in either graph
    und = defaultdict(set)
    for e in edges_cur + edges_riv:
        und[e["from"]].add(e["to"])
        und[e["to"]].add(e["from"])
    zone, fr = set(near), set(near)
    for _ in range(ZONE):
        fr = {v for u in fr for v in und[u]} - zone
        zone |= fr
    zobs = sorted(n for n in zone if N.get(n, {}).get("read"))
    pairs = list(combinations([f"{n}@1" for n in zobs], 2))
    # lagged pairs: an observed quantity last step against one now, for the observed quantities nearest the edits
    z1 = {v for u in near for v in und[u]} | near
    pairs += [(f"{a}@0", f"{b}@1") for a in zobs for b in zobs if a != b and (a in z1 or b in z1)]
    ic = {(x, y): (z, s) for x, y, z, s in implications(Dc, obs, pairs)}
    ir = {(x, y): (z, s) for x, y, z, s in implications(Dr, obs, pairs)}
    diffs = []
    for k in sorted(set(ic) | set(ir)):
        zc, sc_ = ic.get(k, (None, "absent"))
        zr, sr = ir.get(k, (None, "absent"))
        # re-test each graph's separating set in the other
        for z, s, other, name in ((zc, sc_, Dr, "current"), (zr, sr, Dc, "rival")):
            if s in ("independent", "separated") and all(v in other.nodes for v in (k[0], k[1])):
                if not other.dsep({k[0]}, {k[1]}, set(z or ())):
                    diffs.append({"x": k[0], "y": k[1], "given": list(z or ()), "holds_in": name,
                                  "data_checkable": all(N.get(v.split("@")[0], {}).get("data") for v in (k[0], k[1], *(z or ())))})
            elif s in ("independent", "separated") and not all(v in other.nodes for v in (k[0], k[1])):
                pass
    gc, gr = G(edges_cur), G(edges_riv)
    sdiff = []
    for key in stats_keys:
        try:
            a = base_sign(gc, key, level)[0]
            b = base_sign(gr, key, level)[0]
        except KeyError:
            continue
        if a != b:
            sdiff.append({"target": key, "current": ssym(a), "rival": ssym(b)})
    same_paths = {}
    for key in stats_keys:
        typ, args, _ = STATS[key]
        if typ == "effect":
            pc = {tuple(sorted(e)) for _, _, e in paths(gc, args[0], args[1])}
            pr = {tuple(sorted(e)) for _, _, e in paths(gr, args[0], args[1])}
            nodes_on = {n for _, _, _, nn in gc.paths_into(args[1]).get(args[0], []) for n in nn}
            moderated = sorted(n for n in changed_targets(edits) if any(n in [x["from"] for x in gr.inn.get(v, [])]
                                                                          for v in nodes_on) and n not in nodes_on)
            same_paths[key] = {"same_path_set": pc == pr, "paths_current": len(pc), "paths_rival": len(pr),
                               "edited_moderators": moderated,
                               "moderator_mean_held": bool(moderated) and set(moderated) <= set(holds) | {
                                   v for m in moderated for v in [m] if any(x["from"] == m and x["to"] in holds for x in gr.edges)}}
    if diffs:
        verdict = "different testable implications"
    elif sdiff:
        verdict = "sign differs on a target"
    elif edits:
        verdict = "Markov-equivalent on the read quantities near the edits (magnitude only at most)"
    else:
        verdict = "identical"
    return {"verdict": verdict, "implications_differ": diffs[:40], "n_implication_diffs": len(diffs),
            "target_sign_diffs": sdiff, "contrast_paths": same_paths, "pairs_tested": len(pairs)}


# ================================================================================================ identifiability (code)

def monomials(node, mod):
    """Additive terms of an expression, each the set of module constants multiplied in it."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        return monomials(node.left, mod) + monomials(node.right, mod)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Mult, ast.Div)):
        A, B = monomials(node.left, mod), monomials(node.right, mod)
        out = list({a | b for a in A for b in B})
        return out[:400]
    if isinstance(node, ast.UnaryOp):
        return monomials(node.operand, mod)
    if isinstance(node, ast.Name) and node.id.isupper() and isinstance(getattr(mod, node.id, None), (int, float)) \
            and not isinstance(getattr(mod, node.id), bool):
        return [frozenset([node.id])]
    return [frozenset()]


def code_identifiability(R, world, C):
    occ = defaultdict(list)

    def visit(n):
        for x in ast.walk(n):
            if isinstance(x, (ast.BinOp, ast.UnaryOp)):
                pass
        for x in ast.walk(n):
            if isinstance(x, ast.expr) and not isinstance(getattr(x, "_parent", None), (ast.BinOp, ast.UnaryOp)):
                pass

    switches = set()
    for f in R.funcs.values():
        for n in ast.walk(f):
            if isinstance(n, (ast.If, ast.IfExp, ast.While)):
                switches |= {x.id for x in ast.walk(n.test) if isinstance(x, ast.Name) and x.id.isupper()}
    # maximal arithmetic expressions: an expr whose parent is not an arithmetic op
    for f in R.funcs.values():
        for parent in ast.walk(f):
            for ch in ast.iter_child_nodes(parent):
                if isinstance(ch, (ast.BinOp, ast.UnaryOp, ast.Name)) and not isinstance(parent, (ast.BinOp, ast.UnaryOp)):
                    for m in monomials(ch, world):
                        for k in m:
                            occ[k].append(m)
    keep = {k for k in occ if k in C and C[k]["role"] in ("fitted", "judgement", "sourced") and k not in switches}
    together, onesided = [], []
    for a, b in combinations(sorted(keep), 2):
        ma, mb = occ[a], occ[b]
        a_with_b = all(b in m for m in ma)
        b_with_a = all(a in m for m in mb)
        if a_with_b and b_with_a:
            together.append({"constants": [a, b], "terms": len(ma),
                             "roles": [C[a]["role"], C[b]["role"]]})
        elif a_with_b and len(ma) > 0:
            onesided.append({"constant": a, "only_with": b, "terms": len(ma), "other_alone_terms": sum(a not in m for m in mb)})
        elif b_with_a and len(mb) > 0:
            onesided.append({"constant": b, "only_with": a, "terms": len(mb), "other_alone_terms": sum(b not in m for m in ma)})
    return {"product_only": together, "only_given": onesided}


def graph_channels(g, keys, C):
    """Per constant: the equation terms carrying it on each statistic's paths/treks."""
    out = []
    ch = defaultdict(dict)
    cw = defaultdict(float)   # (constant, term) -> the largest weight of a trek carrying it
    for key in keys:
        it = stat_items(g, key)
        if it is None:
            continue
        for _, w, ee in it:
            for eid in ee:
                e = g_edge(g, eid)
                consts = set(re.findall(r"[A-Z][A-Z0-9_]+", e.get("coef") or "")) | set(e["gates"])
                for k in consts:
                    ch[k].setdefault(key, set()).add(e["term"])
                    cw[(k, e["term"])] = max(cw[(k, e["term"])], w)
    for k, per in sorted(ch.items()):
        ks = sorted(per)
        for a, b in combinations(ks, 2):
            terms = per[a] | per[b]
            top = max(cw[(k, t)] for t in terms)
            major = sorted(t for t in terms if cw[(k, t)] >= NEGLIGIBLE * top)
            out.append({"constant": k, "statistics": [a, b], "channels": sorted(terms),
                        "channel_weight": {t: cw[(k, t)] for t in sorted(terms)},
                        "single_channel": len(terms) == 1 and per[a] == per[b],
                        "single_non_negligible_channel": len(major) == 1, "non_negligible": major})
    return out


def g_edge(g, eid):
    for e in g.edges:
        if e["id"] == eid:
            return e
    raise KeyError(eid)


# ================================================================================================ validation

def observed_cells(held):
    disc = json.loads((HERE / "out" / "discrimination.json").read_text())["z"]
    cells = []
    for k, z in disc.items():
        abl, key = k.split("|", 1)
        if key in held and key in STATS:
            cells.append({"ablation": abl, "target": key, "z": z,
                          "observed": (1 if z >= Z_MOVED else (-1 if z <= -Z_MOVED else 0))})
    return cells


FAN_ARMS = {  # arm: edges whose learner link the arm neutralises (fan_ablation.py docstring)
    "rate": [("b", "rate"), ("value", "rate"), ("engage", "rate")],
    "prep": [("L", "lesson_gain", "lesson prep")],
    "anchor": [("A", "enc")],
    "anchorhalf": [("A", "enc"), ("A", "half")],
    "limit": [("theta", "L")],
    "intrinsic": [],
    "curric": [("L", "lesson_gain", "lesson prep"), ("L", "lesson_gain", "lesson headroom")],
    "curric+rate": [("L", "lesson_gain", "lesson prep"), ("L", "lesson_gain", "lesson headroom"), ("b", "rate"),
                    ("value", "rate"), ("engage", "rate")],
}
FAN_ARMS["all"] = FAN_ARMS["rate"] + FAN_ARMS["prep"] + FAN_ARMS["anchor"] + FAN_ARMS["limit"]


def fan_cells(edges_g):
    base = json.loads((HERE / "out" / "fan-ablation-base-seed0.json").read_text())["P8_pre_gain_reg"]
    out = []
    for arm, spec in FAN_ARMS.items():
        p = HERE / "out" / f"fan-ablation-{arm}-seed0.json"
        if not p.exists():
            continue
        v = json.loads(p.read_text())["P8_pre_gain_reg"]
        ids = [e["id"] for e in edges_g for s in spec if e["from"] == s[0] and e["to"] == s[1]
               and (len(s) < 3 or e["term"] == s[2])]
        d = v - base
        out.append({"arm": arm, "removed": ids, "delta": d,
                    "observed": 1 if d >= FAN_MOVED else (-1 if d <= -FAN_MOVED else 0),
                    "note": "R_INTRINSIC theta (1 - theta/L) is not an edge of the graph (it is .002 a day)" if arm == "intrinsic" else ""})
    return out


def classify_failure(g, key, removed, presses, pred, obs):
    typ, args, _ = STATS[key]
    it = stat_items(g, key) or []
    hit = [x for x in it if x[2] & set(removed)]
    thr = any(N.get(v, {}).get("kind") == "step" and v in ("fires", "guess", "rapid", "pick", "careless", "gaming",
                                                          "harvest", "protest", "quit", "skip")
              for x in hit for eid in x[2] for v in (g_edge(g, eid)["to"],))
    if pred == 0:
        # does the ablation reach a moderator: a node feeding the statistic's paths from outside them?
        on = {g_edge(g, eid)["to"] for x in it for eid in x[2]} | {g_edge(g, eid)["from"] for x in it for eid in x[2]}
        reach, st = set(presses), [g_edge(g, eid)["to"] for eid in removed] + list(presses)
        while st:
            v = st.pop()
            for e in g.out.get(v, []):
                if e["to"] not in reach:
                    reach.add(e["to"])
                    st.append(e["to"])
        reach |= {g_edge(g, eid)["to"] for eid in removed}
        mod = sorted(v for v in reach if v not in on and any(e["to"] in on for e in g.out.get(v, [])))
        if mod:
            return ("operating point: no path through the ablated edges, but the ablation moves a moderator of the "
                    f"statistic's paths ({', '.join(mod[:4])}); the sign algebra does not carry level changes through "
                    "products")
        return "graph error: no path or trek through the ablated edges, and no moderator reached (a missing edge)"
    if presses:
        return "level shift"
    if any(g_edge(g, eid)["basis"] == "hand" for x in hit for eid in x[2]):
        hb = "; a hand-signed edge on the paths"
    else:
        hb = ""
    if thr:
        return "threshold (a gate between the ablation and the statistic)" + hb
    return "heterogeneity or magnitude: paths of both signs, the observed one dominates" + hb if pred is None else \
        "graph error or heterogeneity: a determinate path sign contradicted" + hb


# ================================================================================================ main analysis

def analyse(want_step1=True):
    import time
    import world
    global T0
    T0 = time.time()
    R = BS.Reader(world)
    C = constants_table(world)
    edges_all = resolve_edges(R, world, C)
    held = {e["key"]: e for e in __import__("targets_files").load(HERE)["entries"]}
    held_out = {k for k, e in held.items() if e["role"] == "held-out"}
    X = {"generated_by": "balsa.py --export", "date": "2026-11-04", "rig": "0 (balsa prototype, PLAYBOOK 5d)"}
    if want_step1:
        X["step1_routes"] = step1(R)
    X["quantity_graph"] = {
        "nodes": N, "edges": [{k: v for k, v in e.items() if k not in ("steps",)} | {
            "statements": [f"{s[0]}: {s[1][:60]} | d/d {s[2]}" for s in e["steps"]]} for e in edges_all],
        "summary": {"nodes": len(N), "edges": len(edges_all),
                    "basis": dict(Counter(e["basis"] for e in edges_all)),
                    "by_sign": dict(Counter(ssym(e["sign"]) for e in edges_all)),
                    "code_vs_hand_disagree": [f"{e['from']} -> {e['to']}" for e in edges_all
                                              if e["basis"] == "code (hand disagrees)"],
                    "fragment_errors": [x for e in edges_all for x in e["errors"]]}}
    level = {n: a["level"] for n, a in N.items()}
    gb = graph(edges_all, "base")
    G_base = G(gb)
    # ---- step 2: base signs, feasibility, per ablation and per mechanism
    abl = ablation_sets(gb, C)
    mechs = [m["id"] for m in load_yaml(HERE / "mechanisms.yaml")["mechanisms"]]
    s2 = {}
    for key, (typ, args, note) in STATS.items():
        cfg = CFG_OF.get(key, "base")
        g = G_base if cfg == "base" else G(graph(edges_all, cfg))
        bs, r, n = base_sign(g, key, level)
        band = held[key]["band"] if key in held else None
        feas = None
        if band is not None and bs is not None:
            lo, hi = band
            if bs == 0:
                feas = lo <= 0 <= hi
            elif bs == 1:
                feas = hi > 0
            else:
                feas = lo < 0
        row = {"type": typ, "args": [list(a) if isinstance(a, tuple) else a for a in args], "note": note, "config": cfg,
               "role": held.get(key, {}).get("role"), "band": band, "base_sign": ssym(bs), "weighted_ratio": r,
               "n_paths_or_treks": n, "sign_feasible": feas, "by_ablation": {}, "by_mechanism": {}}
        if cfg == "base":
            for tag, A in abl.items():
                p, w, why = removal_delta(g, key, A["removed"], {k: v for k, v in A["presses"].items()}, level)
                row["by_ablation"][tag] = {"pure": ssym(p), "weighted": ssym(w), "via": why}
            for m in mechs:
                ids = [e["id"] for e in g.edges if e["mech"] == m]
                if ids:
                    p, w, why = removal_delta(g, key, ids, {}, level)
                    row["by_mechanism"][m] = {"pure": ssym(p), "weighted": ssym(w), "via": why}
        s2[key] = row
    X["step2_signs"] = {"targets": s2, "not_represented": NOT_REPRESENTED,
                        "held_out_represented": sorted(k for k in held_out if k in STATS),
                        "held_out_not_represented": sorted(k for k in held_out if k not in STATS),
                        "impossible_signs": sorted(k for k, v in s2.items() if v["sign_feasible"] is False),
                        "ablations": abl}
    # ---- step 3: implications on the two-slice base graph
    print('[balsa]', '# ---- step 3: implications', round(__import__('time').time() - T0, 1), file=sys.stderr, flush=True)
    D, moved = unroll(gb)
    Dg = DAG(D)
    obs = {f"{n}@{k}" for n, a in N.items() if a["read"] and a["cfg"] == "base" for k in (0, 1)}
    imp = implications(Dg, obs)
    X["step3_implications"] = {
        "same_step_cycles_moved_to_lagged": moved,
        "pairs": len(imp), "by_status": dict(Counter(s for *_, s in imp)),
        "separated": [{"x": x, "y": y, "given": list(z), "data_checkable": all(N[v.split("@")[0]]["data"] for v in (x, y, *z)),
                       "trivial": trivial(x, y, z)}
                      for x, y, z, s in imp if s in ("separated", "independent")]}
    # ---- step 4: rivals
    print('[balsa]', '# ---- step 4: rivals', round(__import__('time').time() - T0, 1), file=sys.stderr, flush=True)
    riv = {}
    stat_base = [k for k in STATS if CFG_OF.get(k, "base") == "base"]
    for rid, spec in RIVALS.items():
        kind = spec[0]
        if kind in ("base", "v8f", "p3"):
            print('[balsa] rival', rid, round(time.time() - T0, 1), file=sys.stderr, flush=True)
            cur = graph(edges_all, kind)
            if kind == "p3" and not rid.endswith("current"):
                pass
            edits = spec[1]
            rv, holds = apply_edits(cur, edits)
            keys = [k for k in STATS if CFG_OF.get(k, "base") == kind]
            res = compare(cur, rv, edits, keys, level, holds)
            res["encoding"] = spec[2]
            res["graph"] = kind
            riv[rid] = res
        else:
            riv[rid] = {"verdict": kind, "encoding": spec[1]}
    # P3: each rival against the trio, on the first-return contrast
    p3 = graph(edges_all, "p3")
    gtrio = G(p3)
    p3rows = {}
    for rid in [r for r in RIVALS if RIVALS[r][0] == "p3"]:
        rv, holds = apply_edits(p3, RIVALS[rid][1])
        gr = G(rv)
        pt = {tuple(sorted(e)) for _, _, e in paths(gtrio, "E", "p_first")}
        pr = {tuple(sorted(e)) for _, _, e in paths(gr, "E", "p_first")}
        on = {n for _, _, _, nn in gtrio.paths_into("p_first").get("E", []) for n in nn}
        edited = changed_targets(RIVALS[rid][1])
        mods = sorted({x["from"] for v in on for x in gr.inn.get(v, []) if x["from"] not in on} & edited
                      | {x["from"] for v in on for x in gr.inn.get(v, []) if x["from"] not in on and
                         x["from"] not in {y["from"] for y in gtrio.inn.get(v, [])}})
        held_mean = bool(mods) and all(any(x["to"] in holds for x in gr.out.get(m, [])) or m in holds for m in mods)
        if pt == pr and not mods:
            v = "indistinguishable on first-return retention (identical paths from exposure; the rival's edit lies off them)"
        elif pt == pr and held_mean:
            v = "indistinguishable on first-return retention (identical paths; its moderator's mean is held fixed, so no magnitude difference at the mean)"
        elif pt == pr:
            v = "same paths from exposure; differs in magnitude only, through a moderator"
        elif not pr:
            v = "differs: no path from exposure to first-return accuracy (the contrast is 0)"
        else:
            v = "differs: different paths"
        p2 = {tuple(sorted(e)) for _, _, e in paths(gtrio, "E", "p_second")} != \
             {tuple(sorted(e)) for _, _, e in paths(gr, "E", "p_second")}
        p3rows[rid] = {"first_return": v, "paths_trio": len(pt), "paths_rival": len(pr), "moderators_edited": mods,
                       "second_return_paths_differ": p2,
                       "other_implications": riv[rid]["verdict"], "implication_diffs": riv[rid]["implications_differ"][:6]}
    # pairs among the rivals on P3
    names = list(p3rows)
    eq = []
    for a, b in combinations(names, 2):
        if p3rows[a]["first_return"].startswith("indistinguishable") and p3rows[b]["first_return"].startswith("indistinguishable"):
            eq.append([a, b])
    X["step4_rivals"] = {"rivals": riv, "p3_first_return": p3rows,
                         "p3_indistinguishable_pairs": eq,
                         "markov_equivalent_on_tested_family": sorted(r for r, v in riv.items() if v["verdict"].startswith("Markov")),
                         "summary": dict(Counter(v["verdict"].split(" (")[0] for v in riv.values()))}
    # ---- step 5: bounds
    print('[balsa]', '# ---- step 5: bounds', round(__import__('time').time() - T0, 1), file=sys.stderr, flush=True)
    b5 = {}
    for key, row in s2.items():
        band = row["band"]
        cfg = CFG_OF.get(key, "base")
        g = G_base if cfg == "base" else G(graph(edges_all, cfg))
        it = stat_items(g, key)
        bound = None
        if it is not None and STATS[key][0] in ("corr", "pcorr"):
            tot = 0.0
            for s, w, ee in it:
                prod = 1.0
                for eid in ee:
                    e = g_edge(g, eid)
                    m = e.get("magnitude")
                    std = e["cfg"] == "v8f" and e["term"].startswith(("value:", "T:"))   # weights on z-scored parts
                    prod *= min(1.0, max(abs(m["range"][0]), abs(m["range"][1]))) if (std and m and m.get("range")) else 1.0
                tot += prod
            bound = min(1.0, tot)
        ceiling = 0.894 if key == "V8E_r_value_pre" else None
        unreach = None
        if band is not None:
            lo, hi = band
            bs = sgn(row["base_sign"])
            if bs == 0 and not (lo <= 0 <= hi):
                unreach = "structural zero; the band excludes 0"
            elif bs == 1 and hi <= 0 or bs == -1 and lo >= 0:
                unreach = "the band's sign is opposite the graph's determinate sign"
            elif bound is not None and min(abs(lo), abs(hi)) > bound and (lo > 0 or hi < 0):
                unreach = f"path-product bound {bound:.3f} below the band"
            elif ceiling and lo > ceiling:
                unreach = "above the readout-reliability ceiling"
        b5[key] = {"band": band, "path_product_bound": bound, "reliability_ceiling": ceiling, "unreachable": unreach}
    X["step5_bounds"] = {"targets": b5, "unreachable": sorted(k for k, v in b5.items() if v["unreachable"])}
    # ---- step 6: identifiability
    print('[balsa]', '# ---- step 6: identifiability', round(__import__('time').time() - T0, 1), file=sys.stderr, flush=True)
    ci = code_identifiability(R, world, C)
    gv = G(graph(edges_all, "v8f"))
    chan_v = graph_channels(gv, ["V8E_r_value_pre", "V8E_ach_to_value"], C)
    chan_b = graph_channels(G_base, [k for k in stat_base if STATS[k][0] in ("corr", "pcorr", "effect")], C)
    X["step6_identifiability"] = {"code": ci, "channels_v8f": chan_v,
                                  "single_channel_pairs_base": [c for c in chan_b if c["single_channel"]][:200],
                                  "n_single_channel_pairs_base": sum(c["single_channel"] for c in chan_b)}
    # ---- acceptance test
    print('[balsa]', '# ---- acceptance test', round(__import__('time').time() - T0, 1), file=sys.stderr, flush=True)
    X["validation"] = validate(G_base, gb, abl, held_out, level, p3rows, chan_v)
    return X


def validate(g, gb, abl, held_out, level, p3rows, chan_v):
    cells = observed_cells(held_out)
    rows = []
    for c in cells:
        A = abl.get(c["ablation"])
        if A is None:
            continue
        p, w, why = removal_delta(g, c["target"], A["removed"], A["presses"], level)
        c2 = dict(c, predicted=ssym(p), weighted=ssym(w), via=why, source="discrimination.json")
        if c["observed"] != 0 and p in (1, -1) and p != c["observed"] or (p == 0 and c["observed"] != 0):
            c2["failure"] = classify_failure(g, c["target"], A["removed"], A["presses"], p, c["observed"])
        rows.append(c2)
    for f in fan_cells(gb):
        p, w, why = removal_delta(g, "P8_pre_gain", f["removed"], {}, level)
        r = {"ablation": "fan:" + f["arm"], "target": "P8_pre_gain", "z": None, "delta": f["delta"],
             "observed": f["observed"], "predicted": ssym(p), "weighted": ssym(w), "via": why, "source": "fan-ablation"}
        if f["observed"] != 0 and p in (1, -1) and p != f["observed"] or (p == 0 and f["observed"] != 0):
            r["failure"] = classify_failure(g, "P8_pre_gain", f["removed"], {}, p, f["observed"]) + (
                "; " + f["note"] if f["note"] else "")
        rows.append(r)

    def rate(key):
        dec = [r for r in rows if r["observed"] != 0 and r[key] in ("+", "-")]
        agree = [r for r in dec if (r[key] == "+") == (r["observed"] == 1)]
        return len(agree), len(dec)
    a_ag, a_n = rate("predicted")
    w_ag, w_n = rate("weighted")
    zero = [r for r in rows if r["predicted"] == "0"]
    zero_moved = [r for r in zero if r["observed"] != 0]
    moved = [r for r in rows if r["observed"] != 0]
    a1 = {"agree": a_ag, "decided": a_n, "rate": a_ag / a_n if a_n else None,
          "pass": bool(a_n >= 15 and a_ag / a_n >= 0.75)}
    a2 = {"predicted_zero": len(zero), "moved": len(zero_moved),
          "rate": len(zero_moved) / len(zero) if zero else None,
          "pass": bool(zero and len(zero_moved) / len(zero) <= 0.20),
          "misses": [f"{r['ablation']} -> {r['target']} (z {r['z']:+.1f})" if r["z"] is not None else
                     f"{r['ablation']} -> {r['target']} (delta {r['delta']:+.3f})" for r in zero_moved]}
    a3 = {"moved": len(moved), "with_determinate_prediction": sum(r["predicted"] in ("+", "-") for r in moved)}
    # (b)
    sr = p3rows.get("memory-forgetting/storage-retrieval", {}).get("first_return", "")
    it = p3rows.get("memory-forgetting/interference", {}).get("first_return", "")
    pn = p3rows.get("memory-forgetting/power-no-floor", {}).get("first_return", "")
    b = {"storage_retrieval": sr, "interference": it, "power_no_floor": pn,
         "pass": sr.startswith("indistinguishable") and it.startswith("indistinguishable") and not pn.startswith("indistinguishable")}
    # (c)
    ca = [c for c in chan_v if c["constant"] == "V8F_CA" and set(c["statistics"]) == {"V8E_r_value_pre", "V8E_ach_to_value"}]
    wt = [c for c in chan_v if c["constant"] == "V8F_WT" and set(c["statistics"]) == {"V8E_r_value_pre", "V8E_ach_to_value"}]
    c = {"V8F_CA": ca, "V8F_WT": wt,
         "pass": bool(ca and ca[0]["single_channel"] and ca[0]["channels"] == ["value: c_A z(f_bach)"]
                      and not (wt and wt[0]["single_channel"])),
         "pass_ignoring_negligible_channels": bool(ca and ca[0]["non_negligible"] == ["value: c_A z(f_bach)"]
                                                   and not (wt and wt[0]["single_non_negligible_channel"])),
         "note": "the literal rule (section 0) counts every channel; the second reading drops channels whose largest "
                 "trek weight is under 1% of the largest (added after the first run, reported beside the rule, never "
                 "in place of it)"}
    un = [r for r in rows if r["observed"] == 0 and r["predicted"] in ("+", "-") and r.get("z")]
    und = {"n": len(un), "z_direction_agrees": sum((r["z"] > 0) == (r["predicted"] == "+") for r in un),
           "via_dilution": sum(r["via"] == "dilution" for r in un)}
    return {"cells": rows, "unmoved_determinate": und, "a1_sign_agreement": a1, "a1_weighted_secondary": {"agree": w_ag, "decided": w_n,
                                                                             "rate": w_ag / w_n if w_n else None},
            "a2_structural_zeros": a2, "a3_coverage": a3, "b_p3": b, "c_value_coupling": c,
            "failures": [r for r in rows if "failure" in r]}


# ================================================================================================ screen

def screen(path):
    import world
    cand = load_yaml(path)
    R = BS.Reader(world)
    C = constants_table(world)
    edges_all = resolve_edges(R, world, C)
    level = {n: a["level"] for n, a in N.items()}
    held = {e["key"]: e for e in __import__("targets_files").load(HERE)["entries"]}
    cfg = cand.get("graph", "base")
    cur = graph(edges_all, cfg)
    edits = [tuple(x) if isinstance(x, list) else tuple(x[k] for k in ("op", "from", "to", "sign", "mech", "timing", "coef")
                                                         if k in x) for x in cand["edits"]]
    edits = [normalise_edit(x) for x in cand["edits"]]
    new, holds = apply_edits(cur, edits)
    keys = [k for k in STATS if CFG_OF.get(k, "base") == cfg]
    gc, gn = G(cur), G(new)
    rep = {"candidate": cand.get("id"), "describes": cand.get("describes"), "graph": cfg, "targets": {},
           "current_means": {"base": "world.py at its defaults", "v8f": "the V8F value block",
                             "p3": "the memory trio's design (the p3 graph as encoded)"}[cfg]}
    for k in keys:
        a, b = base_sign(gc, k, level)[0], base_sign(gn, k, level)[0]
        band = held[k]["band"] if k in held else None
        role = held.get(k, {}).get("role")

        def feas(s):
            if band is None or s is None:
                return None
            lo, hi = band
            return (lo <= 0 <= hi) if s == 0 else (hi > 0 if s == 1 else lo < 0)
        rep["targets"][k] = {"role": role, "band": band, "current": ssym(a), "candidate": ssym(b),
                             "feasible_current": feas(a), "feasible_candidate": feas(b),
                             "reachable": None if feas(b) is None else feas(b)}
    against = {"current": compare(cur, new, edits, keys, level, holds)}
    for rv in cand.get("against", []):
        if rv == "current":
            continue
        spec = RIVALS.get(rv)
        if not spec or spec[0] != cfg:
            against[rv] = {"verdict": "not encoded on this graph"}
            continue
        rg, rh = apply_edits(cur, spec[1])
        against[rv] = compare(rg, new, edits + list(spec[1]), keys, level, holds | rh)   # near either side's edits
    # contrast statistics: path sets
    contrast = {}
    for k in keys:
        if STATS[k][0] == "effect":
            src, dst = STATS[k][1]
            contrast[k] = {}
            for name, gg in [("current", gc)] + [(rv, G(apply_edits(cur, RIVALS[rv][1])[0])) for rv in cand.get("against", [])
                                                if rv in RIVALS and RIVALS[rv][0] == cfg]:
                pa = {tuple(sorted(e)) for _, _, e in paths(gg, src, dst)}
                pb = {tuple(sorted(e)) for _, _, e in paths(gn, src, dst)}
                on = {n for _, _, _, nn in gg.paths_into(dst).get(src, []) for n in nn}
                mods = sorted({x["from"] for v in on for x in gn.inn.get(v, []) if x["from"] not in on} -
                              {x["from"] for v in on for x in gg.inn.get(v, []) if x["from"] not in on})
                contrast[k][name] = "identical paths" + (f"; moderated by new {mods}" if mods else "") if pa == pb else \
                    f"different paths ({len(pa)} vs {len(pb)})"
    # unidentifiable constants the candidate brings: an added edge whose coefficient is a product of constants,
    # or a constant on an edge every path of which also carries another constant
    unid = []
    for ed in edits:
        if ed[0] == "add" and ed[6]:
            names = re.findall(r"[A-Z][A-Z0-9_]+", ed[6])
            if len(names) > 1:
                unid.append({"constants": names, "why": "they enter only as a product on one edge"})
            elif names:
                gn_ = G(new)
                cut = [e for e in gn_.edges if e["from"] == ed[1] and e["to"] == ed[2]]
                upstream = [x for x in gn_.inn.get(ed[1], []) if x.get("coef")]
                if len(gn_.inn.get(ed[1], [])) == 1 and upstream:
                    unid.append({"constants": names + re.findall(r"[A-Z][A-Z0-9_]+", upstream[0]["coef"]),
                                 "why": "the new edge's only input carries another constant: only the product moves anything"})
    rep["against"] = against
    rep["contrast_paths"] = contrast
    rep["unidentifiable"] = unid
    lost = [k for k, v in rep["targets"].items() if v["role"] == "held-out" and v["feasible_current"] and v["feasible_candidate"] is False]
    distinguishable = {n: (a["verdict"].startswith("different") or a["verdict"].startswith("sign")) for n, a in against.items()
                       if "verdict" in a and a["verdict"] != "not encoded on this graph"}
    # magnitude-only separation: a contrast whose paths are the same but whose moderators the candidate changes
    mag = {n: sorted(k for k, cp in (a.get("contrast_paths") or {}).items()
                     if cp["same_path_set"] and cp["edited_moderators"] and not cp["moderator_mean_held"])
           for n, a in against.items() if "verdict" in a}
    sep = [n for n, v in distinguishable.items() if v]
    same = [n for n, v in distinguishable.items() if not v]
    if lost:
        verdict = f"RETIRE: held-out targets become impossible under the candidate: {', '.join(lost)}"
    elif distinguishable.get("current"):
        verdict = "PASS (go to rig 1): its implications or target signs differ from the current form" + (
            f"; also separable from {', '.join(x for x in sep if x != 'current')}" if len(sep) > 1 else "") + (
            f"; equivalent in sign and implications to {', '.join(same)}" if same else "")
    elif mag.get("current"):
        verdict = ("PASS (go to rig 1), magnitude only: equivalent to the current form in sign and in every implication "
                   f"the rig reads; only the size of {', '.join(mag['current'])} can separate it. Never take it to data "
                   "on any other statistic as if that could separate it" + (
                       f"; separable from {', '.join(x for x in sep)}" if sep else ""))
    else:
        verdict = ("RETIRE: observationally equivalent to the current form on every implication, sign and contrast the "
                   "rig reads" + (f" (separable only from {', '.join(sep)})" if sep else ""))
    rep["verdict"] = verdict
    return rep


def normalise_edit(x):
    if isinstance(x, (list, tuple)):
        return tuple(x)
    op = x["op"]
    if op == "add":
        return ("add", x["from"], x["to"], x.get("sign", "?"), x.get("mech", "candidate"), x.get("timing", "same"),
                x.get("coef"))
    if op == "remove":
        return ("remove", x["from"], x["to"])
    if op == "resign":
        return ("resign", x["from"], x["to"], x["sign"])
    if op == "node":
        return ("node", x["id"], x.get("kind", "state"), bool(x.get("observed", False)))
    if op == "gate":
        return ("gate", x["constant"])
    if op == "holds_mean":
        return ("holds_mean", x["node"])
    if op == "scale":
        return ("scale", x["from"], x["to"])
    raise ValueError(op)


# ================================================================================================ report

RUN_HISTORY = [  # the acceptance test on each run of 4 Nov; every change between runs is an encoding bug the run exposed
    ("run 1", "a1 5/8 (.62), a2 12/226 moved, b FAIL, c FAIL",
     "b: an added out-edge (peak -> S) was counted as changing a moderator; c: in the V8F block end-of-year value fed "
     "the year-1 reverse path and the start-of-year test's effort (time-incoherent edges)"),
    ("run 2", "a1 5/8 (.62), a2 12/226 moved, b PASS, c FAIL as written (PASS ignoring a channel of weight 1e-4)",
     "fan arms prep and curric predicted +, observed -: one theta node made the rich-get-richer trek (theta -> L -> "
     "lesson gain -> theta -> post) revisit theta, so only time-incoherent treks (end-of-run value read by the "
     "start-of-year test) were left; theta_post (the year-end level the tests read) and value_at_pre added. The "
     "path-product bound treated per-event constants (AB_BETA per failure) as standardised weights, which flagged "
     "AT3_beta unreachable; bounds now use only the V8F block's weights on z-scored parts."),
    ("run 3", "a1 10/10 (n < 15: FAIL), a2 11/221, b PASS, c FAIL as written (PASS ignoring a channel under 1%)",
     "the implication list said the four goal orientations are marginally independent; build() draws them correlated "
     "(GOAL_CORR) and draws value0 = beta0, theta0 from k_tilde and h, parental help from h: those shared initial "
     "draws are now nodes"),
    ("run 4", "as run 3", "the two-slice window treated the slice-0 states as independent (e.g. MAP _||_ bel), though they "
     "share the whole earlier history; a latent history node now feeds every slice-0 state"),
    ("run 5", "as run 3", "the history node had no parents, so a trait whose effect on a state takes several steps "
     "(mindset -> attributions -> ... -> MAP) read as independent of it; the traits now feed the history"),
]


def fmt_cell(r):
    o = {1: "+", -1: "-", 0: "0"}[r["observed"]]
    z = f"z {r['z']:+.1f}" if r.get("z") is not None else f"delta {r['delta']:+.3f}"
    return f"| {r['ablation']} | {r['target']} | {z} | {o} | {r['predicted']} | {r['weighted']} | {r.get('failure', '')} |"


def md(X):
    V = X["validation"]
    L = []
    a1, a2, a3 = V["a1_sign_agreement"], V["a2_structural_zeros"], V["a3_coverage"]
    ok = lambda b: "PASS" if b else "FAIL"
    L += ["## 1. Acceptance test: results (rule in section 0)", ""]
    L += [f"- **a1 sign agreement: {ok(a1['pass'])}.** {a1['agree']} of {a1['decided']} moved cells with a determinate "
          f"prediction agree ({(a1['rate'] or 0):.2f}; rule >= .75 on >= 15). Weighted predictions (secondary): "
          f"{V['a1_weighted_secondary']['agree']} of {V['a1_weighted_secondary']['decided']}.",
          f"- **a2 structural zeros: {ok(a2['pass'])}.** {a2['moved']} of {a2['predicted_zero']} cells predicted 0 moved "
          f"({(a2['rate'] or 0):.2f}; rule <= .20). Missing edges: " + ("; ".join(a2["misses"][:30]) or "none") + ".",
          f"- **a3 coverage:** {a3['with_determinate_prediction']} of {a3['moved']} moved cells got a determinate prediction.",
          f"- **(b) P3: {ok(V['b_p3']['pass'])}.** storage-retrieval: {V['b_p3']['storage_retrieval']}; interference: "
          f"{V['b_p3']['interference']}; power-no-floor (negative control): {V['b_p3']['power_no_floor']}.",
          f"- **(c) c_A: {ok(V['c_value_coupling']['pass'])}.** V8F_CA channels to (r_value_pre, ach_to_value): "
          f"{V['c_value_coupling']['V8F_CA'][0]['channels'] if V['c_value_coupling']['V8F_CA'] else 'none'}; "
          f"V8F_WT (negative control): {V['c_value_coupling']['V8F_WT'][0]['channels'] if V['c_value_coupling']['V8F_WT'] else 'none'}.",
          ""]
    L += ["Runs (the rule in section 0 never changed; the graph's encoding did, each time for a bug the run exposed):", ""]
    for name, res, fix in RUN_HISTORY:
        L.append(f"- {name}: {res}. Fixed after it: {fix}.")
    L += [f"- run 6 (this file): a1 {a1['agree']}/{a1['decided']}, a2 {a2['moved']}/{a2['predicted_zero']}, b "
          f"{ok(V['b_p3']['pass'])}, c {ok(V['c_value_coupling']['pass'])} as written, "
          f"{ok(V['c_value_coupling']['pass_ignoring_negligible_channels'])} ignoring channels under 1%.", "",
          "Sensitivity: MAXLEN 7 instead of 6 changes no fan-ablation cell (checked on run 3's graph).", "",
          f"Determinate predictions on cells that did not move: {V.get('unmoved_determinate', {}).get('n')}, of which "
          f"{V.get('unmoved_determinate', {}).get('z_direction_agrees')} have z in the predicted direction: at chance, so "
          "a determinate sign here says nothing about size, and the dilution term (most of them) carries no information.", ""]
    L += ["Every moved cell, and every cell predicted non-zero that did not move, with the prediction (pure / weighted) "
          "and, where it fails, why:", "",
          "| ablation | target | observed | sign | predicted | weighted | failure |", "|---|---|---|---|---|---|---|"]
    for r in V["cells"]:
        if r["observed"] != 0 or r["predicted"] in ("+", "-"):
            L.append(fmt_cell(r))
    fc = Counter(r["failure"].split(":")[0].split(";")[0] for r in V["failures"])
    L += ["", "Failure classes: " + "; ".join(f"{k} {v}" for k, v in fc.most_common()) + ".", ""]
    S1 = X.get("step1_routes", {}).get("summary")
    if S1:
        L += ["## 2. Signed routes (step 1)", "",
              f"{S1['causal_routes']} causal private routes: signs {S1['by_sign']}; {S1['routes_with_constant_magnitude']} "
              f"have a constant magnitude. Unresolved because: {S1['unresolved_reasons']}. Mechanism edges "
              f"({S1['mechanism_edges']}): {S1['edges_by_sign']}.", ""]
    Q = X["quantity_graph"]["summary"]
    L += ["## 3. The quantity graph", "",
          f"{Q['nodes']} nodes, {Q['edges']} edges; sign basis {Q['basis']}; signs {Q['by_sign']}. Code and hand "
          f"disagree on: {Q['code_vs_hand_disagree'] or 'none'}. Fragment errors: {Q['fragment_errors'] or 'none'}.", ""]
    S2 = X["step2_signs"]
    L += ["## 4. Sign propagation (step 2)", "",
          f"Held-out targets represented: {len(S2['held_out_represented'])}; not represented: "
          f"{len(S2['held_out_not_represented'])} ({', '.join(S2['held_out_not_represented'])}). Targets whose required "
          f"sign is impossible under the graph: **{', '.join(S2['impossible_signs']) or 'none'}**.", "",
          "| target | role | band | base sign | weighted | feasible | moved by removing (pure sign) |", "|---|---|---|---|---|---|---|"]
    for k, v in S2["targets"].items():
        by = ", ".join(f"{m}:{d['pure']}" for m, d in v["by_mechanism"].items() if d["pure"] != "0")
        L.append(f"| {k} | {v['role']} | {v['band']} | {v['base_sign']} | {v['weighted_ratio']:+.2f} | {v['sign_feasible']} | {by} |")
    S3 = X["step3_implications"]
    L += ["", "## 5. Testable implications (step 3)", "",
          f"Two-slice unrolled base graph; same-step cycles moved to lagged: {len(S3['same_step_cycles_moved_to_lagged'])} "
          f"({'; '.join(m['edge'] for m in S3['same_step_cycles_moved_to_lagged']) or 'none'}). Pairs of read quantities: "
          f"{S3['pairs']}, {S3['by_status']}; of the independencies, "
          f"{sum(s['trivial'] for s in S3['separated'])} hold by construction (a randomised treatment, a trait given its "
          "own earlier copy, a difference given its terms) and are not listed. The two-slice window gives the slice-0 "
          "states a latent common history fed by the traits, so an independence here survives the whole past. "
          "Substantive implications a corpus could check (all quantities observable in data):", ""]
    sub = [s for s in S3["separated"] if not s["trivial"]]
    for s in [s for s in sub if s["data_checkable"]][:40]:
        L.append(f"- {s['x']} _||_ {s['y']} | {{{', '.join(s['given'])}}}")
    L += ["", f"Substantive implications on latent quantities the harness reads (a target, not a corpus, could check): "
          f"{sum(not s['data_checkable'] for s in sub)}; first ones: "
          + "; ".join(f"{s['x']} _||_ {s['y']} | {{{', '.join(s['given'])}}}" for s in [s for s in sub if not s['data_checkable']][:12]), ""]
    S4 = X["step4_rivals"]
    L += ["", "## 6. Rivals (step 4)", "", f"Verdicts: {S4['summary']}.", "",
          "| rival | verdict | encoding | implications that differ (first) |", "|---|---|---|---|"]
    for r, v in S4["rivals"].items():
        d = v.get("implications_differ") or []
        dd = "; ".join(f"{x['x']} _||_ {x['y']} | {x['given']} (holds in {x['holds_in']})" for x in d[:2])
        L.append(f"| {r} | {v['verdict']} | {v['encoding']} | {dd} |")
    L += ["", "P3 first-return contrast (each rival against the trio):", ""]
    for r, v in S4["p3_first_return"].items():
        L.append(f"- {r}: {v['first_return']}; second return paths differ: {v['second_return_paths_differ']}; other "
                 f"implications: {v['other_implications']}")
    L += ["", f"Indistinguishable pairs on P3 first return: {S4['p3_indistinguishable_pairs']}. Markov-equivalent on the "
          f"tested family: {S4['markov_equivalent_on_tested_family']}.", ""]
    S5 = X["step5_bounds"]
    L += ["## 7. Bounds (step 5)", "", f"Unreachable bands: **{S5['unreachable'] or 'none'}**.", ""]
    for k, v in S5["targets"].items():
        if v["unreachable"] or (v["path_product_bound"] is not None and v["path_product_bound"] < 1):
            L.append(f"- {k}: band {v['band']}, bound {v['path_product_bound']}, {v['unreachable'] or 'reachable'}")
    S6 = X["step6_identifiability"]
    L += ["", "## 8. Identifiability (step 6)", "",
          f"Constants identifiable only as a product (they never occur apart in world.py): "
          + ("; ".join(f"{'*'.join(p['constants'])}" for p in S6["code"]["product_only"]) or "none") + ".", "",
          "Constants identifiable only given another (one-sided): "
          + "; ".join(f"{p['constant']} (only with {p['only_with']})" for p in S6["code"]["only_given"][:60]) + ".", "",
          "V8F channels to the two value rows:"]
    for c in S6["channels_v8f"]:
        L.append(f"- {c['constant']}: {c['channels']} single channel: {c['single_channel']}")
    L += ["", f"Single-channel constant pairs on the base graph: {S6['n_single_channel_pairs_base']} (listed in the JSON).", ""]
    L += ["## 9. What the balsa prototype rules out now", ""]
    L += [f"- Impossible signs among held-out targets: {S2['impossible_signs'] or 'none'}. Unreachable bands: "
          f"{S5['unreachable'] or 'none'}.",
          f"- P3 first return cannot separate {S4['p3_indistinguishable_pairs']} (and the trio itself from either): "
          "no corpus statistic on first-return retention may be used as if it could.",
          f"- Rivals Markov-equivalent to the current form on the read quantities near their edits: "
          f"{', '.join(S4['markov_equivalent_on_tested_family']) or 'none'}.",
          "- Constants identifiable only through another (one-sided, from the code): "
          + ", ".join(f"{p['constant']} via {p['only_with']}" for p in S6["code"]["only_given"][:25]) + ".",
          "- V8F_CA moves V8E_r_value_pre and V8E_ach_to_value through one equation term (c_A z(f_bach)); no setting "
          "of V8F_CA alone changes their ratio (first order). A fix needs a second channel (a form change), as "
          "says.", ""]
    return "\n".join(L) + "\n"


def write_audit(X):
    head = AUDIT.read_text() if AUDIT.exists() else ""
    marker = "\n## 1. Acceptance test: results"
    keep = head.split(marker)[0].rstrip() + "\n\n" if head else ""
    AUDIT.write_text(keep + md(X))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", action="store_true")
    ap.add_argument("--screen")
    ap.add_argument("--no-routes", action="store_true")
    a = ap.parse_args()
    if a.screen:
        print(json.dumps(screen(a.screen), indent=1, default=list))
        return
    X = analyse(want_step1=not a.no_routes)
    V = X["validation"]
    print(json.dumps({k: V[k] for k in ("a1_sign_agreement", "a1_weighted_secondary", "a2_structural_zeros",
                                       "a3_coverage", "b_p3")}, indent=1, default=list))
    print("c:", V["c_value_coupling"]["pass"])
    if a.export:
        OUT.write_text(json.dumps(X, indent=1, default=lambda o: sorted(o) if isinstance(o, (set, frozenset)) else str(o)) + "\n")
        write_audit(X)


if __name__ == "__main__":
    main()
