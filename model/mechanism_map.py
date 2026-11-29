"""
Mechanism-to-constant ownership map for world.py (11 Nov 2026; out/audit/mechanism-dossier-2026-11-11.md asked for it
before any ablation is fixed). The map is mechanism_map.yaml; this file derives everything it can from the code and
checks the hand decisions against it.

What is derived from code (never from a constant's name):
  - every read of a module constant in world.py, per statement, with the function it sits in and whether that statement
    runs at world.py's defaults (subsystems.Analyzer: an `if V8E2:` branch with V8E2 = 0 is dead), plus reads in
    default arguments and at module level (both frozen at import, so OVERRIDE cannot reach them);
  - which mechanism each read belongs to: the equation spans of code_anchors.yaml, else the owner of the function
    (mechanism_map.yaml `functions`; `hub` = a function that integrates several mechanisms, `helper` = a shared helper,
    `infra:<area>` = scaffolding);
  - the world state each mechanism writes: every statement in its anchors or its functions, and every statement in a hub
    whose constants all belong to it, with the world attributes it stores (build/init_stores = initial state);
  - for every ablation (consolidate.ABLATIONS, discrimination_v2.SWITCHES (world.py's landed switch constants), the
    constant-only switches of clean_switches.SWITCHES, and the narrow arms of rival_attribution_rc.ARMS): the constants
    it changes, the functions it patches, the code paths (functions) that read those constants, and the mechanisms it
    therefore touches. A consolidate arm that a clean switch of the same name replaces is checked as <name>@consolidate;
    an arm whose map entry carries `superseded_by` (a clean replacement) reports its over-reach instead of failing on it
    (12 Nov 2026: kept so 2 Nov results stay explained; the discrimination audit runs the replacement).

What is decided by hand (mechanism_map.yaml): each constant's `owner` (a mechanism id, `shared` with a `shared:` list,
or `infra:<area>`), a `reason` wherever the owner is shared, infrastructure, or differs from mechanisms.yaml's
`certainty.support.constant_names`, an optional `path` (a sub-path inside its mechanism), and `channels`: functions of
another mechanism where the constant is read as its owner's input (each with a reason). The principle: a constant
belongs to the mechanism whose causal claim it parametrises; it is shared when it parametrises links in several
mechanisms' claims (one value moves them all).

    python3 mechanism_map.py --check     exit 1 if: a world.py constant has no owner (or an unknown one); a constant's
                                         `read_in` list is stale against the code; a function is unclassified; a read
                                         sits in another mechanism's function and is neither shared with it nor a
                                         declared channel; an ablation changes a constant (or patches a function) of a
                                         mechanism it does not name. Report-only: mechanisms with no ablation, ablations
                                         that bundle several paths of one mechanism, ablation constants read only in
                                         dead code, owners that differ from mechanisms.yaml.
    python3 mechanism_map.py --refresh   rewrite every `read_in` from the code (keeps the decisions); then --check
    python3 mechanism_map.py --export    out/audit/mechanism-map.json: read sites, state writes, ablation scope
    python3 mechanism_map.py --verify    instrument a short build per ablation (spent seed 0, N 200, 50 school days,
                                         one subprocess each, run it under nice): constants changed, functions
                                         replaced, world arrays that differ from the base after build and after 50
                                         days, main-stream alignment, miserr/behaviour counts.
                                         -> out/audit/ablation-scope-verify.json

Standard library, PyYAML; numpy and world.py are imported for switch values (as subsystems.py does) and by --verify.
Reads world.py, mechanisms.yaml, code_anchors.yaml, consolidate.py, discrimination_v2.py, clean_switches.py,
rival_coupling_cc.py and rival_attribution_rc.py (the last four parsed, not run, except under --verify). Nothing under
and no target value is read.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WORLD = HERE / "world.py"
MAP = HERE / "mechanism_map.yaml"
MECH = HERE / "mechanisms.yaml"
EXPORT = HERE / "out" / "audit" / "mechanism-map.json"
VERIFY = HERE / "out" / "audit" / "ablation-scope-verify.json"
INIT_FUNCS = {"build", "init_stores"}
NOT_MECH = ("hub", "helper")


# ------------------------------------------------------------------------------------------------ code facts
def top_fn(q: str) -> str:
    """Analyzer qualname -> the key used in `functions` (top-level def, or World.<method>)."""
    q = q.split("@")[0]
    p = q.split(".")
    return ".".join(p[:2]) if p[0] == "World" else p[0]


def code_facts():
    """Read sites, statements and anchor spans from world.py as it stands."""
    import code_anchors as CA
    import constants_registry as CR
    import subsystems as SS
    import world  # switch values only (subsystems does the same); nothing is run
    consts = CR.world_constants()
    src = WORLD.read_text()
    an = SS.Analyzer(src, world, set(consts))
    stmts = [s for s in an.run() if not s.pseudo]
    spans = CA.resolve(src)
    funcs = sorted({top_fn(q) for q in an.funcs})
    sites = defaultdict(list)  # const -> [(fn, line, live)]
    for s in stmts:
        for c in sorted(s.consts):
            sites[c].append((top_fn(s.fn), s.line, bool(s.active)))
    frozen = defaultdict(list)  # const -> ["default arg of f (line)", "module level (line)"]
    for node in ast.parse(src).body:
        if isinstance(node, ast.FunctionDef):
            for d in node.args.defaults + [x for x in node.args.kw_defaults if x is not None]:
                for n in ast.walk(d):
                    if isinstance(n, ast.Name) and n.id in consts:
                        frozen[n.id].append(f"default argument of {node.name} (line {node.lineno})")
        elif not isinstance(node, (ast.ClassDef, ast.Import, ast.ImportFrom)):
            for n in ast.walk(node):
                if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in consts:
                    frozen[n.id].append(f"module level (line {n.lineno})")
    return consts, stmts, spans, funcs, sites, frozen


def anchors_at(spans, line):
    return sorted({m for m, rs in spans.items() for a, b in rs if a <= line <= b})


def read_in(sites_c):
    """Sorted function list for one constant, dead-only functions marked '(dead)'."""
    by = defaultdict(bool)
    for fn, _, live in sites_c:
        by[fn] |= live
    return [f if live else f"{f} (dead)" for f, live in sorted(by.items())]


# ------------------------------------------------------------------------------------------------ map access
def load_map():
    return yaml.safe_load(MAP.read_text())


def mech_ids():
    return [m["id"] for m in yaml.safe_load(MECH.read_text())["mechanisms"]]


def declared_owner():
    out = {}
    for m in yaml.safe_load(MECH.read_text())["mechanisms"]:
        for n in m["certainty"]["support"].get("constant_names") or []:
            out[n] = m["id"]
    return out


def declared_ablations():
    out = defaultdict(list)
    for m in yaml.safe_load(MECH.read_text())["mechanisms"]:
        for a in m["certainty"].get("inputs", {}).get("ablations") or []:
            out[a].append(m["id"])
    return out


def owner_set(e):
    """The mechanisms (or the infra label) a constant entry stands for."""
    o = e.get("owner")
    if o == "shared":
        return set(e.get("shared") or [])
    return {o} if o else set()


# ------------------------------------------------------------------------------------------------ ablations
def _literal_assign(path, name, env=None):
    """The value of a module-level NAME = <expr> in a file, evaluated with literal names from env (parsed, not run)."""
    tree = ast.parse(Path(path).read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            code = compile(ast.Expression(node.value), str(path), "eval")
            return eval(code, {"__builtins__": {}}, dict(env or {}))
    raise LookupError(f"{name} not found in {path}")


def parse_override(ov: str):
    out = {}
    for pair in filter(None, ov.split(",")):
        k, v = pair.split("=")
        out[k] = v
    return out


def ablation_specs(M):
    """name -> {source, set {const: value}, patches [fn], install (bool)} from the code that defines each ablation."""
    out = {}
    clean = _literal_assign(HERE / "clean_switches.py", "SWITCHES")
    abl = _literal_assign(HERE / "consolidate.py", "ABLATIONS")
    for tag, (what, ov) in abl.items():
        if tag == "base":
            continue
        # an old arm a clean switch of the same name replaces is kept as <tag>@consolidate (superseded, 12 Nov 2026)
        key = f"{tag}@consolidate" if tag in clean else tag
        out[key] = {"source": "consolidate.ABLATIONS", "what": what, "set": parse_override(ov), "patches": []}
    sw = _literal_assign(HERE / "discrimination_v2.py", "SWITCHES")
    for tag, cfg in sw.items():  # the landed world.py switches: constant overrides
        out[tag] = {"source": "discrimination_v2.SWITCHES (world.py switch constants)", "what": json.dumps(cfg),
                    "set": {k: str(v) for k, v in cfg.items()}, "patches": []}
    for tag, sw_ in clean.items():
        out[tag] = {"source": "clean_switches.SWITCHES", "what": sw_["what"],
                    "set": {k: str(v) for k, v in sw_["set"].items()}, "patches": []}
    no_attr = _literal_assign(HERE / "rival_attribution_rc.py", "NO_ATTR_OV")
    arms = _literal_assign(HERE / "rival_attribution_rc.py", "ARMS", {"NO_ATTR_OV": no_attr})
    for tag in ("path_quit", "path_sc", "path_val", "msw0"):
        out[tag] = {"source": "rival_attribution_rc.ARMS (narrow switch, not in the discrimination set)",
                    "what": json.dumps(arms[tag].get("set", {})),
                    "set": {k: str(v) for k, v in arms[tag].get("set", {}).items()}, "patches": []}
    return out


INSTALL_SETS = ("N_LEARNERS", "C_COUPLING", "RATE_B", "KC_HALF")  # rival_coupling_cc.install re-asserts these (no arm uses it now)


def ablation_scope(M, consts, sites, frozen, spans):
    """Per ablation: constants changed (value differs from world.py's), patched functions, read-in code paths, and the
    mechanisms touched; plus the named mechanisms, the paths bundled, and dead or frozen constants."""
    C = M["constants"]
    F = M["functions"]
    specs = ablation_specs(M)
    res = {}
    for tag, sp in specs.items():
        named = list((M.get("ablations") or {}).get(tag, {}).get("names") or [])
        touched, paths, notes = defaultdict(set), defaultdict(set), []
        changed = {}
        for k, v in sp["set"].items():
            if "." in k:
                continue  # a harness-module override (patterns.X), not a world constant
            dv = consts[k][0] if k in consts else None
            same = dv is not None and str(dv) == v or (isinstance(dv, (int, float)) and not isinstance(dv, bool)
                                                       and _num(v) is not None and float(dv) == _num(v))
            changed[k] = {"to": v, "default": dv, "no_op_at_defaults": bool(same)}
            if same:
                notes.append(f"{k}={v} equals world.py's default: the arm does not change it")
                continue
            e = C.get(k, {})
            for m in owner_set(e):
                touched[m].add(k)
                if m == e.get("owner") or e.get("owner") != "shared":
                    paths[m].add(e.get("path") or "(main)")
            live = [s for s in sites.get(k, []) if s[2]]
            if not live:
                notes.append(f"{k}: read only in code dead at defaults" + ("" if sites.get(k) else " (never read)"))
            if frozen.get(k):
                notes.append(f"{k}: also read at import time ({'; '.join(frozen[k])}); OVERRIDE does not reach there")
        for f in sp["patches"]:
            ms = {F.get(f)} if F.get(f) not in NOT_MECH else set()
            node_lines = _fn_lines(f)
            for m in (anchors_at_range(spans, *node_lines) if node_lines else []):
                ms.add(m)
            for m in ms:
                if m:
                    touched[m].add(f"patch:{f}")
        meta = (M.get("ablations") or {}).get(tag, {})
        for m, why in (meta.get("extra_touches") or {}).items():
            touched[m].add(f"interaction: {why}")
        for why in meta.get("incomplete") or []:
            notes.append(f"incomplete: {why}")
        if sp.get("install"):
            notes.append("rival_coupling_cc.install re-asserts " + ", ".join(f"{k}={consts[k][0]}" for k in INSTALL_SETS)
                         + " (world defaults: a no-op here, but it overwrites any OVERRIDE of them), rewrites build()'s "
                         "`general`/`k_tilde` statements through exec (same values at the defaults) and adds w.rate_g "
                         "from its own stream [seed, 7741]")
        code_paths = sorted({fn for k in changed if not changed[k]["no_op_at_defaults"]
                             for fn, _, live in sites.get(k, []) if live} | set(sp["patches"]))
        over = sorted(m for m in touched if m not in named)
        multi = {m: sorted(p) for m, p in paths.items() if len(p) > 1}
        res[tag] = {"source": sp["source"], "what": sp["what"], "names": named, "changes": changed,
                    "patches": sp["patches"], "code_paths": code_paths,
                    "touches": {m: sorted(v) for m, v in sorted(touched.items())},
                    "over_reach": over, "bundled_paths": multi, "notes": notes,
                    "superseded_by": meta.get("superseded_by"),
                    "credited_in_mechanisms_yaml": declared_ablations().get(tag.split("@")[0], [])
                    if sp["source"] == "consolidate.ABLATIONS" else []}
    return res


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


_FN_LINES = None


def _fn_lines(f):
    global _FN_LINES
    if _FN_LINES is None:
        _FN_LINES = {}
        for node in ast.parse(WORLD.read_text()).body:
            if isinstance(node, ast.FunctionDef):
                _FN_LINES.setdefault(node.name, (node.lineno, node.end_lineno))
            elif isinstance(node, ast.ClassDef):
                for b in node.body:
                    if isinstance(b, ast.FunctionDef):
                        _FN_LINES[f"{node.name}.{b.name}"] = (b.lineno, b.end_lineno)
    return _FN_LINES.get(f)


def anchors_at_range(spans, a, b):
    return sorted({m for m, rs in spans.items() for x, y in rs if x <= b and y >= a})


# ------------------------------------------------------------------------------------------------ state writes
def state_writes(M, stmts, spans):
    """mechanism -> {'runtime': attrs, 'init': attrs} from the statements attributed to it."""
    C, F = M["constants"], M["functions"]
    out = defaultdict(lambda: {"runtime": set(), "init": set()})
    for s in stmts:
        attrs = {v[1] for v in s.writes if v[0] == "world"} - {"rng", "log"}
        if not attrs:
            continue
        fn = top_fn(s.fn)
        ms = set(anchors_at(spans, s.line))
        fo = F.get(fn)
        if fo and fo not in NOT_MECH and not str(fo).startswith("infra:"):
            ms.add(fo)
        if not ms and s.consts:
            owners = [owner_set(C[c]) for c in s.consts if c in C]
            owners = [o for o in owners if not any(str(x).startswith("infra:") for x in o)]
            if owners and all(len(o) == 1 for o in owners) and len({next(iter(o)) for o in owners}) == 1:
                ms = set(owners[0])
        for m in ms:
            out[m]["init" if fn in INIT_FUNCS else "runtime"] |= attrs
    return {m: {k: sorted(v) for k, v in d.items()} for m, d in sorted(out.items())}


# ------------------------------------------------------------------------------------------------ check
def check(M, facts, quiet=False):
    consts, stmts, spans, funcs, sites, frozen = facts
    ids = set(mech_ids())
    C, F = M.get("constants") or {}, M.get("functions") or {}
    fails, report = [], []

    def valid(o):
        return o in ids or (isinstance(o, str) and o.startswith("infra:"))

    for f in funcs:
        if f not in F:
            fails.append(f"function {f}: not classified in mechanism_map.yaml `functions`")
        elif not (F[f] in NOT_MECH or valid(F[f])):
            fails.append(f"function {f}: owner {F[f]!r} unknown")
    for f in F:
        if f not in funcs:
            fails.append(f"function {f}: in mechanism_map.yaml but not in world.py")
    decl = declared_owner()
    for name in consts:
        e = C.get(name)
        if not e or not e.get("owner"):
            fails.append(f"{name}: no owner")
            continue
        o = e["owner"]
        if o == "shared":
            sh = e.get("shared") or []
            if len(sh) < 2 or not all(x in ids for x in sh):
                fails.append(f"{name}: shared needs a list of two or more known mechanisms, got {sh}")
            if not e.get("reason"):
                fails.append(f"{name}: shared without a reason")
        elif not valid(o):
            fails.append(f"{name}: owner {o!r} unknown")
        elif o.startswith("infra:") and not e.get("reason"):
            fails.append(f"{name}: infrastructure owner without a reason")
        if name in decl and decl[name] not in owner_set(e):
            report.append(f"{name}: owner {o}{' ' + str(e.get('shared')) if o == 'shared' else ''} differs from "
                          f"mechanisms.yaml ({decl[name]})" + ("" if e.get("reason") else " [no reason]"))
        if (e.get("read_in") or []) != read_in(sites.get(name, [])):
            fails.append(f"{name}: read_in {e.get('read_in')} is stale; code reads it in {read_in(sites.get(name, []))}"
                         " (re-review its owner, then --refresh)")
        os_ = owner_set(e)
        if any(str(x).startswith("infra:") for x in os_):
            continue
        chan = set((e.get("channels") or {}).keys())
        for fn in sorted({fn for fn, _, _ in sites.get(name, [])}):
            fo = F.get(fn)
            if fo in NOT_MECH or fo is None or str(fo).startswith("infra:"):
                continue
            if fo not in os_ and fn not in chan:
                fails.append(f"{name}: read in {fn} ({fo}) but owned by {sorted(os_)}; share it or declare a channel")
    for name in C:
        if name not in consts:
            fails.append(f"{name}: in mechanism_map.yaml but not a world.py constant")
    scope = ablation_scope(M, consts, sites, frozen, spans)
    for tag, r in scope.items():
        if r["over_reach"] and r["superseded_by"]:
            # kept so an old result stays explained; the arm in use is its replacement (checked as its own entry)
            sup = r["superseded_by"]
            if sup not in scope or scope[sup]["over_reach"]:
                fails.append(f"ablation {tag}: superseded_by {sup}, which is not a clean ablation")
            report.append(f"ablation {tag} (superseded by {sup}; not run by the discrimination audit) touches " + "; ".join(
                f"{m} via {', '.join(r['touches'][m])}" for m in r["over_reach"]))
        elif r["over_reach"]:
            fails.append(f"ablation {tag} (names {r['names']}) touches " + "; ".join(
                f"{m} via {', '.join(r['touches'][m])}" for m in r["over_reach"]))
        if r["bundled_paths"]:
            report.append(f"ablation {tag} bundles several paths: " + "; ".join(
                f"{m}: {', '.join(p)}" for m, p in r["bundled_paths"].items()))
        for n in r["notes"]:
            report.append(f"ablation {tag}: {n}")
        cy = set(r["credited_in_mechanisms_yaml"])
        if cy and cy != set(r["names"]):
            report.append(f"ablation {tag}: mechanisms.yaml credits it to {sorted(cy)}; the map names {r['names']}")
    def acts(r):
        return bool(r["patches"]) or any(not v["no_op_at_defaults"] for v in r["changes"].values())
    clean = {m for r in scope.values() if not r["over_reach"] and acts(r) for m in r["names"]}
    anyab = {m for r in scope.values() for m in r["names"]}
    none = sorted(ids - anyab)
    only_bad = sorted(anyab - clean)
    report.append(f"mechanisms with no ablation ({len(none)}): {', '.join(none)}")
    report.append(f"mechanisms whose only ablations over-reach or change nothing ({len(only_bad)}): {', '.join(only_bad)}")
    if not quiet:
        print("REPORT (does not fail the check)")
        for r in report:
            print("  - " + r)
        print(f"FAILURES ({len(fails)})" if fails else "OK: every constant owned, read_in current, every ablation in scope")
        for f in fails:
            print("  - " + f)
    return fails, report, scope


# ------------------------------------------------------------------------------------------------ refresh / export
def refresh(M, facts):
    consts, stmts, spans, funcs, sites, frozen = facts
    for name in consts:
        e = M["constants"].setdefault(name, {})
        e["read_in"] = read_in(sites.get(name, []))
    dump(M)


def dump(M):
    head = ("# Mechanism-to-constant ownership map for world.py (mechanism_map.py; 11 Nov 2026). Hand decisions: owner,\n"
            "# shared, reason, path, channels, functions, ablations[].names. Derived (rewrite with --refresh): read_in.\n"
            "# owner: a mechanism id | shared (with `shared:` list) | infra:<area>. read_in: functions reading the constant,\n"
            "# '(dead)' when every read there is under a switch that is off at world.py's defaults.\n")
    MAP.write_text(head + yaml.safe_dump(M, sort_keys=False, width=118, allow_unicode=True))


def export(M, facts):
    consts, stmts, spans, funcs, sites, frozen = facts
    fails, report, scope = check(M, facts, quiet=True)
    out = {
        "generated_by": "mechanism_map.py --export",
        "world_sha256": hashlib.sha256(WORLD.read_bytes()).hexdigest(),
        "constants": {n: {"owner": M["constants"][n].get("owner"), "shared": M["constants"][n].get("shared"),
                          "path": M["constants"][n].get("path"),
                          "sites": [{"fn": f, "line": ln, "live": lv, "anchors": anchors_at(spans, ln)}
                                    for f, ln, lv in sites.get(n, [])],
                          "frozen_at_import": frozen.get(n, [])} for n in consts},
        "state_writes": state_writes(M, stmts, spans),
        "ablations": scope,
        "check": {"failures": fails, "report": report},
    }
    EXPORT.parent.mkdir(parents=True, exist_ok=True)
    EXPORT.write_text(json.dumps(out, indent=1, default=str))
    print(f"wrote {EXPORT.relative_to(HERE)}: {len(out['constants'])} constants, {len(scope)} ablations, "
          f"{len(fails)} check failures")


# ------------------------------------------------------------------------------------------------ verify (runtime)
VERIFY_CODE = r"""
import hashlib, json, os, sys
sys.path.insert(0, HERE)
import numpy as np
kind, arm, N, DAYS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if kind == "switch":
    import rival_coupling_cc as RC
    W, _ = RC.install(json.loads(arm) | {"N": N})
elif kind == "narrow":
    import rival_attribution_rc as RA
    W = RA.install(arm, N=N)
else:
    import world as W
    W.N_LEARNERS = N
consts = {k: repr(v) for k, v in vars(W).items() if k.isupper() and not callable(v)}
funcs = {k: (v.__code__.co_filename.rsplit('/', 1)[-1] + ':' + v.__code__.co_name + ':' + str(v.__code__.co_firstlineno)
             + ':' + hashlib.sha1(v.__code__.co_code).hexdigest()[:10])
         for k, v in vars(W).items() if callable(v) and hasattr(v, '__code__')}
funcs.update({'World.' + k: hashlib.sha1(v.__code__.co_code).hexdigest()[:10] for k, v in vars(W.World).items()
              if callable(v) and hasattr(v, '__code__')})
def snap(w):
    out = {}
    for k, v in sorted(vars(w).items()):
        if k in ('log', 'rng') or k.startswith('_'):
            continue
        if isinstance(v, np.random.Generator):
            out[k] = hashlib.sha1(repr(v.bit_generator.state).encode()).hexdigest()[:12]
            continue
        try:
            a = np.asarray(v)
            out[k] = hashlib.sha1(a.tobytes() if a.dtype != object else repr(v).encode()).hexdigest()[:12]
        except Exception:
            out[k] = hashlib.sha1(repr(v).encode()).hexdigest()[:12]
    return out
w = W.build(0)
s_build, rng_build = snap(w), repr(w.rng.bit_generator.state['state'])
for _ in range(DAYS):
    W.school_day(w)
s_days, rng_days = snap(w), repr(w.rng.bit_generator.state['state'])
L = W.logs(w)
counts = {k: int(np.asarray(L[k]).astype(bool).sum()) for k in ('miserr', 'guess', 'correct')}
counts.update({f'behav{v}': int((L['behav'] == v).sum()) for v in (1, 2, 3, 4)})
counts.update({f'help{v}': int((L['help'] == v).sum()) for v in (1, 2)})
counts['attempts'] = int(len(L['correct']))
counts['half_max_practised'] = float(w.half[w.last_prac >= 0].max()) if (w.last_prac >= 0).any() else None
counts['prim_mean'] = round(float(w.prim.mean()), 6)
h = w.half[:, [W.comp(d, q) for d in W.TAUGHT for q in (0, 1)]]
counts['half_taught01_median'] = round(float(np.median(h)), 3)
counts['half_taught01_min'] = round(float(h.min()), 3)
print(json.dumps({'consts': consts, 'funcs': funcs, 'build': s_build, 'days': s_days, 'rng_build': rng_build,
                  'rng_days': rng_days, 'counts': counts}))
"""


def verify(M, N=200, DAYS=50):
    specs = ablation_specs(M)
    base_ov = ""
    runs = {"base": ("plain", "", "")}
    for tag, sp in specs.items():
        if sp["source"].startswith(("consolidate", "clean_switches")):
            runs[tag] = ("plain", "", ",".join(f"{k}={v}" for k, v in sp["set"].items()))
        elif sp.get("install"):
            cfg = _literal_assign(HERE / "discrimination_v2.py", "SWITCHES")[tag]
            runs[tag] = ("switch", json.dumps(cfg), "")
        else:
            runs[tag] = ("narrow", tag, "")
    runs["base_install"] = ("switch", json.dumps({}), "")  # install() with every switch on: must equal base
    res = {}
    for tag, (kind, arm, ov) in runs.items():
        env = {**os.environ, "OVERRIDE": ",".join(filter(None, [base_ov, ov])), "OMP_NUM_THREADS": "1",
               "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"}
        code = "HERE = %r\n" % str(HERE) + VERIFY_CODE
        p = subprocess.run(["nice", "-n", "15", sys.executable, "-c", code, kind, arm, str(N), str(DAYS)],
                           capture_output=True, text=True, env=env, cwd=HERE)
        if p.returncode:
            raise SystemExit(f"{tag}: {p.stderr[-2000:]}")
        res[tag] = json.loads(p.stdout.strip().splitlines()[-1])
        print(f"  ran {tag}", flush=True)
    b = res["base"]
    out = {"design": f"spent seed 0, N {N}, build then {DAYS} school days, one fresh interpreter per arm; arrays compared "
                     "by hash; main stream compared by its bit-generator state", "arms": {}}
    for tag, r in res.items():
        if tag == "base":
            continue
        out["arms"][tag] = {
            "constants_changed": sorted(k for k in set(r["consts"]) | set(b["consts"])
                                        if r["consts"].get(k) != b["consts"].get(k)),
            "functions_replaced": sorted(k for k in set(r["funcs"]) | set(b["funcs"])
                                         if r["funcs"].get(k) != b["funcs"].get(k)),
            "differ_after_build": sorted(k for k in set(r["build"]) | set(b["build"]) if r["build"].get(k) != b["build"].get(k)),
            "differ_after_days": sorted(k for k in set(r["days"]) | set(b["days"]) if r["days"].get(k) != b["days"].get(k)),
            "main_stream_aligned_after_build": r["rng_build"] == b["rng_build"],
            "main_stream_aligned_after_days": r["rng_days"] == b["rng_days"],
            "counts": r["counts"], "base_counts": b["counts"],
        }
    VERIFY.parent.mkdir(parents=True, exist_ok=True)
    VERIFY.write_text(json.dumps(out, indent=1))
    print(f"wrote {VERIFY.relative_to(HERE)}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--refresh", action="store_true")
    g.add_argument("--export", action="store_true")
    g.add_argument("--verify", action="store_true")
    a = ap.parse_args(argv)
    M = load_map()
    if a.verify:
        verify(M)
        return 0
    facts = code_facts()
    if a.refresh:
        refresh(M, facts)
        return 0
    if a.export:
        export(M, facts)
        return 0
    fails, _, _ = check(M, facts)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
