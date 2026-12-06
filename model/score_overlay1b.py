"""
The registered analysis for staged overlay 1b (rig 3b), the re-registration that moves `estimand-audit` and
`value-harness` off STAGED: reviews/2026-11-06-overlay1b-registration.md, written before any run
of this registration. Adapted from score_overlay1.py (reviews/2026-11-05-overlay1-registration.md, its Amendments 1-3
and its review's conditions 1-7, all carried over). What changes, all written before any run:
- every run of both arms carries patterns.HARNESS_IAFM_EXACT=1 (the exact iAFM fit, which agrees across
  CPUs to 4e-10); I1 also checks that every job list line that produced a run carries it;
- the arms are re-run (the stored flight-1 runs used the old iAFM fit): tags ov1b / ov1b-base, spent seeds 0-4 on a
  rented machine (the GO pass reads these), counted seeds 72-76 on rented machines (67-71 are burned, unread);
- I2 compares the rented seeds 0-1 with this machine's re-runs of them (tags ov1bloc / ov1bloc-base, same commit's
  simulator files), at a relative 1e-9 (absolute 1e-12), lists element-wise; ES1_by_third and ES1_gap_thirds printed,
  not gated; no other exemption, ever (asserted). The rented branch's commit must carry the registered simulator files;
- I5 (printed, decides nothing): the rented spent runs against the stored flight-1 runs, every non-IAFM statistic
  (the exact flag changes no learner, so they should agree to 1e-9);
- the seal: counted seeds open only on an exact GO (`go_pass` == "GO", score.run's go == "GO", no harm,
  integrity.fails == [], reproduction_ok true), a line starting "Verdict: APPROVED" in
  reviews/2026-11-06-overlay1b-registration-review.md, and a "## Amendment" section of the registration, written after
  that review, carrying a line "Review conditions met:" (each condition with its mechanism, or "none set").

What is registered is a TARGET AND HARNESS overlay, not a model change: targets.STAGED_ESTIMAND_1 as amended by 
, STAGED_MAPPING_1's sign bands for LF_rt and IL1_d1, STAGED_OFF_AGE_1's LC sign band on LC_rho_cr_mid
(HARNESS_1104), and STAGED_PATH_1's value readout (V8E_r_value_pre read from V8E_r_value_pre_gc4),
built by staged_check.overlay() exactly as out/staged-check/STAGED-CHECK.md lists it. Applied in memory only (never
written into targets.py), so every past scorer re-scores unchanged.

The model the overlay is read on is the one flight 1 flies: candidate `f1occ` (the v8h stack + OCC_SD 0.32),
base `base-f1` (world defaults), both with the flight-1 harness flags plus HARNESS_IAFM_EXACT=1, under this
registration's tags ov1b / ov1b-base (the counted seeds 72-76 are this registration's alone).

Verdict (registration s4), two parts, both pre-stated:
- APPLIED / NOT APPLIED (decides the two items): integrity I1 (keys resolve, every run carries them, every job line carries
  HARNESS_IAFM_EXACT=1), I2 (spent-seed pass only: the droplet runs of seeds 0-1 reproduce this machine's runs to a
  relative 1e-9, ES1_by_third and ES1_gap_thirds printed), I3 (on and off, the overlay moves only the
  bands, report-only statuses and pattern verdicts it names; the pass-rule replica agrees with every stored verdict), I4
  (value-harness identity: _gc4 = sqrt(.78/.80) * sqrt(.81/.855) * _exp on every run, to 1e-12), and no vetoing harm
  (score.run, gated rule no-veto set, against a harm reference rebuilt under the overlay).
  The model's results on the overlay's targets never decide whether a target or harness fix applies (PLAYBOOK 4.4:
  a target never changes because the model passes it, nor stays unapplied because the model fails it).
- The counted record on the simulator's targets: graded headline (real tests among the overlay's keys) beside
  the pre-headline (the three held-out keys STAGED-CHECK marks "counts at registration: yes": LC_rho on
  LC_rho_cr_mid, LF_rt, IL1_d1; rule band, 4 of 5 seeds and the pooled mean in band); the four source-description
  bands as fit bands (printed, never decide); the six report-only keys printed with their counterfactuals.

    python3 score_overlay1b.py --integrity 0,1,2,3,4     # spent-seed GO pass: I1-I4 on the rented runs + I2 (+ I5 printed)
    python3 score.py --go score_overlay1b --seeds 0,1,2,3,4 --run-reason "..."
    python3 score_overlay1b.py                           # counted seeds 72-76 (only after a clean GO and the review)
    python3 score_overlay1b.py --discard-counted "<reason>"
Reads only simulator outputs under out/; no corpus, nothing unpublished.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

import consolidate as C
import score as SC
import staged_check as SCK
import targets as T
from score import Counted

COUNTED_SEEDS = [72, 73, 74, 75, 76]  # reserved in a working note not in this repository for this registration (unspent, no output on disk; 67-71 burned)
GO_SEEDS = [0, 1, 2, 3, 4]
REP_SEEDS = [0, 1]                    # I2: the rented runs of these seeds against this machine's re-runs
CAND, BASE = "ov1b", "ov1b-base"      # the flight-1 arms (f1occ, base-f1) + HARNESS_IAFM_EXACT=1, re-run under new tags
GO_CAND, GO_BASE = CAND, BASE          # spent-seed pass: the rented runs of seeds 0-4
REP = {"ov1b": "ov1bloc", "ov1b-base": "ov1bloc-base"}  # I2: rented tag -> this machine's tag it must reproduce
STORED = {"ov1b": "f1occ", "ov1b-base": "base-f1"}       # I5 (printed only): the stored flight-1 run of the same arm
JOB_LISTS = {"go": "out/consolidate/overlay1b-go-jobs.txt", "loc": "out/consolidate/overlay1b-loc-jobs.txt",
             "counted": "out/consolidate/overlay1b-counted-jobs.txt"}
EXACT_FLAG = "patterns.HARNESS_IAFM_EXACT=1"
CANDIDATE_SWITCHES = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,"
                      "GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,V8E2_PSI=0.0,OCC_SD=0.32")
CANDIDATE_FIXES = {}  # the overlay changes no learner and aims at no row's value
HARM_REF = "harm-reference-ov1b.json"  # rebuilt as overlay 1's was; C1/C2 (the IAFM keys) are not carried
INF = float("inf")
GC4_FACTOR = math.sqrt(0.78 / 0.80) * math.sqrt(0.81 / 0.855)  # patterns.v8e_stats: _gc4 / _exp
PATS = {"LC_rho": "LC", "LF_rt": "LF", "IL1_d1": "IL1", "P8_pre_gain": "P8", "AT3_quit": "AT3", "AT5_d": "AT5",
        "Z3_increase": "Z3", "G4_map": "G4", "P3_d10": "P3", "KPa_intuitive": "KP-a", "LA_r": "LA"}
# STAGED-CHECK.md's last column, frozen here (registration s3): what each named key does at this registration
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
HELD_OUT_YES = _SB.restore("model/score_overlay1b.py:HELD_OUT_YES", {"IL1_d1": ("IL1_d1", (0.0, INF))})
FIT_BANDS = {"P8_pre_gain": "P8_pre_gain", "Z3_increase": "Z3_increase", "V8E_r_value_pre": "V8E_r_value_pre_gc4",
             "V8E_ach_to_value": "V8E_ach_to_value"}
REPORT_ONLY = ("AT3_quit", "AT5_d", "G4_map", "KPa_intuitive", "LA_r", "P3_d10")
VALUE_KEYS = ("V8E_r_value_pre_gc4", "V8E_r_value_pre_exp", "V8E_ach_to_value", "V8E_r_value_pre")
BESIDE = {"IL1_d1": (tuple(T.STAGED_GRADES_1["IL1_d1"]), "re-derived band (flight 1 applied it; not this overlay)")}

# Review condition 3 (reviews/2026-11-05-overlay1-registration-review.md): what is read is pinned. s1's table as a
# literal (bands, report-only set, declared keys by item); the sha256 of targets.py and targets.yaml at the review.
FROZEN_OVERLAY = {
    "band": _SB.restore("model/score_overlay1b.py:FROZEN_OVERLAY/band", {"V8E_r_value_pre": (0.168, 0.271),
             "V8E_ach_to_value": (0.035, 0.094), 
             "IL1_d1": (0.0, INF),}),
    "ro": ["AT3_quit", "AT5_d", "G4_map", "KPa_intuitive", "LA_r", "P3_d10"],
    "item": {"estimand-audit": ["AT3_quit", "AT5_d", "G4_map", "KPa_intuitive", "LA_r", "P3_d10", "P8_pre_gain",
                                "V8E_ach_to_value", "V8E_r_value_pre", "Z3_increase"],
             "LF_rt": ["LF_rt"], "IL1_d1": ["IL1_d1"], "LC_rho": ["LC_rho"]},
}
PINNED_SHA = {"targets.py": "bbc617e29e2d26a4f9dcae57b51387879e0f33629609a9abe2ea4bfb1de7b2c3",
              "targets.yaml": "fc84905df5d2bba682f7b3aef80526ecc26c3bd2944c06524748a30d4e15b0fe"}
FRAGILE = frozenset({"ES1_by_third", "ES1_gap_thirds"})  # Amendment 2; frozen before any I2 output (condition 2)
SIM_FILES = ("world.py", "patterns.py", "response.py", "iafm.py", "open_tasks.py", "targets.py", "requirements.txt")
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
SIM_BASE = layout.history('an earlier commit')  # the last commit changing a simulator file before registration
I2_BRANCH = layout.history('an earlier branch')  # the GO pass's rented machine: seeds 0-4, both arms (I2 reads its 0-1)
COUNTED_BRANCHES = (layout.history('an earlier branch'), layout.history('an earlier branch'))
REG = "2026-11-06-overlay1b-registration.md"
REVIEW = "2026-11-06-overlay1b-registration-review.md"


def sha_problems():
    here = Path(__file__).resolve().parent
    got = {f: hashlib.sha256((here / f).read_bytes()).hexdigest() for f in PINNED_SHA}
    return got, [f"{f} sha256 {got[f]} != review's {PINNED_SHA[f]}" for f in PINNED_SHA if got[f] != PINNED_SHA[f]]


def freeze_problems(a):
    """Condition 3: the overlay as built equals s1's table (values, not only which keys move)."""
    out = []
    band = {k: tuple(v) for k, v in a["band"].items()}
    if band != FROZEN_OVERLAY["band"]:
        out.append(f"overlay bands {band} != frozen {FROZEN_OVERLAY['band']}")
    if sorted(a["ro"]) != sorted(FROZEN_OVERLAY["ro"]):
        out.append(f"report-only {sorted(a['ro'])} != frozen {FROZEN_OVERLAY['ro']}")
    if {k: sorted(v) for k, v in a["item"].items()} != {k: sorted(v) for k, v in FROZEN_OVERLAY["item"].items()}:
        out.append(f"declared keys {a['item']} != frozen {FROZEN_OVERLAY['item']}")
    return out


