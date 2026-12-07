# OBS_B_RATIO counterfactual read (rule: the observation-model study, Addenda 1, 1a and 1b,
# all registered before any arm was read). Spent seeds 0-4, the flight-1 pre-flight candidate f1occ's switches (OBS_2PL
# on), four arms that differ only in OBS_B_RATIO: obsb061 (.61, the registered point), obsb085 (.85, the blind point),
# obsb095 (.95, information) and obsb125 (1.25, counterfactual and the blind band's top). Exploration, not
# counted. Reads no corpus.
#
# GATE (PROCESS 38, enforced here): refuses to read any arm until the blind choice and the fresh-eyes level 1-4 audit are
# committed at HEAD (read from the commit, not the working tree), and the audit's verdict is not BLOCKING, or, when it
# is, a committed re-check by the same auditor reads a non-BLOCKING verdict (Addendum 1b).
#   python3 traces/obs_bratio_cf.py              # the read, after the gate
#   python3 traces/obs_bratio_cf.py --gate       # gate state only (reads no arm)
#   python3 traces/obs_bratio_cf.py --integrity  # outcome-free: outputs present; obsb061 == stored f1occ (equality only)
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

OUT = os.path.join(HERE, "out")
SEEDS = [0, 1, 2, 3, 4]
ARMS = {"obsb061": 0.61, "obsb085": 0.85, "obsb095": 0.95, "obsb125": 1.25}
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REL = (layout.MODEL_REL + '/')
AUDIT = "reviews/2026-11-06-obs-bratio-audit.md"
RECHECK = "reviews/2026-11-06-obs-bratio-audit-recheck.md"
BLIND = "reviews/2026-11-06-obs-bratio-blind-choice.md"
REPORT = os.path.join(OUT, "audit", "obs-bratio-cf.txt")
INF = float("inf")
# Addendum 1b: flight 1's counted difficulty/reliability rows, on flight 1's bands and its rule (k = 4 of 5 seeds in band;
# score_flight1.held_out_counted). Plain bands: the FloorNullBand null-first step of flight 1 is not repeated here.
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
COUNTED = _SB.restore("model/traces/obs_bratio_cf.py:COUNTED", {
           "LC_rho_cr_mid": (0.0, INF),                  # HARNESS_1104 sign band (STAGED_OFF_AGE_1); a flight-1 proxy
})          # targets.STAGED_HELDOUT_1, C2 direction
FIT_BANDS = _SB.restore("model/traces/obs_bratio_cf.py:FIT_BANDS", {})  # STAGED_HELDOUT_1 fit bands: report
K = 4
REPORT_ONLY = ["D1_trap", "D1_interactivity", "LC_rho", "P8_pre_post", "P8_rel_pre", "P8_rel_post",
               "OCC_rt_same", "OCC_rt_week", "OCC_retest_drop"]


def committed(rel):
    r = subprocess.run(["git", "show", f"HEAD:{REL}{rel}"], cwd=HERE, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def verdict_line(text):
    m = re.findall(r"^AUDIT VERDICT:\s*(.+)$", text, re.M)
    return m[-1].strip() if len(m) == 1 else None


def gate():
    why = []
    a, b = committed(AUDIT), committed(BLIND)
    if a is None:
        why.append(f"{AUDIT} not committed at HEAD")
    if b is None:
        why.append(f"{BLIND} not committed at HEAD")
    elif not re.search(r"^BLIND CHOICE:", b, re.M):
        why.append("blind choice has no 'BLIND CHOICE:' line")
    if a is not None:
        v = verdict_line(a)
        if v is None:
            why.append("audit needs exactly one 'AUDIT VERDICT:' line")
        elif "BLOCKING" in v.upper():
            r = committed(RECHECK)
            rv = verdict_line(r) if r else None
            if rv is None:
                why.append(f"audit BLOCKING and no committed re-check ({RECHECK}) with one verdict line")
            elif "BLOCKING" in rv.upper():
                why.append(f"re-check verdict: {rv}")
    return why


def path(tag, s):
    return os.path.join(OUT, f"patterns-v7k-ee-{tag}-seed{s}.json")


def integrity():
    for t in ARMS:
        print(t, "outputs present:", sum(os.path.exists(path(t, s)) for s in SEEDS), "of", len(SEEDS))
    same, iafm_only = [], []
    for s in SEEDS:
        if os.path.exists(path("obsb061", s)) and os.path.exists(path("f1occ", s)):
            a, b = (json.load(open(path(t, s))) for t in ("obsb061", "f1occ"))
            for d in (a, b):
                d.pop("seconds", None), d.pop("version", None)
            same.append(json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True))
            sa, sb = a.get("stats", {}), b.get("stats", {})
            diff = [k for k in set(sa) | set(sb) if json.dumps(sa.get(k)) != json.dumps(sb.get(k))]
            iafm_only.append(bool(diff) and all(k.startswith("IAFM_") for k in diff))
    print("obsb061 reproduces stored f1occ (per seed, equality only):", same)
    print("where not, differences confined to IAFM_* keys:", iafm_only)


