"""
Discriminating-design search for the rival attribution/error-run-quitting (fix-queue row 88; PLAYBOOK 12.3 stage 5,
small). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: no constant, target, band or registry changes;
no pinned file is edited (world.py and the evaluator are read in a frozen clone). This docstring is the
pre-registration; it was committed before any job of this script ran.

ASKED. The rival (Q_AB 0: no attribution term in the after-failure quit rule; Q_RUN .161: an error-run step near
the stopping-hazard study's measured odds ratio) moved no target or known answer at 3 SE alone and changed the
size, not the sign, of one design comparison: E3 (design a, massed restudy minus massed practice at 30 days) x0.81
(change -.015, SE .004). The joint fit (row 146) reads it CANNOT TELL. Row 88: search evaluator designs where quitting
by error runs could change the size or the sign of advice, so a design (and, from it, a statistic) can separate
attribution-driven from error-run quitting. Row 12's measured quitting curve (diag/quit_curve.py, another agent, being
built now; read, not edited) replaces the base's error-run term Q_RUN x err_run (.5 per failure, without limit) by one
step of .181 from the second failure: after it lands, the rival differs from the base mainly by Q_AB, and this search is
rerun on that base (a next action, not done here).

THE DESIGN SPACE (6 variants of design a-spaced-retrieval, compiled by evaluator/compile.py from a modified spec; the
population, content and checks as written; quitting is the world's rule after each failure, evaluate.practice):
  session length L in {8, 12, 24} attempts per skill: massed_practice and massed_restudy one session of L; spaced_retrieval
      four sessions (days 0, 2, 7, 14) of L/4 (2, 3, 6). L 12 is design a as written.
  hints in {on, off}: off is the evaluator's hints switch (HELP_PROP 0 for the call; help_ok stays True, so gaming,
      rapid guessing, attribution and quitting run): with no help after an error, error runs lengthen, which is where
      the two quit rules differ most. (No lever gives feedback on an error run itself: feedback.none and an error-run
      message are holes, levers.yaml no-feedback-off; queued, not built.)
  Variant names: L8-on, L12-on (= design a), L24-on, L8-off, L12-off, L24-off.
READOUT QDS (custom, one job per spec and seed): config R5 (the EVA config, emulator_v2.R5), N 400; one warm world to
the design's start (year 2, school day 181), every variant's three arms on branches of it (clone_lab.readout_design's
procedure, run_arm unchanged). Per variant, whole cohort (design a's analysis subset is all learners):
  C_rs  massed_restudy minus massed_practice, mean check at 30 days      (E3's comparison)
  C_sp  spaced_retrieval minus massed_practice, mean check at 30 days    (E1's)
  Q_mp  completion of massed_practice (share of learner-sessions not ended by quitting)
SPECS: base; rival {Q_AB 0, Q_RUN .161} (rival_screen.RIVALS, exactly); PLANT_QRUN {Q_RUN 1.5} (three times the base's
error-run term: a known quitting effect that grows with errors); PLANT_DRAW (the inert, rival_screen.EDITS).
SEEDS: search on spent 0-3 (16 jobs + the null); confirmation of the top variant on spent 4-7 for base and rival (8
jobs). One worker at nice 10. About 90 s a job: about 40 min.

FLOOR (first; nothing is read unless it passes):
  F0 null: head base = edit base at seed 0 (digest).
  F1 plant: PLANT_QRUN's paired change on Q_mp is "-" at 3 SE at L24-off (more error-run quitting where sessions are
     long and help is off), and its |change| at L24-off exceeds its |change| at L8-on (the design dependence the search
     looks for is visible to the instrument).
  F2 inert: PLANT_DRAW flags at most 1 of the 18 (variant, statistic) changes at |z| >= 4 (the search threshold below).
DISCRIMINATION (per variant v and statistic s in {C_rs, C_sp, Q_mp}; D = rival - base per seed, paired SE over 4 seeds,
z = D / SE; ratio R/B where B != 0):
  SEPARATES   |z| >= 4 (the multiplicity of 18 searched cells: discriminate_v1's threshold).
  ADVICE SIGN for C_rs or C_sp: the base and the rival comparison each called at 3 seed SE and their signs differ (one
      "+" and the other "-", or one called and the other "0" with D clear at 3 SE): the rival changes a
      recommendation on that design.
  Ranking: by |z| among SEPARATES cells in C_rs or C_sp (advice), then Q_mp.
  CONFIRMATION (the only stage verdicts are read from): the top advice cell (or, with none, the top Q_mp cell) on fresh
      seeds 4-7: D the same sign and clear at 3 SE.
VERDICTS (each settles with evidence or names its next action and fix-queue row; PLAYBOOK 12.0):
  "DESIGN FOUND: ADVICE SIGN (<v>, <s>)"   confirmed and an ADVICE SIGN cell: the rival changes a recommendation on a
      design. Rival state: OPEN: MATTERS FOR ADVICE; next: the rival ensemble with this design (stage 4) and the
      design's statistic to the data-expert as a candidate target (stopping-hazard corpora).
  "DESIGN FOUND: SIZE (<v>, <s>)"   confirmed, no sign change: the design separates the two rules beyond design a.
      Rival state: OPEN: NEEDS A TARGET; next: the design's statistic and AT3_quit to the data-expert (error runs
      before quitting, by session position, in the stopping-hazard corpora); advice spread reported (the largest |D/B|
      on the grid), and SETTLED FOR ADVICE is proposed only if no cell on the grid changes a sign (a grid of 6, so
      it is a candidate, not a settlement).
  "NO DESIGN ON THIS GRID"   nothing confirmed. Rival state: OPEN: NEEDS A TARGET; next: AT3_quit to the data-expert,
      a wider search (mastery stopping, item difficulty, an error-run feedback lever once built) after row 12's curve.
  "NOT READ"   F0-F2 failed: fix the named floor and rerun.

    QDS_SCRATCH=<dir> python3 diag/quit_design_search.py setup|run|confirm|report
    python3 diag/quit_design_search.py report --kept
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
OUT = HERE / "out" / "quit-design-search"
KEEP = OUT / "records"
SEEDS, CONFIRM = (0, 1, 2, 3), (4, 5, 6, 7)
N = 400
K, KS = 3.0, 4.0
LENGTHS, HINTS = (8, 12, 24), ("on", "off")
VARIANTS = [f"L{L}-{h}" for h in HINTS for L in LENGTHS]
STATS = ("C_rs", "C_sp", "Q_mp")
SPECS = {"rival": {"set": {"Q_AB": 0.0, "Q_RUN": round(math.log(1.175), 3)}},
         "PLANT_QRUN": {"set": {"Q_RUN": 1.5}},
         "PLANT_DRAW": {"set": {"PLANT_DRAW": 1}}}


def variant_spec(base_spec: dict, L: int, hints: str) -> dict:
    s = copy.deepcopy(base_spec)
    s["name"] = f"{s['name']}-L{L}-{hints}"
    for arm in s["arms"]:
        for ph in arm["phases"]:
            if ph.get("activity") in ("retrieval", "restudy"):
                ph["attempts_per_skill"] = L // 4 if len(ph["sessions"]) == 4 else L
                if hints == "off":
                    ph["hints"] = "off"
    return s


# ================================================================================================ job side
def readout_qds(root, spec, seed, params):
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    os.environ["OVERRIDE"] = ",".join([V2.R5] + list(spec.get("override", [])))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL = _cl()
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params["n"])
    WA.install_hints_switch(W)
    levers = C.load_levers()
    base_spec = C.load_spec(Path(root) / "evaluator" / "designs" / "a-spaced-retrieval.yaml")
    plans = {}
    for h in params["hints"]:
        for L in params["lengths"]:
            plans[f"L{L}-{h}"] = C.compile_design(variant_spec(base_spec, L, h), levers)
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    st, raw = {}, {}
    for v, plan in plans.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res = {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}
        raw[v] = res
        m = {a: {k: float(np.nanmean(x)) for k, x in o.items()} for a, o in res.items()}
        st[v] = {"C_rs": m["massed_restudy"]["delayed_30"] - m["massed_practice"]["delayed_30"],
                 "C_sp": m["spaced_retrieval"]["delayed_30"] - m["massed_practice"]["delayed_30"],
                 "Q_mp": m["massed_practice"]["completion"],
                 "arms": m}
    return {"stats": st, "digest": CL.digest(raw)}


# ================================================================================================ parent side
def _cl():
    if str(WM) not in sys.path:
        sys.path.append(str(WM))
    import lab.clone_lab as CL
    return CL


def _rs():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.pop(0)
    return RS


def _lab():
    CL = _cl()
    scr = os.environ.get("QDS_SCRATCH")
    assert scr, "set QDS_SCRATCH"
    return CL.Lab(Path(scr) / "lab", keep=KEEP), CL


def readout():
    return _cl().Readout.custom("quit_design_search:readout_qds", {"n": N, "lengths": list(LENGTHS), "hints": list(HINTS)},
                                name=f"qds-n{N}")


def setup():
    lab, CL = _lab()
    RS = _rs()
    lab.freeze()
    lab.apply_edits(RS.EDITS, label="rival-screen floor plants (PLANT_RESTUDY, PLANT_DRAW)")
    assert SPECS["rival"] == RS.RIVALS["attribution/error-run-quitting"], "rival spec differs from the screen's"
    for k, v in SPECS.items():
        lab.add_spec(k, v)
    print("frozen at", lab.meta["commit"])


def _run(js):
    lab, CL = _lab()
    t0 = time.time()
    r = lab.run(js, workers=1, nice=10)
    print(f"run: {r['done']} done, {len(r['failed'])} failed, {r['left']} left in {time.time() - t0:.0f} s")
    for f in r["failed"]:
        print("  FAILED", f)


def cmd_run():
    lab, _ = _lab()
    rd, pp = readout(), [str(HERE)]
    js = [lab.job(rd, t, "base", 0, pythonpath=pp) for t in ("head", "edit")]
    js += [lab.job(rd, "edit", "base", s, pythonpath=pp) for s in SEEDS[1:]]
    for k in SPECS:
        js += [lab.job(rd, "edit", k, s, pythonpath=pp) for s in SEEDS]
    _run(js)


def cmd_confirm():
    lab, _ = _lab()
    rd, pp = readout(), [str(HERE)]
    _run([lab.job(rd, "edit", k, s, pythonpath=pp) for k in ("base", "rival") for s in CONFIRM])


def report(kept=False):
    import numpy as np
    CL = _cl()
    rd = readout()
    if kept:
        ld = lambda tree, name, seeds: CL.load_kept(KEEP, rd, tree, name, seeds)
    else:
        lab, _ = _lab()
        ld = lambda tree, name, seeds: lab.load(rd, tree, name, seeds, strict=True)

    def arr(name, v, s, seeds=SEEDS):
        recs = ld("edit", name, seeds)
        assert [r["seed"] for r in recs] == list(seeds), (name, seeds)
        return np.array([r["stats"][v][s] for r in recs], float)

    def cell(name, v, s, seeds=SEEDS):
        b, r = arr("base", v, s, seeds), arr(name, v, s, seeds)
        ps = CL.paired_sign(r - b, k=K)
        z = ps["mean"] / ps["se"] if ps["se"] > 0 else (0.0 if ps["mean"] == 0 else math.inf)
        bs, rs_ = CL.paired_sign(b, k=K), CL.paired_sign(r, k=K)
        return {"base": bs["mean"], "base_se": bs["se"], "base_sign": bs["sign"], "rival": rs_["mean"],
                "rival_se": rs_["se"], "rival_sign": rs_["sign"], "change": ps["mean"], "se": ps["se"], "z": z,
                "sign_k3": ps["sign"], "ratio": (rs_["mean"] / bs["mean"]) if bs["mean"] else None}

    out = {"label": "development evidence on spent seeds and targets; fix-queue row 88: discriminating-design "
                    "search for attribution/error-run-quitting on six variants of design a", "seeds": list(SEEDS),
           "confirm_seeds": list(CONFIRM), "k": K, "k_search": KS, "floors": {}, "cells": {}}
    h, e = ld("head", "base", [0]), ld("edit", "base", [0])
    out["floors"]["F0_null"] = bool(h and e and h[0]["digest"] == e[0]["digest"])
    p24, p8 = cell("PLANT_QRUN", "L24-off", "Q_mp"), cell("PLANT_QRUN", "L8-on", "Q_mp")
    out["floors"]["F1_plant"] = {"L24-off": p24, "L8-on": p8,
                                 "pass": p24["sign_k3"] == "-" and abs(p24["change"]) > abs(p8["change"])}
    inert = {f"{v}|{s}": cell("PLANT_DRAW", v, s) for v in VARIANTS for s in STATS}
    flagged = [k for k, c in inert.items() if abs(c["z"]) >= KS]
    out["floors"]["F2_inert"] = {"flagged": flagged, "pass": len(flagged) <= 1,
                                 "max_abs_z": max(abs(c["z"]) for c in inert.values())}
    ok = out["floors"]["F0_null"] and out["floors"]["F1_plant"]["pass"] and out["floors"]["F2_inert"]["pass"]
    for v in VARIANTS:
        for s in STATS:
            c = cell("rival", v, s)
            c["separates"] = abs(c["z"]) >= KS
            c["advice_sign"] = (s != "Q_mp" and c["sign_k3"] != "0" and c["base_sign"] != c["rival_sign"])
            out["cells"][f"{v}|{s}"] = c
    adv = sorted([k for k, c in out["cells"].items() if c["separates"] and not k.endswith("Q_mp")],
                 key=lambda k: -abs(out["cells"][k]["z"]))
    qm = sorted([k for k, c in out["cells"].items() if c["separates"] and k.endswith("Q_mp")],
                key=lambda k: -abs(out["cells"][k]["z"]))
    top = (adv or qm or [None])[0]
    out["top"] = top
    out["advice_spread"] = max((abs(c["ratio"] - 1) for k, c in out["cells"].items()
                                if not k.endswith("Q_mp") and c["ratio"] is not None and abs(c["base"]) > K * c["base_se"]),
                               default=None)
    out["sign_changes"] = [k for k, c in out["cells"].items() if c["advice_sign"]]
    conf = None
    if top:
        v, s = top.split("|")
        try:
            conf = cell("rival", v, s, CONFIRM)
            conf["holds"] = conf["sign_k3"] != "0" and conf["sign_k3"] == out["cells"][top]["sign_k3"]
        except AssertionError:
            conf = {"holds": None, "note": "confirmation records missing: run `confirm`"}
    out["confirmation"] = conf
    if not ok:
        verdict = "NOT READ"
    elif top and conf and conf.get("holds"):
        kind = "ADVICE SIGN" if out["cells"][top]["advice_sign"] else "SIZE"
        verdict = f"DESIGN FOUND: {kind} ({top.replace('|', ', ')})"
    elif top and conf and conf.get("holds") is None:
        verdict = "PENDING CONFIRMATION"
    else:
        verdict = "NO DESIGN ON THIS GRID"
    out["verdict"] = verdict
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({k: out[k] for k in ("floors", "top", "confirmation", "advice_spread", "sign_changes", "verdict")},
                     indent=1, default=float))
    for k, c in out["cells"].items():
        print(f"{k:14s} base {c['base']:+.4f} ({c['base_sign']}) rival {c['rival']:+.4f} ({c['rival_sign']}) "
              f"D {c['change']:+.4f} SE {c['se']:.4f} z {c['z']:+.1f}{' SEP' if c['separates'] else ''}"
              f"{' SIGN' if c['advice_sign'] else ''}")
    return out


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else "report"
    {"setup": setup, "run": cmd_run, "confirm": cmd_confirm}.get(cmd, lambda: report(kept="--kept" in a))()


if __name__ == "__main__":
    main()