def exact_flag_problems(cand, base, seeds, lists=None):
    """I1 (overlay 1b): the job line that produced each run carries HARNESS_IAFM_EXACT=1 (the run JSON's `switches`
    does not record harness flags, so the committed job lists are the record)."""
    here = Path(__file__).resolve().parent
    lines = [l for n in (lists or JOB_LISTS.values()) if (here / n).exists() for l in (here / n).read_text().splitlines()]
    bad = []
    for tag in (base, cand):
        for s in seeds:
            hit = [l for l in lines if f"TAG={tag} " in l and l.rstrip().split("--seed ")[1].split()[0] == str(s)]
            if len(hit) != 1 or EXACT_FLAG not in hit[0]:
                bad.append(f"{tag} seed {s} ({len(hit)} job lines)")
    return bad


_APPLIED = {}
_OFF_CURRENT = dict(T.current())       # the code's bands before the overlay (fix off)
_OFF_DOUBT = dict(T.STAT_IN_DOUBT)


def apply_overlay():
    """The overlay into targets' bands, as score.run reads them (CORRECTED for a changed band, STAT_IN_DOUBT for
    report-only). Calibration bands (V8F_CALIB) are not written: no calibration row gates this registration."""
    if _APPLIED:
        return _APPLIED
    band, ro, item, note = SCK.overlay()
    cal = dict(T.V8F_CALIB)
    corrected = {k: tuple(b) for k, b in band.items() if k not in cal}
    T.CORRECTED.update(corrected)
    for k in ro:
        T.STAT_IN_DOUBT[k] = "staged report-only (overlay 1): " + note.get(k, "")
    T._CURRENT = None
    _APPLIED.update({"band": band, "ro": sorted(ro), "item": {k: sorted(v) for k, v in item.items()}, "note": note,
                     "corrected": corrected})
    return _APPLIED


