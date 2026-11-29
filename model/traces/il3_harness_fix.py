# IL3 harness fix (item il3-null; rule, prior and result in traces/il3_harness_fix.md). Spent seeds 0-4 only;
# nothing counted, no constant fitted, IL3 uncredited. world.py and patterns.py are not edited: build() is wrapped as in
# traces/il3_inert_null.py (same inert null), and il_interleaving's source has two lines replaced (each checked to occur
# exactly once): the grouping reads sim_true, and the per-component day-1/day-30 scores are dumped. The run stops right
# after il_interleaving on day 300; patterns that run before it on their own branches are stubbed (the driver check
# shows the main stream is untouched).
#   IL3_NULL=off|inert OVERRIDE=<base-f1 flags> TAG=il3fix-off|il3fix-inert python3 traces/il3_harness_fix.py --seed S
#   python3 traces/il3_harness_fix.py --report     # driver check, diagnosis, fixed split, null check, false-pass rate
import inspect
import json
import math
import os
import sys
import textwrap
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
OUT = HERE / "out"
STORE = HERE / "traces" / "il3_harness_fix"
IL_KEYS = ["IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved", "IL3_high", "IL3_low"]
STUBS = ["kp_term_end", "parallel_rel", "occ_retest", "p3_far_transfer", "kp_before", "w1_belonging_intervention",
         "at5_mindset", "p4_assistance", "z1_ai_arms", "z1_gptbase", "z1_src", "n2_board", "ld_practice",
         "le_transfer", "tf_tg"]
DUMP = {}


class Stop(Exception):
    pass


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
    old2 = "out[f\"IL1_d{lag}\"] = float((s[a].mean() - s[~a].mean()) / s.std(ddof=1))"
    assert src.count(old2) == 1, "IL1 line not found exactly once"
    src = src.replace(old2, old2 + "; _IL3_DUMP[lag] = {int(k): v.tolist() for k, v in per_comp.items()}; "
                      "_IL3_DUMP['a'] = a.tolist(); _IL3_DUMP['sim_true'] = w.sim_true.tolist()")
    P._IL3_DUMP = DUMP
    exec(compile(src, P.__file__, "exec"), P.__dict__)
    real = P.il_interleaving

    def il(w):
        out = real(w)
        DUMP["stats"] = out
        raise Stop
    P.il_interleaving = il
    for name in STUBS:
        setattr(P, name, (lambda *a, **k: {}))
    return P


def run(mode, seed):
    t0 = time.time()
    P = install(mode)
    sys.argv = [sys.argv[0], "--seed", str(seed)]
    try:
        P.main()
        raise SystemExit("il_interleaving was never reached")
    except Stop:
        pass
    tag = os.environ["TAG"]
    rec = {"version": f"il3fix-{mode}", "seed": seed, "seconds": round(time.time() - t0), "mode": mode,
           "stats": {k: DUMP["stats"][k] for k in IL_KEYS}, "a": DUMP["a"], "sim_true": DUMP["sim_true"],
           "per_comp_d1": DUMP[1], "per_comp_d30": DUMP[30]}
    (OUT / f"patterns-v7k-ee-{tag}-seed{seed}.json").write_text(json.dumps(rec))


# ---------------------------------------------------------------- analysis (local, from the stored dumps)

def load(mode, s):
    import numpy as np
    r = json.loads((STORE / f"il3fix-{mode}-seed{s}.json").read_text())
    a = np.array(r["a"], bool)
    pc = r["per_comp_d1"]
    keys = sorted(int(k) for k in pc)
    Y = np.column_stack([np.array(pc[str(k)], float) for k in keys])  # learners x 8, columns in component order
    return r, a, Y, keys, np.array(r["sim_true"], float)


def comp_sims(sim, keys, PER=8):
    """The original grouping's neighbour similarity per component (q = position within the domain's first four)."""
    out = []
    for k in keys:
        q = k % PER
        nb = ([sim[k - 1]] if q > 0 else []) + ([sim[k]] if q < 3 else [])
        out.append(sum(nb) / len(nb))
    return out


