"""
Clone lab: the machinery the clone diagnoses, the emulator runs and the world-ensemble runs each rebuilt by hand
(diag/row30_restudy.py, emulator/emulator_v4.py, emulator/discriminate_v1.py), in one tested module. Development
tooling: it reads no corpus and nothing unpublished, and it never edits a repository file. PLAYBOOK §12 is the
process it serves; this docstring is the reference for the module. row30_restudy.py and discriminate_v1.py run on it
since fix-queue row 39 (their committed outputs reproduced: lab/out/row39-repro.json).

WHAT IT DOES, in the order a diagnosis uses it:

  1. FREEZE a clone at a commit: `git show <commit>:<path>` of the files the jobs load into two scratch trees,
     head/ (untouched) and edit/ (the candidate edits), recording the commit and every file's SHA-256 in lab.json.
     Every launch re-hashes both trees and stops on a change (`check_hashes`), as run 4 did.
  2. EDIT the edit/ tree only: exact-anchor replacements, each asserted to match once (`apply_edits`, row 30's
     form), or a unified diff (`apply_patch`). Every edit sits behind a flag that is off by default. The edit/
     hashes are re-recorded after each edit, so a later hand change to the clone is caught.
  3. SPECS name a variant: {"set": {CONST: v}, "switch": [clean switch names], "harness": {"module.ATTR": v},
     "override": ["NAME=v", ...], "plan": {"prepend_ops": [...]}}. A spec name is bound to its content in lab.json
     and can never be rebound (a record read under a name always means one variant). Every constant, flag and switch
     is asserted to exist and to have taken in the job's own process.
  4. READOUTS run in a fresh interpreter per job, on one tree, with one spec and one spent seed:
       targets   the 33 C2 rows of emulator/fit-config.json (23 patterns.py keys by emulator_v2.narrow and 10
                 explore_selfconcept keys), config C2 (emulator_v2.R5 + H), N 1500 by default: row 30's target job and
                 run 4's pat+sc jobs in one process (the two give the same numbers; checked in lab/out/repro.json).
       design    an evaluator design's arms on branches of one warm world, with optional check schedules (row 30's
                 RK and A readout is two schedules of design a), N 400 by default.
       ka        the known-answer battery (fix-queue row 42): every design in diag/known_answers.SPECS (B1-B9; B10
                 joins when its design is added there) on the clone, N 400 by default: the component designs' arms on
                 branches of one warm world (known_answers.battery_job's procedure), each fact-engine design in a fresh
                 module state (its facts_job), each plan's holes recorded. known_answers.py is imported, not copied:
                 SPECS, summarise_battery, and on the parent side battery_table, contrast and unc with PUBLISHED.
                 `ka_table(records)` gives per contrast g, SE, the sign verdict, P(expected sign), z against the
                 published size with its spread and widening, or NOT EXPRESSIBLE where the compile logs an unread lever
                 (B9). A readout, not a target class: whether known answers get roles is David's decision (§12.5).
       custom    any `module:function(root, spec, seed, params) -> {"stats": ..., "digest": ...}`, for a study's own
                 readout (discriminate_v1's engine, LE_d), imported from the clone first.
     Each job asserts that world, patterns, evaluate, workarounds, compile, clean_switches, explore_selfconcept and
     the emulator modules came from the tree it asked for. Every record carries a digest of the readout's full output
     (per-learner arrays for a design), which is what the bit-identity checks compare.
  5. RUN a list of jobs (`Lab.run`): resumable (a finished record is kept), worker-limited (default 1, nice 10, one
     BLAS thread each), with an optional deadline. A record is only reused if its spec, readout parameters and edit
     tree hashes equal the current ones; otherwise it raises StaleRecord rather than reading one run against another
     (the CLAUDE.md lesson about a .log and a .json from different runs).
  6. NULL CHECK (`null_check`): every flag off on edit/ against head/, same seed: digests must be equal. Nothing on
     edit/ is read until this passes.
  7. PLANTED FLOOR (`planted_floor`): run a planted variant whose answer is known, check its size against the
     instrument's resolution first (a plant below it tests nothing: discriminate_v1's Amendment 1), then the
     caller's pre-registered predicate; widen the seeds once if asked; return FLOOR PASS / FLOOR FAIL: NOT READ /
     PLANT TOO SMALL: NOT READ.
  8. SIDE EFFECTS (`side_effects`): the 33 targets (or any keys) on head/ against edit/ with a spec, paired by seed:
     per key the change, the head seed SD, the paired SE, the sign, whether it is bit-identical, whether it moved
     beyond one seed SD, and (given bands) whether it moved toward or away from the band.
     PREFLIGHT first (`Lab.side_effects_preflight`, fix-queue row 40; lab/callers.py): a static caller search over the
     clone's simulator modules lists every statistic, target, evaluator readout and known-answer design whose code
     calls a function the edit tree changes or reads a constant it changes or the spec sets, each with its call chain
     and the search's stated limits. `target_side_effects` and `ka_side_effects` print it before their runs, so a
     side effect outside the 33 (row 30's LE_d) is named before anything is read. Known answers beside the targets:
     `ka_side_effects(spec)` is the battery on head/ base against edit/ with the spec, per contrast the paired change
     in D with its SE and sign and the move in |z| (row 42: targets alone cannot see a known-answer fault).
  9. KEEP every per-seed record (fix-queue row 143, 16 Nov 2026). A record is an aggregate of simulator output (no
     corpus data), and a study that deletes its scratch after collation loses the paired-seed values a later
     resampling needs: the rival screen's records were deleted, so its joint fit (diag/joint_fit.py) could only use
     4-seed means and SEs and failed its detection floor. So `Lab.run` copies each finished record (as written,
     minus nothing; failed jobs are never kept) to a KEPT directory, on by default:
       keep=None (default)  lab/records/<lab dir name>-<commit[:9]>-<freeze time>/ in this repository
       keep=<dir>           the study's own directory (convention: <study>/out/<study>/records/)
       keep=False           off; only for throwaway labs (a test's or a patch build's), and never for a readout a
                            result is computed from.
     Layout as runs/ (<readout>/<tree>/<spec>/seed<n>.json, each record carrying its spec, readout, tree hash and
     the clone's commit), plus lab.json (the clone's commit, file hashes, edits and specs). A kept record made under a
     different spec, readout or clone raises StaleRecord, as in runs/. Records finished before this change are kept on
     the next run() that names them. `load_kept(keep, readout, tree, spec, seeds)` reads them back with no scratch.
     The kept directory is committed with the study when small (under 5 MB); a larger one is listed with its
     generator in data/data-sources.json (CLAUDE.md, "every corpus has a way back").
  10. EXPORT a patch (`export_patch`): diff of every file whose edit/ hash differs from head/, a/ and b/ prefixed,
     checked to apply to the frozen commit with `git apply --check`, and flagged when the repository HEAD has moved
     on any patched file since the freeze.

    from lab.clone_lab import Lab, Readout, side_effects
    lab = Lab(scratch / "row31")
    lab.freeze()                                    # head/ and edit/ at HEAD
    lab.apply_edits(EDITS)                          # flags default off
    lab.add_spec("S2", {"set": {"R30_LAB_DAYS": 1.0}})
    rd = Readout.design("a-spaced-retrieval", schedules=[...])
    assert lab.null_check(rd, seed=0)["identical"]
    lab.run([lab.job(rd, "edit", "S2", s) for s in (0, 1, 2)])
    print(lab.side_effects_preflight("S2", text=True))  # callers of the edits, before any target run (row 40)
    rep = lab.target_side_effects("S2")            # head base vs edit S2, seeds 0-3, N 1500 (prints the preflight)
    ka = lab.ka_side_effects("S2")                 # the known-answer battery, head base vs edit S2 (row 42)
    lab.export_patch(HERE / "row31_fix.patch")

BUILDING THE NEXT ENSEMBLE SCRIPT (emulator_v5) ON IT. Copy emulator_v4.py for the emulator, the design, the history
match and the step-6 scoring; take the machinery from here instead of copying v4's, as discriminate_v1.py does:
  - freeze: `Lab(scratch / "v5").freeze(files=V4.FILES + [any new switch module])`. No edits: jobs run on edit/
    (identical to head/). A fix under test (loop stage 3) goes in by apply_edits or apply_patch, behind a flag, and
    `null_check` must pass before anything is read.
  - a world is a spec named after its point: {"override": ["NAME=value", ...] (theta), "switch": [switch names, in
    clean_switches order]} (discriminate_v1.world_spec). A name is bound to its values for the life of the lab.
  - target runs: Readout.targets(1500), one job per (point, seed); it adds R5 + H itself, so a spec's override holds
    theta only. Check the centre against run 4's (lab/repro.py RUN4) before the first real run.
  - step-6 evaluator runs: Readout.design(...) on the chosen worlds, or a custom readout for an engine of the script's
    own. What is measured goes in the readout's params (designs, an in-process hook such as a plant), the world in the
    spec: a record is then reused or read only against both (discriminate_v1.lab_readout).
  - `Lab.run(jobs, workers, deadline)` replaces the hand loop and EMU4_HOURS; read back with `Lab.load(...,
    strict=True)` in a fixed order (a pooled sum's rounding depends on the order; discriminate_v1.load).
  - the floor: `planted_floor(..., size=)` (the plant must clear the instrument's resolution, row 41); a fix's side
    effects on the 33: `target_side_effects`; the patch: `export_patch`.

The scratch directory comes from the caller (EMU_SCRATCH in repro.py and the tests, as for the emulator scripts). Seeds are spent only (0-31 less 12), asserted
in every job. Tests: lab/test_clone_lab.py (small N; LAB_SLOW=1 adds the two reproductions, recorded in
lab/out/repro.json). The KA readout's reproduction of known_answers.py's committed battery and its planted flip:
lab/ka_repro.py (lab/out/ka-repro.json).
"""
from __future__ import annotations

