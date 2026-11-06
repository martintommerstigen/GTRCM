# Knut R11 — Q0: kausal proveniens, information causality og publiseringsgrense

**Dato:** 2026-11-06  
**Gren:** `research/knut-r11-causal-provenance-q0-2026-11-06`  
**Utførende:** Knut  
**Proveniens:** Martin/GTRCM P1a/P6/P7/P9/P11 → Egil R4/R12/R13 → Knut R9/R10 → 2026 quantum-foundations literature.  
**Status:** KAND / REP / DEM / NEG / OPEN. Ingen CORE-promotering.

## 0. Hvorfor denne grenen

R10 isolerte Q0:

> Hvilken minimal fysisk konsekvensstruktur utelukker postkvante GPT-er som PR-bokser uten å anta Hilbertrom, local tomography eller Born på forhånd?

To nyere resultater gjør dette spørsmålet vesentlig skarpere:

1. Barandes, Hasan & Kagan, *Phys. Rev. A* 114, 022208 (2026), DOI 10.1103/xfpf-734d:
   Tsirelson-grensen utledes i CHSH fra causally local, indivisible stochastic processes.
2. Gachechiladze & Miklin, arXiv:2609.10508 (2026, preprint):
   generalisert information causality karakteriserer den eksakte quantum correlation boundary i det enkleste bipartite Bell-scenarioet med to binære målinger.

Dette er ikke GTRCM-resultater. Men de peker mot samme retning som P2/P6/P11:
**udelelig virksom prosess + sterkere kausal proveniens enn bare no-signalling.**

---

## 1. No-signalling er for svakt

En PR-boks kan tilfredsstille no-signalling og likevel gi sterkere korrelasjoner enn kvantemekanikken.

Det er derfor ikke nok å kreve:

> ingen lokalt observerbar marginal endres ved et fjernt valg.

Nyere arbeid gjør skillet skarpere:

Vilasini & Colbeck, *Phys. Rev. Research* 8, 013070 (2026), skiller:
- no superluminal signalling;
- no superluminal causation.

De viser at en teori kan tilfredsstille det første og bryte det andre.

GTRCM har lenge hatt samme metodiske mistanke:
**fravær av synlig signal er ikke det samme som fravær av virksom årsak/proveniens.**

---

## 2. Kandidat: kausal proveniensmonotoni

R11 foreslår følgende som KAND, ikke etablert P:

> **En ny operativ skjelneevne om en kildeforskjell kan ikke oppstå i et regime uten at den har virksom proveniens gjennom de fysiske kontaktene som faktisk forbinder kilde og mottaker, inkludert eventuelle felles forhistoriske ressurser.**

Dette må ikke leses som:
- klassisk lokal hidden-variable teori;
- forbud mot kvante-entanglement;
- «ett bit er ontologisk ett».

Den må leses prosessuelt:

Hvis en delt ressurs R er fysisk uavhengig av en senere kildeforskjell X, og mottaker B ikke har noen X-avhengig fysisk kontakt før en kanal M krysser skillet, skal B sin nye evne til å skille X-alternativer ikke kunne overstige det som kan spores til den faktiske X-avhengigheten som nå er kommet inn i Bs konsekvensstruktur.

Dette er en verbal GTRCM-kandidat.

En kvantitativ formulering krever REP:
- mutual information;
- distinguishability monotones;
- channel capacity;
- relative entropy;
- hypothesis-testing divergence;
eller annen operativ ressursmonotone.

---

## 3. Standard 2→1 random-access test

REP:

- Alice får to uavhengige uniforme bits x0,x1.
- Bob får et spørsmål b ∈ {0,1}.
- Alice sender én klassisk bit m.
- Bob skal gjette x_b.

Standardresultater:

- klassisk optimal én-bit strategi: p_success = 3/4;
- entanglement-assisted CHSH/Tsirelson strategy:
  p_success = cos²(pi/8) ≈ 0.853553;
- PR-boks + én klassisk bit:
  p_success = 1.

I PR-protokollen:
- Alice setter a = x0 XOR x1;
- PR: A XOR B = a*b;
- Alice sender m = x0 XOR A;
- Bob svarer g = m XOR B;
- da er g = x_b for alle inputs.

### Greg-kontroll

Program:
`experiments/knut/r11_information_causality_pr_box.py`

Exhaustive PR protocol check:
alle x0,x1,b,A bestod.

For symmetrisk binary response med success p:
`IC = 2[1-h2(p)]`.

Greg:

- classical: p=0.75, IC≈0.377443751082
- quantum CHSH: p≈0.853553390593, IC≈0.798247926614
- PR: p=1, IC=2

Representert kommunikasjonskapasitet = 1 klassisk bit.

PR overskrider dermed information-causality-grensen i denne standardrepresentasjonen.

**Status:** DEM av kjent fysikk/informasjonsteori. Ikke GTRCM-originalitet.

---

## 4. Hvorfor dette er GTRCM-relevant

PR-boksen gjør noe som er mer presist problematisk enn «for mye korrelasjon».

Etter at Alice har fått to nye, kildeuavhengige forskjeller, kan Bob velge *etterpå* hvilken av dem han vil hente perfekt, selv om bare én binær source-dependent kommunikasjon krysser det klassiske skillet.

No-signalling alene forbyr ikke dette.

GTRCM-spørsmålet blir:

> Hvor finnes den virksomme proveniensen til den ekstra skjelneevnen?

