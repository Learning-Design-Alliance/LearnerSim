"""
Fix-queue row 248 (David, 20 Nov 2026): the SIGN of the category-similarity moderator of interleaving as a
known answer, SIM1, sign only and reported only for V1, never a size. Built on row 240's readout
(diag/row240_similarity_gradient.py grad_readout; diag/README.md "Row 240"; diag/out/row240/). DEVELOPMENT EVIDENCE ON
SPENT SEEDS: a floor and a re-read through the staged known-answer code, not a fit, a registration or a flight.
It opens no corpus and reads nothing unpublished; ASSISTments 2012 stays reserved. No file is edited: the change to
diag/known_answers.py is staged as diag/row248_ka_similarity.patch (flag SIM_SIGN_IN_BATTERY, default off), applied
here only to scratch copies, and every world constant is set on a clone. This docstring is the pre-registration; it is
committed alone, before the patch and before any run of this script (no smoke run was made).

THE TARGET (sign only). Brunmair & Richter 2019, Psychological Bulletin 145(11), 1029-1052, doi:10.1037/bul0000209,
read 20 Nov (diag/SOURCE-CHECKS.md "Row 93"): the interleaving benefit rises with the rated similarity BETWEEN
categories (Table 3, p. 1043: +.41 Model 2, +.22 Model 3, +.08 ns with outliers kept). The coefficients are g per unit of
a standardised material rating with no SEs printed, so only the sign "+" is used. A between-study meta-regression over
rated materials, confounded with material type (p. 1048): makes it a known answer that is REPORTED ONLY and SIGN
ONLY for V1. It never enters Z, a size band, PUBLISHED or any verdict that gates.

THE STAGED CHANGE (diag/row248_ka_similarity.patch, against HEAD's diag/known_answers.py; two hunks):
  1. After the B2 source-design block: SIM_SIGN_IN_BATTERY = False; SIM1 (id "SIM1", design B5, interleaved minus
     blocked at the immediate check, all learners, expected "+", size None, J 12, sign at k 3, the readout and the
     source named); SIGN_ONLY = {}; sim_sign(stats, k) (row 240's statistic: per seed, the stratum, the OLS slope of g_j
     on the triple's mean drawn similarity x_j; b = mean over seeds, SE = seed SD / sqrt(S); sign at k SE: RISES /
     FALLS / FLAT; NO VARIATION where every x_j is equal; each with its verdict string). With the flag on, SIGN_ONLY =
     {"SIM1": SIM1} and REPORTED_ONLY gains "SIM1".
  2. After PUBLISHED is built: an assertion that no sign-only id is in PUBLISHED, PUBLISHED_SENS, CONTRASTS or SPECS.
  SIM1 is a slope over a redraw, not a contrast between two arms of one design, so it is not added to CONTRASTS (whose
  scorer, contrast(), reads two arms of one design). Being outside SPECS, CONTRASTS and PUBLISHED is what keeps it out
  of Z, the bands and the gating verdicts; REPORTED_ONLY records its role.
  Adopting it (David): set SIM_SIGN_IN_BATTERY True. A new script gets B2's source design by default (Source
  Amendment 5); this file reads no B2 record and runs only B5's design, which no amendment of B2 touches, so it needs
  no entry in SPECS_PRE_B2SRC_READERS.

THE READOUT (grad248 below): row 240's grad_readout, copied with one generalisation, the plant's arm and slots. B5's
plan (known_answers.SPECS["B5"]: lesson day 0, one session of 11 attempts per skill, blocked against interleaved, checks
next day and 7 days after; maths q 5, 6, 7; start year 2 day 181) on one warm world per seed; as built, then J 12 triples
whose two pair similarities (5-6, 6-7) are redrawn from U(0, SIM_MAX) on the stream [seed, 9945, j], both arms on
branches. g_j = interleaved minus blocked at the day-1 check over the pooled SD. Modes:
  HOST  redraw only (row 240's mode redraw).
  PPOS  + P = 1.0 to the INTERLEAVED arm's discrimination on the triple's two pairs after its practice (row 240's FP
        plant exactly): that arm confuses less at the check, the more so the more similar the pair: a planted "+".
  PNEG  + P = 1.0 to the BLOCKED arm's discrimination on the triple's two pairs after its practice: the reference arm
        confuses less, the more so the more similar: a planted "-", the mirror of PPOS through the same path.
  IN    + P = 1.0 to the interleaved arm's discrimination on the SCIENCE domain's pair slots 5-6 and 6-7 (row 240's
        inert slots: ahead of that domain's curriculum at q 4, so no choice in the session, the school day or the check
        reads them; discrimination enters only as sim[k] / (1 + exp(discrim[k])) at the chosen item's pairs).
Host: SO06, discrimination/spacing-only at its row 92-93 point (the release base + DISC_G 0; SIM_MAX .6), where
nothing grows, as row 240's plant. The spec is row 240's SO06 exactly: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1,
DISC_G 0, harness evaluate.R58_DESIGN_FIX; QUIT_CURVE 0 (world.py's default); rows 72/73's flags off. N 400, seeds 0-7
(spent). Jobs: 4 modes x 8 seeds = 32.

THE KNOWN ANSWER IS READ ON ROW 240'S KEPT RECORDS (diag/out/row240/records/grad-n400-j12/edit/<form>), scored by the
patched known_answers.sim_sign with the flag on: REL (the release base), SO06 (spacing-only), NONE (discrimination/none:
SIM_MAX 0); beside, deciding nothing: S230, SO20, RBQ. DISCLOSED: row 240's report.json already prints these forms'
slopes and labels (REL +.481, SE .028, RISES; SO06 -.079, SE .021, FALLS; NONE no variation, g +.020), so the read is a
re-scoring through the known-answer code of values seen before this was written, not a blind test. What is new is that
the battery's own code produces them, and the floor below.

CONTROL CENTRES, COMPUTED BEFORE REGISTRATION (CLAUDE.md; row 240 registered the wrong one):
  IN minus HOST: exactly 0. Every triple's arm results are identical (no read path), so every per-seed slope
    difference is 0.0 by construction; any non-zero value, of any size, fails.
  Deranged x within seed (each seed's 12 x_j deranged among its triples, no triple keeps its own): for any data the
    expectation is exactly -b_s / (J - 1) per seed, so the null of b is centred at -b / 11 (row 240's Amendment 1,
    (4)). On row 240's kept records: REL -0.481400 / 11 = -0.043764; SO06 +0.079254 / 11 = +0.007205.
  Ordinary permutation (identity allowed), beside: centred at 0.
  PPOS minus HOST: no arithmetic centre; its direction is "+" by construction and its size is row 240's FP, +.529
    (SE .017), which R2 below requires this readout to reproduce bit for bit. PNEG minus HOST: direction "-" by
    construction; size not known in advance (prior below).

DETECTION FLOOR (all must pass, else "ROW 248: NOT READ: <checks>"; a failure is fixed only by a dated amendment
committed before the read it affects):
  N0 OFF = HEAD: the patch applied to a scratch copy of HEAD's known_answers.py (outside the repository: inside it `git
     apply` skips paths silently), imported with the flag off: canonical digest of [SPECS, CONTRASTS, PUBLISHED,
     sorted(REPORTED_ONLY)] equals HEAD's (the unpatched copy imported the same way), and SIGN_ONLY is empty.
  N1 ON KEEPS EVERYTHING THAT GATES: with the flag on, the digest of [SPECS, CONTRASTS, PUBLISHED, PUBLISHED_SENS]
     equals HEAD's; REPORTED_ONLY is HEAD's plus "SIM1" exactly; every contrast's reported-only status is unchanged;
     SIGN_ONLY is {"SIM1": SIM1} with expected "+" and size None; "SIM1" is in none of SPECS, CONTRASTS, PUBLISHED.
  R1 REPRODUCTION FROM RECORDS: the on-module's sim_sign on row 240's kept REL records (seeds 0-7) gives b and SE equal
     to row 240's report.json forms.REL b and se to 1e-12, and the same for SO06; on NONE it gives NO VARIATION with g
     mean and SE equal to report.json's.
  R2 READOUT REPRODUCTION: HOST records' digests equal row 240's kept grad-n400-j12 SO06 records', and PPOS's equal row
     240's kept grad-plant-n400-j12 SO06 records', every seed 0-7 (this copy of the readout, on today's tree, is row
     240's).
  FP+ PLANTED POSITIVE: PPOS minus HOST, per-seed sim_sign slopes paired by seed, "+" at 3 SE (sign, not |.|); and
     sim_sign on PPOS alone labels RISES.
  FP- PLANTED NEGATIVE: PNEG minus HOST "-" at 3 SE; sim_sign on PNEG alone labels FALLS.
  FI INERT: IN's every triple digest equals HOST's triple j, every seed, and every per-seed slope difference is exactly
     0.0 (its centre).
  DR DERANGED: 4000 derangements (rng 20261248) of x within each seed of row 240's kept REL and SO06 records, b by the
     on-module's sim_sign: |null mean - (-b / 11)| <= .25 x null SD, on both. Beside: the permutation null's mean and SD
     (centre 0), the share of deranged draws sim_sign labels RISES, and the share with |b_null| >= |b|.
  RES RESOLUTION: SE(b, REL) <= |FP+ change| / 3 and <= |FP- change| / 3. If it fails, a FLAT label below reads "FLAT,
     NOT RESOLVED: NOT READ" (RISES and FALLS stand).

VERDICTS (registered; reported only; nothing gates):
  Per form F in base (REL), discrimination/spacing-only (SO06), discrimination/none (NONE):
    "ROW 248 <F>: " + sim_sign's verdict, i.e. one of
      "SIM1 (REPORTED ONLY, SIGN ONLY): RISES (slope <b> g per unit similarity, SE <se>, <S> seeds x <J> triples): SIGN
       REPRODUCED (Brunmair & Richter 2019: +)"
      "SIM1 (REPORTED ONLY, SIGN ONLY): FLAT (...): SIGN NOT REPRODUCED"  (under RES failing: "FLAT, NOT RESOLVED: NOT
       READ")
      "SIM1 (REPORTED ONLY, SIGN ONLY): FALLS (...): SIGN NOT REPRODUCED (WRONG DIRECTION)"
      "SIM1 (REPORTED ONLY, SIGN ONLY): NO SIMILARITY VARIATION: SIGN NOT REPRODUCED (g <g>, SE <se>, the same for every
       triple)"
  "ROW 248 SIM1 FOR ROW 93 (REPORTED ONLY; NO Z, NO BAND, NOTHING GATES): base <label>, spacing-only <label>, none
    <label>; <n> of 3 forms reproduce the sign"
  "ROW 248 RECOMMENDATION: APPLY diag/row248_ka_similarity.patch WITH SIM_SIGN_IN_BATTERY True (SIM1 reported only, sign
    only; SPECS, CONTRASTS and PUBLISHED unchanged, so Z, the bands and every gating verdict are unchanged)" if the floor
    passes and the base RISES; "... APPLY ... ; THE RELEASE BASE DOES NOT REPRODUCE THE SIGN (<label>): DISCLOSED" if the
    floor passes and the base does not; "ROW 248 RECOMMENDATION: NONE (FLOOR FAILED)" otherwise.
  Beside, deciding nothing: S230, SO20, RBQ's sim_sign verdicts; the plants' slopes; the null summaries.

PRIORS (written before any run; the read values are disclosed above). R1 and R2 pass exactly (same formula, same
  readout; today's tree differs from row 240's only by a draw-free log column in world.py and a docstring in
  evaluate.py). FP+ +.529 (row 240's). FP- about -.4 to -.6 (the blocked arm's check confusion lowered by the same factor;
  host blocked arm's immediate slope is -.193 per unit, so there is room). FI exactly 0. DR centres as computed above.
  Reads: base RISES, spacing-only FALLS, none NO VARIATION: 1 of 3 reproduce the sign.

PLACEMENT (local only). Row 240's kept SO06 grad and plant records took 19.5-22.0 s
  a job at N 400, J 12; 32 jobs, about 11 core-minutes, about 4 minutes wall at three workers (nice 10, one BLAS thread
  each), far under the one-hour line, so no placement table. Peak memory about .4 GB a worker. Launched detached with a
  tracked watcher. Scratch under shared.paths.scratch_root()/row248 (LDA_SCRATCH_DIR, a working copy; outside
  the repository), deleted at the end; records kept in diag/out/row248/records/.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row248_similarity_ka.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row248_similarity_ka.py go       # the 32 jobs
    LDA_SCRATCH_DIR=<scratch> python3 diag/row248_similarity_ka.py report               # floor, then the reads
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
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

SCR = _paths.scratch_root() / "row248"
OUT = HERE / "out" / "row248"
KEEP = OUT / "records"
R240 = HERE / "out" / "row240"
R240_KEEP = R240 / "records"
KAPATCH = HERE / "row248_ka_similarity.patch"
KAREL = f"{WMREL}/diag/known_answers.py"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = list(range(8))
J = 12
N = 400
K3 = 3.0
P = 1.0
DRAWS, RNG = 4000, 20261248
TOL = 1e-12
DF = {"evaluate.R58_DESIGN_FIX": True}
REL_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
SPECS = {"SO06": {"set": {**REL_SET, "DISC_G": 0.0}, "harness": dict(DF)}}
MODES = {"HOST": {"plant": 0.0}, "PPOS": {"plant": P, "arm": "interleaved", "at": "triple"},
         "PNEG": {"plant": P, "arm": "blocked", "at": "triple"}, "IN": {"plant": P, "arm": "interleaved", "at": "science"}}
FORMS = {"REL": "base", "SO06": "discrimination/spacing-only", "NONE": "discrimination/none"}
BESIDE = ("S230", "SO20", "RBQ")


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


def grad248(root, spec, seed, params):
    """Row 240's grad_readout (mode redraw), with the plant's arm and slots as parameters: plant 0 is row 240's redraw;
    plant P on the interleaved arm at the triple is row 240's plant."""
    import numpy as np
    import clone_lab as CL_
    KA = CL_.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL_._assert_tree(root)
    plant = float(params.get("plant", 0.0))
    p_arm, p_at = params.get("arm"), params.get("at")
    assert plant == 0.0 or (p_arm in ("interleaved", "blocked") and p_at in ("triple", "science")), params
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
    plant_slots = inert_pairs if p_at == "science" else pairs
    smax = float(W.R101_SIM_MAX if getattr(W, "R101", 0) else W.SIM_MAX)
    orig = E.practice
    rec = {"disc": None, "hits": 0}

    def practice(W_, b, op, tg, *a, **kw):
        r = orig(W_, b, op, tg, *a, **kw)
        if op.get("order") == "interleaved":
            rec["disc"] = float(b.discrim[:, pairs].mean())
        if plant and op.get("order") == p_arm:
            b.discrim[:, plant_slots] += plant
            rec["hits"] += 1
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
        st0 = {k: _arm_stats(v) for k, v in res0.items()}
        asbuilt = {"sim_pairs": [float(w.sim[k]) for k in pairs], "arms": st0,
                   "g": _g(st0["interleaved"], st0["blocked"]), "disc_int": disc0, "digest": CL_.digest(res0)}
        reps = []
        for j in range(int(params["J"])):
            s = np.random.default_rng([int(seed), 9945, j]).uniform(0.0, smax, 2)
            wj = W.branch(w)
            for kk, v in zip(pairs, s):
                wj.sim[kk] = v
            res, disc = arms(wj)
            st = {k: _arm_stats(v) for k, v in res.items()}
            reps.append({"j": j, "x": float(s.mean()), "g": _g(st["interleaved"], st["blocked"]),
                         "g_d7": _g(st["interleaved"], st["blocked"], "delayed_7"),
                         "imm": [st["interleaved"]["immediate"][0], st["blocked"]["immediate"][0]],
                         "disc_int": disc, "digest": CL_.digest(res)})
    finally:
        E.practice = orig
    CL_._assert_tree(root)
    took = {k: getattr(W, k) for k in spec.get("set", {})}
    stats = {"plant": plant, "arm": p_arm, "at": p_at, "plant_slots": plant_slots, "hits": rec["hits"], "smax": smax,
             "asbuilt": asbuilt, "reps": reps, "took": took}
    return {"stats": stats, "digest": CL_.digest({"a": asbuilt["digest"], "r": [r["digest"] for r in reps]})}


