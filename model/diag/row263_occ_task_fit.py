"""
Fix-queue row 263 (20 Nov 2026, David: "Yes let's add the mechanism"): a learner's fit to a rich task that changes from
one sitting to the next. DEVELOPMENT EVIDENCE ON SPENT SEEDS: no constant is adopted and nothing here is a
registration. This docstring is the pass rule; it was committed before any run.

THE QUESTION. In the simulator a learner's fit to a rich task is almost entirely stable between sittings: in a crossed
person x task x occasion design on the P5 task set (diag/c1_rich_occasion.py), var(p x t) is 40-54 times
var(p x t x o, e). In the one published study of that design it is about half: Shavelson, Baxter & Gao (1993), CSE
Technical Report 361, Table 3, p. 12 (read in full): p x t .63, p x t x o 1.16, residual .08, ratio .63 / 1.24 = .508
(Disclosure 13; row 258c). Direction, abstract level only (full texts requested from David, both paywalled):
Ruiz-Primo, Baxter & Shavelson (1993), JEM 30, 41-53, doi:10.1111/j.1745-3984.1993.tb00421.x: over two occasions five
months apart the main error source was person x occasion, and students' procedures changed between occasions;
Shavelson, Ruiz-Primo & Wiley (1999), JEM 36, 61-71, doi:10.1111/j.1745-3984.1999.tb00546.x: task-sampling variability
is confounded with occasion, and both p x t and p x t x o are large. What sits in rich_score now that varies by sitting
is the day's state (person x occasion, shared across tasks), the cascade's wrong turn and rater noise; nothing that is
specific to a learner, a task and a sitting together. A decomposition on seed 0 at days 170/205 (scratch, 20 Nov):
var p x t 11.72 at defaults, 11.35 with CONTEXT_SD 0, 11.47 with CASCADE 0: the stable fit comes from knowledge of the
task's components, so the occasion term cannot be a re-share of an existing one and is added.

THE MECHANISM (edit/ only here; world.py gets the same edit, default off, once the null check passes):
  OCC_PT_SD (world.py, default 0.0 = HEAD): rich_score adds OCC_PT_SD * z to eta before the cascade, z ~ N(0, 1) per
  learner, task setting and calendar day, from its own stream ([seed, 9977, calendar day, context]), so no other draw
  moves and a task scored twice in one sitting shares the draw. Reading: the approach or procedure a learner takes to
  this task on this occasion (Ruiz-Primo et al. 1993), which also changes the chance of a wrong turn.

SIZE (fixed by formula before any switch-on run, not tuned). SIZE readout: head, base config, days 170 and 205 (the
source's May and October occasions, a summer apart), seeds 0-2, P5 tasks: v_pt and v_pto as in
c1_rich_occasion. OCC_PT_SD = sqrt(max(0, mean v_pt / .508 - mean v_pto)), rounded once to 2 decimals, written to
out/row263-occ-task-fit/size.json before the on spec exists.

READOUTS (spent seeds, the same for both arms, paired):
  OCC   the size readout's ratio v_pt / v_pto (base config, days 170/205, seeds 0-2).
  MAIN  patterns.main in full, config C2, N 1500 (row 250's readout_main), seeds 0-3.
  TGT   the 33 C2 targets (clone_lab Readout.targets(1500)), seeds 0-3.
  KA    the known-answer battery B1-B9 (clone_lab Readout.ka(), N 400), seeds 0-3.

PASS RULE (fixed here, before any run):
  P1 NULL. OCC_PT_SD 0 on edit/ against head/, seed 0: MAIN, TGT and KA digests identical. Else stop: nothing read.
  P2 EXPRESSES AND IS SIZED. On, seeds 0-2: the mean OCC ratio lies in [.30, .85] (the source's .51 has no SE and 26
     students; the cascade interacts with the term, so the formula is not exact). Below .30 or above .85: FAIL (size).
     Equal to the base on seed 0: FAIL, IS THE BASE.
  P3 KEEPS P5's SIZE. On MAIN, the mean P5_rich_pt over seeds 0-3 with the switch on lies in its fit band [[sealed], [sealed]]
     (targets.yaml P5_rich_pt clause size). A single-occasion design cannot tell p x t from p x t x o, so the new
     variance lands in P5_rich_pt; outside the band, the mechanism as sized costs a fit target: NOT A CANDIDATE AS SIZED.
  A valid candidate if P1, P2 and P3 pass. Whether it is adopted is a separate decision (David's): every TGT band
  verdict that flips is listed for him.
  READ AND REPORTED (not criteria): P5_rich_pt, P5_rich_p, P5_rich_t and P6_support (base, on, paired change); every
  MAIN statistic and TGT target whose paired |change| exceeds 3 SE, with sign; every MAIN band check and TGT band
  verdict that flips; every KA contrast whose paired change exceeds 3 SE. Rounded once, from the unrounded means.

    R263_SCRATCH=<scratch> python3 diag/row263_occ_task_fit.py size     # SIZE on head (writes size.json)
    R263_SCRATCH=<scratch> python3 diag/row263_occ_task_fit.py run      # P1, P2, then all readouts (resumable)
    R263_SCRATCH=<scratch> python3 diag/row263_occ_task_fit.py report   # writes out/row263-occ-task-fit/result.json
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
SEEDS = (0, 1, 2, 3)
OCC_SEEDS = (0, 1, 2)
SRC_RATIO = 0.63 / (1.16 + 0.08)
OUT = WM / "out" / "row263-occ-task-fit"
K = 3.0
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
sys.path.insert(0, str(HERE))
from row250_elim_correct import readout_main  # noqa: E402  (the same MAIN readout and digest)

EDITS = [
    ("world.py",
     "ELIM_NO_CORRECT = 1\n",
     "ELIM_NO_CORRECT = 1\n"
     "# Fix-queue row 263 (diag/row263_occ_task_fit.py), default 0.0 = the code before it: a rich task's fit that varies\n"
     "# by sitting (person x task x occasion; Shavelson, Baxter & Gao 1993), own stream per learner, setting and day.\n"
     "OCC_PT_SD = 0.0\n"),
    ("world.py",
     "    eta = (ability(level) - GAMMA_R * overload + ZETA * tau + CONTEXT_SD * w.x[idx, context]\n"
     "           + SUPPORT * support)\n",
     "    eta = (ability(level) - GAMMA_R * overload + ZETA * tau + CONTEXT_SD * w.x[idx, context]\n"
     "           + SUPPORT * support)\n"
     "    if OCC_PT_SD:  # row 263: this sitting's approach to this task; own stream per learner, setting and day\n"
     "        eta = eta + OCC_PT_SD * np.random.default_rng(\n"
     "            [int(w.seed), 9977, int(calendar(w.day)), int(context)]).standard_normal(N_LEARNERS)[idx]\n"),
]


def readout_occ(root, spec, seed, params):
    """p x t x o on the P5 task set, base config, days params d1 and d2 (c1_rich_occasion's estimator)."""
    import numpy as np
    os.environ["OVERRIDE"] = ",".join(f"{k}={v!r}" for k, v in spec.get("set", {}).items())
    import world as W
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    w = W.build(seed)
    d1, d2 = int(params.get("d1", 170)), int(params.get("d2", 205))
    rng = np.random.default_rng(7); idx = rng.choice(W.N_LEARNERS, 400, replace=False); tasks = []
    for _ in range(12):
        a1, a2 = rng.choice(W.TAUGHT, 2, replace=False)
        comps = sorted(set(W.comp(a1, q) for q in rng.choice(8, 3, replace=False))
                       | set(W.comp(a2, q) for q in rng.choice(8, 2, replace=False)))
        tasks.append((comps, len(tasks), rng.normal(scale=0.4)))

    def score():
        return np.column_stack([W.rich_score(w, idx, c, ctx, task_class=ctx % W.N_TASK_CLASSES) - dlt
                                for c, ctx, dlt in tasks])
    while w.day < d1:
        W.school_day(w)
    S1 = score()
    while w.day < d2:
        W.school_day(w)
    S2 = score()
    X = np.stack([S1, S2], 2)
    P, T, O = X.shape; g = X.mean()
    mp, mt, mo = X.mean((1, 2)), X.mean((0, 2)), X.mean((0, 1))
    mpt, mpo, mto = X.mean(2), X.mean(1), X.mean(0)
    ss_pt = O * ((mpt - mp[:, None] - mt[None, :] + g) ** 2).sum()
    ss_pto = ((X - mpt[:, :, None] - mpo[:, None, :] - mto[None, :, :] + mp[:, None, None] + mt[None, :, None]
               + mo[None, None, :] - g) ** 2).sum()
    ms_pt = ss_pt / ((P - 1) * (T - 1)); ms_pto = ss_pto / ((P - 1) * (T - 1) * (O - 1))
    v_pto = float(ms_pto); v_pt = float((ms_pt - ms_pto) / O)
    st = {"v_pt": v_pt, "v_pto": v_pto, "ratio": v_pt / v_pto}
    import hashlib
    return {"stats": st, "digest": hashlib.sha256(json.dumps(st, sort_keys=True).encode()).hexdigest()}


def _lab(need_on=True):
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("R263_SCRATCH")
    assert scr, "set R263_SCRATCH"
    lab = Lab(Path(scr) / "lab")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row263_occ_task_fit.py", f"{WMREL}/diag/row250_elim_correct.py"])
        lab.apply_edits(EDITS, label="row263")
    lab.add_spec("base", {})
    if need_on:
        size = json.loads((OUT / "size.json").read_text())
        lab.add_spec("on", {"set": {"OCC_PT_SD": size["OCC_PT_SD"]}})
    return lab, Readout


def _readouts(Readout):
    return {"MAIN": Readout.custom("row250_elim_correct:readout_main", {"n": 1500}, name="main-c2-n1500"),
            "TGT": Readout.targets(1500), "KA": Readout.ka()}


def _occ(Readout):
    return Readout.custom("row263_occ_task_fit:readout_occ", {"d1": 170, "d2": 205}, name="occ-170-205")


def _pp(lab, tree):
    return [lab.dir / tree / WMREL / "diag"]


def _jobs(lab, rd, tree, spec, seeds):
    return [lab.job(rd, tree, spec, s, pythonpath=_pp(lab, tree)) for s in seeds]


def size():
    lab, Readout = _lab(need_on=False)
    rd = _occ(Readout)
    lab.run(_jobs(lab, rd, "head", "base", OCC_SEEDS), workers=2)
    rows = lab.load(rd, "head", "base", OCC_SEEDS, strict=True)
    vpt = sum(r["stats"]["v_pt"] for r in rows) / len(rows)
    vpto = sum(r["stats"]["v_pto"] for r in rows) / len(rows)
    sd = round(math.sqrt(max(0.0, vpt / SRC_RATIO - vpto)), 2)
    OUT.mkdir(parents=True, exist_ok=True)
    rec = {"seeds": list(OCC_SEEDS), "per_seed": {r["seed"]: r["stats"] for r in rows}, "mean_v_pt": vpt,
           "mean_v_pto": vpto, "src_ratio": SRC_RATIO, "OCC_PT_SD": sd}
    (OUT / "size.json").write_text(json.dumps(rec, indent=1))
    print(rec, flush=True)


def run():
    lab, Readout = _lab()
    R = _readouts(Readout)
    lab.run([j for rd in R.values() for t in ("head", "edit") for j in _jobs(lab, rd, t, "base", [0])], workers=2)
    p1 = {}
    for name, rd in R.items():
        h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
        p1[name] = bool(h and e and h[0]["digest"] == e[0]["digest"])
    print("P1", p1, flush=True)
    if not all(p1.values()):
        return {"P1": p1, "verdict": "P1 FAIL: nothing read"}
    occ = _occ(Readout)
    lab.run(_jobs(lab, occ, "edit", "on", OCC_SEEDS), workers=2)
    r = [x["stats"]["ratio"] for x in lab.load(occ, "edit", "on", OCC_SEEDS, strict=True)]
    m = sum(r) / len(r)
    print("P2 ratio", m, flush=True)
    if not (0.30 <= m <= 0.85):
        return {"P1": p1, "P2": m, "verdict": "P2 FAIL (size)"}
    print(lab.run(_jobs(lab, R["MAIN"], "head", "base", SEEDS) + _jobs(lab, R["MAIN"], "edit", "on", SEEDS),
                  workers=2), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    tgt = lab.target_side_effects("on", seeds=SEEDS, readout=R["TGT"], workers=2)
    (OUT / "tgt.json").write_text(json.dumps(tgt, indent=1, default=float))
    ka = lab.ka_side_effects("on", seeds=SEEDS, readout=R["KA"], preflight=False, workers=2)
    (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float))


def _paired(h, e):
    seeds = sorted(set(h) & set(e))
    d = [e[s] - h[s] for s in seeds]
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1)) if len(d) > 1 else float("nan")
    return {"base": sum(h[s] for s in seeds) / len(seeds), "on": sum(e[s] for s in seeds) / len(seeds),
            "change": m, "se": sd / math.sqrt(len(d)), "n": len(d)}


