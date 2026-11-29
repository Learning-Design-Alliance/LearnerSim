"""
Row 424: graded outcomes in the observation and evaluation mechanisms, the floor. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the pre-registration; the file is committed alone, before any run of it (a code smoke test,
ROW424_SMOKE=1, small sizes, into a scratch folder and never read, may be run before the commit); an amendment is a
separate commit that says whether any result had been seen. NOTHING IS CALIBRATED OR ADOPTED: the switches stay at
their defaults (model/grading.py SCHEME "off"; e3_core GRADE_EPS0 = GRADE_EPS1 = GRADE_VAR = 0), their settings are
fitted in the final calibration pass, and no band, target, reference or pinned file is edited.

THE QUESTION. Do the row 424 switches (1) leave today's model byte for byte at their defaults, (2) turn answers into
graded evidence whose reliability is the one stated, under each grading scheme, and (3) give E3 an evidence weight
that moves its posterior in the direction that offsets planted grading noise, by about the right amount, and only
where the noise is?

F0 IDENTITY (all four must pass).
  (a) checks/test_grading_identity.py exits 0 (e3_core.step at defaults equals the pre-build step byte for byte on
      200,000 rows; grade_log at SCHEME off is the identity and draws nothing).
  (b) checks/fast_tier.py prints "IDENTITY  passed" (the fast world, seed 0, against the reference made before this
      change; the world is untouched by construction, this confirms it).
  (c) checks/e3_smoke.py prints "IDENTITY  passed" (E3 on the smoke world, seed 0, against its reference made before
      this change).
  (d) E3 on the smoke world at spent seeds 1 and 2 (the e3_smoke pipeline: estimator_recovery --cutoff, --cache
      <seed> 0, diag/e3_forgetting.py --score ACTR <seed> 0) gives a job JSON byte-identical between this branch and a
      detached checkout of the commit before the switches (the parent of the commit that added GRADE_VAR).
  Spent seeds 0, 1, 2 only (0-31 less 12 are spent; 32-36 are never used here).

F1 THE OBSERVATION MECHANISM RECOVERS THE STATED RELIABILITY (synthetic; no simulator). Shape: 2,000 learners x 20
answers; learner ability ~ N(0, 1), item difficulty ~ N(0, 1), margin m = ability - difficulty, y = 1[m + N(0,1) > 0]
(the world's right/wrong), eta = m. Ten replicate streams, seeds 0-9 (spent). Schemes binary, categorical (CATS 5),
partial (POINTS 4).
  F1a GRADER. ASSESS_REL 1; GRADER_REL in {.50, .70, .82, .94}. Per seed: one assessed response, two graders
      (grade(..., assessed=) twice, independent grader draws); agreement = Cohen's kappa (binary) or quadratic-weighted
      kappa on the reported levels (categorical, partial). PASS per cell: the mean over seeds within +-.03 of
      GRADER_REL. SIGN: within each scheme, agreement rises at every step of GRADER_REL by more than 3 SE of the
      paired (by seed) difference.
  F1b ASSESSMENT. GRADER_REL 1; ASSESS_REL in {.60, .80, .93}. Per seed: one true quality (categorical, partial) or
      the world's y (binary), two independent forms (grade(..., quality=) twice); agreement = Cohen's kappa of the two
      assessed responses (binary) or the Pearson correlation of the two assessed qualities (categorical, partial: the
      stated, pre-cut definition). PASS per cell within +-.03; SIGN as F1a.
  F1c SEVERITY SIGN (categorical, partial). GRADER_REL .82: the mean reported grade at GRADER_BIAS +.5 exceeds that at
      0, and at -.5 falls below it, each by more than 3 SE (paired by seed).
  F1d STATE IN PARTIAL CREDIT (partial, GRADER_REL 1): among wrong answers, corr(grade, eta) > 0 by more than 3 SE
      with eta given; with eta None |corr| < .03 (a wrong answer's partial quality then carries no state).
  C1 DERANGED GRADER (control, the size of F1a's treatment: every F1a cell, the same n): the second grader's grades
      deranged across answers (a cyclic shift by a random non-zero offset, so no answer keeps its own); PASS when
      |agreement| < .03 in every cell.
  C2 EXACT (GRADER_REL 1, ASSESS_REL 1): binary grades equal y exactly; categorical and partial grades equal the cut
      of the true quality exactly.
  F1 PASSES when F1a, F1b (cells and signs), F1c, F1d, C1 and C2 all pass.

F2 E3'S WEIGHT OFFSETS PLANTED GRADING NOISE, IN THE RIGHT DIRECTION (synthetic filter; no simulator). 4,000 learners,
one component each, state s ~ N(0, 1), 30 answers each on constructed-response items a = exp N(0, .3^2),
b ~ N(0, 1), c 0, d 1, answered right with P = sigmoid(a (s - b)); eta = a (s - b). Seeds 0-9 (spent). The filter is
E3's step (e3_core.step, moment matching) run sequentially from the prior N(0, 1): per answer (g, J) = step(...), and
the Gaussian posterior updates to precision 1/v + J and mean m + g / (1/v + J); the items are known (no calibration
stage, which is not weighted: e3_core's note). Readouts per learner at the end: z^2 = (s - m)^2 / v (calibration;
1 is calibrated) and LPD = log N(s; m, v). Cells: scheme in {binary, categorical, partial} x planted GRADER_REL in
{.82, .50} (ASSESS_REL 1). In each cell, from one true quality per seed: CLEAN grades (exact grader) and NOISY grades
(the planted grader). Arms: OFF (set_grading()), ON (install_e3 with the NOISY grade's info), CTRL (ON's weight, the
same size, on the CLEAN grades: family-matched control). SE from the ten seed means (sd / sqrt 10).
  (i)   VISIBLE: E_noise = z2_OFF(noisy) - z2_OFF(clean) > 0 by more than 3 SE (the readout sees the planted noise).
  (ii)  SIGN: D_on = z2_ON(noisy) - z2_OFF(noisy) < 0 by more than 3 SE.
  (iii) SIZE: R = -D_on / E_noise in [0.5, 1.5].
  (iv)  SPECIFIC: [LPD_ON - LPD_OFF](noisy) - [LPD_CTRL - LPD_OFF](clean) > 0 by more than 3 SE (the weight is worth
        more where the noise is than where it is not; robust to the clean baseline's own miscalibration).
  ZERO: planted GRADER_REL 1 with the weight it implies (zero) gives ON byte-identical to OFF (per scheme, seed 0).
  DOSE (sign): E_noise and -D_on are larger at .50 than at .82 in each scheme.
  Per cell string: "E3 WEIGHT RECOVERS GRADING NOISE (<scheme>, rel <r>)" when (i)-(iv) hold, else
  "E3 WEIGHT DOES NOT RECOVER (<scheme>, rel <r>: <failed of i-iv>)". F2 PASSES when every cell recovers and ZERO and
  DOSE hold.

VERDICT. "ROW 424 FLOOR: PASS" when F0, F1 and F2 all pass; else "ROW 424 FLOOR: FAIL (<failed checks>)", with every
part's string beside it. A PASS licenses only this: the switches are inert at their defaults, the observation mechanism
delivers the reliability it is told, and E3's weight moves the right way by about the right amount on data generated
by the observation model itself. It says nothing about which settings fit real courses (the calibration pass), and the
row 413 AI-grader values it may be set from are model-coded with no human reference (lowered confidence).

AMENDMENT 1 (25 Nov, AFTER the first run's results were seen; run 1 kept as out/row424/floor-run1.json and
floor-run1.log, registered verdict "ROW 424 FLOOR: FAIL (F0, F2)"). Two instrument bugs in F0, nothing else: (b) the
fast tier prints "IDENTITY  PASS: ..." and the check looked for "IDENTITY  passed" (run 1's fast-tier output reads
"IDENTITY  PASS: every statistic equals the reference (376 scalars; all exactly)"); (d) the scoring job's JSON holds
its wall-clock "seconds", which differed pre/post and was the only differing field, so (d) now compares the parsed
JSON with "seconds" removed. Only F0 is re-run. F1 and F2 are not changed or re-run: F2's graded-scheme failures stand
as registered (README: the clean baseline is miscalibrated, and the ZERO leg was mis-specified for graded schemes).

OUTPUT. model/diag/out/row424/floor.json (aggregates only) and a log beside it. Scratch (pre-build checkout, E3
caches) under ROW424_SCRATCH (required). Usage:
    ROW424_SCRATCH=<dir> OMP_NUM_THREADS=1 python3 diag/row424_grading_floor.py [--only F0|F1|F2]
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

SMOKE = bool(os.environ.get("ROW424_SMOKE"))
SCRATCH = Path(os.environ["ROW424_SCRATCH"])
OUT = Path(os.environ.get("ROW424_OUT", MODEL / "diag" / "out" / "row424"))
SEEDS = list(range(2 if SMOKE else 10))                 # spent
F0_SEEDS = (1, 2)                                       # spent; seed 0 is e3_smoke's own
F1_SHAPE = (200, 20) if SMOKE else (2000, 20)
F2_N, F2_T = (300, 30) if SMOKE else (4000, 30)
SCHEMES = ("binary", "categorical", "partial")
TOL, SE_K = 0.03, 3.0


def log(*a):
    msg = " ".join(str(x) for x in a)
    print(msg, flush=True)
    with open(OUT / "floor.log", "a") as f:
        f.write(msg + "\n")


def setg(**kw):
    """Set grading's switches (defaults for anything not named)."""
    GR.SCHEME, GR.CATS, GR.POINTS = kw.get("SCHEME", "off"), 5, 4
    GR.ASSESS_REL, GR.GRADER_REL = kw.get("ASSESS_REL", 1.0), kw.get("GRADER_REL", 1.0)
    GR.GRADER_BIAS, GR.WRONG_Q = kw.get("GRADER_BIAS", 0.0), 0.5


