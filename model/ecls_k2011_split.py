"""ECLS-K:2011 K-5 public-use child file into sealed halves A (development) and B (sealed), by child (PROCESS 39 (4)).

DATA: `ecls-k2011-k5puf` (data/data-sources.json): NCES 2019-050, childK5p.dat inside ChildK5p.zip ($ECLSK2011_DIR/raw;
NCES public-use terms, "statistical purposes" only; raw data never committed). The restricted-use file is NOT requested.

Written 11 Nov 2026 after reading the NCES setup file (ECLSK2011_K5PUF.sps, the record layout: 27 physical lines per
child, CHILDID in line 1 columns 1-8) and the K-5 User's Manual (NCES 2019-051), and BEFORE any column other than
CHILDID was parsed. The structure pass (step 2 below) read, from the data file, only (a) the length of every physical
line, to check the layout's 27-line record and its column ends, and (b) bytes 1-8 of every record's first line
(CHILDID). No other byte of any record reached Python or was counted. No outcome, score, flag, weight or date was read.

THE RULE (version 1, frozen with this commit; any change is a new version written before any outcome is parsed):
    half(id) = "A" if sha256(SALT + "\\x00" + id).digest()[0] is even, else "B"
with id the CHILDID string exactly as stored (8 ASCII characters, line 1 columns 1-8, no trimming) and SALT below. The
file holds one record per child (wide; every round is a column group), so a child and its row are the same unit and
each child is in exactly one half.
  Half A: development (instrument floors, positivity counts, estimator rehearsals; its outcomes may be read once a
          study says it reads them).
  Half B: sealed. No byte of half B beyond CHILDID is parsed until a reviewed registration names half B
          (ecls_k2011_loader.gate). Reading half A spends half A only.
Balance is not tuned: the halves are whatever the hash gives (expected 50/50, binomial spread).

PROCEDURE:
  1. Fetch ChildK5p.zip (482,830,462 bytes, MD5 d32a34614dab19a8dc1872b68d636e32) and the setup files to
     $ECLSK2011_DIR (`python3 data/data_sources.py --fetch ecls-k2011-k5puf`).
  2. Structure pass (done 11 Nov 2026; aggregates in out/ecls-k2011-split-structure.json):
       unzip -p ChildK5p.zip childK5p.dat | awk 'NR%27==1{print substr($0,1,8)}' > ids.txt
     plus an awk that reports only line counts and per-position line lengths.
  3. `python3 ecls_k2011_split.py --structure ids.txt --sps ECLSK2011_K5PUF.sps --out out/ecls-k2011-split-structure.json`
     counts children per half and inventories the layout (names and labels only).
  4. Any later read goes through ecls_k2011_loader.py, which drops half B (or A) before any non-id byte is parsed.

    python3 ecls_k2011_split.py --selftest
    python3 ecls_k2011_split.py --assign ids.txt
    python3 ecls_k2011_split.py --structure ids.txt --sps <setup .sps> --out <json>
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

VERSION = "1"
SALT = "lda-wholemodel-ecls-k2011-k5puf-childid-v1"
CORPUS = "ecls-k2011-k5puf"
LINES_PER_RECORD = 27
ID_SLICE = (0, 8)                     # line 1, columns 1-8 (0-based slice)
N_CHILDREN = 18174                    # NCES data products page: "each of the 18,174 children"
GOLDEN = {"10000001": "A", "10000002": "B", "10018174": "A", "": "B"}   # recorded 11 Nov with version 1 (synthetic ids)
RESERVED = {"A": "development: floors, positivity counts, rehearsals",
            "B": "sealed: opened only by a reviewed registration that names half B (ecls_k2011_loader.gate)"}


def half(child_id: str) -> str:
    h = hashlib.sha256((SALT + "\x00" + child_id).encode("utf-8")).digest()
    return "A" if h[0] % 2 == 0 else "B"


def selftest() -> int:
    ids = [f"{10000000 + i:08d}" for i in range(1, 20001)]
    a = sum(half(x) == "A" for x in ids)
    sd = (len(ids) * 0.25) ** 0.5
    assert abs(a - len(ids) / 2) < 4 * sd, ("unbalanced", a)
    golden = {x: half(x) for x in GOLDEN}
    assert golden == GOLDEN, ("golden values changed: SALT or rule moved", golden)
    assert a == SYNTH_A, ("synthetic-id count changed", a)
    print("selftest PASS", {"n": len(ids), "A": a, "B": len(ids) - a, "golden": golden})
    return 0


SYNTH_A = 10049                       # recorded 11 Nov with version 1


def read_ids(path: str) -> list[str]:
    ids = [ln.rstrip("\n") for ln in open(path, encoding="ascii")]
    assert all(re.fullmatch(r"\d{8}", x) for x in ids), "CHILDID not 8 digits"
    assert len(set(ids)) == len(ids), "duplicate CHILDID"
    return ids


def assign(path: str) -> dict:
    ids = read_ids(path)
    c = Counter(half(x) for x in ids)
    rec = {"version": VERSION, "children": dict(sorted(c.items())), "total": len(ids)}
    print(rec)
    return rec


# ---------------------------------------------------------------- layout inventory (setup file only; no data)
ROUNDS = {"1": "fall K (2010)", "2": "spring K (2011)", "3": "fall G1 (2011, subsample)", "4": "spring G1 (2012)",
          "5": "fall G2 (2012, subsample)", "6": "spring G2 (2013)", "7": "spring G3 (2014)", "8": "spring G4 (2015)",
          "9": "spring G5 (2016)"}
GROUPS = {   # name -> regex on variable names; status says where the meaning is documented
    "maths_theta": (r"^X\dMTHETK5$", "VERIFIED label 'X<r> MATH THETA-K5 DATA FILE' (setup file); scale per manual ch. 3"),
    "reading_theta": (r"^X\dRTHETK5$", "VERIFIED label (setup file)"),
    "science_theta": (r"^X\dSTHETK5$", "VERIFIED label (setup file); no round 1"),
    "theta_se": (r"^X\d[MRS]SETHK5$", "VERIFIED label 'STD ERR OF THETA-K5' (setup file)"),
    "assessment_date": (r"^X\dASMT(MM|DD|YY)$", "VERIFIED label (setup file)"),
    "assessment_age_months": (r"^X\d(K?AGE(_R)?)$", "VERIFIED label 'CHILD ASSESSMENT AGE(MNTHS)' (setup file)"),
    "sdq_interest_competence_g3": (r"^C7(LKREAD|INTREAD|CTWREAD|GDREAD|ENJREAD|LIKMTH|INTMTH|CTWMTH|GDMTH|ENJMTH|"
                                   r"LKSCI|INTSCI|CTWSCI|GDSCI|ENJSCI|HASFRNDS|MKFRNDS|GETALNG|EASYLIK|WTMEFRND|MORFRND)$",
                                   "VERIFIED manual Exhibit 3-4 (adapted from SDQ-I; G3 only; no composite on file)"),
    "school_belonging_g5": (r"^C9(FITIN|CLOSCL|CLOSTC|ENJOY|SAFE)$", "VERIFIED manual Exhibit 3-4 (G5 only)"),
    "grit_g5": (r"^C9(FINISH|TRYMST|WKGOAL|WKHDQT|WKSETDO|TRYIMPRV)$", "VERIFIED manual Exhibit 3-4 (G5 only)"),
    "behavioural_engagement_g4g5": (r"^C[89](TRYHRD|WRKHRD|PARDIS|PAYATT|LSTNCL)$", "VERIFIED manual Exhibit 3-4"),
    "peer_social_support_g4g5": (r"^C[89](KIDBTR|KIDPLY|KIDHAP|KIDHLPX?|FRIEND|HELPMN)$",
                                 "VERIFIED manual Exhibit 3-4 (C9 item is C9KIDHLPX on the file, C*KIDHLP in the exhibit)"),
    "loneliness_g4g5": (r"^C[89](LONELY|LFTOUT|ALONE)$", "VERIFIED manual Exhibit 3-4"),
    "peer_victimization_g3g5": (r"^C[789](TEASED|LIESABT|PUSHCH|EXCLDCH)$", "VERIFIED manual Exhibit 3-4"),
    "parent_homework_help": (r"^P\dHLPHWK$", "VERIFIED label 'PIQ520 FREQ PARENT HELPS W/ HOMEWORK' and codes 1-5 "
                                              "(setup file); absent in round 7 (G3)"),
    "child_homework_frequency": (r"^P\dHMWORK$", "VERIFIED label 'PIQ510 HOW OFTEN CHILD DOES HOMEWORK' (setup file)"),
    "parent_checks_homework": (r"^P\dHWKCMP$", "VERIFIED label (setup file)"),
    "math_science_teacher_sampling_flag": (r"^X[89]MSFLAG$", "VERIFIED label and codes 0/1 (setup file)"),
    "assessment_status": (r"^X\dASMTST$", "VERIFIED label (setup file)"),
    "weights_and_replicates": (r"^W\d", "names only; which weight fits a G3-G5 panel UNVERIFIED (manual ch. 4 not read)"),
}


def layout(sps: str) -> list[tuple[int, str, int, int, str]]:
    """(record line, name, start, end, label) for every variable, from the NCES SPSS setup file."""
    txt = Path(sps).read_text(encoding="cp1252").splitlines()
    out, rec, labels = [], None, {}
    i = 0
    for i, ln in enumerate(txt):
        m = re.match(r"^/(\d+)\s*$", ln.strip())
        if m:
            rec = int(m.group(1))
            continue
        m = re.match(r"^\s+([A-Z][A-Z0-9_]*)\s+(\d+)(?:-(\d+))?", ln)
        if rec and m:
            out.append([rec, m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), ""])
        if rec and ln.startswith("VARIABLE LABELS"):
            break
    for ln in txt[i:]:
        m = re.match(r'^\s+([A-Z][A-Z0-9_]*)\s+"(.*)"\s*$', ln)
        if m:
            labels.setdefault(m.group(1), m.group(2))
        if ln.startswith("VALUE LABELS"):
            break
    return [(r, n, s, e, labels.get(n, "")) for r, n, s, e, _ in out]


def value_labels(sps: str) -> dict[str, list[str]]:
    """name -> its value-label lines, from the setup file's VALUE LABELS section (documentation, not data)."""
    txt = Path(sps).read_text(encoding="cp1252").splitlines()
    start = next(i for i, ln in enumerate(txt) if ln.startswith("VALUE LABELS"))
    out, cur = {}, None
    for ln in txt[start + 1:]:
        s = ln.strip()
        if s == ".":
            break
        if s.startswith("/"):
            cur = [s[1:].strip()]
            out[cur[0]] = labs = []
        elif s.startswith('"') or re.match(r"^-?\d", s):
            labs.append(s)
        elif s:
            cur.append(s)
            out[s] = labs
    return out


