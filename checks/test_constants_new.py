"""New switches in a file of their own (model/constants-new.yaml), read beside constants.yaml by model/constants_registry.py. On made-up files only:
neither constants.yaml nor constants-new.yaml is opened here.

EMPTY    with the new file empty, holding no entries, or missing, the registry is the one that constants.yaml gives alone, and so is every
         count and list a page takes from it.
JOINED   an entry in the new file is read like any other, after the others, by the registry and by the readers that can be run on made-up files.
BOTH     a name in both files is refused by load(), so by every reader, and by --check.
TAKEN    the new file takes switches that are off: one that is on, a fitted one, one without a range, a kind, an off value or a source block, and
         one that names a held-out target are each refused.
QUIET    no refusal, and no message of --check, shows a value, a line or a piece of an entry, for either file; nor does a file that isn't YAML.
READERS  no page or check that reads the entries opens constants.yaml by itself.

    python3 checks/test_constants_new.py
"""
import contextlib
import copy
import io
import re
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
for p in ("model", "tools", "tools/site"):
    sys.path.insert(0, str(ROOT / p))
import constants_registry as R  # noqa: E402

SECRET = 0.7319                                               # a value that must never be printed
NONE = {"citation": "NONE", "doi": "NONE", "locator": "NONE", "read_level": "NONE"}


def entry(name, value, **more):
    return {"name": name, "value": value, "line": 90210, "role": "judgement", "quantity_measured": "none", "quantity_used": "made up",
            "source": dict(NONE), "match": {"verdict": "n/a", "reason": "made up"}, "verified_by": "unverified", "flags": [], **more}


def switch(name="NEW_ONE", value=0.0, **more):
    return entry(name, value, **{"range": {"low": .1, "high": .5, "scale": "linear", "kind": "judgement", "off_value": 0.0, "basis": "made up"}, **more})


OLD = {"entries": [entry("OLD_ONE", SECRET, flags=["unsourced"]), entry("OLD_TWO", 2, role="structural")], "literals": []}
WORLD = {"OLD_ONE": (SECRET, 1), "OLD_TWO": (2, 2), "NEW_ONE": (0.0, 3)}


@contextlib.contextmanager
def files(old=OLD, new=None, raw=None):
    """The registry's two paths set to made-up files. raw: the new file's text as it stands."""
    was = R.REGISTRY, R.NEW
    with tempfile.TemporaryDirectory() as d:
        R.REGISTRY, R.NEW = f"{d}/constants.yaml", f"{d}/constants-new.yaml"
        Path(R.REGISTRY).write_text(old if isinstance(old, str) else yaml.safe_dump(old))
        if raw is not None or new is not None:
            Path(R.NEW).write_text(raw if raw is not None else yaml.safe_dump({"entries": new}))
        try:
            yield
        finally:
            R.REGISTRY, R.NEW = was


def refused(f):
    try:
        f()
    except R.RegistryError as e:
        return str(e)
    raise AssertionError("not refused")


def run_check(world):
    """What --check prints, and how it ends, with a made-up world.py."""
    was, R.world_constants = R.world_constants, lambda *a: world
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            code = R.main(["--check"])
    finally:
        R.world_constants = was
    return code, out.getvalue()


def quiet(text):
    for piece in (str(SECRET), "90210", "made up", "quantity_used:", "0.1", "0.5"):
        assert piece not in text, f"a message shows a piece of an entry: {piece!r}"


def test_empty():
    alone = OLD
    for raw in (None, "", "entries: []\n", "# only a comment\n"):
        with files(raw=raw):
            assert R.load() == alone and R.summary(R.load()) == R.summary(alone)
            assert [n for e in R.by_file() for n in R._names(e[1])] == ["OLD_ONE", "OLD_TWO"]
            code, text = run_check({k: WORLD[k] for k in ("OLD_ONE", "OLD_TWO")})
            assert code == 0 and "2 entries, 0 problem(s)" in text, text


def test_joined():
    import issue_list
    import plain_names
    import progress_gen
    with files(new=[switch(flags=["unsourced"])]):
        assert R._names(R.load()["entries"]) == ["OLD_ONE", "OLD_TWO", "NEW_ONE"] and R.load()["literals"] == []
        assert run_check(WORLD)[0] == 0, run_check(WORLD)[1]
        assert progress_gen.settings()["total"] == 3
        rows = {r["entry"]["id"]: r["entry"]["file"] for r in issue_list.constant_issues()}
        assert rows == {"OLD_ONE": "model/constants.yaml", "NEW_ONE": "model/constants-new.yaml"}, rows
        assert R.load(R.REGISTRY) == OLD, "a path given alone must be read alone"
        lines, plain_names._lines = plain_names._lines, lambda f: tuple(Path(R.REGISTRY).parent.joinpath(f).read_text().split("\n")) if f.startswith("constants") else ()
        assigned, plain_names._assigned = plain_names._assigned, dict
        plain_names.registry_ids.cache_clear()
        try:
            ids = {k: v[1] for k, v in plain_names.registry_ids().items()}
        finally:
            plain_names._lines, plain_names._assigned = lines, assigned
            plain_names.registry_ids.cache_clear()
        assert ids == {"OLD_ONE": "constants.yaml", "OLD_TWO": "constants.yaml", "NEW_ONE": "constants-new.yaml"}, ids


