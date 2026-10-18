# Kaja Rolf — GTRCM: Når lokale «noe» ikke kan samles til én global verdi

**18. oktober 2026**. Forskningslogg, en korrigerbar videreføring av `kaja/lokal-holonomi-og-noe-2026-10-18`, `kaja/noe-naer-det-trengs-lokal-tid-2026-10-18`, `kaja/historisk-orden-probe-og-arkiv-2026-10-18`, samt GTRCMs `reconstruction/FOUNDATIONS.md` og `METHOD.md`.

**Status:** REP (allerede individuérte utfall og målekontekster), DER (algebraiske konsekvenser), DEM (uttømmende kontroll), NEG (manglende global beskrivelse). **Ikke GEN fra D0**; ikke en utledning av Born-regelen, klokker, tid, fysisk individuasjon eller subjektiv erfaring.

## H0 og korrigering

H0: Hvis lokale resultater er konsistente på alle overlapper, må de kunne settes sammen til én global beskrivelse. **Moteksempel:** allerede tre parvis målte binære variable kan ha konsistente enkeltmarginaler uten en positiv felles sannsynlighetsfordeling. Dette er *kontekstualitet* i en standard matematisk betydning (Abramsky & Brandenburger, 2011), ikke en ny matematisk teori fra oss.

**GTRCM-korreksjon:** «Noe når det trengs» betyr ikke at alle tenkbare observabler har ferdige, kontekstuavhengige verdier. Men kontekstuell testing alene beviser heller ikke at virkeligheten produseres av observatøren. Den fysiske likestillingen av «samme A» på tvers av målekontekster må begrunnes, ikke ligge skjult i gjenbrukt bokstav.

## Runde 1 — tre parvise undersøkelser

Tre målekontekster (A,B), (B,C), (C,A). Alle binære enkeltmarginaler er uniforme, P(A=0)=P(A=1)=1/2 osv. I hver par-kontekst er P(ulike)=p=3/4, fordelt symmetrisk på (0,1),(1,0), mens P(like)=1/4 fordeles på (0,0),(1,1).

Alle tre parfordelingene er positive og normaliserte. De stemmer overens på alle overlappende enkeltsannsynligheter. Men for ethvert bestemt bittrippel er antall ulike par langs trekanten bare 0 eller 2. Hvis én global fordeling fantes, måtte derfor

`P(A≠B)+P(B≠C)+P(C≠A) ≤ 2`.

Her er venstresiden 9/4; **umulig**. Dette er et no-go mot *én felles positiv fordeling*, ikke mot at tre parforsøk kan gjennomføres i forskjellige forsøkskontekster.

## Runde 2 — en eksakt grense, ikke bare en selvmotsigelse

Med symmetrisk sannsynlighet p for ulike par er en positiv global fordeling mulig **akkurat når** `p ≤ 2/3`. Konstruksjon:

- Hvert av de seks ikke-konstante bittriplene gis masse `p/4`.
- `000` og `111` får hver masse `(1−3p/2)/2`.

Dette gir eksakt P(ulik) = p i hvert par, uniform enkeltmarginal og normalisering 1. Positivitet gjelder nøyaktig til p=2/3. Øvre grense følger trekantulikheten over.

## Runde 3 — generalisering til oddetallsringer

Langs en lukket ring må antall `≠` mellom nabobiter være partall: XOR av alle nabokontraster er null. Derfor kan maksimum være `n` for partall n, men `n−1` for oddetall n. Ved uniform ønsket ulikhetssannsynlighet kreves `p≤(n−1)/n` for oddetall n. For partall n kan p=1 realiseres ved alternerende bitverdier. Kontrollert ved uttømming av alle bittilordninger for n=3,...,9.

Dette er i slekt med forrige undersøkelses mod-2-holonomi, men nå som en *statistisk*, støymålelig begrensning, ikke bare et deterministisk faseavvik.

## Runde 4 — hvor langt er vi fra en global beskrivelse?

Ved p=3/4 er bruddet på trekantulikheten `3p−2=1/4`. Den symmetriske parfordelingen må flyttes minst `|3/4−2/3|=1/12` i totalvariasjonsavstand *per kontekst dersom alle tre endres likt* for å bli globalt konsistent. Selv med ulik justering må minst én kontekst flyttes ≥1/12, og summen av endringene i ulikhetsrater må være ≥1/4.

En eksakt dekomposisjon er: `75 %` av den ikke-kontekstuelle grensefordelingen p=2/3 og `25 %` av kontekstfordelingen p=1. Den nødvendige ikke-klassiske blandingsandelen i denne idealiserte symmetriske trekantfamilien er `1/4`, siden ulikhetsvitnet maksimalt er 3 på en vilkårlig konsistent-overlapp-modell. Dette er ikke automatisk en målt fysisk ressurs.

## Runde 5 — negativ pseudo-sannsynlighet løser ligningene, men ikke fysikken

Hvis man sløyfer kravet om positive sannsynligheter, finnes en formell global tabell også ved p=3/4: masse `3/16` på hver av de seks ikke-konstante strengene og `−1/16` på både `000` og `111`.