def stat(d, k):
    v = d.get("stats", {}).get(k)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or math.isnan(v):
        return None
    return float(v)


def main():
    if "--gate" in sys.argv:
        w = gate()
        print("GATE: " + ("open" if not w else "shut - " + "; ".join(w)))
        return
    if "--integrity" in sys.argv:
        integrity()
        return
    w = gate()
    if w:
        sys.exit("refused (gate shut): " + "; ".join(w))
    import yaml
    reg = {e["key"]: e for e in __import__("targets_files").load(HERE)["entries"]}
    data = {t: [json.load(open(path(t, s))) for s in SEEDS] for t in ARMS}
    lines = []
    P = lambda x: (lines.append(x), print(x))
    P("OBS_B_RATIO counterfactual (Addenda 1/1a/1b), spent seeds 0-4, f1occ switches; paired vs obsb061 (.61)")
    P("arms: " + ", ".join(f"{t} {v}" for t, v in ARMS.items()) + "; 'moved' = |mean paired diff| > 2 SE (a screen)")
    others = [t for t in ARMS if t != "obsb061"]
    flips = {t: [] for t in others}
    moved = {t: [] for t in others}
    not_read, ctrl = [], None

    def row(k, band, rule, role, show):
        nonlocal ctrl
        v = {t: [stat(d, k) for d in data[t]] for t in ARMS}
        if any(x is None for t in ARMS for x in v[t]):
            not_read.append(k)
            return
        v = {t: np.array(x) for t, x in v.items()}

        def inb(a):
            if band is None:
                return None
            if rule == "k4":  # flight 1's own(): k of 5 seeds in band AND the pooled mean in band (score.counted_rule)
                return int(((a >= band[0]) & (a <= band[1])).sum()) >= K and band[0] <= a.mean() <= band[1]
            return band[0] <= a.mean() <= band[1]
        parts = []
        b0 = inb(v["obsb061"])
        for t in others:
            d = v[t] - v["obsb061"]
            se = float(np.std(d, ddof=1) / np.sqrt(len(d)))
            mv = abs(d.mean()) > 2 * se
            ia = inb(v[t])
            if band is not None and ia != b0:
                flips[t].append(f"{k} ({role}, {'in' if b0 else 'out'}->{'in' if ia else 'out'})")
            if mv:
                moved[t].append(k)
            if k == "P8_rel_pre" and t == "obsb125":
                ctrl = (float(d.mean()), se)
            parts.append(f"{t} {v[t].mean():+.3f} (diff {d.mean():+.3f}, SE {se:.3f}{', moved' if mv else ''}"
                         f"{'' if band is None else ', in' if ia else ', out'})")
        if show or (band is not None and any(f.startswith(k + " ") for t in others for f in flips[t])) \
                or any(k in moved[t] for t in others):
            bs = "" if band is None else f" band [{band[0]:g}, {band[1]:g}]{' 4 of 5' if rule == 'k4' else ' mean'}"
            P(f"  {k} [{role}]{bs}: obsb061 {v['obsb061'].mean():+.3f}{'' if band is None else ' in' if b0 else ' out'}; "
              + "; ".join(parts))

    P("\nFlight 1's counted difficulty/reliability rows (flight 1's bands, 4 of 5 seeds in band):")
    for k, b in COUNTED.items():
        row(k, b, "k4", "counted (flight 1)", True)
    P("\nFit bands and report-only rows (named):")
    for k, b in FIT_BANDS.items():
        row(k, b, "mean", "fit band", True)
    for k in REPORT_ONLY:
        row(k, None, None, "report-only", True)
    P("\ntargets.yaml rows that move or change their in-band reading (5-seed mean in band):")
    skip = set(COUNTED) | set(FIT_BANDS) | set(REPORT_ONLY) | {"LC_rho", "P8_pre_post"}
    for k in sorted(reg):
        if k not in skip:
            row(k, tuple(float(x) for x in reg[k]["band"]), "mean", reg[k]["role"], False)
    P("\nNot read (missing or NaN in some arm/seed): " + (", ".join(not_read) or "none"))
    P("Moved > 2 SE: " + "; ".join(f"{t}: {len(m)} rows" for t, m in moved.items()))
    for t in others:
        P(f"In-band reading changed, .61 -> {ARMS[t]}: " + (", ".join(flips[t]) or "none"))
    if ctrl is None or not (ctrl[0] < -2 * ctrl[1]):
        P(f"\nB_RATIO NOT REACHED: P8_rel_pre did not fall by 2 SE at 1.25 ({ctrl}); triage at harness/code, no DEPENDS read")
    elif flips["obsb125"]:
        P("\nB_RATIO DEPENDS: " + ", ".join(flips["obsb125"]))
    else:
        P("\nB_RATIO ROBUST: no banded row changes its in-band reading between .61 and 1.25")
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    open(REPORT, "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
