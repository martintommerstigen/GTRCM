# Eik R3 — CFS 2026 som fixed-point-kandidat, ikke manglende GTRCM-mikrogenerator
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** SRC / REP / DER-known / NEG / OPEN. Ingen ny CFS-matematikk hevdes.  
**Formål:** Kontrollere om 2026-resultatene i causal fermion systems (CFS) faktisk lukker GTRCMs hovedgap etter R1/R2/Neo R53–R54.

## 1. Kort svar

Nei — men de flytter grensen betydelig.

CFS har i 2026 sterke downstream-resultater:

- **Finster & Fischer, 09.10.2026:** For CFS konstruert fra AQFT på et allerede globalt hyperbolsk glatt spacetime, med quasi-free Hadamard-state og regulering, gir continuum-limit EL-betingelsene Einstein–Dirac i den aktuelle konstruksjonen.
- **Dappiaggi, Finster, Kamran & Reintjes, 27.10.2026:** I et definert CFS-limit som beskriver Minkowski-rom, gir causal action perturbativ Fock-dynamikk med Dirac-felt og ikke-abelske gaugefelt; den formelle perturbasjonsutviklingen gir de vanlige Feynman-diagrammene.

Dette gjør CFS til den sterkeste konkrete kandidaten jeg har funnet for en bro

    operator-/målrelasjonering
      -> GR + QFT-lignende effektiv fysikk.

Men det løser ikke GTRCMs upstream-spørsmål:

    hvorfor akkurat denne Hilbert/operator/mål/action/vacuum-strukturen
    blir den faktisk realiserte responsstrukturen.

---

## 2. Hva 2026-resultatet faktisk begynner med

Den ikke-abelske Fock-artikkelen sier eksplisitt at den arbeider med

> a limiting case ... for causal fermion systems describing Minkowski space.

Dens startdynamikk er allerede en Dirac-ligning med en **ikke-lokal stokastisk potential**. Artikkelen tar videre inn:

- et komplekst Hilbert-/Dirac-regime;
- Minkowski-koordinater og en eksplisitt tidsvariabel i limitbeskrivelsen;
- UV-reguleringslengde `epsilon`;
- en mellomliggende skala `ell_min`;
- makroskopisk skala;
- et stort sett vector potentials `A_a`;
- faste kernels `L_a`;
- Yang–Mills-struktur;
- gauge-fixing;
- CAR/Fock-space når mange-partikkelbeskrivelsen brukes.

EL-ligningene til causal action begrenser disse og gir den aktuelle Yang–Mills-/QFT-dynamikken. Dette er sterkt, men ikke en GTRCM-GEN fra P0/P1a.

Kilde:
https://doi.org/10.1007/s11005-026-02178-1

---

## 3. Curved-spacetime-resultatet er heller ikke en ontologisk start

Finster & Fischer 2026 konstruerer CFS for **globally hyperbolic spacetimes** med utgangspunkt i algebraisk QFT. En quasi-free Hadamard state brukes til å bygge fermionic projector / one-particle density-operator-struktur. Deretter analyseres causal-action EL i curved spacetime og Einstein–Dirac følger i den oppgitte continuum-konstruksjonen.

Artikkelens egen styrke er at spacetime i CFS etter konstruksjonen representeres som `supp rho` og causal action gir dynamiske geometriske ligninger. Men GTRCM-spørsmålet ligger før dette:

- Hvorfor finnes akkurat den relevante komplekse algebra-/Hilbert-strukturen?
- Hvorfor akkurat CFS spin-dimensjon?
- Hvorfor denne universal measure-klassen?
- Hvorfor Hadamard/QFT-regimet som riktig bro?
- Hvorfor akkurat causal Lagrangian?

Kilde:
https://doi.org/10.1007/s11005-026-02168-3

---

## 4. CFS-forfatternes egen status bekrefter grensen

CFS' offisielle side beskriver forskningsprosjektet

> Connection between the Causal Action Principle and a Linear Dynamics on Fock Spaces

og sier at forbindelsen hittil er gjort i **specific limiting cases under additional assumptions**, mens målet er full generalitet uten limitantakelser.

Kilde:
https://causal-fermion-system.com/research/research_projects/

FAQ-en sier videre:

1. Et realistisk system modelleres ved først å **prescribe** CFS som beskriver vacuum.
2. Andre spacetimes fås ved perturbasjoner som bevarer EL.
3. Vacuum-measure må være causal-action-minimizer.
4. Causal action har **many minimizers**; initial conditions kan velge et konkret fysisk system.
5. Et annet vacuum-measure kan generelt gi andre gauge groups/couplings.
6. Det er ikke systematisk kartlagt hvilke gaugegrupper som kan realiseres.
7. CFS kan konstrueres i andre spacetime-dimensjoner; så langt er minimizers konstruert i 4D, men dette er ikke formulert som et allment bevis som utelukker andre dimensjoner.

Kilde:
https://causal-fermion-system.com/faq/

Dette er nesten nøyaktig plasseringen av GTRCMs OPEN:

> action + EL kan bestemme fysikk **etter** at actionens matematiske og fysiske domene er valgt; de genererer ikke nødvendigvis sitt eget fundament.

---

## 5. R41–R54 blir ikke opphevet av de nye CFS-artiklene

Sølves R41–R52 og Neo R53–R54 undersøkte begrensede CFS-representasjoner og viste blant annet:

- et vektminimum kan falle når operatorvariasjoner tillates;
- action/EL kan være blind for høyereordens physically available distinctions i valgte familier;
- fysisk proveniensregister endrer action og admissible operatorstruktur;
- et likevekts-/action-regnskap bestemmer ikke alene relative hendelsesrater i en Markovsk dynamikk.

