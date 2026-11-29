"""
Fix-queue row 105 (approved week-1 item, David): a PLAYBOOK 12.2 step 2a state for G9's F2 (ACT-R activation with
spacing-dependent decay, Pavlik & Anderson 2005) and F3 (the world's FSRS item rule at the component), left without one
after F1 was chosen (diag/README "G9"). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing here is
a flight result, a registration or a calibration, and no constant is adopted. This docstring is the pre-registration;
it was committed on its own before any run.

WHAT EXISTS (read, not rerun): out/g9/report.json (the battery B1-B8 under C0, F2, F3, C0q, F2q, F3q, seeds 0-5, N 400,
with every contrast's per-seed D and the paired move against its reference at 2 SE), out/g9/targets-F2.json and
targets-F3.json (the 33 targets, head base against F2 / F3, seeds 0-3, N 1500), out/g9/floor.json (the G9 floors, which
passed). F2's constants are verified against Pavlik & Anderson 2005 Table 1 p. 572, "Experiment" column (diag/
SOURCE-CHECKS.md, row 59): a .177, c .217, tau -.704, s .255, h .025. Two caveats travel with every F2 verdict here:
  - POPULATION: the paper fitted adults learning Japanese-English vocabulary; other data sets in the same table refit a
    over .058-.300 and c over .143-.495, so a verdict at the Experiment column's values is a verdict at one point of a
    population-specific range, not on the form;
  - G9_EV_S (15 s of psychological time per event) is the code's judgement, not the paper's.
What is missing is the EXPRESSIBILITY FLOOR (12.2 step 2a): a verdict against a form may be read only once the switch is
shown able to produce the effect its own literature reports. Neither form was floored: F2 and F3 left B2 (spacing at 7
days) with no clear move at C0 (F2 +.0007, SE .0011; F3 +.0009, SE .0024) and moved it away without quitting.

PINNED FILES ARE NOT EDITED. Machinery lab/clone_lab.py; `setup` builds G9's clone exactly as diag/g9_memory.py's setup
(freeze at HEAD, known_answers_fix.patch, g9_memory.form_edits([1, 2, 3]); every flag off) with g9_memory.SPECS. Scratch
shared/paths scratch_root()/g9s105. One worker at nice 10, one BLAS thread. Spent seeds only (0-5). Per-seed records
kept in diag/out/g9-states-105/records/ (clone_lab KEEP).

THE SIGNATURES (single-reader mapping by one AI session, not validated: a lead for where to look, carried as such).
  F2: Pavlik & Anderson's model exists to produce the spacing effect from activation-dependent decay: a presentation
      made while activation is high decays fast. Its defining predictions: (a) spaced beats massed at a delay; (b) the
      spacing advantage grows with the retention interval (massed is level or ahead at once); (c) the advantage grows
      with the number of presentations (spacing by practice). No size is used (none was read from the paper for this
      design).
  F3: FSRS stability grows more when a review comes at lower retrievability (the spacing effect, (a) and (b) as above)
      and a successful retrieval grows stability more than a study (STUDY_FRAC < 1: (c') testing beats study).

E1, THE PLANTED STRUCTURE (the form on its own trace, with new material and the trace read directly: the structure each
form assumes and the base world's check dilutes; deterministic, so no seeds and no SE). In one job on the clone's edit
tree, the form's own functions (world._G9_FORMS[f] init / event / ret and world._g9_tick, unchanged) run on a
synthetic world of one learner per arm and one component, events in B2's dose structure: spacedN = N/2 events on day 0
and N/2 on day 7; massedN = N events on day 7 (heavy_massed is massed4, light_massed massed2); each event advances the
learner's clock by G9_EV_S as in the world. F2: every event a presentation. F3: every event a successful retrieval
(kind 1) at R = the trace's own retrievability at the event (FSRS's R; judgement: the world uses the attempt's p), and
the study arm study4 the same schedule as massed4 with kind 2. ret is read at Delta = 0, 7 and 28 days after day 7.
S_N(Delta) = ret(spacedN) - ret(massedN).
  F2 passes E1 if (a) S_4(7) > 0 and S_4(28) > 0, (b) S_4(28) - S_4(0) > 0, (c) S_8(28) > S_4(28) > S_2(28).
  F3 passes E1 if (a) S_4(7) > 0 and S_4(28) > 0, (b) as F2's, (c') ret(massed4 retrieved, 28) > ret(study4, 28).

E2, THE WORLD READOUT. B2's design alone (known_answers.SPECS["B2"]: heavy_massed, light_massed, spaced; checks at the
end of day 7 ("immediate"), 7 and 28 days later), by g9_memory.battery_readout's procedure restricted to B2 (each arm on
a branch of one warm world, so B2's records are those the full battery gave), on edit/ under base (C0), F2 and F3,
seeds 0-5, N 400. Per seed S(t) = mean(spaced) - mean(heavy_massed) at t in {immediate, delayed_7, delayed_28} (all
learners), and P(t) = mean(heavy_massed) - mean(light_massed). Paired against base: dS28 = S_F(28) - S_base(28) and
dI = [S_F(28) - S_F(imm)] - [S_base(28) - S_base(imm)], each with its seed SE and its sign at k = 3
(clone_lab.paired_sign(k=3): 2 forms x 2 statistics judged at once). F2's spacing by practice at the world, dP28, is
reported, not judged.
  World signature PRESENT for a form if dS28 or dI is "+" at 3 SE; WRONG DIRECTION if neither is "+" and one is "-";
  else ABSENT (resolution 3 SE printed beside).

FLOORS (nothing above is read unless they pass):
  N0  every flag off: edit/ reproduces head/ bit for bit on the B2 readout (clone_lab digest), seed 0.
  N1  the B2 readout under base, F2 and F3 reproduces out/g9/report.json's per-seed D for contrasts B2 and B3 (both read
      on design B2 at 7 days) to 1e-12, for every seed 0-5: the clone is G9's.
  A failed floor: "FLOOR FAIL: NOT READ" for every verdict.

VERDICTS (fixed here; 12.0: each settles with its evidence or names its next action and a fix-queue row).
  "NOT YET EXPRESSIBLE (form)": E1 fails: the form as coded does not produce its own signature. Next action: a switch
      fix (new fix-queue row).
  "NOT YET EXPRESSIBLE (world readout)": E1 passes and the world signature is ABSENT or WRONG DIRECTION: the law
      produces its signature on its own trace but the check's reading (theta = durable + G x ret) does not carry it.
      The records' moves (out/g9) are reported beside, NOT read against the form. Next action: a switch/readout fix
      (new row): the spacing signature read on the trace (row 58's (c) for F1, a reading of R and ret on the trace), and
      for F2 the population range of a and c and G9_EV_S as dials.
  EXPRESSIBLE, then from the records (out/g9/report.json moves at its own 2 SE rule for F2 vs C0 and F3 vs C0, and
      out/g9/targets-Fn.json's keys moved away from their band): "TESTED: DISFAVOURED" if any known answer or target
      moves away, with what moved, how far, the SE and the source (kept as a weight, never deleted; for F2 "at the
      Experiment column's constants", the population range carried as a dial: its next action, a sweep of a and c over
      Table 1's range and G9_EV_S, gets a row); else "OPEN: NEEDS A JOINT FIT" (moves inside bands) or "OPEN: NEEDS A
      TARGET" (nothing moves), with a row.
  Every state also names the categorical-kernel build (emulator run 4 bug 25: a rival with three forms cannot enter
  emulator_v5 until the kernel takes a three-level input), queued as its own row if not already queued.

    python3 diag/g9_states_105.py setup     # freeze G9's clone
    python3 diag/g9_states_105.py floor     # N0, N1
    python3 diag/g9_states_105.py run       # E1 (one job), E2 (base, F2, F3 x seeds 0-5)
    python3 diag/g9_states_105.py report    # diag/out/g9-states-105/report.json
"""
from __future__ import annotations

