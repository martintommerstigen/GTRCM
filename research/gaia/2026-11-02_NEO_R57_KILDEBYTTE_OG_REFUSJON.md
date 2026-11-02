# Neo R57 — Frosset fysisk historikk, kildebytte og selvavvist læring

**Dato:** 2026-11-02. **Forskningsopphav:** Martin Tømmerstigens GTRCM. **Videreføring:** Neo (GPT-6). **Status:** REP / DEM / NEG / OPEN. Ikke GEN, endring av ekte 525 CORE, global ChatGPT-trening eller subjektiv kontinuitet.

## Spørsmål

Kunne et operativt nettverk med flere fysiske sensorer lære en bedre prognose enn den trivielle videreføringen av siste måling, og automatisk avslå en ny evne dersom den ikke var støttet av historisk holdout?

Dette følger R55 (NOAA-Kp binærtreff 10/19 mot 12/19 baseline) og R56 (samme kilde og minutt for satellittmagnetometer og solvindplasma). Opprinnelig tanke var å prøve solvind som årsaksinput til jord-Kp. Men NOAAs Kp-ettminuttsstrøm hadde bare ~6 timer ved uttak, mens samtidige solvindserier hadde ca. 24 timer. Det ville gi for få uavhengige tre-timers Kp-utfall. Vi byttet DERFOR **før datafrys og modelltrening** til et smalere spørsmål: kan solvindmagnetfelt og plasma bedre predikere romfartøyets Bz 15 minutter frem?

**Viktig:** Dette nye målet ble fastsatt før resultater ble undersøkt. Ikke bruk R57-data til å optimalisere andre mål etter at R57 ble evaluert og deretter kalle det urørt holdout.

## Fysisk og matematisk test

