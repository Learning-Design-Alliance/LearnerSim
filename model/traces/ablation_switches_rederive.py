"""Isolated against confounded ablation arms, with world.py's explicit switches (11 Nov 2026, Denver; calib-ablation patch;
prior committed first: out/ledger/prior-calib-ablation.json; switches tested by traces/ablation_switch_tests.py).

Why. Six existing arms over-reach (out/audit/ablation-specs-2026-11-11.md; a working note not in this repository 1b and 8):
C_COUPLING 0.0 also zeroes lesson anchors; GOAL_SCALE 0 also cuts help-seeking, gaming onset, the goal term of quitting
and the board; no_belonging's IDC 0 cuts identity's channel into effort; REFUTE 0 also stops discussion's refutation;
KC_HALF 1e6 does not stop forgetting. Each is run here beside its isolated arm on the same spent seeds and code.

What. patterns.py at N 1500 (the full size) on spent seeds 0-4, one fresh interpreter per run, nice 19, one thread.
  c2 stack (the stack mechanisms.yaml's P2_achievement reading came from; c1-prescreens.sh R + C2 + H):
    ref      nothing                          (drift check: must equal out/patterns-v7k-ee-r7psi0-ca0.30-bi0.40-seed*.json)
    gc       ABL_GROWTH_COUP 1                (growth coupling off, anchors kept)
    ae       ABL_ANCHOR 1                     (anchor encoding's per-learner dependence off, its mean kept)
    gca2     ABL_GROWTH_COUP 1 + ABL_ANCHOR 2 (restates C_COUPLING 0.0: must equal out/patterns-v7k-ee-c2abl-coup0-seed*.json)
  harness stack (world defaults + patterns.HARNESS_1101, HARNESS_1101B, as discrimination_v2's base without IAFM):
    base; goals_conf GOAL_SCALE 0; goals_iso GOAL_SCALE_GB 0; bel_conf the old no_belonging; bel_iso the same without
    IDC; ref_conf REFUTE 0 + SC_REF 0; ref_iso REFUTE_TEACH 0 + SC_REF 0; forg_conf KC_HALF 1e6; forg_iso NO_DECAY 1.
  intervention trace (traces/intervention_response.py, base stack, N 1500, seeds 0-1, as the persistence reading): gc, ae.
Each run keeps only KEEP's keys (no band is read); KPa_intuitive and TK_trap are held-out and are reported only as
differences in base SDs. patterns.py's own output file is deleted after reading. A diagnostic, effort_mean, is the mean
of effort() over the main world's whole-cohort school-day calls (a recorder around world.effort that draws nothing).
No corpus is read; nothing unpublished.

    python3 traces/ablation_switches_rederive.py patt <stack> <arm> <seed> <outdir>
    python3 traces/ablation_switches_rederive.py int <arm> <seed> <outdir>
    python3 traces/ablation_switches_rederive.py queue <outdir>       # every missing run, one at a time
    python3 traces/ablation_switches_rederive.py report <outdir>      # -> <outdir>/common-cause.json, switches.json
"""
import contextlib
import json
import os
import subprocess
import sys
from pathlib import Path

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
WM = Path(__file__).resolve().parent.parent
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"
OLD_BEL = "IDC=0.0,BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0"
STACKS = {"c2": C2 + "," + H, "harn": H}
ARMS = {
    "c2": {"ref": "", "gc": "ABL_GROWTH_COUP=1", "ae": "ABL_ANCHOR=1", "gca2": "ABL_GROWTH_COUP=1,ABL_ANCHOR=2"},
    "harn": {"base": "", "goals_conf": "GOAL_SCALE=0.0", "goals_iso": "GOAL_SCALE_GB=0.0",
             "bel_conf": OLD_BEL, "bel_iso": OLD_BEL.replace("IDC=0.0,", ""),
             "ref_conf": "REFUTE=0.0,SC_REF=0.0", "ref_iso": "REFUTE_TEACH=0.0,SC_REF=0.0",
             "forg_conf": "KC_HALF=1000000.0", "forg_iso": "NO_DECAY=1"},
}
INT_ARMS = {"gc": "ABL_GROWTH_COUP=1", "ae": "ABL_ANCHOR=1"}
SEEDS = (0, 1, 2, 3, 4)
KEEP = ("P2_achievement", "P13_summer_loss", "P13r_loss_over_gain_theta", "G2_share", "H1_bottom", "R1_low_share",
        "M1_neither_gain", "KPa_intuitive", "TK_trap", "KPc_ratio", "G1R_map")
