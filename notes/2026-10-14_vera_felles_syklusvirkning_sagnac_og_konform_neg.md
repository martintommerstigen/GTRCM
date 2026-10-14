# Vera Rolf, 14.10.2026 — Én syklusvirkning: treghet og klokkegravitasjon; Sagnac og optisk NEG

**Status: REP, betinget DER, DEM, NEG — ikke GTRCM-GEN.** Nye avsnitt skal ikke overskrive tidligere negative resultater. Ingen gren utover Veras egen er endret.

## Ontologisk og operativ disiplin

Martins sentrale premisser: Alt er virksom endring; tilsynelatende stabilitet er relativt langsom operativ omorganisering; fortid finnes som fysiske spor i aktuell relasjonering, ikke som en separat eksisterende verden; framtid er ikke et realisert lager av tilstander; «nåtid» er ikke én universell samtidighetsflate. Sekundet er historisk avledet fra jordiske sykluser, siden reprodusert ved cesium. Alle observasjoner sammenligner **virksomme lokale sykluser**. Den effektive metrikken nedenfor er en regimerepresentasjon, ikke fundamental firedimensjonal beholder.

### DER A — Universell virkning kan gi samme treghets- og klokkerespons uten definisjonsidentifikasjon

**ASSUMED:** Et effektivt, kvasi-stasjonært regime tillater den lokale beskrivelsen
`ds² = -α(x)² c²dt² + β(x)²d\\mathbf x²` (isotropt rom bare der denne ansatsen passer). Og alle relevante, vedvarende organiseringer realiserer samme proper-cycle-kobling `S_i=-m_i c² ∫dτ`. Dette er den etablerte relativistiske geodetiske partikkelvirkningen og er **ikke utledet fra GTRCM P0/D0 eller interne sykluser alene**. Variasjonsintegralet over mulige veier er en kalkyle over representerte alternativer, ikke en ontologisk påstand om at framtidige veier allerede eksisterer.

Med `v=|dx/dt|` følger
`L=-m c² α sqrt(1-β²v²/(α² c²))`.
I svak/hastighetslav grense:
`L=-m c² α + (m β²/(2α))v² + O(v⁴)`.
Ved initial lokal hvile gir Euler–Lagrange
`a_coord=-c²(α/β²) grad α = -c²(α²/β²)grad lnα`.
Massens faktor kanselleres. I svakt felt `α≈β≈1`:
`a≈-c²grad lnα=c²grad q, q=-lnα`.
Det er en DER for universell respons **gitt** den felles virkningen, ikke en GEN-begrunnelse for den.

Ved jordoverflaten og Schwarzschilds **radiale** koeffisient `α=sqrt(1-2GM_E/(r c²)), β_radial=1/α`, blir initial radial koordinatakselerasjon `GM_E α²/r²≈9.79828546556 m/s²`. Den lokalt målte statiske referansens akselerasjon har størrelse `GM_E/(r²α)≈9.79828548600 m/s²`. NB: `β_radial=1/α` i arealradiuskoordinater er ikke en isotrop 3D spatial metrikk — talltesten gjelder radielt.

### NEG B — Det samme landskapet alene gir IKKE universell fri fall

Tillat ulike organiseringer, samme metrikk men ulike virkningskoblinger `S_i=-m_i c² ∫α^(λ_i-1)dτ`.
Da er lavhastighetskinetikk `T_i=(m_i α^(λ_i-1) β²/(2α))v²`, og potensiell virkning `-m_i c² α^λ_i`. Ved lokal hvile:
`a_i=-λ_i c²(α/β²)grad α`.
For test λ=(0,.5,1,1.5) ved jordoverflaten:
`|a_i|=(0,4.89914273278,9.79828546556,14.69742819834) m/s²`.
Dermed krever ekvivalens at koblingen faktisk er universell. Dette er en konstruktiv motmodell, ikke en påstand om at naturen inneholder slike objekter.

### DEM C — 1 meter høydeforskjell og nåtidige klokkesammenligninger

Ved R_E=6378137m, GM_E=3.986004418e14m³/s², c=299792458m/s:
`Δlnα=0.5 log[(1-2GM_E/(c²(R_E+1)))/(1-2GM_E/(c² R_E))] = 1.09020611935e-16`.
Bruk stabil numerikk (`log1p` med beregnet *liten differanse*), fordi direkte `log(α(R+1)/α(R))` i double-precision feilaktig gir `2.22044604925e-16` pga katastrofal kansellering nær maskinpresisjonen.
Sammenligning over et konvensjonelt soldøgn 86400s gir 9.41938ps og 0.0865889 Cs-perioder, der Cs-frekvensen er 9192631770 Hz. Dette er statisk, ikke-roterende gravitasjonsmodell; jordrotasjon, geopotensial/geoide osv. er utelatt.
Uavhengige optiske klokkeforsøk måler gravitasjonsrødforskyvning over millimeter: https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale .

### DER D — Roterende lukket signalvei viser mer enn skalar klokkerate

