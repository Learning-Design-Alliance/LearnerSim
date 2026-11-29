# Goal -> harvesting ablation read (traces/goal_harvest_ablation.md; rule written before the runs). Spent seeds 0-4;
# exploration, not counted. Runs: a working note not in this repository goalharv. For each arm against its base: the gated harm
# rule (base decides, reference c2 run for information), calibration rows (score_v8g_c2.SPEC.calibration), every banded
# row by targets.yaml role, and the named rows (harvesting, G family, H1, help, achievement). Method as
# traces/obs2pl_screen.py. Output: out/audit/goal-harvest-ablation.txt.
import os, sys, json
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import numpy as np
import yaml
import score as S
import score_v8g_c2 as C2
OUT = os.path.join(HERE, "out")
seeds = [0, 1, 2, 3, 4]
REF = S.load_harm_reference(S.HARM_REFERENCE)
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
spec = C2.SPEC
reg = __import__("targets_files").load(HERE)["entries"]
role_of = {e["key"]: (e["role"], tuple(float(x) for x in e["band"])) for e in reg}
sc_path = {r.label: r.path for r in spec.calibration if r.source == "selfconcept"}
NAMED = ["harvest_share", "S1_harvesters", "careless_share",
         "G1R_map", "G1R_pap", "G1R_pav", "G1_map", "G1_pap", "G1_pav", "G2_share", "G2_heavy", "G2_partial", "G3_pap",
         "G3_value", "G4_map", "G4_wa", "G4_skip",
         "H1_bottom", "H1_top", "H1_bottom_1101b", "H1_top_1101b",
         "Z3_r_with_help", "Z3_r_hint_rate", "PS4_helpless", "M4_density", "M4_reciprocity",
         "P1_gain_1101b", "P1_share_1101b", "P2_achievement", "V8E_C2_ach_controlled", "AT1_d"]
ARMS = [("A0", "c2-gh2-gb-6.25", "c2gb625-h42.0", "c2-gb625-gh0", "c2gb625-gh0", True),
        ("A1", "c2-gb625-obs2pl", "c2gb625-obs2pl", "c2-gb625-obs2pl-gh0", "c2gb625-obs2pl-gh0", True),
        ("B0", "c2-gh2-gb-6.25", "c2gb625-h42.0", "c2-gb625-gh0wa", "c2gb625-gh0wa", False)]
lines = []
P = lambda x: (lines.append(x), print(x))
sc = lambda tag: [json.load(open(os.path.join(OUT, f"explore-selfconcept-{tag}-seed{s}.json"))) for s in seeds]


def vals(a, scd, key):
    if key in a[seeds[0]][0]:
        return np.array([a[s][0][key] if a[s][0][key] is not None else np.nan for s in seeds], float)
    if key in sc_path:
        return np.array([S._get(d, sc_path[key]) for d in scd], float)
    return None


def dist(m, b):
    return 0.0 if b[0] <= m <= b[1] else min(abs(m - b[0]), abs(m - b[1]))


def row(vb, va, band):
    d = va - vb
    se = float(np.std(d, ddof=1) / np.sqrt(len(d)))
    mb, ma = float(vb.mean()), float(va.mean())
    if band is None:
        return mb, ma, float(d.mean()), se, None, None, abs(d.mean()) > 2 * se, False, False
    ib, ia = band[0] <= mb <= band[1], band[0] <= ma <= band[1]
    better = (ia and not ib) or (not ia and not ib and dist(mb, band) - dist(ma, band) > 2 * se)
    worse = (ib and not ia) or (not ia and not ib and dist(ma, band) - dist(mb, band) > 2 * se)
    return mb, ma, float(d.mean()), se, ib, ia, abs(d.mean()) > 2 * se, better, worse


