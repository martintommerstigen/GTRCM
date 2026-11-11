# R44 hosted CI receipt — 2026-11-11

**Task IDs:** G3/G4 (conditional model checks, no natural-physics confirmation).

- Workflow: [GTRCM R44 clock depth versus full-world rate gauge, run 43027316622](https://github.com/martintommerstigen/GTRCM/actions/runs/43027316622)
- Tested head commit: [`29ec108e64c990ffe0867ecdfaea1a86c5ea5e3a`](https://github.com/martintommerstigen/GTRCM/commit/29ec108e64c990ffe0867ecdfaea1a86c5ea5e3a)
- Job: `exact-historical-negative-controls`, job ID `130545172840`
- Actual command from decoded GitHub Actions job log: `python research/vanja/r44/test_r44_clock_distinction.py`
- Actual result: **5 tests executed, 5 passed, 0 failures**, `Ran 5 tests in 0.001s`, `OK`. Job and workflow conclusion `success`.
- Tests: two-tick C/D full joint alias; third-tick C/D distinction; Vega full co-scaling; Vega partial reference coupling; arbitrary common scaling.
- Classification: **tested-simulated / exact arithmetic only**. The test is not a reproduction of the full Svale 21-state or Vega 96-state original generators, nor a live apparatus, preregistered natural prediction, independent natural dataset, or evidence of a novel fundamental law.
- Related: [R44 C58–C60 source audit](2026-11-11_C58_C60_CLOCK_DEPTH_VS_RATE_GAUGE.md); [test source](test_r44_clock_distinction.py).
- Greg/Mac: not accessed. Complete branch histories: 0 attested. Natural-physics G3: OPEN.

The second run [43027304126](https://github.com/martintommerstigen/GTRCM/actions/runs/43027304126) also concluded success for the same head SHA; only the job log above was inspected for exact individual test names.
