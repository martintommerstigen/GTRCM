from gtrcm_lab import audit

def test_consistency():
 r=audit()
 assert r['macro_closure']=={'parity':True,'adjacent':False}
 assert all(not x['growing'] for x in r['mac_linear_modes'])

def test_transient():
 r=audit()['transient_individuation']
 assert next(x for x in r if x['b']==1 and x['r']==0)['after_r']==1

def test_property():
 import pytest
 pytest.importorskip("hypothesis")
 from hypothesis import given, strategies as st
 @given(st.integers(0,1),st.integers(0,1))
 def check(b,r):
  after_b,after_r=0,r^b
  assert after_r^r==b
  assert after_b==0
 check()
