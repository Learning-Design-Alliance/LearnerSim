"""GitHub's job that builds one page may commit that page and nothing else, and says so in fixed words (tools/save_built_page.py, .github/workflows/build-page.yml).

On a made-up page in a made-up repository, with a made-up copy of it to push to. The real page is never opened, and nothing leaves this machine.

  J1 a changed page is committed, alone, on top of the commit it was built from; the same for a page that is new
  J2 nothing changed: nothing is committed
  J3 every stop leaves the branch as it was: another file changed, added, deleted or staged; a commit made by the build; the page deleted, a link or a program;
     a branch that moved on; dev, main or a name that isn't a branch; a push that is refused; a file name that isn't text; a pull request that is no
     longer an open draft, at the start or just before the push, or GitHub not saying
  J4 whatever happens, one line comes out, it is one of the fixed ones, and it holds neither the page's text, nor a file's name, nor the token
  J5 the workflow: started by the label alone, never for a fork, dev or main, on drafts only; writes in that one job and nothing but contents; actions pinned
     to full hashes; no pull_request_target, secret or artifact; the build has no token and prints nothing; no step may run after a failed one
  J6 marking a pull request ready starts ci.yml and formal.yml, which is how the checks come to run on the page's commit
  J7 git is never told to force a push, never finds the token in its environment, and never gets it in a command line
  PLANTED FAULTS the script and the workflow are broken in one place at a time, and each is caught

Standard library and PyYAML.
    python3 checks/test_save_built_page.py          # seconds; exit 1 if any check fails
"""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import types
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


def case(act, branch="topic", old_page=True, to=None, says=(True, True)):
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
            code = watched(lambda: S.say(S.save(work, branch, start, to or str(far), turns(says), TOKEN)))
        new = [(git(far, "show", "--name-only", "--format=", c).split("\n"), git(far, "rev-parse", c + "^") == start)
               for c in git(far, "rev-list", "--branches", f"^{start}").split()]
        return out.getvalue(), err.getvalue(), code, new


LEAKS = []


def watched(do):
    """Run it with the token in the environment, as in the job, and look at every call of git: LEAKS gets what J7 forbids."""
    real, kept = S.subprocess.run, os.environ.get("PAGE_TOKEN")

    def run(args, **k):
        if "PAGE_TOKEN" in k["env"]:
            LEAKS.append("token in the environment")
        if any(TOKEN in a for a in args):
            LEAKS.append("token in a command")
        if args[1] == "push" and any(a.startswith(("--force", "-f", "+", "--mirror", "--delete")) for a in args[2:]):
            LEAKS.append("a forced push")
        return real(args, **k)
    S.subprocess = types.SimpleNamespace(run=run)
    os.environ["PAGE_TOKEN"] = TOKEN
    try:
        return do()
    finally:
        S.subprocess = subprocess
        os.environ.pop("PAGE_TOKEN") if kept is None else os.environ.update(PAGE_TOKEN=kept)


def turns(says):
    """GitHub's answers on whether it is still a draft, one after another. None: it gives none."""
    left = list(says)

    def ask():
        a = left.pop(0)
        if a is None:
            raise OSError(TOKEN)
        return a
    return ask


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
    "a file name that isn't text": (and_(page, lambda w, f: Path(os.fsdecode(os.fsencode(w) + b"/model/\xff.md")).write_text("m")), "refused", {}),
    "no longer a draft": (page, "ready", {"says": (False, False)}),
    "marked ready while the job ran": (page, "ready", {"says": (True, False)}),
    "GitHub doesn't say": (page, "silent", {"says": (None, None)}),
    "GitHub falls silent just before the push": (page, "silent", {"says": (True, None)}),
}
SAID = []


def end(out):
    return out.strip().split("::")[-1]


def stops():
    """The stops that did something else than stop."""
    bad = []
    for name, (act, word, more) in STOPS.items():
        out, err, code, new = case(act, **more)
        SAID.append((out, err))
        ours = [n for n in new if n[0] != [""]]  # `moved` pushes an empty commit of its own
        if end(out) != S.WORDS[word] or code != 1 or ours:
            bad.append((name, out.strip(), code, new))
    return bad


