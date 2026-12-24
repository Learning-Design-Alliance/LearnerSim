#!/usr/bin/env python3
"""How fast the open issues are being closed, per kind, and when each kind would clear at the current rates.

The backlog model, per kind k (an issue label such as `kind:target-age`):

    dB_k/dt = lambda_k - mu_k * C          B_k open issues; lambda_k opened per week; mu_k closed per capacity-week
    C = S + eta * N                         S agent sessions; N outside contributors; eta one contributor's output in
                                            session-equivalents
    review cap: N * eta * m / p * r <= R    m closures per session-week over the backlog's mix; a contributor pull
                                            request closes p issues and takes r maintainer hours; R maintainer hours a
                                            week. Past the cap, contributors add only what can be reviewed.
    T_k = B_k / (mu_k * C - lambda_k)       weeks to clear kind k if it had all the capacity (never, if mu_k*C <= lambda_k)
    T   = W / (C - sum_k lambda_k / mu_k)   weeks to clear everything with the capacity shared, W = sum_k B_k / mu_k
                                            session-weeks of work

Coefficients live in contributing/backlog-coefficients.json. Before the issues are opened on GitHub, mu_k and
lambda_k are the maintainers' estimates and are labelled so. After that, `--github` measures them per label from the
repository's issues (opened and closed per week over the last --weeks weeks; closed per week divided by the capacity
recorded for those weeks gives mu), with Little's law (open = closed per week x median weeks to close) beside as a
consistency check.

When everything clears is not the number that matters most. Many generated issues have no answer in principle (a target
with no on-age source, a judgement constant nothing measures) and close as disclosed, and the list regrows as rivals and
targets are added. So the report also gives the load-bearing subset (label `load-bearing`) per kind, and the measured
mode shows whether each kind's open count is falling.

    python3 tools/backlog_metrics.py                      # every row of the work tables, contributing/open-issues.json
    python3 tools/backlog_metrics.py --sessions 2 --contributors 10
    python3 tools/backlog_metrics.py --github --weeks 4   # measure lambda and mu from GitHub (needs gh)

Reads only. Standard library (and the gh command for --github).
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ISSUES = ROOT / "contributing" / "open-issues.json"
COEF = ROOT / "contributing" / "backlog-coefficients.json"
REPO = "Learning-Design-Alliance/LearnerSim"
_KNOWN = set(json.loads(COEF.read_text(encoding="utf-8"))["kinds"]) if COEF.exists() else set()


def kind_of(labels) -> str:
    """The issue's kind: a label the coefficients name first (so an issue labelled kind:target and kind:target-age
    counts as target-age, its own kind), else the first kind label, else none."""
    ks = [x for x in labels if x.startswith("kind:")]
    known = [x for x in ks if x in _KNOWN]
    return known[0] if known else (ks[0] if ks else "kind:none")


def open_counts() -> tuple[Counter, Counter]:
    d = json.loads(ISSUES.read_text(encoding="utf-8"))
    allk, lb = Counter(), Counter()
    for i in d["issues"]:
        k = f"kind:{i['kind']}" if i.get("kind") else kind_of(i.get("labels") or [])
        allk[k] += 1
        if "load-bearing" in (i.get("labels") or []):
            lb[k] += 1
    return allk, lb


def github(weeks: int) -> dict:
    since = datetime.now(timezone.utc) - timedelta(weeks=weeks)
    out = subprocess.run(["gh", "api", "--paginate", f"repos/{REPO}/issues?state=all&per_page=100",
                          "--jq", ".[] | select(.pull_request == null) | [.created_at, .closed_at, "
                                  "([.labels[].name] | join(\",\"))] | @tsv"],
                         capture_output=True, text=True, check=True).stdout
    opened, closed, ages, open_now = Counter(), Counter(), defaultdict(list), Counter()
    for line in out.splitlines():
        c, z, labels = (line.split("\t") + ["", ""])[:3]
        k = kind_of(labels.split(",") if labels else [])
        tc = datetime.fromisoformat(c.replace("Z", "+00:00"))
        if tc >= since:
            opened[k] += 1
        if z:
            tz = datetime.fromisoformat(z.replace("Z", "+00:00"))
            if tz >= since:
                closed[k] += 1
                ages[k].append((tz - tc).days / 7)
        else:
            open_now[k] += 1
    return {"opened": opened, "closed": closed, "ages": ages, "open": open_now}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sessions", type=float)
    ap.add_argument("--contributors", type=float)
    ap.add_argument("--github", action="store_true")
    ap.add_argument("--weeks", type=int, default=4)
    a = ap.parse_args()
    cf = json.loads(COEF.read_text(encoding="utf-8"))
    cap = cf["capacity"]
    S = a.sessions if a.sessions is not None else cap["sessions"]
    N = a.contributors if a.contributors is not None else cap["contributors"]
    eta, r, R, p = cap["eta"], cap["review_hours_per_pr"], cap["review_hours_per_week"], cap.get("issues_per_pr", 1)
    C = S + eta * N
    mu = {k: v["mu"] for k, v in cf["kinds"].items()}
    lam = {k: v["lambda"] for k, v in cf["kinds"].items()}
    src = "estimated (" + cf["basis"] + ")"
    # coefficients file names a kind `kind:rival` in older copies; the issue list calls it rival-unscored
    if "kind:rival" in mu and "kind:rival-unscored" not in mu:
        mu["kind:rival-unscored"], lam["kind:rival-unscored"] = mu.pop("kind:rival"), lam.pop("kind:rival")
    B, LB = open_counts()
    G = None
    if a.github:
        G = github(a.weeks)
        if sum(G["open"].values()):
            B = G["open"]
        hist_C = cap.get("measured_capacity") or C
        for k in set(G["opened"]) | set(G["closed"]):
            lam[k] = G["opened"][k] / a.weeks
            mu[k] = G["closed"][k] / a.weeks / hist_C
        src = (f"measured on GitHub over the last {a.weeks} weeks (kinds with no issues on GitHub keep their estimates "
               "only in the per-kind table)")
    print(f"backlog_metrics: coefficients {src}")
    print(f"  capacity C = S + eta*N = {S:g} + {eta:g}*{N:g} = {C:.2f} session-equivalents")
    work = {k: B[k] / mu[k] for k in B if mu.get(k)}            # session-weeks of work per kind
    mix = sum(B[k] for k in work) / sum(work.values()) if work else 0
    prs = eta * N * mix / p
    print(f"  contributors' pull requests about {prs:.1f}/week, review about {prs * r:.1f} h/week against R = {R:g}"
          + ("  ** REVIEW-BOUND: more contributors will not speed this up **" if prs * r > R else ""))
    if prs * r > R:
        C = S + eta * N * R / (prs * r)
        print(f"  capacity after the review cap: {C:.2f} session-equivalents (as if {N * R / (prs * r):.1f} contributors)")
    print(f"  {'kind':28} {'open':>5} {'load-bearing':>12} {'opened/wk':>9} {'closed/wk':>9} {'weeks to clear':>14}")
    for k in sorted(B, key=lambda x: -B[x]):
        lk, mk = lam.get(k, 0.0), mu.get(k, 0.0)
        net = mk * C - lk
        t = f"{B[k] / net:.1f}" if net > 0 else "never (net >= 0)"
        print(f"  {k:28} {B[k]:5d} {LB.get(k, 0):12d} {lk:9.1f} {mk * C:9.1f} {t:>14}")
        if G and G["ages"].get(k):
            med = statistics.median(G["ages"][k])
            print(f"  {'':28} median weeks to close {med:.1f}; Little's law open about {mk * C * med:.0f}")
    if G:
        # Measured rates already reflect the capacity as it was shared across kinds, so each kind's own net flow gives
        # its time, and the kinds run in parallel: the backlog clears when the slowest kind does.
        times = {k: B[k] / (G["closed"][k] / a.weeks - G["opened"][k] / a.weeks) for k in B
                 if G["closed"][k] > G["opened"][k]}
        stuck = [k for k in B if k not in times]
        print(f"  all kinds, measured: {sum(B.values())} open; "
              + (f"about {max(times.values()):.0f} weeks until the slowest kind clears" if times and not stuck
                 else f"does not shrink for {', '.join(stuck)}" if stuck else "no closures measured"))
        return 0
    spare = C - sum(lam.get(k, 0) / mu[k] for k in work)
    unknown = [k for k in B if not mu.get(k)]
    print(f"  all kinds, capacity shared: {sum(B.values())} open, {sum(work.values()):.1f} session-weeks of work; "
          + (f"about {sum(work.values()) / spare:.0f} weeks to clear at these rates" if spare > 0
             else "arrivals use all the capacity: the backlog does not shrink")
          + (f"; no rate for {', '.join(unknown)}" if unknown else ""))
    print("  (the per-kind 'weeks to clear' gives each kind all the capacity; the shared figure is the realistic one)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
