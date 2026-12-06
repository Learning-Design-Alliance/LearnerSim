"""Spread of the untested mechanisms' nulls on FLIGHT 2's proxies (flight 2 registration s4.8 and G8; A1.6 Q6;
A1.12; Amendment 2 A2.2). Mechanisms (flight.yaml `retention-weeks.fly_flagged`, nine entries since): the four
of (effort-state, familiarity-recognition, coupling, cognitive-load), the four in memory's cone
(memory-forgetting, spacing, lesson-attachment, summer-break; three of their nulls are new here, see NEW_NULLS), and
state-estimator-overconfidence, whose spread is a real-data one (score_flight2.py s4.8) and is a row of the table
pointing there. Proxies: flight.yaml's `retention-weeks.proxies` (IL1_d1, P9_testing, LF_rt, KPg_gap), read from the
file, never hard-coded. Setting: the bundle's simulator parts (`patterns.HARNESS_IAFM_EXACT=1`, `STATE_HL_SHORT=0.001`),
spent seeds 0 and 1, N 1,500, with base runs of the same seeds at the same setting.

THE RULE is traces/untested_spread.py's (revision 4; called, not edited: its NULLS, SEEDS): delta = mean over seeds of
(null - base), seeds paired; SE = per_seed_sd (targets.yaml uncertainty.mc_se) x sqrt(1/2 + 1/2); DEPENDS when
|delta| > 2 SE; a null run that fails or a proxy it cannot compute (missing or NaN) counts as DEPENDS. Two additions,
both stated by the registration: KPg_gap's row carries ` (hazy clause, report only)` beside a DEPENDS (A1.6 Q6), and a
proxy whose mc_se is not a number (P9_testing: `unspecified`) has no z; under the rule's "unknown counts against" it is
reported DEPENDS with the reason `no mc_se` (a choice flagged for the code check). A DEPENDS never blocks G8, never
suffixes the flight string and never changes a verdict.

The scoring loop is traces/untested_spread.py:main's, COPIED (marked) because main reads the next-answers flight's
proxies and writes to traces/untested_spread/; this takes the flight and the output folder as arguments, defaults
unchanged in the original.

DATA: simulator output only (patterns.py JSON on spent seeds); no corpus is read.

    python3 traces/untested_spread_flight2.py --run <out dir> [--workers 2]   # the 16 null runs and 2 base runs (G8)
    python3 traces/untested_spread_flight2.py --score <null dir> <base dir>   # traces/untested_spread/flight2/
    python3 traces/untested_spread_flight2.py --selftest <flight-1 null dir> <flight-1 base dir>
    python3 traces/untested_spread_flight2.py --launch-selftest <scratch dir>    # one null and one base run, N 400
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import untested_spread as US  # noqa: E402  (NULLS, SEEDS, the rule; unedited)

MECHANISMS = ("effort-state", "familiarity-recognition", "coupling", "cognitive-load")    # four (G8 as A1.12)
# Amendment 2 A2.2 (widened fly_flagged to nine): the four memory-cone mechanisms get a simulator null too. Only
# lesson-attachment has a null in traces/untested_spread.py (ENC_FLOOR=1, partial); the other three are NEW here, each
# one module constant of world.py set to switch the mechanism off (flagged for the code check: none is a registered
# null in mechanisms.yaml):
#   memory-forgetting  FLOOR_FRAC=1.0  the forgetting floor at the component's peak: no decay below the peak (both
#                      the knowledge and the familiarity hyperbolas, world.py decay code)
#   spacing            SP_G2=0.0,SP_FAIL=1.0  a retrieval leaves the half-life unchanged: v7h's success multiplier
#                      (1 + SP_G2 sat (1 - R)) and its failure multiplier (SP_FAIL; M1F is 0 at this setting, so the
#                      encoded-failure branch is off) both become 1. CHANGED (G2 M3): SP_G2=0.0 alone left the
#                      failure shrink (.85) on, a half-life that only falls
#   summer-break       SUMMER_DAYS=0   no calendar break between the school years (the v8f 12-week state step at
#                      SUMMER_AT stays: it is motivation's, not memory's)
MEMORY_MECHANISMS = ("memory-forgetting", "spacing", "lesson-attachment", "summer-break")
NEW_NULLS = {"memory-forgetting": "FLOOR_FRAC=1.0", "spacing": "SP_G2=0.0, SP_FAIL=1.0", "summer-break": "SUMMER_DAYS=0"}
NULLS9 = {**{m: US.NULLS[m] for m in MECHANISMS}, "lesson-attachment": US.NULLS["lesson-attachment"],
          **{m: v for m, v in NEW_NULLS.items()}}
SIM_MECHANISMS = MECHANISMS + MEMORY_MECHANISMS        # eight simulator nulls
ESTIMATOR_FLAG = "state-estimator-overconfidence"     # the ninth: a real-data spread, not a simulator null
ESTIMATOR_ROW = ("real-data predictive spread on half B (score_flight2 s4.8: T at k = 1, 1.5, 2; DEPENDS if "
                 "|dT(k = 2)| > .0025), not a simulator null")
# The runs' OVERRIDE strings. The five reused arms are revision 4's, copied from its launcher's arms file
# (working copy nulls/arms.txt; the self-test checks the copy against that file when it is present) so that the pinned
# runner reads no untracked file (G2 B1); the three new ones are A2.2's.
REUSED_ARMS = {"effort-state": "STATE_SD=0.0,ENGAGE_SD=0.0", "familiarity-recognition": "FAM_REC=0.0",
               "coupling": "C_COUPLING=0.05", "cognitive-load": "GAMMA_L=0.0,GAMMA_R=0.0",
               "lesson-attachment": "ENC_FLOOR=1.0"}
NEW_ARMS = {"memory-forgetting": "FLOOR_FRAC=1.0", "spacing": "SP_G2=0.0,SP_FAIL=1.0", "summer-break": "SUMMER_DAYS=0"}
ARMS = {**REUSED_ARMS, **NEW_ARMS}
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
REV4_ARMS = Path(str(layout.scratch('nulls/arms.txt')))
TAG_PREFIX = "f2utn-"                 # patterns.py writes out/patterns-<VERSION>-<TAG>-seed<s>.json (gitignored)
FLIGHT = "retention-weeks"
OUT_DIR = HERE / "untested_spread" / "flight2"
BUNDLE_SETTING = "patterns.HARNESS_IAFM_EXACT=1,STATE_HL_SHORT=0.001"
N = 1500
HAZY = {"KPg_gap"}
HAZY_MARK = " (hazy clause, report only)"


def code_sha256():
    """sha256 of the code that writes the G8 records (G2 M4): this file and the rule it calls."""
    import hashlib
    return {f"traces/{f.name}": hashlib.sha256(f.read_bytes()).hexdigest()
            for f in (Path(__file__).resolve(), HERE / "untested_spread.py")}


def record_ok(rep, m):
    """G8 (G2 M4): a mechanism file was written by this code for this mechanism, at the bundle setting, on the
    flight's proxies, with this null and arm. Returns (ok, why)."""
    want = {"mechanism": m, "null": NULLS9[m], "arm": ARMS[m], "setting": BUNDLE_SETTING, "flight": FLIGHT,
            "proxies": proxies_of(FLIGHT), "seeds": list(US.SEEDS), "n": N, "code_sha256": code_sha256()}
    bad = [k for k, v in want.items() if rep.get(k) != v]
    return (not bad, "fields differ from the runner's: " + ", ".join(bad) if bad else "")


