"""
IL3's credit rule (David, 6 Nov 2026), as a registration-level scorer.

A registration credits IL3 when the 5-seed mean of the fixed statistic IL3q_D = IL3q_high - IL3q_low (the
within-position similarity split; patterns.HARNESS_IL3Q=1) is above +.04. The rule replaces the sign rule
"IL3_high > IL3_low" for credit; the per-run sign check in patterns.py and score.py is unchanged (score.py is pinned
for the bundle pre-flight, and a 5-seed mean is not a per-run verdict). The +.04 is the .05 false-pass threshold of the
5-seed mean in the inert-similarity null worlds of traces/il3_harness_fix.md (step 4), conditional on those worlds.

Credit only from a registered counted run (review condition 2): only --sealed, with its fixed gate,
tag and reserved seeds, prints CREDITED / NOT CREDITED; every other call prints a counterfactual ("would credit, not
a registered counted run"), whatever the seed numbers. Never reads anything under out/sealed/ (PROCESS 38: the sealed
reader is the registration's own scorer, after its approval record exists).

    python3 il3_credit.py <tag> <s1,s2,s3,s4,s5> [--dir out]      # prints the verdict line; exit 0 always
    python3 il3_credit.py --rig                                     # the staged rig check (README, IL3 section)
    python3 il3_credit.py --sealed il3-counted            # counted run, step 1: the opened marker (hashes only)
    python3 il3_credit.py --sealed il3-counted --score    # step 2, after the marker is committed: scores ONCE

--sealed opens out/sealed/il3-counted/ only when the review file carries one verdict line reading "Verdict: APPROVED"
(or "Verdict: APPROVED WITH CONDITIONS ..." with the registration holding the standalone conditions-met line), and only
once: step 1 writes out/il3-counted-OPENED.json (SHA-256 of each sealed file, nothing parsed), which is committed
before step 2 parses anything; step 2 writes out/il3-counted-RESULT.json ("reading" first, then the verdict) and
refuses while either file exists out of order.
"""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
THRESHOLD = 0.04          # 
N_SEEDS = 5               # "the 5-seed mean"
KEYS = ("IL3q_high", "IL3q_low", "IL3q_D")


def load(path: Path) -> dict:
    if "sealed" in path.parts:
        raise SystemExit(f"{path}: under a sealed directory; il3_credit.py never opens one (PROCESS 38)")
    return json.loads(path.read_text())["stats"]


def d_of(st: dict) -> float:
    if not all(k in st for k in KEYS):
        raise SystemExit("run has no IL3q_* keys: it ran without patterns.HARNESS_IL3Q=1")
    return float(st["IL3q_D"])


def verdict(ds: list, seeds: list, registered: str | None = None) -> tuple[str, dict]:
    """ds: IL3q_D per seed, in seed order. Only score_sealed() passes `registered` (the arm and route it names); every
    other caller gets a counterfactual line, whatever the seed numbers (review condition 2). Decided on the unrounded
    mean; printed to 4 decimals (condition 9)."""
    if len(ds) != N_SEEDS:
        return f"IL3 NOT SCORED: needs {N_SEEDS} seeds, got {len(ds)}", {}
    bad = [s for s, d in zip(seeds, ds) if not math.isfinite(d)]
    if bad:
        return (f"IL3 NOT SCORED: IL3q_D undefined on seed(s) {','.join(map(str, bad))} (a tie in similarity at a "
                f"position, an empty group or zero variance)"), {}
    m = sum(ds) / len(ds)
    nums = {"seeds": seeds, "IL3q_D": ds, "mean": m, "threshold": THRESHOLD}
    clears = m > THRESHOLD
    cmp = f"5-seed mean IL3q_D {m:+.4f} {'>' if clears else '<='} +{THRESHOLD:.2f} (decided on the unrounded mean)"
    if registered is None:
        return (f"IL3 {'WOULD CREDIT' if clears else 'WOULD NOT CREDIT'} (not a registered counted run, no credit): "
                f"{cmp} on seeds {','.join(map(str, seeds))}"), nums
    return (f"IL3 {'CREDITED' if clears else 'NOT CREDITED'} ({registered}): {cmp} on seeds "
            f"{','.join(map(str, seeds))}"), nums


def score(tag: str, seeds: list, d: Path) -> tuple[str, dict]:
    ds = [d_of(load(d / f"patterns-v7k-ee-{tag}-seed{s}.json")) for s in seeds]
    return verdict(ds, seeds)


SEALED_GATE = "il3-counted"
SEALED_SEEDS = [87, 88, 89, 90, 91]   # reserved in a working note not in this repository, 6 Nov 2026
SEALED_TAG = "il3c-base"
REVIEW = HERE / "reviews" / "2026-11-06-il3-counted-REVIEW.md"
REGISTRATION = HERE / "reviews" / "2026-11-06-il3-counted-registration.md"
RESULT = HERE / "out" / "il3-counted-RESULT.json"


OPENED = HERE / "out" / "il3-counted-OPENED.json"
REGISTERED = "base model il3c-base, route B truncated run"


