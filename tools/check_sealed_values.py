"""CI: no file may gain a held-out statistic's value (D0047; the set is checks/sealed-keys.json).

A hit is a held-out statistic's name with a number within WINDOW characters on its line, or, in a JSON or YAML file, a
held-out name as a mapping key whose value holds a number. A number is a decimal (0.24, .24, -1.5), a number with an
exponent, a percentage, or an integer written as the key's value (KEY: 3, KEY=3); version strings, identifiers (D0047,
R5) and dates are not. The check prints the path, the lines and the name; never the line or the value.

Files that held such hits before this check are counted per (path, name) in checks/sealed-baseline.json. Since D0068
the band registry's held-out entries are read from a private file (model/sealed_bands.py; tools/seal_bands.py --check)
and the earlier reviews, records and outputs are masked; since D0069 the held-out statistics' ablation z are read from
the same file too (tools/seal_bands.py --check refuses one), and the hits left are numbers the window reaches that are
not values. A
hit within its baseline count passes; one beyond it fails. A pull request that removes hits shrinks the baseline with
--update (the baseline only shrinks: --update refuses to raise a count or add a row unless --allow-growth is given).

A stricter check reads comments. A comment is written about the code it stands by, so in one the distance does not
matter, the comment lines directly above and below count, and a number may carry a unit (.31s) or be a fraction (1/8).
A pull request that adds such a hit fails: the files it changes are compared, name by name, with where it left its base.
Hits already in the repository are a notice that does not fail and are not in the baseline: they wait for a reader, and
many will be ordinary numbers. --comments lists them by path, line and name.

    python3 tools/check_sealed_values.py              # CI
    python3 tools/check_sealed_values.py --base origin/dev   # the base for comments (default: the PR's, else origin/dev)
    python3 tools/check_sealed_values.py --comments   # list every comment hit; exit 0
    python3 tools/check_sealed_values.py --update     # rewrite the baseline to the current hits
    python3 tools/check_sealed_values.py --self-test
"""
from __future__ import annotations

import io
import json
import os
import re
import subprocess
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks"))
import sealed_keys as SK  # noqa: E402

BASELINE = ROOT / "checks" / "sealed-baseline.json"
EXEMPT = {"checks/sealed-keys.json", "checks/sealed-baseline.json"}
WINDOW = 80
NUM = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*|\.\d+|\d+(?:\.\d+)?[eE][-+]?\d+|\d+(?:\.\d+)?%)(?![\w%/]|\.\d)")
INTV = re.compile(r"[:=]\s*[-+]?\d+\b")
TEXT = (".py", ".md", ".json", ".yaml", ".yml", ".txt", ".csv", ".tsv", ".ndjson", ".toml", ".cfg", ".html", ".ipynb")


