#!/usr/bin/env python3
"""GTRCM: new measured signal versus newly permitted physical event.
Exact GF(2) finite model, not a universal law selection.
"""
import json
from collections import Counter
from pathlib import Path
from soelve_spectral_contact import adjacency
from soelve_fourbody_event_reachability import four_body_event_masks,rank_mod_two
from soelve_fourbody_invariants import plaquette_signature

def run():
    base=four_body_event_masks(adjacency('rook'))
    assert rank_mod_two(base)==7
    new_group=(0,1,2,4)    # (0,0),(0,1),(0,2),(1,0)
    new_event=sum(1<<i for i in new_group)
    assert new_event not in base
    assert rank_mod_two(base+[new_event])==8

    # The probe just READS q11; observation does not change possible motions.
    existing_sectors=len({plaquette_signature(x) for x in range(1<<16)})
    assert existing_sectors==512

    delta=plaquette_signature(new_event)
    broken=[(i+1,j+1) for (i,j),change in
            zip(((i,j) for i in range(3) for j in range(3)),delta) if change]
    assert delta!=(0,)*9

    # A newly allowed physical event joins pairs of previously distinct
    # old-invariant sectors differing by delta in GF(2)^9.
    old_signatures={plaquette_signature(x) for x in range(1<<16)}
    merged={min(sig,tuple(x^y for x,y in zip(sig,delta)))
            for sig in old_signatures}
    assert len(merged)==256
    assert len(merged)*2**rank_mod_two(base+[new_event])==(1<<16)

    result={'original':{'action_rank':7,'conservation_rank':9,
                        'sectors':512,'states_per_sector':128},
            'new_read_only_sensor':{'action_rank':7,'conservation_rank':9,'sectors':512},
            'new_permitted_collective_event':{'mask':new_event,
                        'action_rank':8,'conservation_rank':8,
                        'sectors':256,'states_per_sector':256,
                        'broken_original_invariants_1_based':broken},
            'caveat':'A probe that merely reads changes observability, not dynamics; adding an actual new event changes dynamics but its admissibility is chosen REP, not GTRCM GEN.'}
    Path('new_access_vs_new_event_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS: read-only access retains 512 sectors')
    print('PASS: extra 4-participant event merges to 256 sectors, rank 8')
    print('PASS: 8 independent conserved combinations remain')
    return result
if __name__=='__main__':run()
