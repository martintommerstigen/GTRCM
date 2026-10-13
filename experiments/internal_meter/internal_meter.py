"""GTRCM REP: internal meter, backreaction and comparison protocols.

Run: python internal_meter.py
Requires numpy and scipy. Prints the complete numerical report as JSON.
No physical units or empirical fit are claimed. All initial values are zero.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp

TAU = 2 * np.pi

def field(y, coupling=1.0, history=0.22, backreaction=True):
    e, g, m, h = y
    a = coupling * 1.25 * np.sin(e-m)
    b = coupling * 0.65 * np.sin(g-m)
    return np.array([6-a if backreaction else 6,
                     .85-b if backreaction else .85,
                     5.6/(1+history*np.tanh(h))+a+b,
                     .04*coupling*(1.25*(1-np.cos(e-m))
                                    +.65*(1-np.cos(g-m)))])

def integrate(coupling=1., history=.22, backreaction=True,
              clock=2, cycles=100, direct=False, gauge=False, rtol=2e-11):
    f = lambda y: field(y, coupling, history, backreaction)
    target = TAU*cycles
    if direct:
        rhs = lambda s,y: f(y)/f(y)[clock]
        sol = solve_ivp(rhs, (0,target), np.zeros(4), method='DOP853',
                        rtol=rtol, atol=rtol/100)
        assert sol.success
        return sol.y[:,-1]
    def event(s,y):
        return y[clock]-target
    event.terminal = True
    event.direction = 1
    # A strictly positive common factor changes parameterization, not orbits.
    rhs = lambda s,y: f(y)*(1+.3*np.sin(s) if gauge else 1.)
    sol = solve_ivp(rhs, (0,2000), np.zeros(4), events=event,
                    method='DOP853', rtol=rtol, atol=rtol/100)
    assert sol.success and len(sol.y_events[0]) == 1
    return sol.y_events[0][0]

def row(y):
    e,g,m,h=y
    return dict(N_e=e/TAU, N_g=g/TAU, N_m=m/TAU,
                e_over_g=e/g, h=h)

def main():
    report = {'assumptions': {'initial_state':[0,0,0,0],
              'method':'DOP853', 'rtol':2e-11, 'atol':2e-13,
              'endpoint':'100 internal meter cycles'}}
    variants = [('uncoupled',0.,0.,True),
                ('coupled_no_history_feedback',1.,0.,True),
                ('coupled_history_feedback',1.,.22,True),
                ('one_way_meter',1.,.22,False)]
    report['variants']={name:row(integrate(c,h,b)) for name,c,h,b in variants}
    full=integrate()
    report['checks']={
        'direct_meter_max_phase_error':float(np.max(np.abs(full[:3]-integrate(direct=True)[:3]))),
        'positive_gauge_max_phase_error':float(np.max(np.abs(full[:3]-integrate(gauge=True)[:3]))),
        'tighter_tolerance_max_phase_error':float(np.max(np.abs(full[:3]-integrate(rtol=2e-12)[:3])))}
    e,g,m,h=full
    report['checks']['same_endpoint_ratio_composition_error']=float(abs((e/m)/(g/m)-e/g))
    report['different_endpoints']={label:row(integrate(clock=i))
                                  for label,i in [('100_e_cycles',0),('100_g_cycles',1)]}
    report['coupling_sweep']={str(c):row(integrate(coupling=c)) for c in [0,.25,.5,.75,1,1.5,2]}
    report['clock_sufficient_positive_bound_at_coupling_1']=5.6/1.22-1.9
    # The positivity bound is sufficient, not necessary: do not report its
    # failure as an observed reversal of the meter.
    report['sufficient_bound_zero_coupling']=5.6/(1.22*1.9)
    assert max(report['checks'].values()) < 1e-6
    print(json.dumps(report,indent=2))

if __name__ == '__main__':
    main()
