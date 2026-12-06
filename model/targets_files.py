"""The target registry, read as one document from its parts.

targets.yaml is split into targets.yaml, targets-2.yaml, ... so that no file passes the repository's 1 MB limit
(tools/namecheck.py). Each part is a complete YAML document with `version` and `entries`; load() returns
{"version": ..., "entries": [every part's entries, in order]}, which is the registry as it was before the split.

    python3 targets_files.py      # print the parts and the entry count

Every reader goes through load() (or load_path() for a path that names targets.yaml), every writer through dump(),
and a text editor that works entry by entry runs over parts(): tools/check_targets_reads.py fails CI on any script
that opens targets.yaml on its own, because that read sees only the first part and says nothing about the rest.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import yaml

import sealed_bands as SB

HERE = Path(__file__).resolve().parent


def parts(folder: Path = HERE) -> list[Path]:
    folder = Path(folder)
    rest = sorted(folder.glob("targets-*.yaml"), key=lambda p: int(re.search(r"-(\d+)\.yaml$", p.name).group(1)))
    return [folder / "targets.yaml"] + rest


def load(folder: Path = HERE) -> dict:
    folder = Path(folder)
    out = None
    for p in parts(folder):
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        # held-out records are stubs here; their withheld fields come back only from the private file (D0068)
        d["entries"] = SB.restore_records_any("model/targets", d["entries"])
        if out is None:
            out = {k: v for k, v in d.items()}
            out["entries"] = list(d["entries"])
        else:
            if d.get("version") != out.get("version"):
                raise ValueError(f"{p.name}: version {d.get('version')} differs from targets.yaml's")
            out["entries"] += d["entries"]
    return out


def _is_sealed(name) -> bool:
    import sys
    checks = str(HERE.parent / "checks")
    if checks not in sys.path:
        sys.path.insert(0, checks)
    import sealed_keys
    return sealed_keys.is_sealed(name)


def load_path(path) -> dict:
    """The whole registry when `path` names targets.yaml (its parts are read with it); any other file as itself."""
    path = Path(path)
    if path.name == "targets.yaml":
        return load(path.parent)
    return yaml.safe_load(path.read_text(encoding="utf-8"))


LIMIT = 950_000  # bytes a part may reach; the repository refuses files over 1 MB


def dump(reg: dict, folder: Path = HERE) -> list[Path]:
    """Write `reg` back as parts, each under LIMIT, keeping targets.yaml's leading comment block (the field reference)
    on the first part. Parts left over from a larger registry are removed. Returns the parts written."""
    folder = Path(folder)
    first = folder / "targets.yaml"
    head = ""
    if first.exists():
        for ln in first.read_text(encoding="utf-8").splitlines():
            if not ln.startswith("#"):
                break
            head += ln + "\n"
    meta = {k: v for k, v in reg.items() if k != "entries"}
    # a held-out record restored from the private file is written back as its stub (D0068); a change to its withheld
    # fields belongs in the private file, so it is named here rather than lost silently
    entries = reg.get("entries", [])
    sealed = SB.seal_records(entries, _is_sealed)
    if SB.available():
        full = {e.get("key"): e for e in SB.restore_records_any("model/targets", sealed)}
        for e in entries:
            if isinstance(e, dict) and _is_sealed(e.get("key")) and full.get(e.get("key")) != e:
                print(f"targets_files.dump: held-out record {e.get('key')} differs from the private file; its withheld "
                      "fields are not written here (update the private file)")
    reg = {**reg, "entries": sealed}

    def text(ents, lead):
        return lead + yaml.safe_dump({**meta, "entries": ents}, sort_keys=False, allow_unicode=True, width=120)

    groups, cur = [], []
    for e in reg.get("entries", []):
        trial = cur + [e]
        if cur and len(text(trial, head if not groups else "").encode("utf-8")) > LIMIT:
            groups.append(cur)
            cur = [e]
        else:
            cur = trial
    groups.append(cur)
    written = []
    for i, ents in enumerate(groups):
        p = first if i == 0 else folder / f"targets-{i + 1}.yaml"
        p.write_text(text(ents, head if i == 0 else ""), encoding="utf-8")
        written.append(p)
    for old in parts(folder)[len(groups):]:
        old.unlink()
    return written


def sha256(folder: Path = HERE) -> str:
    """One hash over every part, in order: the registry's identity, whatever the split."""
    h = hashlib.sha256()
    for p in parts(folder):
        h.update(p.name.encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


if __name__ == "__main__":
    d = load()
    for p in parts():
        print(p.name, p.stat().st_size, "bytes")
    print(len(d["entries"]), "entries")
