#!/usr/bin/env python3
"""Commit one page that GitHub's own machine has just built, and nothing else, to the branch of a pull request.

.github/workflows/build-page.yml runs this after the page's build. It may commit exactly one path, PAGE. If the build changed, added or removed
any other file, it stops and commits nothing. It prints one of the lines in WORDS and never a line of git's, of the page or of a diff: the page is
made from files that some readers must not see, so nobody should have to open a log to learn how the job went.

    python3 tools/save_built_page.py --branch <branch> --start <the commit that was built from> --to <address>     # the job's own call
    python3 checks/test_save_built_page.py                                                                         # every stop, on a made-up page

The token comes from the environment (PAGE_TOKEN) and goes to git the same way, so it stands in no command line and no file. The push is never forced.
Standard library only. Exit 0 when built or unchanged, 1 when stopped.
"""
from __future__ import annotations

import argparse
import base64
import os
import re
import stat
import subprocess
import sys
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


def save(root, branch: str, start: str, to: str, token=None, page: str = PAGE) -> str:
    """Commit and push the page. Returns a key of WORDS."""
    if not may_write(branch):
        return "branch"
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
        git(root, "push", "-q", to, f"HEAD:refs/heads/{branch}", token=token)
        return "built"
    except Refused:
        return "refused"


def say(key: str) -> int:
    ok = key in ("built", "unchanged")
    print(f"::{'notice' if ok else 'error'} title=The component appendix::{WORDS[key]}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--failed", action="store_true", help="only say that the build failed")
    for name in ("--branch", "--start", "--to"):
        ap.add_argument(name, default="")
    a = ap.parse_args(argv)
    return say("failed" if a.failed else save(ROOT, a.branch, a.start, a.to, os.environ.get("PAGE_TOKEN")))


if __name__ == "__main__":
    sys.exit(main())
