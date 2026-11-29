"""
Fix-queue rows 35 and 28 (20 Nov 2026), simulator side: the readouts that compute, on the simulator's own log,
the statistics row28_data.py reads on corpora: row 35's item-teaching-value statistic T2b with the LR-recent residual
(section 15 of a working note not in this repository), T-REP and T-CHUNK-RT. SIMULATOR ONLY: no corpus is read here, nothing
unpublished. Spent development seeds only (0-31 less 12), asserted by clone_lab. Development evidence.
Written and committed with row28_data.py before either ran. Disclosure: before the commit
one smoke call of lab_readout (repository tree, N 300, 200 days, seed 0) checked that the code runs; its numbers are not
used and are not a reading of the release base (different N and log length).

CLONE. lab/clone_lab.py, Lab.freeze() at HEAD with DEFAULT_FILES (no edits: jobs run on edit/, identical to head/).
Scratch: shared.paths.scratch_root()/row35. Kept records: diag/out/row28-35/records/. Two workers, nice 10.

WORLDS (specs; OVERRIDE = emulator_v2.R5 (C2) + the spec's):
  rel    (spec name; 'base' is clone_lab's reserved empty spec) the release base: Vbc with G9_R102 on (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1).
  c100   base + clean switch no_item_memory;  c001   base + clean switch no_chunks.
  Seeds: base 0-5; c100 and c001 0-2. N 1500 (world default). Centre only: the row 31 region is not re-run here.

THE READOUT (one job = spec, seed): W.build(seed), W.school_day while w.day < 541 (three half-years: the log the
curriculum writes), then from w.log:
  MATHS ROWS (component in the maths domain, short items), in each learner's own order (a stable sort by learner keeps
  the append order, which is time order). R = the learner's first row on the item (U; the simulator has one try per
  row). Pairs (j, the learner's next R row on the same component), as triage_checks.c2_rows.
  O1_raw       discriminate_v1's O1 exactly: c = y_next - mean y of the next row's item pooled over all learners, on
               pairs over ALL rows (not R), split-half item-mean correlation over items with >= 30 follow-ups a half.
  T2b_half     triage_checks' form on R rows with c centred within the learner half (its Amendment 1), r = y (no
               residual model): c2_centred, c2_T2b over items with >= 30 follow-ups a half.
  T2b_lrr      THE TARGET'S FORM (section 15): r = y - p, p from LR-recent (followup.py: history, design, lrr_fit,
               VARIANT 1) fitted out of fold on 2 learner folds (followup.folds2); c2_centred; c2_jack (20 groups).
               r_lag1 of the LR-recent residual on the pairs is reported (the corpora's qualification: |r_lag1| <= .010).
  T-REP        row28_data.trep on the maths rows: same-day window (t = day, window 0), component = component, no
               bundles; strata y0 1, 0, pooled; plus raw_O4.
  T-CHUNK-RT   row28_data.chunk_rt: clean rows (help 0, not a guess); composite = a hyperedge item (comp < 0,
               hyper >= 0), single = a maths short item; pooled ratio of medians (no bootstrap; seeds give the SE).
  Positivity for T2b: items with >= 30 follow-ups in each half >= 50 (the simulator has at most 141 maths items; the
  corpora's rule of 200 cannot be met by construction and is stated as a mismatch).
  The base seed-0 job also writes its maths-row structure (learner, comp, item, outcome) to the scratch for the floor.

FLOOR (row 35's instrument, on the simulator's structure; nothing is read from the worlds unless it passes): the base
  seed-0 maths rows; LR-recent fitted on all of them as the generator (followup.gen_stage's model); outcomes redrawn by
  followup.lrr_sim, row by row, with no item effect (nulls n1-n3, rng 9101-9103) and with a planted item teaching
  value (p1-p3, rng 9201-9203: each R row's item adds tv_item ~ N(0, TV_SD .15) to the learner's next answer on the
  component, followup's plant with BUMP 0). Each world is read by T2b_lrr exactly as above.
  Plant size: PLANT TOO SMALL when mean(T2b p) - mean(T2b n) < 2 x the mean jackknife SE of the nulls; then ONE
  widening, TV_SD .30 (rng 9301-9303), and the reading is limited to values above what .30 produces.
  FLOOR PASS when: every planted world's jackknife interval excludes 0 above; at least 2 of 3 null intervals include 0;
  mean planted minus mean null >= .10. Else "FLOOR FAIL: NOT READ".

VERDICTS (fixed here; data: bridge06 +.203 [.151, .255], half A +.205 [.087, .323], section 15):
  V1 "RELEASE BASE T2b_lrr = x [lo, hi]" (mean over seeds 0-5, 95% interval from the seed SE; jackknife SE beside it).
  V2 where the sign gap of row 28 (raw -.05 to -.14) sits:
     if O1_raw < 0 at 2 seed SE and T2b_lrr exceeds O1_raw by >= 2 paired SE (or includes 0):
        "THE NEGATIVE SIGN IS TARGET-SIDE: the raw form reads <O1_raw>; the target's own form reads <T2b_lrr>"
     if T2b_lrr < 0 at 2 SE: "THE NEGATIVE SIGN IS SIMULATOR-SIDE: the target's own form reads <T2b_lrr>"
     else "SIGN GAP NOT REPRODUCED ON THE RELEASE BASE: raw <O1_raw>".
  V3 the level: if T2b_lrr's upper 95% bound < .087: "SIMULATOR-SIDE MISS: the release base reads <x> against +.20 on
     both spent corpora (no mechanism carries item teaching value; row 34)"; else "RELEASE BASE REACHES THE BAND".
  V4 which switch each statistic sees (paired by seed 0-2 against base): "<stat> SEES <switch> (<diff> +/- <se>)" when
     |diff| >= 3 paired SE, else "<stat> BLIND TO <switch>". Centre only: whether it holds over a region is not read.

    python3 diag/row35_sim.py freeze | run | floor | report
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
TRIAGE = REPO / "studies" / "models" / "kt-mechanism-triage"
for p in (str(REPO), str(TRIAGE), str(HERE)):
    if p not in sys.path:
        sys.path.append(p)

OUT = HERE / "out" / "row28-35"
R5 = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30"  # emulator_v2.R5
BASE = ["G9=1", "G9_F1_SESS=4", "G9_F1_RTRACE=True", "G9_R102=1"]
SPECS = {"rel": {"override": BASE}, "c100": {"override": BASE, "switch": ["no_item_memory"]},
         "c001": {"override": BASE, "switch": ["no_chunks"]}}
SEEDS = {"rel": [0, 1, 2, 3, 4, 5], "c100": [0, 1, 2], "c001": [0, 1, 2]}
END_DAY, N = 541, 1500
MIN_ITEMS = 50
DATA = {"bridge06": [.203, .151, .255], "halfA": [.205, .087, .323]}


def scr():
    from shared.paths import scratch_root
    d = scratch_root() / "row35"
    d.mkdir(parents=True, exist_ok=True)
    return d


# ------------------------------------------------------------------------------------------------ statistics
def frame(lg, W):
    m = (lg["comp"] >= 0) & (lg["comp"] // W.PER_DOMAIN == W.MATHS)
    d = pd.DataFrame({"user_id": lg["learner"][m].astype(np.int64), "combo": lg["comp"][m].astype(np.int64),
                      "item_raw": lg["item"][m].astype(np.int64), "correct": lg["correct"][m].astype(np.int64),
                      "day": lg["day"][m].astype(np.int64)})
    d = d.sort_values("user_id", kind="stable").reset_index(drop=True)
    d["item_id"] = pd.factorize(d.item_raw)[0]
    d["combo"] = pd.factorize(d.combo)[0]
    return d


def o1_raw(d, nl):
    """discriminate_v1.observational's O1, on the same rows (maths, all rows, learner then time order)."""
    L, C, I, Y = (d[k].values for k in ("user_id", "combo", "item_id", "correct"))
    o = np.argsort(L * 1000 + C, kind="stable")
    L, C, I, Y = L[o], C[o], I[o], Y[o]
    same = (L[1:] == L[:-1]) & (C[1:] == C[:-1]) & (I[1:] != I[:-1])
    j, nx, rn, ln = I[:-1][same], I[1:][same], Y[1:][same].astype(float), L[1:][same]
    ni = int(I.max()) + 1
    item_mean = np.bincount(I, Y, ni) / np.maximum(np.bincount(I, minlength=ni), 1)
    cres = rn - item_mean[nx]
    half = np.random.default_rng(0).random(nl) < .5
    hs = half[ln]
    ms = []
    for h in (True, False):
        s = hs == h
        ms.append((np.bincount(j[s], minlength=ni), np.bincount(j[s], cres[s], ni) / np.maximum(np.bincount(j[s], minlength=ni), 1)))
    q = (ms[0][0] >= 30) & (ms[1][0] >= 30)
    return (float(np.corrcoef(ms[0][1][q], ms[1][1][q])[0, 1]) if q.sum() >= 20 else None), int(q.sum())