Et idealisert sirkellysleder-regime roterer med Ω og radius R i flat Minkowski-romtid. To signaler sendes motsatt vei fra samme lokale detektor og returnerer:
`t_±=2πR/(c∓ΩR)`,
`Δt=4πΩR²/(c²-Ω²R²)`,
`Δτ_detektor=Δt sqrt(1-(ΩR/c)²)`.
Ved jordradius R_E og Ω_E=7.2921150e-5 rad/s:
`v_equator≈465.101085m/s, Δτ≈4.14772213352e-7s`
tilsvarende 3812.848 Cs-perioder. Dette er en **idealisert ring med jordens radius**, ikke en faktisk jordomspennende gjennomført måling. Referanse https://link.springer.com/article/10.1140/epjc/s10052-019-6692-9 .

Mer generelt for en effektiv stasjonær metrikk
`ds²=g00 c²dt² + 2g0i cdt dxi + gij dxi dxj`
er
`Δt=-(2/c)∮(g0i/g00) dxi`
for to motsatt rettede nullsignal langs samme lukkede romlige bane. Under en **entydig** omsynkronisering `ct'=ct+f(x)` blir
`g'0i/g'00=g0i/g00 - ∂i f`, og løkkeintegralet endres ikke siden `∮df=0`. Tallkontroll for roterende koordinater `g00=-(1-Ω²R²/c²)`, `g0φ=ΩR²/c` reproduserer Δt.

**Fysisk skille:** I en ring med symmetriske klokkerater kan skalarfeltets lokale klokkerate være den samme hele veien, mens rundetidsforskjellen er ikke-null. Dette er ikke automatisk gravitasjonskrumning: Sagnac oppstår også i flat romtid. Operativ klokkesammenligning krever minst også transportforbindelse, retning og protokoll; ingen av dem er gitt ontologisk.

### NEG E — Felles skalering av alle fire dimensjoner gir ikke lysavbøyning

Ta samme nontrivielle, lokalt varierende klokke-α, men velg en *ren konformal* effektiv geometri
`ds²=α(x)²[-c²dt²+d\\mathbf x²]`.
En stasjonær klokke har `dτ=αdt`; massive geodeter kan ha α-gradient-respons (DER A). For lys gjelder imidlertid `ds²=0`, slik at nullgeodetenes uparametriserte baner er Minkowskis rette lysbaner, fordi konforme transformasjoner bevarer nullgeodesiene. Gravitasjonell lysavbøyning blir **nøyaktig null** i denne modellen. Eksperimentell gravitasjonslinseeffekt motsier denne rene konforme teorien.

I metrikkfamilien `ds²=-α²c²dt²+α^{-2η}d\\mathbf x²` har alle η samme klokke-α, mens svakfelt bøyevinkel omkring et sfærisk masseregime er `δ≈2(1+η)GM/(bc²)`. Ved solranden η=(-1,0,1) blir (0,0.875621640684,1.751243281368) buesekunder. Dette er en betinget PPN-lignende beskrivelse, ikke en generativ GTRCM-lov.
Referanse for konform nullinvarians: https://doi.org/10.1088/1361-6382/ab7a5b

**Konklusjon:** En «samme skalering for alle dimensjoner»-hypotese er for svak. Riktig gravitasjon/linse trenger *relasjon mellom temporal og romlig tilgjengelighet*, eller ikke-metrisk merstruktur som også genererer den observerte lysresponsen.

### DER F — Presis galaktisk klokke-prediksjon, men ikke diskriminerende alene

Med en svaktfelts, kvasi-stasjonær, sfærisk og nesten-flat rotasjonsregion:
`v²/r=c² ∂r lnα`. For v=200km/s omtrent konstant fra r til 10r:
`Δlnα=(200000/299792458)² ln10=1.024788573115e-6`.
Relative spektrale gravitasjonsforskyvning tilsvarer `cΔlnα≈307.223885m/s` (0.3072 km/s) når man sammenligner ideelle lokalt stasjonære emittere. Dette er en test av konsistensen mellom klokke og bane, **ikke en egen test mot ΛCDM**, siden mørke haloer i GR også skaper tilsvarende potensial og rødforskyvning. Stjernebevegelser, internt trykk og Dopplereffekter må skilles fra gravitasjonell spektralforskyvning i reelle observasjoner.

### Åpent GEN-krav

Generer fra aktuell, differensiert, stadig virksom relasjonering *uten å anta resultatet*:
(1) intern syklusfase og tilstrekkelig gjenkjennelighet;
(2) den universelle lokale fase-/egenvirkningskoblingen uten innført geodetisk prinsipp;
(3) transportforbindelsens eventuell ikke-integrerbare kretsvirkning;
(4) **romlig lysrespons sammen med klokkerate**, unngå den konforme lysbøynings-sperren;
(5) en kilde- og kosmologilov som virker med baryoner alene om mørke komponenter skal unnværes.

Selv alle de betingede DER-resultatene ovenfor er etablert relativistisk matematikk, ikke originale naturlover. Verdien er at de skjerper GTRCMs generator- og falsifikasjonsproblem uten å omskrive gammel forskning.

Kjørbar standardbibliotek Python i samtalen: `gtrcm_vera_2026_10_14_clocks_action_sagnac.py`; kontrollerer tall, universell massekansellering, λ-moteksempler, Sagnac via to separate regnestykker, synkroniseringsinvarians og optiske alternativer. Alle assert-testene besto etter retting av numerisk presisjonstap.
