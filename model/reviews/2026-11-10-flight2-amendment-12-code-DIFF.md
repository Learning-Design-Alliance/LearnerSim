# Flight 2 Amendment 12: proposed code diff (NOT APPLIED)

**Status: PROPOSED, NOT APPLIED, NOT RUN, NOT CODE-CHECKED.** Written 10 Nov 2026 with
[`reviews/2026-11-10-flight2-amendment-12-DRAFT.md`](2026-11-10-flight2-amendment-12-DRAFT.md) (A12.8). No pinned file was edited: `flight2.py` and
`score_flight2.py` are in `flight2.PINNED`, and `flight2_e3worlds.py` does not exist yet. The hunks below are written
against the A11 pins (`flight2.py` …, `score_flight2.py` …). They are the shape of the change, precise
where the rule's meaning lives (the worlds, the clauses, the gate lines) and summarised where the change is mechanical
(docstrings, self-test plumbing). The code checker checks the applied code, not this file.

**Order (A12.5 proposal 1).** The floor-first screen runs before this diff is applied, through an unpinned script
(sketched in section 4) that imports pinned code read-only. The diff is applied only if half A and bridge06 read
`E3 NULL RULE V2: PASS` on the screen.

**Files touched:** `flight2_e3worlds.py` (new, pinned), `flight2.py`, `score_flight2.py`. **Not touched:**
`flight2_floor.py` and every other `FLOOR_FILES` file, every `H0_FILES` file, the E3 path (`preflight2.py`,
`estimator.py`, `gstate.py`, `fstep.py`, `calibrate.py`, `engine.py`, `tstate.py`, `irt_guess.py`), the spread runner,
`flight2_rivals.py`, `flight2_decomp.py`, `flight2_blrplus.py`, `flight2_secondary.py`.

## 1. New file `flight2_e3worlds.py`

