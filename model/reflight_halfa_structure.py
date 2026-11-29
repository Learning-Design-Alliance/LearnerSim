"""Guarded structure and positivity count of a corpus's half A (or, with --half B, half B), from NON-OUTCOME fields
only (re-flight registration review condition 2, M2; CLAUDE.md "Check positivity before fitting").

--half B (7 Nov 2026; flight 2's corpus): the same guard and the same counts on half B, with half A's rows
dropped by `awk` before `cut`; written to out/reflight-halfb-structure-<corpus>.json. Half B's outcomes stay sealed until
flight 2's RUN-OPEN: no outcome byte of half B reaches Python. Both halves also get `long_gap_positivity` (added 7 Nov,
after half A's file was written; half A's file predates it): returns (gap >= 1 d on the KC combination, no upper cap),
their share past 28 and 56 days, and per bin 1-3, 3-7, 7-14, 14-28, 28-56, 56+ days the rows, learners and retention
statistic version 2's positivity, with same-session rows paired on any return of the (learner, combination) (the
registered pairing with the 28-day cap lifted).

DATA: reads `kddcup2010-algebra0607` ($KDD_ALGEBRA0607; DataShop terms, research use, no redistribution; HELD OUT, half A
reserved for the re-flight) or, to validate this script first, spent `kddcup2010-bridge06` ($KDD_BRIDGE06, with the
loader's bridge06 rehearsal salt). The raw file stays on scratch; only aggregate counts are written, to
out/reflight-halfa-structure-<corpus>.json.

THE OUTCOME GUARD (flight 1's `cut` and `guard()` pattern): the header is checked against the 19 KDD names; the fields
streamed are learner, Problem Name, Problem View, Step Name, First Transaction Time and the KC column, and the script
asserts before streaming that none of them is an outcome field (Correct First Attempt, Incorrects, Hints, Corrects,
Correct Transaction Time, Step Duration, Correct Step Duration, Error Step Duration) and, after loading, that the frame
holds exactly those columns. Pass 1 reads field 2 only and applies the split rule; pass 2 keeps half A's rows with `awk`
before `cut`, so no half-B row and no outcome byte reaches Python. Gervet's `correct in {0,1}` filter needs the outcome
and is not applied: every count after "the KC filter" is before it (H3 reports that filter's drop at the run).

Counts: raw half-A rows and learners; the KC-null share; the KC delimiter as written (rows whose KC string contains
`~~`, and any other candidate separator); KCs, KC combinations (the loader's: the distinct item KC sets, an item's set
being the union over half A's rows), multi-KC rows, items; rows and learners after the KC filter, de-duplication and the
10-row filter; the short-gap bins (1-3, 3-7, 7-14, 14-28, 1-28 days on the KC combination) with rows and learners, and
same-session rows; retention statistic version 2's positivity (flight1_bridge06.stat(version=2): v3's strata crossed
with the opportunity bins 0-2, 3-9, 10-29, 30+).

    KDD_BRIDGE06=... python3 reflight_halfa_structure.py --corpus bridge06       # validation on spent data
    KDD_ALGEBRA0607=... python3 reflight_halfa_structure.py --corpus algebra0607
    KDD_ALGEBRA0607=... python3 reflight_halfa_structure.py --corpus algebra0607 --half B   # flight 2
"""
from __future__ import annotations

import argparse
import io
import json
import shlex
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
ROOT = layout.repo(HERE)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from shared.paths import data_path  # noqa: E402
import reflight_loader as L  # noqa: E402

OUTCOME = {"Correct First Attempt", "Incorrects", "Hints", "Corrects", "Correct Transaction Time",
           "Step Duration (sec)", "Correct Step Duration (sec)", "Error Step Duration (sec)"}
DAY = 86400.0
GAP_BINS = [(1, 3), (3, 7), (7, 14), (14, 28.0001)]
SAME_MAX_DAYS = 1.0 / 24.0


def guard(cols):
    bad = OUTCOME.intersection(cols)
    assert not bad, f"outcome column(s) would be read: {sorted(bad)}"


LONG_BINS = [(1, 3), (3, 7), (7, 14), (14, 28), (28, 56), (56, float("inf"))]


