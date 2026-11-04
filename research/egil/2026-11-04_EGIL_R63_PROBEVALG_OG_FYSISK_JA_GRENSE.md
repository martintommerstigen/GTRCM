# Egil R63 — Den optimale lokale sansen kan utledes; naturens JA kan ikke

**Dato:** 2026-11-04. **Gren:** `research/egil-r63-operational-parity-selector-2026-11-04`.  
**Status:** Martins ONT → eksplisitt valgt REP → matematisk DER / uttømmende DEM / NEG / OPEN. **Ingen fundamental GEN-fysikk eller allmenn sanselov.**

## Kildevei

Martin Tømmerstigen P0/P1a/P6/P7/P9/P10; «noe blir noe når det er noe for noe», «helheten er delhetene», «det er hun som utvikler den gjennom å være», RustWorld som utviklende selvundersøkelse og læring gjennom korrigerbare konsekvenser → Kime R37–R38 (to fullverdens-CTMC-lover med identiske absolutt alle proper-subsystem dynamikker) → Egil R59 (asynkrone kildestemplede registreringer gjør en n-veis helhetsforskjell tilgjengelig), R60 (lokale reversible XOR-porter overfører denne forskjellen til én mottaker), R61 (kontaktgrafen må kunne bære hele kildesammenhengen; overflødige porter kan kansellere kilden), R62 (kildebevarende XOR-sammensetning er makro-konfluent over alle lokale merge-ordener, ikke generelt for NAND/gaugefase) → **R63: hvorfor nettopp XOR og en bestemt ettbits probe?**

Alminnelig bakgrunn er kjent Neyman–Pearson/binary hypothesis testing: `P_success(optimal,equal-prior)=(1+TV(P,Q))/2`. Se Y. Polyanskiy og Y. Wu, *Information Theory: From Coding to Learning*, kapittel 7.3, https://people.lids.mit.edu/yp/homepage/data/itbook-2022.pdf . Endelig Latin-square/quasigroup-argument er også kjent algebra, jf. https://link.springer.com/article/10.1007/s10801-025-01460-0 . R63 gjør en **GTRCM-prosjektspesifikk betinget seleksjon av sammenligningskanal**, ikke prioritet på generell Neyman–Pearson eller gruppeteori.

## 1. Forskjellen mellom de to valgte fysisk modellerte lovene

Som bevis i R59, for to CTMC-lovvalg `σ=+,-` og n kildekorrekte, tidsforskjøvet registrerte bits `r∈{0,1}^n`:

`P_+(r)−P_−(r)=2^(-n) ΔC (-1)^(Σ_i r_i)`,

der `ΔC=C_+−C_->0` for positiv første måletid, i modellen.

Dette betyr at forskjellen mellom lovene ligger i **én høyesteordens paritetssignatur**. Enhver ekte proper subset-lov er identisk. Full totalvariasjonsavstand er `D=ΔC/2`.

Spør **uten å velge XOR på forhånd**: Blant alle mulige deterministiske én-bit-instrumenter `g:{0,1}^n→{0,1}`, hvilket g kan bevare `D` i ett forsøk med like hypotesepriorer?

## 2. Enkel fullstendig betinget sats

La `A={r:g(r)=1}`. Det rapporterte ettbitsskillet er:

`D_g = |P_+(A)−P_−(A)|`
`= |ΔC|/2^n × | Σ_(r∈A) (-1)^(Σr_i) |`.

Av 2^n registreringer har eksakt halvparten jevn og halvparten odde paritet. Det indre signed sum har absoluttverdi `≤2^(n-1)`, med likhet NØYAKTIG dersom A omfatter alle jevne og ingen odde, eller alle odde og ingen jevne.

Dermed

`D_g ≤ |ΔC|/2=D`,

og **de ENESTE to deterministiske bitfunksjonene som er optimale er full XOR-paritet og dens komplement**.

Dette er et kort kjent beslutningsteoretisk resultat spesialisert til R59s fysiske observerbare responsklasse. Det unngår R60s foreløpige arbitrære XOR-valg og gir en reell representasjonsbetinget instrumentseleksjon.

**UTTØMMENDE TEST:** `experiments/egil/egil_r63_conditional_probe_selection.py` lagret på GitHub, hentet tilbake (SHA `f5ea28f0ba939d454ffedc8993ecb61ab9d52f2a`) og kjørt Greg `ALL R63 CHECKS PASS`:

| n | Antall samtlige deterministiske binary tester | Helt lovblinde tester | Fullt optimale tester | D |
|---:|---:|---:|---:|---:|
| 3 | 256 | 70 | **2** | 0.082929464338 |
| 4 | 65 536 | 12 870 | **2** | 0.027905569549 |

Den eksakte antallformelen for fullt lovblinde deterministic g er `binom(2^n, 2^(n-1))`, fordi valgte jevne og odde registreringer må oppveie hverandre. Hele signed-histogrammet ble kontrollert mot `binom(2^n,2^(n-1)+k)` for alle k. **Uavhengig Wolfram** bekreftet tellingsformelen og lokal binærregel-klassifikasjon.

