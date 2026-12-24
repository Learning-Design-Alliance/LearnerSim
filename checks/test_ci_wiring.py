#!/usr/bin/env python3
"""A test nobody runs proves nothing: every test file and every test function here is run by CI, or says why not.

    python3 checks/test_ci_wiring.py      # exit 1 if a test file or a test function would never run

  - each `test_*.py` in the repository is named in a workflow, or listed in checks/README.md ("Tests CI does not run");
  - in a file that lists its tests by name, each `test_` function is used somewhere in the file. A file that collects
    them itself (globals(), or pytest) runs them all.

Standard library only. The last function plants one fault of each kind.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def unnamed(files, workflows: str, readme: str) -> list[str]:
    """Test files that neither a workflow nor the README's list names."""
    exempt = readme.split("## Tests CI does not run", 1)[-1].split("\n## ", 1)[0]
    return [f for f in files if Path(f).name not in workflows and f"`{f}`" not in exempt]


def uncalled(source: str) -> list[str]:
    """Module-level test functions that a file defines and never uses."""
    if re.search(r"\bglobals\(\)|\bvars\(\)|\bpytest\b|\bunittest\b", source):
        return []
    tree = ast.parse(source)
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return [n.name for n in tree.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test_") and n.name not in used]


def test_every_test_runs() -> None:
    names = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT,
                           capture_output=True, text=True, check=True).stdout.split("\0")
    files = [f for f in names if re.fullmatch(r"test_\w+\.py", Path(f).name) and (ROOT / f).exists()]
    assert len(files) > 100, f"only {len(files)} test files found"
    flows = "\n".join(re.sub(r"(?m)^\s*#.*$|^\s*-? ?name:.*$", "", p.read_text()) for p in (ROOT / ".github/workflows").glob("*.yml"))
    lost = unnamed(files, flows, (ROOT / "checks/README.md").read_text())
    assert not lost, f"no workflow runs {lost}: add a step to .github/workflows/ci.yml, or a reason to checks/README.md"
    dead = {f: d for f in files if (d := uncalled((ROOT / f).read_text()))}
    assert not dead, f"defined but never called: {dead}"


def test_the_check_can_fail() -> None:
    readme = "## Tests CI does not run\n| `checks/test_slow.py` | slow |\n## Next\n`checks/test_other.py`\n"
    assert unnamed(["checks/test_a.py", "checks/test_slow.py", "checks/test_other.py"], "run: python3 checks/test_a.py", readme) \
        == ["checks/test_other.py"]
    listed = "def test_a(): pass\ndef test_b(): pass\nTESTS = [test_a]\n"
    assert uncalled(listed) == ["test_b"] and uncalled(listed + "globals()\n") == []


TESTS = [test_every_test_runs, test_the_check_can_fail]

if __name__ == "__main__":
    for t in TESTS:
        t()
        print(f"PASS  {t.__name__}")
    print("CI WIRING PASS")
    sys.exit(0)
