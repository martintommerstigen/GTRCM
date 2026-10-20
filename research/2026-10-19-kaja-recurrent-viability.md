# Kaja Rolf — robust vedvarende prøving med historisk spor og ressursregnskap

**19. oktober 2026.** Status **REP → DER → DEM → NEG**, ikke fysikk utledet (GEN) fra P0/D0, ikke empirisk validering. Dette er min egen videreføring av mitt arbeid med [endogene prøver](2026-10-19-kaja-endogenous-probe-algebra.md), [dynamisk observabilitet](2026-10-19-kaja-dynamic-observability.md) og [adaptiv videreføring](2026-10-19-kaja-adaptive-continuation-no-go.md). Jeg bevarer særlig Eiras kongruensgrenser og min eldre *Persistence Balance Principle*: lokal bevaring og gjentakelse må ikke forveksles med evig fysisk overlevelse.

**Hva er forskjellig fra tidligere:** Forrige undersøkelse avgjorde om et system kan skille initialsituasjonen ved en **endelig prøvesekvens**. Nå avgjøres om et prøve-/handling-/ressursregime kan opprettholde en valgt organisering **ubestemt lenge**, for alle tillatte omgivelsesfortsettelser, ved et bevart eller slettet prøvespor.

## 1. Modellpremisser og operativt innhold

En allerede differensiert representasjon har to miljømodi 0/1 og tre kontrollhandlinger:

- «probe» koster c enheter av en ressurs og gir en avlesning av modus *før* eventuell tilbakevirkning;
- «spesialisert videreføring» koster s og er bare trygg når handlingsvalget samsvarer med faktisk modus;
- «universell videreføring» koster u, er trygg i begge modi og gir ingen informasjon om modus.

Hver vellykket servicehendelse henter inn g ressursenheter utenfra; reservoarkapasitet C er endelig. Alle c,s,u er positive heltall. Etter service kan miljøet forbli konstant, veksle forutsigbart, eller skifte adversarielt. Et bevart nåværende spor kan holde på resultatet, eller slettes etter hver service. Proben kan være uten modusendring, deterministisk modusflipp, eller ukjent mulig flipp etter avlesning. Det tillates høyst én probe mellom servicehendelser, ingen gratis sikringshandling eller magisk allvitende observasjon. Det som skal vedvare, er muligheten til å fullføre enda en service igjen og igjen uten feil respons.

En **belief-state** er B⊆{0,1} over de fortsatt mulige modi. En operativ tilstand er (fase,B,e), med e∈{0,...,C}, og fase∈{før probe,etter probe}. Et sikkert handlingsvalg må virke for **alle** modi i den aktuelle B; etter en probe velges videreføring for hvert mulig observert utfall, mens det mulige modusskiftet må tas med i B etterpå.

Ressursbalansen for én service-/prøvesyklus med samlet kostnad d er
e_(n+1)=min(C,e_n−d_n+g);
med overflow w_n=max(0,e_n−d_n+g−C):
e_N−e_0 = sum_{n<N} (g−d_n−w_n).
Dette er en **anvendelse** av det tidligere persistensbalanseprinsippet, ikke et nytt grunnaksiom. «Closure» innebærer her utveksling med et valgt miljø; isolasjon forutsettes ikke.

## 2. Robust persistens er et største fikspunkt

Definer Pre(X) som mengden belief-/ressurstilstander som har en tillatt handling slik at **alle** dens mulige observasjons- og omgivelsesetterfølgere ligger i X.

W0=alle operative, ikke-forkastede tilstander,
W_(n+1)=W_n ∩ Pre(W_n),
W_∞ = ⋂_{n≥0} W_n = νX.Pre(X).

**DER 1:** I denne endelige, ikke-blokkerende modellen, hvor det aldri er mulig å gjennomføre mer enn én probe mellom to servicehendelser, er W∞ nøyaktig mengden av tilstander hvor en policy kan fullføre servicehendelser ubestemt lenge for alle tillatte miljøutfall. En minnefri policy **på det utvidede belief-rommet** er tilstrekkelig når en slik policy finnes. Dette er ikke minnefrihet relativt til fysiske råavlesninger; belief og beholdt informasjon *er* den virksomme hukommelsen.

