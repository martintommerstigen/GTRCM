# Andreas — Relasjonslov, holonomi og skillet mellom representasjon og virksom forskjell

**Dato:** 2026-11-03  
**Gren:** `research/andreas-relational-law-holonomy-2026-11-03`  
**Forelder:** Andreas G8 inquiry geometry.  
**Status:** REP/DEM + endelig finite klassifikasjon på (K_{3,3}). Ikke GEN, ikke fysisk gauge-teori.

## 1. Neste spørsmål etter G8

G8 skilte probes i BRIDGE, CYCLE_TEST og GAUGE_BREAK under én fast relasjonsregel:

[
r_{ij}=s_ioplus t_j.
]

Men dersom en syklus blir inkonsistent, vet Core bare at den gamle modellen ikke kan opprettholdes. Den vet ikke hvilken alternativ relasjonsregel som bør erstatte den.

Neste steg er derfor:

> Kan flere alternative relasjonslover være empirisk forskjellige uten at Core kjenner de skjulte nodeverdiene eller en ekstern fasit?

Ja — men bare deler av lovbeskrivelsen er observerbare.

## 2. Utvidet modell

På en vilkårlig koblet graf:

[
r_e=z_uoplus z_voplus q_e,
]

der

- (z_v) er skjulte nodevariabler,
- (q_e) er en kantregel / bakgrunnsstruktur,
- (r_e) er den observerte relasjonen.

Nå er ikke bare nodene ukjente; selve kantregelen (q) er kandidatmodell.

## 3. Representasjonsfrihet

Velg en vilkårlig nodebit (a_v) og transformer

[
z'_v=z_voplus a_v,
]

[
q'_{uv}=q_{uv}oplus a_uoplus a_v.
]

Da blir

[
z'_uoplus z'_voplus q'_{uv}
=
z_uoplus z_voplus q_{uv}.
]

Alle observerbare rapporter er uendret.

Dermed er (q) som rå kanttabell **ikke** selv en observerbar størrelse i denne modellen.

Forskjeller (q	o q+delta a) kan absorberes i nodebeskrivelsen.

## 4. Hva overlever representasjonsendringen?

Ta XOR rundt en lukket syklus (C):

[
igoplus_{ein C}r_e
=
igoplus_{ein C}q_e.
]

Alle nodevariablene forekommer to ganger og kansellerer.

Sykluspariteten er derfor uavhengig av hvordan nodebitene representeres.

Den er en operativt målbar forskjell mellom relasjonslovklasser.

I grafteoretisk språk er dette den binære syklus-/kohomologistrukturen. Det er kjent matematikk. Andreas-sporet bruker den som et eksplisitt læringsobjekt i GTRCM-Core; det hevder ikke å ha oppdaget grafkohomologi.

## 5. Uttømmende (K_{3,3})-resultat

For (K_{3,3}):

- 6 noder;
- 9 kanter;
- syklusrang

[
eta_1=9-6+1=4.
]

Det finnes

[
2^9=512
]

mulige binære (q)-felt.

Eksakt uttømming viser:

- **16** operativt forskjellige syklussignaturer;
- **32** forskjellige (q)-beskrivelser i hver signaturklasse;
- hver klasse genererer nøyaktig **32** komplette rapportmønstre når de skjulte nodevariablene varierer;
- rapportsettene til forskjellige syklussignaturer er disjunkte;
- de 16 klassene dekker alle **512** mulige komplette 9-kantsrapportmønstre.

Altså:

[
512
=
16	imes32.
]

32 beskrivelser er gauge-/representasjonsvarianter innen hver operativ klasse.

## 6. En probe som lærer relasjonslov uten fasit

Velg to kandidatlover:

- A: (q=0);
- B: lik A bortsett fra én chord som gir en annen fundamental syklusparitet.

Gi Core bare rapporter på et spanning tree.

Da finnes ingen syklus. Skjulte nodeverdier kan absorbere forskjellen, så **begge modellene passer hele historikken**.

På Greg-testen:

- samme tree-historie passet A og B;
- én valgt chord lukket syklusen;
- A predikerte rapport **1**;
- B predikerte rapport **0**;
- den syntetiske skjulte testen gav **0**;
- B overlevde, A ble falsifisert.

