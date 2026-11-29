"""
work queue row 414 (David, 24 Nov 2026): Simonsmeier et al. (2022)'s measurement replicated in the model, and the
difference between it and the model's own setting read as information. The paper is a reference point, not a target to
copy (David: "Replicate the findings with a configuration like the paper's (eg with 20 students and pretest set as
described) and then use the difference between that and the current setting as information. There may be other reasons
to set prior learning at the learner's maximum that the author of the paper hadn't considered."). Committed alone before
any run of it; amendments are separate commits made before the result they affect is read. DEVELOPMENT EVIDENCE ON SPENT
SEEDS. NO MODEL CONSTANT CHANGES: every job runs the release base as it stands (G_UNANCHORED at its default 1/8); nothing
in world.py, patterns.py, the target registry or release_base.py is edited; a proposal is not an adoption.

THE SOURCE, read for this row on 24 Nov 2026 (record: diag/SOURCE-CHECKS.md, "Row 414"). Simonsmeier, B. A., Flaig, M.,
Deiglmayr, A., Schalk, L., & Schneider, M. (2022). Domain-specific prior knowledge and learning: A meta-analysis.
Educational Psychologist, 57(1), 31-54. doi:10.1080/00461520.2021.1939700. The publisher's PDF (online-first pagination;
journal page = online page + 30; pages below are journal pages) from the last author's Trier page, and Supplementary
Table S1 (file sm4700, supplied by David). Neither is committed.
  ESTIMATE. rNG -.059, 95% CI [-.150, .034], 69 studies, 697 effects, tau2 .120, I2 96.94 (Table 2; Table S1 "Overall").
  GAIN. NG = (posttest - pretest) / (scale maximum - pretest) (p. 34; p. 38 for group designs).
  PRIOR. An objective test of domain-specific knowledge (p. 36, inclusion criterion 1); no per-learner rescaling.
  POOLING (p. 39). Every r Fisher z-transformed; corrected for measurement error "only when the original studies reported
    the reliabilities of the measures" (Schmidt & Hunter 2015 p. 112); a dichotomised prior corrected for the lost
    variance (Schmidt & Hunter p. 134); corrected values winsorised; dependent effects by robust variance estimation
    (Hedges, Tipton & Johnson 2010), random-effects models, weighted least squares, robumeta. The equations are in SM3,
    which was not available (the publisher's supplement page refused the request: HTTP 403); the formulas below are
    robumeta's correlated-effects model as published, which with one effect per study is the usual random-effects mean.
  GROUP DESIGNS (pp. 38-39). From group means and SDs, NG per group, the group difference as Cohen's d, converted to r.
  SAME OR DIFFERENT TEST (Table S1, rNG): same test for prior knowledge and learning outcome j 61, k 262, -.094 [-.195,
    .010]; different j 19, k 435, .067 [-.037, .169] (moderator ns, R2 .035). Study design: group differences j 34, k
    122, -.036 [-.200, .129]; individual differences j 23, k 551, -.051 [-.187, .088].
  SAMPLE SIZE. NOT READABLE FROM TABLE S1: S1 is a moderator table (j, k, pooled r, tau2, I2 per level) with no per-study
    n. The article gives only the whole database: 493 studies, 685 independent samples, 126,050 participants (p. 39), a
    mean of 184 per sample across all analyses, not for the 69 rNG studies. SM1 (the study list) was not available. So
    the primary n is David's example, 20, and n 50 and n 184 (the database mean) are sensitivities.
  RELIABILITY. NOT PRINTED: neither the article nor S1 gives the studies' reliabilities. A range justified from the source:
    (a) the source argues its knowledge measures "did not suffer from high degrees of random measurement error (i.e., low
    reliability)" because rP was strong (p. 48); (b) Table S1's same-test correlation of prior with posttest knowledge,
    rP+ .642 [.614, .668], bounds a same-test reliability from below under classical test theory (an observed r between
    two administrations cannot exceed the geometric mean of their reliabilities), so about .65. The upper end, .90, is a
    convention for a long knowledge test, not a number from the source. Registered range .65-.90, primary .80 (the
    middle). The source value rP+ is used only as this bound; no model r(pre, post) is computed here (below).

THE MODEL'S TESTS. Row 410's instrument: at each curriculum lesson (days 0, 45, 90, 135; one component k per taught
domain d; 16 events a seed, N 1500) the world is deep-copied just before the lesson (PRE) and just before the next lesson
(the end of the component's block; the last at the end of day 179) (POST), and tests of component k alone are sat on the
copy (world.test_score(w, d, n_items 20, comps [k], form, fmt "cr")), proportion correct, scale maximum 1. Copies are
discarded (FS5). On each copy:
  A   32 sittings of form A on the copy's own day (the day's occasion draw shared, as in one sitting of a real test),
      summed in blocks of 1, 1, 2, 4, 8, 16 sittings; a score of R sittings (R in 1, 2, 4, 8, 16, 32) is the mean of the
      first blocks totalling R, i.e. a test of 20 R items.
  B   the same on a second form B (the different-test design).
  EF  the error-free test score: 64 sittings of form A, each with its own occasion draw (test_score's occ_cal set to a
      day no calendar reaches: 5,000,000 + 1000 q + j at PRE, 6,000,000 + 1000 q + j at POST), so both the item error
      and the transient occasion state average out. A measurement design only; no constant changes.
  and the latent values: theta of k before the lesson (th0), right after it (th1), at POST (thE), and the learner's
  limit L at the lesson.
RELIABILITY OF A SCORE (per event, over the event's 1500 learners, on the PRE copy): R 1 corr(block 1, block 2); R 2
corr(blocks 1-2, block 3); R 4 corr(blocks 1-3, block 4); R 8 corr(blocks 1-4, block 5); R 16 corr(blocks 1-5, block 6);
R 32 Spearman-Brown from R 16. These are parallel forms sat on one occasion, the analogue of the internal consistency a
study reports. For a target reliability t, each event takes the R whose form-A PRE reliability is nearest t (the same R
for A and B, PRE and POST).

ARM 1, PAPER-STYLE (the source's measurement, in the model as it stands).
  PRIMARY CONFIGURATION P: studies of n 20 learners drawn at random from the event's cohort (a random partition of the
  1500 into 75 disjoint studies; stream [seed, 4141, day, c, n]); one pretest and one posttest on the SAME form A; the
  score of R sittings at target reliability .80; NG = (POST - PRE) / (1 - PRE) against the test maximum, a learner with
  PRE = 1 left out of its study (counted); the study's Pearson r(PRE, NG) (a study with fewer than 4 learners left or no
  variance is dropped, counted); UNCORRECTED (the share of the source's studies corrected is not known, and a correction
  only rescales); pooled per seed by random effects on Fisher z (DerSimonian-Laird tau2, weights 1 / (v + tau2), v =
  1 / (n - 3)), back-transformed. The reading is the mean over seeds of the pooled r, with SE over seeds and
  I3 = mean +- 3 SE.
  SENSITIVITIES (each a full pipeline on the same studies, deciding nothing): reliability .65 and .90; the model's native
  study test (R 1, one 20-item sitting); n 50 and n 184; n 20 drawn from one intact class (20 of its 25); DIFFERENT TEST
  (prior from form A at PRE, NG from form B at PRE and POST, the same R); CORRECTED for unreliability (r / sqrt(rel_x
  rel_y), rel_x the prior measure's and rel_y the posttest measure's event reliability at that R, winsorised to +-.999,
  v / (rel_x rel_y)); GROUP DESIGN (each n-20 study split at its median prior, 10 and 10; Cohen's d of individual NG
  between the halves, pooled SD; r = d / sqrt(d^2 + 4); corrected for the median split by / .798 (Schmidt & Hunter's
  dichotomisation factor), v / .798^2; the individual-NG form is a reading of p. 38, SM3 not read).
  BESIDE, A META-ANALYSIS OF 69 STUDIES: 2000 draws (rng 414) of 69 studies from all seeds' configuration-P studies,
  each pooled as above with a robust (sandwich) SE, small-sample factor m / (m - 1), and a t(68) 95% interval; reported:
  the median pooled r, the median interval, the share of draws whose interval overlaps the source's CI, the median I2.

ARM 2, THE MODEL'S OWN SETTING (all 1500 learners of each event, no sampling; per event r, Fisher-z mean over the 16
events, mean over seeds with SE):
  M_REL_LESSON  r(th0 / L, (th1 - th0) / (L - th0)): prior relative to the learner's maximum, gain relative to it, latent,
                read at the lesson (row 26b's and row 410's lat_r_share; reported beside row 410's value).
  M_REL         the same with thE: at the end of the block, the timing of the tests. THE MODEL-SETTING READING.
  M_ABS         r(th0, (thE - th0) / (Lmax - th0)), Lmax the event's largest L: absolute prior, common maximum, latent.
  T_EF          r(EF_PRE, NG of EF): the error-free score on the test's scale, absolute, test maximum.
  T_DAY         r(PRE, NG) with all 32 same-day sittings: item error nearly gone, the occasion state kept.
  T_P           r(PRE, NG) at configuration P's R, all learners: configuration P without the n-20 sampling and pooling.

THE DIFFERENCE, DECOMPOSED (each a paired difference over seeds, with its SE; the chain from the model's setting to the
paper's measurement): timing M_REL - M_REL_LESSON; mapping (relative prior and the learner's maximum -> absolute prior and
a common maximum) M_ABS - M_REL; test scale T_EF - M_ABS; occasion (transient) error T_DAY - T_EF; item error at the
source's reliability T_P - T_DAY; sample size and pooling P - T_P. MEASUREMENT = P - T_EF (occasion + item error + sample
size and pooling, the part a better instrument removes). Branches off P: same test (P - DIFFERENT TEST), correction
(CORRECTED - P), reliability (rel .65 and .90 - P), n (n 50, n 184 - P), class sampling, group design. Beside, the
source's own same-minus-different test difference, -.094 - .067 = -.161, against the model's P - DIFFERENT TEST. And the
source net of the measurement, -.059 - MEASUREMENT: what the source's error-free value would be if the model's
measurement artifact transferred (an assumption: it rests on the model's true-score spread).

THE FLOOR (nothing is read unless all pass: "ROW 414: FLOOR FAIL: NOT READ (<checks>)"; FS6 or FS7 failing gives the
UNANSWERABLE line instead). Synthetic plants on the model's shape, per seed and event: true scores tau0 = clip(EF_PRE,
0, .99), a planted normalised gain g = clip(.30 + .10 (rho z + sqrt(1 - rho^2) e), 0, 1), z standardised tau0, e normal
(stream [seed, 4142, day, c, j]); tau1 = tau0 + g (1 - tau0); observed scores Binomial(20 R, tau) / (20 R) at the
event's configuration-P R; rho in {+.30, 0, -.059, -.30}.
  FS1 ERROR-FREE RECOVERS THE PLANT: the configuration-P pipeline (n 20 studies, pooled) on (tau0, g) is within .02 of
      r_true = r(tau0, g) (Fisher-z mean over events, all learners) for every rho, seed means; sign right at +-.30.
  FS2 THE PIPELINE RECOVERS WHAT THE MEASUREMENT PRODUCES: on the observed scores, the pipeline is within .02 of the
      same-measurement all-learner value (r(PRE_obs, NG_obs) over all 1500, Fisher-z mean over events) for every rho.
  FS3 DIRECTION AND DETECTION: the pipeline's observed readings order +.30 > 0 > -.30, each paired gap over seeds at least
      3 SE.
  FS4 DERANGED CONTROL (real records, configuration P): NG paired with the PRE of another learner of the same study
      through a derangement (stream [seed, 4143, day, c]); |seed mean of the pooled r| <= .02.
  FS5 INERT: on seeds 0-9 the final-world digest equals row 410's W410 REL record's, seed by seed (world.py is unchanged
      between row 410's amendment-2 clone and this branch's base).
  FS6 POSITIVITY: configuration P leaves out at most 5% of an event's learners (PRE = 1) and PRE has SD > .02 in every
      event; else "ROW 414: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)".
  FS7 RELIABILITY REACHABLE: configuration P's achieved PRE reliability, mean over events and seeds, lies in [.65, .90];
      else "ROW 414: UNANSWERABLE AT THE SOURCE'S RELIABILITY (THE MODEL'S TEST CANNOT BE SET IN ITS RANGE)".
  FS8 RESOLUTION: 3 SE of configuration P <= .03.
  FS9 TOOK: every record's took carries REL and G_UNANCHORED 1/8.

THE VERDICT (fixed here; on configuration P's I3 against the source's 95% CI [-.150, .034]):
  "ROW 414 PAPER-STYLE (n 20, same test, reliability .80, uncorrected, random effects): rNG <r> [I3 <lo>, <hi>]: <V>"
  with <V> exactly one of
    "MODEL CONSISTENT WITH SOURCE UNDER ITS MEASUREMENT"  (I3 overlaps the CI)
    "MODEL ABOVE SOURCE UNDER ITS MEASUREMENT"           (I3 entirely above .034)
    "MODEL BELOW SOURCE UNDER ITS MEASUREMENT"           (I3 entirely below -.150)
  and the sensitivities get the same line with their own label (deciding nothing). DIRECTION: "ROW 414 MEASUREMENT
  (P - T_EF): <d> [I3 <lo>, <hi>]: THE SOURCE'S MEASUREMENT MOVES rNG DOWN | UP | NOT SEPARATED FROM ZERO" (I3 clear of
  zero for DOWN or UP). MODEL SETTING: "ROW 414 MODEL SETTING (theta / L, latent, end of block): rNG <r> [I3 ..]: INSIDE |
  ABOVE | BELOW THE SOURCE'S CI".
  CAVEAT on every result: development evidence on spent seeds; the model's test of one component stands for the
  source's knowledge tests; the reliability range is justified from the source, not printed in it; the model's studies
  are homogeneous (one world), so the source's I2 is not reproduced and is not a target here.

NOT READ (held-out check, from targets.yaml's roles; holdout files not opened): r(pre, post) and r(pre, post - pre) are
the statistics of held-out pattern targets (P8_pre_post, P8_pre_gain), so neither is computed from PRE and POST; no test
right after a lesson (its observable belongs to a held-out target); no patterns.py statistic. Disclosed: the source's rP+
.642 enters only as the reliability bound above.

PRIORS (before any run; from rows 26b and 410's committed reports): T_EF about +.42 (row 410's S_rel +.398 kept the
occasion state, which pulls it down); M_REL_LESSON about -.08 (row 410 -.081); M_REL at the end of the block about -.05;
M_ABS about +.35; native R 1 about +.22 (row 410's S_obs +.228); configuration P about +.30, so "MODEL ABOVE SOURCE UNDER
ITS MEASUREMENT" with P .85, CONSISTENT .13, BELOW .02; MEASUREMENT about -.12 (DOWN, P .9); different test above same
test by .05-.15; correction raises |r|; n moves P by less than .02. The largest part of the chain is the mapping
(relative to absolute, +.3 to +.45), not the measurement.

COMPUTE AND PLACEMENT (local; 4 cores, 15 GB). Per job: row 410's W410 took 45 s with 2 x 64 sittings an event; here 2 x
128 sittings an event, about 60-75 s, peak about 700 MB. 20 spent seeds (0-11, 13-20) = one readout x 20 jobs, about
25 min core, 7 min wall at 4 workers. Run from a git worktree at this file's commit, clone frozen there with
release_base.py and row 410's amendment-2 files (targets_files.py and the split target yaml files). Records (compressed
per-learner arrays, about 1-2 MB a seed) under LDA_SCRATCH_DIR/row414/; aggregates only in diag/out/row414/.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row414_measurement.py go [hours] | floor | report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import base64  # noqa: E402
import copy  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402,E702
REPO = layout.repo(WM)
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402
sys.path.remove(str(WM))
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Readout  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

REL = dict(RB.REL)
DAYS = 180
NI = 20
BLOCKS = (1, 1, 2, 4, 8, 16)  # 32 same-day sittings
RS_ = (1, 2, 4, 8, 16, 32)
EF_M = 64
OCC_BASE = {"pre": 5_000_000, "post": 6_000_000}
SEEDS = tuple(s for s in range(21) if s != 12)
INERT_SEEDS = tuple(range(10))
SIMON = (-0.059, -0.150, 0.034)
SAME_DIFF_SOURCE = (-0.094, 0.067)
REL_T = {"rel65": 0.65, "rel80": 0.80, "rel90": 0.90}
PRIMARY_T = "rel80"
SYN_RHO = (0.30, 0.0, -0.059, -0.30)
SPLIT = 0.798  # Schmidt & Hunter: attenuation of r by a median split
N_META, M_META, META_SEED = 2000, 69, 414
RO = Readout.custom("row414_measurement:world_readout", {"days": DAYS}, name="w414")
OUT = HERE / "out" / "row414"
FILES = [f"{layout.MODEL_REL}/{f}" for f in ("release_base.py", "targets_files.py", "targets.yaml", "targets-2.yaml",
                                              "targets-3.yaml")]  # row 410's amendment 2
ROOT = _paths.scratch_root() / "row414"
ROW410_RECORDS = _paths.scratch_root() / "row410-a2" / "records" / "w410-a1" / "edit" / "TREL"


# ------------------------------------------------------------------------------------------------ job side
def _form(seed, k, b=0):
    return 41_000_000 + 1_000_000 * b + 10_000 * int(seed) + int(k)  # row 410's forms


def _pack(d):
    import numpy as np
    bio = io.BytesIO()
    np.savez_compressed(bio, **d)
    return base64.b64encode(bio.getvalue()).decode()


def _unpack(s):
    import numpy as np
    with np.load(io.BytesIO(base64.b64decode(s))) as z:
        return {k: z[k] for k in z.files}


def world_readout(root, spec, seed, params):
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    sets = dict(spec.get("set", {}))
    for k, v in sets.items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, v)
        assert getattr(W, k) == v, k
    assert all(sets.get(k) == v for k, v in REL.items()), "W414 runs on the release base only"
    RB.assert_module(W)
    assert W.N_LEARNERS == 1500
    days = int(params["days"])
    w = W.build(seed)
    taught = list(W.TAUGHT)
    events, pending = [], []
    orig = W.lessons
    edges = np.cumsum((0,) + BLOCKS)

    def blocks(wc, d, k, form):
        xs = np.asarray([W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr") for _ in range(edges[-1])])
        cnt = np.rint(xs * NI).astype(np.int32)
        return np.stack([cnt[a:b].sum(0) for a, b in zip(edges[:-1], edges[1:])]).astype(np.int16)

    def ef(wc, d, k, form, base):
        xs = [W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr", occ_cal=base + j) for j in range(EF_M)]
        return np.rint(np.sum(np.asarray(xs), 0) * NI).astype(np.int16)

    def measure(w_, ks, q, when):
        wc = copy.deepcopy(w_)
        Lf = wc.limit()
        out = []
        for d, k in zip(taught, ks):
            out.append({"A": blocks(wc, d, k, _form(seed, k)), "B": blocks(wc, d, k, _form(seed, k, 1)),
                        "EF": ef(wc, d, k, _form(seed, k), OCC_BASE[when] + 1000 * q),
                        "th": wc.theta[:, k].astype(np.float32), "L": Lf[:, k].astype(np.float32)})
        return out

    def close(w_):
        while pending:
            e = pending.pop()
            e["post"] = measure(w_, e["ks"], e["q"], "post")
            events.append(e)

    def lessons_cap(w_, *a, **k):
        if a or k or w_.day % W.DAYS_PER_COMP or w_.day // W.DAYS_PER_COMP >= W.PER_DOMAIN:
            return orig(w_, *a, **k)
        close(w_)  # the previous component's block ends here, before this lesson
        q = w_.day // W.DAYS_PER_COMP
        ks = [W.comp(d, q) for d in taught]
        pre = measure(w_, ks, q, "pre")
        r = orig(w_)
        pending.append({"day": int(w_.day), "q": int(q), "ks": ks, "pre": pre,
                        "th1": w_.theta[:, ks].astype(np.float32).copy()})
        return r

    W.lessons = lessons_cap
    for _ in range(days):  # row 26b's and row 410's loop, goals call included, so the digest is comparable
        allx = np.arange(w.theta.shape[0])
        for d in taught:
            W.goals(w, allx, d)
        W.school_day(w)
    close(w)
    W.lessons = orig
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned}
    arr = {"cls": np.asarray(w.cls, np.int16)}
    meta = []
    i = 0
    for e in sorted(events, key=lambda x: x["day"]):
        for c in range(len(e["ks"])):
            p, s = e["pre"][c], e["post"][c]
            for nm, v in (("A0", p["A"]), ("B0", p["B"]), ("EF0", p["EF"]), ("A1", s["A"]), ("B1", s["B"]),
                          ("EF1", s["EF"]), ("th0", p["th"]), ("L", p["L"]), ("th1", e["th1"][:, c]), ("thE", s["th"])):
                arr[f"e{i}_{nm}"] = v
            meta.append({"i": i, "day": e["day"], "c": c, "k": int(e["ks"][c])})
            i += 1
    stats = {"took": {k: getattr(W, k) for k in list(REL) + ["G_UNANCHORED"]}, "days": days, "events": meta,
             "arrays": _pack(arr)}
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.remove(str(WM / "lab"))
    return CL.Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    L.add_spec("TREL", {"set": dict(REL)})
    return L


def jobs(L):
    return [L.job(RO, "edit", "TREL", s, pythonpath=[str(HERE), str(WM / "lab")]) for s in SEEDS]


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = setup()
    r = L.run(jobs(L), workers=int(os.environ.get("R414_WORKERS", "4")), deadline=deadline, nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    if r.get("failed"):
        raise SystemExit("jobs failed")
    print("jobs done" if r["left"] == 0 else "chunk ended; run go again", flush=True)


def records(L):
    x = sorted(L.load(RO, "edit", "TREL", SEEDS, strict=True), key=lambda r: r["seed"])
    assert [r["seed"] for r in x] == list(SEEDS), f"missing seeds: {[r['seed'] for r in x]}"
    return x


# ----- statistics
def corr(x, y):
    import numpy as np
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x - x.mean(), y - y.mean()
    den = math.sqrt(float((x * x).sum() * (y * y).sum()))
    return float((x * y).sum() / den) if den > 0 else float("nan")


def zmean(rs):
    import numpy as np
    rs = [r for r in rs if r == r]
    return float(np.tanh(np.mean(np.arctanh(np.clip(rs, -0.999999, 0.999999))))) if rs else float("nan")


def agg(xs):
    import numpy as np
    from scipy import stats as st
    x = np.asarray(xs, float)
    m, se = float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))
    t = st.t.ppf(0.975, len(x) - 1)
    return {"mean": m, "se": se, "ci95": [m - t * se, m + t * se], "I3": [m - 3 * se, m + 3 * se], "n": len(x)}


def ng(pre, post):
    import numpy as np
    ok = pre < 1.0
    return ok, np.where(ok, (post - pre) / np.where(ok, 1.0 - pre, 1.0), np.nan)


def rowcorr(X, Y, M):
    """Per row r over the entries M marks; rows with < 4 entries or no variance give nan."""
    import numpy as np
    m = M.sum(1).astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        mx = np.where(M, X, 0).sum(1) / m
        my = np.where(M, Y, 0).sum(1) / m
        dx = np.where(M, X - mx[:, None], 0.0)
        dy = np.where(M, Y - my[:, None], 0.0)
        den = np.sqrt((dx * dx).sum(1) * (dy * dy).sum(1))
        r = (dx * dy).sum(1) / den
    r = np.where((m >= 4) & (den > 0), r, np.nan)
    return r, m


def re_pool(z, v):
    """Random-effects mean on Fisher z (DerSimonian-Laird); returns (r, z, se_model, tau2, I2, w)."""
    import numpy as np
    z, v = np.asarray(z, float), np.asarray(v, float)
    w0 = 1 / v
    zf = (w0 * z).sum() / w0.sum()
    q = float((w0 * (z - zf) ** 2).sum())
    df = len(z) - 1
    c = w0.sum() - (w0 * w0).sum() / w0.sum()
    tau2 = max(0.0, (q - df) / c) if c > 0 else 0.0
    w = 1 / (v + tau2)
    zr = float((w * z).sum() / w.sum())
    i2 = max(0.0, (q - df) / q) if q > 0 else 0.0
    return math.tanh(zr), zr, math.sqrt(1 / w.sum()), tau2, i2, w


def robust_ci(z, v):
    """robumeta-style: RE weights, sandwich SE with m / (m - 1), t(m - 1) 95% interval, on the r scale."""
    import numpy as np
    from scipy import stats as st
    z = np.asarray(z, float)
    r, zr, _, tau2, i2, w = re_pool(z, v)
    m = len(z)
    se = math.sqrt(float((w * w * (z - zr) ** 2).sum()) / float(w.sum()) ** 2 * m / (m - 1))
    t = st.t.ppf(0.975, m - 1)
    return r, (math.tanh(zr - t * se), math.tanh(zr + t * se)), i2


# ----- per seed data
class Seed:
    def __init__(self, rec):
        import numpy as np
        self.seed = rec["seed"]
        self.ev = rec["stats"]["events"]
        a = _unpack(rec["stats"]["arrays"])
        self.cls = a["cls"].astype(int)
        self.e = []
        for m in self.ev:
            i = m["i"]
            d = {nm: a[f"e{i}_{nm}"] for nm in ("A0", "B0", "EF0", "A1", "B1", "EF1", "th0", "L", "th1", "thE")}
            d = {k: np.asarray(v, float) for k, v in d.items()}
            d.update(m)
            self.e.append(d)
        for d in self.e:
            d["rel"] = {f: [self._rel(d[f], R) for R in RS_] for f in ("A0", "A1", "B0", "B1")}

    @staticmethod
    def _rel(b, R):
        if R == 32:
            r16 = corr(b[:5].sum(0), b[5])
            return 2 * r16 / (1 + r16)
        j = RS_.index(R)
        return corr(b[:j + 1].sum(0) if j else b[0], b[j + 1])

    @staticmethod
    def score(b, R):
        j = RS_.index(R)
        return b[:j + 1].sum(0) / (NI * R)

    def pick(self, d, target):
        if target == "native":
            return 1
        rel = d["rel"]["A0"]
        return RS_[min(range(len(RS_)), key=lambda j: abs(rel[j] - REL_T[target]))]


def design_scores(d, R, design):
    """(prior, NG, ok, rel_x, rel_y) for one event at R sittings; design 'same' or 'diff'."""
    S = Seed.score
    j = RS_.index(R)
    if design == "same":
        pre, post = S(d["A0"], R), S(d["A1"], R)
        ok, g = ng(pre, post)
        return pre, g, ok, d["rel"]["A0"][j], d["rel"]["A1"][j]
    prior = S(d["A0"], R)
    pre, post = S(d["B0"], R), S(d["B1"], R)
    ok, g = ng(pre, post)
    return prior, g, ok, d["rel"]["A0"][j], d["rel"]["B1"][j]


def partition(seed, d, n, sampling):
    """Index matrix (studies x n) of one event's learners."""
    import numpy as np
    rng = np.random.default_rng([int(seed), 4141, int(d["day"]), int(d["c"]), int(n), 1 if sampling == "class" else 0])
    N = len(d["th0"])
    if sampling == "random":
        p = rng.permutation(N)
        s = N // n
        return p[:s * n].reshape(s, n)
    raise ValueError(sampling)


