"""
(David, 19 Nov 2026): flag row 222, agentic engagement and "who explains", built as RIVAL EXPLANATIONS carried
with uncertainty, not as binary gates (David: "remember we're measuring probability of rival outcomes and tracking
uncertainty rather than always making clear binary gates. Do what you can with these alternate explanations of the
motivation concepts."). Briefing: reviews/2026-11-19-row222-briefing.md (seven full texts). Branch row222-rivals.
DEVELOPMENT EVIDENCE ON SPENT SEEDS: a floor and expressibility reads of new default-off switches, not a fit, a
registration or a flight. This docstring is the pre-registration: the terms, their priors, the pass rules and the
verdict strings below are committed alone, before any edit to world.py and before any run of a switch.

THE TERMS. Every switch is off by default and every term carries a scale of 1 at the base, so with every switch off
and every scale at 1 each simulator output is main's bit for bit. Each rival term enters as a prior weight with an
interval from the sources (the interval is what an ensemble would sample; here only its centre is run).

  A. AGENTIC ENGAGEMENT (world.weekly_belonging; base: ae = 0.5 g_MAP + 0.5 belonging logit + N(0, .5), g_MAP the
     learner's mastery goal, trait + state, mean over the taught domains).
     Units. A rival term is AE_SD_REF x W x z(x): z(x) the cohort z-score of the state that week, W a standardised
     coefficient, AE_SD_REF the base engagement's SD (0.79: weekly SD of ae at world defaults, spent seed 1, N 400,
     school year 1, read before this file; it fixes units, it is not a fit). Rival terms have mean 0, so the cohort's
     mean engagement (which sets the mean teacher support through TS_AE) is unchanged.
     A0 goal term, kept and scaled. Its scale is AE_GOAL_SCALE x GOAL_SCALE_GB (1 x 1 at the base). A scale s below 1
       shrinks the goal term toward its cohort mean: 0.5 (m + s (g_MAP - m)), m the cohort mean that week, so
       no_goals (GOAL_SCALE_GB 0) leaves the cohort mean, as ABL_GOALS 1 does, with no patch.
     A1 AE_SRC (rival "goal link at the sources' size"): the mastery slope 0.5 per raw goal unit is replaced by
       AE_SD_REF x AE_MAP_W per SD. PRIOR: zero-order r(ae, mastery) .28 (Jiang & Zhang 2021, Table 1; 632 Chinese
       undergraduates), interval [.11, .43] (Jiang & Zhang's structural beta .11, Fig. 2; Hidiroglu & Sungur 2015's
       beta .43, Table 6). Converted at the base composition (belonging and noise as built; SD of g_MAP .854, of the
       belonging logit .686, their r .263, same read as AE_SD_REF): r .28 -> W .107; r .43 -> W .247; r .11 lies below
       the r of .15 that belonging alone gives through its goal correlation, so the interval is W [0, .247]. Centre run:
       AE_MAP_W .107 (close to Jiang & Zhang's beta .11). The model's own base r is about .66 (briefing: .67).
     A2 AE_PAP (rival "the goal link is not mastery-specific"): + AE_SD_REF x AE_GOAL_SCALE x GOAL_SCALE_GB x AE_PAP_W x
       z(g_PAP). PRIOR W .21 (Jiang & Zhang 2021, Fig. 2, beta of performance-approach), interval [0, .31] (Hidiroglu
       & Sungur 2015: performance-approach not significant, Table 6; Jiang & Zhang's zero-order r .31, Table 1).
     A3 AE_INT (rival "interest or autonomous motivation"): + AE_SD_REF x AE_INT_SCALE x AE_INT_W x z(value), value the
       model's value state (interest and utility; world.value, mean over the taught domains). PRIOR W .44 (Reeve 2013
       Study 2, r of autonomous motivation with agentic engagement .44, Table 5), interval [.35, .52] (Reeve & Tseng
       2011, perceived autonomy .35, Table 2; Reeve 2013 Table 5, autonomous motivation with behavioural engagement .52,
       an upper bound since it is not specific to agentic engagement). Hulleman et al. 2010 (mastery with interest r .44,
       p. 438, Table 13) is why it is a rival of the goal term: measured goals are partly interest.
     A4 AE_EFF (rival "need satisfaction and efficacy"): + AE_SD_REF x AE_EFF_SCALE x AE_EFF_W x z(beta), beta the
       model's self-concept of ability (competence; the model's relatedness is already the belonging term). PRIOR W .40
       (Reeve 2013 Study 1, Table 1, p. 583: median r of the five retained agentic items with academic efficacy, .32,
       .36, .40, .44, .63), interval [.32, .63] (their range; with need satisfaction the retained items give .36-.48).
     A5 AE_AUT (rival "autonomy support drives engagement", the weak path): + AE_SD_REF x AE_AUT_SCALE x AE_AUT_W x
       z(tsup), tsup the teacher's support for the learner before this week's update (last week's support: a lagged
       path, as the sources' cross-lagged one). PRIOR W .12 (Jang, Basarkod, Reeve et al. 2024, RI-CLPM within-person),
       interval [0, .14] (Reeve 2013 Study 3, beta .09, t 1.35, not significant, pp. 588-589; Jang et al. CLPM .14).
       Jiang & Zhang's cross-sectional .54 / .70 is outside it: concurrent, perceived, one questionnaire.
     A known limit, read before this file: in the model the value state and self-concept correlate about .94 (spent
     seed 1, N 400), so A3 and A4 are nearly the same state; their own statistics will move together. That is reported
     as a finding about the model (the sources separate interest .44 from efficacy .40 as different constructs), not
     read as either rival winning.

  B. WHO EXPLAINS (world.attempt, peer help: a friend who is asked and does not pass a misconception; base: she explains
     iff she has automated the skill AND her mastery goal > 0, else gives the answer).
     B0 the goal gate, kept as a named rival with a scale: EXPLAIN_GOAL_SCALE x GOAL_SCALE_GB (1 x 1 at the base).
       Among automated friends P(explain) = s 1[g_MAP > 0] + (1 - s) EXPLAIN_RATE. At s 1 the gate is the base code
       exactly (no draw). Otherwise one uniform per eligible event from the world's own stream [seed, 7412], created
       when first needed, so the main stream is untouched. no_goals (GOAL_SCALE_GB 0) then leaves competence and the
       constant rate, with no ABL_GOALS derangement.
     B1 EXPLAIN_PROB (rival "competence sets the rate; performance-approach lowers it; mastery adds nothing", the
       briefing's recommendation): among automated friends P(explain) = sigmoid(logit(EXPLAIN_RATE) - s EXPLAIN_PAP_W
       z(g_PAP)), s = EXPLAIN_GOAL_SCALE x GOAL_SCALE_GB, z over the cohort that day; no mastery term. PRIOR on the
       slope, logit units per SD: .438, interval [.371, .497]. From Poortvliet et al. 2007: openness in information
       giving, performance against mastery goal etap2 .07 (Study 1, p. 1440) and .06 (Study 2, p. 1442), performance
       against no goal .05 and .04, mastery against no goal .00 in both. r = sqrt(etap2), mean etap2 .055 -> r .2345,
       range .04-.07 -> r .200-.265; to a logit slope by r x (pi / sqrt 3) / sqrt(1 - r^2). Construct mismatch kept in
       the record: openness in passing information to a partner is not explaining rather than answering.
       EXPLAIN_RATE: set, before any EXPLAIN_PROB or scale-below-1 world is run, to the pooled base share of eligible
       events that explain (explains / eligible, eligible = automated and not passing), seeds 0-3, this file's rival
       readout at the base, rounded once to three decimals; so the share of friends who explain is unchanged by
       construction and the switch moves who explains, not how often (prior: about .50; 49.7% of learners have
       g_MAP > 0 at build, seed 1).
     Logging: EXPLAIN_LOG 1 (default 0) appends each eligible event's (explains, helper g_MAP, helper g_PAP) to a
       private per-world list; it draws nothing and changes no state.

  C. no_goals. clean_switches no_goals becomes GOAL_SCALE_GB 0 alone (A0 and B0 now scale with it). ABL_GOALS stays in
     world.py, unchanged, so the 12 Nov arm still reproduces as an override.

THE CLONE. lab/clone_lab.py Lab.freeze_applied(): head/ = the merge base with origin/main, edit/ = this branch's HEAD.
Readouts: ka-n400, row30-n400, evals-e1-e13-h1, targets-n1500, main-c2-n1500 (h1_memory's), and rivals-c2-n400 (this
file's): config C2 (emulator_v2.R5), N 400, build plus 180 school days; per week from week 3, the cohort correlations
of ae with g_MAP (r_ae_map), g_PAP (r_ae_pap), value (r_ae_val), self-concept (r_ae_beta) and last week's support
(r_ae_tsup), and SD and mean of ae, averaged over weeks; A1_partial as patterns.v5d_end computes it; under EXPLAIN_LOG,
over eligible events: n_elig, explain_share, gap_map = P(explain | g_MAP > 0) - P(explain | g_MAP <= 0), and
r_expl_pap = r(explains, z(g_PAP)). Its digest covers the world's arrays and the engagement statistics, never the log,
so head/ and edit/ compare on equal terms. Spent seeds only (clone_lab asserts it); at most two worker processes.

FLOOR (nothing below is read until F0 and F1 pass; a failure is "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0 N0: every switch off, head/ (main) equals edit/ bit for bit on all six readouts, seeds 0 and 1. Pass: "FLOOR
     PASS: BRANCH = MAIN WITH EVERY SWITCH OFF".
  F1 SCALE 1 IS THE BASE: edit/ with every scale written explicitly at 1.0 and every switch at 0 (spec S1) equals edit/
     base on rivals-c2-n400 and main-c2-n1500, seed 0. Pass: "SCALE-1 BASE IS THE BASE".
  F2 THE LOG DRAWS NOTHING: edit/ with EXPLAIN_LOG 1 equals edit/ base on rivals-c2-n400's digest, seed 0.

READS (edit/ only, each world against edit/ base, paired by seed, seeds 0-3, rivals-c2-n400). Per statistic the change,
its paired SE and "MOVES + AT 3 SE" / "MOVES - AT 3 SE" / "NO CLEAR MOVE". A switch passes when its own named statistic
moves in the predicted direction at 3 paired SE; the other statistics are reported, never discard. Verdict per switch:
"<world>: MOVES ITS STATISTIC AS PREDICTED" or "<world>: DOES NOT MOVE ITS STATISTIC AS PREDICTED: NOT YET EXPRESSIBLE"
(PLAYBOOK 12.2 step 2a: a switch that cannot produce its own effect is queued as a switch fix, not read against its
rival).
  world   setting                                   own statistic   predicted        prior on its value
  SRC     AE_SRC 1                                  r_ae_map        down             about .28 (from about .66)
  GS05    AE_GOAL_SCALE .5                          r_ae_map        down             between base and its no-goal value
  PAP     AE_PAP 1                                  r_ae_pap        up               from about .06 to about .25
  INT     AE_INT 1                                  r_ae_val        up               from about .26 to about .5
  EFF     AE_EFF 1                                  r_ae_beta       up               from about .30 to about .5
  AUT     AE_AUT 1                                  r_ae_tsup       up               a small rise from about .58
  ALL     AE_SRC, AE_PAP, AE_INT, AE_EFF, AE_AUT 1  r_ae_map        down             reported: the sources' composition
  PROB    EXPLAIN_PROB 1                            gap_map         down             from 1 to about 0 (within .1)
                                                    r_expl_pap      down             from small + to negative
  EGS0    EXPLAIN_GOAL_SCALE 0                      gap_map         down             about 0
  EGS05   EXPLAIN_GOAL_SCALE .5                     gap_map         down             about .5
  NOG     GOAL_SCALE_GB 0 (the new no_goals)        r_ae_map        down             near belonging's .15
                                                    gap_map         down             about 0
  Every explain world runs with EXPLAIN_LOG 1 and so does its base (F2 shows the log changes nothing). Also reported,
  with no pass rule: explain_share in PROB, EGS0, EGS05 and NOG (by construction within about .03 of the base), sd_ae
  and mean_ae everywhere, A1_partial everywhere (the model's engagement -> next-week support link; Reeve 2013 Study 3,
  beta .30 and .23, pp. 588-589, is its source-side comparison, outside row 222).

WHAT THIS DOES NOT DO. It changes no default, so it changes no base result and no target; it runs no target against
the rivals (the note this study writes names the targets that could separate them and how far each is from usable).
E3 reads the simulator's answer log at defaults, which F0 shows unchanged, so E3's recovery check is not re-run.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row222.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row222.py go [hours]   # floor, then reads; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row222.py report                  # diag/out/-row222/report.json
"""
from __future__ import annotations

