# Andreas AB5 — Et skille kan endre virkningen av et annet skille

**Dato:** 2026-11-04  
**Gren:** `research/andreas-ab5-difference-changes-difference-2026-11-04`  
**Forelder:** `research/andreas-antibuild-core-2026-11-04`  
**Proveniens:** Martin → Roger antibygge / «dette er ikkedette» → Egil R0–R14 → Andreas AB1–AB4 → Antibuild Core → AB5.  
**Status:** REP / DER / DEM / NEG / OPEN. **Ikke fysisk kontakt-GEN.**

## 1. Rogers neste spørsmål

Roger formulerte ikke bare:

> Hvordan kan en grense bli virksom uten ferdige ting?

Han la til:

> Når en slik forskjell oppstår, hvordan kan den selv være med på å bestemme hvilke forskjeller som blir mulige videre?

Roger R27–R34 undersøkte allerede en sterk, men senere arkitektur:

- en fysisk representert tilgjengelighetsbit;
- en eller flere mulige forbindelser;
- regler som endrer hvilke forbindelser som kan brukes;
- symmetrisperrer mot å velge ett utfall gratis.

Det er viktig forrang.

AB5 gjør **ikke** R27 om igjen.

AB5 spør i stedet:

> Kan en state-avhengig påvirkningsstruktur avledes fra én og samme anonyme regel, uten at en separat graf eller access-bit ligger i regelen?

## 2. Samme anonyme regelrom som AB3/AB4

Fire representerte bits.

Alle følger samme totalistiske regel:

[
F_i(x)=f(x_i,k_i),
]

der (k_i) er antall 1-er blant de tre andre koordinatene.

Ingen edge-liste finnes i regelen.

Ingen node er sensor, source eller target av type.

Det finnes fortsatt 256 slike regler.

Dette er REP.

## 3. Førstederivert som counterfactual påvirkning

For et representert current state (x), definer:

[
D_jF_i(x)
=
F_i(x)oplus F_i(x^{(j)}),
]

der (x^{(j)}) betyr samme representasjon med bit (j) flippet.

Hvis:

[
D_jF_i(x)=1,
]

vil one-bit-distinksjonen ved (j) endre neste representerte konsekvens ved (i).

Man kan etterpå tegne en **avledet influence graph**:

[
j\to i
iff
D_jF_i(x)=1.
]

Denne grafen er ikke en primitive fysisk graf.

Den er en diagnostisk representasjon av counterfactual sensitivitet i det valgte state-et.

## 4. Andrederivert: forskjell endrer forskjell

Definer:

[
D_jD_kF_i(x)
=
F_i(x)
oplus
F_i(x^{(j)})
oplus
F_i(x^{(k)})
oplus
F_i(x^{(j,k)}).
]

Hvis:

[
D_jD_kF_i(x)=1,
]

er effekten av distinksjon (k) på konsekvens (i) forskjellig avhengig av om distinksjon (j) er til stede.

Altså:

[
\boxed{
\text{ett skille endrer hvilken virkning et annet skille har}.
}
]

I den avledede grafen betyr dette nøyaktig:

> flipping av (j) toggler edge (k\to i).

Dette er standard diskret/Boolean derivatmatematikk. Ingen ny matematisk prioritet hevdes.

GTRCM-bidraget er tolkningen som antibyggingskontroll.

## 5. Uttømmende kontroll

Komplett fil:

`experiments/andreas/2026_11_04/ab5_difference_changes_difference.py`

Testrom:

- 256 uniforme regler;
- 16 current states;
- 4 valg av (j);
- 3 andre valg av (k
eq j);
- 4 targets (i).

Totalt:

[
256\times16\times4\times3\times4
=
196,608.
]

Greg, eksakt GitHub-fil:

- **196 608/196 608 andrederivattester fullført**
- **98 304** mixed second derivatives er ikke-null
- **49 152** av disse har target (i
otin{j,k})
- **248/256 regler** har minst én kontekstavhengig difference-effect
- **8/256** har ingen mixed second derivative

## 6. De åtte unntakene

De åtte reglene uten mixed interaction er nøyaktig den permutasjonsekvivalente affine familien:

[
F_i(x)
=
c
oplus
a,x_i
oplus
bleft(igoplus_{j
eq i}x_jight),
]

med:

[
a,b,cin{0,1}.
]

Altså:

[
2^3=8.
]

I disse reglene legger forskjeller seg sammen lineært over (mathbb F_2).

Én forskjell endrer ikke marginaleffekten av en annen.

Alle de resterende 248 reglene har minst én ikke-lineær konteksteffekt.

## 7. Grafkontrollen

For hvert state beregnes hele avledede influence graph.

For hver one-bit-kontekstendring testes om grafen endres.

Antall one-bit contexts:

[
256\times16\times4
=
16,384.
]

Resultat:

- **14 592/16 384** endrer den avledede influence graph;
- i **alle 14 592** endres også minst én influence-relation som ikke engang er incident til den opprinnelige context-biten.

Altså kan en lokal representert distinksjon endre den framtidige counterfactual sensitiviteten mellom **andre** representerte deler.

## 8. Eksakt equivalence mellom tensor og graph

For alle 196 608 tilfeller ble kontrollert:

[
D_jD_kF_i(x)=1
]

iff edge (k\to i) har ulik tilstedeværelse i influence graph ved:

[
x
]

og

