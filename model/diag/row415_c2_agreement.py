"""
Work queue row 415 (approved by David before the model freeze): resolve the inconsistency row 400 found. Row 400
reported that "five value and self-concept rivals are scored by the targets readout's C2 configuration, which runs V8F
and V8E2 while the advice base does not". Decide which side is right and make them agree; the row's target is that
the targets and the advice read the same model. DEVELOPMENT CHECK ON SPENT SEED 0 ONLY: a check of configuration, not
a calibration, a registration or a flight. No default changes; world.py, patterns.py, the simulator statistics,
flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py, release_base.py and score.py are
untouched. This docstring is the pre-registration; the file is committed alone, before any run of it.

BASE: release_base.REL and HARNESS, imported, never retyped.

DIAGNOSIS FROM THE CODE AND THE RECORDS (before any run of this file):
  The targets readout (lab/clone_lab.readout_targets, configuration C2) builds OVERRIDE as [emulator_v2.R5,
  emulator_v2.H] + the spec's override + the spec's set, so it always runs the motivation stack R5 (V8E2 1, V8E4 1,
  VALUE_UNITS 1, V8E5 1, V8F 1, V8F_BV 0, V8F_BI .40, V8E2_PSI 0, V8F_CA .30) with the three measurement flags H
  (patterns.HARNESS_1101, 1101B, 1104). The advice readout (diag/row403b_open_cells.rb_readout, through row 115's and
  row 108's readouts) sets release_base.REL on every design world it installs (quit_curve._set_world) and imports no
  emulator configuration. Row 400 ran on REL as it stood before D0027, which did not hold R5, and world.py's R5 keys
  then defaulted to off; so its advice cells ran without V8F and V8E2 and its targets cells ran with them.
  WHICH SIDE IS RIGHT: the targets side. Every V1 target reading is made with R5 on, and D0027 (David, 24 Nov 2026,
  "put R5 in the release base") put R5's nine settings in release_base.REL and world.py's defaults, after row 400's
  runs. The advice readout imports REL, so on the base as it now stands it runs R5. What is left to check is that the
  two readouts now install the same world, and whether H (which only the targets readout sets) reaches the advice.
  Expected: no code change is needed; if this check finds a difference, the change is proposed, not made, when it would
  touch a pinned file or the model.

THE CHECKS (fixed here):
  S1  STATIC: emulator_v2.R5's nine settings (parsed from its source, as clone_lab passes the string) all appear in
      release_base.REL with equal values; release_base.differs_from_world() is empty (world.py's defaults are REL).
  M   MODULE STATE (the read): two job processes on a clone of this commit, seed 0.
        T  the targets readout's own code path (clone_lab.readout_targets, spec TREL = {"set": REL}, the convention of
           rows 400 and 408's "T" cells), stopped at its first statistic (emulator_v2.narrow replaced by a capture);
        A  the advice readout's own code path (row403b_open_cells.rb_readout, part e19, spec REL = on_base_spec({})),
           stopped at its first design-world install (quit_curve._set_world wrapped by a capture, after the install).
      Each captures every public upper-case module attribute of world (numbers, strings, containers by repr, numpy
      arrays by shape, dtype and bytes digest; functions, classes and modules left out) and the patterns flags if
      patterns is imported. Compared name by name. ALLOWED difference: N_LEARNERS (a sample size each readout sets for
      itself; not the model), and the keys the design world itself sets at that install (levers.yaml's world entry;
      recorded, expected none for a-spaced-retrieval's base world).
  D   H AT THE ADVICE (the read): the advice readout's whole job (rb_readout part e19, spec REL, seed 0) run twice,
      once with OVERRIDE empty and once with OVERRIDE = emulator_v2.H set before the job imports anything. H DOES NOT
      REACH THE ADVICE when the two records' digests are equal (every E1-E9 statistic identical).
  FLOOR (first; nothing in M or D is read unless all pass; a failure is NOT READ, fixed by a dated amendment):
    FM  PLANT FOR M: an advice-side capture with R5 set off (spec R5OFF: REL with checks/fast_tier.R5_OFF's nine values,
        D0027's own "R5 off" override) must differ from T on every one of the nine R5 keys and on nothing outside
        those nine and the allowed keys.
    FD  PLANT FOR D: the advice readout with R188_NOHALF 0 (row 400's advice plant) at seed 0 must have a digest
        different from REL's (the digest sees a world change).
    FH  H TOOK: in D's H job, if patterns was imported, its three flags read 1; if it was never imported, D reads
        "H cannot reach it" (patterns is where the flags live) and that is recorded.
    FN  NULL: the T and A captures each equal themselves run under a second spec name (TREL2, REL2) by digest.
  BESIDE (deciding nothing): the advice readout with R5 off (spec R5OFF, whole job, seed 0) against REL: whether R5
  reaches the advice comparisons E1-E9 at all, and the per-comparison g shift at seed 0 (one seed: a reach check, not a
  size). Row 400's advice numbers were read with R5 off; this says whether that base change can move them.

VERDICT STRINGS (fixed here):
  "ROW 415: FLOOR PASS" | "ROW 415: FLOOR FAIL: NOT READ (<floors>)"
  "ROW 415: TARGETS AND ADVICE READ THE SAME MODEL (<n> world constants identical; H <does not reach the advice |
    cannot reach the advice: patterns not imported>)"
  "ROW 415: TARGETS AND ADVICE DIFFER (<keys or H>)"
  "ROW 415 BESIDE: R5 <reaches | does not reach> the advice readout at seed 0 (<comparisons that moved>)"
CONSEQUENCE STATED IN ADVANCE: if the read is SAME MODEL, row 400's "TGT-ONLY, (a) BY CONSTRUCTION" class for
value/R1-slow-consolidation, value/R3-realism-rises, self-concept/general-factor-noise and self-concept/suppression-
artefact (whose mechanisms "do not run in the release base's advice") no longer holds on the current base; their advice
is to be read by run (row 417). Every advice number row 400 printed was read on the base before D0027.

COMPUTE: 9 jobs at seed 0 (4 captures, 5 whole advice jobs at about 62 s each), 4 workers, local; under 5 minutes.
Records in LDA_SCRATCH_DIR/row415/ (session scratch); the aggregate in diag/out/row415/report.json.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row415_c2_agreement.py setup | go | report

AMENDMENT 1 (25 Nov 2026; plumbing, committed before any result is read). WHAT WAS SEEN FIRST: the first `go`'s job
lines only (ok flags, seconds, and the two errors): both targets captures failed at once with "No module named
'targets_files'", which the targets readout's import chain needs and the default clone files do not carry; the other
seven jobs ran. No record or statistic was opened. What changes: the clone also carries targets_files.py and the three
targets YAML files (row 400's TGT_FILES), and the run uses a new clone directory (lab2, records2) so every job runs on
one clone; the first clone's records are not read. Nothing else changes.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import hashlib  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
import layout  # noqa: E402
import release_base as RB  # noqa: E402
sys.path.remove(str(WM))
REPO = layout.repo(WM)
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
ROOT = _paths.scratch_root() / "row415"
OUT = HERE / "out" / "row415"
WMREL = layout.MODEL_REL
SELF_FILE = [f"{WMREL}/diag/row415_c2_agreement.py"]
TGT_FILES = [f"{WMREL}/{f}" for f in ("targets_files.py", "targets.yaml", "targets-2.yaml", "targets-3.yaml")]  # Amendment 1
PYPATH = [str(HERE), str(WM / "lab")]
ALLOWED = {"N_LEARNERS"}
H_FLAGS = ("HARNESS_1101", "HARNESS_1101B", "HARNESS_1104")


def r5_from_source() -> dict:
    src = (WM / "emulator" / "emulator_v2.py").read_text()
    m = re.search(r'^R5 = "([^"]+)"', src, re.M)
    return {k: v for k, v in (p.split("=") for p in m.group(1).split(","))}


def h_from_source() -> str:
    src = (WM / "emulator" / "emulator_v2.py").read_text()
    return re.search(r'^H = "([^"]+)"', src, re.M).group(1)


def r5_off() -> dict:
    sys.path.insert(0, str(REPO / "checks"))
    import fast_tier as FT
    sys.path.pop(0)
    out = {}
    for p in FT.R5_OFF:
        k, v = p.split("=")
        out[k] = type(REL[k])(float(v)) if not isinstance(REL[k], bool) else v in ("1", "True")
    return out


# ------------------------------------------------------------------------------------------------ job side
class _Stop(Exception):
    pass


def _dump_module(W) -> dict:
    import numpy as np
    out = {}
    for k, v in sorted(vars(W).items()):
        if k.startswith("_") or not k[:1].isupper() or k != k.upper():
            continue
        if callable(v) or type(v).__name__ == "module":
            continue
        if isinstance(v, np.ndarray):
            out[k] = f"ndarray{v.shape}{v.dtype}:{hashlib.sha256(np.ascontiguousarray(v).tobytes()).hexdigest()[:16]}"
        else:
            out[k] = repr(v)
    return out


def _patterns_flags():
    P = sys.modules.get("patterns")
    return {f: getattr(P, f) for f in H_FLAGS} if P is not None else None


def _digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


def capture_targets(root, spec, seed, params):
    """clone_lab.readout_targets up to its first statistic; the world module as it stands there."""
    import clone_lab as CL
    os.environ["EMU_SCRATCH"] = os.environ.get("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    got = {}

    def narrow(P, W, seed_):
        got["world"] = _dump_module(W)
        got["patterns"] = _patterns_flags()
        raise _Stop

    V2.narrow = narrow
    try:
        CL.readout_targets(root, spec, seed, {"n": 1500})
    except _Stop:
        pass
    assert "world" in got, "the targets readout did not reach its first statistic"
    st = {"world": got["world"], "patterns": got["patterns"], "design_sets": []}
    return {"stats": st, "digest": _digest(st)}


def capture_advice(root, spec, seed, params):
    """row403b_open_cells.rb_readout (part e19) up to its first design-world install; the world module after it."""
    os.environ["OVERRIDE"] = ""
    import quit_curve as QC
    import row403b_open_cells as R403B
    got = {}
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        got["world"] = _dump_module(W_)
        got["patterns"] = _patterns_flags()
        got["design_sets"] = sorted(k for k in sets if k not in spec.get("set", {}) or sets[k] != spec["set"][k])
        raise _Stop

    QC._set_world = set_world
    try:
        R403B.rb_readout(root, spec, seed, {"part": "e19"})
    except _Stop:
        pass
    assert "world" in got, "the advice readout installed no world"
    st = {"world": got["world"], "patterns": got["patterns"], "design_sets": got["design_sets"]}
    return {"stats": st, "digest": _digest(st)}


def advice_job(root, spec, seed, params):
    """The advice readout's whole job (rb_readout part e19); OVERRIDE = H first when params['h']."""
    os.environ["OVERRIDE"] = h_from_source() if params.get("h") else ""
    import row403b_open_cells as R403B
    r = R403B.rb_readout(root, spec, seed, {"part": "e19"})
    r["stats"]["patterns_flags"] = _patterns_flags()
    r["stats"]["override_env"] = os.environ["OVERRIDE"]
    return r


