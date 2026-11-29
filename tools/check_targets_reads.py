"""Fail when a script opens the target registry's first part on its own.

The target registry is split into model/targets.yaml, model/targets-2.yaml, ... (model/targets_files.py) so that no
file passes the 1 MB limit. A script that builds the path `.../targets.yaml` and reads it sees only the first part, and
nothing says that the rest is missing. Every reader goes through targets_files.load() or target_registry.load(), every
writer through targets_files.dump() or target_registry.dump(), and a text editor runs over targets_files.parts().

This check walks every .py file's syntax tree and refuses the string "targets.yaml" used to build a path (after `/`,
or as an argument to open, os.path.join, Path, head_text or read_text), outside the files listed in ALLOWED, each of
which hands the path to the loader. Prose, messages and descriptive lists naming the file are not paths and pass.

    python3 tools/check_targets_reads.py [root]      # exit 1 with file:line for each hit
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

NAME = "targets.yaml"
ALLOWED = {
    "model/targets_files.py": "the loader itself",
    "model/target_registry.py": "REGISTRY is passed to targets_files.load_path / dump",
    "model/graph_analysis.py": "TARGETS is read only as targets_files.load(TARGETS.parent)",
    "model/subsystems.py": "TARGETS is read only as targets_files.load(TARGETS.parent)",
}
CALLS = {"open", "join", "Path", "head_text", "read_text", "read_bytes"}


def hits(path: Path, src: str) -> list[int]:
    out = []
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
            if isinstance(n.right, ast.Constant) and n.right.value == NAME:
                out.append(n.lineno)
        elif isinstance(n, ast.Call):
            f = n.func
            name = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", None)
            if name in CALLS and any(isinstance(a, ast.Constant) and a.value == NAME for a in n.args):
                out.append(n.lineno)
    return out


def main(root: Path) -> int:
    bad = []
    for p in sorted(root.rglob("*.py")):
        rel = p.relative_to(root).as_posix()
        if rel in ALLOWED or "/." in f"/{rel}":
            continue
        try:
            src = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        bad += [f"{rel}:{ln}" for ln in hits(p, src)]
    for b in bad:
        print(f"{b}: opens {NAME} directly; read it with targets_files.load() (model/targets_files.py)")
    print(f"check_targets_reads: {len(bad)} direct read(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]))
