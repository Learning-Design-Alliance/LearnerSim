"""
work queue row 403, first part (David, 21 Nov 2026): rows 108, 109 and 115 were read with QUIT_CURVE 0 and without
the fact switches. The release base has since gained FACT_FIX 1, FACT_FIX_GROWTH 1 and QUIT_CURVE 2.
This row rechecks whether their verdicts hold on the CURRENT release base. DEVELOPMENT EVIDENCE ON SPENT SEEDS:
a reading, not a fit, a registration or a flight. No pinned file is edited (world.py, patterns.py, the simulator
statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py); no corpus is opened;
ASSISTments 2012 and sealed data are not touched (spent seeds only, asserted by clone_lab in every job). This docstring
is the pre-registration; the file is committed alone, before any run of it (no smoke run was made). Out of scope: the
31-seed rerun of row 109's and row 115's E6/E7/E9 open ends (row 403's second part, after the freeze:).

THE BASE: release_base.py, imported, never retyped. Every on-base spec is {"set": {**release_base.REL, <variant>},
"harness": {**release_base.HARNESS, <variant>}}; setup() calls release_base.assert_settings on every on-base spec's set,
and every job calls release_base.assert_module(world) each time the readout installs a design world (wrapping
quit_curve._set_world, the one place row 108's readout sets world constants) and records the REL keys' values it found
(stats.rel_took). One spec is deliberately off the base, OLD = row 109's REL (release_base.REL without FACT_FIX,
FACT_FIX_GROWTH and QUIT_CURVE, which then sit at world.py's defaults 0, 0, 0), as the reproduction control only; its
jobs record their values and are checked against row 109's settings instead. The clone: lab/clone_lab.py frozen at
HEAD, edit/ = HEAD + diag/row115_slot_tau.patch (row 115's: SLOT_TAU = .05, the literal; inert at default, row 115 FL0),
so row 115's alternatives can run. Readouts: row 115's adv_readout (row 108's eva_readout, or row 109's E10-only
e10_readout, with row 115's compile-default plumbing), imported, wrapped by this file's rb_readout ("rb-n400" full,
"rb-e10-n400" E10 only).

THE RULE (row 108's, imported from diag/row108_advice.py: summarise, classify, M .05 SD (a judgement; .02 and .10
printed beside, deciding nothing), K 3; row 109's paired end b_end, imported). g = paired difference / pooled learner SD
per seed; I3 = g-bar +- 3 SE; ARM AHEAD (I3 >= +m), NO MATERIAL DIFFERENCE (inside (-m, +m)), REFERENCE AHEAD (<= -m),
else OPEN (SIGN CLEAR or SIGN NOT SETTLED).
Each new label is compared with the OLD READING, taken from the kept reports (not rerun): row 109's REL labels
(diag/out/row109/report.json, B[c].base; 31 seeds), row 109's stage A points (report A) and B ends (report B[c].ends),
row 115's alternatives (diag/out/row115/report.json, read). Row 108's RBQ and RB labels (diag/out/row108-advice/
report.json) are printed beside, deciding nothing.

VERDICT STRINGS (fixed here). For each reading X (a comparison, a point, an end or an alternative):
  "ROW 403: <X> UNCHANGED (<old label>)" if the new label string equals the old one;
  "ROW 403: <X> CHANGED (<old label> -> <new label>)" otherwise, with one tag after it:
      [RECOMMENDATION CHANGES] both labels SETTLED in different classes;
      [NOW OPEN] old SETTLED, new OPEN;  [NOW SETTLED] old OPEN, new SETTLED;  [OPEN, OTHER KIND] both OPEN.
  Every reading prints g, SE, I3 and d (raw difference, SE) beside the label.

PART 1 (primary). E1, E2, E3, E6, E7, E9, E10 on the new REL, full readout, all 31 spent seeds; old = row 109's REL
  label (31 seeds). Also reported: found E1 moving from SETTLED, ARM AHEAD to OPEN, SIGN CLEAR under QUIT_CURVE 2
  on world defaults; whether E1 does so on the release base is the part-1 E1 line ("ROW 403: E1 CHECK: <E1's
  verdict string>").
PART 2. Row 109's part A on the new REL: E10 (E10-only readout) over G_STAB in {1.5, 2.1213, 3, 4.2426, 6, 13, 30, 65}
  x S0 in {.25, .5, .7071, 1, 1.4142, 2, 4}, seeds 0-7 per point (unpaired summarise, as row 109), the (3, 1) point = REL
  at 31 seeds. Verdicts: row 109's verdict_a strings with "ROW 109" read "ROW 403" (SCREEN box, primary; WIDENED beside),
  each point's UNCHANGED/CHANGED line against row 109's point, and THE FLIP LINE per S0: the smallest G_STAB in the grid
  whose label is SETTLED in a class other than REL's: "ROW 403 E10 FLIP AT S0 <s>: UNCHANGED (between <a> and <b>)" |
  "CHANGED (<old: between a and b | none> -> <new: between a and b | none in the grid>)". Old flip at S0 .5, .71, 1:
  between 4.24 and 6 (row 109). Beside: "ROW 403 E10 G_STAB DOES NOT REACH E10 AT S0 <s>" when E10's per-seed d is
  bit-identical at every G_STAB level to the G_STAB 3 point of that S0 (seeds 0-7).
  SECONDARY (registered, deciding nothing about row 109's verdict): the same grid with FACT_G_STAB in place of G_STAB.
  Reason, read from the code before writing this: with FACT_FIX_GROWTH 1, world.fact_update_stability reads
  FACT_G_STAB (15.0, set by row 266's fit) in place of G_STAB on the fact path, so E10's growth scale is now
  FACT_G_STAB. Levels FACT_G_STAB in {3, 6.5, 7.5, 10.607, 15, 21.213, 30, 65} (screen x0.5..x2 around 15, plus 3 = the
  old G_STAB, and 6.5 and 65 = row 19's FSRS slot, a lead, unread); same S0 levels; same strings with "E10 FACT_G_STAB".
PART 3. Row 115's one design input: E10 (E10-only readout, 31 seeds, paired end b_end against the new REL) under
  catalogue spacing.sessions EQUAL [0,3,7,10,14], SHORT [0,1,2,3,4], FEW [0,7,14], MANY [0,1,2,4,7,10,14]; per
  alternative the UNCHANGED/CHANGED line against row 115's; the knob verdict (row 115's verdict_knob, "ROW 115" read
  "ROW 403"); and "ROW 403: SHORT AND FEW STILL REVERSE E10" | "ROW 403: <alts> NO LONGER REVERSE E10" (reverse = SETTLED
  in the class opposite to REL's E10 class) | "ROW 403: <alts> NOW REVERSE E10".
PART 4 (only if cheap; rule below). Row 109 part B's 12 inputs at each end (24 ends) on E1-E10, full readout, seeds 0-7
  paired with the new REL (b_end); row 115's full-readout alternatives (SLOT_TAU lo/hi, above_factor lo/hi, order
  interleaved, hints off, prior_spread narrow, prior_attainment novice/advanced, CHOOSE_NEWEST lo/hi, CHOOSE_COMPOSITE
  lo/hi) at seeds 0-7; row 115's E10-only alternatives (mastery criterion lo/hi, max_attempts lo/hi, FACT_DIFF lo/hi) at
  31 seeds (seconds each). Each reading gets its UNCHANGED/CHANGED line against the old one (row 109's ends were read at
  8 seeds; row 115's full alternatives at 16, so a SETTLED -> OPEN there may be resolution, and the line says
  "(old at 16 seeds)"). The six inert row 115 defaults and the eight not-run ones are not rerun (no end to read).
  Part 4 rule: after parts 1-3, the projected time of part 4 (its full jobs x the measured mean seconds of this run's
  full jobs x 1.2 / 4 workers) is compared with 2 h. Within: all of part 4. Over: part 4 runs the E10-only alternatives
  and the G_STAB and S0 ends only (the memory inputs), and the report lists the rest as NOT RUN (compute).

FLOOR (nothing in parts 1-4 is read unless FL1-FL5 pass, else "ROW 403: FLOOR FAIL: NOT READ (<checks>)"; a failure
is fixed only by a dated amendment committed before the read it affects, and the registered verdict is reported beside
the amended one). Centres computed before registering:
  FL1 OLD REPRODUCES ROW 109: OLD (row 109's REL) on this clone equals row 109's kept REL records by digest and every
      E and comp, full readout seeds 0 and 1, and E10-only readout seeds 0-7 (diag/out/row109/records/evs-n400 and
      e10-n400). Centre: identical (since row 109's clone, world.py changed only by the FACT_FIX and FACT_FIX_GROWTH
      builds, both bit-identical off; the patch is inert at default). Shows any difference on the new REL is the three
      switches.
  FL2 REL REPRODUCES ITSELF: RELX (the same settings under another spec name) equals REL by digest, full readout, seeds
      0 and 1; and the E10-only readout's E10 equals the full readout's E10 (d, g, SDs) on REL, seeds 0-7.
  FL3 THE JOBS RAN ON THE NEW BASE: (a) every on-base record's stats.rel_took (each design world installed) equals
      release_base.REL (assert_settings, parent side) and OLD's equal row 109's settings with FACT_FIX, FACT_FIX_GROWTH,
      QUIT_CURVE 0; (b) the switches act: REL's E4 (massed completion; component engine, so QUIT_CURVE's, not the fact
      switches') differs from row 109's REL E4 on every one of the 31 seeds, and REL's E10 (fact engine, so the fact
      switches', not QUIT_CURVE's) differs from row 109's REL E10 d on every one of the 31 seeds.
  FL4 PLANTS ON THE NEW REL'S OWN RECORDS (row 109's Amendment 1 lesson: a plant on a real point can coincide with that
      point's own reading, so every plant is built from the base's own records).
      a  Sign flip: for every one of the seven comparisons whose new-REL label is SETTLED ARM or REFERENCE AHEAD, its 31
         seeds' g and d negated, summarised by row 108's rule, must read the opposite SETTLED class and this file's
         change_line(new-REL label, planted label) must read CHANGED [RECOMMENDATION CHANGES]; at least one comparison
         must qualify. For E10 also through the paired route (b_end with the negated records as the "end" and REL as
         the base): the planted end must read the opposite class.
      b  Direction: +.10 and -.10 SD (two margins) added to the per-seed g of the first of E9, E6 whose new-REL label is
         NO MATERIAL DIFFERENCE: +.10 must read ARM AHEAD and -.10 REFERENCE AHEAD (both CHANGED). If neither is NO
         MATERIAL DIFFERENCE, FL4b is reported "not applicable" and does not gate.
  FL5 INERT: NOTICE_0 x2 (2.0 -> 4.0; read only in attempt() and a sitting's response, neither on the fact path, under
      FACT_FIX too: fact_recall_p and fact_update_stability do not read it) on the E10-only readout, seeds 0-7: E10's
      digest equal to REL's on every seed. Centre exactly 0 by code reading.

PRIORS (before any run). Part 1: E1-E9 move with QUIT_CURVE only (component engine); and row 108's RBQ suggest
E1's g falls (row 108 RB +.066 -> RBQ +.048 on the OCC_SD-off base; REL had +.255 with OCC_SD on), labels of E2, E3,
E6, E7, E9 likely hold; E10 moves with the fact switches only, size unknown. Part 2: with FACT_FIX_GROWTH 1 G_STAB no
longer reaches the fact path, so G_STAB likely DOES NOT REACH E10 at all and the old flip at G_STAB 4.24-6 disappears;
S0 still enters (a first success on an unstudied fact), and FACT_G_STAB plays G_STAB's former role. Part 3: unknown;
the fact switches change how much a retrieval adds, so SHORT and FEW may or may not still reverse E10.

COMPUTE AND PLACEMENT (section 11; local only). Measured on row 115's kept records
(same readouts, same tree but for the fact build): full readout median 69.9 s a job, max 76.7 s, E10-only 0.4 s (plus
interpreter start, about 2-3 s); peak about .4 GB a worker; no cgroup memory limit set here (memory.max unlimited), 4
CPUs. 4 workers, nice 10, one BLAS thread each. Jobs, parts 1-3 and floor: full 31 (REL) + 2 (RELX) + 2 (OLD) = 35,
about 35 x 75 x 1.2 / 4 = 13 min; E10-only 8 (OLD) + 31 (REL) + 8 (N0X2) + 2 x 55 x 8 (grids) + 4 x 31 (spacing) = 1051,
about 1051 x 3 / 4 = 13 min. Part 4: full 24 x 8 + 13 x 8 = 296, about 296 x 75 x 1.2 / 4 = 111 min; E10-only 6 x 31.
Stages in order: (1) floor and part 1, (2) parts 2 and 3, (3) part 4 by its rule. Launched detached (setsid) with a
tracked watcher beside it (CLAUDE.md), resumable (a finished record is never re-run; checkpoint = the per-job record
files). Scratch under shared.paths.scratch_root() (LDA_SCRATCH_DIR = a working copy's row403/), deleted at the
end; records kept in diag/out/row403/records/.

ADDENDUM 1 (21 Nov 2026, Denver, 22:13; committed before any run of it). The release base moved while the first run
  was in flight: (David, 21 Nov) added FACT_FIX_SHOWN 1 to release_base.REL (row 266 part 5: a failure shown the
  answer starts from S, not S x FAIL_FRAC; a success on a new fact is a first study then that success). It changes the
  fact engine only (world.fact_update_stability), so it can move E10 and the E10-only readings, not E1-E9 (component
  engine). The first run (records out/row403/records, report out/row403/report.json, results) was read on the
  base as of an earlier commit (REL without FACT_FIX_SHOWN) and stands as that reading; nothing in its rule, strings or floor
  changes. This addendum reruns on the current REL (ROW403_RUN=a1, the default now; ROW403_RUN=run1 re-reports the first
  run against its own base, release_base.REL less the keys added since, ADDED_AFTER_RUN1):
    full readout: REL all 31 seeds (part 1), RELX, OLD and R1 seeds 0-1; E10-only: REL 31, OLD and R1 seeds 0-7, N0X2
    seeds 0-7, both grids (part 2), the spacing alternatives (part 3) and row 115's six E10-only alternatives (part 4's
    E10 half), 31 seeds. R1 = the current REL with FACT_FIX_SHOWN 0 (the first run's base; off the base, a control).
    Part 4's full-readout ends are NOT rerun: they read component comparisons, which FACT_FIX_SHOWN does not reach; the
    claim is checked, not assumed, by A1-E (below).
  Same rule, strings and floor (FL1-FL5), with, in this run:
    FL1b  R1 reproduces the first run's kept REL records by digest (full seeds 0-1, E10-only seeds 0-7): so the only
          difference between the runs is FACT_FIX_SHOWN.
    A1-E  reported, not gating: E1, E2, E3, E6, E7, E9 per-seed comp on the current REL equal the first run's on all 31
          seeds ("ROW 403 A1: E1-E9 BIT-IDENTICAL TO THE FIRST RUN" or "... DIFFER AT <c>"); if they differ, part 4's
          full-readout readings are reported as on the first run's base only.
  Each reading gets its registered line against the old rows (as before) and, beside it, the same line against the first
  run with "ROW 403 A1 vs run 1:" in place of "ROW 403:". Records in out/row403/a1/records, report out/row403/a1/report.json.

    LDA_SCRATCH_DIR=<scratch>/row403 python3 diag/row403_rebase_recheck.py setup
    LDA_SCRATCH_DIR=<scratch>/row403 python3 diag/row403_rebase_recheck.py go [hours]
    LDA_SCRATCH_DIR=<scratch>/row403 python3 diag/row403_rebase_recheck.py report
"""
from __future__ import annotations

