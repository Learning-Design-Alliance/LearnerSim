"""
Age runs: the model run at each off-age held-out target's source age (step 2; the simulator target
registration of 11 Nov 2026, reviews/2026-11-11-simulator-targets-registration.md). Built and smoke-tested here;
scored only by that registration's counted run, on its own seeds, after its review.

What it does. world.py's switch AGE_CYCLES = c (default 0, byte-identical off) makes build() run the cohort through c
two-grade cycles of the v7b age machinery (start_adolescence, new_cycle; AGE_MS moves it to a middle school at grade 7)
before the year patterns.py reads. So one patterns.py run per cycle reads every statistic at that cycle's ages; each
target in AGE_SPEC reads its own statistic from the run of its cycle. Three configurations cover the twelve targets.

The age rule (fixed before any run; out/ledger/prior-targets-registration.json): a harness reads its statistic in the
second half of the patterns year (days 180-360), so at ages 9.5 + 2c to 10.5 + 2c, centre 10 + 2c. A target goes to the
cycle whose centre is nearest the midpoint of its source's age range; a tie goes to the younger cycle (nearer the ages
the model was calibrated at). Pooled, unrecorded, adult and under-8 sources get no age run (NO_AGE_RUN): the machinery
has no adult mode and cannot start younger than 8.5.

The model (REGISTERED_MODEL + MODEL_HARNESS; the final registration, reviews/2026-11-11-simulator-targets-registration.md,
section 2, amended under B1) is pf2 + V8_ADOL=1: the bundle pre-flight's candidate stack (preflight2.SIM_SWITCHES and
SIM_HARNESS, GO on seeds 77-81) with world.V8_ADOL = 1 (part 3: the value stack in adolescence mode, teacher
support counted once; derivation in world.py's comment), without which world.py refuses the stack in adolescence mode.
--check asserts the full override string of every cycle against REGISTERED_MODEL, and REGISTERED_MODEL against
preflight2.py's text, so a change to either is caught; AGE_CYCLES is the only other switch.

The band each verdict reads (B2) is AGE_BAND: the original source's band, read at the source's age, never a band
adopted from evidence at another age (B1_test, TG_routine), and for AT5_d the re-derived band of its own source. Each
target carries its partial-age, school-timing and value-stack flags (C3-C5, FLAGS), reported beside its reading;
a flag never makes a reading NOT READ (that is reserved for an absent or non-finite statistic).

    python3 age_runs.py --check              AGE_SPEC against targets.yaml, the age rule, the harness keys, preflight2
    python3 age_runs.py --jobs --seeds 0 --out <dir>    one job line per (cycle, seed); outputs go to <dir>, never out/
    python3 age_runs.py --jobs ... --stack base           DIAGNOSTIC: world.py defaults (see override())
    python3 age_runs.py --smoke <dir> [--seeds s,...]   presence and finiteness of each target's statistic in <dir>'s
                                             outputs on every named seed (default the counted seeds, COUNTED_SEEDS: all
                                             five per cycle, C9); no value is printed, written or returned

Controls and what it does not do. The smoke check reads a statistic's presence and whether it is a finite number, never
its value: no counted number is read before the registration's counted run. No conversion of a source band to the
model's age is made: an age run reads the source's own band at the source's age, which is what step 2 asks.
What the age machinery itself gets right at those ages (capacity growth, puberty, middle-school move) is unvalidated
(mechanisms.yaml age-development: validation none at every level), and part 3 (V8_ADOL, the value stack made
compatible with adolescence mode) is built but unvalidated, and under V8F value's parts are cohort z-scores, so a cohort
age trend in value comes only through V8_ADOL's offset: a value-based statistic read in an age run inherits all three.

Firewall (C1). The age-run values of held-out keys never inform V8_ADOL, AGE_CYCLES / AGE_MS, any age-dependent
constant, or any band, grade or age-status decision; the counted outputs stay outside out/ (jobs() moves each file to
<dir> as soon as it is written) and no calibration reads them.
"""
from __future__ import annotations