import copy
import hashlib
import importlib
import json
import os
import subprocess
import sys
import time
import traceback
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
WMREL = layout.MODEL_REL
SPENT = frozenset(range(32)) - {12}
# Opt-in, per run: seeds 41-61 are also spent (score.IL1_SPENT_SEEDS lists 32-61; rival_coupling_cc and
# rival_coupling_widebox record outputs on 41-61). 32-36 are NOT added: they are reserved for v8f's counted run
# (PREREGISTRATION.md, v8f). With LAB_SPENT_41_61=1 a job may use them; SPENT itself is unchanged, because other
# modules derive their seed lists from it.
ALSO_SPENT = frozenset(range(41, 62))


def _seed_ok(seed: int) -> bool:
    return seed in SPENT or (os.environ.get("LAB_SPENT_41_61") == "1" and seed in ALSO_SPENT)

# The files any readout here loads: row 30's list, plus every evaluator design (run 4's eva job) and the emulator's
# narrow entry point. Extra files a study needs are passed to freeze(). Every model module these files import, at the
# top or inside a function, must be listed too: checks/test_clone_lab_files.py fails otherwise (patterns.py imported
# gap_carry.py from D0072 and the list lacked it, so every targets and patterns job failed in a cloned lab). freeze()
# skips a file absent at the frozen commit (an older commit has no gap_carry.py) and records it in lab.json.
DEFAULT_FILES = [f"{WMREL}/{f}" for f in (
    "world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py",
    "explore_selfconcept.py", "clean_switches.py", "evaluator/levels.yaml", "principles/principles.yaml",
    "evaluator/compile.py", "evaluator/evaluate.py", "evaluator/start_worlds.py", "evaluator/ties.py", "evaluator/unsure.py", "evaluator/dont_know.py", "evaluator/ignored.py", "evaluator/ran_instead.py", "evaluator/workarounds.py",
    "evaluator/levers.yaml",
    "evaluator/designs/a-spaced-retrieval.yaml", "evaluator/designs/b-worked-examples-fading.yaml",
    "evaluator/designs/c-third-grade-leaderboard.yaml", "evaluator/designs/d-catalogue-adult-italian.yaml",
    "evaluator/designs/e-single-pack-retrieval.yaml", "emulator/emulator.py", "emulator/emulator_v2.py",
    "emulator/fit-config.json", "sealed_bands.py",  # sealed_bands: targets.py imports it (D0068)
    "gap_carry.py",  # patterns.py (D0072)
    "layout.py",  # emulator.py; path-pure, so not in TREE_MODULES (this module imports the checkout's copy itself)
    "targets_files.py", "targets.yaml", "targets-2.yaml", "targets-3.yaml",  # the registry and its parts, read whole
    "evaluator/report.py", "rival_coupling_cc.py", "discrimination_v2.py")] + [  # evaluate.py, inside functions
    "checks/sealed_keys.py", "checks/sealed-keys.json"]  # sealed_bands reads sealed_keys from checks/
TREE_MODULES = ("world", "patterns", "evaluate", "start_worlds", "ties", "unsure", "dont_know", "ignored", "ran_instead", "workarounds", "compile", "clean_switches", "explore_selfconcept",
                "emulator", "emulator_v2", "response", "open_tasks", "consolidate", "iafm", "targets", "sealed_bands",
                "gap_carry", "targets_files", "report", "rival_coupling_cc", "discrimination_v2")
SPEC_KEYS = {"set", "switch", "harness", "override", "plan"}
KEEP_ROOT = HERE / "records"  # the default kept directory's parent (KEEP in the docstring)
TARGET_SEEDS = (0, 1, 2, 3)


class StaleRecord(RuntimeError):
    """A finished record exists for a job, but it was made with a different spec, readout or clone."""


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=repr)


def digest(obj) -> str:
    """SHA-256 of a readout's full output: arrays by dtype, shape and bytes; everything else by canonical JSON."""
    import numpy as np
    h = hashlib.sha256()

    def walk(x):
        if isinstance(x, dict):
            for k in sorted(x, key=str):
                h.update(repr(k).encode())
                walk(x[k])
        elif isinstance(x, (list, tuple, np.ndarray)) and not isinstance(x, str):
            a = np.asarray(x)
            if a.dtype == object:
                for y in x:
                    walk(y)
            else:
                h.update(str(a.dtype).encode() + repr(a.shape).encode() + a.tobytes())
        else:
            h.update(repr(x).encode())
    walk(obj)
    return h.hexdigest()


