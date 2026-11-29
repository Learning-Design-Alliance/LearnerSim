"""
Fix-queue row 52 (known answer B1, the testing effect on the COMPONENT engine) read on the V1 RELEASE BASE.
DEVELOPMENT EVIDENCE ON SPENT SEEDS. No default changes here; adoption is David's. This docstring is the read
rule; it was committed alone (with its two scratch variables under not_data in data/data-sources.json), before any run
of this script.

WHY. Row 52 (a working note not in this repository) records that retrieval practice built no more durable component knowledge
than restudy, so B1 (retrieval minus restudy at 7 days) failed its sign on world defaults. Rows 58 and 102 then built
G9 F1 with Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True) and G9_R102, which put on the release base; row 266 fixed
the same defect for FACT memory (FACT_FIX, FACT_FIX_GROWTH), and added QUIT_CURVE 2. Before anything is
built for row 52, B1 is read on the base as it now stands. Row 56's run on an earlier base (REL without FACT_FIX*,
QUIT_CURVE; out/row56-release-base/result.json, spec rel) read B1 g +.220 (SE .014), PASS; that is not this base, so it
is read again here and not reused.

THE BASE (release_base.py, imported, not retyped): {"set": REL, "harness": HARNESS}. Nothing else set.

THE READ. lab/clone_lab.py frozen at HEAD, no edits; clone_lab's known-answer readout (Readout.ka, the battery
diag/known_answers.SPECS, N 400) on edit/, spec rel, spent seeds 0-9 (clone_lab asserts SPENT). Each job asserts the
imported world module carries the release base (release_base.assert_module). B1 and every other contrast tabulated by
clone_lab.ka_table: g, se_g, D, se, sign, verdict.

B1'S PUBLISHED SIGN AND SIZE (known_answers.PUBLISHED["B1"], as registered: Rowland 2014 Table 1 p. 13, g .69, retention
intervals of at least one day, spread from the CI [.56, .81], widening .25). Expected sign "+" (retrieval ahead at 7
days). Direction is checked on the signed contrast, never on |g|.
  z = (g - .69) / sqrt(spread^2 + .25^2 + se_g^2); size string as known_answers' b1v: "B1 SIGN NOT REACHED" if the
  battery's sign rule fails, else "B1 SIGN AND SIZE" (|z| <= 1), "B1 SIGN, SIZE SHORT" (z < -1), "B1 SIGN, SIZE OVER".

STOP RULE (fixed here, before any run). B1's verdict by the battery's own rule (sign "+" at 2 seed SE):
  PASS -> "NOTHING TO BUILD: B1 PASSES WITH THE PUBLISHED SIGN ON THE RELEASE BASE (<size string>)". The run stops;
          no mechanism is built for row 52. The size gap, if any, is reported and left to its own row (row 102).
  not PASS -> "B1 FAILS ON THE RELEASE BASE (<verdict>)". Step 2 (a mechanism) then needs its own pass rule, committed
          as an amendment to this docstring, alone, before any build or run.
Also reported (decides nothing): B1_0d (same-day, reported only), every other contrast's verdict and g, and the
difference from row 56's earlier-base read of B1.

Reads no corpus and nothing unpublished. Scratch: R52_SCRATCH (the lab; deleted after the report). Workers:
R52_WORKERS (default 3), nice 15. Kept records (per-seed aggregates): out/row52-component-testing/records/. Result:
out/row52-component-testing/result.json. Rounded once, from unrounded values, where printed.

    R52_SCRATCH=<dir> python3 diag/row52_component_testing.py run      # resumable; then report
    R52_SCRATCH=<dir> python3 diag/row52_component_testing.py report
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402,F401

import json
import os

OUT = WM / "out" / "row52-component-testing"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
SEEDS = tuple(range(10))
SPECS = {"rel": {"set": dict(REL), "harness": dict(HARNESS)}}
ROW56 = WM / "out" / "row56-release-base" / "result.json"


# ------------------------------------------------------------------------------------------------ job side
def readout_ka_rel(root, spec, seed, params):
    """clone_lab's known-answer readout, then: the imported world carries the release base."""
    import __main__  # the job process runs lab/clone_lab.py as __main__
    r = __main__.READOUTS["ka"](root, spec, seed, params)
    import release_base as RB  # the clone's frozen copy (this module put its folder on sys.path)
    RB.assert_module(sys.modules["world"])
    return r


# ------------------------------------------------------------------------------------------------ parent side
def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout, known_answers_module
    scr = os.environ.get("R52_SCRATCH")
    assert scr, "set R52_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row52_component_testing.py", f"{WMREL}/release_base.py"])
    for name, spec in SPECS.items():
        lab.add_spec(name, spec)
    rd = Readout.custom("row52_component_testing:readout_ka_rel",
                        {"n": 400, "specs": known_answers_module().SPECS}, name="ka-n400")
    return lab, rd


def run():
    lab, rd = _lab()
    jobs = [lab.job(rd, "edit", "rel", s, pythonpath=[lab.dir / "edit" / WMREL / "diag"]) for s in SEEDS]
    print(lab.run(jobs, workers=int(os.environ.get("R52_WORKERS", "3")), nice=15), flush=True)
    return report()


def _size_string(c):
    if c["verdict"] != "PASS":
        return "B1 SIGN NOT REACHED"
    z = c["z_from_published"]
    return "B1 SIGN AND SIZE" if abs(z) <= 1 else ("B1 SIGN, SIZE SHORT" if z < -1 else "B1 SIGN, SIZE OVER")


def report():
    lab, rd = _lab()
    from clone_lab import ka_table
    T = ka_table(lab.load(rd, "edit", "rel", SEEDS, strict=True))
    C = T["contrasts"]
    keys = ("g", "se_g", "D", "se", "sign", "verdict", "expected", "z_from_published", "g_published")
    res = {"design": "diag/row52_component_testing.py docstring (read rule committed alone before any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS), "n": 400,
           "ka": {c: {k: v.get(k) for k in keys} for c, v in C.items()}}
    b1 = C["B1"]
    res["B1"] = {k: b1.get(k) for k in keys}
    res["B1"]["size_string"] = s = _size_string(b1)
    if ROW56.exists():
        r56 = json.loads(ROW56.read_text())["ka_tables"]["rel"]["B1"]
        res["row56_earlier_base_B1"] = {"g": r56["g"], "se_g": r56["se_g"], "verdict": r56["verdict"],
                                        "base": "REL without FACT_FIX, FACT_FIX_GROWTH, QUIT_CURVE (row 56)"}
    res["decision"] = (f"NOTHING TO BUILD: B1 PASSES WITH THE PUBLISHED SIGN ON THE RELEASE BASE ({s})"
                       if b1["verdict"] == "PASS" else f"B1 FAILS ON THE RELEASE BASE ({b1['verdict']})")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"])
    for c, v in res["ka"].items():
        g, se = v.get("g"), v.get("se_g")
        print(c, v.get("verdict"), None if g is None else f"{g:+.3f}", None if se is None else f"{se:.3f}")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
