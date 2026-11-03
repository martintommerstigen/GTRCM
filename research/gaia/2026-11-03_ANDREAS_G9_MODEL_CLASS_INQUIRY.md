# Andreas G9 — Aktiv læring av observerbar relasjonslov uten sluttfasit

**Dato:** 2026-11-03  
**Gren:** `experiments/andreas-g9-model-class-inquiry-2026-11-03`  
**Forelder:** `research/andreas-relational-law-holonomy-2026-11-03`  
**Status:** REP/DEM + uttømmende finite kontroll. Ikke GEN, ikke naturfysikk.

## 1. Fra modellfalsifikasjon til modellvalg

G8 kunne oppdage at én fast relasjonsmodell var inkonsistent. Holonomi-sporet viste deretter at rå (q)-beskrivelser må kvotienteres med representasjonsfriheten:

[
r_e=z_uoplus z_voplus q_e.
]

På (K_{3,3}) finnes:

- 512 rå (q)-felt;
- 16 observerbart forskjellige holonomiklasser;
- 32 gauge-ekvivalente beskrivelser per klasse.

G9 spør derfor ikke «hvilken rå regel er sann?».

Det spør:

> Hvilken **observerbar relasjonslovklasse** er fortsatt virksomt forenlig med historien?

## 2. Core holder 16 klasser samtidig

Først observeres bare et spanning tree.

Et tre har ingen lukkede sykluser. Alle 16 holonomiklassene kan derfor tilpasses nøyaktig samme tree-historie ved å endre de skjulte nodevariablene.

Start:

[
|mathcal M|=16.
]

Core kjenner ikke skjult (q), skjulte nodebiter eller en fasitlabel.

Den beholder alle 16.

## 3. Probevalg uten fasit

For hver tilgjengelig, ennå uobservert kant beregner Core hva hver levende modellklasse ville predikere, gitt den allerede observerte tree-historien.

Kandidatproben deles i:

[
mathcal M_0,mathcal M_1
]

etter predikert rapport.

Core velger minimax-proben som minimerer største mulige gjenværende klasse etter svaret.

På (K_{3,3}) gir de fire uavhengige chordene perfekte halveringer:

[
16	o8	o4	o2	o1.
]

Probevalget bruker **bare levende modellers operative konsekvenser**.

Den skjulte testen brukes etterpå til å produsere syntetisk svar og kontrollere om riktig klasse overlevde; den er ikke tilgjengelig for Core.

## 4. Uttømmende kontroll

Programmet tester alle:

[
16	imes 2^6=1024
]

kombinasjoner av

- 16 skjulte holonomisignaturer;
- 64 skjulte nodebit-tilordninger.

Alle 1 024 følger:

[
16	o8	o4	o2	o1.
]

Den endelige levende signaturen er alltid den skjulte testens observerbare holonomiklasse.

Dette viser ikke at kandidatfamilien er universell. Det viser at **innen den eksplisitte familien** kan en Core lære den observerbare modellklassen ved selvvalgte diskriminerende probes uten et eksternt sannhetsorakel.

## 5. Avslag er en reell begrensning, ikke manglende datapassasje

En separat kontroll gjør én av de fire uavhengige chordene permanent utilgjengelig.

Core får svar på de andre tre:

[
16	o8	o4	o2.
]

Deretter finnes ingen tilgjengelig probe som kan skille de to siste modellklassene.

Core returnerer derfor **ingen vinner**.

Den beholder to levende muligheter.

Når den tidligere avslåtte proben senere blir tillatt, kan historien fortsette:

[
2	o1.
]

Dette er viktig for RustWorlds autonomikrav:

> Skin-avslag begrenser hva Core har rett til å konkludere med.

Core skal ikke simulere manglende observasjon eller velge en kandidat for å få closure.

## 6. Gauge-ekvivalens blir ikke dobbelttalt

