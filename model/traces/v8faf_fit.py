# V8F_AF fit read (traces/v8faf_fit.md; rules written before the runs). Spent seeds 0-4; exploration, not counted.
# Runs: a working note not in this repository v8faf <round>. Patterns rows from out/patterns-v7k-ee-c2-gb625-<tag>-seed<s>.json,
# trace rows from out/v8faf/<tag>-seed<s>.json. Harm: the gated rule against the base arm and the reference c2 run, as
# traces/v8fh_refit.py. Prints the base-arm reproduction check, each step's choice, the table and the age-shift check.
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np  # noqa: E402
import score as S  # noqa: E402
import targets as T  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "out")
SEEDS = [0, 1, 2, 3, 4]
MODES = {"P": "afP", "R1": "afR1", "R3": "afR3"}
CENTRE, BETA_AIM, EY4 = .21, .72, T.V8F_CALIB["V8F_EY4_within_r"]
REF = S.load_harm_reference(S.HARM_REFERENCE)
se = lambda v: float(np.std(v, ddof=1) / np.sqrt(len(v)))


def have(tag):
    return all(os.path.exists(os.path.join(OUT, f"patterns-v7k-ee-c2-gb625-{tag}-seed{s}.json"))
               and os.path.exists(os.path.join(OUT, "v8faf", f"{tag}-seed{s}.json")) for s in SEEDS)


def pat(tag):
    return S.load(tag if tag == "c2-gh2-gb-6.25" or tag.startswith("r7") else f"c2-gb625-{tag}", SEEDS)


def trace(tag):
    return [json.load(open(os.path.join(OUT, "v8faf", f"{tag}-seed{s}.json"))) for s in SEEDS]


def col(tag, k):
    if k in TR_KEYS:
        return [d[k] for d in trace(tag)]
    a = pat(tag)
    return [a[s][0][k] for s in SEEDS]


TR_KEYS = {"age_slope_latent", "age_slope_scored", "age_slope_sc", "scored_r_180", "scored_r_340", "latent_r_180",
           "latent_r_340", "sc_r_180", "sc_r_340", "q_end", "lag2_ratio", "v2a_85_255", "v2a_180_end"}
tags = sorted({re.sub(r"-seed\d+\.json$", "", f) for f in os.listdir(os.path.join(OUT, "v8faf")) if f.endswith(".json")})
tags = [t for t in tags if have(t)]

# 0. the trace's base run reproduces the stored base arm (hooks and V8F_AF=0 change nothing)
if "af0-base" in tags:
    a, b = pat("af0-base"), pat("c2-gh2-gb-6.25")
    n = bad = 0
    for s in SEEDS:
        for k, v in b[s][0].items():
            if k in a[s][0] and isinstance(v, (int, float)) and not isinstance(v, bool):
                n += 1
                bad += not (a[s][0][k] == v or (v != v and a[s][0][k] != a[s][0][k]))
    print(f"base reproduction: {n} numeric statistics over 5 seeds, {bad} differ")


def step1(mode):
    pre = MODES[mode]
    pts = {}
    for t in tags:
        m = re.fullmatch(pre + r"-ca(\d\.\d+)", t)
        if m:
            pts[float(m.group(1))] = (float(np.mean(col(t, "V8E_r_value_pre"))), t)
    if not pts:
        return None, pts
    xs = sorted(pts)
    ys = [pts[x][0] for x in xs]
    mono = all(y1 < y2 for y1, y2 in zip(ys, ys[1:]))
    br = [(x1, x2) for x1, x2 in zip(xs, xs[1:]) if pts[x1][0] <= CENTRE <= pts[x2][0] and round(x2 - x1, 3) == .025]
    pick = None
    grid = [round(.1 + .025 * i, 3) for i in range(7 if mode == "P" else 13)]
    if mono and br:
        x1, x2 = br[0]
        d1, d2 = abs(pts[x1][0] - CENTRE), abs(pts[x2][0] - CENTRE)
        pick = x1 if d1 <= d2 else x2
    elif all(any(abs(g - x) < 1e-9 for x in xs) for g in grid):  # full grid run: the full-grid rule
        pick = min(xs, key=lambda x: (abs(pts[x][0] - CENTRE), x))
        if pick in (grid[0], grid[-1]):
            print(f"{mode}: full-grid choice {pick} is a grid end (the grid would need extending)")
    return pick, {x: (round(pts[x][0], 4), mono, bool(br)) for x in xs}


