# Andreas G29 — Channel dependency gauge: «uavhengig kilde» må være en testbar dependency-geometri

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g29-channel-dependency-gauge-2026-11-04`  
**Forelder:** Andreas G28.  
**Status:** DER / DEM / NEG. Binær source-dependency modell; ikke generell sensor reliability og ikke naturfysisk GEN.

## 1. Fra flere URL-er til faktisk dependency

G28 viste at flere channels kan oppdage et lokalt budget-brudd, men common-mode channels kan være enige om samme gale relational drift, og majority flytter bare feilbudsjettet opp ett nivå.

G29 spør derfor:

> Hvilke feilkomponenter kan faktisk påvirke hvilke channels?

Dette representeres eksplisitt i en binær dependency-matrise.

## 2. Modell

La det finnes m channels og k error-generating components. Dependency-matrisen er

A in F2^(m x k).

A_cj = 1 betyr at component j kan flippe channel c.

For én temporal relation-bit:

y = q * 1_m XOR A f.

Her er q in {0,1} ukjent fysisk relational change, og f in F2^k component-fault pattern.

## 3. Den nye gauge-friheten

Siden q er ukjent, er channel-effect v og v XOR 1_m observasjonelt ekvivalente: den ene kan tolkes som den andre dersom q globalt flippes.

Dermed lever fault-diagnosen i quotient:

F2^m / span{1_m}.

Dette er source-dependency-versjonen av tidligere source-truth gauge.

## 4. Common-mode fault kan være physical-change gauge

Hvis én component påvirker alle channels, A_j = 1_m, får vi

q*1_m XOR A_j = (q XOR 1)*1_m.

Ingen cross-channel sammenligning kan skille all-channel component fault fra ekte fysisk q-flip.

Dette ble kontrollert eksplisitt for 2, 3, 4 og 5 channels.

## 5. Quotient fault distance

Definer d_Q(A) som minste antall component faults i et nonzero pattern f slik at A f er all-zero eller all-one. Hvis ingen slikt nonzero f finnes, settes d_Q = infinity.

Da følger den samme coding-distance-strukturen som tidligere, men nå på source-dependency-laget:

detect all component faults of weight <= t iff d_Q > t

og

uniquely correct/localize all component faults of weight <= t iff d_Q > 2t.

## 6. t=1-kriteriet

For én mulig component fault må hver dependency-column være ikke-konstant: verken all-zero eller all-one. All-zero betyr at componenten ikke påvirker noen observable channel; all-one er physical-change gauge.

For lokalisering må columns i tillegg være forskjellige modulo complement. Hvis A_i = A_j eller A_i = A_j XOR 1_m, er de to component faults samme observable quotient-signature.

## 7. To channels: skarpt no-go

For m=2 finnes bare to nonconstant columns: 01 og 10. De er complements og har samme eneste nonzero quotient-signature.

Dermed kan to channels oppdage at noe er forskjellig, men kan ikke lokalisere mellom to forskjellige detectable single-component fault paths uten ekstra asymmetri.

## 8. Tre channels: tre viktige eksempler

### Tre single-channel components

Columns: 001, 010, 100.

Hver single fault detekteres og lokaliseres. Men 001 XOR 010 XOR 100 = 111.

Tre samtidige ellers disjunkte faults blir dermed global-gauge-ekvivalente med en fysisk q-flip. Resultatet er d_Q = 3.

Dette var en faktisk korreksjon under arbeidet: første hypotese var d_Q = infinity; eksakt enumerering viste den sammensatte common-mode-kanalen.

### Complement pair

Columns 011 og 100. Begge single faults er detectable, men columns er complements. Component fault kan derfor ikke lokaliseres. d_Q = 2.

### Explicit common-mode component

Column 111. Single fault er allerede gauge. d_Q = 1. Den kan ikke oppdages som source fault fra cross-channel-data alene.

## 9. Duplicated path NEG

En dependency-column 0011 dupliseres som to navngitte paths. Signaturen er fortsatt den samme. Dette gir ingen ny one-fault localization.

Flere navn/endpoints innebærer derfor ikke flere operative source distinctions.

## 10. Uttømmende kontroll

Eksakt fil:

`experiments/gaia_self_influence/andreas_2026_11_04/g29_channel_dependency_gauge.py`

Alle binary matrices for channels m=2,3,4 og components k=1,2,3,4 ble enumerert.

Shape counts:

- (2,1): 4
- (2,2): 16
- (2,3): 64
- (2,4): 256
- (3,1): 8
- (3,2): 64
- (3,3): 512
- (3,4): 4096
- (4,1): 16
- (4,2): 256
- (4,3): 4096
- (4,4): 65 536

Totalt: 74 924 dependency-matriser.

For t=1,2 ble 149 848 detect/correct-kontroller kjørt.

Endelig Greg-run:

- dependency matrices: **74 924 PASS**
- budget t=1,2 detect/correct checks: **149 848 PASS**
- two-channel localization no-go PASS
- three-channel examples PASS
- common-mode/physical-change gauge PASS
- duplicated dependency path NEG PASS.

## 11. To korreksjoner som ble bevart

Første kontrolltall var skrevet som 70 308. Alle matematiske assert før totalsummen hadde passert; korrekt sum er 74 924.

Andre antakelse var at columns 001/010/100 hadde uendelig quotient-distance. Enumereringen viste d_Q=3 fordi alle tre samtidig gir 111. Teorien ble korrigert til det eksakte composite-common-mode-resultatet.

## 12. GTRCM-konsekvens

Source independence er ikke en bool som bør lagres som `independent=true`.

Det er minst en relasjon:

channel <- error-generating components.

Og siden den sanne fysiske q selv er ukjent må denne relasjonen kvotienteres med global-channel gauge.

Relevant spørsmål blir:

> Hvilke component-fault patterns kan skape samme observable channel-difference som en annen faultfortelling eller som ekte fysisk endring?

## 13. NOAA/GFZ-konsekvens

G28 fant at NOAA SWPC near-real-time Kp og GFZ official Kp er forskjellige operative produkter. G29 viser hvorfor dette ikke er nok til å kalle dem independent.

Vi trenger dependency-piler som kan inneholde hvilke observatorier som overlapper, hvilke upstream transportlag som deles, hvilke estimator-algoritmer som er forskjellige, hvilke calibration/provenance-trinn som er felles, og hvilke common-mode physical disturbances begge selvfølgelig skal måle.

Uten dette er «to sources» bare en representasjonslabel.

## 14. RustWorld-kontrakt

Neste modul bør representere `ChannelDependencyModel` med channel IDs, component IDs, component→channel incidence, quotient fault signatures, explicit component-fault budget, detect/localize rights og common-mode/gauge patterns.

Dependency-kantene skal ikke hevdes sanne av seg selv. De må ha egen provenance.

## 15. Åpen regress

Selv en perfekt dependency-matrise flytter spørsmålet: hvor kom dependency-kantene fra?

Det er samme rekursive GTRCM-struktur:

source trust -> source dependency -> provenance for dependency -> ...

Closure kommer når den aktuelle inquiry ikke trenger en finere skala for å skille de operative alternativene, ikke når en endelig objektiv kilde er funnet.

**Bevar source-pilene; common-mode kan være en kombinasjon, ikke bare en delt boks.**