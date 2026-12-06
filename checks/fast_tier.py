#!/usr/bin/env python3
"""The fast tier: run on every push and pull request, in minutes.

Five checks, each named in its output line:

  RULE      the TARGETS rule's own floor, on the reference, before any run (below; D0023).
  BASE      the release base is the one the reference was made on (model/release_base.py, D0002), and world.py's
            defaults are that base (row 404, D0026). The runs read that base as it ships, the motivation stack R5 on
            (D0061; from D0027 to D0061 they set R5 off). A change to the base is a decision: set world.py's default
            and regenerate the reference in the same commit (--update-reference), and record it.
  IDENTITY  the fast world (500 learners, seed 0) on world.py's defaults, the release base, gives the reference's statistics
            (checks/reference/release-base-n500-seed0.json; NaN equals NaN): exactly on one machine, and to 1e-9
            relative across CPUs, whose vectorised maths can differ in the last bit. A new mechanism behind a switch
            that is off by default must leave this identical.
  PLANTS    every planted effect in checks/plants.yaml is found: its statistic moves from the base run's value in the
            stated direction by at least the stated size (the detection floor).
  TARGETS   every fast target (checks/fast-targets.yaml) is inside its band (model/targets.py current()) on the run,
            read with its seed-to-seed SD (D0023). A target outside its band by more than 2 seed SDs FAILS. One outside
            by 2 seed SDs or less is a NEAR MISS: printed loudly, and the check still passes, because one 500-learner
            seed cannot tell a miss that small from seed noise. A near miss on a base that is to be adopted must be
            confirmed in band (or out) by a full-size reading over several spent seeds, recorded in the change's
            D-record, before the base is adopted. The SDs (checks/fast-targets-sd.json) were measured on the
            reference's base with this script's own run (500 learners, the same settings, spent seeds); if the
            reference is regenerated on another base without remeasuring them, every miss fails. Before reading the
            run, the rule checks itself on the reference (RULE): a planted value well outside a band fails, one just
            outside within 2 SDs is a near miss, and an in-band value passes.
            A fast target confirmed outside its band at full size on the release base (fast-targets.yaml,
            confirmed_out, each with its D-record) is read and printed on every run as CONFIRMED OUT and not gated: a
            band is not moved to make the model pass, and a finding is not hidden by dropping the target. If one comes
            back inside its band, the run says so (the D-record is then re-read).

Held-out statistics (checks/sealed-keys.json, D0047) are scored only at the programme's stage 5, so none is stored,
printed or gated here: the reference and fast-targets-sd.json hold none, IDENTITY compares the run with a held-out
statistic's entries dropped (as checks/sealed_keys.redact), RULE and TARGETS skip any sealed fast target and print how
many they skipped, and a plant on a held-out statistic prints its verdict alone.

    python3 checks/fast_tier.py                    # run all five; exit 1 if any fails
    python3 checks/fast_tier.py --update-reference # rewrite the reference and base files from a fresh run
    python3 checks/fast_tier.py --measure-sd       # remeasure the seed SDs (16 spent seeds; with a base change)
    python3 checks/fast_tier.py --with R401_SD=1   # a candidate base: the release base plus these settings
                                                   # (IDENTITY reported, not counted; not run in CI)
    python3 checks/fast_tier.py --self-test        # the RULE check alone (no run)

The runs are written to model/out/ under the tag fasttier-*, and read back from there. Every run sets
OMP_NUM_THREADS=1 and holds numpy and OpenBLAS to the same instruction set on every CPU (PORTABLE). Standard library and PyYAML; the simulator itself needs numpy and scipy.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model"
REF = ROOT / "checks" / "reference"
REF_RUN = REF / "release-base-n500-seed0.json"
REF_BASE = REF / "base.json"
PLANTS = ROOT / "checks" / "plants.yaml"
FAST_TARGETS = ROOT / "checks" / "fast-targets.yaml"
FAST_SD = ROOT / "checks" / "fast-targets-sd.json"
N, SEED = 500, 0
# Spent development seeds for the SDs (0-31 are spent; 12 is set aside, model/discrimination_v2.py SPENT_DEV). Sixteen:
# an SD from n seeds has a relative standard error of about 1/sqrt(2(n-1)), 18% at 16, against 27% at 8; the run is a
# few minutes a seed, so the extra precision is cheap.
SD_SEEDS = [s for s in range(0, 17) if s != 12]
Z_FAIL = 2.0  # a miss by more than this many seed SDs fails; within it, a near miss (D0023)
IGNORED = {"seconds", "version"}  # wall time, and the version string that carries the run's tag
# Floats are compared to RTOL / ATOL, not bit for bit: numpy's vectorised maths can differ in the last bit between CPUs
# (seen on CI runners: 53 of 376 statistics off by about 1e-16, nothing larger). On one machine the run is exact, and
# the check reports how many statistics matched exactly. A real change moves a statistic by far more than this.
RTOL, ATOL = 1e-9, 1e-12
# The same machine code on every CPU: numpy's dispatch held to the AVX2 level (x86-64-v3) and OpenBLAS's kernels to
# Haswell's. Without this, a CI runner with AVX-512 rounded differently in the last bit, and one statistic that bins
# learners into thirds (ES1_by_third) moved a learner across a boundary.
PORTABLE = {"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR", "OPENBLAS_CORETYPE": "Haswell"}

sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(ROOT / "checks"))
import sealed_keys as SK  # noqa: E402  held-out statistics: never stored, printed or gated here (D0047)


# The motivation stack R5 off: its nine settings before D0027. From D0027 to D0061 the fast tier set these over the base,
# so its reference and seed SDs were of the base without R5. D0061 remade both on the shipped base (R5 on), and the
# runs no longer set them. Kept for the state-estimator smoke, whose reference was made with R5 off
# (checks/estimator_smoke.py), and for diagnostic scripts that reproduce reads made with R5 off.
R5_OFF = ["V8E2=0", "V8E4=0", "VALUE_UNITS=0", "V8E5=0", "V8F=0", "V8F_BV=0.05", "V8F_BI=0.15", "V8E2_PSI=0.30",
          "V8F_CA=0.25"]
# The 1.1.0 forms off (D0063): G9 back to F1 (1) with its double count (G9_GFIX 0), and the interleaving forms IL_D1 and
# IL_D2 off. The constants D0063 added to the base (G9_M1_M, G9_M1_S1, D1_C0, D1_SIM_MAX, D1_G, D2_G, D2_B) are read
# only under those switches, so these four return the base to what it was before D0063. Kept for the state-estimator
# smoke, whose reference was made before D0063 (checks/estimator_smoke.py), and for scripts that reproduce 1.0 reads.
# The practice-observation constants off (D0064): the attempt intercept, C4S's diagnostic readout and the help-ask shift
# off, and the three learning constants D0064 refitted back at their D0063 values. Gives the 1.1.0 base as D0063 left it.
# The memory chain off (D0069): G9_TT 0 and S1 at its D0064 value, the base as D0064 left it. PRACTICE_OFF and
# FORMS_OFF include it (G9_TT is built on G9 5 only, so FORMS_OFF's G9 1 needs it off).
TT_OFF = ["G9_TT=0", "G9_TT_MU=0.0", "G9_M1_S1=33.6053"]
PRACTICE_OFF = TT_OFF + ["ATT_ETA0=0.0", "C4S_DIAG=0", "C4_ETA0=0.0", "ASK_DT=0.0", "G_LESSON=0.35",
                         "G_PRACTICE=0.04", "G9_M1_S1=30.0"]
FORMS_OFF = ["G9=1", "G9_GFIX=0", "IL_D1=0", "IL_D2=0"] + PRACTICE_OFF  # every 1.1.0 form off: the 1.0 base


def _digest(rel: dict, harness: dict) -> str:
    return hashlib.sha256(json.dumps({"REL": rel, "HARNESS": harness}, sort_keys=True).encode()).hexdigest()[:16]


def read_digest() -> str:
    """The digest of the configuration the runs read: the release base as it ships (D0061), so BASE and the seed SDs
    are checked against the release base's own digest. (From D0027 to D0061 it was the base's digest with R5_OFF
    applied.)"""
    return base()[4]


def r5_off_digest() -> str:
    """The digest of the release base with R5_OFF applied, what the fast tier read from D0027 to D0061: REL without
    the nine keys D0027 added (R5_OFF returns them to their defaults before D0027). For scripts that reproduce those
    reads. The keys R5_OFF sets must be exactly those D0027 added to REL, or this would hide some other change."""
    import release_base as RB
    off = {x.split("=")[0] for x in R5_OFF}
    added = {k for k, src in RB.SOURCES.items() if src == "D0027"}
    assert off == added, f"R5_OFF sets {sorted(off)}, but D0027 added {sorted(added)} to the base"
    return _digest({k: v for k, v in RB.REL.items() if k not in off}, RB.HARNESS)


def base():
    import release_base as RB
    rel = {k: RB.REL[k] for k in RB.REL}
    digest = _digest(rel, RB.HARNESS)
    return rel, RB.HARNESS, RB.REL_OVERRIDE, RB.SOURCES, digest


def run(tag: str, extra: list[str], seed: int = SEED) -> dict:
    # world.py's defaults are the release base (row 404, D0026; BASE checks it), read as it ships (D0061): the run sets
    # only the fast world's size and any extra settings over them.
    env = dict(os.environ, OMP_NUM_THREADS="1", TAG=f"fasttier-{tag}", **PORTABLE,
               OVERRIDE=",".join([f"N_LEARNERS={N}"] + extra))
    out = MODEL / "out" / f"patterns-v7k-ee-fasttier-{tag}-seed{seed}.json"
    if out.exists():
        out.unlink()
    p = subprocess.run([sys.executable, "patterns.py", "--seed", str(seed)], cwd=MODEL, env=env,
                       capture_output=True, text=True)
    if p.returncode != 0 or not out.exists():
        sys.stderr.write(p.stdout[-2000:] + p.stderr[-4000:])
        raise SystemExit(f"run {tag} failed (exit {p.returncode})")
    return json.loads(out.read_text())


def same(a, b, path=""):
    """Paths where a and b differ (exact; NaN equals NaN; IGNORED keys skipped at the top level)."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = [f"{path}/{k}: only on one side" for k in set(a) ^ set(b) if not (path == "" and k in IGNORED)]
        for k in a:
            if k in b and not (path == "" and k in IGNORED):
                out += same(a[k], b[k], f"{path}/{k}")
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{path}: length {len(a)} vs {len(b)}"]
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in same(x, y, f"{path}[{i}]")]
    if isinstance(a, float) and isinstance(b, float):
        if (math.isnan(a) and math.isnan(b)) or a == b:
            return []
        if math.isfinite(a) and math.isfinite(b) and abs(a - b) <= ATOL + RTOL * abs(a):
            NEAR.append(abs(a - b))
            return []
        return [f"{path}: {a!r} vs {b!r}"]
    return [] if a == b and type(a) is type(b) else [f"{path}: {a!r} vs {b!r}"]


