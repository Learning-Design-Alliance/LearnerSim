#!/usr/bin/env python3
"""Check the small files contributors add: papers, open datasets, data summaries and rival rules.

  contributing/papers/<name>.yaml      a paper: reference, DOI, what it reports and where (README.md there)
  contributing/datasets/<name>.yaml    a dataset anyone can get: link, license, who is in it
  contributing/summaries/<name>.json   a summary made by steward/summarize.py
  contributing/rivals/<name>.py        a rival rule beside the model's own, with its checks

    python3 tools/check_entries.py                 every file in the four folders
    python3 tools/check_entries.py FILE ...        only these
    python3 tools/check_entries.py --no-network    skip the DOI lookup
    python3 tools/check_entries.py --rivals        also run each rival's checks (needs numpy, scipy, PyYAML, hypothesis)

Each problem is one line saying what is wrong and what to write instead. A DOI is looked up at Crossref, then DataCite:
one that belongs to a different paper fails; a registry that cannot be reached is reported and does not fail. Python 3.9
or later and PyYAML.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("This check needs PyYAML. Install it with:  python3 -m pip install pyyaml")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "steward"))
FOLDERS = {"papers": ".yaml", "datasets": ".yaml", "summaries": ".json", "rivals": ".py"}
BASE = ROOT / "contributing"
QUOTE_WORDS, QUOTE_TOTAL, OWN_WORDS, FINDINGS = 40, 100, 120, 12

PAPER = {"reference": True, "doi": False, "no_doi_reason": False, "free_copy": False, "read": True, "added_by": True,
         "findings": True, "bears_on": True}
FINDING = {"says": True, "number": True, "where": True, "who": True, "how": True, "quote": False}
READ = ("full text", "the parts I cite", "abstract only", "someone else's summary")
DATASET = {"name": True, "link": True, "owner": True, "license": True, "license_link": False, "how_to_get": True,
           "who": True, "what": True, "ai_allowed": True, "useful_for": True, "added_by": True}
GET = ("download", "sign up", "ask the owner")
AI = ("yes", "no", "not stated")


def words(s):
    return len(str(s or "").split())


def fields(d, spec, where, out):
    """Missing, empty and unknown fields, in words."""
    if not isinstance(d, dict):
        out.append(f"{where} should be a list of 'field: value' lines, as in _template.yaml")
        return False
    for k in d:
        if k not in spec:
            near = difflib.get_close_matches(str(k), spec, 1)
            out.append(f"{where}: there is no field '{k}'" + (f"; did you mean '{near[0]}'?" if near else "; take it out"))
    for k, need in spec.items():
        if need and k not in d:
            out.append(f"{where}: the field '{k}' is missing; copy it from _template.yaml")
        elif need and (d.get(k) is None or not str(d[k]).strip()):
            out.append(f"{where}: '{k}' is empty; _template.yaml says what to write")
    return True


def one_of(d, k, choices, where, out):
    v = d.get(k)
    v = {True: "yes", False: "no"}.get(v, v)  # YAML reads a bare yes or no as true or false
    if v and str(v).lower() not in [c.lower() for c in choices]:
        out.append(f"{where}: '{k}' must be one of: {', '.join(choices)}")


def link(d, k, where, out):
    v = d.get(k)
    if not v:
        return
    if not re.match(r"https?://\S+$", str(v)):
        out.append(f"{where}: '{k}' should be a web address starting with https://")
    elif re.search(r"sci-hub|libgen|library\.lol|annas-archive|z-lib", str(v), re.I):
        out.append(f"{where}: '{k}' is not a legal copy. Leave it null, or link to the publisher or a repository")


def fold(s):
    s = re.sub(r"<[^>]+>", " ", str(s))
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join(re.findall(r"[a-z0-9]+", s))


def clean_doi(doi):
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", str(doi).strip(), flags=re.I)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "reference-check/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def look_up(doi):
    """(status, record): 'found' with {title, first, years}, 'unknown' (no registry has it), or 'unreachable'."""
    q = urllib.parse.quote(doi, safe="/")
    missing = 0
    for url, read in ((f"https://api.crossref.org/works/{q}", crossref), (f"https://api.datacite.org/dois/{q}", datacite)):
        try:
            return "found", read(get(url))
        except urllib.error.HTTPError as e:
            missing += e.code == 404
        except (OSError, ValueError, KeyError, IndexError, TypeError):
            pass
    return ("unknown" if missing == 2 else "unreachable"), None


def crossref(d):
    m = d["message"]
    a = (m.get("author") or m.get("editor") or [{}])[0]
    years = {m[k]["date-parts"][0][0] for k in ("issued", "published-print", "published-online", "published") if m.get(k)}
    return {"title": " ".join([*m.get("title", []), *m.get("subtitle", [])]), "short": (m.get("title") or [""])[0],
            "first": a.get("family") or a.get("name") or "", "years": {y for y in years if y}}


def datacite(d):
    m = d["data"]["attributes"]
    a = (m.get("creators") or [{}])[0]
    t = m["titles"][0]["title"]
    return {"title": t, "short": t, "first": a.get("familyName") or a.get("name", "").split(",")[0],
            "years": {m["publicationYear"]} if m.get("publicationYear") else set()}


def same_paper(ref, rec):
    """What in the reference disagrees with the registry's record: a list of plain sentences."""
    out, r = [], fold(ref)
    title = fold(rec["short"])
    if title and title not in r:
        want, have = set(title.split()), set(r.split())
        if len(want & have) < .8 * len(want):
            out.append(f"the DOI belongs to a different title: \"{rec['short']}\"")
    if rec["first"] and fold(rec["first"]) not in r:
        out.append(f"the DOI's first author is {rec['first']}, who is not in the reference")
    m = re.search(r"\((\d{4})[a-z]?[,)]", str(ref))
    if m and rec["years"] and min(abs(int(m.group(1)) - y) for y in rec["years"]) > 1:
        out.append(f"the DOI's year is {min(rec['years'])}, not {m.group(1)}")
    return out


