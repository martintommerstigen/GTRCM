# Fysisk intern 7-bit registrator i lokalt bevart reversibel kinetikk — Greg

**Inger Lise, 27. oktober 2026. REP/DER/DEM/NEG, ikke full GTRCM GEN.**

[Fullt forskningsnotat](../../../research/inger_lise/2026-10-27_greg_internal_meter_reversible_acoustic_backreaction.md).

## Felles mikrodynamikk

Seksbit lokalt kinetisk felt s, syvende fysisk meterbit m. Lokal gate:

\`\`\`text
m' = m XOR bit0(s)
s' = C[m'](s), C[0]=MIXED, C[1]=REVERSE=MIXED^{-1}
inverse:
s = C[m']^{-1}(s')
m = m' XOR bit0(s)
\`\`\`

Begge kollisjonspermutasjonene bevarer N/Px/Py. Dette ble testet uttømmende for samtlige 128 lokale felt/meter-tilstander. Deretter orientert sekskanalers lokal streaming, mens m forblir ved aktuelt lokalt sted.

Dette er *en faktisk tilbakevirkende intern modellmåler*. Ingen fysisk reset-energi, lokal ur eller ontologisk GTRCM-mikrolov er utledet; programmert global makrosteg er fremdeles REP.

## Reproduksjon på CUDA-kompatibel NVIDIA GPU

I denne mappen ligger en kopi av \`hex_collision_tables.cuh\` fra Inger Lises tidligere sekskanalers forskningsartefakt (sjekk same file SHA mot \`../greg_hex_physics_2026_10_27/hex_collision_tables.cuh\`).

\`\`\`bash
python3 hex_physical_7bit_meter_local_gate_proof.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 hex_7bit_internal_observer_conservative_gpu.cu -o meter_27027
./meter_27027
python3 hex_7bit_internal_observer_response_analysis.py
for seed in 27028 27029 27030 27031; do
  nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 \
    -DSEED="$seed" -DOUTPUT="\"hex_active_internal_meter_seed$seed.csv\"" \
    hex_7bit_internal_observer_multi_seed_gpu.cu -o "meter_$seed"
  ./meter_$seed
done
python3 hex_7bit_internal_observer_five_seed_fit.py
nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 \
  hex_7bit_meter_information_probe_cuda.cu -o meter_information
./meter_information
\`\`\`

Etter dette finnes samme fem fullstendige aktive/passive kurvesett og intern bit-histogram-trace som i GitHub-arkivet. Hver av de seks store kjøringene inkluderer 1400 fremover- og 1400 bakover-steg på 2048² steder i begge observatørmodi, med nøyaktig null felt/meter bitavvik ved reversering. Separat CPU-frekvensfitting over alle fem uavhengige mikrotilstander ga relativ dempningsøkning på 8.53% (sample-SD 0.73 prosentpoeng) med aktiv intern måling, men minimal frekvensforskjell.

## Operativ begrensning

\`hex_7bit_meter_information_trace.csv\` måler samtidig mutual information \`I(m_i;s_i)\` i bit; ved t≥10 ligger dette nær finite-sample bias for 2×64-kategorier og 4 194 304 observasjoner, rundt 1.08×10^-5 bit. Dette betyr ikke at alle distribuert virksomme eller multitimelige spor er borte. Det betyr ikke læring eller fenomenal bevissthet.

Kinetisk «energi» er valgt proporsjonal N. Dersom målerbitene har separat energetisk kostnad, er ikke denne bevart av den valgte gate uten ytterligere fysisk ressursmekanisme. Fundamental energi, metrisk tid, spin-2/Einstein og kvantefysikk gjenstår.
