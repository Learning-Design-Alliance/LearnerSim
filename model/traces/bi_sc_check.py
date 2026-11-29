# Self-concept rows at c_A .30, b_I .40 (spent seeds 0-4), psi 0 and the psi .05 near-null arm: every
# self-concept calibration row c1 judges (DV1, BF1, BF2, DC1 and DC4 latent on the re-stated bands, RE1, RE4, RE2, P2-SC).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score_v8g_c1 as C1
import score as S
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
rows = [r for r in C1.SPEC.calibration if r.source == "selfconcept"]
for p in ("0.0", "0.05"):
    ds = [json.load(open(os.path.join(OUT, f"explore-selfconcept-ca030-bi040-psi{p}-seed{s}.json"))) for s in range(5)]
    parts = []
    for r in rows:
        m = float(np.mean([S._get(d, r.path) for d in ds]))
        parts.append(f"{r.label} {m:+.3f}{'' if r.band[0] <= m <= r.band[1] else ' OUT'}")
    print(f"psi {p}: " + "; ".join(parts))
