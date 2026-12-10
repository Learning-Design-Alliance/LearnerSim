"""
Graph analysis of the whole-learner simulator's mechanism graph (4 Nov 2026; PLAYBOOK 5b, "Validation hierarchy").
It asks six questions of the map subsystems.py already builds, and of the targets and certainty records beside it.
Nothing is run and no corpus is read: inputs are out/ledger/subsystems.json, mechanisms.yaml, targets.yaml,
out/discrimination-v2/result-fixed.json (with out/NOCHUNKS-R5.txt), world.py (parsed with subsystems.Analyzer, only to find who writes
the harness's log) and the harness modules (patterns.py, open_tasks.py, explore_selfconcept.py, parsed with `ast`).
Nothing unpublished is read.

1. **Target cones.** A target's *harness inputs* are what its harness function (targets.yaml `harness.function`)
   reads from the world: every `x.<attr>` whose name is a world attribute (subsystems.json `attributes`, plus `log`),
   every world.py function it calls (`W.f(...)`), the attempt log where it reads `lg` (W.logs(w)), and test_score
   where it reads the pre/post test scores patterns.main passes in (`pre`, `post`, `pre_maths`, ...), followed
   through the harness module's own helper functions; where the entry names patterns.py line ranges, only the statements on those lines (and the helpers they call) count. The
   *input mechanisms* are the writers of those attributes (run-time writers through glue, and initialisers, flagged)
   and the mechanisms with statements in the called world functions. The *cone* is the input mechanisms plus every
   mechanism with a directed path to one, on the base static graph (buses included: bus flow is real flow). The same
   is done on the private (bus-free) graph, and an *empirical cone* is read from the ablations (|z| >= 3). Then:
   (a) mechanisms in no held-out target's cone; (b) groups of mechanisms whose cone-membership vectors over the
   held-out targets are identical (static, and static plus empirical); (c) for each group, the kind of target that
   would separate its members: one reading an attribute only that member writes, with the others driven.
2. **Minimum feedback arc set** of the private graph, exactly, as a linear-ordering integer programme (pair-order
   binaries, transitivity on every triple; scipy's HiGHS milp) per strongly connected component: weighted by the
   static interaction strength subsystems.py uses (a world attribute 1, a local 0.5 per private variable), and
   unweighted (the fewest links). Each cut edge is an isolation-harness cut point, listed with the variables a harness
   would have to drive into its head and how (from subsystems.json's hierarchy boundary inputs).
3. **Centrality.** Weighted directed betweenness (Brandes; distance = 1 / strength), and in/out strength, on the
   private graph and on the full graph with buses; compared with mechanisms.yaml `focus_score` (Spearman).
4. **Code against evidence.** Static edges no ablation can see (the source has no ablation, the head has no statistic,
   or both have and the effect is under |z| 2), and ablation effects with no code path: a pair A -> B with a move
   (|z| >= 3) and no directed path in the all-code static graph, and, sharper, a target statistic moved by A's
   ablation with A outside that statistic's all-code cone (a hidden pathway, a random-stream effect, or a bug).
5. **Uncertainty propagation.** A node's support = tier weight (direct 1, inferred .5, insufficient .25) x rung
   factor ((rung number + 1) / 7; C0 = 1/7, C6 = 1; no rung 0.5/7). An edge's strength = its full static weight / the
   largest. For each held-out target and each mechanism in its cone, the strongest chain (maximum product of edge
   strengths, Dijkstra on -log, one to CHAIN_MAX edges) from it to an input mechanism; a chain's score =
   strength x (1 - the lowest node support on it). The target's weakest-supported chain is its highest-scoring one;
   "confident but weakly supported" ranks those chains for targets that currently pass (mechanisms.yaml
   `passing_targets`): a pass carried by a strong chain through weakly supported formulas. The least supported input
   mechanism itself (a chain of length zero) is reported apart, as `weakest_input`.
6. **Community stability.** The blocks (greedy modularity, Clauset-Newman-Moore, in subsystems.py) against two other
   methods on the same symmetric weights: normalised spectral clustering (k = the number of multi-member blocks;
   k-means on row-normalised eigenvectors, fixed seeds, best of 100 starts) and weighted label propagation
   (deterministic: sorted order, ties to the smallest label). Adjusted Rand index against the blocks, and between the
   two; spectral at k - 1 and k + 1 as well.

7. **Phase blocks**. The isolation units: out/ledger/subsystems-phase.json (`subsystems.py --phase-split`), the
   strongly connected components of the same-step causal graph over (mechanism, step phase) units, carried into the
   export as `phase_blocks` (blocks, block-to-block edges marked same-step, lagged or both, and the focus path over
   blocks) and into the dashboard rows (records `phase_block`, `phase_edge`, `phase_focus`; mechanism node rows carry
   `phase_blocks`, the blocks holding the mechanism's units). Nothing is recomputed here.

    python3 graph_analysis.py --export          out/ledger/graph-analysis.json and out/audit/graph-analysis.md
    python3 graph_analysis.py --rows <path>     the flattened dashboard table (a working note not in this repository, `ganalysis`)
    python3 graph_analysis.py                   print the summary only

Deterministic: every set is sorted before it is iterated into output, and the integer programme's optimum is
reported with its value (an alternative optimum of equal weight is possible; the value is what is unique).
Standard library, numpy, scipy, PyYAML.
"""
from __future__ import annotations

import argparse
import ast
import heapq
import itertools
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
SUB = HERE / "out" / "ledger" / "subsystems.json"
MECH = HERE / "mechanisms.yaml"
NO_CONE = ("unspecified", "sealed")  # a target with no harness here: none named, or held out and sealed (D0068)
TARGETS = HERE / "targets.yaml"
CONSTANTS = HERE / "constants.yaml"
DISCRIM = HERE / "out" / "discrimination-v2" / "result-fixed.json"  # the landed and fixed arms (was out/discrimination-v2/result-fixed.json, 2 Nov)
OUT = HERE / "out" / "ledger" / "graph-analysis.json"
PHASE = HERE / "out" / "ledger" / "subsystems-phase.json"
AUDIT = HERE / "out" / "audit" / "graph-analysis.md"
HARNESS_MODULES = {"patterns": "patterns.py", "open_tasks": "open_tasks.py", "explore_selfconcept": "explore_selfconcept.py"}
WORLD_ALIASES = {"W", "world"}
LOG_NAMES = {"lg", "logs"}
TEST_NAMES = {"pre", "post", "pre_maths", "post_maths", "pre_verbal", "post_verbal"}
TIER_W = {"direct": 1.0, "inferred": 0.5, "insufficient": 0.25}
CHAIN_MAX = 4
MOVED = 3.0
SILENT = 2.0

sys.path.insert(0, str(HERE))

# Read by hand, 4 Nov 2026, for the evidence-without-code rows (to be fixed in subsystems.py, not here):
OPTION_ELIMINATION_NOTE = (
    "Checked: option-elimination's three statements (world.py 1639, 1643 in attempt(); 1961 in answer_kind()) write "
    "only the masks `pick` and `land`, which then select which entries of `miserr` are redrawn (`if pick.any(): "
    "miserr[pick] = ...`). subsystems.py loses that flow twice: a subscript slice is treated as index use, not value "
    "flow, and resolve().up() skips a glue statement's control dependence (`stmt` reads), so the guarded store does "
    "not carry the guard's producer. The mechanism therefore has no static out-edge, while its ablation moves KPa, "
    "TF_ratio, C4S and N1 by up to |z| [sealed] A static-graph gap (masked stores and guards through glue), not a hidden "
    "pathway in the model; the same gap can hide other mask-shaped flows.")


