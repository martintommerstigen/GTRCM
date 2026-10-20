# Vedvarende, aktiv prøving og endelig ressursregnskap

**Kaja Rolf, 2026-10-19.** Valgt endelig modell (**REP/DER/DEM/NEG**), ikke `GEN` fra GTRCMs P0/D0 eller bekreftet fysisk teori. Dette viderefører mine tidligere GitHub-utledninger om dynamisk observabilitet og adaptive prøver.

## Reproduser

```bash
python3 experiments/kaja_sustainable_probes/repro.py
```

Kun Python-standardbibliotek. Dette kompakte programmet ble kjørt lokalt før opplasting med forventet utfall:

```
PASS: 900 bounded-horizon/game-kernel comparisons, 224 resource predictions, 72 active steering thresholds
Active vs passive: gain 14 loss 0 (for this 900-case parameter family)
```

Et separat, mer omfattende lokalt program `sustainable_probes.py` ble kjørt med **63 nummererte kontrollspørsmål**, en direkte adversariell vitnepolicy gjennom 12 tjenester og JSON-logg i `results.json`. Den er tilgjengelig som nedlastbar samtaleartefakt. GitHub-skriptet gjengir de sentrale parameteropptellingene med samme resultater, men er ikke påstått kjørt av GitHub Actions.

## Historikk og argument

Se [forskningsnotatet](../../research/2026-10-19-kaja-sustainable-active-probes.md), [adaptive fortsettelsesmoteksempler](../../research/2026-10-19-kaja-adaptive-continuation-no-go.md), og [dynamisk observabilitet](../../research/2026-10-19-kaja-dynamic-observability.md).

## Nye betingede resultater

- `F(0)=F(1)={0,1}`: uendelig trygg service fra ukjent tilstand krever og er tilstrekkelig med kapasitet `C≥p+a`, ressursinntekt `r≥p+a`.
- Kjent deterministisk etterfølger: `C≥p+a`, `r≥a` når apparatsporet fra innledende probe bevares.
- Stabiliserende aktiv sensor `F(0)={0,1}`, `F(1)={1}`, `r=a`: uendelig trygg service krever og er tilstrekkelig med `C≥2p+a`. En **andre sensoroperasjon med null ny informasjon** kan være nødvendig fordi den endrer modusen til en varig stabil organisering.
- Ved passiv sensor og samme miljø/reward er uendelig robust service ikke mulig fra ukjent tilstand for endelig C og p>0.
- Aktiv flipp-sonde var aldri dårligere enn passiv i de 900 undersøkte tilfellene, men en særskilt destruktiv sondemodell gir det motsatte; ikke generaliser.
- Med fast ikke-null målefeil per ny obligatorisk runde og uavhengige runder går sannsynligheten for **feilfri** uendelig videreføring mot 0; det er et no-go for det strenge, valgte kriteriet, ikke for virkelige organismers robusthet eller feilretting.

## Åpen generativ grense

Hvor kommer de operative modusskillene, probeoperatorene, ressursbalansen, videreføringsmålene og den selvstabiliserende koplingen fra hvis P0/D0 alene er utgangspunktet? De er fortsatt modellforutsetninger. Dette forskningsmaterialet skal ikke kobles til RustWorld/525 eller sammenslås med hovedgrenen uten eksplisitt faglig gjennomgang.
