"""G9's switch combinations are checked when the world is built, not at its first memory event.

The memory rivals (MEM_FLOOR 2, MEM_SAV, MEM_INTF, TWO_STORE) are built on the one-store decay, not under G9's two-trace
world. Switching one on with G9 on (the release base, G9 5) used to build a world that raised NotImplementedError at the
first lesson or attempt, deep inside a run. build() now refuses the combination with a ConfigError (a ValueError) that
says to set G9=0 with the rival; with G9=0 each rival builds and runs. The G9 two-trace switches (G9_TT, G9_DL, G9_CONS)
are refused the same way where they are not built: off G9 5, or combined with one another.

    python3 checks/test_g9_config.py

Builds worlds of N 200 and runs two school days of each memory rival under G9=0.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
SWITCHES = ("G9", "MEM_FLOOR", "MEM_SAV", "MEM_INTF", "TWO_STORE", "G9_TT", "G9_DL", "G9_CONS")
DEFAULTS = {s: getattr(W, s) for s in SWITCHES}
RIVALS = {"MEM_FLOOR": 2, "MEM_SAV": 1, "MEM_INTF": 1, "TWO_STORE": True}


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def with_switches(**sw):
    for s, v in DEFAULTS.items():
        setattr(W, s, v)
    for s, v in sw.items():
        setattr(W, s, v)


def refused(**sw):
    """(refused with a ConfigError at build, the message or the other exception)."""
    with_switches(**sw)
    err = getattr(W, "ConfigError", None)
    try:
        W.build(0)
    except Exception as e:  # noqa: BLE001 (any other exception is a failure of the check, reported)
        return (err is not None and isinstance(e, err) and isinstance(e, ValueError)), str(e) or repr(e)
    return False, "built"


def main():
    with_switches()
    try:
        W.build(0)
        check("the release base builds", True)
    except Exception as e:  # noqa: BLE001
        check("the release base builds", False, repr(e))
    for name, v in RIVALS.items():
        ok, msg = refused(G9=5, **{name: v})
        check(f"{name} with G9 5 is refused at build with a ConfigError", ok, msg)
        check(f"{name} with G9 5: the message names the fix (G9=0)", "G9=0" in msg, msg)
        with_switches(G9=0, **{name: v})
        try:
            w = W.build(0)
            for _ in range(2):
                W.school_day(w)
            check(f"{name} with G9 0 builds and runs", True)
        except Exception as e:  # noqa: BLE001
            check(f"{name} with G9 0 builds and runs", False, repr(e))
    for sw in ({"G9_CONS": 1, "G9": 0}, {"G9_CONS": 4, "G9_TT": 1}, {"G9_CONS": 4, "G9_DL": 1}, {"G9_CONS": 5},
               {"G9_TT": 3}, {"G9_TT": 1, "G9": 1}, {"G9_DL": 2}):
        ok, msg = refused(**sw)
        check(f"{sw} is refused at build with a ConfigError", ok, msg)
    with_switches()
    n_fail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - n_fail} passed, {n_fail} failed")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