def report():
    lab, Readout = _lab()
    R = _readouts(Readout)
    p1 = {}
    for name, rd in R.items():
        h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
        p1[name] = {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}
    occ = _occ(Readout)
    on_occ = {x["seed"]: x["stats"] for x in lab.load(occ, "edit", "on", OCC_SEEDS, strict=True)}
    size = json.loads((OUT / "size.json").read_text())
    m = sum(v["ratio"] for v in on_occ.values()) / len(on_occ)
    res = {"P1": p1, "size": size, "P2": {"on_per_seed": on_occ, "mean_ratio": m, "band": [0.30, 0.85],
                                          "pass": 0.30 <= m <= 0.85}}
    H = {r["seed"]: r["stats"] for r in lab.load(R["MAIN"], "head", "base", SEEDS, strict=True)}
    E = {r["seed"]: r["stats"] for r in lab.load(R["MAIN"], "edit", "on", SEEDS, strict=True)}
    keys = sorted(set.intersection(*(set(H[s]["stats"]) for s in H), *(set(E[s]["stats"]) for s in E)))
    main = {}
    for k in keys:
        hv = {s: H[s]["stats"][k] for s in H}
        ev = {s: E[s]["stats"][k] for s in E}
        if any(math.isnan(v) for v in list(hv.values()) + list(ev.values())):
            continue
        main[k] = _paired(hv, ev)
    p5 = main["P5_rich_pt"]
    res["P3"] = {**p5, "band": [0.45, 0.85], "pass": 0.45 <= p5["on"] <= 0.85}
    res["reported"] = {k: main[k] for k in ("P5_rich_pt", "P5_rich_p", "P5_rich_t", "P6_support") if k in main}
    res["main_moved"] = {k: v for k, v in main.items() if v["se"] > 0 and abs(v["change"]) > K * v["se"]
                         or (v["se"] == 0 and v["change"] != 0)}
    res["main_identical"] = sum(1 for v in main.values() if v["change"] == 0 and v["se"] == 0)
    res["main_n"] = len(main)
    ck = sorted(set.intersection(*(set(H[s]["checks"]) for s in H), *(set(E[s]["checks"]) for s in E)))
    flips = {}
    for c in ck:
        hb = sum(H[s]["checks"][c] for s in H)
        eb = sum(E[s]["checks"][c] for s in E)
        if hb != eb:
            flips[c] = {"base_pass_seeds": hb, "on_pass_seeds": eb, "of": len(SEEDS)}
    res["main_check_flips"] = flips
    for name in ("tgt", "ka"):
        res[name] = json.loads((OUT / f"{name}.json").read_text())
    ok1 = all(v["identical"] for v in p1.values())
    res["verdict"] = ("CANDIDATE (P1, P2, P3 pass)" if ok1 and res["P2"]["pass"] and res["P3"]["pass"]
                      else "NOT A CANDIDATE AS SIZED (P3)" if ok1 and res["P2"]["pass"] else "FAIL")
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    print(res["verdict"])
    return res


if __name__ == "__main__":
    {"size": size, "run": run, "report": report}[sys.argv[1]]()
