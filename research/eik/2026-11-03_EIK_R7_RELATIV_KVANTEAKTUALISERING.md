# Eik R7 — relasjonell kvanteaktualisering versus fysisk lovseleksjon
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** REP / DER-known / DEM / OPEN. Standard kvanteteori er antatt. Ingen tolkningsretning opphøyes til GTRCM-GEN.

## 1. To problemer som ikke lenger bør blandes

Etter Eik R1–R6 er det nødvendig å skille:

### A. Lovseleksjon
Hvorfor har virkeligheten akkurat den dynamiske respons-/mikroloven den har, når P0–P11 og mange symmetri-/reversibilitetskrav tillater flere fysisk ulike lover?

Dette er fortsatt et ekte OPEN GEN-problem.

### B. Kvanteutfallsseleksjon
Må en fundamental teori i tillegg velge **én global klassisk gren** etter hver målelignende interaksjon?

Det følger ikke automatisk. Standard unitær kvantemekanikk kan produsere perfekte fysiske record-korrelasjoner uten en separat kollapsoperator.

Dette betyr ikke at kollaps er falsk. Det betyr at «global branch selector» ikke kan tas som et ufravikelig GTRCM-krav før det er vist at en slik ekstra fysisk hendelse trengs empirisk.

---

## 2. Eksakt reversibel målekobling

Fil:
`experiments/eik/reversible_relative_quantum_measurement.py`

Anta standard qubit-QM, Born og unitær CNOT fra kilde til apparat.

Initialt:

    source = |+>
    apparatus = |0>.

Tetthetsmatrisen `|+0><+0|` kan skrives med bare eksakte rasjonale elementer.

CNOT gir

    |+>|0>
      ->
    (|00>+|11>)/sqrt(2).

Eksakt kontroll:

- global purity før = 1;
- global purity etter = 1;
- redusert kilde = I/2;
- redusert apparat = I/2;
- betinget på apparat-record 0 er kilden eksakt |0>;
- betinget på apparat-record 1 er kilden eksakt |1>;
- `P(source record = apparatus record)=1`;
- samme CNOT én gang til rekonstruerer eksakt den opprinnelige globale tilstanden.

Greg: PASS.

## 3. GTRCM-lesning som kandidat, ikke fasit

P6 sier at observasjon og reaksjon skal behandles som samme virksomme relasjonering. Den unitære målekoblingen passer dette bedre enn en modell med:

    system endres
      ->
    ekstern observatør leser
      ->
    separat metafysisk collapse.

En mulig GTRCM-lesning er derfor:

> JA-hendelsen er at en ny fysisk korrelasjonsstruktur blir virksom mellom kilde og apparat.

Da trenger ikke den globale teorien samtidig postuleres å ha valgt én klassisk record som «den eneste objektivt virkelige».

For record-sektor 0 er kildeverdien 0 virksom relativt til record 0; for record-sektor 1 er kildeverdien 1 virksom relativt til record 1. Ingen av disse relative påstandene krever at en ekstern analytiker står utenfor den globale tilstanden.

Dette ligner kjent Relational QM / Everett-relative-state-tenkning, men GTRCM skal ikke arve deres metafysikk ukritisk.

Ekstern kontroll:
- https://plato.stanford.edu/entries/qm-relational/
- https://plato.stanford.edu/entries/qm-everett/

Det finnes også publisert kritikk av relative-fact-varianter, blant annet Lawrence, Markiewicz & Zukowski 2022, arXiv:2208.11793. Derfor brukes analogien som testmotstand, ikke autoritet.

## 4. R2s transient-individuasjon blir viktig igjen

I den isolerte modellen kan CNOT reverseres. Dermed kan record-individuasjonen være:

- fysisk virksom under et intervall;
- perfekt korrelert;
- senere helt rekombinert.

Dette er kvanteanalogen til R2s klassiske transiente sensorrespons.

Så:
- «et record eksisterte virksomt» impliserer ikke «det må finnes for alltid»;
- «måling skjedde» impliserer ikke fundamental irreversibilitet;
- robust makroskopisk record krever miljø/proveniens/dekoherens og fysisk tilgang.

## 5. Hva Born-problemet blir

No-collapse/relative record løser ikke sannsynlighetsproblemet.

I eksemplet er 1/2-vektene allerede Born-vekter fordi standard QM ble antatt.

R6 viste bare:

> dersom et symmetrisk prep har en stokastisk ekvivariant aktualiseringslov støttet på én transitive orbit, blir vektene uniforme.

Det gir 1/N i helt symmetriske tilfeller, men ikke generell `|a_i|^2`.

GTRCM må fortsatt generere eller betinget rekonstruere:
- strong-positive response;
- kompleks komposisjon;
- riktig additivitet;
- Born-vekter eller en empirisk alternativ statistikk.

## 6. Revidert P9-spørsmål

P9, `ikke-NEI != JA`, skal ikke automatisk oversettes til:

    mange kvanteamplituder
       ->
    en ekstra fundamental tilfeldig branch-select-event.

En svakere og mer fysisk formulering er:

> JA krever en faktisk virksom relasjonell konsekvens, ikke bare analytisk mulighet.

I en unitær måling er den nye entanglement-/record-strukturen en faktisk konsekvens. Om teorien i tillegg trenger et ontisk single-outcome-kollapsledd er et separat empirisk spørsmål.

## 7. Det som fortsatt er ufravikelig OPEN

Dette mildner **kvanteutfallsproblemet**, ikke **mikrolovproblemet**.

Selje/Neo/Eik R5 viser fortsatt at flere reversible/symmetriske dynamiske regler kan oppfylle samme strukturelle krav og gi forskjellige framtidige operative repertoarer.

Vi trenger fortsatt en generativ fysisk lov eller et dypere prinsipp som bestemmer den faktiske dynamiske responsstrukturen.

**Bevar pilene.**