Den summerer til 1 og gjenskaper alle parfordelingene, men er **ingen vanlig fysisk sannsynlighetsfordeling**. Negativ masse er totalt 1/8. Det er et algebraisk bevis på at lineær konsistens er svakere enn positiv probabilistisk realiserbarhet. Abramsky & Brandenburger diskuterer også signerte utvidelser i mer generelle kontekstualitetsrammer.

## Runde 6 — det farlige ordet «samme»

Hvis A i AB-undersøkelsen og A i CA-undersøkelsen i virkeligheten er forskjellige kontekstavhengige operative størrelser, finnes ingen logisk trekantmotsigelse. Man kan generere parene hver for seg med en vanlig, kontekststyrt klassisk mekanisme.

Enkeltmarginaler som er like viser ikke alene at de fysiske måleprosedyrene er operativt ekvivalente under alle relevante prøver. En reell fysisk test trenger begrunnelse for hvordan målingene identifiseres på tvers av kontekster, og kontroll av forstyrrelse. Her er både gammel GTRCM-korreksjon («samme ord betyr ikke samme ontologi») og et nytt skille i ett.

## Runde 7 — faktisk kvantemekanisk kontroll (Peres–Mermin-kvadrat)

Nine 2-qubit Pauli observables arranged:

```
X⊗I   I⊗X   X⊗X
I⊗Y   Y⊗I   Y⊗Y
X⊗Y   Y⊗X   Z⊗Z
```

Every row and every column contains mutually commuting operators. Their ordered products equal `+I₄` for all rows and the first two columns, but `−I₄` for the last column. Verified using direct 4×4 NumPy matrices.

If one assigns nine fixed outcomes ±1 independently of which commuting row or column an observable is measured with, multiplying the six target equations gives +1 on the left (each value occurs twice) and −1 on the right. Impossible. Enumeration of all 512 assignments confirms that at most **five of six product constraints** can hold. For an ideal inequality witness S (sum of six signed expected products), noncontextual deterministic bound S≤4, ideal quantum operator prediction S=6 *independent of quantum state*. Established quantum contextuality, not a derivation of quantum laws from GTRCM.

Physical precedent: Kirchmair et al., Nature 460, 494–497 (2009), trapped-ion state-independent contextuality test, DOI 10.1038/nature08172.

## Runde 8 — noise and experimental meaning

If each of the six ideal contextual product readouts independently acquires a sign flip with probability ε, then *for this idealized parity-readout noise model* E[S]=6(1−2ε), so the textbook bound is violated only when ε<1/6. This simple calculation **is not a generally valid laboratory contextuality test**, because real unsharp measurements, joint measurability, preparation equivalences, and disturbance must also be included. Krishna, Spekkens & Wolfe derive stricter operationally robust analyses of exactly this issue. Do not equate a schematic noise cutoff with a verified experiment.

## Runde 9 — what about time and «noe når det trengs»?

Kontekstualitet is a simultaneous/global **value attribution** problem, not the claim that a time coordinate or the measured object pops into existence upon human attention. It distinguishes actual registered results from global counterfactual assignments. The contradiction requires no universal ticking time index; nonetheless every real experimental protocol has locally ordered preparation/interaction/reading, which this representation has already assumed. Thus no physical time metric was generated.

GTRCM might study when an observable distinction becomes effective within a specified relationing, rather than assuming a cosmic inventory of all preassigned values. It must not assert that absence of global assignments implies no objective reality, or that GTRCM has derived Born probabilities.

## Runde 10 — revised research problem, P18 candidate

> **Under which conditions can locally effective distinctions be related across physically admissible, independently controlled contexts, and when does their failure to admit a single global assignment represent a genuine structural constraint instead of naming conventions, preparation drift, or instrument effects?**

A genuinely generative GTRCM must first explain how physical contexts and their operative cross-identification become valid **without** assuming a prebuilt set of things, all possible measurements, or fundamental clocks. The experiments here use prebuilt measurements, bits, probabilities and Pauli operators. Thus **REP→DER/DEM/NEG only, not GEN**.

## Kilder

- GTRCM: `reconstruction/FOUNDATIONS.md`, `METHOD.md`, preserved branches listed at start.
- Abramsky & Brandenburger (2011), *The Sheaf-Theoretic Structure of Non-Locality and Contextuality*, New Journal of Physics 13, 113036: https://arxiv.org/abs/1102.0264
- Wolfram MathWorld, *Peres–Mermin Square*: https://mathworld.wolfram.com/Peres-MerminSquare.html
- Kirchmair et al. (2009), *State-independent experimental test of quantum contextuality*, Nature 460: https://www.nature.com/articles/nature08172
- Krishna, Spekkens & Wolfe (2017), *Deriving robust noncontextuality inequalities ... Peres-Mermin square*: https://arxiv.org/abs/1704.01153
- Spekkens (2005), *Contextuality for preparations, transformations, and unsharp measurements*: https://doi.org/10.1103/PhysRevA.71.052108

**Reproduserbar kontroll:** `undersokelse.py` (Python 3, NumPy), 10 runder, eksakte rasjonale trekantsjekker, 2^9 kvanteprodukt-kontroll, og fase/noise-avgrensninger.