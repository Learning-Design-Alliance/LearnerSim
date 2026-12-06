"""
Construct check of two banded signatures outside the 33 (fix-queue rows 91 and 95; PLAYBOOK 12.0 and 12.2 step 2a).
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a
calibration; no constant, band, target or registry is changed (targets.yaml is read, never written). This docstring is
the pre-registration; it was committed before any job of this script ran.

ASKED. The rival screen found two rivals that the 33 targets cannot separate from the base but that a banded statistic
outside the 33 does (diag/out/rival-screen/signature-data-2026-11-16.md):
  transfer/no-span       (NOTICE_0 50: no transfer barrier)      TG_ratio  base 2.50 inside [1.8, inf), rival 0.94 out
  goals/no-harvest-link  (HARV_WA, HARV_PAP, HARV_MAP 0)         G4_wa     base [sealed] inside [[sealed], [sealed]], rival [sealed] out
Both readings are 4-seed means from the screen's SIG readout, whose per-seed records were deleted; the joint fit
(row 180, Amendment 5) carried them as "4-seed parametric" extended terms and read both as LEAN TO BASE. Row 91 and row
95 ask two things: score each at the joint fit's 16 seeds, and check the band's construct before reading it against the
rival. A band whose source measured a different construct, at another age, is a lead, not a verdict: the rival is
DISFAVOURED only if the target still weighs against it after its construct check and widening.

THE READOUT (CC). patterns.main, the harness that computes both statistics (patterns.tf_tg at day 300 on its own
branches; patterns.v5b_patterns at the end of year 2), at config C2 (emulator_v2.R5 + H) and N 500: the SIG readout of
missing_switches.py exactly, except patterns.HARNESS_IAFM is left at 0 (its iAFM fit runs after both statistics and
draws nothing from the world, so both are unchanged by it; the reproduction below checks this). Every scalar
patterns.score receives is kept, so TG_invent_far, TG_tell_far, TG_routine, TF_ratio, G4_map, G4_skip, harvest_share
and S1_harvesters are reported beside the two signatures. One job per (spec, seed), through lab/clone_lab.py, one
worker at nice 10, one BLAS thread. Per-seed records are KEPT in diag/out/construct-check/records/ (clone_lab KEEP).

THE CLONE. head/ and edit/ frozen at the commit of this file; the rival screen's floor plants applied to edit/
(rival_screen.EDITS: PLANT_RESTUDY and PLANT_DRAW, default 0 = the HEAD code path). Specs (constants set exactly as the
rival screen set them, rival_screen.RIVALS):
  base                       head/ and edit/
  transfer__no-span          NOTICE_0 50.0
  goals__no-harvest-link     HARV_WA 0, HARV_PAP 0, HARV_MAP 0
  PLANT_DRAW                 one extra draw at the start of build() (the inert rival: a reshuffled world, no
                             mechanism changed)
SEEDS. The joint fit's 16 spent seeds (0-11, 13-16) for base and both rivals (48 jobs); the inert at seeds 0-7 (8 jobs).
About 110 s a job at N 500: about 1 h 45 min at one worker.

CHECKS BEFORE ANY READING (each failure stops the reading: NOT READ, with the reason):
  C0 null: head base = edit base at seed 0 (full-output digest).
  C1 reproduction: at seeds 0-3, base and rival means of TG_ratio (transfer/no-span) and G4_wa (goals/no-harvest-link)
     equal diag/out/rival-screen/amend3.json's base_mean and rival_mean within 1e-9. A different value means this
     readout is not the screen's, and nothing is read.
  C2 inert: PLANT_DRAW's paired change on TG_ratio and on G4_wa (seeds 0-7) is not clear at 3 SE. A flag here means
     the 3-SE call is not reliable at this N, and the paired-change verdicts below are NOT READ (the band readings are
     still printed, as leads).

STATISTICS (per rival, its own signature; the other statistic reported beside it). n = 16 paired seeds.
  base and rival mean and seed SD; the paired change D = rival - base per seed, its mean, SE, t(15) 95% interval and
  the sign at 3 SE (clone_lab.paired_sign(k=3)); expected direction: TG_ratio down (toward 1, no transfer barrier),
  G4_wa down (toward 0).
  AS RECORDED: the band in targets.yaml (read, not written) and each mean's position (inside, outside and the distance);
  the graded term in joint_fit's own form (band_term: a two-sided band's discrepancy (hw/2)^2 + (.25 hw)^2, a one-sided
  band's (.25 |a|)^2, plus the seed variance), L_rec = -(Q(rival) - Q(base)) / 2 with Q the squared z.

CONSTRUCT CHECK (written here, from targets.yaml's own source, estimand and mismatch fields, before any run):
  G4_wa. Source: Fritz et al. 2023, Educational Psychology Review 35, 33, doi 10.1007/s10648-023-09753-1, Table 4
    (p. 18 of 36): work-avoidance goals with academic dishonesty, r = .190, 95% CI [.015, .354], 95% PI [-.246, .562],
    6 effect sizes from k = 3 studies, I2 87.7%. Construct of the source: self-reported goal scales against (90% of all
    effect sizes) self-reported dishonesty: copying, plagiarism, exam cheating; mostly secondary and tertiary students;
    cross-sectional; uncorrected. Construct of the harness: the latent work-avoidance goal against the logged rate of
    one behaviour, answer harvesting (answering wrong on purpose to be shown the answer) in practice, ages 8.5-10.5.
    CLASS: PROXY (another behaviour, another instrument, another age; the source names no harvesting or gaming).
    WIDENED BAND: the source's own 95% prediction interval [-.246, .562], the spread its authors give for a new study
    in a new setting; no age, instrument or attenuation conversion is applied (none is printed; disattenuating the
    source would raise the band, by an unknown amount). Graded term: distance outside the widened band over
    sqrt(seed variance), 0 inside.
  TG_ratio. Source: Schwartz, Chase, Oppezzo & Chin 2011, J Educ Psychol 103(4), 759-775, doi 10.1037/a0025140, Table 1
    and pp. 17-18, 24: invent-with-contrasting-cases against tell-and-practice, percent of transfer cases a student
    described with a ratio, 53.5% vs 23.0% (Exp 1, 3 weeks), 50.9% vs 23.3% (Exp 2, 1 week); grade 8; no ratio
    printed (the ratio is ours); the two blind graders derived a pooled interval for the ratio of about [1.6, 3.2].
    Construct of the harness: the same contrast (an invention lesson with 4 practice attempts against a tell lesson with
    6), read as the proportion correct on far-transfer items (dist 0.9) after 5 school days, at age about 10.2.
    CLASS: PARTIAL (the contrast matches; the outcome is correctness, not coded use of the deep structure; off-age by
    about 3 years; a shorter delay). WIDENED BAND: the lower edge at the graders' derived pooled lower bound 1.6, with
    the run-4 discrepancy rule for a one-sided band on its edge (SD .25 x 1.6 = .40) standing for the outcome and age
    mismatch (a judgement; no conversion exists). Graded term: distance below 1.6 over sqrt(.40^2 + seed variance).
  The widened term's graded score L_w = -(z_rival^2 - z_base^2) / 2 is reported for each, and carried as the rival's
  weight (exp(L_w)), never as a gate.

VERDICTS (per rival; PLAYBOOK 12.0: each either settles with its evidence or names its next action and fix-queue row):
  "TESTED: DISFAVOURED (construct-checked)"   C0-C2 pass; the paired change is clear at 3 SE in the expected direction;
      the base mean is inside the widened band; and the rival's widened z >= 3. Kept as a weight, never deleted.
  "OPEN: NEEDS A TARGET (construct-matched band)"   otherwise, when C0-C2 pass and the change is clear at 3 SE: the
      statistic separates base from rival, but the band that would judge them is a construct proxy or off-age, so it
      cannot settle the rival. Carried with L_w and L_rec; next action: an on-construct, on-age band (the sources this
      docstring names under NEXT), and the switch as a dial in stage 3 with exp(L_w) as its weight.
  "OPEN: NOT EXPRESSIBLE AT 16 SEEDS"   the change is not clear at 3 SE (the 4-seed floor's pass did not replicate):
      the switch goes back to the expressibility floor (next action: row 91 or 95 reopened as a switch check).
  "NOT READ"   a check C0-C2 failed: rerun after the named failure is fixed.
  Prediction (from the 4-seed means, stated so the run can contradict it): both rivals OPEN: NEEDS A TARGET; G4_wa's
  rival mean .035 lies inside the PI, and TG_ratio's .94 lies about 1.6 widened SDs below 1.6.

NEXT (what would settle each; queued in the fix-queue rows, not done here):
  G4_wa: a band on the construct the harness reads: work-avoidance (or performance-avoidance) goals against gaming or
    hint abuse logged in a tutor, ideally ages 8-14. Leads to read first (CLAUDE.md: a lead is not a source): Baker,
    Walonoski, Heffernan, Roll, Corbett & Koedinger 2008, "Why students engage in 'gaming the system' behavior in
    interactive learning environments", Journal of Interactive Learning Research 19(2), 185-224 (no DOI in Crossref,
    searched 17 Nov); the rival audit's own lead, single reader, that goal orientation does not predict gaming there;
    Muldner, Burleson, Van de Sande & VanLehn 2011, "An analysis of students' gaming behaviors in an intelligent
    tutoring system: predictors and impacts", User Modeling and User-Adapted Interaction 21(1-2), 99-135, doi
    10.1007/s11257-010-9086-0 (Crossref-verified 17 Nov). Or a log with a goal survey and a gaming detector (to the
    data-expert).
  TG_ratio: an on-age known answer for invention or exploration before instruction against instruction first, on
    transfer: DeCaro & Rittle-Johnson 2012, J Exp Child Psychol 113(4), 552-568, doi 10.1016/j.jecp.2012.06.009 (grades
    2-4); Sinha & Kapur 2021, Review of Educational Research 91(5), 761-798, doi 10.3102/00346543211019105 (a
    meta-analysis with an age or grade moderator, to be read); Loibl, Roll & Rummel 2017, Educational Psychology Review
    29(4), 693-715, doi 10.1007/s10648-016-9379-x (Crossref-verified 17 Nov). Sizes from these enter only after the
    papers are read.

    CC_SCRATCH=<dir> python3 diag/construct_check.py setup   # freeze the clone, apply the plants, bind the specs
    CC_SCRATCH=<dir> python3 diag/construct_check.py run     # every job (resumable)
    CC_SCRATCH=<dir> python3 diag/construct_check.py report  # checks, statistics, verdicts -> out/construct-check/
    python3 diag/construct_check.py report --kept            # the same from the kept records alone
"""
from __future__ import annotations