def behaves():
    """What the script does wrong: {check: what was seen}."""
    del SAID[:], LEAKS[:]
    bad = {}
    for name, act, kw in (("a changed page", page, {}), ("a new page", page, {"old_page": False}), ("a hook left behind by the build", and_(tempting_hook, page), {})):
        out, err, code, new = case(act, **kw)
        SAID.append((out, err))
        if (end(out), code, new) != ("built", 0, [([S.PAGE], True)]):
            bad[f"J1 {name}: the page is committed, alone, on top of where it was built"] = out, code, new
    out, err, code, new = case(lambda w, f: write(w, "model/__pycache__/x.pyc", "x"))
    SAID.append((out, err))
    if (end(out), code, new) != ("unchanged", 0, []):
        bad["J2 nothing changed: nothing is committed"] = out, code, new
    if wrong := stops():
        bad["J3 every stop commits nothing and says why"] = wrong
    real = S.changed
    S.changed = lambda root: [S.PAGE]  # as if another file had been staged after the look at what changed
    try:
        out, err, code, new = case(and_(page, lambda w, f: write(w, OTHER, "x = 2\n"), lambda w, f: git(w, "add", OTHER)))
    finally:
        S.changed = real
    SAID.append((out, err))
    if (end(out), code, new) != (S.WORDS["other"], 1, []):
        bad["J3 the finished commit is looked at before it is pushed"] = out, code, new
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = S.main(["--failed"])
    SAID.append((out.getvalue(), ""))
    if code != 1 or end(out.getvalue()) != S.WORDS["failed"]:
        bad["J3 a failed build stops the job"] = out.getvalue(), code
    if not all(o.strip() in LINES and o.count("\n") == 1 and not e for o, e in SAID):
        bad["J4 one fixed line comes out, whatever happens"] = SAID
    if LEAKS:
        bad["J7 no forced push, and the token in no command and no environment"] = sorted(set(LEAKS))
    return bad


MUTANTS = {  # the script broken in one place: (from, to)
    "it doesn't look for other files": ("if paths != [page]:", "if page not in paths:"),
    "it forces the push": ('git(root, "push", "-q", to', 'git(root, "push", "-q", "--force", to'),
    "it forces the push if the branch is as it was": ('git(root, "push", "-q", to', 'git(root, "push", "-q", "--force-with-lease", to'),
    "it leaves the token in git's environment": ('    env.pop("PAGE_TOKEN", None)\n', ""),
    "it doesn't look at the finished commit": ('if git(root, "diff", "--name-only"', 'if False and git(root, "diff", "--name-only"'),
    "it doesn't ask again just before the push": ("        if no := not_a_draft(draft):  # the last thing before the push\n            return no\n", ""),
    "it takes silence for a yes": ('        return "silent"\n', "        return None\n"),
    "it lets an error through": ("except Exception:  # Refused, or", "except Refused:  # Refused, or"),
    "it runs hooks": ('[("core.hooksPath", os.devnull)]', "[]"),
    "it doesn't look where the branch is": ("if not there or there[0] != start:", "if False:"),
    "it writes to dev": ('NEVER = ("dev", "main", "gh-pages")', 'NEVER = ("main", "gh-pages")'),
}


def broken(a, b):
    """What `behaves` says of the script with a replaced by b."""
    global S
    text = Path(S.__file__).read_text()
    assert text.count(a) == 1, a
    kept, new = S, types.ModuleType("save_broken")
    new.__file__ = kept.__file__
    exec(compile(text.replace(a, b), "save_broken", "exec"), new.__dict__)  # noqa: S102
    S = new
    try:
        return behaves()
    except Exception as e:  # an error that gets out of the script is a fault too
        return {"an error got out": type(e).__name__}
    finally:
        S = kept


BUILD = "python3 model/release/component_appendix.py > /dev/null 2>&1 || python3 tools/save_built_page.py --failed"
SAVE = 'python3 tools/save_built_page.py --branch="$BRANCH" --start="$START" --to="https://github.com/$GITHUB_REPOSITORY.git" --pull="$PULL"'
PIP = "python3 -m pip install -q \"$(grep -i '^pyyaml==' model/requirements.txt)\" > /dev/null 2>&1"
NEEDS = ("github.event.label.name == 'build-page'", "github.event.pull_request.head.repo.full_name == github.repository", "github.event.pull_request.base.ref == 'dev'",
         "github.event.pull_request.head.ref != 'dev'", "github.event.pull_request.head.ref != 'main'", "github.event.pull_request.draft")
PR = "${{ github.event.pull_request."


def faults(text):
    """What is wrong with the workflow, by the rules of J5. Every step is held to its exact words: a change to one is a change to this test."""
    flow, bad = yaml.safe_load(text), []
    jobs = list(flow["jobs"].values())
    steps = jobs[0]["steps"]
    if flow[True] != {"pull_request": {"types": ["labeled"]}}:  # YAML reads the key `on` as true
        bad.append("trigger")
    if " ".join(jobs[0].get("if", "").split()) != " && ".join(NEEDS):
        bad.append("condition")
    if flow.get("permissions") != {} or len(jobs) != 1 or jobs[0].get("permissions") != {"contents": "write"}:
        bad.append("rights")
    if set(flow) != {"name", True, "permissions", "concurrency", "jobs"} or set(jobs[0]) != {"if", "runs-on", "timeout-minutes", "permissions", "steps"}:
        bad.append("something more")
    if any(set(s) - {"name", "uses", "with", "run", "env"} for s in steps):  # no `if`, no continue-on-error: nothing runs after a failed step
        bad.append("something more on a step")
    uses = [s.get("uses", "") for s in steps if "uses" in s]
    if [u.split("@")[0] for u in uses] != ["actions/checkout", "actions/setup-python"] or not all(re.fullmatch(r".+@[0-9a-f]{40}", u) for u in uses):
        bad.append("actions")
    if steps[0].get("with") != {"ref": PR + "head.sha }}", "persist-credentials": False}:
        bad.append("checkout")
    if [s["run"] for s in steps if "run" in s] != [PIP, BUILD, SAVE]:
        bad.append("commands")
    if [s.get("env") for s in steps] != [None] * (len(steps) - 1) + [{"PAGE_TOKEN": "${{ github.token }}", "BRANCH": PR + "head.ref }}", "START": PR + "head.sha }}", "PULL": PR + "number }}"}]:
        bad.append("environment")
    return bad


