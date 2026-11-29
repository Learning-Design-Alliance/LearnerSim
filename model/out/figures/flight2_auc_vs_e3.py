"""Generator for out/figures/flight2-auc-vs-e3.png (FLIGHT2-REPORT.md section 2): each model's next-answer AUC minus E3 on half B, all rows, with its 95% interval, from the committed out/flight2-RESULT.json and out/flight2-secondaries-RESULT.json. Aggregates only; reads no corpus.

    python3 out/figures/flight2_auc_vs_e3.py
"""
import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
P=json.load(open(W+'flight2-RESULT.json')); S=json.load(open(W+'flight2-secondaries-RESULT.json'))
na=P['next_answers']['all']
rows=[('E3',0.0,0.0,0.0),
      ('Best-LR',-na['E3-Best-LR'],-na['E3-Best-LR_ci'][1],-na['E3-Best-LR_ci'][0]),
      ('IRT',-na['E3-IRT'],-na['E3-IRT_ci'][1],-na['E3-IRT_ci'][0])]
for k,r in S['rivals'].items():
    c=r['contrasts']['auc_minus_e3']['all']; rows.append((k,c['d'],c['ci'][0],c['ci'][1]))
rows.sort(key=lambda x:x[1])  # bottom to top, highest at top
BLUE,ORANGE,GRAY,INK,INK2,SURF='#2a78d6','#eb6834','#52514e','#0b0b0b','#52514e','#fcfcfb'
fig,ax=plt.subplots(figsize=(7.2,5.2),dpi=200)
fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
ax.axvline(0,color=BLUE,lw=1.5,zorder=1)
for i,(n,d,lo,hi) in enumerate(rows):
    col = BLUE if n=='E3' else ORANGE if n=='Best-LR' else GRAY
    mk = 'D' if n=='E3' else 's' if n=='Best-LR' else 'o'
    if n!='E3': ax.plot([lo,hi],[i,i],color=col,lw=2,solid_capstyle='round',zorder=2)
    ax.plot(d,i,marker=mk,ms=5.5,color=col,mec=SURF,mew=1.5,zorder=3)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([("E3 (reference)" if n=='E3' else "Best-LR (benchmark)" if n=='Best-LR' else n) for n,*_ in rows],color=INK,fontsize=9)
for lab,(n,*_) in zip(ax.get_yticklabels(),rows):
    if n in('E3','Best-LR'): lab.set_fontweight('bold')
ax.set_xlabel('Next-answer AUC minus E3, all rows of half B (95% interval)',color=INK2,fontsize=9)
ax.tick_params(colors=INK2,labelsize=8.5,length=0)
ax.grid(axis='x',color='#e4e3df',lw=0.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.set_title('Flight 2: next-answer AUC of each model against E3',loc='left',color=INK,fontsize=11,pad=10)
ax.text(0.0012,0,'right of the\nline: ahead\nof E3',color=INK2,fontsize=8,va='center')
fig.tight_layout()
fig.savefig(W+'figures/flight2-auc-vs-e3.png',facecolor=SURF)
