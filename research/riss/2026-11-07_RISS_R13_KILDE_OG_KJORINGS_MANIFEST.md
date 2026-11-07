# Riss R13 — kilde-, måle- og kjøremanifest

**Dato:** 2026-11-07. **Gren:** `research/riss-r13-chiral-access-and-anomaly-2026-11-07`.
**Proveniens:** Martin GTRCM P0–P11/P1a → Knut R12–R17 → Riss R11–R12 → Riss R13. Alle egne testresultater er REP/DEM/NEG, ingen fundamental GEN.

## Utledninger og kontrollprøver

- Fullstendig Python-kilde: `experiments/riss/riss_r13_operative_chirality.py`. 47 navngitte, begrensede matematiske assertion-kontroller. 47/47 PASS i lokal utføring. Kjørt kilde SHA-256: `a1ace86f619075f3071c3404c50d81eacff64ca754f6232c9e54d2f3c46691d6`. Lokal logg SHA-256 `226da9b384b34d598908db7431f9432d5761e87142a2b16d3c3f394fb7750b22`.
- GitHub-commit for Python: `ee257ec46b74f1ed6ea51d71ea4a44c6303bc9b1`, blob `fe707abb5b26f63c647ab501d3c0f430b8fc8163`.
- GitHub-commit for hovednotat: `d944b36e3bb99ed1019839471e7cf91dc626689b`, blob `8f19ac33f8eee5e6f100808b31afb583a341214c`.
- **Tilbakehentingskontroll:** Python-filen hentet tilbake fra GitHub og sammenlignet tegn for tegn mot den komplette kilde-snapshoten eksportert fra lokal kjøring; `exact=true`, tegnlengde 13 136. Hovednotat hentet tilbake og tittel/innhold kontrollert.
- **Greg:** Hele GitHub-Python-kilden (ikke en kopiert pseudokode) kjørt via read-only heredoc i tilkoblet terminal. Python rapporterte `RISS R13: 47 bounded formal checks PASS`, prosess avsluttet. PID 224303.
- **Mac:** Nøyaktig samme GitHub-kilde kjørt via read-only heredoc i tilkoblet terminal. Samme `47 bounded formal checks PASS`, prosess avsluttet. PID 46065.
- **Wolfram:** Uavhengig beregning av R12 tree-ratio for pion/kaon, p(mu ved pi), alle fire eksakte lokale anomalier, symbolsk aligned-amplitudeidentitet og `|z|²=1` ga samme tall. Dette er matematisk sekundærkontroll, ikke naturmåling.
- **Faktisk ekstern naturmåling:** Abela et al. (1983), \(h(\mu^-)=+0.99\pm0.16\) i negativt pionhenfall, støtter forventet V–A-fortegn og skiller den valgte speilmodellen. Resultatet var kjent før R13, ingen blindtest.

## Sikret avgrensning

- 47 programmerte kontroller er ikke 47 uavhengige fysiske forsøk, og 24 gjennomgangspass i notatet er 24 åpne revisjonsspørsmål, ikke modellvekttrening.
- Anomalikansellering kontrolleres med **importerte** Standardmodell-representasjoner og hyperladninger. Det følger ingen ny partikkelteori fra GTRCMs P0.
- Pseudoskalar-konstruksjonen med `epsilon_P^ell=(1-z)m_ell/B_P` og `|z|=1` bevarer bare valgte **ikke-radiative on-shell tolegemeprosesser**, og kan i noen sammenhenger være en uobserverbar total fase. Alternativ full gauge-konsistent EFT og annen empiri ble ikke verifisert.
- Et fysisk uavhengig amplitude-interferensreferanseinstrument ble ikke demonstrert; det er merket betinget, ikke `JA`.
- R13s negative resultat handler om dataidentifikasjon og lovseleksjon under valgte antakelser, **ikke** en universell no-go for enhver mulig GTRCM-generator.
- Physical Review D-artikkelen om ikke-standard anomalifri hyperladning ble **akseptert 2. november 2026**, ikke rapportert som endelig publisert tidsskriftnummer.
- `CORE.md`, Knuts filer og R12-historikken er urørt. Bevar pilene.

## Fremtidig terskel

Neste post bør ha en kildekalibrert kontrast der nye data eller et gyldig nytt matematisk prinsipp faktisk utelukker en rivaliserende lov. Lås utledning/premisser før uavhengig datainnhenting og rapporter dersom den feiler. Kravet om ny fundamental prediksjon er ikke oppfylt av R13.
