"""
Fix-queue row 241 (20 Nov 2026): known answer B2 (spacing against massed practice at equal dose; Rohrer &
Taylor 2007 Exp 1, pp. 486-487 and Fig. 2, p. 489; d .62, SE .32; diag/SOURCE-CHECKS.md "B2 published size" and "Row 72")
read on its source's own design, with (1) the known-answer battery re-read with B2 and B3 on that design, (2) row 72's
rival `spacing/v7f-deficient-processing` (R72_V7F_LAB, diag/row72_73_lab.patch) re-read on it, and (3) G9's storage
forms (F1, and the disfavoured F2, F3, F3C of row 189) read on it at the check. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND
SPENT TARGETS: a floor and a re-read, not a fit, a registration or a flight; no constant is adopted. It opens no
corpus and reads nothing unpublished. This docstring is the pre-registration; it is committed alone, before any run
of this script (no smoke run was made). No pinned file is edited (world.py, patterns.py, the simulator-statistic files,
flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py): the rival and the forms are edits to the
clone's edit/ tree only, and the known-answer change is staged as diag/row241_ka_b2src.patch (default off), committed
separately after this file and before any run.

WHAT WAS READ BEFORE WRITING THIS (disclosed): diag/README.md "Rows 72 and 73" and "Row 189" and their report.json files.
They already print the release base on the source design (row 72's Amendment 1, B2RT: g +.027, SE .0056, z -1.44; D
.00525, so a pooled check SD near .19), v7f's fixed switch there (g +.369, z -.61) and the forms' 28-day signatures
against no labile level on B2RT (row 189). The plant below is sized from row 189's measured transmission (FP1: delta .06
of retrievability moved the check by about .004). No record of the readouts below exists; nothing of them was seen.

THE SOURCE'S DESIGN (SOURCE-CHECKS "Row 72", read from the PDF on 20 Nov). Every student saw the tutorial at the start of
session 1 and did practice set 1 right after it. Massers did both sets in session 1 and were tested in session 2, a week
later; Light Massers did set 1 only and were tested in session 2; Spacers did set 2 in session 2 and were tested in
session 3, a week after their last problem. known_answers.SPECS["B2"] instead puts every massed set on day 7, a week after
the lesson, and checks every arm on day 14, so its massed arm is a spaced repetition of the lesson (row 72's Amendment
1) and each arm's immediate check falls on the same day.

DESIGNS (known_answers' builders; diag/row241_ka_b2src.patch carries exactly these):
  B2SRC_M  _spec("B2RT-massed"): heavy_massed (L0, then 4 retrievals per skill on day 0; reference) and light_massed (L0,
           then 2 on day 0); end day 0; checks immediate, +7, +28.
  B2SRC_S  _spec("B2RT-spaced"): spaced (L0, then 2 on day 0 and 2 on day 7); end day 7; checks immediate, +7, +28.
  Read as one design B2SRC (arms merged per seed, the patch's MERGED_DESIGNS). B2-src = spaced minus heavy_massed at
  delayed_7 (each arm a week after its last session, as the source); B3-src = heavy_massed minus light_massed at
  delayed_7 (the source's null, p .8). Expectations, bands and PUBLISHED["B2"] (.62, .32, widening .25) unchanged.
  The battery's own B2 and B3 (B2-bat, B3-bat) are read beside, from the same records.

THE CLONE. lab/clone_lab.py Lab.freeze() at HEAD (DEFAULT_FILES); edit/ = HEAD + diag/row72_73_lab.patch (rows 72-73's
  switches) + row189_g9_levels.edits() (G9_FORMS[2], G9_FORMS[3] with G9_F3_RTRACE), applied in that order (the edits
  anchor on a line the patch keeps; checked by hand on a scratch copy: both anchors found once, world.py parses). Every
  flag off and G9 1 is HEAD byte for byte (N0). Scratch shared.paths scratch_root()/row241 (outside the repository: EXECUTION NOTE below;
  deleted at the end); records kept in diag/out/row241/records/. Spent seeds only (clone_lab asserts).
  Three worker processes at nice 10, one BLAS thread each.
SPECS (DF = harness evaluate.R58_DESIGN_FIX on every job; QUIT_CURVE 0, world.py's default; rows 72/73's flags off except
  where named; PRESENTATION_LEVER and SA1 are not in this tree's evaluator and stay off):
  REL   the release base: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1 (F1, the base's form)
  V7F   REL + SPACE_RULE v7f, SP_G .15, SP_T 10, R72_V7F_LAB 1 (row 72's fixed rival, rows 72-73's V7F)
  F2    G9 2 (Pavlik & Anderson 2005 Table 1's Experiment column); F3  G9 3; F3C  G9 3 + G9_F3_RTRACE (row 189's specs)
READOUTS (N 400, seeds 0-5):
  ka241  Readout.ka(specs = known_answers.SPECS + B2SRC_M + B2SRC_S): the whole battery B1-B9 and the source design on
         branches of one warm world per seed.
  pl241  custom (this file's pl_readout): B2SRC_M and B2SRC_S only, as readout_ka runs them, with a hook on the check:
         plant None, PL, PS or IN (below).
STATISTICS. Per contrast and seed, known_answers.contrast's: D = mean(X) - mean(Y) over learners at the check, g = D /
  sqrt((var_X + var_Y) / 2); over seeds 0-5 mean and seed SE; sign at 2 SE (the battery's rule); known_answers.unc's g 95%
  interval (t, 5 df) and z = (g - .62) / sqrt(.32^2 + .25^2 + se_g^2). Paired changes (spec minus REL, per seed D) at 3
  paired SE (clone_lab.paired_sign, k 3).
  B2 label (B1's size rule, for SA1): "B2 SIGN NOT REACHED" if the g 95% interval's lower end <= 0, else "B2 SIGN
  AND SIZE" if |z| <= 1, "B2 SIGN, SIZE SHORT" if z < -1, "B2 SIGN, SIZE OVER" if z > 1. The battery's verdict (PASS /
  FAIL (no effect) / FAIL (sign -)) and band (in / out of [.4, 1.5]) beside. B3: the battery's null rule (PASS if |g| <=
  .2 and 2 se_g <= .2; UNDECIDABLE if |g| <= .2 and 2 se_g > .2; FAIL (effect |g| > .2)).

DETECTION FLOOR (first; nothing in READS is read unless N0, N1a, N2, N3, FP1, FP2, FI and RES pass; else "ROW 241 FLOOR
  FAIL: NOT READ (<checks>)"; a spec whose own N1 fails is NOT READ and the rest are read; a failure is fixed only by a
  dated amendment committed before the read it affects):
  N0  NULL: edit/base equals head/base by digest, seed 0, on ka241 and on pl241 (plant None).
  N1  REPRODUCTION, to 1e-12 on every mean and variance, seeds 0-5 (the clone carries both edit sets, so each spec is
      checked against the run that made it on its own clone):
      a REL: every design of rows 72-73's kept ka-n400 REL equals ka241 REL's; B2SRC_M heavy_massed and B2SRC_S spaced
        delayed_7 equal rows 72-73's kept ka-b2rt-n400 REL (B2RT-massed massed, B2RT-spaced spaced); their immediate,
        delayed_7 and delayed_28 equal row 189's kept lev-n400 REL B2RT C cells; pl241 REL (plant None) B2SRC summaries
        equal ka241 REL's.
      b V7F: rows 72-73's kept ka-n400 V7F (every design) and ka-b2rt-n400 V7F (delayed_7).
      c F2, F3, F3C: row 189's kept ka-n400 (every design) and lev-n400 B2RT C cells (three checks).
  N2  THE STAGED PATCH: diag/row241_ka_b2src.patch applied to a scratch copy of known_answers.py; flag off: SPECS,
      CONTRASTS and PUBLISHED equal HEAD's by canonical digest; flag on (B2_SOURCE_DESIGN True): "B2" not in SPECS,
      SPECS["B2SRC_M"] and ["B2SRC_S"] equal this file's designs, and its battery table on ka241 REL's records gives this
      file's B2-src and B3-src D, se, g, se_g, sign and verdict to 1e-12.
  N3  THE HOOK TAKES: the plant operation touches at least one learner's target trace on every seed (PL, PS, IN).
  FP1 PLANT (pl241 REL, plant PL against plant None, paired): at heavy_massed's delayed_7 check, just before it is scored,
      every target trace with a labile gain loses delta = .5 of its retrievability (world._g9_set_ret, so theta loses
      G x ret x .5): a massed arm that forgets more, the spacing effect's direction. Must read B2-src's change in D "+"
      at 3 paired SE. Prior: g change about +.15 to +.2 (row 189's transmission at .06, scaled).
  FP2 DIRECTION (plant PS): the same operation on the spaced arm's delayed_7 check. Must read "-" at 3 paired SE.
  FI  INERT (plant IN): the same operation on heavy_massed, applied immediately AFTER its delayed_7 check is scored. Each
      check is scored on its own branch (evaluate.run_arm), so the operation has no path to any read: expected centre
      exactly 0. Must leave every check of every arm identical on every seed (digest of the arm results and every
      summary value). (Row 189's inert on unread components moved the check through growth coupling; this one cannot,
      by construction, so it tests the hook alone.) A derangement is not used: the statistic is a difference of two arm
      means on branches of one world, so any re-pairing of learners or seeds leaves its expectation at the observed D
      by arithmetic, and the label swap reads -D exactly; neither is a control of anything here.
  RES RESOLUTION: 3 x se_g of REL's B2-src below .406 (the half-width in g of |z| <= 1, sqrt(.32^2 + .25^2)), so the
      size rule can be read.

READS (registered verdict strings; <...> filled from the reads):
 (1) THE BATTERY ON THE SOURCE DESIGN (REL, ka241):
   "ROW 241 B2 (SOURCE DESIGN, REL): <battery verdict>; <B2 label>: g <g> (SE <se_g>), z <z>, band <in|out>"
   "ROW 241 B2 (BATTERY DESIGN, REL): <the same, on B2-bat>"        beside, deciding nothing
   "ROW 241 B3 (SOURCE DESIGN, REL): <null verdict>: g <g> (SE <se_g>)"; likewise B3 on the battery design beside.
   "ROW 241 BATTERY ON THE SOURCE DESIGN: <n> VERDICTS CHANGE (<cid: old -> new>)" over every contrast (B1, B1_0d, B2,
   B3, B4-B9, B6), the battery design's verdict against the source design's (only B2 and B3 can differ: N1a).
   The 28-day check (each arm four weeks after its last session) is reported beside, deciding nothing.
 (2) ROW 72'S RIVAL (V7F against REL, paired): its own B2-src g, z, label and change; then rows 72-73's screen rule
   (row72_73_switches.verdict, reimplemented here on the same inputs): targets from rows 72-73's kept targets-n1500
   (TV7F against TREL, seeds 0-3; tgt_read's rule: AWAY = away from or out of its band with |change| >= 3 paired SE, fit-
   config bands at HEAD), KA from ka241 with B2 and B3 on the source design (ka_beside's rule at 3 paired SE, the
   rival's own contrast B2 excepted). Read twice, with the battery's B2/B3 and with the source's:
   "ROW 241 ROW 72 RIVAL (SOURCE DESIGN): <TESTED: DISFAVOURED: <aways> | CANNOT TELL: <leans>>; VERDICT <UNCHANGED |
   CHANGES> (battery design: <verdict class>)". The KA aways that appear or disappear with the design are listed.
 (3) G9'S FORMS ON B2RT. Per form F in F2, F3, F3C against F1 (REL), paired: B2-src g, z, label, change in D at 3
   SE and the move of |z| ("toward" the published size if |z| falls and the change is clear at 3 SE, "away" if it
   rises and is clear, else "no clear move"); the same on B2-bat beside; separation = |change| on the source design
   over |change| on the battery design. Then row 189's step-4 rule (rows 72-73's verdict, own contrast B2 excepted) with
   targets from row 189's kept targets-n1500 (T<F> against TREL, seeds 0-3) and KA from ka241 with B2/B3 on the source
   design:
   "ROW 241 <F> ON B2RT: B2 g <g> (SE <se>), z <z>, <B2 label>; change from F1 <D> (SE <se>), <toward|away|no clear move>;
   DISFAVOURED <HOLDS: <aways> | DOES NOT HOLD: <leans>>"
   "ROW 241 FOR: <F2, F3 AND F3C STAY DISFAVOURED ON B2RT | <forms> NO LONGER DISFAVOURED>"
   Beside, deciding nothing: F1 and row 189's F2 dial points (Table 1 columns, EV_S 5 and 45) on B2RT's delayed_7 check
   from row 189's kept lev-n400 records (g and z only).
 (4) "ROW 241 RECOMMENDATION: SWITCH B2 AND B3 TO THE SOURCE DESIGN (diag/row241_ka_b2src.patch, B2_SOURCE_DESIGN), AS
   SOURCE AMENDMENT 3 DID FOR B5; THE RELEASE BASE'S B2 READS <B2 label> THERE AND IS DISCLOSED" if the floor passes;
   "ROW 241 RECOMMENDATION: NONE (FLOOR FAILED)" otherwise. The reason is the source, not the result: the battery's
   design is not the one the published size was measured on.

PRIORS (written before any run). REL B2-src about +.027 (row 72), so "B2 SIGN, SIZE SHORT" (z about -1.4) and PASS on
  sign; B2-bat about +.04, the same label; B3-src about 0, PASS or UNDECIDABLE. V7F: B2-src about +.37 (z about -.6, "B2
  SIGN AND SIZE"), and DISFAVOURED unchanged (P13, B1 and B7 do not depend on B2's design). Forms: on B2-src the forms
  differ from F1 by more than on B2-bat (row 189: D, the design, was the main loss); DISFAVOURED holds for all three
  (P13_summer_loss 1.4-1.6 and B1 do not depend on B2's design). FP1 about +.15 to +.2 in g; FP2 the mirror.

PLACEMENT (section 11; local only; the limit is the bash cgroup's 13,674 MB).
  | job | per unit (source) | peak memory | count | core-min |
  | ka241, N 400 | 15-19 s for the battery (rows 72-73, 189 kept records' `seconds`); two designs added | about .4 GB
  |   (row 219) | 5 specs x 6 + 2 null = 32 | about 11 |
  | pl241, N 400 | about 5 s (two of the battery's designs) | .4 GB | 4 x 6 + 2 = 26 | about 3 |
  About 14 core-minutes, under 10 minutes wall at 3 workers, far under the one-hour line; 3 x .4 GB against 13.7 GB.
  Launched detached at nice 10 with a tracked watcher beside it; resumable (clone_lab skips finished records).

EXECUTION NOTE (20 Nov 2026, before any statistic was computed or read; not an amendment: no design, statistic, threshold
  or verdict changes). The first launch put the scratch under <repo>/external. Inside the repository's work tree `git
  apply` (Lab.apply_patch) ignores paths outside its directory and exits 0, so row72_73_lab.patch was silently not
  applied and every V7F job failed ("R72_V7F_LAB is not a world constant"); only the go log's ok flags and timings were
  seen. Those records were deleted and the clone rebuilt with the scratch outside the repository (the session
  working copy), as rows 72-73 ran. N0 and N1 stand as registered.

    LDA_SCRATCH_DIR=<scratch outside the repo> python3 diag/row241_b2_source_design.py setup
    LDA_SCRATCH_DIR=<scratch outside the repo> nice -n 10 python3 diag/row241_b2_source_design.py go [hours]  # resumable
    LDA_SCRATCH_DIR=<scratch outside the repo> python3 diag/row241_b2_source_design.py floor   # out/row241/floor.json
    LDA_SCRATCH_DIR=<scratch outside the repo> python3 diag/row241_b2_source_design.py report  # out/row241/report.json
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, fit_config_bands  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row241"
OUT = HERE / "out" / "row241"
KEEP = OUT / "records"
PATCH72 = HERE / "row72_73_lab.patch"
KAPATCH = HERE / "row241_ka_b2src.patch"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
K3 = 3.0
DELTA = 0.5
TOL = 1e-12
ZHALF = math.sqrt(0.32 ** 2 + 0.25 ** 2)  # .406, the |z| <= 1 half-width in g (RES)
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
V0 = {**REL, "SPACE_RULE": "v7f", "SP_G": 0.15, "SP_T": 10.0}
WORLDS = {"REL": REL, "V7F": {**V0, "R72_V7F_LAB": 1}, "F2": {"G9": 2}, "F3": {"G9": 3},
          "F3C": {"G9": 3, "G9_F3_RTRACE": True}}
SPECS = {k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()}
FORMS = ("F2", "F3", "F3C")
ROW72 = HERE / "out" / "row72-73" / "records"
ROW189 = HERE / "out" / "row189" / "records"
CHECKS = ("immediate", "delayed_7", "delayed_28")
PLANT_ARM = {"PL": "heavy_massed", "PS": "spaced", "IN": "heavy_massed"}
EXPECT = {"B1": "+", "B2": "+", "B3": "null", "B4": "null", "B5": "+", "B6_novice": "+", "B6_reversal": "-", "B7": "+",
          "B8": "-0", "B9": "-"}  # rows 72-73's ka_beside
F2_DIALS = ("F2red", "F2bah", "F2rum", "F2you", "F2gle", "F2ev5", "F2ev45")


# ------------------------------------------------------------------------------------------------ designs
def src_designs(KA):
    return {"B2SRC_M": KA._spec("B2RT-massed", [
                KA._arm("heavy_massed", [KA.L0, KA._ph("Massed 4", "retrieval", [0], 4)], ref=True),
                KA._arm("light_massed", [KA.L0, KA._ph("Massed 2", "retrieval", [0], 2)])], 0, [7, 28]),
            "B2SRC_S": KA._spec("B2RT-spaced", [
                KA._arm("spaced", [KA.L0, KA._ph("Spaced 2+2", "retrieval", [0, 7], 2)], ref=True)], 7, [7, 28])}


_RD = {}


def rd(name):
    if not _RD:
        KA = CL.known_answers_module()
        specs = {**copy.deepcopy(KA.SPECS), **src_designs(KA)}
        _RD.update({"ka": Readout.ka(specs=specs, name="ka241-n400")})
        for p in (None, "PL", "PS", "IN"):
            _RD[f"pl{p or ''}"] = Readout.custom("row241_b2_source_design:pl_readout", {"n": 400, "plant": p},
                                                 name=f"pl241{'-' + p if p else ''}-n400")
    return _RD[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


# ------------------------------------------------------------------------------------------------ job side
def pl_readout(root, spec, seed, params):
    """B2SRC_M and B2SRC_S as readout_ka runs them (one warm world, every arm on a branch), with the plant hook."""
    import numpy as np
    import clone_lab as CLj
    KA = CLj.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CLj._assert_tree(root)
    levers = C.load_levers()
    CLj._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plans = {k: C.compile_design(v, levers) for k, v in src_designs(KA).items()}
    mode = params.get("plant")
    assert mode in (None, "PL", "PS", "IN")
    st = {"arm": None, "n": 0, "targets": None, "hits": 0}
    orig = WA.test_score_items

    def op(c):
        for k in st["targets"]:
            i = np.flatnonzero(c.g9_G[:, k] > 0)
            if len(i):
                W._g9_set_ret(c, i, np.full(len(i), k), c.g9_ret[i, k] * (1 - DELTA))
                st["hits"] += int(len(i))

    def wrapped(W_, c, d, comps, *a, **kw):
        n = st["n"]
        st["n"] += 1
        hit = mode is not None and st["arm"] == PLANT_ARM[mode] and n == 1  # n 1 = delayed_7 (immediate, +7, +28)
        if hit and mode != "IN":
            op(c)
        out = orig(W_, c, d, comps, *a, **kw)
        if hit and mode == "IN":
            op(c)
        return out

    WA.test_score_items = wrapped
    try:
        starts = {p["start"]["day"] for p in plans.values()}
        assert len(starts) == 1, starts
        start = starts.pop()
        w = W.build(seed)
        while w.day < start:
            W.school_day(w)
        masks = E.group_masks(W, w, "all")
        res = {}
        for key, plan in plans.items():
            targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
            res[key] = {}
            for a in plan["arms"]:
                st.update({"arm": a["name"], "n": 0, "targets": targets})
                res[key][a["name"]] = E.run_arm(W, W.branch(w), a, plan, targets, seed)
                assert st["n"] == len(CHECKS), st["n"]
    finally:
        WA.test_score_items = orig
    CLj._assert_tree(root)
    summ = KA.summarise_battery({"masks": masks, "res": res})
    return {"stats": {"summary": summ, "hits": st["hits"]}, "digest": CLj.digest(res)}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    import row189_g9_levels as R189
    L = lab()
    sha = L.freeze()
    L.apply_patch(PATCH72, "row72_73_lab.patch (rows 72-73's switches, all off)")
    L.apply_edits(R189.edits(), label="row 189: G9 F2 and F3 + G9_F3_RTRACE, all off")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(rd(r), tree, spec, s, pythonpath=PYPATH) for s in seeds]


def all_jobs(L):
    jobs = J(L, "ka", "base", [0], "head") + J(L, "ka", "base", [0]) + J(L, "pl", "base", [0], "head") + J(L, "pl", "base", [0])
    for p in ("pl", "plPL", "plPS", "plIN"):
        jobs += J(L, p, "REL", SEEDS)
    for sp in ("REL", "V7F") + FORMS:
        jobs += J(L, "ka", sp, SEEDS)
    return jobs


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    r = L.run(all_jobs(L), workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    print("jobs done" if r["left"] == 0 and not r.get("failed") else f"left {r['left']}; run go again", flush=True)


def _recs(L, r, spec, seeds, tree="edit"):
    x = L.load(rd(r), tree, spec, seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {r} {tree} {spec}"
    return x


def _kept(keep, name, spec, seeds):
    x = CL.load_kept(keep, name, "edit", spec, seeds)
    assert [y["seed"] for y in x] == list(seeds), f"missing kept {keep} {name} {spec}"
    return x


# ------------------------------------------------------------------------------------------------ statistics
def merged(summary):
    s = dict(summary)
    s["B2SRC"] = {**summary["B2SRC_M"], **summary["B2SRC_S"]}
    return s


def contrasts():
    KA = CL.known_answers_module()
    out = {}
    for c in KA.CONTRASTS:
        if c[0] in ("B2", "B3"):
            out[c[0] + "_bat"] = c
            out[c[0]] = (c[0], "B2SRC") + tuple(c[2:])
        else:
            out[c[0]] = c
    out["B2_28"] = ("B2", "B2SRC", "spaced", "heavy_massed", "delayed_28", "all", "+", (0.4, 1.5))
    out["B3_28"] = ("B3", "B2SRC", "heavy_massed", "light_massed", "delayed_28", "all", "null", None)
    out["B2_bat_28"] = ("B2", "B2", "spaced", "heavy_massed", "delayed_28", "all", "+", (0.4, 1.5))
    return out


def b2_label(u):
    if u["g_95"][0] <= 0:
        return "B2 SIGN NOT REACHED"
    z = u["z_from_published"]
    return "B2 SIGN AND SIZE" if abs(z) <= 1 else ("B2 SIGN, SIZE SHORT" if z < -1 else "B2 SIGN, SIZE OVER")


def table(recs):
    """Every contrast (source and battery designs) on one spec's records: known_answers.contrast and unc."""
    KA = CL.known_answers_module()
    rr = [{"summary": merged(r["stats"]["summary"]), "seed": r["seed"]} for r in sorted(recs, key=lambda x: x["seed"])]
    holes = sorted({h for r in recs for hs in r["stats"]["holes"].values() for h in hs})
    out = {}
    for cid, c in contrasts().items():
        hid = KA.UNREAD_LEVER_HOLES.get(c[0])
        if hid and hid in holes:
            out[cid] = {"verdict": "NOT EXPRESSIBLE", "hole": hid}
            continue
        u = KA.contrast(rr, c)
        pub = KA.PUBLISHED.get(c[0])
        u.update(KA.unc(u["D"], u["se"], u["g"], u["se_g"], u["n_seeds"], c[6], pub))
        if c[0] == "B2":
            u["label"] = b2_label(u)
        out[cid] = u
    if "B6_novice" in out and "B6_reversal" in out:
        out["B6"] = {"verdict": "PASS" if out["B6_novice"]["verdict"] == out["B6_reversal"]["verdict"] == "PASS"
                     else "FAIL"}
    return out


