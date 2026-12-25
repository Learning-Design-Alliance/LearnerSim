"""Amendment 1: part B at full size (1,500 learners, seeds 20 to 27). Usage:
    python3 full_size.py copy DIR   # BASE runs from the known-reference study's cache
    python3 full_size.py run        # KR3 on 8 seeds, and BASE seed 20 again as the run check (resumes; JOBS)
    python3 full_size.py read       # only when all 8 seeds are in
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import run as FR

HERE, SEEDS, LEAST = FR.HERE, list(range(20, 28)), 5
CACHE, AGAIN = HERE / "cache", HERE / "cache" / "again"


def study(home=HERE):
    ST = FR.study_module()
    ST.HERE, ST.STAGE = home, {2: dict(n=1500, seeds=SEEDS, arms=["BASE", "KR3"], least=LEAST)}
    return ST


def load(arm, seed, folder=CACHE):
    return json.loads((folder / f"s2-{arm}-{seed}.json").read_text())


def one(task):
    where, arm, seed = task
    study(where).one(2, arm, seed)


def read():
    again = json.loads((AGAIN / "cache" / "s2-BASE-20.json").read_text())
    differ = [k for k, v in load("BASE", 20).items() if json.dumps(again.get(k)) != json.dumps(v)]
    if differ:
        raise SystemExit(f"RUN CHECK FAIL: BASE seed 20 run here differs from the copy on {differ}")
    got = {a: [load(a, s) for s in SEEDS] for a in ("BASE", "KR3")}
    ST, KR = study(), FR.load_module("known_reference_run", FR.KREF / "run.py")
    ST.read(2)
    f = HERE / "out" / "stage2.json"
    res = json.loads(f.read_text())
    f.unlink()
    r = res["reading"]["KR3"]
    r["lost"] = [k for k in ST.BANDS if KR.is_lost([x[k] for x in got["BASE"]], [x[k] for x in got["KR3"]], LEAST, ST.ok)]
    r["verdict"] = "FULL SIZE " + KR.targets_verdict("KR3", not r["verdict"].startswith("FLOOR FAIL"), r["leaves"], r["lost"])
    res.update(base_runs="copied from the known-reference study; seed 20 run again here and equal on every target")
    (HERE / "out" / "full-size.json").write_text(json.dumps(res, indent=1) + "\n")
    print(r["verdict"])
    for name in ("leaves", "enters", "moved", "lost"):
        print(f"  {name}: {r[name]}")
    for k in r["leaves"] + r["enters"]:
        x = r["rows"][k]
        print(f"  {k}: band {x['band']} base {x['m0']:.4f} ({x['base']}) KR3 {x['m1']:.4f} ({x['on']}) d {x['d']:+.4f} SE {x['se']:.4f}")


if __name__ == "__main__":
    if sys.argv[1] == "copy":
        CACHE.mkdir(exist_ok=True)
        for s in SEEDS:
            got = json.loads((Path(sys.argv[2]) / f"s2-BASE-{s}.json").read_text())
            assert set(got) == set(study().BANDS), s
            (CACHE / f"s2-BASE-{s}.json").write_text(json.dumps(got))
        print("copied", SEEDS)
    elif sys.argv[1] == "run":
        AGAIN.mkdir(parents=True, exist_ok=True)
        with ThreadPoolExecutor(int(os.environ.get("JOBS", "1"))) as ex:
            list(ex.map(one, [(HERE, "KR3", 20), (AGAIN, "BASE", 20)] + [(HERE, "KR3", s) for s in SEEDS[1:]]))
    else:
        read()
