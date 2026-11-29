# Harm-rule review (2026-11-03, Denver), part 2. Existing outputs only (counted seeds 32-56), no model run.
# (1) pairing: how much a same-seed arm tracks the base; (2) the current rule's null by resampling the 25 base seeds;
# (3) power with planted shifts; (4) the proposed continuous rule at k 1.5/2/2.5; (5) alternatives (b), (c);
# (6) the proposed rule on the five past candidates (information only).
import os, sys, itertools, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S, targets as T
rng = np.random.default_rng(20261103)
B = {"r5": ("base-r5h", list(range(32, 37)), "v8f-r5"), "r6": ("base-r6h", list(range(37, 42)), "v8f-r6"),
     "r7": ("base-r7h", list(range(42, 47)), "v8f-r7"), "c1": ("base-c1h", list(range(47, 52)), "v8g-c1"),
     "c2": ("base-c2h", list(range(52, 57)), "v8g-c2")}
ld = lambda tag, seeds: S.load(tag, seeds)
base = {k: ld(t, s) for k, (t, s, _) in B.items()}
cand = {k: ld(c, s) for k, (_, s, c) in B.items()}
# pooled base: 25 seeds
P = {s: base[k][s] for k in B for s in B[k][1]}
SEEDS = sorted(P)
pids = [p for p in sorted(P[52][1]) if S.live(p) and p not in S.NOT_CREDITED]

# ---- (1) pairing --------------------------------------------------------------------------------------------
KEYS = ["AT5_d", "AT5_bottom", "AT5_top", "LC_rho_cr_mid", "N2_overall", "N2_top", "N2_bottom", "G3_pap", "G3_value",
        "G2_share", "G2_partial", "G2_heavy", "NWi_wicked", "NWi_structured", "IL3_high", "IL3_low", "AT4_r", "TK_trap"]
def paired_r(pairs, key):
    xs, ys = [], []
    for A, Bm, seeds in pairs:
        a = np.array([A[s][0][key] for s in seeds]); b = np.array([Bm[s][0][key] for s in seeds])
        xs += list(a - a.mean()); ys += list(b - b.mean())
    return float(np.corrcoef(xs, ys)[0, 1]), len(xs)
# ---- pass rules recomputed from stats (for planting) ---------------------------------------------------------
cur = T.current()
inb = lambda k, x: cur[k][0] <= x <= cur[k][1]
RULE = {
    "AT5": lambda r: inb("AT5_d", r["AT5_d"]) and r["AT5_bottom"] > r["AT5_top"],
    "N2": lambda r: inb("N2_overall", r["N2_overall"]) and r["N2_top"] < r["N2_overall"] and inb("N2_bottom", r["N2_bottom"]),
    "LC": lambda r: inb("LC_rho", r["LC_rho_cr_mid"]),
    "G3": lambda r: inb("G3_pap", r["G3_pap"]) and inb("G3_value", r["G3_value"]),
    "G2": lambda r: all(inb(k, r[k]) for k in ("G2_share", "G2_heavy", "G2_partial")),
    "NW-i": lambda r: inb("NWi_wicked", r["NWi_wicked"]) and r["NWi_structured"] < r["NWi_wicked"],
    "IL3": lambda r: r["IL3_high"] > r["IL3_low"],
}
BAD = [(p, s) for p in RULE for s in SEEDS if bool(RULE[p](P[s][0])) != bool(P[s][1][p])]
assert not BAD, BAD  # recomputed pass rules agree with the stored verdicts on all 25 base seeds
# the fragile statistic each pattern is planted on, and the edge it is pushed toward
PLANT = {"AT5": ("AT5_d", -1), "N2": ("N2_overall", +1), "LC": ("LC_rho_cr_mid", +1), "G3": ("G3_value", +1),
         "G2": ("G2_share", +1), "NW-i": ("NWi_wicked", -1), "IL3": ("IL3_high", -1)}

# ---- gate statistics for the proposed rule (as match_shift_gated; LC read on the key its verdict reads) --------
def gate_stats(pid):
    out = S._gate_stats(pid)
    if pid == "LC":
        out = [("LC_rho_cr_mid", lambda st: st["LC_rho_cr_mid"], cur["LC_rho"])]
    if pid == "IL3":
        out = out + [("IL3_high-IL3_low", lambda st: st["IL3_high"] - st["IL3_low"], (0.0, np.inf))]
    return out

def cont_shift(b, c, pid):
    """max over gate statistics and finite edges of the paired shift toward that edge, in max(sd_b, sd_diff)."""
    best = None
    for name, get, band in gate_stats(pid):
        try:
            bb = np.array([get(x) for x in b], float); cc = np.array([get(x) for x in c], float)
        except KeyError:
            continue
        sd = max(bb.std(ddof=1), (cc - bb).std(ddof=1))
        edges = [sg for e, sg in ((band[0], -1), (band[1], 1)) if np.isfinite(e)]
        if not sd > 0 or not edges:
            continue
        x = max(sg * (cc - bb).mean() / sd for sg in edges)
        best = x if best is None else max(best, x)
    return best

# ---- resampled worlds ----------------------------------------------------------------------------------------
def draw(n=5):
    idx = rng.permutation(SEEDS)
    return list(idx[:n]), list(idx[n:2 * n])

def plant(seeds, pid, d, sdb):
    """candidate dicts with pid's fragile statistic shifted d base SDs toward its edge; passes recomputed."""
    key, sg = PLANT[pid]
    out = []
    for s in seeds:
        st = dict(P[s][0]); st[key] = st[key] + sg * d * sdb
        ps = dict(P[s][1]); ps[pid] = bool(RULE[pid](st))
        out.append((st, ps))
    return out