def test_both():
    with files(new=[switch("OLD_ONE", SECRET)]):
        for f in (R.load, R.by_file):
            text = refused(f)
            assert "OLD_ONE" in text and "constants.yaml" in text and "constants-new.yaml" in text
            quiet(text)
        code, text = run_check(WORLD)
        assert code == 1 and "OLD_ONE" in text
        quiet(text)


def without(e, *path):
    e = copy.deepcopy(e)
    d = e
    for k in path[:-1]:
        d = d[k]
    del d[path[-1]]
    return e


def test_taken():
    held = ({"XX1_made_up"}, ("ZZ9_",))
    assert R.check_new([switch()], held=held) == []
    on = switch(value=SECRET)
    bad = {"on": on, "fitted": switch(role="fitted"), "read by a calibration": switch(drives=["a"]), "no range": without(switch(), "range"),
           "no off value": without(switch(), "range", "off_value"), "no value": without(switch(), "value"),
           "names a held-out target": switch(quantity_used="as in XX1_made_up"), "names one of a family": switch(quantity_used="as in ZZ9_other"), "no name": {"value": 1}}
    for what, e in bad.items():
        got = R.check_new([e], held=held)
        assert got, f"taken: {what}"
        quiet(" ".join(got))
    world = {**WORLD, "NEW_ONE": (0.0, 3)}
    for what, e in {"no kind": without(switch(), "range", "kind"), "no source": without(switch(), "source"), "no read level": without(switch(), "source", "read_level")}.items():
        with files(new=[e]):
            code, text = run_check(world)
        assert code == 1 and "NEW_ONE" in text, f"taken: {what}"
        quiet(text)


def test_quiet():
    r = dict(low=.5, high=.1, scale=SECRET, kind=SECRET, basis="", sources=[{**NONE, "read_level": SECRET}], rival_ranges=[{}])
    wrong = {"entries": [entry("OLD_ONE", SECRET + 1), entry("OLD_TWO", 2, role=str(SECRET), source={**NONE, "read_level": SECRET}, range=r),
                         entry("GONE", SECRET), entry("OLD_THREE", SECRET, match={"verdict": "partial", "reason": "made up"},
                                                      range=dict(low=.1, high=.5, scale="linear", kind="sourced", basis="made up"))],
             "literals": [{"name": "lit", "pattern": f"nowhere {SECRET}"}]}
    world = {**WORLD, "OLD_THREE": (SECRET, 4), "MISSING": (SECRET, 90210)}
    with files(old=wrong, new=[switch(value=SECRET)]):
        code, text = run_check(world)
    assert code == 1
    for name in ("OLD_ONE", "OLD_TWO", "OLD_THREE", "GONE", "MISSING", "NEW_ONE", "'lit'"):
        assert name in text, name
    quiet(text)
    broken = f"entries:\n- name: X\n  value: {SECRET}: made up: ]\n"
    for case in (dict(raw=broken), dict(old=broken)):
        with files(**case):
            code, text = run_check(WORLD)
            assert code == 1 and "not valid YAML" in text
            quiet(text + refused(R.load))
    with files(raw="- a list\n"):
        assert "constants-new.yaml" in refused(R.load)


# These read constants.yaml by itself, on purpose. target_registry.py reads fitted settings only, which the new file refuses. graph_analysis.py wants
# names only, and takes those of new switches from world.py. (Old studies and fits do too: what they read was settled before there were new switches.)
ALONE = {"model/constants_registry.py", "model/target_registry.py", "model/graph_analysis.py"}
READERS = ("model/plain_names.py", "model/mechanisms_registry.py", "model/graph_analysis.py", "model/release/component_appendix.py",
           "model/target_registry.py", "model/constants_registry.py", "tools/build_explorer.py", "tools/issue_list.py", "tools/check_wiki_refs.py",
           "tools/site/progress_gen.py", "tools/site/build.py")


def test_readers():
    opens = re.compile(r"(safe_load|load_yaml|open)\([^\n]*(constants\.yaml|CONSTANTS)")
    by_itself = {f for f in READERS if opens.search((ROOT / f).read_text())}
    assert by_itself <= ALONE, f"opens constants.yaml by itself: {sorted(by_itself - ALONE)}"
    assert opens.search('C = yaml.safe_load((MODEL / "constants.yaml").read_text())'), "the search finds nothing"


TESTS = [test_empty, test_joined, test_both, test_taken, test_quiet, test_readers]


def main() -> int:
    bad = 0
    for t in TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {t.__name__}: {str(e)[:600]}")
    print(f"NEW SWITCHES' FILE {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
