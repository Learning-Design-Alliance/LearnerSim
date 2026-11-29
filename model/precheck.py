"""
Cheap-evidence pre-check before a GO job (PROCESS 34 (1); David, 5 Nov 2026: "a run is worth what it can tell us").

Two spent-seed GO passes on 4-5 Nov returned the expected NO-GO at about an hour of three cores each. Before any GO
job of rig 2 or above, this asks whether the answer is already on disk:

1. **What the candidate can reach.** Each switch the candidate sets (`--candidate "V8E2=1,OBS_2PL=1,..."`; harness
   readouts, `patterns.*` and `HARNESS_*`, change no learner and reach nothing) is mapped to the mechanisms whose code
   it gates, the way subsystems.py tags world.py: a statement reading the switch, or sitting under an `if` that reads
   it, belongs to the mechanisms that statement is tagged with (subsystems.Analyzer + subsystems.tag; nothing is run).
   A switch that gates no tagged statement is UNKNOWN and is taken to reach every row: an unknown never skips a run.
   A gated row's cone is the union of graph_analysis's static cones (`cone`, and `cone_all_code`, since a candidate
   turns on code that is switched off at the defaults) and flight_readiness's per-target cone (direct harness inputs
   plus the empirical cone): out/ledger/graph-analysis.json. A row with no cone there (the self-concept harness is not
   parsed; a key newer than the export) is taken as reachable. A row is UNREACHABLE when no mechanism of the
   candidate is in its cone.
2. **What existing runs already say.** Each unreachable row is read from existing base runs on the same spent seeds:
   out/patterns-v7k-ee-base*-seed<s>.json, every seed present, whose recorded model switches (the run JSON's
   `switches`, harness flags aside) equal world.py's defaults now, and which carry the row's key; the most recent such
   tag is read (`--before` keeps only runs written before a time, to replay a past job). The row's gate is the GO
   rule (PROCESS 9): pooled mean in band and at least GO_MARGIN_SD between-seed SDs inside every finite edge.
   A row out of band, or at the edge (a GO can then be advisory at best, which does not pass to registration), fails.
3. **BASE-FAIL**. A gated row the candidate CAN reach that already fails its gate in those base runs, with
   no fix aimed at it declared by the candidate (`CANDIDATE_FIXES` in the scorer: a list of rows, or row -> switch and
   why; or `--fixes row,row`), needs a written `--run-reason "<text>"` (job: RUN_REASON=), as an extreme prior does
   (PROCESS 34 (2)); without one the pre-check exits 3 (BASE-FAIL). The reason is logged.
4. **Verdict.** Any unreachable row failing its gate: **SKIP**, exit 3, the failing rows printed; the miss goes to
   triage. Otherwise PASS, exit 0. `--force-reason "<text>"` runs anyway (exit 0, FORCED) and the reason is logged.

Every invocation is logged as one process event (component `precheck`, process_log.py) unless `--no-log` (replays and
tests; PRECHECK_NO_LOG=1 does the same for a job run as a test of its wiring). Reachable rows are summarised in one line; `--verbose` prints each with its cone and base read.

    python3 precheck.py --candidate "<switches>" --rows <gated rows file> [--spec score_<x>] [--seeds 0,1,2,3,4]
                        [--force-reason "<text>"] [--run-reason "<text>"] [--fixes row,row]
                        [--before 2026-11-05T10:19Z] [--no-log] [--job <name>]

`--rows` is a JSON file ({"gated": {row: ...}} as out/flight1-gated-rows.json, {"rows": [...]}, or a list) or a text
file with one row per line. Bands come from `--spec score_<x>` (its SPEC's GO rows: calibration rows and counted tests,
as score.go_rows reads them); with `--spec` and no `--rows`, every GO row of the spec is gated. Without `--spec`, bands
come from targets.current(). Reads no corpus and nothing unpublished. Standard library, numpy, PyYAML.
"""
from __future__ import annotations