import hashlib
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
from clone_lab import Lab, Readout  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row222"
OUT = HERE / "out" / "row222"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = int(os.environ.get("ROW222_WORKERS", "2"))  # at most two local processes (the brief)
FLOOR_SEEDS = [0, 1]
SEEDS = [0, 1, 2, 3]
K3 = 3.0
N_RIV, DAYS_RIV = 400, 180
LOG = {"EXPLAIN_LOG": 1}
SCALES1 = {"AE_GOAL_SCALE": 1.0, "AE_INT_SCALE": 1.0, "AE_EFF_SCALE": 1.0, "AE_AUT_SCALE": 1.0,
           "EXPLAIN_GOAL_SCALE": 1.0, "GOAL_SCALE_GB": 1.0, "AE_SRC": 0, "AE_PAP": 0, "AE_INT": 0, "AE_EFF": 0,
           "AE_AUT": 0, "EXPLAIN_PROB": 0}
SPECS = {
    "S1": {"set": dict(SCALES1)}, "LOG": {"set": dict(LOG)},
    "SRC": {"set": {"AE_SRC": 1}}, "GS05": {"set": {"AE_GOAL_SCALE": 0.5}},
    "PAP": {"set": {"AE_PAP": 1}}, "INT": {"set": {"AE_INT": 1}}, "EFF": {"set": {"AE_EFF": 1}},
    "AUT": {"set": {"AE_AUT": 1}},
    "ALL": {"set": {"AE_SRC": 1, "AE_PAP": 1, "AE_INT": 1, "AE_EFF": 1, "AE_AUT": 1}},
    "PROB": {"set": {"EXPLAIN_PROB": 1, **LOG}}, "EGS0": {"set": {"EXPLAIN_GOAL_SCALE": 0.0, **LOG}},
    "EGS05": {"set": {"EXPLAIN_GOAL_SCALE": 0.5, **LOG}}, "NOG": {"set": {"GOAL_SCALE_GB": 0.0, **LOG}},
}
# world -> [(statistic, predicted sign)]: the pre-registered table; every explain world's base is LOG
PRED = {"SRC": [("r_ae_map", -1)], "GS05": [("r_ae_map", -1)], "PAP": [("r_ae_pap", +1)], "INT": [("r_ae_val", +1)],
        "EFF": [("r_ae_beta", +1)], "AUT": [("r_ae_tsup", +1)], "ALL": [("r_ae_map", -1)],
        "PROB": [("gap_map", -1), ("r_expl_pap", -1)], "EGS0": [("gap_map", -1)], "EGS05": [("gap_map", -1)],
        "NOG": [("r_ae_map", -1), ("gap_map", -1)]}
