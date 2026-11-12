"""Joint source-clock contact versus a clock-only tree: exact finite counter control.

Origin: independent follow-up to R76V's conditional tree-edge counter no-go.
R76V ALREADY proved that F(c->d) with inverse reverse updates on a
clock tree is endpoint-only. This experiment deliberately drops ONLY
the restriction "independent of all other physical coordinates".
A source variable k can alter the register update on a clock edge.

Do not confuse path sensitivity with a physical autonomous n-th-event
selector, permanent recording, a new physical law or GTRCM-GEN.
All state spaces, transition rates, initial preparations and readout
conventions are selected REP assumptions.
"""
from collections import deque
from fractions import Fraction as F
import unittest

from experiments.vanja.r74v.reversible_flag import (
    STATES as R74_STATES, rates as r74_rates, stationary as r74_pi,
)

STATES = tuple((k,c,m) for k in range(2) for c in range(2)
               for m in range(2))
START = (0,0,0)


def small_edges(k_rate=1, clock_rate=1, contextual=True):
    """Eight-state reversible CTMC, source and clock both two-state.

    Clock c has one undirected edge, hence a TREE. k independently
    flips; its current value controls whether a c-hop toggles memory.
    Every transition has its exact reverse with the same positive rate.
    """
    a, b = F(k_rate), F(clock_rate)
    if a < 0 or b <= 0:
        raise ValueError("negative source rate or nonpositive clock rate")
    q = {}
    for k,c,m in STATES:
        targets = {}
        if a:
            targets[(1-k,c,m)] = a
        mm = m ^ (k if contextual else 1)
        targets[(k,1-c,mm)] = b
        q[(k,c,m)] = targets
    return q


def event_kernel(k_rate=1,clock_rate=1):
    """Exact source readout at next clock hop; no external clock duration.

    This resolvent is a standard competing-rates calculation, not an
    autonomously embodied n-th event counter.
    """
    a,b=F(k_rate),F(clock_rate)
    if a<0 or b<=0:
        raise ValueError("bad rates")
    return (a+b)/(b+2*a), a/(b+2*a)


def distribution_after_events(n, *, contextual=True, k_rate=1, clock_rate=1):
    """Exact distribution of (k,c,m) at mathematically selected n-th hop."""
    if not isinstance(n,int) or isinstance(n,bool) or n<0:
        raise ValueError("invalid event index")
    stay,flip=event_kernel(k_rate,clock_rate)
    state={START:F(1)}
    for _ in range(n):
        new={}
        for (k,c,m),prob in state.items():
            for kk,p in ((k,stay),(1-k,flip)):
                if not p:
                    continue
                mm = m ^ (kk if contextual else 1)
                key=(kk,1-c,mm)
                new[key] = new.get(key,F(0))+prob*p
        state=new
    return state


def probability_m1(n, **kwargs):
    return sum((p for (k,c,m),p in
                distribution_after_events(n,**kwargs).items() if m),
               F(0))


def lifted_r74_edges(variant):
    """Lift unchanged R74V 90-state A/B rates to 180 states.

    Source k==1 is the *context* controlling c-edge toggle. All
    nonclock transitions keep m fixed. No counter-only transitions,
    no added c clock edge, and no rate depends on m.
    """
    q = r74_rates(variant)
    lifted={}
    for i, (k,c,d,w) in enumerate(R74_STATES):
        for m in range(2):
            edges={}
            for j,rate in q[i].items():
                other_k,other_c,other_d,other_w = R74_STATES[j]
                assert not (other_c!=c and other_k!=k)
                mm = m ^ (1 if other_c!=c and k==1 else 0)
                edges[(j,mm)]=rate
            lifted[(i,m)] = edges
    return lifted


def reachable(q,start):
    seen={start}
    todo=deque([start])
    while todo:
        x=todo.popleft()
        for y in q[x]:
            if y not in seen:
                seen.add(y);todo.append(y)
    return seen


def follow_full_path(path):
    """Path through R74V *base* states, returning updated counter bit.

    Caller supplies actual adjacent physical states; this method does not
    assume an external source/clock selector beyond specifying a test path.
    """
    q=r74_rates('A')
    from experiments.vanja.r74v.reversible_flag import IX
    m=0
    for old,new in zip(path,path[1:]):
        i,j=IX[old],IX[new]
        if j not in q[i]:
            raise ValueError("missing actual R74V transition")
        if old[1]!=new[1] and old[0]==1:
            m ^= 1
    return m


