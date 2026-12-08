"""The clone lab's frozen file list (`model/lab/clone_lab.py` DEFAULT_FILES) holds every model module its jobs import.

    python3 checks/test_clone_lab_files.py

A cloned lab copies only the listed files, and a job puts only the copy's model, evaluator and emulator folders on its
import path. A module the list lacks is a job that fails in every cloned lab: from D0072 `patterns.py` imported
`gap_carry.py`, the list lacked it, and every targets and patterns job failed with ModuleNotFoundError. Tests:

  closure     every model module reachable by import from a listed file, at the top or inside a function (`import`,
              `from ... import`, `__import__("...")`, `importlib.import_module("...")`), is listed
  plant       the closure check fails on the list without gap_carry.py (it can fail)
  registry    every part of the target registry (`targets_files.parts`) is listed: targets_files reads them whole
  modules     every listed module on a job's import path is in TREE_MODULES (so a job drops the checkout's copy),
              except layout, which is path-pure and which clone_lab imports itself
  imports     a lab frozen at HEAD imports each listed module in a fresh interpreter from its own tree alone
  old commit  freeze skips a listed file absent at the frozen commit and records it; a file the caller named must exist

No world is run. Prints pass or fail per test.
"""
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
from lab import clone_lab as CL  # noqa: E402
import targets_files  # noqa: E402

PATH_ROOTS = ("", "evaluator", "emulator")  # what clone_lab._use puts on a job's import path, under the model folder
PATH_FREE = {"layout"}  # listed, deliberately not in TREE_MODULES
RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def local(name: str, model: Path = MODEL) -> str | None:
    """The repository path of a model module a job would import under `name`, or None if it is not the model's."""
    for r in PATH_ROOTS:
        p = model / r / f"{name.split('.')[0]}.py"
        if p.exists():
            return p.relative_to(model.parent).as_posix()
    return None


def imported_names(src: str) -> set[str]:
    names = set()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.Import):
            names |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.level == 0 and n.module:
            names.add(n.module)
        elif isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) \
                and isinstance(n.args[0].value, str):
            f = n.func
            fname = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            if fname in ("__import__", "import_module"):
                names.add(n.args[0].value)
    return names


def missing_modules(files) -> dict[str, list[str]]:
    """{model module not in `files`: [listed or reachable files importing it]}, over the import closure of `files`."""
    files = set(files)
    todo = [f for f in files if f.endswith(".py") and f.startswith(CL.WMREL + "/")]
    seen, missing = set(todo), {}
    while todo:
        f = todo.pop()
        for name in imported_names((ROOT / f).read_text(encoding="utf-8")):
            rel = local(name)
            if rel is None:
                continue
            if rel not in files:
                missing.setdefault(rel, []).append(f)
            if rel not in seen:
                seen.add(rel)
                todo.append(rel)
    return {k: sorted(v) for k, v in sorted(missing.items())}


def test_closure():
    miss = missing_modules(CL.DEFAULT_FILES)
    check("closure: every model module a listed file imports is listed", not miss, json.dumps(miss))


def test_plant():
    miss = missing_modules([f for f in CL.DEFAULT_FILES if not f.endswith("/gap_carry.py")])
    check("plant: the closure check fails without gap_carry.py", f"{CL.WMREL}/gap_carry.py" in miss, json.dumps(miss))


def test_registry():
    parts = [p.relative_to(ROOT).as_posix() for p in targets_files.parts(MODEL)]
    lacking = [p for p in parts if p not in CL.DEFAULT_FILES]
    check("registry: every target registry part is listed", not lacking, str(lacking))


def test_modules():
    on_path = {Path(f).stem for f in CL.DEFAULT_FILES if f.endswith(".py") and local(Path(f).stem) == f}
    lacking = sorted(on_path - set(CL.TREE_MODULES) - PATH_FREE)
    check("modules: every listed module on the job path is in TREE_MODULES", not lacking, str(lacking))


def test_imports():
    with tempfile.TemporaryDirectory(prefix="clone-lab-files-") as tmp:
        lab = CL.Lab(Path(tmp) / "lab", keep=False)
        lab.freeze("HEAD")
        root = lab.dir / "head" / CL.WMREL
        mods = sorted(Path(f).stem for f in lab.meta["files"] if f.endswith(".py") and local(Path(f).stem) == f)
        code = (
            "import json, sys, importlib\n"
            f"root = {str(root)!r}\n"
            "sys.path[:0] = [root, root + '/evaluator', root + '/emulator']\n"
            "bad = {}\n"
            f"for m in {mods!r}:\n"
            "    try:\n"
            "        f = importlib.import_module(m).__file__\n"
            "        if not f.startswith(root):\n"
            "            bad[m] = 'loaded from ' + f\n"
            "    except Exception as e:\n"
            "        bad[m] = type(e).__name__ + ': ' + str(e)\n"
            "print(json.dumps(bad))\n")
        env = {**os.environ, "EMU_SCRATCH": tmp, "OMP_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}
        r = subprocess.run([sys.executable, "-I", "-c", code], cwd=root, env=env, capture_output=True, text=True)
        bad = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 and r.stdout.strip() else \
            {"(interpreter)": r.stderr[-800:]}
        check(f"imports: a lab frozen at HEAD imports its {len(mods)} modules from its own tree", not bad, json.dumps(bad))


def test_old_commit():
    with tempfile.TemporaryDirectory(prefix="clone-lab-old-") as tmp:
        repo = Path(tmp) / "repo"
        keep = [f for f in CL.DEFAULT_FILES if not f.endswith("/gap_carry.py")]
        for f in keep:
            p = repo / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes((ROOT / f).read_bytes())
        g = ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid", "-C", str(repo)]
        subprocess.run(g[:1] + ["init", "-q", str(repo)], check=True)
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "a commit before gap_carry.py"], check=True)
        lab = CL.Lab(Path(tmp) / "lab", repo=repo, keep=False)
        lab.freeze("HEAD")
        m = lab.meta
        ok = m["absent_at_commit"] == [f"{CL.WMREL}/gap_carry.py"] and m["files"] == keep
        try:
            CL.Lab(Path(tmp) / "lab2", repo=repo, keep=False).freeze("HEAD", extra_files=["model/not_there.py"])
            refused = False
        except SystemExit:
            refused = True
        check("old commit: an absent default file is skipped and recorded; an absent named file is refused",
              ok and refused, f"absent {m['absent_at_commit']}, refused {refused}")


if __name__ == "__main__":
    for t in (test_closure, test_plant, test_registry, test_modules, test_imports, test_old_commit):
        t()
    failed = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(failed)} of {len(RESULTS)} passed")
    sys.exit(1 if failed else 0)
