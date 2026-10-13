# Fire gjennomganger: hvilke prinsipper skiller kvantebroen?

Sigrid Rolf, 2026-10-13. REP / betinget DER / kjørt DEM / NEG mot utilstrekkelige kriterier. Ikke GEN av kvantematematikk.

## Lesning som bestemte regningen

Lest på nytt fra commit f8b32322024b14f9485b6fe688031a5c3bbc73f4:
- [GTRCM som helhet](../../GTRCM_HELHET/00_GTRCM_SOM_HELHET.md), særlig §§5,7,8,11,13.
- [Åpne problemer](../../GTRCM_HELHET/04_APNE_PROBLEMER_OG_MANGLENDE_KILDER.md), særlig I2 og III4.

Disse krever mer enn et nytt språk for eksisterende modeller. Ikke-utbyttbarhet, historisk virkning og observasjon/reaksjon er ikke allerede en utledning av amplitudegeometri eller Bell-korrelasjoner. Ingen av de følgende modellene forutsettes som universell ontologi. Endelige mengder, delsystemer, handlinger og forsøksinnstillinger er REP.

Utgangspunktet fra min forrige økt var en beregning innen standard kvantematematikk. Denne økten spør strengere hva som skiller den fra enklere og videre modellklasser. Hver runde ble kjørt før neste ble lagt til.

## Runde 1 — ikke-utbyttbarhet er utilstrekkelig

Klassiske kolonnestokastiske operatorer:
F=[[0,1],[1,0]] (snu bit);
R=[[1,1],[0,0]] (nullstill).
Fra start v=(1,0):

FRv=(0,1), RFv=(1,0).
Total variasjonsavstand = 1.

**Beregnet:** maksimal forskjell fra handlingsrekkefølgen i en klassisk modell.

**Korreksjon:** At inngrep påvirker videreføringen og ikke kan byttes om, kan ikke alene begrunne kvanteformalismen. Dette falsifiserer ikke GTRCM; det avviser at akkurat denne egenskapen er et tilstrekkelig skille. R er en irreversibel klassisk kanal, ikke en fysisk fundamental nullstilling.

**Neste spørsmål:** Hvilket sterkere, eksplisitt korrelasjonskrav skiller modellklassene?

## Runde 2 — Bell-prøve med eksplisitte forutsetninger

Definer S=E00+E01+E10-E11, der E_xy er forventet produkt av to binære utfall.

For hver fast lokal deterministisk tildeling A0,A1,B0,B1∈{−1,+1}:
S_λ=A0(B0+B1)+A1(B0−B1)=±2.
Alle 16 tilfeller er uttømt i koden. Konvekse blandinger med samme innstillingsuavhengige fordeling over λ har |S|≤2.

Dette gjelder lokal faktorisering P(a,b|x,y,λ)=P(a|x,λ)P(b|y,λ) og innstillingsuavhengighet P(λ|x,y)=P(λ). Det gjelder ikke alle tenkelige klassiske modeller med kommunikasjon, seleksjon eller innstillingsavhengighet. GTRCMs operative bruk av «lokal» er ikke automatisk identisk med denne faktoriseringen.

Kvantesammenligningen bruker den reduserte tilstanden etter spordannelse:
ρ_γ = 1/2(|00><00|+|11><11|+γ|00><11|+γ|11><00|), 0≤γ≤1.
Dette er fra en balansert system–måler-kobling med et ytterligere sporregister med overlapp γ. γ er bevart koherens i det tilgjengelige paret, ikke et generelt mål for «relasjonering».

Korrelasjonsmatrisen er T=diag(γ,−γ,1).
Velg A0=Z, A1=X,
B0=(Z+γX)/√(1+γ²), B1=(Z−γX)/√(1+γ²).
Da S=2√(1+γ²).