```python
"""Flight 2 Amendment 12 (A12.2): the 15 E3-only null worlds of E3's null rule version 2, and the rule's arithmetic.

Worlds (planted outcomes only; read the frame's non-outcome fields: learner, item, combination, opportunity, item row
counts). Each is built from reflight_floor_v3_rehearsal.truth's draws for the same seed:
  slopes_twin   s2001-s2005  the slopes world's draws (alpha, delta, Lu, Mc, then the uniforms), Lu and Mc unused, one
                             shared slope .3. Copied from diag/g6_slopes_offset.py:truth_variant (mode "none");
                             selftest: bit-equal to it, and mode "full" bit-equal to truth(df, "slopes", seed).
  itemfreq_twin s3001-s3005  truth(df, "plain", seed): the itemfreq branch of truth makes no draw, so it shares alpha,
                             delta and the uniforms with truth(df, "itemfreq", seed). Selftest: the shared draws.
  itemfreq_real s3001-s3005  truth's itemfreq construction at half A's measured gradient: delta = -K z + sqrt(1 - K^2) e,
                             K = 0.110 (s4: .0568 / .2586 = .2195, times the registered 0.5; rounded once).
Judged (30): plain 10, slopes_twin 5, itemfreq_twin 5, slopes 5, itemfreq_real 5. Disclosed (5): itemfreq.
No corpus is opened here; the caller passes the frame (a spent cache in G6, half B's run cache only after RUN-OPEN)."""
import numpy as np

ITEMFREQ_REAL_K = 0.110
SLOPE_SEEDS = (2001, 2002, 2003, 2004, 2005)      # = flight2_floor.SLOPE_SEEDS (asserted in selftest)
ITEM_SEEDS = (3001, 3002, 3003, 3004, 3005)       # = flight2_floor.ITEM_SEEDS (asserted in selftest)
E3_ONLY = ([("slopes_twin", f"s{s}", s) for s in SLOPE_SEEDS] + [("itemfreq_twin", f"s{s}", s) for s in ITEM_SEEDS]
           + [("itemfreq_real", f"s{s}", s) for s in ITEM_SEEDS])
PLAIN_TYPE = ("plain", "slopes_twin", "itemfreq_twin")
JUDGED = PLAIN_TYPE + ("slopes", "itemfreq_real")
DISCLOSED = ("itemfreq",)
PAIRS = {"slopes": "slopes_twin", "itemfreq_real": "itemfreq_twin", "itemfreq": "itemfreq_twin"}
EDGE, FAM_EDGE, MAX_EXCL_30, MAX_INVALID = 0.005, 0.0025, 4, 1


def planted(df, family, seed, R):
    """(y, p_true) for an E3-only world. R = reflight_floor_v3_rehearsal, bound through flight2_floor.libs()."""
    if family == "itemfreq_twin":
        return R.truth(df, "plain", seed)
    rng = np.random.default_rng(seed)
    nl, I = int(df.user_id.max()) + 1, int(df.item_id.max()) + 1
    u, i, c = df.user_id.values, df.item_id.values, df.combo.values
    alpha = rng.normal(0, 1, nl)
    delta = rng.normal(0, 1, I)
    slope = 0.3
    if family == "slopes_twin":
        rng.normal(0, 0.5, nl)                                # Lu, drawn and not used (truth's order)
        rng.normal(0, 0.5, int(c.max()) + 1)                  # Mc, drawn and not used
    elif family == "itemfreq_real":
        lc = np.log(np.maximum(np.bincount(i, minlength=I), 1).astype(float))
        z = (lc - lc.mean()) / lc.std()
        delta = -ITEMFREQ_REAL_K * z + np.sqrt(1 - ITEMFREQ_REAL_K ** 2) * delta
    else:
        raise ValueError(family)
    pt = 1 / (1 + np.exp(-(alpha[u] - delta[i] + slope * np.log1p(df.opp.values))))
    y = (rng.random(len(df)) < pt).astype(np.int32)
    return y, pt


def world_sha(y, pt) -> str:
    import hashlib
    return hashlib.sha256(np.ascontiguousarray(y).tobytes() + np.ascontiguousarray(pt).tobytes()).hexdigest()


def clauses_v2(W, valid):
    """A12.2 (e). W: per world {family, world, seed, T, ci, covers0, boot_se, systematic} on one set; valid: {(family,
    world): bool}. Returns the set's clause values. Pure arithmetic; e3_null_rule calls it per set."""
    ...  # validity count over JUDGED; pooled t-CI (k - 1 df) over valid judged; CIs excluding 0 <= 4;
         # plain-type mean over valid PLAIN_TYPE; paired means over seeds with both members valid, with t-CIs (t 4 df
         # at 5 pairs); the disclosed itemfreq block (mean, paired, clipped shares). Every value unrounded.


def selftest(df, R, FL, diag_truth_variant=None) -> dict:
    """Bit-for-bit checks on a spent frame: slopes_twin == diag truth_variant 'none' (when the diag module is passed);
    the same draws in mode 'full' == R.truth(df, 'slopes', s); itemfreq_twin shares alpha, delta, uniforms with
    R.truth(df, 'itemfreq', s) (y equal wherever the two p_true straddle no uniform); itemfreq_real at K = 0 equals
    itemfreq_twin; the seeds equal flight2_floor's; no outcome column is read (the frame passed with `correct` removed)."""
    ...
```

## 2. `flight2.py`

```diff
@@ NEW_FILES
              "model/flight2_blrplus.py",            # Amendment 9: Best-LR+
+             "model/flight2_e3worlds.py",           # Amendment 12 (A12.2): E3's null worlds v2
@@ def null_worlds():
 def null_worlds():
     import flight2_floor as FL
     return [(f, n) for f, n, _ in FL.world_list()]
+
+
+def e3_null_worlds():
+    """A12.2 (d): E3's 35 null worlds: Best-LR's 20 (unchanged, null_worlds()) and the 15 E3-only worlds."""
+    import flight2_e3worlds as E3W
+    return null_worlds() + [(f, n) for f, n, _ in E3W.E3_ONLY]
@@ def job_list(P=None) -> list:
-    j += [f"e3null:{fam}:{n}:{f}" for fam, n in null_worlds() for f in FOLDS]
+    j += [f"e3null:{fam}:{n}:{f}" for fam, n in e3_null_worlds() for f in FOLDS]   # A12.2: 35 worlds
@@ def g6(corpus, workers):
-    left = pool(P, [f"e3null:{fam}:{n}:{f}" for fam, n in null_worlds() for f in FOLDS], workers)
+    left = pool(P, [f"e3null:{fam}:{n}:{f}" for fam, n in e3_null_worlds() for f in FOLDS], workers)
@@ def _null_y(df, fam, name):
 def _null_y(df, fam, name):
     import flight2_floor as FL
+    import flight2_e3worlds as E3W
+    if fam in {f for f, _, _ in E3W.E3_ONLY}:             # A12.2 (d): planted on this frame, E3 only
+        seed = {(f, n): s for f, n, s in E3W.E3_ONLY}[(fam, name)]
+        _, R, _, _ = FL.libs()
+        y, pt = E3W.planted(df, fam, seed, R)
+        return y, pt, None
     seed = dict((n, s) for f, n, s in FL.all_worlds())[name]
     return FL.planted(df, fam, name, seed)
```

