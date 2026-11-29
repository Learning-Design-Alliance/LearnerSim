"""Re-derivation of mechanisms.yaml's common-cause evidence for coupling without the exact-zero confound (10 Nov 2026,
Denver; items coupling-zero-ablation-confound and coupling-near-transfer; prior committed first:
out/ledger/prior-coupling-items.json).

Why. Every C_COUPLING = 0.0 arm also switches off lesson anchor encoding: anchor_strength = (theta*act) @ Mk^T /
max(L @ Mk^T, 1e-9) is invariant to the scale of M for any C > 0 and identically 0 at exactly 0 (rival_coupling_cc.py
section 1, its check t4). mechanisms.yaml's two common-cause readings came from such arms:
  - P2_achievement .851 -> .833 (a working note not in this repository abl coup0 = traces/c2_ablations.py coup0, c2 stack,
    seed 0 cited; seeds 0-4 exist);
  - boost kept a year later .53 (C_COUPLING 0) vs .46 as is (traces/intervention_response.py common_cause_only vs as_is,
    base stack, N 1500, seeds 0-1; out/EQUATION-AUDIT.md section 1 addendum 3).

What. The same runs, on the same spent seeds and the current code, in three arms built by rival_coupling_cc.install
(its switches passed t1-t4 and the patterns whitelist identity check; out/rival-coupling-cc/checks.json):
  ref     install defaults (GROWTH_COUP 1, ANCHOR 1): bit-identical to world.py (t1)
  gc0ae1  GROWTH_COUP 0 (World.limit returns k_tilde exactly; M stays at C_COUPLING .80, so anchors still read it),
          ANCHOR 1: no growth coupling, lesson encoding kept
  x0      world.py's own C_COUPLING 0.0: the old confounded arm, re-run to show the code has not drifted
The patterns runs keep only rival_coupling_cc.WHITELIST rows (no held-out value is stored or printed); patterns.py's own
output file is deleted after reading. No corpus is read. No pinned file, world.py or estimator.py is edited.

Control on code drift (checked before reading any new number): ref and x0 reproduce the old files exactly
(P2_achievement seed 0 .8507701410822808 and .8330198328746697; every intervention checkpoint of as_is and
common_cause_only, seeds 0-1, equal to the stored JSON).

    python3 traces/coupling_zero_rederive.py patt <arm> <seed> <outdir>   # c2 stack + harness flags, whitelist only
    python3 traces/coupling_zero_rederive.py int  <arm> <seed> <outdir>   # intervention_response.py, base stack
    python3 traces/coupling_zero_rederive.py report <outdir>              # aggregate -> <outdir>/RESULT.json
Outputs committed: out/coupling-items/ (patt-<arm>-s<seed>.json, traces/intervention_<arm>_seed<s>.json, RESULT.json).
"""
import contextlib
import json
import os
import sys
from pathlib import Path

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
WM = Path(__file__).resolve().parent.parent
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"          # c1-prescreens.sh R
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"  # c1-prescreens.sh H
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40"                                # c1-prescreens.sh abl C2
ARMS = ("ref", "gc0ae1", "x0")
OLD_SEEDS = (0, 1, 2, 3, 4)  # spent; the old arms' own seeds


def run(kind, arm, seed, outdir):
    assert seed in OLD_SEEDS and arm in ARMS
    if kind == "patt":
        os.environ["OVERRIDE"] = C2 + "," + H
        os.environ["TAG"] = f"cplitems-{arm}"
    else:
        os.environ.pop("OVERRIDE", None)  # intervention_response.py ran on the base stack (no OVERRIDE)
    sys.path.insert(0, str(WM))
    os.chdir(WM)
    import world as W
    assert (W.C_COUPLING, W.RATE_B, W.KC_HALF) == (0.80, 0.3, 195.0), "install() would overwrite a stack value"
    import rival_coupling_cc as RC
    cfg = {"N": 1500, **({"GC": 0} if arm == "gc0ae1" else {"C": 0.0} if arm == "x0" else {})}
    W2, _ = RC.install(cfg)
    assert W2 is W
    outdir.mkdir(parents=True, exist_ok=True)
    if kind == "patt":
        import patterns as P
        sys.argv = ["patterns.py", "--seed", str(seed)]
        with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
            P.main()
        f = WM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
        stats = json.loads(f.read_text())["stats"]
        f.unlink()
        keep = {k: float(stats[k]) for k in RC.WHITELIST if k in stats}
        (outdir / f"patt-{arm}-s{seed}.json").write_text(json.dumps(
            {"arm": arm, "seed": seed, "cfg": cfg, "override": os.environ["OVERRIDE"], **keep}, indent=1) + "\n")
    else:
        sys.path.insert(0, str(WM / "traces"))
        import intervention_response as IR
        IR.HERE = outdir
        (outdir / "traces").mkdir(exist_ok=True)
        IR.build = lambda a, s: W.build(s)
        sys.argv = ["intervention_response.py", arm, str(seed)]
        IR.main()


