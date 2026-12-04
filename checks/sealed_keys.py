"""Held-out (sealed) statistics: scored only at the programme's stage 5, so this public repository never stores, prints
or gates on their values (D0047).

The set is checks/sealed-keys.json, in plaintext: `names` (exact keys) and `families` (prefixes; every key starting with
one is sealed). Names are not secret: anyone can list the statistics patterns.py computes. What is withheld is each
sealed statistic's simulated value and its band outside the band registry (model/targets*.yaml, target-ages*.json),
which the model reads and which has always been public.

    is_sealed(name)  a key in the set, or starting with a family prefix
    redact(obj)      a copy with every sealed key dropped at any depth, and every string naming one replaced by WITHHELD
    sealed_count(obj) how many entries redact() would drop or replace (a count, never the entries)

    python3 checks/sealed_keys.py --self-test
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEALED_FILE = ROOT / "checks" / "sealed-keys.json"
WITHHELD = "withheld: names a held-out statistic (checks/sealed_keys.py)"
# A name may hold colons (RV:family:rival); a trailing colon is YAML's or prose's, not the name's.
IDENT = re.compile(r"[A-Za-z_](?:[A-Za-z0-9_]|:(?=[A-Za-z0-9_]))*")

_CACHE: dict = {}


def load(path: Path = SEALED_FILE) -> tuple[frozenset, tuple]:
    """(names, family prefixes). A missing or unreadable file raises: an unknown set is never read as empty."""
    key = str(path)
    if key not in _CACHE:
        d = json.loads(Path(path).read_text())
        _CACHE[key] = frozenset(d["names"]), tuple(d.get("families", []))
    return _CACHE[key]


def is_sealed(name, path: Path = SEALED_FILE) -> bool:
    if not isinstance(name, str) or not name:
        return False
    names, fams = load(path)
    return name in names or name.startswith(fams)


def names_sealed(text: str, path: Path = SEALED_FILE) -> bool:
    return any(is_sealed(m.group(), path) for m in IDENT.finditer(text))


def redact(obj, path: Path = SEALED_FILE):
    if isinstance(obj, dict):
        return {k: redact(v, path) for k, v in obj.items() if not is_sealed(k, path)}
    if isinstance(obj, list):
        return [redact(x, path) for x in obj]
    if isinstance(obj, str) and names_sealed(obj, path):
        return WITHHELD
    return obj


def sealed_count(obj, path: Path = SEALED_FILE) -> int:
    if isinstance(obj, dict):
        return sum(1 if is_sealed(k, path) else sealed_count(v, path) for k, v in obj.items())
    if isinstance(obj, list):
        return sum(sealed_count(x, path) for x in obj)
    return int(isinstance(obj, str) and obj != WITHHELD and names_sealed(obj, path))


def self_test() -> int:
    import tempfile
    fails = []
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "sealed-keys.json"
        f.write_text(json.dumps({"names": ["FK1_d"], "families": ["FKF_"]}))
        if not names_sealed("FK1_d: 0.5", f) or names_sealed("FK1_dx: 0.5", f):
            fails.append("names_sealed")
        if not (is_sealed("FK1_d", f) and is_sealed("FKF_spurt", f) and not is_sealed("FIT_r", f)
                and not is_sealed("FK1_d_se", f) and not is_sealed(3, f)):
            fails.append("is_sealed")
        run = {"stats": {"FK1_d": 0.5, "FIT_r": 0.25, "FKF_x": 1.0}, "bands": {"FK1_d": [0.1, 0.9]},
               "checks": ["FIT_r in band", "FK1_d 0.5 in [0.1, 0.9]"]}
        if redact(run, f) != {"stats": {"FIT_r": 0.25}, "bands": {}, "checks": ["FIT_r in band", WITHHELD]}:
            fails.append("redact")
        if sealed_count(run, f) != 4 or sealed_count(redact(run, f), f) != 0:
            fails.append("sealed_count")
        try:
            load(Path(td) / "missing.json")
            fails.append("a missing set file is read as empty")
        except OSError:
            pass
    for x in fails:
        print("  FAIL", x)
    print(f"sealed_keys self-test: {len(fails)} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    import sys
    sys.exit(self_test() if "--self-test" in sys.argv else 0)
