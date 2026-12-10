"""
The whole-learner simulator's subsystem map (David, 4 Nov 2026: "how self-contained parts of the system are (holons)
... subsystems with fewer dependencies we can get right before integrating them"). PLAYBOOK §5b, "Validation
hierarchy".

Four layers, all from files already in the repo; nothing is run and no corpus is read.

1. **Static graph** (world.py, parsed with `ast`; world.py is imported only for its switch values). Each statement of
   each function is tagged with the mechanisms it belongs to, from three sources:
   - a constant in the mechanism's `certainty.support.constant_names` (mechanisms.yaml; names checked against
     constants.yaml);
   - a world.py line range in the mechanism's `certainty.equation` (written 4 Nov against the current lines;
     `current_form` is not used, since its lines predate the 3 Nov re-sync and many have drifted);
   - a function the equation names, when the function is at most SMALL_FN lines (a 260-line `attempt` is tagged
     statement by statement, never whole).
   Every statement reads and writes variables: world attributes (`w.<attr>` and `self.<attr>`, per-learner arrays
   included; subscript stores and in-place mutators such as `np.add.at` count as writes), function-local names, a
   function's return value (`ret:<fn>`) and its parameters (written by every call site). Data flow is resolved
   flow-insensitively: a tagged statement's input is traced back to the tagged statements that produced it, through
   any untagged ("glue") statements between. Edge A -> B when B's statements read something A's statements wrote;
   each edge carries the world attributes (and, where the flow stays inside one function, the local names) it passes.
   Statements under a switch that is off at world.py's defaults (`if V8E2:` with V8E2 = 0) are kept apart: the
   **base** graph holds only statements live at the defaults; the **all-code** graph adds the switched-off branches.
   build() and init_stores() are the initial state: an attribute written only there is a *planted* input, and the
   edge from a mechanism's initialisation is recorded as `init`, not as a runtime dependency. `rng` and `log` are
   excluded (a shared random stream and the harness's logging sink).
2. **Empirical graph** (out/discrimination-v2/result-fixed.json, out/NOCHUNKS-R5.txt, out/fan-ablation-*.json). Removing mechanism A
   (its ablations, from `certainty.inputs.ablations`) moves statistic s by z (paired shift in base seed SDs). The
   weight A -> B aggregates |z| over B's statistics: the targets.yaml keys its harness reads (`inputs.reads`), or,
   with none, its held-out targets. What the files can and cannot say is written into the export (`empirical.reads`).
   The held-out statistics' z are read from the private band file (D0069); without it the blocks are built from the
   other statistics, and each node also carries `block_without_held_out`, the block a checkout without the file gives.
3. **Decomposition.** Fan-in and fan-out (mechanisms, and attributes), strongly connected components of the base
   graph, then a modularity split (greedy agglomeration, Clauset-Newman-Moore) of the undirected graph weighted by
   static attribute count plus empirical |z|. Blocks are named; leaves and the dense core are listed.
4. **Isolation plan** per block: boundary inputs (attributes the block reads that only mechanisms outside it write),
   how each can be driven (planted state, fixed schedule, record-and-replay from a full run, real data), the
   block-level targets (targets.yaml keys whose readers and movers all sit in the block), the cost of an isolated run
   against a full one (estimated from the share of executed statement lines; a full N = 1,500 run is about 4 minutes
   on one core, PROCESS.md "Wind tunnel"), and a rank: downstream reach x (1 / (1 + foreign inputs)) x feasibility.
5. **Nested hierarchy** (`hierarchy` in the export; merge rule in `hierarchy()`'s docstring). Agglomerative merging
   from single mechanisms along the strongest private edges (average linkage, deterministic ties), each merge a
   subsystem node {id, members, parent, children, internal_edges, boundary_inputs [{variable, from_mechanism,
   drivable_by: planted-state | fixed-schedule | real-data | none}], targets_judgeable_alone, validation_levels,
   harness, est_cost_s}. The buses give no merge weight. The rule (a variable, or an integration function's locals
   taken together, carrying edges into a third or more of the mechanisms with code) finds eight at world.py's 4 Nov
   defaults: the four first named by hand (attempt outcome, theta, practice volume and selection, gaming) and lessons()
   locals, w.goal_state, goals()'s return and v8e2_floor_tau()'s return. Buses are boundary inputs every node is
   driven on, stated with how. `ancestors` maps each mechanism to its chain leaf -> root, so
   `smallest_subsystem(selected, H)` is the first node common to the selected chains. The
   `focus_path` runs from the smallest nodes with a harness (planned or existing) or a feasible one (no undrivable
   input) and something to judge them on, upward to the whole model; each step lists what it adds.
6. **Phase blocks** (`--phase-split`, 4 Nov 2026). The isolation and validation units are not mechanisms but
   phase blocks: each mechanism split by the step phase its statements run in (tangle_classification.py), causal
   routes only, and the strongly connected components of the same-step graph taken as blocks; boundary inputs are
   lagged inputs, same-step inputs from upstream blocks and buses, each with how it can be driven (planted state, a
   fixed schedule, or real data named from data/ATLAS.md). Written to its own file; the mechanism-level export is
   unchanged.

    python3 subsystems.py --export        out/ledger/subsystems.json (nodes, static and empirical edges, blocks,
                                          isolation plan) and print a summary
    python3 subsystems.py --write-yaml    write each mechanism's `validation_levels` and `isolation` block into
                                          mechanisms.yaml (in place, between marker comments; idempotent)
    python3 subsystems.py --summary       print the summary only
    python3 subsystems.py --phase-split   out/ledger/subsystems-phase.json: the phase blocks (rule in
                                          phase_split()'s docstring), their hierarchy and focus path; needs a current
                                          out/ledger/subsystems.json (tangle_classification.analyse() checks it)

`mechanisms_registry.py --check` checks the two blocks against out/ledger/subsystems.json; it and graph_analysis.py
export the file first when it is missing (load()).

Standard library, numpy, PyYAML. Reads world.py, mechanisms.yaml, constants.yaml, targets.yaml and out/ only; nothing
unpublished is read.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
WORLD = HERE / "world.py"
MECH = HERE / "mechanisms.yaml"
CONSTANTS = HERE / "constants.yaml"
TARGETS = HERE / "targets.yaml"
DISCRIM = HERE / "out" / "discrimination-v2" / "result-fixed.json"  # the landed and fixed arms (was out/discrimination-v2/result-fixed.json, 2 Nov)
OUT = HERE / "out" / "ledger" / "subsystems.json"
sys.path.insert(0, str(HERE))
import sealed_bands as _SB  # noqa: E402  held-out statistics' ablation z are read from a private file (D0069)

# The held-out statistics' z (how far each ablation moves them) are computed from their simulated values, so they live
# in the private file with the held-out bands (D0069): DISCRIM's z map holds null for them, a trace's rows "[sealed]".
# With LEARNERSIM_SEALED_BANDS set they are read back and the graph is as before; without it they are absent, the
# empirical graph is built from the other statistics, and the blocks are those every mechanism's
# isolation.block_without_held_out records (mechanisms_registry.py --check reads the true block as SEALED).
Z_SITE = "model/out/discrimination-v2/result-fixed.json:z"

SMALL_FN = 60
# The harnesses whose calls into world.py are its entry points (liveness in Analyzer.run): patterns.py, whose statistics
# the targets read, and adolescence.py, the v7b age harness. A world function either of them calls is live at the
# defaults even when world.py itself also calls it from switched-off code. Without this, AGE_CYCLES made
# school_day and the v7b functions look dead: age_precycles, reached only under `if AGE_CYCLES:`, calls them, so they
# stopped being "never called inside world.py", and the base graph lost every school-day statement (972 live statements
# to 305; item subsystems-map-drift). Test and diagnostic modules (checks.py calls v8f_value directly) are not harnesses:
# a switched-off function they exercise stays dead at the defaults.
HARNESS_MODULES = ("patterns.py", "adolescence.py")


def harness_entry_points() -> frozenset:
    """Names of world functions the HARNESS_MODULES call (world.<fn>(...) under any import alias, or from world import)."""
    out = set()
    for f in HARNESS_MODULES:
        t = ast.parse((HERE / f).read_text())
        al = {a.asname or a.name for n in ast.walk(t) if isinstance(n, ast.Import) for a in n.names if a.name == "world"}
        for n in ast.walk(t):
            if isinstance(n, ast.ImportFrom) and n.module == "world":
                out |= {a.name for a in n.names}
            elif (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name)
                  and n.func.value.id in al):
                out.add(n.func.attr)
    return frozenset(out)
INIT_FUNCS = {"build", "init_stores"}
WORLD_NAMES = {"w", "self"}
EXCLUDED_ATTRS = {"rng": "a shared random stream: every draw shifts the stream for everything after it, so an "
                         "ablation acts on later draws like a seed change (|z| below about 2 is not readable)",
                  "log": "the harness's logging sink"}
METHODS = {"limit", "capacity"}
CORE_IN, CORE_OUT = 7, 10  # private fan-in and fan-out for the dense core
INTEGRATION_MIN = 6  # a function whose statements belong to this many mechanisms integrates them
BUS_NAMES = {"attempt": "attempt outcome", "school_day": "practice volume and selection",
             "choose": "practice volume and selection", "test_score": "test sitting"}
INDEX_FUNCS = {"comp": "index arithmetic (domain, position) -> component; its output selects, it carries no value"}
MUTATORS = {"append", "extend", "update", "fill", "clear", "add", "setdefault", "pop", "insert", "sort", "remove",
            "put", "itemset", "resize"}
NP_FIRST_ARG_WRITES = {"at", "copyto", "fill_diagonal", "put", "place", "putmask", "shuffle"}
FULL_RUN_SECONDS = 240  # PROCESS.md, "Wind tunnel": a full N = 1,500 patterns.py run, about 4 minutes on one core
PREREQUISITES = ("observation-measurement", "state-estimation")
IN_PROGRESS = {  # isolation tests that exist as studies but have not reported (4 Nov 2026)
}

# Isolation tests that have reported: mechanism -> (rung, note[, level]); level isolated (default) or subsystem (a
# multi-mechanism phase block run alone in windtunnel_block.py, rig 1). The isolated level is the data test.
REPORTED = {
    "state-estimation": ("C2", "state-estimator recovery test (estimator.py, estimator_recovery.py; rules and results traces/estimator_recovery.md; design reviews/2026-11-04-state-estimator-design-note.md with Amendment 1): W0 RECOVERED, W1 and W2 NOT RECOVERED, criterion acceptance failed (4 Nov, spent seeds 0-1, OBS_2PL 0 and 1); triage (Parts C-D): decay before read and composites change W1 by < 0.03; the W3 probes put 80% of the W1 bias on MC guessing and recognition; a first-encounter prior fixes the prior but not E3"),
    "observation-measurement": ("C3", "the observation-model study (4 Nov 2026): TIMSS 2019 G4 published "
                                "item parameters source the item spreads (SD b / SD theta .61, SD log a .31, CR .25, MC "
                                "c .18); Eedi ages 8-11 held-out 1PL vs 2PL reads 2PL ADOPTED (+.0043 nats, floor 10/10 "
                                "both ways); IDIO_SD bounded < .35, not identified. C3 at isolation: constants sourced by "
                                "pre-stated rules. Not C4: the default (1PL) lost the discrimination to its 2PL rival "
                                "(switch OBS_2PL), and the many-facet rater rival is untested"),
    "discrimination": ("C2", "rig 1 wind tunnel, block B48 alone (windtunnel_block.py; rule and result traces/windtunnel_B48.md; out/windtunnel-rig1.json): PASS, byte identity over the year, IL1_d1 alone [sealed] (seeds 0-2, N 1,500; band [sealed]-[sealed], row provisional), null DISC_G 0 [sealed]", "isolated"),
    "belonging-identity": ("none", "rig 1 wind tunnel, weekly_belonging and every belonging read alone (traces/belonging_rig1/): B1_test alone [sealed] (seeds 0-2) inside [[sealed], [sealed]] at its top edge, but the fresh-eyes level 1-4 audit (out/audit/edge-passes-audit-2026-11-06.md) found a level-3 defect: the band rests on Korpershoek's grades-dominated row while the harness reads a test (test row [sealed] [[sealed], [sealed]]; band built the same way about [[sealed], [sealed]]); seeds 0-9 mean [sealed], 2 of 10 above [sealed]. Isolated C2 (provisional) reverted; it returns at C2 provisional with no re-run if a blind re-derivation of B1_test's band from the test row contains the reliability-matched value", "isolated"),
    "attribution-persistence": ("none", "rig 1 isolation harness, blocks B02+B06 merged, schedule mode (traces/attribution_rig.md): AT3_quit alone [sealed] at the [sealed] edge, but the fresh-eyes level 1-4 audit (out/audit/edge-passes-audit-2026-11-06.md) found a level-3 defect: latent mindset against an observed-scale band (Burnette r [sealed], alphas .80/[sealed]); reliability-matched the block reads [sealed] to [sealed], above the edge; 16 of 32 spent seeds fall outside unmatched. Isolated C2 (provisional) reverted; to triage above level 4 with this audit on record", "isolated"),
    "item-memory": ("C2", 'rig 1 isolation harness, merged node B41+B51 (traces/item_memory_rig1/: rules and result README.md, floor.json, rig1.json): identity with patterns.p9_testing bit-exact, floor passes; PASS on P9_testing.dir, d alone .229 [.208, .250] vs null (stability never written) .009 (seeds 0-9, N 1,500); row diagnostic, so the isolated C2 is provisional; the literal null MEM_FAST = MEM_DUR = 0 reads .382 here and is not a null for P9', "isolated", {'rung_evidence': [{'level': 'isolated', 'rung': 'C2', 'provisional': True, 'target': 'P9_testing', 'target_row': {'provisional': False, 'role': 'diagnostic'}, 'pass': "PASS on P9_testing.dir (traces/item_memory_rig1/README.md): d alone .229 [.208, .250], 10 of 10 seeds > 0; null (stability never written) .009 [-.015, .033], 5 of 10, fails. Not a one-sided test in D0019's sense: the null fails the direction rule, and C0 also sits inside the two-sided size band [.20, .90] (report-only at the run) that the null misses", 'ladder': {'C0': 'the equation is stated with a source per term (certainty.rung_evidence C0: a literature note, K11-spacing-models.md)', 'C1': 'the null (N1_null), the component null (N2), the floor plants and the verdict strings were written before any run (traces/item_memory_rig1/README.md, Rules)', 'C2': "patterns.p9_testing on the planted block equals the harness bit for bit (seeds 0-2); simulated d matches the exact 2^3-path enumeration (-.002, SE .012); planted .463 reads .456 and its reverse -.472; the merged node reproduces the target's dir clause and its null does not"}, 'evidence': ['traces/item_memory_rig1/README.md', 'traces/item_memory_rig1/floor.json', 'traces/item_memory_rig1/rig1.json', 'an earlier decision', 'D0019'], 'reverts_if': "P9_testing stops being diagnostic (role_basis TARGET_IN_DOUBT 'plumbing check') or its dir clause's proposed acceptance role (2026-11-06 full-text reconciliation, not in the decision log) is settled otherwise, and the pass, re-judged against the settled row, is no longer PASS. Not covered: MEM_DUR's answer-side weight on skill items and the multiscale rival; mechanisms.yaml's literal null (MEM_FAST = MEM_DUR = 0) reads .382 on P9 and is not a null for this statistic"}]}),
    "coupling": ("none", "rig 1 isolation harness (traces/coupling_rig1/: rules and result README.md, rig1.json, floor.json): S_M, S_LIMIT, S_GROW, S_GAIN from world.py's own text, schedule mode at Fuchs 2009's dose, every other input held; closed-form cases (rho(M) = c, L = k + M theta, rest point (I - M)^-1 k, null exact) and planted floor pass; FAILS (K55-a below band): K55-a -.009 (theta ratio .0002) vs [.25, .80], K55-b -.001 inside |.| <= .20, null 0 (seeds 0-9, N 1,500; K55 targets ungraded)", "isolated"),
    "chunking": ("none", "rig 1 wind tunnel, block B07 (windtunnel_block.py; traces/windtunnel_B07.md; out/windtunnel-rig1.json): FAIL, byte identity holds, P10_spurt [sealed] (>= [sealed]) and P10_var_ratio [sealed] (>= [sealed]) at the block's own formation events, seeds 0-2", "subsystem"),
    "transfer-span": ("none", "rig 1: block B07 holds only its P4 unit (its P3 unit is B54, no target); B07 FAILED (traces/windtunnel_B07.md); no isolated test of the whole mechanism (traces/windtunnel_rig1.md)", "subsystem"),
    "spacing": ("none", "rig 1: block B08 run alone, byte identity holds, NO ISOLATED TEST POSSIBLE (no target judgeable on B08; traces/windtunnel_B08.md); carried by the memory-rivals flag", "subsystem"),
    "memory-forgetting": ("none", "rig 1: block B08 (its P4 unit only) run alone, byte identity holds, NO ISOLATED TEST POSSIBLE (traces/windtunnel_B08.md); carried by the memory-rivals flag", "subsystem"),
}

# Fan-ablation arms (out/FAN-ABLATION.md) -> the mechanisms whose term each arm neutralises, with the term.
FAN_ARMS = {
    "rate": (["response-and-within-task-learning"], "rate() exp(RATE_B b + RATE_V value ...) on lesson, practice and task gains"),
    "prep": (["lesson-attachment", "coupling"], "lesson prep L / mean L"),
    "anchor": (["lesson-attachment"], "encoding gate p = ENC_FLOOR + ... sigmoid(ENC_K (A - ENC_MID))"),
    "anchorhalf": (["lesson-attachment", "memory-forgetting"], "anchor gate and the half-life KC_HALF exp(A - .3)"),
    "limit": (["coupling"], "L = k_tilde + M theta"),
    "intrinsic": (["coupling"], "R_INTRINSIC theta (1 - theta/L)"),
    "curric": (["lesson-attachment"], "curriculum-bound lesson gain (K21 stage 1)"),
    "vol": (["goals-behaviour", "attribution-persistence"], "practice counts permuted, quit_chance at its mean"),
    "vol2": (["goals-behaviour", "attribution-persistence"], "practice counts permuted, no quitting"),
    "effort": (["effort-state"], "effort() permuted across learners"),
    "testeffort": (["effort-state", "observation-measurement"], "test effort term at population means"),
    "halfmean": (["memory-forgetting", "spacing"], "forgetting half-life at its population mean"),
    "nodecay": (["memory-forgetting"], "no theta forgetting in year 2"),
    "floorpeak": (["memory-forgetting"], "floor = .5 peak"),
    "floor0": (["memory-forgetting"], "floor = theta0 (halves attainment: not a valid neutralisation, FAN-ABLATION.md)"),
}

# How a boundary input can be driven when it comes from outside a block, by the attribute's kind.
DRIVE_PLANTED = "planted state: draw it as build() does (or at chosen values) and hold it"
DRIVE_SCHEDULE = "fixed schedule: the calendar, curriculum and class assignment, replayed as in a full run"
DRIVE_REPLAY = ("record and replay: log the attribute's trajectory from a full base run (seed-matched) and feed it "
                "in; or plant a schedule of chosen values to map the block's response")

# Real data that can drive or judge a block (DATASETS.md, "On hand"), by mechanism.
REAL_DATA = {
    "observation-measurement": "item responses with item ids: ASSISTments 2009-10 / 2012-13, Eedi 2020, EdNet KT1, "
                               "XES3G5M (MC vs fill-in)",
    "state-estimation": "the same response logs, held-out next responses (forecast-observe-update)",
    "item-memory": "Duolingo HLR (lag and recall), EdNet KT1 same-item repeats",
    "spacing": "Duolingo HLR (last lag only); interleaving trials (osf-pfeg4) at each delay",
    "memory-forgetting": "EdNet KT1 same-tag accuracy after gaps; summer gap in ASSISTments longitudinal",
    "response-and-within-task-learning": "ASSISTments first-attempt correctness and response time (LF, P1)",
    "help-seeking-gaming": "ASSISTments hint_count and gaming detectors (assist-longitudinal)",
    "goals-behaviour": "ASSISTments skill-builder stopping (PS1/PS2), Junyi self-chosen stopping",
    "attribution-persistence": "ASSISTments skill-builder quitting (PS1/PS2)",
    "effort-state": "PISA 2022 item times (rapid guessing, RG1)",
    "familiarity-recognition": "XES3G5M MC against fill-in; Eedi option chosen",
    "misconceptions": "Eedi 2020 option chosen (misconception distractors)",
    "option-elimination": "Eedi 2020 option chosen",
    "value-achievement": "PISA 2022 and HSLS:09 value, self-concept and achievement (EV1-EV3, VP3)",
    "self-concept-comparison": "PISA 2022 MATHEFF and achievement by class context; HSLS:09 X1MTHEFF",
    "discussion-persuasion": "DeliData (answers before and after discussion; adults)",
}


def load_yaml(p):
    return yaml.safe_load(p.open())


# ----------------------------------------------------------------------------------------------- static analysis


class Stmt:
    __slots__ = ("id", "fn", "line", "end", "reads", "writes", "tags", "tag_src", "active", "init", "calls", "consts",
                 "pseudo")

    def __init__(self, i, fn, line, end, active, init):
        self.id, self.fn, self.line, self.end, self.active, self.init = i, fn, line, end, active, init
        self.reads, self.writes, self.tags, self.tag_src, self.calls, self.consts = set(), set(), set(), {}, set(), set()
        self.pseudo = False  # an argument bound to a callee's parameter


def world_attr(node):
    """'x' when node is w.x / self.x (not a method call target)."""
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in WORLD_NAMES:
        return node.attr
    return None


def base_attr(node, aliases):
    """The world attribute at the root of a store target (w.x[...] , w.x.y, an alias of w.x)."""
    while isinstance(node, (ast.Subscript, ast.Attribute, ast.Starred)):
        a = world_attr(node)
        if a:
            return a
        node = node.value
    if isinstance(node, ast.Name) and node.id in aliases:
        return aliases[node.id]
    return None


class Analyzer:
    def __init__(self, src, module, const_names):
        self.tree = ast.parse(src)
        self.src_lines = src.splitlines()
        self.module = module
        self.consts = const_names
        self.funcs = {}  # qualname -> (node, parent qualname)
        self.by_name = defaultdict(list)  # bare name -> qualnames
        self.stmts = []
        self._collect(self.tree.body, None)

    def _collect(self, body, parent):
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                q = f"{parent}.{n.name}" if parent else n.name
                if q in self.funcs:
                    q = f"{q}@{n.lineno}"
                self.funcs[q] = (n, parent)
                self.by_name[n.name].append(q)
                self._collect(n.body, q)
            elif isinstance(n, ast.ClassDef):
                self._collect(n.body, n.name)

    def switch_value(self, test):
        """True / False when a test reads only module constants (evaluated at world.py's defaults); else None. An
        `and` with one constant-false operand is false, an `or` with one constant-true operand is true."""
        if isinstance(test, ast.BoolOp):
            vals = [self.switch_value(v) for v in test.values]
            if isinstance(test.op, ast.And):
                return False if False in vals else (True if all(v is True for v in vals) else None)
            return True if True in vals else (False if all(v is False for v in vals) else None)
        if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
            v = self.switch_value(test.operand)
            return None if v is None else not v
        names = {x.id for x in ast.walk(test) if isinstance(x, ast.Name)}
        if not names or any(not (nm.isupper() or nm in ("True", "False")) or not hasattr(self.module, nm)
                            for nm in names if nm not in ("True", "False")):
            return None
        if any(isinstance(x, (ast.Call, ast.Attribute, ast.Subscript)) for x in ast.walk(test)):
            return None
        try:
            return bool(eval(compile(ast.Expression(test), "<switch>", "eval"), vars(self.module)))
        except Exception:
            return None

    def local_names(self, fn_node):
        out = {a.arg for a in fn_node.args.args + fn_node.args.kwonlyargs}
        if fn_node.args.vararg:
            out.add(fn_node.args.vararg.arg)
        if fn_node.args.kwarg:
            out.add(fn_node.args.kwarg.arg)
        for n in ast.walk(fn_node):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
                out.add(n.id)
        return out - WORLD_NAMES

    def run(self):
        self.locals = {q: self.local_names(n) for q, (n, _) in self.funcs.items()}
        self.params = frozenset(("local", q, a.arg) for q, (n, _) in self.funcs.items()
                                for a in n.args.args + n.args.kwonlyargs if a.arg not in WORLD_NAMES)
        for q, (n, parent) in self.funcs.items():
            self.walk_body(q, n.body, active=True, ctx_reads=set(), aliases={}, init=q.split(".")[0] in INIT_FUNCS)
        # liveness at the defaults: a function called inside world.py is live only if some live, active statement
        # calls it; one never called inside world.py, or called by a harness (HARNESS_MODULES), is an entry point (the
        # harness's API) and is live.
        called_by = defaultdict(list)
        for s in self.stmts:
            for nm in s.calls:
                for qq in self.by_name.get(nm, ()):
                    called_by[qq].append(s)
        entry = harness_entry_points()
        live = {q for q in self.funcs if not called_by[q] or (self.funcs[q][1] is None and q.split("@")[0] in entry)}
        while True:
            new = {q for q in self.funcs if q not in live and any(s.active and (s.fn in live) for s in called_by[q])}
            # nested functions live with their parent
            new |= {q for q in self.funcs if q not in live and self.funcs[q][1] in live and not called_by[q]}
            if not new:
                break
            live |= new
        self.live = live
        for s in self.stmts:
            if s.fn not in live:
                s.active = False
        return self.stmts

    def scope_of(self, q, name):
        while q:
            if name in self.locals.get(q, ()):
                return q
            q = self.funcs[q][1] if q in self.funcs else None
            if q and q not in self.funcs:  # a class: methods do not see class scope
                return None
        return None

    def expr_vars(self, q, node, s, aliases, index=False):
        """Record the value reads of an expression into statement s. Names and attributes used only as an index
        (inside a subscript's slice: who and which component) are not value flow and are not recorded; constants are
        recorded everywhere, for tagging."""
        if isinstance(node, ast.Subscript):
            self.expr_vars(q, node.value, s, aliases, index)
            self.expr_vars(q, node.slice, s, aliases, True)
            return
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            if node.id in self.consts:
                s.consts.add(node.id)
            sc = self.scope_of(q, node.id)
            if sc and not index:
                s.reads.add(("local", sc, node.id))
            return
        if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
            a = world_attr(node)
            if a:
                if a not in METHODS and not index:
                    s.reads.add(("world", a))
                return
        if isinstance(node, ast.Call):
            self.call(q, node, s, aliases, index)
        for ch in ast.iter_child_nodes(node):
            if isinstance(node, ast.Call) and ch is node.func and world_attr(ch) in METHODS:
                continue
            self.expr_vars(q, ch, s, aliases, index)

    def call(self, q, x, s, aliases, index):
        f = x.func
        name = None
        if isinstance(f, ast.Name):
            name = f.id
        elif world_attr(f) in METHODS:
            name = f"World.{f.attr}"
        if name in INDEX_FUNCS:
            return
        if name and name in self.by_name:
            s.calls.add(name)
            for qq in self.by_name[name]:
                if not index:
                    s.reads.add(("ret", qq))
                node_ = self.funcs[qq][0]
                params = [a_.arg for a_ in node_.args.args]
                bound = list(zip(params, x.args)) + [(k.arg, k.value) for k in x.keywords if k.arg]
                for pn, arg in bound:
                    if pn in WORLD_NAMES or isinstance(arg, ast.Starred):
                        continue
                    ps = Stmt(len(self.stmts), q, x.lineno, x.end_lineno, s.active, s.init)
                    ps.pseudo = True
                    self.expr_vars(q, arg, ps, aliases)
                    ps.writes.add(("local", qq, pn))
                    self.stmts.append(ps)
        if isinstance(f, ast.Attribute) and f.attr in MUTATORS:
            b = base_attr(f.value, aliases)
            if b:
                s.writes.add(("world", b))
        if isinstance(f, ast.Attribute) and f.attr in NP_FIRST_ARG_WRITES and x.args:
            b = base_attr(x.args[0], aliases)
            if b:
                s.writes.add(("world", b))
        for kw in x.keywords:
            if kw.arg == "out":
                b = base_attr(kw.value, aliases)
                if b:
                    s.writes.add(("world", b))
        if isinstance(f, ast.Name) and f.id == "World":
            for kw in x.keywords:
                if kw.arg:
                    s.writes.add(("world", kw.arg))
        if isinstance(f, ast.Name) and f.id == "setattr" and len(x.args) >= 2 and \
                isinstance(x.args[0], ast.Name) and x.args[0].id in WORLD_NAMES and isinstance(x.args[1], ast.Constant):
            s.writes.add(("world", x.args[1].value))

    def store_targets(self, q, tgt, s, aliases, aug=False):
        if isinstance(tgt, (ast.Tuple, ast.List)):
            for e in tgt.elts:
                self.store_targets(q, e, s, aliases, aug)
            return
        if isinstance(tgt, ast.Starred):
            tgt = tgt.value
        if isinstance(tgt, ast.Name):
            if tgt.id in aliases and aug:  # in-place on an alias of a world array
                s.writes.add(("world", aliases[tgt.id]))
            sc = self.scope_of(q, tgt.id)
            if sc:
                s.writes.add(("local", sc, tgt.id))
            return
        a = world_attr(tgt)
        if a:
            s.writes.add(("world", a))
            return
        b = base_attr(tgt, aliases)
        if b:
            s.writes.add(("world", b))
        # indices of a subscript store are reads
        for x in ast.walk(tgt):
            if isinstance(x, ast.Subscript):
                self.expr_vars(q, x.slice, s, aliases, True)

    def new(self, q, node, active, init, ctx_reads):
        s = Stmt(len(self.stmts), q, node.lineno, getattr(node, "end_lineno", node.lineno), active, init)
        s.reads |= ctx_reads
        self.stmts.append(s)
        return s

    def walk_body(self, q, body, active, ctx_reads, aliases, init):
        for n in body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            if isinstance(n, (ast.If, ast.While)):
                s = self.new(q, n.test, active, init, ctx_reads)
                s.end = n.test.end_lineno
                self.expr_vars(q, n.test, s, aliases)
                sv = self.switch_value(n.test) if isinstance(n, ast.If) else None
                c = ctx_reads | {("stmt", s.id)}
                self.walk_body(q, n.body, active and sv is not False, c, aliases, init)
                self.walk_body(q, n.orelse, active and sv is not True, c, aliases, init)
                if sv is True and n.body and isinstance(n.body[-1], (ast.Return, ast.Raise)):
                    active = False  # an early return at the defaults: the rest of this body does not run
            elif isinstance(n, (ast.For, ast.AsyncFor)):
                s = self.new(q, n.iter, active, init, ctx_reads)
                self.expr_vars(q, n.iter, s, aliases)
                self.store_targets(q, n.target, s, aliases)
                self.walk_body(q, n.body, active, ctx_reads, aliases, init)
                self.walk_body(q, n.orelse, active, ctx_reads, aliases, init)
            elif isinstance(n, (ast.With, ast.AsyncWith)):
                for it in n.items:
                    s = self.new(q, it.context_expr, active, init, ctx_reads)
                    self.expr_vars(q, it.context_expr, s, aliases)
                self.walk_body(q, n.body, active, ctx_reads, aliases, init)
            elif isinstance(n, ast.Try):
                self.walk_body(q, n.body, active, ctx_reads, aliases, init)
                for h in n.handlers:
                    self.walk_body(q, h.body, active, ctx_reads, aliases, init)
                self.walk_body(q, n.orelse, active, ctx_reads, aliases, init)
                self.walk_body(q, n.finalbody, active, ctx_reads, aliases, init)
            else:
                s = self.new(q, n, active, init, ctx_reads)
                if isinstance(n, ast.Assign):
                    self.expr_vars(q, n.value, s, aliases)
                    for t in n.targets:
                        self.store_targets(q, t, s, aliases)
                        if isinstance(t, ast.Name) and world_attr(n.value):
                            aliases[t.id] = world_attr(n.value)
                elif isinstance(n, ast.AugAssign):
                    self.expr_vars(q, n.value, s, aliases)
                    self.store_targets(q, n.target, s, aliases, aug=True)
                    if isinstance(n.target, ast.Name):
                        sc = self.scope_of(q, n.target.id)
                        if sc:
                            s.reads.add(("local", sc, n.target.id))
                    elif world_attr(n.target):
                        pass  # read-modify-write of the same attribute: not an input from another writer
                elif isinstance(n, ast.AnnAssign):
                    if n.value is not None:
                        self.expr_vars(q, n.value, s, aliases)
                        self.store_targets(q, n.target, s, aliases)
                elif isinstance(n, ast.Return):
                    if n.value is not None:
                        self.expr_vars(q, n.value, s, aliases)
                    s.writes.add(("ret", q))
                else:
                    self.expr_vars(q, n, s, aliases)
                # in-place mutation of the same attribute is not a read of it from another writer
                own = {w_[1] for w_ in s.writes if w_[0] == "world"}
                s.reads -= {("world", a) for a in own if not isinstance(n, ast.Assign)}
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Subscript) for t in n.targets):
                    s.reads -= {("world", a) for a in own}


def line_refs(text):
    """world.py line ranges in an equation string. A number belongs to the last file named before it."""
    out = []
    cur = None
    for m in re.finditer(r"([A-Za-z_]+\.py)|(\d{3,4})(?:\s*-\s*(\d{3,4}))?", text):
        if m.group(1):
            cur = m.group(1)
            continue
        if cur != "world.py":
            continue
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        if b >= a and b - a <= 120:
            out.append((a, b))
    return out


import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
# (Superseded for tagging on 5 Nov 2026 by code_anchors.yaml; kept for line_map's other readers.)
# The world.py revision the line numbers in mechanisms.yaml's `equation` texts refer to. Those numbers are not
# rewritten when world.py changes, so tag() carries each range forward to the current world.py through a line diff
# from this revision (an inserted block shifts nothing it should not). Found 4 Nov 2026, 22:50: 116 lines added to
# world.py for the memory rivals (MEM_INTF etc.) moved every later range, so memory-forgetting's ranges tagged goals()
# and the export read `goals`'s return as a bus written by memory-forgetting. is the world.py every export
# up to 19:37 that day was built on. When the equation line numbers are rewritten against a newer world.py, move this.
LINE_BASE = layout.history('an earlier commit')
_LINE_MAP = None


def line_map(path=None):
    """{line in LINE_BASE's world.py: line in the current world.py}, for lines the diff keeps; None without git."""
    global _LINE_MAP
    if _LINE_MAP is not None:
        return _LINE_MAP or None
    import difflib
    import subprocess
    rel = WORLD.resolve().relative_to(Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE,
                                                           capture_output=True, text=True).stdout.strip()))
    r = subprocess.run(["git", "show", f"{LINE_BASE}:{rel}"], cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        print(f"subsystems.py: cannot read world.py at {LINE_BASE}; equation line ranges used as written", file=sys.stderr)
        _LINE_MAP = {}
        return None
    old, new = r.stdout.splitlines(), WORLD.read_text().splitlines()
    mp = {}
    for tag_, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag_ == "equal":
            mp.update({i1 + k + 1: j1 + k + 1 for k in range(i2 - i1)})
        elif tag_ == "replace" and i2 - i1 == j2 - j1:  # a line edited in place keeps its place
            mp.update({i1 + k + 1: j1 + k + 1 for k in range(i2 - i1)})
    _LINE_MAP = mp
    return mp


def carry_ranges(rng):
    """Equation ranges written against LINE_BASE, as ranges of the current world.py (ends that the diff dropped move
    inward to the nearest kept line; a range with no kept line is dropped)."""
    mp = line_map()
    if mp is None:
        return rng
    out = []
    for a, b in rng:
        kept = [mp[x] for x in range(a, b + 1) if x in mp]
        if kept:
            out.append((min(kept), max(kept)))
    return out


def tag(stmts, an, mechs, c2m):
    fn_len = {q: n.end_lineno - n.lineno + 1 for q, (n, _) in an.funcs.items()}
    import code_anchors  # stable anchors (function + statement text), not line numbers: item phase-tagging-drift
    spans = code_anchors.resolve(WORLD.read_text())  # raises on a broken anchor rather than tagging other code
    for m in mechs:
        eq = str(m["certainty"].get("equation") or "")
        rng = spans.get(m["id"], [])
        named = {w_ for w_ in re.findall(r"\b([a-z_][a-z_0-9]*)\s*(?:\(\)|\()", eq) if w_ in an.by_name} | \
                {w_ for w_ in re.findall(r"\b([a-z_][a-z_0-9]*)\b", eq) if w_ in an.by_name and len(w_) > 5 and "_" in w_}
        small = {q for nm in named for q in an.by_name[nm] if fn_len[q] <= SMALL_FN}
        for s in stmts:
            if s.pseudo:
                continue
            src = []
            if s.consts & set(m["certainty"]["support"].get("constant_names") or []):
                src.append("constant")
            if any(a <= s.end and s.line <= b for a, b in rng):
                src.append("equation anchors")
            if s.fn in small or s.fn.split(".")[0] in small:
                src.append("named function")
            if src:
                s.tags.add(m["id"])
                s.tag_src[m["id"]] = src


def resolve(stmts, writers, active_only, params=frozenset()):
    """For each tagged statement, its producers: (mechanism, via world attrs, via locals, phase).

    A function parameter is followed back to the call sites' arguments only when a tagged statement reads it
    directly. Reached through glue (a helper's return value traced back into the helper), it is not followed: the
    resolution is context-insensitive, so following it would join every caller's arguments to every caller's result.
    The caller's own statement reads its arguments directly, so no real flow is lost."""
    memo = {}

    def up(var, seen):
        """Producers of var: list of (tags, worlds, locals, init) reached through glue."""
        if seen and var in params:
            return []
        key = (var, active_only)
        if key in memo:
            return memo[key]
        if var in seen:
            return []
        seen = seen | {var}
        res = []
        for t in writers.get(var, ()):
            st = stmts[t]
            if active_only and not st.active:
                continue
            if st.tags:
                res.append((frozenset(st.tags), frozenset([var[1]] if var[0] == "world" else []),
                            frozenset([] if var[0] == "world" else [var]), st.init))
            elif not st.init:
                for r in sorted(st.reads, key=repr):  # sorted: the memo makes the result order-dependent
                    if r[0] == "stmt":
                        continue
                    for tg, wv, lv, ini in up(r, seen):
                        res.append((tg, wv | (frozenset([var[1]]) if var[0] == "world" else frozenset()),
                                    lv | (frozenset() if var[0] == "world" else frozenset([var])), ini))
        # cap to keep the memo small
        uniq = {}
        for tg, wv, lv, ini in res:
            uniq.setdefault((tg, ini), (tg, set(), set(), ini))
            uniq[(tg, ini)][1].update(wv)
            uniq[(tg, ini)][2].update(lv)
        out = [(tg, frozenset(wv), frozenset(lv), ini) for tg, wv, lv, ini in uniq.values()]
        memo[key] = out
        return out

    return up


def static_graph(stmts, mech_ids, active_only, params=frozenset()):
    writers = defaultdict(list)
    for s in stmts:
        for v in s.writes:
            writers[v].append(s.id)
        # a control statement's id is "written" by it, read by the statements it guards
        writers[("stmt", s.id)].append(s.id)
    up = resolve(stmts, writers, active_only, params)
    edges = defaultdict(lambda: {"attrs": set(), "locals": set(), "statements": 0})
    init_edges = defaultdict(lambda: {"attrs": set()})
    reads = defaultdict(set)   # mechanism -> world attrs it reads (directly or through glue)
    writes = defaultdict(set)  # mechanism -> world attrs it writes (directly)
    init_writes = defaultdict(set)
    shared = defaultdict(int)
    for s in stmts:
        if not s.tags or (active_only and not s.active):
            continue
        for v in s.writes:
            if v[0] == "world" and v[1] not in EXCLUDED_ATTRS:
                for m in s.tags:
                    (init_writes if s.init else writes)[m].add(v[1])
        if len(s.tags) > 1:
            for a in s.tags:
                for b in s.tags:
                    if a < b:
                        shared[(a, b)] += 1
        if s.init:
            continue
        for r in sorted(s.reads, key=repr):
            if r[0] == "world" and r[1] in EXCLUDED_ATTRS:
                continue
            if r[0] == "world":
                for m in s.tags:
                    reads[m].add(r[1])
            prods = up(r, frozenset()) if r[0] != "stmt" else []
            if r[0] == "stmt":
                st = stmts[r[1]]
                if st.tags:
                    prods = [(frozenset(st.tags), frozenset(), frozenset(), st.init)]
                else:
                    prods = [p for rr in sorted(st.reads, key=repr) if rr[0] != "stmt" for p in up(rr, frozenset())]
            for tg, wv, lv, ini in prods:
                wv = {a for a in wv if a not in EXCLUDED_ATTRS}
                for m in s.tags:
                    reads[m].update(wv)
                for a in tg:
                    for b in s.tags:
                        if a == b:
                            continue
                        if ini:
                            init_edges[(a, b)]["attrs"].update(wv)
                        elif wv or lv:
                            e = edges[(a, b)]
                            e["attrs"].update(wv)
                            e["locals"].update(f"{x[1]}:{x[2]}" if x[0] == "local" else f"ret:{x[1]}" for x in lv)
                            e["statements"] += 1
    return edges, init_edges, reads, writes, init_writes, shared, writers, up


# ----------------------------------------------------------------------------------------------- empirical graph


def nochunks_z(path, public=False):
    """z per statistic from a trace file ('key a -> b (x SD)'), signed by the direction of the move. A held-out row's z
    is '[sealed]' (D0069): read from the private file when set, else (and with public) absent (None)."""
    out = {}
    text = path.read_text()
    priv = {} if public or "[sealed] SD)" not in text else \
        _SB.restore(str(Path(path).resolve().relative_to(HERE.parent)), {})
    for line in text.splitlines():
        m = re.match(r"\s+(\S+)\s+(\S+) -> (\S+) \(([\d.]+|\[sealed\]) SD\)(?: (up|down))?", line)
        if m and m.group(4) == "[sealed]":
            out[m.group(1)] = priv.get(m.group(1))
        elif m and m.group(5):  # values withheld, the move kept with its direction
            out[m.group(1)] = float(m.group(4)) * (1 if m.group(5) == "up" else -1)
        elif m:
            a, b, z = float(m.group(2)), float(m.group(3)), float(m.group(4))
            out[m.group(1)] = z if b >= a else -z
    return out


def held_out_z():
    """'restored' when the held-out statistics' z are read from the private file, else 'sealed' (D0069)."""
    return "restored" if _SB.available() else "sealed"


def empirical(mechs, T, public=False):
    """public: as without the private file, every held-out statistic's z absent (the blocks a checkout without it
    gives, D0069)."""
    D = json.load(DISCRIM.open())
    z = D["z"] if public else _SB.restore(Z_SITE, D["z"])
    zs = defaultdict(dict)
    for k, v in z.items():
        a, s = k.split("|", 1)
        zs[a][s] = None if public and _SB.held_out(s) else v
    abl_of = {}
    for m in mechs:
        for a in (m["certainty"].get("inputs") or {}).get("ablations", []):
            if a.endswith((".txt", ".md")):
                zs[a] = nochunks_z(HERE / a, public)
            abl_of.setdefault(m["id"], []).append(a)
    stats_of = {}
    for m in mechs:
        rd = [k for k in (m["certainty"].get("inputs") or {}).get("reads", []) if k in T]
        ho = m["certainty"]["performance"]["held_out_targets"]
        if m["id"] in PREREQUISITES:  # their held-out set is every performance target: no coupling can be read from it
            stats_of[m["id"]] = ([], "none: a prerequisite's targets are every performance-claim target")
            continue
        stats_of[m["id"]] = (sorted(set(rd)), "harness reads") if rd else (sorted(set(ho)), "held-out targets")
    edges = {}
    for a, abls in abl_of.items():
        for b, (S, basis) in stats_of.items():
            if not S:
                continue
            per = {}
            for s in S:
                vals = [zs[x][s] for x in abls if zs[x].get(s) is not None]  # None: a held-out statistic's z (D0069)
                if vals:
                    per[s] = max(vals, key=abs)
            if not per:
                continue
            absz = [abs(v) for v in per.values()]
            moved = {s: round(v, 1) for s, v in per.items() if abs(v) >= 3}
            edges[(a, b)] = {"ablations": abls, "statistics": len(per), "statistics_basis": basis,
                             "mean_abs_z": round(sum(absz) / len(absz), 2), "max_abs_z": round(max(absz), 1),
                             "moved_ge3": len(moved), "moved": dict(sorted(moved.items(), key=lambda kv: -abs(kv[1]))[:8]),
                             "shared_ablation": [x for x in abls if x in abl_of.get(b, [])]}
    # fan ablation: single-seed deltas on the P8 statistics
    fan = []
    fa = {json.load(p.open())["arm"]: json.load(p.open()) for p in sorted((HERE / "out").glob("fan-ablation-*.json"))}
    readers = defaultdict(list)
    for m in mechs:
        for k in (m["certainty"].get("inputs") or {}).get("reads", []):
            readers[k].append(m["id"])
    for arm, d in fa.items():
        parts = arm.split(",")
        if arm in ("base", "restated", "all"):
            ref = None if arm != "all" else "base"
        else:
            ref = "all" if parts[0] == "all" and len(parts) > 1 else ("curric" if arm == "curric,rate" else "base")
        if ref is None or ref not in fa:
            continue
        new = [p for p in parts if p not in ("all",) and p not in ref.split(",")]
        if ref == "base" and arm == "all":
            new = ["rate", "prep", "anchor", "limit", "intrinsic"]
        sub = []
        for p in new:
            if p == "rest":
                sub += ["vol", "effort", "nodecay", "testeffort"]
            elif p == "rest2":
                sub += ["vol2", "effort", "halfmean", "testeffort"]
            else:
                sub.append(p)
        ms = sorted({x for p in sub for x in FAN_ARMS.get(p, ([], ""))[0]})
        for stat in ("P8_pre_gain", "P8_pre_post"):
            dd = float(d[f"{stat}_reg"]) - float(fa[ref][f"{stat}_reg"])
            fan.append({"arm": arm, "against": ref, "mechanisms_neutralised": ms, "statistic": stat,
                        "read_by": readers.get(stat, []), "delta": round(dd, 3)})
    reads = {
        "can": [
            "the total effect of removing a mechanism on each of 342 scalar statistics, in base seed SDs (|z| >= 3 is "
            "moved; ablations on seeds 0-4 against base 0-9, base SD on 0-9; out/discrimination-v2/result-fixed.json)",
            "aggregated through a mechanism's own statistics, how much the rest of the model's removal disturbs what "
            "that mechanism is judged on: the empirical A -> B weight",
            "a statistic moved by A's removal and read by no other mechanism is A's own fingerprint (self, not coupling)",
            "fan ablation (out/fan-ablation-*.json): which lesson-gain multiplier carries P8's r(pre, gain), as deltas "
            "of a correlation (seed 0, N = 500, no seed SD)",
        ],
        "cannot": [
            "direct from indirect: a removal's z is the whole cascade, so A -> B cannot be told from A -> C -> B; the "
            "static graph is what says which edges are direct",
            "influence from the 10 mechanisms with no ablation (cognitive-load, response-and-within-task-learning, "
            "observation-measurement, state-estimation, value-achievement, item-memory, lesson-attachment, "
            "discussion-persuasion, summer-break, age-development): their outgoing weights are unknown, not zero",
            "influence onto a mechanism whose statistics are moved by nothing (age-development reads none; 24 banded "
            "statistics are moved by no ablation, DISCRIMINATION.md section 4)",
            "the two goal mechanisms apart: goals-behaviour and help-seeking-gaming share the no_goals ablation, so "
            "their outgoing rows are one measurement",
            "effects under |z| of about 2: removing a mechanism shifts the random stream for every later draw, which "
            "acts like a seed change",
            "the fan-ablation deltas as z: one seed, no between-seed SD, and the arms are partial neutralisations "
            "(terms set to population means), not removals",
        ],
    }
    return edges, fan, reads, abl_of, stats_of


# ----------------------------------------------------------------------------------------------- decomposition


def tarjan(nodes, adj):
    idx, low, on, st, out, c = {}, {}, set(), [], [], [0]

    def sc(v):
        idx[v] = low[v] = c[0]
        c[0] += 1
        st.append(v)
        on.add(v)
        for u in sorted(adj.get(v, ())):  # sorted: adjacency sets iterate in hash order, which reordered sccs_full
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

    sys.setrecursionlimit(10000)
    for v in nodes:
        if v not in idx:
            sc(v)
    return out


def modularity_split(nodes, W):
    """Greedy agglomerative modularity (Clauset, Newman & Moore 2004) on a symmetric weight dict."""
    m2 = sum(W.values())
    if m2 == 0:
        return [[n] for n in nodes], 0.0
    deg = defaultdict(float)
    for (a, b), w_ in W.items():
        deg[a] += w_
    comm = {n: {n} for n in nodes}
    cw = defaultdict(float)  # weight between communities (symmetric, both orders)
    for (a, b), w_ in W.items():
        cw[(a, b)] += w_
    cdeg = {n: deg[n] for n in nodes}

    def Q():
        q = 0.0
        for c, mem in comm.items():
            inside = sum(W.get((a, b), 0) for a in mem for b in mem)
            q += inside / m2 - (cdeg[c] / m2) ** 2
        return q

    best = (Q(), {k: set(v) for k, v in comm.items()})
    while len(comm) > 1:
        cand = None
        for (a, b), w_ in sorted(cw.items()):  # sorted: an exact tie in dq goes to the first pair by name
            if a >= b or a not in comm or b not in comm:
                continue
            dq = 2 * (w_ / m2 - cdeg[a] * cdeg[b] / m2 ** 2)
            if cand is None or dq > cand[0]:
                cand = (dq, a, b)
        if cand is None:
            break
        _, a, b = cand
        comm[a] |= comm.pop(b)
        cdeg[a] += cdeg.pop(b)
        for (x, y) in list(cw):
            if b in (x, y):
                w_ = cw.pop((x, y))
                x2, y2 = (a if x == b else x), (a if y == b else y)
                if x2 != y2:
                    cw[(x2, y2)] += w_
        q = Q()
        if q > best[0] + 1e-12:
            best = (q, {k: set(v) for k, v in comm.items()})
    blocks = sorted((sorted(v) for v in best[1].values()), key=lambda x: (-len(x), x))
    return blocks, best[0]


# ----------------------------------------------------------------------------------------------- the map


def build():
    sys.path.insert(0, str(HERE))
    import world  # noqa: E402  (switch values only; nothing is run)
    mechs = load_yaml(MECH)["mechanisms"]
    T = {e["key"]: e for e in __import__("targets_files").load(TARGETS.parent)["entries"]}
    C = {e["name"] for e in load_yaml(CONSTANTS)["entries"]}
    mod_consts = {n for n in vars(world) if n.isupper()}
    const_names = C | mod_consts
    c2m = defaultdict(set)
    for m in mechs:
        for n in m["certainty"]["support"].get("constant_names") or []:
            c2m[n].add(m["id"])
    an = Analyzer(WORLD.read_text(), world, const_names)
    stmts = an.run()
    tag(stmts, an, mechs, c2m)
    ids = [m["id"] for m in mechs]

    graphs = {}
    for label, act in (("base", True), ("all_code", False)):
        graphs[label] = static_graph(stmts, ids, act, an.params)
    edges, init_edges, reads, writes, init_writes, shared, writers, up = graphs["base"]
    edges_all = graphs["all_code"][0]

    # attribute classification (base): who writes each world attribute at run time, traced through glue
    runtime_writers = defaultdict(set)
    unowned_runtime = set()
    for s in stmts:
        if not s.active or s.init:
            continue
        for v in s.writes:
            if v[0] != "world" or v[1] in EXCLUDED_ATTRS:
                continue
            if s.tags:
                runtime_writers[v[1]] |= s.tags
                continue
            prods = {m for r in sorted(s.reads, key=repr) if r[0] != "stmt" for tg, _, _, ini in up(r, frozenset()) if not ini for m in tg}
            if prods:
                runtime_writers[v[1]] |= prods
            else:
                unowned_runtime.add(v[1])
    all_attrs = {v[1] for s in stmts for v in s.writes | s.reads if v[0] == "world"} - set(EXCLUDED_ATTRS)

    def kind(a):
        if a in runtime_writers:
            return "mechanism-written"
        if a in unowned_runtime:
            return "schedule"
        return "planted"

    # coverage of the tagging
    live = [s for s in stmts if s.active and not s.init and not s.pseudo]
    tagged = [s for s in live if s.tags]
    lines_of = defaultdict(set)
    for s in stmts:
        if s.active and not s.pseudo:
            for m in s.tags:
                lines_of[m].update(range(s.line, s.end + 1))
    live_lines = {ln for s in live for ln in range(s.line, s.end + 1)}
    unassigned = sorted({c for s in live for c in s.consts if c not in c2m} - {"K", "N_LEARNERS", "N_DOMAINS",
                                                                                   "PER_DOMAIN", "TAUGHT"})

    emp, fan, emp_reads, abl_of, stats_of = empirical(mechs, T)
    m_by = {m["id"]: m for m in mechs}

    # ---- buses: variables that carry an edge into a third or more of the mechanisms
    def vname(x):
        return f"w.{x}" if not (":" in x) else x
    carried = {}
    for (a, b), e in edges.items():
        carried[(a, b)] = {f"w.{x}" for x in e["attrs"]} | set(e["locals"])
    v_from, v_to = defaultdict(set), defaultdict(set)
    for (a, b), vs in carried.items():
        for v in vs:
            v_from[v].add(a)
            v_to[v].add(b)
    with_code = [i for i in ids if lines_of[i]]
    bus_min = max(3, round(len(with_code) / 3))
    # an integration function: one whose statements belong to INTEGRATION_MIN or more mechanisms; its locals, taken
    # together, are one bus when they reach bus_min mechanisms (attempt's locals are the attempt's outcome)
    fn_mechs = defaultdict(set)
    for s_ in stmts:
        if s_.active and not s_.pseudo:
            fn_mechs[s_.fn.split(".")[0].split("@")[0]] |= s_.tags
    integration = {f for f, ms in fn_mechs.items() if len(ms) >= INTEGRATION_MIN}

    def owner_fn(v):
        if v.startswith("w."):
            return None
        fn = v.split(":")[1] if v.startswith("ret:") else v.split(":")[0]
        return fn.split(".")[0].split("@")[0]
    grp_to = defaultdict(set)
    for v in v_to:
        f = owner_fn(v)
        if f in integration:
            grp_to[f] |= v_to[v]
    bus_fns = {f for f, t in grp_to.items() if len(t) >= bus_min}
    bus_vars = {v for v in v_to if len(v_to[v]) >= bus_min or owner_fn(v) in bus_fns}

    def bus_group(v):
        if v.startswith("w."):
            return "knowledge state" if v[2:] in ("theta",) else f"state {v[2:]}"
        fn = owner_fn(v)
        return BUS_NAMES.get(fn, f"{fn} locals")
    buses = defaultdict(lambda: {"vars": set(), "writers": set(), "readers": set()})
    for v in bus_vars:
        g = bus_group(v)
        buses[g]["vars"].add(v)
        buses[g]["writers"] |= v_from[v]
        buses[g]["readers"] |= v_to[v]
    BUS_DRIVE = {
        "knowledge state": "planted trajectory: theta (and L = k_tilde + M theta) replayed from a full base run, or "
                           "set on a grid of levels, held fixed while the block runs",
        "attempt outcome": "scripted attempt stream: correctness, guess, careless, protest and support flags drawn at "
                           "chosen rates (or replayed from a full run) per learner and item",
        "practice volume and selection": "fixed practice schedule: who attempts which component when, and how many "
                                         "times (replayed from a full run, or a designed schedule)",
    }

    # residual (private) graph: an edge survives if it carries at least one non-bus variable
    resid = {k: vs - bus_vars for k, vs in carried.items() if vs - bus_vars}
    adj_full, adj_res = defaultdict(set), defaultdict(set)
    for (a, b) in edges:
        adj_full[a].add(b)
    for (a, b) in resid:
        adj_res[a].add(b)
    fan_out = {i: sorted({b for (a, b) in edges if a == i}) for i in ids}
    fan_in = {i: sorted({a for (a, b) in edges if b == i}) for i in ids}
    rfan_out = {i: sorted({b for (a, b) in resid if a == i}) for i in ids}
    rfan_in = {i: sorted({a for (a, b) in resid if b == i}) for i in ids}
    readers_of = defaultdict(set)
    for m_, attrs in reads.items():
        for a in attrs:
            readers_of[a].add(m_)
    sccs_full = tarjan(ids, adj_full)
    sccs = tarjan(ids, adj_res)

    # modularity on the residual graph plus the empirical graph
    def split(emp_):
        W = defaultdict(float)
        for (a, b), vs in resid.items():
            w_ = sum(1.0 if v.startswith("w.") else 0.5 for v in vs)
            W[(a, b)] += w_
            W[(b, a)] += w_
        for (a, b), e in emp_.items():
            if a == b:
                continue
            w_ = max(0.0, e["mean_abs_z"] - 1.0)  # below 1 SD is seed noise
            W[(a, b)] += w_
            W[(b, a)] += w_
        linked = {x for (x, y) in W if W[(x, y)] > 0} | {y for (x, y) in W if W[(x, y)] > 0}
        blocks, Q = modularity_split([i for i in ids if i in linked], W)
        return blocks + [[i] for i in ids if i not in linked], Q, linked
    blocks, Q, linked = split(emp)
    # the blocks without the held-out statistics' z: what a checkout without the private file gives (D0069)
    if _SB.available():
        blocks_pub = split(empirical(mechs, T, public=True)[0])[0]
        names_pub = name_blocks(blocks_pub)
        block_pub_of = {i: names_pub[k] for k, b in enumerate(blocks_pub) for i in b}
    else:
        block_pub_of = None
    # robustness: the same split on the static private graph alone, and the share of pairs placed alike
    Ws = defaultdict(float)
    for (a, b), vs in resid.items():
        w_ = sum(1.0 if v.startswith("w.") else 0.5 for v in vs)
        Ws[(a, b)] += w_
        Ws[(b, a)] += w_
    blocks_s, Qs = modularity_split([i for i in ids if i in linked], Ws)
    bo = {i: k for k, b in enumerate(blocks) for i in b}
    bs_ = {i: k for k, b in enumerate(blocks_s) for i in b}
    pairs = [(x, y) for x in bo for y in bo if x < y and x in bs_ and y in bs_]
    agree = sum((bo[x] == bo[y]) == (bs_[x] == bs_[y]) for x, y in pairs) / max(1, len(pairs))
    block_names = name_blocks(blocks)
    block_of = {i: block_names[k] for k, b in enumerate(blocks) for i in b}
    block_pub_of = block_pub_of or block_of

    # agreement between the two graphs, where both can speak
    strong = [(a, b) for (a, b), e in emp.items() if a != b and e["moved_ge3"] > 0]
    testable = [(a, b) for (a, b) in resid if (a, b) in emp]
    agreement = {
        "empirical_pairs_with_a_move": len(strong),
        "of_them_with_a_static_edge": sum((a, b) in edges for a, b in strong),
        "of_them_with_a_private_static_edge": sum((a, b) in resid for a, b in strong),
        "private_static_edges_testable": len(testable),
        "of_them_empirically_silent": sorted(f"{a} -> {b}" for a, b in testable if emp[(a, b)]["max_abs_z"] < 2),
        "note": "a move with no static edge is an indirect (cascade) effect or a random-stream shift; a static edge the "
                "ablation does not move is coupling the targets cannot see (or one too small to matter)",
    }

    bus_writer = {i: sorted(g for g, d in buses.items() if i in d["writers"]) for i in ids}
    bus_reader = {i: sorted(g for g, d in buses.items() if i in d["readers"]) for i in ids}

    # leaves: feed at most one other mechanism privately (whatever they put on a bus); sources: read nothing private
    # from others; core: read from and feed many others privately (private fan-in >= CORE_IN, fan-out >= CORE_OUT)
    leaves, core, sources = [], [], []
    for i in ids:
        consumed = sorted(a for a in writes.get(i, ()) if readers_of[a] - {i})
        if len(rfan_out[i]) <= 1:
            leaves.append({"id": i, "fan_in": len(fan_in[i]), "private_fan_in": len(rfan_in[i]),
                           "private_fan_out": len(rfan_out[i]), "attrs_others_read": consumed,
                           "writes_buses": bus_writer[i], "reads_buses": bus_reader[i]})
        if len(rfan_in[i]) <= 1 and len(rfan_out[i]) >= 2:
            sources.append({"id": i, "private_fan_in": len(rfan_in[i]), "private_fan_out": len(rfan_out[i]),
                            "fan_out": len(fan_out[i]), "writes_buses": bus_writer[i]})
        if len(rfan_in[i]) >= CORE_IN and len(rfan_out[i]) >= CORE_OUT:
            core.append({"id": i, "private_fan_in": len(rfan_in[i]), "private_fan_out": len(rfan_out[i]),
                         "writes_buses": bus_writer[i], "in_main_private_scc": i in max(sccs, key=len)})
    core.sort(key=lambda x: -(x["private_fan_in"] + x["private_fan_out"]))

    # node records
    nodes = []
    for i in ids:
        c = m_by[i]["certainty"]
        st = [s for s in stmts if i in s.tags]
        srcs = defaultdict(int)
        for s in st:
            for x in s.tag_src[i]:
                srcs[x] += 1
        nodes.append({
            "id": i, "rung": c["rung"], "block": block_of[i], "block_without_held_out": block_pub_of[i],
            "statements": len([s for s in st if s.active]), "statements_switched_off": len([s for s in st if not s.active]),
            "tagged_by": dict(srcs), "functions": sorted({s.fn for s in st}),
            "reads": sorted(reads.get(i, ())), "writes": sorted(writes.get(i, ())),
            "init_writes": sorted(init_writes.get(i, ())),
            "fan_in": fan_in[i], "fan_out": fan_out[i], "private_fan_in": rfan_in[i], "private_fan_out": rfan_out[i],
            "writes_buses": bus_writer[i], "reads_buses": bus_reader[i],
            "influence_targets": c["influence"]["targets_depending"], "focus_score": c["focus_score"],
            "ablations": abl_of.get(i, []), "statistics": stats_of[i][0], "statistics_basis": stats_of[i][1],
            "line_share": round(len(lines_of[i]) / max(1, len(live_lines)), 3),
        })
    node_by = {n["id"]: n for n in nodes}
    moved_all = json.load(DISCRIM.open())["moved"]

    def block_targets(bs):
        tg = []
        for key in T:
            rdrs = {i for i in ids if key in (m_by[i]["certainty"].get("inputs") or {}).get("reads", [])}
            movers = {i for (i, abls) in abl_of.items() for a in abls
                      if not a.endswith((".txt", ".md")) and key in moved_all[a]}
            if rdrs and rdrs <= bs and movers <= bs:
                tg.append({"key": key, "role": T[key]["role"], "pattern": T[key]["pattern"],
                           "harness": (T[key].get("harness") or {}).get("function", "unspecified"),
                           "moved_by": sorted(movers)})
        return tg

    def plan_for(name, members, harness):
        bs = set(members)
        inputs = defaultdict(set)
        for (a, b), vs in resid.items():
            if b in bs and a not in bs:
                for v in vs:
                    inputs[v].add(a)
        rbuses = sorted({g for i in members for g in bus_reader[i]})
        wbuses = sorted({g for i in members for g in bus_writer[i]})
        planted = sorted({a for i in members for a in reads.get(i, ()) if kind(a) == "planted"})
        sched = sorted({a for i in members for a in reads.get(i, ()) if kind(a) == "schedule"})
        outs = sorted({a for i in members for a in writes.get(i, ()) if readers_of[a] - bs})
        downstream = sorted({y for i in members for y in fan_out[i]} - bs)
        upstream = sorted({y for i in members for y in rfan_in[i]} - bs)
        tg = block_targets(bs)
        share = round(len(set().union(*[lines_of[i] for i in members])) / max(1, len(live_lines)), 3)
        infl = sum(node_by[i]["influence_targets"] for i in members)
        foreign = len(inputs)
        if harness == "planned":
            feas, why = 1.0, "an isolation study is open (in progress); real response data on hand"
        elif foreign == 0:
            feas, why = 1.0, "no private input from outside: buses, planted state and the schedule drive it"
        elif foreign <= 4:
            feas, why = 0.7, "a few private inputs from outside, drivable by record-and-replay"
        elif foreign <= 12:
            feas, why = 0.4, "many private inputs from outside; record-and-replay of each"
        else:
            feas, why = 0.15, "reads most of the model privately; isolation buys little over a full run"
        if not tg and harness != "planned":
            feas *= 0.6
            why += "; no block-level target (one must be found, or it is judged only integrated)"
        elif not tg:
            why += "; judged on its own recovery or fit criterion, not a targets.yaml key"
        reach = len(downstream) + infl / 10
        score = round(reach * feas / (1 + len(upstream) + 0.5 * len(rbuses)), 3)
        data = sorted({REAL_DATA[i] for i in members if i in REAL_DATA})
        return {
            "block": name, "members": members, "harness": harness,
            "boundary_inputs": [{"var": v, "written_by": sorted(ws), "drive": DRIVE_REPLAY} for v, ws in sorted(inputs.items())],
            "buses_read": [{"bus": g, "drive": BUS_DRIVE.get(g, DRIVE_REPLAY)} for g in rbuses],
            "buses_written": wbuses,
            "planted_inputs": planted, "planted_drive": DRIVE_PLANTED,
            "schedule_inputs": sched, "schedule_drive": DRIVE_SCHEDULE,
            "real_data": data or ["none on hand"],
            "outputs_read_elsewhere": outs, "downstream_mechanisms": downstream, "upstream_private": upstream,
            "targets": tg or "none: no targets.yaml key is read and moved only by these mechanisms",
            "isolation_target": "; ".join([IN_PROGRESS[i] for i in members if i in IN_PROGRESS]
                                          + [REPORTED[i][1] for i in members if i in REPORTED]) or None,
            "cost": {"isolated_seconds_est": max(1, round(FULL_RUN_SECONDS * share)), "full_run_seconds": FULL_RUN_SECONDS,
                     "line_share": share,
                     "basis": "share of live world.py statement lines executed x a full N = 1,500 run (about 4 minutes, "
                              "PROCESS.md); an estimate from code size, not a timing; a harness that scripts the buses "
                              "skips the rest of the attempt loop"},
            "rank_inputs": {"downstream": len(downstream), "influence_targets": infl, "upstream_private": len(upstream),
                            "buses_read": len(rbuses), "foreign_private_inputs": foreign, "feasibility": feas,
                            "feasibility_basis": why},
            "rank_score": score,
        }

    blocks_out, plan = [], []
    for k, b in enumerate(blocks):
        name = block_names[k]
        bs = set(b)
        blocks_out.append({"name": name, "members": b,
                           "internal_private_edges": sum(1 for (x, y) in resid if x in bs and y in bs),
                           "cross_private_edges": sum(1 for (x, y) in resid if (x in bs) != (y in bs)),
                           "internal_edges": sum(1 for (x, y) in edges if x in bs and y in bs),
                           "cross_edges": sum(1 for (x, y) in edges if (x in bs) != (y in bs))})
        plan.append(plan_for(name, b, "exists" if len(b) == 1 and b[0] in REPORTED else
                             "planned" if any(i in IN_PROGRESS for i in b) and len(b) == 1 else "none"))
    plan.sort(key=lambda p: -p["rank_score"])
    for r, p in enumerate(plan, 1):
        p["rank"] = r
    single = [plan_for(i, [i], "exists" if i in REPORTED else "planned" if i in IN_PROGRESS else "none") for i in ids]
    single.sort(key=lambda p: -p["rank_score"])
    for r, p in enumerate(single, 1):
        p["rank"] = r

    params = {f"{p[1]}:{p[2]}" for p in an.params}
    hier = hierarchy(ids, m_by, resid, buses, bus_reader, reads, kind, block_targets, lines_of, live_lines, params)

    attrs = []
    for a in sorted(all_attrs):
        attrs.append({"attr": a, "kind": kind(a), "written_by": sorted(runtime_writers.get(a, ())),
                      "read_by": sorted(readers_of.get(a, ())), "bus": f"w.{a}" in bus_vars,
                      "init_by": sorted({m_ for m_, s_ in init_writes.items() if a in s_})})

    out = {
        "generated_by": "subsystems.py --export",
        "held_out_z": held_out_z(),
        "inputs": ["world.py", "mechanisms.yaml", "constants.yaml", "targets.yaml", "out/discrimination-v2/result-fixed.json",
                   "out/NOCHUNKS-R5.txt", "out/fan-ablation-*.json"],
        "method": {
            "static": "ast parse of world.py; statements tagged by mechanism constants, equation line ranges and small "
                      "named functions; flow-insensitive def-use through untagged statements; index-only uses "
                      "(subscript slices, comp()) are not value flow; base = live at world.py defaults (switches "
                      "evaluated, functions reachable only from switched-off code dropped)",
            "buses": f"a variable carrying edges into >= {bus_min} mechanisms (a third of those with code) is a bus; "
                     "the private graph keeps an edge only if it carries a non-bus variable",
            "empirical": "out/discrimination-v2/result-fixed.json z (and out/NOCHUNKS-R5.txt) aggregated over the reading mechanism's "
                         "statistics; fan ablation as single-seed deltas",
            "blocks": "greedy modularity (Clauset-Newman-Moore) on the private graph (attribute 1, local 0.5 per "
                      "variable) plus empirical (mean |z| - 1)+, symmetrised",
            "rank": "(downstream mechanisms + influence/10) x feasibility / (1 + private upstream + buses read / 2)",
        },
        "coverage": {"live_statements": len(live), "tagged": len(tagged),
                     "tagged_share": round(len(tagged) / max(1, len(live)), 3),
                     "dead_functions_at_defaults": sorted(set(an.funcs) - an.live),
                     "unassigned_constants_read": unassigned,
                     "note": "an untagged statement is glue: data passes through it and it belongs to no mechanism; "
                             "constants on live code that no mechanism lists are unassigned (switches, rivals, sizes)"},
        "excluded_attrs": EXCLUDED_ATTRS,
        "index_functions": INDEX_FUNCS,
        "buses": [{"bus": g, "vars": sorted(d["vars"]), "writers": sorted(d["writers"]), "readers": sorted(d["readers"]),
                   "drive": BUS_DRIVE.get(g, DRIVE_REPLAY)} for g, d in sorted(buses.items(), key=lambda kv: (-len(kv[1]["readers"]), kv[0]))],
        "nodes": nodes,
        "attributes": attrs,
        "edges_static": [{"from": a, "to": b, "attrs": sorted(e["attrs"]), "locals": sorted(e["locals"])[:15],
                          "n_locals": len(e["locals"]), "private": (a, b) in resid,
                          "private_vars": sorted(resid.get((a, b), ()))[:15], "statement_links": e["statements"]}
                         for (a, b), e in sorted(edges.items())],
        "edges_static_switched_off_only": [{"from": a, "to": b, "attrs": sorted(e["attrs"])}
                                           for (a, b), e in sorted(edges_all.items()) if (a, b) not in edges],
        "edges_init": [{"from": a, "to": b, "attrs": sorted(e["attrs"])} for (a, b), e in sorted(init_edges.items())
                       if (a, b) not in edges and e["attrs"]],
        "shared_statements": [{"a": a, "b": b, "statements": n} for (a, b), n in sorted(shared.items(), key=lambda x: (-x[1], x[0]))],
        "edges_empirical": [{"from": a, "to": b, **e} for (a, b), e in sorted(emp.items())],
        "fan_ablation": fan,
        "graph_agreement": agreement,
        "empirical_reads": emp_reads,
        "sccs_full": [c for c in sccs_full if len(c) > 1] + [[c[0]] for c in sccs_full if len(c) == 1],
        "sccs_private": [c for c in sccs if len(c) > 1] + [[c[0]] for c in sccs if len(c) == 1],
        "modularity_Q": round(Q, 3),
        "robustness": {"static_only_blocks": blocks_s, "static_only_Q": round(Qs, 3),
                       "pair_agreement_with_combined": round(agree, 3),
                       "note": "blocks from the private static graph alone, and the share of mechanism pairs that both "
                               "splits put together or apart alike"},
        "blocks": blocks_out,
        "leaves": leaves,
        "sources": sources,
        "core": core,
        "isolation_plan": plan,
        "isolation_candidates_single": single,
        "validation_levels_rule": "isolated -> subsystem -> integrated (PLAYBOOK 5b, Validation hierarchy); integrated "
                                  "is the mechanism's certainty rung; isolated and subsystem are none until an "
                                  "isolation test has reported",
        "hierarchy": hier,
    }
    return out


# ----------------------------------------------------------------------------------------------- nested hierarchy

HOOK_MAX = 2  # a node whose undrivable inputs sit in at most this many functions is feasible once they are hooked

BUS_DRIVABLE = {  # the buses, as boundary inputs a harness drives (layer 5). The first four were named by hand; the
    # bus rule (a third of the mechanisms with code) also finds the last four at world.py's current defaults, which had
    # no entry and exported drivable_by null until 4 Nov 2026
    "attempt outcome": "fixed-schedule",
    "knowledge state": "planted-state",
    "practice volume and selection": "fixed-schedule",
    "state gaming": "planted-state",
    "lessons locals": "fixed-schedule",
    "state goal_state": "planted-state",
    "goals locals": "fixed-schedule",
    "v8e2_floor_tau locals": "fixed-schedule",
}
BUS_HOW = {
    "attempt outcome": "scripted attempt stream (correctness, guess, careless, protest and support flags at chosen rates, "
                       "or replayed from a full run); real response logs (ASSISTments, EdNet, Eedi) can supply the "
                       "correctness stream",
    "knowledge state": "theta planted per learner and component (drawn as build() does, on a grid of levels, or a "
                       "trajectory replayed from a full base run) and held while the subsystem runs",
    "practice volume and selection": "fixed practice schedule: who attempts which component when, how many times "
                                     "(replayed from a full run, or a designed schedule)",
    "state gaming": "w.gaming planted per learner (a chosen share gaming, or the run's trajectory replayed)",
    "lessons locals": "lesson outcomes (attachment A, encoded, gain per learner and component) replayed from a "
                      "seed-matched full run, or lessons() stubbed to a designed schedule",
    "state goal_state": "w.goal_state planted per learner and domain (drawn as build() does, or the run's trajectory "
                        "replayed)",
    "goals locals": "goals() stubbed to return a replayed or chosen goal sequence",
    "v8e2_floor_tau locals": "v8e2_floor_tau() stubbed to return a replayed or chosen disengagement floor",
}


def drive_of(v, kind, params):
    """drivable_by for one private boundary input, with how."""
    if v.startswith("w."):
        k = kind(v[2:])
        if k == "planted":
            return "planted-state", DRIVE_PLANTED
        if k == "schedule":
            return "fixed-schedule", DRIVE_SCHEDULE
        return "fixed-schedule", "a world attribute another mechanism writes: " + DRIVE_REPLAY
    if v.startswith("ret:"):
        return "fixed-schedule", (f"stub {v[4:]}() to return a replayed or chosen sequence (its return value is the "
                                  "only thing the subsystem reads from it)")
    if v in params:
        return "fixed-schedule", (f"a parameter of {v.split(':')[0]}(): call it with replayed or chosen arguments")
    return "none", (f"a value local to {v.split(':')[0]}() computed by an outside mechanism's statements in the same "
                    "function body: driving it needs the function split at that statement (or a hook) first")


def hierarchy(ids, m_by, resid, buses, bus_reader, reads, kind, block_targets, lines_of, live_lines, params):
    """The nested subsystem hierarchy (layer 5), smallest_subsystem lookup and the focus path.

    Merge rule (deterministic, agglomerative, average linkage on the private graph):
    - the weight of a private edge A -> B is the number of non-bus variables it carries, a world attribute counting 1
      and a function local or return value 0.5 (the weighting the modularity split uses), symmetrised: w(A, B) =
      w(A -> B) + w(B -> A). Bus variables (attempt outcome, theta, practice volume and selection, gaming) carry no
      weight: a bus is a boundary input every subsystem can be driven on, not a reason to merge;
    - start from one node per mechanism; at each step merge the two current nodes with the largest linkage
      L(X, Y) = sum of w(a, b) over a in X, b in Y, divided by |X| |Y| (on two single mechanisms L is the edge
      weight itself, so the first merges follow the strongest private edges; dividing by size stops a large node
      absorbing everything on its edge count alone);
    - ties: larger L, then the smaller merged node, then the alphabetically first sorted member list;
    - nodes with no private edge between them are never merged by the rule; whatever is still apart when no linked
      pair is left is joined at the root (the whole model), with the reason recorded (joined only by buses).
    Node ids: m:<mechanism> for a leaf, S01, S02, ... in merge order, and ROOT.

    A node's harness is feasible when every boundary input can be driven; "with k hook(s)" when the undrivable ones
    (function locals an outside mechanism computes in the same function body) sit in k <= HOOK_MAX functions, each of
    which must be split before the harness can drive it. The focus path takes the nodes with a planned or existing
    harness, or a feasible one (hooks allowed), that have a target judgeable alone (or their own recovery criterion),
    ordered by size then merge order, keeps a node only if it judges a target no earlier step does, and ends at ROOT."""
    W = defaultdict(float)
    for (a, b), vs in resid.items():
        w_ = sum(1.0 if v.startswith("w.") else 0.5 for v in vs)
        W[(a, b)] += w_
        W[(b, a)] += w_
    nodes = {}

    def lines_cost(members):
        share = len(set().union(*[lines_of[i] for i in members])) / max(1, len(live_lines))
        return max(1, round(FULL_RUN_SECONDS * share)), round(share, 3)

    def describe(nid, members, children, merge_link=None, merge_edges=None, reason=None):
        bs = set(members)
        bi = defaultdict(set)
        for (a, b), vs in resid.items():
            if b in bs and a not in bs:
                for v in vs:
                    bi[v].add(a)
        binputs = []
        for v in sorted(bi):
            for a in sorted(bi[v]):
                d, how = drive_of(v, kind, params)
                binputs.append({"variable": v, "from_mechanism": a, "drivable_by": d, "how": how, "bus": False})
        for g in sorted({g for i in members for g in bus_reader[i]}):
            outside = sorted(set(buses[g]["writers"]) - bs)
            if not outside:
                continue
            binputs.append({"variable": f"bus: {g}", "from_mechanism": ", ".join(outside), "writers_outside": outside,
                            "drivable_by": BUS_DRIVABLE.get(g, "fixed-schedule"), "how": BUS_HOW.get(g, DRIVE_REPLAY),
                            "bus": True})
        planted = sorted({a for i in members for a in reads.get(i, ()) if kind(a) == "planted"})
        sched = sorted({a for i in members for a in reads.get(i, ()) if kind(a) == "schedule"})
        tg = block_targets(bs)
        vl = {}
        for lev in ("isolated", "subsystem", "integrated"):
            cnt = defaultdict(int)
            for i in members:
                cnt[str((m_by[i].get("validation_levels") or {}).get(lev, "none"))] += 1
            vl[lev] = dict(sorted(cnt.items()))
        own = [i for i in members if i in IN_PROGRESS]
        if len(members) == 1 and members[0] in REPORTED:
            harness, note = "exists", REPORTED[members[0]][1]
        elif len(members) == 1 and own:
            harness, note = "planned", IN_PROGRESS[members[0]]
        else:
            harness = "none"
            note = ("no subsystem harness yet" + (f"; member isolation tests planned: {', '.join(own)}" if own else ""))
        undrivable = [x for x in binputs if x["drivable_by"] == "none"]
        feasible = not undrivable
        hooks = sorted({x["variable"].split(":")[0] + "()" for x in undrivable})
        cost, share = lines_cost(members)
        rec = {
            "id": nid, "size": len(members), "members": sorted(members), "parent": None, "children": children,
            "internal_edges": sum(1 for (x, y) in resid if x in bs and y in bs),
            "internal_weight": round(sum(w_ for (x, y), w_ in W.items() if x in bs and y in bs and x < y), 1),
            "boundary_inputs": binputs,
            "boundary_summary": {k: sum(1 for x in binputs if x["drivable_by"] == k)
                                 for k in ("planted-state", "fixed-schedule", "real-data", "none")},
            "exogenous_inputs": {"planted": planted, "schedule": sched,
                                 "note": "state build() plants and the calendar/class schedule: drivable as in a full run"},
            "targets_judgeable_alone": [t["key"] for t in tg],
            "targets_detail": tg,
            "validation_levels": {"members": vl, "this_node": "none" if len(members) > 1 else
                                  (m_by[members[0]].get("validation_levels") or {}).get("isolated", "none"),
                                  "note": "counts of members at each level (mechanisms.yaml validation_levels); no "
                                          "subsystem test has reported"},
            "harness": harness, "harness_note": note,
            "harness_feasible": feasible,
            "harness_feasible_basis": ("every private boundary input and bus can be driven" if feasible else
                                       f"{len(undrivable)} boundary inputs are function locals no harness can reach "
                                       "without splitting the function: " +
                                       ", ".join(sorted({x['variable'] for x in undrivable})[:6])),
            "hooks_needed": hooks,
            "harness_feasibility": "feasible" if feasible else (f"with {len(hooks)} hook(s)" if len(hooks) <= HOOK_MAX
                                                                else "not feasible"),
            "est_cost_s": cost, "line_share": share,
        }
        if merge_link is not None:
            rec["merge_linkage"] = round(merge_link, 3)
            rec["merge_edges"] = merge_edges
        if reason:
            rec["merge_reason"] = reason
        return rec

    order = []
    for i in sorted(ids):
        nodes[f"m:{i}"] = describe(f"m:{i}", [i], [])
        order.append(f"m:{i}")
    cur = {f"m:{i}": frozenset([i]) for i in ids}
    k = 0
    while len(cur) > 1:
        best = None
        keys = sorted(cur)
        for x in range(len(keys)):
            for y in range(x + 1, len(keys)):
                X, Y = cur[keys[x]], cur[keys[y]]
                tot = sum(W.get((a, b), 0.0) for a in X for b in Y)
                if tot <= 0:
                    continue
                L = tot / (len(X) * len(Y))
                key = (-L, len(X) + len(Y), sorted(X | Y))
                if best is None or key < best[0]:
                    best = (key, keys[x], keys[y], L)
        if best is None:
            break
        _, kx, ky, L = best
        X, Y = cur.pop(kx), cur.pop(ky)
        k += 1
        nid = f"S{k:02d}"
        me = []
        for a in sorted(X | Y):
            for b in sorted(X | Y):
                if ((a in X and b in Y) or (a in Y and b in X)) and (a, b) in resid:
                    vs = resid[(a, b)]
                    me.append({"from": a, "to": b, "weight": round(sum(1.0 if v.startswith("w.") else 0.5 for v in vs), 1),
                               "vars": sorted(vs)[:8], "n_vars": len(vs)})
        me.sort(key=lambda e: (-e["weight"], e["from"], e["to"]))
        ch = sorted([kx, ky])
        nodes[nid] = describe(nid, sorted(X | Y), ch, L, me[:10])
        for c in ch:
            nodes[c]["parent"] = nid
        cur[nid] = X | Y
        order.append(nid)
    if len(cur) > 1:
        ch = sorted(cur)
        nodes["ROOT"] = describe("ROOT", sorted(set().union(*cur.values())), ch, 0.0, [],
                                 "the remaining nodes share no private edge; they are joined only through the buses")
        for c in ch:
            nodes[c]["parent"] = "ROOT"
        order.append("ROOT")
    else:
        last = next(iter(cur))
        nodes[last]["merge_reason"] = (nodes[last].get("merge_reason") or "") + " (the whole model)"
        nodes["ROOT"] = nodes.pop(last)
        nodes["ROOT"]["id"] = "ROOT"
        for c in nodes["ROOT"]["children"]:
            nodes[c]["parent"] = "ROOT"
        order[-1] = "ROOT"
    root = "ROOT"
    depth = {root: 0}
    for nid in reversed(order):
        for c in nodes[nid]["children"]:
            depth[c] = depth[nid] + 1
    for nid in order:
        nodes[nid]["depth"] = depth[nid]
        nodes[nid]["merge_order"] = order.index(nid)

    ancestors = {}
    for i in ids:
        chain, c = [], f"m:{i}"
        while c:
            chain.append(c)
            c = nodes[c]["parent"]
        ancestors[i] = chain

    # focus path: qualifying nodes (a harness, planned or existing, or a feasible one; and something to judge it on),
    # smallest first, then upward in merge order; a node is a step only if it judges a target no earlier step does
    def qualifies(n):
        judged = bool(n["targets_judgeable_alone"]) or n["harness"] in ("planned", "exists")
        return judged and (n["harness"] in ("planned", "exists") or n["harness_feasibility"] != "not feasible")
    cand = sorted((nodes[n] for n in order if n != root and qualifies(nodes[n])),
                  key=lambda n: (n["size"], n["merge_order"]))
    path, seen_t, seen_m = [], set(), set()
    for n in cand + [nodes[root]]:
        new_t = [t for t in n["targets_judgeable_alone"] if t not in seen_t]
        if n["id"] != root and not new_t and n["harness"] not in ("planned", "exists"):
            continue
        sub = [p for p in path if set(p["members"]) <= set(n["members"])]
        closed = sorted({x["variable"] + " <- " + x["from_mechanism"] for p in sub
                         for x in nodes[p["node"]]["boundary_inputs"] if not x["bus"]
                         and x["from_mechanism"] in n["members"]})
        path.append({
            "step": len(path) + 1, "node": n["id"], "members": n["members"], "size": n["size"],
            "builds_on": [p["node"] for p in sub if not any(set(p["members"]) < set(q["members"]) for q in sub)],
            "adds_members": sorted(set(n["members"]) - seen_m),
            "adds_targets": new_t,
            "closes_inputs": len(closed), "closes_inputs_examples": closed[:6],
            "boundary_inputs_left": len(n["boundary_inputs"]),
            "harness": n["harness"], "harness_feasible": n["harness_feasible"],
            "harness_feasibility": n["harness_feasibility"], "hooks_needed": n["hooks_needed"],
            "est_cost_s": n["est_cost_s"],
            "why": ("planned isolation test (" + n["harness_note"] + ")" if n["harness"] == "planned" else
                    "the whole model: every target, judged integrated" if n["id"] == root else
                    ("feasible harness" if n["harness_feasible"] else
                     "feasible once " + ", ".join(n["hooks_needed"]) + " is split so its outside inputs can be driven")
                    + f"; {len(new_t)} target(s) no smaller step can judge"),
        })
        seen_t |= set(new_t)
        seen_m |= set(n["members"])
    return {
        "rule": " ".join(hierarchy.__doc__.split("Merge rule", 1)[1].split()),
        "buses_as_boundary_inputs": {g: {"drivable_by": BUS_DRIVABLE.get(g), "how": BUS_HOW.get(g)} for g in sorted(buses)},
        "drivable_by_values": {
            "planted-state": "set at the start and held (as build() plants it, or on a chosen grid)",
            "fixed-schedule": "a sequence fed in over the run: replayed from a seed-matched full run, a designed schedule, "
                              "a stubbed function's returns, or a function called with chosen arguments",
            "real-data": "an observed stream from a corpus on hand (DATASETS.md); none of the private inputs is one "
                         "today, the attempt-outcome bus can be",
            "none": "a function local computed by an outside mechanism inside the same function body",
        },
        "targets_rule": "a target is judgeable alone when every mechanism whose harness reads it (inputs.reads) and every "
                        "mechanism whose ablation moves it (out/discrimination-v2/result-fixed.json moved) is a member",
        "cost_rule": "share of live world.py statement lines the members execute x a full N = 1,500 run (240 s); an "
                     "estimate from code size, not a timing",
        "root": root,
        "order": order,
        "nodes": [nodes[n] for n in order],
        "ancestors": ancestors,
        "focus_path": path,
    }


def smallest_subsystem(selected, H):
    """The smallest hierarchy node containing every selected mechanism (H: the export's `hierarchy`)."""
    chains = [H["ancestors"][i] for i in selected]
    if not chains:
        return None
    common = set(chains[0]).intersection(*map(set, chains[1:]))
    return next(c for c in chains[0] if c in common)


THEMES = [  # block names: the theme sharing most members with a block names it (each name used once)
    ("knowledge growth and retention", {"coupling", "lesson-attachment", "memory-forgetting", "spacing", "summer-break",
                                        "known-state", "familiarity-recognition", "discussion-persuasion"}),
    ("motivation, beliefs and behaviour", {"self-concept-comparison", "value-achievement", "attribution-persistence",
                                           "goals-behaviour", "belonging-identity", "help-seeking-gaming",
                                           "peer-help-networks", "age-development"}),
    ("attempt and response", {"response-and-within-task-learning", "cognitive-load", "chunking",
                              "observation-measurement", "task-class-rich-tasks", "effort-state"}),
    ("misconceptions and transfer", {"misconceptions", "option-elimination", "transfer-span"}),
    ("item memory and discrimination", {"item-memory", "discrimination", "parental-help"}),
]


def name_blocks(blocks):
    """A readable name per block, from its members."""
    names, used = {}, set()
    for k, b in enumerate(blocks):
        if len(b) == 1:
            names[k] = f"{b[0]} (alone)"
            continue
        cands = sorted(((len(t & set(b)), -j, nm) for j, (nm, t) in enumerate(THEMES) if nm not in used), reverse=True)
        nm = cands[0][2] if cands and cands[0][0] else " + ".join(b[:2])
        used.add(nm)
        names[k] = nm
    return names


BEGIN = "    # subsystems.py --write-yaml (validation hierarchy, PLAYBOOK 5b)"


def yaml_blocks(S, mechs):
    """validation_levels and isolation per mechanism. boundary_inputs: the buses it reads (it does not write) and the
    private variables it reads from mechanisms outside its block."""
    node = {n["id"]: n for n in S["nodes"]}
    single = {p["block"]: p for p in S["isolation_candidates_single"]}
    blk = {p["block"]: p for p in S["isolation_plan"]}
    out = {}
    for m in mechs:
        i = m["id"]
        n = node[i]
        bp = blk[n["block"]]
        mine = single[i]
        foreign = set()
        for x in mine["boundary_inputs"]:
            if set(x["written_by"]) <= set(bp["members"]):
                continue
            v = x["var"]
            foreign.add(v if v.startswith(("w.", "ret:")) else f"locals of {v.split(':')[0].split('.')[0]}()")
        foreign = sorted(foreign)
        bi = [f"bus: {g}" for g in sorted(n["reads_buses"])] + foreign
        harness = "exists" if i in REPORTED else "planned" if i in IN_PROGRESS else "none"
        vl = {"isolated": "none", "subsystem": "none", "integrated": m["certainty"]["rung"]}
        if i in REPORTED:  # (rung, note) at the isolated level, or (rung, note, level) for a block run (rig 1)
            vl[REPORTED[i][2] if len(REPORTED[i]) > 2 else "isolated"] = REPORTED[i][0]
        iso = {"block": n["block"], "boundary_inputs": bi, "harness": harness}
        if n.get("block_without_held_out", n["block"]) != n["block"]:  # the block rests on held-out z (D0069)
            iso = {"block": n["block"], "block_without_held_out": n["block_without_held_out"], "boundary_inputs": bi,
                   "harness": harness}
        if i in IN_PROGRESS:
            iso["harness_note"] = IN_PROGRESS[i]
        elif i in REPORTED:
            iso["harness_note"] = REPORTED[i][1]
            if len(REPORTED[i]) > 3:  # (rung, note, level, extra isolation fields: rung_evidence)
                iso.update(REPORTED[i][3])
        out[i] = (vl, iso)
    return out


def write_yaml(S):
    mechs = load_yaml(MECH)["mechanisms"]
    blocks = yaml_blocks(S, mechs)
    lines = MECH.read_text().splitlines()
    res, skip, cur = [], False, None
    for ln in lines:
        if ln == BEGIN:
            skip = True
            continue
        if skip:
            if ln.startswith(("    validation_levels:", "    isolation:", "      ")):
                continue
            skip = False
        m = re.match(r"  - id: (\S+)$", ln)
        res.append(ln)
        if m:
            i = m.group(1)
            vl, iso = blocks[i]
            res.append(BEGIN)
            res.append("    validation_levels: " + json.dumps(vl))
            dumped = yaml.safe_dump({"isolation": iso}, sort_keys=False, width=110, default_flow_style=False).rstrip()
            res += ["    " + x for x in dumped.splitlines()]
    MECH.write_text("\n".join(res) + "\n")
    # verify
    M2 = load_yaml(MECH)["mechanisms"]
    for m in M2:
        assert m["validation_levels"] == blocks[m["id"]][0], m["id"]
        assert m["isolation"] == blocks[m["id"]][1], m["id"]
    return len(M2)


def summary(S):
    p = print
    c = S["coverage"]
    p(f"static: {c['tagged']} of {c['live_statements']} live statements tagged ({c['tagged_share']:.0%}); "
      f"{len(S['edges_static'])} base edges ({sum(e['private'] for e in S['edges_static'])} private), "
      f"{len(S['edges_static_switched_off_only'])} more in switched-off code; {len(S['edges_empirical'])} empirical pairs")
    for b in S["buses"]:
        p(f"  bus {b['bus']}: {len(b['writers'])} writers -> {len(b['readers'])} readers ({', '.join(b['writers'])})")
    p(f"SCCs > 1: full {[len(x) for x in S['sccs_full'] if len(x) > 1]}, private "
      f"{[x for x in S['sccs_private'] if len(x) > 1]}; modularity Q {S['modularity_Q']}")
    for b in S["blocks"]:
        p(f"  block {b['name']}: {', '.join(b['members'])} (private in {b['internal_private_edges']}, "
          f"cross {b['cross_private_edges']})")
    p("core: " + ", ".join(f"{x['id']} ({x['private_fan_in']}/{x['private_fan_out']})" for x in S["core"]))
    p("sources: " + ", ".join(f"{x['id']} (private in {x['private_fan_in']}, out {x['private_fan_out']})" for x in S["sources"]))
    p("leaves: " + ", ".join(f"{x['id']} (in {x['fan_in']}, private out {x['private_fan_out']})" for x in S["leaves"]))
    for lab, rows in (("blocks", S["isolation_plan"]), ("single mechanisms", S["isolation_candidates_single"][:12])):
        p(f"isolation plan ({lab}):")
        for x in rows:
            tg = x["targets"] if isinstance(x["targets"], str) else ", ".join(t["key"] for t in x["targets"])
            p(f"  {x['rank']}. {x['block']} score {x['rank_score']} private inputs {len(x['boundary_inputs'])} "
              f"buses {[b['bus'] for b in x['buses_read']]} cost ~{x['cost']['isolated_seconds_est']}s; "
              f"targets: {tg[:100]}")


def summary_hierarchy(S):
    H = S["hierarchy"]
    n = {x["id"]: x for x in H["nodes"]}
    print(f"hierarchy: {len(H['nodes'])} nodes ({sum(1 for x in H['nodes'] if x['size'] > 1)} merges), root children "
          f"{n['ROOT']['children']}")
    for x in H["nodes"]:
        if x["size"] > 1 and x["size"] <= 4:
            print(f"  {x['id']} L {x.get('merge_linkage')}: {', '.join(x['members'])}; inputs {len(x['boundary_inputs'])} "
                  f"(none {x['boundary_summary']['none']}); targets {x['targets_judgeable_alone']}")
    print("focus path:")
    for p in H["focus_path"]:
        print(f"  {p['step']}. {p['node']} ({p['size']}) +members {p['adds_members']} +targets {p['adds_targets'][:8]} "
              f"harness {p['harness']} {p['harness_feasibility']} {p['hooks_needed']} ~{p['est_cost_s']}s")


# ----------------------------------------------------------------------------------------------- phase-split mode

OUT_PHASE = HERE / "out" / "ledger" / "subsystems-phase.json"
# Real data that can drive a boundary input of a phase block (data/ATLAS.md, registered datasets; capability index in
# brackets). Keyed by the variable (a world attribute or a function's return), read by hand 4 Nov 2026 against what the
# variable holds in world.py. A variable with no entry has no dataset that observes it at its grain.
PHASE_DATA = {
    "w.value": (["timss2019-idb-student", "pisa2022", "hsls09"], "value / liking of maths per learner (C14)"),
    "w.beta": (["timss2019-idb-student", "pisa2022", "hsls09"], "self-concept / confidence per learner (C13)"),
    "w.climate": (["timss2019-idb-student"], "class-level value climate: class means of the value scale, IDCLASS (C14)"),
    "w.ident": (["hsls09"], "maths identity (C15)"),
    "w.tsup": (["pisa2022"], "teacher support index (C15)"),
    "w.engage": (["pisa2022"], "engagement proxies (homework time, effort items); weak fit (C20)"),
    "w.yesterday_acc": (["assist2012", "junyi2020", "xes3g5m"], "accuracy on the previous practice day (C20)"),
    "w.week_correct": (["assist2012", "junyi2020", "xes3g5m"], "weekly correct counts (C20)"),
    "w.week_n": (["assist2012", "junyi2020", "xes3g5m"], "weekly attempt counts (C20)"),
    "w.last_prac": (["assist2012", "ednet-kt1", "xes3g5m"], "time since the component was last practised, from "
                    "timestamped logs (C2)"),
    "w.last_fail": (["assist2012", "xes3g5m"], "time of the last failure on the component (C1, C2)"),
    "ret:calendar": (["assist2012", "ednet-kt1", "xes3g5m"], "the practice calendar (who practises when) from "
                     "timestamped logs (C20)"),
    "space:gap": (["duolingo-hlr", "assist2012", "ednet-kt1"], "lag since the previous exposure (C2)"),
    "space:last": (["duolingo-hlr", "assist2012", "ednet-kt1"], "time of the previous exposure (C2)"),
    "w.half": (["duolingo-hlr"], "half-life per learner and item (adults; C2)"),
    "w.pK": (["assist2012", "eedi-neurips2020"], "prior correctness on the component as a knowledge proxy (C24)"),
    "w.prof": (["assist2012", "eedi-neurips2020"], "prior correctness on the component as a knowledge proxy (C24)"),
    "known:frac": (["assist2012", "eedi-neurips2020"], "share correct so far on the component (C24)"),
    "fires:frac": (["eedi-neurips2020"], "misconception distractor chosen (C9)"),
    "reason:frac": (["delidata"], "answers before discussion (adults; C17)"),
    "ret:reason": (["delidata"], "answers before discussion (adults; C17)"),
    "bus: attempt outcome": (["assist2012", "ednet-kt1", "eedi-neurips2020"], "first-attempt correctness stream (C24)"),
    "bus: practice volume and selection": (["junyi2020", "xes3g5m", "assist2012"], "who practises which component "
                                           "when, and how much (C19, C20)"),
}


def _unit(m, ph):
    return f"{m} @ {ph}"


def _vw(vs):
    return sum(1.0 if v.startswith("w.") else 0.5 for v in vs)


def phase_split():
    """Phase-split mode (4 Nov 2026: isolation and validation units are phase blocks, not mechanisms).

    Nodes are (mechanism, step phase) units as tangle_classification.py defines them (its `phase()`: the phase of
    school_day a statement runs in, the attempt split at its outcome y, or the harness entry it runs under; test and
    probe entries are readouts and make no unit). Edges are that script's CAUSAL private routes only (implementation
    routes are dropped), from every phase the producer statement can run in to every phase the reader can: a
    same-step edge when the route is same-step (or both) and the two phases can meet inside one step in that order
    (both in school_day with the producer's phase not later, or both under the same harness entry); a lagged edge
    when the route is lagged (or both), in any phase pairing. Phase blocks are the strongly connected components of
    the same-step graph, every unit in exactly one block (a singleton is a block of one). Within a block the
    same-step edges that remain are the simultaneous structure, with the fewest of them whose lag breaks every loop
    (graph_analysis.mfas_exact). Boundary inputs of a block: lagged edges from units outside it (state from an earlier
    attempt, day, week or harness call), same-step edges from upstream blocks (the condensation is acyclic, so these
    come from blocks that finish first in the step), and the buses its mechanisms read with writers outside it (bus
    reads are at mechanism grain: the route record keeps private routes only). Each is driven by planted state, a
    fixed schedule, or real data (PHASE_DATA names the data/ATLAS.md dataset where one observes the variable). A
    member mechanism's own state written in its other phases is also an input, at the same grain (the route record
    has no route within one mechanism). Targets judgeable on a node alone: hierarchy()'s rule (every reader and every
    ablation mover of the target is a member mechanism) at phase grain, so each of those mechanisms must have ALL its
    units in the node (a target moves with every phase of its mechanisms; which phase a harness reads is not
    resolved); the root judges every target with a reader, integrated. Hierarchy and focus path over blocks: hierarchy()'s average
    linkage on the undirected block graph (same-step and lagged causal edges, a world attribute 1 and a local 0.5 per
    variable), sizes counted in units; the focus path takes the feasible nodes with a target no smaller step judges,
    smallest first, ending at the whole model."""
    sys.path.insert(0, str(HERE))
    import tangle_classification as TC  # noqa: E402  (imports this module; loaded only here)
    import graph_analysis as GA  # noqa: E402
    X = TC.analyse()
    an, _, mechs = TC.rebuild()
    params = {f"{p[1]}:{p[2]}" for p in an.params}
    S = json.load(OUT.open())
    akind = {a["attr"]: a["kind"] for a in S["attributes"]}
    kind = lambda a: akind.get(a, "mechanism-written")

    def usable(p):
        return not (p.startswith("H ") and TC.is_readout_entry(p[2:]))

    same, lag = defaultdict(set), defaultdict(set)
    n_routes = defaultdict(lambda: [0, 0])
    for x in X["routes"]:
        if x["axis1"] != "causal":
            continue
        for pf in x["phase_from"]:
            for pt in x["phase_to"]:
                if not (usable(pf) and usable(pt)):
                    continue
                e = (_unit(x["from"], pf), _unit(x["to"], pt))
                hf, ht = pf.startswith("H"), pt.startswith("H")
                meet = (hf and ht and pf == pt) or (not hf and not ht and pf <= pt)
                if x["timing"] in ("same-step", "both") and meet:
                    same[e] |= set(x["private_vars"])
                    n_routes[e][0] += 1
                if x["timing"] in ("lagged", "both"):
                    lag[e] |= set(x["private_vars"])
                    n_routes[e][1] += 1
    units = sorted({u for e in list(same) + list(lag) for u in e})
    comps = GA.tarjan(units, {u: sorted({b for (a, b) in same if a == u}) for u in units})
    phase_order = lambda u: u.split(" @ ", 1)[1]
    comps = sorted((sorted(c) for c in comps), key=lambda c: (-len(c), phase_order(c[0]), c))
    bid = {}
    for k, c in enumerate(comps, 1):
        for u in c:
            bid[u] = f"B{k:02d}"
    T = {e["key"]: e for e in __import__("targets_files").load(TARGETS.parent)["entries"]}
    m_by = {m["id"]: m for m in mechs}
    moved_all = json.load(DISCRIM.open())["moved"]
    abl_of = {n["id"]: n["ablations"] for n in S["nodes"]}
    tmech = {}
    for key in T:
        rdrs = {m["id"] for m in mechs if key in ((m["certainty"].get("inputs") or {}).get("reads") or [])}
        movers = {i for i, abls in abl_of.items() for a in abls if not a.endswith((".txt", ".md"))
                  and key in moved_all.get(a, [])}
        if rdrs:
            tmech[key] = (rdrs, movers)

    units_of = defaultdict(set)
    for u in units:
        units_of[u.split(" @ ")[0]].add(u)

    def targets_of(us):
        """Targets whose every reader and mover mechanism has all its units in `us` (a set of units)."""
        ms = {u.split(" @ ")[0] for u in us}
        return sorted(k for k, (r, mv) in tmech.items() if (r | mv) <= ms
                      and all(units_of[m] <= us for m in r | mv))
    bus_readers = {b["bus"]: set(b["readers"]) for b in S["buses"]}
    bus_writers = {b["bus"]: set(b["writers"]) for b in S["buses"]}
    hb = S["hierarchy"]["buses_as_boundary_inputs"]

    def drive(v, timing):
        data = PHASE_DATA.get(v)
        if v.startswith("bus: "):
            g = v[5:]
            d, how = hb.get(g, {}).get("drivable_by") or "fixed-schedule", hb.get(g, {}).get("how") or DRIVE_REPLAY
        elif timing == "lagged":
            if v.startswith("w."):
                d = "planted-state" if kind(v[2:]) != "schedule" else "fixed-schedule"
                how = ("state from an earlier attempt, day, week or harness call: plant it at chosen values (or as "
                       "build() draws it) and replay its trajectory from a seed-matched full run between steps")
            else:
                d, how = "fixed-schedule", ("a value carried from an earlier call (" + v.split(":")[0] + "): "
                                            "replay it from a seed-matched full run, or stub it to chosen values")
        else:
            d, how = drive_of(v, kind, params)
            how = "same step, from an upstream block (it finishes first in the step): " + how
        if data and d != "none":
            return "real-data", how, data[0], data[1]
        return d, how, data[0] if data else [], data[1] if data else ""

    blocks = []
    for k, c in enumerate(comps, 1):
        cs = set(c)
        b = f"B{k:02d}"
        ms = sorted({u.split(" @ ")[0] for u in c})
        within = sorted((a, z) for (a, z) in same if a in cs and z in cs)
        cut = []
        if len(c) > 1:
            cut, _, _, _ = GA.mfas_exact(c, {e: 1.0 for e in within})
        cutset = set(map(tuple, cut))
        inputs = defaultdict(lambda: {"from_units": set(), "from_blocks": set()})
        for timing, E in (("lagged", lag), ("same-step", same)):
            for (a, z), vs in E.items():
                if z in cs and a not in cs:
                    for v in vs:
                        r = inputs[(v, timing)]
                        r["from_units"].add(a)
                        r["from_blocks"].add(bid[a])
        for g in sorted(bus_readers):
            if bus_readers[g] & set(ms) and bus_writers[g] - set(ms):
                inputs[(f"bus: {g}", "bus")]["from_units"] |= {f"{m} (mechanism)" for m in bus_writers[g] - set(ms)}
        binputs = []
        for (v, timing) in sorted(inputs, key=lambda t: ({"lagged": 0, "same-step": 1, "bus": 2}[t[1]], t[0])):
            r = inputs[(v, timing)]
            d, how, data, note = drive(v, timing)
            binputs.append({"variable": v, "timing": timing, "from_units": sorted(r["from_units"]),
                            "from_blocks": sorted(r["from_blocks"]), "drivable_by": d, "how": how,
                            "data": data, "data_note": note})
        undrivable = [x for x in binputs if x["drivable_by"] == "none"]
        hooks = sorted({x["variable"].split(":")[0] + "()" for x in undrivable})
        blocks.append({
            "id": b, "size": len(c), "units": c, "mechanisms": ms,
            "phases": sorted({phase_order(u) for u in c}),
            "label": (f"{phase_order(c[0])}: " + ", ".join(ms)) if len(c) > 1 else c[0],
            "within_edges": [{"from": a, "to": z, "vars": sorted(same[(a, z)]), "weight": _vw(same[(a, z)]),
                              "routes": n_routes[(a, z)][0], "in_fewest_cut": (a, z) in cutset} for a, z in within],
            "fewest_cut": len(cutset),
            "boundary_inputs": binputs,
            "boundary_summary": {
                "by_timing": {t: sum(1 for x in binputs if x["timing"] == t) for t in ("lagged", "same-step", "bus")},
                "by_drive": {d: sum(1 for x in binputs if x["drivable_by"] == d)
                             for d in ("planted-state", "fixed-schedule", "real-data", "none")},
                "datasets": sorted({d for x in binputs for d in x["data"]})},
            "hooks_needed": hooks,
            "harness_feasibility": "feasible" if not undrivable else (
                f"with {len(hooks)} hook(s)" if len(hooks) <= HOOK_MAX else "not feasible"),
            "targets_judgeable_alone": targets_of(cs),
        })
    B = {b["id"]: b for b in blocks}
    # block graph
    bedges = defaultdict(lambda: {"same": set(), "lag": set(), "unit_edges": 0})
    for tag_, E in (("same", same), ("lag", lag)):
        for (a, z), vs in E.items():
            if bid[a] != bid[z]:
                r = bedges[(bid[a], bid[z])]
                r[tag_] |= vs
                r["unit_edges"] += 1
    block_edges = []
    for (x, y), r in sorted(bedges.items()):
        block_edges.append({"from": x, "to": y,
                            "timing": "both" if r["same"] and r["lag"] else ("same-step" if r["same"] else "lagged"),
                            "weight_same_step": _vw(r["same"]), "weight_lagged": _vw(r["lag"]),
                            "weight": _vw(r["same"] | r["lag"]), "unit_edges": r["unit_edges"],
                            "vars_same_step": sorted(r["same"])[:12], "vars_lagged": sorted(r["lag"])[:12]})
    # hierarchy over blocks
    W = defaultdict(float)
    for e in block_edges:
        W[(e["from"], e["to"])] += e["weight"]
        W[(e["to"], e["from"])] += e["weight"]
    size = {b["id"]: b["size"] for b in blocks}
    nodes, order = {}, []

    def describe(nid, members, children, link=None, reason=None):
        bs = set(members)
        us = sorted(u for m in members for u in B[m]["units"])
        ms = sorted({u.split(" @ ")[0] for u in us})
        ins = [dict(x, block=m) for m in members for x in B[m]["boundary_inputs"]
               if x["timing"] == "bus" or not set(x["from_blocks"]) <= bs]
        und = [x for x in ins if x["drivable_by"] == "none"]
        hooks = sorted({x["variable"].split(":")[0] + "()" for x in und})
        rec = {"id": nid, "blocks": sorted(members), "size": len(us), "n_blocks": len(members),
               "mechanisms": ms, "parent": None, "children": children,
               "boundary_inputs": len(ins),
               "boundary_by_timing": {t: sum(1 for x in ins if x["timing"] == t) for t in ("lagged", "same-step", "bus")},
               "boundary_by_drive": {d: sum(1 for x in ins if x["drivable_by"] == d)
                                     for d in ("planted-state", "fixed-schedule", "real-data", "none")},
               "datasets": sorted({d for x in ins for d in x["data"]}),
               "hooks_needed": hooks,
               "harness_feasibility": "feasible" if not und else (
                   f"with {len(hooks)} hook(s)" if len(hooks) <= HOOK_MAX else "not feasible"),
               "targets_judgeable_alone": targets_of(set(us)) if nid != "ROOT" else sorted(tmech)}
        if link is not None:
            rec["merge_linkage"] = round(link, 3)
        if reason:
            rec["merge_reason"] = reason
        return rec
    for b in blocks:
        nodes[b["id"]] = describe(b["id"], [b["id"]], [])
        order.append(b["id"])
    cur = {b["id"]: frozenset([b["id"]]) for b in blocks}
    sz = lambda X_: sum(size[m] for m in X_)
    k = 0
    while len(cur) > 1:
        best = None
        keys = sorted(cur)
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                P, Q = cur[keys[i]], cur[keys[j]]
                tot = sum(W.get((a, z), 0.0) for a in P for z in Q)
                if tot <= 0:
                    continue
                L = tot / (sz(P) * sz(Q))
                kk = (-L, sz(P) + sz(Q), sorted(P | Q))
                if best is None or kk < best[0]:
                    best = (kk, keys[i], keys[j], L)
        if best is None:
            break
        _, kx, ky, L = best
        P, Q = cur.pop(kx), cur.pop(ky)
        k += 1
        nid = f"PH{k:02d}"
        ch = sorted([kx, ky])
        nodes[nid] = describe(nid, sorted(P | Q), ch, L)
        for c in ch:
            nodes[c]["parent"] = nid
        cur[nid] = P | Q
        order.append(nid)
    if len(cur) > 1:
        ch = sorted(cur)
        nodes["ROOT"] = describe("ROOT", sorted(set().union(*cur.values())), ch, 0.0,
                                 "the remaining nodes share no causal edge; they are joined only through the buses")
        for c in ch:
            nodes[c]["parent"] = "ROOT"
        order.append("ROOT")
    else:
        last = next(iter(cur))
        nodes["ROOT"] = nodes.pop(last)
        nodes["ROOT"]["id"] = "ROOT"
        nodes["ROOT"]["merge_reason"] = "the whole model"
        for c in nodes["ROOT"]["children"]:
            nodes[c]["parent"] = "ROOT"
        order[-1] = "ROOT"
    for i, nid in enumerate(order):
        nodes[nid]["merge_order"] = i
    depth = {"ROOT": 0}
    for nid in reversed(order):
        for c in nodes[nid]["children"]:
            depth[c] = depth[nid] + 1
    for nid in order:
        nodes[nid]["depth"] = depth[nid]
    cand = sorted((nodes[n] for n in order if n != "ROOT" and nodes[n]["targets_judgeable_alone"]
                   and nodes[n]["harness_feasibility"] != "not feasible"),
                  key=lambda n: (n["size"], n["merge_order"]))
    path, seen_t, seen_b = [], set(), set()
    for n in cand + [nodes["ROOT"]]:
        new_t = [t for t in n["targets_judgeable_alone"] if t not in seen_t]
        if n["id"] != "ROOT" and not new_t:
            continue
        sub = [p for p in path if set(p["blocks"]) <= set(n["blocks"])]
        path.append({"step": len(path) + 1, "node": n["id"], "blocks": n["blocks"], "size": n["size"],
                     "mechanisms": n["mechanisms"],
                     "builds_on": [p["node"] for p in sub if not any(set(p["blocks"]) < set(q["blocks"]) for q in sub)],
                     "adds_blocks": sorted(set(n["blocks"]) - seen_b), "adds_targets": new_t,
                     "boundary_inputs": n["boundary_inputs"], "boundary_by_drive": n["boundary_by_drive"],
                     "datasets": n["datasets"], "harness_feasibility": n["harness_feasibility"],
                     "hooks_needed": n["hooks_needed"],
                     "why": ("the whole model: every target, judged integrated" if n["id"] == "ROOT" else
                             f"{n['harness_feasibility']} harness; {len(new_t)} target(s) no smaller step judges")})
        seen_t |= set(new_t)
        seen_b |= set(n["blocks"])
    multi = [b for b in blocks if b["size"] > 1]
    return {
        "generated_by": "subsystems.py --phase-split",
        "decision": "an earlier decision",
        "inputs": ["world.py", "mechanisms.yaml", "constants.yaml", "targets.yaml", "out/discrimination-v2/result-fixed.json",
                   "out/ledger/subsystems.json", "tangle_classification.py (routes, phases; run here, not read from "
                   "its JSON)"],
        "rule": " ".join(phase_split.__doc__.split()),
        "phase_data_source": "data/ATLAS.md (registered datasets, capability index), read by hand 4 Nov 2026",
        "summary": {"units": len(units), "same_step_edges": len(same), "lagged_edges": len(lag),
                    "blocks": len(blocks), "multi_unit_blocks": [b["size"] for b in multi],
                    "within_block_edges": sum(len(b["within_edges"]) for b in blocks),
                    "fewest_within_cut": sum(b["fewest_cut"] for b in blocks),
                    "block_edges": len(block_edges)},
        "units": [{"unit": u, "mechanism": u.split(" @ ")[0], "phase": phase_order(u), "block": bid[u]} for u in units],
        "edges": [{"from": a, "to": z, "timing": t, "vars": sorted(E[(a, z)]), "weight": _vw(E[(a, z)])}
                  for t, E in (("same-step", same), ("lagged", lag)) for (a, z) in sorted(E)],
        "blocks": blocks,
        "block_edges": block_edges,
        "hierarchy": {"root": "ROOT", "order": order, "nodes": [nodes[n] for n in order], "focus_path": path},
    }


def summary_phase(P):
    s = P["summary"]
    print(f"phase split: {s['units']} units, {s['same_step_edges']} same-step and {s['lagged_edges']} lagged causal "
          f"edges; {s['blocks']} blocks, multi-unit {s['multi_unit_blocks']}; {s['within_block_edges']} within-block "
          f"edges (fewest cut {s['fewest_within_cut']})")
    for b in P["blocks"]:
        if b["size"] > 1:
            bs = b["boundary_summary"]
            print(f"  {b['id']} ({b['size']}) {b['label']}: inputs {bs['by_timing']} drive {bs['by_drive']} "
                  f"data {bs['datasets']}; targets {b['targets_judgeable_alone']}")
    print("phase focus path:")
    for p in P["hierarchy"]["focus_path"]:
        print(f"  {p['step']}. {p['node']} ({p['size']} units) +blocks {p['adds_blocks']} +targets {p['adds_targets'][:6]}"
              f" {p['harness_feasibility']} {p['hooks_needed']}")


def load() -> dict:
    """out/ledger/subsystems.json, exported first when it is missing: it is generated (2 MB, never committed), so a
    fresh clone has none, and the scripts that read it (mechanisms_registry.py --check, graph_analysis.py) build it
    here rather than reporting every mechanism as a problem or stopping. An existing file is read as it is."""
    if not OUT.exists():
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(build(), indent=1, ensure_ascii=False) + "\n")
    return json.load(OUT.open())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", action="store_true")
    ap.add_argument("--write-yaml", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--phase-split", action="store_true")
    a = ap.parse_args()
    if a.phase_split:
        P = phase_split()
        OUT_PHASE.write_text(json.dumps(P, indent=1, ensure_ascii=False) + "\n")
        print(OUT_PHASE)
        summary_phase(P)
        return
    S = build()
    if a.export:
        OUT.write_text(json.dumps(S, indent=1, ensure_ascii=False) + "\n")
        print(OUT)
    if a.write_yaml:
        print(f"mechanisms.yaml: {write_yaml(S)} records written")
    if a.summary or a.export or not (a.write_yaml):
        summary(S)
        summary_hierarchy(S)


if __name__ == "__main__":
    main()
