"""C1 item-memory, check round 2: does the multiscale rival (cascade.CFacts, constants as committed) predict an order
reversal between two gaps of a common grid as the retention interval grows from 70 to 350 days? (The world's form
cannot: with the component level fixed, final recall depends on the gap only through the stability after session 2,
and retrievability rises with stability at every RI, so the gaps' order is the same at every RI.) Same two-session
paradigm as facts.sp2; recall pooled over seeds 0-9. Reads no target statistic. Usage (from
model): python3 diag/c1_itemmem_order.py [mcm|facts|world]"""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import world as W
import facts as F
import cascade as CA
GAPS = [7, 14, 21, 28, 42, 56, 105]


class WorldForm(F.Facts):
    """world.py's item term on a fixed component: logit = MEM_FAST e^(-lag/MEM_FAST_DAYS) + MEM_DUR R - difficulty
    (facts.Facts uses logit(R) in place of MEM_DUR R; everything else, the stability rules included, as facts.py)."""
    def state(self, t, fast=True):
        self.drift(t)
        R = np.where(self.S > 0, W.retrievability(self.S, t - self.rev), 0.0)
        boost = W.MEM_FAST * np.exp(-(t - self.seen) / W.MEM_FAST_DAYS) if fast else 0.0
        return W.MEM_DUR * R + boost - self.diff


MODELS = {"mcm": CA.CFacts, "facts": F.Facts, "world": WorldForm}
MODEL = sys.argv[1] if len(sys.argv) > 1 else "mcm"
acc = {70: np.zeros(len(GAPS)), 350: np.zeros(len(GAPS))}
for seed in range(10):
    ability = F.learners(W.build(seed))
    for ri in acc:
        rng = np.random.default_rng(7900 + seed); n = len(ability)
        every = np.ones(n, bool)
        for j, g in enumerate(GAPS):  # every learner meets every gap on a separate fact copy: run the arm on all learners
            g_f = MODELS[MODEL](n, ability, 1.0, np.random.default_rng(7900 + seed)); g_f.study(0.0, every)
            for k in range(3):
                g_f.retrieve(0.01 * (k + 1), every)
            g_f.retrieve(g + 0.05, every)
            acc[ri][j] += g_f.p_recall(g + 0.05 + ri).mean() / 10
for ri, m in acc.items():
    print(MODEL, "RI", ri, "argmax gap", GAPS[int(np.argmax(m))], " ".join(f"{g}:{v:.4f}" for g, v in zip(GAPS, m)))