# ------------------------------------------------------------------------------------------------ readouts
class Readout:
    """A named readout: kind ('targets', 'design' or 'custom') and its parameters. The name keys the records."""

    def __init__(self, name: str, kind: str, params: dict):
        assert kind in ("targets", "design", "ka", "custom"), kind
        self.name, self.kind, self.params = name, kind, dict(params)
        json.dumps(self.params)  # must travel to the job process

    def as_dict(self):
        return {"name": self.name, "kind": self.kind, "params": self.params}

    @classmethod
    def targets(cls, n: int = 1500, name: str | None = None):
        """The 33 C2 rows (row 30 step 4 / run 4 centre jobs)."""
        return cls(name or f"targets-n{n}", "targets", {"n": n})

    @classmethod
    def design(cls, design: str, n: int = 400, schedules=None, name: str | None = None):
        """An evaluator design. schedules: [{"label", "arms": [names] or None, "checks": {overrides}}]; default one
        schedule, the design as written."""
        schedules = schedules or [{"label": "design", "arms": None, "checks": {}}]
        return cls(name or f"{design}-n{n}", "design", {"design": design, "n": n, "schedules": schedules})

    @classmethod
    def ka(cls, n: int = 400, specs: dict | None = None, name: str | None = None):
        """The known-answer battery (row 42): diag/known_answers.SPECS (or the given subset), N n. The specs travel in
        the params, so a record is reused or read only against the designs it was made with."""
        specs = specs if specs is not None else known_answers_module().SPECS
        return cls(name or f"ka-n{n}", "ka", {"n": n, "specs": specs})

    @classmethod
    def custom(cls, func: str, params: dict | None = None, name: str | None = None):
        return cls(name or func.replace(":", "-"), "custom", {"func": func, **(params or {})})


def row30_schedules():
    """Row 30's readout: design a's restudy and retrieval arms checked at 0, 2, 7 and 30 days (RK), then design a as
    written (A). Order matters for bit identity only through the records' layout, not the draws (each arm branches)."""
    return [{"label": "RK", "arms": ["massed_practice", "massed_restudy"], "checks": {"end_day": 0, "delayed_days": [2, 7, 30]}},
            {"label": "A", "arms": None, "checks": {}}]


# ------------------------------------------------------------------------------------------------ job side
def _use(root: Path):
    """Make `root` (a tree's whole-model folder) the only source of the model's modules in this process."""
    sys.dont_write_bytecode = True
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    for p in list(sys.path):
        if p in ("", ".") or p.startswith(str(WM)):
            sys.path.remove(p)
    for name in TREE_MODULES:
        sys.modules.pop(name, None)
    sys.path[:0] = [str(root), str(root / "evaluator"), str(root / "emulator")]
    os.chdir(root)


def _assert_tree(root: Path):
    for name in TREE_MODULES:
        m = sys.modules.get(name)
        if m is not None:
            f = Path(m.__file__).resolve()
            assert f.is_relative_to(root.resolve()), f"{name} loaded from {f}, not {root}"


def _apply_spec(W, mods: dict, spec: dict):
    """Constants (setattr, typed like the default, asserted), clean switches, harness flags. Order as row 30."""
    for k, v in spec.get("set", {}).items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    if spec.get("switch"):
        import clean_switches as CS
        for s in spec["switch"]:
            CS.install(s, W)
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        assert mod in mods and hasattr(mods[mod], att), f"harness flag {k} does not exist"
        setattr(mods[mod], att, v)
        assert getattr(mods[mod], att) == v


def readout_targets(root: Path, spec: dict, seed: int, params: dict) -> dict:
    """Row 30's target job (emulator_v2.narrow, then explore_selfconcept.main), N params['n'], config C2."""
    assert not spec.get("harness") and not spec.get("plan"), "the targets readout takes world-side variants only"
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))  # emulator.py refuses to import without it
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["SEED"] = str(seed)
    os.environ["TAG"] = f"lab-{os.getpid()}-s{seed}"
    import world as W
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    if spec.get("switch"):
        import clean_switches as CS
        for s in spec["switch"]:
            CS.install(s, W)
    import patterns as P
    _assert_tree(root)
    out = {k: (float(v) if v is not None else None) for k, v in V2.narrow(P, W, seed).items()}
    import contextlib
    import explore_selfconcept as X
    _assert_tree(root)
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = root / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    for k, path in V2.SC_PATHS.items():
        x = d
        for p_ in path:
            x = x[p_]
        if isinstance(x, dict):
            x = x[k]
        out[k] = float(x) if x is not None else None
    return {"stats": out, "digest": digest(out)}


def readout_design(root: Path, spec: dict, seed: int, params: dict) -> dict:
    """An evaluator design's arms on branches of one warm world (row 30's readout_job, generalised)."""
    import numpy as np
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    _assert_tree(root)
    _apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plan = C.compile_design(C.load_spec(root / "evaluator" / "designs" / f"{params['design']}.yaml"), C.load_levers())
    for op in reversed(spec.get("plan", {}).get("prepend_ops", [])):
        for arm in plan["arms"]:
            arm["sessions"][0]["ops"].insert(0, dict(op))
    # Row 252: this readout scales no knowledge and reads every learner (no group masks), so the subset is refused as
    # well as the two factors (row 232's rule, one copy).
    refuse_population_settings({params["design"]: plan}, "readout_design")
    w = W.build(seed)
    while w.day < plan["start"]["day"]:
        W.school_day(w)
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    res = {}
    for sch in params["schedules"]:
        p = copy.deepcopy(plan)
        if sch.get("arms"):
            p["arms"] = [a for a in p["arms"] if a["name"] in sch["arms"]]
            assert len(p["arms"]) == len(sch["arms"]), f"arms not in the design: {sch['arms']}"
        p["checks"] = {**p["checks"], **sch.get("checks", {})}
        res[sch["label"]] = {a["name"]: E.run_arm(W, W.branch(w), a, p, targets, seed) for a in p["arms"]}
    _assert_tree(root)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # an all-NaN key (no practice) summarises as NaN
        summ = {lab: {arm: {k: [float(np.nanmean(v)), float(np.nanvar(v))] for k, v in o.items()} for arm, o in arms.items()}
                for lab, arms in res.items()}
    return {"stats": summ, "digest": digest(res)}


def known_answers_module():
    """diag/known_answers.py of this repository (the battery's specs, contrasts, published sizes and scoring), imported
    rather than copied (row 42). KA_SCRATCH is defaulted so the import names a scratch it never writes."""
    if "known_answers" in sys.modules:
        return sys.modules["known_answers"]
    import tempfile
    os.environ.setdefault("KA_SCRATCH", str(Path(tempfile.gettempdir()) / "clone-lab-ka-unused"))
    d = str(WM / "diag")
    before = {n for n in TREE_MODULES if n in sys.modules}
    r30 = sys.modules.pop("row30_restudy", None)  # imported earlier with another ROW30_SCRATCH: known_answers gets its own
    sys.path.insert(0, d)
    try:
        import known_answers as KA
    finally:
        sys.path.remove(d)
        if r30 is not None:
            sys.modules["row30_restudy"] = r30
    loaded = {n for n in TREE_MODULES if n in sys.modules} - before
    assert not loaded, f"importing known_answers loaded model modules {sorted(loaded)}: a job would read the wrong tree"
    return KA


class PopulationSettingNotApplied(ValueError):
    """A component design whose population settings the known-answer readout would not apply."""


