"""Flight 2 read-open amendment self-test: reviews/2026-11-17-flight2-readopen-amendment.md. Kept out of
flight2.py so the pinned diff stays the rule, not its test; nothing imports it, and it is in no gate's path. It patches
flight2's globals (restored after) and works on copies in a temporary folder only, never out/.

DATA: none read. It copies the committed out/flight2-integrity/ records (hashes, module lists, no per-row value) and
the committed G8 and G6 records, and generates mock extracts from made-up ids.

    python3 flight2_readopen_selftest.py      # exit 0 only if every check is as the priors predicted
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flight2 as F  # noqa: E402
from flight2 import (AMENDED_FILE, G6_CORPORA, G6_FILES, HERE, LEAK_COMMIT, LEAK_MODULE, OUTD, PINNED, ROOT,  # noqa: E402
                     RUN_OPEN_COMMIT, RUNTIME_CODE_CHECK, SPREAD_DIR, _SP, _git, _records_check, at_code, code_hashes,
                     extract_check, find_one, g6_ok, g6_record, g8_ok, gate_modules_ok, job_list, leak_ok, outputs,
                     paths, readopen_runtime, records_ok, rehearse_gate_path, sha, verify_extract)
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)


def readopen_selftest():
    """mutations, each against the amendment's own functions, on copies in a temporary folder (never out/):
    the 221 committed integrity records copied (they hold no per-row value), a mock rows.json, mock extracts of
    generated ids, a copy of the G8 records. Prints {check: as predicted}; exit 0 only if every check is as the prior
    (out/ledger/prior-flight2-readopen-amendment*.json) predicted."""
    import copy
    import functools
    import shutil
    import tempfile
    import numpy as np
    import reflight_loader as L
    G = F.__dict__                      # the module whose globals the gate code reads
    out = {}
    td = Path(tempfile.mkdtemp(prefix="readopen-", dir=str(_SP if _SP.exists() else Path(tempfile.gettempdir()))))
    saved = {k: G[k] for k in ("committed", "leak_ok", "SPREAD_DIR")}
    try:
        # ---- the run-time pins, re-derived here without the amendment's code
        txt = subprocess.run(["git", "show", f"{RUN_OPEN_COMMIT}^:{RUNTIME_CODE_CHECK}"], cwd=ROOT, capture_output=True,
                             text=True).stdout
        rt_pins = {p_: h for p_, h in re.findall(r"^sha256 (\S+) ([0-9a-f]{64})\s*$", txt, flags=re.M) if p_ in PINNED}
        cur = dict(rt_pins, **{AMENDED_FILE: sha(ROOT / AMENDED_FILE)})     # the code check in force after 
        out["re-derived run-time pins cover PINNED, and flight2.py is amended"] = (
            set(rt_pins) == set(PINNED) and cur[AMENDED_FILE] != rt_pins[AMENDED_FILE])
        # ---- a copy of the half-B integrity records
        integ = td / "integ"
        shutil.copytree(OUTD / "flight2-integrity", integ)
        cache = td / "cache"
        cache.mkdir()
        lj = json.loads((integ / "load.json").read_text())
        (cache / "rows.json").write_text(json.dumps({"md5": lj["md5"], "h3_dropped_correct_not01": 0}))
        Pm = dict(paths("halfB"), integ=integ, cache=cache)
        G["committed"] = lambda p_: True if str(Path(p_).resolve()).startswith(str(td)) else saved["committed"](p_)
        recs = sorted(integ.glob("*.json"))
        orig = {f: f.read_text() for f in recs}

        def reset():
            for f, t in orig.items():
                f.write_text(t)

        def edit(name, fn_):
            f = integ / name
            r = json.loads(f.read_text())
            fn_(r)
            f.write_text(json.dumps(r, indent=1))
        out["real-shaped records accepted"] = records_ok(Pm, cur)[0] is True
        out["real-shaped records refused by the rule before the read-open amendment (the shut it fixes)"] = (
            _records_check(Pm, cur, allow=())[0] is False and _records_check(Pm, rt_pins, allow=())[0] is False)
        job = "e3-cur-f0.json"
        other = (layout.MODEL_REL + '/world.py')
        edit(job, lambda r: r.__setitem__("unpinned_modules", [LEAK_MODULE, other]))
        out["M1 a second unpinned module in a job record refuses"] = records_ok(Pm, cur)[0] is False
        reset()
        edit("load.json", lambda r: r.__setitem__("loader_unpinned_modules", [LEAK_MODULE, other]))
        out["M1b a second unpinned module in load.json's loader list refuses"] = records_ok(Pm, cur)[0] is False
        reset()
        # M2: untested_spread.py at another hash (a copy with one byte more, under a scratch root)
        alt = td / "altroot"
        (alt / Path(LEAK_MODULE).parent).mkdir(parents=True)
        (alt / LEAK_MODULE).write_bytes((ROOT / LEAK_MODULE).read_bytes() + b"\n")
        G["leak_ok"] = functools.partial(saved["leak_ok"], root=alt)
        out["M2 untested_spread.py at a different hash refuses"] = records_ok(Pm, cur)[0] is False
        G["leak_ok"] = saved["leak_ok"]

        def git_since(*a):
            if a[:2] == ("log", "--format=%H") and a[2].startswith(LEAK_COMMIT):
                return 0, "0" * 40 + "\n"
            return _git(*a)
        out["M2b untested_spread.py touched by a commit since an earlier commit refuses"] = leak_ok(git=git_since)[0] is False
        out["untested_spread.py at its 6 Nov blob holds"] = leak_ok()[0] is True

        def git_g8(*a):   # review condition 4: a commit since RUN-OPEN touching the G8 records
            if a[:2] == ("log", "--format=%H") and a[2].startswith(RUN_OPEN_COMMIT) and "untested_spread/flight2" in a[-1]:
                return 0, "0" * 40 + "\n"
            return _git(*a)
        out["C4 a commit since an earlier commit^ touching the G8 records refuses leak_ok"] = leak_ok(git=git_g8)[0] is False
        partial = {k: v for k, v in cur.items() if k != (layout.MODEL_REL + '/score_flight2.py')}
        partial["extra-key"] = "0" * 64
        out["NB a partial pin dict refuses (no KeyError)"] = readopen_runtime(partial)[0] is False
        # M3: a non-flight2 pinned file changed since RUN-OPEN (the code check in force now pins it anew)
        sf = (layout.MODEL_REL + '/score_flight2.py')
        cur3 = dict(cur, **{sf: "0" * 64})
        out["M3 a pinned file other than flight2.py changed refuses"] = records_ok(Pm, cur3)[0] is False
        # M4: a record at neither pin set; M4b: a record at the current (amended) pins
        edit(job, lambda r: r.update(code_sha256=dict(rt_pins, **{sf: "1" * 64})))
        out["M4 a record matching neither the run-time nor the current pins refuses"] = records_ok(Pm, cur)[0] is False
        reset()
        edit(job, lambda r: r.update(code_sha256=dict(cur), code_sha256_start=dict(cur)))
        out["M4b a record at the current pins, not the run-time ones, refuses"] = records_ok(Pm, cur)[0] is False
        reset()

        # M5, M6: the run-time code check ambiguous or altered (injected git answers)
        def g_two_adds(*a):
            return (0, f"{RUN_OPEN_COMMIT}\n{'2' * 40}\n") if "--diff-filter=A" in a else _git(*a)

        def g_two_checks(*a):
            if a[0] == "ls-tree":
                rc, t = _git(*a)
                return rc, t + (layout.MODEL_REL + '/reviews/2026-11-15-flight2-code-check.md\n')
            return _git(*a)

        def g_altered(*a):
            rc, t = _git(*a)
            return (rc, t + "\n") if a[0] == "show" and a[1].endswith(RUNTIME_CODE_CHECK) else (rc, t)

        def g_changed_in_commit(*a):
            rc, t = _git(*a)
            return (rc, t + "\n") if a[0] == "show" and a[1].startswith(RUN_OPEN_COMMIT + ":") else (rc, t)
        out["the run-time code check is found from history"] = readopen_runtime(cur)[0] is True
        out["M5 the RUN-OPEN record added twice refuses"] = readopen_runtime(cur, git=g_two_adds)[0] is False
        out["M5b two code checks at RUN-OPEN refuses"] = readopen_runtime(cur, git=g_two_checks)[0] is False
        out["M6 the run-time code check's text altered refuses"] = readopen_runtime(cur, git=g_altered)[0] is False
        out["M6b the code check changed in the RUN-OPEN commit refuses"] = (
            readopen_runtime(cur, git=g_changed_in_commit)[0] is False)
        # M7: the allowance is half B's only
        Pr = dict(Pm, target="rehearse-A", real=False)
        out["M7 the rehearsal does not get the allowance (untested_spread refuses there)"] = (
            records_ok(Pr, rt_pins)[0] is False and "outside PINNED" in records_ok(Pr, rt_pins)[1])
        # ---- R5: gate_modules against a probe
        gi = td / "ginteg"
        gi.mkdir()
        mods = [(layout.MODEL_REL + '/flight2_roster.py')]
        Pg = dict(Pm, target="rehearse-A", real=False, integ=gi)
        for j in job_list(Pg):
            o = outputs(j, Pg)
            rec = o["record"] if o["record"] is not None else gi / ("job-" + j.replace(":", "-") + ".json")
            rec.write_text(json.dumps({"gate_modules": mods}))
        probe = td / "probe.json"
        probe.write_text(json.dumps({"modules": mods, "walk": [["G8", True]], "code_sha256": code_hashes()}))
        ok_ = lambda: gate_modules_ok(Pg, code_hashes(), probe=probe, committed_fn=lambda p_: True)[0]  # noqa: E731
        out["G1 rehearsal records at the probe's gate modules accepted"] = ok_() is True
        some = sorted(gi.glob("*.json"))[3]
        some.write_text(json.dumps({}))
        out["G2 a rehearsal record with no gate_modules refuses"] = ok_() is False
        some.write_text(json.dumps({"gate_modules": []}))
        out["G2b a rehearsal record missing a module (the 17 Nov shape) refuses"] = ok_() is False
        some.write_text(json.dumps({"gate_modules": mods}))
        probe.write_text(json.dumps({"modules": mods, "walk": [["G8", False]], "code_sha256": code_hashes()}))
        out["G2d a probe whose G8 refused refuses"] = ok_() is False
        # ---- R4/R5: G8 in a child, and the rehearsal's gate path
        sp = td / "spread"
        shutil.copytree(SPREAD_DIR, sp)
        G["SPREAD_DIR"] = sp
        out["G8's child check holds on copies of the committed records"] = g8_ok()[0] is True
        r0 = json.loads((sp / "spacing.json").read_text())
        (sp / "spacing.json").write_text(json.dumps(dict(r0, n=r0.get("n", 0) + 1)))
        out["G3 a planted bad spread record refuses G8 (child)"] = g8_ok()[0] is False
        out["G3b the rehearsal's gate path refuses with it"] = rehearse_gate_path()[0] is False
        G["SPREAD_DIR"] = saved["SPREAD_DIR"]
        probe_code = ("import sys, json; sys.path.insert(0, sys.argv[1]); import flight2 as F; ok = F.{call}; "
                      "print('RES ' + json.dumps([bool(ok[0]), F.closure(), 'untested_spread' in sys.modules, "
                      "'untested_spread_flight2' in sys.modules]))")

        def child(call):
            r = subprocess.run([sys.executable, "-c", probe_code.format(call=call), str(HERE)], capture_output=True,
                               text=True, cwd=str(td))
            ln = [l for l in r.stdout.splitlines() if l.startswith("RES ")]
            return json.loads(ln[-1][4:]) if ln else None
        g = child("g8_ok()")
        out["L1 G8 holds and leaves untested_spread out of the process (closure empty)"] = (
            g is not None and g == [True, [], False, False])
        rg = child("rehearse_gate_path()")
        out["L1b the rehearsal's gate path holds, closure empty, no untested_spread"] = (
            rg is not None and rg == [True, [], False, False])
        old = ("import sys, json; sys.path.insert(0, sys.argv[1]); import flight2 as F; "
               "sys.path.insert(0, str(F.HERE / 'traces')); import untested_spread_flight2; "
               "print('RES ' + json.dumps([True, F.closure(), True, True]))")
        r = subprocess.run([sys.executable, "-c", old, str(HERE)], capture_output=True, text=True, cwd=str(td))
        ln = [l for l in r.stdout.splitlines() if l.startswith("RES ")]
        out["planted: the in-process import before the read-open amendment shows untested_spread.py in closure()"] = (
            bool(ln) and json.loads(ln[-1][4:])[1] == [LEAK_MODULE])
        # ---- R6: the extract check on a mock extract of generated ids
        salt = L.CORPORA["algebra0607"]["salt"]
        ids = [f"mock-{i}" for i in range(400)]
        a_ids = [x for x in ids if L.half(salt, x) == "A"][:50]
        b_id = next(x for x in ids if L.half(salt, x) == "B")
        base = td / "extract"
        Pe = {"root": base / "run", "cache": base / "run" / "cache", "integ": base / "run" / "integrity"}

        def build(extra=None):
            if base.exists():
                shutil.rmtree(base)
            for d in ("run/cache", "run/integrity", "run/logs", "structure"):
                (base / d).mkdir(parents=True)
            c = base / "run/cache"
            for v in ("main", "no10"):
                np.savez(c / f"rows-{v}.npz", user_id=np.arange(len(a_ids)) % len(a_ids))
                (c / f"users-{v}.txt").write_text("".join(x + "\n" for x in a_ids))
            (c / "kept-ids.txt").write_text("".join(x + "\n" for x in a_ids))
            (c / "rows.json").write_text("{}")
            (c / "load.json").write_text(json.dumps({"keep": "A", "mode": "rehearse", "poison": None,
                                                     "extra": {"built": extra is not None}}))
            if extra is not None:
                np.savez(c / "rows-extra.npz", dur=np.zeros(extra), view=np.zeros(len(a_ids)))
            (base / "run/integrity/load.json").write_text("{}")
            (base / "run/integrity/attempts.ndjson").write_text(
                '{"job": "load", "status": "start"}\n{"job": "load", "status": "done"}\n')
            (base / "run/logs/load.log").write_text("log\n")
            st = base / "structure"
            np.savez(st / "rows-main.npz", user_id=np.arange(len(a_ids)))
            (st / "users-main.txt").write_text("".join(x + "\n" for x in a_ids))
            (st / "kept-ids.txt").write_text("".join(x + "\n" for x in a_ids))
            (st / "structure.json").write_text(json.dumps({"half": "A"}))
            import flight2_floor as FL0
            for fam_, nm_, _ in FL0.all_worlds():        # the 26 rehearsal floor worlds ride in the extract
                rel = FL0.world_file(fam_, nm_, Path("floor")).as_posix()
                (base / rel).parent.mkdir(parents=True, exist_ok=True)
                pn = {"p_noforget": np.zeros(len(a_ids))} if fam_ in ("phi", "long") else {}
                np.savez(base / rel, y=np.zeros(len(a_ids)), pred=np.zeros(len(a_ids)), p_true=np.zeros(len(a_ids)),
                         iters=np.ones(5), **pn)
        build()
        e1 = extract_check(Pe, base)
        out["E1 a half-A mock extract with the exact file set accepted"] = e1[0] is True
        (base / "run/cache/users-main.txt").write_text("".join(x + "\n" for x in a_ids[:-1] + [b_id]))
        out["E2 a half-B id in users-main.txt refuses"] = extract_check(Pe, base)[0] is False
        build()
        (base / "run/cache/kept-ids.txt").write_text("".join(x + "\n" for x in a_ids + [b_id]))
        out["E3 a half-B id in kept-ids.txt only refuses"] = extract_check(Pe, base)[0] is False
        build()
        np.savez(base / "run/cache/rows-no10.npz", user_id=np.array([0, len(a_ids)]))
        out["E4 a user_id past its users list refuses"] = extract_check(Pe, base)[0] is False
        build()
        (base / "run/cache/poison-dropped-ids.txt").write_text(a_ids[0] + "\n")
        out["E5 an extra file in the extract refuses"] = extract_check(Pe, base)[0] is False
        build()
        # ----: the floor worlds (the 18 Nov omission: the extract held no floor/ and nothing could build it)
        import ast
        import flight2_floor as FL
        src = (HERE / "score_flight2.py").read_text()
        fn = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef) and n.name == "floor_world_integrity")
        body = ast.get_source_segment(src, fn)
        reads = {FL.world_file(f_, n_, FL.REHEARSE_FLOOR).relative_to(FL.REHEARSE_FLOOR.parent).as_posix()
                 for f_, n_, _ in FL.all_worlds()}
        out["F0 every floor world score_flight2.floor_world_integrity reads on the rehearsal is in the extract's file set"] = (
            "FL.REHEARSE_FLOOR" in body and "FL.all_worlds()" in body and len(reads) == 26
            and reads <= set(F._extract_files(Pe)) and FL.REHEARSE_FLOOR.parent == F.SCR2 / "rehearse-algebra0607-A")
        shutil.rmtree(base / "floor")
        out["F1 a mock extract with no floor/ (the 18 Nov extract's shape) refuses"] = extract_check(Pe, base)[0] is False
        build()
        w0 = base / F._floor_files()[0]
        np.savez(w0, y=np.zeros(len(a_ids) + 1), pred=np.zeros(len(a_ids) + 1), p_true=np.zeros(len(a_ids) + 1),
                 iters=np.ones(5))
        out["F2 a floor world at another row count than the structure cache refuses"] = extract_check(Pe, base)[0] is False
        build()
        np.savez(w0, y=np.zeros(len(a_ids)), pred=np.zeros(len(a_ids)), p_true=np.zeros(len(a_ids)), iters=np.ones(5),
                 user_id=np.arange(len(a_ids)))
        out["F3 a floor world carrying another array refuses"] = extract_check(Pe, base)[0] is False
        build()
        out["F3b the mock floor (p_noforget on the phi and L worlds only) accepted"] = extract_check(Pe, base)[0] is True
        np.savez(w0, y=np.zeros(len(a_ids)), pred=np.zeros(len(a_ids)), p_true=np.zeros(len(a_ids)), iters=np.ones(5),
                 p_noforget=np.zeros(len(a_ids)))
        out["F3c a plain world carrying p_noforget refuses (code check finding 1)"] = (
            "plain" in str(w0) and extract_check(Pe, base)[0] is False)
        build()
        wl = base / FL.world_file("long", "long-a", Path("floor"))
        np.savez(wl, y=np.zeros(len(a_ids)), pred=np.zeros(len(a_ids)), p_true=np.zeros(len(a_ids)), iters=np.ones(5))
        out["F3d an L world without p_noforget refuses (code check finding 1)"] = extract_check(Pe, base)[0] is False
        build()
        shutil.rmtree(base / "run")
        saved_paths = G["paths"]
        sv4 = {k: G[k] for k in ("EXTRACT_FILE", "run_open")}
        G["paths"] = lambda t: dict(saved_paths(t), root=base / "run", cache=base / "run" / "cache",
                                    integ=base / "run" / "integrity")
        G["EXTRACT_FILE"] = td / "no-extract-record.json"      # so the floor refusal, not the record's, is what fires

        def _stop(*a, **k):
            raise SystemExit("not refused: reached run_open")
        G["run_open"] = _stop
        try:
            F.build_extract()
            out["F4 --extract with floor/ present (no run/) refuses"] = False
        except SystemExit as e:
            out["F4 --extract with floor/ present (no run/) refuses"] = (
                str(e).startswith("refused:") and str(base / "floor") in str(e))
        shutil.rmtree(base / "floor")
        G["paths"] = lambda t: dict(saved_paths(t), root=base / "run", cache=base / "run" / "cache",
                                    integ=base / "run" / "integrity", structure=base / "structure")
        try:
            F.build_extract()
            out["F5 --extract with structure/ present (no run/, no floor/) refuses (review condition 1)"] = False
        except SystemExit as e:
            out["F5 --extract with structure/ present (no run/, no floor/) refuses (review condition 1)"] = (
                str(e).startswith("refused:") and str(base / "structure") in str(e))
        finally:
            G["paths"] = saved_paths
            G.update(sv4)
        build()
        # ---- review B1 and condition 3
        att = base / "run/integrity/attempts.ndjson"
        att.write_text(att.read_text() + '{"job": "e3:cur:0", "status": "start"}\n')
        out["B1-a an attempts line whose job is not the load refuses"] = extract_check(Pe, base)[0] is False
        att.unlink()
        out["B1-b attempts.ndjson missing refuses"] = extract_check(Pe, base)[0] is False
        lcf = base / "run/cache/load.json"
        for lbl, change in (("C3-a keep B", {"keep": "B"}), ("C3-b poison not null", {"poison": "dropped"}),
                            ("C3-c mode not rehearse", {"mode": "real"})):
            build()
            lcf.write_text(json.dumps(dict(json.loads(lcf.read_text()), **change)))
            out[f"{lbl} in the cache's load.json refuses"] = extract_check(Pe, base)[0] is False
        build(extra=len(a_ids) + 1)
        out["C3-d rows-extra.npz with another row count refuses"] = extract_check(Pe, base)[0] is False
        build(extra=len(a_ids))
        out["C3-e rows-extra.npz with rows-main's row count accepted"] = extract_check(Pe, base)[0] is True
        build()
        (base / "structure/structure.json").write_text(json.dumps({"half": "B"}))
        out["C3-f structure.json half B refuses"] = extract_check(Pe, base)[0] is False
        build()
        sa_led = td / "discards.ndjson"
        dst = F.set_aside("test", root=base, ledger=sa_led)
        line = json.loads(sa_led.read_text())
        out["B1-d set-aside moves the whole root outside it, one discard-format line"] = (
            not base.exists() and dst.parent == base.parent and dst.name.startswith(base.name + ".set-aside-")
            and sorted(line) == ["code_sha256", "moved_unread", "reason", "target", "utc"]
            and len(sa_led.read_text().splitlines()) == 1)
        shutil.rmtree(dst)
        build()
        saved_paths = G["paths"]
        G["paths"] = lambda t: dict(saved_paths(t), root=base / "run")
        try:
            F.build_extract()
            out["B1-c --extract with run/ present refuses"] = False
        except SystemExit as e:
            out["B1-c --extract with run/ present refuses"] = str(e).startswith("refused:") and "exists" in str(e)
        finally:
            G["paths"] = saved_paths
        scr = td / "scr"
        (scr / "rehearse-algebra0607-A" / "run").mkdir(parents=True)
        import os
        r = subprocess.run([sys.executable, str(HERE / "flight2.py"), "--target", "rehearse-A", "--discard", "x"],
                           capture_output=True, text=True, env=dict(os.environ, FLIGHT2_SCRATCH=str(scr)))
        out["B1-e --discard for rehearse-A refuses, moving nothing"] = (
            r.returncode != 0 and (scr / "rehearse-algebra0607-A" / "run").exists()
            and not list(scr.glob("rehearse-algebra0607-A/*.discarded-*")))
        build()
        recf = td / "extract-record.json"
        okb, _, rec = extract_check(Pe, base)
        recf.write_text(json.dumps({**rec, "code_sha256": code_hashes()}))
        saved_ec = G["extract_check"]
        G["extract_check"] = lambda P_, base_=None: saved_ec(Pe, base)
        try:
            out["E6a the recorded extract verifies"] = verify_extract(Pe, record=recf, committed_fn=lambda p_: True)[0] is True
            (base / "run/logs/load.log").write_text("log, changed\n")
            out["E6 a file changed after the record refuses"] = (
                verify_extract(Pe, record=recf, committed_fn=lambda p_: True)[0] is False)
            build()
            recf.write_text(json.dumps({**rec, "code_sha256": rt_pins}))
            out["E6b a record taken at other code refuses"] = (
                verify_extract(Pe, record=recf, committed_fn=lambda p_: True)[0] is False)
        finally:
            G["extract_check"] = saved_ec
        # ---- outside check (1), L6: the REAL build_extract on a decoy raw file (made-up ids; no corpus byte)
        import hashlib
        import os
        import reflight_loader as RL
        dz = td / "decoy"
        dz.mkdir()
        rows_ = []
        for u in range(60):
            for k in range(15):
                t = f"2006-09-{5 + k // 5:02d} 10:{(u + k) % 60:02d}:{k:02d}.0"
                rows_.append([str(len(rows_) + 1), f"decoy-{u:03d}", "Unit 1, Section 1", f"P{k % 3}", str(1 + k // 6),
                              f"S{k % 5}", t, t, t, t, "5", "5", "", str(k % 2), str(1 - k % 2), "0", "1",
                              "kcA~~kcB" if k % 2 else "kcA", "1"])
        rawf = dz / "decoy.txt"
        rawf.write_text("\t".join(RL.COMMON + ["KC(Default)", "Opportunity(Default)"]) + "\n"
                        + "".join("\t".join(x) + "\n" for x in rows_))
        b_ids = {f"decoy-{u:03d}" for u in range(60) if RL.half(salt, f"decoy-{u:03d}") == "B"}
        sv = {k: G[k] for k in ("SCR2", "FILE_ID", "EXTRACT_FILE")}
        env0 = os.environ.get("KDD_ALGEBRA0607")
        try:
            G["SCR2"] = dz / "scr"
            G["FILE_ID"] = dict(sv["FILE_ID"], algebra0607=("KDD_ALGEBRA0607", rawf.stat().st_size,
                                                            hashlib.md5(rawf.read_bytes()).hexdigest()))
            G["EXTRACT_FILE"] = dz / "extract.json"
            os.environ["KDD_ALGEBRA0607"] = str(rawf)
            Pd = paths("rehearse-A")
            for k in ("cache", "integ"):                 # L6: a hand-placed cache or integrity folder refuses
                Path(Pd[k]).mkdir(parents=True)
                try:
                    F.build_extract()
                    out[f"L6 --extract with run/{k} already present refuses"] = False
                except SystemExit as e:
                    out[f"L6 --extract with run/{k} already present refuses"] = str(e).startswith("refused")
                shutil.rmtree(Pd["root"])
            F.build_extract()
            okd, whyd, _ = extract_check(Pd)
            out["D1 the real build_extract on a decoy writes its record and the extract passes extract_check"] = (
                okd and (dz / "extract.json").exists())
            txt = "".join(f.read_text(errors="ignore") for f in Path(Pd["root"]).parent.rglob("*")
                          if f.suffix in (".txt", ".json", ".ndjson", ".log"))
            out["D1b the decoy's half-B ids are in no extract file"] = bool(b_ids) and not any(b in txt for b in b_ids)
            fl = sorted(Path(Pd["root"]).parent.glob("floor/*.npz"))
            out["D1c the real build_extract fitted the 26 floor worlds into the decoy's extract"] = (
                len(fl) == 26 and sorted(f.relative_to(Path(Pd["root"]).parent).as_posix() for f in fl)
                == sorted(F._floor_files()))
            (dz / "extract.json").unlink()
            try:
                F.build_extract()
                out["D2 a second --extract (run/ exists) refuses"] = False
            except SystemExit as e:
                out["D2 a second --extract (run/ exists) refuses"] = str(e).startswith("refused")
        finally:
            G.update(sv)
            if env0 is None:
                os.environ.pop("KDD_ALGEBRA0607", None)
            else:
                os.environ["KDD_ALGEBRA0607"] = env0
        # ---- outside check (4): the code check of record renamed (git mv) leaves R1 unaffected
        rvd = td / "reviews"
        rvd.mkdir()
        (rvd / "2026-11-18-flight2-code-check.md").write_text("renamed check of record\n")
        sv_rev = G["REVIEWS"]
        G["REVIEWS"] = rvd
        try:
            hit = F.find_one("*-flight2-code-check.md")[0]
            out["N1 with the code check renamed, find_one finds exactly it and readopen_runtime still holds"] = (
                hit is not None and hit.name == "2026-11-18-flight2-code-check.md" and readopen_runtime(cur)[0] is True)
        finally:
            G["REVIEWS"] = sv_rev
        # ---- R8 (route b): G6's records at flight2.py's run-time pin
        reg, _ = find_one("*-flight2-registration.md")
        rtxt = reg.read_text() if reg else ""
        out["R8-real the three G6 records pass g6_ok with flight2.py amended (strict at_code refuses them)"] = (
            g6_ok(rtxt)[0] is True and all(at_code(g6_record(c), G6_FILES)[0] is False for c in G6_CORPORA))
        saved_rr = G["readopen_runtime"]
        try:
            for lbl, gg in (("load.json added twice", g_two_adds), ("two code checks at RUN-OPEN", g_two_checks)):
                G["readopen_runtime"] = functools.partial(saved_rr, git=gg)
                out[f"R8-M2 flight2.py's run-time pin not derivable ({lbl}) refuses G6"] = g6_ok(rtxt)[0] is False
        finally:
            G["readopen_runtime"] = saved_rr
        also = {AMENDED_FILE: rt_pins[AMENDED_FILE]}
        g6c = td / "g6.json"
        g6r = json.loads(g6_record("A").read_text())
        for lbl, change, want in (("R8-M1 another G6_FILES entry differs refuses", {sf: "0" * 64}, False),
                                  ("R8-M3 flight2.py at neither pin refuses", {AMENDED_FILE: "2" * 64}, False),
                                  ("R8-M4 flight2.py at its current hash accepted", {AMENDED_FILE: cur[AMENDED_FILE]}, True)):
            g6c.write_text(json.dumps(dict(g6r, code_sha256=dict(g6r["code_sha256"], **change))))
            out[lbl] = at_code(g6c, G6_FILES, also=also)[0] is want
        out["the loader is unchanged by the amendment (its run-time pin)"] = (
            sha(ROOT / (layout.MODEL_REL + '/flight2_loader.py'))
            == rt_pins[(layout.MODEL_REL + '/flight2_loader.py')])
        out["every PINNED file but flight2.py is at its run-time pin now"] = all(
            sha(ROOT / p_) == rt_pins[p_] for p_ in PINNED if p_ != AMENDED_FILE)
    finally:
        G.update(saved)
        shutil.rmtree(td, ignore_errors=True)
    verdict = "SELF-TEST: PASS" if all(v is True for v in out.values()) else "SELF-TEST: FAIL"
    print(json.dumps({"verdict": verdict, "checks": out, "n": len(out),
                      "false": [k for k, v in out.items() if v is not True]}, indent=1))
    return 0 if verdict.endswith("PASS") else 1


if __name__ == "__main__":
    sys.exit(readopen_selftest())
