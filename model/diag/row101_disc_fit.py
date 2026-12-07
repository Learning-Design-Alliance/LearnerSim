"""
Fix-queue row 101 (with rows 92, 93 and 163 read beside it): the discrimination constants SIM_MAX and DISC_G fitted to
B5 (interleaving with spacing held equal; Taylor & Rohrer 2010, d 1.21) on a CLONE of HEAD + H3 + H1 + row 102's patch,
with Vbc and G9_R102 on (the base the release will ship). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS
: not a flight result, not a registration. Any setting chosen here is a CALIBRATION on spent seeds to B5 (and,
through the objective, to B1-B4), and is disclosed as one wherever it is used. This docstring is the pre-registration;
it was committed alone, before any run. Pinned files are not edited: a chosen value is written as a flag-off patch
after H1 and row 102's patch (diag/), for the main session, with an update to H1's APPLY note.

THE MISS. On the base (HEAD + H3 + H1 with Vbc on and G9_R102 1; row 102's chosen records), B5 (interleaved minus
blocked, 3 confusable skills, practice on days 0 and 7, check the next day) reads g +.156 against d 1.21 (z -2.22;
ontology/claims.yaml interleaved-vs-blocked-maths-children-taylor-rohrer-2010: spread .45, widening .15). At HEAD it
read +.126 (row 54, z -2.3). Row 101 asked for a pre-registered fit before calling it a form miss.

THE DIALS. The discrimination path (world.py: build draws w.sim ~ U(0, SIM_MAX) per neighbouring pair; attempt and
test_score confuse an uncued item with a neighbour with chance sim / (1 + exp(discrim)); attempt adds DISC_G x (1 +
DISC_ERR x confused) to discrim on each uncued choice) reads three constants. The rival audit (rival_audit.yaml,
discrimination/spacing-only and discrimination/none) names two, SIM_MAX and DISC_G; both are judgement constants with no
source (constants.yaml: unsourced). Those two are the dials. DISC_ERR (2.0) is held fixed: the audit names it for no
rival, and fitting a third judgement constant to one known answer would leave B5 with more dials than readouts.
Levels (base marked *):
  SIM_MAX  .3, .45, .6*, .8, 1.0, 1.2, 1.4, 1.7, 2.0   (the top is 2.0: at discrim 0 the chance is sim / 2, so a
                                                        larger SIM_MAX is not a probability)
  DISC_G   .01, .02, .04, .08*, .16, .32, .64, 1.28, 2.56 (factor-2 steps)
A setting is (SIM_MAX, DISC_G) on top of the base; nothing else varies. Changing SIM_MAX rescales the same uniform draw
(the random stream is unchanged); DISC_G draws nothing.

CLONE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + h3_plumbing.patch + the eight H1 patches in h1_memory.H1's
order + h1_row102_g9_mapping.patch (every flag off). BASE spec = {G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1} and
the evaluator's R58_DESIGN_FIX (harness; the T-specs for target and patterns.main runs carry the world constants only).
R10_RESTUDY_ITEM and R11_CASE_PATH are not set: H1 found the evaluator and the 33 targets bit-identical under each, so
they cannot change any constraint read here. Scratch shared/paths scratch_root()/row101-discfit. One worker (launched
with `nice -n 10`; clone_lab runs each job at nice 10), one BLAS thread, spent seeds only, every chunk time-limited by
Lab.run(deadline=). Every per-seed record kept in diag/out/row101-discfit/records/.

READOUTS.
  KA    the known-answer battery (Readout.ka, N 400), seeds 0-5, scored by clone_lab.ka_table (known_answers'
        PUBLISHED from ontology/claims.yaml). z = (g - published) / sqrt(spread^2 + widening^2 + se_g^2).
  R30   row 30's readout (design a, RK and A schedules, N 400), seeds 0-5; row30_restudy.readout's verdict.
  TGT   the 33 C2 targets (Readout.targets, N 1500), seeds 0-3: on head base, on BASE, and on every point the search
        accepts or tries to accept. Lab.side_effects_preflight is saved for every T-spec before its first TGT run.
  MAIN  patterns.main at C2 (main_reads_103_104.main_readout, N 1500), seeds 0-3, on BASE and the chosen point only:
        IL1_d1 (the interleaving target, band [[sealed], [sealed]]) and the other banded main keys, read beside; decides nothing.
  B5 practice accuracy (a reading): interleaved minus blocked practice accuracy in g units (per seed, pooled SD), beside
        Taylor & Rohrer's practice d -2.02 (68% vs 99%; claims.yaml, used by nothing). Decides nothing.

THE OBJECTIVE AND THE TRADE-OFF (fixed here, before any run).
  J = zB1^2 + zB2^2 + zB3^2 + zB4^2 + zB5^2: the battery's sized contrasts, each in its own registered uncertainty,
      exchange rate one. B5 is the miss; B1-B4 are in J so that a setting that buys B5 by moving another sized known
      answer away pays for it at the same rate. At BASE this is about 3.05 + 1.98 + 0 + .02 + 4.93 = 10.0.
  CONSTRAINTS (read beside; a point that fails one stays on the reported surface with what failed, and is neither moved
  to nor chosen):
    C1  row 30's sign pattern: R30 verdict "SIGN PATTERN MET".
    C2  the battery's signs: B1, B2 and B7 keep P(expected) >= .95; B3, B4 and B8 keep verdict PASS. B6 is reported
        (its z stays outside J, as outside Z). B9 stays NOT EXPRESSIBLE (the fact engine has no categories).
    C3  the 33 targets (TGT, only where run): no key moves away from its band beyond one BASE seed SD against BASE
        (clone_lab.side_effects, H1's rule; P13 included). The moves of every refused point are reported with their
        paired SE, so row 217's graded rule can re-read them.
  Z, W (h1_memory's measures), B6's two z and the B5 practice-accuracy reading are reported at every point.

THE DESIGN (sequential; written before any run).
  S1  A designed grid: SIM_MAX in {.3, .6, 1.0, 1.4, 2.0} x DISC_G in {.02, .08, .32, 1.28} (20 points, BASE among
      them), on KA + R30.
  RIVALS (rows 92 and 93, on KA only): discrimination/spacing-only = DISC_G 0 at SIM_MAX .3, .6, 1.0, 1.4, 2.0 (the
      rival's own free dial, so it is read at its best B5 and not only at the base's SIM_MAX); discrimination/none =
      SIM_MAX 0 at DISC_G .08 and 1.28 (DISC_G is inert under none: F2c below). If the chosen SIM_MAX is not on the
      spacing-only line, that point is added.
  S2  Pattern search from the start point: the S1 point with the lowest J that meets C1 and C2 and, on its TGT run, C3
      (tried in order of J, at most 3 tries; BASE if none). Each round evaluates the current point's neighbours (one
      level up or down on either dial and the four diagonals, within the levels; at most 8) on KA + R30, then moves to
      the neighbour with the lowest J among those meeting C1 and C2, provided J falls by more than DELTA = .5 (about
      twice J's seed noise near zB5 = -2: B5's g SE of about .03 is .06 in z) and the neighbour meets C3 on its TGT
      run; if the best fails C3 the second best is tried; else the search stops.
  STOPPING RULE: the first of (i) no neighbour moves (LOCAL OPTIMUM ON THE GRID), (ii) |zB5| <= 1 at the current
      point (B5 REACHED), (iii) 3 rounds (ROUND BUDGET), (iv) 50 points evaluated (POINT BUDGET). A final point on a
      dial's outermost level is reported AT THE EDGE OF <dial>.
  CHOSEN: the search's final point if its J is below BASE's by more than DELTA; else none.

FLOOR (nothing below it is read unless every check passes; else "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0  Null: every flag off, edit/ equals head/ bit for bit on KA, R30 and TGT, seed 0.
  F1  Reproduction: BASE gives KA and R30 digests equal to row 102's kept records at its chosen point
      (out/row102-g9fit/records, ar+3_as-1_s4_r75, seeds 0-5) and TGT digests equal to its Tar+3_as-1_s4_r75 (seeds
      0-3); head base TGT equals row 102's kept head base (seeds 0-3).
  F2  The instrument sees the mechanism. (a) Removal plant: BASE + SIM_MAX 0 (no confusion: the interleaving advantage
      has no mechanism left). B5's paired change in D against BASE is "-" at 3 SE and visible (clone_lab.plant_visible),
      and its g under the plant is within 3 seed SE of 0 (|D| <= 3 se). (b) The S1 point (2.0, .08) is read as the
      first point and its B5 change against BASE reported with its sign (no prediction: whether more similarity raises
      or lowers the contrast is what the surface measures). (c) Gating: SIM_MAX 0 at DISC_G .08 and 1.28 give equal KA
      digests on every seed (DISC_G is read only through a confusion that cannot happen). F2a or F2c failing:
      "FLOOR FAIL: NOT READ" (or PLANT TOO SMALL: NOT READ).

VERDICTS (PLAYBOOK 12.0: each settles with its evidence or names its next action and fix-queue row).
  Per point: "B5 SIZE REACHED" (|z| <= 1) / "B5 SIZE SHORT" (z < -1) / "B5 SIZE OVER" (z > 1) / "B5 SIGN NOT REACHED"
  (g's 95% interval reaches 0).
  Row 101:
    "ROW 101: B5 REACHED AT <setting> (CALIBRATION ON SPENT SEEDS: B5 FITTED)" if the chosen point has |zB5| <= 1. Next
      action: the patch and the APPLY note; the main session re-validates on the applied tree; it counts only at a
      registration on fresh seeds; IL1_d1 and patterns.main read under it (MAIN).
    "ROW 101: TOWARD, NOT REACHED AT <setting> (CALIBRATION ...): J <BASE> -> <chosen>; B5 z <a> -> <b>" if a point is
      chosen and |zB5| > 1. Next action: the patch as above, and the remaining miss as a form question (below).
    "ROW 101: FORM MISS ON THE DISCRIMINATION CONSTANTS" if none is chosen: no admissible setting lowers J by more than
      DELTA. Recorded with its rivals: discrimination/spacing-only (row 92) and discrimination/none (row 93), read
      here at their own best dial, and the form rival the surface points to (named in the report from where B5 stops:
      a test at floor accuracy, interleaved practice's lost gain, or a ceiling on confusion).
    Beside each: "B5 REACHABLE ONLY WITH <constraint> FAILING AT <points>" where a point with lower J fails C1, C2 or C3.
  Rows 92 and 93: per rival, its best B5 (g, z) over its free dial, against the base form's best admissible B5:
    "RIVAL <id>: B5 SIGN NOT REACHED AT ANY <dial> (best g <g>, z <z>)" or "RIVAL <id>: B5 BEST z <z> AT <dial> <v>".
    This settles nothing alone (B5 is fitted for both forms; the targets are not read under the rivals here): the next
    action stays the joint fit (rows 92 and 93), now with B5 at each form's best setting.
  Row 163 (B10, interleaved against blocked-but-equally-spaced, Kang & Pashler 2012 Exp 1, d > .78): read only if the
    evaluator can express it. It cannot, and the report says what is missing rather than a number: (1) a sub-day time
    axis: a session's trials share one calendar day, so a blocked arm "with the interleaved spacing restored by filler"
    is the blocked arm, and the B10 null contrast (temporal spaced vs massed) reads 0 by construction; (2) discrimination
    built by juxtaposition in labelled study (K&P's study trials named the artist; in the model discrimination grows
    only on an uncued choice); (3) category-learning content (row 100). "B10 NOT EXPRESSIBLE" with that list.
  Disclosure for any chosen setting: B5 (and B1-B4 through J) fitted, no longer held out; held out: B6, B7, B8, row 30,
  the 33 targets, IL1_d1 and patterns.main. The chosen point is the best of a search on spent seeds, so its J is
  optimistic. SIM_MAX and DISC_G stay judgement constants with a known-answer calibration, not sourced values.
  The trade-off surface is reported, not only the point: every evaluated point's B1-B5 g and z, J, the Pareto set of
  admissible points over (zB5^2, zB1^2 + ... + zB4^2), C1-C3, B7, B6, Z, W and B5's practice accuracy; and, for every
  TGT-read point, the keys that moved and their direction.

    nice -n 10 python3 diag/row101_disc_fit.py setup
    nice -n 10 python3 diag/row101_disc_fit.py go [hours]    # floor -> S1 + rivals -> S2 -> MAIN, resumable
    python3 diag/row101_disc_fit.py report                   # out/row101-discfit/report.json
AMENDMENT 1 (17 Nov 2026, written after the search and MAIN were read, before any run it governs; committed alone with
the outputs it responds to). The search stopped at its first point: B5 REACHED at (SIM_MAX 2.0, DISC_G 1.28), z -2.22
-> [sealed], C1-C3 met. The held-out reads at that point move two things away: IL1_d1 (patterns.main's interleaving
statistic, band [.20, .70]) .382 -> 1.568 (change +1.186, SE .033), and B6_novice PASS -> FAIL (no effect; g +.097 ->
+.054). MAIN was read only at BASE and the chosen point, so the surface cannot yet say whether any setting buys part of
B5 without that cost. Added (nothing above is changed; the row 101 verdict stands as the search's):
  A1  MAIN (seeds 0-3) and TGT (seeds 0-3, C3) at the other four admissible Pareto points of the S1 surface:
      s140_g1280, s200_g0080, s100_g0320, s140_g0080.
  A2  A point is RECOMMENDABLE if it meets C1-C3, keeps IL1_d1 inside [[sealed], [sealed]] (or, outside, not moved away at 3
      paired SE against BASE), moves no other MAIN banded key away at 3 SE, and keeps B6 (both parts) PASS. These are
      held-out reads used as constraints after one look at them: any recommendation is disclosed as chosen after the
      held-out IL1_d1 and B6 were seen at the chosen point.
  A3  Verdicts: "AMENDMENT 1: RECOMMEND <point> (B5 z <z>; CALIBRATION ON SPENT SEEDS, IL1_d1 AND B6 USED AS
      CONSTRAINTS AFTER A LOOK)" for the RECOMMENDABLE point with the lowest J (BASE if none lowers J by more than
      DELTA), and beside it "B5 AND IL1_d1 CONFLICT ON THE DISCRIMINATION CONSTANTS: <IL1_d1 against B5 over the read
      points>" when no RECOMMENDABLE point reaches |zB5| <= 1. A conflict is PLAYBOOK 12.1's entry (two targets no
      region reaches together): next action, a fix-queue row (the IL1_d1 band's source against B5's, and the form
      question: what in the model makes IL1's harness gain more from discrimination than B5's design does).
  The patch carries the RECOMMENDED values when one lowers J; otherwise the chosen point's, with the APPLY note saying
  to leave it off.

    nice -n 10 python3 diag/row101_disc_fit.py amend1 [hours]   # A1's runs, resumable
    python3 diag/row101_disc_fit.py amend1_report               # out/row101-discfit/amend1.json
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
sys.path.insert(0, str(WM / "lab"))
from clone_lab import (Lab, Readout, paired_sign, side_effects, ka_table, fit_config_bands,  # noqa: E402
                       plant_visible, row30_schedules, WMREL)
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row101-discfit"
OUT = HERE / "out" / "row101-discfit"
KEEP = OUT / "records"
R102_KEEP = HERE / "out" / "row102-g9fit" / "records"
R102_PT = "ar+3_as-1_s4_r75"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
KA_SEEDS = [0, 1, 2, 3, 4, 5]
R30_SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
STACK = ["h3_plumbing.patch", "g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch",
         "vbc_55.patch", "h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch",
         "h1_row50_splits.patch", "h1_row102_g9_mapping.patch"]

SIM_L = [0.3, 0.45, 0.6, 0.8, 1.0, 1.2, 1.4, 1.7, 2.0]
DG_L = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28, 2.56]
BASEP = (2, 3)  # (SIM_MAX index, DISC_G index): .6, .08
S1 = [(i, j) for i in (0, 2, 4, 6, 8) for j in (1, 3, 5, 7)]
RIV_SO = [0.3, 0.6, 1.0, 1.4, 2.0]  # spacing-only (DISC_G 0) at these SIM_MAX
RIV_NONE = [0.08, 1.28]             # none (SIM_MAX 0) at these DISC_G
DELTA = 0.5
ROUNDS = 3
POINT_BUDGET = 50
DF = {"evaluate.R58_DESIGN_FIX": True}
BASE_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
SIZED = ["B1", "B2", "B3", "B4", "B5"]
JUDGED = SIZED + ["B6_novice", "B6_reversal", "B7", "B8"]
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
MAIN_BANDS = _SB.restore("model/diag/row101_disc_fit.py:MAIN_BANDS", {"TG_ratio": (1.8, float("inf")),
                                                                      "IL1_d1": (0.20, 0.70),
})  # h1_memory.MAIN_BANDS (main_reads_103_104's banded keys)
TR_PRACTICE_D = -2.02  # Taylor & Rohrer 2010 practice accuracy 68% vs 99% (claims.yaml, unused by any readout)


def val(p):
    return SIM_L[p[0]], DG_L[p[1]]


def name(p):
    s, g = val(p)
    return f"s{int(round(s * 100)):03d}_g{int(round(g * 1000)):04d}"


def wset(p):
    s, g = val(p)
    return {**BASE_SET, "SIM_MAX": float(s), "DISC_G": float(g)}


def neighbours(p):
    i, j = p
    out = []
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if (di or dj) and 0 <= i + di < len(SIM_L) and 0 <= j + dj < len(DG_L):
                out.append((i + di, j + dj))
    return out


# ------------------------------------------------------------------------------------------------ readouts
RD_TGT = Readout.targets()
RD_R30 = Readout.design("a-spaced-retrieval", n=400, schedules=row30_schedules(), name="row30-n400")
RD_MAIN = Readout.custom("main_reads_103_104:main_readout", {"n": 1500}, name="main-c2-n1500")
_RD_KA = None


def rd_ka():
    global _RD_KA
    if _RD_KA is None:
        _RD_KA = Readout.ka()
    return _RD_KA


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def spec_names(p):
    return name(p), "T" + name(p)


def ensure_spec(L, p):
    n, t = spec_names(p)
    L.add_spec(n, {"set": wset(p), "harness": dict(DF)})
    L.add_spec(t, {"set": wset(p)})
    return n, t


def rival_specs():
    out = {}
    for s in RIV_SO:
        out[f"so_s{int(round(s * 100)):03d}"] = {"set": {**BASE_SET, "SIM_MAX": float(s), "DISC_G": 0.0}, "harness": dict(DF)}
    for g in RIV_NONE:
        out[f"none_g{int(round(g * 1000)):04d}"] = {"set": {**BASE_SET, "SIM_MAX": 0.0, "DISC_G": float(g)}, "harness": dict(DF)}
    return out


SPECS = {"BASE": {"set": dict(BASE_SET), "harness": dict(DF)}, "TBASE": {"set": dict(BASE_SET)}}
PLANT = "none_g0080"  # F2a's removal plant is the none rival at the base DISC_G


def setup():
    L = lab()
    sha = L.freeze()
    for pf in STACK:
        L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    for k, v in {**SPECS, **rival_specs()}.items():
        L.add_spec(k, v)
    ensure_spec(L, BASEP)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _preflight(L, spec):
    p = OUT / f"preflight-{spec}.json"
    if not p.exists():
        OUT.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(L.side_effects_preflight(spec), indent=1, default=str) + "\n")


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def _kept(rd_name, tree, spec, s):
    return json.loads((R102_KEEP / rd_name / tree / spec / f"seed{s}.json").read_text())


def _b5_per_seed(L, spec):
    return ka_table(L.load(rd_ka(), "edit", spec, KA_SEEDS, strict=True))["contrasts"]["B5"]


# ------------------------------------------------------------------------------------------------ floor
def floor(deadline):
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    _preflight(L, "base")
    _preflight(L, "TBASE")
    jobs = [L.job(rd, t, "base", 0, pythonpath=PYPATH) for rd in (rd_ka(), RD_R30, RD_TGT) for t in ("head", "edit")]
    jobs += [L.job(rd_ka(), "edit", "BASE", s, pythonpath=PYPATH) for s in KA_SEEDS]
    jobs += [L.job(RD_R30, "edit", "BASE", s, pythonpath=PYPATH) for s in R30_SEEDS]
    jobs += [L.job(RD_TGT, "head", "base", s, pythonpath=PYPATH) for s in TGT_SEEDS]
    jobs += [L.job(RD_TGT, "edit", "TBASE", s, pythonpath=PYPATH) for s in TGT_SEEDS]
    jobs += [L.job(rd_ka(), "edit", sp, s, pythonpath=PYPATH) for sp in ("none_g0080", "none_g1280") for s in KA_SEEDS]
    if not _run(L, jobs, deadline):
        return None
    F0 = {rd.name: _rec(L, rd, "head", "base", 0)["digest"] == _rec(L, rd, "edit", "base", 0)["digest"]
          for rd in (rd_ka(), RD_R30, RD_TGT)}
    F1 = {"ka_base": [_rec(L, rd_ka(), "edit", "BASE", s)["digest"] == _kept("ka-n400", "edit", R102_PT, s)["digest"] for s in KA_SEEDS],
          "r30_base": [_rec(L, RD_R30, "edit", "BASE", s)["digest"] == _kept("row30-n400", "edit", R102_PT, s)["digest"] for s in R30_SEEDS],
          "tgt_base": [_rec(L, RD_TGT, "edit", "TBASE", s)["digest"] == _kept("targets-n1500", "edit", "T" + R102_PT, s)["digest"] for s in TGT_SEEDS],
          "tgt_head": [_rec(L, RD_TGT, "head", "base", s)["digest"] == _kept("targets-n1500", "head", "base", s)["digest"] for s in TGT_SEEDS]}
    tb, tp = _b5_per_seed(L, "BASE"), _b5_per_seed(L, PLANT)
    a = paired_sign([y - x for x, y in zip(tb["per_seed"], tp["per_seed"])], k=3.0)
    F2a = {**a, "visible": plant_visible(a["mean"], a["se"]), "plant_D": tp["D"], "plant_se": tp["se"], "plant_g": tp["g"],
           "near_zero": abs(tp["D"]) <= 3 * tp["se"], "pass": a["sign"] == "-" and abs(tp["D"]) <= 3 * tp["se"]}
    F2c = [_rec(L, rd_ka(), "edit", "none_g0080", s)["digest"] == _rec(L, rd_ka(), "edit", "none_g1280", s)["digest"]
           for s in KA_SEEDS]
    ok = all(F0.values()) and all(all(v) for v in F1.values()) and F2a["pass"] and all(F2c)
    verdict = "FLOOR PASS" if ok and F2a["visible"] else ("PLANT TOO SMALL: NOT READ" if ok else "FLOOR FAIL: NOT READ")
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "F0": F0, "F1": F1, "F2a": F2a, "F2c_gating": F2c, "verdict": verdict}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, indent=1, default=str))
    return verdict


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


# ------------------------------------------------------------------------------------------------ evaluation of a point
def _point_jobs(L, p):
    n, t = ensure_spec(L, p)
    return ([L.job(rd_ka(), "edit", n, s, pythonpath=PYPATH) for s in KA_SEEDS]
            + [L.job(RD_R30, "edit", n, s, pythonpath=PYPATH) for s in R30_SEEDS])


def _tgt_jobs(L, p):
    n, t = ensure_spec(L, p)
    _preflight(L, t)
    return [L.job(RD_TGT, "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]


def _b_verdict(b, u):
    if u["g_95"][0] <= 0:
        return f"{b} SIGN NOT REACHED"
    z = u["z_from_published"]
    return f"{b} SIZE REACHED" if abs(z) <= 1 else (f"{b} SIZE SHORT" if z < -1 else f"{b} SIZE OVER")


def practice_g(ka_recs):
    """B5's practice accuracy, interleaved minus blocked, in g units (per seed with the pooled SD), mean over seeds."""
    import numpy as np
    gs, ds = [], []
    for r in ka_recs:
        b, i = r["stats"]["summary"]["B5"]["blocked"], r["stats"]["summary"]["B5"]["interleaved"]
        mb, vb = b["practice_accuracy|all"]
        mi, vi = i["practice_accuracy|all"]
        gs.append((mi - mb) / math.sqrt((vi + vb) / 2))
        ds.append(mi - mb)
    return {"g": float(np.mean(gs)), "se_g": float(np.std(gs, ddof=1) / math.sqrt(len(gs))), "D": float(np.mean(ds)),
            "blocked": float(np.mean([r["stats"]["summary"]["B5"]["blocked"]["practice_accuracy|all"][0] for r in ka_recs])),
            "interleaved": float(np.mean([r["stats"]["summary"]["B5"]["interleaved"]["practice_accuracy|all"][0] for r in ka_recs])),
            "published_d": TR_PRACTICE_D}