Note for the checker: `_null_y`'s registered path keys the seed by `name` alone (`dict((n, s) ...)`). The E3-only worlds
reuse the names `s2001`-`s2005` and `s3001`-`s3005`, so they must be resolved by `(family, name)` before that line, as
above, and never fall through to it.

```diff
@@ def job_e3(P, variant, fold, null=None, gap_term=GAP_FORM, stem_override=None):
     else:
-        y, stem, arms = _null_y(df, *null)[0], f"e3null-{null[0]}-{null[1]}-f{fold}", False
+        y, pt_null, _ = _null_y(df, *null)
+        stem, arms = f"e3null-{null[0]}-{null[1]}-f{fold}", False
+        import flight2_e3worlds as E3W
+        world_sha = E3W.world_sha(y, pt_null)              # A12.2 (d): the scorer re-plants and compares
@@     rec = {"job": stem, ...
+           "world_sha256": world_sha if null is not None else None,
@@ def g6_ok(reg_text: str):
-        ok, why = record_ok(fp, "E3 NULL RULE: PASS")
-        if not ok:
-            return False, why
+        acc = last_line(reg_text, f"G6 {c} accepted:")    # A12.2: a version-2 FAIL accepted by David only
+        ok, why = record_ok(fp, "E3 NULL RULE V2: PASS")
+        if not ok and acc:
+            ok_d, why_d = decision_exists(acc.strip())
+            if not ok_d or not why_d.endswith("by human:david"):
+                return False, f"G6 {c} accepted names {acc!r}: {why_d if not ok_d else 'not decided by human:david'}"
+            ok, why = record_ok(fp, "E3 NULL RULE V2: FAIL: ", exact=False)
+            if ok:
+                ok, why = first_added_unchanged(fp)       # the committed FAIL as first added (new helper, below)
+            why = f"{why}; accepted by {acc.strip()}"
+        if not ok:
+            return False, why
@@ def g7_ok():
-def g7_ok():
-    ok, why = record_ok(G7_FILE, "Retention floor: PASS", exact=False)
-    if not ok:
-        return False, why
+G7_ACCEPTED = ("", "Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family")   # A12.1
+
+
+def g7_ok(reg_text: str = ""):
+    ok, why = record_ok(G7_FILE, "Retention floor: PASS", exact=False)
+    if not ok:
+        acc = (last_line(reg_text, "G7 assist17 accepted:") or "").strip()
+        if acc != G7_ACCEPTED[0]:
+            return False, why if not acc else f"G7 assist17 accepted names {acc!r}, not {G7_ACCEPTED[0]}"
+        ok_d, why_d = decision_exists(acc)
+        if not ok_d or not why_d.endswith("by human:david"):
+            return False, f"G7 assist17 accepted: {why_d if not ok_d else 'is not decided by human:david'}"
+        ok, why = record_ok(G7_FILE, G7_ACCEPTED[1])      # exact: the FAIL David accepted, and no other
+        if not ok:
+            return False, why
+        ok, why1 = first_added_unchanged(G7_FILE)
+        if not ok:
+            return False, why1
+        why = f"{why}; accepted by (human:david); {why1}"
     ok2, why2 = prior_first(G7_FILE, "prior-flight2-blr-assist17-*.json")
@@ def run_open(target: str = "halfB"):
-              ("G7", g7_ok()), ("G8", g8_ok()), ("G9", g9_ok()), ("G10", g10_ok(rt))]
+              ("G7", g7_ok(rt)), ("G8", g8_ok()), ("G9", g9_ok()), ("G10", g10_ok(rt))]
+
+
+def first_added_unchanged(fp: Path):
+    """(ok, why): the record equals the blob of the commit that first added it, and has no uncommitted change
+    (the same test the S-H1 sign file uses; added_blob_equal and _git from reflight.py)."""
+    ...
```

`decision_exists(..)` returns `"decision by human:david"` for a human decision and a different text for a delegated
one, so the `endswith("by human:david")` test refuses a delegated decision. The checker should confirm that, or replace
the test with an explicit read of `decided_by`.

