#!/usr/bin/env python3
"""Three corrections to the code, in two arms: which registry targets move, does any leave its band. The plan is preregistration.md, with amendment-1.md.

    python3 study.py floor            # the leave rule on planted seeds; run before anything else
    python3 study.py run 1            # stage 1: the fast world, three arms, 15 seeds (resumes)
    python3 study.py run 2            # stage 2: full size, the base and RECALL, 8 seeds (resumes)
    python3 study.py read 1|2         # the registered reading, to out/

Each run is reduced to the registry targets as soon as it ends (held-out statistics are never kept) and saved under cache/, which git ignores.
"""
import json
import math
import os
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "checks"), str(ROOT / "model")]
import fast_tier as FT  # noqa: E402
import sealed_keys as SK  # noqa: E402
import targets as T  # noqa: E402

RECALL, SMALL = ["RECALL_SPLIT=1"], ["EXPLAIN_EACH=1", "ELIM_OWN_ONLY=1"]
ARMS = {"BASE": [], "RECALL": RECALL, "SMALL": SMALL}
STAGE = {1: dict(n=500, seeds=[s for s in FT.SD_SEEDS if s != 0], arms=list(ARMS), least=6),
         2: dict(n=1500, seeds=list(range(20, 28)), arms=["BASE", "RECALL"], least=5)}
BANDS = {k: tuple(v) for k, v in T.current().items() if not SK.is_sealed(k)}


def one(stage, arm, seed):
    out = HERE / "cache" / f"s{stage}-{arm}-{seed}.json"
    if out.exists():
        return
    tag, n = f"codecorr-s{stage}-{arm}", STAGE[stage]["n"]
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=tag, **FT.PORTABLE, OVERRIDE=",".join([f"N_LEARNERS={n}"] + ARMS[arm]))
    p = subprocess.run([sys.executable, "patterns.py", "--seed", str(seed)], cwd=ROOT / "model", env=env, capture_output=True, text=True)
    made = list((ROOT / "model" / "out").glob(f"patterns-*{tag}-seed{seed}.json"))
    if p.returncode or len(made) != 1:
        raise SystemExit(f"{tag} seed {seed}: exit {p.returncode}\n{p.stderr[-2000:]}")
    flat = FT.flat(json.loads(made[0].read_text()))
    made[0].unlink()
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({k: flat.get(k) for k in BANDS}))
    print(tag, seed, "done", flush=True)


def ok(v):
    return isinstance(v, (int, float)) and math.isfinite(v)


def mean_sd(x):
    m = sum(x) / len(x)
    return m, math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


def place(m, lo, hi, se):
    off = max(lo - m, m - hi, 0.0)
    return "IN" if off == 0 else "NEAR" if off <= 2 * se else "OUT"


def judge(base, on, lo, hi, least):
    pairs = [(a, b) for a, b in zip(base, on) if ok(a) and ok(b)]
    n = len(pairs)
    if n < least:
        return dict(n=n, base="UNREAD", on="UNREAD", moved=False, leaves=False, enters=False, lost=sum(map(ok, base)) >= least)
    m0, s0 = mean_sd([a for a, _ in pairs])
    m1, _ = mean_sd([b for _, b in pairs])
    d, sd = mean_sd([b - a for a, b in pairs])
    se, se0 = sd / math.sqrt(n), s0 / math.sqrt(n)
    t = d / se if se else (0.0 if d == 0 else math.copysign(math.inf, d))
    a, b = place(m0, lo, hi, se0), place(m1, lo, hi, se0)
    away = (m1 > hi and d > 0) or (m1 < lo and d < 0)
    back = (m0 > hi and d < 0) or (m0 < lo and d > 0)
    return dict(n=n, band=[lo, hi], m0=m0, m1=m1, s0=s0, d=d, se=se, t=t if math.isfinite(t) else None, base=a, on=b,
                moved=abs(t) >= 3.5, lost=False, leaves=a != "OUT" and b == "OUT" and away and abs(t) >= 2,
                enters=a == "OUT" and b != "OUT" and back and abs(t) >= 2)


