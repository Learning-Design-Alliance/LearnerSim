"""
Design contrasts at a run's own constants (D0056): paired arms on branches of one warm world, read as the paired
standardised difference, for a search wave that runs them beside each main run. DESCRIPTIVE SIMULATION ON SPENT
DEVELOPMENT SEEDS; it scores nothing and sets no band.

A design contrast compares two designs on the same learners: each arm runs on its own branch of one warm world
(evaluate.run_component), so the arms share learners, history and the random state at the branch point, and the
contrast's seed noise is small. The search programme proposed them as a family of history-matching targets and read
them on the release base outside this repository; this module is that reading, moved here so that a search unit can
run the same designs at its own constants and seed.

THE WAVE OPTION. `wave --seed S --out DIR` runs, after a unit's main run and in processes of its own, the designs below
at the constants in the environment's OVERRIDE (the unit's, applied when world.py is imported) and the unit's seed,
each in its base world and the ablation worlds read beside it. Every (design, world) is one process (evaluate.install
must run before world is imported, and an ablation sets constants before build); each writes its record to DIR as it
finishes, and a relaunch skips the records already there, so a killed run loses at most the one in flight (about a
minute at N 400). Then `DIR/dc-keys.json` holds the keys.

    DC-SP   practice spacing, one skill: 12 retrievals on day 1 (massed) against 4 a day on days 1-3 (distributed);
            distributed - massed, 7 days after day 3. Worlds: base, space_off, no_quitting.
    DC-RP   retrieval practice against restudy, two skills: 12 retrievals or 12 restudies per skill on day 0;
            retrieval - restudy, 7 days later. Worlds: base, no_retrieval_bonus.
    DC-MG   mastery-gated correctives, two skills: day 0 teach and 6 retrievals per skill, day 1 a formative set of 4
            per skill, day 2 4 per skill for everyone, with every learner below MG_CRIT on the formative set re-taught
            first (the curriculum's lesson path, workarounds.lesson) in the mastery arm and no re-teaching in the
            control arm; mastery - control at the end of day 2 (DC-MG) and 7 days later (DC-MG-7). The share re-taught
            is read beside it: a gate that re-teaches almost everyone does not select. Worlds: base, no_quitting.
    DC-WE   worked examples against problem solving, two skills, 4 attempts per skill on days 0-3 (worked: every
            attempt assisted); 7 days after day 3, worked - problem solving in the bottom tercile of maths level at the
            start (WE_NOV), and the top tercile's d minus the bottom's (WE_REV). Worlds: base, no_load.

Every design is a mathematics class aged 8-11 at grade, N 400, a teaching lesson on day 0 and checks of 40
constructed-response items on the targets (evaluate.run_arm). The worlds are levers.yaml's; an ablation's constants
are set over the unit's OVERRIDE (that is the ablation), and the record names each OVERRIDE constant an ablation or the
design's N replaced. Every other OVERRIDE constant is asserted to hold in the built world's module.

REFUSED: the interleaving contrast (blocked against interleaved practice of three confusable skills). Its estimand and
source are those of a held-out statistic (checks/sealed-keys.json, D0047), which only the programme's stage 5 computes;
this module has no spec for it and `unit` and `wave` refuse it by name.

THE STATISTIC (per seed, so per unit). For contrast X - Y on a check in group G: D = mean over learners in G of
(X - Y), sd = the pooled SD of X and Y over those learners (each with ddof 1), d = D / sd. Keys, with the world as a
suffix outside base (`DC_SP_d_space_off`):
    DC_<C>_d, DC_<C>_raw (D), DC_<C>_sd                     C in SP, RP, MG, MG_7, WE_NOV (DC_WE_REV_d alone)
    DC_<design>_<arm>_<output>                               the arm's mean of immediate, delayed_7,
                                                             practice_accuracy and completion (NaN-skipping)
    DC_MG_retaught_share                                     learners re-taught in the mastery arm / N
    DC_branch_identical                                      every arm of every unit started from one state (hash)
The reading across seeds (a t interval over a point's seeds), the bands and the verdicts are the search's.

    python3 design_contrast.py wave --seed S --out DIR [--workers 1]   # the wave option (environment's OVERRIDE)
    python3 design_contrast.py unit <design> <world> <seed> --out DIR  # one (design, world), what wave launches
    python3 design_contrast.py keys --seed S --out DIR                 # dc-keys.json from the records on disk
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
N = 400
MG_CRIT = 0.75
REFUSED = {"IL": "the interleaving contrast's estimand and source are a held-out statistic's (D0047); "
                 "only stage 5 computes it, so this module has no spec for it"}

POP = {"age_years": [8, 11], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English",
       "prior_attainment": "mixed", "content_vs_grade": "at", "prior_spread": "unknown", "cohort_size": "large",
       "ell_share": "unknown", "delayed_checks_planned": "yes", "sequencing_control": "system",
       "feedback_available": "immediate", "motivation_orientation": "unknown", "stakes": "low", "goal_horizon": "months",
       "anxiety": "unknown", "self_efficacy": "unknown", "reading_level": "unknown"}
L0 = {"name": "Teach", "activity": "lesson", "sessions": [0]}


def _spec(name, arms, end_day, delayed, skills=2):
    return {"name": f"dc-{name}", "title": name, "population": dict(POP),
            "content": {"skills": skills, "items_per_skill": 20, "content_type": "procedures",
                        "content_confusable": "no", "element_interactivity": "low", "format": "cr"},
            "arms": arms, "checks": {"end_day": end_day, "delayed_days": delayed},
            "outputs": ["immediate", "delayed_7", "practice_accuracy", "completion"],
            "run": {"n_learners": N, "seeds": [0]}}


def _arm(name, phases, ref=False):
    return {"name": name, **({"reference": True} if ref else {}), "phases": phases}


def _ph(name, act, days, n, **kw):
    return {"name": name, "activity": act, "sessions": days, "attempts_per_skill": n, **kw}


SPECS = {
    "SP": _spec("SP-bne3", [
        _arm("massed", [L0, _ph("Massed", "retrieval", [1], 12)], ref=True),
        _arm("distributed", [L0, _ph("Distributed", "retrieval", [1, 2, 3], 4)])], 3, [7], skills=1),
    "MG": _spec("MG-lfm", [
        _arm("control", [L0, _ph("Practice", "retrieval", [0], 6), _ph("Formative", "retrieval", [1], 4),
                         _ph("Practice2", "retrieval", [2], 4)], ref=True),
        _arm("mastery", [L0, _ph("Practice", "retrieval", [0], 6), _ph("Formative", "retrieval", [1], 4),
                         _ph("Correctives", "retrieval", [2], 4)])], 2, [7]),
    "RP": _spec("RP-b1", [
        _arm("retrieval", [L0, _ph("Retrieve", "retrieval", [0], 12)], ref=True),
        _arm("restudy", [L0, _ph("Restudy", "restudy", [0], 12)])], 0, [7]),
    "WE": _spec("WE-b6", [
        _arm("problem_solving", [L0, _ph("Problems", "problem_solving", [0, 1, 2, 3], 4)], ref=True),
        _arm("worked", [L0, _ph("Worked", "worked_example", [0, 1, 2, 3], 4, assist_share=1.0)])], 3, [7]),
}
WORLDS = {"SP": ("base", "space_off", "no_quitting"), "MG": ("base", "no_quitting"), "RP": ("base", "no_retrieval_bonus"),
          "WE": ("base", "no_load")}
# (key stem, (design, arm X), (design, arm Y), check, group): X - Y
CONTRASTS = [
    ("SP", "SP", "distributed", "massed", "delayed_7", "all"),
    ("RP", "RP", "retrieval", "restudy", "delayed_7", "all"),
    ("MG", "MG", "mastery", "control", "immediate", "all"),
    ("MG_7", "MG", "mastery", "control", "delayed_7", "all"),
    ("WE_NOV", "WE", "worked", "problem_solving", "delayed_7", "t1"),
    ("WE_REV", "WE", "worked", "problem_solving", "delayed_7", "t3-t1"),
]
ARM_OUTPUTS = ("immediate", "delayed_7", "practice_accuracy", "completion")


def refuse(design):
    if design in REFUSED:
        raise SystemExit(f"design {design!r} refused: {REFUSED[design]}")
    if design not in SPECS:
        raise SystemExit(f"design {design!r} is not one of {sorted(SPECS)}")


def record_path(out, design, world, seed) -> Path:
    return Path(out) / f"{design}-{world}-seed{int(seed)}.json"


def override_pairs(env=None) -> dict:
    """The unprefixed OVERRIDE constants (world.py's apply_overrides reads the same string)."""
    s = (os.environ if env is None else env).get("OVERRIDE", "")
    return dict(p.split("=", 1) for p in filter(None, s.split(",")) if "." not in p.split("=", 1)[0])


# ------------------------------------------------------------------------------------------------ one (design, world)
def unit(design, world, seed, out):
    refuse(design)
    seed = int(seed)
    assert world in WORLDS[design], f"world {world!r} is not read for {design} ({WORLDS[design]})"
    path = record_path(out, design, world, seed)
    if path.exists():
        return
    sys.path.insert(0, str(HERE.parent))
    sys.path.insert(0, str(HERE))
    import compile as C
    import evaluate as E
    assert seed in E.SPENT_SEEDS, f"seed {seed} is not a spent development seed"
    import workarounds as WA
    levers = C.load_levers()
    plan = C.compile_design(copy.deepcopy(SPECS[design]), levers)
    assert plan["engine"] == "component", plan["engine"]

    # The OVERRIDE constants hold after install, except those the ablation or the design's N replaces.
    ov = override_pairs()
    shadowed = sorted(k for k in ov if k in (levers["worlds"][world].get("set") or {}) or k == "N_LEARNERS")
    orig_install = E.install

    def install(*a, **k):
        W = orig_install(*a, **k)
        for name, val in ov.items():
            if name in shadowed:
                continue
            old = getattr(W, name)
            want = (val in ("1", "True", "true")) if isinstance(old, bool) else type(old)(val)
            assert getattr(W, name) == want, f"OVERRIDE {name} did not hold in the built world"
        return W
    E.install = install

    # Mastery correctives: "Formative" records each learner's accuracy in its block; "Correctives" re-teaches every
    # learner below MG_CRIT (the curriculum's lesson path) before its block. Other phases are the evaluator's.
    store = {}
    orig_practice = E.practice

    def practice(W, b, op, targets, tau, acc, hrng, hi, gslot):
        ph = op.get("phase")
        if ph == "Correctives":
            p = store[id(b)]
            low = np.flatnonzero(~(p >= MG_CRIT))
            store[(id(b), "n_retaught")] = int(len(low))
            if len(low):
                WA.lesson(W, b, low, targets)
        if ph == "Formative":
            c0, a0 = acc["corr"].copy(), acc["att"].copy()
            r = orig_practice(W, b, op, targets, tau, acc, hrng, hi, gslot)
            with np.errstate(invalid="ignore", divide="ignore"):
                store[id(b)] = (acc["corr"] - c0) / (acc["att"] - a0)
            return r
        return orig_practice(W, b, op, targets, tau, acc, hrng, hi, gslot)
    E.practice = practice

    # The arms' target theta at the branch point, hashed: every arm must start from the same state.
    orig_arm = E.run_arm
    starts = {}

    def run_arm(W, b, arm, plan_, targets, seed_):
        starts[arm["name"]] = hashlib.sha256(np.ascontiguousarray(b.theta[:, targets]).tobytes()).hexdigest()[:16]
        r = orig_arm(W, b, arm, plan_, targets, seed_)
        r["n_retaught"] = store.get((id(b), "n_retaught"))
        return r
    E.run_arm = run_arm

    t0 = time.time()
    r = E.run_component(plan, world, seed, levers)
    import resource
    keep = ("immediate", "delayed_7", "practice_accuracy", "completion", "n_retaught")
    rec = {"design": design, "world": world, "seed": seed, "n": N, "harness": WA.HARNESS,
           "override": os.environ.get("OVERRIDE", ""), "override_shadowed": shadowed,
           "seconds": round(time.time() - t0, 1),
           "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1),
           "branch_hash": starts, "masks": r["masks"],
           "arms": {a: {k: v for k, v in o.items() if k in keep} for a, o in r["arms"].items()}}
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec) + "\n")
    tmp.rename(path)
    print(f"{design} {world} seed {seed}: {rec['seconds']} s", flush=True)


