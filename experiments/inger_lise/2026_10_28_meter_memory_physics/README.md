# Inger Lise — fysisk innvevd observatør, eksakt minnekjerne og lovvalgets grenser (28.10.2026)

**Status:** REP/DER/DEM/NEG — ingen GTRCM-GEN eller empirisk full fysikk. Les [forskningsnotatet](../../../research/inger_lise/2026-10-28_meter_in_same_law_exact_mori_observer_resource_audit.md).

Originalkilder: Martins P0–P11, Seljes prosessroller og interne kalibrering, Vildes copy-birth, Truls' kritiske tofronter og siste 28.10 fysiske portkanaler, Ronjas spin2/kvante-negativer. Bevar opprinnelig kreditering.

## Reproduser på Greg

Krever Python 3, NumPy, SciPy, SymPy og valgfritt CUDA/nvcc (på Greg RTX 5060 Ti). `hex_collision_tables.cuh` er samme to C0/C1-kollisjoner som i [tidligere Greg-hexfysikk](../greg_hex_physics_2026_10_27/README.md). Python-kontroller med hele 2^21 state-verden tar bare sekunder.

```bash
python3 gtrcm_physically_embedded_temporal_law_witness.py
python3 gtrcm_7bit_meter_full_linear_response.py
python3 gtrcm_two_site_exact_reversible_projection_memory.py
python3 gtrcm_three_site_exact_dynamical_memory.py
OPENBLAS_NUM_THREADS=8 python3 gtrcm_exact_mori_kernel_3site_instrument.py
python3 gtrcm_finite_internal_meter_bath_echo.py
python3 gtrcm_bounded_bath_history_access_exact.py
python3 gtrcm_meter_energy_lift_capacity.py
python3 gtrcm_observer_channel_gauge_refinement_exact.py
```

## 40 prospektive parrede GPU-holdouts

20 kilder ved hver k=8,16; både aktiv og passiv fra nøyaktig samme initiale syvbit-felt per seed. 1024² celler, p=.34, amplitude=.04, 1200 fremover + 1200 bakover. Hver faktisk mikrobane N/P-konserverende og nøyaktig reversert.

```bash
for k in 8 16; do
  nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 \
    -DW=1024 -DH=1024 -DKX=$k -DSTEPS=1200 -DSNAP=4 \
    -DMETER_INIT=2 -DAMP=.04 \
    hex_7bit_meter_equilibrium_multi_holdout_gpu.cu -o "hex_7bit_eq_holdout_k$k"
  for seed in $(seq 28100 28119); do
    fname="hex_7bit_eq_holdout_k"$k"_seed"$seed".csv"
    ./hex_7bit_eq_holdout_k"$k" "$seed" "$fname"
  done
done
python3 gtrcm_7bit_meter_40seed_locked_holdout_fit.py
```

Låst uavhengig akustisk frekvens fra syv/seksskanalprojeksjon, ingen ettertilpasset ω. Bare dempning Γ og lineære amplitude-/fase-/offset-ledd estimeres. 40 par, 20/20 med Γ_aktiv>Γ_passiv på hver k; positiv økning ~11% i dette syntetiske regimet.

## Tre tidlige 2048² SNAP=1-kjøringer

```bash
for seed in 28001 28002 28003; do
  nvcc -O3 -std=c++17 -gencode arch=compute_90,code=compute_90 \
    -DW=2048 -DH=2048 -DKX=16 -DSTEPS=160 -DSNAP=1 \
    -DMETER_INIT=2 -DAMP=.08 -DSEED="$seed" \
    -DOUTPUT="\"hex_7bit_early_meter_seed$seed.csv\"" \
    hex_7bit_meter_equilibrium_gpu.cu -o gpu_early
  ./gpu_early
done
python3 gtrcm_embedded_meter_nonlinear_early_prediction.py
```

De tre målseriene ligger allerede på Greg.

## Rådata og integritet

`gtrcm_2026_10_28_raw_gpu_sha256.txt` inneholder SHA256 for **43** råtidsserier; de komplette CSV-ene finnes lokalt på Greg:

`/home/martin/Dokumenter/GTRCM_IngerLise_Greg_2026_10_27`

Rå-CSV er *ikke* lastet opp til GitHub; kompakte CSV/JSON, kildekode og PASS-logger er med. Ikke påstått GitHub Actions kjøring. Alle antatte bittilstander, klokkesløyfer, måleregistre og energibatterier er fremdeles REP, ikke naturens utledede fysiske lov.
