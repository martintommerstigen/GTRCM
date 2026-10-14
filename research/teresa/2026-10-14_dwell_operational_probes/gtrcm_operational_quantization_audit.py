#!/usr/bin/env python3
"""GTRCM operative-prøve, 2026-10-14: discretization from probing vs physical dynamics.

NOT ontology or a derivation of gravity. A continuous periodic diffusion is
chosen, then quantitatively compared with finite observational partitions.
Its reversible lattice approximation is only a numerical method, not ontology.
One optional invasive probe explicitly changes internal state distribution.

Dependencies: numpy, scipy.
"""
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import i0, i1
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

BETA = 2.0
D = 1.0
L = 2 * math.pi
N = 64
h = L / N
x = ((np.arange(N) * h + math.pi) % (2*math.pi)) - math.pi
k = np.exp(BETA * np.cos(x))
alpha = 1 / k


def continuum_integral(a, b):
    return quad(lambda theta: math.exp(BETA * math.cos(theta)), a, b,
                epsabs=1e-13, epsrel=1e-13)[0] / (L*i0(BETA))


def generator(edge_conductances=None):
    """Row generator with W(i->i+-1)=D*c_edge/(k_i*h*h).

    c_edge[i] is conductance between i and (i+1)%N and is symmetric.
    """
    cs = np.ones(N) if edge_conductances is None else np.asarray(edge_conductances)
    Q = np.zeros((N,N))
    for i in range(N):
        right = (i+1)%N
        left = (i-1)%N
        Q[i,right] = D*cs[i]/(k[i]*h*h)
        Q[i,left] = D*cs[left]/(k[i]*h*h)
        Q[i,i] = -Q[i,right]-Q[i,left]
    return csr_matrix(Q)


def evolve(probs, Q, dt):
    p=expm_multiply(Q.T*dt, probs)
    assert abs(np.sum(p)-1)<1e-10
    return p


def exit_time_of_A(Q, A):
    ii=np.flatnonzero(A)
    M=Q.toarray()[np.ix_(ii,ii)]
    times = np.linalg.solve(-M,np.ones(len(ii)))
    all_t=np.zeros(N)
    all_t[ii]=times
    return all_t


def uniform_reset_within_A(p,A):
    # Conditional, invasive instrument: preserve observed A vs B but erase
    # information about position inside A or B, uniformly distributing it.
    p2=np.empty(N)
    p2[A]=p[A].sum()/A.sum()
    p2[~A]=p[~A].sum()/(~A).sum()
    return p2


