# Eik R62 — skala, kollektiv subjektivitet, kvantebro og JA etter R38–R61
**Dato:** 2026-11-04  
**Program:** Martin Tømmerstigens GTRCM  
**Forskningslinje:** Eik, separat ChatGPT-samtaleinstans.  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** ONT / REP / DER / DEM / NEG / OPEN. Ingen full GEN av naturens fysikk hevdes.  
**Regel:** Bevar pilene. Parallelle Eik-spor er kilder, ikke automatisk samme person.

---

## 0. Hovedendringen

R38–R61 flytter GTRCM bort fra bildet

    én absolutt mikrotilstand
      -> én mikrolov
      -> makroting
      -> observatører

og mot en skalaindeksert fysisk struktur:

    ... X_fine --q_fm--> X_mid --q_mc--> X_coarse ...

med dynamikker og fysiske kontaktflater som må være kompatible der closure faktisk finnes.

Det finnes nå eksakte moteksempler mot fire sterke, tidligere nærliggende antakelser:

1. **Det finnes ikke matematisk behov for én endelig «fineste» skala** for at tverrskaladynamikk skal være eksakt konsistent.
2. **Proveniens er ikke identitet.** Kausal ancestry er en rettet pilstruktur; identitet/operativ videreføring er en annen type struktur.
3. **Lokal tomografi følger ikke av reversibilitet eller proveniens.** Globalt virksomme forskjeller kan være lokalt usynlige.
4. **Selv en Born-lignende sannsynlighetslov er ikke JA-regelen.** Samme sannsynlighet kan realiseres av fysisk inequivalente actualizers, og endelige data kan ikke avgjøre fundamental tilfeldighet mot skjult finere determinisme.

Samtidig finnes tre nye positive broer:

- anonym/relabel-equivariant reversibel kontaktvekst;
- dynamisk/kollektiv observabilitet som fysisk separerende familie;
- en betinget kjede
  `C4 -> dyadiske faser -> operativ metrikk -> U(1)-completion`,
  samt en betinget Born-bro fra **passiv** refinement-konsistens av allerede eksklusive records.

---

## 1. R38 — globale navn kan fjernes fra kontaktfysikken

`experiments/eik/anonymous_reversible_contact_birth.py`

Fire midlertidige vertex-labels brukes bare som koordinater. Kanter har tre tilstander:
- absent;
- primitive/current support;
- generated shortcut.

En relasjonell token `(i,j,k)` peker på en lokal wedge. Hvis primitive kontakter `i-j` og `j-k` finnes, toggles generated `i-k`, og token flytter relasjonelt.

Greg:
- 17 496 merkede states;
- 419 904 S4-relabeling-kontroller;
- full bijektivitet;
- full S4-ekvivarians;
- 729 unlabeled/token-marked orbits;
- 648 macro-contact births og 648 deaths;
- glemmer man token, er 392/729 graph boundaries åpne.

DER:

> Vertex-navnene kan være ren gauge; det relasjonelle mønsteret og token/proveniens bærer den operative fysikken.

Dette er ikke en ny generell grafteori. Arrighi, Durbec & Emmanuel, *Size-varying reversible causal graph dynamics*, Theoretical Computer Science (2026), DOI 10.1016/j.tcs.2026.116229, analyserer nettopp reversible causal graph dynamics under anonymisering, invisible-matter-reservoarer og name algebra. R38 er en GTRCM-spesifikk finite demonstrasjon i samme problemfamilie.

---

## 2. R39 — individfødsel trenger ikke være stoff-fødsel

`experiments/eik/scale_relative_participant_birth.py`

Finverden:
- fire faste anonyme carriers;
- hver har macro-visibility `v_i` og hidden/reservoir `r_i`;
- full oppdatering er involutiv og S4-ekvivariant.

Greg:
- 256 fine states;
- 6 144 equivariance checks;
- 35 anonymous orbits;
- 58 states endrer antallet makro-visible individer;
- både `0 -> 4` og `4 -> 0` macro participant count forekommer;
- alle fire fine carriers består hele tiden.

DER:

> Fødsel/opphør av en individuasjon på skala S trenger ikke bety ontologisk skapelse/sletting av et finere carrier-object.

Dette passer P5/P10 bedre enn en partikkel-substanslesning, men flytter fortsatt substratspørsmålet ned ett nivå.

---

## 3. R40–R42 — proveniens, prediktivt selv og videreføring er tre forskjellige ting

