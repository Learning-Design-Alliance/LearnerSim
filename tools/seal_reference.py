"""Drop the held-out statistics from the fast tier's files (D0047). Reads values in-process and prints counts only.

  checks/reference/release-base-n500-seed0.json  every sealed key removed at any depth; a check message naming one
                                                 becomes checks/sealed_keys.WITHHELD (fast_tier.py redacts its run
                                                 the same way, so IDENTITY compares like with like)
  checks/fast-targets-sd.json                    sealed targets removed
  checks/fast-targets.yaml                       sealed targets removed (the fast tier gates none of them)

Idempotent: a second run removes nothing. The values stay in this repository's git history (D0047).

    python3 tools/seal_reference.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks"))
import sealed_keys as SK  # noqa: E402

REF = ROOT / "checks" / "reference" / "release-base-n500-seed0.json"
SD = ROOT / "checks" / "fast-targets-sd.json"
TARGETS = ROOT / "checks" / "fast-targets.yaml"
ITEM = re.compile(r"\s*-\s*([A-Za-z_][\w:]*)\s*(#.*)?$")


def main() -> int:
    ref = json.loads(REF.read_text())
    n_ref = SK.sealed_count(ref)
    REF.write_text(json.dumps(SK.redact(ref), indent=1, default=float))
    sd = json.loads(SD.read_text())
    n_sd = sum(SK.is_sealed(k) for k in sd["targets"])
    sd["targets"] = {k: v for k, v in sd["targets"].items() if not SK.is_sealed(k)}
    SD.write_text(json.dumps(sd, indent=1) + "\n")
    lines = TARGETS.read_text().splitlines(keepends=True)
    keep = [ln for ln in lines if not ((m := ITEM.match(ln)) and SK.is_sealed(m.group(1)))]
    TARGETS.write_text("".join(keep))
    print(f"reference: {n_ref} sealed entries removed; fast-targets-sd.json: {n_sd} removed; "
          f"fast-targets.yaml: {len(lines) - len(keep)} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
