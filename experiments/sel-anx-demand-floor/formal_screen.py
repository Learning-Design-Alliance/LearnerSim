"""Formal screen (SymPy) for the anxiety x item-demand switch's closed forms (world.anx_answer_term, anx_omit_p).

    python3 experiments/sel-anx-demand-floor/formal_screen.py

Writes out/formal-screen.json. The calls it checks were written in preregistration.md before it was run.
  F1  centred: E[(c1 a + c2 (a^2 - 1)) dz] = 0 for a ~ N(0, 1), at every dz, c1, c2.
  F2  the local anxiety x demand slope is d/da of the term per unit dz, c1 + 2 c2 a; the interquartile contrast of that
      slope is D = 2 c2 (q75 - q25), so c2 = D / (2 (q75 - q25)); on the trait's N(0, 1) scale q75 - q25 = 2 z(.75).
      With the follow-up's D +0.0235 [+0.0203, +0.0266] this gives the c2 printed below.
  F3  coherent channels: with omission chance po and credit chance p on an answered item, P(credit) = (1 - po) p, and
      P(credit) + P(omitted) + P(wrong) = 1 with each in [0, 1] for p, po in [0, 1].
  F4  omission monotone: d po / da = po (1 - po) (O + DO dz), positive exactly when O + DO dz > 0.
"""
import json
from pathlib import Path

import sympy as sp
from sympy.stats import E, Normal

a_, dz, c1, c2, D = sp.symbols("a dz c1 c2 D", real=True)
A = Normal("A", 0, 1)
term = (c1 * a_ + c2 * (a_ ** 2 - 1)) * dz

f1 = sp.simplify(E(term.subs(a_, A)))
slope = sp.diff(term, a_) / dz
z75 = sp.sqrt(2) * sp.erfinv(sp.Rational(1, 2))
contrast = sp.simplify(slope.subs(a_, z75) - slope.subs(a_, -z75))
c2_sol = sp.solve(sp.Eq(contrast, D), c2)[0]
vals = {k: float(c2_sol.subs(D, v)) for k, v in (("est", 0.0235), ("lo", 0.0203), ("hi", 0.0266))}

p, po = sp.symbols("p po", real=True)
credit, wrong = (1 - po) * p, (1 - po) * (1 - p)
f3 = sp.simplify(credit + po + wrong - 1)
x, O, DO, base = sp.symbols("x O DO base", real=True)
pom = 1 / (1 + sp.exp(-(base + O * a_ + DO * a_ * dz)))
f4 = sp.simplify(sp.diff(pom, a_) - pom * (1 - pom) * (O + DO * dz))

out = {
    "F1_centred_mean": str(f1), "F1": f1 == 0,
    "F2_slope": str(sp.simplify(slope)), "F2_iqr_contrast": str(contrast), "F2_c2": str(c2_sol),
    "F2_c2_values": vals, "F2": sp.simplify(contrast - 4 * c2 * z75) == 0,
    "F3_partition_residual": str(f3), "F3": f3 == 0,
    "F4_residual": str(f4), "F4": f4 == 0,
}
path = Path(__file__).resolve().parent / "out" / "formal-screen.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