import datetime as dt
import functools
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
GA = OUT / "ledger" / "graph-analysis.json"
PREFIX = "patterns-v7k-ee-"  # consolidate.out_path
GO_MARGIN_SD = 1.0  # score.GO_MARGIN_SD; asserted equal when score is importable
SPENT_DEFAULT = [0, 1, 2, 3, 4]
SUFFIXES = ("_dis", "_gc4", "_cr_mid", "_1101b")  # derived readouts: P8_pre_post_dis reads P8_pre_post's harness


def parse_switches(s):
    """'A=1,B=0.4,patterns.X=1' -> {name: value string}; empty items dropped."""
    out = {}
    for part in (s or "").split(","):
        part = part.strip()
        if not part:
            continue
        k, _, v = part.partition("=")
        out[k.strip()] = v.strip()
    return out


def model_switches(sw):
    """The switches that change a learner: harness readouts (patterns.*, HARNESS_*) change none."""
    return {k: v for k, v in sw.items() if not k.startswith("patterns.") and not k.startswith("HARNESS_")}


@functools.lru_cache(maxsize=1)
def _tagged():
    """(statements, by id) of world.py, tagged by mechanism as subsystems.build tags them (nothing is run)."""
    sys.path.insert(0, str(HERE))
    import subsystems as SS
    import world
    mechs = SS.load_yaml(SS.MECH)["mechanisms"]
    consts = {e["name"] for e in SS.load_yaml(SS.CONSTANTS)["entries"]} | {n for n in vars(world) if n.isupper()}
    an = SS.Analyzer(SS.WORLD.read_text(), world, consts)
    stmts = an.run()
    SS.tag(stmts, an, mechs, None)
    return stmts, {s.id: s for s in stmts}


def switch_mechanisms(names):
    """{switch: sorted mechanisms its code belongs to, or None when it gates no tagged statement (unknown)}."""
    stmts, by = _tagged()
    out = {n: set() for n in names}
    for s in stmts:
        if not s.tags:
            continue
        ctx = {r[1] for r in s.reads if r[0] == "stmt"}
        seen = set(s.consts) | {c for t in ctx for c in by[t].consts}
        for n in names:
            if n in seen:
                out[n] |= s.tags
    return {n: (sorted(v) if v else None) for n, v in out.items()}


@functools.lru_cache(maxsize=1)
def cones():
    """{target key: set of mechanisms}: graph_analysis's static cones (base and all-code) and flight_readiness's
    per-target cone (direct harness inputs + empirical cone). Keys with no cone recorded are absent."""
    ts = json.loads(GA.read_text())["cones"]["targets"]
    out = {}
    for t in ts:
        c = set()
        for k in ("cone", "cone_all_code", "input_mechanisms", "cone_empirical"):
            c |= set(t.get(k) or [])
        if c:
            out[t["key"]] = c
    return out


def cone_of(label, key):
    """(cone, the key it was found under) for a row, trying its label, its stats key, then the key without a derived
    readout's suffix; (None, None) when graph-analysis has no cone for it."""
    cs = cones()
    tries = [label, key] + [x[: -len(sfx)] for x in (label, key) for sfx in SUFFIXES if x and x.endswith(sfx)]
    for k in tries:
        if k and k in cs:
            return cs[k], k
    return None, None


def _world_defaults(names):
    sys.path.insert(0, str(HERE))
    import world
    return {n: getattr(world, n) for n in names if hasattr(world, n)}


