"""
The standing scorer: the registered analysis every batch shares (PROCESS §9-10), driven by a declarative `Spec` that a
registration fills in (`reviews/TEMPLATE-registration.md` maps onto it slot for slot). A version's scorer is a thin
file, `score_<version>.py`, that builds its Spec and calls `run(spec)` before any test-seed run exists.

Rules, each in one place here:
- **Carried list** (`carried`): the base re-run on the batch's seeds; a pattern is carried if base passes it on
  >= CARRIED_MIN seeds under the deciding harnesses (`passes`): the latest registered check; P1 and H1 by
  `targets.passes_1101b`; C4 by C4S_*; LA by LA_diff and LA_r. Left out (`live`): excluded patterns, targets in doubt,
  calibration-settled ones, and patterns whose every banded statistic is in doubt (SL1, PS1, PS2).
- **Harm** (`harm_rule`), for the candidate and each arm: passes on <= COUNT_MAX seeds, or, for a deciding statistic
  whose base mean lies within EDGE_SD base SDs of a band edge (edge-sitting), a paired mean shift toward that edge of
  more than SHIFT_SD base SDs. Failing patterns never veto (only carried ones are judged).
  harm_mode "gated" (from the next registration; `judge_gated`): harmed iff, on a statistic its pass rule reads
  (`_gate_stats(pid, full=True)`: bands, orderings, in-doubt statistics the verdict reads), the paired shift toward a
  finite edge exceeds GATE_K SDs (max of the reference base SD and the paired-difference SD) and the arm's pooled mean
  ends within GATE_NEAR_SD reference SDs of that edge or past it; COUNT_FALLBACK patterns by count. Carried list and SDs
  come from the pooled harm reference (`build_harm_reference`, out/harm-reference.json; Spec.harm_reference).
- **Counted tests** (`counted_rule`): rule "band" (pooled mean in band and in band on >= k of n) or "sign" (sign as
  predicted on >= k of n). Null first: a test the null passes by the same rule counts only if the paired candidate -
  null shift is in the predicted direction on >= k of n.
- **Near-null weights**: every zero arm must give the fitted arm's verdict: no-harm, each counted test and each
  deciding falsifier ("verdict", PROCESS §10's wording) or, as v8e4 registered it, the same harmed set ("harmed_set").
- **Falsifiers**: an arm's pooled mean against a threshold, or a two-sided specificity check (paired shift > sd base
  SDs, with predicted-shift intervals exempted).
- **Calibration replication**: each row's mean pooled over the batch's seeds in its band.
- **GO margin** (first process retro): a calibration pass on spent seeds (`Spec.spent_screen`, or
  `--go`) reads GO only if every counted row (each calibration row, and each counted test's own band or sign) has its
  pooled mean at least GO_MARGIN_SD between-seed SDs (ddof 1) inside every finite edge. Otherwise it reads
  "GO (advisory: rows at the edge: ...)" and the candidate does not pass to registration on it (the spent-seed GO held
  at the counted registration 1 time in 7, each failure one row at its band edge). Failing outright reads NO-GO.
- **Sequential stop** (PROCESS 34 (3), PROCESS 9): a GO pass read seed by seed (`--go ... --sequential`) stops NO-GO-EARLY
  when a gated row (>= 2 seeds) sits more than SEQ_STOP_SD between-seed SDs outside its band, a counted band test can no
  longer reach k of n, or every row is decided (the remaining seeds, each within SEQ_STOP_SD SDs, cannot move it across
  an edge or margin line) and one is decided out or at the edge (`seq_state`). The pre-check (precheck.py) runs first.
- A pre-review carried list (old harness keys) is scored beside the registered one and reported only.

Outputs: out/<version>-RESULT.md (the registered sections, then the standard harm table: pattern x arm) and
out/<version>-RESULT.json. Base SDs are between-seed SDs (ddof 1) of the base re-run.

    python3 score.py --selftest     # synthetic cases; broken variants of the harm and null rules must fail them
    python3 score.py --build-harm-reference   # out/harm-reference.json from the pooled base re-runs
    python3 score.py --go <score_module> [--seeds 0,1,2,3,4] [--candidate TAG]   # spent-seed calibration pass
        [--candidate-switches "<switches>"] [--force-reason "<text>"] [--precheck-record <json>]   # PROCESS 34 (1)
        [--run-reason "<text>"] [--fixes row,row]                                                  # BASE-FAIL
        [--sequential | --precheck-only | --replay [--job <name>]]                                  # PROCESS 34 (3)
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

import consolidate as C
import targets as T
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

OUT = Path(__file__).with_name("out")
CARRIED_MIN = 3  # of 5: carried
COUNT_MAX = 2    # of 5: harmed by the count rule
EDGE_SD = 1.0    # base mean within this many base SDs of an edge: edge-sitting (v7w3 on)
# P8 left consolidate.EXCLUDED's role here once its band was corrected (CORRECTED P8_pre_post); EXCLUDED itself stays
# as it was, so the old spacing decision and DIAGNOSTICITY.md reproduce.
SCORE_EXCLUDED = C.EXCLUDED - {"P8"}
LARGE_MOVE_SD = 5.0  # report-only flag: a non-edge pattern moving this far is shown to the reviewer
SHIFT_SD = 2.0   # paired shift toward that edge beyond this many base SDs: harmed
GO_MARGIN_SD = 1.0  # a spent-seed GO passes to registration only if every counted row's pooled mean sits this many
                    # between-seed SDs inside each finite edge of its band; otherwise the GO is advisory
SEQ_MIN_SEEDS = 3   # the SD stop needs at least this many seeds ...
SEQ_FAST_SD = 5.0   # ... unless the row is more than this many historical SDs outside its band (then 2 seeds)
SEQ_HIST_MIN = 10   # historical SDs from at least this many spent base seeds where available (3 at the least)
SEQ_STOP_SD = 3.0   # PROCESS 34 (3), PROCESS 9: a GO pass read seed by seed stops NO-GO-EARLY once a gated row's pooled mean
                    # is more than this many between-seed SDs (from the seeds so far, at least 2) outside its band; the
                    # same multiple bounds where the remaining seeds can move a row's mean (seq_state)
# Gated harm rule (harm_mode "gated"; reviews/2026-11-04-harm-rule-review.md), from the next registration on.
GATE_K = 1.5         # paired shift toward a finite band edge beyond this many SDs (SD = max(reference base SD, paired-diff SD));
                     # (David, 3 Nov, after the implementation review's finding 6): 1.5, was 2
GATE_NEAR_SD = 1.0   # ... and the arm's pooled mean within this many reference base SDs of that edge, or past it
CARRIED_SHARE = 0.5  # carried: the pooled base passes on >= this share of the reference seeds; (finding 4): .5, so
                     # AT5 and N2 (14/25) are judged and LC (12/25) is reported, was .6 ("3 of 5" as a share)
# The pooled harm reference: base re-runs on the counted seeds 32-56. Tag -> seeds.
HARM_REFERENCE_TAGS = {"base-r5h": list(range(32, 37)), "base-r6h": list(range(37, 42)), "base-r7h": list(range(42, 47)),
                       "base-c1h": list(range(47, 52)), "base-c2h": list(range(52, 57))}
HARM_REFERENCE = "harm-reference.json"  # under out/
# Carried but not credited (PROCESS §10, right-reason audit): the base passes, but by a route the source does not
# describe, or through a harness that does not match the source. Judged and reported like any carried pattern, but its
# harm never vetoes. Pattern -> reason and the PREREGISTRATION section that decided it. Prospective only.
NOT_CREDITED = {
    # PH style review 2026-11-04 (reviews/2026-11-04-ph-style-review.md): intrusive help is ANSWER_AI and supportive HINT_AI
    # by construction, so the style sign is built in; PH is a calibration check (prospective, from HARNESS_1104 on)
    "PH": "the style effect is built in (intrusive = answer help, supportive = hint help); a calibration check, not a test",
    # D0061: on the shipped base (R5 on) C4S_gap reads .106 at full size (16 spent seeds, 0 of 16 in [.26, .44]) and
    # C4S_bottom .514 (0 of 16 in [.23, .44]); C4S_top is in band. A confirmed finding, recorded in the fast tier's
    # confirmed_out (checks/fast-targets.yaml); the bands stand
    "C4": "bottom-third dispersion comes from guessed (low-effort or rapid) answers, .47-.51 of their trap errors on the current base (full size, seeds 0-4; .29-.50 in the first trace), where test sources put guessing at about 1-25% of low attainers' dispersed errors (K41); moderate evidence (platform disengagement unsized); PREREGISTRATION \"C4: carried, not credited\" (rationale amended)",
    # Right-reason audit 2026-11-01 (reviews/2026-11-01-right-reason-audit.md); PREREGISTRATION "Right-reason audit"
    "KP-b": "strong arm runs on teacher knowledge (refutation; fails without it on both seeds), not the source's "
            "teaching mode (K24)",
    "EE1": "passes because accuracy rises; the systematic share on EE1's own answers is flat (.71-.78 by third), "
           "against Eedi's rising .30-.61",
    "EE3": "confidence judged before answering and compared by pooled means, not Eedi's within-question measure (K9)",
    "S1": "source is MOOC certificate earners with second accounts at different thresholds; it sets a parameter only",
    # S1 adoption 2026-11-02 (PREREGISTRATION "S1: adopted"; review B2): P5 became carried through the change it prompted
    "P5": "carried since S1 (task-class growth removed), the change P5 prompted; not credited until a right-reason audit "
          "of the rich-task harness (psi's unsourced spread now carries P5 alone)",
}


# --- spec -------------------------------------------------------------------------------------------------------

@dataclass
class Counted:
    key: str
    band: tuple             # (lo, hi); for rule "sign" only the sign of `direction` is read
    rule: str = "band"      # "band" or "sign"
    k: int = 4              # seeds that must pass (and the null rule's paired-shift count)
    direction: int = 1      # predicted direction of candidate - null (+1 up, -1 down)


@dataclass
class CalibRow:
    label: str
    band: tuple
    source: str = "patterns"  # "patterns": the candidate's stats key; "selfconcept": explore-selfconcept-<tag> path
    path: str = ""            # stats key, or a dotted path in the self-concept file ("year1.observed.DC1_near")
    fmt: str = "{:.3f}"
    show: bool = True         # printed in the replication line
    flag_out: bool = True     # " OUT" appended when outside the band


@dataclass
class Falsifier:
    name: str
    kind: str                 # "arm_mean" or "specificity"
    text: str                 # format string: {value} {state} {notes}
    decides: bool = False
    arm: str = ""             # arm_mean: tag
    key: str = ""             # arm_mean: key
    above: float = np.inf     # arm_mean: fires if the pooled mean > above
    keys: tuple = ()          # specificity: keys
    sd: float = 2.0           # specificity: |paired shift| > sd base SDs fires
    exempt: dict = field(default_factory=dict)  # specificity: key -> (lo, hi) predicted shift; fires outside it


@dataclass
class Spec:
    version: str
    seeds: list
    candidate: str
    base: str = "base"
    null: str = "base"                                  # null for the counted tests' null rule
    null_label: str = "base re-run"
    extra_nulls: dict = field(default_factory=dict)     # label -> tag, reported beside each counted test
    zero_arms: dict = field(default_factory=dict)       # name -> tag (near-null rule)
    other_arms: dict = field(default_factory=dict)      # name -> tag, harm reported only
    counted: dict = field(default_factory=dict)         # name -> Counted
    falsifiers: list = field(default_factory=list)
    calibration: list = field(default_factory=list)     # CalibRow
    calibration_held: bool = True                       # the seed-0 / pooled calibration record (PREREGISTRATION)
    sc_tag: str = ""                                    # explore-selfconcept tag for "selfconcept" rows
    pre_review: list = field(default_factory=list)      # pre-review carried list, reported only
    report_keys: list = field(default_factory=list)     # report-only stats: pooled means per arm
    near_null_compare: str = "verdict"                  # "verdict" (PROCESS §10), "harmed_set" (v8e4), or
                                                        # "verdict+calibration" (v8f r3: zero arm's pooled patterns
                                                        # calibration rows must pass/fail as the candidate's)
    match_arms: dict = field(default_factory=dict)      # name -> tag: no-harm outcome must equal the candidate's (decides);
                                                        # calibration rows that flip are named in the label (v8f r3, H arms)
    counterfactual_rules: bool = False                  # also score under the rules before 2026-11-02's corrections:
                                                        # nothing not credited, NW-h by its old rule (PROCESS §10 redraft)
    harm_mode: str = "section10"                        # harm_rule mode; v8e4's spec sets "either" (as registered);
                                                        # "gated": the gated continuous rule, which needs
    harm_reference: str = ""                            # the pooled harm reference (a file under out/, e.g.
                                                        # "harm-reference.json"; build_harm_reference) for mode "gated"
    match_rule: str = "outcome"                         # "outcome": a matched arm differs when its no-harm outcome does
                                                        # (v8f r3-r6); "shift-gated" (David 3 Nov; review
                                                        # reviews/2026-11-03-h-match-rule-review.md): it differs only on a
                                                        # pattern whose harm verdict differs AND whose paired shift arm vs
                                                        # candidate exceeds match_k SDs toward the harm
    match_k: float = 2.0
    label_adopted: str = "ADOPTED"
    label_not_adoptable: str = "NOT ADOPTABLE (calibration)"
    label_not_adopted: str = "NOT ADOPTED"
    title: str = ""
    target_registry: bool = False                       # (from the next registration): read targets.yaml;
                                                        # a counted test on a provisional or diagnostic row is reported,
                                                        # not counted; one on a row tuned by a constant in `fits` is refused
    fits: tuple = None                                  # the constants this change fitted (required when target_registry)
    graded_scoring: bool = False                        # (David; from the next registration): only targets graded as
                                                        # real tests (PLAYBOOK 4.4: firm evidence, adequate band) count. A
                                                        # counted test on any other graded key is reported with its
                                                        # counterfactual; a pattern not counted under is harmed in the
                                                        # report but never vetoes; the old harmed set prints beside the new
    spent_screen: bool = False                          # a calibration pass on spent seeds (rig 3): the verdict reads
                                                        # GO / GO (advisory: rows at the edge: ...) / NO-GO, never ADOPTED


# --- pattern verdicts -------------------------------------------------------------------------------------------

def stats(tag, s):
    return json.loads(C.out_path(tag, s).read_text())


# (David, 4 Nov 2026; immediate): IL1's "IL1_d30 > IL1_d1" clause is report-only (K49 DI6, Rohrer et al. 2015's
# schedule x delay p = .09). Safeguards: every run prints IL1_d30_minus_d1 (patterns.il_interleaving); STATUS.md prints
# IL1 under the full rule beside the reduced one (status.py); the reduced rule CREDITS IL1 only on a seed whose IL1 outcome
# no run had produced when was made, so on these seeds IL1 keeps the full rule's verdict (every past verdict and
# harm judgement is unchanged); the reduced rule's null check is traces/il1_reduced_null.md; the same family (IL3) is
# re-examined there. Frozen 5 Nov 2026: every seed with any out/patterns-*-seed*.json on disk.
IL1_SPENT_SEEDS = frozenset([*range(0, 19), *range(23, 28), *range(32, 62)])


def il1_rules(st):
    """IL1 under the full registered rule and under reduced rule (the delay clause reported only)."""
    cur = T.current()
    reduced = st["IL1_prac_blocked"] > st["IL1_prac_interleaved"] and cur["IL1_d1"][0] <= st["IL1_d1"] <= cur["IL1_d1"][1]
    return {"full": bool(reduced and st["IL1_d30"] > st["IL1_d1"]), "reduced": bool(reduced),
            "d30_minus_d1": float(st["IL1_d30"] - st["IL1_d1"])}


def passes(d, old=False):
    """Pattern -> pass for one run: latest registered checks, with the deciding harnesses (old=True: the pre-review
    harnesses' keys, *_h0, at their pre-review bands)."""
    st, c = d["stats"], {p: v for p, (_, v) in C.latest_corrected(d).items()}
    cur = T.current()
    ins = lambda k: cur[k][0] <= st[k] <= cur[k][1]
    if old:
        c["C4"] = .20 <= st["C4S_bottom_h0"] <= .40 and .50 <= st["C4S_top_h0"] <= .75 and st["C4S_gap_h0"] >= .15
        c["LA"] = .40 <= st["LA_diff_h0"] <= .90 and st["LA_r_h0"] >= .90
        c["EE1"] = st["EE1_peak_decile_h0"] <= 2 and st["EE1_top_over_bottom_h0"] <= 1 / 3
        return c
    c.update(T.passes_1101b(st))  # P1 and H1 on the HARNESS_1101B keys
    c["C4"] = ins("C4S_bottom") and ins("C4S_top") and ins("C4S_gap")
    c["LA"] = ins("LA_diff") and st["LA_r"] >= _SB.lit("model/score.py@235-1")
    if "IL1" in c and "IL1_d30" in st and d.get("seed") is not None and int(d["seed"]) not in IL1_SPENT_SEEDS:
        c["IL1"] = il1_rules(st)["reduced"]  # credited by the reduced rule only on an unspent seed
    return c


def _pid(stat):
    """Pattern ID (no dashes) a statistic belongs to; a restated statistic belongs to its original's pattern."""
    old = {new: o for o, new in T.RESTATED.items()}.get(stat, stat)
    return T.pattern_id(old).replace("-", "")


def deciding_keys(pid):
    """(key, band) pairs that decide a pattern, for the edge-sitting rule. Patterns judged by an ordering with no
    banded statistic (B2r, EE3, IL3, P11, PS4, NW-h) have none."""
    if pid == "P1":
        return [(k, T.BANDS_1101B[k]) for k in ("P1_share_1101b", "P1_gain_1101b")]
    if pid == "H1":
        return [(k, T.BANDS_1101B[k]) for k in ("H1_bottom_1101b", "H1_top_1101b")]
    if pid == "C4":
        return [(k, T.current()[k]) for k in ("C4S_bottom", "C4S_top", "C4S_gap")]
    if pid == "EE1":
        return [("EE1_top_over_bottom", (-np.inf, 1 / 3))]
    pre = pid.replace("-", "")
    return [(k, b) for k, b in T.bands().items() if _pid(k) == pre]


def stat_in_doubt_patterns():
    """Patterns whose every banded statistic is in doubt (targets.STAT_IN_DOUBT): nothing left to judge them by."""
    by = {}
    for k in T.current():
        if k not in T.RESTATED:
            by.setdefault(_pid(k), []).append(k)
    return {p for p, ks in by.items() if all(k in T.STAT_IN_DOUBT for k in ks)}


def live(pid):
    return (pid not in SCORE_EXCLUDED and pid not in T.TARGET_IN_DOUBT and pid not in T.SETTLED_AS_CALIBRATION
            and pid.replace("-", "") not in stat_in_doubt_patterns())


def load(tag, seeds, old=False, nwh_old=False):
    """seed -> (stats, pattern passes). nwh_old: NW-h by its rule before the correction (consolidate.nwh_check_old)."""
    out = {s: (d["stats"], passes(d, old)) for s in seeds for d in [stats(tag, s)]}
    if nwh_old:
        for s, (st, c) in out.items():
            if "NW-h" in c:
                c["NW-h"] = C.nwh_check_old(st)
    return out


def calibration_rows(spec, arm, seeds, sc):
    """Pooled calibration replication of one arm: (all ok, {label: {mean, band, ok}}, printed parts). Self-concept rows
    read the files in sc (the candidate's, for every arm)."""
    ok_all, cal, rep = True, {}, []
    for row in spec.calibration:
        vals = [arm[s][0][row.path] for s in seeds] if row.source == "patterns" else [_get(d, row.path) for d in sc]
        m = float(np.mean(vals))
        ok = row.band[0] <= m <= row.band[1]
        ok_all &= ok
        cal[row.label] = {"mean": m, "band": list(row.band), "ok": bool(ok), "source": row.source}
        if row.show:
            rep.append(f"{row.label} {row.fmt.format(m)}{'' if ok or not row.flag_out else ' OUT'}")
    return ok_all, cal, rep


def calib_flips(cal_c, cal_a, source="patterns"):
    """Rows (of one source) whose pooled pass/fail differs between the candidate's and another arm's calibration."""
    return sorted(k for k, v in cal_c.items() if v.get("source", "patterns") == source and k in cal_a
                  and cal_a[k]["ok"] != v["ok"])


def edge_rows(rows, margin_sd=GO_MARGIN_SD):
    """. rows: (label, per-seed values, (lo, hi)). Returns the rows whose pooled mean is not at least margin_sd
    between-seed SDs (ddof 1) inside every finite edge, each as {label, mean, sd, band, margin_sd}: margin_sd is the
    distance to the nearer finite edge in SDs (negative = outside). A row with SD 0 needs only to be inside."""
    out = []
    for label, vals, (lo, hi) in rows:
        v = np.asarray(vals, float)
        m = float(v.mean())
        sd = float(v.std(ddof=1)) if len(v) > 1 else 0.0
        d = min(m - lo if np.isfinite(lo) else np.inf, hi - m if np.isfinite(hi) else np.inf)
        inside = d >= margin_sd * sd if sd > 0 else d >= 0
        if not inside:
            out.append({"label": label, "mean": m, "sd": sd, "band": [lo, hi],
                        "margin_sd": (d / sd if sd > 0 else None) if np.isfinite(d) else None})
    return out


def go_rows(spec, arm, seeds, sc):
    """The counted rows of a spent-seed pass: every calibration row, and every counted test in its own metric
    (rule "band": its band; rule "sign": the predicted side of zero)."""
    rows = []
    for row in spec.calibration:
        vals = [arm[s][0][row.path] for s in seeds] if row.source == "patterns" else [_get(d, row.path) for d in sc]
        rows.append((row.label, vals, tuple(row.band)))
    for name, t in spec.counted.items():
        band = tuple(t.band) if t.rule == "band" else ((0.0, np.inf) if t.direction > 0 else (-np.inf, 0.0))
        rows.append((name, [arm[s][0][t.key] for s in seeds], band))
    return rows


def seq_rows(spec, seeds, before=None):
    """The GO rows (go_rows) on the seeds read so far, each as (label, values, band, seeds-in-band required or None,
    historical SD): a counted test with rule "band" must also be in band on >= k of the planned seeds (counted_rule).
    The historical SD is the row's between-seed SD over the spent seeds of historical base runs
    (precheck.historical_sd; `before` keeps runs written before then, for a replay): (sd, n) or (None, n)."""
    import precheck as PC
    arm = load(spec.candidate, seeds)
    sc = ([json.loads((OUT / f"explore-selfconcept-{spec.sc_tag}-seed{s}.json").read_text()) for s in seeds]
          if spec.sc_tag and any(r.source == "selfconcept" for r in spec.calibration) else [])
    kreq = {name: (t.k if t.rule == "band" else None) for name, t in spec.counted.items()}
    keys = {r.label: (r.path if r.source == "patterns" else None) for r in spec.calibration}
    keys.update({name: t.key for name, t in spec.counted.items()})
    out = []
    for lab, vals, band in go_rows(spec, arm, seeds, sc):
        hist = PC.historical_sd(keys[lab], IL1_SPENT_SEEDS, before) if keys.get(lab) else (None, 0)
        out.append((lab, vals, band, kreq.get(lab), hist))
    return out


def seq_state(rows, n_plan, stop_sd=SEQ_STOP_SD, margin_sd=GO_MARGIN_SD, min_seeds=SEQ_MIN_SEEDS, fast_sd=SEQ_FAST_SD,
              use_hist=True, use_count=True):
    """PROCESS 34 (3), as tuned by: the sequential rule on the seeds read so far. rows: (label, values, band,
    k required or None, (historical SD, its n) or None); n_plan: the seeds the pass was planned on. The SD is the row's
    historical between-seed SD from spent base runs (never the SD of the seeds so far: on 2 seeds v8h's V8E_ach_to_value
    read 27 such SDs out and ended inside its band); a row with no historical SD (fewer than 3 base seeds carry it, or a
    self-concept row) uses the SD of the seeds so far and never takes the 2-seed exception. Returns {verdict, reasons}:
      NO-GO-EARLY  on >= min_seeds seeds a row's pooled mean is more than stop_sd SDs outside its band, or on 2 seeds
                   more than fast_sd historical SDs; or a counted band test already has more seeds out of band than the
                   plan can spare (n_plan - k: exact, no SD involved); or (>= min_seeds seeds) every row is decided and
                   one is decided out of band or at the edge (a GO could be advisory at best)
      ROWS-DECIDED every row is decided inside its margin: harm and the arms are still read on every seed; the job runs on
      CONTINUE     otherwise
    A row is decided when the remaining n_plan - k seeds, each within stop_sd SDs of the mean so far, cannot carry the
    pooled mean across a band edge or a margin line: no such line lies inside mean +/- stop_sd x SD x (n_plan - k) /
    n_plan."""
    out, reasons, all_dec, dec_bad = [], [], True, []
    for row in rows:
        label, vals, (lo, hi), kreq = row[:4]
        hist = row[4] if len(row) > 4 else None
        v = np.asarray(vals, float)
        k = len(v)
        r = {"label": label, "k": k}
        if k < 2:
            all_dec = False
            out.append({**r, "decided": False})
            continue
        m, run_sd = float(v.mean()), float(v.std(ddof=1))
        hsd = hist[0] if (use_hist and hist and hist[0] is not None) else None
        sd, basis = (hsd, f"historical SD over {hist[1]} base seeds") if hsd is not None else (run_sd, "SD of these seeds")
        below, above = (lo - m if np.isfinite(lo) else -np.inf), (m - hi if np.isfinite(hi) else -np.inf)
        outside = max(below, above)
        r.update({"mean": m, "sd": sd, "sd_basis": basis, "band": [lo, hi]})
        far = outside > 0 and (sd == 0 or outside > stop_sd * sd)
        very_far = hsd is not None and outside > 0 and (sd == 0 or outside > fast_sd * sd)
        if (far and k >= min_seeds) or very_far:
            reasons.append(f"{label} {m:.3f} is {('%.1f' % (outside / sd)) if sd > 0 else 'inf'} SD outside "
                           f"{_band_txt((lo, hi))} on {k} seeds (SD {sd:.3f}, {basis})")
        n_out = int(np.sum((v < lo) | (v > hi)))
        if use_count and kreq is not None and n_out > n_plan - kreq:
            reasons.append(f"{label}: {n_out} of {k} seeds out of band; the counted rule needs {kreq} of {n_plan} in band")
        h = stop_sd * sd * (n_plan - k) / n_plan
        lines = [x for x in (lo, lo + margin_sd * sd, hi - margin_sd * sd, hi) if np.isfinite(x)]
        decided = k >= min_seeds and not any(m - h < x < m + h for x in lines)
        d = min(m - lo if np.isfinite(lo) else np.inf, hi - m if np.isfinite(hi) else np.inf)
        region = "out" if d < 0 else ("edge" if sd > 0 and d < margin_sd * sd else "inside")
        r.update({"decided": decided, "region": region})
        all_dec &= decided
        if decided and region != "inside":
            dec_bad.append(f"{label} decided {region} ({m:.3f} in {_band_txt((lo, hi))}, SD {sd:.3f}, {basis})")
        out.append(r)
    if reasons:
        v = "NO-GO-EARLY"
    elif all_dec and dec_bad:
        v, reasons = "NO-GO-EARLY", dec_bad
    elif all_dec and rows:
        v = "ROWS-DECIDED"
    else:
        v = "CONTINUE"
    return {"verdict": v, "reasons": reasons, "rows": out}


def go_verdict(passed, edges):
    """: NO-GO if the pass failed; GO only with no row at the edge; else GO, advisory (does not pass to
    registration)."""
    if not passed:
        return "NO-GO"
    if edges:
        return "GO (advisory: rows at the edge: " + ", ".join(
            f"{e['label']} {e['mean']:.3f} in {_band_txt(e['band'])}, SD {e['sd']:.3f}" for e in edges) + ")"
    return "GO"


def _band_txt(b):
    lo, hi = b
    return f"[{'-inf' if not np.isfinite(lo) else f'{lo:g}'}, {'inf' if not np.isfinite(hi) else f'{hi:g}'}]"


def carried(base, seeds, carried_min=CARRIED_MIN, live_fn=live):
    return [p for p in sorted(base[seeds[0]][1]) if live_fn(p) and sum(base[s][1][p] for s in seeds) >= carried_min]


# --- rules (pure; the self-test mutates these) ------------------------------------------------------------------

def edge_shifts(b, c, band, edge_sd=EDGE_SD, toward=1):
    """For each band edge the base sits within edge_sd base SDs of: (edge, paired shift toward it in base SDs)."""
    b, c = np.asarray(b, float), np.asarray(c, float)
    sd = b.std(ddof=1)
    if not sd > 0:
        return []
    out = []
    for edge, sign in ((band[0], -1), (band[1], 1)):
        if np.isfinite(edge) and abs(b.mean() - edge) <= edge_sd * sd:
            out.append((edge, toward * sign * (c - b).mean() / sd))
    return out


def harm_rule(nc, shifts, count_max=COUNT_MAX, shift_sd=SHIFT_SD, mode="either", far_exit=False, other_fail=False):
    """(harmed, by count, by edge) for a carried pattern: arm passes nc seeds; shifts from edge_shifts.
    mode "either" (v8e4 as registered): harmed by count or by edge. mode "section10" (PROCESS §10's wording, v8e5 on):
    an edge-sitting pattern is excused a count failure only where it comes from noise at the edge it sits at: it is
    harmed by a shift toward that edge > shift_sd, by leaving its band through the FAR edge (far_exit), or by one of its
    non-edge statistics failing by count (other_fail; v8e5 review B3). Other patterns by count."""
    by_count = nc <= count_max
    by_edge = any(s > shift_sd for _, s in shifts)
    if mode == "section10" and shifts:
        return by_edge or far_exit or other_fail, by_count, by_edge
    if mode not in ("either", "section10"):
        raise ValueError(mode)
    return by_count or by_edge, by_count, by_edge


def stat_flags(b, c, band, edge_sd=EDGE_SD, count_max=COUNT_MAX, carried_min=CARRIED_MIN):
    """Per deciding statistic: (edge shifts, far-edge exit, count failure). far exit: the arm's pooled mean is outside
    the band on a side whose edge the base does not sit at; count failure (non-edge statistics only): base in band on
    >= carried_min seeds and the arm on <= count_max."""
    b, c = np.asarray(b, float), np.asarray(c, float)
    lo, hi = band
    sh = edge_shifts(b, c, band, edge_sd)
    at = {e for e, _ in sh}
    m = c.mean()
    far = bool((m < lo and lo not in at) or (m > hi and hi not in at)) if sh else False
    inb = lambda x: int(((lo <= x) & (x <= hi)).sum())
    fail = (not sh) and inb(b) >= carried_min and inb(c) <= count_max
    return sh, far, fail


def counted_rule(c, n, band, rule="band", k=4, direction=1, use_null=True, directional=True, pooled=True):
    """Counted test with the null-first rule. c, n: candidate and null per seed (paired)."""
    c, n = np.asarray(c, float), np.asarray(n, float)
    lo, hi = band

    def own(x):
        if rule == "sign":
            return int((np.sign(x) == np.sign(direction)).sum()) >= k
        inb = int(((lo <= x) & (x <= hi)).sum()) >= k
        return inb and (lo <= x.mean() <= hi or not pooled)

    shift = c - n
    up = int((np.sign(direction) * shift > 0).sum()) if directional else int((shift != 0).sum())
    null_pass = own(n)
    ok = own(c) and (not (use_null and null_pass) or up >= k)
    return {"ok": bool(ok), "null_pass": bool(null_pass), "shift_k": up, "mean": float(c.mean()),
            "null_mean": float(n.mean()), "in_band": int(((lo <= c) & (c <= hi)).sum())}


# --- scoring ----------------------------------------------------------------------------------------------------

def unit_key(pid, k, stats):
    """The key a pattern's pass rule reads: Z1's tests on the unit's own test (k + "_unit") when every run carries it,
    as HARNESS_1104 reads them (patterns.py's Z1 rule); otherwise k. Fixes the edge rule reading Z1's old keys."""
    if pid == "Z1" and stats and all(k + "_unit" in st for st in stats):
        return k + "_unit"
    if pid == "LC" and k == "LC_rho" and stats and all("LC_rho_cr_mid" in st for st in stats):
        return "LC_rho_cr_mid"  # HARNESS_1104 reads LC on the midrank rho within CR (harm-rule review, 3 Nov)
    return k


def judge(base, arm, pids, seeds, keyed=True, mode="section10", ref=None):
    """pid -> harm record of an arm against the base (pids are judged only if base passes >= CARRIED_MIN). mode "gated"
 is judge_gated against the pooled reference ref (carried from the reference, not this base)."""
    if mode == "gated":
        if ref is None:
            raise ValueError('harm_mode "gated" needs the pooled harm reference')
        if not keyed:  # the pre-review list: judged by count against the reference's carried list
            return judge_gated(base, arm, pids, seeds, {**ref, "patterns": {p: {**r, "stats": {}} for p, r in ref["patterns"].items()}})
        return judge_gated(base, arm, pids, seeds, ref)
    rec = {}
    for pid in pids:
        nb, nc = sum(base[s][1][pid] for s in seeds), sum(arm[s][1][pid] for s in seeds)
        r = {"base": nb, "arm": nc, "carried": nb >= CARRIED_MIN, "edges": [], "max_shift": None}
        if not r["carried"]:
            rec[pid] = r
            continue
        shifts, far_exit, other_fail = [], False, False
        for k, band in (deciding_keys(pid) if keyed else []):
            k_read = unit_key(pid, k, [base[s][0] for s in seeds] + [arm[s][0] for s in seeds])
            if not all(k_read in base[s][0] and k_read in arm[s][0] for s in seeds):
                continue
            b = [base[s][0][k_read] for s in seeds]
            c = [arm[s][0][k_read] for s in seeds]
            sh, far, fail = stat_flags(b, c, band)
            far_exit, other_fail = far_exit or far, other_fail or fail
            for edge, x in sh:
                shifts.append((edge, x))
                r["edges"].append({"key": k, "edge": float(edge), "shift": float(x), "far_exit": far})
            nearest = _toward_nearest(b, c, band)
            if nearest is not None and (r["max_shift"] is None or nearest > r["max_shift"][1]):
                r["max_shift"] = (k, nearest)
        r["harmed"], r["by_count"], r["by_edge"] = harm_rule(nc, shifts, mode=mode, far_exit=far_exit, other_fail=other_fail)
        r["far_exit"], r["other_fail"] = far_exit, other_fail
        rec[pid] = r
    return rec


def _toward_nearest(b, c, band):
    """Paired shift toward the nearer finite edge, in base SDs (reported for every carried pattern)."""
    b, c = np.asarray(b, float), np.asarray(c, float)
    sd = b.std(ddof=1)
    edges = [(e, s) for e, s in ((band[0], -1), (band[1], 1)) if np.isfinite(e)]
    if not sd > 0 or not edges:
        return None
    e, s = min(edges, key=lambda es: abs(b.mean() - es[0]))
    return float(s * (c - b).mean() / sd)


# Orderings that decide a pattern beside its bands (patterns.py's pass rules): (greater, lesser) pairs, gated as the
# statistic greater - lesser with its edge at 0 (review of the H-match rule: "for AT5, bottom minus top").
ORDERINGS = {"AT5": [("AT5_bottom", "AT5_top")], "N2": [("N2_overall", "N2_top")], "NW-i": [("NWi_wicked", "NWi_structured")],
             "H1": [("H1_top_1101b", "H1_bottom_1101b")], "TK": [("TK_trap", "TK_other")], "B1": [("B1_map", "B1_test")],
             "IL1": [("IL1_prac_blocked", "IL1_prac_interleaved"), ("IL1_d30", "IL1_d1")],
             "Z1": [("Z1_hint_practice", "Z1_answer_practice")],
             "IL3": [("IL3_high", "IL3_low")]}  # added by (patterns.py: IL3_high > IL3_low)
# Orderings added by. The shift-gated H match keeps the gate set it was registered with, so it reads
# _gate_stats(pid) without them; the gated harm rule reads _gate_stats(pid, full=True).
ORDERINGS_GATED = {"IL3"}
# Single statistics in doubt (targets.STAT_IN_DOUBT) that a live pattern's verdict still reads: deciding_keys leaves
# them out (targets.bands()), so a candidate could break the pattern through them unseen (review: "G2's verdict reads
# G2_heavy ... gated nowhere"). The gated rule gates them at their current band; _gate_covers_rules catches one missing.
# Conditions of pass rules that are thresholds or orderings with no band in targets (sign checks, ">= 0.5", the NW-h
# rule): gated by the gated harm rule only (full=True), each as a linear combination of statistics with its edge at the
# threshold (implementation review 2026-11-03, finding 3: "all are thresholds or orderings at 0"). A str band names a
# current target band (C4t reads C4's bands). The shift-gated H match does not read these.
THRESHOLDS_GATED = {
    "B2r": [("B2r_teacher", {"B2r_teacher": 1}, (0.0, np.inf)), ("B2r_peer", {"B2r_peer": 1}, (0.0, np.inf)),
            ("B2r_teacher-B2r_peer", {"B2r_teacher": 1, "B2r_peer": -1}, (0.0, np.inf))],
    "B2": [("B2_teacher", {"B2_teacher": 1}, (0.0, np.inf)), ("B2_peer", {"B2_peer": 1}, (0.0, np.inf)),
           ("B2_teacher-B2_peer", {"B2_teacher": 1, "B2_peer": -1}, (0.0, np.inf))],
    "PS4": [("PS4_helpless", {"PS4_helpless": 1}, (-np.inf, 0.0)),
            ("PS4_other-PS4_helpless", {"PS4_other": 1, "PS4_helpless": -1}, (0.0, np.inf))],
    "NW-h": [("NWh_wicked_early", {"NWh_wicked_early": 1}, (0.0, np.inf)), ("NWh_wicked_late", {"NWh_wicked_late": 1}, (-np.inf, 0.0)),
             ("NWh_flat_late-NWh_wicked_late/2", {"NWh_flat_late": 1, "NWh_wicked_late": -.5}, (0.0, np.inf))],
    "EE3": [("EE3_correct-EE3_popular", {"EE3_correct": 1, "EE3_popular": -1}, (0.0, np.inf)),
            ("EE3_popular-EE3_other", {"EE3_popular": 1, "EE3_other": -1}, (0.0, np.inf))],
    "P12": [("P12_quiz_learner-P12_quiz_item", {"P12_quiz_learner": 1, "P12_quiz_item": -1}, (0.0, np.inf)),
            ("P12_self_item-P12_self_learner", {"P12_self_item": 1, "P12_self_learner": -1}, (0.0, np.inf))],
    "RG1": [("RG1_bottom_share", {"RG1_bottom_share": 1}, (0.5, np.inf))],
    "W1": [("W1_high_aff", {"W1_high_aff": 1}, (0.0, np.inf)),
           ("W1_high_aff-2*W1_low_aff", {"W1_high_aff": 1, "W1_low_aff": -2}, (0.0, np.inf)),
           ("W1_doubters-W1_confident", {"W1_doubters": 1, "W1_confident": -1}, (0.0, np.inf))],
    "C4t": [("C4t_bottom", {"C4t_bottom": 1}, "C4_bottom"), ("C4t_top", {"C4t_top": 1}, "C4_top"), ("C4t_gap", {"C4t_gap": 1}, "C4_gap")],
}
# Live patterns the gated rule cannot gate: the count rule decides them under harm_mode "gated", and only when this
# batch's base passes (> COUNT_MAX). Pattern -> reason. _gate_covers_rules fails on an ungated live pattern not listed
# here, and on a listed one that has a gate statistic.
COUNT_FALLBACK = {
    "P11": "a disjunction (signs of P11_between and P11_within differ, OR |P11_ratio| >= 3): either branch alone passes, "
           "so a shift toward one branch's edge is no harm while the other holds, and no single statistic has an edge",
}
GATE_IN_DOUBT = {"G2": ("G2_heavy",), "P7": ("P7_item_ratio",), "KP-a": ("KPa_diff",), "M4": ("M4_downhill", "M4_reciprocity")}


def _gate_stats(pid, full=False):
    """(name, getter, band) for every statistic that decides pid, as its pass rule reads it: its banded statistics
    (Z1's tests on the unit keys when present, as HARNESS_1104 reads them) and its orderings. full=False: the set the
    shift-gated H match was registered with, unchanged. full=True (the gated harm rule): every statistic
    the pass rule reads, including single statistics in doubt that the verdict still reads (G2_heavy, P7_item_ratio,
    KPa_diff), the orderings (IL3), PH on the statistic HARNESS_1104 reads and EE1's peak decile; checked against
    the pass rules by _gate_covers_rules()."""
    out = []
    if full and pid == "PH":  # HARNESS_1104: PH_style_intrusive_r < 0 (PH_intrusive / PH_supportive are not read)
        return [("PH_style_intrusive_r", lambda st: st["PH_style_intrusive_r"], (-np.inf, 0.0))]
    keys = deciding_keys(pid)
    if full:
        keys = keys + [(k, T.current()[k]) for k in GATE_IN_DOUBT.get(pid, ())]
    for k, band in keys:
        if pid == "Z1":
            out.append((k, (lambda st, k=k: st[k + "_unit"] if k + "_unit" in st else st[k]), band))
        elif pid == "LC" and k == "LC_rho":
            out.append((k, (lambda st: st["LC_rho_cr_mid"] if "LC_rho_cr_mid" in st else st["LC_rho"]), band))
        else:
            out.append((k, (lambda st, k=k: st[k]), band))
    for g, l in ([] if pid in ORDERINGS_GATED and not full else ORDERINGS.get(pid, [])):
        out.append((f"{g}-{l}", (lambda st, g=g, l=l: st[g] - st[l]), (0.0, np.inf)))
    if full and pid == "EE1":
        out.append(("EE1_peak_decile", lambda st: st["EE1_peak_decile"], (-np.inf, 2.0)))
    if full:
        for name, coef, band in THRESHOLDS_GATED.get(pid, []):
            out.append((name, (lambda st, coef=coef: sum(c * st[k] for k, c in coef.items())),
                        T.current()[band] if isinstance(band, str) else band))
    if pid == "NW-c":
        out.append(("NWc_order", lambda st: abs(st["NWc_ratio_all"] - 1) - abs(st["NWc_ratio_top"] - 1), (0.0, np.inf)))
    if pid == "Z1":
        out.append(("Z1_answer_practice", lambda st: st["Z1_answer_practice"], (0.0, np.inf)))
    if pid == "D1":
        out.append(("D1_trap-2*D1_interactivity", lambda st: st["D1_trap"] - 2 * st["D1_interactivity"], (_SB.lit("model/score.py@642-1"), np.inf)))
    return out


def _orderings_match_rules():
    """Every gated ordering's statistics appear in that pattern's pass rule (patterns.py, or targets.passes_1101b)."""
    import re
    src = (Path(__file__).with_name("patterns.py").read_text(), Path(__file__).with_name("targets.py").read_text())
    fails = []
    for pid, pairs in ORDERINGS.items():
        m = re.search(r'\n\s+"' + re.escape(pid) + r'": (.*?)(?=\n\s+"[A-Za-z0-9-]+": |\n\s+\})', src[0], re.S)
        if pid in ("H1", "P1"):  # their verdicts come from targets.passes_1101b, not patterns.py's older rule
            t = src[1]
            rule = t[t.index("def passes_1101b"):t.index("\n\n", t.index("def passes_1101b"))]
        else:
            rule = m.group(1) if m else ""
        word = lambda key: re.search(r"(?<![A-Za-z0-9_])" + re.escape(key) + r"(?![A-Za-z0-9_])", rule)
        for g, l in pairs:
            if not word(g) or not word(l):
                fails.append(f"ordering {pid} {g}/{l} not in its pass rule")
    return fails


def _rule_keys(pid):
    """Statistics a pattern's verdict reads, parsed from the rule that decides it under HARNESS_1104: score.passes for
    C4 and LA, targets.passes_1101b for P1 and H1, otherwise patterns.py's first rule for pid (the full one; later
    version dicts reuse it). None when no rule is found. Band names (inside's first argument) are not statistics read."""
    import re
    here = Path(__file__)
    if pid == "NW-h":  # patterns.py: "NW-h": consolidate.nwh_check(r), the corrected rule in one place
        t = here.with_name("consolidate.py").read_text()
        body = t[t.index("def nwh_check("):t.index("\ndef ", t.index("def nwh_check("))]
        rule = body[body.index("return "):]
    elif pid in ("P1", "H1"):
        t = here.with_name("targets.py").read_text()
        body = t[t.index("def passes_1101b"):t.index("\n\n", t.index("def passes_1101b"))]
        m = re.search(r'"' + pid + r'": (.*?)(?="[A-Z0-9]+": |\}$|\Z)', body, re.S)
        rule = m.group(1) if m else None
    elif pid in ("C4", "LA"):
        t = here.read_text()
        body = t[t.index("def passes("):t.index("\ndef ", t.index("def passes("))]
        m = re.search(r'c\["' + pid + r'"\] = (.*?)\n', body[body.index("c.update"):])
        rule = m.group(1) if m else None
    else:
        src = here.with_name("patterns.py").read_text()
        # the first entry "pid": <rule> that reads a statistic (r["...") is the rule; an entry ends at the next key of
        # its dict or at the dict's closing brace (instrument maps and version dicts reusing a verdict are skipped)
        rule = next((m.group(1) for m in re.finditer(r'(?<=[\s{])"' + re.escape(pid)
                                                      + r'": (.*?)(?=,\s*(?:#[^\n]*\n\s*)?"[A-Za-z0-9-]+": |,?\s*(?:#[^\n]*\n\s*)?\})', src, re.S)
                     if 'r[' in m.group(1)), None)
    if rule is None:
        return None
    rule = re.sub(r"#[^\n]*", "", rule)
    rule = re.sub(r'(r\["\w+"\]) if HARNESS_1104 else r\["\w+"\]', r"\1", rule)                       # LC
    rule = re.sub(r'r\["(\w+)" \+ \("(\w+)" if HARNESS_1104 else ""\)\]', r'r["\1\2"]', rule)          # Z1 unit keys
    if "if HARNESS_1104 else" in rule:                                                                 # PH: harness branch
        rule = rule[:rule.index("if HARNESS_1104 else")]
    keys = set(re.findall(r'(?:\br|\bst|\bstats)\["(\w+)"\]', rule)) | set(re.findall(r'\bins\("(\w+)"\)', rule))
    for tup in re.findall(r"for k in \(([^)]*)\)", rule):
        keys |= set(re.findall(r'"(\w+)"', tup))
    return keys


def _gate_keys(pid):
    """Statistics the gated harm rule reads for pid (_gate_stats(pid, full=True)), found by calling each getter on a
    recording mapping."""
    class _Rec(dict):
        def __init__(self):
            super().__init__()
            self.read = set()

        def __getitem__(self, k):
            self.read.add(k)
            return 1.0

        def __contains__(self, k):
            return True  # every run carries HARNESS_1104's keys (Z1 _unit, LC_rho_cr_mid)
    out = set()
    for _, get, _ in _gate_stats(pid, full=True):
        r = _Rec()
        get(r)
        out |= r.read
    return out


def _gate_covers_rules(pids=None, gate_keys=None):
    """For every live pattern the gated rule can gate (a non-empty _gate_stats(pid, full=True)): every statistic its
    pass rule reads is gated, and every gated statistic is one the rule reads. A pattern with no gate statistic falls
    back to the count rule and is not checked here."""
    import re
    gate_keys = gate_keys or _gate_keys
    if pids is None:
        src = Path(__file__).with_name("patterns.py").read_text()
        ruled = {m.group(1) for m in re.finditer(r'(?<=[\s{])"([A-Za-z0-9-]+)": (.*?)(?=,\s*(?:#[^\n]*\n\s*)?"[A-Za-z0-9-]+": '
                                                 r'|,?\s*(?:#[^\n]*\n\s*)?\})', src, re.S) if "r[" in m.group(2)}
        pids = sorted(ruled | {_pid(k) for k in T.current()} | set(ORDERINGS) | {"NW-h"})
    fails = []
    for raw in pids:
        if raw in ("AT1",):  # a plumbing check (patterns.py v6b), not a pattern
            continue
        pid = next((p for p in (raw, raw[:2] + "-" + raw[2:]) if p in ORDERINGS or _rule_keys(p) is not None), raw)
        if not live(pid):
            continue
        gk = gate_keys(pid)
        if gk and pid in COUNT_FALLBACK:
            fails.append(f"gate {pid}: declared a count fallback but has gate statistics {sorted(gk)}")
            continue
        if not gk:
            if pid not in COUNT_FALLBACK and _rule_keys(pid) is not None:
                fails.append(f"gate {pid}: no gate statistic and not a declared count fallback")
            continue
        rk = _rule_keys(pid)
        if rk is None:
            fails.append(f"gate {pid}: no pass rule found")
            continue
        if rk - gk:
            fails.append(f"gate {pid}: pass rule reads {sorted(rk - gk)}, not gated")
        if gk - rk:
            fails.append(f"gate {pid}: gates {sorted(gk - rk)}, which its pass rule does not read")
    return fails


# --- gated harm rule (harm_mode "gated") -------------------------------------------------------------------

def _band_js(band):
    return [None if not np.isfinite(e) else float(e) for e in band]


def reference_from(pooled, built_from, live_fn=None):
    """The harm reference from pooled base runs (seed -> (stats, passes)): per live pattern its pooled pass count, whether
    it is carried (passes on >= CARRIED_SHARE of the seeds) and credited, and per gate statistic (_gate_stats(pid,
    full=True)) the band, pooled mean, between-seed SD (ddof 1) and the edges it sits at (mean within EDGE_SD SDs).
    A pattern none of whose gate statistics every pooled run carries is ungateable: the count rule decides it."""
    live_fn = live_fn or live
    seeds = sorted(pooled)
    n = len(seeds)
    pats = {}
    for pid in sorted(pooled[seeds[0]][1]):
        if not live_fn(pid):
            continue
        nb = int(sum(bool(pooled[s][1][pid]) for s in seeds))
        st, absent, declared = {}, {}, []
        for name, get, band in _gate_stats(pid, full=True):
            declared.append(name)
            try:
                v = np.array([get(pooled[s][0]) for s in seeds], float)
            except KeyError as e:
                absent[name] = f"missing {e} in the pooled runs"
                continue
            if not np.all(np.isfinite(v)):
                absent[name] = f"non-finite on {int((~np.isfinite(v)).sum())} of {n} pooled seeds"
                continue
            m, sd = float(v.mean()), float(v.std(ddof=1))
            sit = [float(e) for e in band if np.isfinite(e) and abs(m - e) <= EDGE_SD * sd]
            st[name] = {"band": _band_js(band), "mean": m, "sd": sd, "edge_sitting": sit,
                        "edge_distance_sd": {str(float(e)): float(abs(m - e) / sd) if sd > 0 else None
                                             for e in band if np.isfinite(e)}}
        pats[pid] = {"passes": nb, "of": n, "rate": nb / n, "carried": nb / n >= CARRIED_SHARE - 1e-12,
                     "credited": pid not in NOT_CREDITED, "gateable": bool(st), "declared": declared, "absent": absent,
                     "stats": st}
    return {"rule": "gated harm rule (reviews/2026-11-04-harm-rule-review.md)",
            "built_from": {t: list(map(int, s)) for t, s in built_from.items()}, "seeds": [int(s) for s in seeds],
            "carried_share": CARRIED_SHARE, "edge_sd": EDGE_SD, "k": GATE_K, "near_sd": GATE_NEAR_SD,
            "universe": sorted(pooled[seeds[0]][1]), "live": sorted(pats),
            "carried": [p for p, r in pats.items() if r["carried"]],
            "carried_credited": [p for p, r in pats.items() if r["carried"] and r["credited"]],
            "ungateable_carried": [p for p, r in pats.items() if r["carried"] and not r["gateable"]],
            "patterns": pats}


def build_harm_reference(tags=None, write=True):
    """Pool the base re-runs (HARM_REFERENCE_TAGS: seeds 32-56) into out/harm-reference.json."""
    tags = tags or HARM_REFERENCE_TAGS
    pooled = {}
    for tag, seeds in tags.items():
        for s, v in load(tag, list(seeds)).items():
            if s in pooled:
                raise ValueError(f"seed {s} appears in two reference tags")
            pooled[s] = v
    ref = reference_from(pooled, tags)
    if write:
        (OUT / HARM_REFERENCE).write_text(json.dumps(ref, indent=1) + "\n")
    return ref



def ensure_harm_reference_file(p: Path) -> str:
    """Write the harm reference p from the pooled per-seed base runs (HARM_REFERENCE_TAGS, seeds 32-56) when they are
    here, and return its sha256. The runs stay with the machine that ran them, so on a fresh checkout the committed
    reference they built is read instead (D0033); with neither, the missing run is raised. The caller applies its own
    overlay first: the reference depends on the live set and bands."""
    import hashlib
    try:
        txt = json.dumps(build_harm_reference(write=False), indent=1) + "\n"
    except FileNotFoundError:
        if not p.exists():
            raise
        return hashlib.sha256(p.read_bytes()).hexdigest()
    if not p.exists() or p.read_text() != txt:
        p.write_text(txt)
    return hashlib.sha256(p.read_bytes()).hexdigest()

def reference_problems(ref, live_fn=None):
    """Why a harm reference no longer matches the current rule (empty: it matches): the live-pattern set, each live
    pattern's gate-statistic set (_gate_stats(pid, full=True)) and bands, and a carried pattern with a declared statistic
    the pooled runs could not supply (it would go ungated). Implementation review 2026-11-03, finding 2."""
    live_fn = live_fn or live
    if not all(k in ref for k in ("universe", "live")) or any("declared" not in r for r in ref["patterns"].values()):
        return ["built before the statistic-set check (no universe / live / declared): rebuild it"]
    out = []
    now_live = {p for p in ref["universe"] if live_fn(p)}
    if now_live != set(ref["patterns"]):
        out += [f"live pattern {p} is not in the reference" for p in sorted(now_live - set(ref["patterns"]))]
        out += [f"reference pattern {p} is no longer live" for p in sorted(set(ref["patterns"]) - now_live)]
    for pid, r in ref["patterns"].items():
        if pid not in now_live:
            continue
        now = {nm: _band_js(b) for nm, _, b in _gate_stats(pid, full=True)}
        if set(now) != set(r["declared"]):
            add, gone = sorted(set(now) - set(r["declared"])), sorted(set(r["declared"]) - set(now))
            out.append(f"{pid} gate statistics differ: now also {add or 'none'}, no longer {gone or 'none'}")
        for nm, s in r["stats"].items():
            if nm in now and now[nm] != s["band"]:
                out.append(f"{pid} {nm} band {s['band']} now {now[nm]}")
        if r["carried"] and r.get("absent"):
            out.append(f"{pid} is carried but its pooled runs cannot supply {r['absent']}")
    return out


def load_harm_reference(name):
    """Read a harm reference and refuse it if it no longer matches the current rule (reference_problems)."""
    if not name:
        raise ValueError('harm_mode "gated" needs Spec.harm_reference (build it with score.py --build-harm-reference)')
    p = Path(name) if Path(name).is_absolute() else OUT / name
    ref = json.loads(p.read_text())
    bad = reference_problems(ref)
    if bad:
        raise ValueError(f"harm reference {p.name} is stale (rebuild: score.py --build-harm-reference): " + "; ".join(bad))
    ref["path"] = str(p)
    return ref


def gate_rule(b, c, band, ref_sd, k=GATE_K, near_sd=GATE_NEAR_SD, toward=1, proximity=True, floor=True, zero_sd=True):
    """One gate statistic: per finite band edge, (edge, paired shift toward it in SDs, arm's pooled mean's distance inside
    the band from it in reference SDs (negative = past it), fires). SD = max(reference base SD, SD of the paired
    differences). Fires: shift > k and distance <= near_sd. A statistic with reference SD 0 (constant on the pooled base,
    e.g. EE1_peak_decile) fires at an edge when the arm's pooled mean is past it (outside the band); its shift and
    distance are then reported as +-inf or 0 (review 2026-11-03, finding 2). (toward, proximity, floor, zero_sd: the
    self-test's mutants.)"""
    b, c = np.asarray(b, float), np.asarray(c, float)
    d = c - b
    out = []
    if not np.isfinite(c).all() and np.isfinite(b).all():
        # diff review 3 Nov, finding 5: a statistic the arm can no longer compute (non-finite) while the base can
        # counts as firing, never as "does not fire"
        return [(float(e), float("inf"), float("-inf"), True) for e in band if np.isfinite(e)]
    if zero_sd and float(ref_sd) == 0.0:
        for e, sg in ((band[0], -1), (band[1], 1)):
            if np.isfinite(e):
                past = sg * (e - float(c.mean()))
                out.append((float(e), float(toward * sg * np.sign(d.mean()) * np.inf) if d.mean() != 0 else 0.0,
                            float(np.sign(past) * np.inf) if past != 0 else 0.0, bool(past < 0)))
        return out
    sd = max(float(ref_sd), float(d.std(ddof=1)) if len(d) > 1 and floor else 0.0)
    if not sd > 0 or not ref_sd > 0:
        return out
    for e, sg in ((band[0], -1), (band[1], 1)):
        if not np.isfinite(e):
            continue
        shift = toward * sg * float(d.mean()) / sd
        dist = sg * (e - float(c.mean())) / ref_sd
        out.append((float(e), shift, dist, bool(shift > k and (dist <= near_sd or not proximity))))
    return out


def judge_gated(base, arm, pids, seeds, ref, k=GATE_K, near_sd=GATE_NEAR_SD, fallback_needs_base=True, **rule_kw):
    """pid -> harm record under the gated rule. Carried, edge-sitting status and base SDs come from the pooled
    reference, never from this batch's base; the shift is the arm's paired shift from this batch's base. A pattern with
    no gate statistic in the reference (COUNT_FALLBACK: P11) is harmed by count: this batch's base passes it
    (> COUNT_MAX) and the arm passes it on <= COUNT_MAX. A gate statistic the reference holds but this batch's runs
    lack is an error, never a silent skip. (fallback_needs_base: the self-test's mutant.)"""
    rec = {}
    for pid in pids:
        nb, nc = sum(base[s][1][pid] for s in seeds), sum(arm[s][1][pid] for s in seeds)
        pr = ref["patterns"].get(pid)
        r = {"base": nb, "arm": nc, "carried": bool(pr and pr["carried"]), "edges": [], "max_shift": None,
             "gates": [], "rule": "gated", "ungated": sorted((pr or {}).get("absent", {}))}
        if not r["carried"]:
            rec[pid] = r
            continue
        fired = False
        for name, get, band in _gate_stats(pid, full=True):
            s_ref = pr["stats"].get(name)
            if s_ref is None:
                continue
            try:
                b = [get(base[s][0]) for s in seeds]
                c = [get(arm[s][0]) for s in seeds]
            except KeyError as e:
                raise ValueError(f"gated harm: {pid} {name} is in the harm reference but this batch's runs lack {e}") from None
            for e, shift, dist, f in gate_rule(b, c, band, s_ref["sd"], k, near_sd, **rule_kw):
                g = {"key": name, "edge": e, "shift": shift, "distance_sd": dist, "fires": f,
                     "edge_sitting": e in s_ref["edge_sitting"]}
                r["gates"].append(g)
                fired |= f
                if g["edge_sitting"]:
                    r["edges"].append({"key": name, "edge": e, "shift": shift, "far_exit": False})
                if r["max_shift"] is None or shift > r["max_shift"][1]:
                    r["max_shift"] = (name, shift)
        if r["gates"]:
            r["harmed"], r["by_count"], r["by_edge"] = fired, False, fired
        else:
            r["rule"] = "count (no gate statistic)"
            r["harmed"] = r["by_count"] = (nb > COUNT_MAX or not fallback_needs_base) and nc <= COUNT_MAX
            r["by_edge"] = False
        r["far_exit"], r["other_fail"] = False, False
        rec[pid] = r
    return rec


def judge_matched(base, arm, car, seeds, mode, ref=None, judge_fn=None, no_veto=None):
    """Harmed credited patterns of a matched H arm, judged by the candidate's own harm rule: the same mode and, under
    harm_mode "gated", the same pooled reference (the gated rule also judges the matched H arms, one rule on both
    sides; a mixed rule would fail on the rule difference alone). judge_fn: the self-test's mutant."""
    return harmed_of((judge_fn or judge)(base, arm, car, seeds, mode=mode, ref=ref), no_veto)


def match_shift_gated(base, cand, arm, harmed_c, harmed_a, seeds, k):
    """Shift-gated match: a pattern whose harm verdict differs between the arm and the candidate makes them differ
    only if, on one of its deciding statistics (bands and orderings), the harmed side's paired shift from the other side
    exceeds k SDs toward either finite edge of that statistic's band (the harm's direction: leaving the band through
    either edge); the SD is the base's between-seed SD, floored at the SD of the paired differences (run drift). A
    pattern with no statistic it can be gated on differs on its verdict alone."""
    gated = []
    for pid in sorted(harmed_c ^ harmed_a):
        hurt, other = (arm, cand) if pid in harmed_a else (cand, arm)
        best = None
        for name, get, band in _gate_stats(pid):
            try:
                b = np.array([get(base[s][0]) for s in seeds], float)
                h = np.array([get(hurt[s][0]) for s in seeds], float)
                o = np.array([get(other[s][0]) for s in seeds], float)
            except KeyError:
                continue
            sd = max(b.std(ddof=1), (h - o).std(ddof=1))
            edges = [sg for e, sg in ((band[0], -1), (band[1], 1)) if np.isfinite(e)]
            if not sd > 0 or not edges:
                continue
            x = max(float(sg * (h - o).mean() / sd) for sg in edges)
            if best is None or x > best[1]:
                best = (name, x)
        counts = best is None or best[1] > k
        gated.append({"pattern": pid, "counts": counts, "stat": best[0] if best else None,
                      "shift_sd": round(best[1], 2) if best else None,
                      **({"reason": "no statistic to gate on"} if best is None else {})})
    return not any(g["counts"] for g in gated), gated


def _match_cases(k=2.0, orderings=True):
    """Planted cases for match_shift_gated (check the direction): 3 SD toward the harm counts, 1 SD does not, a shift
    away from every edge does not, a 3-SD ordering flip counts."""
    seeds = range(5)
    rng = np.random.default_rng(7)
    bvals = rng.normal(0.05, 0.02, 5)
    mk = lambda d5, bot, top: {s: ({"AT5_d": float(d5[s]), "AT5_bottom": float(bot[s]), "AT5_top": float(top[s])}, {}) for s in seeds}
    base = mk(bvals, np.full(5, .6), np.full(5, .5))
    cand = mk(bvals, np.full(5, .6), np.full(5, .5))
    sd = bvals.std(ddof=1)
    fails = []
    for name, arm, want in [("3 SD toward the lower edge", mk(bvals - 3 * sd, np.full(5, .6), np.full(5, .5)), False),
                            ("1 SD toward the lower edge", mk(bvals - 1 * sd, np.full(5, .6), np.full(5, .5)), True),
                            ("3 SD toward the upper edge", mk(bvals + 5 * sd, np.full(5, .6), np.full(5, .5)), False),
                            ("shift away from both edges (none)", mk(bvals, np.full(5, .6), np.full(5, .5)), True),
                            ("ordering flipped by 3 SD", mk(bvals, np.full(5, .6) - 3 * .05 + rng.normal(0, .001, 5), np.full(5, .5)), False)]:
        saved = dict(ORDERINGS)
        if not orderings:
            ORDERINGS.pop("AT5", None)
        try:
            same, g = match_shift_gated(base, cand, arm, set(), {"AT5"}, seeds, k)
        finally:
            ORDERINGS.clear(); ORDERINGS.update(saved)
        if same is not want:
            fails.append(f"match gate: {name} gave same={same}")
    return fails


def _synthetic_reference():
    """(pool, ref): a synthetic 25-seed pooled base and its harm reference (reference_from): AT5 (AT5_d and the ordering
    AT5_bottom > AT5_top), G2 (G2_share, G2_heavy, G2_partial), PS4 (thresholds at 0), EE1 (EE1_peak_decile constant:
    reference SD 0) and P11 (no gate statistic)."""
    rng = np.random.default_rng(64)
    cur = T.current()
    mid = lambda k: (cur[k][0] + cur[k][1]) / 2
    pool = {}
    for s in range(25):
        st = {"AT5_d": mid("AT5_d") + rng.normal(0, _SB.lit("model/score.py@1036-8")), "AT5_bottom": _SB.lit("model/score.py@1036-5") + rng.normal(0, _SB.lit("model/score.py@1036-9")), "AT5_top": _SB.lit("model/score.py@1036-6") + rng.normal(0, _SB.lit("model/score.py@1036-10")),
              "G2_share": mid("G2_share") + rng.normal(0, .004), "G2_heavy": mid("G2_heavy") + rng.normal(0, .01),
              "G2_partial": mid("G2_partial") + rng.normal(0, _SB.lit("model/score.py@1038-11")), "P11_between": _SB.lit("model/score.py@1038-2"), "P11_within": _SB.lit("model/score.py@1038-7"), "P11_ratio": _SB.lit("model/score.py@1038-3"),
              "PS4_helpless": -.05 + rng.normal(0, .005), "PS4_other": .05 + rng.normal(0, .005),
              "EE1_peak_decile": 1.0, "EE1_top_over_bottom": .10 + rng.normal(0, .01)}
        pool[s] = (st, {p: True for p in GATED_CASE_PIDS})
    return pool, reference_from(pool, {"synthetic": list(range(25))}, live_fn=lambda p: True)


GATED_CASE_PIDS = ("AT5", "G2", "P11", "PS4", "EE1")


def _gated_cases(judge_fn=None, **kw):
    """Planted cases for the gated harm rule, against the synthetic pooled reference (_synthetic_reference). Each
    case gives a batch base and an arm; kw goes to judge_gated, judge_fn replaces it (the mutants). item 4
    (carried and SDs from the pooled reference, never the batch base): a batch base passing 2 of 5 is still judged, and
    a shift of 4 batch SDs that is 1.33 reference SDs is no harm."""
    judge_fn = judge_fn or judge_gated
    pool, ref = _synthetic_reference()
    cur = T.current()
    sd = lambda pid, name: (ref["patterns"][pid]["stats"][name]["sd"] if name in ref["patterns"][pid]["stats"]
                            else float(np.std([pool[s][0][name] for s in pool], ddof=1)))  # (a mutant dropped it)
    seeds = list(range(5))
    dev = {k: np.array([pool[s][0][k] for s in seeds]) - np.mean([pool[s][0][k] for s in seeds]) for k in pool[0][0]}

    def world(at={}, shift={}, noise={}, p11=5, bpass={}, vals={}):
        """(base, arm): base keys at the given means (pool deviations kept) or given values, arm = base + shift (+ noise);
        bpass: pattern -> seeds (of 5) this batch's base passes it on."""
        base, arm = {}, {}
        for i, s in enumerate(seeds):
            b = {k: float(vals[k][i]) if k in vals else (at[k] + dev[k][i]) if k in at else pool[s][0][k] for k in pool[s][0]}
            a = {k: b[k] + shift.get(k, 0.0) + (noise[k][i] if k in noise else 0.0) for k in b}
            base[s] = (b, {p: i < bpass.get(p, 5) for p in GATED_CASE_PIDS})
            arm[s] = (a, {p: (i < p11) if p == "P11" else True for p in GATED_CASE_PIDS})
        return base, arm

    lo, s5 = cur["AT5_d"][0], sd("AT5", "AT5_d")
    so = sd("AT5", "AT5_bottom-AT5_top")
    hi2, sh = cur["G2_heavy"][1], sd("G2", "G2_heavy")
    flip = np.array([1.0, -1.0, 1.0, -1.0, 0.0]) * 3 * s5 / np.std([1.0, -1.0, 1.0, -1.0, 0.0], ddof=1)
    z = np.array([-1.0, -.5, 0, .5, 1.0]) / np.std([-1.0, -.5, 0, .5, 1.0], ddof=1)  # SD 1 (ddof 1)
    small = lo + s5 + z * s5 / 3                                                      # batch SD = reference SD / 3
    sp = sd("PS4", "PS4_helpless")
    cases = [
        ("batch base passes 2 of 5, reference carries: judged, 3 SD toward the low edge ending past it: harm", "AT5",
         world({"AT5_d": lo + 2 * s5}, {"AT5_d": -3 * s5}, bpass={"AT5": 2}), True),
        ("batch SD = reference SD / 3: 4 batch SDs toward (1.33 reference SDs), ending past the edge: no harm", "AT5",
         world(shift={"AT5_d": -4 * s5 / 3}, vals={"AT5_d": small}), False),
        ("PS4_helpless 3 SD toward its threshold 0, ending past it: harm", "PS4",
         world({"PS4_helpless": -2 * sp}, {"PS4_helpless": 3 * sp}), True),
        ("PS4_helpless 3 SD away from 0: no harm", "PS4", world(shift={"PS4_helpless": -3 * sp}), False),
        ("reference SD 0 (EE1_peak_decile constant 1): arm's pooled mean 3, past the edge 2: harm", "EE1",
         world(shift={"EE1_peak_decile": 2.0}), True),
        ("reference SD 0: arm's pooled mean at the edge 2 (inside): no harm", "EE1", world(shift={"EE1_peak_decile": 1.0}), False),
        ("no gate statistic (P11): batch base 2 of 5, arm 2 of 5: no harm (the base must pass)", "P11",
         world(p11=2, bpass={"P11": 2}), False),
        ("3 SD toward the low edge, ending past it: harm", "AT5", world({"AT5_d": lo + 2 * s5}, {"AT5_d": -3 * s5}), True),
        ("3 SD toward the low edge, ending 3 SD inside: no harm", "AT5", world({"AT5_d": lo + 6 * s5}, {"AT5_d": -3 * s5}), False),
        (_SB.lit("model/score.py@1094-4"), "AT5", world({"AT5_d": lo + _SB.lit("model/score.py@1094-12") * s5}, {"AT5_d": -3 * s5}), True),
        ("1 SD toward the low edge, ending past it: no harm", "AT5", world({"AT5_d": lo + _SB.lit("model/score.py@1095-13") * s5}, {"AT5_d": -1 * s5}), False),
        ("3 SD away from every edge: no harm", "AT5", world({"AT5_d": lo + _SB.lit("model/score.py@1096-14") * s5}, {"AT5_d": 3 * s5}), False),
        ("3 SD toward with paired-diff SD 3x the base SD (floor): no harm", "AT5",
         world({"AT5_d": lo + 2 * s5}, {"AT5_d": -3 * s5}, {"AT5_d": flip}), False),
        ("ordering flipped by 3 SD: harm", "AT5", world({"AT5_bottom": .52, "AT5_top": .50}, {"AT5_bottom": -3 * so}), True),
        ("G2_heavy alone 3 SD toward its high edge, ending past it: harm", "G2",
         world({"G2_heavy": hi2 - 1.5 * sh}, {"G2_heavy": 3 * sh}), True),
        ("no gate statistic (P11): 2 of 5 by count: harm", "P11", world(p11=2), True),
        ("no gate statistic (P11): 3 of 5 by count: no harm", "P11", world(p11=3), False),
    ]
    fails = []
    for name, pid, (base, arm), want in cases:
        r = judge_fn(base, arm, [pid], seeds, ref, **kw)[pid]
        if r.get("harmed", False) is not want or not r["carried"]:
            fails.append(f"gated: {name} gave harmed={r.get('harmed')}{'' if r['carried'] else ' (not judged: not carried)'}")
        if pid == "P11" and r["rule"] != "count (no gate statistic)":
            fails.append("gated: P11 not judged by count")
    if ref["ungateable_carried"] != ["P11"]:
        fails.append(f"gated reference: ungateable {ref['ungateable_carried']}")
    return fails


def _matched_cases(judge_fn=None):
    """: under harm_mode "gated" a matched H arm is judged by the gated rule against the pooled reference, like the
    candidate. A matched arm 3 SD toward AT5_d's low edge, ending past it, is harmed (the match differs from an
    unharmed candidate); a matched arm whose statistics equal the base's but whose AT5 verdict fails on 3 of 5 seeds is
    not harmed (the gated rule reads statistics, not counts; section10 on the batch base would call it harmed by count)."""
    pool, ref = _synthetic_reference()
    seeds = list(range(5))
    lo = T.current()["AT5_d"][0]
    s5 = ref["patterns"]["AT5"]["stats"]["AT5_d"]["sd"]
    mu = np.mean([pool[s][0]["AT5_d"] for s in seeds])
    base = {s: ({**pool[s][0], "AT5_d": pool[s][0]["AT5_d"] - mu + lo + 2 * s5}, {p: True for p in GATED_CASE_PIDS}) for s in seeds}
    cand = {s: (dict(base[s][0]), dict(base[s][1])) for s in seeds}
    hurt = {s: ({**base[s][0], "AT5_d": base[s][0]["AT5_d"] - 3 * s5}, dict(base[s][1])) for s in seeds}
    count_only = {s: (dict(base[s][0]), {**base[s][1], "AT5": s < 2}) for s in seeds}
    car = ["AT5"]
    fails = []
    hc = judge_matched(base, cand, car, seeds, "gated", ref)
    for name, arm, want in (("matched arm 3 SD toward the edge, past it: harmed, the match differs", hurt, ["AT5"]),
                            ("matched arm failing AT5 on 3 of 5 with unchanged statistics: not harmed", count_only, [])):
        got = judge_matched(base, arm, car, seeds, "gated", ref, judge_fn)
        if got != want or (bool(got) == bool(hc)) is not (not want):
            fails.append(f"matched: {name} gave {got} (candidate {hc})")
    return fails


def _judge_batch_sd(base, arm, pids, seeds, ref, **kw):
    """Mutant (review 2026-11-03, finding 1): SDs from this batch's base (ddof 1), not the pooled reference."""
    pats = {}
    for p, r in ref["patterns"].items():
        st = {}
        for nm, get, _ in _gate_stats(p, full=True):
            if nm in r["stats"]:
                st[nm] = {**r["stats"][nm], "sd": float(np.std([get(base[s][0]) for s in seeds], ddof=1))}
        pats[p] = {**r, "stats": st}
    return judge_gated(base, arm, pids, seeds, {**ref, "patterns": pats}, **kw)


def _judge_batch_carried(base, arm, pids, seeds, ref, **kw):
    """Mutant (review 2026-11-03, finding 1): carried from this batch's base (>= CARRIED_MIN of 5), not the reference."""
    pats = {p: {**r, "carried": sum(base[s][1][p] for s in seeds) >= CARRIED_MIN} for p, r in ref["patterns"].items()}
    return judge_gated(base, arm, pids, seeds, {**ref, "patterns": pats}, **kw)


def _reference_cases(mutate=None):
    """reference_problems on the synthetic reference: as built it matches; a gate statistic added after the build, a
    live pattern added after it, and a carried pattern whose pooled runs lack a statistic are each refused. mutate: a
    mutant replacing reference_problems."""
    import copy
    check = mutate or reference_problems
    pool, ref = _synthetic_reference()
    yes = lambda p: True
    fails = [] if not check(ref, yes) else [f"reference: fresh synthetic reference refused: {check(ref, yes)}"]
    r1 = copy.deepcopy(ref)
    r1["patterns"]["G2"]["declared"].remove("G2_heavy")
    r1["patterns"]["G2"]["stats"].pop("G2_heavy")
    r2 = copy.deepcopy(ref)
    r2["patterns"].pop("PS4")
    r3 = copy.deepcopy(ref)
    r3["patterns"]["AT5"]["absent"] = {"AT5_d": "non-finite on 2 of 25 pooled seeds"}
    for name, r in (("a gate statistic added after the build", r1), ("a live pattern added after the build", r2),
                    ("a carried pattern lacking a statistic", r3)):
        if not check(r, yes):
            fails.append(f"reference: {name} not refused")
    return fails


def legacy_rows(rec):
    """The registered no-harm table rows (v8e4 format)."""
    rows = []
    for pid, r in rec.items():
        if not r["carried"]:
            rows.append(f"| {pid} | {r['base']} | {r['arm']} | not carried by this base |")
            continue
        note = "".join(f" {e['key']} edge-sitting, shift toward edge {e['shift']:+.1f} SD;" for e in r["edges"])
        rows.append(f"| {pid} | {r['base']} | {r['arm']} | {'**yes**' if r['harmed'] else ''} |{note}")
    return rows


def graded_not_counted():
    """: pattern -> role for every pattern the graded scoring prints but does not count as a veto (target_grades)."""
    import target_grades as TG
    import target_registry as TR
    ents = TR.entries(TR.load())
    pids = sorted({TR.pattern_of(k) for k in ents})
    roles = {p: TG.pattern_role([k for k, _ in deciding_keys(p)], ents) for p in pids}
    return {p: r for p, r in roles.items() if r not in (None, "acceptance")}


def no_veto_set(graded_scoring, not_credited=None, graded=None):
    """Patterns whose harm is reported but never vetoes: NOT_CREDITED, plus under every pattern not counted."""
    nc = set(NOT_CREDITED if not_credited is None else not_credited)
    if graded_scoring:
        nc |= set(graded_not_counted() if graded is None else graded)
    return nc


def harmed_of(rec, not_credited=None):
    """Harmed carried patterns that veto: a not-credited pattern's harm is reported (harm table) but never vetoes."""
    nc = NOT_CREDITED if not_credited is None else not_credited
    return [p for p, r in rec.items() if r["carried"] and r["harmed"] and p not in nc]


def harm_table(recs, seeds):
    """The standard harm table: one row per carried pattern, a column group per arm."""
    arms = list(recs)
    n = len(seeds)
    first = recs[arms[0]]
    head = "| Pattern | Base | Edge-sitting (base) | " + " | ".join(f"{a} | {a} shift (SD) | {a} verdict" for a in arms) + " |"
    lines = [head, "|" + "---|" * (3 + 3 * len(arms))]
    for pid, r0 in first.items():
        if not r0["carried"]:
            continue
        sit = ", ".join(f"{e['key']}@{e['edge']:g}" for e in r0["edges"]) or "—"
        cells = []
        for a in arms:
            r = recs[a][pid]
            if r["edges"]:
                e = max(r["edges"], key=lambda e: e["shift"])
                sh = f"{e['key']} {e['shift']:+.1f} (edge)"
            elif r["max_shift"]:
                sh = f"{r['max_shift'][0]} {r['max_shift'][1]:+.1f}"
                if abs(r["max_shift"][1]) > LARGE_MOVE_SD:
                    sh += " (large move: reviewer looks; report only)"
            else:
                sh = "— (no banded statistic)"
            why = "+".join(w for w, f in (("count", r["by_count"]), ("gate" if r.get("rule") == "gated" else "edge", r["by_edge"]), ("far edge", r.get("far_exit")),
                                          ("other statistic", r.get("other_fail"))) if f)
            verdict = f"**harmed ({why})**" if r["harmed"] else "ok"
            if r["harmed"] and pid in NOT_CREDITED:
                verdict = f"harmed ({why}); not credited: no veto"
            cells += [f"{r['arm']}/{n}", sh, verdict]
        lines.append(f"| {pid} | {r0['base']}/{n} | {sit} | " + " | ".join(cells) + " |")
    return lines


def _get(d, path):
    for p in path.split("."):
        d = d[p]
    return d


def _seed_label(seeds):
    return f"{seeds[0]}–{seeds[-1]}" if list(seeds) == list(range(seeds[0], seeds[-1] + 1)) else ", ".join(map(str, seeds))


def falsifier(f, spec, base, arm, arms):
    seeds = spec.seeds
    if f.kind == "arm_mean":
        v = float(np.mean([arms[f.arm][s][0][f.key] for s in seeds]))
        fired = v > f.above
        return fired, f.text.format(value=v, state="FIRES" if fired else "silent", notes="")
    fired, notes = False, []
    for k in f.keys:
        b = np.array([base[s][0][k] for s in seeds])
        c = np.array([arm[s][0][k] for s in seeds])
        shift = (c - b).mean()
        if k in f.exempt:
            hit = not (f.exempt[k][0] <= shift <= f.exempt[k][1])
        else:
            hit = abs(shift) / b.std(ddof=1) > f.sd
        fired |= hit
        notes.append(f"{k} {shift:+.3f} ({shift / b.std(ddof=1):+.1f} SD){' FIRES' if hit else ''}")
    return fired, f.text.format(value=None, state="FIRES" if fired else "silent", notes="; ".join(notes))


def counted_line(name, t, res, cand_label, n, extra):
    lo, hi = t.band
    note = ""
    if res["null_pass"]:
        note = f" (null passes: paired shift {'up' if t.direction > 0 else 'down'} on {res['shift_k']}/{n})"
    head = (f"{res['in_band']}/{n} in band {lo}–{hi}" if t.rule == "band"
            else f"sign {'+' if t.direction > 0 else '−'} predicted")
    ex = "".join(f"; {lab} {m:+.3f}" for lab, m in extra)
    return (f"- {name} {t.key}: {cand_label} {res['mean']:+.3f} ({head}); null {res['null_mean']:+.3f}{note}{ex}: "
            f"**{'pass' if res['ok'] else 'fail'}**")


def apply_target_registry(spec, reg=None):
    """(David, 4 Nov 2026; effective from the next registration), applied only when the registration
    sets Spec.target_registry. Returns (spec with the counted tests it may count, record of what was moved).
    - a counted test on a row tuned by a constant this change fitted (Spec.fits) is REFUSED (ValueError): a row used to
      choose a constant is never evidence for it;
    - a counted test on a provisional row (targets.yaml mapping incomplete) or a diagnostic one is REPORTED, NOT COUNTED:
      it moves to the report-only keys and cannot pass or fail the verdict;
    - a counted test on a row that repeats a held-out test (target_registry.REPEAT_FIELD) is REPORTED, NOT COUNTED;
    - live patterns whose deciding rows are all provisional are named (their harm still vetoes: loosening the harm
      rule, is not this decision's to make)."""
    import dataclasses
    import target_registry as TR
    if spec.fits is None:
        raise ValueError("target_registry on: declare Spec.fits, the constants this change fitted (an empty tuple if none)")
    reg = TR.load() if reg is None else reg
    ents, prov, tb = TR.entries(reg), TR.provisional_keys(reg), TR.tuned_by(reg)
    refused = {n: sorted(tb.get(t.key, set()) & set(spec.fits)) for n, t in spec.counted.items()
               if tb.get(t.key, set()) & set(spec.fits)}
    if refused:
        raise ValueError(f"counted tests on rows tuned by constants this change fitted: {refused}")
    missing = [t.key for t in spec.counted.values() if t.key not in ents]
    if missing:
        raise ValueError(f"counted tests on statistics with no targets.yaml entry: {missing}")
    import target_grades as TG  # PLAYBOOK §4.4,: only a key whose band clauses are firm, on a band that excludes
    keep, moved, cf = {}, {}, {}  # the null, counts; fit bands and report-only keys are reported with their counterfactual
    for n, t in spec.counted.items():
        e = ents[t.key]
        if e.get(TR.REPEAT_FIELD):
            moved[n] = {"key": t.key, "why": TR.REPEAT_MARK}
        elif e.get("role") == "diagnostic":
            moved[n] = {"key": t.key, "why": "diagnostic: " + e.get("role_basis", "")}
        elif t.key in prov:
            moved[n] = {"key": t.key, "why": "provisional mapping: " + ", ".join(TR.missing(e))}
        elif spec.graded_scoring and not TG.counts_as_test(e):
            moved[n] = {"key": t.key, "why": f"evidence grade (PLAYBOOK 4.4): {TG.key_role(e)}"}
        else:
            keep[n] = t
        if spec.graded_scoring and n in moved and not TG.counts_as_test(e):  # graded not a test: print the counterfactual
            cf[n] = t.key
    report = list(spec.report_keys) + [m["key"] for m in moved.values() if m["key"] not in spec.report_keys]
    prov_guards = sorted(p for p in {e.get("pattern") for e in ents.values()}
                         if p and live(p) and deciding_keys(p) and all(k in prov for k, _ in deciding_keys(p)))
    rec = {"counted_kept": sorted(keep), "reported_not_counted": moved, "fits": list(spec.fits),
           "provisional_guards": prov_guards, "graded_counterfactual": cf}
    return dataclasses.replace(spec, counted=keep, report_keys=report), rec


def registry_lines(rec):
    """The result file's target-registry line (none when the registration does not use the registry)."""
    if not rec:
        return []
    moved = "; ".join(f"{n} ({m['key']}: {m['why']})" for n, m in rec["reported_not_counted"].items()) or "none"
    return [f"Target registry (this change fitted {', '.join(rec['fits']) or 'nothing'}): counted "
            f"{', '.join(rec['counted_kept']) or 'none'}; reported, not counted: {moved}; live patterns whose deciding "
            f"rows are all provisional (their harm still vetoes): {', '.join(rec['provisional_guards']) or 'none'}.", ""]


def run(spec, standard=True, write=True):
    """Score a batch; returns (markdown lines, summary dict). standard=False leaves out the appended standard tables."""
    reg_rec, spec0 = None, spec
    if spec.target_registry:  # from the next registration; off for every scorer registered before
        spec, reg_rec = apply_target_registry(spec)
    S = spec.seeds
    n = len(S)
    sl = _seed_label(S)
    base, cand = load(spec.base, S), load(spec.candidate, S)
    null = base if spec.null == spec.base else load(spec.null, S)
    zero = {a: load(t, S) for a, t in spec.zero_arms.items()}
    other = {a: load(t, S) for a, t in spec.other_arms.items()}
    arms = {spec.candidate: cand, **{spec.zero_arms[a]: z for a, z in zero.items()},
            **{spec.other_arms[a]: o for a, o in other.items()}}
    ref = load_harm_reference(spec.harm_reference) if spec.harm_mode == "gated" else None
    if ref is not None:  # the carried list is the pooled reference's, not this batch's base
        missing = [p for p in ref["carried"] if p not in base[S[0]][1]]
        if missing:  # diff review 3 Nov, finding 5: a carried pattern absent from this batch would be skipped silently
            raise ValueError(f"gated harm: carried patterns {missing} are absent from this batch's runs")
        car = list(ref["carried"])
        car_line = (f"Carried (pooled harm reference {Path(ref['path']).name}: base re-runs "
                    f"{', '.join(f'{t} {_seed_label(v)}' for t, v in ref['built_from'].items())}, passes on >= "
                    f"{ref['carried_share']:.0%} of {len(ref['seeds'])} seeds; deciding harnesses): {', '.join(car)}")
    else:
        car = carried(base, S)
        car_line = f"Carried (base re-run on {sl}, deciding harnesses): {', '.join(car)}"
    L = [f"# {spec.title or spec.version + ' result'}", "", car_line, "",
         *registry_lines(reg_rec),
         "## No-harm, registered list (decides)", "", f"| Pattern | Base passes | {spec.candidate} passes | Harmed |", "|---|---|---|---|"]
    rec = judge(base, cand, car, S, mode=spec.harm_mode, ref=ref)
    L += legacy_rows(rec)
    harmed = harmed_of(rec, no_veto_set(spec.graded_scoring))
    if spec.graded_scoring:  # the first registrations under the rule print the old harmed set beside the new
        L += ["", f"graded scoring: harmed (vetoing) {', '.join(harmed) or 'none'}; under the old rule "
                  f"{', '.join(harmed_of(rec)) or 'none'}. Not counted (harm reported only): "
                  + ", ".join(f"{p} ({r})" for p, r in sorted(graded_not_counted().items())) + "."]
    zrec = {a: judge(base, z, car, S, mode=spec.harm_mode, ref=ref) for a, z in zero.items()}
    orec = {a: judge(base, o, car, S, mode=spec.harm_mode, ref=ref) for a, o in other.items()}
    harmed_old = []
    if spec.pre_review:
        bo, co = load(spec.base, S, old=True), load(spec.candidate, S, old=True)
        pre = [p for p in spec.pre_review if p in bo[S[0]][1]]
        L += ["", "## No-harm, pre-review list (reported)", "", f"| Pattern | Base passes | {spec.candidate} passes | Harmed |", "|---|---|---|---|"]
        rec_old = judge(bo, co, pre, S, keyed=False, mode=spec.harm_mode, ref=ref)
        L += legacy_rows(rec_old)
        harmed_old = harmed_of(rec_old)
    # counted tests, null first
    rules = {t.rule for t in spec.counted.values()}
    ks = {t.k for t in spec.counted.values()}
    if spec.counted:
        desc = (f"pooled mean in band and in band on >= {min(ks)} of {n}" if rules == {"band"} and len(ks) == 1
                else "pass rule per test")
        L += ["", f"## Counted tests ({desc}; null = {spec.null_label})", ""]
    counted_ok, counted = True, {}

    def score_counted(arm):
        out = {}
        for name, t in spec.counted.items():
            out[name] = counted_rule([arm[s][0][t.key] for s in S], [null[s][0][t.key] for s in S], t.band, t.rule,
                                     t.k, t.direction)
        return out

    counted = score_counted(cand)
    xn = {lab: load(tag, S) for lab, tag in spec.extra_nulls.items()}
    for name, t in spec.counted.items():
        counted_ok &= counted[name]["ok"]
        extra = [(lab, float(np.mean([x[s][0][t.key] for s in S]))) for lab, x in xn.items()]
        L.append(counted_line(name, t, counted[name], spec.candidate, n, extra))
    # PLAYBOOK §4.4: a counted test whose key is graded a fit band, report-only or contested is not counted;
    # its counterfactual (what it would read if counted) is printed every run
    gcf = {}
    for name, key in (reg_rec or {}).get("graded_counterfactual", {}).items():
        t = spec0.counted[name]
        gcf[name] = counted_rule([cand[s][0][t.key] for s in S], [null[s][0][t.key] for s in S], t.band, t.rule, t.k,
                                 t.direction)
        L.append(f"- counterfactual (not counted; {reg_rec['reported_not_counted'][name]['why']}): "
                 + counted_line(name, t, gcf[name], spec.candidate, n, [])[2:])
    # falsifiers (candidate; zero arms for the near-null verdict)
    fal, fal_lines = {}, []
    for f in spec.falsifiers:
        fired, line = falsifier(f, spec, base, cand, arms)
        fal[f.name] = {"fired": bool(fired), "decides": f.decides}
        fal_lines.append(line)
    if fal_lines:
        L += [""] + fal_lines
    fal_decides = any(v["fired"] and v["decides"] for v in fal.values())
    # calibration replication
    rep_ok, rep, cal, sc = True, [], {}, []
    if spec.calibration:
        sc = [json.loads((OUT / f"explore-selfconcept-{spec.sc_tag}-seed{s}.json").read_text()) for s in S] if spec.sc_tag else []
        rep_ok, cal, rep = calibration_rows(spec, cand, S, sc)
        L += ["", f"Calibration replication (pooled {sl}): " + "; ".join(rep)]
    # near-null zero arms
    zero_harmed = {a: harmed_of(r, no_veto_set(spec.graded_scoring)) for a, r in zrec.items()}
    near = {}
    for a, z in zero.items():
        zc = score_counted(z)
        zf = {f.name: falsifier(f, spec, base, z, arms)[0] for f in spec.falsifiers if f.decides and f.kind == "specificity"}
        near[a] = {"harmed": zero_harmed[a], "no_harm_same": bool(zero_harmed[a]) == bool(harmed),
                   "harmed_set_same": set(zero_harmed[a]) == set(harmed),
                   "counted_same": all(zc[k]["ok"] == counted[k]["ok"] for k in zc),
                   "falsifiers_same": all(zf[k] == fal[k]["fired"] for k in zf)}
        near[a]["verdict_same"] = near[a]["no_harm_same"] and near[a]["counted_same"] and near[a]["falsifiers_same"]
        near[a]["calibration_flips"] = calib_flips(cal, calibration_rows(spec, z, S, sc)[1]) if spec.calibration else []
        near[a]["verdict+calibration_same"] = near[a]["verdict_same"] and not near[a]["calibration_flips"]
    key = {"harmed_set": "harmed_set_same", "verdict+calibration": "verdict+calibration_same"}.get(spec.near_null_compare,
                                                                                                "verdict_same")
    near_null_same = all(v[key] for v in near.values())
    if zero:
        L += [f"Zero arms' harmed sets: {zero_harmed} (same verdict as {spec.candidate}: {near_null_same})."]
    # arms whose no-harm outcome must match the candidate's (decides); their calibration flips are named
    match = {}
    for a, t in spec.match_arms.items():
        m_arm = load(t, S)
        m_h = judge_matched(base, m_arm, car, S, spec.harm_mode, ref,  # the candidate's rule (when on)
                            no_veto=no_veto_set(spec.graded_scoring))
        same = bool(m_h) == bool(harmed)
        gated = []
        if spec.match_rule == "shift-gated":
            same, gated = match_shift_gated(base, cand, m_arm, set(harmed), set(m_h), S, spec.match_k)
        match[a] = {"tag": t, "harmed": m_h, "no_harm_same": same, "gated": gated,
                    "calibration_flips": calib_flips(cal, calibration_rows(spec, m_arm, S, sc)[1]) if spec.calibration else []}
    match_same = all(v["no_harm_same"] for v in match.values())
    if match:
        L += [f"Matched arms (no-harm outcome must equal {spec.candidate}'s): " + "; ".join(
            f"{a}: harmed {v['harmed'] or 'none'} ({'same' if v['no_harm_same'] else 'DIFFERS'}"
            f"{'; gated: ' + str(v['gated']) if v.get('gated') else ''}), calibration flips "
            f"{v['calibration_flips'] or 'none'}" for a, v in match.items()) + "."]
    adopt = (spec.calibration_held and rep_ok and counted_ok and not fal_decides and not harmed and near_null_same
             and match_same)
    label = (spec.label_adopted if adopt else spec.label_not_adoptable if not spec.calibration_held else spec.label_not_adopted)
    sensitive = sorted({r for v in match.values() for r in v["calibration_flips"]})
    if adopt and sensitive:
        label += f"; sensitive to {', '.join(match)}: {', '.join(sensitive)}"
    # the GO margin. Reported on every batch; on a spent-seed pass it decides whether the GO passes to registration
    edges = edge_rows(go_rows(spec, cand, S, sc))
    go = go_verdict(adopt, edges)
    L += ["", f"GO margin (every counted row's pooled mean >= {GO_MARGIN_SD:g} between-seed SD inside its band): "
          + ("; ".join(f"{e['label']} {e['mean']:.3f} in {_band_txt(e['band'])}, SD {e['sd']:.3f}"
                       + (f", {e['margin_sd']:+.2f} SD from the edge" if e['margin_sd'] is not None else "")
                       for e in edges) or "no row at the edge") + "."]
    if spec.spent_screen:
        label = go
    # counterfactual: the rules before the 2026-11-02 corrections (nothing not credited, NW-h old rule)
    cf = None
    if spec.counterfactual_rules:
        b_o, c_o = load(spec.base, S, nwh_old=True), load(spec.candidate, S, nwh_old=True)
        car_o = car if ref is not None else carried(b_o, S)
        cf_harmed = harmed_of(judge(b_o, c_o, car_o, S, mode=spec.harm_mode, ref=ref), not_credited=set())
        cf_adopt = spec.calibration_held and rep_ok and counted_ok and not fal_decides and not cf_harmed and near_null_same
        cf = {"carried": car_o, "harmed": cf_harmed, "verdict": spec.label_adopted if cf_adopt else spec.label_not_adopted}
        L += [f"Counterfactual under the rules before the corrections (no pattern not credited; NW-h old rule): harmed "
              f"{', '.join(cf_harmed) or 'none'} → **{'ADOPTED' if cf_adopt else 'NOT ADOPTED'}**."]
    L += ["", f"Harmed (registered / pre-review): {', '.join(harmed) or 'none'} / {', '.join(harmed_old) or 'none'}.",
          f"**Verdict: {label}.**"]
    recs = {spec.candidate: rec, **{spec.zero_arms[a]: r for a, r in zrec.items()}, **{spec.other_arms[a]: r for a, r in orec.items()}}
    report = {}
    for k in spec.report_keys:
        report[k] = {t: float(np.mean([a[s][0][k] for s in S])) for t, a in {spec.base: base, **arms}.items()
                     if all(k in a[s][0] for s in S)}
    if standard:
        L += ["", "## Standard harm table (score.py; same rule as above, every arm)", "",
              f"Seeds {sl}. Shift: the paired mean shift toward the band edge, in base SDs (positive = toward it); for an "
              "edge-sitting statistic, toward the edge it sits at (that shift decides), otherwise toward the nearer edge "
              "of the deciding statistic that moved most (reported only). Patterns judged by an ordering have no banded "
              f"statistic. Harmed: passes <= {COUNT_MAX} of {n}, or an edge-sitting shift > {SHIFT_SD:g} SD.", ""]
        if ref is not None:
            L[-2] = (f"Seeds {sl}. Gated rule: harmed if, on any statistic its pass rule reads (bands, orderings and "
                     f"thresholds), the paired shift toward a finite band edge exceeds {GATE_K:g} SDs (max of the pooled reference "
                     f"base SD and the paired-difference SD) and the arm's pooled mean ends within {GATE_NEAR_SD:g} reference SD of "
                     f"that edge or past it (a statistic with reference SD 0: the arm's pooled mean past the edge); a pattern "
                     f"with no gate statistic ({', '.join(sorted(COUNT_FALLBACK))}) is harmed by count (base > {COUNT_MAX} and "
                     f"arm <= {COUNT_MAX} of {n}). "
                     "Carried and edge-sitting (base) from the pooled reference. Shift: the largest shift toward any edge.")
        L += harm_table(recs, S)
        L += ["", "Near-null zero arms (PROCESS §10): " + ("; ".join(
            f"{a}: no-harm {'same' if v['no_harm_same'] else 'differs'}, harmed set {'same' if v['harmed_set_same'] else 'differs'}, "
            f"counted {'same' if v['counted_same'] else 'differ'}, deciding falsifiers {'same' if v['falsifiers_same'] else 'differ'}"
            for a, v in near.items()) or "none") + f"; compared by {spec.near_null_compare}."]
        if report:
            tags = [t for t in (spec.base, *arms) if any(t in v for v in report.values())]
            L += ["", "Report-only (pooled means; not counted):", "", "| Statistic | " + " | ".join(tags) + " |",
                  "|---|" + "---|" * len(tags)]
            L += [f"| {k} | " + " | ".join(f"{v[t]:+.3f}" if t in v else "—" for t in tags) + " |" for k, v in report.items()]
    summary = {"version": spec.version, "seeds": S, "base": spec.base, "candidate": spec.candidate, "null": spec.null,
               "carried": car, "harmed": harmed, "harmed_pre_review": harmed_old,
               "harm": {a: {p: {k: v for k, v in r.items()} for p, r in rec_.items()} for a, rec_ in recs.items()},
               "counted": counted, "falsifiers": fal, "calibration": cal, "calibration_replicated": bool(rep_ok),
               "calibration_held": spec.calibration_held, "near_null": near, "near_null_compare": spec.near_null_compare,
               "report_only": report, "verdict": label, "adopted": bool(adopt) and not spec.spent_screen,
               "go": go, "go_to_registration": go == "GO", "go_edge_rows": edges, "spent_screen": spec.spent_screen,
               "matched_arms": match,
               "counterfactual": cf, "not_credited": sorted(NOT_CREDITED)}
    if reg_rec is not None:
        summary["target_registry"] = reg_rec
        summary["graded_counterfactual"] = gcf
    if ref is not None:
        summary["harm_mode"] = spec.harm_mode
        summary["harm_reference"] = {"path": ref["path"], "built_from": ref["built_from"], "k": GATE_K, "near_sd": GATE_NEAR_SD}
    if write:
        (OUT / f"{spec.version}-RESULT.md").write_text("\n".join(L) + "\n")
        (OUT / f"{spec.version}-RESULT.json").write_text(json.dumps(summary, indent=1, default=_js) + "\n")
    return L, summary


def _js(o):
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, tuple):
        return list(o)
    raise TypeError(type(o))


