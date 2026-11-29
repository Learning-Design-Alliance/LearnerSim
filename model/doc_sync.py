"""
Keep the theory and model documents in step with the code (David, 4 Nov 2026). Each documented equation or section is
registered in page/doc-sync.json with the code it describes; this script fingerprints that code and reports every
entry whose code changed since a person or agent last checked the text against it.

Specs for the code an entry describes:
  func:<module>.<name>     a top-level function's source (ast), e.g. func:world.decay_to
  meth:<module>.<Class>.<name>
  const:<module>.<NAME>    the line(s) assigning a module constant, e.g. const:world.SP_G2
  re:<module>:<regex>      every source line matching the regex, e.g. re:world:k_tilde = np.exp

    python3 doc_sync.py --check            # stale entries (exit 1 if any), plus default-off flags no document names
    python3 doc_sync.py --stamp <doc> <anchor> [--note "what was checked"]   # after updating or confirming the text
    python3 doc_sync.py --stamp-all --note "..."   # only when every stale entry has been read against the code
    python3 doc_sync.py --list
    python3 doc_sync.py --published <doc> --note "..."   # after updating that document's published page

Published copies (David, 3 Nov 2026): page/published.json records, for each document, where it is published and how
(the model page is an Artifact published from page/model.html; the theory page is a Claude Docs doc edited through the
Docs connector to match page/theory.md), with the fingerprint of the file when the page was last brought in line.
--check also lists every document whose file changed since its page was last updated: the page is then out of date.

The model page (page/model.html) is not in this repository: it names product content and stayed with the research
record when the simulator moved here, where it is built and published. Its entries stay in page/doc-sync.json, because
an entry's staleness is a property of the code alone and the code is here: --check reads every entry against this
checkout's code whichever document it describes. What needs a document's file (the flags it names, its published copy)
is read for the documents this checkout holds, and --check says which registered document it could not read.

The record holds, per entry: doc, anchor (a row label or a section heading), specs, hash, checked_at, note.
Rules (PROCESS §14): a commit that changes documented code updates the text and stamps it in the same commit, or
records why the text is still right; a registration's result is not committed while an entry its change touches is
stale; the heartbeat runs --check.
"""
from __future__ import annotations

import ast
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECORD = HERE / "page" / "doc-sync.json"
PUBLISHED = HERE / "page" / "published.json"
DOCS = {"model": HERE / "page" / "model.html", "theory": HERE / "page" / "theory.md"}


def _src(module):
    return (HERE / f"{module}.py").read_text()


def fragment(spec):
    kind, _, rest = spec.partition(":")
    if kind == "re":
        module, _, pat = rest.partition(":")
        lines = [ln for ln in _src(module).splitlines() if re.search(pat, ln)]
        if not lines:
            raise SystemExit(f"{spec}: no line matches (the code moved or was renamed)")
        return "\n".join(lines)
    module, _, name = rest.partition(".")
    src = _src(module)
    tree = ast.parse(src)
    if kind == "func":
        nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
        if not nodes:
            raise SystemExit(f"{spec}: no such function")
        return "\n".join(ast.get_source_segment(src, n) for n in nodes)  # every definition (wrappers included)
    if kind == "meth":
        cls, _, meth = name.partition(".")
        for n in tree.body:
            if isinstance(n, ast.ClassDef) and n.name == cls:
                for m in n.body:
                    if isinstance(m, ast.FunctionDef) and m.name == meth:
                        return ast.get_source_segment(src, m)
        raise SystemExit(f"{spec}: no such method")
    if kind == "const":
        out = [ast.get_source_segment(src, n) for n in tree.body if isinstance(n, ast.Assign)
               and any(name in [e.id for e in (t.elts if isinstance(t, ast.Tuple) else [t]) if isinstance(e, ast.Name)]
                       for t in n.targets)]
        if not out:
            raise SystemExit(f"{spec}: no such constant")
        return "\n".join(out)
    raise SystemExit(f"{spec}: unknown kind")