import copy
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
import row108_advice as R108  # noqa: E402  (row 108's rule and readout)
import row109_dropped_inputs as R109  # noqa: E402  (row 109's grid, paired end, E10-only readout)
import row115_eval_defaults as R115  # noqa: E402  (row 115's alternatives and plumbing)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

RUN = os.environ.get("ROW403_RUN", "a1")
assert RUN in ("run1", "a1"), RUN
SCR = _paths.scratch_root() / ("lab" if RUN == "run1" else "lab-a1")
OUT_RUN1 = HERE / "out" / "row403"
OUT = OUT_RUN1 if RUN == "run1" else OUT_RUN1 / "a1"
KEEP = OUT / "records"
R109_KEEP = HERE / "out" / "row109" / "records"
R109_REPORT = HERE / "out" / "row109" / "report.json"
R115_REPORT = HERE / "out" / "row115" / "report.json"
R108_REPORT = HERE / "out" / "row108-advice" / "report.json"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
S8 = SEEDS[:8]
COMPS = list(R109.B_COMPS)  # E1, E2, E3, E6, E7, E9, E10
ADDED_AFTER_RUN1 = ("FACT_FIX_SHOWN",)  # the base keys added after the first run's registration
REL = dict(RB.REL) if RUN == "a1" else {k: v for k, v in RB.REL.items() if k not in ADDED_AFTER_RUN1}
HARNESS = dict(RB.HARNESS)
SWITCHES = tuple(k for k in ("FACT_FIX", "FACT_FIX_GROWTH", "QUIT_CURVE", "FACT_FIX_SHOWN") if k in REL)
OLD_SET = {k: v for k, v in REL.items() if k not in SWITCHES}
assert OLD_SET == R109.REL_SET, (OLD_SET, R109.REL_SET)  # row 109's base is REL without the three switches
G_STAB_LV, S0_LV = list(R109.G_STAB_LV), list(R109.S0_LV)
FG_LV = [3.0, 6.5, 7.5, 15 / math.sqrt(2), 15.0, 15 * math.sqrt(2), 30.0, 65.0]
FG_C2 = 15.0
SCREEN_FG = lambda f, s: 7.5 - 1e-9 <= f <= 30 + 1e-9 and 0.5 - 1e-9 <= s <= 2 + 1e-9  # noqa: E731
SPACING = ["EQUAL", "SHORT", "FEW", "MANY"]
FULL = Readout.custom("row403_rebase_recheck:rb_readout", {}, name="rb-n400")
E10R = Readout.custom("row403_rebase_recheck:rb_readout", {"e10": True}, name="rb-e10-n400")
R115_FULL_KNOBS = [(k, a) for k, (_, ro, alts) in R115.KNOBS.items() if ro == "full" for a in alts]
R115_E10_KNOBS = [(k, a) for k, (_, ro, alts) in R115.KNOBS.items() if ro == "e10" and k != "spacing.sessions"
                  for a in alts]