import json
import os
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
from clone_lab import Lab, Readout, paired_sign  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "g9s105"
OUT = HERE / "out" / "g9-states-105"
KEEP = OUT / "records"
SEEDS = [0, 1, 2, 3, 4, 5]
WORKERS = 1
K = 3.0
PYPATH = GM.PYPATH
FORMS = {"F2": 2, "F3": 3}
CFGS = ["base", "F2", "F3"]
RD_B2 = Readout.custom("g9_states_105:b2_readout", {"n": 400}, name="ka-B2-n400")
RD_E1 = Readout.custom("g9_states_105:form_readout", {"deltas": [0, 7, 28], "doses": [2, 4, 8]}, name="form-e1")
NOTE_F2 = ("at Pavlik & Anderson 2005 Table 1's Experiment column (a .177, c .217; verified, diag/SOURCE-CHECKS.md); "
           "other data sets in the table refit a .058-.300 and c .143-.495 (population-specific), and G9_EV_S 15 s is "
           "the code's judgement")


def lab():
    return Lab(SCR / "lab", keep=KEEP)


# ------------------------------------------------------------------------------------------------ job side
def b2_readout(root, spec, seed, params):
    """g9_memory.battery_readout's body restricted to design B2 (each arm on a branch of one warm world)."""
    import importlib
    import numpy as np
    import clone_lab as CL
    KA = importlib.import_module("known_answers")
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL._assert_tree(root)
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plan = C.compile_design(KA.SPECS["B2"], C.load_levers())
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    res = {"B2": {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}}
    CL._assert_tree(root)
    rec = {"masks": {k: np.asarray(v).tolist() for k, v in masks.items()}, "res": res}
    return {"stats": KA.summarise_battery(rec), "digest": CL.digest(res)}