**`--gate-selftest`, added refusals (on temporary texts and repositories, as now):** G7 line naming a decision not in the
log; naming an agent or delegated decision; naming a decision other than; a FAIL record with other clauses; a FAIL
record edited after first added; a FLOOR_FILES file changed. G6: a version-1 `E3 NULL RULE: PASS` record refused; a
version-2 FAIL with no accepted line refused; an accepted line naming an agent decision refused; an edited FAIL record
refused; a version-2 PASS accepted. And the `_null_y` resolution: every E3-only `(family, name)` plants from
`flight2_e3worlds`, and every registered world still plants from `flight2_floor` (bit-equal to the A11 path).

**Docstring:** G6 and G7 lines rewritten as A12.1 and A12.2 (e); the job list's "the 20 worlds" becomes 35.

## 3. `score_flight2.py`

```diff
@@ imports
 import flight2_blrplus as BP  # noqa: E402  (Amendment 9,: Best-LR+, secondary, report only)
+import flight2_e3worlds as E3W  # noqa: E402  (Amendment 12, A12.2: E3's null worlds and rule, version 2)
@@
+def e3_worlds(src, df, worlds):
+    """A12.2 (d): the registered 20 (Best-LR's worlds, `worlds`, as read and integrity-checked now) plus the 15 E3-only
+    worlds planted on this frame. Each E3-only world's sha256 must equal its e3null job records' world_sha256, every
+    fold, before any sealed E3 file is read; a mismatch raises IntegrityError (FLIGHT 2 NOT READ: INTEGRITY: ...)."""
+    _, R, _, _ = FL.libs()
+    out = list(worlds)
+    for fam, name, seed in E3W.E3_ONLY:
+        y, pt = E3W.planted(df, fam, seed, R)
+        sha = E3W.world_sha(y, pt)
+        bad = [k for k in F2.FOLDS if src.e3null_record(fam, name, k).get("world_sha256") != sha]
+        if bad:
+            raise IntegrityError(f"E3-only world {fam}:{name} differs from its jobs' planted world (folds {bad})")
+        out.append((fam, name, {"y": y, "p_true": pt, "seed": seed}))
+    return out
@@ def e3_null_rule(src, df, S, worlds):
-def e3_null_rule(src, df, S, worlds):
-    """s4.3b: E3 fitted on all 20 null worlds; ..."""
-    recs = {(f, n, k): src.e3null_record(f, n, k) for f, n, _ in worlds for k in F2.FOLDS}
-    bad = [f"{f}:{n}:f{k}" for (f, n, k), r in recs.items() if not SP2._c7(r)]
-    if bad:
-        return {"pass": False, "invalid_fits": bad, "string_clause": "invalid E3 null fit"}
+def e3_null_rule(src, df, S, worlds):
+    """A12.2 (e), version 2: E3 on 35 worlds (30 judged, 5 disclosed). Validity: at most one judged world with any
+    C7-invalid fold; invalid worlds out of every clause, pairs with an invalid member out of their paired mean.
+    N-centring (t-CI at k - 1 df inside +-.005, all rows and U); N-calibration (at most 4 of 30 CIs excluding 0, each
+    set); plain-type family mean, slopes paired and item frequency (real strength) paired, each inside +-.0025 on all
+    rows. The itemfreq stress family is computed and disclosed and enters no clause."""
+    recs = {(f, n, k): src.e3null_record(f, n, k) for f, n, _ in worlds for k in F2.FOLDS}
+    valid = {(f, n): all(SP2._c7(recs[(f, n, k)]) for k in F2.FOLDS) for f, n, _ in worlds}
+    clipped = {(f, n): [recs[(f, n, k)].get("clipped_share") for k in F2.FOLDS] for f, n, _ in worlds}
+    n_invalid = sum(not valid[(f, n)] for f, n, _ in worlds if f in E3W.JUDGED)
     out = {"sets": {}}
     for sname, mask in (("all", None), ("U", S["U"])):
         ctx = ctx_judged(df, mask)
         W = []
         for fam, name, z in worlds:
+            if not valid[(fam, name)]:
+                W.append({"family": fam, "world": name, "valid": False}); continue
             p = np.full(len(df), np.nan)
             ...                                            # as now: T, ci, boot_se, covers0, systematic
-        P = RR.pooled([w["T"] for w in W])
-        ...
-    out["pass"] = bool(a["N_centring"] and u["N_centring"] and a["N_calibration"] and u["N_calibration"] and a["family"])
+        out["sets"][sname] = E3W.clauses_v2(W, valid) | {"worlds": W}
+    a, u = out["sets"]["all"], out["sets"]["U"]
+    out["validity"] = {"invalid_judged_worlds": n_invalid, "pass": n_invalid <= E3W.MAX_INVALID,
+                       "invalid": [f"{f}:{n}" for (f, n), v in valid.items() if not v]}
+    out["stress_family_disclosed"] = a["stress"] | {"clipped_shares": {n: clipped[(f, n)] for f, n, _ in worlds
+                                                                      if f in E3W.DISCLOSED}}
+    out["pass"] = bool(out["validity"]["pass"] and a["N_centring"] and u["N_centring"] and a["N_calibration"]
+                       and u["N_calibration"] and a["plain_type"] and a["slopes_paired"] and a["itemfreq_real_paired"])
+    out["version"] = 2
     out["limit_m5"] = (...)                               # unchanged
     return out
@@ def core / reading, where E3's rule is called
-    e3n = e3_null_rule(src, df, S, worlds) if valid else {"pass": False, "note": "not computed: not a valid E3 run"}
+    e3n = (e3_null_rule(src, df, S, e3_worlds(src, df, worlds)) if valid
+           else {"pass": False, "note": "not computed: not a valid E3 run"})
@@ bias correction (report only; A12.2 (e))
-        bc = {s: {"E3": bias_corrected(rt[s]["E3"], e3n["sets"][s]["pooled"]),
+        bc = {s: {"E3": bias_corrected(rt[s]["E3"], e3n["sets"][s]["pooled"]),      # now the valid judged pool
+                  "E3 (registered 20 worlds)": guarded(lambda s=s: bias_corrected(rt[s]["E3"],
+                                                       registered20_pool(e3n, s)), err_nr),
                   "Best-LR": bias_corrected(rt[s]["Best-LR"], blr_null[s])} for s in ("U", "all")}
```