def proxies_of(flight_id):
    hand = yaml.safe_load((ROOT / "flight.yaml").read_text().split("# --- written by")[0])
    return next(f for f in hand["flights"] if f["id"] == flight_id)["proxies"]


def per_seed_sd(keys):
    T = {e["key"]: e for e in __import__("targets_files").load(ROOT)["entries"]}
    out = {}
    for k in keys:
        m = (T.get(k, {}).get("uncertainty") or {}).get("mc_se")
        v = m.get("per_seed_sd") if isinstance(m, dict) else None
        out[k] = float(v) if isinstance(v, (int, float)) else None
    return out


def fly_flagged(flight_id=FLIGHT):
    hand = yaml.safe_load((ROOT / "flight.yaml").read_text().split("# --- written by")[0])
    return dict(next(f for f in hand["flights"] if f["id"] == flight_id)["fly_flagged"])


def score(null_dir, base_dir, mechanisms=SIM_MECHANISMS, flight_id=FLIGHT, base_pattern="wtb-s{s}.patterns.json",
          out_dir=OUT_DIR, write=True, seeds=US.SEEDS):
    """Copied from traces/untested_spread.py:main (its loop and rule), with the flight, mechanisms and output folder as
    arguments, the hazy mark, and the no-mc_se case."""
    proxies = proxies_of(flight_id)
    sd = per_seed_sd(proxies)
    base = {s: json.loads((Path(base_dir) / base_pattern.format(s=s)).read_text())["stats"] for s in seeds}
    reports, table = {}, []
    code = code_sha256()
    for m in mechanisms:
        null = NULLS9.get(m, US.NULLS.get(m))
        rows, dep = [], []
        runs = {}
        for s in seeds:
            f = Path(null_dir) / f"{m}-s{s}.json"
            runs[s] = json.loads(f.read_text())["stats"] if f.exists() else None
        for k in proxies:
            ds = []
            for s in seeds:
                v = None if runs[s] is None else runs[s].get(k)
                b = base[s].get(k)
                ds.append(float(v) - float(b) if v is not None and b is not None and math.isfinite(float(v)) else float("nan"))
            delta = sum(ds) / len(ds)
            se = None if sd[k] is None else sd[k] * math.sqrt(1 / len(seeds) + 1 / len(seeds))
            reason = None
            if not math.isfinite(delta):
                verdict, reason = "DEPENDS", "missing or NaN value"
            elif se is None:
                verdict, reason = "DEPENDS", "no mc_se (targets.yaml per_seed_sd not a number): z not computable"
            else:
                verdict = "DEPENDS" if abs(delta) > 2 * se else "holds"
            if verdict == "DEPENDS":
                dep.append(k)
            row = {"key": k, "delta": delta, "per_seed_delta": ds, "se": se,
                   "z": (delta / se) if (se and math.isfinite(delta)) else None, "verdict": verdict}
            if reason:
                row["reason"] = reason
            if k in HAZY and verdict == "DEPENDS":
                row["verdict_printed"] = "DEPENDS" + HAZY_MARK
            rows.append(row)
        rep = {"mechanism": m, "null": null, "arm": ARMS.get(m) if flight_id == FLIGHT else None,
               "seeds": list(seeds), "n": N, "code_sha256": code, "flag": f"untested-{m}",
               "flight": flight_id, "proxies": proxies, "setting": BUNDLE_SETTING if flight_id == FLIGHT else "flight 1's",
               "rule": "traces/windtunnel_rig1.md, Revision 4; flight 2 registration s4.8, A1.6 Q6", "depends": dep,
               "rows": rows, "blocks": False}
        reports[m] = rep

        def cell(r):
            if r["z"] is None:
                return f"{r['delta']:+.3f} (z n/a) **D**" + (HAZY_MARK if r["key"] in HAZY else "")
            return (f"{r['delta']:+.3f} ({r['z']:+.1f})" + (" **D**" if r["verdict"] == "DEPENDS" else "")
                    + (HAZY_MARK if r["key"] in HAZY and r["verdict"] == "DEPENDS" else ""))
        table.append(f"| {m} | {null} | " + " | ".join(cell(r) for r in rows) + " |")
    if flight_id == FLIGHT and tuple(mechanisms) == SIM_MECHANISMS:      # A2.2: the nine-row table
        table.append(f"| {ESTIMATOR_FLAG} | {ESTIMATOR_ROW} | " + " | ".join("see s4.8" for _ in proxies) + " |")
    md = ["| Mechanism | Null | " + " | ".join(f"{k} delta (z)" for k in proxies) + " |",
          "|---|---|" + "---|" * len(proxies)] + table
    if write:
        out_dir.mkdir(parents=True, exist_ok=True)
        for m, rep in reports.items():
            (out_dir / f"{m}.json").write_text(json.dumps(rep, indent=1) + "\n")
        (out_dir / "SUMMARY.md").write_text(
            "# Untested-in-isolation spread (flight 2 proxies, bundle setting)\n\nD = DEPENDS (|z| > 2, or unknown). "
            "Report only: a DEPENDS never blocks, suffixes or changes a verdict (A1.6 Q6).\n\n" + "\n".join(md) + "\n")
    return reports, md


