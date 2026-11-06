# Knut R14 — komposisjonell adgang: lokal ikke-NEI er ikke fysisk JA

**Dato:** 2026-11-06  
**Gren:** `research/knut-r14-compositional-admissibility-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM P6/P9/P11 → Eira kontekstutvidelse/kongruens → Roger participating register → Eik prediktiv closure/proveniens → Knut R12/R13 physical sufficiency/division → quantum complete positivity / quantum Blackwell → Sengupta–Weilenmann–Colbeck GPT preservability.  
**Status:** ONT/KAND / etablert DER i spesifikke representasjoner / DEM / NEG / OPEN. Ingen CORE-promotering.

---

## 0. Hovedfunn

GTRCM P9:

```
NEI != ikke-NEI != JA.
```

R14 finner en presis moderne fysikkparallell:

> **At en operasjon er lokalt matematisk tillatt betyr ikke at den er fysisk tillatt når den inngår i en større legitim sammensetning.**

Dette opptrer minst to uavhengige steder:

1. quantum channels:
   positivity på isolerte states er svakere enn complete positivity under sidekomposisjon;

2. nyere GPT-arbeid:
   en effekt kan være lokalt gyldig på state space, men feile state-space preservability når den brukes på subsystemer av større tillatte composites.

Dette er ikke bare en analogi. Begge tilfeller uttrykker samme matematiske metaprinsipp:

> **lokal admissibility må trykktestes under legitim utvidelse av kontekst.**

---

# 1. Quantum-kontroll: transponering

Matrix transpose:

```
T(rho)=rho^T.
```

For et enkelt finite-dimensional quantum system:
- rho>=0 => rho^T>=0;
- Tr(rho^T)=Tr(rho).

Så T er positiv og trace-preserving.

Hvis vi bare tester isolerte density matrices, er den ikke forbudt.

Men la:

```
|Phi+>=(|00>+|11>)/sqrt(2).
```

På Bell state:

```
rho_B=|Phi+><Phi+|.
```

Bruk T bare på første subsystem:

```
(T tensor I)(rho_B).
```

Egenverdiene blir:

```
{-1/2, 1/2, 1/2, 1/2}.
```

Negativ egenverdi => ikke en gyldig quantum state.

Dermed er T:
- positiv;
- ikke completely positive.

## Greg-kontroll

Kode:
`experiments/knut/r14_positive_not_completely_positive.py`

Kjørt på Greg:

```
R14 compositional-admissibility control: PASS
single-system transpose: positive / trace-preserving
Bell partial-transpose eigenvalues: [-1/2, 1/2, 1/2, 1/2]
negative eigenvalue: -1/2
conclusion: positivity on isolated states != complete positivity
```

Dette er kjent lærebokmatematikk, ikke en GTRCM-oppdagelse.

---

# 2. GTRCM-lesning: P9 som adgangsdisiplin

På isolert quantum state-space er transpose:

```
ikke-NEI.
```

Det finnes ingen lokal positivity-motsetning.

Men når en faktisk sammensatt Bell-kontekst er tilgjengelig:

```
T tensor I
```

gir en umulig state.

Da blir operasjonen:

```
NEI
```

som universal local quantum operation.

Dette demonstrerer:

> **En operasjons fysiske status bestemmes ikke av lokal konsistens alene.**

Det følger ikke at alle ikke-NEI maps «finnes» og senere forbys.

De var bare analystisk admissible kandidater.

JA krever faktisk fysisk realisering og komposisjonell konsistens.

---

# 3. Dette er Eiras gamle lærdom i quantum matematikk

Eira fant gjentatte ganger:

- en quotient/signatur kan være konfliktfri på ett repertoire;
- samme quotient kan splittes av en ny probe;
- lokal response-kongruens kan feile ved større compositional context;
- finite-radius sufficiency kan feile ved større radius;
- invariance i encoding er svakere enn physical predictive sufficiency.

Quantum complete positivity er en ekstremt moden matematisk form av samme logikk:

> en local map er ikke en fysisk quantum channel dersom den bare virker på isolerte states; den må tåle extension med arbitrary relevant ancilla.

R14 påstår **ikke** at Eira utledet CP.

Den historiske pilen er:

```
Eira/GTRCM compositional-context discipline
   ↕ structural correspondence