class JointClockContactTests(unittest.TestCase):
    def test_existing_clock_projection_remains_a_tree(self):
        q=small_edges()
        c_edges={(c,1-c) for k,c,m in STATES
                 for k2,c2,m2 in q[(k,c,m)] if c2!=c}
        self.assertEqual(c_edges,{(0,1),(1,0)})
        self.assertEqual(len(q),8)

    def test_exact_detailed_balance_and_connected_lift(self):
        q=small_edges()
        self.assertEqual(len(reachable(q,START)),8)
        pi={s:F(1,8) for s in STATES}
        self.assertEqual(sum(pi.values()),F(1))
        for x,edges in q.items():
            for y,r in edges.items():
                self.assertEqual(pi[x]*r,pi[y]*q[y][x])

    def test_source_conditioned_register_retains_statistical_hop_difference(self):
        self.assertEqual(probability_m1(1),F(1,3))
        self.assertEqual(probability_m1(3),F(4,9))
        self.assertEqual(probability_m1(3)-probability_m1(1),F(1,9))
        self.assertEqual(sum(distribution_after_events(3).values()),F(1))

    def test_clock_only_memory_obeys_r76_tree_obstruction(self):
        self.assertEqual(probability_m1(1,contextual=False),F(1))
        self.assertEqual(probability_m1(3,contextual=False),F(1))
        self.assertEqual(probability_m1(2,contextual=False),F(0))

    def test_no_source_dynamics_no_joint_loop_memory(self):
        self.assertEqual(probability_m1(1,k_rate=0),F(0))
        self.assertEqual(probability_m1(3,k_rate=0),F(0))
        self.assertEqual(len(reachable(small_edges(k_rate=0),START)),2)

    def test_small_model_exact_same_endpoints_different_history(self):
        q=small_edges()
        short=((0,0,0),(0,1,0))
        long=((0,0,0),(0,1,0),(1,1,0),
              (1,0,1),(0,0,1),(0,1,1))
        for route in (short,long):
            for a,b in zip(route,route[1:]):
                self.assertIn(b,q[a])
        self.assertEqual(short[-1][:2],long[-1][:2])
        self.assertNotEqual(short[-1][2],long[-1][2])
        self.assertEqual(sum(a[1]!=b[1] for a,b in zip(long,long[1:])),3)

    def test_r74_actual_both_models_project_to_original(self):
        for variant in ('A','B'):
            base=r74_rates(variant)
            q=lifted_r74_edges(variant)
            self.assertEqual(len(q),180)
            for (i,m),edges in q.items():
                self.assertEqual({j:r for (j,mm),r in edges.items()},base[i])

    def test_r74_exact_detailed_balance_and_full_counter_connectivity(self):
        pi=r74_pi()
        for variant in ('A','B'):
            q=lifted_r74_edges(variant)
            for (i,m),edges in q.items():
                for (j,mm),r in edges.items():
                    self.assertEqual(pi[i]*r/F(2),
                                     pi[j]*q[(j,mm)][(i,m)]/F(2))
            from experiments.vanja.r74v.reversible_flag import START as R74_START
            self.assertEqual(len(reachable(q,(R74_START,0))),180)

    def test_r74_existing_square_is_nonthivial_not_added_clock_cycle(self):
        x=(0,0,0,0)
        y=(0,1,0,0)
        z=(1,1,0,0)
        a=(1,0,0,0)
        q=lifted_r74_edges('A')
        # One direct c-hop vs same base endpoints after 3 c-hops and
        # two source flips, with a nontrivial holonomy around k-c square.
        direct=(x,y)
        detour=(x,y,z,a,x,y)
        self.assertEqual(follow_full_path(direct),0)
        self.assertEqual(follow_full_path(detour),1)
        self.assertEqual(sum(a[1]!=b[1] for a,b in zip(detour,detour[1:])),3)
        self.assertEqual(direct[0],detour[0])
        self.assertEqual(direct[-1],detour[-1])
        from experiments.vanja.r74v.reversible_flag import IX
        self.assertIn((IX[y],0),q[(IX[x],0)])  # c hop at k==0 keeps memory

    def test_invalid_probes(self):
        for n in (-1,1.5,True):
            with self.assertRaises(ValueError):
                distribution_after_events(n)
        with self.assertRaises(ValueError):
            small_edges(k_rate=-1)
        with self.assertRaises(ValueError):
            distribution_after_events(1,clock_rate=0)
        with self.assertRaises(ValueError):
            follow_full_path(((0,0,0,0),(4,2,1,2)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