def load_yaml(p):
    return yaml.safe_load(p.open())


def rung_num(r):
    m = re.match(r"C(\d)", str(r or ""))
    return int(m.group(1)) if m else None


def support_of(tier, rung):
    r = rung_num(rung)
    return TIER_W.get(tier, 0.25) * ((r + 1) / 7 if r is not None else 0.5 / 7)


# ----------------------------------------------------------------------------------------------- harness inputs


class Harness:
    """The world attributes and world functions a harness function reads, followed through its module's helpers."""

    def __init__(self, world_attrs):
        self.world_attrs = world_attrs
        self.mods = {}
        for m, f in HARNESS_MODULES.items():
            tree = ast.parse((HERE / f).read_text())
            funcs = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
            self.mods[m] = funcs

    def scan(self, mod, nodes, seen):
        attrs, wfns, helpers = set(), set(), set()
        stack = list(nodes)
        while stack:
            n = stack.pop()
            for x in ast.walk(n):
                if isinstance(x, ast.Attribute) and isinstance(x.value, ast.Name) and x.value.id in WORLD_ALIASES:
                    if isinstance(x.ctx, ast.Load):
                        wfns.add(x.attr)  # W.f or W.CONSTANT; constants are dropped below (not functions)
                elif isinstance(x, ast.Attribute) and x.attr in self.world_attrs:
                    attrs.add(x.attr)
                elif isinstance(x, ast.Subscript) and isinstance(x.value, ast.Attribute) and x.value.attr == "log":
                    attrs.add("log")
                if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load):
                    if x.id in LOG_NAMES:  # lg = W.logs(w): the attempt log
                        attrs.add("log")
                    elif x.id in TEST_NAMES:  # pre / post test scores, from W.test_score in patterns.main
                        wfns.add("test_score")
                if isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id in self.mods[mod] \
                        and (mod, x.func.id) not in seen:
                    seen.add((mod, x.func.id))
                    helpers.add(x.func.id)
                    stack.append(self.mods[mod][x.func.id])
                if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and isinstance(x.func.value, ast.Name) \
                        and x.func.value.id == "O" and x.func.attr in self.mods["open_tasks"] \
                        and ("open_tasks", x.func.attr) not in seen:
                    seen.add(("open_tasks", x.func.attr))
                    a2, w2, h2 = self.scan("open_tasks", [self.mods["open_tasks"][x.func.attr]], seen)
                    attrs |= a2
                    wfns |= w2
                    helpers |= {f"open_tasks.{h}" for h in h2} | {f"open_tasks.{x.func.attr}"}
        return attrs, wfns, helpers

    def inputs(self, spec):
        """spec: targets.yaml harness.function. Returns (attrs, world functions, helpers followed, basis) or None."""
        if not spec or spec == "unspecified":
            return None
        refs = re.findall(r"\b(patterns|open_tasks|explore_selfconcept|world)\.([A-Za-z_][A-Za-z_0-9]*)", spec)
        lines = [(int(a), int(b or a)) for a, b in re.findall(r"l\.(\d+)(?:-(\d+))?", spec)]
        attrs, wfns, helpers, named = set(), set(), set(), []
        for mod, fn in refs:
            if mod == "world":
                wfns.add(fn)
                named.append(f"world.{fn}")
                continue
            node = self.mods[mod].get(fn)
            if node is None:
                continue
            named.append(f"{mod}.{fn}")
            body = [node]
            if lines and mod == "patterns" and fn == refs[0][1]:
                # the simple statements on those lines (a compound statement contributes only through its children)
                body = [s for s in ast.walk(node) if isinstance(s, ast.stmt) and not hasattr(s, "body")
                        and any(a <= getattr(s, "end_lineno", s.lineno) and s.lineno <= b for a, b in lines)]
            a, w_, h = self.scan(mod, body, {(mod, fn)})
            attrs |= a
            wfns |= w_
            helpers |= {f"{mod}.{x}" if "." not in x else x for x in h}
        return attrs, wfns, helpers, named, lines


# ----------------------------------------------------------------------------------------------- graph helpers


def reach_back(adj_in, seeds):
    """Every node with a directed path to a seed (seeds included)."""
    out, stack = set(seeds), list(seeds)
    while stack:
        v = stack.pop()
        for u in adj_in.get(v, ()):
            if u not in out:
                out.add(u)
                stack.append(u)
    return out


def has_path(adj, a, b):
    seen, stack = {a}, [a]
    while stack:
        v = stack.pop()
        if v == b:
            return True
        for u in adj.get(v, ()):
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return False


def tarjan(nodes, adj):
    idx, low, on, st, out, c = {}, {}, set(), [], [], [0]
    sys.setrecursionlimit(10000)

    def sc(v):
        idx[v] = low[v] = c[0]
        c[0] += 1
        st.append(v)
        on.add(v)
        for u in sorted(adj.get(v, ())):
            if u not in idx:
                sc(u)
                low[v] = min(low[v], low[u])
            elif u in on:
                low[v] = min(low[v], idx[u])
        if low[v] == idx[v]:
            comp = []
            while True:
                u = st.pop()
                on.discard(u)
                comp.append(u)
                if u == v:
                    break
            out.append(sorted(comp))

    for v in sorted(nodes):
        if v not in idx:
            sc(v)
    return out


def mfas_exact(nodes, W):
    """Minimum-weight feedback arc set on one SCC as a linear ordering problem. W: {(a, b): weight}, a != b, both in
    nodes. Returns (cut edges, total weight, order, status)."""
    from scipy.optimize import Bounds, LinearConstraint, milp
    nodes = sorted(nodes)
    n = len(nodes)
    if n < 2:
        return [], 0.0, nodes, "trivial"
    pid = {}
    for i, j in itertools.combinations(range(n), 2):
        pid[(i, j)] = len(pid)
    ix = {v: k for k, v in enumerate(nodes)}
    c = np.zeros(len(pid))
    const = 0.0
    for (a, b), w in W.items():
        i, j = ix[a], ix[b]
        if i < j:  # edge i -> j is backward when j precedes i: cost w (1 - y_ij)
            const += w
            c[pid[(i, j)]] -= w
        else:      # edge i -> j with i > j: backward when j precedes i, i.e. y_ji = 1
            c[pid[(j, i)]] += w
    rows, lo, hi = [], [], []
    for i, j, k in itertools.combinations(range(n), 3):
        r = np.zeros(len(pid))
        r[pid[(i, j)]], r[pid[(j, k)]], r[pid[(i, k)]] = 1, 1, -1
        rows.append(r)
        lo.append(0)
        hi.append(1)
    A = np.array(rows) if rows else np.zeros((0, len(pid)))
    res = milp(c, integrality=np.ones(len(pid)), bounds=Bounds(0, 1),
               constraints=[LinearConstraint(A, lo, hi)] if rows else [], options={"disp": False})
    y = np.round(res.x).astype(int)
    before = lambda i, j: y[pid[(i, j)]] == 1 if i < j else y[pid[(j, i)]] == 0
    order = sorted(range(n), key=lambda i: -sum(before(i, j) for j in range(n) if j != i))
    pos = {nodes[i]: p for p, i in enumerate(order)}
    cut = sorted([(a, b) for (a, b) in W if pos[b] < pos[a]])
    return cut, round(float(sum(W[e] for e in cut)), 4), [nodes[i] for i in order], res.message


