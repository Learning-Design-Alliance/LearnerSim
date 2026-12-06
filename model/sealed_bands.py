"""Held-out statistics' bands and target values live outside this repository (D0068).

The programme scores its held-out statistics (checks/sealed-keys.json) once, at its held-out stage, so their bands,
target values and registry records are not stored here: each place that held one keeps the statistic's name and an
empty slot, and the entries are read back from a private file when, and only when, the environment variable
LEARNERSIM_SEALED_BANDS names it. Without it every held-out band is absent: a verdict that needs one reports the
statistic as sealed (patterns.SEALED) and decides nothing, and nothing a contributor runs needs the file.

The private file was written by tools/seal_bands.py when the entries left this repository. It maps a site (the file
and the structure an entry came from) to the entries and the order they stood in:

    {"sites": {"model/patterns.py:BANDS": {"order": [every key, in order], "py": {key: value source}},
               "model/targets.yaml:entries": {"records": {key: {"order": [fields], "fields": {field: value}}}},
               "model/target-ages.json": {"records": {...}}, ...}}

    restore(site, d)                 a dict: the held-out entries put back where they stood (d itself when absent)
    restore_records(site, entries)   a list of records keyed by "key": each stub's withheld fields put back
    restore_record_map(site, m)      a mapping of key -> record, the same
    stub(rec), seal_records(entries, is_sealed)   a held-out record cut to its public stub (for writers)
    available()                      whether the private file is set and readable
    SEALED, held_out(key)            the no-verdict value a check gives for a held-out band that is absent
    lit(site)                        one held-out literal in code (a threshold, an edge), an error without the file

Python entries are stored as their source text and evaluated with no builtins and only float, math, numpy's inf and
nan, and the INF constant some scorers name; the file is the programme's own and is never fetched.
"""
from __future__ import annotations

import json
import math
import os
import re
from pathlib import Path

ENV = "LEARNERSIM_SEALED_BANDS"
STUB = "sealed_fields"  # a record's withheld fields, by name; the record's name and role stay public

_CACHE: dict = {}


class _NP:
    inf = math.inf
    nan = math.nan


_NS = {"__builtins__": {}, "float": float, "math": math, "np": _NP, "numpy": _NP, "INF": math.inf,
       "inf": math.inf, "nan": math.nan}


def _data():
    path = os.environ.get(ENV)
    if not path:
        return None
    if path not in _CACHE:
        _CACHE[path] = json.loads(Path(path).read_text(encoding="utf-8"))
    return _CACHE[path]


def available() -> bool:
    return _data() is not None


def _site(site: str):
    d = _data()
    if d is None:
        return None
    s = d.get("sites", {}).get(site)
    if s is None:
        raise KeyError(f"{ENV}: no site {site!r} in the private band file")
    return s


def restore(site: str, d: dict) -> dict:
    s = _site(site)
    if s is None:
        return d
    priv = {k: eval("(" + src + "\n)", dict(_NS)) for k, src in s.get("py", {}).items()}  # noqa: S307 (the programme's own file)
    priv.update(s.get("json", {}))
    out = type(d)() if isinstance(d, dict) else {}
    for k in s["order"]:
        if k in priv:
            out[k] = priv[k]
        elif k in d:
            out[k] = d[k]
    for k, v in d.items():
        if k not in out:
            out[k] = v
    return out


class _Sealed:
    """A verdict that needs a held-out band this checkout does not hold: no verdict. Falsy, so `a and b` carries it, and
    never counted as a pass; a verdict line counts it apart (patterns._vstr) and JSON writes it as "sealed"."""
    __slots__ = ()

    def __bool__(self):
        return False

    def __repr__(self):
        return "SEALED"


SEALED = _Sealed()


def held_out(key) -> bool:
    """Whether `key` names a held-out statistic (checks/sealed-keys.json)."""
    import sys
    checks = str(Path(__file__).resolve().parents[1] / "checks")
    if checks not in sys.path:
        sys.path.insert(0, checks)
    import sealed_keys
    return sealed_keys.is_sealed(key)


def jsonable(o):
    """json.dumps default= for a run that may hold SEALED verdicts: "sealed", else float (as before)."""
    return "sealed" if o is SEALED else float(o)


class SealedValue(LookupError):
    """A held-out value a script needs, read without the private file."""


def lit(site: str):
    """One literal a held-out reading needs (a band edge, a registered threshold, a message naming one), written in
    the code as _SB.lit("<file>@<line>-<n>"): read from the private file, and an error without it."""
    d = _data()
    if d is None:
        raise SealedValue(f"{site}: a held-out value; this reading needs {ENV} (D0068)")
    return eval("(" + d["literals"][site] + "\n)", dict(_NS))  # noqa: S307 (the programme's own file)


def _restore_one(rec: dict, priv: dict) -> dict:
    if not isinstance(rec, dict) or STUB not in rec or priv is None:
        return rec
    out = {}
    for f in priv["order"]:
        if f in priv["fields"]:
            out[f] = priv["fields"][f]
        elif f in rec:
            out[f] = rec[f]
    for f, v in rec.items():
        if f not in out and f != STUB:
            out[f] = v
    return out


def restore_records(site: str, entries: list, keyfield: str = "key") -> list:
    s = _site(site)
    if s is None:
        return entries
    recs = s.get("records", {})
    return [_restore_one(e, recs.get(e.get(keyfield))) if isinstance(e, dict) else e for e in entries]


def restore_records_any(prefix: str, entries: list, keyfield: str = "key") -> list:
    """restore_records over every site starting with `prefix` (a record that moved between registry parts)."""
    d = _data()
    if d is None:
        return entries
    recs = {}
    for sid, s in d.get("sites", {}).items():
        if sid.startswith(prefix):
            recs.update(s.get("records", {}))
    return [_restore_one(e, recs.get(e.get(keyfield))) if isinstance(e, dict) else e for e in entries]


def restore_record_map(site: str, m: dict) -> dict:
    s = _site(site)
    if s is None:
        return m
    recs = s.get("records", {})
    return {k: _restore_one(v, recs.get(k)) for k, v in m.items()}


# A number as tools/check_sealed_values.py reads one: a decimal, an exponent, a percentage (not a year or an identifier).
NUM = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*|\.\d+|\d+(?:\.\d+)?[eE][-+]?\d+|\d+(?:\.\d+)?%)(?![\w%/]|\.\d)")


def holds_number(v) -> bool:
    if isinstance(v, bool) or v is None:
        return False
    if isinstance(v, (int, float)):
        return True
    if isinstance(v, dict):
        return any(holds_number(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return any(holds_number(x) for x in v)
    return bool(NUM.search(str(v)))


def stub(rec: dict, keep=("key", "pattern", "role", "role_basis")) -> dict:
    """A held-out record as this repository keeps it: every field holding no number, and the names of the rest."""
    out = {f: v for f, v in rec.items() if f in keep or not holds_number(v)}
    gone = [f for f in rec if f not in out]
    if gone:
        out[STUB] = gone
    return out


def seal_records(entries: list, is_sealed, keyfield: str = "key") -> list:
    """`entries` with each held-out record cut to its stub, for a writer: a record restored from the private file is
    never written back here."""
    return [stub(e) if isinstance(e, dict) and is_sealed(e.get(keyfield)) and STUB not in e else e for e in entries]
