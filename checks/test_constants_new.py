"""New switches in a file of their own (model/constants-new.yaml, by its strict loader model/constants_new.py), read beside constants.yaml by
model/constants_registry.py. On made-up files only: constants.yaml is never opened here.

EMPTY    with the new file empty, holding no entries, or missing, the registry is the one that constants.yaml gives alone, and so is every
         count and list a page takes from it.
JOINED   an entry in the new file is read like any other, after the others, by the registry and by the readers that can be run on made-up files.
BOTH     a name in both files is refused by load(), so by every reader, and by --check.
TAKEN    the new file takes switches that are off, and nothing else: each thing that model/constants_new.py says it refuses is refused.
LIST     an empty list is taken behind a switch of the same file that is off, in either order, and passes --check. Every other list is refused, and so
         is `needs` anywhere else. With any one of the loader's rules on this taken out, a refusal goes missing, and this test sees it.
ASKED    --check goes through that loader: a switch that is on, with everything else in order, stops it. The real file passes the loader.
HELD     each held-out name is found whole wherever it stands: as it is, quoted, in lower case, joined by a hyphen, in a comment, broken over two
         lines or written with escapes. A longer word that only contains one is not.
QUIET    no refusal, and no message of --check, shows a value, a line or a piece of an entry, for either file; nor does a file that isn't YAML.
         A list, a date or a number where a word belongs is refused, and stops nothing.
READERS  the code that names constants.yaml does so exactly as often as listed here. One more is a reader with a route of its own.

    python3 checks/test_constants_new.py
"""
import ast
import contextlib
import copy
import io
import json
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
for p in ("model", "tools", "tools/site"):
    sys.path.insert(0, str(ROOT / p))
import constants_new as L  # noqa: E402
import constants_registry as R  # noqa: E402

SECRET = 0.7319                                               # a value that must never be printed
NONE = {"citation": "NONE", "doi": "NONE", "locator": "NONE", "read_level": "NONE"}


def entry(name, value, **more):
    return {"name": name, "value": value, "line": 90210, "role": "judgement", "quantity_measured": "none", "quantity_used": "made up",
            "source": dict(NONE), "match": {"verdict": "n/a", "reason": "made up"}, "verified_by": "unverified", "flags": [], **more}


def switch(name="NEW_ONE", value=0.0, **more):
    return entry(name, value, **{"off_test": "checks/test_made_up.py::test_off", "range": {"low": .1, "high": .5, "scale": "linear", "kind": "judgement", "off_value": 0.0, "basis": "made up"}, **more})


OLD = {"entries": [entry("OLD_ONE", SECRET, flags=["unsourced"]), entry("OLD_TWO", 2, role="structural")], "literals": []}
WORLD = {"OLD_ONE": (SECRET, 1), "OLD_TWO": (2, 2), "NEW_ONE": (0.0, 3)}


@contextlib.contextmanager
def files(old=OLD, new=None, raw=None):
    """The registry's two paths set to made-up files. raw: the new file's text as it stands."""
    was = R.REGISTRY, R.NEW, L.read
    with tempfile.TemporaryDirectory() as d:
        for f, text in {"checks/test_made_up.py": "NAMES = 'NEW_ONE OLD_ONE NEW_LIST NEW_TWO'\n\n\ndef test_off():\n    pass\n", "checks/test_unrun.py": "# NEW_ONE\ndef test_off():\n    pass\n",
                        "checks/test_silent.py": "def test_off():\n    pass\n", "checks/test_half.py": "# NEW_LIST\ndef test_off():\n    pass\n",
                        ".github/workflows/ci.yml": "        run: python3 checks/test_made_up.py\n          python3 checks/test_silent.py\n          python3 checks/test_half.py\n        # python3 checks/test_unrun.py\n"}.items():
            (Path(d) / f).parent.mkdir(parents=True, exist_ok=True)
            (Path(d) / f).write_text(text)
        L.read = lambda path, held=None, root=Path(d): was[2](path, held, root)
        R.REGISTRY, R.NEW = f"{d}/constants.yaml", f"{d}/constants-new.yaml"
        Path(R.REGISTRY).write_text(old if isinstance(old, str) else yaml.safe_dump(old))
        if raw is not None or new is not None:
            Path(R.NEW).write_text(raw if raw is not None else yaml.safe_dump({"entries": new}))
        try:
            yield
        finally:
            R.REGISTRY, R.NEW, L.read = was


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
    for piece in (str(SECRET).lstrip("0"), "90210", "made up", "quantity_used:", "0.1", "0.5"):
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
    with files(new=[switch("OLD_ONE")]):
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