def brandes(nodes, adj_w):
    """Weighted directed betweenness; adj_w {u: {v: distance}}. Normalised by (n-1)(n-2)."""
    bc = dict.fromkeys(nodes, 0.0)
    for s in nodes:
        S, P, sigma, dist = [], defaultdict(list), dict.fromkeys(nodes, 0.0), {}
        sigma[s] = 1.0
        dist[s] = 0.0
        Q = [(0.0, s, s)]
        seen = {}
        while Q:
            d, pred, v = heapq.heappop(Q)
            if v in dist and v in seen:
                continue
            if v in seen:
                continue
            if v != s and pred != v:
                pass
            seen[v] = d
            S.append(v)
            for w_, dw in sorted(adj_w.get(v, {}).items()):
                vw = d + dw
                if w_ not in seen and (w_ not in dist or vw < dist[w_] - 1e-12):
                    dist[w_] = vw
                    sigma[w_] = sigma[v]
                    P[w_] = [v]
                    heapq.heappush(Q, (vw, v, w_))
                elif w_ not in seen and abs(vw - dist[w_]) <= 1e-12:
                    sigma[w_] += sigma[v]
                    P[w_].append(v)
        delta = dict.fromkeys(nodes, 0.0)
        while S:
            w_ = S.pop()
            for v in P[w_]:
                delta[v] += sigma[v] / sigma[w_] * (1 + delta[w_])
            if w_ != s:
                bc[w_] += delta[w_]
    n = len(nodes)
    norm = (n - 1) * (n - 2) if n > 2 else 1
    return {k: round(v / norm, 4) for k, v in bc.items()}


def spearman(x, y):
    from scipy.stats import spearmanr
    r, p = spearmanr(x, y)
    return round(float(r), 3), round(float(p), 4)


def ari(a, b):
    """Adjusted Rand index of two labelings (dicts over the same keys)."""
    keys = sorted(set(a) & set(b))
    from math import comb
    cont = defaultdict(int)
    ra, rb = defaultdict(int), defaultdict(int)
    for k in keys:
        cont[(a[k], b[k])] += 1
        ra[a[k]] += 1
        rb[b[k]] += 1
    s_ij = sum(comb(v, 2) for v in cont.values())
    s_a = sum(comb(v, 2) for v in ra.values())
    s_b = sum(comb(v, 2) for v in rb.values())
    tot = comb(len(keys), 2)
    exp = s_a * s_b / tot if tot else 0
    mx = (s_a + s_b) / 2
    return round((s_ij - exp) / (mx - exp), 3) if mx != exp else 1.0


def spectral(nodes, Wm, k, seeds=100):
    from scipy.cluster.vq import kmeans2
    d = Wm.sum(1)
    dinv = np.where(d > 0, 1 / np.sqrt(np.maximum(d, 1e-12)), 0)
    L = np.eye(len(nodes)) - dinv[:, None] * Wm * dinv[None, :]
    vals, vecs = np.linalg.eigh(L)
    X = vecs[:, :k]
    for j in range(X.shape[1]):  # sign convention, so the eigenvectors are reproducible
        if X[np.argmax(np.abs(X[:, j])), j] < 0:
            X[:, j] = -X[:, j]
    X = X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)
    best = None
    for sd in range(seeds):
        cen, lab = kmeans2(X, k, minit="++", seed=sd)
        dist = float(((X - cen[lab]) ** 2).sum())
        if len(set(lab)) == k and (best is None or dist < best[0] - 1e-12):
            best = (dist, lab)
    lab = best[1]
    # relabel by first appearance in sorted node order
    m, out = {}, {}
    for v, l_ in zip(nodes, lab):
        m.setdefault(int(l_), len(m))
        out[v] = m[int(l_)]
    return out, [round(float(x), 4) for x in vals[:k + 2]]


def label_propagation(nodes, W):
    lab = {v: v for v in nodes}
    for _ in range(200):
        changed = False
        for v in nodes:
            score = defaultdict(float)
            for u in nodes:
                if u != v and W.get((u, v), 0) > 0:
                    score[lab[u]] += W[(u, v)]
            if not score:
                continue
            top = max(score.values())
            new = min(l_ for l_, s in score.items() if s >= top - 1e-12)
            if new != lab[v]:
                lab[v] = new
                changed = True
        if not changed:
            break
    m, out = {}, {}
    for v in nodes:
        m.setdefault(lab[v], len(m))
        out[v] = m[lab[v]]
    return out


# ----------------------------------------------------------------------------------------------- the analysis


def log_writers(mechs):
    """Mechanisms whose live statements (or the tagged producers of an untagged statement's reads) write w.log."""
    import subsystems as SS
    import world
    C = {e["name"] for e in load_yaml(CONSTANTS)["entries"]}
    const_names = C | {n for n in vars(world) if n.isupper()}
    c2m = defaultdict(set)
    for m in mechs:
        for n in m["certainty"]["support"].get("constant_names") or []:
            c2m[n].add(m["id"])
    an = SS.Analyzer((HERE / "world.py").read_text(), world, const_names)
    stmts = an.run()
    SS.tag(stmts, an, mechs, c2m)
    *_, writers, up = SS.static_graph(stmts, [m["id"] for m in mechs], True, an.params)
    out = set()
    for s in stmts:
        if not s.active or s.init or ("world", "log") not in s.writes:
            continue
        if s.tags:
            out |= s.tags
        for r in sorted(s.reads, key=repr):
            if r[0] != "stmt":
                for tg, _, _, ini in up(r, frozenset()):
                    if not ini:
                        out |= tg
    return out