# ------------------------------------------------------------------------------------------------ the lab (parent side)
def rd(mode):
    return Readout.custom("row248_similarity_ka:grad248", {"n": N, "J": J, **MODES[mode]},
                          name=f"r248-{mode.lower()}-n{N}-j{J}")


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/row248_similarity_ka.py"])
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def go():
    L = lab()
    jobs = [L.job(rd(m), "edit", "SO06", s, pythonpath=PYPATH) for m in MODES for s in SEEDS]
    r = L.run(jobs, workers=WORKERS)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    print("left", r.get("left"), "failed", len(r.get("failed", [])), flush=True)


def _mine(mode):
    x = CL.load_kept(KEEP, rd(mode), "edit", "SO06", SEEDS)
    assert [q["seed"] for q in x] == SEEDS, f"missing {mode}"
    return x


def _r240(readout, form):
    x = CL.load_kept(R240_KEEP, readout, "edit", form, SEEDS)
    assert [q["seed"] for q in x] == SEEDS, f"row 240 {readout} {form} missing"
    return x


def _ka_text(patched: bool) -> str:
    t = subprocess.check_output(["git", "show", f"HEAD:{KAREL}"], cwd=REPO).decode()
    if not patched:
        return t
    import shutil
    d = SCR / "kapatch"
    shutil.rmtree(d, ignore_errors=True)
    (d / KAREL).parent.mkdir(parents=True)
    (d / KAREL).write_text(t)
    subprocess.check_call(["git", "init", "-q", "."], cwd=d)
    subprocess.check_call(["git", "apply", str(KAPATCH)], cwd=d)
    out = (d / KAREL).read_text()
    assert out != t and out.count("SIM_SIGN_IN_BATTERY = False\n") == 1, "patch did not apply"
    return out


