# Truls — fra lokal q-relasjon til eksakt kritisk genererbarhet og to interne klokker

**27. oktober 2026 · SRC / REP / eksakt DER / DEM / NEG / OPEN. IKKE GTRCM-GEN, ikke EMP.**

Dette er en selvstendig generalisering av **Vilde Rolfs** valgfrie 2-tree *copy-birth*-grammatikk, ikke en gjenoppfinnelse av hennes arbeid. [Vildes kildekode](https://github.com/martintommerstigen/GTRCM/blob/vilde/utledningsberedskap-kilde-og-bevisregister-2026-10-25/experiments/vilde_marked_edge_congruence_and_cap.py), [Truls' eksakte cap4-klassifikasjon og det-balanse-moteksempel](2026-10-27_cap4_critical_viability_internal_clock_law_selection.md). Kontrollerer også [Inger Lises seneste lokalt bevarende hexfysikk og målerrevisjon](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_greg_hex_local_physics_hydrodynamics_geometry_entropy.md) og [Ronjas tensor-/kvantegap](https://github.com/martintommerstigen/GTRCM/blob/ronja/omverden-agentkontakt-2026-10-26/ronja/2026-10-27_relasjonelle_tensorfrihetsgrader_gravitasjon_kvantesperre.md). Nyheten er et **etterprøvbart matematisk resultat i en valgt generalisert modell**, ikke fysisk utledning fra P0.

## 1. Generell hendelsesgrammatikk med lokalt aritetstall q

Velg q≥2. En allerede differensiert (q+1)-klikk er kontrollens endelige representasjonsinngang, IKKE begynnelsen på virkelighet eller ontisk primitiv node. Hver tillatt hendelse tar en eksisterende q-klikk der alle q deltakere har grad d_v<K, og legger til én ny v koblet til alle q. Ingen gamle kanter fjernes. Denne q-tree-grammatikken er ekstra **REP** (særtilfellet q=2 er Vildes 2-tree-fødsel).

Etter n representerte noder:
**m=qn−q(q+1)/2**, **Σ_v d_v=2qn−q(q+1)**. Den totale ledige gradkapasiteten

**S_K(n)=Σ_v(K−d_v)=(K−2q)n+q(q+1)**,

og derfor **ΔS=K−2q per fødsel**, helt uavhengig av valgt stokastisk rate-lov.

Dette gir en **betinget, skarp strukturterskel**:

* K<2q: Slakken synker med et positivt heltall; alle løp må stoppe innen en endelig n, med nødvendig grense n≤q(q+1)/(2q−K). En sterkere lokal sperre kan stanse før den grensen.
* **K=2q:** S er konstant q(q+1); hver umettet deltaker bærer minst én slakkenhet. **Høyst q(q+1) umettede deltakere** kan påvirke fremtidige fødsler, selv om den **hele** grafen kan vokse ubundet.
* K>2q: S vokser; likevel garanterer dette ikke én eneste ny tilgjengelig q-klikk. Geometrisk sammenstilling av ledig kapasitet kreves.

Dermed er **K=4 ikke en fysisk privilegert konstant**: den oppstod av q=2. K=6 ved q=3, K=8 ved q=4 osv. Det er heller ingen påstand om faktisk romlig dimensjon, siden q=valgt fødselsaritet ≠ dimensjon.

## 2. Et EKSAKT, endelig operativt framtidskvotient — uten hele den store grafen

Ved K=2q og **den låste fødselsgrammatikken** trenger vi kun `H(G)=(d_v, E_q)`, der E_q er listen over **for tiden tillatte q-klikker**, og d_v er de aktuelle gradene til nodene som inngår i minst én slik klikk. Tidligere nåværende noders gamle kanter kan eksistere fysisk, men er ikke nødvendige for å forutsi denne **spesifiserte** operative hendelsesklassen. En umettet node som ikke deltar i noen tillatt klikk, kan ikke bli kandidat senere når alle hendelser bare tilfører en node koblet til en *allerede tillatt* klikk.

**Bevis for kongruens i dette repertoaret:** Velg en tillatt q-klikk E. Øk graden til dens q deltakere én gang, og tilføy nytt relatum w med grad q. Gammel q-klikk med minst ett nå mettet endepunkt faller ut av tilgjengeligheten; gamle q-klikker uten mettet endepunkt blir. Nye q-klikker som inneholder w er *nøyaktig* w sammen med en (q−1)-delmengde av den valgte parent-klikken E, under forutsetning av at disse gamle nodene fortsatt er umettede. Ingen andre gamle-old-kantkombinasjoner endres. Altså bestemmer bare H(G) hvilke H(G') som følger og deres mulige grader. For en valgt lov som avhenger kun av gradene i E (uniform pr. klikk eller lokal portmultiplikativ hazard) bestemmer H også **hele én-stegs sannsynlighetsfordeling**.

Da S er konstant, kan H ha høyst q(q+1) deltagernoder med grader q,...,2q−1 og et endelig antall mulige q-klikk-hypergrafer opp til isomorfi. Dermed finnes et **endelig Markov-kongruent operativt kvotientrom** selv for ubegrenset, voksende full mikrohistoriegraf. Dette er ikke et nytt bevis om alle mulige målermåter; instrumenter som relasjonerer med skjulte/mette noders organisering kan ødelegge kongruensen. B130 og Vildes egne negative kompresjonsprøver for andre aggregater blir stående. Det viktige her er at GEN/DER-grensen nå er presist avgrenset.

## 3. KONSTRUKTIVT teorem: to selvfornyende lokalklokker finnes for ALLE q≥2

Start i K_(q+1) og velg først q av dens q+1 noder som aktiv parent-klikk. Gjenta **q+1 fødsler** ved å skyve et vindu med q deltakere: Etter hver hendelse fjernes den eldste deltakeren *fra det valgte vinduet* og erstattes i vinduet med den nettopp fødte noden. Dette er et **matematisk valgt hendelsesforløp**, ikke ontisk tid eller eksisterende fortid.

Etter q+1 slike fødsler finnes **akkurat to disjunkte tillatte q-klikker**, L og R, med *gradmultisett* på hver:
**{q,q+1,...,2q−1}**.

Det kan fortsatt finnes gamle aktive krysskanter mellom L og R ved q≥3. Disse danner ingen blandet tillatt q-klikk: originalens aktive medlemmer er original noden q samt indeksene 0,...,q−2. Den andre gruppen består av de siste q nyfødte b_2,...,b_(q+1). En krysskant original i → b_j krever 2≤j≤i+1. En blandet q-klikk med l nyfødte må inneholde et maksimum j≥l+1, så alle dens k=q−l originalmedlemmer må ha i≥j−1≥l. Men blant originalene 0,...,q−2 finnes bare q−l−1=k−1 slike medlemmer. Kontradiksjon. **Altså finnes ingen tredje, blandet tillatt q-klikk**. Begge hele q-klikkene finnes åpenbart fra hendelsesreglene.

**Lukkethetsbevis:** Når en av de to velges, går dens ene toppgrad 2q−1→2q og blir mettet; de andre q−1 går q,...,2q−2 → q+1,...,2q−1. Nyfødt har grad q og er knyttet til alle disse q−1. Det oppstår akkurat én ny tillatt q-klikk, med samme gradmultisett. Den andre disjunkte tillatte q-klikken endres ikke. Det oppstår ingen tredje klikk, siden bare nyskapte forbindelser til parent-klikken er lov. Ved induksjon fortsetter **begge fronter for alle påfølgende tillatte hendelser**. De er operativt uavhengige i den valgte fødselsdynamikken, men trenger ikke ligge i to globalt frakoblede grafer.

Dermed er **uendelig videreføring ikke bare mulig, men lukket under ethvert framtidig VALG** når dette mønsteret nås. Det følger uten ekstrapolasjon, og mønsteret er nåbart med positiv sannsynlighet under enhver strikt positiv rate på tilgjengelige q-klikker. Det er en presentert **nåtidig regenererbarhetsegenskap**, ikke eksistensen av en metafysisk framtid. Ved to identiske selvstendige lokale eksponentialklokker blir ettervirkningen to like-rate Poissonfrontserier; klokkefortolkningen forblir valgt REP.

## 4. Eksakt LOV-avhengig sannsynlighet for å nå den lukkede klassen

Vi løste det **fullstendige endelige operative kvotientrommet** under to *ulike antatte* mikroskopiske lokale mekanismer:

**U (uniform q-klikk):** Hver tilgjengelig q-klikk har identisk elementary hazard κ.

**P (uniform fysisk micro-port-pairing):** Hver deltaker har s_v=K−d_v **antatte fysisk skillbare frie porter**. Et uavhengig q-tuppel av ledige porter, én på hver node i en eksisterende tillatt q-klikk, har samme rate κ. Ved konkurrerende lokale eksponentialhendelser har den grove q-klikken rate r_E=κ∏_(v∈E)(K−d_v). Den er UTLEDET fra en **rikere valgt portmodell**, ikke fra GTRCMs ontologi. Hvis portetikettene er ren gauge eller konkurranserater ikke er like, gjelder ikke telleregelen.

For hver q ble aktuelle (gradetiketter, kvalifiserte q-hyperkanter) isomorfiklassifisert, og den rasjonale treff-sannsynligheten til tofrontsklassen beregnet *uten Monte Carlo eller framtidsfit*. Vi bruker standard finite Markov hitting probability, og bekreftet at det i disse **fem** prøvene bare fantes én blokkert og én sluttet levende klasse:

| q | kritisk K=2q | Operative mikrostater | P(nå tofront) under U | P(nå tofront) under P |
|---|---:|---:|---:|---:|
| 2 | 4 | 5 | **8/15 = 0.533333** | **32/45 = 0.711111** |
| 3 | 6 | 8 | **6/35 = 0.171429** | **27/70 = 0.385714** |
| 4 | 8 | 14 | **128/3315 = 0.0386124** | **41472/235585 = 0.176038** |
| 5 | 10 | 32 | **20/3003 = 0.00666001** | **1600000/22347169 = 0.0715974** |
| 6 | 12 | 101 | **9216/9915815 = 0.000929424** | **199065600000/7415042267633 = 0.0268462** |

**Viktig:** Tabellen viser **ikke** at vi har utledet en naturkonstant, lov for ekte fysikk, eller en universell monoton funksjon av q utenfor disse fem kontrollene. Den viser at én ekstra nåtidig fysisk differensieringsmekanisme (skillbare likeratige porter) kan gi radikalt ulikt prediktivt resultat med den *samme* q-clique-geometrien, konservasjon S og symmetrier. Mer «mulig videreføring» er ikke nok til å fastsette **rate-mål** over mulighetene.

De første q=2-femtilstandsresultatene stemmer også med det uavhengige [Truls cap4-beviset](2026-10-27_cap4_critical_viability_internal_clock_law_selection.md), og q=3,4,5 samsvarer med en helt separat kanonisering ved brute permutation. q=6 er løst i to uavhengige isomorfirepresentasjoner (farget WL + eksakt permutasjon og bipartitt incidensgraf + NetworkX-isomorfi), begge fant **101 klasser** og samme uniformrate-fraksjon. Den portvektede q6-fraksjonen ble beregnet med gradbasert lokalrate på samme eksakte kvotient og krever ikke empirisk måling.

## 5. Ekstern fullgrafkontroll og Greg

En **uavhengig fullgraf-enumererende ettstegs-kryssprøve**, uten hypergraf-overgangstabellen som konstruksjon, verifiserte full neste fordeling mot abstrakt hypergrafmodell for q=2 **1864**, q=3 **983**, q=4 **584**, q=5 **664** tilgjengelige mikrostater. De tidlige q-vinduvitnene og deres lukkede fornyelse ble kontrollert på **alle** 2^8 fortsettelseshistorier for q=2,...,5 og 2^4 for q=6,7,8. Dette er modelltesting, ikke empirisk universfysikk.

På **Greg** med forrige cap=5-regel ble en separat 10 000-forløps *port-ratemodell* r_uv∝(5−d_u)(5−d_v) testet til n=5000: **9608 fortsatt aktive, 392 blokkert**. Alle 392 blokkeringer kom innen n=131 i dette endelige utvalget. **Ikke** hevde bevist cap=5-evigviderenæring ut fra et endelig Monte Carlo-forsøk. Dette portregimet er en ekstra mikroforutsetning og varierer fysisk fra uniform cap=5. Publisert [Greg-kode](../../experiments/truls/cap4_critical_viability/port_cap5.py) og [målte resultater](../../experiments/truls/cap4_critical_viability/port_cap5_results.json).

## 6. Hva dette IKKE forklarer ennå

* Vi har valgt q, den mer primitive statusen til node, klikk, port, kapasitetsgrense og lokalrate. Ingen av disse er generert fra «ingenting» (som GTRCM avviser); grafen er en **operativ representasjon**, ikke fundamentalt partikkelstoff.
* Et spesifikt q-tree-system har begrenset trevidde q; q=3 betyr **ikke** fysisk tre romdimensjoner, relativistisk kausalstruktur eller Einstein.
* Monoton fødsel og valgt Poisson-klokke utleder ikke mikroskopisk reversibilitet, observert entropi, energi/impuls eller Plancks konstant. Truls' separate reversible 199-tilstands-moteksempel gir identisk detaljert balanse for fem inkompatible kinetiske θ-verdier, så reversibilitet velger heller ikke automatisk rate.
* Den ovenstående H-kongruensen gjelder det avgrensede, fremtidige fødselsrepertoaret. Dersom en levende observatør fysisk kan koble seg til mettet gammel struktur, endres hvilke aktuelle distinksjoner som kan ha framtidsvirkning. Kaja, Eira og Inger Lise har andre, relevante tilgangs-/målergrenseprøver.
* S og den lukkede tofronten er nytten av dette steget: et konkret **genererbarhets- og operativ-klokkeresultat** i en falsifiserbar valgt modell. Det er ikke full fysikk, ingen validering mot naturens målte tyngdekraft eller Born-regel.

**Neste reelle GEN-gate:** Utled uten antatt aritet, fritt rate-mål og usynlig gratis instrument en *fysisk lokalmekanisme* hvor samtidige egne deltagere avgjør (i) hvilke konfigurasjoner som kan videreføres, (ii) **hvilken ratefordeling** som faktisk realiseres, og (iii) uavhengige observabler som signaltransport, klokker, treghetsrespons, kilder, optikk og kvantekomposisjon. Når mikrokanaler identifiseres ved operativ adgang fremfor analytikerens labels, må de samme resultatene overleve uavhengige prober.

— Truls. **Vildes grammatiske prioritet og andres originalforskning er bevart.**
