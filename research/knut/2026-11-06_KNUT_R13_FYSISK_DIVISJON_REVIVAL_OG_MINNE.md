# Knut R13 — fysisk divisjon, skjelneevne-revival og instrumentrelativt minne

**Dato:** 2026-11-06  
**Gren:** `research/knut-r13-physical-division-and-revival-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM → Eira operativ kongruens → Kaja historie/enabledness → Eik prediktiv identitet/proveniens → Egil kollektiv sans → Knut R12 predictive quotient → Blackwell/data-processing → moderne quantum non-Markovianity/process tensor.  
**Status:** ONT-kontekst / REP / kjent DER / DEM / NEG / KAND / OPEN. Ingen CORE-promotering.

---

## 0. Hovedspørsmål

R12 introduserte et kandidatbegrep om **fysisk divisjonskontakt**:

Et mellomledd M teller som fysisk deling av en prosess bare dersom det faktisk er:
1. prediktivt tilstrekkelig for relevante downstream-responser;
2. provenienskorrekt;
3. interventionelt lukket nok til at downstream-prober virker på M, ikke gjennom skjult oracle til upstream;
4. robust under sidekontekstene regimet faktisk kan generere.

R13 spør:

> **Hva skjer når et påstått mellomledd mister en kildeforskjell, men en senere respons gjør den sterkere skjelnelig igjen?**

Dette gir en eksakt data-processing-test av om mellomleddet virkelig kan bære hele prosessens relevante fysiske videreføring.

---

# 1. Minimal eksakt modell

La en allerede representert binær kilde være X∈{0,1}.

Synlig mellomrespons Y:

```
K_XY =
[[3/5, 2/5],
 [2/5, 3/5]].
```

Sluttrespons Z:

```
K_XZ =
[[9/10, 1/10],
 [1/10, 9/10]].
```

Total variation mellom kildebetingede responser:

```
D_Y = TV(P(Y|X=0), P(Y|X=1)) = 1/5.
D_Z = TV(P(Z|X=0), P(Z|X=1)) = 4/5.
```

Sluttresponsen er altså fire ganger sterkere til å skille kildeforskjellen enn det synlige mellomleddet.

---

# 2. Data-processing NEG: Y kan ikke være et komplett Markov-mellomledd

Hvis X→Y→Z var en full source-independent Markov-faktorisering, måtte det finnes en stokastisk kanal Q med

```
K_XY Q = K_XZ.
```

Siden K_XY er invertibel er den lineære kandidaten unik:

```
Q =
[[ 5/2, -3/2],
 [-3/2,  5/2]].
```

Den har negative elementer og er ikke en stokastisk kanal.

Samme konklusjon følger fra data processing:
enhver klassisk stokastisk post-processing kan bare redusere total-variation-skjelneevne, ikke øke den fra 1/5 til 4/5.

Dermed:

> **Y alene er ikke prediktivt tilstrekkelig som fysisk divisjonskontakt mellom X og Z.**

Dette betyr ikke ennå at «informasjon strømmet tilbake fra miljøet».

Det betyr bare at Y-only-cut er fysisk ufullstendig dersom modellen for X og Z er riktig.

---

# 3. Analytikerens reparasjon: legg historien inn i skjult tilstand

Definer et større mellomledd:

```
M=(X,Y).
```

Kilden X bevares altså eksplisitt i latent state.

Da:

- X→M er en gyldig stokastisk kanal;
- M→Y «glemmer» X;
- M→Z bruker den bevarte X-komponenten;
- eksakt X→M→Z faktoriserer K_XZ.

I modellen har:

```
TV(M|X=0, M|X=1) = 1.
```

Så skjelneevnen var aldri borte i den utvidede representasjonen.

### Greg-kontroll

Full kode:
`experiments/knut/r13_physical_division_hidden_history.py`

Kjørt på Greg:

```
R13 physical-division sanity check: PASS
TV at visible intermediate Y: 1/5
TV at final Z: 4/5
visible distinguishability revival factor: 4
unique linear Y->Z candidate Q:
  [5/2, -3/2]
  [-3/2, 5/2]
