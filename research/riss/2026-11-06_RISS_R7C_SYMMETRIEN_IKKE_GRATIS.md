# Riss R7c — En faktisk metodekorreksjon: «samme symmetri» var for svakt prøvd

Dato: 2026-11-06. Kildevei Martin GTRCM P1a/P6/P9/P11 → Egil R51–R58/R77–R81 og Kime R73 → Riss R6 → R7 → R7c. **Status:** REP / DER-known / DEM / NEG / OPEN. Bevar pilene og originale R7-spor uendret.

## 1. Hva R7 sa for sterkt

R7 viste modell A `a=b=1` og modell B `a=3/4, b=3/2`, begge med en D4-symmetri. Det er riktig at begge **inneholder** D4. Men A har en større **full** automorfigruppe S4 (24 permutasjoner), fordi alle tre utgående rater fra hver posisjon er like. B har nøyaktig D4 (8 permutasjoner). Derfor var det for sterkt å si at de hadde *alle* symmetriene felles. Dette forandrer ikke den opprinnelige no-go-satsen «fast D4 som pålagt minimum + likevekt + aktivitet er utilstrekkelig», men det svekker en fristende sterkere påstand om at den **fullstendige** symmetrien var identisk.

## 2. Nytt eksakt par: samme FULLSTENDIGE symmetrigruppe

På samme valgte fire-respons Markov-representasjon med Q(i,i±1)=a og Q(i,i+2)=b, sammenlign:

| REP | a | b | totalt exit-rate | p(motsatt) | full Aut(Q) | EP ved stasjonaritet |
|---|---:|---:|---:|---:|---|---:|
| A (revidert) | 1/2 | 2 | 3 | 2/3 | D4, 8 | 0 |
| B (uendret) | 3/4 | 3/2 | 3 | 1/2 | D4, 8 | 0 |

Begge har identisk positiv, komplett støtte; lik uniform stasjonær sannsynlighet; detaljbalanse; null stasjonær entropiproduksjon; nøyaktig lik total telleprosess Poisson(3t), og **eksakt samme fullstendige automorfigruppe D4**. Alle 24 permutasjoner ble prøvd mot alle 16 matriseelementene. Ingen ekstra skjult symmetri skiller dem.

Likevel er neste-event-type-fordelingen forskjellig. Paritetssannsynligheten etter en halv valgt tidsenhet er henholdsvis `0.316060279414` og `0.388434919926`, altså forskjellig ved en ny faktisk tilgjengelig prøve. Slik er lovseleksjonen fortsatt underbestemt etter strengere symmetrikontroll.

## 3. Viktig ny GTRCM-konsekvens: tilgangssymmetri er ikke lovsymmetri

Se først bare på kvalitative tillatte forbindelser, dvs. hvilke Q(i,j) som er >0. Da er den komplette støttemengden en firepunkts komplett graf. Dens automorfigruppe er **S4 med 24 elementer**: alle par fremstår som like hvis tilgjengelighet er den eneste målte egenskapen.

Se deretter på den faktisk modellerte dynamikken Q med a≠b. Fullstendig symmetri av den kvantitative virkningen er bare **D4 med 8 elementer**. De seks uordnede responsparene deler seg i to operative raterelaterte orbits, med 4 nabo-par og 2 motsatt-par. Fra support alene ser analytikeren bare én orbit med seks par.

**Ny NEG:** Å bruke grafens største symmetrigruppe som lovkrav ville påtvinge S4 og dermed a=b. Da ville man få en *unik* lov innen denne toparametriske modellen, men bare ved å gjøre manglende kvantitativ avlesning til en ontologisk likhet. Det er den eksakte faren i GTRCM: `ikke-NEI ≠ JA`, og «kan ikke skille med denne proben» er ikke «fysisk samme virksomhet».

Denne kildekritikken kan brukes på andre modellfamilier: utled først hvilke transformasjoner som faktisk bevarer hele virkningsrepertoaret, ikke bare et nettverkstegnet utsnitt. Det finnes fortsatt ingen GEN av det riktige repertoaret fra P0/P1a.

## 4. Instrumentbakvirkningen overlever denne korreksjonen

Kilde A(revidert)=(1/2,2) og instrumentkobling (2,1/2) gir målt (1,1). Kilde B=(3/4,3/2) og instrumentkobling (4/3,2/3) gir også målt (1,1). Dermed gjelder R7b-ikkeidentifiserbarheten også når de **uinstrumenterte** kildehypotesene har identisk full symmetrigruppe. Sammenlign bare etter faktisk kilde- og instrumentkalibrering.

## 5. Kjøring og bevisstatus

Komplett skript `experiments/riss/riss_r7c_full_symmetry_check.py`; 30 navngitte assert-kontroller **PASS**, utført lokalt 2026-11-06. SHA-256 av kjørt kilde: `775b795bf51e44dcb044e7fa7f11ed1730271c8f8557d8dd350733943736377d`. Logg bevart separat.

**STATUS:** Dette er et sterkere matematisk moteksempel og en metodekorreksjon av R7, ikke en ny fysisk naturlov. Det operative identifikasjonsprogrammet står: årsak-/kildespor, kalibrert eventtype, kilde/instrument-skille, og ekstra faktisk tilgjengelige, korrekt sammenlignede konsekvenser. Full kvantitativ GTRCM-videreføringslov er OPEN.