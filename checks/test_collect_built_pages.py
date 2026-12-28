"""GitHub's job that builds the website's pages hands over those pages and nothing else (tools/collect_built_pages.py, .github/workflows/build-site.yml).

On made-up pages in a made-up repository. No real page is opened.

  C1 the changed pages are copied as they are, and no other; every page that is out of date is named, the component appendix without being copied
  C2 nothing changed: nothing is copied
  C3 every stop copies nothing: another file changed, added or deleted; a commit made by the build; a page deleted or a link; a file name that isn't text;
     a folder that is there already
  C4 one line comes out, made of fixed words and of names from the two lists, never the pages' text; the repository is left as the build left it
  C5 the workflow is held to its exact words: started by its label, never for a fork, rights to read and no more, one artifact for one day
  C6 the list of pages is the website's own
  PLANTED FAULTS the script and the workflow are broken in one place at a time, and each is caught

Standard library and PyYAML.
    python3 checks/test_collect_built_pages.py          # seconds; exit 1 if any check fails
"""
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import types
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "checks")]
import collect_built_pages as P  # noqa: E402
from test_save_built_page import and_, git, write  # noqa: E402

TEXT, OTHER = "a line of the made-up page", "model/other-file.py"
EXPLORER, INDEX = "site/explorer.html", "site/index.html"
FLOW = ROOT / ".github" / "workflows" / "build-site.yml"
NAMES = "|".join(map(re.escape, (*P.HANDED_OVER, P.APPENDIX)))
LINE = re.compile(rf"::(notice|error) title=The website's pages::(({'|'.join(map(re.escape, P.STOPPED.values()))})|(unchanged|built: ({NAMES})(, ({NAMES}))*)"
                  rf"(; also out of date, for the label build-page: {re.escape(P.APPENDIX)})?)\n")
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + str(more)[:500]}", flush=True)
    if not ok:
        FAILED.append(name)


def edit(path, text=TEXT):
    return lambda work, into: write(work, path, text)


def link(work, into):
    (work / EXPLORER).unlink()
    (work / EXPLORER).symlink_to(work / OTHER)


def case(act):
    """Let `act` play the build. Returns (what was said, the exit code, {path: text} that was handed over, whether the repository stayed as it was)."""
    with tempfile.TemporaryDirectory() as d:
        work, into = Path(d) / "work", Path(d) / "out" / "built-pages"
        work.mkdir()
        git(work, "init", "-q")
        for p in (OTHER, EXPLORER, INDEX, P.APPENDIX, "site/wiki-links.json"):
            write(work, p, "old")
        git(work, "add", "-A")
        git(work, "commit", "-q", "-m", "start")
        start = git(work, "rev-parse", "HEAD")
        act(work, into)
        before = git(work, "status", "--porcelain"), git(work, "rev-parse", "HEAD")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = P.say(*P.collect(work, start, into))
        given = {str(f.relative_to(into)): f.read_text() for f in into.rglob("*") if f.is_file()} if into.is_dir() else {}
        return out.getvalue() + err.getvalue(), code, given, before == (git(work, "status", "--porcelain"), git(work, "rev-parse", "HEAD"))


GOOD = {  # the build: (what is said, what is handed over)
    "one page": (edit(EXPLORER), f"built: {EXPLORER}", {EXPLORER: TEXT}),
    "two pages": (and_(edit(EXPLORER), edit(INDEX)), f"built: {EXPLORER}, {INDEX}", {EXPLORER: TEXT, INDEX: TEXT}),
    "a page and the appendix": (and_(edit(EXPLORER), edit(P.APPENDIX)), f"built: {EXPLORER}; also out of date, for the label build-page: {P.APPENDIX}", {EXPLORER: TEXT}),
    "the appendix alone": (edit(P.APPENDIX), f"unchanged; also out of date, for the label build-page: {P.APPENDIX}", {}),
    "nothing": (lambda w, i: None, "unchanged", {}),
}
STOPS = {
    "another file too": (and_(edit(EXPLORER), edit(OTHER)), "other"),
    "a data file of the site": (and_(edit(EXPLORER), edit("site/wiki-links.json")), "other"),
    "a new file": (and_(edit(EXPLORER), edit("site/extra.html")), "other"),
    "another file deleted": (and_(edit(EXPLORER), lambda w, i: (w / OTHER).unlink()), "other"),
    "a commit by the build": (and_(edit(EXPLORER), lambda w, i: git(w, "commit", "-qam", "own")), "other"),
    "a page deleted": (lambda w, i: (w / EXPLORER).unlink(), "kind"),
    "a page is a link": (link, "kind"),
    "a file name that isn't text": (and_(edit(EXPLORER), lambda w, i: Path(os.fsdecode(os.fsencode(w) + b"/site/\xff.html")).write_text("m")), "refused"),
    "a folder that is there already": (and_(edit(EXPLORER), lambda w, i: write(i, "x", "somebody's")), "refused"),
}


def behaves():
    """What the script does wrong."""
    bad = []
    for name, (act, words, want) in GOOD.items():
        said, code, given, same = case(act)
        if said.strip().split("::")[-1] != words or code or given != want or not same or not LINE.fullmatch(said):
            bad.append((name, said, code, given))
    for name, (act, why) in STOPS.items():
        said, code, given, same = case(act)
        given.pop("x", None)
        if said.strip().split("::")[-1] != P.STOPPED[why] or code != 1 or given or not same or not LINE.fullmatch(said):
            bad.append((name, said, code, given))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = P.main(["--failed"])
    if code != 1 or not LINE.fullmatch(out.getvalue()) or P.STOPPED["failed"] not in out.getvalue():
        bad.append(("a failed build", out.getvalue(), code))
    return bad


