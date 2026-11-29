"""
Job lists for the pre-staged fix plan of the bundle pre-flight's clause S (reviews/2026-11-06-prestage-S.md, DRAFT;
PROCESS 43.2). Writes them; runs nothing. Nothing here may be launched until the pre-flight's verdict names S, and the
counted batch only after its registration (seeds 82-86 named in the S draft; the budget is holdout.yaml) and review.

The switch strings are imported from preflight2.py (read only; it is pinned), so the candidate differs from pf2 in
exactly one switch: STATE_HL_SHORT 0.001 -> 0.3 (C-Sa). ov1b is pf2 without STATE_HL_SHORT; ov1b-base is the harness
flags alone (as overlay1b-counted-jobs.txt and preflight2-counted-jobs.txt).

    python3 prestage_s_jobs.py            # (re)write the five lists below in out/consolidate/
    python3 prestage_s_jobs.py --check    # exit 1 if a committed list differs from what this writes

Lists (patterns.py lines are rent.py `up` input, and `submit` infers their outputs; self-concept lines are JSON job
specs for `rent.py submit`, since shard.py on an `up` machine only knows patterns.py outputs):
  prestage-S-spent-jobs.txt        spent GO pass (rig 3, PROCESS 38): pfs-hl03 seeds 0-9, ov1b-base seeds 5-9
                                   (ov1b-base 0-4 are stored in out/)                    -> rent.py up ... 2 machines
  prestage-S-spent-sc-jobs.txt     pfs-hl03's self-concept runs, seeds 0-9               -> rent.py submit
  prestage-S-attrib-jobs.txt       attribution (diagnostic, development): ov1b on 77-81 -> rent.py up ... 1 machine
  prestage-S-attrib-sc-jobs.txt    ov1b's self-concept runs, 77-81                       -> rent.py submit
  prestage-S-counted-jobs.txt      counted batch, SEALED under out/sealed/prestage-s/counted/: pfs-hl03 and ov1b-base
                                   on 82-86 plus pfs-hl03's self-concept runs (JSON specs, sealed: prestage-s)
                                   -> rent.py submit whole-model out/consolidate/prestage-S-counted-jobs.txt
                                      --sealed prestage-s   (only after the spent pass reads a clean GO)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import preflight2 as P  # noqa: E402  (read only: SIM_SWITCHES, SIM_HARNESS)

CAND = "pfs-hl03"
OV1B = ",".join(x for x in P.SIM_SWITCHES.split(",") if not x.startswith("STATE_HL_SHORT="))
assert OV1B != P.SIM_SWITCHES and "STATE_HL_SHORT=0.001" in P.SIM_SWITCHES
SW = {CAND: OV1B + ",STATE_HL_SHORT=0.3", "ov1b": OV1B, "ov1b-base": ""}
SPENT, ATTRIB, COUNTED = range(10), (77, 78, 79, 80, 81), (82, 83, 84, 85, 86)
GATE = "prestage-s"
OUT = HERE / "out" / "consolidate"


def ov(tag):
    return ",".join(x for x in (SW[tag], P.SIM_HARNESS) if x)


def pat(tag, s):
    return (f'OVERRIDE="{ov(tag)}" TAG={tag} OMP_NUM_THREADS=1 python3 patterns.py --seed {s} '
            f'> out/consolidate/{tag}-seed{s}.log 2>&1')


def sc(tag, s, est=10):
    out = f"out/explore-selfconcept-{tag}-seed{s}.json"
    return json.dumps({"command": f'OVERRIDE="{ov(tag)}" TAG={tag} SEED={s} OMP_NUM_THREADS=1 python3 '
                                  f'explore_selfconcept.py > out/consolidate/sc-{tag}-seed{s}.log 2>&1',
                       "outputs": [out], "est_minutes": est})


def sealed(tag, s, kind):
    D = f"out/sealed/{GATE}/counted"
    if kind == "patterns":
        o, cmd = f"{D}/patterns-v7k-ee-{tag}-seed{s}.json", (
            f'mkdir -p {D}; [ -f {D}/patterns-v7k-ee-{tag}-seed{s}.json ] || (OVERRIDE="{ov(tag)}" TAG={tag} '
            f'OMP_NUM_THREADS=1 python3 patterns.py --seed {s} > {D}/{tag}-seed{s}.log 2>&1; '
            f'mv out/patterns-v7k-ee-{tag}-seed{s}.json {D}/)')
    else:
        o, cmd = f"{D}/explore-selfconcept-{tag}-seed{s}.json", (
            f'mkdir -p {D}; [ -f {D}/explore-selfconcept-{tag}-seed{s}.json ] || (OVERRIDE="{ov(tag)}" TAG={tag} '
            f'SEED={s} OMP_NUM_THREADS=1 python3 explore_selfconcept.py > {D}/sc-{tag}-seed{s}.log 2>&1; '
            f'mv out/explore-selfconcept-{tag}-seed{s}.json {D}/)')
    return json.dumps({"command": cmd, "outputs": [o], "sealed": GATE, "est_minutes": 10})


def lists() -> dict:
    return {
        "prestage-S-spent-jobs.txt": [pat(CAND, s) for s in SPENT] + [pat("ov1b-base", s) for s in range(5, 10)],
        "prestage-S-spent-sc-jobs.txt": [sc(CAND, s) for s in SPENT],
        "prestage-S-attrib-jobs.txt": [pat("ov1b", s) for s in ATTRIB],
        "prestage-S-attrib-sc-jobs.txt": [sc("ov1b", s) for s in ATTRIB],
        "prestage-S-counted-jobs.txt": [sealed(t, s, "patterns") for t in (CAND, "ov1b-base") for s in COUNTED]
                                       + [sealed(CAND, s, "sc") for s in COUNTED],
    }


def main():
    bad = 0
    for name, lines in lists().items():
        text = "\n".join(lines) + "\n"
        fp = OUT / name
        if "--check" in sys.argv:
            if not fp.exists() or fp.read_text() != text:
                print("differs:", fp.relative_to(HERE))
                bad = 1
        else:
            fp.write_text(text)
            print("wrote", fp.relative_to(HERE), len(lines), "lines")
    raise SystemExit(bad)


if __name__ == "__main__":
    main()
