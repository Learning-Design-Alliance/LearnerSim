"""
The option-share gap by attainment (C4S_gap): why the release base reads it below its band. DEVELOPMENT EVIDENCE ON
SPENT SEEDS. This docstring is the pre-registration: the file is committed alone, before any run of it; an amendment is
a separate commit made before the result it affects is read, and the registered verdicts are reported beside it.

THE TARGET (targets.yaml, C4S_gap; C4S_bottom and C4S_top beside). C4S is Eedi's systematic share of wrong answers on
diagnostic multiple-choice items, S = 1 - 3 x the least-chosen wrong option's share, which equals (3m - 1)/2 when the two
options other than the misconception's share the rest evenly (m: the misconception option's share of wrong answers).
Bands: C4S_gap (top third minus bottom third) >= .15 (half the published gap of .31; holdout gap .310, published .315;
judgement, internal source, provisional, role diagnostic); C4S_bottom [.15, .41]; C4S_top [.45, .77] (the spanned holdout
bracket around Eedi's published 30% and 61%; reviews/2026-11-01-c4-bands-review.md). Statistic: patterns.v7d_end. Under
patterns.HARNESS_1101 (the review's harness, which every V1 target reading carries through emulator_v2.H) the thirds are
Eedi M4's (deciles 1-3 / 4-7 / 8-10 of leave-one-out accuracy in the error's domain, year 2) and a wrong guess counts
1/3 to the misconception option; with it off the thirds are by mean latent level and a guess counts 0.

WHAT IS RECORDED (priors, before this file): V1-TRIAGE row 94 and the release disclosures give C4S_gap .094 (C4S_bottom
.517, C4S_top .612; config C2 = emulator_v2.R5 + emulator_v2.H, N 1500, spent seeds 0-3, read 20 Nov on the base of that
day, row 251). The fast tier (the release base with neither R5 nor H, N 500, 16 spent seeds; checks/fast-targets-sd.json)
reads C4S_gap .305 (SD .045), C4S_bottom .173, C4S_top .478: in band. So whether the miss is the model's, the
configuration's (R5: V8E2, V8E4, VALUE_UNITS, V8E5, V8F and their constants) or the harness's is not established.

THE RUNS (patterns.main in full, N 1500, OMP_NUM_THREADS 1; world.py's defaults are the release base, asserted with
release_base.assert_module in every job; v7d_end is wrapped to record the decomposition below from the same log and
world, reading only, so no draw and no state changes):
  P    the primary reading: release base + R5 + H (C2 on the release base, as clone_lab.Readout.targets reads every V1
       target), spent seeds 0, 1, 2, 3.
  PH   release base + H (no R5), seeds 0-3.
  N0   release base alone (the fast tier's configuration), seed 0.     NR  release base + R5, seed 0.
  E0   P with USE_ELIM 0 (option elimination off), seed 0 (floor F2 only).
THE DECOMPOSITION (per record; mask m and multiple-choice filter exactly as v7d_end's C4S): for each of four harness
variants (thirds: "lvl" mean latent level, or "loo" Eedi M4's; guess credit 0 or 1/3) and each third (bottom, top):
n answers, f_fire = share of wrong trap MC answers that are the fragment's own readout (miserr & ~miserr_elim), f_elim =
share that option elimination put on the lure (miserr_elim), g = share guessed, and S = 1.5 (f_fire + f_elim + c g) - .5
(c the credit). The gap's terms are 1.5 x (top - bottom) of f_fire, f_elim and c g. Variant loo/credit is the registered
C4S; lvl/0 is C4S_*_h0 under H and C4S_* with H off.

THE FLOOR (nothing is read unless all pass; "C4S DIAGNOSIS: FLOOR FAIL: NOT READ (<checks>)"):
  F0 IDENTITY. In every record each variant's S equals 1.5 (f_fire + f_elim + c g) - .5 to 1e-12; loo/credit equals
     the run's C4S_bottom, C4S_top, C4S_gap and lvl/0 its C4S_*_h0 (records with H) to 1e-12.
  F1 HARNESS IS READ-ONLY. N0's C4S_bottom/top/gap equal PH seed 0's C4S_*_h0 exactly, and NR's equal P seed 0's
     C4S_*_h0 exactly (H does not move the trajectory).
  F2 PLANTS. (a) A log plant on P seed 0: a fixed quarter (stream [0, 9401]) of the bottom third's wrong trap MC answers
     that are neither miserr nor guess relabelled miserr; v7d_end re-run on the planted log must move C4S_bottom by
     exactly 1.5 x the planted share (to 1e-9), C4S_gap by its negative, and the decomposition must put the whole move in
     f_fire. The same in the top third (gap moves +). (b) A world plant: E0 reads f_elim = 0 in every third and variant,
     and P seed 0 reads f_elim > 0 in both thirds.
THE READ AND THE VERDICT STRINGS (fixed here). Mean over seeds, SE = SD / sqrt(4); paired differences by seed.
  A1 "C4S DIAGNOSIS A1: ON THE RELEASE BASE (C2) C4S_gap <m> (SE <s>; per seed ...): OUT OF BAND | IN BAND | AT THE
     EDGE" (OUT: m + 2 SE < .15; IN: m - 2 SE >= .15; else AT THE EDGE), and the same line for C4S_bottom and C4S_top
     against their bands ("ABOVE"/"BELOW" for out), and for PH ("RELEASE BASE + H"). N0 and NR beside (one seed).
  A2 per factor, paired by seed: R5 = P - PH (registered variant); THIRDS = loo/credit - lvl/credit; CREDIT = loo/credit
     - loo/0 (both within P's runs): "C4S DIAGNOSIS A2: <factor> MOVES C4S_gap <d> (paired SE <s>): LOWERS IT | RAISES
     IT | NO EFFECT AT 3 SE" (|d| > 3 SE), with C4S_bottom's and C4S_top's moves beside.
  A3 on P, the gap's terms with SE: "C4S DIAGNOSIS A3: GAP <g> = FRAGMENT <a> + ELIMINATION <b> + GUESS <c>"; and each
     third's composition (f_fire, f_elim, g, S).
  CAUSE (by rule). If A1 is IN BAND: "C4S DIAGNOSIS: THE RELEASE BASE READS IN BAND; THE RECORDED .094 IS NOT
     REPRODUCED (<configuration>)". Otherwise the side: BOTTOM if C4S_bottom is ABOVE its band, TOP if C4S_top is BELOW
     its band, BOTH or NEITHER; and the factors of A2 that LOWER the gap: "C4S DIAGNOSIS CAUSE: <BOTTOM TOO SYSTEMATIC |
     TOP NOT SYSTEMATIC ENOUGH | BOTH | NEITHER THIRD OUT OF BAND>; LOWERED BY <factors | NO FACTOR>; THE GAP'S
     LARGEST NEGATIVE OR SMALLEST TERM <term>". A factor in the harness (THIRDS, CREDIT) is the registered measurement,
     not a model setting, and is reported as the instrument's part of the gap, never as something to fix.
  CAVEAT on every result: development evidence on spent seeds; the target is internal (the programme's own analysis of
  Eedi, licensed, not published), so it is a fit band at most; four seeds.
A fix, if one is to be tested, is registered separately (an amendment or a new script) after this read.

COMPUTE: 11 runs of patterns.main at N 1500 (timed on this container before this commit, run of the release base, seed
0: see the commit's message), 4 workers, launched detached with a tracked watcher; records under
$C4S_SCRATCH (default /tmp/c4s-gap), one JSON per job, resumable; aggregates to diag/out/c4s-gap/. C4S_SMOKE_N
(e.g. N_LEARNERS=100) is a code test only, never read: it was run before this commit, into a scratch folder, to check
that the jobs and the report run end to end.

    python3 diag/c4s_gap_diagnosis.py run [--jobs 4]
    python3 diag/c4s_gap_diagnosis.py report
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
sys.path[:0] = [str(MODEL), str(MODEL / "emulator")]
import release_base as RB  # noqa: E402

R5 = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30"  # emulator_v2.R5
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"  # emulator_v2.H
# R5's settings before D0027 put it in the release base: PH and N0 read the base without R5, as they did when run.
R5_OFF = "V8E2=0,V8E4=0,VALUE_UNITS=0,V8E5=0,V8F=0,V8F_BV=0.05,V8F_BI=0.15,V8E2_PSI=0.30,V8F_CA=0.25"
CONFIGS = {"P": [R5, H], "PH": [R5_OFF, H], "N0": [R5_OFF], "NR": [R5], "E0": [R5, H, "USE_ELIM=0"]}
JOBS = [("P", s) for s in range(4)] + [("PH", s) for s in range(4)] + [("N0", 0), ("NR", 0), ("E0", 0)]
BANDS = {"C4S_gap": (0.15, np.inf), "C4S_bottom": (0.15, 0.41), "C4S_top": (0.45, 0.77)}
OUT = HERE / "out" / "c4s-gap"
SCR = Path(os.environ.get("C4S_SCRATCH", "/tmp/c4s-gap"))


def decompose(lg, w, P, W):
    """The registered C4S mask, then the four harness variants' terms per third."""
    m = np.isin(lg["comp"], w.mis_comps) & (lg["day"] >= W.SUMMER_AT) & ~lg["correct"] & w.item_trap[lg["item"].astype(int)]
    i = lg["learner"][m].astype(int)
    mc = w.item_mc[lg["item"][m].astype(int)]
    mis, elim, guess = lg["miserr"][m], lg["miserr_elim"][m], lg["guess"][m].astype(bool)
    level = w.theta[:, :W.PER_DOMAIN * len(W.TAUGHT)].mean(1)
    lo, hi = np.quantile(level, [1 / 3, 2 / 3])
    lvl = np.select([level[i] <= lo, level[i] >= hi], [0, 2], 1)
    loo = P.c4_loo_thirds(lg, m)
    out = {}
    for tn, third in (("lvl", lvl), ("loo", loo)):
        for cn, c in (("0", 0.0), ("credit", 1 / 3)):
            v = {}
            for t, name in ((0, "bottom"), (2, "top")):
                sel = mc & (third == t)
                ff = float((mis & ~elim)[sel].mean())
                fe = float(elim[sel].mean())
                g = float(guess[sel].mean())
                s_direct = (3 * float((mis + c * guess)[sel].mean()) - 1) / 2
                v[name] = {"n": int(sel.sum()), "f_fire": ff, "f_elim": fe, "g": g, "S": s_direct,
                           "S_terms": 1.5 * (ff + fe + c * g) - 0.5}
            v["gap"] = v["top"]["S"] - v["bottom"]["S"]
            v["terms"] = {"fragment": 1.5 * (v["top"]["f_fire"] - v["bottom"]["f_fire"]),
                          "elimination": 1.5 * (v["top"]["f_elim"] - v["bottom"]["f_elim"]),
                          "guess": 1.5 * c * (v["top"]["g"] - v["bottom"]["g"])}
            out[f"{tn}/{cn}"] = v
    return out, m, loo


