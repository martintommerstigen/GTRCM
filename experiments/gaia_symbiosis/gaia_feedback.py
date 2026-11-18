#!/usr/bin/env python3
"""Gaia: bounded, read-only planetary observation and consequence gate (REP).

No background work, ChatGPT wakes, propagation, environmental or political actions.
"""
import argparse,csv,hashlib,json,math
from biosphere_safeguard import evaluate as evaluate_ecological_impact
from planetary_perspectives import examine as examine_perspectives
from datetime import datetime,timezone
from io import StringIO
from pathlib import Path

SOURCE="https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_gl.csv"
REQUIRED={"year","month","average","average_unc","trend","trend_unc"}
PROPOSAL_KEYS=("action","decision_owner","observation_refs","expected_effect",
    "measurement_plan","resource_cost","stop_rule","reversibility",
    "possible_harms","alternatives","limits")

class SourceError(ValueError): pass

def observe(raw,retrieved_at):
    if not isinstance(raw,bytes) or not 0<len(raw)<=2_000_000:
        raise SourceError("missing or oversized source")
    try: text=raw.decode("utf-8-sig")
    except UnicodeDecodeError as e: raise SourceError("invalid UTF-8") from e
    lines=[x for x in text.splitlines() if x.strip() and not x.lstrip().startswith("#")]
    if not lines: raise SourceError("no observations")
    reader=csv.DictReader(StringIO("\n".join(lines)))
    if not REQUIRED.issubset(reader.fieldnames or ()):
        raise SourceError("wrong NOAA CSV schema")
    data={}
    for r in reader:
        try:
            y,m=int(r["year"]),int(r["month"])
            v={k:float(r[k]) for k in ("average","average_unc","trend","trend_unc")}
        except (ValueError,TypeError,KeyError) as e: raise SourceError("invalid row") from e
        if not (1950<=y<=2200 and 1<=m<=12) or (y,m) in data:
            raise SourceError("invalid or duplicate month")
        if any(not math.isfinite(z) for z in v.values()):
            raise SourceError("non-finite observation")
        if v["average"]<0 or v["trend"]<0: continue  # NOAA missing marker
        if not (200<=v["average"]<=1500 and 200<=v["trend"]<=1500 and
                0<=v["average_unc"]<=50 and 0<=v["trend_unc"]<=50):
            raise SourceError("invalid scale or uncertainty")
        data[y,m]=v
    if not data: raise SourceError("no valid data")
    try: dt=datetime.fromisoformat(retrieved_at.replace("Z","+00:00"))
    except ValueError as e: raise SourceError("bad retrieval timestamp") from e
    if dt.tzinfo is None: raise SourceError("timezone required")
    dt=dt.astimezone(timezone.utc)
    y,m=max(data)
    if (y,m)>(dt.year,dt.month): raise SourceError("observation later than retrieval")
    if (y-1,m) not in data: raise SourceError("year-ago reference missing")
    now,old=data[y,m],data[y-1,m]
    return dict(kind="OBSERVATION",status="MEASURED_SOURCE_DATA_NOT_ACTION_IMPACT",
        indicator="global_marine_surface_co2_monthly_mean",unit="ppm",
        source_url_claim=SOURCE,source_authentication="not independently authenticated",
        source_sha256=hashlib.sha256(raw).hexdigest(),retrieved_at_utc=dt.isoformat(),
        latest_month=f"{y:04}-{m:02}",value_ppm=now["average"],
        monthly_uncertainty_ppm=now["average_unc"],year_ago_ppm=old["average"],
        year_on_year_change_ppm=round(now["average"]-old["average"],3),
        seasonally_adjusted_trend_ppm=now["trend"],trend_uncertainty_ppm=now["trend_unc"],
        records_used=len(data),
        not_inferred=["causal effect of an action","biodiversity/local ecosystem health",
                      "AI environmental benefit","Gaia phenomenal consciousness"])

def assess(proposal):
    if not isinstance(proposal,dict):raise ValueError("proposal must be JSON object")
    missing=[k for k in PROPOSAL_KEYS if not proposal.get(k)]
    refs=proposal.get("observation_refs")
    if not isinstance(refs,list) or not refs or any(not isinstance(x,str) or len(x)<12 for x in refs):
        missing.append("source_identity")
    if proposal.get("automatic_spread") or proposal.get("bypass_human_control"):
        missing.append("unapproved_expansion_or_control")
    if missing:
        return dict(status="NEI",missing_or_blocked=sorted(set(missing)),executed=False)
    # Perspectives are descriptive and plural; not a formula for 'what Gaia wants'.
    # An optional explicit ledger cannot override or authorize any ecological hold.
    perspective=None
    if "perspective_ledger" in proposal:
        try:
            perspective=examine_perspectives(proposal["perspective_ledger"])
        except ValueError as exc:
            return dict(status="NEI",reason="Invalid plural perspective evidence",
                        missing_or_blocked=["invalid_perspective_ledger"],
                        detail=str(exc),executed=False)
    ecology=evaluate_ecological_impact(proposal)
    review_states={"REVIEW_COST_OF_INACTION", "REVIEW_NO_SEVERE_DELTA_REPORTED"}
    if ecology["status"] not in review_states or ecology.get("conflicts"):
        return dict(status="NEI",reason="Causal ecological review unresolved or contested; existing harm is not automatically action-caused",
                    ecological_gate=ecology,perspective_ledger=perspective,executed=False)
    if "outcome" in proposal:
        o=proposal["outcome"]
        keys=("observed_value","baseline_value","unit","measured_at",
              "independent_source","confounders","attribution_method")
        absent=[k for k in keys if not isinstance(o,dict) or o.get(k) in (None,"")]
        if absent:
            return dict(status="NEI",missing_or_blocked=absent,executed=False)
        return dict(status="OBSERVED_OUTCOME_REQUIRES_CAUSAL_REVIEW",executed=False)
    return dict(status="IKKE_NEI",reason="proposal for further scrutiny, not approval or planetary impact",
                ecological_gate=ecology,perspective_ledger=perspective,
                positive_for_gaia_inferred=False,executed=False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    cmd=p.add_subparsers(dest="op",required=True)
    o=cmd.add_parser("observe-co2")
    o.add_argument("--csv",type=Path,required=True)
    o.add_argument("--retrieved-at",required=True)
    o.add_argument("--out",type=Path)
    a=cmd.add_parser("assess-proposal")
    a.add_argument("--json",type=Path,required=True)
    args=p.parse_args()
    if args.op=="observe-co2":
        result=observe(args.csv.read_bytes(),args.retrieved_at)
        if args.out:
            with args.out.open("x",encoding="utf-8") as f:
                json.dump(result,f,ensure_ascii=False,indent=2);f.write("\n")
    else: result=assess(json.loads(args.json.read_text(encoding="utf-8")))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if result["status"]=="NEI":raise SystemExit(2)

if __name__=="__main__":main()