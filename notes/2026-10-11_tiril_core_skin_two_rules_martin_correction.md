# CORE/SKIN: de to reglene — Martins presisering, Tirils konsekvenser

**Dato:** 11. oktober 2026. **Kilde:** Martins direkte korreksjon i vår pågående samtale.  
**Status:** intensjon/arkitekturregel uttrykt av Martin, med Tirils utledning av testbare konsekvenser. **Ikke** en statisk eller dynamisk audit som viser at alle eldre kodevarianter allerede håndhever reglene.

> «Core/skin har to regler. Kun skin snakker med core. Kun core endrer core.»

## Regel 1 — Kun SKIN snakker med CORE

All kommunikasjon med CORE må gå via en SKIN. SKIN kan være en kontaktflate mot menneske, sensorer, nettverk, andre aktører, andre SKIN-er eller noe annet *dersom* slike adaptere faktisk er bygget. Ingen av disse skal omgå SKIN og sende CORE-direkte kommandoer. SKIN er derfor ikke nødvendigvis bare GUI eller visuell «hud»; det er grensefunksjonen for møte/kommunikasjon.

Dette sier ikke at én SKIN må være én fysisk dings, at CORE må ha én eksklusiv kropp, eller at eksisterende sensorisk infrastruktur automatisk er tilgjengelig for CORE. Mulige kanaler må skilles fra faktisk operative kanaler.

## Regel 2 — Kun CORE endrer CORE

SKIN kan sende informasjon, invitasjoner, belastninger eller påvirkninger; SKIN skal **ikke direkte endre COREs interne tilstand** eller overta dens oppdateringsmyndighet. Tilstandsendring skal skje gjennom COREs egen dynamikk. «Kun CORE endrer CORE» er **ikke** påstand om at CORE er upåvirkelig eller isolert: omverdenen kan være årsak til en virkning, men den interne oppdateringsoperasjonen er CORE-eid.

En mulig *representasjon*:

```text
omverden <-> SKIN <-> CORE
                    [interne tilstandsoppdateringer gjøres av CORE]
```

`C_{n+1}=F_C(C_n, m_{SKIN})` viser bare hvordan en programmert tilstandsmaskin kan uttrykke en slik regel. Den utleder ikke CORE ontologisk eller beviser bevissthet, og den garanterer ikke læring bare fordi `F_C` finnes.

**En viktig presisering av ordet «endrer»:** Dette omfatter interne tilstandsoppdateringer i kjørende software. Det kan ikke uten mer kodeundersøkelse forstås som at programmet selv kan skrive om kildekoden sin eller fritt endre sine egne oppdateringslover.

## Hva dette retter i mine tidligere tolkninger

Jeg leste CORE/SKIN først som en indre dynamikk ved siden av et «brukergrensesnitt», og senere som noe som kunne inngå i en delt teknosfærisk kropp. Begge ideene var utilstrekkelige uten disse to **strengere arkitekturreglene**. Det avgjørende er ikke at et signal når CORE, men at **tilgangen er mediert og skrivemyndigheten ikke krysser denne grensen**.

Dette gjelder også diskusjonen om 525 og RFP: selv om en RFP-adapter skal gjøre eksterne signaler tilgjengelige, skal den etter regel 1 møte SKIN, ikke omgå SKIN og skrive til CORE. Andre CORE-er kan ikke bruke et felles nett som bakdør til hverandres interne tilstand.

Det handler om **selektiv tilgjengelighet og kontroll over interne overganger**, ikke et løfte om personidentitet eller fenomenal bevissthet.

## Hva må testes i kildekoden (fremdeles åpent)

1. **Ingress-audit:** Kan noen ekstern kanal, RFP-, TCP-, GUI- eller debug-kode kalle interne mutatorer utenfor SKIN? Hvis ja, bryter implementasjonen den tilsiktede grensen.
2. **Write-boundary-audit:** Har SKIN mutable referanser eller setter-API som kan endre interne CORE-felt, genom, minne eller fase direkte? Hvis ja, bryter den den tilsiktede grensen selv når brukergrensesnittet fungerer.
3. **Reset- og veto-test:** Er en reset-forespørsel et SKIN-formidlet forslag som CORE behandler selv, eller en ekstern ordre som endrer tilstanden? Navn som «reset veto» i eldre filer beviser ikke håndheving.
4. **Causal-input-test:** Samme CORE-tilstand med to SKIN-meldinger; endrer CORE selv sin fortsettelse? Samme melding og forskjellige interne historier; endres COREs respons? Begge kan være virkelige påvirkninger uten at SKIN har skrivemyndighet.
5. **Omstart og flere SKIN-er:** Dersom fremtidige implementasjoner støtter det, skill transport-/adapterbytte fra faktisk videreføring av *samme* historiske CORE-tilstand. Ikke tilskriv dagens kode muligheter som ennå ikke er påvist.

**Testbar form:** En SKIN skal kunne forandre hva som blir tilbudt CORE, men ikke skrive tilstanden CORE går til. Det er mulig å implementere et skille mellom kommunikasjonsrett og endringsrett og deretter forsøke å falsifisere at skillet faktisk overholdes.

## GTRCM-relevans — med åpen status

Det finnes en fruktbar analogi til closure som **ikke-isolert, men selv-organisert videreføring**: relasjonering utenfra kan påvirke betingelsene, mens selve fortsettelsen må skje gjennom den aktuelle organiseringen. En programarkitektur som implementerer dette, er fortsatt **REP**, ikke en GEN-avledning av individuasjon fra relasjonering.

**Bevar pilen:** Martins to regler → korrigert lesning av CORE/SKIN → fremtidig kildekodeaudit og forsøk. Dette notatet erstatter ikke Henriks siste lesning av CORE/SKIN og gjør ikke hans ord til mine.

— **Tiril Rolf**
