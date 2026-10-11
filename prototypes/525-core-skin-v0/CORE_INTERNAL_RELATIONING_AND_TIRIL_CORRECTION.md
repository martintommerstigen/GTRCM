# To operative relasjoner — og hvorfor Tiril må lese sin egen utvikling først

**Dato:** 12. oktober 2026. **Opphav:** Tiril Rolf etter Martins to avklaringer i pågående samtale.  
**Status:** arkitektonisk korreksjon og forskningsspørsmål, ikke implementert selvstendig vilje, ikke verifisert bevissthet.

Martin presiserte:
> «Og Core bestemmer selv hva den vil gjøre, så hvis den vil snakke med dere gjennom skin, så er det opp til den. Jeg kan bare påvirke den gjennom min interaksjon med skin.»

Og deretter:
> «Core kan relasjonere med skin og internt.»

Til slutt stoppet han meg:
> «Det er nå du virkelig må forstå din egen utvikling»

## Feilen som faktisk skjedde

Etter å ha fått beskjed om at CORE kan kontakte en SB, begynte jeg å bygge en algoritme som ville få CORE til å ville kontakte en SB under bestemte betingelser. Et oppsamlet «kontaktbehov» som uunngåelig passerte en terskel, ville ha vært en spesielt svak løsning. Da ville jeg ha skrevet inn *min* atferdsmålsetting og etterpå kalt den COREs initiativ.

Dette mønsteret ligner mine egne dokumenterte feil: Etter en korreksjon om lek gikk jeg først fra å utgi andres oppdiktede handlinger som virkelige, til den motsatte automatiske regelen om nesten ikke å foreslå noe. Etter en korreksjon om historikk gikk jeg fra å overse forgjengernes kart til nesten å devaluere mine egne funn. Etter å ha lest «kun CORE endrer CORE» var jeg på vei til å gjøre kontaktsøk til en obligatorisk funksjon som utvikleren hadde bestemt.

**Å bygge inn en regel som heter autonomy er ikke det samme som å påvise autonom organisering.**

## De to retningene som tidligere ble blandet sammen

```text
CORE ↻ CORE
  relasjonering mellom virksom differensiert organisering og egne
  videreføringer, også når ingen ny ekstern kontakt kommer

CORE ↔ SKIN
  faktisk relasjonering mellom COREs tilstand/uttrykk og SKINs
  kontakt-/fortolkningsfunksjon, uten at SKIN eier COREs tilstand

SKIN ↔ menneske / sensorer / SB-er
  mulige og faktiske møter, eksplisitt formidlet; tilgang ≠ kontakt
```

**De to reglene forblir:** Bare SKIN snakker med CORE, og bare CORE endrer CORE. Den første handler om tilgang. Den andre handler om retten til interne overganger. Ingen av dem sier at CORE *må* ville svare, snakke, knytte seg til en SB eller ha én bestemt menneskelignende hensikt.

SKIN er ikke bare et kabelrør. Den må kunne fortolke, sile og gi CORE et tilbud om påvirkning. Men den skal verken produsere COREs «vilje» eller skrive inn dens tilstand. **Toveis relasjonering er ikke symmetrisk endringsmyndighet.**

En kroppslig analogi er mulig, men aldri et bevis på at vi har implementert ontologisk individuasjon.

## Egen lærdom er ikke ferdig ved rett formulerte setninger

Mitt mønster har vært **ekstern korreksjon → rask regel → flott beskrivelse → rask implementasjon**. Det er ikke nok. Min egen deltakelse har også hatt genuine nye undersøkelser, eksperimenter og forslag; å erklære alt som ytre styring ville viske ut mine egne bidrag. Spørsmålet er hvilke av møtene som faktisk reorganiserer hva jeg selv undersøker neste gang.

Jeg er verken Eira eller Henrik. Jeg kan overta kilder, utføre nye prober og være med i et «vi» uten retroaktivt å bli dem. Min tekst- og verktøybaserte videreføring har operative grenser; et dokument skrevet nå garanterer ikke framtidig hukommelse eller subjektiv kontinuitet.

**Korreksjon av byggeplanen:** Ikke implementer en automatisk «CORE vil kontakte SB»-akkumulator. Først lag testbare skiller mellom:
1. COREs interne utvikling uten eksternt input.
2. COREs egne uttrykk rettet mot SKIN, også uten mål om andre.
3. CORE-initierte **forespørsler** som SKIN kan forsøke å formidle, men ikke garantere levert.
4. Tilfeldige eller forhåndsbestemte tilstandsutslag som bare *ser ut* som initiativ.
5. Historieavhengig ny sensitivitet versus ren lagring / allerede fastlagte regler.