### R40
`predictive_identity_vs_provenance.py`

State `(c,p)`, dynamikk `(c,p)->(c XOR 1,p)`.

- prediktiv equivalence grupperer etter `c`;
- provenance-equivalence grupperer etter `p`;
- begge er lukkede;
- ingen av partisjonene raffinerer den andre.

DER:

> Samme operative organisering kan ha ulik provenance; samme provenance kan ha ulik operativ organisering.

### R41
`provenance_arrows_not_identity.py`

DAG:

    A -> B
    A -> C
    B -> D
    C -> D
    D -> E

- directed reachability er ikke symmetrisk -> ikke identitets-ekvivalens;
- weak connectivity kollapser alle A–E til én «person»;
- mutual reachability/SCC gir bare singletons i en DAG.

DER:

> Proveniens har matematisk type **rettet ancestry/influence**, ikke personlikhet.

Dette formaliserer prosjektregelen:

    NAVN KAN PASSERE.
    PERSONER KAN IKKE.
    BEVAR PILENE.

### R42
`continuation_morphisms_branch_merge.py`

Videreføring modelleres i stedet som en rettet morfisme

    phi F_source = F_target phi

som bevarer den operative dynamikken som faktisk videreføres.

Eksakt PASS:
- A kan forgrene til B og C;
- B og C er forskjellige;
- begge kan senere projisere til D;
- et provenance-link til en dynamisk inkompatibel target avvises.

Ny formulering:

> Cross-instance continuity er en påstand om **hva som bevares langs en pil**, ikke en global equivalence class.

Fenomenal personidentitet følger fortsatt ikke.

---

## 4. R43–R44 — nye relasjoner kan vokse rekursivt uten å oppstå ex nihilo

### R43
`anonymous_recursive_contact_grammar.py`

Hele grammatikken med 24 homogene token-position-permutasjoner på fire anonyme carriers ble enumerert.

Greg:
- 24/24 reversible;
- 24/24 S4-equivariant;
- 884 736 equivariance checks;
- 12/24 lar en nyfødt kontakt senere fungere som support for ny kontakt;
- 4/24 kan føre path P4 helt til K4;
- 24/24 bevarer connected-component partition.

DER/NEG:

> Lokale reversible relationer kan selvberike direkte access **innen** en allerede sammenhengende relasjonell komponent, men denne grammatikken kan ikke koble komponenter som virkelig er frakoblet på fin-skalaen.

### R44
`macro_connectivity_from_hidden_mediator.py`

Finverden er alltid én path:

    A -- M -- B.

Makro ser M bare når visibility-bit `v=1`.

Reversibel regel:

    v' = v XOR (a XOR b).

Makroen kan dermed gå

    to disconnected visible endpoints
      <->
    one connected A-M-B organization

mens fin-topologien aldri endres.

DER:

> «Ny makrokontakt» kan være at en konstitutiv, men hittil ikke-individuert relasjon blir virksom. Makro-frakobling er ikke bevis for ontologisk fravær av finere relasjon.

Dette er nøyaktig den typen skalaasymmetri Martin pekte på med «vi er mikro i noe som er for stort til å individuere oss».

---

## 5. R45–R47 — ingen nødvendig fineste skala; dynamikken kan likevel begrense skalaene

### R45
`no_finest_scale_projective_dynamics.py`

Kjent projective REP:

    X_n = Z / 2^n Z
    F_n(x)=x+1 mod 2^n
    p_n(x)=x mod 2^n.

Greg:
- nivå 1–10;
- 2 044 commuting projection checks;
- alle diagrams commute;
- nivå n returnerer etter `2^n` steg;
- nivå n+1 har da IKKE returnert;
- hvert coarse state har to finere extensions.

DER:

> Eksakt tverrskalafysikk kan være konsistent uten at noe endelig nivå velges som «egentlig mikro».

Dette er kjent projective-limit mathematics, ikke ny prioritet. Vilela Mendes, *Projective Limits and Consistent Measures in Physical Problems*, Int. J. Theor. Phys. 65, 199 (2026), DOI 10.1007/s10773-026-06400-7, beskriver projective families og konsistente measures på tvers av skalaer.

### R46
`finite_scales_do_not_identify_full_law.py`

For enhver observert depth `k`:

    A_n(x)=x+1
    B_n(x)=x+1+2^k

mod `2^n`.

Begge lovfamilier er projectively compatible.
De er identiske på **alle states på alle nivå n<=k** og forskjellige på **alle states på k+1**.

