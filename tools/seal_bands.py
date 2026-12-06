#!/usr/bin/env python3
"""No held-out statistic's band or target value in a band or target structure (D0068; the set is checks/sealed-keys.json).

A band or target structure is:
  - in Python, a dict written at module level (or nested in one) with a held-out statistic's name as a key and a
    constant holding a number as its value: BANDS, CORRECTED, a scorer's registered bands, a staged correction;
  - in the band registry (model/targets*.yaml, model/target-ages*.json, checks/fast-targets.yaml,
    checks/fast-targets-sd.json, checks/plants.yaml, checks/reference/*.json), a record or mapping entry for a held-out
    statistic with a number in any field.
  - an ablation z of a held-out statistic (D0069): in a JSON output, an entry "<arm>|<statistic>" of its `z` map holding
    a number (model/out/discrimination-v2/result-fixed.json); in a text trace under model/out, a row
    "<statistic>  a -> b (z SD)" whose z is written (model/out/NOCHUNKS-R5.txt). The z is how far switching a
    mechanism off moves the statistic, in base seed SDs: it is computed from the statistic's simulated values.
Every such entry left this repository on 6 Dec 2026 for a private file the programme keeps (model/sealed_bands.py says
how it is read back). --check fails on any entry found, with no baseline: the count is zero and stays zero. It prints
the path, the line and the name, never a value.

    python3 tools/seal_bands.py --check                    # CI (contributor checks)
    python3 tools/seal_bands.py --extract --private PATH   # move every such entry to PATH (a file outside the
                                                           # repository); prints counts only. Run once when the
                                                           # held-out set grows, then commit what it changed.
    python3 tools/seal_bands.py --self-test

--extract rewrites each Python dict as `_SB.restore("<site>", {...})` with the held-out entries (and the comment lines
directly above each, where they hold a number) cut out, and each registry record as its stub (sealed_bands.stub: its
name, role and every field holding no number, with `sealed_fields` naming the rest). A z map's held-out entries become
null (site "<file>:z"); a trace row's z and direction become "[sealed]" (site "<file>", the signed z per statistic).
PATH gets the entries and their order, so that with LEARNERSIM_SEALED_BANDS=PATH every structure reads exactly as it
did before. A z site already in PATH is updated in place (a re-run of the ablations writes its z here first).
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks"))
sys.path.insert(0, str(ROOT / "model"))
import sealed_bands as SB  # noqa: E402
import sealed_keys as SK  # noqa: E402

OK_NAMES = {"np", "numpy", "math", "float", "INF", "inf", "nan"}
OK_CALLS = {"float", "math.log", "math.sqrt", "np.log", "np.sqrt"}
YAML_RECORDS = re.compile(r"^model/targets(-\d+)?\.yaml$")
JSON_MAPS = re.compile(r"^model/target-ages[^/]*\.json$")
OTHER_REGISTRY = re.compile(r"^checks/(fast-targets\.yaml|fast-targets-sd\.json|plants\.yaml|reference/[^/]+\.json)$")
IMPORT = "import sealed_bands as _SB  # held-out bands are read from a private file (D0068)\n"


def tracked(root: Path = ROOT) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [f for f in out.decode().split("\0") if f]


def _constlike(v: ast.AST) -> bool:
    for x in ast.walk(v):
        if isinstance(x, ast.Name) and x.id not in OK_NAMES:
            return False
        if isinstance(x, (ast.Lambda, ast.Subscript, ast.Compare, ast.BoolOp, ast.ListComp, ast.GeneratorExp,
                          ast.DictComp, ast.SetComp, ast.JoinedStr, ast.IfExp, ast.Starred)):
            return False
        if isinstance(x, ast.Call) and ast.unparse(x.func) not in OK_CALLS:
            return False
    return True


INF_SRC = {"np.inf", "numpy.inf", "math.inf", "INF", "inf", 'float("inf")', "float('inf')", 'float("-inf")',
           "float('-inf')"}


def _is_num(x: ast.AST) -> bool:
    if isinstance(x, ast.UnaryOp):
        x = x.operand
    return ((isinstance(x, ast.Constant) and isinstance(x.value, (int, float)) and not isinstance(x.value, bool))
            or ast.unparse(x) in INF_SRC)


def kind(v: ast.AST) -> str | None:
    """'band' (the entry leaves: a float or an infinity anywhere in it; no held-out band is written in integers alone),
    'prose' (its strings hold a number, masked where it stands), or None (integers only, such as a grade or a cycle:
    left as it is)."""
    for x in ast.walk(v):
        if isinstance(x, ast.Constant) and isinstance(x.value, float):
            return "band"
        if ast.unparse(x) in INF_SRC:
            return "band"
    for x in ast.walk(v):
        if isinstance(x, ast.Constant) and isinstance(x.value, str) and SB.holds_number(x.value):
            return "prose"
    return None


MASK = "N"  # a number held out of a note (D0068)


def mask(text: str) -> str:
    return SB.NUM.sub(MASK, text)


def py_sites(src: str, sealed=None):
    """[(dict node, site suffix, [(key node, value node)])] for every dict in a module-level statement holding a
    held-out entry whose value is a constant with a number."""
    sealed = sealed or SK.is_sealed
    tree = ast.parse(src)
    out = []
    for st in tree.body:
        if not isinstance(st, (ast.Assign, ast.AnnAssign)):
            continue
        tg = st.targets[0] if isinstance(st, ast.Assign) else st.target
        name = ast.unparse(tg)

        def walk(node, path):
            if isinstance(node, ast.Dict):
                hits = []
                for k, v in zip(node.keys, node.values):
                    if (isinstance(k, ast.Constant) and isinstance(k.value, str) and sealed(k.value) and _constlike(v)
                            and kind(v)):
                        hits.append((k, v))
                if hits:
                    out.append((node, path, hits))
                for k, v in zip(node.keys, node.values):
                    if any(v is h[1] for h in hits):
                        continue
                    kk = k.value if isinstance(k, ast.Constant) else ast.unparse(k) if k is not None else "**"
                    walk(v, path + [str(kk)])
            elif isinstance(node, (ast.List, ast.Tuple, ast.Set)):
                for i, e in enumerate(node.elts):
                    walk(e, path + [f"[{i}]"])
            elif isinstance(node, ast.Call):
                for i, e in enumerate(node.args):
                    walk(e, path + [f"({i})"])
                for kw in node.keywords:
                    walk(kw.value, path + [f"({kw.arg})"])
        walk(st.value, [name])
    return out


def _offsets(src: str):
    """(line, UTF-8 column) as ast gives them -> an offset into src."""
    lines = src.splitlines(keepends=True) + [""]
    starts, pos = [], 0
    for ln in lines:
        starts.append(pos)
        pos += len(ln)
    return lambda line, col: starts[line - 1] + len(lines[line - 1].encode()[:col].decode())


def extract_py(path: str, src: str):
    """(new source, {site: private}) with every held-out constant entry cut out of its dict."""
    sites = py_sites(src)
    if not sites:
        return src, {}
    off = _offsets(src)
    edits, private, used = [], {}, set()
    first_stmt_line = None
    tree = ast.parse(src)
    for node, path, hits in sites:
        if any(not (isinstance(k, ast.Constant) and isinstance(k.value, str)) for k in node.keys):
            raise SystemExit(f"{path}: a dict with a non-string key holds a held-out entry; move it by hand")
        sid = f"{FILE[0]}:{'/'.join(path)}"
        n = 2
        while sid in used:
            sid = f"{FILE[0]}:{'/'.join(path)}#{n}"
            n += 1
        used.add(sid)
        rec = {"order": [k.value for k in node.keys], "py": {}, "comments": {}}
        for k, v in hits:
            s = off(k.lineno, k.col_offset)
            e = off(v.end_lineno, v.end_col_offset)
            rec["py"][k.value] = src[off(v.lineno, v.col_offset):e]
            if kind(v) == "prose":  # the entry stays, each number in its strings masked where it stands
                for x in ast.walk(v):
                    if isinstance(x, ast.Constant) and isinstance(x.value, str) and SB.holds_number(x.value):
                        a, b = off(x.lineno, x.col_offset), off(x.end_lineno, x.end_col_offset)
                        edits.append((a, b, "\x00" + mask(src[a:b])))
                continue
            # comment lines directly above the key, inside the dict, that hold a number
            lines = src.splitlines(keepends=True)
            ls = off(k.lineno, 0)
            if src[ls:s].strip() == "":
                j = k.lineno - 1
                cstart = ls
                while j >= 1 and lines[j - 1].strip().startswith("#") and j > node.lineno:
                    j -= 1
                block = "".join(lines[j:k.lineno - 1])
                if block and SB.holds_number(block):
                    rec["comments"][k.value] = block
                    cstart = off(j + 1, 0)
                s_cut = cstart
            else:
                s_cut = s
            # through the comma after the value, and a comment closing the line
            m = re.match(r"[ \t]*,?[ \t]*(#[^\n]*)?", src[e:])
            e_cut = e + m.end()
            if m.group(1):
                rec["comments"][k.value] = rec["comments"].get(k.value, "") + m.group(1)
            if "," not in src[e:e_cut]:  # the last entry: take the comma before it
                b = s_cut
                while b > 0 and src[b - 1] in " \t\n":
                    b -= 1
                if b > 0 and src[b - 1] == ",":
                    s_cut = b - 1
            # a line left empty goes with it
            if src[s_cut - (s_cut - src.rfind("\n", 0, s_cut) - 1):s_cut].strip() == "" and src[e_cut:e_cut + 1] == "\n":
                s_cut = src.rfind("\n", 0, s_cut) + 1
                e_cut += 1
            edits.append((s_cut, e_cut, ""))
        if not rec["comments"]:
            del rec["comments"]
        private[sid] = rec
        d0, d1 = off(node.lineno, node.col_offset), off(node.end_lineno, node.end_col_offset)
        edits.append((d0, d0, f'_SB.restore("{sid}", '))
        edits.append((d1, d1, ")"))
        for st in tree.body:
            if st.lineno <= node.lineno <= st.end_lineno:
                first_stmt_line = st.lineno if first_stmt_line is None else min(first_stmt_line, st.lineno)
    # removals merged where they overlap (two neighbours share a comma), then applied with the insertions from the end
    subs = [(s, e, r[1:]) for s, e, r in edits if r.startswith("\x00")]
    edits = [x for x in edits if not x[2].startswith("\x00")]
    cuts = sorted((s, e) for s, e, r in edits if not r)
    merged = []
    for s, e in cuts:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    ins = [(s, s, r) for s, e, r in edits if r]
    for s, _, _ in ins:
        assert not any(a < s < b for a, b in merged), "an insertion inside a removed entry"
    allx = [(s, e, "") for s, e in merged] + ins + subs
    allx.sort(key=lambda x: (x[0], 0 if x[2] == ")" else 1), reverse=True)
    out = src
    for s, e, r in allx:
        out = out[:s] + r + out[e:]
    if "import sealed_bands as _SB" not in out:
        lines = out.splitlines(keepends=True)
        lines.insert(first_stmt_line - 1, IMPORT)
        out = "".join(lines)
    ast.parse(out)
    return out, private


FILE = [""]  # the repository path of the file extract_py is reading (the site's prefix)


def extract_yaml_records(path: str, text: str):
    """The registry part with each held-out record's block replaced by its stub, written as the registry writes."""
    import yaml
    doc = yaml.safe_load(text)
    blocks = re.split(r"(?m)^(?=- key: )", text)
    head, body = blocks[0], blocks[1:]
    assert len(body) == len(doc["entries"]), f"{path}: {len(body)} blocks for {len(doc['entries'])} entries"
    private, out = {}, [head]
    for blk, e in zip(body, doc["entries"]):
        if SK.is_sealed(e["key"]) and SB.STUB not in e:
            st = SB.stub(e)
            if SB.STUB in st:
                private[e["key"]] = {"order": list(e), "fields": {f: e[f] for f in st[SB.STUB]}}
                txt = yaml.safe_dump([st], sort_keys=False, allow_unicode=True, width=120)
                tail = blk[len(blk.rstrip("\n")):]
                out.append(txt.rstrip("\n") + (tail if tail else "\n"))
                continue
        out.append(blk)
    new = "".join(out)
    assert [x["key"] for x in yaml.safe_load(new)["entries"]] == [x["key"] for x in doc["entries"]]
    return new, private


