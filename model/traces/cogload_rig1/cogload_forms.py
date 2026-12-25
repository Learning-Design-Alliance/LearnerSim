"""
Cognitive-load's missing expertise reversal: the two candidate forms of at rig 0 (arithmetic) and rig 1
(the committed isolation harness, rerun). Item cognitive-load-rig1. Rules, verdict strings, thresholds and priors:
out/ledger/prior-cogload-forms-1106.json, committed BEFORE any run of this script. Write-up:
out/audit/cogload-forms-rig1-2026-11-06.md. Outputs: traces/cogload_rig1/forms/.

The forms (out/audit/cogload-triage-2026-11-06.md, "Proposed form changes"):
  F1  graded cost of assistance on learning: on the composite theta update, each covered component's assisted gain is
      multiplied by (1 - RHO frac), frac = theta/L before the update. Deciding variant F1 (as words it,
      "multiplied by"): the factor multiplies the existing redundancy step, so RHO = 0 is world.py. Descriptive
      variant F1r (as the triage write-up words it, "replace the step"): the .5 step is set to 1 and the factor
      replaces it; F1r at RHO = 0 is world.py without its redundancy step, so it has no identity point.
  F2  support carries its own load: an assisted attempt's unautomated count is KAPPA x (components the support
      covers) + the item's extraneous elements (in place of the components' own inner elements minus 2); the
      .3 x automated term is unchanged. Switch FORMS_F2: off is world.py exactly.

world.py is never edited. As cogload_triage.py does, the harness (cogload_rig1.run_world, unchanged) is pointed at a
scratch module built in memory from world.py's text with exact-once substitutions (asserted):
  (1) the composite redundancy line (F1, F1r)
  (2) a capture of the inner element count and covered-component count before item_ext is added (F2)
  (3) the assisted branch of the overload in p_of (F2)
  (4) a trace hook after the learning attempt's p_of call (records the overload of every practice attempt; reads
      only, writes no state)
Defaults make the scratch module world.py; an identity check (N0 on seeds 0-9 against rig1.json, |diff| < 1e-12 on
both keys, for F1 at RHO 0 and F2 off) runs first and a mismatch stops the script.

Scope: the harness exercises only the composite unit (no short items, help_ok False, no chunk route), so F1 is
written on the composite update only and F2's chunk-route and hint branches are inactive here; a staged version would
have to decide the short-item halving and those branches.

Reads no corpus and no real data; nothing unpublished. Simulator seeds: spent only, 0-9 (the harness asserts
0-31). nice 19, at most 3 workers.
    nice -n 19 python3 traces/cogload_rig1/cogload_forms.py --rig0
    nice -n 19 python3 traces/cogload_rig1/cogload_forms.py --rig1 --workers 3
"""
from __future__ import annotations

import argparse
import json
import sys
import types
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent.parent
OUT = HERE / "forms"
SEEDS = range(10)

SUBS = [
    ("mult = np.where(assist[m][:, None] & automated, 0.5, 1.0)",
     "mult = np.where(assist[m][:, None] & automated, FORMS_RED_STEP, 1.0) * "
     "np.where(assist[m][:, None], 1.0 - FORMS_RHO * np.clip(th / Lm, 0.0, 1.0), 1.0)"),
    ("    n_un = n_un + (w.item_ext[item] if EXT_ALL_ROUTES else np.where(route, 0, w.item_ext[item]))",
     "    _f2_inner = n_un.copy()\n"
     "    _f2_ncov = np.where(is_short, 1, FORMS_NCOMP(w)[np.maximum(e_comp, 0)]) * ~route\n"
     "    n_un = n_un + (w.item_ext[item] if EXT_ALL_ROUTES else np.where(route, 0, w.item_ext[item]))"),
    ("over = np.maximum(0.0, np.where(assist, np.maximum(0, un - 2), un) + 0.3 * n_auto - cap)",
     "over = np.maximum(0.0, np.where(assist, np.where(FORMS_F2, FORMS_KAPPA * _f2_ncov + np.maximum(0, un - _f2_inner), "
     "np.maximum(0, un - 2)), un) + 0.3 * n_auto - cap)"),
    ("    p, overload, q_rec = p_of(np.where(hinted, np.maximum(0, n_un - HINT_REMOVES), n_un), HINT_BOOST * hinted)",
     "    p, overload, q_rec = p_of(np.where(hinted, np.maximum(0, n_un - HINT_REMOVES), n_un), HINT_BOOST * hinted)\n"
     "    if FORMS_TRACE is not None and learn:\n"
     "        FORMS_TRACE.append(np.asarray(overload, float).copy())"),
]
TAIL = """
FORMS_RED_STEP = 0.5
FORMS_RHO = 0.0
FORMS_F2 = False
FORMS_KAPPA = 1.0
FORMS_TRACE = None
_FORMS_NC = {}
def FORMS_NCOMP(w):
    key = id(w.hyper)
    if key not in _FORMS_NC:
        _FORMS_NC[key] = np.array([len(c) for _, c in w.hyper])
    return _FORMS_NC[key]
"""


