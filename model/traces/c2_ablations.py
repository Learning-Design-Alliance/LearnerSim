# Ablations on the c2 stack (psi 0, c_A .30, b_I .40; spent seeds 0-4; exploration, not counted). Which patterns and
# calibration rows lean on: the retention floor (FLOOR_FRAC .5 -> 0, .25), the failure shrink of the half-life
# (SP_FAIL .85 -> 1.0, no shrink), and coupling (C_COUPLING .8 -> 0). Reference: r7psi0-ca0.30-bi0.40.
# CONFOUNDED ARM (noted 10 Nov 2026, Denver; item coupling-zero-ablation-confound): coup0 sets C_COUPLING exactly
# 0.0, which also switches off lesson anchor encoding (anchor_strength = 0/1e-9 = 0). Its outputs
# (out/patterns-v7k-ee-c2abl-coup0-seed*.json) are kept but measure coupling plus encoding. Re-derived with
# rival_coupling_cc.install's GROWTH_COUP 0 (ANCHOR kept) on the same seeds: P2_achievement seed 0 .8506 against the
# reference .8508 (coup0 .8330). traces/coupling_zero_rederive.py; mechanisms.yaml coupling tests_run; out/coupling-items/.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import score as S
import targets as T
seeds = [0, 1, 2, 3, 4]
ref = S.load("r7psi0-ca0.30-bi0.40", seeds)
pids = sorted(ref[0][1])
KEYS = ["P13_summer_loss", "P13r_loss_over_gain", "P8_pre_gain", "SU5_true_r", "LA_r"]
for arm in ("floor0", "floor25", "spfail1", "coup0", "mem25sp1"):
    try:
        a = S.load(f"c2abl-{arm}", seeds)
    except Exception as e:
        print(arm, "missing", e); continue
    harmed = S.harmed_of(S.judge(ref, a, [p for p in pids if S.live(p)], seeds))
    diff = [(p, sum(ref[s][1][p] for s in seeds), sum(a[s][1][p] for s in seeds)) for p in pids
            if sum(ref[s][1][p] for s in seeds) != sum(a[s][1][p] for s in seeds)]
    cal_out = [k for k, b in T.V8F_CALIB.items() if not b[0] <= np.mean([a[s][0][k] for s in seeds]) <= b[1]]
    rep = "; ".join(f"{k} {np.mean([ref[s][0][k] for s in seeds]):+.3f}->{np.mean([a[s][0][k] for s in seeds]):+.3f}"
                    for k in KEYS if k in a[0][0] and k in ref[0][0])
    print(f"{arm}: harmed {harmed or 'none'}; calibration rows out {cal_out or 'none'}\n   pass counts changed {diff}\n   {rep}")
