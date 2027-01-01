#!/usr/bin/env python3
"""Check your change before you open a pull request: only what your files need, in plain words, in about a minute.

    python3 tools/check_my_change.py            check what you changed since you branched from dev
    python3 tools/check_my_change.py --list     say what would run, and run nothing
    python3 tools/check_my_change.py --base REF compare with another branch or commit

It looks at every file you changed, committed or not, and picks the checks those files need. A paper, a dataset or a
summary needs PyYAML only; a change to the model needs the versions the model uses. A check that cannot run on your
machine says so and is left to GitHub, which runs everything on your pull request. Nothing here needs a private file.
"""
from __future__ import annotations

import argparse
import ast
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL = "python3 -m pip install -r model/requirements.txt -r checks/requirements-spec.txt"
COPIED = {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".tsv", ".parquet", ".sav", ".dta", ".rds", ".rdata",
          ".sqlite", ".db", ".zip", ".gz", ".7z", ".rar"}
MAX_BYTES = 1_000_000


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=check).stdout


def find_base(given):
    for ref in ([given] if given else ["upstream/dev", "origin/dev", "dev", "origin/main"]):
        if git("rev-parse", "--verify", "--quiet", ref, check=False).strip():
            mb = git("merge-base", ref, "HEAD", check=False).strip()
            return ref, mb or git("rev-parse", ref).strip()
    sys.exit(f"I cannot find {given or 'the dev branch'}. Run:  git fetch origin dev:refs/remotes/origin/dev")


def changed_files(base):
    """({path that exists now}, {path that is new}) since base, committed or not."""
    new = set(git("ls-files", "--others", "--exclude-standard").splitlines())
    now = set(new)
    for line in git("diff", "--name-status", "--no-renames", base).splitlines():
        status, path = line.split("\t", 1)
        if status != "D":
            now.add(path)
        if status == "A":
            new.add(path)
    return {p for p in now if (ROOT / p).is_file()}, new


# ------------------------------------------------------------------------------ checks done here, on the files alone
def copied_files(files, new):
    out = []
    for p in sorted(files & new):
        if Path(p).suffix.lower() in COPIED:
            out.append(f"{p}: papers, spreadsheets, archives and data files may not be added. Link to a paper (contributing/papers/) or a "
                       f"dataset (contributing/datasets/), or make a summary (contributing/summaries/). Take it out with: git rm --cached {p}")
    for p in sorted(files):
        if (ROOT / p).stat().st_size > MAX_BYTES:
            out.append(f"{p}: larger than 1 MB. Files here stay small; commit totals, not rows")
    return out