def b5_arms(ka_recs):
    import numpy as np
    return {arm: float(np.mean([r["stats"]["summary"]["B5"][arm]["immediate|all"][0] for r in ka_recs]))
            for arm in ("blocked", "interleaved")}


def ka_eval(L, spec):
    ka = L.load(rd_ka(), "edit", spec, KA_SEEDS, strict=True)
    if len(ka) < len(KA_SEEDS):
        return None
    c = ka_table(ka)["contrasts"]
    e = {b: {k: c[b].get(k) for k in ("g", "g_95", "D", "se", "p_expected", "z_from_published", "verdict")}
         for b in JUDGED + ["B9"] if b in c}
    e["Z"] = sum(abs(c[b]["z_from_published"]) for b in SIZED)
    e["W"] = sum(1 - c[b]["p_expected"] for b in JUDGED)
    e["J"] = sum(c[b]["z_from_published"] ** 2 for b in SIZED)
    e["KAother"] = sum(c[b]["z_from_published"] ** 2 for b in SIZED if b != "B5")
    e["zB5"] = c["B5"]["z_from_published"]
    e["B5_verdict"] = _b_verdict("B5", c["B5"])
    e["B5_practice"] = practice_g(ka)
    e["B5_arms_immediate"] = b5_arms(ka)
    e["B5_per_seed"] = c["B5"]["per_seed"]
    e["C2"] = (all(c[b]["p_expected"] >= 0.95 for b in ("B1", "B2", "B7"))
               and all(c[b]["verdict"] == "PASS" for b in ("B3", "B4", "B8")))
    e["C2_fail"] = [b for b in ("B1", "B2", "B7") if c[b]["p_expected"] < 0.95] + \
                   [b for b in ("B3", "B4", "B8") if c[b]["verdict"] != "PASS"]
    return e