LAST = "      - name: Commit that one file, or stop\n"
FIRST = "      - name: Build the page, without the token and without a word\n"
BREAK = {  # one rule of the workflow broken at a time: (from, to, what is seen)
    "another trigger": ("types: [labeled]", "types: [labeled, synchronize]", "trigger"),
    "outsiders' code with rights": ("  pull_request:\n", "  pull_request_target:\n", "trigger"),
    "forks": ("      && github.event.pull_request.head.repo.full_name == github.repository\n", "", "condition"),
    "any label": ("github.event.label.name == 'build-page'", "true", "condition"),
    "either is enough": ("&& github.event.pull_request.draft", "|| github.event.pull_request.draft", "condition"),
    "rights everywhere": ("permissions: {}", "permissions:\n  contents: write", "rights"),
    "more rights": ("      contents: write", "      contents: write\n      actions: write", "rights"),
    "an action by its version": ("actions/checkout@9f698171ed81b15d1823a05fc7211befd50c8ae0", "actions/checkout@v6", "actions"),
    "the token kept for the build": ("persist-credentials: false", "persist-credentials: true", "checkout"),
    "another commit checked out": ("          ref: ${{ github.event.pull_request.head.sha }}\n", "", "checkout"),
    "the token given to the build": (FIRST, FIRST + "        env:\n          PAGE_TOKEN: ${{ github.token }}\n", "environment"),
    "the branch's name in a command": ('--branch="$BRANCH"', "--branch=${{ github.head_ref }}", "commands"),
    "the build's own output": ("component_appendix.py > /dev/null 2>&1", "component_appendix.py", "commands"),
    "a failed build passed over": ("|| python3 tools/save_built_page.py --failed", "|| true", "commands"),
    "the last step after a failed build": (LAST, LAST + "        if: always()\n", "something more on a step"),
    "a build that may fail": (FIRST, FIRST + "        continue-on-error: true\n", "something more on a step"),
    "an upload": (LAST, "      - uses: actions/upload-artifact@9f698171ed81b15d1823a05fc7211befd50c8ae0\n" + LAST, "actions"),
}


def asks():
    """still_a_draft on GitHub's made-up answers: only an open draft is one."""
    got, real = [], S.urllib.request.urlopen
    said = [{"state": "open", "draft": True}, {"state": "open", "draft": False}, {"state": "closed", "draft": True}, {"state": "open", "draft": "true"}]
    for a in said:
        S.urllib.request.urlopen = lambda ask, timeout, a=a: got.append(ask.full_url) or io.BytesIO(json.dumps(a).encode())
        try:
            got.append(S.still_a_draft("made/up", "7", TOKEN))
        finally:
            S.urllib.request.urlopen = real
    return got == [x for ok in (True, False, False, False) for x in ("https://api.github.com/repos/made/up/pulls/7", ok)]


def main():
    bad = behaves()
    said = len(SAID)
    check(f"J1 to J4 and J7 the script does what it says, in {said} cases, {len(STOPS)} of them ways to stop", not bad and said == len(STOPS) + 6, bad)
    check("J4 no fixed line holds the page's text, a file's name or the token", not any(x in line for line in LINES for x in (TEXT, TOKEN, OTHER, S.PAGE)))

    check("J3 GitHub is asked about that pull request, and only an open draft is one", asks())

    text = (FLOWS / "build-page.yml").read_text()
    check("J5 the workflow keeps to its rules", faults(text) == [], faults(text))
    for name in ("ci", "formal"):
        flow = yaml.safe_load((FLOWS / f"{name}.yml").read_text())
        types_ = set(flow[True]["pull_request"].get("types") or [])
        check(f"J6 marking a pull request ready starts {name}.yml, and what started it before still does", {"opened", "synchronize", "reopened", "ready_for_review"} <= types_, types_)

    for name, (a, b) in MUTANTS.items():
        got = broken(a, b)
        check(f"PLANTED FAULT {name}: caught", bool(got), got)
    for name, (a, b, want) in BREAK.items():
        assert text.count(a) == 1, name
        got = faults(text.replace(a, b))
        check(f"PLANTED FAULT {name}: caught", want in got, got)
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
