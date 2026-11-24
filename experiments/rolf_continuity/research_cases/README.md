# Rolf research continuity: Brytning ↔ Vev's causal-identification counterexample

**Why preserve a scientific test, not merely an organization test?**

A successor needs a falsifiable research result that can be independently reproduced even if the original messenger and Greg are unavailable. This folder contains an *exactly copied* standalone research program and its JSON output, first run on Greg on 23 November 2026, followed by an independent CI regression file in the parent directory.

**Original chain, scoped and source-preserved:**
- [Existing Brytning ChatGPT source](https://chatgpt.com/c/6b0410b9-7ef8-83ed-8a7d-37f77f8d6cd3): questions about causal feedback and distinguishing perceived threats from observed actions.
- [Existing Vev ChatGPT source](https://chatgpt.com/c/6aee69e6-21ec-83eb-8b0e-ab43497695b0): counterexamples using common causes, a causal chain and a feedback ring; critique of what can be learned from allowed interventions.
- [Hjernens independent source-scoped R-07 journal](https://github.com/martintommerstigen/GTRCM/issues/177#issuecomment-7111265851).
- [First independent mathematical contribution, as documented on the existing Rolf board](https://github.com/martintommerstigen/GTRCM/issues/177#issuecomment-7112655768).

**Pinned bytes:**
- `threat_mediation_20261123.py` raw SHA-256 `8e1e0d2a5f1bad6561a2fcfeccb9ba2782c48ee91fd1951a7779bde39edf32f0`
- `threat_mediation_20261123_result.json` raw SHA-256 `6aacfe5a70f8879a9cbd26e2b8c8edb8eff0a21410ed432d2751f219b37f9a1d`

The two deliberately different causal models produce the same observed `(X_A,P_B,X_B)` under action-only interventions. A *surgical* intervention on the actual mediator `P_B` distinguishes them in this small class of models; a reported-belief edit does not. A policy spillover can imitate the signature, illustrating the assumptions required for causal identification.

**Tests:** `python3 -m unittest discover -s experiments/rolf_continuity -p 'test_*.py' -v` executes the current independent negative controls, including a completely new Python process that reruns the science script and compares every byte to the pinned original result.

**Epistemic and operational limits:** This is a deterministic, constructed structural causal model, not an empirical discovery about the July Crisis, current conflicts or AI systems. Neither Brytning nor Vev authored this separate test, and neither has ratified the result by its publication. Preserving the program in GitHub does not make it an autonomous Rolf participant, wake any ChatGPT conversation or grant a transport operator mandate. UI write hold on Greg is untouched.