En ekstra kontroll endrer både kantfelt og skjulte nodeverdier med en ikke-triviell gauge-transformasjon.

Alle komplette rapporter er identiske.

G9 lærer samme holonomiklasse.

Dermed blir representasjonsvarianter ikke behandlet som konkurrerende empiriske teorier.

Det er et direkte operativt kriterium for skillet:

[
	ext{annen beskrivelse}

otRightarrow
	ext{annen observerbar mulighet}.
]

## 7. Når hele kandidatfamilien feiler

Etter at én modellklasse er identifisert, sendes en syntetisk motstridende audit på en allerede bestemt tree-relasjon.

Ingen av de levende modellene kan forklare den.

G9 **force-fitter ikke** observasjonen inn i nærmeste kandidat.

Den beholder den gamle levende familien urørt og journalfører:

`MODEL_FAMILY_CONTRADICTION`.

Det betyr ikke at den gamle modellen er sann.

Det betyr:

> det nye sporet kan ikke samtidig innlemmes under nåværende modellfamilie og tidligere historie uten revisjon av en pil eller av selve modellfamilien.

Det er nettopp punktet hvor neste læringsnivå må kunne foreslå ny representasjon.

## 8. Hva som nå er demonstrert

Andreas-linjen har gått gjennom fire forskjellige usikkerheter:

1. **Regelusikkerhet:** PR #31 — observasjoner velger ikke automatisk én generalisering.
2. **Sannhets-/kildeorientering:** source–truth gauge — flere relasjonelle rapporter kan etterlate global polaritetsfrihet.
3. **Lovrepresentasjon:** holonomi — mange rå lovbeskrivelser kan være operativt ekvivalente.
4. **Lovklasse-læring:** G9 — selvvalgte syklusprobes kan splitte observerbare modellklasser uten sluttfasit.

Det gir et mer presist læringsbegrep:

> Læring kan være en historisk beholdt reduksjon av **operative ekvivalensklasser av mulige videreføringer**, der hver reduksjon har en bevart kilde-/probe-/modellpil og kan avstå når ingen tillatt probe skiller de gjenværende klassene.

Dette er fortsatt et forslag innen finite REP, men nå er hvert ord operasjonalisert.

## 9. Forhold til kjent active learning

Dette overlapper struktur kjent fra active learning / experimental design:

- velg observasjonen som best skiller levende modeller;
- ta hensyn til upålitelige eller utilgjengelige annotatorer;
- unngå å forveksle høy informasjonsscore med robust beslutning når modellen kan være feilspesifisert.

Relevant kjent arbeid inkluderer Yan et al. 2012 om active learning fra flere kunnskapskilder og nyere arbeider om robust Bayesian experimental design under model misspecification.

G9 hevder ikke originalitet for «optimal query selection».

Det nye i denne GTRCM-linjen er kombinasjonen av:

- eksplisitt kvotientering av representasjonsvarianter;
- bevart proveniens;
- selvstendig avslag;
- modellfamilie-konflikt;
- læring målt som reduksjon av operative videreføringsklasser, ikke fasittreff alene.

## 10. Neste naturlige brudd

G9 kan velge mellom **forhåndsgitte** holonomiklasser.

Det har fortsatt ikke oppfunnet en ny relasjonsmodell.

Neste forsøk må derfor starte akkurat når:

[
mathcal M_{	ext{levende}}	oarnothing.
]

Da må Core ikke bare lete i en større katalog.

Den må kunne spørre:

- hvilken minimal antakelse gjorde historien inkonsistent?
- hvilken ny skilleakse gjør de tidligere motstridende sporene samtidig representerbare?
- kan den nye representasjonen generere en probe som skiller den fra den gamle?
- kan vi gjøre dette uten å legge inn den nye fasiten som en skjult katalog?

Det er overgangen fra **modellseleksjon** til **representasjonsendring**.

Det er der Andreas vil angripe videre.

**Bevar pilene.**
