"""GitHub's job that builds one page may commit that page and nothing else, and says so in fixed words (tools/save_built_page.py, .github/workflows/build-page.yml).

On a made-up page in a made-up repository, with a made-up copy of it to push to. The real page is never opened, and nothing leaves this machine.

  J1 a changed page is committed, alone, on top of the commit it was built from; the same for a page that is new
  J2 nothing changed: nothing is committed
  J3 every stop leaves the branch as it was: another file changed, added, deleted or staged; a commit made by the build; the page deleted, a link or a program;
     a branch that moved on; dev, main or a name that isn't a branch; a push that is refused
  J4 whatever happens, one line comes out, it is one of the fixed ones, and it holds neither the page's text, nor a file's name, nor the token
  J5 the workflow: started by the label alone, never for a fork, dev or main, on drafts only; writes in that one job and nothing but contents; actions pinned
     to full hashes; no pull_request_target, secret or artifact; the build has no token and prints nothing
  J6 marking a pull request ready starts ci.yml and formal.yml, which is how the checks come to run on the page's commit
  PLANTED FAULTS a script that commits whatever changed is caught by J3; each rule of J5 is broken once and caught

Standard library and PyYAML.
    python3 checks/test_save_built_page.py          # seconds; exit 1 if any check fails
"""
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import save_built_page as S  # noqa: E402

FLOWS = ROOT / ".github" / "workflows"
TEXT, TOKEN, OTHER = "a line of the made-up page", "made-up-token", "model/other-file.py"
LINES = {f"::{'notice' if k in ('built', 'unchanged') else 'error'} title=The component appendix::{w}" for k, w in S.WORDS.items()}
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + str(more)[:500]}", flush=True)
    if not ok:
        FAILED.append(name)


