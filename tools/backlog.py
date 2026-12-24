#!/usr/bin/env python3
"""Keep the open issues few and useful.

The rule: an issue is open when somebody could act on it now, and acting would change a prediction that matters, a
decision, or a contributor's way in. contributing/backlog.yaml lists every such issue with why it matters, what done
looks like, its size and where to start. Everything else the registries lack is a row in contributing/open-issues.md.

    python3 tools/backlog.py --write            # write contributing/BACKLOG.md from backlog.yaml
    python3 tools/backlog.py --check            # exit 1 if BACKLOG.md is stale, a field is missing, a row's registry
                                                # entry is gone, the caps are passed, or two rows are near-duplicates
    python3 tools/backlog.py --propose          # read GitHub (gh) and print what to close, add or answer; changes nothing
    python3 tools/backlog.py --new "a title"    # exit 1 if an open issue already asks for much the same thing
    python3 tools/backlog.py --sync             # maintainers: write each issue's title, labels and "At a glance" block

--propose only proposes. An issue opened by somebody outside the project is never proposed for closing: it is listed for
a maintainer to answer. --propose, --new and --sync take --issues FILE (the JSON GitHub's API returns) in place of a call.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
REPO = "Learning-Design-Alliance/LearnerSim"
URL = f"https://github.com/{REPO}"
SOURCE = ROOT / "contributing" / "backlog.yaml"
OUT = ROOT / "contributing" / "BACKLOG.md"
TABLE = ROOT / "contributing" / "open-issues.json"
FIELDS = ("title", "why", "done", "size", "start")
SIZES = {"S": "small, hours", "M": "medium, days", "L": "large, weeks or longer"}
PICKS = {"first": "good first issue", "help": "help wanted"}
GROUPS = {"ways-in": "Small pieces of work, many of a kind", "constants": "Constants whose value matters most",
          "mechanisms": "Mechanisms a statement about mastery rests on", "rivals": "Rival explanations to test",
          "experiments": "Experiments and studies", "data": "Data only its holder can share",
          "code": "The simulator's code and checks"}
START, END = "<!-- glance:start -->", "<!-- glance:end -->"
MARK = re.compile(r"<!-- issue-id: (.+?) -->")
STOP = set("a an and the of to in on for with or by is it its that this one any row pick from at as be are not do does how "
           "why what which when build score rival source sized unsized data request mechanism rung next c0 c1 c2 c3 c4 c5 c6".split())
CODE = re.compile(r"\b[A-Z][A-Z0-9]*_[A-Z0-9_]+\b")
ALIKE = 0.6
OURS = {"OWNER", "MEMBER", "COLLABORATOR"}


def load() -> dict:
    return yaml.safe_load(SOURCE.read_text(encoding="utf-8"))


def table_ids() -> set:
    return {i["id"] for i in json.loads(TABLE.read_text(encoding="utf-8"))["issues"]}


def words(title: str) -> set:
    w = re.findall(r"[a-z0-9_]+", title.lower())
    return {x[:-1] if x.endswith("s") and len(x) > 4 else x for x in w if x not in STOP and len(x) > 1}


def alike(a: str, b: str) -> float:
    """The share of the two titles' distinct content words that both use; 1 when both name the same constant."""
    if set(CODE.findall(a)) & set(CODE.findall(b)):
        return 1.0
    x, y = words(a), words(b)
    return len(x & y) / len(x | y) if x and y else 0.0


def near(title: str, others: list) -> list:
    """[(share, number, title)] of the issues whose title asks for much the same thing, closest first."""
    hits = [(alike(title, t), n, t) for n, t in others]
    return sorted((h for h in hits if h[0] >= ALIKE), reverse=True, key=lambda h: h[0])


