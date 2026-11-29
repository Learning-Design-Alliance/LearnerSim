# Flight 2 Amendment 12, revision 2: the E3 change (s30h1 + h1 + g2), proposed patch (NOT APPLIED)

**Status: PROPOSED, NOT APPLIED.** Written 13 Nov 2026 with [`reviews/2026-11-13-flight2-amendment-12-DRAFT.md`](2026-11-13-flight2-amendment-12-DRAFT.md)
(A12.3, A12.8). No pinned file was edited. The patch is written against the A11 pins: `estimator.py`...,
`preflight2.py`..., `flight2.py`.... It is a real unified diff (it passes `git apply --check` on main);
the same text is the working copy file `amend12/amendment12-e3-change.patch`. It covers the E3 change only. The G6
version-2 worlds and rule, the G7 line and the disclosures are revision 1's diff
(`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`), with A12.8's three edits; both apply together, in one code
check.

## 1. What the patch does

- `estimator.calibrate` gains three keyword options, all default off: `d_freq_n` (s30: 30), `gap_dose_free` (h1) and
  `gap_refit_ftol` (g2: 1e-10). Off, the function computes what the pinned one does and its `meta` gains no key.
- `_d_by_freq` (new) is `e3_trial4.freq_hook("s30")` written into the module: per format group, the registered (c, d);
  d_freq by `_profile_d_at` (new, `e3_dfix2._d_at`) at that c on rows of items with >= 30 stage 1-2 rows, or the
  registered d below `D_FREQ_MIN_ROWS = 200` such rows; items with >= 30 rows take d_freq. It runs where trial 4's hook
  ran: in both calibration rounds, right after `d = np.where(mc, dm, dc)`.
- `estimator.fit_gap` gains `dose_free` and `refit_ftol`, default off: `e3_dfix2.fit_gap_copy(free=True)` with its g2
  branch, written into the pinned function.
- `preflight2`: `E3_A12`, `CAL_KW_A12 = {**CAL_KW, **E3_A12}`; `run_e3(..., cal_kw=None)` (None is `CAL_KW`, as
  registered); `fitted["e3_a12"]` when present.
- `flight2.job_e3` passes `cal_kw=PF.CAL_KW_A12`; `flight2.job_e3spread` calibrates with `**PF.CAL_KW_A12`, so the
  spread arrays still reproduce the sealed e3-cur P.

## 2. The patch

