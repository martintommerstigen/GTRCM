#!/usr/bin/env python3
"""R65 frozen external GFZ Kp challenge for the unchanged R64 model.

Validates an independent Kp source (GFZ Potsdam; CC BY 4.0).
No CORE changes, no physical actuator authority, no model tuning.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from kp_prequential import score

SOURCE = ("https://kp.gfz.de/app/json/?start=2026-08-01T00:00:00Z"
          "&end=2026-10-24T23:59:59Z&index=Kp")


def obtain():
    class NoRedirect(HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            raise ValueError("GFZ source redirects disallowed")
    req = Request(SOURCE, headers={"User-Agent":"RustWorldZero-R65/1.0"})
    with build_opener(NoRedirect()).open(req, timeout=20) as r:
        if r.geturl() != SOURCE:
            raise ValueError("unexpected GFZ source URL")
        data = r.read(500000)
    return data


def parse(data):
    doc = json.loads(data)
    if not isinstance(doc, dict) or doc.get("meta", {}).get("source") != "GFZ Potsdam":
        raise ValueError("not GFZ Potsdam")
    times, values, statuses = doc["datetime"], doc["Kp"], doc["status"]
    if not len(times) == len(values) == len(statuses):
        raise ValueError("GFZ time/Kp/status lengths differ")
    if len(values) < 300 or len(values) > 2000:
        raise ValueError("unexpected GFZ sample size")
    previous = None
    result = []
    for raw_time, value, status in zip(times, values, statuses):
        stamp = datetime.fromisoformat(raw_time.replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            stamp = stamp.replace(tzinfo=timezone.utc)
        stamp = stamp.astimezone(timezone.utc)
        if previous and (stamp - previous).total_seconds() != 10800:
            raise ValueError("GFZ has missing/non-monotone 3-hour data")
        if type(value) not in (int, float) or not 0 <= value <= 9:
            raise ValueError("GFZ Kp outside allowed bounds")
        if not isinstance(status, str) or not status:
            raise ValueError("no GFZ quality status")
        result.append(float(value))
        previous = stamp
    return result, {"start":times[0], "end":times[-1],
                    "status_types":sorted(set(statuses)),
                    "license":doc["meta"].get("license")}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output-dir",required=True,type=Path)
    a=p.parse_args()
    if a.output_dir.exists():
        raise FileExistsError("external challenge is immutable and cannot overwrite")
    raw=obtain()
    seq,meta=parse(raw)
    result=score(seq)  # EXACT R64 frozen procedure, no GFZ-specific parameter
    result["test_limit"] = "85 consecutive days of mixed definitive/preliminary GFZ Kp observations; retrospective external challenge, not prospective forecast"
    result.update({
       "stage":"FROZEN_EXTERNAL_SOURCE_CHALLENGE",
       "source":SOURCE,
       "attribution":"GFZ Potsdam, CC BY 4.0",
       "source_sha256":hashlib.sha256(raw).hexdigest(),
       "observations":len(seq),
       "source_metadata":meta,
       "no_core_writes":True,
       "model_selection":"R64 fixed before examining GFZ outcomes",
       "external_source_not_prospective":"GFZ sample predates original R64 NOAA week",
    })
    a.output_dir.mkdir(parents=True, mode=0o700)
    with (a.output_dir/"gfz_raw.json").open("xb") as f:
        f.write(raw)
    with (a.output_dir/"result.json").open("xb") as f:
        f.write((json.dumps(result,sort_keys=True,indent=2)+"\n").encode())
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    main()
