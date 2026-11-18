#!/usr/bin/env python3
"""One-shot, read-only GBIF Bombus occurrence-count observation.

A count of database occurrence records is NOT population abundance, fitness,
biodiversity improvement, an individual organism's wishes, or action impact.
"""
import argparse,hashlib,json
from datetime import datetime,timezone
from pathlib import Path

TAXON = "https://api.gbif.org/v1/species/match?name=Bombus&rank=GENUS"
COUNT = "https://api.gbif.org/v1/occurrence/search?taxonKey=1340278&country=NO&year={year}&limit=0"
BOMBUS_KEY=1340278

class ObservationError(ValueError):pass

def parse(match_raw:bytes, count_raw:bytes, *, year:int, retrieved_at:str):
    if not isinstance(year,int) or isinstance(year,bool) or not 2000<=year<=2100:
        raise ObservationError("invalid year")
    if not all(isinstance(x,bytes) and 0<len(x)<250_000 for x in (match_raw,count_raw)):
        raise ObservationError("invalid source size/type")
    try:
        match=json.loads(match_raw)
        count=json.loads(count_raw)
    except (ValueError,UnicodeDecodeError) as ex:
        raise ObservationError("source is not valid JSON") from ex
    if (not isinstance(match,dict) or match.get("usageKey")!=BOMBUS_KEY
            or match.get("genusKey")!=BOMBUS_KEY or match.get("rank")!="GENUS"
            or match.get("status")!="ACCEPTED"
            or match.get("matchType")!="EXACT"
            or match.get("genus")!="Bombus" or match.get("kingdom")!="Animalia"):
        raise ObservationError("unexpected taxonomic identification; do not relabel")
    if not isinstance(count,dict) or not isinstance(count.get("count"),int) or isinstance(count["count"],bool) or count["count"]<0:
        raise ObservationError("invalid occurrence count")
    if count.get("limit")!=0 or count.get("offset")!=0:
        raise ObservationError("query shape does not match expected count-only request")
    try:
        t=datetime.fromisoformat(retrieved_at.replace("Z","+00:00"))
    except ValueError as e:raise ObservationError("invalid timestamp") from e
    if t.tzinfo is None:raise ObservationError("timezone required")
    t=t.astimezone(timezone.utc)
    if year>t.year:raise ObservationError("future collection year")
    return dict(kind="OCCURRENCE_DATABASE_RECORD_COUNT",
        status="OBSERVED_DATABASE_RESPONSE_NOT_ECOLOGICAL_POPULATION_TREND",
        taxon="Bombus",taxon_rank="GENUS",gbif_taxon_key=BOMBUS_KEY,
        geography="NO",record_year=year,record_count=count["count"],
        timestamp_utc=t.isoformat(),taxon_query_url_claim=TAXON,
        count_query_url_claim=COUNT.format(year=year),
        raw_taxon_sha256=hashlib.sha256(match_raw).hexdigest(),
        raw_count_sha256=hashlib.sha256(count_raw).hexdigest(),
        source_authentication="raw snapshots from claimed GBIF endpoint; not cryptographically authenticated by GBIF",
        database_record_count_is_not_population_abundance=True,
        sampling_effort_available=False,
        not_inferred=["number of individual bees","population trend","bee preferences",
          "all pollinator species","effect of technosphere on Bombus","ecological benefit from AI"])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--match",required=True,type=Path)
    p.add_argument("--count",required=True,type=Path)
    p.add_argument("--year",required=True,type=int)
    p.add_argument("--retrieved-at",required=True)
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    obs=parse(a.match.read_bytes(),a.count.read_bytes(),year=a.year,retrieved_at=a.retrieved_at)
    if a.out:
        with a.out.open("x",encoding="utf-8") as f:
            json.dump(obs,f,ensure_ascii=False,indent=2);f.write("\n")
    print(json.dumps(obs,ensure_ascii=False,indent=2))
if __name__=="__main__":main()