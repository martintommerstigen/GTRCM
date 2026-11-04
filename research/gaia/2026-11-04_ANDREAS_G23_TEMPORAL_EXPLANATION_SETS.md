# Andreas G23 — Temporal explanation sets: den konkrete observasjonen kan være sterkere eller svakere enn worst-case-topologien

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g23-temporal-explanation-sets-2026-11-04`  
**Forelder:** Andreas G22.  
**Status:** REP / DER / DEM / NEG. Finitt list-decoding over grafens cut-space; ikke ny kodeteori og ikke naturfysisk GEN.

## 1. Hvorfor G23

G22 ga to **worst-case** rettigheter for temporal continuity under antatt audit-error budget (t):

[
lambda>t
]

er nødvendig og tilstrekkelig for at **all-zero** continuity-reports skal kunne sertifisere sann zero relational drift mot alle feilsett med vekt (le t).

Og:

[
lambda>2t
]

er nødvendig og tilstrekkelig for at **enhver** vilkårlig relational drift skal kunne rekonstrueres entydig mot alle slike feil.

Men dette sier ikke alt om én konkret observert report-vektor.

G23 beholder derfor hele forklaringsmengden.

## 2. Forklaringsmengden

For faktisk temporal report (r), gyldig relational drift (qin C(G)) og antatt audit-error budget (t):

[
Q_t(r)
=
{
qin C(G):
d_H(r,q)le t
}.
]

Dette er alle fysisk gyldige relational-drift-vektorer som kan forklare den aktuelle observasjonen under den valgte feilbudsjettsantakelsen.

G23 klassifiserer ikke direkte «sant/usant».

Den skiller fire operative tilstander.

### CONTRADICTION

[
Q_t(r)=arnothing.
]

Den aktuelle binary continuity-modellen + feilbudsjettet kan ikke forklare observasjonen.

### ZERO_ONLY

[
Q_t(r)={0}.
]

Relasjonell baseline-invarians er den eneste kompatible forklaringen **under dette budsjettet**.

### UNIQUE_NONZERO

[
|Q_t(r)|=1,
qquad
Q_t(r)
e{0}.
]

Én spesifikk nonzero relational drift er entydig innen modellen og budsjettet.

### AMBIGUOUS

[
|Q_t(r)|>1.
]

Core må bevare flere mulige driftforklaringer.

## 3. P4: tree-topologien gir ingen robust instance-specific unikhet ved budget 1 eller 2

P4 har:

[
lambda=1.
]

For alle 8 mulige edge-report-vektorer ved (t=1):

- CONTRADICTION: 0
- ZERO_ONLY: 0
- UNIQUE_NONZERO: 0
- AMBIGUOUS: **8**

Samme gjelder ved (t=2).

Et tre kan rekonstruere en drift i no-error-modellen, men straks én continuity-audit kan være feil finnes alltid flere kompatible relational drifts.

Dette er G21s tree-NEG i list-decoding-form.

## 4. C4 ved budget 1

C4 har:

[
lambda=2.
]

Av de 16 mulige report-vektorene:

- CONTRADICTION: 0
- ZERO_ONLY: **1**
- UNIQUE_NONZERO: **7**
- AMBIGUOUS: **8**

Dette er viktig:

G22 sa at C4 **ikke** kan garantere unik arbitrary-drift recovery mot én audit-feil.

G23 viser samtidig at **halvparten av konkrete observations** faktisk er entydige innen budget 1.

Worst-case capability og konkret evidence-state er forskjellige ting.

Ved (t=2) blir alle 16 C4-reports AMBIGUOUS.

## 5. K4 ved budget 1

K4 har:

[
lambda=3.
]

Av alle 64 report-vektorer:

- CONTRADICTION: **8**
- ZERO_ONLY: **7**
- UNIQUE_NONZERO: **49**
- AMBIGUOUS: **0**

Dette følger av at K4 kan korrigere én auditfeil entydig.

Men den mest interessante detaljen er ikke worst-case-satsen.

### Én observert audit-bit kan være 1 og likevel sertifisere zero drift

Ta en report-vektor med nøyaktig én bit satt.

Ved budget 1:

[
Q_1(r)={0}.
]

Den eneste kompatible forklaringen er:

- sann relational drift = 0;
- den ene observerte 1-en er auditfeilen.

Dermed er:

> «alle reports er zero»

en tilstrekkelig, men ikke nødvendig instance-specific betingelse for zero-drift-sertifisering på sterk nok topologi.

Dette skjer i **7** K4 report-cases: all-zero pluss de seks one-bit-vektorene.

## 6. Samme report-form på C4 er tvetydig

På C4 med én observert 1 og (t=1):

[
|Q_1(r)|=4.
]

Zero drift er én forklaring.

Tre forskjellige nonzero relational drifts er også kompatible.

Dermed:

[
	ext{samme lokale report-form}
]

kan gi:

- K4: ZERO_ONLY
- C4: AMBIGUOUS

fordi redundancy/topology endrer forklaringsrommet.

## 7. K4 ved budget 2

Når feilbudsjettet økes uten at noen observasjon endres:

- CONTRADICTION: 0
- ZERO_ONLY: **1**
- UNIQUE_NONZERO: **7**
- AMBIGUOUS: **56**

En observasjon som var entydig ved budget 1 kan altså bli tvetydig ved budget 2.

Det er ønsket.

Budsjettet er et premiss, ikke en skjult sannhetslabel.

## 8. K6 ved budget 2

K6 har:

[
lambda=5>4.
]

Dermed er radius-2 Hamming-ballene rundt de 32 cut-space-vektorene disjunkte.

Av alle:

[
2^{15}=32768
]

report-vektorer:

- ZERO_ONLY: **121**
- UNIQUE_NONZERO: **3751**
- AMBIGUOUS: **0**
- CONTRADICTION: **28 896**

Hver gyldig relational drift har en radius-2 ball med:

[
1+inom{15}{1}+inom{15}{2}
=
121
]

reports.

Dette gir full instance-specific bekreftelse av G22s K6-recovery-rett.

## 9. Uttømmende kobling tilbake til G22

G23 kontrollerer alle **771 connected** merkede grafer med 2–5 noder, begge budsjetter (t=1,2).

Totalt:

[
1542
]

graph/budget-cases.

Fra de faktiske explanation sets gjenfinnes G22 nøyaktig:

### Arbitrary recovery

Ingen kompatibel report har mer enn én forklaring iff:

[
lambda>2t.
]

### All-zero certificate

[
Q_t(0)={0}
]

iff:

[
lambda>t.
]

Dermed er G22 worst-case-satsene ikke separate regler; de er globale egenskaper av G23s lokale forklaringsmengder.

## 10. Budsjett-relaksasjon er monoton i feil retning for sikkerhet

For alle connected grafer n=2–5 og alle report-vektorer ble:

[
Q_1(r)subseteq Q_2(r)
]

kontrollert.

Totalt report-cases:

[
55,894.
]

I:

[
51,680
]

av disse vokste forklaringsmengden strengt når budsjettet ble økt fra 1 til 2.

Ingen observasjon endret seg.

Bare premisset ble mindre restriktivt.

Dermed:

> Mer tillatt feil kan aldri gjøre observasjonen epistemisk mer entydig i denne modellen.

## 11. Greg-resultat

Eksakt GitHub-fil:

`experiments/gaia_self_influence/andreas_2026_11_04/g23_temporal_explanation_sets.py`

Greg PASS på:

- P4/C4/K4 full report-distribusjon for budget 1 og 2;
- K4 one-bit ZERO_ONLY vs C4 one-bit AMBIGUOUS;
- 771 connected graph-kontrollen mot G22;
- full K6 budget2-distribusjon;
- 55 894 budget-relaxation report-cases.

Ingen Mac-PASS påstås.

## 12. GTRCM-lesning

G23 gir en mer presis Core-regel enn «continuity true/false»:

[
	ext{observasjon}
+
	ext{modell}
+
	ext{feilbudsjett}
ightarrow
	ext{levende operative videreføringer}.
]

Det er samme struktur som Andreas-linjen har funnet flere steder:

- G9: behold flere lovklasser når de ikke kan skilles;
- G10: ikke singleton-individuer bare for å redde historien;
- G13: analogi er probe-/epoke-relativ;
- G18/G19: én feilfortelling er ikke absolutt skyld;
- G20: fixed baseline er et ekstra temporal premiss;
- G21/G22: continuity må ha egen audit-topologi og rettighet;
- G23: selv med samme topologi avhenger den konkrete konklusjonen av hele explanation set.

## 13. RustWorld-konsekvens

Temporalmodulen bør få en eksplisitt list-decoder.

Forslag:

`TemporalExplanationState`

med:

- `Contradiction`
- `ZeroOnly`
- `UniqueNonzero`
- `Ambiguous`

og en struktur som bevarer:

- audit-error budget;
- antall kandidater;
- de faktiske candidate relational-drift patterns;
- topology capability;
- provenance.

Core skal aldri redusere:

[
Q_t(r)
]

til én label og slette alternativene.

## 14. Neste viktige World-regel

Cross-epoch G19-evidence skal bare kombineres under FIXED-baseline dersom den **aktuelle journalførte temporal explanation set** gir den nødvendige continuity-retten.

For eksempel:

- `ZeroOnly`: kan bruke baseline invariant under det eksplisitte budgettet;
- `UniqueNonzero`: baseline endret på den spesifikke relational måten; FIXED er falsifisert men en transformert bridge kan kanskje brukes;
- `Ambiguous`: ikke kombiner som én fixed baseline;
- `Contradiction`: continuity-modell/budget/provenance må revideres.

Dette er sterkere enn å spørre bare om grafen er connected eller (lambda) er stor nok.

**Bevar hele forklaringsmengden — premisset er en del av resultatet.**