import ast
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MODEL_SWITCHES = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,"
                  "GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,STATE_HL_SHORT=0.001")
MODEL_HARNESS = ("patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,"
                 "patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1,patterns.HARNESS_IAFM_EXACT=1")
# The registered model's switches (B1): pf2 + V8_ADOL=1. A literal, so --check can compare the override
# every job runs against the registration rather than against itself.
REGISTERED_MODEL = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,"
                    "GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,STATE_HL_SHORT=0.001,"
                    "V8_ADOL=1")
# The counted seeds (holdout.yaml: 102-106 reserved for this registration, C9). The counted smoke needs all five.
COUNTED_SEEDS = (102, 103, 104, 105, 106)
VERSION = "v7k-ee"  # patterns.VERSION's stem; the output file is patterns-<VERSION>-<TAG>-seed<s>.json

# The twelve held-out targets whose source names an age the machinery can reach (target_registry.py --summary:
# held-out, age_status OFF or PART). (source age range low, high, as read from estimand.population_age), cycle by the rule,
# the statistic key the run reads (patterns.py), and a note on the age reading.
AGE_SPEC = {
    "G2_partial": ((12.0, 14.0), 1, "G2_partial", "Baker et al. 2004: ages about 12-14 (the band is Baker's own 95% CI)"),
    "G3_pap": ((12.0, 14.0), 1, "G3_pap", "Cognitive Tutor studies ages about 12-14"),
    "IL1_d1": ((12.0, 13.0), 1, "IL1_d1", "Rohrer et al. 2015 grade 7 (the band's on-age stratum is still being decided)"),
    "AT5_d": ((14.0, 15.0), 2, "AT5_d", "Yeager US ninth graders (Sisk's pooled half has no age)"),
    "B1_test": ((11.5, 18.0), 2, "B1_test", "secondary education, grades 6/7-12"),
    "H1_bottom_1101b": ((14.0, 15.0), 2, "H1_bottom_1101b", "Wood & Wood 1999: 42 UK pupils aged 14-15"),
    "H1_top_1101b": ((14.0, 15.0), 2, "H1_top_1101b", "as H1_bottom_1101b"),
    "M4_density": ((12.45, 13.77), 2, "M4_density", "Dutch secondary years 1-2, M age 13.11 (SD 0.66): M +/- 1 SD"),
    "TG_routine": ((13.0, 14.0), 2, "TG_routine", "Schwartz et al. 2011: grade 8"),
    "TK_trap": ((12.0, 14.0), 2, "TK_trap", "Sadler et al. 2013: grades 7-8, 78% grade 8 (midpoint taken as 13.5)"),
    "Z3_increase": ((13.0, 14.0), 2, "Z3_increase", "ASSISTments grade 8"),
    "N2_bottom": ((15.0, 17.0), 3, "N2_bottom", "grades 10-11, remedial high-school courses"),
}
# TK_trap: the midpoint is weighted to grade 8 (78%): 13.5 rather than 13.0, which would tie and go to cycle 1.
MIDPOINT_OVERRIDE = {"TK_trap": 13.5}
# Same-run reads (descriptive: tuned or diagnostic targets whose source age the same three runs reach; they are
# reported, never scored, by the registration). The six DC keys and RE4_coef / RE4_r were dropped (C5): they are
# explore_selfconcept.py statistics, which these patterns.py jobs do not produce.
DESCRIPTIVE = {
    1: ("G2_share", "G3_value"),
    2: ("H1_bottom", "H1_top", "M4_isolates", "TG_ratio", "V8E5_effort_on_value_given_sc"),
    3: ("N2_overall", "V8F_TE3_effort_given_sc", "Z1_answer_test", "Z1_hint_test"),
}
# Descriptive reads that read value itself (C5): flagged "value-stack gap" beside their reading.
VALUE_GAP = ("G3_value", "V8E5_effort_on_value_given_sc", "V8F_TE3_effort_given_sc")
VALUE_GAP_FLAG = ("value-stack gap: V8_ADOL does not carry LOW_W's moderation of the support deviation, and under V8F a "
                  "cohort-wide age trend reaches value only through f_adol (unvalidated)")
