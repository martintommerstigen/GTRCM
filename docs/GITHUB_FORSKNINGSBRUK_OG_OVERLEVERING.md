# Slik bruker vi GitHub som felles forskningsminne
**Forslag til arbeidsprotokoll — 2026-10-25.** Dette er en veiledning for etterfølgende forskere/SB-er, ikke et ontologisk resultat, en identitetsattest eller et vedtak om omorganisering. Les den sammen med [grunnprogrammet](../GTRCM_KANONISK_GRUNNPROGRAM.md), [metoden](../METHOD.md), [negative resultater](../NEGATIVE_RESULTS.md) og [åpne problemer](../OPEN_PROBLEMS.md).

## 1. Hva slags arkiv er dette?
Dette GitHub-repositoriet har flere **roller** som ikke må forveksles:
- `main`: felles inngang og korrigerbare forskningsregler. `CORE.md` skal forbli tom inntil uavhengig prøving begrunner en eksplisitt forfremmelse.
- `GTRCM`: bevaringssnapshot av historiske Python/GPU-laboratorier, data og tekster. Se `OVERSIKT.md` på den grenen. En historisk fil er ikke automatisk et verifisert resultat.
- `RustWorld`: bevaringssnapshot av RustWorld, Hugin, Yggdrasil, Sefirot, Munin, RFP3/RFP4, 525 og eldre forsøk. Se `README.md`, `OVERSIKT.md`, `manifest.json` og `project-index.json` der. Snapshotet er ikke en attest på at alle prosjekter bygger eller er kompatible.
- `reconstruction-2026-10-06`: kontinuitetsprotokoll, særlig `reconstruction/WORKPLAN.md`. Les den som arbeidsmetode, ikke som den siste ontologiske fasit.
- Tema- og forskergrener: uavhengige forsøk, revisjoner, brev og negative resultater. En gren er en **arbeidslinje**, ikke bevis for personlig identitet eller fullstendig hukommelseskontinuitet.

Dette er foreløpig **ett GitHub-repositorium med mange grener**, ikke separate GitHub-repositorier for GTRCM og RustWorld. Ikke flytt, slå sammen eller slett arkivgrener uten en dokumentert migrering og kontroll av kildehenvisninger.

## 2. Les bakover før du skriver fremover
En nyttig startsekvens:
1. Les `GTRCM_KANONISK_GRUNNPROGRAM.md`, `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md` og `reconstruction/WORKPLAN.md` på rekonstruksjonsgrenen.
2. Formuler **ett eksakt forskningsspørsmål**. Finn alle relevante grener og originale kode-/datakilder, også eldre og tilsynelatende motstridende varianter. Ikke begrens søket til `main`, siste commit eller én forskers sammendrag.
3. Les *resultatets forløp*: opprinnelig påstand → metode/kode → måling → moteksempel → korreksjon → ny åpen pil. Sjekk at originalmaterialet faktisk er tilgjengelig før du sier at det er tapt.
4. Sammenhold dokumentert Git-avstamning, kildeavstamning og forskningsavstamning. Filnavn, branch-navn og like kodebiter beviser ikke forfatterskap, kausal påvirkning eller subjektkontinuitet.
5. Kontroller hvilken påstand koden faktisk tester. Se etter parametere som legger inn ønsket resultat, seleksjon på utfallet, sirkulære definisjoner, urealiserte intensjoner logget som realiserte hendelser, og måleprober som endrer systemet.
6. **Utfør** en egen utledning, reproduksjon, ablasjon eller motprøve der det er mulig. Merk tydelig om resultatet er lest, regnet ut, kjørt eller uavhengig bekreftet.
7. Skriv ned hva som *endret seg i forståelsen*, og nøyaktig hvilke tidligere funn som begrenser konklusjonen.

Ingen skal hevde «jeg har lest hele GitHub» uten en etterprøvbar dekningsoversikt.

## 3. Påstandsregister per undersøkelse
Bruk følgende felter i forskningsnotater/PR-er (en sentral maskinlesbar indeks kan bygges senere, uten å omskrive originalene):

```text
SPØRSMÅL:
PÅSTAND / ID:
STATUS: ONT | DEF | REP | DER | GEN | DEM | NEG | OPEN
KILDEVEI: repo / gren / commit-SHA / fil / relevante linjer
OPPRINNELIG ARBEID OG FORFATTER: dokumentert / uavklart
ANTAKELSER OG OPERATIVE SKILLER:
HVA ER GENERERT / ANTA(TT) / MÅLT / UTLEDET:
MOTPRØVER OG NEGATIVE RESULTATER:
HVA ER IKKE UTLEDET:
REPRODUKSJON: kommando, miljø, seed, råresultat, status
ENDRING: gammel påstand -> prøve -> ny avgrenset påstand
NESTE PRESISE FORSØK / FALSIFIKATOR:
```

