"""Formal screen (SymPy) for the approaches-to-learning switch's closed form (world.atl_mult, rate()).

    python3 experiments/sel-atl-growth-floor/formal_screen.py

Writes out/formal-screen.json. The calls were written in preregistration.md before it was run.
  G1  centred: E[log exp(g Z)] = 0 for Z ~ N(0, 1); the cohort's geometric-mean rate is unchanged.
  G2  the log learning-rate gradient in z is g, and two learners' rate ratio is exp(g (z_i - z_j)).
  G3  on a saturating gain G r (1 - theta / L), a learner's first-order change in a gain from the switch is
      G r (1 - theta / L) g z (relative change g z), so the sign of the growth change follows sign(g z).
  G4  arithmetic mean of the multiplier over Z ~ N(0, 1) is exp(g^2 / 2) >= 1: the cohort's mean rate rises a little
      (0.13% at g 0.05, 2% at g 0.2); a fit should read this beside G1.
"""
import json
from pathlib import Path

import sympy as sp
from sympy.stats import E, Normal

g, z, zi, zj, G, r, th, L = sp.symbols("g z z_i z_j G r theta L", real=True)
Z = Normal("Z", 0, 1)
m = sp.exp(g * z)
g1 = sp.simplify(E(g * Z))
g2a = sp.simplify(sp.diff(sp.log(m), z) - g)
g2b = sp.simplify(m.subs(z, zi) / m.subs(z, zj) - sp.exp(g * (zi - zj)))
gain = G * r * m * (1 - th / L)
g3 = sp.simplify(sp.diff(gain, g).subs(g, 0) - G * r * (1 - th / L) * z)
g4 = sp.simplify(E(sp.exp(g * Z)) - sp.exp(g ** 2 / 2))
out = {"G1": g1 == 0, "G1_mean_log": str(g1), "G2": g2a == 0 and g2b == 0, "G3": g3 == 0, "G4": g4 == 0,
       "G4_mean_multiplier": {str(v): float(sp.exp(sp.Rational(v) ** 2 / 2)) for v in ("0.05", "0.1", "0.2")}}
path = Path(__file__).resolve().parent / "out" / "formal-screen.json"
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
