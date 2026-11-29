"""
Fix-queue row 42's floor: does clone_lab's known-answer readout (Readout.ka, kind 'ka') reproduce
diag/known_answers.py's committed battery bit for bit, and does it flip where a plant flips B1? Written before any run
(16 Nov 2026); output lab/out/ka-repro.json, per-seed records kept in lab/out/ka-repro/records/ (clone_lab KEEP).
Development tooling on spent seeds 0-5; nothing is adopted.

THE CLONE. One lab frozen at HEAD; edit/ carries known_answers.EDITS (row 30's and the known-answer edits, every flag
off), as known_answers' own edit tree did. head/ is the base clone (no edit).

CHECKS (each must hold exactly; any miss is "REPRODUCTION FAIL" and the readout is not used until explained):
  K0  head/ base, N 400, seeds 0-5: every contrast B1, B1_0d, B2, B3, B4, B5, B6_novice, B6_reversal, B7, B8 equals
      diag/out/known-answers/battery.json configs.C0 in per_seed, D, se, g, se_g, sign and verdict (==, no tolerance),
      and B6's combined verdict. B9: per_seed equals out/known-answers/b9.json arm_difference_per_seed, and the verdict
      is NOT EXPRESSIBLE (b9.json, row 57; battery.json's C0 B9 predates row 57 and read FAIL from the same zeros).
      z: known_answers.unc with PUBLISHED_A0 equals uncertainty.json battery.C0 z_from_published exactly (the values it
      was reported with); with PUBLISHED (16 Nov amendment) it equals source-amendment.json's re-read z for C0 within
      1e-12 (that file computes z by math.sqrt, unc by ** .5).
  K1  edit/ C0q ({"harness": {"evaluate.R30_NO_QUIT": True}}), seeds 0-5: the same fields equal battery.json
      configs.C0q (the spec path, through clone_lab's _apply_spec).
  K2  null: edit/ base equals head/ base by full-output digest, seed 0 (flags off is HEAD).
  K3  planted flip: edit/ PLANT_B (known_answers.CONFIGS["PLANT_B"]: R30_LAB_DAYS .05, kappa 0, no quitting: restudy's
      gain gone within a day) must read B1 "+" where K0 reads B1 "-", and B1 equals floor.json F3 in per_seed, D, se, g,
      se_g and sign.
VERDICT: "KA READOUT REPRODUCES" if K0-K3 all hold, else "REPRODUCTION FAIL: <checks>".
Also recorded: the caller-search preflight for PLANT_B (row 40), and wall time. One worker at nice 10.

    python3 lab/ka_repro.py            # scratch: $EMU_SCRATCH (else the session scratch root)/ka-repro
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from lab import clone_lab as CL  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("EMU_SCRATCH") or _paths.scratch_root()) / "ka-repro"
KAO = WM / "diag" / "out" / "known-answers"
FIELDS = ("per_seed", "D", "se", "g", "se_g", "sign", "verdict")


def compare(got: dict, want: dict, fields=FIELDS) -> dict:
    bad = {f: [got.get(f), want.get(f)] for f in fields if got.get(f) != want.get(f)}
    return {"equal": not bad, **({"differ": bad} if bad else {})}


def main():
    KA = CL.known_answers_module()
    t0 = time.time()
    lab = CL.Lab(SCR / "lab", keep=HERE / "out" / "ka-repro" / "records")
    if not lab.meta_path.exists():
        lab.freeze()
        lab.apply_edits(KA.EDITS, "known_answers.EDITS (row 30 + known-answer edits; flags off)")
    lab.add_spec("C0q", KA.CONFIGS["C0q"])
    lab.add_spec("PLANT_B", KA.CONFIGS["PLANT_B"])
    lab.check_hashes()
    rd = CL.Readout.ka(400)
    seeds = list(KA.SEEDS)
    out = {"commit": lab.meta["commit"], "readout": rd.name, "seeds": seeds, "n": 400}
    out["preflight_PLANT_B"] = lab.side_effects_preflight("PLANT_B")
    lab.run([lab.job(rd, "head", "base", s) for s in seeds] + [lab.job(rd, "edit", "base", 0)]
            + [lab.job(rd, "edit", "C0q", s) for s in seeds] + [lab.job(rd, "edit", "PLANT_B", s) for s in seeds])

    bat = json.loads((KAO / "battery.json").read_text())["configs"]
    b9 = json.loads((KAO / "b9.json").read_text())
    unc_ = json.loads((KAO / "uncertainty.json").read_text())["battery"]
    sa = json.loads((KAO / "source-amendment.json").read_text())["files"]["known-answers"]["battery"]
    floor = json.loads((KAO / "floor.json").read_text())

    h = lab.known_answers("base", "head", seeds, rd)
    k0 = {}
    for cid, r in h["contrasts"].items():
        if cid == "B9":
            k0[cid] = {"equal": r["verdict"] == b9["verdict"] and r["per_seed"] == b9["arm_difference_per_seed"],
                       "verdict": r["verdict"]}
        elif cid == "B6":
            k0[cid] = compare(r, bat["C0"]["B6"], ("verdict",))
        else:
            k0[cid] = compare(r, bat["C0"][cid])
            if cid in KA.PUBLISHED_A0 and cid in unc_["C0"]:
                c = next(c for c in KA.CONTRASTS if c[0] == cid)
                za0 = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED_A0[cid])["z_from_published"]
                k0[cid]["z_A0_equal"] = za0 == unc_["C0"][cid]["z_from_published"]
                if cid in sa["C0"]:
                    k0[cid]["z_amended_within_1e-12"] = abs(r["z_from_published"] - sa["C0"][cid]["z"]) <= 1e-12
    out["K0"] = {"pass": all(v["equal"] and v.get("z_A0_equal", True) and v.get("z_amended_within_1e-12", True)
                             for v in k0.values()), "contrasts": k0}

    q = lab.known_answers("C0q", "edit", seeds, rd)
    k1 = {cid: compare(r, bat["C0q"][cid]) for cid, r in q["contrasts"].items() if cid in bat["C0q"] and cid not in ("B6", "B9")}
    out["K1"] = {"pass": all(v["equal"] for v in k1.values()), "contrasts": k1}

    hd = lab.load(rd, "head", "base", [0], strict=True)[0]["digest"]
    ed = lab.load(rd, "edit", "base", [0], strict=True)[0]["digest"]
    out["K2"] = {"pass": hd == ed, "head": hd, "edit": ed}

    p = lab.known_answers("PLANT_B", "edit", seeds, rd)
    f3 = floor["F3"]["B1"]
    out["K3"] = {"pass": h["contrasts"]["B1"]["sign"] == "-" and p["contrasts"]["B1"]["sign"] == "+"
                 and compare(p["contrasts"]["B1"], f3, FIELDS[:-1])["equal"],
                 "base_B1": {k: h["contrasts"]["B1"][k] for k in ("g", "sign", "verdict")},
                 "plant_B1": {k: p["contrasts"]["B1"][k] for k in ("g", "sign", "verdict", "z_from_published")},
                 "floor_F3": compare(p["contrasts"]["B1"], f3, FIELDS[:-1])}
    fails = [k for k in ("K0", "K1", "K2", "K3") if not out[k]["pass"]]
    out["verdict"] = "KA READOUT REPRODUCES" if not fails else f"REPRODUCTION FAIL: {', '.join(fails)}"
    out["table_head_base"] = h
    out["minutes"] = round((time.time() - t0) / 60, 1)
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "ka-repro.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(out["verdict"], {k: out[k]["pass"] for k in ("K0", "K1", "K2", "K3")}, out["minutes"], "min")


if __name__ == "__main__":
    main()
