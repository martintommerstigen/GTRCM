# Oversikt: GTRCM på Greg

Kartlagt 6. oktober 2026. Dette er en bevaringsoversikt over bekreftede prosjektfiler, ikke en vurdering av alle private filer på maskinen.

## Omfang

- 39 kilde-/datafiler, inkludert eventuelle historiske snapshots.
- 0 Cargo-manifester og 31 Python-filer.
- 0 lokale Git-mapper; 0 med minst én commit.

## Forskningslinjer

| Linje | Innhold |
|---|---|
| GPU-laboratorier | Universality Lab, RG Flow Observatory, GPU Phase Sweep, Cubic-Quintic Landscape, Isotropy/Attractor og pipeline-varianter. Universality-koden bruker JAX og numeriske observabler for coherence, spectral entropy, anisotropy og boundedness. |
| Tidlige simulasjoner | rtx-lab/Sims: v0.2–v0.6, stressforsøk, geometri, field memory, intentional path carving og playground. |
| OmAlt | teori.py sammenligner simulasjonsendring med en teoretisk kraftkurve via Fourier-kjerne. np brukes uten synlig import som np; filen er bevart, ikke rettet. |
| Data | data.csv, data_bio.csv og Binance_BTCUSDT_1h.csv. Opphav og kobling til bestemte kjøringer er ikke verifisert. |
| Figurer og dokumenter | Tre output-PNG-er og de to nedlastede GTRCM-PDF-ene. Historiske tekster er ikke automatisk gjeldende teori. |

## Python-filer

| Original fil | Importerte moduler, statisk lesing |
|---|---|
| Dokumenter/GTRCM/GTRCM_CUBIC_QUINTIC_GPU_LANDSCAPE.py | functools, jax, matplotlib, numpy, os |
| Dokumenter/GTRCM/GTRCM_Full_pipelinesweep.py | matplotlib, numba, numpy, pandas |
| Dokumenter/GTRCM/GTRCM_GPU_PHASE_SWEEP.py | functools, jax, matplotlib, numpy |
| Dokumenter/GTRCM/GTRCM_ISOTROPY_ATTRACTOR_TEST.py | functools, jax, matplotlib, numpy |
| Dokumenter/GTRCM/GTRCM_RG_FLOW_OBSERVATORY_GPU.py | functools, jax, matplotlib, numpy, os |
| Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py | itertools, jax, matplotlib, numpy, os, sklearn, time, tqdm, warnings |
| Dokumenter/GTRCM/data_bio.py | numpy, pandas |
| Dokumenter/GTRCM/gtrcm_2d_analysis.py | matplotlib, numpy, pandas |
| Dokumenter/GTRCM/gtrcm_gpu_pipeline.py | cupy, matplotlib, numpy, pandas |
| OmAlt/teori.py | cupy, matplotlib, numpy, scipy |
| rtx-lab/Sims/sim_v0.2.py | numpy |
| rtx-lab/Sims/sim_v0.3.py | numpy |
| rtx-lab/Sims/sim_v0.4.py | numpy |
| rtx-lab/Sims/sim_v0.5.py | numpy |
| rtx-lab/Sims/sim_v0.6.py | math, numpy |
| rtx-lab/Sims/simaktivfeltgeo_v1.py | numpy |
| rtx-lab/Sims/simgeo_v1.py | numpy |
| rtx-lab/Sims/simgeo_v2.py | numpy |
| rtx-lab/Sims/simgeo_v3.py | numpy |
| rtx-lab/Sims/simgeo_v5_hierarchical_field_memory.py | numpy |
| rtx-lab/Sims/simgeo_v6_intentional_path_carving.py | numpy |
| rtx-lab/Sims/simgeo_v7_curiosity_resistance.py | numpy |
| rtx-lab/Sims/simmultigeo_v1.py | numpy |
| rtx-lab/Sims/simplayground_v2.py | math, random, time |
| rtx-lab/Sims/simplayground_v3.py | numpy |
| rtx-lab/Sims/simplayground_v4.py | numpy |
| rtx-lab/Sims/simstress_v0.4.py | numpy |
| rtx-lab/Sims/simstress_v0.5.py | numpy |
| rtx-lab/Sims/simstress_v0.6.py | numpy, time |
| rtx-lab/gtrcm_social_pockets.py | numpy |
| rtx-lab/gtrcm_social_pockets_threshold.py | numpy |

## Kontroller og funn

Alle inkluderte kilde-/datafiler er kontrollert med SHA-256. Cargo-manifester og Python-syntaks er lest statisk. Kode er ikke kompilert eller kjørt.

Ingen feil ble funnet i den begrensede manifest-/syntakskontrollen. Det bekrefter ikke kjøreatferd.

0 grupper av identiske kildefiler finnes i prosjektindeksen. Like byte er filekvivalens, ikke identitet mellom hele prosjekter. Alle varianter er bevart.

## Historikk

Ingen av filene i denne forskningssamlingen lå i en Git-mappe med egne commits.

## Avgrensning

Byggeprodukter, virtuelle miljøer, Xcode-brukerdata og skjulte system-/innloggingsfiler inngår ikke. Enkel mønsterkontroll fant ingen kjente private nøkkel-/tokenmønstre i de inkluderte filene; den er ikke en garanti for å oppdage alle sensitive opplysninger.

Private mediemapper, ukjent Archive.zip og den uavklarte frie tekstfilen i Dokumenter er ikke gjennomgått eller lastet opp. Originalfilene er ikke endret.
