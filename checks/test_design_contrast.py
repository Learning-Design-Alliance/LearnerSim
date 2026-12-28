"""Design contrasts at a run's own constants (D0056; model/evaluator/design_contrast.py).

    python3 checks/test_design_contrast.py            # everything (weekly)
    python3 checks/test_design_contrast.py --no-runs  # stops before the real units (every pull request, about a second)

Checks: the interleaving contrast is refused by name and has no spec; every design compiles to the component engine
with its arms, and its worlds exist and set constants only (a coupling world would re-assert defaults over the unit's
OVERRIDE); the statistic against its formula on constructed arms (sign, group, the tercile difference); the keys from
constructed records; and, on real units (seed 0, about 20 s each): a rerun is bit-identical, an OVERRIDE that draws
nothing (QUIT_LOG 1) leaves every arm bit-identical, an OVERRIDE that changes a constant changes the arms, an
ablation's constant is named when it replaces an OVERRIDE constant, every arm starts from one branch state, and the
mastery arm records its re-taught count. Prints pass or fail only: no simulated value is printed.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(EV))
import design_contrast as DC  # noqa: E402
import compile as C  # noqa: E402

RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def refused(fn):
    try:
        fn()
    except SystemExit as e:
        return "refused" in str(e)
    return False


# ---- refusal
check("no interleaving spec", "IL" not in DC.SPECS and "IL" not in DC.WORLDS)
check("unit refuses IL", refused(lambda: DC.unit("IL", "base", 0, tempfile.mkdtemp())))
check("wave refuses IL", refused(lambda: DC.wave(0, tempfile.mkdtemp(), designs=["IL"])))
check("no design asks for interleaved or confusable practice",
      not any(ph.get("order") == "interleaved" for s in DC.SPECS.values() for a in s["arms"] for ph in a["phases"])
      and all(s["content"]["content_confusable"] == "no" for s in DC.SPECS.values()))

# ---- specs and worlds
levers = C.load_levers()
ok = True
for d, spec in DC.SPECS.items():
    plan = C.compile_design(json.loads(json.dumps(spec)), levers)
    ok &= plan["engine"] == "component" and len(plan["arms"]) == 2 and plan["run"]["n_learners"] == DC.N
check("every design compiles to the component engine, two arms, N 400", ok)
WORDS = {"status", "note", "plain", "for", "mechanism", "off_means", "exclude_from_range"}  # read by a report or the compiler, never by a run


def constants_only(world):
    """`set`, and words about it. A field not named here counts as a switch until somebody has looked."""
    return set(world) - WORDS == {"set"}


check("every world exists and sets constants only (no coupling or clean switch)",
      all(w in levers["worlds"] and constants_only(levers["worlds"][w]) for ws in DC.WORLDS.values() for w in ws))
check("a world that also couples, switches or moves the learners is refused, and so is a field nobody has named",
      not any(constants_only({**levers["worlds"][w], field: value}) for ws in DC.WORLDS.values() for w in ws
              for field, value in (("coupling_switch", {"GC": 0}), ("switch", "no_chunks"),
                                   ("population", {"above_factor": 1.2}), ("unheard_of", 1))))
check("every contrast names arms of its design",
      all({ax, ay} <= {a["name"] for a in DC.SPECS[d]["arms"]} for _, d, ax, ay, _, _ in DC.CONTRASTS))

# ---- the statistic on constructed arms
rng = np.random.default_rng(1)
x, y = rng.normal(0.6, 0.1, 400), rng.normal(0.5, 0.1, 400)
t1 = np.arange(400) < 133
t3 = np.arange(400) >= 267
rec = {"arms": {"a": {"c": x.tolist()}, "b": {"c": y.tolist()}},
       "masks": {"t1": t1.tolist(), "t3": t3.tolist()}}
sd = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
c = DC.contrast(rec, "a", "b", "c", "all")
check("d = mean(x - y) / pooled SD", abs(c["d"] - (x - y).mean() / sd) < 1e-12 and abs(c["sd"] - sd) < 1e-12
      and abs(c["raw"] - (x - y).mean()) < 1e-12)
check("d is signed: swapping the arms flips it", DC.contrast(rec, "b", "a", "c", "all")["d"] == -c["d"])
g = DC.contrast(rec, "a", "b", "c", "t1")
check("a group reads its learners only", abs(g["d"] - DC.d_of(x[t1], y[t1])) < 1e-15)
check("the tercile difference is t3's d minus t1's",
      abs(DC.contrast(rec, "a", "b", "c", "t3-t1")["d"] - (DC.d_of(x[t3], y[t3]) - DC.d_of(x[t1], y[t1]))) < 1e-15)
check("a zero SD gives NaN, not a division error", np.isnan(DC.d_of(np.ones(5), np.ones(5))))

# ---- keys from constructed records
with tempfile.TemporaryDirectory() as tmp:
    for d, ws in DC.WORLDS.items():
        for w in ws:
            arms = {a["name"]: {o: rng.random(400).tolist() for o in DC.ARM_OUTPUTS} for a in DC.SPECS[d]["arms"]}
            for a in arms:
                arms[a]["n_retaught"] = 37 if a == "mastery" else None
            r = {"design": d, "world": w, "seed": 0, "n": 400, "masks": rec["masks"], "arms": arms,
                 "branch_hash": {a: "h" for a in arms}}
            DC.record_path(tmp, d, w, 0).write_text(json.dumps(r))
    k = DC.keys(tmp, 0)
    want = {"DC_SP_d", "DC_SP_d_space_off", "DC_SP_d_no_quitting", "DC_RP_d_no_retrieval_bonus", "DC_MG_d",
            "DC_MG_7_d", "DC_MG_d_no_quitting", "DC_WE_NOV_d", "DC_WE_REV_d", "DC_WE_REV_d_no_load", "DC_SP_raw",
            "DC_SP_sd", "DC_MG_retaught_share", "DC_MG_retaught_share_no_quitting", "DC_branch_identical",
            "DC_RP_restudy_completion", "DC_WE_worked_delayed_7_no_load"}
    check("the keys are named as documented", want <= set(k) and "DC_WE_REV_raw" not in k)
    check("no key reads the interleaving contrast", not any("IL" in a.split("_")[1] for a in k))
    check("the re-taught share is the count over N", k["DC_MG_retaught_share"] == 37 / 400)
    DC.write_keys(tmp, 0)
    check("dc-keys.json is written", (Path(tmp) / "dc-keys.json").exists())


def finish():
    failed = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(failed)} of {len(RESULTS)} passed")
    sys.exit(1 if failed else 0)


if "--no-runs" in sys.argv[1:]:
    print("stopped before the real units (--no-runs)")
    finish()


# ---- real units
def run_unit(design, world, out, override=""):
    env = {**os.environ, "OVERRIDE": override}
    p = subprocess.run([sys.executable, str(EV / "design_contrast.py"), "unit", design, world, "0", "--out", str(out)],
                       env=env, capture_output=True, text=True)
    if p.returncode:
        return None
    return json.loads(DC.record_path(out, design, world, 0).read_text())


with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    a = run_unit("RP", "base", t / "a")
    b = run_unit("RP", "base", t / "b")
    q = run_unit("RP", "base", t / "q", "QUIT_LOG=1")
    h = run_unit("RP", "base", t / "h", "KC_HALF=97.5")
    m = run_unit("MG", "no_quitting", t / "m", "Q0=-1.0")
    ran = all(r is not None for r in (a, b, q, h, m))
    check("five real units run", ran)
    if ran:
        check("a rerun is bit-identical", a["arms"] == b["arms"] and a["masks"] == b["masks"])
        check("an OVERRIDE that draws nothing (QUIT_LOG 1) leaves every arm bit-identical", q["arms"] == a["arms"])
        check("an OVERRIDE that changes a constant (KC_HALF) changes the arms", h["arms"] != a["arms"])
        check("the ablation's constant is named where it replaces an OVERRIDE constant",
              m["override_shadowed"] == ["Q0"] and a["override_shadowed"] == [] and h["override_shadowed"] == [])
        check("every arm starts from one branch state",
              all(len(set(r["branch_hash"].values())) == 1 for r in (a, h, m)))
        check("the mastery arm records its re-taught count, the control arm none",
              isinstance(m["arms"]["mastery"]["n_retaught"], int) and m["arms"]["control"]["n_retaught"] is None)

finish()