def _install_scratch_world():
    sys.path.insert(0, str(MODEL))
    src = (MODEL / "world.py").read_text()
    for old, new in SUBS:
        assert src.count(old) == 1, f"substitution anchor not found exactly once in world.py: {old[:60]}"
        src = src.replace(old, new)
    src += TAIL
    mod = types.ModuleType("world")
    mod.__file__ = str(MODEL / "world.py")
    sys.modules["world"] = mod
    exec(compile(src, str(MODEL / "world.py"), "exec"), mod.__dict__)
    sys.path.insert(0, str(HERE))
    import cogload_rig1 as R  # noqa: E402  (imports the scratch `world`)
    return R


R = _install_scratch_world()
W = R.W
BAND_NOV, BAND_EXP = R.BAND_NOV, R.BAND_EXP
NULL = {"GAMMA_L": 0.0, "GAMMA_R": 0.0}
RHOS = (0.25, 0.5, 0.75, 1.0)
KAPPAS = (0.5, 1.0, 2.0)


def F1(rho, **extra):
    return {"FORMS_RHO": rho, **extra}


def F1r(rho, **extra):
    return {"FORMS_RHO": rho, "FORMS_RED_STEP": 1.0, **extra}


def F2(kappa, **extra):
    return {"FORMS_F2": True, "FORMS_KAPPA": kappa, **extra}


# ------------------------------------------------------------------------------------------------ rig 1

def _job(args):
    seed, consts = args
    W.FORMS_TRACE = []
    try:
        r = R.run_world(seed, consts=consts, return_arrays=True)
    finally:
        tr, W.FORMS_TRACE = W.FORMS_TRACE, None
    pre, post, assist = r.pop("_arrays")
    over = np.vstack(tr)  # practice attempts x learners
    hi = pre >= np.quantile(pre, 2 / 3)
    lo = pre <= np.quantile(pre, 1 / 3)
    r["top_assisted_overload_share"] = float((over[:, hi & assist] > 1e-9).mean())
    r["top_assisted_overload_mean"] = float(over[:, hi & assist].mean())
    r["top_unassisted_overload_mean"] = float(over[:, hi & ~assist].mean())
    r["bottom_assisted_overload_mean"] = float(over[:, lo & assist].mean())
    r["bottom_unassisted_overload_mean"] = float(over[:, lo & ~assist].mean())
    return r


KEYS = ("P4_novice", "P4_expert", "gain_assisted_minus_not_novice", "gain_assisted_minus_not_expert", "pre_mean",
        "top_assisted_overload_share", "top_assisted_overload_mean", "top_unassisted_overload_mean",
        "bottom_assisted_overload_mean", "bottom_unassisted_overload_mean")


def run(pool, consts):
    rows = list(pool.map(_job, [(s, consts) for s in SEEDS]))
    out = {}
    for k in KEYS:
        v = np.array([r[k] for r in rows])
        out[k] = {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "values": [float(x) for x in v]}
    return out


def inside(m, b):
    return b[0] <= m <= b[1]


def clean(s, b):
    return inside(s["mean"], b) and min(s["mean"] - b[0], b[1] - s["mean"]) >= s["sd"]


