"""
Amendment to the CHUNK_1104 test (diag/chunk1104_test.py, registered and read 24 Nov; diag/out/chunk1104/): the same test on more
seeds, on the new release base. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring is the pre-registration of the
amendment (David's decision, 24 Nov): the file is committed alone, before any run of it.

WHY. The first test fixed the code/design disagreement exactly (14108 of 14108 discovered learner-edges) and pushed
nothing out except P1_share, whose 4-seed mean read [sealed] against its band [[sealed], [sealed]] (current form [sealed]; paired
d +.040, SE .046, so 0.5 paired SE beyond the edge). Four seeds cannot tell that apart from noise, so the test is
re-read with enough seeds to size P1_share's paired difference.

WHAT CHANGES FROM THE REGISTERED TEST, AND NOTHING ELSE:
  1. THE BASE. Since D0027 (digest 27c8636ceda0d0c5) the release base holds R5 (emulator_v2.R5's nine settings), so
     base + H is the configuration targets are read on. The P jobs therefore no longer pass R5 in OVERRIDE (only H and
     the cell), and assert that every R5 setting in world is at its emulator_v2.R5 value (on, not switched off). The T
     jobs go through clone_lab.readout_targets, which still passes V2.R5 + V2.H itself; the job asserts that V2.R5
     parses to exactly release_base.REL's values, so that override sets each R5 switch to the value it already has
     (applied once in effect, never off). The fast tier's R5_OFF configuration is not used here.
  [sealed] THE SEEDS. The paired SD of P1_share's CH - BASE difference on seeds 0-3 was [sealed] (SE [sealed] x 2). For a paired
     SE of at most about .015, n >= (.0918 / .015)^2 = 37.5, so n = 38, fixed now and not changed by what the run
     shows: seeds 0-3 re-read on the new base, and the fresh spent seeds 4-11 and 13-38 (seed 12 is excluded, as in
     clone_lab.SPENT; seeds 32-38 are outside clone_lab.SPENT's 0-31 but spent, with output on disk from earlier
     registrations: score_v8h.py, "every seed 0-61 has output on disk"). No seed is added, dropped or re-run after a
     result is seen, except a job that crashes, which is re-run unchanged on the same seed.
  3. OUTPUT. Records under $CH1104B_SCRATCH (default /tmp/lsim-agent-chunk/chunk1104b), one JSON per job, resumable;
     aggregate to diag/out/chunk1104-retest/.

THE SAME AS REGISTERED: cells BASE (CHUNK_1104 0) and CH (CHUNK_1104 1); readouts (patterns.main "P" jobs with the
year-end chunk-state wrapper, clone_lab.readout_targets "T" jobs; only tuned and diagnostic rows kept, held-out rows
dropped in the job before anything is written); N 1500; OMP_NUM_THREADS 1; at most 3 workers; the targets and bands
(targets.bands()); the floor F1-F4 exactly as in chunk1104_test.py, now over 38 seeds; the reading of means and
paired SEs (SE = SD / sqrt(38)); IN BAND NOW, PUSHED OUT and MOVE as defined there; the verdict strings, prefixed
"CHUNK_1104 RETEST".

THE ADOPTION RULE (judged on the new base, 38-seed means):
  ADOPT CHUNK_1104=1 only if (a) the floor passes, (b) the disagreement is FIXED (CH exact on every discovered
  learner-edge, every seed), (c) CH's P1_share mean lies inside [[sealed], [sealed]], and (d) no other target that is IN BAND
  NOW (BASE's mean inside its band) is PUSHED OUT (CH's mean outside it). Otherwise NOT ADOPTED, naming the failed
  conditions; the disagreement is then disclosed (disclosures-draft section 35).
  A MEAN WITHIN ONE PAIRED SE OF AN EDGE is judged by its mean alone, as registered: inside (edges inclusive) is in,
  outside is out. There is no allowance either way, no tie-break by a test of the difference, and no further seeds or
  re-run because a mean is near an edge. Such a target is flagged "NEAR EDGE (<x> paired SE)" in its line and named
  in the report for David; the flag decides nothing.
VERDICT STRINGS:
  "CHUNK_1104 RETEST: FLOOR PASS (F1-F4)" or "CHUNK_1104 RETEST: FLOOR FAIL: NOT READ (<checks>)"
  "CHUNK_1104 RETEST: DISAGREEMENT <FIXED | NOT FIXED>: ..." and "CHUNK_1104 RETEST: MEAN pK ...", as registered
  "CHUNK_1104 RETEST P1_share: <base> -> <ch> (d <d>, SE <s>; band [[sealed], [sealed]]; <IN|OUT> -> <IN|OUT>)"
  "CHUNK_1104 RETEST MOVE <key>: ..." per moved or pushed-out target, as registered
  "CHUNK_1104 RETEST: ADOPT CHUNK_1104=1 INTO THE RELEASE BASE" or
  "CHUNK_1104 RETEST: NOT ADOPTED (<reasons>); DISCLOSE THE DISAGREEMENT"
  CAVEAT on every result: development evidence on spent seeds; the tuned rows are fit bands at most.

COMPUTE: 152 jobs (2 cells x 2 readouts x 38 seeds), at most 3 workers, about 5 hours (about 7 minutes a P job and 4
a T job at N 1500 on this container); launched detached with a tracked watcher restarted at its limit; resumable from
the per-job records. CH1104B_SMOKE_N (e.g. 400; patterns needs at least 400) is a code test only, never read: it was run before this commit, into
another scratch folder, on two seeds, to check that the jobs and the report run end to end.

    python3 diag/chunk1104_retest.py run [--jobs 3]
    python3 diag/chunk1104_retest.py report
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
from chunk1104_test import chunk_state, inside, kept_keys, pushed_out  # noqa: E402

H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"  # emulator_v2.H
CELLS = {"BASE": {}, "CH": {"CHUNK_1104": 1}}
SMOKE_N = os.environ.get("CH1104B_SMOKE_N")  # a code test only, into another scratch folder; never read
SEEDS = [0, 1] if SMOKE_N else [s for s in range(39) if s != 12]
OUT = HERE / "out" / "chunk1104-retest"
SCR = Path(os.environ.get("CH1104B_SCRATCH", "/tmp/lsim-agent-chunk/chunk1104b"))
P1 = "P1_share"


def r5_settings():
    import emulator_v2 as V2
    assert V2.H == H, "emulator_v2.H changed"
    out = {}
    for kv in V2.R5.split(","):
        k, v = kv.split("=")
        out[k] = float(v)
    return out


def check_r5(W):
    """R5 is in the base once and on: emulator_v2.R5's values equal REL's and world's."""
    for k, v in r5_settings().items():
        assert k in RB.REL and float(RB.REL[k]) == v, f"R5 {k}: REL {RB.REL.get(k)!r} vs emulator_v2 {v}"
        assert float(getattr(W, k)) == v, f"R5 {k} in world is {getattr(W, k)!r}, not {v}"


