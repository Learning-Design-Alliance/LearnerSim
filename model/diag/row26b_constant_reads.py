"""
work queue row 26, the report-only reads its sourcing asked for (diag/README.md "Row 26: sourcing the judgement constants",
asks 1, 2, 3 and 5; readings in diag/SOURCE-CHECKS.md "Row 26"). DEVELOPMENT EVIDENCE ON SPENT SEEDS: readings
on the release base, report-only. Nothing here fits, adopts or changes a constant: constants.yaml and every pinned file
(world.py, patterns.py, the simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml,
target_registry.py) are untouched; constants are set per job on a clone. No corpus is opened; spent seeds only (clone_lab
asserts it in every job). This docstring is the pre-registration; the file is committed alone, before any run of it.

NOT RUN, deliberately: row 26's fourth ask (first-practice accuracy after a lesson over G_LESSON x START_SCALE). Its
observable is the source of IAFM_theta, a staged held-out target, and is not this row's to read.

HELD-OUT CHECK (holdout.yaml, shared/holdout.py, targets.yaml roles, read before choosing the readouts). The two new
readouts below are not the statistic of any target: P8_pre_gain (held-out) is patterns.py's corr(pre-test score,
post - pre) across learners over a year on observed test scores; G4_skip (held-out) is corr(share skipped, post-test);
G4_wa and G1_pav (G1R_pav tuned) correlate goals with harvesting or the end test. Neither readout computes a test score,
an achievement measure or any of those statistics, and no patterns.py statistic is called. E1-E9 are evaluator advice
comparisons, not targets. E10 is held out of the advice and is not read here.

THE BASE: release_base.py, imported (REL, HARNESS); advice jobs use row403b_open_cells.rb_readout, which asserts the base
on every design world it installs (release_base.assert_module) and records what it found; world jobs set REL plus the
variant on the clone's world module and call release_base.assert_module before building. One deliberate second base,
QC0 = REL with QUIT_CURVE 0 (asked for: the source's linear form), asserted as REL except QUIT_CURVE, which must be 0.
Clone: lab/clone_lab.py frozen at HEAD, edit/ = HEAD + diag/row115_slot_tau.patch (inert at default), the same tree as
row 403b, so FLB0 can compare records across the two labs.

PART B1: Q_RUN (Johansson, Savi, van der Maas & Hofman 2024, PsyArXiv preprint: beta .81 per sequential error, addition;
  .74, subtraction; random-slope SD .37 and .35; grades 3-8; SOURCE-CHECKS "Row 26"). Specs on E1-E9 (readout "rb-e19",
  row 403b's: designs a (base, no_quitting), b, c), all 31 spent seeds: QR074 (Q_RUN .74), QR081 (.81) on the release
  base (QUIT_CURVE 2: Q_RUN is the step at the first error, QC_KSTEP the step from the second, so the source's average
  per-error slope does not map one to one); QC0 (QUIT_CURVE 0, Q_RUN .5), QC0_QR074, QC0_QR081 on QC0, where world.py's
  rule is linear in the error run like the source's. The between-learner SD of the slope (.36) is NOT EXPRESSIBLE by an
  override without editing world.py: quit_chance multiplies one module scalar Q_RUN by w.err_run[idx, d] (and by
  min(err_run, 1) under QUIT_CURVE 2); a per-learner slope needs an array indexed by idx, a code change, and world.py is
  pinned. Registered line: "ROW 26b Q_RUN SLOPE SD .36: NOT EXPRESSIBLE BY AN OVERRIDE (one scalar Q_RUN multiplies
  err_run[idx, d] in world.quit_chance; a per-learner slope needs a code change to world.py, which is pinned); NOT RUN".
PART B2: NOTICE_K at 0.75, 1.5 and 3 (NK075, NK15, NK3; Gick & Holyoak 1983 bound 0.75-7.1, below row 109's screen box
  4-16), same readout and seeds, against REL.
PART B3: r(prior knowledge, normalized lesson gain) over G_UNANCHORED 1/15 (".067", odds x0.5 of 1/8), 1/8 (REL), .25,
  .5 and 1, against Simonsmeier, Flaig, Deiglmayr, Schalk & Schneider 2022 (Educ. Psychol. 57(1), p. 11, Table 2): r_NG
  = -.059, 95% CI [-.150, .034], 697 effect sizes, 69 studies; prediction interval [-.688, .621].
  THE READOUT, defined from the code and the source. The source correlates pretest knowledge of the content with the
  normalized gain (post - pre) / (max - pre) on the same content. In world.py a curriculum lesson (world.lessons, on its
  schedule: day % DAYS_PER_COMP == 0, one component q per taught domain) adds gain = G_LESSON rate prep (1 - theta/L),
  times G_UNANCHORED when the lesson is not encoded (encoding rises with anchor strength, i.e. coupled knowledge), and
  halved for a hybrid. So, per curriculum lesson event (taught domain d, component k = comp(d, q)), over the 1500
  learners: prior = theta[:, k] just before the lesson (the content's own level, the analogue of a pretest), NG =
  (theta[:, k] just after - prior) / (L[:, k] - prior), with L = w.limit() just before (the learner's own ceiling, the
  model's "max"; row 26's definition). Learners with L - prior <= 1e-9 are left out (counted). The event's r is Pearson's
  r(prior, NG); a seed's r is the Fisher-z mean over its events; the reading is the mean of the 31 seeds' r, with SE =
  SD / sqrt(31), 95% t interval and I3 = +- 3 SE. The world: W.build(seed), N 1500 (world.py's default), release base
  plus the variant, 180 school days (world.school_day; the first year up to SUMMER_AT; lessons on days 0, 45, 90, 135:
  16 events a seed). The capture wraps the module's lessons (the outermost wrapper, as school_day calls it) and computes
  anchor_strength and limit before the call (both pure: no draw, no state). Beside, deciding nothing: prior as
  theta / L; prior as anchor strength A (coupled components, what encoding reads); NG with a common max (the cohort's
  largest L for that component); the mean NG.
PART B4: r(performance-avoidance, share of assigned work skipped) at SKIP_PAV .53 (SP053), .6 (REL) and .94 (SP094),
  against Schwinger, Trautner, Puetz, Fabianek, Lemmer, Lauermann & Wirthwein 2022 (J. Educ. Psychol. 114(3), Table 3):
  performance-avoidance goals with academic self-handicapping r = .272, 95% CI [.231, .312], k 62.
  HOW SELF-HANDICAPPING IS MAPPED TO SKIPPING (as row 26 did): self-handicapping, mostly self-reported on the Academic
  Self-Handicapping Scale and broader than leaving work undone, stands for the model's skipping of assigned work, the
  behaviour SKIP_PAV weights (world.school_day: skip ~ Binomial(base, sigmoid(SKIP_BASE + GOAL_SCALE GOAL_SCALE_GB
  (SKIP_WA wa + SKIP_PAV pav - SKIP_MAP map) - BEL_SKIP (belonging - [sealed]) ...))). This is the same mapping as G4_skip's
  declared mismatch in targets.yaml. THE READOUT: same world runs as B3 (one job gives both). Per taught domain d: pav =
  the mean over the 180 days of world.goals(w, all, d)[:, PAV] read before each day's events (the value that day's skip
  draw uses); share = w.skipped[:, d] / w.assigned[:, d] over the window; r(pav, share) across the 1500 learners; a
  seed's r is the Fisher-z mean over the 4 taught domains; the reading as in B3. Beside, deciding nothing: pav read at
  the reliability patterns.GOAL_REL gives it (.74, PALS; noise N(0, SD sqrt(.26/.74)) from its own stream), since the
  source's goals are self-reported scales.

RULES AND VERDICT STRINGS (fixed here; all report-only).
  B1, B2 (row 108's rule, imported: summarise on each spec's own 31 seeds, M .05 SD a judgement, .02 and .10 beside, K 3;
  paired shift against its base with 3 SE beside). For each spec X with base Y (REL, or QC0 for QC0_*; QC0 itself
  against REL) and comparison c in E1, E2, E3, E6, E7, E9:
     "ROW 26b: <X> <c> UNCHANGED (<label>)" or "ROW 26b: <X> <c> CHANGED (<Y's label> -> <X's label>) [tag]", tags as
     row 403's change_line (RECOMMENDATION CHANGES, NOW OPEN, NOW SETTLED, OPEN, OTHER KIND).
     Per spec: "ROW 26b <X> (against <Y>): NO RECOMMENDATION CHANGES ON E1-E9" or "ROW 26b <X> (against <Y>):
     RECOMMENDATION CHANGES AT <c (old -> new)>; ...", followed, where any, by "; OTHER LABEL CHANGES AT <c>; ..." and
     "; MOVES AT 3 SE: <c>; ...".
  B3, per level v: "ROW 26b G_UNANCHORED <v>: r(prior, NG) <r> [I3 <lo>, <hi>]: INSIDE | ABOVE | BELOW SIMONSMEIER'S 95%
     CI [-.150, .034]" (by the point estimate; "I3 OVERLAPS THE CI" or "I3 CLEAR OF THE CI" appended). Summary:
     "ROW 26b G_UNANCHORED: INSIDE AT <levels>; ABOVE AT <levels>; BELOW AT <levels>; r <FALLS | RISES> AS G_UNANCHORED
     RISES | r NOT MONOTONE IN G_UNANCHORED" (empty groups left out).
  B4, per level v: "ROW 26b SKIP_PAV <v>: r(pav, share skipped) <r> [I3 <lo>, <hi>]: INSIDE | ABOVE | BELOW SCHWINGER'S
     95% CI [.231, .312]" (same appendix). Summary as B3's with SKIP_PAV and Schwinger.
  Overall: "ROW 26b: FLOOR PASS" with the lines above, or "ROW 26b: FLOOR FAIL: NOT READ (<checks>)", by part: a failure
  of an advice check (FLB*) withholds B1 and B2, of a world check (FLW*) withholds B3 and B4.

FLOOR (centres written before any run).
  FLB0 SAME TREE, SAME NUMBERS: "rb-e19" REL comps E1, E2, E3, E6, E7, E9 equal row 403b's kept "rb-full" REL records
       on seeds 0 and 1, and E6, E7, E9 equal row 403b's kept "rb-bc" REL records on all 31 seeds (read from row 403b's
       kept directory in the scratch). Centre: identical.
  FLB1 BASE: every advice record's rel_took is release_base.REL (REL, Q*, NK*, INF) or REL with QUIT_CURVE 0 (QC0*),
       base_kind as expected per spec.
  FLB2 PLANTS on REL's own "rb-e19" records (31 seeds): each of E1, E2, E3 (and any other SETTLED ARM or REFERENCE
       AHEAD comparison) negated reads the opposite class, tagged [RECOMMENDATION CHANGES]; +.10 and -.10 SD added to
       E6's and E9's g (where NO MATERIAL DIFFERENCE) read ARM AHEAD and REFERENCE AHEAD.
  FLB3 INERT, FAMILY-MATCHED: INF (FACT_G_STAB 30, fact path only) on "rb-e19", seeds 0-7: E1, E2, E3, E6, E7, E9 comps
       bit-identical to REL's. Centre exactly 0.
  Reported beside FLB (deciding nothing): whether Q_RUN and NOTICE_K reach each comparison (per-seed d bit-identical to
       the base's at every seed = DOES NOT REACH).
  FLW1 THE CAPTURE IS INERT: a world run without the lessons wrapper ("world-nowrap") equals the captured run by the
       digest of its final theta, skipped and assigned arrays, REL seeds 0 and 1.
  FLW2 B3 PLANTED CORRELATION, in the world: readouts "world-plant-ng<rho>" replace each curriculum lesson's result, after
       the real call, by theta = prior + (L - prior) clip(.30 + .05 (rho z + sqrt(1 - rho^2) e), 0, 1), z = prior
       standardised over the event's learners, e ~ N(0, 1) from its own stream [seed, 2626, day]; rho in +.30, -.30,
       -.06 (the source's size) and 0 (the inert plant), seeds 0-7 on REL. Pass: |mean r - rho| <= .03 at each, and
       its sign equals rho's for rho != 0.
  FLW3 B3 DERANGED CONTROL on REL's 31 seeds: prior paired with NG through a derangement of the event's learners (no
       learner with itself; family = the lesson event; own stream [seed, 2627, day, column]): |mean r| <= .02.
  FLW4 B4 PLANTED CORRELATION on REL's 31 worlds, at the window's end: skipped replaced by rint(assigned clip(.20 + .04
       (rho z(pav) + sqrt(1 - rho^2) e), 0, 1)), e from stream [seed, 2629, d, plant], and read by the same function as
       the real readout; rho in +.30, -.30, +.27 and 0. Pass as FLW2. (It checks the readout from the world's arrays on;
       the in-world skip draw is world.py's, pinned.)
  FLW5 B4 DERANGED CONTROL: pav paired with share through a derangement of the domain's learners (stream [seed, 2628,
       d, 1]): |mean r| <= .02.
  FLW6 THE CONSTANTS TOOK: each G_UNANCHORED level's mean NG differs from REL's on every seed; each SKIP_PAV level's total
       skipped differs from REL's on every seed; every world record ran on REL (assert_module) with its variant set.

PRIORS (before any run). B1: a higher Q_RUN raises quitting after an error; E1 (spaced retrieval against massed
practice, quitting on) should move toward the spaced arm, since massed practice's long sitting meets more error runs;
E2 (quitting off) cannot move much. B2: row 109 found NOTICE_K's ends moving nothing at 3 SE; a slope four to ten times
smaller may reach E6/E7 (worked examples) through noticing, size unknown. B3: with G_UNANCHORED 1/8, a high-anchor (and so
high-prior) learner keeps the full gain and an unencoded one an eighth, so r should be clearly positive, falling toward
the rate-only correlation as G_UNANCHORED rises to 1 (row 26: "a gain that is an eighth for unanchored learners
predicts a clearly positive r"). B4: SKIP_PAV enters times GOAL_SCALE .3, and goals vary over time, so r may be small;
it should rise with SKIP_PAV.

COMPUTE AND PLACEMENT (section 11; local only):
  | job                         | n   | measured s/job                      | peak memory | source                          | device                     | limit |
  | rb-e19 (designs a, a, b, c)  | 287 | about 59 (17.6 + 17.4 + 15.9 + 4.7 + start) | about 140 MB | diag/out/row403b/timing.json | local, 4 workers, nice 10 | bash cgroup 13,674 MB |
  | world year (180 days, N 1500) | 251 | about 32 (0.5 + 28.9 + start)      | about 181 MB | diag/out/row403b/timing.json    | local, 4 workers, nice 10 | same |
  Projected wall: (287 x 59 + 251 x 32) / 4 = about 1.7 h (x1.2: 2.1 h), after row 403b's run (at most 4 workers in all).
  Launched detached with a tracked watcher (pgrep loop, sleep 120, timeout 7200000, restarted at its limit), resumable
  (per-job records are the checkpoint). Per-seed records stay in the scratch; aggregates only in diag/out/row26b/.
  Disclosed: before this commit the world readout's job code was smoke-run once on the repository tree (seed 0, 46 and
  2 days, a plant of +.30) to check that it runs; only its output keys and counts were printed, no value was seen.
  Row 403b's run (registered an earlier commit) was in progress; none of its outputs had been read.

AMENDMENT 1 (22 Nov 2026, Denver, after the report had printed; committed before the report is rerun). The per-spec line's
"OTHER LABEL CHANGES AT" list tested `"CHANGED" in line`, which every "UNCHANGED" line also passes, so the registered code
listed all six comparisons for every spec. The fix tests " CHANGED (" (the change_line's own form) and changes nothing
else: no rule, threshold, string, floor check or run. Everything the report printed was seen before this amendment (the
floor, the B1/B2 table and lines, the B3 and B4 lines). The lines as the registered code prints them are kept beside the
amended ones in report.json (amendment_1_registered_lines).

    LDA_SCRATCH_DIR=<scratch> EMU_SCRATCH=<scratch>/emu python3 diag/row26b_constant_reads.py setup | go [hours] | report
"""
from __future__ import annotations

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
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402  (the release base, defined once:)
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import row108_advice as R108  # noqa: E402
import row115_eval_defaults as R115  # noqa: E402
import row403b_open_cells as R403B  # noqa: E402  (the narrowed advice readout and its base checks)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row26b" / "lab"
KEEP = _paths.scratch_root() / "row26b" / "records"
KEEP403B = R403B.KEEP
OUT = HERE / "out" / "row26b"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
S8 = SEEDS[:8]
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
COMPS = ["E1", "E2", "E3", "E6", "E7", "E9"]
E19 = Readout.custom("row403b_open_cells:rb_readout", {"part": "e19"}, name="rb-e19")
DAYS = 180
WORLD = Readout.custom("row26b_constant_reads:world_readout", {"days": DAYS}, name="world-y1")
NOWRAP = Readout.custom("row26b_constant_reads:world_readout", {"days": DAYS, "nowrap": True}, name="world-nowrap")
NG_PLANTS = [0.30, -0.30, -0.06, 0.0]
SK_PLANTS = [0.30, -0.30, 0.27, 0.0]
PLANT_RO = {p: Readout.custom("row26b_constant_reads:world_readout", {"days": DAYS, "plant_ng": p},
                              name=f"world-plant-ng{p:+.2f}") for p in NG_PLANTS}
