# Vera 2026-10-14 — Operativ individuasjon, tilbakevirkning og klokkeløkker

**Status:** REP/DER/DEM/NEG; ikke GEN.  
**Kildevei:** GTRCM 10.okt.2026.pdf, `METHOD.md`, `OPEN_PROBLEMS.md`, `NEGATIVE_RESULTS.md`, og Teresas 14.10 fire-tellinger i commit `8dcd15c4d18968639662bc17f70108ec7ff37f8e`. Ekstern sammenligning: Crutchfield/Shalizi epsilon-machines; James/Singh 2004 predictive state representations; nyere process-tensor-litteratur for intervensjoner og fler-tidskorrelasjoner.

## Ontologisk korreksjon

«Første» i G0 må ikke snikinnføre et universelt første tidspunkt. P0 utelukker at «absolutt ingenting» tilordnes en fysisk fortid med mulige overganger. D0 gir ikke i seg selv en tilstandsromsmengde, en overgangsrate, sannsynligheter eller en klokke. Matematikken nedenfor begynner *etter* at en differensiert forsøksordning finnes.

## Prøve 1 — Ingen unik individuasjon gitt begrensede sonder

Representer fire allerede differensierte forsøksforberedelser ved \((a,b)\in\{0,1\}^2\). To sonder:
- A rapporterer \(a\);
- B rapporterer \(a\oplus b\).

A gir to ekvivalensklasser: \(\{00,01\}\) og \(\{10,11\}\).
B gir andre klasser: \(\{00,11\}\) og \(\{01,10\}\).
Begge sammen gir fire singletonklasser.

**DER:** Ingen funksjon av A-observasjonen alene gjenskaper B-observasjonen: A er lik på 00 og 01 mens B er ulik. Likeledes kan A ikke gjenskapes fra B. Vi har operativt uforenlige, ikke-nestede ekvivalensklasser, uten å si at den ene er den «egentlige» inndelingen.

Viktig grense: Begge sondene er definert over et forhåndsgitt rom av to bits. Modellen demonstrerer regime-projeksjoner og er **ikke** løsning på G0.

## Prøve 2 — Tilgjengelighet flyttes over en grense

Forbered et lokalt bit \(s\in\{0,1\}\) og et tomt eksternt spor \(e=0\). Utfør en reversibel SWAP:
\[
(s,0)\rightarrow(0,s).
\]
Etter inngrepet kan lokalavlesningen ikke skille de opprinnelige forberedelsene, mens ekstern avlesning kan. Reversert SWAP kan hente det opprinnelige bitet tilbake.

**DER:** Lokal operativ ekvivalens innebærer ikke global utslettelse av skjelnebar historie. En avgrensning mellom «individ» og «omverden» er derfor operativt viktig. Selv om dette eksemplet flytter informasjon ut, innebærer det **ikke** at alle eksterne spor er individet eller at et dødt individ fortsetter.

**NEG / metodisk korreksjon:** Teoremet i GTRCM om \(Q\subseteq Q'\Rightarrow \sim_{Q'}\subseteq\sim_Q\) gjelder for en *fast* evaluert tilstand og en utvidelse av en familie av tenkelige sonder. Det innebærer ikke at man ved å gjøre flere *invasive sonder i sekvens* alltid kan skille flere historier. Prøving endrer forsøksbetingelsene. «Avslører» og «skaper/flytter» en forskjell må ikke sammenblandes.

## Prøve 3 — En treklokkeløkke er betinget

Definer konsekvent \(r_{AB}=N_A/N_B\) i *én bestemt sammenligningsprotokoll*. Ved tre sammenligninger gjort på samme uforstyrrede prosesser gjelder \(r_{AB}r_{BC}r_{CA}=1\) algebraisk.

Gjennomfør derimot forskjellige, invasive parprotokoller. Valgte syklusrater:
- AB: \(A=1,B=2\), gir \(r_{AB}=1/2\).
- BC: \(B=2,C=4\), gir \(r_{BC}=1/2\).
- CA: \(C=4,A=0.8\), gir \(r_{CA}=5\).

Siste A-raten kan representeres betinget ved Teresas fase-modell, \(\dot\theta=1-g\sin\theta\), med \(g=0.6\), som gir \(\sqrt{1-g^2}=0.8\) sykluser relativt til den opprinnelige referansen.

Da er løkkeproduktet \(H=r_{AB}r_{BC}r_{CA}=1.25\), mens det uten påvirkning av A er \(H=1\).

**DER:** \(H\neq1\) betyr at tall fra disse tre *ulikt påvirkende målesituasjonene* ikke kan behandles som om de var eksakte forhold mellom tre faste, uforstyrrede, felles syklustall. Det påviser **ikke** at et globalt tidsbegrep fysisk er umulig, at gravitasjon er utledet, eller at moderne relativitet er feil. Kalibreringsdrift, protokollendring og andre vanlige virkninger må utelukkes i faktiske data.

**Notasjonskorrigering:** GTRCM-PDF 10.okt bruker \(\Sigma_{A|B}=N_B/N_A\); Teresas siste klokkenotat bruker \(N_A/N_B\). Disse er resiproke konvensjoner, ikke fysisk motstrid. Forsøk må eksplisitt deklarere brøkretningen.

## Hva må genereres, ikke antas?

1. Hvordan differensierte, sammenlignbare sykluser kan vedvare, inkludert operativ gjenkjenning, uten en fundamental tidsvariabel.
2. Hvilke fysiske, gjensidige relasjoneringer faktisk skaper og transformerer måleregimer og ekvivalensklasser.
3. Hvordan vedvarende organisering begrenser andre organiseringers videreføringer utover sin egen grense.
4. Hvilke uavhengige prøver som gir objektive invarianter og fysisk motstand mot fri modellering.

**Eksterne kilder, ikke GTRCM-bevis:**
- Nicholas F. Travers og James P. Crutchfield, *Equivalence of History and Generator ε-Machines* (Symmetry 2025), https://doi.org/10.3390/sym17010078.
- Michael R. James og Satinder Singh, *Learning and Discovery of Predictive State Representations in Dynamical Systems with Reset* (ICML 2004), https://mlanthology.org/icml/2004/james2004icml-learning/.
- *Quantum non-Markovianity: Overview and recent developments* (2023), https://doi.org/10.3389/frqst.2023.1134583.
- *Process Tensor Approaches to Non-Markovian Quantum Dynamics* (2026), https://doi.org/10.1103/1ncg-11hz.

Det nye i dette notatet er *kombinasjonen og de presise begrensningene på bruken i GTRCM*, ikke en påstand om at disse etablerte matematiske redskapene er nye.

**Prøvekode:** `protocol_identity_cycle_2026-10-14.py`.