def _tracked_patterns_changed():
    """Tracked out/patterns-* files that differ from HEAD (G2 B1): patterns.py run without a TAG writes over them."""
    r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no", "--", "out/patterns-*"], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("git status failed: " + r.stderr.strip())
    return [ln[3:] for ln in r.stdout.splitlines() if ln.strip()]


def _tagged(tag, s):
    return sorted((ROOT / "out").glob(f"patterns-*-{tag}-seed{s}.json"))


def launch(m, s, out, n=N):
    """The command for one run (G2 B1): patterns.py with TAG=f2utn-<m> (base: f2utn-wtb) so it never writes a tracked
    file, OVERRIDE = the arm, N_LEARNERS and the bundle's setting; stdout and stderr to <out>/<name>.log. Returns
    (argv, env, tag, target); run() moves the one tagged output to the target."""
    out = Path(out)
    tag = TAG_PREFIX + m
    ov = "" if m == "wtb" else ARMS[m]
    target = out / (f"{m}-s{s}.json" if m != "wtb" else f"wtb-s{s}.patterns.json")
    env = dict(os.environ, OVERRIDE=",".join(filter(None, [ov, f"N_LEARNERS={n}", BUNDLE_SETTING])), TAG=tag,
               OMP_NUM_THREADS="1")
    argv = ["nice", "-n", "19", sys.executable, str(ROOT / "patterns.py"), "--seed", str(s)]
    return argv, env, tag, target


