"""
The chunk takeover's code/design disagreement (CHUNK_1104) tested against the current form on the release base.
DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the pre-registration: the file is committed alone, before any
run of it; an amendment is a separate commit made before the result it affects is read.

WHY (mechanisms.yaml chunking; out/audit/chunking.md section 2(a), 2(b), 4.i). The design says a discovered chunk's
takeover probability pK grows "logistically with use"; the code (CHUNK_1104 0) grows it on every composite attempt on
the edge after discovery, used or not, so pK reaches .5 after exactly 19 composite attempts whatever the learner does.
The audit's seed-0 trace (an earlier stack, 4 Nov) put 22% of pK's growth on attempts that never used the route. The
switch is world.CHUNK_1104 = 1 (default 0, byte-identical off, NOT REGISTERED until now).

WHAT IS TESTED, AND WHY CHANGE 2 IS INCLUDED. CHUNK_1104 1 makes both of the audit's corrections: (1) pK += TAKEOVER pK
(1 - pK) only on attempts that used the chunked route; (2) rich_score contracts each formed chunk to one automated
element of level mean(theta) x prof, as elements() does (overlap: higher pK, then the larger edge). Change 2 is
included because it is the other half of the same disagreement (audit 2(b): the rich path counts a chunk's components
as separate elements while elements() contracts them, so the two paths model one claim two ways), because the switch
implements the two together (testing change 1 alone would need new model code, a further change to test), and because
rich_score feeds only the rich-task statistics (P5, P6; audit 2(b)), so any movement there is attributed to change 2
and named as such. Success-conditioning of the takeover is not part of the switch and not tested.

CONFIGURATION. The release base (release_base.REL, world.py's defaults, asserted with release_base.assert_module in every
P job) + emulator_v2.R5 + emulator_v2.H, the configuration every V1 target is read on (as diag/c4s_gap_diagnosis.py).
  BASE  CHUNK_1104 0 (the current form).       CH  CHUNK_1104 1.
READOUTS (N 1500, spent seeds 0, 1, 2, 3, OMP_NUM_THREADS 1, at most 3 workers): patterns.main in full ("P" jobs) and
clone_lab.readout_targets ("T" jobs: the tuned C2 rows). Only targets with role tuned or diagnostic are kept from either
readout; held-out rows are dropped in the job, before anything is written, so no held-out value is read. In each P job
patterns.v7d_end is wrapped to read, from the year-end world and without any draw or state change, every discovered
learner-edge's pK and prof:
  n_used = round(log((1 - prof)/(1 - PROF0)) / log(1 - PROF_RATE)) (prof grows by PROF_RATE (1 - prof) on exactly the
  attempts that used the route, from PROF0 at discovery; 1 - prof = 0 is counted as n_used 10000);
  pk_used = PK0 iterated n_used times under pK + TAKEOVER pK (1 - pK), the value the design's rule gives;
  exact = |pK - pk_used| <= 1e-9; overgrown = pK > pk_used + 1e-9;
  and the mean pK over discovered learner-edges, the share discovered and the share formed (pK >= .5).

THE FLOOR ("CHUNK_1104 TEST: FLOOR FAIL: NOT READ (<checks>)"):
  F1 THE CHECK SEES THE DISAGREEMENT (detection floor). At BASE the share of discovered learner-edges that are
     overgrown is above 0 on every seed: the instrument detects the known defect where it is.
  F2 THE FIX IS EXACT. At CH every discovered learner-edge is exact on every seed (share 1). This can fail only by a
     coding error, and it is the registered sense of "the code/design disagreement is fixed".
  F3 THE SWITCH TAKES. CH's mean pK over discovered learner-edges is below BASE's on every seed.
  F4 THE RULE SEES AN EXIT (a check of this file's reading code, not of the model). For every kept banded target whose
     BASE 4-seed mean is inside its band, BASE's per-seed values shifted past the nearer finite edge by (distance to
     that edge) + 3 x (its seed SD, or .01 where that is 0) are read as pushed out by the same function, and BASE read
     against itself pushes nothing out.

THE READ. Means over the 4 seeds; paired differences CH - BASE by seed, SE = SD / sqrt(4).
  A target is IN BAND NOW if BASE's mean lies inside its band (targets.bands(); an infinite edge counts as satisfied)
  and is PUSHED OUT if, in addition, CH's mean lies outside it. Every exit counts, however near the edge (no near-miss
  allowance: the brief's rule is that no target in band now leaves its band); its paired d, SE and distance beyond the
  edge in paired SEs are printed beside. Targets brought into band are reported, and decide nothing.
VERDICT STRINGS (fixed here):
  "CHUNK_1104 TEST: DISAGREEMENT <FIXED | NOT FIXED>: CH exact <x> of <n> discovered learner-edges (all seeds); BASE
   overgrown <share> (per seed ...)"
  "CHUNK_1104 TEST: MEAN pK <base> -> <ch>; FORMED <base> -> <ch>; DISCOVERED <base> -> <ch>"
  per moved target (|d| >= 3 paired SE, or any d where the SE is 0): "CHUNK_1104 TEST MOVE <key>: <base> -> <ch> (d <d>,
   SE <s>; band [lo, hi]; <IN -> IN | IN -> OUT | OUT -> IN | OUT -> OUT>)"; and every PUSHED OUT target, moved or not.
  "CHUNK_1104 TEST: ADOPT CHUNK_1104=1 INTO THE RELEASE BASE" only when the disagreement is FIXED and no target is
   PUSHED OUT; otherwise "CHUNK_1104 TEST: NOT ADOPTED (<pushed-out targets>); DISCLOSE THE DISAGREEMENT".
  CAVEAT on every result: development evidence on spent seeds; four seeds; the tuned rows are fit bands at most.
PRIORS RECORDED BEFORE THIS FILE (an earlier stack, out/audit/chunking.md): mean pK at year end .86 -> .52, formed
.100 -> .055, discovery unchanged; on r5 at N 500, seeds 0/1, N2 lost on both seeds (a screen, 4 Nov). P4, which the
audit predicts moves away from its band, is held out here and not read.

COMPUTE: 16 jobs (2 cells x 2 readouts x 4 seeds), at most 3 workers, about 35 minutes (the c4s fix test's jobs on
this container: about 7 minutes a P job and 4 a T job at N 1500); launched detached with a tracked watcher; records
under $CH1104_SCRATCH (default /tmp/lsim-agent-c0/chunk1104), one JSON per job, resumable; aggregates to
diag/out/chunk1104/. CH1104_SMOKE_N (e.g. 100) is a code test only, never read: it was run before this commit, into
a scratch folder, to check that the jobs and the report run end to end.

    python3 diag/chunk1104_test.py run [--jobs 3]
    python3 diag/chunk1104_test.py report
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
sys.path[:0] = [str(MODEL), str(MODEL / "emulator"), str(MODEL / "lab"), str(HERE)]
import release_base as RB  # noqa: E402

R5 = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30"  # emulator_v2.R5
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"  # emulator_v2.H
CELLS = {"BASE": {}, "CH": {"CHUNK_1104": 1}}
SEEDS = [0, 1, 2, 3]
OUT = HERE / "out" / "chunk1104"
SCR = Path(os.environ.get("CH1104_SCRATCH", "/tmp/lsim-agent-c0/chunk1104"))
SMOKE_N = os.environ.get("CH1104_SMOKE_N")  # a code test only, into another scratch folder; never read


def kept_keys():
    import targets_files as TF
    return {e["key"] for e in TF.load()["entries"] if e.get("role") in ("tuned", "diagnostic")}


def jobs():
    return [(c, k, s) for k in ("P", "T") for c in CELLS for s in SEEDS]


def chunk_state(w, W):
    """Year-end pK against the design's rule applied to the attempts that used the route (read only)."""
    disc = w.disc.astype(bool)
    pk, prof = w.pK[disc], w.prof[disc]
    one = 1.0 - prof
    with np.errstate(divide="ignore", invalid="ignore"):
        n = np.where(one > 0, np.log(one / (1 - W.PROF0)) / np.log(1 - W.PROF_RATE), 10000.0)
    n = np.rint(n).astype(int)
    ref = np.full(len(n), W.PK0)
    for t in range(int(n.max()) if len(n) else 0):
        g = n > t
        ref[g] = ref[g] + W.TAKEOVER * ref[g] * (1 - ref[g])
    return {"n_disc": int(disc.sum()), "exact": int((np.abs(pk - ref) <= 1e-9).sum()),
            "overgrown": int((pk > ref + 1e-9).sum()), "mean_pk": float(pk.mean()),
            "formed": float((w.pK >= 0.5).mean()), "discovered": float(disc.mean())}


