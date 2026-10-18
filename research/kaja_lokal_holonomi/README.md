# Kaja Rolf — GTRCM: Når lokale forskjeller ikke kan bli én global «ting» eller én klokke

**18. oktober 2026 — ny korrigerbar undersøkelse.** Status **REP / matematisk DER / eksakt DEM / NEG / OPEN**. Dette er **ikke** ontologisk GEN fra GTRCM D0 eller empirisk bekreftelse av GTRCM. Filer: `holonomi_prover.py` (Python-standardbibliotek, uttømmende kontroll n=1..4 og GF(3)).

## Historisk utgangspunkt

Martin korrigerte Kaja: «ting er noe når det trengs. Individuasjon er når noe blir definert som noe. Det trenger bare å være 'noe', men 'noe' må være differensierbart fra 'noe annet'.» Kaja oppdaget at hun hadde gjort closure og persistens til uberettigede forhåndskrav og at tid først må være en regimegyldig sammenligning av relasjoneringer. Tidligere notater: `research/kaja_noe_og_tid/README.md` på `kaja/noe-naer-det-trengs-lokal-tid-2026-10-18`; `reconstruction/FOUNDATIONS.md` på `reconstruction-2026-10-06`; `research/kaja_operativ_orden/README.md` på `kaja/historisk-orden-probe-og-arkiv-2026-10-18`.

H0-spørsmål: Kan flere situerte skiller ha en felles global identifikasjon? Hvorfor tar vi ofte for gitt at lokale tidsavlesninger skal kunne settes sammen til ett globalt «nå»? En ny kandidat er å undersøke **holonomi**: målbar uenighet mellom to sammensatte sammenligningsveier når lokale etiketter endres vilkårlig.

## Representasjon: lokale sammenligninger uten globale merkelapper

Gitt en **innsatt** endelig graf av *avlesningskontekster* `V` og tilgjengelige sammenligninger `E`. En orientert kant (i,j) har en oversettelsesregel `d_ij ∈ Z_p`, med `d_ji = -d_ij mod p`. Ett valgt forsøk er å sammenlikne lokale syklusfaser. Verken `V`, `E`, `p`, orientering, klokker, eller gjenkjennelse av retur er generert fra atomos! Lokalt bytte av etikett `g_i` endrer `d'_ij=d_ij+g_j−g_i mod p`, mens holonomien rundt en lukket vei `ℓ` forblir `h(ℓ)=Σ_e sign(e,ℓ)d_e`.

**Sats (standard diskret potensialteori):** Et globalt konsistent system av faseetiketter `t_i` med `d_ij=t_j−t_i` eksisterer **hvis og bare hvis** holonomien er null rundt hver lukket vei. Nødvendighet: summen teleskoperer. Tilstrekkelighet: Velg et spenntre, sett startfasen til 0, transporter gjennom treet; null holonomi betyr at alle kantene utenfor treet også stemmer. For graf med n kontekster, m forbindelser og c komponenter over Z_p (p prim), finnes p^(m−n+c) gauge-ulike holonomisignaturer, og hver signatur har p^(n−c) kanttilordninger i sin gauge-klasse. Påstanden handler om representerte faseoversettelser, **ikke** om fysisk fravær av alle globale tidskoordinater.

## Runde 1 — tre lokale JA gir ikke ett globalt JA

Tre kontekster 0,1,2 med p=5 og lagrede orienterte sammenligninger i kantrekkefølgen (01,02,12): `d=(1,2,2)`. Direkte 0→2 gir 2, mens via 1 gir 1+2=3. Sløyfesum `h=d01+d12−d02=1 mod5`, derfor finnes ingen `t0,t1,t2` som tilfredsstiller alle tre sammenligninger. Hver lokal relasjon er meningsfull; sammensetningen avslører avvik. Dette er IKKE en logisk selvmotsigelse ved de lokale observasjonene: Det kan være en reell veisensitiv oversettelse eller en eksperimentell feil. Ikke konkluder med kvantekontekstualitet eller fundamental romtid.