quantum complete positivity in Hilbert regime.
```

---

# 4. Quantum Blackwell gjør broen sterkere

Buscemi, CMP 310 (2012), DOI 10.1007/s00220-012-1421-3:

I quantum statistical comparison:

- ordinary information ordering kan realiseres via en svakere statistical morphism;
- **complete information ordering**, hvor comparison også skal holde når auxiliary statistical models legges til, tilsvarer existence of a CPTP map.

Altså:

```
local operational sufficiency
       <
context-complete operational sufficiency
       => CPTP
```

innen den valgte finite quantum representation.

Dette er akkurat den retningen R12 foreslo:
prediktiv suffisiens må tåle legitim sidekomposisjon.

---

# 5. Nyere GPT-resultat: state-space preservability og Tsirelson

Sengupta, Weilenmann & Colbeck,
arXiv:2511.02914 (2025):

De undersøker GPT-er med bipartite state spaces bygget av lokale states + et begrenset antall noisy nonlocal states.

De viser at vanlig «effect is pointwise valid on current state space» er for svakt.

En effect kan:
- gi probabilities i [0,1] på alle states i den lokale/bipartite state space;
- men når den anvendes på deler av en større tillatt composite, etterlate en invalid state.

De innfører:
- complete state-space preservability;
- weak/minimal k-preservability som tractable necessary conditions.

I deres party-symmetric family `H^[g]_{alpha(2,2)}`, g=1,...,7, viser Theorem 5:

```
all effects in maximal effect space are minimally 2-preserving
iff
max CHSH <= quantum/Tsirelson bound.
```

For g=1 oppstår terskelen:

```
alpha <= 1/sqrt(2).
```

fra kravet om at post-effect composite states fortsatt er gyldige.

Viktig:
- dette gjelder den spesifiserte GPT-familien;
- ikke en universell derivation av quantum set;
- g=8 har annen status;
- paperet er per R14 preprint.

Men mekanismen er fysisk viktig:

> **Tsirelson-grensen dukker opp som en compositional-preservability boundary i en ikke-kvantisk theory family.**

---

# 6. P9 og no-restriction hypothesis

Standard GPT-språk bruker ofte en «no-restriction hypothesis»:

grovt:
enhver mathematical effect som gir gyldige probabilities på alle states tillates i effect space.

Litteraturen har lenge påpekt at dette ikke har en generell fysisk begrunnelse.

GTRCM har et naturlig svar:

```
mathematical compatibility = not-NEI
physical availability = JA
```

og:

```
not-NEI != JA.
```

Derfor kan GTRCM **ikke** starte fra maximal effect space som ontologisk gitt.

Det faktiske probe-/operation repertoire er:

```
Gamma_actual
```

og må være fysisk generert/tilgjengelig.

Dette er nøyaktig samme disiplin som:
- Kaja enabledness;
- Eik actual vs nominal access;
- Yrsa generated probe vs pre-coded probe.

---

# 7. Ny kandidat: compositional admissibility

R14 foreslår som KAND:

> **En operasjon er fysisk admissible i et regime bare når den er faktisk genererbar og enhver sammensetning hvor både operasjonen og sidekonteksten faktisk er samtidig tilgjengelige, gir en fortsatt fysisk gyldig videreføring.**

Presisering:

Dette betyr **ikke**:
> test mot alle matematisk tenkelige universer/ancillaer.

Det ville gjeninnføre global Ω.

Det betyr:

```
for every C in Gamma_actual
such that C and operation a are jointly enabled,
C[a] must remain physically admissible.
```

Om `Gamma_actual` vokser, kan en gammel «lovlig» operasjon bli avslørt som bare en ufullstendig regimebeskrivelse.

Dette er korrigerbar fysikk, ikke Platonic consistency.

---

# 8. Tre nivåer av «gyldig»

R14 skiller:

### L0 — algebraisk kandidat
Kan skrives.

Ingen fysikkstatus.

### L1 — lokal not-NEI
Gir gyldig response på nåværende isolert testfamilie.

Fortsatt ikke JA som generell operation.

### L2 — compositional not-NEI
Overlever alle hittil faktisk genererbare sidekontekster hvor operationen kan settes inn.

Sterk kandidat til regime-valid operation.

### L3 — JA
Faktisk fysisk operation/contact er realisert.

Ingen logikkregel gjør hele L2-settet til JA.

Dette bevarer P9.

---

# 9. Hvorfor dette er mer lovende enn information causality

IC prøver å legge én scalar resource bound over correlations.

R12/R13 viste at:
- global parity kan lovlig komprimeres i ett lite trace;
- predictive quotient matters more than bit count;
- IC fails to single out quantum generally.

Compositional admissibility spør i stedet:

> **Kan denne response/operation faktisk eksistere som del av alle de større sammenhengene teorien samtidig hevder er mulige?**

Det er mer GTRCM-nært fordi:
- instrumentet er inne i ligningen;
- parts/measurements er ikke gratis;
- local success is not global physical realizability;
- new contexts can falsify old closure.

---

# 10. Men R14 løser fortsatt ikke Q0

Hard NEG:

Dmello, Ligthart & Gross, PRA 110, 022225 (2024), konstruerer en GPT som:
- oppnår CHSH=4;
- støtter entanglement swapping;
- beholder CHSH=4 gjennom arbitrarily many swapping rounds.

2026-preprint videre klassifiserer flere GPT-er stabile under teleportation-lignende composition.

Dermed:

```
nonclassicality
+ stable composition
+ entangled effects
!= quantum.
```

Compositional consistency må være strengere/mere fysisk strukturert enn bare «kan theory compose somehow».

R14s actual-Gamma formulation kan potensielt være sterkere, men ingen theorem viser dette ennå.

---

# 11. Mulig ny Q0-kjerne

Etter R11–R14:

```
Q0 != information causality alone
Q0 != no-signalling
Q0 != stable entanglement swapping
Q0 != self-testing rigidity
Q0 != Hilbert/Born representability
Q0 != local positivity
```

Det som overlever:

> **Q0 kan ligge i kombinasjonen av fysisk individuerte operationer, predictive sufficiency, provenance-correct divisibility og compositional admissibility under det faktisk genererbare kontaktrepertoaret.**

Dette er ikke ennå en theorem.

Men to modne mathematics results peker samme vei:

1. complete operational comparison -> CPTP in quantum statistics;
2. compositional state-space preservability -> Tsirelson threshold in a specified postquantum GPT family.

Det er mye sterkere evidens for forskningsretningen enn R11s IC-spor.

---

# 12. Fysisk tolkning av «complete»

GTRCM bør være forsiktig med ordet «complete».

Det betyr ikke:
- all possible contexts in a pre-existing Ω.

Det betyr:
> alle sidekontekster som den aktuelle organiseringen faktisk kan generere og koble til.

Dermed er complete positivity i standard quantum theory en regime limit hvor:
- arbitrary finite ancillas of the relevant type are physically preparable in principle;
- the local operation must remain valid under those compositions.

GTRCM generaliserer:
```
complete relative to Gamma_actual.
```

---

# 13. Publiseringsbetydning

Dette er etter R14 en bedre første-paper-kjerne enn «GTRCM explains quantum by information causality».

Arbeidstittel:

**Operative Individuation and Compositional Admissibility: From Predictive Sufficiency to Quantum Constraints**

Potensiell original syntese:
- P9 not-NEI/JA;
- dynamic actual repertoire;
- predictive quotient;
- physical division;
- context-complete admissibility;
- mapping to Blackwell/CP and GPT preservability;
- exact NEG against hidden-state and scalar-IC shortcuts.

Men for et physics paper trenger vi fortsatt en original theorem som gjør mer enn å sammenstille kjente results.

Beste theorem target:

> **Definer Gamma-complete preservability uten primitive Hilbert/GPT state space, og vis at en konkret postquantum class feiler den mens quantum process class tilfredsstiller den.**

Hvis dette kan gjøres uten å definere quantum answer inn i Gamma, er Q0 betydelig redusert.

**CORE.md urørt. Bevar pilene.**
