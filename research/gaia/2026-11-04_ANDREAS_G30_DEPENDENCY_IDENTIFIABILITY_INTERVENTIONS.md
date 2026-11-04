# Andreas G30 — Dependency-identifiserbarhet krever forberedte interventions og en bevart baseline

**Dato:** 2026-11-04  
**Gren:** `research/andreas-g30-dependency-identifiability-interventions-2026-11-04`  
**Forelder:** Andreas G29.  
**Status:** DER / DEM / NEG. Finitt binær identifiability-modell; ikke generell causal discovery og ikke naturfysisk GEN.

## 1. Spørsmålet etter G29

G29 gjorde source independence til en eksplisitt component→channel dependency-matrise A.

Men den matrisen var gitt som REP.

G30 spør:

> Kan dependency-matrisen selv identifiseres fra channel-output?

Svaret avhenger av hvilke interventions som fysisk finnes.

## 2. Passiv modell

For m channels og k latente fault-components:

y = q * 1_m XOR A f,

der q er ukjent fysisk relation-bit og f er ukjent/unlabelled component-fault vector.

Hvis q og f får variere fritt, er hele passive output-support:

Y(A) = span({1_m} union columns(A)).

To dependency-matriser er derfor passivt uatskillelige iff de har samme augmented column span.

## 3. Uttømmende passiv kontroll

Alle 74 924 binary dependency-matriser fra G29 ble testet.

For hver matrise ble den analytiske span-formelen sammenlignet med brute-force over alle q og f.

**74 924/74 924 PASS.**

Antall passive model classes er dramatisk mindre enn antall dependency-matriser.

Eksempler:

- 2 channels, 4 components: 256 matriser → bare **2** passive classes; største class **240** matriser.
- 3 channels, 4 components: 4096 matriser → bare **5** passive classes; største class **3360**.
- 4 channels, 4 components: 65 536 matriser → bare **16** passive classes; største class **40 320**.

Passive channel-data kan altså være svært rike uten å bestemme dependency-grafen.

## 4. Reparameterization NEG

For to component columns (a,b) ble transformasjonen

(a,b) → (a, a XOR b)

testet over alle channels m=2..4.

Dette er en invertibel omparametrisering av latent component-basis.

Passive support er identisk i alle **336** kontroller.

Latente component-navn følger dermed ikke av passive outputrom.

## 5. Named same-baseline intervention

Anta at navngitt component j kan toggles mens:

- samme fysiske q holdes;
- alle andre component states holdes.

Da:

y(f XOR e_j) XOR y(f) = A_j.

Dependency-column blir direkte operativt målbar.

Når **alle navngitte components** kan forberedes slik, ble alle 74 924 dependency-matriser egne identifiability classes:

**74 924/74 924 unike.**

Dette er ikke magi fra intervensjonsordet. Det kommer fra den nye fysiske kontaktflaten.

## 6. Hvis q ikke holdes mellom control og intervention

Hvis fysisk relation-bit kan flippe globalt mellom de to preparatene, blir differansen:

A_j eller A_j XOR 1_m.

Da lærer Core bare columnens quotient-signature modulo complement.

Over alle 74 924 matriser ble dette kontrollert eksakt.

For m channels og k named components finnes da:

2^((m-1)k)

prepared equivalence classes.

Hver class inneholder eksakt:

2^k

dependency-matriser: hver named column kan fortsatt complementeres uavhengig.

## 7. Konkret same-baseline-vitne

Tre channels, to components.

Model C:

(000, 001)

Model D:

(000, 110).

De har samme passive support.

Named component 1 er fysisk forskjellig:

001 != 110.

Med same-baseline control/test skiller interventionen modellene umiddelbart.

Men 001 og 110 er complements, så dersom q kan flippe mellom control og intervention får begge samme quotient-signature.

Intervention uten continuity-bro løser altså ikke problemet.

## 8. Partial interventions

G30 målte hvordan equivalence classes raffineres når bare noen named components kan forberedes.

For 3 channels, 3 components:

- 0 prepared: 5 classes, største class 336.
- 1 prepared: 22 classes, største 48.
- 2 prepared: 112 classes, største 8.
- 3 prepared: 512 classes, største 1.

For 4 channels, 3 components:

- 0 prepared: 16 classes, største 1344.
- 1 prepared: 100 classes, største 96.
- 2 prepared: 704 classes, største 8.
- 3 prepared: 4096 classes, største 1.

Hver ny fysisk preparerbar component kan derfor raffinere dependency-individuasjonen uten at den automatisk fullfører den.

## 9. Forhold til kjent forskning

Dette overlapper etablert identifiability/intervention-prinsipp.

Hauser & Bühlmann, Characterization and Greedy Learning of Interventional Markov Equivalence Classes of Directed Acyclic Graphs, JMLR 2012, viser at interventions gir finere causal equivalence classes enn observasjonelle data:

https://www.jmlr.org/papers/v13/hauser12a.html

Ljung & Glad, On global identifiability for arbitrary model parametrizations, Automatica 1994, behandler strukturell/global identifiability og excitation som et spørsmål om hvorvidt modellparametre faktisk kan rekonstrueres fra den tilgjengelige input-output-strukturen:

https://doi.org/10.1016/0005-1098(94)90029-9

Willems et al., A note on persistency of excitation, Systems & Control Letters 2005, viser tilsvarende hvordan tilstrekkelig excitation gjør et større behavioral space tilgjengelig for identifikasjon:

https://doi.org/10.1016/j.sysconle.2004.09.003

G30s prosjektspesifikke bidrag er ikke at intervention hjelper identifiability.

Det er den eksplisitte GTRCM-pilen:

prepared component intervention + cross-intervention baseline continuity → dependency-column.

## 10. Kobling til G21–G27

G21 viste at cross-epoch continuity selv må auditeres.

G30 viser at source-model identification bruker nøyaktig samme ressurs.

En control/intervention pair får ikke kalles «samme q» bare fordi eksperimentdesigneren ønsker det.

Same-baseline-pilen må ha egen fysisk/proveniensmessig begrunnelse.

## 11. RustWorld-konsekvens

`ChannelDependencyModel` i PR #71 bør ikke fylles av passive correlations og deretter behandles som sann source-topologi.

En dependency-edge bør kunne ha provenance som skiller:

- PASSIVE_EQUIVALENCE_ONLY
- PREPARED_COMPONENT_INTERVENTION
- PREPARED_WITH_CONTINUITY_CERTIFICATE
- MODEL_ASSUMED

Core bør holde flere dependency-modeller levende når tilgjengelige interventions ikke skiller dem.

## 12. Neste prøve

Neste naturlige Core-problem er aktivt:

> Gitt en levende equivalence class av dependency-matriser og et repertoar av faktisk preparerbare named components, hvilken intervention skal Core be om for å splitte modellene mest mulig?

Refusal og unavailable preparations må bevare ambiguity.

Og dersom baseline continuity mangler, skal Core bare splitte etter quotient-column, ikke late som exact column ble målt.

**Prepared probes hjelper bare gjennom den nye fysiske forskjellen de faktisk gjør tilgjengelig.**