NEAR: list = []


def flat(d: dict) -> dict:
    """Every scalar statistic of a run, by its key, wherever the run nests it."""
    out = {}

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    out.setdefault(k, v)
                else:
                    walk(v)
    walk(d)
    return out


def classify(v, lo: float, hi: float, sd) -> tuple[str, float]:
    """("pass" | "near" | "fail", misses in seed SDs) for value v against [lo, hi]. A missing or non-finite value
    fails; so does any miss when the target has no usable SD (none stored, or zero)."""
    if not isinstance(v, (int, float)) or not math.isfinite(v):
        return "fail", math.inf
    miss = lo - v if v < lo else v - hi if v > hi else 0.0
    if miss <= 0:
        return "pass", 0.0
    if not sd or not math.isfinite(sd) or sd <= 0:
        return "fail", math.inf
    z = miss / sd
    return ("near" if z <= Z_FAIL else "fail"), z


def self_test(bands: dict, keys: list, sds: dict, ref: dict) -> list[str]:
    """The rule's own floor, on the reference: for every fast target and each finite band edge, a value 5 seed SDs
    outside must fail, one 1 SD outside must be a near miss, and the reference's in-band value must pass; a missing
    value and a miss on a target without an SD must fail. Returns the cases that went wrong."""
    wrong = []

    def want(case, got, exp):
        if got != exp:
            wrong.append(f"{case}: {got}, expected {exp}")
    for k in keys:
        lo, hi = bands[k]
        sd = sds.get(k)
        # An in-band value passes: the reference's own value, or, where the reference is itself a near miss (seed 0 of
        # the base, D0025), that value moved to the nearest band edge. TARGETS still reads the reference's value.
        v = ref.get(k)
        if isinstance(v, (int, float)) and math.isfinite(v) and not lo <= v <= hi:
            want(f"{k} reference value {v} moved to its band edge", classify(min(max(v, lo), hi), lo, hi, sd)[0],
                 "pass")
        else:
            want(f"{k} reference value {v}", classify(v, lo, hi, sd)[0], "pass")
        want(f"{k} missing", classify(None, lo, hi, sd)[0], "fail")
        for edge, sign in ((lo, -1), (hi, +1)):
            if not math.isfinite(edge):
                continue
            want(f"{k} no SD, just outside {edge}", classify(edge + sign * 1e-6, lo, hi, None)[0], "fail")
            if sd:
                want(f"{k} {edge}{sign * 5:+d} SD", classify(edge + sign * 5 * sd, lo, hi, sd)[0], "fail")
                want(f"{k} {edge}{sign:+d} SD", classify(edge + sign * sd, lo, hi, sd)[0], "near")
                want(f"{k} {edge}{sign * 2.5:+.1f} SD", classify(edge + sign * 2.5 * sd, lo, hi, sd)[0], "fail")
    return wrong


