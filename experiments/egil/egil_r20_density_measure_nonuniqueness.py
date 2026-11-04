#!/usr/bin/env python3
"""Egil R20: operational density depends on its physically fixed reference measure."""
from fractions import Fraction as F
import json
mu=(F(1),F(1),F(1))
rho=(F(2),F(5),F(3))
f=(F(2),F(1,2),F(3))
mu2=tuple(a*b for a,b in zip(mu,f))
rho2=tuple(a/b for a,b in zip(rho,f))
v=tuple(a*b for a,b in zip(mu,rho))
v2=tuple(a*b for a,b in zip(mu2,rho2))
assert v==v2==(F(2),F(5),F(3))
grad=lambda x:sum((x[i+1]-x[i])**2 for i in (0,1))
assert grad(rho)==13 and grad(rho2)==162
print(json.dumps({"status":"PASS","old_density":list(map(str,rho)),
"new_density":list(map(str,rho2)),"same_effect_counts":list(map(str,v)),
"naive_gradient_before_after":[str(grad(rho)),str(grad(rho2))],
"limit":"Change-of-measure arithmetic; no physical metric or density law derived"},indent=2))
