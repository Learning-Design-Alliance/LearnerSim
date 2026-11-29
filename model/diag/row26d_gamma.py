"""
work queue row 26, part 4: Read 1 of row 26c (diag/row26c_gamma_pk_reads.py; GAMMA_R) re-read on the release base as
it now stands, with keys (R188_RED 2, R188_KNOWN 1, R188_TAU .25, R188_RED_C 4: H2-THR, rows 55/188). Row 26c ran
on the base before (its README section "Row 26 part 3", proposal 2). Under, on an assisted attempt the steps
the learner already knows past R188_TAU add R188_RED_C x their known amount to the overload after capacity (R188_RED 2),
and GAMMA_R multiplies that overload; also removes the 0.5 halving of an assisted attempt's gain on automated
components. DEVELOPMENT EVIDENCE ON SPENT SEEDS: readings on the release base, report-only. Nothing here fits,
adopts or changes a constant: constants.yaml, release_base.py and every pinned file (world.py, patterns.py, the
simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py) are untouched;
constants are set per job on a clone, and the captures are row 26c's runtime wrappers in the job's own process. No corpus
is opened; spent seeds only (the same 31 as row 26c; clone_lab asserts it in every job). This docstring is the
pre-registration; the file is committed alone, before any run of it.

HELD-OUT CHECK: as row 26c's (the same readouts, imported). No readout computes IAFM_theta (held out), P4, T1, P10 or any
patterns.py statistic; holdout.yaml and shared/holdout.py are not opened. E10 is reproduction-only and held out of the
advice: printed beside, never read for a label.

CODE: row 26c's, imported, not copied. The advice jobs call row26c_gamma_pk_reads:adv_readout (row 403b's rb_readout with
GAMMA_R recorded at every design-world install); the parent reuses row 26c's adv_level, place, pk_rule, plant_gaps,
gap_readout and _Capture, and row 26b's agg. The one job function here, world_readout, is row 26c's with the base check
made a parameter (row 26c's asserts the current REL, so it cannot run FG0's world part on row 26c's base). Verdict lines
built by row 26c's helpers carry its head "ROW 26c"; they are printed with "ROW 26d" in its place (a text substitution,
nothing else). Clone: lab/clone_lab.py frozen at this commit (run from a git worktree at it, so another session's edits to
the working tree cannot reach the jobs), edit/ = HEAD + diag/row115_slot_tau.patch (inert at default), as rows 403b, 26b
and 26c. The clone's files differ from row 26c's only in world.py, by the rows 55/188 rivals build (R188_KNOWN,
R188_TAU, R188_GAIN, R188_RHO, default off): FG0 tests that this is bit-identical with them off.

THE BASES. REL = release_base.REL as committed (four keys included). R26C = REL with four keys at world.py's
defaults (R188_RED 0, R188_KNOWN 0, R188_TAU 0.0, R188_RED_C 0.0): row 26c's REL ('s release_base.REL, which has
every other key at the same value). Both carry GAMMA_R .5 unless a spec says otherwise.

READ 1, PART A1, THE ADVICE (as row 26c's A1). Specs G14, G20, G27 = REL with GAMMA_R 1.4, 2.0, 2.7, and REL itself
(GAMMA_R .5), each on all 31 spent seeds, readouts "g26d-e19" (designs a (base, no_quitting), b, c; E1-E9) and "g26d-e10"
(design d; E10). Rule: row 108's (row 26c's adv_level, unchanged: g in learner SD, I3 = g +- 3 SE, margin .05 SD; .02 and
.10 beside, deciding nothing; K 3), against REL at the same base; advice changes by row 403b's definitions (REL SETTLED and
the level SETTLED in another class, or REL OPEN and the level reverses its sign). Comparisons E1, E2, E3, E6, E7, E8, E9;
E10 beside. The advice in force: E1, E2 ARM AHEAD; E3 REFERENCE AHEAD; E6, E9 NO MATERIAL DIFFERENCE; E7 open, sign clear
; E8 as REL reads it.
  VERDICT STRINGS, A1 (row 26c's, head "ROW 26d"): per level and comparison "ROW 26d: GAMMA_R <v> <c> UNCHANGED (<label>)"
  or "ROW 26d: GAMMA_R <v> <c> CHANGED (<REL's label> -> <X's label>) [tag]"; per level "ROW 26d GAMMA_R <v> (against
  REL): NO RECOMMENDATION CHANGES ON E1-E9 | RECOMMENDATION CHANGES AT <c (old -> new)>; ..." with "; OTHER LABEL CHANGES
  AT ..", "; SIGN REVERSES AT ..", "; MOVES AT 3 SE: .."; advice line "ROW 26d ADVICE: NO ADVICE LABEL CHANGES" or "ROW 26d
  ADVICE: <c> CHANGES AT GAMMA_R <v>, ...; ..."; E10 beside "ROW 26d GAMMA_R <v> E10 (HELD OUT OF THE ADVICE):
  <label> (g <g>, shift <s>)".
  AGAINST ROW 26c (the question this row answers). At each level (.5, 1.4, 2.0, 2.7), row 26c's adv_level applied with this
  row's records as the level and row 26c's kept records at the same GAMMA_R (its REL, G14, G20, G27 on its base) as the
  reference, paired by seed: per comparison shift at that GAMMA_R (mean paired difference in g, its SE, moves at
  3 SE), whether reaches it (per-seed d bit-identical = DOES NOT REACH), and the label change. Lines: per level
  "ROW 26d AGAINST ROW 26c AT GAMMA_R <v>: NO LABEL CHANGES ON E1-E9" or "ROW 26d AGAINST ROW 26c AT GAMMA_R <v>: <c>
  (<26c label> -> <26d label>)[ ADVICE CHANGE], ..."; then "ROW 26d AGAINST ROW 26c: NO ADVICE LABEL CHANGES" or "ROW 26d
  AGAINST ROW 26c: ADVICE LABEL CHANGES AT <c> (GAMMA_R <v>, ...); ..." (advice change as above, with row 26c's label at
  that level in REL's place). And the question of row 26c's own read, restated on this base: does GAMMA_R 1.4-2.7 change an
  advice label against REL here, where on row 26c's base it changed none.
  E7 AT .5, REPORTED ONLY (no disclosure changes): "ROW 26d E7 ON THE CURRENT REL AT GAMMA_R .5: <label> (g <g> [I3 <lo>,
  <hi>]); ROW 26c'S BASE: <label>; DISCLOSES: OPEN, SIGN CLEAR".

READ 1, PART A2, THE MODEL'S ACCURACY COST PER ELEMENT OF OVERLOAD (as row 26c's A2; row 26c's capture and its primary
"drop per element" on the observed and production scales, the beside quantities and the realized slope). World jobs
"g26d-world" (W.build(seed), N 1500, REL plus the variant, the first 180 school days) at GAMMA_R 0 (WG0, seeds 0-7, floor
only), .5 (WREL), 1.4, 2.0, 2.7 (WG14, WG20, WG27), 31 seeds each but WG0. Verdict strings row 26c's with head "ROW 26d"
("ROW 26d GAMMA_R <v>: ACCURACY DROP PER ELEMENT OF OVERLOAD ...", "ROW 26d GAMMA_R DROP (against Halford et al. 2005
1.4-2.7 logits): ...").
  PRIOR, STRUCTURAL: world.school_day calls attempt with no assist, so load (R188_RED_C x known steps x assist) is
  0 on every world attempt and the gain multiplier is unchanged (assist is false); the world readout is expected
  bit-identical to row 26c's at every level and seed. Beside, deciding nothing: "REACHES THE WORLD READOUT: NO
  (digests equal to row 26c's at <n>/<n> jobs)" or "... YES (<n> of <n> differ)".

READ 2 (the discovery gap). Can change it? Only through the world jobs' trajectories, and by the prior above
it cannot (no world attempt is assisted). It is not a registered read here: its readout is computed from the same world
jobs at no cost and printed beside with row 26c's rule and head "ROW 26d PK0", deciding nothing, with its floors FP2-FP4;
whether it equals row 26c's reading follows from the "reaches the world" line.

FLOOR (centres written before any run). A failure of an advice check (FG*) withholds A1 and the against-26c reading; of a
world check (FW*) withholds A2; of a gap check (FP*) withholds Read 2's beside line. A failure is fixed only by a dated
amendment committed before the read it affects, and the registered verdict is reported beside the amended one.
  FG0 REPRODUCTION ON ROW 26c'S BASE AT GAMMA_R .5: spec R26C on "g26d-e19" equals row 26c's kept "g26c-e19" REL records
      by digest and comps E1-E9 on all 31 seeds; on "g26d-e10" equals row 26c's kept "g26c-e10" REL records by digest and
      comp E10 on all 31; world spec WR26C (R26C, GAMMA_R .5) on "g26d-world" equals row 26c's kept "g26c-world" WREL
      records by digest and by the readout's accuracy and gap statistics (JSON text, sort_keys; peak memory left out) on all
      31. Every R26C record took keys at the world defaults, every other REL key at REL's value, GAMMA_R .5.
      Centre: identical.
  FG0b THE JOBS RAN ON THE CURRENT REL: release_base.REL carries R188_RED 2, R188_KNOWN 1, R188_TAU 0.25, R188_RED_C 4.0
      (the values committed); every REL, G14, G20, G27 and INF advice record's rel_took (at every design-world
      install) and every W* world record's took carries those four values. Centre: all.
  FG1 BASE AND TOOK (row 26c's): every advice record on the current base has rel_took = REL, base_kind "rel", and the
      GAMMA_R recorded at every design-world install is the spec's (.5 for REL and INF; 1.4, 2.0, 2.7).
  FG2 PLANTS on REL's own "g26d-e19" records (31 seeds), row 26c's: each SETTLED ARM or REFERENCE AHEAD comparison negated
      reads the opposite class tagged [RECOMMENDATION CHANGES]; +-.10 SD on E6 and E9 where NO MATERIAL DIFFERENCE read ARM
      AHEAD and REFERENCE AHEAD; E7's g minus .30 reads REFERENCE AHEAD and its negation ARM AHEAD; the verdict code names
      a planted E6 +.10 among the advice changes (where REL's E6 is NO MATERIAL DIFFERENCE) and gives REL against itself no
      change and no move. Added here, the against-26c machinery: adv_level with row 26c's REL records against themselves
      gives no change, shift 0, reaches False at every comparison.
  FG3 INERT, FAMILY-MATCHED: INF (FACT_G_STAB 30, fact path only) on "g26d-e19", seeds 0-7: E1-E9 comps bit-identical to
      REL's. Centre exactly 0.
  FW1 THE CAPTURE IS INERT: "g26d-world-nowrap" (no wrapper) equals the captured run by digest, WREL seeds 0 and 1.
  FW2 RECONSTRUCTION: max |recomputed P - recorded P| <= 1e-12 in every world job.
  FW3 KNOWN ANSWER AND DIRECTION: on composite overloaded attempts (P = logistic(eta)) with P, P0 in [1e-6, 1 - 1e-6], the
      logit change equals +GAMMA_R x overload to 1e-6 at every level and seed, at least one such attempt a job at GAMMA_R > 0.
  FW4 PLANTED REALIZED SLOPE: on WREL seeds 0-7 the realized regression recovers b in 0, .5, 1.4, 2.7 within .05 (mean of
      8 seeds), positive for b > 0.
  FW5 INERT IN THE WORLD: at GAMMA_R 0 (WG0, seeds 0-7) the primary drop is exactly 0, both scales.
  FW6 TOOK: every W* world record ran on REL with GAMMA_R the spec's, PK0 .10, SIT_SCHED 0, and has at least one
      overloaded practice attempt.
  FP2 PLANTED GAPS (row 26c's, parent side): the synthetic logs read exactly at s 0, .2, .8, 1, shares within .03, the rule
      reads LATER DAY at .2 and SAME DAY at .8. FP3: pK before every found next attempt equals PK0. FP4: every WREL seed has
      at least one discovery event. (FP1 = FW1.)
  Reported beside, deciding nothing: whether GAMMA_R reaches each comparison (against REL); whether reaches each
  comparison at GAMMA_R .5 (R26C against REL, per-seed d).
  VERDICT: "ROW 26d: FLOOR PASS" or "ROW 26d: FLOOR FAIL: NOT READ (<checks>)" with "; A1 WITHHELD", "; A2 WITHHELD",
  "; READ 2 WITHHELD" as they apply.

PRIORS (before any run). A1: adds load on assisted attempts in designs b and c's worked arms, and GAMMA_R multiplies
it, so at higher GAMMA_R the worked-example comparisons (E6, E7) may move away from the worked arm more than on row 26c's
base, partly offsetting row 26c's movement toward it; removal of the gain halving moves the other way. E1-E3, E8,
E9 are not worked-example comparisons and may move only through shared draws. Size unknown; no advice change expected.
A2 and Read 2: bit-identical to row 26c's (the structural prior above).

COMPUTE AND PLACEMENT (section 11; local only, no rented machine):
  | job                                   | n   | measured s/job | peak memory                 | source                       | device                     | limit                 |
  | g26d-world (180 days, N 1500, capture) | 156 | 32.6           | 671 MB                      | diag/out/row26c/timing.json  | local, 4 workers, nice 10  | bash cgroup 13,674 MB |
  | g26d-world-nowrap                      | 2   | 30.2           | 190 MB                      | diag/out/row26c/timing.json  | same                       | same                  |
  | g26d-e19 (designs a, a, b, c)          | 163 | 57.9           | about 140 MB (row 403b's)   | diag/out/row26c/timing.json  | same                       | same                  |
  | g26d-e10 (design d)                    | 155 | 0.4            | about 140 MB (row 403b's)   | diag/out/row26c/timing.json  | same                       | same                  |
  Projected wall: (156 x 32.6 + 2 x 30.2 + 163 x 57.9 + 155 x 0.4) / 4 = about 61 min (x1.2: 73 min); peak 4 x 671 MB =
  2.7 GB against 13,674 MB. Local is the only measured device and fits with a wide margin; a CPU-bound numpy job gains
  nothing from a GPU. Stages: (1) world, (2) advice. Launched detached with a tracked watcher (pgrep loop, sleep 120,
  timeout 7200000, restarted at its limit until done), resumable (per-job records are the checkpoint). Per-seed records
  stay in the scratch; aggregates only in diag/out/row26d/ (report.json, report.md, timing.json).

  Seen before this commit: row 26c's committed report (its README section and out/row26c/report.json, public in the
  repository); world.py's attempt() and school_day (to write the structural prior). No job of this script has run.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row26d_gamma.py setup | go [hours] | report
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
import row403b_open_cells as R403B  # noqa: E402
import row26b_constant_reads as R26B  # noqa: E402
import row26c_gamma_pk_reads as R26C  # noqa: E402  (row 26c's readouts and reading code, reused)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row26d" / "lab"
KEEP = _paths.scratch_root() / "row26d" / "records"
OUT = HERE / "out" / "row26d"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31 and SEEDS == R26C.SEEDS
S8 = SEEDS[:8]
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
ADV = R26C.ADV
DAYS = R26C.DAYS
BASE_D0011 = {"R188_RED": 2, "R188_KNOWN": 1, "R188_TAU": 0.25, "R188_RED_C": 4.0}  # as committed them
R26C_SET = {"R188_RED": 0, "R188_KNOWN": 0, "R188_TAU": 0.0, "R188_RED_C": 0.0}  # world.py's defaults: row 26c's base
E19 = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e19"}, name="g26d-e19")
E10R = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e10", "e10": True}, name="g26d-e10")
WORLD = Readout.custom("row26d_gamma:world_readout", {"days": DAYS}, name="g26d-world")
NOWRAP = Readout.custom("row26d_gamma:world_readout", {"days": DAYS, "nowrap": True}, name="g26d-world-nowrap")
GLV = R26C.GLV
WLV = R26C.WLV
LEV = {"REL": 0.5, **GLV}


# ------------------------------------------------------------------------------------------------ job side
def world_readout(root, spec, seed, params):
    """Row 26c's world_readout with the base check a parameter of the spec: the current REL (assert_module) or row 26c's
    base (keys at world defaults, every other REL key at REL's value)."""
    import resource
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
    if R403B.base_kind(sets) == "rel":
        RB.assert_module(W)
    else:
        want = {**REL, **R26C_SET}
        bad = {k: getattr(W, k) for k, v in want.items() if getattr(W, k) != v}
        assert not bad, ("neither the release base nor row 26c's base", bad)
    assert W.N_LEARNERS == 1500 and W.SIT_SCHED == 0 and W.RESP_PERSIST == 0 and W.COMPOSITE_CR == 1
    days = int(params["days"])
    w = W.build(seed)
    cap = None if params.get("nowrap") else R26C._Capture(W, w)
    try:
        for _ in range(days):
            W.school_day(w)
    finally:
        if cap is not None:
            cap.uninstall()
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned, "disc": w.disc, "pK": w.pK,
             "correct": np.concatenate(w.log["correct"])}
    stats = {"took": {**{k: getattr(W, k) for k in REL}, "GAMMA_R": float(W.GAMMA_R), "PK0": float(W.PK0),
                      "SIT_SCHED": int(W.SIT_SCHED)}, "days": days}
    if cap is not None:
        stats["acc"], stats["gap"] = cap.results(seed)
        stats["calls"] = cap.calls
    stats["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def specs() -> dict:
    on = R403B.on_base_spec
    sp = {"REL": on({}), "INF": on({"set": {"FACT_G_STAB": 30.0}}),
          "R26C": {"set": {**REL, **R26C_SET}, "harness": dict(HARNESS)},
          "WR26C": {"set": {**REL, **R26C_SET, "GAMMA_R": 0.5}}}
    for x, v in GLV.items():
        sp[x] = on({"set": {"GAMMA_R": v}})
    for x, v in WLV.items():
        sp[x] = {"set": {**REL, "GAMMA_R": v}}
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


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        [j(WORLD, x, s) for x in ("WREL", "WG14", "WG20", "WG27", "WR26C") for s in SEEDS] + [j(WORLD, "WG0", s) for s in S8]
        + [j(NOWRAP, "WREL", s) for s in (0, 1)],
        [j(E19, x, s) for x in ["REL", "R26C"] + list(GLV) for s in SEEDS] + [j(E19, "INF", s) for s in S8]
        + [j(E10R, x, s) for x in ["REL", "R26C"] + list(GLV) for s in SEEDS],
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not R26C._run(L, jobs, deadline):
            return print("chunk ended; run go again", flush=True)
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    print("all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ reading
def _load(L, ro, spec, seeds):
    return R26C._load(L, ro, spec, seeds)


def _kept26c(ro, spec, s):
    return R26C._kept(R26C.KEEP, ro, spec, s)


def _js(x):
    return json.dumps(x, sort_keys=True, default=str)


def _d(s):
    return s.replace("ROW 26c", "ROW 26d")


def _short(lb):
    return lb.replace("SETTLED FOR ADVICE: ", "").replace("OPEN: SIGN CLEAR, SIZE NOT SETTLED", "open, sign clear")


def report():
    import numpy as np
    agg = R26B.agg
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; report-only readings on the release base",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "R26C_base_keys": R26C_SET,
           "seeds": SEEDS}
    # ---------------- advice and world records
    adv = {x: _load(L, E19, x, SEEDS) for x in ["REL", "R26C"] + list(GLV)}
    e10 = {x: _load(L, E10R, x, SEEDS) for x in ["REL", "R26C"] + list(GLV)}
    inf = _load(L, E19, "INF", S8)
    world = {x: _load(L, WORLD, x, SEEDS if x != "WG0" else S8) for x in WLV}
    wold = _load(L, WORLD, "WR26C", SEEDS)
    rel, rel_by = adv["REL"], {r["seed"]: r for r in adv["REL"]}
    old_by = {r["seed"]: r for r in adv["R26C"]}
    k26 = {x: [_kept26c("g26c-e19", x, s) for s in SEEDS] for x in ["REL"] + list(GLV)}
    # ---------------- FG0
    e19c = [f"E{i}" for i in (1, 2, 3, 6, 7, 8, 9)]
    acc_gap = lambda r: _js({"acc": r["stats"].get("acc"), "gap": r["stats"].get("gap")})  # noqa: E731
    FG0 = {"e19_vs_26c": {s: old_by[s]["digest"] == _kept26c("g26c-e19", "REL", s)["digest"]
                          and all(old_by[s]["stats"]["comp"][c] == _kept26c("g26c-e19", "REL", s)["stats"]["comp"][c] for c in e19c)
                          for s in SEEDS},
           "e10_vs_26c": {r["seed"]: r["digest"] == _kept26c("g26c-e10", "REL", r["seed"])["digest"]
                          and r["stats"]["comp"]["E10"] == _kept26c("g26c-e10", "REL", r["seed"])["stats"]["comp"]["E10"]
                          for r in e10["R26C"]},
           "world_vs_26c": {r["seed"]: r["digest"] == _kept26c("g26c-world", "WREL", r["seed"])["digest"]
                            and acc_gap(r) == acc_gap(_kept26c("g26c-world", "WREL", r["seed"])) for r in wold}}
    took_old = []
    want_old = {**REL, **R26C_SET}
    for r in adv["R26C"] + e10["R26C"]:
        if r["stats"]["gamma_took"] != [0.5] or any(t[k] != want_old[k] for t in r["stats"]["rel_took"] for k in REL):
            took_old.append(f"advice seed {r['seed']}")
    for r in wold:
        t = r["stats"]["took"]
        if t["GAMMA_R"] != 0.5 or any(t[k] != want_old[k] for k in REL):
            took_old.append(f"world seed {r['seed']}")
    FG0["took_bad"] = took_old
    FG0["pass"] = all(all(v.values()) for k, v in FG0.items() if k != "took_bad") and not took_old
    FG0["D0011_reaches_at_05_beside"] = {c: any(old_by[s]["stats"]["comp"][c]["d"] != rel_by[s]["stats"]["comp"][c]["d"]
                                                for s in SEEDS) for c in ADV}
    # ---------------- FG0b
    b_bad = [] if all(REL.get(k) == v for k, v in BASE_D0011.items()) else [f"release_base.REL: {({k: REL.get(k) for k in BASE_D0011})}"]
    for x in ["REL", "INF"] + list(GLV):
        for r in (adv.get(x) or inf) + (e10.get(x) or []):
            if any(t.get(k) != v for t in r["stats"]["rel_took"] for k, v in BASE_D0011.items()):
                b_bad.append(f"{x} seed {r['seed']}")
    for x, recs in world.items():
        for r in recs:
            if any(r["stats"]["took"].get(k) != v for k, v in BASE_D0011.items()):
                b_bad.append(f"{x} seed {r['seed']}")
    FG0b = {"bad": b_bad, "pass": not b_bad}
    # ---------------- FG1
    bad = []
    want_g = {"REL": 0.5, "INF": 0.5, **GLV}
    for x, recs in [(x, adv[x]) for x in ["REL"] + list(GLV)] + [(f"{x} e10", e10[x]) for x in ["REL"] + list(GLV)] + [("INF", inf)]:
        xs = x.split()[0]
        for r in recs:
            if r["stats"]["base_kind"] != "rel":
                bad.append(f"{x} seed {r['seed']}: base_kind {r['stats']['base_kind']}")
            for t in r["stats"]["rel_took"]:
                if any(t[kk] != vv for kk, vv in REL.items()):
                    bad.append(f"{x} seed {r['seed']}: took {t}")
            if r["stats"]["gamma_took"] != [want_g[xs]]:
                bad.append(f"{x} seed {r['seed']}: GAMMA_R {r['stats']['gamma_took']}")
    FG1 = {"bad": bad, "pass": not bad}
    # ---------------- FG2 (row 26c's plants, on this row's REL records)
    fl2 = {}
    for c in ADV:
        b = R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in R26C._comp(rel, c, "g")], [-x for x in R26C._comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 26d:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in R26C._comp(rel, c, "g")], R26C._comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    g7 = np.array(R26C._comp(rel, "E7", "g")) - 0.30
    p1 = R108.summarise(g7, R26C._comp(rel, "E7", "d"))["primary"]["label"]
    p2 = R108.summarise(-g7, [-x for x in R26C._comp(rel, "E7", "d")])["primary"]["label"]
    fl2["E7 -.30 and negated"] = {"label": [p1, p2], "pass": p1 == "SETTLED FOR ADVICE: REFERENCE AHEAD"
                                  and p2 == "SETTLED FOR ADVICE: ARM AHEAD"}
    import copy as _copy
    plant = _copy.deepcopy(rel)
    for r in plant:
        r["stats"]["comp"]["E6"]["g"] += 0.10
    pl = R26C.adv_level("PLANT", "PLANT", plant, rel, ADV)
    sm = R26C.adv_level("SAME", "SAME", rel, rel, ADV)
    e6_nmd = R108.summarise(R26C._comp(rel, "E6", "g"), R26C._comp(rel, "E6", "d"))["primary"]["label"].endswith("NO MATERIAL DIFFERENCE")
    fl2["verdict machinery"] = {"plant_changes": [c for c, v in pl["comparisons"].items() if v["advice_change"]],
                                "same_changes": [c for c, v in sm["comparisons"].items() if v["advice_change"]],
                                "pass": ((not e6_nmd) or pl["comparisons"]["E6"]["advice_change"])
                                and not any(v["advice_change"] or v["shift"] != 0 for v in sm["comparisons"].values())}
    s26 = R26C.adv_level("SAME26c", "SAME26c", k26["REL"], k26["REL"], ADV)
    fl2["against-26c machinery"] = {"pass": not any(v["advice_change"] or v["shift"] != 0 or v["reaches"]
                                                    or " CHANGED (" in v["line"] for v in s26["comparisons"].values())}
    FG2 = {"plants": fl2, "pass": all(v["pass"] for v in fl2.values())}
    FG3 = {r["seed"]: all(r["stats"]["comp"][c] == rel_by[r["seed"]]["stats"]["comp"][c] for c in ADV) for r in inf}
    FG3 = {"seeds": FG3, "pass": all(FG3.values())}
    # ---------------- world floor (row 26c's)
    wby = {r["seed"]: r for r in world["WREL"]}
    nw = _load(L, NOWRAP, "WREL", [0, 1])
    FW1 = {r["seed"]: r["digest"] == wby[r["seed"]]["digest"] for r in nw}
    FW1 = {"seeds": FW1, "pass": all(FW1.values())}
    allw = [r for recs in world.values() for r in recs]
    FW2 = {"max_recon": max(r["stats"]["acc"]["max_recon"] for r in allw)}
    FW2["pass"] = FW2["max_recon"] <= 1e-12
    FW3 = {"min_n": min(r["stats"]["acc"]["ka_n"] for r in allw if r["stats"]["took"]["GAMMA_R"] > 0),
           "max_dev": max(r["stats"]["acc"]["ka_max_dev"] for r in allw)}
    FW3["pass"] = FW3["min_n"] > 0 and FW3["max_dev"] <= 1e-6
    fw4 = {}
    for bb in R26C.B_PLANTS:
        m = float(np.mean([r["stats"]["acc"]["realized_plants"][f"{bb:.2f}"] for r in world["WREL"] if r["seed"] in S8]))
        fw4[f"{bb:.2f}"] = {"mean_drop": m, "pass": abs(m - bb) <= 0.05 and (bb == 0 or m > 0)}
    FW4 = {"plants": fw4, "pass": all(v["pass"] for v in fw4.values())}
    g0 = [r["stats"]["acc"]["all"] for r in world["WG0"]]
    FW5 = {"max_abs_raw": max(a.get("max_abs_raw", 0.0) for a in g0), "max_abs_prod": max(a.get("max_abs_prod", 0.0) for a in g0)}
    FW5["pass"] = FW5["max_abs_raw"] == 0 and FW5["max_abs_prod"] == 0
    took_bad = []
    for x, recs in world.items():
        for r in recs:
            t = r["stats"]["took"]
            if any(t[kk] != vv for kk, vv in REL.items()) or t["GAMMA_R"] != WLV[x] or t["PK0"] != 0.10 or t["SIT_SCHED"] != 0:
                took_bad.append(f"{x} seed {r['seed']}: {t}")
            if r["stats"]["acc"]["all"]["n"] == 0:
                took_bad.append(f"{x} seed {r['seed']}: no overloaded attempt")
    FW6 = {"bad": took_bad, "pass": not took_bad}
    # ---------------- gap floor (row 26c's)
    fp2 = {}
    for s in R26C.S_PLANTS:
        inp, truth = R26C.plant_gaps(s, 0)
        gr = R26C.gap_readout(*inp, 0.10, DAYS)
        pe = gr["_per_event"]
        tr = np.array([t[0] for t in truth]), np.array([t[1] for t in truth]), np.array([t[2] for t in truth])
        exact = (np.array_equal(pe["same"], tr[0]) and np.array_equal(pe["gap"], tr[1]) and np.array_equal(pe["cens"], tr[2]))
        fp2[f"{s:.1f}"] = {"share": gr["same_day_share"], "exact": bool(exact),
                           "pass": bool(exact) and abs(gr["same_day_share"] - s) <= 0.03 and gr["pk_at_next_is_pk0"]}
    for s, want in ((0.2, "LATER DAY"), (0.8, "SAME DAY")):
        sh = [R26C.gap_readout(*R26C.plant_gaps(s, k)[0], 0.10, DAYS)["same_day_share"] for k in range(31)]
        fp2[f"rule at {s:.1f}"] = {"line": _d(R26C.pk_rule(agg(sh))), "pass": want in R26C.pk_rule(agg(sh))}
    FP2 = {"plants": fp2, "pass": all(v["pass"] for v in fp2.values())}
    FP3 = {"bad": [f"{x} seed {r['seed']}" for x, recs in world.items() for r in recs if not r["stats"]["gap"]["pk_at_next_is_pk0"]]}
    FP3["pass"] = not FP3["bad"]
    FP4 = {"events_min": min(r["stats"]["gap"]["n_events"] for r in world["WREL"])}
    FP4["pass"] = FP4["events_min"] > 0
    checks = {"FG0": FG0["pass"], "FG0b": FG0b["pass"], "FG1": FG1["pass"], "FG2": FG2["pass"], "FG3": FG3["pass"],
              "FW1": FW1["pass"], "FW2": FW2["pass"], "FW3": FW3["pass"], "FW4": FW4["pass"], "FW5": FW5["pass"],
              "FW6": FW6["pass"], "FP2": FP2["pass"], "FP3": FP3["pass"], "FP4": FP4["pass"]}
    out["floor"] = {"FG0": FG0, "FG0b": FG0b, "FG1": FG1, "FG2": FG2, "FG3": FG3, "FW1_FP1": FW1, "FW2": FW2, "FW3": FW3,
                    "FW4": FW4, "FW5": FW5, "FW6": FW6, "FP2": FP2, "FP3": FP3, "FP4": FP4, "checks": checks}
    failed = [c for c, v in checks.items() if not v]
    a1_ok = not any(c.startswith("FG") for c in failed)
    a2_ok = not any(c.startswith("FW") for c in failed)
    r2_ok = not any(c.startswith("FP") for c in failed) and "FW1" not in failed
    out["verdict"] = ("ROW 26d: FLOOR PASS" if not failed else f"ROW 26d: FLOOR FAIL: NOT READ ({', '.join(failed)})"
                      + ("; A1 WITHHELD" if not a1_ok else "") + ("; A2 WITHHELD" if not a2_ok else "")
                      + ("; READ 2 WITHHELD" if not r2_ok else ""))
    # ---------------- world reach (beside)
    same = [r["digest"] == _kept26c("g26c-world", x, r["seed"])["digest"] for x, recs in world.items() for r in recs]
    out["D0011_reaches_world"] = (f"REACHES THE WORLD READOUT: NO (digests equal to row 26c's at {sum(same)}/{len(same)} jobs)"
                                  if all(same) else
                                  f"REACHES THE WORLD READOUT: YES ({len(same) - sum(same)} of {len(same)} differ)")
    # ---------------- A1
    if a1_ok:
        a1 = {x: R26C.adv_level(x, GLV[x], adv[x], rel, ADV) for x in GLV}
        for x in a1:
            a1[x]["lines"] = [_d(s) for s in a1[x]["lines"]]
            a1[x]["verdict"] = _d(a1[x]["verdict"])
            for c in a1[x]["comparisons"].values():
                c["line"] = _d(c["line"])
        out["A1"] = a1
        out["A1_lines"] = [a1[x]["verdict"] for x in GLV]
        chg = {c: [str(GLV[x]) for x in GLV if a1[x]["comparisons"][c]["advice_change"]] for c in ADV}
        out["A1_advice_line"] = ("ROW 26d ADVICE: NO ADVICE LABEL CHANGES" if not any(chg.values()) else
                                 "ROW 26d ADVICE: " + "; ".join(f"{c} CHANGES AT GAMMA_R {', '.join(v)}" for c, v in chg.items() if v))
        base = {c: R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d")) for c in ADV}
        out["A1_base_REL"] = {c: {"g": base[c]["g"], "se": base[c]["se_g"], "I3": base[c]["primary"]["I3"],
                                  "label": base[c]["primary"]["label"]} for c in ADV}
        e10l = {}
        for x in GLV:
            blk = R26C.adv_level(x, GLV[x], e10[x], e10["REL"], ["E10"])["comparisons"]["E10"]
            e10l[x] = {**blk, "line": (f"ROW 26d GAMMA_R {GLV[x]} E10 (HELD OUT OF THE ADVICE): {blk['label']} "
                                       f"(g {blk['g']:+.4f}, shift {blk['shift']:+.4f})")}
        out["E10_beside"] = e10l
        b10 = R108.summarise(R26C._comp(e10["REL"], "E10", "g"), R26C._comp(e10["REL"], "E10", "d"))
        out["E10_REL"] = {"g": b10["g"], "label": b10["primary"]["label"]}
        # against row 26c, level by level
        ag, ag_adv = {}, {}
        for x, v in LEV.items():
            blk = R26C.adv_level(x, v, adv[x], k26[x], ADV)
            ch = [f"{c} ({_short(cc['base_label'])} -> {_short(cc['label'])}){' ADVICE CHANGE' if cc['advice_change'] else ''}"
                  for c, cc in blk["comparisons"].items() if cc["label"] != cc["base_label"]]
            for c, cc in blk["comparisons"].items():
                if cc["advice_change"]:
                    ag_adv.setdefault(c, []).append(str(v))
            ag[x] = {"comparisons": {c: {k: cc[k] for k in ("g", "base_g", "label", "base_label", "shift", "se_shift",
                                                             "reaches", "advice_change")} for c, cc in blk["comparisons"].items()},
                     "moves_3se": [f"{c} {cc['shift']:+.3f}" for c, cc in blk["comparisons"].items()
                                   if cc["se_shift"] > 0 and abs(cc["shift"]) >= R108.K * cc["se_shift"]],
                     "line": (f"ROW 26d AGAINST ROW 26c AT GAMMA_R {v}: " + ("NO LABEL CHANGES ON E1-E9" if not ch else ", ".join(ch)))}
        out["against_26c"] = ag
        out["against_26c_line"] = ("ROW 26d AGAINST ROW 26c: NO ADVICE LABEL CHANGES" if not ag_adv else
                                   "ROW 26d AGAINST ROW 26c: ADVICE LABEL CHANGES AT "
                                   + "; ".join(f"{c} (GAMMA_R {', '.join(v)})" for c, v in ag_adv.items()))
        e7, e7o = out["A1_base_REL"]["E7"], ag["REL"]["comparisons"]["E7"]["base_label"]
        out["E7_line"] = (f"ROW 26d E7 ON THE CURRENT REL AT GAMMA_R .5: {e7['label']} (g {e7['g']:+.3f} [I3 {e7['I3'][0]:+.3f}, "
                          f"{e7['I3'][1]:+.3f}]); ROW 26c'S BASE: {e7o}; DISCLOSES: OPEN, SIGN CLEAR")
    # ---------------- A2 (row 26c's reading)
    if a2_ok:
        a2 = {}
        for x in ("WREL", "WG14", "WG20", "WG27"):
            recs = world[x]
            ar = agg([r["stats"]["acc"]["all"]["raw"] for r in recs])
            ap = agg([r["stats"]["acc"]["all"]["prod"] for r in recs])
            pr, orr = R26C.place(ar["mean"], ar["I3"])
            pp, op = R26C.place(ap["mean"], ap["I3"])
            v = WLV[x]
            beside = {}
            for part in ("all", "composite", "short"):
                for f in ("raw", "prod", "raw_weighted", "prod_weighted", "mean_overload"):
                    vals = [r["stats"]["acc"][part].get(f) for r in recs]
                    if all(q is not None for q in vals):
                        beside[f"{part}.{f}"] = float(np.mean(vals))
            beside["share_overloaded"] = float(np.mean([r["stats"]["acc"]["share_overloaded"] for r in recs]))
            beside["realized_drop"] = agg([r["stats"]["acc"]["realized"]["drop"] for r in recs])
            a2[x] = {"gamma_r": v, "raw": ar, "prod": ap, "place_raw": pr, "place_prod": pp, "beside": beside,
                     "line": (f"ROW 26d GAMMA_R {v}: ACCURACY DROP PER ELEMENT OF OVERLOAD {ar['mean']:.3f} LOGITS OBSERVED "
                              f"[I3 {ar['I3'][0]:.3f}, {ar['I3'][1]:.3f}], {ap['mean']:.3f} ON PRODUCTION [I3 {ap['I3'][0]:.3f}, "
                              f"{ap['I3'][1]:.3f}]: OBSERVED {pr} HALFORD'S 1.4-2.7 {orr}; PRODUCTION {pp} HALFORD'S 1.4-2.7 {op}")}
        out["A2"] = a2

        def grp(key):
            g = {k: [str(a2[x]["gamma_r"]) for x in a2 if a2[x][key] == k] for k in ("INSIDE", "BELOW", "ABOVE")}
            return "; ".join(f"{k} AT {', '.join(v)}" for k, v in g.items() if v)
        out["A2_summary"] = (f"ROW 26d GAMMA_R DROP (against Halford et al. 2005 1.4-2.7 logits): OBSERVED {grp('place_raw')}; "
                             f"PRODUCTION {grp('place_prod')}")
    # ---------------- Read 2, beside
    if r2_ok:
        r2 = {}
        for x in ("WREL", "WG14", "WG20", "WG27"):
            a = agg([r["stats"]["gap"]["same_day_share"] for r in world[x]])
            r2[x] = {"same_day": a, "line": _d(R26C.pk_rule(a)) if x == "WREL" else f"beside, GAMMA_R {WLV[x]}: same-day share {a['mean']:.3f}"}
        out["R2_beside"] = r2
        out["R2_line"] = r2["WREL"]["line"]
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    md = ["# Row 26d: GAMMA_R on the base (row 26c's Read 1 re-read)", "", f"commit {out['commit']}", "",
          out["verdict"], "", "Floor: " + json.dumps(out["floor"]["checks"]), "", out["D0011_reaches_world"], ""]
    if "A1" in out:
        md += out["A1_lines"] + ["", out["A1_advice_line"], ""]
        md += ["| GAMMA_R | " + " | ".join(ADV) + " | E10 (held out) |", "|---|" + "---|" * (len(ADV) + 1)]
        md.append("| 0.5 (REL) | " + " | ".join(f"{out['A1_base_REL'][c]['g']:+.3f} {_short(out['A1_base_REL'][c]['label'])}"
                                               for c in ADV) + f" | {out['E10_REL']['g']:+.4f} |")
        for x in GLV:
            cs = out["A1"][x]["comparisons"]
            md.append(f"| {GLV[x]} | " + " | ".join(f"{cs[c]['g']:+.3f} ({cs[c]['shift']:+.3f}) {_short(cs[c]['label'])}"
                                                     for c in ADV) + f" | {out['E10_beside'][x]['g']:+.4f} |")
        md += [""] + [out["E10_beside"][x]["line"] for x in GLV] + [""]
        md += [out["against_26c"][x]["line"] + (f"; MOVES AT 3 SE: {', '.join(out['against_26c'][x]['moves_3se'])}"
                                                if out["against_26c"][x]["moves_3se"] else "") for x in LEV]
        md += [out["against_26c_line"], "", out["E7_line"], ""]
    if "A2" in out:
        md += [v["line"] for v in out["A2"].values()] + [out["A2_summary"], ""]
    if "R2_beside" in out:
        md += ["Read 2, beside: " + out["R2_line"]] + [v["line"] for x, v in out["R2_beside"].items() if x != "WREL"] + [""]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report}[sys.argv[1]]()
