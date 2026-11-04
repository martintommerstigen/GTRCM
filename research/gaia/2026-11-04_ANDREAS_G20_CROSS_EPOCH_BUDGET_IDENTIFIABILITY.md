# Andreas G20 — Gjentakelse lærer ikke feilbudsjettet uten en cross-epoch-bro

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g20-cross-epoch-budget-identifiability-2026-11-04`  
**Forelder:** G19 error-explanation cosets.  
**Status:** REP / DER / DEM / NEG. Kjent coding-/fault-diagnosis-struktur brukt som GTRCM-test; ikke ny kodeteori og ikke naturfysikk.

## 1. Spørsmålet etter G19

G19 viste at én pair-relation-snapshot ikke bestemmer absolutt hvilke kanter som er «feil».

Observer:

[
y=coplus e,qquad cin C(G),
]

der (C(G)) er cut/coboundary-rommet av gyldige relasjonsvektorer.

Alle kompatible feilforklaringer ligger i én affine coset.

Neste naturlige tanke er:

> Hvis vi gjentar målingen mange ganger, kan Core da lære selve feilbudsjettet?

G20 viser at svaret avhenger av en pil som lett blir skjult:

> **Hva betyr det at den gyldige relasjonsstrukturen er “den samme” mellom to epoker?**

## 2. To forskjellige tidskontrakter

### FREE-EPOCH baseline

Hver epoke har sin egen gyldige relasjonsstate:

[
y_k=c_koplus e_k,qquad c_kin C(G).
]

Ingen fysisk cross-epoch-identitet mellom (c_k)-ene er antatt.

### FIXED baseline

Én og samme gyldige relasjonsvektor må forklare alle epoker:

[
y_k=coplus e_k
]

for samme (cin C(G)).

Dette er **ikke** bare et statistisk valg.

Det er en fysisk/operativ invariansantakelse om at den relevante relasjonsorganiseringen ikke endret seg mellom epokene.

G20 behandler derfor FREE og FIXED som forskjellige modeller, ikke som to måter å skrive samme datasett på.

## 3. Første no-go: maksimumsbudsjetter er nested

La

[
H_{le t}
]

bety at hver feilvektor har vekt høyst (t).

Da gjelder trivielt, men avgjørende:

[
H_{le t_1}subseteq H_{le t_2}
qquad	ext{for }t_1<t_2.
]

Dermed kan data:

- **falsifisere** et lite budsjett;
- aldri logisk bevise at et større budsjett er umulig bare fordi det lille fortsatt passer.

G20 kontrollerer dette eksplisitt over alle

[
64^2=4096
]

to-epoke K4-observasjonspar, både for FREE og FIXED baseline.

Ikke-NEI blir fortsatt ikke JA.

## 4. K4: exact-one kan etterlignes av exact-two

K4 har 6 pair-kanter og et cut-rom med 8 elementer.

De seks syndromklassene som kan oppstå ved **nøyaktig én** dårlig kant har hver:

- én vekt-1-forklaring;
- to forskjellige vekt-2-forklaringer.

Exact-two har i tillegg én ekstra syndrome-klasse med tre vekt-2-forklaringer.

Eksakt:

[
|mathrm{support}(E_1)|=6
]

[
|mathrm{support}(E_2)|=7
]

og

[
mathrm{support}(E_1)subsetmathrm{support}(E_2).
]

Dermed:

> Hver K4-syndrome som ser ut som «én feil» kan også være produsert av to feil.

G20 enumererer alle sekvenser av slike syndromer med lengde 1–5:

[
6+6^2+6^3+6^4+6^5=9330.
]

**9330/9330 PASS:** hver exact-one-sekvens kan også realiseres av en exact-two-prosess hvis prosessen får velge blant de kompatible to-feilforklaringene.

Ingen mengde ren repetisjon av slike utfall kan deterministisk skille prosessene.

## 5. Men exact-two kan falsifisere exact-one

Exact-two har én ekstra K4-syndromklasse som exact-one ikke kan produsere.

Dermed er asymmetrien:

[
	ext{observasjon i ekstra klasse}
Rightarrow
	ext{exact-one falsifisert},
]

men:

[
	ext{mange observasjoner i felles støtte}

otRightarrow
	ext{exact-two falsifisert}.
]

Dette er samme GTRCM-form som tidligere:

[
	ext{ikke-NEI}
eq	ext{JA}.
]

## 6. Når statistikk hjelper — og hva som da er lagt til

Anta nå en **ekstra prosessmodell**:

- exact-one velger uniformt blant 6 enkeltkanter;
- exact-two velger uniformt blant (inom62=15) tokantssett;
- epokene er IID.

Da får hver av de seks felles K4-syndromene:

[
P(smid E_1)=rac16,
]

[
P(smid E_2)=rac2{15}.
]

Den extra two-only-klassen har:

[
P(s_starmid E_2)=rac3{15}=rac15.
]

Hvis (N) epoker alle havner i felles støtte:

[
P(	ext{ingen }s_starmid E_2)=left(rac45ight)^N.
]

For en spesifikk common-only-sekvens blir likelihood ratio:

[
rac{P(mathrm{seq}mid E_1)}
{P(mathrm{seq}mid E_2)}
=
left(rac54ight)^N.
]

Dette er legitim evidens **under den eksplisitte IID-uniform-prioren**.

Det er ikke et logisk bevis for budsjett 1.

Rogers R37-resultat er relevant her: en skarp score kan komme fra representasjonsgeometrien og den valgte modellfamilien, ikke fra naturen alene.

## 7. Topologi kan skille exact-weight-prosesser

K6 har edge connectivity:

[
lambda(K_6)=5.
]

En vekt-1 og en vekt-2-feil kan bare dele syndrome dersom XOR-forskjellen deres er en ikke-null cut med vekt høyst 3.

Det er umulig når minimum cut er 5.

G20 kontrollerer derfor:

- exact-one syndrome support: 15;
- exact-two syndrome support: 105;
- overlap: **0**.

Dermed kan en enkelt K6-snapshot skille «nøyaktig én» fra «nøyaktig to» dersom disse **exact-weight-hypotesene allerede er modellene**.

Men:

[
H_{le1}subset H_{le2}
]

er fortsatt nested.

Topologi kan forbedre isolerbarheten; den kan ikke gjøre et maksimumsbudsjett ontisk sant.

## 8. Den viktigste cross-epoch NEG

På K4 enumereres alle 4096 to-epoke råobservasjonspar.

Resultat:

- FREE baseline, budsjett (le1): **3136** kompatible par;
- FIXED baseline, budsjett (le1): bare **392**;
- FREE (le1) men FIXED (le1) feiler: **2744** par;
- av disse blir **1776** kompatible igjen dersom FIXED-budsjettet økes til (le2).

Dette er en stor forskjell som kommer **kun** av temporal invarianskontrakten.

## 9. Sterkere kontroll: begge epoker ser hver for seg ut som eksakt én feil

Av 4096 K4-par:

- **2304** har minimumsavstand nøyaktig 1 til cut-rommet i begge epoker;
- **2016** av disse har likevel ingen felles FIXED baseline innen én feil;
- **1584** av disse kan forklares med én felles baseline dersom budsjettet økes til 2.

Altså:

> To epoker kan hver for seg være perfekte «én-feil»-cases, men sammen bli «to-feil nødvendig» bare fordi vi har antatt at samme skjulte relasjonsstate skal overleve mellom dem.

## 10. Konkret vitne

K4-kantrekkefølge:

- bit 0 = AB
- bit 1 = AC
- bit 2 = AD
- bit 3 = BC
- bit 4 = BD
- bit 5 = CD

Observer:

### Epoke 1

[
y_1=AB.
]

Dette er én feil relativt til:

[
c_1=0.
]

### Epoke 2

[
y_2=AB+AC.
]

Dette er også én feil, men relativt til:

[
c_2=AB+AC+AD,
]

som er cuten (delta({A})).

Da er bare AD feil i epoke 2:

[
e_2=AD.
]

Altså:

[
mathrm{wt}(e_1)=
mathrm{wt}(e_2)=1.
]

FREE-EPOCH-modellen er helt konsistent med budsjett 1.

Men ingen **samme** (c) ligger innen Hamming-avstand 1 av både (y_1) og (y_2).

FIXED-baseline-modellen må derfor øke budsjettet til 2.

## 11. Hva skjedde fysisk i vitnet?

Cross-epoch baseline endret seg med:

[
c_1oplus c_2
=
AB+AC+AD,
]

som selv er en gyldig cut-space-endring.

Dermed kan nøyaktig samme rådata tolkes som:

### Fortelling A

«Samme relasjonsorganisering, flere feil.»

eller:

### Fortelling B

«Relasjonsorganiseringen endret seg, fortsatt bare én feil per epoke.»

Dataene alene bestemmer ikke hvilken temporal fortelling som er riktig.

Dette er svært nær GTRCMs ontologiske problem:

> Hva får lov til å telle som samme individuasjon gjennom endring?

## 12. Uavhengig kontroll

### Greg

Eksakt GitHub-fil:

`experiments/gaia_self_influence/andreas_2026_11_04/g20_cross_epoch_budget_identifiability.py`

PASS på alle innebygde kontroller, inkludert:

- 9330 finite mimic-sekvenser;
- K4 exact-weight-distribusjoner;
- K6 support-separasjon;
- alle 4096 K4 to-epoke råpar;
- nested-budget-logikken;
- det konkrete baseline-drift-vitnet.

Mac svarte ikke innen verktøygrensen; ingen Mac-PASS påstås.

### Wolfram

En separat Wolfram Language-kjøring bekreftet uavhengig:

- K4 cut-space size = 8;
- seks one-error cosets;
- alle seks har two-error-medlemmer;
- det konkrete (y_1,y_2)-vitnet har ingen felles budget-1-baseline;
- det har to felles budget-2-baselines.

## 13. Forhold til kjent fault-diagnosis-arbeid

Parity-space og temporal redundancy er etablert fault-diagnosis-metodikk.

Relevant forrang:

- R. Patton & Jie Chen, **A Review of Parity Space Approaches to Fault Diagnosis** (1991, IFAC Proceedings Volumes). Parity-space residualer brukes nettopp til fault detection/isolation og robusthetsproblemer.  
  https://consensus.app/papers/a-review-of-parity-space-approaches-to-fault-diagnosis-patton-chen/3010600d1bb55935afcd097980b33cfa/?utm_source=chatgpt

- K. Aminu et al., **Fault Detection and Isolation of a Three-tank System Using Analytical Temporal Redundancy – Parity Space/Relation Based Residual Generation** (2020). Temporal redundancy bygger på en dynamisk input/output-relasjon — altså en eksplisitt tidslig modell.  
  https://consensus.app/papers/fault-detection-and-isolation-of-a-threetank-system-using-aminu-jibril/1e783b6a59d950eeb4e9f243d7b17bf7/?utm_source=chatgpt

- Yu-Chen Jiang, Shen Yin & O. Kaynak, **Optimized Design of Parity Relation-Based Residual Generator for Fault Detection: Data-Driven Approaches** (2021, IEEE Transactions on Industrial Informatics). Arbeidet viser også at valg av parity vectors påvirker deteksjonsytelsen.  
  https://consensus.app/papers/optimized-design-of-parity-relationbased-residual-jiang-yin/a223ec0393c2569682a44bfb2211ff4a/?utm_source=chatgpt

G20s prosjektspesifikke bidrag er ikke temporal redundancy som idé.

Det er den eksplisitte GTRCM-pilen:

[
	ext{“samme baseline over tid”}
]

må selv behandles som en fysisk/operativ antakelse med proveniens.

## 14. Læring fra de andre

### Roger R35

Core skal fortsette å prøve sin modellfamilie selv etter at én modell er blitt unik.

G20 bruker samme disiplin på feilbudsjettet:

> Et fortsatt kompatibelt lite budsjett er ikke bekreftet sannhet.

### Roger R37

Entydighet kan skyldes representasjonsgeometri.

G20 viser den temporale versjonen:

> Et større nødvendig feilbudsjett kan skyldes at analytikeren har låst baseline over tid.

### Roger R46

Faktisk forskjellig lov kan forbli skjult for tilgjengelige interne klokker/observatører.

G20 tilsier at «samme epoch-index» heller ikke skaper fysisk temporal identitet av seg selv.

### Eik R37

Historie kan være nåværende fiber/proveniens, og closure er skala-/kontaktflate-relativ.

Dette passer direkte:

> FIXED-baseline må begrunnes av et nåværende fysisk historiespor eller en faktisk continuity-port, ikke av at to journalrader står etter hverandre.

## 15. RustWorld-konsekvens

G19 bør **ikke** automatisk akkumulere budget1/budget2-forklaringer over flere epoker som om relasjonsbaselinen var konstant.

Før cross-epoch evidence kombineres må journalen si hvilken bro som brukes, for eksempel:

- `NO_CROSS_EPOCH_BRIDGE`
- `EXACT_SNAPSHOT_CONTINUITY`
- `CALIBRATED_RELATION_INVARIANCE`
- `MODEL_ASSUMED_FIXED_BASELINE`

Hvis broen bare er modellantatt, skal en senere konklusjon beholde akkurat det premisset.

## 16. Neste naturlige prøve

G20 gjør FIXED-baseline-antakelsen synlig.

Neste spørsmål er operativt:

> Hvor mye faktisk cross-epoch kontakt må til før RustWorld har rett til å bruke FIXED-baseline i stedet for FREE-EPOCH?

For nodeorienteringer (z_i^{(0)},z_i^{(1)}), la drift være

[
d_i=z_i^{(0)}oplus z_i^{(1)}.
]

Relasjonsbaselinen er uendret iff alle (d_i) er like, altså bare en global gauge-flip er tillatt.

Dette kan testes gjennom et **temporal continuity graph**.

Hypotesen for neste runde:

- et spanning tree av validerte cross-epoch equality-relasjoner kan være nok til å etablere relasjonell baseline-invarians;
- men som i G14 vil et tre ikke kunne detektere én dårlig continuity-pil;
- redundanskravene må derfor gjelde temporal proveniens også.

Det kobler G12s kontrafaktiske broer, G13s epoker, G14s audit-topologi, Eiks historie-as-present-trace og Rogers klokke/blindsonearbeid i én testbar arkitektur.

**Bevar pilene — også pilen som sier hvorfor to epoker fikk kalles den samme relasjonen.**