`per_bin` keeps `worlds` (the registered 20) and marks a bin `(includes invalid fits)` where an itemfreq fit was
invalid. `IntegrityError` from `e3_worlds` is caught where `integrity()` failures are, before any sealed E3 file is
opened, giving `FLIGHT 2 NOT READ: INTEGRITY: <message>`. The checker must confirm the sha check runs on integrity
records only (they are readable at any time) and that no sealed file is opened before it.

```diff
@@ def g6_record(corpus, e3n, cache_md5, commit, code):
-    if e3n.get("invalid_fits"):
-        fails.append("invalid E3 null fit")
-    else:
-        a, u = e3n["sets"]["all"], e3n["sets"]["U"]
-        for nm, ok in (("N-centring all rows", a["N_centring"]), ...
-                       ("family all rows", a["family"])):
+    a, u = e3n["sets"]["all"], e3n["sets"]["U"]
+    for nm, ok in (("validity", e3n["validity"]["pass"]),
+                   ("N-centring all rows", a["N_centring"]), ("N-centring U", u["N_centring"]),
+                   ("N-calibration all rows", a["N_calibration"]), ("N-calibration U", u["N_calibration"]),
+                   ("plain-type family", a["plain_type"]), ("slopes paired", a["slopes_paired"]),
+                   ("item frequency (real strength) paired", a["itemfreq_real_paired"])):
+        if not ok:
+            fails.append(nm)
@@
-    "rule": "flight 2 registration s4.3b (A1.8): E3's null rule as coded ... on the 20 null worlds ...",
+    "rule": "flight 2 registration s4.3b as amended (A12.2): E3's null rule version 2 as coded on 35 null worlds ...",
+    "stress_family_disclosed": stress_line(e3n),             # the A12.2 (e) 7 line, report only
@@
-            "verdict": "E3 NULL RULE: PASS" if not fails and e3n.get("pass") else
-                       "E3 NULL RULE: FAIL: " + (", ".join(fails) or "rule")}
+            "verdict": "E3 NULL RULE V2: PASS" if not fails and e3n.get("pass") else
+                       "E3 NULL RULE V2: FAIL: " + (", ".join(fails) or "rule")}
@@ def g6_score(corpus):
-    for fam, name in F2.null_worlds():
+    for fam, name in F2.null_worlds():                       # the registered 20, as now
         y, pt, _ = FL.planted(df, fam, name, seeds[name])
         worlds.append((fam, name, {"y": y, "p_true": pt}))
+    worlds = e3_worlds(G6Src(P), df, worlds)                # + the 15 E3-only worlds, sha-checked
-    stale = [... for fam, name in F2.null_worlds() for k in F2.FOLDS ...]
+    stale = [... for fam, name in F2.e3_null_worlds() for k in F2.FOLDS ...]
-    return 0 if rec["verdict"] == "E3 NULL RULE: PASS" else 1
+    return 0 if rec["verdict"] == "E3 NULL RULE V2: PASS" else 1
@@ def pass_wording(...)   (A12.3; guarded as every part of it already is)
+    misses = ("E3 flies with three known misses, flown as flagged gaps: it mis-places items with little calibration "
+              "data when difficulty depends on frequency (" + stress_line_or_not_read + "); it under-fits "
+              "item-by-learner learning slopes (paired offset on half B's structure " + hs_or_not_read + "); and on the "
+              "simulator its knowledge-state intervals are over-confident (80% coverage .54-.73, false mastery "
+              ".13-.30). The first pushes T toward a pass, the second toward a fail.")
+    ... "known_misses": misses, ...                          # also in pass_wording_fallback's shape (A11)
@@ def write_md(fp, res):
+    extra += f"\nKnown misses (A12.3): {res.get('known_misses_line', 'NOT READ (missing)')}\n"
+    extra += ("False mastery, read beside (A12.3): on the simulator the flown E3 claims mastery too often (false "
+              "mastery .13-.30 at P >= .95).\n")
-                  + "\nFull record: out/flight2-RESULT.json. work queue's held-out table records half B as spent by flight 2.\n")
+                  + "\nFull record: out/flight2-RESULT.json. holdout.yaml (algebra0607, part B) records half B as spent "
+                    "by flight 2.\n")
```

