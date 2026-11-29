# IL3's inert-similarity null world (item il3-null; rule and result in traces/il3_inert_null.md). Spent seeds 0-4 only;
# nothing counted, no constant fitted. world.py and patterns.py are not edited: build() is wrapped and one grouping
# line of il_interleaving is replaced in its source (checked to occur exactly once).
#   IL3_NULL=off    OVERRIDE=<base-f1 harness flags> TAG=il3-driver-off  python3 traces/il3_inert_null.py --seed 0
#   IL3_NULL=inert  OVERRIDE=<base-f1 harness flags> TAG=il3-inert-null  python3 traces/il3_inert_null.py --seed S
#   python3 traces/il3_inert_null.py --report       # the pre-stated verdict
import inspect
import json
import math
import os
import sys
import textwrap
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
OUT = HERE / "out"
IL_KEYS = ["IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved", "IL3_high", "IL3_low"]


def install(mode):
    import numpy as np
    import patterns as P
    W = P.W
    orig_build = W.build

    def build(seed=0):
        w = orig_build(seed)
        w.sim_true = w.sim.copy()
        if mode == "inert":
            k = np.arange(len(w.sim))
            free = (k % W.PER_DOMAIN) != (W.PER_DOMAIN - 1)  # domain-end pairs are structural zeros
            w.sim = np.where(free, w.sim[free].mean(), 0.0)
        return w
    W.build = build
    src = textwrap.dedent(inspect.getsource(P.il_interleaving))
    old = "nb = ([w.sim[k - 1]] if q > 0 else []) + ([w.sim[k]] if q < 3 else [])"
    assert src.count(old) == 1, "grouping line not found exactly once"
    src = src.replace(old, old.replace("w.sim[", "w.sim_true["))
    exec(compile(src, P.__file__, "exec"), P.__dict__)
    return P


def report():
    def D(tag, s):
        st = json.loads((OUT / f"patterns-v7k-ee-{tag}-seed{s}.json").read_text())["stats"]
        return st["IL3_high"], st["IL3_low"]
    seeds = range(5)
    ref = json.loads((OUT / "patterns-v7k-ee-base-f1-seed0.json").read_text())["stats"]
    chk = json.loads((OUT / "patterns-v7k-ee-il3-driver-off-seed0.json").read_text())["stats"]
    same = all(ref[k] == chk[k] for k in IL_KEYS)
    allsame = sum(1 for k in ref if k in chk and json.dumps(ref[k]) == json.dumps(chk[k]))
    print(f"driver check (off, seed 0): IL keys identical {same}; {allsame} of {len(ref)} statistics identical")
    base = [D("base-f1", s) for s in seeds]
    null = [D("il3-inert-null", s) for s in seeds]
    db = [h - l for h, l in base]
    dn = [h - l for h, l in null]
    mean = lambda x: sum(x) / len(x)
    sd = lambda x: math.sqrt(sum((v - mean(x)) ** 2 for v in x) / (len(x) - 1))
    for s in seeds:
        print(f"  seed {s}: base high {base[s][0]:+.3f} low {base[s][1]:+.3f} D {db[s]:+.3f} | "
              f"null high {null[s][0]:+.3f} low {null[s][1]:+.3f} D {dn[s]:+.3f}")
    a = all(math.isfinite(h) and math.isfinite(l) for h, l in null)
    b = a and abs(mean(dn)) <= 2 * sd(dn) / math.sqrt(5)
    d = [x - y for x, y in zip(db, dn)]
    t = mean(d) / (sd(d) / math.sqrt(5)) if a else float("nan")
    c = a and mean(d) > 0 and t >= 2.132
    print(f"(a) exists {a}; (b) centred {b}: mean D_null {mean(dn):+.3f}, 2 SE {2 * sd(dn) / math.sqrt(5):.3f}; "
          f"(c) separates {c}: mean d {mean(d):+.3f}, sd {sd(d):.3f}, t {t:.2f} (>= 2.132)")
    k = sum(x > 0 for x in dn)
    print(f"null passes of the current rule (D > 0): {k}/5; exchangeable-null false-carry at >= 3 of 5 (p .5): .500")
    print(f"base mean D {mean(db):+.3f} sd {sd(db):.3f}; null mean D {mean(dn):+.3f} sd {sd(dn):.3f}; "
          f"null mean + 1.645 sd = {mean(dn) + 1.645 * sd(dn):+.3f}")
    if not same:
        print("VERDICT: DRIVER CHECK FAILED: no verdict")
    elif not a:
        print("VERDICT: NO NULL IN THIS FORM: IL3 is reported as a fit band only.")
    elif not b:
        print("VERDICT: NULL NOT INERT: the grouping carries an effect without similarity acting; harness fix before any credit.")
    elif not c:
        print("VERDICT: IL3 DOES NOT SEPARATE FROM AN INERT-SIMILARITY WORLD on 5 seeds: IL3 is reported as a fit band only.")
    else:
        print("VERDICT: IL3 NULL CHECK PASSES: IL3's statistic exists in an inert-similarity null, the null centres at "
              "zero, and the base separates from it on spent seeds 0-4.")


if __name__ == "__main__":
    if "--report" in sys.argv:
        report()
    else:
        mode = os.environ["IL3_NULL"]
        assert mode in ("off", "inert")
        seed = int(sys.argv[sys.argv.index("--seed") + 1])
        assert seed in range(5), "spent seeds 0-4 only"
        install(mode).main()