def _holds_number(v) -> bool:
    """A number in a value: a numeric leaf, or a number in a string leaf. Mapping keys are names (an arm called C4_off),
    not values, so they are not read (D0068: before, a digit anywhere in the dump counted, keys included)."""
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return True
    if isinstance(v, str):
        return bool(NUM.search(v))
    if isinstance(v, dict):
        return any(_holds_number(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return any(_holds_number(x) for x in v)
    return bool(re.search(r"\d", str(v)))


def _struct(obj, sealed_file, out: set):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if SK.is_sealed(k, sealed_file) and _holds_number(v):
                out.add(k)
            else:
                _struct(v, sealed_file, out)
    elif isinstance(obj, list):
        for x in obj:
            _struct(x, sealed_file, out)


def scan(path: str, text: str, sealed_file: Path = SK.SEALED_FILE) -> set:
    """{(line, name)}: line 0 for a structural hit in a JSON or YAML file."""
    hits = set()
    for ln, line in enumerate(text.splitlines(), 1):
        for m in SK.IDENT.finditer(line):
            if not SK.is_sealed(m.group(), sealed_file):
                continue
            seg = line[max(0, m.start() - WINDOW):m.start()] + " " + line[m.end():m.end() + WINDOW]
            if NUM.search(seg) or INTV.match(line[m.end():].lstrip("\"'` ")):
                hits.add((ln, m.group()))
    if path.endswith((".json", ".yaml", ".yml")):
        try:
            obj = json.loads(text) if path.endswith(".json") else __import__("yaml").safe_load(text)
        except Exception:  # noqa: BLE001  unparseable: the line scan above still ran
            obj = None
        found: set = set()
        _struct(obj, sealed_file, found)
        hits |= {(0, k) for k in found}
    return hits


# ---- comments
COMMENT_NUM = re.compile(r"(?<![\w./#-])(?!10\.\d{4,}/)[-+\u2212]?(?:(?:\d+\.\d+|\.\d+)(?:[eE][-+]?\d+)?(?!\d|\.\d)"
                         r"|\d+\s?(?:%|percent\b|per cent\b|pp\b)|\d{1,4}/\d{1,4}(?![\w/.-]))")
MARKS = {"#": (".py", ".yaml", ".yml", ".sh", ".toml", ".cfg"), "//": (".js", ".css"), "--": (".lean",)}
BLOCKS = {".js": ("/*", "*/"), ".css": ("/*", "*/"), ".lean": ("/-", "-/"), ".md": ("<!--", "-->"), ".html": ("<!--", "-->")}
COMMENTED = tuple(sorted({e for es in MARKS.values() for e in es} | set(BLOCKS)))


def comments(path: str, text: str) -> list:
    """[(comment text, whether the line holds nothing else)], one per line."""
    ext = Path(path).suffix.lower()
    lines = text.splitlines()
    out = [("", False)] * len(lines)
    if ext == ".py":
        try:
            for t in tokenize.generate_tokens(io.StringIO(text).readline):
                if t.type == tokenize.COMMENT and t.start[0] <= len(out):
                    out[t.start[0] - 1] = (t.string, not t.line[:t.start[1]].strip())
            return out
        except (tokenize.TokenError, SyntaxError, ValueError):
            out = [("", False)] * len(lines)  # read as text below
    mark = next((m for m, es in MARKS.items() if ext in es), None)
    opens, closes = BLOCKS.get(ext, (None, None))
    inside = False
    for i, line in enumerate(lines):
        if inside:
            out[i] = (line, True)
            inside = closes not in line
            continue
        at = [m.start() for m in re.finditer(r"(?:^|(?<=[\s;,)}\]]))" + re.escape(mark), line)] if mark else []
        if opens and opens in line:
            at.append(line.index(opens))
            inside = closes not in line[line.index(opens):]
        if at:
            out[i] = (line[min(at):], not line[:min(at)].strip())
    return out


def scan_comments(path: str, text: str, sealed_file: Path = SK.SEALED_FILE) -> set:
    """{(line, name)}: a held-out name with a number in a comment on its line, or on the line above or below when that
    line is only a comment."""
    if not path.endswith(COMMENTED) or not SK.names_sealed(text, sealed_file):
        return set()
    c, hits = comments(path, text), set()
    for i, line in enumerate(text.splitlines()):
        if i >= len(c):
            break
        names = {m.group() for m in SK.IDENT.finditer(line) if SK.is_sealed(m.group(), sealed_file)}
        if not names:
            continue
        beside = [c[i][0]] + [c[j][0] for j in (i - 1, i + 1) if 0 <= j < len(c) and c[j][1]]
        # a digit in a name is not a value
        beside = [SK.IDENT.sub(lambda m: "KEY" if SK.is_sealed(m.group(), sealed_file) else m.group(), x) for x in beside]
        if any(COMMENT_NUM.search(x) for x in beside):
            hits |= {(i + 1, n) for n in names}
    return hits


def only_in_comments(path: str, text: str, sealed_file: Path = SK.SEALED_FILE) -> set:
    """What the comment reading finds and the line reading does not (scan() already refuses those)."""
    return scan_comments(path, text, sealed_file) - scan(path, text, sealed_file)


def git(root: Path, *a) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True)


def comment_hits(sealed_file: Path = SK.SEALED_FILE, root: Path = ROOT) -> list:
    """[(path, line, name)] over every tracked file."""
    out = []
    for f in filter(None, git(root, "ls-files", "-z").stdout.decode().split("\0")):
        if f.endswith(COMMENTED) and f not in EXEMPT and (root / f).is_file():
            out += [(f, ln, k) for ln, k in only_in_comments(f, (root / f).read_text(errors="replace"), sealed_file)]
    return sorted(out)


def added_in_comments(hits: list, base: str, sealed_file: Path = SK.SEALED_FILE, root: Path = ROOT) -> list:
    """The hits of the changed files whose name has more of them there than at the merge base with `base`. Counted over
    the changed files together, so a renamed file or a moved line adds nothing."""
    mb = git(root, "merge-base", base, "HEAD").stdout.decode().strip()
    if not mb:
        raise SystemExit(f"check_sealed_values: no merge base with {base}; fetch it")
    changed = set(filter(None, git(root, "diff", "--name-only", "--no-renames", "-z", mb).stdout.decode().split("\0")))
    before: dict = {}
    for f in changed:
        if not f.endswith(COMMENTED) or f in EXEMPT:
            continue
        r = git(root, "show", f"{mb}:{f}")
        if r.returncode == 0:
            for _, k in only_in_comments(f, r.stdout.decode(errors="replace"), sealed_file):
                before[k] = before.get(k, 0) + 1
    mine = [h for h in hits if h[0] in changed]
    now: dict = {}
    for _, _, k in mine:
        now[k] = now.get(k, 0) + 1
    return [h for h in mine if now[h[2]] > before.get(h[2], 0)]


def base_ref(argv, root: Path = ROOT) -> str | None:
    if "--base" in argv:
        return argv[argv.index("--base") + 1]
    if os.environ.get("GITHUB_BASE_REF"):
        return f"origin/{os.environ['GITHUB_BASE_REF']}"
    return "origin/dev" if git(root, "rev-parse", "--verify", "--quiet", "origin/dev").returncode == 0 else None


def check_comments(argv) -> int:
    hits = comment_hits()
    if "--comments" in argv:
        for f, ln, k in hits:
            print(f"{f}:{ln}: {k}")
    base = base_ref(argv)
    new = added_in_comments(hits, base) if base else []
    for f, ln, k in new:
        print(f"COMMENT {f}:{ln}: held-out statistic {k} beside a number in a comment")
    print(f"check_sealed_values, comments: {len(new)} added since {base or 'no base to compare with'}"
          + (" -- take the name or the number out of the comment" if new else "")
          + f"; notice: {len(hits)} in the repository wait for a reader (--comments lists them)")
    return 1 if new and "--comments" not in argv else 0


def current(sealed_file: Path = SK.SEALED_FILE, root: Path = ROOT) -> dict:
    """{path: {name: [lines]}} over every tracked text file."""
    files = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    out: dict = {}
    for f in filter(None, files.decode().split("\0")):
        if not f.endswith(TEXT) or f in EXEMPT:
            continue
        try:
            t = (root / f).read_text(errors="replace")
        except OSError:
            continue
        for ln, k in scan(f, t, sealed_file):
            out.setdefault(f, {}).setdefault(k, []).append(ln)
    return out


def counts(hits: dict) -> dict:
    return {(f, k): len(v) for f, d in hits.items() for k, v in d.items()}


def new_hits(now: dict, base: dict) -> list:
    return [(f, k, n, base.get((f, k), 0)) for (f, k), n in sorted(now.items()) if n > base.get((f, k), 0)]


def load_baseline(path: Path = BASELINE) -> dict:
    if not path.exists():
        return {}
    return {(f, k): n for f, k, n in json.loads(path.read_text())["hits"]}


def write_baseline(c: dict, path: Path = BASELINE):
    rows = ",\n".join(json.dumps([f, k, n]) for (f, k), n in sorted(c.items()))
    path.write_text('{"about": "Hits of tools/check_sealed_values.py that predate it, as [path, held-out name, count] '
                    '(D0047). Shrink only.",\n"hits": [\n' + rows + "\n]}\n")


def main(argv) -> int:
    if "--self-test" in argv:
        return self_test()
    if "--comments" in argv:
        return check_comments(argv)
    hits = current()
    now, base = counts(hits), load_baseline()
    if "--update" in argv:
        grow = new_hits(now, base)
        if grow and BASELINE.exists() and "--allow-growth" not in argv:
            for f, k, n, b in grow:
                print(f"SEALED VALUE {f}: {k}: {n} hit(s), baseline {b}")
            print(f"check_sealed_values --update: refused, {len(grow)} row(s) would grow (the baseline only shrinks)")
            return 1
        write_baseline(now)
        print(f"baseline: {len(now)} (path, name) rows, {sum(now.values())} hits")
        return 0
    bad = new_hits(now, base)
    for f, k, n, b in bad:
        lines = sorted(set(hits[f][k]))
        where = "structure" if lines == [0] else f"lines {[x for x in lines if x][:10]}"
        print(f"SEALED VALUE {f}: {where}: held-out statistic {k} ({n} hit(s), {b} predate this check)")
    print(f"check_sealed_values: {len(bad)} new held-out value(s) ({sum(now.values())} hits in {len(now)} rows, "
          f"baseline {sum(base.values())} in {len(base)})" + (" -- remove them; a held-out statistic's value never "
                                                               "enters this repository (D0047)" if bad else ""))
    return max(1 if bad else 0, check_comments(argv))


def self_test() -> int:
    import tempfile
    fails = []
    with tempfile.TemporaryDirectory() as td:
        sf = Path(td) / "sealed-keys.json"
        sf.write_text(json.dumps({"names": ["FK1_d"], "families": ["FKF_"]}))
        cases = [  # (path, text, expect a hit)
            ("a.md", "FK1_d reads 0.42 at base", True),
            ("a.md", "FK1_d = 3", True),
            ("a.md", "FK1_d: 3", True),
            ("a.md", "FKF_spurt moved by -1.5e-2", True),
            ("a.md", "FK1_d is 40% of the gap", True),
            ("a.md", "FK1_d is held out (section 12, D0047, version 1.1.0)", False),
            ("a.md", "FIT_r reads 0.42", False),
            ("a.md", "FK1_d, FKF_x and FIT_r are listed", False),
            ("a.md", "FK1_d" + " " * 90 + "0.42", False),
            ("r.json", json.dumps({"stats": {"FK1_d": 0.42}}), True),
            ("r.json", json.dumps({"bands": {"FKF_x": [0.1, 0.5]}}), True),
            ("r.json", json.dumps({"targets": ["FK1_d", "FIT_r"]}), False),
            ("t.yaml", "targets:\n  FK1_d:\n    lo: 0.2\n", True),
        ]
        for p, t, want in cases:
            if bool(scan(p, t, sf)) != want:
                fails.append(f"{p}: {t[:40]!r} expected {'a hit' if want else 'none'}")
        far = " " * 90
        notes = [  # (path, text, expect a hit in a comment that scan() does not report)
            ("a.py", f"x = FK1_d  #{far}reads 0.42\n", True),
            ("a.py", "# half of it is .31s\nx = FK1_d\n", True),
            ("a.py", "x = FK1_d\n# about 1/8 of learners\n", True),
            ("a.py", "x = 1  # 12 percent, see FKF_spurt\n", True),
            ("a.py", "y = 2  # .42\nx = FK1_d\n", False),  # the line above is code: its comment is about that code
            ("a.py", "x = FK1_d\n\n# reads .31s\n", False),
            ("a.py", "x = FK1_d  # version 1.1.0, D0047, 10.1000/182, 2026-12-24\n", False),
            ("a.py", "x = 'FK1_d # .31s'\n", False),  # a string, not a comment
            ("a.py", "x = FIT_r  # .31s\n", False),
            ("a.py", "def (:\nx = FK1_d  # .31s\n", True),  # does not parse: read as text
            ("a.yaml", "# .31s\nname: FK1_d\n", True),
            ("a.lean", "/- a note\n .31s\n FK1_d -/\n", True),
            ("a.html", f"<!-- FK1_d{far}0.42 -->\n", True),
            ("a.md", f"FK1_d{far}0.42\n", False),
        ]
        for p, t, want in notes:
            if bool(only_in_comments(p, t, sf)) != want:
                fails.append(f"comment, {p}: {t.strip()[:40]!r} expected {'a hit' if want else 'none'}")
        if only_in_comments("a.py", "x = 1  # FK1_d reads 0.42\n", sf):
            fails.append("a hit scan() reports is reported again as a comment hit")
        # the ratchet: a hit beyond its baseline count is refused, and one within it passes
        r = Path(td) / "repo"
        r.mkdir()
        subprocess.run(["git", "init", "-q", str(r)], check=True)
        (r / "x.md").write_text("FK1_d reads 0.42\n")
        subprocess.run(["git", "-C", str(r), "add", "x.md"], check=True)
        base = counts(current(sf, r))
        if new_hits(counts(current(sf, r)), base):
            fails.append("the ratchet refuses an unchanged file")
        (r / "x.md").write_text("FK1_d reads 0.42\nFK1_d reads 0.43\n")
        if not new_hits(counts(current(sf, r)), base):
            fails.append("the ratchet passes a new value")
        (r / "y.md").write_text("FKF_q is 0.7\n")
        subprocess.run(["git", "-C", str(r), "add", "y.md"], check=True)
        if len(new_hits(counts(current(sf, r)), base)) != 2:
            fails.append("the ratchet passes a new file")
        # comments: what the base holds is a notice, what a branch adds is refused, and a rename adds nothing
        q = Path(td) / "comments"
        q.mkdir()

        def commit():
            git(q, "add", "-A")
            git(q, "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qm", "t")

        git(q, "init", "-q", "-b", "dev")
        (q / "a.py").write_text("# .31s\nx = FK1_d\n")
        (q / "b.py").write_text("y = 1\n")
        commit()
        git(q, "checkout", "-qb", "work")
        git(q, "mv", "a.py", "c.py")
        commit()
        if len(comment_hits(sf, q)) != 1 or added_in_comments(comment_hits(sf, q), "dev", sf, q):
            fails.append("comments: a renamed file is refused")
        (q / "b.py").write_text("# .33s\ny = FKF_q\n")
        commit()
        if added_in_comments(comment_hits(sf, q), "dev", sf, q) != [("b.py", 2, "FKF_q")]:
            fails.append("comments: an added hit passes")
        bf = Path(td) / "baseline.json"
        write_baseline(base, bf)
        if load_baseline(bf) != base:
            fails.append("the baseline does not round-trip")
    for x in fails:
        print("  FAIL", x)
    print(f"check_sealed_values self-test: {len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