def build(seeds=COUNTED_SEEDS, cand=CAND, base=BASE):
    """The standing scorer's spec: harm on every carried pattern; LF_rt and IL1_d1 as the held-out counted tests the
    registry and then judge (LC_rho_cr_mid has no registry entry and is scored below, as v8h and flight 1 did)."""
    return SC.Spec(
        version="overlay1b", seeds=list(seeds), candidate=cand, base=base, null=base, null_label="base re-run",
        counted={"LF_rt": Counted(key="LF_rt", band=(-INF, _SB.lit("model/score_overlay1b.py@177-1")), rule="band", k=4, direction=1),
                 "IL1_d1": Counted(key="IL1_d1", band=(0.0, INF), rule="band", k=4, direction=1)},
        calibration=[], calibration_held=True, harm_mode="gated", harm_reference=HARM_REF,
        counterfactual_rules=False, target_registry=True, fits=(), graded_scoring=True,
        report_keys=["LC_rho_cr_mid", "LF_rt", "IL1_d1", "IL1_d30", "P8_pre_gain", "Z3_increase", *VALUE_KEYS[:3],
                     *REPORT_ONLY],
        label_adopted="OVERLAY 1B: no vetoing harm", label_not_adopted="OVERLAY 1B: vetoing harm")


def ensure_harm_reference():
    apply_overlay()
    return SC.ensure_harm_reference_file(SC.OUT / HARM_REF)


apply_overlay()
SPEC = build()
HARM_REF_SHA = ensure_harm_reference()


# --- integrity (I1-I4) -------------------------------------------------------------------------------------------

def _rules_on(st, cur_on):
    r = SCK.rules(st, cur_on, True)
    r["LA"] = cur_on["LA_diff"][0] <= st["LA_diff"] <= cur_on["LA_diff"][1]  # code gap: LA by LA_diff alone
    return r