def grp(Y, a, cols):
    import numpy as np
    if not cols:
        return float("nan")
    v = np.nanmean(Y[:, cols], 1)
    m = np.nanmean if np.isnan(v).any() else np.mean  # the original's .mean() wherever it is defined
    return float((m(v[a]) - m(v[~a])) / np.nanstd(v, ddof=1))


def split_median(cs):
    import numpy as np
    med = np.median(cs)
    return [i for i in range(8) if cs[i] > med], [i for i in range(8) if cs[i] <= med]


def split_within_q(cs):
    """At each q, the domain's component with the higher neighbour similarity is high. Columns: 0-3 domain A, 4-7 B."""
    hi, lo = [], []
    for q in range(4):
        x, y = cs[q], cs[4 + q]
        if x == y:
            return [], []
        hi.append(q if x > y else 4 + q)
        lo.append(4 + q if x > y else q)
    return hi, lo


def split_within_nb(cs):
    hi, lo = [], []
    for cls in ([0, 3, 4, 7], [1, 2, 5, 6]):
        o = sorted(cls, key=lambda i: cs[i])
        lo += o[:2]
        hi += o[2:]
    return hi, lo


def D(Y, a, split, cs):
    h, l = split(cs)
    return grp(Y, a, h) - grp(Y, a, l)


def regroup_sims(rng, n, keys, SIM_MAX):
    """n fresh similarity vectors (the world's law: iid U(0, SIM_MAX) per pair) -> component neighbour similarities."""
    import numpy as np
    s = rng.uniform(0, SIM_MAX, size=(n, max(keys) + 2))
    return [comp_sims(row, keys) for row in s]


def mean(x):
    return sum(x) / len(x)