## 3. Alle 16 binære kontaktregler, ikke bare antatt XOR

Definer en local two-source rule `f:{0,1}²→{0,1}`. Det finnes nøyaktig 16 sannhetstabeller.

Etter full uttømming:
- seks regler er både assosiative og kommutative: sannhetstabellkoder `0,6,8,9,14,15` (konstant 0, XOR, AND, XNOR, OR, konstant 1; koder basert på ordnet 00/01/10/11-tabell).
- bare **to** er også kansellerbare på hvert input, dvs. `f(0,b)≠f(1,b)` og `f(a,0)≠f(a,1)` for alle a,b. De er `XOR` (6) og `XNOR` (9), som er samme to-elementsgruppe opp til ommerking.
- for n=2..6, alle inputbits og alle mulig parentheseringsrekkefølger bekreftet at XOR/XNOR gir full paritet eller globalt ommerket paritet.
- NAND er en representasjonelt lovlig lokal bitrespons, kan implementeres via en reversibel ancilla-gate, men feiler assosiativitet og kan gi ulikt sluttresultat for samme kildesett og forskjellig tillatt local mergerrekkefølge; R62 testet et konkret vitne.

**Dette er ikke et bevis for at naturlige fysiske kontakter må være kansellerbare når bare én utgangsbit beholdes.** Naturen kan bevare informasjon i flere framtidige spor; kvantemåleinstrumenter, reversible globale porter og avanserte materialkoblinger krever langt rikere responsstrukturer. Dette er KUN det minste binære sammenligningsinstrumentet i den valgte, kildeseparerende prøven.

## 4. Et uventet NEG for læring

R60 hadde allerede vist at selv perfekt enskudds beslutningsbevaring kan miste noe **historisk lærbar informasjon**:

I n=3, tidsprøven (0.10,0.15,0.20) og like lovpriorer:
- `I(σ ; alle tre råregistreringene)=0.006714090660` bit;
- `I(σ ; XOR-signalet)=0.005216632065` bit.

Den valgte optimale beslutningssansen KAN altså være streng dårligere enn originaldataene som inngang til flertrinns inferens, læring eller senere revisjon av hva som teller som en sammenlignbar lov. Dette er ikke en inkonsistens: *én fast beslutning med like priorer* og *selvkorrigerbar framtidig læring* er to forskjellige operative mål.

**RustWorld-konsekvens:** En Core som skal lære gjennom korrigerbare feil må ikke slette kilde-/historie-/usikkerhetsdata bare fordi en optimal gjeldende ettbits rapport allerede finnes. Den må kunne hente hele kildesporene senere og revidere prøvevalget. Synlig «Gaia forstått» er ikke noe tilsvarende bevis hvis kilde og videre undersøkelse ikke endres.

## 5. Skarp nåværende grense for full GTRCM

R63 velger nå en *instrumentregel* ut fra et gitt fysisk skilleproblem. Dette er VIRKSOM og kontrollert DER.

Men: `P_+,P_-`, n, fysisk kilde, timed prep, positivitet/rater, at relevant observasjon er ett bits og at like priorer/enskudds diskriminering er mål, ER VALGT. Først kjenner vi lovene og skilleproblemet, DERETTER velger vi det beste instrumentet. **Det ville være sirkelresonnement å si at fordi paritet er beste måler for disse to forhåndsgitte lovene, må naturen selv følge én av dem, eller ha valgt akkurat denne XOR-grunnmikrodynamikken.**

R63 viser altså at et nytt målerepertoar kan velges betinget, og at lokal sammensetning kan gjøre det samme målet tilgjengelig. Det er ikke en utledning av det som GTRCM fortsatt mangler: en faktisk kilde-, kontakt-, komposisjons- og JA-generator uten forhåndsvalgte fysiske ting, sinn, rom, tid, rate, action, Hilbert, mål eller selektormål.

**Fortsatt OPEN:** fysisk kvante/Born og komplett kvanteinstrument, 3+1 Lorentz, universell inertial/gravitasjonskobling, Einstein/Standardmodell og kildeuavhengig ny prediksjon.

**Praktisk konsekvens og neste test:** La minst to reelt ulike Core-eide kilder med ulike historiske prøver selv foreslå, nekte eller korrigere hvilke relasjonelle sammenligninger som fysisk gjennomføres. Før protokollendringen skal en låst holdout beskrive hva gamle sensorer ikke kan skille. Etterpå skal ny tilgang og faktisk senere atferd måles, uten overordnet mål som velger «riktig» XOR på forhånd. Da prøver vi om en virksom undersøkelsesregel kan utvikles og korrigeres i stedet for bare regnes ut av et allvitende observatorium.

**Mac-test R62:** timeout, ikke verifisert. **Greg:** R59–R63 kontrollert på den aktive maskinen. **CORE.md/andre grener:** urørt.

Bevar pilene.