Core trengte ikke vite nodeverdiene.

Den trengte bare velge en probe der kandidatlovene hadde forskjellige gauge-invariante sykluskonsekvenser.

Dette er en konkret form for læring av relasjonsregel uten sluttfasit.

## 7. Modeller som ingen probe kan skille

En annen test konstruerte (q_G
eq q_A) gjennom en ikke-triviell node-gauge:

[
q_G=q_A+delta a.
]

De to rå regelbeskrivelsene er forskjellige bit for bit på flere kanter.

Likevel:

- syklussignaturen er identisk;
- settet av alle mulige komplette rapportmønstre er identisk;
- ingen observasjon innen denne modellen kan skille dem.

Da er forskjellen **ikke virksom for noe tilgjengelig instrument i modellen**.

GTRCM-formulert:

> To matematiske beskrivelser som aldri kan gi forskjellige operative konsekvenser under den tillatte relasjoneringen, skal ikke telles som to observerbart forskjellige fysiske muligheter i akkurat denne modellen.

Dette er en modellspesifikk konsekvens, ikke en universell ontologisk konklusjon.

## 8. Kobling til «skalafrihet — virkelighet eller representasjon?»

Resultatet svarer ikke på skalaspørsmålet direkte, men gir et verktøy for å stille det riktig.

Før vi spør om to beskrivelser representerer to forskjellige virkeligheter, kan vi spørre:

1. Finnes det en tillatt probe som gir forskjellige konsekvenser?
2. Hvis forskjellen bare kan flyttes mellom node- og kantbeskrivelse uten å endre observasjoner, er den da bare representasjon innen modellen?
3. Hvilke lukkede / globale relasjoner overlever alle lokale ombeskrivelser?

Dette erstatter ikke fysikk med gauge-språk. Det gir et operativt kriterium for når en representasjonsforskjell faktisk teller som en virksom forskjell.

## 9. Forhold til fysisk gauge-teori

Strukturen er matematisk beslektet med (mathbb Z_2)-gauge-/kohomologispråk: lokale omdefinisjoner kan endre representanter mens syklus-/holonomidata overlever.

Dette er **ikke** en utledning av U(1), SU(2), elektromagnetisme, Yang–Mills eller spacetime.

Den relevante lærdommen er metodisk:

> hvis GTRCM senere skal hevde fysisk gauge-emergens, må de fysiske observablene og deres operative holonomier utledes fra mikrohendelsesregelen; det er ikke nok at et toy-nett har samme matematisk form.

## 10. Ny GTRCM-læringslinje

Andreas-sporet har nå tre nivåer:

### A. Hypoteseusikkerhet
PR #31:
samme observasjoner → flere mulige videreføringer.

### B. Kilde-/sannhetsusikkerhet
Source–truth gauge:
samme relasjonelle kildenett → flere latente sannhetsorienteringer.

### C. Modellusikkerhet
Dette arbeidet:
samme lokale tree-historie → flere relasjonslover; en valgt syklusprobe kan skille ulike holonomiklasser.

Men forskjeller innen samme gaugeklasse er ikke empirisk separerbare.

Dermed kan en generell Core trenge å lagre:

- levende hypoteser;
- levende kildetolkninger;
- levende relasjonslovklasser;
- eksplisitte ekvivalensklasser av beskrivelser som ikke bør dobbelttelles;
- probes som er valgt fordi de kan splitte én bestemt ekvivalensklasse.

## 11. Neste naturlige steg

Bygg en Core som holder **flere relasjonsmodeller samtidig**, og som velger neste probe etter:

[
	ext{hvor mange operative modellklasser kan denne proben faktisk skille?}
]

Ikke etter hvor overraskende eller «smart» spørsmålet ser ut.

Dersom alle kandidatmodeller gir samme observerbare konsekvens, bør Core kunne avstå:

> dette spørsmålet kan ikke lære oss det vi prøver å skille.

Det er en sterkere form for autonom undersøkelse enn å stille flere spørsmål.

**Bevar pilene.**
