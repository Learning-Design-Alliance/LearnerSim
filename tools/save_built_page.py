#!/usr/bin/env python3
"""Commit one page that GitHub's own machine has just built, and nothing else, to the branch of a pull request.

.github/workflows/build-page.yml runs this after the page's build. It may commit exactly one path, PAGE. If the build changed, added or removed
any other file, it stops and commits nothing. It asks GitHub first, and again just before the push, whether the pull request is still an open draft: the
checks start when a draft is marked ready, so a page saved after that would never be checked. It prints one of the lines in WORDS and never a line of git's, of the page or of a diff: the page is
made from files that some readers must not see, so nobody should have to open a log to learn how the job went.

    python3 tools/save_built_page.py --branch=<branch> --start=<the commit built from> --to=<address> --pull=<number>     # the job's own call
    python3 checks/test_save_built_page.py                                                                                # every stop, on a made-up page

The token comes from the environment (PAGE_TOKEN) and goes to git the same way, so it stands in no command line and no file. The push is never forced, in any form.
Standard library only. Exit 0 when built or unchanged, 1 when stopped.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import stat
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "model/out/release/component-appendix.md"
MESSAGE = "The component appendix, built and saved by GitHub"
NEVER = ("dev", "main", "gh-pages")
WORDS = {
    "built": "built",
    "unchanged": "unchanged",
    "failed": "stopped: the build failed",
    "other": "stopped: another file changed",
    "kind": "stopped: the page is missing or isn't an ordinary file",
    "branch": "stopped: not a branch this job may write to",
    "moved": "stopped: the branch has moved since the build",
    "ready": "stopped: no longer a draft",
    "silent": "stopped: GitHub didn't say whether it is still a draft",
    "refused": "stopped: git refused the commit",
}
WHO = {f"GIT_{role}_{part}": value for role in ("AUTHOR", "COMMITTER")
       for part, value in (("NAME", "github-actions[bot]"), ("EMAIL", "41898282+github-actions[bot]@users.noreply.github.com"))}


class Refused(Exception):
    """git ended with an error. Its text is dropped: it can quote a file."""


def git(root, *args, token=None) -> str:
    env = {**os.environ, **WHO, "GIT_TERMINAL_PROMPT": "0"}
    env.pop("PAGE_TOKEN", None)
    pairs = [("core.hooksPath", os.devnull)]  # no hook that a build could have left behind
    if token:
        pairs.append(("http.extraheader", "AUTHORIZATION: basic " + base64.b64encode(f"x-access-token:{token}".encode()).decode()))
    env["GIT_CONFIG_COUNT"] = str(len(pairs))
    for i, (key, value) in enumerate(pairs):
        env[f"GIT_CONFIG_KEY_{i}"], env[f"GIT_CONFIG_VALUE_{i}"] = key, value
    p = subprocess.run(["git", *args], cwd=root, env=env, capture_output=True, text=True)
    if p.returncode:
        raise Refused
    return p.stdout


def may_write(branch: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", branch)) and ".." not in branch and branch not in NEVER and not branch.startswith("refs/")


def changed(root) -> list:
    """Every path that differs from the commit, files git doesn't know yet among them. Files that .gitignore names are left out; they can't be committed here."""
    parts = git(root, "status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=all").split("\0")
    return sorted(p[3:] for p in parts if p)


def still_a_draft(repository: str, pull: str, token=None) -> bool:
    """Is the pull request open and a draft, by GitHub's word at this moment?"""
    ask = urllib.request.Request(f"https://api.github.com/repos/{repository}/pulls/{int(pull)}", headers={"Accept": "application/vnd.github+json"})
    if token:
        ask.add_unredirected_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(ask, timeout=30) as answer:
        said = json.load(answer)
    return said["state"] == "open" and said["draft"] is True


def not_a_draft(draft):
    """A key of WORDS when the page may not be saved, None when it may. No answer is no."""
    try:
        return None if draft() is True else "ready"
    except Exception:
        return "silent"


def save(root, branch: str, start: str, to: str, draft, token=None, page: str = PAGE) -> str:
    """Commit and push the page. draft: asks whether the pull request is still an open draft. Returns a key of WORDS, whatever goes wrong."""
    if not may_write(branch):
        return "branch"
    if no := not_a_draft(draft):
        return no
    try:
        if git(root, "rev-parse", "HEAD").strip() != start:
            return "other"  # the build made a commit
        paths = changed(root)
        if not paths:
            return "unchanged"
        if paths != [page]:
            return "other"
        file = Path(root) / page
        if file.resolve() != Path(root).resolve() / page or not file.exists() or not stat.S_ISREG(file.lstat().st_mode) or file.lstat().st_mode & 0o111:
            return "kind"
        there = git(root, "ls-remote", to, f"refs/heads/{branch}", token=token).split()
        if not there or there[0] != start:
            return "moved"
        git(root, "add", "--", page)
        git(root, "commit", "-q", "-m", MESSAGE)
        if git(root, "diff", "--name-only", "--no-renames", "-z", start, "HEAD").split("\0") != [page, ""] or git(root, "rev-parse", "HEAD^").strip() != start:
            return "other"
        if no := not_a_draft(draft):  # the last thing before the push
            return no
        git(root, "push", "-q", to, f"HEAD:refs/heads/{branch}", token=token)
        return "built"
    except Exception:  # Refused, or a file name that isn't text: no traceback, which would print it
        return "refused"


def say(key: str) -> int:
    ok = key in ("built", "unchanged")
    print(f"::{'notice' if ok else 'error'} title=The component appendix::{WORDS[key]}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--failed", action="store_true", help="only say that the build failed")
    for name in ("--branch", "--start", "--to", "--pull"):
        ap.add_argument(name, default="")
    a = ap.parse_args(argv)
    if a.failed:
        return say("failed")
    token = os.environ.get("PAGE_TOKEN")
    return say(save(ROOT, a.branch, a.start, a.to, lambda: still_a_draft(os.environ["GITHUB_REPOSITORY"], a.pull, token), token))


if __name__ == "__main__":
    sys.exit(main())
