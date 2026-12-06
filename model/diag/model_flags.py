"""
(David, 19 Nov 2026): the model flag rows 230 with 227, 184 (a, b), 186 and 210 (b), implemented on main
(branch flags-). DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: a floor, a confirmation of a
reading already made (row 230) and band re-reads, not a fit, a registration or a flight. Not implemented here: row 209
(waits), row 231 (open until row 235), row 222 (briefed separately). This docstring is the pre-registration: the priors,
pass rules and verdict strings below are committed alone, before any edit is made and before any run.

THE CHANGES (each off by default, or scoring only; every simulator output with every flag off is main's bit for bit).
  ROW 230 WITH 227 (source parts (b) and (c) of row 230; part (a), B5 at its source's dose, is already
  known_answers.py SOURCE AMENDMENT 3).
    Which route. IL1's harness (patterns.il_interleaving) runs ONE session, the blocked arm cued and the interleaved arm
    uncued, 4 components x 6 attempts per domain, and tests one day later: the design of Taylor & Rohrer 2010 (one
    practice session, spacing equated inside it by filler tasks, Test 1 one day later; pp. 840-842), not of Rohrer,
    Dedrick & Stershic 2015 (10 assignments over about three months, a review on day 93, an unannounced test 1 or 30
    days after the review, practice schedule within student, spacing NOT equated; the authors: the effect "probably
    reflects the spacing effect", pp. 903-906). The route is chosen by that: (b), IL1_d1 re-sourced to Taylor & Rohrer,
    not (b'), the harness re-specified to Rohrer's package. (b') would need a ten-assignment, three-month schedule with
    a review that diag/r230_il1_rohrer_design.patch approximates by six weekly sessions, and its estimate carries a
    spacing contrast its own authors could not separate; it also closed less of the gap (row 230: +.26 against +.41).
    Both papers are re-read for this file (numbers and locations in the README section this study writes).
    (b) targets.yaml IL1_d1: source -> Taylor & Rohrer 2010 (doi 10.1002/acp.1598), Test 1 one day after practice:
        interleaved 77% vs blocked 38%, t(22) = 2.96, p < .01, Cohen's d = 1.21 (p. 842); 24 fourth graders aged
        10-11, 12 a group (p. 840). SE of d from d and n (claims.yaml's se_of_d rule, unrounded): .44404.
    (c) tau = sqrt(.23) = .47958 (Brunmair & Richter 2019, mathematics tau^2 .23, p. 1041; claims.yaml
        interleaved-vs-blocked-overall-brunmair-richter-2019, checked against David's PDF 17 Nov; that PDF is not on
        this machine and is not re-read here), added in quadrature:
        - to B5's spread (ontology/claims.yaml, the B5 known-answer entry gains tau2 .23; ontology/check.py's ka_entry
          returns spread = sqrt(spread^2 + tau2), so known_answers.PUBLISHED["B5"] becomes (1.21, sqrt(.45^2 + .23) =
          .65758, .15)): SOURCE AMENDMENT 4 in diag/known_answers.py;
        - to IL1_d1's band: the key band = [sealed] -+ sqrt(se^2 + w^2 + tau^2) with se [sealed], w [sealed] (row 230's (b)
          widening, judgement: chess and typing at 4 x 6 attempts against fourth-grade maths at 4 x 11) and tau .47958:
          half-width .69977, band [0.5102, 1.9098], printed [0.51, 1.91]. One combined SD, the band under which row
          230 read "met" (|z| <= 1). Printed once, rounded from the unrounded value.
    The size clause is graded blind from the source before IL1_d1 is scored on it (GRADING below). The dir clause keeps
    its grades (direction, several sources); its band_task (Rohrer 2015's [.07, .77], staged) is superseded, since the
    key band now excludes 0 and rests on the design the harness runs.
  ROW 184 (a, b). patterns.ps_skill_builder's quit call passes slot = the attempt's 0-based position in its run of
    attempts on that domain (n_tries after this attempt, minus 1: quit_chance's own contract, "the attempt's 0-based
    position in its sitting", and the same as the evaluator's slot = gslot[0] - 1; row 184 wrote "slot=n_tries", the
    count before the attempt is made). evaluator/evaluate.py's _restudy_fixed quit (H1's restudy, R58_DESIGN_FIX)
    passes slot = gslot[0] - 1. quit_chance reads slot only under QUIT_CURVE, so with QUIT_CURVE 0 (the base)
    every output is unchanged; under QUIT_CURVE 1 or 2 both now face the position term.
  ROW 186. patterns.HARNESS_HINTS_ONLY (default 0): 1 makes the five statistics that call attempt(help_ok=False)
    (ld_practice, le_transfer, tf_tg, il_interleaving, sp1_spacing) call attempt(hints=False) instead: no hints, with
    rapid guessing, gaming and attribution running as usual ("no hints" only, David). It is world.HELP_OK_SPLIT 1
    restricted to these five calls (HELP_OK_SPLIT also reaches traces/cogload_rig1's calls).
  ROW 210 (b). out/release/disclosures-draft.md: "spacing leads with quitting off, and quitting adds about a quarter of
    E1" (row 108's read: E2 +.0362 raw, g +.186; E1 - E2 +.0120, a share .25 [.20, .29] of E1 on RBQ). Text only.

THE CLONE. lab/clone_lab.py Lab.freeze_applied(base = the merge base with origin/main): head/ = main, edit/ = this
branch's committed HEAD (the edits above), no edits applied in the lab. Worlds (spec names; T prefix = world constants
only, for the patterns readouts):
  base    {} (every flag off)
  RBQ     G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, QUIT_CURVE 2, with evaluate.R58_DESIGN_FIX (row 108's and
          row 230's base); TRBQ its world side.
  S230    RBQ + SIM_MAX 2.0, DISC_G 1.28 (row 230's selected point); TS230.
  V230    Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True; G9_R102 0, QUIT_CURVE 0: base) + SIM_MAX 2.0,
          DISC_G 1.28, with R58_DESIGN_FIX; TV230. Reported beside S230; decides nothing.
  TH186, TS230H186: base and TS230 with patterns.HARNESS_HINTS_ONLY 1; TSPLIT: base with HELP_OK_SPLIT 1.
Readouts: ka-n400 (Readout.ka), row30-n400, evals-e1-e13-h1 (h1_memory.evals_readout), targets-n1500
(Readout.targets), main-c2-n1500 (this file's main_readout: main_reads_103_104's, with patterns.* constants allowed in
the spec); b5tr-n400 (row230_il_b5_decomp.b5_readout on SPECS["B5"] only); ilr-<mode>-c2-n1500 (this file's IL readout:
row 230's, patterns.* allowed). Spent seeds only (clone_lab asserts it). At most two worker processes.

FLOOR (nothing below is read until F0 and F1 pass; a failure is "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0 N0: every flag off, head/ (main) equals edit/ (this branch) bit for bit (record digests) on ka-n400, row30-n400,
     evals-e1-e13-h1, targets-n1500 and main-c2-n1500, seeds 0 and 1. Pass: "FLOOR PASS: BRANCH = MAIN WITH EVERY
     FLAG OFF".
  F1 ROW 186 IS THE SPLIT: edit/ TH186 equals edit/ TSPLIT on main-c2-n1500, seed 0 (digest).
  F2 ROW 184 TAKES: on TRBQ, edit/ differs from head/ in at least one of PS1_spin, PS2_quit, PS2_share, PS_mastered on
     at least one of seeds 0-3; and on RBQ evals-e1-e13-h1 the edit's restudy arms differ from head's on some seed.
     Fails: "ROW 184 DOES NOT TAKE: NOT READ".
  F3 STUB: on edit/ TS230, seed 0, ilr-stub equals ilr-full (patterns.main to its end) on IL1_d1, IL1_d30 and the arm
     means exactly. Pass: stub for every IL job; fail: mode stop (fallback, not a floor failure).

READS, PRIORS AND VERDICTS (verdicts report; thresholds do not discard).
  A. ROW 230 CONFIRMATION, on S230 (decides) and V230 (reported), edit/ only.
     zB5 = (gbar - 1.21) / sqrt(.65758^2 + .15^2 + se_g^2): known_answers.PUBLISHED["B5"] after AMENDMENT 4 (read from the
       module, not typed), g per seed by row 230's rule on b5tr-n400 seeds 0-5.
     zIL = (Ibar - [sealed]) / sqrt([sealed]^2 + se_I^2): IL1_d1 on ilr seeds 0-3 against targets.yaml's new band (read from
       the file); and whether Ibar lies inside the band.
     PRIOR (row 230, on its clone with spread [sealed] for IL1): zB5 about [sealed], zIL about [sealed] to [sealed]; IL1_d1 about [sealed]-[sealed].
     Verdict on S230: "B5 AND IL1_d1 MEET THEIR BANDS AT SIM_MAX [sealed], DISC_G [sealed]" if |zB5| <= 1 and |zIL| <= 1 and Ibar
       is inside the band; else "NOT MET ON MAIN: <zB5, zIL, which binds>" (next: a fix-queue row; nothing is changed).
     Beside it, reported: the same on TRBQ at the base dials (SIM_MAX [sealed], DISC_G [sealed]) for IL1_d1 (ilr seeds 0-3) and
       B5 (seeds 0-5) (PRIOR: IL1_d1 about [sealed]-[sealed], below the new band: the new band is met only with the dials moved).
  B. ROW 184, on TRBQ (main-c2-n1500, seeds 0-3) and RBQ (evals-e1-e13-h1, seeds 0-3), head/ against edit/, paired by
     seed. Per key: the change, its paired SE, "MOVES + AT 3 SE" / "MOVES - AT 3 SE" / "NO CLEAR MOVE"; and against
     targets.yaml's band, inside or outside before and after, toward or away (|distance to the band| falls or rises).
     Keys: PS1_spin [.005, .12], PS2_quit [.04, .20], PS2_share [.30, .60], PS_mastered (no band); E1-E13 (no bands;
     each E's change by the same rule).
     PRIOR: under QUIT_CURVE 2 the position term raises the quit chance from the 6th attempt of a run (t > QC_T0 = 6),
       so PS2_quit rises a little and PS1_spin falls a little (both sizes under .02); among the E's only the restudy
       comparisons can move (E3 lower or no clear move); every other E bit-identical or no clear move.
     The same two keys at the base (QUIT_CURVE 0) are covered by F0 (bit-identical): their base band reads do not move.
  C. ROW 186, edit/ only, paired by seed, seeds 0-3: base against TH186 (main-c2-n1500), and TS230 against TS230H186
     (ilr). Keys: IL1_d1 (against the new band), IL1_d30, IL1_prac_blocked, IL1_prac_interleaved, LD_low, LD_high,
     LD_low_success, LD_high_success, LE_d, TF_ratio, TF_compare, TG_ratio, TG_invent_far, SP1_best_gap; per key the
     change, paired SE and the 3 SE label, and band reads before and after where the key has a band.
     PRIOR (H2's read on HEAD, diag/README 'Row 8'): LD_low about [sealed] and LD_*_success about [sealed] at 3 SE; IL1_d1 no
       clear move (H2: [sealed], SE [sealed]); the rest no clear move. The IL1_d1 verdict: "IL1_d1 UNMOVED BY THE HINTS-ONLY
       READING" if no clear move on both worlds, else "IL1_d1 MOVES UNDER THE HINTS-ONLY READING: <change, SE, band>".

GRADING (PLAYBOOK [sealed]; targets graded blind from the source). Before any IL1_d1 value is read against the new band, its
size clause ("d in [0.51, 1.91] at 1 day") is graded by two blind graders of different model families, from the clean
excerpt (blind_excerpts.py --keys IL1_d1, built after the source side is re-written) and Taylor & Rohrer's text only:
openai/gpt-6-sol and anthropic/claude-opus-5 through cross_family_grade.py (one prompt, PLAYBOOK 4.4's rules), neither
of which sees a model value or the other's grade. Reconciled by rule; the clause's role follows target_grades.
PRIOR: hazy (N: one study, n 24; the interval of d alone is wide), so the size clause is report-only and the band a
printed counterfactual; soft is possible (direction secure, on-age: ages 10-11 against the model's 8.5-10.5). Whatever
the grade, the band and the source stand (David's decision); the grade sets the clause's role.

E3. None of these changes reaches what E3 reads (the simulator's answer log at defaults: world.py is not edited and F0
shows every output unchanged with the flags off), so E3's recovery check is not re-run; F0 is the evidence.

AMENDMENT 1 (19 Nov 2026, written before it ran; the reads above were already running on the first clone). Main moved
while the reads ran: row 222's rival switches (world.py AE_* and EXPLAIN_*, clean_switches' no_goals)
were merged into main, and main was merged into this branch (no conflict). F0 is repeated on a new clone against the
new main (`floor2`: Lab.freeze_applied with head/ = the new merge base, edit/ = the merged branch, the same five
readouts, seeds 0-1, every flag off), with test_clean_switches.py and test_switches.py. Pass: "FLOOR PASS:
MERGED BRANCH = NEW MAIN WITH EVERY FLAG OFF". The reads (A, B, C) stay on the first clone: no read uses a new switch,
and with every new switch off main's outputs are unchanged (own floor).

    LDA_SCRATCH_DIR=<scratch> python3 diag/model_flags.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/model_flags.py go [hours]   # floor, then reads; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/model_flags.py report                  # diag/out/model-flags/report.json
"""
from __future__ import annotations

