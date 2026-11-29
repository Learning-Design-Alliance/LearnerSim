# v8h calibration re-fit read (traces/v8h_refit.md; rules written before the runs). Spent seeds 0-4; exploration, not
# counted. Never reads AT4_r or P8_pre_post while choosing: the harm gates exclude patterns AT4 and P8, and those two keys
# are printed only by --side-effect, after the choices are recorded in the trace.
#   python3 traces/v8h_refit.py                 # blocks V and G as far as the runs go
#   python3 traces/v8h_refit.py --side-effect <tag> [<tag> ...]   # held-out values at chosen points (a check only)
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import numpy as np

import score_v8h as V  # applies the staged overlay (bands, registry) in memory
import score as S
import targets as T

SEEDS = [0, 1, 2, 3, 4]
HELD_OUT_EXCLUDED = {"AT4", "P8"}  # deciding keys AT4_r, P8_pre_post: never in a gate here
REF = S.load_harm_reference(V.HARM_REF)
CAL = V.SPEC.calibration
PAT_ROWS = [r for r in CAL if r.source == "patterns"]
SC_ROWS = [r for r in CAL if r.source == "selfconcept"]
CENTRE = lambda b: (b[0] + b[1]) / 2
# Amendment 2: r(value, pre) gc4 fitted to the union of Garon-Carrier (.168, .271) and TIMSS-L (.098, .168);
# effort on value report-only; P2-SC dropped (DV1 replaces it); ach -> value in band only (no margin gate).
UNION_VP = (.098, .271)
REPORT_ONLY = {"V8E5_effort_on_value_given_sc", "P2-SC"}
IN_BAND_ONLY = {"V8E_ach_to_value"}
HW = lambda b: (b[1] - b[0]) / 2


def tag(ca, av=.35, cp=.30, gs=.30):
    if (ca, av, cp, gs) == (.30, .35, .30, .30):
        return "v8h"
    return f"v8hrf-ca{ca:.2f}-av{av:.2f}-cp{cp:.2f}-gs{gs:.2f}"


def have(t, kind="patterns"):
    pat = (f"{HERE}/out/patterns-v7k-ee-{t}-seed{{}}.json" if kind == "patterns"
           else f"{HERE}/out/explore-selfconcept-{t}-seed{{}}.json")
    return all(os.path.exists(pat.format(s)) for s in SEEDS)


_cache = {}


def arm(t):
    if t not in _cache:
        _cache[t] = S.load(t, SEEDS)
    return _cache[t]


def sc_files(t):
    return [json.load(open(f"{HERE}/out/explore-selfconcept-{t}-seed{s}.json")) for s in SEEDS]


def rows(t, with_sc=False):
    """label -> (mean, sd, band, margin_ok) for every calibration row this arm has files for."""
    a = arm(t)
    out = {}
    for r in PAT_ROWS:
        out[r.label] = [a[s][0][r.path] for s in SEEDS], (UNION_VP if r.label == "V8E_r_value_pre" else tuple(r.band))
    if with_sc and have(t, "sc"):
        sc = sc_files(t)
        for r in SC_ROWS:
            out[r.label] = [S._get(d, r.path) for d in sc], tuple(r.band)
    res = {}
    for k, (v, b) in out.items():
        edge = S.edge_rows([(k, v, b)])
        res[k] = (float(np.mean(v)), float(np.std(v, ddof=1)), b, not edge,
                  edge[0]["margin_sd"] if edge else None)
    return res


def pids():
    base = arm("base-v8h")
    return [p for p in sorted(base[0][1]) if S.live(p) and p not in HELD_OUT_EXCLUDED]


def harmed(t, against):
    if t == against:
        return []
    return S.harmed_of(S.judge(arm(against), arm(t), pids(), SEEDS, mode="gated", ref=REF))


def margin_txt(m, sd, b):
    d = min(m - b[0], b[1] - m)
    return f"{d / sd:+.2f} SD" if sd > 0 else "n/a"


def d_a(r):  # amendment 2: r(value, pre) alone, on the union band
    k = "V8E_r_value_pre"
    return abs(r[k][0] - CENTRE(r[k][2])) / HW(r[k][2])


