# OBS_2PL screen read (traces/obs2pl_screen.md; rule written before the runs). Spent seeds 0-4; exploration, not counted.
# Runs: a working note not in this repository obs2pl (arm) against the vpre base c2-gh2-gb-6.25 / c2gb625-h42.0. Harm: the gated
# rule against the base (decides) and the reference c2 run (information), as traces/value_pre_screen.py. Calibration rows:
# score_v8g_c2.SPEC.calibration. Every banded row by targets.yaml role. Output: out/audit/obs2pl-screen.txt.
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
base, arm = S.load("c2-gh2-gb-6.25", seeds), S.load("c2-gb625-obs2pl", seeds)
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
sc = lambda tag: [json.load(open(os.path.join(OUT, f"explore-selfconcept-{tag}-seed{s}.json"))) for s in seeds]
sc_b, sc_a = sc("c2gb625-h42.0"), sc("c2gb625-obs2pl")
pids = [p for p in sorted(base[0][1]) if S.live(p)]
lines = []
P = lambda x: (lines.append(x), print(x))

h_base = S.harmed_of(S.judge(base, arm, pids, seeds, mode="gated", ref=REF))
h_ref = S.harmed_of(S.judge(ref, arm, pids, seeds, mode="gated", ref=REF))
P(f"Gated harm vs base (decides): {h_base or 'none'}; vs reference c2 (information): {h_ref or 'none'}")
cnt = lambda a, p: sum(bool(a[s][1][p]) if not isinstance(a[s][1][p], float) else a[s][1][p] >= 1 for s in seeds)
P("Pattern passes of 5, base -> arm: " + "; ".join(f"{p} {cnt(base, p)}->{cnt(arm, p)}" for p in pids))
P("Changed: " + ("; ".join(f"{p} {cnt(base, p)}->{cnt(arm, p)}" for p in pids if cnt(base, p) != cnt(arm, p)) or "none"))

# calibration rows
spec = C2.SPEC
ok_b, cal_b, _ = S.calibration_rows(spec, base, seeds, sc_b)
ok_a, cal_a, _ = S.calibration_rows(spec, arm, seeds, sc_a)
left = [k for k in cal_a if cal_b[k]["ok"] and not cal_a[k]["ok"]]
entered = [k for k in cal_a if not cal_b[k]["ok"] and cal_a[k]["ok"]]
P("Calibration rows (base -> arm, band): " + "; ".join(
    f"{k} {cal_b[k]['mean']:+.3f}->{cal_a[k]['mean']:+.3f} [{cal_a[k]['band'][0]:.3f}, {cal_a[k]['band'][1]:.3f}]"
    f"{'' if cal_a[k]['ok'] else ' OUT'}" for k in cal_a))
P(f"Calibration left band: {left or 'none'}; entered band: {entered or 'none'}; out on both: "
  f"{[k for k in cal_a if not cal_a[k]['ok'] and not cal_b[k]['ok']] or 'none'}")

# every banded row by role
reg = __import__("targets_files").load(HERE)["entries"]
sc_path = {r.label: r.path for r in spec.calibration if r.source == "selfconcept"}


def vals(a, scd, key):
    if key in a[seeds[0]][0]:
        return np.array([a[s][0][key] for s in seeds], float)
    if key in sc_path:
        return np.array([S._get(d, sc_path[key]) for d in scd], float)
    return None


def dist(m, b):
    return 0.0 if b[0] <= m <= b[1] else min(abs(m - b[0]), abs(m - b[1]))


rows = {"held-out": [], "tuned": [], "diagnostic": []}
for e in reg:
    k, band = e["key"], tuple(float(x) for x in e["band"])
    vb, va = vals(base, sc_b, k), vals(arm, sc_a, k)
    if vb is None or va is None or np.isnan(vb).any() or np.isnan(va).any():
        rows[e["role"]].append((k, None)); continue
    d = va - vb
    se = float(np.std(d, ddof=1) / np.sqrt(len(d)))
    mb, ma = float(vb.mean()), float(va.mean())
    ib, ia = band[0] <= mb <= band[1], band[0] <= ma <= band[1]
    moved = abs(d.mean()) > 2 * se
    better = (ia and not ib) or (not ia and not ib and dist(mb, band) - dist(ma, band) > 2 * se)
    worse = (ib and not ia) or (not ia and not ib and dist(ma, band) - dist(mb, band) > 2 * se)
    rows[e["role"]].append((k, (mb, ma, float(d.mean()), se, ib, ia, moved, better, worse, band)))
for role in ("held-out", "tuned", "diagnostic"):
    rs = rows[role]
    mv = [(k, r) for k, r in rs if r and r[6]]
    P(f"\n{role}: {len(rs)} rows, {sum(1 for _, r in rs if r is None)} not read; moved > 2 SE: {len(mv)}; "
      f"in band base {sum(1 for _, r in rs if r and r[4])} -> arm {sum(1 for _, r in rs if r and r[5])}")
    for k, r in mv:
        mb, ma, dm, se, ib, ia, _, bt, wr, band = r
        P(f"  {k}: {mb:+.3f} -> {ma:+.3f} (diff {dm:+.3f}, SE {se:.3f}) band [{band[0]:g}, {band[1]:g}] "
          f"{'in' if ib else 'out'}->{'in' if ia else 'out'}{' BETTER' if bt else ''}{' WORSE' if wr else ''}")
    if role == "held-out":
        P(f"  held-out better: {[k for k, r in rs if r and r[7]] or 'none'}; worse: {[k for k, r in rs if r and r[8]] or 'none'}")

verdict = []
if h_base:
    verdict.append(f"GATED HARM ON {', '.join(h_base)}")
if left:
    verdict.append(f"CALIBRATION OUT {', '.join(left)}")
P("\nOBS_2PL SCREEN: " + ("; ".join(verdict) if verdict else "NO GATED HARM; CALIBRATION HELD"))
open(os.path.join(OUT, "audit", "obs2pl-screen.txt"), "w").write("\n".join(lines) + "\n")
