# null check of IL1's reduced rule (blocked > interleaved in practice and IL1_d1 in band; the d30 > d1 clause
# report-only) and the same-family re-examination of IL3. Spent seeds only; nothing counted. Rule in il1_reduced_null.md.
# Run: python3 traces/il1_reduced_null.py
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import score as S  # noqa: E402
import consolidate as C  # noqa: E402
SIGN = (0.0, float("inf"))  # the staged band (STAGED_MAPPING_1 sign_only)
for tag in ("pars-no_discrimination", "base-s2"):
    print(tag)
    for s in range(5):
        st = json.loads(C.out_path(tag, s).read_text())["stats"]
        r = S.il1_rules(st)
        sign = st["IL1_prac_blocked"] > st["IL1_prac_interleaved"] and st["IL1_d1"] > SIGN[0]
        print(f"  seed {s}: full {r['full']}, reduced {r['reduced']}, reduced at the sign band {sign}, d30-d1 {r['d30_minus_d1']:+.3f};"
              f" IL3 high {st['IL3_high']:+.3f} low {st['IL3_low']:+.3f} -> IL3 {st['IL3_high'] > st['IL3_low']}")
p = 0.25  # a null world: each clause a coin flip
print("null false-carry rate of the reduced rule at the sign band (>= 3 of 5 at p .25): %.3f"
      % sum(math.comb(5, k) * p ** k * (1 - p) ** (5 - k) for k in range(3, 6)))