def fingerprint(specs):
    h = hashlib.sha256()
    for s in specs:
        h.update(s.encode() + b"\0" + fragment(s).encode() + b"\0")
    return h.hexdigest()[:16]


def load():
    return json.loads(RECORD.read_text()) if RECORD.exists() else []


def save(rec):
    RECORD.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")


def present():
    """The registered documents whose file this checkout holds."""
    return {d: p for d, p in DOCS.items() if p.exists()}


def file_hash(doc):
    return hashlib.sha256(DOCS[doc].read_bytes()).hexdigest()[:16]


def load_published():
    return json.loads(PUBLISHED.read_text()) if PUBLISHED.exists() else {}


def flags_undocumented():
    """Default-off switches in world.py that no document names: fine while unregistered, a gap once adopted."""
    text = " ".join(p.read_text() for p in present().values())
    out = []
    for m in re.finditer(r"^([A-Z][A-Z0-9_]+) = 0\s*$", _src("world"), re.M):
        if m.group(1) not in text:
            out.append(m.group(1))
    return out


def main():
    a = sys.argv[1:]
    rec = load()
    note = a[a.index("--note") + 1] if "--note" in a else ""
    from zoneinfo import ZoneInfo
    today = dt.datetime.now(ZoneInfo("America/Denver")).date().isoformat()  # PROCESS 17: Denver dates
    if a and a[0] == "--list":
        for e in rec:
            print(f"{e['doc']:7} {e['anchor']:28} {e['checked_at']}  {', '.join(e['specs'])}")
        return
    if a and a[0] == "--stamp":
        doc, anchor = a[1], a[2]
        hit = [e for e in rec if e["doc"] == doc and e["anchor"] == anchor]
        if not hit:
            raise SystemExit(f"no entry {doc} / {anchor}")
        for e in hit:
            e.update(hash=fingerprint(e["specs"]), checked_at=today, note=note or e.get("note", ""))
        save(rec)
        print(f"stamped {doc} / {anchor}")
        return
    if a and a[0] == "--published":
        pub = load_published()
        doc = a[1]
        if doc not in pub:
            raise SystemExit(f"no published entry for {doc}")
        pub[doc].update(hash=file_hash(doc), updated_at=today, note=note or pub[doc].get("note", ""))
        PUBLISHED.write_text(json.dumps(pub, indent=1, ensure_ascii=False) + "\n")
        print(f"published copy of {doc} recorded as current")
        return
    if a and a[0] == "--stamp-all":
        for e in rec:
            e.update(hash=fingerprint(e["specs"]), checked_at=today, note=note or e.get("note", ""))
        save(rec)
        print(f"stamped {len(rec)} entries")
        return
    stale = [e for e in rec if fingerprint(e["specs"]) != e["hash"]]
    for e in stale:
        print(f"STALE  {e['doc']} / {e['anchor']} (checked {e['checked_at']}): code changed in {', '.join(e['specs'])}")
    pub = load_published()
    out_of_date = [d for d, e in pub.items() if d in present() and file_hash(d) != e["hash"]]
    for d in out_of_date:
        e = pub[d]
        print(f"PAGE OUT OF DATE  {d}: {DOCS[d].relative_to(HERE)} changed since its page was updated ({e['updated_at']}); "
              f"update {e['url']} ({e['how']}), then --published {d}")
    for d in sorted(set(DOCS) - set(present())):
        n = sum(e["doc"] == d for e in rec)
        print(f"NOT IN THIS REPOSITORY  {d}: {DOCS[d].relative_to(HERE)}; its {n} entries are read against the code here, "
              f"its text and published page where it is kept")
    fl = flags_undocumented()
    if fl:
        print(f"default-off flags no document in this checkout ({', '.join(present())}) names (document each when it is "
              "adopted): " + ", ".join(fl))
    print(f"{len(rec)} entries, {len(stale)} stale; {len(pub)} published pages, {len(out_of_date)} out of date")
    sys.exit(1 if stale or out_of_date else 0)


if __name__ == "__main__":
    main()