def check_paper(p, network, notes):
    out, d = [], yaml.safe_load(p.read_text(encoding="utf-8"))
    if not fields(d, PAPER, "the file", out):
        return out
    ref, doi = str(d.get("reference") or ""), d.get("doi")
    if ref.strip() and not re.search(r"\(\d{4}[a-z]?[,)]", ref):
        out.append("'reference' has no year in brackets, such as (2021). Write it as the paper is usually cited")
    one_of(d, "read", READ, "the file", out)
    link(d, "free_copy", "the file", out)
    if words(ref) > 120:
        out.append("'reference' is over 120 words; give the citation only, not the abstract")
    fs = d.get("findings")
    if fs and not isinstance(fs, list):
        out.append("'findings' should be a list: start each one with '- says:'")
        fs = []
    if fs and len(fs) > FINDINGS:
        out.append(f"{len(fs)} findings; {FINDINGS} at most. Keep the ones that matter to the model, so that no table is copied whole")
    quoted = 0
    for i, f in enumerate(fs or [], 1):
        where = f"finding {i}"
        if not fields(f, FINDING, where, out):
            continue
        for k in ("says", "who", "how"):
            if words(f.get(k)) > OWN_WORDS:
                out.append(f"{where}: '{k}' is over {OWN_WORDS} words; say it shorter, in your own words")
        n = words(f.get("quote"))
        quoted += n
        if n > QUOTE_WORDS:
            out.append(f"{where}: the quotation is {n} words; {QUOTE_WORDS} at most. Put the rest in your own words")
    if quoted > QUOTE_TOTAL:
        out.append(f"{quoted} quoted words in all; {QUOTE_TOTAL} at most for one paper")
    if not doi:
        if not d.get("no_doi_reason"):
            out.append("no DOI. Look at the paper's first page or search https://search.crossref.org. If it has none, write why in "
                       "'no_doi_reason'")
        return out
    doi = clean_doi(doi)
    if not re.match(r"10\.\d{4,9}/\S+$", doi):
        out.append(f"'{doi}' is not a DOI. One looks like 10.1371/journal.pone.0093594")
    elif network:
        status, rec = look_up(doi)
        if status == "unreachable":
            notes.append(f"{p.name}: Crossref could not be reached, so the DOI was not checked. The checks on GitHub will try again")
        elif status == "unknown":
            out.append(f"no registry knows the DOI {doi}. Check it for a typing mistake")
        else:
            out += same_paper(ref, rec)
    return out


def check_dataset(p, network, notes):
    out, d = [], yaml.safe_load(p.read_text(encoding="utf-8"))
    if fields(d, DATASET, "the file", out):
        one_of(d, "how_to_get", GET, "the file", out)
        one_of(d, "ai_allowed", AI, "the file", out)
        link(d, "link", "the file", out)
        link(d, "license_link", "the file", out)
        lic = str(d.get("license") or "").strip().lower()
        if lic and lic != "not stated" and not d.get("license_link"):
            out.append("'license_link' is empty: give the page that states the license, so that anyone can check it")
        if lic == "not stated":
            notes.append(f"{p.name}: no license is stated, so nobody may use the data yet. The file is still useful: we can ask the owner")
        for k in ("who", "what", "useful_for"):
            if words(d.get(k)) > OWN_WORDS:
                out.append(f"'{k}' is over {OWN_WORDS} words; a sentence or two is enough. Never paste rows of data")
    return out


def check_summary(p, network, notes):
    import summarize
    return summarize.problems(json.loads(p.read_text(encoding="utf-8")))