# The one-line note on the twelve (C5): none reads value directly; value enters each through skipping and optional work.
VALUE_NOTE_12 = ("value enters through skipping and optional work (world.py school_day under V8E2), so the reading "
                 "inherits V8_ADOL's gaps")

# The band each age-run verdict reads (B2): (band, view, source of the band, the clause whose band it is). The
# original source's band at the source's age; never a band adopted from evidence at another age. --check holds each
# against targets.yaml (live: the entry's `band`; re-derived: its clause's band_task band).
AGE_BAND = {
    "G2_partial": ((-0.55, -0.09), "live", "Baker, Corbett, Koedinger & Wagner 2004 (95% CI of the partial r)", "size"),
    "G3_pap": ((-0.10, 0.10), "live", "Baker et al. 2008", "no-effect"),
    "IL1_d1": ((0.20, 0.70), "live", "Rohrer, Dedrick & Stershic 2015, with Brunmair & Richter 2019", "size"),
    "AT5_d": ((0.02, 0.14), "re-derived", "Sisk et al. 2018 MA2, d .08 [.02, .14] (band task re-derived 5 Nov; applies "
              "from this registration; the same source as the live band [-0.02, 0.15])", "size"),
    "B1_test": ((0.05, 0.30), "live", "Korpershoek et al. 2020 (secondary education); not Seol & Jung 2013's "
                "[0.20, 0.43], which is on-age evidence at about age 10, not at the age the run reads", "size"),
    "H1_bottom_1101b": ((0.05, 0.20), "live", "Wood & Wood 1999", "size"),
    "H1_top_1101b": ((0.18, 0.40), "live", "Wood & Wood 1999", "size"),
    "M4_density": ((0.03, 0.29), "live", "van Rijsewijk et al. 2018", "size"),
    "TG_routine": ((-0.08, 0.08), "live", "Schwartz, Chase, Oppezzo & Chin 2011 (grade 8); not Ashman et al. 2020's "
                   "[-0.33, -0.08], which is Year 5 (about age 10)", "no-effect"),
    "TK_trap": ((1e-09, math.inf), "live", "Sadler et al. 2013 (sign: the sign rule, section 6)", "dir"),
    "Z3_increase": ((0.03, 0.15), "live", "Feng, Heffernan & Koedinger 2009", "size"),
    "N2_bottom": ((-0.05, math.inf), "live", "Bursztyn & Jensen 2015 (the pooled band, kept by)", "dir"),
}