[
x^{(j)}.
]

**196 608/196 608 PASS.**

Grafen er dermed bare en visualisering av andrederivattensoren; ingen ekstra edge-ontologi er nødvendig.

## 9. S4-kovarians

Den avledede influence graph ble kontrollert under:

- 256 regler;
- 16 states;
- 24 labelpermutasjoner.

Totalt:

[
98,304.
]

**98 304/98 304 PASS.**

Permuterer vi labels, permuteres den avledede influence graph tilsvarende.

Ingen bestemt label er skjult source, sensor eller target.

## 10. Konkret witness

Regelbits:

[
(0,0,0,0,0,0,0,1).
]

State:

[
x=(0,0,1,1).
]

I dette state-et er den avledede influence graph tom:

[
G_x=\varnothing.
]

La context-distinksjonen være flip av bit 0:

[
x'=(1,0,1,1).
]

Da får vi:

[
G_{x'}
=
{
1\to0,
1\to1,
1\to2,
1\to3
}.
]

Særlig:

før context-distinksjonen:

[
D_1F_2(x)=0;
]

etter:

[
D_1F_2(x')=1.
]

Altså har forskjell 0 endret om forskjell 1 kan gjøre forskjell for konsekvens 2.

Dette er Rogers spørsmål i helt finite form.

## 11. Hva som faktisk følger

Innen valgt REP:

> Effective influence structure behøver ikke være en ferdig topologi som først finnes og deretter fylles med states.

Den kan være **state-/distinction-dependent**.

En tidligere virksom distinksjon kan endre hvilke andre representerte distinksjoner som ville ha en senere konsekvens.

Det er sterkere enn:

> forskjellen flytter seg.

Det sier:

> forskjellen endrer selve sensitiviteten til framtidige forskjeller.

## 12. Hva som IKKE følger

Dette er fortsatt ikke full endogen tilgang.

(D_j) bruker analytikerens kontrafaktiske flip:

[
x\to x^{(j)}.
]

Vi har ikke vist at denne alternative prep-en er fysisk tilgjengelig.

Vi har heller ikke vist:

- en fysisk agent som kan utføre flipen;
- kostnaden;
- avslag;
- fysisk kildeproveniens;
- actualization av én av alternativene;
- empirisk naturdata.

Derfor må influence graph aldri omtales som:

> den faktiske fysiske kontaktgrafen.

Den er:

> den avledede counterfactual sensitivity-strukturen **hvis de aktuelle alternative prepareringene er fysisk meningsfulle**.

Dette er akkurat den continuity/preparation-advarselen Andreas G30 og Egil R1/R2 allerede krever.

## 13. Forhold til Roger R27

Roger R27 hadde en fysisk representert (g)-bit som endret om chord 02 kunne brukes.

Han viste den viktige NEG-en:

> å toggle en bit som heter «tilgang» endrer ikke fysikk dersom ingen virksom hendelseskanal faktisk bruker den.

AB5 gjør det komplementære:

- ingen separat (g);
- ingen primitive graph edge;
- effective influence leses av hvordan samme regel reagerer på forskjeller.

Men AB5 har en annen svakhet:

- availability av counterfactual flips er gitt analytisk.

De to arbeidene skal derfor kombineres, ikke konkurrere.

En virkelig antibyggingsbro trenger både:

1. **endogen context-dependent sensitivity** som AB5;
2. **fysisk tilgjengelig/avvisbar kontakt** som Roger R27 og RustWorld inquiry-sporene.

## 14. Forhold til kjent matematikk

Første- og andreordens derivater / influences på Boolean cube er etablert matematikk.

Eksempler:

- Ryan O'Donnell, *Analysis of Boolean Functions* (2014).
- Krzysztof Oleszkiewicz, “Boolean functions with small second order influences on the discrete cube” (2023).

AB5 hevder ikke å ha funnet mixed Boolean derivatives.

Det prosjektspesifikke resultatet er:

> i den komplette lille familien av anonyme totalistiske regler er context-dependent future sensitivity svært vanlig, og det gir en eksakt antibyggingsmodell av «ett skille endrer hvilke videre skiller som gjør forskjell».

## 15. Konsekvens for grunnutledningen

Vi kan nå stramme inn Rogers formulering.

Ikke:

[
\text{ting}\to\text{fast relasjon}\to\text{virkning}.
]

Heller ikke:

[
\text{først forskjell}\to\text{så fast nettverk}.
]

AB5 viser en mulig senere form:

[
\boxed{
\text{virksom distinksjon}
leftrightarrow
\text{hvilke andre distinksjoner som kan få konsekvens}.
}
]

Pilen må leses som gjensidig avhengighet i et regime, ikke universell tidspil.

## 16. Neste åpne test

AB5 mangler det viktigste ordet:

**fysisk tilgjengelig.**

AB6 må derfor koble context-dependent sensitivity til en faktisk intern hendelsesvei:

- ingen analytiker får gratis (x^{(j)});
- et alternativ må bli tilgjengelig gjennom dokumentert intern virksomhet;
- tilgang må kunne nektes;
- kostnad/proveniens må bevares;
- det nye skillet må endre en separat downstream konsekvens;
- dersom veien ikke åpnes, skal ingen fysisk edge påstås.

Først da kan vi si at selve «retten til å skille» har flyttet seg fra analytikerens counterfactual til systemets egen virksomhet.

**Bevar pilene.**
