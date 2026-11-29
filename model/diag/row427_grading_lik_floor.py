"""
Row 427: each grading scheme read with its own likelihood, the floor. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the pre-registration; the file is committed alone, before any run of it (a code smoke test,
ROW427_SMOKE=1, small sizes, into a scratch folder and never read, may be run before the commit); an amendment is a
separate commit that says whether any result had been seen. NOTHING IS CALIBRATED OR ADOPTED: every switch stays at its
default (grading SCHEME "off", GRADE_MODEL "anchored"; e3_core GRADE_LIK "off"); settings are fitted in the final
calibration pass; no band, target, reference or pinned file is edited.

THE QUESTION. For each grading scheme a designer can choose (binary, categorical, partial credit, scalar): (0) are the
switches inert at their defaults; (1) does the observation mechanism's irt mode (grading.respond) deliver the stated
grader and assessment reliability; (2) is E3 calibrated on clean grades when it reads them with the scheme's own
likelihood (row 424's z-squared check failed on graded fractions: 4.60 categorical, 4.76 partial); (3) does carrying
the stated grader and assessment noise inside the likelihood recover planted noise, with the right sign and a dose
response; (4) does a deranged, size-matched control show no gain?

ROW 424'S ZERO FLAW, FIXED IN THIS REGISTRATION. Row 424's ZERO leg required E3's graded weight to be zero at
reliability 1, but its weight included the cut's quantisation variance (step^2 / 12), which is non-zero with an exact
grader, so the leg was mis-specified for graded schemes. Here the discrete schemes are modelled as discrete outcomes
(graded response model, binomial over criteria), so no quantisation term exists anywhere; ZERO now requires that at
stated reliabilities 1 the solved noise is exactly zero and the OWN arm (likelihood with the stated noise) is
byte-identical to the IGNORE arm (the same likelihood with noise zero), for every scheme.

F0 IDENTITY (all must pass; spent seeds 0, 1, 2).
  (a) checks/test_grading_lik_identity.py and checks/test_grading_identity.py exit 0.
  (b) checks/fast_tier.py prints "IDENTITY  PASS" (row 424's Amendment 1 wording).
  (c) checks/e3_smoke.py prints "IDENTITY  passed".
  (d) E3 on the smoke world at seeds 1 and 2 (e3_smoke's pipeline) gives the same job JSON, its wall-clock "seconds"
      removed, on this branch and on a detached checkout of the commit before GRADE_LIK.

F1 THE IRT OBSERVATION MECHANISM DELIVERS THE STATED RELIABILITY (synthetic, no simulator). 2,000 learners x 20
answers, margin eta = ability - difficulty (both N(0, 1)); seeds 0-9 (spent); each scheme.
  F1a GRADER. ASSESS_REL 1, GRADER_REL in {.50, .70, .82, .94}: one response, two graders (respond with the same
      draws but the grader draws, "G" or for binary the flip draws "F", swapped for a second set); agreement = Cohen's
      kappa (binary), quadratic-weighted kappa on levels (categorical, partial), Pearson correlation (scalar). PASS
      per cell: seed mean within +-.03 of GRADER_REL; SIGN: rises at every step by more than 3 SE (paired by seed).
  F1b ASSESSMENT. GRADER_REL 1, ASSESS_REL in {.60, .80, .93}: two forms (the assessment draws "A" swapped), the same
      agreement statistics on the reported grades; PASS within +-.03; SIGN as F1a.
  F1c SCALAR GRADER SD. GRADER_SD in {.05, .0956} (.0956: Brimi 2011's 9.56 points of 100): the SD of two graders'
      score difference over interior scores (both in (0, 1)) within 10% of sqrt(2) GRADER_SD.
  C1 DERANGED SECOND GRADER (the size of F1a: every cell, the same n): the second grading deranged across answers
      (cyclic shift by a random non-zero offset); PASS when |agreement| < .03 in every cell.
  F1 PASSES when all of F1a, F1b, F1c and C1 pass.

F2 E3 READS EACH SCHEME (synthetic filter; no simulator). 4,000 learners, one component each, s ~ N(0, 1), 30
answers on items a = exp N(0, .3^2), b ~ N(0, 1), c 0, d 1; eta = a (s - b); grades from grading.respond (the noise
solved for the stated reliabilities on each seed's batch). Seeds 0-9 (spent). The filter is e3_core.step under the
installed likelihood, sequential from the prior N(0, 1) (precision 1/v + J, mean m + g / (1/v + J)); items known.
Readouts per learner: z^2 = (s - m)^2 / v, LPD = log N(s; m, v), 90% coverage of |s - m| < 1.645 sqrt(v). SE from
the ten seed means.
  (i)  CLEAN CALIBRATION. Reliabilities 1, OWN likelihood: mean z^2 in [0.90, 1.10] and coverage within +-.02 of .90.
       String: "<SCHEME>: CALIBRATED ON CLEAN GRADES" else "<SCHEME>: NOT CALIBRATED ON CLEAN GRADES (z2 <v>, cov <v>)".
       Reported beside it, not a check: row 424's reading (today's step on the fraction, GRADE_LIK off).
  (ii) PLANTED NOISE. Cells: grader GRADER_REL in {.82, .50} (ASSESS_REL 1); assessment ASSESS_REL in {.80, .60}
       (GRADER_REL 1). Arms on the same noisy grades: IGNORE (the scheme's likelihood with noise zero) and OWN (with
       the stated noise). Per cell:
         VISIBLE  E = z2_IGNORE(noisy) - z2_OWN(clean, same seed) > 0 by more than 3 SE;
         SIGN     z2_OWN(noisy) < z2_IGNORE(noisy) by more than 3 SE;
         CALIB    z2_OWN(noisy) in [0.90, 1.10];
         LPD      LPD_OWN(noisy) > LPD_IGNORE(noisy) by more than 3 SE.
       String: "E3 READS <SCHEME> NOISE (<grader|assessment> rel <r>)" when all four hold, else "E3 DOES NOT READ
       <SCHEME> NOISE (<kind> rel <r>: <failed>)".
       DOSE (per scheme and kind): E and z2_IGNORE - z2_OWN are larger at the lower reliability.
  (iii) DERANGED CONTROL, size-matched: at GRADER_REL .82 the OWN arm (same noise, same likelihood, same n) on grades
       deranged across learners (cyclic shift of the learner index by a random non-zero offset, per seed). PASS when
       the real grades' gain over the prior, LPD_OWN(real) - LPD_prior, is > 0 by more than 3 SE, the deranged gain is
       not > 0 by more than 3 SE, and |corr(m, s)| < .03 on deranged grades. String: "DERANGED CONTROL PASSES
       (<scheme>)" else "DERANGED CONTROL FAILS (<scheme>)".
  ZERO as above.
  Per scheme: "SCHEME <scheme>: READABLE" when (i), every (ii) cell, DOSE, (iii) and ZERO pass, else "SCHEME
  <scheme>: NOT READABLE (<failed>)". F2 PASSES when every scheme is READABLE.

VERDICT. "ROW 427 FLOOR: PASS" when F0, F1 and F2 pass, else "ROW 427 FLOOR: FAIL (<failed parts>)", every part's
string beside it. A PASS licenses only this: the switches are inert at their defaults, the irt observation mechanism
gives the reliability it is told, and E3 reading each scheme with its own likelihood is calibrated and carries
planted noise the right way, on data generated by that same model. It says nothing about which settings or schemes
fit real courses (the calibration pass), and row 413's AI-grader values remain model-coded with no human reference.

AMENDMENT 1 (25 Nov, AFTER run 1's results were seen; run 1 kept as out/row427/floor-run1.json and floor-run1.log,
registered verdict "ROW 427 FLOOR: FAIL (F2)", with categorical and partial NOT READABLE on (iii) only). (iii)'s
correlation tolerance, |corr(m, s)| < .03 on every seed, was F1's agreement tolerance (cells of 40,000 answers)
carried to 4,000 learners, where a null correlation's SE is 1/sqrt(4000) = .016, so the largest of ten seeds exceeds
.03 by chance (run 1: .036 categorical, .042 partial, .021 binary, .027 scalar). Amended: every seed's |corr| below
3 / sqrt(F2_N) (.047), and the mean over seeds within 3 SE of zero. The gain conditions are unchanged. Only F2 is
re-run (deterministic seeds, so every other F2 number reproduces); F0 and F1 stand from run 1.

OUTPUT. model/diag/out/row427/floor.json (aggregates only) and floor.log. Scratch under ROW427_SCRATCH (required).
    ROW427_SCRATCH=<dir> OMP_NUM_THREADS=1 python3 diag/row427_grading_lik_floor.py [--only F0|F1|F2]
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
ROOT = MODEL.parent
sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(ROOT / "checks"))
os.environ.setdefault("OVERRIDE", "")
import e3_core as G  # noqa: E402
import grading as GR  # noqa: E402

SMOKE = bool(os.environ.get("ROW427_SMOKE"))
SCRATCH = Path(os.environ["ROW427_SCRATCH"])
OUT = Path(os.environ.get("ROW427_OUT", MODEL / "diag" / "out" / "row427"))
SEEDS = list(range(2 if SMOKE else 10))                 # spent
F0_SEEDS = (1, 2)                                       # spent
F1_SHAPE = (200, 20) if SMOKE else (2000, 20)
F2_N, F2_T = (300, 30) if SMOKE else (4000, 30)
SCHEMES = ("binary", "categorical", "partial", "scalar")
TOL, SE_K = 0.03, 3.0
Z2_LO, Z2_HI, COV_TOL = 0.90, 1.10, 0.02


def log(*a):
    msg = " ".join(str(x) for x in a)
    print(msg, flush=True)
    with open(OUT / "floor.log", "a") as f:
        f.write(msg + "\n")


def setg(**kw):
    GR.SCHEME, GR.GRADE_MODEL, GR.CATS, GR.POINTS = kw.get("SCHEME", "off"), "anchored", 5, 4
    GR.ASSESS_REL, GR.GRADER_REL = kw.get("ASSESS_REL", 1.0), kw.get("GRADER_REL", 1.0)
    GR.GRADER_BIAS, GR.GRADER_SD, GR.CAT_STEP, GR.SCALAR_SD0 = 0.0, kw.get("GRADER_SD", 0.0), 1.0, 0.10


def se(x):
    x = np.asarray(x, float)
    return float(x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else float("inf")


def _j(o):
    return o.item() if hasattr(o, "item") else str(o)


# ---------------------------------------------------------------- F0
def run(cmd, cwd, env=None):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def f0():
    res = {}
    rc1, out1 = run([sys.executable, "checks/test_grading_lik_identity.py"], ROOT)
    rc2, out2 = run([sys.executable, "checks/test_grading_identity.py"], ROOT)
    res["a_identity_tests"] = rc1 == 0 and rc2 == 0
    log("F0a", rc1, out1.strip().splitlines()[-1] if out1.strip() else "", "|", rc2,
        out2.strip().splitlines()[-1] if out2.strip() else "")
    rc, out = run([sys.executable, "checks/fast_tier.py"], ROOT)
    res["b_fast_tier_identity"] = "IDENTITY  PASS" in out
    (OUT / "f0b-fast-tier.txt").write_text(out)
    log("F0b fast tier IDENTITY", res["b_fast_tier_identity"], "(exit", rc, ")")
    rc, out = run([sys.executable, "checks/e3_smoke.py"], ROOT)
    res["c_e3_smoke_identity"] = "IDENTITY  passed" in out
    (OUT / "f0c-e3-smoke.txt").write_text(out)
    log("F0c e3_smoke IDENTITY", res["c_e3_smoke_identity"], "(exit", rc, ")")
    add = subprocess.check_output(["git", "log", "-S", 'GRADE_LIK = "off"', "--format=%H", "--",
                                   "model/e3_core.py"], cwd=ROOT, text=True).split()
    pre = SCRATCH / "pre"
    if not pre.exists():
        subprocess.check_call(["git", "worktree", "add", "--detach", str(pre), f"{add[-1]}~1"], cwd=ROOT,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    from fast_tier import PORTABLE, R5_OFF, base
    _, _, over, _, _ = base()
    over = over + R5_OFF
    same = {}
    for seed in F0_SEEDS:
        jobs = {}
        for tag, root in (("pre", pre), ("post", ROOT)):
            tmp = SCRATCH / f"e3-{tag}-seed{seed}"
            tmp.mkdir(parents=True, exist_ok=True)
            env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", **PORTABLE,
                       OVERRIDE=",".join(over), EST_SMOKE="1", EST_SCRATCH=str(tmp), EF_SCRATCH=str(tmp),
                       EF_OUT=f"{tmp}/out", W1_INDEP_SITTING="1")
            for args in (["estimator_recovery.py", "--cutoff"], ["estimator_recovery.py", "--cache", str(seed), "0"],
                         ["diag/e3_forgetting.py", "--score", "ACTR", str(seed), "0"]):
                rc, out = run([sys.executable] + args, root / "model", env)
                if rc != 0:
                    log(f"F0d {tag} seed {seed} {args[0]} failed:", out[-1500:])
                    break
            p = Path(f"{tmp}/out/jobs/ACTR-seed{seed}-obs0.json")
            if p.exists():
                j = json.loads(p.read_text())
                j.pop("seconds", None)
                jobs[tag] = json.dumps(j, sort_keys=True)
            else:
                jobs[tag] = None
        same[seed] = jobs["pre"] is not None and jobs["pre"] == jobs["post"]
        log(f"F0d seed {seed}: job JSON identical pre/post (seconds removed):", same[seed])
    res["d_e3_seeds_identity"] = all(same.values())
    res["pass"] = all(res[k] for k in ("a_identity_tests", "b_fast_tier_identity", "c_e3_smoke_identity",
                                       "d_e3_seeds_identity"))
    log("F0 IDENTITY:", "PASS" if res["pass"] else "FAIL")
    return res


# ---------------------------------------------------------------- F1
def f1_eta(seed):
    r = np.random.default_rng(seed)
    nl, na = F1_SHAPE
    return (r.standard_normal(nl)[:, None] - r.standard_normal((nl, na))).ravel(), r


def agreement(scheme, x1, i1, x2, i2):
    if scheme == "binary":
        return GR.cohen_kappa(x1, x2)
    if scheme == "scalar":
        return float(np.corrcoef(x1, x2)[0, 1])
    return GR.qwk(i1["level"], i2["level"], GR.CATS if scheme == "categorical" else GR.POINTS + 1)


def swapped(draws, key, r, n, scheme):
    fresh = GR._std_draws(r, n, scheme) if scheme != "binary" else {"A": r.standard_normal(n), "F": r.random(n)}
    return dict(draws, **{key: fresh[key]})


def derange_info(x, info, r):
    k = int(r.integers(1, len(x)))
    p = (np.arange(len(x)) + k) % len(x)
    i2 = dict(info)
    if info.get("level") is not None:
        i2["level"] = info["level"][p]
    return x[p], i2


def f1():
    res = {"F1a": {}, "F1b": {}, "F1c": {}, "C1": {}}
    fails = []
    for scheme in SCHEMES:
        for part, kind, rels, key in (("F1a", "GRADER_REL", (0.50, 0.70, 0.82, 0.94), "G"),
                                      ("F1b", "ASSESS_REL", (0.60, 0.80, 0.93), "A")):
            if scheme == "binary" and key == "G":
                key = "F"
            series = {}
            for rel in rels:
                ag, dg = [], []
                for seed in SEEDS:
                    eta, r = f1_eta(seed)
                    setg(SCHEME=scheme, **{kind: rel})
                    x1, i1 = GR.respond(eta, r, scheme)
                    noise = (i1["sd_assess"], i1["eps_grader"] if scheme == "binary" else i1["sd_grader"])
                    x2, i2 = GR.respond(eta, r, scheme, noise=noise, draws=swapped(i1["draws"], key, r, len(eta), scheme))
                    ag.append(agreement(scheme, x1, i1, x2, i2))
                    if part == "F1a":
                        xd, idd = derange_info(x2, i2, r)
                        dg.append(agreement(scheme, x1, i1, xd, idd))
                series[rel] = ag
                ok = abs(np.mean(ag) - rel) <= TOL
                res[part][f"{scheme}@{rel}"] = {"mean": float(np.mean(ag)), "se": se(ag), "pass": bool(ok)}
                if not ok:
                    fails.append(f"{part} {scheme}@{rel}")
                msg = f"{part} {scheme} {kind} {rel}: agreement {np.mean(ag):.4f} (SE {se(ag):.4f}) {'ok' if ok else 'MISS'}"
                if dg:
                    okc = all(abs(v) < TOL for v in dg)
                    res["C1"][f"{scheme}@{rel}"] = {"max_abs": float(np.max(np.abs(dg))), "pass": bool(okc)}
                    if not okc:
                        fails.append(f"C1 {scheme}@{rel}")
                    msg += f"; deranged max |{np.max(np.abs(dg)):.4f}|"
                log(msg)
            rs = sorted(series)
            for lo, hi in zip(rs, rs[1:]):
                d = np.array(series[hi]) - np.array(series[lo])
                ok = d.mean() > SE_K * se(d)
                res[part][f"{scheme} sign {lo}->{hi}"] = {"diff": float(d.mean()), "se": se(d), "pass": bool(ok)}
                if not ok:
                    fails.append(f"{part} sign {scheme} {lo}->{hi}")
    for sd in (0.05, 0.0956):
        ratios = []
        for seed in SEEDS:
            eta, r = f1_eta(seed)
            setg(SCHEME="scalar", GRADER_SD=sd)
            x1, i1 = GR.respond(eta, r, "scalar")
            x2, _ = GR.respond(eta, r, "scalar", noise=(i1["sd_assess"], i1["sd_grader"]),
                               draws=swapped(i1["draws"], "G", r, len(eta), "scalar"))
            inner = (x1 > 0) & (x1 < 1) & (x2 > 0) & (x2 < 1)
            ratios.append(float(np.std(x1[inner] - x2[inner]) / (np.sqrt(2) * sd)))
        ok = abs(np.mean(ratios) - 1) <= 0.10
        res["F1c"][str(sd)] = {"ratio": float(np.mean(ratios)), "pass": bool(ok)}
        if not ok:
            fails.append(f"F1c {sd}")
        log(f"F1c scalar GRADER_SD {sd}: SD(diff) / (sqrt2 SD) {np.mean(ratios):.4f} {'ok' if ok else 'MISS'}")
    res["fails"], res["pass"] = fails, not fails
    log("F1 IRT OBSERVATION DELIVERS STATED RELIABILITY:", "PASS" if not fails else f"FAIL ({', '.join(fails)})")
    return res


# ---------------------------------------------------------------- F2
def f2_world(seed):
    r = np.random.default_rng(seed)
    s = r.standard_normal(F2_N)
    a = np.exp(0.3 * r.standard_normal((F2_N, F2_T)))
    b = r.standard_normal((F2_N, F2_T))
    return s, a, b, a * (s[:, None] - b), r


def filt(a, b, x):
    m, v = np.zeros(F2_N), np.ones(F2_N)
    z0 = np.zeros(F2_N)
    for t in range(F2_T):
        g, J = G.step(a[:, t], b[:, t], z0, z0 + 1.0, m, v, x[:, t], True)
        prec = 1 / v + J
        m = m + g / prec
        v = 1 / prec
    return m, v


def reads(s, m, v):
    z2 = (s - m) ** 2 / v
    return {"z2": float(z2.mean()), "lpd": float((-0.5 * np.log(2 * np.pi * v) - 0.5 * z2).mean()),
            "cov": float((np.abs(s - m) < 1.645 * np.sqrt(v)).mean()),
            "corr": float(np.corrcoef(m, s)[0, 1]) if m.std() > 0 else 0.0}


def gen(scheme, eta, r, **kw):
    setg(SCHEME=scheme, **kw)
    x, info = GR.respond(eta.ravel(), r, scheme)
    return x.reshape(eta.shape), info


def arm(info, a, b, x, ignore=False):
    GR.install_e3_lik(info, ignore_noise=ignore)
    out = filt(a, b, x)
    G.set_grading_lik()
    return out


def f2():
    res = {"schemes": {}}
    fails = []
    for scheme in SCHEMES:
        sres = {"cells": {}, "dose": {}}
        sf = []
        # ZERO and (i)
        clean = {k: [] for k in ("z2", "lpd", "cov", "z2_row424", "lpd_prior")}
        zero_ok = True
        for seed in SEEDS:
            s, a, b, eta, r = f2_world(seed)
            x, info = gen(scheme, eta, r)
            zero_ok &= info["sd_assess"] == 0.0 and info.get("sd_grader", info.get("eps_grader")) == 0.0
            own = arm(info, a, b, x)
            if seed == SEEDS[0]:
                ign = arm(info, a, b, x, ignore=True)
                zero_ok &= all(np.array_equal(p, q) for p, q in zip(own, ign))
            rd = reads(s, *own)
            clean["z2"].append(rd["z2"]); clean["lpd"].append(rd["lpd"]); clean["cov"].append(rd["cov"])
            clean["z2_row424"].append(reads(s, *filt(a, b, x))["z2"])
            clean["lpd_prior"].append(reads(s, np.zeros(F2_N), np.ones(F2_N))["lpd"])
        sres["zero"] = bool(zero_ok)
        if not zero_ok:
            sf.append("ZERO")
        z2c, covc = float(np.mean(clean["z2"])), float(np.mean(clean["cov"]))
        ok_i = Z2_LO <= z2c <= Z2_HI and abs(covc - 0.90) <= COV_TOL
        si = (f"{scheme.upper()}: CALIBRATED ON CLEAN GRADES" if ok_i else
              f"{scheme.upper()}: NOT CALIBRATED ON CLEAN GRADES (z2 {z2c:.3f}, cov {covc:.3f})")
        sres["clean"] = {"z2": z2c, "z2_se": se(clean["z2"]), "cov": covc, "z2_row424_reading": float(np.mean(clean["z2_row424"])),
                         "string": si, "pass": bool(ok_i)}
        if not ok_i:
            sf.append("(i)")
        log(f"F2 {si}; beside it, row 424's reading of the same grades: z2 {np.mean(clean['z2_row424']):.3f}; ZERO {zero_ok}")
        # (ii)
        for kind, rels, kw in (("grader", (0.82, 0.50), "GRADER_REL"), ("assessment", (0.80, 0.60), "ASSESS_REL")):
            ev = {}
            for rel in rels:
                P = {k: [] for k in ("z2_ign", "z2_own", "lpd_ign", "lpd_own", "cov_own")}
                for i, seed in enumerate(SEEDS):
                    s, a, b, eta, r = f2_world(seed)
                    x, info = gen(scheme, eta, r, **{kw: rel})
                    ri, ro = reads(s, *arm(info, a, b, x, ignore=True)), reads(s, *arm(info, a, b, x))
                    P["z2_ign"].append(ri["z2"]); P["z2_own"].append(ro["z2"])
                    P["lpd_ign"].append(ri["lpd"]); P["lpd_own"].append(ro["lpd"]); P["cov_own"].append(ro["cov"])
                P = {k: np.array(v) for k, v in P.items()}
                E = P["z2_ign"] - np.array(clean["z2"])
                Dz = P["z2_ign"] - P["z2_own"]
                Dl = P["lpd_own"] - P["lpd_ign"]
                chk = {"VISIBLE": bool(E.mean() > SE_K * se(E)), "SIGN": bool(Dz.mean() > SE_K * se(Dz)),
                       "CALIB": bool(Z2_LO <= P["z2_own"].mean() <= Z2_HI), "LPD": bool(Dl.mean() > SE_K * se(Dl))}
                ok = all(chk.values())
                tag = f"{kind} rel {rel}"
                string = (f"E3 READS {scheme.upper()} NOISE ({tag})" if ok else
                          f"E3 DOES NOT READ {scheme.upper()} NOISE ({tag}: {', '.join(k for k, v in chk.items() if not v)})")
                ev[rel] = (E.mean(), Dz.mean())
                sres["cells"][tag] = {"string": string, "checks": chk, "E": float(E.mean()), "E_se": se(E),
                                      "z2_ignore": float(P["z2_ign"].mean()), "z2_own": float(P["z2_own"].mean()),
                                      "cov_own": float(P["cov_own"].mean()), "lpd_gain": float(Dl.mean()),
                                      "lpd_gain_se": se(Dl)}
                if not ok:
                    sf.append(f"(ii) {tag}")
                log(f"F2 {scheme} {tag}: z2 ignore {P['z2_ign'].mean():.3f}, own {P['z2_own'].mean():.3f} "
                    f"(cov {P['cov_own'].mean():.3f}); E {E.mean():+.3f} (SE {se(E):.3f}); LPD gain {Dl.mean():+.4f} "
                    f"(SE {se(Dl):.4f}) -> {string}")
            lo, hi = sorted(rels)
            okd = ev[lo][0] > ev[hi][0] and ev[lo][1] > ev[hi][1]
            sres["dose"][kind] = bool(okd)
            if not okd:
                sf.append(f"DOSE {kind}")
            log(f"F2 {scheme} DOSE {kind}: larger at {lo} than {hi}: {okd}")
        # (iii)
        greal, gder, cder = [], [], []
        for seed in SEEDS:
            s, a, b, eta, r = f2_world(seed)
            x, info = gen(scheme, eta, r, GRADER_REL=0.82)
            k = int(r.integers(1, F2_N))
            xd = x[(np.arange(F2_N) + k) % F2_N]
            pr = reads(s, np.zeros(F2_N), np.ones(F2_N))["lpd"]
            rr, rd = reads(s, *arm(info, a, b, x)), reads(s, *arm(info, a, b, xd))
            greal.append(rr["lpd"] - pr); gder.append(rd["lpd"] - pr); cder.append(rd["corr"])
        ok_c = (np.mean(greal) > SE_K * se(greal) and not np.mean(gder) > SE_K * se(gder)
                and all(abs(c) < SE_K / np.sqrt(F2_N) for c in cder)      # Amendment 1
                and abs(np.mean(cder)) <= SE_K * se(cder))
        sc = f"DERANGED CONTROL {'PASSES' if ok_c else 'FAILS'} ({scheme})"
        sres["control"] = {"gain_real": float(np.mean(greal)), "gain_real_se": se(greal),
                           "gain_deranged": float(np.mean(gder)), "gain_deranged_se": se(gder),
                           "corr_deranged_max_abs": float(np.max(np.abs(cder))),
                           "corr_deranged_mean": float(np.mean(cder)), "corr_deranged_se": se(cder), "string": sc, "pass": bool(ok_c)}
        if not ok_c:
            sf.append("(iii)")
        log(f"F2 {scheme}: gain over prior real {np.mean(greal):+.4f} (SE {se(greal):.4f}), deranged {np.mean(gder):+.4f} "
            f"(SE {se(gder):.4f}), deranged max |corr| {np.max(np.abs(cder)):.4f} -> {sc}")
        verdict = f"SCHEME {scheme}: READABLE" if not sf else f"SCHEME {scheme}: NOT READABLE ({', '.join(sf)})"
        sres["verdict"], sres["fails"] = verdict, sf
        res["schemes"][scheme] = sres
        if sf:
            fails.append(scheme)
        log(verdict)
    res["fails"], res["pass"] = fails, not fails
    log("F2 E3 READS EACH SCHEME:", "PASS" if not fails else f"FAIL ({', '.join(fails)})")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=("F0", "F1", "F2"))
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    path = OUT / "floor.json"
    res = json.loads(path.read_text()) if path.exists() else {}
    res["smoke"] = SMOKE
    t0 = time.time()
    for name, fn in (("F0", f0), ("F1", f1), ("F2", f2)):
        if a.only and a.only != name:
            continue
        log(f"== {name} ==")
        res[name] = fn()
        path.write_text(json.dumps(res, indent=1, sort_keys=True, default=_j) + "\n")
    if all(k in res for k in ("F0", "F1", "F2")):
        failed = [k for k in ("F0", "F1", "F2") if not res[k]["pass"]]
        res["verdict"] = "ROW 427 FLOOR: PASS" if not failed else f"ROW 427 FLOOR: FAIL ({', '.join(failed)})"
        log(res["verdict"])
    res["seconds"] = round(time.time() - t0)
    path.write_text(json.dumps(res, indent=1, sort_keys=True, default=_j) + "\n")


if __name__ == "__main__":
    main()
