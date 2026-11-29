"""Toy stand-in for v7u2 (not the model): answer_kind-like process with a deterministic fragment,
7 re-runs, c_post = (1-W) lam + W judged. Scans fragment strength F and mean share of limit.
Reports: null and lambda-only EE3 gaps, the W fit, predicted popular-other, CW/CC counts and gammas,
CONS, U vertex, and the M-share error from the draft's 'slip -> O1/O2' routing."""
import numpy as np, sys
sg = lambda x: 1/(1+np.exp(-x)); lg = lambda p: np.log(np.clip(p,1e-4,1-1e-4)/(1-np.clip(p,1e-4,1-1e-4)))
SLIP=.05
def gam(c,y,minn=1):
    r,w=c[y],c[~y]
    if len(r)<minn or len(w)<minn: return np.nan
    d=r[:,None]-w[None,:]; C,D=(d>0).sum(),(d<0).sum(); return (C-D)/max(C+D,1)
def run(F, fmu, seed=0, n=1500, draft_slip=False):
    rng=np.random.default_rng(seed)
    ncomp=32; mis=np.array([d*8+q for d in range(4) for q in (1,3,5)])
    item_comp=np.repeat(np.arange(ncomp),20); J=len(item_comp)
    mc=rng.random(J)<.6; trap=np.isin(item_comp,mis)&(rng.random(J)<.4); ctx=(trap&(rng.random(J)<.5)).astype(int)
    delta=np.repeat(rng.normal(0,.5,ncomp),20)+rng.normal(0,.6,J)
    g=rng.normal(size=n)
    frac=np.clip(sg(fmu+g[:,None]+.6*rng.normal(size=(n,ncomp))),0,1)
    abil=3*(frac-.4)
    kn=sg(12*(frac-.75))
    has=rng.random((n,ncomp))<HAS
    misl=np.where(has,F*.9*rng.beta(2,2,(n,ncomp)),0)
    u=rng.random((n,ncomp,2)); sc=np.array([1.0,SCE])
    persist=rng.normal(0,.5,n)
    idio=rng.normal(0,.35,(n,J))
    # judged as in ee_check: p from ability - delta only
    m=.3+.7*sg(2*g)
    jud=sg(m[:,None]*lg(.25+.75*sg(abil[:,item_comp]-delta[None,:]))+.5*(1-m[:,None]))
    f=frac[:,item_comp]; knj=kn[:,item_comp]
    pr=sg(4*(misl[:,item_comp]-f*sc[ctx][None,:]))
    fired0=trap[None,:]&(pr>u[:,item_comp,ctx])
    def draw(r):
        q=sg(abil[:,item_comp]-delta[None,:]+idio+.4*(persist[:,None]+r.normal(0,.45,(n,1))))
        if draft_slip:
            isk=r.random((n,J))<knj
            right=np.where(isk,r.random((n,J))<1-SLIP,r.random((n,J))<q)
            slipw=isk&~right
        else:
            right=r.random((n,J))<knj*(1-SLIP)+(1-knj)*q; slipw=np.zeros_like(right)
        el=(trap&mc)[None,:]&~right&~slipw&(r.random((n,J))<1/3+2/3*np.clip(f,0,1))
        fired=fired0|el
        opt=np.where(fired,1,np.where(right,0,-1))
        # wrong, not M: trap -> O1/O2 (2,3); non-trap -> 1,2,3 uniform; draft slip -> 2,3
        w2=opt==-1
        o23=2+(r.random((n,J))<.5); o123=1+r.integers(0,3,(n,J))
        opt=np.where(w2,np.where(trap[None,:]|slipw,o23,o123),opt)
        return opt
    r=np.random.default_rng(seed+100)
    opt=draw(r)
    reruns=np.stack([draw(r) for _ in range(7)])
    lam=(reruns==opt[None]).mean(0)
    return dict(opt=opt,lam=lam,jud=jud,mc=mc,trap=trap,fired0=fired0)
def stats(D, W=None, verbose=True):
    opt,lam,jud,mc,trap=D['opt'],D['lam'],D['jud'],D['mc'],D['trap']
    tm=trap&mc
    O=opt[:,tm]
    pop=np.array([1+np.argmax([(O[:,j]==o).sum() for o in (1,2,3)]) for j in range(O.shape[1])])
    onpop=O==pop[None,:]; wrong=O!=0
    def ee(c):
        C=c[:,tm]; Cc=C-C.mean(1,keepdims=True)
        return 100*Cc[O==0].mean(),100*Cc[onpop].mean(),100*Cc[wrong&~onpop].mean()
    cn=ee(jud); cl=ee(lam)
    An,Bn=cn[0]-cn[1],cn[1]-cn[2]; Al,Bl=cl[0]-cl[1],cl[1]-cl[2]
    # model-now offsets per K9: correct-popular 5.4, popular-other 0.2 (toy null differs; use toy's)
    Wfit=np.clip((8.4-Al)/(An-Al),0,1) if An!=Al else 1.0
    Wg=np.round(Wfit/.05)*.05
    c=(1-Wg)*lam+Wg*jud
    P=Wg*Bn+(1-Wg)*Bl
    fitval=Wg*An+(1-Wg)*Al
    # consensus classes over all MC items
    M=opt[:,mc]; y=M==0; Mt=trap[mc]
    shares=np.stack([(M==o).mean(0) for o in range(4)])
    CC=shares[0]>=.6; CW=(shares[1:]>=.6).any(0); majw=1+shares[1:].argmax(0)
    out=dict(A_null=round(An,1),B_null=round(Bn,1),A_lam=round(Al,1),B_lam=round(Bl,1),W=round(Wg,2),fit=round(fitval,1),EE3gap=round(P,1),
             nCC=int(CC.sum()),nCW=int(CW.sum()),fire_share_trap=round(D['fired0'][:,tm].mean(),2),acc=round(y.mean(),2))
    for name,cc in (('null',jud[:,mc]),('mech',c[:,mc]),('lam',lam[:,mc])):
        if CW.sum()>0:
            gs=[gam(cc[i,CW],y[i,CW]) for i in range(0,M.shape[0],2)]
            out[name+'_gCW']=round(np.nanmean(gs),2); out[name+'_nCWlearn']=int(np.sum(~np.isnan(gs)))
            gs3=[gam(cc[i,CW],y[i,CW],3) for i in range(0,M.shape[0],2)]
            out[name+'_gCW3']=round(np.nanmean(gs3),2) if np.any(~np.isnan(gs3)) else None
            cons=[100*(cc[M[:,j]==majw[j],j].mean()-cc[M[:,j]==0,j].mean()) for j in np.flatnonzero(CW) if (M[:,j]==0).sum()>=30 and (M[:,j]==majw[j]).sum()>=30]
            out[name+'_CONS']=round(np.mean(cons),1) if cons else None
        out[name+'_gCC']=round(np.nanmean([gam(cc[i,CC],y[i,CC]) for i in range(0,M.shape[0],2)]),2)
        pc=y.mean(0); mcn=cc.mean(0); b=np.polyfit(pc,mcn,2)
        out[name+'_Ucurv']=round(b[0],3); out[name+'_Uvert']=round(-b[1]/(2*b[0]),2) if b[0]!=0 else None
    return out
if __name__=='__main__':
    for fmu in (0.5,1.0):
        for F in (0.3,0.6,1.0):
            D=run(F,fmu)
            print('fmu',fmu,'F',F,stats(D)); sys.stdout.flush()
HAS, SCE = .95, .4
