"""
Fix-queue row 240 (20 Nov 2026): the category-similarity gradient readout for row 93. Known answer B5's
design (interleaved against blocked practice of three confusable components with spacing equal; Taylor & Rohrer 2010,
the battery's SOURCE AMENDMENT 3 dose) is run over many confusable triples, and the interleaving advantage g is
regressed on each triple's drawn similarity. DEVELOPMENT EVIDENCE ON SPENT SEEDS: a readout, not a fit, a
registration or a flight; it opens no corpus, reads nothing unpublished, and edits no file (pinned or not): every
world constant is set on a clone, and the readout lives in this file. ASSISTments 2012 stays reserved for flight 3.
This docstring is the pre-registration; it is committed alone, before any run of this script that computes a statistic
(a smoke run on throwaway scratch at J 1 checked only that the jobs run and how long they take; no value was printed or
read).

THE TARGET (sign only). Brunmair & Richter 2019, Psychological Bulletin 145(11), 1029-1052, doi:10.1037/bul0000209,
read 20 Nov (diag/SOURCE-CHECKS.md "Row 93"): in the multilevel meta-regression, the interleaving benefit rises with
the rated similarity BETWEEN categories (Table 3, p. 1043: +.41 Model 2, +.22 Model 3, +.08 ns with the outliers kept;
Table 4, p. 1044: +.18 to +.38 in the sensitivity analyses) and falls with similarity WITHIN categories. The
coefficients are g per unit of a standardised material rating, no SEs printed, and the model has no rating scale, so
only the SIGN of the between-category coefficient is used: "+". The world has no within-category similarity (no
exemplars, row 100), so that half is not read. No other number from the paper is used here.

WHAT THE FORMS PREDICT (world.py's discrimination, read 20 Nov). Neighbouring maths components k, k+1 have a similarity
w.sim[k], drawn U(0, SIM_MAX) at build, one draw per pair per world. When an item does not announce its component
(interleaved practice; every check), a learner picks the neighbour with chance sim x sigmoid(-discrim) and answers at
the floor; discrimination grows by DISC_G (1 + DISC_ERR x confused) per uncued choice, so only the interleaved arm
grows it. Base (release dials SIM_MAX .6, DISC_G .08): the interleaved arm's tests confuse less, the more so the more
similar the pair, so g rises with similarity. discrimination/spacing-only (DISC_G 0): sim still confuses in
interleaved practice and in both arms' checks, but nothing grows, so g is flat or falls with similarity (practice
confusions cost learning). discrimination/none (SIM_MAX 0): similarity is 0 everywhere, so there is no gradient to read.

THE READOUT (grad_readout below; one job = one spec x one seed). B5's plan (known_answers.SPECS["B5"], compiled by the
evaluator: lesson day 0, one session of 11 attempts per skill, blocked against interleaved, checks next day and 7 days
after; targets maths q 5, 6, 7 (asserted), start year 2 day 181) on row 230's b5_readout procedure: one warm world per
seed, every arm on a branch (evaluate.run_arm). Then:
  AS BUILT: the two arms on branches of the warm world with nothing changed (the floor's F1-F3).
  J TRIPLES (J 12): for j in 0..J-1, a branch wj of the warm world whose triple's two pair similarities
    (w.sim[k5], w.sim[k6], the pairs 5-6 and 6-7; pair 7 has no right neighbour) are redrawn from the world's own build
    distribution, U(0, SIM_MAX) (R101_SIM_MAX under R101; off here), on the stream [seed, 9945, j]; the two arms run on
    branches of wj. The triple's similarity x_j is the mean of its two pair similarities. A redraw at the design's
    start, not at build: the history before day 181 does not read these pairs (the curriculum is at q 4; a choice
    involving them needs a taught component above q 4, so no confusion or discrimination growth on them happened
    before), so the learners are the same and only the material's similarity differs. Every triple of a seed shares the world's random streams
    (common random numbers), so the within-seed comparison is clean; the left pair 4-5 (read in interleaved practice
    as the curriculum's own neighbour) stays as built and is common to the seed's triples.
  g_j: interleaved minus blocked at the immediate (day-1) check over the pooled SD (rows 92-93's _g_b5 rule), all
    learners. Beside, deciding nothing: the same at the 7-day check, each arm's immediate mean, practice accuracy, and
    the mean discrimination the interleaved arm holds on the triple's pairs after practice (read by a wrapper around
    evaluate.practice that only reads, except under the plant).

THE STATISTIC. Per seed (the stratum: one world, its own SIM-free history), the OLS slope b_s of g_j on x_j over its J
triples (CLAUDE.md: a slope gets one per stratum). The gradient is b = mean over seeds of b_s, SE = seed SD / sqrt(S),
S 8 (seeds 0-7, spent). Units: g per unit of drawn similarity. Sign called at k 3 (clone_lab.paired_sign): "+" RISES,
"-" FALLS, "0" FLAT. Where every x_j of every seed is equal (SIM_MAX 0), the slope is undefined: NO VARIATION.

SPECS (world constants on the clone; QUIT_CURVE is world.py's default 0, as rows 89, 189, 196 and 243; rows 72/73's
flags are not in world.py and stay off; every spec carries harness evaluate.R58_DESIGN_FIX, as every KA job does):
  REL    the release base: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1 (SIM_MAX .6, DISC_G .08).
  SO06   discrimination/spacing-only at its own best point in rows 92-93 (REL + DISC_G 0; SIM_MAX .6).
  NONE   discrimination/none (REL + SIM_MAX 0).
  Beside, deciding nothing: S230 (REL + SIM_MAX 2.0, DISC_G 1.28: the base form at its B5 point, row 230), SO20 (REL +
  DISC_G 0, SIM_MAX 2.0: spacing-only over the widest similarity range), RBQ (REL + QUIT_CURVE 2: the setting rows
  92-93 and read B5 at).

DETECTION FLOOR (first; nothing below VERDICTS is read unless F1-F4, FI, FP and DR pass; else "ROW 240: NOT READ:
<which>", fixed only by a dated amendment committed before the affected read).
  F1 REPRODUCTION: REL's AS BUILT B5 summary (known_answers.summarise_battery, every key of both arms) equals, value for
     value, the B5 summary of row 243's kept KA record REL (diag/out/row243/records/ka-n400/edit/REL, the release base
     at QUIT_CURVE 0, N 400) on seeds 0-5: the readout, its wrapper and the base are the battery's.
  F2 THE SWITCHES TAKE: SO06's and NONE's AS BUILT digests differ from REL's, seed 0.
  F3 NONE HAS NO VARIATION: under NONE every x_j is 0 and every triple's digest equals AS BUILT's, every seed.
  F4 THE REDRAW TAKES: under REL every seed has at least two distinct triple digests.
  FI INERT (similarity varied where it cannot act; readout grad-inert, host REL): the same draws written instead to the
     same two pair slots of the SCIENCE domain (pairs 5-6 and 6-7, ahead of that domain's curriculum at q 4: no choice
     can involve them in the session, the one school day before the check, or the check, whose pool is the maths
     triple). Every triple's digest must equal AS BUILT's on every seed 0-7, so the slope is exactly 0; a difference
     of any size fails.
  FP PLANT (a known similarity gradient through the world's own path; readout grad-plant, host SO06, where nothing
     grows): after the interleaved arm's practice, its learners' discrimination on the triple's two pairs rises by
     P = 1.0 (the wrapper adds it; blocked untouched). At the check that lowers the interleaved arm's confusion from
     sim/2 to sim/(1 + e) per neighbour, so it adds an advantage that grows with similarity: a planted gradient of
     known sign "+", the base's own mechanism's signature, on a host that lacks it. P 1.0 is about what the release
     base's interleaved arm would accrue if every learner finished the session (.08 x 22 uncued choices per pair x
     (1 + 2 x a confusion share near .1) = 2.1, halved for learners who quit partway); the accrued discrimination is
     recorded beside, so the plant's size relative to the base is reported, not assumed. FP passes when b(PLANT) -
     b(SO06), paired by seed, is "+" at 3 SE (sign checked, not |.|); its size is the readout's sensitivity, reported.
  DR DERANGED CONTROL (the unit similarity was assigned to is the triple within a seed): for REL and SO06, 4000 draws
     (rng 20261121) in which each seed's x_j are deranged among its J triples (no triple keeps its own x) and b
     recomputed. The null must be centred: |mean| <= .25 x its SD, on both. Reported beside each b: the null's mean and
     SD and the two-sided share of null |b| >= the observed |b|.
  RES RESOLUTION: SE(b, REL) <= (b(PLANT) - b(SO06)) / 3, so a gradient of the plant's size is resolved on the base.
     If it fails, seeds 8-15 (spent) are added to every spec once and the floor re-read on 0-15. If it still fails the
     floor is not failed, but a FLAT label is reported as "FLAT, NOT RESOLVED: NOT READ" (a null from an instrument
     that cannot see the plant is not a finding); RISES and FALLS stand.

VERDICTS (pre-registered; the target is the sign "+").
  Per primary form (REL = base, SO06 = discrimination/spacing-only, NONE = discrimination/none):
    "ROW 240 <form>: GRADIENT RISES (slope <b> g per unit similarity, SE <se>, <S> seeds x <J> triples): SIGN
       REPRODUCED (Brunmair & Richter 2019: +)"
    "ROW 240 <form>: GRADIENT FLAT (...): SIGN NOT REPRODUCED"  (or "FLAT, NOT RESOLVED: NOT READ" under RES)
    "ROW 240 <form>: GRADIENT FALLS (...): SIGN NOT REPRODUCED (WRONG DIRECTION)"
    "ROW 240 discrimination/none: NO SIMILARITY VARIATION (SIM_MAX 0): GRADIENT UNDEFINED, SIGN NOT REPRODUCED (g
       <g>, SE <se>, the same for every triple)"
  For row 93 (one of):
    base RISES, spacing-only FALLS: "ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM BOTH RIVALS AND THE
       RIVALS FROM EACH OTHER: base rises, spacing-only falls, none has no gradient; only the base reproduces the sign"
    base RISES, spacing-only FLAT: "ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM BOTH RIVALS, NOT THE
       RIVALS FROM EACH OTHER: base rises; spacing-only flat and none without a gradient both predict no moderation"
    base RISES, spacing-only RISES: "ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM none ONLY:
       spacing-only also rises"
    base FLAT or FALLS: "ROW 240 FOR ROW 93: THE RELEASE BASE DOES NOT REPRODUCE THE SIGN (<label>): A BASE MISS; the
       gradient separates nothing here" (with the spacing-only label beside)
    any floor failing: "ROW 240: NOT READ: <which>"
  A form that is FLAT, NOT RESOLVED counts as neither FLAT nor separated in the row-93 line, which then reads
    "ROW 240 FOR ROW 93: NOT RESOLVED: <form>".
  Beside, deciding nothing: S230, SO20 and RBQ's b with their labels; every form's 7-day slope, each arm's immediate
    slope (which arm carries the gradient), practice-accuracy slope and the interleaved arm's accrued discrimination.
  What the verdict can mean for row 93 is a sign-only known answer from a between-study moderator over rated
    materials (observational over materials, confounded with material type, Brunmair & Richter p. 1048); whether it
    becomes a known answer with a role, and what a separation weighs, is David's decision.

PRIORS (written before any run). REL RISES, modestly: discrimination accrues only on choices actually made, and at
  QUIT_CURVE 0 many learners leave the session early (row 243's KA REL: B5 completion about .15), so its slope is
  perhaps +.1 to +.4 g per unit similarity; RBQ (QUIT_CURVE 2) and S230 (DISC_G 1.28, SIM_MAX 2) rise more. SO06 FLAT
  or slightly FALLS (practice confusions only; the checks confuse both arms alike); SO20 FALLS more clearly over its
  wider range. NONE: no variation. So the likely row-93 line is "separates the base from both rivals, not the rivals
  from each other", unless SO06's practice cost is large enough to read as FALLS.

PLACEMENT: local, three workers at nice 10, one BLAS thread each, scratch under
  LDA_SCRATCH_DIR (a working copy), deleted at the end; records kept in diag/out/row240/records/. Smoke (J 1,
  N 400, seed 0, every mode): 14.0-14.7 s a job for two arm pairs, so about 50-90 s a job at J 12 (13 arm pairs).
  Jobs: 3 primary specs x 8 seeds + plant 8 + inert 8 = 40, then 3 beside specs x 8 = 24 (64 and 40 more if RES
  widens): about 25-40 minutes at three workers, under the one-hour line, so no placement table. Launched detached,
  with a tracked watcher.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row240_similarity_gradient.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row240_similarity_gradient.py go [hours]   # floor, then reads
    LDA_SCRATCH_DIR=<scratch> python3 diag/row240_similarity_gradient.py report     # diag/out/row240/report.json
    python3 diag/row240_similarity_gradient.py smoke <scratch dir>                  # J 1; timings only, no values

AMENDMENT 1 (20 Nov 2026; committed alone, before the verdicts, the beside specs and any slope other than the two
named here were read). The registered floor read "ROW 240: NOT READ: DR": F1-F4, FI, FP and RES passed, DR failed on
both forms (REL null mean -.0441, SD .0504; SO06 +.0072, SD .0169). DISCLOSED: floor.json, as the script wrote it,
printed beside DR the two observed gradients it was checking (REL b +.481, SO06 b -.079), so this amendment was
written after those two numbers were seen. The registered verdict stays "ROW 240: NOT READ: DR" and is reported beside
every amended one.
  WHY THE REGISTERED RULE WAS WRONG. A uniformly drawn derangement sends each x_i to every other position with chance
  1/(J-1) and never to its own, so for any data E[deranged slope] = -b_s/(J-1) exactly, per seed (the centred cross
  product of the excluded identity pairing is removed and the rest share it). The registered "centred at 0" holds only
  when b is 0, so it fails whenever there is a gradient to find: REL -.481/11 = -.0437 against the null's -.0441; SO06
  +.079/11 = +.0072 against +.0072. The null sits where arithmetic puts it, not where a confound would.
  AMENDED DR (DR_A1): the null must be centred on its exact expectation: |null mean + b/(J-1)| <= .25 x its SD, on REL
  and SO06, with b the observed mean of the per-seed slopes. Beside, deciding nothing: the same with ordinary
  permutations (identity allowed), whose expectation is 0. Everything else in the floor, the statistic, the thresholds
  and every verdict string is unchanged. The run proceeds to the beside specs only when the amended floor passes.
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
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row240"
OUT = HERE / "out" / "row240"
KEEP = OUT / "records"
R243_KA = HERE / "out" / "row243" / "records" / "ka-n400" / "edit" / "REL"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = list(range(8))
WIDE_SEEDS = list(range(16))
F1_SEEDS = [0, 1, 2, 3, 4, 5]
J = 12
N = 400
K3 = 3.0
PLANT_P = 1.0
DRAWS, RNG = 4000, 20261121
DF = {"evaluate.R58_DESIGN_FIX": True}
REL_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
POINTS = {"REL": {}, "SO06": {"DISC_G": 0.0}, "NONE": {"SIM_MAX": 0.0},
          "S230": {"SIM_MAX": 2.0, "DISC_G": 1.28}, "SO20": {"SIM_MAX": 2.0, "DISC_G": 0.0}, "RBQ": {"QUIT_CURVE": 2}}
PRIMARY = {"REL": "base", "SO06": "discrimination/spacing-only", "NONE": "discrimination/none"}
BESIDE = ("S230", "SO20", "RBQ")
SPECS = {p: {"set": {**REL_SET, **d}, "harness": dict(DF)} for p, d in POINTS.items()}


# ------------------------------------------------------------------------------------------------ the readout (job side)
def _arm_stats(out):
    import numpy as np
    s = {}
    for key in ("immediate", "delayed_7", "practice_accuracy", "completion"):
        v = np.asarray(out[key], float)
        s[key] = [float(np.nanmean(v)), float(np.nanvar(v))]
    return s


def _g(si, sb, key="immediate"):
    x, y = si[key], sb[key]
    return (x[0] - y[0]) / math.sqrt((x[1] + y[1]) / 2)


def grad_readout(root, spec, seed, params):
    """B5's arms on branches of one warm world: as built, then J triples with the triple's pair similarities redrawn
    (mode redraw), written to the science domain's same slots instead (mode inert), or redrawn with the plant (mode
    plant: the interleaved arm's discrimination on the triple's pairs + P after practice)."""
    import numpy as np
    import clone_lab as CL_
    KA = CL_.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL_._assert_tree(root)
    mode = params["mode"]
    assert mode in ("redraw", "inert", "plant"), mode
    levers = C.load_levers()
    CL_._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", N))
    WA.install_hints_switch(W)
    plan = C.compile_design(KA.SPECS["B5"], levers)
    assert plan["engine"] == "component"
    assert not (plan["population_settings"].get("below_factor") or plan["population_settings"].get("above_factor"))
    assert plan["start"]["targets"] == [5, 6, 7], plan["start"]["targets"]
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    pairs = [targets[0], targets[1]]
    inert_pairs = [W.comp(W.SCIENCE, 5), W.comp(W.SCIENCE, 6)]
    smax = float(W.R101_SIM_MAX if getattr(W, "R101", 0) else W.SIM_MAX)
    masks = E.group_masks(W, w, "all")
    orig = E.practice
    rec = {"disc": None}
    plant = float(params.get("plant", 0.0)) if mode == "plant" else 0.0

    def practice(W_, b, op, tg, *a, **kw):
        r = orig(W_, b, op, tg, *a, **kw)
        if op.get("order") == "interleaved":
            rec["disc"] = float(b.discrim[:, pairs].mean())
            if plant:
                b.discrim[:, pairs] += plant
        return r
    E.practice = practice

    def arms(wx):
        res, disc = {}, None
        for a in plan["arms"]:
            rec["disc"] = None
            res[a["name"]] = E.run_arm(W, W.branch(wx), a, plan, targets, seed)
            if a["name"] == "interleaved":
                disc = rec["disc"]
        return res, disc

    try:
        res0, disc0 = arms(w)
        summ0 = KA.summarise_battery({"masks": masks, "res": {"B5": res0}})["B5"]
        st0 = {k: _arm_stats(v) for k, v in res0.items()}
        asbuilt = {"sim_pairs": [float(w.sim[k]) for k in pairs], "summary": summ0, "arms": st0,
                   "g": _g(st0["interleaved"], st0["blocked"]), "disc_int": disc0, "digest": CL_.digest(res0)}
        reps = []
        for j in range(int(params["J"])):
            s = np.random.default_rng([int(seed), 9945, j]).uniform(0.0, smax, 2)
            wj = W.branch(w)
            slots = inert_pairs if mode == "inert" else pairs
            for kk, v in zip(slots, s):
                wj.sim[kk] = v
            res, disc = arms(wj)
            st = {k: _arm_stats(v) for k, v in res.items()}
            reps.append({"j": j, "sims": [float(v) for v in s], "x": float(s.mean()), "arms": st,
                         "g": _g(st["interleaved"], st["blocked"]), "g_d7": _g(st["interleaved"], st["blocked"],
                                                                              "delayed_7"),
                         "disc_int": disc, "digest": CL_.digest(res)})
    finally:
        E.practice = orig
    CL_._assert_tree(root)
    took = {k: getattr(W, k) for k in spec.get("set", {})}
    stats = {"mode": mode, "pairs": pairs, "inert_pairs": inert_pairs, "smax": smax, "plant": plant,
             "asbuilt": asbuilt, "reps": reps, "took": took}
    return {"stats": stats, "digest": CL_.digest({"a": asbuilt["digest"], "r": [r["digest"] for r in reps]})}


# ------------------------------------------------------------------------------------------------ the lab (parent side)
def rd(name, j=J, n=N):
    p = {"n": n, "J": j}
    return {"grad": Readout.custom("row240_similarity_gradient:grad_readout", {**p, "mode": "redraw"},
                                   name=f"grad-n{n}-j{j}"),
            "inert": Readout.custom("row240_similarity_gradient:grad_readout", {**p, "mode": "inert"},
                                    name=f"grad-inert-n{n}-j{j}"),
            "plant": Readout.custom("row240_similarity_gradient:grad_readout", {**p, "mode": "plant", "plant": PLANT_P},
                                    name=f"grad-plant-n{n}-j{j}")}[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/row240_similarity_gradient.py"])
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def _jobs(L, seeds):
    js = [L.job(rd("grad"), "edit", p, s, pythonpath=PYPATH) for p in ("REL", "SO06", "NONE") for s in seeds]
    js += [L.job(rd("plant"), "edit", "SO06", s, pythonpath=PYPATH) for s in seeds]
    js += [L.job(rd("inert"), "edit", "REL", s, pythonpath=PYPATH) for s in seeds]
    return js


def _beside_jobs(L, seeds):
    return [L.job(rd("grad"), "edit", p, s, pythonpath=PYPATH) for p in BESIDE for s in seeds]


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _recs(L, r, spec, seeds):
    x = L.load(rd(r), "edit", spec, seeds, strict=True)
    assert len(x) == len(seeds), f"missing {r} {spec}"
    return [q["stats"] for q in x], [q.get("seconds") for q in x]


def _slope(x, y):
    import numpy as np
    x, y = np.asarray(x, float), np.asarray(y, float)
    xc = x - x.mean()
    sxx = float((xc ** 2).sum())
    return float((xc * (y - y.mean())).sum() / sxx) if sxx > 0 else float("nan")


def _per_seed(stats, key="g"):
    out = []
    for s in stats:
        x = [r["x"] for r in s["reps"]]
        if key in ("g", "g_d7", "disc_int"):
            y = [r[key] for r in s["reps"]]
        else:
            arm, chk = key.split(":")
            y = [r["arms"][arm][chk][0] for r in s["reps"]]
        out.append(_slope(x, y))
    return out


def _derange(rng, n):
    import numpy as np
    while True:
        p = rng.permutation(n)
        if not (p == np.arange(n)).any():
            return p


def _deranged_null(stats):
    import numpy as np
    rng = np.random.default_rng(RNG)
    xs = [np.array([r["x"] for r in s["reps"]]) for s in stats]
    ys = [np.array([r["g"] for r in s["reps"]]) for s in stats]
    null = np.empty(DRAWS)
    for t in range(DRAWS):
        null[t] = np.mean([_slope(x[_derange(rng, len(x))], y) for x, y in zip(xs, ys)])
    return null


def _perm_null(stats):
    """AMENDMENT 1, beside: ordinary permutations (identity allowed), expectation 0."""
    import numpy as np
    rng = np.random.default_rng(RNG + 1)
    xs = [np.array([r["x"] for r in s["reps"]]) for s in stats]
    ys = [np.array([r["g"] for r in s["reps"]]) for s in stats]
    return np.array([np.mean([_slope(x[rng.permutation(len(x))], y) for x, y in zip(xs, ys)]) for _ in range(DRAWS)])


def _no_variation(stats):
    return all(len({r["x"] for r in s["reps"]}) == 1 for s in stats)


def floor_report(L, seeds):
    import numpy as np
    f1 = {}
    rel, _ = _recs(L, "grad", "REL", seeds)
    for s in F1_SEEDS:
        old = json.loads((R243_KA / f"seed{s}.json").read_text())["stats"]["summary"]["B5"]
        f1[f"s{s}"] = CL.canon(rel[s]["asbuilt"]["summary"]) == CL.canon(old)
    so, _ = _recs(L, "grad", "SO06", seeds)
    no, _ = _recs(L, "grad", "NONE", seeds)
    f2 = {"SO06_differs": so[0]["asbuilt"]["digest"] != rel[0]["asbuilt"]["digest"],
          "NONE_differs": no[0]["asbuilt"]["digest"] != rel[0]["asbuilt"]["digest"]}
    f3 = all(r["x"] == 0.0 and r["digest"] == s["asbuilt"]["digest"] for s in no for r in s["reps"])
    f4 = all(len({r["digest"] for r in s["reps"]}) >= 2 for s in rel)
    ine, _ = _recs(L, "inert", "REL", seeds)
    fi_same = {f"s{seeds[i]}": all(r["digest"] == s["asbuilt"]["digest"] for r in s["reps"]) for i, s in enumerate(ine)}
    fi_slope = CL.paired_sign(_per_seed(ine), k=K3)
    pl, _ = _recs(L, "plant", "SO06", seeds)
    d = np.array(_per_seed(pl)) - np.array(_per_seed(so))
    fp = CL.paired_sign(d, k=K3)
    fp["pass"] = fp["sign"] == "+"
    fp["plant_P"] = PLANT_P
    fp["disc_int_plant_host_mean"] = float(np.mean([r["disc_int"] for s in so for r in s["reps"]]))
    fp["disc_int_REL_mean"] = float(np.mean([r["disc_int"] for s in rel for r in s["reps"]]))
    dr = {}
    for nm, st in (("REL", rel), ("SO06", so)):
        null = _deranged_null(st)
        b = float(np.mean(_per_seed(st)))
        dr[nm] = {"null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)),
                  "centred": bool(abs(null.mean()) <= .25 * null.std(ddof=1)),
                  "share_null_abs_ge_obs": float(np.mean(np.abs(null) >= abs(b))), "observed_b": b}
    rel_b = CL.paired_sign(_per_seed(rel), k=K3)
    res = {"se_b_REL": rel_b["se"], "plant_gradient": fp["mean"], "pass": bool(rel_b["se"] <= fp["mean"] / 3)}
    checks = {"F1": all(f1.values()), "F2": all(f2.values()), "F3": f3, "F4": f4, "FI": all(fi_same.values()),
              "FP": fp["pass"], "DR": all(v["centred"] for v in dr.values())}
    ok = all(checks.values())
    for nm, st in (("REL", rel), ("SO06", so)):  # AMENDMENT 1
        v = dr[nm]
        v["expected_null_mean"] = -v["observed_b"] / (J - 1)
        v["centred_on_expectation"] = bool(abs(v["null_mean"] - v["expected_null_mean"]) <= .25 * v["null_sd"])
        pn = _perm_null(st)
        v["perm_null_mean"], v["perm_null_sd"] = float(pn.mean()), float(pn.std(ddof=1))
        v["perm_share_abs_ge_obs"] = float(np.mean(np.abs(pn) >= abs(v["observed_b"])))
    checks_a1 = {**checks, "DR": all(v["centred_on_expectation"] for v in dr.values())}
    ok_a1 = all(checks_a1.values())
    return {"seeds": seeds, "F1_reproduction": f1, "F2": f2, "F3_none_no_variation": f3, "F4_redraw_takes": f4,
            "FI_inert_identical": fi_same, "FI_slope": fi_slope, "FP_plant_minus_host": fp, "DR": dr, "RES": res,
            "checks_registered": checks, "pass_registered": ok,
            "verdict_registered": "FLOOR PASS" if ok else "ROW 240: NOT READ: " + ", ".join(
                k for k, v in checks.items() if not v),
            "checks": checks_a1, "pass": ok_a1,
            "verdict": ("FLOOR PASS (AMENDMENT 1)" if ok_a1 else "ROW 240: NOT READ (AMENDMENT 1): " + ", ".join(
                k for k, v in checks_a1.items() if not v))}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, _jobs(L, SEEDS), deadline):
        return print("chunk ended (floor and primary); run go again")
    f = floor_report(L, SEEDS)
    seeds = SEEDS
    if f["pass"] and not f["RES"]["pass"]:
        print("RES failed on seeds 0-7: widening to 0-15 once", flush=True)
        seeds = WIDE_SEEDS
        if not _run(L, _jobs(L, seeds), deadline):
            return print("chunk ended (widening); run go again")
        f = floor_report(L, seeds)
        f["widened"] = True
    (OUT / "floor.json").write_text(json.dumps(f, indent=1) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return
    print("beside done" if _run(L, _beside_jobs(L, seeds), deadline) else "chunk ended (beside); run go again",
          flush=True)


def _label(stats, resolved):
    import numpy as np
    if _no_variation(stats):
        g = np.array([s["reps"][0]["g"] for s in stats])
        return {"label": "NO VARIATION", "g_mean": float(g.mean()), "g_se": float(g.std(ddof=1) / math.sqrt(len(g)))}
    ps = CL.paired_sign(_per_seed(stats), k=K3)
    lab_ = {"+": "RISES", "-": "FALLS", "0": "FLAT"}[ps["sign"]]
    if lab_ == "FLAT" and not resolved:
        lab_ = "FLAT, NOT RESOLVED"
    g_all = [r["g"] for s in stats for r in s["reps"]]
    return {"label": lab_, "b": ps["mean"], "se": ps["se"], "per_seed": _per_seed(stats), "g_mean": float(np.mean(g_all)),
            "x_range": [min(r["x"] for s in stats for r in s["reps"]), max(r["x"] for s in stats for r in s["reps"])]}


def _verdict(form, lb, S):
    if lb["label"] == "NO VARIATION":
        return (f"ROW 240 {form}: NO SIMILARITY VARIATION (SIM_MAX 0): GRADIENT UNDEFINED, SIGN NOT REPRODUCED "
                f"(g {lb['g_mean']:+.3f}, SE {lb['g_se']:.3f}, the same for every triple)")
    core = f"(slope {lb['b']:+.3f} g per unit similarity, SE {lb['se']:.3f}, {S} seeds x {J} triples)"
    if lb["label"] == "RISES":
        return f"ROW 240 {form}: GRADIENT RISES {core}: SIGN REPRODUCED (Brunmair & Richter 2019: +)"
    if lb["label"] == "FALLS":
        return f"ROW 240 {form}: GRADIENT FALLS {core}: SIGN NOT REPRODUCED (WRONG DIRECTION)"
    if lb["label"] == "FLAT":
        return f"ROW 240 {form}: GRADIENT FLAT {core}: SIGN NOT REPRODUCED"
    return f"ROW 240 {form}: GRADIENT FLAT, NOT RESOLVED: NOT READ {core}"


def _row93(lab_):
    b, so = lab_["REL"]["label"], lab_["SO06"]["label"]
    if "NOT RESOLVED" in b or "NOT RESOLVED" in so:
        return "ROW 240 FOR ROW 93: NOT RESOLVED: " + ", ".join(PRIMARY[k] for k in ("REL", "SO06")
                                                               if "NOT RESOLVED" in lab_[k]["label"])
    if b != "RISES":
        return (f"ROW 240 FOR ROW 93: THE RELEASE BASE DOES NOT REPRODUCE THE SIGN ({b}): A BASE MISS; the gradient "
                f"separates nothing here (spacing-only {so})")
    if so == "FALLS":
        return ("ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM BOTH RIVALS AND THE RIVALS FROM EACH OTHER: "
                "base rises, spacing-only falls, none has no gradient; only the base reproduces the sign")
    if so == "FLAT":
        return ("ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM BOTH RIVALS, NOT THE RIVALS FROM EACH OTHER: "
                "base rises; spacing-only flat and none without a gradient both predict no moderation")
    return "ROW 240 FOR ROW 93: THE GRADIENT SEPARATES THE BASE FROM none ONLY: spacing-only also rises"


def report():
    import numpy as np
    L = lab()
    ff = json.loads((OUT / "floor.json").read_text()) if (OUT / "floor.json").exists() else None
    seeds = ff["seeds"] if ff else SEEDS
    f = floor_report(L, seeds)
    if ff and ff.get("widened"):
        f["widened"] = True
    rep = {"what": "row 240 similarity-gradient readout (diag/row240_similarity_gradient.py); development evidence on "
                   "spent seeds; the target is the sign (+) of Brunmair & Richter 2019's between-category "
                   "similarity moderator", "clone_commit": L.meta["commit"], "floor": f, "J": J, "N": N}
    if f["pass"]:
        resolved = f["RES"]["pass"]
        forms, verd, beside, secs = {}, {}, {}, {}
        for p in list(PRIMARY) + list(BESIDE):
            st, sc = _recs(L, "grad", p, seeds)
            secs[p] = sc
            lb = _label(st, resolved)
            if lb["label"] != "NO VARIATION":
                for key in ("g_d7", "interleaved:immediate", "blocked:immediate", "interleaved:practice_accuracy",
                            "blocked:practice_accuracy", "interleaved:completion"):
                    lb[f"slope_{key}"] = CL.paired_sign(_per_seed(st, key), k=K3)
            lb["disc_int_mean"] = float(np.nanmean([r["disc_int"] for s in st for r in s["reps"]]))
            lb["asbuilt_g"] = [s["asbuilt"]["g"] for s in st]
            (forms if p in PRIMARY else beside)[p] = lb
            if p in PRIMARY:
                verd[p] = _verdict(PRIMARY[p], lb, len(seeds))
            else:
                lb["verdict_beside"] = _verdict(p, lb, len(seeds))
        rep["verdict_registered"] = f["verdict_registered"]
        rep.update({"forms": forms, "verdicts": verd, "row93": _row93(forms), "beside": beside,
                    "seconds": secs, "resolved": resolved})
    else:
        rep["row93"] = f["verdict"]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


def smoke(scratch):
    """J 1, N 400, seed 0 on a throwaway lab: every mode runs; prints timings only, no value."""
    L = Lab(Path(scratch) / "row240-smoke", keep=False)
    if not L.meta_path.exists():
        L.freeze()
        for k in ("REL", "SO06", "NONE"):
            L.add_spec(k, SPECS[k])
    js = [L.job(rd(m, j=1), "edit", sp, 0, pythonpath=PYPATH) for m, sp in (("grad", "REL"), ("grad", "NONE"),
                                                                             ("plant", "SO06"), ("inert", "REL"))]
    r = L.run(js, workers=3, quiet=True)
    print("failed:", r.get("failed"), "left:", r.get("left"))
    for j in js:
        q = json.loads(Path(j["out"]).read_text())
        print(j["readout"]["name"], j["spec_name"], "ok", q.get("ok"), "seconds", q.get("seconds"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "smoke":
        smoke(sys.argv[2])
    elif cmd == "report":
        r = report()
        print(r["floor"]["verdict"])
        for k, v in (r.get("verdicts") or {}).items():
            print(v)
        for k, v in (r.get("beside") or {}).items():
            print("beside:", v["verdict_beside"])
        print(r.get("row93", ""))