def analyse():
    S = __import__("subsystems").load()  # out/ledger/subsystems.json, exported first when missing
    mechs = load_yaml(MECH)["mechanisms"]
    T = __import__("targets_files").load(TARGETS.parent)["entries"]
    D = json.load(DISCRIM.open())
    ids = sorted(m["id"] for m in mechs)
    cert = {m["id"]: m["certainty"] for m in mechs}
    node = {n["id"]: n for n in S["nodes"]}
    block_of = {i: b["name"] for b in S["blocks"] for i in b["members"]}

    # ---- graphs
    full, private, allcode = defaultdict(float), defaultdict(float), set()
    pvars = {}
    for e in S["edges_static"]:
        a, b = e["from"], e["to"]
        if a == b:
            continue
        allcode.add((a, b))
        full[(a, b)] += len(e["attrs"]) + 0.5 * e.get("n_locals", len(e.get("locals", [])))
        if e.get("private"):
            pv = e.get("private_vars") or []
            w_ = sum(1.0 if v.startswith("w.") else 0.5 for v in pv)
            if w_ > 0:
                private[(a, b)] = w_
                pvars[(a, b)] = pv
    for e in S["edges_static_switched_off_only"]:
        if e["from"] != e["to"]:
            allcode.add((e["from"], e["to"]))
    adj = lambda E: {v: sorted({b for (a, b) in E if a == v}) for v in ids}
    adj_in = lambda E: {v: sorted({a for (a, b) in E if b == v}) for v in ids}
    full_in, priv_in, all_in = adj_in(full), adj_in(private), adj_in(allcode)
    all_adj = adj(allcode)

    # ---- empirical: per ablation z, per mechanism
    import subsystems as SS
    zs = defaultdict(dict)
    for k, v in SS._SB.restore(SS.Z_SITE, D["z"]).items():  # a held-out statistic's z: private (D0069)
        a, s = k.split("|", 1)
        if v is not None:
            zs[a][s] = v
    abl_of = {}
    for m in mechs:
        for a in (m["certainty"].get("inputs") or {}).get("ablations", []):
            if a.endswith((".txt", ".md")):
                zs[a] = {k: v for k, v in SS.nochunks_z(HERE / a).items() if v is not None}
            abl_of.setdefault(m["id"], []).append(a)

    def zmech(mid, stat):
        vals = [zs[a][stat] for a in abl_of.get(mid, []) if stat in zs[a]]
        return max(vals, key=abs) if vals else None

    # ---- 1. target cones
    attrs = {a["attr"]: a for a in S["attributes"]}
    H = Harness(set(attrs) | {"log"})
    logw = log_writers(mechs)
    fn_mechs = defaultdict(set)
    for i, n in node.items():
        for f in n["functions"]:
            fn_mechs[f.split(".")[-1].split("@")[0]].add(i)
    passing = sorted({t for m in mechs for t in m["certainty"]["performance"].get("passing_targets") or []})
    tinfo = {}
    for e in T:
        if "harness" not in e and "harness" in (e.get("sealed_fields") or []):
            # D0068: a held-out record's harness is read from the private file; without it the target has no cone here
            tinfo[e["key"]] = {"key": e["key"], "role": e["role"], "harness": "sealed"}
            continue
        inp = H.inputs(e["harness"].get("function"))
        if inp is None:
            tinfo[e["key"]] = {"key": e["key"], "role": e["role"], "harness": "unspecified"}
            continue
        at, wf, helpers, named, lines = inp
        wf = sorted(f for f in wf if f in fn_mechs)
        writers, init_only = set(), set()
        for a in sorted(at):
            if a == "log":
                writers |= logw
                continue
            writers |= set(attrs[a]["written_by"])
            init_only |= set(attrs[a].get("init_by") or []) - set(attrs[a]["written_by"])
        via_fn = {m for f in wf for m in fn_mechs[f]}
        inputs = writers | via_fn | init_only
        cone = reach_back(full_in, inputs)
        pcone = reach_back(priv_in, inputs)
        acone = reach_back(all_in, inputs)
        emp = sorted(i for i in ids if (z := zmech(i, e["key"])) is not None and abs(z) >= MOVED)
        tinfo[e["key"]] = {
            "key": e["key"], "role": e["role"], "provisional": bool(e["provisional"]),
            "discriminating": e["discriminating"]["value"], "passing": e["key"] in passing,
            "harness": e["harness"].get("function"), "harness_followed": sorted(set(named) | helpers),
            "line_ranges": lines, "reads_attrs": sorted(at), "calls_world": wf,
            "input_mechanisms": sorted(inputs), "input_via_initialisation_only": sorted(init_only - writers - via_fn),
            "cone": sorted(cone), "cone_private": sorted(pcone), "cone_all_code": sorted(acone),
            "cone_empirical": emp,
            "ablated_but_silent": sorted(i for i in cone if i in abl_of and i not in emp),
        }
    held = sorted(k for k, v in tinfo.items() if v["role"] == "held-out")
    held_ok = [k for k in held if tinfo[k]["harness"] not in NO_CONE]

    def groups(sig):
        g = defaultdict(list)
        for i in ids:
            g[sig(i)].append(i)
        return sorted((sorted(v) for v in g.values()), key=lambda x: (-len(x), x))

    sig_static = lambda i: tuple(i in tinfo[k]["cone"] for k in held_ok)
    sig_direct = lambda i: tuple(i in tinfo[k]["input_mechanisms"] for k in held_ok)
    sig_both = lambda i: tuple((i in tinfo[k]["cone"], i in tinfo[k]["cone_empirical"]) for k in held_ok)
    gs, gb, gd = groups(sig_static), groups(sig_both), groups(sig_direct)
    untestable = sorted(i for i in ids if not any(sig_static(i)))
    untestable_emp = sorted(i for i in ids if not any(i in tinfo[k]["cone_empirical"] for k in held_ok))
    writes_of = {i: sorted(set(node[i]["writes"])) for i in ids}
    real = getattr(SS, "REAL_DATA", {})
    held_attrs = {a for k in held_ok for a in tinfo[k]["reads_attrs"]}

    def separate(members):
        out = []
        for m in members:
            own = sorted(set(writes_of[m]) - {a for o in members if o != m for a in writes_of[o]})
            fresh = [a for a in own if a not in held_attrs]
            if not writes_of[m]:
                how = ("writes no world attribute (" + ("no world.py code" if not node[m]["statements"] else
                       "acts through locals and other mechanisms' state") + "): separable only by an isolation "
                       "target on its own output, e.g. a function's return checked against data, with the rest driven")
            elif own:
                how = (f"a target reading {', '.join(own[:4])} (written only by {m} in this group"
                       + (f"; {', '.join(fresh[:3])} read by no held-out harness today" if fresh else "") +
                       "), measured with the group's other members driven (planted or replayed)")
            else:
                how = (f"its writes ({', '.join(writes_of[m][:4])}) are shared with others in the group: a target on the "
                       "same attribute under a manipulation only it responds to (its ablation, or an input only it reads)")
            out.append({"mechanism": m, "writes": writes_of[m], "own_writes": own, "own_writes_unread_by_held_out": fresh,
                        "real_data": real.get(m), "separating_target": how})
        return out

    group_rows = []
    for k, g in enumerate(gs):
        if len(g) < 2:
            continue
        group_rows.append({"group": f"G{k + 1:02d}", "basis": "static cone", "members": g, "size": len(g),
                           "in_cones_of": [t for t, x in zip(held_ok, sig_static(g[0])) if x],
                           "empirically_split_into": [x for x in gb if set(x) <= set(g)],
                           "split_by_direct_inputs_into": [x for x in gd if set(x) & set(g)],
                           "separation": separate(g)})

    # ---- 2. minimum feedback arc set (private graph)
    sccs = tarjan(ids, adj(private))
    big = [c for c in sccs if len(c) > 1]
    hier = {n["id"]: n for n in S["hierarchy"]["nodes"]}
    mf = {"method": "exact: linear-ordering integer programme (scipy milp / HiGHS), transitivity on every triple",
          "sccs": [len(c) for c in big], "weighted": {}, "unweighted": {}}
    for label, wf_ in (("weighted", lambda e: private[e]), ("unweighted", lambda e: 1.0)):
        cuts, tot, orders = [], 0.0, []
        for c in big:
            Wc = {e: wf_(e) for e in private if e[0] in c and e[1] in c}
            cut, w_, order, status = mfas_exact(c, Wc)
            cuts += cut
            tot += w_
            orders.append({"order": order, "status": str(status)})
        rows = []
        for a, b in cuts:
            bi = [x for x in hier.get(f"m:{b}", {}).get("boundary_inputs", []) if x.get("from_mechanism") == a]
            drive = {x["variable"]: x["drivable_by"] for x in bi}
            rows.append({"from": a, "to": b, "weight": private[(a, b)], "drive_into_head": pvars[(a, b)],
                         "drivable_by": {v: drive.get(v, "unspecified") for v in pvars[(a, b)]},
                         "undrivable": sorted(v for v in pvars[(a, b)] if drive.get(v) == "none")})
        rows.sort(key=lambda r: (-r["weight"], r["from"], r["to"]))
        mf[label] = {"n_cut": len(cuts), "weight_cut": round(tot, 3),
                     "weight_total": round(sum(private.values()), 3), "edges_total": len(private),
                     "orders": orders, "cut": rows}

    # ---- 3. centrality
    def cent(E):
        adjw = defaultdict(dict)
        for (a, b), w_ in E.items():
            adjw[a][b] = 1.0 / w_
        bc = brandes(ids, adjw)
        sin = {i: round(sum(w_ for (a, b), w_ in E.items() if b == i), 2) for i in ids}
        sout = {i: round(sum(w_ for (a, b), w_ in E.items() if a == i), 2) for i in ids}
        return bc, sin, sout
    bp, sinp, soutp = cent(private)
    bf, sinf, soutf = cent(full)
    focus = {i: cert[i].get("focus_score") or 0 for i in ids}
    cmp_ = {
        "betweenness_private_vs_focus": spearman([bp[i] for i in ids], [focus[i] for i in ids]),
        "betweenness_full_vs_focus": spearman([bf[i] for i in ids], [focus[i] for i in ids]),
        "out_strength_private_vs_focus": spearman([soutp[i] for i in ids], [focus[i] for i in ids]),
        "betweenness_private_vs_full": spearman([bp[i] for i in ids], [bf[i] for i in ids]),
    }
    rank = lambda d: {i: r + 1 for r, i in enumerate(sorted(ids, key=lambda x: (-d[x], x)))}
    rbp, rbf, rfo = rank(bp), rank(bf), rank(focus)
    centrality = [{"mechanism": i, "betweenness_private": bp[i], "betweenness_full": bf[i],
                   "in_strength_private": sinp[i], "out_strength_private": soutp[i], "in_strength_full": sinf[i],
                   "out_strength_full": soutf[i], "focus_score": focus[i], "rank_betweenness_private": rbp[i],
                   "rank_betweenness_full": rbf[i], "rank_focus": rfo[i]} for i in ids]
    centrality.sort(key=lambda r: (-r["betweenness_private"], r["mechanism"]))

    # ---- 4. code against evidence
    emp = {(e["from"], e["to"]): e for e in S["edges_empirical"]}
    has_stats = {b for (_, b) in emp}
    code_no_ev = []
    for (a, b) in sorted(private):
        if a not in abl_of:
            why = "no ablation of the source"
        elif b not in has_stats:
            why = "the head has no statistic to read"
        elif (a, b) in emp and emp[(a, b)]["max_abs_z"] < SILENT:
            why = f"tested and silent (max |z| {emp[(a, b)]['max_abs_z']})"
        else:
            continue
        code_no_ev.append({"from": a, "to": b, "weight": private[(a, b)], "why": why})
    ev_no_code_pairs = []
    for (a, b), e in sorted(emp.items()):
        if a == b or e["moved_ge3"] == 0:
            continue
        if not has_path(all_adj, a, b):
            ev_no_code_pairs.append({"from": a, "to": b, "moved": e["moved"], "max_abs_z": e["max_abs_z"],
                                     "shared_ablation": e["shared_ablation"]})
    ev_indirect = sum(1 for (a, b), e in emp.items() if a != b and e["moved_ge3"] and (a, b) not in allcode)
    ev_no_code_stats = []
    for k in sorted(tinfo):
        t = tinfo[k]
        if t["harness"] in NO_CONE:
            continue
        for i in ids:
            z = zmech(i, k)
            if z is not None and abs(z) >= MOVED and i not in t["cone_all_code"]:
                ev_no_code_stats.append({"target": k, "role": t["role"], "mechanism": i, "ablations": abl_of[i],
                                         "z": round(z, 2), "harness": t["harness"],
                                         "input_mechanisms": t["input_mechanisms"]})
    unmapped_stats = sorted(k for k, t in tinfo.items() if t["harness"] == "unspecified")
    sealed_stats = sorted(k for k, t in tinfo.items() if t["harness"] == "sealed")

    # ---- 5. uncertainty propagation
    sup = {i: round(support_of(cert[i]["support"].get("tier"), cert[i].get("rung")), 4) for i in ids}
    wmax = max(full.values())
    strength = {e: w_ / wmax for e, w_ in full.items()}
    chains = []
    for k in held_ok:
        t = tinfo[k]
        targets_in = set(t["input_mechanisms"])
        # Dijkstra backwards from the inputs on -log strength, path length capped
        best = {}
        Q = []
        for v in sorted(targets_in):
            best[v] = (0.0, [v])
            heapq.heappush(Q, (0.0, v, (v,)))
        while Q:
            d, v, path = heapq.heappop(Q)
            if best.get(v, (math.inf,))[0] < d - 1e-12 or len(path) - 1 >= CHAIN_MAX:
                continue
            for u in full_in.get(v, ()):
                if u in path:
                    continue
                nd = d - math.log(strength[(u, v)])
                if nd < best.get(u, (math.inf,))[0] - 1e-12:
                    best[u] = (nd, [u] + list(path))
                    heapq.heappush(Q, (nd, u, tuple([u] + list(path))))
        cand = []
        t["weakest_input"] = min(sorted(targets_in), key=lambda x: (sup[x], x)) if targets_in else None
        for v, (d, path) in best.items():
            if len(path) < 2:  # an input mechanism alone is not a chain; its support is in weakest_input
                continue
            s_ = math.exp(-d)
            weakest = min(path, key=lambda x: (sup[x], x))
            cand.append({"target": k, "chain": path, "strength": round(s_, 4), "min_support": sup[weakest],
                         "weakest": weakest, "score": round(s_ * (1 - sup[weakest]), 4),
                         "target_passing": t["passing"], "target_provisional": t["provisional"]})
        cand.sort(key=lambda c: (-c["score"], len(c["chain"]), c["chain"]))
        t["weakest_chain"] = cand[0] if cand else None
        chains += cand[:3]
    confident = sorted([c for c in chains if c["target_passing"]], key=lambda c: (-c["score"], c["target"], c["chain"]))
    node_chain = {i: max([c["score"] for c in chains if c["weakest"] == i], default=0.0) for i in ids}

    # ---- 6. community stability
    Wsym = defaultdict(float)
    for (a, b), w_ in private.items():
        Wsym[(a, b)] += w_
        Wsym[(b, a)] += w_
    for (a, b), e in emp.items():
        if a != b:
            w_ = max(0.0, e["mean_abs_z"] - 1.0)
            Wsym[(a, b)] += w_
            Wsym[(b, a)] += w_
    linked = sorted({x for (x, y), w_ in Wsym.items() if w_ > 0})
    Wm = np.array([[Wsym.get((a, b), 0.0) for b in linked] for a in linked])
    blk = {i: k for k, b in enumerate(S["blocks"]) for i in b["members"] if i in linked}
    kb = len({blk[i] for i in linked})
    spec = {}
    for k_ in (kb - 1, kb, kb + 1):
        if k_ >= 2:
            lab, ev = spectral(linked, Wm, k_)
            spec[k_] = {"labels": lab, "eigenvalues": ev, "ari_vs_blocks": ari(blk, lab)}
    lp = label_propagation(linked, Wsym)
    stat_blk = {i: k for k, b in enumerate(S["robustness"]["static_only_blocks"]) for i in b if i in linked}
    comm = {
        "nodes": linked, "k_blocks": kb,
        "blocks": {i: block_of[i] for i in linked},
        "spectral": {str(k_): {"ari_vs_blocks": v["ari_vs_blocks"], "eigenvalues": v["eigenvalues"],
                               "clusters": [sorted(i for i in linked if v["labels"][i] == c)
                                            for c in sorted(set(v["labels"].values()))]} for k_, v in spec.items()},
        "label_propagation": {"ari_vs_blocks": ari(blk, lp), "n_communities": len(set(lp.values())),
                              "clusters": [sorted(i for i in linked if lp[i] == c) for c in sorted(set(lp.values()))]},
        "spectral_vs_label_propagation": ari(spec[kb]["labels"], lp),
        "cnm_static_only_vs_blocks": ari(blk, stat_blk),
        "modularity_Q_blocks": S["modularity_Q"],
    }
    disagree = []
    for i in linked:
        mates_b = {j for j in linked if blk[j] == blk[i]} - {i}
        mates_s = {j for j in linked if spec[kb]["labels"][j] == spec[kb]["labels"][i]} - {i}
        jac = len(mates_b & mates_s) / max(1, len(mates_b | mates_s))
        disagree.append({"mechanism": i, "block": block_of[i], "jaccard_block_vs_spectral": round(jac, 3)})
    comm["least_stable"] = sorted(disagree, key=lambda r: (r["jaccard_block_vs_spectral"], r["mechanism"]))[:8]

    return {
        "generated_by": "graph_analysis.py --export",
        "inputs": ["out/ledger/subsystems.json", "mechanisms.yaml", "targets.yaml", "out/discrimination-v2/result-fixed.json",
                   "out/NOCHUNKS-R5.txt", "world.py (log writers)", "patterns.py, open_tasks.py, explore_selfconcept.py"],
        "method": __doc__.strip().split("\n\n")[1:9],
        "graph": {"mechanisms": len(ids), "edges_full": len(full), "edges_private": len(private),
                  "edges_all_code": len(allcode), "private_sccs": [len(c) for c in sccs if len(c) > 1],
                  "buses": [b["bus"] for b in S["buses"]]},
        "cones": {
            "held_out": held, "held_out_without_harness": sorted(set(held) - set(held_ok)),
            "targets_without_harness": unmapped_stats, "targets_harness_sealed": sealed_stats, "targets": [tinfo[k] for k in sorted(tinfo)],
            "untestable_static": untestable, "untestable_empirical": untestable_emp,
            "cone_size": {k: {"full": len(tinfo[k]["cone"]), "private": len(tinfo[k]["cone_private"]),
                              "empirical": len(tinfo[k]["cone_empirical"])} for k in held_ok},
            "groups_static": gs, "groups_static_and_empirical": gb, "groups_direct_input": gd, "groups": group_rows,
        },
        "feedback_arc_set": mf,
        "centrality": {"rows": centrality, "spearman": cmp_,
                       "note": "betweenness on distance 1 / strength; focus_score from mechanisms.yaml (influence x "
                               "distance to C5 x open misses)"},
        "code_vs_evidence": {
            "code_no_evidence": code_no_ev,
            "code_no_evidence_counts": {w: sum(1 for r in code_no_ev if r["why"].startswith(w[:12])) for w in
                                        ("no ablation of the source", "the head has no statistic to read",
                                         "tested and silent")},
            "evidence_no_code_pairs": ev_no_code_pairs, "evidence_indirect_only_pairs": ev_indirect,
            "evidence_no_code_statistics": ev_no_code_stats,
            "note_option_elimination": OPTION_ELIMINATION_NOTE,
        },
        "uncertainty": {"node_support": sup, "rule": "support = tier (direct 1, inferred .5, insufficient .25) x "
                        "(rung + 1) / 7; chain score = product of edge strengths x (1 - lowest support on the chain)",
                        "weakest_chain_by_target": {k: tinfo[k]["weakest_chain"] for k in held_ok},
                        "confident_but_weakly_supported": confident[:15], "node_weakest_chain_score": node_chain},
        "communities": comm,
        "phase_blocks": phase_blocks(),
    }


