from math import comb
import numpy as np
def le2(p): return sum(comb(5,k)*p**k*(1-p)**(5-k) for k in range(3))
for p in (.99,.95,.9,.8,.7,.6,.5,.4,.3):
    print(f"p={p}: P(<=2/5)={le2(p):.4f}  FWER over 19 if all at p: {1-(1-le2(p))**19:.3f}")
# posterior of p given 5/5 under uniform prior: Beta(6,1)
ps=np.linspace(0,1,200001); dens=6*ps**5; dens/=dens.sum()
m=sum(dens*np.array([le2(p) for p in ps[::1]])) if False else None
pe=np.array([le2(p) for p in ps[::100]]); d=6*ps[::100]**5; d/=d.sum()
e=(pe*d).sum(); print("E[P(<=2/5)] | 5/5, uniform prior:", round(e,4), " FWER19:", round(1-(1-e)**19,3))
# the Beta(.5,.5) prior -> posterior Beta(5.5,.5)
from math import gamma
d2=ps[::100]**4.5*(1-ps[::100]+1e-12)**-0.5; d2/=d2.sum(); e2=(pe*d2).sum()
print("Beta(.5,.5) prior:", round(e2,4), "FWER19:", round(1-(1-e2)**19,3))
