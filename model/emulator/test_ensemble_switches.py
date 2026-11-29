"""Tests for ensemble_switches.py, by test_clean_switches.py's harness (its CODE, run with this module in place of
clean_switches): 1 no-op bit identity, 2 build-time scope (exactly its constants change; each owned by its mechanism in
mechanism_map.yaml), 3 draw-aligned at build (no build array, no stream change), 4 it acts (the 90-day state differs
from the base), 5 mapped (an ablation in mechanism_map.yaml with these constants names the mechanism; disc_spacing_only
has none and is reported UNMAPPED: mechanism_map.yaml is not edited here). Spent seed 0, N 200.

    python3 emulator/test_ensemble_switches.py
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
sys.path.insert(0, str(HERE))
import test_clean_switches as T  # noqa: E402
import ensemble_switches as ES  # noqa: E402
import clean_switches as CS  # noqa: E402

T.CODE = T.CODE.replace("import clean_switches as CS", f"sys.path.insert(0, {str(HERE)!r})\nimport ensemble_switches as CS")
MAPPED = {"no_item_memory": "no_item_memory", "no_known": "no_known"}


class EnsembleSwitches(unittest.TestCase):
    def test_1_noop(self):
        b = T.run("base")
        for n in ES.SWITCHES:
            r = T.run("on", n)
            self.assertEqual(r["changed"], [], n)
            for k in ("build", "r_build", "days", "r_days", "log"):
                self.assertEqual(r[k], b[k], (n, k))

    def test_2_scope(self):
        own = CS.owners()
        for n, sw in ES.SWITCHES.items():
            for k in sw["set"]:
                self.assertEqual(own[k][0], sw["mechanism"], (n, k))
            self.assertEqual(T.run("off", n)["changed"], sorted(sw["set"]), n)

    def test_3_draw_aligned(self):
        b = T.run("base")
        for n in ES.SWITCHES:
            r = T.run("off", n)
            self.assertEqual(r["r_build"], b["r_build"], n)
            self.assertEqual(r["build"], b["build"], n)

    def test_4_acts(self):
        b = T.run("base")
        for n in ES.SWITCHES:
            self.assertNotEqual(T.run("off", n)["days"], b["days"], n)

    def test_5_mapped(self):
        import mechanism_map as MM
        specs = MM.ablation_specs(MM.load_map())
        for n, a in MAPPED.items():
            self.assertEqual({k: float(v) for k, v in specs[a]["set"].items()},
                             {k: float(v) for k, v in ES.SWITCHES[n]["set"].items()}, n)
        print("UNMAPPED (mechanism_map.yaml has no ablation; not edited here):",
              sorted(set(ES.SWITCHES) - set(MAPPED)), file=sys.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