def approved() -> tuple[bool, str]:
    if not REVIEW.exists():
        return False, f"no review file {REVIEW.name}"
    v = [l.strip() for l in REVIEW.read_text().splitlines() if l.strip().startswith("Verdict:")]
    if len(v) != 1:
        return False, f"review has {len(v)} verdict lines, needs exactly one"
    if v[0] == "Verdict: APPROVED":
        return True, "review APPROVED"
    if v[0].startswith("Verdict: APPROVED WITH CONDITIONS"):
        # condition 1: a whole line, nothing else on it (not a substring, not in a code span)
        if any(l == "All review conditions met: yes" for l in REGISTRATION.read_text().splitlines()):
            return True, "review APPROVED WITH CONDITIONS; the registration's conditions section records every one met"
        return False, "APPROVED WITH CONDITIONS, but the registration has no standalone conditions-met line"
    return False, f"review verdict is not APPROVED: {v[0]!r}"


def committed(path: Path) -> bool:
    """The file is tracked and identical to HEAD (condition 4: the opening is on record before anything is parsed)."""
    rel = str(path.relative_to(HERE))
    t = subprocess.run(["git", "ls-files", "--error-unmatch", rel], cwd=HERE, capture_output=True)
    d = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", rel], cwd=HERE)
    return t.returncode == 0 and d.returncode == 0


def sealed_paths(gate: str) -> list:
    """The pool wrote these under out/sealed/il3-counted/ on the pool branch (outputs-only commits). They are taken
    out of git byte for byte into out/il3-counted/ (git show <commit>:<path>, never parsed), so this session never
    opens an out/sealed/ directory; the opened marker records each file's SHA-256 and pool commit."""
    d = HERE / "out" / "il3-counted"
    return [d / f"patterns-v7k-ee-{SEALED_TAG}-seed{s}.json" for s in SEALED_SEEDS]


def open_sealed(gate: str) -> None:
    """Step 1: write the opened marker (approval reason, time, SHA-256 of each sealed file's bytes; nothing parsed).
    Commit it, then run step 2. Refuses if a marker exists (never opened twice)."""
    if gate != SEALED_GATE:
        raise SystemExit(f"unknown gate {gate}")
    ok, why = approved()
    if not ok:
        raise SystemExit(f"sealed directory stays closed: {why}")
    if OPENED.exists() or RESULT.exists():
        raise SystemExit(f"{OPENED.name} or {RESULT.name} exists: the counted run is opened once")
    hashes = {p.name: (hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None) for p in sealed_paths(gate)}
    OPENED.write_text(json.dumps({"gate": gate, "approval": why, "opened_at": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                      time.gmtime()), "sha256": hashes}, indent=1) + "\n")
    print(f"wrote {OPENED.relative_to(HERE)}: commit it, then run --sealed {gate} --score")


def score_sealed(gate: str) -> None:
    """Step 2: only with a committed opened marker whose hashes still match, and no RESULT. RESULT is written as
    'reading' before any file is parsed, so a crash part-way leaves a record and refuses a second reading."""
    if gate != SEALED_GATE:
        raise SystemExit(f"unknown gate {gate}")
    ok, why = approved()
    if not ok:
        raise SystemExit(f"sealed directory stays closed: {why}")
    if not OPENED.exists() or not committed(OPENED):
        raise SystemExit(f"{OPENED.name} is missing or not committed: run --sealed {gate} (step 1) and commit it")
    if RESULT.exists():
        raise SystemExit(f"{RESULT.name} exists: the counted run is scored once")
    hashes = json.loads(OPENED.read_text())["sha256"]
    paths = sealed_paths(gate)
    now = {p.name: (hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None) for p in paths}
    if now != hashes:
        raise SystemExit("sealed files differ from the hashes in the opened marker: not scored")
    RESULT.write_text(json.dumps({"gate": gate, "status": "reading"}) + "\n")
    missing = [p.name for p in paths if not p.exists()]
    extra = {}
    if missing:
        line, nums = f"IL3 NOT SCORED: missing {', '.join(missing)}", {}
    else:
        try:
            recs = [json.loads(p.read_text())["stats"] for p in paths]
            ds = [float(r.get("IL3q_D", float("nan"))) for r in recs]
            line, nums = verdict(ds, SEALED_SEEDS, registered=REGISTERED)
            # printed beside the verdict, deciding nothing (condition 5: absent keys print as absent)
            hi = [r.get("IL3_high") for r in recs]
            lo = [r.get("IL3_low") for r in recs]
            extra["old_sign_rule_high_gt_low"] = [("absent" if h is None or l is None else h > l) for h, l in zip(hi, lo)]
            extra["old_median_split_D"] = [("absent" if h is None or l is None else h - l) for h, l in zip(hi, lo)]
        except Exception as e:  # recorded, never a silent second reading
            line, nums = f"IL3 NOT SCORED: a sealed record could not be read ({type(e).__name__})", {}
    RESULT.write_text(json.dumps({"gate": gate, "status": "scored", "approval": why, "verdict": line, **nums,
                                  **extra}, indent=1) + "\n")
    print(line)
    if nums:
        print(json.dumps({**nums, **extra}))
    print(f"wrote {RESULT.relative_to(HERE)}: commit it now")


def main(argv):
    if argv[:1] == ["--sealed"]:
        (score_sealed if "--score" in argv else open_sealed)(argv[1])
        return
    if argv[:1] == ["--rig"]:
        sys.path.insert(0, str(HERE / "traces"))
        import il3_rig3
        il3_rig3.report()
        return
    if len(argv) < 2:
        raise SystemExit(__doc__)
    d = Path(argv[argv.index("--dir") + 1]) if "--dir" in argv else HERE / "out"
    line, nums = score(argv[0], [int(x) for x in argv[1].split(",")], d)
    print(line)
    if nums:
        print(json.dumps(nums))


if __name__ == "__main__":
    main(sys.argv[1:])
