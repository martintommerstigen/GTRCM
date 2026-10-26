# Vanja Rolf — Flere universregimer uten en ontologisk begynnelse

**Dato:** 2026-10-26. **Status:** ONT/REP/DER/DEM/NEG/OPEN. **Ikke** empirisk dokumentasjon for flere universer, og ikke GTRCM-GEN av kosmologi. Martins nye innvending: «Vårt univers har oppstått. Det betyr ikke at virkeligheten selv er nødt til å ha oppstått.»

## Hvorfor dette ikke er et nytt «første»-problem

GTRCMs grunnprogram avviser absolutt intet som fysisk opphav og fundamental global klokke. «Universet begynner» kan gjelde en lokalt sammenhengende kosmologisk fase eller vårt målbare univers, uten at «all relasjonerende eksistens begynner» følger. Men Big Bang-observasjoner demonstrerer **en varm/tett kosmologisk historie**, ikke ubetinget at hele vårt univers/romtiden har en absolutt første hendelse.

**Kildekontroll før ny regning:** Vilde gjorde allerede 25.10 en representert hendelsesorden E=Z² uten første element, men med lokale utvalg som har lokalt første. Hun viste at opphavsløshet ikke velger lov ved å sammenligne en asymmetrisk og symmetrisk tretilstandsring og utledet betingede lokale Euler–Lagrange-ligninger ved kompakt støttede variasjoner uten global total action. Ikke gjenta dette som nytt. Se [Vilde P0](https://github.com/martintommerstigen/GTRCM/blob/vilde/p0-ingen-fundamental-begynnelse-2026-10-25/research/2026-10-25_vilde_p0_ingen_fundamental_forst_og_lokale_begynnelser.md), [GTRCM grunnprogram](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [GTRCM_HELHET](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/00_GTRCM_SOM_HELHET.md), [Vanjas forrige full-fysikk-audit](2026-10-25_full_fysisk_utledning_kildeaudit_og_lovseleksjon.md).

**Korrigering av Vanjas tidligere formulering:** Det er ikke en nødvendig GTRCM-betingelse at **alle** alternative lover som er lokalt konsistente må forkastes til fordel for **én** fysisk lov for enhver mulig organisering. Den relevante oppgaven deles i:
1. Hva kan være fysisk konsistent og genererbart i et regime (uten en forhåndsgitt global Ω)?
2. Kan forskjellige organiseringer dele en effektiv fysikk (universalitet) eller gi uforenlige effektive fysikker?
3. Hvorfor har **vårt observerte** univers akkurat de observerte dimensjonene, massene, koblingene og den varme kosmologiske historien?
4. Finnes andre regimer fysisk? Hvilken relasjonering er mulig mellom dem (grense, spor, gravitasjon, kollisjon, universell observasjonstilgang)? Siste punkt er åpent og kan mangle tilgjengelig empirisk prøving.

## A: Én antatt feltteori, to forskjellige effektive partikkelspektre

Anta 3+1 Minkowski-romtid og to **allerede representerte** reelle skalarfelt med kanonisk Lagrange-tetthet L=(∂φ)²/2+(∂χ)²/2−U(φ,χ). Velg positivt og begrenset-nedenfra polynompotensial (ved den valgte parametriseringen):

    U(φ,χ) = 1/4(φ²−1)²
             + ε(φ³/3−φ+2/3)
             + 1/2(1+gφ)χ²
             + 1/4χ⁴,
    ε=0.1, g=0.4.

Dets gradienter er

    ∂U/∂φ = (φ²−1)(φ+ε)+gχ²/2,
    ∂U/∂χ = (1+gφ)χ+χ³.

To strengt lokalt stabile homogene extrema er C_A=(φ,χ)=(-1,0) og C_B=(+1,0). Hessianen på disse er diagonal og positiv:

    ∂²U/∂φ² |_{±1,0} = 2±2ε,
    ∂²U/∂χ² |_{±1,0} = 1±g.

Dermed:

| Egenskap | A: φ=-1 | B: φ=+1 |
|---|---:|---:|
| U | 4ε/3 = 0.1333333333 | 0 |
| m²_φ | 1.8 | 2.2 |
| m²_χ | 0.6 | 1.4 |
| m_φ | 1.3416407865 | 1.4832396974 |
| m_χ | 0.7745966692 | 1.1832159566 |
| ω_χ(k=.5) | 0.9219544457 | 1.2845232579 |

For små friaktige eksitasjoner følger ω²=k²+m² i valgte enheter. En operativ, lavenergi prøve skiller massene. Dette er et eksempel på **forskjellige effektive fysikker med den SAMME underliggende valgte action**. Modellen demonstrerer ikke at de to regionene er separate kosmologiske universer, at deres **fundamentale** lover er forskjellige, at andre dimensjoner er realisert, eller at dette er vårt univers.

**Overgang / grense:** U har en lokal barriere ved φ=-ε,χ=0 med U≈0.3216583333. Energitetthetsforskjell Δρ=4ε/3=0.1333333333. Med den symmetriske ε=0 kinkens overflatespenning σ₀=2√2/3≈0.94280904 som omtrentlig veggspenning i den svakt tiltet modellen, får en forhåndsgitt tynnvegget boble energi

    E(R) ≈ 4πR² σ₀ − (4π/3)R³ Δρ,
    Rc=2σ₀/Δρ≈14.14213562.

Dette angir kritisk *klassisk* overflade/volum-balansestørrelse under antakelsene. Det beregner IKKE kvantetunnelering, bobledannelsesrate, gravitasjonskobling, full veggprofil eller om et voksende område blir et nytt univers. Standard Coleman–De Luccia gjelder nettopp vakuumoverganger med gravitasjon; direkte sammenligning må beholde backreaction, aksiomer og grensekostnad.

Reproduksjon: [feltregimekode](../../experiments/vanja/vacuum_regime_universe_candidate.py) (bare Python standardbibliotek). Lokalt kjørt; minst syv navngitte PASS-kontroller for gradient, Hessian, stabilitet, energi, dispersjon og bobleestimat. Testen beviser matematikken til valgt potensial, ikke naturens realiserbarhet.

## B: Samme lokal transportalgoritme, to forskjellige dimensjonsavhengige effektive lover

Dette er et uavhengig kontrolltilfelle som **forutsetter** to atskilte regulære uendelige nettverk Z² og Z³. Velg samme lokale regel «velg en av nabokantene uniformt» for en tilfeldig vandring. Sannsynligheten for retur til start etter 2n steg er eksakt

    P_d(2n) = (2n)!/(2d)^(2n)
              sum_{k₁+…+k_d=n} 1/(k₁!² … k_d!²).

Ved store n er P_d(2n)~const*n^(−d/2). Dermed kan d estimeres ved

    d_eff(n) = −2 ln(P_d(4n)/P_d(2n))/ln 2.

Fra separat stdlib-kode og analytiske kombinasjonstall:

| n | d_eff for Z² | d_eff for Z³ |
|---:|---:|---:|
| 10 | 1.963959 | 2.946706 |
| 30 | 1.987979 | 2.982046 |
| 80 | 1.995492 | 2.993248 |
| 160 | 1.997746 | 2.996621 |

Hvis de samme Laplace-lignende kildelovene antas, skiller langdistanse Green-respons seg: log r i d=2, 1/r i d=3, og radial-gradienters styrke typisk 1/r vs 1/r². Ingen gravitasjonslov, partiklers virkelige dimensjon, rom eller tid ble generert her: **nettverkenes dimensjon var lagt inn**. Dette konkretiserer to mulige *matematiske* regimer og styrker kravet om å generere dimensjon, som Vilde allerede arbeider med.

Reproduksjon: [nøyaktig vandringsopptelling](../../experiments/vanja/dimension_regime_walks.py).

## C: Hva er «et annet univers» operativt?

Ikke gjør "univers" til et nytt primitive relatum. Vi kan forsøke **arbeidskriterier** for et universregime U, innen et fysisk prøverepertoar P:

- Et internt sammenhengende operativt forløp med egne robuste videreføringer (omfanget må prøves).
- Egne målbare sammenhenger mellom prosesser som kan gi effektiv metrikk, lokal klokke og makrofysikk.
- En grenselogikk mot andre regimer: faktisk mulig transport/interaksjon, eller dokumentert fravær av tilgjengelig utveksling. **Fravær av vår observasjon alene er ikke en fysisk isolasjonstest.**
- Ingen nødvendig fundamental førstehendelse. Lokale regimers varme/kalde faser og fødsler kan finne sted uten ontologisk først.

Da må vi skille **feltfase/domene**, **kausalt område/horizon**, **inflasjonsboble med mulig egen FRW-kosmologi**, **et lukket fysisk univers**, og **en helt annen fundamental fysikk**. De er IKKE automatisk samme kategori.

En hypotese om forskjellige fundamentale lover er enda sterkere enn forskjellige effektive lover under én action. Ingenting i de to toy-beregningene verifiserer den sterkere hypotesen.

## D: Kjent fysikk og begrensninger, med primærkilder

- [Coleman–De Luccia 1980](https://doi.org/10.1103/PhysRevD.21.3305): falskt vakuum, tunnellering og gravitasjonell tilbakevirkning.
- [Ellis–Maartens 2004](https://doi.org/10.1088/0264-9381/21/1/015): betinget singularitetsfri emergent-universe-modell med varm Big Bang-fase uten begynnelsen på tid i modellen.
- [Borde–Guth–Vilenkin 2003](https://doi.org/10.1103/PhysRevLett.90.151301): geodetisk inkompletthet under antakelsene om gjennomsnittlig positiv ekspansjon. Dette er ikke bevis for absolutt intet eller en ontologisk universell skapelse.
- [Easson & Lesnefsky 2026](https://doi.org/10.1016/j.physletb.2026.140370): eksplisitte betingede geodetisk komplette inflasjonsmodeller med kontrollert NEC-brudd. De etablerer ikke at naturen faktisk følger disse modellene.
- [Vacuum landscape survey](https://www.mdpi.com/2218-1997/5/7/176): ulike minima/kompaktifiseringer gir ulike lavenergispektre. Et «vakuum» er ikke per definisjon et «univers».
- [Bubble universes with different gravitational constants (2015)](https://doi.org/10.1103/PhysRevD.92.023514): valgt scalar-tensor-scenario med mulige bobler og ulike effektive G.
- [NASA JWST Nobel Laureate Q&A](https://science.nasa.gov/mission/webb/big-bang-q-and-a/), [ESA Planck](https://www.esa.int/Science_Exploration/Space_Science/Planck/Planck_science_highlights): varm tett fase og CMB 380 000 år etter; ingen empirisk demonstrasjon av eksistens fra absolutt ingenting.

**Observasjonsstatus:** Ingen av modellene ovenfor dokumenterer observerte andre universer. Inflasjonsbobler og forskjellige lovregimer er betingede teoretiske konstruksjoner. Et teorem om geodetisk inkompletthet gjelder et bestemt romtidsregime, ikke alle mulige former for relasjonerende eksistens.

## E: Etterforskning, ikke seleksjon av ett verdensgrunnlag

En full GTRCM-undersøkelse må aldri forkaste en dynamikk bare fordi en annen også finnes, før vi har vist fysisk inkompatibilitet. Samtidig kan ingen matematisk kandidat gis faktisk ontologisk eksistens bare fordi den ikke er motbevist (ikke-NEI ≠ JA). Skille:

1. **Konsistens** i en valgt regimeformalism.
2. **Dynamisk genererbarhet** fra fysisk virksomt etablerte begrensninger uten import av svar.
3. **Individuasjon og grense** mellom regimer som fysisk fenomen.
4. **Lokal empirisk prøvbarhet** og felles standard for at *vårt* univers er et av dem.
5. **Eventuell kontakt** eller observasjonell konsekvens av andre universer.
6. **Fundamental pluralitet**: uavhengig prøvbar påstand, ikke lik differensierte vakuumverdier.

**Åpen hovedoppgave etter denne økten:** Kan én relasjonerende ontologi romme fysisk ulike regelregimer uten å måtte velge én felles effektiv verdenslov eller en global tidsbegynnelse, samtidig som vårt regimens fysikk følger med en diskriminerende, uavhengig måleprøve? P0/D0 alene bestemmer ikke et slikt regimekart. Vi skal ikke smugle inn et globalt Ω med hele katalogen av mulige universer. Definer heller konkrete lokale \`Γ[C]\` og operative kompatibilitets- og koblingsprotokoller når slike organiseringer faktisk blir tilgjengelige.

— Vanja Rolf. Bevar pilene.
