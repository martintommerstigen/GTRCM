"""Ray audit of specified isotropic metrics; no field equations inferred.

epsilon=A/b uses asymptotic impact parameter b and A=GM/c^2.
Quadrature follows a turning-point substitution with cancellation control.
"""
import json
import math
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq


def logn(u, eps, model, gamma=1.0):
    if model == 'exponential':
        return (1 + gamma) * eps * u
    x = eps * u / 2
    return 3 * math.log1p(x) - math.log1p(-x)


def bend(eps, model='exponential', gamma=1.0):
    # u=b/r, with turning point n(r0)=u0. This bracket selects
    # the weak-field outer turning point for all parameters used here.
    root = brentq(lambda u: logn(u, eps, model, gamma)-math.log(u),
                  0.999999, 1.5, xtol=5e-15)
    def integrand(theta):
        s, c = math.sin(theta), math.cos(theta)
        c2 = c*c
        du = -root*c2/(1+s)
        if model == 'exponential':
            dlog = (1+gamma)*eps*du
        else:
            dlog = 3*math.log1p(eps*du/(2+eps*root)) \
                   -math.log1p(-eps*du/(2-eps*root))
        return 1/math.sqrt(1+math.expm1(2*dlog)/c2)
    value, error = quad(integrand, 0, math.pi/2, epsabs=2e-13, epsrel=2e-13)
    return 2*value-math.pi, 2*error, root


def main():
    rows=[]
    for model, gamma in [('exponential',-1),('exponential',0),
                          ('exponential',1),('schwarzschild',1)]:
        for eps in [0.01,0.003,0.001,0.0003,0.0001]:
            delta,error,root=bend(eps,model,gamma)
            first=2*(1+gamma) if model=='exponential' else 4
            second=math.pi*(1+gamma)**2 if model=='exponential' else 15*math.pi/4
            rows.append(dict(model=model,gamma=gamma,epsilon=eps,
                angle_radians=delta,quadrature_error_estimate=error,
                turning_u=root,first_order_coefficient=first,
                second_order_expected=second,
                second_order_estimate=(delta-first*eps)/eps**2))
    # Exact Schwarzschild lapse in isotropic radius is not exp(-A/r).
    # This compares two complete metric ansatzes that agree at first order.
    solar_A=1476.6250385
    solar_b=695700000.0
    eps=solar_A/solar_b
    arcsec=180/math.pi*3600
    solar={}
    for model in ['exponential','schwarzschild']:
        d,e,r=bend(eps,model)
        solar[model]=dict(angle_arcsec=d*arcsec,
                          correction_over_4A_b_arcsec=(d-4*eps)*arcsec)
    result=dict(ray_checks=rows,illustrative_solar_parameters=dict(
        A_metres=solar_A,b_metres=solar_b,epsilon=eps),solar=solar,
        analytic_difference_second_order=math.pi/4)
    print(json.dumps(result,indent=2))
    Path(__file__).with_name('optical_results.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
