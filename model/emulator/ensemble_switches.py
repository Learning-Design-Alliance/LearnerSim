"""Rival switches for the world ensemble of fix-queue row 31 (emulator_v5.py), with clean_switches.py's interface:
SWITCHES is a pure dict literal (emulator_v5 parses it, never imports the repository's copy; the configuration label's
bit order is its key order) and install(name, W, on=False) sets each constant on a freshly imported world module and
asserts it took (on=True installs world.py's own values, the no-op). Installed from outside world.py; no pinned file is
edited. Tests: test_ensemble_switches.py (clean_switches' tests 1-4 and the mechanism_map check where an ablation exists).

Why these three (WORLD-ENSEMBLE-DESIGN.md step 1; rival_audit.yaml class A; diag/out/rival-screen/table.md states):
  no_item_memory     item-memory/none: work queue row 152 (joint fit leans to the rival; "enters row 31's ensemble").
  no_known           known-state/logistic-only: screen state CANDIDATE FIX ("joint fit on B8 and H1_bottom"), row 99.
  disc_spacing_only  discrimination/spacing-only: screen state OPEN: NEEDS A JOINT FIT (moves DC1_near, G1R_map, H1_top,
                     RE1, V8E_r_effort_pre inside or sideways). A history match is that joint fit.
                     ONLY ON THE 1.0 FORM (IL_D1 0): since D0063 the base does not read DISC_G, so there the arm would be the
                     base under another name. install() refuses it on such a base.

SWITCHES_D1, for a base with IL_D1 and IL_D2 on (D0063). It is a dict of its own because SWITCHES is the list the v5 and v6
runs labelled their configurations by; a later ensemble names the arms it takes from both.
  disc_spacing_only_d1  discrimination/spacing-only for that base: D1_G 0 (no discrimination learned from juxtaposition) and
                        D2_G 0 (a same-kind run builds no commonality). With D1_G 0 alone, blocking would still change
                        execution through commonality, a sequence effect that is not spacing.
The two spacing-only arms are one rival on two different bases, so their results are never pooled or compared as one arm
(`never_pool_with`; can_pool() is the check). Every committed result under disc_spacing_only (emulator v5 and v6, rows 92-93
and 400, the rival screen) is from before IL_D1 existed (4 Dec 2026) and holds for the 1.0 form only.
G9_R102 is not a switch here: it is a point (G9_AR x 8, G9_AS x .5) inside the G9 dials emulator_v5 varies.
"""
from __future__ import annotations

SWITCHES = {
    "no_item_memory": {"mechanism": "item-memory", "set": {"MEM_FAST": 0.0, "MEM_DUR": 0.0},
                       "what": "item-memory/none: MEM_FAST and MEM_DUR 0 (no item term in the response logit)"},
    "no_known": {"mechanism": "known-state", "set": {"USE_KNOWN": 0},
                 "what": "known-state/logistic-only: USE_KNOWN 0 (the logistic response alone, no known-or-guess state)"},
    "disc_spacing_only": {"mechanism": "discrimination", "set": {"DISC_G": 0.0},
                          "base": {"IL_D1": 0}, "never_pool_with": ["disc_spacing_only_d1"],
                          "what": "discrimination/spacing-only: DISC_G 0 (no discrimination growth from choices; "
                                  "similarity and its spacing route kept)"},
}
SWITCHES_D1 = {
    "disc_spacing_only_d1": {"mechanism": "discrimination", "set": {"D1_G": 0.0, "D2_G": 0.0},
                             "base": {"IL_D1": 1, "IL_D2": 1}, "never_pool_with": ["disc_spacing_only"],
                             "what": "discrimination/spacing-only on the D0063 base: D1_G and D2_G 0 (neither juxtaposition "
                                     "nor a same-kind run changes anything; confusion and similarity kept)"},
}
ALL = {**SWITCHES, **SWITCHES_D1}


def can_pool(a: str, b: str) -> bool:
    """False for two arms whose results are from different bases."""
    return b not in ALL[a].get("never_pool_with", ()) and a not in ALL[b].get("never_pool_with", ())


def install(name: str, W=None, on: bool = False):
    if W is None:
        import world as W
    for k, v in ALL[name].get("base", {}).items():
        if getattr(W, k) != v:
            raise ValueError(f"{name} is an arm for a base with {k} {v}; this one has {k} {getattr(W, k)}, where the arm "
                             "would not be the rival it names")
    for k, v in ALL[name]["set"].items():
        assert hasattr(W, k), f"{name}: {k} is not a world constant"
        val = getattr(W, k) if on else type(getattr(W, k))(v)
        setattr(W, k, val)
        assert getattr(W, k) == val, f"{name}: {k} did not take"
    return W
