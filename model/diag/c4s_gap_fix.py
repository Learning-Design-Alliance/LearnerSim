"""
The option-share gap (C4S_gap): candidate fixes, tested as rivals. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This docstring
is the pre-registration: the file is committed alone, after diag/c4s_gap_diagnosis.py's read and before any run of
this file; an amendment is a separate commit made before the result it affects is read.

WHAT THE DIAGNOSIS FOUND (diag/out/c4s-gap/report.md; release base + R5 + H, N 1500, spent seeds 0-3): C4S_gap +.129
(SE .010), out of its band (>= .15); C4S_bottom +.503 above [.15, .41]; C4S_top +.632 in band. Without R5 the gap is
+.309 and the bottom +.316, both in band. R5 lowers the gap by .180 (paired SE .005), all through the bottom third:
there its wrong trap MC answers are guesses .303 of the time with R5 against .577 without, so more of them are
effortful answers on the misconception option (fragment .429 against .286). The fragment fires as often in the bottom
third as in the top (.429, .424): the gap comes from option elimination (+.223) less the guesses' credit (-.087).

THE RIVALS (each a family of cells on the release base + R5 + H, the configuration every V1 target is read on):
  BASE  the current model (MISVAR 0, RG_K 4).
  MV    misconception variety by attainment (world.py MISVAR 1, c4m r2): three misconceptions per component, which
        one answers set per learner by mis_which, the persistent one more often as the learner's level rises
        (lure_pick(frac)), so low attainers' misconception answers spread over the wrong options. Log-only: nothing new
        is drawn and every trajectory is unchanged, so only statistics that read the logged option can move (the C4S
        keys and EE1). One cell.
  RG    more rapid guessing at low expectancy: RG_K (the slope of the rapid-guess logit on 0.4 - expectancy, v7h,
        judgement) 6 and 8 in place of 4. Cells RG6, RG8.
READOUTS: patterns.main in full (N 1500, seeds 0-3) and, for BASE, RG6 and RG8, clone_lab.readout_targets (the 33 tuned
C2 rows, N 1500, seeds 0-3; MV is log-only, so its target rows are the base's: checked at seed 0 by digest, floor F1).
Only targets with role tuned or diagnostic are kept from either readout (held-out rows are dropped in the job, before
anything is written).

THE FLOOR ("C4S FIX: FLOOR FAIL: NOT READ (<checks>)"):
  F0 rival_score.selftest passes.
  F1 MV IS LOG-ONLY: MV's targets record at seed 0 equals BASE's by digest, and every patterns.main statistic kept
     outside C4S_* and EE1_* is identical between MV and BASE on every seed.
  F2 BASE REPRODUCES THE DIAGNOSIS: BASE's C4S_bottom, C4S_top and C4S_gap equal the diagnosis's P records exactly on
     each seed (same code, same configuration).
  F3 THE RG CELLS TAKE: RG8's bottom-third guess share (rapid_n is not read; the share is computed as the diagnosis's
     g) is above BASE's on every seed.

THE READ.
  SCORE (rival_score.score, n_boot 2000, seed 4100): families BASE [BASE], MV [MV], RG [RG6, RG8], equal priors.
  Targets: C4S_bottom [.15, .41] and C4S_top [.45, .77] as bands read as +-2 sigma (C4S_gap, one-sided, is their
  difference and is read beside), and every other kept target with two finite band edges that MOVES (some cell's
  4-seed mean differs from BASE's by at least 3 paired SE), as a band read as +-2 sigma. A moving target with an
  infinite edge is checked for its band verdict only.
  PASS for a cell: C4S_gap's 4-seed mean - 2 SE >= .15 and C4S_bottom's mean inside [.15, .41]; and NO OTHER TARGET
  OUT: no kept banded target whose 4-seed mean is inside its band at BASE lies outside it at the cell.
VERDICT STRINGS:
  "C4S FIX: <F> MOST PROBABLE (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR | LEADING, NOT CLEAR>; BEST CELL <c>; RIVALS:
   <F p [lo, hi]>, ..."
  per cell: "C4S FIX <c>: C4S_gap <m> (SE <s>), C4S_bottom <m>, C4S_top <m>: <PASSES | FAILS (<reasons>)>; MOVES:
   <targets (sign, band verdict at BASE -> cell)>"
  "C4S FIX: ADOPTABLE: <c>" only when the most probable family's best cell PASSES and that family is CLEAR; else
  "C4S FIX: NO FIX ADOPTED (<reason>); DISCLOSE".
  CAVEAT: development evidence on spent seeds; four seeds; the target is internal, a fit band at most.

AMENDMENT 1 (24 Nov 2026; committed alone, after the floor and before any score or cell line was read). The registered
floor failed: "C4S FIX: FLOOR FAIL: NOT READ (F3 s1, F3 s2, F3 s3)". RG8's bottom-third guess share is not above
BASE's (per seed .2885 / .2836, .3022 / .3049, .2950 / .3008, .3097 / .3234; RG6 likewise): the rapid-guess slope does
not reach the bottom third's guesses, which come from the low-effort floor, not from rapid guessing. So the RG family
does not express the mechanism it stands for, and is reported "C4S FIX: RG NOT EXPRESSIBLE (RG_K MOVES NO BOTTOM-THIRD
GUESSING)", not scored. The read proceeds on the families BASE and MV with every other rule, check and string
unchanged; F3 is reported beside and does not gate. The registered verdict above is reported with the result.

    python3 diag/c4s_gap_fix.py run [--jobs 3]
    python3 diag/c4s_gap_fix.py report
"""
from __future__ import annotations