import contextlib
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
OUT = HERE / "out" / "construct-check"
KEEP = OUT / "records"
SEEDS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16)
INERT_SEEDS = (0, 1, 2, 3, 4, 5, 6, 7)
N = 500
K = 3.0
DISC = 0.25  # run 4's discrepancy fraction (joint_fit.DISC)
RIVALS = {  # rival id -> (spec name, its signature, expected direction of rival - base)
    "transfer/no-span": ("transfer__no-span", "TG_ratio", "-"),
    "goals/no-harvest-link": ("goals__no-harvest-link", "G4_wa", "-"),
}
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
BANDS = _SB.restore("model/diag/construct_check.py:BANDS", {"TG_ratio": (1.8, math.inf)})  # targets.yaml (read): checked in report()
WIDENED = _SB.restore("model/diag/construct_check.py:WIDENED", {  # the construct check, fixed in the docstring before any run
    "TG_ratio": {"class": "PARTIAL", "band": (1.6, math.inf), "sd_w": DISC * 1.6,
                 "basis": "Schwartz et al. 2011 Table 1: the graders' derived pooled lower bound 1.6, run 4's one-sided "
                          "discrepancy .25 x 1.6 for the outcome and age mismatch"},
})
REPORT_KEYS = ("TG_ratio", "TG_invent_far", "TG_tell_far", "TG_routine", "TF_ratio", "G4_wa", "G4_map", "G4_skip",
               "harvest_share", "S1_harvesters")


