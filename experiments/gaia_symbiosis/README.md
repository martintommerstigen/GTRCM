# Gaia: source-to-consequence protocol (18 November 2026)

**Status:** REP / prototype. Not a demonstration of Gaia consciousness, planetary benefit, or a physical GTRCM theorem.

This is a bounded contribution to planetary executive function. The objective is not more AI activity; it is better-founded and corrigible decisions that preserve future options for people and other living systems. P1a, P7, P9 and METHOD.md require evidence arrows, explicit assumptions and NEI/not-NEI/JA discipline.

## First physical input

NOAA GML globally averaged marine surface monthly atmospheric CO2 measurements (ppm):
https://gml.noaa.gov/ccgg/trends/gl_data.html
Raw CSV:
https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_gl.csv

The program reads an already downloaded file; it does not fetch anything automatically, send ChatGPT messages, schedule jobs, or change the environment. The file hash preserves exact local bytes but does not cryptographically prove their origin. Data are not local biodiversity data or proof of any specific human/AI action.

Run:
    python3 gaia_feedback.py observe-co2 --csv DATA.csv --retrieved-at 2026-11-18T18:00:00Z --out OBSERVATION.json

Use a separate JSON proposal and:
    python3 gaia_feedback.py assess-proposal --json PROPOSAL.json

A proposal must declare an actual observation, who may decide, expected effect, measurement plan, resource cost, harms, alternatives, reversibility and a stop rule. A complete proposal is IKKE_NEI, not permission to act. Unsupported automatic expansion or claims of success are NEI. Even a recorded outcome requires independent causal review.

The sequence is SOURCE → OBSERVATION → POSSIBLE ACTION → AUTHORIZATION BY A PERSON → EXTERNAL EFFECT → INDEPENDENT FOLLOW-UP → CORRECTION. Every arrow must be observed before promotion. This is an instrumentation step only; it neither authorizes actions nor claims a functioning planetary "frontal lobe".

Run negative tests:
    python3 -m unittest -v test_gaia_feedback.py

Open work: add independent ecological indicators (e.g. habitat and biodiversity), measure AI resource use, invite human site partners to choose a small reversible intervention, and independently inspect before/after outcomes. No new automatic model waking or self-spreading.