def phase_blocks():
    """The phase blocks from out/ledger/subsystems-phase.json, compacted (None when it has not been exported)."""
    if not PHASE.exists():
        return None
    P = json.load(PHASE.open())
    return {
        "source": "out/ledger/subsystems-phase.json (subsystems.py --phase-split)",
        "rule": P["rule"], "summary": P["summary"],
        "blocks": [{k: b[k] for k in ("id", "label", "size", "units", "mechanisms", "phases", "fewest_cut",
                                      "boundary_summary", "hooks_needed", "harness_feasibility",
                                      "targets_judgeable_alone")}
                   | {"within_edges": len(b["within_edges"]),
                      "within_edges_in_fewest_cut": [f"{e['from']} -> {e['to']}" for e in b["within_edges"]
                                                     if e["in_fewest_cut"]],
                      "boundary_inputs": [{k: x[k] for k in ("variable", "timing", "from_blocks", "drivable_by",
                                                             "data")} for x in b["boundary_inputs"]]}
                   for b in P["blocks"]],
        "block_edges": P["block_edges"],
        "hierarchy_nodes": [{k: n.get(k) for k in ("id", "blocks", "size", "parent", "children", "depth",
                                                   "merge_order", "merge_linkage", "harness_feasibility")}
                            for n in P["hierarchy"]["nodes"]],
        "focus_path": P["hierarchy"]["focus_path"],
    }


