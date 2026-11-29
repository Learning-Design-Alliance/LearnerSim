"""
work queue row 410 (David, 23 Nov 2026): the prior-knowledge mapping for G_UNANCHORED, decided from the primary source,
then G_UNANCHORED re-scored by rival test (D0003). Rows 26b and 408 read r(prior knowledge, normalised gain) three ways
and found the answer turns on which model quantity stands for the source's "pretest knowledge" and which for its
"maximum": absolute level with the learner's own limit L as maximum read +.15 to +.33 (above the source), absolute level
with a common maximum +.34 to +.61, level relative to L (theta / L) -.08 to -.13 (inside). Row 408 therefore declared
G_UNANCHORED NOT SCOREABLE. This file decides the mapping from the source, registers the mapped statistic, its floor and
the re-score, and is committed alone before any run of it. Amendments are separate commits made before the result they
affect is read; registered verdicts are reported beside them. DEVELOPMENT EVIDENCE ON SPENT SEEDS. A PROPOSAL, NOT AN
ADOPTION: no default, pinned file or patterns.py statistic changes here; constants are set per job on a frozen clone.

THE SOURCE. Simonsmeier, B. A., Flaig, M., Deiglmayr, A., Schalk, L., & Schneider, M. (2022). Domain-specific prior
knowledge and learning: A meta-analysis. Educational Psychologist, 57(1), 31-54. doi:10.1080/00461520.2021.1939700.
Read 24 Nov 2026 in full from the publisher's PDF (version of record, online-first pagination 1-24; journal page =
online page + 30; pages below are journal pages), and its Supplementary Table S1 (supplement file sm4700). Not committed.
What it says about the two measurements (the record is diag/SOURCE-CHECKS.md, "Row 410"):
  PRIOR KNOWLEDGE. "the knowledge available in a person's long-term memory at the onset of learning", domain-specific
    (p. 32). Inclusion criterion 1: "objective quantitative measures of domain-specific prior knowledge"; excluded:
    self-assessments, composite scores from more than one domain, crystallized intelligence, abilities, achievement,
    meta-cognitive knowledge (p. 36). So prior is a score on a knowledge test of the domain, on that test's own scale.
    Nothing in the article rescales it per learner; the only maximum it names is the test's ("scale maximum", p. 34).
    In the rNG studies (Table S1): the same test before and after in 61 studies (k 262), a different test in 19 (k 435);
    individual differences (correlational) in 23 studies (k 551), group differences in 34 (k 122); open response in 16,
    single or multiple choice in 23; outcome knowledge in 68 of 69; one domain in all 69; no retention test.
  GAIN. "normalized gain scores (i.e., NG = (posttest score - pretest score)/(scale maximum - pretest score); Hake,
    1998)", which divide "the absolute learning gain by the maximal possible learning gain" (p. 34); for group designs NG
    was computed from the group means and converted from d to r (pp. 38-39); a gain effect was coded only when the gain
    included the pretest (p. 38). The discussion reads NG as "what proportion of the still-possible improvement from
    pretest to posttest actually happened" (p. 48). Not residual gain; the absolute gain AG = post - pre is reported
    separately (rAG -.263) and is not this target.
  CORRECTIONS. Correlations were corrected for measurement error "only when the original studies reported the
    reliabilities"; dichotomised prior knowledge was corrected for the lost variance (p. 39). So the pooled rNG is of
    observed scores, partly disattenuated.
  VALUE. rNG -.059, 95% CI [-.150, .034], 69 studies, 697 effects; I2 96.94; none an RCT (Table 2, pp. 40-41).

THE MAPPING (decided from the source above, before any run; not a judgement between row 26b's readings):
  "ROW 410 MAPPING (FROM THE SOURCE): PRIOR = THE PRETEST SCORE ON THE TEST'S OWN FIXED SCALE (ABSOLUTE, ONE SCALE FOR
  EVERY LEARNER); GAIN = (POST - PRE) / (SCALE MAXIMUM - PRE), THE TEST'S MAXIMUM, NOT THE LEARNER'S LIMIT; NOT RESIDUAL,
  NOT RELATIVE TO THE LEARNER'S CEILING"
  Consequences for row 26b's three readings: theta / L (relative) is not the source's prior: the source has no
  per-learner ceiling. Absolute theta with L as the maximum is not the source's gain: its maximum is the test's,
  common to all. Absolute theta with a common maximum is the right shape on the latent scale, but the source's scale is
  a test score, and the model's test score is a nonlinear function of theta and theta / L (world.test_score: ability(
  theta) and known(theta / L)). So the mapped statistic is read on the model's own test of the taught component.
  THE MAPPED STATISTIC (W410 readout; row 26b's lesson events): at each curriculum lesson (days 0, 45, 90, 135; one
  component k per taught domain d; 16 events a seed, N 1500), a test of component k alone (world.test_score(w, d,
  n_items 20, comps [k], form A, fmt "cr")) is given on a deep copy of the world just before the lesson (PRE) and at the
  end of the component's block, i.e. just before the next lesson (the copy taken at the next lesson's capture, before
  the lesson; the last block at the end of day 179) (POST), on the SAME form A (the majority of rNG studies; the
  posttest at the end of the learning phase, the source's coding; Table S1: no moderation by duration or by time between
  assessments). Copies are discarded, so the world is untouched (FL1). The score is the proportion correct (scale
  maximum 1). NG = (POST - PRE) / (1 - PRE); learners with PRE = 1 are left out and counted.
  PRIMARY: S_rel = r(PRE_R, NG_R), PRE_R and POST_R each the mean of R = 8 sittings of form A on the same copy (160
    answers; the source's partly disattenuated, mostly well-measured tests). Per event Pearson r; a seed's r is the
    Fisher-z mean over its 16 events; the reading is the mean over seeds 0-9 with its SE and I3 = mean +- 3 SE.
  BESIDE (deciding nothing): S_obs = r(PRE_1, NG_1) from the first sitting only (20 answers; carries the shared pretest
    error); S_obs_B with POST from a second form B (the different-test studies); row 26b's latent r, r_common_max and
    r_share from the same events; mean PRE and mean NG.
  NOT READ (held-out check, made from targets.yaml's roles and the readouts' code; holdout files are not opened): no
    test right after a lesson (first-practice accuracy after a lesson is the observable of a held-out target); no
    absolute-gain correlation (the source's rAG, the statistic of a held-out pattern target, is never computed from PRE
    and POST); no patterns.py statistic. Disclosed: before this file was written its author read, in the earlier
    records, the held-out pattern target's source mapping and its model values from earlier bases (raw year gain
    +.24 to +.55); nothing here computes or uses that statistic.

THE FLOOR (planted first; nothing else is read unless all pass: "ROW 410: FLOOR FAIL: NOT READ (<checks>)"; stage A
runs only the floor's jobs and stage B starts only after "ROW 410: FLOOR PASS"):
  FL0 SCORER: rival_score.selftest passes.
  FL1 INERT: on REL, seeds 0-9, W410's final-world digest equals row 26b's world readout (W26B) digest seed by seed.
  FL2 SIZE AND DIRECTION, SYNTHETIC ON THE MODEL'S SHAPE: in every REL W410 record, per event, true scores tau0 =
    clip(PRE_R, 0, .99) (the model's own pretest distribution) and a planted normalised gain g = clip(.30 + .10 (rho z +
    sqrt(1 - rho^2) e), 0, 1), z = standardised tau0, e normal (own stream [seed, 4101, day, c, j]); tau1 = tau0 + g (1 -
    tau0); scores drawn Binomial(160, tau)/160 (S_rel's precision) and Binomial(20, tau)/20 (S_obs's), read by the
    mapped statistic. rho in {+.30, -.059, 0, -.30}. Pass: for every rho the seed mean of the S_rel reading is within .03
    of the seed mean of r_true = r(tau0, g), and its sign equals rho's for +-.30. S_obs's readings are reported (its
    null bias) and decide nothing.
  FL3 DIRECTION IN THE WORLD: W410 with plant_ng rho in {+.30, 0, -.30} on REL seeds 0-9: after each curriculum lesson
    the lesson's result is replaced by theta = th0 + (Lmax - th0) ng, ng = clip(.30 + .05 (rho z + sqrt(1 - rho^2) e),
    0, 1), Lmax the cohort's largest limit for that component (a common maximum on the latent scale), z standardised
    th0, e own stream [seed, 4102, day]. Pass: S_rel(+.30) > S_rel(0) > S_rel(-.30), each paired difference over seeds
    at least 3 SE; S_rel(+.30) > 0 and S_rel(-.30) < 0. (The size on the test scale is not known there; FL2 checks size.)
  FL4 DERANGED CONTROL: on REL, PRE_R paired with NG_R through a derangement of the event's learners (own stream
    [seed, 4103, day, c]): |seed mean| <= .02.
  FL5 TOOK: every W410 and W26B record's took has the cell's G_UNANCHORED and every REL key at REL's.
  FL6 POSITIVITY: on REL every event leaves out at most 5% of learners (PRE_R = 1) and PRE_R has SD > .02; otherwise
    "ROW 410: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)" and nothing is scored.
  FL7 RESOLUTION: on REL 3 x seed SE of S_rel <= .03.
  FL8 PLANT ON THE REAL TARGETS (after stage B, before the score is read): rival_score.plant_family (the published
    values plus REL's per-seed noise) added to the G_UNANCHORED families has the top posterior, >= .5, P(top) >= .8.

THE RE-SCORE (row 408's method and code, imported: diag/row408_constant_rivals.py's readouts, targets, admissibility,
positivity, verdict form; diag/rival_score.py unchanged). Rivals: G_UNANCHORED 1/15, 1/8 (current), .25, .5, 1 (rows 26b
and 408's points), each a one-cell family, equal priors, each REL plus its value. Readouts and seeds as row 408 (TGT
0-3; KA, SA1, W26E, W26B, W410 0-9; R30 0-5). Targets: row 408's fifteen (HALFORD, PKMIX, QRUN, NOTICE, SCHW, B1, B2,
B3, B4, B5, B9, B6_novice, B6_reversal, SA1, P13, with their sigmas and widenings) plus
  SIMON  S_rel against rNG -.059, 95% CI [-.150, .034] (sigma .0469 = half width / 1.96; no widening: the source pools
         ages 7.5 months to 42 years, learner mean 11.3, and educational level does not moderate rNG overall, Table S1
         R2 .138 ns).
Paired seed bootstrap, 2000 replicates, rng seed 410. Positivity (a target MOVES when some non-current value shifts its
seed mean from REL's by at least 3 SE of the paired shift), admissibility (A1 row 30's sign pattern, A2 B7's P >= .95,
A3 no tuned target row other than P13 moves away from its band beyond one REL seed SD), CLEAR (posterior >= .5 and
P(top) >= .8) and ADEQUATE (no |z| > 2 on a moved target) are row 408's, by its code.

THE VERDICT STRINGS (fixed here):
  per level, on S_rel: "ROW 410 G_UNANCHORED <v>: r(PRE, NG) <r> [I3 <lo>, <hi>]: INSIDE | ABOVE | BELOW SIMONSMEIER'S
    95% CI [-.150, .034]; I3 OVERLAPS THE CI | I3 CLEAR OF THE CI"
  summary: "ROW 410 G_UNANCHORED (mapped, against Simonsmeier et al. 2022 rNG -.059): INSIDE AT <levels>; ABOVE AT
    <levels>; BELOW AT <levels>; r <FALLS | RISES> AS G_UNANCHORED RISES | r NOT MONOTONE IN G_UNANCHORED"
  rival: row 408's form with "ROW 410" in place of "ROW 408": "ROW 410 G_UNANCHORED: NOT SEPARATED ...; CURRENT 1/8
    STAYS" | "... NO ADMISSIBLE VALUE BUT THE CURRENT ..." | "ROW 410 G_UNANCHORED: PROPOSED DEFAULT <v> (p .. [..],
    P(top) ..); CLEAR | LEADING, NOT CLEAR; ADEQUATE | INADEQUATE AT <t (z)>; CURRENT ..; DRIVEN BY ..; RIVALS: ..;
    INADMISSIBLE: ..; MOVES: .." ("CURRENT 0.125 KEPT" when the top is the current value)
  and, when every level is INADEQUATE at SIMON: "ROW 410: NO G_UNANCHORED LEVEL REACHES SIMONSMEIER UNDER THE MAPPING;
    THE GAP IS ANOTHER COMPONENT'S (A MODEL CHANGE, PROPOSED NOT MADE)".
  CAVEAT on every result: development evidence on spent seeds; the mapping is the source's, the instrument the model's
  test of one component; one constant at a time; no advice read (row 408's advice stage is not run here); a proposal is
  not an adoption: a default changes only by David's decision.
SENSITIVITIES (beside, deciding nothing; the top value and its p): S1 SIMON on S_obs; S2 SIMON on S_obs_B; S3 SIMON
against Table S1's primary-education stratum .091 [-.043, .221] (the age-matched stratum; ages 8-11); S4 SIMON alone;
S5 without SIMON (row 408's fifteen only).

PRIORS (before any run; from rows 26b and 408's committed reports): absolute level with a common maximum read +.34 to
+.61 on the latent scale, rising with G_UNANCHORED; the test scale compresses the top, so S_rel should be positive and
above the CI at every level, rising with G_UNANCHORED; SIMON then favours 1/15 and every level is INADEQUATE at SIMON;
other targets move little with G_UNANCHORED. Expected: "NO G_UNANCHORED LEVEL REACHES SIMONSMEIER UNDER THE MAPPING".

COMPUTE AND PLACEMENT (local only; this container: 4 cores, 15 GB, the bash cgroup memory limit unset, so the host's
15 GB binds). Per job, from row 408's committed timing (TGT 169 s 675 MB; KA 24 s; SA1 28 s; R30 21 s; W26E 37 s 703
MB; W26B 34 s 241 MB) and a W410 timing smoke before this commit (one 180-day world with the copies and tests: build
.4 s, a deep copy .03 s, 32 sittings .12 s, so W410 about W26B's 34 s plus a few seconds; seconds only, no readout
looked at). Stage A: 4 x 10 W410 + 10 W26B, about 0.4 h core, 7 min wall at 4 workers. Stage B: 5 cells x (TGT 4, KA
10, SA1 10, R30 6, W26E 10, W26B 10, W410 10) less what stage A ran, about 13,000 core-seconds, about 1 h wall at 4
workers, peak 4 x 703 MB. Run from a git worktree at this file's commit, clone frozen there (with row 408's extra files
but WITHOUT diag/row115_slot_tau.patch: that patch is written against the earlier layout's paths and does not apply
here; it only replaces evaluate.py's literal .05 by SLOT_TAU = .05, so the evaluator is the same). Launched detached with a tracked watcher, resumable
from the per-job records. Per-seed records stay in LDA_SCRATCH_DIR/row410/; aggregates only in diag/out/row410/.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row410_prior_mapping.py go [hours] | report

AMENDMENT 1 (24 Nov 2026; committed alone, after the first floor and before any reading). The registered run stopped at
"ROW 410: FLOOR FAIL: NOT READ (FL2)". Only the floor was seen (floor.json): FL0, FL1, FL3, FL4, FL5, FL6 and FL7 passed;
FL2 failed because S_rel at R = 8 sittings (160 answers) is itself biased by the shared pretest error: synthetic r_true
+.299, +.003, -.057, -.299 read S_rel +.203, -.053, -.106, -.316 (and S_obs, 20 answers, -.109, -.255, -.279, -.390).
The model's pretests have a narrow spread (smallest event SD .055 on the proportion scale), so 160 answers leave too much
error for NG = (post - pre) / (1 - pre), whose numerator and denominator both carry the pretest's error. What changes:
ONLY R_SIT, 8 -> 64 (1,280 answers a score; error variance one eighth), for the readings and for FL2's synthetic
Binomial(NI x R_SIT); readout names gain "-a1" so no first-run record is reused; records under LDA_SCRATCH_DIR/row410-a1/,
clone frozen at this amendment's commit. The mapping, every other floor check, threshold, target, rule and verdict string
are unchanged. Disclosed as a finding whatever follows: with a 20-answer test, a world with no relation reads r_NG about
-.25, near the source's lower bound, so the observed-score rNG a study reports depends on its test's reliability.

AMENDMENT 2 (24 Nov 2026; plumbing, committed alone before any reading of stage B). Under Amendment 1 stage A ran and
printed "ROW 410: FLOOR PASS"; stage B's TGT jobs then failed at import (No module named 'targets_files'): the lab's
default frozen files predate the split of the target registry into targets.yaml, targets-2.yaml and targets-3.yaml read
by targets_files.py, so the clone could not build the targets readout. No stage B value was read (the run was stopped;
only per-job ok flags were seen). What changes: the clone also freezes model/targets_files.py, targets.yaml,
targets-2.yaml and targets-3.yaml; records under LDA_SCRATCH_DIR/row410-a2/ (a fresh clone at this commit, stage A
rerun with it). Nothing else.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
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
sys.path.insert(0, str(HERE))
import rival_score as RS  # noqa: E402
import row26b_constant_reads as R26B  # noqa: E402
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Readout  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

REL = dict(RB.REL)
DAYS = 180
NI, R_SIT = 20, 64  # Amendment 1: was 8
SEEDS = tuple(range(10))
SYN_RHO = [0.30, -0.059, 0.0, -0.30]
PLANTS = [0.30, 0.0, -0.30]
SIMON = (-0.059, -0.150, 0.034)
PRIMARY_STRATUM = (0.091, -0.043, 0.221)
NBOOT = 2000
BOOT_SEED = 410
GU = {"GU067": 1 / 15, "REL": 1 / 8, "GU25": 0.25, "GU5": 0.5, "GU1": 1.0}
FAMS = {f"G_UNANCHORED {v:g}": c for c, v in GU.items()}
W410 = Readout.custom("row410_prior_mapping:world_readout", {"days": DAYS}, name="w410-a1")
PLANT_RO = {p: Readout.custom("row410_prior_mapping:world_readout", {"days": DAYS, "plant_ng": p},
                              name=f"w410-a1-plant{p:+.2f}") for p in PLANTS}
OUT = HERE / "out" / "row410"
TGT_FILES = [f"{layout.MODEL_REL}/{f}" for f in ("targets_files.py", "targets.yaml", "targets-2.yaml", "targets-3.yaml")]  # Amendment 2
ROOT = _paths.scratch_root() / "row410-a2"  # Amendments 1-2


# ------------------------------------------------------------------------------------------------ job side
def _ng(pre, post):
    import numpy as np
    ok = pre < 1.0
    return ok, np.where(ok, (post - pre) / np.where(ok, 1.0 - pre, 1.0), np.nan)


def _sittings(wc, d, k, form, r):
    import numpy as np
    import world as W
    xs = [W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr") for _ in range(r)]
    return np.asarray(xs[0], float), np.mean(np.asarray(xs, float), 0)


def _form(seed, k, b=0):
    return 41_000_000 + 1_000_000 * b + 10_000 * int(seed) + int(k)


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
    assert all(sets.get(k) == v for k, v in REL.items()), "W410 runs on the release base only"
    RB.assert_module(W)
    assert W.N_LEARNERS == 1500
    days = int(params["days"])
    plant = params.get("plant_ng")
    w = W.build(seed)
    n = W.N_LEARNERS
    taught = list(W.TAUGHT)
    events, pending = [], []
    orig = W.lessons

    def tests_pre(w_, ks):
        wc = copy.deepcopy(w_)
        out = []
        for d, k in zip(taught, ks):
            p1, pr = _sittings(wc, d, k, _form(seed, k), R_SIT)
            out.append((p1, pr))
        return out

    def tests_post(w_, ks):
        wc = copy.deepcopy(w_)
        out = []
        for d, k in zip(taught, ks):
            p1, pr = _sittings(wc, d, k, _form(seed, k), R_SIT)
            pb = W.test_score(wc, d, n_items=NI, comps=[k], form=_form(seed, k, 1), fmt="cr")
            out.append((p1, pr, np.asarray(pb, float)))
        return out

    def close(w_):
        while pending:
            e = pending.pop()
            e["post"] = tests_post(w_, e["ks"])
            events.append(e)

    def lessons_cap(w_, *a, **k):
        if a or k or w_.day % W.DAYS_PER_COMP or w_.day // W.DAYS_PER_COMP >= W.PER_DOMAIN:
            return orig(w_, *a, **k)
        close(w_)  # the previous component's block ends here, before this lesson
        q = w_.day // W.DAYS_PER_COMP
        ks = [W.comp(d, q) for d in taught]
        Lf = w_.limit()
        th0, L = w_.theta[:, ks].copy(), Lf[:, ks].copy()
        pre = tests_pre(w_, ks)
        r = orig(w_)
        if plant is not None:
            z = (th0 - th0.mean(0)) / th0.std(0)
            e = np.random.default_rng([int(seed), 4102, int(w_.day)]).standard_normal(th0.shape)
            ng = np.clip(0.30 + 0.05 * (plant * z + math.sqrt(1 - plant * plant) * e), 0, 1)
            Lmax = L.max(0)[None, :]
            w_.theta[:, ks] = th0 + (Lmax - th0) * ng
        pending.append({"day": int(w_.day), "ks": ks, "th0": th0, "th1": w_.theta[:, ks].copy(), "L": L, "pre": pre})
        return r

    W.lessons = lessons_cap
    for _ in range(days):  # row 26b's loop, goals call included, so the digest is comparable with W26B's
        allx = np.arange(n)
        for d in taught:
            W.goals(w, allx, d)
        W.school_day(w)
    close(w)
    W.lessons = orig
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned}
    corr, zmean = R26B._corr, R26B._zmean
    ev = []
    for e in sorted(events, key=lambda x: x["day"]):
        for c in range(len(e["ks"])):
            p1, pr = e["pre"][c]
            q1, qr, qb = e["post"][c]
            th0, th1, L = e["th0"][:, c], e["th1"][:, c], e["L"][:, c]
            okr, ngr = _ng(pr, qr)
            ok1, ng1 = _ng(p1, q1)
            _, ngb = _ng(p1, qb)
            pi = R26B._derange(int(okr.sum()), np.random.default_rng([int(seed), 4103, e["day"], c]))
            okl = (L - th0) > 1e-9
            x = {"day": e["day"], "k": int(e["ks"][c]), "n": int(okr.sum()), "left_out": int((~okr).sum()),
                 "left_out_obs": int((~ok1).sum()), "pre_sd": float(pr.std()), "pre_mean": float(pr.mean()),
                 "S_rel": corr(pr[okr], ngr[okr]), "S_obs": corr(p1[ok1], ng1[ok1]), "S_obs_B": corr(p1[ok1], ngb[ok1]),
                 "S_rel_der": corr(pr[okr][pi], ngr[okr]), "mean_ng_rel": float(np.nanmean(ngr)),
                 "lat_r": corr(th0[okl], ((th1 - th0) / (L - th0))[okl]),
                 "lat_r_share": corr((th0 / L)[okl], ((th1 - th0) / (L - th0))[okl]),
                 "lat_r_common_max": corr(th0[okl], ((th1 - th0) / (L.max() - th0))[okl])}
            tau0 = np.clip(pr, 0.0, 0.99)
            zt = (tau0 - tau0.mean()) / tau0.std() if tau0.std() > 0 else np.zeros_like(tau0)
            syn = {}
            for j, rho in enumerate(SYN_RHO):
                g_ = np.random.default_rng([int(seed), 4101, e["day"], c, j])
                g = np.clip(0.30 + 0.10 * (rho * zt + math.sqrt(1 - rho * rho) * g_.standard_normal(n)), 0, 1)
                tau1 = tau0 + g * (1 - tau0)
                m = NI * R_SIT
                a0, a1 = g_.binomial(m, tau0) / m, g_.binomial(m, tau1) / m
                b0, b1 = g_.binomial(NI, tau0) / NI, g_.binomial(NI, tau1) / NI
                oa, na = _ng(a0, a1)
                ob, nb = _ng(b0, b1)
                syn[f"{rho:+.3f}"] = {"r_true": corr(tau0, g), "S_rel": corr(a0[oa], na[oa]), "S_obs": corr(b0[ob], nb[ob])}
            x["syn"] = syn
            ev.append(x)
    keys = ("S_rel", "S_obs", "S_obs_B", "S_rel_der", "lat_r", "lat_r_share", "lat_r_common_max")
    stats = {"took": {k: getattr(W, k) for k in list(REL) + ["G_UNANCHORED"]}, "days": days, "n_events": len(ev),
             **{k: zmean([x[k] for x in ev]) for k in keys},
             "syn": {s: {q: zmean([x["syn"][s][q] for x in ev]) for q in ("r_true", "S_rel", "S_obs")}
                     for s in ev[0]["syn"]},
             "max_left_out_share": max(x["left_out"] for x in ev) / n, "min_pre_sd": min(x["pre_sd"] for x in ev),
             "pre_mean": float(np.mean([x["pre_mean"] for x in ev])),
             "mean_ng_rel": float(np.mean([x["mean_ng_rel"] for x in ev])), "events": ev}
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def _r408():
    import row408_constant_rivals as R408
    R408.SCR, R408.KEEP = ROOT / "lab", ROOT / "records"
    R408.RO["W410"] = W410
    R408.SEEDS_OF["W410"] = SEEDS
    R408.WORLD_SIDE.add("W410")
    for p, ro in PLANT_RO.items():
        R408.RO[f"P{p:+.2f}"] = ro
        R408.SEEDS_OF[f"P{p:+.2f}"] = SEEDS
        R408.WORLD_SIDE.add(f"P{p:+.2f}")
    R408.FAMILY_OF["G_UNANCHORED"] = dict(FAMS)
    return R408


def specs():
    R408 = _r408()
    on = R408.R403B.on_base_spec
    sp = {}
    for c, v in GU.items():
        st = {} if c == "REL" else {"G_UNANCHORED": v}
        sp[c] = on({"set": dict(st)})
        sp["T" + c] = {"set": {**REL, **st}}
    return sp


def lab():
    R408 = _r408()
    return R408.Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    R408 = _r408()
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=R408.SA1_FILES + TGT_FILES)  # no row 115 patch: it is written for the earlier layout and is inert
        print("clone at", sha, "in", L.dir, flush=True)
    for k, v in specs().items():
        L.add_spec(k, v)


def stage_a_jobs(L):
    R408 = _r408()
    jobs = R408.J(L, "W410", "REL") + R408.J(L, "W26B", "REL")
    for p in PLANTS:
        jobs += R408.J(L, f"P{p:+.2f}", "REL")
    return jobs


def stage_b_jobs(L):
    R408 = _r408()
    jobs = []
    for kind in ("TGT", "W26E", "W26B", "W410", "SA1", "KA", "R30"):
        for c in GU:
            jobs += R408.J(L, kind, c)
    return jobs


def _agg(xs):
    return R26B.agg(xs)


def floor_a(L):
    import numpy as np
    R408 = _r408()
    res, ok = {}, {}
    st = RS.selftest()
    res["FL0"], ok["FL0"] = {"pass": st["pass"]}, st["pass"]
    w4 = R408.recs(L, "W410", "REL")
    wb = R408.recs(L, "W26B", "REL")
    f1 = {r["seed"]: r["digest"] == b["digest"] for r, b in zip(w4, wb)}
    res["FL1"], ok["FL1"] = f1, all(f1.values())
    syn = {}
    for s in w4[0]["stats"]["syn"]:
        rt = float(np.mean([r["stats"]["syn"][s]["r_true"] for r in w4]))
        sr = float(np.mean([r["stats"]["syn"][s]["S_rel"] for r in w4]))
        so = float(np.mean([r["stats"]["syn"][s]["S_obs"] for r in w4]))
        good = abs(sr - rt) <= 0.03 and (abs(float(s)) < 0.3 or np.sign(sr) == np.sign(float(s)))
        syn[s] = {"r_true": rt, "S_rel": sr, "S_obs": so, "pass": bool(good)}
    res["FL2"], ok["FL2"] = syn, all(x["pass"] for x in syn.values())
    pv = {p: [r["stats"]["S_rel"] for r in R408.recs(L, f"P{p:+.2f}", "REL")] for p in PLANTS}
    f3 = {f"{p:+.2f}": _agg(v) for p, v in pv.items()}
    gaps = {}
    for hi, lo in ((0.30, 0.0), (0.0, -0.30)):
        d = np.asarray(pv[hi]) - np.asarray(pv[lo])
        m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(len(d)))
        gaps[f"{hi:+.2f} - {lo:+.2f}"] = {"diff": m, "se": se, "pass": m >= 3 * se and m > 0}
    f3["gaps"] = gaps
    f3["pass"] = all(g["pass"] for g in gaps.values()) and f3["+0.30"]["mean"] > 0 and f3["-0.30"]["mean"] < 0
    res["FL3"], ok["FL3"] = f3, f3["pass"]
    der = float(np.mean([r["stats"]["S_rel_der"] for r in w4]))
    res["FL4"], ok["FL4"] = {"mean": der}, abs(der) <= 0.02
    bad = [f"{k} seed {r['seed']}" for k, rr in (("W410", w4), ("W26B", wb)) for r in rr
           if abs(r["stats"]["took"]["G_UNANCHORED"] - 1 / 8) > 1e-12 or any(r["stats"]["took"][x] != v for x, v in REL.items())]
    res["FL5"], ok["FL5"] = {"bad": bad}, not bad
    lo_sh = max(r["stats"]["max_left_out_share"] for r in w4)
    sd = min(r["stats"]["min_pre_sd"] for r in w4)
    res["FL6"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd, "pass": lo_sh <= 0.05 and sd > 0.02}
    a = _agg([r["stats"]["S_rel"] for r in w4])
    res["FL7"], ok["FL7"] = {"three_se": 3 * a["se"]}, 3 * a["se"] <= 0.03
    res["ok"] = ok
    if not res["FL6"]["pass"]:
        res["verdict"] = "ROW 410: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)"
    elif all(ok.values()):
        res["verdict"] = "ROW 410: FLOOR PASS"
    else:
        res["verdict"] = "ROW 410: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


def _run(L, jobs, deadline):
    R408 = _r408()
    return R408._run(L, jobs, deadline)


def go(hours):
    deadline = time.time() + float(hours) * 3600
    setup()
    L = lab()
    if not _run(L, stage_a_jobs(L), deadline):
        return print("chunk ended; run go again", flush=True)
    fa = floor_a(L)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(_slim(fa), indent=1, sort_keys=True))
    print(fa["verdict"], flush=True)
    if fa["verdict"] != "ROW 410: FLOOR PASS":
        return
    if not _run(L, stage_b_jobs(L), deadline):
        return print("chunk ended; run go again", flush=True)
    print("stage B done; run report", flush=True)


def _slim(x):
    if isinstance(x, dict):
        return {k: _slim(v) for k, v in x.items() if k not in ("events", "we", "wb", "tgt")}
    if isinstance(x, list):
        return [_slim(v) for v in x]
    if isinstance(x, float) and x != x:
        return None
    return x


def readings(L, key="S_rel"):
    R408 = _r408()
    out = {}
    for c, v in GU.items():
        a = _agg([r["stats"][key] for r in R408.recs(L, "W410", c)])
        p, ov = R26B.place(a, SIMON)
        out[f"{v:g}"] = {"cell": c, "agg": a, "place": p, "overlap": ov,
                         "line": (f"ROW 410 G_UNANCHORED {v:g}: r(PRE, NG) {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, "
                                  f"{a['I3'][1]:+.3f}]: {p} SIMONSMEIER'S 95% CI [-.150, .034]; {ov}")}
    groups = {k: [lv for lv, x in out.items() if x["place"] == k] for k in ("INSIDE", "ABOVE", "BELOW")}
    ms = [out[f"{v:g}"]["agg"]["mean"] for v in GU.values()]
    order = [GU[c] for c in GU]
    srt = [m for _, m in sorted(zip(order, ms))]
    mono = ("r RISES AS G_UNANCHORED RISES" if all(b > a for a, b in zip(srt, srt[1:])) else
            "r FALLS AS G_UNANCHORED RISES" if all(b < a for a, b in zip(srt, srt[1:])) else "r NOT MONOTONE IN G_UNANCHORED")
    summ = "ROW 410 G_UNANCHORED (mapped, against Simonsmeier et al. 2022 rNG -.059): " + "; ".join(
        f"{k} AT {', '.join(v)}" for k, v in groups.items() if v) + "; " + mono
    return out, summ


def report():
    import numpy as np
    R408 = _r408()
    L = lab()
    fa = floor_a(L)
    out = {"floor": _slim(fa), "mapping": MAPPING_LINE}
    if fa["verdict"] != "ROW 410: FLOOR PASS":
        out["verdict"] = fa["verdict"]
        return _write(out)
    wc = R408.world_constants(L)
    T = R408.targets()
    T["SIMON"] = RS.ci_target(*SIMON, "Simonsmeier et al. 2022 Table 2 rNG -.059 [-.150, .034]")
    V, X = {}, {}
    for c in GU:
        V[c], X[c] = R408.values_of(L, c, wc)
        w4 = R408.recs(L, "W410", c)
        V[c]["SIMON"] = [r["stats"]["S_rel"] for r in w4]
        X[c]["w410"] = {k: [r["stats"][k] for r in w4] for k in ("S_obs", "S_obs_B", "lat_r", "lat_r_share",
                                                                 "lat_r_common_max", "pre_mean", "mean_ng_rel")}
        bad = [r["seed"] for r in w4 if abs(r["stats"]["took"]["G_UNANCHORED"] - GU[c]) > 1e-12]
        assert not bad, (c, bad)
    rd, summ = readings(L)
    out["readings"], out["readings_summary"] = rd, summ
    out["beside_readings"] = {k: readings(L, k)[1] for k in ("S_obs", "S_obs_B", "lat_r", "lat_r_share", "lat_r_common_max")}
    out["beside_levels"] = {f"{v:g}": {k: _agg(X[c]["w410"][k])["mean"] for k in X[c]["w410"]} for c, v in GU.items()}
    adm, rel_fail = R408.admissibility(V, X, list(GU))
    mv = {}
    for t in T:
        best = None
        for c in GU:
            if c == "REL":
                continue
            d = np.asarray(V[c][t], float) - np.asarray(V["REL"][t], float)
            m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(len(d)))
            mvd = (abs(m) >= R408.R108.K * se) if se > 0 else (m != 0)
            if best is None or (mvd and not best["moves"]) or (mvd == best["moves"] and abs(m) > abs(best["shift"])):
                best = {"cell": c, "shift": m, "se": se, "moves": bool(mvd)}
        mv[t] = best
    fams = {f: [c] for f, c in FAMS.items()}
    okf = {f: cs for f, cs in fams.items() if adm[cs[0]]["admissible"]}
    vals = {c: {t: V[c][t] for t in T} for c in GU}
    r_un = RS.score(fams, vals, T, n_boot=NBOOT, seed=BOOT_SEED)
    r = RS.score(okf, vals, T, n_boot=NBOOT, seed=BOOT_SEED) if okf else None
    pl = dict(vals)
    pl.update(RS.plant_family(vals, T, "REL"))
    rp = RS.score({**fams, "PLANT": ["PLANT"]}, pl, T, n_boot=500, seed=BOOT_SEED)
    fl8 = {"top": rp["top"], "posterior": rp["families"]["PLANT"]["posterior"], "p_top": rp["families"]["PLANT"]["p_top"]}
    fl8["pass"] = fl8["top"] == "PLANT" and fl8["posterior"] >= 0.5 and fl8["p_top"] >= 0.8
    out["floor"]["FL8"] = fl8
    if not fl8["pass"]:
        out["verdict"] = "ROW 410: FLOOR FAIL: NOT READ (FL8)"
        return _write(out)
    line, top = R408.verdict_const("G_UNANCHORED", r, r_un, adm, mv, T)
    line = line.replace("ROW 408", "ROW 410")
    out["rival"] = {"line": line, "top": top, "moves": mv, "admissibility": adm, "rel_fail": rel_fail,
                    "score": _slim(r), "score_unconstrained": _slim(r_un)}
    zs = {f: (r or r_un)["families"][f]["best_cell_z"]["SIMON"] for f in (r or r_un)["families"]}
    out["simon_z"] = zs
    if all(abs(z) > 2 for z in zs.values()):
        out["no_level_line"] = ("ROW 410: NO G_UNANCHORED LEVEL REACHES SIMONSMEIER UNDER THE MAPPING; THE GAP IS ANOTHER "
                                "COMPONENT'S (A MODEL CHANGE, PROPOSED NOT MADE)")
    sens = {}
    alt = {"S1_S_obs": ("S_obs", SIMON), "S2_S_obs_B": ("S_obs_B", SIMON), "S3_primary_stratum": (None, PRIMARY_STRATUM)}
    for nm, (key, src) in alt.items():
        TT = dict(T)
        TT["SIMON"] = RS.ci_target(*src)
        vv = {c: dict(vals[c]) for c in GU}
        if key:
            for c in GU:
                vv[c]["SIMON"] = X[c]["w410"][key]
        q = RS.score(okf or fams, vv, TT, n_boot=NBOOT, seed=BOOT_SEED)
        sens[nm] = {"top": q["top"], "p": q["families"][q["top"]]["posterior"]}
    for nm, use in (("S4_SIMON_alone", ["SIMON"]), ("S5_without_SIMON", [t for t in T if t != "SIMON"])):
        q = RS.score(okf or fams, {c: {t: vals[c][t] for t in use} for c in GU}, {t: T[t] for t in use},
                     n_boot=NBOOT, seed=BOOT_SEED)
        sens[nm] = {"top": q["top"], "p": q["families"][q["top"]]["posterior"]}
    out["sensitivities"] = sens
    out["caveat"] = CAVEAT
    return _write(out)


MAPPING_LINE = ("ROW 410 MAPPING (FROM THE SOURCE): PRIOR = THE PRETEST SCORE ON THE TEST'S OWN FIXED SCALE (ABSOLUTE, ONE "
                "SCALE FOR EVERY LEARNER); GAIN = (POST - PRE) / (SCALE MAXIMUM - PRE), THE TEST'S MAXIMUM, NOT THE "
                "LEARNER'S LIMIT; NOT RESIDUAL, NOT RELATIVE TO THE LEARNER'S CEILING")
CAVEAT = ("development evidence on spent seeds; the mapping is the source's, the instrument the model's test of one "
          "component; one constant at a time; no advice read; a proposal is not an adoption: a default changes only by "
          "David's decision")


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(_slim(out), indent=1, sort_keys=True, default=float))
    lines = ["# Row 410: the prior-knowledge mapping for G_UNANCHORED, and its rival re-score", "",
             out["mapping"], "", "## Floor", "", out["floor"]["verdict"], ""]
    if "readings" in out:
        lines += ["## Readings (S_rel)", ""] + [x["line"] for x in out["readings"].values()] + ["", out["readings_summary"],
                                                                                              "", "Beside:"]
        lines += [f"- {k}: {v}" for k, v in out["beside_readings"].items()] + [""]
    if "rival" in out:
        lines += ["## Rival re-score", "", out["rival"]["line"], ""]
        if "no_level_line" in out:
            lines += [out["no_level_line"], ""]
        lines += ["Sensitivities: " + json.dumps(out["sensitivities"]), "", "Caveat: " + out["caveat"]]
    if "verdict" in out:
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
        print(json.dumps(_slim(floor_a(lab())), indent=1, default=float))
    else:
        raise SystemExit("go [hours] | report | floor")
