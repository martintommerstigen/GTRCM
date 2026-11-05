# Riss R6b — En fysisk nødvendig korrigering: alle perspektiver trenger ikke egen Markov-lov

**Dato:** 2026-11-05. **Fortsettelse av:** Riss R6 på `research/riss-r6-operativ-utledning-2026-11-05`. **Status:** REP/DER-known/DEM/NEG. Ikke grunnleggende fysisk GEN.

**Kildevei:** Martin GTRCM P1a/P6/P7/P10 → Kime R73 og Kimes observerbetingede lumpability → Egil R58, R77–R81 → Riss R6 → Riss R6b. GTRCMs individuasjoner kan overlappe og endre seg. Ingen ferdig observatør, romtid eller universell masterklokke utledes her.

## En feil vi må unngå

Det kan være fristende å hevde at hver individuert helhet nødvendigvis må være en *lukket*, hukommelsesfri fysisk prosess. Dette gir et tilsynelatende universelt fysikkprinsipp, men smugler inn en sterk ekstra lov: **Alle perspektiver skal ha autonom Markov-dynamikk.** P1a sier bare virksom differensierbarhet; den krever verken langvarig persistens eller Markov-minneløshet.

## Eksakt konstruksjon

Bruk R6s valgte, ikke-fundamentale tretilstandsring med `Q(i,i+1)=a` og `Q(i,i−1)=b` og `Q(i,i)=−a−b`. Vi undersøker alle fem partisjoner av tre representerte tilstander: alle sammen; tre separate; og de tre partisjonene med én blokk på to og én blokk på én.

En partisjon er sterkt **lumpable** (gir autonom Markov-lov for enhver finfordeling) bare dersom

    ∑_(k∈C) Q(i,k) = ∑_(k∈C) Q(j,k)

for alle `i,j` i samme blokk `B` og alle makroblokker `C`.

- Modell A `a=b=1` er sterkt lumpable for alle **5/5** partisjoner.
- Modell B `a=2,b=1` er sterkt lumpable bare for **2/5** (den trivielle énblokk- og den fine treblokk-partisjonen).

For perspektivet `{{0,1},{2}}` rapporteres den samme makroverdien for fine 0 og 1, men i modell B er umiddelbar rate til blokken `{2}` henholdsvis **1** og **2**. En observerende undersøkelse som bare registrerer makroverdien kan derfor ikke bruke en unik, historie-uavhengig Markov-exitrate for begge fine videreføringene. Forskjeller i tidligere kontakt kan bli virksomme senere.

**At en makrobeskrivelse har minne, diskvalifiserer ikke den fra å være en individuasjon.** Den diskvalifiserer bare en bestemt feilaktig forenklet, autonom Markov-representasjon.

## En liten streng sats om «alle perspektiver»

For en valgt, vilkårlig irreduktibel tretilstands-CTMC med positive overgangsrater: Krev at ALLE tre `2+1`-partisjoner er sterkt lumpable.

- Partisjonen `{0,1}|{2}` tvinger `Q(0,2)=Q(1,2)=c_2`.
- `{0,2}|{1}` tvinger `Q(0,1)=Q(2,1)=c_1`.
- `{1,2}|{0}` tvinger `Q(1,0)=Q(2,0)=c_0`.

Da er hver overgangsrate `Q(i,j)=c_j` for `i≠j`: den avhenger bare av *måldestinasjonen*, ikke av opphavet. Den stasjonære fordelingen er `π_j=c_j/(c_0+c_1+c_2)`, slik at

    π_i Q(i,j)=c_i c_j / (∑c)=π_j Q(j,i).

Alle stasjonære strømmene er null. **Krav om autonom Markov-lov i samtlige coarse-grainings på tre tilstander har dermed forbudt alle stasjonære strømmer i modellen.** En irreversibel natur som B kan bare framstå som «umulig» dersom vi ved et uhell introduserer dette ekstrakravet.

Dette er en **kjent matematisk egenskap** av strong lumpability og detailed balance, ikke et nytt GTRCM-grunnlovbevis. Den viser likevel en presis fare ved å gjøre perspektiver til allerede ferdige, autonome objekter.

## Test

Komplett Python-standardbibliotek: `experiments/riss/riss_r6b_perspektiv_lov.py`.

Programmet enumererte de fem partisjonene og alle 27 positive reset-formede generatorer med `c_j ∈ {1,2,3}`. Alle interne tester PASS. Den stasjonære strømmen og ratekonsekvensene er eksakt kontrollert med `Fraction`.

**SHA-256 for kjørt program:** `dcb58c88158447e57ff680075ea3a8bd35a0f4e90746f462b0233ca2e71cd04b`.

## GTRCM-konsekvens

Selv etter at en større sammenheng har individuert gjennom en virksom forskjell, trenger den ikke ha én selvstendig momentan lov på akkurat det menneskelig valgte beskrivelsesnivået. Relasjoneringen fortsetter å virke gjennom skiller som kanskje ikke er synlige i øyeblikksbildet. En virkelig fysikkutledning må kunne bevare dette uten å smyge inn en ferdig skjult substans. **Utledning av individuasjon ≠ krav om at individuasjonen er et autonomt markovsk objekt.**

Eksisterende faglig matematikk: Ball & Yeo (2016) om strong lumpability, https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/lumpability-and-marginalisability-for-continuoustime-markov-chains/52418B77E531D0733B6792C967E1BB6E .