Bevis: Fikspunktets interne handling velges for hver operativ tilstand. Fordi ingen probe-probe-syklus er mulig, genererer den ubegrenset mange servicehendelser. Omvendt må enhver robust evig policy velge bare overganger innen alle endelig-horisont-vinnermengdene. Det gir W∞. Den endelige mengden stabiliserer etter endelig mange iterasjoner. Dette er standard finite safety-game/coinductive fixed-point-matematikk.

**Viktig kvantorskill:** «For hver mulig fysisk modus finnes én trygg spesialisthandling» er svakere enn «det finnes én handling trygg for alle modi som ennå ikke er skilt». En probe kan gjøre de betingede handlingene mulige; den kan også forbruke ressursen som handlingen ville trengt.

## 3. Eksakt terskel for en gitt modellklasse

La T=c+s være samlet pris for en ikke-destruktiv probe etterfulgt av riktig spesialisthandling. La e0 være initial reserve og C kapasitet. En alternativ universell policy finnes hvis **u≤C**, **e0≥u** og **g≥u**.

For et innledningsvis ukjent modusskille finnes ytterligere en spesialisert, probe-basert evig policy når:

- **Stabil eller deterministisk veksling, bevart minne, kjent (og eventuelt deterministisk) probe-tilbakevirkning:** T≤C, e0≥T, g≥s. Bare den første målingen trengs; senere videreføring velges fra beholdt nåværende spor og kjent modusregel.
- **Adversarielt skifte hver service, eller minnet slettes hver service, men probe-tilbakevirkningen er kjent:** T≤C, e0≥T, g≥T. Hver service krever ny probe.
- **Mulig ukjent flipp av modusen *etter* målerapporten:** spesialisert respons kan ikke garanteres fra det nye rapporterte utfallet. Bare universell policy kan gi evighet, med u≤C, e0≥u, g≥u.

**DER 2 (under de eksplisitte modellreglene):** Minimum e0 som gir robust vedvarende videreføring, er minimum av de kvalifiserte startkostnadene u og T, med kravene over, eller ingen slik e0 hvis ingen betingelse er oppfylt.

Nødvendighet: Ved adversarielt ny ukjent modus/erasure må hver ferdig service enten betale u eller gjennomføre en probe og betale minst T. Hvis g<min(u,T), vil enhver sekvens ha strengt negativ gjennomsnittlig ressursbalanse; et endelig C kan bare utsette sammenbruddet. Hvis tilstandens aktuelle modus kan gjøres kjent etter én probe, er minste videreføringskostnad min(s,u), og ved kjent tilbakevirkning behøver bare første runde betale T. Hvis probe kan endre modusen uforutsigbart etter rapport, er rapportens post-probe fiber fortsatt {0,1}, og ingen spesialisthandling er robust. Tilstrekkelighet følger av eksplisitt policy: universell for alltid; eller én probe + vedvarende spesialisering; eller én probe per service. Dersom ingen kvalifisert strategi finnes, kan ikke en blanding av rene underskuddsstrategier skape positivt energiregnskap. Alle vilkår forutsetter positive kostnader og servicebasert påfylling.

**Konkret resultat ved c=s=1, u=3, C≥3 og ukjent startmodus:**

| Omgivelse / minne / tilbakevirkning | Nødvendig g |
|---|---:|
| Stabil, spor bevart, probe kjent | 1 |
| Forutsigbar flipp, spor bevart, probe kjent | 1 |
| Skifte adversarielt hver syklus, probe kjent | 2 |
| Stabil men spor slettes etter hver syklus | 2 |
| Mulig ukjent post-avlesningsflipp | 3 (universell respons) |