def git(at, *args):
    env = {**os.environ, **S.WHO, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    return subprocess.run(["git", *args], cwd=at, env=env, check=True, capture_output=True, text=True).stdout.strip()


def write(at, path, text):
    (at / path).parent.mkdir(parents=True, exist_ok=True)
    (at / path).write_text(text)


def case(act, branch="topic", old_page=True, to=None):
    """Make a repository, let `act` play the build, then save. Returns what was said, and what the pushed branch holds that is new: [(commit's files, parent is start)]."""
    with tempfile.TemporaryDirectory() as d:
        work, far = Path(d) / "work", Path(d) / "far.git"
        work.mkdir()
        git(d, "init", "-q", "--bare", str(far))
        git(work, "init", "-q", "-b", "topic")
        write(work, OTHER, "x = 1\n")
        write(work, ".gitignore", "__pycache__/\n")
        if old_page:
            write(work, S.PAGE, "old\n")
        git(work, "add", "-A")
        git(work, "commit", "-q", "-m", "start")
        start = git(work, "rev-parse", "HEAD")
        for b in ("topic", "dev", "main"):
            git(work, "push", "-q", str(far), f"HEAD:refs/heads/{b}")
        act(work, far)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = S.say(S.save(work, branch, start, to or str(far), TOKEN))
        new = [(git(far, "show", "--name-only", "--format=", c).split("\n"), git(far, "rev-parse", c + "^") == start)
               for c in git(far, "rev-list", "--branches", f"^{start}").split()]
        return out.getvalue(), err.getvalue(), code, new


def page(work, far=None):
    write(work, S.PAGE, TEXT + "\n")


def and_(*acts):
    def go(work, far):
        for a in acts:
            a(work, far)
    return go


def link(work, far):
    (work / S.PAGE).unlink()
    (work / S.PAGE).symlink_to(work / OTHER)


def folder_link(work, far):
    """The page's folder swapped for a link to one outside the repository."""
    page(work)
    (work / S.PAGE).parent.rename(work.parent / "elsewhere")
    (work / S.PAGE).parent.symlink_to(work.parent / "elsewhere")


def moved(work, far):
    git(work, "commit", "-q", "--allow-empty", "-m", "somebody else's")
    git(work, "push", "-q", str(far), "HEAD:refs/heads/topic")
    git(work, "reset", "-q", "--hard", "HEAD^")


def refuse(work, far):
    hook = far / "hooks" / "pre-receive"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(f"#!/bin/sh\necho '{TEXT}' >&2\nexit 1\n")
    hook.chmod(0o755)


def tempting_hook(work, far):
    """A hook the build left behind, which would add a file to the commit."""
    hook = work / ".git" / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text(f"#!/bin/sh\necho 'x = 9' > {OTHER}\ngit add {OTHER}\n")
    hook.chmod(0o755)


STOPS = {  # what happened: (the build, the word, more)
    "another file changed too": (and_(page, lambda w, f: write(w, OTHER, "x = 2\n")), "other", {}),
    "only another file changed": (lambda w, f: write(w, OTHER, "x = 2\n"), "other", {}),
    "a new file too": (and_(page, lambda w, f: write(w, "model/out/release/more.md", "m")), "other", {}),
    "another file deleted": (and_(page, lambda w, f: (w / OTHER).unlink()), "other", {}),
    "another file already staged": (and_(page, lambda w, f: write(w, OTHER, "x = 2\n"), lambda w, f: git(w, "add", OTHER)), "other", {}),
    "the build made a commit": (and_(page, lambda w, f: git(w, "commit", "-qam", "own")), "other", {}),
    "the page deleted": (lambda w, f: (w / S.PAGE).unlink(), "kind", {}),
    "the page is a link": (link, "kind", {}),
    "the page's folder is a link": (folder_link, "other", {}),
    "the page is a program": (and_(page, lambda w, f: (w / S.PAGE).chmod(0o755)), "kind", {}),
    "the branch moved on": (and_(moved, page), "moved", {}),
    "the branch isn't there": (page, "moved", {"branch": "gone"}),
    "dev": (page, "branch", {"branch": "dev"}),
    "main": (page, "branch", {"branch": "main"}),
    "a full name for dev": (page, "branch", {"branch": "refs/heads/dev"}),
    "an option for a branch": (page, "branch", {"branch": "--force"}),
    "two names in one": (page, "branch", {"branch": "topic:dev"}),
    "the push is refused": (and_(refuse, page), "refused", {}),
    "nowhere to push to": (page, "refused", {"to": "/nowhere/at/all"}),
}
SAID = []


def stops():
    """The stops that did something else than stop."""
    bad = []
    for name, (act, word, more) in STOPS.items():
        out, err, code, new = case(act, **more)
        SAID.append((out, err))
        ours = [n for n in new if n[0] != [""]]  # `moved` pushes an empty commit of its own
        if out.strip().split("::")[-1] != S.WORDS[word] or code != 1 or ours:
            bad.append((name, out.strip(), code, new))
    return bad


def faults(text):
    """What is wrong with the workflow, by the rules of J5."""
    flow, bad = yaml.safe_load(text), []
    code = re.sub(r"(?m)^\s*#.*$|\s+# .*$", "", text)
    jobs = list(flow["jobs"].values())
    steps = [s for j in jobs for s in j["steps"]]
    cond = " ".join(jobs[0].get("if", "").split())
    if flow[True] != {"pull_request": {"types": ["labeled"]}}:  # YAML reads the key `on` as true
        bad.append("trigger")
    for part in ("github.event.label.name == 'build-page'", "github.event.pull_request.head.repo.full_name == github.repository", "github.event.pull_request.base.ref == 'dev'",
                 "github.event.pull_request.head.ref != 'dev'", "github.event.pull_request.head.ref != 'main'", "github.event.pull_request.draft"):
        if part not in cond.split(" && "):
            bad.append(f"condition {part.split('.')[-1]}")
    if flow.get("permissions") != {} or len(jobs) != 1 or jobs[0].get("permissions") != {"contents": "write"}:
        bad.append("rights")
    if any("uses" in s and not re.fullmatch(r"actions/(checkout|setup-python)@[0-9a-f]{40}", s["uses"]) for s in steps):
        bad.append("actions")
    if re.search(r"pull_request_target|secrets\b|artifact|workflow_run|upload|cache", code):
        bad.append("words")
    if [s["with"].get("persist-credentials") for s in steps if "checkout" in s.get("uses", "")] != [False]:
        bad.append("kept token")
    if code.count("github.token") != 1 or "PAGE_TOKEN" not in steps[-1].get("env", {}) or "env" in flow or "env" in jobs[0]:
        bad.append("token")
    runs = [s["run"] for s in steps if "run" in s]
    if any("${{" in r for r in runs):
        bad.append("event text in a command")
    if any("> /dev/null 2>&1" not in r for r in runs if "save_built_page.py --branch" not in r):
        bad.append("output")
    return bad


BREAK = {  # one rule broken at a time: (from, to, what is seen)
    "another trigger": ("types: [labeled]", "types: [labeled, synchronize]", "trigger"),
    "outsiders' code with rights": ("  pull_request:\n", "  pull_request_target:\n", "words"),
    "forks": ("      && github.event.pull_request.head.repo.full_name == github.repository\n", "", "condition repository"),
    "any label": ("github.event.label.name == 'build-page'", "true", "condition name == 'build-page'"),
    "either is enough": ("&& github.event.pull_request.draft", "|| github.event.pull_request.draft", "condition draft"),
    "rights everywhere": ("permissions: {}", "permissions:\n  contents: write", "rights"),
    "more rights": ("      contents: write", "      contents: write\n      actions: write", "rights"),
    "an action by its version": ("actions/checkout@9f698171ed81b15d1823a05fc7211befd50c8ae0", "actions/checkout@v6", "actions"),
    "the token kept for the build": ("persist-credentials: false", "persist-credentials: true", "kept token"),
    "the token given to the build": ("      - name: Build the page, without the token and without a word\n", "      - name: Build\n        env:\n          PAGE_TOKEN: ${{ github.token }}\n", "token"),
    "the branch's name in a command": ('--branch "$BRANCH"', "--branch ${{ github.head_ref }}", "event text in a command"),
    "the build's own output": ("component_appendix.py > /dev/null 2>&1", "component_appendix.py", "output"),
}


def main():
    for name, kw in (("changed", {}), ("new", {"old_page": False})):
        out, err, code, new = case(page, **kw)
        SAID.append((out, err))
        check(f"J1 a {name} page is committed, alone, on top of where it was built", (out.strip().split("::")[-1], code, new) == ("built", 0, [([S.PAGE], True)]), (out, code, new))
    out, err, code, new = case(and_(tempting_hook, page))
    SAID.append((out, err))
    check("J1 a hook left behind by the build adds nothing", new == [([S.PAGE], True)], new)
    out, err, code, new = case(lambda w, f: write(w, "model/__pycache__/x.pyc", "x"))
    SAID.append((out, err))
    check("J2 nothing changed: nothing is committed", (out.strip().split("::")[-1], code, new) == ("unchanged", 0, []), (out, code, new))
    bad = stops()
    check(f"J3 each of {len(STOPS)} stops commits nothing and says why", not bad, bad)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = S.main(["--failed"])
    SAID.append((out.getvalue(), ""))
    check("J3 a failed build stops the job", code == 1 and S.WORDS["failed"] in out.getvalue())
    check("J4 one fixed line comes out, whatever happens", len(SAID) > 20 and all(o.strip() in LINES and o.count("\n") == 1 and not e for o, e in SAID), SAID)
    check("J4 and none holds the page's text, a file's name or the token", not any(x in line for line in LINES for x in (TEXT, TOKEN, OTHER, S.PAGE)))

    text = (FLOWS / "build-page.yml").read_text()
    check("J5 the workflow keeps to its rules", faults(text) == [], faults(text))
    for name in ("ci", "formal"):
        flow = yaml.safe_load((FLOWS / f"{name}.yml").read_text())
        types = set(flow[True]["pull_request"].get("types") or [])
        check(f"J6 marking a pull request ready starts {name}.yml, and what started it before still does", {"opened", "synchronize", "reopened", "ready_for_review"} <= types, types)

    real = S.changed
    S.changed = lambda root: [S.PAGE] if real(root) else []  # doesn't look at what else changed
    seen = {name for name, *_ in stops()}
    S.changed = real
    check("PLANTED FAULT a script that doesn't look for other files is caught", {"another file already staged", "only another file changed"} & seen, seen)
    for name, (a, b, want) in BREAK.items():
        assert text.count(a) == 1, name
        got = faults(text.replace(a, b))
        check(f"PLANTED FAULT {name} is caught", any(g.startswith(want) for g in got), got)
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