def main(corpus, which="A", out=None):
    cfg = L.CORPORA[corpus]
    path = data_path(cfg["env"])
    header = L.COMMON + [cfg["kc"], cfg["opp"]]
    with open(path, encoding="utf-8") as fh:
        head = fh.readline().rstrip("\n").split("\t")
    assert head == header, "header differs from the 19-column KDD step format"
    fields = ["Anon Student Id", "Problem Name", "Problem View", "Step Name", "First Transaction Time", cfg["kc"]]
    guard(fields)
    idx = [head.index(c) + 1 for c in fields]
    assert all(head[i - 1] not in OUTCOME for i in idx)
    q = shlex.quote
    p1 = subprocess.Popen(f"tail -n +2 {q(str(path))} | cut -f2", shell=True, stdout=subprocess.PIPE)
    per = {}
    for line in io.TextIOWrapper(p1.stdout, encoding="utf-8"):
        x = line.rstrip("\n")
        per[x] = per.get(x, 0) + 1
    assert p1.wait() == 0
    kept = sorted(x for x in per if L.half(cfg["salt"], x) == which)   # the other half's ids never reach awk's key set
    with tempfile.NamedTemporaryFile("w", delete=False, suffix=".txt", dir=str(Path(path).parent)) as tf:   # ids stay beside the raw file
        tf.write("".join(x + "\n" for x in kept))
    cmd = (f"awk -F'\\t' 'NR==FNR{{k[$0]=1;next}} FNR==1 || ($2 in k)' {q(tf.name)} {q(str(path))} "
           f"| cut -f {','.join(map(str, idx))}")
    p2 = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    raw = pd.read_csv(io.TextIOWrapper(p2.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                      keep_default_na=False, na_values=[""])
    assert p2.wait() == 0 and list(raw.columns) == fields
    guard(raw.columns)
    Path(tf.name).unlink()
    n_kept = sum(per[x] for x in kept)
    assert len(raw) == n_kept and set(raw["Anon Student Id"].unique()) == set(kept)
    kc = raw[cfg["kc"]]
    nn = kc.dropna()
    seps = {s: int(nn.str.contains(s, regex=False).sum()) for s in ("~~", ",", ";", "|", "~")}
    c = {"corpus": corpus, "half": which, "salt": cfg["salt"], "fields_read": fields,
         "outcome_fields_never_read": sorted(OUTCOME), "kc_column": cfg["kc"],
         "raw": {"rows": int(len(raw)), "learners": len(kept), "rows_kc_null": int(kc.isna().sum()),
                 "kc_null_share": float(kc.isna().mean()),
                 "rows_kc_string_containing": seps,
                 "rows_with_single_tilde_not_double": int((nn.str.contains("~", regex=False)
                                                           & ~nn.str.contains("~~", regex=False)).sum()),
                 "distinct_kc_strings": int(nn.nunique())}}
    # Gervet's order after the (deferred) outcome filter, as reflight_loader.build_rows: KC not null, dedup, 10-row
    raw = raw[kc.notna()]
    ft = pd.to_datetime(raw["First Transaction Time"])
    df = pd.DataFrame({"user": raw["Anon Student Id"].values, "item": (raw["Problem Name"] + ":" + raw["Step Name"]).values,
                       "problem": raw["Problem Name"].values, "view": raw["Problem View"].astype(int).values,
                       "kcs": raw[cfg["kc"]].values, "ts": ((ft - ft.min()).dt.total_seconds()).astype(np.int64).values,
                       "file_order": raw.index.values.astype(np.int64)})
    del raw
    g = {"after_kc_notnull": int(len(df))}
    df = df.drop_duplicates(["user", "item", "ts"])
    g["after_dedup"] = int(len(df))
    n_u = df.groupby("user")["user"].transform("size").values
    g["learners_dropped_lt10"] = int(df.user[n_u < L.MIN_ROWS].nunique())
    df = df[n_u >= L.MIN_ROWS]
    df = df.sort_values(["user", "ts", "file_order"], kind="stable").reset_index(drop=True)
    uid = np.unique(df.user.values, return_inverse=True)[1].astype(np.int64)
    iid = np.unique(df.item.values, return_inverse=True)[1].astype(np.int64)
    kc_names = sorted(set(k for s in pd.unique(df.kcs) for k in s.split("~~")))
    kc_ix = {k: j for j, k in enumerate(kc_names)}
    Q = np.zeros((int(iid.max()) + 1, len(kc_names)), np.int8)
    for i_, s_ in zip(iid, df.kcs.values):
        for k in s_.split("~~"):
            Q[i_, kc_ix[k]] = 1
    combo_of_item = np.unique(Q, axis=0, return_inverse=True)[1].ravel()
    combo = combo_of_item[iid].astype(np.int64)
    nkc = Q.sum(1)
    g.update(rows=int(len(df)), learners=int(uid.max()) + 1, items=int(Q.shape[0]), kcs=len(kc_names),
             kc_combinations=int(combo_of_item.max()) + 1, mean_kcs_per_item=float(nkc.mean()),
             rows_on_multi_kc_items=int((nkc[iid] > 1).sum()), share_rows_multi_kc=float((nkc[iid] > 1).mean()),
             median_rows_per_learner=float(np.median(np.bincount(uid))),
             median_learners_per_item=float(pd.Series(uid).groupby(iid).nunique().median()),
             median_days_per_learner=float(df.groupby("user")["ts"].agg(lambda s: (s.max() - s.min()) / DAY).median()))
    c["after_filters_before_outcome_filter"] = g
    # short gaps on the KC combination (the loader's gap_days)
    t = df.ts.values.astype(np.float64)
    gdf = pd.DataFrame({"u": uid, "k": combo, "t": t})
    prev = gdf.groupby(["u", "k"], sort=False)["t"].shift(1).values
    gap = (t - prev) / DAY
    gg = np.nan_to_num(gap, nan=-1.0)
    sel = (gg >= 1.0) & (gg <= 28.0)
    pos = {"gap_rows_1_28": int(sel.sum()), "learners_with_gap_rows": int(len(np.unique(uid[sel]))),
           "first_rows_on_combination": int(np.isnan(gap).sum()), "rows_gap_gt28": int((gg > 28.0).sum()),
           "same_session_rows_lt1h": int(((gg >= 0) & (gg < SAME_MAX_DAYS)).sum()), "bins": {}}
    for lo, hi in GAP_BINS:
        s = (gg >= lo) & (gg < hi)
        ln = np.bincount(uid[s], minlength=uid.max() + 1)
        pos["bins"][f"{lo}-{round(hi)}"] = {"rows": int(s.sum()), "learners": int((ln > 0).sum()),
                                            "learners_with_5plus": int((ln >= 5).sum())}
    c["short_gap_positivity"] = pos
    # statistic version 2's positivity: v3 strata x opportunity bins, same-session rows on combinations with a gap row
    nl, K = int(uid.max()) + 1, int(combo.max()) + 1
    pair = np.zeros(nl * K, bool)
    pair[uid[sel] * K + combo[sel]] = True
    same = ((gg >= 0) & (gg < SAME_MAX_DAYS)) & pair[uid * K + combo]
    first_try = gdf.assign(i=iid).groupby(["u", "i"], sort=False).cumcount().values == 0
    first_step = pd.DataFrame({"u": uid, "p": df.problem.values, "v": df.view.values}).groupby(
        ["u", "p", "v"], sort=False).cumcount().values == 0
    opp = gdf.groupby(["u", "k"], sort=False).cumcount().values
    kind = (first_step.astype(np.int64) * 2 + first_try.astype(np.int64)) * 4 + np.digitize(opp, [3, 10, 30])
    nk = 16
    key = uid * nk + kind
    ng, ns = np.bincount(key[sel], minlength=nl * nk), np.bincount(key[same], minlength=nl * nk)
    ok = (ng > 0) & (ns > 0)
    W = np.where(ok, ng, 0).reshape(nl, nk).sum(1)
    c["retention_statistic_version2_positivity"] = {
        "strata": "(first step of a problem view) x (first try on the item) x opportunity bins 0-2, 3-9, 10-29, 30+",
        "learners_kept": int((W > 0).sum()), "gap_rows_kept": int(W.sum()),
        "same_rows_kept": int(np.where(ok, ns, 0).sum())}
    # long gaps (flight 2): returns >= 1 d uncapped; v2 positivity per bin, same rows paired on any return
    ret = gg >= 1.0
    pair_all = np.zeros(nl * K, bool)
    pair_all[uid[ret] * K + combo[ret]] = True
    same_all = ((gg >= 0) & (gg < SAME_MAX_DAYS)) & pair_all[uid * K + combo]
    nsa = np.bincount(key[same_all], minlength=nl * nk)
    lg = {"returns_ge1d": int(ret.sum()), "rows_gap_ge28": int((gg >= 28.0).sum()), "rows_gap_ge56": int((gg >= 56.0).sum()),
          "share_of_returns_ge28d": float((gg >= 28.0).sum() / max(ret.sum(), 1)),
          "share_of_returns_ge56d": float((gg >= 56.0).sum() / max(ret.sum(), 1)),
          "max_gap_days": float(gg.max()), "rows_gap_ge365": int((gg >= 365.0).sum()),
          "learners_gap_ge365": int(len(np.unique(uid[gg >= 365.0]))),
          "gap_quantiles_of_rows_ge56d": {q_: float(np.quantile(gg[gg >= 56.0], q_ / 100)) if (gg >= 56.0).any() else None
                                          for q_ in (10, 25, 50, 75, 90, 99)},
          "ts_span_days": float((t.max() - t.min()) / DAY), "same_rows_paired_on_any_return": int(same_all.sum()), "bins": {}}
    for lo, hi in LONG_BINS:
        s = (gg >= lo) & (gg < hi)
        ln = np.bincount(uid[s], minlength=nl)
        ngb = np.bincount(key[s], minlength=nl * nk)
        okb = (ngb > 0) & (nsa > 0)
        Wb = np.where(okb, ngb, 0).reshape(nl, nk).sum(1)
        lg["bins"][f"{lo}-{hi if np.isfinite(hi) else 'inf'}"] = {
            "rows": int(s.sum()), "learners": int((ln > 0).sum()), "learners_with_5plus": int((ln >= 5).sum()),
            "v2_learners_kept": int((Wb > 0).sum()), "v2_gap_rows_kept": int(Wb.sum())}
    c["long_gap_positivity"] = lg
    c["written_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    out = Path(out) if out else HERE / "out" / f"reflight-half{which.lower()}-structure-{corpus}.json"
    out.write_text(json.dumps(c, indent=1) + "\n")
    print(json.dumps(c, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", choices=sorted(L.CORPORA), required=True)
    ap.add_argument("--half", choices=("A", "B"), default="A")
    ap.add_argument("--out", help="write here instead (a re-count of half A as the plumbing check goes to scratch)")
    a = ap.parse_args()
    main(a.corpus, a.half, a.out)
