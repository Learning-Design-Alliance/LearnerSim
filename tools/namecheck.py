#!/usr/bin/env python3
"""Name check: refuse files that name what this repository must not contain.

Meant as a pre-commit hook and a CI job. It refuses:

  - any line or file path matching a rule in the rule file (names, private paths and ids, withheld terms);
  - any file larger than the size limit (`@max_bytes` in the rule file, default 1,000,000 bytes).

The rule file is not in this repository: a list of what must not appear here would itself publish it.
The maintainers keep it privately. The script reads it from the file given with --patterns, else from
the file named by the environment variable NAMECHECK_PATTERNS. In CI the workflow writes the GitHub
Actions secret NAMECHECK_PATTERNS to a temporary file and names it there; with no rules in CI (the
variable unset, the file missing or holding no rule) the check fails. Run locally without the rules,
it prints a notice, applies the size limit only, and exits 0 unless a file is too large. GitHub gives no secret
to a run on a fork, so there the workflow sets NAMECHECK_FORK=true and the check does the same, with a notice on
the pull request; a maintainer runs it with the rules before merging (contributing/TRIAGE.md).

Rule file format: one rule per line, `<label><TAB><regular expression>`; blank lines and lines starting
with `#` are ignored; `@max_bytes <n>` sets the size limit. A rule's expression may be stored as
`b64:<base64 of the expression>` and is decoded at load.

The rule file, if it sits inside the scanned tree, is exempted from the scan. The script holds no
refused string itself, so it passes its own check.

Paths are checked as given relative to the working directory, so run it from the repository root.

Usage:
    python3 namecheck.py <root-or-files...>          print file:line hits, exit 1 if any
    python3 namecheck.py --count <root-or-files...>  hits per file instead of per line
    python3 namecheck.py --list FILE                 check the paths listed in FILE (one per line)
    python3 namecheck.py --staged                    check the files staged in git (pre-commit)
    NAMECHECK_PATTERNS=/path/to/rules python3 namecheck.py .   any of these, with the rules

Lines are matched case-insensitively; a pattern can switch that off for a part with (?-i:...).
Files that are not UTF-8 text (no decodable text in the first 8 KB, or a NUL byte) get the size
and path checks only. A `.git` directory is never walked. Standard library only.
"""

from __future__ import annotations

import argparse
import base64
import binascii
import os
import re
import subprocess
import sys
from pathlib import Path

ENV_VAR = "NAMECHECK_PATTERNS"
DEFAULT_MAX_BYTES = 1_000_000


def in_ci() -> bool:
    return any(os.environ.get(v, "").lower() == "true" for v in ("CI", "GITHUB_ACTIONS"))


def find_patterns(given: Path | None) -> Path | None:
    """The rule file to read: --patterns, else $NAMECHECK_PATTERNS; None when neither names one."""
    if given is not None:
        if not given.is_file():
            sys.exit(f"namecheck: --patterns {given}: no such file")
        return given
    named = os.environ.get(ENV_VAR, "").strip()
    if named:
        p = Path(named)
        if p.is_file():
            return p
        if in_ci():
            sys.exit(f"namecheck: FAIL: ${ENV_VAR} names {named}, which does not exist")
        print(f"namecheck: ${ENV_VAR} names {named}, which does not exist", file=sys.stderr)
    return None


def load_patterns(path: Path):
    rules, max_bytes = [], DEFAULT_MAX_BYTES
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@max_bytes"):
            max_bytes = int(line.split()[1])
            continue
        label, sep, rx = raw.partition("\t")
        if not sep or not rx.strip():
            sys.exit(f"{path}:{n}: expected '<label><TAB><regex>'")
        rx = rx.strip()
        if rx.startswith("b64:"):
            try:
                rx = base64.b64decode(rx[4:], validate=True).decode("utf-8")
            except (binascii.Error, UnicodeDecodeError) as e:
                sys.exit(f"{path}:{n}: bad b64 rule: {e}")
        try:
            rules.append((label.strip(), re.compile(rx, re.I)))
        except re.error as e:
            sys.exit(f"{path}:{n}: bad regex: {e}")
    return rules, max_bytes


