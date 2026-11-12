"""R58/C105-C109: conditional two-body Gaussian contact and spatial-kernel gauge.

No P0-to-physics generation, no gravity model, no natural measurement.
Standard-library reproducibility, with independently integrated contact controls.
"""
import math
import unittest

SQRT2PI = math.sqrt(2.0 * math.pi)


def gaussian(x, variance):
    if variance <= 0:
        raise ValueError('variance must be positive')
    return math.exp(-x*x/(2.0*variance))/(SQRT2PI*math.sqrt(variance))


def pair_variance(var_i, var_j, kernel_variance):
    if min(var_i, var_j, kernel_variance) <= 0:
        raise ValueError('all variances must be positive')
    return var_i + var_j + kernel_variance


def potential(r, var_i, var_j, kernel_variance, charge_i=1.0, charge_j=1.0):
    return charge_i*charge_j*gaussian(r, pair_variance(var_i,var_j,kernel_variance))


def force_on_i(r, var_i, var_j, kernel_variance, charge_i=1.0, charge_j=1.0):
    """r=X_i-X_j; F_i=-dU/dr, F_j=-F_i."""
    variance = pair_variance(var_i,var_j,kernel_variance)
    return r/variance*potential(r,var_i,var_j,kernel_variance,charge_i,charge_j)


def spectral_amplitude(p, var_i, var_j, kernel_variance, charge_i=1.0, charge_j=1.0):
    return charge_i*charge_j*math.exp(-0.5*pair_variance(var_i,var_j,kernel_variance)*p*p)


def shift_gauge(variances, kernel_variance, delta):
    """var_i' = var_i+delta, kernel_var' = kernel_var-2delta."""
    vv=[v+delta for v in variances]
    kk=kernel_variance-2*delta
    if not vv or min(vv)<=0 or kk<=0:
        raise ValueError('gauge must preserve strictly positive Gaussian widths')
    return vv,kk


def simpson(f,a,b,n=4000):
    if n<=0 or n%2:
        raise ValueError('even positive quadrature size required')
    h=(b-a)/n
    return h/3.0*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))


def independent_convolution(r, vi, vj, vk):
    """Integrate rho_i(z) [rho_j*K](r+z) using one numerical integral."""
    inner=vj+vk
    extent=12.0*math.sqrt(vi+inner)+abs(r)
    return simpson(lambda z:gaussian(z,vi)*gaussian(r+z,inner),-extent,extent)


def rank_one_minor(p, vars_, kernel_var):
    a=spectral_amplitude(p,vars_[0],vars_[0],kernel_var)
    b=spectral_amplitude(p,vars_[0],vars_[1],kernel_var)
    c=spectral_amplitude(p,vars_[1],vars_[1],kernel_var)
    return a*c-b*b


def two_channel_minor(p, var_a, var_b, kernel_a, kernel_b):
    """Two independent Gaussian contact channels, unit charges in both."""
    def entry(i,j):
        return (spectral_amplitude(p,var_a[i],var_a[j],kernel_a)
                +spectral_amplitude(p,var_b[i],var_b[j],kernel_b))
    return entry(0,0)*entry(1,1)-entry(0,1)**2


def verlet_pair(x,y,vx,vy,mx,my,vi,vj,vk,dt,steps):
    if min(mx,my,dt)<=0 or steps<0:
        raise ValueError('masses, step must be positive')
    momentum0=mx*vx+my*vy
    energy0=0.5*mx*vx*vx+0.5*my*vy*vy+potential(x-y,vi,vj,vk)
    for _ in range(steps):
        f=force_on_i(x-y,vi,vj,vk)
        x_new=x+vx*dt+0.5*f/mx*dt*dt
        y_new=y+vy*dt-0.5*f/my*dt*dt
        f_new=force_on_i(x_new-y_new,vi,vj,vk)
        vx+=0.5*(f+f_new)/mx*dt
        vy-=0.5*(f+f_new)/my*dt
        x,y=x_new,y_new
    momentum1=mx*vx+my*vy
    energy1=0.5*mx*vx*vx+0.5*my*vy*vy+potential(x-y,vi,vj,vk)
    return (x,y,vx,vy), momentum1-momentum0, energy1-energy0