GU_LV = {"GU067": 1 / 15, "REL": 1 / 8, "GU25": 0.25, "GU5": 0.5, "GU1": 1.0}
SP_LV = {"SP053": 0.53, "REL": 0.6, "SP094": 0.94}
SIMONSMEIER = (-0.059, -0.150, 0.034)
SCHWINGER = (0.272, 0.231, 0.312)
QSPECS = {"QR074": ("REL", {"Q_RUN": 0.74}), "QR081": ("REL", {"Q_RUN": 0.81}), "QC0": ("REL", {}),
          "QC0_QR074": ("QC0", {"Q_RUN": 0.74}), "QC0_QR081": ("QC0", {"Q_RUN": 0.81})}
NSPECS = {"NK075": ("REL", {"NOTICE_K": 0.75}), "NK15": ("REL", {"NOTICE_K": 1.5}), "NK3": ("REL", {"NOTICE_K": 3.0})}
SLOPE_SD_LINE = ("ROW 26b Q_RUN SLOPE SD .36: NOT EXPRESSIBLE BY AN OVERRIDE (one scalar Q_RUN multiplies err_run[idx, d] "
                 "in world.quit_chance; a per-learner slope needs a code change to world.py, which is pinned); NOT RUN")
PAV_REL = 0.74  # patterns.GOAL_REL[W.PAV] (PALS, Midgley et al. 2000), beside only


