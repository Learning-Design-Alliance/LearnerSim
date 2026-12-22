#!/usr/bin/env python3
"""Proof obligations at commit for the memory module: a changed function body must come with its proof and bridge.

Each function of the memory module names its obligations:
  - a kernel of `model/memory_kernels.py`: the Memory.lean theorems its tree carries (`formal/bridge/memory_spec.py`),
    and the bridge test that runs its executable Lean against it (`checks/test_memory_kernels.py`);
  - a function of `model/world.py` that `formal/supports/LearnerSimSpec/SPEC.json` maps to a Memory.lean definition:
    that definition, the property tests SPEC.json names, and the drift guard (`tools/check_spec_drift.py`).

`--check-staged` (the pre-commit hook, `.githooks/pre-commit`) finds the functions whose source differs between HEAD
and the index, and refuses the commit unless, for the module as staged:
  1. the generated kernels match their source (`formal/bridge/generate.py --check`): the Python, the executable Lean
     and the ℝ text in Memory.lean come from one tree;
  2. the drift guard passes, so a changed world.py function either updates its spec or records why it is unchanged;
  3. the executable Lean builds (`lake build LearnerSimBridge memory-bridge`, core Lean, seconds) and the kernel
     tests rerun, the bridge included (`checks/test_memory_kernels.py` with BRIDGE_REQUIRED=1); the slower property
     tests on world.py (`checks/test_spec_properties.py`, minutes) are left to CI's spec job;
  4. the ℝ proofs build (`lake build LearnerSimSpec.Memory` in formal/supports). That needs Mathlib's cache (about
     5 GB); where it is not on this machine the hook says so and leaves this step to CI's formal job, which runs on
     every change to these files. It never passes the step silently.

    python3 tools/proof_obligations.py --list            # every function and its obligations
    python3 tools/proof_obligations.py --check-staged    # the hook
    python3 tools/proof_obligations.py --check-all       # the same checks, whatever changed

Standard library only, apart from the tests it runs.
"""
from __future__ import annotations

import ast
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "formal" / "supports" / "LearnerSimSpec" / "SPEC.json"
MODULE_FILES = ("model/world.py", "model/memory_kernels.py", "formal/bridge/memory_spec.py",
                "formal/bridge/generate.py", "formal/LearnerSimBridge/MemoryKernels.lean",
                "formal/LearnerSimBridge/Main.lean", "checks/test_memory_kernels.py")
WATCHED_WORLD_PREFIX = "LearnerSimSpec.Memory."


def obligations() -> dict[str, dict]:
    """function key (file::name) -> {lean: [...], tests: [...]}."""
    out: dict[str, dict] = {}
    sys.path.insert(0, str(ROOT / "formal" / "bridge"))
    import memory_spec as M
    for k in M.KERNELS:
        out[f"model/memory_kernels.py::{k.name}"] = {
            "lean": [f"LearnerSimSpec.Memory.{k.lean_def}"] + [f"LearnerSimSpec.Memory.{t}" for t in k.theorems],
            "bridge": f"LearnerSimBridge.Memory.{k.name}",
            "tests": ["checks/test_memory_kernels.py::test_contracts", "checks/test_memory_kernels.py::test_bridge"]}
    spec = json.loads(SPEC.read_text())
    for d in spec["definitions"]:
        if d["file"] != "model/world.py" or not d["lean"].startswith(WATCHED_WORLD_PREFIX):
            continue
        for f in d["functions"]:
            e = out.setdefault(f"model/world.py::{f}", {"lean": [], "bridge": None, "tests": []})
            e["lean"].append(d["lean"])
            e["tests"] += [t for t in d.get("tests", []) if t not in e["tests"]]
    return out


def _functions(text: str) -> dict[str, str]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"<unparsable>": text}
    return {n.name: ast.get_source_segment(text, n) or "" for n in tree.body
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}


def _git(*a) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout


def changed_functions(staged: bool) -> list[str]:
    obl = obligations()
    files = sorted({k.split("::")[0] for k in obl})
    out = []
    for f in files:
        old = _git("show", f"HEAD:{f}")
        new = _git("show", f":{f}") if staged else (ROOT / f).read_text() if (ROOT / f).exists() else ""
        a, b = _functions(old), _functions(new)
        for name in sorted(set(a) | set(b)):
            key = f"{f}::{name}"
            if key in obl and a.get(name) != b.get(name):
                out.append(key)
    return out


def _run(label, cmd, cwd=ROOT, env=None) -> bool:
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})})
    ok = r.returncode == 0
    print(f"  {'ok  ' if ok else 'FAIL'} {label}")
    if not ok:
        print("\n".join("       " + ln for ln in (r.stdout + r.stderr).strip().splitlines()[-15:]))
    return ok


def _lake():
    lake = shutil.which("lake") or str(Path.home() / ".elan" / "bin" / "lake")
    return lake if Path(lake).exists() else None


def check(keys: list[str]) -> int:
    obl = obligations()
    print("PROOF OBLIGATIONS for:", ", ".join(keys))
    for key in keys:
        o = obl[key]
        print(f"  {key}: proofs {', '.join(o['lean'])}; bridge {o['bridge'] or '-'}; tests {len(o['tests'])}")
    unstaged = [f for f in MODULE_FILES if _git("diff", "--name-only", "--", f).strip()]
    if unstaged:
        print("  FAIL unstaged changes in the module's files (the checks run on the working tree):", unstaged)
        return 1
    ok = _run("generated kernels match their source (formal/bridge/generate.py --check)",
              [sys.executable, "formal/bridge/generate.py", "--check"])
    ok &= _run("drift guard (tools/check_spec_drift.py)", [sys.executable, "tools/check_spec_drift.py"])
    lake = _lake()
    if lake is None:
        print("  FAIL no Lean toolchain: the executable Lean cannot be built or bridged (install elan; "
              "formal/lean-toolchain names the version)")
        return 1
    ok &= _run("executable Lean builds (lake build LearnerSimBridge memory-bridge)",
               [lake, "build", "LearnerSimBridge", "memory-bridge"], cwd=ROOT / "formal")
    ok &= _run("kernel contracts, relations and bridge rerun (checks/test_memory_kernels.py)",
               [sys.executable, "checks/test_memory_kernels.py"], env={"BRIDGE_REQUIRED": "1"})
    if any(k.startswith("model/world.py::") for k in keys):
        print("  NOTE the spec's property tests on world.py (checks/test_spec_properties.py, several minutes) run in "
              "CI's spec job, not here")
    mathlib = ROOT / "formal" / "supports" / ".lake" / "packages" / "mathlib"
    if mathlib.exists():
        ok &= _run("ℝ proofs build (lake build LearnerSimSpec.Memory)", [lake, "build", "LearnerSimSpec.Memory"],
                   cwd=ROOT / "formal" / "supports")
    else:
        print("  NOTE ℝ proofs not built here (no Mathlib cache in formal/supports/.lake); CI's formal job builds "
              "them on this change (formal.yml watches these files)")
    print("PROOF OBLIGATIONS", "PASS" if ok else "FAIL: commit refused")
    return 0 if ok else 1


def main() -> int:
    if "--list" in sys.argv:
        for k, o in obligations().items():
            print(k, json.dumps(o))
        return 0
    if "--check-all" in sys.argv:
        return check(sorted(obligations()))
    if "--check-staged" in sys.argv:
        keys = changed_functions(staged=True)
        if not keys:
            return 0
        return check(keys)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