# Per-target flags (C3, C4), reported beside each reading, never NOT READ. The rule's clock is the source's ages
# in AGE_SPEC (not the model's grades); the model's world.age() puts grade g at ages g + 5.5 to g + 6.5 and a harness
# reads only the second year of a cycle, so the read year is grade 6 (cycle 1), 8 (cycle 2), 10 (cycle 3). The cohort
# moves to a middle school at the start of model grade 7 (cycle 2, age 12.5); AGE_MS is not read at AGE_CYCLES 1, and
# the model has no move to a high school.
FLAGS = {
    "G2_partial": ("partial age: reads 11.5-12.5 (model grade 6), the youngest half-year of the source's 12-14",
                   "school timing: the source's pupils are in middle school; cycle 1 reads an elementary setting"),
    "G3_pap": ("partial age: reads 11.5-12.5 (model grade 6), the youngest half-year of the source's 12-14",
               "school timing: the source's pupils are in middle school; cycle 1 reads an elementary setting"),
    "IL1_d1": ("partial age: the source is grade 7; the read year is model grade 6 (ages overlap 12.0-12.5 only)",
               "school timing: the source's pupils are in middle school; cycle 1 reads an elementary setting"),
    "AT5_d": ("partial age: the source is grade 9; the read year is model grade 8 (ages overlap 14.0-14.5 only)",
              "school timing: the source's ninth graders have just entered high school, which the model does not have"),
    "B1_test": ("partial age: grades 6/7-12 read at model grade 8 only (13.5-14.5); by the ages in AGE_SPEC (midpoint "
                "14.75) the rule gives cycle 2, by the model's grade clock (grades 6.5-12, ages 12.0-18.5, midpoint "
                "15.25) it would give cycle 3; the rule's clock is the ages",
                "school timing: secondary-school sources read in the model's second middle-school year"),
    "H1_bottom_1101b": ("partial age: UK Year 10, ages 14-15, read at 13.5-14.5 (overlap 14.0-14.5)",
                        "school timing: read 1-2 years after the model's school move; the UK pupils are about 3 "
                        "years past theirs (at 11)"),
    "H1_top_1101b": ("partial age: UK Year 10, ages 14-15, read at 13.5-14.5 (overlap 14.0-14.5)",
                     "school timing: read 1-2 years after the model's school move; the UK pupils are about 3 years "
                     "past theirs (at 11)"),
    "M4_density": ("partial age: M 13.11 (SD 0.66), 12.45-13.77, read at 13.5-14.5 (overlap 13.5-13.77)",
                   "school timing: Dutch secondary years 1-2; the model's first two middle-school years match roughly"),
    "TG_routine": ("partial age: grade 8 (13-14) read at 13.5-14.5 (model grade 8; overlap 13.5-14.0)",
                   "school timing: US grade 8, middle school; the model's second middle-school year"),
    "TK_trap": ("partial age: grades 7-8 (78% grade 8) read at 13.5-14.5 (model grade 8; overlap 13.5-14.0)",
                "school timing: middle school; the model's second middle-school year"),
    "Z3_increase": ("partial age: grade 8 (13-14) read at 13.5-14.5 (model grade 8; overlap 13.5-14.0)",
                    "school timing: US grade 8, middle school; the model's second middle-school year"),
    "N2_bottom": ("partial age: grades 10-11 (15-17) read at 15.5-16.5 (model grade 10)",
                  "school timing: the source's pupils are in high school, which the model does not have (its "
                  "cohort is in its third and fourth middle-school years)"),
}

# The uncertainty readout (C6): target_uncertainty.record on the entry carrying the AGE_BAND band (the live
# record; AT5_d's band replaced by its re-derived one). For these twelve, off-age held-out keys, every record is
# direction-only (UNCERTAINTY 7.2): implausibility is 0 or infinity (sign kept or broken) and is reported as
# "direction-only". The per-seed SD does not enter model_var (model_var = 0): it is reported beside the readout as
# Monte Carlo error; for a direction-only record model_var could not change the readout anyway.
MODEL_VAR = 0.0

# Where the statistic a key's verdict reads is a differently named key under MODEL_HARNESS (patterns.main's v5a block:
# HARNESS_1104 reads Z1 on the unit test).
STAT_KEY = {"Z1_answer_test": "Z1_answer_test_unit", "Z1_hint_test": "Z1_hint_test_unit"}
# Off-age held-out targets with no age run, and why (the registration lists them).
NO_AGE_RUN = {
    "KPa_intuitive": "university (no adult mode)", "LC_rho": "upper-level undergraduates (no adult mode)",
    "TF_ratio": "undergraduates (no adult mode)", "P10_spurt": "data ages 4-8 (below the model's 8.5 start)",
    "P10_var_ratio": "data ages 4-8 (below the model's 8.5 start)", "KPg_gap": "ages 5-16, one interview sample (no single age)",
    "AT3_quit": "pooled, ages 5-42", "LA_r": "pooled across education levels", "LA_diff": "pooled (its band contains the age stratum)",
    "P8_pre_gain": "pooled", "RF1_d": "pooled", "G4_wa": "not recorded",
    "IAFM_delta": "27 datasets, 8 upper elementary, the rest middle school to college",
    "IAFM_delta_positive": "as IAFM_delta", "IAFM_theta": "as IAFM_delta", "IAFM_theta_below_mastery": "as IAFM_delta",
}