def integrity(cand, base, seeds):
    """I1, I3, I4 on the given arms and seeds; returns (ok, lines, record)."""
    a = apply_overlay()
    band, ro, note = a["band"], set(a["ro"]), a["note"]
    declared = set().union(*[set(v) for v in a["item"].values()])
    cur_off = dict(_OFF_CURRENT)
    cur_on, cal_on, doubt_on = SCK.bands_with(band, ro)
    L, fails, rec = [], [], {"seeds": list(seeds), "arms": {}}
    # I1
    allk = set(cur_off) | set(T.V8F_CALIB)
    unres = sorted(k for k in declared if k not in allk)
    need = {"LC_rho_cr_mid", "LF_rt", "IL1_d1", "IL1_d30", "IL1_prac_blocked", "IL1_prac_interleaved", "P8_pre_gain",
            "P8_pre_post", "Z3_increase", "AT3_quit", "AT3_beta", "AT5_d", "AT5_bottom", "AT5_top", "G4_map", "G4_skip",
            "G4_wa", "KPa_intuitive", "KPa_diff", "LA_r", "LA_diff", "P3_d10"}
    missing = {}
    for tag in (base, cand):
        for s in seeds:
            st = json.loads(C.out_path(tag, s).read_text())["stats"]
            m = sorted((need | (set(VALUE_KEYS) if tag == cand else set())) - set(st))
            if m:
                missing[f"{tag} seed {s}"] = m
    noflag = exact_flag_problems(cand, base, seeds)
    i1 = not unres and not missing and not noflag
    L.append(f"- I1 keys resolve: {len(declared)} named, unresolved {unres or 'none'}; runs missing a key the overlay "
             f"reads: {missing or 'none'}; runs whose job line lacks {EXACT_FLAG}: {noflag or 'none'}: "
             f"{'held' if i1 else 'BROKEN'}")
    fails += [] if i1 else ["I1"]
    # I3
    moved_band = {k for k in set(cur_on) | set(cal_on)
                  if (cur_on.get(k) or cal_on.get(k)) != (cur_off.get(k) or T.V8F_CALIB.get(k))}
    moved_doubt = doubt_on ^ set(_OFF_DOUBT)
    extra = sorted((moved_band | moved_doubt) - declared)
    rep_bad, table = [], []
    for tag in (base, cand):
        per = {}
        for s in seeds:
            d = json.loads(C.out_path(tag, s).read_text())
            st, stored = d["stats"], {p: v for p, (_, v) in C.latest_corrected(d).items()}
            off = SCK.rules(st, cur_off, False)  # the stored rule (IL1 keeps d30 > d1 on spent seeds)
            off["LC"] = SCK.rules(st, cur_off, True)["LC"]  # both arms run HARNESS_1104: LC on LC_rho_cr_mid (as staged_check's vpre base)
            on = _rules_on(st, cur_on)
            for p in off:
                if p in stored and stored[p] != off[p] and p != "LA":
                    rep_bad.append(f"{tag} seed {s} {p}: replica {off[p]} vs stored {stored[p]}")
                per.setdefault(p, []).append((off[p], on[p]))
        for p, v in per.items():
            table.append(f"| {tag} | {p} | {''.join('P' if x else '.' for x, _ in v)} | {''.join('P' if y else '.' for _, y in v)} "
                         f"| {sum(x != y for x, y in v)} |")
        rec["arms"][tag] = {p: [[bool(x), bool(y)] for x, y in v] for p, v in per.items()}
    i3 = not extra and not rep_bad
    L.append(f"- I3 only what it names: bands changed {sorted(moved_band)}; report-only added {sorted(moved_doubt)}; "
             f"changed but not declared: {extra or 'none'}; replica disagreements: {rep_bad or 'none'} (LA excluded, "
             f"as staged_check: the stored LA verdict reads harness keys the replica does not) (a pattern outside the 11 cannot move: no band it reads changes, score.deciding_keys reads bands()): "
             f"{'held' if i3 else 'BROKEN'}")
    L += ["", "| arm | pattern | off (stored rule) | on (overlay) | flips |", "|---|---|---|---|---|", *table, ""]
    fails += [] if i3 else ["I3"]
    # I4
    bad4 = []
    for s in seeds:
        st = json.loads(C.out_path(cand, s).read_text())["stats"]
        g, e = st["V8E_r_value_pre_gc4"], st["V8E_r_value_pre_exp"]
        if not (math.isfinite(g) and math.isfinite(e) and abs(g - GC4_FACTOR * e) <= 1e-12 * max(1.0, abs(g))):
            bad4.append(f"seed {s}: gc4 {g!r} vs {GC4_FACTOR:.6f} x exp {e!r}")
    i4 = not bad4
    L.append(f"- I4 value-harness identity (_gc4 = {GC4_FACTOR:.6f} x _exp, no draw): {bad4 or 'every run'}: "
             f"{'held' if i4 else 'BROKEN'}")
    fails += [] if i4 else ["I4"]
    rec.update({"I1": i1, "I3": i3, "I4": i4, "fails": fails})
    return not fails, L, rec


def near(x, y):
    """The I2 tolerance (overlay 1 Amendments 1-2, carried): relative 1e-9 plus absolute 1e-12; lists element-wise."""
    if SCK.same(x, y):
        return True
    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        return all(near(u, v) for u, v in zip(x, y))
    return (isinstance(x, (int, float)) and isinstance(y, (int, float))
            and abs(x - y) <= 1e-9 * max(abs(x), abs(y)) + 1e-12)


def _rel(x, y):
    """Largest relative difference between two stored statistics (lists element-wise); 0 for equal or NaN-NaN."""
    if SCK.same(x, y):
        return 0.0
    if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        return max([_rel(u, v) for u, v in zip(x, y)] or [0.0])
    if isinstance(x, (int, float)) and isinstance(y, (int, float)) and math.isfinite(x) and math.isfinite(y):
        return abs(x - y) / max(abs(x), abs(y), 1e-300)
    return float("inf")


def i2_cpu():
    """The I2 machine's CPU model, from its self-check JSON (rent.py writes `cpu`), copied into out/ with the runs."""
    f = SC.OUT / ("selfcheck-" + I2_BRANCH.split("/")[-1] + ".json")
    return json.loads(f.read_text()).get("cpu", "not recorded") if f.exists() else "self-check JSON not present"