def _ps(v):
    return CL.paired_sign(v, k=K3)


def beside(tref, tsp, which):
    """rows 72-73's ka_beside rule at 3 paired SE; which maps each EXPECT contrast to the table key read."""
    rows = {}
    for cid, e in EXPECT.items():
        key = which.get(cid, cid)
        u, u0 = tsp.get(key), tref.get(key)
        if not u or not u0 or "per_seed" not in u or u.get("verdict") == "NOT EXPRESSIBLE":
            continue
        ch = _ps([b - a for a, b in zip(u0["per_seed"], u["per_seed"])])
        if abs(ch["mean"]) < K3 * ch["se"]:
            dr = "no clear move"
        elif e == "null":
            dr = "toward" if abs(u["g"]) < abs(u0["g"]) else "away"
        elif e == "-0":
            dr = "toward" if ch["mean"] < 0 else "away"
        else:
            dr = "toward" if (1 if e == "+" else -1) * ch["mean"] > 0 else "away"
        rows[cid] = {"read": key, "g_ref": u0["g"], "g": u["g"], "change_D": ch["mean"], "se": ch["se"], "direction": dr,
                     "own": cid == "B2"}
    return rows


def tgt_rows(keep, ref, spec):
    """rows 72-73's tgt_read on kept records (fit-config bands at HEAD)."""
    import numpy as np
    a = {r["seed"]: r["stats"] for r in _kept(keep, "targets-n1500", ref, TGT_SEEDS)}
    b = {r["seed"]: r["stats"] for r in _kept(keep, "targets-n1500", spec, TGT_SEEDS)}
    bands = fit_config_bands(WM)
    se_ = CL.side_effects(a, b, bands=bands)
    rows = {}
    for k, r in se_["rows"].items():
        if r["identical"]:
            continue
        clear = abs(r["change"]) >= K3 * r["paired_se"] if r["paired_se"] > 0 else r["change"] != 0
        mv = None
        if k in bands:
            def dist(x, bd=bands[k]):
                return max(bd[0] - x, 0.0, x - bd[1])
            dh, de = dist(r["head"]), dist(r["edit"])
            mv = "toward" if de < dh else ("away" if de > dh else "inside")
        rows[k] = {**{x: r[x] for x in ("head", "edit", "change", "paired_se")}, "band": bands.get(k), "band_move": mv,
                   "clear_3se": bool(clear), "z_paired": r["change"] / r["paired_se"] if r["paired_se"] > 0 else float(np.inf)}
    return rows