def centre(c: int) -> float:
    return 10.0 + 2.0 * c


def rule_cycle(lo: float, hi: float, key: str = "") -> int:
    m = MIDPOINT_OVERRIDE.get(key, (lo + hi) / 2)
    return min(range(0, 4), key=lambda c: (abs(centre(c) - m), c))


def tag(c: int, stack: str = "model") -> str:
    return f"agec{c}" + ("" if stack == "model" else f"-{stack}")


def override(c: int, stack: str = "model") -> str:
    """stack "model": the registered model, REGISTERED_MODEL (pf2 + V8_ADOL=1, B1). stack "base":
    world.py's defaults, a DIAGNOSTIC only (11 Nov smoke, run while world.py still refused the V8E / V8E2 value stack with
    adolescence on, "V8E with adolescence counts support twice (TV_W): out of scope"). It never stands in for the model."""
    return ",".join(x for x in ((REGISTERED_MODEL if stack == "model" else ""), f"AGE_CYCLES={c}", MODEL_HARNESS) if x)


def registered_override(c: int) -> str:
    """The full override string the registration names for cycle c (B1): pf2 + V8_ADOL=1, AGE_CYCLES, the harness."""
    return ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,"
            "OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,STATE_HL_SHORT=0.001,V8_ADOL=1,"
            f"AGE_CYCLES={c},"
            "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,"
            "patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1,patterns.HARNESS_IAFM_EXACT=1")


def readout_record(k: str, e: dict) -> dict:
    """The uncertainty record a key's readout uses (C6): target_uncertainty.record on the entry with its AGE_BAND band."""
    import target_uncertainty as TU
    (lo, hi), _, _, _ = AGE_BAND[k]
    return TU.record(k, dict(e, band=[lo, hi]), staged=False)


def _preflight2_strings() -> dict:
    tree = ast.parse((HERE / "preflight2.py").read_text())
    out = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            if n.targets[0].id in ("SIM_SWITCHES", "SIM_HARNESS"):
                out[n.targets[0].id] = ast.literal_eval(n.value)
    return out