```diff
--- a/studies/simulation/whole-model/estimator.py
+++ b/studies/simulation/whole-model/estimator.py
@@ -237,9 +237,51 @@
     return arg
 
 
+def _profile_d_at(L, y, sel, c, grid_d):
+    """_profile_cd's d at fixed c on rows `sel` (the same log likelihood, clipping and first-maximum tie order; e3_dfix2._d_at,
+    flight 2 Amendment 12)."""
+    best, arg = -np.inf, None
+    for d in grid_d:
+        if d <= c:
+            continue
+        P = np.clip(c + (d - c) * L, 1e-9, 1 - 1e-9)
+        ll = float((y * np.log(P) + (1 - y) * np.log(1 - P))[sel].sum())
+        if ll > best:
+            best, arg = ll, d
+    return arg
+
+
+D_FREQ_MIN_ROWS = 200                                      # fewer frequent-item rows in a format group: registered d
+
+
+def _d_by_freq(d, mc, at, eta, rd, cm, dm, cc, dc, n_min, calls):
+    """Flight 2 Amendment 12 (E3 trial 4's s30): per format group (MC rows, CR rows), c and the registered d as
+    _profile_cd chose them; d_freq = the profile's d at that c on the group's rows whose item has >= n_min stage 1-2
+    rows (fewer than D_FREQ_MIN_ROWS such rows: d_freq = the registered d). Items of the group with >= n_min rows take
+    d_freq; rarer items keep the registered d. Copied from e3_trial4.freq_hook (rule s30); every call recorded."""
+    I = len(d)
+    n_i = np.bincount(at.i, None, I)
+    L = sigmoid(eta)
+    rows_mc = mc[at.i]
+    d = np.asarray(d, float).copy()
+    for grp, items, cg, dg in ((rows_mc, mc, cm, dm), (~rows_mc, ~mc, cc, dc)):
+        if not grp.any():
+            continue
+        sel = grp & (n_i[at.i] >= n_min)
+        d_freq = _profile_d_at(L, at.y, sel, cg, GRID_D) if sel.sum() >= D_FREQ_MIN_ROWS else None
+        if d_freq is not None and d_freq != dg:
+            d = np.where(items, np.where(n_i >= n_min, d_freq, dg), d)
+        calls.append({"round": int(rd), "group": "MC" if items is mc else "CR", "rows": int(grp.sum()),
+                      "freq_rows": int(sel.sum()), "c": float(cg), "d_registered": float(dg),
+                      "d_freq": float(dg if d_freq is None else d_freq), "fallback": d_freq is None,
+                      "row_mean_d": float(d[at.i[grp]].mean())})
+    return d
+
+
 def calibrate(ob: Obs, item_comp: np.ndarray, item_mc: np.ndarray, K: int, log=print, refit_passes=2,
               decay_read=False, engine="fstep", first_encounter=0, mc_floor=None, ref_cr_only=False,
-              item_pool=None, item_unc=None, gap_term=None) -> Model:
+              item_pool=None, item_unc=None, gap_term=None, d_freq_n=None, gap_dose_free=False,
+              gap_refit_ftol=None) -> Model:
     """Fit items, the population prior and the rivals' parameters on the calibration cohort's answers. item_comp: the
     short items' component tag (-1 for a composite). The filter refit uses the same filter (decay_read) the claims
     will; engine "fstep" (the first build) requires single-component answers. E1 and E2 use single-component answers.
@@ -254,7 +296,12 @@
     gap_term: None (the default) adds nothing. "step+dose" adds the gap term (gap_offset; a separate study
     README.md): after each stage-3 item refit, its 10 parameters are refitted by maximum likelihood on the
     calibration rows with help == 0 ("step+dose@all": on all calibration rows), given the filter's predictive; items
-    are refitted on the offset predictive."""
+    are refitted on the offset predictive.
+    Flight 2 Amendment 12 (all three default off, and off the function is the registered one byte for byte):
+    d_freq_n (s30: 30) gives items with >= d_freq_n stage 1-2 rows the slip asymptote profiled on such items
+    (_d_by_freq), in both calibration rounds; gap_dose_free (h1) removes the gap term's dose increments' bounds at 0;
+    gap_refit_ftol (g2: 1e-10) refits a gap pass that stopped ABNORMAL from its own start at that ftol (fit_gap)."""
+    assert d_freq_n is None or (isinstance(d_freq_n, int) and d_freq_n > 0), d_freq_n
     assert item_unc in (None, "ab", "b", "marginal") and (item_unc is None or item_pool is not None), (item_unc, item_pool)
     at_all = Att(ob)
     # stages 1-2 on single-component answers (calibrate._scoring does not converge on composite items within its
@@ -265,6 +312,7 @@
     mc = item_mc.astype(bool)
     c = np.where(mc, 0.20, 0.0)
     d = np.full(I, 0.99)
+    d_freq_calls = []
     for rd in range(2):
         a, b, th, beta = GS.static_items(at, c, d, group, I, rounds=4, log=lambda *_: None)
         eta = a[at.i] * (th[at.l] + beta * at.x - b[at.i])
@@ -273,6 +321,8 @@
         cc, dc = _profile_cd(eta, at.y, ~rows_mc, CR_GRID_C, GRID_D)
         c = np.where(mc, cm, cc)
         d = np.where(mc, dm, dc)
+        if d_freq_n is not None:
+            d = _d_by_freq(d, mc, at, eta, rd, cm, dm, cc, dc, d_freq_n, d_freq_calls)
         log(f"  calibration round {rd + 1}: MC c {cm:.2f} d {dm:.2f}; CR c {cc:.2f} d {dc:.2f}; beta {beta:.3f}")
     rho = None
     if mc_floor is not None:
@@ -350,7 +400,8 @@
         if gap_term is not None:
             w_gap = np.ones(at.n, bool) if gap_term.endswith("@all") else at.ob.help == 0
             gap_theta, info = fit_gap(o["m"], o["v"], at.x, at.i, at.y, w_gap, a, b, c, d, beta,
-                                      gap_basis(o["gap_days"]), gap_theta)
+                                      gap_basis(o["gap_days"]), gap_theta, dose_free=gap_dose_free,
+                                      refit_ftol=gap_refit_ftol)
             gap_fits.append(info)
             log(f"  gap term pass {p + 1}: step {gap_theta[0]:+.3f}, g(28 d) {gap_at(gap_theta, 28.0):.3f}, "
                 f"converged {info['converged']}")
@@ -370,6 +421,9 @@
                     "ref_cr_only": bool(ref_cr_only)})
     if item_pool is not None:
         m.meta["item_pool"] = {"rule": item_pool[0], "s": float(item_pool[1]), **pool_fit}
+    if d_freq_n is not None or gap_dose_free or gap_refit_ftol is not None:     # Amendment 12; absent when all off
+        m.meta["e3_a12"] = {"d_freq_n": d_freq_n, "gap_dose_free": bool(gap_dose_free), "gap_refit_ftol": gap_refit_ftol,
+                            "d_by_freq": d_freq_calls}
     if gap_term is not None:
         m.meta["gap"] = gap_theta
         m.meta["gap_fit"] = {"term": gap_term, "theta": gap_theta.tolist(), "passes": gap_fits}
@@ -523,13 +577,17 @@
     return float(gap_offset(theta, np.array([float(days)]))[0])
 
 
-def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0):
+def fit_gap(m, v, x, it, y, w, a, b, c, d, beta, B, theta0, dose_free=False, refit_ftol=None):
     """Penalised maximum likelihood of the gap term's parameters given the filter's predictive m, v (state units):
     rows with w True; P = c + (d - c) sigmoid(a (m + beta x - B theta - b) / kappa). The summed log loss plus a
     N(0, GAP_PRIOR_SD^2) prior on each parameter, exact gradient, L-BFGS-B with the 9 dose increments bounded at 0 (the
     step is free). Only rows with a nonzero basis row carry likelihood. The prior (version 2, after rig 0a: when no
     return falls between 1 hour and 1 day, the step and the first two ramps are collinear and the unpenalised fit ran
-    to step -7.5, ramps +7.9) fixes that direction and is negligible where the data identify the term."""
+    to step -7.5, ramps +7.9) fixes that direction and is negligible where the data identify the term.
+    Flight 2 Amendment 12, both default off: dose_free (h1) leaves the dose increments unbounded; refit_ftol
+    (g2) re-runs a pass that stopped with success False and 'ABNORMAL' from theta0 at that ftol (objective,
+    gradient, bounds, gtol and maxiter unchanged) and reports that run's success as `converged`. Copied from
+    e3_dfix2.fit_gap_copy."""
     from scipy.optimize import minimize
     sel = np.flatnonzero(np.asarray(w, bool) & (B.any(1)))
     ai, bi, ci, di = a[it[sel]], b[it[sel]], c[it[sel]], d[it[sel]]
@@ -544,12 +602,20 @@
         dP = (di - ci) * L * (1 - L) * kk                    # dP / d(state); d state / d theta = -B
         r = (ys / P - (1 - ys) / (1 - P)) * dP
         return nll, Bs.T @ r + th / GAP_PRIOR_SD ** 2         # gradient of the penalised negative log likelihood
-    bounds = [(None, None)] + [(0.0, None)] * (B.shape[1] - 1)
+    bounds = [(None, None)] + [((None, None) if dose_free else (0.0, None))] * (B.shape[1] - 1)
     r = minimize(f, np.asarray(theta0, float), jac=True, method="L-BFGS-B", bounds=bounds,
                  options={"maxiter": 1000, "gtol": 1e-5, "ftol": 1e-14})
     g0 = np.abs(f(np.asarray(theta0, float))[1]).max()
-    return r.x, {"converged": bool(r.success), "nit": int(r.nit), "nll": float(r.fun), "rows": int(len(sel)),
-                 "grad0_max": float(g0), "message": str(r.message)}
+    info = {"converged": bool(r.success), "nit": int(r.nit), "nll": float(r.fun), "rows": int(len(sel)),
+            "grad0_max": float(g0), "message": str(r.message)}
+    if refit_ftol is not None and not info["converged"] and "ABNORMAL" in info["message"]:
+        r2 = minimize(f, np.asarray(theta0, float), jac=True, method="L-BFGS-B", bounds=bounds,
+                      options={"maxiter": 1000, "gtol": 1e-5, "ftol": refit_ftol})
+        info = {**info, "converged": bool(r2.success), "nit": int(r2.nit), "nll": float(r2.fun),
+                "message": str(r2.message), "g2": {"abnormal": {"nit": int(r.nit), "nll": float(r.fun)},
+                                                   "dtheta_vs_abnormal_max": float(np.abs(r2.x - r.x).max())}}
+        return r2.x, info
+    return r.x, info
 
 
 def _item_veff(unc, it, mu, v):
--- a/studies/simulation/whole-model/preflight2.py
+++ b/studies/simulation/whole-model/preflight2.py
@@ -110,6 +110,8 @@
 ITEM_POOL = ("eb", 1.0)                                    #; item_unc retired
 GAP_FORMS = (None, "step+dose", "step+dose@all")
 CAL_KW = dict(decay_read=True, engine="own", first_encounter=3, ref_cr_only=True)   # accept-, as flight 1
+E3_A12 = dict(d_freq_n=30, gap_dose_free=True, gap_refit_ftol=1e-10)   # flight 2 Amendment 12: s30 + h1 + g2
+CAL_KW_A12 = {**CAL_KW, **E3_A12}      # the E3 flight 2 flies; CAL_KW (the default of run_e3) is unchanged
 SIM_SEEDS = (0, 1, 2, 3, 4)                                # spent; counted seeds 77-81 only after the review
 SIM_SWITCHES = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,"
                 "GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,STATE_HL_SHORT=0.001")
@@ -187,11 +189,12 @@
 
 
 # ---------------------------------------------------------------- one E3 fit (flight 1's run_e3 with the bundle flags)
-def run_e3(df, y, te, gap_term, arms, variant="cur", gap_override=None):
+def run_e3(df, y, te, gap_term, arms, variant="cur", gap_override=None, cal_kw=None):
     """flight1_bridge06.run_e3's body with item_pool and gap_term. C7 (Amendment 1, M4): an error raised by the
     calibration or the filter, a gap-term pass whose optimiser reports `converged` False, more than 10% of the fold's
     test answers clipped, or a non-finite prediction makes the run invalid (`valid` False); invalid runs are recorded,
-    not retried."""
+    not retried. cal_kw: None (the default) calibrates with CAL_KW, as registered; flight 2 passes CAL_KW_A12
+    (Amendment 12)."""
     FB = flight1()
     DF = FB.DFm()
     DF.set_retention(variant)
@@ -206,7 +209,7 @@
     t0 = time.time()
     try:
         m = ES.calibrate(ob.subset(~te), item_comp, item_mc, K, log=lambda *a: None, item_pool=ITEM_POOL,
-                         gap_term=gap_term, **CAL_KW)
+                         gap_term=gap_term, **(CAL_KW if cal_kw is None else cal_kw))
         t_cal = time.time() - t0
         at = ES.Att(ob.subset(te))
         assert np.array_equal(at.ob.t, df.t.values[rws]) and np.array_equal(at.ob.l, df.user_id.values[rws])
@@ -232,6 +235,8 @@
     gf = m.meta.get("gap_fit")
     fitted = {"calibration_seconds": round(t_cal), "beta": m.beta, "item_pool": m.meta.get("item_pool"),
               "gap_fit": gf, "variant": variant}
+    if "e3_a12" in m.meta:                       # Amendment 12: the per-round d_freq record (absent under CAL_KW)
+        fitted["e3_a12"] = m.meta["e3_a12"]
     gconv = None if gf is None else [bool(q.get("converged")) for q in gf["passes"]]
     integ = {"n_test_rows": int(len(rws)), "clipped_share": o["clipped"] / max(len(rws), 1),
              "all_finite": bool(all(np.isfinite(v).all() for k, v in out.items() if k != "rows")),
--- a/studies/simulation/whole-model/flight2.py
+++ b/studies/simulation/whole-model/flight2.py
@@ -786,7 +786,7 @@
     else:
         y, stem, arms = _null_y(df, *null)[0], f"e3null-{null[0]}-{null[1]}-f{fold}", False
     t0 = time.time()
-    out, fitted, integ = PF.run_e3(df, y, te, gap_term, arms=arms, variant=variant)
+    out, fitted, integ = PF.run_e3(df, y, te, gap_term, arms=arms, variant=variant, cal_kw=PF.CAL_KW_A12)   # A12
     P["sealed"].mkdir(parents=True, exist_ok=True)
     if out is not None:
         if null is not None:
@@ -824,7 +824,7 @@
     stem = f"e3spread-f{fold}"
     try:
         m = ES.calibrate(ob.subset(~te), item_comp, item_mc, K, log=lambda *a: None, item_pool=PF.ITEM_POOL,
-                         gap_term=GAP_FORM, **PF.CAL_KW)
+                         gap_term=GAP_FORM, **PF.CAL_KW_A12)          # A12: the E3 job_e3 fits
         at = ES.Att(ob.subset(te))
         assert np.array_equal(at.ob.t, df.t.values[rws]) and np.array_equal(at.ob.l, users[rws])
         o = ES.run_filter(at, m, adf=True, decay_read=True, engine="own")
```

