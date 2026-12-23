"""
FAM_HALF_X 1 against 3 on the release base, at full size (D0087). DEVELOPMENT EVIDENCE ON SPENT SEEDS: it cannot choose
between the two values, which is the maintainer's decision (D0087); it can stop the change. This docstring is the rule. It
was committed before any run of this script. Seen before it was written: one fast-tier run (500 learners, seed 0) at 1,
in which every plant was found and 15 of 16 fast targets were in band, with P13_summer_loss a near miss (.3515 against an
upper edge of .35). D0023 asks for a full-size reading of a near miss before a base with one is adopted.

ARMS, paired by seed, every other setting the release base's: fam3 (FAM_HALF_X 3, the base before D0087) and fam1 (1).

  full  patterns.py at 1,500 learners, seeds 0-7, with the fast tier's own run settings. Read: every target with a
        numeric band. Held-out statistics (checks/sealed_keys.py) are never stored or printed, and KPa_diff,
        H1_bottom, H1_top and G1R_map are left out by name.
        STOP if P13_summer_loss's mean over the seeds at 1 is outside its band, or if any other target's mean is in
        band at 3 and outside at 1. Otherwise "NO TARGET LEAVES ITS BAND". A target that comes into band is listed and is
        not a reason for the change.
  ka    the known-answer battery (lab/clone_lab.py Readout.ka(), 400 learners), seeds 0-5: each contrast's verdict at 3 and
        at 1, and its paired change. Reported; a PASS at 3 that is not one at 1 is named in D0087.
  eval  the evaluator's five example designs (evaluator/designs/), base world only, their own seeds 0-2: for each
        comparison, its size at 3 and at 1. Reported. evaluator/out/ is not rewritten.

A change "shows" when its mean over the seeds is more than 2 seed SEs from 0. Sizes are in SDs of the fam3 seed values.
MORE SEEDS (--more), added after the readings above were seen, because two known answers (B2, B6_reversal) read PASS at 3 and
"no effect" at 1 and the worked-example design's advantage halved: the battery on seeds 6-11 and 13-16, and designs b and c
on seeds 3-8. It repeats the comparison on seeds the first reading did not use; the two are not pooled.

Rounded once, from the unrounded means. Every job is saved as it ends and a relaunch skips it.

    FAM1_SCRATCH=<dir> python3 diag/fam_half_1.py full|ka|eval [--workers 4]
    FAM1_SCRATCH=<dir> python3 diag/fam_half_1.py report          # out/fam-half-1/result.json
    ... ka|eval|report --more                                     # out/fam-half-1/more-seeds.json
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path[:0] = [str(WM), str(WM.parent / "checks")]
import release_base as RB  # noqa: E402
import fast_tier as FT  # noqa: E402
import sealed_keys as SK  # noqa: E402

OUT = WM / "out" / "fam-half-1" / "result.json"
ARMS = {"fam3": 3.0, "fam1": 1.0}
FULL_SEEDS, KA_SEEDS, EVAL_SEEDS = range(8), range(6), range(3)
LEFT_OUT = {"KPa_diff", "H1_bottom", "H1_top", "G1R_map"}
KA_FILE = "ka.json"
DESIGNS = sorted(p.stem for p in (WM / "evaluator" / "designs").glob("*.yaml"))


def scratch() -> Path:
    p = Path(os.environ["FAM1_SCRATCH"])
    p.mkdir(parents=True, exist_ok=True)
    return p


def save(f: Path, d) -> None:
    f.parent.mkdir(parents=True, exist_ok=True)
    f.with_suffix(".tmp").write_text(json.dumps(d))
    f.with_suffix(".tmp").replace(f)


def bands() -> dict:
    import targets as T
    return {k: v for k, v in T.current().items() if not SK.is_sealed(k) and k not in LEFT_OUT
            and isinstance(v, (tuple, list)) and all(isinstance(x, (int, float)) for x in v)}


def full(workers: int) -> None:
    FT.N = 1500
    keys = list(bands())

    def one(job):
        arm, s = job
        f = scratch() / "full" / f"{arm}-seed{s}.json"
        if f.exists():
            return
        fl = FT.flat(FT.run(f"fam1-{arm}", [f"FAM_HALF_X={ARMS[arm]}"], s))
        (WM / "out" / f"patterns-v7k-ee-fasttier-fam1-{arm}-seed{s}.json").unlink()  # it holds held-out statistics
        save(f, {k: fl.get(k) for k in keys})
        print("done", arm, s, flush=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, [(a, s) for s in FULL_SEEDS for a in ARMS]))


def ka(workers: int) -> None:
    from lab.clone_lab import Lab, Readout, ka_compare
    lab = Lab(scratch() / "lab", keep=False)
    if not lab.meta_path.exists():
        lab.freeze()
    t = {}
    for arm, v in ARMS.items():
        lab.add_spec(arm, {"set": {"FAM_HALF_X": v}})
        t[arm] = lab.known_answers(arm, "edit", list(KA_SEEDS), Readout.ka(), workers=workers)
    save(scratch() / KA_FILE, ka_compare(t["fam3"], t["fam1"]))


def eval_job(design: str, arm: str, s: int) -> None:
    sys.path.insert(0, str(WM / "evaluator"))
    os.environ["OVERRIDE"] = f"FAM_HALF_X={ARMS[arm]}"
    import evaluate as E
    E.RUNS = scratch() / "eval" / arm
    E.job(WM / "evaluator" / "designs" / f"{design}.yaml", "base", s)
    import world as W
    assert W.FAM_HALF_X == ARMS[arm]


def evaluator(workers: int) -> None:
    def one(job):
        d, arm, s = job
        if not (scratch() / "eval" / arm / d / f"base-seed{s}.json").exists():
            subprocess.run([sys.executable, __file__, "eval-job", d, arm, str(s)], check=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, [(d, a, s) for d in DESIGNS for a in ARMS for s in EVAL_SEEDS]))


def paired(a: list, b: list) -> dict | None:
    """b minus a by seed: means, change, its SE, whether it shows, and its size in SDs of a."""
    ok = [(x, y) for x, y in zip(a, b) if all(isinstance(v, (int, float)) and math.isfinite(v) for v in (x, y))]
    if len(ok) < 3:
        return None

    def ms(v):
        m = sum(v) / len(v)
        return m, math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    (ma, sa), (mb, _), (md, sd) = ms([x for x, _ in ok]), ms([y for _, y in ok]), ms([y - x for x, y in ok])
    se = sd / math.sqrt(len(ok))
    return {"at_3": ma, "at_1": mb, "change": md, "se": se, "n": len(ok), "shows": abs(md) > 2 * se,
            "change_in_seed_sds": md / sa if sa else None}


def report() -> None:
    r = {"rule": "model/diag/fam_half_1.py, docstring", "label": "development evidence on spent seeds",
         "release_base_digest": FT.read_digest(), "full": {}, "known_answers": {}, "evaluator": {}}
    if FULL_SEEDS:
        report_full(r)
    c = json.loads((scratch() / KA_FILE).read_text())
    r["known_answers"] = {k: {x: v.get(x) for x in ("head_verdict", "edit_verdict", "head_g", "edit_g", "change_D")}
                          for k, v in c["rows"].items()}
    sys.path.insert(0, str(WM / "evaluator"))
    import compile as C
    import numpy as np
    for d in DESIGNS:
        plan = C.compile_design(C.load_spec(WM / "evaluator" / "designs" / f"{d}.yaml"), C.load_levers())
        v = {a: [json.loads((scratch() / "eval" / a / d / f"base-seed{s}.json").read_text()) for s in EVAL_SEEDS]
             for a in ARMS}
        ref, rows = plan["reference"], {}

        def val(q, arm, o):
            m = np.asarray(q["masks"]["subset"], bool)
            y = np.asarray(q["arms"][arm][o], float)[m]
            if arm != ref:
                y = y - np.asarray(q["arms"][ref][o], float)[m]
            return float(np.nanmean(y)) if np.isfinite(y).any() else None
        for arm in (x["name"] for x in plan["arms"]):
            for o in v["fam3"][0]["arms"][arm]:
                p = paired([val(q, arm, o) for q in v["fam3"]], [val(q, arm, o) for q in v["fam1"]])
                if p:
                    rows[f"{arm}{'' if arm == ref else ' minus ' + str(ref)}: {o}"] = p
        r["evaluator"][d] = rows
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(r, indent=1) + "\n")
    print(r.get("verdict", ""), "| left:", r.get("left_band"), "| came in:", r.get("came_into_band"))


def report_full(r: dict) -> None:
    runs = {a: [json.loads((scratch() / "full" / f"{a}-seed{s}.json").read_text()) for s in FULL_SEEDS] for a in ARMS}
    left, came, unread = [], [], []
    for k, (lo, hi) in bands().items():
        p = paired([x[k] for x in runs["fam3"]], [x[k] for x in runs["fam1"]])
        if p is None:
            unread.append(k)
            continue
        i3, i1 = lo <= p["at_3"] <= hi, lo <= p["at_1"] <= hi
        r["full"][k] = {**p, "band": [lo, hi], "in_band_at_3": i3, "in_band_at_1": i1}
        left += [k] if i3 and not i1 else []
        came += [k] if i1 and not i3 else []
    p13 = r["full"]["P13_summer_loss"]["in_band_at_1"]
    r["verdict"] = "NO TARGET LEAVES ITS BAND" if p13 and not left else "STOP"
    r["left_band"], r["came_into_band"], r["not_computed"] = left, came, unread


if __name__ == "__main__":
    if sys.argv[1] == "eval-job":
        eval_job(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        ap = argparse.ArgumentParser()
        ap.add_argument("stage", choices=["full", "ka", "eval", "report"])
        ap.add_argument("--workers", type=int, default=4)
        ap.add_argument("--more", action="store_true", help="the later seeds (docstring, MORE SEEDS)")
        a = ap.parse_args()
        if a.more:
            assert a.stage != "full"
            FULL_SEEDS, KA_SEEDS, EVAL_SEEDS = (), (6, 7, 8, 9, 10, 11, 13, 14, 15, 16), range(3, 9)
            KA_FILE, OUT, DESIGNS = "ka-more.json", OUT.with_name("more-seeds.json"), DESIGNS[1:3]
        assert RB.WORLD_DEFAULTS_ARE_REL
        {"full": full, "ka": ka, "eval": evaluator, "report": lambda _: report()}[a.stage](a.workers)