EXPLAIN_WORLDS = ("PROB", "EGS0", "EGS05", "NOG")
STATS = ("r_ae_map", "r_ae_pap", "r_ae_val", "r_ae_beta", "r_ae_tsup", "sd_ae", "mean_ae", "A1_partial", "n_elig",
         "explain_share", "gap_map", "r_expl_pap")


def _corr(a, b):
    import numpy as np
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def rivals_readout(root, spec, seed, params):
    """rivals-c2-n400: build at C2 (emulator_v2.R5), N params n, params days school days; weekly engagement correlates
    and, under EXPLAIN_LOG, the explain statistics. Digest: the world's arrays and the engagement statistics."""
    import numpy as np
    assert set(spec) <= {"set"}, "world constants only"
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n, days = int(params.get("n", N_RIV)), int(params.get("days", DAYS_RIV))
    ov = [f"N_LEARNERS={n}", V2.R5] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    import world as W
    assert W.N_LEARNERS == n
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    rec = []
    orig = W.weekly_belonging

    def wb(w, z):
        T = list(W.TAUGHT)
        g = w.goal_trait + w.goal_state
        pre = dict(gm=g[:, T, W.MAP].mean(1), gp=g[:, T, W.PAP].mean(1), val=w.value[:, T].mean(1),
                   be=w.beta[:, T].mean(1), ts=w.tsup.copy())
        orig(w, z)
        pre["ae"] = w.ae.copy()
        rec.append(pre)
    W.weekly_belonging = wb
    w = W.build(seed)
    for _ in range(days):
        W.school_day(w)
    R = rec[2:]
    st = {"r_ae_map": float(np.mean([_corr(r["ae"], r["gm"]) for r in R])),
          "r_ae_pap": float(np.mean([_corr(r["ae"], r["gp"]) for r in R])),
          "r_ae_val": float(np.mean([_corr(r["ae"], r["val"]) for r in R])),
          "r_ae_beta": float(np.mean([_corr(r["ae"], r["be"]) for r in R])),
          "r_ae_tsup": float(np.mean([_corr(r["ae"], r["ts"]) for r in R])),
          "sd_ae": float(np.mean([r["ae"].std() for r in R])), "mean_ae": float(np.mean([r["ae"].mean() for r in R]))}
    ae = np.array([a for a, _ in w.weekly_ae[1:-1]]).ravel()
    ts = np.array([t for _, t in w.weekly_ae[1:-1]]).ravel()
    ts_next = np.array([t for _, t in w.weekly_ae[2:]]).ravel()
    X = np.column_stack([np.ones(len(ts)), ts])
    res = lambda v: v - X @ np.linalg.lstsq(X, v, rcond=None)[0]
    st["A1_partial"] = _corr(res(ae), res(ts_next - ts))
    h = hashlib.sha1()
    for k, v in sorted(vars(w).items()):
        if k.startswith("_") or k in ("log", "rng"):
            continue
        if isinstance(v, np.random.Generator):  # its state, never its repr (which carries a memory address)
            h.update(k.encode() + repr(v.bit_generator.state).encode())
            continue
        try:
            a = np.asarray(v)
            h.update(k.encode() + (a.tobytes() if a.dtype != object else repr(v).encode()))
        except Exception:
            h.update(k.encode() + repr(v).encode())
    h.update(repr(w.rng.bit_generator.state).encode())
    dig = CL.digest({"world": h.hexdigest(), **st})
    lg = getattr(w, "_explain_log", None)
    if lg:
        L = np.vstack(lg)
        ex, gm, gp, mu, sd = L.T
        ex = ex.astype(bool)
        hi = gm > 0
        st.update({"n_elig": float(len(ex)), "n_explain": float(ex.sum()), "explain_share": float(ex.mean()),
                   "gap_map": float(ex[hi].mean() - ex[~hi].mean()) if hi.any() and (~hi).any() else float("nan"),
                   "r_expl_pap": _corr(ex.astype(float), (gp - mu) / (sd + 1e-9))})
    return {"stats": st, "digest": dig}


