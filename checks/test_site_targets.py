#!/usr/bin/env python3
"""The target counts the home page prints are the ones the model explorer lists, and every target the explorer may
describe has a description. Read from the committed pages, so a page built from an older registry fails too.

    python3 checks/test_site_targets.py
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks"))
import sealed_keys  # noqa: E402


def explorer_targets(html: str) -> list:
    dec = json.JSONDecoder()
    for m in re.finditer(r'\{"', html):
        try:
            d, _ = dec.raw_decode(html[m.start():])
        except ValueError:
            continue
        if isinstance(d, dict) and "targets" in d:
            return d["targets"]
    sys.exit("site/explorer.html holds no data block")


def count_problems(home: str, targets: list) -> list:
    n = collections.Counter(t["role"] for t in targets)
    want = {"tuned": n["tuned"], "held-out": n["held-out"], "diagnostic": n["diagnostic"], "": len(targets)}
    out = []
    for role, k in want.items():
        got = [int(x) for x in re.findall(rf'href="explorer\.html#targets\?role={role}">\D*?(\d+)', home)]
        if got != [k]:
            out.append(f"the home page's link for role {role or 'all'} says {got}, the explorer lists {k}")
    return out


def name_problems(targets: list) -> list:
    out = []
    for t in targets:
        if sealed_keys.is_sealed(t["key"]):
            if t["name"] is not None or t["v1"]["verdict"] != "withheld":
                out.append(f"{t['key']}: held out, but the page describes it or its result")
        elif not t["name"]:
            out.append(f"{t['key']}: not held out, and the page has no description")
    return out


home = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
targets = explorer_targets((ROOT / "site" / "explorer.html").read_text(encoding="utf-8"))
fails = count_problems(home, targets) + name_problems(targets)
# planted faults: a target the home page does not count, one left undescribed, a held-out one described
open_t = next(t for t in targets if not sealed_keys.is_sealed(t["key"]))
held_t = next(t for t in targets if sealed_keys.is_sealed(t["key"]))
if len(count_problems(home, targets + [open_t])) != 2:
    fails.append("planted: a miscount is not caught")
if not name_problems([{**open_t, "name": None}]) or not name_problems([{**held_t, "name": "x"}]):
    fails.append("planted: a missing or leaked description is not caught")
for f in fails:
    print("  FAIL", f)
print(f"site targets: {len(targets)} counted alike on both pages, every open one described" if not fails else f"{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