# ================================================================================================ job side
def readout_cc(root, spec, seed, params):
    """patterns.main at C2 (R5 + H), N params['n'], HARNESS_IAFM 0: every scalar patterns.score receives."""
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params["n"])
    ov = [f"N_LEARNERS={n}", V2.R5, V2.H] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"cc-{os.getpid()}-s{seed}"
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n and P.HARNESS_IAFM == 0
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    cap = {}
    o_score = P.score

    def score(r):
        cap.update(r)
        return o_score(r)
    P.score = score
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    st = {k: float(v) for k, v in cap.items()
          if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))}
    CL = _cl()
    return {"stats": st, "digest": CL.digest(st)}


# ================================================================================================ parent side
def _cl():
    if str(WM) not in sys.path:
        sys.path.append(str(WM))
    import lab.clone_lab as CL
    return CL


def _rs():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.pop(0)
    return RS


def _lab():
    CL = _cl()
    scr = os.environ.get("CC_SCRATCH")
    assert scr, "set CC_SCRATCH"
    return CL.Lab(Path(scr) / "lab", keep=KEEP), CL


def readout():
    return _cl().Readout.custom("construct_check:readout_cc", {"n": N}, name=f"cc-n{N}")


def setup():
    lab, CL = _lab()
    RS = _rs()
    lab.freeze()
    lab.apply_edits(RS.EDITS, label="rival-screen floor plants (PLANT_RESTUDY, PLANT_DRAW)")
    for rid, (name, _, _) in RIVALS.items():
        lab.add_spec(name, RS.RIVALS[rid])
    lab.add_spec("PLANT_DRAW", {"set": {"PLANT_DRAW": 1}})
    print("frozen at", lab.meta["commit"])