def reproduction(seeds=REP_SEEDS):
    """I2: each droplet run of seeds 0-1 equals this machine's run of the same arm and seed on every statistic, to a
    relative 1e-9 (absolute 1e-12; NaN equals NaN; lists element-wise); FRAGILE printed, not gated. The droplet must have
    run the registered simulator files (its branch's commit against SIM_BASE)."""
    assert FRAGILE == frozenset({"ES1_by_third", "ES1_gap_thirds"}), "condition 2: no statistic exempted after I2 output"
    pok, prov = provenance(seeds=GO_SEEDS, branches=(I2_BRANCH,), job_list=JOB_LISTS["go"])
    noflag = exact_flag_problems(*REP.values(), seeds)
    L, ok = [f"- I2 machine CPU: {i2_cpu()} (branch {I2_BRANCH}); its commit {prov[0].get('commit')}, simulator files "
             f"vs {SIM_BASE[:8]}: {prov[0].get('simulator_diff_vs_' + SIM_BASE, prov[0].get('problem'))}; runs on the "
             f"branch complete: {pok}; this machine's runs whose job line lacks {EXACT_FLAG}: {noflag or 'none'}"], \
        pok and not noflag
    for tag, ref in REP.items():
        for s in seeds:
            f = C.out_path(tag, s)
            if not f.exists():
                L.append(f"- I2 {tag} seed {s}: not run"); ok = False; continue
            if not C.out_path(ref, s).exists():
                L.append(f"- I2 {ref} seed {s} (this machine): not run"); ok = False; continue
            a, b = json.loads(C.out_path(ref, s).read_text())["stats"], json.loads(f.read_text())["stats"]
            # Carried from overlay 1's Amendment 1 (21:59:14 UTC, 5 Nov: relative 1e-9, as rent.py's self-check) and
            # Amendment 2 (22:08:34 UTC: lists element-wise; FRAGILE printed, not gated), written into overlay 1b's s4
            # before any run of this registration. A key only the rented run carries counts as a difference.
            moved = [k for k in a if k in FRAGILE and not near(a[k], b.get(k))]
            if moved:
                L.append(f"- I2 {ref} seed {s}: rank-split extras moved (printed, not gated): "
                         + ", ".join(f"{k} (max rel {_rel(a[k], b.get(k)):.2e})" for k in moved))
            diff = [k for k in a if k not in FRAGILE and not near(a[k], b.get(k))]
            gated = [k for k in a if k not in FRAGILE]
            mx = max(((_rel(a[k], b.get(k)), k) for k in gated), default=(0.0, ""))
            extra = sorted(set(b) - set(a))
            if extra:
                diff += extra
            L.append(f"- I2 {tag} seed {s} (rented) against {ref} (this machine): {len(a)} keys, {len(diff)} differ"
                     + (f" ({', '.join(diff[:8])})" if diff else "")
                     + f"; largest relative difference on a gated statistic {mx[0]:.2e}" + (f" ({mx[1]})" if mx[0] else ""))
            ok &= not diff
    return ok, L


def stored_identity(seeds=GO_SEEDS):
    """I5 (printed, decides nothing): the rented spent runs against the stored flight-1 runs (old iAFM fit), every
    statistic outside IAFM_* and FRAGILE, to the I2 tolerance; the IAFM_* keys' largest relative move is printed."""
    L = []
    for tag, ref in STORED.items():
        for s in seeds:
            f, g = C.out_path(tag, s), C.out_path(ref, s)
            if not (f.exists() and g.exists()):
                L.append(f"- I5 {tag} seed {s}: not available"); continue
            a, b = json.loads(g.read_text())["stats"], json.loads(f.read_text())["stats"]
            ks = [k for k in a if not k.startswith("IAFM_") and k not in FRAGILE]
            d = [k for k in ks if not near(a[k], b.get(k))]
            ia = max(((_rel(a[k], b.get(k)), k) for k in a if k.startswith("IAFM_")), default=(0.0, ""))
            L.append(f"- I5 {tag} seed {s} against stored {ref}: {len(ks)} non-IAFM keys, {len(d)} differ beyond 1e-9"
                     + (f" ({', '.join(d[:8])})" if d else "") + f"; IAFM_* largest relative move {ia[0]:.2e} ({ia[1]})")
    return L


def _git(*a):
    return subprocess.run(["git", *a], cwd=Path(__file__).resolve().parent, capture_output=True, text=True)


JOB_REF = layout.history('an earlier commit')  # the registration commit: the job lists as registered (overlay 1b review condition 2)


def provenance(seeds=COUNTED_SEEDS, branches=COUNTED_BRANCHES, job_list=JOB_LISTS["counted"], job_ref=JOB_REF):
    """Condition 4: for each counted run, the droplet branch that pushed it, the commit that branch's machine ran (the
    parent of its self-check commit), its CPU, and whether the simulator files differ from SIM_BASE (they must not).
    Overlay 1b review condition 2: the commit the machine ran also carries the registered job list unchanged from
    job_ref (so the runs carry HARNESS_IAFM_EXACT=1, which the run JSON does not record), and its self-check CPU is
    recorded ("not recorded" fails). Reads git metadata only; no statistic."""
    rows, ok = [], True
    for br in branches:
        log = _git("log", "--format=%H %s", "origin/" + br).stdout.splitlines()
        sc = next((l.split()[0] for l in log if l.split(" ", 1)[1].startswith("Selfcheck")), None)
        if sc is None:
            rows.append({"branch": br, "problem": "no self-check commit"}); ok = False; continue
        ran = _git("rev-parse", sc + "^").stdout.strip()
        cpu_f = (layout.MODEL_REL + '/out/selfcheck-') + br.split("/")[-1] + ".json"
        cpu = json.loads(_git("show", f"{sc}:{cpu_f}").stdout or "{}").get("cpu", "not recorded")
        same = _git("diff", "--quiet", SIM_BASE, ran, "--", *SIM_FILES).returncode == 0
        jobs_same = _git("diff", "--quiet", job_ref, ran, "--", job_list).returncode == 0
        cpu_ok = isinstance(cpu, str) and cpu.strip() not in ("", "not recorded")
        # 6 Nov, found in the spent-seed pass (s8): git resolves an ls-tree path against the working directory (this
        # folder), so the repo-root path carried from score_overlay1.py listed nothing and every branch read incomplete.
        names = _git("ls-tree", "--name-only", "--full-name", "origin/" + br, "out/").stdout.split()
        runs = sorted(n.rsplit("/", 1)[-1] for n in names for t in (CAND, BASE) for s in seeds
                      if n.endswith(f"patterns-v7k-ee-{t}-seed{s}.json"))
        rows.append({"branch": br, "commit": ran, "cpu": cpu, "simulator_diff_vs_" + SIM_BASE: "empty" if same else "NOT EMPTY",
                     "job_list_vs_" + job_ref: "unchanged" if jobs_same else "CHANGED OR MISSING", "cpu_recorded": cpu_ok,
                     "runs": runs})
        ok &= same and jobs_same and cpu_ok
    have = sorted(r for row in rows for r in row.get("runs", []))
    want = sorted(f"patterns-v7k-ee-{t}-seed{s}.json" for t in (CAND, BASE) for s in seeds)
    if have != want:
        ok = False
    return ok, rows


