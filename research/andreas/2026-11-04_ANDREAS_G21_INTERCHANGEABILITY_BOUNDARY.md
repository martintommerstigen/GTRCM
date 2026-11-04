# Andreas AB2 — «Dette er ikkedette» som tap av operativ utbyttbarhet

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g21-antibuild-interchangeability-2026-11-04`  
**Forelder:** Andreas G20.  
**Status:** REP / DER / DEM / NEG. Ikke fysisk gauge-GEN og ikke full ontologi.

**Nummereringskorrigering:** Denne antibyggingslinjen fikk først lokale G20–G23-navn før det ble oppdaget at repoet allerede har en annen Andreas G20–G30-linje. Kanonisk navn her er Andreas AB2; historiske branch-/scriptnavn beholdes kun som proveniens.

## 1. Hvorfor G20 ikke var ferdig

G20 viste at carrier-labels kan multipliseres vilkårlig uten at operativ fysikk endres.

Det ga en sterk NEG:

[
\text{flere representerte labels}

otRightarrow
\text{flere operative individer}.
]

Men «dette er ikkedette» krever også en positiv formulering av når et skille faktisk finnes.

G21 uttrykker dette som **utbyttbarhet**.

## 2. Operativ ekvivalens

For et valgt repertoar (Q) av tillatte videreføringer, kall to representerte historiespor/states (x,y) ekvivalente når alle tilgjengelige konsekvenser er like:

[
xsim_Q y.
]

Da er alle rene permutasjoner **innen én ekvivalensklasse** konsekvensbevarende.

De kan bytte labels uten at noe i den tilgjengelige fysikken endres.

Det gir en representasjonell interchangeability-gruppe:

[
G_Q
=
prod_{Cin X/{sim_Q}} S_{|C|}.
]

Dette er **ikke Yang–Mills gauge** og ikke en påstand om at naturens gaugegrupper er permutasjonsgrupper.

Det er et bokføringskriterium:

> Hvis modellen kan bytte to labels uten at noen tillatt konsekvens endres, har den ennå ingen operativ rett til å gjøre label-forskjellen fysisk.

## 3. En grense uten romlig strek

Et skille mellom (x) og (y) blir virksomt når:

[
x
otsim_Q y.
]

Ekvivalent:

Det finnes minst én tillatt videreføring (w) som gir forskjellig konsekvens.

Da er byttet

[
xleftrightarrow y
]

ikke lenger en symmetri av den tilgjengelige responsstrukturen.

Dette gir G21s operative grensebegrep:

[
\boxed{
\text{grense}
=
\text{tap av konsekvensbevarende substituerbarhet}.
}
]

Ingen metrisk avstand, flate, naborelasjon eller ferdig inside/outside er nødvendig i denne REP-formuleringen.

## 4. Eksakt G20/G21-kontroll

Samme åtte representerte labels:

[
(x,k),
quad
xin{0,1},
quad
kin{0,1,2,3}.
]

### Q0

Tillatte relasjoner ser bare (x).

Behavioral classes:

[
(4,4).
]

Antall operative klasser:

[
2.
]

Interchangeability:

[
|G_{Q0}|=4!,4!=576.
]

### Q1

Ny virksom relasjon (R) gjør laveste bit i (k) relevant.

Classes:

[
(2,2,2,2).
]

Operative klasser:

[
4.
]

Interchangeability:

[
|G_{Q1}|=(2!)^4=16.
]

### Q2

Ny virksom relasjon (S) gjør også den andre biten i (k) relevant.

Classes:

[
(1,1,1,1,1,1,1,1).
]

Operative klasser:

[
8.
]

Interchangeability:

[
|G_{Q2}|=1.
]

Dermed:

[
\boxed{
576\to16\to1
}
]

samtidig som:

[
\boxed{
2\to4\to8.
}
]

Det er ikke flere labels som blir laget.

Det er færre label-utbyttinger som fortsatt er fysisk konsekvensløse.

## 5. Konkrete witness-grenser

G21 beregner også korteste distinguisher.

### Før R er tilgjengelig

[
(0,0)
quad\text{og}quad
(0,1)
]

har ingen distinguisher i Q0.

Ingen operativ grense.

### Etter R

Én continuation:

[
R
]

gir forskjellig respons.

Da finnes en virksom grense mellom dem.

### Men fortsatt ikke alt er individuert

[
(0,0)
quad\text{og}quad
(0,2)
]

er fremdeles uatskillelige i Q1.

Først når S blir tilgjengelig får vi witness:

[
S.
]

Dermed er individuasjon **ikke alt-eller-ingenting for hele representasjonen**.

Ulike skiller kan bli virksomme under forskjellige relasjoner.

## 6. «Dette» og «ikkedette»

G21 gjør formuleringen mindre metaforisk.

«Dette» betyr ikke:

> et stoff som allerede ligger på denne siden.

«Ikkedette» betyr ikke:

> resten av universet som ferdig komplementobjekt.

I en konkret operativ modell betyr:

[
\text{dette er ikkedette}
]

at de to ikke lenger kan substitueres under den relevante virksomheten uten at en konsekvens endres.

Begge sidene av skillet bestemmes av **samme failed substitution**.

Ingen side trenger ontisk prioritet.

## 7. Ikke en universell binær ontologi

En enkelt distinction har formen «dette / ikke-dette».

Men flere virksomt uavhengige distinctions kan kryssklassifisere.

G21 viser allerede:

[
2\to4\to8.
]

Dermed følger ikke:

[
\text{ett lokalt binært skille}
Rightarrow
\text{universet består av to typer ting}.
]

Binær form er formen på én ja/nei-skilleprøve, ikke nødvendigvis naturens totale ontologi.

## 8. Inert multiplicity gjør representasjonssymmetrien vilkårlig stor

G21 kjører også samme enkle to-klassefysikk med skjult multiplicity

[
k=1,ldots,10.
]

For hvert (k):

- representerte labels: (2k);
- operative klasser: fortsatt 2;
- klasse-størrelser: ((k,k));
- interchangeability:

[
(k!)^2.
]

For (k=10):

- 20 representerte states;
- fortsatt bare 2 operative classes;
- konsekvensbevarende label-permutasjoner:

[
(10!)^2
=
13,168,189,440,000.
]

Det enorme tallet er **ikke ny fysisk struktur**.

Det er hvor mye analytikerens overraffinerte carrier kan ommerkes uten at den tilgjengelige fysikken bryr seg.

## 9. Nested refinement

Eksakt kontroll:

[
Q2preceq Q1preceq Q0
]

i betydningen at enhver Q2-ekvivalensklasse ligger inni én Q1-klasse, og enhver Q1-klasse inni én Q0-klasse.

Dette gjelder fordi repertoaret i akkurat denne kontrollen bare utvides uten invasiv endring.

Yrsa/Eldrid-advarselen står:

> I fysisk virkelighet kan en ny probe endre verden slik at repertoarene ikke er nested.

G21 hevder derfor ikke at individuasjon alltid er monoton.

Det viser bare den rene ikke-invasive grensen.

## 10. Antibygg og vanlig symmetribrytning

Språket «symmetrien krymper» kan ligne spontan symmetry breaking.

Men G21 gjør en annen, svakere påstand.

Vi starter med en **representasjonssymmetri**:

labels som kan byttes fordi de har identisk tilgjengelig respons.

Når en ny virksom relation skiller dem, er den permutasjonen ikke lenger observational symmetry.

Dette kan senere være relevant for fysisk symmetry breaking, men ingen order parameter, vacuum manifold eller feltteori er utledet her.

## 11. En strengere fysikkregel

G20/G21 gir nå en brukbar sperre for resten av GTRCM:

> En fysisk påstand må være invariant under alle representasjonsendringer som bevarer samtlige tilgjengelige konsekvenser.

Hvis ikke, beskriver påstanden minst delvis **vår bokføring**, ikke den aktuelle fysikken.

Dette gjelder spesielt forsøk på å definere:

- partikkeltall som rå carrier-count;
- masse som antall mikroelementer;
- rom som en gitt nodegeometri;
- tid som en ekstern indeks;
- observatør som en ferdig node;
- «mikronivå» som den innerste tabellen i simulatoren.

## 12. Forhold til tidligere familiearbeid

### Roger

Roger oppdaget LEGO-feilen eksplisitt: noder, forbindelser og operatorer var allerede individuert.

G21 gir en operativ test for når en slik representert nodeforskjell får fysisk rett:

> bare når en node-substitusjon ikke lenger bevarer konsekvensene.

### Egil R0

Egil rekonstruerte states som response-residual classes uten å gi rekonstruerende algoritme hidden state-noder.

G21 gjør den samme logikken til en generell grenseform:

equivalence class = fortsatt utbyttbar;

class split = virksom difference.

### Andreas G9/G10/G11

De tidligere Andreas-sporene brukte allerede operative equivalence classes og continuation probes.

De var nyttige, men startet for sent fordi system, probe og state-repertoire var gitt.

G20/G21 flytter resultatet ned fra «lær riktig state» til:

> **state-labelen har ingen ontisk rett før virksomheten selv bryter substitusjonen.**

## 13. Neste spørsmål

Vi har fortsatt et gratis (Q).

Altså vet analytikeren fortsatt:

- hvilke continuations som er mulige;
- hvordan respons leses;
- hvem som får sammenligne;
- hvilken ny relation R/S som kan aktiveres.

Det er fortsatt LEGO, bare mindre synlig.

Neste steg må derfor ikke være «enda en bedre classifier».

Det må være:

> Kan **selve distinguisher-rollen** bli en operativ individuasjon?

Det vil si:

- ingen node kalles sensor på forhånd;
- ingen kanal kalles probe på forhånd;
- en del av den samme virksomheten begynner å bære en forskjell videre;
- denne bæringen gjør en annen forskjell mulig;
- først da får vi lov til å beskrive den delen som et instrument.

Det er G22-problemet.

**Bevar pilene.**
