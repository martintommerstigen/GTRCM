# Knut R15 — generert repertoar, ikke maksimal effect space

**Dato:** 2026-11-06  
**Gren:** `research/knut-r15-generated-repertoire-not-maximal-effects-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM P9/P11 → Kaja enabledness → Yrsa generated probes → Eik actual vs nominal access → R12 physical sufficiency → R14 compositional admissibility → GPT operational restrictions / process theories.  
**Status:** KAND / REP / kjent operasjonell matematikk / OPEN. Ingen CORE-promotering.

---

## 0. Problemet R14 etterlot

R14 foreslo:

> En operation er fysisk admissible bare dersom den overlever alle faktisk genererbare sidekontekster hvor operationen og konteksten kan settes sammen.

Men dette er ikke nok til å definere `Gamma_actual`.

Hvis analytikeren først velger hele `Gamma_actual`, kan all naturfysikk være skjult i dette valget.

Vi trenger derfor skille:

```
mathematical admissibility
!= compositional consistency
!= actual generability
!= actual occurrence.
```

---

# 1. P9 peker mot generativ closure, ikke no-restriction

P9:

```
NEI != not-NEI != JA.
```

Derfor:

- en operation som ikke er matematisk utelukket er ikke automatisk tilgjengelig;
- en operation som er compositional consistent er heller ikke automatisk tilgjengelig;
- fysisk repertoar må komme fra faktisk virksom organisering.

Dette betyr:

> **State space bestemmer ikke automatisk effect space.**

GPT-litteraturen har allerede påpekt at no-restriction hypothesis mangler generell operasjonell begrunnelse.

Filippov, Gudder, Heinosaari & Leppäjärvi (2020) viser at fysiske restrictions on meters kan være meningsfulle og at slike restrictions må være lukket under simuleringer som faktisk kan bygges, som mixing og classical post-processing.

Dette er nær GTRCM, men de starter med system/state/effect-representasjon.

---

# 2. Kandidat: Gamma_gen som minste fysisk genererte closure

La `G_t` være et valgt REP av de operation/contact generators som faktisk er etablert ved nåværende virksomhet.

Definer `Gamma_gen(G_t)` som det minste repertoaret som inneholder `G_t` og er lukket under **fysisk implementerbare** kombinasjoner som allerede finnes i regimet.

Avhengig av regimet kan dette inkludere:

- sekvensiell komposisjon;
- sideordnet/parallel komposisjon;
- classical mixing dersom en faktisk randomizer finnes;
- coarse-graining dersom records faktisk kan glemmes/samles;
- conditional feedback dersom outcome-record faktisk finnes;
- relabeling dersom relabeling bare er representasjon;
- limits bare når approximation kan gjøres fysisk.

Det inkluderer ikke automatisk:

- alle affine maps;
- alle positive maps;
- alle mathematically possible effects;
- all ancillas i et pre-given Ω;
- en operation bare fordi analytikeren kan skrive den.

---

# 3. Dynamic Gamma

Ny fysisk kontakt kan etablere en ny generator:

```
G_t -> G_{t+1}=G_t union {g_new}.
```

Da kan repertoaret vokse:

```
Gamma_gen(G_t) subset Gamma_gen(G_{t+1}).
```

Men selv denne inclusion er bare REP dersom nye generators også endrer gamle operationer, constraints eller compositional interfaces.

Mer generelt kan repertoaret:
- vokse;
- krympe;
- reorganiseres;
- få nye incompatible contexts.

Dette er Kajas «history changes enabledness» og Yrsa «generated probe» på physics-nivå.

---

# 4. Quantum illustration

Anta et regime hvor alle faktisk etablerte primitive transformations er CPTP.

Kjente closure facts:

- composition of CPTP maps is CPTP;
- tensor product of CPTP maps is CPTP;
- convex mixture of CPTP maps is CPTP;
- quantum instruments are built from CP trace-nonincreasing events whose sum is CPTP.

Dermed vil standard fysisk closure ikke plutselig generere transpose map T som local quantum channel.

T er:
- pointwise positive;
- mathematically writable;
- not completely positive.

R14 viste at `T tensor I` feiler på Bell state.

Så:

> **Transpose trenger ikke først eksistere som “mulig fysisk operation” som naturen senere forbyr. Den ligger bare utenfor det genererte quantum-operation repertoaret.**

Dette er P9 i mer presis form.

---

# 5. Viktig korreksjon: utenfor Gamma betyr ikke metafysisk umulig

Hvis en operation ikke ligger i dagens `Gamma_gen`, følger ikke:

> den kan aldri eksistere noe sted eller i noe senere regime.

Det følger bare:

> dagens operative organisering har ingen kildebevart vei som gjør den til en fysisk tilgjengelig operation.

Ny kontakt kan endre dette.

Dermed unngår GTRCM både:
- no-restriction;
- dogmatisk lukket possibility space.

---

# 6. Lov som generated closure + obstructions

R10 beskrev laws som robuste begrensninger på composition.

R15 skjerper:

Et regime kan representeres gjennom:

```
generators G
+
allowed compositions
+
relations / equivalences
+
obstructions / NEI
```

og den effektive fysikken er den genererte process structure modulo operative equivalence.

Dette ligner en generated process/category presentation.

Men kategoriobjekter/systemtyper er allerede REP; GTRCM ontologi ligger før dem.

### Skjematisk

```
actual contact generators
      |
      v
