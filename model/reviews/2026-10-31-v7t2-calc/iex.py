# Linear sketch of IE-X: beta_M fixed point = 2 zM + .5 zS - .75 zV - .75 zH (+ W(g+u)/sqrt2).
# Latent cohort standings A (M,S,V,H): near r_n, far r_f.  Tests T = sqrt(rel) A + e.
# Within-class standing z = A + class-noise (practice accuracy differs from test); modelled as z = sqrt(q) A + sqrt(1-q) e_d.
# Regress beta_M on (T_M, T_V); report ratio lambda=c/a and paths after scaling to R2 target.
import numpy as np, itertools
a=np.array([2,.5,-.75,-.75])  # coefficients on M,S,V,H for beta_M
def run(r_n,r_f,rel,q,T=.224,cv=0.0):
    R=np.array([[1,r_n,r_f,r_f],[r_n,1,r_f,r_f],[r_f,r_f,1,r_n],[r_f,r_f,r_n,1]])
    # cov(beta_M, A) = sqrt(q) a R ; var beta = q a R a + (1-q) a.a * ema
    cbA=np.sqrt(q)*a@R
    vb=q*a@R@a+(1-q)*(a@a)*0.1/1.9 + cv
    # T_M, T_V
    ST=np.array([[1,R[0,2]*rel],[R[0,2]*rel,1]])
    cbT=np.sqrt(rel)*cbA[[0,2]]
    beta=np.linalg.solve(ST,cbT)
    R2b=cbT@beta/vb
    bstd=beta/np.sqrt(vb)
    lam=bstd[1]/bstd[0]
    s=np.sqrt(T/R2b); return R2b, lam, bstd[0]*s, bstd[1]*s, R[0,2]*rel
print("r_n  r_f  rel  q   | rT_MV  R2b   lambda  own   cross")
for r_n,r_f,rel,q in itertools.product((.85,.95),(.75,.85),(.75,.9),(.5,.8)):
    R2b,lam,own,cr,rt=run(r_n,r_f,rel,q)
    print(f"{r_n:.2f} {r_f:.2f} {rel:.2f} {q:.2f} | {rt:.2f}  {R2b:.2f}  {lam:+.2f}  {own:.2f}  {cr:+.2f}")
print("Moller lambda maths SC:", -.27/.61, " verbal SC:", -.21/.49)
# given R2=.224 and r=.67, cross path as a function of lambda
for lam in (-.2,-.3,-.4,-.5,-.6,-.7,-.8):
    aa=np.sqrt(.224/(1+lam**2+2*lam*.67)); print(f"lambda {lam:+.1f}: own {aa:.2f} cross {lam*aa:+.2f}")