def se(x):
    x = np.asarray(x, float)
    return float(x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else float("inf")


# ---------------------------------------------------------------- F0
def run(cmd, cwd, env=None):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def f0():
    res = {}
    rc, out = run([sys.executable, "checks/test_grading_identity.py"], ROOT)
    res["a_test_identity"] = rc == 0
    log("F0a", rc, out.strip().splitlines()[-1] if out.strip() else "")
    rc, out = run([sys.executable, "checks/fast_tier.py"], ROOT)
    res["b_fast_tier_identity"] = "IDENTITY  PASS" in out   # Amendment 1: the fast tier's own wording
    (OUT / "f0b-fast-tier.txt").write_text(out)
    log("F0b fast tier IDENTITY", res["b_fast_tier_identity"], "(exit", rc, ")")
    rc, out = run([sys.executable, "checks/e3_smoke.py"], ROOT)
    res["c_e3_smoke_identity"] = "IDENTITY  passed" in out
    (OUT / "f0c-e3-smoke.txt").write_text(out)
    log("F0c e3_smoke IDENTITY", res["c_e3_smoke_identity"], "(exit", rc, ")")
    # (d) seeds 1, 2: this branch against the commit before the switches
    add = subprocess.check_output(["git", "log", "-S", "GRADE_VAR = 0.0", "--format=%H", "--", "model/e3_core.py"],
                                  cwd=ROOT, text=True).split()
    pre_ref = f"{add[-1]}~1"
    pre = SCRATCH / "pre"
    if not pre.exists():
        subprocess.check_call(["git", "worktree", "add", "--detach", str(pre), pre_ref], cwd=ROOT,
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
            m = root / "model"
            for args in (["estimator_recovery.py", "--cutoff"], ["estimator_recovery.py", "--cache", str(seed), "0"],
                         ["diag/e3_forgetting.py", "--score", "ACTR", str(seed), "0"]):
                rc, out = run([sys.executable] + args, m, env)
                if rc != 0:
                    log(f"F0d {tag} seed {seed} {args[0]} failed:", out[-1500:])
                    break
            p = Path(f"{tmp}/out/jobs/ACTR-seed{seed}-obs0.json")
            if p.exists():   # Amendment 1: the job's wall-clock "seconds" is not a readout
                j = json.loads(p.read_text())
                j.pop("seconds", None)
                jobs[tag] = json.dumps(j, sort_keys=True)
            else:
                jobs[tag] = None
        same[seed] = jobs["pre"] is not None and jobs["pre"] == jobs["post"]
        log(f"F0d seed {seed}: job JSON identical pre/post (seconds removed):", same[seed])
    res["d_e3_seeds_identity"] = all(same.values())
    res["d_per_seed"] = {str(k): v for k, v in same.items()}
    res["pass"] = all(res[k] for k in ("a_test_identity", "b_fast_tier_identity", "c_e3_smoke_identity",
                                       "d_e3_seeds_identity"))
    log("F0 IDENTITY:", "PASS" if res["pass"] else "FAIL")
    return res


# ---------------------------------------------------------------- F1
def world_answers(seed):
    r = np.random.default_rng(seed)
    nl, na = F1_SHAPE
    ab = r.standard_normal(nl)
    diff = r.standard_normal((nl, na))
    m = (ab[:, None] - diff).ravel()
    y = (m + r.standard_normal(m.size)) > 0
    return y, m, r


def agree(scheme, x1, i1, x2, i2):
    if scheme == "binary":
        return GR.cohen_kappa(x1, x2)
    return GR.qwk(i1["level"], i2["level"], GR._n_levels(scheme))


def derange(r, n):
    k = int(r.integers(1, n))
    return (np.arange(n) + k) % n


def f1():
    res = {"F1a": {}, "F1b": {}, "C1": {}, "C2": {}, "F1c": {}, "F1d": {}}
    fails = []
    for scheme in SCHEMES:
        # F1a and C1
        series = {}
        for rel in (0.50, 0.70, 0.82, 0.94):
            ag, dg = [], []
            for seed in SEEDS:
                y, m, r = world_answers(seed)
                setg(SCHEME=scheme, GRADER_REL=rel)
                x1, i1 = GR.grade(y, r, eta=m)
                x2, i2 = GR.grade(y, r, eta=m, quality=i1.get("true"), assessed=i1["assessed"])
                ag.append(agree(scheme, x1, i1, x2, i2))
                p = derange(r, len(x2))
                i2d = dict(i2)
                if "level" in i2:
                    i2d["level"] = i2["level"][p]
                dg.append(agree(scheme, x1, i1, x2[p], i2d))
            series[rel] = ag
            ok = abs(np.mean(ag) - rel) <= TOL
            okc = all(abs(v) < TOL for v in dg)
            res["F1a"][f"{scheme}@{rel}"] = {"mean": float(np.mean(ag)), "se": se(ag), "pass": ok}
            res["C1"][f"{scheme}@{rel}"] = {"max_abs": float(np.max(np.abs(dg))), "pass": okc}
            if not ok:
                fails.append(f"F1a {scheme}@{rel}")
            if not okc:
                fails.append(f"C1 {scheme}@{rel}")
            log(f"F1a {scheme} rel {rel}: agreement {np.mean(ag):.4f} (SE {se(ag):.4f}) {'ok' if ok else 'MISS'}; "
                f"deranged max |{np.max(np.abs(dg)):.4f}|")
        rels = sorted(series)
        for lo, hi in zip(rels, rels[1:]):
            d = np.array(series[hi]) - np.array(series[lo])
            ok = d.mean() > SE_K * se(d)
            res["F1a"][f"{scheme} sign {lo}->{hi}"] = {"diff": float(d.mean()), "se": se(d), "pass": bool(ok)}
            if not ok:
                fails.append(f"F1a sign {scheme} {lo}->{hi}")
        # F1b
        series = {}
        for rel in (0.60, 0.80, 0.93):
            ag = []
            for seed in SEEDS:
                y, m, r = world_answers(seed)
                setg(SCHEME=scheme, ASSESS_REL=rel)
                x1, i1 = GR.grade(y, r, eta=m)
                x2, i2 = GR.grade(y, r, eta=m, quality=i1.get("true"))
                if scheme == "binary":
                    ag.append(GR.cohen_kappa(i1["assessed"], i2["assessed"]))
                else:
                    ag.append(float(np.corrcoef(i1["assessed"], i2["assessed"])[0, 1]))
            series[rel] = ag
            ok = abs(np.mean(ag) - rel) <= TOL
            res["F1b"][f"{scheme}@{rel}"] = {"mean": float(np.mean(ag)), "se": se(ag), "pass": ok}
            if not ok:
                fails.append(f"F1b {scheme}@{rel}")
            log(f"F1b {scheme} rel {rel}: agreement {np.mean(ag):.4f} (SE {se(ag):.4f}) {'ok' if ok else 'MISS'}")
        rels = sorted(series)
        for lo, hi in zip(rels, rels[1:]):
            d = np.array(series[hi]) - np.array(series[lo])
            ok = d.mean() > SE_K * se(d)
            res["F1b"][f"{scheme} sign {lo}->{hi}"] = {"diff": float(d.mean()), "se": se(d), "pass": bool(ok)}
            if not ok:
                fails.append(f"F1b sign {scheme} {lo}->{hi}")
        # C2
        okc2 = True
        for seed in SEEDS[:2]:
            y, m, r = world_answers(seed)
            setg(SCHEME=scheme)
            x, i = GR.grade(y, r, eta=m)
            if scheme == "binary":
                okc2 &= bool(np.array_equal(x, y.astype(float)))
            else:
                okc2 &= bool(np.array_equal(x, GR._report(i["true"], scheme)[1]))
        res["C2"][scheme] = okc2
        if not okc2:
            fails.append(f"C2 {scheme}")
        log(f"C2 {scheme} exact grader reproduces the truth: {okc2}")
    # F1c
    for scheme in ("categorical", "partial"):
        mean = {}
        for b in (-0.5, 0.0, 0.5):
            mm = []
            for seed in SEEDS:
                y, m, r = world_answers(seed)
                setg(SCHEME=scheme, GRADER_REL=0.82)
                q = GR.true_quality(y, np.random.default_rng(1000 + seed), m)
                setg(SCHEME=scheme, GRADER_REL=0.82, GRADER_BIAS=b)
                x, _ = GR.grade(y, r, eta=m, quality=q)
                mm.append(float(x.mean()))
            mean[b] = np.array(mm)
        up, dn = mean[0.5] - mean[0.0], mean[0.0] - mean[-0.5]
        ok = up.mean() > SE_K * se(up) and dn.mean() > SE_K * se(dn)
        res["F1c"][scheme] = {"up": float(up.mean()), "up_se": se(up), "down": float(dn.mean()), "down_se": se(dn),
                              "pass": bool(ok)}
        if not ok:
            fails.append(f"F1c {scheme}")
        log(f"F1c {scheme}: +.5 bias {up.mean():+.4f} (SE {se(up):.4f}); -.5 bias {-dn.mean():+.4f}")
    # F1d
    cw, cn = [], []
    for seed in SEEDS:
        y, m, r = world_answers(seed)
        setg(SCHEME="partial")
        x, _ = GR.grade(y, r, eta=m)
        w = ~y
        cw.append(float(np.corrcoef(x[w], m[w])[0, 1]))
        x0, _ = GR.grade(y, r, eta=None)
        cn.append(float(np.corrcoef(x0[w], m[w])[0, 1]))
    ok = np.mean(cw) > SE_K * se(cw) and all(abs(v) < TOL for v in cn)
    res["F1d"] = {"corr_eta": float(np.mean(cw)), "se": se(cw), "corr_none_max_abs": float(np.max(np.abs(cn))),
                  "pass": bool(ok)}
    if not ok:
        fails.append("F1d")
    log(f"F1d partial: corr(grade, eta | wrong) {np.mean(cw):.4f} (SE {se(cw):.4f}); without eta max |{np.max(np.abs(cn)):.4f}|")
    res["fails"] = fails
    res["pass"] = not fails
    log("F1 OBSERVATION RECOVERS STATED RELIABILITY:", "PASS" if not fails else f"FAIL ({', '.join(fails)})")
    return res


# ---------------------------------------------------------------- F2
def f2_world(seed):
    r = np.random.default_rng(seed)
    s = r.standard_normal(F2_N)
    a = np.exp(0.3 * r.standard_normal((F2_N, F2_T)))
    b = r.standard_normal((F2_N, F2_T))
    eta = a * (s[:, None] - b)
    y = r.random((F2_N, F2_T)) < 1 / (1 + np.exp(-eta))
    return s, a, b, eta, y, r


def filt(a, b, x):
    m, v = np.zeros(F2_N), np.ones(F2_N)
    z = np.zeros(F2_N)
    for t in range(F2_T):
        g, J = G.step(a[:, t], b[:, t], z, z + 1.0, m, v, x[:, t], True)
        prec = 1 / v + J
        m = m + g / prec
        v = 1 / prec
    return m, v


def readouts(s, m, v):
    z2 = (s - m) ** 2 / v
    lpd = -0.5 * np.log(2 * np.pi * v) - 0.5 * z2
    return float(z2.mean()), float(lpd.mean())


def grades(y, eta, r, scheme, rel, q=None):
    setg(SCHEME=scheme, GRADER_REL=rel)
    x, info = GR.grade(y.ravel(), r, eta=eta.ravel(), quality=q)
    return x.reshape(y.shape), info


def f2():
    res = {"cells": {}, "zero": {}, "dose": {}}
    fails = []
    for scheme in SCHEMES:
        # ZERO
        s, a, b, eta, y, r = f2_world(SEEDS[0])
        q = None if scheme == "binary" else GR.true_quality(y.ravel(), r, eta.ravel())
        xc, ic = grades(y, eta, r, scheme, 1.0, q)
        G.set_grading()
        off = filt(a, b, xc)
        GR.install_e3(ic)
        on = filt(a, b, xc)
        G.set_grading()
        zero = all(np.array_equal(p, o) for p, o in zip(off, on))
        res["zero"][scheme] = zero
        if not zero:
            fails.append(f"ZERO {scheme}")
        log(f"F2 ZERO {scheme}: ON at rel 1 identical to OFF: {zero}")
        cellv = {}
        for rel in (0.82, 0.50):
            per = {k: [] for k in ("z2_off_clean", "z2_off_noisy", "z2_on_noisy", "z2_ctrl_clean", "lpd_off_clean",
                                   "lpd_off_noisy", "lpd_on_noisy", "lpd_ctrl_clean")}
            weights = []
            for seed in SEEDS:
                s, a, b, eta, y, r = f2_world(seed)
                q = None if scheme == "binary" else GR.true_quality(y.ravel(), r, eta.ravel())
                xc, ic = grades(y, eta, r, scheme, 1.0, q)
                xn, inn = grades(y, eta, r, scheme, rel, q)
                wgt = GR.evidence_weight(inn)
                weights.append(wgt)
                G.set_grading()
                z, l = readouts(s, *filt(a, b, xc)); per["z2_off_clean"].append(z); per["lpd_off_clean"].append(l)
                z, l = readouts(s, *filt(a, b, xn)); per["z2_off_noisy"].append(z); per["lpd_off_noisy"].append(l)
                G.set_grading(*wgt)
                z, l = readouts(s, *filt(a, b, xn)); per["z2_on_noisy"].append(z); per["lpd_on_noisy"].append(l)
                z, l = readouts(s, *filt(a, b, xc)); per["z2_ctrl_clean"].append(z); per["lpd_ctrl_clean"].append(l)
                G.set_grading()
            P = {k: np.array(v) for k, v in per.items()}
            E = P["z2_off_noisy"] - P["z2_off_clean"]
            D = P["z2_on_noisy"] - P["z2_off_noisy"]
            S = (P["lpd_on_noisy"] - P["lpd_off_noisy"]) - (P["lpd_ctrl_clean"] - P["lpd_off_clean"])
            Rm = -D.mean() / E.mean() if E.mean() != 0 else float("nan")
            chk = {"i": bool(E.mean() > SE_K * se(E)), "ii": bool(-D.mean() > SE_K * se(D)),
                   "iii": bool(0.5 <= Rm <= 1.5), "iv": bool(S.mean() > SE_K * se(S))}
            ok = all(chk.values())
            tag = f"{scheme}, rel {rel}"
            string = (f"E3 WEIGHT RECOVERS GRADING NOISE ({tag})" if ok else
                      f"E3 WEIGHT DOES NOT RECOVER ({tag}: {', '.join(k for k, v in chk.items() if not v)})")
            cellv[rel] = (E, -D)
            res["cells"][tag] = {"verdict": string, "checks": chk, "E_noise": float(E.mean()), "E_se": se(E),
                                 "D_on": float(D.mean()), "D_se": se(D), "R": float(Rm), "specific": float(S.mean()),
                                 "specific_se": se(S), "weight_seed0": [float(w) for w in weights[0]],
                                 **{k: float(v.mean()) for k, v in P.items()}}
            if not ok:
                fails.append(f"F2 {tag}")
            log(f"F2 {tag}: E_noise {E.mean():+.4f} (SE {se(E):.4f}); D_on {D.mean():+.4f} (SE {se(D):.4f}); "
                f"R {Rm:.3f}; specific {S.mean():+.4f} (SE {se(S):.4f}) -> {string}")
        okd = cellv[0.50][0].mean() > cellv[0.82][0].mean() and cellv[0.50][1].mean() > cellv[0.82][1].mean()
        res["dose"][scheme] = bool(okd)
        if not okd:
            fails.append(f"DOSE {scheme}")
        log(f"F2 DOSE {scheme}: larger at .50 than .82: {okd}")
    res["fails"] = fails
    res["pass"] = not fails
    log("F2 E3 WEIGHT OFFSETS PLANTED GRADING NOISE:", "PASS" if not fails else f"FAIL ({', '.join(fails)})")
    return res


def _j(o):
    return o.item() if hasattr(o, "item") else str(o)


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
        path.write_text(json.dumps(res, indent=1, sort_keys=True, default=_j) + "\n")   # checkpoint per part
    if all(k in res for k in ("F0", "F1", "F2")):
        failed = [k for k in ("F0", "F1", "F2") if not res[k]["pass"]]
        res["verdict"] = "ROW 424 FLOOR: PASS" if not failed else f"ROW 424 FLOOR: FAIL ({', '.join(failed)})"
        log(res["verdict"])
    res["seconds"] = round(time.time() - t0)
    path.write_text(json.dumps(res, indent=1, sort_keys=True, default=_j) + "\n")


if __name__ == "__main__":
    main()