def class_partition(seed, d, cls, n):
    import numpy as np
    rng = np.random.default_rng([int(seed), 4141, int(d["day"]), int(d["c"]), int(n), 1])
    rows = []
    for c in np.unique(cls):
        mem = np.flatnonzero(cls == c)
        if len(mem) >= n:
            rows.append(rng.choice(mem, n, replace=False))
    return np.asarray(rows)


def study_effects(seed_obj, cfg, prior_fn=None, derange=False):
    """All studies of one seed under cfg -> (z, v, n_used, dropped, left_out)."""
    import numpy as np
    z_all, v_all, n_used, dropped, left = [], [], 0, 0, 0
    for d in seed_obj.e:
        R = seed_obj.pick(d, cfg["rel"])
        if prior_fn is not None:
            x, y, ok, rx, ry = prior_fn(d)
        else:
            x, y, ok, rx, ry = design_scores(d, R, cfg["design"])
        left += int((~ok).sum())
        idx = (class_partition(seed_obj.seed, d, seed_obj.cls, cfg["n"]) if cfg["sampling"] == "class"
               else partition(seed_obj.seed, d, cfg["n"], "random"))
        X, Y, M = x[idx], np.where(ok, y, 0.0)[idx], ok[idx]
        if derange:
            g = np.random.default_rng([int(seed_obj.seed), 4143, int(d["day"]), int(d["c"])])
            for i in range(X.shape[0]):
                p = g.permutation(X.shape[1])
                out = np.empty_like(p)
                out[p] = np.roll(p, -1)
                X[i] = X[i][out]
                M[i] = M[i] & M[i][out]
        if cfg["group"]:
            r, m = group_r(X, Y, M)
        else:
            r, m = rowcorr(X, Y, M)
        good = np.isfinite(r)
        dropped += int((~good).sum())
        r, m = r[good], m[good]
        v = 1 / (m - 3)
        if cfg["group"]:
            r, v = np.clip(r / SPLIT, -0.999, 0.999), v / SPLIT ** 2
        if cfg["corrected"]:
            a = math.sqrt(max(rx, 1e-6) * max(ry, 1e-6))
            r, v = np.clip(r / a, -0.999, 0.999), v / a ** 2
        z_all.append(np.arctanh(np.clip(r, -0.999999, 0.999999)))
        v_all.append(v)
        n_used += int(m.sum())
    return np.concatenate(z_all), np.concatenate(v_all), n_used, dropped, left