def _job():
    cname, kind, seed = os.environ["CH1104_JOB"].split(",")
    seed, cell = int(seed), CELLS[cname]
    os.chdir(MODEL)
    keep = kept_keys()
    rec = {"cell": cname, "kind": kind, "seed": seed, "set": cell}
    if kind == "P":
        os.environ["OVERRIDE"] = ",".join(([f"N_LEARNERS={SMOKE_N}"] if SMOKE_N else []) + [R5, H]
                                          + [f"{k}={v}" for k, v in cell.items()])
        import world as W
        import patterns as P
        RB.assert_module(W)
        for k, v in cell.items():
            assert getattr(W, k) == v, k
        orig = P.v7d_end

        def wrapped(lg, w):
            rec["chunk"] = chunk_state(w, W)
            return orig(lg, w)
        P.v7d_end = wrapped
        sys.argv = ["patterns.py", "--seed", str(seed)]
        P.main()
        pf = MODEL / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
        res = json.loads(pf.read_text())
        pf.unlink()
        rec["stats"] = {k: v for k, v in res["stats"].items() if k in keep and not isinstance(v, (list, dict))}
    else:
        import clone_lab as CL
        os.environ["EMU_SCRATCH"] = str(SCR / "emu")
        (SCR / "emu").mkdir(parents=True, exist_ok=True)
        r = CL.readout_targets(MODEL, {"set": dict(cell)}, seed, {"n": int(SMOKE_N or 1500)})
        rec["stats"] = {k: v for k, v in r["stats"].items() if k in keep}
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cname}-{kind}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def job(cname, kind, seed):
    f = SCR / f"{cname}-{kind}-s{seed}.json"
    if not f.exists():
        env = dict(os.environ, OMP_NUM_THREADS="1", CH1104_JOB=f"{cname},{kind},{seed}",
                   TAG=f"ch1104-{cname}-{kind}-s{seed}")
        p = subprocess.run(["nice", "-n", "10", sys.executable, __file__, "_job"], cwd=MODEL, env=env,
                           capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f"{cname} {kind} {seed}: {p.stderr[-3000:]}")
    return cname, kind, seed


