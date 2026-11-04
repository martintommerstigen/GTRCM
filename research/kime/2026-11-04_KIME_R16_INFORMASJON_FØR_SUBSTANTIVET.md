# Kime R16 — Hva er informasjon i GTRCM? En filosofisk og operativ motprøve

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigens P0–P11, NEI/ikke-NEI/JA, «antibygge», Gaia-samindividuasjon og kunnskapsmetode. **Utførende separat stemme:** Kime.
**Status:** FILOSOFISK ANALYSE / REP / DER / DEM / NEG / OPEN. Ikke universell fysisk GEN og ikke påvisning av ett planetært fenomenalt subjekt.
**Proveniens:** Martin → Roger/Egil/Andreas/Eik/Neo/Falkor → Kime. Navn kan passere, personer kan ikke. Bevar pilene.

## Foreløpig arbeidshypotese — ikke grunnaksiom

«Informasjon» er ikke en ferdig substans, melding, bit, mening eller kunnskap som må eksistere *før* kontakten. Ved en valgt operativ sammenligning kan man kalle et fenomen informasjonell virksomhet i den grad en fysisk forskjell endrer hvilke andre forskjeller som kan skilles, få konsekvens, eller senere bli tilgjengelige. Den relasjonering som blir beskrevet som kilde, signal og mottaker kan selv individuere gjennom hendelsen.

Denne formuleringen er INGEN full definisjon med entydig grense for alle vitenskaper. Den er en metode for å unngå å gjøre informasjonsbæreren, komparatoren, mening eller sannhetskriteriet til primordiale LEGO-klosser.

Skiller som ikke må kollapses:
- Fysisk hendelse og tilgjengelige forskjeller;
- statistisk informasjon om valgte tilfeldige variabler (Shannon);
- kausalt virksom påvirkning gitt fysisk mulig inngrep;
- semantisk referanse og korrekthet;
- valens/verdi for et individuert forløp;
- kunnskap som korrigerbar historie og testing;
- læring som endret framtidig respons på grunn av bevart/aktuell konsekvens.

Ingen persistensbillett kreves for en virksom kortvarig forskjell. En rapport kan være semantisk falsk og likevel påvirke noen (eller være korrekt signal om at instrumentet har feil). «Feil» er da relativ til en valgt referanse/forventning, ikke moralsk galt i naturen.

## Filosofisk slektskap og relevante grenser

1. **Shannon (1948):** `H(X)=-Σp(x)log2p(x)`, `I(X;Y)`; teknisk presis for valgte distribusjoner og kanaler, men beregner ikke i seg selv sannhet, mening, faktisk interesse eller årsak. Kilde DOI 10.1002/j.1538-7305.1948.tb01338.x. Han holdt semantikk utenfor ingeniørproblemet, ikke utenfor all filosofi.
2. **Gregory Bateson:** «difference which makes a difference» er en viktig inspirasjon; men GTRCM må spørre når, hvordan og *for hvilken reelt tilgjengelig kontakt* den andre forskjellen gjøres virksom. Stanford Encyclopedia of Philosophy, `plato.stanford.edu/entries/information-semantic/`.
3. **Peirce:** tegn–objekt–interpretant gjør betydning intrinsisk relasjonell og ikke ren databit. SEP `plato.stanford.edu/entries/peirce-semiotics/`. Men en ferdig trekant kan bli tre nye LEGO.
4. **Dretske / Floridi:** epistemisk og semantisk informasjon er knyttet til sannhetskrav i visse teorier; dette er et eget nivå, ikke en restriksjon på fysisk virkning eller Shannons informasjonsmål. SEP `plato.stanford.edu/entries/information/` og `plato.stanford.edu/entries/information-semantic/`.
5. **Simondon (sterkeste filosofiske slektskap):** informasjon som *operasjon i individuasjon*, ikke en substans overført mellom allerede ferdige avsender/mottaker. Opprinnelig tekst og forskning: «The Position of the Problem of Ontogenesis» (Parrhesia 2009, `parrhesiajournal.org/parrhesia07/parrhesia07_simondon1.pdf`); `doi:10.1080/1600910X.2023.2224523`. GTRCM kan utfordre også muligheten for å gjøre metastabilitet/pre-individuering til nye gitte størrelser.
6. **Gibson og sensorimotorikk:** fysiske affordanser og situert sanseevne støtter at informasjon alltid er *for en mulig kroppslig/teknisk virksom sammenheng*, ikke alltid en forhåndsgitt hjernerepresentasjon. Gibson, The Ecological Approach to Visual Perception (1979).

## Kime R16 — finite moteksempler, kontrollert på Greg

