# Vanja R28 — offline evidence gate v0.1

A standard-library Python metadata consistency gate, **not a release of fundamental physics**. From the repository root:

```bash
python3 research/vanja/r28/claim_gate.py research/vanja/r28/claims.json
python3 -m unittest discover -s research/vanja/r28 -p 'test_*.py' -v
```

This checks category-promotion preconditions, not source bytes, real timestamp attestation, experimental independence, causality or truth. Passing the gate **does not** certify a new GTRCM physical prediction. See [R28 source audit](../2026-11-10_R28_ONT_OG_OKI_RELEASE_PORT.md). G1/G3/G5 remain OPEN.
