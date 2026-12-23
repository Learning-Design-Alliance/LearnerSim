#!/usr/bin/env python3
"""The spec drift guard's own tests (tools/check_spec_drift.py), on a synthetic module and manifest in a temporary
directory: the guard passes on the recorded state, fails when a specified function or a recorded switch changes,
passes again once the change is marked unchanged with a reason (and not without one), and fails when a Lean definition
the manifest names is missing. Standard library only.

    python3 checks/test_check_spec_drift.py     # exit 1 if any test fails
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_spec_drift as C  # noqa: E402

MOD = '''SWITCH = 0
K1, K2 = 1, 2.5


def f(x):
    return x + K1


def g(x):
    return 2 * x
'''
LEAN = '''namespace Spec.M
noncomputable def fx (x : ℝ) : ℝ := x
def gx (x : ℝ) : ℝ := 2 * x
end Spec.M
'''
TESTS_MOD = '''def test_f():
    pass


def test_g():
    pass


TESTS = [test_f]
'''


def run(root: Path) -> tuple[int, str]:
    C.ROOT, C.SPEC_DIR, C.MANIFEST = root, root / "spec", root / "spec" / "SPEC.json"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = C.main([])
    return code, buf.getvalue()


def setup(tmp: Path) -> dict:
    (tmp / "spec").mkdir()
    (tmp / "m.py").write_text(MOD)
    (tmp / "spec" / "M.lean").write_text(LEAN)
    (tmp / "t.py").write_text(TESTS_MOD)
    src = C.function_sources(tmp / "m.py")
    spec = {"spec_version": "0.0.0",
            "definitions": [{"lean": "Spec.M.fx", "file": "m.py", "functions": ["f"], "tests": ["t.py::test_f"]},
                            {"lean": "Spec.M.gx", "file": "m.py", "functions": ["g"]}],
            "hashes": {"m.py": {"f": C.sha(src["f"]), "g": C.sha(src["g"])}},
            "switches": {"m.py": {"SWITCH": 0, "K2": 2.5}}, "unchanged": []}
    (tmp / "spec" / "SPEC.json").write_text(json.dumps(spec))
    return spec


def main() -> int:
    results = []
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        spec = setup(tmp)
        results.append(("recorded state passes", run(tmp)[0] == 0))
        (tmp / "m.py").write_text(MOD.replace("x + K1", "x + K1 + 0"))
        code, out = run(tmp)
        results.append(("a changed function fails", code == 1 and "m.py f: source changed" in out))
        new = C.sha(C.function_sources(tmp / "m.py")["f"])
        spec["unchanged"] = [{"file": "m.py", "function": "f", "from": spec["hashes"]["m.py"]["f"], "to": new,
                              "reason": ""}]
        (tmp / "spec" / "SPEC.json").write_text(json.dumps(spec))
        results.append(("an unchanged record with no reason does not pass", run(tmp)[0] == 1))
        spec["unchanged"][0]["reason"] = "adds + 0: the same value"
        (tmp / "spec" / "SPEC.json").write_text(json.dumps(spec))
        results.append(("an unchanged record with a reason passes", run(tmp)[0] == 0))
        (tmp / "m.py").write_text(MOD.replace("x + K1", "x + K1 + 0").replace("2 * x", "x + x"))
        code, out = run(tmp)
        results.append(("the record covers only the hash it names", code == 1 and "m.py g: source changed" in out))
        (tmp / "m.py").write_text(MOD.replace("x + K1", "x + K1 + 0").replace("SWITCH = 0", "SWITCH = 1"))
        code, out = run(tmp)
        results.append(("a changed switch fails", code == 1 and "SWITCH" in out))
        (tmp / "m.py").write_text(MOD.replace("x + K1", "x + K1 + 0"))
        (tmp / "spec" / "M.lean").write_text(LEAN.replace("def gx", "def hx"))
        code, out = run(tmp)
        results.append(("a missing Lean definition fails", code == 1 and "Spec.M.gx: no such definition" in out))
        (tmp / "spec" / "M.lean").write_text(LEAN)
        (tmp / "m.py").write_text(MOD.replace("def g(x)", "def h(x)"))
        code, out = run(tmp)
        results.append(("a missing function fails", code == 1 and "function not found" in out))
        (tmp / "m.py").write_text(MOD.replace("x + K1", "x + K1 + 0"))
        results.append(("a named test that exists and runs passes", run(tmp)[0] == 0))
        spec["definitions"][0]["tests"] = ["t.py::test_h"]
        (tmp / "spec" / "SPEC.json").write_text(json.dumps(spec))
        code, out = run(tmp)
        results.append(("a named test that does not exist fails", code == 1 and "test_h" in out))
        spec["definitions"][0]["tests"] = ["t.py::test_g"]
        (tmp / "spec" / "SPEC.json").write_text(json.dumps(spec))
        code, out = run(tmp)
        results.append(("a named test missing from TESTS fails", code == 1 and "never runs" in out))
    for name, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    bad = sum(not ok for _, ok in results)
    print(f"SPEC DRIFT SELF-TEST {'PASSES' if not bad else 'FAILS'}: {len(results) - bad} of {len(results)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
