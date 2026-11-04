# Eik R67 — kollektiv subjektivitet som kontekstuell gluing, ikke global faktatabell
**Dato:** 2026-11-04  
**Status:** SRC / REP / DER-known / NEG / OPEN. Ingen ny contextuality-matematikk hevdes.  
**Regel:** Bevar pilene.

## 0. Proveniens

Denne formuleringen bygger eksplisitt på et eldre GTRCM-spor som ble hentet fra autorisert Library:

`KONTEKSTUELL_LOVSELEKSJON.md`, 31.10.2026.

Det sporet viste i GF(2)-ringer:

- lokale krav `x_(i-1) XOR x_i=1`;
- enhver lokal constraint og enhver samling med én constraint fjernet er realiserbar;
- odd n: ingen global assignment finnes;
- even n: to globale assignments finnes;
- global bitflip-symmetry bytter de to even-n løsningene;
- ingen deterministisk entydig symmetry-preserving selector kan velge én av dem;
- minimering av konflikt gir fortsatt degenerasjon;
- en Gibbs-vekt er ekstra sannsynlighetsregel, ikke utledet fysikk.

Sporet avsluttet med å foreslå å undersøke om probability kan følge av operativ komposisjon fremfor å velges som Gibbs/Born på forhånd.

**Pil:**
Martin/GTRCM tidligere contextual-selection-spor
-> R58 refinement/Born-arbeid
-> R66 relative record individuation
-> R67 syntese.

Eik hevder ikke prioritet på odd-cycle/contextuality-resultatet.

---

## 1. R66 endrer hva «faktum» betyr i et kvantregime

R66, standard unitær qubit measurement:

    |+>|R_ready>
      --CNOT-->
    (|0>|R0> + |1>|R1>)/sqrt(2).

Global state:
- purity = 1;
- ingen collapse satt inn.

Relative record facts:
- conditional on R0: S0 med probability 1;
- conditional on R1: S1 med probability 1.

Record sectors er ortogonale.

Samtidig kan CNOT reverseres eksakt og slette den lokale record-individuasjonen.

DER innen ASSUMED QM:

> «S=0 for R0» og «S=1 for R1» er operative relationelle facts uten at det følger én global collapse-fact som velger bare én sector i den unitære representasjonen.

Dette er ikke bevis for Everett eller fenomenal branching.

---

## 2. Feilen: globalisere lokale facts gratis

Anta context-indexed physical closures:

    C_alpha, C_beta, ...

og lokale record-facts

    f_alpha in F(C_alpha)
    f_beta  in F(C_beta).

En påstand om én global classical fact assignment

    f_global

som restrikterer til alle lokale facts er **ekstra struktur**.

Den er gyldig bare dersom gluing faktisk finnes.

Odd-ring-resultatet er et finite bevis på at:

    all local overlaps can be individually meaningful
    DOES NOT IMPLY
    one context-independent global section.

Dette er kjent contextuality/gluing mathematics.

GTRCM-konsekvens:

> P11 bør også brukes på globalisering. Hvis ingen fysisk sammenlignings-/gluing-prosess kan realisere den påståtte globale assignmenten, har vi ikke rett til å gjøre den til et ekstra fysisk «objekt» bare fordi menneskelig grammatikk vil ha én sannhetstabell.

---

## 3. Kollektiv subjektivitet, revidert

R48 ga en klassisk positiv case:
flere fysisk forskjellige perspectives kan sammen separere fine states.

R49 ga common-mode NEG:
flere rapporter kan dele samme fysiske blindspot.

R50 ga quantum tomography:
incompatible contexts kan sammen rekonstruere en predictive density operator uten samtidig hidden value assignment.

R67 samler dette:

**Kollektiv subjektivitet er ikke:**

    flertall av observatører
    + enighet
    = objektiv sannhet.

Det er heller ikke:

    alle context-facts
    -> automatisk én global classical fact table.

En mer presis REP er:

1. hver individuasjon/context har sitt fysisk realiserte response space;
2. faktiske comparison channels definerer hvilke overlaps som kan testes;
3. compatible facts skal agree på faktisk sammenlignbare overlaps;
4. en global section er et DER-resultat når den finnes, ikke et ontologisk postulat;
5. dersom ingen global section finnes, må teorien beholde context-indexing fremfor å produsere en fiktiv contradiction ved å lime alt sammen.

---

## 4. Ekstern kvantemotstand

### Frauchiger–Renner
Frauchiger & Renner, Nature Communications 9,3711 (2018),
DOI 10.1038/s41467-018-05739-8.

