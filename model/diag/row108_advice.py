"""
Fix-queue row 108 (with row 210's E1 reading): the evaluator comparisons run 4 left UNSETTLED near zero (E2, E6, E7, E9;
emulator/README.md "Run 4", step 6) measured with more seeds on the base the release will ship, each settled for advice
or left OPEN with the design that would separate it. E1 and E3 are read beside, because the release reports them (H1
found E1 +.014 -> +.066 and E3 +.062 -> -.033 under Vbc). DEVELOPMENT EVIDENCE ON SPENT SEEDS: a reading, not a
fit, a registration or a flight. This docstring is the pre-registration; the file was committed alone, before any run.
No pinned file is edited; mechanisms.yaml, targets.yaml and target_registry.py are not touched; no sealed or reserved
data (spent seeds only, asserted by clone_lab in every job).

THE BASE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + h3_plumbing.patch + the eight H1 patches in H1's order +
h1_row102_g9_mapping.patch + H2's quitting curve (h2_quit_curve.patch, h2_quit_curve_evaluator_after_h1.patch), every
flag off. The quitting curve applies on that stack and the stack compiles (checked before this was written, on a
scratch copy of the frozen files; setup() applies it again and stops on a failure). h1_row101_discrimination.patch is
not applied (it ships off, and off is bit-identical to the row 102 base); h2_help_ok.patch is not applied (H2 found the
evaluator bit-identical under HELP_SPLIT). Specs:
  base   {} (every flag off; the null)
  Vbc    H1's Vbc: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True; harness evaluate.R58_DESIGN_FIX (for F1 only)
  RB     the release base without H2: Vbc + G9_R102 1 (row 102's mapping), harness R58_DESIGN_FIX
  RBQ    RB + QUIT_CURVE 2 (H2's candidate): THE PRIMARY BASE. Every verdict below is issued on RBQ; RB is read beside.
  RBQ55  RBQ + R55_WE 2 (the simulator plant, F2)
One worker, launched with `nice -n 10` (clone_lab runs each job at nice 10), one BLAS thread, chunks time-limited by
Lab.run(deadline=), every per-seed record kept in diag/out/row108-advice/records/.

SEEDS PER COMPARISON: 31, every spent seed (0-31 less 12), on RBQ and on RB. One evaluator job computes E1-E13 for its
seed, so every comparison gets all 31. Why 31: the run-4 rule for the next ensemble is a sign clear at k = 3 SE (row 37,
emulator_v4.SIGN_K_NEXT). Row 37's cost note: at k 3 a true effect the size of one noise unit of run 4's reading is
named 64% of the time against 96% at k 2; power at k 3 is Phi(delta / SE - 3), so getting back to 96% needs SE x .71,
twice the seeds (8 -> 16). At 31 seeds SE is .51 of the 8-seed SE (run 4 and H1 read 8 per configuration), so an effect
that run 4's reading named only 64% of the time is named ~100%, and the smallest effect named at 80% power is 3.84 /
sqrt(31) = .69 per-seed SDs. 31 is the most the spent seeds allow; if a comparison still cannot be settled at 31, the
next design is more learners per seed (below), not reserved seeds. A reading only, deciding nothing: the labels on the
first 16 spent seeds (0-16 less 12), to show what row 37's doubling alone would have said.

THE READOUT (EVS, custom, N 400). quit_curve.evals_readout's procedure (emulator.py EVAL_KEYS; each design's arms on
branches of one warm world; h1_memory.evals_readout's harness flags set first), copied so that each comparison also
records its learner-level spread: per comparison and seed, the paired difference d (arm minus reference, the E value
exactly), each arm's learner SD under the comparison's group mask, and g = d / sqrt((sd_arm^2 + sd_ref^2) / 2). Its
digest is clone_lab.digest of the same raw output quit_curve's readout digests, so F1 can compare it with H1's records.

THE STATISTIC (per comparison, per spec, over the 31 seeds). g-bar = mean of the per-seed g; SE = SD / sqrt(31). P(+) =
Phi(g-bar / SE) (emulator_v4.sign_probability's form, one configuration) with a seed-bootstrap 95% interval (4000
draws, numpy default_rng(108)); the 95% t interval of g-bar; the raw difference with its SE beside. Decisions use the
k = 3 interval, I3 = [g-bar - 3 SE, g-bar + 3 SE].

THE RULE (PLAYBOOK 12.0: every verdict settles with its evidence or names its next action). A recommendation on one
outcome is one of three: ARM AHEAD (true g >= m), NO MATERIAL DIFFERENCE (|g| < m), REFERENCE AHEAD (g <= -m). The
margin m is .05 SD: a JUDGEMENT setting (the boundary below which an effect counts as small in Kraft 2020's benchmarks
for education field studies, Educational Researcher 49(4); a lead, not read here, so labelled judgement), with .02 and
.10 reported beside as sensitivity, deciding nothing.
  SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE   I3 inside (-m, +m): the seed spread changes no recommendation. If the
                                               sign is also clear at 3 SE it is printed beside as a reading.
  SETTLED FOR ADVICE: <ARM> AHEAD               I3 entirely >= +m (REFERENCE AHEAD: entirely <= -m).
  OPEN: SIGN CLEAR, SIZE NOT SETTLED            I3 excludes 0 and crosses a margin.
  OPEN: SIGN NOT SETTLED                        I3 includes 0 and crosses a margin.
  Next action for each OPEN: the design that separates it, from the observed per-seed SD s_g and the distance D from
  g-bar to the nearest boundary of the class it sits in: n* = ceil((3 s_g / D)^2) seeds, i.e. at 31 seeds N 400 x n* / 31
  learners per seed (ASSUMED: seed noise scales as 1 / sqrt(N), learner sampling dominating it). If n* > 310 (N above
  4,000 per seed): "OPEN: AT THE MARGIN" (no affordable design separates it; the margin itself, a judgement, decides:
  David). Each OPEN comparison gets a fix-queue row with its design.
  The row's state per comparison is the label on RBQ. RB's label is reported beside; if it differs, the comparison
  reads "ADVICE DEPENDS ON H2" and the next action is H2's adoption decision (row 210's base), written to the row.
  SCOPE: this settles the seed spread on one world, the release base. The spread across worlds (constants, switches)
  is row 31's ensemble, whose step 6 applies this rule; row 108 says so.

E1, E3 AND ROW 210 (read with the same statistic and labels; they report, the release states them):
  E1 spaced retrieval - massed practice at 30 d; E3 massed restudy - massed practice at 30 d (the sign is the point).
  Quitting's share of E1 (row 210, H2 on): per seed E1 - E2 (E2 = E1 with quitting off), mean and SE, raw and in g;
  and the share (E1 - E2) / E1 from the seed means, with its bootstrap interval. Labels:
    "E1: SPACING LEADS WITHOUT QUITTING" if E2's sign is + at 3 SE; else "E1: CARRIED BY QUITTING" if E1 - E2 is + at
    3 SE; else "E1: QUITTING'S SHARE UNRESOLVED" (next: the N for E1 - E2 by the n* rule). Beside: E1 - E2 on RB.

FLOOR (nothing is read unless F0-F2 pass, else "FLOOR FAIL: NOT READ", fixed by a dated amendment):
  F0  Null: edit/ with every flag off equals head/ bit for bit on EVS (digest), seed 0.
  F1  Reproduction: EVS under Vbc on edit/ equals H1's kept Vbc records (diag/out/h1-memory/records/evals-e1-e13-h1/
      edit/Vbc) exactly, digest and every E, seeds 0 and 1. This shows EVS is H1's readout on this stack.
  F2  A planted comparison effect is detected (simulator plant): RBQ55 against RBQ, paired, seeds 0-7. R55_WE 2 is the
      worked-example change H1 found to move E6 (Vbc: -.0049 -> +.0033) and to leave E1, E2, E3 and E9 bit-identical.
      Pass: E6's paired change > 0 and clear at 3 paired SE (clone_lab.paired_sign k 3), and E1, E2, E3 and E9 equal
      per seed. Shows that the readout sees a real change in a near-zero comparison, with its sign, and nothing else.
  F3  Resolution at the margin (noise shaped like the real data; per comparison of the four, on RBQ): its 31 per-seed
      g centred to mean 0 must be labelled NO MATERIAL DIFFERENCE, and the centred values + m must have I3 above 0 and
      bootstrap power >= .80 (share of 4000 seed resamples with g-bar > 3 SE). A comparison failing F3 is
      "PLANT TOO SMALL AT THIS MARGIN: NOT READ" (next: the N from the n* rule), and gets no settled label.
  F4  H2 is not inert: E4 (massed completion) differs between RBQ and RB on every seed (a reading of the flag taking;
      QUIT_CURVE's value is also asserted in every job).

    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row108_advice.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row108_advice.py go [hours]     # floor, RBQ, RB, plant; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row108_advice.py report                    # out/row108-advice/report.json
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
from clone_lab import Lab, Readout, SPENT, paired_sign  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row108-advice"
OUT = HERE / "out" / "row108-advice"
KEEP = OUT / "records"
H1_KEEP = HERE / "out" / "h1-memory" / "records" / "evals-e1-e13-h1" / "edit" / "Vbc"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
SEEDS16 = SEEDS[:16]
PLANT_SEEDS = list(range(8))
STACK = ["h3_plumbing.patch", "g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch",
         "vbc_55.patch", "h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch",
         "h1_row50_splits.patch", "h1_row102_g9_mapping.patch", "h2_quit_curve.patch",
         "h2_quit_curve_evaluator_after_h1.patch"]
DF = {"evaluate.R58_DESIGN_FIX": True}
VBC = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True}
RB_SET = {**VBC, "G9_R102": 1}
SPECS = {"Vbc": {"set": dict(VBC), "harness": dict(DF)},
         "RB": {"set": dict(RB_SET), "harness": dict(DF)},
         "RBQ": {"set": {**RB_SET, "QUIT_CURVE": 2}, "harness": dict(DF)},
         "RBQ55": {"set": {**RB_SET, "QUIT_CURVE": 2, "R55_WE": 2}, "harness": dict(DF)}}
ROW = ["E2", "E6", "E7", "E9"]
READ = ["E1", "E3"]
ARMS = {"E1": ("spaced retrieval", "massed practice"), "E2": ("spaced retrieval (quitting off)", "massed practice"),
        "E3": ("massed restudy", "massed practice"), "E6": ("worked then faded", "problem solving"),
        "E7": ("worked then faded (top third)", "problem solving"), "E9": ("leaderboard", "no leaderboard")}
M = 0.05
M_SENS = [0.02, 0.10]
K = 3.0
NSTAR_CAP = 310
RD = Readout.custom("row108_advice:eva_readout", {}, name="evs-n400")


# ------------------------------------------------------------------------------------------------ job side
def eva_readout(root, spec, seed, params):
    """quit_curve.evals_readout's procedure with h1_memory's harness step, plus each comparison's learner SDs."""
    import numpy as np
    import clone_lab as CL
    import quit_curve as QC
    import compile as C
    import evaluate as E
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set", "harness"}, spec
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        assert mod == "evaluate" and hasattr(E, att), k
        setattr(E, att, v)
        assert getattr(E, att) == v
    levers = C.load_levers()
    defaults = {}
    sets = dict(spec.get("set", {}))

    def install(world_name, n, levers_, product_safe=False, seed_=None):
        ws = levers_["worlds"][world_name]
        assert not ws.get("coupling_switch") and not ws.get("switch") and not product_safe, world_name
        QC._set_world(W, {**sets, **(ws.get("set") or {})}, defaults)
        W.N_LEARNERS = int(n)
        WA.install_hints_switch(W)
        return W

    E.install = install
    raw, summ, spread = {}, {}, {}
    took = {}
    for design, world_name in QC.RUNS_NEEDED:
        plan = C.compile_design(C.load_spec(root / "evaluator" / "designs" / f"{design}.yaml"), levers)
        r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, world_name, seed, levers)
        took[f"{design}|{world_name}"] = {k: getattr(W, k) for k in sets}
        raw[f"{design}|{world_name}"] = r
        res, sds = {}, {}
        for a, outs in r["arms"].items():
            practised = ~np.isnan(np.asarray(outs["practice_accuracy"], float)) if "practice_accuracy" in outs else True
            for o, vals in outs.items():
                for g, m in r["masks"].items():
                    m = np.asarray(m, bool)
                    if o in E.NOT_SIMULATED_WITHOUT_ATTEMPTS:
                        m = m & practised
                    res[f"{a}|{o}|{g}"] = E._mean(vals, m)
                    v = np.asarray(vals, float)[m]
                    v = v[~np.isnan(v)]
                    sds[f"{a}|{o}|{g}"] = (float(v.std(ddof=1)) if len(v) > 1 else float("nan"), int(len(v)))
        summ[f"{design}|{world_name}"] = res
        spread[f"{design}|{world_name}"] = sds
        for k, v in defaults.items():
            setattr(W, k, v)
    CL._assert_tree(root)
    for key, t in took.items():  # every spec constant took under every design world (the world's own settings win)
        wsets = (levers["worlds"][key.split("|")[1]].get("set") or {})
        for k, v in sets.items():
            if k not in wsets:
                assert t[k] == type(t[k])(v), (key, k, t[k], v)
    ev, comp = {}, {}
    for j, (design, world_name, arm, ref, o, g) in QC.EVAL_KEYS.items():
        s = summ[f"{design}|{world_name}"]
        x = s.get(f"{arm}|{o}|{g}", float("nan"))
        ev[j] = float(x - s.get(f"{ref}|{o}|{g}", float("nan"))) if ref else float(x)
        if ref:
            sa, na = spread[f"{design}|{world_name}"][f"{arm}|{o}|{g}"]
            sr, nr = spread[f"{design}|{world_name}"][f"{ref}|{o}|{g}"]
            pooled = math.sqrt((sa * sa + sr * sr) / 2)
            comp[j] = {"d": ev[j], "sd_arm": sa, "sd_ref": sr, "n_arm": na, "n_ref": nr, "sd_pooled": pooled,
                       "g": ev[j] / pooled if pooled > 0 else float("nan")}
    return {"stats": {"E": ev, "comp": comp}, "digest": CL.digest(raw)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    for pf in STACK:
        L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=1, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    stages = [
        [L.job(RD, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
        + [L.job(RD, "edit", "Vbc", s, pythonpath=PYPATH) for s in (0, 1)],
        [L.job(RD, "edit", sp, s, pythonpath=PYPATH) for sp in ("RBQ", "RBQ55") for s in PLANT_SEEDS],
        [L.job(RD, "edit", "RBQ", s, pythonpath=PYPATH) for s in SEEDS],
        [L.job(RD, "edit", "RB", s, pythonpath=PYPATH) for s in SEEDS],
    ]
    for jobs in stages:
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again")
    print("all runs done; run report")


def _load(L, spec, seeds):
    r = L.load(RD, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def classify(gbar, se, m, k=K):
    lo, hi = gbar - k * se, gbar + k * se
    sign = "+" if lo > 0 else ("-" if hi < 0 else "0")
    if -m < lo and hi < m:
        lab_, cls_lo, cls_hi = "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE", -m, m
    elif lo >= m:
        lab_, cls_lo, cls_hi = "SETTLED FOR ADVICE: ARM AHEAD", m, math.inf
    elif hi <= -m:
        lab_, cls_lo, cls_hi = "SETTLED FOR ADVICE: REFERENCE AHEAD", -math.inf, -m
    else:
        lab_ = "OPEN: SIGN CLEAR, SIZE NOT SETTLED" if sign != "0" else "OPEN: SIGN NOT SETTLED"
        cls_lo = cls_hi = None
    return {"label": lab_, "sign_k3": sign, "I3": [lo, hi], "settled": lab_.startswith("SETTLED")}


def design_needed(gbar, sd, m, n_now):
    """n* from the class g-bar sits in (docstring): seeds (or N x n*/31 learners per seed) to put I3 inside it."""
    if -m < gbar < m:
        D = min(m - gbar, gbar + m)
    else:
        D = abs(gbar) - m
    if D <= 0:
        return {"n_star": None, "label": "OPEN: AT THE MARGIN", "D": D}
    n = math.ceil((K * sd / D) ** 2)
    if n > NSTAR_CAP:
        return {"n_star": n, "label": "OPEN: AT THE MARGIN", "D": D,
                "next": "no affordable design separates it; the margin (a judgement) decides: David"}
    return {"n_star": n, "D": D, "N_per_seed_at_31": int(math.ceil(400 * n / n_now)),
            "next": f"N {int(math.ceil(400 * n / n_now))} learners per seed on the 31 spent seeds (or {n} seeds at N 400)"}


def summarise(gs, ds, rng_seed=108):
    import numpy as np
    g, d = np.asarray(gs, float), np.asarray(ds, float)
    n = len(g)
    gbar, sd = float(g.mean()), float(g.std(ddof=1))
    se = sd / math.sqrt(n)
    from scipy import stats as st
    t = st.t.ppf(0.975, n - 1)
    rng = np.random.default_rng(rng_seed)
    bp = []
    for _ in range(4000):
        i = rng.integers(0, n, n)
        x = g[i]
        s = x.std(ddof=1) / math.sqrt(n)
        bp.append(_phi(x.mean() / s) if s > 0 else float(x.mean() > 0))
    out = {"n": n, "g": gbar, "sd_g": sd, "se_g": se, "ci95_g": [gbar - t * se, gbar + t * se],
           "P_plus": _phi(gbar / se) if se > 0 else float(gbar > 0), "P_plus_95": np.percentile(bp, [2.5, 97.5]).tolist(),
           "d": float(d.mean()), "se_d": float(d.std(ddof=1) / math.sqrt(n))}
    out["primary"] = classify(gbar, se, M)
    out["sensitivity"] = {str(m): classify(gbar, se, m)["label"] for m in M_SENS}
    if not out["primary"]["settled"]:
        out["primary"]["design"] = design_needed(gbar, sd, M, n)
    return out


def floor_f3(gs):
    import numpy as np
    g = np.asarray(gs, float)
    c = g - g.mean()
    n = len(g)
    se = c.std(ddof=1) / math.sqrt(n)
    null_ok = classify(0.0, se, M)["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE"
    p = c + M
    lo = p.mean() - K * se
    rng = np.random.default_rng(1083)
    hits = 0
    for _ in range(4000):
        x = p[rng.integers(0, n, n)]
        hits += x.mean() > K * x.std(ddof=1) / math.sqrt(n)
    power = hits / 4000
    return {"null_label_ok": bool(null_ok), "planted_I3_lo": float(lo), "power": power,
            "pass": bool(null_ok and lo > 0 and power >= 0.80)}


def report():
    import numpy as np
    L = lab()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a reading on the release base, not a fit",
           "commit": L.meta["commit"], "stack": STACK, "margin": M, "k": K, "seeds": SEEDS}
    # floor
    h0, e0 = L.load(RD, "head", "base", [0], strict=True), L.load(RD, "edit", "base", [0], strict=True)
    F0 = bool(h0 and e0 and h0[0]["digest"] == e0[0]["digest"] and h0[0]["stats"] == e0[0]["stats"])
    F1 = []
    for r in _load(L, "Vbc", [0, 1]):
        k = json.loads((H1_KEEP / f"seed{r['seed']}.json").read_text())
        F1.append(r["digest"] == k["digest"] and r["stats"]["E"] == k["stats"]["E"])
    p0, p1 = _load(L, "RBQ", PLANT_SEEDS), _load(L, "RBQ55", PLANT_SEEDS)
    ch = paired_sign([b["stats"]["E"]["E6"] - a["stats"]["E"]["E6"] for a, b in zip(p0, p1)], k=K)
    same = {e: all(a["stats"]["E"][e] == b["stats"]["E"][e] for a, b in zip(p0, p1)) for e in ("E1", "E2", "E3", "E9")}
    F2 = {"E6_change": ch, "unmoved_bit_identical": same, "pass": ch["sign"] == "+" and all(same.values())}
    rbq, rb = _load(L, "RBQ", SEEDS), _load(L, "RB", SEEDS)
    F4 = {"E4_differs_every_seed": all(a["stats"]["E"]["E4"] != b["stats"]["E"]["E4"] for a, b in zip(rbq, rb)),
          "E4_RB": float(np.mean([r["stats"]["E"]["E4"] for r in rb])),
          "E4_RBQ": float(np.mean([r["stats"]["E"]["E4"] for r in rbq]))}
    floor_ok = F0 and all(F1) and F2["pass"]
    F3 = {c: floor_f3([r["stats"]["comp"][c]["g"] for r in rbq]) for c in ROW}
    out["floor"] = {"F0_null": F0, "F1_reproduces_H1_Vbc": F1, "F2_plant_R55": F2, "F3_resolution": F3, "F4_H2_not_inert": F4,
                    "verdict": "FLOOR PASS" if floor_ok else "FLOOR FAIL: NOT READ"}
    if not floor_ok:
        out["verdict"] = "FLOOR FAIL: NOT READ"
        return _write(out)
    res = {}
    for nm, recs in (("RBQ", rbq), ("RB", rb)):
        res[nm] = {}
        for c in ROW + READ:
            gs = [r["stats"]["comp"][c]["g"] for r in recs]
            ds = [r["stats"]["comp"][c]["d"] for r in recs]
            s = summarise(gs, ds)
            s["sd_pooled_mean"] = float(np.mean([r["stats"]["comp"][c]["sd_pooled"] for r in recs]))
            sub = [r for r in recs if r["seed"] in SEEDS16]
            s16 = summarise([r["stats"]["comp"][c]["g"] for r in sub], [r["stats"]["comp"][c]["d"] for r in sub])
            s["reading_16_seeds"] = {"g": s16["g"], "se_g": s16["se_g"], "label": s16["primary"]["label"]}
            res[nm][c] = s
    out["comparisons"] = res
    states = {}
    for c in ROW + READ:
        a, b = res["RBQ"][c]["primary"], res["RB"][c]["primary"]
        if c in ROW and not F3[c]["pass"]:
            st_ = "PLANT TOO SMALL AT THIS MARGIN: NOT READ"
        else:
            st_ = a["label"]
        if a["label"] != b["label"]:
            st_ += " (ADVICE DEPENDS ON H2: RB reads " + b["label"] + ")"
        states[c] = st_
    out["states"] = states
    # row 210: quitting's share of E1 on each base
    r210 = {}
    for nm, recs in (("RBQ", rbq), ("RB", rb)):
        e1 = np.array([r["stats"]["E"]["E1"] for r in recs])
        e2 = np.array([r["stats"]["E"]["E2"] for r in recs])
        g1 = np.array([r["stats"]["comp"]["E1"]["g"] for r in recs])
        g2 = np.array([r["stats"]["comp"]["E2"]["g"] for r in recs])
        diff = paired_sign(e1 - e2, k=K)
        dg = paired_sign(g1 - g2, k=K)
        rng = np.random.default_rng(210)
        sh = []
        for _ in range(4000):
            i = rng.integers(0, len(e1), len(e1))
            sh.append((e1[i].mean() - e2[i].mean()) / e1[i].mean())
        e2s = paired_sign(e2, k=K)
        lab_ = ("E1: SPACING LEADS WITHOUT QUITTING" if e2s["sign"] == "+" else
                "E1: CARRIED BY QUITTING" if diff["sign"] == "+" else "E1: QUITTING'S SHARE UNRESOLVED")
        r210[nm] = {"E1": paired_sign(e1, k=K), "E2": e2s, "E1_minus_E2": diff, "E1_minus_E2_g": dg,
                    "share": float((e1.mean() - e2.mean()) / e1.mean()), "share_95": np.percentile(sh, [2.5, 97.5]).tolist(),
                    "label": lab_}
        if lab_ == "E1: QUITTING'S SHARE UNRESOLVED":
            r210[nm]["design"] = design_needed(dg["mean"], float(np.std(g1 - g2, ddof=1)), M, len(e1))
    out["row210"] = r210
    out["verdict"] = "FLOOR PASS; READ"
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in out if k not in ("comparisons",)}, indent=1, default=str))
    for nm, d in out.get("comparisons", {}).items():
        for c, s in d.items():
            print(nm, c, f"g {s['g']:+.4f} (SE {s['se_g']:.4f}) d {s['d']:+.4f} (SE {s['se_d']:.4f})",
                  f"P+ {s['P_plus']:.3f} {[round(x, 3) for x in s['P_plus_95']]}", s["primary"]["label"],
                  s["primary"].get("design", ""), "| 16:", s["reading_16_seeds"]["label"], "| sens", s["sensitivity"])
    return out


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 1.5), "report": report}[sys.argv[1]]()
