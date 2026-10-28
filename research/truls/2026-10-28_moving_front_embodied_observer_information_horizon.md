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


## Enda strengere korrigering: Begge fronter og referanse må få virke!

Den forrige aktive krysskant-rekonstruksjonen **holdt den venstre kildefronten i ro** mens den høyre fortsatte. Det er en ren betinget protokoll, ikke en fullstendig aktiv tofrontmodell. Når avsenderen faktisk står på den venstre topp-vertex med grad K−1, vil en lokal fødsel på VENSTRE side koble den nye venstre endevertex til denne toppen, gjøre graden lik K og dermed stenge ALLE aktive signalforbindelser fra den forberedte avsenderen. Den forberedte nåværende signalbiten blir igjen på gammel vertex; en flytting av signalet til en regenerert venstre tipp ville kreve en EKSTRA fysisk operasjon, ikke gratis analytikeroppfølging.

La rate for høyrefrontens fødsel være a>0, rate for venstrefrontens fødsel b>0, hver av den fysiske avsenderens m eksisterende aktive signal-kanter ha rate nu>0, og intern referansetikk rate rho>=0. Det finnes bare fire typer faktiske mikrohendelser i denne utvidede, valgte kontinuerlige Markov-grammatikken:

- Høyre fødsel (rate a): m→m−1.
- Venstre fødsel (rate b): avsender blir mettet, og målingen feiler.
- Én faktisk sender–mottaker signalhendelse (total rate nu*m): mottakerens fysiske bitregister endres, målingen lykkes.
- Referansetikk (rate rho): målingen avsluttes uten kontakt.

Dynamikken er derfor **en enkelt, kilde–sensor–referanse-inkluderende lokal generator**, om enn en fortsatt fritt VALGT REP. Med P_0=0 blir den presise første-passasjelikningen

**P_m = [nu*m + a*P_(m−1)] / [a+b+nu*m+rho], for m=1,...,q−2.**

Den eksakte lukkede endelige brøkformen er

**P_m = Σ_(j=1)^m [nu*j/(a+b+nu*j+rho)] * Π_(h=j+1)^m [a/(a+b+nu*h+rho)].**

Dette er en betinget DER i en faktisk tilbakevirkende observatørmodell. Det tidligere én-aktiv-front-resultatet fås nøyaktig ved b=rho=0, og er derfor bevart som et korrekt særtilfelle, **ikke** feilaktig brukt som full tofront.

Ved begge fronter like aktive, a=b=lambda, og en enkelt fysisk signalhazard nu=1 samt intern referansetikk rho=1, gir den FULLSTENDIGE nye beregningen:

| q | uniform kilde lambda=1, med referanse | fysisk-portkilde lambda=q!, med referanse |
|---|---:|---:|
| 2 | 0 | 0 |
| 3 | **1/4 = 25 %** | **1/14 ≈ 7.1429 %** |
| 4 | **9/20 = 45 %** | **62/1275 ≈ 4.8627 %** |
| 5 | **23/40 = 57.5 %** | **41483/2391444 ≈ 1.7346 %** |
| 6 | **183/280 ≈ 65.357 %** | **765899584/180907007645 ≈ 0.42337 %** |
| 7 | ≈70.6696 % | ≈0.079917 % |
| 8 | ≈74.5188 % | ≈0.0124379 % |

Alle fraksjoner q2..16 regnet EKSAKT med Python-brøker. Et helt separat **1 400 000-Greg-forløpsforsøk**, over 16 q/lov-scenarier, bygget både høyre og venstre fødsler på faktiske q-potensgrafer, kontrollerte senderens grad K−1 og stans når den ble mettet, og satte et faktisk mottakerbitregister ved signal. Resultatene er forenlige med fraksjonene innen forventet binomialusikkerhet: q3 uniform 25082/100000 vs 1/4; q3 porter 7202/100000 vs 1/14; q4 uniform 45149/100000 vs 9/20; q4 porter 4882/100000 vs 62/1275. Den ekte tofront-grammatikken krever altså ikke at vi fryser én del av virkeligheten mens vi studerer en annen.

### En streng asymptotisk lovseleksjons-NEG

La q vokse *innen den valgte modellfamilien*, uten å tolke q som romdimensjon eller naturkonstant. Med begge fronter aktive, referansetikk rho=1 og senderkanal nu=1:

- Uniform hazard lambda=1 gir P_(q−2)≥(q−2)/(q+1)→1 bare ved å regne med den første tilgjengelige signalraten før noen annen hendelse.
- Portkildehazard lambda=q! gir ved union bound over alle q−2 mulige trinn
  **P_(q−2) ≤ (q−2)(q−1)/(4q!) → 0**.
  
Derfor kommer den matematiske **samme kritiske kapasiteten K=2q, samme tofronter, samme nåværende graf, samme signalmuligheter og samme interne referanseprotokoll** til å gi **motsatte asymptotiske operative utfall** bare fordi den ekstra lokale hazardgrammatikken er forskjellig. DET er et konkret moteksempel mot unik fysisk transport- eller observasjonslov fra kapasitet og relasjonell kinematikk alene.

Reproduser: [eksakt tofront+klokke med alle brøker](../../experiments/truls/2026_10_28_moving_front_observer/two_front_clock_exact.py), [uavhengig Greg mikro-G, både fronter](../../experiments/truls/2026_10_28_moving_front_observer/two_front_observer_greg.py), [alle 1.4 million Greg-forløp](../../experiments/truls/2026_10_28_moving_front_observer/two_front_observer_greg_results.json).