def with_range(**more):
    return switch(range={**switch()["range"], **more})


def text_of(*entries):
    return yaml.safe_dump({"entries": list(entries)})


def test_taken():
    good = text_of(switch())
    for ok in (switch(), switch(value=0, range={**switch()["range"], "low": 1, "high": 1, "off_value": 0}),
               switch(value=False, range={**switch()["range"], "low": 1, "high": 1, "off_value": False}), with_range(low=-.5, high=-.1)):
        with files(new=[ok]):
            assert len(R.load()["entries"]) == 3
    bad = {
        "on": switch(value=SECRET), "off by its own word, inside its range": switch(value=.3, range={**switch()["range"], "off_value": .3}),
        "True as off": switch(value=True, range={**switch()["range"], "off_value": True}), "True for an off value of 1": switch(value=True, range={**switch()["range"], "off_value": 1}),
        "0 for an off value of False": with_range(off_value=False), "off is a word": switch(value="off", range={**switch()["range"], "off_value": "off"}),
        "off is no number": switch(value=float("nan"), range={**switch()["range"], "off_value": float("nan")}), "no end to the range": with_range(high=float("inf")),
        "fitted": switch(role="fitted"), "a fit": switch(fit={}), "read by a calibration": switch(drives=["a"]), "an unknown field": switch(note="made up"),
        "a giant number": switch(value=10 ** 400), "a giant off value": with_range(off_value=10 ** 400), "a giant range": with_range(high=10 ** 400),
        "both sides of off": with_range(low=-.5), "an unknown field in the range": with_range(note="made up"),
        "an unknown field in the source": switch(source={**NONE, "note": "made up"}), "an unknown field in the match": switch(match={"verdict": "n/a", "reason": "made up", "note": 1}),
        "no off value": without(switch(), "range", "off_value"), "a range that is a word": switch(range="made up"), "no kind": without(switch(), "range", "kind"),
        "no read level": without(switch(), "source", "read_level"), "a list as role": switch(role=["judgement"]), "a list as kind": with_range(kind=["judgement"]),
        "a list as read level": switch(source={**NONE, "read_level": ["NONE"]}), "a list as verdict": switch(match={"verdict": ["n/a"], "reason": "made up"}),
        "no name": without(switch(), "name"), "a list as name": switch(name=["made up"]), "a number as name": switch(name=SECRET), "a name in small letters": switch(name="made up"),
        "not an entry": "made up", "a test that isn't there": switch(off_test="checks/test_gone.py::test_off"), "a test of another name": switch(off_test="checks/test_made_up.py::test_on"),
        "a test that never names the switch": switch(off_test="checks/test_silent.py::test_off"), "a test nobody runs": switch(off_test="checks/test_unrun.py::test_off"),
        "a test elsewhere": switch(off_test="../checks/test_made_up.py::test_off"), "an off_test that is a list": switch(off_test=["made up"]),
        **{f"no {k}": without(switch(), k) for k in L.MUST if k != "name"}}
    raws = {
        "a second value": good.replace("  value: 0.0\n", f"  value: {SECRET}\n  value: 0.0\n"), "a second list of entries": good + good.replace("NEW_ONE", "MADE_UP"),
        "a second low": good.replace("    low: 0.1\n", f"    low: {SECRET}\n    low: 0.1\n"), "an impossible date": good.replace("verified_by: unverified", "verified_by: 2026-13-45"),
        "a date": good.replace("verified_by: unverified", "verified_by: 2026-12-28"), "a merge": "entries:\n- <<: {name: MADE_UP}\n  value: 0\n",
        "an alias": "entries:\n- &a {name: MADE_UP}\n- *a\n", "an alias to itself": "entries: &a\n- *a\n", "a second document": good + "---\n" + good,
        "something else at the top": good + "literals: []\n", "no mapping": "- made up\n", "the same switch twice": text_of(switch(), switch()), "a key that is a list": "? [made up]\n: 1\n",
        "nested too deep": "entries: " + "[" * 700 + "]" * 700 + "\n"}
    for what, raw in {**{k: text_of(e) for k, e in bad.items()}, **raws}.items():
        assert raw != good, f"the case is empty: {what}"
        with files(raw=raw):
            text = refused(R.load)
            code, printed = run_check(WORLD)
        assert code == 1 and "constants-new.yaml" in text and "Traceback" not in printed, f"taken: {what}"
        quiet(text + printed)
    with files(raw=good):
        Path(R.NEW).write_bytes(good.encode("utf-16"))
        assert "not UTF-8" in refused(R.load) and run_check(WORLD)[0] == 1
    with files(new=[switch(), switch(name=["made up"])]):
        assert "entry 2" in refused(R.load)


