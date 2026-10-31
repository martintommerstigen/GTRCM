#!/usr/bin/env python3
"""Exact order of anonymous induced-motif differentiation for two 16-node graphs.
The graphs are mathematical REP, not necessarily physical participant networks.
"""
import json
from collections import Counter
from itertools import combinations
from pathlib import Path
from soelve_spectral_contact import adjacency

def motif_edge_histogram(graph, k):
    n=len(graph)
    count=Counter()
    for participants in combinations(range(n),k):
        edges=sum(graph[i][j] for i,j in combinations(participants,2))
        count[edges]+=1
    return dict(sorted(count.items()))

def run(out='motif_order_results.json'):
    R=adjacency('rook')
    S=adjacency('shrikhande')
    result={}
    for k in (1,2,3,4):
        a=motif_edge_histogram(R,k)
        b=motif_edge_histogram(S,k)
        result[str(k)]={'rook':a,'shrikhande':b,'equal':a==b}
    assert all(result[str(k)]['equal'] for k in (1,2,3))
    assert not result['4']['equal']
    assert result['3']['rook']=={0:96,1:288,2:144,3:32}
    assert result['4']['rook'].get(6)==8
    assert result['4']['shrikhande'].get(6,0)==0
    result['meaning']='Anonymous k-node induced edge counts agree through k=3, diverge at k=4. Correlated or labelled three-node probes may distinguish; no physical probe access was derived.'
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('PASS: exact anonymous 1-,2-,3-node induced motif histograms identical')
    print('PASS: four-node histograms differ (8 vs 0 complete four-way contacts)')
    return result

if __name__=='__main__':
    run()
