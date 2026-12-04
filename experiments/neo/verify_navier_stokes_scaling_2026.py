#!/usr/bin/env python3
"""Neo/GTRCM: exact sanity-check of leading exponents in OpenAI's 2026
Navier-Stokes blowup paper. Known exponent algebra, NOT validation of the PDE
construction, Lean certificate, or Clay prize determination.

Run: python3 verify_scaling.py
Authoring context: Neo within Martin Tømmerstigen's GTRCM programme.
"""
from fractions import Fraction as F
from json import dumps


def viscosity_rescaling():
    """Given a viscosity-one solution, u_nu(x,t)=sqrt(nu)*u(x/sqrt(nu),t)."""
    # Each quantity is its exponent in viscosity nu after y=x/sqrt(nu).
    velocity = F(1, 2)
    spatial_derivative = -F(1, 2)
    pressure = F(1)
    time_term = velocity
    convection = velocity + velocity + spatial_derivative
    viscous_laplacian = F(1) + velocity + 2 * spatial_derivative
    pressure_gradient = pressure + spatial_derivative
    divergence = velocity + spatial_derivative
    kinetic_energy_integral = 2 * velocity + 3 * F(1, 2)
    assert (time_term, convection, viscous_laplacian, pressure_gradient) == (F(1, 2),)*4
    assert divergence == 0
    assert kinetic_energy_integral == F(5, 2)
    return {"all_NS_term_exponents_in_nu": "1/2", "divergence_exponent": "0",
            "L2_energy_integral_exponent": str(kinetic_energy_integral),
            "status": "PASS; algebraic rescaling, not a PDE existence proof"}


def check(h):
    h = F(h)
    assert 0 < h < F(1,100)
    radial_length = F(1,2)
    axial_length = F(1,2) - h
    angular_speed = -F(1,2) - h
    radial_speed = -F(1,2)
    volume = 2 * radial_length + axial_length
    kinetic = volume + 2 * angular_speed
    reynolds_theta = angular_speed + radial_length
    reynolds_radial = radial_speed + radial_length
    axial_to_radial_diffusion = 2 * radial_length - 2 * axial_length
    assert volume == F(3,2) - h
    assert kinetic == F(1,2) - 3*h > 0
    assert reynolds_theta == -h < 0
    assert reynolds_radial == 0
    assert axial_to_radial_diffusion == 2*h > 0
    assert angular_speed < 0
    return {"h": str(h), "volume_exponent": str(volume),
            "kinetic_energy_exponent": str(kinetic),
            "tangential_velocity_exponent": str(angular_speed),
            "azimuthal_Re_exponent": str(reynolds_theta),
            "radial_Re_exponent": str(reynolds_radial),
            "axial_to_radial_diffusion_ratio_exponent": str(axial_to_radial_diffusion),
            "speed_diverges": True, "core_kinetic_energy_vanishes": True}


if __name__ == "__main__":
    examples = [check(h) for h in (F(1,200), F(1,300), F(1,1000))]
    print(dumps({"status":"PASS","viscosity_scaling":viscosity_rescaling(),
      "examples":examples,
      "scope":"Exact exponent algebra in source paper section 2.1; not a PDE theorem",
      "important_missing":"Full nonlinear residual-force smoothness at singularity"},indent=2))
