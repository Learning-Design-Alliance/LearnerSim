#!/usr/bin/env python3
"""The GitHub release text for a tagged version, read from CHANGELOG.md.

  python3 tools/release_notes.py v1.2.0      prints the text; exit 1 if CHANGELOG.md has no entry for that version

It holds the first paragraph of the version's entry, the research release's DOI where that entry names one, and a link
to the full entry. .github/workflows/release.yml runs it when a version tag is pushed. Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = "https://github.com/Learning-Design-Alliance/LearnerSim"
TAG = re.compile(r"v(\d+\.\d+\.\d+(?:\.\d+)?)")


def notes(tag: str, changelog: str) -> str:
    m = TAG.fullmatch(tag)
    if not m:
        raise ValueError(f"{tag!r} is not a version tag (vMAJOR.MINOR.PATCH)")
    version = m.group(1)
    entry = re.search(rf"^## {re.escape(version)}(?=[ \n(])[^\n]*\n(.*?)(?=^## |\Z)", changelog, re.M | re.S)
    if not entry or not entry.group(1).strip():
        raise ValueError(f"CHANGELOG.md has no entry for {version}")
    body = entry.group(1).strip()
    first = " ".join(re.split(r"\n\s*\n", body)[0].split())
    doi = re.search(r"its own DOI is \[(10\.5281/zenodo\.\d+)\]", " ".join(body.split()))
    parts = [first]
    if doi:
        parts.append(f"Research release: https://doi.org/{doi.group(1)}")
    parts.append(f"Everything that changed: [CHANGELOG.md]({REPO}/blob/{tag}/CHANGELOG.md)")
    return "\n\n".join(parts) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        text = (Path(__file__).resolve().parent.parent / "CHANGELOG.md").read_text(encoding="utf-8")
        print(notes(sys.argv[1], text), end="")
    except ValueError as e:
        sys.exit(f"release_notes: {e}")