# --- self-test --------------------------------------------------------------------------------------------------

def _harm_cases():
    """(name, base per seed, arm per seed, band, arm passes, expected harmed). Base SD 1 by construction."""
    b = np.array([-1.0, -.5, 0, .5, 1.0]) / np.std([-1.0, -.5, 0, .5, 1.0], ddof=1)
    return [
        ("count: 2 of 5", b + 10, b + 10, (0, 20), 2, True),
        ("count: 3 of 5 is not harm", b + 10, b + 10, (0, 20), 3, False),
        ("edge: 3 SD toward the low edge", b + .5, b - 2.5, (0, 20), 5, True),
        ("edge: 3 SD away from the low edge", b + .5, b + 3.5, (0, 20), 5, False),
        ("edge: 1.5 SD toward is not harm", b + .5, b - 1.0, (0, 20), 5, False),
        ("edge: 3 SD toward the high edge", b + 19.5, b + 22.5, (0, 20), 5, True),
        ("not edge-sitting: 3 SD toward an edge 3 SD away", b + 3, b, (0, 20), 5, False),
    ]


def _harm_cases_s10():
    """section10 mode: an edge-sitting pattern is judged by its shift alone; a non-edge one by count."""
    b = np.array([-1.0, -.5, 0, .5, 1.0]) / np.std([-1.0, -.5, 0, .5, 1.0], ddof=1)
    return [
        ("s10: edge-sitting, 2 of 5, shift 1 SD: not harm", b + .5, b - .5, (0, 20), 2, False),
        ("s10: edge-sitting, 5 of 5, shift 3 SD: harm", b + .5, b - 2.5, (0, 20), 5, True),
        ("s10: not edge-sitting, 2 of 5: harm by count", b + 10, b + 10, (0, 20), 2, True),
    ]


