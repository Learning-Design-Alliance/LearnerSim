"""Ten-seed harm scoring (rule in traces/effort_state_rig.md): flight 1's spec, candidate and f1occ on seeds 0-9."""
import dataclasses, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import score as SC, score_flight1 as F
S = list(range(10))
for cand in ("f1occ-nocarry",):  # base and null = f1occ (no base-f1 runs exist for seeds 5-9)
    spec = dataclasses.replace(F.SPEC, seeds=S, candidate=cand, base="f1occ", null="f1occ", null_label="f1occ", zero_arms={}, match_arms={}, spent_screen=True,
                               calibration=[c for c in F.SPEC.calibration if c.source == "patterns"], sc_tag=None,
                               version=f"effort-state-rig3-10seed-{cand}")
    lines, _ = SC.run(spec, standard=False, write=False)
    Path(__file__).with_name(f"rig3-10seed-{cand}.log").write_text("\n".join(lines) + "\n")
L = lambda t: [json.load(open(f"out/patterns-v7k-ee-{t}-seed{s}.json"))["stats"] for s in S]
a, b = L("f1occ"), L("f1occ-nocarry")
out = {}
for t, rs in (("f1occ", a), ("nocarry", b)):
    v = np.array([r["V8E4_PF2_value_direct"] for r in rs]); m, sd = v.mean(), v.std(ddof=1)
    out[t] = {"V8E4_PF2_mean": m, "sd": sd, "margin_sd": min(m + 0.10, 0.06 - m) / sd, "per_seed": v.round(3).tolist()}
ks = [k for k in a[0] if all(isinstance(r.get(k), (int, float)) and not isinstance(r.get(k), bool) and np.isfinite(r.get(k)) for r in a + b)]
mv = []
for k in ks:
    x, y = np.array([r[k] for r in a]), np.array([r[k] for r in b]); sd = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
    if sd > 0 and abs((y.mean() - x.mean()) / (sd * np.sqrt(2 / 10))) >= 3:
        mv.append([k, round(x.mean(), 4), round(y.mean(), 4), round((y.mean() - x.mean()) / (sd * np.sqrt(0.2)), 1)])
out["moved_z3"] = sorted(mv, key=lambda r: -abs(r[3]))
Path(__file__).with_name("rig3-10seed.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print(json.dumps(out, indent=1, default=float))
