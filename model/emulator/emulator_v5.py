"""
Emulator run 5 (19 Nov 2026): fix-queue row 31, the world ensemble, on Vbc. WORLD-ENSEMBLE-DESIGN.md steps 1-7, built
as "How to run an ensemble after flight 2" says: emulator_v4.py copied, its docstring rewritten as this run's
pre-registration, committed before any simulator run of this script. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT
TARGETS: every target read here was used to tune the reference model; a configuration that matches them is
not confirmed by it, and nothing here is a flight result, a registration or an adoption. No pinned file, registry
(mechanisms.yaml, targets.yaml, target_registry.py) or world.py is edited: the switches and the base are installed on a
frozen copy from outside world.py. Everything not stated below is run 4's, unchanged (emulator_v4.py's docstring: the
sliced design, replication, the stochastic-kriging GP and its kernel, the scaled "emulated" bar, Sobol, Amendments 1-2
(the confirmation wave), the step-6 world picks, the frozen copy and hash checks, the narrow entry point).

WHAT CHANGES FROM RUN 4
  BASE: Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True; h1_memory.VBC_W) on top of C2 in every job's OVERRIDE; in the
    step-6 evaluator jobs also evaluate.R58_DESIGN_FIX True (Vbc's evaluator form, as rows 102 and 108 ran it).
  SWITCHES (emulator/ensemble_switches.py, clean_switches' interface; tests in test_ensemble_switches.py, passed before
    this file was committed: no-op bit identity, build scope, draw-aligned at build, acts; mapped in mechanism_map.yaml
    for no_item_memory and no_known, disc_spacing_only UNMAPPED, the map not edited). Label c<item><known><disc>, 1 =
    rival form; c000 is Vbc. Chosen by the rule: a class-A rival (rival_audit.yaml) that a fix-queue row names as
    entering this ensemble or whose screen state asks for a joint fit (diag/out/rival-screen/table.md):
      no_item_memory     item-memory/none (MEM_FAST 0, MEM_DUR 0): row 152.
      no_known           known-state/logistic-only (USE_KNOWN 0): CANDIDATE FIX, "joint fit on B8 and H1_bottom" (row 99).
      disc_spacing_only  discrimination/spacing-only (DISC_G 0): OPEN: NEEDS A JOINT FIT.
    Not entered, with reason: memory/power-no-floor (CANDIDATE FIX, but its switch needs MEM_C free, a new continuous
    input with no fit grid); discrimination/none, parental/none, transfer/no-span, lesson/curriculum-ceiling (NEEDS A
    JOINT FIT; a fourth switch doubles the configurations past the budget: next ensemble); row 230's IL parts and row
    235's learned choice (harness patches or NOT YET EXPRESSIBLE, not world switches); run 4's no_lesson_attachment and
    no_chunks (equifinal on these targets in run 4; chunking/none TESTED: DISFAVOURED).
  G9 DIALS AND G9_R102: G9_AR = 19.953 x 2^j, j uniform in [-3, 5], and G9_AS = 2^a, a uniform in [-4, 2] (row 102's
    grid), added to run 4's 26 continuous inputs (28; 31 inputs with the switches). G9_R102 is not a switch: it sets
    exactly the point j = 3, a = -1 (world.G9_R102_AR / G9_AR = 8, G9_R102_AS / G9_AS = .5) with every other input at
    Vbc. Per configuration the emulated implausibility is read at the Vbc point (j = a = 0) and at the G9_R102 point.
  TARGETS: run 4's 33 C2 rows (last-registration bands) plus LB_ratio_k (row 237 settled 19 Nov: targets.bands()
    [1.69, inf), the floor 0.9 x 1.88 from Conway et al. 1991), computed by the narrow entry point after the trajectory
    (patterns.lb_known on the run's final world, branches only) and bit-checked against the full patterns.py with the
    rest. LB_ratio_k's band is one-sided: I = max(0, 1.69 - mu) / sqrt(var_em + sigma_seed^2 + .29^2), .29 = half the
    correction-rule spread 1.30-1.88 (row 237), its structural SD at every discrepancy reading, no band-SD term.
    P13_summer_loss is already a row (G9_AR moves both).
  TUNED-UNDER RECORD (bug 6): target-switch-config-v5.json: every row tuned with no switch applied AND with G9 off; Vbc
    and the G9 dials were never re-tuned against the 33 rows, so c000 at the Vbc point is not "the tuned model".
  SIZE: N_MAX 312 (10.1 per input), N_STOP 160; design rng 20261119; budget 5.5 h at 3 workers as run 4 (sizing rule
    unchanged, from this run's check timings).
  STEP-6 CLEAR SIGN: k = 3 SE (bug 22; SIGN_K_NEXT, out/discriminate-v1/classifier.json), in the real step 6 and in
    FL7. Advice agreement: across the SURVIVING configurations, unweighted (David, 14 Nov): ROBUST only when every
    surviving configuration has the same clear sign. No weights and no P(+) are computed (rows 152, 230 and 234 speak of
    a weighted ensemble; that is David's call and is not made here). Row 234's row-108 rule (g units, margin) is not
    applied: next ensemble.

FLOOR (run 4's FL1-FL7 on this run's design arrays, nothing real read unless all pass at noise .3; "FLOOR FAIL: NOT
  READ" otherwise). The planted world the ensemble must rule out: FL4 (every s1 = 0 configuration ruled out by f1's
  target, f1 named, f2 not). The inert switch it must not act on: FL3 (s2, s3 with T <= .02, the f2 null centred) and
  FL4 (every s1 = 1 configuration kept whatever s2, s3). FL7 names SW[1] (no_known) as the planted world switch.
  Before the floor: check (narrow = full patterns.py on 24/24 keys at c000 and c111, seed 0) and corners (the map
  equals run 3's on the 26 shared inputs to 1e-12; W.build at corners, bounds, 200 random points with Vbc).

AMENDMENT 1 (19 Nov, after `check` and before the floor, any design run or any real reading). check failed on
  LB_ratio_k alone (23/24 bit-identical at c000 and c111): lb_known reads the run's world after main's post-trajectory
  calls, which move its random stream. The narrow job now copies the world (W.branch, stream included) just after
  v8f_stats and runs main's calls from there to lb_known in main's order (kp_term_pooled skipped: it reads a list
  only), discarding all but LB_ratio_k (lb_after). check is re-run and must be 24/24 before plan. trace runs the pat job
  at N 500 instead of 200 (p5_p6_rich, now on its path, samples 400 learners without replacement).
AMENDMENT 2 (19 Nov, the floor's first run crashed before writing anything, so nothing was read): the per-configuration
  alternative emulator (run 4's "deciding nothing" reading) failed to factor at 22 points in 28 dimensions. A
  configuration whose alternative fails is skipped there (its RMSE reads NaN); FL1-FL7 are unchanged.
AMENDMENT 3 (19 Nov, after the floor's second run, before any real output was read; 5 centre jobs had run). FLOOR FAIL
  (out/v5/floor-a2-fail.json): at noise .3 FL1, FL3, FL5-FL7 passed; FL2 failed (no pair index computed: the
  emulator's T - S stayed under .02 for Q_RUN and G_PRACTICE) and FL4 failed only on false exclusion (.011-.014 in the
  four kept configurations against <= .01; every planted-wrong configuration ruled out by f1, every right one kept, x*
  kept). Named defect: the design. At this run's measured 155 s per run (Vbc plus LB_ratio_k, 1.7 x run 4's) the
  5.5-hour budget cut it to 176 points (5.7 per input), too thin to resolve run 4's planted pairs or the NROY edge.
  Fix: the budget is 9.0 hours at 3 workers, which restores N_MAX (312, 10.1 per input, run 4's density); the design
  is re-planned (same rng) and the floor re-run on it, unchanged; nothing is read unless it passes. The cut design's
  centre runs are design-independent and kept.
AMENDMENT 4 (19 Nov, after the floor's third run, before any real output was read). On the full design FL4 passed
  (false exclusion .0015-.0053) and every check passed except FL2, at both noise levels (out/v5/floor-a3-fail.json):
  the pair indices are computed only among inputs with T - S above .02, and the emulator put Q_RUN and G_PRACTICE at
  .019 and .018 against true .041 and .036 (within FL1's .05), so neither planted pair could be formed. Named defect:
  the pair-selection floor sits at half the planted pairs' true T - S. Fix: the floor is .01, here and in the real
  report's Sobol step; the floor is re-run unchanged otherwise. Pairs decide no survival or advice verdict.

VERDICT STRINGS: run 4's ("FLOOR PASS" | "FLOOR FAIL: NOT READ"; "PIPELINE WORKS" | "PIPELINE DOES NOT WORK: <clauses>";
  "SURVIVES (share x)" | "RULED OUT ON THESE TARGETS (by: <keys>)"; "OUT OF REACH IN EVERY CONFIGURATION: <keys>";
  "ROBUST (+|-)" | "DEPENDS ON THE WORLD (switch: <name>)" | "UNSETTLED" | "NOT TESTABLE"), plus per configuration
  "VBC POINT KEPT|RULED OUT IN <cfg>" and "G9_R102 POINT KEPT|RULED OUT IN <cfg>". Every reading carries "PROCESS CHECK
  ON SPENT TARGETS, NOT EVIDENCE". A configuration's survival here does not settle its rival (spent targets).

    EMU_SCRATCH=<scratch>/emu5 python3 emulator_v5.py freeze | check | trace | corners | plan | floor | run | match |
        run-confirm | run-eval | report
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import ast  # noqa: E402
import contextlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import pickle  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from itertools import product  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emulator as V1  # noqa: E402  pilot: GP, sobol, planted function, design helpers
import emulator_v2 as V2  # noqa: E402  narrow entry point, C2 strings, kept keys
import emulator_v3 as V3  # noqa: E402  fitted constants, analytic-gradient GP

sys.path.remove(str(HERE))
WM, REPO, WMREL = V1.WM, V1.REPO, V1.WMREL
OUT = HERE / "out" / "v5"
CONFIG = HERE / "fit-config.json"
TSC = HERE / "target-switch-config-v5.json"
SIM = Path(os.environ.get("EMU_SIM_V5", V1.SCRATCH / "emulator-sim-v5"))
RUNS = Path(os.environ.get("EMU_RUNS_V5", V1.SCRATCH / "emulator-runs-v5"))
SIMWM = SIM / WMREL
N, N_EVA = 1500, 400
WORKERS = 3
BUDGET = 9.0 * 3600 * WORKERS  # Amendment 3 (was 5.5 h)
SAFETY = 1.15
N_MAX, N_STOP, M_VALID = 312, 160, 3
EVA_EST = 70.0
DESIGN_SEED = 20261119
CENTRE_SEEDS = [0, 1, 2, 3]
SPENT = V2.SPENT
K_WORLDS = 4
CUT = 3.0
DISC = .25            # sigma_disc = DISC x half-width (fixed in the docstring)
DISC_READINGS = (0.0, .5)
FILES = V2.FILES + [f for f in V1.FILES if "/evaluator/" in f] + [f"{WMREL}/clean_switches.py", f"{WMREL}/emulator/ensemble_switches.py"]
VBC = "G9=1,G9_F1_SESS=4,G9_F1_RTRACE=True"  # the base (h1_memory.VBC_W); its evaluator form adds R58_DESIGN_FIX
G9DIALS = [("G9_AR", 19.95272917004801, -3.0, 5.0), ("G9_AS", 1.0, -4.0, 2.0)]  # value x 2^j, j uniform (row 102 grid)
R102_J = {"G9_AR": 3.0, "G9_AS": -1.0}  # world.G9_R102_AR / G9_AR = 8, G9_R102_AS / G9_AS = .5
EXTRA = {"LB_ratio_k": "pat"}  # targets.bands() band; one-sided
LB_DISC = (1.88 - 1.30) / 2  # Conway et al. 1991 correction-rule spread (row 237), absolute structural SD
PAT_KEYS5 = V2.PAT_KEYS + list(EXTRA)

JUDGEMENT_KEPT = ["E_INNER", "G_PRACTICE", "Q_RUN", "IDIO_SD", "SSB", "Q0", "RATE_B", "HELP_PROP"]
FITTED = [f for f in V3.FITTED]  # all 18 kept
JUDGE = [(n, v, sc) for n, v, sc in V1.INPUTS if n in JUDGEMENT_KEPT]
assert [n for n, *_ in JUDGE] == JUDGEMENT_KEPT
CONT = [n for n, *_ in JUDGE] + [n for n, *_ in FITTED] + [n for n, *_ in G9DIALS]
DC = len(CONT)  # 28
DROPPED = [n for n, *_ in V1.INPUTS if n not in JUDGEMENT_KEPT]


def switch_names():
    """clean_switches.SWITCHES read by parsing the file (the copy's once frozen), never by importing the repository's."""
    f = (SIMWM / "emulator" if (SIMWM / "emulator" / "ensemble_switches.py").exists() else HERE) / "ensemble_switches.py"
    for node in ast.parse(f.read_text()).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SWITCHES":
            return ast.literal_eval(node.value)
    raise SystemExit("no SWITCHES literal in ensemble_switches.py")


SWITCHES = switch_names()
SW = list(SWITCHES)          # order = bit order of the configuration label
NS = len(SW)
D = DC + NS
CONFIGS = ["c" + "".join(map(str, b)) for b in product((0, 1), repeat=NS)]
NAMES = CONT + SW


def bits(cfg):
    return np.array([int(ch) for ch in cfg[1:]], float)


# ------------------------------------------------------------------------------------------------ map (bug 17)
def cfg_json():
    return json.loads(CONFIG.read_text())


def chains():
    return [[(n, int(p)) for n, p in c["chain"]] for c in cfg_json()["joint_constraints"]]


def _bounds():
    return {n: (lo, hi) for n, lo, hi, _ in FITTED}


def to_values(u):
    """Unit cube (26) -> values. Judgement constants on the screen's scales; fitted constants linear on their fit grids;
    then each joint constraint chain from fit-config.json by conditional caps (run 3's Amendment 1 map, generic)."""
    u = np.asarray(u, float)
    v = {}
    for (n, val, sc), x in zip(JUDGE, u[:len(JUDGE)]):
        if sc == "log":
            v[n] = float(val * 2.0 ** (2 * x - 1))
        elif sc == "add":
            v[n] = float(val + (2 * x - 1))
        else:
            lg = math.log(val / (1 - val)) + (2 * x - 1) * math.log(2)
            v[n] = float(1 / (1 + math.exp(-lg)))
    b = _bounds()
    ix = {n: i for i, n in enumerate(CONT)}
    for n, lo, hi, _ in FITTED:
        v[n] = float(lo + u[ix[n]] * (hi - lo))
    for n, val, lo, hi in G9DIALS:
        v[n] = float(val * 2.0 ** (lo + u[ix[n]] * (hi - lo)))
    for ch in chains():
        first, p0 = ch[0]
        room = 1.0 - v[first] ** p0
        for n, p in ch[1:]:
            lo, hi = b[n]
            cap = min(hi, max(room, 0.0) ** (1.0 / p))
            v[n] = float(lo + u[ix[n]] * (cap - lo))
            room -= v[n] ** p
    return v


def to_u(v):
    u = np.empty(DC)
    b = _bounds()
    ix = {n: i for i, n in enumerate(CONT)}
    for i, (n, val, sc) in enumerate(JUDGE):
        x = float(v[n])
        if sc == "log":
            u[i] = (math.log2(x / val) + 1) / 2
        elif sc == "add":
            u[i] = (x - val + 1) / 2
        else:
            u[i] = ((math.log(x / (1 - x)) - math.log(val / (1 - val))) / math.log(2) + 1) / 2
    for n, lo, hi, _ in FITTED:
        u[ix[n]] = (float(v[n]) - lo) / (hi - lo)
    for n, val, lo, hi in G9DIALS:
        u[ix[n]] = (math.log2(float(v[n]) / val) - lo) / (hi - lo)
    for ch in chains():
        first, p0 = ch[0]
        room = 1.0 - float(v[first]) ** p0
        for n, p in ch[1:]:
            lo, hi = b[n]
            cap = min(hi, max(room, 0.0) ** (1.0 / p))
            u[ix[n]] = (float(v[n]) - lo) / (cap - lo) if cap > lo else 0.0
            room -= float(v[n]) ** p
    return u


def feasible(v):
    return all(sum(float(v[n]) ** p for n, p in ch) <= 1 + 1e-9 for ch in chains())


def default_u():
    f = cfg_json()["fitted_constants"]
    v = {n: val for n, val, _ in JUDGE}
    v.update({n: float(f[n]["c2_value"]) for n, *_ in FITTED})
    v.update({n: val for n, val, *_ in G9DIALS})
    return to_u(v)


def r102_u():
    """Vbc's point with G9_AR and G9_AS at G9_R102's values: what turning G9_R102 on sets."""
    u = default_u()
    for n, val, lo, hi in G9DIALS:
        u[CONT.index(n)] = (R102_J[n] - lo) / (hi - lo)
    return u


# ------------------------------------------------------------------------------------------------ frozen copy
def freeze():
    commit = subprocess.check_output(["git", "rev-parse", V1.BRANCH], cwd=REPO, text=True).strip()
    rec = {"branch": V1.BRANCH, "commit": commit, "sim": str(SIM), "files": {}}
    for f in FILES:
        data = subprocess.check_output(["git", "show", f"{commit}:{f}"], cwd=REPO)
        p = SIM / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        rec["files"][f] = V1.hashlib.sha256(data).hexdigest()
    (SIMWM / "out").mkdir(exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "freeze.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"froze {len(FILES)} files at {commit} into {SIM}")


def check_hashes():
    rec = json.loads((OUT / "freeze.json").read_text())
    bad = [f for f, h in rec["files"].items() if not (SIM / f).exists() or V1.sha(SIM / f) != h]
    if bad:
        raise SystemExit(f"FROZEN COPY CHANGED: {bad}; stopping")


def _use_copy():
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    for p in (str(WM), str(HERE)):
        while p in sys.path:
            sys.path.remove(p)
    sys.path.insert(0, str(SIMWM / "evaluator"))
    sys.path.insert(0, str(SIMWM))
    sys.path.append(str(SIMWM / "emulator"))
    os.chdir(SIMWM)


def _assert_copy():
    for name, m in list(sys.modules.items()):
        f = getattr(m, "__file__", None) or ""
        if f.startswith(str(WM)) and not f.startswith(str(HERE)):
            raise AssertionError(f"module {name} loaded from the repository: {f}")


# ------------------------------------------------------------------------------------------------ points and jobs
def design():
    return json.loads((OUT / "design.json").read_text())


def worlds():
    p = OUT / "worlds.json"
    return json.loads(p.read_text())["worlds"] if p.exists() else {}


def candidates():
    p = OUT / "candidates.json"
    return json.loads(p.read_text())["points"] if p.exists() else {}


def confirm_real(cfg, u):
    """Amendment 2: the two-seed mean of every kept key at a search candidate, from its target jobs; a new candidate is
    registered in out/v4/candidates.json (run it with run-confirm) and None returned until its jobs exist."""
    C_ = candidates()
    for pid, c_ in C_.items():
        if c_["config"] == cfg and np.linalg.norm(np.asarray(c_["u"]) - u) < 1e-6:
            recs = [run_path(k, pid, sd) for sd in c_["seeds"] for k in ("pat", "sc")]
            if not all(r.exists() for r in recs):
                return None
            ys = {}
            for r in recs:
                x = json.loads(r.read_text())
                if not x["ok"]:
                    continue
                for k, v in x["stats"].items():
                    ys.setdefault(k, []).append(v)
            return {k: (float(np.mean(v)) if len(v) == 2 and all(V1._fin(a) for a in v) else None) for k, v in ys.items()}
    pid = f"k{cfg}-{sum(1 for c_ in C_.values() if c_['config'] == cfg)}"
    seeds = np.random.default_rng(200 + len(C_)).choice(SPENT, 2, replace=False)
    C_[pid] = {"config": cfg, "u": list(map(float, u)), "values": to_values(u), "seeds": [int(x) for x in seeds]}
    (OUT / "candidates.json").write_text(json.dumps({"rule": "docstring Amendment 2", "points": C_}, indent=1) + "\n")
    return None


def run_confirm(hours=1.9):
    check_hashes()
    todo = [(k, p, sd) for p, c_ in candidates().items() for sd in c_["seeds"] for k in ("pat", "sc")
            if not run_path(k, p, sd).exists()]
    print(f"{len(todo)} confirmation jobs to run", flush=True)
    run_jobs(todo, deadline=time.time() + hours * 3600)


def point_info(point):
    """(configuration, values or None). Centre points are z<cfg>; design d###, validation v###; step-6 worlds w<cfg>-k."""
    if point.startswith("z"):
        return point[1:], None
    if point.startswith("w"):
        w = worlds()[point]
        return w["config"], w["values"]
    if point.startswith("k"):
        w = candidates()[point]
        return w["config"], w["values"]
    p = design()["points"][point]
    return p["config"], p["values"]


def _env(point, seed, kind):
    cfg, st = point_info(point)
    trace_n = os.environ.get("EMU4_TRACE_N")
    ov = ([f"N_LEARNERS={trace_n}"] if trace_n and kind != "eva" else []) + [V2.R5, VBC] + \
         ([V2.H] if kind in ("pat", "full") else []) + ([f"{k}={v!r}" for k, v in st.items()] if st else [])
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"emu5-{kind}-{point}-s{seed}"
    os.environ["SEED"] = str(seed)
    return cfg, st


def _world(cfg, st, n_expected):
    """Import the copy's world (OVERRIDE applied at import), check theta took, install the configuration's switches."""
    _use_copy()
    import world as W
    import ensemble_switches as CS
    assert Path(W.__file__).resolve().is_relative_to(SIMWM) and Path(CS.__file__).resolve().is_relative_to(SIMWM)
    if n_expected and not os.environ.get("EMU4_TRACE_N"):
        assert W.N_LEARNERS == n_expected, W.N_LEARNERS
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    sw_consts = {c for s in CS.SWITCHES.values() for c in s["set"]}
    assert not sw_consts & set(st or {}), "a varied constant is a switch constant"
    assert list(CS.SWITCHES) == SW, "switch list changed"
    defaults = {c: getattr(W, c) for c in sw_consts}
    for name, b in zip(SW, bits(cfg)):
        if b:
            CS.install(name, W)
    for name, b in zip(SW, bits(cfg)):
        for c, v in CS.SWITCHES[name]["set"].items():
            assert getattr(W, c) == (type(defaults[c])(v) if b else defaults[c]), f"{name}: {c} wrong for {cfg}"
    return W


def job_pat(point, seed):
    cfg, st = _env(point, seed, "pat")
    W = _world(cfg, st, N)
    import patterns as P
    assert Path(P.__file__).resolve().is_relative_to(SIMWM)
    cap, f, f5, fg = {}, P.v8f_stats, P.v5b_patterns, P.g1_reported

    def g(w, post_maths, *a, **kw):  # Amendment 1: a copy of the run's world just after v8f_stats (stream included)
        r = f(w, post_maths, *a, **kw)
        cap["w"], cap["post"] = W.branch(w), post_maths
        return r

    def g5(lg, w, pre, post):
        cap["pre"] = pre
        return f5(lg, w, pre, post)

    def gg(goals_y2, post):
        cap["goals_y2"] = goals_y2
        return fg(goals_y2, post)
    P.v8f_stats, P.v5b_patterns, P.g1_reported = g, g5, gg
    try:
        out = V2.narrow(P, W, seed)
    finally:
        P.v8f_stats, P.v5b_patterns, P.g1_reported = f, f5, fg
    out["LB_ratio_k"] = lb_after(P, W, cap)
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "config": cfg, "stats": out}


def lb_after(P, W, cap):
    """Amendment 1: patterns.main's calls after v8f_stats, in its order, on the copy taken there, up to lb_known; every
    result but lb_known's is discarded. They are what moves the run's stream before lb_known reads it."""
    w, pre, post = cap["w"], cap["pre"], cap["post"]
    P.p5_p6_rich(w)
    lg = W.logs(w)
    for fn in (P.p1_cold_nodes, P.p5_item_repeat, P.p7_memory, P.p11_between_within):
        fn(lg)
    for fn in (P.p10_chunks, P.t1_transitions, P.c4_misconceptions, P.d1_item_difficulty):
        fn(lg, w)
    P.z3_assistance(lg, post)
    P.v5b_patterns(lg, w, pre, post)
    P.g1_reported(cap["goals_y2"], post)
    P.m4_help_network(w)
    P.m4_nominations(w)
    P.tk_teacher(w)
    P.ph_parents(w, pre, post)
    P.v5d_end(w, post, lg)
    P.la_formats(w)
    P.lb_year(w)
    return float(P.lb_known(w)["LB_ratio_k"])


def job_full(point, seed):
    cfg, st = _env(point, seed, "full")
    W = _world(cfg, st, N)
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = SIMWM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "config": cfg, "stats": {k: stats.get(k) for k in PAT_KEYS5}}


def job_sc(point, seed):
    cfg, st = _env(point, seed, "sc")
    _world(cfg, st, N)
    import explore_selfconcept as X
    assert Path(X.__file__).resolve().is_relative_to(SIMWM)
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = SIMWM / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    out = {}
    for k, path in V2.SC_PATHS.items():
        x = d
        for p in path:
            x = x[p]
        if isinstance(x, dict):
            x = x[k]
        out[k] = float(x) if x is not None else None
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "config": cfg, "stats": out}