def structure(ids_path: str, sps: str, out: str) -> int:
    ids = read_ids(ids_path)
    assert len(ids) == N_CHILDREN, (len(ids), N_CHILDREN)
    halves = Counter(half(x) for x in ids)
    lay = layout(sps)
    names = [v[1] for v in lay]
    assert len(names) == len(set(names)) == 26060, len(names)
    assert lay[0][:4] == (1, "CHILDID", 1, 8)
    groups = {}
    for g, (pat, status) in GROUPS.items():
        hit = [n for n in names if re.match(pat, n)]
        rounds = sorted({re.match(r"^[A-Z]+(\d)", n).group(1) for n in hit if re.match(r"^[A-Z]+(\d)", n)})
        groups[g] = {"n_variables": len(hit), "rounds": rounds,
                     "variables": hit if len(hit) <= 40 else hit[:6] + ["..."], "status": status}
    vl = value_labels(sps)
    suppressed = sorted(n for g, (pat, _) in GROUPS.items() if g != "weights_and_replicates"
                        for n in names if re.match(pat, n) and vl.get(n) and all(x.startswith(('-2', '"-2"')) for x in vl[n]))
    per_round = Counter(m.group(1) for n in names if (m := re.match(r"^[A-Z]{1,3}(\d)", n)))
    rec = {
        "corpus": CORPUS, "file": "childK5p.dat in ChildK5p.zip", "split_version": VERSION, "salt": SALT,
        "read": ("record layout from the NCES setup file; from the data file only physical line lengths and CHILDID "
                 "(line 1, columns 1-8); no other column parsed, no outcome read"),
        "zip": {"bytes": 482830462, "md5": "d32a34614dab19a8dc1872b68d636e32"},
        "dat": {"bytes": 2455670880, "physical_lines": 490698, "lines_per_record": LINES_PER_RECORD,
                "line_length_check": "every physical line is its layout's last column + 1 (trailing CR, INFERRED); "
                                     "lengths constant within each of the 27 positions"},
        "rows_are": "one record per child (wide file); rows = children",
        "total": {"children": len(ids), "unique_childid": len(set(ids))},
        "halves": {h: {"children": halves[h], "rows": halves[h], "reserved_for": RESERVED[h]} for h in "AB"},
        "layout": {"variables": len(names), "rounds": ROUNDS,
                   "variables_per_round_digit": dict(sorted(per_round.items()))},
        "variable_groups": groups,
        "suppressed_on_puf": {"variables": suppressed, "basis": (
            "the setup file's only value label for these is '-2: DATA SUPPRESSED' (manual appendix B: -2 = suppressed "
            "for confidentiality; X9ASMTDD listed there). X1-X4ASMTDD are week-of-month bands (1-7, 8-15, 16-22, 23+), "
            "not days; no target-group variable other than these carries a -2-only label (INFERRED: not suppressed)")},
        "not_on_file": {"parent_homework_help_round7": "P7HLPHWK absent (P4, P6, P8, P9 only)",
                        "maths_interest_competence_g4_g5": "C7 only (manual Exhibit 3-4)",
                        "school_belonging_before_g5": "C9 only", "composites_for_child_questionnaire": (
                            "manual: 'composite variables for each construct are not provided'")},
        "per_half_participation": "NOT COUNTED (needs X*ASMTST/X*CQFLG/X*PARDAT; deferred to a registered read)",
    }
    Path(out).write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({"total": rec["total"], "halves": {h: halves[h] for h in "AB"}}))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--assign"] and len(a) == 2:
        assign(a[1])
        sys.exit(0)
    if a[:1] == ["--structure"] and len(a) == 6 and a[2] == "--sps" and a[4] == "--out":
        sys.exit(structure(a[1], a[3], a[5]))
    print(__doc__)
    sys.exit(2)