def problems(d: dict, ids: set) -> list:
    rows, out = d["issues"], []
    if len(rows) > d["cap"]:
        out.append(f"{len(rows)} issues are listed and the cap is {d['cap']}: close or merge some first")
    picks = [r for r in rows if r.get("pick")]
    if len(picks) > d["pick_cap"]:
        out.append(f"{len(picks)} issues are marked for newcomers and the cap is {d['pick_cap']}")
    seen = set()
    for r in rows:
        name = f"#{r['issue']}" if r.get("issue") else r.get("id", "?")
        for f in FIELDS:
            if not str(r.get(f) or "").strip():
                out.append(f"{name}: no `{f}`")
        if r.get("size") not in SIZES:
            out.append(f"{name}: size is not one of {', '.join(SIZES)}")
        if r.get("group") not in GROUPS:
            out.append(f"{name}: unknown group {r.get('group')}")
        if r.get("pick") and r["pick"] not in PICKS:
            out.append(f"{name}: unknown pick {r['pick']}")
        if not r.get("issue") and not r.get("id"):
            out.append(f"{name}: a row with no issue number needs an id")
        if r.get("id") and not r["id"].startswith("group/") and r["id"] not in ids:
            out.append(f"{name}: {r['id']} is no longer missing from the registry; close the issue and drop the row")
        for key in (r.get("issue"), r.get("id")):
            if key and key in seen:
                out.append(f"{name}: {key} is listed twice")
            seen.add(key)
    for k, r in enumerate(rows):
        for share, other, t in near(r.get("title") or "", [(x.get("issue") or x.get("id"), x.get("title") or "") for x in rows[k + 1:]]):
            out.append(f"{r.get('issue') or r.get('id')} and {other} ask for much the same thing: {t}")
    return out


def link(r: dict) -> str:
    return (f"[{r['title']}]({URL}/issues/{r['issue']}) (#{r['issue']})" if r.get("issue")
            else f"{r['title']} (not opened yet)")


def markdown(d: dict) -> str:
    rows = d["issues"]
    cell = lambda s: " ".join(str(s).split()).replace("|", "\\|")
    L = ["# What to work on", "",
         "Every open issue in one page. Each is something a person could start today, and each would change a prediction, "
         "a decision or a contributor's way in. Smaller gaps are in the [work tables](open-issues.md), and any row there "
         "is yours to take too.", "",
         "Sizes: S is hours, M is days, L is weeks or longer. To take one, say so in a comment on the issue. New to the "
         "project? Read [CONTRIBUTING.md](../CONTRIBUTING.md) first.", "",
         "Written by `python3 tools/backlog.py --write` from `contributing/backlog.yaml`; do not edit by hand.", "",
         "## Best places to start", "",
         "| issue | why it matters | done when | size | where to start |", "|---|---|---|:-:|---|"]
    order = {"first": 0, "help": 1}
    size = {s: i for i, s in enumerate(SIZES)}
    for r in sorted((r for r in rows if r.get("pick")), key=lambda r: (order[r["pick"]], size[r["size"]])):
        L.append(f"| {cell(link(r))} | {cell(r['why'])} | {cell(r['done'])} | {r['size']} | {cell(r['start'])} |")
    for g, name in GROUPS.items():
        rest = [r for r in rows if r["group"] == g]
        if not rest:
            continue
        L += ["", f"## {name}", "", "| issue | why it matters | done when | size |", "|---|---|---|:-:|"]
        L += [f"| {cell(link(r))} | {cell(r['why'])} | {cell(r['done'])} | {r['size']} |" for r in rest]
    return "\n".join(L) + "\n"


def glance(r: dict) -> str:
    return "\n".join([START, "### At a glance", "", f"- **Why it matters:** {r['why']}", f"- **Done when:** {r['done']}",
                      f"- **Size:** {SIZES[r['size']]}", f"- **Where to start:** {r['start']}",
                      f"- **All open work:** [What to work on]({URL}/blob/dev/contributing/BACKLOG.md)", "", END])


def with_glance(body: str, r: dict) -> str:
    """The issue's text with its block at the top; the rest of the text is left as it is."""
    rest = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\s*", "", body or "", flags=re.S)
    return glance(r) + "\n\n" + rest.lstrip()


def github(path: str | None, repo: str, state: str = "open") -> list:
    if path:
        got = json.loads(Path(path).read_text(encoding="utf-8"))
    else:
        r = subprocess.run(["gh", "api", "--paginate", "--slurp", f"repos/{repo}/issues?state={state}&per_page=100"],
                           capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"cannot list issues: {r.stderr.strip()}")
        got = [i for page in json.loads(r.stdout) for i in page]
    return [i for i in got if not i.get("pull_request") and (state == "all" or i.get("state", "open") == "open")]