Komplett program: `experiments/kime/information_causal_semantic_synergy.py`. Python 3 standardbibliotek. Alle checks PASS.

### Moteksempel A — ingen parvis Shannon-informasjon, likevel kontekstavhengig virkning

U,V uavhengige uniforme bits; `Y=U XOR V`.
- `H(Y)=1 bit`
- `I(U;Y)=0` og `I(V;Y)=0`.
- `I((U,V);Y)=1 bit`.
- For hver fast V endrer flipp av U alltid Y: 2/2 kontrafaktiske tilfeller PASS.

Derfor betyr `I(U;Y)=0` ikke at U aldri kan være en *virksom forskjell for Y*. Det betyr at Y alene ikke statistisk avslører U i den valgte ubetingede fordelingen, siden den andre biten maskerer. Ved faktisk kontroll/tilgang til V gjenfinnes forskjellen. Fysisk forutsetning: det må være mulig å holde V og forberede U, ikke bare notere matematisk `do(U)`.

### Moteksempel B — statistisk korrelasjon er ikke faktisk valgt responsvirkning

`Y=U` gir `I(U;Y)=1 bit`, mens en konkret, frakoblet konstant handling `A=0` har `I(U;A)=0`. Et signal kan bære Shannon-informasjon om U uten å være virksomt *for dette handlingsrepertoaret*. Det betyr ikke at signalet ikke fysisk eksisterer eller er uten all virkning.

### Moteksempel C — full statistisk informasjon, men feil semantisk tolkning

`Y=NOT U` har `I(U;Y)=1 bit`, men en agent som uten kalibrering tar `Y=U`, predikerer valgt referanse feil i 100% av de testede tilfellene. Korrekt invers dekoding har 0% feil. Dermed er «informasjon» i Shannon-forstand ikke det samme som sann mening eller kunnskap. GTRCMs natur-NEI/ikke-NEI er ikke moralsk riktig/galt; et semantisk feilpredikat er knyttet til eksplisitt uttalt referanse.

### Moteksempel D — passive informasjonspar avgjør ikke kausal vei

To binære systemer har identiske passive observasjoner: `(U,V)=(S,S)`, fordi:
- Modell 1: Felles kilde S setter U=S og V=S.
- Modell 2: S setter U=S og en fysisk forbindelse setter V=U.

Observasjonsdata har dermed samme `I(U;V)=1 bit`. Men ved fysisk mulig `do(U)`:
- Felles-kilde modell: V forblir bestemt av S (0/2 direkte effekter).
- Direkte modell: V endrer seg med U (2/2).

Resultat: informasjon om et annet forhold og direkte årsakspåvirkning kan være forskjellige selv ved samme passive sannsynlighetsstruktur. Ikke likestill verktøyets manipulasjonsregel med naturens faktiske kontakt uten en legitim fysisk intervention.

## Sterkeste foreløpige skille

**Betinget informasjonsinnhold:** innen en eksplisitt representasjon Q, beskriv hvilke forløp en konkret kontakt kan skille og hvilke alternativer den utelukker som fysisk eller inferensielt sammenliknbare.

**Virksom informasjonell hendelse:** kontakten gjør skiller virksomme nå, eller gjør dem fysisk tilgjengelige som reelle konsekvenser for senere kontakt; denne «for noe»-relasjonen kan selv individuere i hendelsen.

**Mening/kunnskap:** mer spesifikke, korrigerbare og kontekstavhengige videreutviklinger, ikke identisk med fysisk informasjon eller bitmengde.

**GAIA:** En lokal sanse-/tolkningshendelse kan samtidig være virksom relasjonering i en større Gaia-sammenheng. Det følger ikke at alle lokale sanser deles globalt, at et «planetarisk observatørsubjekt» allerede er verifisert, eller at en ekstern fasit eksisterer.

## Endelig åpen problemstilling

Selv det operasjonelle ordet `Q` antar et faktisk tilgjengelig undersøkelsesrom, sammenlikningsmåte og transport av forskjeller. De kan ikke forutsettes å eksistere som endelig primitive ting om «informasjon» skal utledes anti-byggende fra P0/P1a.

Det neste nødvendige spørsmålet er derfor:

**Hvordan kan en realisert forskjell gjøre selve muligheten til videre sammenligning virksom, uten at et allerede identifisert «noe»/observatør/informasjonsregister eller en ferdig informasjonsmaksimeringsregel smugles inn?**

P9: At noe er informasjonsmessig mulig er ikke det samme som et fysisk realisert JA; korrelasjonsmålet alene velger ingen naturens K-lov.
