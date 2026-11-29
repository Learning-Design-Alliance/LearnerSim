"""P8_pre_post_dis form triage (traces/p8_form_triage.md: rules written first). Reads no corpus and nothing under
spent seeds only; computes no held-out key other than the P8 instrument and the iAFM keys named below
(never AT4_r, never P8_pre_gain).

  python3 traces/p8_form_triage.py --rig0
        # closed-form two-wave stability over the literature's (rho, g) box, with and without an occasion share
  OVERRIDE="N_LEARNERS=500,<switches>" python3 traces/p8_form_triage.py --world <tag> --seed S
        # light run of the main world (as traces/audit_C2_P8.py: school days, the summer decay, P8's instruments and
        # parallel_rel as patterns.main calls them), the iAFM fit on the main log, and latent year-2 change on the
        # theta and the response scale A(theta). Output traces/p8_form_triage/<tag>-seed<S>.json
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
OUT = HERE / "traces" / "p8_form_triage"
BAND = (0.872, 0.922)


def stab(rho, g):
    return (1 + rho * g) / np.sqrt(1 + g * g + 2 * rho * g)


def rig0():
    rhos = np.round(np.arange(-0.16, 0.2001, 0.04), 2)
    gs = np.round(np.arange(0.25, 0.4501, 0.05), 2)
    grid = {f"rho={r:+.2f}": {f"g={g:.2f}": round(float(stab(r, g)), 4) for g in gs} for r in rhos}
    vals = np.array([[stab(r, g) for g in gs] for r in rhos])
    centre = float(stab(0.05, 0.33))
    out = {"rule": "traces/p8_form_triage.md, Rig 0 (arithmetic)", "band": BAND, "grid": grid,
           "box_min": float(vals.min()), "box_max": float(vals.max()),
           "box_min_at": "rho -.16, g .45", "centre_rho_.05_g_.33": centre,
           "reachable_with_o0": bool(vals.min() <= BAND[1]),
           "o_needed_from_centre": {"to_upper_edge": 1 - BAND[1] / centre, "to_band_mid": 1 - np.mean(BAND) / centre,
                                    "to_lower_edge": 1 - BAND[0] / centre},
           "model_audit_point": {"rho": 0.81, "g": 0.665, "r_true": float(stab(0.81, 0.665))},
           # what a gain-only fix at the model's own gain spread would need (audit's g .665)
           "rho_for_band_at_model_g": {}}
    for tgt in (BAND[1], float(np.mean(BAND)), BAND[0]):
        lo, hi = -0.99, 0.99
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if stab(m, 0.665) < tgt else (lo, m)
        out["rho_for_band_at_model_g"][f"{tgt:.3f}"] = round((lo + hi) / 2, 3)
    OUT.mkdir(exist_ok=True)
    (OUT / "rig0.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def world(tag: str, seed: int):
    import iafm
    import patterns as P
    import world as W
    t0 = time.time()
    w = W.build(seed)
    mcomp = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    out = {"tag": tag, "seed": seed, "N": int(W.N_LEARNERS),
           "switches": {k: getattr(W, k) for k in ("OCC_SD", "CURRIC_LESSON", "RATE_COMMON", "V8E2", "V8F", "OBS_2PL")}}
    for day in range(W.SCHOOL_DAYS):
        if day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(day))
            pre = W.test_score(w, W.MATHS)
            out["P8_rel_pre"] = P.parallel_rel(w, seed, 0)
            th_pre = w.theta[:, mcomp].copy()
        W.school_day(w)
    post = W.test_score(w, W.MATHS)
    out["P8_rel_post"] = P.parallel_rel(w, seed, 1)
    out["P8_pre_post"] = P.corr(pre, post)
    out["P8_pre_post_dis"] = out["P8_pre_post"] / np.sqrt(out["P8_rel_pre"] * out["P8_rel_post"])
    th_post = w.theta[:, mcomp]
    for name, f in (("theta", lambda x: x), ("A", lambda x: W.ability(x))):
        a0 = f(th_pre[:, :5]).mean(1)
        a1 = f(th_post[:, :5]).mean(1)
        g = a1 - a0
        out[f"latent_{name}_r_pre_post_same_comps"] = P.corr(a0, a1)
        out[f"latent_{name}_r_pre_gain_same_comps"] = P.corr(a0, g)
        out[f"latent_{name}_gain_sd_over_pre_sd"] = float(g.std(ddof=1) / a0.std(ddof=1))
        out[f"latent_{name}_gain_mean_over_pre_sd"] = float(g.mean() / a0.std(ddof=1))
        out[f"latent_{name}_r_pre_post_test_pools"] = P.corr(a0, f(th_post).mean(1))
    st = iafm.stats_from_log(W.logs(w), sensitivity=False)
    out.update({k: v for k, v in st.items() if k in ("IAFM_theta", "IAFM_delta")})
    out["seconds"] = round(time.time() - t0)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{tag}-seed{seed}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--rig0" in a:
        rig0()
    elif "--world" in a:
        world(a[a.index("--world") + 1], int(a[a.index("--seed") + 1]) if "--seed" in a else 0)
    else:
        print(__doc__)