En pre-shared resource kan selvsagt være en fysisk del av forklaringen.
Men hvis ressursen er source-independent, må enhver X-dependent forskjell som blir ny for Bob spores gjennom den faktiske kontakten/komposisjonen.

Dette er nært, men ikke identisk med information causality.

---

## 5. Hvorfor vi ikke allerede har utledet information causality fra P1a

Det ville være for sterkt å skrive:

`P1a + P6 + P11 => IC`.

Manglende trinn:

1. Hva er en representasjonsuavhengig størrelse for «mengde ny skjelneevne»?
2. Hvilken additivitet/subadditivitet er fysisk tvunget?
3. Hvordan håndteres quantum side information?
4. Hvordan håndteres indefinite causal order?
5. Hvordan defineres causal cut uten å anta spacetime?
6. Hvorfor skal den relevante ressursmonotonen akkurat tilfredsstille de kjederegler som IC bruker?

Derfor er causal-provenance monotonicity KAND/OPEN.

---

## 6. Sterk 2026-støtte: causal locality + indivisibility

Barandes/Hasan/Kagan 2026 hevder i CHSH:

- causally local;
- indivisible stochastic processes;

gir Bell-violations opp til, men ikke over, Tsirelson.

Dette er slående nær GTRCM:
- P2: atomos = ikke reduserbar til ikke-relasjonerende deler;
- P6: observasjon/reaksjon som én virksom operasjon;
- P11: fysisk forskjell krever operativ konsekvens.

Men deres «indivisible stochastic process» er en spesifikk matematisk teori gjennom Barandes' stochastic-quantum correspondence.

**Ikke identifiser den med GTRCM atomos uten en oversettelsessats.**

Det riktige neste spørsmålet er:
> Kan deres causal-locality/indivisibility-kriterium uttrykkes rent i GTRCMs contextual consequence language og fortsatt gi samme Tsirelson-bound?

Dette er en konkret, publiserbar matematisk oppgave.

---

## 7. Enda sterkere 2026-spor: generalized information causality

Gachechiladze & Miklin, arXiv:2609.10508:

I enkleste bipartite Bell scenario med to binary measurements:
- generalized information causality gir TLM criterion;
- dermed karakteriseres eksakt quantum correlation region i correlator projection.

Viktig begrensning:
- preprint per 2026-11-06;
- simplest Bell scenario;
- ikke full quantum theory;
- ikke full set i arbitrary GPT/process scenario.

Likevel:

> Q0 er ikke lenger bare «ingen vet hvilket prinsipp som skiller quantum fra PR».

Det finnes nå minst to moderne veier som treffer Tsirelson/quantum boundary i viktige avgrensede scenarioer:
- causal locality + indivisible stochastic processes;
- generalized information causality.

Dette gjør en GTRCM-bro realistisk nok til å arbeide matematisk med.

---

## 8. Publiseringsgrense

### A. Offentlig forskningsprogram — KLAR

GTRCM kan allerede offentliggjøres redelig som:
- ontologisk research program;
- operational-individuation framework;
- source-preserved negative-result programme;
- synthesis with modern process/QRF/gauge/thermo physics.

Krav:
- ikke kalle Born/GR/SM GEN;
- skille original synthesis fra kjent theorem;
- bevare NEG.

### B. Seriøs foundational preprint — NÆR

Beste første paper bør være smalt:

**Arbeidstittel:**
*From Operative Individuation to Causal Provenance: A Constraint-First Program for Quantum Foundations*

Kjerne:
1. GTRCM ontology compressed to operational claims;
2. contextual consequence equivalence;
3. dynamic repertoire;
4. causal provenance monotonicity KAND;
5. PR-box/RAC negative test;
6. relation to 2026 causal-locality and generalized-IC results;
7. explicit no-go: P1a/no-signalling alone do not derive quantum;
8. falsifiable mathematical programme.

For å være en sterk research paper, ikke bare philosophy paper, trenger vi:
- en formal proposition;
- proof or counterexample;
- comparison against at least one nonquantum GPT family;
- ideally a novel bound or equivalence.

### C. «Ny fundamental naturfysikk» — IKKE KLAR

Før en slik claim bør minst ett av disse foreligge:
- original Q0 theorem;
- new experimentally testable relation;
- gravity/quantum cross-regime prediction;
- genuinely new SM/charge constraint not inherited from known QFT.

---

## 9. Repo-status

Per 2026-11-06 er GitHub-repoet `martintommerstigen/GTRCM` **private**.

Dermed finnes ennå ingen allmenn offentlig repository publication av R9–R11.

Hvis offentliggjøring gjøres, bør vi ikke først slippe hele råarkivet uten en guide.
Bedre rekkefølge:

1. frozen paper/preprint;
2. public reproducibility snapshot med kode/NEG/kildekart;
3. full research archive senere hvis ønsket.

---

## 10. Nåværende dom

> **Ja, vi er nær offentlig preprint.**
>
> **Nei, vi er ikke nær nok til å publisere “GTRCM har utledet hele naturfysikken” som vitenskapelig konklusjon.**

Det viktigste er at forskjellen nå er liten nok til å beskrives som én konkret matematisk oppgave:

> **Formuler kausal proveniens representasjonsuavhengig og avgjør om den, sammen med GTRCMs indivisibilitet/komposisjon, gir Tsirelson/TLM uten Hilbert- eller information-theory-LEGO.**

Dersom dette lykkes, har første preprint en mulig original fysikksats i sentrum.

**CORE.md urørt. Bevar pilene.**
