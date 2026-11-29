"""
Consolidation pass (after v7k): more seeds of the base, and each mechanism removed in turn, to see
which registered patterns each mechanism actually carries.

    python3 consolidate.py run      # queue every run, WORKERS at a time; skips runs already written
    python3 consolidate.py report   # out/consolidate/REPORT.md from the JSONs

A run is patterns.py under OVERRIDE (module constants replaced at import; see the end of world.py) and a
TAG naming it. Output: out/patterns-v7k-ee-<tag>-seed<seed>.json.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
WORKERS = int(os.environ.get("WORKERS", "4"))

BASE_SEEDS = [0, 1, 2, 3, 4]
ABLATION_SEEDS = [0, 1]
# name: (what is removed, overrides)
ABLATIONS = {
    "base": ("nothing", ""),
    "space_v7f": ("v7h's spacing rule replaced by v7f's", "SPACE_RULE=v7f"),
    "space_off": ("spacing (half-lives fixed at teaching)", "SPACE_RULE=none"),
    "no_coupling": ("mutualism coupling between components", "C_COUPLING=0.05"),
    "no_forgetting": ("component forgetting", "KC_HALF=1000000.0"),
    "no_misconceptions": ("intuitive fragments", "MIS_PREV=0.0"),
    "no_discrimination": ("confusion between neighbouring components", "SIM_MAX=0.0"),
    "no_span": ("transfer span / noticing", "NOTICE_0=50.0"),
    "no_familiarity": ("recognition by familiarity", "FAM_REC=0.0"),
    "no_known": ("known state with small slip", "USE_KNOWN=0"),
    "no_elimination": ("option elimination", "USE_ELIM=0"),
    "no_goals": ("goal effects on behaviour", "GOAL_SCALE=0.0"),
    "no_attribution": ("attribution consequences and quitting", "AB_BETA=0.0,AB_PAV=0.0,HELP_TAU=0.0,EFF_TAU=0.0,EXT_VAL=0.0,Q_RUN=0.0,Q_AB=0.0"),
    "no_belonging": ("belonging and identity effects", "IDC=0.0,BEL_SKIP=0.0,PROT_K=0.0,BS_TEACH=0.0,BS_PEER=0.0,BS_REC=0.0"),
    "no_peers": ("peer help", "PEER_SHARE=0.0"),
    "no_parents": ("parental help", "PARENT_HELP=0.0"),
    "no_teacher_refute": ("teachers' work on misconceptions", "REFUTE=0.0,SC_REF=0.0"),
    "no_state": ("persistent state and engagement episodes", "STATE_SD=0.0,ENGAGE_SD=0.0"),
    "no_rapid": ("rapid guessing", "RG0=-50.0"),
    "no_task_class": ("task-class knowledge growth", "G_TASK=0.0"),
}
# Candidate changes run through the same harness (not ablations; excluded from the consolidation report)
CANDIDATES = {"sc_v7w3": ("v7w3 self-concept module", "SC_V7W=1,SC_LAMBDA=0.5,SC_A=0.8,SC_C=-0.05,SC_PHI=0.35,SC_PSI=0.3,"
                                                       "SC_SIGMA=2.0,SC_RESID_TAU=24.0,SC_SCALE=0.56")}


def jobs():
    for tag, (_, ov) in ABLATIONS.items():
        for seed in (BASE_SEEDS if tag == "base" else ABLATION_SEEDS):
            yield tag, ov, seed


def out_path(tag, seed):
    return OUT / f"patterns-v7k-ee-{tag}-seed{seed}.json"


FOLLOWUP = [("space_v7f", s) for s in (2, 3, 4)] + [("space_off", s) for s in (2, 3, 4)]  # the spacing rules on equal seeds


def run(followup=False, candidate=None):
    if candidate:
        todo = [(candidate, CANDIDATES[candidate][1], s) for s in BASE_SEEDS]
    else:
        todo = [(t, ABLATIONS[t][1], s) for t, s in FOLLOWUP] if followup else list(jobs())
    queue = [j for j in todo if not out_path(j[0], j[2]).exists()]
    live = []
    (OUT / "consolidate").mkdir(exist_ok=True, parents=True)
    while queue or live:
        while queue and len(live) < WORKERS:
            tag, ov, seed = queue.pop(0)
            env = dict(os.environ, OVERRIDE=",".join(filter(None, [os.environ.get("BASE_OV", ""), ov])), TAG=tag)  # BASE_OV: harness switches for every run
            log = open(OUT / "consolidate" / f"{tag}-seed{seed}.log", "w")
            live.append((subprocess.Popen([sys.executable, "patterns.py", "--seed", str(seed)], cwd=HERE, env=env,
                                          stdout=log, stderr=subprocess.STDOUT), tag, seed))
            print(f"start {tag} seed {seed}", flush=True)
        time.sleep(10)
        for proc, tag, seed in list(live):
            if proc.poll() is not None:
                live.remove((proc, tag, seed))
                print(f"done {tag} seed {seed} rc={proc.returncode}", flush=True)


def checks_of(d):
    out = dict(d["checks"])
    for key in [k for k in d if k.endswith("_checks")]:
        out.update({f"{key[:-7]}:{c}": v for c, v in d[key].items()})
    return out


def report():
    rows = {}
    for tag in ABLATIONS:
        res = []
        for seed in (BASE_SEEDS if tag == "base" else ABLATION_SEEDS):
            p = out_path(tag, seed)
            if p.exists():
                res.append(checks_of(json.loads(p.read_text())))
        rows[tag] = res
    base = rows["base"]
    names = sorted(base[0]) if base else []
    pass_rate = {n: sum(bool(r[n]) for r in base) / len(base) for n in names}
    lines = ["# Consolidation report", "",
             f"Base: {len(base)} seeds. A pattern counts as **carried** by the base if it passes on every base seed, "
             "**fragile** if on some. For each ablation (2 seeds), a carried pattern **lost** on both seeds, or a "
             "pattern **gained** on both, is listed.", "",
             "## Base pass rates", "", "| Pattern | Base seeds passing |", "|---|---|"]
    for n in names:
        lines.append(f"| {n} | {sum(bool(r[n]) for r in base)} / {len(base)} |")
    lines += ["", "## What each mechanism carries", "",
              "Lost and gained follow the registered rules. Two columns are added after the runs: *lost on either "
              "seed* (the registered pruning test) and *gained from absent*, a pattern passing on at most 1 of 5 base "
              "seeds that passes on both ablation seeds. Fragile patterns pass on both seeds of most ablations by "
              "chance, so the plain gained column is mostly noise.", "",
              "| Removed | Lost (both seeds) | Lost on either seed | Gained from absent | Gained (any non-carried) |", "|---|---|---|---|---|"]
    prune = []
    for tag, (what, _) in ABLATIONS.items():
        if tag == "base" or len(rows[tag]) < len(ABLATION_SEEDS):
            continue
        lost = [n for n in names if pass_rate[n] == 1 and all(not r.get(n, False) for r in rows[tag])]
        either = [n for n in names if pass_rate[n] == 1 and any(not r.get(n, False) for r in rows[tag])]
        gained = [n for n in names if pass_rate[n] < 1 and all(r.get(n, False) for r in rows[tag])]
        from_absent = [n for n in gained if pass_rate[n] <= 0.2]
        if not lost and not either:
            prune.append(tag)
        lines.append(f"| {what} (`{tag}`) | {', '.join(lost) or '—'} | {', '.join(either) or '—'} | "
                     f"{', '.join(from_absent) or '—'} | {', '.join(gained) or '—'} |")
    lines += ["", "**Pruning candidates** (support nothing, lose nothing on either seed): "
              + (", ".join(f"`{t}`" for t in prune) or "none") + "."]
    (OUT / "consolidate" / "REPORT.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# The spacing rules on equal seeds (PREREGISTRATION.md, registered before these runs)
EXCLUDED = {"P6", "P9", "P8", "M1", "M2", "EE2", "SP1", "LD", "LE"}
SETTLED = {"B2": None, "C4": None, "C4t": None}  # B2r and C4m are the current forms
VERSION_ORDER = ["", "v5a", "v5b", "v5c", "v5d", "v6a", "v6b", "v6c", "v6d", "v7c", "v7d", "v7e", "v7f", "v7g", "v7h", "v7i", "v7j", "ee"]
AFTER_V7H = {"v7h", "v7i", "v7j", "ee"}


def latest(checks):
    """One check per pattern ID, from the latest version that registers it."""
    best = {}
    for k, v in checks.items():
        ver, pid = (k.split(":") + [""])[:2] if ":" in k else ("", k)
        if pid in SETTLED:
            continue
        if pid not in best or VERSION_ORDER.index(ver) > VERSION_ORDER.index(best[pid][0]):
            best[pid] = (ver, bool(v))
    return best


def nwh_check(st) -> bool:
    """NW-h as corrected (PREREGISTRATION "NW-h harness correction", review): on the K = 0 task fully connected
    copying is not behind at round 30 when its deficit is under half the rugged task's. One rule in one place: score,
    diagnosticity and (after the running batch) patterns.py read it."""
    return st["NWh_wicked_early"] > 0 and st["NWh_wicked_late"] < 0 and st["NWh_flat_late"] > st["NWh_wicked_late"] / 2


def nwh_check_old(st) -> bool:
    """NW-h by its rule before the correction (registered until 2026-11-01): for counterfactual verdicts only."""
    return st["NWh_wicked_early"] > 0 and st["NWh_wicked_late"] < 0 and st["NWh_flat_late"] >= 0


def latest_corrected(d):
    """latest(checks_of(d)) with stored verdicts replaced by corrected rules where the statistics allow."""
    best = latest(checks_of(d))
    st = d.get("stats", {})
    if "NW-h" in best and all(k in st for k in ("NWh_wicked_early", "NWh_wicked_late", "NWh_flat_late")):
        best["NW-h"] = (best["NW-h"][0], nwh_check(st))
    return best


def spacing_report():
    from math import comb
    seeds = [0, 1, 2, 3, 4]
    rule = {t: [latest(checks_of(json.loads(out_path(t, s).read_text()))) for s in seeds] for t in ("base", "space_v7f", "space_off")}
    ids = sorted(rule["base"][0])
    counted = [i for i in ids if i not in EXCLUDED]
    passes = {t: {i: sum(r[i][1] for r in rule[t]) for i in ids} for t in rule}
    diff = [i for i in counted if passes["base"][i] != passes["space_v7f"][i]]
    f_better = sum(passes["space_v7f"][i] > passes["base"][i] for i in diff)
    n = len(diff)
    tail = sum(comb(n, k) for k in range(0, min(f_better, n - f_better) + 1)) / 2 ** n if n else 1.0
    p = min(1.0, 2 * tail)
    total = {t: sum(passes[t][i] for i in counted) for t in rule}
    if p < 0.05 and f_better > n - f_better:
        decision = "v7f becomes the base"
    elif p < 0.05:
        decision = "v7h wins"
    else:
        decision = "v7h retained by default (no significant difference)"
    when = lambda i: "after v7h" if rule["base"][0][i][0] in AFTER_V7H else "before v7h"
    lines = ["# The spacing rules on equal seeds", "",
             f"{len(counted)} patterns counted (excluded, reported: {', '.join(sorted(EXCLUDED))}). Passes over 5 seeds: "
             f"v7h {total['base']}, v7f {total['space_v7f']}, no spacing {total['space_off']}.", "",
             f"Patterns whose pass counts differ: {n}; v7f ahead on {f_better}, v7h on {n - f_better}; two-sided sign test p = {p:.3f}.",
             f"**Decision: {decision}.**", "", "| Held at | v7h | v7f | no spacing |", "|---|---|---|---|"]
    for k in (3, 4, 5):
        lines.append(f"| ≥ {k} of 5 | " + " | ".join(str(sum(passes[t][i] >= k for i in counted)) for t in ("base", "space_v7f", "space_off")) + " |")
    for label in ("before v7h", "after v7h"):
        sub = [i for i in counted if when(i) == label]
        lines.append(f"| passes, patterns registered {label} ({len(sub)}) | " + " | ".join(str(sum(passes[t][i] for i in sub)) for t in ("base", "space_v7f", "space_off")) + " |")
    lines += ["", "| Pattern | v7h | v7f | no spacing | |", "|---|---|---|---|---|"]
    for i in ids:
        if i in diff or i in ("P13", "IL1", "LB", "SP1", "LD", "LE"):
            tag = "excluded" if i in EXCLUDED else ("spacing subset" if i in ("P13", "IL1", "LB") else "")
            lines.append(f"| {i} | {passes['base'][i]} | {passes['space_v7f'][i]} | {passes['space_off'][i]} | {tag} |")
    (OUT / "consolidate" / "SPACING.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# The base the consolidation ablations ran against (batched re-baseline, 2026-10-31): the base seeds 0-4 were re-run
# for v8e and later, and these runs kept under this tag.
CONSOLIDATION_BASE = "base"  # the W1b re-baseline (a working note not in this repository, 2026-11-01); was "base-prev8e"


def diagnosticity(base_tag=CONSOLIDATION_BASE):
    """Per pattern ID: perturbations that move its pass rate by >= .5, against chance (PREREGISTRATION.md)."""
    from math import comb
    base = [latest_corrected(json.loads(out_path(base_tag, s).read_text())) for s in BASE_SEEDS]
    ids = sorted(base[0])
    tags = [t for t in ABLATIONS if t != "base"]
    abl = {t: [latest_corrected(json.loads(out_path(t, s).read_text())) for s in ABLATION_SEEDS] for t in tags}
    k = len(ABLATION_SEEDS)
    rows = []
    for i in ids:
        nb = sum(b[i][1] for b in base)
        rb = nb / len(base)
        r = (nb + 0.5) / (len(base) + 1)
        chance = sum(comb(k, x) * r ** x * (1 - r) ** (k - x) for x in range(k + 1) if abs(x / k - rb) >= 0.5)
        moved = []
        for t in tags:
            ra = sum(a[i][1] for a in abl[t]) / k
            if abs(ra - rb) >= 0.5:
                moved.append(f"{t}{'−' if ra < rb else '+'}")
        excess = len(moved) - chance * len(tags)
        label = ("diagnostic" if excess >= 2 else "insensitive" if (not moved and nb > 0) else
                 "out of reach" if (not moved and nb == 0) else "weak")
        rows.append((i, nb, len(moved), chance * len(tags), excess / len(tags), label, moved))
    rows.sort(key=lambda r: -r[4])
    lines = ["# Diagnosticity of each pattern", "",
             "A perturbation is sensitive for a pattern if it moves the pass rate by at least .5 from the base's "
             "(5 seeds; perturbations on 2). Expected: sensitive perturbations from two seeds alone, at the "
             "pattern's base rate. Mechanisms marked − lose the pattern when removed (they support it); + gain it "
             "(they oppose it). Excluded patterns are listed but marked.", "",
             "| Pattern | Base passes (of 5) | Sensitive | Expected by chance | Diagnosticity | Label | Mechanisms |",
             "|---|---|---|---|---|---|---|"]
    for i, nb, m, e, d, lab, moved in rows:
        name = f"{i} (excluded)" if i in EXCLUDED else i
        lines.append(f"| {name} | {nb} | {m} | {e:.2f} | {d:.2f} | {lab} | {', '.join(moved) or '—'} |")
    counts = {lab: sum(r[5] == lab for r in rows if r[0] not in EXCLUDED) for lab in ("diagnostic", "weak", "insensitive", "out of reach")}
    lines += ["", "Counted patterns by label: " + ", ".join(f"{k} {v}" for k, v in counts.items()) + "."]
    (OUT / "consolidate" / "DIAGNOSTICITY.md").write_text("\n".join(lines) + "\n")
    if __name__ == "__main__":
        print("\n".join(lines))
    return {r[0]: {"label": r[5], "moved": r[6], "diagnosticity": r[4]} for r in rows}


if __name__ == "__main__":
    {"run": run, "followup": lambda: run(followup=True), "candidate": lambda: run(candidate=sys.argv[2]), "report": report, "spacing": spacing_report, "diagnosticity": diagnosticity}[sys.argv[1]]()