def _job():
    cname, kind, seed = os.environ["CH1104B_JOB"].split(",")
    seed, cell = int(seed), CELLS[cname]
    os.chdir(MODEL)
    os.environ["EMU_SCRATCH"] = str(SCR / "emu")  # emulator_v2 (R5's string, the T readout) refuses to import without it
    (SCR / "emu").mkdir(parents=True, exist_ok=True)
    keep = kept_keys()
    rec = {"cell": cname, "kind": kind, "seed": seed, "set": cell}
    if kind == "P":
        os.environ["OVERRIDE"] = ",".join(([f"N_LEARNERS={SMOKE_N}"] if SMOKE_N else []) + [H]
                                          + [f"{k}={v}" for k, v in cell.items()])
        import world as W
        import patterns as P
        RB.assert_module(W)
        check_r5(W)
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
        r = CL.readout_targets(MODEL, {"set": dict(cell)}, seed, {"n": int(SMOKE_N or 1500)})
        import world as W
        check_r5(W)
        rec["stats"] = {k: v for k, v in r["stats"].items() if k in keep}
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cname}-{kind}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def jobs():
    return [(c, k, s) for s in SEEDS for k in ("P", "T") for c in CELLS]


def job(cname, kind, seed):
    f = SCR / f"{cname}-{kind}-s{seed}.json"
    if not f.exists():
        env = dict(os.environ, OMP_NUM_THREADS="1", CH1104B_JOB=f"{cname},{kind},{seed}",
                   TAG=f"ch1104b-{cname}-{kind}-s{seed}")
        p = subprocess.run(["nice", "-n", "10", sys.executable, __file__, "_job"], cwd=MODEL, env=env,
                           capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f"{cname} {kind} {seed}: {p.stderr[-3000:]}")
    return cname, kind, seed