_CACHE = {}


def evaluate_point(L, p):
    if p in _CACHE:
        return _CACHE[p]
    sys.path.insert(0, str(HERE))
    import row30_restudy as R
    n, t = spec_names(p)
    e = ka_eval(L, n)
    r30 = L.load(RD_R30, "edit", n, R30_SEEDS, strict=True)
    if e is None or len(r30) < len(R30_SEEDS):
        return None
    rd = R.readout([{"seed": r["seed"], "summary": r["stats"]} for r in r30])
    e.update({"point": list(p), "name": n, "SIM_MAX": val(p)[0], "DISC_G": val(p)[1],
              "R30": {"verdict": rd["verdict"], "D": {k: rd["RK"][k]["D"] for k in ("immediate", "delayed_2", "delayed_7", "delayed_30")},
                      "A30": rd["A"]["delayed_30"]["D"]}})
    e["C1"] = rd["verdict"] == "SIGN PATTERN MET"
    e["reached"] = abs(e["zB5"]) <= 1
    _CACHE[p] = e
    return e


def targets_check(L, p):
    """C3 on the point's TGT run against BASE (and, reported, against head base); None if a record is missing."""
    n, t = spec_names(p)
    tb = L.load(RD_TGT, "edit", t, TGT_SEEDS, strict=True)
    if len(tb) < len(TGT_SEEDS):
        return None
    bands = fit_config_bands(L.dir / "head" / WMREL)
    tbase = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", "TBASE", TGT_SEEDS, strict=True)}
    th = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "head", "base", TGT_SEEDS, strict=True)}
    te = {r["seed"]: r["stats"] for r in tb}
    se = side_effects(tbase, te, bands=bands)
    sh = side_effects(th, te, bands=bands)
    away = se["moved_away_from_band"]
    return {"ok": not away, "away": away, "moved": se["moved_beyond_seed_sd"],
            "away_rows": {k: se["rows"][k] for k in away},
            "vs_head": {"moved": sh["moved_beyond_seed_sd"], "away": sh["moved_away_from_band"]}, "rows": se["rows"]}