def load_sd(digest_ref: str) -> tuple[dict, str]:
    """The stored seed SDs, and a note. Empty (every miss fails) if absent or measured on another base than the
    reference's."""
    if not FAST_SD.exists():
        return {}, f"no {FAST_SD.name}: every miss fails"
    d = json.loads(FAST_SD.read_text())
    if d["base_digest"] != digest_ref:
        return {}, (f"{FAST_SD.name} was measured on base {d['base_digest']}, not the reference's {digest_ref}: "
                    f"every miss fails until it is remeasured (--measure-sd)")
    return {k: v["sd"] for k, v in d["targets"].items()}, (f"seed SDs from {len(d['seeds'])} spent seeds at "
                                                            f"N {d['N_LEARNERS']} on base {d['base_digest']}")


def fast_keys() -> tuple[list, int]:
    """The fast targets the tier gates, and how many sealed ones it skipped (none should be listed; D0047)."""
    listed = yaml.safe_load(FAST_TARGETS.read_text())["targets"]
    keys = [k for k in listed if not SK.is_sealed(k)]
    return keys, len(listed) - len(keys)


def confirmed_out() -> dict:
    """Fast targets confirmed outside their band at full size on the release base: key -> the D-record and reading
    (fast-targets.yaml, confirmed_out). Read and printed, not gated. None may be sealed or also a gated target."""
    out = yaml.safe_load(FAST_TARGETS.read_text()).get("confirmed_out") or {}
    gated = set(yaml.safe_load(FAST_TARGETS.read_text())["targets"])
    assert not any(SK.is_sealed(k) for k in out), "a held-out statistic is never a fast target (D0047)"
    assert not gated & set(out), f"both gated and confirmed out: {sorted(gated & set(out))}"
    return out


