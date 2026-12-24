"""
The evidence claims and principles pass their checker, and the checker's rules on a claim's direction can fail (#624).

model/ontology/check.py is run whole, with --strict; then each fault below is planted in a copy of claims.yaml or
principles.yaml held in memory, and must be reported. No simulation.

    python3 checks/test_ontology.py
"""
import copy
import importlib.util
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ONT = ROOT / "model" / "ontology"
spec = importlib.util.spec_from_file_location("ontology_check", ONT / "check.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

Y = yaml.safe_load(C.CLAIMS.read_text())
P = yaml.safe_load(C.PRINCIPLES.read_text())
REVERSAL = "expertise-reversal-kalyuga-2003"


def claim_errors(edit) -> list:
    y = copy.deepcopy(Y)
    edit(next(c for c in y["claims"] if c["id"] == REVERSAL))
    return C.check_shape(y)[0]


def principle_errors(edit, tmp) -> list:
    p = copy.deepcopy(P)
    edit(next(q for q in p["principles"] if q["id"] == "worked-examples-for-novices"))
    tmp.write_text(yaml.safe_dump(p))
    old, C.PRINCIPLES = C.PRINCIPLES, tmp
    try:
        return C.check_principles(Y)
    finally:
        C.PRINCIPLES = old


def test_files_pass():
    r = subprocess.run([sys.executable, str(ONT / "check.py"), "--strict"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_reversal_is_an_interaction_by_expertise():
    x = next(c for c in Y["claims"] if c["id"] == REVERSAL)["X"]
    assert (x["effect"], x["moderator"]) == ("interaction", "expertise") and x["direction"].startswith("-")


def test_claim_faults_are_refused():
    faults = {
        "no X.moderator is named": lambda c: c["X"].pop("moderator"),
        "X.effect is not interaction": lambda c: c["X"].pop("effect"),
        "is not one of main, interaction": lambda c: c["X"].update(effect="moderated"),
        "does not start with +, - or 0": lambda c: c["X"].update(direction="(a file not in this repository)"),
        "expectation '?' is not one of": lambda c: c["used_by"][0].update(expectation="?"),
    }
    for message, edit in faults.items():
        errs = claim_errors(edit)
        assert any(message in e for e in errs), (message, errs)


def test_stale_status_is_refused(tmp):
    errs = principle_errors(lambda p: p["side_effects"][0].update(status="rests on an unchecked claim"), tmp)
    assert any("every claim it names is checked" in e for e in errs), errs
    errs = principle_errors(lambda p: p.update(qualification="reverses with expertise (Kalyuga et al. 2003, not checked)"), tmp)
    assert any("the qualification calls a source unchecked" in e for e in errs), errs
    assert principle_errors(lambda p: None, tmp) == []


if __name__ == "__main__":
    import tempfile
    test_files_pass()
    test_reversal_is_an_interaction_by_expertise()
    test_claim_faults_are_refused()
    with tempfile.TemporaryDirectory() as d:
        test_stale_status_is_refused(Path(d) / "principles.yaml")
    print("OK: the ontology passes its checker, and seven planted faults are refused")