def refuse_population_settings(plans: dict, where: str = "readout_ka"):
    """Fix-queue row 232 (20 Nov 2026): readout_ka warms one shared world and reads every component design on the whole
    class at grade, so a plan whose compiled population_settings differ from that (content_vs_grade above or below:
    above_factor / below_factor, applied by evaluate.run_component; prior_attainment novice or advanced, or prior_spread
    narrow: an analysis subset other than 'all') would be read silently without its lever. Refused, naming the design and
    the setting, rather than applied: no registered battery design sets one, and applying them here would be a second
    copy of run_component's rule. Row 252 (20 Nov): readout_design calls it too (it applies neither a factor nor a
    subset: no group masks)."""
    bad = {k: {f: v for f, v in p["population_settings"].items() if (f == "subset" and v != "all") or (f != "subset" and v)}
           for k, p in plans.items()}
    bad = {k: v for k, v in bad.items() if v}
    if bad:
        raise PopulationSettingNotApplied(
            f"{where} does not apply a design's population settings (content_vs_grade, prior_attainment, prior_spread); "
            f"refused: {bad}. Run such a design through evaluate.run_component instead")


def ka_component_battery(W, E, comp: dict, seed: int):
    """The known-answer battery's component procedure (known_answers.battery_job's): one warm world to the designs'
    shared start, group masks 'all', every arm of every design on its own branch. comp: compiled component plans. Returns
    (masks, res). The one copy: readout_ka here and diag/rival_screen.readout_ka both call it (fix-queue row 165)."""
    refuse_population_settings(comp)
    assert all(p["engine"] == "component" for p in comp.values()), {k: p["engine"] for k, p in comp.items()}
    starts = {p["start"]["day"] for p in comp.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    res = {}
    for key, plan in comp.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res[key] = {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}
    return masks, res


def readout_ka(root: Path, spec: dict, seed: int, params: dict) -> dict:
    """The known-answer battery on one tree (row 42). Component designs: known_answers.battery_job's procedure (spec,
    N, hints switch; one warm world to the shared start; every arm on a branch; group masks), with the spec applied as
    in the other readouts. Fact-engine designs: known_answers.facts_job's (evaluate.run_facts at levers world 'base',
    or a world carrying the spec's constants), each in a fresh module state, as its own process gave it. Summaries by
    known_answers.summarise_battery; each plan's holes kept for the NOT EXPRESSIBLE rule."""
    KA = known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    _assert_tree(root)
    levers = C.load_levers()
    _apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plans = {k: C.compile_design(v, levers) for k, v in params["specs"].items()}
    holes = {k: sorted(h["id"] for h in p.get("holes", [])) for k, p in plans.items()}
    comp = {k: p for k, p in plans.items() if p["engine"] == "component"}
    facts = [k for k, p in plans.items() if p["engine"] == "facts"]
    assert set(comp) | set(facts) == set(plans), {k: p["engine"] for k, p in plans.items()}
    refuse_population_settings(comp)
    for op in reversed(spec.get("plan", {}).get("prepend_ops", [])):
        for p in comp.values():
            for arm in p["arms"]:
                arm["sessions"][0]["ops"].insert(0, dict(op))
    raw = {}
    summ = {}
    if comp:
        masks, res = ka_component_battery(W, E, comp, seed)
        _assert_tree(root)
        raw["component"] = {"masks": masks, "res": res}
        summ.update(KA.summarise_battery(raw["component"]))
    if facts:
        assert not spec.get("plan"), "a plan change is not defined for the fact engine"
        sw = {}
        if spec.get("switch"):
            import clean_switches as CS
            for s_ in spec["switch"]:
                sw.update(CS.SWITCHES[s_]["set"])
    for key in facts:
        _use(root)  # a fresh module state: run_facts installs the world itself (known_answers ran it in its own process)
        os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
        import compile as C2
        import evaluate as E2
        import workarounds as WA2
        lev = C2.load_levers()
        plan = C2.compile_design(params["specs"][key], lev)
        wname = "base"
        if spec.get("set") or sw:
            wname = "clone-lab-spec"
            lev["worlds"][wname] = {**lev["worlds"]["base"], "set": {**(lev["worlds"]["base"].get("set") or {}), **sw,
                                                                     **spec.get("set", {})}}
        for k, v in spec.get("harness", {}).items():
            mod, att = k.split(".")
            m = {"evaluate": E2, "workarounds": WA2}.get(mod)
            assert m is not None and hasattr(m, att), f"harness flag {k} does not exist"
            setattr(m, att, v)
        r = E2.run_facts(plan, wname, seed, lev)
        _assert_tree(root)
        raw[key] = r
        summ.update(KA.summarise_battery({"masks": {"all": r["masks"]["subset"]}, "res": {key: r["arms"]}}))
    return {"stats": {"summary": summ, "holes": holes, "engines": {k: p["engine"] for k, p in plans.items()}},
            "digest": digest(raw)}


def readout_custom(root: Path, spec: dict, seed: int, params: dict) -> dict:
    mod, fn = params["func"].split(":")
    r = getattr(importlib.import_module(mod), fn)(root, spec, seed, params)
    _assert_tree(root)
    return r


READOUTS = {"targets": readout_targets, "design": readout_design, "ka": readout_ka, "custom": readout_custom}


def job_main(lab_dir: Path, job_path: Path):
    """One job in this (fresh) process: load the job file, run the readout on its tree, write the record atomically."""
    job = json.loads(job_path.read_text())
    seed = int(job["seed"])
    assert _seed_ok(seed), f"seed {seed} is not a spent development seed"
    t0 = time.time()
    root = lab_dir / job["tree"] / WMREL
    extra = [p for p in job.get("pythonpath", [])]
    try:
        _use(root)
        sys.path.extend(extra)
        r = READOUTS[job["readout"]["kind"]](root, job["spec"], seed, job["readout"]["params"])
        rec = {"ok": True, **r}
    except Exception as e:  # recorded, not raised: the runner reports it and the record is not reused
        rec = {"ok": False, "error": f"{type(e).__name__}: {e}", "trace": traceback.format_exc()[-3000:]}
    rec.update({k: job[k] for k in ("tree", "spec_name", "spec", "readout", "seed", "tree_hash")})
    rec["seconds"] = round(time.time() - t0, 1)
    out = Path(job["out"])
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=float) + "\n")
    tmp.replace(out)
    job_path.unlink()


# ------------------------------------------------------------------------------------------------ the lab
def main_base(repo: Path = REPO) -> str:
    """The main a branch's edits were ported onto: CLONE_BASE if set, else `git merge-base HEAD origin/main`."""
    import os
    if os.environ.get("CLONE_BASE"):
        return os.environ["CLONE_BASE"]
    return subprocess.check_output(["git", "merge-base", "HEAD", "origin/main"], cwd=repo, text=True).strip()


def applied_on_head(marker: str, rel: str = "world.py", repo: Path = REPO) -> bool:
    """True when HEAD's file already carries `marker` (a floor script's edits are applied and committed)."""
    src = subprocess.check_output(["git", "show", f"HEAD:{WMREL}/{rel}"], cwd=repo, text=True)
    return marker in src