def _ka_module(text: str, name: str):
    """Executed under the real file's name, so its paths (claims.yaml, row30_restudy) resolve as known_answers' do."""
    import types
    os.environ.setdefault("KA_SCRATCH", str(SCR / "ka-unused"))
    mod = types.ModuleType(name)
    mod.__file__ = str(HERE / "known_answers.py")
    sys.modules[name] = mod
    sys.path.insert(0, str(HERE))
    try:
        exec(compile(text, str(HERE / "known_answers.py"), "exec"), mod.__dict__)
    finally:
        sys.path.remove(str(HERE))
    return mod


def _dig(*objs):
    return CL.sha_bytes(CL.canon(list(objs)).encode())


def _gate(m):
    return _dig(m.SPECS, m.CONTRASTS, m.PUBLISHED, sorted(m.REPORTED_ONLY))


def _stats(recs):
    return [q["stats"] for q in recs]


def _null(KA, stats, derange: bool, seed):
    import numpy as np
    rng = np.random.default_rng(seed)
    base = [[dict(r) for r in s["reps"]] for s in stats]
    out = np.empty(DRAWS)
    rises = 0
    for t in range(DRAWS):
        fake = []
        for reps in base:
            n = len(reps)
            while True:
                p = rng.permutation(n)
                if not derange or not (p == np.arange(n)).any():
                    break
            xs = [reps[i]["x"] for i in p]
            fake.append({"reps": [{"x": x, "g": r["g"]} for x, r in zip(xs, reps)]})
        v = KA.sim_sign(fake)
        out[t] = v["b"]
        rises += v["label"] == "RISES"
    return out, rises / DRAWS