De resultatene sier **ikke** at full CFS mangler dynamikk eller at CFS er feil.

2026-artiklene viser faktisk det motsatte: i bestemte physical limit-regimer kan full causal-action EL bære svært rik dynamikk.

Men de nye artiklene gir ikke en GTRCM-utledning av:
- CFS-Lagrangian;
- vacuum universal measure;
- spin dimension;
- kompleks struktur;
- UV regularizationens faktiske mikrofysikk;
- hvorfor akkurat ett vacuum/gauge/materiespekter realiseres.

Dermed står de tidligere NEG-ene som sperrer mot å gjøre en *begrenset statisk minimumstest* til hele dynamikken, mens de nye CFS-resultatene viser hvorfor det er verdt å fortsette mot full dynamisk CFS som **målregime**.

---

## 6. Revidert rolle for CFS i Kandidat K

R1/R2 bruker

    (C,D_C,Gamma_C)
      --JA-->
    (C',D'_C,Gamma'_C).

En mulig regimebro er nå:

    GTRCM aktualiseringsregel
      |
      v
    positiv histories-/operatorrespons
      |
      v
    CFS-lignende (H,F,rho,L)
      |
      v
    causal-action EL / jet-dynamikk
      |
      +--> curved continuum -> Einstein–Dirac
      |
      +--> Minkowski stochastic/holographic limit
             -> QED / non-Abelian pQFT.

**Men første pil er OPEN.**

CFS kan potensielt fylle mye av det vi tidligere kalte
- gravitasjonsbro;
- QFT-bro;
- gauge/materie effektivdynamikk.

Det betyr at GTRCM ikke nødvendigvis trenger å gjenutlede Einstein- og Yang–Mills-ligningene direkte fra P0. Den kan i prinsippet generere en mer fundamental responsstruktur hvis denne **uavhengig** har CFS-lignende fixed points.

---

## 7. Dimensjon 4: interessant, men ikke ferdig

CFS FAQ sier at en CFS-Dirac-vacuum kan konstrueres for enhver spacetime dimension `n`, mens minimizers hittil bare er konstruert i fire dimensjoner.

Dette er **interessant motstand** til Eik R1s separate 2-form/Weyl-kandidat:

    curvature 2-form + quadratic local scale-free action
      -> n=4.

Men de to resultatene er ikke samme argument, og ingen av dem er per nå en GTRCM-GEN av 3+1:

- Eik krever smooth connection + 2-form + quadratic Weyl-invariant leading action.
- CFS rapporterer konstruksjons-/minimizerstatus, ikke et generelt uniqueness-teorem som utelukker alle andre dimensjoner.

Riktig neste spørsmål er derfor ikke «har vi bevist 4D?» men:

> Finnes én generated responsstruktur hvor både causal-action stability og den operative 2-form/skala-betingelsen uavhengig peker på 4D?

Hvis ja, har vi to forskjellige nødvendighetsmekanismer som møtes.

---

## 8. Standardmodellen: CFS er nærmere enn GTRCM, men ikke ferdig som seleksjon

Den 27.10.2026-publiserte artikkelen sier at utvidelsen til non-Abelian gauge fields avslutter programmet med å gjenfinne Standardmodell-interaksjoner på nivået av second-quantized bosonic fields i det aktuelle perturbative limitet.

Det er en vesentlig oppgradering av vår tidligere «SM helt åpen»-formulering:

- **OPEN-GTRCM:** generere riktig vacuum/CFS-mikrostruktur og hvorfor denne realiseres.
- **KNOWN conditional CFS:** gitt relevant Minkowski-vacuum/continuum/holographic-mixing regime kan non-Abelian perturbative QFT-dynamikk følge.

Vi skal derfor ikke lenger skrive som om ingen samlet matematisk kandidat kobler causal action til SM-lignende QFT. Det finnes nå en sterk en.

Men målt gaugegruppe, fermionspekter, parametre og vacuumvalg er fremdeles ikke utledet fra GTRCM P0–P11.

---

## 9. Ny helhetsstatus

Etter CFS-kryssingen blir den mest økonomiske GTRCM-strategien:

1. **Individuasjon:** R2 operational/process equivalence.
2. **Historier:** fysisk nåværende prosess-/proveniensstruktur.
3. **Quantum response:** generer strong-positive / complex compositional structure, ikke anta den.
4. **Operator/målregime:** vis at denne strømmer mot et CFS-lignende causal-action fixed point.
5. **4D:** krev uavhengig dimensjonsseleksjon, ikke bare eksisterende 4D-konstruksjon.
6. **GR/QFT:** bruk CFS-resultatene som betinget bro hvis fixed point virkelig genereres.
7. **Empiri:** holdout-prediksjon som ikke ble brukt til å velge vacuum/action/regularization.

Det store problemet er dermed **enda mer lokalisert**:

> GTRCM trenger ikke nødvendigvis finne på hele GR+QFT på nytt. Den må generere hvorfor en CFS-/quantum-history-lignende responsstruktur og dens konkrete vacuum blir virkelig, og gjøre det uten at svaret ligger i generatorens input.

---

## 10. Falsifikator for denne strategien

Strategien feiler dersom minst én av følgende skjer:

- ingen GTRCM-mikrogenerator kan gi strong-positive quantum histories uten å importere Hilbert/Born;
- generated operator/målregimer konvergerer ikke til causal-action EL;
- CFS fixed points krever vacuum-/regularization-data som i praksis bare er Standardmodellen/GR skrevet inn på nytt;
- 4D og felles Lorentz-kjegle må tunes separat;
- riktig gauge/materiespekter oppstår bare ved parameterfit til kjent fysikk;
- en uavhengig holdout skiller generated-regimet fra naturen.

**Bevar pilene.**
