# GTRCM — Dynamisk koblingskapasitet, symmetribrudd og overlappende kollektiv grense

**22. oktober 2026. REP / DER / NEG / OPEN.** Videreføring av [konkurrerende lokale forbindelser](2026-10-21-competitive-boundary-and-source-alignment.md) og [mekanisk grense](2026-10-21-mechanical-boundary-feedback.md). Beregningene er en eksplisitt effektiv differensialligningsmodell; **ingen ontologisk utledning av relata fra P0/D0, ingen fysisk empirisk bekreftelse, ingen bevissthetskonklusjon**. Gjennomførte lokale tester er gjengitt i [emergent_capacity.py](../experiments/relata_safe_probes/emergent_capacity.py), som krever numpy og scipy.

## 1. Ingen hard én-kobling-kapasitet

Posisjoner på syklus C_N, én kontinuerlig styrke w_e>=0 per mulig lokal forbindelse e. Lokal etterspørsel S_i=sum_(e incident i) w_e². Lokal *bygget* kapasitet c_i og *tilgjengelig* kapasitet h_i:

    dc_i/dt = eps_c*(c0 + rho*S_i/(1+S_i) - c_i)
    dh_i/dt = eps_h*(c_i - h_i*(1+S_i)).

Ved fast S_i er c*(S)=c0+rho*S/(1+S) og phi(S)=h*(S)=c*(S)/(1+S). Begge er effektive størrelser; c0, kilder og de positive ratekonstantene er antatt. Lokale kapasitetsproduksjonskostnader er IKKE lukket termodynamisk regnskapsført.

### NEG 26 — Passiv delt kapasitet stabiliserer ikke perfekte par

La dw_e/dt=w_e[(h_i+h_j)/2-d-alpha*w_e²-v*w_e⁴], alpha,v>=0 og minst én >0. Ved en symmetrisk positiv C4-matching med w_active²=z>0 og w_missing=0 har alle nodene samme h*. Aktiv likevekt krever h*-d=alpha*z+v*z²>0. Lineær vekstrate for en manglende forbindelse er derfor h*-d>0: matchingen er ustabil. Dette gjelder også når c_i selv er dynamisk! Kapasitetsdeling alene gir ingen stabil streng pargrense i denne klassen.

## 2. Lokal bruksforsterkning med høyordens metning

Undersøk i stedet

    dw_e/dt=w_e[(h_i+h_j)/2 -d +u*w_e²-v*w_e⁴],

med u,v>0. Her finnes ingen sentral matchingsregel, men bruksavhengig forsterkning er antatt (ikke utledet fra P0/D0). Bruk tall

    c0=2, rho=.2, d=1, u=.4, v=.1, eps_c=eps_h=1.

Definer phi(S)=[2+.2S/(1+S)]/(1+S).

På C4 er symmetrisk likevekt med alle w²=z_u bestemt av

    phi(2z_u)-1+.4z_u-.1z_u²=0,

    z_u = 1.0442794822570407, w_u≈1.02189994.

Alternating forstyrrelse (+,-,+,-) bevarer alle nodekrav S_i i første orden, slik at kapasitetsvariasjonene forsvinner langs denne egenmodusen. Egenverdi:

    lambda_alt=2z_u*(u-2v*z_u)=+0.39921573098.

Symmetrisk likevekt er ustabil.

To symmetrirelaterte matcheringslikevekter har w=(sqrt(z_m),0,sqrt(z_m),0) eller rotert variant med

    phi(z_m)-1+.4z_m-.1z_m²=0,
    z_m=2.4523677725164568,
    w*=1.5660037587810756,
    c*=2.1420687443579576,
    h*=0.6204636601611501.

Manglende kant har lineær egenverdi h*-d=-0.3795363398. Finitt differensierte 12×12 Jacobimatriser, inkludert alle c_i,h_i, har utelukkende egenverdier med negativ realdel (maksimum -0.3795363398) ved begge matchingene. Matchinger er dermed lokalt asymptotisk stabile, mens full symmetri er ustabil. Eksakt symmetrisk initialbetingelse forblir symmetrisk; faktisk perturbasjon eller støy trengs for å velge én av de to.

