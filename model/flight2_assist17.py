"""Flight 2: a flight-1-format row cache of SPENT assist17, for G7 (the Best-LR floor rehearsed on assist17) and G6's
assist17 part (registration s8, A1.8; Amendment 3 A3.5). It builds nothing else and reads no held-out corpus.

DATA: reads `assist-longitudinal` (ASSISTments Longitudinal / 2017 competition full release, Gervet's assist17;
provider Terms of Use: research use, no redistribution) from $ASSIST_LONG (data/data-sources.json; its MD5 is checked
first). assist17 is SPENT (ATLAS). Only eight named columns are read (`FIELDS`, pandas usecols). The cache is
written under $FLIGHT2_SCRATCH only (default $FLIGHT2_SCRATCH/assist17/cache, the path flight2.G6_CACHES reads, or
$FLIGHT2_ASSIST17_CACHE); only aggregates (counts, md5s, the structure checks) are committed, in
out/flight2-assist17-cache.json.

THE BUILD is flight1_bridge06.build_rows (COPIED, marked below: its filter order, de-duplication, 10-row flag, sort,
encodings, Q, combo, first_try, first_step, opp, gap_days, and its rows.json with md5s), with assist17's columns
mapped in place of KDD's:
    learner   studentId
    item      problemId                     (one ASSISTments problem is one step)
    problem   problemId; view = the learner's visit number to the problem, in time order (KDD's Problem View)
    KC        skill (one tag per row; Q marks every tag an item carries)
    time      startTime - its minimum, in seconds
    cfa       correct (filtered to {0, 1}, as KDD's Correct First Attempt)
    hints     hintCount
    inc       max(attemptCount - 1, 0): ASSISTments moves on after a correct response, so the last attempt is taken as
              the correct one. APPROXIMATE, disclosed: it counts one too few on a problem never answered correctly. It
              is read only through flight 1's sets() and help column (hint-first = cfa 0, inc 0, hints >= 1), that
              is, by G6's E3 fits; G7's floor reads no outcome field.
    first_step  original == 1 (main problem against scaffold): the stratum the v3 port reads as `original` on
              assist17 (dry_flight.load, retention_v2 v3), in the place of KDD's first step of a problem view.
It differs from dry_flight.load (the dry run's loader) in two places, both flight 1's: duplicates are dropped on
(learner, item, time), not (learner, time), and the 10-row filter is applied after de-duplication, as a flag.

REFUSALS (flight2_loader.py's pattern): the source's MD5 must equal the registered one; the output directory must lie
under $FLIGHT2_SCRATCH and must not exist (a cache is built once); nothing is written in the repository but the
aggregate record.

    python3 flight2_assist17.py --build [--out DIR]     # the cache, once
    python3 flight2_assist17.py --check [--out DIR]     # its structure checks; writes out/flight2-assist17-cache.json
    python3 flight2_assist17.py --selftest              # refusals and a hand-checked fixture, in scratch
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE)
SCR2 = Path(os.environ.get("FLIGHT2_SCRATCH", "/tmp/flight2"))
DEFAULT_OUT = Path(os.environ.get("FLIGHT2_ASSIST17_CACHE", str(SCR2 / "assist17" / "cache")))
RECORD = HERE / "out" / "flight2-assist17-cache.json"
SOURCE_MD5 = "c85fb06232c879e57d79b0f641466e48"        # data/data-sources.json, assist-longitudinal
FIELDS = ["studentId", "problemId", "skill", "startTime", "correct", "original", "hintCount", "attemptCount"]
DAY = 86400.0
MIN_ROWS = 10


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


def md5(p: Path) -> str:
    h = hashlib.md5()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def refuse_out(out: Path):
    out = Path(out).resolve()
    if not str(out).startswith(str(SCR2.resolve()) + os.sep):
        raise SystemExit(f"REFUSED: the cache is written under $FLIGHT2_SCRATCH ({SCR2}) only, not {out}")
    if str(out).startswith(str(ROOT.resolve()) + os.sep):
        raise SystemExit("REFUSED: no row of assist17 is written in the repository")
    if out.exists():
        raise SystemExit(f"REFUSED: {out} exists (the cache is built once; move it aside first)")


def build(src: Path, out: Path, expect_md5: str = SOURCE_MD5) -> dict:
    """The cache: rows-main.npz, rows-no10.npz, rows.json (flight 1's files and fields) and load.json."""
    refuse_out(out)
    got = md5(src)
    if got != expect_md5:
        raise SystemExit(f"REFUSED: the source's MD5 is {got}, not the registered {expect_md5}")
    t0 = time.time()
    raw = pd.read_csv(src, encoding="ISO-8859-1", usecols=FIELDS, low_memory=False)
    assert sorted(raw.columns) == sorted(FIELDS)
    # ---- COPIED from flight1_bridge06.py:build_rows (its order), assist17's columns mapped (docstring) ----
    n0 = len(raw)
    cfa = pd.to_numeric(raw["correct"], errors="coerce")
    keep01 = cfa.isin([0, 1]).values
    h3_dropped = int((~keep01).sum())
    raw = raw[keep01].copy()
    raw = raw[raw["skill"].notna()]
    df = pd.DataFrame({"user": raw["studentId"].astype(str).values, "item": raw["problemId"].astype(str).values,
                       "problem": raw["problemId"].astype(str).values, "kcs": raw["skill"].astype(str).values,
                       "ts": (raw["startTime"] - raw["startTime"].min()).astype(np.int64).values,
                       "cfa": raw["correct"].astype(int).values,
                       "inc": np.maximum(raw["attemptCount"].astype(int).values - 1, 0),
                       "hints": raw["hintCount"].astype(int).values,
                       "orig": (raw["original"].astype(int).values == 1),
                       "file_order": raw.index.values.astype(np.int64)})
    del raw
    df = df.drop_duplicates(["user", "item", "ts"])
    n_u = df.groupby("user")["user"].transform("size").values
    df["keep10"] = n_u >= MIN_ROWS
    df = df.sort_values(["user", "ts", "file_order"], kind="stable").reset_index(drop=True)
    # NEW (assist17): KDD's Problem View, the learner's visit number to the problem in this order
    df["view"] = df.groupby(["user", "problem"], sort=False).cumcount().values + 1
    rec = {"h3_dropped_correct_not01": h3_dropped, "raw_rows": n0}
    arrs = {}
    for v, mask in (("main", df.keep10.values), ("no10", np.ones(len(df), bool))):
        d = df[mask].reset_index(drop=True)
        uid = np.unique(d.user.values, return_inverse=True)[1].astype(np.int64)
        iid = np.unique(d.item.values, return_inverse=True)[1].astype(np.int64)
        kc_names = sorted(set(d.kcs.values))
        kc_ix = {k: j for j, k in enumerate(kc_names)}
        n_items = int(iid.max()) + 1
        Q = np.zeros((n_items, len(kc_names)), np.int8)
        Q[iid, np.fromiter((kc_ix[k] for k in d.kcs.values), np.int64, len(d))] = 1
        combo_of_item = np.unique(Q, axis=0, return_inverse=True)[1].ravel()
        combo = combo_of_item[iid].astype(np.int64)
        g = pd.DataFrame({"u": uid, "i": iid, "k": combo, "t": d.ts.values})
        first_try = (g.groupby(["u", "i"], sort=False).cumcount().values == 0)
        opp = g.groupby(["u", "k"], sort=False).cumcount().values
        prev = g.groupby(["u", "k"], sort=False)["t"].shift(1).values
        gap_days = (g.t.values - prev) / DAY
        arrs[v] = dict(user_id=uid, item_id=iid, combo=combo, ts=d.ts.values.astype(np.int64),
                       cfa=d.cfa.values.astype(np.int8), inc=d.inc.values.astype(np.int16),
                       hints=d.hints.values.astype(np.int16), view1=(d.view.values == 1), first_try=first_try,
                       first_step=d.orig.values.astype(bool), opp=opp.astype(np.int64), gap_days=gap_days, Q=Q)
        rec[v] = {"rows": int(len(d)), "learners": int(uid.max()) + 1, "items": n_items, "kcs": len(kc_names),
                  "kc_combinations": int(combo_of_item.max()) + 1}
    out.mkdir(parents=True)
    for v, a in arrs.items():
        np.savez(out / f"rows-{v}.npz", **a)
    rec["md5"] = {v: hashlib.md5((out / f"rows-{v}.npz").read_bytes()).hexdigest() for v in arrs}
    (out / "rows.json").write_text(json.dumps(rec, indent=1))
    # ---- end of the copy ----
    sys.path.insert(0, str(HERE))
    import flight2
    load = {"corpus": "assist17 (spent)", "source_md5": got, "fields_read": FIELDS, "rows": rec,
            "seconds": round(time.time() - t0), "code_sha256": flight2.code_hashes(),
            "built_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (out / "load.json").write_text(json.dumps(load, indent=1))
    return load


def structure_checks(out: Path) -> dict:
    """The cache reads as flight 1's: the same arrays and dtypes; md5s as recorded; Q and combo consistent; rows in
    (learner, time) order; opp and gap_days as flight 1 computes them per (learner, KC combination); the main
    variant's learners all have 10 rows or more; flight 1's rows() and sets() and flight2_floor's frame read it; one
    floor world is planted on it; the judged all-returns context has gap rows."""
    chk = {}
    rj = json.loads((out / "rows.json").read_text())
    chk["md5s as recorded"] = all(hashlib.md5((out / f"rows-{v}.npz").read_bytes()).hexdigest() == rj["md5"][v]
                                  for v in ("main", "no10"))
    want = {"user_id": "int64", "item_id": "int64", "combo": "int64", "ts": "int64", "cfa": "int8", "inc": "int16",
            "hints": "int16", "view1": "bool", "first_try": "bool", "first_step": "bool", "opp": "int64",
            "gap_days": "float64", "Q": "int8"}
    z = np.load(out / "rows-main.npz")
    chk["flight 1's arrays and dtypes"] = sorted(z.files) == sorted(want) and all(
        str(z[k].dtype) == t for k, t in want.items())
    u, i, c, ts, Q = z["user_id"], z["item_id"], z["combo"], z["ts"], z["Q"]
    n = len(u)
    chk["every array has the main row count"] = all(len(z[k]) == n == rj["main"]["rows"] for k in want if k != "Q")
    chk["cfa in {0, 1}"] = bool(np.isin(z["cfa"], (0, 1)).all())
    chk["every item carries a KC"] = bool((Q.sum(1) >= 1).all()) and Q.shape[0] == int(i.max()) + 1
    _, inv = np.unique(Q, axis=0, return_inverse=True)
    chk["combo is the item's Q row"] = bool(np.array_equal(inv.ravel()[i], c))
    chk["rows in learner, time order"] = bool((np.diff(u) >= 0).all() and (np.diff(ts)[np.diff(u) == 0] >= 0).all())
    g = pd.DataFrame({"u": u, "k": c, "t": ts})
    chk["opp is the count per learner and combination"] = bool(np.array_equal(g.groupby(["u", "k"]).cumcount().values,
                                                                              z["opp"]))
    gd = z["gap_days"]
    chk["gap_days NaN exactly at each first opportunity"] = bool(np.array_equal(np.isnan(gd), z["opp"] == 0))
    chk["gap_days non-negative"] = bool((gd[~np.isnan(gd)] >= 0).all())
    chk["main learners all have 10 rows or more"] = bool(np.bincount(u).min() >= MIN_ROWS)
    chk["first_try where view1"] = bool((~z["view1"] | z["first_try"]).all())
    os.environ["FLIGHT1_SCRATCH"] = str(out)
    sys.path.insert(0, str(HERE))
    import flight2_floor as FL
    F, R, LB, _ = FL.libs(out)
    chk["flight 1 is bound to this cache"] = Path(F.SCR).resolve() == Path(out).resolve()
    df, _ = F.rows("main")
    S = F.sets(df)[0]
    chk["flight 1's rows() and sets() read it"] = len(df) == n and int(S["U"].sum()) > 0
    fdf, _ = FL.frame_from_arrays({k: z[k] for k in FL.STRUCT_ARRAYS})
    y, pt, _ = FL.planted(fdf, "plain", "s1001", 1001)
    chk["a floor world plants on it"] = len(y) == n and bool(np.isfinite(pt).all())
    ctx = LB.contexts(fdf)["all-returns"]
    ng = int(ctx.gap_rows.sum())
    chk["the all-returns context has gap rows"] = ng > 0
    counts = {**{v: rj[v] for v in ("main", "no10")}, "raw_rows": rj["raw_rows"],
              "h3_dropped_correct_not01": rj["h3_dropped_correct_not01"], "U_rows": int(S["U"].sum()),
              "all_returns_gap_rows": ng, "same_rows": int(ctx.same_rows.sum()),
              "gap_rows_ge_28d": int((np.nan_to_num(gd, nan=-1) >= 28).sum()),
              "hint_first_rows": int((~S["U"]).sum()), "first_step_true_share": float(z["first_step"].mean())}
    return {"checks": chk, "pass": all(chk.values()), "counts": counts, "md5": rj["md5"]}


def check(out: Path):
    sys.path.insert(0, str(HERE))
    import flight2
    if RECORD.exists():
        raise SystemExit(f"refused: {RECORD.name} exists")
    r = structure_checks(out)
    load = json.loads((out / "load.json").read_text())
    rec = {"rule": "flight2_assist17.py: a flight-1-format cache of spent assist17 for G7 and G6's assist17 part "
                   "(Amendment 3 A3.5); aggregates only", "source_md5": load["source_md5"],
           "fields_read": load["fields_read"], "cache": "$FLIGHT2_ASSIST17_CACHE (scratch)", "md5": r["md5"],
           "counts": r["counts"], "checks": r["checks"], "built_code_sha256": load["code_sha256"],
           "code_sha256": flight2.code_hashes(), "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "verdict": "ASSIST17 CACHE: PASS" if r["pass"] else "ASSIST17 CACHE: FAIL"}
    RECORD.write_text(json.dumps(rec, indent=1, default=float) + "\n")
    print(json.dumps({k: rec[k] for k in ("verdict", "md5", "counts")}, indent=1))
    return 0 if r["pass"] else 1


FIXTURE = [  # studentId, problemId, skill, startTime, correct, original, hintCount, attemptCount
    ("s1", "p1", "A", 1000, 1, 1, 0, 1), ("s1", "p2", "A", 1000 + 2 * 86400, 0, 1, 2, 0),   # gap 2 d on A
    ("s1", "p2", "A", 1000 + 2 * 86400, 0, 1, 2, 0),                                        # duplicate: dropped
    ("s1", "p3", "B", 1000 + 3 * 86400, 0, 0, 0, 3),                                        # scaffold, inc 2
    ("s1", "p9", None, 1000 + 4 * 86400, 1, 1, 0, 1),                                       # no skill: dropped
    ("s1", "p4", "A", 1000 + 5 * 86400, 2, 1, 0, 1),                                        # correct 2: H3 drop
    *[("s1", f"q{j}", "C", 2000000 + j, 1, 1, 0, 1) for j in range(8)],                    # s1: 11 rows kept
    ("s2", "p1", "A", 500, 1, 1, 0, 1), ("s2", "p1", "A", 900, 1, 1, 0, 1),               # s2: 2 rows (no10 only)
]


def selftest():
    chk = {}
    SCR2.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=str(SCR2)) as td:
        td = Path(td)
        src = td / "fixture.csv"
        cols = FIELDS
        pd.DataFrame(FIXTURE, columns=cols).assign(extraCol=7).to_csv(src, index=False)
        fm = md5(src)

        def refuses(fn):
            try:
                fn()
                return False
            except SystemExit as e:
                return str(e).startswith("REFUSED")
        chk["refuses a wrong source MD5"] = refuses(lambda: build(src, td / "c0", "0" * 32))
        chk["refuses an output outside $FLIGHT2_SCRATCH"] = refuses(lambda: build(src, Path("/tmp/x-assist17"), fm))
        chk["refuses an output in the repository"] = refuses(lambda: refuse_out(HERE / "out" / "assist17"))
        (td / "c1").mkdir()
        chk["refuses an existing output"] = refuses(lambda: build(src, td / "c1", fm))
        rec = build(src, td / "c2", fm)
        r = rec["rows"]
        chk["filters: correct not in {0,1} and no skill dropped; duplicate dropped"] = (
            r["raw_rows"] == 16 and r["h3_dropped_correct_not01"] == 1 and r["no10"]["rows"] == 13)
        chk["10-row flag: s2 only in no10"] = r["main"]["learners"] == 1 and r["no10"]["learners"] == 2 and \
            r["main"]["rows"] == 11
        z = np.load(td / "c2" / "rows-main.npz")
        chk["fields read are the eight named"] = rec["fields_read"] == FIELDS
        chk["ts from the minimum, seconds"] = int(z["ts"][0]) == 500 and int(z["ts"][1]) == 500 + 2 * 86400
        chk["gap_days 2.0 on the second A row, NaN at the first"] = bool(np.isnan(z["gap_days"][0])) and \
            float(z["gap_days"][1]) == 2.0
        chk["inc = attemptCount - 1, clipped at 0"] = list(z["inc"][:3]) == [0, 0, 2]
        chk["hints = hintCount"] = list(z["hints"][:3]) == [0, 2, 0]
        chk["first_step = original == 1"] = list(z["first_step"][:3]) == [True, True, False]
        chk["opp counts per combination"] = list(z["opp"][:3]) == [0, 1, 0] and list(z["opp"][3:6]) == [0, 1, 2]
        chk["Q one KC per item here, three KCs"] = z["Q"].shape == (11, 3) and bool((z["Q"].sum(1) == 1).all())
        chk["load.json records the source MD5 and code hashes"] = rec["source_md5"] == fm and bool(rec["code_sha256"])
        sc = structure_checks(td / "c2")
        chk["structure checks run on the fixture (array, order and count checks pass)"] = all(
            v for k, v in sc["checks"].items() if k not in ("main learners all have 10 rows or more",
                                                          "the all-returns context has gap rows"))
    ok = all(chk.values())
    print(json.dumps({"selftest": "PASS" if ok else "FAIL", "checks": chk}, indent=1))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.build:
        src = os.environ.get("ASSIST_LONG")
        if not src:
            raise SystemExit("REFUSED: set $ASSIST_LONG to the fetched, MD5-checked file")
        r = build(Path(src), Path(a.out))
        print(json.dumps({"rows": r["rows"]}, indent=1))
    if a.check:
        return check(Path(a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