def job_eva(point, seed):
    """The pilot's evaluator job (five designs and no_quitting at N 400) in world (s, theta): C2 and theta through
    OVERRIDE at import, the switches through clean_switches, each evaluator world's own settings on top (they win)."""
    cfg, st = _env(point, seed, "eva")
    W = _world(cfg, st, None)
    import compile as C
    import evaluate as E
    import workarounds as WA
    for m in (C, E, WA):
        assert Path(m.__file__).resolve().is_relative_to(SIMWM), m.__file__
    E.R58_DESIGN_FIX = True  # Vbc's evaluator form (h1_memory DF; row 102's grid kept it at every point)
    levers = C.load_levers()
    n_eva = int(os.environ.get("EMU4_TRACE_N") or N_EVA)
    defaults = {}

    def install(world_name, n, levers_, product_safe=False, seed_=None):
        ws = levers_["worlds"][world_name]
        assert not ws.get("coupling_switch") and not ws.get("switch") and not product_safe, world_name
        for k, v in (ws.get("set") or {}).items():
            defaults.setdefault(k, getattr(W, k))
            setattr(W, k, type(getattr(W, k))(v))
            assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
        assert int(n) == N_EVA
        W.N_LEARNERS = n_eva
        WA.install_hints_switch(W)
        return W

    E.install = install
    out = {}
    for design_, world_name in V1.RUNS_NEEDED:
        plan_ = C.compile_design(C.load_spec(SIMWM / "evaluator" / "designs" / f"{design_}.yaml"), levers)
        r = (E.run_facts if plan_["engine"] == "facts" else E.run_component)(plan_, world_name, seed, levers)
        out[f"{design_}|{world_name}"] = V1._summarise(r)
        for k, v in defaults.items():
            setattr(W, k, v)
        defaults.clear()
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "config": cfg, "stats": V1._eval_vector(out)}


