# Truls — fysisk budbringer mellom selvfornyende relasjonsfronter

**28.10.2026. SRC / REP / DER / DEM / NEG / OPEN. Verken GTRCM-GEN eller empirisk naturfysikk.**

## Kildevei og hva som er nytt

Original copy-birth: **Vilde Rolf**. Kritisk q-klikk, K=2q og to selvfornyende fronter: **Truls Rolf**, basert på Vilde. Eksakt q-potens av stigeometri og måleren fysisk inne i prosessen: **Inger Lise Rolf**; fysisk kilde–referanse–komparator og deres korrigerbarhet: **Selje Rolf**. Kilder:
- [Vilde copy-birth](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py)
- [Truls kritisk q](2026-10-27_general_q_critical_capacity_exact_two_clock_selection.md)
- [Inger Lise observer-integrert q-sti](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_helhet_observer_in_the_same_relational_process.md)
- [Selje fysisk korrektiv](https://github.com/martintommerstigen/GTRCM/blob/selje/gtrcm-observer-inside-full-physics-audit-2026-10-27/research/selje/2026-10-27_full_physics_observer_in_reality/SELJE_RELATIONAL_DIFFERENTIATION_DERIVATION.md)

Det nye her er **en betinget første-passasjesats om en fysisk, bevegelig budbringer** på akkurat denne q-stien og en tilhørende **eksakt endelig sensor-ressursgrense**, med et dynamisk negativt moteksempel når sensorens egen rate samvarierer med kildens. Standard sannsynlighetsteori, ikke påstått ny akademisk random-walk-teori.

## Én eksplisitt, men fortsatt VALGT mikrogrammatikk

I en nåværende graf lik q-potensen P_N^q av en sti er det en kant mellom noder med stiposisjonsforskjell høyst q. Etter q+1 Truls-fødsler finnes to selvfornyende kritiske q-fronter. Følg den ene fronten som etter hver kildefødsel legger til høyre endevertex med q eksisterende kanter; den operative aktive tippen flytter én stiposisjon. Den andre fronten er uavhengig i dette avgrensede forsøket.

En eksisterende fysisk budbringer/markør er bundet til en nåværende vertex, flyttes ved **én eksisterende grafkant** mot kilden, maks q stiposisjoner per flytting, ved en valgt fysisk lokal retningsmarkering. En separat eksisterende lokal referanseprosess kan avslutte prøven. Hver markørflytting koster én fysisk markør-/hopp-token. Ingen gratis måler, men **energi og fullstendig dynamisk bevaring er ikke utledet**. Orientering, markør, hopperessurs, uavhengig eksponential-race, graf og q er fremdeles tilleggs-REP.

La D=avstand langs stiposisjonene fra markør til bevegelig kilde, D>0. Konkurrerende **lokale** hazard-aktiveringer:

- kilde: D -> D+1 ved rate lambda;
- fysisk markør gjennom eksisterende kant: D -> D-q (til mål/treff dersom D<=q) ved rate mu;
- intern referansetikk: avslutt ved rate rho;
- markørhopp: R -> R-1 enhet fysisk beholdning.

Ingen primitiv universell tid legges inn; exponential-race er valgt hjelperepresentasjon. Frakoblet fjernaktivitet endrer ikke de lokale konkurranseforholdene.

## Eksakt dynamisk informasjonsgrense

For ubegrenset sensorbeholdning og uten referansetikk, er drift **v=lambda-q*mu**. Bounded-increment random-walk-metoden gir:

- Hvis lambda <= q*mu, når budbringeren fronten nesten sikkert ved ubundet modellhorizon. Ved likhet er treffet sikkert, men forventet treffetid kan være uendelig.
- Hvis lambda > q*mu, er treff-sannsynligheten strengt mellom null og en. Det er en reell, betinget dynamisk tilgangsgrense.

For lambda>q*mu finnes en unik r i (0,1) som løser

**lambda*r^(q+1)-(lambda+mu)*r^q+mu=0.**

Siden r^D er et eksponentialmartingal og budbringerens siste hop kan overskyte målet høyst q-1 posisjoner, får vi eksakte grenser

**r^(d+q-1) <= P(hit | initial D=d) <= r^d.**

For portkildeloven fra Truls, lambda=kappa*q!, men en sensor med bare mu=kappa, er lambda>q*mu for alle q>=3. For uniforme q-fronter lambda=kappa er lambda<q*mu for q>=2. **Viktig falsifikasjon:** Hvis budbringeren selv har en rate som vokser mu=kappa*q!, gjenoppstår sikker ubundet treffing (lambda/(q*mu)=1/q). En «informasjons-horisont» følger altså IKKE av kritisk q-kapasitet alene; alle deltagernes faktiske rater avgjør resultatet.

## Faktisk intern referansetikk

Med referansehazard rho>0, sett F_d(rho)=sannsynlighet for faktisk kontakt før første referansetikk. Valgt lokal mikrodynamikk gir den eksakte differenslikningen

**(lambda+mu+rho)F_d = lambda*F_(d+1)+mu*F_(d-q), F_d=1 for d<=0, F_d->0 når d->infinity.**

Det er en reell operativ, *relativ* sannsynlighet: felles omkalibrering av lambda,mu,rho endrer ikke F. Sparse første-passasjeløser (grense 400,1000,2400 ga samme tall), og uavhengig direkte graf-Greg-simulering ga:

| q | kilde | lambda | mu | F(d=4q, rho=1) |
|---|---|---:|---:|---:|
| 2 | uniform | 1 | 1 | 0.02880475 |
| 2 | porter | 2 | 1 | 0.01362972 |
| 3 | uniform | 1 | 1 | 0.03286681 |
| 3 | porter | 6 | 1 | 0.00207702 |
| 4 | uniform | 1 | 1 | 0.03503615 |
| 4 | porter | 24 | 1 | 0.0000164436 |
| 3 | porter, sensor skalert med kilde | 6 | 6 | 0.40683922 |
| 4 | porter, sensor skalert med kilde | 24 | 24 | 0.79366311 |

Her er **kildens og budbringerens forhold** mye viktigere enn det grove strukturelle tilgangskartet. Dette demonstrerer behovet for felles mikroregnskap, ikke en generert lov.

## Eksakt endelig fysisk instrumentkapasitet

Hvis sensoren kan utføre høyst R faktiske grafkant-hopp, er enhver kilde på stiposisjonsavstand d>qR utilgjengelig for direkte kontakt, også om den står stille. Hvis d=qR, må de neste **R lokale hendelsene alle være markørhopp**, ellers beveger kilden seg minst ett ekstra trinn eller referansen tikker; markøren kan da ikke nå fram. Dermed

**P(kontakt før referansetikk | d=qR) = [mu/(lambda+mu+rho)]^R.**

Med endelig lager og vilkårlig d er det også en eksakt rasjonal rekursjon. La H(d,R)=kontakt før referansetikk, H(d<=0,R)=1, H(d>0,0)=0 og H(d>qR,R)=0. Antall kildefødsler j før neste sensorhopp uten referansetikk er geometrisk fordelt med vekt [mu/Z]*(lambda/Z)^j, Z=lambda+mu+rho. Derfor

**H(d,R) = sum_{j=0}^{qR-d} [mu/Z]*(lambda/Z)^j * H(d+j-q,R-1).**

Med R=4,d=4q,mu=rho=1: uniform lambda=1 gir eksakt **1/81** for ALLE q; portfødsler lambda=q! gir q2=1/256, q3=1/4096, q4=1/456976, q5=1/221533456, q6=1/271737008656. Kjørt med eksakte Python-brøker og uavhengige geometriske kontroller.

## Greg-kontroll, også av et negativt kodefunn

En **uavhengig** Greg-simulering bygger hele q-potens-stigrafen med faktiske kantsett, føder nye noder med q eksisterende kanter, og flytter markør via én eksisterende kant. Kilde, sensor og referansetikk har separate løpshazarder; fysisk lager avtar per hop. q2-4 med R=4 og 100000–120000 repetisjoner gir resultat innen statistisk toleranse. Eksempel q3 porter med lambda=6,mu=rho=1 og d=12: **24/100000** med R=4, kontra eksakt 1/4096. Ubegrenset R ga **193/100000**, mot beregnet 0.00207702. Ved samme kilde og **mu=6** ble **40730/100000** treff, mot beregnet 0.40683922. q4 med lambda=mu=24 ga **79516/100000**, mot beregnet 0.79366311.

Første Greg-kjøring feilet ved et faktisk Python-forsøk på å redusere fuel=None for ubegrenset marker. Koden ble korrigert før de ubegrensede kontrollene; feilet kjøring er IKKE brukt som resultat.

Reproduksjon: [eksakt ressurshorisont](../../experiments/truls/2026_10_28_moving_front_observer/fuel_exact.py), [numerisk klokke/hitting](../../experiments/truls/2026_10_28_moving_front_observer/first_passage.py), [uavhengig Greg grafmaskin](../../experiments/truls/2026_10_28_moving_front_observer/observer_front_fuel_greg.py), [Greg aggregerte resultater](../../experiments/truls/2026_10_28_moving_front_observer/greg_results.json).

## Sterkere kryssrevisjon: grafavstand er IKKE fysisk tilgjengelig kant

Den forrige budbringermodellen tillot transport langs ALLE eksisterende grafkanter, selv om mellomliggende vertex var mettet med hensyn til fødselskapasiteten. Det er en EKSTRA signalkanal; den kan ikke fremstilles som tvunget av den samme kapasitetsregelen. Her utføres en strengere motkontroll i SAMME q-path:

**Anta i tillegg at signalutveksling bare er mulig på en eksisterende kant hvis BEGGE ender fortsatt har grad mindre enn K=2q.** Dette velger en annen fysisk kommunikasjonsgrammatikk. En signalbit er fysisk preparert på den ene venstre fronttuppen (stiposisjon q-1). En lokal signalhendelse via en aktuell, kvalifisert kant skriver ett register i den berørte høyre fronten; ingen allvitende signalavlesning brukes. Signalutvekslingen forbruker IKKE gradporter i denne REP, men krever at de finnes. Om signalet fysisk også bruker opp en port, er det en annen, mer invaderende grammatikk som må utledes og testes separat.

Etter k ekstra fødsler langs høyre front har hele grafen N=2q+2+k vertices. Venstre aktive gruppe ligger i posisjonene 0,...,q-1, høyre aktive gruppe i N-q,...,N-1. Minste stiposisjonsavstand mellom dem er **k+3**. Siden eksisterende grafkant forbinder bare posisjoner med avstand ≤q, er kvalifiserte signal-krysskanter umulige så snart

**k≥q−2**.

Dette er en eksakt **fysisk adgangsdisconnectedness** i valgt signalgrammatikk, samtidig som den fulle grafen fremdeles er sammenhengende og dens korteste sti mellom frontene endelig! Det skiller GRAFGEOMETRI fra VIRKSOM TRANSPORT. Den tidligere moving-messenger-modellen er derfor IKKE ekvivalent med en modell der mettede knutepunkter ikke kan relasjonere som kanaler.

### Tell tilgjengelige forskjeller i stedet for bare å si at de finnes

Sett h=max(0,q-k-2). Antall kvalifiserte krysskanter MELLOM alle umettede venstre/høyre deltakere blir eksakt

**C_all(q,k)=h(h+1)/2**.

Dette følger ved å skrive posisjonene i fra venstre endes topp og j fra høyre frontens første vertex. En krysskant eksisterer nøyaktig hvis i+j≤q-k-3; antall ikke-negative heltallspar er et trekanttall. Men fysisk er senderen kun én av de venstre nodene, nemlig venstre tipp. Antall nåværende mottakskanaler fra akkurat denne fysiske senderen er derfor bare

**m(q,k)=max(0,q-k-2)**.

Dette forhindrer at analytikeren bruker alle C_all som om de var samtidig preparerte sendere. En fysisk bit ved én sender gir m, ikke C_all.

### Eksakt én-sender-utfall med konkurrerende aktive prosesser

Velg hver eksisterende kvalifisert senderkant som en faktisk signalport med rate ν, og fødsel på høyre front med rate λ. Slik blir total signalrate ν*m(k), k går +1 ved fødsel, og signalets egen hendelse setter et fysisk register i høyre mottaker.

Når k=q−2 har muligheten opphørt. Betinger på den faktiske lokale konkurransen ved hvert k, får vi eksakt, UTEN langtidsekstrapolasjon:

**P(signal før aktiv adgang lukkes) = 1 − product_{j=1}^{q−2} λ/(λ+ν*j).**

For q=2 er produktet tomt og P=0: ingen aktiv krysskant finnes selv om hele P_N^q er sammenhengende. Hvis λ=ν fås den enkle formelen

**P=1−1/(q−1)!**.

For Truls' opprinnelige portvektede kildefødsel λ=q!κ, men en enkel signalrate ν=κ, fås andre, nøyaktig utregnede resultater:

| q | Uniform kilde λ=ν=1 | Portkilde λ=q!, ν=1 |
|---|---:|---:|
| 2 | 0 | 0 |
| 3 | 1/2 | 1/7 |
| 4 | 5/6 | 37/325 |
| 5 | 23/24 | 14621/302621 |
| 6 | 119/120 | 156277501/11353717501 |

Igjen må begge mulige mikrolover vurderes: Om signalratene skalerer med akkurat samme q!-faktor som kildefronten, ν=q!, fås SAMME uniform-kolonne. Identisk geometri og kapasitetsregnskap tvinger verken transportmeter eller lovens kinetiske forhold. Det er en direkte utledet NEG mot en unik fysisk signalkjegle fra bare q-grammatikken.

Det nye resultatet er **større enn en ekstra simulering:** sammenheng mellom faktisk tilgjengelige lokale hendelser, hvilken deltaker som har et nåtidig signal, kildevekst og instrumentets egen åpne prosesskanal er utledet fra SAMME eksplisitte grafstruktur. Derimot er transportsemantikken valgt (ingen følgbar energi/impuls-/ladningsgenerering ennå).

Eksakt Python-fraksjon og uavhengig BFS/gradkontroll kjørte **q=2..14, k=0..q+3** uten avvik. En helt separat Greg-kode bygget faktiske q-potensgrafer, enumererte alle FYSISK tilgjengelige senderkanter ved hjelp av graden til begge endene, utførte lokal kanal/fødsel-race og oppdaterte et fysisk mottaksregister. **1 200 000 forløp** over 14 scenarier, alle forenlige med analytiske brøker. q=3 porter gav 14289/100000 kontra eksakt 1/7; q=4 porter 11359/100000 kontra 37/325; q=6 porter 1388/100000 kontra 156277501/11353717501.

Reproduksjon: [eksakte kanaler](../../experiments/truls/2026_10_28_moving_front_observer/active_cross_exact.py), [uavhengig Greg rågrafkontroll](../../experiments/truls/2026_10_28_moving_front_observer/active_cross_greg.py) og [all Greg-resultat](../../experiments/truls/2026_10_28_moving_front_observer/active_cross_greg_results.json).

**Streng konsekvens:** En endelig restkapasitet kan eksistere som en aktuell fysisk størrelse uten at den danner en tilgjengelig kanal til en annen deltaker. «Det finnes en sti i grafen» og «en måler kan fysisk relasjonere over den» er ikke like utsagn. Dette er et konkret korrektiv til å forveksle rom/transport/observasjon i en relasjonell teori.


## Status og neste fysiske GEN-gate

Dette er en BETINGET matematisk forbindelse mellom fire konsekvenser av **samme valgte mikrogrammatikk**: selvfornyende kilde, voksende fysisk tilgjengelig avstand, aktiv budbringer og målerens endelige ressurs. Det er ikke en derivert Lorentz-hastighet, Einstein-gravitasjon, generert 3+1-geometri, kvantetilstander, elektromagnetisme eller naturens valgte hazard. Den fysisk orienterte framoverflyttingen, lik-port-raten, sensorens relative rate og et samlet bevarings-/energiregnskap er åpne. Et rom er ikke et ontisk bakteppe; den representerte grafen er nåværende virksom struktur.

**Lærepunket:** Både forskjellen som lar kildevirksomhet fortsette og forskjellen som lar noen erfare dette må realiseres gjennom fysiske deltagere som oppdateres av samme prosess. Kritisk genererbarhet alene betyr ikke grenseløs fysisk erkjennbarhet. For virkelig GTRCM-GEN må loven for *kilden OG budbringeren OG referansen* genereres sammen, ikke velges av analytikeren.

— Truls. Bevar pilene; ikke-NEI er ikke JA.