class Lab:
    def __init__(self, path, repo: Path = REPO, keep=None):
        self.dir = Path(path).resolve()
        self.repo = Path(repo)
        self.meta_path = self.dir / "lab.json"
        self.keep = keep  # None: the default kept directory; a path; False: off (see KEEP in the docstring)

    @property
    def keep_dir(self) -> Path | None:
        """Where finished per-seed records are kept (None when keep=False). Needs a frozen lab for the default."""
        if self.keep is False:
            return None
        if self.keep is not None:
            return Path(self.keep).resolve()
        m = self.meta
        stamp = m.get("frozen_at", "").replace("-", "").replace(":", "")[:13]
        return KEEP_ROOT / f"{self.dir.name}-{m['commit'][:9]}-{stamp}"

    def _keep(self, job) -> None:
        """Copy a finished record to the kept directory (StaleRecord if one there differs in spec, readout or clone)."""
        kd = self.keep_dir
        if kd is None:
            return
        src = Path(job["out"])
        r = json.loads(src.read_text())
        if not r.get("ok"):
            return
        rel = src.relative_to(self.dir / "runs")
        dst = kd / rel
        if dst.exists():
            k = json.loads(dst.read_text())
            for f in ("spec", "readout", "tree_hash", "digest"):
                if canon(k.get(f)) != canon(r.get(f)):
                    raise StaleRecord(f"{dst}: kept record's {f} differs from {src}")
            return
        m = self.meta
        r["commit"] = m["commit"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_suffix(".tmp")
        tmp.write_text(json.dumps(r, default=float, sort_keys=True) + "\n")
        tmp.replace(dst)
        (kd / "lab.json").write_text(json.dumps({k: m[k] for k in ("commit", "frozen_at", "files", "hashes", "edits", "specs")
                                                  if k in m}, indent=1, sort_keys=True) + "\n")

    # ----- state
    @property
    def meta(self) -> dict:
        return json.loads(self.meta_path.read_text())

    def _save(self, m: dict):
        self.meta_path.write_text(json.dumps(m, indent=1) + "\n")

    def _hash_tree(self, tree: str, files) -> dict:
        return {f: sha_bytes((self.dir / tree / f).read_bytes()) for f in files}

    def tree_hash(self, tree: str) -> str:
        return sha_bytes(canon(self.meta["hashes"][tree]).encode())

    # ----- 1. freeze
    def freeze(self, commit: str = "HEAD", files=None, extra_files=()):
        """head/ and edit/ from `git show <commit>:<file>`; refuses to overwrite an existing lab."""
        if self.meta_path.exists():
            raise SystemExit(f"{self.meta_path} exists: a lab is frozen once (make a new directory for a new clone)")
        files = list(dict.fromkeys(list(files or DEFAULT_FILES) + [f for f in extra_files]))  # an extra may be a default
        sha = subprocess.check_output(["git", "rev-parse", commit], cwd=self.repo, text=True).strip()
        present = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", sha, "--"] + files,
                                              cwd=self.repo, text=True).split())
        absent = [f for f in files if f not in present]  # only a default file may be absent; one the caller named may not
        named = [f for f in absent if f not in DEFAULT_FILES or f in extra_files]
        if named:
            raise SystemExit(f"not at {sha[:9]}: {named}")
        files = [f for f in files if f in present]
        for tree in ("head", "edit"):
            for f in files:
                data = subprocess.check_output(["git", "show", f"{sha}:{f}"], cwd=self.repo)
                p = self.dir / tree / f
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data)
            (self.dir / tree / WMREL / "out").mkdir(parents=True, exist_ok=True)
        h = self._hash_tree("head", files)
        self._save({"commit": sha, "files": files, "absent_at_commit": absent, "hashes": {"head": h, "edit": dict(h)},
                    "edits": [], "specs": {"base": {}},
                    "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        return sha

    def freeze_applied(self, base: str | None = None, files=None, extra_files=()):
        """For a tree that already carries the edits (a patch stack applied and committed, 18 Nov 2026, the post-flight-2
        port): head/ from `git show <base>:<file>` (default main_base(), the main the edits were ported onto) and edit/
        from HEAD, with no edits applied. A floor that compares head with edit at every flag off then reads
        'applied tree = main' directly. Refuses to overwrite an existing lab, like freeze."""
        if self.meta_path.exists():
            raise SystemExit(f"{self.meta_path} exists: a lab is frozen once (make a new directory for a new clone)")
        files = list(files or DEFAULT_FILES) + [f for f in extra_files]
        base = base or main_base(self.repo)
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.repo, text=True).strip()
        bsha = subprocess.check_output(["git", "rev-parse", base], cwd=self.repo, text=True).strip()
        at_base = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", bsha, "--"] + files, cwd=self.repo,
                                              text=True).split())
        missing = [f for f in files if f not in at_base]  # new on the branch: head/ takes HEAD's copy, recorded
        for tree, c in (("head", bsha), ("edit", sha)):
            for f in files:
                data = subprocess.check_output(["git", "show", f"{sha if f in missing else c}:{f}"], cwd=self.repo)
                p = self.dir / tree / f
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data)
            (self.dir / tree / WMREL / "out").mkdir(parents=True, exist_ok=True)
        self._save({"commit": sha, "base": bsha, "files": files, "missing_at_base_copied_from_head": missing,
                    "hashes": {"head": self._hash_tree("head", files), "edit": self._hash_tree("edit", files)},
                    "edits": [{"label": f"pre-applied: edit/ at HEAD {sha[:9]}, head/ at base {bsha[:9]}", "sha256": None,
                               "n": 0}],
                    "specs": {"base": {}}, "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
        return sha

    def check_hashes(self):
        m = self.meta
        for tree in ("head", "edit"):
            now = self._hash_tree(tree, m["files"])
            bad = [f for f in m["files"] if now[f] != m["hashes"][tree][f]]
            if bad:
                raise SystemExit(f"CLONE CHANGED ({tree}): {bad}; stopping")

    # ----- 2. edit
    def apply_edits(self, edits, label: str = "edits"):
        """(file relative to whole-model, anchor, replacement); each anchor must occur exactly once in edit/."""
        self.check_hashes()
        for rel, old, new in edits:
            p = self.dir / "edit" / WMREL / rel
            s = p.read_text()
            assert s.count(old) == 1, f"anchor not unique in {rel}: {old[:60]!r} ({s.count(old)})"
            p.write_text(s.replace(old, new))
        self._after_edit(label, sha_bytes(canon(list(map(list, edits))).encode()), len(edits))

    def apply_patch(self, patch_file, label: str | None = None):
        """A unified diff with a/ b/ prefixes relative to the repository root, applied to edit/."""
        self.check_hashes()
        patch_file = Path(patch_file).resolve()
        subprocess.run(["git", "apply", "--unsafe-paths", str(patch_file)], cwd=self.dir / "edit", check=True)
        self._after_edit(label or patch_file.name, sha_bytes(patch_file.read_bytes()), None)

    def _after_edit(self, label, h, n):
        m = self.meta
        m["hashes"]["edit"] = self._hash_tree("edit", m["files"])
        m["edits"].append({"label": label, "sha256": h, "n": n})
        self._save(m)

    # ----- 3. specs
    def add_spec(self, name: str, spec: dict):
        bad = set(spec) - SPEC_KEYS
        assert not bad, f"unknown spec keys {bad}"
        m = self.meta
        if name in m["specs"] and canon(m["specs"][name]) != canon(spec):
            raise ValueError(f"spec {name!r} is already bound to {m['specs'][name]}; a spec name is never rebound")
        m["specs"][name] = spec
        self._save(m)

    # ----- 4-5. jobs
    def record_path(self, readout: Readout, tree: str, spec_name: str, seed: int) -> Path:
        return self.dir / "runs" / readout.name / tree / spec_name / f"seed{seed}.json"

    def job(self, readout: Readout, tree: str, spec_name: str, seed: int, pythonpath=()):
        assert tree in ("head", "edit"), tree
        assert _seed_ok(seed), f"seed {seed} is not a spent development seed"
        spec = self.meta["specs"][spec_name]
        if tree == "head":
            assert spec_name == "base" or not spec, "head/ runs only the base (an edit's flags do not exist there)"
        return {"readout": readout.as_dict(), "tree": tree, "spec_name": spec_name, "spec": spec, "seed": int(seed),
                "tree_hash": self.tree_hash(tree), "out": str(self.record_path(readout, tree, spec_name, seed)),
                "pythonpath": [str(p) for p in pythonpath]}

    def _fresh(self, job) -> bool:
        """True if a matching finished record exists; StaleRecord if one exists for a different variant."""
        p = Path(job["out"])
        if not p.exists():
            return False
        r = json.loads(p.read_text())
        for k in ("spec", "readout", "tree_hash"):
            if canon(r.get(k)) != canon(job[k]):
                raise StaleRecord(f"{p}: {k} differs from the job's (delete it, or use a new readout or spec name)")
        return bool(r.get("ok"))

    def run(self, jobs, workers: int = 1, deadline: float | None = None, nice: int = 10, quiet: bool = False) -> dict:
        """Resumable, worker-limited; each job in a fresh interpreter at the given nice level."""
        todo = []
        for j in jobs:
            if self._fresh(j):
                self._keep(j)  # a record finished before keeping existed, or before a crash, is kept now
            else:
                todo.append(j)
        live, failed, done = [], [], 0
        qdir = self.dir / "queue"
        qdir.mkdir(parents=True, exist_ok=True)
        while todo or live:
            while todo and len(live) < workers and (deadline is None or time.time() < deadline):
                self.check_hashes()
                j = todo.pop(0)
                jp = qdir / f"{sha_bytes(canon(j).encode())[:16]}.json"
                jp.write_text(json.dumps(j))
                cmd = ["nice", "-n", str(nice), sys.executable, str(Path(__file__).resolve()), "job", str(self.dir), str(jp)]
                live.append((subprocess.Popen(cmd, cwd=self.dir, stdout=subprocess.DEVNULL if quiet else None), j))
            if deadline is not None and time.time() >= deadline and not live:
                break
            time.sleep(0.5)
            for p, j in list(live):
                if p.poll() is not None:
                    live.remove((p, j))
                    r = json.loads(Path(j["out"]).read_text()) if Path(j["out"]).exists() else {"ok": False, "error": f"rc {p.returncode}"}
                    if r.get("ok"):
                        done += 1
                        self._keep(j)
                    else:
                        failed.append((j["readout"]["name"], j["tree"], j["spec_name"], j["seed"], r.get("error")))
                        Path(j["out"]).unlink(missing_ok=True)
                    if not quiet:
                        print(f"{time.strftime('%H:%M:%S')} {j['readout']['name']} {j['tree']} {j['spec_name']} "
                              f"s{j['seed']} ok={r.get('ok')} {r.get('seconds')}s left={len(todo)}", flush=True)
        self.check_hashes()
        return {"done": done, "failed": failed, "left": len(todo)}

    def load(self, readout: Readout, tree: str, spec_name: str, seeds, strict: bool = False) -> list:
        """The finished records, in seed order; a missing or failed one is left out. strict: a record made under a
        different spec, readout or clone raises StaleRecord instead of being read (the check run() makes before reuse;
        a script's aggregate step reads with strict=True, so a changed design file or edit cannot be read against old
        records)."""
        out = []
        for s in seeds:
            p = self.record_path(readout, tree, spec_name, s)
            if p.exists():
                r = json.loads(p.read_text())
                if strict:
                    j = self.job(readout, tree, spec_name, s)
                    for k in ("spec", "readout", "tree_hash"):
                        if canon(r.get(k)) != canon(j[k]):
                            raise StaleRecord(f"{p}: {k} differs from the current job's")
                if r.get("ok"):
                    out.append(r)
        return out

    # ----- 6. bit identity
    def null_check(self, readout: Readout, seed: int = 0, **kw) -> dict:
        """Every flag off: edit/ against head/, same seed, by full-output digest."""
        self.run([self.job(readout, t, "base", seed) for t in ("head", "edit")], **kw)
        h, e = (self.load(readout, t, "base", [seed]) for t in ("head", "edit"))
        assert h and e, "null-check jobs failed"
        return {"readout": readout.name, "seed": seed, "head": h[0]["digest"], "edit": e[0]["digest"],
                "identical": h[0]["digest"] == e[0]["digest"]}

    # ----- 8. side effects
    def side_effects_preflight(self, spec_name: str | None = None, text: bool = False, designs: bool = True):
        """Fix-queue row 40: before any target run, every statistic, target, evaluator readout and known-answer design
        whose code calls a function edit/ changes, or reads a constant edit/ changes or the spec sets (lab/callers.py:
        static, conservative, limits stated). text=True returns the printable report."""
        CS_ = _callers()
        m = self.meta
        mods = [f[len(WMREL) + 1:] for f in m["files"] if f.startswith(WMREL + "/") and f.endswith(".py")]
        head, edit = self.dir / "head" / WMREL, self.dir / "edit" / WMREL
        ed = CS_.edits_from_trees(head, edit, mods)
        if spec_name:
            ed["constants"] = sorted(set(ed["constants"]) | set(CS_.spec_constants(m["specs"][spec_name], edit)))
        dz = None
        if designs:
            try:
                dz = CS_.compile_designs(edit, known_answers_module().SPECS)
            except Exception as e:  # the search still runs; the designs are reported as not compiled
                dz = {"evaluator:(designs)": {"error": f"{type(e).__name__}: {e}"}}
        rep = CS_.caller_search(edit, ed, modules=mods, designs=dz or {})
        rep.update({"spec": spec_name, "commit": m["commit"], "dropped": ed.get("dropped", [])})
        return CS_.format_report(rep) if text else rep

    def _print_preflight(self, spec_name, kw):
        try:
            rep = self.side_effects_preflight(spec_name)
            if not kw.get("quiet"):
                print(_callers().format_report(rep), flush=True)
            return rep
        except Exception as e:  # never silent: the run goes on, the missing guard is printed and returned
            msg = f"SIDE-EFFECT PREFLIGHT FAILED ({type(e).__name__}: {e}): read the callers by hand"
            print(msg, flush=True)
            return {"error": msg}

    def target_side_effects(self, spec_name: str, seeds=TARGET_SEEDS, readout: Readout | None = None, bands=None,
                            preflight: bool = True, **kw):
        pre = self._print_preflight(spec_name, kw) if preflight else None
        readout = readout or Readout.targets()
        self.run([self.job(readout, "head", "base", s) for s in seeds]
                 + [self.job(readout, "edit", spec_name, s) for s in seeds], **kw)
        h = {r["seed"]: r["stats"] for r in self.load(readout, "head", "base", seeds)}
        e = {r["seed"]: r["stats"] for r in self.load(readout, "edit", spec_name, seeds)}
        rep = side_effects(h, e, bands=bands if bands is not None else fit_config_bands(self.dir / "head" / WMREL))
        rep.update({"spec": spec_name, "readout": readout.as_dict(), "commit": self.meta["commit"],
                    "label": "development evidence on spent targets"})
        if pre is not None:
            rep["preflight"] = pre
        return rep

    # ----- known answers beside the targets (row 42)
    def known_answers(self, spec_name: str = "base", tree: str = "edit", seeds=None, readout: Readout | None = None,
                      **kw) -> dict:
        """The known-answer battery on one tree and spec (runs what is missing): ka_table of its records."""
        readout = readout or Readout.ka()
        seeds = list(seeds if seeds is not None else known_answers_module().SEEDS)
        self.run([self.job(readout, tree, spec_name, s) for s in seeds], **kw)
        recs = self.load(readout, tree, spec_name, seeds, strict=True)
        assert len(recs) == len(seeds), f"known-answer jobs missing: {len(recs)} of {len(seeds)}"
        out = ka_table(recs)
        out.update({"tree": tree, "spec": spec_name, "readout": readout.name, "commit": self.meta["commit"]})
        return out

    def ka_side_effects(self, spec_name: str, seeds=None, readout: Readout | None = None, preflight: bool = True,
                        **kw) -> dict:
        """Stage 2 beside target_side_effects: the battery on head/ base against edit/ with the spec, paired by seed."""
        pre = self._print_preflight(spec_name, kw) if preflight else None
        h = self.known_answers("base", "head", seeds, readout, **kw)
        e = self.known_answers(spec_name, "edit", seeds, readout, **kw)
        out = ka_compare(h, e)
        out.update({"spec": spec_name, "commit": self.meta["commit"],
                    "label": "development evidence on spent seeds"})
        if pre is not None:
            out["preflight"] = pre
        return out

    # ----- 9. export
    def export_patch(self, out_path) -> dict:
        m = self.meta
        changed = [f for f in m["files"] if m["hashes"]["head"][f] != m["hashes"]["edit"][f]]
        chunks = []
        for f in changed:
            r = subprocess.run(["diff", "-u", f"head/{f}", f"edit/{f}"], cwd=self.dir, capture_output=True, text=True)
            assert r.returncode == 1, r.stderr
            chunks.append(r.stdout.replace(f"--- head/{f}", f"--- a/{f}", 1).replace(f"+++ edit/{f}", f"+++ b/{f}", 1))
        text = "".join(chunks)
        Path(out_path).write_text(text)
        # applies to the frozen commit (head/ is a byte copy of it)?
        chk = self.dir / "patchcheck"
        subprocess.run(["rm", "-rf", str(chk)], check=True)
        subprocess.run(["cp", "-r", str(self.dir / "head"), str(chk)], check=True)
        ok = subprocess.run(["git", "apply", "--check", "--unsafe-paths", str(Path(out_path).resolve())], cwd=chk,
                            capture_output=True, text=True)
        subprocess.run(["rm", "-rf", str(chk)], check=True)
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.repo, text=True).strip()
        moved = []
        for f in changed:
            now = subprocess.run(["git", "show", f"HEAD:{f}"], cwd=self.repo, capture_output=True)
            if now.returncode or sha_bytes(now.stdout) != m["hashes"]["head"][f]:
                moved.append(f)
        return {"files": changed, "applies_to_frozen_commit": ok.returncode == 0, "frozen_commit": m["commit"],
                "repo_head": head, "moved_since_freeze": moved, "check_error": ok.stderr.strip() or None}


# ------------------------------------------------------------------------------------------------ analysis helpers
def fit_config_bands(root: Path) -> dict:
    """Each target's last-registration band from the clone's emulator/fit-config.json (run 4 scored these), keyed by
    the statistic the band is read on: a row with `readout_key` (V8E_r_value_pre's band is for
    V8E_r_value_pre_gc4) is keyed by that, so a readout holding only the row's own key gets no band for it, and the
    row is named on stderr rather than its plain key being scored on another key's band."""
    import sys
    p = Path(root) / "emulator" / "fit-config.json"
    if not p.exists():
        return {}
    rows = json.loads(p.read_text())["rows"]
    out = {}
    for k, r in rows.items():
        if not r.get("band_last_registration"):
            continue
        key = r.get("readout_key", k)
        if key != k:
            print(f"clone_lab.fit_config_bands: {k}'s band {r['band_last_registration']} is read on {key}; "
                  f"{k} itself gets NO band, and a readout without {key} cannot score the row", file=sys.stderr)
        out[key] = r["band_last_registration"]
    return out


def side_effects(head: dict, edit: dict, keys=None, bands=None) -> dict:
    """head, edit: {seed: {key: value}}, paired by seed. Per key: change in mean, head seed SD, paired SE, sign,
    bit identity, moved (|change| > head seed SD), and with a band, toward/away (distance to the band shrinks/grows)."""
    import numpy as np
    seeds = sorted(set(head) & set(edit))
    assert len(seeds) >= 2, "side effects need at least two paired seeds"
    keys = keys or sorted(set().union(*(head[s] for s in seeds)))
    bands = bands or {}
    rows = {}

    def dist(x, b):
        return max(b[0] - x, 0.0, x - b[1])
    for k in keys:
        h = np.array([np.nan if head[s].get(k) is None else head[s][k] for s in seeds], float)
        e = np.array([np.nan if edit[s].get(k) is None else edit[s][k] for s in seeds], float)
        d = e - h
        sd = float(np.nanstd(h, ddof=1))
        ch = float(np.nanmean(e) - np.nanmean(h))
        se = float(np.nanstd(d, ddof=1) / np.sqrt(np.sum(~np.isnan(d))))
        row = {"head": float(np.nanmean(h)), "edit": float(np.nanmean(e)), "change": ch, "head_seed_sd": sd,
               "paired_se": se, "sign": "+" if ch > 0 else ("-" if ch < 0 else "0"),
               "identical": bool(np.array_equal(h, e, equal_nan=True)), "moved": bool(abs(ch) > sd)}
        if k in bands and row["moved"]:
            dh, de = dist(row["head"], bands[k]), dist(row["edit"], bands[k])
            row["band"] = bands[k]
            row["band_move"] = "toward" if de < dh else ("away" if de > dh else "inside")
        rows[k] = row
    moved = [k for k, r in rows.items() if r["moved"]]
    return {"seeds": seeds, "n_keys": len(rows), "identical_keys": sum(r["identical"] for r in rows.values()),
            "moved_beyond_seed_sd": [f"{k} ({rows[k]['sign']}{', ' + rows[k]['band_move'] if 'band_move' in rows[k] else ''})"
                                     for k in moved],
            "moved_away_from_band": [k for k in moved if rows[k].get("band_move") == "away"], "rows": rows}


def _callers():
    """lab/callers.py (the caller search), loaded by path: clone_lab is imported both as lab.clone_lab and as
    clone_lab."""
    if "clone_lab_callers" not in sys.modules:
        import importlib.util
        sp = importlib.util.spec_from_file_location("clone_lab_callers", HERE / "callers.py")
        mod = importlib.util.module_from_spec(sp)
        sys.modules["clone_lab_callers"] = mod
        sp.loader.exec_module(mod)
    return sys.modules["clone_lab_callers"]


def ka_table(records) -> dict:
    """Known-answer records (one tree, one spec, any seeds) scored by known_answers.py itself: battery_table (contrast,
    the B6 rule, NOT EXPRESSIBLE where a plan logs an unread lever) and unc (P(expected sign), g's 95% interval, z
    against PUBLISHED with spread and widening), as its battery and report commands do. Per contrast: D, se, g, se_g,
    sign, verdict, expected, p_expected, z_from_published, g_published, spread, widen, basis; or NOT EXPRESSIBLE with
    its hole and next action."""
    KA = known_answers_module()
    recs = sorted(records, key=lambda r: r["seed"])
    seeds = [r["seed"] for r in recs]
    assert len(set(seeds)) == len(seeds) and len(seeds) >= 2, seeds
    holes = sorted({h for r in recs for hs in r["stats"]["holes"].values() for h in hs})
    kr = [{"seed": r["seed"], "summary": r["stats"]["summary"], "holes": holes} for r in recs]
    old = KA.load, KA.SEEDS
    KA.load, KA.SEEDS = (lambda kind, tree, name, seeds_: kr), seeds  # battery_table reads its records through these
    try:
        tab = KA.battery_table(["lab"])["lab"]
    finally:
        KA.load, KA.SEEDS = old
    out = {}
    for c in KA.CONTRASTS:
        cid = c[0]
        if cid not in tab:
            continue
        r = tab[cid]
        if r["verdict"] == "NOT EXPRESSIBLE":
            out[cid] = dict(r)
            continue
        u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED.get(cid))
        out[cid] = {**r, **u, "reported_only": cid in KA.REPORTED_ONLY}
    if "B6" in tab:
        out["B6"] = dict(tab["B6"])
    pub = "A0 (as registered before the 16 Nov source amendment)" if KA.PUBLISHED is KA.PUBLISHED_A0 else \
        "amended 16 Nov (primary-checked; diag/SOURCE-CHECKS.md)"
    return {"seeds": seeds, "contrasts": out, "published": pub, "arms": tab.get("_arms"),
            "label": "known-answer readout (row 42): a readout beside the targets, not a target class"}