def run_path(kind, point, seed):
    return RUNS / kind / f"{point}-seed{seed}.json"


def job(kind, point, seed):
    seed = int(seed)
    assert seed in SPENT, seed
    t0 = time.time()
    try:
        rec = {"pat": job_pat, "sc": job_sc, "full": job_full, "eva": job_eva}[kind](point, seed)
        rec["ok"] = True
    except Exception as e:
        rec = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
    rec.update({"kind": kind, "point": point, "seed": seed, "seconds": round(time.time() - t0, 1)})
    if os.environ.get("EMU4_TRACE_N"):
        print(json.dumps({k: rec.get(k) for k in ("ok", "error", "seconds")}))
        return rec
    p = run_path(kind, point, seed)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=float))
    tmp.replace(p)
    return rec


def run_jobs(todo, workers=WORKERS, deadline=None):
    live = []
    logs = RUNS / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers and (deadline is None or time.time() < deadline):
            check_hashes()
            k, pt, s = todo.pop(0)
            log = open(logs / f"{k}-{pt}-seed{s}.log", "w")
            live.append((subprocess.Popen(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "job", k, pt, str(s)],
                                          cwd=V1.SCRATCH, stdout=log, stderr=subprocess.STDOUT), k, pt, s))
        if deadline is not None and time.time() >= deadline and not live:
            break
        time.sleep(2)
        for p, k, pt, s in list(live):
            if p.poll() is not None:
                live.remove((p, k, pt, s))
                ok = run_path(k, pt, s).exists() and json.loads(run_path(k, pt, s).read_text()).get("ok")
                print(f"{time.strftime('%H:%M:%S')} done {k} {pt} {s} rc={p.returncode} ok={ok} left={len(todo)}", flush=True)
                lf = logs / f"{k}-{pt}-seed{s}.log"
                if ok and lf.exists():
                    lf.unlink()
    check_hashes()


# ------------------------------------------------------------------------------------------------ check, trace, corners
CHECK_JOBS = [(k, f"z{c}", 0) for c in ("c000", "c111") for k in ("full", "pat", "sc")]


def check():
    """Full patterns.py vs the narrow entry point (bit) at c000 and c111, seed 0, three at once; timings."""
    check_hashes()
    run_jobs([j for j in CHECK_JOBS if not run_path(*j).exists()])
    rec = {"N": N, "configs": {}}
    for c in ("c000", "c111"):
        full, nar, sc = (json.loads(run_path(k, f"z{c}", 0).read_text()) for k in ("full", "pat", "sc"))
        r = {"seconds": {"full": full["seconds"], "narrow": nar["seconds"], "sc": sc["seconds"]},
             "ok": {"full": full["ok"], "narrow": nar["ok"], "sc": sc["ok"]}}
        if full["ok"] and nar["ok"]:
            same = [k for k in PAT_KEYS5 if full["stats"][k] == nar["stats"][k]]
            r.update({"bit_identical": len(same) == len(PAT_KEYS5), "identical": f"{len(same)}/{len(PAT_KEYS5)}",
                      "differ": {k: [full["stats"][k], nar["stats"][k]] for k in PAT_KEYS5 if k not in same}})
        else:
            r.update({"bit_identical": None, "errors": {k: x.get("error") for k, x in (("full", full), ("narrow", nar)) if not x["ok"]}})
        rec["configs"][c] = r
    rec["bit_identical"] = all(r["bit_identical"] for r in rec["configs"].values())
    (OUT / "check.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return rec["bit_identical"]


def trace():
    """Closure: every whole-model file the three job kinds open comes from the copy (N 200, nothing written)."""
    check_hashes()
    res = {}
    for kind in ("pat", "sc", "eva"):
        code = (f"import sys, os, json; sys.argv=['x']; os.environ['EMU4_TRACE_N']={'500' if kind == 'pat' else '200'!r}\n"
                f"opened=set()\n"
                f"sys.addaudithook(lambda ev, a: opened.add(os.path.abspath(a[0])) if ev == 'open' and isinstance(a[0], str) else None)\n"
                f"sys.path.insert(0, {str(HERE)!r}); import emulator_v5 as E4\n"
                f"r = E4.job({kind!r}, 'zc111', 0)\n"
                f"print('TRACE', json.dumps({{'ok': r['ok'], 'error': r.get('error'), "
                f"'repo': sorted(f for f in opened if f.startswith({str(WM)!r}) and not f.startswith({str(HERE)!r}))}}))")
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=V1.SCRATCH, env={**os.environ})
        line = [ln for ln in p.stdout.splitlines() if ln.startswith("TRACE ")]
        res[kind] = json.loads(line[-1][6:]) if line else {"ok": False, "error": p.stderr[-1500:]}
        print(kind, res[kind])
    (OUT / "trace.json").write_text(json.dumps(res, indent=1) + "\n")
    return all(r["ok"] and not r.get("repo") for r in res.values())