def current_harm(bseeds, crecs, pid_list):
    bd = {i: P[s] for i, s in enumerate(bseeds)}; cd = {i: crecs[i] for i in range(len(crecs))}
    rec = S.judge(bd, cd, pid_list, list(range(len(bseeds))))
    return rec


if __name__ == "__main__":
    arms = {"base vs candidate": [(base[k], cand[k], B[k][1]) for k in B]}
    for tag in ("h30", "h78"):
        arms[f"candidate vs {tag}"] = [(cand[k], ld(f"{B[k][2]}-{tag}", B[k][1]), B[k][1]) for k in B]
    arms["candidate (psi 0) vs psi .05"] = [(cand[k], ld(f"{B[k][2]}-psi05", B[k][1]), B[k][1]) for k in ("c1", "c2")]
    arms["base vs v8e5 null"] = [(base[k], ld(f"v8e5-null-{B[k][0].split('-')[1]}", B[k][1]), B[k][1]) for k in B]
    print("(1) Same-seed correlation of within-batch deviations (r; 0 = pairing buys nothing)")
    for name, pr in arms.items():
        rs = [paired_r(pr, k)[0] for k in KEYS]
        print(f"  {name:30s} median r {np.median(rs):+.2f}  range {min(rs):+.2f}..{max(rs):+.2f}  (n={paired_r(pr, KEYS[0])[1]})")
    # pass agreement on fragile patterns, same seed vs different seed
    frag = ["LC", "AT5", "N2", "G3", "G2", "NW-i", "IL3"]
    for name, pr in list(arms.items())[:4]:
        same = [];
        for A, Bm, seeds in pr:
            for p in frag:
                for s in seeds:
                    same.append((A[s][1][p], Bm[s][1][p]))
        same = np.array(same, float)
        print(f"  pass/fail agreement {name:30s} phi {np.corrcoef(same.T)[0,1]:+.2f}")

    N = 4000
    n_per = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    print(f"\n(2)-(5) resampling: {N} draws of {n_per} base + {n_per} 'candidate' seeds from the 25 base seeds")
    fam_cur = 0; fam_b = 0; fam_k = {1.5: 0, 2.0: 0, 2.5: 0}; per = {p: [0, 0] for p in pids}
    per_k = {p: {k: 0 for k in fam_k} for p in pids}
    for it in range(N):
        bs, cs = draw(n_per)
        rec = current_harm(bs, [P[s] for s in cs], pids)
        h = [p for p, r in rec.items() if r["carried"] and r["harmed"]]
        hb = [p for p in h if rec[p]["base"] >= 0.8 * n_per]
        fam_cur += bool(h); fam_b += bool(hb)
        for p, r in rec.items():
            if r["carried"]:
                per[p][0] += 1; per[p][1] += r["harmed"]
        carried_p = [p for p, r in rec.items() if r["carried"]]
        hk = {k: False for k in fam_k}
        for p in carried_p:
            x = cont_shift([P[s][0] for s in bs], [P[s][0] for s in cs], p)
            for k in fam_k:
                if x is not None and x > k:
                    per_k[p][k] += 1; hk[k] = True
                elif x is None and rec[p]["harmed"]:
                    hk[k] = True  # no statistic: falls back to the count verdict
        for k in fam_k:
            fam_k[k] += hk[k]
    print(f"  current rule: P(any credited pattern harmed | no effect) = {fam_cur / N:.2f}")
    print(f"  (b) veto only if base carries on >= 4 of 5: {fam_b / N:.2f}")
    for k in fam_k:
        print(f"  proposed continuous rule k {k}: family false alarm {fam_k[k] / N:.3f}")
    print("  per pattern, when carried: P(harmed) current | proposed k1.5 k2 k2.5")
    for p in pids:
        if per[p][0] and (per[p][1] or any(per_k[p].values())):
            print(f"    {p:6s} carried {per[p][0] / N:.2f}  current {per[p][1] / per[p][0]:.3f} | "
                  + " ".join(f"{per_k[p][k] / per[p][0]:.3f}" for k in fam_k))

    print("\n  power (planted shift toward the edge in the fragile statistic, base SD from the 25 seeds); P(harmed | carried)")
    for pid in PLANT:
        key, _ = PLANT[pid]
        sdb = float(np.std([P[s][0][key] for s in SEEDS], ddof=1))
        line = []
        for d in (1, 2, 3):
            hc = hk = {1.5: 0, 2.0: 0, 2.5: 0}; hc = 0; nn = 0; hkk = {1.5: 0, 2.0: 0, 2.5: 0}; truly = []
            for it in range(1000):
                bs, cs = draw(n_per)
                crec = plant(cs, pid, d, sdb)
                rec = current_harm(bs, crec, [pid])[pid]
                if not rec["carried"]:
                    continue
                nn += 1; hc += rec["harmed"]
                x = cont_shift([P[s][0] for s in bs], [c[0] for c in crec], pid)
                for k in hkk:
                    hkk[k] += (x is not None and x > k)
                truly.append(np.mean([c[1][pid] for c in crec]))
            line.append(f"{d}SD: true pass {np.mean(truly):.2f} cur {hc / nn:.2f} k1.5 {hkk[1.5] / nn:.2f} k2 {hkk[2.0] / nn:.2f} k2.5 {hkk[2.5] / nn:.2f}")
        base_rate = np.mean([P[s][1][pid] for s in SEEDS])
        print(f"    {pid:5s} (base pass {base_rate:.2f}) " + " | ".join(line))
