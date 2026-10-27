# Greg — 4608 mikrolove, makrodynamikk, observabilitet (2026-10-27)

**Inger Lise | REP/DER/DEM/NEG/OPEN; ikke GTRCM-GEN, ikke fullstendig fysikk.**

Fullt notat: \`research/inger_lise/2026-10-27_greg_4608_micro_macro_law_observability_and_transport_neg.md\`.

De fullstendige fire ganger 4608 ×14 GPU-sampletabellene, 4608 ×64 mikrokollisjonstabeller og komplette CUDA-/kontroll-logger ligger på Greg i \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`. Kun kode, kompakte beregninger og kildeoversikt er publisert på egen GitHub-gren. Ingen andre grener eller \`CORE.md\` er endret.

## Maskin og krav

Greg: RTX 5060 Ti (8GB), Ubuntu 25.10, \`nvcc 12.4.131\`, Python 3, NumPy, SciPy og SymPy. CUDA ble kompilert via \`-gencode arch=compute_90,code=compute_90\` PTX som driveren JIT-kompilerer på det nyere skjermkortet.

## Eksakt algebra — reproduksjon

\`\`\`bash
python3 hex_all_4608_collision_linear_spectral_audit.py
python3 hex_4608_spectral_sector_refinement.py
python3 hex_all_4608_exact_invariant_rank_proof.py
python3 hex_all_4608_gap_density_independence_audit.py
python3 hex_linear_response_operational_quotient.py
python3 hex_4608_exact_nonlinear_observability_hierarchy.py
python3 hex_uniform_density_plus_quadratic_complete_identification.py
python3 hex_two_aliased_collision_rules_exact_witness.py
python3 hex_optimal_11_physical_microprobes.py
python3 hex_minimal_direction_isotropy_exact.py
\`\`\`

Første script lager \`hex_all_4608_collision_tables.u8\` med 4608 reversible 64-mønsters kollisjonstabeller. Alle bevarer valgte N,Px,Py. Hvert script inneholder egne assert-prober.

## CUDA — alle 4608 mikrolove, 500 makrosteg, fire forskjellige preparasjoner

\`\`\`bash
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 hex_4608_gpu_acoustic_screen.cu -o gpu_screen
./gpu_screen 0 4608
python3 hex_all_4608_no_fit_micro_macro_holdout.py

nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 -DBASEP=.25 -DAMP=.06 -DOUTPUT='"hex_all_4608_density_p025.csv"' hex_4608_density_holdout_cuda.cu -o gpu_p025
./gpu_p025 0 4608
python3 hex_no_fit_p025.py

nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 -DBASEP=.45 -DAMP=.06 -DOUTPUT='"hex_all_4608_density_p045.csv"' hex_4608_density_holdout_cuda.cu -o gpu_p045
./gpu_p045 0 4608
python3 hex_no_fit_p045.py

nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 -DBASEP=.34 -DAMP=.02 -DOUTPUT='"hex_all_4608_density_smallamp.csv"' hex_4608_density_holdout_cuda.cu -o gpu_smallamp
./gpu_smallamp 0 4608
python3 hex_no_fit_smallamp.py
\`\`\`

No-fit-prediktorene bruker kun kollisjonstabell, valgt Bernoulli-bakgrunn og kjent rettet streaming — IKKE frekvens eller dempning tilpasset målte kurver.

\`\`\`bash
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 -DOUTPUT='"hex_gpu_reference_0_128.csv"' hex_4608_gpu_reference_initial_audit.cu -o gpu_reference
./gpu_reference 0 128
python3 hex_4608_gpu_selected_cpu_micro_audit.py
\`\`\`

Kontrollerer byte-identiske sampletabeller for 128 gjenkjørte regler og uavhengig NumPy-dynamikk for 5 regler ×14 punkter; absolutt unormalisert modusavvik mindre enn 0.0001 (GPU float32).

## Alternativ konservativ transport og fem high-k-retningsprøver

\`\`\`bash
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 hex_unbiased_reversible_exchange_countermodel_cuda.cu -o gpu_swaps
./gpu_swaps
python3 hex_unbiased_exchange_diffusive_holdout_analysis.py
python3 hex_sixfold_high_k_directional_fit.py
python3 hex_sixfold_small_amplitude_fit.py
\`\`\`

High-k-skriptene forutsetter at de fem 2048² GPU-CSV-ene fra forrige kjøringer ligger i samme mappe (oppført i forskningsrapporten). De kan regenereres med \`hex_lattice_gas_amplitude_cuda.cu\` fra \`greg_hex_physics_2026_10_27\`, med vektorer (112,0),(0,112),(128,48), amplitude .08 og .02.

## Identitet av fullstendige råsett på Greg (SHA256)

\`\`\`text
10e9bdd46310e88cc77c93e9a52b3fd960962296a9e4f191a6e28f3552d0957c  hex_all_4608_gpu_acoustic_screen.csv
d319177226fc46e39c590dc7f693c20778185f179007a241878e856b2cbf49e6  hex_all_4608_density_p025.csv
ccafd191ed44556ff9b13e35a14e3b365c450b8e530649e2dd4f681047bb3d93  hex_all_4608_density_p045.csv
ba6487ea515c561116ea753f9a8ffc0f8fd9297e3d08bcdfb60d8db902c7b6a4  hex_all_4608_density_smallamp.csv
df8310de00ea879d02003a75861f2e3d08b7d348e299c8e3d592c745a773a5c1  hex_all_4608_collision_tables.u8
541677b193fee7d7167d93588982d29bf81a08f8c11c042258187972570840ed  hex_unbiased_exchange_countermodel.csv
\`\`\`

**Metodeforbehold:** Pre-gitt 2D-retningene, transport, tid/oppdateringsplan, Boltzmann-lukning, makromåling, og observatørens tilgang er representasjoner. Ikke innføring av partikler/tid fra absolutt intet. Ingen spin-2/GR, kvante-Born/Bell, empirisk naturfysikk eller fullstendig GTRCM-GEN er vist.