def extract_json_map(path: str, text: str):
    d = json.loads(text)
    fmt = next(((ind, ea) for ind in (None, 1, 2, 4) for ea in (False, True)
                if json.dumps(d, indent=ind, ensure_ascii=ea).rstrip("\n") == text.rstrip("\n")), None)
    if fmt is None:
        raise SystemExit(f"{path}: not written as json.dumps writes it; move its entries by hand")
    indent, ensure_ascii = fmt
    private, out = {}, {}
    for k, v in d.items():
        if SK.is_sealed(k) and isinstance(v, dict) and SB.STUB not in v:
            st = SB.stub(v, keep=())
            if SB.STUB in st:
                private[k] = {"order": list(v), "fields": {f: v[f] for f in st[SB.STUB]}}
                out[k] = st
                continue
        out[k] = v
    new = json.dumps(out, indent=indent, ensure_ascii=ensure_ascii) + ("\n" if text.endswith("\n") else "")
    return new, private


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def zmap_hits(d) -> list:
    """The held-out entries of a JSON output's ablation z map ({"z": {"<arm>|<statistic>": z}}) that hold a number."""
    z = d.get("z") if isinstance(d, dict) else None
    if not isinstance(z, dict):
        return []
    return [k for k, v in z.items() if isinstance(k, str) and "|" in k and SK.is_sealed(k.split("|", 1)[1]) and _num(v)]


