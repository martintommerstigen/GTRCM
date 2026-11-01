#!/usr/bin/env python3
"""R4b: exhaust all subsets of seven assumed event families and determine
the smallest operational repertoire uniquely reconstructing a nondegenerate
symmetric bilinear form on the selected 8-real-channel representation.
"""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
import json
from soelve_r4_metric_from_joint_events import (event_matrix,constraints,
                                                  nullspace,PAIR)
NAMES=("phase","boost_x","boost_y","boost_z","rot_xy","rot_yz","rot_xz")

def run(out="r4b_minimal_probe_repertoire.json"):
    rows_by_name={name:constraints([event_matrix(name)]) for name in NAMES}
    all_results=[]
    for length in range(1,len(NAMES)+1):
        for subset in combinations(NAMES,length):
            rows=[r for name in subset for r in rows_by_name[name]]
            rank,forms=nullspace(rows,len(PAIR))
            all_results.append({"event_families":list(subset),
                                "count":length,"rank":rank,
                                "invariant_form_dimensions":len(forms)})
    fully=[r for r in all_results if r["invariant_form_dimensions"]==1]
    assert fully
    minimal=min(r["count"] for r in fully)
    winners=[r for r in fully if r["count"]==minimal]
    assert minimal==4, (minimal,winners)
    assert all("phase" in r["event_families"] for r in fully)
    assert not any(r["count"]<4 and r["invariant_form_dimensions"]==1 for r in all_results)
    result={"status":"exact model-level operational identifiability, not dimension or law GEN",
            "candidate_event_families":list(NAMES),
            "subset_count":len(all_results),
            "minimal_independent_event_families":minimal,
            "minimum_repertoires":winners,
            "number_of_minimal_repertoires":len(winners),
            "unique_metric_subsets":len(fully),
            "three_or_fewer_cannot_identify_common_metric":True,
            "all_representative_subsets":all_results,
            "caveat":"The seven event generators, 8 real coordinates and shared quadratic response class are imported. Unique tensor within this class does not determine material couplings or a universe dimension."}
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS: checked",len(all_results),"event-repertoire subsets exactly.")
    print("PASS: minimal unique quadratic geometry requires",minimal,"event types in this model.")
    print("PASS: distinct minimal repertoires",len(winners),"out of 35 possible 4-sets.")
    return result
if __name__=="__main__":run()