def verdict(arm, rows, good=True):
    if not good:
        return "FLOOR FAIL: the leave rule misses its plant"
    if any(r["leaves"] for r in rows.values()):
        return f"{arm} TAKES TARGETS OUT OF BAND: refit the settings they depend on"
    if any(r["lost"] for r in rows.values()):
        return f"{arm} NOT SETTLED: a target could not be read"
    return f"{arm} KEEPS THE BAND SET: no registry target leaves its band"


def floor():
    sds = json.loads(FT.FAST_SD.read_text())["targets"]
    key = "P9_testing"
    lo, hi = BANDS[key]
    s, good = sds[key]["sd"], True
    for n, least in ((15, 6), (8, 5)):
        rng = random.Random(1)
        mid, step = (lo + hi) / 2, 4 * s / math.sqrt(n)
        noise = [rng.gauss(0, s) for _ in range(n)]
        c = sum(noise) / n
        inside = [mid + v - c for v in noise]
        small = [rng.gauss(0, s / 10) for _ in range(n)]
        outside = [hi + step + v - c + e for v, e in zip(noise, small)]
        same, leave, enter, gone = (judge(a, b, lo, hi, least) for a, b in
                                    ((inside, inside), (inside, outside), (outside, inside), (inside, [None] * n)))
        good &= (not (same["leaves"] or same["moved"] or same["lost"]) and leave["leaves"] and not leave["enters"]
                 and enter["enters"] and not enter["leaves"] and gone["lost"] and not gone["leaves"]
                 and "KEEPS" in verdict("X", {key: same}) and "OUT OF BAND" in verdict("X", {key: leave})
                 and "NOT SETTLED" in verdict("X", {key: gone}))
    print("FLOOR PASS" if good else "FLOOR FAIL: the leave rule misses its plant")
    return good


def read(stage):
    s, out = STAGE[stage], {}
    got = {a: [json.loads((HERE / "cache" / f"s{stage}-{a}-{x}.json").read_text()) for x in s["seeds"]] for a in s["arms"]}
    good = floor()
    for arm in s["arms"][1:]:
        rows = {k: judge([r[k] for r in got["BASE"]], [r[k] for r in got[arm]], lo, hi, s["least"]) for k, (lo, hi) in BANDS.items()}
        left = [k for k, r in rows.items() if r["leaves"]]
        out[arm] = dict(verdict=verdict(arm, rows, good), leaves=left, lost=[k for k, r in rows.items() if r["lost"]], enters=[k for k, r in rows.items() if r["enters"]],
                        moved=[k for k, r in rows.items() if r["moved"]], unread=[k for k, r in rows.items() if r["base"] == "UNREAD"], rows=rows)
        if arm == "RECALL":
            out[arm]["P2"] = {"IN": "P2 STAYS", "NEAR": "P2 AT ITS EDGE", "OUT": "P2 LEAVES"}.get(rows["P2_achievement"]["on"], "UNREAD")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / f"stage{stage}.json").write_text(json.dumps(dict(stage=stage, n_learners=s["n"], seeds=s["seeds"], arms={a: ARMS[a] for a in s["arms"]}, reading=out), indent=1) + "\n")
    for arm, r in out.items():
        print(arm, "|", r["verdict"], "| leaves", r["leaves"], "enters", r["enters"], "moved", r["moved"], "lost", r["lost"], "unread", r["unread"], r.get("P2", ""))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "floor":
        sys.exit(0 if floor() else 1)
    stage = int(sys.argv[2])
    if what == "run":
        with ThreadPoolExecutor(int(os.environ.get("JOBS", "4"))) as ex:
            list(ex.map(lambda a: one(stage, *a), [(a, s) for s in STAGE[stage]["seeds"] for a in STAGE[stage]["arms"]]))
    else:
        read(stage)
