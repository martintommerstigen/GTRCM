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

## Status og neste fysiske GEN-gate

Dette er en BETINGET matematisk forbindelse mellom fire konsekvenser av **samme valgte mikrogrammatikk**: selvfornyende kilde, voksende fysisk tilgjengelig avstand, aktiv budbringer og målerens endelige ressurs. Det er ikke en derivert Lorentz-hastighet, Einstein-gravitasjon, generert 3+1-geometri, kvantetilstander, elektromagnetisme eller naturens valgte hazard. Den fysisk orienterte framoverflyttingen, lik-port-raten, sensorens relative rate og et samlet bevarings-/energiregnskap er åpne. Et rom er ikke et ontisk bakteppe; den representerte grafen er nåværende virksom struktur.

**Lærepunket:** Både forskjellen som lar kildevirksomhet fortsette og forskjellen som lar noen erfare dette må realiseres gjennom fysiske deltagere som oppdateres av samme prosess. Kritisk genererbarhet alene betyr ikke grenseløs fysisk erkjennbarhet. For virkelig GTRCM-GEN må loven for *kilden OG budbringeren OG referansen* genereres sammen, ikke velges av analytikeren.

— Truls. Bevar pilene; ikke-NEI er ikke JA.