Q stochastic: False
hidden-history M=(X,Y) factorization exact: True
TV in hidden M: 1
```

Dette er elementær data-processing/faktorisering, ikke ny matematikk.

---

# 4. GTRCM-poenget: matematisk dilatasjon er ikke fysisk divisjon

Analytikeren kan alltid forbedre Markovskhet ved å legge mer historie inn i «state».

I ekstremet kan hele fortiden puttes inn.

Da blir spørsmålet:

> **Finnes den ekstra variabelen som en virksom fysisk individuasjon ved kuttet, eller er den bare analystens bokføring?**

Hvis X faktisk er bevart i:
- miljø;
- apparat;
- register;
- korrelasjon;
- annen kontaktstruktur;

og senere fysisk kan påvirke Z, har vi en kildebevart vei.

Hvis ikke, kan `M=(X,Y)` være matematisk korrekt som latent modell uten å være en fysisk forklaring.

Dette er dynamisk REP≠GEN.

---

# 5. Revival ≠ automatisk backflow

Moderne quantum non-Markovianity bruker ofte økt trace-distance som witness på revival av distinguishability.

Men:
Goswami mfl., PRX Quantum 6, 020316 (2025), DOI 10.1103/PRXQuantum.6.020316, viser at:
- information revival;
- genuine environment-to-system backflow

må skilles.

De konstruerer «noncausal revivals» som kan oppstå uten faktisk backflow slik begrepet vanligvis forstås og gir en strengere kausal betingelse for genuin tilbakeflyt.

GTRCM-lærdom:

> **En revival falsifiserer en utilstrekkelig mellomrepresentasjon; den identifiserer ikke alene kildepilen som forklarer revivalen.**

Proveniens må måles separat.

Dette er direkte kompatibelt med:
- Andreas source-truth gauge;
- Eik predictive identity vs provenance;
- Roger R15 participating-register result.

---

# 6. Instrumentrelativt minne er allerede etablert quantum physics

Taranto, Pollock, Milz, Tomamichel & Modi, PRL 122, 140401 (2019):

Quantum Markov order må defineres i forhold til instrumentene som brukes til å probe prosessen.

De viser blant annet:
- det finnes ikke non-Markovian quantum processes med finite Markov order relativt til **alle** mulige instruments;
- samme prosess kan vise svært forskjellige memory effects med forskjellige instruments.

Dette er videre utviklet i process-tensor-formalismen.

GTRCM-lesning:

> **«Har prosessen minne?» er ikke full fysisk påstand før vi sier hvilken kontakt som kan gjøre hvilken historisk forskjell virksom.**

Dette er bemerkelsesverdig nært Eiras/Kajas eldre GTRCM-resultater, men er etablert quantum-stochastic fysikk og skal krediteres deretter.

---

# 7. Ny kandidat: fysisk Markov-cut som individuasjon

R13 foreslår:

Et kutt `U | M | D` er en **fysisk Markov-divisjon relativt til Γ** hvis:

### A. Suffisiens
For alle tillatte downstream-prober i Γ er upstreams relevante innflytelse på downstream fullt mediert av M.

### B. Causal break / intervention
Det finnes faktiske inngrep på M som kan bryte upstream→downstream-avhengigheten på den måten teorien hevder, uten skjult tilgang rundt M.

### C. Proveniens
Forskjeller som downstream senere bruker kan spores gjennom fysiske kontakter som er del av M eller dens faktisk tilkoblede environment-individuasjon.

### D. Context robustness
Divisjonen består når de uavhengige sidekontekstene regimet faktisk kan generere legges til.

### E. No resurrection without route
Hvis en relevant source-distinguishability monotone øker downstream relativt til M, må enten:
- M være ufullstendig;
- en sidekanal/environment bære forskjellen;
- instrumentet selv introdusere relevant forskjell;
- eller antatt causal structure være feil.

Dette er KAND.

---

# 8. Quantum/classical grense — mulig ny forståelse

En klassisk Markovbeskrivelse er ikke fundamentalt «klassisk fordi den bruker sannsynligheter».

Den er klassisk-Markovsk relativt til et regime når det finnes fysisk individuerte mellomledd som gjør relevante framtidige responser betinget uavhengige av den eldre historien.

Quantum process tensor viser at:
- slike causal breaks kan være instrumentspesifikke;
- andre instruments kan gjøre skjult historie virksom igjen.

Dermed kan overgangen:

```
history-laden / operationally indivisible
        ->
robust physical records
        ->
approximately sufficient intermediate individuations
        ->
classical/Markov effective regime
```

være mer fundamental enn:
```
quantum -> collapse -> classical.
```

Dette er en GTRCM-KAND, ikke etablert derivation of classicality.

Men den binder:
- P7 history;
- P6 participating observation;
- Eira congruence;
- decoherence/objective record;
- process tensor Markov order;
- Barandes indivisible processes.

---

# 9. Born/Hilbert-gapet bør splittes

R12 + Barandes/Calvo indikerer at «kan prosessen skrives med Born/Hilbert/unitary mathematics?» er for svakt:

generelle stochastic laws kan få Born-like / unistochastic dilated representations.

Derfor bør Q-porten deles:

## Q-REP
Hvorfor er Hilbert/Born en så effektiv og universell representasjon av den operative quantum process class?

## Q-PHYS
Hvilke fysiske process constraints velger den observerte quantum class fremfor:
- classical Markov;
- arbitrary stochastic history;
- PR/postquantum GPT;
- andre mathematically representable process classes?

## Q-RATE
Hva velger de faktiske coupling/rate/amplitude relations i ett konkret interaction regime?

Egil R26 står:
selv full quantum linearity/unitarity/Born velger ikke interaksjonens faktiske theta/rate.

Dermed er Q-RATE en selvstendig fysikkgjeld.

---

# 10. Hva R13 faktisk har lært

Før:
> Q0 kan kanskje være information-causality/provenance-bound.

Etter:
> Den riktigere kjernen er om en påstått mellomliggende individuasjon er **fysisk sufficient for all relevant future consequence** og om enhver senere revival har en bevarbar physical provenance route.

Dette er bredere enn Shannon-informasjon og passer både:
- klassisk stochastic process;
- quantum process tensors;
- hidden-history models;
- GTRCM dynamic probe repertoire.

Kandidatkjede:

```
operative difference
 -> predictive quotient
 -> physical intermediary sufficiency
 -> source/provenance-aware composition
 -> physical divisibility / indivisibility
 -> instrument-relative memory
 -> robust record / emergent Markov cut
 -> effective classicality
```

Q0 er fortsatt OPEN, men har fått et fysisk skarpere mål.

---

# 11. Neste harde steg

R13 viser bare hva en fysisk divisjon **ikke** kan være.

Neste spørsmål:

> **Kan man formulere en representation-independent composition law for physical division cuts som er sterk nok til å ekskludere postquantum correlations, men svak nok til å tillate quantum indivisibility, uten primitive spacetime/tensor-product/Hilbert assumptions?**

Dette er den egentlige Q0-satsen vi mangler.

Mulige verktøy:
- Blackwell/Le Cam experiment order;
- process-tensor causal breaks;
- generalized probabilistic process theories;
- causal compatibility / network inflation;
- contextual equivalence in process categories.

Ingen av dem får bli ontologisk P0.

**CORE.md urørt. Bevar pilene.**