def _stat_cases():
    """stat_flags: (name, base, arm, band, expected (edge-sitting?, far exit, count failure))."""
    b = np.array([-1.0, -.5, 0, .5, 1.0]) / np.std([-1.0, -.5, 0, .5, 1.0], ddof=1)
    return [
        ("far exit: sits at low edge, leaves through the high edge", b * .01 + .005, b * .01 + 1.5, (0, 1), (True, True, False)),
        ("near exit is not far exit", b * .01 + .005, b * .01 - .01, (0, 1), (True, False, False)),
        ("non-edge statistic fails by count", b * .01 + .5, b * .01 + 2, (0, 1), (False, False, True)),
        ("non-edge statistic holds", b * .01 + .5, b * .01 + .6, (0, 1), (False, False, False)),
        ("non-edge statistic in band 3 of 5 is not a failure", b * .01 + .5, np.array([.5, .5, .5, 1.5, 1.5]), (0, 1), (False, False, False)),
        ("non-edge statistic in band 2 of 5 fails", b * .01 + .5, np.array([.5, .5, 1.5, 1.5, 1.5]), (0, 1), (False, False, True)),
    ]


def _run_stat(cases, count_max=COUNT_MAX):
    out = []
    for name, b, c, band, want in cases:
        sh, far, fail = stat_flags(b, c, band, count_max=count_max)
        if (bool(sh), far, fail) != want:
            out.append(name)
    return out