_RD = {}


def rd(name):
    if not _RD:
        import h1_memory as H1
        _RD.update({"ka": H1.rd_ka(), "row30": H1.RD_R30, "evals": H1.RD_EVA, "targets": H1.RD_TGT,
                    "main": H1.RD_MAIN,
                    "riv": Readout.custom("row222:rivals_readout", {"n": N_RIV, "days": DAYS_RIV},
                                          name="rivals-c2-n400")})
    return _RD[name]


FLOOR_RDS = ("ka", "row30", "evals", "targets", "main", "riv")


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze_applied()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab: edit at", sha[:9], "head at", L.meta["base"][:9])


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _rec(L, r, tree, spec, seed):
    x = L.load(rd(r), tree, spec, [seed], strict=True)
    assert x, f"missing {r} {tree} {spec} s{seed}"
    return x[0]


def floor_jobs(L):
    J = [L.job(rd(r), t, "base", s, pythonpath=PYPATH) for s in FLOOR_SEEDS for r in FLOOR_RDS for t in ("head", "edit")]
    J += [L.job(rd(r), "edit", "S1", 0, pythonpath=PYPATH) for r in ("riv", "main")]
    J += [L.job(rd("riv"), "edit", "LOG", 0, pythonpath=PYPATH)]
    return J