physical composition
      |
      +--> generated new probes/processes
      |
      +--> compositional contradictions -> NEI
      |
      +--> operational equivalences -> quotient
      |
      v
regime law / repertoire
```

---

# 7. Hvor dette møter Riss

Riss' nye particle/gauge-fysikk følger samme arbeidsform:

- observerte particle reactions = actual generators;
- closure/conservation analysis finner invariants;
- Wilson loops = composed contacts;
- new q-like probe distinguishes laws old probe family could not;
- anomaly cancellation = compositional obstruction;
- charge ratios = surviving relations after consistency constraints.

Dermed er Riss' metode allerede nær R15:
ikke «skriv alle possible processes», men la faktiske reactions/operations generere constraints og utvid repertoaret med nye probes.

---

# 8. Hvor dette møter amplitude bootstrap

On-shell bootstrap:

- start from allowed particle/excitation content and low-point amplitudes;
- demand factorization/unitarity/locality-like consistency at higher point;
- larger compositions force coupling relations.

R10:
spin-1 -> Yang-Mills-like structure;
spin-2 -> universal coupling under soft consistency.

R15-lesning:

> **law structure is generated by closure pressure on actual composable amplitudes, not chosen from a complete catalog of all laws.**

Dette er fortsatt conditional på spectrum/kinematics.

---

# 9. Q0 etter R15

R11 prøvde:
```
scalar information principle -> quantum.
```

R12–R15 peker nå mot:

```
actual generators
 -> predictive quotient
 -> physical sufficiency/division
 -> generated composition repertoire
 -> context-complete admissibility
 -> obstructions
 -> stable process class
```

Quantum set må eventuelt komme ut som en stable class i denne bootstrapen.

Men:

> **Vi har ennå ingen theorem som sier at denne constructionen fra GTRCM-minimum gir akkurat quantum og ikke en postquantum GPT.**

Dette er fremdeles Q0.

---

# 10. Ny publiseringsmessig kjerne

R15 gjør første paper mindre spekulativt dersom det formuleres som et program om **generated operational repertoire** fremfor «derive quantum from ontology».

Arbeidstittel:

**Operative Individuation, Generated Repertoires and Compositional Admissibility**

Mulig originalt bidrag:
- skille maximal admissibility fra generated physical availability;
- predictive quotient + provenance + physical division;
- actual-Gamma-relative complete admissibility;
- vis hvordan kjente CP/GPT-preservability results er regimeinstanser;
- derive falsifiable consequences in a chosen GPT family.

Den siste linjen mangler fortsatt for physics novelty.

---

# 11. Neste harde spørsmål

> **Finnes det en minimal, ikke-sirkulær generatorregel for Gamma som kan startes fra faktiske Bell/process data og som genererer quantum-compatible operations, men ikke postquantum OST/PR operations?**

Dette er nå skarpere enn:
> «hvorfor quantum?»

Det spør:
> **hvilke operationer kan faktisk bygges fra hvilke kontakter, og hvilke apparent operations krever en skjult oracle/ungenerated effect?**

Dette er en mulig Q0-lovselektor.

**CORE.md urørt. Bevar pilene.**
