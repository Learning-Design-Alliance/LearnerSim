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
               {"id": "half", "result": {"estimate": 0.125}},
               {"id": "pct", "result": {"estimate": 75}},
               {"id": "arm-a", "result": {"measure_type": "mean", "estimate": 2.64, "sd": 0.63}},
               {"id": "arm-b", "result": {"measure_type": "mean", "estimate": 1.54, "sd": 0.97}},
               {"id": "se-a", "result": {"measure_type": "mean", "estimate": 74, "standard_error": 8}},
               {"id": "se-b", "result": {"measure_type": "mean", "estimate": 49, "standard_error": 10}},
               {"id": "anova", "result": {"statistic": "F(1, 27) = 4.95, MSe = 2,173.19"}},
               {"id": "anova2", "result": {"statistic": "F(1, 27) = 4.95"}},
               {"id": "time-a", "result": {"estimate": 129.0}},
               {"id": "time-b", "result": {"estimate": 82.6}}]}
    (d / "observations" / "example-2020.yaml").write_text(yaml.safe_dump(rec))
    thesis = {"schema_version": 2, "study": {"key": "thesis-1999", "doi": None,
              "citation": "Thesis, T. (1999). A dissertation [Doctoral dissertation, Somewhere]."},
              "observations": [{"id": "t1", "result": {"estimate": 0.5}}]}
    (d / "observations" / "thesis-1999.yaml").write_text(yaml.safe_dump(thesis))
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
        # negate, composable; the sign convention is required
        S = "negative: the entry's side is lower (the record prints the d unsigned)"
        expect("negate", [entry("N1", -0.46, dict(R, derivation="negate", sign=S))], 0, "figure matches")
        expect("negate keeps the sign check", [entry("N1", 0.46, dict(R, derivation="negate", sign=S))], 1, "do not match")
        expect("negate without sign: fails", [entry("N1", -0.46, dict(R, derivation="negate"))], 1, "sign convention")
        expect("[half_width, negate]", [entry("N2", -0.155, dict(R, derivation=["half_width", "negate"], sign=S))], 0)
        expect("[negate, half_width] refused (a record step after a transform)",
               [entry("N3", -0.155, dict(R, derivation=["negate", "half_width"], sign=S))], 1, "only be the first step")
        # scale(k)
        P = {"observation": "example-2020/pct"}
        expect("scale(0.01)", [entry("K1", 0.75, dict(P, derivation="scale(0.01)"))], 0, "figure matches")
        expect("scale wrong", [entry("K1", 0.75, dict(P, derivation="scale(0.1)"))], 1, "do not match")
        # one-sided bands, rounded once; a YAML integer has no decimals
        Q = {"observation": "example-2020/num"}
        expect("[ratio, lower_bound] on an integer entry", [entry("B1", [4, float("inf")],
               dict(Q, derivation=["ratio(den,num)", "lower_bound"]), "model/targets.yaml")], 0, "figure matches")
        expect("[ratio, scale(0.9), lower_bound]", [entry("B2", [3.6, float("inf")],
               dict(Q, derivation=["ratio(den,num)", "scale(0.9)", "lower_bound"]), "model/targets.yaml")], 0)
        expect("upper_bound", [entry("B3", [float("-inf"), 0.46], dict(R, derivation="upper_bound"),
                                     "model/targets.yaml")], 0)
        expect("lower_bound is not upper_bound", [entry("B4", [float("-inf"), 0.46], dict(R, derivation="lower_bound"),
                                                        "model/targets.yaml")], 1, "do not match")
        expect("lower_bound refuses an interval", [entry("B5", [0.3, float("inf")], dict(R, derivation=["ci95", "lower_bound"]),
                                                         "model/targets.yaml")], 1, "takes one value")
        # standardised differences named for their formula
        A = {"observation": "example-2020/arm-a"}
        expect("d_from_means_sd", [entry("D1", 1.345, dict(A, derivation="d_from_means_sd(arm-a, arm-b)"))], 0, "figure matches")
        expect("d_from_means_sd reversed fails", [entry("D1", 1.345, dict(A, derivation="d_from_means_sd(arm-b, arm-a)"))], 1)
        expect("d_from_means_se(n 20)", [entry("D2", 0.617, dict(A, derivation="d_from_means_se(se-a, se-b, 20)"))], 0)
        expect("d_from_means_se on arms with no SE fails", [entry("D2", 0.617, dict(A, derivation="d_from_means_se(arm-a, arm-b, 20)"))],
               1, "mean or SE is missing")
        expect("d_from_means_mse reads the printed MSE", [entry("D3", 0.995, dict(A, derivation="d_from_means_mse(time-a, time-b, anova)"))], 0)
        expect("d_from_means_mse with no MSE printed fails",
               [entry("D3", 0.995, dict(A, derivation="d_from_means_mse(time-a, time-b, anova2)"))], 1, "exactly one MSE")
        expect("a derivation naming an absent observation fails",
               [entry("D4", 1.345, dict(A, derivation="d_from_means_sd(arm-a, arm-z)"))], 1, "has no observation arm-z")
        # derived_in: resolves and is checked like simulator_doc, no figure comparison unless a derivation is given
        D = dict(R, derived_in="tools/check_wiki_refs.py#def same")
        expect("derived_in, no comparison", [entry("I1", 99.0, D)], 0, "derived in reference 1")
        expect("derived_in missing text fails", [entry("I1", 99.0, dict(R, derived_in="tools/check_wiki_refs.py#no such text"))],
               1, "does not contain")
        expect("derived_in still checks the DOI", [entry("I1", 99.0, D, doi="10.9999/other")], 1, "is not the record's study DOI")
        expect("derived_in with a derivation compares", [entry("I2", 99.0, dict(D, derivation="negate", sign=S))], 1, "do not match")
        expect("derived_in may be used on a target", [entry("I3", [0, 1], D, "model/targets.yaml")], 0)
        # pooled lists: each resolves and carries the entry's DOI; no comparison
        PO = [dict(R, pooled=True), {"observation": "example-2020/neg", "pooled": True}]
        expect("pooled list", [entry("L1", [0.1, 0.9], PO, "model/targets.yaml")], 0, "pooled reference 2")
        expect("pooled list with an unresolved member fails",
               [entry("L1", [0.1, 0.9], PO + [{"observation": "example-2020/zzz", "pooled": True}], "model/targets.yaml")],
               1, "has no observation zzz")
        expect("pooled with a foreign DOI fails", [entry("L2", [0.1, 0.9], PO, "model/targets.yaml", doi="10.9999/other")],
               1, "is not the record's study DOI")
        expect("pooled refuses a derivation", [entry("L3", [0.1, 0.9], [dict(R, pooled=True, derivation="ci95")],
                                                     "model/targets.yaml")], 1, "names no derivation")
        expect("a pooled reference may name the record alone", [entry("L4", [0.1, 0.9], [{"observation": "example-2020",
               "pooled": True}], "model/targets.yaml")], 0, "pooled reference 1")
        expect("an unpooled reference may not", [entry("L5", 0.46, {"observation": "example-2020"})], 1,
               "only a pooled reference may")
        expect("a pooled list may hold a pending source", [entry("L6", [0.1, 0.9], PO + [{"pending": "ingest", "note": "x"}],
               "model/targets.yaml")], 0, "pending: ingest 1")
        expect("difference(a, b)", [entry("F1", 36.0, {"observation": "example-2020/num", "derivation": "difference(den, num)"})], 0)
        expect("ratio of a named field", [entry("F2", 0.5, {"observation": "example-2020/num", "field": "sd",
               "derivation": "ratio(arm-a, se-a)"})], 1, "a sd is missing")
        expect("entry names a list element", [entry("F3", [0.25, 4], {"observation": "example-2020/num",
               "derivation": "ratio(den, num)", "entry": "band.1"}, "model/targets.yaml")], 0, "figure matches 1")
        expect("entry list index out of range", [entry("F4", [0.25, 4], {"observation": "example-2020/num",
               "derivation": "ratio(den, num)", "entry": "band.5"}, "model/targets.yaml")], 1, "has no number")
        # a record of a source with no DOI is checked by citation: first author's surname and year in the entry
        TH = [dict(R, pooled=True), {"observation": "thesis-1999/t1", "pooled": True}]
        th = entry("T1", [0.1, 0.9], TH, "model/targets.yaml")
        th[2]["source"]["citation"] += " And Thesis 1999, ch. 4."
        expect("a no-DOI record named by author and year", [th], 0, "pooled reference 2")
        expect("a no-DOI record the entry does not name fails", [entry("T2", [0.1, 0.9], TH, "model/targets.yaml")], 1,
               "states no study DOI")
        th3 = entry("T3", [0.1, 0.9], TH, "model/targets.yaml")
        th3[2]["source"]["citation"] += " And Thesis 2001."
        expect("a no-DOI record with the wrong year fails", [th3], 1, "states no study DOI")
        mech = ("model/mechanisms.yaml", "m1", {"id": "m1", "text": f"rests on doi:{DOI}", "wiki": PO})
        expect("a mechanism takes the pooled list with no entry number", [mech], 0, "pooled reference 2")
    print("FAIL\n" + "\n".join(fails) if fails else "PASS: check_wiki_refs on a synthetic wiki (71 cases)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
