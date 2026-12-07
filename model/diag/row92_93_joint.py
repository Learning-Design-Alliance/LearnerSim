"""
Fix-queue rows 92 and 93 (20 Nov 2026): the joint fit of the two discrimination rivals, discrimination/spacing-only
(DISC_G 0, SIM_MAX free) and discrimination/none (SIM_MAX 0), on the two known-answer terms that see the discrimination
path, B5 and IL1_d1, at each form's own best dial, beside the 33 targets row 31 already history-matched. DEVELOPMENT
EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: B5 and IL1_d1 were both used to set the base's discrimination dials
(rows 101, 227, 230), so nothing here is a test of the base form; it is a calibration contrast between forms,
each read at its own best. Not a registration, not a flight. This docstring is the pre-registration; it is committed
alone, before any run of this script. No pinned file is edited; nothing is adopted.

WHAT IS ALREADY ON RECORD (read before writing this; nothing below re-runs it).
  ROW 31 (emulator/emulator_v5.py, out/v5/match.json): spacing-only entered as the switch disc_spacing_only (DISC_G 0
    at the base's SIM_MAX .6) beside the varied constants; every configuration with it (c001, c011, c101, c111)
    SURVIVES on the 33 C2 rows plus LB_ratio_k (best max I [sealed], [sealed], [sealed], [sealed] against c000's [sealed]). B5 and IL1_d1
    are NOT among row 31's targets (keys_read: the 33 and LB_ratio_k), so row 31 is the 33-target half of the joint fit
    and says nothing about B5. discrimination/none was not entered (a fourth switch doubled the configurations past
    the budget); entering it is a new ensemble (row 31's run was 9 h at 3 workers for 8 configurations; 16 would be
    longer), not a cheap addition, and it could only read the 33 targets, on which the joint fit (diag/joint_fit.py,
    result-16seed-a5.json, at the base's constants) already reads none's targets-only score CANNOT TELL.
  JOINT FIT (diag/joint_fit.py, 16 seeds, floor pass with calibrated noise): spacing-only primary L +.48 [-.36, +1.34]
    CANNOT TELL (B5 the third term, -.88); none primary L -1.44 [-2.45, -.44] DATA LEAN TO BASE (B5 the first term,
    -.74). Both read at the base's constants, not refitted, under B5 as registered before SOURCE AMENDMENTS 3 and 4
    (B5's design and its spread have changed since), so the B5 term there is stale.
  ROW 101 (out/row101-discfit/): at B5's OLD design and spread, spacing-only's best B5 over SIM_MAX .3-2.0 was g +.027
    (z -2.49) and none's g +.018 (z -2.51) whatever DISC_G. Neither is measured on B5's current design (SOURCE
    AMENDMENT 3, Taylor & Rohrer's dose) and band (AMENDMENT 4, spread [sealed]), nor on IL1_d1's band since.
  (out/model-flags/report.json): base at the release dials (RBQ: SIM_MAX .6, DISC_G .08) B5 g +.128, z -1.60,
    IL1_d1 [sealed], z [sealed]; base at row 230's point (S230: SIM_MAX [sealed], DISC_G [sealed]) B5 g [sealed], z [sealed], IL1_d1 [sealed],
    z +.52.

WHAT THIS RUN ADDS: B5 (current design and band) and IL1_d1 (current band) for each rival at its own dial, on the same
  clone and instrument as records, so the B5 term of the joint fit is current and each form is at its best.

CLONE. lab/clone_lab.py Lab.freeze at HEAD (head/ = edit/ = HEAD; edits are on main). Scratch
  shared/paths scratch_root()/row92-93-joint; records kept in diag/out/row92-93-joint/records/. Spent seeds only
  (clone_lab asserts it): B5 seeds 0-5, IL1 seeds 0-3. Two worker processes at nice 10, one BLAS thread.
SPECS (all on RBQ: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, QUIT_CURVE 2, with evaluate.R58_DESIGN_FIX
  for B5; the T-prefixed twin carries the world constants only, for the IL readout):
  RBQ / TRBQ                  base form at the release dials (SIM_MAX .6, DISC_G .08)
  S230 / TS230                base form at its B5 point (SIM_MAX 2.0, DISC_G 1.28; row 230)
  SOx / TSOx, x in {03, 06, 10, 14, 20}: spacing-only, DISC_G 0 at SIM_MAX .3, .6, 1.0, 1.4, 2.0 (row 101's line; the
                              rival's own free dial)
  NONE / TNONE                none, SIM_MAX 0 (DISC_G .08)
  NONEG / (none)              none at DISC_G 1.28, B5 seed 0 only (floor F3)
READOUTS. b5tr-n400 (row230_il_b5_decomp.b5_readout on known_answers.SPECS["B5"], N 400) and ilr-stub-c2-n1500
  (model_flags.il_readout, mode stub, N 1500: IL1_d1), exactly.
  g per seed by rule (_g_b5: interleaved minus blocked at the immediate check over the pooled SD);
  zB5 = (gbar - 1.21) / sqrt(.65758^2 + .15^2 + se_g^2) (known_answers.PUBLISHED["B5"], read from the module);
  zIL = (Ibar - [sealed]) / sqrt([sealed]^2 + se_I^2) (targets.yaml's IL1_d1 band [[sealed], [sealed]], half-width unrounded as
  part_a computes it); J = zB5^2 + zIL^2.

FLOOR (nothing below F is read unless F1-F4 pass; else "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0 DETECTION FLOOR OF THE CUT (analytic, stated here before any run). At the cut |z| >= 3 the B5 term can disfavour
     a form only if its gbar <= 1.21 - 3 x sqrt(.65758^2 + .15^2) = -.813 (se_g ignored, which only lowers it), and the
     IL1_d1 term only if Ibar <= [sealed] - 3 x [sealed] = [sealed]. A form with no discrimination growth has no mechanism that
     reverses the interleaving contrast by that much in this world (row 101's rival g were -.03 to +.03), so the PRIOR
     is that NEITHER TERM CAN DISFAVOUR EITHER RIVAL: this instrument cannot see a "spacing-only" or "none" world as
     out of band. That is the floor's statement, and the run's job is to confirm the rivals' values sit above it.
  F1 REPRODUCTION: RBQ and S230 on b5tr-n400 seeds 0-5, and TRBQ and TS230 on ilr-stub seeds 0-3, have the digests of
     kept records (diag/out/model-flags/records/branch/<readout>/edit/<spec>/seed<s>.json); no world, patterns,
     evaluator, known_answers or claims change reached those since (git log..HEAD: rival terms, off).
  F2 THE SWITCHES TAKE: SO06 differs from RBQ on b5tr-n400 seed 0 (digest), and NONE differs from RBQ.
  F3 NONE IS THE SWITCH: NONEG seed 0 equals NONE seed 0 (digest): DISC_G is inert at SIM_MAX 0.
  F4 THE INSTRUMENT SEES THE PATH: S230 minus NONE in g, paired by seed over seeds 0-5, is > 0 at 3 paired SE (the
     discrimination path's B5 effect is visible at this N and seed count).

READS AND VERDICTS (fixed here; thresholds report, they do not discard; PLAYBOOK 12.0).
  Per form and point: gbar, se_g, zB5, Ibar, se_I, zIL, J. A form's BEST point is its point with the lowest J
  (spacing-only over its five SIM_MAX levels; none has one point; the base form over RBQ and S230).
  Per rival:
    "TESTED: DISFAVOURED ON B5 IN THE JOINT FIT (best zB5 <z>, IL1_d1 z <z>)" if at EVERY one of its points |zB5| >= 3
       or |zIL| >= 3 (no dial brings both inside the cut), with row 31's 33-target survival beside it;
    else "THE JOINT FIT CANNOT DISFAVOUR <rival>: best zB5 <z>, zIL <z> at <point> (cut 3)".
  Graded, beside (decides nothing; a weight, never a verdict): L = -(J_rival_best - J_base) / 2 against the base at
    the release dials (RBQ) and against the base's B5 point (S230), with a 95% parametric interval (20000 draws, rng
    20261120: each form's gbar and Ibar drawn about the mean with its seed SE, z and J recomputed per draw; the rival's
    best point re-chosen per draw), labelled DATA LEAN TO BASE (interval below 0) / DATA LEAN TO RIVAL (above 0) /
    CANNOT TELL, and exp(L). CAVEAT carried on every LEAN TO BASE: the base's B5 point was fitted to B5 and the release
    base was not, so the lean against S230 is the calibration, and the lean against RBQ is a lean against a base that
    misses B5 itself.
  ROWS 92 AND 93 (the settled outcome of the joint-fit half): if neither rival is disfavoured, "ROWS 92 AND 93: THE
    JOINT FIT CANNOT SEPARATE THE RIVALS FROM THE BASE (B5 AND IL1_d1 ARE CALIBRATION CONTRASTS, EVERY FORM WITHIN
    THE CUT); SETTLING WAITS ON A SEPARATING DESIGN: B10 (ROW 229) FOR ROW 92, THE SIMILARITY MODERATOR FOR ROW 93".
  PRIORS: RBQ and S230 as (F1 makes them exact). Spacing-only: gbar about 0 to +.05 at every SIM_MAX (zB5 about
    [sealed] to [sealed]), IL1_d1 below its band (zIL about [sealed] to [sealed]); none: gbar about 0, zB5 about [sealed], IL1_d1 about 0
    to .3. So "CANNOT DISFAVOUR" for both; L against RBQ small (about -.3 to -1), against S230 about -2.5 to -3.

PLACEMENT: 49 b5tr-n400 jobs (15-42 s each) and 32 ilr-stub jobs (row
  230: 37 s single; expected about 100 s) at two workers: about 45 minutes, under the one-hour line, so no
  placement table; local, launched detached with a tracked watcher. Measured times go in the report.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row92_93_joint.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row92_93_joint.py go [hours]   # floor jobs, then reads; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row92_93_joint.py report                  # diag/out/row92-93-joint/report.json
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row92-93-joint"
OUT = HERE / "out" / "row92-93-joint"
KEEP = OUT / "records"
FLAGS_KEEP = HERE / "out" / "model-flags" / "records" / "branch"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 2  # at most two local processes
B5_SEEDS = [0, 1, 2, 3, 4, 5]
IL_SEEDS = [0, 1, 2, 3]
K3, CUT = 3.0, 3.0
DRAWS, RNG = 20000, 20261120
DF = {"evaluate.R58_DESIGN_FIX": True}
RBQ_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "QUIT_CURVE": 2}
SO_LEVELS = {"03": .3, "06": .6, "10": 1.0, "14": 1.4, "20": 2.0}
POINTS = {"RBQ": {}, "S230": {"SIM_MAX": 2.0, "DISC_G": 1.28}, "NONE": {"SIM_MAX": 0.0}}
POINTS.update({f"SO{k}": {"SIM_MAX": v, "DISC_G": 0.0} for k, v in SO_LEVELS.items()})
FORMS = {"base": ["RBQ", "S230"], "discrimination/spacing-only": [f"SO{k}" for k in SO_LEVELS],
         "discrimination/none": ["NONE"]}
SPECS = {}
for _p, _d in POINTS.items():
    SPECS[_p] = {"set": {**RBQ_SET, **_d}, "harness": dict(DF)}
    SPECS["T" + _p] = {"set": {**RBQ_SET, **_d}}
SPECS["NONEG"] = {"set": {**RBQ_SET, "SIM_MAX": 0.0, "DISC_G": 1.28}, "harness": dict(DF)}

_RD = {}


def rd(name):
    if not _RD:
        KA = CL.known_answers_module()
        _RD.update({
            "b5": Readout.custom("row230_il_b5_decomp:b5_readout", {"n": 400, "specs": {"TR": KA.SPECS["B5"]}},
                                 name="b5tr-n400"),
            "il": Readout.custom("model_flags:il_readout", {"n": 1500, "mode": "stub"}, name="ilr-stub-c2-n1500"),
        })
    return _RD[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def floor_jobs(L):
    J = [L.job(rd("b5"), "edit", sp, s, pythonpath=PYPATH) for sp in ("RBQ", "S230", "NONE") for s in B5_SEEDS]
    J += [L.job(rd("b5"), "edit", sp, 0, pythonpath=PYPATH) for sp in ("SO06", "NONEG")]
    J += [L.job(rd("il"), "edit", sp, s, pythonpath=PYPATH) for sp in ("TRBQ", "TS230") for s in IL_SEEDS]
    return J


def read_jobs(L):
    J = [L.job(rd("b5"), "edit", p, s, pythonpath=PYPATH) for p in POINTS for s in B5_SEEDS]
    J += [L.job(rd("il"), "edit", "T" + p, s, pythonpath=PYPATH) for p in POINTS for s in IL_SEEDS]
    return J


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _rec(L, r, spec, seed):
    x = L.load(rd(r), "edit", spec, [seed], strict=True)
    assert x, f"missing {r} {spec} s{seed}"
    return x[0]


def _g_b5(rec):
    s = rec["stats"]["summary"]["TR"]
    x, y = s["interleaved"]["immediate|all"], s["blocked"]["immediate|all"]
    return (x[0] - y[0]) / math.sqrt((x[1] + y[1]) / 2)


def floor_report(L):
    import numpy as np
    f1 = {}
    for r, sp, seeds in (("b5", "RBQ", B5_SEEDS), ("b5", "S230", B5_SEEDS), ("il", "TRBQ", IL_SEEDS), ("il", "TS230", IL_SEEDS)):
        for s in seeds:
            old = json.loads((FLAGS_KEEP / rd(r).name / "edit" / sp / f"seed{s}.json").read_text())
            f1[f"{rd(r).name}|{sp}|s{s}"] = _rec(L, r, sp, s)["digest"] == old["digest"]
    d = {sp: _rec(L, "b5", sp, 0)["digest"] for sp in ("RBQ", "SO06", "NONE", "NONEG")}
    f2 = {"SO06_differs": d["SO06"] != d["RBQ"], "NONE_differs": d["NONE"] != d["RBQ"]}
    f3 = d["NONEG"] == d["NONE"]
    a = np.array([_g_b5(_rec(L, "b5", "S230", s)) for s in B5_SEEDS])
    b = np.array([_g_b5(_rec(L, "b5", "NONE", s)) for s in B5_SEEDS])
    dd = a - b
    se = float(dd.std(ddof=1) / math.sqrt(len(dd)))
    f4 = {"change_S230_minus_NONE": float(dd.mean()), "paired_se": se, "pass": bool(dd.mean() > K3 * se)}
    ok = all(f1.values()) and all(f2.values()) and f3 and f4["pass"]
    return {"F0": {"g_cut_B5": 1.21 - 3 * math.sqrt(.65758 ** 2 + .15 ** 2), "I_cut_IL1": 1.21 - 3 * .69977,
                   "note": "analytic, stated in the docstring before any run"},
            "F1_reproduction": f1, "F1": all(f1.values()), "F2": f2, "F3_none_is_the_switch": f3, "F4": f4,
            "pass": ok, "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return
    print("reads done" if _run(L, read_jobs(L), deadline) else "chunk ended (reads); run go again", flush=True)


def _band_hw():
    return math.sqrt(2 / 12 + 1.21 ** 2 / 48 + 0.25 ** 2 + 0.23)  # part_a's rule, unrounded


def point_stats(L):
    import numpy as np
    KA = CL.known_answers_module()
    size, spread, wid, _ = KA.PUBLISHED["B5"]
    hw = _band_hw()
    out = {}
    for p in POINTS:
        g = np.array([_g_b5(_rec(L, "b5", p, s)) for s in B5_SEEDS])
        il = np.array([float(_rec(L, "il", "T" + p, s)["stats"]["IL1_d1"]) for s in IL_SEEDS])
        se_g = float(g.std(ddof=1) / math.sqrt(len(g)))
        se_i = float(il.std(ddof=1) / math.sqrt(len(il)))
        zb = (float(g.mean()) - size) / math.sqrt(spread ** 2 + wid ** 2 + se_g ** 2)
        zi = (float(il.mean()) - 1.21) / math.sqrt(hw ** 2 + se_i ** 2)
        secs = [_rec(L, "b5", p, s).get("seconds") for s in B5_SEEDS] + [_rec(L, "il", "T" + p, s).get("seconds")
                                                                           for s in IL_SEEDS]
        out[p] = {"dials": POINTS[p], "B5_g": float(g.mean()), "B5_se": se_g, "zB5": zb, "IL1_d1": float(il.mean()),
                  "IL1_se": se_i, "zIL": zi, "J": zb ** 2 + zi ** 2, "B5_per_seed": g.tolist(),
                  "IL1_per_seed": il.tolist(), "seconds": secs}
    return out, (size, spread, wid, hw)


def _graded(pts, consts):
    import numpy as np
    size, spread, wid, hw = consts
    rng = np.random.default_rng(RNG)

    def draw(p):
        q = pts[p]
        g = q["B5_g"] + q["B5_se"] * rng.standard_normal(DRAWS)
        i = q["IL1_d1"] + q["IL1_se"] * rng.standard_normal(DRAWS)
        zb = (g - size) / math.sqrt(spread ** 2 + wid ** 2 + q["B5_se"] ** 2)
        zi = (i - 1.21) / math.sqrt(hw ** 2 + q["IL1_se"] ** 2)
        return zb ** 2 + zi ** 2
    Jd = {p: draw(p) for p in POINTS}
    res = {}
    for rival in ("discrimination/spacing-only", "discrimination/none"):
        Jr = np.min(np.vstack([Jd[p] for p in FORMS[rival]]), axis=0)
        Jr_hat = min(pts[p]["J"] for p in FORMS[rival])
        for ref in ("RBQ", "S230"):
            L_hat = -(Jr_hat - pts[ref]["J"]) / 2
            Ld = -(Jr - Jd[ref]) / 2
            lo, hi = (float(x) for x in np.quantile(Ld, [.025, .975]))
            lab_ = "DATA LEAN TO BASE" if hi < 0 else ("DATA LEAN TO RIVAL" if lo > 0 else "CANNOT TELL")
            res[f"{rival} vs base at {ref}"] = {"L": L_hat, "ci95": [lo, hi], "weight_expL": math.exp(L_hat),
                                                 "label": lab_ + (" (caveat: calibration contrast, docstring)"
                                                                  if lab_ == "DATA LEAN TO BASE" else "")}
    return res


def report():
    L = lab()
    f = floor_report(L)
    rep = {"what": "rows 92 and 93 joint read (diag/row92_93_joint.py); development evidence on spent seeds and spent "
                   "targets; a calibration contrast, not a test", "clone_commit": L.meta["commit"], "floor": f}
    if f["pass"]:
        pts, consts = point_stats(L)
        rep["points"] = pts
        rep["consts"] = {"B5_published": list(consts[:3]), "IL1_half_width": consts[3]}
        v5 = json.loads((WM / "emulator" / "out" / "v5" / "match.json").read_text())["per_config"]
        rows = {}
        for rival, ps in FORMS.items():
            best = min(ps, key=lambda p: pts[p]["J"])
            out_everywhere = all(abs(pts[p]["zB5"]) >= CUT or abs(pts[p]["zIL"]) >= CUT for p in ps)
            r = {"points": ps, "best": best, "best_zB5": pts[best]["zB5"], "best_zIL": pts[best]["zIL"],
                 "best_J": pts[best]["J"], "min_abs_zB5": min(abs(pts[p]["zB5"]) for p in ps)}
            if rival != "base":
                r["verdict"] = (f"TESTED: DISFAVOURED ON B5 IN THE JOINT FIT (best zB5 {pts[best]['zB5']:+.2f}, IL1_d1 z "
                                f"{pts[best]['zIL']:+.2f})" if out_everywhere else
                                f"THE JOINT FIT CANNOT DISFAVOUR {rival}: best zB5 {pts[best]['zB5']:+.2f}, zIL "
                                f"{pts[best]['zIL']:+.2f} at {best} (cut 3)")
            rows[rival] = r
        rows["discrimination/spacing-only"]["row31_33_targets"] = {
            c: {"survives": v5[c]["survives"], "best_max_I": v5[c]["best_max_I"]} for c in ("c001", "c011", "c101", "c111")}
        rows["discrimination/none"]["row31_33_targets"] = "not entered (docstring: a new ensemble, not a cheap addition)"
        rep["forms"] = rows
        rep["graded"] = _graded(pts, consts)
        none_dis = [r for r in ("discrimination/spacing-only", "discrimination/none")
                    if rows[r]["verdict"].startswith("TESTED")]
        rep["rows_92_93"] = ("ROWS 92 AND 93: THE JOINT FIT CANNOT SEPARATE THE RIVALS FROM THE BASE (B5 AND IL1_d1 ARE "
                             "CALIBRATION CONTRASTS, EVERY FORM WITHIN THE CUT); SETTLING WAITS ON A SEPARATING DESIGN: "
                             "B10 (ROW 229) FOR ROW 92, THE SIMILARITY MODERATOR FOR ROW 93") if not none_dis else \
            "DISFAVOURED: " + ", ".join(none_dis)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        r = report()
        print(r["floor"]["verdict"])
        for k, v in (r.get("forms") or {}).items():
            print(k, v.get("verdict", ""), "best", v["best"], round(v["best_zB5"], 3), round(v["best_zIL"], 3))
        for k, v in (r.get("graded") or {}).items():
            print(k, round(v["L"], 3), [round(x, 3) for x in v["ci95"]], v["label"])
        print(r.get("rows_92_93", ""))
