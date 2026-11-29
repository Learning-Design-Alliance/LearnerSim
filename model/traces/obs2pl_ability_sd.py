# OBS_ABILITY_SD read (traces/obs2pl_screen.md, "The ability SD and the conversion"). Spent seed 0, the vpre base arm
# (c2 + GAME_HARD 2 + GAME_BASE -6.25), N 1500, OBS_2PL off. Prints, at days 0, 90, 180, 270 and 360, the SD across
# learners of ability(theta) within each component taught so far, RMS over those components, per taught domain.
# Run: OMP_NUM_THREADS=1 python3 traces/obs2pl_ability_sd.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["OVERRIDE"] = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25,V8E2_PSI=0.0,V8F_CA=0.30,"
                          "V8F_BI=0.40,GAME_HARD=2.0,GAME_BASE=-6.25")
import numpy as np
import world as W
assert not W.OBS_2PL
w = W.build(0)


def rep(day):
    A = W.ability(w.theta)
    out = {}
    for d in W.TAUGHT:
        ks = [W.comp(d, q) for q in range(min(W.PER_DOMAIN - 1, day // W.DAYS_PER_COMP) + 1)]
        out[d] = round(float(np.sqrt(np.mean(A[:, ks].std(0) ** 2))), 3)
    print(f"day {day}: within-component SD of ability over learners, RMS over taught components, by domain {out}; "
          f"mean {np.mean(list(out.values())):.3f}", flush=True)


rep(0)
for day in range(W.SCHOOL_DAYS):
    W.school_day(w)
    if day + 1 in (90, 180, 270, 360):
        rep(day + 1)