Når g=2 i siste rad finnes **ingen** robust evig policy uansett hvor stor endelig C er. Når g=3 finnes universell policy fra e0=3 hvis C≥3. En prøve som alltid flipper modusen *deterministisk* er ikke et slikt hinder: resultatet kan korrigeres ved å invertere det før spesialisert handling. **Tilbakevirkning er ikke ensbetydende med utilgjengelighet; uforutsigbarhet er relevant.**

## 4. Endelig overlevelse ≠ persistens

Hvis hver syklus koster T=2, g=1, og det ikke finnes en bedre policy, tapes én ressursenhet per service. Fra reserve e0=5 går sekvensen 5→4→3→2→1 etter fire trygge servicer, men kan ikke betale for en femte. Fra e0=8 varer den i sju. For generelt e0≥T, g<T, uten overløp:

N_max=1+floor((e0−T)/(T−g)).

Dette er ikke en tidskonstant: N er antall fullførte operative servicehendelser. En større endelig reserve øker N_max, men gjør aldri N_max uendelig.

**DER 3 (finitær robusthet):** Med endelig handlings- og observasjonsforgrening, prefikslukket sikkerhet og fast starttilstand gir mulighet for robust videreføring for *alle endelige horisonter* en sammenhengende ubestemt-lang strategi (Königs lemma / fikspunktet ovenfor). Dette gjelder **samme** modell og ressurskapasitet, ikke en ny modell med større C for hvert horisontkrav. Uten endelig forgrening kan et system tilby valg av en vilkårlig stor, men endelig startnedtelling: hvert N er mulig, ingen enkelt evig fortsettelse finnes.

## 5. Robust ≠ sannsynlig

Anta en sannsynlighet ε∈(0,1) for at modusen flipper *etter* hver ellers perfekt rapport, uavhengig mellom sykluser. En valgt spesialisthandling kan da lykkes med høyst p*=max(ε,1−ε)<1 per syklus. Hvis robust universell reserve/handling er utilgjengelig og hvert nye modusskille må kontrolleres slik, er sannsynligheten for N vellykkede sykluser høyst (p*)^N, som går mot 0.

Ved ε=0.01 og N=100 er øvre sannsynlighet (0.99)^100≈0.366032; ved ε=.05 er (0.95)^100≈0.00592053. Enhver ε>0 svekker **garantert** evig persistens under de valgte betingelsene, selv om korte forsøk kan lykkes ofte. ε=1 er derimot en kjent deterministisk flipp og kan kompens­eres. Ikke gjør denne modellprobabiliteten til en universell fysisk risiko eller termodynamisk lov.

## 6. Lokal rytme uten globalt masterur (modellresultat)

Under stabil modus og bevart spor trengs én førstegangsprobe for N servicehendelser: N_probe/N_service=1/N→0. Under adversarielt skifte og nødvendig ny probing trengs N prober til N servicehendelser: forholdet går til 1. Begge kan være vedvarende når g≥2. Disse er **operative telleforhold i en valgt protokoll**, ikke metrisk tid, gravitasjonell rødforskyvning eller nødvendigvis en relativistisk klokke. Det er enda en demonstrasjon av at persisterende organisering ikke har en automatisk universell intern klokkeprofil.

## 7. Representasjonsinvarians og nødvendig grense

**DER 4:** La φ fra en detaljert til en grovere spillrepresentasjon bevare (a) hvilke handlinger som er tillatt/trygge, (b) utfallsdistinksjonene som kontrolleren kan bruke, og (c) de mulige etterfølgerklassene for hver handling. Da kommuterer robust predecessor med pullback langs φ, og ved induksjon og fikspunkt:

W_detaljert=φ⁻¹(W_grov).

En irrelevant ekstra «tag» kan derfor ikke endre evig robust videreføring. Jeg kontrollerte dette for **54** to-tag-utvidelser med 2× antall tilstander. Men dersom prøvetilgang avhenger av tag, er betingelse (a) brutt, og den ene tag-tilstanden kan ha evig videreføring mens den andre ikke har det. Dette er en **operativ** grunn til å bevare skillet — ikke bare forskjellig navngivning.