def listing(value=(), needs="NEW_ONE", **more):
    return switch("NEW_LIST", list(value), **{"needs": needs, "range": {**switch()["range"], "low": -3, "high": 3, "off_value": []}, **more})


ON = dict(value=.3)
LISTS = {  # the entries that are refused: the list's own, or its switch's
    "a filled list": [switch(), listing([SECRET])], "a filled list that is its own off value": [switch(), listing([1], range={**listing()["range"], "off_value": [1]})],
    "a list in the list": [switch(), listing([[]])], "no switch named": [switch(), without(listing(), "needs")], "a switch that isn't there": [switch(), listing(needs="NEW_TWO")],
    "a switch in the other file": [switch(), listing(needs="OLD_ONE")], "itself": [switch(), listing(needs="NEW_LIST")], "a list of switches": [switch(), listing(needs=["NEW_ONE"])],
    "a switch that is a list too": [switch(), listing(), {**listing(needs="NEW_LIST"), "name": "NEW_TWO"}],
    "0 as its off value": [switch(), listing(range=switch()["range"])], "no off value": [switch(), without(listing(), "range", "off_value")],
    "no numbers for low and high": [switch(), listing(range={**listing()["range"], "low": []})],
    "a number that needs a switch": [switch(), {**switch("NEW_TWO"), "needs": "NEW_ONE"}], "a mapping": [switch(), listing(value=()) | {"value": {}}],
    "a test that never names it": [switch(), listing(off_test="checks/test_silent.py::test_off")],
    "a test that never names its switch": [switch(), listing(off_test="checks/test_half.py::test_off")]}


def lists_taken():
    """What the loader gets wrong about lists."""
    wrong = []
    world = {**WORLD, "NEW_LIST": ([], 4)}
    off = switch(value=False, range={**switch()["range"], "low": 1, "high": 1, "off_value": False})
    for what, new in {"after its switch": [switch(), listing()], "before its switch": [listing(), switch()], "behind False": [off, listing()]}.items():
        with files(new=new):
            try:
                ok = len(R.load()["entries"]) == 4 and run_check({**world, "NEW_ONE": (new[0 if new[0]["name"] == "NEW_ONE" else 1]["value"], 3)})[0] == 0
            except R.RegistryError:
                ok = False
        wrong += [] if ok else [f"refused: an empty list {what}"]
    for what, new in LISTS.items():
        with files(new=new):
            try:
                R.load()
                wrong.append(f"taken: {what}")
            except R.RegistryError as e:
                quiet(str(e))
    # The switch is on. It is refused for itself already, so look for the list's own words.
    with files(new=[switch(**ON), listing()]):
        wrong += [] if "NEW_LIST: the switch it depends on isn't off" in refused(R.load) else ["not said: the switch is on"]
    return wrong


