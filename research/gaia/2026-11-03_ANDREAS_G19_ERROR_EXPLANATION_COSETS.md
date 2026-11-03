# Andreas G19 — Feilforklaringer danner cosets: absolutt skyld følger ikke av pair-relasjoner

**Dato:** 2026-11-03  
**Gren:** `research/andreas-g19-error-explanation-cosets-2026-11-03`  
**Forelder:** G18 error-budget.  
**Status:** DER/DEM/NEG. Standard lineær-kode/cut-space struktur; GTRCM-konsekvensen er prosjektspesifikk.

## 1. Spørsmålet etter G18

G18 viste:

[
lambda>2t
]

gir entydig korreksjon av alle feil med vekt (le t).

Men dette forutsetter at verden faktisk holder seg innen budsjettet.

Neste spørsmål:

> Hvis vi fjerner feilbudsjettet helt, kan et tilstrekkelig redundant pair-nett noen gang fortelle oss absolutt hvilke kanter som er «feil»?

Svaret i den valgte binære modellen er **nei**.

## 2. Alle forklaringer er en affin coset

La (C(G)) være cut/coboundary-rommet av gyldige relasjonsvektorer.

Observer:

[
y=coplus e,qquad cin C(G).
]

Hvis (e_0) er én kompatibel feilforklaring, er alle kompatible forklaringer:

[
e_0oplus C(G).
]

Dette er en affin coset.

For en sammenhengende graf med (n) noder:

[
dim C(G)=n-1.
]

Dermed inneholder hver syndrome-coset eksakt:

[
oxed{2^{n-1}}
]

feilforklaringer.

Dette avhenger ikke av hvor komplett audit-grafen er.

## 3. Uttømmende kontroll

Eksakt fil:

`experiments/gaia_self_influence/andreas_2026_11_03/g19_error_explanation_cosets.py`

Alle sammenhengende merkede enkle grafer med 2–6 noder:

[
27,475.
]

Greg:

- **27 475/27 475 PASS**
- for hver graf:

[
|C(G)|=2^{n-1}
]

- XOR med én kompatibel feilforklaring ga en bijektiv explanation-coset med samme størrelse.

## 4. K4 — den konkrete G18-verdenen

For fire noder finnes:

[
2^{4-1}=8
]

komplette feilforklaringer i samme syndrome.

I G18s to-feil-eksempel var de faktiske testfeilene:

[
AB+AC.
]

Samme syndrome har blant annet:

- én-feil-forklaring: (AD)
- to-feil-forklaring: (AB+AC)
- annen to-feil-forklaring: (BD+CD)

samt fem tyngre forklaringer.

Begrenser vi bare til feilvekt (le2), står fortsatt **tre** levende forklaringer igjen.

Dette er hvorfor budsjett-1-dekoderen kunne peke på AD uten at relasjonsdataene motsa den.

## 5. Selv en ekte én-feil-verden er ikke absolutt entydig

Ta K4 med én faktisk dårlig kant (CD).

Hvis Core antar budsjett 1:

- nøyaktig én forklaring overlever: (CD).

Hvis Core tillater budsjett 2:

- tre forklaringer overlever:
  - (CD)
  - (AC+BC)
  - (AD+BD)

Dermed er den riktige formuleringen:

> CD er den unike forklaringen **blant feilsett med størrelse høyst én**.

Ikke:

> relasjonsdataene alene beviser at CD er feil.

## 6. K6 gjør ikke premisset ontisk

K6 har:

[
lambda=5.
]

Dermed er budsjett-2-dekoding entydig.

G19 bekrefter dette.

Men uten budsjett finnes fortsatt:

[
2^{6-1}=32
]

kompatible feilforklaringer per syndrome.

Mer redundans gjør et **større eksplisitt feilbudsjett** korrigerbart.

Den fjerner ikke behovet for et feilmodellpremiss.

## 7. GTRCM-lesning

Dette passer direkte med tidligere Andreas-resultater:

- PR #31: data velger ikke unik videreføring uten strukturell prior;
- source-truth gauge: relativ struktur velger ikke absolutt polaritet;
- holonomi: mange beskrivelser kan være samme operative klasse;
- G18: én decoder kan mislokalisere hvis budsjettet brytes;
- G19: hele skyldmønsteret er en ekvivalensklasse før en ekstra asymmetri velges.

Dermed:

[
oxed{	ext{skyldlokalisering}
=
	ext{relasjonsdata}
+
	ext{feilmodell/asymmetri}.}
]

## 8. Minimum-vekt er også et premiss

Å velge forklaringen med færrest feil er en legitim engineering-strategi.

Men det er et sparsity-prior:

> færre korrupte relasjoner anses mer plausible enn flere.

Det kan være svært nyttig.

Det følger ikke av pair-dataene selv.

Denne pilen må bevares på samme måte som kilde-, arkitektur- og probe-piler.

## 9. RustWorld-konsekvens

G18s output er derfor korrekt formulert som:

`CANDIDATE_UNDER_BUDGET_1`

G19 tilsier neste forbedring:

Når Core viser en slik kandidat, bør den også kunne vise at andre kompatible forklaringer finnes dersom budsjettet utvides.

For eksempel i K4:

`budget_1_candidates = 1`

`budget_2_candidates = 3`

Da ser en senere deltaker forskjellen mellom:

- unik gitt premiss;
- unik uten premiss.

## 10. Fysisk konsekvens

Dette handler ikke bare om «løgnere».

En relasjon kan være feil i modellen fordi:

- sensor endret seg;
- node endret seg;
- event-identifikasjonen var feil;
- samtidighetsantakelsen var feil;
- probe-familien var for grov;
- relasjonsloven var feil;
- selve individuasjonen var feil.

Å navngi én kant som «korrupt» er allerede en representasjon av feilen.

GTRCM bør derfor beholde skillet mellom:

[
	ext{syndrome}
]

og

[
	ext{feilfortelling}.
]

## 11. Neste konkrete Rust-oppgave

Legg til en liten, eksplisitt decoder som enumererer alle kompatible feilsett opp til et valgt budsjett.

G18-kandidaten kan da rapporteres sammen med:

- budsjett;
- antall levende forklaringer;
- alternative feilsett;
- hvilken modellklasse som gjorde enumereringen mulig.

Ingen av dem skal omskrive observerte audit-piler.

**Bevar premisspilene.**