def group_r(X, Y, M):
    """Median split of each study on X; Cohen's d of Y between halves (pooled SD) -> r = d / sqrt(d^2 + a)."""
    import numpy as np
    S, n = X.shape
    r = np.full(S, np.nan)
    m = M.sum(1).astype(float)
    for i in range(S):
        x, y = X[i][M[i]], Y[i][M[i]]
        if len(x) < 4:
            continue
        o = np.argsort(x, kind="stable")
        h = len(x) // 2  # an odd study's middle learner is left out
        lo, hi = y[o[:h]], y[o[-h:]]
        n1, n2 = len(lo), len(hi)
        if n1 < 2 or n2 < 2:
            continue
        sp = math.sqrt(((n1 - 1) * lo.var(ddof=1) + (n2 - 1) * hi.var(ddof=1)) / (n1 + n2 - 2))
        if sp <= 0:
            continue
        dd = (hi.mean() - lo.mean()) / sp
        r[i] = dd / math.sqrt(dd * dd + (n1 + n2) ** 2 / (n1 * n2))
        m[i] = n1 + n2
    return r, m


def pooled(seed_obj, cfg, **kw):
    z, v, n_used, dropped, left = study_effects(seed_obj, cfg, **kw)
    r, *_ = re_pool(z, v)
    return {"r": r, "studies": len(z), "dropped": dropped, "left_out": left}