def _null_cases():
    """(name, candidate, null, band, expected pass); rule band, k 4, direction up."""
    inb = np.array([.10, .12, .14, .16, .18])
    return [
        ("null fails, candidate in band 5/5", inb, inb - .5, (0, .3), True),
        ("null passes, shift up 5/5", inb + .05, inb, (0, .3), True),
        ("null passes, shift down 5/5", inb - .05, inb, (0, .3), False),
        ("null passes, shift up 3/5", inb + np.array([.01, .01, .01, -.01, -.01]), inb, (0, .3), False),
        ("candidate in band 3/5", np.array([.1, .2, .25, .5, .6]), inb - .5, (0, .3), False),
        ("candidate 4/5 in band, pooled mean out", np.array([.28, .29, .29, .3, 2.0]), inb - .5, (0, .3), False),
    ]


def _run_harm(cases, edge_sd=EDGE_SD, toward=1, count_max=COUNT_MAX, shift_sd=SHIFT_SD, mode="either"):
    return [name for name, b, c, band, nc, want in cases
            if harm_rule(nc, edge_shifts(b, c, band, edge_sd, toward), count_max, shift_sd, mode)[0] != want]


def _run_null(cases, **kw):
    return [name for name, c, n, band, want in cases if counted_rule(c, n, band, **kw)["ok"] != want]


