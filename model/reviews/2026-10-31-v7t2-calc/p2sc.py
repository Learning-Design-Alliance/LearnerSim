# No-feedback prediction of P2-SC once W is calibrated to R^2_M = T.
# Base (W=0, at calibrated s): R2b = R^2 of beta_M on (T_M,T_V); rb = r(beta_M,beta_V); V_M=V_V.
import numpy as np
for T in (.25,.224):
  print(f"target R2={T}")
  print("R2b   SDx   " + "  ".join(f"rb={rb:+.2f}(phi.5|phi*)" for rb in (-.11,-.2,-.3,-.4)))
  for R2b in (.3,.4,.5,.6,.75,.9):
    k=R2b/T            # (V+W^2)/V
    w2=k-1
    row=[]
    for rb in (-.11,-.2,-.3,-.4):
        p5=(rb+.5*w2)/k
        phistar=(.10*k-rb)/w2   # phi giving .10
        row.append(f"   {p5:+.3f} | {phistar:5.2f}     ")
    print(f"{R2b:.2f}  {np.sqrt(k):.2f}"+"".join(row))
# range of phi in [0,1] passing band -.05..25
print()
for R2b in (.4,.6,.9):
  k=R2b/.25; w2=k-1
  for rb in (-.11,-.3):
    phis=[p for p in np.linspace(0,1,1001) if -.05<= (rb+p*w2)/k <=.25]
    print(f"R2b={R2b} rb={rb}: phi passing band in [{min(phis):.2f},{max(phis):.2f}]" if phis else f"R2b={R2b} rb={rb}: none")
