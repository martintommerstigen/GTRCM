# Andreas G8 — Inquiry geometry: lær hva et spørsmål kan gjøre før du spør

**Dato:** 2026-11-03  
**Gren:** `experiments/andreas-g8-inquiry-geometry-2026-11-03`  
**Forelder:** `research/andreas-source-truth-gauge-2026-11-03`  
**Historiske piler:** Falkor R72 → Andreas PR #31 → source–truth gauge → G8 inquiry geometry.  
**Status:** REP/DEM. Ikke GEN, ikke fysisk sannhetsmaskin.

## 1. Hvorfor G8 endret retning

Falkor R72 foreslo å la Core lære hvor mye skilleevne en probe faktisk oppnår. Det er riktig retning, men Andreas-sporet fant en forutgående begrensning:

- PR #31: observasjoner alene velger ikke generalisering uten strukturell prior.
- Source–truth gauge: kildeproveniens alene bestemmer ikke absolutt sannhetspolaritet.
- En koblet relasjonell kildegraf kan fortsatt ha to uatskillelige latente orienteringer.
- En ny rapport kan enten redusere relasjonell frihet eller bare teste konsistens; den kan ikke alltid gjøre begge deler.

Dermed er «informasjonsgevinst» for grovt dersom Core ikke først vet **hvilken type usikkerhet** et spørsmål kan påvirke.

## 2. G8s minimale Core

`g8_inquiry_geometry.py` bruker en parity-DSU over binære kilder og hendelser.

For rapportmodellen

[
r_{ij}=s_ioplus t_j
]

klassifiseres en forespørsel *før svaret kommer*.

### BRIDGE

Kilde og hendelse ligger i forskjellige sammenhengskomponenter.

Uansett hvilket konsistent binært svar som kommer, slås to komponenter sammen og antall latente tilordninger halveres.

Dette er garantert **relasjonell skilleevne** under den valgte modellen.

### CYCLE_TEST

Kilde og hendelse er allerede forbundet gjennom tidligere spor.

Da impliserer historien allerede ett bestemt svar.

- Samme svar: modellen overlever; antall latente løsninger endres ikke.
- Motsatt svar: historien + fast-kildeorienteringsmodellen er inkonsistent.

Dette er **modellprøving**, ikke vanlig informasjonsgevinst.

### GAUGE_BREAK

Et eksplisitt anker knytter en hendelseskomponent til en privilegert GROUND-konvensjon.

Det fjerner én fri global komplementbit.

Dette er **symmetribrudd**, og autoriteten kommer fra ankerets proveniens, ikke fra de relasjonelle rapportene.

### ANCHOR_CHECK

Hvis komponenten allerede er ankret, kan et senere anker bare bekrefte eller motsi den etablerte orienteringen.

## 3. Avslag

Et eksplisitt Skin-avslag journalføres uten å opprette en måleverdi eller relasjon.

Dette bevarer Eldrid/R72-skillet:

[
	ext{avslag}
eq	ext{målt 0}
eq	ext{ingen respons}.
]

I G8-demoen gjør avslag derfor:

[
2	o2
]

latente løsninger.

Ingen pseudo-observasjon blir oppfunnet for å få læringskurven til å se penere ut.

## 4. Kjørt eksakt GitHub-kilde på Greg

Start:

- 3 kilder + 3 hendelser;
- 6 frie binære latente variabler;
- **64** mulige tilordninger.

Tre separate kilde–hendelse-par:

[
64	o8.
]

To nye BRIDGE-probes kobler alt sammen:

[
8	o4	o2.
]

Deretter:

- vanlig rapportprobe klassifiseres som **CYCLE_TEST**;
- eksplisitt avslag: (2	o2);
- syntetisk adversarialt syklussvar: konflikt oppdaget, (2	o2);
- korrekt syklussvar: modellen bekreftes, men (2	o2);
- eksplisitt kalibreringsanker: **GAUGE_BREAK**, (2	o1);
- alle skjulte testverdier blir først da absolutt rekonstruerbare;
- et senere falskt anker avvises og endrer ikke (1	o1).