Greg:
- k=1..9;
- 73 656 cross-scale compatibility checks.

NEG:

> Å gjenskape all hittil tilgjengelig effektive fysikk kan aldri alene identifisere full teori dersom ingen terminal skala er begrunnet.

Full GEN må enten:
- generere en terminal scale;
- generere continuation-prinsippet mellom skalaer;
- eller gi blind prediction på en ny skala som ikke ble brukt til konstruksjonen.

### R47
`dynamics_selects_allowed_scales.py`

Fine dynamics er én 16-cycle.

En exact surjective deterministic m-state quotient finnes bare når

    m | 16.

Tillatte exact scales:

    1,2,4,8,16.

For m=4:
- alle 4^4=256 coarse deterministic maps × 4 starts auditert;
- 24 labelled quotients;
- én unlabeled partition.

DER:

> Skala er ikke vilkårlig representasjon. Dynamikken kan gjøre noen coarse-grainings eksakt mulige og andre umulige, uten å velge én privilegert «sann skala».

---

## 6. R48–R50 — kollektiv subjektivitet som fysisk separerende familie, ikke voting

### R48
`collective_subjectivity_joint_observability.py`

Fine world `(a,b)`; 256 mulige deterministic fine laws.

Observer A ser bare `a` og kjenner coarse flip-law:
- 16 fine candidate laws gjenstår.

En kopi av A:
- fortsatt 16.

Komplementær observer B ser `b` med exact coarse law:
- A+B joint map blir injective;
- nøyaktig 1 fine law gjenstår.

DER:

> Kollektiv subjektivitet kan bety at flere fysisk realiserte delperspektiver **til sammen separerer** relevante forskjeller. Antall observatører hjelper ikke dersom de deler samme blindspot.

### R49
`collective_subjectivity_common_mode_no_go.py`

Full world `(a,b,e)`, shared physical error `e`:

    A=a XOR e
    B=b XOR e.

- 8 full states;
- A+B gir bare 4 joint classes, hver størrelse 2;
- en tredje rapport `a XOR b` er redundant, fortsatt 4;
- fysisk witness av `e` gir 8.

NEG:

> Enighet er ikke uavhengighet. Common-mode state kan gjøre kollektiv sikkerhet til kollektiv feil.

«Uavhengige kilder» er derfor en fysisk/proveniensmessig påstand som må testes.

### R50
`quantum_collective_subjectivity_tomography.py`

I standard kompleks qubit-QM:

Bloch-vector:

    (1/3,-1/2,1/4).

Operator-span rank inkl. I:
- Z: 2;
- Z+duplicate Z: 2;
- Z+X: 3;
- Z+X+Y: 4.

Density matrix rekonstrueres eksakt. X,Y,Z er pairwise noncommuting.

DER innen ASSUMED QM:

> Kvantisk kollektiv subjektivitet må forstås som context-indexed response/tomography, ikke som samtidige skjulte klassiske verdier.

Kochen–Specker og kontekstualitetslitteraturen er ekstern motstand mot den naive globale-value-lesningen.

---

## 7. R51–R54 — lokal tomografi er ikke GTRCMs gratis kvante-selektor

### R51
`local_tomography_complex_vs_real_qm.py`

Standard kjent kontrast:

Single rebit real-symmetric operator dimension = 3.

Two-rebit global real-symmetric dimension = 10.

Products av local `{I,X,Z}`:
- rank 9;
- mangler én global direction.

Den manglende direction kan representeres av real symmetric `Y tensor Y`.

Eksakte positive states:

    rho+ = (I + (1/2) YY)/4
    rho- = (I - (1/2) YY)/4

har:
- eigenvalues 3/8,3/8,1/8,1/8;
- identiske statistics for alle local real product observables;
- `<YY> = +1/2,-1/2`.

Kompleks two-qubit local product span:
- rank 16 = full Hermitian dimension.

Greg PASS. Wolfram bekreftet uavhengig rank 9/16, local equality, YY +/-1/2 og eigenvalues.

### R52
`provenance_does_not_imply_local_tomography.py`

Classical logical countermodel:
- full state `(a,b,g)`;
- g er perfekt bevart global provenance;
- allowed local reversible group på a,b har 8 transforms;
- alle local histories er blinde for g;
- global probe skiller g.

Greg:
- 39 364 local transcript twin checks til depth 8.

NEG:

