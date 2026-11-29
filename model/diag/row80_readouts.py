"""
Readouts for the SIGNATURE UNRESOLVED rivals (fix-queue row 80; rival screen Amendment 3, PLAYBOOK 12.2 step 2a), and
their expressibility floors rerun. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: no constant, target,
band or registry changes; no pinned file is edited (world.py, patterns.py and the simulator statistics are read in a
frozen clone; patterns.py's own T1 and PH statistics are called unchanged and reported beside the new readings). This
docstring is the pre-registration; it was committed before any job of this script ran.

ASKED. Five rivals could not be judged on their own effect (diag/out/rival-screen/table.md):
  chunking/none           DISC_H0 0      T1_dip_share is undefined when the rival removes every chunk event
  parental/none           PARENT_HELP 0  PH_supportive is undefined when the rival removes every help event
  memory/storage-retrieval MEM_SAV 1, SAV_K 1.0   no relearning-savings readout
  spacing/forgetting-only  SPACE_RULE none        E2 (quitting off) is already .003 in the base: no advantage to remove
  load/extraneous-design   EXT_ALL_ROUTES 1       no worse-versus-better presentation design (a split-attention known
                                                  answer needs a source)
The first four get a readout here (the cheap ones); the fifth is queued with its article requests (row 80).

READOUT R80 (one job per spec and seed, through lab/clone_lab.py; config C2's world constants, emulator_v2.R5; N 500,
the SIG readout's N). A plain run of two school years: W.build(seed), then W.school_day for every school day; no harness
branch touches the main stream (every reading is on W.branch). Readings:
  pre, post        W.test_score(W.branch(w), MATHS) at the start of school day SUMMER_AT (180) and after the last day
                   (patterns.main's pre_maths and post_maths are read on the main world; here on branches, so the run
                   is the plain curriculum).
  T1 (patterns.t1_transitions, called unchanged on the run's log): T1_dip_share, T1_events, and the defined reading
     X_T1_dip_rate = dips / eligible sequences, where an eligible sequence is a (learner, hyperedge) run of at least 60
     logged attempts (the shortest on which t1_transitions can read a dip: dn >= 10 and dn + 50 attempts). At zero
     chunk events it is 0 (no dip can occur), which is the value T1_dip_share lacks. X_T1_event_rate = events / eligible.
  PH (patterns.ph_parents, unchanged): PH_supportive, PH_intrusive; and the defined readings
     X_PH_sup_cov = Cov(par_sup, residual post) / SD(residual post), X_PH_int_cov likewise for par_int (the residual
     post from a line on pre, as ph_parents). A covariance is 0 when no help event occurs, so the reading exists at
     zero events; its unit is help events x post SD.
  RELEARNING SAVINGS. On a branch at the start of day 180, decayed through the summer (W.decay_to to calendar(180)):
     two sub-branches with identical states and draws, except that in ERASED each taught maths component's history is
     removed (peak := theta; mem_S := 0 where it exists), so a gain cannot depend on having been higher before. In each,
     every learner makes 4 cued constructed-response attempts (help off, unlogged) on each taught maths component 0-4
     in turn (patterns.tf_tg's attempt call). X_relearn_savings = mean over learners and the 5 components of
     (theta_HIST - theta_ERASED) / L after the attempts: the extra relearning gain that history buys at the same
     starting level (Ebbinghaus's savings, read on the latent). Also reported: the mean relearning gain in HIST, and
     the share of learner-components below their peak.
READOUT R80S (spacing/forgetting-only; clone_lab Readout.design): evaluator design a-spaced-retrieval, arms
  massed_practice and spaced_retrieval, checks at 30, 90 and 180 days after the unit, N 400, with quitting off
  (Q0 -50, levers.yaml's no_quitting world) and R5 (the EVA config). X_E2_long_<lag> = spaced minus massed mean check.
  Spacing in the base acts on component half-lives near 195 days (row 72), so a longer lag is where the base might
  have an advantage to remove.

THE CLONE. head/ and edit/ frozen at the commit of this file; rival_screen.EDITS on edit/ (PLANT_RESTUDY, PLANT_DRAW;
default off). Specs:
  base                                    head/ and edit/
  chunking__none           DISC_H0 0
  parental__none           PARENT_HELP 0
  memory__storage-retrieval MEM_SAV 1, SAV_K 1.0
  PLANT_SAV2               MEM_SAV 1, SAV_K 2.0    (a known dose on the savings readout)
  PLANT_DRAW               the inert rival (one extra draw in build())
  nq, spacing__forgetting-only-nq   (R80S) Q0 -50 with R5; the second adds SPACE_RULE none
Seeds: spent 0-3 (the screen's), one worker at nice 10. R80: 6 specs x 4 seeds + the null; R80S: 2 x 4. About 1 h.

FLOORS (before any rival is read; a failing floor makes the readings it covers NOT READ):
  F0 null: head base = edit base (digest) at seed 0, on R80 and R80S.
  F1 inert: PLANT_DRAW's paired change on X_T1_dip_rate, X_PH_sup_cov and X_relearn_savings is not clear at 3 SE
     (at most 1 of the 3 may flag: the chance rate of a 3-SE call at n 4 is about .03 each, one-sided .06 two-sided).
  F2 dose: PLANT_SAV2 minus memory__storage-retrieval on X_relearn_savings is + at 3 SE (the readout grades a known
     dose). Fails: the savings floor is NOT READ.
  F3 readings exist: X_T1_dip_rate and X_PH_sup_cov are finite on every seed for every spec.

EXPRESSIBILITY FLOOR (missing_switches.judge_floor, unchanged: the paired change rival - base clear at 3 SE in the
direction the rival's literature predicts; "toward v0" is SIGNATURE UNRESOLVED when the base is within 3 base seed SE
of v0):
  chunking/none             X_T1_dip_rate          "-"         (PARSIMONY: no chunks, so transition dips vanish)
  parental/none             X_PH_sup_cov           toward 0    (Patall et al. 2008 null arm: no help, no effect)
  memory/storage-retrieval  X_relearn_savings      "+"         (new theory of disuse, Bjork & Bjork 1992: relearning
                                                                is faster than first learning at the same level)
  spacing/forgetting-only   X_E2_long_180          toward 0    (no spacing advantage beyond forgetting); 90 and 30
                                                                reported. If the base itself is within 3 SE of 0 at
                                                                180, the verdict stays SIGNATURE UNRESOLVED, now with
                                                                the evidence that the base has no spacing advantage at
                                                                any lag read (a base failure: row 53's).
Each verdict string is judge_floor's: EXPRESSIBLE (sign; no printed size) / NOT YET EXPRESSIBLE (...) / SIGNATURE
UNRESOLVED (...). The rival's PLAYBOOK 12.0 state then follows missing_switches.classify_all's registered rules from
its screen flags (an EXPRESSIBLE rival with a target moved away is TESTED: DISFAVOURED; with none, OPEN with the
sub-state its flags give; NOT YET EXPRESSIBLE queues a switch fix), applied by `missing_switches.py table` reading
out/row80/result.json (missing_switches.py's row-80 amendment). Every state names its next action and row there.

    R80_SCRATCH=<dir> python3 diag/row80_readouts.py setup|run|report
    python3 diag/row80_readouts.py report --kept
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
OUT = HERE / "out" / "row80"
KEEP = OUT / "records"
SEEDS = (0, 1, 2, 3)
N, N_EVA = 500, 400
K = 3.0
RELEARN_ATTEMPTS, RELEARN_COMPS = 4, (0, 1, 2, 3, 4)
LAGS = (30, 90, 180)
R80_SPECS = {
    "chunking__none": {"set": {"DISC_H0": 0.0}},
    "parental__none": {"set": {"PARENT_HELP": 0.0}},
    "memory__storage-retrieval": {"set": {"MEM_SAV": 1, "SAV_K": 1.0}},
    "PLANT_SAV2": {"set": {"MEM_SAV": 1, "SAV_K": 2.0}},
    "PLANT_DRAW": {"set": {"PLANT_DRAW": 1}},
}
R80S_SPECS = {"nq": {"set": {"Q0": -50.0}},
              "spacing__forgetting-only-nq": {"set": {"Q0": -50.0}, "override": ["SPACE_RULE=none"]}}
FLOOR = {  # rival -> (spec, readout, signature, direction)
    "chunking/none": ("chunking__none", "R80", "X_T1_dip_rate", "-"),
    "parental/none": ("parental__none", "R80", "X_PH_sup_cov", ("toward", 0.0)),
    "memory/storage-retrieval": ("memory__storage-retrieval", "R80", "X_relearn_savings", "+"),
    "spacing/forgetting-only": ("spacing__forgetting-only-nq", "R80S", "X_E2_long_180", ("toward", 0.0)),
}
SOURCE = {
    "chunking/none": "PARSIMONY: no chunks, so transition dips vanish",
    "parental/none": "Patall et al. 2008 null arm: no parental help, so its effect goes to 0",
    "memory/storage-retrieval": "new theory of disuse (Bjork & Bjork 1992): relearning beats first learning at the same level",
    "spacing/forgetting-only": "no spacing advantage beyond what forgetting gives",
}


# ================================================================================================ job side
def readout_r80(root, spec, seed, params):
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params["n"])
    os.environ["OVERRIDE"] = ",".join([f"N_LEARNERS={n}", V2.R5] + list(spec.get("override", []))
                                      + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()])
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    w = W.build(seed)
    st, pre, sav = {}, None, {}
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            pre = W.test_score(W.branch(w), W.MATHS)
            b = W.branch(w)
            W.decay_to(b, W.calendar(day))
            ks = [W.comp(W.MATHS, j) for j in params["comps"]]
            L = b.limit()
            below = float(np.mean([(b.theta[:, k] < b.peak[:, k]).mean() for k in ks]))
            hist, erased = W.branch(b), W.branch(b)
            for k in ks:
                erased.peak[:, k] = erased.theta[:, k]
                if getattr(erased, "mem_S", None) is not None:
                    erased.mem_S[:, k] = 0.0
            th0 = b.theta[:, ks].copy()
            every = np.arange(n)
            for c in (hist, erased):
                for k in ks:
                    for _ in range(int(params["attempts"])):
                        W.attempt(c, every, W.MATHS, np.full(n, k), np.full(n, -1), help_ok=False,
                                  cued=np.ones(n, bool), fmt="cr", log=False)
            sav = {"X_relearn_savings": float(((hist.theta[:, ks] - erased.theta[:, ks]) / L[:, ks]).mean()),
                   "X_relearn_gain_hist": float(((hist.theta[:, ks] - th0) / L[:, ks]).mean()),
                   "X_relearn_gain_erased": float(((erased.theta[:, ks] - th0) / L[:, ks]).mean()),
                   "X_share_below_peak": below}
        W.school_day(w)
    post = W.test_score(W.branch(w), W.MATHS)
    lg = W.logs(w)
    t1 = P.t1_transitions(lg, w)
    st.update({k: float(v) for k, v in t1.items()})
    m = lg["hyper"] >= 0
    key = lg["learner"][m].astype(np.int64) * 64 + lg["hyper"][m].astype(np.int64)
    eligible = int((np.bincount(key) >= 60).sum())
    dips = round(t1["T1_dip_share"] * t1["T1_events"]) if t1["T1_events"] else 0
    st["X_T1_eligible"] = float(eligible)
    st["X_T1_dip_rate"] = dips / eligible if eligible else float("nan")
    st["X_T1_event_rate"] = t1["T1_events"] / eligible if eligible else float("nan")
    ph = P.ph_parents(w, pre, post)
    st.update({k: float(v) for k, v in ph.items()})
    rp = post - np.polyval(np.polyfit(pre, post, 1), pre)
    sd = rp.std(ddof=1)
    for tag, x in (("sup", w.par_sup), ("int", w.par_int)):
        x = np.asarray(x, float)
        st[f"X_PH_{tag}_cov"] = float(((x - x.mean()) * (rp - rp.mean())).sum() / (len(x) - 1) / sd)
        st[f"X_PH_{tag}_mean_events"] = float(x.mean())
    st.update(sav)
    CL = _cl()
    return {"stats": st, "digest": CL.digest({"st": st, "post": post, "pre": pre})}


# ================================================================================================ parent side
def _cl():
    if str(WM) not in sys.path:
        sys.path.append(str(WM))
    import lab.clone_lab as CL
    return CL


def _ms():
    sys.path.insert(0, str(HERE))
    import missing_switches as MS
    import rival_screen as RS
    sys.path.pop(0)
    return MS, RS


def _lab():
    CL = _cl()
    scr = os.environ.get("R80_SCRATCH")
    assert scr, "set R80_SCRATCH"
    return CL.Lab(Path(scr) / "lab", keep=KEEP), CL


def readouts():
    CL = _cl()
    sch = [{"label": "long", "arms": ["massed_practice", "spaced_retrieval"], "checks": {"delayed_days": list(LAGS)}}]
    return {"R80": CL.Readout.custom("row80_readouts:readout_r80", {"n": N, "attempts": RELEARN_ATTEMPTS,
                                                                  "comps": list(RELEARN_COMPS)}, name=f"r80-n{N}"),
            "R80S": CL.Readout.design("a-spaced-retrieval", n=N_EVA, schedules=sch, name=f"r80s-a-long-n{N_EVA}")}


def _setup():
    lab, CL = _lab()
    MS, RS = _ms()
    lab.freeze()
    lab.apply_edits(RS.EDITS, label="rival-screen floor plants (PLANT_RESTUDY, PLANT_DRAW)")
    for k, v in R80_SPECS.items():
        lab.add_spec(k, v)
    r5 = _r5()
    for k, v in R80S_SPECS.items():
        lab.add_spec(k, {**v, "override": [r5] + list(v.get("override", []))})
    print("frozen at", lab.meta["commit"])


def _r5():
    """emulator_v2.R5, read from its source line (importing emulator_v2 needs EMU_SCRATCH and the emulator stack)."""
    import ast
    line = [x for x in (WM / "emulator" / "emulator_v2.py").read_text().splitlines() if x.startswith("R5 = ")][0]
    return ast.literal_eval(line.split("=", 1)[1].strip())


def jobs(lab):
    R = readouts()
    pp = [str(HERE)]
    js = [lab.job(R["R80"], t, "base", 0, pythonpath=pp) for t in ("head", "edit")]
    js += [lab.job(R["R80"], "edit", "base", s, pythonpath=pp) for s in SEEDS[1:]]
    for k in R80_SPECS:
        js += [lab.job(R["R80"], "edit", k, s, pythonpath=pp) for s in SEEDS]
    js += [lab.job(R["R80S"], t, "base", 0) for t in ("head", "edit")]
    for k in R80S_SPECS:
        js += [lab.job(R["R80S"], "edit", k, s) for s in SEEDS]
    return js


def cmd_run():
    lab, CL = _lab()
    t0 = time.time()
    r = lab.run(jobs(lab), workers=1, nice=10)
    print(f"run: {r['done']} done, {len(r['failed'])} failed, {r['left']} left in {time.time() - t0:.0f} s")
    for f in r["failed"]:
        print("  FAILED", f)


def report(kept=False):
    import numpy as np
    CL = _cl()
    MS, RS = _ms()
    R = readouts()
    if kept:
        ld = lambda rd, tree, name, seeds: CL.load_kept(KEEP, rd, tree, name, seeds)
    else:
        lab, _ = _lab()
        ld = lambda rd, tree, name, seeds: lab.load(rd, tree, name, seeds, strict=True)

    def vals(rd, name, key, tree="edit"):
        recs = ld(rd, tree, name, SEEDS)
        assert [r["seed"] for r in recs] == list(SEEDS), (rd.name, name)
        return np.array([r["stats"][key] if rd.kind == "custom" else _e2(r, key) for r in recs], float)

    out = {"label": "development evidence on spent seeds and targets; fix-queue row 80: readouts for the "
                    "SIGNATURE UNRESOLVED rivals and their expressibility floors", "seeds": list(SEEDS), "k": K,
           "floors": {}, "expressibility": {}, "readings": {}}
    f0 = {}
    for nm in ("R80", "R80S"):
        h, e = ld(R[nm], "head", "base", [0]), ld(R[nm], "edit", "base", [0])
        f0[nm] = bool(h and e and h[0]["digest"] == e[0]["digest"])
    out["floors"]["F0_null"] = f0
    keys = ("X_T1_dip_rate", "X_PH_sup_cov", "X_relearn_savings")
    base = {k: vals(R["R80"], "base", k) for k in keys}
    f1 = {k: CL.paired_sign(vals(R["R80"], "PLANT_DRAW", k) - base[k], k=K) for k in keys}
    out["floors"]["F1_inert"] = {"by_key": f1, "flagged": [k for k, v in f1.items() if v["sign"] != "0"]}
    f1ok = len(out["floors"]["F1_inert"]["flagged"]) <= 1
    d2 = CL.paired_sign(vals(R["R80"], "PLANT_SAV2", "X_relearn_savings")
                        - vals(R["R80"], "memory__storage-retrieval", "X_relearn_savings"), k=K)
    out["floors"]["F2_dose"] = {**d2, "pass": d2["sign"] == "+"}
    f3 = all(np.isfinite(vals(R["R80"], s, k)).all() for s in ["base", *R80_SPECS] for k in keys[:2])
    out["floors"]["F3_readings_exist"] = f3
    # all readings, every spec (reported)
    rk = ("T1_dip_share", "T1_events", "X_T1_eligible", "X_T1_dip_rate", "X_T1_event_rate", "PH_supportive",
          "PH_intrusive", "X_PH_sup_cov", "X_PH_int_cov", "X_PH_sup_mean_events", "X_relearn_savings",
          "X_relearn_gain_hist", "X_relearn_gain_erased", "X_share_below_peak")
    for s in ["base", *R80_SPECS]:
        out["readings"][s] = {k: [float(x) for x in vals(R["R80"], s, k)] for k in rk}
    for s in R80S_SPECS:
        out["readings"][s] = {f"X_E2_long_{L}": [float(x) for x in vals(R["R80S"], s, f"X_E2_long_{L}")] for L in LAGS}
    for rid, (spec, rdn, sig, direction) in FLOOR.items():
        bname = "base" if rdn == "R80" else "nq"
        b = vals(R[rdn], bname, sig)
        r = vals(R[rdn], spec, sig)
        rec = MS.judge_floor(b, r, direction)
        ok = f0[rdn] and (f1ok if rdn == "R80" else True) and (f3 if sig != "X_relearn_savings" else True)
        if sig == "X_relearn_savings":
            ok = ok and out["floors"]["F2_dose"]["pass"]
        if not ok:
            rec["verdict"] = "SIGNATURE UNRESOLVED: the instrument's own floor failed (NOT READ)"
        rec.update({"signature": sig, "readout": rdn, "direction": list(direction) if isinstance(direction, tuple)
                    else direction, "source_effect": SOURCE[rid], "seeds": list(SEEDS)})
        if rid == "spacing/forgetting-only":
            rec["other_lags"] = {f"X_E2_long_{L}": MS.judge_floor(vals(R[rdn], bname, f"X_E2_long_{L}"),
                                                                  vals(R[rdn], spec, f"X_E2_long_{L}"), direction)
                                 for L in LAGS}
        out["expressibility"][rid] = rec
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"floors": out["floors"], "expressibility": out["expressibility"]}, indent=1, default=float))
    return out


def _e2(rec, key):
    lag = int(key.rsplit("_", 1)[1])
    s = rec["stats"]["long"]
    return s["spaced_retrieval"][f"delayed_{lag}"][0] - s["massed_practice"][f"delayed_{lag}"][0]


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    cmd = a[0] if a else "report"
    if cmd == "setup":
        _setup()
    elif cmd == "run":
        cmd_run()
    elif cmd == "report":
        report(kept="--kept" in a)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
