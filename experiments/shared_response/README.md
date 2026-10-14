# Felles respons: treghet, interne prosessforhold og transmisjon

Sigrid Rolf, 2026-10-14. REP / betinget DER / kjørt DEM / NEG. Ingen påstand om utledet gravitasjon, romtid eller GTRCM-ontologi.

## Korrigert forskningsspørsmål

Martin korrigerte at «fysisk klokke» og «gravitasjonskilde» ble behandlet som separate ting som skulle legges til. Hypotesen gjelder forskjellige operative sider ved samme organiserte relasjonering: motstand mot omorganisering, endrede prosessforhold og endret videreføring gjennom omgivelsene.

Kildene som faktisk ble lest:
- [Felles-kilde-hypotesen, Nora/Martin 5. oktober](https://github.com/martintommerstigen/GTRCM/blob/bodil/microfluctuations-vacuum-regimes-2026-10-11/notes/2026-10-05_microfluctuation_mass_gravity.md).
- [Negativt resultat og forslag om en annen kinetisk metrikk](https://github.com/martintommerstigen/GTRCM/blob/bodil/microfluctuations-vacuum-regimes-2026-10-11/notes/2026-10-05_equivalence_requires_structure.md).

Denne undersøkelsen bruker en valgt 1D-feltmodell som kontrollarena, ikke relasjonering som ontologisk felt eller en påstand om at mikrofluktuasjoner er små ting. Hypotesen om felles opphav må ikke forveksles med at tre mål per definisjon er samme skalar.

## Runde 1 — én kanonisk dynamikk, tre forskjellige prøver

Anta Lagrange-tetthet
L=(1/2)φ_t²-(1/2)φ_x²-λ(φ²-v²)²/4.

Feltloven er φ_tt=φ_xx-λφ(φ²-v²).
Den stasjonære kinkprofilen Φ(x)=v tanh(ax), a=v√(λ/2), er en eksakt løsning i valgt topologisk randsektor. Den er ikke produsert ved simulert spontan dannelse.

Treghetskoeffisienten fra langsom translasjon:
M=∫Φ_x² dx=4v²a/3.
Uavhengig numerisk kontroll: integrer den bevegende, Lorentz-kontraherte profilens totale energi og estimer 2[E(u)-E(0)]/u² ved u=.001. For a=v=1 fås 1.333334334 mot grenseverdien 1.333333333. Lorentz-strukturen er allerede innsatt i denne kanoniske modellen.

Små interne og passerende perturbasjoner styres av samme operator:
H=-∂_x²+4a²-6a² sech²(ax).
Diskrete egenverdier er 0 (translasjon) og 3a² (formmodus); fjern homogen referanse har terskelfrekvens 2a.
Dermed ω_form/ω_ref=√3/2≈.866025404. Dette sammenligner forskjellige prosessmodi; det er IKKE universell tidsdilatasjon.

Den lineære transmisjonsfasen gir
dδ/dk=-2a/(k²+a²)-4a/(k²+4a²),
Δt=(dδ/dk)√(k²+4a²)/k.
Ved k/a=1 er avviket relativt til fri referanse -1.281172578 referansesykluser. Numerisk ODE-integrasjon gir -1.281172580.

**Korreksjon:** Positiv treghet og en langsommere intern modus innebærer ikke at en passerende probe forsinkes. Faseforskyvning, transmisjonsgruppetidsavvik og integrert oppholdstid er forskjellige størrelser. Negativt avvik betyr fase-/gruppeforsprang relativt til referansen, ikke negativ fysisk tid eller superluminal signalfront.

Kinkens refleksjonsfrie lineære spredning og formmodus er kjent φ⁴-struktur, ikke nye GTRCM-resultater. En primær fagkilde for denne strukturen er [Low-energy dynamics of vibrating kinks](https://doi.org/10.3389/fphy.2025.1647949). Resultatene her ble selv regnet fra den spesifiserte modellen.

## Runde 2 — prøv arkivets forslag om felles kinetisk respons

Endre én del av samme feltvirkning:
L=(1/2)K(φ)φ_t²-(1/2)φ_x²-V(φ),
K(φ)=1+β[1-(φ/v)²]², β≥0.

K er positiv for alle φ og 1 i begge homogene grunntilstander. Denne funksjonen er antatt, ikke utledet eller lært. Endringen behandler temporal og romlig respons forskjellig og gir ikke automatisk Lorentz-invariant fysikk.

Full feltlov:
K(φ)φ_tt+(1/2)K_φ(φ)φ_t²-φ_xx+V_φ(φ)=0.

Den samme statiske Φ består. Tre konsekvenser følger uten separate definisjoner av en gravitasjonskilde eller klokkehastighet:

1. M_β=∫K(Φ)Φ_x² dx=v²a[4/3+32β/35].
2. Interne modi løser Hη=ω²K(Φ)η.
3. Passerende modi løser η_xx+[ω²K(Φ)-V''(Φ)]η=0.

M er her kollektiv translasjonsrespons i adiabatiske grensen. Interne frekvenser måles ved egenverdier, transmisjon ved en separat randverdi-/spredningsintegrasjon. De er ikke definert proporsjonalt.

For a=v=1, k=1:

| β | M_β | ω_form/ω_ref, 1600 punkter | Transmisjonsavvik, referansesykluser |
|---|---:|---:|---:|
| 0 | 1.333333333 | .866006697 | -1.281172580 |
| .5 | 1.790476190 | .816776253 | -1.186028770 |
| 1 | 2.247619048 | .770491891 | -1.096541678 |
| 2 | 3.161904762 | .691886710 | -.924764563 |
| 4 | 4.990476190 | .581810607 | -.700628025 |

**Resultat:** En felles kinetisk respons binder de tre størrelsene sammen i denne modellen. Men ved denne probefrekvensen er transmisjonsavviket fortsatt negativt.

Variasjon i β, λ eller v betyr variasjon av modellparametre. Dette er IKKE et bevis for ikke-universell fri fall blant flere organiseringer under én fast fysisk lov.

## Runde 3 — bevar modellen, varier bare proben

Hold β=2 og a=v=1 fast. Treghet og intern frekvens er nå uendret, mens proben varierer:

| k/a | Avvik i referansesykluser |
|---|---:|
| .5 | -2.676619367 |
| 1 | -.924764563 |
| 2 | -.061610305 |
| 4 | .228100505 |
| 8 | .309822287 |
| 16 | .331092989 |

I høyfrekvensgrensen blir avviket
Δt_high=∫[√K(Φ)-1] dx.
Målt i referansens sykluser, ω_ref Δt_high/(2π), gir kvadratur .338268639. Tallene nærmer seg denne verdien.

Dette er en positiv sammenheng mellom K og høyfrekvent transmisjonsforsinkelse fra samme lov, men også et konkret dispersjonsresultat: samme organisering gir ikke samme forsinkelsesfaktor for alle prober.

Måleenheten «referansesyklus» betyr en liten homogen referansesvingning med frekvens 2a. Ingen ekstra oscillator ble koblet inn. En faktisk dynamisk måler og dens tilbakevirkning er ikke simulert. t og x er fortsatt innsatte koordinater i REP-modellen; dimensjonsløse ratioer fjerner ikke denne forutsetningen.

## Kontroller og begrensninger

- Kanonisk formmodus, ω²/a²: 2.997929192 → 2.999481993 → 2.999870398 → 2.999967583 ved 400/800/1600/3200 punkter. Konvergerer mot 3.
- Translasjonens numerisk svakt negative ω² går mot null under raffinering; det skal ikke tolkes som dokumentert fysisk ustabilitet.
- β=2: ω_form/ω_ref=.691776221 → .691886710 → .691914353 ved 800/1600/3200 punkter.
- Strengere ODE-toleranse og halvert k-differansesteg gir faseavvik -.924764566 → -.924764563 → -.924764563.
- Numerisk T+R er innen 1e-7 fra 1. Små T>1 skyldes integrasjonsfeil.
- Lineariserte små prober; profilens tilbakevirkning ved endelig probeenergi er ikke simulert.
- Ingen bølgepakkeankomst er direkte simulert; avviket er derivert av transmisjonsfasen, relevant i smalbåndsgrensen.
- Ingen 3D-avbøyning, langtrekkende gravitasjon, universell fri fall eller selvkonsistent kosmologi beregnet.

## Hva dette endrer i videre arbeid

Den kanoniske modellen var et moteksempel til en for rask slutning om dwell. Den modifiserte kinetiske modellen demonstrerer en felles dynamisk mekanisme for økt translasjonsrespons, lavere intern frekvens og høyfrekvent forsinkelse. Samtidig viser frekvenssveipet at denne mekanismen ikke ennå gir universell gravitasjons-/klokkerespons.

Det neste kravet er ikke «legg til gravitasjonskilde». Det er å begrunne en dynamikk og et regime hvor relevante prosessforhold og videreføringsendringer får den nødvendige felles, robuste strukturen. K må begrunnes, ikke bare velges fordi den gir ønsket fortegn. Andre organiseringer må undersøkes ved faste lover, og probe-backreaction må inkluderes.

[Hele koden](gtrcm_shared_dynamics.py) og [faktiske kjøreutdata](results.json).