def read_jobs(L):
    return [L.job(rd("riv"), "edit", sp, s, pythonpath=PYPATH) for sp in ["base", "LOG"] + list(PRED) for s in SEEDS]


def floor_report(L):
    N0 = {f"{rd(r).name}|s{s}": _rec(L, r, "head", "base", s)["digest"] == _rec(L, r, "edit", "base", s)["digest"]
          for r in FLOOR_RDS for s in FLOOR_SEEDS}
    F1 = {rd(r).name: _rec(L, r, "edit", "S1", 0)["digest"] == _rec(L, r, "edit", "base", 0)["digest"]
          for r in ("riv", "main")}
    F2 = _rec(L, "riv", "edit", "LOG", 0)["digest"] == _rec(L, "riv", "edit", "base", 0)["digest"]
    ok = all(N0.values()) and all(F1.values()) and F2
    return {"F0_N0": N0, "F1_scale1": F1, "F2_log": F2, "pass": ok,
            "verdicts": ["FLOOR PASS: BRANCH = MAIN WITH EVERY SWITCH OFF" if all(N0.values()) else "FLOOR FAIL: NOT READ",
                         "SCALE-1 BASE IS THE BASE" if all(F1.values()) else "FLOOR FAIL: NOT READ (F1)",
                         "THE LOG DRAWS NOTHING" if F2 else "FLOOR FAIL: NOT READ (F2)"]}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1) + "\n")
    print(f["verdicts"], flush=True)
    if not f["pass"] or os.environ.get("ROW222_FLOOR_ONLY"):
        return
    ok = _run(L, read_jobs(L), deadline)
    print("reads done" if ok else "chunk ended (reads); run go again", flush=True)