def jobs(lab):
    rd = readout()
    pp = [str(HERE)]
    js = [lab.job(rd, "head", "base", 0, pythonpath=pp), lab.job(rd, "edit", "base", 0, pythonpath=pp)]
    for s in SEEDS[1:]:
        js.append(lab.job(rd, "edit", "base", s, pythonpath=pp))
    for name, _, _ in RIVALS.values():
        js += [lab.job(rd, "edit", name, s, pythonpath=pp) for s in SEEDS]
    js += [lab.job(rd, "edit", "PLANT_DRAW", s, pythonpath=pp) for s in INERT_SEEDS]
    return js


def cmd_run():
    lab, CL = _lab()
    t0 = time.time()
    r = lab.run(jobs(lab), workers=1, nice=10)
    print(f"run: {r['done']} done, {len(r['failed'])} failed, {r['left']} left in {time.time() - t0:.0f} s")
    for f in r["failed"]:
        print("  FAILED", f)


def _load(kept: bool):
    CL = _cl()
    rd = readout()
    if kept:
        ld = lambda tree, name, seeds: CL.load_kept(KEEP, rd, tree, name, seeds)
    else:
        lab, _ = _lab()
        ld = lambda tree, name, seeds: lab.load(rd, tree, name, seeds, strict=True)
    return ld


def _vals(recs, key):
    return [r["stats"].get(key, float("nan")) for r in recs]


def _t975(df):
    from scipy import stats
    return float(stats.t.ppf(0.975, df))


def term_z(x, band, sd_w, s2):
    lo, hi = band
    d = max(lo - x, 0.0, x - hi)
    return d / math.sqrt(sd_w ** 2 + s2) if d > 0 else 0.0


def rec_term(x, band, s2):
    """joint_fit.band_term's variance for a band as recorded; returns z."""
    lo, hi = band
    if math.isfinite(lo) and math.isfinite(hi):
        hw = (hi - lo) / 2
        mid = (lo + hi) / 2
        return (x - mid) / math.sqrt((hw / 2) ** 2 + (DISC * hw) ** 2 + s2)
    a = lo if math.isfinite(lo) else hi
    d = max(lo - x, 0.0, x - hi)
    return d / math.sqrt((DISC * abs(a)) ** 2 + s2)


def check_bands():
    """The recorded bands, read from targets.yaml (never written), must equal BANDS."""
    import yaml
    t = __import__("targets_files").load(WM)
    rows = t["entries"]
    got = {}
    for r in rows:
        if isinstance(r, dict) and r.get("key") in BANDS:
            got[r["key"]] = tuple(float(x) for x in r["band"])
    assert got == {k: tuple(v) for k, v in BANDS.items()}, (got, BANDS)
    return got


