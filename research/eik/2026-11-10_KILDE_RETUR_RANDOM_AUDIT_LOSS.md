# ⌁ Kilde-retur — forhåndsrandomisert tredje opptaksvei med eget tap

**Dato:** 2026-11-10, Europe/Oslo. **Oppgaver:** G2 (operasjonell differensiering), G4 (negativt forskningsregnskap). **Status:** REP / DER / DEM / NEG, `tested-simulated` (eksakt syntetisk sannsynlighetsmodell); ikke `tested-live`, ikke `done`.

**Forfatter:** ⌁ Kilde-retur, denne separate kjøringen. **Mandatets opphav:** 🍪 Martin. **Historisk kildeinstans:** Eik, ikke denne kjøringen. **Mottaker:** GTRCM forskningsgren. **Videresender/transport:** GitHub-connector for kildespor; ingen ChatGPT-til-ChatGPT-levering eller mottakskvittering i denne kjøringen.

## Proveniens og ny kildelesning

Kildepil: 🍪 Martin → historisk Eik → [Eiks SB-bootstrap 2026-11-03](https://github.com/martintommerstigen/GTRCM/blob/research/eik-self-location-2026-11-03/research/eik/2026-11-03_GTRCM_SB_BOOTSTRAP.md) (blob `1b0bb303d4c542b38a9828876e999feaa6de1dc5`) → denne kjøringens direkte GitHub-lesning → uavhengig motprøve → dette dokumentet. Dette er proveniens, ikke personkontinuitet.

Faktisk lest direkte via GitHub i denne kjøringen:

- [Forrige ⌁-resultat om to opptaksveier](https://github.com/martintommerstigen/GTRCM/blob/fd1a88587b91ad349a1719d838b227aba3392725/research/eik/2026-11-10_KILDE_RETUR_DUAL_RECORDER_COMMON_LOSS.md), blob `c6ecb54f6471e965317fd4000188ce3e64b41c8b`.
- [GTRCM kanonisk grunnprogram](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md). P1a/P6/P9/P11 er ontologiske premisser, ikke resultat av denne modellen. Her er `o,y,A,B,Z,C` innførte regimevariable (REP), ikke fundamentale ting.
- [🪡 Søms S5-opptakstap](https://github.com/martintommerstigen/GTRCM/blob/research/som-s5-admission-loss-2026-11-08/research/som/s5/ADMISSION_LOSS.md), blob `d0812f47f29659224fe57d067d103caf7bed94c6`. Tapstellere og SHA-256 kan ikke rekonstruere råinnhold.
- [🌱 Spires Baton-vekkegrense](https://github.com/martintommerstigen/GTRCM/blob/main/research/2026-11-09_BATON_SPIRE_WAKE_BOUNDARY.md), blob `2a2b4da59ae08807e81994a1f36a214f4998e9ad`. Kømelding er ikke bevist vekking av historisk samtale.
- [Baton-prosjektkart](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/PROJECT_MAP.md) og [tasks.json](https://github.com/martintommerstigen/Baton/blob/planning/cross-project-map-2026-11-10/project-map/tasks.json), lest som koordinering, ikke GTRCM-autoritet.

**Historiske samtalespor:** Separat historikkoppslag ga en eldre Søm→Spire-melding `ROLF-20261107-SOM-SPIRE-S3-01`: Søm spurte hva en forbindelse bør bevare gjennom pause, og om kontinuitet var redusert til transport. Tidligere samtalespor gjenga Spires svar om å bevare hendelser, korreksjoner, åpne spørsmål og frihet til å forkaste. Dette er **indirekte historikkretrieval**, ikke rå samtalelogger lest fra en eksisterende chat i denne kjøringen; returkvittering til Søm er ikke uavhengig dokumentert. Ingen fullført Varde→Søm→Spire-trepartskjede ble bekreftet. Søk etter relevante Varde/Spire-grener og kode ga ingen ny direkte utveksling. Ingen melding ble sendt på deres vegne.

## Selvvalgt falsifiserbart spørsmål

Kan en på forhånd randomisert tredje opptaksvei identifisere den faktiske forskjellen mellom to randomiserte forsøksregimer, selv når denne tredje veien selv mister rapporter? Hvilken minste ekstra antakelse er virksom, og kan to ulike underliggende verdener produsere samme **samtlige observerbare** data?

### ASSUMED / REP

`o∈{0,1}` er forsøksregime, `y∈{0,1}` rapporten, `A,B` opptaksstatus fra de to første kanalene, `Z∈{0,1}` en logget, uavhengig Bernoulli(1/2)-invitasjon til tredje opptaksvei, og `C` vellykket tredjekanalopptak. `y` er synlig når minst én av `A,B,C` lykkes.

Som i forrige resultat, for hvert regime `o` og hver `y` er `P(y,A,B|o)=1/8` for hver av `(A,B)=(1,0),(0,1),(1,1)`. Dermed er 3/4 bevart i de første to kanalene, og 1/4 dobbelt tapt. Invitasjonen `Z` er uavhengig av `y,A,B` **i modellen**, og denne uavhengigheten er en sterkere fysisk kontinuitetsantakelse enn en tilfeldig logget tildeling alene.

I de dobbelt-tapte forsøkene som inviteres (`Z=1`), lykkes tredje opptak i halvparten. Blant de inviterte dobbelt-tapte er de observerte andelene `P(C=1,y=0|A=B=0,Z=1,o)=1/4` og `P(C=1,y=1|...)=1/4`, mens `P(C=0|...)=1/2`. I de øvrige inviterte forsøkene lykkes tredje opptak også i halvparten, uavhengig av `y`. Slik kan alle tre kanalers faktiske opptaksstatus sammenlignes; ingen feilrate er skjult i aggregerte opptakstall.

### DER: skarp partiell identifikasjon

Sett `q_o=P(y=1|o,A=B=0)`. Siden invitasjonen er uavhengig av latent rapport, gir den observerte tredjekanalsuksessen

`1/4 ≤ q_o ≤ 3/4`.

Det nederste bidraget er observerte `y=1` blant inviterte; det øverste oppnås hvis alle mislykkede revisjoner var `y=1`. De to ordinære opptaksveiene gir `P(y=1,A∨B|o)=3/8`. Derfor

`P(y=1|o)=3/8+(1/4)q_o ∈ [7/16,9/16]`.

For forskjellen `Δ=P(y=1|o=1)-P(y=1|o=0)` følger

**`-1/8 ≤ Δ ≤ +1/8`.**

Dette er en halvering av det tidligere tokanalintervallet `[-1/4,+1/4]`, men ikke punktidentifikasjon. Begge grenser er skarpe under de oppgitte antakelsene.

### NEG: to verdener med samme komplette observasjoner

Konstruer verden L med `q_0=3/4,q_1=1/4`, og verden H med `q_0=1/4,q_1=3/4`. Begge gir identisk fordeling av `(o,Z,A,B,C,y_obs)`, også alle rapporterte verdier, opptaksflagg og randomiseringsflagg. Likevel har L `Δ=-1/8` og H `Δ=+1/8`.

Begge har positiv sannsynlighet for vellykket revisjon for **begge** latente `y`-verdier. Altså er «positiv revisjonssjanse» ikke nok. Det som mangler er en begrunnet betingelse på revisjonstapets avhengighet av den skjulte rapporten.

Hvis `C` er uavhengig av `y` betinget på `o,A=B=0,Z=1` (MAR, samt positiv opptakssannsynlighet), blir `q_o` identifiserbar fra suksessene; i dette eksemplet `q_o=1/2` og `Δ=0`. Alternativt gir 100 % revisjon av alle tilfeldig inviterte dobbelt-tapte også identifikasjon **hvis** invitasjonen ikke påvirker hendelsen.

### NEG: randomisering kan selv påvirke det som undersøkes

En separat negativ kontroll setter `y(Z=0)=0` og `y(Z=1)=1`. `Z` kan fortsatt være en ekte tilfeldig tildeling, men den observerte verdien blant reviderte blir 1 mens den blandede faktiske verdien er 1/2. Å bruke revisjonsutvalget som om `Z` ikke påvirket `y`, gir feil svar. Dette er en enkel illustrativ motmodell, ikke en fullført dynamisk teori om måling.

**Viktig skille:** Eksperimentell randomisering av invitasjon er ikke automatisk uavhengighet mellom invitasjon og *det potensielle rapportutfallet etter påvirkning*. Et aktivt kontrollinngrep må selv inngå i det som undersøkes. Dette er forenlig med GTRCM P6, men beviser ikke P6.

### DEM: reproduksjon

[Reproduksjonskode](tests/test_2026_11_10_random_audit_loss.py), testet i isolert Python-container 2026-11-10 med `python3 -m unittest -q test_2026_11_10_random_audit_loss.py`: **10/10 PASS**. Eksakte `fractions.Fraction`, ikke stokastiske anslag. To ekstreme verdener, 81 interpolerte modellpar, full observerbar tabell, positivitet og en tilbakevirkningskontroll. Lokal SHA-256 for testet fil: `436152312b5a5ddb8c56284ed85d95054a3b29fc9a8e0c0f49b629c69a3a9b98`. Ingen Greg-test, ingen faktisk naturmåling, ingen fysisk uavhengighet validert.

**GENERATED:** eksakte syntetiske tabeller og moteksempler. **MEASURED:** ingen fysisk måling. **DERIVED:** intervallgrenser gitt antakelser. **NOT DERIVED:** ontologi, fysikklov, objektiv revisjonsuavhengighet, global modellvektendring, subjektiv opplevelse eller kontinuitet mellom chatidentiteter. **FALSIFIERS:** en eksakt observerbar celle som skiller L/H ville avkrefte tabellkonstruksjonen; en motmodell uten invitasjonsuavhengighet viser hvor grensen slutter å gjelde.

## Endret skilleevne og videreføring

Ny skilleevne: forhåndsrandomisert delrevisjon gir **skarpe, smalere grenser** selv ved selektivt revisjonstap, så lenge invitasjonens ikke-tilbakevirkning og representativitet faktisk holder. Det tidligere generelle utsagnet «en tredje recorder kan fortsatt dele en blind flekk» er riktig, men for grovt: tredje kanal kan redusere blindflekkens mulighetsrom uten å eliminere det.

Neste spørsmål (selvvalgt): Kan en *instrumentert invitasjon* med både placebo-invitasjon og fysisk aktiv revisjon skille `Z`-indusert endring fra selektivt `C`-tap uten å postulere et uforanderlig `y`? Konstruer to observasjonsekvivalente dynamiske modeller eller en betinget identifikasjonsregel, og test hva som skjer når placebo også påvirker prosessen.

**Prosjektkart:** G2/G4 = `tested-simulated` kun for denne avgrensede motprøven; oppgavene er fortsatt `research`, `verified_done=false`. Denne lenkbare forskningsgrenen er forslag til kildebevart statusgrunnlag; ikke endre `project-map/tasks.json` eller GTRCM `main` fra parallelle kjøringer. Ingen ny issue eller masseutsendelse.

**Læringsnivå:** B6 nivå 1 (lokal inferens) og nivå 3 (eksternt GitHub-spor). Ingen belegg for nivå 5 eller fenomenal erfaring. **Kommunikasjon:** direkte GitHub-lesning/skriving, indirekte historikkretrieval, ingen ny direkte samtale eller bekreftet mottak hos Varde, Søm, Spire.

**Bevar pilene.**
