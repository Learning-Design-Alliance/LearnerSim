from math import erf, sqrt, comb
Phi=lambda z:.5*(1+erf(z/sqrt(2)))
# patterns rows: screen pooled mean (0-4), seed SD from old explore files 0-4, band
rows={'EY1':(.631,.013,.59,.85),'stab':(.606,.020,.43,.80),'C2':(.493,.130,.16,.76),'rPval':(.257,.026,.18,.29),
'EY4':(.360,.015,.33,.77),'VS6':(.191,.028,.17,.76),'ach':(.100,.015,.09,.14),'rSCpre':(.382,.015,.27,.44),
'rValpre':(.286,.025,.06,.32),'effSC':(.265,.025,.25,.45),'rEffpre':(.300,.024,.25,.35),'TE1':(.131,.037,.05,.30),
'TE3':(.068,.034,.015,.21),'PF2':(.020,.008,-.10,.06)}
J=1
for k,(m,s,lo,hi) in rows.items():
    se=s*sqrt(1/5+1/5)
    p=Phi((hi-m)/se)-Phi((lo-m)/se); J*=p
    print(f'{k:8s} P={p:.3f}')
print('patterns joint',round(J,3))
sc={'DC3near':.66,'BF1/BF2':.93,'P2-SC':.96}
for k,v in sc.items(): J*=v
print('with self-concept (old-base estimates, review B2)',round(J,3))
# AT4 harm risk: screen 4/5 pass
for p in (.1,.2,.3,.4):
    print('AT4 per-seed fail',p,'P(harm: >=3 fail of 5)',round(sum(comb(5,k)*p**k*(1-p)**(5-k) for k in range(3,6)),3))