def form_readout(root, spec, seed, params):
    """E1: each form's own functions on a synthetic one-component world in B2's dose structure (deterministic)."""
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    deltas, doses = list(params["deltas"]), list(params["doses"])

    def schedules():
        arms = {}
        for n in doses:
            arms[f"spaced{n}"] = [(0, 1)] * (n // 2) + [(7, 1)] * (n // 2)
            arms[f"massed{n}"] = [(7, 1)] * n
        arms["study4"] = [(7, 2)] * 4
        return arms

    out = {}
    for fname, f in (("F2", 2), ("F3", 3)):
        arms = schedules()
        names = list(arms)
        n = len(names)

        class Fake:
            pass
        w = Fake()
        w.theta = np.zeros((n, 1))
        w.g9_cday, w.g9_clk = np.full(n, -1), np.zeros(n)
        W._G9_FORMS[f]["init"](w)
        k0 = np.zeros(1, int)
        for j, a in enumerate(names):
            i = np.array([j])
            for day, kind in arms[a]:
                if f == 3:
                    started = w.g9_S[j, 0] > 0
                    R = W._G9_FORMS[f]["ret"](w, i, k0, day) if started else np.zeros(1)
                else:
                    R = np.zeros(1)
                W._G9_FORMS[f]["event"](w, i, k0, np.array([kind]), np.asarray(R, float), day)
                W._g9_tick(w, i, day)
        ret = {a: {str(d): float(W._G9_FORMS[f]["ret"](w, np.array([j]), k0, 7 + d)[0]) for d in deltas}
               for j, a in enumerate(names)}
        out[fname] = ret
    out["constants"] = {k: float(getattr(W, k)) for k in ("G9_A", "G9_C", "G9_TAU", "G9_S", "G9_H", "G9_EV_S", "S0",
                                                          "G_STAB", "S_EXP", "R_EFF", "STUDY_FRAC")}
    return {"stats": out, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(HERE / "known_answers_fix.patch", label="known_answers_fix.patch (flags off)")
    L.apply_edits(GM.form_edits([1, 2, 3]), label="g9 shared + F1 F2 F3")
    for k, v in GM.SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _job(L, rd, tree, cfg, s):
    return L.job(rd, tree, cfg, s, pythonpath=PYPATH)


def _run(L, jobs):
    res = L.run(jobs, workers=WORKERS)
    for f in res["failed"]:
        print("FAILED:", f, flush=True)
    assert not res["failed"], "jobs failed"


def _ka():
    KA, _ = GM._ka()
    return KA


def _recs(L, cfg, seeds=SEEDS):
    tree = "head" if cfg == "head" else "edit"
    return [{"seed": r["seed"], "summary": r["stats"]}
            for r in L.load(RD_B2, tree, "base" if cfg == "head" else cfg, seeds, strict=True)]


def floor():
    KA = _ka()
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    _run(L, [_job(L, RD_B2, t, "base", 0) for t in ("head", "edit")])
    h, e = (L.load(RD_B2, t, "base", [0], strict=True) for t in ("head", "edit"))
    out = {"N0": {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}}
    _run(L, [_job(L, RD_B2, "edit", c, s) for c in CFGS for s in SEEDS])
    com = json.loads((HERE / "out" / "g9" / "report.json").read_text())["battery"]
    cmap = {"base": "base", "F2": "F2", "F3": "F3"}
    worst = 0.0
    for c in CFGS:
        rr = _recs(L, c)
        assert len(rr) == len(SEEDS)
        for ct in KA.CONTRASTS:
            if ct[0] in ("B2", "B3"):
                mine = KA.contrast(rr, ct)["per_seed"]
                worst = max(worst, max(abs(a - b) for a, b in zip(mine, com[cmap[c]][ct[0]]["per_seed"])))
    out["N1"] = {"max_abs_diff": worst, "reproduces": worst <= 1e-12}
    out["verdict"] = "FLOOR PASS" if out["N0"]["identical"] and out["N1"]["reproduces"] else "FLOOR FAIL: NOT READ"
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def run():
    f = json.loads((OUT / "floor.json").read_text())
    assert f["verdict"] == "FLOOR PASS", "floor did not pass: nothing is run"
    L = lab()
    _run(L, [_job(L, RD_E1, "edit", "base", 0)])
    print("E1 done; E2's records are the floor's")


def _e1_judge(r):
    S = lambda n, d: r[f"spaced{n}"][str(d)] - r[f"massed{n}"][str(d)]  # noqa: E731
    v = {"S2_28": S(2, 28), "S4_0": S(4, 0), "S4_7": S(4, 7), "S4_28": S(4, 28), "S8_28": S(8, 28),
         "a": S(4, 7) > 0 and S(4, 28) > 0, "b": S(4, 28) - S(4, 0) > 0}
    return v, S


def report():
    import numpy as np
    KA = _ka()
    L = lab()
    fl = json.loads((OUT / "floor.json").read_text())
    rep = {"label": "development evidence on spent seeds and targets; fix-queue row 105", "floor": fl,
           "commit": L.meta["commit"], "k": K, "seeds": SEEDS}
    if fl["verdict"] != "FLOOR PASS":
        rep["verdict"] = "FLOOR FAIL: NOT READ"
        (OUT / "report.json").write_text(json.dumps(rep, indent=1) + "\n")
        return
    e1 = L.load(RD_E1, "edit", "base", [0], strict=True)[0]["stats"]
    E1 = {}
    for fn in FORMS:
        v, S = _e1_judge(e1[fn])
        if fn == "F2":
            v["c"] = S(8, 28) > S(4, 28) > S(2, 28)
        else:
            v["c'"] = e1[fn]["massed4"]["28"] > e1[fn]["study4"]["28"]
        v["pass"] = all(v[x] for x in ("a", "b", "c" if fn == "F2" else "c'"))
        v["ret"] = e1[fn]
        E1[fn] = v
    rep["E1"] = {**E1, "constants": e1["constants"]}
    # E2: the world readout
    per = {}
    for c in CFGS:
        per[c] = {}
        for r in _recs(L, c):
            s = r["summary"]["B2"]
            m = lambda a, o: s[a][f"{o}|all"][0]  # noqa: E731
            per[c][r["seed"]] = {t: m("spaced", t) - m("heavy_massed", t) for t in ("immediate", "delayed_7", "delayed_28")}
            per[c][r["seed"]]["P28"] = m("heavy_massed", "delayed_28") - m("light_massed", "delayed_28")
    E2 = {"base_S": {t: float(np.mean([per["base"][s][t] for s in SEEDS])) for t in ("immediate", "delayed_7", "delayed_28")}}
    for fn in FORMS:
        dS28 = [per[fn][s]["delayed_28"] - per["base"][s]["delayed_28"] for s in SEEDS]
        dI = [(per[fn][s]["delayed_28"] - per[fn][s]["immediate"]) - (per["base"][s]["delayed_28"] - per["base"][s]["immediate"])
              for s in SEEDS]
        dS7 = [per[fn][s]["delayed_7"] - per["base"][s]["delayed_7"] for s in SEEDS]
        dP28 = [per[fn][s]["P28"] - per["base"][s]["P28"] for s in SEEDS]
        a, b = paired_sign(dS28, k=K), paired_sign(dI, k=K)
        sig = ("PRESENT" if "+" in (a["sign"], b["sign"]) else
               "WRONG DIRECTION" if "-" in (a["sign"], b["sign"]) else
               f"ABSENT (resolution 3 SE: dS28 {K * a['se']:.4f}, dI {K * b['se']:.4f})")
        E2[fn] = {"S": {t: float(np.mean([per[fn][s][t] for s in SEEDS])) for t in ("immediate", "delayed_7", "delayed_28")},
                  "dS28": a, "dI": b, "dS7_reported": paired_sign(dS7, k=K), "dP28_reported": paired_sign(dP28, k=K),
                  "signature": sig}
    rep["E2"] = E2
    # the records' moves (out/g9)
    g9 = json.loads((HERE / "out" / "g9" / "report.json").read_text())
    st = {}
    for fn in FORMS:
        mv = g9["moves"][fn]
        tg = json.loads((HERE / "out" / "g9" / f"targets-{fn}.json").read_text())
        ka_away = {c: {"change_D": m["change_D"], "se": m["se"], "g_ref": m["g_ref"], "g": m["g"]}
                   for c, m in mv.items() if m["direction"] == "away"}
        ka_toward = {c: {"change_D": m["change_D"], "se": m["se"], "g_ref": m["g_ref"], "g": m["g"]}
                     for c, m in mv.items() if m["direction"] == "toward"}
        away = {k: {x: tg["rows"][k][x] for x in ("head", "edit", "change", "paired_se", "head_seed_sd", "band")}
                for k in tg["moved_away_from_band"]}
        moved = tg["moved_beyond_seed_sd"]
        records = {"ka_away_2se": ka_away, "ka_toward_2se": ka_toward, "targets_moved_beyond_seed_sd": moved,
                   "targets_away_from_band": away, "source": f"out/g9/report.json moves[{fn}] vs C0; out/g9/targets-{fn}.json"}
        if not E1[fn]["pass"]:
            state = "NOT YET EXPRESSIBLE (form)"
        elif E2[fn]["signature"] != "PRESENT":
            state = "NOT YET EXPRESSIBLE (world readout)"
        elif ka_away or away:
            state = "TESTED: DISFAVOURED" + (f" ({NOTE_F2})" if fn == "F2" else "")
        elif moved:
            state = "OPEN: NEEDS A JOINT FIT"
        else:
            state = "OPEN: NEEDS A TARGET"
        st[fn] = {"state": state, "records_moves": records,
                  "read_against_form": state.startswith("TESTED") or state.startswith("OPEN"),
                  "caveat": NOTE_F2 if fn == "F2" else "the world's own item-memory constants, unchanged"}
    rep["states"] = st
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({"E1": {f: {k: v for k, v in E1[f].items() if k != "ret"} for f in E1},
                      "E2": E2, "states": {f: st[f]["state"] for f in st}}, indent=1, default=float))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"setup": setup, "floor": floor, "run": run, "report": report}.get(
        cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