def ka_compare(head: dict, edit: dict, k: float = 2.0) -> dict:
    """Two ka_tables on the same seeds: per contrast the paired change in D (edit minus head, per seed; sign at k SE,
    known_answers' 2 SE rule by default), and |z| before and after (a fall is a move toward the published size)."""
    assert head["seeds"] == edit["seeds"], (head["seeds"], edit["seeds"])
    rows = {}
    for cid, h in head["contrasts"].items():
        e = edit["contrasts"].get(cid)
        if e is None or "per_seed" not in h or "per_seed" not in e:
            continue
        if h["verdict"] == "NOT EXPRESSIBLE" or e["verdict"] == "NOT EXPRESSIBLE":
            rows[cid] = {"head": h["verdict"], "edit": e["verdict"], "change": "NOT EXPRESSIBLE on a tree"}
            continue
        ch = paired_sign([b - a for a, b in zip(h["per_seed"], e["per_seed"])], k=k)
        row = {"head_g": h["g"], "edit_g": e["g"], "head_sign": h["sign"], "edit_sign": e["sign"],
               "head_verdict": h["verdict"], "edit_verdict": e["verdict"], "change_D": ch,
               "identical": h["per_seed"] == e["per_seed"]}
        if "z_from_published" in h and "z_from_published" in e:
            row.update({"head_z": h["z_from_published"], "edit_z": e["z_from_published"],
                        "abs_z_change": abs(e["z_from_published"]) - abs(h["z_from_published"])})
        rows[cid] = row
    return {"seeds": head["seeds"], "rows": rows, "head": head, "edit": edit,
            "verdicts_changed": [c for c, r in rows.items() if r.get("head_verdict") != r.get("edit_verdict")],
            "identical": [c for c, r in rows.items() if r.get("identical")]}