# ------------------------------------------------------------------------------------------------ job side
def _corr(x, y):
    import numpy as np
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x - x.mean(), y - y.mean()
    den = math.sqrt(float((x * x).sum() * (y * y).sum()))
    return float((x * y).sum() / den) if den > 0 else float("nan")


def _derange(n, rng):
    """A derangement of range(n): no element maps to itself (world._goal_derange's construction)."""
    import numpy as np
    p = rng.permutation(n)
    out = np.empty(n, int)
    out[p] = np.roll(p, -1)
    return out


def _zmean(rs):
    import numpy as np
    rs = [r for r in rs if r == r]
    return float(np.tanh(np.mean(np.arctanh(np.clip(rs, -0.999999, 0.999999))))) if rs else float("nan")


def skip_r(pav, skipped, assigned):
    """B4's readout: per taught domain r(pav, share skipped), Fisher-z mean over domains."""
    import numpy as np
    share = skipped / np.maximum(assigned, 1)
    per = [_corr(pav[:, i], share[:, i]) for i in range(pav.shape[1])]
    return _zmean(per), per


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
    assert R403B.base_kind(sets) == "rel", "world readouts run on the release base only"
    RB.assert_module(W)
    assert W.N_LEARNERS == 1500
    days = int(params["days"])
    plant = params.get("plant_ng")
    w = W.build(seed)
    n = W.N_LEARNERS
    taught = list(W.TAUGHT)
    events = []
    if not params.get("nowrap"):
        orig = W.lessons

        def lessons_cap(w_, *a, **k):
            if a or k or w_.day % W.DAYS_PER_COMP or w_.day // W.DAYS_PER_COMP >= W.PER_DOMAIN:
                return orig(w_, *a, **k)
            q = w_.day // W.DAYS_PER_COMP
            ks = [W.comp(d, q) for d in taught]
            Lf = w_.limit()
            th0, L = w_.theta[:, ks].copy(), Lf[:, ks].copy()
            A = W.anchor_strength(w_, ks, Lf).copy()
            r = orig(w_)
            if plant is not None:
                z = (th0 - th0.mean(0)) / th0.std(0)
                e = np.random.default_rng([int(seed), 2626, int(w_.day)]).standard_normal(th0.shape)
                ng = np.clip(0.30 + 0.05 * (plant * z + math.sqrt(1 - plant * plant) * e), 0, 1)
                w_.theta[:, ks] = th0 + (L - th0) * ng
            events.append({"day": int(w_.day), "ks": ks, "th0": th0, "th1": w_.theta[:, ks].copy(), "L": L, "A": A})
            return r

        W.lessons = lessons_cap
    pav_sum = np.zeros((n, len(taught)))
    for _ in range(days):
        allx = np.arange(n)
        for i, d in enumerate(taught):
            pav_sum[:, i] += W.goals(w, allx, d)[:, W.PAV]
        W.school_day(w)
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned}
    stats = {"took": {k: getattr(W, k) for k in list(REL) + ["G_UNANCHORED", "SKIP_PAV"]}, "days": days,
             "n_events": len(events)}
    if not params.get("nowrap"):
        ev = []
        for e in events:
            for c in range(len(e["ks"])):
                th0, th1, L, A = e["th0"][:, c], e["th1"][:, c], e["L"][:, c], e["A"][:, c]
                ok = (L - th0) > 1e-9
                ng = (th1[ok] - th0[ok]) / (L[ok] - th0[ok])
                ngc = (th1[ok] - th0[ok]) / (L.max() - th0[ok])
                pi = _derange(int(ok.sum()), np.random.default_rng([int(seed), 2627, e["day"], c]))
                ev.append({"day": e["day"], "k": int(e["ks"][c]), "n": int(ok.sum()), "left_out": int((~ok).sum()),
                           "r": _corr(th0[ok], ng), "r_share": _corr((th0 / L)[ok], ng), "r_anchor": _corr(A[ok], ng),
                           "r_common_max": _corr(th0[ok], ngc), "r_deranged": _corr(th0[ok][pi], ng),
                           "mean_ng": float(ng.mean())})
        stats["b3"] = {"r": _zmean([x["r"] for x in ev]), "r_share": _zmean([x["r_share"] for x in ev]),
                       "r_anchor": _zmean([x["r_anchor"] for x in ev]), "r_common_max": _zmean([x["r_common_max"] for x in ev]),
                       "r_deranged": _zmean([x["r_deranged"] for x in ev]),
                       "mean_ng": float(np.mean([x["mean_ng"] for x in ev])), "events": ev}
        pav = pav_sum / days
        sk, asg = w.skipped[:, taught].copy(), w.assigned[:, taught].copy()
        r, per = skip_r(pav, sk, asg)
        noisy = np.column_stack([pav[:, i] + np.random.default_rng([int(seed), 2628, d, 0]).normal(
            scale=pav[:, i].std() * math.sqrt((1 - PAV_REL) / PAV_REL), size=n) for i, d in enumerate(taught)])
        der = np.column_stack([pav[_derange(n, np.random.default_rng([int(seed), 2628, d, 1])), i]
                               for i, d in enumerate(taught)])
        plants = {}
        for j, rho in enumerate(SK_PLANTS):
            cols = []
            for i, d in enumerate(taught):
                z = (pav[:, i] - pav[:, i].mean()) / pav[:, i].std()
                e = np.random.default_rng([int(seed), 2629, d, j]).standard_normal(n)
                share = np.clip(0.20 + 0.04 * (rho * z + math.sqrt(1 - rho * rho) * e), 0, 1)
                cols.append(np.rint(asg[:, i] * share))
            plants[f"{rho:+.2f}"] = skip_r(pav, np.column_stack(cols), asg)[0]
        stats["b4"] = {"r": r, "per_domain": per, "r_pav_at_rel": skip_r(noisy, sk, asg)[0],
                       "r_deranged": skip_r(der, sk, asg)[0], "plants": plants,
                       "skipped_total": float(sk.sum()), "share_mean": float((sk / np.maximum(asg, 1)).mean()),
                       "pav_mean": float(pav.mean()), "pav_sd": float(pav.std())}
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def qc0_set(delta):
    return {**REL, "QUIT_CURVE": 0, **delta}


