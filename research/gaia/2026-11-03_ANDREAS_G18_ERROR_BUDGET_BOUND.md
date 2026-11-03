# Andreas G18 — Feilbudsjett: lokalisering er dekoding under en antakelse, ikke skyld

**Dato:** 2026-11-03  
**Gren:** `research/andreas-g18-error-budget-2026-11-03`  
**Forelder:** Andreas G14 audit-topologi.  
**Status:** DER/DEM/NEG. Standard coding-theory matematikk anvendt på GTRCM/RustWorld-relasjoner; ikke ny kodeteori.

## 1. Korreksjon av G14-formuleringen

G14 viste korrekt at i den binære pair-relation-modellen:

- (lambdage2) er nok til å detektere enhver **én** korrupt kant;
- (lambdage3) er nok til å skille alle mulige **én-kants** feil fra hverandre.

Men første G18-test avslørte en viktig tolkningsfeil:

> En decoder som antar «én dårlig relasjon» kan gi et entydig svar selv når virkeligheten inneholder to dårlige relasjoner.

Dermed må «lokalisering» alltid ha et eksplisitt feilbudsjett.

## 2. Relasjonsrommet som kode

Gyldige binære relasjonsvektorer er grafens cut/coboundary-rom (C).

Observer:

[
y=coplus e,
qquad cin C,
]

der (e) er feilvektoren over audit-kanter.

To feilmønstre (e_1,e_2) gir samme observerbare syndrome nøyaktig når

[
e_1oplus e_2in C.
]

For en sammenhengende graf er minimumsvekten til en ikke-null cut-vektor lik størrelsen på minimum cut:

[
d(C)=lambda(G).
]

Dermed følger standard coding-distance-grensen.

## 3. Generell grense

For et feilbudsjett på opptil (t) korrupte audit-kanter:

### Deteksjon

Alle ikke-null feil med vekt (le t) er detekterbare iff ingen slik feil selv er en gyldig cut-vektor:

[
oxed{lambda(G)>t.}
]

### Entydig korreksjon / lokalisering

To mulige feilmønstre med vekt (le t) kan avvike i høyst (2t) kanter.

De er entydig skillbare iff ingen ikke-null cut har vekt (le2t):

[
oxed{lambda(G)>2t.}
]

Dette er samme minimum-distance-prinsipp som i vanlig feilkorrigerende kode:

- distance (d) detekterer opptil (d-1) feil;
- distance (dge2t+1) trengs for entydig korreksjon av (t) feil.

Relevant standardkilde: Stanford ENGR76, *Lecture 13: Error correcting codes*:
https://web.stanford.edu/class/engr76/lectures/lecture13.pdf

## 4. K4-moteksemplet som avslørte feilen

K4 har:

[
lambda(K_4)=3.
]

Det kan derfor entydig korrigere én feil under budsjett (t=1).

Men la de faktiske dårlige kantene være:

[
AB,quad AC.
]

Det resulterende syndromet er **identisk** med syndromet til én enkelt feil på:

[
AD.
]

Årsaken er at

[
ABoplus ACoplus AD
]

er cuten rundt node A, med vekt 3.

Dermed vil en perfekt én-feil-decoder peke på AD dersom den virkelige verden bryter budsjettet med to feil.

Den er matematisk korrekt **gitt modellen** og fysisk feil **gitt verden**.

Dette er et viktig GTRCM-skille.

## 5. Uttømmende kontroll

Komplett fil:

`experiments/gaia_self_influence/andreas_2026_11_03/g18_error_budget_bound.py`

Alle sammenhengende merkede enkle grafer med (n=2,dots,6) er enumerert:

- n=2: 1
- n=3: 4
- n=4: 38
- n=5: 728
- n=6: 26 704

Totalt:

[
27,475.
]

For hver graf ble faktiske coset/syndrome-klasser beregnet for (t=1) og (t=2).

Eksakt GitHub-kilde på Greg:

- **27 475/27 475 grafer PASS**
- for (t=1,2):

[
	ext{detect all }le t
iff
lambda>t
]

- og

[
	ext{uniquely correct all }le t
iff
lambda>2t.
]

K4-miscorrectionen ble eksplisitt reproduert.

K6 har:

[
lambda(K_6)=5
]

og den komplette K6-grafen korrigerte entydig alle feil med vekt (le2).

## 6. Korreksjon av G14s designsetning

Den tidligere setningen

[
lambda=3Rightarrow	ext{single-error localization}
]

beholdes, men må leses fullstendig:

> Hvis den operative feilmodellen garanterer høyst én korrupt audit-relasjon, gir (lambdage3) entydig dekoding av hvilken kant som er korrupt.

Den gir **ikke** rett til å hevde at verden faktisk overholder én-feil-antakelsen.

Generelt:

[
oxed{	ext{inferensrett}
=
(	ext{topologi},	ext{feilbudsjett},	ext{relasjonsmodell}).}
]

Ikke topologi alene.

## 7. GTRCM-konsekvens

Dette er samme mønster som flere tidligere GTRCM-sperrer:

- PR #31: observasjoner velger ikke generalisering uten strukturell prior.
- G13: relativ drift avgjør ikke absolutt hvem som endret seg.
- G14: redundans gir forskjellige inferensrettigheter.
- G18: selv en entydig decoder kan bare lokalisere **innen sitt feilbudsjett**.

Dermed:

> Et entydig internt svar er ikke det samme som at virkeligheten er entydig.

Cores modellforutsetning må bevares i output-pilen.

En legitim melding er:

`SINGLE_BAD_RELATION_CANDIDATE_UNDER_BUDGET_1 = AD`

ikke:

`AD IS WRONG`.

## 8. RustWorld-krav

Før G18-lokalisering integreres bør RustWorld:

1. eksplisitt lagre feilbudsjettet som REP;
2. merke lokalisering som betinget decoder-output;
3. nekte absolutte skyldformuleringer;
4. ha negative tester der budsjettet brytes;
5. kunne eskalere audit-kapasitet dersom et større feilbudsjett ønskes.

For (t=2) kreves:

[
lambdage5
]

for garantert entydig korreksjon.

En enkel graf trenger da minst seks noder; K4 kan aldri oppnå dette.

## 9. Neste integrasjon

G17 oppdager én konflikt i en DETECT-graf.

G18-integrasjonen kan nå trygt gjøre:

[
	ext{conflict}
ightarrow
	ext{target LOCALIZE under budget }t=1
ightarrow
	ext{additional pair audits}
ightarrow
	ext{conditional candidate}.
]

Men output må bevare hele pilen:

[
	ext{candidate}
leftarrow
(lambdage3,;tle1,;	ext{binary fixed-relation model}).
]

Dersom to feil faktisk finnes, skal en negativ kontroll vise at kandidaten kan bli feil.

**Bevar pilene — også premisspilene.**
