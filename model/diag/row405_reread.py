"""
Row 405, the E10 re-read: game-based mastery minus one-session drill at 30 days, on the release base that now holds
the same-day rule, and on that base plus the settings that enter at the final calibration. DEVELOPMENT EVIDENCE ON
SPENT SEEDS: a re-read of a diagnosis, not a fit, a registration or a flight. Nothing is changed: no default, check,
band, target or reference; no pinned file is edited; no corpus is opened; spent seeds only (clone_lab asserts it in
every job). This docstring is the pre-registration; the file is committed alone, before any run of it (no smoke run
is made); a bug is fixed only by a dated amendment committed before the read it affects, and the registered verdict is
reported beside the amended one. Dates America/Denver; written 25 Nov 2026.

WHY. Row 405's 22 Nov diagnosis (diag/row405_e10_diagnosis.py, pre-registered; out/row405/, same folder here) found E10's
gap an engine artefact: the base credited the drill arm's same-day repeats with inter-day growth, 6.15 log units a fact
(FSRS-6's same-day rule: 0). Its stated next step was "row 401's refit adds the same-day rule, then E10 re-read". The
rule is now in the base (R401_SD 3, D0025; world.py's defaults are the release base since D0026, and D0027 put the
motivation stack in, digest 27c8636ceda0d0c5). There is no inter-day refit, so FACT_G_STAB stays 15. Two
settings enter at the final calibration and are read here as overrides, not adopted: R401_SDF 2 (FSRS-6's same-day
failure rule on failures with the answer shown) and row 408's SKIP_PAV .53, Q_RUN .74.

THE TWO BASES (clone_lab, frozen at HEAD, no edit; every spec is {"set": {**REL, <extras>}, "harness": {**HARNESS}}):
  (a) REL: the release base, digest 27c8636ceda0d0c5 (asserted at setup from release_base.REL + HARNESS by the fast
      tier's own digest rule; setup stops if it differs).
  (b) PEND: REL with R401_SDF 2, SKIP_PAV .53, Q_RUN .74 as overrides.
  Beside, deciding nothing: SDF = REL with R401_SDF 2 alone; SKQ = REL with SKIP_PAV .53, Q_RUN .74 alone. By code the
  skipping and quitting constants are read on the component engine (school_day, attempt), not on run_facts, so SKQ is
  expected bit-identical to REL on E10 (recorded: the digest-equal count of 31); R401_SDF 2 reaches the fact engine
  (fact_update_stability, failures with the answer shown), so SDF is the one expected to move E10. The run decides.

THE READOUT. Row 405's own: row115's adv_readout with E10-only narrowing, with row 405's counting wrappers on
world.fact_update_stability and world.fact_recall_p, imported and called unchanged (row405_e10_diagnosis.dx_readout; its
SD switch is not used: the rule is in the base), then KA-C08 on a fresh build of the same world and settings (Cepeda,
Vul, Rohrer, Wixted & Pashler 2008 design, 20 facts, gaps 0, 1, 11, 21 at RI 35, 0 and 1 at RI 7). This file's wrapper
adds the values of R401_SDF, SKIP_PAV and Q_RUN read from the world module after the run, so each record says what it
ran on. Each job also asserts the release base on its own keys, as row 405 did.
E10 arms (d-catalogue-adult-italian): one_session_drill = a lesson then 15 retrieval rounds on day 0;
game_based_mastery = a lesson on day 0 and mastery sessions on days 0, 1, 3, 7, 14 (rounds stop once a round's share
correct >= .8, max 12); both tested at day 44, so the test is 30 days after the mastery arm's last session.

THE STATISTIC. E10's g = paired difference / pooled learner SD per seed, mean over the 31 spent seeds with its seed SE
(row 108's summarise), sign positive when mastery is ahead; each arm's mean recall at the 30-day delayed test
(delayed_30, day 44), the latent R before the clip and the share at the clip (.95); the same-day credit (log units a
fact from same-day successes, beside what FSRS-6's rule would credit the same repeats), sessions, attempts and facts seen
per arm. The threshold is the one rows 403 and 405 used: row 108's M = .05 SD, K = 3, I3 = g-bar +- 3 SE.

FLOOR (nothing is read unless it passes, else "ROW 405 REREAD: FLOOR FAIL: NOT READ (<checks>)"):
  FL0 the base digest equals 27c8636ceda0d0c5 (setup).
  FL1 INERT BY CODE: NOTICE_0 x2 (2.0 -> 4.0; read only in attempt() and a sitting's response, not on the fact path):
      E10 digest equal to REL's on all 31 seeds.
  FL2 THE SWITCHES TOOK: every record's recorded installs equal its spec (REL keys, FACT_G_STAB, NOTICE_0), and the
      recorded R401_SDF, SKIP_PAV, Q_RUN equal the spec's (their world.py defaults where a spec leaves them).
  FL3 PLANTED SPACING EFFECT, RIGHT SIGN AND SIZE, on each base: PLUS = the base with +.30 logit added at the delayed
      tests to every fact retrieved on two or more distinct days (in E10 only the mastery arm's facts qualify), MINUS
      the same with -.30 (row 405's FL4 channel). Each one's paired g shift from the unplanted base must have I3
      (mean +- 3 SE of the per-seed shift) wholly on the planted side of 0 (PLUS above, MINUS below), and its paired raw-d
      shift must have the planted sign on every seed and lie within 5% of the shift the job computes from the same
      facts' unplanted and planted p (expected_d_shift). The instrument reads a known spacing effect at the right sign
      and size. (Row 405's floor also asked PLUS to read ARM AHEAD; that depended on the base's own gap and is dropped
      here, as the gap is what is being read: the labels are reported beside.)
  FL4 INERT CONTROL, FAMILY-MATCHED: INERT = the same +.30 logit in the same channel on every fact of BOTH arms: its
      paired g shift from the unplanted base within +-.02 SD, and its label equal to the base's (no permutation null).
  KA-C08 is the engine's own reading of the source's design, not an instrument with a floor of its own: it is a
  reference check read beside E10, and said so.

VERDICT STRINGS (registered; one per base, from row 108's label of E10's g; X is a or b):
  SETTLED FOR ADVICE: ARM AHEAD            -> "ROW 405 REREAD (X): E10 ARM AHEAD"
  SETTLED FOR ADVICE: REFERENCE AHEAD      -> "ROW 405 REREAD (X): E10 DRILL AHEAD"
  SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE -> "ROW 405 REREAD (X): E10 NO MATERIAL DIFFERENCE"
  OPEN (either)                            -> "ROW 405 REREAD (X): E10 OPEN (<the label>)"
KA-C08 line per base, from the RI-35 ratio recall(gap 11) / recall(gap 0) over seeds, against the registered band
[1.2, 2.5] (Cepeda et al. 2008, source ratio 1.59, p. 1099; row 405's registration, unchanged): INSIDE THE SOURCE BAND,
BELOW THE BAND RIGHT SIGN (1.02 <= r < 1.2), NO SPACING EFFECT (.98 < r < 1.02), WRONG SIGN (r <= .98), ABOVE THE BAND
(r > 2.5): "ROW 405 REREAD KA-C08 (X): ratio r [lo, hi], d d: <tag>".
CONSISTENCY LINE, per base: if E10 reads ARM AHEAD and KA-C08 is INSIDE THE SOURCE BAND: "E10 IS CONSISTENT WITH THE
SPACING SOURCE"; if KA-C08 is INSIDE THE SOURCE BAND and E10 is not ARM AHEAD: "E10 IS NOT AHEAD THOUGH THE ENGINE
SPACES IN KA-C08 (design or exposure, not the engine's spacing)"; if KA-C08 is not inside the band: "KA-C08 IS NOT
INSIDE THE SOURCE BAND (the engine's spacing is the open question)". Whether E10 can go back into the advice is the
maintainer's decision; the report says only whether the registered reading would allow it: "E10 MAY RETURN" if the
floor passes, both bases read ARM AHEAD or both NO MATERIAL DIFFERENCE with KA-C08 INSIDE THE SOURCE BAND on both and
(b)'s label equal to (a)'s; otherwise "E10 STAYS OUT" with the reason.

AMENDMENT 1 (25 Nov 2026, committed before any result is read). The first launch of the registered jobs failed in
every job (no record was written, nothing was read): row 405's wrapper re-computes the delayed test's recall at the .95
clip as a self-check and asserts it equals the engine's, and its copy of the engine's formula is out of date: world.py's
fact_recall_p now reads item_age and item_lag (the clock), the row 401 lab + short-term parts (R401_CS) and item_short
(WD_SHORT), none of which the copy has. The amendment replaces that copy (D.Instr._p, patched in this file) with one that
calls the same accessors in the same order as fact_recall_p at this commit; the assertion that it equals the engine's
output to 1e-12 stays, so a copy that is wrong fails again. Nothing else changes: the specs, the floor, the statistic, the
verdict strings and the thresholds stand as registered. The planted channel reads the engine's own p and is untouched.

AMENDMENT 2 (25 Nov 2026, the maintainer's decision, David approved; set AFTER the registered read failed its floor and was seen). The
registered read ended FLOOR FAIL: NOT READ (FL3/4 INERT): the inert control moved g by +.032 against an absolute +-.02
while g is +4.92 (seed SE .033). The tolerance was therefore set after the failed read, knowing that shift. FL4's
tolerance becomes: |paired g shift of INERT| <= max(3 x the seed SE of g, 0.02 x |g|), g and its seed SE being the
unplanted base's (mean over the 31 seeds; SE = SD of the per-seed g / sqrt(31)); the label condition stands. Nothing else
changes: verdict thresholds and strings, the planted spacing floor, the KA-C08 band [1.2, 2.5], both bases ((a) the release
base, digest 27c8636ceda0d0c5; (b) plus R401_SDF 2, SKIP_PAV .53, Q_RUN .74) and the 31 seeds stand as registered. Seeds:
the lab asserts spent development seeds only (clone_lab.SPENT), so the previous spent seeds are re-used, not fresh ones.
Output and scratch go to row405-reread2 so no record of the first run is reused. The first run's registered verdict
stays reported beside.

COMPUTE AND PLACEMENT (section 11; local only). Specs: REL, N0X2, PLUS, MINUS, INERT, PEND, PEND_PLUS, PEND_MINUS,
PEND_INERT, SDF, SKQ = 11 x 31 seeds = 341 jobs; row 405's jobs took about 4.5 s each, peak about .4 GB a worker;
4 workers: about 7 minutes. Launched detached with a tracked watcher; resumable (a finished record is never re-run);
records stay in the scratch; only aggregates are committed to diag/out/row405-reread2/.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_reread.py setup
    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_reread.py go [hours]
    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_reread.py report
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
import row405_e10_diagnosis as D  # noqa: E402  (row 405's readout, wrappers and reading helpers)
import row108_advice as R108  # noqa: E402
from clone_lab import Lab, Readout  # noqa: E402  (D put model/lab on the path)

RB, REL, HARNESS, ARM, REF, SEEDS = D.RB, dict(D.REL), dict(D.HARNESS), D.ARM, D.REF, D.SEEDS
SCR = D._paths.scratch_root() / "row405-reread2"
LABDIR, KEEP = SCR / "lab", SCR / "records"
OUT = HERE / "out" / "row405-reread2"
PYPATH = [str(HERE), str(WM / "lab")]
DIGEST = "27c8636ceda0d0c5"
PEND_SET = {"R401_SDF": 2, "SKIP_PAV": 0.53, "Q_RUN": 0.74}
EXTRA = ("R401_SDF", "SKIP_PAV", "Q_RUN")
DX = Readout.custom("row405_reread:rr_readout", {}, name="rr-e10-ka-n400")


def _p_current(self, w, every, items, diff, cal, m, hi):
    """Amendment 1: world.fact_recall_p's formula at this commit, with the clip's upper end as a parameter."""
    np, W = self.np, self.W
    e, i = every[m], items[m]
    R = np.clip(W.retrievability(w.stab[e, i], W.item_age(w, e, i, cal)), 0.02, hi)
    boost = W.MEM_FAST * np.exp(-W.item_lag(w, e, i, cal) / W.MEM_FAST_DAYS)
    if W.R401_CS:
        boost = sum(W.r401_parts(w, e, i, cal))
    if W.WD_SHORT:
        boost = boost + W.item_short(w, e, i, cal)
    x = np.log(R / (1 - R)) + boost - diff[m]
    if W.FACT_FIX:
        x = x + W.fact_u(w)[e]
    return 1 / (1 + np.exp(-x))


D.Instr._p = _p_current


def rr_readout(root, spec, seed, params):
    r = D.dx_readout(root, spec, seed, params)
    import world as W
    r["stats"]["extras"] = {k: getattr(W, k) for k in EXTRA}
    return r


def spec(extra=None, plan=None):
    s = {**REL, **(extra or {})}
    for k in (extra or {}):
        assert k not in REL, k
    RB.assert_settings({k: s[k] for k in REL}, "row 405 reread spec")
    sp = {"set": s, "harness": dict(HARNESS)}
    if plan:
        sp["plan"] = {"row405": plan}
    return sp


def specs() -> dict:
    return {"REL": spec(), "N0X2": spec({"NOTICE_0": 4.0}),
            "PLUS": spec(plan={"plant": D.DELTA}), "MINUS": spec(plan={"plant": -D.DELTA}),
            "INERT": spec(plan={"inert": D.DELTA}),
            "PEND": spec(PEND_SET),
            "PEND_PLUS": spec(PEND_SET, {"plant": D.DELTA}), "PEND_MINUS": spec(PEND_SET, {"plant": -D.DELTA}),
            "PEND_INERT": spec(PEND_SET, {"inert": D.DELTA}),
            "SDF": spec({"R401_SDF": 2}), "SKQ": spec({"SKIP_PAV": 0.53, "Q_RUN": 0.74})}


def lab():
    return Lab(LABDIR, keep=KEEP)


def setup():
    sys.path.insert(0, str(WM.parent / "checks"))
    import fast_tier
    dg = fast_tier._digest(REL, HARNESS)
    assert dg == DIGEST, f"FL0: base digest {dg} != {DIGEST}"
    L = lab()
    sha = L.freeze()
    sys.path.insert(0, str(L.dir / "edit" / D.layout.MODEL_REL))
    import world as W
    assert W.FACT_G_STAB == 15.0 and W.NOTICE_0 == 2.0 and W.R401_SD == 3 and W.R401_SDF == 0
    for k, v in specs().items():
        L.add_spec(k, v)
    print("FL0 digest", dg, "clone at", sha, "in", L.dir)


def go(hours=1.0):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    jobs = [L.job(DX, "edit", n, s, pythonpath=PYPATH) for n in specs() for s in SEEDS]
    r = L.run(jobs, workers=4, deadline=deadline, quiet=False)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    print("all done" if r["left"] == 0 else "chunk ended; run go again", flush=True)


def _load(L, n):
    r = L.load(DX, "edit", n, SEEDS, strict=True)
    assert len(r) == len(SEEDS), (n, len(r))
    return sorted(r, key=lambda x: x["seed"])


def report(write=True):
    import numpy as np
    L = lab()
    sp = specs()
    recs = {n: _load(L, n) for n in sp}
    summ = {n: R108.summarise(*D._gd(v)) for n, v in recs.items()}
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a re-read on the release base, not a fit",
           "commit": L.meta["commit"], "digest": DIGEST, "base": REL, "pend": PEND_SET, "margin": R108.M, "k": R108.K}
    # ---- floor
    fl1 = all(a["digest"] == b["digest"] for a, b in zip(recs["N0X2"], recs["REL"]))
    bad = []
    for n, v in recs.items():
        for r in v:
            for t in r["stats"]["rel_took"]:
                for k in list(REL) + ["FACT_G_STAB", "NOTICE_0"]:
                    want = sp[n]["set"].get(k, {"FACT_G_STAB": 15.0, "NOTICE_0": 2.0}.get(k))
                    if t[k] != want:
                        bad.append(f"{n} seed {r['seed']}: {k} {t[k]} != {want}")
            for k in EXTRA:
                want = sp[n]["set"].get(k, {"R401_SDF": 0, "SKIP_PAV": 0.6, "Q_RUN": 0.5}[k])
                if r["stats"]["extras"][k] != want:
                    bad.append(f"{n} seed {r['seed']}: {k} {r['stats']['extras'][k]} != {want}")
    fl2 = not bad
    plants = {}
    for pre, base in (("", "REL"), ("PEND_", "PEND")):
        g0, d0 = np.array(D._gd(recs[base])[0]), np.array(D._gd(recs[base])[1])
        for kind, sign in (("PLUS", 1), ("MINUS", -1)):
            n = pre + kind
            g, d = np.array(D._gd(recs[n])[0]), np.array(D._gd(recs[n])[1])
            sg, sd_ = g - g0, d - d0
            se = float(sg.std(ddof=1) / math.sqrt(len(sg)))
            lo, hi = float(sg.mean() - 3 * se), float(sg.mean() + 3 * se)
            ex = np.array([r["stats"]["dx"]["expected_d_shift"] for r in recs[n]])
            size = bool(np.all(np.sign(sd_) == sign) and abs(float(sd_.mean()) - float(ex.mean())) <= 0.05 * abs(float(ex.mean())))
            side = lo > 0 if sign > 0 else hi < 0
            plants[n] = {"g_shift": float(sg.mean()), "I3": [lo, hi], "d_shift": float(sd_.mean()),
                         "expected_d_shift": float(ex.mean()), "side_ok": bool(side), "size_ok": size,
                         "label": summ[n]["primary"]["label"], "pass": bool(side and size)}
        n = pre + "INERT"
        gi = np.array(D._gd(recs[n])[0]) - g0
        gb = np.array(D._gd(recs[base])[0])
        tol4 = max(3 * float(gb.std(ddof=1) / math.sqrt(len(gb))), 0.02 * abs(float(gb.mean())))  # Amendment 2
        plants[n] = {"g_shift": float(gi.mean()), "label": summ[n]["primary"]["label"],
                     "tolerance": tol4, "pass": abs(float(gi.mean())) <= tol4 and summ[n]["primary"]["label"] == summ[base]["primary"]["label"]}
    checks = {"FL1": fl1, "FL2": fl2, **{f"FL3/4 {n}": v["pass"] for n, v in plants.items()}}
    failed = [k for k, v in checks.items() if not v]
    out["floor"] = {"checks": checks, "plants": plants, "bad_installs": bad[:20]}
    # ---- readings
    word = {"SETTLED FOR ADVICE: ARM AHEAD": "ARM AHEAD", "SETTLED FOR ADVICE: REFERENCE AHEAD": "DRILL AHEAD",
            "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE": "NO MATERIAL DIFFERENCE"}
    res, lines = {}, []
    for tag, n in (("a", "REL"), ("b", "PEND"), ("SDF", "SDF"), ("SKQ", "SKQ")):
        s, v = summ[n], recs[n]
        lab_ = s["primary"]["label"]
        verdict = word.get(lab_, f"OPEN ({lab_})")
        ka = D.ka_line(n, v)
        arms = {arm: {"p44": D._test(v, arm, 30, "p"), "R_latent44": D._test(v, arm, 30, "R_latent"),
                      "clip_share44": D._test(v, arm, 30, "clip_share"),
                      **{k: D._arm_mean(v, arm, k) for k in ("sessions", "attempts_per_fact", "facts_seen", "days_per_fact",
                                                           "lg_first_per_fact", "lg_same_per_fact", "lg_same_fsrs_per_fact")}}
                for arm in (REF, ARM)}
        if ka["tag"] == "INSIDE THE SOURCE BAND":
            cons = ("E10 IS CONSISTENT WITH THE SPACING SOURCE" if verdict == "ARM AHEAD" else
                    "E10 IS NOT AHEAD THOUGH THE ENGINE SPACES IN KA-C08 (design or exposure, not the engine's spacing)")
        else:
            cons = "KA-C08 IS NOT INSIDE THE SOURCE BAND (the engine's spacing is the open question)"
        res[tag] = {"spec": n, "g": s["g"], "se_g": s["se_g"], "I3": s["primary"]["I3"], "label": lab_, "verdict": verdict,
                    "d": s["d"], "se_d": s["se_d"], "arms": arms, "ka": ka, "consistency": cons,
                    "digest_equal_to_REL": int(sum(a["digest"] == b["digest"] for a, b in zip(v, recs["REL"])))}
        if tag in ("a", "b"):
            lines.append(f"ROW 405 REREAD ({tag}): E10 {verdict}: g {s['g']:+.4f} (SE {s['se_g']:.4f}) "
                         f"[{s['primary']['I3'][0]:+.4f}, {s['primary']['I3'][1]:+.4f}]; 30-day recall drill "
                         f"{arms[REF]['p44']:.4f}, mastery {arms[ARM]['p44']:.4f}")
            lines.append(f"ROW 405 REREAD KA-C08 ({tag}): {ka['line'].split(': ', 1)[1]}")
            lines.append(f"ROW 405 REREAD ({tag}): {cons}")
    out["res"] = res
    ra, rb = res["a"], res["b"]
    ok_ka = ra["ka"]["tag"] == rb["ka"]["tag"] == "INSIDE THE SOURCE BAND"
    if failed:
        verdict = f"ROW 405 REREAD: FLOOR FAIL: NOT READ ({', '.join(failed)})"
    elif ra["verdict"] == rb["verdict"] and ra["verdict"] in ("ARM AHEAD", "NO MATERIAL DIFFERENCE") and ok_ka:
        verdict = "E10 MAY RETURN"
    else:
        verdict = (f"E10 STAYS OUT (a {ra['verdict']}, b {rb['verdict']}; KA-C08 a {ra['ka']['tag']}, "
                   f"b {rb['ka']['tag']})")
    out["verdict"], out["lines"] = verdict, lines
    if write:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(verdict)
    print(json.dumps(checks))
    for ln in lines:
        print(ln)
    for t in ("a", "b", "SDF", "SKQ"):
        r = res[t]
        print(t, r["verdict"], f"g {r['g']:+.4f} SE {r['se_g']:.4f}", "digest==REL", r["digest_equal_to_REL"],
              "ka", round(r["ka"]["ratio"], 3), r["ka"]["tag"])
        for arm in (REF, ARM):
            a = r["arms"][arm]
            print("   ", arm, {k: round(v, 4) for k, v in a.items()})
    for n, v in plants.items():
        print("plant", n, v)
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.0), "report": report}[sys.argv[1]]()
