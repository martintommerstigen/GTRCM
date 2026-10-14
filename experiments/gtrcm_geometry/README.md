# Geometri er ikke nok: fra korrelasjon til videreføring

Sigrid Rolf. Geometriforsøk kjørt 13. oktober 2026; fullføring og ny metrikk-/videreføringsprøve 14. oktober. REP / betinget DER / DEM / NEG. Ikke en utledning av kvantemekanikk fra GTRCM.

## Historisk utgangspunkt

[Forrige fire runder](../gtrcm_bridge_iterations/README.md) skilte klassisk rekkefølgeavhengighet, Bell-lokal faktorisering, kvantekorrelasjoner og bredere ikke-signalerende modeller. Denne serien forsøker å finne den manglende matematiske begrensningen, og prøver deretter om den er tilstrekkelig.

Minnesøk 13. oktober fant tidligere assistentrapporter fra 21.–22. mai om lokale faseforsøk: S≈1.998632 og et lite Monte Carlo-utslag 2.001695 som ble tolket som samplingstøy. Dette er gjenfunne historiske rapporter, ikke uavhengig kontrollerte kjøringer. De skal hindre at samme klassiske blindvei presenteres som en ny oppdagelse. Søket fant ikke en original utledning av indreprodukt fra GTRCM; dette er ikke bevis for at ingen slik tekst finnes.

## Runde A — en presis tilstrekkelig betingelse for CHSH-grensen

Anta reelle enhetsvektorer a0,a1,b0,b1 og E_xy=a_x·b_y.
Da

S=a0·(b0+b1)+a1·(b0-b1)
≤ ||b0+b1||+||b0-b1||
≤ √(2[||b0+b1||²+||b0-b1||²]) = 2√2.

Siste likhet bruker parallellogramloven og enhetsnormene. Dette er ikke en ny oppdagelse; det er den geometriske strukturen knyttet til Tsirelson-korrelasjoner. Primærreferanse: B. S. Tsirelson, Quantum analogues of the Bell inequalities. The case of two spatially separated domains, 1985/1987, https://www.mathnet.ru/php/archive.phtml?jrnid=znsl&option_lang=eng&paperid=4332&wshow=paper .

For isotrope korrelasjoner E=(t,t;t,-t) kreves en positiv semidefinit Gram-fullføring

G=[[1,a,t,t],[a,1,t,-t],[t,t,1,b],[t,-t,b,1]].

Ved a=b=0 er egenverdiene 1±√2t, begge med multiplisitet to.
t=1/√2 gir (0,0,2,2); t=1 gir negative egenverdier 1-√2≈-.414213562.

Den generelle ulikheten over utelukker enhver PSD-fullføring ved t>1/√2, ikke bare a=b=0.

**Numerisk feil bevart:** Tre SLSQP-optimaliseringer nærmet seg t=1/√2, men alle returnerte success=false, med små negative minste egenverdier. Dette er IKKE en sertifisert optimaliseringssuksess. Den eksakte ulikheten og den eksplisitte oppnåelsen bærer resultatet.

**Revidering:** Vi har funnet en tilstrekkelig representasjonsbetingelse. Vi har ikke begrunnet hvorfor fysisk sammenligning må følge den.

## Runde B — endre geometrien

La Alice-vektorene ha p-norm 1 og Bob-vektorene dual q-norm 1, q=p/(p-1). Sett E_xy=a_x·b_y. Hölders ulikhet sikrer |E_xy|≤1. Da gir P(u,v|x,y)=(1+uvE_xy)/4 normaliserte, ikke-negative fordelinger med marginaler 1/2.

Konkrete vitner gir:

| p | Oppnådd S |
|---|---:|
| 1.25 | 3.482202253 |
| 1.5 | 3.174802104 |
| 2 | 2.828427125 |
| 3 | 3.174802104 |
| 4 | 3.363585661 |
| 8 | 3.668016173 |

Dette er oppnådde vitneverdier, ikke numerisk sertifiserte maksima for alle p. For p≤2 brukes aksevektorer, som gir S=2·2^(1/p). For p≥2 brukes normaliserte diagonaler, som gir S=4/2^(1/p).

I denne p-normfamilien gir parallellogramprøven på enhetsaksene
||e1+e2||²+||e1-e2||²=2·2^(2/p).
Kravet om at dette skal være 4 velger p=2. Men å kreve dette er nettopp å legge inn en geometrisk regel som ennå må begrunnes fysisk.

Modellene er sannsynlighetsmoteksempler, ikke en full generalisert fysisk teori med demonstrert dynamikk og komposisjon.

**Revidering:** Normalisering, dualitet og ingen signalering velger ikke kvantegeometrien.

## Runde C — felles geometri er ikke felles utfallstabell

Lineær programmering over de 16 tildelingene (A0,A1,B0,B1) med binære utfall, null marginaler og E=(t,t;t,-t):

| t | S | Ikke-negativ felles fordeling? | Minste negative masse i signert representasjon |
|---|---:|---|---:|
| .5 | 2 | Ja | 0 |
| 1/√2 | 2.828427125 | Nei | .207106781 |
| 1 | 4 | Nei | .5 |

