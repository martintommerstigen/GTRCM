import numpy as np
import original_falsify_shared_density as orig
p=orig.Params()
f=orig.simulate_batch(24,12345,p)
q=(f*f).sum(axis=1)
i=orig.translational_inertia(f)
e=((np.roll(f,-1,axis=-1)-f)**2).sum(axis=1)
b=orig.erasure_barrier(f,p)
c=orig.count_active_components(f)
alive=q>1e-6
print('alive',alive.sum())
for name,a in [('central',i),('forward',e),('erasure',b)]:
 print(name,'corr_density',orig.correlation(q[alive],a[alive]),'corr_components',orig.correlation(c[alive],a[alive]))
print('corr central/forward',orig.correlation(i[alive],e[alive]))
print('forward/central range',min(e[alive]/i[alive]),max(e[alive]/i[alive]))
for j in (5,10): print('replica',j,'Q',q[j],'I',i[j],'E',e[j])
for name,a in [('central',i),('forward',e)]:
 print(name,'replicas 5,10 relative diff',abs(a[5]-a[10])/(.5*(a[5]+a[10])))
np.savez('historical_profiles.npz',profiles=f,Q=q,I=i,E=e,barrier=b,components=c)
