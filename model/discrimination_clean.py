"""
Discrimination audit for the three clean switches only (12 Nov 2026): does adding no_item_memory, no_lesson_attachment
and no_chunks (clean_switches.py) to discrimination v2's 20 ablations change any held-out target's staged
`discriminating` value? Exploration on spent development seeds; no counted statistic. Written before any run.

Reuses discrimination_v2.py's machinery by import, unedited: its base override (BASE_OV), its seeds (ablations on 0-4),
its base runs on seeds 0-9 (already on disk in out/discrimination-v2/runs/, gitignored), its threshold (|z| >= 3), its
detection floor (DV.floor, base runs only) and its decision rule ("yes" when moved by some but not every ablation,
"no" when moved by none, "unspecified" when not computable or below the floor). The only change is the ablation set:
DV's 20 arms plus the three switches, 23 in all. Each switch is installed through clean_switches.install on the
freshly imported world module before patterns.py runs (constant overrides only; their no-op and scope tests are in
test_clean_switches.py). no_anchor_encoding keeps its v2 runs; mechanism_map.yaml now names it a partial
lesson-attachment arm, which changes its label, not its numbers. Coupling stays the clean growth-coupling switch
(no_growth_coupling, v2), not consolidate's no_coupling.

The base runs must be the current base: the job refuses unless world.py and patterns.py are unchanged since the v2
base runs were written (their files' commit dates precede the runs; checked by hash against git at HEAD).

Seeds 0-4 only (spent; a working note not in this repository). 15 full-size runs, nice -n 15, 2 workers, OMP threads 1, resume-safe; raw runs in
out/discrimination-v2/runs/ (gitignored); the aggregate is out/discrimination-v2/clean-switches.json. No band and no
held-out value is read; the report prints z, counts and decisions only. `stage` adds a `clean_switches` line inside the
existing `discriminating_staged` block of each held-out entry whose decision or movers change (never the live
`discriminating` field), and writes nothing when nothing changes.

    python3 discrimination_clean.py run       # every job not yet on disk
    python3 discrimination_clean.py job <arm> <seed>
    python3 discrimination_clean.py report    # -> out/discrimination-v2/clean-switches.json
    python3 discrimination_clean.py stage
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clean_switches as CS  # noqa: E402
import discrimination_v2 as DV  # noqa: E402

NEW = tuple(CS.SWITCHES)
RES = DV.OUT / "clean-switches.json"


def job(arm, seed):
    seed = int(seed)
    assert seed in DV.SPENT_DEV and seed in DV.ABL_SEEDS, seed
    assert arm in NEW, arm
    os.environ["OVERRIDE"] = DV.BASE_OV
    os.environ["TAG"] = f"dv2c-{arm}"
    t0 = time.time()
    import world as W
    CS.install(arm, W)
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    DV.RUNS.mkdir(parents=True, exist_ok=True)
    tmp = DV.run_path(arm, seed).with_suffix(".tmp")
    tmp.write_text(json.dumps({"arm": arm, "seed": seed, "override": os.environ["OVERRIDE"],
                               "switch": {"clean_switches": arm, "set": CS.SWITCHES[arm]["set"]},
                               "seconds": round(time.time() - t0, 1), "stats": d["stats"]}, default=float))
    tmp.replace(DV.run_path(arm, seed))


def base_current():
    """world.py and patterns.py last changed (git) before the v2 base runs were written."""
    runs = [DV.run_path("base", s) for s in DV.BASE_SEEDS]
    assert all(p.exists() for p in runs), "discrimination v2 base runs are not on this machine"
    t_runs = min(p.stat().st_mtime for p in runs)
    for f in ("world.py", "patterns.py", "response.py"):
        ct = subprocess.run(["git", "log", "-1", "--format=%ct", "--", f], cwd=HERE, capture_output=True, text=True).stdout
        dirty = subprocess.run(["git", "status", "--porcelain", "--", f], cwd=HERE, capture_output=True, text=True).stdout
        assert not dirty.strip(), f"{f} has uncommitted changes"
        assert int(ct) < t_runs, f"{f} changed after the v2 base runs"


def run(workers=2):
    base_current()
    todo = [(a, s) for a in NEW for s in DV.ABL_SEEDS if not DV.run_path(a, s).exists()]
    print(f"{len(todo)} jobs to run", flush=True)
    live = []
    (DV.OUT / "logs").mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers:
            a, s = todo.pop(0)
            log = open(DV.OUT / "logs" / f"{a}-seed{s}.log", "w")
            p = subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "job", a, str(s)], cwd=HERE,
                                 stdout=log, stderr=subprocess.STDOUT)
            live.append((p, a, s))
            print(f"start {a} {s}", flush=True)
        time.sleep(5)
        for p, a, s in list(live):
            if p.poll() is not None:
                live.remove((p, a, s))
                print(f"done {a} {s} rc={p.returncode}", flush=True)


def report():
    import yaml
    old = json.loads((DV.OUT / "result.json").read_text())
    abl_old = list(old["ablations"])
    abl = abl_old + list(NEW)
    base = DV._load("base", DV.BASE_SEEDS)
    ab = {a: DV._load(a, DV.ABL_SEEDS) for a in abl}
    reg = __import__("targets_files").load(HERE)
    held = [e["key"] for e in reg["entries"] if e.get("role") == "held-out"]
    keys = sorted(set().union(*[set(base[s]) for s in DV.BASE_SEEDS]))
    comp = [k for k in keys if all(DV._scalar(base[s].get(k)) for s in DV.BASE_SEEDS)
            and all(DV._scalar(ab[a][s].get(k)) for a in abl for s in DV.ABL_SEEDS)]
    sd = {k: float(np.std([base[s][k] for s in DV.BASE_SEEDS], ddof=1)) for k in comp}
    comp = [k for k in comp if sd[k] > 0]
    z = {(a, k): float(np.mean([ab[a][s][k] - base[s][k] for s in DV.ABL_SEEDS]) / sd[k]) for a in abl for k in comp}
    fl = DV.floor(base, comp, np.array([sd[k] for k in comp]))
    rows, changed = {}, []
    for k in held:
        r_old = old["held_out"][k]
        if k not in comp:
            rows[k] = {"v2": r_old["new"], "with_clean": "unspecified", "basis": "not computable"}
            continue
        f = fl[k]
        floor_ok = f["+0"] <= 0.05 and f["+4"] >= 0.80 and f["-4"] >= 0.80
        mv = {a: round(z[(a, k)], 2) for a in abl if abs(z[(a, k)]) >= DV.Z}
        n = len(mv)
        new = "unspecified" if not floor_ok else ("yes" if 0 < n < len(abl) else "no")
        by_new = {a: round(z[(a, k)], 2) for a in NEW}
        rows[k] = {"v2": r_old["new"], "with_clean": new, "moved_by_n": n, "of": len(abl),
                   "moved_by_new": {a: v for a, v in mv.items() if a in NEW}, "z_new": by_new,
                   "near_miss_new": {a: v for a, v in by_new.items() if 2 <= abs(v) < DV.Z}}
        if new != r_old["new"] or rows[k]["moved_by_new"]:
            changed.append(k)
    # the v2 z's must be reproduced from the same runs (the machinery is unchanged)
    drift = max(abs(z[(a, k)] - old["z"][f"{a}|{k}"]) for a in abl_old for k in comp if f"{a}|{k}" in old["z"])
    res = {"design": "discrimination_clean.py docstring", "ablations": abl, "new": list(NEW),
           "switches": {a: CS.SWITCHES[a] for a in NEW}, "v2_z_reproduced_max_abs_diff": drift,
           "held_out": rows, "changed": changed,
           "moved_any_key": {a: sorted(k for k in comp if abs(z[(a, k)]) >= DV.Z) for a in NEW},
           "z_new": {f"{a}|{k}": round(z[(a, k)], 4) for a in NEW for k in comp}}
    RES.write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({"changed": {k: (rows[k]["v2"], rows[k]["with_clean"], rows[k].get("moved_by_new")) for k in changed},
                      "moved_any_key_counts": {a: len(v) for a, v in res["moved_any_key"].items()},
                      "v2_z_reproduced_max_abs_diff": drift}, indent=1))


def stage():
    res = json.loads(RES.read_text())
    if not res["changed"]:
        print("nothing changes: targets.yaml untouched")
        return
    for _part in __import__("targets_files").parts(HERE):  # each part edited entry by entry (targets_files.py)
        lines = _part.read_text().split("\n")
        out, key, i = [], None, 0
        while i < len(lines):
            ln = lines[i]
            if ln.startswith("- key: "):
                key = ln[7:].strip()
            if ln.startswith("    clean_switches: "):  # drop an old note
                i += 1
                continue
            out.append(ln)
            i += 1
            if ln == "  discriminating_staged:" and key in res["changed"]:
                while i < len(lines) and lines[i].startswith("    ") and not lines[i].startswith("    clean_switches: "):
                    out.append(lines[i])
                    i += 1
                r = res["held_out"][key]
                mv = ", ".join(f"{a} {v:+.1f}" for a, v in r["moved_by_new"].items()) or "none of the three"
                txt = (f"with the three clean switches (discrimination_clean.py, 12 Nov 2026): {r['with_clean']} (moved by "
                       f"{r['moved_by_n']} of {r['of']}; new movers: {mv}); staged, not adopted")
                out.append("    clean_switches: " + DV._q(txt))
        _part.write_text("\n".join(out))
    print(f"staged a clean_switches note on {len(res['changed'])} held-out entries")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "run":
        run(int(os.environ.get("WORKERS", "2")))
    elif cmd == "job":
        job(sys.argv[2], sys.argv[3])
    elif cmd == "report":
        report()
    elif cmd == "stage":
        stage()