def propose(d: dict, live: list, ids: set) -> list:
    """[(what, number, title, reason)]: what is close, answer, or drop."""
    rows = {r["issue"]: r for r in d["issues"] if r.get("issue")}
    out = []
    for i in live:
        n, r = i["number"], rows.get(i["number"])
        m = MARK.search(i.get("body") or "")
        gone = m and not m[1].endswith("-proposed-study") and m[1].split("/")[0] in {x.split("/")[0] for x in ids} \
            and m[1] not in ids
        if i.get("author_association") not in OURS:
            if not r:
                out.append(("answer", n, i["title"], "opened from outside the project: a maintainer reads it and lists it or replies"))
        elif gone:
            out.append(("close", n, i["title"], f"{m[1]} is no longer missing from the registry"))
        elif not r:
            twin = near(i["title"], [(j["number"], j["title"]) for j in live if j["number"] in rows])
            why = f"much the same as #{twin[0][1]}" if twin else "not in contributing/backlog.yaml: add it there with its four fields, or close it"
            out.append(("close", n, i["title"], why))
    on = {i["number"] for i in live}
    out += [("drop", n, r["title"], "the issue is closed: take its row out of backlog.yaml")
            for n, r in rows.items() if n not in on]
    return out


def patch(repo: str, n: int, change: dict) -> None:
    r = subprocess.run(["gh", "api", "-X", "PATCH", f"repos/{repo}/issues/{n}", "--input", "-"], input=json.dumps(change),
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"#{n}: {r.stderr.strip()}")


def sync(d: dict, live: list, repo: str, dry: bool) -> int:
    """Bring the open issues in line with backlog.yaml. Edits text and labels only; it comments on and closes nothing."""
    rows, n = {r["issue"]: r for r in d["issues"] if r.get("issue")}, 0
    for i in live:
        r = rows.get(i["number"])
        if not r or i.get("author_association") not in OURS:
            continue
        have = [x["name"] for x in i.get("labels") or []]
        want = [x for x in have if x not in PICKS.values()]
        want += [x for x in r.get("labels") or [] if x not in want] + ([PICKS[r["pick"]]] if r.get("pick") else [])
        change = {}
        if with_glance(i.get("body") or "", r) != (i.get("body") or ""):
            change["body"] = with_glance(i.get("body") or "", r)
        if r.get("title") and r["title"] != i["title"]:
            change["title"] = r["title"]
        if set(want) != set(have):
            change["labels"] = want
        if change:
            n += 1
            print(f"#{i['number']}: {', '.join(change)}")
            if not dry:
                patch(repo, i["number"], change)
    print(f"{n} issues {'would change' if dry else 'changed'}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    for f in ("write", "check", "propose", "sync"):
        g.add_argument(f"--{f}", action="store_true")
    g.add_argument("--new", metavar="TITLE")
    ap.add_argument("--issues")
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    d, ids = load(), table_ids()
    if a.write:
        OUT.write_text(markdown(d), encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}: {len(d['issues'])} issues")
        return 0
    if a.check:
        bad = problems(d, ids)
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != markdown(d):
            bad.append("contributing/BACKLOG.md is stale: run python3 tools/backlog.py --write")
        print("\n".join(bad) or f"backlog current: {len(d['issues'])} issues, cap {d['cap']}")
        return 1 if bad else 0
    live = github(a.issues, a.repo)
    if a.new:
        hits = near(a.new, [(i["number"], i["title"]) for i in live])
        for s, n, t in hits:
            print(f"#{n} asks for much the same thing ({s:.0%} of the words): {t}")
        print("Add to that issue instead of opening another." if hits else "no open issue is close to this title")
        return 1 if hits else 0
    if a.sync:
        return sync(d, live, a.repo, a.dry_run)
    out = propose(d, live, ids)
    print(f"{len(live)} open issues, {len(d['issues'])} listed, cap {d['cap']}\n")
    for what, head in (("answer", "To answer (never closed by this tool)"), ("close", "Proposed to close"),
                       ("drop", "Rows to take out of backlog.yaml")):
        some = [x for x in out if x[0] == what]
        if some:
            print(f"### {head}: {len(some)}\n")
            print("\n".join(f"- #{n} {t}: {why}" for _, n, t, why in some) + "\n")
    if not out:
        print("Nothing to propose.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
