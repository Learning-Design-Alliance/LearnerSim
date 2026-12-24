"""The short list of open issues holds its rules, and planted faults fail it (tools/backlog.py, contributing/backlog.yaml)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import backlog as B  # noqa: E402
import load_issues as LI  # noqa: E402

ROW = {"issue": 1, "group": "code", "title": "Make the clock right", "why": "w", "done": "d", "size": "S", "start": "s"}


def plan(*rows, cap=3):
    return {"cap": cap, "pick_cap": 1, "issues": list(rows)}


def test_the_committed_list_is_current():
    d = B.load()
    assert B.problems(d, B.table_ids()) == []
    assert B.OUT.read_text(encoding="utf-8") == B.markdown(d)


def test_planted_faults_are_found():
    other = {**ROW, "issue": 2, "title": "Speed up one world"}
    assert B.problems(plan(ROW, other), set()) == []
    for bad in ({"why": " "}, {"size": "XL"}, {"group": "x"}, {"issue": 2}, {"id": "unsourced-constant/GONE"},
                {"title": "Make this clock right again"}):
        assert B.problems(plan(ROW, {**other, **bad} if "issue" not in bad else {**ROW, **bad}), set()), bad
    assert B.problems(plan(ROW, other, cap=1), set())


def test_near_duplicates():
    live = [(35, "Does a failed recall shorten a memory? Source SP_FAIL"), (9, "Speed up one world")]
    assert B.near("Find a source for SP_FAIL", live)[0][1] == 35
    assert B.near("A source for SP_G2", live) == []


def test_what_is_proposed():
    ids = {"unsourced-constant/A"}
    def issue(n, title, who="MEMBER", body=""):
        return {"number": n, "title": title, "author_association": who, "body": body}
    live = [issue(1, ROW["title"]), issue(2, "Something unlisted"), issue(3, "A question", "NONE"),
            issue(4, "B", body="<!-- issue-id: unsourced-constant/B -->")]
    got = {(w, n) for w, n, _, _ in B.propose(plan(ROW, {**ROW, "issue": 7, "title": "x"}), live, ids)}
    assert got == {("close", 2), ("answer", 3), ("close", 4), ("drop", 7)}


def test_the_block_replaces_itself_and_keeps_the_rest():
    once = B.with_glance("the text\n<!-- issue-id: a/b -->", ROW)
    assert once.endswith("the text\n<!-- issue-id: a/b -->")
    assert B.with_glance(once, ROW) == once
    r = copy.deepcopy(ROW) | {"id": "a/b", "group": "ways-in"}
    assert LI.body(r, None).count(B.START) == 1 and LI.MARK.format("a/b") in LI.body(r, None)


if __name__ == "__main__":
    for f in [v for k, v in sorted(globals().items()) if k.startswith("test_")]:
        f()
    print("OK")
