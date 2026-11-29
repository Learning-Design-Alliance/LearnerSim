"""
Harness profiling and harness subsets for patterns.py (work queue §4 speed item: history matching reads ~40 of ~350
statistics). patterns.py is not edited: main() looks its harness functions up by name when it calls them, so this
driver replaces them in the module before calling main().

    PROFILE: python3 patterns_subset.py profile --seed 0      -> out/harness-profile.json (seconds and keys per harness)
    SUBSET:  KEEP_KEYS=a,b,c python3 patterns_subset.py run --seed 0
             harnesses none of whose keys is needed return the reference run's keys as NaN (shaped like the reference
             run's values, SUBSET_REF, so lists stay lists) (so patterns.py's own
             verdict code still runs); the output file is marked "subset": the skipped statistics are not data.

A subset run must reproduce the full run's value of every kept key exactly (PROCESS §9 "Speed-ups"); `check` compares.
A harness that consumes the main stream's draws would break that; the check finds it.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import open_tasks as O
import patterns as P

OUT = Path(__file__).with_name("out")
PROFILE = OUT / "harness-profile.json"
# every function main() calls with r.update(...): the harnesses
HARNESSES = ["p3_far_transfer", "kp_before", "w1_belonging_intervention", "at5_mindset", "p4_assistance", "z1_ai_arms",
             "n2_board", "ld_practice", "le_transfer", "tf_tg", "il_interleaving", "ps_skill_builder", "ps4_helpless",
             "rf1_refutation", "hc1_hypercorrection", "sp1_spacing", "n1_tipping", "m1_m2_discussion", "m3_central",
             "p9_testing", "p12_design", "v8e_stats", "v8e2_stats", "v8e4_stats", "v8e5_stats", "v8e6_stats",
             "v8f_stats", "p5_p6_rich", "p1_cold_nodes", "p5_item_repeat", "p7_memory", "p10_chunks",
             "p11_between_within", "t1_transitions", "c4_misconceptions", "d1_item_difficulty", "z3_assistance",
             "v5b_patterns", "g1_reported", "kp_term_pooled", "m4_help_network", "m4_nominations", "tk_teacher",
             "ph_parents", "v5d_end", "la_formats", "lb_year", "lb_known", "lc_levels", "lf_fluency", "v6b_end",
             "kp_end", "v7d_end", "ee_check", "es1_pairs", "pstate_repeat", "kp_term_end"]


def _worlds(a):
    return [x for x in a if hasattr(x, "sitting") and hasattr(x, "theta")]


def _wrap_profile(name, f, log):
    def g(*a, **k):
        t = time.time()
        ws = _worlds(a)
        before = [x.sitting for x in ws]
        out = f(*a, **k)
        e = log.setdefault(name, {"seconds": 0.0, "calls": 0, "keys": [], "sitting_delta": []})
        e["sitting_delta"].append([x.sitting - b for x, b in zip(ws, before)])
        e["seconds"] += time.time() - t
        e["calls"] += 1
        if isinstance(out, dict):
            e["keys"] = sorted(set(e["keys"]) | set(out))
        return out
    return g


def _nan_like(v):
    """A placeholder shaped like a reference value: NaN, or a list (nested) of NaN."""
    if isinstance(v, list):
        return [_nan_like(x) for x in v]
    if isinstance(v, dict):
        return {k: _nan_like(x) for k, x in v.items()}
    return float("nan")


def _wrap_skip(name, f, keys, keep, ref, sitting_delta=None):
    if name == "kp_term_end" or not keys or set(keys) & keep:
        return f
    deltas = iter(sitting_delta or [])

    def skipped(*a, **k):
        # PSTATE keys probe answers by the main world's sitting counter: advance it as the harness would have
        for x, dlt in zip(_worlds(a), next(deltas, [])):
            x.sitting += dlt
        return {key: _nan_like(ref.get(key, float("nan"))) for key in keys}
    return skipped


def main():
    mode = sys.argv[1]
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    if mode == "profile":
        log = {}
        for n in HARNESSES:
            setattr(P, n, _wrap_profile(n, getattr(P, n), log))
        orun = O.run
        O.run = _wrap_profile("open_tasks.run", orun, log)
        t = time.time()
        P.main()
        log["_total_seconds"] = time.time() - t
        PROFILE.write_text(json.dumps(log, indent=1) + "\n")
    elif mode == "run":
        prof = json.loads(PROFILE.read_text())
        keep = set(filter(None, os.environ.get("KEEP_KEYS", "").split(",")))
        ref = json.loads(Path(os.environ.get("SUBSET_REF", OUT / "patterns-v7k-ee-wt500-subset-ref-seed0.json")).read_text())["stats"]
        for n in HARNESSES:
            setattr(P, n, _wrap_skip(n, getattr(P, n), prof.get(n, {}).get("keys", []), keep, ref,
                                     prof.get(n, {}).get("sitting_delta")))
        if "open_tasks.run" in prof:
            O.run = _wrap_skip("open_tasks.run", O.run, prof["open_tasks.run"]["keys"], keep, ref,
                               prof["open_tasks.run"].get("sitting_delta"))
        P.main()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