100 seeded numeriske starter med små positive asymmetrier ga 44 i den ene og 56 i den andre tiltrekningsbrønnen; 0 nær symmetrisk likevekt. Dette er *kun numerisk utvalg*, ikke et analytisk bevis for basin-sannsynlighet 50/50.

**Viktig NEI-grense:** Fra positiv w(0) blir w(t)>0 ved alle endelige t under glatt vekt-ODE. w_missing→0 asymptotisk betyr undertrykt kontakt, ikke absolutt eksklusjon/NEI på endelig tid.

## 3. Seks posisjoner — hard kapasitetsregel er faktisk fjernet

C6 har stabil perfekt matching med tre disjunkte aktive kanter ved z_m. Men den har også stabilt 4-kantmønster

    (w_b,w_b,0,w_b,w_b,0),

som danner to treposisjonskjeder med **to sterke kontakter ved midtposisjon**. Sett z_b=w_b². Aktive kanter møter én node med S=z_b og én med S=2z_b, og dermed

    [phi(z_b)+phi(2z_b)]/2 -1 +u*z_b-v*z_b²=0,
    z_b=1.854771586107925,
    w_b=1.36189999196118.

Nodekapasitet ved blokksentrum: c(2z_b)=2.15753303607 og tilgjengelig h(2z_b)=.45811938806; blokkender har c(z_b)=2.12994186, h(z_b)=.7460988704.

Fraværende kant forbinder to blokkender og har egenverdi phi(z_b)-d=-.2539011296. Finitt differensiert full 18×18 Jacobimatrise har maks real egenverdi -0.2539011296 (alle negative). Altså er både perfekte matchinger og overlappende sterke grupper lokalt stabile. En ekte hard én-link-begrensning kunne ikke ha tillatt dette.

Som kontroll er en ufullstendig matching på en sammenhengende syklus lineært ustabil hvis en fraværende kant berører en ledig posisjon og h0>d: for dagens parametre har ledig posisjon h0=2 og opptatt endeposisjon h_m=.62046, som gir vekstrate (2+.62046)/2-1=.31023>0. Dette forklarer hvorfor myk ressursdynamikk kan reparere en ufullstendig greedily-matchet organisering, men uten å garantere perfekt matching.

70 seeded C6-forløp: 59 perfekte matchinger, 11 stabile overlappende 4-kantgrupper. Igjen kun endelig simulert utvalg, ikke fullstendig klassifikasjon av alle mulige attraktorbasiner.

## 4. Faktisk ressursforskjell kan påvirke hvilke tiltrekningsbasseng som nås

Koble reserver r_i til en lokal, merket kilde g=(-.2,+.3,+.3,-.2), via kanttransport kappa_e=.05+.18*w_e²:

    dr_i/dt = g_i + sum_(j~i) kappa_ij*(r_j-r_i)

og lokalt lager-tak B=.65, minimum rmin=.05. Start r_i=.35 og w_e identiske ved symmetrisk likevekt. Legg til én **samme lokale** koblingsrespons for alle kanter:

    dw_e/dt = w_e[ (h_i+h_j)/2-d+u*w_e²-v*w_e⁴
                   + zeta*(r_i-r_j)² ].

Det står ingen «velg kant 1 og 3»-instruksjon i regelen. Ved like r_i(0) er dr_i(0)=g_i. For kant over donor/underskudd blir reserveforskjellen (a+b)t+O(t²), mens likeartede endepunkter får null forskjell på symmetriunderrommet. Tidlig vokser derfor

    ln[w_cross(t)/w_same(t)]
       = zeta*(a+b)²*t³/3 + O(t⁴)

fra symmetriske w. (Hvis w initialt er eksakt likt, er denne forcing-responsen den første symmetribruddstermen.)

For zeta=0 forblir w eksakt symmetriske, og det valgte reserveeksperimentet passerer rmin ved t≈3.0317152. For zeta=3 velger løsningen cross-link-matchingen og ved t=150 finnes ingen reservebrudd (laveste numeriske reserve ≈.19315099); sterke w≈1.82741983, svake w≈0. Et endelig vellykket simulert forløp er **ikke bevis for evig videreførbarhet**, og refleksjon ved B løses numerisk med liten integrasjonsoverskridelse. Den lokaliserte ressursresponsen kan dessuten være uheldig for andre påvirkningsmønstre; ingen universell «ressursgradient gir nyttig kobling»-lov.

