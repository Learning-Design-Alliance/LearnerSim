"""Draft's step 1 (slip -> O1/O2) versus answer_kind (slip on a trap MC item goes through elimination)."""
import numpy as np, sys
sys.path.insert(0, '.')
from v7u2_toy import run
for fmu in (0.5, 1.0, 1.5):
    a = run(0.6, fmu, draft_slip=False); b = run(0.6, fmu, draft_slip=True)
    tm = a['trap'] & a['mc']; mc = a['mc']
    for name, sel in (('trap MC', tm), ('all MC', mc)):
        sa = [(a['opt'][:, sel] == 0).mean(), (a['opt'][:, sel] == 1).mean(), (a['opt'][:, sel] >= 2).mean()]
        sb = [(b['opt'][:, sel] == 0).mean(), (b['opt'][:, sel] == 1).mean(), (b['opt'][:, sel] >= 2).mean()]
        print(f'fmu {fmu} {name}: answer_kind R/M/O {np.round(sa,3)}  draft {np.round(sb,3)}  max|diff| {np.max(np.abs(np.subtract(sa,sb))):.3f}')