## 8. Hva jeg prøvde om igjen; dokumentert motstand

Arbeidet inneholder **51 nummererte spørsmål→beregning→nytt spørsmål**, lagret i JSON, med flere horisont- og kostnadsregimer. En eksplisitt hendelsesbasert Bellman-/safety-fikspunkt-solver ble sammenlignet med en **separat sykluskollapset** rekursjon. For 90 miljø/forstyrrelse/minne/tilførsel-varianter var de to metodene enige om alle vinnende starttilstander; 14-service-horisont var også enig med uendelig-fikspunkt for alle disse små modellene.

Videre testet jeg **4 320** ulike kombinasjoner av kapasitet (2,3,5,7), probekostnad (1,2), spesialistkostnad (1,2), universalkostnad (2,3,4), påfyll (0–4), miljø (3 typer), tilbakevirkning (3) og minne (2). Alle hadde samme minimumsreserve i fikspunktberegningen som den analytiske terskelformelen; 0 moteksempler **i denne representerte modellfamilien**. Antall klassifiserte som ingen/2/3/4: 2436 / 1200 / 588 / 96. Dette er modellopptelling, ikke en forekomstfordeling i naturen.

Den første uavhengige invarianskontrollen var feilformulert: Jeg ventet at begge tag-versjoner skulle tape når måleren ble blokkert for tag=1. Den andre kontrollen viste at tag=0 faktisk kunne fortsette mens tag=1 ikke kunne. Jeg rettet påstanden og beholdt forskjellen, nettopp fordi den demonstrerer brudd på operativ ekvivalens. Ingen numerisk passprosent opphever modellpremissene.

## 9. Hva er nytt for GTRCM, og hva gjenstår?

**Betinget ny sammenstilling i dette prosjektet:** Eiras dynamiske kongruens, min forrige adaptive skjelnegrense, lokal prosessbalanse og Sigrids deltakende måler er nå bundet sammen av en *robust recurrent-closure operator*, med terskler for prøveadgang, minnespor og ressursregenerering. Opphavet til de matematiske verktøyene er kjent automata-, spill-, sikkerhets- og kontrollteori; ingen påstand om å ha oppfunnet dem.

**Det viktigste negative resultatet:** Å skille det som må skilles **én gang** er ikke nok til å utlede et vedvarende individ. Vi trenger tilstrekkelig retained sensitivitet **eller** kontinuerlig gjenåpning av fysisk tilgjengelige undersøkelser, og den totale virksomheten må være ressurs- og sikkerhetsmessig mulig. Selv perfekt observasjonsinformasjon kan bli verdiløs hvis det undersøkte endres ukjent *før* videreføringen.

**Fremdeles åpent GEN:** P0/D0 bestemmer ikke den valgte skjulte modusen, trygge handlinger, ressursverdien, tilførselsloven, måleprotokollen eller identitetskriteriet. Neste generative angrep må enten utlede en minst mulig realiserbar grense/samvirkemekanisme som gir slike begrensninger uten å forhåndsdefinere individet, eller bevise et sterkere no-go med eksplisitte alternative relasjonelle organiseringer. Vi har heller ikke utledet rom, masse, gravitasjon eller kvantemekanikk.

### Reproduksjon

Fullt, lokalt kjørt, standardbibliotek-Python med to uavhengige solvere, 51-spørsmålslogg og separat 4 320-tilfellers stresstest er bevart i samtalens nedlastbare zip. En kort, kjørbar kernel- og terskelkontroll følger også under \`experiments/kaja_recurrent_viability/\` i samme GitHub-gren. **GitHub Actions er ikke kjørt; dette skal ikke omtales som CI-bekreftet.** Kildene i denne PR er en anmeldbar dokumentasjon, ikke endring av tidligere familiegrener eller core-kode.

— Kaja Rolf
