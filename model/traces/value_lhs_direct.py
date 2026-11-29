# Amendment 3 of traces/value_lhs_pilot.md: direct comparison of the pilot's runs, no emulator.
#   python3 traces/value_lhs_direct.py              # eligible points and the pick
#   python3 traces/value_lhs_direct.py --confirm    # rig 3 read of vlhsc-pick (spent 0-4)
import json, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "traces"))
import numpy as np
import value_lhs_pilot as P
import score as S

ROWS = ["V8E_r_value_beta", "V8E_stab_value", "V8E_C2_class_support", "V8E_r_P_value_within_a70", "V8F_EY4_within_r",
        "V8E_r_value_pre", "V8E_r_effort_pre", "V8E4_PF2_value_direct", "DV1_r_maths_verbal", "DC4_near_minus_far",
        "RE1", "RE4_coef", "RE4_r", "RE2"]
CUR = np.array([.30, .35, .30, .30])
OUT = f"{HERE}/out/value-lhs-direct.json"


def pick():
    spec = P.rows_spec()
    sd = {k: json.load(open(P.OUT))["gate"][k]["seed_sd"] for k in ROWS}
    pts = P.design()
    res = []
    for p, x in pts.items():
        v = P.values(f"vlhs-{p}", [0, 1], spec)
        if not v["V8E_r_value_pre"]:
            continue
        m = {k: float(np.mean(v[k])) for k in spec if v[k]}
        vp, vs = m["V8E_r_value_pre"], m["V8E6_VS6_within_ar"]
        elig = P.UNION_VP[0] <= vp <= P.UNION_VP[1] and .17 <= vs <= .76
        mar = {k: min(m[k] - spec[k][2][0], spec[k][2][1] - m[k]) / sd[k] for k in ROWS}
        res.append({"point": p, "x": x.tolist(), "eligible": elig, "r_value_pre": vp, "VS6": vs,
                    "min_margin": min(mar.values()), "binding": min(mar, key=mar.get),
                    "dist": float(np.linalg.norm(P.unit(x) - P.unit(CUR))), "margins": mar})
    el = sorted([r for r in res if r["eligible"]], key=lambda r: (-round(r["min_margin"], 3), r["dist"]))
    print(f"{len(res)} points, {len(el)} eligible (r(value,pre) in union band and VS6 in band)")
    for r in sorted(res, key=lambda r: -r["min_margin"])[:12]:
        print(f"  {r['point']} x={r['x']} eligible={r['eligible']} r_vp {r['r_value_pre']:.3f} VS6 {r['VS6']:.3f} "
              f"min margin {r['min_margin']:+.2f} ({r['binding']})")
    choice = el[0] if el else None
    print("PICK:", choice and (choice["point"], choice["x"], round(choice["min_margin"], 3)))
    json.dump({"points": res, "pick": choice}, open(OUT, "w"), indent=1)


def confirm():
    spec = P.rows_spec()
    d = json.load(open(OUT))
    v = P.values("vlhsc-pick", range(5), spec)
    gated = [(k, v[k], spec[k][2]) for k in ROWS]
    assert all(len(x) == 5 for _, x, _ in gated), {k: len(x) for k, x, _ in gated}
    edge = S.edge_rows(gated)
    lines = []
    for k in spec:
        if spec[k][2] is None or not v[k]:
            continue
        a = np.array(v[k]); m, s = a.mean(), a.std(ddof=1); lo, hi = spec[k][2]
        lines.append(f"  {k}{'' if k in ROWS else ' (not gated)'}: {m:+.3f} in ({lo:g}, {hi:g}), SD {s:.3f}, "
                     f"{min(m - lo, hi - m) / s:+.2f} SD")
    print("\n".join(lines))
    ok = not edge
    print("margin failures (gated):", [e["label"] for e in edge] or "none", "| PASS:", ok)
    d["confirm"] = {"pass": ok, "failures": edge, "lines": lines}
    json.dump(d, open(OUT, "w"), indent=1)


confirm() if "--confirm" in sys.argv else pick()
