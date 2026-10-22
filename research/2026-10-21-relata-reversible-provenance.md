# GTRCM: Operativ sammenslåing er ikke fullstendig historieutslettelse

**21. oktober 2026. Status REP / DER / NEG / OPEN.** Tillegg til [trygg sammenslåing og sikker prøving](2026-10-21-relata-safe-probes.md). Resultatet er betinget av **injektiv fullstendig dynamikk**; ingen fysisk reversibilitetslov er utledet fra P0/D0.

## Problem

I femtilstandsautomaten fra hovednotatet gjelder A —00→ S og B —00→ S, mens A≠B. Den valgte makrodynamikken er mange-til-én. Det er dermed korrekt å si at de to starttilstandene blir samme **operative makrotilstand**. Det er ikke bevist at forskjellen er fjernet fra hele den fysiske organiseringen.

## Et minimalt injektivitetsbevis

Anta k ulike fullstendige starttilstander (x_i,e₀) med kjent, felles miljøstart e₀ og en injektiv samlet transformasjon F. Anta at alle får samme makrosluttilstand S. Da er

    F(x_i,e₀)=(S,e_i).

Hvis e_i=e_j for forskjellige i,j, får F to forskjellige input med samme output. Det strider mot injektivitet. Derfor må e_i være parvis forskjellige: |E_slutt|≥k. Ved fast binær koding trengs minst ceil(log₂(k)) biter i de øvrige operative frihetsgradene.

For k=2 og lik sannsynlighet er initialhistorien X₀ én bit. Hvis begge makroforløp ender i samme S, men samlet dynamikk er injektiv og E₀ er fast, må den ytterligere sluttilstanden angi X₀ entydig: H(X₀|E₂,X₂)=0 og I(X₀;E₂|X₂)=1 bit.

Ingen påstand om subjektiv erfaring eller entropiproduksjon følger fra dette alene.

## Konkret reversibel fullføring

Ta seks fullstendige tilstander (x,e) med x∈{A,B,S} og e∈{0,1}. Bygg permutasjonen som bytter (A,0) med (S,0), bytter (B,0) med (S,1), og lar de to gjenværende tilstandene være uendret. Da

    F(A,0)=(S,0)
    F(B,0)=(S,1).

F er en bijeksjon og en involusjon, F²=id. Den gjør samme effektive sammenslåing A/B→S men bevarer opprinnelsesforskjellen i e. Dette er en **endepunktsfullføring**, ikke en demonstrasjon av at hvert enkelt steg i en fysisk 00-prosess følger denne permutasjonen.

Kjør [reversible_lift.py](../experiments/relata_safe_probes/reversible_lift.py) for en eksplisitt kontroll av alle seks tilfellene.

## Konsekvenser og negative resultater

- **DER, betinget:** Hvis fullstendig videreføring er injektiv, kan effektiv makrosynkronisering ikke eliminere forskjellen fra alle samlede frihetsgrader.
- **NEG:** Trygg sammenslåing i en minimalautomat innebærer ikke global fysisk historieutslettelse.
- **NEG:** Verken en slik injektivitetsforutsetning, fysisk global reversibilitet, en miljøbit eller termodynamisk Landauer-kostnad er utledet av GTRCMs ontologi.
- **OPEN:** Hvilke fysiske operative regimer er reversible, og hvilke historiske spor er tilgjengelige for senere prøver?
- **OPEN:** Kan proveniens etableres gjennom aktuelle relasjonelle spor uten å opphøye en valgt fullstendig tilstandsrepresentasjon til ontologi?

Bevar pilene: Flere historisk forskjellige realiseringer kan produsere én felles nåværende *makroklasse*, mens deres opprinnelse fortsatt kan være relevant i en bredere relasjoneringsbeskrivelse.