import argparse
import hashlib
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
CELLS = {"BASE": {}, "MV": {"MISVAR": 1}, "RG6": {"RG_K": 6.0}, "RG8": {"RG_K": 8.0}}
FAMILIES = {"BASE": ["BASE"], "MV": ["MV"]}  # Amendment 1: RG not expressible, not scored (was "RG": ["RG6", "RG8"])
AMENDMENT_1 = True
SEEDS = [0, 1, 2, 3]
TGT_CELLS = ["BASE", "RG6", "RG8"]
OUT = HERE / "out" / "c4s-gap-fix"
SCR = Path(os.environ.get("C4S_FIX_SCRATCH", "/tmp/lsim-agent-c4sfix"))
DIAG = Path(os.environ.get("C4S_SCRATCH", "/tmp/lsim-agent-c4s/run"))


def kept_keys():
    import targets_files as TF
    return {e["key"] for e in TF.load()["entries"] if e.get("role") in ("tuned", "diagnostic")}


def jobs():
    return [(c, "P", s) for c in CELLS for s in SEEDS] + [(c, "T", s) for c in TGT_CELLS for s in SEEDS] + [("MV", "T", 0)]


def _bottom_guess(lg, w, P, W):
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"] & w.item_trap[lg["item"].astype(int)]
    mc = w.item_mc[lg["item"][m].astype(int)]
    loo = P.c4_loo_thirds(lg, m)
    return float(lg["guess"][m][mc & (loo == 0)].astype(bool).mean())