CFG_P = {"rel": PRIMARY_T, "design": "same", "n": 20, "sampling": "random", "corrected": False, "group": False}
SENS = {
    "rel65": {**CFG_P, "rel": "rel65"}, "rel90": {**CFG_P, "rel": "rel90"}, "native_R1": {**CFG_P, "rel": "native"},
    "n50": {**CFG_P, "n": 50}, "n184": {**CFG_P, "n": 184}, "class20": {**CFG_P, "sampling": "class"},
    "different_test": {**CFG_P, "design": "diff"}, "corrected": {**CFG_P, "corrected": True},
    "group": {**CFG_P, "group": True},
    "different_test_corrected": {**CFG_P, "design": "diff", "corrected": True},
}
LABEL = {"P": "n 20, same test, reliability .80, uncorrected, random effects",
         "rel65": "reliability .65", "rel90": "reliability .90", "native_R1": "the model's native test, one 20-item sitting",
         "n50": "n 50", "n184": "n 184", "class20": "n 20 from one class", "different_test": "different test",
         "corrected": "corrected for unreliability", "group": "group design (median split, d to r, corrected)",
         "different_test_corrected": "different test, corrected"}


def model_setting(S):
    """Arm 2 readings for one seed: Fisher-z mean over events of all-learner r."""
    import numpy as np
    out = {k: [] for k in ("M_REL_LESSON", "M_REL", "M_ABS", "T_EF", "T_DAY", "T_P")}
    for d in S.e:
        th0, th1, thE, L = d["th0"], d["th1"], d["thE"], d["L"]
        ok = (L - th0) > 1e-9
        out["M_REL_LESSON"].append(corr((th0 / L)[ok], ((th1 - th0) / (L - th0))[ok]))
        out["M_REL"].append(corr((th0 / L)[ok], ((thE - th0) / (L - th0))[ok]))
        Lm = L.max()
        okm = (Lm - th0) > 1e-9
        out["M_ABS"].append(corr(th0[okm], ((thE - th0) / (Lm - th0))[okm]))
        e0, e1 = d["EF0"] / (NI * EF_M), d["EF1"] / (NI * EF_M)
        o, g = ng(e0, e1)
        out["T_EF"].append(corr(e0[o], g[o]))
        p0, p1 = Seed.score(d["A0"], 32), Seed.score(d["A1"], 32)
        o, g = ng(p0, p1)
        out["T_DAY"].append(corr(p0[o], g[o]))
        R = S.pick(d, PRIMARY_T)
        x, y, o, _, _ = design_scores(d, R, "same")
        out["T_P"].append(corr(x[o], y[o]))
    return {k: zmean(v) for k, v in out.items()}


