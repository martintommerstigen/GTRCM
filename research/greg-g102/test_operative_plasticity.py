import random,math,sys
from operative_plasticity import *
def trial(values):
    F=Field();key='desktop:0,0,0,000:move:12:0';prior=uniform()
    loss_m=loss_f=loss_s=0
    for y in values:
        r=F.rows.get(key,[prior,prior,0])
        loss_m+=loss(prediction(r),y+8);loss_f+=loss(r[0],y+8);loss_s+=loss(r[1],y+8)
        assert F.contact(key,y,prior)
    return [round(v/len(values),6) for v in (loss_m,loss_f,loss_s)],round(mixing(F.rows[key][2]),6)
rng=random.Random(42)
stable=[0 if rng.random()<.8 else 8 for i in range(1000)]
switch=[(i//12)%2*8 for i in range(1000)]
alternating=[i%2*8 for i in range(1000)]
for name,seq in [('stable noisy',stable),('switching',switch),('alternating',alternating)]:
    print(name,trial(seq))
# Same face, two different directions; equal contact count, distinct prior history.
a='desktop:0,0,0,000:move:12:0';b='desktop:0,0,0,000:move:-12:0';c='desktop:1,0,0,000:move:12:0'
f=Field();p=uniform()
for x,y in zip(stable,switch):
    f.contact(a,x,p);f.contact(b,y,p)
print('local fast mixture a/b',mixing(f.rows[a][2]),mixing(f.rows[b][2]))
assert abs(mixing(f.rows[a][2])-mixing(f.rows[b][2]))>.1
before=f.read(a,p);rb=f.read(b,p);nextbefore=f.read(c,p)
for i in range(30):f.contact(b,0,p)
assert before==f.read(a,p) and nextbefore==f.read(c,p) and rb!=f.read(b,p)
assert f.read(a,p)==Field(f.dump()).read(a,p)
assert f.read(b,p)==Field(f.dump()).read(b,p)
assert not f.contact(a,99,p)
assert not f.contact('host:bad',0,p)
# exact isolation for different physical contact keys; rejected observation can't alter anything.
print('PASS local directional independence, different local plasticity, exact restore, invalid return rejected')
