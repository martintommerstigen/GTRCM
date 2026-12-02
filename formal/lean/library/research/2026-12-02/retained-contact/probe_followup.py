from pathlib import Path
# import the exact definitions without rerunning the first sweep
exec(Path(__file__).with_name('control.py').read_text().split('D=list(map(F,')[0])
t,y,c,b,E,e=run(32,.1,tol=2e-12)
N,k=32,.1;h=1e-4
for t0 in [0,2,5,10,20,50]:
 i=round(t0/.025);s=y[:,i].copy();sp=s.copy();sp[3]+=h
 cost=sum(energies(sp,N,k))-sum(energies(s,N,k));exact=s[3]*h+h*h/2
 assert abs(cost-exact)<1e-12
 expected=-(1+(2+s[1])**2);vals=[]
 for dt in [1e-4,5e-5]:
  a=solve_ivp(lambda t,x:rhs(t,x,N,k),(0,dt),s,rtol=1e-13,atol=1e-15,method='DOP853')
  ap=solve_ivp(lambda t,x:rhs(t,x,N,k),(0,dt),sp,rtol=1e-13,atol=1e-15,method='DOP853')
  est=(rhs(dt,ap.y[:,-1],N,k)[3]-rhs(dt,a.y[:,-1],N,k)[3])/(h*dt)
  vals.append(est)
 assert abs(vals[-1]-expected)<.01
 span=max(0,(b[i]-E+.25)/(E*np.sqrt(k))) if s[1]>0 else 0
 print('POST_PROBE',t0,'q',s[1],'K',-expected,'estimates',vals,'cost',cost,'remote',b[i],'conditional_span',span,flush=True)
print('PASS')