def base_read(key, seeds, before=None):
    """The most recent base tag with every seed on disk, model switches at world.py's defaults and `key` in its
    stats: {tag, values, mtime} or None. `before`: a UTC datetime; runs written after it are ignored."""
    cands = {}
    for f in OUT.glob(f"{PREFIX}base*-seed*.json"):
        m = re.match(rf"{PREFIX}(base[^/]*)-seed(\d+)\.json$", f.name)
        if m and int(m.group(2)) in seeds:
            cands.setdefault(m.group(1), {})[int(m.group(2))] = f
    best = None
    for tag, files in cands.items():
        if set(files) != set(seeds):
            continue
        mt = max(f.stat().st_mtime for f in files.values())
        if before is not None and mt >= before.timestamp():
            continue
        vals, ok = [], True
        for s in seeds:
            d = json.loads(files[s].read_text())
            sw = {k: v for k, v in (d.get("switches") or {}).items() if not k.startswith("HARNESS")}
            if not sw or key not in d.get("stats", {}):
                ok = False
                break
            if any(v != dv for k, v in sw.items() for dv in [_world_defaults([k]).get(k, v)]):
                ok = False
                break
            vals.append(float(d["stats"][key]))
        if ok and (best is None or mt > best["mtime"]):
            best = {"tag": tag, "values": vals, "mtime": mt}
    return best


_RUNS = {}