def _job():
    cname, kind, seed = os.environ["C4S_FIX_JOB"].split(",")
    seed, cell = int(seed), CELLS[cname]
    os.chdir(MODEL)
    keep = kept_keys()
    rec = {"cell": cname, "kind": kind, "seed": seed, "set": cell}
    if kind == "P":
        os.environ["OVERRIDE"] = ",".join([R5, H] + [f"{k}={v}" for k, v in cell.items()])
        import world as W
        import patterns as P
        RB.assert_module(W)
        for k, v in cell.items():
            assert getattr(W, k) == v, k
        orig = P.v7d_end

        def wrapped(lg, w):
            out = orig(lg, w)
            rec["bottom_guess"] = _bottom_guess(lg, w, P, W)
            return out
        P.v7d_end = wrapped
        sys.argv = ["patterns.py", "--seed", str(seed)]
        P.main()
        pf = MODEL / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
        res = json.loads(pf.read_text())
        pf.unlink()
        st = res["stats"]
        rec["stats"] = {k: v for k, v in st.items() if (k in keep or k.startswith("C4S_") or k.startswith("EE1_"))
                        and not isinstance(v, (list, dict))}
        h = hashlib.sha256(json.dumps({k: v for k, v in rec["stats"].items()
                                       if not (k.startswith("C4S_") or k.startswith("EE1_"))}, sort_keys=True,
                                      default=float).encode())
        rec["digest_non_option"] = h.hexdigest()[:16]
    else:
        import clone_lab as CL
        os.environ["EMU_SCRATCH"] = str(SCR / "emu")
        (SCR / "emu").mkdir(parents=True, exist_ok=True)
        r = CL.readout_targets(MODEL, {"set": dict(cell)}, seed, {"n": 1500})
        rec["stats"] = {k: v for k, v in r["stats"].items() if k in keep}
        rec["digest"] = r["digest"]
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cname}-{kind}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def job(cname, kind, seed):
    f = SCR / f"{cname}-{kind}-s{seed}.json"
    if not f.exists():
        env = dict(os.environ, OMP_NUM_THREADS="1", C4S_FIX_JOB=f"{cname},{kind},{seed}",
                   TAG=f"c4sfix-{cname}-{kind}-s{seed}")
        p = subprocess.run(["nice", "-n", "10", sys.executable, __file__, "_job"], cwd=MODEL, env=env,
                           capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f"{cname} {kind} {seed}: {p.stderr[-3000:]}")
    return cname, kind, seed


