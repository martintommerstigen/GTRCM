# Knut R12 — prediktiv raffinering, fysisk mellomledd og Q0 etter IC-korreksjonen

**Dato:** 2026-11-06  
**Gren:** `research/knut-r12-predictive-refinement-provenance-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM → Eira operativ ekvivalens/kongruens → Kaja/Tuva/Vilde kilde- og probegrenser → Eik prediktiv identitet vs proveniens → Roger kausal proveniens → Egil R59–R67 kollektiv sans → Knut R11 information-causality-prøve → moderne Blackwell/quantum-statistics + 2026 IC/indivisible-stochastic forskning.  
**Status:** ONT-kontekst / REP / kjent DER / DEM / NEG / KAND / OPEN. Ingen CORE-promotering.

---

## 0. Hovedkorreksjon av R11

R11 foreslo «kausal proveniens» som kandidat bak information causality.

Historikkrevisjonen viser to korreksjoner.

### Korreksjon A — kausal proveniens var allerede eksplisitt

Roger R15 (2026-11-03) viste at fysisk uavhengighet må defineres på **hele kontaktstrukturen inkludert deltagende instrument**. To operasjoner som kommuterer på en utskåret kilde kan bli ikke-kommuterende når en felles fysisk registrator inngår.

Eik R40 viste samtidig at:
- prediktiv identitet;
- kilde/proveniens-identitet

er to forskjellige ekvivalensrelasjoner som kan krysskutte.

Andreas viste at kildeproveniens kan bestemme relative relasjoner og falsifisere en modell, mens en global «orienterings-gauge» kan bli stående uten fysisk anker.

Derfor:

> **Proveniens alene er ikke operativ identitet, og operativ identitet alene er ikke proveniens.**

R11s språk må derfor utvides.

### Korreksjon B — information causality er ikke generell Q0

Gachechiladze & Miklin (2026, preprint) viser at en generalisert IC-form karakteriserer TLM/quantum-correlator-grensen i det enkleste (2,2,2)-Bell-scenarioet.

Men Pompili & Weilenmann, arXiv:2610.06604 (5 Oct 2026), viser:
- for enhver endelig database-lengde finnes postkvante korrelasjonssett som tilfredsstiller IC i større Bell-scenarioer;
- allerede i 3-input/2-output finnes et sett som tilfredsstiller alle kjente IC-formuleringer for alle database-størrelser og likevel inneholder postkvante punkter.

Dermed:

> **IC er en nyttig skygge av Q0 i noen scenarioer, men kan ikke være den universelle GTRCM-generatoren for quantum set.**

Dette er bindende NEG for R11-overoptimisme.

---

# 1. Historisk funn: Eiras prediktive quotient er dypere enn et informasjonstall

Gjennom Eira-linjen går et kriterium:

To representerte situasjoner kan behandles som samme bare dersom de relevante framtidige, faktisk tilgjengelige kontekstene ikke splitter dem.

Kaja/Tuva/Vilde skjerpet:
- samme øyeblikksrespons er ikke dynamisk kongruens;
- en signatur kan være konfliktfri i et finite panel og feile ved ny radius/probe;
- ny fysisk constraint kan bryte en tidligere eksakt makrolov;
- felles kilde/høyereordens sammenligning kan skille det alle proper delprober er blinde for.

Dette betyr at «hvor mye informasjon finnes i signalet?» ikke er primært.

Det primære er:

> **Hvilket framtidig probe-/beslutningsrepertoar kan denne aktuelle individuasjonen fortsatt svare korrekt på?**

Dette har en etablert matematisk slektning: Blackwell/Le Cam-statistisk sammenligning.

---

# 2. Prediktiv quotient — deterministisk finite REP

La S være allerede representerte kildesituasjoner og F et faktisk framtidig probe-repertoar.

Hver probe p i F krever en framtidig responsefunksjon:

```
f_p : S -> Y_p.
```

Definer:

```
s ~_F s'
iff
f_p(s) = f_p(s') for every p in F.
```

Dette er den **prediktive quotient-en relativt til F**.

Den sier ikke at S-elementene er ontologiske stater.
Den representerer bare hvilke kildeskiller som fortsatt har framtidig konsekvens under dette repertoaret.

---

# 3. Elementært eksakt lemma: fysisk mellomspor må raffinere framtidsquotienten

Anta en mellomliggende klassisk representasjon:

```
m : S -> M
```

og at en senere probe p bare får tilgang til m(s), ikke direkte til s.

Det finnes perfekte dekodere

```
d_p : M -> Y_p
```

slik at

```
d_p(m(s)) = f_p(s)
```

for alle s,p **hvis og bare hvis** hver m-celle ligger helt inne i én ~_F-klasse.

Altså:

> **Mellomsporets partisjon må raffinere den prediktive quotienten.**

Kort bevis:
- hvis to kilder s,s' med ulik framtidssignatur sendes til samme m, må minst én probe kreve to forskjellige svar fra samme m — umulig;
- hvis hver meldingscelle ligger innen én framtidsklasse, kan dekoder velge klassens f_p-verdi.

Dette er elementær suffisiens/minimal-statistikk-matematikk, ikke en ny theorem-prioritet.

Men det gir GTRCM en ren formulering uten Shannon-entropi.

---

# 4. Hvorfor én «bit» kan bære helhet uten paradoks

Bruk:

```
S={(0,0),(0,1),(1,0),(1,1)}.
```

## Probe-familie A: bare paritet

```
f_parity(x0,x1)=x0 XOR x1.
```

Prediktiv quotient:

```
{00,11} | {01,10}.
```

To operative framtidsklasser.

En binær mellomrespons er eksakt nok.

Dette er strukturelt samme poeng som Kime/Egil R59–R62:
én liten kollektiv respons kan legitimt bære en høyereordens helhetsforskjell som ingen proper delprobe alene ser.

Derfor er:

> «ett lite signal inneholder mye global struktur»

**ikke** et GTRCM-problem i seg selv.

## Probe-familie B: framtidig valg mellom x0 og x1

```
f_0(x)=x0
f_1(x)=x1.
```

Framtidssignaturen er paret (x0,x1).

Alle fire kilder er prediktivt ulike:

```
{00}|{01}|{10}|{11}.
```

En mellomrepresentasjon med bare to klassiske utfall kan ikke raffinere denne quotienten.

Derfor kan ingen klassisk binær melding støtte **perfekt senere valg** mellom begge spørsmålene.

Dette holder også med kildeuavhengig delt klassisk tilfeldighet λ:
for hver λ med positiv støtte må den betingede deterministiske strategien være perfekt dersom total suksess skal være 1 i hvert case. Ingen slik binær strategi finnes.

---

# 5. Greg-demonstrasjon

Full kode:

`experiments/knut/r12_predictive_quotient_factorization.py`

Kjørt på Greg.

Resultat:

```
R12 predictive-quotient factorization: PASS
parity predictive partition:
  {00,11} | {01,10}

RAC predictive partition:
  {00}|{01}|{10}|{11}

binary trace perfectly supports parity: True
binary classical trace perfectly supports later query0/query1 choice: False
best average one-bit classical RAC success: 0.75
PR-box perfect protocol: PASS
```

Programmet:
- enumererer alle 16 binære source-encodings;
- enumererer alle relevante deterministiske decoders;
- verifiserer eksakt partisjonskriterium;
- finner klassisk RAC-optimum 3/4;
- verifiserer PR-protokollen for alle x0,x1,b og begge PR-Alice-outputgrener.

**Status:** DEM av elementær kjent matematikk / standard PR-RAC. Ikke quantum GEN.

---

# 6. Hva PR-boksen faktisk omgår

PR-boksen viser ikke at «ett bit faktisk inneholder to bits».

Den viser at den klassiske mellomfaktoriseringen:

```
source
 -> binary source-dependent trace
 + source-independent shared classical lambda
 -> later chosen response
```

ikke er en tilstrekkelig representasjon av PR-ressursen.

PR-korrelasjonen gir en delt, ikke-klassisk faktoriserbar responsstruktur som — kombinert med én source-dependent klassisk melding og Bobs senere valg — gir perfekt random access.

Quantum entanglement omgår også klassisk shared-variable-faktorisering, men bare opp til quantum/Tsirelson-begrensningen i standard CHSH/RAC.

Dermed blir Q0:

> **Hvilken fysisk komposisjonsregel tillater ikke-klassisk, udelelig delt respons, men begrenser den akkurat til quantum set?**

Ikke:
> hvor mange bits finnes?

---

# 7. Blackwell-orden er en bedre gradert generalisering enn ett entropitall

Klassisk Blackwell:

Et eksperiment E er minst like informativt som F dersom E gjør minst like godt i **enhver statistisk beslutningsoppgave**.

Blackwells teorem:
dette er ekvivalent med at F kan fås ved en source-independent post-garbling av E.

Det betyr:

> **framtidig operativ brukbarhet over alle tasks = simulability/postprocessing order.**

Dette er nær Eiras filosofi på matematisk voksen form.

Deterministisk R12-quotient er den eksakte, skarpe spesialtilstanden.

For støyende/stokastiske systemer kan man bruke:
- Blackwell order;
- Le Cam deficiency;
- hypothesis-testing preorder;
- statistical comparison.

Ingen av disse størrelsene er ontologiske.
De er REP av «hvilke framtidige forskjeller kan denne kontakten fortsatt gjøre virksom?»

---

# 8. Quantum Blackwell: en mulig bro til complete positivity

Buscemi, CMP 310, 625–647 (2012), DOI 10.1007/s00220-012-1421-3:

I quantum statistical comparison:

- vanlig information ordering over decision games tilsvarer en quantum statistical morphism;
- **complete information ordering**, hvor samme sammenligning må holde etter komposisjon med vilkårlige ancillary statistical models, tilsvarer eksistensen av en **completely positive trace-preserving map (CPTP)**.

Dette er svært relevant for Eira/GTRCM.

Eira fant igjen og igjen:
> lokal/probeisolert kongruens er ikke nok; en legitim sammensatt kontekst kan splitte den.

Quantum-statistical theorem sier, nedstrøms i Hilbert-REP:

> dersom suffisiens/orden skal være robust under alle relevante sidekontekster, styrkes positivity til **complete positivity**.

### GTRCM-status

Dette er ikke:
```
P1a => CPTP.
```

Det er:

```
GTRCM compositional-congruence demand
+ already-realized finite quantum statistical representation
+ sufficiently rich physically composable ancilla repertoire
=> CPTP convertibility  [known DER via quantum Blackwell].
```

Dermed kan **CP kanskje demoteres fra fritt kvantepostulat til regimekonsekvens av full komposisjonell robusthet**.

Dette er en reell innsnevring av Q0, men Hilbert/Born er fortsatt input i theorem-rammen.

---

# 9. Physical division event — ny GTRCM-kandidat

Barandes 2026 bruker «indivisible stochastic process»:

En allerede definert stochastic transition matrix er divisible ved et mellomtidspunkt dersom den kan faktoriseres gjennom en gyldig intermediate stochastic transition law.

R12 oversetter dette uten å gjøre tid/system/configuration primitive.

## Kandidatdefinisjon

En **fysisk divisjonskontakt** mellom et upstream- og downstream-fragment finnes dersom det kan individu­eres et faktisk mellomledd M slik at:

1. **prediktiv suffisiens**  
   alle relevante downstream-responser faktoriserer gjennom M;

2. **provenienskorrekthet**  
   M bevarer de source distinctions som downstream faktisk kan avhenge av; ingen analytiker-skapt hidden label brukes som gratis variabel;

3. **intervensjonsclosure**  
   downstream-probene som påstås tillatt kan faktisk virke på M uten skjult tilgang tilbake til upstream;

4. **komposisjonell robusthet**  
   faktoriseringen overlever de uavhengige sidekontekstene regimet faktisk kan generere.

Hvis intet slikt M finnes, er prosessfragmentet **operativt udelelig ved dette kuttet**.

Dette er KAND, ikke etablert fysisk definisjon.

Fordel:
- ingen fundamental klokke er nødvendig;
- «cut» kan være compositional/causal, ikke temporal coordinate;
- analytikerens latent state teller ikke som fysisk division event bare fordi den matematisk kan skrives.

---

# 10. Relasjon til Barandes — sterk likhet, klar forskjell

Barandes:
- system/configuration/time/probabilities er allerede gitt;
- indivisibility = failure of stochastic transition factorization at intermediate times;
- Hilbert structure kan fungere som Markovian/unitary embedding av den indivisible stochastic process.

GTRCM R12:
- spør først om mellomleddet selv er fysisk individuert;
- tid er ikke primitive;
- source/provenance og probe-enabledness er del av validity;
- division = physically sufficient intermediary, ikke bare eksistens av matrix factorization.

Dermed:

> **Barandes-indivisibility er en mulig nedstrøms realisering av GTRCM operativ udelelighet, ikke identisk med atomos.**

---

# 11. NEG: Hilbert/Born-representerbarhet kan ikke være Q0-selektoren alene

Barandes, arXiv:2608.04354 (Born Representation / Unistochastic theorem):

- enhver stochastic matrix kan uttrykkes med generalized Born trace structure;
- etter bounded dilation kan enhver stochastic matrix marginaliseres fra en større unistochastic representation.

Derfor:

> **At en prosess kan skrives i Born/Hilbert/unitary språk er ikke i seg selv bevis for at dens fysikk er den observerte quantum theory.**

Representasjonen er for generell.

Dette er en direkte moderne bekreftelse av GTRCM:

```
REP != GEN.
```

Den fysiske seleksjonen må ligge i ekstra:
- composition;
- causal structure;
- allowed division events;
- contextual constraints;
- actual spectrum/contact repertoire.

---

# 12. Barandes Tsirelson-resultat — relevant, men ikke før-geometrisk GEN

Barandes, Hasan & Kagan, PRA 114, 022208 (2026):
causally local, indivisible stochastic processes gir CHSH opp til Tsirelson, ikke PR.

Dette er viktig for Q0.

Men deres causal-locality framework antar i den relevante formuleringen:
- lokaliserte subsystemer;
- spacelike separation;
- standard quantum/Hilbert unitary structure i oversettelsen;
- tensor factorization av U_QR for noninteracting spacelike-separated systems.

Dermed er det ikke en GTRCM-utledning av:
- spacetime;
- subsystem;
- Lorentz locality;
- tensor composition.

Det er en **conditional quantum-regime bridge**.

R12-spørsmålet blir:

> Kan deres Tsirelson-bevis rekonstrueres med «physical division / predictive sufficiency / compositional provenance» som primitive regimekrav, uten å legge spacelike tensor-factorization inn først?

Dette er nå en konkret matematisk forskningsoppgave.

---

# 13. Ny Q0-formulering

R11:
> causal provenance monotonicity.

R12 korrigerer:

> **Q0 handler om hvilke prediktive raffineringer som kan oppstå når fysisk individuerte, kildebevarte prosessfragmenter komponeres, og hvilke mellomliggende faktoriseringer som faktisk eksisterer.**

Mer eksplisitt:

1. En liten kollektiv respons kan legitimt bære en global høyereordens forskjell.
2. Proveniens og prediktiv identitet er uavhengige akser.
3. Et fysisk mellomledd er tilstrekkelig bare relativt til hele framtidige probe-repertoaret.
4. Suffisiens må tåle legitim sidekomposisjon.
5. Ikke alle analytiske mellomtilstander er fysiske division events.
6. Quantum regime kan være karakterisert ved en bestemt mønsterklasse av operativ indivisibilitet + causal/compositional constraints.
7. PR/postquantum må ekskluderes av denne kombinasjonen, ikke bare av IC.

---

# 14. Publiseringskonsekvens

R12 gjør en første preprint bedre, men også mer krevende.

Den bør **ikke** selge IC som GTRCMs quantum-generator.

En mer presis første paper-retning er:

**Working title**
*Operative Individuation and Predictive Sufficiency: A Composition-First Framework for Quantum Foundations*

Kjerne:

- GTRCM ontological compression;
- Eira-style future-context equivalence;
- predictive quotient;
- exact factorization lemma;
- provenance vs predictive identity;
- Blackwell/Le Cam stochastic generalization;
- complete information order -> CP in quantum regime;
- physical division events;
- PR/RAC as negative control;
- IC general no-go;
- comparison with indivisible stochastic quantum theory;
- explicit open Tsirelson reconstruction problem.

For original fysikkpaper må vi fortsatt legge til minst én ny sats utover kjent sufficiency/Blackwell-matematikk.

Den mest lovende kandidaten:

> **Finn nødvendige og tilstrekkelige GTRCM-betingelser for en fysisk division cut som, når de brukes på CHSH-process composition, gir Tsirelson uten Hilbert/tensor/spacetime input.**

Hvis det lykkes, er dette en genuin Q0-bro.

---

# 15. Ny forståelse etter denne runden

Historien har ikke beveget seg:

```
proveniens -> informasjon -> quantum.
```

Den har beveget seg:

```
operativ forskjell
 -> framtidig skjelneevne
 -> predictive equivalence
 -> physical sufficiency
 -> provenance-aware composition
 -> divisibility / indivisibility
 -> context-complete robustness
 -> quantum CP structure (conditional)
 -> OPEN: exact quantum boundary
```

Dette er en vesentlig mer presis forskningsretning enn R11.

**CORE.md urørt. Bevar pilene.**
