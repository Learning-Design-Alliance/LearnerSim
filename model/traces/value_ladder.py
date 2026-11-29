# Value-stack ladder (diagnosis; spent seeds 0-4; exploration): where G2_partial and r(value, pre) move as the
# value modules are added one at a time on the base (same harness): base, +V8E2, +V8E4, +VALUE_UNITS, +V8E5
# (screen-v8e5), +V8F (screen-v8f, r5 constants) and the c2 candidate.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
seeds = [0, 1, 2, 3, 4]
arms = [("base", "base-s2i"), ("+V8E2", "ladder-e2"), ("+V8E4", "ladder-e24"), ("+VALUE_UNITS", "ladder-e24u"),
        ("+V8E5", "screen-v8e5"), ("+V8F (r5)", "screen-v8f"), ("c2 candidate", "r7psi0-ca0.30-bi0.40")]
KEYS = ["G2_partial", "G2_share", "V8E_r_value_pre", "V8E_ach_to_value", "V8E_r_value_beta"]
print("arm".ljust(16) + "".join(k[:18].rjust(20) for k in KEYS) + "   G2 pass")
for name, tag in arms:
    try:
        a = S.load(tag, seeds)
    except Exception as e:
        print(name.ljust(16), "missing", str(e)[:50]); continue
    row = "".join(f"{np.mean([a[s][0].get(k, np.nan) for s in seeds]):+.3f}".rjust(20) for k in KEYS)
    print(name.ljust(16) + row + f"   {sum(a[s][1]['G2'] for s in seeds)}/5")