def synthetic(S, rho, j):
    """FS1-FS2 for one seed and plant: r_true, pipeline on true, all-learner observed, pipeline on observed."""
    import numpy as np
    rt, ro = [], []
    zt, vt, zo, vo = [], [], [], []
    for d in S.e:
        tau0 = np.clip(d["EF0"] / (NI * EF_M), 0.0, 0.99)
        g_ = np.random.default_rng([int(S.seed), 4142, int(d["day"]), int(d["c"]), j])
        sd = tau0.std()
        zz = (tau0 - tau0.mean()) / sd if sd > 0 else np.zeros_like(tau0)
        g = np.clip(0.30 + 0.10 * (rho * zz + math.sqrt(1 - rho * rho) * g_.standard_normal(len(tau0))), 0, 1)
        tau1 = tau0 + g * (1 - tau0)
        R = S.pick(d, PRIMARY_T)
        m = NI * R
        o0, o1 = g_.binomial(m, tau0) / m, g_.binomial(m, tau1) / m
        ok, gn = ng(o0, o1)
        rt.append(corr(tau0, g))
        ro.append(corr(o0[ok], gn[ok]))
        idx = partition(S.seed, d, 20, "random")
        for X, Y, M, zs, vs in ((tau0, g, np.ones_like(ok), zt, vt), (o0, np.where(ok, gn, 0.0), ok, zo, vo)):
            r, mm = rowcorr(X[idx], Y[idx], M[idx])
            good = np.isfinite(r)
            zs.append(np.arctanh(r[good]))
            vs.append(1 / (mm[good] - 3))
    pt = re_pool(np.concatenate(zt), np.concatenate(vt))[0]
    po = re_pool(np.concatenate(zo), np.concatenate(vo))[0]
    return {"r_true": zmean(rt), "pipe_true": pt, "obs_all": zmean(ro), "pipe_obs": po}