PART4_BUDGET_S = 2 * 3600
NOT_RUN_WHY = ("NOT RUN (compute: the part-4 rule)" if RUN == "run1" else
               "NOT RUN (addendum 1: component comparisons; see A1-E and the first run)")


def assert_base(settings: dict, where: str = "") -> None:
    """release_base.assert_settings on the current base; the first run's base (RUN run1) checked key by key."""
    if RUN == "a1":
        return RB.assert_settings(settings, where)
    bad = {k: (settings.get(k), v) for k, v in REL.items() if settings.get(k) != v}
    if bad:
        raise AssertionError(f"not the first run's base ({where}): {bad}")


# ------------------------------------------------------------------------------------------------ job side
def rb_readout(root, spec, seed, params):
    """row 115's adv_readout, with release_base.assert_module on every design world installed (on-base specs) and the
    REL keys' values recorded per install (stats.rel_took)."""
    import quit_curve as QC
    import world as W
    on_base = all(k in spec.get("set", {}) and spec["set"][k] == v for k, v in REL.items())
    took = []
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        if on_base:
            if RUN == "a1":
                RB.assert_module(W_)
            else:
                assert_base({k: getattr(W_, k) for k in REL}, "run1 job")
        took.append({k: getattr(W_, k) for k in REL})

    QC._set_world = set_world
    r = R115.adv_readout(root, spec, seed, params)
    assert took, "no world was installed"
    assert W is sys.modules["world"]
    r["stats"]["rel_took"] = [dict(t) for t in {json.dumps(t, sort_keys=True): t for t in took}.values()]
    r["stats"]["on_base"] = on_base
    return r


