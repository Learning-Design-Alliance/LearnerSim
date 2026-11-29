"""
Pilot parameter emulator, run 2 (14 Nov 2026): the pilot's pipeline (emulator.py) with its process bugs fixed, so the
conflict map can say something about holes in the model. Maintainer's request after the pilot. Still a process test on
spent targets; it changes no constant, target or pinned file and decides nothing about the model. Written and
committed before any simulator run of this script (the centre bit-check and timing runs below included).

WHAT CHANGES FROM THE PILOT (README bug numbers)
 6 Configuration. Each tuned target is read in the configuration it was last fitted and checked in. Evidence
   (out/v2/target-config.json carries it per row): the v8g c2 registration (a working note not in this repository, score_v8g_c2.py,
   reviews/2026-11-04-v8g-c2-registration.md) scored every V8F calibration row and the self-concept rows on candidate
   R5 = V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30 with patterns.py under
   HARNESS_1101, HARNESS_1101B, HARNESS_1104, and explore_selfconcept.py under R5 alone; out/v8g-c2-RESULT.json has all
   25 calibration rows in band. GOAL_SCALE (G1R_*, G2_share, H1_*, S1_harvesters) was re-fitted on that stack
   (traces/goal_refit.py: reference "r7psi0-ca0.30-bi0.40"). KC_HALF (P13_summer_loss) and V8E2_PHI (P2_self_concept)
   list v8f-r7 and v8g-c1 among their configurations, of which c2 is the successor. ONE configuration, C2, so covers:
     patterns statistics (23): the pilot's 23 tuned keys;
     self-concept statistics (10): DV1_r_maths_verbal, BF1_context, BF2_ratio (year1.observed); DC1_near,
       DC4_near_minus_far (year1.latent, the c2 readout); RE1, RE4_coef, RE4_r (reciprocal_latent); RE2
       (RE2_observed); P2-SC (year2.latent.DV1_r_maths_verbal).
   EXCLUDED, configuration not established: DC2_far, DC2_gap, DC3_far_ratio, DC3_near_ratio (fitted by V8E2_A in the
   v8e2/v8e4 registrations; c2 dropped them from its calibration, score_v8g_c2.DC_ROWS, so no registration checked them
   on this stack). Bands are targets.yaml's (the registry); where the c2 registration scored a row on a different band
   (DC1_near, DC4_near_minus_far restated; V8E_r_value_pre) both are recorded and the registry's is used.
   targets.yaml is not edited; the README proposes the field for the fix queue.
 4 Seeds. Every design and validation point runs on TWO different spent seeds, drawn per point (without replacement
   within the point) from 0-31 less 12, so seed noise is replicated at every input and the nugget is identified.
 9 Cost. A narrow entry point (`narrow` below, in this file, importing patterns.py and world.py from the frozen copy,
   neither edited) runs patterns.main's main trajectory and only the statistics the kept keys need, leaving out every
   branch-only experiment. It is used only if, on the centre run (C2, seed 0), every kept key equals the full
   patterns.py value to the bit; otherwise the run stops. Self-concept rows run explore_selfconcept.py from the copy.
   The evaluator designs are NOT run: they are design outputs, not targets, do not depend on the configuration, and
   the pilot holds them; the seconds go to the second seed.
 7/8/11 Rules. EMULATED needs (i) validation RMSE (against each validation point's two-seed mean) below sigma_seed,
   (ii) validation R^2 >= .5 and (iii) NONTRIVIAL: the SD of the design's two-seed point means above sigma_seed.
   T_i - S_i is reported for every input; pair indices are computed whenever max_i (T_i - S_i) > .05 (top 5 inputs by
   T - S). Sobol estimators centre f (pilot Amendment 3). The conflict map keeps the binding test (pilot 4b).
 5 Same 20 constants, same ranges and scales as the pilot (emulator.INPUTS, emulator.to_values).

FROZEN COPY. `freeze` copies the pilot's 18 files plus explore_selfconcept.py at the branch head with `git show`
into $EMU_SCRATCH/emulator-sim-v2/; out/v2/freeze.json records commit and SHA-256; every launch re-hashes and stops on
a change; jobs assert world, patterns and explore_selfconcept load from the copy. `trace` re-checks the closure.

HELD-OUT RULE. As the pilot: only tuned rows; jobs keep only the kept keys and delete the full outputs unread; spent
seeds only (0-31 less 12), asserted.

BUDGET RULE (fixed here; the numbers come from the centre bit-check run). 3 workers at nice 10, 6 hours: B = 64,800
worker-seconds. c = t_narrow + t_sc, the centre seed-0 timings. Fixed cost: centre replicates (seeds 0-7: 8c) and the
full patterns.py check run (t_full). Validation: 24 points x 2 seeds. Design: n = the largest multiple of 10, at most
200, with n x 2 x c + 48c + 8c + t_full <= B; if n < 160 (8 per input) the run stops and says so (cut points, never
seeds). Design: maximin LHS as the pilot, rng seed 20261114; validation an independent maximin LHS of 24.

OUTPUTS. 33 kept keys (23 patterns + 10 self-concept). A key not finite on every centre seed is dropped and listed.

EMULATOR. emulator.GP (universal kriging, ARD squared-exponential, nugget free, restricted likelihood) on all 2n
observations (replicate inputs). Reported: validation RMSE vs two-seed means, RMSE / sigma_seed, R^2, coverage of the
95% interval for a two-seed mean (latent variance + nugget / 2), nugget SD against sigma_seed (identification: the
fitted nugget should be near the seed noise), linear baseline.

DETECTION FLOOR (first). The pilot's planted function PLUS 10 (a mean far from zero, bug 5), on this run's design and
validation inputs with two independent noise draws per point. Rules at noise .3 sd(f): F1-F4 as the pilot amended
(indices within .05, pair (x1, x6) top and S_16 within .05, inert T <= .02, x* kept with false exclusion <= .01 and
at least half the truth's power), and F5 the fitted nugget SD within a factor 1.5 of the planted noise SD. Noise .6
reported, deciding nothing. If F1-F5 do not pass at .3, the run stops.

ANALYSES
(a) Sobol on each EMULATED key, as the pilot (N 8192, 200 bootstraps), centred; T - S for all inputs; pairs as above.
    Compared with the pilot per key (rank of the top inputs) and with the screen's ranking (Spearman, absolute effect
    sqrt(T Var) / sigma_seed as the pilot).
(b) History-matching PLUMBING, not a calibration: z_k band midpoint, sigma_band = half-width / 2, I_k = |mu - z| /
    sqrt(var_em + sigma_seed^2 + sigma_band^2), cutoff 3, 100,000 uniform points (rng 11); max and second-max;
    unreachable = I_k > 3 on >= 99.9% of the box; secondary reading without them.
(c) Conflict map, the pilot's Amendment 4 / 4b rules unchanged: PRIMARY = keys with I_k <= 3 at the default (u = .5);
    SECONDARY = the rest, which in this configuration is NOT labelled configuration mismatch but "out of reach at the
    default in its fitted configuration". Own shares, pairwise joint shares, CONFLICT when both own shares >= .01 and
    (joint < .001 or joint < .1 x product); drivers (5-95% ranges, overlap, pushes); unreachable keys: side missed,
    nearest point (best sample, then L-BFGS-B), pinned and BINDING inputs (centring raises I_k by >= .25), mean-only
    implausibility; groups of 3-4 primary keys with own share >= .01, joint < .0001, every sub-pair >= .001 (and every
    sub-triple for 4). A conflict is a pointer for where to look, not a diagnosis.
    The pilot's five unreachable keys are reported by name: reachable now or not.

AMENDMENT 1 (14 Nov, 07:57, after all 910 jobs, before any report output existed: the first `report` was stopped
with nothing printed or written). Fitting the GP on all 400 observations took minutes per key (about 4 hours for 33),
so it is replaced by the exact equivalent for two replicates per point: the GP on the 200 point means with nugget
n2 / 2, times the likelihood of the within-point differences (y1 - y2) / sqrt 2 ~ N(0, n2). Same model, same
hyperparameters, same predictions; the floor is re-run with it.

PIPELINE WORKS (pre-registered): floor F1-F5 pass; the narrow entry point is bit-identical on the centre; >= 95% of
jobs complete; the hashes never change; at least half the kept keys EMULATED (with the nontrivial clause).

    python3 emulator_v2.py freeze | trace | plan | floor | run | report
    python3 emulator_v2.py check          # centre seed 0: full patterns.py vs narrow (bit), timings -> out/v2/check.json
    python3 emulator_v2.py job <pat|sc|full> <point> <seed>

Raw job records in $EMU_SCRATCH/emulator-runs-v2. Reads no corpus and nothing unpublished.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emulator as V1  # noqa: E402  the pilot: GP, sobol, design helpers, inputs and ranges (one copy of each rule)

sys.path.remove(str(HERE))
WM, REPO, WMREL = V1.WM, V1.REPO, V1.WMREL
sys.path.insert(0, str(WM)); import targets_files; sys.path.pop(0)  # noqa: E402  (the registry's parts, read as one)
OUT = HERE / "out" / "v2"
SIM = Path(os.environ.get("EMU_SIM_V2", V1.SCRATCH / "emulator-sim-v2"))
RUNS = Path(os.environ.get("EMU_RUNS_V2", V1.SCRATCH / "emulator-runs-v2"))
SIMWM = SIM / WMREL
FILES = [f for f in V1.FILES if "/evaluator/" not in f] + [f"{WMREL}/explore_selfconcept.py"]
INPUTS, D, to_values, GP, sobol, _fin = V1.INPUTS, V1.D, V1.to_values, V1.GP, V1.sobol, V1._fin
NAMES = [n for n, _, _ in INPUTS]

R5 = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30"
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"
N_PAT = 500
SPENT = sorted(set(range(32)) - {12})
CENTRE_SEEDS = list(range(8))
N_VALID, N_MAX, N_MIN = 24, 200, 160
DESIGN_SEED = 20261114
BUDGET = 6 * 3600 * 3

PAT_KEYS = ["G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "P13_summer_loss", "P2_self_concept",
            "S1_harvesters", "V8E2_r_sc_pre", "V8E4_PF2_value_direct", "V8E5_effort_on_value_given_sc", "V8E6_VS6_within_ar",
            "V8E_C2_class_support", "V8E_ach_to_value", "V8E_r_P_value_within_a70", "V8E_r_effort_pre", "V8E_r_value_beta",
            "V8E_r_value_pre", "V8E_stab_value", "V8F_EY4_within_r", "V8F_TE1_r_effort_score", "V8F_TE3_effort_given_sc"]
SC_PATHS = {"DV1_r_maths_verbal": ("year1", "observed"), "BF1_context": ("year1", "observed"),
            "BF2_ratio": ("year1", "observed"), "DC1_near": ("year1", "latent"), "DC4_near_minus_far": ("year1", "latent"),
            "RE1": ("reciprocal_latent",), "RE4_coef": ("reciprocal_latent",), "RE4_r": ("reciprocal_latent",),
            "RE2": ("RE2_observed",), "P2-SC": ("year2", "latent", "DV1_r_maths_verbal")}
EXCLUDED_CONFIG = {k: "fitted by V8E2_A in the v8e2/v8e4 registrations; c2 dropped it from its calibration "
                      "(score_v8g_c2.DC_ROWS): no registration checked it on this stack"
                   for k in ("DC2_far", "DC2_gap", "DC3_far_ratio", "DC3_near_ratio")}
C2_BANDS = {"DC1_near": [-.06, .08], "DC4_near_minus_far": [-.05, .15], "V8E_r_value_pre": [.06, .32]}  # c2 RESULT


class GPRep(GP):
    """emulator.GP for points each observed on two seeds: exact likelihood factorised into the point means (nugget n2/2)
    and the within-point differences (N(0, n2)); predictions as GP's (latent; nugget_var is one observation's)."""

    def __init__(self, X, Y, starts=4, seed=0):
        Y = np.asarray(Y, float)  # (n, 2)
        self._d = (Y[:, 0] - Y[:, 1]) / math.sqrt(2)
        allv = Y.ravel()
        self._yall = (float(np.mean(allv)), float(np.std(allv)) or 1.0)
        super().__init__(X, Y.mean(1), starts=starts, seed=seed)

    def _parts(self, th):
        d = self.X.shape[1]
        ell, s2, n2 = np.exp(th[:d]), math.exp(th[d]), math.exp(th[d + 1])
        K = self._k(self.X, self.X, ell, s2) + (n2 / 2 + 1e-8) * np.eye(len(self.X))
        return ell, s2, n2, K

    def _nll(self, th):
        n2 = math.exp(th[self.X.shape[1] + 1])
        dz = self._d / self.ys
        return super()._nll(th) + 0.5 * float(dz @ dz) / n2 + 0.5 * len(dz) * math.log(n2)


def keys():
    return PAT_KEYS + list(SC_PATHS)


# ------------------------------------------------------------------------------------------------ config record
def target_config():
    import yaml
    reg = {e["key"]: e for e in targets_files.load(WM)["entries"]}
    res = json.loads((WM / "out" / "v8g-c2-RESULT.json").read_text())["calibration"]
    rows = {}
    for k, e in reg.items():
        if e.get("role") != "tuned":
            continue
        fit = [f["constant"] for f in e.get("fitted_by") or []]
        if k in EXCLUDED_CONFIG:
            rows[k] = {"config": None, "excluded": EXCLUDED_CONFIG[k], "fitted_by": fit}
            continue
        src = "patterns (narrow)" if k in PAT_KEYS else "explore_selfconcept"
        ev = []
        if k in res:
            ev.append(f"out/v8g-c2-RESULT.json calibration: scored on c2, mean {res[k]['mean']:.3f} in band {res[k]['band']} "
                      f"({res[k]['source']})")
        if "GOAL_SCALE" in fit:
            ev.append("GOAL_SCALE re-fitted on the c2 stack (traces/goal_refit.py, reference r7psi0-ca0.30-bi0.40)")
        if k in ("P13_summer_loss", "P2_self_concept"):
            ev.append(f"{'KC_HALF' if k == 'P13_summer_loss' else 'V8E2_PHI'}: constants.yaml configs base, v8f-r7, "
                      "v8g-c1 (c2 is c1 with b_I .40)")
        if "GAME_BASE" in fit:
            ev.append("GAME_BASE: constants.yaml configs base, v8f-r7, v8g-c1")
        rows[k] = {"config": "C2", "overrides": R5 + ("," + H if k in PAT_KEYS else ""), "source": src,
                   "readout": ".".join(SC_PATHS[k]) if k in SC_PATHS else "stats", "band_registry": e["band"],
                   "band_c2_registration": C2_BANDS.get(k, res.get(k, {}).get("band")), "fitted_by": fit, "evidence": ev}
    out = {"configs": {"C2": {"patterns": R5 + "," + H, "selfconcept": R5,
                              "evidence": ["a working note not in this repository (R5, H)", "score_v8g_c2.py", "out/v8g-c2-RESULT.json"]}},
           "rows": rows}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "target-config.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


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
    target_config()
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
    sys.path.insert(0, str(SIMWM))
    os.chdir(SIMWM)


def _assert_copy():
    for name, m in list(sys.modules.items()):
        f = getattr(m, "__file__", None) or ""
        if f.startswith(str(WM)) and not f.startswith(str(HERE)):
            raise AssertionError(f"module {name} loaded from the repository: {f}")


# ------------------------------------------------------------------------------------------------ design
def plan():
    chk = json.loads((OUT / "check.json").read_text())
    assert chk["bit_identical"], "narrow entry point not bit-identical: stop"
    c = chk["seconds"]["narrow"] + chk["seconds"]["sc"]
    fixed = 8 * c + chk["seconds"]["full"] + 2 * N_VALID * c
    n = min(N_MAX, int((BUDGET - fixed) / (2 * c)) // 10 * 10)
    if n < N_MIN:
        raise SystemExit(f"budget allows {n} design points (< {N_MIN}); stop")
    rng = np.random.default_rng(DESIGN_SEED)
    Xd, md = V1.maximin_lhs(n, D, rng)
    Xv, mv = V1.maximin_lhs(N_VALID, D, rng)
    pts = {}
    for tag, X in (("d", Xd), ("v", Xv)):
        for i, x in enumerate(X):
            s = rng.choice(SPENT, 2, replace=False)
            pts[f"{tag}{i:03d}"] = {"u": list(map(float, x)), "seeds": [int(s[0]), int(s[1])]}
    rec = {"n_design": n, "n_valid": N_VALID, "seconds_per_run": c, "planned_worker_seconds": fixed + 2 * n * c,
           "budget": BUDGET, "min_dist_design": md, "min_dist_valid": mv, "design_seed": DESIGN_SEED, "points": pts}
    (OUT / "design.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"design {n} x 2 seeds, validation {N_VALID} x 2; {c:.0f} s per run; planned {rec['planned_worker_seconds'] / 3 / 3600:.1f} h")


def points():
    return json.loads((OUT / "design.json").read_text())["points"]


def setting(point):
    return None if point == "centre" else to_values(points()[point]["u"])


def all_jobs():
    P = points()
    order = list(P)
    np.random.default_rng(1).shuffle(order)
    jobs = [(k, "centre", s) for s in CENTRE_SEEDS for k in ("pat", "sc")]
    jobs += [(k, p, s) for p in order for s in P[p]["seeds"] for k in ("pat", "sc")]
    return jobs


def run_path(kind, point, seed):
    return RUNS / kind / f"{point}-seed{seed}.json"


# ------------------------------------------------------------------------------------------------ the narrow entry point
def narrow(P, W, seed):
    """patterns.main's main trajectory (every call that acts on the run's own world, in order) and the statistics the
    kept keys need; every experiment that runs on a branch is left out (branch() deep-copies, so it cannot change the
    run). Checked bit-identical against patterns.main on the centre before use."""
    assert not (P.HARNESS_ST3 or P.HARNESS_OCCRT)  # HARNESS_P8REL (1 since D0030) runs on its own branch and stream, left out
    w = W.build(seed)
    r = {}
    start_full = W.test_score(W.branch(w), W.MATHS, form=7101, upto=7)
    v8 = {"cls": w.cls.copy(), "value_day0": w.value[:, W.MATHS].copy(), "P_day0": W.perceived_support(w).copy()}
    v8["b"], v8["vs6"], v8["vs6_beta"] = w.b.copy(), [], []
    for day in range(W.SCHOOL_DAYS):
        if day in P.VS6_DAYS:
            v8["vs6"].append(w.value[:, W.MATHS].copy())
            v8["vs6_beta"].append(w.beta[:, W.MATHS].copy())
        if day == 5:
            v8["P_week1"] = W.perceived_support(w).copy()
        if day == W.SUMMER_AT:
            v8.update(value_y1=w.value[:, W.MATHS].copy(), P_y1=W.perceived_support(w).copy())
            before = W.test_score(w, W.MATHS, form=1301, occ_cal=W.calendar(day - 1))  # the spring sitting (D0022)
            W.decay_to(w, W.calendar(day))
            after = W.test_score(w, W.MATHS, form=1301)
            r["P13_summer_loss"] = float((before.mean() - after.mean()) / before.std(ddof=1))
            pre_maths = W.test_score(w, W.MATHS)
            goals_y2 = W.goals(w, np.arange(W.N_LEARNERS), W.MATHS).copy()
            v8.update(quit_y1=w.quit_days[:, W.MATHS].copy(), prac_y1=w.prac_days[:, W.MATHS].copy(),
                      value_y2=w.value[:, W.MATHS].copy(), beta_y2=w.beta[:, W.MATHS].copy(),
                      P_y2=W.perceived_support(w).copy(),
                      effort_y2=W.effort(W.branch(w), np.arange(W.N_LEARNERS), W.MATHS),
                      level_y2=w.theta[:, W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + W.PER_DOMAIN].mean(1),
                      verbal_pre=W.test_score(W.branch(w), W.VERBAL))
        W.school_day(w)
    if P.HARNESS_STAMINA:  # on by default; acts on the run's world before the post tests, as in main
        P.stamina_stats(w)
    post_maths, post_verbal = W.test_score(w, W.MATHS), W.test_score(w, W.VERBAL)
    v8["value_end"] = w.value[:, W.MATHS].copy()
    r.update(P.v8e_stats(v8, pre_maths, post_maths, start_full))
    r.update(P.v8e2_stats(w, v8, W.logs(w), pre_maths, post_maths, seed))
    r.update(P.v8e4_stats(w, v8, pre_maths, post_maths, post_verbal, seed))
    r.update(P.v8e5_stats(w, v8, pre_maths, post_maths, seed))
    r.update(P.v8e6_stats(v8, pre_maths, seed))
    r.update(P.v8f_stats(w, post_maths, seed))
    r["P2_self_concept"] = P.corr(w.beta[:, W.MATHS], w.beta[:, W.VERBAL])
    lg = W.logs(w)
    r.update(P.v5b_patterns(lg, w, pre_maths, post_maths))
    r.update(P.g1_reported(goals_y2, post_maths))
    return {k: (float(r[k]) if k in r else None) for k in PAT_KEYS}


def _env(point, seed, kind):
    st = setting(point)
    ov = [f"N_LEARNERS={N_PAT}", R5] + ([H] if kind in ("pat", "full") else []) + \
         ([f"{k}={v!r}" for k, v in st.items()] if st else [])
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"emu2-{kind}-{point}-s{seed}"
    os.environ["SEED"] = str(seed)
    return st


def job_pat(point, seed):
    st = _env(point, seed, "pat")
    _use_copy()
    import world as W
    import patterns as P
    assert Path(W.__file__).resolve().is_relative_to(SIMWM) and Path(P.__file__).resolve().is_relative_to(SIMWM)
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    out = narrow(P, W, seed)
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": out}


def job_full(point, seed):
    _env(point, seed, "full")
    _use_copy()
    import world as W  # noqa: F401
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = SIMWM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": {k: stats.get(k) for k in PAT_KEYS}}


def job_sc(point, seed):
    st = _env(point, seed, "sc")
    _use_copy()
    import world as W
    for k, v in (st or {}).items():
        assert getattr(W, k) == v, f"{k} did not take"
    import explore_selfconcept as X
    assert Path(X.__file__).resolve().is_relative_to(SIMWM)
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = SIMWM / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    out = {}
    for k, path in SC_PATHS.items():
        x = d
        for p in path:
            x = x[p]
        if isinstance(x, dict):
            x = x[k]
        out[k] = float(x)
    _assert_copy()
    return {"override": os.environ["OVERRIDE"], "stats": out}


def job(kind, point, seed):
    seed = int(seed)
    assert seed in SPENT, seed
    t0 = time.time()
    try:
        rec = {"pat": job_pat, "sc": job_sc, "full": job_full}[kind](point, seed)
        rec["ok"] = True
    except Exception as e:
        rec = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-2000:]}
    rec.update({"kind": kind, "point": point, "seed": seed, "seconds": round(time.time() - t0, 1)})
    p = run_path(kind, point, seed)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=float))
    tmp.replace(p)


def _launch(k, pt, s, logs):
    log = open(logs / f"{k}-{pt}-seed{s}.log", "w")
    return subprocess.Popen(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "job", k, pt, str(s)],
                            cwd=V1.SCRATCH, stdout=log, stderr=subprocess.STDOUT)


def run_jobs(todo, workers=3):
    live = []
    logs = RUNS / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    while todo or live:
        while todo and len(live) < workers:
            check_hashes()
            k, pt, s = todo.pop(0)
            live.append((_launch(k, pt, s, logs), k, pt, s))
        time.sleep(2)
        for p, k, pt, s in list(live):
            if p.poll() is not None:
                live.remove((p, k, pt, s))
                ok = run_path(k, pt, s).exists() and json.loads(run_path(k, pt, s).read_text()).get("ok")
                print(f"done {k} {pt} {s} rc={p.returncode} ok={ok}", flush=True)
    check_hashes()


def check():
    """Centre, seed 0: full patterns.py, narrow, self-concept (3 workers at once); bit comparison and timings."""
    run_jobs([j for j in (("full", "centre", 0), ("pat", "centre", 0), ("sc", "centre", 0)) if not run_path(*j).exists()])
    full, nar, sc = (json.loads(run_path(k, "centre", 0).read_text()) for k in ("full", "pat", "sc"))
    assert full["ok"] and nar["ok"] and sc["ok"], (full.get("error"), nar.get("error"), sc.get("error"))
    same = [k for k in PAT_KEYS if full["stats"][k] == nar["stats"][k]]
    rec = {"bit_identical": len(same) == len(PAT_KEYS), "identical": f"{len(same)}/{len(PAT_KEYS)}",
           "differ": {k: [full["stats"][k], nar["stats"][k]] for k in PAT_KEYS if k not in same},
           "not_finite": [k for k in keys() if not _fin((nar["stats"] | sc["stats"]).get(k))],
           "seconds": {"full": full["seconds"], "narrow": nar["seconds"], "sc": sc["seconds"]}}
    (OUT / "check.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return rec["bit_identical"]


def run(workers=3):
    check_hashes()
    todo = [j for j in all_jobs() if not run_path(*j).exists()]
    print(f"{len(todo)} jobs to run", flush=True)
    run_jobs(todo, workers)


def trace():
    check_hashes()
    opened = set()
    sys.addaudithook(lambda ev, a: opened.add(os.path.abspath(a[0])) if ev == "open" and isinstance(a[0], str) else None)
    job_pat("centre", 0)
    job_sc("centre", 0)
    repo = sorted(f for f in opened if f.startswith(str(WM)) and not f.startswith(str(HERE)))
    res = {"repo_files_opened": repo,
           "copy_modules": sorted({(getattr(m, "__file__", "") or "").replace(str(SIM) + "/", "") for m in sys.modules.values()
                                   if (getattr(m, "__file__", "") or "").startswith(str(SIM))})}
    (OUT / "trace.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return not repo


# ------------------------------------------------------------------------------------------------ floor
def floor_one(noise_frac, seed=7):
    P = points()
    dk = sorted(k for k in P if k.startswith("d"))
    vk = sorted(k for k in P if k.startswith("v"))
    Xd = np.array([P[k]["u"] for k in dk])
    Xv = np.array([P[k]["u"] for k in vk])
    S0, T0, S16, Vt = V1.planted_truth()
    rng = np.random.default_rng(seed)
    sd = math.sqrt(Vt) * noise_frac
    f = lambda U: V1.planted(U) + 10.0
    Yd = f(Xd)[:, None] + rng.normal(0, sd, (len(Xd), 2))
    yv = f(Xv) + (rng.normal(0, sd, len(Xv)) + rng.normal(0, sd, len(Xv))) / 2
    gp = GPRep(Xd, Yd)
    rmse = float(np.sqrt(np.mean((gp.predict(Xv) - yv) ** 2)))
    S1 = sobol(gp.predict, D, boot=50)
    gap = np.array(S1["T"]) - np.array(S1["S"])
    top = sorted(int(i) for i in np.argsort(-gap)[:5])
    pairs = sobol(gp.predict, D, boot=0, pair_inputs=top)["S2"]
    best = max(pairs, key=pairs.get)
    Sh, Th = np.array(S1["S"]), np.array(S1["T"])
    xs = rng.random(D)
    z = float(f(xs[None])[0])
    sb = 0.1 * math.sqrt(Vt)
    U = rng.random((100000, D))
    truth_out = np.abs(f(U) - z) / sb > 3
    mu, var = gp.predict(U, var=True)
    em_out = np.abs(mu - z) / np.sqrt(var + sb ** 2) > 3
    ms, vs = gp.predict(xs[None], var=True)
    xs_out = bool(abs(ms[0] - z) / math.sqrt(vs[0] + sb ** 2) > 3)
    p16 = pairs.get("1,6", float("nan"))
    nug = math.sqrt(gp.nugget_var)
    res = {"noise_frac": noise_frac, "noise_sd": sd, "fitted_nugget_sd": nug, "valid_rmse": rmse,
           "S_true": S0.tolist(), "T_true": T0.tolist(), "S_hat": Sh.tolist(), "T_hat": Th.tolist(),
           "max_abs_err_S": float(np.max(np.abs(Sh - S0))), "max_abs_err_T": float(np.max(np.abs(Th - T0))),
           "S2": pairs, "best_pair": best, "S16_true": S16, "S16_hat": p16, "max_inert_T": float(np.max(Th[7:])),
           "hm": {"truth_ruled_out": float(truth_out.mean()), "emulator_ruled_out": float(em_out.mean()),
                  "false_exclusion": float((em_out & ~truth_out).mean()), "x_star_ruled_out": xs_out}}
    res["F1"] = res["max_abs_err_S"] <= .05 and res["max_abs_err_T"] <= .05
    res["F2"] = best == "1,6" and abs(p16 - S16) <= .05
    res["F3"] = res["max_inert_T"] <= .02
    res["F4"] = (not xs_out) and res["hm"]["false_exclusion"] <= .01 and res["hm"]["emulator_ruled_out"] >= .5 * res["hm"]["truth_ruled_out"]
    res["F5"] = 1 / 1.5 <= nug / sd <= 1.5
    res["pass"] = bool(res["F1"] and res["F2"] and res["F3"] and res["F4"] and res["F5"])
    return res


def floor():
    res = {"rule": "docstring DETECTION FLOOR; pass decided at noise .3", "levels": [floor_one(0.3), floor_one(0.6)]}
    res["pass"] = res["levels"][0]["pass"]
    (OUT / "floor.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for lv in res["levels"]:
        print({k: lv[k] for k in ("noise_frac", "F1", "F2", "F3", "F4", "F5", "max_abs_err_S", "max_abs_err_T", "best_pair",
                                  "S16_hat", "max_inert_T", "fitted_nugget_sd", "noise_sd", "valid_rmse")}, lv["hm"])
    print("FLOOR", "PASS" if res["pass"] else "FAIL")
    return res["pass"]


# ------------------------------------------------------------------------------------------------ report
def collect():
    P = points()
    rows, fails, missing = {}, {}, []
    for k, pt, s in all_jobs():
        p = run_path(k, pt, s)
        if not p.exists():
            missing.append(f"{k}/{pt}/{s}")
            continue
        r = json.loads(p.read_text())
        if not r["ok"]:
            fails[f"{k}/{pt}/{s}"] = r["error"]
            continue
        row = rows.setdefault(f"{pt}|{s}", {"point": pt, "seed": s, "u": P[pt]["u"] if pt in P else None, "y": {},
                                            "seconds": {}})
        row["y"].update(r["stats"])
        row["seconds"][k] = r["seconds"]
    rec = {"jobs": len(all_jobs()), "done": len(all_jobs()) - len(missing) - len(fails), "failed": fails,
           "missing": missing, "rows": list(rows.values())}
    (OUT / "runs.json").write_text(json.dumps(rec, default=float) + "\n")
    return rec


def fit_all():
    """GP per kept key on all design observations; returns (models, per-key report, bands, dropped)."""
    import yaml
    reg = {e["key"]: e for e in targets_files.load(WM)["entries"]}
    rows = json.loads((OUT / "runs.json").read_text())["rows"]
    cen = [r for r in rows if r["point"] == "centre"]
    des = [r for r in rows if r["point"].startswith("d")]
    val = [r for r in rows if r["point"].startswith("v")]
    models, rep, dropped = {}, {}, {}
    for k in keys():
        cv = [r["y"].get(k) for r in cen]
        if len(cv) < len(CENTRE_SEEDS) or not all(_fin(v) for v in cv) or np.std(cv) == 0:
            dropped[k] = "not finite at every centre seed, or SD 0"
            continue
        sig = float(np.std(cv, ddof=1))
        pm = {}
        for r in des:
            if _fin(r["y"].get(k)):
                pm.setdefault(r["point"], (r["u"], []))[1].append(r["y"][k])
        pm = {p: v for p, v in pm.items() if len(v[1]) == 2}
        Xd, Yd = np.array([u for u, _ in pm.values()]), np.array([y for _, y in pm.values()])
        yd = Yd.ravel()
        spread = float(np.std(Yd.mean(1), ddof=1))
        vm = {}
        for r in val:
            if _fin(r["y"].get(k)):
                vm.setdefault(r["point"], (r["u"], []))[1].append(r["y"][k])
        vm = {p: (u, float(np.mean(v))) for p, (u, v) in vm.items() if len(v) == 2}
        Xv, yv = np.array([u for u, _ in vm.values()]), np.array([y for _, y in vm.values()])
        gp = GPRep(Xd, Yd)
        mu, var = gp.predict(Xv, var=True)
        pv = var + gp.nugget_var / 2
        rmse = float(np.sqrt(np.mean((mu - yv) ** 2)))
        r2 = float(1 - np.sum((mu - yv) ** 2) / np.sum((yv - yv.mean()) ** 2))
        o = {"n_obs": len(yd), "n_points": len(Xd), "n_valid_points": len(yv), "sigma_seed": sig, "centre_mean": float(np.mean(cv)),
             "spread_point_means": spread, "nontrivial": spread > sig, "valid_rmse": rmse, "rmse_over_sigma_seed": rmse / sig,
             "valid_r2": r2, "coverage95": float(np.mean(np.abs(mu - yv) <= 1.96 * np.sqrt(pv))),
             "z_sd": float(np.std((mu - yv) / np.sqrt(pv))), "nugget_sd": float(math.sqrt(gp.nugget_var)),
             "nugget_sd_over_sigma_seed": float(math.sqrt(gp.nugget_var) / sig),
             "linear_rmse": float(np.sqrt(np.mean((V1.linear_baseline(Xd, Yd.mean(1), Xv) - yv) ** 2))),
             "length_scales": dict(zip(NAMES, map(float, gp.ell))), "band": reg[k]["band"]}
        o["emulated"] = bool(rmse < sig and r2 >= .5 and o["nontrivial"])
        models[k], rep[k] = gp, o
    return models, rep, dropped


def report():
    fl = json.loads((OUT / "floor.json").read_text())
    if not fl["pass"]:
        raise SystemExit("the floor did not pass: no real index is read")
    rec = collect()
    models, rep, dropped = fit_all()
    pilot = json.loads((HERE / "out" / "emulator.json").read_text())["outputs"]
    for k, o in rep.items():
        if o["emulated"]:
            s = sobol(models[k].predict, D)
            S, T = dict(zip(NAMES, s["S"])), dict(zip(NAMES, s["T"]))
            o["sobol"] = {"S": S, "T": T, "T_minus_S": {n: T[n] - S[n] for n in NAMES},
                          "S_ci": dict(zip(NAMES, s["S_ci"])), "T_ci": dict(zip(NAMES, s["T_ci"])), "V": s["V"],
                          "interaction_share": float(1 - sum(s["S"]))}
            gap = np.array(s["T"]) - np.array(s["S"])
            if gap.max() > .05:
                top = sorted(int(i) for i in np.argsort(-gap)[:5])
                s2 = sobol(models[k].predict, D, boot=0, pair_inputs=top)["S2"]
                o["sobol"]["S2"] = {f"{NAMES[int(a)]}x{NAMES[int(b)]}": v for (a, b), v in
                                    sorted(((tuple(p.split(",")), v) for p, v in s2.items()), key=lambda kv: -kv[1])}
            if k in pilot and "sobol" in pilot[k]:
                pt = pilot[k]["sobol"]["T"]
                o["pilot_top3"] = sorted(pt, key=lambda n: -pt[n])[:3]
            o["top3"] = sorted(T, key=lambda n: -T[n])[:3]
        print(f"{k:30s} rmse/sig {o['rmse_over_sigma_seed']:5.2f} r2 {o['valid_r2']:5.2f} spread/sig {o['spread_point_means'] / o['sigma_seed']:5.2f} "
              f"nug/sig {o['nugget_sd_over_sigma_seed']:4.2f} cov {o['coverage95']:.2f} {'EMULATED' if o['emulated'] else ''}", flush=True)
    from scipy.stats import spearmanr
    scr = {r["name"]: r for r in json.loads((WM / "out" / "judgement-screen" / "screen.json").read_text())["ranking"]}
    A = {n: max([math.sqrt(max(o["sobol"]["T"][n], 0) * o["sobol"]["V"]) / o["sigma_seed"] for o in rep.values() if "sobol" in o] or [float("nan")]) for n in NAMES}
    ok = [n for n in NAMES if np.isfinite(A[n])]
    comp = {"A": A, "rank": sorted(ok, key=lambda n: -A[n]),
            "spearman_vs_screen_I": float(spearmanr([A[n] for n in ok], [scr[n]["I"] for n in ok])[0]) if len(ok) > 2 else None}
    pA = json.loads((HERE / "out" / "emulator.json").read_text())["screen_comparison"]["A_all"]
    comp["spearman_vs_pilot"] = float(spearmanr([A[n] for n in ok], [pA[n] for n in ok])[0]) if len(ok) > 2 else None
    hm, cm = history_and_conflict(models, rep)
    em = sum(o["emulated"] for o in rep.values())
    hashes_ok = True
    try:
        check_hashes()
    except SystemExit:
        hashes_ok = False
    chk = json.loads((OUT / "check.json").read_text())
    verdict = {"floor_pass": fl["pass"], "narrow_bit_identical": chk["bit_identical"], "jobs_completed_share": rec["done"] / rec["jobs"],
               "hashes_unchanged": hashes_ok, "keys_kept": len(rep), "keys_emulated": em, "emulated_share": em / max(len(rep), 1)}
    verdict["pipeline_works"] = bool(fl["pass"] and chk["bit_identical"] and verdict["jobs_completed_share"] >= .95
                                     and hashes_ok and verdict["emulated_share"] >= .5)
    full = {"design": "emulator_v2.py docstring", "freeze": json.loads((OUT / "freeze.json").read_text()), "check": chk,
            "verdict": verdict, "dropped": dropped, "excluded_config": EXCLUDED_CONFIG,
            "runs": {k: rec[k] for k in ("jobs", "done", "failed", "missing")},
            "seconds": {kk: float(np.median([r["seconds"][kk] for r in rec["rows"] if kk in r["seconds"]])) for kk in ("pat", "sc")},
            "keys": rep, "screen_comparison": comp, "history_matching": hm}
    (OUT / "emulator.json").write_text(json.dumps(full, indent=1, default=float) + "\n")
    (OUT / "conflict-map.json").write_text(json.dumps(cm, indent=1, default=float) + "\n")
    print(json.dumps(verdict, indent=1))
    print("rank:", comp["rank"][:10], {k: v for k, v in comp.items() if k.startswith("spearman")})
    print("HM:", {k: v for k, v in hm.items() if k != "per_key"})


def history_and_conflict(models, rep, u0=None):
    """u0: the default point (run 2: .5 on every input; run 3 passes C2's point)."""
    from itertools import combinations
    from scipy.optimize import minimize
    rng = np.random.default_rng(11)
    U = rng.random((100000, D))
    ks = list(rep)
    I, MU, Z, SB, ok, Icen = {}, {}, {}, {}, {}, {}
    for k in ks:
        lo, hi = rep[k]["band"]
        Z[k], SB[k] = (lo + hi) / 2, (hi - lo) / 4
        mu, var = models[k].predict(U, var=True)
        I[k] = np.abs(mu - Z[k]) / np.sqrt(var + rep[k]["sigma_seed"] ** 2 + SB[k] ** 2)
        MU[k], ok[k] = mu, I[k] <= 3
        mc, vc = models[k].predict(np.full((1, D), .5) if u0 is None else np.asarray(u0, float)[None], var=True)
        Icen[k] = float(abs(mc[0] - Z[k]) / math.sqrt(vc[0] + rep[k]["sigma_seed"] ** 2 + SB[k] ** 2))

    def hm(keys_):
        if not keys_:
            return None
        srt = np.sort(np.vstack([I[k] for k in keys_]), axis=0)
        keep = srt[-1] <= 3
        return {"keys": keys_, "ruled_out_max": float(1 - keep.mean()),
                "ruled_out_second": float((srt[-2] > 3).mean()) if len(keys_) > 1 else float(1 - keep.mean()),
                "nroy_share": float(keep.mean())}
    per = {k: {"band": rep[k]["band"], "own_share": float(ok[k].mean()), "I_at_default": Icen[k], "emulated": rep[k]["emulated"],
               "top_input": rep[k].get("top3", [None])[0]} for k in ks}
    unreach = [k for k in ks if per[k]["own_share"] <= .001]
    HM = {"label": "PROCESS, NOT A CALIBRATION", "per_key": per, "all": hm(ks), "unreachable_in_box": unreach,
          "without_unreachable": hm([k for k in ks if k not in unreach])}
    primary = [k for k in ks if Icen[k] <= 3]
    secondary = [k for k in ks if k not in primary]

    def drivers(a, b):
        out = []
        for i, n in enumerate(NAMES):
            ra = np.quantile(U[ok[a], i], [.05, .95]) if ok[a].sum() > 20 else [np.nan, np.nan]
            rb = np.quantile(U[ok[b], i], [.05, .95]) if ok[b].sum() > 20 else [np.nan, np.nan]
            ov = max(0.0, min(ra[1], rb[1]) - max(ra[0], rb[0])) / max(1e-9, min(ra[1] - ra[0], rb[1] - rb[0]))
            pa, pb = float(U[ok[a], i].mean() - .5), float(U[ok[b], i].mean() - .5)
            out.append({"input": n, "range_a": [float(x) for x in ra], "range_b": [float(x) for x in rb], "overlap": float(ov),
                        "push_a": pa, "push_b": pb, "push_gap": abs(pa - pb)})
        return sorted(out, key=lambda d: -d["push_gap"])[:5]

    def pairs(sel, skip_primary_only=False):
        res = []
        for a, b in combinations(sel, 2):
            if skip_primary_only and a in primary and b in primary:
                continue
            pa, pb = ok[a].mean(), ok[b].mean()
            pj = float((ok[a] & ok[b]).mean())
            flag = bool(pa >= .01 and pb >= .01 and (pj < .001 or pj < .1 * pa * pb))
            r = {"a": a, "b": b, "p_a": float(pa), "p_b": float(pb), "joint": pj,
                 "joint_over_product": float(pj / (pa * pb)) if pa * pb > 0 else None, "conflict": flag}
            if flag:
                r["drivers"] = drivers(a, b)
            res.append(r)
        return res

    def nearest(k):
        gp, sig, sb = models[k], rep[k]["sigma_seed"], SB[k]

        def Ik(u):
            m, v = gp.predict(np.clip(u, 0, 1)[None], var=True)
            return float(abs(m[0] - Z[k]) / math.sqrt(v[0] + sig ** 2 + sb ** 2))
        r = minimize(Ik, U[int(np.argmin(I[k]))], method="L-BFGS-B", bounds=[(0, 1)] * D)
        u = np.clip(r.x, 0, 1)
        i0 = Ik(u)
        m = float(gp.predict(u[None])[0])
        pinned = []
        for i in range(D):
            if u[i] <= .01 or u[i] >= .99:
                uc = u.copy()
                uc[i] = .5
                g = Ik(uc) - i0
                pinned.append({"input": NAMES[i], "at": "upper" if u[i] >= .99 else "lower", "I_gain_if_centred": g, "binding": bool(g >= .25)})
        pinned.sort(key=lambda d: -d["I_gain_if_centred"])
        return {"key": k, "band": rep[k]["band"], "z": Z[k], "misses": "too high" if (MU[k] > Z[k]).mean() > .5 else "too low",
                "share_box_mu_above_z": float((MU[k] > Z[k]).mean()), "min_I": float(min(i0, I[k].min())),
                "min_I_box_sample": float(I[k].min()), "mu_at_nearest": m,
                "mean_only_I_at_nearest": float(abs(m - Z[k]) / math.sqrt(sig ** 2 + sb ** 2)),
                "nearest_values": to_values(u), "binding": [d["input"] + "@" + d["at"] for d in pinned if d["binding"]],
                "pinned": pinned, "emulated": rep[k]["emulated"]}

    groups = []
    cand = [k for k in primary if ok[k].mean() >= .01]
    pj = {frozenset(c): (ok[c[0]] & ok[c[1]]).mean() for c in combinations(cand, 2)}
    tri = {}
    for c in combinations(cand, 3):
        j = float((ok[c[0]] & ok[c[1]] & ok[c[2]]).mean())
        tri[frozenset(c)] = j
        if j < 1e-4 and all(pj[frozenset(p)] >= .001 for p in combinations(c, 2)):
            groups.append({"keys": list(c), "joint": j})
    for c in combinations(cand, 4):
        j = float(np.all([ok[x] for x in c], axis=0).mean())
        if j < 1e-4 and all(pj[frozenset(p)] >= .001 for p in combinations(c, 2)) and all(tri[frozenset(t)] >= .001 for t in combinations(c, 3)):
            groups.append({"keys": list(c), "joint": j})
    pilot_unreach = ["V8E2_r_sc_pre", "V8E6_VS6_within_ar", "V8E_r_value_pre", "V8F_TE1_r_effort_score", "V8F_TE3_effort_given_sc"]
    CM = {"label": "exploratory, decides nothing (rules fixed in emulator_v2.py's docstring before any run)",
          "caveat": "a conflict is a pointer for where to look, not a diagnosis: spent targets, a frozen copy with known bugs, "
                    "20 of 149 constants varied over the screen's ranges, one configuration (C2)",
          "primary_keys": primary, "secondary_keys": secondary,
          "secondary_label": "out of reach at the default in its fitted configuration",
          "targets": {k: per[k] | {"nontrivial": rep[k]["nontrivial"]} for k in ks},
          "joint_all_primary": float(np.all([ok[k] for k in primary], axis=0).mean()) if primary else None,
          "pairs_primary": pairs(primary), "pairs_touching_secondary": pairs(ks, True),
          "unreachable": [nearest(k) for k in unreach], "groups_primary": groups,
          "pilot_unreachable_now": {k: ({"own_share": per[k]["own_share"], "I_at_default": per[k]["I_at_default"],
                                         "reachable": per[k]["own_share"] > .001} if k in per else "not kept") for k in pilot_unreach}}
    return HM, CM


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "freeze":
        freeze()
    elif cmd == "trace":
        sys.exit(0 if trace() else 1)
    elif cmd == "check":
        sys.exit(0 if check() else 1)
    elif cmd == "plan":
        plan()
    elif cmd == "floor":
        sys.exit(0 if floor() else 1)
    elif cmd == "run":
        run(int(os.environ.get("WORKERS", "3")))
    elif cmd == "job":
        job(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "report":
        report()