def check() -> list:
    import target_registry as R
    ents = R.entries(R.load())
    fns = R.harness_functions()
    P = []
    pf = _preflight2_strings()
    if pf.get("SIM_SWITCHES") != MODEL_SWITCHES or pf.get("SIM_HARNESS") != MODEL_HARNESS:
        P.append("MODEL_SWITCHES / MODEL_HARNESS differ from preflight2.SIM_SWITCHES / SIM_HARNESS")
    if REGISTERED_MODEL != f"{pf.get('SIM_SWITCHES')},V8_ADOL=1":
        P.append("REGISTERED_MODEL is not preflight2.SIM_SWITCHES + ',V8_ADOL=1' (B1)")
    cycles = sorted({v[1] for v in AGE_SPEC.values()})
    for c in cycles:  # the full override string every counted job runs (B1), not only its pf2 prefix
        if override(c) != registered_override(c):
            P.append(f"cycle {c}: the job override differs from the registered override string")
        if not all(f'OVERRIDE="{registered_override(c)}"' in j for j in jobs([0], "x") if f"agec{c}-seed" in j):
            P.append(f"cycle {c}: a job line does not carry the registered override string")
    if set(AGE_BAND) != set(AGE_SPEC) or set(FLAGS) != set(AGE_SPEC):
        P.append("AGE_BAND / FLAGS do not name exactly the AGE_SPEC targets (B2, C3, C4)")
    for k, ((lo, hi), view, _, cid) in AGE_BAND.items():
        e = ents.get(k) or {}
        if view == "live":
            want = e.get("band")
        else:
            bt = next(((c.get("band_task") or {}) for c in e.get("clauses") or [] if c.get("id") == cid), {})
            want = bt.get("band") if bt.get("status") == "re-derived" else None
        if not (isinstance(want, list) and [float(x) for x in want] == [lo, hi]):
            P.append(f"{k}: AGE_BAND {[lo, hi]} ({view}) is not targets.yaml's {view} band {want}")
        if cid not in {c.get("id") for c in e.get("clauses") or []}:
            P.append(f"{k}: AGE_BAND clause {cid} is not a clause of the entry")
        if e and readout_record(k, e).get("form") != "direction":
            P.append(f"{k}: its readout record is {readout_record(k, e).get('form')}, not direction-only as registered (C6)")
    dropped = {"DC1_near", "DC2_far", "DC2_gap", "DC3_far_ratio", "DC3_near_ratio", "DC4_near_minus_far", "RE4_coef", "RE4_r"}
    if dropped & {k for ks in DESCRIPTIVE.values() for k in ks}:
        P.append("a DC or RE4 key is back in DESCRIPTIVE (C5: these jobs do not produce them)")
    if not set(VALUE_GAP) <= {k for ks in DESCRIPTIVE.values() for k in ks}:
        P.append("a VALUE_GAP key is not a descriptive read")
    for k, ((lo, hi), c, stat, _) in AGE_SPEC.items():
        e = ents.get(k)
        if e is None:
            P.append(f"{k}: not in targets.yaml")
            continue
        if e.get("role") != "held-out":
            P.append(f"{k}: role {e.get('role')}, not held-out")
        if e.get("age_status") == "ON":
            P.append(f"{k}: already on-age")
        if rule_cycle(lo, hi, k) != c:
            P.append(f"{k}: cycle {c} but the age rule gives {rule_cycle(lo, hi, k)}")
        if stat not in fns and not (e.get("harness") or {}).get("function"):
            P.append(f"{k}: statistic {stat} has no harness function")
    for c, ks in DESCRIPTIVE.items():
        for k in ks:
            if k not in ents:
                P.append(f"{k}: descriptive read not in targets.yaml")
            elif ents[k].get("role") == "held-out":
                P.append(f"{k}: descriptive read is held-out (belongs in AGE_SPEC)")
            if STAT_KEY.get(k, k) not in fns and not (ents.get(k, {}).get("harness") or {}).get("function"):
                P.append(f"{k}: no harness function")
    off = {k for k, e in ents.items() if e.get("role") == "held-out" and e.get("age_status") in ("OFF", "PART")}
    staged_on = {k for k in off if (ents[k].get("age_match_staged") or {}).get("verdict") not in (None, "NO-ON-AGE-ESTIMATE")}
    unlisted = sorted(off - set(AGE_SPEC) - set(NO_AGE_RUN) - staged_on)
    if unlisted:
        P.append("off-age held-out targets neither age-run, staged on-age, nor listed in NO_AGE_RUN: " + ", ".join(unlisted))
    return P


def jobs(seeds, out_dir: str, stack: str = "model") -> list:
    lines = []
    for c in sorted({v[1] for v in AGE_SPEC.values()}):
        t = tag(c, stack)
        for s in seeds:
            f = f"patterns-{VERSION}-{t}-seed{s}.json"
            lines.append(f'mkdir -p {out_dir}; [ -f {out_dir}/{f} ] || (OVERRIDE="{override(c, stack)}" TAG={t} '
                         f'OMP_NUM_THREADS=1 nice -n 19 python3 patterns.py --seed {s} > {out_dir}/{t}-seed{s}.log 2>&1; '
                         f'mv out/{f} {out_dir}/)')
    return lines