def t2b_family(d, nl, y=None, lrr_only=False):
    import followup as F
    import triage_checks as CK
    sys.path[:] = [p for p in sys.path if p != str(WM)]  # triage.py prepends the repository's whole-model folder
    d = d.copy()
    if y is not None:
        d["correct"] = y
    key = d.user_id.values * (int(d.item_id.max()) + 1) + d.item_id.values
    d["R"] = pd.Series(key).groupby(key).cumcount().values == 0
    d["pE3"] = .5
    P = CK.c2_rows(d)
    half = CK.c2_halves(nl)[P["learner"]]
    ni = int(d.item_id.max()) + 1
    q = (np.bincount(P["item"][half], minlength=ni) >= 30) & (np.bincount(P["item"][~half], minlength=ni) >= 30)
    out = {"items_qualifying": int(q.sum()), "pairs": int(len(P["j"]))}
    if q.sum() < MIN_ITEMS:
        out["positivity"] = "FAIL"
        return out
    yv = d.correct.values.astype(np.int64)
    if not lrr_only:
        out["T2b_half"] = CK.c2_jack(P, CK.c2_centred(d, P, yv.astype(float)), half, q, nl)
    X = F.design(d, F.history(d, yv))
    te_l = F.folds2(nl)[d.user_id.values]
    p = np.full(len(d), np.nan)
    for f in (False, True):
        tr = te_l != f
        p[~tr] = F.lrr_fit(X[tr], yv[tr]).predict_proba(X[~tr])[:, 1]
    r = yv - np.clip(p, 1e-4, 1 - 1e-4)
    out["T2b_lrr"] = CK.c2_jack(P, CK.c2_centred(d, P, r), half, q, nl)
    out["r_lag1_lrr"] = float(np.corrcoef(r[P["j"]], r[P["nx"]])[0, 1])
    return out


