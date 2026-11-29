"""NW-h correction evidence (stub): NW-h under the registered check and the corrected one, from stored keys of
every committed full-size output (no run). Writes out/NWH-CORRECTION.md."""
import glob, json, re
from collections import defaultdict

old = lambda r: r["NWh_wicked_early"] > 0 and r["NWh_wicked_late"] < 0 and r["NWh_flat_late"] >= 0
new = lambda r: r["NWh_wicked_early"] > 0 and r["NWh_wicked_late"] < 0 and r["NWh_flat_late"] > r["NWh_wicked_late"] / 2
rows = defaultdict(list)
for f in sorted(glob.glob("out/patterns-v7k-ee-*-seed*.json")):
    tag, seed = re.match(r"out/patterns-v7k-ee-(.+)-seed(\d+)\.json", f).groups()
    if tag.startswith(("hm-", "hm2-", "hm3-", "wt500")):
        continue  # wind-tunnel design runs are not full size
    st = json.load(open(f)).get("stats", {})
    if all(k in st for k in ("NWh_wicked_early", "NWh_wicked_late", "NWh_flat_late")):
        rows[tag].append((int(seed), old(st), new(st)))
L = ["# NW-h correction: registered vs corrected check on every committed full-size output", "",
     "| tag | seeds | old passes | new passes | seeds that change |", "|---|---|---|---|---|"]
changed = 0
for tag, rs in sorted(rows.items()):
    rs.sort()
    ch = [f"{s}: {'P' if o else 'F'}→{'P' if n else 'F'}" for s, o, n in rs if o != n]
    changed += len(ch)
    L.append(f"| {tag} | {len(rs)} | {sum(o for _, o, _ in rs)} | {sum(n for _, _, n in rs)} | {'; '.join(ch) or '—'} |")
L += ["", f"{len(rows)} tags; {changed} seed verdicts change."]
open("out/NWH-CORRECTION.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
