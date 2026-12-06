"""
Rig 1, the wind tunnel (PLAYBOOK 5d): one phase block of world.py run alone, its boundary inputs driven, the rest of the
model held fixed, judged against a target of its own (4 Nov 2026; decision made phase blocks the isolation unit).

A phase block (out/ledger/subsystems-phase.json) is a set of (mechanism, step phase) units. Its code is a SLICE of
world.py: the statements its units own, as one or more contiguous SEGMENTS of one function, named here by anchor lines
(the first line of the first and last statement of each segment; an anchor that stops matching exactly one statement
fails loudly, so the slice cannot drift silently from world.py). The driver never copies a formula: it compiles the
segment's own source from world.py and runs it.

What a segment reads that it did not compute is a boundary input: a local of the enclosing function (the step's state
at that line), a world attribute it reads but does not write, and the random stream. What it writes on the world is
its STORE (found from the code: `w.<attr>[...] =`, augmented assignment, `np.add.at(w.<attr>, ...)`). A store the rest
of the model also writes (a lesson resets w.half) gets those outside writes as another boundary input.

Two ways to drive the boundary:

  replay    the full simulator runs (patterns.py on a spent seed) with world.py's enclosing function re-compiled with a
            probe before and after each segment (the probe only reads locals(); a run with probes is the run without).
            At the probe the tunnel copies the segment's input locals, the world attributes it reads and the random
            stream's state from the live run, runs the segment on its OWN copy of the stores, and after the live run
            has executed the same lines compares the two. Outside writes to a store (cells the live run changed
            between two of the block's own calls) are replayed into the tunnel's copy and counted. Several tunnels can
            ride one live world: the byte-identity tunnel (world.py's constants), a planted perturbation (one constant
            of the segment scaled by 1.01; it must NOT match, or the check is blind) and the block's null world.
  schedule  no live world: a stated schedule supplies the input locals step by step (Tunnel.step), over a base world
            that holds every non-store attribute fixed.

    python3 windtunnel_block.py --check                    slices resolve; list each block's stores, inputs, coverage
    python3 windtunnel_block.py --run --seed S [--n N]     one instrumented full run: identity, perturbation and null
                                                           tunnels for every block, the block tests; JSON to --out
    python3 windtunnel_block.py --report <json>...         the per-block verdicts over seeds (rules: traces/windtunnel_<block>.md)

Rules per block (target, pass rule, null world) are written before the runs in traces/windtunnel_<block>.md, and are
mirrored in RULES below. Uses spent seeds only. Reads no corpus and nothing unpublished.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import sys
import textwrap
import time
import weakref
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WORLD_PY = HERE / "world.py"
sys.path.insert(0, str(HERE))

# --------------------------------------------------------------------------------------------- block slices
# fn: the world.py function (first top-level def of that name) holding the block's statements; segments: (first, last)
# anchor, each the stripped first line (prefix) of a statement in one body list; install: the module name the run
# calls the function by. units: the block's units in out/ledger/subsystems-phase.json. perturb: the planted 1.01
# scaling of a constant the segment reads directly. null: the block's null world (constants the segment reads).
# Block ids are the 4 Nov phase ledger's; the 5 Nov re-split renumbered them (B08 -> B05, B48 -> B37, chunking's
# unit -> B47): see traces/windtunnel_rig1.md. The slices are named by code, so they did not change.
BLOCKS = {
    "B08": dict(fn="space", install="space",
                segments=[("last = w.last_prac[i, k]", "if new.any():")],
                units=["memory-forgetting @ P4 attempt: learning", "spacing @ P4 attempt: learning"],
                perturb={"SP_G2": 1.01}, null={"SP_G2": 0.0, "SP_FAIL": 1.0}),
    "B07": dict(fn="attempt", install="_attempt_direct",
                segments=[("far = y[is_short] & r & (w.item_dist[item[is_short]] > 0)", "w.span[i[far], k[far]] +="),
                          ("found = w.disc[i, e]", "w.last_fail[i, e] = ~y[m]")],
                units=["chunking @ P4 attempt: learning", "transfer-span @ P4 attempt: learning"],
                perturb={"TAKEOVER": 1.01}, null={"DISC_H0": 0.0}),
    "B48": dict(fn="attempt", install="_attempt_direct",
                segments=[("q_now = min(PER_DOMAIN - 1, w.day // DAYS_PER_COMP)", "if learn and not GUESS_NO_RETRIEVAL:"),
                          ("if GUESS_NO_RETRIEVAL:", "if GUESS_NO_RETRIEVAL:")],
                units=["discrimination @ P3 attempt: response"],
                perturb={"DISC_G": 1.01}, null={"DISC_G": 0.0}),
}

# Blocks driven only by a schedule (no replay test inside patterns.py's run), each with its own driver and rules.
# "B55+B58": effort-state's day-close persistence (B55, P5 day close) and weekly engagement (B58, P6 weekly) in
# school_day, driven on a real corpus's learner calendar and read by that corpus's estimator (candidate;
# driver and rules: traces/effort_state_rig.py, traces/effort_state_rig.md).
SCHEDULE_BLOCKS = {
    "B55+B58": dict(fn="school_day", install="school_day",
                    segments=[("phi = 0.5 ** (1 / (STATE_HL_SHORT or EFF_HALF))", "w.state = phi * w.state"),
                              ("phi_e = 0.5 ** (1 / ENGAGE_HALF_LIFE)", "w.engage = phi_e * w.engage")],
                    units=["effort-state @ P5 day close", "effort-state @ P6 weekly"],
                    perturb={"STATE_SD": 1.01}, null={"STATE_SD": 0.0, "ENGAGE_SD": 0.0}),
}

# Pre-stated rules (traces/windtunnel_<block>.md, committed before the runs). "none" = no target of its own.
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
RULES = {
    "B08": {"targets": [], "verdict_if_no_target": "NO ISOLATED TEST POSSIBLE"},
    "B07": {"targets": _SB.restore("model/windtunnel_block.py:RULES/B07/targets", {}),
            "report_only": ["T1_dip_share"]},
    "B48": {"targets": _SB.restore("model/windtunnel_block.py:RULES/B48/targets", {"IL1_d1": [0.2, 0.7]})},
}


def _source():
    return WORLD_PY.read_text()


def _fn_def(tree, name):
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name == name:
            return n
    raise KeyError(name)


def _find_body(node, anchor, lines):
    """(body list, index) of the one statement under node whose first source line starts with anchor."""
    hits = []
    for parent in ast.walk(node):
        for field in ("body", "orelse", "finalbody"):
            body = getattr(parent, field, None)
            if not isinstance(body, list):
                continue
            for j, s in enumerate(body):
                if isinstance(s, ast.stmt) and lines[s.lineno - 1].strip().startswith(anchor):
                    hits.append((parent, field, j, s))
    if len(hits) != 1:
        raise ValueError(f"anchor {anchor!r} matches {len(hits)} statements (need exactly 1)")
    return hits[0]


class Segment:
    def __init__(self, block, idx, fdef, lines, first, last):
        p1, f1, j1, s1 = _find_body(fdef, first, lines)
        p2, f2, j2, s2 = _find_body(fdef, last, lines)
        if p1 is not p2 or f1 != f2 or j2 < j1:
            raise ValueError(f"{block} segment {idx}: anchors not in one body list in order")
        self.block, self.idx, self.parent, self.field = block, idx, p1, f1
        self.j1, self.j2 = j1, j2
        self.stmts = getattr(p1, f1)[j1:j2 + 1]
        self.lo, self.hi = self.stmts[0].lineno, self.stmts[-1].end_lineno
        self.text = textwrap.dedent("\n".join(lines[self.lo - 1:self.hi]))
        self.code = compile(self.text, f"{WORLD_PY}:{self.lo}-{self.hi}", "exec")
        loads, stores, wstores, wreads = set(), set(), set(), set()
        for s in self.stmts:
            for n in ast.walk(s):
                if isinstance(n, ast.Name):
                    (loads if isinstance(n.ctx, ast.Load) else stores).add(n.id)
                if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == "w":
                    wreads.add(n.attr)
                if isinstance(n, (ast.Assign, ast.AugAssign)):
                    for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                        base = t.value if isinstance(t, ast.Subscript) else t
                        if isinstance(base, ast.Attribute) and isinstance(base.value, ast.Name) and base.value.id == "w":
                            wstores.add(base.attr)
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "at"
                        and n.args and isinstance(n.args[0], ast.Attribute) and isinstance(n.args[0].value, ast.Name)
                        and n.args[0].value.id == "w"):
                    wstores.add(n.args[0].attr)
        self.loads, self.assigned = loads, stores
        self.world_stores = wstores
        self.world_reads = wreads - wstores - {"rng"}
        self.draws = "rng" in wreads


class Block:
    def __init__(self, bid, spec, src=None):
        src = src or _source()
        lines = src.splitlines()
        tree = ast.parse(src)
        self.id, self.spec = bid, spec
        self.fdef = _fn_def(tree, spec["fn"])
        self.segments = [Segment(bid, i, self.fdef, lines, a, b) for i, (a, b) in enumerate(spec["segments"])]
        self.stores = sorted(set().union(*[s.world_stores for s in self.segments]))
        self.world_reads = sorted(set().union(*[s.world_reads for s in self.segments]) - set(self.stores))
        self.draws = any(s.draws for s in self.segments)

    def coverage(self):
        """Which of the block's tagged statements (tangle_classification at phase grain) lie inside the slice."""
        import tangle_classification as TC
        an, stmts, _ = TC.rebuild()
        st = TC.Structure(an, stmts)
        want = {tuple(u.split(" @ ")) for u in self.spec["units"]}
        tagged = sorted({(s.fn, s.line) for i, s in enumerate(stmts) if s.active
                         for m in s.tags for p in TC.phase(st, i) if (m, p) in want})
        inside = [t for t in tagged if any(seg.lo <= t[1] <= seg.hi for seg in self.segments)
                  or (t[0] != self.spec["fn"] and t[0] in self._called())]
        return tagged, inside

    def _called(self):
        out = set()
        for seg in self.segments:
            for s in seg.stmts:
                for n in ast.walk(s):
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
                        out.add(n.func.id)
        return out