## 3. Checked before review: equivalence on a simulator world

`amend12/eqtest.py` (working copy), on SPARSE_ITEMS seed 0 OBS 0 (simulator only; no corpus), with the calibration
arguments captured from `estimator_recovery.run_partj` under the flown configuration (item pool eb 1, gap term
step+dose@all, accept-kwargs):

**RESULT PASS** (about 1.1 local core-hours, nice 19, one core).
- Off against the pinned `calibrate`: a, b, c, d, beta and the gap theta bitwise equal; `meta` has no `e3_a12` key.
- On (`d_freq_n=30, gap_dose_free=True, gap_refit_ftol=1e-10`) against trial 4's `install_variant("s30h1")` on the pinned module: a, b, c, d, beta and the gap theta bitwise equal.
- The test is not trivial: on this world s30 moves the CR asymptote of frequently seen items from the registered .97 to .99 in both rounds (1,388,122 of 1,593,527 CR rows on items with 30+ rows; MC stays .99), so the on-path differs from the registered fit in a, b, d, beta and the gap theta.
- **Not shown by this test:** whether g2's ABNORMAL refit branch ran (the test did not record the gap passes' messages). The code check judged that branch equal to the trial's by reading (`reviews/2026-11-13-flight2-amendment-12-code-check.md`); a self-test that forces an ABNORMAL stop is proposed for the applied code.

## 4. What the code checker must check

A12.10's code-checker list: revision 1's checks 1-9 (check 7 as amended) and checks 10-13.