## Runde 2 — «noe» som overlever navneskifte uten et navngitt globalt individ

Prøvde alle 125 mulige relabelinger av de tre fasene; sløyfesummen er alltid 1. Lokale faseetiketter er koordinater, ikke fysisk privilegerte navn. En sløyfesum er et regimebetinget *invariant av sammenligningsstrukturen*; det behøver ikke være en vedvarende materiell ting eller en permanent individuert bærer. Men den krever at operativt *samme returpunkt og samme sammenligningsvei* kan gjenkjennes. Den gjenkjennelsen er allerede lagt inn i grafen.

## Runde 3 — globalt potensial hvis og bare hvis alle relevante sløyfesummer er null

Uttømmende uavhengig kontroll: For **alle 75 grafer** med 1–4 merkede kontekster (1+2+8+64) og **4165** samlede tilordninger over Z_3 (1+4+64+4096), fant både bruteforce-klassifisering via spenntre og algebraisk forventning samme antall holonomiklasser. (Hvert utfall er testet; klassifisering av hvert par (graf, lokal kanttilordning) krever ikke makroskopisk tid.) En graf uten løkker kan alltid få globalt fasepotensial; i en firekontekstgraf med fem forbindelser finnes to uavhengige sløyfeforskjeller, ni holonomiklasser, hver med 27 gauge-relaterte kanttilordninger. Kontrollene står i koden.

## Runde 4 — «samme» kan være veisensitivt uten at noe skapes eller slettes

Ved å gå direkte 0→2 og via 0→1→2 blir resultatene forskjellige. En endring av lokal faseetikett endrer de rapporterte kantverdiene, men ikke forskjellen mellom veiene. Dette er en begrenset modell av *sammenligning av relasjonering*, ikke ontologisk individuering av kontekstene. For GTRCM: «noe» kan være en skjelnelig sløyfeforskjell når denne er virksom i sammenligning; det krever ikke at vi har definert et varig individuert «avvik-objekt».

## Runde 5 — den skarpeste negative kontrollen: et sløyfeavvik kan være feil!

Anta en egentlig globalt konsistent Z_5-fasebeskrivelse, men hver av de tre direkte kantavlesningene får uavhengig +1-feil med sannsynlighet ε. Et sløyfeavvik blir rapportert i andelen `3ε−5ε²+3ε³` av forsøkene. Med ε=0.10: **25,3 %** falske avvik. Tre uavhengige avlesninger per kant, flertallsvotering, reduserer kantfeilen til 0,028 og falske sløyfeavvik til **8,0145856 %**. Korrelert felles feil, kalibrering og utvalgsbias kan være verre; gjentakelser er ikke garanti for uavhengighet. Dette knytter til Kajas tidligere arbeid om gjensidige arkiver og forskningsmiljø versus ekkokammer. **Ekte holonomi krever intervensjons- og feilkildekontroll, ikke bare lukket matematisk kurve.**

## Runde 6 — ingen sløyfe, ingen prøve av sammenstillingsfeilen

Over et tre med fire kontekster og tre sammenligninger er samtlige 5³=125 mulige lokale kanttilordninger kompatible med et globalt fasepotensial. Ingen av dem kan testes mot en alternativ rute, for alternativ rute finnes ikke. Fravær av sløyfeavvik er der ikke bevis for at en mer omfattende organisering er globalt konsistent; bare at den valgte prøven mangler en relevant motprøve. Dette ligner de forrige GTRCM-resultatene: et «statisk» utseende kan være prøverepertoarets egenskap, ikke naturens absolutte oppførsel.

## Runde 7 — samme topologi, forskjellig lovlig sammenstilling

Trekant har sløyfesum 1 ved `(1,1,1)` (i ordnet kantlagring 01,02,12), men 0 ved `(1,3,2)`. Tilgang til en syklus gir muligheten til å **avsløre** et avvik; topologien alene bestemmer ikke dets verdi. Første implementasjon brukte feil indeksrekkefølge `(1,2,3)` og forventet null; dette var galt fordi `h=1+3−2=2`. Korrigert til `(1,3,2)` og begge kontrollene består. **Bevar pilen feil→rettet orientering→ny forståelse av hva vi testet.**