CT = Readout.custom("row415_c2_agreement:capture_targets", {}, name="r415-cap-t")
CA = Readout.custom("row415_c2_agreement:capture_advice", {}, name="r415-cap-a")
AD = Readout.custom("row415_c2_agreement:advice_job", {"h": False}, name="r415-adv")
ADH = Readout.custom("row415_c2_agreement:advice_job", {"h": True}, name="r415-adv-h")


# ------------------------------------------------------------------------------------------------ parent side
def specs() -> dict:
    sys.path.insert(0, str(HERE))
    import row403b_open_cells as R403B
    on = R403B.on_base_spec
    off = {"set": {**REL, **r5_off()}, "harness": dict(HARNESS)}
    return {"TREL": {"set": dict(REL)}, "TREL2": {"set": dict(REL)}, "REL": on({}), "REL2": on({}), "R5OFF": off,
            "PLANT": on({"set": {"R188_NOHALF": 0}})}


def lab():
    return Lab(ROOT / "lab2", keep=ROOT / "records2")  # Amendment 1


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=SELF_FILE + TGT_FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    for k, v in specs().items():
        L.add_spec(k, v)


def jobs(L):
    j = lambda ro, sn: L.job(ro, "edit", sn, 0, pythonpath=PYPATH)  # noqa: E731
    return [j(CT, "TREL"), j(CT, "TREL2"), j(CA, "REL"), j(CA, "REL2"), j(CA, "R5OFF"),
            j(AD, "REL"), j(ADH, "REL"), j(AD, "PLANT"), j(AD, "R5OFF")]