# ----- floor
def floor(L, seeds_data=None):
    import numpy as np
    recs = records(L)
    Ss = seeds_data or [Seed(r) for r in recs]
    res, ok = {}, {}
    syn = {}
    for j, rho in enumerate(SYN_RHO):
        rows = [synthetic(S, rho, j) for S in Ss]
        syn[f"{rho:+.3f}"] = {k: [x[k] for x in rows] for k in rows[0]}
    f1, f2 = {}, {}
    for s, x in syn.items():
        m = {k: float(np.mean(v)) for k, v in x.items()}
        good1 = abs(m["pipe_true"] - m["r_true"]) <= 0.02 and (abs(float(s)) < 0.3 or np.sign(m["pipe_true"]) == np.sign(float(s)))
        f1[s] = {"r_true": m["r_true"], "pipe_true": m["pipe_true"], "pass": bool(good1)}
        f2[s] = {"obs_all": m["obs_all"], "pipe_obs": m["pipe_obs"], "pass": abs(m["pipe_obs"] - m["obs_all"]) <= 0.02}
    res["FS1"], ok["FS1"] = f1, all(x["pass"] for x in f1.values())
    res["FS2"], ok["FS2"] = f2, all(x["pass"] for x in f2.values())
    gaps = {}
    for hi, lo in (("+0.300", "+0.000"), ("+0.000", "-0.300")):
        dd = np.asarray(syn[hi]["pipe_obs"]) - np.asarray(syn[lo]["pipe_obs"])
        m, se = float(dd.mean()), float(dd.std(ddof=1) / math.sqrt(len(dd)))
        gaps[f"{hi} - {lo}"] = {"diff": m, "se": se, "pass": m > 0 and m >= 3 * se}
    res["FS3"], ok["FS3"] = gaps, all(g["pass"] for g in gaps.values())
    der = [pooled(S, CFG_P, derange=True)["r"] for S in Ss]
    res["FS4"] = {"mean": float(np.mean(der)), "se": float(np.std(der, ddof=1) / math.sqrt(len(der)))}
    ok["FS4"] = abs(res["FS4"]["mean"]) <= 0.02
    f5 = {}
    for r in recs:
        if r["seed"] in INERT_SEEDS:
            p = ROW410_RECORDS / f"seed{r['seed']}.json"
            f5[r["seed"]] = (json.loads(p.read_text())["digest"] == r["digest"]) if p.exists() else None
    res["FS5"], ok["FS5"] = f5, all(v is True for v in f5.values()) and len(f5) == len(INERT_SEEDS)
    lo_sh, sd_min, rels = 0.0, 1.0, []
    for S in Ss:
        for d in S.e:
            R = S.pick(d, PRIMARY_T)
            x, y, o, rx, _ = design_scores(d, R, "same")
            lo_sh = max(lo_sh, float((~o).mean()))
            sd_min = min(sd_min, float(x.std()))
            rels.append(rx)
    res["FS6"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd_min, "pass": lo_sh <= 0.05 and sd_min > 0.02}
    ok["FS6"] = res["FS6"]["pass"]
    mrel = float(np.mean(rels))
    res["FS7"] = {"mean_rel": mrel, "min": float(np.min(rels)), "max": float(np.max(rels)), "pass": 0.65 <= mrel <= 0.90}
    ok["FS7"] = res["FS7"]["pass"]
    a = agg([pooled(S, CFG_P)["r"] for S in Ss])
    res["FS8"] = {"three_se": 3 * a["se"], "pass": 3 * a["se"] <= 0.03}
    ok["FS8"] = res["FS8"]["pass"]
    bad = [r["seed"] for r in recs if abs(r["stats"]["took"]["G_UNANCHORED"] - 1 / 8) > 1e-12
           or any(r["stats"]["took"][k] != v for k, v in REL.items())]
    res["FS9"], ok["FS9"] = {"bad": bad}, not bad
    res["ok"] = ok
    if not ok["FS6"]:
        res["verdict"] = "ROW 414: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)"
    elif not ok["FS7"]:
        res["verdict"] = "ROW 414: UNANSWERABLE AT THE SOURCE'S RELIABILITY (THE MODEL'S TEST CANNOT BE SET IN ITS RANGE)"
    elif all(ok.values()):
        res["verdict"] = "ROW 414: FLOOR PASS"
    else:
        res["verdict"] = "ROW 414: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ----- report
