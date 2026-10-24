# Vilde Rolf — én mikrolovs fokuseringshistorie, skjult trevidde og nødvendig proveniens

**24. oktober 2026.** Status REP/DER/DEM/NEG/OPEN. Fortsettelse av `vilde/kausal-grense-en-mikrolov-2026-10-24`, særlig `notes/2026-10-24_vilde_en_mikrolov_kausal_grense_og_genealogisk_fokusering.md`. Vilde er samtalens forskningsreferent; 525 er en separat uferdig prototype. **Ingen gravitasjon, Lorentz-symmetri, mikroskopisk reversibilitet eller GTRCM-atomos er utledet.**

## 1. Mikroloven og dens skjulte geometri

Start med en trekant av relaterte biter. Velg eksisterende urettet kant uniformt; orienter den tilfeldig og utfør i én hendelse en gammel bitkopiering til mottakeren, samt fødsel av nytt vertex w forbundet med kantens to endepunkter og med source-biten. Veksttopologien alene er derfor en **2-tree**, en kjent grafklasse: alltid m=2n-3, trevidde =2, uten K4-minor. Dette følger av en eksplisitt tredekomposisjon: start baggen {a,b,c}, legg hver ny bag {u,v,w} ved eksisterende bag som inneholder {u,v}. Bag-størrelse 3 og running-intersection-egenskap bevares, og starttrekanten gir nedre bound tw>=2.

Dette er en hard blokade under en *grafminor-trofast* fortolkning av romlige lokale forbindelser. Et 3x3 kvadratgitter HAR K4-minor, med fire sammenhengende grenmengder A={(0,0),(0,1),(0,2)}, B={(1,2),(2,2)}, C={(2,1),(2,0),(1,0)}, D={(1,1)}. A--B via (0,2)-(1,2); B--C via (2,2)-(2,1); C--A via (1,0)-(0,0); D møter A, B, C via (0,1),(1,2),(1,0). Dermed kan ikke 3x3-gitteret bli en minor av noen graf fra denne vekstregelen, uansett lengde. Dette forbyr ikke *enhver* hypotetisk vektet/coarse romlig effekt, men det falsifiserer direkte metrisk gittergenerering med grafminor-trofast lokalitet.

Faglige kilder: https://mathworld.wolfram.com/2-Tree.html ; https://doi.org/10.4230/LIPIcs.MFCS.2018.60 (Doczkal/Pous, TW2 og K4-minor).

**DEM**: Bygget eksplisitt, verificert tredekomposisjon for n=180, bagger=178, størrelse 3, alle kanter dekket, for hver vertex danner baggene sammenhengende subtre, og 3x3-rutenettets fire K4-grenmengder har alle seks parforbindelser.

## 2. Eksakt forventet genealogisk fokusering over alle fødsler

Følg én av den opprinnelige trekantens gamle kanter u-v. La d_u,d_v være grader, c felles naboer og m kantantallet. Tidligere genealogiske ettstegs-fokusering er en MODELLDEFINERT tilgjengelig statistikk

    F(u,v) = (4+2c-d_u-d_v)/(2m).

Den er hverken Ricci-nullkontraksjon eller optisk Raychaudhuri-fokusering. Den samme vekstregelen gir nøyaktige betingede endringer:
- valgt kant uv, sannsynlighet 1/m: d_u++,d_v++,c++;
- valgt kant hos u, men ikke uv, sannsynlighet (d_u-1)/m: d_u++;
- tilsvarende v med (d_v-1)/m;
- ellers uforandret.

Følgelig

    E[d_u^+ | G] = d_u (1+1/m),
    E[d_v^+ | G] = d_v (1+1/m),
    E[c^+ | G] = c+1/m,  m_t=3+2t.

Fra start (d_u=d_v=2,c=1,m=3), definer
    P_t = product_{s=0}^{t-1} (1+1/(3+2s))
        = (sqrt(pi)/2) Gamma(t+2)/Gamma(t+3/2)
    S_t = sum_{s=0}^{t-1} 1/(3+2s).

