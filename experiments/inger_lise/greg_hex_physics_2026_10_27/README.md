# GTRCM / Inger Lise — Greg six-channel reversible kinetic physics, 27 October 2026

**REP/DER/DEM/NEG, not GTRCM-GEN.** See [research report](../../../research/inger_lise/2026-10-27_greg_hex_local_physics_hydrodynamics_geometry_entropy.md) in the repository. This model has an explicitly chosen 2D lattice and macro update sequence, and is classical. It does **not** derive spin-2 gravity, relativistic spacetime, complex quantum mechanics or Born statistics.

Full project data and 76,021,760,000 reported GPU cell-updates were executed on Greg's RTX 5060 Ti. Full time-series CSV files remain at:
\`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`

All source files and compact fits are published here. Python requires NumPy, SciPy, SymPy. CUDA needs nvcc and NVIDIA driver capable of accepting \`compute_90\` PTX (newer GPU native target may be substituted).

Run from THIS directory, making any temporary derived binaries in a separate work directory if the repository is read-only:

\`\`\`bash
python3 async_local_additive_conservation_exact.py
python3 hex_collision_exact_classes.py
python3 hex_generate_collision_tables.py
python3 hex_enumerate_36_collision_laws.py
python3 hex_local_microevent_factorization.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 hex_lattice_gas_cuda.cu -o hex_lattice_gas_cuda
./hex_lattice_gas_cuda
python3 hex_lattice_gas_mode_fits.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 -DSTEPS=900 hex_36_laws_gpu.cu -o hex_36_laws_gpu
./hex_36_laws_gpu
python3 hex_36_collision_wave_fit_analysis.py
python3 hex_exact_collision_to_boltzmann_spectrum.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 hex_coarse_entropy_reversal_cuda.cu -o hex_coarse_entropy_reversal_cuda
./hex_coarse_entropy_reversal_cuda
\`\`\`

The angular/finite-size holdout scripts require additional generated CSV:
- Compile \`hex_lattice_gas_oblique_cuda.cu\` four times with \`-DKX=4 -DKY=0\`, \`0,4\`, \`4,4\`, \`4,-4\` and \`-DOUTPUT='"hex_oblique_4_0.csv"'\`, etc, then run \`hex_oblique_wave_fit_analysis.py\` and \`hex_operational_metric_holdout.py\`.
- For W=1024 with 1024 height use \`-DWIDTH=1024 -DHEIGHT=1024 -DKX=8 -DKY=0 -DOUTPUT='"hex_big_1024.csv"'\`; for W=2048 use KX=16 and \`hex_big_2048.csv\` accordingly, then \`hex_three_sizes_wave_fit_analysis.py\`.
- To test amplitude=.02 compile \`hex_lattice_gas_amplitude_cuda.cu\` with \`-DAMP=.02 -DBASEP=.34\`, W2048/KX16, and \`-DOUTPUT='"hex_big_2048_amp002.csv"'\`.
- To check wavevector scaling run W512 for KX=2,6,8 and \`-DOUTPUT='"hex_axial_k2.csv"'\`, etc, then \`hex_wavevector_scaling_fit.py\`.
- The \`hex_rotational_36.cuh\` generated 36 collision maps are independent 6-bit permutations with exact number/momentum preservation. This is not a unique dynamic law.

**Key reproducible quantitative results:**
- 4608 local permutations preserving (N,Px,Py); 36 rotational; 4 mirror and rotational.
- 36-rule sweep: 30 fitted within 0.5% of axial sound speed sqrt(2/3) for the specified finite-k initial condition; six counterexamples/deviations.
- Three measured wave directions recover effective Q within ~0.00037 Frobenius of exact Q, and predict the fourth frequency with ~0.0564% relative error, for fully mixing cyclic collision map.
- Four variants: exact N/P conservation and exact restoration of all 262,144 sites after 1400 forward and inverse steps. Coarse entropy rose only in the specifically chosen collision models.
- Molecular-chaos linear response recovers sound speed well, but underestimates some measured damping. Independent amp=.02 test shrinks but does not eliminate this residual.
- A global serial implementation of the macro stream costs \`7L²-6L\` local events; there is no self-generated universal clock/cone in this REP.

**Provenance:** Frisch–Hasslacher–Pomeau (1986), Frisch et al. (1987), Zanetti (1989), GTRCM main canon and METHOD, Eira/Kaja/Vilde/Sigrid/Tuva independent previous research. No other branch or CORE.md was changed.