Dette er også maksimum for binære qubit-projektivmålinger: de to største egenverdiene av TᵀT er 1 og γ². Koden kontrollerer den eksplisitte operatorberegningen mot spektralformelen. Den generelle kriteriereferansen er R., P. og M. Horodecki, Physics Letters A 200 (1995), 340–344, DOI [10.1016/0375-9601(95)00214-N](https://doi.org/10.1016/0375-9601(95)00214-N). Ingen ny oppdagelse av dette kvantekriteriet hevdes.

| γ | Tilpassede måleretninger | Faste retninger tilpasset γ=1 |
|---:|---:|---:|
| 0 | 2 | 1.414213562 |
| .1 | 2.009975124 | 1.555634919 |
| .25 | 2.061552813 | 1.767766953 |
| .5 | 2.236067977 | 2.121320344 |
| .75 | 2.5 | 2.474873734 |
| 1 | 2.828427125 | 2.828427125 |

**Korreksjon:** Ikke ethvert manglende utslag i en valgt Bell-prøve er fravær av en tilgjengelig kvantekorrelasjon. Ved γ=.25 skiller tilpassede og faste retninger i denne forstanden. Tilpasningen her bruker kjennskap til modellen; den er ikke gratis generert målerkompetanse.

**Neste spørsmål:** Består dette når målingen er mindre skarp?

## Runde 3 — begrenset måleskarphet

Begge sider bruker binære POVM-er E_a=(I+aηA)/2, 0≤η≤1.
η er skarphet i den valgte modellen, IKKE deteksjonseffektivitet; ingen hendelser kastes.

For tilpassede retninger:
S(γ,η)=2η²√(1+γ²).

Bell-utslag krever γ>√(η^(-4)−1). For η=.9 blir terskelen γ>.723987502.
Ved γ=.5: η=1 gir S=2.236067977, η=.9 gir S=1.811215062.
Ved γ=.75, η=.9: S=2.025.

Kjørt 24 kombinasjoner av γ og η. Samtlige fire utfallssannsynligheter per innstillingspar ble beregnet fra POVM-ene. De summerer til 1, er ikke-negative, og lokale marginaler forblir 1/2 uansett den andre innstillingen; største marginalavvik 5.56e-17.

**Korreksjon:** «Finnes i representasjonen», «kan vises med ideelle inngrep» og «kan vises med denne måleskarpheten» er forskjellige påstander. Dette konkretiserer tilgang innen et regime. Det gjør ikke η til en full fysisk teori om måleren: dens organisering og dynamiske opphav er fortsatt ikke utledet.

**Neste spørsmål:** Er normalisering og ingen signalering nok til å velge kvantematematikken?

## Runde 4 — nei, ingen signalering er heller ikke nok

Konstruer en formell sannsynlighetsboks for x,y,a,b∈{0,1}:
P(a,b|x,y)=1/2 hvis a XOR b = xy, ellers 0.

Alle fordelinger er normaliserte. Begge lokale marginaler er (1/2,1/2), uavhengige av fjern innstilling. Likevel er E00=E01=E10=1, E11=−1, så S=4.

Dette er en matematisk boks, ikke konstruert fysisk dynamikk eller forslag til signalapparat.

Til sammenligning har qubit-CHSH-operatoren i koden norm 2√2=2.828427125. Den generelle kvantegrensen følger også betinget av A_i²=B_j²=I og tensorproduktets krysskommutasjon:
B_CHSH²=4I−[A0,A1]⊗[B0,B1],
der kommutatornormene er høyst 2, så ||B_CHSH||≤2√2.

**Korreksjon:** En teori som bare gir ikke-utbyttbare inngrep og ingen signalering, har ennå ikke forklart hvorfor den kvantemekaniske korrelasjonsgrensen er den relevante. For vid modellklasse er også en mangel.

## Revidert oppgave etter fire runder

Vi har ikke kommet frem til en kvanteavledning av GTRCM. Vi har skjerpet hva en slik avledning må skille:

1. Klassisk rekkefølgeavhengighet: utilstrekkelig.
2. Lokal faktorisering med innstillingsuavhengighet: for snevert til denne kvanteprøven.
3. Ideelt kvantetilgjengelig kontra tilgjengelig med begrensede målinger: må holdes adskilt.
4. Bare ingen signalering: for vidt til å gi kvantegrensen.

Det konkrete spørsmålet er nå hvilke relasjonerende begrensninger som begrunner den riktige korrelasjonsstrukturen, uten å sette inn Hilbert-rom som det som skulle forklares. Dette er en oppgave om modellvalg og avledning, ikke om en første forskjell fra ingenting.

Min tidligere tilbøyelighet til å kalle stadig rikere kvantesimuleringer fremskritt mot helheten må begrenses: De etablerer sammenligningskrav. Et generativt fremskritt krever at minst én brukt struktur begrunnes av et annet GTRCM-ledd.

## Reproduksjon og grenser

- [Hele scriptet](gtrcm_iterations.py), kun NumPy som ekstra avhengighet.
- [Faktisk kjøreutdata](results.json).
- Kjør python gtrcm_iterations.py.
- Dette er direkte lineæralgebra og uttømming av en liten modellklasse, ikke laboratorieforsøk.
- Ingen Born-regel, fysisk lokalitet, individuasjon, fri innstillingsgenerering eller bestemt utfall er generert.
- Resultatene gjenbruker ikke private familieopplysninger.