def verdict(tg, kb, fail="CANNOT TELL"):
    """rows 72-73's verdict (row 189 used it with its own vocabulary for the not-disfavoured case)."""
    away = [f"{k} {r['head']:.3f} -> {r['edit']:.3f} ({r['change']:+.4f}, SE {r['paired_se']:.4f}; band {r['band']})"
            for k, r in tg.items() if r["band_move"] == "away" and r["clear_3se"]]
    away += [f"KA {c} g {r['g_ref']:+.3f} -> {r['g']:+.3f} (D {r['change_D']:+.4f}, SE {r['se']:.4f})"
             for c, r in kb.items() if r["direction"] == "away" and not r["own"]]
    toward = [f"{k} ({r['change']:+.4f}, SE {r['paired_se']:.4f})" for k, r in tg.items()
              if r["band_move"] == "toward" and r["clear_3se"]]
    soft = [f"{k} ({r['change']:+.4f}, SE {r['paired_se']:.4f})" for k, r in tg.items()
            if r["band_move"] == "away" and not r["clear_3se"] and abs(r["z_paired"]) >= 2]
    if away:
        return "TESTED: DISFAVOURED: " + "; ".join(away), away
    if fail == "CANNOT TELL":
        return ("CANNOT TELL: leans to the rival on " + (", ".join(toward) or "none") + "; to the base on " +
                (", ".join(soft) or "none")), away
    return ("TESTED: NOT DISFAVOURED: leans to the form on " + (", ".join(toward) or "none") + "; to the base on " +
            (", ".join(soft) or "none")), away


