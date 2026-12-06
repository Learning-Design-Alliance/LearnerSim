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

    python3 tools/check_sealed_values.py              # CI
    python3 tools/check_sealed_values.py --update     # rewrite the baseline to the current hits
    python3 tools/check_sealed_values.py --self-test
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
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
    return 1 if bad else 0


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