def _carried_case(carried_min=CARRIED_MIN):
    """A pattern the base fails (2 of 5) and the arm fails is never carried, so never harmed."""
    base = {s: ({}, {"X": s < 2, "Y": True}) for s in range(5)}
    return [] if carried(base, list(range(5)), carried_min, lambda p: True) == ["Y"] else ["failing pattern carried"]


def _run_flip(f=None):
    """Zero / matched arm calibration comparison: a row that flips is found, a row that does not is not."""
    f = f or calib_flips
    c = {"a": {"ok": True, "source": "patterns"}, "b": {"ok": False, "source": "patterns"}, "s": {"ok": True, "source": "selfconcept"}}
    z = {"a": {"ok": False}, "b": {"ok": False}, "s": {"ok": False}}
    return [] if f(c, z) == ["a"] else ["calibration flip case"]


def _go_cases(margin_sd=GO_MARGIN_SD, verdict=None):
    """: a row 3 SD inside passes; a row .5 SD inside its edge (TE1-like, .045 against .05) is at the edge; a failed
    pass is NO-GO; an infinite edge is never an edge."""
    verdict = verdict or go_verdict
    sd1 = np.array([-1.0, -.5, 0, .5, 1.0]) / np.std([-1.0, -.5, 0, .5, 1.0], ddof=1)
    rows = [("inside", sd1 * .01 + .5, (.47, .53)), ("edge", sd1 * .01 + .045, (-np.inf, .05)),
            ("open", sd1 * .01 + 5, (0, np.inf))]
    e = edge_rows(rows, margin_sd)
    bad = []
    if [x["label"] for x in e] != ["edge"]:
        bad.append("GO margin: rows at the edge")
    if verdict(True, e) == "GO" or not verdict(True, e).startswith("GO (advisory"):
        bad.append("GO margin: an edge row still passes to registration")
    if verdict(True, []) != "GO" or verdict(False, []) != "NO-GO":
        bad.append("GO margin: verdict strings")
    return bad


