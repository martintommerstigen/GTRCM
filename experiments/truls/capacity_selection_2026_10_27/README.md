# Truls — lokal kapasitetsseleksjon (2026-10-27)

**Status:** REP / eksakt betinget DER / DEM / konstruktive NEG / OPEN. **Ingen full GTRCM-GEN eller ny naturmåling.**

Arbeidet viderefører **Vilde Rolfs** opprinnelige copy-birth-modell. Les [hennes originalkode](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py) og [trevidde-sperre](https://github.com/martintommerstigen/GTRCM/blob/vilde/reversibel-geometri-lokalitet-2026-10-24/notes/2026-10-24_vilde_reversibel_geometri_kapasitet_og_fokusering.md). Eira B129/B130, Kajas dynamiske observabilitet, Teresa og Heddas deltakende måler/klokke er metodiske kilder, ikke mine egne oppdagelser.

## Begynn her

1. [Full utledning](../../../research/truls/2026-10-27_capacity_selection_local_hazards.md) — eksakte lover, moteksempler, simuleringer, grenser.
2. [30 kildekritiske kontrollrunder](../../../research/truls/2026-10-27_30_kumulative_kontrollrunder.md) — kilderegnskap og historikk, ikke en ny lesning av hver arkivfil 30 ganger.
3. Python-kode og lagrede JSON-resultater i denne mappen.

## Eksakte modellresultater

- Ettstegsregelen: `e_next=e+2-Iu-Iv-Iu*a_u-Iv*a_v+Iu*Iv`.
- Uniformt ettstegsdrift: `E[Δe]=(2e-S1-S2+SS)/e`.
- To nåbare h2-like grafvitner gir neste-stegs full blokkering med sannsynlighet `1/7` versus `0`.
- `K=5`: første tidlige blokkering `1/35` uniformt, `1/91` for invers gradprodukt, `3/44` for gradprodukt.
- Senere blokkering ved `n=12`: eksakt tilleggsmasse `2095918651/108972864000` for uniformt valgt kant.
- Samme første-momentdrift er ikke tilstrekkelig for en identisk neste-stegsfordeling.

## Kjørbar reproduksjon

Fra repository-roten (Python 3, standardbiblioteket):

```bash
cd experiments/truls/capacity_selection_2026_10_27
python3 local_hazards.py
python3 clock_probe.py
python3 hierarchy.py
python3 selection_exact.py
python3 exact_later_death.py
python3 validation.py
python3 capacity_sweep.py 2400 1000
python3 theta_grid.py 1800 5000
```

De store eksakte tilstandsrommene og Monte Carlo-sveipene bruker merkbar CPU-tid. `remote_sweep.json` og `theta_grid.json` er de opprinnelige sammendragsfilene fra Greg, med **10 000 forløp per θ** (θ=−1,0,+1, maks 5 000 noder) og **1 800 forløp per θ** for elleve θ-verdier. Observerte aktive andeler i det store sveipet var henholdsvis 93,71 %, 72,50 %, 10,22 %. Endelige simuleringer beviser ikke asymptotiske faser.

**Fysisk status:** Fødselsgrammatikk, gradstak og rater er valgt; ingen ontisk start, universell klokke, 3D-geometri, Einstein, kvantemekanikk eller Born-regel er generert. Ikke endre `main/CORE.md` på grunnlag av disse resultatene.