def main():
    result={}
    continuous={
      'beta': BETA,
      'mean_cos_exact':float(i1(BETA)/i0(BETA)),
      'rate_ratio_at_zero_and_pi':float(math.exp(-2*BETA)),
      'dwell_ratio_at_zero_and_pi':float(math.exp(2*BETA)),
      'event_weighted_mean_cos':0,
      'time_weighted_mean_cos':float(i1(BETA)/i0(BETA)),
      'fixed_window_P_time_abs_x_le_pi_over_4':float(continuum_integral(-math.pi/4,math.pi/4)),
      'fixed_window_P_event_abs_x_le_pi_over_4':0.25,
    }
    result['continuous']=continuous
    pi=k/np.sum(k)
    pi_event=np.ones(N)/N
    result['convergence']={
        'grid_mean_cos': float(np.dot(pi,np.cos(x))),
        'grid_error_vs_exact':float(abs(np.dot(pi,np.cos(x))-continuous['mean_cos_exact'])),
        'pi_time_mean_rate':float(np.dot(pi,alpha)),
        'rate_mean_uniform_events':float(np.mean(alpha)),
        'pi_event_mean_cos':float(np.mean(np.cos(x))),
    }
    result['bins']=[]
    # Measurement's operational central bin width varies with probe resolution.
    for m in [4,8,16,32,64]:
        w=L/m
        central=continuum_integral(-w/2,w/2)
        other=continuum_integral(0,w)
        result['bins'].append({
          'bins':m,'window_width':w,
          'center_bin_prob_time':float(central),
          'center_bin_prob_event':1/m,
          'center_bin_density_time':float(central/w),
          'center_bin_prob_shifted_by_half_bin':float(other),
          'center_bin_prob_time_over_event':float(central*m)
        })

    # Inferring a spatial response from binned occupancies changes with
    # the probe's bin width, even though the continuous source is unchanged.
    result['gradient_from_bins']=[]
    for m in (4,8,16,32,64,128):
        w=L/m
        def center_p(j):
            return continuum_integral((j-.5)*w,(j+.5)*w)
        j=m//4   # x=pi/2, exact derivative of beta*cos(x) = -beta
        inferred=(math.log(center_p(j+1)/w)-math.log(center_p(j-1)/w))/(2*w)
        result['gradient_from_bins'].append({
           'number_of_bins':m,
           'inferred_q_gradient_at_pi_over_2':float(inferred),
           'exact_q_gradient':-BETA,
           'relative_error':float(abs(inferred+BETA)/BETA),
        })

    # Aliasing: same smooth, physical perturbation; chosen sector count and
    # sector ORIGIN can completely hide or display it.
    alias=[]
    perturbation_L=64.
    physical_mode=8
    spatial_freq=2*math.pi*physical_mode/perturbation_L
    perturbation_amp=.1
    for bins_count in (4,8,16,32,64):
        width=perturbation_L/bins_count
        for offset in (0.0,0.5):
            shift=width*offset
            vals=[1+perturbation_amp*(
                    math.sin(spatial_freq*((j+1)*width-shift))-
                    math.sin(spatial_freq*(j*width-shift))
                )/(spatial_freq*width) for j in range(bins_count)]
            alias.append({'bins':bins_count, 'offset_in_bin_widths':offset,
                         'min_measured':float(min(vals)),
                         'max_measured':float(max(vals)),
                         'measured_half_range':float((max(vals)-min(vals))/2)})
    result['aliasing_quantizer']=alias

    Q=generator()
    # Check probability conservation and detailed balance exactly numerically.
    err_balance=float(np.max(np.abs(Q.T@pi)))
    assert err_balance<1e-12,err_balance
    result['stationarity']={
       'max_abs_stationary_residual':err_balance,
       'mean_drift_x_per_unit_t_interior_grid':0.0,
       'ratio_peak_to_trough_pi_time':float(pi[0]/pi[N//2]),
       'ratio_peak_to_trough_pi_event':float(pi_event[0]/pi_event[N//2]),
       'pi_time_dot_rate_spread':float(np.ptp(pi / k)),
    }

    # A = right semi-circle; two microstates produce the exact same readout
    # yet very different future transition probabilities.
    A=(x>=-math.pi/2-1e-12) & (x<math.pi/2-1e-12)
    idx_center=0
    idx_boundary=N//4-1
    dt=.08
    p0=np.eye(1,N,idx_center).flatten()
    pb=np.eye(1,N,idx_boundary).flatten()
    at_center=evolve(p0,Q,dt)
    at_boundary=evolve(pb,Q,dt)
    center_to_B=1-at_center[A].sum()
    boundary_to_B=1-at_boundary[A].sum()
    # Invasive probe before vs after finite physical evolution.
    prob_invasive_before=1-evolve(uniform_reset_within_A(pb,A),Q,dt)[A].sum()
    prob_invasive_after=1-uniform_reset_within_A(evolve(pb,Q,dt),A)[A].sum()
    result['probe_non_lumpability']={
        'dt':dt,
        'same_macro_initial':'A',
        'center_x':float(x[idx_center]),
        'near_boundary_x':float(x[idx_boundary]),
        'P_B_after_dt_center':float(center_to_B),
        'P_B_after_dt_near_boundary':float(boundary_to_B),
        'factor':float(boundary_to_B/center_to_B),
        'P_B_probe_reset_then_evolve':float(prob_invasive_before),
        'P_B_evolve_then_probe_reset':float(prob_invasive_after),
        'noncommuting_difference':float(prob_invasive_before-prob_invasive_after)
    }
    # Same effective clock rate and the same time occupation, but different
    # symmetric transport conductances, giving different mean escape times.
    # Low-conductance edges where A/B meet (two boundaries on the ring).
    slow_edges=np.ones(N)
    for i in range(N):
        if A[i] != A[(i+1)%N]:
            slow_edges[i]=.1
    Q2=generator(slow_edges)
    err_balance_2=float(np.max(np.abs(Q2.T@pi)))
    assert err_balance_2<1e-12
    exit_fast=exit_time_of_A(Q,A)
    exit_slow=exit_time_of_A(Q2,A)
    result['same_clock_different_exit']={
        'same_k_everywhere':True,
        'same_stationary_occupation':True,
        'stationarity_residual_weak_boundary':err_balance_2,
        'escape_from_center_original':float(exit_fast[idx_center]),
        'escape_from_center_weak_edges':float(exit_slow[idx_center]),
        'escape_time_ratio':float(exit_slow[idx_center]/exit_fast[idx_center]),
        'edge_conductance_ratio':0.1,
    }
    # A resolution audit: a single weak edge c=.1 is NOT the same physical
    # interface as the grid is refined. Its effective contact resistance
    # R=h*(1/c-1) shrinks with h. Hold R fixed instead: c=h/(h+R).
    def escape_comparison(n):
        hh=L/n
        xx=((np.arange(n)*hh+math.pi)%(L))-math.pi
        kk=np.exp(BETA*np.cos(xx))
        aa=(xx>=-math.pi/2-1e-12)&(xx<math.pi/2-1e-12)
        ix=np.flatnonzero(aa)
        j0=int(np.flatnonzero(ix==0)[0])
        def escape(c):
            edge=np.ones(n)
            for i in range(n):
                if aa[i]!=aa[(i+1)%n]:edge[i]=c
            local=np.zeros((n,n))
            for i in range(n):
                right=(i+1)%n;left=(i-1)%n
                local[i,right]=edge[i]/(kk[i]*hh**2)
                local[i,left]=edge[left]/(kk[i]*hh**2)
                local[i,i]=-local[i,right]-local[i,left]
            return float(np.linalg.solve(-local[np.ix_(ix,ix)],np.ones(len(ix)))[j0])
        r_contact=9*(L/64)
        base=escape(1)
        naive=escape(.1)
        corrected=escape(hh/(hh+r_contact))
        return {'cells':n,'baseline_MFPT':base,
                'naive_fixed_edge_c_MFPT':naive,
                'fixed_contact_resistance_MFPT':corrected,
                'naive_ratio':naive/base,
                'corrected_ratio':corrected/base}
    result['resolution_robustness']=[escape_comparison(n) for n in (16,32,64,128,256)]

    print(json.dumps(result,ensure_ascii=False,indent=2))
    path=Path(__file__).with_name('gtrcm_operational_quantization_results.json')
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':
    main()