def block_v():
    print("## Block V, step 1 (c_A at a_V .35, c_P .30)")
    pts = {}
    for ca in [round(x * .05, 2) for x in range(0, 11)]:
        t = tag(ca)
        if have(t):
            r = rows(t)
            pts[ca] = r
            f = lambda k: f"{r[k][0]:.3f} (SD {r[k][1]:.3f}; {margin_txt(r[k][0], r[k][1], r[k][2])})"
            print(f"c_A {ca:.2f} [{t}]: ach_to_value {f('V8E_ach_to_value')}; r(value, pre) gc4 {f('V8E_r_value_pre')};"
                  f" D_A {d_a(r):.3f}; effort_on_value {f('V8E5_effort_on_value_given_sc')};"
                  f" r_P_value_within_a70 {f('V8E_r_P_value_within_a70')}; r(effort, pre) {f('V8E_r_effort_pre')}")
    cas = sorted(pts)
    for k in ("V8E_ach_to_value", "V8E_r_value_pre"):
        seq = [pts[c][k][0] for c in cas]
        mono = all(x <= y for x, y in zip(seq, seq[1:])) or all(x >= y for x, y in zip(seq, seq[1:]))
        print(f"  {k} over c_A {cas}: {'monotone' if mono else 'NOT monotone (run the grid between)'}")
    best = min(cas, key=lambda c: (round(d_a(pts[c]), 9), -c))
    i = cas.index(best)
    bracketed = (0 < i < len(cas) - 1) or best in (0.0, .50)
    print(f"  step 1 choice so far: c_A {best:.2f} (D_A {d_a(pts[best]):.3f}); "
          + ("bracketed" if bracketed else "NOT bracketed: step on") + ("; GRID END: stop" if best in (0.0, .50) else ""))
    return best, bracketed, pts


def block_v_step2(ca):
    print(f"\n## Block V, step 2 (at c_A {ca:.2f})")
    av_pts, cp_pts = {}, {}
    for av in [round(.15 + x * .05, 2) for x in range(10)]:
        t = tag(ca, av=av)
        if have(t):
            av_pts[av] = rows(t)
    for cp in [round(x * .05, 2) for x in range(11)]:
        t = tag(ca, cp=cp)
        if have(t):
            cp_pts[cp] = rows(t)
    for av, r in sorted(av_pts.items()):
        e, ep = r["V8E5_effort_on_value_given_sc"], r["V8E_r_effort_pre"]
        print(f"a_V {av:.2f}: effort_on_value {e[0]:.3f} (SD {e[1]:.3f}; {margin_txt(*e[:3])}); r(effort, pre) {ep[0]:.3f}"
              f" (SD {ep[1]:.3f}; {margin_txt(*ep[:3])}; condition {'ok' if ep[3] else 'FAILS'})")
    for cp, r in sorted(cp_pts.items()):
        p = r["V8E_r_P_value_within_a70"]
        print(f"c_P {cp:.2f}: r_P_value_within_a70 {p[0]:.3f} (SD {p[1]:.3f}; {margin_txt(*p[:3])})")
    av = .35  # amendment 2: a_V is not re-fitted (its only fit row, effort on value, is report-only)
    cp = min(cp_pts, key=lambda c: (abs(cp_pts[c]["V8E_r_P_value_within_a70"][0] - .235), abs(c - .30))) if cp_pts else None
    print(f"  step 2 choice over evaluated points: a_V {av}, c_P {cp}"
          + ("; a_V GRID END: stop" if av in (.15, .60) else "") + ("; c_P GRID END: stop" if cp in (0.0, .50) else ""))
    return av, cp


