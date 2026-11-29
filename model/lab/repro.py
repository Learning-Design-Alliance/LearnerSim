"""
Does lab/clone_lab.py reproduce the hand-built machinery it replaces, bit for bit? Two checks, written before either
was run (16 Nov 2026); the result goes to lab/out/repro.json. Spent seeds, development tooling only.

  R30  Row 30 (diag/row30_restudy.py): a clone with row 30's EDITS applied (all flags off), design a read on the RK and
       A schedules at N 400, seed 0; spec base and spec S2_restudy_labile_1d ({"set": {"R30_LAB_DAYS": 1.0}}). The
       per-seed differences D = restudy - retrieval (RK at 0, 2, 7, 30 days; A at 30 days) must equal seed 0's entries
       in diag/out/row30/ablations.json exactly (base, and S2's variant record). Also the null check (edit/ flags off
       equals head/ by full-output digest), as row 30's floor did.
  RUN4 Emulator run 4 (emulator/emulator_v4.py): the targets readout on head/ (no edit, config C2, N 1500, seed 0) must
       equal run 4's centre point zc000 seed 0 (emulator/out/v4/runs.json `rows`) on all 33 keys exactly.
The pinned files are unchanged between run 4's freeze, row 30's and HEAD (checked here by hash
against out/v4/freeze.json). One worker at nice 10: about 6 minutes.

    EMU_SCRATCH=<scratch> python3 lab/repro.py
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from lab.clone_lab import Lab, Readout, row30_schedules, WMREL  # noqa: E402

sys.path.insert(0, str(WM / "diag"))
import row30_restudy as R30  # noqa: E402  (EDITS only; nothing is run at import)

sys.path.remove(str(WM / "diag"))
SCR = Path(os.environ["EMU_SCRATCH"]) / "repro"


def main():
    lab = Lab(SCR)
    if not lab.meta_path.exists():
        lab.freeze()
        lab.apply_edits(R30.EDITS, "row30 EDITS (diag/row30_restudy.py)")
    lab.add_spec("S2_restudy_labile_1d", R30.VARIANTS["S2_restudy_labile_1d"])
    lab.check_hashes()
    v4f = json.loads((WM / "emulator/out/v4/freeze.json").read_text())["files"]
    same = {f: lab.meta["hashes"]["head"][f] == h for f, h in v4f.items() if f in lab.meta["hashes"]["head"]}
    out = {"commit": lab.meta["commit"], "pinned_equal_run4_freeze": all(same.values()), "files_compared": len(same)}

    rd = Readout.design("a-spaced-retrieval", n=400, schedules=row30_schedules(), name="row30-design-a-n400")
    out["R30_null"] = lab.null_check(rd, 0)
    lab.run([lab.job(rd, "edit", "S2_restudy_labile_1d", 0)])
    abl = json.loads((WM / "diag/out/row30/ablations.json").read_text())
    want = {"base": abl["base"], "S2_restudy_labile_1d": abl["variants"]["S2_restudy_labile_1d"]["readout"]}
    cells = [("RK", "immediate"), ("RK", "delayed_2"), ("RK", "delayed_7"), ("RK", "delayed_30"), ("A", "delayed_30")]
    r30 = {}
    for spec in ("base", "S2_restudy_labile_1d"):
        st = lab.load(rd, "edit", spec, [0])[0]["stats"]
        i = want[spec]["seeds"].index(0)
        rows = {}
        for sch, k in cells:
            got = st[sch]["massed_restudy"][k][0] - st[sch]["massed_practice"][k][0]
            ref = want[spec][sch][k]["per_seed"][i]
            rows[f"{sch} {k}"] = {"lab": got, "row30": ref, "equal": got == ref}
        r30[spec] = rows
    out["R30"] = r30
    out["R30_equal"] = all(c["equal"] for rows in r30.values() for c in rows.values())

    rt = Readout.targets(1500)
    lab.run([lab.job(rt, "head", "base", 0)])
    got = lab.load(rt, "head", "base", [0])[0]["stats"]
    ref = next(r["y"] for r in json.loads((WM / "emulator/out/v4/runs.json").read_text())["rows"]
               if r["point"] == "zc000" and r["seed"] == 0)
    diff = {k: [got.get(k), ref[k]] for k in ref if got.get(k) != ref[k]}
    out["RUN4"] = {"keys": len(ref), "equal": len(ref) - len(diff), "differ": diff}
    out["RUN4_equal"] = not diff and len(ref) == 33
    out["verdict"] = "REPRODUCED" if out["R30_equal"] and out["RUN4_equal"] and out["R30_null"]["identical"] else "NOT REPRODUCED"
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "repro.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out["verdict"], json.dumps({k: out[k] for k in ("R30_equal", "RUN4_equal", "pinned_equal_run4_freeze")}))


if __name__ == "__main__":
    main()