FAULTS = {  # a rule of the loader taken out: (from, to)
    "a filled list": ('if e["value"] != []:', "if False:"),
    "the off value": ('r.get("off_value") != [] or not', "not"),
    "low and high": ('or not (_number(r.get("low")) and _number(r.get("high"))):\n        return [f"{n}: for a list', 'or False:\n        return [f"{n}: for a list'),
    "the switch isn't there": ("if not on or not isinstance(on.get", "if on and not isinstance(on.get"),
    "the switch is on": ("if _switch(needs, on) else []", "if False else []"),
    "a test that never names its switch": ("if isinstance(needs, str) and not re.search", "if False and not re.search"),
    "needs on a number": ('if isinstance(e["value"], list) or "needs" in e else', 'if isinstance(e["value"], list) else'),
}


def test_list():
    assert not lists_taken(), lists_taken()
    src, was = Path(L.__file__).read_text(encoding="utf-8"), dict(vars(L))
    for what, (a, b) in FAULTS.items():
        assert src.count(a) == 1, what
        try:
            exec(compile(src.replace(a, b), L.__file__, "exec"), vars(L))  # noqa: S102
            R.RegistryError = L.Refused
            try:
                seen = lists_taken()
            except Exception as e:  # a loader that falls over is seen too
                seen = [type(e).__name__]
        finally:
            vars(L).update(was)
            R.RegistryError = L.Refused
        assert seen, f"PLANTED FAULT not seen: {what}"


def test_asked():
    """The switch is on, and world.py has it on too: nothing but the strict loader can object."""
    world = {**WORLD, "NEW_ONE": (.3, 3)}
    on = switch(value=.3)
    with files(new=[on]):
        code, text = run_check(world)
        assert code == 1 and "NEW_ONE" in text and "it is on" in text, "--check let a switch pass that is on"
        real, L.read = L.read, lambda path, *a: yaml.safe_load(Path(path).read_text())["entries"]
        try:
            assert run_check(world)[0] == 0, "something else objects too, so this test shows nothing"
        finally:
            L.read = real
    assert L.read(ROOT / "model" / "constants-new.yaml") is not None


def test_held():
    sets = json.loads(L.HELD_OUT.read_text())
    rx, n = L.held_out(), 0
    for name in [*sets["names"], *(f + "x1" for f in sets["families"])]:
        quoted = json.dumps(name)
        forms = {"as it is": name, "quoted": quoted, "lower case": name.lower(), "joined": f"a-{name}-b", "in brackets": f"({name})", "after an underscore": f"x_{name}",
                 "a comment": f"# see {name}, there", "before a colon": f"{name}: 1", "escapes": '"' + "".join(f"\\x{ord(c):02x}" for c in name) + '"'}
        if " " in name:
            forms["over two lines"] = name.replace(" ", "\n    # ", 1)
            forms["escapes, a line break"], forms["escapes, a tab"] = (json.dumps(name).replace(" ", e, 1) for e in ("\\n", "\\t"))
        for form, t in forms.items():
            raw = f"entries: []\n# {t}\n" if not form.startswith("escapes") else text_of(switch()).replace("quantity_used: made up", f"quantity_used: {t}")
            with files(raw=raw):
                try:
                    L.read(R.NEW, rx)
                except L.Refused as e:
                    assert "held-out" in str(e) and name.lower() not in str(e).lower(), f"name {n}, {form}: refused for something else, or shown"
                else:
                    raise AssertionError(f"held-out name number {n} gets through: {form}")
        if name[0].isalnum() and name[-1].isalnum() and name in sets["names"] and not name.startswith(tuple(sets["families"])):
            assert not rx.fullmatch(L.plain(f"q{name}")) and not rx.match(L.plain(f"{name}q")), "a longer word is taken for the name"
        n += 1
    print(f"        {n} names and families, each in seven forms or more")