def report():
    import rival_score as RS
    import targets as TG
    R = {j: json.loads((SCR / f"{j[0]}-{j[1]}-s{j[2]}.json").read_text()) for j in jobs()}
    se = lambda xs: float(np.std(xs, ddof=1) / math.sqrt(len(xs)))
    bad = []
    if not RS.selftest()["pass"]:
        bad.append("F0")
    if R[("MV", "T", 0)]["digest"] != R[("BASE", "T", 0)]["digest"]:
        bad.append("F1 targets digest")
    for s in SEEDS:
        if R[("MV", "P", s)]["digest_non_option"] != R[("BASE", "P", s)]["digest_non_option"]:
            bad.append(f"F1 patterns s{s}")
        d = json.loads((DIAG / f"P-s{s}.json").read_text())["v7d"]
        for k in ("C4S_bottom", "C4S_top", "C4S_gap"):
            if R[("BASE", "P", s)]["stats"][k] != d[k]:
                bad.append(f"F2 s{s} {k}")
        if not R[("RG8", "P", s)]["bottom_guess"] > R[("BASE", "P", s)]["bottom_guess"]:
            bad.append(f"F3 s{s}")
    lines, res = [], {"floor": bad}
    if AMENDMENT_1:
        f3 = [b for b in bad if b.startswith("F3")]
        if f3:
            lines.append(f"C4S FIX (REGISTERED, BEFORE AMENDMENT 1): FLOOR FAIL: NOT READ ({', '.join(bad)})")
            lines.append("C4S FIX: RG NOT EXPRESSIBLE (RG_K MOVES NO BOTTOM-THIRD GUESSING)")
        res["floor_registered"] = list(bad)
        bad = [b for b in bad if not b.startswith("F3")]
        res["floor"] = bad
    if bad:
        lines.append(f"C4S FIX: FLOOR FAIL: NOT READ ({', '.join(bad)})")
    else:
        lines.append("C4S FIX: FLOOR PASS (F0-F2; F3 beside, Amendment 1)" if AMENDMENT_1 else "C4S FIX: FLOOR PASS (F0-F3)")
        bands = TG.bands()

        def vals(c, k):
            src = "P" if k in R[(c, "P", 0)]["stats"] else "T"
            if src == "T" and c == "MV":
                c = "BASE"  # log-only (F1)
            return [R[(c, src, s)]["stats"].get(k) for s in SEEDS]
        keys = sorted((set(R[("BASE", "P", 0)]["stats"]) | set(R[("BASE", "T", 0)]["stats"])) & set(bands))
        moves = {}
        for k in keys:
            b = vals("BASE", k)
            if any(x is None for x in b):
                continue
            for c in [c for fam in FAMILIES.values() for c in fam]:
                if c == "BASE":
                    continue
                e = vals(c, k)
                if any(x is None for x in e):
                    continue
                d = np.array(e, float) - np.array(b, float)
                if np.any(d != 0) and (se(d) == 0 or abs(d.mean()) >= 3 * se(d)):
                    moves.setdefault(c, []).append(k)
        inside = lambda x, bd: bd[0] <= x <= bd[1]
        T = {"C4S_bottom": RS.band_target(0.15, 0.41), "C4S_top": RS.band_target(0.45, 0.77)}
        for k in sorted({k for v in moves.values() for k in v} - {"C4S_bottom", "C4S_top", "C4S_gap"}):
            bd = bands[k]
            if np.isfinite(bd[0]) and np.isfinite(bd[1]):
                T[k] = RS.band_target(bd[0], bd[1])
        values = {c: {t: vals(c, t) for t in T} for fam in FAMILIES.values() for c in fam}
        sc = RS.score(FAMILIES, values, T, n_boot=2000, seed=4100)
        res["score"], res["moves"] = sc, moves
        f = sc["families"]
        top = sc["top"]
        riv = ", ".join(f"{g} {f[g]['posterior']:.3f} [{f[g]['boot_2.5']:.3f}, {f[g]['boot_97.5']:.3f}]"
                        for g in sc["order"] if g != top)
        lines.append(f"C4S FIX: {top} MOST PROBABLE (p {f[top]['posterior']:.3f} [{f[top]['boot_2.5']:.3f}, "
                     f"{f[top]['boot_97.5']:.3f}], P(top) {f[top]['p_top']:.2f}); "
                     f"{'CLEAR' if sc['clear'] else 'LEADING, NOT CLEAR'}; BEST CELL {f[top]['best_cell']}; RIVALS: {riv}")
        passes = {}
        for c in [c for fam in FAMILIES.values() for c in fam]:
            g, b, t = vals(c, "C4S_gap"), vals(c, "C4S_bottom"), vals(c, "C4S_top")
            why = []
            if not np.mean(g) - 2 * se(g) >= 0.15:
                why.append("C4S_gap below .15 + 2 SE")
            if not inside(np.mean(b), (0.15, 0.41)):
                why.append("C4S_bottom out of band")
            mv = []
            for k in moves.get(c, []):
                bd = bands[k]
                mb, mc_ = float(np.mean(vals("BASE", k))), float(np.mean(vals(c, k)))
                vb, vc = "IN" if inside(mb, bd) else "OUT", "IN" if inside(mc_, bd) else "OUT"
                mv.append(f"{k} ({'+' if mc_ > mb else '-'}, {vb} -> {vc})")
                if vb == "IN" and vc == "OUT" and not k.startswith("C4S"):
                    why.append(f"{k} pushed out")
            passes[c] = not why
            res[f"cell:{c}"] = {"gap": [float(np.mean(g)), se(g)], "bottom": float(np.mean(b)), "top": float(np.mean(t)),
                                "why": why, "moves": mv}
            lines.append(f"C4S FIX {c}: C4S_gap {np.mean(g):+.3f} (SE {se(g):.3f}), C4S_bottom {np.mean(b):+.3f}, "
                         f"C4S_top {np.mean(t):+.3f}: {'PASSES' if not why else 'FAILS (' + '; '.join(why) + ')'}; "
                         f"MOVES: {', '.join(mv) if mv else 'none'}")
        best = f[top]["best_cell"]
        if sc["clear"] and passes[best] and best != "BASE":
            lines.append(f"C4S FIX: ADOPTABLE: {best}")
        else:
            reason = ("the most probable is the current model" if best == "BASE" else
                      f"{best} does not pass" if not passes[best] else "the most probable family is not clear")
            lines.append(f"C4S FIX: NO FIX ADOPTED ({reason}); DISCLOSE")
    lines.append("CAVEAT: development evidence on spent seeds; four seeds; the target is internal, a fit band at most.")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    (OUT / "report.md").write_text("\n".join(lines) + "\n")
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
        with ProcessPoolExecutor(a.jobs) as ex:
            for r in ex.map(job, *zip(*jobs())):
                print(*r, "done", flush=True)
    else:
        report()