def go():
    setup()
    L = lab()
    os.environ.pop("OVERRIDE", None)
    r = L.run(jobs(L), workers=4, nice=10)
    print("failed:", r["failed"], "left:", r["left"], flush=True)


def _one(L, ro, sn):
    x = L.load(ro, "edit", sn, (0,), strict=True)
    return x[0] if x else None


def report():
    L = lab()
    res, ok = {}, {}
    r5 = r5_from_source()
    s1 = {k: (v, REL.get(k)) for k, v in r5.items()
          if k not in REL or (type(REL[k])(float(v)) if not isinstance(REL[k], bool) else v in ("1", "True")) != REL[k]}
    res["S1"] = {"r5": r5, "r5_not_in_rel": s1, "differs_from_world": {k: list(v) for k, v in RB.differs_from_world().items()}}
    s1ok = not s1 and not res["S1"]["differs_from_world"]
    t, t2, a, a2, aoff = (_one(L, CT, "TREL"), _one(L, CT, "TREL2"), _one(L, CA, "REL"), _one(L, CA, "REL2"),
                          _one(L, CA, "R5OFF"))
    adv, advh, plant, advoff = _one(L, AD, "REL"), _one(L, ADH, "REL"), _one(L, AD, "PLANT"), _one(L, AD, "R5OFF")
    missing = [n for n, x in (("cap-t TREL", t), ("cap-t TREL2", t2), ("cap-a REL", a), ("cap-a REL2", a2),
                              ("cap-a R5OFF", aoff), ("adv REL", adv), ("adv-h REL", advh), ("adv PLANT", plant),
                              ("adv R5OFF", advoff)) if x is None]
    if missing:
        raise SystemExit(f"records missing: {missing}")

    def diff(x, y):
        wx, wy = x["stats"]["world"], y["stats"]["world"]
        return sorted(k for k in set(wx) | set(wy) if wx.get(k) != wy.get(k))

    nine = set(r5)
    d_off = diff(t, aoff)
    ok["FM"] = nine <= set(d_off) and set(d_off) <= nine | ALLOWED | set(aoff["stats"]["design_sets"])
    res["FM"] = {"differs": d_off}
    ok["FD"] = plant["digest"] != adv["digest"]
    pf = advh["stats"]["patterns_flags"]
    ok["FH"] = pf is None or all(pf[f] == 1 for f in H_FLAGS)
    res["FH"] = {"patterns_flags_in_H_job": pf, "patterns_flags_in_plain_job": adv["stats"]["patterns_flags"]}
    ok["FN"] = t["digest"] == t2["digest"] and a["digest"] == a2["digest"]
    ok["S1"] = s1ok
    floor_ok = all(ok.values())
    lines = ["ROW 415: FLOOR PASS" if floor_ok else
             f"ROW 415: FLOOR FAIL: NOT READ ({', '.join(k for k, v in ok.items() if not v)})"]
    if floor_ok:
        d_m = diff(t, a)
        bad = [k for k in d_m if k not in ALLOWED and k not in a["stats"]["design_sets"]]
        same_h = advh["digest"] == adv["digest"] and advh["stats"]["comp"] == adv["stats"]["comp"]
        res["M"] = {"n_compared": len(set(t["stats"]["world"]) | set(a["stats"]["world"])), "differs": d_m,
                    "differs_not_allowed": bad, "allowed_values": {k: [t["stats"]["world"].get(k), a["stats"]["world"].get(k)]
                                                                   for k in d_m if k in ALLOWED},
                    "design_sets_at_A": a["stats"]["design_sets"], "patterns_flags_T": t["stats"]["patterns"],
                    "patterns_flags_A": a["stats"]["patterns"]}
        res["D"] = {"same_digest": same_h, "digest_plain": adv["digest"], "digest_h": advh["digest"]}
        if not bad and same_h:
            hwhy = "does not reach the advice" if pf is not None else "cannot reach the advice: patterns not imported"
            lines.append(f"ROW 415: TARGETS AND ADVICE READ THE SAME MODEL ({res['M']['n_compared']} world constants "
                         f"identical; H {hwhy})")
        else:
            lines.append(f"ROW 415: TARGETS AND ADVICE DIFFER ({', '.join(bad + ([] if same_h else ['H']))})")
    comp = {}
    for c in sorted(adv["stats"]["comp"]):
        g0, g1 = adv["stats"]["comp"][c]["g"], advoff["stats"]["comp"][c]["g"]
        comp[c] = {"g_rel": g0, "g_r5off": g1, "shift_rel_minus_r5off": g0 - g1}
    moved = [c for c, v in comp.items() if v["shift_rel_minus_r5off"] != 0]
    moved_txt = [f"{c} {comp[c]['shift_rel_minus_r5off']:+.3f}" for c in moved]
    res["BESIDE"] = comp
    lines.append(f"ROW 415 BESIDE: R5 {'reaches' if moved else 'does not reach'} the advice readout at seed 0 "
                 f"({', '.join(moved_txt) or 'none moved'})")
    res["floor"] = ok
    res["verdicts"] = lines
    res["clone_commit"] = L.meta["commit"]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=str) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"setup": setup, "go": go, "report": report}[cmd]()