def discard_counted(reason):
    """Condition 4 / PROCESS 38: delete any local counted output unread and log it."""
    gone = []
    for t in (CAND, BASE):
        for s in COUNTED_SEEDS:
            f = C.out_path(t, s)
            if f.exists():
                f.unlink(); gone.append(f.name)
    (SC.OUT / "overlay1b-counted-DISCARDED.json").write_text(json.dumps({"reason": reason, "deleted_unread": gone,
                                                                        "branches_not_read": list(COUNTED_BRANCHES)}, indent=1) + "\n")
    return gone


# --- the counted record --------------------------------------------------------------------------------------------

def _pooled(tag, key, seeds):
    v = [json.loads(C.out_path(tag, s).read_text())["stats"].get(key, float("nan")) for s in seeds]
    return np.asarray(v, float)


def record(cand, base, seeds, reg_rec):
    L = ["", "## The overlay's keys on the simulator (registration s4b)", ""]
    kept = reg_rec.get("counted_kept", []) if reg_rec else []
    moved = reg_rec.get("reported_not_counted", {}) if reg_rec else {}
    L.append("**headline (graded real tests among the overlay's keys):** " + (", ".join(kept) or "none") + " counted; "
             + "; ".join(f"{n}: {m['why']}" for n, m in moved.items() if n in HELD_OUT_YES) + "; LC_rho: graded "
             "report-only in targets.yaml, and its deciding key LC_rho_cr_mid has no registry entry.")
    L += ["", "**Pre-headline (STAGED-CHECK's 'counts at registration: yes'; rule band, 4 of 5 and the pooled mean; "
          "printed, decides nothing under):**", "", "| key | read on | band | arm | per seed | in band | pooled | pass |",
          "|---|---|---|---|---|---|---|---|"]
    out = {"pre_role_rule": {}, "fit": {}, "report_only": {}}
    for k, (key, b) in HELD_OUT_YES.items():
        for tag in (cand, base):
            v = _pooled(tag, key, seeds)
            n_in = int(((b[0] <= v) & (v <= b[1])).sum())
            ok = n_in >= 4 and b[0] <= v.mean() <= b[1]
            out["pre_role_rule"][f"{k}/{tag}"] = {"mean": float(v.mean()), "in_band": n_in, "ok": bool(ok)}
            L.append(f"| {k} | {key} | {SC._band_txt(b)} | {tag} | {' '.join(f'{x:+.3f}' for x in v)} | {n_in}/{len(v)} "
                     f"| {v.mean():+.3f} | {'pass' if ok else 'fail'} |")
            if k in BESIDE:
                bb, why = BESIDE[k]
                L.append(f"| {k} | {key} | {SC._band_txt(bb)} ({why}) | {tag} | | {int(((bb[0] <= v) & (v <= bb[1])).sum())}/{len(v)} "
                         f"| {v.mean():+.3f} | (beside) |")
    L += ["", "The base re-run is no null world for these clauses (it carries the same memory, latency and item-level "
          "mechanisms), so the pre-line reads each arm on its band; it is not a null-first test.", "",
          "**Fit bands (source-description, tuned use only: printed, never decide, PLAYBOOK 4.4):**", ""]
    a = apply_overlay()
    for k, key in FIT_BANDS.items():
        b = a["band"][k]
        for tag in ((cand,) if k.startswith("V8E") else (cand, base)):
            v = _pooled(tag, key, seeds)
            out["fit"][f"{k}/{tag}"] = {"mean": float(v.mean()), "band": list(b), "in": bool(b[0] <= v.mean() <= b[1])}
            L.append(f"- {k} (read on {key}) {tag}: pooled {v.mean():+.3f} in {SC._band_txt(b)}: "
                     f"{'in' if b[0] <= v.mean() <= b[1] else 'out'} ({int(((b[0] <= v) & (v <= b[1])).sum())}/{len(v)} seeds)"
                     + (f"; off the overlay it read {key if key == k else k} against {SC._band_txt(T.V8F_CALIB[k])}: "
                        f"{_pooled(tag, k, seeds).mean():+.3f}" if k in T.V8F_CALIB else ""))
    L += ["", "**Report-only (printed, never decide):**", ""]
    pend = T.STAGED_ESTIMAND_1["acceptance_pending_harness_change"]
    for k in REPORT_ONLY:
        for tag in (cand, base):
            v = _pooled(tag, k, seeds)
            cf = (f"; counterfactual on its staged gate {SC._band_txt(pend[k][0])} once the harness is built: "
                  f"{'in' if pend[k][0][0] <= v.mean() <= pend[k][0][1] else 'out'}") if k in pend else ""
            out["report_only"][f"{k}/{tag}"] = float(v.mean())
            L.append(f"- {k} {tag}: pooled {v.mean():+.3f}{cf}")
    return L, out