def report(outdir):
    import numpy as np
    res = {"date": "2026-11-10", "script": "traces/coupling_zero_rederive.py", "prior": "out/ledger/prior-coupling-items.json"}
    old = {"ref": "r7psi0-ca0.30-bi0.40", "x0": "c2abl-coup0"}
    pt = {}
    for a in ARMS:
        v = {s: json.loads((outdir / f"patt-{a}-s{s}.json").read_text()) for s in OLD_SEEDS
             if (outdir / f"patt-{a}-s{s}.json").exists()}
        pt[a] = {s: {k: x[k] for k in ("P2_achievement", "P13_summer_loss")} for s, x in v.items()}
    ident = {}
    for a, tag in old.items():
        for s in pt[a]:
            f = WM / "out" / f"patterns-v7k-ee-{tag}-seed{s}.json"
            if f.exists():
                st = json.loads(f.read_text())["stats"]
                ident[f"{a}-s{s}"] = all(st[k] == pt[a][s][k] for k in pt[a][s])
    seeds = sorted(set(pt["ref"]) & set(pt["gc0ae1"]) & set(pt["x0"]))
    summ = {}
    for k in ("P2_achievement", "P13_summer_loss"):
        m = {a: [pt[a][s][k] for s in seeds] for a in ARMS}
        d1 = np.subtract(m["gc0ae1"], m["ref"])
        d0 = np.subtract(m["x0"], m["ref"])
        summ[k] = {"seed0": {a: pt[a][0][k] for a in ARMS}, "mean": {a: float(np.mean(m[a])) for a in ARMS},
                   "gc0ae1_minus_ref": {"mean": float(d1.mean()), "sd": float(d1.std(ddof=1)) if len(seeds) > 1 else None},
                   "x0_minus_ref": {"mean": float(d0.mean()), "sd": float(d0.std(ddof=1)) if len(seeds) > 1 else None}}
    res["patterns_c2_stack"] = {"seeds": seeds, "identity_with_old_files": ident, "rows": summ, "per_seed": pt}
    old_t = {"ref": "as_is", "x0": "common_cause_only"}
    iv = {}
    for a in ARMS:
        runs = [json.loads((outdir / "traces" / f"intervention_{a}_seed{s}.json").read_text()) for s in (0, 1)]
        iv[a] = {t: {"kept": [r["persistence_boosted"][t] for r in runs], "boosted": [r[t]["boosted"] for r in runs],
                     "partners": [r[t]["partners"] for r in runs]} for t in ("89", "270", "359", "after_summer2")}
        if a in old_t:
            oldr = [json.loads((WM / "traces" / f"intervention_{old_t[a]}_seed{s}.json").read_text()) for s in (0, 1)]
            ident[f"int-{a}"] = all(oldr[i] == runs[i] for i in (0, 1))
    k359 = {a: float(np.mean(iv[a]["359"]["kept"])) for a in ARMS}
    res["intervention_base_stack"] = {"seeds": [0, 1], "by_arm": iv, "kept_day359_mean": k359,
                                      "gc0ae1_minus_ref_kept_day359_per_seed": list(np.subtract(iv["gc0ae1"]["359"]["kept"], iv["ref"]["359"]["kept"]))}
    (outdir / "RESULT.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({"identity": ident, "P2": summ["P2_achievement"], "kept359": k359}, indent=1, default=float))


if __name__ == "__main__":
    if sys.argv[1] == "report":
        report(Path(sys.argv[2]).resolve())
    else:
        run(sys.argv[1], sys.argv[2], int(sys.argv[3]), Path(sys.argv[4]).resolve())