# ------------------------------------------------------------------------------------------------ the statistic
def d_of(x, y):
    sd = np.sqrt((np.var(x, ddof=1) + np.var(y, ddof=1)) / 2)
    return float(np.mean(x - y) / sd) if sd > 0 else float("nan")


def contrast(rec, ax, ay, check, group) -> dict:
    """d, raw (D) and sd of arm ax - arm ay on one record's check, in a group (see the module docstring)."""
    x, y = np.asarray(rec["arms"][ax][check], float), np.asarray(rec["arms"][ay][check], float)
    m = rec["masks"]
    if group == "t3-t1":
        t1, t3 = np.asarray(m["t1"], bool), np.asarray(m["t3"], bool)
        return {"d": d_of(x[t3], y[t3]) - d_of(x[t1], y[t1])}
    if group != "all":
        g = np.asarray(m[group], bool)
        x, y = x[g], y[g]
    return {"d": d_of(x, y), "raw": float(np.mean(x - y)),
            "sd": float(np.sqrt((np.var(x, ddof=1) + np.var(y, ddof=1)) / 2))}


def keys(out, seed) -> dict:
    """The keys of one seed's records (all of them must be on disk)."""
    recs = {}
    for d, ws in WORLDS.items():
        for w in ws:
            p = record_path(out, d, w, seed)
            if not p.exists():
                raise SystemExit(f"{p.name} missing: run `wave` first")
            recs[(d, w)] = json.loads(p.read_text())
    k = {}
    for stem, d, ax, ay, check, group in CONTRASTS:
        for w in WORLDS[d]:
            sfx = "" if w == "base" else f"_{w}"
            for stat, v in contrast(recs[(d, w)], ax, ay, check, group).items():
                k[f"DC_{stem}_{stat}{sfx}"] = v
    for (d, w), r in recs.items():
        sfx = "" if w == "base" else f"_{w}"
        for a, o in r["arms"].items():
            for out_k in ARM_OUTPUTS:
                if out_k in o:
                    v = np.asarray(o[out_k], float)
                    k[f"DC_{d}_{a}_{out_k}{sfx}"] = float(np.nanmean(v)) if np.isfinite(v).any() else float("nan")
        if d == "MG":
            k[f"DC_MG_retaught_share{sfx}"] = r["arms"]["mastery"]["n_retaught"] / r["n"]
    k["DC_branch_identical"] = all(len(set(r["branch_hash"].values())) == 1 for r in recs.values())
    return k