def test_quiet():
    r = dict(low=.5, high=.1, scale=SECRET, kind=SECRET, basis="", sources=[{**NONE, "read_level": SECRET}], rival_ranges=[{}])
    wrong = {"entries": [entry("OLD_ONE", SECRET + 1), entry("OLD_TWO", 2, role=str(SECRET), source={**NONE, "read_level": SECRET}, range=r),
                         entry("GONE", SECRET), entry("OLD_THREE", SECRET, match={"verdict": "partial", "reason": "made up"},
                                                      range=dict(low=.1, high=.5, scale="linear", kind="sourced", basis="made up"))],
             "literals": [{"name": "lit", "pattern": f"nowhere {SECRET}"}]}
    world = {**WORLD, "OLD_THREE": (SECRET, 4), "MISSING": (SECRET, 90210)}
    with files(old=wrong):
        code, text = run_check(world)
    assert code == 1
    for name in ("OLD_ONE", "OLD_TWO", "OLD_THREE", "GONE", "MISSING", "NEW_ONE", "'lit'"):
        assert name in text, name
    quiet(text)
    for v in (["made up"], [["made up"]], {"made up": 1}):
        odd = entry("OLD_ONE", SECRET, role=v, source={**NONE, "read_level": v}, match={"verdict": v, "reason": "made up"}, range=dict(low=.1, high=.5, scale=v, kind=v, basis="made up",
                    sources=[{**NONE, "read_level": v}]))
        with files(old={"entries": [odd, entry(v, 1), OLD["entries"][1]]}):
            code, text = run_check({k: WORLD[k] for k in ("OLD_ONE", "OLD_TWO")})
        assert code == 1 and text.count("OLD_ONE") >= 6 and "entry 2" in text, text
        quiet(text)
    broken = f"entries:\n- name: X\n  value: {SECRET}: made up: ]\n"
    for case in (dict(raw=broken), dict(old=broken)):
        with files(**case):
            code, text = run_check(WORLD)
            assert code == 1 and "not valid YAML" in text
            quiet(text + refused(R.load))
    with files(raw="- a list\n"):
        assert "constants-new.yaml" in refused(R.load)


# How often the code (not its comments or docstrings) names constants.yaml. A number here goes up only with a reason.
NAMED = {
    "model/constants_registry.py": 1,           # the loader's own path
    "model/plain_names.py": 1,                  # looks for names in both files, line by line
    "model/target_registry.py": 1,              # fitted settings only, which the new file refuses
    "model/graph_analysis.py": 1,               # names only, and it takes those of new switches from world.py; so do the next two
    "model/subsystems.py": 3,                   # one path, and twice in a list of inputs that it writes down
    "model/tangle_classification.py": 1,        # a list of inputs; its route is subsystems.py's path
    "model/judgement_review.py": 2,             # a path and a list of inputs: looks up the settings of an audit of 12 November, which has no new ones
    "model/release/component_appendix.py": 1,   # for its hash; the entries come from the loader
    "model/mechanisms_registry.py": 1,          # a list of inputs
    "tools/build_explorer.py": 2,               # for its hash, and to look up an issue
    "tools/check_wiki_refs.py": 2,              # labels
}


def named(src: str) -> int:
    """Strings in the code that end in constants.yaml: a path or a label. Docstrings and longer sentences are left out."""
    return sum(isinstance(x, ast.Constant) and isinstance(x.value, str) and x.value.endswith("constants.yaml") and " " not in x.value for x in ast.walk(ast.parse(src)))


def test_readers():
    look = {*NAMED, "model/evaluator/evaluate.py", "model/evaluator/report.py", "tools/check_my_change.py", *(str(p.relative_to(ROOT)) for p in (ROOT / "tools").rglob("*.py")),
            *(str(p.relative_to(ROOT)) for p in (ROOT / "model" / "release").glob("*.py"))}
    got = {f: n for f in sorted(look) if (n := named((ROOT / f).read_text()))}
    assert got == NAMED, f"reads by a route of its own, or no longer: {sorted(set(got.items()) ^ set(NAMED.items()))}"
    src = (ROOT / "tools" / "issue_list.py").read_text()
    for route in ('C = yaml.safe_load((MODEL / "constants.yaml").read_text())', 'p = MODEL / "constants.yaml"\nC = p.read_text()', 'C = open(f"{MODEL}/constants.yaml")'):
        assert named(src + "\n" + route + "\n") == 1, "a new route isn't seen"


TESTS = [test_empty, test_joined, test_both, test_taken, test_list, test_asked, test_held, test_quiet, test_readers]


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