def measure_sd() -> int:
    """Run the fast world on every seed in SD_SEEDS and write each fast target's mean and SD across them.

    Restart-safe: each seed's fast targets are saved as soon as its run ends (checks/out/sd-<digest>/, ignored), and a
    relaunch on the same base reads the seeds already saved instead of running them again. Only the fast targets are
    saved, never a held-out statistic (D0047); the folder is deleted once the SDs are written."""
    rel, harness, over, sources, digest = base()
    keys, _ = fast_keys()
    keys = keys + list(confirmed_out())  # their SDs are measured too, so a return into band can be read
    part = ROOT / "checks" / "out" / f"sd-{read_digest()}"
    part.mkdir(parents=True, exist_ok=True)

    def one(s: int) -> dict:
        f = part / f"seed{s}.json"
        if f.exists():
            return json.loads(f.read_text())
        fl = flat(run("sd", [], s))
        (MODEL / "out" / f"patterns-v7k-ee-fasttier-sd-seed{s}.json").unlink(missing_ok=True)
        got = {k: fl.get(k) for k in keys}
        f.with_suffix(".tmp").write_text(json.dumps(got))
        f.with_suffix(".tmp").replace(f)
        return got
    with ThreadPoolExecutor(max_workers=max(1, (os.cpu_count() or 2))) as ex:
        runs = dict(zip(SD_SEEDS, ex.map(one, SD_SEEDS)))
    out = {}
    for k in keys:
        vals = [runs[s].get(k) for s in SD_SEEDS]
        fin = [v for v in vals if isinstance(v, (int, float)) and math.isfinite(v)]
        m = sum(fin) / len(fin) if fin else None
        sd = (sum((v - m) ** 2 for v in fin) / (len(fin) - 1)) ** .5 if len(fin) >= 6 else None
        out[k] = {"sd": sd, "mean": m, "n_finite": len(fin), "values": vals}
    FAST_SD.write_text(json.dumps({
        "about": "Seed-to-seed SD of each fast target in the fast world (D0023): the release base, N_LEARNERS 500, "
                 "the fast tier's own run settings, one run per spent seed. sd is the sample SD (n-1) over the "
                 "finite values; null (fewer than 6 finite) means every miss on that target fails.",
        "command": "python3 checks/fast_tier.py --measure-sd", "base_digest": read_digest(), "N_LEARNERS": N,
        "seeds": SD_SEEDS, "targets": out}, indent=1) + "\n")
    for f in part.glob("seed*.json"):
        f.unlink()
    part.rmdir()
    print(f"seed SDs written: {FAST_SD.relative_to(ROOT)} (base {digest}, {len(SD_SEEDS)} seeds)")
    for k, v in out.items():
        print(f"  {k:16s} mean {v['mean']!s:>22}  sd {v['sd']!s:>22}  ({v['n_finite']} finite)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--update-reference", action="store_true")
    ap.add_argument("--measure-sd", action="store_true", help="remeasure the seed SDs on the release base")
    ap.add_argument("--self-test", action="store_true", help="check the near-miss rule on the reference only")
    ap.add_argument("--with", dest="extra", default="",
                    help="comma-separated settings added to the release base (a candidate base); IDENTITY is then "
                         "reported, not counted, and TARGETS reads the candidate with the stored SDs")
    a = ap.parse_args()
    if a.measure_sd:
        return measure_sd()

    import targets as T
    bands = T.current()
    keys, skipped = fast_keys()
    skip_note = f"; {skipped} held-out fast target(s) skipped (D0047)" if skipped else ""
    ref_base = json.loads(REF_BASE.read_text())
    sds, sd_note = load_sd(read_digest())  # the seed SDs must be of the configuration the runs read
    wrong = self_test(bands, keys, sds, flat(json.loads(REF_RUN.read_text())))
    print(f"RULE      {'FAIL' if wrong else 'PASS'}: the near-miss rule on the reference ({len(keys)} targets, "
          f"{sum(1 for k in keys if sds.get(k))} with a seed SD; {sd_note}{skip_note})"
          + "".join("\n             " + w for w in wrong[:15]))
    if a.self_test:
        return 1 if wrong else 0
    extra = [x for x in a.extra.split(",") if x]
    if extra and a.update_reference:
        raise SystemExit("--with and --update-reference together would make a reference of a candidate base")

    rel, harness, over, sources, digest = base()
    plants = yaml.safe_load(PLANTS.read_text())["plants"]
    with ThreadPoolExecutor(max_workers=1 + len(plants)) as ex:
        fut_base = ex.submit(run, "with-" + "-".join(extra).replace("=", "") if extra else "base", extra)
        fut_plants = {p["id"]: ex.submit(run, f"plant-{p['id']}" + ("-cand" if extra else ""),
                                         extra + p["set"].split(",")) for p in plants}
        got = fut_base.result()
        plant_runs = {k: f.result() for k, f in fut_plants.items()}

    if a.update_reference:
        REF.mkdir(parents=True, exist_ok=True)
        REF_RUN.write_text(json.dumps(SK.redact({k: v for k, v in got.items() if k not in IGNORED}), indent=1,
                                      default=float))
        REF_BASE.write_text(json.dumps({"digest": read_digest(), "REL": rel, "HARNESS": harness, "SOURCES": sources,
                                        "N_LEARNERS": N, "seed": SEED}, indent=1) + "\n")
        print(f"reference written: {REF_RUN.relative_to(ROOT)}, {REF_BASE.relative_to(ROOT)} (base {digest})")

    bad = bool(wrong)
    if extra:
        print(f"CANDIDATE the release base plus {','.join(extra)}: IDENTITY is reported, not counted (it differs from "
              f"the release base's reference by construction); RULE, BASE, PLANTS and TARGETS count")
    import release_base as RB
    wd = RB.differs_from_world()
    if wd:
        bad += 1
        print("BASE      FAIL: world.py's defaults are not the release base (row 404, D0026): "
              + ", ".join(f"{k} {a!r} != {b!r}" for k, (a, b) in wd.items())
              + "; a base change sets world.py's default in the same commit")
    elif ref_base["digest"] != read_digest():
        bad += 1
        print(f"BASE      FAIL: the runs read release base {read_digest()}, not the reference's {ref_base['digest']}; "
              f"a base change is a decision: record it and regenerate the reference (--update-reference) in the same "
              f"commit")
    else:
        print(f"BASE      PASS: release base {digest}, world.py's defaults ({len(rel)} settings; decisions "
              f"{', '.join(sorted(set(sources.values())))}), read as it ships, the reference's base")

    ref_run = json.loads(REF_RUN.read_text())
    if SK.sealed_count(ref_run):
        bad += 1
        print(f"IDENTITY  FAIL: the reference holds {SK.sealed_count(ref_run)} held-out entries; run "
              f"tools/seal_reference.py (D0047)")
    n_sealed = SK.sealed_count(got)
    got_open = SK.redact(got)  # a held-out statistic is not compared here: stage 5 computes it fresh (D0047)
    diffs = same(ref_run, got_open)
    if diffs and extra:  # a candidate differs from the release base's reference by construction: reported, not counted
        print(f"IDENTITY  n/a (candidate): {len(diffs)} statistics differ from the release base's reference; the "
              f"built-in plumbing reads {got.get('plumbing')!r}")
    elif diffs:
        bad += 1
        print(f"IDENTITY  FAIL: {len(diffs)} statistics differ from the reference, e.g.")
        for d in diffs[:15]:
            print("            ", d)
    else:
        print(f"IDENTITY  PASS: every statistic equals the reference ({len(flat(got_open))} scalars; "
              + (f"{len(NEAR)} equal only to within {RTOL:g} relative, largest difference {max(NEAR):.1e}" if NEAR
                 else "all exactly") + f"; {n_sealed} held-out entries skipped, D0047)")

    fb = flat(got)
    for p in plants:
        fp = flat(plant_runs[p["id"]])
        k = p["statistic"]
        ch = fp[k] - fb[k]
        ok = ch <= -p["min_change"] if p["direction"] == "down" else ch >= p["min_change"]
        bad += not ok
        if SK.is_sealed(k):  # a held-out statistic: the verdict alone (D0047)
            print(f"PLANTS    {'PASS' if ok else 'FAIL'}: {p['id']}: a held-out statistic (values withheld; D0047)")
            continue
        print(f"PLANTS    {'PASS' if ok else 'FAIL'}: {p['id']}: {k} {fb[k]:.4f} -> {fp[k]:.4f} "
              f"(change {ch:+.4f}; needed {p['direction']} by {p['min_change']})")

    fails, near = [], []
    for k in keys:
        lo, hi = bands[k]
        v = fb.get(k)
        verdict, z = classify(v, lo, hi, sds.get(k))
        if verdict == "fail":
            fails.append(f"{k} {v} not in [{lo}, {hi}]" + (f" ({z:.2f} seed SDs outside)" if math.isfinite(z) else ""))
        elif verdict == "near":
            near.append(f"NEAR MISS: {k} {v:.4f} against [{lo}, {hi}], {z:.2f} seed SDs: confirm at full size before "
                        f"this base is adopted")
    bad += bool(fails)
    out_lines = []
    for k, why in confirmed_out().items():
        lo, hi = bands[k]
        v = fb.get(k)
        verdict, z = classify(v, lo, hi, sds.get(k))
        out_lines.append(f"CONFIRMED OUT: {k} {v:.4f} against [{lo}, {hi}]" + (
            f", {z:.2f} seed SDs outside; not gated ({why})" if verdict != "pass" else
            f": now INSIDE its band; re-read {why} (it may no longer be out)"))
    print(f"TARGETS   {'FAIL' if fails else 'PASS'}: {len(keys) - len(fails) - len(near)} of {len(keys)} fast "
          f"targets in band" + (f", {len(near)} near miss{'es' if len(near) > 1 else ''}" if near else "")
          + (f", {len(fails)} outside by more than {Z_FAIL:g} seed SDs" if fails else "")
          + "".join("\n             " + f for f in fails) + skip_note)
    for m in near:
        print("          " + m)
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning title=fast tier near miss::{m}")
    for m in out_lines:
        print("          " + m)
    print("FAST TIER " + ("FAILED" if bad else "PASSED") + f" on base {digest}" + (f" + {','.join(extra)}" if extra else "")
          + (f" WITH {len(near)} NEAR MISS{'ES' if len(near) > 1 else ''} (D0023)" if near and not bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