def write_keys(out, seed) -> Path:
    k = keys(out, seed)
    p = Path(out) / "dc-keys.json"
    p.write_text(json.dumps({"seed": int(seed), "n": N, "override": os.environ.get("OVERRIDE", ""),
                             "keys": {a: (None if isinstance(v, float) and math.isnan(v) else v)
                                      for a, v in k.items()}}, indent=1) + "\n")
    return p


# ------------------------------------------------------------------------------------------------ the wave option
def wave(seed, out, workers=1, designs=None):
    """Every (design, world) for one seed, each in its own process with this process's environment (so the unit's
    OVERRIDE), skipping records on disk; then dc-keys.json. Exit 1 if any process failed."""
    designs = list(designs or SPECS)
    for d in designs:
        refuse(d)
    out = Path(out)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    todo = [(d, w) for d in designs for w in WORLDS[d] if not record_path(out, d, w, seed).exists()]
    live, failed = [], []
    while todo or live:
        while todo and len(live) < workers:
            d, w = todo.pop(0)
            log = open(out / "logs" / f"{d}-{w}-seed{int(seed)}.txt", "w")
            live.append((subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "unit", d, w, str(seed),
                                           "--out", str(out)], stdout=log, stderr=subprocess.STDOUT), d, w, log))
        time.sleep(0.5)
        for item in list(live):
            p, d, w, log = item
            if p.poll() is not None:
                live.remove(item)
                log.close()
                if p.returncode:
                    failed.append((d, w))
    if failed:
        raise SystemExit(f"failed: {failed} (see {out / 'logs'})")
    if set(designs) == set(SPECS):
        write_keys(out, seed)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.strip().split("\n\n")[0])
    ap.add_argument("cmd", choices=["wave", "unit", "keys"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args(argv)
    if a.cmd == "unit":
        unit(*a.args, out=a.out)
    elif a.cmd == "wave":
        wave(a.seed, a.out, a.workers, a.args or None)
    else:
        write_keys(a.out, a.seed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
