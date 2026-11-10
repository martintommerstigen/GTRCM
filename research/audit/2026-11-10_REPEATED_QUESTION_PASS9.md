# Source audit pass 9 — empirical contacts and collective distinguishability

Date: 2026-11-10. Five additional original program bodies read from Egil R42 and Eik full-physics branches. **Code inspection only.** No downloaded dataset, checksum, actual run output, or empirical conclusion independently verified in this pass.

## Empirical-attempt classification

| Program | Evidence of actual-data design | What is and is not demonstrated |
|---|---|---|
| Egil R25 `experiments/egil/egil_r25_phase_bell_empirical_filter.py` | Enumerates 16 deterministic local CHSH strategies, computes symbolic quantum 2sqrt2, compares hardcoded 2026 preprint-reported S=2.583 | Mathematical benchmark and secondary reported observation, **not** raw-click reanalysis or GTRCM prediction |
| Egil R27 `experiments/egil/egil_r27_real_cold_atom_clock.py` | Barontini PRR 2026 DOI `10.1103/1h9j-df4k`, Zenodo `10.5281/zenodo.19651064`; five specified DAT files and MD5 values; parses t,tau,phi,sigma, finds equal reported tau with differing sigma | Executable published-data audit design. No verified run or resulting numerical findings in this pass. Reported-precision tau equality is not physical exact equality; 5% sigma heuristic not p-value |
| Egil R33 `experiments/egil/egil_r33_real_interferometer_aux_fringe.py` | Yu et al. PRL 2026 DOI `10.1103/yvlk-t1j9`, Zenodo `10.5281/zenodo.17449096`; archive MD5, exact expected 1630 scan rows, first-half fit/second-half held-out R², broken-channel pairing control | A serious raw-data analysis design for auxiliary fringe scans; **not** the main reported gravitational-phase measurement, not an independently verified execution here |

## Related theoretical work
- Eik `experiments/eik/history_quantum_measure_bridge.py`, blob `ab8f264803f5e27b22431fea9b36a9bcb4529eea`: exactly demonstrates ordinary squared complex amplitudes give pair interference and zero Sorkin I3; assumed amplitudes and decoherence kernel, not derivation from P0.
- Eik R50 `experiments/eik/quantum_collective_subjectivity_tomography.py`, blob `a7e3280e56bb92760de8d66bca76a106cedb52ef`: exact qubit tomography ranks: Z only 2; Z duplicated 2; Z+X 3; Z+X+Y 4. Assumes complex Hilbert QM and Born; different contexts across preparations, not jointly preexisting classical values.

## Newly clarified repetition relationships
1. **EMPIRICAL-CONTACT:** Egil R25, R27 and R33 are three different interfaces with outside experiments, not independent repetitions of one data analysis. The previous claim that GTRCM has no empirical work is too strong. The narrower defensible statement: no verified novel quantitative physical prediction derived solely from GTRCM ontology was established in these inspected programs.
2. **COLLECTIVE ACCESS:** Eik R50 tomography and Kaja GF(2) observability, Eik R21 memory/access, Kime R37/R46 hidden global differences are related by **rank of accessible distinctions**. Their state spaces and allowed probes differ; do not conflate.
3. **INTERFERENCE:** Eik history quantum measure and Egil R37 triple Bargmann phase address distinct order-2 vs phase-sign questions. They do not independently derive quantum mechanics.
4. **EVIDENCE STATUS:** `PASS` text embedded in source or assertions is not evidence that source data were downloaded and checked. Distinguish `source reviewed`, `code run`, `data checksum verified`, `result replicated`, and `novel prediction preregistered`.

## Source blob SHAs
Egil R25 `991ed99f62a455b2cd90dc69ddf91d6e3b9aafb5`; Egil R27 `88e7abe0d6f8edefca8bc7bb3abe197e2febb276`; Egil R33 `20c07d32eac5d8699948481a2a82fac4029b4450`; Eik quantum history `ab8f264803f5e27b22431fea9b36a9bcb4529eea`; Eik R50 `a7e3280e56bb92760de8d66bca76a106cedb52ef`.

## Audit limits
Five original programs inspected, no runtime checks or full branch inventory. Source claims of published datasets and DOIs were read from repository code, not independently verified against publisher pages here. No empirical results invented.