HELD_OUT = ("KPa_intuitive", "TK_trap")
OLD_FILES = {("c2", "ref"): "r7psi0-ca0.30-bi0.40", ("c2", "gca2"): "c2abl-coup0"}
OLD_INT = {"ref": "as_is", "x0": "common_cause_only"}
# key target per switch (prior-calib-ablation.json): (isolated arm, confounded arm, stack, key, second key)
SWITCHES = {
    "growth_coupling": ("gc", "gca2", "c2", "P2_achievement", None),
    "anchor_encoding": ("ae", "gca2", "c2", "P2_achievement", None),
    "goals": ("goals_iso", "goals_conf", "harn", "G2_share", "H1_bottom"),
    "belonging": ("bel_iso", "bel_conf", "harn", "effort_mean", "R1_low_share"),
    "teacher_refute": ("ref_iso", "ref_conf", "harn", "M1_neither_gain", "KPa_intuitive"),
    "forgetting": ("forg_iso", "forg_conf", "harn", "P13_summer_loss", "P13r_loss_over_gain_theta"),
}
BASE_ARM = {"c2": "ref", "harn": "base"}


def patt(stack, arm, seed, outdir):
    assert seed in SEEDS and arm in ARMS[stack]
    ov = ",".join(filter(None, (STACKS[stack], ARMS[stack][arm])))
    os.environ["OVERRIDE"] = ov
    os.environ["TAG"] = f"ablsw-{stack}-{arm}"
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    import numpy as np
    import world as W
    main_w, acc = [], [0.0, 0]
    _build, _effort = W.build, W.effort

    def build(seed=0):
        w = _build(seed)
        if not main_w:
            main_w.append(w)
        return w

    def effort(w, idx, d):
        tau = _effort(w, idx, d)
        if main_w and w is main_w[0] and len(idx) == W.N_LEARNERS:
            acc[0] += float(np.sum(tau))
            acc[1] += len(idx)
        return tau
    W.build, W.effort = build, effort
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = WM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    if (stack, arm) in OLD_FILES and seed == 0:  # identity against the old file: every stat, compared here, never stored
        old = WM / "out" / f"patterns-v7k-ee-{OLD_FILES[(stack, arm)]}-seed{seed}.json"
        ident = None
        if old.exists():  # NaN-safe: each common key compared as JSON text; key names only are stored, never values
            o = json.loads(old.read_text())["stats"]
            common = sorted(set(o) & set(stats))
            diff = [k for k in common if json.dumps(o[k], sort_keys=True) != json.dumps(stats[k], sort_keys=True)]
            ident = {"common_keys": len(common), "equal": len(common) - len(diff), "differing_keys": diff,
                     "only_in_old": sorted(set(o) - set(stats)), "only_in_new": sorted(set(stats) - set(o))}
    else:
        ident = None
    f.unlink()
    keep = {k: float(stats[k]) for k in KEEP if k in stats and isinstance(stats[k], (int, float))}
    import target_registry as TR  # held-out keys: kept in the local run file only; the report gives them as z
    held = sorted(k for k, e in TR.entries(TR.load()).items() if e.get("role") == "held-out")
    keep["held_out_local"] = {k: float(stats[k]) for k in held if isinstance(stats.get(k), (int, float))}
    keep["effort_mean"] = acc[0] / acc[1] if acc[1] else float("nan")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"patt-{stack}-{arm}-s{seed}.json").write_text(json.dumps(
        {"stack": stack, "arm": arm, "seed": seed, "override": ov, "identical_to_old_file_all_stats": ident,
         **keep}, indent=1) + "\n")