# ----------------------------------------------------------------------------------------------- outputs


def rows(R):
    out = []
    C = R["cones"]
    gid = {i: g["group"] for g in C["groups"] for i in g["members"]}
    cen = {r["mechanism"]: r for r in R["centrality"]["rows"]}
    sup = R["uncertainty"]["node_support"]
    wc = R["uncertainty"]["node_weakest_chain_score"]
    PB = R.get("phase_blocks")
    for i in sorted(cen):
        r = cen[i]
        out.append({"record": "node", "id": i, "mechanism": i, "betweenness_private": r["betweenness_private"],
                    "betweenness_full": r["betweenness_full"], "in_strength_private": r["in_strength_private"],
                    "out_strength_private": r["out_strength_private"], "focus_score": r["focus_score"],
                    "untestable": i in C["untestable_static"], "untestable_empirical": i in C["untestable_empirical"],
                    "cone_group": gid.get(i), "support": sup[i], "weakest_chain_score": wc[i],
                    "block": R["communities"]["blocks"].get(i),
                    "phase_blocks": ", ".join(sorted({b["id"] for b in PB["blocks"] if i in b["mechanisms"]}))
                    if PB else None})
    fas = {(r["from"], r["to"]) for r in R["feedback_arc_set"]["weighted"]["cut"]}
    fasu = {(r["from"], r["to"]) for r in R["feedback_arc_set"]["unweighted"]["cut"]}
    drv = {(r["from"], r["to"]): r for k in ("unweighted", "weighted") for r in R["feedback_arc_set"][k]["cut"]}
    cne = {(r["from"], r["to"]): r["why"] for r in R["code_vs_evidence"]["code_no_evidence"]}
    enc = {(r["from"], r["to"]) for r in R["code_vs_evidence"]["evidence_no_code_pairs"]}
    for (a, b), w_ in sorted(R["_private"].items()):
        out.append({"record": "edge", "id": f"{a}>{b}", "from": a, "to": b, "weight": w_,
                    "in_feedback_arc_set": (a, b) in fas, "in_feedback_arc_set_unweighted": (a, b) in fasu,
                    "code_no_evidence": (a, b) in cne, "code_no_evidence_why": cne.get((a, b)),
                    "evidence_no_code": False,
                    # for a cut point: what a harness would drive into the head, and which of those it cannot drive
                    "drive_into_head": ", ".join(drv[(a, b)].get("drive_into_head", [])) if (a, b) in drv else None,
                    "undrivable": ", ".join(drv[(a, b)].get("undrivable", [])) if (a, b) in drv else None})
    for a, b in sorted(enc):
        out.append({"record": "edge", "id": f"{a}>{b}", "from": a, "to": b, "weight": 0,
                    "in_feedback_arc_set": False, "in_feedback_arc_set_unweighted": False,
                    "code_no_evidence": False, "code_no_evidence_why": None, "evidence_no_code": True,
                    "drive_into_head": None, "undrivable": None})
    for t in C["targets"]:
        if t["role"] != "held-out":
            continue
        wcx = t.get("weakest_chain") or {}
        out.append({"record": "target", "id": t["key"], "target": t["key"], "provisional": t.get("provisional"),
                    "passing": t.get("passing"), "cone_members": ", ".join(t.get("cone", [])),
                    "n_cone": len(t.get("cone", [])), "n_cone_private": len(t.get("cone_private", [])),
                    "cone_empirical": ", ".join(t.get("cone_empirical", [])),
                    "input_mechanisms": ", ".join(t.get("input_mechanisms", [])),
                    "weakest_chain": " > ".join(wcx.get("chain", [])), "weakest_chain_score": wcx.get("score")})
    for g in C["groups"]:
        out.append({"record": "group", "id": g["group"], "group": g["group"], "members": ", ".join(g["members"]),
                    "size": g["size"], "n_empirical_subgroups": len(g["empirically_split_into"]),
                    "separating_target": " | ".join(f"{s['mechanism']}: {s['separating_target']}"
                                                    for s in g["separation"])})
    if PB:
        J = lambda v: ", ".join(map(str, v or []))
        step_of = {}
        for p in PB["focus_path"]:
            for b in p["adds_blocks"]:
                step_of.setdefault(b, p["step"])
        parent = {n["id"]: n["parent"] for n in PB["hierarchy_nodes"]}
        for b in PB["blocks"]:
            bs, bi = b["boundary_summary"], b["boundary_inputs"]
            out.append({"record": "phase_block", "id": b["id"], "label": b["label"], "size": b["size"],
                        "units": J(b["units"]), "mechanisms": J(b["mechanisms"]), "phase": J(b["phases"]),
                        "within_edges": b["within_edges"], "fewest_cut": b["fewest_cut"],
                        "within_cut_edges": J(b["within_edges_in_fewest_cut"]),
                        "n_inputs": len(bi), "n_lagged_inputs": bs["by_timing"]["lagged"],
                        "n_same_step_inputs": bs["by_timing"]["same-step"], "n_bus_inputs": bs["by_timing"]["bus"],
                        "n_planted": bs["by_drive"]["planted-state"], "n_schedule": bs["by_drive"]["fixed-schedule"],
                        "n_real_data": bs["by_drive"]["real-data"], "n_undrivable": bs["by_drive"]["none"],
                        "datasets": J(bs["datasets"]),
                        "lagged_inputs": J(sorted({x["variable"] for x in bi if x["timing"] == "lagged"})),
                        "bus_inputs": J(sorted({x["variable"][5:] for x in bi if x["timing"] == "bus"})),
                        "real_data_inputs": J(sorted({f"{x['variable']} ({'/'.join(x['data'])})" for x in bi
                                                      if x["drivable_by"] == "real-data"})),
                        "hooks_needed": J(b["hooks_needed"]), "harness_feasibility": b["harness_feasibility"],
                        "targets": J(b["targets_judgeable_alone"]), "n_targets": len(b["targets_judgeable_alone"]),
                        "parent": parent.get(b["id"]), "focus_step": step_of.get(b["id"])})
        for e in PB["block_edges"]:
            out.append({"record": "phase_edge", "id": f"{e['from']}>{e['to']}", "from": e["from"], "to": e["to"],
                        "timing": e["timing"], "weight": e["weight"], "weight_same_step": e["weight_same_step"],
                        "weight_lagged": e["weight_lagged"], "unit_edges": e["unit_edges"],
                        "vars_same_step": J(e["vars_same_step"]), "vars_lagged": J(e["vars_lagged"])})
        for p in PB["focus_path"]:
            out.append({"record": "phase_focus", "id": f"phase-step-{p['step']:02d}", "step": p["step"],
                        "node": p["node"], "blocks": J(p["blocks"]), "adds_blocks": J(p["adds_blocks"]),
                        "builds_on": J(p["builds_on"]), "size": p["size"], "n_mechanisms": len(p["mechanisms"]),
                        "adds_targets": J(p["adds_targets"]), "n_adds_targets": len(p["adds_targets"]),
                        "boundary_inputs": p["boundary_inputs"], "n_real_data": p["boundary_by_drive"]["real-data"],
                        "n_undrivable": p["boundary_by_drive"]["none"], "datasets": J(p["datasets"]),
                        "harness_feasibility": p["harness_feasibility"], "hooks_needed": J(p["hooks_needed"]),
                        "why": p["why"]})
    return out


