"""Tests for tools/check_wiki_refs.py on a synthetic learning-wiki: resolution, figure comparison (rounded once, signed,
derivations), the citation kept beside the reference, and simulator-document references. Standard library and PyYAML.

    python3 checks/test_check_wiki_refs.py
"""
import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_wiki_refs as C  # noqa: E402

DOI = "10.1234/example.2020"


def make_wiki(d: Path) -> Path:
    (d / "observations").mkdir(parents=True)
    (d / "claims").mkdir()
    (d / "wiki-index.json").write_text(json.dumps({"resolve": {"claim": {"spacing-helps": "spacing-helps"}},
                                                   "moved": {"claim": {"old-slug": "claim/spacing-helps"}}}))
    rec = {"schema_version": 2, "study": {"key": "example-2020", "doi": DOI},
           "observations": [
               {"id": "main", "result": {"estimate": 0.4567, "ci_lower": 0.30, "ci_upper": 0.61}},
               {"id": "neg", "result": {"estimate": -0.21}},
               {"id": "num", "result": {"estimate": 12.0}},
               {"id": "den", "result": {"estimate": 48.0}},
               {"id": "rng", "result": {"estimate_range": {"lower": 0.64, "upper": 1.06, "over": "participants"}}},
               {"id": "zero", "result": {"estimate": 0.0}},
               {"id": "half", "result": {"estimate": 0.125}}]}
    (d / "observations" / "example-2020.yaml").write_text(yaml.safe_dump(rec))
    return d


def entry(name, number, ref, f="model/constants.yaml", doi=DOI):
    src = {"citation": "Example, A. (2020). A study. Journal, 1, 1-2.", "doi": doi}
    e = {"name": name, "role": "sourced", "source": src, "wiki": ref}
    if f == "model/targets.yaml":
        e["band"] = number
    else:
        e["value"] = number
    return (f, name, e)


def run(ents, wiki):
    C.sourced_entries = lambda: ents
    sys.argv = ["check_wiki_refs.py", "--wiki", str(wiki), "--strict"]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = C.main()
    return code, out.getvalue()


def main():
    fails = []

    def expect(label, ents, code_want, text=None):
        code, out = run(ents, W)
        ok = code == code_want and (text is None or text in out)
        if not ok:
            fails.append(f"{label}: exit {code}, wanted {code_want}; text {text!r}\n{out}")

    with tempfile.TemporaryDirectory() as t:
        global W
        W = make_wiki(Path(t))
        R = {"observation": "example-2020/main", "claim": "spacing-helps"}
        expect("exact figure, rounded once to the entry's precision", [entry("A", 0.46, R)], 0, "figure matches")
        expect("more digits than the record supports would not round", [entry("A", 0.4568, R)], 1, "do not match")
        expect("wrong sign fails", [entry("A", -0.46, R)], 1, "do not match")
        expect("ci95 band", [entry("B", [0.3, 0.61], dict(R, derivation="ci95"), "model/targets.yaml")], 0)
        expect("widen(.1) band", [entry("B", [0.2, 0.71], dict(R, derivation="widen(0.1)"), "model/targets.yaml")], 0)
        expect("widen wrong", [entry("B", [0.25, 0.71], dict(R, derivation="widen(0.1)"), "model/targets.yaml")], 1)
        expect("se_from_ci", [entry("C", 0.079, dict(R, derivation="se_from_ci"))], 0)
        expect("sign(+) on a positive estimate", [entry("D", [0, float("inf")], dict(R, derivation="sign(+)"),
                                                        "model/targets.yaml")], 0)
        expect("sign(+) on a negative estimate fails",
               [entry("D", [0, float("inf")], {"observation": "example-2020/neg", "derivation": "sign(+)"},
                      "model/targets.yaml")], 1, "does not have sign")
        expect("share(num, den)", [entry("E", 0.25, {"observation": "example-2020/num", "derivation": "share(num,den)"})], 0)
        expect("range", [entry("F", [0.64, 1.06], {"observation": "example-2020/rng", "derivation": "range"},
                               "model/targets.yaml")], 0)
        expect("moved claim slug resolves", [entry("G", 0.46, dict(R, claim="old-slug"))], 0)
        expect("unknown claim fails", [entry("G", 0.46, dict(R, claim="nope"))], 1, "does not resolve")
        expect("missing observation fails", [entry("H", 0.46, {"observation": "example-2020/zzz"})], 1, "has no observation")
        expect("missing record fails", [entry("H", 0.46, {"observation": "absent-1999/main"})], 1, "no observations/")
        expect("a different DOI fails", [entry("I", 0.46, R, doi="10.9999/other")], 1, "is not the record's study DOI")
        bare = entry("J", 0.46, R)
        bare[2]["source"] = {"citation": "a note"}
        expect("no DOI and no full citation fails", [bare], 1, "no DOI or full citation")
        expect("pending is counted, never failed", [entry("K", 0.46, {"pending": "ingest"})], 0, "pending: ingest 1")
        expect("simulator_doc resolves", [entry("L", 0.5, {"simulator_doc": "tools/check_wiki_refs.py#def same"})], 0,
               "simulator document 1")
        expect("simulator_doc missing file fails", [entry("L", 0.5, {"simulator_doc": "nowhere.md"})], 1, "does not exist")
        expect("simulator_doc missing text fails",
               [entry("L", 0.5, {"simulator_doc": "tools/check_wiki_refs.py#no such text here"})], 1, "does not contain")
        expect("printed precision kept ('0.50' against .46 fails)", [entry("M", "0.50", R)], 1, "do not match")
        expect("half-way rounds up (.125 -> .13)",
               [entry("M", 0.13, {"observation": "example-2020/main", "field": "ci_lower", "derivation": "none",
                                  "claim": "spacing-helps"})], 1)
        expect("half-way .125 rounds up to .13", [entry("M2", 0.13, {"observation": "example-2020/half"})], 0)
        expect("an expression entry is evaluated", [entry("N", "12 / 48", {"observation": "example-2020/main",
                                                                          "derivation": "share(num,den)"})], 0)
        expect("sign(-) refuses an estimate of 0", [entry("O", [float("-inf"), 0], {"observation": "example-2020/zero",
                                                                                   "derivation": "sign(-)"},
                                                          "model/targets.yaml")], 1)
        expect("unknown pending value fails", [entry("P", 0.46, {"pending": "someday"})], 1, "pending must be")
        expect("empty reference fails", [entry("Q", 0.46, {"claim": "spacing-helps"})], 1, "names no observation")
        expect("entry field typo fails", [entry("R", 0.46, dict(R, entry="valeu"))], 1, "has no number")
        expect("simulator_doc refused on a target", [entry("S", [0, 1], {"simulator_doc": "tools/check_wiki_refs.py"},
                                                           "model/targets.yaml")], 1, "source-model parameters")
        expect("simulator_doc outside the repository fails", [entry("T", 0.5, {"simulator_doc": "../../etc/hosts"})], 1,
               "outside the repository")
        par = "10.1016/S0022-5371(80)90001-X"
        expect("DOIs with parentheses are told apart", [entry("U", 0.46, R, doi="10.1016/S0022-5371(72)80001-X")], 1,
               "is not the record's study DOI")
        assert C.dois(par) == {par.lower()}, C.dois(par)
    print("FAIL\n" + "\n".join(fails) if fails else "PASS: check_wiki_refs on a synthetic wiki (32 cases)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