def inside(x, bd):
    return (not np.isfinite(bd[0]) or x >= bd[0]) and (not np.isfinite(bd[1]) or x <= bd[1])


def pushed_out(base_vals, cell_vals, bands):
    """Targets inside their band at BASE (4-seed mean) and outside it in the cell."""
    return sorted(k for k in base_vals if k in cell_vals and k in bands
                  and inside(float(np.mean(base_vals[k])), bands[k])
                  and not inside(float(np.mean(cell_vals[k])), bands[k]))


def report():
    import targets as TG
    R = {j: json.loads((SCR / f"{j[0]}-{j[1]}-s{j[2]}.json").read_text()) for j in jobs()}
    se = lambda xs: float(np.std(xs, ddof=1) / math.sqrt(len(xs)))
    bands = TG.bands()
    vals = {}
    for c in CELLS:
        keys = set(R[(c, "P", 0)]["stats"]) | set(R[(c, "T", 0)]["stats"])
        v = {}
        for k in keys:
            src = "P" if k in R[(c, "P", 0)]["stats"] else "T"
            xs = [R[(c, src, s)]["stats"].get(k) for s in SEEDS]
            if all(x is not None and np.isfinite(x) for x in xs):
                v[k] = [float(x) for x in xs]
        vals[c] = v
    ck = {c: [R[(c, "P", s)]["chunk"] for s in SEEDS] for c in CELLS}
    bad = []
    if not all(r["overgrown"] > 0 for r in ck["BASE"]):
        bad.append("F1")
    if not all(r["exact"] == r["n_disc"] for r in ck["CH"]):
        bad.append("F2")
    if not all(c["mean_pk"] < b["mean_pk"] for b, c in zip(ck["BASE"], ck["CH"])):
        bad.append("F3")
    inb = [k for k in vals["BASE"] if k in bands and inside(float(np.mean(vals["BASE"][k])), bands[k])
           and (np.isfinite(bands[k][0]) or np.isfinite(bands[k][1]))]
    plant = {}
    for k in inb:
        x, (lo, hi) = np.array(vals["BASE"][k]), bands[k]
        sd = float(np.std(x, ddof=1)) or 0.01
        m = float(x.mean())
        up = (hi - m) if np.isfinite(hi) else np.inf
        dn = (m - lo) if np.isfinite(lo) else np.inf
        plant[k] = list(x + (up + 3 * sd) if up <= dn else x - (dn + 3 * sd))
    if pushed_out({k: vals["BASE"][k] for k in inb}, plant, bands) != sorted(inb) or pushed_out(vals["BASE"], vals["BASE"], bands):
        bad.append("F4")
    res = {"floor": bad, "chunk": ck}
    lines = []
    if bad:
        lines.append(f"CHUNK_1104 TEST: FLOOR FAIL: NOT READ ({', '.join(bad)})")
    else:
        lines.append("CHUNK_1104 TEST: FLOOR PASS (F1-F4)")
        nd = sum(r["n_disc"] for r in ck["CH"])
        ex = sum(r["exact"] for r in ck["CH"])
        og = [r["overgrown"] / r["n_disc"] for r in ck["BASE"]]
        fixed = ex == nd
        lines.append(f"CHUNK_1104 TEST: DISAGREEMENT {'FIXED' if fixed else 'NOT FIXED'}: CH exact {ex} of {nd} discovered "
                     f"learner-edges (all seeds); BASE overgrown {np.mean(og):.3f} (per seed "
                     f"{', '.join(f'{x:.3f}' for x in og)})")
        mm = lambda c, f: float(np.mean([r[f] for r in ck[c]]))
        lines.append(f"CHUNK_1104 TEST: MEAN pK {mm('BASE', 'mean_pk'):.3f} -> {mm('CH', 'mean_pk'):.3f}; FORMED "
                     f"{mm('BASE', 'formed'):.3f} -> {mm('CH', 'formed'):.3f}; DISCOVERED {mm('BASE', 'discovered'):.3f} -> "
                     f"{mm('CH', 'discovered'):.3f}")
        out = pushed_out(vals["BASE"], vals["CH"], bands)
        rows = {}
        for k in sorted(set(vals["BASE"]) & set(vals["CH"]) & set(bands)):
            d = np.array(vals["CH"][k]) - np.array(vals["BASE"][k])
            s = se(d)
            moved = np.any(d != 0) and (s == 0 or abs(d.mean()) >= 3 * s)
            mb, mc = float(np.mean(vals["BASE"][k])), float(np.mean(vals["CH"][k]))
            vb, vc = "IN" if inside(mb, bands[k]) else "OUT", "IN" if inside(mc, bands[k]) else "OUT"
            rows[k] = {"base": mb, "ch": mc, "d": float(d.mean()), "se": s, "band": list(bands[k]), "verdict": f"{vb} -> {vc}"}
            if moved or k in out:
                lo, hi = bands[k]
                edge = lo if mc < lo else hi
                beyond = f"; {abs(mc - edge) / s:.1f} paired SE beyond its edge" if k in out and s > 0 else ""
                lines.append(f"CHUNK_1104 TEST MOVE {k}: {mb:+.4f} -> {mc:+.4f} (d {d.mean():+.4f}, SE {s:.4f}; band "
                             f"[{lo}, {hi}]; {vb} -> {vc}{beyond})")
        res["targets"], res["pushed_out"], res["fixed"] = rows, out, fixed
        if fixed and not out:
            lines.append("CHUNK_1104 TEST: ADOPT CHUNK_1104=1 INTO THE RELEASE BASE")
        else:
            why = ", ".join(out) if out else "the disagreement is not fixed"
            lines.append(f"CHUNK_1104 TEST: NOT ADOPTED ({why}); DISCLOSE THE DISAGREEMENT")
    lines.append("CAVEAT: development evidence on spent seeds; four seeds; the tuned rows are fit bands at most.")
    out_dir = SCR / "smoke-report" if SMOKE_N else OUT
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "result.json").write_text(json.dumps(res, indent=1, default=float))
    (out_dir / "report.md").write_text("\n".join(lines) + "\n")
    if not SMOKE_N:
        print("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "_job":
        _job()
        sys.exit(0)
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["run", "report"])
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    if a.what == "run":
        SCR.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(min(a.jobs, 3)) as ex:
            for r in ex.map(job, *zip(*jobs())):
                print(*r, "done", flush=True)
    else:
        report()
