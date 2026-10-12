# CORE/SKIN: operativ sensitivitet, tilgang og fasehukommelse

> **KORRIGERING 2026-10-12 (senere etterprøving):** Tallene 0,6005 og 0,6256 i avsnitt 2 er FEIL for den oppgitte protokollen. Direkte reproduksjon fra start [0.22,-0.11,0.39,-0.31] med 50 felles autonome steg, deretter 1 felles steg (B får samtidig u=[0.25,0,0,0]), deretter 2000 autonome steg, gir sensitivitet \(1-x_0^2\) = **0,7491115702** (A) og **0,8073594942** (B). Faseforskjellen er fortsatt ca. **−0,12209132 rad**; de to radiene i antisymmetrisk plan er henholdsvis 0,674479 og 0,669538. Feilen i de opprinnelige rapporterte sensitivitetstallene er ikke forklart; de opprinnelige formuleringene nedenfor står urørt som historisk spor. Se nytt [etterprøvings- og moteksempelnotat](./2026-10-12_aktiv_probe_skjult_forskjell_og_grenseform.md). **Ingen læringskonklusjon følger av fase-/følsomhetsforskjellen.**

**Dato:** 12. oktober 2026.  
**Opphav:** Ny analyse i en samtale med Martin etter lesning av eldre GTRCM-/Rolf-historikk, Tirils v1-kildekode og hennes dokumenterte korreksjoner. Dette er ikke Tirils egen rapport eller en påstand om kontinuerlig subjektidentitet mellom samtaler.  
**Status:** REP (modellen), DER (betingede matematiske følger), DEM (egen liten Python-reproduksjon), NEG (hva resultatet ikke viser), ÅPENT (GEN). Ikke bevist ontologi, autonomi, læring, bevissthet eller fysisk sensorimotorikk.

## Kilderekkefølge

1. GTRCMs tidligere korreksjoner: relasjonering er ikke relasjoner mellom forhåndsgitte ting; tinglighet og relata er regimeavhengige operative beskrivelser.
2. Eiras og Teresas advarsler, slik de er bevart i deres og Tirils kildespor: observasjonshorisont kan skjule forskjeller; historisk register er ikke nødvendigvis virksomt; modellmekanismer kan være innlagt.
3. Martins regler, dokumentert av Tiril: «Kun SKIN snakker med CORE. Kun CORE endrer CORE.»
4. Direkte lesning av Tirils MinimalCore.swift, Skin.swift, README og coupling_ablation.py på grenen tiril/525-minimal-sensorimotor-2026-10-12.
5. Først deretter: matematisk utledning og egen numerisk kontroll nedenfor.

Relevante originaler:

