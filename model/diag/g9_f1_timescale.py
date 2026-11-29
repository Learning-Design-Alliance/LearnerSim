"""
Row 58: G9 F1's time scale and reading, with the evaluator's restudy faults fixed first, on a CLONE of the simulator.
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a
calibration, and no constant is adopted. This docstring is the pre-registration; it was committed before any run.

WHAT IS UNDER TEST. G9's F1 (storage vs retrieval strength, diag/g9_memory.py, out/g9/) is the only memory form that
moved the testing effect (B1), spacing (B2) and pretesting (B7) toward their published signs together, but too
weakly: B1 stays at the wrong sign at 7 days, and B2 far below its size. The G9 diagnosis (out/g9/diagnose.json,
exploratory, seed 0) gave three reasons, each a judgement in F1's mapping rather than in its constants:
  - one simulated event is mapped to one Roediger & Karpicke 5-minute period, so a 12-pass restudy block (about 3
    simulated minutes) builds storage 9.7 at low retrieval strength and keeps 75% of its labile gain at a week,
    against 82% for retrieval;
  - R, the retrieval strength that sets each storage increment, is the attempt's p on the WHOLE component, which
    barely falls over a week because the labile part is small beside prior theta, so a spaced second session gains
    little more storage than a massed one (why B2 cannot reach size);
  - the evaluator's design faults (restudy cannot quit, costs no effort or time) carry about half of B1's gap.
Readouts that informed this work: out/g9/report.json and diagnose.json (B1's arms under F1 at seed 0) chose the three
directions below. No readout sets any constant: every number in the rules comes from the sources named.

PINNED FILES ARE NOT EDITED. The machinery is lab/clone_lab.py. `setup` freezes head/ and edit/ at HEAD, applies
diag/known_answers_fix.patch (its flags all stay off), g9_memory's shared level and F1 block exactly as committed
(g9_memory.form_edits([1])), then this script's edits (EDITS below), each an exact-anchor replacement behind a flag
that is off by default. Scratch: $G9F1_SCRATCH (default shared/paths scratch_root()/g9f1); per-job records are deleted
after collation. One worker at nice 10, one BLAS thread. Seeds: spent only (0-5 readouts, 0-3 targets).

STEP 1, THE DESIGN FAULTS (their own harness flag, evaluate.R58_DESIGN_FIX, default off). A restudy block in the
evaluator (design (a)'s massed_restudy, B1's restudy, B7's extended_study) now
  - takes time: each pass adds attempt()'s base time, RT_BASE x (0.6 + 0.4 sigmoid(1.5 + effort)) (known-answers'
    restudy time, on the learners still studying);
  - costs effort: each pass's gain is scaled by attempt()'s effort and fatigue weight, sigmoid(1.5 + effort - .05
    slot), one slot per pass (row 30's E2);
  - can quit: after each pass a learner still studying quits the block with probability quit_chance(learner) x (1 -
    p), p = the noise-free chance the same learner would answer a retrieval item on the component now (sigmoid of
    ability minus the component's mean item difficulty). So restudy faces the quitting hazard a retrieval attempt by
    the same learner would face (judgement: restudy has no failures of its own; quitting after a failure is how the
    world's retrieval learners quit). It draws from b.rng, only when the flag is on.
Retrieval's quitting is left as it is (the published dose is NOT delivered: this is the in-world fix; C0q/F1q in
out/g9 already show the no-quitting reading). DF = this flag alone; F1d = F1 + DF.

STEP 2, THE F1 VARIANTS (world.py constants, default off; off is F1 as committed). F1's constants rule is kept
unchanged (T1 3.49 days, A_S 1, A_R 20.0, from Roediger & Karpicke 2006, 10.1111/j.1467-9280.2006.01693.x, Exp 2).
Each variant changes only F1's time scale or its reading of R, by a rule written here before any run:
  (a) EVENT-TO-PERIOD MAPPING, G9_F1_BLOCK = 20. R&K's unit is a 5-minute period (300 s). The simulator's time per
      attempt is RT_BASE + RT_PER_ELEM x ~3.7 elements = 4 + 3 x 3.7 = about 15 s (g9_memory's F2 seconds per event,
      the same judgement, pre-registered there). So one period holds 300 / 15 = 20 events, and an attempt or a
      restudy pass adds 1/20 of a period's storage, A (1 - R) / 20. A lesson stays one period per component (it is a
      teacher-led exposure, read as one R&K study period: judgement, unchanged from F1). To tell restudy from a
      lesson, the level's restudy wrapper passes a study kind 3, which every form reads as a study (F1 committed is
      unchanged by it).
  (b) STORAGE SATURATING WITHIN A SESSION, G9_F1_SESS = 4. One event stays one period (F1's mapping), but per
      learner, component and calendar day only the first 4 events add storage. Basis: R&K's sessions held 4
      periods, which is all the rule is calibrated on; beyond it, Rohrer & Taylor 2006 (10.1002/acp.1266, checked
      against Crossref 16 Nov: "The effects of overlearning and distributed practise on the retention of mathematics
      knowledge", first author Rohrer, 2006) found 9 vs 3 massed problems in one session no different at 1 and 4
      weeks. That source is also behind B3's null (R&T 2007, same group, 4 vs 2 massed), so B3 is NOT held out for
      (b) (flagged).
  (c) R READ ON THE LABILE TRACE, G9_F1_RTRACE = True. The storage increment's R becomes the trace's own retrieval
      strength: 0 if the trace has had no event (R&K's first study of new material, as in the rule), else RBAR x ret,
      RBAR = .75, the rule's own R for a period of material at full retrievability (R&K's 5-minute recall, .71-.83).
      Within a session ret is 1, so later periods are at .75 exactly as the rule assumed; after a week ret has
      fallen by the law, so a spaced second session adds more storage than a massed one. Event kinds (success /
      failure / study) still come from the attempt.
  Combinations: (a)+(c) and (b)+(c) ((a) and (b) are rival time scales, not combined).
  Configurations (battery and row 30): base (HEAD), F1 (committed), DF, F1d, and Va, Vb, Vc, Vac, Vbc = F1d + the
  variant. Targets: the variant's world constants alone (the 33 targets never run the evaluator's restudy).

CIRCULARITY GUARD. F1's constants come from R&K 2006, whose estimate is inside B1's published size (Rowland 2014,
Adesope 2017): B1's size is partly built in (as in G9) and B1 is NOT a held-out check. HELD OUT: B2 (spacing, R&T
2007), B7 (pretesting, Richland 2009), and row 30's readout at 7 and 30 days (design (a)'s massed arms; RK D and A
at 30 days). B3 is held out except for (b); B4, B5, B6 and B8 are side readouts. No variant constant was chosen by
looking at any readout of this script.

FLOORS (no variant number is read unless both pass):
  N0  flags off (G9 0, R58_DESIGN_FIX off, every G9_F1_* off): edit/ reproduces head/ bit for bit (clone_lab digest)
      on the battery, row 30 and the 33-target readout, seed 0.
  N1  F1 as committed (G9 1, the new flags off) reproduces out/g9/report.json: every battery contrast's per-seed D
      for base and F1, and row 30's RK D at every delay for base and F1, to 1e-12.
  Otherwise "FLOOR FAIL: NOT READ".

READOUTS. BAT: known_answers' battery (B1-B8; B9 excluded, row 57) via g9_memory.battery_readout, N 400, seeds 0-5.
R30: row 30's design (a) RK and A schedules, N 400, seeds 0-5. TGT: clone_lab's 33 C2 targets, N 1500, seeds 0-3.

REPORTING (PLAYBOOK 12.5: uncertainties carried, graded). Per configuration and contrast: D and g with 95% intervals
(t over seeds), P(expected sign) (for a null, P(|g| <= .2)), z from the published size (known_answers.PUBLISHED),
the verdict string. Gap measures as in G9: Z = sum |z| over B1-B5; W = sum (1 - P) over B1, B2, B3, B4, B5,
B6_novice, B6_reversal, B7, B8. Reference pairs: DF vs base (the design fix alone), F1d vs DF, each variant vs F1d
(what it adds to committed F1) with Z and W also against DF. Paired change per contrast with its seed SE, DIRECTION
"toward" / "away" / "no clear move" at 2 SE (g9_memory's rule).
Verdicts (fixed here):
  B1 at 7 days: "B1 SIGN AND SIZE" if g's 95% interval is above 0 and |z| <= 1; "B1 SIGN, SIZE SHORT" if above 0 and
    z < -1; "B1 SIGN, SIZE OVER" if above 0 and z > 1; "B1 SIGN NOT REACHED" otherwise.
  Row 30 (each config): R.readout's sign-pattern verdict; RK g at 7 and 30 days with z from g .5 (oriented).
  Held out (each variant vs F1d): B2 and B7 by direction; row 30 RK D at 7 and at 30 days "toward" if it falls by more
    than 2 paired SE (testing gains), "away" if it rises by more. "HELD OUT: ALL TOWARD" if all four are toward,
    else "HELD OUT: <n> TOWARD, <m> AWAY, <k> NO CLEAR MOVE".
  Gap: "NARROWS THE GAP" (Z and W both fall against F1d), "WIDENS THE GAP" (both rise), "MIXED".
  Collateral: "NULLS HOLD" if B3 and B4 still pass and B8 is not "+", else "COLLATERAL: <list>".
  RECOMMENDED VARIANT: among the variants with no held-out check moving away, the one with the lowest Z on the
    fixed design (W beside it, side effects beside it, not a gate); if every variant has a held-out check moving
    away, the lowest Z, said so.
SIDE EFFECTS: clone_lab.target_side_effects per variant's world constants (head base vs edit, seeds 0-3, N 1500):
keys moved beyond one head seed SD, with sign and band direction; reported as the re-tuning implied, not refused.

    python3 diag/g9_f1_timescale.py setup     # freeze the clone, apply the patches and edits, bind the specs
    python3 diag/g9_f1_timescale.py floor     # N0, N1 -> out/g9-f1/floor.json
    python3 diag/g9_f1_timescale.py run       # battery and row 30 for every configuration
    python3 diag/g9_f1_timescale.py targets   # side effects -> out/g9-f1/targets-<variant>.json
    python3 diag/g9_f1_timescale.py report    # out/g9-f1/report.json
    python3 diag/g9_f1_timescale.py patch     # diag/g9_f1_<best>.patch (world side, applies to HEAD alone) and
                                              # diag/g9_f1_design_fix.patch (evaluator, applies after known_answers_fix)
    python3 diag/g9_f1_timescale.py clean     # delete per-job records after collation
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(HERE))
import g9_memory as GM  # noqa: E402
from clone_lab import Lab, Readout, row30_schedules, WMREL  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("G9F1_SCRATCH") or (_paths.scratch_root() / "g9f1"))
OUT = HERE / "out" / "g9-f1"
SEEDS = [0, 1, 2, 3, 4, 5]
WORKERS = 1
PYPATH = GM.PYPATH

# ------------------------------------------------------------------------------------------------ the rules
RK_PERIOD_S = 300.0  # R&K 2006: 5-minute periods
SEC_PER_EVENT = GM.F2["ev_s"]  # 15 s: RT_BASE 4 + RT_PER_ELEM 3 x ~3.7 elements (g9_memory's F2 judgement)
BLOCK = int(round(RK_PERIOD_S / SEC_PER_EVENT))  # (a) 20 events per period
SESS = 4  # (b) R&K's periods per session
RBAR = GM.RBAR  # (c) .75, the rule's own R for a period at full retrievability

# ------------------------------------------------------------------------------------------------ the clone edits
CONST = (
    "# G9 F1 time scale and reading (diag/g9_f1_timescale.py, row 58; NOT REGISTERED, 0/False = off = F1 as committed)\n"
    "G9_F1_BLOCK = 0  # (a) events per R&K 5-minute period for an attempt or restudy pass (0: one event is one period)\n"
    "G9_F1_SESS = 0  # (b) events per learner, component and day that add storage (0: no cap)\n"
    "G9_F1_RTRACE = False  # (c) an event's R read on the trace: 0 before its first event, else G9_F1_RBAR x ret\n"
    f"G9_F1_RBAR = {RBAR!r}  # (c) the constants rule's R for a period at full retrievability (R&K 5-minute recall)\n")

F1_EVENT_OLD = (
    "def _g9_f1_event(w, i, k, kind, R, cal):\n"
    "    np.add.at(w.g9_ss, (i, k), np.where(kind == 1, G9_AR, G9_AS) * np.clip(1 - R, 0, 1))\n"
    "    w.g9_tev[i, k] = cal\n"
    "    return np.ones(len(i))\n")
F1_EVENT_NEW = (
    "def _g9_f1_event(w, i, k, kind, R, cal):\n"
    "    if G9_F1_BLOCK or G9_F1_SESS or G9_F1_RTRACE:\n"
    "        R, wt = _g9_f1_scale(w, i, k, kind, R, cal)\n"
    "        np.add.at(w.g9_ss, (i, k), wt * np.where(kind == 1, G9_AR, G9_AS) * np.clip(1 - R, 0, 1))\n"
    "    else:\n"
    "        np.add.at(w.g9_ss, (i, k), np.where(kind == 1, G9_AR, G9_AS) * np.clip(1 - R, 0, 1))\n"
    "    w.g9_tev[i, k] = cal\n"
    "    return np.ones(len(i))\n"
    "\n"
    "\n"
    "def _g9_f1_scale(w, i, k, kind, R, cal):\n"
    "    \"\"\"Row 58 (diag/g9_f1_timescale.py): (c) R on the trace; (a) an attempt or restudy pass (kind 0, 1, 3) adds\n"
    "    1 / G9_F1_BLOCK of a period's storage, a lesson (kind 2) one period; (b) only the first G9_F1_SESS events per\n"
    "    learner, component and day add storage (repeated pairs within one call are counted as one).\"\"\"\n"
    "    if getattr(w, 'g9_seen', None) is None:\n"
    "        w.g9_seen, w.g9_nday = np.zeros(w.theta.shape, bool), np.zeros(w.theta.shape)\n"
    "        w.g9_dday = np.full(w.theta.shape, -1)\n"
    "    if G9_F1_RTRACE:\n"
    "        R = np.where(w.g9_seen[i, k], G9_F1_RBAR * w.g9_ret[i, k], 0.0)\n"
    "    w.g9_seen[i, k] = True\n"
    "    wt = np.where(kind == 2, 1.0, 1.0 / G9_F1_BLOCK) if G9_F1_BLOCK else np.ones(len(i))\n"
    "    if G9_F1_SESS:\n"
    "        new = w.g9_dday[i, k] != cal\n"
    "        w.g9_nday[i[new], k[new]] = 0\n"
    "        w.g9_dday[i, k] = cal\n"
    "        wt = wt * (w.g9_nday[i, k] < G9_F1_SESS)\n"
    "        np.add.at(w.g9_nday, (i, k), 1)\n"
    "    return R, wt\n")

WORLD_EDITS = [
    ("world.py", "GOAL_SCALE = 0.3  # v5b2", CONST + "GOAL_SCALE = 0.3  # v5b2"),
    ("world.py", "def _g9_study(w: World, th0):\n", "def _g9_study(w: World, th0, g9_kind=2):\n"),
    ("world.py", "    _g9_event(w, i, k, np.full(len(i), 2), R, cal)\n",
     "    _g9_event(w, i, k, np.full(len(i), g9_kind), R, cal)\n"),
    ("world.py", "def _g9_wrap(fn):\n", "def _g9_wrap(fn, g9_kind=2):\n"),
    ("world.py", "        _g9_study(w, th0)\n        return r\n", "        _g9_study(w, th0, g9_kind)\n        return r\n"),
    ("world.py", "_g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy)  # noqa: F811\n",
     "_g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy, 3)  # noqa: F811 (3: a restudy pass)\n"),
    ("world.py", F1_EVENT_OLD, F1_EVENT_NEW),
]

DF_EDITS = [
    ("evaluator/evaluate.py",
     "R30_RESTUDY_TIME = False  # known-answers: a restudy pass takes attempt()'s base time (off = HEAD)\n",
     "R30_RESTUDY_TIME = False  # known-answers: a restudy pass takes attempt()'s base time (off = HEAD)\n"
     "R58_DESIGN_FIX = False  # diag/g9_f1_timescale.py: restudy takes time, pays effort, can quit (off = HEAD)\n"),
    ("evaluator/evaluate.py",
     "def practice(W, b, op, targets, tau, acc, hrng, hi, gslot) -> np.ndarray:\n",
     "def _restudy_fixed(W, b, op, targets, tau, acc, gslot) -> np.ndarray:\n"
     "    \"\"\"A restudy block with the design faults fixed (row 58). Each pass takes attempt()'s base time and pays its\n"
     "    effort and fatigue weight (one slot), on the learners still studying; after it a learner quits the block with\n"
     "    quit_chance x the chance they would fail a retrieval item on the component now (noise-free), the hazard a\n"
     "    retrieval attempt would carry (judgement). Returns the learners who quit.\"\"\"\n"
     "    stopped = np.zeros(W.N_LEARNERS, bool)\n"
     "    dbar = b.delta_item[:W.K * W.ITEMS_PER_COMP].reshape(W.K, W.ITEMS_PER_COMP).mean(1)\n"
     "    for _ in range(op[\"attempts_per_skill\"]):\n"
     "        for k in targets:\n"
     "            idx = np.flatnonzero(~stopped)\n"
     "            if not len(idx):\n"
     "                return stopped\n"
     "            WA.restudy(W, b, idx, k, scale=1 / (1 + np.exp(-(1.5 + tau[idx] - 0.05 * gslot[0]))))\n"
     "            gslot[0] += 1\n"
     "            acc[\"rt\"][idx] += W.RT_BASE * (0.6 + 0.4 / (1 + np.exp(-(1.5 + tau[idx]))))\n"
     "            p = 1 / (1 + np.exp(-(W.ability(b.theta[idx, k]) - dbar[k])))\n"
     "            stopped[idx[b.rng.random(len(idx)) < W.quit_chance(b, idx, W.MATHS) * (1 - p)]] = True\n"
     "    return stopped\n"
     "\n"
     "\n"
     "def practice(W, b, op, targets, tau, acc, hrng, hi, gslot) -> np.ndarray:\n"),
    ("evaluator/evaluate.py",
     "    if op[\"activity\"] == \"restudy\":\n        for _ in range(op[\"attempts_per_skill\"]):\n",
     "    if op[\"activity\"] == \"restudy\" and R58_DESIGN_FIX:\n"
     "        return _restudy_fixed(W, b, op, targets, tau, acc, gslot)\n"
     "    if op[\"activity\"] == \"restudy\":\n        for _ in range(op[\"attempts_per_skill\"]):\n"),
]

# ------------------------------------------------------------------------------------------------ specs
DF = {"evaluate.R58_DESIGN_FIX": True}
VARS = {"Va": {"G9_F1_BLOCK": BLOCK}, "Vb": {"G9_F1_SESS": SESS}, "Vc": {"G9_F1_RTRACE": True},
        "Vac": {"G9_F1_BLOCK": BLOCK, "G9_F1_RTRACE": True}, "Vbc": {"G9_F1_SESS": SESS, "G9_F1_RTRACE": True}}
SPECS = {"F1": {"set": {"G9": 1}}, "DF": {"harness": dict(DF)}, "F1d": {"set": {"G9": 1}, "harness": dict(DF)}}
for _v, _s in VARS.items():
    SPECS[_v] = {"set": {"G9": 1, **_s}, "harness": dict(DF)}
    SPECS[f"T{_v}"] = {"set": {"G9": 1, **_s}}  # targets: world constants only
CFGS = ["base", "F1", "DF", "F1d", *VARS]
REF = {"DF": "base", "F1d": "DF", **{v: "F1d" for v in VARS}}
RD_BAT, RD_R30, RD_TGT = GM.RD_BAT, GM.RD_R30, GM.RD_TGT
JUDGED, SIZED = GM.JUDGED, GM.SIZED
HELD = ["B2", "B7", "RK7", "RK30"]


def lab():
    return Lab(SCR / "lab")


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(HERE / "known_answers_fix.patch", label="known_answers_fix.patch (flags off)")
    L.apply_edits(GM.form_edits([1]), label="g9 shared + F1 (as committed)")
    L.apply_edits(WORLD_EDITS, label="row 58 F1 variants (flags off)")
    L.apply_edits(DF_EDITS, label="row 58 design fix (flag off)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def recs(L, rd, cfg, seeds=SEEDS):
    return [{"seed": r["seed"], "summary": r["stats"]} for r in L.load(rd, "edit", cfg, seeds)]


# ------------------------------------------------------------------------------------------------ floors
def floor():
    KA, R = GM._ka()
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    out = {"N0": {}, "N1": {}}
    for rd in (RD_BAT, RD_R30, RD_TGT):
        L.run([L.job(rd, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")], workers=WORKERS)
        h, e = (L.load(rd, t, "base", [0]) for t in ("head", "edit"))
        assert h and e, "null-check jobs failed"
        out["N0"][rd.name] = {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}
    L.run([L.job(rd, "edit", c, s, pythonpath=PYPATH) for rd in (RD_BAT, RD_R30) for c in ("base", "F1") for s in SEEDS],
          workers=WORKERS)
    g9 = json.loads((HERE / "out" / "g9" / "report.json").read_text())
    worst = 0.0
    for c in ("base", "F1"):
        rr = recs(L, RD_BAT, c)
        for ct in KA.CONTRASTS:
            if ct[1] == "B9":
                continue
            mine = KA.contrast(rr, ct)["per_seed"]
            worst = max(worst, max(abs(a - b) for a, b in zip(mine, g9["battery"][c][ct[0]]["per_seed"])))
        rd = R.readout(recs(L, RD_R30, c))
        for k in ("immediate", "delayed_2", "delayed_7", "delayed_30"):
            worst = max(worst, abs(rd["RK"][k]["D"] - g9["row30"][c]["readout"]["RK"][k]["D"]))
    out["N1"] = {"max_abs_diff": worst, "reproduces": worst <= 1e-12}
    ok = all(v["identical"] for v in out["N0"].values()) and out["N1"]["reproduces"]
    out["verdict"] = "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v["identical"] for k, v in out["N0"].items()}), out["N1"], out["verdict"])


def _floor_ok():
    assert json.loads((OUT / "floor.json").read_text())["verdict"] == "FLOOR PASS", "floor did not pass: nothing is read"


def run(cfgs=None):
    _floor_ok()
    L = lab()
    cfgs = cfgs or CFGS
    L.run([L.job(rd, "edit", c, s, pythonpath=PYPATH) for c in cfgs for rd in (RD_BAT, RD_R30) for s in SEEDS],
          workers=WORKERS)


def targets(vs=None):
    _floor_ok()
    L = lab()
    for v in vs or list(VARS):
        rep = L.target_side_effects(f"T{v}", workers=WORKERS)
        (OUT / f"targets-{v}.json").write_text(json.dumps(rep, indent=1) + "\n")
        print(v, "moved:", rep["moved_beyond_seed_sd"], "away:", rep["moved_away_from_band"])


# ------------------------------------------------------------------------------------------------ report
def b1_verdict(u):
    if u["g_95"][0] <= 0:
        return "B1 SIGN NOT REACHED"
    z = u["z_from_published"]
    return "B1 SIGN AND SIZE" if abs(z) <= 1 else ("B1 SIGN, SIZE SHORT" if z < -1 else "B1 SIGN, SIZE OVER")


def _direction(exp, ch, se, g, g_ref):
    if exp == "null":
        return ("toward" if abs(g) < abs(g_ref) and abs(ch) > 2 * se else
                "away" if abs(g) > abs(g_ref) and abs(ch) > 2 * se else "no clear move")
    s = 1 if exp in ("+",) else -1
    return "toward" if s * ch > 2 * se else ("away" if s * ch < -2 * se else "no clear move")


def report():
    import numpy as np
    KA, R = GM._ka()
    L = lab()
    _floor_ok()
    rep = {"label": "development evidence on spent seeds and targets; graded per PLAYBOOK 12.5",
           "floor": "FLOOR PASS", "rules": {"BLOCK": BLOCK, "SESS": SESS, "RBAR": RBAR, "F1": GM.F1},
           "battery": {}, "moves": {}, "gap": {}, "verdicts": {}, "row30": {}, "held_out": {}}
    tab = {}
    for cfg in CFGS:
        rr = recs(L, RD_BAT, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        tab[cfg] = {}
        for c in KA.CONTRASTS:
            if c[1] == "B9":
                continue
            r = KA.contrast(rr, c)
            u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED.get(c[0]))
            u.update({"verdict": r["verdict"], "sign": r["sign"], "per_seed": r["per_seed"]})
            tab[cfg][c[0]] = u
        tab[cfg]["B1"]["b1_verdict"] = b1_verdict(tab[cfg]["B1"])
    rep["battery"] = tab
    Zs = {c: sum(abs(tab[c][x]["z_from_published"]) for x in SIZED) for c in CFGS}
    Ws = {c: sum(1 - tab[c][x]["p_expected"] for x in JUDGED) for c in CFGS}
    for cfg, ref in REF.items():
        mv = {}
        for c in KA.CONTRASTS:
            cid, exp = c[0], c[6]
            if cid not in JUDGED:
                continue
            a, b = tab[cfg][cid], tab[ref][cid]
            d = np.array(a["per_seed"]) - np.array(b["per_seed"])
            se = float(d.std(ddof=1) / np.sqrt(len(d)))
            mv[cid] = {"change_D": float(d.mean()), "se": se, "g_ref": b["g"], "g": a["g"],
                       "direction": _direction(exp if exp != "-or0" else "-", float(d.mean()), se, a["g"], b["g"])}
        rep["moves"][cfg] = mv
        rep["gap"][cfg] = {"Z": Zs[cfg], "W": Ws[cfg], "ref": ref, "Z_ref": Zs[ref], "W_ref": Ws[ref],
                           "Z_DF": Zs["DF"], "W_DF": Ws["DF"]}
        gv = ("NARROWS THE GAP" if Zs[cfg] < Zs[ref] and Ws[cfg] < Ws[ref] else
              "WIDENS THE GAP" if Zs[cfg] > Zs[ref] and Ws[cfg] > Ws[ref] else "MIXED")
        col = [c for c in ("B3", "B4") if tab[cfg][c]["verdict"] != "PASS"] + (
            ["B8"] if tab[cfg]["B8"]["verdict"] != "PASS" else [])
        rep["verdicts"][cfg] = {"gap": gv, "collateral": "NULLS HOLD" if not col else f"COLLATERAL: {', '.join(col)}",
                                "B1": tab[cfg]["B1"]["b1_verdict"]}
    pub = KA.PUBLISHED["B1"]
    pubrk = (-pub[0], pub[1], pub[2], pub[3] + "; oriented restudy - retrieval")
    r30, rr30 = {}, {}
    for cfg in CFGS:
        rr = recs(L, RD_R30, cfg)
        assert len(rr) == len(SEEDS), (cfg, len(rr))
        rr30[cfg] = rr
        rd = R.readout(rr)
        e = {"readout": rd, "verdict": rd["verdict"]}
        for k, lab_ in (("delayed_7", "RK7"), ("delayed_30", "RK30")):
            x = rd["RK"][k]
            se_g = abs(x["se"] * x["g"] / x["D"]) if x["D"] else float("nan")
            e[lab_] = KA.unc(x["D"], x["se"], x["g"], se_g, len(rr), "-", pubrk)
        r30[cfg] = e
    for cfg, ref in REF.items():
        for k, lab_ in (("delayed_7", "RK7"), ("delayed_30", "RK30")):
            c = KA.paired(rr30[cfg], rr30[ref], "RK", "D", k)
            c["direction"] = ("toward" if c["change"] < -2 * c["se"] else "away" if c["change"] > 2 * c["se"]
                              else "no clear move")
            r30[cfg][f"change_{lab_}"] = c
    rep["row30"] = r30
    for v in VARS:
        d = {"B2": rep["moves"][v]["B2"]["direction"], "B7": rep["moves"][v]["B7"]["direction"],
             "RK7": r30[v]["change_RK7"]["direction"], "RK30": r30[v]["change_RK30"]["direction"]}
        n = {x: sum(1 for y in d.values() if y == x) for x in ("toward", "away", "no clear move")}
        d["verdict"] = ("HELD OUT: ALL TOWARD" if n["toward"] == 4 else
                        f"HELD OUT: {n['toward']} TOWARD, {n['away']} AWAY, {n['no clear move']} NO CLEAR MOVE")
        d["n_away"] = n["away"]
        rep["held_out"][v] = d
    clean = [v for v in VARS if rep["held_out"][v]["n_away"] == 0]
    pool = clean or list(VARS)
    best = min(pool, key=lambda v: (Zs[v], Ws[v]))
    rep["recommended"] = {"variant": best, "Z": Zs[best], "W": Ws[best],
                          "note": "lowest Z among variants with no held-out check moving away" if clean else
                          "every variant has a held-out check moving away: lowest Z"}
    for v in VARS:
        p = OUT / f"targets-{v}.json"
        if p.exists():
            t = json.loads(p.read_text())
            rep.setdefault("targets", {})[v] = {k: t.get(k) for k in ("moved_beyond_seed_sd", "moved_away_from_band",
                                                                      "identical_keys", "n_keys")}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for cfg, t in tab.items():
        print(f"--- {cfg}  Z {Zs[cfg]:.2f} W {Ws[cfg]:.2f}  {rep['verdicts'].get(cfg, '')}")
        for cid, u in t.items():
            z = f" z {u['z_from_published']:+.2f}" if "z_from_published" in u else ""
            print(f"  {cid:12s} g {u['g']:+.3f} [{u['g_95'][0]:+.3f},{u['g_95'][1]:+.3f}] P {u['p_expected']:.2f}{z} {u['verdict']}")
    for cfg, e in r30.items():
        rk = e["readout"]["RK"]
        print(cfg, " ".join(f"{rk[c]['D']:+.4f}{rk[c]['sign']}" for c in ("immediate", "delayed_2", "delayed_7", "delayed_30")),
              f"A30 {e['readout']['A']['delayed_30']['D']:+.4f} g7 {e['RK7']['g']:+.3f} z7 {e['RK7']['z_from_published']:+.2f}"
              f" g30 {e['RK30']['g']:+.3f}", e["verdict"],
              {k: e[k]["direction"] for k in ("change_RK7", "change_RK30") if k in e})
    print(json.dumps(rep["held_out"], indent=0), rep["recommended"])


# ------------------------------------------------------------------------------------------------ patches
def patch(best=None):
    import tempfile
    best = best or json.loads((OUT / "report.json").read_text())["recommended"]["variant"]
    out = {"recommended": best, "settings": VARS[best]}
    with tempfile.TemporaryDirectory(dir=SCR) as td:
        L = Lab(Path(td) / "p")
        L.freeze(files=[f"{WMREL}/world.py", f"{WMREL}/evaluator/workarounds.py"])
        L.apply_edits(GM.form_edits([1]) + WORLD_EDITS, label="g9 F1 + row 58 variants")
        out["world"] = L.export_patch(HERE / "g9_f1_timescale.patch")
        L2 = Lab(Path(td) / "d")
        L2.freeze(files=[f"{WMREL}/world.py", f"{WMREL}/evaluator/workarounds.py", f"{WMREL}/evaluator/evaluate.py"])
        L2.apply_patch(HERE / "known_answers_fix.patch")
        snap = Path(td) / "kaf"
        shutil.copytree(L2.dir / "edit", snap)
        L2.apply_edits(DF_EDITS, label="row 58 design fix")
        f = f"{WMREL}/evaluator/evaluate.py"
        r = subprocess.run(["diff", "-u", f"{snap}/{f}", f"{L2.dir}/edit/{f}"], capture_output=True, text=True)
        assert r.returncode == 1, r.stderr
        lines = r.stdout.splitlines(keepends=True)
        lines[0], lines[1] = f"--- a/{f}\n", f"+++ b/{f}\n"
        (HERE / "g9_f1_design_fix.patch").write_text("".join(lines))
        chk = subprocess.run(["git", "apply", "--check", "--unsafe-paths", str(HERE / "g9_f1_design_fix.patch")],
                             cwd=snap, capture_output=True, text=True)
        out["design_fix"] = {"applies_after_known_answers_fix": chk.returncode == 0, "error": chk.stderr.strip() or None}
    (OUT / "patches.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def clean():
    shutil.rmtree(SCR / "lab" / "runs", ignore_errors=True)
    shutil.rmtree(SCR / "lab" / "queue", ignore_errors=True)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    args = sys.argv[2:] or None
    fn = {"setup": setup, "floor": floor, "report": report, "clean": clean}
    if cmd in fn:
        fn[cmd]()
    elif cmd == "run":
        run(args)
    elif cmd == "targets":
        targets(args)
    elif cmd == "patch":
        patch(args[0] if args else None)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