# ------------------------------------------------------------------------------------------------ the design
def run_points(L, pts, deadline):
    jobs = []
    for p in pts:
        jobs += _point_jobs(L, p)
    return _run(L, jobs, deadline)


def search(deadline):
    """S1, the rivals, then S2 by the pre-registered rules; stateless (re-derived from records), so it resumes."""
    _floor_ok()
    L = lab()
    trace = {"S1": [name(p) for p in S1], "starts_tried": [], "rounds": [], "stop": None}
    s1 = sorted(S1, key=lambda p: 0 if p == (8, 3) else 1)  # F2b's point first
    if not run_points(L, s1, deadline):
        return None, trace
    rjobs = [L.job(rd_ka(), "edit", sp, s, pythonpath=PYPATH) for sp in rival_specs() for s in KA_SEEDS]
    if not _run(L, rjobs, deadline):
        return None, trace
    ev = {p: evaluate_point(L, p) for p in S1}
    cands = sorted([p for p in ev if ev[p]["C1"] and ev[p]["C2"]], key=lambda p: ev[p]["J"])
    start = None
    for p in cands[:3]:
        if not _run(L, _tgt_jobs(L, p), deadline):
            return None, trace
        tc = targets_check(L, p)
        trace["starts_tried"].append({"point": name(p), "J": ev[p]["J"], "C3": tc["ok"], "away": tc["away"]})
        if tc["ok"]:
            start = p
            break
    if start is None:
        start = BASEP
        trace["start_note"] = "no S1 point met C1-C3 in 3 tries: BASE"
    cur = start
    trace["start"] = name(cur)
    path = [cur]
    evaluated = set(ev)
    for rnd in range(1, ROUNDS + 1):
        cur_e = evaluate_point(L, cur)
        if cur_e["reached"]:
            trace["stop"] = "B5 REACHED"
            break
        nb = neighbours(cur)
        new = [q for q in nb if q not in evaluated]
        if len(evaluated) + len(new) > POINT_BUDGET:
            trace["stop"] = "POINT BUDGET"
            break
        if not run_points(L, nb, deadline):
            return None, trace
        evaluated |= set(nb)
        ev.update({q: evaluate_point(L, q) for q in nb})
        ok = sorted([q for q in nb if ev[q]["C1"] and ev[q]["C2"]], key=lambda q: ev[q]["J"])
        rec = {"round": rnd, "from": name(cur), "J_from": cur_e["J"],
               "neighbours": {name(q): {"J": ev[q]["J"], "zB5": ev[q]["zB5"], "C1": ev[q]["C1"], "C2": ev[q]["C2"]} for q in nb},
               "tries": []}
        moved = None
        for q in ok[:2]:
            if not ev[q]["J"] < cur_e["J"] - DELTA:
                break
            if not _run(L, _tgt_jobs(L, q), deadline):
                return None, trace
            tc = targets_check(L, q)
            rec["tries"].append({"point": name(q), "J": ev[q]["J"], "C3": tc["ok"], "away": tc["away"]})
            if tc["ok"]:
                moved = q
                break
        rec["moved_to"] = name(moved) if moved else None
        trace["rounds"].append(rec)
        if moved is None:
            trace["stop"] = "LOCAL OPTIMUM ON THE GRID"
            break
        cur = moved
        path.append(cur)
    if trace["stop"] is None:
        trace["stop"] = "B5 REACHED" if evaluate_point(L, cur)["reached"] else "ROUND BUDGET"
    edge = [d for d, i, top in (("SIM_MAX", cur[0], len(SIM_L) - 1), ("DISC_G", cur[1], len(DG_L) - 1)) if i in (0, top)]
    trace["edge"] = [f"AT THE EDGE OF {d}" for d in edge]
    trace["path"] = [name(p) for p in path]
    trace["final"] = name(cur)
    trace["n_points"] = len(evaluated)
    return (ev, cur, path), trace