def run(out_dir, workers=2, todo=None, n=N):
    """The 16 null runs (eight mechanisms x seeds 0, 1) and 2 base runs at the bundle's simulator setting (patterns.py,
    OVERRIDE as revision 4's runs, N_LEARNERS=1500), nice 19, resumable (a finished target is skipped).
    G2 B1: each run sets TAG, as revision 4's launcher did, and its one tagged output is moved into out_dir; it
    refuses to start while any tracked out/patterns-* file differs from HEAD or a stale tagged output exists, and after
    the runs it asserts that no tracked out/patterns-* file changed. Returns {name: "done" | "skipped" | <why failed>}."""
    import time
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pre = _tracked_patterns_changed()
    if pre:
        raise SystemExit(f"REFUSED: tracked out/patterns-* files differ from HEAD: {pre}")
    todo = todo if todo is not None else [(m, s) for m in SIM_MECHANISMS for s in US.SEEDS] + [("wtb", s) for s in US.SEEDS]
    stale = [str(f) for m, s in todo for f in _tagged(TAG_PREFIX + m, s)]
    if stale:
        raise SystemExit(f"REFUSED: stale tagged outputs in out/: {stale}")
    status, live = {}, []

    def finish(item):
        (m, s, p, tag, target) = item
        rc = p.wait()
        got = _tagged(tag, s)
        if rc != 0:
            status[target.name] = f"patterns.py exit {rc} (see {target.name}.log)"
            for f in got:
                f.unlink()
        elif len(got) != 1:
            status[target.name] = f"expected one tagged output, found {len(got)}"
        else:
            try:                                                     # G2 n2: a bad output is that run's status only
                json.loads(got[0].read_text())["stats"]              # it is the stats JSON, not stdout text
                got[0].replace(target)
                status[target.name] = "done"
            except Exception as e:
                got[0].unlink()
                status[target.name] = f"tagged output is not patterns.py's stats JSON: {e!r}"[:200]
    for m, s in todo:
        argv, env, tag, target = launch(m, s, out, n)
        if target.exists():
            status[target.name] = "skipped"
            continue
        while len(live) >= workers:
            for it in list(live):
                if it[2].poll() is not None:
                    live.remove(it)
                    finish(it)
            time.sleep(5)
        with open(str(target) + ".log", "w") as log:
            live.append((m, s, subprocess.Popen(argv, env=env, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT), tag,
                         target))
    for it in live:
        finish(it)
    post = _tracked_patterns_changed()
    if post:
        raise SystemExit(f"FAILED: tracked out/patterns-* files changed during the runs: {post}")
    return status