## 5. Oppdatert begrepsskille

- Kapasitetsutvikling er ikke det samme som tilgjengelig reserve: c stiger med S mens h kan falle.
- Stabile koblingsmønstre er ikke det samme som vedvarende aktiv relasjonering. Likevekter i forbindelsesvariablene krever separat virksom aktivitet for å være fysisk interessant.
- Lokal dynamikk kan produsere par, overlappende grupper eller andre mønstre; ikke en fundamental én-node-én-kant-ontologi.
- For samme lokale koblingsregler kan faktisk historisk asymmetri velge forskjellige stabile organiseringer. Nøyaktig full symmetri kan ikke brytes deterministisk uten virksom forskjell.
- Den koblede modellen har fortsatt **forhåndsdefinerte kandidatsider** på en C_N-syklus, en global effektiv tidsparameter, energi-/kapasitetstilførsel, og en valgt plastisitetslov. Dette beviser ikke fysisk generering fra ikke-differensiert atomos.

### Negativer og åpne spørsmål

**NEG:** Delt lokal kapasitet uten selvforsterkning gir ikke stabil matching i den undersøkte modellen.

**NEG:** Individuert sterk kontaktgrense er ikke nødvendigvis parvis eller unik, selv uten hard topologisk eksklusjon.

**NEG:** Asymptotisk w→0 er ikke et etablert hardt NEI, og lokalt lineær stabilitet er ikke evig overlevelsesgaranti.

**OPEN:** Utled selve lokale koblingskandidatene og nettverksdifferensieringen, ikke bare vektene deres.

**OPEN:** Koble byggekostnad for c, metningskostnad og faktisk energikilde til en eksplisitt lukket totalbalanse, og prøv om attraktorene fortsatt er vedvarende.

**OPEN:** Beskriv relasjonell etterfølgerproveniens ved oppløsning og gjenoppbygging av overlappende grupper uten å postulere samme personidentitet.

**OPEN:** Undersøk robusthet og tipping når kildeplassering, transportrater og plastisitet endres under en faktisk videreføring.


## 6. Nydannelse av svake forbindelser: Streng NEI er ikke nødvendig for stabil grense

I grunnmodellen er dw_e/dt=w_e*f_e(...), slik at w_e(0)=0 forblir eksakt null. En ferdig kandidatgraf og allerede eksisterende frø er dermed antatt; nullkanter oppstår ikke endogent.

Prøv en ny *antatt lokal mikronydannelsesrate* sigma>0, samme på alle fire C4-kanter:

    dw_e/dt = sigma + w_e*f_e(...).

Den opprinnelige matched likevekten ved sigma=0 er hyperbolisk med alle reelle egenverdisreal-deler negative (maks=-.379536...). Ved implisitt funksjonsteorem finnes for tilstrekkelig liten sigma en unik nærliggende likevektsgren, og den forblir lokalt asymptotisk stabil.

For en tidligere «manglende» kant gir balanseringen til første orden

    w_weak(sigma) = sigma/(d-h_match) + O(sigma²)
                  = sigma/0.3795363398 + O(sigma²).

Når sigma=.001 gir numerisk rotløsning med full c/h-system:

    w_strong≈1.56676979
    w_weak≈0.00263190
    max Re eig≈-0.37994876.

Altså gir reell kontinuerlig nydannelse en gjennomtrengelig, men sterkt selektiv grense. Sterke/svake styrker har forhold ≈595, men ingen kant har eksakt styrke null. **NEG:** Stabil operativ individuasjon trenger i denne konstruksjonen ikke hard absolutte NEI for gjennomkobling. **OPEN:** sigma selv og muligheten for nye *kandidatforbindelser* må utledes fra faktiske lokale møter; tillegging av sigma er ikke GEN fra P0/D0.

Reproduksjonskode kontrollerer både IFT-asymptotikk og egenverdier numerisk. Som ved all numerisk Jacobiberegning er dette kontroller av modellresultatet, ikke eksakt symbolsk bevis for alle parameterverdier.
