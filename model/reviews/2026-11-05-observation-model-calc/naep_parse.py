"""NAEP grade 4 mathematics published IRT item parameters: spreads by model (reviews/2026-11-05-observation-model.md).
Reads the public NCES Technical Documentation pages (no corpus; US government tables), saved to a scratch folder as
g4_<year>_<subscale>.html from https://nces.ed.gov/nationsreportcard/tdw/analysis/<year>/scaling_irt_g4math_<subscale><year>.aspx
(subscales number, algebra, data, geometry, measurement). Model per item read from which parameters are printed:
c -> 3PL, d thresholds -> GPCM, else 2PL. NAEP's response function carries 1.7 (3PL page, equation alt text).
Usage: python3 -I naep_parse.py <html dir> 2019 2024
"""
import re, html, sys, json, statistics as st, math
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.rows=[]; s.row=None; s.cell=None
    def handle_starttag(s,t,a):
        if t=='tr': s.row=[]
        elif t in('td','th') and s.row is not None: s.cell=''
    def handle_endtag(s,t):
        if t in('td','th') and s.cell is not None: s.row.append(s.cell.strip()); s.cell=None
        elif t=='tr' and s.row is not None: s.rows.append(s.row); s.row=None
    def handle_data(s,d):
        if s.cell is not None: s.cell+=d
def num(x):
    x=x.replace('−','-').replace('—','').strip()
    try: return float(x)
    except: return None
def items(path):
    p=P(); p.feed(open(path,errors='ignore').read())
    out=[]
    for r in p.rows:
        if len(r)>=5 and re.match(r'^[A-Z0-9]{5,}',r[1] if len(r)>1 else ''):
            a,b=num(r[2]),num(r[3]); c=num(r[4]) if len(r)>4 else None
            ds=[num(x) for x in r[5:] if num(x) is not None]
            if a is None or b is None: continue
            kind='3PL' if c is not None else ('GPCM' if ds else '2PL')
            out.append(dict(id=r[1],a=a,b=b,c=c,kind=kind))
    return out
def summ(its):
    a=[i['a'] for i in its]; b=[i['b'] for i in its]; la=[math.log(x) for x in a]
    q=st.quantiles(a,n=4)
    d=dict(n=len(its),median_a=round(st.median(a),3),iqr_a=[round(q[0],3),round(q[2],3)],sd_log_a=round(st.stdev(la),3) if len(a)>1 else None,sd_b=round(st.stdev(b),3) if len(b)>1 else None)
    cs=[i['c'] for i in its if i['c'] is not None]
    if cs: d['median_c']=round(st.median(cs),3)
    return d
def main():
    res={}
    for y in sys.argv[2:]:
        allit=[]
        for s_ in ['number','algebra','data','geometry','measurement']:
            allit+=[dict(i,sub=s_) for i in items(f"{sys.argv[1]}/g4_{y}_{s_}.html")]
        res[y]={k:summ([i for i in allit if i['kind']==k]) for k in ['3PL','2PL','GPCM']}
        res[y]['all']=summ(allit)
    print(json.dumps(res,indent=1))
if __name__=='__main__':
    main()
