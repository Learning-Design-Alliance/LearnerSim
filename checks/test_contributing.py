"""The tools outside contributors use: they accept what is right, refuse what is not, and say so in words.

SUMMARY   steward/summarize.py, on random learners and groups: no published group, and no difference between published groups
          that subtraction gives, holds fewer than 20 learners or learners who all have the same value; no learner id is
          written. Four weaker rules, planted, are each caught.
ENTRIES   tools/check_entries.py passes the committed examples and refuses each planted fault, naming it. No network.
CHANGE    tools/check_my_change.py refuses copied papers and data, and finds a proof nothing audits.
FORK      tools/namecheck.py without its private rules: passes on a fork's pull request with a notice, still refuses a file
          that is too large, and still fails in this repository's own runs.
DOORS     every form and file that CONTRIBUTING.md, the site's page and the folder guides link to exists, every form's labels are
          in .github/labels.json, and the list of mechanisms in contributing/rivals/README.md is the model's.

    python3 checks/test_contributing.py
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "steward"), str(ROOT / "tools")]
import yaml  # noqa: E402
from hypothesis import given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

import check_entries as E  # noqa: E402
import check_my_change as C  # noqa: E402
import summarize as S  # noqa: E402

Q = settings(max_examples=300, deadline=None, derandomize=True, database=None)


# ------------------------------------------------------------------------------------------------------------ SUMMARY
@st.composite
def school(draw):
    """Learners with a value and one to three groupings of any sizes, small and lopsided ones included."""
    r = random.Random(draw(st.integers(0, 2 ** 32)))
    n = draw(st.integers(20, 160))
    levels = draw(st.sampled_from([2, 3, 50]))
    value = {f"id-{i}": r.randrange(levels) / levels for i in range(n)}
    groupings = {}
    for c in range(draw(st.integers(1, 3))):
        k = draw(st.integers(1, 7))
        weights = [r.random() ** 3 + .01 for _ in range(k)]
        gs = {}
        for i in value:
            if r.random() < .97:  # a few learners have no group recorded
                gs.setdefault(f"g{r.choices(range(k), weights)[0]}", set()).add(i)
        if c and r.random() < .5:  # a second grouping that nearly repeats the first
            gs = {g: set(s) for g, s in groupings["c0"].items()}
            moved = r.sample(sorted(value), r.randrange(1, 25) if n > 25 else 1)
            for i in moved:
                for s in gs.values():
                    s.discard(i)
            gs = {g: s for g, s in gs.items() if s} | {"moved": set(moved)}
        groupings[f"c{c}"] = gs
    return groupings, value


def leak(groupings, value, hide):
    """The first way to learn about a small or uniform set of learners from what is published, or None. Written apart from
    summarize.py: it forms the sets a reader can compute, not the rule that prevents them."""
    everyone = frozenset(value)
    published = [("everyone", everyone)]
    for c, gs in groupings.items():
        shown = [(f"{c}={g}", frozenset(s)) for g, s in gs.items() if (c, g) not in hide]
        published += shown
        if shown:
            published.append((f"all of {c}", frozenset().union(*(s for _, s in shown))))
    computed = published + [(f"{a} less {b}", x - y) for a, x in published for b, y in published if y < x]
    for name, ids in computed:
        if ids and (len(ids) < 20 or len({value[i] for i in ids}) == 1):
            return f"{name}: {len(ids)} learners"
    return None


def test_summary():
    @Q
    @given(school())
    def safe(x):
        groupings, value = x
        if len(set(value.values())) > 1:
            assert leak(groupings, value, S.withhold(groupings, set(value), value)) is None
    safe()

    def planted(rule):
        r, caught = random.Random(3), 0
        for _ in range(300):
            n = r.randrange(40, 120)
            value = {f"id-{i}": float(r.random() < .5) for i in range(n)}
            a = {}
            for i in value:
                a.setdefault("small" if r.random() < .1 else r.choice("xyz"), set()).add(i)
            b = {g: set(s) for g, s in a.items()}
            i = r.choice(sorted(value))
            for s in b.values():
                s.discard(i)
            for i in a.get("x", ()):
                if r.random() < .1:
                    for j in a["x"]:
                        value[j] = 0.0
                break
            groupings = {"a": a, "b": {g: s for g, s in b.items() if s}}
            caught += leak(groupings, value, rule(groupings, value)) is not None
        return caught
    small = lambda gs, v: {(c, g) for c, x in gs.items() for g, s in x.items() if len(s) < 20}  # noqa: E731
    assert planted(lambda gs, v: S.withhold(gs, set(v), v)) == 0
    assert planted(lambda gs, v: set()) > 0, "hiding nothing is not caught"
    assert planted(small) > 0, "hiding only the small groups is not caught"
    assert planted(lambda gs, v: S.withhold(gs, set(v), v, small=10)) > 0, "a limit of 10 is not caught"
    assert planted(lambda gs, v: S.withhold(gs, set(v), {i: k for k, i in enumerate(v)})) > 0, "a uniform group is not caught"


def test_summary_file():
    with tempfile.TemporaryDirectory() as d:
        csv = Path(d) / "x.csv"
        S.example_csv(csv)
        s = S.make(csv, "student_id", ["score"], ["grade", "program"])
        by = {b["column"]: b for b in s["outcomes"][0]["by"]}
        assert by["grade"]["left_out"] == 2 and by["program"]["left_out"] == 0
        assert "s17" not in json.dumps(s) and "student_id" not in json.dumps(s)
        assert S.problems(s) and not S.problems(s, finished=False), "the empty 'about' lines must be asked for"
        for args, says in ((("student_id", ["score"], ["student_id"]), "once"), (("student_id", ["grade"], []), "not a number"),
                           (("student_id", ["mark"], []), "columns are"), (("grade", ["score"], []), "at least 20")):
            try:
                S.make(csv, *args)
            except SystemExit as e:
                assert says in str(e), (args, str(e))
            else:
                raise AssertionError(f"accepted {args}")
        rows = csv.read_text().splitlines()
        csv.write_text("\n".join([rows[0] + ",school"] + [f"{r},{r.split(',')[0]}" for r in rows[1:]]))
        try:
            S.make(csv, "student_id", ["score"], ["school"])
        except SystemExit as e:
            assert "different values" in str(e)
        else:
            raise AssertionError("a column of ids was taken as a group")
    ok = json.loads((ROOT / "contributing/summaries/example.json").read_text())
    assert not S.problems(ok)
    for plant, says in ((lambda x: x["outcomes"][0]["everyone"].update(learners=19), "fewer than 20"),
                        (lambda x: x.update(rows=[1, 2]), "never writes"),
                        (lambda x: x["outcomes"][0]["everyone"].update(highest=1), "exactly"),
                        (lambda x: x["outcomes"][0]["by"][0]["groups"][0].update(group="a@b.org"), "email"),
                        (lambda x: x["about"].update(permission=""), "permission")):
        x = json.loads(json.dumps(ok))
        plant(x)
        assert any(says in p for p in S.problems(x)), says


# ------------------------------------------------------------------------------------------------------------ ENTRIES
def test_entries():
    for folder in E.FOLDERS:
        assert E.files_of(folder), f"no example in contributing/{folder}/"
        for p in E.files_of(folder):
            assert E.check(p, network=False) == [], (p, E.check(p, network=False))
    paper, data = ROOT / "contributing/papers/van-yperen-2014.yaml", ROOT / "contributing/datasets/pisa-2022.yaml"
    rival = ROOT / "contributing/rivals/example_lasting_memory.py"
    with tempfile.TemporaryDirectory() as d:
        def said(like, change, name=None):
            folder = Path(d) / like.parent.name
            folder.mkdir(exist_ok=True)
            q = folder / (name or like.name)
            q.write_text(change(like.read_text()))
            return " | ".join(E.check(q, network=False))
        for like, change, says in (
                (paper, lambda s: s.replace("quote: null", f"quote: {'word ' * 41}", 1), "41 words; 40 at most"),
                (paper, lambda s: s.replace("doi: 10.1371/journal.pone.0093594", "doi: null"), "no DOI"),
                (paper, lambda s: s.replace("doi: 10.1371", "doi: 11.1371"), "is not a DOI"),
                (paper, lambda s: s.replace("free_copy: https://journals.plos.org", "free_copy: https://sci-hub.se"), "not a legal copy"),
                (paper, lambda s: s.replace("the parts I cite", "skimmed"), "must be one of"),
                (paper, lambda s: s.replace("bears_on:", "bearson:"), "did you mean 'bears_on'"),
                (paper, lambda s: s.replace("  number: r = .14", "  number: r: = .14"), "cannot be read"),
                (data, lambda s: re.sub(r"license_link: .*", "license_link: null", s), "license_link"),
                (data, lambda s: s.replace("owner: OECD", "owner:"), "'owner' is empty"),
                (rival, lambda s: s.replace("def test_off_is_exactly_the_current_rule", "def test_off"), "off, is the model's"),
                (rival, lambda s: s.replace('"item-memory"', '"item-memry"'), "did you mean 'item-memory'")):
            assert says in said(like, change), (says, said(like, change))
        assert "small letters" in said(paper, str, "Van Yperen 2014.yaml")
        assert "PDF" in said(paper, str, "van-yperen-2014.pdf")
        assert said(data, lambda s: s.replace("ai_allowed: not stated", "ai_allowed: yes")) == ""  # YAML reads yes as true
    rec = {"title": "The shuffling of mathematics problems improves learning", "short": "The shuffling of mathematics problems improves learning",
           "first": "Rohrer", "years": {2007}}
    good = "Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics problems improves learning. Instructional Science, 35, 481-498."
    assert E.same_paper(good, rec) == [] and E.same_paper(good.replace("2007", "2008"), rec) == []
    assert len(E.same_paper("Smith, J. (2001). Cats. Nature, 1, 1-2.", rec)) == 3


def test_a_wrong_rival_is_refused():
    src = (ROOT / "contributing/rivals/example_lasting_memory.py").read_text()
    p = ROOT / "contributing/rivals/tmp_wrong_rival.py"
    try:
        p.write_text(src.replace("    return lasting + (1 - lasting)", "    return lasting + .01 + (1 - lasting)"))
        found = " ".join(E.check(p, network=False, rivals=True))
        assert "off is exactly the current rule' does not hold" in found, found
        assert "strength=" in found, "the input that breaks it is not shown"
    finally:
        p.unlink()


# ------------------------------------------------------------------------------------------------------------- CHANGE
def test_change():
    files = {"contributing/papers/README.md"}
    assert C.copied_files(files, files) == []
    p = ROOT / "contributing/papers/tmp-copied.pdf"
    p.write_text("x")
    try:
        rel = str(p.relative_to(ROOT))
        assert "may not be added" in C.copied_files({rel}, {rel})[0]
    finally:
        p.unlink()
    lean = {"formal/LearnerSimAudit/Example.lean", "formal/LearnerSimAudit/ScopedMasteryClaim.lean"}
    assert C.unaudited(lean) == []
    p = ROOT / "formal/LearnerSimAudit/TmpUnaudited.lean"
    p.write_text("namespace Tmp\ntheorem one : 1 = 1 := rfl\nend Tmp\n")
    try:
        found = C.unaudited({str(p.relative_to(ROOT))})
        assert len(found) == 2 and "import LearnerSimAudit.TmpUnaudited" in found[0] and "#print axioms Tmp.one" in found[1]
    finally:
        p.unlink()


# --------------------------------------------------------------------------------------------------------------- FORK
def test_fork():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "small.txt").write_text("a plain line\n")
        rules = Path(d) / "rules"
        rules.write_text("\n")  # what CI writes when the secret is not there

        def run(**env):
            e = {k: v for k, v in os.environ.items() if k not in ("NAMECHECK_PATTERNS", "NAMECHECK_FORK", "CI", "GITHUB_ACTIONS")}
            return subprocess.run([sys.executable, str(ROOT / "tools/namecheck.py"), "small.txt", *(["big.txt"] if (Path(d) / "big.txt").exists() else [])],
                                  cwd=d, env=e | {"CI": "true", "NAMECHECK_PATTERNS": str(rules)} | env, capture_output=True, text=True)
        assert run().returncode == 2, "this repository's own run must fail without the rules"
        assert run(NAMECHECK_FORK="false").returncode == 2
        r = run(NAMECHECK_FORK="true")
        assert r.returncode == 0 and "::notice" in r.stdout, r
        rules.write_text("label\tplain line\n")
        assert run(NAMECHECK_FORK="true").returncode == 1, "with the rules, a fork's run applies them"
        rules.write_text("\n")
        (Path(d) / "big.txt").write_text("x" * 1_000_001)
        assert run(NAMECHECK_FORK="true").returncode == 1


# -------------------------------------------------------------------------------------------------------------- DOORS
def test_doors():
    forms = {p.name: yaml.safe_load(p.read_text()) for p in (ROOT / ".github/ISSUE_TEMPLATE").glob("*.yml")}
    known = {x["name"] for x in json.loads((ROOT / ".github/labels.json").read_text())["labels"]}
    for name, f in forms.items():
        if name != "config.yml":
            assert set(f.get("labels") or []) <= known, (name, f.get("labels"))
            ids = [b["id"] for b in f["body"] if "id" in b]
            assert len(ids) == len(set(ids)) and all(b["type"] == "markdown" or b["attributes"]["label"] for b in f["body"]), name
    guides = [ROOT / "CONTRIBUTING.md", ROOT / "tools/site/src/take-part.html", *(ROOT / "contributing").glob("*/README.md"),
              *(ROOT / "contributing").glob("*.md"), *(ROOT / ".github/PULL_REQUEST_TEMPLATE").glob("*.md"), ROOT / ".github/PULL_REQUEST_TEMPLATE.md"]
    for g in guides:
        text = g.read_text()
        for f in re.findall(r"issues/new\?template=([\w.-]+)", text):
            assert f in forms, f"{g.name} links to the form {f}, which does not exist"
        for f in re.findall(r"[?&]template=([\w.-]+\.md)", text):
            assert (ROOT / ".github/PULL_REQUEST_TEMPLATE" / f).is_file(), f"{g.name} links to the pull request form {f}, which does not exist"
    assert C.broken_links({str(g.relative_to(ROOT)) for g in guides if g.suffix == ".md"}) == []
    names = {e["id"]: e["name"] for e in yaml.safe_load((ROOT / "model/plain_names.yaml").read_text())["entries"] if e["kind"] == "mechanism"}
    listed = dict(re.findall(r"^\| `([\w-]+)` \| (.+?) \|$", (ROOT / "contributing/rivals/README.md").read_text(), re.M))
    assert listed == names, set(listed.items()) ^ set(names.items())


if __name__ == "__main__":
    for t in (test_summary, test_summary_file, test_entries, test_a_wrong_rival_is_refused, test_change, test_fork, test_doors):
        t()
        print("PASS", t.__name__, flush=True)
    shutil.rmtree(ROOT / ".hypothesis", ignore_errors=True)
