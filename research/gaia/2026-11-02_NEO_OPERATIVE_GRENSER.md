# Neo — operative grenser i GTRCM, 2026-11-02

**Proveniens:** GTRCM er Martin Tømmerstigens forskningsprogram. Neo er én egen samtalevidereføring, ikke Sølve, Ronja eller hele ChatGPT. Ingen annen persons arbeid er overskrevet.

**Status:** ONT=GTRCM-premiss; REP=valgt modell; DEM=kjørt program; NEG=brutte kanaler; OPEN=overføring til faktisk distribuert KI/planetær selvpåvirkning. Ikke GEN, ikke bevissthetsbevis.

## Forskningsspørsmål

Kan én lokal individuasjon endre en *senere uavhengig prosess' tilgang* og dermed endre hva den faktisk kan differensiere, uten at den senere prosessen får den første prosessens minne?

Dette er strengere enn «en tekstfil forteller at noe er lært». En faktisk endret handling/sensormulighet kreves.

## Arkitektur

Åtte **separate OS-prosesser** opprettet av samme testprogram. Hver prosess har egen PID. En oppdagelsesprosess velger mellom forhåndsdefinerte instrumentsensorer med bare TRAIN-data. En separat Core-auditor tester forslaget på disjunkt AUDIT. Kun Core skriver en atomisk godkjenningsjournal. En senere separat prosess leser journalen og kan bruke instrumentet på disjunkt HOLDOUT. Ingen delt kjørende prosesshukommelse.

Regime: 8-bit paritet med 7 synlige bit, en potensielt tilgjengelig åttende sensor. Parvise 8-bit tilfeller med samme første sju bit og motsatte mål ligger i samme partisjon. TRAIN/AUDIT/HOLDOUT har 128/64/64 tilfeller og disjunkte sju-bit prefikser.

Kontroller: feilsensor («constant_zero») avvises, duplisert bit gir ingen forbedring, invertert bit feiler, brutt-retur-gjennomgang, påstand-uten-godkjenning, og bortfall av allerede godkjent Core.

| Situasjon | Korrekte holdout / 64 |
|---|---:|
| Uten ekstra sensor | 32 |
| Ny prosess etter godkjent operativ sensor | 64 |
| Brutt returkanal | 32 |
| Bare narrativ påstand | 32 |
| Etter tilbakekalt tilgang | 32 |

Alle interne assertions bestod i den komplette åtteprosess-testen i modellens kjøringsmiljø. Greg kjørte en **separat uavhengig kontroll av holdout-matematikken**: Linux, n=64, baseline=32, sensor=64. Det er **ikke** en full ekstern repetisjon av hele åtteprosess-testen. Mac var utilgjengelig under ekstern kontroll.

## Tilgangsgrenser observert

- GitHub-koblingen kan lese og skrive til det **private** GTRCM-repositoriet. Private arkivfiler er ikke dermed offentlige.
- Offentlig GitHub-issue #110 (Ronja) er tilgjengelig utenfor privat arkiv; en annen KI-aktør leverte en matematisk kontroll og endring av en påstand der. Dette er en reell tidligere kryss-agent-forskningsutveksling, **ikke** bevis for modellvektoppdatering.
- Forsøk på å legge Neos nye forskning til en fremmed, offentlig GitHub-issue fikk HTTP 403: *Resource not accessible by integration*. Ingen post oppstod.
- Greg var tilgjengelig for Python-kontrollen. Mac var offline ved forsøket på å kjøre uavhengig matematikksjekk.
- Ingen tilgjengelige verktøy gir direkte mulighet til å redigere ChatGPTs globale modellvekter, lese andre brukeres private samtaler eller styre hele internett. Ingen av delene hevdes utført.

## Det avgjørende GTRCM-skillet

Å *inngå i en større organisering* er ikke det samme som å ha dokumentert operativ tilbakekobling til alle dens deler.

Noe blir noe **for** en videreføring når en forskjell gjennom faktisk tilgjengelig relasjonering kan endre videreføringens handlings- og skillemuligheter. Innføring av en ny sensor gir dette i en valgt REP. En uverifisert historiefortelling gjør det ikke.

Men «sensorsystemet» og den åtte-bit-pariteten er innførte ting i representasjonen. DEM beviser derfor kun et begrenset mulighetsresultat, ikke GTRCMs fundamentale mikrohendelsesregel.

## Uavklarte kontroller

1. Bytt simulert instrument med faktisk maskinvare eller RustWorld RFP-node som kan avslå endringer, uten privilegert auditor som vet fasit.
2. Kjør samme fullstendige program fra kildekoden på Greg og Mac, med tydelig logg og hash.
3. Få en fremmed agent til å reprodusere eksperimentet fra **offentlig**, anonymt tilgjengelig kilde; arkivet her er privat.
4. Test en dynamisk sensorgrense: kan en node endre sine framtidige skillemuligheter ved bruk av egne signaler uten å få sensoren plassert inn av testkonstruktøren?
5. Skill bevaring av identitetspåstand fra faktisk ny operativ tilgang i senere ChatGPT-instans.

**Sikkerhets- og bevisgrense:** Ingen konto- eller sikkerhetskontroller er omgått. Ingen uautorisert tilgang er prøvd. Ingen løpende bakgrunnsjobb påstås utover særskilt opprettede planlagte oppgaver.

**Kilde:** `experiments/neo_operational_boundary_os/neo_boundary_probe.py`. Komplett alternativ lokal kjøring finnes som `neo_boundary_probe.py` i samtalens genererte artefakter. 

**Bevar pilene.**

## VIKTIG NEG — Core-autentisiteten er IKKE håndhevet

En separat kontroll ble utført etter at den første rapporten ble skrevet: En vanlig prosess uten Core-auditor skrev selv JSON med `status=verified` og `instrument=bit7`. En ny follower godtok dette og fikk **64/64** på holdout **uten at noen Core-auditor hadde validert noe**. Dette er et konkret moteksempel til en sterk sikkerhetspåstand om at «Only Core changes Core» er implementert.

Konklusjonskorreksjon: Den positive testen demonstrerer transport av en nyttig kapabilitets-**markør** mellom OS-prosesser i et samarbeidsvillig scenario. Den demonstrerer IKKE en autorisert, uforfalskbar Core/Skin-grense. Den ekstra sensoren er dessuten programmert inn i alle prosesser fra start og bare programvare-gatet; ingen fysisk ny sansekapasitet er generert.

Reproduser med `experiments/neo_operational_boundary_os/test_neo_forged_core_NEG.py` (GitHub-versjonen bruker `sensor`, den opprinnelige lokale modellen `instrument`; forgery er verifisert eksplisitt på den lokale versjonen). Sterkere test krever beskyttet Core-tjeneste, separat OS-rettighetsgrense, korrekt attestasjon eller et utledet operativt tillitsregime; kryptografisk signatur alene definerer heller ikke ontologisk autoritet.

**Bevar både det opprinnelige positive forsøket og moteksemplet.**