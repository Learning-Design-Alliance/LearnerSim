"""Tests for ensemble_switches.py, by test_clean_switches.py's harness (its CODE, run with this module in place of
clean_switches): 1 no-op bit identity, 2 build-time scope (exactly its constants change; each owned by its mechanism in
mechanism_map.yaml), 3 draw-aligned at build (no build array, no stream change), 4 it acts (the 90-day state differs
from the base), 5 mapped (an ablation in mechanism_map.yaml with these constants names the mechanism; the two
spacing-only arms have none and are reported UNMAPPED: mechanism_map.yaml is not edited here), 6 an arm is refused on
another form's base and the two spacing-only arms never pool, 7 under disc_spacing_only_d1 no order of practice leaves a
trace of its own. Each arm is compared with the base it is for (its `base` entry). Spent seed 0, N 200.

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
T_CODE = T.CODE
_caches = {}


def run(mode, name):
    """test_clean_switches.run on the base the arm `name` is for: world.py's defaults with the arm's `base` values set."""
    base = ES.ALL[name].get("base", {})
    key = tuple(sorted(base.items()))
    form = "".join(f"W.{k} = {v!r}\n" for k, v in key)
    T.CODE, T._cache = T_CODE.replace("import world as W\n", "import world as W\n" + form, 1), _caches.setdefault(key, {})
    return T.run(mode, "-" if mode == "base" else name)


MAPPED = {"no_item_memory": "no_item_memory", "no_known": "no_known"}


class EnsembleSwitches(unittest.TestCase):
    def test_1_noop(self):
        for n in ES.ALL:
            b, r = run("base", n), run("on", n)
            self.assertEqual(r["changed"], [], n)
            for k in ("build", "r_build", "days", "r_days", "log"):
                self.assertEqual(r[k], b[k], (n, k))

    def test_2_scope(self):
        own = CS.owners()
        for n, sw in ES.ALL.items():
            for k in sw["set"]:
                self.assertEqual(own[k][0], sw["mechanism"], (n, k))
            self.assertEqual(run("off", n)["changed"], sorted(sw["set"]), n)

    def test_3_draw_aligned(self):
        for n in ES.ALL:
            b, r = run("base", n), run("off", n)
            self.assertEqual(r["r_build"], b["r_build"], n)
            self.assertEqual(r["build"], b["build"], n)

    def test_4_acts(self):
        for n in ES.ALL:
            self.assertNotEqual(run("off", n)["days"], run("base", n)["days"], n)

    def test_5_mapped(self):
        import mechanism_map as MM
        specs = MM.ablation_specs(MM.load_map())
        for n, a in MAPPED.items():
            self.assertEqual({k: float(v) for k, v in specs[a]["set"].items()},
                             {k: float(v) for k, v in ES.SWITCHES[n]["set"].items()}, n)
        print("UNMAPPED (mechanism_map.yaml has no ablation; not edited here):",
              sorted(set(ES.ALL) - set(MAPPED)), file=sys.stderr)

    def test_6_each_arm_on_its_own_base(self):
        import world as W
        saved = {k: getattr(W, k) for k in ("IL_D1", "IL_D2", "DISC_G", "D1_G", "D2_G")}
        self.assertEqual((W.IL_D1, W.IL_D2), (1, 1))  # the release base's (D0063)
        try:
            with self.assertRaisesRegex(ValueError, "disc_spacing_only is an arm for a base with IL_D1 0"):
                ES.install("disc_spacing_only", W)
            self.assertEqual(W.DISC_G, saved["DISC_G"])  # refused before anything is set
            for k in ("IL_D1", "IL_D2"):
                setattr(W, k, 0)
                with self.assertRaisesRegex(ValueError, f"disc_spacing_only_d1 is an arm for a base with {k} 1"):
                    ES.install("disc_spacing_only_d1", W)
                setattr(W, k, 1)
        finally:
            for k, v in saved.items():
                setattr(W, k, v)
        self.assertFalse(ES.can_pool("disc_spacing_only", "disc_spacing_only_d1"))
        self.assertFalse(ES.can_pool("disc_spacing_only_d1", "disc_spacing_only"))
        self.assertTrue(ES.can_pool("no_known", "disc_spacing_only_d1"))

    def test_7_no_trace_of_order(self):
        b, r = run("base", "disc_spacing_only_d1"), run("off", "disc_spacing_only_d1")
        for k in ("discrim", "d2_r"):  # discrimination and commonality, both 0 at the build
            self.assertEqual(r["days"][k], r["build"][k], k)
            self.assertNotEqual(b["days"][k], b["build"][k], k)


if __name__ == "__main__":
    unittest.main(verbosity=1)