def report():
    import targets as TG
    R = {j: json.loads((SCR / f"{j[0]}-{j[1]}-s{j[2]}.json").read_text()) for j in jobs()}
    n = len(SEEDS)
    se = lambda xs: float(np.std(xs, ddof=1) / math.sqrt(len(xs)))
    bands = TG.bands()
    s0 = SEEDS[0]
    vals = {}
    for c in CELLS:
        keys = set(R[(c, "P", s0)]["stats"]) | set(R[(c, "T", s0)]["stats"])
        v = {}
        for k in keys:
            src = "P" if k in R[(c, "P", s0)]["stats"] else "T"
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
    res = {"floor": bad, "chunk": ck, "seeds": SEEDS}
    lines = []
    if bad:
        lines.append(f"CHUNK_1104 RETEST: FLOOR FAIL: NOT READ ({', '.join(bad)})")
    else:
        lines.append("CHUNK_1104 RETEST: FLOOR PASS (F1-F4)")
        nd = sum(r["n_disc"] for r in ck["CH"])
        ex = sum(r["exact"] for r in ck["CH"])
        og = [r["overgrown"] / r["n_disc"] for r in ck["BASE"]]
        fixed = ex == nd
        lines.append(f"CHUNK_1104 RETEST: DISAGREEMENT {'FIXED' if fixed else 'NOT FIXED'}: CH exact {ex} of {nd} "
                     f"discovered learner-edges (all {n} seeds); BASE overgrown {np.mean(og):.3f} (min {min(og):.3f})")
        mm = lambda c, f: float(np.mean([r[f] for r in ck[c]]))
        lines.append(f"CHUNK_1104 RETEST: MEAN pK {mm('BASE', 'mean_pk'):.3f} -> {mm('CH', 'mean_pk'):.3f}; FORMED "
                     f"{mm('BASE', 'formed'):.3f} -> {mm('CH', 'formed'):.3f}; DISCOVERED {mm('BASE', 'discovered'):.3f} "
                     f"-> {mm('CH', 'discovered'):.3f}")
        out = pushed_out(vals["BASE"], vals["CH"], bands)
        rows, near = {}, []
        for k in sorted(set(vals["BASE"]) & set(vals["CH"]) & set(bands)):
            d = np.array(vals["CH"][k]) - np.array(vals["BASE"][k])
            s = se(d)
            moved = np.any(d != 0) and (s == 0 or abs(d.mean()) >= 3 * s)
            mb, mc = float(np.mean(vals["BASE"][k])), float(np.mean(vals["CH"][k]))
            lo, hi = bands[k]
            vb, vc = "IN" if inside(mb, bands[k]) else "OUT", "IN" if inside(mc, bands[k]) else "OUT"
            dist = min(abs(mc - e) for e in (lo, hi) if np.isfinite(e)) if (np.isfinite(lo) or np.isfinite(hi)) else np.inf
            flag = ""
            if s > 0 and dist <= s:
                flag = f"; NEAR EDGE ({dist / s:.2f} paired SE)"
                near.append(k)
            rows[k] = {"base": mb, "ch": mc, "d": float(d.mean()), "se": s, "band": list(bands[k]),
                       "verdict": f"{vb} -> {vc}", "near_edge": bool(flag)}
            if k == P1:
                lines.append(f"CHUNK_1104 RETEST {P1}: {mb:+.4f} -> {mc:+.4f} (d {d.mean():+.4f}, SE {s:.4f}; band "
                             f"[{lo}, {hi}]; {vb} -> {vc}{flag})")
            elif moved or k in out:
                edge = lo if mc < lo else hi
                beyond = f"; {abs(mc - edge) / s:.1f} paired SE beyond its edge" if k in out and s > 0 else ""
                lines.append(f"CHUNK_1104 RETEST MOVE {k}: {mb:+.4f} -> {mc:+.4f} (d {d.mean():+.4f}, SE {s:.4f}; band "
                             f"[{lo}, {hi}]; {vb} -> {vc}{beyond}{flag})")
        p1_in = P1 in rows and rows[P1]["verdict"].endswith("IN")
        others = [k for k in out if k != P1]
        why = ([] if fixed else ["the disagreement is not fixed"]) + ([] if p1_in else [f"{P1} outside its band"]) \
            + [f"{k} pushed out" for k in others]
        res.update(targets=rows, pushed_out=out, fixed=fixed, near_edge=near, adopt=not why)
        if near:
            lines.append(f"CHUNK_1104 RETEST: NEAR EDGE (decides nothing; for David): {', '.join(near)}")
        lines.append("CHUNK_1104 RETEST: ADOPT CHUNK_1104=1 INTO THE RELEASE BASE" if not why else
                     f"CHUNK_1104 RETEST: NOT ADOPTED ({'; '.join(why)}); DISCLOSE THE DISAGREEMENT")
    lines.append(f"CAVEAT: development evidence on spent seeds ({n}); the tuned rows are fit bands at most.")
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
