import numpy as np
# Fixed analytic profile and fixed domain [0,2pi). Only grid resolution varies.
# phi=2+sin(x)+.4*cos(3x)+.2*sin(5x)
# Exact integral of |phi'|^2 = pi*(1+1.2^2+1^2).
true=np.pi*(1+1.2**2+1)
old=None
print('N h Icentral Iforward Ispectral E-I identity_residual order')
for n in (32,64,128,256,512,1024):
 h=2*np.pi/n; x=h*np.arange(n)
 f=2+np.sin(x)+.4*np.cos(3*x)+.2*np.sin(5*x)
 p=np.roll(f,-1); m=np.roll(f,1)
 I=h*np.sum(((p-m)/(2*h))**2)
 E=h*np.sum(((p-f)/h)**2)
 D=h*np.sum(((p-2*f+m)/h**2)**2)
 k=2*np.pi*np.fft.fftfreq(n,d=h)
 S=h*np.sum(np.fft.ifft(1j*k*np.fft.fft(f)).real**2)
 err=E-I; residual=abs(err-h*h*D/4)
 order=float('nan') if old is None else np.log2(old/err)
 assert residual<1e-10 and abs(S-true)<1e-10 and I<=E+1e-12
 print(f'{n} {h:.8f} {I:.9f} {E:.9f} {S:.9f} {err:.9g} {residual:.3g} {order:.6f}')
 old=err
print('analytic',true)
