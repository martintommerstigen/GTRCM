# Greg asynkron GTRCM-kontroll — 27. oktober 2026

**Inger Lise — REP/DER/DEM/NEG, ikke full naturfysikk.** Kjørt på Greg (RTX 5060 Ti), verifisert med uavhengig CPU og fysisk lokal tokenmodell.

[Fullt forskningsnotat](../../../research/inger_lise/2026-10-27_greg_async_order_internal_law_identification.md) (se også \`research/inger_lise/\` i repo).

Denne mappen bevarer kode, 256-raders GPU-sveip ved L=12,20,28, eksakt histogram over 65 536 preparasjoner og signaturordene for de to vellykkede preparasjonene. De fire komplette usorterte matrisene (65536×256 uint32, 64 MiB hver) ligger på Greg under \`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27\`, ikke i GitHub.

## Reproduksjon på CUDA-kompatibel NVIDIA-maskin

\`\`\`bash
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 async_token_meter_cuda.cu -o async_token_meter_cuda
./async_token_meter_cuda > async_token_meter_L20.csv
sed 's/#define L 20/#define L 12/' async_token_meter_cuda.cu > work_L12.cu
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 work_L12.cu -o work_L12
./work_L12 > async_token_meter_L12.csv
sed 's/#define L 20/#define L 28/' async_token_meter_cuda.cu > work_L28.cu
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 work_L28.cu -o work_L28
./work_L28 > async_token_meter_L28.csv
python3 async_token_commutator_exact.py
python3 async_token_meter_cpu_independent_audit.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 async_raw_four_tours_signatures_cuda.cu -o async_raw_four_tours
./async_raw_four_tours
python3 async_raw_signature_summary_official.py
python3 async_one_tour_cpu_exhaustive_audit.py
python3 async_four_tour_cpu_full_exhaustive_audit.py
python3 async_local_token_archives_collector_feedback.py
python3 async_pair_code_one_error_correction.py
\`\`\`

NumPy og Numba kreves for CPU-kontrollene. En nyere NVIDIA-kompileringsarkitektur kan brukes i stedet for PTX-fallback ved behov. **Merk**: \`*_fixed_cuda.cu\` er reparerte CUDA bitonic-sortprogrammer. Tidligere GPU-sorteringsresultater uten mellomliggende \`__syncthreads()\` ved delt minne var feil; de korrigerte kildene og de rå CPU-sorterte signaturene er de autoritative resultatene.

## Byteintegritet for råfilene på Greg

\`\`\`text
428ec6d2938c2c6ea9677dd47955fd2f60ef4f5406f054bf5ba5aaa80e5db795  async_raw_tour_1_signatures.u32
f57d21eac6cd1d5f93dc08a738339198f3e96ea59dc12aad686512fb5ece4d03  async_raw_tour_2_signatures.u32
f2ab6db4d43d5cc17166a21a44854905b8011ac3b58c496d1cafcd9912c43908  async_raw_tour_3_signatures.u32
a6e3453937387131d8d9560171f4b0c826621868ed8860ab08d66421980088de  async_raw_tour_4_signatures.u32
890d1b3c5bac9e7d8a809f47beeae3681752bdff873601661078b7c7b67ab0ec  async_authoritative_unique_counts.csv
\`\`\`

Antall distinkte avleste lovsignaturer etter runde 1,2,3,4: **90,226,253,256** maksimalt; nøyaktig to preparasjoner gir 256 etter fire runder: \`(a,b)=(53,143)\` og \`(86,147)\`. Kombinasjonen av de to 32-bits lovkodene har minste Hamming-avstand 4. Fysisk token-innsamling og en sjette returvirkning er separat verifisert, men fysisk intern fullt ressursregnskapsført dekoder mangler.

Ingen grunner til å promotere dette til GTRCM-GEN, spin-2/GR eller Born-rule uten ny selvstendig fysikk.