# --------------------------------------------------------------------------------------------- tunnels

def _same(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape:
        return False, float("inf")
    if a.dtype.kind in "fc" or b.dtype.kind in "fc":
        af, bf = a.astype(float), b.astype(float)
        both_nan = np.isnan(af) & np.isnan(bf)
        d = np.where(both_nan, 0.0, np.abs(af - bf))
        return bool(np.all(d <= 1e-12 * np.maximum(1.0, np.abs(bf)))), float(np.nanmax(d)) if d.size else 0.0
    return bool(np.array_equal(a, b)), float(np.sum(a != b))


def _diff_mask(a, b):
    if a.dtype.kind in "fc":
        return ~((a == b) | (np.isnan(a) & np.isnan(b)))
    return a != b


class Shim:
    """The world as the segment sees it: the tunnel's own stores and random stream, every other attribute from `base`
    (the live world under replay; a fixed world under a schedule)."""

    def __init__(self, base, stores, rng):
        object.__setattr__(self, "_base", base)
        object.__setattr__(self, "_stores", stores)
        object.__setattr__(self, "rng", rng)

    def __getattr__(self, name):
        st = object.__getattribute__(self, "_stores")
        if name in st:
            return st[name]
        return getattr(object.__getattribute__(self, "_base"), name)

    def __setattr__(self, name, value):
        st = object.__getattribute__(self, "_stores")
        if name not in st:
            raise AttributeError(f"segment wrote w.{name}, which is not a store of the block")
        st[name] = value


def _copy_rng(g):
    c = np.random.Generator(type(g.bit_generator)())
    c.bit_generator.state = g.bit_generator.state
    return c


class Tunnel:
    def __init__(self, block, name, world, consts=None, local_overrides=None, identity=True, on_post=None, rng=None):
        import world as W
        self.block, self.name, self.identity = block, name, identity
        self.G = dict(W.__dict__)
        self.consts = dict(consts or {})
        for k, f in self.consts.items():
            self.G[k] = type(W.__dict__[k])(f)
        self.local_overrides = dict(local_overrides or {})
        self.stores = {a: np.array(getattr(world, a), copy=True) for a in block.stores}
        self.ref = {a: np.array(getattr(world, a), copy=True) for a in block.stores}  # live store after its last block call
        self.own_rng = rng  # a schedule tunnel's own stream; replay copies the live stream at each segment
        self.on_post = on_post
        self.carry = {}
        self.stats = dict(calls=0, outside_cells=0, store_mismatch_calls=0, store_max_diff=0.0, output_mismatch_calls=0,
                          output_max_diff=0.0, mismatched_names=set())

    # replay ----------------------------------------------------------------------------------------------------
    def pre(self, seg, loc, frame_id):
        live = loc["w"]
        for a in self.block.stores:
            la = getattr(live, a)
            m = _diff_mask(la, self.ref[a])
            if m.any():  # outside writes since the block last ran: a boundary input, replayed
                self.stores[a][m] = la[m]
                self.stats["outside_cells"] += int(m.sum())
        carry = self.carry.get(frame_id, {}) if seg.idx > 0 else {}
        L = {}
        for n in seg.loads:
            if n in carry:
                L[n] = carry[n]
            elif n in loc:
                v = loc[n]
                L[n] = np.array(v, copy=True) if isinstance(v, np.ndarray) else v
        L.update(self.local_overrides)
        L["w"] = Shim(live, self.stores, _copy_rng(live.rng))
        exec(seg.code, self.G, L)
        self._pending = (seg, L, frame_id, carry)

    def post(self, seg, loc, frame_id):
        seg_p, L, fid, carry = self._pending
        assert seg_p is seg and fid == frame_id
        live = loc["w"]
        self.stats["calls"] += 1
        if self.identity:
            bad = False
            for n in sorted(seg.assigned):
                if n in L and n in loc:
                    ok, d = _same(L[n], loc[n])
                    if not ok:
                        bad = True
                        self.stats["mismatched_names"].add(n)
                        self.stats["output_max_diff"] = max(self.stats["output_max_diff"], d)
            self.stats["output_mismatch_calls"] += bad
        sbad = False
        for a in self.block.stores:
            ok, d = _same(self.stores[a], getattr(live, a))
            if not ok:
                sbad = True
                self.stats["store_max_diff"] = max(self.stats["store_max_diff"], d)
            self.ref[a] = np.array(getattr(live, a), copy=True)
        self.stats["store_mismatch_calls"] += sbad
        new_carry = dict(carry)
        new_carry.update({k: L[k] for k in seg.assigned if k in L})  # only what the block itself computed
        if seg.idx + 1 < len(self.block.segments):
            self.carry = {frame_id: new_carry}
        else:
            self.carry = {}
        if self.on_post:
            self.on_post(self, seg, live, L)

    # schedule --------------------------------------------------------------------------------------------------
    def step(self, seg_idx, base, locals_):
        """Run segment seg_idx on the tunnel's stores with stated input locals over a fixed base world."""
        seg = self.block.segments[seg_idx]
        L = dict(locals_)
        L.update(self.local_overrides)
        L["w"] = Shim(base, self.stores, self.own_rng)
        exec(seg.code, self.G, L)
        self.stats["calls"] += 1
        return L

    def summary(self):
        s = dict(self.stats)
        s["mismatched_names"] = sorted(s["mismatched_names"])
        s["identical"] = s["calls"] > 0 and s["store_mismatch_calls"] == 0 and s["output_mismatch_calls"] == 0
        s["consts"] = self.consts
        s["local_overrides"] = {k: v for k, v in self.local_overrides.items()}
        return s


class Registry:
    """Tunnels per live world (a harness branch is a different world and gets only the tunnels registered on it)."""

    def __init__(self):
        self.by_world = {}  # id(world) -> (weakref, {block id: [tunnels]})

    def add(self, world, tunnel):
        k = id(world)
        if k not in self.by_world or self.by_world[k][0]() is not world:
            self.by_world[k] = (weakref.ref(world), {})
        self.by_world[k][1].setdefault(tunnel.block.id, []).append(tunnel)
        return tunnel

    def tunnels(self, world, bid):
        e = self.by_world.get(id(world))
        if not e or e[0]() is not world:
            return []
        return e[1].get(bid, [])


REG = Registry()
_INSTALLED = {}


def install(blocks):
    """Re-compile each enclosing function with a probe around every segment and install it in world.py's namespace."""
    import world as W
    src = _source()
    by_fn = {}
    for b in blocks:
        by_fn.setdefault((b.spec["fn"], b.spec["install"]), []).append(b)
    for (fn, inst), bs in by_fn.items():
        tree = ast.parse(src)
        fdef = _fn_def(tree, fn)
        lines = src.splitlines()
        inserts = []
        for b in bs:
            for seg in b.segments:
                p, f, j1, _ = _find_body(fdef, b.spec["segments"][seg.idx][0], lines)
                _, _, j2, _ = _find_body(fdef, b.spec["segments"][seg.idx][1], lines)
                inserts.append((p, f, j1, j2, b.id, seg.idx))
        # insert from the back of each body so indices stay valid
        for p, f, j1, j2, bid, si in sorted(inserts, key=lambda t: (id(t[0]), t[1], -t[2])):
            body = getattr(p, f)
            anchor = body[j1]
            mk = lambda when: ast.copy_location(ast.Expr(ast.Call(func=ast.Name("__wt_probe__", ast.Load()), args=[
                ast.Constant(bid), ast.Constant(si), ast.Constant(when),
                ast.Call(func=ast.Name("locals", ast.Load()), args=[], keywords=[])], keywords=[])), anchor)
            body.insert(j2 + 1, mk("post"))
            body.insert(j1, mk("pre"))
        ast.fix_missing_locations(tree)
        mod = ast.Module(body=[fdef], type_ignores=[])
        ns = {}
        exec(compile(mod, str(WORLD_PY), "exec"), W.__dict__, ns)
        _INSTALLED[inst] = W.__dict__[inst]
        W.__dict__[inst] = ns[fn]
    W.__dict__["__wt_probe__"] = _probe
    _BLOCKS.update({b.id: b for b in blocks})


def uninstall():
    import world as W
    for k, v in _INSTALLED.items():
        W.__dict__[k] = v
    _INSTALLED.clear()


_BLOCKS = {}


def _probe(bid, si, when, loc):
    live = loc.get("w")
    ts = REG.tunnels(live, bid)
    if not ts:
        return
    seg = _BLOCKS[bid].segments[si]
    fid = id(sys._getframe(1))
    for t in ts:
        (t.pre if when == "pre" else t.post)(seg, loc, fid)


# --------------------------------------------------------------------------------------------- the block tests

def chunk_day_tracker(t, seg, live, L):
    """B07: the day the tunnel's own pK first reaches .5 (world.py's day-close rule, read from the tunnel's stores)."""
    if seg.idx != 1:
        return
    if not hasattr(t, "chunk_day"):
        t.chunk_day = np.full(t.stores["pK"].shape, -1, np.int32)
    new = (t.stores["pK"] >= 0.5) & (t.chunk_day < 0)
    t.chunk_day[new] = live.day


def il_block(w, blocks):
    """B48 on IL1's own schedule (patterns.il_interleaving: same arms, sequences, lessons and test forms), with the rest
    of the model held fixed: the live branch practises with learn=False (no theta, stability, spacing, familiarity or
    span change, no attribution), so the only state the practice moves is the tunnel's discrimination store, driven
    by the live attempt's boundary inputs (who chooses, the neighbours in reach, the random stream). The test is
    world.py's own test_score on the held-fixed branch with the tunnel's store put in."""
    import patterns as P
    import world as W
    b = W.branch(w)
    a = P.arms(b, 6112)
    rng = np.random.default_rng(6113)
    sets = [(W.CHESS, [W.comp(W.CHESS, q) for q in range(4)]), (W.TYPING, [W.comp(W.TYPING, q) for q in range(4)])]
    every = np.arange(W.N_LEARNERS)
    blk = blocks["B48"]
    tun = {name: REG.add(b, Tunnel(blk, name, b, consts=c, local_overrides={"learn": True}, identity=False))
           for name, c in (("block", {}), ("null", blk.spec["null"]))}
    for d, ks in sets:
        for k in ks:
            W.case_lesson(b, every, k, "tell")
        blocked = np.repeat(ks, 6)
        mixed = rng.permutation(blocked)
        for t in range(len(blocked)):
            for arm, seq in ((True, mixed), (False, blocked)):
                who = np.flatnonzero(a == arm)
                W.attempt(b, who, d, np.full(len(who), seq[t]), np.full(len(who), -1), help_ok=False,
                          cued=np.full(len(who), not arm), fmt="cr", sel_hi=3, log=False, learn=False)
    cal = W.calendar(b.day)
    out = {}
    for name, t in tun.items():
        c = W.branch(b)
        c.discrim = t.stores["discrim"].copy()
        W.decay_to(c, cal + 1)
        scores = []
        for j, (d, ks) in enumerate(sets):
            y, kk = W.test_score(c, d, comps=ks, n_items=40, form=6114 + j, raw=True)
            scores.append(y.mean(1))
        s = np.mean(scores, 0)
        out[name] = {"IL1_d1": float((s[a].mean() - s[~a].mean()) / s.std(ddof=1)),
                     "discrim_gain_interleaved": float((t.stores["discrim"] - b.discrim)[a].mean()),
                     "discrim_gain_blocked": float((t.stores["discrim"] - b.discrim)[~a].mean()),
                     "calls": t.stats["calls"]}
    return out


def run(seed, n=None, out=None):
    """One instrumented patterns.py run on a spent seed: replay tunnels on the main world for every block, B48's IL1
    test at day 300, B07's P10 and T1 from the tunnel's chunk days."""
    if n:
        os.environ["OVERRIDE"] = ",".join(filter(None, [os.environ.get("OVERRIDE", ""), f"N_LEARNERS={n}"]))
    tag = f"wtblock-s{seed}-{os.getpid()}"
    os.environ["TAG"] = tag
    import world as W
    import patterns as P
    blocks = {k: Block(k, v) for k, v in BLOCKS.items()}
    install(list(blocks.values()))
    res = {"seed": seed, "n": W.N_LEARNERS, "blocks": {}, "tests": {}}
    main_tunnels = {}
    build0 = W.build

    def build(s=0):
        w = build0(s)
        for bid, b in blocks.items():
            on_post = chunk_day_tracker if bid == "B07" else None
            ts = [Tunnel(b, "identity", w, on_post=on_post),
                  Tunnel(b, "perturbed", w, consts={k: W.__dict__[k] * f for k, f in b.spec["perturb"].items()}),
                  Tunnel(b, "null", w, consts=b.spec["null"], identity=False, on_post=on_post)]
            main_tunnels[bid] = ts
            for t in ts:
                REG.add(w, t)
        return w
    W.build = build
    il0, p100, t10 = P.il_interleaving, P.p10_chunks, P.t1_transitions

    def il(w):
        r = il0(w)
        res["tests"]["B48"] = {"integrated": {"IL1_d1": r.get("IL1_d1")}, **il_block(w, blocks)}
        return r

    def p10(lg, w):
        r = p100(lg, w)
        t = res["tests"].setdefault("B07", {"integrated": {}})
        t["integrated"].update({k: r[k] for k in ("P10_spurt", "P10_var_ratio", "P10_events")})
        for tn in main_tunnels["B07"]:
            if hasattr(tn, "chunk_day"):
                v = Shim(w, {"chunk_day": tn.chunk_day}, None)
                rr = p100(lg, v)
                t.setdefault(tn.name, {}).update({k: rr[k] for k in ("P10_spurt", "P10_var_ratio", "P10_events")})
                t[tn.name]["chunk_day_identical"] = bool(np.array_equal(tn.chunk_day, w.chunk_day))
        return r

    def t1(lg, w):
        r = t10(lg, w)
        t = res["tests"].setdefault("B07", {"integrated": {}})
        t["integrated"].update({k: r[k] for k in ("T1_dip_share", "T1_events")})
        for tn in main_tunnels["B07"]:
            if tn.name in ("identity", "null"):
                v = Shim(w, {"disc_n": tn.stores["disc_n"]}, None)
                rr = t10(lg, v)
                t.setdefault(tn.name, {}).update({k: rr[k] for k in ("T1_dip_share", "T1_events")})
        return r
    P.il_interleaving, P.p10_chunks, P.t1_transitions = il, p10, t1
    t0 = time.time()
    sys.argv = ["patterns.py", "--seed", str(seed)]
    P.main()
    res["seconds"] = round(time.time() - t0)
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    if f.exists():  # the instrumented run's own patterns output: kept beside the tunnel result, not in out/
        full = json.loads(f.read_text())
        res["integrated_stats"] = {k: full["stats"].get(k) for k in ("IL1_d1", "P10_spurt", "P10_var_ratio", "T1_dip_share")}
        dest = Path(out).with_suffix(".patterns.json") if out else None
        if dest:
            dest.write_text(f.read_text())
        f.unlink()
    for bid, ts in main_tunnels.items():
        res["blocks"][bid] = {t.name: t.summary() for t in ts}
    W.build = build0
    uninstall()
    if out:
        Path(out).write_text(json.dumps(res, indent=1, default=lambda x: sorted(x) if isinstance(x, set) else float(x)))
    return res


# --------------------------------------------------------------------------------------------- verdicts

def inside(x, band):
    return bool(x is not None and np.isfinite(x) and band[0] <= x <= band[1])


def report(paths):
    rs = [json.loads(Path(p).read_text()) for p in paths]
    seeds = [r["seed"] for r in rs]
    out = {"seeds": seeds, "n": sorted({r["n"] for r in rs}), "blocks": {}}
    for bid in BLOCKS:
        ident = all(r["blocks"][bid]["identity"]["identical"] for r in rs)
        seen = all(not r["blocks"][bid]["perturbed"]["identical"] for r in rs)
        rec = {"byte_identity": ident, "perturbation_detected": seen,
               "identity": [r["blocks"][bid]["identity"] for r in rs],
               "perturbed": [{k: r["blocks"][bid]["perturbed"][k] for k in ("calls", "store_mismatch_calls", "output_mismatch_calls")} for r in rs]}
        rule = RULES[bid]
        if not rule["targets"]:
            rec["verdict"] = rule["verdict_if_no_target"]
        else:
            per, null_in, block_in = {}, [], []
            for k, band in rule["targets"].items():
                arm = "block" if bid == "B48" else "identity"
                vals = [r["tests"][bid][arm][k] for r in rs]
                nulls = [r["tests"][bid]["null"][k] for r in rs]
                integ = [r["tests"][bid]["integrated"].get(k) for r in rs]
                m = float(np.nanmean(vals)) if np.isfinite(vals).any() else float("nan")
                mn = float(np.nanmean(nulls)) if np.isfinite(nulls).any() else float("nan")
                per[k] = {"band": band, "block": vals, "block_mean": m, "null": nulls, "null_mean": mn,
                          "integrated": integ, "block_in_band": inside(m, band), "null_in_band": inside(mn, band)}
                block_in.append(inside(m, band))
                null_in.append(inside(mn, band))
            rec["targets"] = per
            for k in rule.get("report_only", []):
                rec.setdefault("report_only", {})[k] = {
                    "block": [r["tests"][bid]["identity"].get(k) for r in rs],
                    "null": [r["tests"][bid]["null"].get(k) for r in rs]}
            if not (ident and seen):
                rec["verdict"] = "INSTRUMENT FAILED (byte identity or perturbation detection)"
            elif all(block_in) and not any(null_in):
                rec["verdict"] = "PASS"
            elif any(null_in):
                rec["verdict"] = "FAIL (null world passes: the target cannot see the block)"
            else:
                rec["verdict"] = "FAIL"
        out["blocks"][bid] = rec
    return out


def check():
    blocks = {k: Block(k, v) for k, v in {**BLOCKS, **SCHEDULE_BLOCKS}.items()}
    for bid, b in blocks.items():
        tagged, inside_ = b.coverage()
        print(f"{bid} ({b.spec['fn']}): segments " + ", ".join(f"{s.lo}-{s.hi}" for s in b.segments)
              + f"; stores {b.stores}; world reads {b.world_reads}; draws {b.draws}")
        print(f"   tagged statements in the block's units: {len(tagged)}, inside the slice {len(inside_)}; outside: "
              + ", ".join(f"{f}:{l}" for f, l in tagged if (f, l) not in inside_))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n", type=int, default=None)
    ap.add_argument("--out")
    ap.add_argument("--report", nargs="+")
    ap.add_argument("--write", help="write the --report result to this JSON path")
    a = ap.parse_args(argv)
    if a.check:
        return check()
    if a.run:
        if a.seed not in (0, 1, 2):
            raise SystemExit("spent seeds only (0-2)")
        r = run(a.seed, a.n, a.out)
        print(json.dumps({b: {t: v["identical"] for t, v in r["blocks"][b].items()} for b in r["blocks"]}),
              json.dumps(r["tests"], default=float))
        return 0
    if a.report:
        rep = report(a.report)
        txt = json.dumps(rep, indent=1, default=float)
        if a.write:
            Path(a.write).write_text(txt + "\n")
        print(txt)
        return 0
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