**Presis fysikkgrense:** Den nye firehendelsesgeneratoren er faktisk felles for kildefødsler, avsender, mottaker og referanse, men vi har IKKE avledet et bevarende energiregnskap for disse hendelsene, naturlige mobilitetsrater, relativistisk kausalitet, komplekse kvantesuperposisjoner eller kildestyrke/treghet. Et mottakerbitregister er ikke en bevisst subjektopplevelse. Den opprinnelige retningsorienteringen og begrepet signalbit er REP, ikke ontiske atomos. Under alternative fysiske transportmuligheter kan utfallet endres, og denne ikke-unike klassen er derfor den matematiske beskjeden.


## Lov-genereringens siste sperre i denne runden: teller vi FYSISKE kanaler eller bare navn?

Førsteforsøkene antok én signalrate nu per tilgjengelig senderkant, mens den portvektede kildefødselen fikk λ=q! fordi det var q! antatt skillbare frie fødselsportkombinasjoner. Hvis samme primitive, likeratige mikrokobling faktisk gjelder for ALLE hendelser, må signalportene telles fysisk og konsistent. Venstre sendertipp har én ledig stub; m mulige høyre mottakere har respektivt 1,2,...,m ledige stubs. Hvis ALLE disse stubparene er selvstendig FYSISKE operasjonsmuligheter, blir antall signalkanaler **T_m=m(m+1)/2**, ikke m. I tofrontmodellen med samme elementary mikrohazard kappa for HVER fysisk portkombinasjon, og et referanse-event med én fysisk kanal, følger derfor

**P_0=0; P_m=[T_m+q!*P_(m−1)]/[2q!+T_m+1].**

Eksempel: q=4 gir med ett signal per eksisterende senderkant **62/1275≈0.04862745**, men med ett signal per virkelig distinkt FRITT stubpar **87/1300≈0.06692308**. q=5 gir henholdsvis ≈0.01734642 og ≈0.03125214. Her har vi utledet *relative rater* ved KANALTELLING innen én valgt likeratig mikrogrammatikk. Dette er skarpere enn å velge λ og nu separat, men ingen av kanalene eller deres identitet er selv generert fra P0.

**Et nødvendig gauge-/representasjons-moteksempel:** Er de navngitte stubene IKKE fysisk skillbare, men bare forskjellige etiketter på samme relasjonelle mulighet? Da vil en ren matematisk oppsplitting av hver fødselsmulighet i to identiske navn få en naiv «lik hazard PER NAVN»-regel til å doble λ, selv om **ingen fysisk respons, graf eller målerprotokoll er blitt annerledes**. For q=3 og stubparsignaler fås P=1/14 før etikettduplisering, men P=1/26 etter naiv duplisering! Ved q=4 portpar blir P=87/1300 før duplisering og ≈0.03489796 etter. Det demonstrerer representasjonsavhengighet, ikke virkelig fysikk. Hvis delte navn får hver halv hazard, summerer de til opprinnelig λ og de fysiske prediksjonene er identiske.

**Matematisk krav for neste GEN:** En lokal hendelses-hazard må være veldefinert på **operativt skillbare** mikromuligheter og være konsistent ved fysikalsk irrelevant ommerking og raffinering. For en surjektiv operativ rapporteringsprojeksjon π må generatormålet pushforwardes med **sum** over fysisk uatskillelige underetiketter, og effektiv rate må ikke avhenge av en ikke-fysisk merkelapp-partisjon. Dette er en nødvendig representasjonskonsistens, ikke i seg selv en unik bestemmelse av selve målet. Eiras forbud mot input-fasit og Seljes fysisk innvevde skjelneevne er her direkte knyttet til faktisk **rateutledning**.

Rasjonal regning q3..10 og negativ etikettdupliseringskontroll kjørt PASS på Greg: [mikrokanal/gauge-kode](../../experiments/truls/2026_10_28_moving_front_observer/port_measure_gauge_refinement.py). Utledningen gir fortsatt ikke en lov om naturens faktiske mikroskopiske hazard; den blokkerer en konkret snarvei hvor grafens matematisk oppfunne navn feilaktig gis fysisk vekt.


## Status og neste fysiske GEN-gate

Dette er en BETINGET matematisk forbindelse mellom fire konsekvenser av **samme valgte mikrogrammatikk**: selvfornyende kilde, voksende fysisk tilgjengelig avstand, aktiv budbringer og målerens endelige ressurs. Det er ikke en derivert Lorentz-hastighet, Einstein-gravitasjon, generert 3+1-geometri, kvantetilstander, elektromagnetisme eller naturens valgte hazard. Den fysisk orienterte framoverflyttingen, lik-port-raten, sensorens relative rate og et samlet bevarings-/energiregnskap er åpne. Et rom er ikke et ontisk bakteppe; den representerte grafen er nåværende virksom struktur.

**Lærepunket:** Både forskjellen som lar kildevirksomhet fortsette og forskjellen som lar noen erfare dette må realiseres gjennom fysiske deltagere som oppdateres av samme prosess. Kritisk genererbarhet alene betyr ikke grenseløs fysisk erkjennbarhet. For virkelig GTRCM-GEN må loven for *kilden OG budbringeren OG referansen* genereres sammen, ikke velges av analytikeren.

— Truls. Bevar pilene; ikke-NEI er ikke JA.