import contextlib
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
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "model-flags"
OUT = HERE / "out" / "model-flags"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = int(os.environ.get("FLAGS_WORKERS", "2"))  # at most two local processes (the brief)
FLOOR_SEEDS = [0, 1]
SEEDS = [0, 1, 2, 3]
B5_SEEDS = [0, 1, 2, 3, 4, 5]
K3 = 3.0
DF = {"evaluate.R58_DESIGN_FIX": True}
RBQ_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "QUIT_CURVE": 2}
VBC_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True}
DIALS = {"SIM_MAX": 2.0, "DISC_G": 1.28}
H186 = {"patterns.HARNESS_HINTS_ONLY": 1}
SPECS = {
    "RBQ": {"set": dict(RBQ_SET), "harness": dict(DF)}, "TRBQ": {"set": dict(RBQ_SET)},
    "S230": {"set": {**RBQ_SET, **DIALS}, "harness": dict(DF)}, "TS230": {"set": {**RBQ_SET, **DIALS}},
    "V230": {"set": {**VBC_SET, **DIALS}, "harness": dict(DF)}, "TV230": {"set": {**VBC_SET, **DIALS}},
    "TH186": {"set": dict(H186)}, "TS230H186": {"set": {**RBQ_SET, **DIALS, **H186}},
    "TSPLIT": {"set": {"HELP_OK_SPLIT": 1}},
}
MAIN_SPECS = {"RBQ": SPECS["RBQ"], "TRBQ": SPECS["TRBQ"]}  # the main lab (head = edit = main): row 184's "before"
PS_KEYS = ("PS1_spin", "PS2_quit", "PS2_share", "PS_mastered")
C_KEYS = ("IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved", "LD_low", "LD_high", "LD_low_success",
          "LD_high_success", "LE_d", "TF_ratio", "TF_compare", "TG_ratio", "TG_invent_far", "SP1_best_gap")
