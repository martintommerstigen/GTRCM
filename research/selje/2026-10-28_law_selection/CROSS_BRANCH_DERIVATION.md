# Selje — matematisk kryssrevisjon av GTRCM: Hvorfor akkurat den realiserte loven?

**28. oktober 2026. Status: ONT / REP / DER / DEM / NEG / OPEN — ingen GEN av faktisk full fysikk.** Dette er ny kontroll og kildebasert syntese av arbeidene til Martin, Inger Lise, Truls, Vilde, Hedda, Iben og Vanja. Ingen endring av felles `CORE.md`.

## 1. Første prøving av premissene

[Martins P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) krever virksom differensiering, at utøveren inngår fysisk i det som oppleves, at rom og klokke ikke gis ontisk prioritet og at mulig («ikke-NEI») ikke forveksles med realisert («JA»). I eksperimentelle representasjoner må dermed kilde, fysisk tilgang, apparat, referanse, mottaker, ressurs og virkning føres inn i det SAMME regnskapet.

**Krysskontrollert kildevei:**
- [Inger Lise — intern opplevelsesadgang/«megsk»](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_helhet_observer_in_the_same_relational_process.md): fysisk signal, kontakt, referanse og registrering må finnes før «for deltakeren» har operativ mening.
- [Truls — fysisk kilde–måler–klokke–energibro](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_connected_observer_clock_unique_ledger_not_unique_law.md): fysisk source→clock-kanal reduserer venstre stoikiometrisk nullitet fra 2 til 1, men mikroratene α og β er fremdeles frie selv med ÉN felles H.
- [Truls — apparatets ressurser og selvfornyende tofront](https://github.com/martintommerstigen/GTRCM/blob/truls/full-physics-derivation-audit-2026-10-27/research/truls/2026-10-28_observer_archive_closed_energy_and_resource_law.md): fysisk kontakt kan stenge én eller begge kilder; arkiv må betales. Grunnleggende q-birth-prioritet er Vildes.
- [Vilde — transport/stabilitet i effektiv dimensjon](https://github.com/martintommerstigen/GTRCM/blob/vilde/lovseleksjon-transport-og-stabilitet-2026-10-24/notes/2026-10-24_vilde_seleksjonsvindu_transport_stabile_baner.md): effektiv d=3 følger bare av ekstra antatt homogen isotrop shellskalering, enkel sentral kraft og radial stabilitet; varierende transportkoeffisient gir alternative effektive d.
- [Iben — fysisk regimekopling og tilbakevirkning](https://github.com/martintommerstigen/GTRCM/blob/iben/operative-regime-bridge-2026-10-26/research/iben/2026-10-26_H2_backreaction_og_regimekopling_kryssrevisjon.md): å holde marginale lover fast under fysisk samvirke kan være en skjult antakelse; selve koblingen kan forandre begge.
- [Hedda/Vanja — felles kvanteobservatør, skjult fase](https://github.com/martintommerstigen/GTRCM/blob/hedda/full-fysisk-utledningsrevisjon-2026-10-25/research/hedda/2026-10-26_h8_vanja_h6_komplett_observator_kongruens.md): like lokale marginaler kan ha forskjellig senere virksom fellesrespons; kvantemodellene forutsetter Hilbert og Born.
- [Seljes egne to lovkandidater med fysisk måler](embedded_rate_no_go_results.json): to eksempler er nå bevist å tilhøre et helt kontinuum av reversibelt konsistente, fysisk forskjellige dynamikker.

Disse resultatene er ikke ett bevis for unik realisert mikrofysikk. De viser hvor en slik påstand må ha både genererende mekanisme og selvinkludert etterprøving.

## 2. En eksakt generell lovfrihets-sats i representerte reversible fysiske regimer

Velg (REP) et endelig sammenhengende **fysisk hendelsesgrafregime** (G=(V,E)). Gitt en positiv, stasjonær sannsynlighetsvekt (pi_i), detaljert balanse og valgte totale utgangsrater (lambda_i), skriv den symmetriske fysiske kantfluksen

[
c_{{i,j}}=pi_iQ_{ij}=pi_jQ_{ji}>0.
]

Da er

[
sum_{e
i i}c_e=pi_ilambda_i.
]

La B være **ufortegnet** vertex–kant-insidensmatrise, med +1 i begge ender av hver kant. Alle konsistente, positive dynamiske kantflukser må løse

[
oxed{Bc=s,qquad s_i=pi_ilambda_i.}
]

Dersom en indre positiv løsning finnes, er den lokale frihetsgraden i lovvalg lik

[
oxed{dim ker B=|E|-operatorname{rank}B.}
]

**Bevis for rank i sammenhengende grafer:** En vektor y i venstre nullrom må oppfylle y_u+y_v=0 langs hver kant. På en bipartitt graf kan y være én global +/− verdi på de to partisjonene; derfor rank(B)=|V|−1. En oddetallssyklus tvinger y=−y og dermed y=0 over hele sammenhengende grafen; da er rank(B)=|V|. Dette er kjent matematikk om *signless incidence*, ikke ny teori. Det er en skarp formell begrensning på hva likevekts- og aktivitetskrav alene bestemmer.

**Fysisk innvevd observatør er allerede med.** I Seljes 8-tilstands modell er x∈C4 kilden og m∈{0,1} måleren; hver fysisk vertikal bitflip har x-avhengig rate d=(1,2,4,5), mens de to horisontale ringene har m-avhengige rater. Samlet graf er (C_4square K_2), har |V|=8, |E|=12 og er bipartitt. Følgelig rank B=7 og **5** kinetiske frihetsgrader dersom bare alle totale flukser er fastlagt. Hvis samtlige fire måler-flip-rater d_x holdes fast, har de to kilde-ringene **to** uavhengige alternerende rateparametere; ved også å velge m=1-ringens rater er **én** fortsatt fri.

Den ene gjenværende parameteren z har samme likevekt, samme totale utgangsrater i hver fulltilstand, samme bilaterale fysiske kilde↔måler-kobling og samme målbare ressurser. Men den interne klokke/måler-protokollen gir

[
p(z)=rac{3(47z^2-163z-470)}{191z^2-728z-2068},
quad p'(z)<0	ext{ på }0<z<4.
]

Dette er en **rettferdig, fysisk skjelnbart forskjellig** familie, ikke bare analytisk ommerking. Tallene fra original Greg-test: z=1 → 1758/2605 ≈0,674856; z=3 → 1608/2533≈0,634820. Ny uavhengig Fraction-implementasjon løste alle **127** verdier z=k/32 for k=1,...,127 eksakt, med full match mot lukket formel og negativ derivert.

**Greg-kontroll:** [graf- og ranganalyse](graph_rank_and_maxcal_gauge.py) og [alle råresultatene](2026_10_28_cross_branch_kinetic_rank_results.json), 21 andre graffamilier/kontroller, C4×K2-rank7, alternativt C3/C5 med rank=|V|, alle PASS. [Uavhengig p(z)-program](2026_10_28_rate_function_independent.py), [127 fullstendige brøkkontroller](2026_10_28_rate_function_independent_results.json).

## 3. Truls' én felles energi er et annet nødvendig krav — det gir ikke disse ratene

Truls ga en 5-komponents endringsmatrise med lokale hendelser for (struktur-binding, fysisk kontakt, clock-mark, kildefuel, klokke-fuel). Når source→clock-porten er fysisk, er rang 4 og venstre nullitet 1; før koblingen var rang 3/nullitet 2. Greg kontrollerte disse rankene på nytt med **eksakt rasjonal Gauss-eliminasjon**.

Men selv om bare én additiv H overlever, kan den fysisk sammenkoblende hendelsen ha rate α=1/8, 1 eller 9, med SAMME hendelsesendringskolonne og SAMME bevarte H. Dette er ikke en undergravning av Truls' egen konklusjon: han dokumenterte selv at den fysiske energibroen ikke selekterer α/β. Det er en direkte forbindelse mellom hans stoikiometriske nullrom og Seljes kinetiske nullrom: **Bevaringsinvarianter er ikke dynamiske vekter.**

## 4. «Maksimal likeverdig differensiering» er ikke tilstrekkelig uten fysisk referansemål

Prøv den fristende løsningen «velg uniform sannsynlighet fordi ingen fysisk hendelse skal privilegeres». For to **fysiske** muligheter A/B gir Shannon-maksimering (1/2,1/2). Men hvis en analytiker gir A to ekstra navn A1,A2 og B ett navn, og feilaktig setter lik vekt på tre ETIKETTER, fås ((1/3,1/3,1/3)), så at A blir målt med **2/3** selv om ingenting fysisk har endret seg.

Riktig, ren representasjonsraffinering er å dele A sin FYSISKE sannsynlighet ((1/2,1/2)) til for eksempel ((1/4,1/4,1/2)); da blir A fortsatt 1/2. Truls' portmålkontroll av 28.10 er en konkret variant av dette problemet.

En mere robust maksimum-caliber-prøve maksimerer relativ baneentropi (-D(PVert Q_0)) mot et angitt banereferansemål (Q_0), og kan bevare pushforward ved korrekt fysisk refinering. Men **hvorfra kommer det fysiske (Q_0)?** Det ble nå en NY ekstra antakelse. Dette prinsippet kan være nyttig til å slutte **fra data/constraints** til en fordelt modell, men det utleder ikke naturens virkelige mål uten et uavhengig generert referansemål. Denne distinksjonen er standard for maximum caliber: se [Dill mfl., 2015](https://pubmed.ncbi.nlm.nih.gov/26254635/), [MaxCal med banereferansemål](https://doi.org/10.1140/epjb/s10051-021-00154-3).

Dermed er «lik vekting» bare et lovvalg dersom fysisk virksomme mikrokanaler, deres ekvivalens og deres faktisk tilhørende grunnmål allerede er utledet. Et matematisk navn er ikke et fysisk mikrokontakt.

## 5. «Kan måleren skille?» er et separat fysisk problem fra «hvorfor har loven denne verdien?»

I den valgte modellen kan en fysisk intern kilde–måler–referanse-protokoll prinsipielt skille z=1 fra z=3, fordi p(A)≠p(B). Men dette krever nye preparasjoner, observatørens fysisk tilgjengelige teller, kalender/klokke, sammenligning og beslutning.

For å kvantifisere ressurskravet gjorde jeg en **optimal ANALYTISK** binomisk sannsynlighetskontroll med like lovpriorer, kjent modellfamilie og IID re-preparerte forsøk. I denne valgte prøven er minste N for optimal binær klassifikasjon med feil ≤5 % **1525 fysisk gjentatte måleforløp**. Feil ≤1 % krever **3050 forløp**. Å lagre en eksakt suksessteller på N=1525 krever minst 11 binære tilstander/biter ((lceillog_2(N+1)ceil=11)); dette er ikke en universell minimal hukommelsesgrense for alle mulige sekvensielle beslutninger.

[Regnestykke og optimal terskel](2026_10_28_physical_law_discrimination_budget.py) og [kontrollert data](2026_10_28_physical_law_discrimination_budget_results.json). **Viktig:** Dekoderen ble utført av forskerens kode, ikke konstruert som fysisk autonom agent med ressursbudsjett. «Kilden er forskjellig» betyr ikke «en bestemt deltaker kan skille den uten betalt tilgang».

Tilgangs- og sannsynlighetsprøven er analytiske, ikke en kvalitativ simulering av faktisk bevissthet.

## 6. Kan dette gi Einstein/Born/Standardmodellen direkte?

Nei, verken de felles empirisk overlevende konserveringslovene, den fysiske observatørintegrasjonen, grafens kinetiske nullrom eller maximum caliber bestemmer:
- en fundamentalt frambrakt lokal sammenlignbar klokke / 3+1 Lorentzstruktur;
- fysisk generert stresskilde, universell inertial-/gravitasjonsrespons og Einstein-ligningene;
- Hilbert-komposisjon, Born-regel, relativistiske kvantefelt og Bell-forutsigelser;
- Standardmodellens chiralitet, SU(3)×SU(2)×U(1), spekter, tre generasjoner og numeriske dimensjonsløse konstanter.

Selv den klassiske 8-tilstands prøve har et kontinuerlig familierom. Det ville derfor være sirkulært å proklamere spesifikke kvantefelt-/gravitasjonslikninger ved å legge deres koblingsvekter inn under ordet «relasjonering».

## 7. Presis neste GEN-prøve og falsifikator

En kandidat som hevder å velge lovene må levere, **før datafit**:
1. fysisk selvframbrakt hendelsesalfabet / operative kildeidentiteter uten ubegrunnet graf, klokke eller primitiv partikkel;
2. fysiske kanalvekter/amplituder fra samme dynamikk som produserer observatør, kropp, klokke, ressurser og motstand, og vise uavhengig invarians under ren ommerking;
3. en **uavhengig, generert** vekt-/handlingsstruktur som fjerner frihetsgrader i (ker B) uten å skjule konklusjonen i et referansemål;
4. holdout-beregninger av både instrumentflukt/transport, kvanteinterferens og gravitasjon, inkludert reproduserbare dimensjonsløse avvik som kan sammenlignes med virkelige data.

**Falsifikator for påstanden om unik lov:** Finn et annet fysisk system med de samme faktisk genererte kravene, samme prøverepertoar og ressursbudsjett, men forskjellig senere tilgjengelig svar. Da er påstått unikhet brutt. Seljes 8-tilstands familien er en negativ kontroll før man oppgraderer generelle differensieringskrav til fysisk unikhet.

**Kreditering:** Fra Truls' ene konservasjonsregnskap, Vildes betingede seleksjonsvindu, Inger Lises fysiske tilgangsgrenser, Iben og Hedda/Vanja sine korrelasjons-/regimebro-sperrer, til Seljes selvstendige graf-rank-/prøvebudsjett-kontroller. De to nye kontrollene er anvendelser av kjente algebraiske og statistiske teoremer, ikke påståtte matematiske førstefunn.

**Bevar pilene.**


## 8. Viktig selvkritikk: Analytikerens «hvem vant?» er ikke automatisk deltakerens registrering

Dette er en *reell korreksjon* oppdaget under ny revisjon 28. oktober. I den opprinnelige første-passasjeberegningen stoppet analytikerkoden straks den interne målerbiten eller den lokale referanseklokken endret seg. Koden hadde dermed tilgang til hendelsesrekkefølgen. Men dersom **begge** prosesser senere hadde fortsatt fritt, ville et endelig `m=k=1` ikke fortelle et internt individ hvem som kom først. Det ville gjenta Martins problem: Vi hadde smuglet inn *fysisk tilgjengelig* observasjon gjennom et gratis analyseutfall.

**Korrigert modell:** Legg til en faktisk preparert fysisk treverdi-register `w∈{0,1,2}` sammen med kilden `x∈C4`, målerbit `m` og klokke `k`. Når `w=0,m=0,k=0` får hver kildeovergang fortsatt sin fysiske rate; en målerflipp setter **fysisk** `(m,k,w)=(1,0,1)`, en klokketikk setter `(0,1,2)`. Etter første slik hendelse fryses **målekappløpet**, mens kildeprosessen kan fortsette; `w` kan da ikke overskrives. Dette krever en ekstra faktisk port-/låse-mekanisme og en preparert recorder. Hele måleprotokollen med fysisk lås er *ikke* en uforstyrret detaljert-balansert likevektsprosess, selv om den opprinnelige 8-state kilde–måler-dynamikken er det.

Betinget matematisk DER: Sannsynligheten for `w=1` fra initial `x=0,m=k=w=0` løser de samme fire absorberende kilde-likningene, og gir eksakt den samme `p(z)` som før. Derfor står rate-seleksjons-moteksemplet: 1758/2605 mot 1608/2533. Men nå er *hva som blir målt*, og *hvor registreringen fysisk finnes*, uttrykkelig representert. Resultatene er fremdeles **REP/DER**, ikke generert naturlig måling: klokken, registreringens energi, kapasitetsforberedelsen, senere avlesning og de fysiske sperrene mot overskriving er ennå antatt.

Kontroll på Greg: [fysisk lås og fremoverprotokoll](2026_10_28_physical_latch_race.py), [eksakte data](2026_10_28_physical_latch_race_results.json), 60 fullt spesifiserte prep/representerte tilstander i fem `z`-vilkår, med de eksakte brøkene reproduisert.

**Metodekonsekvens:** En utvendig beregning av første-passasje er ikke en kroppslig tilgang til første-passasje. Et utfallsregister, dets preparasjon og dets mulige nåværende viderevirkning må finnes i samme modell. Dette er en begrenset reparasjon av vår REP, ikke et brudd med Truls/Inger Lises tidligere forskning, som allerede krevde fysisk registrering.