def load_kept(keep, readout, tree: str, spec_name: str, seeds) -> list:
    """Kept records (a Lab's keep_dir, or a committed copy of one), in seed order; a missing seed is left out. Needs no
    scratch and no frozen clone: each record carries its spec, readout, tree hash and commit, and `readout` (a Readout
    or its name) must match the record's readout exactly when a Readout is given."""
    name = readout.name if isinstance(readout, Readout) else str(readout)
    out = []
    for s in seeds:
        p = Path(keep) / name / tree / spec_name / f"seed{s}.json"
        if p.exists():
            r = json.loads(p.read_text())
            if isinstance(readout, Readout) and canon(r.get("readout")) != canon(readout.as_dict()):
                raise StaleRecord(f"{p}: readout differs from {readout.name}'s")
            assert r.get("ok") and r["seed"] == s and r["spec_name"] == spec_name and r["tree"] == tree, p
            out.append(r)
    return out


def plant_visible(effect: float, resolution: float, k: float = 2.0) -> bool:
    """A plant is a test only if its effect exceeds k times the instrument's resolution (seed SE, or the spread the
    varied constants produce). discriminate_v1 Amendment 1: a plant at .02-.05 against a world spread of .03-.04."""
    return abs(effect) >= k * resolution


def planted_floor(lab: Lab, readout: Readout, plant_spec: str, seeds, read, want, size=None, wide_seeds=None,
                  null_seed: int = 0, **kw) -> dict:
    """The detection floor, run before anything real is read.
      read(records) -> reading (any JSON-able summary of the plant's records)
      want(reading) -> bool, the pre-registered pattern the plant must show
      size(reading) -> (effect, resolution): the plant must be visible (plant_visible) or the floor tests nothing
    Seeds widen once (wide_seeds) if the pattern fails; the null check (flags off, bit identity) is part of the pass."""
    nc = lab.null_check(readout, null_seed, **kw)
    used = list(seeds)
    lab.run([lab.job(readout, "edit", plant_spec, s) for s in used], **kw)
    rd = read(lab.load(readout, "edit", plant_spec, used))
    rec = {"null": nc, "seeds": used, "reading": rd}
    if size is not None:
        eff, res = size(rd)
        rec["plant_effect"], rec["resolution"] = eff, res
        if not plant_visible(eff, res):
            rec["verdict"] = "PLANT TOO SMALL: NOT READ"
            return rec
    if not want(rd) and wide_seeds:
        used = list(wide_seeds)
        lab.run([lab.job(readout, "edit", plant_spec, s) for s in used], **kw)
        rd = read(lab.load(readout, "edit", plant_spec, used))
        rec.update({"seeds": used, "reading": rd, "widened": True})
    rec["verdict"] = "FLOOR PASS" if (nc["identical"] and want(rd)) else "FLOOR FAIL: NOT READ"
    return rec


def paired_sign(values, k: float = 2.0) -> dict:
    """Mean, seed SE and sign called at k SE ('+', '-', '0') over per-seed values. k = 3 where several configurations
    or comparisons are judged at once (fix-queue row 37: 2 SE over 8 configurations calls a null 13% of the time)."""
    import numpy as np
    v = np.asarray(values, float)
    m = float(v.mean())
    se = float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else float("nan")
    return {"mean": m, "se": se, "k": k, "sign": "+" if m > k * se else ("-" if m < -k * se else "0"), "n": len(v)}


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if a and a[0] == "job":
        job_main(Path(a[1]), Path(a[2]))
    elif a and a[0] == "check":
        Lab(a[1]).check_hashes()
        print("clone unchanged")
    elif a and a[0] == "export-patch":
        print(json.dumps(Lab(a[1]).export_patch(a[2]), indent=1))
    else:
        raise SystemExit("usage: clone_lab.py job <lab> <jobfile> | check <lab> | export-patch <lab> <out.patch>")


if __name__ == "__main__":
    main()