def extract_zmap(path: str, text: str):
    """(new text, {site: private}): the z map's held-out entries written null, their z kept in the private file."""
    d = json.loads(text)
    hits = zmap_hits(d)
    if not hits:
        return text, {}
    fmt = next(((ind, ea) for ind in (None, 1, 2, 4) for ea in (False, True)
                if json.dumps(d, indent=ind, ensure_ascii=ea).rstrip("\n") == text.rstrip("\n")), None)
    if fmt is None:
        raise SystemExit(f"{path}: not written as json.dumps writes it; move its z entries by hand")
    priv = {"order": list(d["z"]), "json": {k: d["z"][k] for k in hits}}
    for k in hits:
        d["z"][k] = None
    new = json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + ("\n" if text.endswith("\n") else "")
    return new, {f"{path}:z": priv}


# A trace row: "<statistic>  a -> b (z SD)" with an optional direction (model/subsystems.py nochunks_z reads it).
TRACE_ROW = re.compile(r"^(\s+(\S+)\s+\S+ -> \S+ \()([\d.]+) SD\)(?: (up|down))?(.*)$")
TRACE_FILES = re.compile(r"^model/out/[^/]+\.txt$")
Z_MOVED = 3.0  # the registry's "moved" (model/mechanisms_registry.py moved_by; discrimination_v2.py Z)


