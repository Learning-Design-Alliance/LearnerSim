"""Flight 2's loader (registration s3, A1.12): KDD Cup Algebra I 2006-07 HALF B into flight 1's row cache, behind flight
2's gate; a `--rehearse` mode on spent half A that writes only to scratch; and the STRUCTURE-ONLY cache (six guarded
non-outcome fields) that the pre-RUN-OPEN Best-LR floor (flight2_floor.py) reads.

DATA:
  kddcup2010-algebra0607  Algebra I 2006-07 train ($KDD_ALGEBRA0607; DataShop ds4524 terms, research use, no
                          redistribution). Half A is SPENT (the re-flight); half B is flight 2's corpus,
                          HELD OUT: its outcome fields are read only by `load(keep="B")`, which refuses unless
                          flight2.run_open() holds and the registration passed is the one it found, carrying the line
                          `Half B may be opened: yes`. Nothing in this module has read a half-B outcome.
                          `structure(half="B")` reads only the six guarded fields (A1.10 m9) and refuses until
                          the independent code check (G2) is committed; it has not been run.
  kddcup2010-bridge06     Bridge to Algebra 2006-07 train ($KDD_BRIDGE06; same terms), SPENT by flight 1: H0 runs the
                          loader here with --keep all (registration s4.1), no gate.
Raw rows stay on scratch; every cache this writes is scratch ($FLIGHT2_SCRATCH).

THE SIDE FILE (Amendment 2 A2.6): in the real run (after RUN-OPEN) and in rehearse mode, `extra` writes
rows-extra.npz beside the cache: Step Duration, Error Step Duration, Corrects, the problem id and the view number per
row of rows-main.npz, from a separate pass after the cache is saved (rows-main.npz and rows-no10.npz are never
rewritten, so G4's and H0's md5 equalities cannot move), aligned row for row (rows, user_id, ts, item_id). Only the
scorer's tertiary readouts T-G, T-E and T-P read it; a failure leaves no side file and those print NOT READ (fields).

WHAT IS REUSED: reflight_loader (pinned, unedited): half, CORPORA, COMMON, OUTCOME, MIN_ROWS, OPEN_LINE's pattern,
data_path; reflight_split (v1, its SALT); reflight_halfa_structure.guard and flight1_bridge06.guard (the outcome guards).
COPIED (marked below), because reflight_loader.load refuses any half but A of a held-out corpus and its gate looks for
half A's open line: load's pass 1, its half rule, its `awk`-before-`cut` pass 2, the poison check, and its build_rows
lines. With `--keep A` in rehearse mode the cache must equal the re-flight's half-A cache byte for byte (G4), which is
what makes the copy safe; with `--keep all` on bridge06 it must equal flight 1's (H0).

MODES:
  real       --keep B, algebra0607, --registration <the reviewed registration>: the run's cache (after RUN-OPEN only).
             Half A, `all` and the poison check are refused.
  rehearse   --rehearse: algebra0607 --keep A only (spent), output under $FLIGHT2_SCRATCH/rehearse-algebra0607-A/ only;
             --keep B is refused; `--poison dropped` overwrites half B's outcome fields with POISON upstream of the drop
             (inside the shell pipeline: no half-B byte reaches Python) and must leave the cache identical;
             `--poison kept1` is the negative control and must make the load fail or differ.
  spent      bridge06, --keep all|A (H0 and plumbing), no gate.
  structure  --structure --half B|A: the six guarded fields only, KC filter, de-duplication, 10-row filter (variant
             main), no `correct in {0,1}` filter (it needs the outcome); arrays user_id, item_id, combo, ts, view1,
             first_try, first_step, opp, gap_days, Q, and structure.json with the counts and the guard. Half A goes to
             the rehearse folder (spent; the integrity check of s4.3a is rehearsed on it); half B needs G2.

    python3 flight2_loader.py --rehearse --keep A [--poison dropped|kept1] --out DIR   # spent half A, scratch only
    python3 flight2_loader.py --corpus bridge06 --keep all --out DIR                    # H0 (spent bridge06)
    python3 flight2_loader.py --corpus algebra0607 --keep B --out DIR --registration <file>  # after RUN-OPEN
    python3 flight2_loader.py --structure --half A|B [--out DIR]
    python3 flight2_loader.py --selftest            # refusals, guard mutation, G4 (spent half A), structure vs run cache
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

HERE = Path(__file__).resolve().parent
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from shared.paths import data_path  # noqa: E402
import reflight_loader as L  # noqa: E402
import reflight_split as RS  # noqa: E402
import reflight_halfa_structure as HS  # noqa: E402

SCR2 = Path(os.environ.get("FLIGHT2_SCRATCH", "/tmp/flight2"))
REHEARSE_ROOT = SCR2 / "rehearse-algebra0607-A"
STRUCT_B = SCR2 / "algebra0607-B" / "structure"
OPEN_LINE = "Half B may be opened: yes"
DAY = 86400.0
STRUCT_FIELDS = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time"]  # + KC column
LONG_BINS = [(1, 3), (3, 7), (7, 14), (14, 28), (28, 56), (56, float("inf"))]       # [lo, hi) for every bin (A1.10 m10)
SAME_MAX_DAYS = 1.0 / 24.0
G4_FILE = HERE / "out" / "flight2-g4-rehearsal.json"
SCRATCH_ROOT = Path(layout.scratch(''))
REFLIGHT_HALF_A = SCRATCH_ROOT / "reflight" / "algebra0607-A" / "cache"     # spent; G4's reference cache
HALF_B_STRUCTURE = HERE / "out" / "reflight-halfb-structure-algebra0607.json"



def _ids_nonempty(*files):
    """G2 m6: awk's `NR==FNR{...;next}` reads the data file as the id list when the first file is empty, and
    emits nothing; every id file must be non-empty before its pipeline runs."""
    for f in files:
        assert Path(f).exists() and Path(f).stat().st_size > 0, f"REFUSED: the id file {Path(f).name} is empty"

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)     # stderr: stdout carries the JSON reports


def half(salt, x):
    return L.half(salt, x)


# ---------------------------------------------------------------- the gate
def gate(corpus: str, keep: str, rehearse: bool, registration: str | None):
    """Every refusal of s3 and G4. Returns the mode."""
    cfg = L.CORPORA[corpus]
    if not cfg["held_out"]:
        if rehearse:
            raise SystemExit("REFUSED: --rehearse is for spent half A of algebra0607 only")
        return "spent"
    if keep == "all":
        raise SystemExit("REFUSED: algebra0607 is loaded one half at a time (--keep all is refused)")
    if rehearse:
        if keep != "A":
            raise SystemExit("REFUSED: --keep B is refused outside the real run (rehearse mode keeps spent half A only)")
        return "rehearse"
    if keep != "B":
        raise SystemExit("REFUSED: half A of algebra0607 is spent; the real run keeps half B only")
    p = Path(registration) if registration else None
    if p is None or not p.exists() or "DRAFT" in p.name or OPEN_LINE not in p.read_text().splitlines():
        raise SystemExit(f"REFUSED: half B is held out; pass flight 2's reviewed registration (a non-DRAFT file with "
                         f"the line '{OPEN_LINE}')")
    import flight2
    ok, why, reg = flight2.run_open()
    if not ok:
        raise SystemExit(f"REFUSED: half B is held out and flight2.run_open is shut ({why})")
    if reg is None or Path(reg).resolve() != p.resolve():             # G2 m8: its own wording
        raise SystemExit(f"REFUSED: half B is held out: the registration passed ({p}) is not the one run-open found "
                         f"({reg})")
    return "real"


# ---------------------------------------------------------------- shared pieces
def _header(path, cfg):
    header = L.COMMON + [cfg["kc"], cfg["opp"]]
    head = subprocess.run(["head", "-n", "1", str(path)], capture_output=True, check=True).stdout.decode(
        "utf-8").rstrip("\r\n").split("\t")
    assert head == header, f"header differs from the 19-column KDD step format: {head}"
    assert head[1] == RS.HEADER
    return head


def _pass1(path, salt, keep, out):
    """Copied from reflight_loader.py:load (pass 1: the learner column only, the half rule)."""
    t0 = time.time()
    p1 = subprocess.Popen(f"tail -n +2 {shlex.quote(str(path))} | cut -f2", shell=True, stdout=subprocess.PIPE)
    rows_per = {}
    for line in io.TextIOWrapper(p1.stdout, encoding="utf-8"):
        x = line.rstrip("\n")
        rows_per[x] = rows_per.get(x, 0) + 1
    assert p1.wait() == 0
    halves = {x: half(salt, x) for x in rows_per}
    kept = sorted(x for x, h in halves.items() if keep == "all" or h == keep)
    dropped = sorted(x for x in rows_per if x not in set(kept))
    n_kept_rows = sum(rows_per[x] for x in kept)
    p1rec = {"learners": {"A": sum(h == "A" for h in halves.values()), "B": sum(h == "B" for h in halves.values())},
             "rows": {h: sum(rows_per[x] for x in rows_per if halves[x] == h) for h in "AB"},
             "kept_learners": len(kept), "kept_rows": n_kept_rows, "dropped_learners": len(dropped),
             "seconds": round(time.time() - t0)}
    ids_file = out / "kept-ids.txt"
    ids_file.write_text("".join(x + "\n" for x in kept))
    return kept, dropped, n_kept_rows, ids_file, p1rec


def build(raw: pd.DataFrame, kc_col: str, with_outcome: bool, variants=("main", "no10"), carry=False):
    """Copied from reflight_loader.py:load ("flight 1's build_rows, line for line from here"). With with_outcome False
    (the structure-only cache) the `correct in {0,1}` filter and the cfa/inc/hints arrays are left out; every other
    line is the same, so with H3 dropping no row the structure arrays equal the run cache's.
    Amendment 5 (A5.2): with `carry` (structure-only cache only) two non-outcome fields ride through every filter and
    sort, and are written as `section` (Problem Hierarchy, coded in sorted order; its names in rj["sections"]) and
    `sst` (Step Start Time in seconds from the First Transaction Time minimum, NaN where blank); rj records that minimum
    as `t0`. Without `carry` (the run cache, H0, G4) nothing changes."""
    raw = raw.rename(columns={kc_col: "KC(SubSkills)"})
    n0 = len(raw)
    h3_dropped = None
    if with_outcome:
        cfa = pd.to_numeric(raw["Correct First Attempt"], errors="coerce")
        keep01 = cfa.isin([0, 1]).values
        h3_dropped = int((~keep01).sum())
        raw = raw[keep01].copy()
    raw = raw[raw["KC(SubSkills)"].notna()]
    ft = pd.to_datetime(raw["First Transaction Time"])
    cols = {"user": raw["Anon Student Id"].values, "item": (raw["Problem Name"] + ":" + raw["Step Name"]).values,
            "problem": raw["Problem Name"].values, "view": raw["Problem View"].astype(int).values,
            "kcs": raw["KC(SubSkills)"].values,
            "ts": ((ft - ft.min()).dt.total_seconds()).astype(np.int64).values}
    if with_outcome:
        cols.update({"cfa": raw["Correct First Attempt"].astype(int).values,
                     "inc": raw["Incorrects"].astype(int).values, "hints": raw["Hints"].astype(int).values})
    if carry:
        cols["hier"] = raw["Problem Hierarchy"].fillna("").values
        st = pd.to_datetime(raw["Step Start Time"], errors="coerce")
        cols["sst"] = ((st - ft.min()).dt.total_seconds()).values.astype(np.float64)
    cols["file_order"] = raw.index.values.astype(np.int64)
    df = pd.DataFrame(cols)
    del raw
    df = df.drop_duplicates(["user", "item", "ts"])
    n_u = df.groupby("user")["user"].transform("size").values
    df["keep10"] = n_u >= L.MIN_ROWS
    df = df.sort_values(["user", "ts", "file_order"], kind="stable").reset_index(drop=True)
    rj = {"h3_dropped_correct_not01": h3_dropped, "raw_rows": n0} if with_outcome else {"raw_rows": n0}
    if carry:
        rj["t0"] = str(ft.min())
    arrs, users_sorted_by = {}, {}
    for v, mask in (("main", df.keep10.values), ("no10", np.ones(len(df), bool))):
        if v not in variants:
            continue
        d = df[mask].reset_index(drop=True)
        users_sorted, uid = np.unique(d.user.values, return_inverse=True)
        uid = uid.astype(np.int64)
        iid = np.unique(d.item.values, return_inverse=True)[1].astype(np.int64)
        kc_names = sorted(set(k for s in pd.unique(d.kcs) for k in s.split("~~")))
        kc_ix = {k: j for j, k in enumerate(kc_names)}
        n_items = int(iid.max()) + 1
        Q = np.zeros((n_items, len(kc_names)), np.int8)
        for i_, s_ in zip(iid, d.kcs.values):
            for k in s_.split("~~"):
                Q[i_, kc_ix[k]] = 1
        combo_of_item = np.unique(Q, axis=0, return_inverse=True)[1].ravel()
        combo = combo_of_item[iid].astype(np.int64)
        g = pd.DataFrame({"u": uid, "i": iid, "p": d.problem.values, "v": d.view.values, "k": combo, "t": d.ts.values})
        first_try = (g.groupby(["u", "i"], sort=False).cumcount().values == 0)
        first_step = (g.groupby(["u", "p", "v"], sort=False).cumcount().values == 0)
        opp = g.groupby(["u", "k"], sort=False).cumcount().values
        prev = g.groupby(["u", "k"], sort=False)["t"].shift(1).values
        gap_days = (g.t.values - prev) / DAY
        if with_outcome:
            arrs[v] = dict(user_id=uid, item_id=iid, combo=combo, ts=d.ts.values.astype(np.int64),
                           cfa=d.cfa.values.astype(np.int8), inc=d.inc.values.astype(np.int16),
                           hints=d.hints.values.astype(np.int16), view1=(d.view.values == 1), first_try=first_try,
                           first_step=first_step, opp=opp.astype(np.int64), gap_days=gap_days, Q=Q)
        else:
            arrs[v] = dict(user_id=uid, item_id=iid, combo=combo, ts=d.ts.values.astype(np.int64),
                           view1=(d.view.values == 1), first_try=first_try, first_step=first_step,
                           opp=opp.astype(np.int64), gap_days=gap_days, Q=Q)
            if carry:
                names, sec = np.unique(d.hier.values.astype(str), return_inverse=True)
                arrs[v].update(section=sec.astype(np.int64), sst=d.sst.values.astype(np.float64))
                rj["sections"] = int(len(names))
        rj[v] = {"rows": int(len(d)), "learners": int(uid.max()) + 1, "items": n_items, "kcs": len(kc_names),
                 "kc_combinations": int(combo_of_item.max()) + 1}
        users_sorted_by[v] = users_sorted
    return arrs, rj, users_sorted_by


# ---------------------------------------------------------------- the run's load (and the rehearsal, and H0)
def load(corpus: str, keep: str, out: Path, poison: str | None = None, registration: str | None = None,
         rehearse: bool = False) -> dict:
    cfg = L.CORPORA[corpus]
    if poison and cfg["held_out"] and not rehearse:      # before the gate, so it is refused whatever the gate says
        raise SystemExit("REFUSED: the poison check is a rehearsal on spent half A only")
    mode = gate(corpus, keep, rehearse, registration)
    if mode == "rehearse" and REHEARSE_ROOT.resolve() not in [out.resolve(), *out.resolve().parents]:
        raise SystemExit(f"REFUSED: rehearse mode writes only under {REHEARSE_ROOT}")
    if cfg["held_out"] and not os.environ.get(cfg["env"]):     # never the registry default (auto-fetch)
        raise SystemExit(f"REFUSED: set ${cfg['env']} to the fetched, MD5-checked file")
    path = data_path(cfg["env"])
    head = _header(path, cfg)
    run_fields = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time",
                  "Correct First Attempt", "Incorrects", "Hints", cfg["kc"]]
    out.mkdir(parents=True, exist_ok=True)
    rec = {"corpus": corpus, "keep": keep, "mode": mode, "salt": cfg["salt"], "poison": poison}
    kept, dropped, n_kept_rows, ids_file, rec["pass1"] = _pass1(path, cfg["salt"], keep, out)
    log("pass 1", json.dumps(rec["pass1"]))
    # pass 2: drop, then cut, then parse (copied from reflight_loader.py:load)
    q = shlex.quote
    fields = [head.index(c) + 1 for c in run_fields]
    keep_awk = "awk -F'\\t' 'NR==FNR{k[$0]=1;next} FNR==1 || ($2 in k)'"
    if poison:
        targets = dropped if poison == "dropped" else kept[:1]
        tfile = out / f"poison-{poison}-ids.txt"
        tfile.write_text("".join(x + "\n" for x in targets))
        oix = ",".join(str(head.index(c) + 1) for c in L.OUTCOME)
        poison_awk = ("awk -F'\\t' -v OFS='\\t' -v O=" + oix + " 'BEGIN{n=split(O,a,\",\")} NR==FNR{t[$0]=1;next} "
                      "FNR>1 && ($2 in t){for(j=1;j<=n;j++) $(a[j])=\"POISON\"} {print}'")
        cmd = (f"{poison_awk} {q(str(tfile))} {q(str(path))} | {keep_awk} {q(str(ids_file))} - "
               f"| cut -f {','.join(map(str, fields))}")
        rec["poisoned_learners"] = len(targets)
    else:
        cmd = f"{keep_awk} {q(str(ids_file))} {q(str(path))} | cut -f {','.join(map(str, fields))}"
    rec["pass2_command"] = cmd.replace(str(path), "$" + cfg["env"]).replace(str(out), "$OUT")
    _ids_nonempty(ids_file, *([tfile] if poison else []))
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    raw = pd.read_csv(io.TextIOWrapper(proc.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                      keep_default_na=False, na_values=[""])
    assert proc.wait() == 0 and list(raw.columns) == run_fields, list(raw.columns)
    assert len(raw) == n_kept_rows, ("rows reaching the parser differ from pass 1's kept rows", len(raw), n_kept_rows)
    got = set(raw["Anon Student Id"].unique())
    assert got == set(kept), "learners reaching the parser differ from the kept half"
    assert not got.intersection(dropped)
    rec["pass2"] = {"rows_parsed": int(len(raw)), "learners_parsed": len(got)}
    arrs, rj, us = build(raw, cfg["kc"], True)
    del raw
    for v in arrs:
        (out / f"users-{v}.txt").write_text("".join(x + "\n" for x in us[v]))
    for v, a in arrs.items():
        np.savez(out / f"rows-{v}.npz", **a)
    rj["md5"] = {v: hashlib.md5((out / f"rows-{v}.npz").read_bytes()).hexdigest() for v in arrs}
    (out / "rows.json").write_text(json.dumps(rj, indent=1))
    rec["rows"] = rj
    if mode in ("real", "rehearse"):                 # Amendment 2 A2.6: the side file, after the cache is saved
        rec["extra"] = extra(path, cfg, head, ids_file, out, us["main"], poison=poison,
                             targets_file=(out / f"poison-{poison}-ids.txt") if poison else None)
    import flight2                                    # the loader's own closure, measured here (as the re-flight's)
    rec["unpinned_modules"] = flight2.closure()
    (out / "load.json").write_text(json.dumps(rec, indent=1))
    log("rows", json.dumps(rj))
    return rec


# ---------------------------------------------------------------- the side file (Amendment 2 A2.6)
EXTRA_FIELDS = ["Step Duration (sec)", "Error Step Duration (sec)", "Corrects"]   # + Problem Name, Problem View
EXTRA_FILE = "rows-extra.npz"
EXTRA_ARRAYS = ("dur", "edur", "corrects", "problem", "view")


def extra(path, cfg, head, ids_file, out: Path, users_main, poison=None, targets_file=None) -> dict:
    """NEW (Amendment 2 A2.6): rows-extra.npz beside the run cache, holding Step Duration, Error Step Duration,
    Corrects, the problem id and the problem view number for each row of rows-main.npz, in its order. Written only by
    load() in the real run (after RUN-OPEN: load's gate) and in rehearse mode (spent half A); never in spent mode, so
    H0 is untouched. A SEPARATE pass, after rows-main.npz and rows-no10.npz are saved: it re-reads the file through the
    same half rule (pass 1's kept-ids.txt; awk before cut; under a poison rehearsal the same poison upstream of the
    drop), rebuilds the same rows with build()'s filters in build()'s order (correct in {0,1}, KC not null,
    de-duplication on (learner, item, time), the 10-row filter, the stable sort), and requires row-for-row alignment
    with rows-main.npz (row count, user_id, ts, item_id). The cache files are never rewritten, so their md5 (G4, H0)
    cannot move. Pattern: flight2_answerability.stage_load. A failure writes no side file and returns
    {"built": False, "why": ...}; the load itself does not fail (the tertiary reads that need it print NOT READ
    (fields)); the record goes into load.json."""
    t0 = time.time()
    try:
        q = shlex.quote
        run_fields = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time",
                      "Correct First Attempt", cfg["kc"]]
        fields = sorted(run_fields + EXTRA_FIELDS, key=head.index)          # cut keeps the file's column order
        idx = ",".join(str(head.index(c) + 1) for c in fields)
        keep_awk = "awk -F'\\t' 'NR==FNR{k[$0]=1;next} FNR==1 || ($2 in k)'"
        if poison:
            oix = ",".join(str(head.index(c) + 1) for c in L.OUTCOME)
            poison_awk = ("awk -F'\\t' -v OFS='\\t' -v O=" + oix + " 'BEGIN{n=split(O,a,\",\")} NR==FNR{t[$0]=1;next} "
                          "FNR>1 && ($2 in t){for(j=1;j<=n;j++) $(a[j])=\"POISON\"} {print}'")
            cmd = (f"{poison_awk} {q(str(targets_file))} {q(str(path))} | {keep_awk} {q(str(ids_file))} - "
                   f"| cut -f {idx}")
        else:
            cmd = f"{keep_awk} {q(str(ids_file))} {q(str(path))} | cut -f {idx}"
        _ids_nonempty(ids_file, *([targets_file] if poison else []))
        proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
        raw = pd.read_csv(io.TextIOWrapper(proc.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                          keep_default_na=False, na_values=[""])
        assert proc.wait() == 0 and list(raw.columns) == fields, list(raw.columns)
        # build()'s filters, in build()'s order
        cfa = pd.to_numeric(raw["Correct First Attempt"], errors="coerce")
        raw = raw[cfa.isin([0, 1]).values]
        raw = raw[raw[cfg["kc"]].notna()]
        ft = pd.to_datetime(raw["First Transaction Time"])
        df = pd.DataFrame({
            "user": raw["Anon Student Id"].values, "item": (raw["Problem Name"] + ":" + raw["Step Name"]).values,
            "problem": raw["Problem Name"].values, "view": raw["Problem View"].astype(int).values,
            "ts": ((ft - ft.min()).dt.total_seconds()).astype(np.int64).values,
            "dur": pd.to_numeric(raw["Step Duration (sec)"], errors="coerce").values,
            "edur": pd.to_numeric(raw["Error Step Duration (sec)"], errors="coerce").values,
            "corrects": pd.to_numeric(raw["Corrects"], errors="coerce").values,
            "file_order": raw.index.values.astype(np.int64)})
        del raw
        df = df.drop_duplicates(["user", "item", "ts"])
        n_u = df.groupby("user")["user"].transform("size").values
        df = df[n_u >= L.MIN_ROWS]
        df = df.sort_values(["user", "ts", "file_order"], kind="stable").reset_index(drop=True)
        z = np.load(out / "rows-main.npz")
        uid = pd.Categorical(df.user.values, categories=list(users_main)).codes.astype(np.int64)
        iid = np.unique(df.item.values, return_inverse=True)[1].astype(np.int64)
        align = {"rows": len(df) == len(z["ts"])}
        if align["rows"]:
            align.update({"user_id": bool(np.array_equal(uid, z["user_id"])),
                          "ts": bool(np.array_equal(df.ts.values, z["ts"])),
                          "item_id": bool(np.array_equal(iid, z["item_id"]))})
        if not all(align.values()):
            return {"built": False, "why": f"not aligned with rows-main.npz: {align}", "alignment": align}
        pid = np.unique(df.problem.values, return_inverse=True)[1].astype(np.int64)
        np.savez(out / EXTRA_FILE, dur=df.dur.values.astype(np.float64), edur=df.edur.values.astype(np.float64),
                 corrects=df.corrects.values.astype(np.float64), problem=pid, view=df.view.values.astype(np.int64))
        return {"built": True, "file": EXTRA_FILE, "arrays": list(EXTRA_ARRAYS), "alignment": align,
                "md5": hashlib.md5((out / EXTRA_FILE).read_bytes()).hexdigest(),
                "command": cmd.replace(str(path), "$" + cfg["env"]).replace(str(out), "$OUT"),
                "seconds": round(time.time() - t0)}
    except Exception as e:      # the side file is report-only (tertiary): its failure never fails the load
        (out / EXTRA_FILE).unlink(missing_ok=True)
        return {"built": False, "why": repr(e)[:300]}


# ---------------------------------------------------------------- the structure-only cache (no outcome field)
STRUCT_EXTRA = ["Problem Hierarchy", "Step Start Time"]     # Amendment 5 (A5.2): non-outcome fields, rivals R1, R2


def structure(which: str, out: Path | None = None, poison_all: bool = False) -> dict:
    """`poison_all` (spent half A only, A5.2's proof): every outcome field of every row is overwritten with POISON
    upstream of the drop and the cut, inside the shell pipeline; the cache must come out byte-identical, which shows
    that no outcome byte reaches it."""
    corpus = "algebra0607"
    if poison_all and which != "A":
        raise SystemExit("REFUSED: the structure poison proof runs on spent half A only")
    cfg = L.CORPORA[corpus]
    if which == "B":
        import flight2
        ok, why, _ = flight2.pins()
        if not ok:
            raise SystemExit(f"REFUSED: half B's structure-only cache is built after the code check (G2): {why}")
        out = out or STRUCT_B
    else:
        out = out or (REHEARSE_ROOT / "structure")
        if REHEARSE_ROOT.resolve() not in [out.resolve(), *out.resolve().parents]:
            raise SystemExit(f"REFUSED: half A's structure cache is a rehearsal, written only under {REHEARSE_ROOT}")
    if not os.environ.get(cfg["env"]):
        raise SystemExit(f"REFUSED: set ${cfg['env']} to the fetched, MD5-checked file")
    path = data_path(cfg["env"])
    head = _header(path, cfg)
    fields = sorted(STRUCT_FIELDS + [cfg["kc"]] + STRUCT_EXTRA, key=head.index)    # cut keeps the file's order
    HS.guard(fields)                                   # reflight_halfa_structure's guard
    sys.path.insert(0, str(ROOT / layout.outside('flight1-bridge06')))
    FBm = layout.need("flight1_bridge06", "flight 1's module (the flight1-bridge06 study)")                    # flight 1's guard (its OUTCOME set, plus Step Duration)
    FBm.guard([c if c != cfg["kc"] else "KC(SubSkills)" for c in fields])
    idx = [head.index(c) + 1 for c in fields]
    assert all(head[i - 1] not in HS.OUTCOME for i in idx)
    out.mkdir(parents=True, exist_ok=True)
    kept, dropped, n_kept_rows, ids_file, p1 = _pass1(path, cfg["salt"], which, out)
    q = shlex.quote
    keep_awk = "awk -F'\\t' 'NR==FNR{k[$0]=1;next} FNR==1 || ($2 in k)'"
    if poison_all:
        oix = ",".join(str(head.index(c) + 1) for c in L.OUTCOME)
        poison_awk = ("awk -F'\\t' -v OFS='\\t' -v O=" + oix + " 'BEGIN{n=split(O,a,\",\")} NR==FNR{t[$0]=1;next} "
                      "FNR>1 && ($2 in t){for(j=1;j<=n;j++) $(a[j])=\"POISON\"} {print}'")
        cmd = (f"{poison_awk} {q(str(ids_file))} {q(str(path))} | {keep_awk} {q(str(ids_file))} - "
               f"| cut -f {','.join(map(str, idx))}")
    else:
        cmd = f"{keep_awk} {q(str(ids_file))} {q(str(path))} | cut -f {','.join(map(str, idx))}"
    _ids_nonempty(ids_file)
    p2 = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    raw = pd.read_csv(io.TextIOWrapper(p2.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                      keep_default_na=False, na_values=[""])
    assert p2.wait() == 0 and list(raw.columns) == fields
    HS.guard(raw.columns)
    assert len(raw) == n_kept_rows and set(raw["Anon Student Id"].unique()) == set(kept)
    arrs, rj, us = build(raw, cfg["kc"], False, variants=("main",), carry=True)
    del raw
    a = arrs["main"]
    assert not {"cfa", "inc", "hints", "correct"}.intersection(a), "an outcome array would be written"
    np.savez(out / "rows-main.npz", **a)
    (out / "users-main.txt").write_text("".join(x + "\n" for x in us["main"]))
    rec = {"corpus": corpus, "half": which, "salt": cfg["salt"], "fields_read": fields, "guard": "asserted",
           "poisoned_all_outcomes_upstream": bool(poison_all), "command": cmd.replace(str(path), "$" + cfg["env"]),
           "outcome_fields_never_read": sorted(HS.OUTCOME), "pass1": p1, "rows": rj,
           "md5": hashlib.md5((out / "rows-main.npz").read_bytes()).hexdigest(), "counts": counts(a),
           "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (out / "structure.json").write_text(json.dumps(rec, indent=1))
    log("structure", which, json.dumps({k: rec[k] for k in ("rows", "md5")}))
    return rec


def counts(a: dict) -> dict:
    """The structure file's counts, from the cache arrays: rows, learners, returns, [lo, hi) bins, v2 positivity per
    bin with same rows paired on any return (reflight_halfa_structure's long_gap_positivity arithmetic, on [lo, hi))."""
    uid, combo, opp = a["user_id"], a["combo"], a["opp"]
    gg = np.nan_to_num(a["gap_days"], nan=-1.0)
    nl, K = int(uid.max()) + 1, int(combo.max()) + 1
    ret = gg >= 1.0
    pair_all = np.zeros(nl * K, bool)
    pair_all[uid[ret] * K + combo[ret]] = True
    same_all = ((gg >= 0) & (gg < SAME_MAX_DAYS)) & pair_all[uid * K + combo]
    kind = (a["first_step"].astype(np.int64) * 2 + a["first_try"].astype(np.int64)) * 4 + np.digitize(opp, [3, 10, 30])
    nk = 16
    key = uid * nk + kind
    nsa = np.bincount(key[same_all], minlength=nl * nk)
    out = {"rows": int(len(uid)), "learners": nl, "items": int(a["Q"].shape[0]), "kcs": int(a["Q"].shape[1]),
           "returns_ge1d": int(ret.sum()), "rows_gap_ge28": int((gg >= 28).sum()), "rows_gap_ge56": int((gg >= 56).sum()),
           "bins": {}}
    for lo, hi in LONG_BINS + [(1, float("inf"))]:
        s = (gg >= lo) & (gg < hi)
        ngb = np.bincount(key[s], minlength=nl * nk)
        okb = (ngb > 0) & (nsa > 0)
        Wb = np.where(okb, ngb, 0).reshape(nl, nk).sum(1)
        name = f"{lo}-{hi if np.isfinite(hi) else 'inf'}"
        out["bins"][name] = {"rows": int(s.sum()), "v2_learners_kept": int((Wb > 0).sum()),
                             "v2_gap_rows_kept": int(Wb.sum())}
    return out


def structure_matches_file(rec: dict, ref: dict) -> dict:
    """The half-B structure cache against out/reflight-halfb-structure-algebra0607.json (A1.12): 957,236 rows, 675
    learners, the per-bin kept gap rows. The file's 14-28 bin used 28.0001 in its short block and 28 in its long block
    (Q9); the long block's [lo, hi) counts are the ones compared."""
    g = ref["after_filters_before_outcome_filter"]
    lg = ref["long_gap_positivity"]
    c = rec["counts"]
    chk = {"rows": c["rows"] == g["rows"], "learners": c["learners"] == g["learners"],
           "items": c["items"] == g["items"], "kcs": c["kcs"] == g["kcs"],
           "returns_ge1d": c["returns_ge1d"] == lg["returns_ge1d"]}
    for name, b in lg["bins"].items():
        mine = c["bins"].get(name)
        chk[f"bin {name}"] = bool(mine and mine["rows"] == b["rows"] and mine["v2_gap_rows_kept"] == b["v2_gap_rows_kept"]
                                  and mine["v2_learners_kept"] == b["v2_learners_kept"])
    return chk


# ---------------------------------------------------------------- self-tests
def _refused(fn) -> bool:
    try:
        fn()
    except SystemExit as e:
        return str(e).startswith("REFUSED")
    return False


def selftest(run_g4: bool, run_structure: bool):
    """Refusals and the guard (no file read); G4 and the structure integrity check on spent half A (raw file read
    through the half-drop path; half B's rows dropped by awk, or poisoned upstream of the drop)."""
    out = {}
    tmp = SCR2 / "selftest-refusals"
    out["keep B refused outside the real run (rehearse)"] = _refused(
        lambda: gate("algebra0607", "B", True, None))
    out["keep B refused without a registration"] = _refused(lambda: gate("algebra0607", "B", False, None))
    out["keep B refused with the DRAFT registration"] = _refused(lambda: gate(
        "algebra0607", "B", False, str(HERE / "reviews" / "2026-11-07-flight2-registration-DRAFT.md")))
    out["half A refused in the real run"] = _refused(lambda: gate("algebra0607", "A", False, None))
    out["keep all refused on algebra0607"] = _refused(lambda: gate("algebra0607", "all", True, None))
    out["rehearse refused on bridge06"] = _refused(lambda: gate("bridge06", "A", True, None))
    out["rehearse writes only under its root"] = _refused(lambda: load("algebra0607", "A", tmp, rehearse=True))
    out["poison refused in the real run"] = _refused(lambda: load("algebra0607", "B", tmp, poison="dropped"))
    out["half-B structure refused before the code check"] = _refused(lambda: structure("B"))
    out["half-A structure refused outside the rehearse root"] = _refused(lambda: structure("A", tmp))
    # the guard refuses a mutation that adds an outcome column to the structure read
    ok = True
    for bad in ("Correct First Attempt", "Hints", "Incorrects", "Step Duration (sec)"):
        try:
            HS.guard(STRUCT_FIELDS + ["KC(Default)", bad])
            ok = False
        except AssertionError:
            pass
    out["guard refuses an added outcome column"] = ok
    try:
        HS.guard(STRUCT_FIELDS + ["KC(Default)"])
        out["guard accepts the six fields"] = True
    except AssertionError:
        out["guard accepts the six fields"] = False
    rep = {"refusals": out}
    if run_g4:
        rep["g4"] = g4()
    if run_structure:
        rep["structure_halfA"] = structure_rehearsal()
    flat = list(out.values()) + ([rep["g4"]["verdict"] == "G4 REHEARSAL: PASS"] if run_g4 else []) + (
        [rep["structure_halfA"]["pass"]] if run_structure else [])
    rep["selftest"] = "PASS" if all(flat) else "FAIL"
    print(json.dumps(rep, indent=1, default=str))
    return 0 if all(flat) else 1


def g4():
    """G4 (M6's pattern) on spent half A, in rehearse mode: --keep A equals the re-flight's half-A cache (md5 in its
    load.json); the poison of half B leaves it byte-identical; the negative control (one kept learner poisoned)
    changes it or makes it fail. Writes out/flight2-g4-rehearsal.json (aggregates and md5s only)."""
    import flight2
    ref = json.loads((REFLIGHT_HALF_A / "load.json").read_text())["rows"]["md5"]
    res = {}
    for name, poison in (("clean", None), ("poison-dropped", "dropped"), ("poison-kept1", "kept1")):
        d = REHEARSE_ROOT / name
        if (d / "load.json").exists():
            raise SystemExit(f"refused: {d} exists (G4 runs from nothing; move it aside first)")
        try:
            r = load("algebra0607", "A", d, poison=poison, rehearse=True)
            res[name] = {"md5": r["rows"]["md5"], "pass1": r["pass1"], "pass2": r["pass2"],
                         "h3_dropped": r["rows"]["h3_dropped_correct_not01"], "failed": None,
                         "extra": {k: v for k, v in r.get("extra", {}).items() if k != "command"}}
        except BaseException as e:   # the negative control is expected to fail to parse POISON
            res[name] = {"md5": None, "failed": repr(e)[:200]}
    ex = (res["clean"].get("extra") or {})
    chk = {"keep_A_equals_reflight_half_A_md5": res["clean"]["md5"] == {v: ref[v] for v in ("main", "no10")},
           "poison_of_half_B_leaves_cache_identical": res["poison-dropped"]["md5"] == res["clean"]["md5"],
           "negative_control_changes_or_fails": res["poison-kept1"]["md5"] != res["clean"]["md5"],
           # Amendment 2 A2.6: the side file is built, aligned, untouched by half B's poison, and equals the
           # answerability audit's half-A read of the same fields (problem ids up to relabelling)
           "side_file_built_and_aligned": bool(ex.get("built") and all(ex.get("alignment", {}).values())),
           "poison_of_half_B_leaves_side_file_identical": bool(
               ex.get("md5") and (res["poison-dropped"].get("extra") or {}).get("md5") == ex.get("md5")),
           "side_file_equals_answerability_half_A_fields": side_file_matches(REHEARSE_ROOT / "clean")}
    rec = {"rule": "flight 2 registration G4 (A1.12, flight2_loader.py); M6's pattern on spent half A",
           "corpus": "kddcup2010-algebra0607 half A (SPENT), rehearse mode; half B dropped by awk before cut "
                     "(poisoned upstream of the drop in the poison load)",
           "reference": "the re-flight's half-A cache md5 (reflight/algebra0607-A/cache/load.json)",
           "loads": res, "checks": chk, "code_sha256": flight2.code_hashes(),
           "run_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    rec["verdict"] = "G4 REHEARSAL: PASS" if all(chk.values()) else "G4 REHEARSAL: FAIL"
    G4_FILE.write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def side_file_matches(cache: Path) -> bool:
    """A2.6's cross-check on spent half A: rows-extra.npz equals the answerability audit's independent read of the same
    fields (flight2_answerability.stage_load, $FLIGHT2_SCRATCH/answerability/extra-A.npz): dur, edur, corrects and
    view element for element (NaN equal to NaN), and the problem ids a relabelling of the audit's (a bijection)."""
    a = SCR2 / "answerability" / "extra-A.npz"
    if not (cache / EXTRA_FILE).exists() or not a.exists():
        return False
    x, r = np.load(cache / EXTRA_FILE), np.load(a)
    if set(x.files) != set(EXTRA_ARRAYS) or len(x["dur"]) != len(r["dur"]):
        return False
    eq = all(np.array_equal(x[k], r[k].astype(x[k].dtype), equal_nan=(k != "view")) for k in ("dur", "edur",
                                                                                                "corrects", "view"))
    pairs = np.unique(np.c_[x["problem"], r["problem"]], axis=0)
    bij = len(pairs) == len(np.unique(x["problem"])) == len(np.unique(r["problem"]))
    return bool(eq and bij)


def structure_rehearsal(rebuild=True):
    """Q2's integrity check, rehearsed: on spent half A the structure-only cache's arrays equal the re-flight run
    cache's byte for byte (H3 dropped 0 there); its counts equal the half-A structure file's where defined, and its
    [lo, hi) bin counter equals flight 2's prep audit on the uncapped-pairing bins and the all-returns selection."""
    d = REHEARSE_ROOT / "structure"
    rec = structure("A", d) if rebuild else json.loads((d / "structure.json").read_text())
    z = np.load(d / "rows-main.npz")
    r = np.load(REFLIGHT_HALF_A / "rows-main.npz")
    new = {"section", "sst"}                                   # A5.2: the carried fields (not in the run cache)
    eq = {k: bool(z[k].dtype == r[k].dtype and np.array_equal(z[k], r[k], equal_nan=(k == "gap_days")))
          for k in z.files if k not in new}
    users_eq = (d / "users-main.txt").read_bytes() == (REFLIGHT_HALF_A / "users-main.txt").read_bytes()
    refA = json.loads((HERE / "out" / "reflight-halfa-structure-algebra0607.json").read_text())
    g = refA["after_filters_before_outcome_filter"]
    cnt = {"rows": rec["counts"]["rows"] == g["rows"], "learners": rec["counts"]["learners"] == g["learners"]}
    # the uncapped-pairing bins and the judged all-returns selection against flight 2's prep audit on half A
    prep = json.loads((HERE / "out" / "audit" / "flight2-retention-prep-2026-11-07.json").read_text())["A"]["bins"]
    for mine, theirs in (("28-56", "28-56"), ("56-inf", "56+"), ("1-inf", "all-returns")):
        cnt[f"v2 gap rows {mine} = prep {theirs}"] = rec["counts"]["bins"][mine]["v2_gap_rows_kept"] == prep[theirs]["gap_rows"]
        cnt[f"v2 learners {mine} = prep {theirs}"] = rec["counts"]["bins"][mine]["v2_learners_kept"] == prep[theirs]["learners"]
    # the [lo, hi) bin counter on half A against flight 2's own prep counts (half A's structure file predates them)
    carried = {"section and sst present": new <= set(z.files), "sst finite share >= .99": bool(
        np.isfinite(z["sst"]).mean() >= 0.99) if "sst" in z.files else False,
        "sections > 1": bool(rec["rows"].get("sections", 0) > 1),
        "Step Start Time never after First Transaction Time (1 s slack)": bool(
            (z["sst"][np.isfinite(z["sst"])] <= z["ts"][np.isfinite(z["sst"])] + 1).all()) if "sst" in z.files else False,
        "t0 recorded": bool(rec["rows"].get("t0"))}
    # A5.2's proof: every outcome field of every row poisoned upstream of the cut leaves the cache byte-identical
    dp = REHEARSE_ROOT / "structure-poison-proof"
    if dp.exists():
        import shutil
        shutil.rmtree(dp)
    recp = structure("A", dp, poison_all=True)
    proof = {"poisoned build ran with every outcome field POISON": recp["poisoned_all_outcomes_upstream"],
             "poisoned cache md5 equals the clean cache's": recp["md5"] == rec["md5"]}
    ok = all(eq.values()) and users_eq and all(cnt.values()) and set(eq) == {
        "user_id", "item_id", "combo", "ts", "view1", "first_try", "first_step", "opp", "gap_days", "Q"} and all(
        carried.values()) and all(proof.values())
    return {"arrays_equal_run_cache": eq, "users_equal": users_eq, "counts_equal_structure_file": cnt,
            "carried_fields": carried, "poison_proof": proof, "sections": rec["rows"].get("sections"),
            "t0": rec["rows"].get("t0"), "counts": rec["counts"], "md5": rec["md5"], "pass": bool(ok)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", choices=sorted(L.CORPORA), default="algebra0607")
    ap.add_argument("--keep", choices=("A", "B", "all"))
    ap.add_argument("--out")
    ap.add_argument("--poison", choices=("dropped", "kept1"))
    ap.add_argument("--registration")
    ap.add_argument("--rehearse", action="store_true")
    ap.add_argument("--structure", action="store_true")
    ap.add_argument("--half", choices=("A", "B"))
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--g4", action="store_true", help="with --selftest: also run G4 on spent half A (reads the raw file)")
    ap.add_argument("--structure-rehearsal", action="store_true", help="with --selftest: the half-A structure check")
    a = ap.parse_args()
    if a.selftest:
        return selftest(a.g4, a.structure_rehearsal)
    if a.structure:
        if not a.half:
            ap.error("--structure needs --half")
        structure(a.half, Path(a.out) if a.out else None)
        return 0
    if not (a.keep and a.out):
        ap.error("--keep and --out are required")
    load(a.corpus, a.keep, Path(a.out), a.poison, a.registration, a.rehearse)
    return 0


if __name__ == "__main__":
    sys.exit(main())