def readable(files):
    out = []
    for p in sorted(files):
        try:
            if p.endswith((".yaml", ".yml")) and not p.startswith("contributing/"):
                import yaml
                list(yaml.safe_load_all((ROOT / p).read_text(encoding="utf-8")))
            elif p.endswith(".json"):
                import json
                json.loads((ROOT / p).read_text(encoding="utf-8"))
            elif p.endswith(".py"):
                ast.parse((ROOT / p).read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001  any reader's error is the finding
            out.append(f"{p}: cannot be read: {str(e).splitlines()[0]}")
    return out


def broken_links(files):
    out = []
    for p in sorted(f for f in files if f.endswith(".md")):
        text = re.sub(r"```.*?```|`[^`\n]*`", "", (ROOT / p).read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            path = target.split("#")[0]
            if path and not re.match(r"[a-z]+:", path) and not (ROOT / p).parent.joinpath(path).exists():
                out.append(f"{p}: the link to {target} leads nowhere")
    return out


def unaudited(files):
    """Theorems in a changed Lean file that the axiom audit does not name and that no other proof in the file uses, so
    nothing would check what they rest on. (A helper is audited through the theorem that uses it.)"""
    out = []
    for p in sorted(f for f in files if f.endswith(".lean") and not f.endswith("Audit.lean")):
        home = ROOT / ("formal/supports" if p.startswith("formal/supports/") else "formal")
        listed = set(re.findall(r"^#print axioms (\S+)", (home / "Audit.lean").read_text(), re.M))
        roots = {q.stem: q.read_text() for q in home.glob("*.lean")}
        module = str((ROOT / p).relative_to(home))[:-5].replace("/", ".")
        if (ROOT / p).parent != home and not any(f"import {module}" in t for t in roots.values()):
            out.append(f"{p}: no library file imports it, so it is never built. Add the line:  import {module}")
        space = []
        for line in (ROOT / p).read_text().splitlines():
            if m := re.match(r"namespace\s+(\S+)", line):
                space.append(m.group(1))
            elif m := re.match(r"end\s+(\S+)", line):
                space = space[:-1] if space and space[-1] == m.group(1) else space
            elif m := re.match(r"(?:@\[[^\]]*\]\s*)?(?:protected\s+)?(?:theorem|lemma)\s+([^\s:({\[]+)", line):
                name = ".".join([*space, m.group(1)])
                used = len(re.findall(rf"\b{re.escape(m.group(1).split('.')[-1])}\b", (ROOT / p).read_text())) > 1
                if name not in listed and not used:
                    out.append(f"{p}: add this line to {home.relative_to(ROOT)}/Audit.lean so that the proof is audited:  #print axioms {name}")
    return out


# --------------------------------------------------------------------------------- the model, at its default settings
def off_check(base):
    """A small world run by the base's model/world.py and by yours, at the default settings: every number the same."""
    os.environ["OVERRIDE"], os.environ["OMP_NUM_THREADS"] = "", "1"
    model = ROOT / "model"
    sys.path.insert(0, str(model))
    os.chdir(model)
    import numpy as np

    def run(name, src):
        tmp = model / f"_{name}_tmp.py"
        tmp.write_text(src)
        try:
            spec = importlib.util.spec_from_file_location(name, tmp)
            m = importlib.util.module_from_spec(spec)
            sys.modules[name] = m
            spec.loader.exec_module(m)
            m.N_LEARNERS = 200
            w = m.build(0)
            for _ in range(8):
                m.school_day(w)
        finally:
            tmp.unlink()
        s = {k: v for k, v in vars(w).items() if isinstance(v, np.ndarray)}
        return s | {f"log {k}": np.concatenate(v) if v else np.zeros(0) for k, v in w.log.items()}
    a = run("world_before", subprocess.run(["git", "show", f"{base}:model/world.py"], cwd=ROOT, capture_output=True, text=True,
                                           check=True).stdout)
    b = run("world_now", (model / "world.py").read_text())
    moved = [k for k in a if k not in b or a[k].tobytes() != b[k].tobytes()]
    print("the same" if not moved else f"{len(moved)} of {len(a)} records differ, first: {', '.join(moved[:5])}")
    return 1 if moved else 0


# --------------------------------------------------------------------------------------------- which check for which file
def plan(files, base):
    """[(what it asks, command or list of problems, what to do when it fails, needs numpy)]"""
    def hit(rx):
        return sorted(f for f in files if re.match(rx, f))
    py = sys.executable
    out = [("No paper, data file or large file is added", copied_files, None, False),
           ("Every file can be read", readable, "Fix the line it names.", False)]
    if hit(r".*\.md$"):
        out.append(("Links between documents work", broken_links, "Correct the path.", False))
    entries = [f for f in hit(r"contributing/(papers|datasets|summaries|rivals)/") if not Path(f).name.startswith("_")
               and not f.endswith("README.md")]
    if entries:
        rivals = any(f.startswith("contributing/rivals/") for f in entries)
        out.append(("The entries you added are complete", [py, "tools/check_entries.py", *(["--rivals"] if rivals else []), *entries],
                    "Each line above says what to write. The README in the file's folder explains the fields.", rivals))
    for p in hit(r"contributing/parts/[^/]+\.py$"):
        out.append((f"Your part plugs in and keeps its promises: {p}", [py, "tools/try_part.py", p, "--quick"],
                    "Each line above says what to write. Run it without --quick to see what your part changes (contributing/parts/README.md).", True))
    if hit(r"contributing/parts/sheets/|tools/(try_part|part_plugs)\.py$|model/world\.py$"):
        out.append(("The part sheets match the simulator's code", [py, "tools/try_part.py", "--sheets"],
                    "Bring the sheet in contributing/parts/sheets/ and the plug in tools/part_plugs.py in line with the function.", True))
    if hit(r"steward/|checks/test_contributing"):
        out.append(("The summary script protects small groups", [py, "checks/test_contributing.py"],
                    "Read the failing check in checks/test_contributing.py; it states the rule that broke.", True))
    if hit(r"steward/(run\.py|schema|example|verdicts)"):
        out.append(("The steward kit runs on its example", [py, "steward/run.py", "validate", "steward/example-synthetic.json"],
                    "steward/README.md describes the data shape.", False))
    if hit(r"experiments/"):
        out.append(("A study's plan was committed before its results", [py, "tools/check_prereg.py"],
                    "Commit preregistration.md by itself first, then the results in a later commit (experiments/README.md). If it says the "
                    "copy is shallow, run: git fetch --unshallow", False))
    if hit(r"model/world\.py$"):
        out += [("With your switch off, the model gives the same numbers as before", [py, __file__, "--off-check", base],
                 "Put the new rule behind a setting that is off by default, and draw its random numbers from a stream of its own "
                 "(contributing/rivals/README.md, 'Into the simulator').", True),
                ("Every constant and function has an owner", [py, "model/mechanism_map.py", "--check"],
                 "Add each new name to model/mechanism_map.yaml with the mechanism it belongs to, then run: python3 model/mechanism_map.py "
                 "--refresh. If it says an anchor matches 0 statements, you edited a line that the proofs or records point at: put that line "
                 "back and add your rule beside it.", True),
                ("The machine-checked description still matches the code", [py, "tools/check_spec_drift.py"],
                 "You changed a function that has a proof. Say why the proof still holds in formal/supports/LearnerSimSpec/SPEC.json, under "
                 "'unchanged', or ask a maintainer in the pull request to do it.", False)]
    if hit(r"model/(world\.py|constants(-new)?\.yaml|constants_(registry|new)\.py)$"):
        out.append(("Every constant is in the list of constants", [py, "model/constants_registry.py", "--check"],
                    "A new switch that is off by default goes into model/constants-new.yaml, whose first lines say how: the name, the value, "
                    "what it means, its source, its range, and the test that shows that it does nothing while it is off. "
                    "'NONE' is an honest source.", False))
    if hit(r"model/(world\.py|plain_names\.yaml|plain_names\.py|constants(-new)?\.yaml|mechanisms\.yaml|targets.*\.yaml)$"):
        out.append(("Every name has a plain name", [py, "model/plain_names.py", "--check"],
                    "Add the entry it names to model/plain_names.yaml: two to six plain words and one or two sentences.", True))
    if hit(r"model/(mechanisms\.yaml|mechanisms_registry\.py)$"):
        out.append(("The mechanism records are complete", [py, "model/mechanisms_registry.py", "--check"],
                    "Each line above names the record and the missing part.", True))
    if hit(r"model/targets") or hit(r"checks/(fast-targets|plants|reference)"):
        out.append(("Changes to what the model is judged against are listed", [py, "tools/check_band_review.py", "--base", base],
                    "", False))
    if hit(r"(model|checks|tools|shared|experiments|extras)/.*\.py$"):
        out.append(("No script reads part of the target list as if it were all of it", [py, "tools/check_targets_reads.py"],
                    "Load targets with targets_files.load() (model/targets_files.py).", False))
    if hit(r"(model|checks|experiments|decisions|extras)/"):
        out.append(("No held-out result is written down", [py, "tools/check_sealed_values.py"],
                    "Some results are kept back to test the model fairly, and their numbers may not appear here. Take the number out of the "
                    "file it names.", False))
    for t in hit(r"checks/test_\w+\.py$"):
        if t != "checks/test_contributing.py":
            out.append((f"Your test passes: {t}", [py, t], "Run it by itself to see the whole message.", True))
    if hit(r"tools/site/|site/(?!explorer)"):
        out.append(("The website's pages match their sources", [py, "tools/site/build.py", "--check"],
                    "Edit tools/site/src/, not site/. Then run: python3 tools/site/build.py --offline", False))
    lean = hit(r"formal/.*\.lean$")
    if lean:
        out.append(("Every new proof is built and audited", unaudited, None, False))
        if any(not f.startswith("formal/supports/") for f in lean):
            out.append(("The proofs in formal/ hold", ["sh", "-c", "cd formal && lake build && lake env lean -DwarningAsError=true Audit.lean > "
                        "axioms.txt; r=$?; [ $r = 0 ] && python3 check_axioms.py axioms.txt; r=$?; rm -f axioms.txt; exit $r"],
                        "Lean names the file and the line. 'sorry' marks a gap and is refused.", False))
    return out


def reminders(files, base):
    out = []
    if any(re.match(r"model/(constants|mechanisms|plain_names|mechanism_map|targets.*)\.yaml$", f) for f in files) and "site/explorer.html" not in files:
        out.append("The website shows these records. Rebuild it and commit the result:\n      python3 tools/build_explorer.py && "
                   "python3 tools/site/build.py --offline && python3 model/release/component_appendix.py")
    if "model/world.py" in files:
        out.append("GitHub also runs the simulator's own tests, about twenty minutes. If one fails and you cannot see why, ask in the pull request.")
    if any(f.startswith("formal/supports/") for f in files):
        out.append("formal/supports/ needs Mathlib, a large download, so its proofs are checked on GitHub.")
    if any(re.match(r"model/targets|checks/(fast-targets|plants|reference)", f) for f in files):
        out.append("You changed what the model is judged against. That needs a written review and a label that only a maintainer can add, "
                   "so the check named contributor-checks stays red until then. That is expected. Say in the pull request why the change is right.")
    return out


def run(step, files, new, env):
    title, what, fix, numpy = step
    t = time.time()
    if callable(what):
        found = what(files, new) if what is copied_files else what(files)
        return title, "FAIL" if found else "ok", "\n".join(found), fix, time.time() - t
    if numpy and importlib.util.find_spec("numpy") is None:
        return title, "not run", f"It needs the model's own versions. Install them with:  {INSTALL}", None, 0
    if what[0] == "sh" and not shutil.which("lake"):
        return title, "not run", "Lean is not installed here, so GitHub will check the proofs. To check them yourself see contributing/proofs.md", None, 0
    try:
        r = subprocess.run(what, cwd=ROOT, env=env, capture_output=True, text=True, timeout=600)
    except subprocess.TimeoutExpired:
        return title, "FAIL", "it ran for ten minutes and was stopped", fix, time.time() - t
    text = [x for x in (r.stdout + r.stderr).strip().splitlines() if x.strip() and not x.startswith(("NOTE", "note:", "Traceback", "  File"))]
    cut = max((i for i, x in enumerate(text) if x.lstrip().startswith("FAILURES")), default=max(len(text) - 12, 0))
    return title, "FAIL" if r.returncode else "ok", "\n".join(x[:400] for x in (text[cut:][:12] if r.returncode else [])), fix, time.time() - t


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--off-check", metavar="COMMIT", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.off_check:
        return off_check(a.off_check)
    if importlib.util.find_spec("yaml") is None:
        sys.exit("This needs PyYAML. Install it with:  python3 -m pip install pyyaml")
    ref, base = find_base(a.base)
    files, new = changed_files(base)
    if not files:
        print(f"Nothing differs from {ref}. Make your change, save it, and run this again.")
        return 0
    print(f"{len(files)} file(s) changed since {ref}:")
    for f in sorted(files)[:15]:
        print(f"  {f}")
    if len(files) > 15:
        print(f"  and {len(files) - 15} more")
    steps = plan(files, base)
    if a.list:
        print("\nThese checks would run:")
        for s in steps:
            print(f"  {s[0]}")
        return 0
    print()
    env = dict(os.environ, OMP_NUM_THREADS="1", OVERRIDE="")
    counts = {"ok": 0, "FAIL": 0, "not run": 0}
    with ThreadPoolExecutor(max(1, min(4, os.cpu_count() or 1))) as pool:
        for title, status, text, fix, secs in pool.map(lambda s: run(s, files, new, env), steps):
            counts[status] += 1
            print(f"{status:<8} {title}" + (f"  ({secs:.0f} s)" if secs >= 1 else ""), flush=True)
            for line in text.splitlines():
                print(f"           {line}")
            if status == "FAIL" and fix:
                print(f"         What to do: {fix}")
    for r in reminders(files, base):
        print(f"\nnote     {r}")
    if counts["FAIL"]:
        print(f"\n{counts['FAIL']} check(s) need work. Stuck? Open the pull request anyway and say where: that is a fine way to ask.")
        return 1
    print("\nReady." + (f" {counts['not run']} check(s) are left to GitHub." if counts["not run"] else "")
          + " Commit, push, and open a pull request to the dev branch (CONTRIBUTING.md, 'What happens next').")
    return 0


if __name__ == "__main__":
    sys.exit(main())
