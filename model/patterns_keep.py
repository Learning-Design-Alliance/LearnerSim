"""
A pattern run that leaves out the side experiments nobody asked for.

    KEEP_KEYS=P13_summer_loss,G1R_pav python3 patterns_keep.py --seed 0
    python3 patterns_keep.py --seed 0 --keep-file keep.json      # a JSON list of names, or an object with "keep"

patterns.py simulates one school year and, on the way, tries experiments on copies of its classroom: an extra month
with a leaderboard, a spacing trial, a belonging intervention. Each runs on its own copy (world.branch, which carries
its own random stream) and leaves the main classroom as it found it, so leaving one out moves no other statistic. The
ones listed in EXPERIMENTS below are most of the days a run simulates. Give the statistics you need: an experiment none
of whose statistics is on the list is left out, and everything else is patterns.py's own code, run as it is.

Every statistic in the file equals the full run's, byte for byte (checks/test_patterns_keep.py). Those of the
experiments left out are not in it, and neither are the run's verdicts, which read them; "left_out" names the
experiments, and the version ends in -keep, so the file cannot be taken for a full run's. A name asked for that the run
does not write is printed.

From another script, call install(P, O, keep) after importing patterns as P and open_tasks as O, and before replacing
any of their functions; then P.main(), then trim(path, left_out).
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")

_Z1 = tuple(f"Z1_{x}" for x in ("answer_practice", "answer_test", "answer_test_unit", "control_practice", "hint_practice",
                                "hint_test", "hint_test_unit"))
# experiment -> the statistics it writes. Only experiments that leave the main classroom exactly as it was belong here:
# the check compares every array, stream and counter of the classroom before and after each.
EXPERIMENTS = {
    "w1_belonging_intervention": ("W1_high_aff", "W1_low_aff", "W1_doubters", "W1_confident", "W1_done_high_aff",
                                  "W1_done_low_aff"),
    "at5_mindset": ("AT5_d", "AT5_bottom", "AT5_top"),
    "p3_far_transfer": ("P3_d10", "P3_d26", "P3_chess_gain_true"),
    "sp1_spacing": ("SP1_best_gap", "SP1_means"),
    "open_tasks.run": ("NWa_hits", "NWa_r", "NWc_find_absent", "NWc_find_present", "NWc_gap_sd", "NWc_ratio_all",
                       "NWc_ratio_top", "NWh_flat_early", "NWh_flat_late", "NWh_wicked_early", "NWh_wicked_late",
                       "NWi_structured", "NWi_wicked", "NWi_wicked_pooled"),
    "n2_board": ("N2_overall", "N2_top", "N2_bottom", "N2_other_classes"),
    "z1_src": tuple(f"{k}_src{s}" for k in _Z1 for s in (1, 2, 3)),
    "p4_assistance": ("P4_novice", "P4_expert", "P4_n_novice", "P4_n_expert"),
    "z1_gptbase": tuple(f"{k}_gptbase" for k in _Z1),
    "z1_ai_arms": _Z1,
    "ld_paired": ("LD_high_paired", "LD_high_paired_se"),
    "tf_tg": ("TF_compare", "TF_separate", "TF_ratio", "TG_routine", "TG_tell_far", "TG_invent_far", "TG_ratio"),
    "ld_practice": ("LD_low", "LD_high", "LD_low_success", "LD_high_success"),
    "le_transfer": ("LE_d",),
}
NEEDS = {"z1_src": "z1_ai_arms", "z1_gptbase": "z1_ai_arms"}  # an experiment that runs another one itself
# what the file holds of a full run's: the verdicts and their checks read every statistic
KEPT_FIELDS = ("version", "seed", "seconds", "stats", "bands", "attempts", "switches")


def place(P, O, name):
    """(module, function name) of an experiment."""
    return (O, "run") if name == "open_tasks.run" else (P, name)


def install(P, O, keep) -> list:
    """Replace each experiment none of whose statistics is in keep by one that returns NaN under its names (main's
    verdict code reads them; trim() takes them out). Returns the experiments left out."""
    keep, out = set(keep), []
    wanted = {name for name, keys in EXPERIMENTS.items() if keep & set(keys)}
    wanted |= {NEEDS[name] for name in wanted if name in NEEDS}
    for name, keys in EXPERIMENTS.items():
        if name in wanted:
            continue
        mod, fn = place(P, O, name)
        getattr(mod, fn)  # a renamed experiment is an error, not a silent full run
        setattr(mod, fn, lambda *a, _keys=keys, **k: dict.fromkeys(_keys, float("nan")))
        out.append(name)
    return out


def trim(path, left_out) -> dict:
    """The run's file without the statistics of the experiments left out and without its verdicts; rewritten in place."""
    d = json.loads(Path(path).read_text())
    gone = {k for name in left_out for k in EXPERIMENTS[name]}
    d = {k: d[k] for k in KEPT_FIELDS if k in d}
    d["stats"] = {k: v for k, v in d["stats"].items() if k not in gone}
    d["left_out"] = list(left_out)
    Path(path).write_text(json.dumps(d, indent=1))
    return d


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--keep-file", type=Path)
    a = ap.parse_args()
    keep = {k for k in os.environ.get("KEEP_KEYS", "").split(",") if k}
    if a.keep_file:
        d = json.loads(a.keep_file.read_text())
        keep |= set(d["keep"] if isinstance(d, dict) else d)
    if not keep:
        ap.error("name the statistics to keep, in KEEP_KEYS or --keep-file")
    import open_tasks as O
    import patterns as P
    left_out = install(P, O, keep)
    P.VERSION += "-keep"
    sys.argv = ["patterns.py", "--seed", str(a.seed)]
    with open(os.devnull, "w") as null, contextlib.redirect_stdout(null):  # its verdicts read what was left out
        P.main()
    path = Path(P.__file__).with_name("out") / f"patterns-{P.VERSION}-seed{a.seed}.json"
    d = trim(path, left_out)
    print(f"{path.name}: {len(d['stats'])} statistics in {d['seconds']} s; left out: {', '.join(left_out) or 'nothing'}")
    absent = sorted(keep - set(d["stats"]))
    if absent:
        print(f"asked for, not written by a pattern run: {', '.join(absent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