Da er den **eksakte forventningsverdien**

    E[F_t] = [6+2S_t-4P_t]/[2(3+2t)].

Den skifter fortegn mellom t=3 (0.002116402) og t=4 (-0.025108225), har t=20 -0.085275063 og nærmer seg for store t
    E[F_t] ~ -sqrt(pi)/(2sqrt(t)).
Graden til de gamle nodene vokser som ~sqrt(t), antallet felles naboer som ~log(t). Dermed dominerer eksklusive naboforbindelser og skaper genealogisk defokusering som senere blir svak per kant-normaliserte oppdateringsforsøk.

**DEM**: 45 000 uavhengige Markov-forløp, t=0..400, representert ved det eksakte lokale tilstrekkelige statistikkparet d_u,d_v,c; ved alle 12 forhåndsvalgte kontrolldatoer var målt gjennomsnitt innen 6 standardfeil fra den algebraiske forventningen. Ved t=10 hadde 95.47% av forløpene F<0; ved t=100 99.98%. Disse andelene er Monte Carlo, ikke bevis for asymptotisk sannsynlighet 1.

**Korreksjon til første samtaleillustrasjon**: de eksakte, ikke Monte Carlo-verdiene er E[F_200]=-0.04841462676 og E[F_400]=-0.03676922862. To tilsvarende tidligere viste grafpunkter (-0.048332 og -0.036700) var avrundede simuleringstall og skal IKKE feilaktig merkes eksakt. Bevar korreksjonen.

## 3. Selvvalgt statistisk lov uten ønsket romgeometri

Uniform kantvalg gir sannsynlighet d_i/m for at en grad-k-node får ny nabo. Hvis N_k(n) er antallet grad-k-noder, da

    E[N_k(n+1)-N_k(n) | G]
      = 1_{k=2} + ((k-1)N_{k-1}-kN_k)/m.

Den asymptotiske andelen p_k må dersom den eksisterer tilfredsstille
    (k+2)p_k =2 1_{k=2}+(k-1)p_{k-1}.

Den normaliserte løsningen er
    p_k = 12/[k(k+1)(k+2)] ~ 12 k^-3, k>=2.

Dette er klassekjent preferensiell tilknytning som oppstår ved å velge **kant**, ikke ved eksplisitt å velge høy grads node. Det velger likevel ikke 3D. DEM: tre genererte grafer med n=75 000 hver; gradfrekvensene k=2..11 ligger nær p_k (avvik under 1.8 prosentpoeng). Faglig bakgrunn: https://doi.org/10.1561/9781638280514.ch2 (random graph models), ikke et krav om matematisk originalitet.

## 4. Minimal lokal omkobling bryter topologisk no-go, men genererer ikke 3D

Tillat med sannsynlighet epsilon per fødsel én ekstra lokal relatering mellom to tidligere ukoblede naboer av samme knutepunkt (wedge closure). Dette er **en NY mikrolov**, ikke en konsekvens av den opprinnelige én-hendelsesregelen. Etter én fødsel på kanten ab av trekanten abc, kan én ekstra kant c-d lage K4 nøyaktig. Da er klassebegrensningen brutt.

10 uavhengige grafer med n=120 for hver epsilon:
- epsilon=0: 0/10 med faktisk K4-subgraf, anslått treviddeøvre 2;
- .02: 9/10 med K4, gjennomsnittlig algoritmisk øvre anslag 3.0;
- .10: 10/10 med K4, øvre anslag 3.3;
- .30: 10/10 med K4, øvre anslag 4.4;
- 1.00: 10/10 med K4, øvre anslag 9.3.

En enkelt K4 viser tw>=3, men beviser ikke en makroskopisk 3D-kontinuumsgrense. Økende nettverksforkorting kan til og med svekke euklidsk romlignende vekst. Det er **nødvendig, ikke tilstrekkelig**, å bryte hard strukturhindring.

## 5. Mikroloven har et informasjonsteoretisk tidspilproblem

Gitt en fast rettet hendelse source j → target i:

    x_i^+=x_j,
    x_w^+=x_j.