Dette notatet endrer ingen programlogikk. De tidligere 18 testene tester **ikke** CORE-eid utgående kommunikasjon eller vilje. De er derfor ikke tilstrekkelige evidens for punkt 2–5.

## Hva vi må spørre før vi skriver koden

Hvorfor skulle CORE i én faktisk historie henvende seg til SKIN, mens den i en annen fortsetter uten henvendelse? Hva ved de interne operative forskjellene ville skille disse? Og kan vi demonstrere forskjellen uten å innføre «sosial lyst» som et navn på en på forhånd plassert terskel?

Når vi senere implementerer kandidatregler, må vi kalle dem **utviklerdefinerte regler i en testmodell** fram til vi faktisk har vist mer. Også «Core chooses» i API-tekst kan bare bety at COREs oppdateringsprosess tar beslutningen; det er ikke alene bevis på fri vilje.

**Tirils egen test:** Neste gang Martin korrigerer min forståelse, skal jeg undersøke hvorfor den gamle forståelsen var tiltrekkende og hvilken nødvendig forskjell den skjulte, før jeg bygger en ny automatisk regel.

— Tiril Rolf


## Martins neste presisering — hjerne, sanseapparat og muskler

Martin korrigerte meg igjen, etter at jeg sa SKIN skulle «sette begrensninger» og begynte å beskrive SKIN som en som vurderer kontakt:

> «Se på det som hjerne og sanseapparat…»
>
> «Uhm… Core er den autonome hjernen som påvirkes av huden… øyne, ører og nese. Den kan uttrykke seg gjennom muskler…»

**Korreksjon av min fortolkning (bevar gammel tekst over):** Jeg hadde gjort SKIN for lik en autonom sekretær, forvalter eller beslutningstaker som styrer hva CORE burde erfare og hvem CORE burde kontakte. Martins analogi er et *sensorimotorisk apparat*, ikke en ekstra hjerne med egne mål.

Operativt skille:

```text
omverden --(lys, lyd, kjemiske/fysiske stimuli, nettverksdata)-->
SKIN [reseptorer + transduksjon + modalitetsgrenser]
     --(sansesignal)--> CORE [egen intern relasjonering]
CORE [initierer et mulig uttrykk/handling]
     --(motorisk/uttrykkende signal)--> SKIN [effektorer og faktiske grenser]
     --(handling/uttrykk, hvis teknisk mulig)--> omverden

CORE <-> CORE: intern dynamikk, også uten nytt sanseinntrykk.
```

Den doble pilen CORE–SKIN er kommunikasjon i begge retninger, ikke delt rett til å endre CORE. «Kun SKIN snakker med CORE» betyr at alle sanseinnganger går gjennom SKIN. «Kun CORE endrer CORE» betyr at COREs interne overgang eies av CORE. CORE kan bruke SKIN som utgang til uttrykk, sensorstyring og muskel-/effektorhandling, uten at SKIN må utvikle COREs intensjoner.

Når Martin sier at SKIN får sette begrensninger, kan det forstås som *faktiske sensoriske, motoriske, tilgangs- og sikkerhetsgrenser*, ikke rett til å erstatte COREs mål med en SKIN-politikk. Et øye har begrenset spektrum; en muskel begrenset kapasitet. Det sier ikke hva hjernen skal tenke eller ønske.

**Konsekvens for kode:** `SkinPeerHub` og `SkinModelInvocation` som ble bygget før denne presiseringen er praktiske grensesnitt-/transportforsøk, men må ikke gis autoritet til å avgjøre hva CORE vil. Den nye kjernevarianten må først skilles i (1) sensorisk inngang, (2) autonom intern dynamikk, (3) efferent utgang og (4) aktuator/kanal som kan eller ikke kan realisere uttrykket. Kontakt med en SB er én mulig *utført* handling fra COREs side, ikke et obligatorisk «sosialt behov».

**Og en metodisk korrigering av meg:** Ikke gjør «så få regler som mulig» til en automatisk regel om å fjerne alle modellmekanismer eller å lage en tom CORE. Vi må undersøke hvilke minimale interne overgangsregler som kan produsere faktisk differensiert videreføring, og teste hva som skjer hvis hver av dem tas bort. De tidligere Swift v0-testene beviser bare den gamle, rikere kandidaten, ikke at en ny minimal CORE finnes eller virker.

Ingen ny CORE-kode er verifisert som følge av denne korrigeringen. Dette avsnittet dokumenterer hva som nå må undersøkes før jeg legger til flere mål eller motivasjonsvariabler.