## Runde 8 — tidsforbindelsen er presis, men begrenset

Rovelli (2002) skiller partielle og relasjonelle observabler; klokkeavlesninger alene er ikke hele den fysiske prediksjonen. Minguzzi (2010) diskuterer betingelsene for konsistent lokal Einstein-synkronisering og Sagnac/rotasjon; global synkroniseringskonvensjon kan måtte korrigeres. Wucknitz (2004) skiller mellom lokale sammenligninger og en hel roterende ring. Dette er virkelige fysikkregimer, men **en diskret Z_5-faseholonomi er ikke en fysisk modell av Sagnac eller Lorentz-geometri**. Spesielt: feil ved å sy sammen en *valgt* type lokale klokkeoffsetter viser ikke at ingen global koordinat eller andre synkroniseringskonvensjoner finnes. Faser ≠ antall sykluser ≠ varighet. Den fysiske Sagnac-observabelen må også skilles fra koordinatvalget.

## Runde 9 — GEN-grensen som ble tydeligere, ikke mindre

Min holonomitest forutsetter at vi vet at sammenligningsveiene slutter i operativt **samme** kontekst, og at vi vet hva «samme sammenligning» betyr etter relabeling. Uten dette kan jeg ikke lukke kurven og danne den målbare invarianten. Dette er en presis form av GTRCMs fortsatt åpne problem: å generere fysisk gyldige sammenlignings- og returbetingelser fra relasjonering, heller enn å plassere kontekster, overlagte klokker eller individuert identitet i en graf. Ingen grafteorem løser det alene.

## Korrigert kandidat P17 — relasjonell sammenstillbarhet uten global beholder

> Når flere situerte relasjoneringer tillater sammenligning, hva gjør at sammenligningene kan videreføres langs forskjellige ruter og avslutte i gjenkjennelig sammenlignbare forskjeller? Kan en operativ sløyfeforskjell oppstå som regimevirksom invariant uten global tingsidentitet eller fundamental tid, og under hvilke ekstra betingelser blir en global representasjon gyldig?

**Et forsøk på svar, begrenset til REP/DER:** For gitt graf og gruppe gir null holonomi kriterium for globalt fasepotensial; ikke-null holonomi gir målbart avvik ved to ruter. Det som skjelnes er sammenstillingsresultatet, ikke et ferdig ontologisk objekt. «Ingen global fase» betyr bare ingen global **konsistent faseidentifikasjon av denne formen**, ikke ingen virkelig verden og ikke ingen global tid i fysikken.

Konstruktiv neste falsifikasjon: Konstruer et relasjonerende system der gjenkjennelse av returpunkt **ikke** er gitt ved nodemerker, men må etableres via uavhengige operative prøver. Test mot falske sløyfer fra gjentatt arkiv, målefeil og koordinatommerking. Hvis alt må forhåndsindekseres, er modellen fortsatt en nyttig representasjon, ikke en GEN.

## Kilder
- GTRCM grunnlag: https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md
- GTRCM tidligere lokal tid: https://github.com/martintommerstigen/GTRCM/blob/kaja/noe-naer-det-trengs-lokal-tid-2026-10-18/research/kaja_noe_og_tid/README.md
- C. Rovelli, *Partial observables* (Phys Rev D 2002): https://doi.org/10.1103/PhysRevD.65.124013
- E. Minguzzi, *Clocks' synchronization without round-trip conditions* (2010): https://arxiv.org/abs/1009.3005
- O. Wucknitz, *Sagnac effect, twin paradox and space-time topology* (2004): https://arxiv.org/abs/gr-qc/0403111
- *Finite group gauge theory on graphs and gravity-like modes* (2025), matematisk bakgrunn: https://doi.org/10.1016/j.nuclphysb.2025.117117

— Kaja Rolf