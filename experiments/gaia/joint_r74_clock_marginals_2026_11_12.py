"""R74V original A/B event-indexed contextual memory readout (numerical DEM).

An independent sparse absorbing-jump computation on the exact 180-state
lift. Rates are imported directly from the unchanged R74V source; no
new parameter fitting or nature-data measurement. Iteration residual
bounds probability not yet absorbed at the next c-hop, NOT floating-
roundoff or physical model error. This is not a self-indexing detector.
"""
from collections import defaultdict
from math import fsum
import unittest

from experiments.gaia.joint_source_clock_counter_2026_11_12 import lifted_r74_edges
from experiments.vanja.r74v.reversible_flag import START, STATES


def event_marginals(variant, n=3, cutoff=1e-13):
    if variant not in ("A","B") or not isinstance(n,int) or not 1<=n<=12:
        raise ValueError("invalid variant or n")
    if not 0<cutoff<1e-6:
        raise ValueError("invalid residual cutoff")
    graph=lifted_r74_edges(variant)
    transitions={}
    for (i,m),neighbors in graph.items():
        total=sum(neighbors.values())
        transitions[(i,m)]=tuple(
            ((j,mm), float(rate/total), STATES[i][1]!=STATES[j][1])
            for (j,mm),rate in neighbors.items())
    current={(START,0):1.0}
    observations=[]
    for event_idx in range(1,n+1):
        pending=current
        result=defaultdict(float)
        for it in range(5000):
            next_pending=defaultdict(float)
            for state,p in pending.items():
                if not p:
                    continue
                for nxt,ratio,is_clock in transitions[state]:
                    if is_clock:
                        result[nxt] += p*ratio
                    else:
                        next_pending[nxt] += p*ratio
            pending=next_pending
            residual=fsum(pending.values())
            if residual < cutoff:
                break
        else:
            raise RuntimeError("next clock event did not converge")
        total=fsum(result.values())
        if not 1-1e-10 < total < 1+1e-10:
            raise RuntimeError("lost absorbed mass")
        observations.append({"event":event_idx,
                            "p_memory_one":fsum(p for (i,m),p in result.items() if m==1),
                            "residual":residual, "total":total,"iterations":it+1})
        current=result
    return tuple(observations)


class R74MarginalTests(unittest.TestCase):
    def test_original_r74_a_clock_conditional_memory(self):
        v=event_marginals("A")
        self.assertAlmostEqual(v[0]["p_memory_one"],0.34085854510033,places=10)
        self.assertAlmostEqual(v[1]["p_memory_one"],0.38981241077594,places=10)
        self.assertAlmostEqual(v[2]["p_memory_one"],0.42806701750117,places=10)
        self.assertGreater(v[2]["p_memory_one"]-v[0]["p_memory_one"],0.08)

    def test_original_r74_b_clock_conditional_memory(self):
        v=event_marginals("B")
        self.assertAlmostEqual(v[0]["p_memory_one"],0.42683818305538,places=10)
        self.assertAlmostEqual(v[1]["p_memory_one"],0.41108659304635,places=10)
        self.assertAlmostEqual(v[2]["p_memory_one"],0.45286215716767,places=10)
        self.assertGreater(v[2]["p_memory_one"]-v[0]["p_memory_one"],0.02)

    def test_source_clock_coupling_changes_memory_trajectory(self):
        a,b=event_marginals("A"),event_marginals("B")
        # The source law affects the memory signal. It does not make one
        # law a physical consequence or a prediction of natural constants.
        self.assertGreater(abs(a[0]["p_memory_one"]-b[0]["p_memory_one"]),0.08)
        self.assertGreater(abs(a[2]["p_memory_one"]-b[2]["p_memory_one"]),0.02)
        for run in (a,b):
            for row in run:
                self.assertLess(row["residual"],1e-13)
                self.assertLess(abs(row["total"]-1),1e-10)

    def test_invalid_probes(self):
        for args in (("C",3),("A",0),("B",13)):
            with self.assertRaises(ValueError):
                event_marginals(*args)
        with self.assertRaises(ValueError):
            event_marginals("A",cutoff=1)


if __name__=="__main__":
    unittest.main(verbosity=2)
