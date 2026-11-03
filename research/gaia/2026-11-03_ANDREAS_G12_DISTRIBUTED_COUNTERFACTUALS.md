# Andreas G12 — Distribuerte noder er ikke automatisk kontrafaktiske kopier

**Dato:** 2026-11-03  
**Gren:** \`experiments/andreas-g12-distributed-counterfactuals-2026-11-03\`  
**Forelder:** Andreas G11.  
**Status:** REP/DEM/NEG. Ikke generell causal-inference-teori og ikke påstand om fysisk klonbarhet.

## 1. Hvorfor G12 er nødvendig

G11 kunne generere operative states fra ulik continuation-respons uten metadata.

Men G11 hadde en sterk kunstig ressurs:

\[
\text{reset}+\text{replay}.
\]

Samme access-historie kunne kjøres på nytt og få en annen probe.

En virkelig fysisk situasjon skjer ikke nødvendigvis flere ganger.

RustWorld og Gaia-linjen peker derfor mot en annen idé:

> La flere samtidige eller senere noder prøve forskjellige continuations.

G12 undersøker når dette faktisk kan erstatte reset.

## 2. Samme toy-state som G11

Representert skjult state:

\[
(x,y)\in\{0,1\}^2.
\]

Nåværende observasjon:

\[
o(x,y)=x.
\]

Probes:

\[
X:(x,y)\mapsto(1-x,y),
\]

\[
S:(x,y)\mapsto(y,x).
\]

Dermed har

\[
(0,0)
\quad\text{og}\quad
(0,1)
\]

samme nåværende observasjon:

\[
o=0.
\]

Men:

\[
o(S(0,0))=0,
\]

\[
o(S(0,1))=1.
\]

Altså:

> samme observerte state under dagens protokoll er ikke det samme som identisk state for en framtidig probe.

## 3. Tilfelle A — eksakt snapshot-fork

I programmodellen kan en representert \`State(x,y)\` dupliseres bit-for-bit før probe.

To kopier:

\[
A_0=B_0=(x,y).
\]

Deretter:

- branch A får \(X\);
- branch B får \(S\).

For alle fire mulige states kontrollerer koden at begge branches faktisk startet identisk.

Da er forskjellen mellom branchene etterpå legitimt knyttet til den valgte forskjellen i continuation **innen denne deterministiske representasjonen**.

Dette er den sterke situasjonen hvor software snapshot/fork kan fungere som et kontrafaktisk instrument.

Men selv her må man passe på hva snapshotet faktisk inkluderer:

- Core-state?
- journal?
- Skin?
- sensor?
- ekstern verden?
- nettverkstid?
- kildeversjon?

En snapshot-identitet av bare Core er ikke automatisk fullverdens-identitet.

## 4. Tilfelle B — bare observerbart like noder

To uavhengige noder A og B viser begge \(x=0\).

A får \(S\).

B får \(X\).

Observerer vi for eksempel

\[
(S_A,X_B)=(0,1),
\]

er begge disse skjulte situasjonene for B fortsatt mulige:

\[
B=(0,0),
\]

\[
B=(0,1).
\]

B sitt uutførte \(S\)-svar kan derfor være både 0 og 1.

G12 enumererer alle fire skjulte \((y_A,y_B)\)-kombinasjoner og bekrefter dette eksakt.

Dermed:

\[
\text{samme nåværende observasjon}
\not\Rightarrow
\text{rett til å bruke én node som den andres kontrafaktiske branch}.
\]

## 5. En distribuert populasjon

G12 lager åtte noder.

Alle viser:

\[
x=0.
\]

Fire har skjult \(y=0\).

Fire har skjult \(y=1\).

Under dagens observasjon er alle åtte i samme operative klasse.

Velg fire som skal få \(S\).

Det finnes:

\[
\binom84=70
\]

mulige fire-nodersutvalg.

Alle 70 enumereres.

## 6. Resultat

Av 70 mulige probeutvalg:

- **68** inneholder begge skjulte \(y\)-typer og avslører heterogenitet;
- **2** består av bare én type og ser fullstendig homogene ut.

Fordelingen av observert andel \(S=1\):

| Andel | Antall utvalg |
|---:|---:|
| 0 | 1 |
| 0,25 | 16 |
| 0,50 | 36 |
| 0,75 | 16 |
| 1 | 1 |

Gjennomsnittet over alle like sannsynlige utvalg er eksakt:

\[
0,5,
\]

som er den sanne populasjonsandelen i den konstruerte testen.

Dette viser forskjellen mellom:

- **ubiasert i gjennomsnitt**;
- **garantert riktig i én konkret videreføring**.

Randomisering kan beskytte mot systematisk seleksjon, men gjør ikke én bestemt begrenset prøve allvitende.

## 7. NEG — identitetskorrelert probing

Node-ID 0–3 får i testverdenen \(y=0\).

Node-ID 4–7 får \(y=1\).

Strategien

> «send S til de fire første node-ID-ene»

gir:

\[
(0,0,0,0).
\]

Den kan derfor feilaktig få populasjonen til å se fullstendig homogen ut selv om den er 50/50.

Dette er et konkret moteksempel mot:

> mange noder + flere probes = automatisk kollektiv sannhet.

Hvem som får hvilken probe er en virksom del av eksperimentet.

## 8. Tre forskjellige broer som ikke må blandes

### 8.1 Eksakt representert kopi

Snapshotet inkluderer hele den relevante representerte state-en.

Dette er den sterkeste kontrafaktiske broen i software.

### 8.2 Exchangeability / randomisert sampling

Noder er ikke identiske, men prøvetildelingen gjøres etter en eksplisitt mekanisme som ikke systematisk følger den skjulte forskjellen.

Dette kan gi statistisk identifikasjon under ekstra antakelser.

### 8.3 Observasjonell likhet

Noder ser like ut under det nåværende instrumentet.

Dette alene er **ikke nok**.

G12s hovedsperre er:

\[
\text{observasjonell ekvivalens}
\neq
\text{kontrafaktisk substituerbarhet}.
\]

## 9. GTRCM-konsekvens

«Kollektiv subjektivitet» blir sterkere dersom mange deltakere kan prøve forskjellige relasjoner.

Men kollektivet får ikke en gudsposisjon bare fordi det er mange.

For at A sin erfaring skal brukes som informasjon om B sin uutførte framtid må det finnes en begrunnet bro:

\[
A\leftrightarrow B.
\]

Broen kan være:

- dokumentert kopi;
- fysisk kalibrering;
- randomiseringsdesign;
- etablert regime-ekvivalens;
- en annen testbar symmetri.

Den må selv ha proveniens og falsifikatorer.

Dette passer GTRCM bedre enn å kalle enighet «objektivitet»:

> kollektiv måling er en fysisk organisert relasjon mellom individuerte deltakere, ikke utsikt fra ingen steder.

## 10. Forhold til Falkor R71

Falkor R71 fant en konkret feil i individuasjonsskala:

To NOAA-publikasjoner hadde forskjellige dokumenthash, men de samme 62 overlappende Kp-observasjonene.

Der var:

\[
\text{samme dokument}
\neq
\text{samme måleperiode}.
\]

G12 gir den andre retningen:

\[
\text{samme nåværende observasjon}
\neq
\text{samme kontrafaktiske state}.
\]

Begge er nødvendige for distribuert Core:

- ikke splitt for mye på irrelevant provenance;
- ikke slå sammen for mye på utilstrekkelig observasjonell likhet.

## 11. Forhold til vanlig eksperimentdesign

Dette er ikke ny causal-inference-matematikk.

Randomisering, exchangeability, replisering og manglende kontrafaktiske utfall er klassiske problemer i eksperimentdesign og causal inference.

G12s prosjektspesifikke poeng er arkitektonisk:

> dersom RustWorld skal bruke flere noder som erstatning for G11s reset-orakel, må selve **substitusjonsbroen** være en førsteklasses, kildebevart del av Core.

Ikke bare sensorverdiene.

## 12. Neste implementerbare RustWorld-regel

En framtidig inquiry bør ikke bare inneholde:

- probe;
- recipient;
- cost;
- source.

Den bør også angi hvilken kontrafaktisk rolle resultatet får lov til å spille:

- \`EXACT_FORK_OF=<snapshot-hash>\`;
- \`RANDOMIZED_MEMBER_OF=<cohort-id>\`;
- \`CALIBRATED_ANALOG_OF=<relation-id>\`;
- \`NO_COUNTERFACTUAL_SUBSTITUTION\`.

Core må kunne nekte å bruke en node som kontroll for en annen hvis denne pilen mangler.

Da blir «bevar pilene» også eksperimentdesign.

## 13. Neste spørsmål

G12 bruker fortsatt en ekstern analytiker til å definere cohort og snapshot-identitet.

Neste vanskelige steg er:

> Kan Core selv lære **hvilke noder som er gode analoger for hvilke probes**, og korrigere denne analogirelasjonen når tidligere «like» noder senere divergerer?

Det ville gjøre selve substitusjonsbroen lærbar.

Men G12 sier hva som må stå igjen som NEG:

> likhet på dagens observasjon er aldri alene nok.

**Bevar pilene.**