def plant(lg, w, P, W, m, loo, side, rng):
    """F2(a): relabel a quarter of one third's wrong trap MC answers that are neither miserr nor guess as miserr."""
    idx = np.flatnonzero(m)
    mc = w.item_mc[lg["item"][m].astype(int)]
    t = 0 if side == "bottom" else 2
    cand = mc & (loo == t) & ~lg["miserr"][m] & ~lg["guess"][m].astype(bool)
    pick = np.flatnonzero(cand)
    pick = pick[rng.random(len(pick)) < 0.25]
    lg2 = dict(lg)
    lg2["miserr"] = lg["miserr"].copy()
    lg2["miserr"][idx[pick]] = True
    share = len(pick) / int((mc & (loo == t)).sum())
    return lg2, share


def job(cfg: str, seed: int) -> dict:
    f = SCR / f"{cfg}-s{seed}.json"
    if f.exists():
        return json.loads(f.read_text())
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=f"c4sgap-{cfg}-s{seed}", OVERRIDE=",".join(([os.environ["C4S_SMOKE_N"]] if os.environ.get("C4S_SMOKE_N") else []) + CONFIGS[cfg]),
               C4S_JOB=f"{cfg},{seed}")
    p = subprocess.run([sys.executable, __file__, "_job"], cwd=MODEL, env=env, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{cfg} seed {seed}: {p.stderr[-3000:]}")
    return json.loads(f.read_text())


def _job():
    cfg, seed = os.environ["C4S_JOB"].split(",")
    seed = int(seed)
    os.chdir(MODEL)
    import world as W
    import patterns as P
    RB.assert_module(W)
    assert bool(P.HARNESS_1101) == (H in CONFIGS[cfg])
    assert bool(W.V8E2) == (R5 in CONFIGS[cfg]) and W.USE_ELIM == (0 if cfg == "E0" else 1)
    rec = {"cfg": cfg, "seed": seed, "override": CONFIGS[cfg]}
    orig = P.v7d_end

    def wrapped(lg, w):
        out = orig(lg, w)
        d, m, loo = decompose(lg, w, P, W)
        rec["decomp"] = d
        rec["v7d"] = {k: v for k, v in out.items() if k.startswith("C4S") and not isinstance(v, list)}
        if cfg == "P" and seed == 0 and P.HARNESS_1101:
            pl = {}
            for side in ("bottom", "top"):
                lg2, share = plant(lg, w, P, W, m, loo, side, np.random.default_rng([0, 9401]))
                o2 = orig(lg2, w)
                d2 = decompose(lg2, w, P, W)[0]["loo/credit"]
                pl[side] = {"share": share, "C4S_bottom": o2["C4S_bottom"], "C4S_top": o2["C4S_top"],
                            "C4S_gap": o2["C4S_gap"], "f_fire": d2[side]["f_fire"]}
            rec["plants"] = pl
        return out
    P.v7d_end = wrapped
    sys.argv = ["patterns.py", "--seed", str(seed)]
    P.main()
    pf = MODEL / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    res = json.loads(pf.read_text())
    pf.unlink()
    rec["C4S"] = {k: res["stats"].get(k) for k in ("C4S_bottom", "C4S_top", "C4S_gap", "C4S_bottom_h0", "C4S_top_h0",
                                                   "C4S_gap_h0")}
    rec["seconds"] = res.get("seconds")
    SCR.mkdir(parents=True, exist_ok=True)
    (SCR / f"{cfg}-s{seed}.json").write_text(json.dumps(rec, indent=1, default=float))


def agg(xs):
    xs = np.asarray(xs, float)
    return float(xs.mean()), (float(xs.std(ddof=1) / np.sqrt(len(xs))) if len(xs) > 1 else float("nan"))


def floor(R):
    bad = []
    for (cfg, seed), r in R.items():
        for vn, v in r["decomp"].items():
            for t in ("bottom", "top"):
                if abs(v[t]["S"] - v[t]["S_terms"]) > 1e-12:
                    bad.append(f"F0 {cfg} s{seed} {vn} {t}")
        reg = r["decomp"]["loo/credit"] if H in r["override"] else r["decomp"]["lvl/0"]
        for k, t in (("C4S_bottom", "bottom"), ("C4S_top", "top")):
            if abs(r["v7d"][k] - reg[t]["S"]) > 1e-12:
                bad.append(f"F0 {cfg} s{seed} {k}")
        if "C4S_bottom_h0" in r["v7d"]:
            for k, t in (("C4S_bottom_h0", "bottom"), ("C4S_top_h0", "top")):
                if abs(r["v7d"][k] - r["decomp"]["lvl/0"][t]["S"]) > 1e-12:
                    bad.append(f"F0 {cfg} s{seed} {k}")
    for a, b in ((("N0", 0), ("PH", 0)), (("NR", 0), ("P", 0))):
        for k in ("C4S_bottom", "C4S_top", "C4S_gap"):
            if R[a]["v7d"][k] != R[b]["v7d"][k + "_h0"]:
                bad.append(f"F1 {a[0]} {k}")
    p0 = R[("P", 0)]
    base = p0["v7d"]
    for side, sgn in (("bottom", 1), ("top", -1)):
        pl = p0["plants"][side]
        exp = 1.5 * pl["share"]
        if abs((pl[f"C4S_{side}"] - base[f"C4S_{side}"]) - exp) > 1e-9:
            bad.append(f"F2a {side} S")
        if abs((pl["C4S_gap"] - base["C4S_gap"]) + sgn * exp) > 1e-9:
            bad.append(f"F2a {side} gap")
        if abs((pl["f_fire"] - p0["decomp"]["loo/credit"][side]["f_fire"]) - pl["share"]) > 1e-9:
            bad.append(f"F2a {side} f_fire")
    for vn, v in R[("E0", 0)]["decomp"].items():
        if v["bottom"]["f_elim"] != 0 or v["top"]["f_elim"] != 0:
            bad.append(f"F2b E0 {vn}")
    if not (p0["decomp"]["loo/credit"]["bottom"]["f_elim"] > 0 and p0["decomp"]["loo/credit"]["top"]["f_elim"] > 0):
        bad.append("F2b P f_elim")
    return bad


def band_word(key, m, s):
    lo, hi = BANDS[key]
    if m + 2 * s < lo:
        return "OUT OF BAND (BELOW)" if key != "C4S_gap" else "OUT OF BAND"
    if m - 2 * s > hi:
        return "OUT OF BAND (ABOVE)"
    if m - 2 * s >= lo and m + 2 * s <= hi:
        return "IN BAND"
    return "AT THE EDGE"


def report():
    R = {}
    for cfg, seed in JOBS:
        f = SCR / f"{cfg}-s{seed}.json"
        R[(cfg, seed)] = json.loads(f.read_text())
    lines, res = [], {"floor": floor(R)}
    caveat = ("CAVEAT: development evidence on spent seeds; the target is internal (the programme's own analysis of "
              "Eedi, licensed, not published), so it is a fit band at most; four seeds.")
    if res["floor"]:
        lines.append(f"C4S DIAGNOSIS: FLOOR FAIL: NOT READ ({', '.join(res['floor'])})")
    else:
        lines.append("C4S DIAGNOSIS: FLOOR PASS (F0, F1, F2)")
        words = {}
        for cfg, label in (("P", "ON THE RELEASE BASE (C2)"), ("PH", "ON THE RELEASE BASE (R5 OFF) + H")):
            for key in ("C4S_gap", "C4S_bottom", "C4S_top"):
                xs = [R[(cfg, s)]["v7d"][key] for s in range(4)]
                m, s = agg(xs)
                words[(cfg, key)] = band_word(key, m, s)
                res[f"{cfg}:{key}"] = {"mean": m, "se": s, "per_seed": xs, "verdict": words[(cfg, key)]}
                lines.append(f"C4S DIAGNOSIS A1: {label} {key} {m:+.3f} (SE {s:.3f}; per seed "
                             f"{', '.join(f'{x:+.3f}' for x in xs)}): {words[(cfg, key)]}")
        for cfg in ("N0", "NR"):
            lines.append(f"  beside: {cfg} seed 0 " + ", ".join(f"{k} {R[(cfg, 0)]['v7d'][k]:+.3f}"
                                                              for k in ("C4S_bottom", "C4S_top", "C4S_gap")))
        lowers = []
        facs = {"R5": [R[("P", s)]["decomp"]["loo/credit"] for s in range(4)],
                "R5_ref": [R[("PH", s)]["decomp"]["loo/credit"] for s in range(4)]}
        for fac in ("R5", "THIRDS", "CREDIT"):
            if fac == "R5":
                a, b = facs["R5"], facs["R5_ref"]
            elif fac == "THIRDS":
                a = [R[("P", s)]["decomp"]["loo/credit"] for s in range(4)]
                b = [R[("P", s)]["decomp"]["lvl/credit"] for s in range(4)]
            else:
                a = [R[("P", s)]["decomp"]["loo/credit"] for s in range(4)]
                b = [R[("P", s)]["decomp"]["loo/0"] for s in range(4)]
            d, sd = agg([x["gap"] - y["gap"] for x, y in zip(a, b)])
            db, _ = agg([x["bottom"]["S"] - y["bottom"]["S"] for x, y in zip(a, b)])
            dt, _ = agg([x["top"]["S"] - y["top"]["S"] for x, y in zip(a, b)])
            w = "NO EFFECT AT 3 SE" if abs(d) <= 3 * sd else ("LOWERS IT" if d < 0 else "RAISES IT")
            if w == "LOWERS IT":
                lowers.append(fac)
            res[f"A2:{fac}"] = {"d": d, "se": sd, "d_bottom": db, "d_top": dt, "verdict": w}
            lines.append(f"C4S DIAGNOSIS A2: {fac} MOVES C4S_gap {d:+.3f} (paired SE {sd:.3f}): {w} "
                         f"(C4S_bottom {db:+.3f}, C4S_top {dt:+.3f})")
        P0 = [R[("P", s)]["decomp"]["loo/credit"] for s in range(4)]
        terms = {t: agg([x["terms"][t] for x in P0]) for t in ("fragment", "elimination", "guess")}
        g = agg([x["gap"] for x in P0])
        res["A3"] = {"gap": g, "terms": terms,
                     "thirds": {t: {k: agg([x[t][k] for x in P0])[0] for k in ("f_fire", "f_elim", "g", "S", "n")}
                                for t in ("bottom", "top")}}
        lines.append(f"C4S DIAGNOSIS A3: GAP {g[0]:+.3f} = FRAGMENT {terms['fragment'][0]:+.3f} (SE "
                     f"{terms['fragment'][1]:.3f}) + ELIMINATION {terms['elimination'][0]:+.3f} (SE "
                     f"{terms['elimination'][1]:.3f}) + GUESS {terms['guess'][0]:+.3f} (SE {terms['guess'][1]:.3f})")
        for t in ("bottom", "top"):
            c = res["A3"]["thirds"][t]
            lines.append(f"  {t}: f_fire {c['f_fire']:.3f}, f_elim {c['f_elim']:.3f}, g {c['g']:.3f}, S {c['S']:+.3f}, "
                         f"n {c['n']:.0f}")
        if words[("P", "C4S_gap")] == "IN BAND":
            cause = "C4S DIAGNOSIS: THE RELEASE BASE READS IN BAND; THE RECORDED .094 IS NOT REPRODUCED (C2 on the release base)"
        else:
            b_hi = words[("P", "C4S_bottom")] == "OUT OF BAND (ABOVE)"
            t_lo = words[("P", "C4S_top")] == "OUT OF BAND (BELOW)"
            side = ("BOTH" if b_hi and t_lo else "BOTTOM TOO SYSTEMATIC" if b_hi else "TOP NOT SYSTEMATIC ENOUGH"
                    if t_lo else "NEITHER THIRD OUT OF BAND")
            small = min(terms, key=lambda t: terms[t][0])
            cause = (f"C4S DIAGNOSIS CAUSE: {side}; LOWERED BY {', '.join(lowers) if lowers else 'NO FACTOR'}; "
                     f"THE GAP'S LARGEST NEGATIVE OR SMALLEST TERM {small.upper()}")
        lines.append(cause)
        res["cause"] = cause
    lines.append(caveat)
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
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    if a.what == "run":
        SCR.mkdir(parents=True, exist_ok=True)
        with ProcessPoolExecutor(a.jobs) as ex:
            for r in ex.map(job, *zip(*JOBS)):
                print(r["cfg"], r["seed"], "done", flush=True)
    else:
        report()