def b2_read(tref, tsp, key):
    u, u0 = tsp[key], tref[key]
    ch = _ps([b - a for a, b in zip(u0["per_seed"], u["per_seed"])])
    clear = ch["sign"] != "0"
    dz = abs(u["z_from_published"]) - abs(u0["z_from_published"])
    mv = ("toward" if dz < 0 else "away") if clear else "no clear move"
    return {"g": u["g"], "se_g": u["se_g"], "z": u["z_from_published"], "label": u["label"], "verdict": u["verdict"],
            "D": u["D"], "change_D": ch["mean"], "se": ch["se"], "sign_3se": ch["sign"], "abs_z_change": dz, "move": mv}


# ------------------------------------------------------------------------------------------------ floor
def _cmp(a, b):
    """Largest absolute difference between two [mean, var] pairs (or nested dicts of them)."""
    if isinstance(a, dict):
        assert set(a) == set(b), (sorted(a), sorted(b))
        return max([_cmp(a[k], b[k]) for k in a] or [0.0])
    return max(abs(x - y) for x, y in zip(a, b)) if not any(isinstance(x, float) and math.isnan(x) for x in a + b) \
        else (0.0 if all((math.isnan(x) and math.isnan(y)) or x == y for x, y in zip(a, b)) else float("inf"))


