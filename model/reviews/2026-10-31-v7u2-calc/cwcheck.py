"""Force consensually wrong items (strong, prevalent fragments; early-year shares of limit) and look at CW gamma
and CONS under the null, lambda alone and the fitted mixture."""
import numpy as np, sys
sys.path.insert(0, '.')
import v7u2_toy_cw as T
T.HAS, T.SCE = .95, .4
for fmu, F in ((-0.5, 1.5), (0.0, 1.5), (0.0, 2.0)):
    D = T.run(F, fmu)
    print('fmu', fmu, 'F', F, T.stats(D))