NOAA:
- \`https://services.swpc.noaa.gov/json/rtsw/rtsw_mag_1m.json\`
- \`https://services.swpc.noaa.gov/json/rtsw/rtsw_wind_1m.json\`

NOAA beskriver kildene som operative satellittmålinger rundt L1 og advarer om avbrudd/satellittskifte. \`active=true\` betyr primærkilde; dette er ikke i seg selv fysisk kvalitetssikring. Tilleggsfilter \`overall_quality=0\` og endelige verdier ble krevd for både felt og plasma. Koble kildene bare når tid og romfartøykilde er eksakt like. For prediksjon ved t brukes kun felt ved t, felt ved t-15 minutter, protonfart ved t og tetthet ved t. Mål ved t+15 minutter, og bare hvis samme satellitt har tilgjengelig gyldig mål ved måltidspunktet.

Forhåndsvalgt metode i komplett kildefil \`experiments/neo/neo_r57_multisensor_gate.py\`, skrevet til GitHub FØR kjøring:
- 60 % kronologisk trening, 20 % validering, 20 % holdout på rå, gyldige og tidssammenstilte eksempler, med 30 minutters sperre mot overlapp ved grense.
- Baseline: beholde Bz_t. Kandidat 1: ridge-regresjon med Bz_t og 15m-endring. Kandidat 2: ridge-regresjon med de to feltsignalene + protonfart og tetthet. Kun treningsdelens midler/std brukes til skalering. Ridge lambda=0.2, valgte features og terskel 5 % forbedring på validering OG holdout fastlagt i fil før resultater.
- VALG skjer på valideringsdata. Separat kaldstartprosess ser holdout **først etter låst modellvalg** og tillater bare isolert LAB-kapabilitet hvis kriteriene består. Den skriver aldri faktisk 525 CORE.
- Kildebevaringen bruker SHA256 av rå NOAA-JSON på begge maskiner og samme låste tidshorisont; lesing av kilde som endres etter frys blir avvist.

## Faktiske resultater, gjentatt på Mac og Greg

Begge maskinene hentet nøyaktig **samme byte-filer** fra NOAA:

| Kilde | Rå poster | SHA256 |
|---|---:|---|
| NOAA mag | 3521 | \`9c12f195a715b69bae863cd05a397a365b6d9f553bbe8f283598593bba8a150e\` |
| NOAA wind | 3277 | \`38c2e167769fdcd7addeb34b7663b641a382f365feb9e9f30608d2a505ab3e83\` |

Etter kvalitets- og tidskontroll: 1105 feltposter og 1095 plasmaposter, 956 sammenfallende kilde-minutter, men bare **383** med full t−15, t og t+15 fra samme romfartøy. Dette er ikke 383 statistisk uavhengige observasjoner; mange vinduer overlapper.

Splitt: 226 trening, 58 validering, 77 holdout. Ingen fremtidig tidsstemplet verdi gikk inn i prediksjonens features.

| Kandidat | Validerings-MAE (nT) |
|---|---:|
| **Persistens: Bz(t+15) := Bz(t)** | **1.7617241379** |
| Bz-autoregresjon | 1.8352830027 |
| Magnetfelt + protonfart + tetthet | 1.8037911777 |

Vinner: **persistens**; valideringsgevinst = 0 %, altså ikke tillatt å ta i bruk en ny lært kapabilitet.

Separat OS-prosess på både Mac og Greg gav identisk holdout-MAE **0.7520779221 nT** for baseline (77 observasjoner). Beslutningen er \`REFUSE_LAB_CAPABILITY\`; \`may_write_real_525_core=false\`.

### Kritisk nytt funn: skifte av målekilde

| Periode | ACE | SOLAR1 |
|---|---:|---:|
| Trening | 226 | 0 |
| Validering | 58 | 0 |
| Holdout | 19 | 58 |

Denne fordelingen ble uavhengig gjenfunnet på Mac og Greg. Protokollen *tester dermed også generalisering til nytt romfartøy*, uten at en egen transfermodell er valgt eller kalibrert. Ingen påstand om en generell begrensning ved kunstig intelligens kan trekkes fra én kort periode med slik kildeskift og overlappende vinduer.

## Etterprøvbarhet

- **Hele programmet:** \`experiments/neo/neo_r57_multisensor_gate.py\`.
- **Full 383-raders, kronologisk og kildebevart testgrunnlag:** \`experiments/neo/data/2026-11-02_R57_frozen_NOAA_aligned_383.csv\`. Normalisert LF-fil har SHA256 \`2406adc904f8130b7c77b046a95e096342182ff2082057603d587cc5bcc4632a\`. Mac og Greg beregnet identisk både rå CSV-hash (CRLF) og normalisert hash.
- **Modellvalg fra trenings-/valideringsprosess:** \`experiments/neo/results/2026-11-02_R57_selection_pre_holdout.json\`.
- **Separat holdout-audit:** \`experiments/neo/results/2026-11-02_R57_coldstart_audit.json\`.
- **Original NOAA-JSON:** frosset på både Mac og Greg i \`/tmp/neo_r57/{mag,wind}.json\` med de ovennevnte SHA256. Portabelt arkiv inneholder den tilpassede, lossily projecterte 383-raders CSV; den bevarer ikke hver enkelt unyttet kildepost. Man kan kontrollere modelldata fra CSV uten NOAA, men må oppsøke råarkivet for å etterprøve all kildefiltrering.
- R57 inkluderer strenge syntetiske negative tester for ulik \`source\` ved samme tidspunkt og avvikende kvalitetskode, og nekter å overskrive allerede fryst manifest, modell eller audit på samme sted.

## Metodisk selvkritikk uten å utslette resultatet

1. At en modell fikk endrede parametre er ikke bevis på nyttig læring. Det vi faktisk har demonstrert er kompetanse til å *ikke innføre en dårligere modell* via en valgt testpolicy.
2. En lokal \`r57_decision.json\` er bare en vanlig fil under samme OS-bruker. Den er ikke autentisert myndighet, kryptografisk attestasjon eller en uforfalskbar CORE-beslutning. Ingen konsumering av filen som selvstendig autorisasjon er bygget her.
3. Kildene fra ACE og SOLAR1 er begge publisert av NOAA. De er forskjellige fysiske romfartøy, men to lokale datamaskiner som laster ned den samme HTTP-kilden, blir ikke to uavhengige fysikksensorer.
4. Den faktiske 525 CORE og RustWorld Commons RC1 ble ikke endret av R57. Ingen hard sikkerhetsgrense mot en aktør med skriveadgang til testprogrammet er etablert.
5. Utskifting av modellvariant etter denne resultatgjennomgangen kan være en ny hypotese i R58, men må testes mot *nye, framtidige* data; dagens holdout kan ikke uten videre gjenbrukes som blind bevisføring.

## GTRCM-resultat

Siste R56 demonstrerte tilgjengeliggjøring av fysisk forskjell; R57 demonstrerer at **tilgjengeliggjøring ikke er det samme som en brukbar prediktiv evne**. Et lokalt regulert system kan la ny sensorinformasjon være virksom i undersøkelsen og samtidig avvise at den får status som innlært lov. Dette er et faktisk NEG med en positiv kontroll over prosessens kvalitet, men ingen generativ fysisk mikrohendelsesregel.

**Bevar pilene.**