MUTANTS = {
    "it doesn't look for other files": ("if set(paths) - {*HANDED_OVER, APPENDIX}:", "if False:"),
    "it hands the appendix over": ("[p for p in paths if p in HANDED_OVER]", "list(paths)"),
    "it doesn't name the appendix": ("        if named:\n", "        if False:\n"),
    "it follows links": ("if f.resolve() != root / p or not f.exists() or not stat.S_ISREG(f.lstat().st_mode):", "if not f.exists():"),
    "it doesn't see a commit": ('if git(root, "rev-parse", "HEAD").strip() != start:', "if False:"),
    "it takes any folder": ("into.mkdir(parents=True)", "into.mkdir(parents=True, exist_ok=True)"),
    "it lets an error through": ("except Exception:", "except KeyError:"),
}


def broken(a, b):
    global P
    text = Path(P.__file__).read_text()
    assert text.count(a) == 1, a
    kept, new = P, types.ModuleType("collect_broken")
    new.__file__ = kept.__file__
    exec(compile(text.replace(a, b), "collect_broken", "exec"), new.__dict__)  # noqa: S102
    P = new
    try:
        return behaves()
    except Exception as e:
        return [type(e).__name__]
    finally:
        P = kept


SHA = "${{ github.event.pull_request.head.sha }}"
WANT = {
    "name": "build-site", True: {"pull_request": {"types": ["labeled"]}}, "permissions": {},  # YAML reads the key `on` as true
    "concurrency": {"group": "build-site-${{ github.event.pull_request.number }}", "cancel-in-progress": False},
    "jobs": {"build-site": {
        "if": "github.event.label.name == 'build-site' && github.event.pull_request.head.repo.full_name == github.repository && github.event.pull_request.base.ref == 'dev'",
        "runs-on": "ubuntu-24.04", "timeout-minutes": 15, "permissions": {"contents": "read"},
        "steps": [
            {"uses": "actions/checkout", "with": {"ref": SHA, "persist-credentials": False}},
            {"uses": "actions/setup-python", "with": {"python-version": "3.13"}},
            {"name": "Install the pinned versions", "run": "python3 -m pip install -q -r model/requirements.txt > /dev/null 2>&1"},
            {"name": "Build the pages, without a word", "run": "(python3 tools/site/build.py --offline && python3 tools/build_explorer.py && python3 model/release/component_appendix.py) "
                                                               "> /dev/null 2>&1 || python3 tools/collect_built_pages.py --failed"},
            {"name": "Collect the changed pages, or stop", "env": {"START": SHA}, "run": 'python3 tools/collect_built_pages.py --start="$START" --into="$RUNNER_TEMP/built-pages"'},
            {"uses": "actions/upload-artifact", "with": {"name": "built-pages", "path": "${{ runner.temp }}/built-pages", "if-no-files-found": "ignore", "retention-days": 1}},
        ]}},
}


def as_wanted(text):
    """Is the workflow exactly WANT, with every action pinned to a full hash?"""
    flow = yaml.safe_load(text)
    for job in flow["jobs"].values():
        for step in job["steps"]:
            if "uses" in step:
                step["uses"], _, pin = step["uses"].partition("@")
                if not re.fullmatch(r"[0-9a-f]{40}", pin):
                    return False
    return flow == WANT


BREAK = {
    "forks": ("      && github.event.pull_request.head.repo.full_name == github.repository\n", ""),
    "outsiders' code with rights": ("  pull_request:\n", "  pull_request_target:\n"),
    "a right to write": ("      contents: read", "      contents: write"),
    "an action by its version": ("actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02", "actions/upload-artifact@v4"),
    "the whole repository handed over": ("path: ${{ runner.temp }}/built-pages", "path: ."),
    "an artifact that stays": ("retention-days: 1", "retention-days: 90"),
    "the builds' own output": (") > /dev/null 2>&1 ||", ") ||"),
    "a failed build passed over": ("|| python3 tools/collect_built_pages.py --failed", "|| true"),
    "a step after a failed one": ("      - name: Collect the changed pages, or stop\n", "      - name: Collect the changed pages, or stop\n        if: always()\n"),
}


def main():
    bad = behaves()
    check(f"C1 to C4 the script does what it says: {len(GOOD)} builds and {len(STOPS) + 1} ways to stop", not bad, bad)
    text = FLOW.read_text()
    check("C5 the workflow is what this test says, word for word", as_wanted(text))
    own = subprocess.run(["git", "ls-files", "site/*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    check("C6 the list of pages is the website's own", sorted(P.HANDED_OVER) == sorted(own), set(own) ^ set(P.HANDED_OVER))
    for name, (a, b) in MUTANTS.items():
        check(f"PLANTED FAULT {name}: caught", bool(broken(a, b)))
    for name, (a, b) in BREAK.items():
        assert text.count(a) == 1, name
        check(f"PLANTED FAULT {name}: caught", not as_wanted(text.replace(a, b)))
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