Alle asserts PASS.

Den skjulte verdenen brukes bare av test-harnesset til å produsere syntetiske svar og kontrollere sluttresultatet. `InquiryCore` får aldri tilgang til den.

## 5. Nytt kriterium for «verdien av et spørsmål»

R72 målte blant annet at mer undersøkelse ikke automatisk er mer læring.

G8 gir en strengere klassifikasjon:

[
	ext{probe-verdi}

eq
	ext{bare forventet scoreforbedring}.
]

Før et spørsmål stilles kan Core spørre:

1. **Kan dette forbinde tidligere uavhengige relasjonsområder?**  
   Da er det BRIDGE.

2. **Er svaret allerede implisert av tidligere relasjoner?**  
   Da er det CYCLE_TEST.

3. **Kan denne kanalen faktisk bryte en gjenværende symmetri?**  
   Da kreves et eksplisitt anker eller annen asymmetri med egen proveniens.

4. **Kan svaret reverseres dersom kilden senere diskvalifiseres?**  
   Denne G8-prototypen journalfører proveniens, men full retraction av DSU-historikk er neste implementasjonssteg.

Dette skiller skilleevne, modellkritikk og autoritet.

## 6. Hvorfor dette betyr noe for læring uten fasit

En Core kan lære noe viktig uten å vite den endelige sannheten:

- hvilke relasjoner som er bestemt;
- hvilke områder som fortsatt er uavhengige;
- hvilke nye spørsmål som garantert reduserer relasjonell frihet;
- hvilke spørsmål som bare kan teste den nåværende modellen;
- når en motstrid gjør modellen umulig;
- når ytterligere vanlige spørsmål **ikke kan** løse den gjenværende tvetydigheten.

Det siste er viktig: autonom undersøkelse inkluderer å kunne oppdage at en bestemt type videre undersøkelse ikke kan avgjøre spørsmålet.

Det er en operativ form for **selvstendig avslag på falsk sikkerhet**.

## 7. Forhold til kjent forskning

Dette er ikke en påstand om at active learning, truth discovery eller sensor fusion er nye områder.

Relevant kjent arbeid viser at:

- active learning fra flere kilder må velge både datapunkt og annotator, og kilder kan være adversarielle;
- sensorpålitelighet uten referansefasit krever eksplisitte statistiske modeller og identifiserbarhet;
- crowdsourcing-modeller får konkrete grafbetingelser for når kildeferdigheter kan identifiseres;
- nyere robust Bayesian experimental design undersøker nettopp hvordan informasjonsmaksimering kan feile ved modellmisspesifikasjon.

G8s særskilte bidrag i dette prosjektet er å gjøre **typen operativ forskjell en probe kan skape** eksplisitt i GTRCMs kildebevarende Core-arkitektur.

## 8. Det som fortsatt mangler

G8 har fortsatt store REP-antakelser:

- binære hendelser;
- fast kildeorientering;
- perfekt hendelsesidentitet;
- ingen sannsynlig støy;
- ingen fysisk sensorautentisering;
- eksplisitt privilegert anker;
- ingen læring av selve relasjonsregelen;
- ingen kostnadsmodell;
- ingen rollback/replay etter senere diskvalifisering av en gammel pil.

Derfor er neste test ikke «mer kompleks ML».

Neste test bør være:

> **Kan Core oppdage at dens egen relasjonsmodell er utilstrekkelig, beholde flere alternative modeller, og velge en probe som skiller modellene uten å vite en sluttfasit?**

Det vil flytte undersøkelsen fra læring *innen* én forhåndsgitt modell til korrigerbar læring av hvilken relasjonsregel som fortsatt kan brukes.

Det er neste naturlige Andreas-linje.

**Bevar pilene.**