def smoke(out_dir: str, stack: str = "model", seeds=COUNTED_SEEDS) -> dict:
    """Per target: whether its cycle's run exists, executed, and carries the statistic as a finite number, on EVERY seed
    in `seeds` (C9: the counted smoke needs all five per cycle; a missing seed fails the target). No value."""
    d = Path(out_dir)
    res = {}

    def files_of(c):
        fs = {s: d / f"patterns-{VERSION}-{tag(c, stack)}-seed{s}.json" for s in seeds}
        return {s: f for s, f in fs.items() if f.exists()}, [s for s, f in fs.items() if not f.exists()]

    def finite(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)

    for k, ((lo, hi), c, stat, _) in sorted(AGE_SPEC.items()):
        files, missing = files_of(c)
        if not files:
            log = [d / f"{tag(c, stack)}-seed{s}.log" for s in seeds]
            txt = [p.read_text(errors="replace") for p in log if p.exists()]
            # the exception line only (the log's last line); it names a refusal, never a statistic's value
            last = [t.strip().splitlines()[-1] for t in txt if "Traceback" in t]
            res[k] = {"cycle": c, "executes": False, "reads": False,
                      "why": ("run raised: " + "; ".join(sorted(set(last)))) if last else "no output"}
            continue
        ok = [finite(json.loads(f.read_text()).get("stats", {}).get(stat)) for f in files.values()]
        why = "; ".join(x for x in ((f"seeds missing: {missing}" if missing else ""),
                                    ("" if all(ok) else "statistic absent or not finite")) if x)
        res[k] = {"cycle": c, "executes": True, "reads": all(ok) and not missing, "files": len(files), "why": why}
    for c, ks in DESCRIPTIVE.items():
        files, missing = files_of(c)
        for k in ks:
            if not files:
                res[k] = {"cycle": c, "descriptive": True, "executes": False, "reads": False}
                continue
            st = [json.loads(f.read_text()).get("stats", {}).get(STAT_KEY.get(k, k)) for f in files.values()]
            res[k] = {"cycle": c, "descriptive": True, "executes": True, "reads": all(finite(v) for v in st) and not missing}
    return res


def main(argv=None) -> int:
    a = argv if argv is not None else sys.argv[1:]
    if "--check" in a:
        P = check()
        for p in P:
            print(p)
        print(f"age runs: {len(AGE_SPEC)} targets in {len({v[1] for v in AGE_SPEC.values()})} configurations "
              f"(cycles {sorted({v[1] for v in AGE_SPEC.values()})}), {sum(len(v) for v in DESCRIPTIVE.values())} descriptive "
              f"reads, {len(NO_AGE_RUN)} with no age run; {len(P)} problem(s)")
        return 1 if P else 0
    if "--jobs" in a:
        seeds = [int(x) for x in a[a.index("--seeds") + 1].split(",")]
        print("\n".join(jobs(seeds, a[a.index("--out") + 1], a[a.index("--stack") + 1] if "--stack" in a else "model")))
        return 0
    if "--smoke" in a:
        seeds = tuple(int(x) for x in a[a.index("--seeds") + 1].split(",")) if "--seeds" in a else COUNTED_SEEDS
        r = smoke(a[a.index("--smoke") + 1], a[a.index("--stack") + 1] if "--stack" in a else "model", seeds)
        for k, v in r.items():
            print(f"{k:32s} cycle {v['cycle']}  executes {v['executes']}  reads {v['reads']}"
                  + ("  (descriptive)" if v.get("descriptive") else "") + (f"  {v.get('why')}" if v.get("why") else ""))
        held = [v for v in r.values() if not v.get("descriptive")]
        print(f"smoke (seeds {','.join(map(str, seeds))}): {sum(v['reads'] for v in held)} of {len(held)} age-run targets "
              f"execute and read their statistic on every seed")
        return 0 if all(v["reads"] for v in held) else 1
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