def is_text(p: Path) -> bool:
    try:
        head = p.read_bytes()[:8192]
    except OSError:
        return False
    if b"\0" in head:
        return False
    try:
        head.decode("utf-8")
    except UnicodeDecodeError as e:
        return e.start > len(head) - 4  # a multi-byte character cut at the 8 KB boundary
    return True


def expand(args) -> list[Path]:
    out = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            for d, dirs, files in os.walk(p):
                dirs[:] = sorted(x for x in dirs if x != ".git")
                out += [Path(d) / f for f in sorted(files)]
        elif p.is_file():
            out.append(p)
        else:
            print(f"{a}: no such file", file=sys.stderr)
    return out


def check_file(p: Path, rules, max_bytes):
    hits = []
    rel = Path(os.path.relpath(p)).as_posix()  # the path as the repository names it, not where it sits
    for label, rx in rules:
        m = rx.search(rel)
        if m:
            hits.append((0, label, f"path: {m.group(0)}"))
    size = p.stat().st_size
    if size > max_bytes:
        hits.append((0, "size", f"{size} bytes > {max_bytes}"))
    if is_text(p):
        text = p.read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            for label, rx in rules:
                m = rx.search(line)
                if m:
                    hits.append((n, label, m.group(0)))
    return hits


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--patterns", type=Path, default=None,
                    help=f"the rule file (default: the file named by ${ENV_VAR})")
    ap.add_argument("--list", type=Path, help="a file listing the paths to check, one per line")
    ap.add_argument("--staged", action="store_true", help="check the files staged in git")
    ap.add_argument("--count", action="store_true", help="print hits per file, not per line")
    a = ap.parse_args()

    pattern_file = find_patterns(a.patterns)
    rules, max_bytes = load_patterns(pattern_file) if pattern_file else ([], DEFAULT_MAX_BYTES)
    if not rules:
        why = f"{pattern_file} holds no rule" if pattern_file else f"no rule file (--patterns or ${ENV_VAR})"
        if in_ci() and os.environ.get("NAMECHECK_FORK", "").lower() == "true":
            print("::notice title=Name check::Nothing for you to do. Part of this check needs a private list, which GitHub does "
                  "not give to a pull request from a fork. A maintainer runs that part before merging. Only file sizes were "
                  "checked here.")
        elif in_ci():
            print(f"namecheck: FAIL: {why}. In CI the rules come from the {ENV_VAR} secret, written to a "
                  f"file named by ${ENV_VAR}; the check cannot pass without them.", file=sys.stderr)
            return 2
        else:
            print(f"namecheck: NOTICE: {why}, so only the size limit ({max_bytes} bytes) is checked. The rules "
                  f"are kept privately by the maintainers, who run them before merging.", file=sys.stderr)
    args = list(a.paths)
    if a.list:
        args += [l.strip() for l in a.list.read_text(encoding="utf-8").splitlines() if l.strip()]
    if a.staged:
        out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                             capture_output=True, text=True, check=True).stdout
        args += [l for l in out.splitlines() if l]
    if not args:
        ap.error("give files or directories to check")

    exempt = pattern_file.resolve() if pattern_file else None
    files = [p for p in expand(args) if p.resolve() != exempt]
    total, bad = 0, 0
    for p in files:
        hits = check_file(p, rules, max_bytes)
        if not hits:
            continue
        bad += 1
        total += len(hits)
        if a.count:
            labels = sorted({h[1] for h in hits})
            print(f"{len(hits):6d}  {p.as_posix()}  [{', '.join(labels)}]")
        else:
            for n, label, excerpt in hits:
                print(f"{p.as_posix()}:{n}: [{label}] {excerpt[:120]}")
    print(f"namecheck: {len(files)} files checked, {bad} with hits, {total} hits", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