def setting_reading(w, nulls):
    nov, ex = w["P4_novice"], w["P4_expert"]
    parts = []
    for name, s, b in (("P4_novice", nov, BAND_NOV), ("P4_expert", ex, BAND_EXP)):
        if not inside(s["mean"], b):
            parts.append(f"{name} {'above' if s['mean'] > b[1] else 'below'} band")
    null_passes = any(inside(n["P4_novice"]["mean"], BAND_NOV) and inside(n["P4_expert"]["mean"], BAND_EXP)
                      for n in nulls)
    if null_passes:
        r = "NULL PASSES: NOT DISCRIMINATING"
    elif not parts:
        r = "IN BOTH BANDS (clean)" if clean(nov, BAND_NOV) and clean(ex, BAND_EXP) else "IN BOTH BANDS (EDGE)"
    else:
        r = "; ".join(parts)
    novice = ("NOVICE HOLDS (clean)" if clean(nov, BAND_NOV) else "NOVICE HOLDS (EDGE)" if inside(nov["mean"], BAND_NOV)
              else "NOVICE ABOVE BAND" if nov["mean"] > BAND_NOV[1] else "NOVICE BELOW BAND")
    return r, novice


def gain_form_verdict(name, grid, settings):
    """F1 / F1r rule (prior file): SUPPORTED > EDGE ONLY > REFUTED > TOO WEAK > NOT SUPPORTED; settings ascending."""
    rd = [grid[s]["reading"] for s in settings]
    if any(r == "IN BOTH BANDS (clean)" for r in rd):
        best = [s for s, r in zip(settings, rd) if r == "IN BOTH BANDS (clean)"]
        return f"{name} SUPPORTED: CANDIDATE FOR STAGING (at {', '.join(best)})"
    if any(r == "IN BOTH BANDS (EDGE)" for r in rd):
        return f"{name} REACHES AT EDGE ONLY: form sign"
    ex = [grid[s]["P4_expert"]["mean"] for s in settings]
    nv = [grid[s]["P4_novice"]["mean"] for s in settings]
    iE = next((i for i, v in enumerate(ex) if v <= BAND_EXP[1]), None)
    iN = next((i for i, v in enumerate(nv) if v < BAND_NOV[0]), None)
    if iN is not None and (iE is None or iN <= iE):
        return f"{name} REFUTED: P4_novice falls below N at or before the first setting where P4_expert reaches N"
    if iE is None and iN is None:
        return f"{name} TOO WEAK ON GRID: P4_expert never reaches N and P4_novice never drops below N"
    return f"{name} NOT SUPPORTED: no setting in both bands"


def f2_verdict(grid, settings):
    rd = [grid[s]["reading"] for s in settings]
    if any(r == "IN BOTH BANDS (clean)" for r in rd):
        best = [s for s, r in zip(settings, rd) if r == "IN BOTH BANDS (clean)"]
        return f"F2 SUPPORTED: CANDIDATE FOR STAGING (at {', '.join(best)})"
    if any(r == "IN BOTH BANDS (EDGE)" for r in rd):
        return "F2 REACHES AT EDGE ONLY: form sign"
    if all(grid[s]["top_assisted_overload_share"]["mean"] < 0.01 for s in settings):
        return "F2 REFUTED: the top third's assisted overload stays 0 at every KAPPA"
    return "F2 NOT SUPPORTED: assisted overload reaches the top third but no KAPPA puts both keys in band"


def identity(pool):
    ref = json.loads((HERE / "rig1.json").read_text())["worlds"]["N0_base"]
    out = {}
    for name, c in (("F1_rho0", F1(0.0)), ("F2_off", {"FORMS_F2": False, "FORMS_KAPPA": 2.0})):
        got = run(pool, c)
        diffs = {k: abs(got[k]["mean"] - ref[k]["mean"]) for k in ("P4_novice", "P4_expert")}
        out[name] = {"P4_novice": got["P4_novice"]["mean"], "P4_expert": got["P4_expert"]["mean"], "absdiff": diffs,
                     "identical": all(d < 1e-12 for d in diffs.values()), "world": got}
        print("identity", name, {k: round(v, 4) for k, v in diffs.items()}, flush=True)
    return out