def _chosen(ev, cur):
    return cur if ev[cur]["J"] < ev[BASEP]["J"] - DELTA else None


def _extra_rival_spec(L, chosen):
    """The spacing-only rival at the chosen SIM_MAX, if that value is not on its line (the docstring's rule)."""
    if chosen is None or val(chosen)[0] in RIV_SO:
        return None
    s = val(chosen)[0]
    nm = f"so_s{int(round(s * 100)):03d}"
    L.add_spec(nm, {"set": {**BASE_SET, "SIM_MAX": float(s), "DISC_G": 0.0}, "harness": dict(DF)})
    return nm


def go(hours):
    deadline = time.time() + float(hours) * 3600
    OUT.mkdir(parents=True, exist_ok=True)
    if not (OUT / "floor.json").exists():
        v = floor(deadline)
        if v is None:
            print("INCOMPLETE (floor): re-run go", flush=True)
            sys.exit(3)
    _floor_ok()
    res, trace = search(deadline)
    (OUT / "search-trace.json").write_text(json.dumps(trace, indent=1, default=str) + "\n")
    if res is None:
        print("INCOMPLETE (search): re-run go", flush=True)
        sys.exit(3)
    ev, cur, path = res
    L = lab()
    chosen = _chosen(ev, cur)
    jobs = []
    if chosen is not None:
        n, t = ensure_spec(L, chosen)
        _preflight(L, t)
        jobs += [L.job(RD_TGT, "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]
        jobs += [L.job(RD_MAIN, "edit", sp, s, pythonpath=PYPATH) for sp in ("TBASE", t) for s in TGT_SEEDS]
        x = _extra_rival_spec(L, chosen)
        if x:
            jobs += [L.job(rd_ka(), "edit", x, s, pythonpath=PYPATH) for s in KA_SEEDS]
    if not _run(L, jobs, deadline):
        print("INCOMPLETE (confirm): re-run go", flush=True)
        sys.exit(3)
    print("SEARCH DONE:", trace["stop"], trace["path"], "chosen", name(chosen) if chosen else None, flush=True)


# ------------------------------------------------------------------------------------------------ report
def _pareto(pts):
    out = []
    for p in pts:
        a, b = p["zB5"] ** 2, p["KAother"]
        if not any((q["zB5"] ** 2 <= a and q["KAother"] <= b) and (q["zB5"] ** 2 < a or q["KAother"] < b)
                   for q in pts if q is not p):
            out.append(p["name"])
    return out


def _main_compare(L, t):
    import numpy as np
    a = {r["seed"]: r["stats"]["all"] for r in L.load(RD_MAIN, "edit", "TBASE", TGT_SEEDS, strict=True)}
    b = {r["seed"]: r["stats"]["all"] for r in L.load(RD_MAIN, "edit", t, TGT_SEEDS, strict=True)}
    keys = sorted(k for k in set().union(*a.values()) if all(isinstance(a[s].get(k), (int, float)) for s in a)
                  and all(isinstance(b[s].get(k), (int, float)) for s in b))
    out = {}
    for k in keys:
        d = [b[s][k] - a[s][k] for s in sorted(a)]
        if not np.all(np.isfinite(d)):
            continue
        ps = paired_sign(d, k=3.0)
        row = {"base": float(np.mean([a[s][k] for s in a])), "chosen": float(np.mean([b[s][k] for s in b])),
               "change": ps["mean"], "se": ps["se"], "sign_3se": ps["sign"]}
        if k in MAIN_BANDS:
            lo, hi = MAIN_BANDS[k]
            dist = lambda x: max(lo - x, 0.0, x - hi)  # noqa: E731
            row["band"] = [lo, hi]
            row["band_move"] = ("away" if dist(row["chosen"]) > dist(row["base"]) else
                                "toward" if dist(row["chosen"]) < dist(row["base"]) else "inside")
        out[k] = row
    banded = {k: v for k, v in out.items() if "band" in v}
    return {"banded": banded, "moved_3se": {k: v for k, v in out.items() if v["sign_3se"] != "0"},
            "away": [k for k, v in banded.items() if v["band_move"] == "away" and v["sign_3se"] != "0"]}


def b10_reading():
    return {"verdict": "B10 NOT EXPRESSIBLE",
            "missing": ["a sub-day time axis: a session's trials share one calendar day, so a blocked arm with the "
                        "interleaved spacing restored by filler is the blocked arm, and B10's null contrast (temporal "
                        "spaced vs massed) reads 0 by construction",
                        "discrimination built by juxtaposition in labelled study: Kang & Pashler's study trials named the "
                        "artist; in the model discrimination grows only on an uncued choice (attempt, cued False)",
                        "category-learning content (row 100): the evaluator's confusable content is three maths "
                        "components, not perceptual categories with new exemplars at test"],
            "nearest_expressible": "B5 itself (interleaved vs blocked, both on days 0 and 7): equal spacing at the day "
                                   "scale, but with retrieval practice and an announced component in the blocked arm, "
                                   "which is not Kang & Pashler's manipulation",
            "next_action": "fix-queue row 163 (evaluator) and the world build named in this study's new row"}


def report():
    _floor_ok()
    L = lab()
    res, trace = search(deadline=time.time())  # reads only: every record must exist
    assert res is not None, "the search is not finished: run go"
    ev, cur, path = res
    base = ev[BASEP]
    surface = sorted(ev.values(), key=lambda e: e["J"])
    adm = [e for e in surface if e["C1"] and e["C2"]]
    chosen = _chosen(ev, cur)
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": json.loads((OUT / "floor.json").read_text()), "trace": trace,
           "objective": "J = zB1^2 + zB2^2 + zB3^2 + zB4^2 + zB5^2 (docstring)", "base": base,
           "surface": surface, "pareto_admissible": _pareto(adm)}
    rep["grid_table"] = {f"SIM_MAX {SIM_L[i]}": {f"DISC_G {DG_L[j]}": {"B5_g": ev[(i, j)]["B5"]["g"], "zB5": ev[(i, j)]["zB5"],
                                                                      "J": ev[(i, j)]["J"], "C1": ev[(i, j)]["C1"], "C2": ev[(i, j)]["C2"]}
                                                 for j in (1, 3, 5, 7)} for i in (0, 2, 4, 6, 8)}
    tgt = {}
    for p in sorted(ev):
        tc = targets_check(L, p)
        if tc is not None:
            tgt[name(p)] = {k: tc[k] for k in ("ok", "away", "moved", "away_rows", "vs_head")}
    rep["targets_read"] = tgt
    lower_refused = [{"point": e["name"], "J": e["J"], "zB5": e["zB5"],
                      "fails": (["C1"] if not e["C1"] else []) + (["C2: " + ", ".join(e["C2_fail"])] if not e["C2"] else [])
                      + (["C3: " + ", ".join(tgt[e["name"]]["away"])] if e["name"] in tgt and not tgt[e["name"]]["ok"] else [])}
                     for e in surface if e["J"] < (ev[chosen]["J"] if chosen else base["J"]) - 1e-12]
    rep["lower_J_refused"] = [x for x in lower_refused if x["fails"]]
    # rivals
    riv = {}
    for fam, specs in (("discrimination/spacing-only", [s for s in L.meta["specs"] if s.startswith("so_s")]),
                       ("discrimination/none", [s for s in L.meta["specs"] if s.startswith("none_g")])):
        rows = {}
        for sp in specs:
            e = ka_eval(L, sp)
            if e is not None:
                rows[sp] = {"dials": L.meta["specs"][sp]["set"], "B5_g": e["B5"]["g"], "B5_g95": e["B5"]["g_95"],
                            "zB5": e["zB5"], "J": e["J"], "C2": e["C2"], "B5_practice_g": e["B5_practice"]["g"]}
        best = max(rows.items(), key=lambda kv: kv[1]["zB5"]) if rows else None
        if best is None:
            v = f"RIVAL {fam}: NOT READ"
        elif best[1]["B5_g95"][0] <= 0:
            v = f"RIVAL {fam}: B5 SIGN NOT REACHED AT ANY SETTING READ (best g {best[1]['B5_g']:+.3f}, z {best[1]['zB5']:+.2f} at {best[0]})"
        else:
            v = f"RIVAL {fam}: B5 BEST z {best[1]['zB5']:+.2f} AT {best[0]} (g {best[1]['B5_g']:+.3f})"
        riv[fam] = {"rows": rows, "verdict": v}
    bf = max(adm, key=lambda e: e["zB5"]) if adm else None
    rep["rivals"] = riv
    rep["base_form_best_admissible_B5"] = None if bf is None else {"point": bf["name"], "g": bf["B5"]["g"], "zB5": bf["zB5"]}
    # row 101
    if chosen is None:
        r101 = "ROW 101: FORM MISS ON THE DISCRIMINATION CONSTANTS"
    else:
        e = ev[chosen]
        cal = "(CALIBRATION ON SPENT SEEDS: B5 FITTED)"
        sv = f"SIM_MAX {val(chosen)[0]}, DISC_G {val(chosen)[1]}"
        r101 = (f"ROW 101: B5 REACHED AT {sv} {cal}" if e["reached"] else
                f"ROW 101: TOWARD, NOT REACHED AT {sv} {cal}: J {base['J']:.2f} -> {e['J']:.2f}; "
                f"B5 z {base['zB5']:+.2f} -> {e['zB5']:+.2f}")
    rep["row101"] = r101
    if rep["lower_J_refused"]:
        rep["row101_refused"] = "B5 REACHABLE ONLY WITH CONSTRAINTS FAILING AT " + "; ".join(
            f"{x['point']} (J {x['J']:.2f}, zB5 {x['zB5']:+.2f}: {', '.join(x['fails'])})" for x in rep["lower_J_refused"])
    if chosen is not None:
        n, t = spec_names(chosen)
        tc = targets_check(L, chosen)
        rep["chosen"] = {"name": n, "SIM_MAX": val(chosen)[0], "DISC_G": val(chosen)[1], "eval": ev[chosen],
                         "targets": {k: tc[k] for k in ("ok", "away", "moved", "vs_head")} if tc else None,
                         "main": _main_compare(L, t),
                         "disclosure": "calibration on spent seeds and spent targets: B5 (and B1-B4 through J) fitted, no "
                                       "longer held out; held out: B6, B7, B8, row 30, the 33 targets, IL1_d1 and "
                                       "patterns.main; best of a search, so its J is optimistic; SIM_MAX and DISC_G stay "
                                       "judgement constants"}
    rep["B10"] = b10_reading()
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print("floor", rep["floor"]["verdict"], "| stop", trace["stop"], "| path", trace["path"], trace.get("edge"))
    print(f"{'point':14s} {'B5 g':>6s} {'zB5':>6s} {'zB1':>6s} {'zB2':>6s} {'J':>6s} {'B7 P':>5s} {'prac g':>7s} C1 C2")
    for e in surface:
        print(f"{e['name']:14s} {e['B5']['g']:+.3f} {e['zB5']:+.2f} {e['B1']['z_from_published']:+.2f} "
              f"{e['B2']['z_from_published']:+.2f} {e['J']:6.2f} {e['B7']['p_expected']:.2f} {e['B5_practice']['g']:+.2f} "
              f"{e['C1']!s:5s} {e['C2']!s:5s} {','.join(e['C2_fail'])}")
    print("pareto (admissible):", rep["pareto_admissible"])
    for fam, r in riv.items():
        print(r["verdict"])
    print(rep["row101"])
    print(rep.get("row101_refused", ""))
    print("targets read:", json.dumps({k: (v["ok"], v["away"]) for k, v in tgt.items()}))


# ------------------------------------------------------------------------------------------------ amendment 1
A1_POINTS = [(6, 7), (8, 3), (4, 5), (6, 3)]  # s140_g1280, s200_g0080, s100_g0320, s140_g0080


def amend1(hours):
    deadline = time.time() + float(hours) * 3600
    _floor_ok()
    L = lab()
    jobs = []
    for p in A1_POINTS:
        n, t = ensure_spec(L, p)
        _preflight(L, t)
        jobs += [L.job(RD_TGT, "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]
        jobs += [L.job(RD_MAIN, "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]
    if not _run(L, jobs, deadline):
        print("INCOMPLETE (amend1): re-run amend1", flush=True)
        sys.exit(3)
    print("AMEND1 RUNS DONE", flush=True)


def amend1_report():
    _floor_ok()
    L = lab()
    rows = {}
    for p in [BASEP, (8, 7)] + A1_POINTS:
        e = evaluate_point(L, p)
        n, t = spec_names(p)
        row = {"point": n, "SIM_MAX": val(p)[0], "DISC_G": val(p)[1], "B5_g": e["B5"]["g"], "zB5": e["zB5"], "J": e["J"],
               "zB1": e["B1"]["z_from_published"], "B6_novice": e["B6_novice"]["verdict"], "B6_reversal": e["B6_reversal"]["verdict"],
               "B6_novice_g": e["B6_novice"]["g"], "B7_g": e["B7"]["g"], "W": e["W"], "C1": e["C1"], "C2": e["C2"],
               "B5_practice_g": e["B5_practice"]["g"]}
        if p != BASEP:
            tc = targets_check(L, p)
            m = _main_compare(L, t)
            il = m["banded"]["IL1_d1"]
            row.update({"C3": tc["ok"], "targets_away": tc["away"], "targets_moved": tc["moved"],
                        "IL1_d1": il["chosen"], "IL1_d1_change": il["change"], "IL1_d1_se": il["se"],
                        "main_banded_away": m["away"], "IL1_d30": m["moved_3se"].get("IL1_d30", {}).get("chosen")})
            il_ok = 0.20 <= il["chosen"] <= 0.70 or not (il["band_move"] == "away" and il["sign_3se"] != "0")
            row["recommendable"] = bool(e["C1"] and e["C2"] and tc["ok"] and il_ok and not [k for k in m["away"] if k != "IL1_d1"]
                                        and e["B6_novice"]["verdict"] == "PASS" and e["B6_reversal"]["verdict"] == "PASS")
        else:
            a = {r["seed"]: r["stats"]["all"] for r in L.load(RD_MAIN, "edit", "TBASE", TGT_SEEDS, strict=True)}
            row["IL1_d1"] = sum(a[s]["IL1_d1"] for s in a) / len(a)
        rows[n] = row
    base = rows[name(BASEP)]
    rec = [r for r in rows.values() if r.get("recommendable") and r["J"] < base["J"] - DELTA]
    best = min(rec, key=lambda r: r["J"]) if rec else None
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS; AMENDMENT 1", "rows": rows}
    out["verdict"] = (f"AMENDMENT 1: RECOMMEND {best['point']} (B5 z {best['zB5']:+.2f}; CALIBRATION ON SPENT SEEDS, IL1_d1 "
                      f"AND B6 USED AS CONSTRAINTS AFTER A LOOK)" if best else "AMENDMENT 1: RECOMMEND BASE (no recommendable point lowers J)")
    if not best or abs(best["zB5"]) > 1:
        out["conflict"] = ("B5 AND IL1_d1 CONFLICT ON THE DISCRIMINATION CONSTANTS: " + "; ".join(
            f"{r['point']} B5 g {r['B5_g']:+.3f} (z {r['zB5']:+.2f}), IL1_d1 {r['IL1_d1']:.3f}"
            for r in sorted(rows.values(), key=lambda r: r["B5_g"])))
    (OUT / "amend1.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    for r in sorted(rows.values(), key=lambda r: r["B5_g"]):
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    print(out["verdict"])
    print(out.get("conflict", ""))


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 1.8), "report": report,
     "amend1": lambda: amend1(sys.argv[2] if len(sys.argv) > 2 else 1.8), "amend1_report": amend1_report}[sys.argv[1]]()
