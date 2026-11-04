# Andreas G28 — Flere continuity-kanaler: ny fysisk asymmetri eller bare common-mode duplisering?

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g28-multichannel-common-mode-2026-11-04`  
**Forelder:** Andreas G26.  
**Status:** REP / DER / DEM / NEG. Finitt K4 multi-channel auditmodell; ikke generell sensorfusjon eller naturfysisk GEN.

## 1. Hvorfor G28

G27 kan spørre autonomt og kan markere at en unik conclusion er feilbudsjett-sensitiv.

Men i G18/G19/G26 finnes en hard grense:

> Full K4 pair-data kan være identisk mellom en one-error-historie og en two-error-historie.

Mer analyse av samme report-set skaper ikke ny fysisk tilgang.

Roger R47 formulerer samme lovutvelgelsesproblem fra en annen side:

> Flere kompatible lover krever faktisk tilgjengelige, uavhengige forberedelser/probes for å bli operative skiller.

G28 spør derfor:

> Hva får vi av en **annen continuity-kanal** som måler samme relational drift?

## 2. Modellen

Alle kanaler deler samme sanne K4 relational drift:

[
q.
]

Kanal (f) observerer:

[
y_f=qoplus e_f.
]

Hver kanal dekodes under deklarert:

[
t_fle1.
]

Forskjellen mellom kanalene ligger bare i deres error vectors (e_f).

Dermed blir «uavhengig kanal» ikke et navn.

Det må bety at de faktisk har en forskjellig feilrelasjon eller et begrunnet probabilistisk uavhengighetspremiss.

## 3. Én kanal bryter budsjettet, én holder det

Kanal A:

- nøyaktig to dårlige K4-audits.

Kanal B:

- 0 eller 1 dårlig audit.

Alle:

[
8	imes15	imes7
=
840
]

verdener enumereres.

B-kanalen gir i alle 840:

[
Q_1(y_B)={q}.
]

A-kanalen gir:

- wrong unique: **672**
- contradiction: **168**

Intersection:

[
Q_1(y_A)cap Q_1(y_B)
]

er tom i:

[
840/840.
]

Dermed kan en genuinely differently-erroring channel gjøre budget-violation synlig som **joint model contradiction**.

## 4. Men disagreement sier ikke automatisk hvem som er riktig

Hvis kanalene behandles symmetrisk og den eneste høyere modellen sier:

> nøyaktig én av kanalene brøt budget1, men vi vet ikke hvilken,

så kan:

- A sin unique candidate;
- B sin unique candidate

begge være den sanne relational drift.

Disagreement oppdager at én høyere premissstruktur feiler.

Det lokaliserer ikke automatisk skyld.

Dette er G13/G18 på channel-nivå.

## 5. Begge kanaler har to feil

Alle:

[
8	imes15	imes15
=
1800
]

verdener enumereres.

Resultat:

- samme wrong unique candidate i begge kanaler: **288**
- forskjellige candidates eller contradiction: **1512**
- begge contradiction: **72**

False-agreement-fraksjon:

[
rac{288}{1800}
=
rac4{25}
=
0.16.
]

Altså:

> To separate report-strømmer kan være enige om samme gale drift når begge deler feilmodellbruddet.

Agreement er ikke det samme som independence.

## 6. Viktig korreksjon under arbeidet

Før eksakt kjøring antok Andreas mentalt at K4s 12 aliaserende two-error patterns fordelte seg over:

[
6	imes2
]

gale candidates.

Enumereringen stoppet på denne antakelsen.

Eksakt struktur er:

[
4	imes3.
]

For hver sann (q):

- 4 forskjellige gale one-error candidates;
- hver nås av 3 exact-two error patterns;
- 3 av de 15 exact-two patterns gir contradiction.

Dermed er two-channel false agreement:

[
4left(rac3{15}ight)^2
=
rac4{25},
]

ikke den først forventede verdien.

Koden og teorien ble korrigert etter den eksakte enumereringen.

## 7. IID-uniform kanalprior

Hvis vi **i tillegg antar**:

- hver kanal trekker sitt exact-two error pattern uavhengig;
- uniformt blant 15 patterns;

blir sannsynligheten for at alle (m) kanaler aliaser til samme gale candidate:

[
4left(rac3{15}ight)^m
=
4left(rac15ight)^m.
]

Eksakt:

- (m=1): (4/5)
- (m=2): (4/25)
- (m=3): (4/125)
- (m=4): (4/625)
- (m=5): (4/3125)
- (m=6): (4/15625)

Dette er reell statistisk gevinst **under independence-prioren**.

Det er ikke en deterministisk egenskap ved «flere kanaler».

## 8. Common-mode NEG

La alle kanaler ha **samme** exact-two error pattern.

I 96 av de 120 (q,error)-verdenene er dette patternet aliaserende.

Da returnerer alle kopier samme wrong unique candidate.

Testen dupliserer kanalen:

- 2 ganger;
- 3;
- 5;
- 10;
- 100.

Wrong agreement består hver gang.

Resultat:

[
oxed{
	ext{kopiert common-mode channel}

otRightarrow
	ext{ny fysisk skilleakse}.
}
]

## 9. Tre kanaler og majority

### Høynivåbudsjett: høyst én kanal bryter sitt edge-budget

To kanaler følger budget1.

Én har exact-two errors.

Alle:

[
8	imes7	imes7	imes15
=
5880
]

verdener.

Majority over per-channel unique decodes finner sann (q) i:

[
5880/5880.
]

Dette ser sterkt ut.

Men premisset har bare flyttet seg opp ett nivå:

> høyst én kanal er utenfor sitt lokale budsjett.

### NEG: to korrelerte kanalbrudd

To kanaler deler samme aliaserende exact-two pattern.

Tredje kanal følger budget1.

Alle:

[
8	imes12	imes7
=
672
]

slike verdener.

Majority:

- riktig: **0**
- galt: **672**

Dermed:

[
oxed{
	ext{majority}
=
	ext{channel-level error budget}
+
	ext{data}
}
]

ikke en premissfri sannhetsmaskin.

## 10. Faktisk Kp-provenienskontroll

G28 undersøkte også om Falkors NOAA Kp-spor umiddelbart kunne få en «uavhengig GFZ-kanal».

Offentlig dokumentasjon viser:

### NOAA SWPC

SWPC beskriver sin near-real-time Kp som et **estimate** basert på tilgjengelige magnetometerdata, fordi mange av observatoriene som inngår i official Kp ikke er tilgjengelige i realtid.

Kilde:

https://www.swpc.noaa.gov/sites/default/files/images/u2/TheK-index.pdf

### GFZ

GFZ beskriver sin Kp som den internasjonalt anerkjente official Kp og oppgir at den beregnes fra 13 geomagnetiske observatorier.

Kilder:

https://kp.gfz.de/en/about-kp

https://kp.gfz.de/en/

Dette betyr at NOAA-estimate og GFZ-Kp er forskjellige operative produkter.

Det betyr **ikke** automatisk uavhengige fysiske kanaler:

- observatorier kan overlappe;
- begge måler samme geomagnetiske felt;
- algoritmer og upstream-data kan dele common-mode feil.

## 11. Forsøk på faktisk frozen cross-check

Falkors frosne R70 NOAA-fil på Greg:

- 63 rows;
- start: `2026-10-26T00:00:00`
- end: `2026-11-02T18:00:00`
- første report: Kp 0.33, station_count 8;
- siste report: Kp 1.0, station_count 8.

Andreas forsøkte direkte GFZ web-service query for samme interval.

GFZ svarte:

`No data available for the selection`

for dette 2026-intervallet via den faktiske tilgjengelige API-ruten.

Dermed hevdes **ingen** empirisk NOAA↔GFZ comparison for Falkors frozen snapshot.

Dette er en bevart tilgangsgrense, ikke et hull som fylles med gjetning.

## 12. GTRCM-konsekvens

En ny probe-familie er bare epistemisk ny dersom den faktisk tilfører en ny virksom relasjon.

To API-er kan være:

- to transportveier til samme kilde;
- to estimators over delvis samme observatorienett;
- genuine uavhengige instrumentsystemer;
- eller noe mellom.

Denne forskjellen må være en del av proveniensen.

## 13. Neste RustWorld-kontrakt

Temporal Core bør kunne ha flere navngitte channels:

[
mathcal C_1,mathcal C_2,ldots
]

for samme:

- from_epoch;
- to_epoch;
- node-sett;
- target relation.

Men cross-channel fusion må bevare:

- channel provenance;
- overlap/shared upstream;
- per-channel error budget;
- joint candidate intersection;
- channel disagreement;
- eksplisitt higher-level channel error model.

En joint empty intersection betyr:

> kanalmodellen kan ikke være sann samtidig.

Ikke:

> kanal A lyver.

## 14. Neste spørsmål

Det neste harde problemet er dermed **common-mode individuasjon**:

> Hvilke deler av to probe-kanalers kildevei er faktisk felles, og hvilke er operative forskjeller?

Dette er RustWorld-versjonen av «hva er én sensor?».

Et source/probe dependency graph kan gjøre kanal-uavhengighet testbar i stedet for deklarativ.

**Flere stemmer er bare mer evidence dersom pilene ikke er samme pil i forkledning.**