def _ka_patched(flag: bool):
    """diag/row241_ka_b2src.patch applied to a scratch copy of HEAD's known_answers.py, imported with B2_SOURCE_DESIGN =
    flag."""
    import shutil
    d = SCR / f"kapatch{int(flag)}"
    shutil.rmtree(d, ignore_errors=True)
    rel = (layout.MODEL_REL + '/diag/known_answers.py')
    (d / rel).parent.mkdir(parents=True)
    (d / rel).write_bytes(subprocess.check_output(["git", "show", f"HEAD:{rel}"], cwd=REPO))
    subprocess.check_call(["git", "init", "-q", "."], cwd=d)
    subprocess.check_call(["git", "apply", str(KAPATCH)], cwd=d)
    t = (d / rel).read_text()
    assert t.count("B2_SOURCE_DESIGN = False\n") == 1
    if flag:
        t = t.replace("B2_SOURCE_DESIGN = False\n", "B2_SOURCE_DESIGN = True\n")
    name = f"ka241_patched_{int(flag)}"
    (d / f"{name}.py").write_text(t)
    # executed under the real file's name, so its paths (claims.yaml, ontology/check.py) resolve as known_answers' do
    import types
    mod = types.ModuleType(name)
    mod.__file__ = str(HERE / "known_answers.py")
    sys.modules[name] = mod
    sys.path.insert(0, str(HERE))
    try:
        exec(compile(t, str(HERE / "known_answers.py"), "exec"), mod.__dict__)
    finally:
        sys.path.remove(str(HERE))
    return mod