def qualify(t, label):
    print(f"\n## Qualification of {label} [{t}]")
    r = rows(t, with_sc=True)
    fails = [k for k, v in r.items() if k not in REPORT_ONLY and (
        not (v[2][0] <= v[0] <= v[2][1]) if k in IN_BAND_ONLY else not v[3])]
    for k, (m, sd, b, ok, msd) in r.items():
        tagk = " (report-only)" if k in REPORT_ONLY else " (in band only)" if k in IN_BAND_ONLY else ""
        print(f"  {k}{tagk} {m:+.3f} in ({b[0]:g}, {b[1]:g}), SD {sd:.3f}, {margin_txt(m, sd, b)}{'' if ok else '  <- margin'}")
    hb, hv = harmed(t, "base-v8h"), harmed(t, "v8h")
    print(f"  harmed (gated, AT4 and P8 excluded) vs base-v8h: {hb or 'none'}; vs v8h: {hv or 'none'}")
    sc_ok = have(t, "sc")
    q = sc_ok and not fails and not hb and not hv
    print(f"  self-concept files: {'yes' if sc_ok else 'MISSING'}; margin failures (P2-SC aside): {fails or 'none'};"
          f" QUALIFIES: {q}")
    return q


G_ROWS = ["G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "S1_harvesters"]


def block_g(ca=.30, av=.35, cp=.30, leave_only=False):
    print(f"\n## Block G: GOAL_SCALE (value point c_A {ca:.2f}, a_V {av:.2f}, c_P {cp:.2f}"
          + ("; amendment 1 (b): no in-band row may leave its band" if leave_only else "") + ")")
    B = T.bands()
    res = {}
    for gs in (.15, .30, .50, .80):
        t = tag(ca, av, cp, gs)
        if not have(t):
            print(f"GOAL_SCALE {gs:.2f}: runs missing")
            continue
        a = arm(t)
        m = {k: float(np.mean([a[s][0][k] for s in SEEDS])) for k in G_ROWS}
        dist = sum(abs(m[k] - CENTRE(B[k])) / HW(B[k]) for k in G_ROWS)
        r = rows(t)
        cal_out = [k for k, v in r.items() if not (v[2][0] <= v[0] <= v[2][1])]
        if leave_only:  # amendment 1 (b): only rows in band at .30 count
            r30 = rows(tag(ca, av, cp, .30))
            cal_out = [k for k in cal_out if r30[k][2][0] <= r30[k][0] <= r30[k][2][1]]
        edge = [k for k, v in r.items() if not v[3]]
        hb = harmed(t, "base-v8h")
        hv = harmed(t, tag(ca, av, cp, .30))
        res[gs] = (dist, not cal_out and not hb and not hv)
        print(f"GOAL_SCALE {gs:.2f} [{t}]: distance {dist:.2f}; " + "; ".join(f"{k} {m[k]:+.3f}" for k in G_ROWS)
              + f"; calibration out {cal_out or 'none'}; within 1 SD of an edge {edge or 'none'};"
              f" harmed vs base-v8h {hb or 'none'}, vs GOAL_SCALE .30 {hv or 'none'}")
    ok = {g: d for g, (d, q) in res.items() if q}
    pick = min(ok, key=lambda g: ok[g]) if ok else None
    print("  CHOICE:", "none qualifies" if pick is None else f"{pick:.2f}",
          "(grid top: extend before taking it; stop)" if pick == .80 else "",
          "(one step from zero: run a 0 arm before taking it; stop)" if pick == .15 else "")
    return pick


def side_effect(tags):
    print("Side-effect check only (held-out; chose nothing):")
    for t in tags:
        a = arm(t)
        for k in ("AT4_r", "P8_pre_post"):
            v = [a[s][0][k] for s in SEEDS]
            print(f"  {t}: {k} {np.mean(v):.3f} (SD {np.std(v, ddof=1):.3f})")


if __name__ == "__main__":
    if "--side-effect" in sys.argv:
        side_effect(sys.argv[sys.argv.index("--side-effect") + 1:])
        sys.exit(0)
    best, bracketed, _ = block_v()
    av = cp = None
    qualified = None
    if bracketed and best not in (0.0, .50):
        av, cp = block_v_step2(best)
        if av is not None and cp is not None:
            t = tag(best, av, cp)
            if have(t):
                if qualify(t, f"c_A {best:.2f}, a_V {av:.2f}, c_P {cp:.2f}"):
                    qualified = (best, av, cp)
            else:
                print(f"  combined point {t}: runs missing")
    print("\n# Block G at the v8h point" + (" (first look, decides nothing: amendment 1 (a))" if qualified else ""))
    block_g(leave_only=not qualified)
    if qualified:
        print("\n# Block G at block V's point (decides: amendment 1 (a))")
        block_g(*qualified)
