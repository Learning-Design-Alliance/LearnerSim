"""NAEP grade 4 mathematics published IRT item parameters: spreads by model (reviews/2026-11-05-observation-model.md).
Reads the public NCES Technical Documentation pages (no corpus; US government tables), saved to a scratch folder as
g4_<year>_<subscale>.html from https://nces.ed.gov/nationsreportcard/tdw/analysis/<year>/scaling_irt_g4math_<subscale><year>.aspx
(subscales number, algebra, data, geometry, measurement). Model per item read from which parameters are printed:
c -> 3PL, d thresholds -> GPCM, else 2PL. NAEP's response function carries 1.7 (3PL page, equation alt text).
Usage: python3 -I naep_parse.py <html dir> 2019 2024 ; python3 -I naep_robust.py <this dir> <html dir> 2019 2024
"""
import sys, math, statistics as st, json
sys.path.insert(0, sys.argv[1])
import naep_parse as P
for y in sys.argv[3:]:
    allit=[]
    for s in ['number','algebra','data','geometry','measurement']:
        allit+=[dict(i,sub=s) for i in P.items(f"{sys.argv[2]}/g4_{y}_{s}.html")]
    print('==',y,'items',len(allit), {k:sum(i['kind']==k for i in allit) for k in ['3PL','2PL','GPCM']})
    for k in ['3PL','2PL','GPCM','all']:
        its=[i for i in allit if k=='all' or i['kind']==k]
        b=[i['b'] for i in its]; la=[math.log(i['a']) for i in its]
        qb=st.quantiles(b,n=4); qa=st.quantiles(la,n=4)
        tr=[x for x in b if abs(x)<=4]
        ab=[1.7*i['a']*i['b'] for i in its]
        print(f" {k:5} n{len(its):4} sd_b {st.stdev(b):.3f} iqrSD_b {(qb[2]-qb[0])/1.349:.3f} sd_b(|b|<=4) {st.stdev(tr):.3f} (drop {len(b)-len(tr)}) | sd_loga {st.stdev(la):.3f} iqrSD_loga {(qa[2]-qa[0])/1.349:.3f} | min b {min(b):.2f} max b {max(b):.2f} | sd(1.7ab) {st.stdev(ab):.3f} median 1.7a {1.7*st.median([i['a'] for i in its]):.3f}")