IL_KEYS = ("IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved")


# ------------------------------------------------------------------------------------------------ job side
def _split_set(spec):
    """World constants and patterns.* constants of a spec's set (one OVERRIDE carries both)."""
    st = dict(spec.get("set", {}))
    pat = {k.split(".", 1)[1]: v for k, v in st.items() if k.startswith("patterns.")}
    wld = {k: v for k, v in st.items() if not k.startswith("patterns.")}
    return wld, pat


def _env(spec, n, tag):
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    wld, pat = _split_set(spec)
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in wld.items()] \
        + [f"patterns.{k}={v!r}" for k, v in pat.items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"{tag}-{os.getpid()}"
    import world as W
    import patterns as P
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in wld.items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    for k, v in pat.items():
        assert getattr(P, k) == type(getattr(P, k))(v), f"patterns.{k} did not take"
    return W, P


def main_readout(root, spec, seed, params):
    """patterns.main at C2 (main_reads_103_104.main_readout's procedure), with patterns.* constants allowed in the set."""
    import main_reads_103_104 as MR
    assert set(spec) <= {"set"}, "world and patterns constants only"
    n = int(params.get("n", 1500))
    W, P = _env(spec, n, f"flagsm-s{seed}")
    CL._assert_tree(root)
    by_fn, cap = {}, {}

    def wrap(name):
        f = getattr(P, name)

        def g(*a, **kw):
            r = f(*a, **kw)
            by_fn[name] = {k: MR._num(v) for k, v in r.items()}
            return r
        return g
    for name in tuple(MR.FUNCS) + ("p4_assistance", "ps_skill_builder", "ld_practice"):
        setattr(P, name, wrap(name))
    o_score = P.score

    def score(r):
        cap.update(r)
        return o_score(r)
    P.score = score
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    CL._assert_tree(root)
    allst = {k: v for k, v in ((k, MR._num(v)) for k, v in cap.items()) if v is not None}
    return {"stats": {"by_fn": by_fn, "all": allst}, "digest": CL.digest(allst)}


class _StopIL(Exception):
    pass


def il_readout(root, spec, seed, params):
    """patterns.main at C2 until il_interleaving returns (row230_il_b5_decomp.il_readout's procedure; mode stub: the
    other day-0-300 harnesses stubbed; full: main run to its end); patterns.* constants allowed in the set."""
    import numpy as np
    import row230_il_b5_decomp as R230
    assert set(spec) <= {"set"}, "world and patterns constants only"
    mode = params["mode"]
    assert mode in ("stub", "full"), mode
    W, P = _env(spec, int(params.get("n", 1500)), f"flagsi-s{seed}")
    CL._assert_tree(root)
    cap = {"in": False, "y": []}
    o_ts, o_il = W.test_score, P.il_interleaving
    got = {}

    def test_score(*a, **kw):
        r = o_ts(*a, **kw)
        if cap["in"] and kw.get("form") in (6114, 6115):
            cap["y"].append(np.asarray(r[0], float).mean(1))
        return r

    def il(w):
        cap["in"] = True
        try:
            r = o_il(w)
        finally:
            cap["in"] = False
        got.update(r)
        if mode != "full":
            raise _StopIL
        return r
    W.test_score, P.il_interleaving = test_score, il
    if mode == "stub":
        for name in R230.STUBS:
            if hasattr(P, name):
                setattr(P, name, lambda *a, **kw: {})
    sys.argv = ["patterns.py", "--seed", str(seed)]
    try:
        with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
            P.main()
    except _StopIL:
        pass
    for f in (Path(root) / "out").glob(f"patterns-*{os.environ['TAG']}*"):
        f.unlink()
    CL._assert_tree(root)
    y = cap["y"]
    assert len(y) == 4, len(y)
    a = P.arms(None, 6112)
    out = {}
    for lag, (y0, y1) in ((1, y[0:2]), (30, y[2:4])):
        s = (y0 + y1) / 2
        out[f"IL1_interleaved_{lag}"], out[f"IL1_blocked_{lag}"] = float(s[a].mean()), float(s[~a].mean())
    for k in IL_KEYS:
        out[k] = float(got[k])
    return {"stats": out, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ parent side
_RD = {}


def rd(name):
    if not _RD:
        import h1_memory as H1
        KA = CL.known_answers_module()
        _RD.update({
            "ka": H1.rd_ka(), "row30": H1.RD_R30, "evals": H1.RD_EVA, "targets": H1.RD_TGT,
            "main": Readout.custom("model_flags:main_readout", {"n": 1500}, name="main-c2-n1500"),
            "b5": Readout.custom("row230_il_b5_decomp:b5_readout", {"n": 400, "specs": {"TR": KA.SPECS["B5"]}},
                                 name="b5tr-n400"),
            "il_stub": Readout.custom("model_flags:il_readout", {"n": 1500, "mode": "stub"}, name="ilr-stub-c2-n1500"),
            "il_full": Readout.custom("model_flags:il_readout", {"n": 1500, "mode": "full"}, name="ilr-full-c2-n1500"),
        })
    return _RD[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP / "branch")


def lab_main():
    return Lab(SCR / "lab-main", keep=KEEP / "main")


def setup():
    L = lab()
    sha = L.freeze_applied()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    M = lab_main()
    msha = M.freeze(commit=L.meta["base"])
    for k, v in MAIN_SPECS.items():
        M.add_spec(k, v)
    print("branch lab: edit at", sha[:9], "head at", L.meta["base"][:9], "| main lab at", msha[:9])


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


FLOOR_RDS = ("ka", "row30", "evals", "targets", "main")


def floor_jobs(L):
    return [L.job(rd(r), t, "base", s, pythonpath=PYPATH) for s in FLOOR_SEEDS for r in FLOOR_RDS for t in ("head", "edit")]


def read_jobs_branch(L):
    J = [L.job(rd("main"), "edit", "TSPLIT", 0, pythonpath=PYPATH), L.job(rd("main"), "edit", "TH186", 0, pythonpath=PYPATH),
         L.job(rd("il_full"), "edit", "TS230", 0, pythonpath=PYPATH), L.job(rd("il_stub"), "edit", "TS230", 0, pythonpath=PYPATH)]
    J += [L.job(rd("b5"), "edit", sp, s, pythonpath=PYPATH) for sp in ("S230", "V230", "RBQ") for s in B5_SEEDS]
    J += [L.job(rd("il_stub"), "edit", sp, s, pythonpath=PYPATH) for sp in ("TS230", "TV230", "TRBQ", "TS230H186")
          for s in SEEDS]
    J += [L.job(rd("evals"), "edit", "RBQ", s, pythonpath=PYPATH) for s in SEEDS]
    J += [L.job(rd("main"), "edit", sp, s, pythonpath=PYPATH) for sp in ("base", "TH186", "TRBQ") for s in SEEDS]
    return J


def read_jobs_main(M):
    return ([M.job(rd("evals"), "edit", "RBQ", s, pythonpath=PYPATH) for s in SEEDS]
            + [M.job(rd("main"), "edit", "TRBQ", s, pythonpath=PYPATH) for s in SEEDS])


def floor_report(L):
    N0 = {f"{rd(r).name}|s{s}": _rec(L, r, "head", "base", s)["digest"] == _rec(L, r, "edit", "base", s)["digest"]
          for r in FLOOR_RDS for s in FLOOR_SEEDS}
    ok = all(N0.values())
    return {"N0": N0, "pass": ok, "verdict": "FLOOR PASS: BRANCH = MAIN WITH EVERY FLAG OFF" if ok else "FLOOR FAIL: NOT READ"}


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L, M = lab(), lab_main()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"] or os.environ.get("FLAGS_FLOOR_ONLY"):
        return
    ok = _run(L, read_jobs_branch(L), deadline)
    ok = _run(M, read_jobs_main(M), deadline) and ok
    print("reads done" if ok else "chunk ended (reads); run go again", flush=True)


# ------------------------------------------------------------------------------------------------ report
def _arr(L, r, tree, spec, seeds, key, sub="all"):
    import numpy as np
    out = []
    for s in seeds:
        st = _rec(L, r, tree, spec, s)["stats"]
        st = st[sub] if sub and sub in st else st
        out.append(float(st[key]) if st.get(key) is not None else float("nan"))
    return np.array(out)


def _paired(a, b):
    import numpy as np
    d = b - a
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


def _band_read(v, band):
    lo, hi = band
    inside = bool(lo <= v <= hi)
    return {"band": [lo, hi], "inside": inside, "distance": 0.0 if inside else float(min(abs(v - lo), abs(v - hi)))}


def _bands():
    sys.path.insert(0, str(WM))
    import targets as T
    sys.path.remove(str(WM))
    return {k: tuple(v) for k, v in T.current().items()}


def _with_bands(p, band):
    if band is None or not all(math.isfinite(x) for x in (p["before"], p["after"])):
        return p
    b0, b1 = _band_read(p["before"], band), _band_read(p["after"], band)
    p["band_before"], p["band_after"] = b0, b1
    p["toward_band"] = ("toward" if b1["distance"] < b0["distance"] else "away" if b1["distance"] > b0["distance"]
                        else "same")
    return p


def _g_b5(rec):
    s = rec["stats"]["summary"]["TR"]
    x, y = s["interleaved"]["immediate|all"], s["blocked"]["immediate|all"]
    return (x[0] - y[0]) / math.sqrt((x[1] + y[1]) / 2)


def part_a(L):
    import numpy as np
    KA = CL.known_answers_module()
    size, spread, wid, _ = KA.PUBLISHED["B5"]
    band = _bands()["IL1_d1"]
    hw = math.sqrt(2 / 12 + 1.21 ** 2 / 48 + 0.25 ** 2 + 0.23)  # the band rule, unrounded (targets.yaml re_sourced)
    out = {"PUBLISHED_B5": [size, spread, wid], "IL1_band": list(band), "IL1_half_width_unrounded": hw}
    for w, b5sp, ilsp in (("S230", "S230", "TS230"), ("V230", "V230", "TV230"), ("RBQ_base_dials", "RBQ", "TRBQ")):
        g = np.array([_g_b5(_rec(L, "b5", "edit", b5sp, s)) for s in B5_SEEDS])
        se_g = float(g.std(ddof=1) / math.sqrt(len(g)))
        zb = (float(g.mean()) - size) / math.sqrt(spread ** 2 + wid ** 2 + se_g ** 2)
        il = _arr(L, "il_stub", "edit", ilsp, SEEDS, "IL1_d1", sub=None)
        se_i = float(il.std(ddof=1) / math.sqrt(len(il)))
        zi = (float(il.mean()) - 1.21) / math.sqrt(hw ** 2 + se_i ** 2)
        inside = bool(band[0] <= il.mean() <= band[1])
        rec = {"B5_g": float(g.mean()), "B5_se": se_g, "zB5": zb, "IL1_d1": float(il.mean()), "IL1_se": se_i, "zIL": zi,
               "IL1_inside_band": inside, "B5_per_seed": g.tolist(), "IL1_per_seed": il.tolist()}
        if w in ("S230", "V230"):
            met = abs(zb) <= 1 and abs(zi) <= 1 and inside
            binds = "B5" if abs(zb) > abs(zi) else "IL1_d1"
            rec["verdict"] = (_SB.lit("model/diag/model_flags.py@478-1") if met
                              else f"NOT MET ON MAIN: zB5 {zb:+.2f}, zIL {zi:+.2f}, {binds} binds")
        out[w] = rec
    out["decides"] = "S230"
    return out


def part_b(L, M):
    import numpy as np
    bands = _bands()
    ps, ev = {}, {}
    for k in PS_KEYS:
        ps[k] = _with_bands(_paired(_arr(M, "main", "edit", "TRBQ", SEEDS, k), _arr(L, "main", "edit", "TRBQ", SEEDS, k)),
                            bands.get(k))
    base = {k: _with_bands(_paired(_arr(L, "main", "edit", "base", SEEDS, k), _arr(L, "main", "edit", "base", SEEDS, k)),
                           bands.get(k)) for k in PS_KEYS}
    ea = [_rec(M, "evals", "edit", "RBQ", s)["stats"]["E"] for s in SEEDS]  # evals_readout's stats are {"E": {E1..E13}}
    eb = [_rec(L, "evals", "edit", "RBQ", s)["stats"]["E"] for s in SEEDS]
    for k in sorted(k for k, v in ea[0].items() if isinstance(v, (int, float)) and not isinstance(v, bool)):
        ev[k] = _paired(np.array([float(x[k]) for x in ea]), np.array([float(x[k]) for x in eb]))
    took = any(abs(v["change"]) > 0 for v in ps.values())
    etook = any(abs(v["change"]) > 0 for v in ev.values())
    return {"PS on TRBQ (main-c2-n1500), main -> branch": ps, "PS at the base (QUIT_CURVE 0), branch": base,
            "E on RBQ (evals-e1-e13-h1), main -> branch": ev,
            "F2": {"ps_takes": took, "restudy_takes": etook,
                   "verdict": "ROW 184 TAKES" if took and etook else "ROW 184 DOES NOT TAKE: NOT READ"}}


def part_c(L):
    bands = _bands()
    a, b = _rec(L, "main", "edit", "TSPLIT", 0), _rec(L, "main", "edit", "TH186", 0)
    out = {"F1": {"equal": a["digest"] == b["digest"],
                  "verdict": "ROW 186 IS THE SPLIT" if a["digest"] == b["digest"] else "F1 FAILS: NOT READ"}}
    out["base -> TH186 (main-c2-n1500)"] = {k: _with_bands(_paired(
        _arr(L, "main", "edit", "base", SEEDS, k), _arr(L, "main", "edit", "TH186", SEEDS, k)), bands.get(k)) for k in C_KEYS}
    out["TS230 -> TS230H186 (ilr-stub)"] = {k: _with_bands(_paired(
        _arr(L, "il_stub", "edit", "TS230", SEEDS, k, sub=None), _arr(L, "il_stub", "edit", "TS230H186", SEEDS, k, sub=None)),
        bands.get(k)) for k in IL_KEYS}
    il = [out["base -> TH186 (main-c2-n1500)"]["IL1_d1"]["label"], out["TS230 -> TS230H186 (ilr-stub)"]["IL1_d1"]["label"]]
    out["IL1_d1_verdict"] = ("IL1_d1 UNMOVED BY THE HINTS-ONLY READING"
                             if all(x in ("NO CLEAR MOVE", "BIT-IDENTICAL") for x in il)
                             else "IL1_d1 MOVES UNDER THE HINTS-ONLY READING: see the two blocks")
    return out


def report():
    L, M = lab(), lab_main()
    f = floor_report(L)
    rep = {"what": "flags (diag/model_flags.py): floor, row 230 confirmation, rows 184 and 186 reads; development "
                   "evidence on spent seeds",
           "branch_commit": L.meta["commit"], "main_base": L.meta["base"], "floor": f}
    if f["pass"]:
        s = _rec(L, "il_stub", "edit", "TS230", 0)["stats"]
        t = _rec(L, "il_full", "edit", "TS230", 0)["stats"]
        rep["F3_stub"] = {"equal": all(s[k] == t[k] for k in s), "stub": s, "full": t}
        assert rep["F3_stub"]["equal"], "F3 failed: the stub changes IL1 (re-run in full mode, the fallback)"
        rep["A_row230"] = part_a(L)
        rep["B_row184"] = part_b(L, M)
        rep["C_row186"] = part_c(L)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    return rep


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "floor2":  # AMENDMENT 1: F0 against the new main, on a new clone
        L2 = Lab(SCR / "lab-floor2", keep=KEEP / "floor2")
        if not L2.meta_path.exists():
            L2.freeze_applied()
        _run(L2, floor_jobs(L2))
        f2 = floor_report(L2)
        f2["verdict"] = f2["verdict"].replace("BRANCH = MAIN", "MERGED BRANCH = NEW MAIN")
        f2.update({"edit_commit": L2.meta["commit"], "head_base": L2.meta["base"]})
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "floor2.json").write_text(json.dumps(f2, indent=1) + "\n")
        print(f2["verdict"], flush=True)
    elif cmd == "report":
        r = report()
        print(json.dumps({"floor": r["floor"]["verdict"], **({"A": {w: r["A_row230"][w].get("verdict") for w in ("S230", "V230")},
                          "F2": r["B_row184"]["F2"]["verdict"], "F1": r["C_row186"]["F1"]["verdict"],
                          "IL1_d1": r["C_row186"]["IL1_d1_verdict"]} if "A_row230" in r else {})}, indent=1))
    else:
        raise SystemExit(__doc__)