def launch_selftest(scratch):
    """G2 B1: runs run() on one null (spacing) and one base run at N 400 (the smallest N patterns.py completes at)
    on spent seed 0 into scratch, and checks: the target names; that each target is patterns.py's stats JSON (not
    its stdout); that no tagged output is left in out/; that no tracked out/patterns-* file changed; that score()
    reads the pair; and that run() refuses while a tracked out/patterns-* file is changed (checked on a copy of the
    guard's input, not by editing a tracked file)."""
    global _tracked_patterns_changed
    sc = Path(scratch)
    sc.mkdir(parents=True, exist_ok=True)
    chk = {}
    argv, env, tag, target = launch("spacing", 0, sc, 400)
    chk["null target name"] = target.name == "spacing-s0.json" and tag == "f2utn-spacing"
    chk["base target name"] = launch("wtb", 1, sc, 400)[3].name == "wtb-s1.patterns.json"
    chk["OVERRIDE carries the arm, N and the bundle setting"] = env["OVERRIDE"] == (
        "SP_G2=0.0,SP_FAIL=1.0,N_LEARNERS=400," + BUNDLE_SETTING)
    chk["base OVERRIDE has no arm"] = launch("wtb", 0, sc, 400)[1]["OVERRIDE"] == "N_LEARNERS=400," + BUNDLE_SETTING
    chk["TAG set on every run"] = all(launch(m, 0, sc)[1]["TAG"] == TAG_PREFIX + m for m in SIM_MECHANISMS + ("wtb",))
    chk["tagged outputs are gitignored"] = subprocess.run(
        ["git", "check-ignore", "-q", "out/patterns-v7k-ee-f2utn-spacing-seed0.json"], cwd=ROOT).returncode == 0
    if REV4_ARMS.exists():
        rev4 = dict(ln.split(" ", 1) for ln in REV4_ARMS.read_text().splitlines() if " " in ln)
        chk["reused arms equal revision 4's arms file"] = all(rev4[m].strip() == v for m, v in REUSED_ARMS.items())
    for f in (sc / "spacing-s0.json", sc / "wtb-s0.patterns.json"):
        if f.exists():
            f.unlink()
    st = run(sc, workers=2, todo=[("spacing", 0), ("wtb", 0)], n=400)
    chk["both runs done"] = st == {"spacing-s0.json": "done", "wtb-s0.patterns.json": "done"}
    chk["targets are stats JSON"] = all(isinstance(json.loads(f.read_text()).get("stats"), dict)
                                        for f in (sc / "spacing-s0.json", sc / "wtb-s0.patterns.json") if f.exists())
    chk["stdout kept in .log, not the target"] = (sc / "spacing-s0.json.log").exists()
    chk["no tagged output left in out/"] = not _tagged("f2utn-spacing", 0) and not _tagged("f2utn-wtb", 0)
    chk["no tracked out/patterns-* file changed"] = _tracked_patterns_changed() == []
    reps, _ = score(sc, sc, mechanisms=("spacing",), write=False, seeds=(0,))
    chk["score() reads the pair"] = len(reps["spacing"]["rows"]) == 4 and reps["spacing"]["arm"] == ARMS["spacing"]
    real = _tracked_patterns_changed
    try:
        _tracked_patterns_changed = lambda: ["out/patterns-v7k-ee-seed0.json"]
        try:
            run(sc, todo=[("spacing", 0)], n=400)
            chk["refuses while a tracked out/patterns-* file is changed"] = False
        except SystemExit as e:
            chk["refuses while a tracked out/patterns-* file is changed"] = str(e).startswith("REFUSED")
    finally:
        _tracked_patterns_changed = real
    ok = all(chk.values())
    print(json.dumps({"launch_selftest": "PASS" if ok else "FAIL", "checks": chk, "status": st}, indent=1))
    return 0 if ok else 1