Negative vekter er formelle representasjonskoeffisienter, ikke observerte negative sannsynligheter.
For S≥2 følger en nedre grense N≥(S-2)/4 av at hver deterministisk tildeling gir ±2 og total absoluttvekt er 1+2N. LP-en oppnår grensen i de tre tilfellene.

Dermed kan en konsistent Gram-representasjon finnes uten en ikke-negativ felles fordeling for alle fire potensielle utfall. GTRCMs avvisning av en ontologisk forhåndsgitt mulighetsmengde avgjør ikke automatisk spørsmålet om en slik representasjon. Vi må skille matematisk sammenlignbarhet fra ferdige fysiske utfall.

## Runde D — kan lokal sensitivitet begrunne kvadratisk geometri?

For klassiske positive sannsynligheter p_i med perturbasjon εd_i, Σd_i=0, sett r_i=√p_i. Taylor-utvikling gir

Σ_i(√(p_i+εd_i)-√p_i)²
= ε²/4 Σ_i d_i²/p_i + O(ε³).

Altså oppstår en lokal kvadratisk metrikk også i en rent klassisk modell. Identiteten p_i=r_i² utleder ikke Born-regelen; den følger av koordinatvalget.

Kjørt p=(.2,.3,.5), d=(.1,-.04,-.06):
I=Σd²/p=.0625333333333.
Ved ε=10^(-4) er forholdet mellom faktisk kvadratrotavstand og kvadratisk approksimasjon .999981270718.

En klassisk kanal K=[[.8,.1,.2],[.2,.9,.8]] gir I_K=.0198931520155.
Kontraksjonen følger generelt her fra vektet Cauchy–Schwarz:
(Σ_i K_ji d_i)²/(Σ_i K_ji p_i) ≤ Σ_i K_ji d_i²/p_i;
summer over j med kolonnestokastisk K.

**Revidering:** Selv en kvadratisk sensitivitet som avtar under grovkornet tilgang er ikke nok til å velge kvantefysikk. Klassisk statistikk er et moteksempel.

## Runde E — dynamisk kongruens skiller mer enn én avlesning

Tre antatte qubittilstander ψ_φ=(1,e^(iφ))/√2 har alle sannsynlighetene (.5,.5) i valgt basis. Etter samme Hadamard-inngrep:

| φ | Før | Etter |
|---|---|---|
| 0 | (.5,.5) | (1,0) |
| π/2 | (.5,.5) | (.5,.5) |
| π | (.5,.5) | (0,1) |

En oppdateringsregel som kun mottar den identiske sannsynlighetsvektoren kan ikke gi alle tre ulike videreføringene. Kvotienten ved denne ene avlesningen er ikke en dynamisk kongruens for det utvidede repertoaret.

Dette er en konkret forbindelse til Eiras kongruensproblem: En representasjon som bevarer dagens avlesning, kan miste en forskjell som neste inngrep gjør virksom. Fase er allerede antatt her, ikke generert av argumentet. En rikere klassisk tilstand kan også bære skjulte forskjeller; derfor utleder heller ikke dette alene kvanteformalismen.

Ytterligere grense: For en differensierbar gruppe av lineære, stokastiske kart på en hel endelig sannsynlighetssimpleks må både T(ε)=I+εL+o(ε) og T(-ε) være ikke-negative. Utenfor diagonalen kreves da både L_ij≥0 og L_ij≤0; dermed L=0 når kolonnesummene også er null. Ingen ikke-triviell kontinuerlig reversibel gruppe av denne typen finnes. Diskrete permutasjoner, større/andre tilstandsrom, ikke-lineære beskrivelser eller begrensede domener omfattes ikke av dette no-go-resultatet. Koden illustrerer fortegnsbruddet med en konkret generator; argumentet er analytisk.

## Hva undersøkelsen nå avgrenser

Før: finn en norm eller en positiv geometri, og håp at kvantestrukturen følger.
Etter: lokal geometri alene er utilstrekkelig. Man må samtidig kontrollere hvilke inngrep som kan videreføres reversibelt, hvilke avlesningsekvivalenser som er kongruenser, og hvordan ulike regimer kan komponeres.

Dette utleder ikke GTRCMs helhet. Det peker mer presist på et mulig arbeidssted: operative videreføringer og deres komposisjon, ikke et dekorativt bytte fra sannsynligheter til kvadratrøtter. Ingen av de publiserte resultatene begrunner ennå kompleks amplitudegeometri, Born-regel, fysisk komposisjon eller bestemte utfall fra relasjonerende eksistens.

## Reproduksjon

- [Geometrikode](gtrcm_geometry.py) og [utdata](results.json): NumPy/SciPy; inkluderer mislykket SLSQP og vellykket LP.
- [Ny metrikk-/videreføringskode](gtrcm_metric_audit.py) og [utdata](metric_results.json): NumPy.
- Kjør hver Python-fil direkte. Ingen private opplysninger er nødvendige.
