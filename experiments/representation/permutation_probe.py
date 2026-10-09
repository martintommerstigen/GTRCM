#!/usr/bin/env python3
"""Permutation-invariance test for archived Relasjonering.py, without running its GUI.

Reads pinned historical code via git show; parses AST to load only numerical
constants and the coherence/step functions, never top-level plotting code.
Permutation covariance is REP-level label symmetry, NOT emergence of relata.
"""
import argparse
import ast
import hashlib
import json
import subprocess
from pathlib import Path

import numpy as np

COMMIT='32ad892c650235e55a0f0edcea0afe10e6e14ebf'
PATH='archive/Pythonscripts/Relasjonering.py'
SHA='56c050be4ba2113aae7359aff1ee39466bd2e069'
CONSTANTS={'N','DIM','ALPHA','BETA','MAX_NORM'}
FUNCTIONS={'coherence','step'}


def load_original(source_file=None):
    if source_file:
        src=Path(source_file).read_bytes()
        source_status='local copy; compare SHA before calling this exact-source verified'
    else:
        try:
            src=subprocess.check_output(['git','show',f'{COMMIT}:{PATH}'],stderr=subprocess.PIPE)
        except (OSError,subprocess.CalledProcessError) as exc:
            raise SystemExit(f'Missing pinned blob: fetch origin archive/525-mac-2026-10-07; {exc}')
        source_status='original immutable Git blob'
    sha=hashlib.sha1(f'blob {len(src)}\0'.encode()+src).hexdigest()
    if source_file is None and sha!=SHA:
        raise AssertionError(f'historical blob mismatch {sha} != {SHA}')
    tree=ast.parse(src, filename=PATH)
    accepted=[]
    found_const=set()
    found_fns=set()
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            name=node.targets[0].id
            if name in CONSTANTS:
                assert isinstance(node.value,ast.Constant) and isinstance(node.value.value,(int,float))
                accepted.append(node)
                found_const.add(name)
        elif isinstance(node,ast.FunctionDef) and node.name in FUNCTIONS:
            accepted.append(node)
            found_fns.add(node.name)
    assert found_const==CONSTANTS,found_const
    assert found_fns==FUNCTIONS,found_fns
    env={'np':np}
    exec(compile(ast.fix_missing_locations(ast.Module(body=accepted,type_ignores=[])),PATH,'exec'),env)
    return env,sha,source_status


def run(env,steps=8):
    n,dim=env['N'],env['DIM']
    rng=np.random.default_rng(10209)
    T=rng.normal(size=(n,dim))
    T/=np.linalg.norm(T,axis=1,keepdims=True)
    p=rng.permutation(n)
    step=env['step']
    coherence=env['coherence']
    R=coherence(T)
    Rp=coherence(T[p])
    r_err=float(np.max(np.abs(Rp-R[np.ix_(p,p)])))
    one=float(np.max(np.abs(step(T[p])-step(T)[p])))
    a,b=T.copy(),T[p].copy()
    for _ in range(steps):
        a,b=step(a),step(b)
    multi=float(np.max(np.abs(b-a[p])))
    # Positive control deliberately injects spurious dependence on node number.
    node_factor=np.arange(n,dtype=float)[:,None]/max(1,n-1)
    def contaminated(t):
        return step(t)+0.01*node_factor*t
    broken=float(np.max(np.abs(contaminated(T[p])-contaminated(T)[p])))
    assert r_err<1e-12 and one<1e-11 and multi<1e-10,(r_err,one,multi)
    assert broken>1e-5,broken
    return {'N':n,'DIM':dim,'steps':steps,'matrix_covariance_max_error':r_err,
            'one_step_covariance_max_error':one,'multiple_step_covariance_max_error':multi,
            'index_dependent_positive_control_error':broken,
            'passes':True}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source-file',default=None,help='local source copy, not automatically authenticated')
    p.add_argument('--steps',type=int,default=8)
    a=p.parse_args()
    env,sha,status=load_original(a.source_file)
    print(json.dumps({'source_path':PATH,'source_sha':sha,'source_status':status,
                      'result':run(env,a.steps)},indent=2))


if __name__=='__main__':
    main()