def md(R):
    C, F, U, E, M = R["cones"], R["feedback_arc_set"], R["uncertainty"], R["code_vs_evidence"], R["communities"]
    L = ["# Graph analysis of the mechanism graph", "",
         "Generated by `graph_analysis.py --export` from out/ledger/subsystems.json, mechanisms.yaml, targets.yaml and "
         "out/discrimination-v2/result-fixed.json (method in the script's docstring; full record in out/ledger/graph-analysis.json). "
         "Static graph = world.py's code at its defaults; nothing was run.", "",
         f"Graph: {R['graph']['mechanisms']} mechanisms, {R['graph']['edges_full']} base edges "
         f"({R['graph']['edges_private']} private), private SCC sizes {R['graph']['private_sccs']}, "
         f"{len(R['graph']['buses'])} buses.", "",
         "## 1. Target cones", "",
         f"{len(C['held_out'])} held-out targets; {len(C['held_out_without_harness'])} have no harness function "
         f"recorded ({', '.join(C['held_out_without_harness']) or 'none'}).", "",
         f"- (a) In no held-out target's static cone: {', '.join(C['untestable_static']) or 'none'}. "
         f"Moved by no ablation on any held-out target (empirical): {len(C['untestable_empirical'])} "
         f"({', '.join(C['untestable_empirical'])}).",
         f"- (b) Static cone groups: {len(C['groups_static'])} distinct signatures; the largest holds "
         f"{len(C['groups_static'][0])} mechanisms. Adding the ablation evidence gives "
         f"{len(C['groups_static_and_empirical'])} signatures; grouping by direct harness inputs alone (who writes what "
         f"the harness reads) gives {len(C['groups_direct_input'])}.", ""]
    for g in C["groups"]:
        L.append(f"  - {g['group']} ({g['size']}): {', '.join(g['members'])}; in the cones of "
                 f"{len(g['in_cones_of'])} held-out targets; ablations split it into {len(g['empirically_split_into'])}")
    L += ["", "- (c) What would separate them (per member, in the JSON); members writing no world attribute: " +
          ", ".join(s["mechanism"] for g in C["groups"] for s in g["separation"] if not s["writes"]), "",
          "## 2. Minimum feedback arc set (private graph)", "",
          f"Exact ({F['method']}). Weighted: cut {F['weighted']['n_cut']} of {F['weighted']['edges_total']} edges, "
          f"weight {F['weighted']['weight_cut']} of {F['weighted']['weight_total']}. Fewest links: "
          f"{F['unweighted']['n_cut']}.", "", "| cut (weighted) | weight | drive into the head | undrivable |",
          "|---|---|---|---|"]
    for r in F["weighted"]["cut"][:20]:
        L.append(f"| {r['from']} -> {r['to']} | {r['weight']} | {', '.join(r['drive_into_head'][:4])} | "
                 f"{', '.join(r['undrivable'][:3]) or '-'} |")
    if len(F["weighted"]["cut"]) > 20:
        L.append(f"| ... {len(F['weighted']['cut']) - 20} more in the JSON | | | |")
    sp = R["centrality"]["spearman"]
    L += ["", "## 3. Centrality", "",
          f"Spearman with focus_score: betweenness private {sp['betweenness_private_vs_focus']}, full "
          f"{sp['betweenness_full_vs_focus']}; out-strength private {sp['out_strength_private_vs_focus']}. "
          f"Private vs full betweenness {sp['betweenness_private_vs_full']}.", "",
          "| mechanism | betweenness private | full | out-strength private | focus (rank) |", "|---|---|---|---|---|"]
    for r in R["centrality"]["rows"][:10]:
        L.append(f"| {r['mechanism']} | {r['betweenness_private']} | {r['betweenness_full']} | "
                 f"{r['out_strength_private']} | {r['focus_score']} ({r['rank_focus']}) |")
    cnt = E["code_no_evidence_counts"]
    L += ["", "## 4. Code against evidence", "",
          f"Private code edges no ablation sees: {len(E['code_no_evidence'])} ({cnt}).",
          f"Ablation moves with no direct code edge (indirect only): {E['evidence_indirect_only_pairs']}; with no code "
          f"path at all: {len(E['evidence_no_code_pairs'])}.",
          f"Target statistics moved by an ablation whose mechanism is outside the statistic's all-code cone: "
          f"{len(E['evidence_no_code_statistics'])} (to check):", ""]
    for r in E["evidence_no_code_statistics"][:25]:
        L.append(f"- {r['target']} ({r['role']}) moved by {r['mechanism']} z {r['z']}; harness {r['harness']}")
    L += ["", E["note_option_elimination"]]
    wi = defaultdict(list)
    for t in C["targets"]:
        if t["role"] == "held-out" and t.get("weakest_input"):
            wi[t["weakest_input"]].append(t["key"])
    L += ["", "## 5. Weakest-supported chains", "",
          "Least supported direct input per held-out target: " +
          "; ".join(f"{m} ({len(v)})" for m, v in sorted(wi.items(), key=lambda kv: -len(kv[1]))) + ".", "",
          "| target | passing | chain | strength | weakest (support) | score |", "|---|---|---|---|---|---|"]
    for k, c in sorted(U["weakest_chain_by_target"].items(), key=lambda kv: -(kv[1] or {}).get("score", 0)):
        if c:
            L.append(f"| {k} | {'yes' if c['target_passing'] else 'no'} | {' > '.join(c['chain'])} | {c['strength']} | "
                     f"{c['weakest']} ({c['min_support']}) | {c['score']} |")
    L += ["", "## 6. Community stability", "",
          f"Blocks (CNM) against spectral at k = {M['k_blocks']}: ARI {M['spectral'][str(M['k_blocks'])]['ari_vs_blocks']}; "
          f"label propagation {M['label_propagation']['ari_vs_blocks']} ({M['label_propagation']['n_communities']} "
          f"communities); spectral vs label propagation {M['spectral_vs_label_propagation']}; CNM on the static graph "
          f"alone vs the blocks {M['cnm_static_only_vs_blocks']}. Spectral at other k: " +
          ", ".join(f"k={k}: {v['ari_vs_blocks']}" for k, v in M["spectral"].items()) + ".", "",
          "Least stable members (Jaccard of block mates vs spectral mates): " +
          ", ".join(f"{r['mechanism']} {r['jaccard_block_vs_spectral']}" for r in M["least_stable"]), ""]
    PB = R.get("phase_blocks")
    if PB:
        s = PB["summary"]
        L += ["", "## 6b. Phase blocks (the isolation units)", "",
              f"From `subsystems.py --phase-split` (out/ledger/subsystems-phase.json; rule in phase_split()'s "
              f"docstring). {s['units']} (mechanism, step phase) units, {s['same_step_edges']} same-step and "
              f"{s['lagged_edges']} lagged causal edges; {s['blocks']} blocks, multi-unit sizes "
              f"{s['multi_unit_blocks']}; {s['within_block_edges']} same-step edges inside blocks, "
              f"{s['fewest_within_cut']} of them the fewest whose lag breaks every simultaneous loop.", "",
              "| block | units | lagged / same-step / bus inputs | real-data drivers | feasibility | targets alone |",
              "|---|---|---|---|---|---|"]
        for b in PB["blocks"]:
            if b["size"] > 1:
                t_ = b["boundary_summary"]["by_timing"]
                L.append(f"| {b['id']} {b['label']} | {b['size']} | {t_['lagged']} / {t_['same-step']} / {t_['bus']} | "
                         f"{', '.join(b['boundary_summary']['datasets']) or '-'} | {b['harness_feasibility']} | "
                         f"{', '.join(b['targets_judgeable_alone']) or '-'} |")
        L += ["", "Focus path over blocks: " + "; ".join(
            f"{p['step']}. {p['node']} ({p['size']} units, +{len(p['adds_targets'])} targets)"
            for p in PB["focus_path"]) + "."]
    tangle = HERE / "out" / "ledger" / "tangle-classification.json"
    if tangle.exists():  # section 7 is tangle_classification.py's; keep it when this file is regenerated
        import tangle_classification as TC
        L += ["", TC.audit_section(json.load(tangle.open())).rstrip("\n")]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", action="store_true")
    ap.add_argument("--rows")
    a = ap.parse_args()
    R = analyse()
    S = json.load(SUB.open())
    priv = {}
    for e in S["edges_static"]:
        if e.get("private") and e["from"] != e["to"]:
            w_ = sum(1.0 if v.startswith("w.") else 0.5 for v in e.get("private_vars") or [])
            if w_ > 0:
                priv[(e["from"], e["to"])] = w_
    if a.rows:
        R["_private"] = priv
        rr = rows(R)
        del R["_private"]
        Path(a.rows).write_text(json.dumps(rr, ensure_ascii=False, sort_keys=True))
        print(f"{a.rows}: {len(rr)} rows")
    if a.export:
        OUT.write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
        AUDIT.parent.mkdir(parents=True, exist_ok=True)
        AUDIT.write_text(md(R))
        print(OUT)
        print(AUDIT)
    if not a.rows:
        print(md(R))


if __name__ == "__main__":
    main()