def _seq_cases(**kw):
    """PROCESS 34 (3) as tuned by (historical SDs; 3 seeds, or 2 when more than 5 historical SDs out). Rows
    tightly clustered on their own seeds but 1 historical SD out do not stop; 10 historical SDs out on 2 seeds stops;
    4 on 2 seeds does not, 4 on 3 does; a row with no historical SD never stops on 2 seeds; 1 SD out on 3 of 5 is
    undecided; one seed never stops; a counted band test with more seeds out than the plan can spare stops; rows well
    inside on 3 of 5 are decided; a row at the edge on every planned seed is decided at the edge and stops."""
    bad = []
    st = lambda rows, n=5: seq_state(rows, n, **kw)["verdict"]
    if st([("tight", [.18, .1801, .1802], (.2, .3), None, (.02, 20))]) != "CONTINUE":  # 1 hist SD, 199 own SDs
        bad.append("sequential: the SD of the seeds so far used, not the historical SD")
    if st([("fast", [.10, .101], (.2, .3), None, (.01, 20))]) != "NO-GO-EARLY":  # 10 hist SDs on 2 seeds
        bad.append("sequential: a row 10 historical SDs out on 2 seeds does not stop")
    if st([("mid2", [.16, .161], (.2, .3), None, (.01, 20))]) != "CONTINUE":  # 4 hist SDs on 2 seeds
        bad.append("sequential: a row 4 SDs out stops on 2 seeds")
    if st([("mid3", [.16, .161, .159], (.2, .3), None, (.01, 20))]) != "NO-GO-EARLY":  # 4 hist SDs on 3 seeds
        bad.append("sequential: a row 4 SDs out on 3 seeds does not stop")
    if st([("nohist", [.10, .102], (.2, .3), None, (None, 1))]) != "CONTINUE":
        bad.append("sequential: a row with no historical SD stops on 2 seeds")
    if st([("near", [.19, .17, .18], (.2, np.inf), None, (.02, 20))]) != "CONTINUE":  # 1 hist SD on 3, undecided
        bad.append("sequential: a row 1 SD outside on 3 of 5 seeds stops")
    if st([("one", [.0], (.2, .3), None, (.01, 20))]) != "CONTINUE":
        bad.append("sequential: one seed stops")
    if st([("counted", [.19, .199], (.2, .3), 4, (.05, 20))]) != "NO-GO-EARLY":  # 2 out of band on 2: 4 of 5 impossible
        bad.append("sequential: a counted test that can no longer pass does not stop")
    if st([("inside", [.25, .251, .249], (.2, .3), None, (.005, 20))]) != "ROWS-DECIDED":
        bad.append("sequential: rows well inside are not decided")
    if st([("edge", [.2, .202, .2, .202, .2005], (.2, .3), None, (.002, 20))]) != "NO-GO-EARLY":  # .45 SD inside
        bad.append("sequential: a row decided at the edge does not stop")
    return bad


