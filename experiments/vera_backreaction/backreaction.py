"""Sigrid: finite-pump completion of Vera's prescribed k oscillator.
Conditional Hamiltonian REP, not derived GTRCM dynamics. NumPy/SciPy.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp

EPS, OMEGA = .02, 2.
PERIOD = 2*np.pi/OMEGA
END = 50*PERIOD


def driven():
    def rhs(t,y):
        k = 1+EPS*np.cos(OMEGA*t)
        u,p,work = y
        kt = -EPS*OMEGA*np.sin(OMEGA*t)
        return p/k**4, -k*k*u, kt*(-2*p*p/k**5+k*u*u)
    t = np.linspace(0,END,20001)
    sol = solve_ivp(rhs,(0,END),[1.,0.,0.],method='DOP853',
                    rtol=2e-11,atol=2e-13,t_eval=t,max_step=PERIOD/50)
    assert sol.success
    k=1+EPS*np.cos(OMEGA*t)
    u,p,work=sol.y
    energy=p*p/(2*k**4)+.5*k*k*u*u
    return {'final_energy_ratio':float(energy[-1]/energy[0]),
            'supplied_work':float(work[-1]),
            'energy_minus_work_residual':float(np.max(abs(energy-energy[0]-work)))}


def closed(inertia, rtol=2e-10):
    def rhs(t,y):
        u,p,k,P=y
        return (p/k**4, -k*k*u, P/inertia,
                2*p*p/k**5-k*u*u-inertia*OMEGA**2*(k-1))
    def crossing(t,y): return y[2]-1
    crossing.direction=1
    def u_crossing(t,y): return y[0]
    u_crossing.direction=1
    t=np.linspace(0,END,20001)
    sol=solve_ivp(rhs,(0,60*PERIOD),[1.,0.,1+EPS,0.],method='DOP853',
                  rtol=rtol,atol=rtol/100,t_eval=t,
                  max_step=PERIOD/50,events=[crossing,u_crossing],dense_output=True)
    assert sol.success
    u,p,k,P=sol.y
    eu=p*p/(2*k**4)+.5*k*k*u*u
    ep=P*P/(2*inertia)+.5*inertia*OMEGA**2*(k-1)**2
    total=eu+ep
    bound=total[0]/eu[0]
    lower=1-np.sqrt(2*total[0]/(inertia*OMEGA**2))
    assert lower>0
    assert np.min(k)>=lower-1e-8
    assert max(eu)/eu[0]<=bound+1e-6
    residual=max(abs(total-total[0]))/total[0]
    assert residual<1e-7
    times=sol.t_events[0]
    assert len(times)>=51
    start,stop=times[0],times[50]
    sampled=sol.sol(np.linspace(start,stop,20001))
    us,ps,ks,Ps=sampled
    e_internal=ps*ps/(2*ks**4)+.5*ks*ks*us*us
    pump_internal=Ps*Ps/(2*inertia)+.5*inertia*OMEGA**2*(ks-1)**2
    all_error=max(abs(e_internal+pump_internal-total[0]))/total[0]
    assert all_error<1e-7
    u_times=sol.t_events[1]
    u_count=int(np.sum((u_times>start)&(u_times<=stop)))
    return {'pump_inertia':inertia,'initial_oscillator_energy':float(eu[0]),
            'initial_pump_energy':float(ep[0]),
            'exact_energy_ratio_upper_bound':float(bound),
            'sampled_max_energy_ratio':float(max(eu)/eu[0]),
            'final_energy_ratio':float(eu[-1]/eu[0]),
            'relative_total_energy_error':float(residual),
            'k_range':[float(min(k)),float(max(k))],
            'guaranteed_lower_k':float(lower),
            'internal_protocol':{
                'pump_cycles':50,'oscillator_positive_crossings':u_count,
                'oscillator_crossings_per_pump_cycle':u_count/50,
                'final_energy_over_initial_t0_energy':float(e_internal[-1]/eu[0]),
                'sampled_peak_energy_over_initial_t0_energy':float(max(e_internal)/eu[0]),
                'total_energy_relative_error':float(all_error),
                'definition':'first to 51st positive k=1 crossing; count positive u=0 crossings',
                'crossing_interval_range_in_REP_parameter':[float(min(np.diff(times[:51]))),float(max(np.diff(times[:51])))]}}


if __name__=='__main__':
    runs=[closed(i) for i in (1e4,1e5,1e6)]
    tight=closed(1e4,2e-12)
    delta=abs(tight['final_energy_ratio']-runs[0]['final_energy_ratio'])
    assert delta<1e-6
    print(json.dumps({'prescribed':driven(),'closed':runs,
                     'tight_tolerance_final_ratio_delta':delta,
                     'status':'chosen positive Hamiltonian, finite-time integration; no emergent clock or gravity derived'},indent=2))