def lab_readout(root, spec, seed, params):
    """clone_lab custom readout: one (spec, seed)."""
    os.environ["OVERRIDE"] = ",".join([R5] + spec.get("override", []))
    import world as W
    import clean_switches as CS
    assert Path(W.__file__).resolve().is_relative_to(Path(root).resolve()), W.__file__
    for o in spec.get("override", []):
        k, v = o.split("=")
        assert str(getattr(W, k)) == v, f"{k} did not take"
    for s in spec.get("switch", []):
        CS.install(s, W)
    W.N_LEARNERS = int(params["n"])
    import row28_data as RD
    w = W.build(seed)
    while w.day < params["end_day"]:
        W.school_day(w)
    lg = {k: np.concatenate(w.log[k]) for k in ("learner", "item", "comp", "hyper", "correct", "day", "rt", "help", "guess")}
    nl = W.N_LEARNERS
    d = frame(lg, W)
    st = {}
    st["O1_raw"], st["O1_items"] = o1_raw(d, nl)
    st.update(t2b_family(d, nl))
    rd = pd.DataFrame({"learner": d.user_id.values, "t": d.day.values, "item": d.item_id.values,
                       "comp": d.combo.values, "bundle": -1})
    d2, ev, ef, pe, pr = RD.repeat_events(rd, 0)
    st["trep"] = RD.trep(d2, d.correct.values.astype(np.int8), ev, ef, pe, pr)
    st["trep_positivity"] = RD.positivity(d2, ev, ef, pe)
    clean = (lg["help"] == 0) & ~lg["guess"].astype(bool)
    comp = (lg["comp"] < 0) & (lg["hyper"] >= 0)
    single = (lg["comp"] >= 0) & (lg["comp"] // W.PER_DOMAIN == W.MATHS)
    m = comp | single
    st["chunk"] = RD.chunk_rt(lg["learner"][m], lg["rt"][m].astype(float), comp[m], clean[m], n_boot=0)
    if params.get("dump") and seed == 0:
        np.savez_compressed(scr() / f"structure-{params['dump']}.npz", **{k: d[k].values for k in d.columns})
    import hashlib
    dig = hashlib.sha256(json.dumps(st, sort_keys=True, default=float).encode()).hexdigest()
    return {"stats": json.loads(json.dumps(st, default=float)), "digest": dig}


# ------------------------------------------------------------------------------------------------ driver
def lab():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab
    return Lab(scr() / "lab", keep=OUT / "records")


def readout(spec_name):
    from lab.clone_lab import Readout
    return Readout.custom("row35_sim:lab_readout", {"n": N, "end_day": END_DAY,
                                                    "dump": "base" if spec_name == "rel" else None},
                          name=f"row35-{spec_name}-n{N}")


def freeze():
    L = lab()
    if not (L.dir / "lab.json").exists() or "commit" not in json.loads((L.dir / "lab.json").read_text()):
        print("frozen at", L.freeze())
    for k, v in SPECS.items():
        L.add_spec(k, v)


def run():
    L = lab()
    jobs = [L.job(readout(sp), "edit", sp, s, pythonpath=[HERE]) for s in range(6) for sp in SPECS if s in SEEDS[sp]]
    print(L.run(jobs, workers=2))


def floor():
    import followup as F
    F.BUMP = 0.0
    z = np.load(scr() / "structure-base.npz")
    d = pd.DataFrame({k: z[k] for k in z.files})
    nl = int(d.user_id.max()) + 1
    key = d.user_id.values * (int(d.item_id.max()) + 1) + d.item_id.values
    d["R"] = pd.Series(key).groupby(key).cumcount().values == 0
    yv = d.correct.values.astype(np.int64)
    m = F.lrr_fit(F.design(d, F.history(d, yv)), yv)
    res = {}

    def worlds(tag, seeds, plant):
        for s in seeds:
            y = F.lrr_sim(d, m.coef_.ravel(), float(m.intercept_[0]), s, plant=plant)
            res[f"{tag}{s}"] = t2b_family(d, nl, y=y.astype(np.int64), lrr_only=True)
            print(tag, s, res[f"{tag}{s}"], flush=True)
    worlds("n", (9101, 9102, 9103), False)
    F.TV_SD = .15
    worlds("p", (9201, 9202, 9203), True)

    def judge(ptag):
        nulls = [res[k]["T2b_lrr"] for k in res if k.startswith("n")]
        pl = [res[k]["T2b_lrr"] for k in res if k.startswith(ptag)]
        nse = np.mean([(c[1][1] - c[0]) / 1.96 for c in nulls])
        gap = np.mean([c[0] for c in pl]) - np.mean([c[0] for c in nulls])
        if gap < 2 * nse:
            return "PLANT TOO SMALL: NOT READ", gap, nse
        ok = (all(c[1][0] > 0 for c in pl) and sum(c[1][0] <= 0 <= c[1][1] for c in nulls) >= 2 and gap >= .10)
        return ("FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"), gap, nse
    v, gap, nse = judge("p")
    tv = .15
    if v == "PLANT TOO SMALL: NOT READ":
        F.TV_SD = tv = .30
        worlds("w", (9301, 9302, 9303), True)
        v, gap, nse = judge("w")
    out = {"worlds": res, "tv_sd": tv, "planted_minus_null": gap, "null_jack_se": nse, "verdict": v}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "row35-floor.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(v, gap, nse)


def report():
    fl = json.loads((OUT / "row35-floor.json").read_text())
    L = lab()
    recs = {sp: {r["seed"]: r["stats"] for r in L.load(readout(sp), "edit", sp, SEEDS[sp], strict=True)} for sp in SPECS}
    out = {"floor": fl["verdict"], "per_seed": recs, "verdicts": []}

    def get(st, k):
        if k == "O1_raw":
            return st["O1_raw"]
        if k in ("T2b_lrr", "T2b_half"):
            return st[k][0] if k in st else None
        if k.startswith("trep"):
            return st["trep"][k.split("_", 1)[1]]["value"] if "_" in k else st["trep"]["raw_O4"]
        if k == "chunk":
            return st["chunk"]["pooled"]
        raise KeyError(k)
    keys = ["O1_raw", "T2b_half", "T2b_lrr", "trep_1", "trep_0", "trep_pooled", "trep", "chunk"]
    summ = {}
    for sp in SPECS:
        summ[sp] = {}
        for k in keys:
            v = np.array([get(recs[sp][s], k) for s in sorted(recs[sp])], float)
            summ[sp][k] = {"mean": float(np.nanmean(v)), "se": float(np.nanstd(v, ddof=1) / np.sqrt(np.isfinite(v).sum())),
                           "n": int(np.isfinite(v).sum())}
    out["summary"] = summ
    if fl["verdict"] != "FLOOR PASS":
        out["verdicts"].append(f"ROW 35 READOUT: {fl['verdict']}")
    else:
        b = summ["rel"]
        x, se = b["T2b_lrr"]["mean"], b["T2b_lrr"]["se"]
        jse = np.mean([(recs["rel"][s]["T2b_lrr"][1][1] - recs["rel"][s]["T2b_lrr"][0]) / 1.96 for s in recs["rel"]])
        out["verdicts"].append(f"RELEASE BASE T2b_lrr = {x:.3f} [{x - 1.96 * se:.3f}, {x + 1.96 * se:.3f}] "
                               f"(seeds 0-5; per-seed jackknife SE {jse:.3f})")
        raw, rse = b["O1_raw"]["mean"], b["O1_raw"]["se"]
        dd = np.array([recs["rel"][s]["T2b_lrr"][0] - recs["rel"][s]["O1_raw"] for s in recs["rel"]])
        dse = dd.std(ddof=1) / np.sqrt(len(dd))
        if raw < -2 * rse and (dd.mean() >= 2 * dse or x - 1.96 * se <= 0 <= x + 1.96 * se):
            out["verdicts"].append(f"THE NEGATIVE SIGN IS TARGET-SIDE: the raw form reads {raw:.3f}; the target's own "
                                   f"form reads {x:.3f}")
        elif x < -2 * se:
            out["verdicts"].append(f"THE NEGATIVE SIGN IS SIMULATOR-SIDE: the target's own form reads {x:.3f}")
        else:
            out["verdicts"].append(f"SIGN GAP NOT REPRODUCED ON THE RELEASE BASE: raw {raw:.3f}")
        if x + 1.96 * se < DATA["halfA"][1]:
            out["verdicts"].append(f"SIMULATOR-SIDE MISS: the release base reads {x:.3f} against +.20 on both spent "
                                   "corpora (no mechanism carries item teaching value; row 34)")
        else:
            out["verdicts"].append("RELEASE BASE REACHES THE BAND")
    for sp, sw in (("c100", "no_item_memory"), ("c001", "no_chunks")):
        for k in ("T2b_lrr", "trep_1", "trep_0", "trep_pooled", "trep", "chunk"):
            dd = np.array([get(recs[sp][s], k) - get(recs["rel"][s], k) for s in sorted(recs[sp])], float)
            m_, se_ = float(np.mean(dd)), float(np.std(dd, ddof=1) / np.sqrt(len(dd)))
            word = "SEES" if abs(m_) >= 3 * se_ else "BLIND TO"
            out["verdicts"].append(f"{k} {word} {sw} ({m_:+.3f} +/- {se_:.3f})")
    (OUT / "row35-report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("\n".join(out["verdicts"]))


if __name__ == "__main__":
    {"freeze": freeze, "run": run, "floor": floor, "report": report}[sys.argv[1]]()