**Self-tests, added.** `--selftest-spent` and the dry reading run version 2 on the spent half-A fixture (35 worlds);
`--selftest-errors` raises in the stress disclosure and in the known-misses line and asserts the retention string is
unchanged; the grammar accepts the version-2 strings and the disclosure line; `e3_worlds` refuses a world whose sha
differs (a one-bit flip of y); `clauses_v2` against a hand computation on a fixed table, with one invalid judged world
(passes, pair dropped) and two (fails on validity).

## 4. The floor-first screen (unpinned; A12.5 proposal 1)

`diag/g6_v2_screen.py`, written and committed with its prior before it runs, imports pinned code read-only and edits
nothing pinned. For each spent corpus (half A, bridge06, assist17): plant the 15 E3-only worlds on the corpus's G6 cache
(through a copy of `flight2_e3worlds.planted`, the same text that will be pinned), fit E3 with `preflight2.run_e3`
exactly as `job_e3` does for a null job, read the 100 existing G6 fits from scratch, and compute `clauses_v2`. Output:
`out/audit/g6-v2-screen-<date>.md` and `.json`, verdict per corpus `SCREEN V2: PASS` or `SCREEN V2: FAIL: <clauses>`,
never `E3 NULL RULE V2`. It refuses any cache under half B's folder (through `flight2.g6_cache`). About 20 core-hours,
local, nice 19.

## 5. What the code checker must check

1. The twins and the real-strength worlds are built exactly as A12.2 (d) says (bit-for-bit tests against
   `diag/g6_slopes_offset.truth_variant` and `reflight_floor_v3_rehearsal.truth`), and the screen's copy is the pinned
   text.
2. `planted` reads no outcome column; the self-test passes it a frame with `correct` removed.
3. `_null_y` resolves E3-only worlds by `(family, name)` and never by `name` alone; the registered worlds' y is
   unchanged bit for bit.
4. `world_sha256` is written by every `e3null` job and checked by the scorer before any sealed file opens.
5. `e3_null_rule` version 2 and `clauses_v2` implement A12.2 (e) exactly, including pair exclusion and the t degrees of
   freedom; the stress family reaches no clause and no string of the primary.
6. `null_worlds()` still feeds every Best-LR use (floor in flight, U floor, Best-LR bias correction, per-bin).
7. `g6_ok` and `g7_ok` as A12.1 and A12.2 (e), with every refusal in `--gate-selftest`; a delegated decision is refused
   for both acceptance lines.
8. No file of `FLOOR_FILES`, `H0_FILES` or the E3 path changed; G9 and G7 still pass `at_code`; `closure()` is clean
   at 35 pins.
9. The retention string is decided before the disclosures run; each disclosure is guarded; `write_md` reads every new
   field with `.get` (A11's pattern).