# ------------------------------------------------------------------------------------------------ parent side
def on_base_spec(delta: dict) -> dict:
    s = {"set": {**REL, **delta.get("set", {})}, "harness": {**HARNESS, **delta.get("harness", {})}}
    for k in REL:
        assert k not in delta.get("set", {}), f"a variant may not change the base key {k}"
    if delta.get("plan"):
        s["plan"] = {"row115": copy.deepcopy(delta["plan"])}
    assert_base(s["set"], "row 403 spec")
    return s


def gname(kind, g, s):
    return f"{kind}_g{g:.4f}_s{s:.4f}"


def specs() -> dict:
    sp = {"REL": on_base_spec({}), "RELX": on_base_spec({}),
          "OLD": {"set": dict(OLD_SET), "harness": dict(HARNESS)},
          "N0X2": on_base_spec({"set": {"NOTICE_0": 4.0}})}
    if RUN == "a1":
        sp["R1"] = {"set": {k: (0 if k in ADDED_AFTER_RUN1 else v) for k, v in REL.items()}, "harness": dict(HARNESS)}
    for g in G_STAB_LV:
        for s in S0_LV:
            if (g, s) != (3.0, 1.0):
                sp[gname("A", g, s)] = on_base_spec({"set": {"G_STAB": g, "S0": s}})
    for f in FG_LV:
        for s in S0_LV:
            if (f, s) != (FG_C2, 1.0):
                sp[gname("F", f, s)] = on_base_spec({"set": {"FACT_G_STAB": f, "S0": s}})
    rg = R109.ranges()
    for c in R109.DROPPED:
        for end, v in (("lo", rg[c][0]), ("hi", rg[c][2])):
            sp[f"B_{c}_{end}"] = on_base_spec({"set": {c: v}})
    for k, (_, _, alts) in R115.KNOBS.items():
        for a, d in alts.items():
            sp[f"K_{k}_{a}"] = on_base_spec(d)
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(R115.PATCH, label="row115_slot_tau.patch (SLOT_TAU = .05, the literal)")
    sys.path.insert(0, str(L.dir / "edit" / layout.MODEL_REL))
    import world as W
    for k in SWITCHES:
        assert getattr(W, k) == 0, (k, getattr(W, k))  # world defaults: the switches off (OLD's values)
    assert W.NOTICE_0 == 2.0 and W.G_STAB == 3.0 and W.S0 == 1.0 and W.FACT_G_STAB == FG_C2
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _full_seconds(L):
    t = [json.loads(p.read_text()).get("seconds", 0) for p in (L.dir / "runs" / FULL.name / "edit").glob("*/seed*.json")]
    return sum(t) / len(t) if t else 75.0