def floor(head, off, on):
    import numpy as np
    f = {}
    f["N0"] = {"off_gate_digest_equal": _gate(head) == _gate(off), "off_sign_only_empty": off.SIGN_ONLY == {}}
    cids = [c[0] for c in head.CONTRASTS]
    f["N1"] = {"on_gating_digest_equal": _dig(head.SPECS, head.CONTRASTS, head.PUBLISHED, head.PUBLISHED_SENS)
               == _dig(on.SPECS, on.CONTRASTS, on.PUBLISHED, on.PUBLISHED_SENS),
               "on_reported_only": sorted(on.REPORTED_ONLY) == sorted(set(head.REPORTED_ONLY) | {"SIM1"}),
               "on_contrast_status_unchanged": all((c in head.REPORTED_ONLY) == (c in on.REPORTED_ONLY) for c in cids),
               "on_sign_only": list(on.SIGN_ONLY) == ["SIM1"] and on.SIGN_ONLY["SIM1"]["expected"] == "+"
               and on.SIGN_ONLY["SIM1"]["size"] is None,
               "sim1_outside": "SIM1" not in on.SPECS and "SIM1" not in on.PUBLISHED
               and "SIM1" not in [c[0] for c in on.CONTRASTS]}
    rep240 = json.loads((R240 / "report.json").read_text())
    r1 = {}
    for form in ("REL", "SO06"):
        v = on.sim_sign(_stats(_r240("grad-n400-j12", form)))
        r1[form] = {"b": v["b"], "se": v["se"], "label": v["label"], "b_240": rep240["forms"][form]["b"],
                    "se_240": rep240["forms"][form]["se"],
                    "pass": abs(v["b"] - rep240["forms"][form]["b"]) <= TOL
                    and abs(v["se"] - rep240["forms"][form]["se"]) <= TOL}
    v = on.sim_sign(_stats(_r240("grad-n400-j12", "NONE")))
    r1["NONE"] = {"label": v["label"], "g_mean": v.get("g_mean"), "g_se": v.get("g_se"),
                  "pass": v["label"] == "NO VARIATION"
                  and abs(v["g_mean"] - rep240["forms"]["NONE"]["g_mean"]) <= TOL
                  and abs(v["g_se"] - rep240["forms"]["NONE"]["g_se"]) <= TOL}
    f["R1"] = r1
    mine = {m: _mine(m) for m in MODES}
    f["R2"] = {"HOST_vs_240_SO06": [a["digest"] == b["digest"] for a, b in
                                   zip(mine["HOST"], _r240("grad-n400-j12", "SO06"))],
               "PPOS_vs_240_plant": [a["digest"] == b["digest"] for a, b in
                                     zip(mine["PPOS"], _r240("grad-plant-n400-j12", "SO06"))]}
    sl = {m: on.sim_sign(_stats(mine[m])) for m in MODES}
    host = np.array(sl["HOST"]["per_seed"])
    fp = {}
    for m, want, lab_ in (("PPOS", "+", "RISES"), ("PNEG", "-", "FALLS")):
        ch = CL.paired_sign(np.array(sl[m]["per_seed"]) - host, k=K3)
        fp[m] = {"change": ch, "own": {k: sl[m][k] for k in ("b", "se", "label")},
                 "hits_every_seed": all(q["stats"]["hits"] > 0 for q in mine[m]),
                 "pass": ch["sign"] == want and sl[m]["label"] == lab_ and all(q["stats"]["hits"] > 0 for q in mine[m])}
    f["FP+"], f["FP-"] = fp["PPOS"], fp["PNEG"]
    d_in = (np.array(sl["IN"]["per_seed"]) - host).tolist()
    same = [all(a["digest"] == b["digest"] for a, b in zip(qi["stats"]["reps"], qh["stats"]["reps"]))
            for qi, qh in zip(mine["IN"], mine["HOST"])]
    f["FI"] = {"triples_identical": same, "slope_diff": d_in, "centre": 0.0,
               "hits_every_seed": all(q["stats"]["hits"] > 0 for q in mine["IN"]),
               "pass": all(same) and all(x == 0.0 for x in d_in) and all(q["stats"]["hits"] > 0 for q in mine["IN"])}
    dr = {}
    for i, form in enumerate(("REL", "SO06")):
        st = _stats(_r240("grad-n400-j12", form))
        b = on.sim_sign(st)["b"]
        nd, rises = _null(on, st, True, RNG + i)
        npm, _ = _null(on, st, False, RNG + 10 + i)
        c = -b / (J - 1)
        dr[form] = {"observed_b": b, "centre": c, "null_mean": float(nd.mean()), "null_sd": float(nd.std(ddof=1)),
                    "share_rises": rises, "share_abs_ge_obs": float(np.mean(np.abs(nd) >= abs(b))),
                    "perm_mean": float(npm.mean()), "perm_sd": float(npm.std(ddof=1)),
                    "pass": bool(abs(nd.mean() - c) <= .25 * nd.std(ddof=1))}
    f["DR"] = dr
    se_rel = r1["REL"]["se"]
    f["RES"] = {"se_REL": se_rel, "fp_pos": fp["PPOS"]["change"]["mean"], "fp_neg": fp["PNEG"]["change"]["mean"],
                "pass": se_rel <= abs(fp["PPOS"]["change"]["mean"]) / 3 and se_rel <= abs(fp["PNEG"]["change"]["mean"]) / 3}
    f["plants_beside"] = {m: {k: sl[m][k] for k in ("b", "se", "label")} for m in MODES}
    checks = {"N0": all(f["N0"].values()), "N1": all(f["N1"].values()), "R1": all(v["pass"] for v in r1.values()),
              "R2": all(all(v) for v in f["R2"].values()), "FP+": fp["PPOS"]["pass"], "FP-": fp["PNEG"]["pass"],
              "FI": f["FI"]["pass"], "DR": all(v["pass"] for v in dr.values())}
    f["checks"] = checks
    f["pass"] = all(checks.values())
    f["verdict"] = "ROW 248 FLOOR PASS" if f["pass"] else "ROW 248: NOT READ: " + ", ".join(
        k for k, v in checks.items() if not v)
    return f