def extract_trace(path: str, text: str):
    """(new text, {site: private}): each held-out row's z and direction written [sealed], the signed z kept."""
    lines = text.split("\n")
    order, priv = [], {}
    for i, ln in enumerate(lines):
        m = TRACE_ROW.match(ln)
        if not m:
            continue
        order.append(m.group(2))
        if not SK.is_sealed(m.group(2)):
            continue
        z = float(m.group(3))
        if m.group(4):
            sign = 1 if m.group(4) == "up" else -1
        else:
            ab = re.match(r"\s+\S+\s+(\S+) -> (\S+) \(", ln)
            sign = 1 if float(ab.group(2)) >= float(ab.group(1)) else -1
        priv[m.group(2)] = sign * z
        # "moved" (|z| >= 3) stays public, as the z map's `moved` lists do: the mechanism registry counts it
        lines[i] = m.group(1) + "[sealed] SD)" + (" moved" if z >= Z_MOVED else "") + m.group(5)
    if not priv:
        return text, {}
    return "\n".join(lines), {path: {"order": order, "json": priv}}


def scan_text(path: str, text: str) -> list:
    """[(line, name)] of held-out band or target entries in a band or target structure."""
    hits = []
    if path.endswith(".json") and '"z"' in text and "|" in text:
        try:
            hits += [(0, f"{k} (ablation z)") for k in zmap_hits(json.loads(text))]
        except ValueError:
            pass
    if TRACE_FILES.match(path):
        for ln, line in enumerate(text.splitlines(), 1):
            m = TRACE_ROW.match(line)
            if m and SK.is_sealed(m.group(2)):
                hits.append((ln, f"{m.group(2)} (ablation z)"))
    if path.endswith(".py"):
        try:
            for node, p, hs in py_sites(text):
                hits += [(k.lineno, k.value) for k, _ in hs]
        except SyntaxError:
            pass
    elif YAML_RECORDS.match(path) or JSON_MAPS.match(path) or OTHER_REGISTRY.match(path):
        import yaml
        try:
            doc = json.loads(text) if path.endswith(".json") else yaml.safe_load(text)
        except Exception:  # noqa: BLE001
            return [(0, "unparseable registry file")]
        found = set()

        def walk(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if isinstance(k, str) and SK.is_sealed(k) and SB.holds_number(v):
                        found.add(k)
                    else:
                        walk(v)
                for f in ("key", "name", "stat", "statistic", "target"):
                    nm = x.get(f)
                    if isinstance(nm, str) and SK.is_sealed(nm):
                        if SB.holds_number({a: b for a, b in x.items() if a != f}):
                            found.add(nm)
            elif isinstance(x, list):
                for y in x:
                    walk(y)
        walk(doc)
        hits += [(0, k) for k in sorted(found)]
    return hits


def check(root: Path = ROOT) -> int:
    bad = 0
    for f in tracked(root):
        if not (f.endswith((".py", ".yaml", ".yml", ".json")) or TRACE_FILES.match(f)):
            continue
        try:
            t = (root / f).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for ln, k in scan_text(f, t):
            bad += 1
            print(f"SEALED BAND {f}:{ln or 'structure'}: held-out statistic {k} in a band or target structure")
    print(f"seal_bands --check: {bad} held-out band or target entr{'y' if bad == 1 else 'ies'}"
          + (" -- move them to the private file (tools/seal_bands.py --extract; D0068)" if bad else ""))
    return 1 if bad else 0


def extract(private_path: Path, root: Path = ROOT) -> int:
    priv = {"about": "Held-out statistics' bands, target values and registry records, moved out of LearnerSim "
                     "(D0068) by tools/seal_bands.py --extract. Read only through model/sealed_bands.py with "
                     "LEARNERSIM_SEALED_BANDS set. Never commit this file to a public repository.",
            "sites": {}}
    if private_path.exists():
        priv = json.loads(private_path.read_text())
    n_files = n_entries = 0
    writes = []
    for f in tracked(root):
        p = root / f
        if f.endswith(".py"):
            src = p.read_text(encoding="utf-8")
            FILE[0] = f
            try:
                ast.parse(src)
            except SyntaxError:
                continue
            new, pv = extract_py(f, src)  # a rewrite that does not parse raises here, before anything is written
        elif YAML_RECORDS.match(f):
            new, recs = extract_yaml_records(f, p.read_text(encoding="utf-8"))
            pv = {f"{f}:entries": {"records": recs}} if recs else {}
        elif JSON_MAPS.match(f):
            new, recs = extract_json_map(f, p.read_text(encoding="utf-8"))
            pv = {f: {"records": recs}} if recs else {}
        elif f.endswith(".json"):
            t = p.read_text(encoding="utf-8")
            if '"z"' not in t or "|" not in t:
                continue
            try:
                new, pv = extract_zmap(f, t)
            except ValueError:
                continue
        elif TRACE_FILES.match(f):
            new, pv = extract_trace(f, p.read_text(encoding="utf-8"))
        else:
            continue
        if not pv:
            continue
        for sid, rec in pv.items():
            if sid in priv["sites"] and "records" in rec:
                priv["sites"][sid]["records"].update(rec["records"])
            elif sid in priv["sites"] and "json" in rec and "py" not in priv["sites"][sid]:
                priv["sites"][sid]["json"].update(rec["json"])  # a z site: the new run's z replace the old
                priv["sites"][sid]["order"] = rec["order"]
            elif sid in priv["sites"]:
                raise SystemExit(f"{sid}: already in the private file; give the dict a new site by hand")
            else:
                priv["sites"][sid] = rec
            n_entries += len(rec.get("py", rec.get("records", rec.get("json", {}))))
        writes.append((p, new))
        n_files += 1
    # the private file first: a run stopped part-way never leaves an entry in neither place
    private_path.write_text(json.dumps(priv, indent=1, ensure_ascii=False) + "\n")
    for p, new in writes:
        p.write_text(new, encoding="utf-8")
    print(f"seal_bands --extract: {n_entries} held-out entries from {n_files} files moved to the private file")
    return 0


def _restore_call(tree, sid):
    """The dict of the `_SB.restore("<sid>", {...})` call in a module."""
    for x in ast.walk(tree):
        if (isinstance(x, ast.Call) and ast.unparse(x.func) == "_SB.restore" and len(x.args) == 2
                and isinstance(x.args[0], ast.Constant) and x.args[0].value == sid and isinstance(x.args[1], ast.Dict)):
            return x.args[1]
    return None


def unseal_py(src: str, sid: str, rec: dict, key: str) -> str:
    """The module source with `key`'s entry written back into its dict, where it stood among the public entries."""
    tree = ast.parse(src)
    node = _restore_call(tree, sid)
    if node is None:
        raise SystemExit(f"{sid}: no _SB.restore call for this site in the source")
    off = _offsets(src)
    keys = [k.value if isinstance(k, ast.Constant) else None for k in node.keys]
    if key in keys:  # a note whose numbers were masked where it stands: its original text back
        v = node.values[keys.index(key)]
        a, b = off(v.lineno, v.col_offset), off(v.end_lineno, v.end_col_offset)
        return src[:a] + rec["py"][key] + src[b:]
    order = rec["order"]
    before = [k for k in order[:order.index(key)] if k in keys]
    com = rec.get("comments", {}).get(key, "")
    above, trailing = (com.rsplit("\n", 1) if "\n" in com else ("", com))
    above = above + "\n" if above else ""
    entry = f'{json.dumps(key)}: {rec["py"][key]}'
    multiline = node.end_lineno > node.lineno and len(node.keys) > 0
    tr = ("  " + trailing.strip()) if trailing.strip() else ""
    if before:
        j = keys.index(before[-1])
        e = off(node.values[j].end_lineno, node.values[j].end_col_offset)
        m = re.match(r"([ \t]*,)?[ \t]*(#[^\n]*)?", src[e:])
        comma = m.group(1) is not None
        if multiline:
            k0 = node.keys[j]
            ls = src[off(k0.lineno, 0):off(k0.lineno, k0.col_offset)]
            # the key's own column when it opens its line; else the line's indent when the line holds entries only
            indent = ls if ls.strip() == "" else (re.match(r"[ \t]*", ls).group(0)
                                                  if ls.lstrip().startswith(("'", '"')) else " " * k0.col_offset)
            lines = "".join(indent + ln.lstrip() + "\n" for ln in above.splitlines())
            at = e + m.end()  # the end of the previous entry's line content
            text = "\n" + lines + indent + entry + ("," if comma else "") + tr
            return src[:e] + ("" if comma else ",") + src[e:at] + text + src[at:]
        if comma:
            at = e + len(m.group(1))
            return src[:at] + " " + entry + "," + src[at:]
        return src[:e] + ", " + entry + src[e:]
    d0 = off(node.lineno, node.col_offset) + 1  # after "{"
    if multiline and node.keys:
        k0 = node.keys[0]
        if k0.lineno > node.lineno:
            indent = " " * k0.col_offset
            lines = "".join(indent + ln.lstrip() + "\n" for ln in above.splitlines())
            at = off(k0.lineno, 0)
            # comment lines directly above the first key stay with it
            return src[:at] + lines + indent + entry + "," + (("  " + trailing.strip()) if trailing.strip() else "") \
                + "\n" + src[at:]
    if not node.keys and node.end_lineno > node.lineno:  # an empty dict written over two lines: {\n}
        return src[:d0] + "\n    " + entry + "," + tr + src[d0:]
    return src[:d0] + entry + (", " if node.keys else "") + src[d0:]


def unseal(key: str, private_path: Path, literals: list, root: Path = ROOT) -> int:
    """Write a statistic that is no longer held out back where it stood (its band, target value, registry records and
    the named literals), and take it out of the private file. Run with the statistic already gone from
    checks/sealed-keys.json. Prints counts and sites, never a value."""
    if SK.is_sealed(key):
        raise SystemExit(f"{key} is still in checks/sealed-keys.json: export the new set first")
    priv = json.loads(private_path.read_text())
    writes, n = {}, 0
    for sid, s in priv["sites"].items():
        f = sid.split(":", 1)[0]
        if key in s.get("py", {}):
            src = writes.get(f) or (root / f).read_text(encoding="utf-8")
            writes[f] = unseal_py(src, sid, s, key)
            ast.parse(writes[f])
            n += 1
        elif key in s.get("records", {}):
            text = writes.get(f) or (root / f).read_text(encoding="utf-8")
            if YAML_RECORDS.match(f):
                import yaml
                blocks = re.split(r"(?m)^(?=- key: )", text)
                doc = yaml.safe_load(text)
                idx = [e["key"] for e in doc["entries"]].index(key)
                blk = blocks[1 + idx]
                full = SB._restore_one(doc["entries"][idx], s["records"][key])
                tail = blk[len(blk.rstrip("\n")):]
                blocks[1 + idx] = yaml.safe_dump([full], sort_keys=False, allow_unicode=True, width=120).rstrip("\n") \
                    + (tail if tail else "\n")
                writes[f] = "".join(blocks)
                if yaml.safe_load(writes[f])["entries"][idx] != full:
                    raise SystemExit(f"{sid}: the record does not parse back as restored")
            elif JSON_MAPS.match(f):
                d = json.loads(text)
                fmt = next(((ind, ea) for ind in (None, 1, 2, 4) for ea in (False, True)
                            if json.dumps(d, indent=ind, ensure_ascii=ea).rstrip("\n") == text.rstrip("\n")))
                d[key] = SB._restore_one(d[key], s["records"][key])
                writes[f] = json.dumps(d, indent=fmt[0], ensure_ascii=fmt[1]) + ("\n" if text.endswith("\n") else "")
            else:
                raise SystemExit(f"{sid}: a record site of a kind --unseal does not write")
            n += 1
        elif key in s.get("json", {}):
            raise SystemExit(f"{sid}: a z site; write the z back by re-running its ablations")
    for lit in literals:
        f = lit.split("@", 1)[0]
        src = writes.get(f) or (root / f).read_text(encoding="utf-8")
        call = f'_SB.lit("{lit}")'
        if src.count(call) != 1:
            raise SystemExit(f"{lit}: found {src.count(call)} times in {f}")
        writes[f] = src.replace(call, priv["literals"][lit])
        ast.parse(writes[f])
        n += 1
    # the private file first: a run stopped part-way leaves the entry in both places, never in neither
    for sid, s in priv["sites"].items():
        for part in ("py", "records", "comments"):
            s.get(part, {}).pop(key, None)
    for lit in literals:
        priv["literals"].pop(lit)
    private_path.write_text(json.dumps(priv, indent=1, ensure_ascii=False) + "\n")
    for f, t in writes.items():
        (root / f).write_text(t, encoding="utf-8")
    print(f"seal_bands --unseal {key}: {n} entries written back to {len(writes)} files and taken out of the private file")
    return 0


def self_test() -> int:
    import tempfile
    import os
    fails = []
    with tempfile.TemporaryDirectory() as td:
        sf = Path(td) / "sealed-keys.json"
        sf.write_text(json.dumps({"names": ["FK1_d", "FK2_r"], "families": ["FKF_"]}))
        sealed = lambda n: SK.is_sealed(n, sf)  # noqa: E731
        src = ('import math as np\n'
               'BANDS = {"FIT_r": (0.1, 0.5),\n'
               '         # derived from a source: d 0.42\n'
               '         "FK1_d": (0.2, np.inf),  # held out\n'
               '         "FKF_x": (1, 2.5),\n'
               '         "OTHER": (0.3, 0.6)}\n'
               'NOTES = {"FK2_r": "no number here", "STAGED": {"FK1_d": ((0.1, 0.3), "Table 2")}}\n'
               'AGES = {"FK1_d": ((11, 12), 2, "grade 6")}\n'
               'WHY = {"FK1_d": ("C2", "source mean 0.24, SD .1"), "FIT_r": "r 0.3"}\n')
        real = SK.is_sealed
        SK.is_sealed = lambda n, path=sf: real(n, sf)
        try:
            FILE[0] = "m.py"
            new, pv = extract_py("m.py", src)
            if "0.42" in new or "np.inf" in new.split("BANDS")[1].split("}")[0] or "(1, 2.5)" in new:
                fails.append("extract left a held-out entry or its comment in the source")
            if '"FIT_r": (0.1, 0.5)' not in new or '"OTHER": (0.3, 0.6)' not in new or "no number here" not in new:
                fails.append("extract cut a public entry")
            if '"FK1_d": ((11, 12), 2, "grade 6")' not in new or '"FK1_d": ("C2", "source mean N, SD N")' not in new \
                    or '"FIT_r": "r 0.3"' not in new:
                fails.append("an integer-only entry was moved, or a note was not masked in place")
            if scan_text("m.py", src) == [] or scan_text("m.py", new) != []:
                fails.append("the check misses an entry, or flags what extract left")
            pf = Path(td) / "private.json"
            pf.write_text(json.dumps({"sites": pv}))
            ns_off, ns_on = {}, {}
            sys.modules.pop("sealed_bands", None)
            os.environ.pop(SB.ENV, None)
            exec(compile(new, "m.py", "exec"), ns_off)
            os.environ[SB.ENV] = str(pf)
            SB._CACHE.clear()
            exec(compile(new, "m.py", "exec"), ns_on)
            ns_ref = {}
            exec(compile(src, "m.py", "exec"), ns_ref)
            if (list(ns_on["BANDS"].items()) != list(ns_ref["BANDS"].items()) or ns_on["NOTES"] != ns_ref["NOTES"]
                    or ns_on["WHY"] != ns_ref["WHY"] or ns_on["AGES"] != ns_ref["AGES"]):
                fails.append("restore does not give back the original dicts, in order")
            if set(ns_off["BANDS"]) != {"FIT_r", "OTHER"} or "FK1_d" in ns_off["NOTES"]["STAGED"]:
                fails.append("without the private file a held-out entry is still there")
            # --unseal: FK1_d written back where it stood, the family entry still out
            back = new
            for sid, rec in pv.items():
                if "FK1_d" in rec.get("py", {}):
                    back = unseal_py(back, sid, rec, "FK1_d")
            ns_back = {}
            os.environ.pop(SB.ENV, None)
            exec(compile(back, "m.py", "exec"), ns_back)
            if list(ns_back["BANDS"].items()) != [(k, v) for k, v in ns_ref["BANDS"].items() if k != "FKF_x"] \
                    or ns_back["NOTES"] != ns_ref["NOTES"] or "# derived from a source: d 0.42" not in back \
                    or '"FK1_d": (0.2, np.inf),  # held out' not in back:
                fails.append("unseal does not write the entry back where it stood")
            os.environ[SB.ENV] = str(pf)
            reg = {"version": 1, "entries": [{"key": "FIT_r", "band": [0.1, 0.5]},
                                             {"key": "FK1_d", "pattern": "FK1", "band": [0.2, 0.4], "role": "held-out",
                                              "source": "Smith 2009, Table 3", "estimand": {"reliability": 0.8}}]}
            import yaml
            text = "# head\n" + yaml.safe_dump(reg, sort_keys=False, width=120)
            newy, recs = extract_yaml_records("model/targets.yaml", text)
            got = yaml.safe_load(newy)["entries"]
            if got[1] != {"key": "FK1_d", "pattern": "FK1", "role": "held-out", "source": "Smith 2009, Table 3",
                          "sealed_fields": ["band", "estimand"]} or got[0] != reg["entries"][0]:
                fails.append(f"registry stub: {got[1]}")
            if scan_text("model/targets.yaml", text) != [(0, "FK1_d")] or scan_text("model/targets.yaml", newy):
                fails.append("the registry check")
            pf.write_text(json.dumps({"sites": {"model/targets.yaml:entries": {"records": recs}}}))
            SB._CACHE.clear()
            if SB.restore_records("model/targets.yaml:entries", got) != reg["entries"]:
                fails.append("restore_records does not give back the record")
            if SB.seal_records(reg["entries"], sealed) != got:
                fails.append("seal_records does not give the stub")
            # an ablation z map and a trace (D0069)
            res = {"threshold_z": 3.0, "z": {"off_a|FIT_r": 1.25, "off_a|FK1_d": -4.5, "off_b|FKF_y": 0.5,
                                             "off_b|FIT_r": None}, "moved": {"off_a": ["FK1_d"]}}
            rtext = json.dumps(res, indent=1) + "\n"
            rnew, zp = extract_zmap("model/out/r.json", rtext)
            got = json.loads(rnew)
            if got["z"] != {"off_a|FIT_r": 1.25, "off_a|FK1_d": None, "off_b|FKF_y": None, "off_b|FIT_r": None} \
                    or got["moved"] != res["moved"] or list(got["z"]) != list(res["z"]):
                fails.append(f"z map: {got['z']}")
            if sorted(k for _, k in scan_text("model/out/r.json", rtext)) != ["off_a|FK1_d (ablation z)",
                                                                              "off_b|FKF_y (ablation z)"] \
                    or scan_text("model/out/r.json", rnew):
                fails.append("the z map check")
            trace = ("newly carried: ['A']\n  FIT_r                N -> N (1.5 SD)\n"
                     "  FK1_d                [sealed] -> [sealed] (3.2 SD) down\n  FK2_r     0.1 -> 0.5 (6.0 SD)\n")
            tnew, tp = extract_trace("model/out/T.txt", trace)
            if "3.2" in tnew or "6.0" in tnew or "down" in tnew or "(1.5 SD)" not in tnew \
                    or tnew.count("[sealed] SD) moved") != 2 \
                    or tp != {"model/out/T.txt": {"order": ["FIT_r", "FK1_d", "FK2_r"],
                                                  "json": {"FK1_d": -3.2, "FK2_r": 6.0}}}:
                fails.append(f"trace: {tp}")
            if [k for _, k in scan_text("model/out/T.txt", trace)] != ["FK1_d (ablation z)", "FK2_r (ablation z)"] \
                    or scan_text("model/out/T.txt", tnew):
                fails.append("the trace check")
            pf.write_text(json.dumps({"sites": {**zp, **tp}}))
            SB._CACHE.clear()
            if SB.restore("model/out/r.json:z", got["z"]) != res["z"] or \
                    list(SB.restore("model/out/r.json:z", got["z"])) != list(res["z"]):
                fails.append("restore does not give back the z map, in order")
        finally:
            SK.is_sealed = real
            os.environ.pop(SB.ENV, None)
            SB._CACHE.clear()
    for x in fails:
        print("  FAIL", x)
    print(f"seal_bands self-test: {len(fails)} failure(s)")
    return 1 if fails else 0


def main(argv) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--extract", action="store_true")
    ap.add_argument("--private", type=Path)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--unseal", metavar="KEY", help="write KEY's entries back (no longer held out) and drop them from PATH")
    ap.add_argument("--literal", action="append", default=[], help="with --unseal: a literal site of KEY to write back")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.extract:
        if not a.private or a.private.resolve().is_relative_to(ROOT):
            ap.error("--extract needs --private PATH outside the repository")
        return extract(a.private)
    if a.unseal:
        if not a.private:
            ap.error("--unseal needs --private PATH")
        return unseal(a.unseal, a.private, a.literal)
    return check()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