def rig1(pool):
    out = {"seeds": list(SEEDS), "bands": {"P4_novice": BAND_NOV, "P4_expert": BAND_EXP}}
    out["identity"] = ident = identity(pool)
    if not all(v["identical"] for v in ident.values()):
        out["verdict"] = "INSTRUMENT FAILED (identity)"
        return out
    base = ident["F1_rho0"]["world"]
    n1 = run(pool, dict(NULL))
    out["N0_base"], out["N1_null_form_off"] = base, n1
    forms = {}
    for fname, maker, vals, label in (("F1", F1, RHOS, "RHO"), ("F1r", F1r, RHOS, "RHO"), ("F2", F2, KAPPAS, "KAPPA")):
        grid, names = {}, []
        for v in vals:
            s = f"{label}={v}"
            names.append(s)
            wv = run(pool, maker(v))
            nf = run(pool, maker(v, **NULL))
            wv["null_form_on"] = {k: nf[k] for k in ("P4_novice", "P4_expert")}
            wv["reading"], wv["novice_rule"] = setting_reading(wv, [n1, nf])
            if fname == "F2":
                wv["N2_GAMMA_R0"] = {k: v_ for k, v_ in run(pool, maker(v, GAMMA_R=0.0)).items()
                                     if k in ("P4_novice", "P4_expert", "gain_assisted_minus_not_expert")}
                wv["N3_GAMMA_L0"] = {k: v_ for k, v_ in run(pool, maker(v, GAMMA_L=0.0)).items()
                                     if k in ("P4_novice", "P4_expert", "gain_assisted_minus_not_expert")}
            grid[s] = wv
            print(fname, s, round(wv["P4_novice"]["mean"], 3), round(wv["P4_novice"]["sd"], 3),
                  round(wv["P4_expert"]["mean"], 3), round(wv["P4_expert"]["sd"], 3), wv["reading"], wv["novice_rule"],
                  flush=True)
        if fname in ("F1", "F1r"):
            verdict = gain_form_verdict(fname, grid, names)
        else:
            verdict = f2_verdict(grid, names)
        forms[fname] = {"settings": grid, "verdict": verdict}
        print(verdict, flush=True)
        (OUT / "rig1-partial.json").write_text(json.dumps({**out, "forms": forms}, indent=1))
    # F2 N3 identity with the base N3 (rig-0 prediction: with GAMMA_L 0, F2 acts only through the practice response,
    # which on the composite unit feeds nothing the harness keeps)
    n3 = run(pool, {"GAMMA_L": 0.0})
    out["N3_base"] = {k: n3[k] for k in ("P4_novice", "P4_expert")}
    forms["F2"]["N3_equals_base_N3"] = all(
        abs(forms["F2"]["settings"][s]["N3_GAMMA_L0"][k]["mean"] - n3[k]["mean"]) < 1e-9
        for s in forms["F2"]["settings"] for k in ("P4_novice", "P4_expert"))
    out["forms"] = forms
    return out


# ------------------------------------------------------------------------------------------------ rig 0

