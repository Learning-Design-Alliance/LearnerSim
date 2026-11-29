import numpy as np
r=.67
def implied(aM,cM,aV,cV,label):
    R2M=aM**2+cM**2+2*aM*cM*r; R2V=aV**2+cV**2+2*aV*cV*r
    cov=aM*cV+cM*aV+(aM*aV+cM*cV)*r
    res=.10-cov
    rc=res/np.sqrt((1-R2M)*(1-R2V))
    print(f"{label}: R2M={R2M:.3f} R2V={R2V:.3f} implied SC r={cov:.3f} resid cov={res:.3f} resid corr={rc:.3f}")
    # latent: SC reliability .85 each -> residual var minus .15
    for rel in (.9,.8):
        rcl=res/np.sqrt((rel-R2M)*(rel-R2V)); print(f"   resid corr if SC reliability {rel}: {rcl:.3f}")
implied(.61,-.27,.49,-.21,"Moller (V->M SC -.27, M->V SC -.21)")
implied(.61,-.21,.49,-.27,"draft's assignment")
# fixed point
RHO,KAP,KN=.10,.15,.05
print("fixed point own coef",(RHO+KAP-KN)/RHO,"far mean",-KAP/RHO,"near",KN/RHO)