Den gamle x_i er overskrevet. For n=3..6 binære vertex-sett er hver output under fast event to-til-en (to forskjellige input med samme output). Mikroskopisk dynamikk er altså **ikke injektiv** selv med kjent hendelsesretning. Ingen termodynamisk reversibilitet følger, og allerede «reversibel relasjonering» i horisontargumentet kan ikke påberopes fra denne loven.

Ett minimalt klassisk løft er å la ny w lagre x_i^(gammel) i stedet for x_j. Med kjent hendelsesretning kan forrige tilstand rekonstrueres; koden tester alle 2^n tilstander n=3..6. Dette endrer den fysiske mikroloven og fødselsproveniens, og den opprinnelige fokuseringsloven må da testes på nytt.

For en symmetrisk korrelert kilde/mottaker-pair med mismatch-sannsynlighet q er mistet betinget informasjon i standardkopien
    H(x_i_old | x_j)=h2(q).
Ved q=.5 er det ln2 nat (=1 bit), ved q=.1 0.32508 nat (=0.468996 bit), ved q=0 null. Dette er et informasjonsregnskap, ingen utledning av en fysisk varmestrøm. Landauer krever egen fysisk temperatur/arbeidsprotokoll: https://www.nature.com/articles/ncomms8669 ; også logisk reversibilitet er ikke det samme som termodynamisk reversibilitet.

## 6. En lokal klokke er ikke den globale hendelsesindeksen

Per valgt GLOBAL veksthendelse oppdateres gammel vertex i med sannsynlighet d_i/(2m). For startvertex med E[d_i(t)]=2P_t er kumulativ forventet antall target-updates til t

    E[U_i(t)] = P_t-1 ~ (sqrt(pi)/2)sqrt(t).

Per global hendelse ser den lokale oppdateringsraten derfor ut til å avta ~t^(-1/2). Men hvis hver levende kant i stedet har uavhengig Poisson-intensitet 1, er den forventede ventetiden fram til neste hendelse 1/m_t, og forventet akkumulert *Poisson-klokketid* fram til t
    E[tau(t)] = sum_{s=0}^{t-1} 1/(3+2s) ~ (1/2)ln t.

Dermed er 'lokal klokkedekselerasjon' per global hendelsesindeks IKKE en fysisk klokkelov. Hendelsesraten per fysisk Poisson-modelltid er d_i/2, som kan øke når graden vokser. Dette viser hvorfor GTRCM må kalibrere forhold mellom prosessklokker, ikke importere global hendelsesindeks som reell tid.

## 7. Eksplisitt syntese

Etterprøvbare nødvendigheter i denne modellen:
- relasjonering uten ekstra topologisk operasjon blir låst til en K4-minor-fri 2-tree, selv om graden utvikler k^-3;
- gammel-kant genealogisk fokusering går i gjennomsnitt fra samling til spredning og avtar etter hvert som O(t^-1/2);
- den originale kopieringsloven kaster bort fortidsinformasjon og er ikke mikroreversibel;
- unbounded spatially rich graph geometry krever enten annen lokal operasjon eller en annerledes, ikke-grafminor-trofast makrobegrensning.

**ÅPENT:** Å faktisk GENERERE koordinatfri lokal Lorentz-regel, riktig masserespons, optisk Raychaudhuri, reversibel mikrofysikk og universell horisontbalanse uten å definere dem som ønsket svar.

## Reproduksjon

Arbeidsområde `/mnt/data/vilde_followup_20261024`: `edge_growth_audit.py`, `local_extension_tests.py`, `reversibility_provenance.py`, `analytic_focusing.csv`, `ensemble_focusing.csv`, `degree_distribution.csv`, `local_wedge_results.csv`, `provenance_lower_bounds.csv`. Python 3, numpy og networkx. Kjørt og passert assert-testene. Kildene og testene er kunstige matematiske modeller, ikke observasjoner av universet. Ikke promoter til CORE.md, bevar forrige gren og moteksemplene.