def specs() -> dict:
    on = R403B.on_base_spec
    sp = {"REL": on({}), "INF": on({"set": {"FACT_G_STAB": 30.0}}),
          "QC0": {"set": qc0_set({}), "harness": dict(HARNESS)}}
    for x, (b, d) in {**QSPECS, **NSPECS}.items():
        if x == "QC0":
            continue
        sp[x] = {"set": qc0_set(d), "harness": dict(HARNESS)} if b == "QC0" else on({"set": d})
    for x, v in GU_LV.items():
        if x != "REL":
            sp[x] = {"set": {**REL, "G_UNANCHORED": v}}
    for x, v in SP_LV.items():
        if x != "REL":
            sp[x] = {"set": {**REL, "SKIP_PAV": v}}
    sp["WREL"] = {"set": dict(REL)}
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(R115.PATCH, label="row115_slot_tau.patch (SLOT_TAU = .05, the literal)")
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _wname(x):
    return "WREL" if x == "REL" else x


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    adv = ["REL"] + list(QSPECS) + list(NSPECS)
    stages = [
        [j(WORLD, "WREL", s) for s in SEEDS] + [j(NOWRAP, "WREL", s) for s in (0, 1)]
        + [j(PLANT_RO[p], "WREL", s) for p in NG_PLANTS for s in S8]
        + [j(WORLD, _wname(x), s) for x in list(GU_LV) + list(SP_LV) if x != "REL" for s in SEEDS],
        [j(E19, x, s) for x in adv for s in SEEDS] + [j(E19, "INF", s) for s in S8],
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    print("all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ reading
def _load(L, ro, spec, seeds):
    r = L.load(ro, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (ro.name, spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _comp(recs, c, f):
    return [r["stats"]["comp"][c][f] for r in recs]


def agg(xs):
    import numpy as np
    from scipy import stats as st
    x = np.asarray(xs, float)
    m, se = float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))
    t = st.t.ppf(0.975, len(x) - 1)
    return {"mean": m, "se": se, "ci95": [m - t * se, m + t * se], "I3": [m - 3 * se, m + 3 * se], "n": len(x)}


def place(a, src):
    _, lo, hi = src
    p = "INSIDE" if lo <= a["mean"] <= hi else "ABOVE" if a["mean"] > hi else "BELOW"
    ov = "I3 OVERLAPS THE CI" if a["I3"][1] >= lo and a["I3"][0] <= hi else "I3 CLEAR OF THE CI"
    return p, ov


def summary_line(name, rows, src_name):
    groups = {k: [lv for lv, v in rows.items() if v["place"] == k] for k in ("INSIDE", "ABOVE", "BELOW")}
    parts = [f"{k} AT {', '.join(v)}" for k, v in groups.items() if v]
    ms = [v["agg"]["mean"] for v in rows.values()]
    d = [b - a for a, b in zip(ms, ms[1:])]
    mono = (f"r FALLS AS {name} RISES" if all(x < 0 for x in d) else f"r RISES AS {name} RISES" if all(x > 0 for x in d)
            else f"r NOT MONOTONE IN {name}")
    return f"ROW 26b {name} (against {src_name}): " + "; ".join(parts + [mono])


def adv_block(L, x, y, recs, base_recs):
    import numpy as np
    lines, rec_ch, other, other_reg, moves, reach = [], [], [], [], [], {}
    out = {}
    for c in COMPS:
        s = R108.summarise(_comp(recs, c, "g"), _comp(recs, c, "d"))
        b = R108.summarise(_comp(base_recs, c, "g"), _comp(base_recs, c, "d"))
        D = np.array(_comp(recs, c, "g")) - np.array(_comp(base_recs, c, "g"))
        sh, se = float(D.mean()), float(D.std(ddof=1) / math.sqrt(len(D)))
        reach[c] = not np.array_equal(_comp(recs, c, "d"), _comp(base_recs, c, "d"))
        ln = R403B.change_line(f"{x} {c}", b["primary"]["label"], s["primary"]["label"], head="ROW 26b:")
        lines.append(ln)
        if ln.endswith("[RECOMMENDATION CHANGES]"):
            rec_ch.append(f"{c} ({b['primary']['label']} -> {s['primary']['label']})")
        elif " CHANGED (" in ln:  # Amendment 1: "UNCHANGED" contains "CHANGED"
            other.append(c)
        if "CHANGED" in ln and not ln.endswith("[RECOMMENDATION CHANGES]"):
            other_reg.append(c)  # the registered code's test, kept to print the registered line beside
        if se > 0 and abs(sh) >= R108.K * se:
            moves.append(f"{c} {sh:+.3f}")
        out[c] = {"g": s["g"], "se": s["se_g"], "I3": s["primary"]["I3"], "label": s["primary"]["label"],
                  "sensitivity": s["sensitivity"], "base_label": b["primary"]["label"], "base_g": b["g"],
                  "shift": sh, "se_shift": se, "reaches": reach[c], "line": ln}
    v = (f"ROW 26b {x} (against {y}): " + ("NO RECOMMENDATION CHANGES ON E1-E9" if not rec_ch else
                                           "RECOMMENDATION CHANGES AT " + "; ".join(rec_ch)))
    v_reg = v + ("; OTHER LABEL CHANGES AT " + ", ".join(other_reg) if other_reg else "")
    if other:
        v += "; OTHER LABEL CHANGES AT " + ", ".join(other)
    if moves:
        v += "; MOVES AT 3 SE: " + ", ".join(moves)
        v_reg += "; MOVES AT 3 SE: " + ", ".join(moves)
    return {"comparisons": out, "lines": lines, "verdict": v, "verdict_as_registered": v_reg, "reaches": reach}


def report():
    import numpy as np
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; report-only readings on the release base",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "seeds": SEEDS,
           "not_run": {"row 26 ask 4 (first-practice accuracy, G_LESSON x START_SCALE)":
                       "its observable is the source of IAFM_theta, a staged held-out target", "Q_RUN slope SD": SLOPE_SD_LINE}}
    # ---------------- advice floor
    rel = _load(L, E19, "REL", SEEDS)
    rel_by = {r["seed"]: r for r in rel}
    k = lambda ro, s: json.loads((KEEP403B / ro / "edit" / "REL" / f"seed{s}.json").read_text())  # noqa: E731
    FLB0 = {"vs_403b_full": {s: all(rel_by[s]["stats"]["comp"][c] == k("rb-full", s)["stats"]["comp"][c] for c in COMPS)
                             for s in (0, 1)},
            "vs_403b_bc": {s: all(rel_by[s]["stats"]["comp"][c] == k("rb-bc", s)["stats"]["comp"][c] for c in ("E6", "E7", "E9"))
                           for s in SEEDS}}
    FLB0["pass"] = all(FLB0["vs_403b_full"].values()) and all(FLB0["vs_403b_bc"].values())
    adv = {"REL": rel}
    for x in list(QSPECS) + list(NSPECS):
        adv[x] = _load(L, E19, x, SEEDS)
    inf = _load(L, E19, "INF", S8)
    bad = []
    for x, recs in list(adv.items()) + [("INF", inf)]:
        want = "rel_qc0" if x.startswith("QC0") else "rel"
        for r in recs:
            if r["stats"]["base_kind"] != want:
                bad.append(f"{x} seed {r['seed']}: {r['stats']['base_kind']}")
            for t in r["stats"]["rel_took"]:
                exp = {**REL, "QUIT_CURVE": 0} if want == "rel_qc0" else REL
                if any(t[kk] != vv for kk, vv in exp.items()):
                    bad.append(f"{x} seed {r['seed']}: took {t}")
    FLB1 = {"bad": bad, "pass": not bad}
    fl2 = {}
    for c in COMPS:
        b = R108.summarise(_comp(rel, c, "g"), _comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in _comp(rel, c, "g")], [-x for x in _comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 26b:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in _comp(rel, c, "g")], _comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    FLB2 = {"plants": fl2, "pass": bool(fl2) and all(v["pass"] for v in fl2.values())}
    FLB3 = {s: all(r["stats"]["comp"][c] == rel_by[r["seed"]]["stats"]["comp"][c] for c in COMPS) for r in inf for s in [r["seed"]]}
    FLB3 = {"seeds": FLB3, "pass": all(FLB3.values())}
    # ---------------- world floor
    wrel = _load(L, WORLD, "WREL", SEEDS)
    wby = {r["seed"]: r for r in wrel}
    nw = _load(L, NOWRAP, "WREL", [0, 1])
    FLW1 = {r["seed"]: r["digest"] == wby[r["seed"]]["digest"] for r in nw}
    FLW1 = {"seeds": FLW1, "pass": all(FLW1.values())}
    fw2 = {}
    for p in NG_PLANTS:
        rr = _load(L, PLANT_RO[p], "WREL", S8)
        m = float(np.mean([r["stats"]["b3"]["r"] for r in rr]))
        fw2[f"{p:+.2f}"] = {"mean_r": m, "pass": abs(m - p) <= 0.03 and (p == 0 or np.sign(m) == np.sign(p))}
    FLW2 = {"plants": fw2, "pass": all(v["pass"] for v in fw2.values())}
    d3 = agg([r["stats"]["b3"]["r_deranged"] for r in wrel])
    FLW3 = {**d3, "pass": abs(d3["mean"]) <= 0.02}
    fw4 = {}
    for p in SK_PLANTS:
        m = float(np.mean([r["stats"]["b4"]["plants"][f"{p:+.2f}"] for r in wrel]))
        fw4[f"{p:+.2f}"] = {"mean_r": m, "pass": abs(m - p) <= 0.03 and (p == 0 or np.sign(m) == np.sign(p))}
    FLW4 = {"plants": fw4, "pass": all(v["pass"] for v in fw4.values())}
    d4 = agg([r["stats"]["b4"]["r_deranged"] for r in wrel])
    FLW5 = {**d4, "pass": abs(d4["mean"]) <= 0.02}
    world = {"REL": wrel}
    for x in list(GU_LV) + list(SP_LV):
        if x != "REL":
            world[x] = _load(L, WORLD, x, SEEDS)
    took_bad = []
    for x, recs in world.items():
        for r in recs:
            t = r["stats"]["took"]
            if any(t[kk] != vv for kk, vv in REL.items()):
                took_bad.append(f"{x} seed {r['seed']}: base")
            if x in GU_LV and t["G_UNANCHORED"] != GU_LV[x]:
                took_bad.append(f"{x} seed {r['seed']}: G_UNANCHORED {t['G_UNANCHORED']}")
            if x in SP_LV and t["SKIP_PAV"] != SP_LV[x]:
                took_bad.append(f"{x} seed {r['seed']}: SKIP_PAV {t['SKIP_PAV']}")
            if x.startswith("GU") and r["stats"]["b3"]["mean_ng"] == wby[r["seed"]]["stats"]["b3"]["mean_ng"]:
                took_bad.append(f"{x} seed {r['seed']}: mean NG equals REL's")
            if x.startswith("SP") and r["stats"]["b4"]["skipped_total"] == wby[r["seed"]]["stats"]["b4"]["skipped_total"]:
                took_bad.append(f"{x} seed {r['seed']}: total skipped equals REL's")
    FLW6 = {"bad": took_bad, "pass": not took_bad, "events_per_seed": sorted({r["stats"]["n_events"] for r in wrel})}
    checks = {"FLB0": FLB0["pass"], "FLB1": FLB1["pass"], "FLB2": FLB2["pass"], "FLB3": FLB3["pass"],
              "FLW1": FLW1["pass"], "FLW2": FLW2["pass"], "FLW3": FLW3["pass"], "FLW4": FLW4["pass"],
              "FLW5": FLW5["pass"], "FLW6": FLW6["pass"]}
    out["floor"] = {"FLB0": FLB0, "FLB1": FLB1, "FLB2": FLB2, "FLB3": FLB3, "FLW1": FLW1, "FLW2": FLW2, "FLW3": FLW3,
                    "FLW4": FLW4, "FLW5": FLW5, "FLW6": FLW6, "checks": checks}
    failed = [c for c, v in checks.items() if not v]
    adv_ok = not any(c.startswith("FLB") for c in failed)
    world_ok = not any(c.startswith("FLW") for c in failed)
    out["verdict"] = ("ROW 26b: FLOOR PASS" if not failed else
                      f"ROW 26b: FLOOR FAIL: NOT READ ({', '.join(failed)})"
                      + ("; B1, B2 WITHHELD" if not adv_ok else "") + ("; B3, B4 WITHHELD" if not world_ok else ""))
    # ---------------- B1, B2
    if adv_ok:
        b12 = {}
        for x, (y, _) in {**QSPECS, **NSPECS}.items():
            b12[x] = adv_block(L, x, y, adv[x], adv[y])
        b12["QC0_vs_REL_note"] = "QC0 is read against REL; QC0_QR* against QC0"
        out["B1_B2"] = b12
        out["B1_lines"] = [b12[x]["verdict"] for x in QSPECS] + [SLOPE_SD_LINE]
        out["B2_lines"] = [b12[x]["verdict"] for x in NSPECS]
        out["amendment_1_registered_lines"] = [b12[x]["verdict_as_registered"] for x in list(QSPECS) + list(NSPECS)]
        out["base_REL_E19"] = {c: {"g": R108.summarise(_comp(rel, c, "g"), _comp(rel, c, "d"))["g"],
                                   "label": R108.summarise(_comp(rel, c, "g"), _comp(rel, c, "d"))["primary"]["label"]}
                               for c in COMPS}
    # ---------------- B3, B4
    if world_ok:
        b3 = {}
        for x, v in GU_LV.items():
            recs = world[x]
            a = agg([r["stats"]["b3"]["r"] for r in recs])
            pl, ov = place(a, SIMONSMEIER)
            b3[f"{v:.3g}"] = {"spec": x, "agg": a, "place": pl, "overlap": ov,
                             "beside": {kk: agg([r["stats"]["b3"][kk] for r in recs])["mean"]
                                        for kk in ("r_share", "r_anchor", "r_common_max", "mean_ng")},
                             "line": (f"ROW 26b G_UNANCHORED {v:.3g}: r(prior, NG) {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, "
                                      f"{a['I3'][1]:+.3f}]: {pl} SIMONSMEIER'S 95% CI [-.150, .034]; {ov}")}
        b4 = {}
        for x, v in SP_LV.items():
            recs = world[x]
            a = agg([r["stats"]["b4"]["r"] for r in recs])
            pl, ov = place(a, SCHWINGER)
            b4[f"{v:.3g}"] = {"spec": x, "agg": a, "place": pl, "overlap": ov,
                             "beside": {"r_pav_at_rel_.74": agg([r["stats"]["b4"]["r_pav_at_rel"] for r in recs])["mean"],
                                        "share_mean": agg([r["stats"]["b4"]["share_mean"] for r in recs])["mean"]},
                             "line": (f"ROW 26b SKIP_PAV {v:.3g}: r(pav, share skipped) {a['mean']:+.3f} [I3 {a['I3'][0]:+.3f}, "
                                      f"{a['I3'][1]:+.3f}]: {pl} SCHWINGER'S 95% CI [.231, .312]; {ov}")}
        out["B3"] = {"levels": b3, "summary": summary_line("G_UNANCHORED", b3, "Simonsmeier et al. 2022 r_NG -.059")}
        out["B4"] = {"levels": b4, "summary": summary_line("SKIP_PAV", b4, "Schwinger et al. 2022 r .272")}
        # B3/B4 beside: the other readout at each spec (deciding nothing)
        out["beside_other_readout"] = {x: {"b3_r": agg([r["stats"]["b3"]["r"] for r in recs])["mean"],
                                           "b4_r": agg([r["stats"]["b4"]["r"] for r in recs])["mean"]}
                                       for x, recs in world.items()}
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    md = ["# Row 26b: report-only reads of Q_RUN, NOTICE_K, G_UNANCHORED and SKIP_PAV on the release base", "",
          f"commit {out['commit']}", "", out["verdict"], "", "Floor: " + json.dumps(out["floor"]["checks"]), ""]
    for key in ("B1_lines", "B2_lines"):
        md += out.get(key, []) + [""]
    if "B1_B2" in out:
        md += ["| spec | " + " | ".join(COMPS) + " |", "|---|" + "---|" * len(COMPS)]
        for x in list(QSPECS) + list(NSPECS):
            cs = out["B1_B2"][x]["comparisons"]
            md.append(f"| {x} | " + " | ".join(f"{cs[c]['g']:+.3f} ({cs[c]['shift']:+.3f}) {cs[c]['label'].replace('SETTLED FOR ADVICE: ', '')}"
                                               for c in COMPS) + " |")
        md.append("")
    for key in ("B3", "B4"):
        if key in out:
            md += [v["line"] for v in out[key]["levels"].values()] + [out[key]["summary"], ""]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report}[sys.argv[1]]()
