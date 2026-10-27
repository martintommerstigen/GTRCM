#!/usr/bin/env python3
"""Two-dimensional probe design: uniformly varied backgrounds allow 1944
distinct linear classes. Adding second-order cross-channel response at
p=.5 should resolve all within-class aliases, unlike p=.5-only cubic.
"""
import numpy as np,csv
from pathlib import Path
from collections import defaultdict
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
b=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],int)
joint={int(q['micro_rule']):int(q['linear_response_joint_class'])
 for q in csv.DictReader((p/'hex_4608_linear_response_aliases.csv').open())}
pairs=[(i,j) for i in range(6) for j in range(i+1,6)]
qchars=np.array([(2*b[:,i]-1)*(2*b[:,j]-1) for i,j in pairs],int)
groups=defaultdict(list)
for r,mp in enumerate(maps):
 quadratic=(qchars@b[mp]).astype(np.int16)
 key=(joint[r],quadratic.tobytes())
 groups[key].append(r)
assert len(groups)==4608
print('PASS joint all-uniform-p linear probing plus independent second-order mixed-channel response separates all 4608 laws')
print('CONSTRAINT: assumes programmable channel-resolved nonuniform physical preparations and response readouts')