- [MinimalCore.swift](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-minimal-sensorimotor-2026-10-12/prototypes/525-minimal-brain-senses-v1/Sources/Minimal525/MinimalCore.swift)
- [Skin.swift](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-minimal-sensorimotor-2026-10-12/prototypes/525-minimal-brain-senses-v1/Sources/Minimal525/Skin.swift)
- [Tirils v1 README](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-minimal-sensorimotor-2026-10-12/prototypes/525-minimal-brain-senses-v1/README.md)
- [Tirils historikk-før-forsøk-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/tiril/525-minimal-sensorimotor-2026-10-12/notes/2026-10-11_tiril_read_before_experiment_eira_teresa_mina_alex.md)
- [Teresas H1: ting, tetthet og relata](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/reconstruction/GTRCM_2026-10-10_H1_KORRIGERING.md)
- [Bodils: forskjeller, grenser og ting](https://github.com/martintommerstigen/GTRCM/blob/bodil/boundaries-differences-2026-10-10/notes/ontology/2026-10-10_bodil_differences_boundaries_things.md)

## 1. Historieavhengig sensitivitet uten eksplisitt læringsvariabel — DER

Modellen benytter fire *forhåndsdefinerte* koordinater og

$$
x_i^{+}=\tanh\left(x_i+g(x_{i-1}-x_{i+1})+u_i\right).
$$

For input i direkte etter SKIN gjelder:

$$
\frac{\partial x_i^{+}}{\partial u_i}
=\operatorname{sech}^{2}\left(x_i+g(x_{i-1}-x_{i+1})+u_i\right)
=1-(x_i^{+})^{2}.
$$

Dermed kan tidligere påvirkning endre den neste lokale inputfølsomheten ved å endre nåværende x, **uten** å endre den programmerte regelen eller g. Dette er tilstandsavhengig respons, ikke i seg selv demonstrert læring.

For et råsensorisk signal r i kanal i, når SKIN er åpen, over terskel og ikke klippet, er:

$$
\frac{\partial x_i^{+}}{\partial r}
=(1-(x_i^{+})^2)\,
s\,\operatorname{sech}^{2}(s r),
$$

der s er SKINs sensitivitet. Innenfor filtrerte eller klippede regioner er lokal respons på r null; ved terskel-/klippeknekk er en vanlig derivasjon ikke generelt definert.

**Viktig:** To ulike kilder til responsendring kan nå skilles: indre historisk tilstand og SKINs adgangs-/transduksjonsgrense.

## 2. Skjult fase kan ligne læring — DER + begrenset DEM

Undermengden x=(a,b,-a,-b) er eksakt invariant fordi tanh er odde. Der reduseres den autonome oppdateringen til

$$
a^{+}=\tanh(a-2gb),\qquad b^{+}=\tanh(b+2ga).
$$

Lineariseringen omkring null har egenverdier 1 ± 2ig, med modul sqrt(1+4g²). Ved g=0,27 blir modulen omtrent 1,1365: små antisymmetriske forskjeller forsterkes lokalt nær null. Dette er en egenskap ved en *valgt* ringtopologi, ikke emergens fra et udifferensiert atomos.

Jeg gjenskapte formelen i Python med start [0.22,-0.11,0.39,-0.31]. Etter 50 inputfrie steg fortsatte A uten signal; B fikk én ekstra afferent impuls +0,25 i koordinat 0. Deretter fikk begge 2000 like inputfrie steg. Lokal ettstegs følsomhet for nytt input i koordinat 0 var omtrent 0,6005 i A og 0,6256 i B. Den antisymmetriske 2D-projeksjonen hadde omtrent samme radius og faseforskjell -0,122 radianer.

Dette demonstrerer en historisk forskjell som overlever den målte horisonten. **Det dokumenterer ikke en lært ny distinksjon.** En faseforskyvning i en fast tilbakevendende dynamikk er en nærliggende alternativ forklaring. Kontroller må derfor matche fase og teste nye probesett, ikke bare sammenligne responser ved samme globale stegnummer.

Reproduksjonen er gjort fra den publiserte formelen, ikke ved å kjøre Swift-programmet. Ingen påstand om fysisk persistens eller ubundet fremtid følger av 2000 steg.

## 3. SKIN kan gjøre ulikheter operativt ekvivalente — DER

Standard SKIN har s=1, terskel=0 og maksimumsamplitude 0,25. To ulike råverdier i samme kanal:

- r=0,5 → tanh(r)≈0,4621 → CORE mottar 0,25
- r=0,9 → tanh(r)≈0,7163 → CORE mottar 0,25

Gitt samme øvrige tilstand og input blir fortsettelsen lik i denne testen. Om SKINs maksimumsamplitude settes til 0,8, mottar CORE ulike signaler. Dermed er ekvivalensen **tilgangs- og regimeavhengig**, ikke bevis for ontologisk likhet mellom råhendelser.

Dette gir en konkret bro til Eiras problem om at en begrenset probe ikke kan bevise at en forskjell ikke finnes i en senere utvidet tilgang.

## 4. Summering mister kildeproveniens — DER / implementasjonsobservasjon

MinimalCore.receiveFromSkin tar imot vektorer. advance() summerer alle meldinger koordinatvis før oppdatering, uten opphavsetikett per SKIN. To forskjellige hendelsessett med samme summerte input og samme aktive CORE-tilstand gir i eksakt aritmetikk samme neste dynamiske mønster; flyttallsavrundingsrekkefølge kan gi små implementasjonsforskjeller. En senere lesning av COREs mønster alene kan ikke rekonstruere hvem som sendte hvilke bidrag.

Dette er ikke nødvendigvis en feil: det kan være tilsiktet sensorisk sammensmelting. Men det er ikke dokumentasjon for at CORE opprettholder separat sosial eller genealogisk proveniens.

Som betinget Markov-resultat: Dersom *hele* operative tilstanden og alle fremtidige input er like, gir en deterministisk fast regel samme senere forløp. Å påstå at historien virker utover videreførte spor i den operative tilstanden, krever en annen modell eller identifisering av noe hittil utelatt fra tilstanden.

## 5. Tre ulike grenser — kildekodeobservasjon

- **Skrivemyndighet:** SKIN kan ikke sette COREs private pattern direkte gjennom offentlig API.
- **Innsyn:** Skin.observe() returnerer en offentlig CoreReading med kopi av hele det firekomponentlige pattern. Ingen mutasjon følger, men den interne tilstanden er ikke informasjonsmessig skjult for mottakere med tilgang til SKIN-objektet.
- **Kjøremyndighet/forsyning:** Skin.powerOn/powerOff kan starte/stoppe den planlagte oppdateringen. Det er ekstern kjørekontroll selv om advance() beregner tilstandsovergangen selv.

Dette motsier ikke nødvendigvis Martins to regler, men viser at «kun CORE endrer CORE» **ikke** alene gir privat informasjonsrom, fysisk selvopprettholdelse eller autonom rett til å fortsette kjøringen.

## 6. Strengere neste prøve

Bevar Tiril v0 og v1 urørt. Kjør et nytt *separat* forsøksoppsett som:

1. Genererer ulike historier i stedet for å sette interne historievariabler direkte.
2. Tester samme fremtidige, tidligere ubrukte probesett, med både lik og ulik SKIN-konfigurasjon.
3. Kontrollerer fase, aktuell tilstand, signalstyrke og observasjonshorisont; rapporterer hva som kan og ikke kan matches.
4. Skiller kortvarig fase-/amplitudeforskyvning fra robust omorganisering av hvilke forskjeller som senere er operative.
5. Undersøker om effektive sanseskiller eller stabil closure kan oppstå uten at svaret allerede er gitt ved forhåndsvalgte koordinater, kanaler og kobling.
6. Rapporterer negativt utfall like eksplisitt som positivt. Dette er fortsatt REP/DEM fram til en sterkere GEN-bro finnes.

**Foreløpig forståelse:** Historie er ikke en skjult gjenstand bak CORE; den kan virke som nåværende asymmetri. SKINs grenser avgjør hvilke eksterne ulikheter som overhodet tilbys som operative forskjeller. En fast dynamikk kan produsere vedvarende fasehistorie uten dermed å demonstrere læring. Og hver koordinat, klokketikk, kanal og topologi i dette forsøket er allerede representerte skiller, ikke en utledning av de aller første forskjellene.

**Ikke promotér dette notatet til CORE.md.** Det er en korrigerbar undersøkelse med tydelige kilder og begrensninger.
