#!/usr/bin/env python3
"""Put the website's pages that GitHub's own machine has just built, and that changed, in a folder; name every built page that is out of date.

.github/workflows/build-site.yml runs this after the pages' builds. Only the pages in HANDED_OVER are copied. The component appendix is named when it is out
of date and never copied: build-page.yml saves that one. If the build changed any other file, this stops and copies nothing. It prints one line made of
fixed words and of names from these two lists: no page text, no diff, nothing of git's.

    python3 tools/collect_built_pages.py --start=<the commit built from> --into=<a new folder>     # the job's own call
    python3 checks/test_collect_built_pages.py                                                     # every stop, on made-up pages

It writes nothing in the repository and needs no token. Standard library only. Exit 0 when built or unchanged, 1 when stopped.
"""
from __future__ import annotations

import argparse
import shutil
import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from save_built_page import PAGE as APPENDIX, changed, git  # noqa: E402

HANDED_OVER = tuple(f"site/{name}.html" for name in ("all-components", "explorer", "glossary", "how-it-works", "index", "methods", "progress", "proofs", "status",
                                                      "take-part", "theory"))
STOPPED = {
    "failed": "stopped: the build failed",
    "other": "stopped: another file changed",
    "kind": "stopped: a page is missing or isn't an ordinary file",
    "refused": "stopped: git or the copy failed",
}


def collect(root, start: str, into) -> tuple:
    """Copy the changed pages. Returns (a key of STOPPED or None, the pages copied, the pages only named)."""
    try:
        root, into = Path(root).resolve(), Path(into)
        if git(root, "rev-parse", "HEAD").strip() != start:
            return "other", [], []
        paths = changed(root)
        if set(paths) - {*HANDED_OVER, APPENDIX}:
            return "other", [], []
        for p in paths:
            f = root / p
            if f.resolve() != root / p or not f.exists() or not stat.S_ISREG(f.lstat().st_mode):
                return "kind", [], []
        pages = [p for p in paths if p in HANDED_OVER]
        into.mkdir(parents=True)  # a folder that is there already is an error: it could hold something else
        for p in pages:
            (into / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / p, into / p)
        return None, pages, [p for p in paths if p not in pages]
    except Exception:  # its text could quote a file
        return "refused", [], []


def say(stop, pages=(), named=()) -> int:
    if stop:
        words = STOPPED[stop]
    else:
        words = "built: " + ", ".join(pages) if pages else "unchanged"
        if named:
            words += "; also out of date, for the label build-page: " + ", ".join(named)
    print(f"::{'error' if stop else 'notice'} title=The website's pages::{words}")
    return 1 if stop else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--failed", action="store_true", help="only say that the build failed")
    ap.add_argument("--start", default="")
    ap.add_argument("--into", default="")
    a = ap.parse_args(argv)
    return say("failed") if a.failed else say(*collect(ROOT, a.start, a.into))


if __name__ == "__main__":
    sys.exit(main())
