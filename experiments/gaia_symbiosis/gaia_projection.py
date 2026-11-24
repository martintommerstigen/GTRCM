#!/usr/bin/env python3
"""Read-only file-based observatory projection: independent signals, no global score.

Skin-facing source representation, not a CORE state update, actuator,
automatic poller, Gaia utility function or causal inference.
"""
import argparse,hashlib,json
from pathlib import Path

def project(co2_raw:bytes, bee_raw:bytes):
    if not all(isinstance(r,bytes) and 0<len(r)<1_000_000 for r in (co2_raw,bee_raw)):
        raise ValueError("empty or invalid snapshot bytes")
    try:
        co2=json.loads(co2_raw)
        bees=json.loads(bee_raw)
    except ValueError as e:
        raise ValueError("invalid snapshot JSON") from e
    if not isinstance(co2,dict) or co2.get("kind")!="OBSERVATION" or co2.get("status")!="MEASURED_SOURCE_DATA_NOT_ACTION_IMPACT":
        raise ValueError("not a source-labelled NOAA observation")
    if not isinstance(bees,dict) or bees.get("kind")!="OCCURRENCE_DATABASE_RECORD_COUNT" or bees.get("status")!="OBSERVED_DATABASE_RESPONSE_NOT_ECOLOGICAL_POPULATION_TREND":
        raise ValueError("not a source-labelled GBIF observation")
    if co2.get("indicator")!="global_marine_surface_co2_monthly_mean" or co2.get("source_sha256") is None:
        raise ValueError("missing NOAA identity and provenance")
    if bees.get("taxon")!="Bombus" or bees.get("gbif_taxon_key")!=1340278 or bees.get("raw_count_sha256") is None:
        raise ValueError("missing GBIF identity and provenance")
    if not isinstance(bees.get("record_count"),int) or isinstance(bees["record_count"],bool) or bees["record_count"]<0:
        raise ValueError("invalid bee database count")
    if not isinstance(co2.get("value_ppm"),(float,int)) or isinstance(co2["value_ppm"],bool):
        raise ValueError("invalid CO2 value")
    return {
        "schema":"gtrcm.gaia.observatory_projection.v1",
        "kind":"REP_MULTI_SOURCE_NONCAUSAL",
        "values":[
            {"id":"atmospheric_co2","what":"global marine surface atmospheric CO2",
             "value":co2["value_ppm"],"unit":"ppm",
             "reference_period":co2["latest_month"],
             "source_sha256":co2["source_sha256"],
             "input_observation_sha256":hashlib.sha256(co2_raw).hexdigest()},
            {"id":"bombus_occurrence_records","what":"GBIF records for Bombus genus, Norway",
             "value":bees["record_count"],"unit":"database_records_not_individuals",
             "reference_period":str(bees["record_year"]),
             "source_sha256":bees["raw_count_sha256"],
             "input_observation_sha256":hashlib.sha256(bee_raw).hexdigest()},
        ],
        "independent_dimensions":True,
        "causal_relation_between_inputs_inferred":False,
        "common_good_score":None,
        "gaia_consciousness_inferred":False,
        "ecological_benefit_inferred":False,
        "model_actions_triggered":[],
        "permission_to_act":False,
        "boundary":"SKIN_READ_ONLY_FILE; CORE_UNCHANGED",
        "open_question":"Which differences between these systems matter to future consequences that we cannot yet observe?",
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--co2",type=Path,required=True)
    p.add_argument("--gbif",type=Path,required=True)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    output=project(args.co2.read_bytes(),args.gbif.read_bytes())
    if args.out:
        with args.out.open("x",encoding="utf-8") as f:
            json.dump(output,f,ensure_ascii=False,indent=2);f.write("\n")
    print(json.dumps(output,ensure_ascii=False,indent=2))
if __name__=="__main__":main()