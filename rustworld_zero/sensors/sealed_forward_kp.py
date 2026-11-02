#!/usr/bin/env python3
"""R66 irreversible (file-exclusively) forward Kp forecast commitment.

Uses the UNCHANGED R64 algorithm, frozen R63 NOAA witness only.
An observation is not allowed to change a committed forecast. Neither this
script nor its evaluator can write Core or grant a physical sensor authority.
"""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
from kp_prequential import prediction, load

SCHEMA="RUSTWORLD_R66_SEALED_FORWARD_KP_V1"


def commit(witness, output):
    history, receipt=load(witness)
    latest=datetime.fromisoformat(receipt["last_time_utc"])
    next_start=latest+timedelta(hours=3)
    end=next_start+timedelta(hours=3)
    now=datetime.now(timezone.utc)
    if not now < end:
        raise ValueError("This observation interval already ended; not prospective")
    learned, alpha=prediction(history)
    data={
        "schema":SCHEMA, "witness_sha256":receipt["data_sha256"],
        "genesis":receipt["genesis_id"],
        "recipient":receipt["effective_recipient_id"],
        "last_known_kp":history[-1],
        "previous_observation_start_utc":latest.isoformat(),
        "target_observation_start_utc":next_start.isoformat(),
        "target_observation_end_utc":end.isoformat(),
        "committed_at_utc":now.isoformat(),
        "model_protocol":"R64-prequential-Kp-horizon-3h-v1",
        "learned_forecast":round(learned,9),
        "persistence_forecast":history[-1],
        "alpha":round(alpha,9),
        "information_constraint":"Only the referenced witness was available to predictor",
        "core_writes":0,
        "evaluation_status":"NOT_YET_EVALUATED",
    }
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("xb") as f:
        f.write((json.dumps(data,sort_keys=True,indent=2)+"\n").encode())
    print(json.dumps(data,sort_keys=True))


def evaluate(commitment, observed_raw, output):
    sealed=commitment.read_bytes()
    c=json.loads(sealed)
    if c["schema"]!=SCHEMA or c["evaluation_status"]!="NOT_YET_EVALUATED":
        raise ValueError("invalid forecast commitment")
    if datetime.now(timezone.utc) < datetime.fromisoformat(c["target_observation_end_utc"]):
        raise ValueError("observation interval not yet completed")
    observations=json.loads(observed_raw.read_bytes())
    target=c["target_observation_start_utc"]
    records=[r for r in observations if
             datetime.fromisoformat(r["time_tag"]).replace(tzinfo=timezone.utc).isoformat()==target]
    if len(records)!=1:
        raise ValueError("target not yet published exactly once")
    observed=records[0]["Kp"]
    if type(observed) not in (int,float) or not 0<=observed<=9:
        raise ValueError("invalid Kp")
    result={
        "stage":"PROSPECTIVE_SCORE_FROM_FROZEN_FORECAST",
        "commit_sha256":hashlib.sha256(sealed).hexdigest(),
        "new_source_sha256":hashlib.sha256(observed_raw.read_bytes()).hexdigest(),
        "target_observation_start_utc":target,
        "observed_kp":observed,
        "absolute_loss_persistence":round(abs(observed-c["persistence_forecast"]),9),
        "absolute_loss_learned":round(abs(observed-c["learned_forecast"]),9),
        "single_prediction_not_significant":True,
    }
    with output.open("xb") as f:
        f.write((json.dumps(result,sort_keys=True,indent=2)+"\n").encode())
    print(json.dumps(result,sort_keys=True))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["commit","evaluate"])
    p.add_argument("--witness",type=Path)
    p.add_argument("--commitment",type=Path)
    p.add_argument("--new-source",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    if a.mode=="commit":
        if not a.witness:p.error("commit requires --witness")
        commit(a.witness,a.output)
    else:
        if not a.commitment or not a.new_source:
            p.error("evaluate requires --commitment and --new-source")
        evaluate(a.commitment,a.new_source,a.output)


if __name__=="__main__":
    main()