De viser et extended Wigner-friend-oppsett hvor tre assumptions kalt Q, C og S ikke kan holdes samtidig i deres framework:
- universal quantum certainty reasoning;
- cross-agent consistency;
- single observed outcome.

Tolkningen av theorem er omstridt; det finnes publiserte kritikker og alternative komplette beskrivelser.

R67 bruker derfor ikke FR som «bevis for GTRCM».

Det brukes som motstand mot naiv global stitching av agent-relative claims.

### Local Friendliness
Bong et al., Nature Physics 16,1199–1205 (2020),
*“A strong no-go theorem on the Wigner’s friend paradox”*.

Under deres assumptions må minst én av:
- No-Superdeterminism;
- Locality;
- Absoluteness of Observed Events

forkastes dersom observer-scale quantum evolution er kontrollerbar.

Dette er særlig relevant for GTRCM fordi «absoluteness of observed events» er nettopp det GTRCM ikke bør smugle inn når observatør/record selv er del av dynamikken.

---

## 5. Comparison er selv fysikk

To context-facts blir ikke kollektivt sammenlignet av en guddommelig metadata-join.

En comparison krever en ny fysisk interaction:

    C_alpha + C_beta + comparator
      -> C_new.

Dermed kan comparison:
- endre records;
- åpne nye probes;
- ødelegge gammel closure;
- gjøre tidligere hidden provenance virksom;
- eller vise at to lokale descriptions ikke hadde en joint classical refinement.

Dette følger direkte av P6:

    observation == reaction/interaktion,

ikke «les en ferdig verdi utenfra».

Dermed er cross-perspective consistency et dynamisk eksperiment, ikke et skrivebordsaksiom.

---

## 6. Global section når den finnes

R48 viser den enkle positive siden.

Hvis context maps

    q_i : X -> Y_i

har exact local dynamics og joint map

    Q=(q_1,...,q_n)

er injective, kan local facts/laws sammen bestemme fine structure i den valgte REP.

Det er et gyldig gluing-tilfelle.

Men R49 viser at hidden common-mode state kan gjøre Q non-injective selv ved mange reports.

Og contextual odd rings viser at en global assignment i noen structures ikke eksisterer i det hele tatt.

Altså må GTRCM skille:

    global section exists but is not identified
    global section identified by physical comparisons
    no global section exists in the chosen representation.

Disse er tre forskjellige fysiske/matematiske situasjoner.

---

## 7. Hva dette gjør med «det finnes ikke objektivitet»

Martins formulering:

    «Det finnes ikke objektivitet. Kun kollektiv subjektivitet.»

kan nå gis en strengere fysisk lesning uten å bli epistemisk relativisme:

- ingen privilegert ekstern observer antas;
- hvert perspektiv er fysisk;
- cross-perspective claims må bygges gjennom faktiske interactions;
- invariants er det som overlever slike interactions/comparisons;
- global facts er DER når gluing lykkes;
- manglende global section betyr ikke «alt er like sant», men at context-independent assignment ikke er en gyldig fysisk representasjon for akkurat disse facts.

Sannhet blir dermed ikke voting.

Den blir **motstandsdyktighet under kildekorrigerbar fysisk sammenligning**.

---

## 8. Nytt mål for måleproblemet

R66 + R67 gjør spørsmålet skarpere.

Ikke:

    «Hvilken branch er den objektivt virkelige?»

først.

Men:

1. hvilke record-sektorer er faktisk individuert?
2. hvilke later operations kan skille/reversere dem?
3. hvilke context-facts kan fysisk sammenlignes uten å ødelegge records?
4. når finnes en joint/global section?
5. når finnes den ikke?
6. hva betyr JA relativt til en closure versus for hele represented process?

En eventuell single-global-outcome completion må komme som ny fysikk/GEN, ikke som grammatisk krav.

---

## 9. Neste eksperiment

Den neste konkrete testen skal gjøre comparator selv fysisk:

> Ta to context-indexed records som hver er exact lokalt. Legg til en reversibel comparison-interaction. Mål om comparison kan gjøre begge facts samtidig tilgjengelige, eller om tilgang til cross-context interference nødvendigvis endrer/sletter minst én record.

Dette må skilles fra:
- passiv logging av to allerede compatible classical records;
- aktiv measurement av incompatible quantum records;
- analytikerens post-hoc joint table.

Hvis comparison krever fysisk record-erasure/backreaction, har vi en direkte GTRCM-modell av hvorfor global stitching ikke er gratis.

**Bevar pilene.**