def _patched_table(mod, recs):
    kr = [{"seed": r["seed"], "summary": r["stats"]["summary"], "holes": []} for r in sorted(recs, key=lambda x: x["seed"])]
    old = mod.load, mod.SEEDS
    mod.load, mod.SEEDS = (lambda kind, tree, name, seeds_: kr), [r["seed"] for r in kr]
    try:
        return mod.battery_table(["lab"])["lab"]
    finally:
        mod.load, mod.SEEDS = old


def floor_report(L):
    KA = CL.known_answers_module()
    f = {}
    f["N0"] = {r: _recs(L, r, "base", [0], "head")[0]["digest"] == _recs(L, r, "base", [0])[0]["digest"]
               for r in ("ka", "pl")}
    # N1
    n1 = {}

    def worst_ka(spec, keep, kname, kspec):
        mine = {r["seed"]: r["stats"]["summary"] for r in _recs(L, "ka", spec, SEEDS)}
        kept = {r["seed"]: r["stats"]["summary"] for r in _kept(keep, kname, kspec, SEEDS)}
        return max(_cmp(kept[s][d], mine[s][d]) for s in SEEDS for d in kept[s])

    def worst_b2rt(spec, keep, kname, kspec, checks=("delayed_7",), lev=False):
        mine = {r["seed"]: r["stats"]["summary"] for r in _recs(L, "ka", spec, SEEDS)}
        kept = {r["seed"]: r["stats"] for r in _kept(keep, kname, kspec, SEEDS)}
        w = 0.0
        for s in SEEDS:
            for (md, ma), (kd, kar) in ((("B2SRC_M", "heavy_massed"), ("B2RT-massed", "massed")),
                                        (("B2SRC_S", "spaced"), ("B2RT-spaced", "spaced"))):
                for ck in checks:
                    kv = kept[s][kd][kar][f"C|{ck}"] if lev else kept[s]["summary"][kd][kar][f"{ck}|all"]
                    w = max(w, _cmp(kv, mine[s][md][ma][f"{ck}|all"]))
        return w
    n1["REL"] = {"ka_vs_row72": worst_ka("REL", ROW72, "ka-n400", "REL"),
                 "b2rt_vs_row72": worst_b2rt("REL", ROW72, "ka-b2rt-n400", "REL"),
                 "b2rt_vs_row189_lev": worst_b2rt("REL", ROW189, "lev-n400", "REL", CHECKS, lev=True)}
    pl0 = {r["seed"]: r["stats"]["summary"] for r in _recs(L, "pl", "REL", SEEDS)}
    ka0 = {r["seed"]: r["stats"]["summary"] for r in _recs(L, "ka", "REL", SEEDS)}
    n1["REL"]["pl_vs_ka"] = max(_cmp(pl0[s][d], ka0[s][d]) for s in SEEDS for d in ("B2SRC_M", "B2SRC_S"))
    n1["V7F"] = {"ka_vs_row72": worst_ka("V7F", ROW72, "ka-n400", "V7F"),
                 "b2rt_vs_row72": worst_b2rt("V7F", ROW72, "ka-b2rt-n400", "V7F")}
    for fm in FORMS:
        n1[fm] = {"ka_vs_row189": worst_ka(fm, ROW189, "ka-n400", fm),
                  "b2rt_vs_row189_lev": worst_b2rt(fm, ROW189, "lev-n400", fm, CHECKS, lev=True)}
    f["N1"] = {k: {**v, "pass": all(x <= TOL for x in v.values())} for k, v in n1.items()}
    # N2
    off, on = _ka_patched(False), _ka_patched(True)
    dig = {"head": CL.sha_bytes(CL.canon([KA.SPECS, KA.CONTRASTS, KA.PUBLISHED]).encode()),
           "off": CL.sha_bytes(CL.canon([off.SPECS, off.CONTRASTS, off.PUBLISHED]).encode())}
    my = src_designs(KA)
    tab_on = _patched_table(on, _recs(L, "ka", "REL", SEEDS))
    tab_my = table(_recs(L, "ka", "REL", SEEDS))
    wn = 0.0
    for cid in ("B2", "B3"):
        for k in ("D", "se", "g", "se_g"):
            wn = max(wn, abs(tab_on[cid][k] - tab_my[cid][k]))
        wn = max(wn, 0.0 if (tab_on[cid]["sign"], tab_on[cid]["verdict"]) == (tab_my[cid]["sign"], tab_my[cid]["verdict"])
                 else float("inf"))
    f["N2"] = {"off_digest_equal": dig["head"] == dig["off"], "on_b2_removed": "B2" not in on.SPECS,
               "on_designs_equal": CL.canon({k: on.SPECS[k] for k in my}) == CL.canon(my), "on_table_worst": wn}
    f["N2"]["pass"] = (f["N2"]["off_digest_equal"] and f["N2"]["on_b2_removed"] and f["N2"]["on_designs_equal"]
                       and wn <= TOL)
    # N3, plants
    base = {r["seed"]: r for r in _recs(L, "pl", "REL", SEEDS)}

    def b2d(summary, ck="delayed_7"):
        s = merged(summary)["B2SRC"]
        return s["spaced"][f"{ck}|all"][0] - s["heavy_massed"][f"{ck}|all"][0]
    pl = {}
    for m in ("PL", "PS", "IN"):
        rr = {r["seed"]: r for r in _recs(L, "pl" + m, "REL", SEEDS)}
        pl[m] = {"hits": [rr[s]["stats"]["hits"] for s in SEEDS],
                 "change_D": _ps([b2d(rr[s]["stats"]["summary"]) - b2d(base[s]["stats"]["summary"]) for s in SEEDS])}
        if m == "IN":
            pl[m]["identical"] = all(rr[s]["digest"] == base[s]["digest"] and
                                     _cmp(rr[s]["stats"]["summary"], base[s]["stats"]["summary"]) == 0 for s in SEEDS)
    f["N3"] = {m: all(h > 0 for h in pl[m]["hits"]) for m in pl}
    f["FP1"] = {**pl["PL"]["change_D"], "pass": pl["PL"]["change_D"]["sign"] == "+"}
    f["FP2"] = {**pl["PS"]["change_D"], "pass": pl["PS"]["change_D"]["sign"] == "-"}
    f["FI"] = {"identical": pl["IN"]["identical"], "change_D": pl["IN"]["change_D"]["mean"], "pass": pl["IN"]["identical"]}
    f["RES"] = {"three_se_g": 3 * tab_my["B2"]["se_g"], "limit": ZHALF, "pass": 3 * tab_my["B2"]["se_g"] < ZHALF}
    must = {"N0": all(f["N0"].values()), "N1a": f["N1"]["REL"]["pass"], "N2": f["N2"]["pass"],
            "N3": all(f["N3"].values()), "FP1": f["FP1"]["pass"], "FP2": f["FP2"]["pass"], "FI": f["FI"]["pass"],
            "RES": f["RES"]["pass"]}
    bad = [k for k, v in must.items() if not v]
    f["checks"] = must
    f["pass"] = not bad
    f["verdict"] = "ROW 241 FLOOR PASS" if not bad else f"ROW 241 FLOOR FAIL: NOT READ ({', '.join(bad)})"
    f["specs_not_read"] = [k for k in ("V7F",) + FORMS if not f["N1"][k]["pass"]]
    return f