def _form_verdict(v, resolved):
    s = v["verdict"]
    if v["label"] == "FLAT" and not resolved:
        s = s.replace(": FLAT (", ": FLAT, NOT RESOLVED: NOT READ (").replace("): SIGN NOT REPRODUCED", ")")
    return s


def report():
    head = _ka_module(_ka_text(False), "ka248_head")
    off = _ka_module(_ka_text(True), "ka248_off")
    t_on = _ka_text(True).replace("SIM_SIGN_IN_BATTERY = False\n", "SIM_SIGN_IN_BATTERY = True\n")
    on = _ka_module(t_on, "ka248_on")
    f = floor(head, off, on)
    rep = {"what": "row 248: SIM1, the sign of Brunmair & Richter 2019's between-category similarity moderator, as a "
                   "reported-only, sign-only known answer (diag/row248_similarity_ka.py; staged patch "
                   "diag/row248_ka_similarity.patch, off); development evidence on spent seeds",
           "clone_commit": lab().meta["commit"], "J": J, "N": N, "seeds": SEEDS, "floor": f}
    if f["pass"]:
        resolved = f["RES"]["pass"]
        forms, verd, beside = {}, {}, {}
        for p in list(FORMS) + list(BESIDE):
            v = on.sim_sign(_stats(_r240("grad-n400-j12", p)))
            v = {k: x for k, x in v.items() if k != "per_seed"} | {"per_seed": v.get("per_seed")}
            if p in FORMS:
                forms[p] = v
                verd[p] = f"ROW 248 {FORMS[p]}: " + _form_verdict(v, resolved)
            else:
                v["verdict_beside"] = f"ROW 248 beside {p}: " + _form_verdict(v, resolved)
                beside[p] = v
        lab_ = {p: forms[p]["label"] for p in FORMS}
        n_rep = sum(x == "RISES" for x in lab_.values())
        rep.update({"forms": forms, "verdicts": verd, "beside": beside, "resolved": resolved,
                    "row93": (f"ROW 248 SIM1 FOR ROW 93 (REPORTED ONLY; NO Z, NO BAND, NOTHING GATES): base "
                              f"{lab_['REL']}, spacing-only {lab_['SO06']}, none {lab_['NONE']}; {n_rep} of 3 forms "
                              f"reproduce the sign")})
        rec = ("ROW 248 RECOMMENDATION: APPLY diag/row248_ka_similarity.patch WITH SIM_SIGN_IN_BATTERY True (SIM1 "
               "reported only, sign only; SPECS, CONTRASTS and PUBLISHED unchanged, so Z, the bands and every gating "
               "verdict are unchanged)")
        if lab_["REL"] != "RISES":
            rec += f"; THE RELEASE BASE DOES NOT REPRODUCE THE SIGN ({lab_['REL']}): DISCLOSED"
        rep["recommendation"] = rec
    else:
        rep["recommendation"] = "ROW 248 RECOMMENDATION: NONE (FLOOR FAILED)"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go()
    elif cmd == "report":
        r = report()
        print(r["floor"]["verdict"])
        for v in (r.get("verdicts") or {}).values():
            print(v)
        for v in (r.get("beside") or {}).values():
            print(v["verdict_beside"])
        print(r.get("row93", ""))
        print(r["recommendation"])