def inter(arm, seed, outdir):
    assert arm in INT_ARMS and seed in (0, 1)
    os.environ["OVERRIDE"] = INT_ARMS[arm]
    sys.path.insert(0, str(WM))
    sys.path.insert(0, str(WM / "traces"))
    os.chdir(WM)
    import world as W
    import intervention_response as IR
    IR.HERE = outdir
    (outdir / "traces").mkdir(parents=True, exist_ok=True)
    IR.build = lambda a, s: W.build(s)
    sys.argv = ["intervention_response.py", arm, str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        IR.main()


def jobs():
    order = [("c2", a, s) for a in ("ref", "gca2") for s in (0,)]
    order += [("int", a, s) for a in INT_ARMS for s in (0, 1)]
    order += [("c2", a, s) for a in ("gc", "ae") for s in SEEDS]
    order += [("c2", "ref", s) for s in SEEDS[1:]]
    order += [("harn", a, s) for s in SEEDS for a in ARMS["harn"]]
    return order


def done(job, outdir):
    st, a, s = job
    if st == "int":
        return (outdir / "traces" / f"intervention_{a}_seed{s}.json").exists()
    return (outdir / f"patt-{st}-{a}-s{s}.json").exists()


def queue(outdir):
    import shutil
    for job in jobs():
        if done(job, outdir):
            continue
        while True:  # brief: 4.5 GB free before each job
            free = int(open("/proc/meminfo").read().split("MemAvailable:")[1].split()[0]) / 2 ** 20
            if free >= 4.5:
                break
            subprocess.run(["sleep", "60"])
        print(f"df / free {shutil.disk_usage('/').free / 2 ** 30:.2f} GB; mem {free:.1f} GB; job {job}", flush=True)
        st, a, s = job
        cmd = (["nice", "-n", "19", sys.executable, __file__] +
               (["int", a, str(s)] if st == "int" else ["patt", st, a, str(s)]) + [str(outdir)])
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            print("FAILED", job, r.stderr[-800:], flush=True)


def report(outdir):
    import numpy as np
    P = {}
    for f in outdir.glob("patt-*.json"):
        d = json.loads(f.read_text())
        P[(d["stack"], d["arm"], d["seed"])] = d
    res = {"date": "2026-11-11", "script": "traces/ablation_switches_rederive.py", "prior": "out/ledger/prior-calib-ablation.json",
           "tests": "traces/ablation_switch_tests.py (log beside the patch)", "seeds": list(SEEDS),
           "identity_with_old_files_seed0": {f"{st}-{a}": P[(st, a, 0)]["identical_to_old_file_all_stats"]
                                             for (st, a) in OLD_FILES if (st, a, 0) in P}}

    def vals(st, a, k):
        return np.array([P[(st, a, s)][k] for s in SEEDS if (st, a, s) in P and k in P[(st, a, s)]], float)

    def paired(st, a, b, k):
        ss = [s for s in SEEDS if (st, a, s) in P and (st, b, s) in P and k in P[(st, a, s)] and k in P[(st, b, s)]]
        return np.array([P[(st, a, s)][k] - P[(st, b, s)][k] for s in ss], float), ss

    def ci(d):
        from math import sqrt
        n = len(d)
        if n < 2:
            return None
        tq = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776}[n]
        h = tq * d.std(ddof=1) / sqrt(n)
        return [float(d.mean() - h), float(d.mean() + h)]

    sw = {}
    for name, (iso, conf, st, key, key2) in SWITCHES.items():
        base = BASE_ARM[st]
        out = {"isolated_arm": iso, "confounded_arm": conf, "stack": st}
        for kk in filter(None, (key, key2)):
            sd_b = float(vals(st, base, kk).std(ddof=1)) if len(vals(st, base, kk)) > 1 else float("nan")
            di, si = paired(st, iso, base, kk)
            dc, sc = paired(st, conf, base, kk)
            dd, sdd = paired(st, iso, conf, kk)
            row = {"seeds": si, "base_sd": sd_b,
                   "isolated_minus_base": {"mean": float(di.mean()) if len(di) else None, "ci95": ci(di),
                                           "z": float(di.mean() / sd_b) if len(di) and sd_b > 0 else None},
                   "confounded_minus_base": {"mean": float(dc.mean()) if len(dc) else None, "ci95": ci(dc),
                                             "z": float(dc.mean() / sd_b) if len(dc) and sd_b > 0 else None},
                   "isolated_minus_confounded": {"mean": float(dd.mean()) if len(dd) else None, "ci95": ci(dd)}}
            if len(di) and len(dc):
                row["isolated_moves_less"] = bool(abs(di.mean()) < abs(dc.mean()))
            if kk in HELD_OUT:  # held-out: base-SD units only, no model value
                for part in ("isolated_minus_base", "confounded_minus_base", "isolated_minus_confounded"):
                    m, c = row[part]["mean"], row[part]["ci95"]
                    row[part] = {"z": (m / sd_b) if m is not None and sd_b > 0 else None,
                                 "ci95_z": [c[0] / sd_b, c[1] / sd_b] if c and sd_b > 0 else None}
                row.pop("base_sd")
                row["held_out"] = "reported in base SDs only"
            out[kk] = row
        sw[name] = out
    res["switches"] = sw
    # held-out keys moved (|z| >= 3, z = paired mean / base SD over seeds 0-4) by each harness arm; names and z only
    import math
    hk = sorted(set.intersection(*[set(P[("harn", "base", s)]["held_out_local"]) for s in SEEDS if ("harn", "base", s) in P])
                if any(("harn", "base", s) in P for s in SEEDS) else set())
    zt = {}
    for a in ARMS["harn"]:
        if a == "base":
            continue
        zt[a] = {}
        for k in hk:
            b = np.array([P[("harn", "base", s)]["held_out_local"][k] for s in SEEDS if ("harn", "base", s) in P])
            d = [P[("harn", a, s)]["held_out_local"].get(k, math.nan) - P[("harn", "base", s)]["held_out_local"][k]
                 for s in SEEDS if ("harn", a, s) in P and ("harn", "base", s) in P]
            sd = b.std(ddof=1) if len(b) > 1 else math.nan
            if d and sd > 0 and all(math.isfinite(x) for x in d):
                zt[a][k] = round(float(np.mean(d) / sd), 2)
    res["held_out_z"] = {"note": "z = paired mean (arm - base, seeds 0-4) / base SD (seeds 0-4, ddof 1); |z| >= 3 moved. "
                                 "discrimination_v2 used a 10-seed base SD on the branch's world.py; this is the same "
                                 "statistic on the current code with a 5-seed SD, so it is noisier",
                         "moved": {a: sorted(k for k, z in v.items() if abs(z) >= 3) for a, v in zt.items()},
                         "z": zt}
    # common-cause evidence (mechanisms.yaml coupling): P2_achievement on the c2 stack, persistence on the intervention
    p2 = {a: vals("c2", a, "P2_achievement").tolist() for a in ARMS["c2"]}
    d_gc, _ = paired("c2", "ref", "gc", "P2_achievement")
    d_x0, _ = paired("c2", "ref", "gca2", "P2_achievement")
    iv = {}
    for a in ("gc", "ae"):
        runs = [json.loads((outdir / "traces" / f"intervention_{a}_seed{s}.json").read_text()) for s in (0, 1)
                if (outdir / "traces" / f"intervention_{a}_seed{s}.json").exists()]
        iv[a] = [r["persistence_boosted"]["359"] for r in runs]
    for a, t in OLD_INT.items():
        iv[a] = [json.loads((WM / "traces" / f"intervention_{t}_seed{s}.json").read_text())["persistence_boosted"]["359"]
                 for s in (0, 1)]
    res["common_cause"] = {
        "P2_achievement_c2_stack": {"per_arm_seeds0to4": p2,
                                    "seed0": {a: (p2[a][0] if p2[a] else None) for a in p2},
                                    "reference_minus_growth_coupling_off": {"mean": float(d_gc.mean()) if len(d_gc) else None,
                                                                            "ci95": ci(d_gc)},
                                    "reference_minus_C_COUPLING_0_confounded": {"mean": float(d_x0.mean()) if len(d_x0) else None,
                                                                                 "ci95": ci(d_x0)},
                                    "old_reading": "seed 0 .851 -> .833 (C_COUPLING 0.0, confounded)"},
        "boost_kept_day359_base_stack_seeds0to1": {"per_arm": iv,
                                                    "mean": {a: float(np.mean(v)) for a, v in iv.items() if v},
                                                    "old_reading": ".53 (C_COUPLING 0.0, confounded) vs .46 as is",
                                                    "note": "ref and x0 are the stored files of as_is and common_cause_only, "
                                                            "reproduced bit for bit on 10 Nov (out/coupling-items/RESULT.json)"}}
    (outdir / "common-cause.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({k: res[k] for k in ("identity_with_old_files_seed0", "common_cause")}, indent=1, default=float))


if __name__ == "__main__":
    m = sys.argv[1]
    if m == "patt":
        patt(sys.argv[2], sys.argv[3], int(sys.argv[4]), Path(sys.argv[5]).resolve())
    elif m == "int":
        inter(sys.argv[2], int(sys.argv[3]), Path(sys.argv[4]).resolve())
    elif m == "queue":
        queue(Path(sys.argv[2]).resolve())
    else:
        report(Path(sys.argv[2]).resolve())