fmt_io = lambda b: "" if b is None else ("in" if b else "out")
verdicts = []
for name, bt, bsc, at, asc, decides in ARMS:
    base, arm = S.load(bt, seeds), S.load(at, seeds)
    sc_b, sc_a = sc(bsc), sc(asc)
    pids = [p for p in sorted(base[0][1]) if S.live(p)]
    P(f"\n=== {name}: {at} vs {bt} ({'decides' if decides else 'information'}) ===")
    h_base = S.harmed_of(S.judge(base, arm, pids, seeds, mode="gated", ref=REF))
    h_ref = S.harmed_of(S.judge(ref, arm, pids, seeds, mode="gated", ref=REF))
    P(f"Gated harm vs base: {h_base or 'none'}; vs reference c2 (information): {h_ref or 'none'}")
    cnt = lambda a, p: sum(bool(a[s][1][p]) if not isinstance(a[s][1][p], float) else a[s][1][p] >= 1 for s in seeds)
    P("Pattern passes of 5, base -> arm: " + "; ".join(f"{p} {cnt(base, p)}->{cnt(arm, p)}" for p in pids))
    P("Changed: " + ("; ".join(f"{p} {cnt(base, p)}->{cnt(arm, p)}" for p in pids if cnt(base, p) != cnt(arm, p)) or "none"))
    ok_b, cal_b, _ = S.calibration_rows(spec, base, seeds, sc_b)
    ok_a, cal_a, _ = S.calibration_rows(spec, arm, seeds, sc_a)
    left = [k for k in cal_a if cal_b[k]["ok"] and not cal_a[k]["ok"]]
    entered = [k for k in cal_a if not cal_b[k]["ok"] and cal_a[k]["ok"]]
    P("Calibration rows (base -> arm, band): " + "; ".join(
        f"{k} {cal_b[k]['mean']:+.3f}->{cal_a[k]['mean']:+.3f} [{cal_a[k]['band'][0]:.3f}, {cal_a[k]['band'][1]:.3f}]"
        f"{'' if cal_a[k]['ok'] else ' OUT'}" for k in cal_a))
    P(f"Calibration left band: {left or 'none'}; entered band: {entered or 'none'}; out on both: "
      f"{[k for k in cal_a if not cal_a[k]['ok'] and not cal_b[k]['ok']] or 'none'}")
    rows = {"held-out": [], "tuned": [], "diagnostic": []}
    for e in reg:
        k = e["key"]
        vb, va = vals(base, sc_b, k), vals(arm, sc_a, k)
        if vb is None or va is None or np.isnan(vb).any() or np.isnan(va).any():
            rows[e["role"]].append((k, None)); continue
        rows[e["role"]].append((k, row(vb, va, role_of[k][1])))
    for role in ("held-out", "tuned", "diagnostic"):
        rs = rows[role]
        mv = [(k, r) for k, r in rs if r and r[6]]
        P(f"{role}: {len(rs)} rows, {sum(1 for _, r in rs if r is None)} not read; moved > 2 SE: {len(mv)}; "
          f"in band base {sum(1 for _, r in rs if r and r[4])} -> arm {sum(1 for _, r in rs if r and r[5])}")
        for k, r in mv:
            mb, ma, dm, se, ib, ia, _, b_, w_ = r
            band = role_of[k][1]
            P(f"  {k}: {mb:+.3f} -> {ma:+.3f} (diff {dm:+.3f}, SE {se:.3f}) band [{band[0]:g}, {band[1]:g}] "
              f"{fmt_io(ib)}->{fmt_io(ia)}{' BETTER' if b_ else ''}{' WORSE' if w_ else ''}")
        if role != "diagnostic":
            P(f"  {role} better: {[k for k, r in rs if r and r[7]] or 'none'}; worse: {[k for k, r in rs if r and r[8]] or 'none'}")
    P("Named rows (role, band; base -> arm, diff, SE):")
    for k in NAMED:
        vb, va = vals(base, sc_b, k), vals(arm, sc_a, k)
        if vb is None or va is None or np.isnan(vb).any() or np.isnan(va).any():
            P(f"  {k}: not read"); continue
        role, band = role_of.get(k, ("unregistered", None))
        mb, ma, dm, se, ib, ia, mv_, b_, w_ = row(vb, va, band)
        bs = f"[{band[0]:g}, {band[1]:g}] {fmt_io(ib)}->{fmt_io(ia)}" if band else "no band"
        P(f"  {k} ({role}, {bs}): {mb:+.4f} -> {ma:+.4f} (diff {dm:+.4f}, SE {se:.4f}){' MOVED' if mv_ else ''}"
          f"{' BETTER' if b_ else ''}{' WORSE' if w_ else ''}")
    v = []
    if h_base:
        v.append(f"GATED HARM ON {', '.join(h_base)}")
    if left:
        v.append(f"CALIBRATION OUT {', '.join(left)}")
    verdicts.append(f"GOAL-HARVEST ABLATION {name}: " + ("; ".join(v) if v else "NO GATED HARM; CALIBRATION HELD")
                    + ("" if decides else " (information)"))
P("")
for v in verdicts:
    P(v)
open(os.path.join(OUT, "audit", "goal-harvest-ablation.txt"), "w").write("\n".join(lines) + "\n")