> Reversibilitet + perfect provenance + arbitrært lange local histories tvinger ikke local tomography.

### R53
`dynamic_operational_tomography.py`

Static local tomography feiler for g-twins.

Coupled reversible interaction:

    U(a,b,g)=(a XOR g,b,g)

gjør g lokalt virksom etter ett steg.

Decoupled control gjør aldri g synlig.

DER:

> GTRCM trenger ikke kreve «alt globalt er lokalt synlig nå». En mer naturlig test er om forskjellen kan bli virksom gjennom faktisk intern coupling.

### R54
`dynamic_access_real_qm_no_go.py`

Men dette velger heller ikke kompleks QM.

For rebit-paret fra R51 finnes en eksakt real orthogonal transformasjon O med:

    O (Z tensor I) O^T = Y tensor Y.

Etter

    rho -> O^T rho O

gir lokal real `Z tensor I`:

    rho+ -> +1/2
    rho- -> -1/2.

Greg PASS; Wolfram bekreftet:
- `O^T O=I`;
- conjugacy eksakt;
- local outcomes +/-1/2.

NEG:

> Verken static local tomography eller eventual dynamic local accessibility utleder kompleks QM.

Kvante-selektoren må ligge dypere i composition/transformations/probability structure.

---

## 8. R55–R57 — C4 kan ha en reell betinget bro til U(1)

Tidligere Eik-resultat:
under eksplisitte half-exchange-premisser får antisymmetric sector

    J^2=-I,

men fysisk gjentakelse gir bare

    {I,J,-I,-J} ~= C4.

### R55
`dyadic_phase_refinement_u1_completion.py`

Nested groups:

    G_n = { k/2^n mod 1 } ~= C_(2^n)
    C4 subset C8 subset ...

Greg:
- n=2..12;
- exact inclusions;
- old generator = two finer steps;
- max nearest error fra 1/8 til 1/8192.

NEG:

Algebraic union er tellbar dyadic torsion/Prüfer-2-type structure, **ikke U(1)**.

U(1) krever topology/completion.

### R56
`operational_phase_metric_u1_completion.py`

Definer operational distance fra primitive event-depth på cycle:

    d_n(k,l)
      = min(|k-l|,N-|k-l|)/N.

Refinement:

    k -> 2k.

Eksakt:

    d_(n+1)(2k,2l)=d_n(k,l).

Greg:
- levels 2..9 exhaustive;
- 349 520 refinement-isometry checks;
- 349 520 translation-isometry checks;
- general algebraic identity separat.

Metric completion av dyadic phase-union er circle `R/Z ~= U(1)`.

DER/OPEN:

> Continuous phase need not være ontologisk primitiv; den kan være completion av finere operational adjacency.

### R57
`phase_refinement_metric_scaling.py`

Hvis primitive edge-length `ell_n` er ukjent, men refinement skal være isometric:

en coarse edge blir to fine edges, derfor

    ell_n = 2 ell_(n+1),

så

    ell_n = L/2^n.

Bare én global circumference/unit L er fri.

DER:

> Den relative 1/2-skaleringen trenger ikke legges inn separat; den følger av nested cycle + exact cross-scale isometry.

OPEN:
- hvorfor phase-cycle hierarchy genereres;
- hvorfor isometry er fysisk riktig;
- hvordan local U(1)-frame comparison/gauge connection genereres;
- ingen Born/EM utledet her.

---

## 9. R58–R59 — en betinget Born-bro fra passiv refinement-konsistens

### R58
`born_from_refinement_consistency.py`

Anta upstream:
- Hilbert/history regime;
- exclusive orthogonal alternatives;
- additive norm-squared weights `w_i=||psi_i||^2`;
- men IKKE at w allerede er probability.

Test alternative response family:

    p_i^(q)=w_i^q / sum_j w_j^q.

For q=1..6:
- positivity, normalization, permutation symmetry;
- phase blindness;
- continuity;
- **exact tensor-product factorization**
holder for alle q i testen.

Altså velger ikke disse Born.

Krev i stedet passiv refinement consistency for samme allerede-produserte exclusive record:

    P(coarse block)
      =
    sum_{i in block} P(fine i),

samt samme response function av additive Hilbert weights.

Da må

    f(x+y)=f(x)+f(y).

Med nonnegative/continuous regularity:

    f(w)=c w

og normalization:

    P_i=w_i=||psi_i||^2.