def _base_fail_cases(fixes_fn=None, verdict_fn=None):
    """BASE-FAIL (precheck.py): a reachable row failing in base runs with no declared fix needs a run reason; a
    declared fix (by row or key) clears it; a reason lets it run; an unreachable failing row is a SKIP, not a BASE-FAIL."""
    import precheck as PC
    fixes_fn = fixes_fn or PC.base_fail_rows
    verdict_fn = verdict_fn or PC.verdict_of
    rows = [{"row": "A", "key": "a_key", "unreachable": False, "state": "out"},
            {"row": "B", "key": "b_key", "unreachable": False, "state": "ok"},
            {"row": "U", "key": "u_key", "unreachable": True, "state": "out"}]
    bad = []
    if fixes_fn(rows, []) != ["A"]:
        bad.append("base-fail: a reachable row failing in base is not flagged (or an unreachable one is)")
    if fixes_fn(rows, ["a_key"]) or fixes_fn(rows, ["A"]):
        bad.append("base-fail: a declared fix does not clear its row")
    if verdict_fn([], ["A"], None) != "BASE-FAIL" or verdict_fn([], ["A"], "confirmation") != "PASS":
        bad.append("base-fail: verdict ignores the run reason rule")
    if verdict_fn(["U"], [], None) != "SKIP":
        bad.append("base-fail: an unreachable failing row is not a SKIP")
    return bad


def _without(d, key, f):
    """f() with d[key] removed (restored after)."""
    saved = d.pop(key)
    try:
        return f()
    finally:
        d[key] = saved


def _with(d, key, val, f, cur_extra=None):
    """f() with d[key] = val, and extra current bands (restored after)."""
    had, saved = key in d, d.get(key)
    cur = T.current()
    d[key] = val
    cur.update(cur_extra or {})
    try:
        return f()
    finally:
        for k in cur_extra or {}:
            cur.pop(k, None)
        if had:
            d[key] = saved
        else:
            d.pop(key)


def _graded_cases(fn=None):
    """: with the flag off the old veto set is unchanged; on, a pattern graded not a test (fit band, report-only)
    stops vetoing while an acceptance pattern still vetoes."""
    fn = fn or no_veto_set
    rec = {"X": {"carried": True, "harmed": True}, "Y": {"carried": True, "harmed": True}}
    graded = {"X": "fit-band"}
    out = []
    if harmed_of(rec, fn(False, {}, graded)) != ["X", "Y"]:
        out.append("graded off: old veto set changed")
    if harmed_of(rec, fn(True, {}, graded)) != ["Y"]:
        out.append("graded on: a fit-band pattern still vetoes, or an acceptance one does not")
    return out