def check_rival(p, network, notes):
    import ast
    out, src = [], p.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        return [f"line {e.lineno}: Python cannot read this line ({e.msg})"]
    names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    about = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
            names.add(n.targets[0].id)
            if n.targets[0].id == "ABOUT":
                try:
                    about = ast.literal_eval(n.value)
                except ValueError:
                    out.append("ABOUT should hold plain text only")
    for need, what in (("ABOUT", "who added it and which mechanism it is about"), ("OFF", "the setting that gives the model's own rule"),
                       ("current", "the model's rule"), ("rival", "your rule"),
                       ("test_off_is_exactly_the_current_rule", "the check that your rule, off, is the model's")):
        if need not in names:
            out.append(f"'{need}' is missing ({what}); copy it from example_lasting_memory.py")
    if not (ast.get_docstring(tree) or "").strip():
        out.append("the file does not start with a description. Say the idea in plain words, where it comes from, and what would tell "
                   "the two rules apart")
    if about:
        for k in ("name", "mechanism", "replaces", "added_by"):
            if not str(about.get(k) or "").strip():
                out.append(f"ABOUT: '{k}' is empty")
        ids = {e["id"] for e in yaml.safe_load((ROOT / "model" / "plain_names.yaml").read_text(encoding="utf-8"))["entries"]
               if e["kind"] == "mechanism"}
        if about.get("mechanism") and about["mechanism"] not in ids:
            near = difflib.get_close_matches(about["mechanism"], ids, 1)
            out.append(f"ABOUT: no mechanism is called '{about['mechanism']}'" + (f"; did you mean '{near[0]}'?" if near else "")
                       + ". The list is in contributing/rivals/README.md")
    return out


CHECK = {"papers": check_paper, "datasets": check_dataset, "summaries": check_summary, "rivals": check_rival}


def run_rival(p):
    env = dict(os.environ, OMP_NUM_THREADS="1", OVERRIDE="")
    try:
        r = subprocess.run([sys.executable, str(p)], cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return ["it ran for over two minutes; use fewer or smaller cases"]
    if r.returncode == 0:
        return []
    err = r.stderr.strip().splitlines()
    m = re.search(r"No module named '(\w+)'", r.stderr)
    if m:
        return [f"it needs '{m.group(1)}'. Install the versions the model uses:  python3 -m pip install -r model/requirements.txt "
                f"-r checks/requirements-spec.txt"]
    failed = re.findall(r"in (test_\w+)", r.stderr)
    case = re.findall(r"^\s+(\w+=[^,\n]+),", r.stderr, re.M)
    return [f"the check '{failed[0][5:].replace('_', ' ')}' does not hold" + (f"; an input that breaks it: {', '.join(case)}" if case else "")
            if failed else "it stopped with an error: " + (err[-1] if err else f"exit code {r.returncode}")]


def files_of(folder):
    return [p for p in sorted((BASE / folder).glob("*")) if p.name != "README.md" and not p.name.startswith(("_", "."))]


def check(path, network=True, rivals=False, notes=None):
    """The problems of one file, as plain sentences."""
    notes = [] if notes is None else notes
    p = Path(path).resolve()
    folder = p.parent.name
    if p.suffix != FOLDERS[folder]:
        return [f"this folder holds {FOLDERS[folder]} files only. A PDF, a picture, a spreadsheet or a data file must not be added here; "
                f"README.md in the folder says what may be"]
    out = []
    if not re.match(r"[a-z0-9]+([-_][a-z0-9]+)*$", p.stem):
        out.append("use only small letters, digits and hyphens in the file's name, such as rivera-2021.yaml")
    try:
        out += CHECK[folder](p, network, notes)
    except yaml.YAMLError as e:
        at = getattr(e, "problem_mark", None)
        out.append(f"line {at.line + 1 if at else '?'} cannot be read. The usual cause is a colon followed by a space inside a value: put "
                   f"the whole value in double quotes")
    except ValueError as e:
        out.append(f"the file cannot be read ({e})")
    if rivals and folder == "rivals" and not out:
        out += run_rival(p)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--no-network", action="store_true")
    ap.add_argument("--rivals", action="store_true")
    a = ap.parse_args()
    paths = [Path(f).resolve() for f in a.files] or [p for f in FOLDERS for p in files_of(f)]
    notes, bad = [], 0
    for p in paths:
        if p.parent.parent != BASE.resolve() or p.parent.name not in FOLDERS or not p.is_file():
            print(f"{p}: not a file in contributing/{{{', '.join(FOLDERS)}}}/")
            bad += 1
            continue
        found = check(p, not a.no_network, a.rivals, notes)
        print(f"{'NEEDS WORK' if found else 'ok        '}  {p.relative_to(ROOT.resolve())}")
        for x in found:
            print(f"    - {x}")
        bad += bool(found)
    for n in notes:
        print(f"note: {n}")
    print(f"{len(paths)} file(s), {bad} need work")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