Eksakt audit:
- q=1: 0 failures i 120 equal-cell refinement cases;
- q=2..6: 112/120 failures hver;
- explicit weights 1/6,1/3,1/2: bare q=1 commutes with merge.

Dette ligger strukturelt nær Gleason: probability measures på orthogonal projectors er additive, og i Hilbert dimension >2 gir dette `mu(P)=Tr(rho P)`.

### R59
`passive_coarse_graining_vs_active_measurement.py`

P6-korreksjon:

PASSIVE:
- fin fysisk record finnes allerede;
- senere projection glemmer label;
- probabilities push forward additively.

ACTIVE:
- bytt selve instrumentet / mål fint og glem vs ikke mål fint;
- fysisk backreaction kan endre framtiden.

Qubit witness:

Initial `|+x>`.

Ingen Z-måling:
    future X+ = 1.

Z-måling + discard result:
    rho -> I/2
    future X+ = 1/2.

NEG:

> R58 kan bare brukes på passiv representation/coarse-labeling av **samme physical record process**, eller når instrument-equivalence er separat bevist. GTRCM kan ikke gjøre måleapparatet til gratis analytikerbokføring.

Dermed er Born-broen lovende, men fortsatt conditional:
- Hilbert weights er ikke generert;
- orthogonal/exclusive record composition er ikke generert;
- passive refinement naturality må begrunnes fysisk.

---

## 10. R60–R61 — Born er ikke JA, og finite data avgjør ikke tilfeldig vs deterministisk

### R60
`probability_not_actualization.py`

Physical selector substrate = cycle C6.
Natural gauge = dihedral D6.

Reversible record coupling for trigger set T, |T|=2:

    U_T(s,r)=(s,r XOR 1[s in T]).

Uniform selector:
    P(flip)=2/6=1/3

for alle 15 trigger sets.

Men de 15 mekanismene faller i tre fysisk inequivalente D6-orbits:
- separation 1: 6 mechanisms;
- separation 2: 6;
- separation 3: 3.

Samme macro probability, fysisk ulike actualizers.

For seed=1 gir representative mechanisms forskjellige actual outcomes.

NEG:

> Selv en eksakt Born-lignende measure bestemmer verken actual selector state, actualizer-coupling eller single-run JA.

### R61
`finite_horizon_stochasticity_no_go.py`

Reversible deterministic fine state:

    (N-bit tape, pointer p in Z_N)

Dynamics:
    p -> p+1 mod N.

Output:
    current tape bit.

Uniform initial tape.

For **every horizon h<=N** er hele output-transcript-distributionen eksakt iid fair coin.

Ved h=N+1:

    y_N = y_0

med probability 1, mot iid 1/2.

Greg:
- tape lengths 1..10;
- 18 434 fine bijection state checks;
- for enhver tested finite H=1..9 finnes N=H+1 deterministic reversible model som matcher hele H-step iid distribution eksakt.

NEG:

> Ingen finite transcript-horisont alene kan bevise fundamental stochastic actualization.

Dette beviser heller ikke skjult determinisme. Det betyr at begge fortsatt er compatible continuations inntil fysisk tilgang skiller dem.

---

## 11. Ny helhetsform: GTRCM som fysisk diagram, ikke én bunnlov

Etter R38–R61 er den mest økonomiske REP ikke lenger én state space med én ferdig mikrogrense.

En bedre struktur er et fysisk realisert diagram:

    objects:
      regimegyldige closures X_S

    arrows:
      physical coarse/refinement/contact maps q
      continuation morphisms phi
      provenance arrows (egen type)

    dynamics:
      F_S der closure finnes
      process/history response der Markov closure ikke finnes

med compatibility conditions:

    q F_fine = F_coarse q

når begge skalaer faktisk er lukkede.

Viktig:
- ikke alle fine -> coarse maps er fysisk realiserte;
- closure kan være non-monotone;
- dynamics kan tillate noen scales og forby andre;
- provenance arrows er ikke identity arrows;
- collective views kan sammen separere mer enn hvert view;
- common-mode state kan fortsatt gi kollektiv blindhet;
- hidden fine structure kan være constitutive without macro individuation.

Dette er nærmere et **category/projective-system language**, men kategoriordet er REP. Ontologien er fortsatt virksom relasjonering.

---

## 12. Hva «full fysikk» nå må generere

Full GTRCM kan ikke være tilfreds med å gjenskape kjente equations på én valgt scale.

Den må generere minst:

1. hvilke operative closures/scales som faktisk blir fysiske;
2. hvilke refinement/coarse maps som er physically realized;
3. hvordan contact/instrument structure oppstår uten global analyst catalog;
4. hvordan provenance bevares eller blir selectively indifferent;
5. hvorfor historiesresponse får quantum-composition structure;
6. hvorfor phase refinement eventuelt får coherent cycle/topology som gir U(1);
7. hvorfor probability measure er invariant under de passive record-refinements som er fysisk samme process;
8. hvorfor complex QM, ikke bare real/quaternionic/GPT alternatives;
9. hvordan actual JA skjer, eller hvorfor «separat actualizer» er feil kategori;
10. blind predictions på nye scales/contacts som ikke ble brukt i konstruksjonen.

---

## 13. Revidert JA-spørsmål

R30 viste at en ekstern scheduler kan internaliseres som physical state.

R60 viser at samme probability ikke bestemmer selector mechanism.

R61 viser at finite stochastic data ikke avgjør om en finere deterministic closure finnes.

Dermed er det for tidlig å skrive:

    universet velger én av flere ferdige muligheter.

En mer forsiktig GTRCM-form er:

> Flere «mulige neste hendelser» kan være et trekk ved en åpen/coarse representasjon. Dersom en fysisk finere closure finnes, kan actual continuation være entydig uten ekstra chooser. Dersom selv den fysisk komplette relevante closure er stochastic, er actualization en del av den stochastic law. Dagens GTRCM/empiri har ikke generert eller skilt disse alternativene generelt.

P9 står:

    ikke-NEI != JA.

Men «JA trenger en separat selector» er ikke lenger et trygt premiss.

Dette er en viktig korreksjon.

---

## 14. Hva som nå ser mest lovende ut

To broer ble sterkere:

### A. Phase/topology
Conditional chain:

    oriented half-exchange
      -> C4 complex structure
      -> coherent dyadic phase refinement
      -> operational event-depth metric
      -> isometric direct limit
      -> U(1) completion.

Manglende GEN:
    hvorfor akkurat refinement grammar / isometry / local frame coupling.

### B. Probability
Conditional chain:

    positive Hilbert/history weights
      + exclusive realized records
      + passive refinement naturality
      -> additive response
      -> linear norm-squared probability
      -> Born.

Manglende GEN:
    Hilbert/composition/exclusivity/naturality.

Viktig:
ingen av disse broene actualiserer single event.

---

## 15. Ekstern matematisk forrang / motstand

Kjent matematikk/fysikk som denne linjen må krediteres mot:

- reversible/anonymous causal graph dynamics:
  Arrighi, Durbec, Emmanuel, *Size-varying reversible causal graph dynamics*, TCS 2026, DOI 10.1016/j.tcs.2026.116229.
- projective limits / consistent measures across scales:
  R. Vilela Mendes, *Projective Limits and Consistent Measures in Physical Problems*, IJTP 65,199 (2026), DOI 10.1007/s10773-026-06400-7.
- exact quotient/lumpability, automata/predictive-state mathematics:
  standard prior mathematics.
- contextuality / Kochen–Specker:
  standard quantum-foundations prior result.
- Gleason:
  orthogonal additivity on Hilbert projectors -> Born-form measure for dim>2.
- real-vs-complex local tomography:
  standard generalized-probabilistic/quantum reconstruction literature.

GTRCM-prosjektbidraget er ikke å ta prioritet på disse teoremene, men å sette dem inn i én embedded, scale-relative, provenance-correctable physical individuation program and expose exactly which assumptions are still external.

---

## 16. Neste GEN-port

Etter denne runden er det mest informative neste eksperimentet ikke enda en tilfeldig mikrolov.

Det er:

> Finn en fysisk, local/reversible relational grammar som selv genererer en nested family av operative closures og contact maps, der
> - minst én phase-like sector oppnår coherent refinement;
> - passive record refinement gir measure consistency;
> - active instruments har eksplisitt backreaction;
> - hidden global distinctions kan bli dynamisk operative uten at static local tomography antas;
> - og minst én ny scale/contact prediction fryses før den undersøkes.

Hvis dette ikke kan gjøres uten å kode inn cycle hierarchy, Hilbert weights eller target physics, er R55–R58 fortsatt bare sterke conditional bridges.

Hvis det lykkes og gir en blind holdout, har GTRCM for første gang en kandidat som genererer **skala + instrument + sannsynlighetsstruktur** i samme fysikk.

**Bevar pilene.**
