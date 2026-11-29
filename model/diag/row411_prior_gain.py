"""
work queue row 411 (David, 23 Nov 2026; row 414's proposal 2 folded in by David, 24 Nov): which model component
makes learners who
start ahead gain more on a fixed scale? Under Simonsmeier et al. (2022)'s measurement the model reads rNG +.334 [I3
+.326, +.342] against the source's -.059 [-.150, .034] (row 414); measurement accounts for -.12 of the gap and
G_UNANCHORED moves nothing (row 410); the gap is the mapping (+.855): prior and gain measured on a common scale instead of
against each learner's own limit L. This file lists the components that tie L or the learning rate to the prior level,
switches each off in turn on the release base, and reads rNG with row 414's statistic. Committed alone before any run of
it; amendments are separate commits made before the result they affect is read. DEVELOPMENT EVIDENCE ON SPENT SEEDS. NO
COMMITTED CONSTANT CHANGES: each switch is set per job on a frozen clone; nothing in world.py, patterns.py, the target
registry or release_base.py is edited; a component switched off here is a question for David, not an adoption.

THE SOURCE (row 414's reading, diag/SOURCE-CHECKS.md "Row 414"; SM3, the supplement's equations, supplied by David and
read for this row, recorded in SOURCE-CHECKS.md "Row 411"). Simonsmeier, B. A., Flaig, M., Deiglmayr, A., Schalk, L., &
Schneider, M. (2022). Domain-specific prior knowledge and learning: A meta-analysis. Educational Psychologist, 57(1),
31-54. doi:10.1080/00461520.2021.1939700. rNG -.059, 95% CI [-.150, .034] (Table 2). NG = (post - pre) / (scale max -
pre) (p. 34). SM3: pooled by an RVE random-effects model (eq. 9) with rho .80 (with one effect a study rho does not enter,
so row 414's random-effects mean is the same model); group designs: NG per group from the group means with Gmax = test
max - T1 mean (eqs. 4-5), d over the pooled pretest SD scaled by Gmax (eq. 6, after Morris 2008), d to r by Borenstein
et al. (2009) (eqs. 7-8).

THE CANDIDATES (pre-registered; locations are world.py at this file's base, row 414's result commit). Each ties the
learner's limit L,
the learning rate, or the amount learned to the starting level, directly or through a learner factor the starting level
shares. The starting level is theta0 = START_SCALE k_tilde exp(START_H h) (l. 1345) and k_tilde = exp(CEIL_B b + CEIL_H h
+ 0.2 e) (ll. 1337, 1344), so prior shares k_tilde with L = k_tilde + theta M' (l. 1308) and shares b with rate and
capacity.
  K1  RATEB0   rate's b loading. rate = exp(RATE_B b + RATE_V value + engage + drift) (rate(), ll. 2266-2273; RATE_B .3,
               l. 667); b also loads k_tilde (CEIL_B .25). Feeds the lesson gain (l. 2292) and every practice gain
               (l. 2892). SWITCH: RATE_B 0 (an existing constant; removes exactly the b term). THE FIRST CANDIDATE: learning
               rate tied to prior knowledge, untested before this row.
  K2  RATEV0   rate's value loading (RATE_V .3, l. 667; l. 2270): value is updated from success, so it can come to track
               prior. SWITCH: RATE_V 0.
  K3  RATECOM  the whole rate heterogeneity (RATE_COMMON, ll. 770-772; l. 2271): every learner at the population-mean
               rate. Broader than K1 (engage and value leave too). SWITCH: RATE_COMMON 1.
  K4  CURRIC   the lesson's gain toward the learner's own limit, scaled by prep = L / mean L (lessons(), ll. 2286-2292;
               _lesson_targeted, ll. 2314-2321): gain = G_LESSON rate prep (1 - theta / L), i.e. proportional to
               (L - theta) / mean L, so a learner with a higher L (and so a higher prior) gains more in absolute terms.
               SWITCH: CURRIC_LESSON 1 (ll. 766-769; l. 2290). NOT CLEAN: it also replaces the own rate by the mean rate and
               the own L by the cohort-mean L in the headroom; a switch for prep alone does not exist (proposal below).
  K5  RINT0    intrinsic growth proportional to the level itself: theta += R_INTRINSIC theta (1 - theta / L) every school
               day (l. 3159; R_INTRINSIC .002, l. 374). SWITCH: R_INTRINSIC 0.
  K6  NOGROW   the limit's growth coupling: L = k_tilde + theta M' (l. 1308), so knowing more of the coupled components
               raises L. SWITCH: ABL_GROWTH_COUP 1 (l. 1020; l. 1307: L = k_tilde, M kept for the lesson's anchors).
  K7  NOANCH   the lesson's anchoring: encoding probability from coupled knowledge as a share of what the coupled
               components could hold (anchor_strength, l. 2347; l. 2288). SWITCH: ABL_ANCHOR 1 (l. 1021; the cohort mean
               of A for every learner).
  K8  NOLOAD   working-memory overload on practice: gain x exp(-GAMMA_L overload) (l. 2892; GAMMA_L .6, l. 381), overload
               = load - capacity, capacity = 3 + .8 b + time (l. 1311), load falling with theta / L (elements(),
               chunked and automated elements). SWITCH: GAMMA_L 0.
  K9  NOQUIT   the dose of practice: a learner stops a sitting after a failure with quit_chance (ll. 3710-3727; applied
               l. 3132), and failures fall with prior. SWITCH: Q0 -30 (l. 749; the base logit, so quitting is ~0 for
               everyone; the error run and slot terms cannot lift a -30 logit above 1e-9).
  NO SWITCH (not run; proposals below):
  K10 START    the starting level proportional to k_tilde (l. 1345), so prior and L are one draw. No constant turns it
               off: START_SCALE scales both together, START_H 0 makes theta0 exactly proportional to k_tilde, and CEIL_B
               = CEIL_H = 0 removes the learner-level factor but leaves theta0 proportional to k_tilde per component.
  K11 PREP     prep alone (l. 2292), keeping the learner's own rate and own L: no constant (K4 is the nearest).
  NOT ACTIVE ON THE RELEASE BASE (listed, not run): XFER (transfer x headroom, l. 837 and _xfer), MEM_SAV (savings scaled
  S / L, l. 879), SLOPE_HET (per-learner slope multipliers, l. 445), CHUNK_1104; all 0 at REL. Considered and not a
  candidate: forgetting (decay toward max(theta0, FLOOR_FRAC peak), l. 2178, and G9's cap at L, l. 4087): it ties the
  floor, not the gain rate, to prior; the compensatory extra assigned practice below 55% accuracy (l. 3068) works the
  other way. No switch exists for either beyond NO_DECAY, which removes forgetting whole.
  ALL      every switch K1-K9 at once (beside; decides nothing, says whether the switchable set reaches the source).

THE INSTRUMENT: row 414's, unchanged (diag/row414_measurement.py, imported; its readout is called and its took is
extended with the switch constants). At each curriculum lesson (16 events a seed, N 1500) tests of the taught component
before its lesson and at the end of its 45-day block on deep copies; 32 same-day sittings of forms A and B, and 64
sittings with their own occasion draws (the error-free score), and the latent values.
  PRIMARY  configuration P (row 414): studies of 20 learners, same test (form A), the score whose PRE reliability is
           nearest .80, NG against the test maximum, uncorrected, per seed by DerSimonian-Laird random effects on Fisher
           z (SM3's RVE model with one effect a study); the mean over seeds with SE and I3 = mean +- 3 SE.
  BESIDE   T_EF (the error-free score, all learners); M_ABS, M_REL, M_REL_LESSON (latent, row 414's); GROUP_SM3 (each
           n-20 study split at its median prior, 10 and 10, NG per group from the group means with Gmax = 1 - T1 mean,
           d = (G_H - G_L) / SD, SD per SM3 eq. 6, r = d / sqrt(d^2 + a), a = (n1 + n2)^2 / (n1 n2), pooled as P,
           uncorrected: SM3 prints no correction); D1 the partial r(T_EF prior, NG | log L), D2 r(theta0, L), per event,
           Fisher-z mean (how much of the relation runs through L; descriptive).
  SHIFT    per cell, P(cell) - P(REL) paired over seeds, mean, SE, I3; the same for T_EF.

SEEDS: row 414's spent seeds (0-11, 13-20), every cell. Records under LDA_SCRATCH_DIR/row411/ (the session's scratch),
aggregates only in diag/out/row411/.

THE FLOOR (per cell unless said; a cell is read only when its own checks pass):
  FS0 INERT (global): on every seed the REL cell's final-world digest equals row 414's TREL record's (LDA_SCRATCH_DIR/
      row414/records/w414/edit/TREL). Fail: "ROW 411: FLOOR FAIL: NOT READ (FS0)" and nothing is read.
  FS1 ERROR-FREE RECOVERS THE PLANT (row 414 FS1 on the cell's own shape): synthetic plants rho in {+.30, 0, -.059,
      -.30}, the configuration-P pipeline on (tau0, g) within .02 of r_true for every rho, signs right at +-.30.
  FS2 THE PIPELINE RECOVERS WHAT THE MEASUREMENT PRODUCES (row 414 FS2): within .02 of the all-learner observed value.
  FS3 DIRECTION (row 414 FS3): observed readings ordered +.30 > 0 > -.30, each paired gap >= 3 SE.
  FS4 DERANGED CONTROL (family-matched: within each study of one event; row 414 FS4): |seed mean| <= .02.
  FS5 SWITCH ACTS: every seed's final-world digest differs from REL's (a switch that changes nothing is reported "INERT
      SWITCH" and not read as a null).
  FS6 POSITIVITY: P leaves out at most 5% of an event's learners (PRE = 1) and PRE has SD > .02 in every event; else the
      cell is "UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)".
  FS7 RELIABILITY REACHABLE: P's achieved PRE reliability, mean over events and seeds, in [.65, .90]; else
      "UNANSWERABLE AT THE SOURCE'S RELIABILITY".
  FS8 RESOLUTION: 3 SE of P <= .03 and 3 SE of the paired shift <= .03 (a shift of the size needed, about -.30 from REL
      to the CI's upper bound, is then seen by a factor of ten).
  FS9 TOOK: every record's took carries REL's values, G_UNANCHORED 1/8 and the cell's switch values; every other
      candidate constant at its world.py default.
  Failing FS1-FS5 or FS8-FS9: "ROW 411 <cell>: FLOOR FAIL: NOT READ (<checks>)".

THE VERDICTS (fixed here; on P's I3 against the source's 95% CI [-.150, .034]; signed throughout):
  per cell: "ROW 411 <cell> (<switch>): rNG <r> [I3 <lo>, <hi>]; SHIFT <d> [I3 <lo>, <hi>]: <FITS SIMONSMEIER'S CI |
    ABOVE SIMONSMEIER'S CI | BELOW SIMONSMEIER'S CI>; <MOVES rNG DOWN | MOVES rNG UP | NOT SEPARATED FROM REL>"
    FITS when I3 overlaps the CI; ABOVE when I3 lies entirely above .034; BELOW entirely below -.150. DOWN / UP when the
    shift's I3 excludes 0, by the sign of the shift.
  summary (single candidates K1-K9 only; ALL is beside):
    "ROW 411: NO SINGLE SWITCHABLE CANDIDATE BRINGS rNG INTO SIMONSMEIER'S CI; LARGEST DOWNWARD SHIFT <cell> <d>; ALL K1-K9
      TOGETHER <r> (<FITS | ABOVE | BELOW>)"
    "ROW 411: ONE CANDIDATE FITS: <cell>; SIDE EFFECTS IN STAGE B; NO RIVAL TEST"
    "ROW 411: <n> CANDIDATES FIT: <cells>; RIVAL TEST IN STAGE B"
  CAVEAT on every result: development evidence on spent seeds; row 414's instrument (the model's test of one component
  stands for the source's tests; reliability .80 justified from the source, not printed in it); one switch at a time on
  the release base; a switch removes a component, it does not propose a value; model changes are David's decisions.

STAGE B (registered here, run only if a candidate FITS; its code comes in an amendment written before any stage B
reading): for REL and each fitting cell, row 408's readouts and targets (diag/row408_constant_rivals.py: TGT on seeds
0-3, KA, SA1, W26E, W26B on 0-9, R30 on 0-5; its fifteen targets, sigmas and widenings) on the same clone.
  SIDE EFFECTS: per target, the paired shift from REL with SE; MOVES when |shift| >= row 408's K (3) SE; direction:
  TOWARD the target (|z| falls) or AWAY (|z| rises), and the shift's sign. Line: "ROW 411 <cell> SIDE EFFECTS: MOVES
  <target> <shift> (<TOWARD | AWAY>), ...; ADMISSIBLE | INADMISSIBLE (<row 408's A1-A3>)".
  RIVAL TEST (only if two or more fit; David's rule: rivals are run on one base and seeds and scored, not argued): rival_score.score over the families REL and each fitting cell, equal priors,
  row 408's fifteen targets plus SIMON on configuration P (David, 24 Nov: scored with the source's measurement built in), sigma
  .0469, 2000 paired seed bootstraps (rng 411); row 408's admissibility, positivity and verdict form with "ROW 411" in
  place of "ROW 408"; a plant check as row 410's FL8 before the score is read.

NOT READ (held-out check, as row 414): r(pre, post) and r(pre, post - pre) are never computed from PRE and POST; no test
right after a lesson; no patterns.py statistic; no holdout file is opened. No sealed data.

PRIORS (before any run; from rows 410 and 414's reports and the code above, nothing of this row seen). REL reproduces row
414's P +.334 (FS0 makes it the same records). Shifts of P: K1 RATEB0 -.08 [-.15, -.02]; K2 RATEV0 -.01 [-.03, +.01]; K3
RATECOM -.05 [-.15, +.03]; K4 CURRIC -.20 [-.40, -.05]; K5 RINT0 -.01 [-.03, 0]; K6 NOGROW -.05 [-.15, +.02]; K7 NOANCH
0 [-.03, +.03]; K8 NOLOAD -.04 [-.10, 0]; K9 NOQUIT -.02 [-.06, +.01]; ALL -.30 [-.50, -.10]. Verdict: "NO SINGLE
SWITCHABLE CANDIDATE BRINGS rNG INTO SIMONSMEIER'S CI" P .70; one fits (K4) P .25; two or more P .05. The relation
runs mostly through L: D2 r(theta0, L) above .9 and D1 (partial on log L) near 0 or negative. If so, the component that
remains is K10, the starting level drawn from the same k_tilde as L, which has no switch.

PROPOSALS (written now, for the main session to build if David decides; not built here):
  P1 START_RHO (K10): in build(), after k_tilde (l. 1344), the starting level drawn as theta0 = START_SCALE exp(START_RHO
     log k_tilde + sqrt(1 - START_RHO^2) (log k_tilde)' ) exp(START_H h), (log k_tilde)' an independent draw with log
     k_tilde's mean and SD per component on its own stream [seed, 4111]; START_RHO 1 is the code as it stands
     (byte-identical, no draw), 0 a starting level independent of L with the same marginal.
  P2 LESSON_PREP (K11): in lessons() (l. 2292) and _lesson_targeted (l. 2321), prep = L / mean L replaced by
     prep ** LESSON_PREP; 1 as it stands, 0 the own rate and own headroom kept with no L scaling.

COMPUTE AND PLACEMENT (local; 4 cores, 15 GB, the bash cgroup limit unset). Per job: row 414's W414 measured 55-58 s
(go log), peak under 1 GB. 11 cells x 20 seeds = 220 jobs, about 3.5 h core, about 55 min wall at 4 workers; records
about 2.5 MB a job, 550 MB. The analysis about 10 s a seed and cell. Launched detached with a tracked watcher, resumable
from the per-job records. Run from a git worktree at this file's commit, clone frozen there with row 414's files.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row411_prior_gain.py go [hours] | report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import row414_measurement as R414  # noqa: E402
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Readout  # noqa: E402
sys.path.remove(str(WM / "lab"))

REL = dict(RB.REL)
assert REL == R414.REL
SEEDS = R414.SEEDS
SIMON = R414.SIMON
CELLS = {
    "REL": {},
    "RATEB0": {"RATE_B": 0.0},
    "RATEV0": {"RATE_V": 0.0},
    "RATECOM": {"RATE_COMMON": 1},
    "CURRIC": {"CURRIC_LESSON": 1},
    "RINT0": {"R_INTRINSIC": 0.0},
    "NOGROW": {"ABL_GROWTH_COUP": 1},
    "NOANCH": {"ABL_ANCHOR": 1},
    "NOLOAD": {"GAMMA_L": 0.0},
    "NOQUIT": {"Q0": -30.0},
}
SINGLE = [c for c in CELLS if c != "REL"]
CELLS["ALL"] = {k: v for c in SINGLE for k, v in CELLS[c].items()}
CAND_KEYS = sorted({k for v in CELLS.values() for k in v})
W411 = Readout.custom("row411_prior_gain:world_readout", {"days": R414.DAYS}, name="w411")
OUT = HERE / "out" / "row411"
ROOT = R414._paths.scratch_root() / "row411"
ROW414_RECORDS = R414._paths.scratch_root() / "row414" / "records" / "w414" / "edit" / "TREL"
CACHE = ROOT / "cache"


# ------------------------------------------------------------------------------------------------ job side
def world_readout(root, spec, seed, params):
    import world as W
    r = R414.world_readout(root, spec, seed, params)
    r["stats"]["took"].update({k: getattr(W, k) for k in CAND_KEYS})
    return r


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.remove(str(WM / "lab"))
    return CL.Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=R414.FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    for c, s in CELLS.items():
        L.add_spec("C" + c, {"set": {**REL, **s}})
    return L


def jobs(L):
    return [L.job(W411, "edit", "C" + c, s, pythonpath=[str(HERE), str(WM / "lab")]) for c in CELLS for s in SEEDS]


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = setup()
    r = L.run(jobs(L), workers=int(os.environ.get("R411_WORKERS", "4")), deadline=deadline, nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    if r.get("failed"):
        raise SystemExit("jobs failed")
    print("jobs done" if r["left"] == 0 else "chunk ended; run go again", flush=True)


# ----- per seed statistics
def group_sm3(S):
    """SM3 eqs. 3-8 on each configuration-P study (median split 10 / 10), pooled as P; uncorrected."""
    import numpy as np
    z_all, v_all = [], []
    for d in S.e:
        R = S.pick(d, R414.PRIMARY_T)
        pre, post = S.score(d["A0"], R), S.score(d["A1"], R)
        idx = R414.partition(S.seed, d, 20, "random")
        for row in idx:
            x, y = pre[row], post[row]
            o = np.argsort(x, kind="stable")
            h = len(x) // 2
            lo, hi = o[:h], o[-h:]
            m1 = np.array([x[lo].mean(), x[hi].mean()])
            m2 = np.array([y[lo].mean(), y[hi].mean()])
            gmax = 1.0 - m1
            if (gmax <= 0).any():
                continue
            G = (m2 - m1) / gmax
            sl, sh = x[lo].std(ddof=1) / gmax[0], x[hi].std(ddof=1) / gmax[1]
            sd = math.sqrt(((h - 1) * sl * sl + (h - 1) * sh * sh) / (2 * h - 2))
            if sd <= 0:
                continue
            dd = (G[1] - G[0]) / sd
            r = dd / math.sqrt(dd * dd + (2 * h) ** 2 / (h * h))
            z_all.append(math.atanh(max(-0.999999, min(0.999999, r))))
            v_all.append(1 / (2 * h - 3))
    return R414.re_pool(np.asarray(z_all), np.asarray(v_all))[0]


def diag_L(S):
    """D1 partial r(T_EF prior, NG | log L); D2 r(theta0, L); per event, Fisher-z mean."""
    import numpy as np
    d1, d2 = [], []
    for d in S.e:
        e0, e1 = d["EF0"] / (R414.NI * R414.EF_M), d["EF1"] / (R414.NI * R414.EF_M)
        o, g = R414.ng(e0, e1)
        lL = np.log(d["L"])
        X = np.column_stack([np.ones(o.sum()), lL[o]])
        rx = e0[o] - X @ np.linalg.lstsq(X, e0[o], rcond=None)[0]
        ry = g[o] - X @ np.linalg.lstsq(X, g[o], rcond=None)[0]
        d1.append(R414.corr(rx, ry))
        d2.append(R414.corr(d["th0"], d["L"]))
    return R414.zmean(d1), R414.zmean(d2)


def seed_stats(rec):
    import numpy as np
    S = R414.Seed(rec)
    p = R414.pooled(S, R414.CFG_P)
    out = {"seed": S.seed, "digest": rec["digest"], "took": rec["stats"]["took"], "P": p["r"],
           "dropped": p["dropped"], "left_out": p["left_out"]}
    out.update(R414.model_setting(S))
    out["GROUP_SM3"] = group_sm3(S)
    out["D1_partial_logL"], out["D2_r_theta0_L"] = diag_L(S)
    out["syn"] = {f"{rho:+.3f}": R414.synthetic(S, rho, j) for j, rho in enumerate(R414.SYN_RHO)}
    out["derange"] = R414.pooled(S, R414.CFG_P, derange=True)["r"]
    lo_sh, sd_min, rels = 0.0, 1.0, []
    for d in S.e:
        R = S.pick(d, R414.PRIMARY_T)
        x, _, o, rx, _ = R414.design_scores(d, R, "same")
        lo_sh = max(lo_sh, float((~o).mean()))
        sd_min = min(sd_min, float(x.std()))
        rels.append(rx)
    out["pos"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd_min, "mean_rel": float(np.mean(rels))}
    return out


def _seed_job(args):
    path = args
    return seed_stats(json.loads(Path(path).read_text()))


def cell_stats(L, cell):
    """Per seed statistics of one cell, cached under ROOT/cache (keyed by the records' digests)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cp = CACHE / f"{cell}.json"
    paths = [L.record_path(W411, "edit", "C" + cell, s) for s in SEEDS]
    missing = [str(p) for p in paths if not p.exists()]
    assert not missing, f"missing records: {missing[:3]}"
    for p in paths:
        assert json.loads(p.read_text()).get("ok"), f"failed record {p}"
    if cp.exists():
        c = json.loads(cp.read_text())
        if [x["seed"] for x in c] == list(SEEDS):
            return c
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(int(os.environ.get("R411_WORKERS", "4"))) as ex:
        c = list(ex.map(_seed_job, [str(p) for p in paths]))
    cp.write_text(json.dumps(R414._slim(c)))
    return c


# ----- floor and readings
def cell_floor(c, rel_c):
    import numpy as np
    res, ok = {}, {}
    f1, f2 = {}, {}
    for s in c[0]["syn"]:
        m = {k: float(np.mean([x["syn"][s][k] for x in c])) for k in c[0]["syn"][s]}
        g1 = abs(m["pipe_true"] - m["r_true"]) <= 0.02 and (abs(float(s)) < 0.3 or np.sign(m["pipe_true"]) == np.sign(float(s)))
        f1[s] = {"r_true": m["r_true"], "pipe_true": m["pipe_true"], "pass": bool(g1)}
        f2[s] = {"obs_all": m["obs_all"], "pipe_obs": m["pipe_obs"], "pass": abs(m["pipe_obs"] - m["obs_all"]) <= 0.02}
    res["FS1"], ok["FS1"] = f1, all(x["pass"] for x in f1.values())
    res["FS2"], ok["FS2"] = f2, all(x["pass"] for x in f2.values())
    gaps = {}
    for hi, lo in (("+0.300", "+0.000"), ("+0.000", "-0.300")):
        dd = np.asarray([x["syn"][hi]["pipe_obs"] - x["syn"][lo]["pipe_obs"] for x in c])
        m, se = float(dd.mean()), float(dd.std(ddof=1) / math.sqrt(len(dd)))
        gaps[f"{hi} - {lo}"] = {"diff": m, "se": se, "pass": m > 0 and m >= 3 * se}
    res["FS3"], ok["FS3"] = gaps, all(g["pass"] for g in gaps.values())
    der = R414.agg([x["derange"] for x in c])
    res["FS4"], ok["FS4"] = {"mean": der["mean"], "se": der["se"]}, abs(der["mean"]) <= 0.02
    if rel_c is not c:
        same = [x["seed"] for x, y in zip(c, rel_c) if x["digest"] == y["digest"]]
        res["FS5"], ok["FS5"] = {"seeds_equal_to_REL": same}, not same
    lo_sh = max(x["pos"]["max_left_out_share"] for x in c)
    sd = min(x["pos"]["min_pre_sd"] for x in c)
    res["FS6"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd, "pass": lo_sh <= 0.05 and sd > 0.02}
    mrel = float(np.mean([x["pos"]["mean_rel"] for x in c]))
    res["FS7"] = {"mean_rel": mrel, "pass": 0.65 <= mrel <= 0.90}
    a = R414.agg([x["P"] for x in c])
    f8 = {"three_se_P": 3 * a["se"]}
    good8 = 3 * a["se"] <= 0.03
    if rel_c is not c:
        sh = R414.agg([x["P"] - y["P"] for x, y in zip(c, rel_c)])
        f8["three_se_shift"] = 3 * sh["se"]
        good8 = good8 and 3 * sh["se"] <= 0.03
    res["FS8"], ok["FS8"] = f8, good8
    res["ok"] = ok
    return res


def took_ok(c, cell):
    import numpy as np
    want = {**REL, **CELLS[cell]}
    bad = []
    for x in c:
        t = x["took"]
        if abs(t["G_UNANCHORED"] - 1 / 8) > 1e-12 or any(t[k] != v for k, v in want.items()):
            bad.append(x["seed"])
    return bad


def defaults_ok(cells_stats):
    """FS9's second half: a constant a cell does not set reads the same in that cell as in REL."""
    bad = []
    rel_t = cells_stats["REL"][0]["took"]
    for cell, c in cells_stats.items():
        for k in CAND_KEYS:
            if k not in CELLS[cell] and c[0]["took"][k] != rel_t[k]:
                bad.append((cell, k))
    return bad


def place(a):
    lo, hi = SIMON[1], SIMON[2]
    if a["I3"][1] >= lo and a["I3"][0] <= hi:
        return "FITS SIMONSMEIER'S CI"
    return "ABOVE SIMONSMEIER'S CI" if a["I3"][0] > hi else "BELOW SIMONSMEIER'S CI"


def moves(sh):
    if sh["I3"][0] <= 0 <= sh["I3"][1]:
        return "NOT SEPARATED FROM REL"
    return "MOVES rNG DOWN" if sh["mean"] < 0 else "MOVES rNG UP"


def switch_text(cell):
    return ", ".join(f"{k} {v:g}" for k, v in CELLS[cell].items()) or "release base"


def report():
    import numpy as np
    L = lab()
    out = {"cells": {}, "caveat": CAVEAT}
    cs = {c: cell_stats(L, c) for c in CELLS}
    rel_c = cs["REL"]
    f0 = {}
    for x in rel_c:
        p = ROW414_RECORDS / f"seed{x['seed']}.json"
        f0[x["seed"]] = (json.loads(p.read_text())["digest"] == x["digest"]) if p.exists() else None
    out["FS0"] = {"seeds": f0, "pass": all(v is True for v in f0.values()) and len(f0) == len(SEEDS)}
    dflt = defaults_ok(cs)
    out["FS9_defaults"] = {"bad": dflt}
    if not out["FS0"]["pass"]:
        out["verdict"] = "ROW 411: FLOOR FAIL: NOT READ (FS0)"
        return _write(out)
    lines = {}
    for cell, c in cs.items():
        fl = cell_floor(c, rel_c)
        bad = took_ok(c, cell) + [k for (cc, k) in dflt if cc == cell]
        fl["FS9"], fl["ok"]["FS9"] = {"bad": bad}, not bad
        o = {"floor": fl, "switch": switch_text(cell)}
        if not fl["FS6"]["pass"]:
            o["line"] = f"ROW 411 {cell} ({o['switch']}): UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)"
        elif not fl["FS7"]["pass"]:
            o["line"] = f"ROW 411 {cell} ({o['switch']}): UNANSWERABLE AT THE SOURCE'S RELIABILITY"
        elif not all(fl["ok"].values()):
            o["line"] = (f"ROW 411 {cell} ({o['switch']}): FLOOR FAIL: NOT READ ("
                         + ", ".join(k for k, v in fl["ok"].items() if not v) + ")")
            if not fl["ok"].get("FS5", True):
                o["line"] += "; INERT SWITCH"
        else:
            keys = ("P", "T_EF", "M_ABS", "M_REL", "M_REL_LESSON", "T_P", "GROUP_SM3", "D1_partial_logL", "D2_r_theta0_L")
            o["readings"] = {k: R414.agg([x[k] for x in c]) for k in keys}
            a = o["readings"]["P"]
            if cell == "REL":
                o["line"] = (f"ROW 411 REL (release base): rNG {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}]: "
                             f"{place(a)}")
            else:
                sh = R414.agg([x["P"] - y["P"] for x, y in zip(c, rel_c)])
                o["shift"] = sh
                o["shift_T_EF"] = R414.agg([x["T_EF"] - y["T_EF"] for x, y in zip(c, rel_c)])
                o["shift_GROUP_SM3"] = R414.agg([x["GROUP_SM3"] - y["GROUP_SM3"] for x, y in zip(c, rel_c)])
                o["place"], o["moves"] = place(a), moves(sh)
                o["line"] = (f"ROW 411 {cell} ({o['switch']}): rNG {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, "
                             f"{a['I3'][1]:+.3f}]; SHIFT {sh['mean']:+.3f} [I3 {sh['I3'][0]:+.3f}, {sh['I3'][1]:+.3f}]: "
                             f"{place(a)}; {moves(sh)}")
            o["mean_left_out"] = float(np.mean([x["left_out"] for x in c]))
        out["cells"][cell] = o
        lines[cell] = o["line"]
    read = [c for c in SINGLE if "shift" in out["cells"][c]]
    fits = [c for c in read if out["cells"][c]["place"] == "FITS SIMONSMEIER'S CI"]
    if not fits:
        if read:
            low = min(read, key=lambda c: out["cells"][c]["shift"]["mean"])
            al = out["cells"]["ALL"]
            allp = (f"{al['readings']['P']['mean']:+.3f} ({al['place'].split(' ')[0]})" if "readings" in al
                    else "NOT READ")
            out["verdict"] = (f"ROW 411: NO SINGLE SWITCHABLE CANDIDATE BRINGS rNG INTO SIMONSMEIER'S CI; LARGEST DOWNWARD "
                              f"SHIFT {low} {out['cells'][low]['shift']['mean']:+.3f}; ALL K1-K9 TOGETHER {allp}")
        else:
            out["verdict"] = "ROW 411: NO CANDIDATE READ"
    elif len(fits) == 1:
        out["verdict"] = f"ROW 411: ONE CANDIDATE FITS: {fits[0]}; SIDE EFFECTS IN STAGE B; NO RIVAL TEST"
    else:
        out["verdict"] = f"ROW 411: {len(fits)} CANDIDATES FIT: {', '.join(fits)}; RIVAL TEST IN STAGE B"
    out["fits"] = fits
    out["lines"] = lines
    return _write(out)


CAVEAT = ("development evidence on spent seeds; row 414's instrument (the model's test of one component stands for the "
          "source's tests; reliability .80 justified from the source, not printed in it); one switch at a time on the "
          "release base; a switch removes a component, it does not propose a value; model changes are David's decisions")


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(R414._slim(out), indent=1, sort_keys=True, default=float))
    md = ["# Row 411: which component makes learners who start ahead gain more", "", out["verdict"], ""]
    if "FS0" in out:
        md += [f"FS0 (REL equals row 414's records): {'PASS' if out['FS0']['pass'] else 'FAIL'}", ""]
    for cell, o in out.get("cells", {}).items():
        md.append(f"- {o['line']}")
        if "readings" in o:
            r = o["readings"]
            md.append("  - beside: " + "; ".join(f"{k} {r[k]['mean']:+.3f}" for k in
                                                  ("T_EF", "M_ABS", "M_REL", "GROUP_SM3", "D1_partial_logL", "D2_r_theta0_L")))
            if "shift_T_EF" in o:
                md.append(f"  - shift of T_EF {o['shift_T_EF']['mean']:+.3f} (SE {o['shift_T_EF']['se']:.3f})")
    md += ["", "Caveat: " + out["caveat"]]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md), flush=True)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else 3)
    elif cmd == "report":
        report()
    else:
        raise SystemExit("go [hours] | report")