def corners():
    """Bug 17 checks: the generic map equals run 3's on 2,000 points; W.build in the copy at both corners, each input's
    two bounds (rest at C2) and 200 random points, N 100."""
    rng = np.random.default_rng(17)
    worst = 0.0
    ix3 = {n: i for i, n in enumerate(V3.NAMES)}
    for _ in range(2000):
        u = rng.random(DC)
        u3 = np.full(V3.D, .5)
        for i, n in enumerate(CONT):
            if n in ix3:
                u3[ix3[n]] = u[i]
        a, b = to_values(u), V3.to_values(u3)
        worst = max(worst, max(abs(a[n] - b[n]) / max(1.0, abs(b[n])) for n in CONT if n in ix3))
        assert feasible(a)
        back = to_values(to_u(a))  # the inverse map round-trips the values
        worst = max(worst, max(abs(back[n] - a[n]) / max(1.0, abs(a[n])) for n in CONT))
    du = default_u()
    tests = {"all0": np.zeros(DC), "all1": np.ones(DC)}
    for i, n in enumerate(CONT):
        for e in (0.0, 1.0):
            u = du.copy()
            u[i] = e
            tests[f"{n}@{int(e)}"] = u
    for j in range(200):
        tests[f"rand{j}"] = rng.random(DC)
    code = ("import os, sys\nsys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])\nos.environ['OVERRIDE'] = sys.argv[2]\n"
            "import world as W\nW.N_LEARNERS = 100\nW.build(0)\nprint('ok')\n")
    bad, live, names = {}, [], list(tests)
    while names or live:
        while names and len(live) < WORKERS:
            nm = names.pop()
            ov = ",".join([V2.R5, VBC] + [f"{k}={x!r}" for k, x in to_values(tests[nm]).items()])
            live.append((nm, subprocess.Popen(["nice", "-n", "10", sys.executable, "-c", code, str(SIMWM), ov],
                                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)))
        time.sleep(.2)
        for nm, p in list(live):
            if p.poll() is not None:
                live.remove((nm, p))
                o, e = p.communicate()
                if p.returncode or "ok" not in o:
                    bad[nm] = e[-300:]
    res = {"map_max_rel_diff_vs_run3": worst, "builds": len(tests), "failed": bad,
           "u_c2_default": du.tolist(), "c2_default_values": to_values(du)}
    (OUT / "corners.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("map_max_rel_diff_vs_run3", "builds")}), "failed:", len(bad))
    return worst <= 1e-12 and not bad


# ------------------------------------------------------------------------------------------------ design (sliced LHS)
def sliced_lhs(m, n_slices, d, rng, starts=200, swaps=6000):
    """Sliced Latin hypercube (Qian 2012): n = n_slices x m; each slice an LHS of m, the whole an LHS of n. Maximin by
    within-slice swaps of one coordinate, which keep both properties."""
    n = n_slices * m

    def one():
        X = np.empty((n, d))
        for k in range(d):
            fine = np.empty(n)
            for q in range(n_slices):
                coarse = rng.permutation(m)
                fine[q * m:(q + 1) * m] = coarse
            # within coarse cell j the n_slices points (one per slice) take the fine cells j*S..j*S+S-1 in random order
            out = np.empty(n)
            for j in range(m):
                idx = np.where(fine == j)[0]
                out[idx] = j * n_slices + rng.permutation(n_slices)
            X[:, k] = (out + rng.random(n)) / n
        return X
    best = max((one() for _ in range(starts)), key=V1._mindist)
    cur = V1._mindist(best)
    for _ in range(swaps):
        k, q = rng.integers(d), rng.integers(n_slices)
        a, b = q * m + rng.choice(m, 2, replace=False)
        X = best.copy()
        X[[a, b], k] = X[[b, a], k]
        md = V1._mindist(X)
        if md > cur:
            best, cur = X, md
    return best, float(cur)


def plan():
    chk = json.loads((OUT / "check.json").read_text())
    assert chk["bit_identical"], "narrow entry point not bit-identical: stop"
    s0 = chk["configs"]["c000"]["seconds"]
    c = s0["narrow"] + s0["sc"]
    t_full = max(r["seconds"]["full"] for r in chk["configs"].values())
    fixed = 2 * t_full + len(CONFIGS) * len(CENTRE_SEEDS) * c + len(CONFIGS) * M_VALID * 2 * c + len(CONFIGS) * K_WORLDS * 2 * EVA_EST
    n = min(N_MAX, int((BUDGET / SAFETY - fixed) / (1.25 * c)) // len(CONFIGS) * len(CONFIGS))
    if n < N_STOP:
        raise SystemExit(f"budget allows {n} design points (< {N_STOP}); stop")
    m = n // len(CONFIGS)
    rng = np.random.default_rng(DESIGN_SEED)
    Xd, md = sliced_lhs(m, len(CONFIGS), DC, rng)
    Xv, mv = sliced_lhs(M_VALID, len(CONFIGS), DC, rng, starts=100, swaps=2000)
    pts, cyc = {}, []
    for i, x in enumerate(Xd):
        cfg = CONFIGS[i // m]
        if not cyc:
            cyc = list(rng.permutation(SPENT))
        pts[f"d{i:03d}"] = {"config": cfg, "u": list(map(float, x)), "values": to_values(x), "seeds": [int(cyc.pop())]}
    n_rep = math.ceil(m / 4)
    for q, cfg in enumerate(CONFIGS):
        for i in rng.choice(m, n_rep, replace=False):
            p = pts[f"d{q * m + int(i):03d}"]
            p["seeds"].append(int(rng.choice([s for s in SPENT if s != p["seeds"][0]])))
    for i, x in enumerate(Xv):
        s = rng.choice(SPENT, 2, replace=False)
        pts[f"v{i:03d}"] = {"config": CONFIGS[i // M_VALID], "u": list(map(float, x)), "values": to_values(x),
                            "seeds": [int(s[0]), int(s[1])]}
    assert all(feasible(p["values"]) for p in pts.values())
    runs = sum(len(p["seeds"]) for p in pts.values()) + len(CONFIGS) * len(CENTRE_SEEDS)
    planned = SAFETY * (2 * t_full + runs * c + len(CONFIGS) * K_WORLDS * 2 * EVA_EST)
    rec = {"n_design": n, "per_config": m, "per_input": n / D, "cut": n < N_MAX, "replicated_per_config": n_rep,
           "n_valid": len(Xv), "seconds_per_run": c, "t_full": t_full, "target_runs": runs,
           "planned_hours_at_3_workers": planned / WORKERS / 3600, "budget_hours": BUDGET / WORKERS / 3600,
           "min_dist_design": md, "min_dist_valid": mv, "design_seed": DESIGN_SEED, "inputs": NAMES, "points": pts}
    (OUT / "design.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"design {n} ({m} per configuration, {n / D:.1f} per input{', CUT from 296' if n < N_MAX else ''}; "
          f"{n_rep} replicated per configuration), validation {len(Xv)} x 2; {c:.0f} s per run; "
          f"planned {rec['planned_hours_at_3_workers']:.1f} h at {WORKERS} workers")


def all_jobs():
    P = design()["points"]
    order = list(P)
    np.random.default_rng(1).shuffle(order)
    jobs = [(k, f"z{c}", s) for s in CENTRE_SEEDS for c in CONFIGS for k in ("pat", "sc")]
    jobs += [(k, p, s) for p in order for s in P[p]["seeds"] for k in ("pat", "sc")]
    return jobs


def run(hours=1.9):
    check_hashes()
    todo = [j for j in all_jobs() if not run_path(*j).exists()]
    print(f"{len(todo)} jobs to run", flush=True)
    run_jobs(todo, deadline=time.time() + hours * 3600)
    left = [j for j in all_jobs() if not run_path(*j).exists()]
    print(f"stopped with {len(left)} jobs left", flush=True)


# ------------------------------------------------------------------------------------------------ the GP (stochastic kriging)
class GPS(V1.GP):
    """Universal kriging (linear mean in all 29 coordinates, ARD squared-exponential, the switches coded 0/1, which for
    a two-level factor is the exchangeable categorical kernel) fitted on POINT MEANS with nugget n2 / m_i, times the exact
    likelihood of the within-point deviations (SS_within ~ n2 chi^2 with sum(m_i - 1) df). Analytic gradient."""

    def __init__(self, X, Ys, starts=4, seed=0):
        from scipy.optimize import minimize
        self.X = np.asarray(X, float)
        Ys = [np.asarray(y, float) for y in Ys]
        self.m = np.array([len(y) for y in Ys], float)
        means = np.array([float(y.mean()) for y in Ys])
        self.ym, self.ys = float(np.mean(means)), float(np.std(means)) or 1.0
        self.y = (means - self.ym) / self.ys
        self.ssw = float(sum(((y - y.mean()) ** 2).sum() for y in Ys)) / self.ys ** 2
        self.dfw = float((self.m - 1).sum())
        # mean basis: 1 and every coordinate that varies (a key fitted only where computed has a constant switch column)
        self.hcols = [j for j in range(self.X.shape[1]) if np.ptp(self.X[:, j]) > 0]
        self.H = np.hstack([np.ones((len(self.X), 1)), self.X[:, self.hcols]])
        self.Dd = (self.X[:, None, :] - self.X[None, :, :]) ** 2
        rng = np.random.default_rng(seed)
        d = self.X.shape[1]
        bounds = [(math.log(0.05), math.log(50.0))] * d + [(math.log(1e-3), math.log(20.0)), (math.log(1e-6), math.log(5.0))]
        best = None
        for s in range(starts):
            th0 = np.r_[np.log(rng.uniform(0.3, 2.0, d)) if s else np.zeros(d), np.log(0.5), np.log(0.1)]
            r = minimize(self._fg, th0, jac=True, method="L-BFGS-B", bounds=bounds)
            if best is None or r.fun < best.fun:
                best = r
        self.theta, self.nll = best.x, float(best.fun)
        self._cache()

    def _parts(self, th):
        d = self.X.shape[1]
        ell, s2, n2 = np.exp(th[:d]), math.exp(th[d]), math.exp(th[d + 1])
        K = self._k(self.X, self.X, ell, s2) + np.diag(n2 / self.m + 1e-8)
        return ell, s2, n2, K

    def predict(self, Xs, var=False, chunk=20000):
        """emulator.GP.predict with this model's mean basis."""
        from scipy.linalg import cho_solve
        mus, vs = [], []
        for i in range(0, len(Xs), chunk):
            Z = np.asarray(Xs[i:i + chunk], float)
            ks = self._k(Z, self.X, self.ell, self.s2)
            Hs = np.hstack([np.ones((len(Z), 1)), Z[:, self.hcols]])
            mus.append(Hs @ self.b + ks @ self.alpha)
            if var:
                Kik = cho_solve(self.c, ks.T)
                R = Hs.T - self.KiH.T @ ks.T
                v = self.s2 - np.einsum("ij,ji->i", ks, Kik) + np.einsum("ji,ji->i", R, cho_solve(self.ca, R))
                vs.append(np.maximum(v, 1e-12))
        mu = np.concatenate(mus) * self.ys + self.ym
        return (mu, np.concatenate(vs) * self.ys ** 2) if var else mu

    def _fg(self, th):
        from scipy.linalg import cho_factor, cho_solve
        d = self.X.shape[1]
        ell, s2, n2 = np.exp(th[:d]), math.exp(th[d]), math.exp(th[d + 1])
        E = np.exp(-0.5 * (self.Dd / ell ** 2).sum(2))
        K = s2 * E + np.diag(n2 / self.m + 1e-8)
        try:
            c = cho_factor(K, lower=True)
            Ki = cho_solve(c, np.eye(len(K)))
            KiH = Ki @ self.H
            ca = cho_factor(self.H.T @ KiH, lower=True)
        except np.linalg.LinAlgError:
            return 1e10, np.zeros_like(th)
        P = Ki - KiH @ cho_solve(ca, KiH.T)
        a = P @ self.y
        f = float(0.5 * self.y @ a + np.log(np.diag(c[0])).sum() + np.log(np.diag(ca[0])).sum())
        f += 0.5 * self.ssw / n2 + 0.5 * self.dfw * math.log(n2)
        W = P - np.outer(a, a)
        WG = W * (s2 * E)
        g = np.empty_like(th)
        g[:d] = 0.5 * np.einsum("ij,ijk->k", WG, self.Dd) / ell ** 2
        g[d] = 0.5 * WG.sum()
        g[d + 1] = 0.5 * n2 * float(np.sum(np.diag(W) / self.m)) - 0.5 * self.ssw / n2 + 0.5 * self.dfw
        return f, g


def grad_check(gp, eps=1e-5):
    th = gp.theta.copy()
    _, g = gp._fg(th)
    num = np.array([(gp._fg(th + eps * e)[0] - gp._fg(th - eps * e)[0]) / (2 * eps) for e in np.eye(len(th))])
    return float(np.max(np.abs(num - g)) / max(1e-9, np.max(np.abs(num))))


def with_switches(f, fixed=None):
    """f over the unit cube of all 29 coordinates, the switch coordinates rounded to 0/1 (Bernoulli(.5) inputs for
    Sobol); fixed = {switch index: level} holds a switch at the level that computes the key."""
    def g(U):
        U = np.array(U, float)
        U[:, DC:] = (U[:, DC:] > .5).astype(float)
        for j, lv in (fixed or {}).items():
            U[:, DC + j] = lv
        return f(U)
    return g


def sobol_full(f, top_floor=.01, max_pairs=8, boot=100, N_=8192):  # Amendment 4: .01 (run 4: .02)
    s = V1.sobol(f, D, N=N_, boot=boot)
    gap = np.array(s["T"]) - np.array(s["S"])
    cand = [int(i) for i in np.argsort(-gap) if gap[i] > top_floor][:max_pairs]
    s2 = V1.sobol(f, D, N=N_, boot=0, pair_inputs=sorted(cand))["S2"] if len(cand) > 1 else {}
    return s, gap, {(int(a), int(b)): v for (a, b), v in ((tuple(k.split(",")), v) for k, v in s2.items())}


# ------------------------------------------------------------------------------------------------ history matching
def implaus(mu, var, z, sig, hw, disc=DISC):
    return np.abs(mu - z) / np.sqrt(var + sig ** 2 + (hw / 2) ** 2 + (disc * hw) ** 2)


def implaus_b(mu, var, sig, band, disc=DISC):
    """Two-sided band: run 4's I. One-sided band (an infinite edge): distance beyond the finite edge over
    sqrt(var + sig^2 + LB_DISC^2), no band-SD term (the edge is the source's floor; its uncertainty is the
    correction-rule spread, LB_DISC, at every disc reading)."""
    lo, hi = band
    if math.isinf(lo) or math.isinf(hi):
        d = np.maximum(lo - mu, 0.0) if math.isinf(hi) else np.maximum(mu - hi, 0.0)
        return d / np.sqrt(var + sig ** 2 + LB_DISC ** 2)
    return implaus(mu, var, (lo + hi) / 2, sig, (hi - lo) / 2, disc)


def hm_config(models, keys_c, cfg, band, sig, U, disc=DISC, search=True, x_check=None, confirm=None):
    """One configuration: I_k on the sample U (26 coordinates) with the switches at cfg; NROY share; own shares. If
    nothing is kept: an L-BFGS-B search on max_k I_k from the 20 best samples gives up to 3 CANDIDATES (emulated max
    I <= 3), which survive only if confirmed by simulation (Amendment 2): confirm(cfg, u) returns {key: two-seed mean}
    or None (not yet run)."""
    from scipy.optimize import minimize
    sb = bits(cfg)
    X = np.hstack([U, np.tile(sb, (len(U), 1))])
    I = {}
    for k in keys_c:
        lo, hi = band[k]
        mu, var = models[k].predict(X, var=True)
        I[k] = implaus_b(mu, var, sig[k], band[k], disc)
    M = np.vstack([I[k] for k in keys_c])
    mx = M.max(0)
    srt = np.sort(M, 0)
    res = {"keys_read": list(keys_c), "nroy_share": float((mx <= CUT).mean()),
           "second_max_share": float((srt[-2] <= CUT).mean()) if len(keys_c) > 1 else float((mx <= CUT).mean()),
           "own_share": {k: float((I[k] <= CUT).mean()) for k in keys_c}, "min_max_I_sample": float(mx.min())}

    def maxI(u, ks=keys_c):
        x = np.r_[np.clip(u, 0, 1), sb][None]
        out = []
        for k in ks:
            lo, hi = band[k]
            m_, v_ = models[k].predict(x, var=True)
            out.append(float(implaus_b(m_, v_, sig[k], band[k], disc)[0]))
        return max(out)
    best_u, best = U[int(np.argmin(mx))], float(mx.min())
    res["candidates"] = []
    status = "kept in the sample" if res["nroy_share"] > 0 else "none kept in the sample"
    if search and res["nroy_share"] == 0:
        cands = []
        for i in np.argsort(mx)[:20]:
            r = minimize(maxI, U[i], method="L-BFGS-B", bounds=[(0, 1)] * DC, options={"maxiter": 200})
            if r.fun < best:
                best, best_u = float(r.fun), np.clip(r.x, 0, 1)
            if r.fun <= CUT and all(np.linalg.norm(np.clip(r.x, 0, 1) - c_[0]) > .1 for c_ in cands):
                cands.append((np.clip(r.x, 0, 1), float(r.fun)))
        cands = sorted(cands, key=lambda t: t[1])[:3]
        res["search_min_max_I"] = best
        conf = []
        for u_, f_ in cands:
            obs = confirm(cfg, u_) if confirm else None
            c_ = {"u": list(map(float, u_)), "emulated_max_I": f_, "confirmed": None}
            if obs is not None:
                Ic = {}
                for k in keys_c:
                    lo, hi = band[k]
                    if V1._fin(obs.get(k)):
                        Ic[k] = float(implaus_b(np.array([obs[k]]), 0.0, sig[k] / math.sqrt(2), band[k], disc)[0])
                    else:
                        Ic[k] = float("inf")
                c_.update({"observed_I": Ic, "observed_max_I": max(Ic.values()), "confirmed": bool(max(Ic.values()) <= CUT)})
            conf.append(c_)
        res["candidates"] = conf
        if any(c_["confirmed"] for c_ in conf):
            status = "kept by a confirmed candidate"
            best_u = np.asarray(min((c_ for c_ in conf if c_["confirmed"]), key=lambda c_: c_["observed_max_I"])["u"])
        elif any(c_["confirmed"] is None for c_ in conf):
            status = "PENDING CONFIRMATION"
        else:
            status = "no candidate confirmed" if conf else "no candidate"
    res["status"] = status
    res["survives"] = {"kept in the sample": True, "kept by a confirmed candidate": True,
                       "PENDING CONFIRMATION": None}.get(status, False)
    res["best_u"] = list(map(float, best_u))
    res["best_max_I"] = best
    res["unreachable_alone"] = [k for k in keys_c if res["own_share"][k] <= .001]
    xb = np.r_[best_u, sb][None]
    above = []
    for k in keys_c:
        lo, hi = band[k]
        m_, v_ = models[k].predict(xb, var=True)
        ik = float(implaus_b(m_, v_, sig[k], band[k], disc)[0])
        if ik > CUT:
            above.append([k, ik])
    res["above_cut_at_best_point"] = sorted(above, key=lambda t: -t[1])
    if x_check is not None:
        res["x_check_max_I"] = maxI(np.asarray(x_check, float))
    res["_mx"] = mx
    return res


# ------------------------------------------------------------------------------------------------ step 6 classifier
COMPARISONS = ["E1", "E2", "E3", "E6", "E7", "E8", "E9", "E10"]
LEVELS = ["E4", "E5", "E11", "E12", "E13"]


SIGN_K_NEXT = 3.0  # row 37 / bug 22: the clear-sign threshold pre-registered for the next ensemble run (discriminate_v1.py)


def per_config_sign(vals, k=2.0):
    """vals: (K worlds, seeds) array. Mean of all, SE = SD / sqrt(n); clear sign when |mean| >= k SE. Run 4 used
    k = 2 (the default, unchanged); the next run uses SIGN_K_NEXT (row 37: k = 2 calls a null "depends on the world"
    13% of the time over 8 configurations, k = 3 brings it under 5%; out/discriminate-v1/classifier.json)."""
    v = np.asarray(vals, float).ravel()
    v = v[np.isfinite(v)]
    if len(v) < 2:
        return {"n": len(v), "mean": None, "se": None, "sign": None}
    mu, se = float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
    sign = (1 if mu > 0 else -1) if abs(mu) >= k * se and se >= 0 else 0
    w = np.asarray(vals, float)
    wm = np.nanmean(w, 1) if w.ndim == 2 else w
    within = None
    if w.ndim == 2 and w.shape[1] >= 2:
        wse = np.nanstd(w, 1, ddof=1) / math.sqrt(w.shape[1])
        clear = [int(np.sign(m)) for m, s in zip(wm, wse) if np.isfinite(m) and abs(m) > 2 * s]
        within = bool(1 in clear and -1 in clear)
    return {"n": len(v), "mean": mu, "se": se, "sign": sign, "world_means": [float(x) for x in wm],
            "depends_on_theta_within": within}


def sign_probability(per_cfg, weights=None):
    """PLAYBOOK 12.5 (graded, reported beside the verdict): the probability of each sign over the weighted ensemble,
    sum_c w_c Phi(mean_c / se_c) for +, and its complement. Equal weights when none are given."""
    from math import erf
    cs = [c for c, v in per_cfg.items() if v and v.get("mean") is not None]
    if not cs:
        return None
    w = np.array([1.0 if weights is None else weights.get(c, 0.0) for c in cs])
    w = w / w.sum()
    pp = [0.5 * (1 + erf(per_cfg[c]["mean"] / max(per_cfg[c]["se"], 1e-12) / math.sqrt(2))) for c in cs]
    p_pos = float(np.dot(w, pp))
    return {"p_positive": p_pos, "p_negative": 1 - p_pos}


def classify(per_cfg, surviving):
    """per_cfg: {cfg: per_config_sign(...)}; surviving: the configurations not ruled out."""
    s = [c for c in surviving if per_cfg.get(c) and per_cfg[c]["sign"] is not None]
    if len(s) < 2:
        return {"verdict": "NOT TESTABLE", "surviving": s}
    signs = {c: per_cfg[c]["sign"] for c in s}
    pos, neg = [c for c in s if signs[c] == 1], [c for c in s if signs[c] == -1]
    if pos and not neg and len(pos) == len(s):
        return {"verdict": "ROBUST (+)", "signs": signs}
    if neg and not pos and len(neg) == len(s):
        return {"verdict": "ROBUST (-)", "signs": signs}
    if pos and neg:
        named = []
        for j, name in enumerate(SW):
            lp = {int(c[1 + j]) for c in pos}
            ln = {int(c[1 + j]) for c in neg}
            if len(lp) == 1 and len(ln) == 1 and lp != ln:
                named.append(name)
        sw = ", ".join(named) if named else "several (interaction)"
        return {"verdict": f"DEPENDS ON THE WORLD (switch: {sw})", "switches": named, "signs": signs}
    return {"verdict": "UNSETTLED", "signs": signs}


# ------------------------------------------------------------------------------------------------ floor
SHIFT, INTER = 3.0, 1.2          # Amendment 1 (before any floor or simulator run)
PLANTED_SUP = 1 + .8 + 1 + .6 + .8 * 2 / 3 + .4 + .2   # sup of V1.planted over the cube (x1 x6 at 1, x2 at .5)
Z_MARGIN = 5.0


def _planted_fns():
    def f1(X):
        X = np.asarray(X, float)
        u, s = X[:, :DC], X[:, DC:]
        return V1.planted(u) + 10 + SHIFT * s[:, 0] + INTER * s[:, 0] * (2 * u[:, 2] - 1)

    def f2(X):
        return V1.planted(np.asarray(X, float)[:, :DC]) + 10

    def f3(X):
        X = np.asarray(X, float)
        return np.where(X[:, DC + 2] == 1, np.nan, f1(X))
    return {"f1": f1, "f2": f2, "f3": f3}


def _design_arrays():
    P = design()["points"]
    dk = sorted(k for k in P if k[0] == "d")
    vk = sorted(k for k in P if k[0] == "v")
    Xd = np.array([P[k]["u"] + bits(P[k]["config"]).tolist() for k in dk])
    md = [len(P[k]["seeds"]) for k in dk]
    Xv = np.array([P[k]["u"] + bits(P[k]["config"]).tolist() for k in vk])
    return Xd, md, Xv


def floor_one(noise_frac, seed=7, full=True):
    Xd, md, Xv = _design_arrays()
    Vt = V1.planted_truth()[3]
    sdp = math.sqrt(Vt)
    sd = noise_frac * sdp
    rng = np.random.default_rng(seed)
    F = _planted_fns()
    models, ok_rows, valid = {}, {}, {}
    for k, f in F.items():
        t = f(Xd)
        keep = np.isfinite(t)
        Ys = [t[i] + rng.normal(0, sd, md[i]) for i in range(len(t)) if keep[i]]
        models[k] = GPS(Xd[keep], Ys)
        tv = f(Xv)
        kv = np.isfinite(tv)
        yv = tv[kv] + (rng.normal(0, sd, kv.sum()) + rng.normal(0, sd, kv.sum())) / 2
        mu = models[k].predict(Xv[kv])
        valid[k] = float(np.sqrt(np.mean((mu - yv) ** 2)))
        ok_rows[k] = int(keep.sum())
    gerr = grad_check(models["f1"])
    res = {"noise_frac": noise_frac, "noise_sd": sd, "sd_planted": sdp, "valid_rmse": valid, "fitted_points": ok_rows,
           "grad_rel_err": gerr, "fitted_nugget_sd": math.sqrt(models["f1"].nugget_var),
           "length_scales_f1": dict(zip(NAMES, map(float, models["f1"].ell)))}
    # FL1-FL3: indices on f1 against the truth (Monte Carlo on the planted function, the same estimator)
    st, gap_t, pairs_t = sobol_full(with_switches(F["f1"]), boot=0, N_=1 << 15)
    se, gap_e, pairs_e = sobol_full(with_switches(models["f1"].predict), boot=50)
    St, Tt, Se, Te = (np.array(x) for x in (st["S"], st["T"], se["S"], se["T"]))
    res.update({"S_true": St.tolist(), "T_true": Tt.tolist(), "S_hat": Se.tolist(), "T_hat": Te.tolist(),
                "max_abs_err_S": float(np.max(np.abs(Se - St))), "max_abs_err_T": float(np.max(np.abs(Te - Tt))),
                "pairs_hat": {f"{NAMES[a]}x{NAMES[b]}": v for (a, b), v in sorted(pairs_e.items(), key=lambda kv: -kv[1])},
                "pairs_true": {f"{NAMES[a]}x{NAMES[b]}": v for (a, b), v in sorted(pairs_t.items(), key=lambda kv: -kv[1])}})
    want = {(1, 6), (2, DC)}
    top2 = sorted(pairs_e, key=lambda p: -pairs_e[p])[:2]
    res["FL1"] = res["max_abs_err_S"] <= .05 and res["max_abs_err_T"] <= .05
    res["FL2"] = bool(set(top2) == want and all(p in pairs_t and abs(pairs_e[p] - pairs_t[p]) <= .05 for p in want))
    inert = list(range(7, DC)) + [DC + 1, DC + 2]
    res["max_inert_T"] = float(np.max(Te[inert]))
    Ur = np.random.default_rng(3).random((20000, D))
    Ur[:, DC:] = (Ur[:, DC:] > .5)
    a1, a0 = Ur.copy(), Ur.copy()
    a1[:, DC + 2], a0[:, DC + 2] = 1, 0
    null_c = float(np.mean(models["f2"].predict(a1) - models["f2"].predict(a0)))
    res["null_centre_s3_on_f2"] = null_c
    res["FL3"] = bool(res["max_inert_T"] <= .02 and abs(null_c) <= .1 * sdp)
    # FL4: history matching per configuration
    sb = .1 * sdp
    hw = 2 * sb
    den = math.sqrt(sd ** 2 + sb ** 2 + (DISC * hw) ** 2)
    z1 = 10 + PLANTED_SUP + Z_MARGIN * den
    Us = np.random.default_rng(13).random((200000, DC))
    Xs = np.hstack([Us, np.tile(bits("c100"), (len(Us), 1))])
    i_star = int(np.argmin(np.abs(F["f1"](Xs) - z1)))
    xstar = Xs[i_star]
    z = {"f1": z1, "f2": float(F["f2"](xstar[None])[0]), "f3": float(F["f3"](xstar[None])[0])}
    band = {k: [z[k] - hw, z[k] + hw] for k in z}
    sig = {k: sd for k in z}
    U = np.random.default_rng(11).random((100000, DC))
    per = {}
    for cfg in CONFIGS:
        keys_c = ["f1", "f2"] + (["f3"] if bits(cfg)[2] == 0 else [])
        crng = np.random.default_rng(29 + CONFIGS.index(cfg))

        def confirm(c_, u_, keys_c=keys_c):
            x_ = np.r_[u_, bits(c_)][None]
            return {k: float(F[k](x_)[0] + (crng.normal(0, sd) + crng.normal(0, sd)) / 2) for k in keys_c}
        h = hm_config(models, keys_c, cfg, band, sig, U, search=full, confirm=confirm,
                      x_check=xstar[:DC] if cfg == "c100" else None)
        X = np.hstack([U, np.tile(bits(cfg), (len(U), 1))])
        It = np.vstack([implaus(F[k](X), 0.0, z[k], sd, hw) for k in keys_c]).max(0)
        truth_keep = It <= CUT
        h.update({"truth_nroy": float(truth_keep.mean()), "false_exclusion": float(((h["_mx"] > CUT) & truth_keep).mean())})
        h.pop("_mx")
        per[cfg] = h
    wrong = [c for c in CONFIGS if bits(c)[0] == 0]
    right = [c for c in CONFIGS if bits(c)[0] == 1]
    res["hm"] = {"z": z, "x_star_u": xstar[:DC].tolist(), "x_star_f1_true": float(F["f1"](xstar[None])[0]), "per_config": per}
    res["FL4"] = bool(all(not per[c]["survives"] for c in wrong)
                      and all(per[c]["survives"] and per[c]["false_exclusion"] <= .01
                              and per[c]["nroy_share"] >= .5 * per[c]["truth_nroy"] for c in right)
                      and per["c100"]["x_check_max_I"] <= CUT
                      and all("f3" not in per[c]["keys_read"] for c in CONFIGS if bits(c)[2] == 1)
                      and all("f1" in per[c]["unreachable_alone"] and "f2" not in per[c]["unreachable_alone"] for c in wrong))
    res["FL5"] = bool(1 / 1.5 <= res["fitted_nugget_sd"] / sd <= 1.5)
    res["FL6"] = gerr <= 1e-3
    res["FL7"], res["classifier"] = classifier_floor()
    if full:  # the per-configuration alternative, deciding nothing
        alt = {}
        for k in ("f1",):
            t = F[k](Xd)
            pv, yv_all = np.full(len(Xv), np.nan), F[k](Xv)
            for cfg in CONFIGS:
                sel = np.all(Xd[:, DC:] == bits(cfg), 1)
                try:  # Amendment 2: 22 points in 28 dimensions can fail to factor; this reading decides nothing
                    g = GPS(Xd[sel, :DC], [t[i] + rng.normal(0, sd, md[i]) for i in np.where(sel)[0]], starts=2)
                except np.linalg.LinAlgError:
                    continue
                sv = np.all(Xv[:, DC:] == bits(cfg), 1)
                pv[sv] = g.predict(Xv[sv, :DC])
            alt[k] = {"valid_rmse_vs_truth": float(np.sqrt(np.nanmean((pv - yv_all) ** 2))),
                      "joint_valid_rmse_vs_truth": float(np.sqrt(np.mean((models[k].predict(Xv) - yv_all) ** 2)))}
        res["per_config_alternative"] = alt
    res["pass"] = bool(res["FL1"] and res["FL2"] and res["FL3"] and res["FL4"] and res["FL5"] and res["FL6"] and res["FL7"])
    return res


def classifier_floor(reps=200):
    """FL7: planted comparisons over 8 configurations x 4 worlds x 2 seeds, noise .3 of the effect."""
    rng = np.random.default_rng(23)

    def draw(effect):
        return {c: per_config_sign(effect(c) + rng.normal(0, .1, (K_WORLDS, 1)) + rng.normal(0, .3, (K_WORLDS, 2)), k=SIGN_K_NEXT)
                for c in CONFIGS}
    a = classify(draw(lambda c: 1.0 if bits(c)[1] else -1.0), CONFIGS)
    b = classify(draw(lambda c: 1.0), CONFIGS)
    n0 = draw(lambda c: 0.0)
    c0 = classify(n0, CONFIGS)
    allv = np.concatenate([[n0[c]["mean"]] for c in CONFIGS])
    centre = float(np.mean(allv))
    se0 = float(np.std(allv, ddof=1) / math.sqrt(len(allv)))
    false_dep = np.mean([classify(draw(lambda c: 0.0), CONFIGS)["verdict"].startswith("DEPENDS") for _ in range(reps)])
    false_rob = np.mean([classify(draw(lambda c: 0.0), CONFIGS)["verdict"].startswith("ROBUST") for _ in range(reps)])
    ok = (a["verdict"] == f"DEPENDS ON THE WORLD (switch: {SW[1]})" and b["verdict"] == "ROBUST (+)"
          and not c0["verdict"].startswith("ROBUST") and abs(centre) <= 2 * se0)
    return bool(ok), {"follows_s2": a["verdict"], "positive": b["verdict"], "null": c0["verdict"], "null_centre": centre,
                      "null_se": se0, "null_false_depends_rate": float(false_dep), "null_false_robust_rate": float(false_rob)}


def floor():
    lv = [floor_one(0.3)]
    res = {"rule": "docstring DETECTION FLOOR (Amendment 1); pass decided at noise .3", "levels": lv}
    try:
        lv.append(floor_one(0.6, full=False))
    except Exception as e:  # decides nothing
        lv.append({"noise_frac": .6, "error": repr(e)})
    res["pass"] = lv[0]["pass"]
    (OUT / "floor.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for x in lv:
        if "error" in x:
            print(x)
            continue
        print({k: x.get(k) for k in ("noise_frac", "FL1", "FL2", "FL3", "FL4", "FL5", "FL6", "FL7", "max_abs_err_S",
                                     "max_abs_err_T", "max_inert_T", "null_centre_s3_on_f2", "fitted_nugget_sd", "noise_sd",
                                     "grad_rel_err", "valid_rmse")})
        print(" pairs", list(x["pairs_hat"].items())[:3], "true", list(x["pairs_true"].items())[:3])
        print(" hm", {c: (h["survives"], h["status"], round(h["nroy_share"], 4), round(h["truth_nroy"], 4), h["unreachable_alone"],
                          [(round(c_["emulated_max_I"], 2), round(c_.get("observed_max_I", -1), 2)) for c_ in h["candidates"]])
                      for c, h in x["hm"]["per_config"].items()})
        print(" classifier", x["classifier"], x.get("per_config_alternative"))
    print("FLOOR PASS" if res["pass"] else "FLOOR FAIL: NOT READ")
    return res["pass"]



# ------------------------------------------------------------------------------------------------ collect and fit
def keys():
    return [k for k, r in cfg_json()["rows"].items() if r.get("config") == "C2"] + list(EXTRA)


def extra_band(k):
    sys.path.insert(0, str(WM))
    import targets as T
    sys.path.remove(str(WM))
    return list(T.bands()[k])


def collect():
    P = design()["points"]
    rows, fails, missing = {}, {}, []
    J = all_jobs()
    for k, pt, s in J:
        p = run_path(k, pt, s)
        if not p.exists():
            missing.append(f"{k}/{pt}/{s}")
            continue
        r = json.loads(p.read_text())
        if not r["ok"]:
            fails[f"{k}/{pt}/{s}"] = r["error"]
            continue
        cfg = pt[1:] if pt[0] == "z" else P[pt]["config"]
        row = rows.setdefault(f"{pt}|{s}", {"point": pt, "seed": s, "config": cfg,
                                            "u": P[pt]["u"] if pt in P else default_u().tolist(), "y": {}, "seconds": {}})
        row["y"].update(r["stats"])
        row["seconds"][k] = r["seconds"]
    rec = {"jobs": len(J), "done": len(J) - len(missing) - len(fails), "failed": fails, "missing": missing,
           "rows": list(rows.values())}
    (OUT / "runs.json").write_text(json.dumps(rec, default=float) + "\n")
    print(f"collected {rec['done']}/{rec['jobs']} ({len(fails)} failed, {len(missing)} missing)")
    return rec


def computed_in(rows, ks):
    """Step 3: a key is read in a configuration only if finite on every centre seed and on >= 95% of its design runs."""
    out = {}
    for k in ks:
        out[k] = {}
        for c in CONFIGS:
            cen = [r["y"].get(k) for r in rows if r["point"] == f"z{c}"]
            des = [r["y"].get(k) for r in rows if r["config"] == c and r["point"][0] == "d"]
            fin_c = len(cen) == len(CENTRE_SEEDS) and all(V1._fin(v) for v in cen)
            share = float(np.mean([V1._fin(v) for v in des])) if des else 0.0
            out[k][c] = {"computed": bool(fin_c and share >= .95), "centre_finite": fin_c, "design_finite_share": share}
    return out


def fit_all():
    rows = json.loads((OUT / "runs.json").read_text())["rows"]
    rc = cfg_json()["rows"]
    ks = keys()
    comp = computed_in(rows, ks)
    (OUT / "computed-in.json").write_text(json.dumps(
        {"rule": json.loads(TSC.read_text())["rule"], "keys": comp,
         "not_computed": {k: [c for c in CONFIGS if not comp[k][c]["computed"]] for k in ks
                          if not all(comp[k][c]["computed"] for c in CONFIGS)}}, indent=1) + "\n")
    models, rep = {}, {}
    for k in ks:
        cfgs = [c for c in CONFIGS if comp[k][c]["computed"]]
        if not cfgs:
            rep[k] = {"computed_in": [], "dropped": "computed in no configuration"}
            continue
        sds = {}
        for c in cfgs:
            cv = [r["y"][k] for r in rows if r["point"] == f"z{c}"]
            sds[c] = float(np.std(cv, ddof=1))
        sig = float(math.sqrt(np.mean([v ** 2 for v in sds.values()])))
        pts = {}
        for r in rows:
            if r["point"][0] == "d" and r["config"] in cfgs and V1._fin(r["y"].get(k)):
                pts.setdefault(r["point"], (r["u"] + bits(r["config"]).tolist(), []))[1].append(r["y"][k])
        X = np.array([u for u, _ in pts.values()])
        Ys = [np.array(y) for _, y in pts.values()]
        vm = {}
        for r in rows:
            if r["point"][0] == "v" and r["config"] in cfgs and V1._fin(r["y"].get(k)):
                vm.setdefault(r["point"], (r["u"] + bits(r["config"]).tolist(), r["config"], []))[2].append(r["y"][k])
        vm = {p: (u, c, float(np.mean(v))) for p, (u, c, v) in vm.items() if len(v) == 2}
        Xv = np.array([u for u, _, _ in vm.values()])
        yv = np.array([y for _, _, y in vm.values()])
        cv_ = [c for _, c, _ in vm.values()]
        t0 = time.time()
        gp = GPS(X, Ys)
        mu, var = gp.predict(Xv, var=True)
        pv = var + gp.nugget_var / 2
        rmse = float(np.sqrt(np.mean((mu - yv) ** 2)))
        r2 = float(1 - np.sum((mu - yv) ** 2) / np.sum((yv - yv.mean()) ** 2))
        allv = np.concatenate(Ys)
        net = math.sqrt(max(0.0, float(np.var(allv, ddof=1)) - sig ** 2))
        if k not in EXTRA and rc[k].get("readout_key", k) != k:  # this run reads the plain key only
            raise SystemExit(f"{k}: its band is read on {rc[k]['readout_key']}, which this run does not record")
        lo, hi = extra_band(k) if k in EXTRA else rc[k]["band_last_registration"]
        o = {"computed_in": cfgs, "sigma_seed": sig, "sigma_seed_by_config": sds, "n_points": len(X),
             "n_obs": int(sum(len(y) for y in Ys)), "n_replicated_points": int(sum(len(y) > 1 for y in Ys)),
             "n_valid_points": len(yv), "spread_net_of_noise": net, "nontrivial": net > sig, "valid_rmse": rmse,
             "rmse_over_sigma_seed": rmse / sig, "rmse_over_net_spread": rmse / net if net > 0 else None, "valid_r2": r2,
             "coverage95": float(np.mean(np.abs(mu - yv) <= 1.96 * np.sqrt(pv))),
             "nugget_sd_over_sigma_seed": float(math.sqrt(gp.nugget_var) / sig),
             "linear_rmse": float(np.sqrt(np.mean((V1.linear_baseline(X, np.array([y.mean() for y in Ys]), Xv) - yv) ** 2))),
             "valid_rmse_by_config": {c: float(np.sqrt(np.mean([(m_ - y_) ** 2 for m_, y_, cc in zip(mu, yv, cv_) if cc == c])))
                                      for c in cfgs if c in cv_},
             "length_scales": dict(zip(NAMES, map(float, gp.ell))),
             "switch_rho": {s_: float(math.exp(-1 / (2 * gp.ell[DC + j] ** 2))) for j, s_ in enumerate(SW)},
             "band": [lo, hi], "band_registry": extra_band(k) if k in EXTRA else rc[k]["band_registry"], "fit_seconds": round(time.time() - t0, 1)}
        o["emulated"] = bool(r2 >= .5 and o["nontrivial"] and rmse <= max(sig, .2 * net))
        o["emulated_absolute_bar"] = bool(rmse < sig and r2 >= .5 and o["nontrivial"])
        models[k], rep[k] = gp, o
        print(f"{k:30s} rmse/sig {rmse / sig:5.2f} r2 {r2:5.2f} net/sig {net / sig:5.2f} nug/sig {o['nugget_sd_over_sigma_seed']:4.2f} "
              f"cov {o['coverage95']:.2f} in {len(cfgs)} cfgs {'EMULATED' if o['emulated'] else ''}", flush=True)
    return models, rep


def models_path():
    return RUNS / "models.pkl"


# ------------------------------------------------------------------------------------------------ step 5: match
def match():
    fl = json.loads((OUT / "floor.json").read_text())
    if not fl["pass"]:
        raise SystemExit("FLOOR FAIL: NOT READ")
    rec = collect()
    sig_runs = (rec["done"], len(rec["failed"]))
    if models_path().exists() and pickle.loads(models_path().read_bytes()).get("runs") == sig_runs:
        M_ = pickle.loads(models_path().read_bytes())
        models, rep = M_["models"], M_["rep"]
        print("reusing the fitted models (runs unchanged)")
    else:
        models, rep = fit_all()
        models_path().write_bytes(pickle.dumps({"models": models, "rep": rep, "runs": sig_runs}))
    ks = [k for k in rep if "dropped" not in rep[k]]
    band = {k: rep[k]["band"] for k in ks}
    sig = {k: rep[k]["sigma_seed"] for k in ks}
    U = np.random.default_rng(11).random((100000, DC))
    u0 = default_u()
    per, mx_store = {}, {}
    for disc in (DISC,) + DISC_READINGS:
        for c in CONFIGS:
            kc = [k for k in ks if c in rep[k]["computed_in"]]
            h = hm_config(models, kc, c, band, sig, U, disc=disc, search=(disc == DISC), x_check=u0,
                          confirm=confirm_real)
            if disc == DISC:
                mx_store[c] = h.pop("_mx")
                for lab_, uu in (("c2_theta", u0), ("r102", r102_u())):
                    I0 = {}
                    for k in kc:
                        m_, v_ = models[k].predict(np.r_[uu, bits(c)][None], var=True)
                        I0[k] = float(implaus_b(m_, v_, sig[k], band[k])[0])
                    h[f"I_at_{lab_}"] = I0
                    h[f"{lab_}_kept"] = bool(max(I0.values()) <= CUT)
                h["verdict_vbc_point"] = f"VBC POINT {'KEPT' if h['c2_theta_kept'] else 'RULED OUT'} IN {c}"
                h["verdict_r102_point"] = f"G9_R102 POINT {'KEPT' if h['r102_kept'] else 'RULED OUT'} IN {c}"
                h["verdict"] = (f"SURVIVES (share {h['nroy_share']:.3g}; {h['status']})" if h["survives"] else
                                "PENDING CONFIRMATION" if h["survives"] is None else
                                "RULED OUT ON THESE TARGETS (by: " + ", ".join(h["unreachable_alone"] or
                                                                             [a for a, _ in h["above_cut_at_best_point"]]) + ")")
                per[c] = h
            else:
                h.pop("_mx")
                per[c].setdefault("disc_readings", {})[str(disc)] = {"nroy_share": h["nroy_share"], "survives_sample": h["nroy_share"] > 0}
    out_all = [k for k in ks if all(per[c]["own_share"].get(k, 1) <= .001 for c in rep[k]["computed_in"])]
    base_reach = {k for k in ks if per["c000"]["own_share"].get(k, 0) > .001}
    for c in CONFIGS:
        per[c]["in_reach_in_c000_not_here"] = sorted(k for k in base_reach if per[c]["own_share"].get(k, 1) <= .001)
    res = {"label": "PROCESS CHECK ON SPENT TARGETS, NOT EVIDENCE", "cut": CUT, "sigma_disc": f"{DISC} x half-width",
           "per_config": per, "out_of_reach_everywhere": out_all,
           "verdict_out_of_reach": "OUT OF REACH IN EVERY CONFIGURATION: " + (", ".join(out_all) or "none"),
           "surviving": [c for c in CONFIGS if per[c]["survives"]]}
    res["pending"] = [c for c in CONFIGS if per[c]["survives"] is None]
    (OUT / "match.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    if res["pending"]:
        print(f"PENDING CONFIRMATION in {res['pending']}: run `run-confirm`, then `match` again")
    else:
        worlds_pick(per, mx_store, U)
    for c in CONFIGS:
        print(c, per[c]["verdict"], "|", per[c]["verdict_vbc_point"], "|", per[c]["verdict_r102_point"], "| lost vs c000:", per[c]["in_reach_in_c000_not_here"])
    print(res["verdict_out_of_reach"])


def worlds_pick(per, mx, U):
    """Step 6 worlds: K per configuration, farthest-point among its kept sample points (rng 5); a ruled-out
    configuration takes its K least implausible points (process only)."""
    rng = np.random.default_rng(5)
    W_ = {}
    for c in CONFIGS:
        keep = np.where(mx[c] <= CUT)[0]
        if len(keep) >= 1:
            pool = U[keep]
            idx = [int(rng.integers(len(pool)))]
            while len(idx) < min(K_WORLDS, len(pool)):
                d = np.min(np.linalg.norm(pool[:, None, :] - pool[idx][None], axis=2), 1)
                idx.append(int(np.argmax(d)))
            us = [pool[i] for i in idx]
            label = "survivor"
        elif per[c]["survives"]:
            us = [np.asarray(c_["u"]) for c_ in per[c]["candidates"] if c_["confirmed"]]
            label = "survivor (confirmed search candidate)"
        else:
            us, label = [U[i] for i in np.argsort(mx[c])[:K_WORLDS]], "ruled out, process only"
        for j, u in enumerate(us):
            W_[f"w{c}-{j}"] = {"config": c, "u": list(map(float, u)), "values": to_values(u), "label": label,
                               "seeds": [int(s) for s in np.random.default_rng(100 + j + 10 * CONFIGS.index(c)).choice(SPENT, 2, replace=False)]}
    (OUT / "worlds.json").write_text(json.dumps({"rule": "docstring step 6", "worlds": W_}, indent=1) + "\n")
    print(f"{len(W_)} step-6 worlds")


def eva_jobs():
    return [("eva", w, s) for w, x in worlds().items() for s in x["seeds"]]


def run_eval(hours=1.9):
    check_hashes()
    todo = [j for j in eva_jobs() if not run_path(*j).exists()]
    print(f"{len(todo)} evaluator jobs to run", flush=True)
    run_jobs(todo, deadline=time.time() + hours * 3600)


# ------------------------------------------------------------------------------------------------ report
def report():
    fl = json.loads((OUT / "floor.json").read_text())
    if not fl["pass"]:
        raise SystemExit("FLOOR FAIL: NOT READ")
    M = pickle.loads(models_path().read_bytes())
    models, rep = M["models"], M["rep"]
    mt = json.loads((OUT / "match.json").read_text())
    runs = json.loads((OUT / "runs.json").read_text())
    groups = {"switches": list(range(DC, D)), "fitted_18": [CONT.index(n) for n, *_ in FITTED],
              "judgement_8": [CONT.index(n) for n in JUDGEMENT_KEPT],
              "g9_dials": [CONT.index(n) for n, *_ in G9DIALS]}
    for k, o in rep.items():
        if not o.get("emulated"):
            continue
        fixed = {}
        for j in range(NS):  # a switch whose one level does not compute k is held at the level that does
            lv = {int(c[1 + j]) for c in o["computed_in"]}
            if len(lv) == 1:
                fixed[j] = lv.pop()
        if len(o["computed_in"]) != 2 ** (NS - len(fixed)):
            o["sobol"] = "not computed: the configurations computing this key are not a product set"
            continue
        f = with_switches(models[k].predict, fixed)
        s, gap, s2 = sobol_full(f)
        S, T = dict(zip(NAMES, s["S"])), dict(zip(NAMES, s["T"]))
        o["sobol"] = {"S": S, "T": T, "T_minus_S": dict(zip(NAMES, gap.tolist())), "V": s["V"],
                      "S_ci": dict(zip(NAMES, s["S_ci"])), "T_ci": dict(zip(NAMES, s["T_ci"])),
                      "interaction_share": float(1 - sum(s["S"])), "held_switches": {SW[j]: lv for j, lv in fixed.items()},
                      "pairs": {f"{NAMES[a]}x{NAMES[b]}": v for (a, b), v in sorted(s2.items(), key=lambda kv: -kv[1])},
                      "groups": V3_group_sobol(f, groups)}
        o["top3"] = sorted(T, key=lambda n: -T[n])[:3]
    # step 6
    W_ = worlds()
    ev = {}
    for w, x in W_.items():
        for sd in x["seeds"]:
            p = run_path("eva", w, sd)
            if p.exists():
                r = json.loads(p.read_text())
                if r["ok"]:
                    ev.setdefault(w, {})[sd] = r
    surviving = mt["surviving"]
    step6 = {"label": "PROCESS CHECK ON SPENT TARGETS, NOT EVIDENCE", "comparisons": {}, "levels": {}}
    for e in COMPARISONS + LEVELS:
        pc = {}
        for c in CONFIGS:
            ws = [w for w in W_ if W_[w]["config"] == c]
            vals = np.array([[ev.get(w, {}).get(sd, {}).get("stats", {}).get(e, np.nan) for sd in W_[w]["seeds"]] for w in ws], float)
            pc[c] = per_config_sign(vals, k=SIGN_K_NEXT) if len(ws) else {"sign": None}
            pc[c]["label"] = W_[ws[0]]["label"] if ws else None
        if e in COMPARISONS:
            cl = classify(pc, surviving)
            step6["comparisons"][e] = {"definition": V1.EVAL_KEYS[e], "per_config": pc, **cl}
        else:
            step6["levels"][e] = {"definition": V1.EVAL_KEYS[e], "per_config": pc}
    eva_secs = [r["seconds"] for w in ev.values() for r in w.values()]
    secs = {c: {"pat": float(np.median([r["seconds"]["pat"] for r in runs["rows"] if r["config"] == c and "pat" in r["seconds"]])),
                "sc": float(np.median([r["seconds"]["sc"] for r in runs["rows"] if r["config"] == c and "sc" in r["seconds"]])),
                "eva": float(np.median([r["seconds"] for w, x in ev.items() for r in x.values() if W_[w]["config"] == c]))
                if any(W_[w]["config"] == c for w in ev) else None,
                "target_runs": sum(1 for r in runs["rows"] if r["config"] == c)} for c in CONFIGS}
    hashes_ok = True
    try:
        check_hashes()
    except SystemExit:
        hashes_ok = False
    chk = json.loads((OUT / "check.json").read_text())
    ks = [k for k in rep if "dropped" not in rep[k]]
    em0 = [k for k in ks if rep[k]["emulated"] and "c000" in rep[k]["computed_in"]]
    n_eva = len(eva_jobs())
    done_eva = sum(len(x) for x in ev.values())
    verdict = {"floor": "FLOOR PASS" if fl["pass"] else "FLOOR FAIL: NOT READ", "narrow_bit_identical": chk["bit_identical"],
               "jobs_completed_share": (runs["done"] + done_eva) / (runs["jobs"] + n_eva), "hashes_unchanged": hashes_ok,
               "keys_kept": len(ks), "keys_emulated_c000": len(em0), "emulated_share": len(em0) / max(1, len(ks)),
               "keys_emulated_absolute_bar": sum(rep[k].get("emulated_absolute_bar", False) for k in ks)}
    fails = [n for n, okk in (("floor", fl["pass"]), ("narrow", chk["bit_identical"]), ("jobs", verdict["jobs_completed_share"] >= .95),
                              ("hashes", hashes_ok), ("emulated", verdict["emulated_share"] >= .5)) if not okk]
    verdict["pipeline"] = "PIPELINE WORKS" if not fails else "PIPELINE DOES NOT WORK: " + ", ".join(fails)
    full = {"label": "PROCESS CHECK ON SPENT TARGETS, NOT EVIDENCE", "design": "emulator_v5.py docstring",
            "freeze": json.loads((OUT / "freeze.json").read_text()), "check": chk,
            "plan": {k: v for k, v in design().items() if k != "points"}, "verdict": verdict,
            "runs": {k: runs[k] for k in ("jobs", "done", "failed", "missing")}, "eval_jobs": {"jobs": n_eva, "done": done_eva},
            "seconds_by_config": secs, "eva_seconds_median": float(np.median(eva_secs)) if eva_secs else None,
            "keys": rep, "match": {k: v for k, v in mt.items() if k != "per_config"}, "step6": step6,
            "inputs": NAMES, "dropped_inputs": DROPPED, "default_u": default_u().tolist()}
    (OUT / "emulator.json").write_text(json.dumps(full, indent=1, default=float) + "\n")
    print(json.dumps(verdict, indent=1))
    for e, x in step6["comparisons"].items():
        print(e, x["verdict"], {c: (pc_["sign"], None if pc_.get("mean") is None else round(pc_["mean"], 4)) for c, pc_ in x["per_config"].items()})


def V3_group_sobol(f, groups, N_=8192, seed=3):
    rng = np.random.default_rng(seed)
    A, B = rng.random((N_, D)), rng.random((N_, D))
    fA, fB = f(A), f(B)
    m = np.mean(np.r_[fA, fB])
    fA, fB = fA - m, fB - m
    V = np.var(np.r_[fA, fB])
    out = {}
    for g, cols in groups.items():
        Mx = A.copy()
        Mx[:, cols] = B[:, cols]
        fM = f(Mx) - m
        out[g] = {"S": float(np.mean(fB * (fM - fA)) / V), "T": float(0.5 * np.mean((fA - fM) ** 2) / V)}
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    OUT.mkdir(parents=True, exist_ok=True)
    {"freeze": freeze, "plan": plan, "trace": lambda: sys.exit(0 if trace() else 1),
     "check": lambda: sys.exit(0 if check() else 1), "corners": lambda: sys.exit(0 if corners() else 1),
     "floor": lambda: sys.exit(0 if floor() else 1), "run": lambda: run(float(os.environ.get("EMU4_HOURS", "1.9"))),
     "run-eval": lambda: run_eval(float(os.environ.get("EMU4_HOURS", "1.9"))),
     "run-confirm": lambda: run_confirm(float(os.environ.get("EMU4_HOURS", "1.9"))),
     "job": lambda: job(sys.argv[2], sys.argv[3], sys.argv[4]),
     **{k: (lambda k=k: globals()[k.replace("-", "_")]()) for k in ("match", "report", "collect")}}[cmd]()