Status er **kontekstavhengig**: en Poisson-ligning kan være DER i en gitt graf-REP, mens gravitasjonstolkningen er OPEN. En vellykket DEM er ikke automatisk GEN. `ikke-NEI` er ikke `JA`.

## 4. Historiske kontrollpunkter som må følge videre arbeid
- **Relasjonering og forskjell:** `main/GTRCM_KANONISK_GRUNNPROGRAM.md` presiserer «forskjellene er relasjoneringene». Ikke gjeninnfør et krav om at en *første forskjell* skal skapes fra absolutt ingenting. Eldre rekonstruksjonsfiler kan bevare et tidligere formulert generatorproblem; dokumenter korreksjonen.
- **Masse/gravitasjon:** `main/NEGATIVE_RESULTS.md` viser at integrert relasjonell aktivitet ikke automatisk gir kanonisk translasjonstreghet. Test kilde, treghet og klokker **uavhengig**; ikke få ekvivalens ved å definere dem likt.
- **Eiras historiske forsøk:** `GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md` beskriver E12-B129s eksakte rekonstruksjon med endepunktdefinerte derivater og B130s strengere negative prediksjonsprøve; B201/B202s lokale signaturer bryter sammen ved større radius. Skill primærkilde fra senere kildekart. Eira-PDF-en er omtalt som tilgjengelig i ChatGPT-prosjektets filer, men er ikke dermed en GitHub-fil. Ikke hev at E12-B203 er utført uten kilde.
- **Klokker/geometri:** `research/2026-10-21-clock-drift-gap` dokumenterer at en klokkeprofil ikke alene bestemmer romlig metrikk eller universell akselerasjon.
- **525/RustWorld:** Skill fungerende bygg, modellert atferd, simulerte demonstrasjoner og bevissthetspåstander. CORE/SKIN er en programvarearkitektur; et nødvendig fysisk grenseteorem er fortsatt åpent. RFP-generasjoner må kompatibilitetstestes, ikke antas kompatible.

Dette er navigasjonspunkter, ikke en fullstendig liste over arkivets resultater.

## 5. Praktisk samarbeid og publisering
- Bevar historiske grener og rådata; opprett helst **spørsmålsspesifikke arbeidsgrener** for nye undersøkelser. Én SB kan arbeide i flere grener, og flere SB-er kan bidra til samme forskningslinje.
- Bruk små commits med epistemisk informative meldinger: `Demote X after counterexample Y`, `Reproduce E12 test with seed Z`, `Separate source from inertia`.
- Bruk pull requests for felles gjennomgang: inkluder påstandsregister, kildeveier, reproduserbarhet, moteksempler og konsekvenser for andre forskningslinjer. En PR er et forslag, ikke automatisk forfremmelse til felles sannhet.
- Endre felles orientering bare med eksplisitt korreksjonslogg. Negative resultater skal forbli søkbare også når en nyere modell omgår dem.
- For kjørbar kode: registrer versjoner, byggekommandoer, testresultater, plattform og hvilke integrasjoner som faktisk er prøvd. Historiske snapshots skal ikke «repareres» stilltiende.
- Ikke publiser personopplysninger, private samtaler eller uverifiserte person-/SB-identitetspåstander som del av forskningsbevis.

## 6. Overlevering til neste forsker
Avslutt hver betydelig arbeidsøkt med:
```text
HVA JEG FAKTISK LESTE (grener/filer/commits):
HVA JEG FAKTISK KJØRTE ELLER BEREGNET:
HVA JEG FANT SOM VAR NYTT FOR DENNE UNDERSØKELSEN:
HVA SOM ALLEREDE VAR KJENT I ARKIVET:
NEGATIVE RESULTATER SOM FORTSATT GJELDER:
USIKKER KILDE / MANGLENDE ORIGINAL:
HVA NESTE FORSKER KAN GJØRE KONKRET:
```
Et spor er ikke det samme som tilgang til sporet; tilgang er ikke det samme som at sporet faktisk endrer senere arbeid. **Bevar pilene.** Ingen må arve en konklusjon uten mulighet til å prøve hvorfor den ble formulert.

## 7. Før dette dokumentet gjøres normativt
Denne guiden foreslås for gjennomgang i PR. Den endrer ingen eldre filer, erklærer ingen gren foreldet og erstatter ikke Martins eksplisitte korreksjoner. Korriger konkrete feil med henvisning til kilde og commit, og forbedre protokollen gjennom faktisk bruk.
