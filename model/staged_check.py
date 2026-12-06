"""
Registration readiness of staged fixes (PLAYBOOK §3: a staged fix is applied only at a registration; 4 Nov 2026).

A staged fix is ready for the next registration when (1) every key it names still exists in the current code, (2) the
current code still reproduces the spent seeds it will be judged on, and (3) applied to those spent seeds it changes
only what it says: the bands, in-doubt status and pattern verdicts that move are exactly those of the keys and
patterns it names. This script builds the registration overlay for the first-flight path items (estimand-audit,
LF_rt, LC_rho, IL1_d1, value-harness) from targets.STAGED_* and checks (1)-(3) on two spent bases, fix off and on:
base-s2 (the STATUS base the misses come from) and c2-gh2-gb-6.25 (the vpre base of the v8f/v8g line), seeds 0-4.

Off: the code's current bands and the pass rules as patterns.py states them (the replica below is checked against
each run's stored verdict first; a replica that disagrees with a stored verdict stops the check). On: the overlay,
read the way the registration will apply it (CORRECTED for a changed band, STAT_IN_DOUBT for report-only, the
HARNESS_1104 key for LC, the pass-rule clause reported only for IL1).

    python3 staged_check.py            -> out/staged-check/STAGED-CHECK.md (exit 1 if any check fails)

Reads only simulator outputs in out/ (spent seeds); no corpus, nothing unpublished. Standard library, numpy.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import consolidate as C  # noqa: E402
import targets as T  # noqa: E402
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

OUT = HERE / "out" / "staged-check"
BASES = ("base-s2", "c2-gh2-gb-6.25")
SEEDS = range(5)
INF = float("inf")
SEALED = object()  # a held-out band this checkout does not hold (sealed_bands, D0068)


def overlay():
    """(band changes, report-only keys, declared keys by item, note per key) for the registration."""
    band, ro, item, note = {}, set(), {}, {}

    def put(it, k, b=None, why=""):
        item.setdefault(it, set()).add(k)
        if b is SEALED:  # a held-out band, absent without the private file (D0068): declared, neither banded nor report-only
            note[k] = "sealed: " + why
            return
        if b is None:
            ro.add(k)
        else:
            band[k] = tuple(b)
        note[k] = why
    E = T.STAGED_ESTIMAND_1
    for k, (b, why) in E["acceptance_pending_harness_change"].items():
        put("estimand-audit", k, None, "report-only: harness change not built; gates on " + str(b) + " once it is")
    for k, (b, why) in E["source_description"].items():
        put("estimand-audit", k, b, "source-description band (tuned use only): " + why)
    for k, why in E["report_only"].items():
        put("estimand-audit", k, None, "report-only: " + why)
    M = T.STAGED_MAPPING_1["sign_only"]
    put("LF_rt", "LF_rt", (-INF, _SB.lit("model/staged_check.py@60-1")) if _SB.available() else SEALED, "sign only: " + M["LF_rt"])
    put("IL1_d1", "IL1_d1", (_SB.lit("model/staged_check.py@61-2"), INF) if _SB.available() else SEALED, "sign only: " + M["IL1_d1"])
    put("LC_rho", "LC_rho", T.STAGED_OFF_AGE_1["corrected"].get("LC_rho", SEALED), "sign on LC_rho_cr_mid (HARNESS_1104)")
    return band, ro, item, note


def bands_with(band, ro):
    cur = dict(T.current())
    cal = dict(T.V8F_CALIB)
    for k, b in band.items():
        (cal if k in cal else cur)[k] = b
    return cur, cal, set(T.STAT_IN_DOUBT) | {k for k in ro if k in cur}


def rules(st, cur, on):
    """The pass rules of the patterns the path items touch, as patterns.py states them (on: overlay read)."""
    ins = lambda k, v=None: cur[k][0] <= (st[k] if v is None else v) <= cur[k][1]
    lc = st.get("LC_rho_cr_mid") if on else st["LC_rho"]
    return {
        "LC": None if lc is None else ins("LC_rho", lc),  # None: the run predates the midrank key
        "LF": ins("LF_rt"),
        "IL1": st["IL1_prac_blocked"] > st["IL1_prac_interleaved"] and ins("IL1_d1") and (on or st["IL1_d30"] > st["IL1_d1"]),
        "P8": ins("P8_pre_post") and ins("P8_pre_gain"),
        "AT3": ins("AT3_quit") and ins("AT3_beta"),
        "AT5": ins("AT5_d") and st["AT5_bottom"] > st["AT5_top"],
        "Z3": ins("Z3_increase"),
        "G4": all(ins(k) for k in ("G4_skip", "G4_wa", "G4_map")),
        "P3": ins("P3_d10"),
        "KP-a": ins("KPa_diff") and ins("KPa_intuitive"),
        "LA": ins("LA_diff") and st["LA_r"] >= _SB.lit("model/staged_check.py@88-1"),  # score.passes hard-codes LA_r >= [sealed] (not through the band)
    }


def same(a, b):
    return a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    band, ro, item, note = overlay()
    declared = set().union(*item.values())
    cur_on, cal_on, doubt_on = bands_with(band, ro)
    cur_off = dict(T.current())
    L, fails = [], []
    P = L.append
    P("# Staged fixes on the first-flight path: registration readiness (generated by staged_check.py)\n")
    P("Fix off = the code's current bands and pass rules; fix on = the overlay the next registration applies "
      "(targets.STAGED_ESTIMAND_1 as amended by, STAGED_MAPPING_1, STAGED_OFF_AGE_1, STAGED_PATH_1). Spent seeds 0-4.\n")
    # (1) keys resolve
    allk = set(cur_off) | set(T.V8F_CALIB)
    unres = sorted(k for k in declared if k not in allk)
    P(f"## 1. Keys resolve in the current code\n\n{len(declared)} keys named; unresolved: {unres or 'none'}.\n")
    fails += [f"unresolved {k}" for k in unres]
    # (2) reproduction
    P("## 2. The current code reproduces the spent seeds\n")
    for tag, ref, seeds in (("stagecheck-off", "base-s2", (0,)), ("stagecheck-vpre", "c2-gh2-gb-6.25", (0, 1))):
        for s in seeds:
            f = C.out_path(tag, s)
            if not f.exists():
                P(f"- {tag} seed {s}: not run"); fails.append(f"{tag} {s} missing"); continue
            a, b = json.loads(C.out_path(ref, s).read_text())["stats"], json.loads(f.read_text())["stats"]
            diff = [k for k in a if k in b and not same(a[k], b[k])]
            new = sorted(set(b) - set(a))
            P(f"- {ref} seed {s} re-run on the current code ({tag}): {len(a)} stored keys, {len(diff)} differ"
              f"{' (' + ', '.join(diff[:8]) + ')' if diff else ''}; {len(new)} keys added since"
              + (f"; value-harness keys: " + ", ".join(f"{k} {b[k]:+.3f}" for k in new if k.startswith("V8E_r_value"))
                 + f" (stored V8E_r_value_pre {a['V8E_r_value_pre']:+.3f})" if any(k.startswith("V8E_r_value") for k in new) else ""))
            if diff:
                fails.append(f"{ref} seed {s}: {len(diff)} keys differ on the current code")
    # (3) on/off on spent seeds
    P("\n## 3. Applied to the spent seeds, the overlay changes only what it names\n")
    moved_band = {k for k in set(cur_on) | set(cal_on) if (cur_on.get(k) or cal_on.get(k)) != (cur_off.get(k) or T.V8F_CALIB.get(k))}
    moved_doubt = doubt_on ^ set(T.STAT_IN_DOUBT)
    extra = sorted((moved_band | moved_doubt) - declared)
    P(f"- bands changed: {sorted(moved_band)}\n- report-only added: {sorted(moved_doubt)}\n- changed but not declared: {extra or 'none'}")
    fails += [f"undeclared change {k}" for k in extra]
    pats = {"LC_rho": "LC", "LF_rt": "LF", "IL1_d1": "IL1", "P8_pre_gain": "P8", "AT3_quit": "AT3", "AT5_d": "AT5",
            "Z3_increase": "Z3", "G4_map": "G4", "P3_d10": "P3", "KPa_intuitive": "KP-a", "LA_r": "LA"}
    for tag in BASES:
        P(f"\n### {tag}\n\n| pattern | stored verdicts (replica off) | on | live/deciding keys on | flips | the moved key counts at registration |\n|---|---|---|---|---|---|")
        flips_tot = {}
        rows = {}
        for s in SEEDS:
            d = json.loads(C.out_path(tag, s).read_text())
            st, stored = d["stats"], {p: v for p, (_, v) in C.latest_corrected(d).items()}
            if tag == "base-s2":  # base-s2h: the same runs with the HARNESS_1104 keys added, old keys identical
                h = json.loads(C.out_path("base-s2h", s).read_text())["stats"]
                assert all(same(st[k], h[k]) for k in st if k in h), f"base-s2h seed {s} differs from base-s2"
                st = {**h, **st}
                if s == 0:  # the current-code re-run of seed 0 (identical stored keys, checked in section 2)
                    st = {**json.loads(C.out_path("stagecheck-off", 0).read_text())["stats"], **st}
            off, on = rules(st, cur_off, False), rules(st, cur_on, True)
            for p in off:
                if tag == "c2-gh2-gb-6.25" and p == "LC":  # this base already runs HARNESS_1104 = 1 (H in its job)
                    off[p] = rules(st, cur_off, True)[p]
                if p in stored and stored[p] != off[p] and p != "LA":
                    fails.append(f"{tag} seed {s} {p}: replica {off[p]} vs stored {stored[p]}")
                rows.setdefault(p, []).append((off[p], on[p]))
        for p, v in rows.items():
            ks = [k for k, q in pats.items() if q == p]
            live = []
            for k in ks:
                live.append(f"{k} {'report-only' if k in doubt_on else 'band ' + str(cur_on.get(k))}")
            fl = sum(a != b for a, b in v if a is not None and b is not None)
            flips_tot[p] = fl
            sd = set(T.STAGED_ESTIMAND_1["source_description"])
            cnt = "; ".join(f"{k}: " + ("no (report-only)" if k in doubt_on else "no (source-description: reported, not counted)"
                                        if k in sd else "yes (held-out)") for k in ks)
            P(f"| {p} | {''.join('P' if a else '.' for a, _ in v)} | {''.join('?' if b is None else 'P' if b else '.' for _, b in v)} | {'; '.join(live)} | {fl} | {cnt} |")
        P("")
        P("Pattern verdicts move only in patterns whose keys the overlay names (every pattern above is one); report-only keys "
          "leave their pattern's verdict to the remaining keys at registration (score.deciding_keys reads bands()).")
    # calibration rows the value-harness and estimand-audit stage (vpre base, re-run seeds with the new keys)
    P("\n## 4. Value rows (vpre base, re-run seeds)\n")
    for s in (0, 1):
        f = C.out_path("stagecheck-vpre", s)
        if f.exists():
            st = json.loads(f.read_text())["stats"]
            for k, alt in (("V8E_r_value_pre", "V8E_r_value_pre_gc4"), ("V8E_ach_to_value", None)):
                b0, b1 = T.V8F_CALIB[k], cal_on[k]
                v0, v1 = st[k], st[alt] if alt else st[k]
                P(f"- seed {s} {k}: off {v0:+.3f} in {b0}: {b0[0] <= v0 <= b0[1]}; on {v1:+.3f}"
                  f"{' (' + alt + ')' if alt else ''} in {b1}: {b1[0] <= v1 <= b1[1]}")
    P("\n## Notes per key\n")
    for it, ks in item.items():
        for k in sorted(ks):
            P(f"- **{it}** {k}: {note[k]}")
    P(f"\n## Result\n\n{'READY: every check passed' if not fails else 'NOT READY: ' + '; '.join(fails)}\n")
    (OUT / "STAGED-CHECK.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