def _base_runs(before=None):
    """{seed: stats} of every base run on disk with model switches at world.py's defaults (one per seed: the most
    recent tag), written before `before` (UTC datetime) when given."""
    key = before.timestamp() if before else None
    if key in _RUNS:
        return _RUNS[key]
    best = {}
    for f in OUT.glob(f"{PREFIX}base*-seed*.json"):
        m = re.match(rf"{PREFIX}base[^/]*-seed(\d+)\.json$", f.name)
        if not m:
            continue
        mt = f.stat().st_mtime
        if before is not None and mt >= before.timestamp():
            continue
        try:
            d = json.loads(f.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        sw = {k: v for k, v in (d.get("switches") or {}).items() if not k.startswith("HARNESS")}
        if not sw or any(v != _world_defaults([k]).get(k, v) for k, v in sw.items()):
            continue
        s = int(m.group(1))
        if s not in best or mt > best[s][0]:
            best[s] = (mt, d.get("stats", {}))
    _RUNS[key] = {s: st for s, (_, st) in best.items()}
    return _RUNS[key]


def historical_sd(key, spent, before=None):
    """: a row's between-seed SD (ddof 1) from historical base runs on spent seeds, one run per seed (the base
    model is the same whatever harness flags a tag carried): (sd, n seeds), or (None, n) with fewer than 3 seeds."""
    runs = _base_runs(before)
    v = [float(st[key]) for s, st in sorted(runs.items()) if s in spent and key in st]
    return (float(np.std(v, ddof=1)), len(v)) if len(v) >= 3 else (None, len(v))


def gate(vals, band, margin_sd=GO_MARGIN_SD):
    """The GO rule on one row: 'ok', 'edge' (in band, nearer than margin_sd SDs to a finite edge) or 'out';
    with the pooled mean, SD and the signed distance to the nearer finite edge in SDs."""
    v = np.asarray(vals, float)
    m = float(v.mean())
    sd = float(v.std(ddof=1)) if len(v) > 1 else 0.0
    lo, hi = band
    d = min(m - lo if np.isfinite(lo) else np.inf, hi - m if np.isfinite(hi) else np.inf)
    dsd = (d / sd if sd > 0 else (np.inf if d >= 0 else -np.inf)) if np.isfinite(d) else np.inf
    state = "out" if d < 0 else ("edge" if (sd > 0 and d < margin_sd * sd) else "ok")
    return {"state": state, "mean": m, "sd": sd, "edge_sd": dsd}


def spec_rows(mod_name):
    """[(label, stats key, (lo, hi), source)] for every GO row of a scorer's SPEC (score.go_rows' rows: each
    calibration row, each counted test in its own band or on the predicted side of zero)."""
    import importlib
    sys.path.insert(0, str(HERE))
    import score as SC
    mod = importlib.import_module(mod_name.removesuffix(".py"))
    spec = mod.SPEC
    if spec.target_registry:  # the counted tests the registry keeps, as score.run scores them
        spec = SC.apply_target_registry(spec)[0]
    rows = [(r.label, r.path, tuple(r.band), r.source) for r in spec.calibration]
    for name, t in spec.counted.items():
        band = tuple(t.band) if t.rule == "band" else ((0.0, np.inf) if t.direction > 0 else (-np.inf, 0.0))
        rows.append((name, t.key, band, "patterns"))
    return rows, spec


def spec_fixes(mod_name):
    """: the rows a candidate declares a fix aimed at: CANDIDATE_FIXES in its scorer (a list, or a dict row ->
    the switch and why), [] when absent."""
    if not mod_name:
        return []
    import importlib
    sys.path.insert(0, str(HERE))
    return list(getattr(importlib.import_module(mod_name.removesuffix(".py")), "CANDIDATE_FIXES", None) or [])


def read_rows_file(path):
    p = Path(path)
    txt = p.read_text()
    try:
        d = json.loads(txt)
    except json.JSONDecodeError:
        return [x.strip() for x in txt.splitlines() if x.strip() and not x.startswith("#")]
    if isinstance(d, dict):
        d = d.get("gated", d.get("rows", []))
    return sorted(d) if isinstance(d, dict) else list(d)


def rows_from(rows_file=None, spec=None):
    """The gated rows with their keys and bands: the spec's GO rows restricted to the file's names, or the file's
    names with targets.current() bands. A named row with no band is returned with band None (not checkable)."""
    names = read_rows_file(rows_file) if rows_file else None
    if spec:
        rows, _ = spec_rows(spec)
        if names is not None:  # the file's rows that are GO rows of the spec; the rest decide nothing in a GO
            def stems(x):
                return {x} | {x[: -len(s)] for s in SUFFIXES if x.endswith(s)}
            rows = [r for r in rows if (stems(r[0]) | stems(r[1])) & set(names)]
        return rows
    import targets as T
    cur = T.current()
    return [(n, n, tuple(cur[n]) if n in cur else None, "patterns") for n in names or []]


def run(candidate, rows, seeds=SPENT_DEFAULT, before=None, fixes=None, run_reason=None):
    """The pre-check. candidate: switches string or dict; rows: [(label, key, band, source)]. Returns a record with
    the verdict 'SKIP' or 'PASS' and every row's reach and read."""
    sw = parse_switches(candidate) if isinstance(candidate, str) else dict(candidate)
    msw = model_switches(sw)
    smap = switch_mechanisms(sorted(msw))
    unknown = sorted(k for k, v in smap.items() if v is None)
    mechs = set().union(*[set(v) for v in smap.values() if v]) if smap else set()
    out = {"switches": sw, "model_switches": sorted(msw), "switch_mechanisms": smap, "unknown_switches": unknown,
           "mechanisms": sorted(mechs), "seeds": list(seeds), "rows": []}
    for label, key, band, source in rows:
        r = {"row": label, "key": key, "band": None if band is None else [float(band[0]), float(band[1])]}
        cone, ck = cone_of(label, key)
        if unknown:
            r["reach"] = "reachable (a switch with no tagged code: " + ", ".join(unknown) + ")"
        elif cone is None:
            r["reach"] = "reachable (no cone in graph-analysis.json)"
        elif mechs & cone:
            r["reach"] = "reachable via " + ", ".join(sorted(mechs & cone)) + (f" (cone of {ck})" if ck != label else "")
        else:
            r["reach"] = "UNREACHABLE" + (f" (cone of {ck})" if ck != label else "")
        r["unreachable"] = r["reach"].startswith("UNREACHABLE")
        if band is None:
            r["read"] = "no band: not checkable"
        elif source != "patterns":
            r["read"] = f"not read ({source} harness: no base runs of it are matched)"
        else:
            b = base_read(key, list(seeds), before)
            if b is None:
                r["read"] = "no existing base run carries it on these seeds"
            else:
                g = gate(b["values"], band)
                r.update({"base_tag": b["tag"], **g,
                          "base_written": dt.datetime.fromtimestamp(b["mtime"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")})
                r["read"] = (f"{b['tag']} {g['mean']:.3f} (SD {g['sd']:.3f}) in [{band[0]:g}, {band[1]:g}]: {g['state']}"
                             + (f", {g['edge_sd']:+.1f} SD from the edge" if np.isfinite(g["edge_sd"]) else ""))
        out["rows"].append(r)
    out["failing"] = [r["row"] for r in out["rows"] if r["unreachable"] and r.get("state") in ("out", "edge")]
    out["fixes"] = sorted(set(fixes or ()))
    out["base_fail"] = base_fail_rows(out["rows"], fixes)
    out["verdict"] = verdict_of(out["failing"], out["base_fail"], run_reason)
    if out["base_fail"] and run_reason:
        out["run_reason"] = run_reason
    return out


def base_fail_rows(rows, fixes, include_unreachable=False):
    """: rows the candidate can reach whose base read fails its gate (out of band or at the edge) and that no
    declared fix aims at (a fix names the row or its stats key). Unreachable failing rows are SKIPs, not BASE-FAILs."""
    fx = set(fixes or ())
    return [r["row"] for r in rows if (include_unreachable or not r["unreachable"]) and r.get("state") in ("out", "edge")
            and r["row"] not in fx and r["key"] not in fx]


def verdict_of(failing, base_fail, run_reason, honour_reason=True):
    """SKIP when an unreachable row fails; BASE-FAIL when a reachable row fails in base with no fix declared and no
    written run reason; PASS otherwise."""
    if failing:
        return "SKIP"
    if base_fail and not (honour_reason and str(run_reason or "").strip()):
        return "BASE-FAIL"
    return "PASS"


def text(rec, verbose=False):
    L = [f"precheck (PROCESS 34): candidate model switches {', '.join(rec['model_switches']) or 'none'} -> mechanisms "
         f"{', '.join(rec['mechanisms']) or 'none'}"
         + (f"; switches with no tagged code (reach everything): {', '.join(rec['unknown_switches'])}"
            if rec["unknown_switches"] else "") + f"; seeds {','.join(map(str, rec['seeds']))}"]
    for r in rec["rows"]:
        if r["unreachable"] or verbose:
            L.append(f"  {r['row']}: {r['reach']}; {r['read']}")
    unr = [r["row"] for r in rec["rows"] if r["unreachable"]]
    reach = [r for r in rec["rows"] if not r["unreachable"]]
    nocone = [r["row"] for r in reach if "no cone" in r["reach"]]
    L.append(f"unreachable rows: {', '.join(unr) or 'none'} ({len(unr)} of {len(rec['rows'])} GO rows); reachable "
             f"{len(reach)}" + (f", of which with no cone in graph-analysis.json (taken as reachable): {', '.join(nocone)}"
                                if nocone else ""))
    if rec["base_fail"]:
        L.append("BASE-FAIL: gated rows the candidate can reach already fail their gate in existing base runs, "
                 "and the candidate declares no fix aimed at them (CANDIDATE_FIXES in the scorer, or --fixes): "
                 + "; ".join(r["row"] + " " + r["read"] for r in rec["rows"] if r["row"] in rec["base_fail"])
                 + (f". Run reason given: {rec['run_reason']}" if rec.get("run_reason") else
                    ". Refused: give --run-reason \"<text>\" (job: RUN_REASON=), as for an extreme prior (PROCESS 34 (2))"))
    if rec["verdict"] == "SKIP":
        L.append("SKIP: unreachable rows already failing their gate in existing base runs: "
                 + "; ".join(r["row"] + " " + r["read"] for r in rec["rows"] if r["row"] in rec["failing"])
                 + ". The miss goes to triage; override with --force-reason \"<text>\" (logged).")
    elif rec["verdict"] == "PASS":
        L.append("PASS: no unreachable row fails its gate in existing runs; the job may run.")
    if rec.get("forced"):
        L.append(f"FORCED: {rec['forced']} (logged)")
    return "\n".join(L)


def log(rec, job="", minutes=0.0, items=None, decisions=None):
    """One process event per pre-check (component precheck): SKIP -> changed-decision (the run was dropped), PASS ->
    confirmed, FORCED -> confirmed with the reason in force_reason."""
    import process_log as pl
    forced = rec.get("forced")
    e = {"component": "precheck", "purpose": f"cheap-evidence pre-check before GO job {job or '(unnamed)'}",
         "outcome": "changed-decision" if rec["verdict"] in ("SKIP", "BASE-FAIL") and not forced else "confirmed",
         "items": items or [], "decisions": decisions or [], "cost": {"minutes": round(minutes, 1)},
         "notes": (f"{rec['verdict']}" + (f": {', '.join(rec['failing'])} fail in base runs" if rec["failing"] else "")
                   + f"; {sum(r['unreachable'] for r in rec['rows'])} of {len(rec['rows'])} rows unreachable"
                   + (f"; FORCED: {forced}" if forced else "")),
         "precheck": {"verdict": rec["verdict"], "failing": rec["failing"], "seeds": rec["seeds"],
                      "unreachable": [r["row"] for r in rec["rows"] if r["unreachable"]]}}
    if forced:
        e["force_reason"] = forced
    if rec.get("base_fail"):
        e["precheck"]["base_fail"] = rec["base_fail"]
    if rec.get("run_reason"):
        e["run_reason"] = rec["run_reason"]
    return pl.add(e)


def check(candidate, rows, seeds=SPENT_DEFAULT, force_reason=None, before=None, job="", no_log=False, fixes=None,
          run_reason=None):
    """run + text + log; returns (exit code, record). Exit 3 on SKIP or BASE-FAIL unless forced."""
    t0 = time.time()
    rec = run(candidate, rows, seeds, before, fixes, run_reason)
    if force_reason:
        rec["forced"] = force_reason
    import os
    if not no_log and os.environ.get("PRECHECK_NO_LOG") != "1":  # PRECHECK_NO_LOG=1: a test of a job's wiring
        log(rec, job, (time.time() - t0) / 60)
    code = 3 if rec["verdict"] in ("SKIP", "BASE-FAIL") and not force_reason else 0
    return code, rec


def main(argv):
    a = argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if "--candidate" not in a:
        print(__doc__)
        return 2
    seeds = [int(x) for x in opt("--seeds", "0,1,2,3,4").split(",")]
    sys.path.insert(0, str(HERE))
    try:
        import score as SC
        assert SC.GO_MARGIN_SD == GO_MARGIN_SD, "precheck.GO_MARGIN_SD must equal score.GO_MARGIN_SD"
        bad = [s for s in seeds if s not in SC.IL1_SPENT_SEEDS]
        if bad:
            print(f"refused: seeds {bad} are not spent; the pre-check reads spent seeds only")
            return 1
    except ImportError:
        pass
    if not opt("--rows") and not opt("--spec"):
        print("refused: --rows <gated rows file> or --spec score_<x> is required")
        return 2
    before = opt("--before")
    before = dt.datetime.fromisoformat(before.replace("Z", "+00:00")) if before else None
    rows = rows_from(opt("--rows"), opt("--spec"))
    fixes = [x.strip() for x in opt("--fixes", "").split(",") if x.strip()] or spec_fixes(opt("--spec"))
    code, rec = check(opt("--candidate"), rows, seeds, opt("--force-reason"), before, opt("--job", ""),
                      "--no-log" in a, fixes, opt("--run-reason"))
    print(text(rec, "--verbose" in a))
    if "--json" in a:
        Path(opt("--json")).write_text(json.dumps(rec, indent=1, default=float) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