def part4_plan(L):
    """The registered part-4 rule, decided once and written to disk."""
    f = OUT / "part4_plan.json"
    if f.exists():
        return json.loads(f.read_text())
    n_full = len(R109.DROPPED) * 2 * len(S8) + len(R115_FULL_KNOBS) * len(S8)
    proj = n_full * _full_seconds(L) * 1.2 / 4
    plan = {"projected_s": proj, "budget_s": PART4_BUDGET_S, "all": proj <= PART4_BUDGET_S,
            "mean_full_job_s": _full_seconds(L)}
    OUT.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(plan) + "\n")
    return plan


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        [j(FULL, "OLD", s) for s in (0, 1)] + [j(FULL, "RELX", s) for s in (0, 1)] + [j(FULL, "REL", s) for s in SEEDS]
        + [j(E10R, "OLD", s) for s in S8] + [j(E10R, "REL", s) for s in SEEDS] + [j(E10R, "N0X2", s) for s in S8],
        [j(E10R, gname("A", g, s), sd) for g in G_STAB_LV for s in S0_LV if (g, s) != (3.0, 1.0) for sd in S8]
        + [j(E10R, gname("F", f, s), sd) for f in FG_LV for s in S0_LV if (f, s) != (FG_C2, 1.0) for sd in S8]
        + [j(E10R, f"K_spacing.sessions_{a}", s) for a in SPACING for s in SEEDS],
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again")
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    if RUN == "a1":
        t0 = time.time()
        jobs = ([j(FULL, "R1", s) for s in (0, 1)] + [j(E10R, "R1", s) for s in S8]
                + [j(E10R, f"K_{k}_{a}", s) for k, a in R115_E10_KNOBS for s in SEEDS])
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again")
        return print(f"stage 3 (addendum 1: R1 and the E10-only alternatives) done in {time.time() - t0:.0f} s; "
                     "all runs done; run report", flush=True)
    plan = part4_plan(L)
    print("part 4 plan", plan, flush=True)
    jobs = [j(E10R, f"K_{k}_{a}", s) for k, a in R115_E10_KNOBS for s in SEEDS]
    ends = [(c, e) for c in R109.DROPPED for e in ("lo", "hi")]
    if not plan["all"]:
        ends = [(c, e) for c, e in ends if c in ("G_STAB", "S0")]
    jobs += [j(FULL, f"B_{c}_{e}", s) for c, e in ends for s in S8]
    if plan["all"]:
        jobs += [j(FULL, f"K_{k}_{a}", s) for k, a in R115_FULL_KNOBS for s in S8]
    t0 = time.time()
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again")
    print(f"stage 3 done in {time.time() - t0:.0f} s; all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ reading
def _load(L, ro, spec, seeds):
    r = L.load(ro, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (ro.name, spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _comp(recs, c, f):
    return [r["stats"]["comp"][c][f] for r in recs]


def _cls(label):
    return label.split(": ", 1)[1] if label.startswith("SETTLED") else None


OPPOSITE = {"ARM AHEAD": "REFERENCE AHEAD", "REFERENCE AHEAD": "ARM AHEAD"}


def change_line(x, old, new):
    if old == new:
        return f"ROW 403: {x} UNCHANGED ({old})"
    so, sn = old.startswith("SETTLED"), new.startswith("SETTLED")
    tag = ("RECOMMENDATION CHANGES" if so and sn else "NOW OPEN" if so else "NOW SETTLED" if sn else "OPEN, OTHER KIND")
    return f"ROW 403: {x} CHANGED ({old} -> {new}) [{tag}]"


def _brief(s):
    p = s["primary"]
    out = {"g": s["g"], "se": s.get("se_g", s.get("se")), "I3": p["I3"], "label": p["label"],
           "sensitivity": s.get("sensitivity")}
    if "d" in s:
        out.update({"d": s["d"], "se_d": s["se_d"]})
    if "d_shift" in s:
        out.update({"shift": s["shift"], "se_shift": s["se_shift"], "d_shift": s["d_shift"], "se_d_shift": s["se_d_shift"],
                    "reaches": s["reaches"], "moves": s["moves"]})
    return out


def flips(points, base_label, levels):
    """Per S0: the smallest grid level whose label is SETTLED in a class other than the base's, and the level below."""
    bc = _cls(base_label)
    out = {}
    for s in S0_LV:
        lv = sorted(g for g, ss in points if ss == s)
        hit = [g for g in lv if points[(g, s)]["primary"]["settled"] and _cls(points[(g, s)]["primary"]["label"]) != bc]
        if not hit:
            out[s] = None
        else:
            i = lv.index(hit[0])
            out[s] = [lv[i - 1] if i > 0 else None, hit[0]]
    return out


def _flip_txt(f):
    return "none in the grid" if f is None else f"between {f[0]:.4g} and {f[1]:.4g}" if f[0] is not None else f"at or below {f[1]:.4g}"


def grid(L, kind, levels, c2, screen, base_e10, rel_e10_8):
    pts, recs = {(c2, 1.0): base_e10}, {}
    for g in levels:
        for s in S0_LV:
            if (g, s) == (c2, 1.0):
                continue
            rr = _load(L, E10R, gname(kind, g, s), S8)
            recs[(g, s)] = rr
            pts[(g, s)] = R108.summarise(_comp(rr, "E10", "g"), _comp(rr, "E10", "d"))
    lab_ = "E10 G_STAB" if kind == "A" else "E10 FACT_G_STAB"
    bl = base_e10["primary"]["label"]
    vs = {box: R109.verdict_a({p: v for p, v in pts.items() if box == "WIDENED BOX" or screen(*p)}, bl, box)
          .replace("ROW 109 E10", f"ROW 403 {lab_}").replace("ROW 109", "ROW 403") for box in ("SCREEN BOX", "WIDENED BOX")}
    reach = {}
    for s in S0_LV:
        ref = rel_e10_8 if (c2, s) == (c2, 1.0) else recs[(c2, s)]
        d0 = _comp(ref, "E10", "d")
        reach[s] = any(_comp(recs[(g, s)] if (g, s) in recs else rel_e10_8, "E10", "d") != d0 for g in levels)
    return pts, vs, flips(pts, bl, levels), reach, lab_


def report():
    import numpy as np
    L = lab()
    old109 = json.loads(R109_REPORT.read_text())
    old115 = json.loads(R115_REPORT.read_text())
    old108 = json.loads(R108_REPORT.read_text())
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a reading on the current release base, not a fit",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "margin": R108.M, "k": R108.K}
    # ---------------- floor
    rel31 = _load(L, FULL, "REL", SEEDS)
    rel_by = {r["seed"]: r for r in rel31}
    k109 = lambda ro, s: json.loads((R109_KEEP / ro / "edit" / "REL" / f"seed{s}.json").read_text())  # noqa: E731
    old_full = _load(L, FULL, "OLD", [0, 1])
    old_e10 = _load(L, E10R, "OLD", S8)
    FL1 = {"full": {r["seed"]: r["digest"] == k109("evs-n400", r["seed"])["digest"]
                    and r["stats"]["E"] == k109("evs-n400", r["seed"])["stats"]["E"]
                    and r["stats"]["comp"] == k109("evs-n400", r["seed"])["stats"]["comp"] for r in old_full},
           "e10": {r["seed"]: r["digest"] == k109("e10-n400", r["seed"])["digest"]
                   and r["stats"]["comp"]["E10"] == k109("e10-n400", r["seed"])["stats"]["comp"]["E10"] for r in old_e10}}
    FL1["pass"] = all(FL1["full"].values()) and all(FL1["e10"].values())
    relx = _load(L, FULL, "RELX", [0, 1])
    rel_e10 = _load(L, E10R, "REL", SEEDS)
    FL2 = {"RELX_equals_REL": {r["seed"]: r["digest"] == rel_by[r["seed"]]["digest"] for r in relx},
           "E10_readout_equals_full": all(r["stats"]["comp"]["E10"] == rel_by[r["seed"]]["stats"]["comp"]["E10"]
                                          for r in rel_e10 if r["seed"] in S8)}
    FL2["pass"] = all(FL2["RELX_equals_REL"].values()) and FL2["E10_readout_equals_full"]
    # FL3a over every loaded on-base record; OLD's values
    took_bad = []

    def chk(recs, where):
        for r in recs:
            for t in r["stats"]["rel_took"]:
                try:
                    assert_base(t, where)
                except AssertionError as e:
                    took_bad.append(str(e))
            if not r["stats"]["on_base"]:
                took_bad.append(f"{where} seed {r['seed']}: not flagged on base")
    chk(rel31, "REL full")
    chk(relx, "RELX")
    chk(rel_e10, "REL e10")
    old_want = {**OLD_SET, **{k: 0 for k in SWITCHES}}
    old_ok = all(all(t[k] == v for k, v in old_want.items()) for r in old_full + old_e10 for t in r["stats"]["rel_took"])
    e4_old = {s: k109("evs-n400", s)["stats"]["E"]["E4"] for s in SEEDS}
    e10_old = {s: k109("e10-n400", s)["stats"]["comp"]["E10"]["d"] for s in SEEDS}
    FL3 = {"rel_took_bad": took_bad, "OLD_took_switches_off": old_ok,
           "E4_differs_every_seed": all(rel_by[s]["stats"]["E"]["E4"] != e4_old[s] for s in SEEDS),
           "E10_differs_every_seed": all(rel_by[s]["stats"]["comp"]["E10"]["d"] != e10_old[s] for s in SEEDS),
           "E4_mean_old_new": [float(np.mean(list(e4_old.values()))), float(np.mean([rel_by[s]["stats"]["E"]["E4"] for s in SEEDS]))]}
    # base summaries (needed by FL4)
    base = {c: R108.summarise(_comp(rel31, c, "g"), _comp(rel31, c, "d")) for c in COMPS}
    # FL4a
    fl4a = {}
    for c in COMPS:
        bl = base[c]["primary"]["label"]
        if _cls(bl) not in OPPOSITE:
            continue
        pl = R108.summarise([-x for x in _comp(rel31, c, "g")], [-x for x in _comp(rel31, c, "d")])
        line = change_line(f"{c} (planted flip)", bl, pl["primary"]["label"])
        fl4a[c] = {"planted_label": pl["primary"]["label"], "line": line,
                   "pass": _cls(pl["primary"]["label"]) == OPPOSITE[_cls(bl)] and line.endswith("[RECOMMENDATION CHANGES]")}
    if "E10" in fl4a:
        neg = [{"stats": {"comp": {"E10": {"g": -r["stats"]["comp"]["E10"]["g"], "d": -r["stats"]["comp"]["E10"]["d"]}}}}
               for r in rel31]
        pe = R109.b_end(None, rel31, neg, "E10", base["E10"])
        fl4a["E10_paired"] = {"planted_label": pe["primary"]["label"],
                              "pass": _cls(pe["primary"]["label"]) == OPPOSITE[_cls(base["E10"]["primary"]["label"])]}
    FL4a_pass = bool(fl4a) and all(v["pass"] for v in fl4a.values())
    pc = next((c for c in ("E9", "E6") if base[c]["primary"]["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE"), None)
    if pc:
        fl4b = {"comparison": pc}
        for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
            pl = R108.summarise([x + sgn * 2 * R108.M for x in _comp(rel31, pc, "g")], _comp(rel31, pc, "d"))
            fl4b[f"{sgn * 2 * R108.M:+.2f}"] = {"label": pl["primary"]["label"], "pass": pl["primary"]["label"] == want}
        fl4b["pass"] = all(v["pass"] for k, v in fl4b.items() if k.startswith(("+", "-")))
    else:
        fl4b = {"comparison": None, "pass": None, "note": "not applicable: neither E9 nor E6 is NO MATERIAL DIFFERENCE"}
    n0 = _load(L, E10R, "N0X2", S8)
    rel_e10_8 = [r for r in rel_e10 if r["seed"] in S8]
    FL5 = all(a["digest"] == b["digest"] for a, b in zip(n0, rel_e10_8))
    if RUN == "a1":  # Addendum 1: R1 (the first run's base) reproduces the first run's kept REL records
        k1 = lambda ro, s: json.loads((OUT_RUN1 / "records" / ro / "edit" / "REL" / f"seed{s}.json").read_text())  # noqa: E731
        r1f, r1e = _load(L, FULL, "R1", [0, 1]), _load(L, E10R, "R1", S8)
        FL1b = {"full": {r["seed"]: r["digest"] == k1("rb-n400", r["seed"])["digest"] for r in r1f},
                "e10": {r["seed"]: r["digest"] == k1("rb-e10-n400", r["seed"])["digest"] for r in r1e}}
        FL1b["pass"] = all(FL1b["full"].values()) and all(FL1b["e10"].values())
        FL1["b_R1_reproduces_first_run"] = FL1b
        FL1["pass"] = FL1["pass"] and FL1b["pass"]
    checks = {"FL1": FL1["pass"], "FL2": FL2["pass"], "FL3a": not took_bad and old_ok,
              "FL3b": FL3["E4_differs_every_seed"] and FL3["E10_differs_every_seed"], "FL4a": FL4a_pass,
              "FL4b": fl4b["pass"] is not False, "FL5": FL5}
    out["floor"] = {"FL1_OLD_reproduces_row109": FL1, "FL2_REL_reproduces_itself": FL2, "FL3_new_base_ran": FL3,
                    "FL4a_flip": fl4a, "FL4b_direction": fl4b, "FL5_inert_NOTICE_0": FL5, "checks": checks}
    failed = [k for k, v in checks.items() if not v]
    if failed:
        out["verdict"] = f"ROW 403: FLOOR FAIL: NOT READ ({', '.join(failed)})"
        return _write(out)
    # ---------------- part 1
    p1 = {}
    for c in COMPS:
        old = old109["B"][c]["base"]
        p1[c] = {"new": _brief(base[c]), "old_row109_REL": _brief(old),
                 "row108_RBQ": old108["comparisons"]["RBQ"].get(c, {}).get("primary", {}).get("label"),
                 "row108_RB": old108["comparisons"]["RB"].get(c, {}).get("primary", {}).get("label"),
                 "line": change_line(c, old["primary"]["label"], base[c]["primary"]["label"])}
    out["part1"] = p1
    out["part1_lines"] = [p1[c]["line"] for c in COMPS]
    out["part1_e1"] = "ROW 403: E1 CHECK: " + p1["E1"]["line"]
    # ---------------- part 2
    base_e10 = R108.summarise(_comp(rel_e10, "E10", "g"), _comp(rel_e10, "E10", "d"))
    oldA = old109["A"]
    fmtp = lambda p: f"G_STAB {p[0]:.4g}, S0 {p[1]:.4g}"  # noqa: E731
    old_pts = {(v["G_STAB"], v["S0"]): v for v in oldA.values()}
    old_flip = flips(old_pts, old109["B"]["E10"]["base"]["primary"]["label"], G_STAB_LV)
    p2 = {}
    for kind, levels, c2, screen in (("A", G_STAB_LV, 3.0, R109.SCREEN), ("F", FG_LV, FG_C2, SCREEN_FG)):
        pts, vs, fl, reach, lab_ = grid(L, kind, levels, c2, screen, base_e10, rel_e10_8)
        res = {"verdicts": vs, "points": {}, "flip": {str(s): fl[s] for s in S0_LV},
               "reaches_E10_by_S0": {str(s): reach[s] for s in S0_LV}}
        for p, v in pts.items():
            row = {"G" if kind == "A" else "FACT_G_STAB": p[0], "S0": p[1], **_brief(v)}
            if kind == "A":
                row["line"] = change_line(f"E10 at {fmtp(p)}", old_pts[p]["primary"]["label"], v["primary"]["label"])
            res["points"][f"{p[0]:.4g}|{p[1]:.4g}"] = row
        if kind == "A":
            res["flip_lines"] = [
                (f"ROW 403 E10 FLIP AT S0 {s:.4g}: UNCHANGED ({_flip_txt(fl[s])})" if fl[s] == old_flip[s] else
                 f"ROW 403 E10 FLIP AT S0 {s:.4g}: CHANGED ({_flip_txt(old_flip[s])} -> {_flip_txt(fl[s])})")
                for s in S0_LV]
        else:
            res["flip_lines"] = [f"ROW 403 E10 FACT_G_STAB FLIP AT S0 {s:.4g}: {_flip_txt(fl[s])}" for s in S0_LV]
        res["reach_lines"] = [f"ROW 403 {lab_} DOES NOT REACH E10 AT S0 {s:.4g}" for s in S0_LV if not reach[s]]
        p2[lab_] = res
    out["part2"] = p2
    # ---------------- part 3
    rel_by_e10 = sorted(rel_e10, key=lambda r: r["seed"])
    ends = {}
    for a in SPACING:
        rr = _load(L, E10R, f"K_spacing.sessions_{a}", SEEDS)
        e = R109.b_end(None, rel_by_e10, rr, "E10", base_e10)
        old = old115["read"]["spacing.sessions"][f"E10 {a}"]
        ends[("E10", a)] = e
        ends[("E10", a)]["_line"] = change_line(f"E10 under spacing {a}", old["primary"]["label"], e["primary"]["label"])
    kv = R115.verdict_knob("spacing.sessions", {"E10": base_e10}, ends, SEEDS).replace("ROW 115", "ROW 403")
    bc = _cls(base_e10["primary"]["label"])
    rev = [a for a in SPACING if _cls(ends[("E10", a)]["primary"]["label"]) == OPPOSITE.get(bc)]
    old_rev = ["SHORT", "FEW"]
    lost, new_ = [a for a in old_rev if a not in rev], [a for a in rev if a not in old_rev]
    if not lost and not new_:
        sl = "ROW 403: SHORT AND FEW STILL REVERSE E10"
    else:
        sl = "; ".join(([f"ROW 403: {', '.join(lost)} NO LONGER REVERSE E10"] if lost else [])
                       + ([f"ROW 403: {', '.join(new_)} NOW REVERSE E10"] if new_ else []))
    out["part3"] = {"base_E10": _brief(base_e10), "alternatives": {a: {**_brief(ends[("E10", a)]),
                                                                        "line": ends[("E10", a)]["_line"]} for a in SPACING},
                    "knob_verdict": kv, "reverse_line": sl}
    # ---------------- part 4 (what ran)
    p4 = {"plan": json.loads((OUT / "part4_plan.json").read_text()) if (OUT / "part4_plan.json").exists() else None}
    lines, flagged = [], []
    for k, a in R115_E10_KNOBS:
        rr = L.load(E10R, "edit", f"K_{k}_{a}", SEEDS, strict=True)
        if len(rr) != len(SEEDS):
            continue
        e = R109.b_end(None, rel_by_e10, sorted(rr, key=lambda r: r["seed"]), "E10", base_e10)
        old = old115["read"][k][f"E10 {a}"]
        ln = change_line(f"row 115 {k} {a} on E10", old["primary"]["label"], e["primary"]["label"])
        p4[f"K_{k}_{a}"] = {"E10": {**_brief(e), "line": ln}}
        lines.append(ln)
    base8 = [rel_by[s] for s in S8]
    for c_in in R109.DROPPED:
        for end in ("lo", "hi"):
            rr = L.load(FULL, "edit", f"B_{c_in}_{end}", S8, strict=True)
            if len(rr) != len(S8):
                p4[f"B_{c_in}_{end}"] = NOT_RUN_WHY
                continue
            rr = sorted(rr, key=lambda r: r["seed"])
            row = {}
            for c in COMPS:
                e = R109.b_end(None, base8, rr, c, base[c])
                old = old109["B"][c]["ends"][f"{c_in}_{end}"]
                ln = change_line(f"row 109 {c_in} {end} on {c}", old["primary"]["label"], e["primary"]["label"])
                row[c] = {**_brief(e), "line": ln}
                lines.append(ln)
            p4[f"B_{c_in}_{end}"] = row
    for k, a in R115_FULL_KNOBS:
        rr = L.load(FULL, "edit", f"K_{k}_{a}", S8, strict=True)
        if len(rr) != len(S8):
            p4[f"K_{k}_{a}"] = NOT_RUN_WHY
            continue
        rr = sorted(rr, key=lambda r: r["seed"])
        row = {}
        for c in COMPS:
            e = R109.b_end(None, base8, rr, c, base[c])
            if not e["reaches"]:
                row[c] = {"reaches": False}
                continue
            o = old115["read"].get(k, {}).get(f"{c} {a}")
            ln = (change_line(f"row 115 {k} {a} on {c}", o["primary"]["label"], e["primary"]["label"]) + " (old at 16 seeds)"
                  if o else f"ROW 403: row 115 {k} {a} on {c} NEW READING ({e['primary']['label']}; not reached before)")
            row[c] = {**_brief(e), "line": ln}
            lines.append(ln)
        p4[f"K_{k}_{a}"] = row
    p4["changed_lines"] = [ln for ln in lines if "UNCHANGED" not in ln]
    p4["n_readings"] = len(lines)
    out["part4"] = p4
    if RUN == "a1":
        out["vs_run1"] = vs_run1(out, rel31)
    nchg = [ln for ln in out["part1_lines"] if "UNCHANGED" not in ln]
    out["verdict"] = ("ROW 403: FLOOR PASS; part 1: " + (f"{len(nchg)} of {len(COMPS)} labels CHANGED" if nchg else
                                                         "every label UNCHANGED"))
    return _write(out)


def vs_run1(out, rel31):
    """Addendum 1: each reading against the first run's (same path in its report.json), and A1-E."""
    r1 = json.loads((OUT_RUN1 / "report.json").read_text())
    ln = lambda x, a, b: change_line(x, a, b).replace("ROW 403:", "ROW 403 A1 vs run 1:")  # noqa: E731
    lines = [ln(c, r1["part1"][c]["new"]["label"], out["part1"][c]["new"]["label"]) for c in COMPS]
    for grid_, v in out["part2"].items():
        for k, p in v["points"].items():
            lines.append(ln(f"{grid_} at {k}", r1["part2"][grid_]["points"][k]["label"], p["label"]))
    for a, v in out["part3"]["alternatives"].items():
        lines.append(ln(f"E10 under spacing {a}", r1["part3"]["alternatives"][a]["label"], v["label"]))
    for k, a in R115_E10_KNOBS:
        lines.append(ln(f"row 115 {k} {a} on E10", r1["part4"][f"K_{k}_{a}"]["E10"]["label"],
                        out["part4"][f"K_{k}_{a}"]["E10"]["label"]))
    k1 = lambda s: json.loads((OUT_RUN1 / "records" / "rb-n400" / "edit" / "REL" / f"seed{s}.json").read_text())  # noqa: E731
    differ = [c for c in COMPS if c != "E10" and any(r["stats"]["comp"][c] != k1(r["seed"])["stats"]["comp"][c] for r in rel31)]
    a1e = ("ROW 403 A1: E1-E9 BIT-IDENTICAL TO THE FIRST RUN" if not differ else
           "ROW 403 A1: E1-E9 DIFFER AT " + ", ".join(differ))
    return {"lines": lines, "changed": [x for x in lines if "UNCHANGED" not in x], "A1_E": a1e,
            "E10_part1_run1": r1["part1"]["E10"]["new"], "verdicts_part2_run1": {g: v["verdicts"] for g, v in r1["part2"].items()},
            "reverse_line_run1": r1["part3"]["reverse_line"]}


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(out.get("verdict"))
    print(json.dumps(out.get("floor", {}).get("checks"), default=str))
    for ln in out.get("part1_lines", []):
        print(ln)
    if "part1_e1" in out:
        print(out["part1_e1"])
    for k, v in out.get("part2", {}).items():
        print(json.dumps(v["verdicts"], indent=1))
        for ln in v["flip_lines"] + v["reach_lines"]:
            print(ln)
    if "part3" in out:
        print(out["part3"]["knob_verdict"])
        print(out["part3"]["reverse_line"])
        for a, v in out["part3"]["alternatives"].items():
            print(v["line"], f"g {v['g']:+.3f} I3 [{v['I3'][0]:+.3f}, {v['I3'][1]:+.3f}]")
    if "vs_run1" in out:
        print(out["vs_run1"]["A1_E"])
        for x in out["vs_run1"]["changed"]:
            print(" ", x)
    if "part4" in out:
        print(f"part 4: {out['part4']['n_readings']} readings, {len(out['part4']['changed_lines'])} changed")
        for ln in out["part4"]["changed_lines"]:
            print(" ", ln)
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report}[sys.argv[1]]()