def verdict(a):
    lo, hi = SIMON[1], SIMON[2]
    if a["I3"][1] >= lo and a["I3"][0] <= hi:
        return "MODEL CONSISTENT WITH SOURCE UNDER ITS MEASUREMENT"
    return "MODEL ABOVE SOURCE UNDER ITS MEASUREMENT" if a["I3"][0] > hi else "MODEL BELOW SOURCE UNDER ITS MEASUREMENT"


def _line(label, a):
    return (f"ROW 414 PAPER-STYLE ({label}): rNG {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}]: "
            f"{verdict(a)}")


def _pair(xs, ys):
    import numpy as np
    return agg(list(np.asarray(xs) - np.asarray(ys)))


def report():
    import numpy as np
    L = lab()
    recs = records(L)
    Ss = [Seed(r) for r in recs]
    fl = floor(L, Ss)
    out = {"floor": fl}
    if fl["verdict"] != "ROW 414: FLOOR PASS":
        out["verdict"] = fl["verdict"]
        return _write(out)
    per = {"P": [pooled(S, CFG_P) for S in Ss]}
    for k, c in SENS.items():
        per[k] = [pooled(S, c) for S in Ss]
    vals = {k: [x["r"] for x in v] for k, v in per.items()}
    A = {k: agg(v) for k, v in vals.items()}
    out["paper"] = {k: {"agg": A[k], "line": _line(LABEL[k], A[k]), "studies": int(np.mean([x["studies"] for x in per[k]])),
                        "dropped": int(np.sum([x["dropped"] for x in per[k]])),
                        "left_out": int(np.sum([x["left_out"] for x in per[k]]))} for k in per}
    out["verdict"] = out["paper"]["P"]["line"]
    rel = {}
    for t in list(REL_T) + ["native"]:
        rx, Rs = [], []
        for S in Ss:
            for d in S.e:
                R = S.pick(d, t)
                Rs.append(R)
                rx.append(d["rel"]["A0"][RS_.index(R)])
        rel[t] = {"mean_rel": float(np.mean(rx)), "range": [float(np.min(rx)), float(np.max(rx))],
                  "R_counts": {str(R): Rs.count(R) for R in RS_}}
    out["reliability"] = rel
    ms = [model_setting(S) for S in Ss]
    M = {k: [m[k] for m in ms] for k in ms[0]}
    out["model_setting"] = {k: agg(v) for k, v in M.items()}
    ma = out["model_setting"]["M_REL"]
    place = "INSIDE" if SIMON[1] <= ma["mean"] <= SIMON[2] else "ABOVE" if ma["mean"] > SIMON[2] else "BELOW"
    out["model_setting_line"] = (f"ROW 414 MODEL SETTING (theta / L, latent, end of block): rNG {ma['mean']:+.3f} "
                                 f"[I3 {ma['I3'][0]:+.3f}, {ma['I3'][1]:+.3f}]: {place} THE SOURCE'S CI")
    chain = [("timing", "M_REL", "M_REL_LESSON"), ("mapping", "M_ABS", "M_REL"), ("test scale", "T_EF", "M_ABS"),
             ("occasion error", "T_DAY", "T_EF"), ("item error at reliability .80", "T_P", "T_DAY")]
    dec = {nm: _pair(M[a], M[b]) for nm, a, b in chain}
    dec["sample size and pooling"] = _pair(vals["P"], M["T_P"])
    dec["MEASUREMENT (P - T_EF)"] = _pair(vals["P"], M["T_EF"])
    dec["TOTAL (P - M_REL)"] = _pair(vals["P"], M["M_REL"])
    br = {f"{k} - P": _pair(vals[k], vals["P"]) for k in SENS}
    out["decomposition"] = {"chain": dec, "branches": br}
    mm = dec["MEASUREMENT (P - T_EF)"]
    dirn = ("NOT SEPARATED FROM ZERO" if mm["I3"][0] <= 0 <= mm["I3"][1] else
            "THE SOURCE'S MEASUREMENT MOVES rNG DOWN" if mm["mean"] < 0 else "THE SOURCE'S MEASUREMENT MOVES rNG UP")
    out["direction_line"] = (f"ROW 414 MEASUREMENT (P - T_EF): {mm['mean']:+.3f} [I3 {mm['I3'][0]:+.3f}, "
                             f"{mm['I3'][1]:+.3f}]: {dirn}")
    sd = br["different_test - P"]
    out["same_minus_different"] = {"model": -sd["mean"], "model_se": sd["se"],
                                   "source": SAME_DIFF_SOURCE[0] - SAME_DIFF_SOURCE[1]}
    nets = {}
    for k in ("P", "rel65", "rel90"):
        meas = _pair(vals[k], M["T_EF"])["mean"]
        nets[k] = {"measurement": meas, "source_net": SIMON[0] - meas,
                   "source_net_ci": [SIMON[1] - meas, SIMON[2] - meas]}
    out["source_net_of_measurement"] = nets
    out["meta69"] = meta69(Ss)
    out["row410_reference"] = {"S_rel_64_same_day": 0.398, "S_obs_20_items": 0.228, "lat_r_share_at_lesson": -0.081,
                               "lat_r_common_max_at_lesson": 0.378, "lat_r_L_max_at_lesson": 0.176,
                               "source": "diag/out/row410/report.json, G_UNANCHORED 0.125"}
    out["caveat"] = CAVEAT
    return _write(out)