def rig0():
    """Arithmetic screen, no simulated learner: the one-step log ratio of assisted to unassisted gain on the unit,
    R = GAMMA_L (over_u - over_a) + ln(mult), per form and setting, over the planted knowledge distribution of the
    harness (frac0 = sigmoid(-.3 + 1.6 z + .4 e), both components), capacity 3.375 + .8 b (day 270, b ~ N(0, 1)) and
    the item's extraneous elements x in {0, 1, 2} with EXT_PROBS. Terciles by mean frac0 (the pre-probe's proxy;
    r .80 in the audit). Headroom (1 - theta/L) is common to both arms at equal frac and cancels."""
    rng = np.random.default_rng(20261106)
    n = 200_000
    z = rng.normal(size=n)
    f = 1 / (1 + np.exp(-(-0.3 + 1.6 * z[:, None] + 0.4 * rng.normal(size=(n, 2)))))
    c = 3.0 + 0.8 * rng.normal(size=n) + W.CAP_GROWTH * 270 / 180
    x = rng.choice(3, size=n, p=W.EXT_PROBS)
    th = W.auto_at(W.ROLE_AUTO_LOAD)
    auto = f > th
    inner = np.where(auto, 0, 1 + W.E_INNER * np.maximum(0, 1 - f)).sum(1)
    n_auto = auto.sum(1)
    over_u = np.maximum(0, inner + x + 0.3 * n_auto - c)
    fm = f.mean(1)
    lo, hi = np.quantile(fm, [1 / 3, 2 / 3])
    bot, top = fm <= lo, fm >= hi

    def R_of(over_a, mult):  # mult per component; the unit's gain is the mean over its two components
        return W.GAMMA_L * (over_u - over_a) + np.log(np.maximum(mult.mean(1), 1e-12))

    base_over_a = np.maximum(0, np.maximum(0, inner + x - 2) + 0.3 * n_auto - c)
    step = np.where(auto, 0.5, 1.0)
    out = {"inputs": {"n_draws": n, "automation_threshold": th, "GAMMA_L": W.GAMMA_L, "E_INNER": W.E_INNER,
                      "EXT_PROBS": list(W.EXT_PROBS), "top_third_mean_frac0": float(fm[top].mean()),
                      "bottom_third_mean_frac0": float(fm[bot].mean()),
                      "top_third_share_components_automated": float(auto[top].mean())},
           "settings": {}}
    Rb = R_of(base_over_a, step)

    def summ(Rs):
        return {"E_R_bottom": float(Rs[bot].mean()), "E_R_top": float(Rs[top].mean()),
                "share_top_R_negative": float((Rs[top] < 0).mean()),
                "share_bottom_R_positive": float((Rs[bot] > 0).mean()),
                "E_gain_ratio_bottom": float(np.exp(Rs[bot]).mean()), "E_gain_ratio_top": float(np.exp(Rs[top]).mean())}
    out["settings"]["base"] = summ(Rb)
    cases = {}
    for r in RHOS:
        cases[f"F1 RHO={r}"] = R_of(base_over_a, step * (1 - r * f))
        cases[f"F1r RHO={r}"] = R_of(base_over_a, 1 - r * f)
    for k in KAPPAS:
        over_a = np.maximum(0, k * 2 + x + 0.3 * n_auto - c)
        cases[f"F2 KAPPA={k}"] = R_of(over_a, step)
    # the rival "extraneous load as task design (paid by experts too)": +1 extraneous element in BOTH arms
    over_u1 = np.maximum(0, inner + x + 1 + 0.3 * n_auto - c)
    Rr = W.GAMMA_L * (over_u1 - np.maximum(0, np.maximum(0, inner + x + 1 - 2) + 0.3 * n_auto - c)) + np.log(step.mean(1))
    out["rival_task_design_plus1_both_arms"] = {**summ(Rr), "E_R_top_minus_base": float(Rr[top].mean() - Rb[top].mean())}
    for name, Rs in cases.items():
        s = summ(Rs)
        s["retired_no_stronger_than_current"] = bool(np.all(Rs >= Rb - 1e-12))
        s["stronger_cost_for_top_than_base"] = s["E_R_top"] < out["settings"]["base"]["E_R_top"]
        s["passes"] = (not s["retired_no_stronger_than_current"]) and s["E_R_bottom"] > 0 and s["stronger_cost_for_top_than_base"]
        s["predicts_reversal_sign"] = s["E_R_bottom"] > 0 and s["E_R_top"] < 0
        out["settings"][name] = s
    # F2 pivot: the relief own load - KAPPA per component turns negative past frac = 1 - (KAPPA - 1) / E_INNER
    out["F2_pivot_frac"] = {f"KAPPA={k}": float(1 - (k - 1) / W.E_INNER) for k in KAPPAS}
    for form in ("F1", "F1r", "F2"):
        ss = {k: v for k, v in out["settings"].items() if k.startswith(form + " ")}
        out[f"{form}_verdict"] = ("PASS (go to rig 1)" if any(v["passes"] for v in ss.values())
                                  else "RETIRE: no setting stronger than the current form with the novice benefit kept")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--rig0", action="store_true")
    ap.add_argument("--rig1", action="store_true")
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args(argv)
    assert a.workers <= 3
    OUT.mkdir(exist_ok=True)
    if a.rig0:
        r = rig0()
        (OUT / "rig0.json").write_text(json.dumps(r, indent=1))
        for k, v in r["settings"].items():
            print(k, {m: (round(x, 3) if isinstance(x, float) else x) for m, x in v.items()})
        print({k: v for k, v in r.items() if k.endswith("verdict") or k == "F2_pivot_frac"})
        print("rival", {m: round(x, 3) for m, x in r["rival_task_design_plus1_both_arms"].items()})
    if a.rig1:
        with ProcessPoolExecutor(a.workers) as pool:
            r = rig1(pool)
        (OUT / "rig1.json").write_text(json.dumps(r, indent=1))
        (OUT / "rig1-partial.json").unlink(missing_ok=True)
        print({k: v.get("verdict") for k, v in r.get("forms", {}).items()}, r.get("verdict"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