class ReciprocalKernelGaugeTests(unittest.TestCase):
    def test_exact_convolution_against_independent_quadrature(self):
        for vi,vj,vk,r in [(1,2,5,0.0),(1,2,5,0.8),(3,0.5,1,2.1)]:
            self.assertAlmostEqual(potential(r,vi,vj,vk),
                                   independent_convolution(r,vi,vj,vk),delta=2e-12)

    def test_force_is_potential_derivative(self):
        h=1e-5
        for r in (-1.2,0.0,0.7):
            numerical=-(potential(r+h,1,2,5)-potential(r-h,1,2,5))/(2*h)
            self.assertAlmostEqual(numerical,force_on_i(r,1,2,5),delta=2e-11)

    def test_recoil_and_total_momentum(self):
        (_, dp, de)=verlet_pair(0,1,0.1,-0.05,1.2,2.3,1,2,5,0.002,2000)
        self.assertAlmostEqual(dp,0.0,delta=1e-12)
        self.assertAlmostEqual(de,0.0,delta=2e-8)

    def test_gaussian_gauge_all_pairs_and_wavelengths(self):
        vv=[1,2,3,4]
        shifted, kk=shift_gauge(vv,5,1)
        for i in range(4):
            for j in range(4):
                for p in (0,0.2,1.0,2.3):
                    self.assertAlmostEqual(spectral_amplitude(p,vv[i],vv[j],5),
                                           spectral_amplitude(p,shifted[i],shifted[j],kk),delta=2e-15)
                for r in (-2,0,1.3):
                    self.assertAlmostEqual(potential(r,vv[i],vv[j],5),
                                           potential(r,shifted[i],shifted[j],kk),delta=2e-15)
                    self.assertAlmostEqual(force_on_i(r,vv[i],vv[j],5),
                                           force_on_i(r,shifted[i],shifted[j],kk),delta=2e-15)

    def test_same_trajectories_different_intrinsic_widths(self):
        v0=verlet_pair(-0.3,1.1,0.05,-0.07,1.2,2.3,1,2,5,0.002,2000)
        v1=verlet_pair(-0.3,1.1,0.05,-0.07,1.2,2.3,2,3,3,0.002,2000)
        for a,b in zip(v0[0],v1[0]):
            self.assertAlmostEqual(a,b,delta=2e-14)

    def test_rank_one_fourier_matrix(self):
        for p in (0.2,0.8,1.5):
            self.assertAlmostEqual(rank_one_minor(p,[1,2],5),0.0,delta=1e-15)

    def test_two_channel_interaction_breaks_rank_one(self):
        minor=two_channel_minor(1.0,[1,2],[2,1],5,1)
        self.assertGreater(minor,1e-6)

    def test_partial_calibration_identifies_only_differences(self):
        p=0.7
        vv=[1,2,3]
        for i in range(3):
            ratio=spectral_amplitude(p,vv[i],vv[1],5)/spectral_amplitude(p,vv[i],vv[2],5)
            self.assertAlmostEqual(ratio,math.exp(-0.5*(vv[1]-vv[2])*p*p),places=14)

    def test_unshared_width_change_is_detectable(self):
        original=potential(0.6,1,2,5)
        self.assertGreater(abs(original-potential(0.6,2,2,5)),1e-4)

    def test_invalid_gauges_and_parameters(self):
        with self.assertRaises(ValueError): shift_gauge([1,2],5,3)
        with self.assertRaises(ValueError): shift_gauge([1,2],5,-1)
        with self.assertRaises(ValueError): pair_variance(0,2,5)
        with self.assertRaises(ValueError): simpson(lambda x:x,0,1,3)


if __name__=='__main__':
    unittest.main(verbosity=2)