def meta69(Ss):
    import numpy as np
    zs, vs = [], []
    for S in Ss:
        z, v, *_ = study_effects(S, CFG_P)
        zs.append(z)
        vs.append(v)
    z, v = np.concatenate(zs), np.concatenate(vs)
    g = np.random.default_rng(META_SEED)
    rs, los, his, i2s, ov = [], [], [], [], 0
    for _ in range(N_META):
        i = g.choice(len(z), M_META, replace=False)
        r, (lo, hi), i2 = robust_ci(z[i], v[i])
        rs.append(r)
        los.append(lo)
        his.append(hi)
        i2s.append(i2)
        ov += int(hi >= SIMON[1] and lo <= SIMON[2])
    return {"median_r": float(np.median(rs)), "median_ci": [float(np.median(los)), float(np.median(his))],
            "share_overlapping_source_ci": ov / N_META, "median_I2": float(np.median(i2s)),
            "studies_in_pool": int(len(z))}


CAVEAT = ("development evidence on spent seeds; the model's test of one component stands for the source's knowledge "
          "tests; the reliability range is justified from the source, not printed in it; the model's studies are "
          "homogeneous (one world), so the source's I2 is not reproduced and is not a target here; no constant changed")


def _slim(x):
    if isinstance(x, dict):
        return {str(k): _slim(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_slim(v) for v in x]
    if isinstance(x, float) and x != x:
        return None
    return x


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(_slim(out), indent=1, sort_keys=True, default=float))
    (OUT / "floor.json").write_text(json.dumps(_slim(out["floor"]), indent=1, sort_keys=True, default=float))
    lines = ["# Row 414: Simonsmeier et al. (2022)'s measurement in the model", "", "## Floor", "",
             out["floor"]["verdict"], ""]
    if "paper" in out:
        lines += ["## Arm 1, paper-style", "", out["verdict"], "", "Sensitivities (deciding nothing):", ""]
        lines += [f"- {v['line']}" for k, v in out["paper"].items() if k != "P"] + [""]
        lines += ["## Arm 2, the model's setting", "", out["model_setting_line"], ""]
        lines += [f"- {k}: {v['mean']:+.3f} (SE {v['se']:.3f})" for k, v in out["model_setting"].items()] + [""]
        lines += ["## The difference", "", out["direction_line"], ""]
        lines += [f"- {k}: {v['mean']:+.3f} [I3 {v['I3'][0]:+.3f}, {v['I3'][1]:+.3f}]"
                  for k, v in out["decomposition"]["chain"].items()]
        lines += ["", "Branches off P:", ""] + [f"- {k}: {v['mean']:+.3f} [I3 {v['I3'][0]:+.3f}, {v['I3'][1]:+.3f}]"
                                               for k, v in out["decomposition"]["branches"].items()]
        lines += ["", "Caveat: " + out["caveat"]]
    else:
        lines += [out["verdict"]]
    (OUT / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else 3)
    elif cmd == "report":
        report()
    elif cmd == "floor":
        fl = floor(lab())
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "floor.json").write_text(json.dumps(_slim(fl), indent=1, sort_keys=True, default=float))
        print(fl["verdict"], flush=True)
    else:
        raise SystemExit("go [hours] | floor | report")