def sd(x):
    m = mean(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


def tstat(x):
    return mean(x) / (sd(x) / math.sqrt(len(x)))


def report(n_re=20000):
    import numpy as np
    import world as W
    seeds = range(5)
    # driver check
    ok = True
    for s in seeds:
        for mode, ref in (("off", "base-f1"), ("inert", "il3-inert-null")):
            r, a, Y, keys, sim = load(mode, s)
            refst = json.loads((OUT / f"patterns-v7k-ee-{ref}-seed{s}.json").read_text())["stats"]
            same = all(r["stats"][k] == refst[k] for k in IL_KEYS)
            cs = comp_sims(sim, keys)
            h, l = split_median(cs)
            re_ = (grp(Y, a, h), grp(Y, a, l))
            same2 = re_ == (r["stats"]["IL3_high"], r["stats"]["IL3_low"])
            ok &= same and same2
            if not (same and same2):
                print(f"DRIVER CHECK FAIL {mode} seed {s}: vs {ref} {same}; recomputed {same2} {re_} vs "
                      f"{r['stats']['IL3_high']}, {r['stats']['IL3_low']}")
    print(f"driver check: {'PASS' if ok else 'FAIL'} (6 IL keys vs base-f1 / il3-inert-null on 5 seeds each; "
          "IL3 recomputed from the dump)")
    if not ok:
        print("VERDICT: DRIVER CHECK FAILED: no reading")
        return

    data = {m: [load(m, s) for s in seeds] for m in ("off", "inert")}
    # ---- step 1: diagnosis
    print("\n## Step 1. Diagnosis (null runs)")
    E = []  # [seed][col] per-component effect
    for s in seeds:
        r, a, Y, keys, sim = data["inert"][s]
        E.append([grp(Y, a, [c]) for c in range(8)])
    Eb = [[grp(data["off"][s][2], data["off"][s][1], [c]) for c in range(8)] for s in seeds]
    units = [(s, dom) for s in seeds for dom in (0, 1)]
    byq = {q: [E[s][dom * 4 + q] for s, dom in units] for q in range(4)}
    print("D1 mean per-component effect by q (null; 10 units):  " +
          "  ".join(f"q{q} {mean(v):+.3f} (SE {sd(v) / math.sqrt(10):.3f})" for q, v in byq.items()))
    byqb = {q: [Eb[s][dom * 4 + q] for s, dom in units] for q in range(4)}
    print("   (base, deciding nothing):                          " +
          "  ".join(f"q{q} {mean(v):+.3f}" for q, v in byqb.items()))
    em = [((E[s][d * 4] + E[s][d * 4 + 3]) - (E[s][d * 4 + 1] + E[s][d * 4 + 2])) / 2 for s, d in units]
    lin = [(-3 * E[s][d * 4] - E[s][d * 4 + 1] + E[s][d * 4 + 2] + 3 * E[s][d * 4 + 3]) / 10 for s, d in units]
    dom = [mean(E[s][:4]) - mean(E[s][4:]) for s in seeds]
    t_em, t_lin, t_dom = tstat(em), tstat(lin), tstat(dom)
    print(f"   ends - middles {mean(em):+.3f}, t {t_em:+.2f} (|t| >= 2.262: {abs(t_em) >= 2.262}); "
          f"linear order {mean(lin):+.3f}, t {t_lin:+.2f} ({abs(t_lin) >= 2.262}); "
          f"chess - typing {mean(dom):+.3f}, t {t_dom:+.2f} (|t| >= 2.776: {abs(t_dom) >= 2.776})")
    print("D2 composition per seed (null): D (exact) | D_lin | D_pos (leave-seed-out position means) | D_res | "
          "high group's q, domain")
    trip = []
    for s in seeds:
        r, a, Y, keys, sim = data["inert"][s]
        cs = comp_sims(sim, keys)
        h, l = split_median(cs)
        ebar = [mean([E[t][d * 4 + q] for t in seeds if t != s for d in (0, 1)]) for q in range(4)]
        dl = mean([E[s][c] for c in h]) - mean([E[s][c] for c in l])
        dp = mean([ebar[c % 4] for c in h]) - mean([ebar[c % 4] for c in l])
        dx = r["stats"]["IL3_high"] - r["stats"]["IL3_low"]
        trip.append((dx, dl, dp, dl - dp))
        desc = " ".join(f"{'CT'[c // 4]}{c % 4}" for c in sorted(h, key=lambda c: (c % 4, c)))
        ends = sum(c % 4 in (0, 3) for c in h)
        print(f"   seed {s}: {dx:+.3f} | {dl:+.3f} | {dp:+.3f} | {dl - dp:+.3f} | high {desc} (ends in high: {ends})")
    print("   mean:   " + " | ".join(f"{mean([t[i] for t in trip]):+.3f}" for i in range(4)))

    rng = np.random.default_rng(20261106)
    keys = data["inert"][0][3]
    RE = [regroup_sims(rng, n_re, keys, W.SIM_MAX) for _ in seeds]  # per seed: list of 8-vectors

    def regroup(split, mode="inert", lin=False):
        out = []
        for s in seeds:
            r, a, Y, keys, sim = data[mode][s]
            if lin:
                ebar = [mean([E[t][d * 4 + q] for t in seeds if t != s for d in (0, 1)]) for q in range(4)]
                vals_l, vals_p = [], []
                for cs in RE[s]:
                    h, l = split(cs)
                    vals_l.append(mean([E[s][c] for c in h]) - mean([E[s][c] for c in l]))
                    vals_p.append(mean([ebar[c % 4] for c in h]) - mean([ebar[c % 4] for c in l]))
                out.append((vals_l, vals_p))
            else:
                # exact statistic: precompute the 70 possible 4/4 groupings' D once, then look up
                cache = {}
                vals = []
                for cs in RE[s]:
                    h, l = split(cs)
                    key = tuple(sorted(h))
                    if key not in cache:
                        cache[key] = grp(Y, a, h) - grp(Y, a, l) if h else float("nan")
                    vals.append(cache[key])
                out.append(vals)
        return out

    reg = regroup(split_median)
    pooled = [v for vals in reg for v in vals]
    m_seed = [float(np.mean(v)) for v in reg]
    # SE of the pooled regrouped mean, treating each seed's world as fixed: the regroupings' own MC error is tiny, so the
    # relevant SE is between seeds: sd of the five per-seed regrouped means / sqrt(5)
    se_between = sd(m_seed) / math.sqrt(5)
    print(f"D3 regroupings ({n_re} per seed, exact D): per-seed mean " + " ".join(f"{m:+.3f}" for m in m_seed) +
          f"; sd " + " ".join(f"{float(np.std(v, ddof=1)):.3f}" for v in reg))
    pct = [float((np.array(reg[s]) <= trip[s][0]).mean()) for s in seeds]
    print("   observed D's percentile in its seed's regroupings: " + " ".join(f"{p:.2f}" for p in pct))
    pm = float(np.mean(pooled))
    print(f"   pooled regrouped mean {pm:+.3f}; between-seed SE {se_between:.3f}; "
          f"(i) centred within 2 SE: {abs(pm) <= 2 * se_between}")
    lp = regroup(split_median, lin=True)
    vl = sum(float(np.var(x[0])) for x in lp) / 5
    vp = sum(float(np.var(x[1])) for x in lp) / 5
    vr = sum(float(np.var(np.array(x[0]) - np.array(x[1]))) for x in lp) / 5
    share = vp / vl
    print(f"   var D_lin {vl:.4f}, var D_pos {vp:.4f}, var D_res {vr:.4f}: D_pos share {share:.2f} "
          f"((ii) >= .5: {share >= .5})")
    ci, cii = abs(pm) <= 2 * se_between, share >= .5
    if not ci:
        diag = "biased split"
    elif not cii:
        diag = "not position"
    else:
        part = {(True, False): "neighbour count", (False, True): "order and delay", (True, True): "both",
                (False, False): "position, shape not resolved"}[(abs(t_em) >= 2.262, abs(t_lin) >= 2.262)]
        diag = f"position is the confound ({part})"
    print(f"DIAGNOSIS (pre-stated reading rule): {diag}")
    if not diag.startswith("position"):
        print("Fix: base minus inert null paired by seed; step 3 needs an amendment and a second inert world.")
        return

    # ---- step 2/3: fixed split
    print("\n## Step 3. Three-part null check, within-position split (spent seeds 0-4)")
    fx = {}
    for m in ("off", "inert"):
        fx[m] = []
        for s in seeds:
            r, a, Y, keys, sim = data[m][s]
            cs = comp_sims(sim, keys)
            fx[m].append(D(Y, a, split_within_q, cs))
    nbx = {m: [D(data[m][s][2], data[m][s][1], split_within_nb, comp_sims(data[m][s][4], data[m][s][3]))
               for s in seeds] for m in ("off", "inert")}
    gap = lambda split: mean([mean([cs[c] for c in split(cs)[0]]) - mean([cs[c] for c in split(cs)[1]])
                              for cs in RE[0][:5000]])
    for s in seeds:
        print(f"   seed {s}: base D_fix {fx['off'][s]:+.3f} | null D_fix {fx['inert'][s]:+.3f}   "
              f"(within-neighbour-class split, reported: base {nbx['off'][s]:+.3f}, null {nbx['inert'][s]:+.3f})")
    dn, db = fx["inert"], fx["off"]
    a_ = all(math.isfinite(x) for x in dn)
    b_ = a_ and abs(mean(dn)) <= 2 * sd(dn) / math.sqrt(5)
    d = [x - y for x, y in zip(db, dn)]
    t = tstat(d)
    c_ = a_ and mean(d) > 0 and t >= 2.132
    print(f"(a) exists {a_}; (b) centred {b_}: mean null D_fix {mean(dn):+.3f}, 2 SE {2 * sd(dn) / math.sqrt(5):.3f} "
          f"(sd {sd(dn):.3f}); (c) separates {c_}: mean d {mean(d):+.3f}, sd {sd(d):.3f}, t {t:.2f} (>= 2.132)")
    print(f"   base mean D_fix {mean(db):+.3f} (sd {sd(db):.3f}); mean similarity gap high - low: within-q "
          f"{gap(split_within_q):.3f}, median split {gap(split_median):.3f}, within-neighbour-class {gap(split_within_nb):.3f}")
    print(f"   within-neighbour-class (reported): null mean {mean(nbx['inert']):+.3f}, 2 SE "
          f"{2 * sd(nbx['inert']) / math.sqrt(5):.3f}; paired t {tstat([x - y for x, y in zip(nbx['off'], nbx['inert'])]):.2f}")
    if not a_:
        v = "NO NULL IN THIS FORM: IL3 is reported as a fit band only."
    elif not b_:
        v = "FIXED SPLIT STILL NOT INERT: harness not fixed; IL3 stays printed only."
    elif not c_:
        v = ("FIXED SPLIT DOES NOT SEPARATE FROM THE INERT NULL on 5 seeds: IL3 is reported as a fit band only "
             "unless a larger registration is written.")
    else:
        v = ("IL3 FIXED NULL CHECK PASSES (spent seeds 0-4): the within-position split exists in the inert null, "
             "centres at zero, and the base separates from it. Not credited: credit needs a registration on unspent "
             "seeds with the false-pass rate below.")
    print(f"VERDICT: {v}")

    # ---- step 4: false-pass rate
    print("\n## Step 4. False-pass rate of the within-position split in the null world (regroupings, exact)")
    regf = regroup(split_within_q)
    regm = regroup(split_median)
    for name, rg, obs_b in (("within-q (fixed)", regf, db),
                            ("median split (old)", regm, [data["off"][s][0]["stats"]["IL3_high"] -
                                                          data["off"][s][0]["stats"]["IL3_low"] for s in seeds])):
        arr = [np.array(v) for v in rg]
        p_pos = [float((x > 0).mean()) for x in arr]
        rep = np.stack([x[rng.integers(0, n_re, 20000)] for x in arr], 1)  # replicate x seed
        carry = float(((rep > 0).sum(1) >= 3).mean())
        c95 = [float(np.quantile(x, .95)) for x in arr]
        cpool = float(np.quantile(np.concatenate(arr), .95))
        m95 = float(np.quantile(rep.mean(1), .95))
        print(f"   {name}: P(D > 0) per seed " + " ".join(f"{p:.2f}" for p in p_pos) +
              f", pooled {mean(p_pos):.2f}; false-carry of 'D > 0 on >= 3 of 5' {carry:.3f}")
        print(f"      per-seed .95 threshold " + " ".join(f"{c:+.3f}" for c in c95) + f" (pooled {cpool:+.3f}); "
              f"5-seed-mean .95 threshold {m95:+.3f}; null regrouped sd pooled {float(np.std(np.concatenate(arr))):.3f}")
        print(f"      base (reported, not credited): seeds above the pooled per-seed threshold "
              f"{sum(x > cpool for x in obs_b)}/5; base 5-seed mean {mean(obs_b):+.3f} vs {m95:+.3f}")
    # the null's own spread across worlds, beside the regroupings
    print(f"   null D_fix across the five worlds (own grouping): sd {sd(dn):.3f}; "
          f"one-sided .05 threshold for one seed from it (mean + 2.132 sd... reported only) {mean(dn) + 2.132 * sd(dn):+.3f}")


if __name__ == "__main__":
    if "--report" in sys.argv:
        report()
    else:
        mode = os.environ["IL3_NULL"]
        assert mode in ("off", "inert")
        seed = int(sys.argv[sys.argv.index("--seed") + 1])
        assert seed in range(5), "spent seeds 0-4 only"
        run(mode, seed)