def selftest():
    hc, nc = _harm_cases(), _null_cases()
    h10, sc = _harm_cases_s10(), _stat_cases()
    real = (_run_harm(hc) + _run_harm(h10, mode="section10") + _run_null(nc) + _carried_case() + _run_stat(sc) + _run_flip()
            + _match_cases() + _orderings_match_rules() + _gated_cases() + _gate_covers_rules() + _reference_cases()
            + _matched_cases() + _go_cases() + _graded_cases() + _seq_cases() + _base_fail_cases())
    if harm_rule(5, [(0, 0.5)], mode="section10", far_exit=True)[0] is not True:
        real.append("section10 ignores a far-edge exit")
    if harm_rule(5, [(0, 0.5)], mode="section10", other_fail=True)[0] is not True:
        real.append("section10 ignores a failing non-edge statistic")
    if harmed_of({"X": {"carried": True, "harmed": True}}, {"X": "r"}) or not harmed_of({"X": {"carried": True, "harmed": True}}, {}):
        real.append("not-credited rule wrong")
    mutants = {
        "sequential: stop at any distance outside (0 SD)": lambda: _seq_cases(stop_sd=0.0),
        "sequential: never stop on distance (inf SD)": lambda: _seq_cases(stop_sd=np.inf),
        "base-fail: declared fixes ignored": lambda: _base_fail_cases(
            fixes_fn=lambda rows, fx: __import__("precheck").base_fail_rows(rows, [])),
        "base-fail: run reason ignored (never runs)": lambda: _base_fail_cases(
            verdict_fn=lambda f, b, r: __import__("precheck").verdict_of(f, b, r, honour_reason=False)),
        "base-fail: no BASE-FAIL at all": lambda: _base_fail_cases(
            verdict_fn=lambda f, b, r: "SKIP" if f else "PASS"),
        "base-fail: unreachable rows flagged too": lambda: _base_fail_cases(
            fixes_fn=lambda rows, fx: __import__("precheck").base_fail_rows(rows, fx, include_unreachable=True)),
        "sequential: SD stop on 2 seeds (minimum 3 ignored)": lambda: _seq_cases(min_seeds=2),
        "sequential: no 2-seed exception (5 SD ignored)": lambda: _seq_cases(fast_sd=np.inf),
        "sequential: SD of the seeds so far (historical SD ignored)": lambda: _seq_cases(use_hist=False),
        "sequential: counted rule ignored": lambda: _seq_cases(use_count=False),
        "sequential: no margin (an edge row decided inside)": lambda: _seq_cases(margin_sd=0.0),
        "GO margin 0 (any in-band row passes to registration)": lambda: _go_cases(margin_sd=0.0),
        "GO margin ignored in the verdict": lambda: _go_cases(verdict=lambda p, e: "GO" if p else "NO-GO"),
        "GO margin 3 SD (an interior row at the edge)": lambda: _go_cases(margin_sd=3.5),
        "zero-arm calibration flip ignored": lambda: _run_flip(lambda c, a: []),
        "calibration flip on a same row": lambda: _run_flip(lambda c, a: sorted(c)),
        "flag ignored (graded scoring always on)": lambda: _graded_cases(lambda g, nc=None, gr=None: no_veto_set(True, nc, gr)),
        "never applied": lambda: _graded_cases(lambda g, nc=None, gr=None: no_veto_set(False, nc, gr)),
        "not credited still vetoes": lambda: (["not credited vetoes"] if harmed_of({"X": {"carried": True, "harmed": True}}, {}) else []),
        "harm: count rule <= 3": lambda: _run_harm(hc, count_max=3),
        "harm: count rule <= 1": lambda: _run_harm(hc, count_max=1),
        "harm: edge rule dropped": lambda: _run_harm(hc, shift_sd=np.inf),
        "harm: edge shift sign flipped": lambda: _run_harm(hc, toward=-1),
        "harm: any shift toward an edge": lambda: _run_harm(hc, shift_sd=0),
        "harm: every statistic edge-sitting": lambda: _run_harm(hc, edge_sd=np.inf),
        "harm: no statistic edge-sitting": lambda: _run_harm(hc, edge_sd=0),
        "section10 judged by count too": lambda: _run_harm(h10, mode="either"),
        "stat flags: count rule <= 4": lambda: _run_stat(sc, count_max=4),
        "section10 edge rule dropped": lambda: _run_harm(h10, mode="section10", shift_sd=np.inf),
        "carried: failing patterns veto": lambda: _carried_case(carried_min=0),
        "null rule dropped": lambda: _run_null(nc, use_null=False),
        "null rule ignores direction": lambda: _run_null(nc, directional=False),
        "null rule k = 3": lambda: _run_null(nc, k=3),
        "pooled mean dropped": lambda: _run_null(nc, pooled=False),
        "direction reversed": lambda: _run_null(nc, direction=-1),
        "match gate: k = 0 (every shift counts)": lambda: _match_cases(k=0.0),
        "match gate: k = 10 (nothing counts)": lambda: _match_cases(k=10.0),
        "match gate: orderings ignored": lambda: _match_cases(orderings=False),
        "match gate: an ordering not in its pass rule": lambda: (ORDERINGS.__setitem__("H1", [("H1_top", "H1_bottom")]),
                                                                  _orderings_match_rules(),
                                                                  ORDERINGS.__setitem__("H1", [("H1_top_1101b", "H1_bottom_1101b")]))[1],
        "gated: proximity condition ignored": lambda: _gated_cases(proximity=False),
        "gated: direction sign flipped": lambda: _gated_cases(toward=-1),
        "gated: SD floor (paired-diff SD) dropped": lambda: _gated_cases(floor=False),
        "gated: k = 0 (every shift toward an edge)": lambda: _gated_cases(k=0.0),
        "gated: k = 4": lambda: _gated_cases(k=4.0),
        "gated: proximity 4 SD": lambda: _gated_cases(near_sd=4.0),
        "gated: G2_heavy not gated": lambda: _without(GATE_IN_DOUBT, "G2", lambda: _gated_cases() + _gate_covers_rules()),
        "gated: IL3 ordering dropped": lambda: _without(ORDERINGS, "IL3", _gate_covers_rules),
        "gated: SDs from the batch base (review mutant)": lambda: _gated_cases(judge_fn=_judge_batch_sd),
        "gated: carried from the batch base (review mutant)": lambda: _gated_cases(judge_fn=_judge_batch_carried),
        "gated: reference SD 0 drops the statistic": lambda: _gated_cases(zero_sd=False),
        "gated: count fallback ignores this batch's base": lambda: _gated_cases(fallback_needs_base=False),
        "gated: PS4 thresholds ungated (count fallback)": lambda: _without(THRESHOLDS_GATED, "PS4",
                                                                          lambda: _gated_cases() + _gate_covers_rules()),
        "matched H arms judged by section10 (not the candidate's gated rule)": lambda: _matched_cases(
            lambda b, a, c, s, mode, ref: judge(b, a, c, s, mode="section10")),
        "matched H arms not judged (always unharmed)": lambda: _matched_cases(lambda b, a, c, s, mode, ref: {}),
        "gated: a gateable pattern declared a count fallback": lambda: _with(COUNT_FALLBACK, "B2r", "x", _gate_covers_rules),
        "reference: bands checked only (statistic and live sets ignored)": lambda: _reference_cases(
            lambda ref, live_fn: [] if all(s["band"] == _band_js(b) for p, r in ref["patterns"].items()
                                          for nm, _, b in _gate_stats(p, full=True) if nm in r["stats"]
                                          for s in [r["stats"][nm]]) else ["band"]),
        "gated: a gated statistic its rule does not read": lambda: _with(GATE_IN_DOUBT, "TF", ("TF_ratio_x",), _gate_covers_rules,
                                                                      cur_extra={"TF_ratio_x": (0, 1)}),
    }
    ok = not real
    print(f"real rules: {'OK' if not real else 'FAIL ' + str(real)}")
    for name, f in mutants.items():
        caught = f()
        ok &= bool(caught)
        print(f"mutant {name}: {'caught by ' + caught[0] if caught else 'NOT CAUGHT'}")
    print("selftest", "OK" if ok else "FAILED")
    return ok



def _opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def go_precheck(mod, spec, seeds, a):
    """PROCESS 34 (1): the cheap-evidence pre-check, the first step of every GO pass (precheck.py). The candidate's
    switches come from --candidate-switches or the scorer's CANDIDATE_SWITCHES; with neither, the pass is refused unless
    --force-reason is given. A record from this job's first step (--precheck-record <path>, written by
    precheck.py --json) is reused when its model switches and seeds match; otherwise the check runs (and is logged).
    Returns (proceed, lines)."""
    import precheck as PC
    sw = _opt(a, "--candidate-switches") or getattr(mod, "CANDIDATE_SWITCHES", None)
    force = _opt(a, "--force-reason")
    if not sw:
        if force:
            return True, [f"precheck (PROCESS 34): no candidate switches declared; FORCED: {force}"]
        return False, ["precheck (PROCESS 34): refused: pass --candidate-switches \"<switches>\" (or set CANDIDATE_SWITCHES "
                       "in the scorer), or --force-reason \"<text>\""]
    rec_path = _opt(a, "--precheck-record")
    if rec_path and Path(rec_path).exists():
        rec = json.loads(Path(rec_path).read_text())
        same = (sorted(PC.model_switches(PC.parse_switches(sw))) == rec.get("model_switches")
                and list(seeds) == rec.get("seeds"))
        if same and (rec["verdict"] == "PASS" or rec.get("forced")):
            return True, [f"precheck (PROCESS 34): reused {rec_path} ({rec['verdict']}"
                          + (f", FORCED: {rec['forced']}" if rec.get("forced") else "") + ")"]
    rows = [(lab, k, b, src) for lab, k, b, src in _spec_go_rows(spec)]
    fixes = [x.strip() for x in (_opt(a, "--fixes") or "").split(",") if x.strip()] or list(
        getattr(mod, "CANDIDATE_FIXES", None) or [])
    code, rec = PC.check(sw, rows, list(seeds), force, job=f"score.py --go {spec.version}", no_log="--no-log" in a,
                         fixes=fixes, run_reason=_opt(a, "--run-reason"))
    return code == 0, PC.text(rec).splitlines()


def _spec_go_rows(spec):
    rows = [(r.label, r.path, tuple(r.band), r.source) for r in spec.calibration]
    for name, t in spec.counted.items():
        band = tuple(t.band) if t.rule == "band" else ((0.0, np.inf) if t.direction > 0 else (-np.inf, 0.0))
        rows.append((name, t.key, band, "patterns"))
    return rows


def _have(spec, s):
    if not C.out_path(spec.candidate, s).exists():
        return False
    if spec.sc_tag and any(r.source == "selfconcept" for r in spec.calibration):
        return (OUT / f"explore-selfconcept-{spec.sc_tag}-seed{s}.json").exists()
    return True


def go_replay(spec, seeds, job=None):
    """PROCESS 34 (3), tested on a finished pass: the sequential rule applied to the seeds in order, one more at a time,
    as a job running seed by seed would have read them; with --job, the core-hours each step had used
    (process_metrics.job_runs: run JSON seconds, self-concept runs from the job's log times)."""
    import datetime as _dt
    cost, before = None, None
    if job:
        import process_metrics as PM
        runs = PM.job_runs(job)
        cost = {s: sum(r["seconds"] for r in runs if r["seed"] == s) for s in seeds}
        before = _dt.datetime.fromtimestamp(min(r["start_ts"] for r in runs), _dt.timezone.utc)  # history = before the job
    L, stop = [], None
    for i in range(1, len(seeds) + 1):
        st = seq_state(seq_rows(spec, seeds[:i], before), len(seeds))
        used = sum(cost[s] for s in seeds[:i]) / 3600 if cost else None
        L.append(f"after seed {seeds[i - 1]} ({i}/{len(seeds)}): {st['verdict']}"
                 + (f" ({'; '.join(st['reasons'])})" if st["reasons"] else "")
                 + (f"; {used:.2f} core-h used" if used is not None else ""))
        if stop is None and st["verdict"] == "NO-GO-EARLY":
            stop = (i, used)
    total = sum(cost.values()) / 3600 if cost else None
    if stop:
        L.append(f"sequential stop after {stop[0]} of {len(seeds)} seeds"
                 + (f": {stop[1]:.2f} of {total:.2f} core-h ({total - stop[1]:.2f} saved, "
                    f"{(total - stop[1]) / total:.0%})" if cost else ""))
    else:
        L.append(f"no sequential stop: all {len(seeds)} seeds read" + (f" ({total:.2f} core-h)" if cost else ""))
    return L, stop, total


def go_cli(a):
    """and PROCESS 34: run a registration's scorer as a spent-seed calibration pass. Refuses any seed outside the
    spent set (reading a counted seed would spend it).
      default        the pre-check first (go_precheck; exit 3 SKIP), then the full GO verdict on every seed, with the
                     seed-by-seed replay printed beside it. Exit 0 GO, 2 advisory, 1 NO-GO.
      --sequential   read only the seeds whose candidate outputs exist (in the --seeds order) and apply the sequential
                     rule (seq_state) to the GO rows: exit 3 NO-GO-EARLY (the job stops), 4 continue, 0 when every seed
                     is read and the rule did not stop (the job then scores in full). No pre-check: the job ran it first.
      --precheck-only  the pre-check alone (a job's first step); exit 0 PASS or FORCED, 3 SKIP.
      --replay [--job <name>]  the sequential rule replayed on a finished pass; reads, decides nothing."""
    import dataclasses
    import importlib
    mod = importlib.import_module(a[0].removesuffix(".py"))
    spec = mod.SPEC
    seeds = [int(x) for x in a[a.index("--seeds") + 1].split(",")] if "--seeds" in a else [0, 1, 2, 3, 4]
    unspent = [s for s in seeds if s not in IL1_SPENT_SEEDS]
    if unspent:
        print(f"refused: seeds {unspent} are not spent; a calibration pass reads spent seeds only")
        return 1
    kw = {"seeds": seeds, "spent_screen": True, "version": spec.version + "-go-spent"}
    if "--candidate" in a:
        kw["candidate"] = a[a.index("--candidate") + 1]
    spec = dataclasses.replace(spec, **kw)
    reg = apply_target_registry(spec)[0] if spec.target_registry else spec  # the rows run() scores
    if "--replay" in a:
        L, _, _ = go_replay(reg, seeds, _opt(a, "--job"))
        print("\n".join(L))
        return 0
    if "--precheck-only" in a or "--sequential" not in a:
        ok, lines = go_precheck(mod, reg, seeds, a)
        print("\n".join(lines))
        if not ok:
            print("**Verdict: " + ("REFUSED (precheck, PROCESS 34): no candidate switches declared.**" if "refused" in lines[0]
                                   else "BASE-FAIL (precheck): give --run-reason or declare the fix.**"
                                   if any(x.startswith("BASE-FAIL") and "Refused" in x for x in lines)
                                   else "SKIP (precheck, PROCESS 34): the miss goes to triage.**"))
            return 3
        if "--precheck-only" in a:
            return 0
    if "--sequential" in a:
        done = [s for s in seeds if _have(reg, s)]
        st = seq_state(seq_rows(reg, done), len(seeds)) if done else {"verdict": "CONTINUE", "reasons": []}
        print(f"sequential (PROCESS 34 (3)) on seeds {_seed_label(done) if done else 'none'} "
              f"({len(done)} of {len(seeds)}): {st['verdict']}" + (f": {'; '.join(st['reasons'])}" if st["reasons"] else ""))
        return 3 if st["verdict"] == "NO-GO-EARLY" else 4 if len(done) < len(seeds) else 0
    L, s = run(spec, standard=False, write=False)
    print("\n".join(x for x in L if x.startswith("GO margin") or x.startswith("**Verdict")))
    print("seed-by-seed replay (PROCESS 34 (3)): " + go_replay(reg, seeds)[0][-1])
    return 0 if s["go"] == "GO" else 2 if s["go"].startswith("GO") else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--build-harm-reference" in sys.argv:
        r = build_harm_reference()
        print(f"wrote {OUT / HARM_REFERENCE}: {len(r['seeds'])} seeds from {', '.join(r['built_from'])}; carried "
              f"{', '.join(r['carried'])}; count fallback {', '.join(r['ungateable_carried']) or 'none'}")
        sys.exit(0)
    if "--go" in sys.argv:
        sys.exit(go_cli(sys.argv[sys.argv.index("--go") + 1:]))
    print(__doc__)