def selftest(null_dir, base_dir):
    """On the existing flight-1 null and base runs: reproduces traces/untested_spread/<mechanism>.json row for row
    (coupling's LF_rt [sealed], z [sealed]); KPg_gap's hazy mark beside a DEPENDS; a missing or NaN value counts as DEPENDS."""
    import tempfile
    chk = {}
    reps, _ = score(null_dir, base_dir, mechanisms=MECHANISMS, flight_id="next-answers", write=False)
    for m in MECHANISMS:
        ref = json.loads((HERE / "untested_spread" / f"{m}.json").read_text())
        same = len(ref["rows"]) == len(reps[m]["rows"]) and all(
            a["key"] == b["key"] and a["verdict"] == b["verdict"] and a["delta"] == b["delta"]
            and a["per_seed_delta"] == b["per_seed_delta"] and a["se"] == b["se"] and a["z"] == b["z"]
            for a, b in zip(ref["rows"], reps[m]["rows"])) and ref["depends"] == reps[m]["depends"]
        chk[f"reproduces flight-1 {m}.json row for row"] = bool(same)
    lf = next(r for r in reps["coupling"]["rows"] if r["key"] == "LF_rt")
    chk[_SB.lit("model/traces/untested_spread_flight2.py@336-1")] = round(lf["delta"], 3) == _SB.lit("model/traces/untested_spread_flight2.py@336-2") and round(lf["z"], 1) == _SB.lit("model/traces/untested_spread_flight2.py@336-3")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for s in US.SEEDS:
            b = json.loads((Path(base_dir) / f"wtb-s{s}.patterns.json").read_text())
            st = dict(b["stats"])
            st["P9_testing"] = st.get("P9_testing") if st.get("P9_testing") is not None else 0.5
            st["KPg_gap"] = st.get("KPg_gap") if st.get("KPg_gap") is not None else _SB.lit("model/traces/untested_spread_flight2.py@343-4")
            (td / f"wtb-s{s}.patterns.json").write_text(json.dumps({"stats": st}))
            nul = dict(st)
            nul["KPg_gap"] = (st.get("KPg_gap") or 0.0) + _SB.lit("model/traces/untested_spread_flight2.py@346-5")          # a large move: DEPENDS
            nul["IL1_d1"] = float("nan")                                # NaN: DEPENDS
            nul.pop("LF_rt", None)                                      # missing: DEPENDS
            (td / f"effort-state-s{s}.json").write_text(json.dumps({"stats": nul}))
        r2, _ = score(td, td, mechanisms=("effort-state",), write=False)
        rows = {r["key"]: r for r in r2["effort-state"]["rows"]}
        chk["KPg_gap DEPENDS carries the hazy mark"] = rows["KPg_gap"].get("verdict_printed") == "DEPENDS" + HAZY_MARK
        chk["NaN counts as DEPENDS"] = rows["IL1_d1"]["verdict"] == "DEPENDS"
        chk["missing counts as DEPENDS"] = rows["LF_rt"]["verdict"] == "DEPENDS"
        chk["no mc_se reported DEPENDS with its reason"] = rows["P9_testing"]["verdict"] == "DEPENDS" and \
            "no mc_se" in rows["P9_testing"].get("reason", "")
        chk["flight 2's proxies read from flight.yaml"] = proxies_of(FLIGHT) == ["IL1_d1", "P9_testing", "LF_rt", "KPg_gap"]
        # A2.2: the nine fly_flagged entries, each with a reported spread
        ff = fly_flagged()
        named = {f"untested-{m}" for m in SIM_MECHANISMS} | {ESTIMATOR_FLAG}
        chk["the nine fly_flagged entries are exactly the runner's eight nulls and the estimator row"] = (
            len(ff) == 9 and set(ff) == named)
        for s in US.SEEDS:                                   # the eight nulls on stand-in runs (copies of the base)
            b = json.loads((td / f"wtb-s{s}.patterns.json").read_text())
            for m in SIM_MECHANISMS:
                (td / f"{m}-s{s}.json").write_text(json.dumps(b))
        r9, md9 = score(td, td, write=False)
        chk["the nine-row table: eight nulls and the estimator row last"] = (
            len(md9) == 2 + 9 and md9[-1].startswith(f"| {ESTIMATOR_FLAG} | real-data predictive spread")
            and [ln.split(" | ")[0][2:] for ln in md9[2:10]] == list(SIM_MECHANISMS))
        chk["identical null and base: every simulator row holds (no-mc_se P9 aside)"] = all(
            r["verdict"] == "holds" for m in SIM_MECHANISMS for r in r9[m]["rows"] if r["key"] != "P9_testing")
        import re as _re
        wsrc = (ROOT / "world.py").read_text()
        chk["each new null names a world.py module constant"] = all(
            _re.search(rf"^(?:[A-Z0-9_]+, )*{nm}(?:, [A-Z0-9_]+)* = ", wsrc, _re.M)
            for v in NEW_NULLS.values() for nm in [v.split("=")[0]])
        chk["record_ok accepts the runner's own record, refuses a changed arm"] = (
            record_ok(r9["spacing"], "spacing")[0]
            and not record_ok({**r9["spacing"], "arm": "SP_G2=0.0"}, "spacing")[0]
            and not record_ok({**r9["spacing"], "code_sha256": {}}, "spacing")[0])
        chk["lesson-attachment's null is revision 4's"] = NULLS9["lesson-attachment"] == US.NULLS["lesson-attachment"]
    ok = all(chk.values())
    print(json.dumps({"selftest": "PASS" if ok else "FAIL", "checks": chk}, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest(a[1], a[2]))
    if a[:1] == ["--score"]:
        score(a[1], a[2])
        sys.exit(0)
    if a[:1] == ["--launch-selftest"]:
        sys.exit(launch_selftest(a[1]))
    if a[:1] == ["--run"]:
        run(a[1], int(a[a.index("--workers") + 1]) if "--workers" in a else 2)
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