def _paired(a, b):
    import numpy as np
    d = np.asarray(b) - np.asarray(a)
    n = int(np.isfinite(d).sum())
    ch = float(np.nanmean(d)) if n else float("nan")
    res = {"before": float(np.nanmean(a)), "after": float(np.nanmean(b)), "change": ch}
    if n < 2:
        return {**res, "se": float("nan"), "label": "NOT COMPUTABLE"}
    se = float(np.nanstd(d, ddof=1) / math.sqrt(n))
    if se == 0:
        lab_ = "BIT-IDENTICAL" if ch == 0 else ("MOVES + AT 3 SE" if ch > 0 else "MOVES - AT 3 SE")
    else:
        lab_ = "MOVES + AT 3 SE" if ch > K3 * se else ("MOVES - AT 3 SE" if ch < -K3 * se else "NO CLEAR MOVE")
    return {**res, "se": se, "label": lab_}


def report():
    L = lab()
    f = json.loads((OUT / "floor.json").read_text())
    assert f["pass"], "floor failed: NOT READ"
    get = lambda sp, k: [float(_rec(L, "riv", "edit", sp, s)["stats"].get(k, float("nan"))) for s in SEEDS]
    out = {"floor": f["verdicts"], "worlds": {}, "base": {k: get("LOG", k) for k in STATS}}
    for wname, preds in PRED.items():
        base = "LOG" if wname in EXPLAIN_WORLDS else "base"
        moves = {k: _paired(get(base, k), get(wname, k)) for k in STATS if not math.isnan(get(wname, k)[0])}
        ok = all(moves[k]["label"] == ("MOVES + AT 3 SE" if sg > 0 else "MOVES - AT 3 SE") for k, sg in preds)
        out["worlds"][wname] = {"base": base, "set": SPECS[wname]["set"], "own": [k for k, _ in preds], "moves": moves,
                                "verdict": f"{wname}: MOVES ITS STATISTIC AS PREDICTED" if ok else
                                f"{wname}: DOES NOT MOVE ITS STATISTIC AS PREDICTED: NOT YET EXPRESSIBLE"}
    (OUT / "report.json").write_text(json.dumps(out, indent=1) + "\n")
    for wname, r in out["worlds"].items():
        own = ", ".join(f"{k} {r['moves'][k]['before']:.3f} -> {r['moves'][k]['after']:.3f} (SE {r['moves'][k]['se']:.3f})"
                        for k in r["own"])
        print(r["verdict"], "|", own)


def rate():
    """EXPLAIN_RATE's rule: the pooled base share of eligible events that explain, seeds 0-3 (LOG spec records)."""
    L = lab()
    ex = sum(_rec(L, "riv", "edit", "LOG", s)["stats"]["n_explain"] for s in SEEDS)
    el = sum(_rec(L, "riv", "edit", "LOG", s)["stats"]["n_elig"] for s in SEEDS)
    print(f"explains {ex:.0f} of {el:.0f} eligible: share {ex / el:.6f} -> EXPLAIN_RATE {round(ex / el, 3)}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        report()
    elif cmd == "rate":
        rate()
    else:
        print(__doc__.strip().splitlines()[-1])
        sys.exit(2)