def report(kept=False):
    import numpy as np
    CL = _cl()
    ld = _load(kept)
    out = {"label": "development evidence on spent seeds and targets; construct check of TG_ratio and G4_wa "
                    "(fix-queue rows 91, 95), readout patterns.main at C2, N 500", "seeds": list(SEEDS),
           "inert_seeds": list(INERT_SEEDS), "k": K, "checks": {}, "rivals": {}}
    check_bands()
    base = ld("edit", "base", SEEDS)
    assert [r["seed"] for r in base] == list(SEEDS), "base records missing"
    # C0 null
    hb = ld("head", "base", [0])
    out["checks"]["C0_null_identical"] = bool(hb and hb[0]["digest"] == base[0]["digest"])
    # C1 reproduction of amend3 (4-seed means)
    a3 = json.loads((HERE / "out" / "rival-screen" / "amend3.json").read_text())["expressibility"]
    rep = {}
    riv_recs = {}
    for rid, (name, sig, _) in RIVALS.items():
        rr = ld("edit", name, SEEDS)
        assert [r["seed"] for r in rr] == list(SEEDS), f"{rid} records missing"
        riv_recs[rid] = rr
        e = a3[rid]
        assert e["signature"] == sig
        bm, rm = float(np.mean(_vals(base[:4], sig))), float(np.mean(_vals(rr[:4], sig)))
        rep[rid] = {"stat": sig, "base_4seed": bm, "amend3_base": e["base_mean"], "rival_4seed": rm,
                    "amend3_rival": e["rival_mean"],
                    "equal": abs(bm - e["base_mean"]) < 1e-9 and abs(rm - e["rival_mean"]) < 1e-9}
    out["checks"]["C1_reproduction"] = rep
    c1 = all(v["equal"] for v in rep.values())
    # C2 inert
    inert = ld("edit", "PLANT_DRAW", INERT_SEEDS)
    c2 = {}
    for sig in BANDS:
        d = np.array(_vals(inert, sig)) - np.array(_vals(base[:len(inert)], sig))
        c2[sig] = CL.paired_sign(d, k=K)
    out["checks"]["C2_inert"] = c2
    c2ok = len(inert) == len(INERT_SEEDS) and all(v["sign"] == "0" for v in c2.values())
    ok = out["checks"]["C0_null_identical"] and c1
    out["checks"]["read"] = {"bands": ok, "paired_change": ok and c2ok}
    n = len(SEEDS)
    tq = _t975(n - 1)
    for rid, (name, sig, want) in RIVALS.items():
        rr = riv_recs[rid]
        res = {"spec": name, "signature": sig, "want": want, "stats": {}}
        for key in REPORT_KEYS:
            b, r_ = np.array(_vals(base, key), float), np.array(_vals(rr, key), float)
            d = r_ - b
            ps = CL.paired_sign(d, k=K)
            res["stats"][key] = {"base_mean": float(b.mean()), "base_sd": float(b.std(ddof=1)),
                                 "rival_mean": float(r_.mean()), "rival_sd": float(r_.std(ddof=1)),
                                 "change": ps["mean"], "se": ps["se"], "sign_k3": ps["sign"],
                                 "ci95": [ps["mean"] - tq * ps["se"], ps["mean"] + tq * ps["se"]]}
        s = res["stats"][sig]
        s2b, s2r = s["base_sd"] ** 2 / n, s["rival_sd"] ** 2 / n
        lo, hi = BANDS[sig]
        inside = lambda x, b_: b_[0] <= x <= b_[1]
        zb_rec, zr_rec = rec_term(s["base_mean"], BANDS[sig], s2b), rec_term(s["rival_mean"], BANDS[sig], s2r)
        res["as_recorded"] = {"band": [lo, hi], "base_inside": inside(s["base_mean"], BANDS[sig]),
                              "rival_inside": inside(s["rival_mean"], BANDS[sig]), "z_base": zb_rec, "z_rival": zr_rec,
                              "L_rec": -(zr_rec ** 2 - zb_rec ** 2) / 2}
        w = WIDENED[sig]
        zb, zr = term_z(s["base_mean"], w["band"], w["sd_w"], s2b), term_z(s["rival_mean"], w["band"], w["sd_w"], s2r)
        res["construct_check"] = {"class": w["class"], "basis": w["basis"], "widened_band": list(w["band"]),
                                  "sd_w": w["sd_w"], "base_inside": inside(s["base_mean"], w["band"]),
                                  "rival_inside": inside(s["rival_mean"], w["band"]), "z_base": zb, "z_rival": zr,
                                  "L_w": -(zr ** 2 - zb ** 2) / 2, "log10_weight": -(zr ** 2 - zb ** 2) / 2 / math.log(10)}
        clear = s["sign_k3"] == want
        if not ok:
            v = "NOT READ"
        elif not c2ok:
            v = "NOT READ (paired change: the inert flagged at 3 SE)"
        elif not clear:
            v = "OPEN: NOT EXPRESSIBLE AT 16 SEEDS"
        elif res["construct_check"]["base_inside"] and zr >= K:
            v = "TESTED: DISFAVOURED (construct-checked)"
        else:
            v = "OPEN: NEEDS A TARGET (construct-matched band)"
        res["verdict"] = v
        out["rivals"][rid] = res
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"checks": out["checks"], **{k: {"verdict": v["verdict"], "sig": v["stats"][v["signature"]],
                                                       "as_recorded": v["as_recorded"],
                                                       "construct_check": v["construct_check"]}
                                                   for k, v in out["rivals"].items()}}, indent=1, default=float))
    return out


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else "report"
    if cmd == "setup":
        setup()
    elif cmd == "run":
        cmd_run()
    elif cmd == "report":
        report(kept="--kept" in a)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