def verdict_string(ok_int, harmed, out, kept, spent=False):
    held = [k for k, (_, _) in HELD_OUT_YES.items() if out["pre_role_rule"][f"{k}/{CAND if not spent else GO_CAND}"]["ok"]]
    nfit = sum(v["in"] for k, v in out["fit"].items() if k.endswith("/" + (CAND if not spent else GO_CAND)))
    return (f"STAGED OVERLAY 1B (rig 3b; estimand-audit, value-harness; exact iAFM): {'APPLIED' if ok_int and not harmed else 'NOT APPLIED'}: "
            f"integrity {'held' if ok_int else 'BROKEN'}; vetoing harm {', '.join(harmed) or 'none'}; counted real tests "
            f"under {len(kept)} of the overlay's keys; pre-held-out {len(held)}/3 pass on the candidate "
            f"({', '.join(held) or 'none'}; not counted); fit bands {nfit}/4 in band on the candidate (not counted); report-only 6 printed.")


def pins_or_stop():
    """Condition 3: stop and report if the overlay or the target files moved since the review."""
    got, bad = sha_problems()
    bad += freeze_problems(apply_overlay())
    return got, bad


def seal(here=None):
    """Overlay 1 review condition 1, carried over, plus overlay 1b's review gate. Returns (open, reasons it is shut)."""
    import re
    here = here or Path(__file__).resolve().parent
    gof = here / "out" / "overlay1b-go.json"
    go = json.loads(gof.read_text()) if gof.exists() else {}
    integ = go.get("integrity") or {}
    why = []
    if go.get("go_pass") != "GO":
        why.append(f"go_pass {go.get('go_pass')!r} != 'GO'")
    if (go.get("summary") or {}).get("go") != "GO":
        why.append(f"score.run go {(go.get('summary') or {}).get('go')!r} != 'GO'")
    if (go.get("summary") or {}).get("harmed"):
        why.append("harm")
    if go.get("reproduction_ok") is not True:
        why.append("reproduction_ok is not true")
    if not isinstance(integ, dict) or integ.get("fails") != []:
        why.append("integrity.fails is not []")
    rv = here / "reviews" / REVIEW
    rtxt = rv.read_text() if rv.exists() else ""
    # Overlay 1b review, finding (3) (tightened under condition 2): the verdict line is exactly "Verdict: APPROVED" or
    # begins "Verdict: APPROVED WITH CONDITIONS", and no line in the file starts "Verdict: NOT APPROVED"; the Amendment
    # heading is exactly "## Amendment N" (N >= 1), with the "Review conditions met:" line inside that section.
    vl = [l.rstrip() for l in rtxt.splitlines()]
    if not any(l == "Verdict: APPROVED" or l.startswith("Verdict: APPROVED WITH CONDITIONS") for l in vl):
        why.append(f"no line 'Verdict: APPROVED' or 'Verdict: APPROVED WITH CONDITIONS...' in reviews/{REVIEW}")
    if any(l.startswith("Verdict: NOT APPROVED") for l in vl):
        why.append(f"a 'Verdict: NOT APPROVED' line in reviews/{REVIEW}")
    reg = (here / "reviews" / REG).read_text()
    amends = re.split(r"(?m)^(?=## )", reg)
    if not any(re.match(r"## Amendment [1-9][0-9]*[ \t]*\n", a) and re.search(r"(?m)^Review conditions met:", a)
               for a in amends):
        why.append("no '## Amendment N' section with a line 'Review conditions met:' in the registration")
    return not why, why