def step2(mode, ca, t1):
    pre = MODES[mode]
    pts = {.20: t1}
    for t in tags:
        m = re.fullmatch(pre + rf"-ca{ca:.3f}-cs(\d\.\d+)", t)
        if m:
            pts[float(m.group(1))] = t
    res = {}
    for c, t in sorted(pts.items()):
        rb, ey = float(np.mean(col(t, "V8E_r_value_beta"))), float(np.mean(col(t, "V8F_EY4_within_r")))
        res[c] = (rb, ey, EY4[0] <= ey <= EY4[1], t)
    ok = {c: r for c, r in res.items() if r[2]}
    xs = sorted(res)
    bracketed = any(res[a][0] <= BETA_AIM <= res[b][0] for a, b in zip(xs, xs[1:])) or max(xs) >= .35
    pick = min(ok, key=lambda c: (abs(ok[c][0] - BETA_AIM), c)) if ok else .20
    return pick, res, bracketed


base = pat("c2-gh2-gb-6.25")
ref = S.load("r7psi0-ca0.30-bi0.40", SEEDS)
pids = [p for p in sorted(ref[0][1]) if S.live(p)]
ROWS = ["V8E_r_value_pre", "V8E_ach_to_value", "V8E_r_value_beta", "V8E_stab_value", "V8E6_VS6_within_ar",
        "V8F_EY4_within_r", "v2a_85_255", "v2a_180_end", "age_slope_latent", "age_slope_scored", "age_slope_sc",
        "q_end", "lag2_ratio", "G2_share"]
final = {"base": "af0-base"}
for mode in MODES:
    ca, pts = step1(mode)
    print(f"{mode} step 1 (V8E_r_value_pre nearest .21): points {pts} -> {ca}")
    if ca is None:
        continue
    t1 = f"{MODES[mode]}-ca{ca:.3f}"
    cs, res, br = step2(mode, ca, t1)
    print(f"{mode} step 2 (r_value_beta nearest .72, EY4 in band): "
          + "; ".join(f"c_S {c}: beta {r[0]:.3f} EY4 {r[1]:.3f}{'' if r[2] else ' (EY4 out)'}" for c, r in res.items())
          + f" -> c_S {cs}" + ("" if br else " (search not finished: .72 not bracketed)"))
    final[mode] = res[cs][3]

print()
summ = {}
for name, tag in final.items():
    if not have(tag):
        print(name, tag, "not run yet")
        continue
    a = pat(tag)
    m = {}
    for k in ROWS + list(T.V8F_CALIB):
        v = col(tag, k)
        m[k] = (float(np.mean(v)), se(v), v)
    m["G2"] = sum(a[s][1]["G2"] for s in SEEDS)
    cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= m[k][0] <= b[1]]
    edge = [k for k, b in T.V8F_CALIB.items() if k not in cal_out and min(m[k][0] - b[0], b[1] - m[k][0]) < m[k][1]]
    hb = [] if name == "base" else S.harmed_of(S.judge(base, a, pids, SEEDS, mode="gated", ref=REF))
    hr = S.harmed_of(S.judge(ref, a, pids, SEEDS, mode="gated", ref=REF))
    summ[name] = (tag, m, cal_out, edge, hb, hr)
bm = summ.get("base", (None, {}))[1]
for name, (tag, m, cal_out, edge, hb, hr) in summ.items():
    guard = [k for k in ("v2a_85_255", "v2a_180_end") if bm and abs(m[k][0] - bm[k][0]) > .02]
    ok = name != "base" and not cal_out and not hb and not hr and not guard
    f = lambda k: f"{m[k][0]:.3f} ({m[k][1]:.3f})"
    print(f"{name} [{tag}]: " + "; ".join(f"{k} {f(k)}" for k in ROWS) + f"; G2 {m['G2']}/5; calibration out "
          f"{cal_out or 'none'}; within 1 SE of an edge {edge or 'none'}; harmed vs base {hb or 'none'}; harmed vs ref c2 "
          f"{hr or 'none'}; guard (v2a within .02 of base) {'fails on ' + str(guard) if guard else 'holds'}"
          + ("" if name == "base" else f"; qualifies {ok}"))

print("\npaired seed differences on the test rows (mean (SE)):")
for a_, b_ in (("P", "R1"), ("P", "R3"), ("P", "base"), ("R1", "base"), ("R3", "base")):
    if a_ in summ and b_ in summ:
        out = []
        for k in ("V8E_stab_value", "V8E6_VS6_within_ar", "age_slope_latent", "age_slope_sc", "lag2_ratio",
                  "v2a_85_255", "v2a_180_end", "G2_share"):
            d = np.array(summ[a_][1][k][2]) - np.array(summ[b_][1][k][2])
            out.append(f"{k} {d.mean():+.3f} ({se(d):.3f})")
        print(f"  {a_} - {b_}: " + "; ".join(out))