def floor():
    L = lab()
    f = floor_report(L)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], "; specs not read:", f["specs_not_read"] or "none", flush=True)


# ------------------------------------------------------------------------------------------------ report
def fmt_b2(cid, design, u):
    band = "in" if u.get("size") == "in band" else "out"
    return (f"ROW 241 {cid} ({design}, REL): {u['verdict']}; {u['label']}: g {u['g']:+.3f} (SE {u['se_g']:.3f}), "
            f"z {u['z_from_published']:+.2f}, band {band}")


def fmt_b3(design, u):
    return f"ROW 241 B3 ({design}, REL): {u['verdict']}: g {u['g']:+.3f} (SE {u['se_g']:.3f})"


def _vclass(v):
    return "DISFAVOURED" if v.startswith("TESTED: DISFAVOURED") else v.split(":")[0]


def report():
    L = lab()
    f = floor_report(L)
    rep = {"what": "row 241 (diag/row241_b2_source_design.py): known answer B2 on Rohrer & Taylor 2007 Exp 1's own design; "
                   "the battery, row 72's rival and G9's forms re-read on it; development evidence on spent seeds and "
                   "targets", "clone_commit": L.meta["commit"], "floor": f}
    OUT.mkdir(parents=True, exist_ok=True)
    if not f["pass"]:
        rep["recommendation"] = "ROW 241 RECOMMENDATION: NONE (FLOOR FAILED)"
        (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
        print(f["verdict"])
        return rep
    T = {sp: table(_recs(L, "ka", sp, SEEDS)) for sp in ("REL", "V7F") + FORMS if sp == "REL" or sp not in f["specs_not_read"]}
    t = T["REL"]
    v = {}
    # (1) the battery
    v["B2_src"] = fmt_b2("B2", "SOURCE DESIGN", t["B2"])
    v["B2_bat"] = fmt_b2("B2", "BATTERY DESIGN", t["B2_bat"])
    v["B3_src"] = fmt_b3("SOURCE DESIGN", t["B3"])
    v["B3_bat"] = fmt_b3("BATTERY DESIGN", t["B3_bat"])
    KA = CL.known_answers_module()
    ch = []
    for c in [c[0] for c in KA.CONTRASTS] + ["B6"]:
        old = t.get(c + "_bat", t.get(c))
        new = t.get(c)
        if old and new and old.get("verdict") != new.get("verdict"):
            ch.append(f"{c}: {old['verdict']} -> {new['verdict']}")
    v["battery"] = f"ROW 241 BATTERY ON THE SOURCE DESIGN: {len(ch)} VERDICTS CHANGE ({'; '.join(ch) or 'none'})"
    rep["battery_REL"] = {k: {x: u.get(x) for x in ("D", "se", "g", "se_g", "g_95", "sign", "verdict", "size",
                                                    "z_from_published", "label", "p_expected")} for k, u in t.items()}
    # (2) row 72's rival
    which_src, which_bat = {}, {"B2": "B2_bat", "B3": "B3_bat"}
    if "V7F" in T:
        tg = tgt_rows(ROW72, "TREL", "TV7F")
        kb_s, kb_b = beside(t, T["V7F"], which_src), beside(t, T["V7F"], which_bat)
        vs, aw_s = verdict(tg, kb_s)
        vb, aw_b = verdict(tg, kb_b)
        own = b2_read(t, T["V7F"], "B2")
        own_b = b2_read(t, T["V7F"], "B2_bat")
        same = _vclass(vs) == _vclass(vb)
        v["rival72"] = (f"ROW 241 ROW 72 RIVAL (SOURCE DESIGN): {vs}; VERDICT {'UNCHANGED' if same else 'CHANGES'} "
                        f"(battery design: {_vclass(vb)})")
        rep["rival72"] = {"own_B2_src": own, "own_B2_bat": own_b, "targets": tg, "ka_src": kb_s, "ka_bat": kb_b,
                          "verdict_src": vs, "verdict_bat": vb,
                          "ka_aways_appear": sorted(set(a for a in aw_s if a.startswith("KA")) - set(a for a in aw_b if a.startswith("KA"))),
                          "ka_aways_vanish": sorted(set(a for a in aw_b if a.startswith("KA")) - set(a for a in aw_s if a.startswith("KA")))}
    else:
        v["rival72"] = "ROW 241 ROW 72 RIVAL: NOT READ (its N1 failed)"
    # (3) the forms
    rep["forms"] = {}
    still = []
    for fm in FORMS:
        if fm not in T:
            v[fm] = f"ROW 241 {fm} ON B2RT: NOT READ (its N1 failed)"
            continue
        tg = tgt_rows(ROW189, "TREL", "T" + fm)
        kb_s, kb_b = beside(t, T[fm], which_src), beside(t, T[fm], which_bat)
        vs, aw_s = verdict(tg, kb_s, fail="NOT DISFAVOURED")
        vb, aw_b = verdict(tg, kb_b, fail="NOT DISFAVOURED")
        o, ob = b2_read(t, T[fm], "B2"), b2_read(t, T[fm], "B2_bat")
        sep = abs(o["change_D"]) / abs(ob["change_D"]) if ob["change_D"] else float("inf")
        holds = vs.startswith("TESTED: DISFAVOURED")
        still.append(holds)
        v[fm] = (f"ROW 241 {fm} ON B2RT: B2 g {o['g']:+.3f} (SE {o['se_g']:.3f}), z {o['z']:+.2f}, {o['label']}; change "
                 f"from F1 {o['change_D']:+.4f} (SE {o['se']:.4f}), {o['move']}; DISFAVOURED "
                 + (f"HOLDS: {'; '.join(aw_s)}" if holds else f"DOES NOT HOLD: {vs.split(':', 1)[1].strip()}"))
        rep["forms"][fm] = {"B2_src": o, "B2_bat": ob, "separation_src_over_bat": sep, "verdict_src": vs, "verdict_bat": vb,
                            "targets_away": [a for a in aw_s if not a.startswith("KA")],
                            "ka_src": kb_s, "ka_bat": kb_b}
    v["verdict_row241"] = ("ROW 241 FOR: F2, F3 AND F3C STAY DISFAVOURED ON B2RT" if all(still) and len(still) == 3 else
                  "ROW 241 FOR: " + ", ".join(fm for fm, h in zip(FORMS, still) if not h) + " NO LONGER DISFAVOURED")
    # beside: F1 and row 189's F2 dial points on B2RT delayed_7 from kept lev records
    import numpy as np
    pub = KA.PUBLISHED["B2"]
    bes = {}
    for sp in ("REL",) + FORMS + F2_DIALS:
        gs = []
        for r in _kept(ROW189, "lev-n400", sp, SEEDS):
            a, b = r["stats"]["B2RT-spaced"]["spaced"]["C|delayed_7"], r["stats"]["B2RT-massed"]["massed"]["C|delayed_7"]
            gs.append((a[0] - b[0]) / math.sqrt((a[1] + b[1]) / 2))
        g, se_g = float(np.mean(gs)), float(np.std(gs, ddof=1) / math.sqrt(len(gs)))
        bes[sp] = {"g": g, "se_g": se_g, "z": (g - pub[0]) / math.sqrt(pub[1] ** 2 + pub[2] ** 2 + se_g ** 2)}
    rep["beside_row189_lev_b2rt_delayed7"] = bes
    v["recommendation"] = ("ROW 241 RECOMMENDATION: SWITCH B2 AND B3 TO THE SOURCE DESIGN (diag/row241_ka_b2src.patch, "
                           "B2_SOURCE_DESIGN), AS SOURCE AMENDMENT 3 DID FOR B5; THE RELEASE BASE'S B2 READS "
                           f"{t['B2']['label']} THERE AND IS DISCLOSED")
    rep["verdicts"] = v
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for k, x in v.items():
        print(x)
    return rep


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    cmd = a[0] if a else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(a[1] if len(a) > 1 else None)
    elif cmd == "floor":
        floor()
    elif cmd == "report":
        report()
    else:
        raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()