def main(argv):
    if "--discard-counted" in argv:
        gone = discard_counted(argv[argv.index("--discard-counted") + 1])
        print(f"discarded unread: {gone or 'nothing on disk'}")
        return 0
    got, bad = pins_or_stop()
    if bad:
        print("stopped (review condition 3): " + "; ".join(bad))
        return 4
    no_veto = sorted(SC.no_veto_set(True))
    if "--integrity" in argv:  # spent-seed GO pass, part 1 (registration s5)
        seeds = [int(x) for x in argv[argv.index("--integrity") + 1].split(",")]
        if any(s not in SC.IL1_SPENT_SEEDS for s in seeds):
            print("refused: the spent-seed pass reads spent seeds only")
            return 1
        ok, L, rec = integrity(GO_CAND, GO_BASE, seeds)
        ok2, L2 = reproduction()
        L5 = stored_identity(seeds)
        lines, summ = SC.run(build(seeds, GO_CAND, GO_BASE), standard=False, write=False)
        reg = SC.apply_target_registry(build(seeds, GO_CAND, GO_BASE))[1]
        RL, out = record(GO_CAND, GO_BASE, seeds, reg)
        v = verdict_string(ok and ok2, summ["harmed"], out, reg["counted_kept"], spent=True)
        go_pass = "GO" if ok and ok2 and not summ["harmed"] and summ.get("go") == "GO" else "NO-GO"
        txt = "\n".join(["# Staged overlay 1b: spent-seed GO pass (seeds 0-4; reviewers: spent values)", "",
                         f"harm reference {HARM_REF} sha256 {HARM_REF_SHA}", "", "## Integrity", "", *L, *L2, "",
                         "## I5: against the stored flight-1 runs (printed, decides nothing)", "", *L5, "",
                         "## Standing scorer (harm, registry)", "", *lines, *RL, "", f"**{v}**",
                         f"**GO pass: {go_pass}** (score.run go: {summ.get('go')})"])
        (SC.OUT / "overlay1b-go.md").write_text(txt + "\n")
        (SC.OUT / "overlay1b-go.json").write_text(json.dumps({"go_pass": go_pass, "integrity": rec, "reproduction_ok": ok2, "summary": summ, "sha256": got, "no_veto": no_veto, "counted_kept": reg["counted_kept"],
                                                             "record": out, "verdict": v}, indent=1, default=SC._js) + "\n")
        print(txt)
        return 0 if ok and ok2 and not summ["harmed"] else 1
    # counted seeds 72-76
    ok_seal, why = seal()
    if not ok_seal:
        print("refused (sealed, PROCESS 38): counted seeds are read only after an exact GO with no integrity failure, "
              "I2 reproduced, a review line starting 'Verdict: APPROVED', and an Amendment recording the review's "
              "conditions as met; missing: " + "; ".join(why))
        return 3
    if any(not C.out_path(t, s).exists() for t in (CAND, BASE) for s in COUNTED_SEEDS):
        print("refused: counted runs incomplete")
        return 2
    pok, prov = provenance()
    if not pok:
        print("refused (review condition 4): counted runs' provenance incomplete or simulator files changed: "
              + json.dumps(prov))
        return 5
    reg = SC.apply_target_registry(SPEC)[1]
    go = json.loads((SC.OUT / "overlay1b-go.json").read_text())  # review 1b condition 1: the GO record the pins compare against
    if no_veto != go.get("no_veto") or reg["counted_kept"] != go.get("counted_kept"):
        print("stopped (review condition 3): the no-veto set or counted_kept differs from the GO pass's")
        return 4
    ok, L, rec = integrity(CAND, BASE, COUNTED_SEEDS)
    lines, summ = SC.run(SPEC)
    RL, out = record(CAND, BASE, COUNTED_SEEDS, reg)
    v = verdict_string(ok, summ["harmed"], out, reg["counted_kept"])
    PL = ["## Provenance of the counted runs (review condition 4)", "",
          f"targets.py / targets.yaml sha256 at scoring: {got['targets.py']} / {got['targets.yaml']} (equal to the review's)", ""]
    PL += [f"- {r['branch']}: commit {r.get('commit')}, CPU {r.get('cpu')}, simulator files vs {SIM_BASE}: "
           f"{r.get('simulator_diff_vs_' + SIM_BASE)}; runs {', '.join(r.get('runs', []))}" for r in prov]
    WL = ["", "## How to read this result (review condition 6)", "",
          "- (a) The pre-held-out clause is not counted under: it is printed, and decides nothing.",
          "- (b) The harm check is f1occ against base-f1 (here ov1b against ov1b-base). None of the 11 patterns the overlay touches can veto, so the "
          "overlay can neither cause nor hide a vetoing harm; a veto would be a flight-1 finding (re-open), not a "
          "defect of the overlay.",
          "- (c) APPLIED certifies that the overlay was implemented as registered (I1, I3, I4), not that the corrections "
          "are true or that the model passes anything.",
          "- (d) The base also passes the sign bands: they do not tell the candidate from the base.",
          "- (e) The IL1 and Z3 flips are changes to the rules and bands, not to the model. On 72-76 IL1's off column is "
          "the stored full rule, so an IL1 flip mixes clause change with this overlay's band change.",
          f"- (f) IL1_d1's band in force after APPLIED: (0, inf) (STAGED_MAPPING_1), beside flight 1's re-derived "
          f"{SC._band_txt(tuple(T.STAGED_GRADES_1['IL1_d1']))}, which stays the band of flight 1's statement.",
          "- (g) Seeds 62-66 (flight 1) and 72-76 are two batches on one model, not independent confirmations. That "
          "the exact iAFM fit changes no learner was shown on spent seeds 0-4 by I5 (0 non-IAFM differences against the "
          "stored flight-1 runs), not on 72-76; none of the overlay's keys is an IAFM key.",
          "- (h) The entry credits only the criteria this overlay moves (the two items' STAGED -> "
          "APPLIED), not f1occ's no-harm again.",
          "- Overlay 1b review condition 4 (wording only, added at write-up): this file and its .json are the only source "
          "of the counted verdict; the APPLIED string in out/overlay1b-go.* is the spent-seed rehearsal's and is never "
          "quoted as the verdict.",
          "- Overlay 1b review condition 3: corrects; every stored flight-1 IAFM_* value (counted 62-66 "
          "included) comes from an unconverged fit, its between-learner SDs are not to be quoted, and no C1/C2 verdict "
          "changes (no verdict, target or band reads IAFM_sd_*)."]
    txt = "\n".join(["# Staged overlay 1b: counted result (seeds 72-76)", "", f"harm reference {HARM_REF} sha256 {HARM_REF_SHA}",
                     "", *PL, "", "## Integrity", "", *L, "", "## Standing scorer (harm, registry)", "", *lines, *RL, "",
                     f"**{v}**", *WL])
    (SC.OUT / "overlay1b-RESULT.md").write_text(txt + "\n")
    (SC.OUT / "overlay1b-RESULT.json").write_text(json.dumps({"integrity": rec, "summary": summ, "record": out,
                                                             "verdict": v, "provenance": prov, "sha256": got}, indent=1, default=SC._js) + "\n")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