print("\nimplementation check (age + 2 years against the same constants; paired, day-180 rows):")
for t2 in [t for t in tags if t.endswith("-age2")]:
    tag, name = t2[:-5], t2.split("-")[0]
    if have(tag):
        for k in ("scored_r_180", "latent_r_180", "sc_r_180"):
            d = np.array(col(t2, k)) - np.array(col(tag, k))
            print(f"  {name} {k}: {d.mean():+.4f} ({se(d):.4f})")

# ---- round 2: kappa by total latent age slope nearest .020, c_A95 nearest .21 at each kappa, c_S .35 ----
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v8faf_a2v as A2V  # noqa: E402

print("\nROUND 2")
per_k = {}
for k in ("0.00", "0.02", "0.04", "0.06"):
    pts = {}
    for t in tags:
        m = re.fullmatch(rf"afPk{k}-ca(\d\.\d+)", t)
        if m:
            pts[float(m.group(1))] = (float(np.mean(col(t, "V8E_r_value_pre"))), t)
    if not pts:
        continue
    xs = sorted(pts)
    mono = all(pts[a][0] < pts[b][0] for a, b in zip(xs, xs[1:]))
    br = [(a, b) for a, b in zip(xs, xs[1:]) if pts[a][0] <= CENTRE <= pts[b][0] and round(b - a, 3) == .025]
    pick = (min(br[0], key=lambda x: (abs(pts[x][0] - CENTRE), x)) if br and mono
            else min(xs, key=lambda x: (abs(pts[x][0] - CENTRE), x)))
    t = pts[pick][1]
    sl = float(np.mean(col(t, "age_slope_latent")))
    per_k[k] = (t, sl, bool(br and mono))
    print(f"kappa {k}: r_value_pre " + ", ".join(f"{x:.3f} {pts[x][0]:.3f}" for x in xs)
          + f" -> c_A95 {pick:.3f}{'' if br and mono else ' (not bracketed: step once more)'}; latent age slope {sl:.3f}")
if per_k:
    kk = min(per_k, key=lambda k: (abs(per_k[k][1] - .020), k))
    tP = per_k[kk][0]
    print(f"CHOICE: kappa {kk}, {tP}")
    arms = {"base": "af0-base", "P2": tP, "R3": "afR3-ca0.175-cs0.35"}
    rows = ROWS + list(T.V8F_CALIB)
    res = {}
    for name, tag in arms.items():
        a = pat(tag)
        m = {k: col(tag, k) for k in rows}
        cur, lat = A2V.read(tag)
        m["a2v_adopted"] = lat
        mm = {k: float(np.mean(v)) for k, v in m.items()}
        cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= mm[k] <= b[1]]
        edge = [k for k, b in T.V8F_CALIB.items() if k not in cal_out and min(mm[k] - b[0], b[1] - mm[k]) < se(m[k])]
        hb = [] if name == "base" else S.harmed_of(S.judge(base, a, pids, SEEDS, mode="gated", ref=REF))
        hr = S.harmed_of(S.judge(ref, a, pids, SEEDS, mode="gated", ref=REF))
        g2 = sum(a[s][1]["G2"] for s in SEEDS)
        res[name] = m
        bmm = {k: float(np.mean(v)) for k, v in res["base"].items()}
        guard = [k for k in ("v2a_85_255", "v2a_180_end") if abs(mm[k] - bmm[k]) > .02]
        ok = name != "base" and not cal_out and not hb and not hr and not guard
        print(f"{name} [{tag}]: " + "; ".join(f"{k} {mm[k]:.3f} ({se(m[k]):.3f})" for k in ROWS + ["a2v_adopted",
              "V8E5_effort_on_value_given_sc", "V8E_r_effort_pre"])
              + f"; G2 {g2}/5; calibration out {cal_out or 'none'}; edge {edge or 'none'}; harmed vs base {hb or 'none'};"
              f" vs ref {hr or 'none'}; guard {'fails ' + str(guard) if guard else 'holds'}"
              + ("" if name == "base" else f"; qualifies {ok}"))
    for a_, b_ in (("P2", "R3"), ("P2", "base")):
        print(f"  {a_} - {b_}: " + "; ".join(
            f"{k} {np.mean(np.array(res[a_][k]) - res[b_][k]):+.3f} ({se(np.array(res[a_][k]) - res[b_][k]):.3f})"
            for k in ("V8E_stab_value", "V8E6_VS6_within_ar", "V8F_EY4_within_r", "v2a_85_255", "v2a_180_end",
                      "age_slope_latent", "V8E_ach_to_value", "a2v_adopted")))
